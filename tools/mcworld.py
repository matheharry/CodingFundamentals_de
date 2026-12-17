#!/usr/bin/env python3
"""Localize a Minecraft Bedrock / Education .mcworld.

    python mcworld.py scan   WORLD.mcworld --work work
    python mcworld.py build  WORLD.mcworld --work work --table de.py --out OUT.mcworld
    python mcworld.py verify OUT.mcworld

`scan` writes work/scan.json with every text surface, so the next job never
starts from zero.  `build` writes a new .mcworld and verifies it; the source
file is never modified.

Translation table (python file, see table_template.py):
    LANG_CODE     = 'de_DE'
    LANG          = {key: 'translation'}     # resource pack / texts keys
    NBT_STRINGS   = {'English': 'Deutsch'}   # whole strings in entity NBT
    NBT_SUBSTRINGS= {'title @p title X': 'title @p title Y'}
    BLOCK_ENTITY  = {'English': 'Deutsch'}   # signs/chalkboards in chunk data
    RAW_EQUAL     = {'ABC': 'XYZ'}           # equal byte length only
    WORLD_NAME    = 'Name der Welt'
    PACK_NAME     = 'Name des Pakets'
"""
import argparse
import glob
import importlib.util
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ldb
import nbt

LANG_NAME = re.compile(r'^([a-z]{2}_[A-Z]{2})\.lang$')
TITLE_CMD = re.compile(rb'title @[aps] (?:title|subtitle|actionbar)? ?([^"\\]+)')
NBT_ROOT = bytes([10, 0, 0])
BLOCK_ENTITY_TAG = 0x31          # key = chunkX(4) + chunkZ(4) + b'1'
TEXT_FIELDS = (b'Text', b'TextT', b'FrontText', b'BackText')

# Fallback copy of rebuild_db.mjs: written into the work folder when the file is
# not next to this script, so a single mcworld.py is enough to edit a savegame.
REBUILD_JS = r'''// Rebuild a Minecraft world LevelDB from pairs.bin, written by mcworld.py.
// Uses the real LevelDB with compression disabled: Mojang's fork reads
// uncompressed blocks (type 0) and they are the safest common denominator.
//
//   node rebuild_db.mjs pairs.bin /path/to/db
//
// Requires: npm install classic-level
import fs from 'node:fs'
import path from 'node:path'
import { createRequire } from 'node:module'

const require = createRequire(import.meta.url)
let ClassicLevel
for (const candidate of [path.join(process.cwd(), 'node_modules', 'classic-level'),
                         path.join(import.meta.dirname, 'node_modules', 'classic-level'),
                         'classic-level']) {
  try {
    ({ ClassicLevel } = require(candidate))
    break
  } catch { /* try next */ }
}
if (!ClassicLevel) {
  console.error('classic-level not found - run: npm install classic-level')
  process.exit(2)
}

const [pairsPath, dbDir] = process.argv.slice(2)
if (!pairsPath || !dbDir) {
  console.error('usage: node rebuild_db.mjs pairs.bin <db dir>')
  process.exit(2)
}

const buf = fs.readFileSync(pairsPath)
let p = 0
const count = buf.readUInt32LE(p); p += 4
const entries = []
for (let i = 0; i < count; i++) {
  const kl = buf.readUInt32LE(p); p += 4
  const k = Buffer.from(buf.subarray(p, p + kl)); p += kl
  const vl = buf.readUInt32LE(p); p += 4
  const v = Buffer.from(buf.subarray(p, p + vl)); p += vl
  entries.push([k, v])
}
console.log('entries in pairs.bin:', entries.length)

fs.rmSync(dbDir, { recursive: true, force: true })
const db = new ClassicLevel(dbDir, {
  keyEncoding: 'buffer',
  valueEncoding: 'buffer',
  compression: false,
  createIfMissing: true
})
await db.open()
for (let i = 0; i < entries.length; i += 400) {
  const slice = entries.slice(i, i + 400)
  const batch = slice.map(([key, value]) => ({ type: 'put', key, value }))
  await db.batch(batch)
}
const lo = Buffer.from([0])
const hi = Buffer.from([0xff, 0xff, 0xff, 0xff])
await db.compactRange(lo, hi)
await db.close()

const ro = new ClassicLevel(dbDir, {
  keyEncoding: 'buffer',
  valueEncoding: 'buffer',
  readOnly: true
})
await ro.open()
let seen = 0
let bytes = 0
for await (const item of ro.iterator()) {
  seen++
  bytes += item[1].length
}
await ro.close()
console.log('verified entries read back:', seen, '| value bytes:', bytes)
if (seen !== entries.length) {
  console.error('COUNT MISMATCH: expected', entries.length, 'got', seen)
  process.exit(1)
}
'''


