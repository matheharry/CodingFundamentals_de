"""Reader for Minecraft Bedrock / Education LevelDB tables (.ldb / SSTable).

Mojang's leveldb fork uses compression type 4 (ZlibRaw, raw deflate without a
header); stock LevelDB cannot read those blocks, so read them by hand.
"""
import struct
import sys
import zlib

MAGIC = 0xdb4775248b80fb57


def uvarint(buf, i):
    r = 0
    s = 0
    while True:
        b = buf[i]
        i += 1
        r |= (b & 0x7F) << s
        if not b & 0x80:
            return r, i
        s += 7


def snappy_decompress(data):
    _ulen, i = uvarint(data, 0)
    out = bytearray()
    n = len(data)
    while i < n:
        tag = data[i]
        i += 1
        t = tag & 3
        if t == 0:  # literal
            ln = tag >> 2
            if ln < 60:
                ln += 1
            else:
                nb = ln - 59
                ln = int.from_bytes(data[i:i + nb], 'little') + 1
                i += nb
            out += data[i:i + ln]
            i += ln
        else:
            if t == 1:
                ln = 4 + ((tag >> 2) & 0x7)
                off = ((tag >> 5) << 8) | data[i]
                i += 1
            elif t == 2:
                ln = 1 + (tag >> 2)
                off = int.from_bytes(data[i:i + 2], 'little')
                i += 2
            else:
                ln = 1 + (tag >> 2)
                off = int.from_bytes(data[i:i + 4], 'little')
                i += 4
            if off == 0 or off > len(out):
                raise ValueError('bad snappy offset')
            start = len(out) - off
            for k in range(ln):
                out.append(out[start + k])
    return bytes(out)


def read_block(f, off, size):
    f.seek(off)
    raw = f.read(size)
    f.seek(off + size)
    ctype = f.read(1)[0]
    f.read(4)  # crc32c, not verified here
    if ctype == 0:
        return raw
    if ctype == 1:
        return snappy_decompress(raw)
    if ctype == 2:
        return zlib.decompress(raw)
    if ctype == 4:  # Mojang leveldb: ZlibRaw
        return zlib.decompress(raw, -15)
    raise ValueError('unknown block compression type %d' % ctype)


def parse_block(data):
    if len(data) < 4:
        return []
    nrestarts = struct.unpack('<I', data[-4:])[0]
    end = len(data) - 4 - 4 * nrestarts
    i = 0
    key = b''
    out = []
    while i < end:
        shared, i = uvarint(data, i)
        unshared, i = uvarint(data, i)
        vlen, i = uvarint(data, i)
        key = key[:shared] + data[i:i + unshared]
        i += unshared
        val = data[i:i + vlen]
        i += vlen
        out.append((key, val))
    return out


def read_handle(buf, i):
    off, i = uvarint(buf, i)
    size, i = uvarint(buf, i)
    return off, size, i


def iter_table(path):
    """yield (internal_key, value); internal_key = user_key + 8 byte trailer"""
    with open(path, 'rb') as f:
        f.seek(0, 2)
        fsize = f.tell()
        if fsize < 48:
            return
        f.seek(fsize - 48)
        footer = f.read(48)
        if struct.unpack('<Q', footer[-8:])[0] != MAGIC:
            raise ValueError('bad magic in %s' % path)
        _, _, i = read_handle(footer, 0)          # metaindex handle (bloom filter)
        ioff, isize, i = read_handle(footer, i)   # index handle
        index = parse_block(read_block(f, ioff, isize))
        for _, handle in index:
            boff, bsize, _ = read_handle(handle, 0)
            for k, v in parse_block(read_block(f, boff, bsize)):
                yield k, v


LOG_BLOCK = 32768


def iter_log(path):
    """yield (internal_key, value) from a LevelDB write-ahead log (.log).

    A log file is a sequence of 32 KiB blocks with 7-byte record headers
    (crc32, length, type).  Logical records are reassembled from FULL or
    FIRST/MIDDLE/LAST fragments.  A record is one write batch: 8 byte
    sequence, 4 byte count, then put/delete entries with varint lengths.
    """
    with open(path, 'rb') as fh:
        data = fh.read()
    records, pending, pos, n = [], b'', 0, len(data)
    while pos + 7 <= n:
        block_left = LOG_BLOCK - (pos % LOG_BLOCK)
        if block_left <= 7:
            pos += block_left
            continue
        length, rtype = struct.unpack_from('<HB', data, pos + 4)
        pos += 7
        if rtype == 0 and length == 0:
            pos += block_left - 7
            continue
        frag = data[pos:pos + length]
        pos += length
        if rtype == 1:                      # FULL
            records.append(frag)
            pending = b''
        elif rtype == 2:                    # FIRST
            pending = frag
        elif rtype == 3:                    # MIDDLE
            pending += frag
        elif rtype == 4:                    # LAST
            pending += frag
            records.append(pending)
            pending = b''
        else:
            raise ValueError('unknown log record type %d in %s' % (rtype, path))
    if pending:
        raise ValueError('unterminated log record in %s' % path)
    for rec in records:
        if len(rec) < 12:
            raise ValueError('short write batch in %s' % path)
        seq, count = struct.unpack_from('<QI', rec, 0)
        i = 12
        for _ in range(count):
            tag = rec[i]
            i += 1
            klen, i = uvarint(rec, i)
            key = rec[i:i + klen]
            i += klen
            if tag == 1:
                vlen, i = uvarint(rec, i)
                value = rec[i:i + vlen]
                i += vlen
            elif tag == 0:
                value = b''
            else:
                raise ValueError('bad write batch tag %d in %s' % (tag, path))
            trailer = struct.pack('<Q', (seq << 8) | tag)
            seq += 1
            yield key + trailer, value
        if i != len(rec):
            raise ValueError('trailing bytes in write batch of %s' % path)


def split_key(internal_key):
    """-> (user_key, sequence, type) with type 1=value, 0=deletion"""
    user, trailer = internal_key[:-8], internal_key[-8:]
    raw = int.from_bytes(trailer, 'little')
    return user, raw >> 8, raw & 0xFF


if __name__ == '__main__':
    for p in sys.argv[1:]:
        for k, v in iter_table(p):
            print(repr(k), '=>', repr(v[:200]))
