// Rebuild a Minecraft world LevelDB from pairs.bin, written by mcworld.py.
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