# ------------------------------------------------------------------ helpers --
def extract(world, work):
    src = os.path.join(work, 'src')
    shutil.rmtree(src, ignore_errors=True)
    os.makedirs(src)
    with zipfile.ZipFile(world) as z:
        z.extractall(src)
    return src


def pack(stage, out):
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(stage):
            dirs.sort()
            files.sort()
            for f in files:
                full = os.path.join(root, f)
                rel = os.path.relpath(full, stage).replace('\\', '/')
                if rel.startswith('db/') and os.path.basename(rel) == 'LOCK':
                    continue          # runtime lock, never shipped
                z.write(full, rel)


def lang_dirs(root):
    out = []
    for base, _dirs, _files in os.walk(root):
        if os.path.basename(base) == 'texts':
            out.append(base)
    return sorted(out)


def read_lang(path):
    pairs = []
    with open(path, encoding='utf-8-sig') as fh:
        for line in fh:
            line = line.rstrip('\r\n')
            if not line or line.lstrip().startswith('#') or '=' not in line:
                continue
            k, v = line.split('=', 1)
            pairs.append((k, v.split('\t#', 1)[0]))
    return pairs


def write_lang(path, pairs):
    with open(path, 'w', encoding='utf-8-sig', newline='') as fh:
        for k, v in pairs:
            fh.write('%s=%s\r\n' % (k, v))


def register_lang(texts_dir, code):
    """add the locale to languages.json (created if the pack has none)"""
    path = os.path.join(texts_dir, 'languages.json')
    if os.path.exists(path):
        with open(path, encoding='utf-8-sig') as fh:
            codes = json.load(fh)
    else:
        codes = ['en_US']
    if code not in codes:
        codes.insert(0, code)
        with open(path, 'w', encoding='utf-8', newline='') as fh:
            fh.write('[\r\n' + ',\r\n'.join('    "%s"' % c for c in codes) + '\r\n]')
    return codes


def db_files(root):
    return sorted(glob.glob(os.path.join(root, 'db', '*.ldb')))


def db_logs(root):
    return sorted(f for f in glob.glob(os.path.join(root, 'db', '*.log'))
                  if os.path.getsize(f))


def db_pairs(root):
    """merge all .ldb files and write-ahead logs of a world: newest wins"""
    best = {}
    sources = [(f, ldb.iter_table) for f in db_files(root)]
    sources += [(f, ldb.iter_log) for f in db_logs(root)]
    for f, reader in sources:
        for internal, value in reader(f):
            user, seq, typ = ldb.split_key(internal)
            if user not in best or seq >= best[user][0]:
                best[user] = (seq, None if typ == 0 else value)
    return {k: v for k, (s, v) in best.items() if v is not None}


def entity_records(pairs):
    return {k: v for k, v in pairs.items() if k.startswith(b'actorprefix')}


def block_entity_keys(pairs):
    return [k for k in pairs if len(k) == 9 and k[8] == BLOCK_ENTITY_TAG]


def split_block_entities(value):
    """The block entities of one chunk are stored as concatenated, fully
    self-contained NBT compounds (0x0A, empty name, body, TAG_End).  Nothing
    outside them describes their length, so they can be re-serialised with any
    text length - no chunk framing is touched."""
    parts, i = [], 0
    while i < len(value):
        if value[i] != 10:
            raise ValueError('no compound at byte %d' % i)
        items, consumed = nbt.parse_compound_body(value[i + 3:])
        parts.append(items)
        i += 3 + consumed
    return parts


def join_block_entities(parts):
    return b''.join(nbt.serialize_compound(p) for p in parts)


