#!/usr/bin/env python3
"""Point the CodeBuilder tutorial links inside the German worlds at this repo.

Minecraft Education opens the CodeBuilder with the tutorial URL written in
education.json and in the behavior-pack functions.  The original worlds load
``#tutorial:github:Mojang/EducationContent/coding-fun/lesson-N/<name>``.
This script rewrites such links to
``#tutorial:github:OWNER/REPO/<folder>/<name>`` - but only when the German
tutorial file exists next to the world, so untranslated lessons keep working.

    python tools/point_codebuilder.py --dry-run
    python tools/point_codebuilder.py

The zip is rebuilt entry by entry, the database files are copied unchanged.
"""
import argparse
import os
import re
import sys
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = 'matheharry'
REPO = 'CodingFundamentals_de'

LESSON_DIR = {1: '1-1_de', 2: '1-2_de', 3: '1-3_de', 4: '1-4_de',
              5: '1-5_de', 6: '1-6_de', 7: '2-1_de', 8: '2-2_de',
              9: '2-3_de', 10: '2-4_de', 11: '2-5_de', 12: '2-6_de',
              13: '3-1_de', 14: '3-2_de', 16: '3-4_de', 17: '3-5_de',
              18: '3-6_de'}

URI = re.compile(r'#tutorial:(?:github:)?[Mm]ojang/[Ee]ducation[Cc]ontent'
                 r'/coding-fun/lesson-(\d+)(?:/([A-Za-z0-9_\-]+))?')

TEXT_ENTRIES = ('.mcfunction', '.json', '.lang')


def local_tutorial(folder, name):
    """Path of the German tutorial inside the repository, or None."""
    if not folder:
        return None
    path = os.path.join(ROOT, folder, name + '.md')
    return '%s/%s' % (folder, name) if os.path.isfile(path) else None


def rewrite(text):
    """Return the new text and the list of (old, new) changes."""
    changes = []

    def repl(match):
        lesson = int(match.group(1))
        name = match.group(2) or 'lesson-%d' % lesson
        folder = local_tutorial(LESSON_DIR.get(lesson), name)
        if folder is None:
            return match.group(0)          # no German text: leave it alone
        new = '#tutorial:github:%s/%s/%s' % (OWNER, REPO, folder)
        changes.append((match.group(0), new))
        return new

    return URI.sub(repl, text), changes


def process_world(path, dry_run):
    folder = os.path.basename(os.path.dirname(path))
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        content = {i.filename: z.read(i.filename) for i in infos}

    total = []
    for name, raw in list(content.items()):
        if not name.endswith(TEXT_ENTRIES):
            continue
        try:
            text = raw.decode('utf-8')
        except UnicodeDecodeError:
            continue
        new, changes = rewrite(text)
        if not changes:
            continue
        content[name] = new.encode('utf-8')
        total += [(name, old, new) for old, new in changes]

    print('%s: %d link(s)' % (os.path.basename(path), len(total)))
    for name, old, new in total:
        print('   %-46s %s' % (name, new.split('#tutorial:', 1)[1]))
    if not total:
        return 0
    if dry_run:
        return 1

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.mcworld',
                                      dir=os.path.dirname(path))
    tmp.close()
    try:
        with zipfile.ZipFile(tmp.name, 'w') as out:
            for info in infos:
                if info.filename.endswith('db/LOCK'):
                    continue                # runtime lock, never shipped
                new_info = zipfile.ZipInfo(info.filename, info.date_time)
                new_info.compress_type = info.compress_type or zipfile.ZIP_DEFLATED
                new_info.external_attr = info.external_attr
                out.writestr(new_info, content[info.filename])
        os.replace(tmp.name, path)
    finally:
        if os.path.exists(tmp.name):
            os.remove(tmp.name)
    return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    worlds = sorted(os.path.join(ROOT, d, f)
                    for d in sorted(LESSON_DIR.values())
                    for f in os.listdir(os.path.join(ROOT, d))
                    if f.endswith('.mcworld'))
    changed = 0
    for path in worlds:
        changed += process_world(path, args.dry_run)
    print('\n%d world(s) %s' % (changed, 'would change' if args.dry_run
                                else 'rewritten'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
