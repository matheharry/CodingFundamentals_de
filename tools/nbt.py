"""Minimal little-endian NBT (Bedrock) parse/serialize.

Strings are kept as raw bytes, so untouched data round-trips byte for byte;
callers must compare parse->serialize output with the original before editing.
"""
import struct


def rd(fmt, b, i):
    return struct.unpack_from(fmt, b, i)[0], i + struct.calcsize(fmt)


def parse_payload(b, i, tag):
    if tag == 1:
        return b[i:i + 1], i + 1
    if tag == 2:
        return b[i:i + 2], i + 2
    if tag == 3:
        return b[i:i + 4], i + 4
    if tag == 4:
        return b[i:i + 8], i + 8
    if tag == 5:
        return b[i:i + 4], i + 4
    if tag == 6:
        return b[i:i + 8], i + 8
    if tag == 7:
        n, i = rd('<i', b, i)
        return b[i:i + n], i + n
    if tag == 8:
        n, i = rd('<H', b, i)
        return b[i:i + n], i + n
    if tag == 9:
        sub = b[i]
        n, i = rd('<i', b, i + 1)
        items = []
        for _ in range(max(n, 0)):
            val, i = parse_payload(b, i, sub)
            items.append(val)
        return (sub, items), i
    if tag == 10:
        items = []
        while True:
            t = b[i]
            i += 1
            if t == 0:
                return items, i
            n, i = rd('<H', b, i)
            name = b[i:i + n]
            i += n
            val, i = parse_payload(b, i, t)
            items.append((name, t, val))
    if tag == 11:
        n, i = rd('<i', b, i)
        return b[i:i + 4 * n], i + 4 * n
    if tag == 12:
        n, i = rd('<i', b, i)
        return b[i:i + 8 * n], i + 8 * n
    raise ValueError('unknown tag %d' % tag)


def serialize_payload(tag, val):
    if tag in (1, 2, 3, 4, 5, 6, 7, 11, 12):
        return val
    if tag == 8:
        return struct.pack('<H', len(val)) + val
    if tag == 9:
        sub, items = val
        return (bytes([sub]) + struct.pack('<i', len(items))
                + b''.join(serialize_payload(sub, x) for x in items))
    if tag == 10:
        out = b''
        for name, t, v in val:
            out += bytes([t]) + struct.pack('<H', len(name)) + name
            out += serialize_payload(t, v)
        return out + bytes([0])
    raise ValueError('unknown tag %d' % tag)


def parse_compound_body(b):
    """parse the inside of a TAG_Compound (no leading tag/name, End included)"""
    items, consumed = parse_payload(b, 0, 10)
    return items, consumed


def serialize_compound(items, root_name=b''):
    """full NBT root: TAG_Compound with the given name (usually empty)"""
    return (bytes([10]) + struct.pack('<H', len(root_name)) + root_name
            + serialize_payload(10, items))


def _parse_level_body(blob):
    """-> (version, root_name, items) of a level.dat blob"""
    version, length = struct.unpack_from('<II', blob, 0)
    body = blob[8:8 + length]
    if len(body) != length or body[:1] != bytes([10]):
        raise SystemExit('level.dat: no root compound')
    nlen = struct.unpack_from('<H', body, 1)[0]
    root_name = body[3:3 + nlen]
    items, _consumed = parse_payload(body, 3 + nlen, 10)
    if serialize_compound(items, root_name) != body:
        raise SystemExit('level.dat: NBT roundtrip mismatch, refusing to touch it')
    return version, root_name, items


# ---------------------------------------------------------------- level.dat --
class LevelRoot(list):
    """compound items plus the root tag name (some worlds call it 'Data')"""
    root_name = b''


def read_level_dat(path):
    with open(path, 'rb') as fh:
        blob = fh.read()
    version, root_name, items = _parse_level_body(blob)
    root = LevelRoot(items)
    root.root_name = root_name
    return version, root


def write_level_dat(path, version, items):
    body = serialize_compound(items, getattr(items, 'root_name', b''))
    with open(path, 'wb') as fh:
        fh.write(struct.pack('<II', version, len(body)) + body)


def get_strings(items, name):
    """all TAG_String values with this tag name, depth first"""
    found = []
    for tag_name, t, val in items:
        if t == 10:
            found += get_strings(val, name)
        elif t == 8 and tag_name == name:
            found.append(val)
    return found


def set_strings(items, name, value):
    """replace every TAG_String with this tag name; returns how many changed"""
    n = 0
    for idx, (tag_name, t, val) in enumerate(items):
        if t == 10:
            n += set_strings(val, name, value)
        elif t == 8 and tag_name == name:
            items[idx] = (tag_name, t, value)
            n += 1
    return n