def walk_strings(node, prefix=''):
    """(path, tag name, raw value) for every TAG_String, depth first"""
    for name, t, val in node:
        label = prefix + name.decode('utf-8', 'replace')
        if t == 10:
            yield from walk_strings(val, label + '.')
        elif t == 8:
            yield label, name, val


def text_key(raw):
    """lookup key for a raw string: line endings and edge spaces do not matter,
    because signs store CRLF that nobody wants to type into a table"""
    return raw.replace(b'\r\n', b'\n').strip().decode('utf-8', 'replace')


def match_line_endings(raw, text):
    """write the translation with the line endings the original string used
    (signs store CRLF); a table may use either form"""
    text = text.replace('\r\n', '\n')
    return text.replace('\n', '\r\n') if b'\r\n' in raw else text


def dump_pairs(pairs, path):
    with open(path, 'wb') as fh:
        fh.write(struct.pack('<I', len(pairs)))
        for k, v in pairs.items():
            fh.write(struct.pack('<I', len(k)) + k)
            fh.write(struct.pack('<I', len(v)) + v)


# --------------------------------------------------------------------- scan --
def block_entity_texts(pairs):
    """every readable string in the block entities of the chunks"""
    out = []
    for key in block_entity_keys(pairs):
        try:
            parts = split_block_entities(pairs[key])
        except Exception as exc:                       # noqa: BLE001
            out.append({'key': key.hex(), 'error': str(exc)})
            continue
        for part in parts:
            ident = next((v.decode('utf-8', 'replace') for n, t, v in part
                          if n == b'id'), '?')
            for path, name, val in walk_strings(part):
                if name in TEXT_FIELDS or path.split('.')[-1] == 'Text':
                    out.append({'key': key.hex(), 'id': ident, 'path': path,
                                'text': val.decode('utf-8', 'replace')})
    return out


def surface(root):
    """what text exists in this world, and where"""
    info = {'level_name': None, 'lang': {}, 'db': {}, 'entities': {},
            'title_commands': {}, 'keys_referenced': {}, 'block_entities': [],
            'warnings': []}

    name_file = os.path.join(root, 'levelname.txt')
    if os.path.exists(name_file):
        with open(name_file, encoding='utf-8', errors='replace') as fh:
            info['level_name'] = fh.read().strip()
    level = os.path.join(root, 'level.dat')
    if os.path.exists(level):
        try:
            _v, items = nbt.read_level_dat(level)
            names = nbt.get_strings(items, b'LevelName')
            if names:
                info['level_name_dat'] = names[0].decode('utf-8', 'replace')
        except SystemExit as e:
            info['warnings'].append(str(e))

    for d in lang_dirs(root):
        rel = os.path.relpath(d, root).replace('\\', '/')
        for f in sorted(os.listdir(d)):
            m = LANG_NAME.match(f)
            if not m:
                continue
            info['lang'].setdefault(rel, {})[m.group(1)] = dict(read_lang(os.path.join(d, f)))

    files = db_files(root)
    info['db']['ldb_files'] = [os.path.basename(f) for f in files]
    info['db']['log_files'] = [os.path.basename(f) for f in db_logs(root)]
    if not files:
        info['warnings'].append('no .ldb files found - is this a Minecraft world?')
        return info

    pairs = db_pairs(root)
    info['db']['entries'] = len(pairs)
    entities = entity_records(pairs)
    info['db']['entities'] = len(entities)

    custom = {}
    titles = {}
    for key, value in entities.items():
        if value[:3] != NBT_ROOT:
            continue
        try:
            items, _ = nbt.parse_compound_body(value[3:])
        except Exception as exc:                       # noqa: BLE001
            info['warnings'].append('entity %r not parseable: %s' % (key[:20], exc))
            continue
        for v in nbt.get_strings(items, b'CustomName'):
            s = v.decode('utf-8', 'replace')
            custom[s] = custom.get(s, 0) + 1
    for value in pairs.values():
        for m in TITLE_CMD.finditer(value):
            t = m.group(1).decode('utf-8', 'replace').strip()
            if t:
                titles[t] = titles.get(t, 0) + 1
    info['entities']['custom_names'] = custom
    info['title_commands'] = titles

    info['block_entities'] = block_entity_texts(pairs)
    info['db']['block_entities'] = len(block_entity_keys(pairs))
    for e in info['block_entities']:
        if 'error' in e:
            info['warnings'].append('block entity record %s not parseable: %s'
                                    % (e['key'], e['error']))

    blob = b''.join(pairs.values())
    known = set()
    for _rel, langs in info['lang'].items():
        for _code, table in langs.items():
            known |= set(table)
    info['keys_referenced'] = {k: blob.count(k.encode()) for k in known
                               if blob.count(k.encode())}
    info['db']['bytes'] = len(blob)
    return info


def cmd_scan(args):
    src = extract(args.world, args.work)
    info = surface(src)
    out = os.path.join(args.work, 'scan.json')
    with open(out, 'w', encoding='utf-8') as fh:
        json.dump(info, fh, ensure_ascii=False, indent=2)

    print('world          :', os.path.basename(args.world))
    print('world name     :', info['level_name'])
    print('db entries     :', info['db'].get('entries', 0),
          '| entities:', info['db'].get('entities', 0),
          '| chunk block entities:', info['db'].get('block_entities', 0))
    for rel, langs in info['lang'].items():
        for code, table in langs.items():
            print('lang %-6s %-34s %3d keys' % (code, rel, len(table)))
    print('\nbaked into the savegame (not reachable by lang files):')
    for name, n in sorted(info['entities']['custom_names'].items()):
        print('   CustomName %dx %r' % (n, name))
    for t, n in sorted(info['title_commands'].items()):
        print('   /title     %dx %r' % (n, t))
    if info['keys_referenced']:
        first = next(iter(next(iter(info['lang'].values())).values())) if info['lang'] else {}
        missing = [k for k in info['keys_referenced'] if k not in first]
        print('\nlang keys referenced in the world:', len(info['keys_referenced']),
              '| not defined:', missing or 'none')

    texts = [e for e in info['block_entities'] if e.get('text', '').strip()]
    print('\nsign / chalkboard texts in the chunk data (%d non-empty):' % len(texts))
    for e in texts:
        one = e['text'].replace('\r\n', ' / ').replace('\n', ' / ')
        print('   %-16s %-18s %s' % (e['id'], e['path'],
                                     one if len(one) <= 110 else one[:107] + '...'))
    print('   (full text in scan.json, translate with BLOCK_ENTITY)')

    for w in info['warnings']:
        print('WARNING:', w)
    print('\nreport written :', out)
    return 0


# -------------------------------------------------------------------- build --
def load_table(path):
    spec = importlib.util.spec_from_file_location('table', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def apply_nbt_strings(pairs, exact, substrings):
    """Replace TAG_String values inside entity NBT: whole values first, then
    substrings (text baked into commands such as 'title @p title Not Yet').
    Each record is re-serialised, so every length prefix stays correct."""
    changed = []
    wanted = {k.encode('utf-8'): v.encode('utf-8') for k, v in exact.items()}
    subs = [(k.encode('utf-8'), v.encode('utf-8')) for k, v in substrings.items()]
    for key, value in list(pairs.items()):
        if not key.startswith(b'actorprefix') or value[:3] != NBT_ROOT:
            continue
        items, _ = nbt.parse_compound_body(value[3:])
        if nbt.serialize_compound(items) != value:
            raise SystemExit('NBT roundtrip mismatch on %r - aborting' % key)
        hit = []

        def walk(node):
            for idx, (name, t, val) in enumerate(node):
                if t == 10:
                    walk(val)
                elif t == 8:
                    new = wanted.get(val)
                    if new is not None:
                        hit.append((name, val, new))
                        val = new
                        node[idx] = (name, t, val)
                    for old_s, new_s in subs:
                        if old_s in val:
                            hit.append((name, old_s, new_s))
                            val = val.replace(old_s, new_s)
                            node[idx] = (name, t, val)

        walk(items)
        if hit:
            pairs[key] = nbt.serialize_compound(items)
            changed += hit
    return changed


def apply_block_entity_strings(pairs, exact, substrings=()):
    """Replace text baked into the chunk data: signs and chalkboards.

    Every block entity is a self-contained NBT compound, so the record is
    re-serialised and any text length is safe.  Table keys are matched with
    normalised line endings and without surrounding spaces; the translation is
    written back with the line endings the original string used."""
    changed, skipped = [], []
    wanted = {k.strip(): v for k, v in exact.items()}
    subs = [(k.encode('utf-8'), v.encode('utf-8')) for k, v in substrings.items()]
    for key in block_entity_keys(pairs):
        value = pairs[key]
        try:
            parts = split_block_entities(value)
        except Exception as exc:                       # noqa: BLE001
            skipped.append((key, str(exc)))
            continue
        if join_block_entities(parts) != value:
            skipped.append((key, 'NBT roundtrip mismatch'))
            continue
        hit = []

        def walk(node):
            for idx, (name, t, val) in enumerate(node):
                if t == 10:
                    walk(val)
                elif t == 8:
                    new = wanted.get(text_key(val))
                    if new is not None:
                        new = match_line_endings(val, new).encode('utf-8')
                        hit.append((name, val, new))
                        node[idx] = (name, t, new)
                        val = new
                    for old_s, new_s in subs:
                        if old_s in val:
                            hit.append((name, old_s, new_s))
                            val = val.replace(old_s, new_s)
                            node[idx] = (name, t, val)

        for part in parts:
            walk(part)
        if hit:
            pairs[key] = join_block_entities(parts)
            changed += hit
    return changed, skipped


def apply_pack_text(root, mapping):
    """Replace text files inside the world's packs (functions, education.json).
    Chat and code-builder commands can carry URLs or literals that no lang file
    reaches; every entry must match at least once."""
    hits = {old: 0 for old in mapping}
    for base, dirs, files in os.walk(root):
        dirs.sort()
        files.sort()
        for f in files:
            full = os.path.join(base, f)
            rel = os.path.relpath(full, root).replace('\\', '/')
            if not (rel.startswith('behavior_packs/') or rel == 'education.json'):
                continue
            try:
                with open(full, 'rb') as fh:
                    raw = fh.read()
            except OSError:
                continue
            new = raw
            for old, repl in mapping.items():
                o, r = old.encode('utf-8'), repl.encode('utf-8')
                if o in new:
                    hits[old] += new.count(o)
                    new = new.replace(o, r)
            if new != raw:
                with open(full, 'wb') as fh:
                    fh.write(new)
    return hits


def apply_raw_equal(pairs, mapping):
    """byte replacement in any value; only when the byte length is unchanged, so
    no length prefix or chunk framing can break"""
    changed = 0
    for old, new in mapping.items():
        a, b = old.encode('utf-8'), new.encode('utf-8')
        if len(a) != len(b):
            raise SystemExit('RAW_EQUAL %r -> %r differs in byte length; '
                             'use BLOCK_ENTITY for signs and chalkboards, '
                             'which may change length' % (old, new))
        for key, value in list(pairs.items()):
            if a in value:
                pairs[key] = value.replace(a, b)
                changed += 1
    return changed


def rebuild_db(pairs, target, work):
    if not (os.path.isdir(os.path.join(HERE, 'node_modules'))
            or os.path.isdir(os.path.join(os.getcwd(), 'node_modules'))):
        raise SystemExit(
            'editing the savegame needs LevelDB: run\n'
            '    npm install classic-level\n'
            'in the folder you start this script from, or in tools/')
    bin_path = os.path.join(work, 'pairs.bin')
    dump_pairs(pairs, bin_path)
    script = os.path.join(HERE, 'rebuild_db.mjs')
    if not os.path.exists(script):
        script = os.path.join(work, 'rebuild_db.mjs')
        with open(script, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(REBUILD_JS)
    shutil.rmtree(target, ignore_errors=True)
    res = subprocess.run(['node', script, bin_path, os.path.abspath(target)],
                         capture_output=True, text=True)
    print(res.stdout.strip())
    if res.returncode != 0:
        raise SystemExit('rebuild_db.mjs failed:\n' + res.stderr)


def cmd_build(args):
    src = extract(args.world, args.work)
    stage = os.path.join(args.work, 'stage')
    shutil.rmtree(stage, ignore_errors=True)
    shutil.copytree(src, stage)
    table = load_table(args.table)
    code = getattr(table, 'LANG_CODE', 'de_DE')
    lang = dict(getattr(table, 'LANG', {}))
    nbt_strings = dict(getattr(table, 'NBT_STRINGS', {}))
    nbt_substrings = dict(getattr(table, 'NBT_SUBSTRINGS', {}))
    block_entity = dict(getattr(table, 'BLOCK_ENTITY', {}))
    block_subs = dict(getattr(table, 'BLOCK_ENTITY_SUBSTRINGS', {}))
    raw_equal = dict(getattr(table, 'RAW_EQUAL', {}))
    pack_text = dict(getattr(table, 'PACK_TEXT', {}))
    world_name = getattr(table, 'WORLD_NAME', None)
    pack_name = getattr(table, 'PACK_NAME', world_name)

    # -- language files ------------------------------------------------------
    dirs = lang_dirs(stage)
    if not dirs:
        print('no texts/ folder: this world keeps its text in the savegame only')
    for d in dirs:
        en = os.path.join(d, 'en_US.lang')
        rel = os.path.relpath(d, stage).replace('\\', '/')
        if not os.path.exists(en):
            print('skip %s (no en_US.lang)' % rel)
            continue
        keys = [k for k, _ in read_lang(en)]
        pairs_out = []
        missing = []
        for k in keys:
            if k in lang:
                pairs_out.append((k, lang[k]))
            elif k == 'pack.name':
                pairs_out.append((k, pack_name or ''))
            elif k == 'pack.description':
                pairs_out.append((k, ''))
            else:
                missing.append(k)
        if missing:
            raise SystemExit('missing translations for %d key(s) in %s:\n  %s'
                             % (len(missing), rel, '\n  '.join(missing)))
        write_lang(os.path.join(d, '%s.lang' % code), pairs_out)
        print('wrote %s/%s.lang (%d keys), languages.json -> %s'
              % (rel, code, len(pairs_out), register_lang(d, code)))
        for k, v in read_lang(en):
            if k in lang and v.count('%1') != lang[k].count('%1'):
                raise SystemExit('placeholder mismatch in %s (%s)' % (rel, k))

    # -- world name ----------------------------------------------------------
    if world_name:
        with open(os.path.join(stage, 'levelname.txt'), 'w', encoding='utf-8', newline='') as fh:
            fh.write(world_name)
        level = os.path.join(stage, 'level.dat')
        if os.path.exists(level):
            version, items = nbt.read_level_dat(level)
            n = nbt.set_strings(items, b'LevelName', world_name.encode('utf-8'))
            if n:
                nbt.write_level_dat(level, version, items)
            print('world name -> %r (%d LevelName tag(s) updated)' % (world_name, n))

    # -- pack files (functions, education.json) ------------------------------
    if pack_text:
        hits = apply_pack_text(stage, pack_text)
        for old, n in hits.items():
            if not n:
                raise SystemExit('PACK_TEXT entry matched nothing: %r' % old)
            print('pack text: %r replaced %d time(s)' % (old, n))

    # -- savegame text -------------------------------------------------------
    if nbt_strings or nbt_substrings or block_entity or block_subs or raw_equal:
        if not db_files(stage) and not db_logs(stage):
            raise SystemExit('no .ldb files to edit')
        pairs = db_pairs(stage)
        before = len(pairs)
        changed = apply_nbt_strings(pairs, nbt_strings, nbt_substrings)
        be_changed, be_skipped = apply_block_entity_strings(pairs, block_entity, block_subs)
        n_raw = apply_raw_equal(pairs, raw_equal)
        print('savegame: %d entries, %d NBT string(s) replaced, '
              '%d sign/chalkboard text(s) replaced, %d raw value(s) patched'
              % (len(pairs), len(changed), len(be_changed), n_raw))
        for name, old, new in changed:
            print('   %-14s %r -> %r' % (name.decode('utf-8', 'replace'),
                                         old.decode('utf-8', 'replace'),
                                         new.decode('utf-8', 'replace')))
        for skipped_key, why in be_skipped:
            print('WARNING: block entity record %s left alone (%s)'
                  % (skipped_key.hex(), why))
        hit = {text_key(old) for _n, old, _new in be_changed}
        unused = [k for k in block_entity if k.strip() not in hit]
        if unused:
            print('WARNING: %d BLOCK_ENTITY table entry/entries matched nothing '
                  '(typo, or the text lives elsewhere):' % len(unused))
            for k in unused:
                one = k.replace('\n', ' / ')
                print('   ', one if len(one) <= 100 else one[:97] + '...')
        if len(pairs) != before:
            raise SystemExit('entry count changed - refusing')
        shutil.rmtree(os.path.join(stage, 'db'), ignore_errors=True)
        rebuild_db(pairs, os.path.join(stage, 'db'), args.work)
    else:
        print('savegame left untouched (no NBT_STRINGS/NBT_SUBSTRINGS/'
              'BLOCK_ENTITY/RAW_EQUAL)')

    pack(stage, args.out)
    print('\nwrote %s (%d bytes)' % (args.out, os.path.getsize(args.out)))
    return verify(args.out)


# ------------------------------------------------------------------- verify --
def verify(path):
    ok = True
    with zipfile.ZipFile(path) as z:
        bad = z.testzip()
        names = z.namelist()
    print('zip integrity  :', 'ok' if bad is None else 'BROKEN %s' % bad)
    ok &= bad is None
    print('entries        :', len(names))
    print('LOCK shipped   :', any(n.endswith('db/LOCK') for n in names))
    tmp = os.path.join(os.path.dirname(os.path.abspath(path)), '.verify_tmp')
    shutil.rmtree(tmp, ignore_errors=True)
    with zipfile.ZipFile(path) as z:
        z.extractall(tmp)
    codes = {}
    for n in names:
        m = re.match(r'^(.*texts)/([a-z]{2}_[A-Z]{2})\.lang$', n)
        if m:
            codes.setdefault(m.group(1), []).append(m.group(2))
    for d, found in sorted(codes.items()):
        en = os.path.join(tmp, d, 'en_US.lang')
        others = [c for c in found if c != 'en_US']
        if os.path.exists(en) and others:
            k_en = [k for k, _ in read_lang(en)]
            for c in others:
                k_o = [k for k, _ in read_lang(os.path.join(tmp, d, '%s.lang' % c))]
                same = k_o == k_en
                print('lang %s/%-6s %d keys, parity with en_US: %s'
                      % (d, c, len(k_o), same))
                ok &= same
    name_file = os.path.join(tmp, 'levelname.txt')
    if os.path.exists(name_file):
        with open(name_file, encoding='utf-8') as fh:
            print('world name     :', fh.read())
    pairs = db_pairs(tmp)
    print('db entries     :', len(pairs))
    broken = 0
    for key, value in entity_records(pairs).items():
        try:
            items, _ = nbt.parse_compound_body(value[3:])
            if nbt.serialize_compound(items) != value:
                broken += 1
        except Exception:                            # noqa: BLE001
            broken += 1
    print('entity NBT     :', 'all ok' if not broken else '%d BROKEN' % broken)
    ok &= broken == 0

    be_keys = block_entity_keys(pairs)
    be_broken = 0
    for key in be_keys:
        try:
            parts = split_block_entities(pairs[key])
            if join_block_entities(parts) != pairs[key]:
                be_broken += 1
        except Exception:                            # noqa: BLE001
            be_broken += 1
    print('block entities :', 'all ok (%d chunk records)' % len(be_keys)
          if not be_broken else '%d BROKEN of %d' % (be_broken, len(be_keys)))
    ok &= be_broken == 0

    shutil.rmtree(tmp, ignore_errors=True)
    print('\nVERDICT        :', 'structurally ok - still load it once in game'
          if ok else 'PROBLEMS, see above')
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)

    s = sub.add_parser('scan', help='report every text surface')
    s.add_argument('world')
    s.add_argument('--work', default='work')
    s.set_defaults(func=cmd_scan)

    b = sub.add_parser('build', help='write the localized world')
    b.add_argument('world')
    b.add_argument('--work', default='work')
    b.add_argument('--table', required=True)
    b.add_argument('--out', required=True)
    b.set_defaults(func=cmd_build)

    v = sub.add_parser('verify', help='check an already built world')
    v.add_argument('world')
    v.set_defaults(func=lambda a: verify(a.world))

    args = ap.parse_args()
    os.makedirs(getattr(args, 'work', '.'), exist_ok=True)
    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())
