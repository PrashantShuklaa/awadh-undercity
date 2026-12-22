// Packs each landmark model (data/lm_<name>.json) into data/lm_<name>.mbin, about half the
// download: the same quantized arrays, meshopt-encoded (lossless), then gzipped.
//   cd tools/lm-pack && npm install && node pack.mjs
// File: gzip( "LMB1", u32 header length, header JSON, vertex streams..., index stream ).
// The game decodes it in its loader worker (data/meshopt_decoder.js) and falls back to the
// .json file if anything is missing (old browsers without DecompressionStream).
import { MeshoptEncoder } from 'meshoptimizer';
import fs from 'fs'; import path from 'path'; import zlib from 'zlib'; import { fileURLToPath } from 'url';

const DATA = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', '..', 'data');
// [key in the json, bytes per vertex there, stride in the .mbin (meshopt wants a multiple of 4)]
const STREAMS = [['p', 6, 8], ['N', 3, 4], ['u', 4, 4], ['c', 4, 4], ['l', 1, 4]];
await MeshoptEncoder.ready;
const b64 = s => { const b = Buffer.from(s, 'base64'); return new Uint8Array(b.buffer, b.byteOffset, b.length) };
let before = 0, after = 0;
for (const f of fs.readdirSync(DATA).filter(f => /^lm_.*\.json$/.test(f)).sort()) {
  const e = JSON.parse(fs.readFileSync(path.join(DATA, f)));
  if (e.w) { console.log('skip (skinned)', f); continue }
  const n = e.n, ib = b64(e.i);
  const I = Uint32Array.from(n > 65535 ? new Uint32Array(ib.buffer, ib.byteOffset, ib.length / 4) : new Uint16Array(ib.buffer, ib.byteOffset, ib.length / 2));
  const [remap, m] = MeshoptEncoder.reorderMesh(I, true, true);   // vertex order that encodes well; I is rewritten
  const parts = [], s = [];
  for (const [k, from, to] of STREAMS) {
    const src = b64(e[k]), out = new Uint8Array(m * to);
    for (let v = 0; v < n; v++) if (remap[v] !== 0xffffffff) out.set(src.subarray(v * from, v * from + from), remap[v] * to);
    const enc = MeshoptEncoder.encodeVertexBuffer(out, m, to);
    parts.push(enc); s.push([k, to, enc.length]);
  }
  const encI = MeshoptEncoder.encodeIndexBuffer(new Uint8Array(I.buffer), I.length, 4);
  const head = Buffer.from(JSON.stringify({ n: m, ni: I.length, il: encI.length, s, q: e.q || 50, uq: e.uq || 64, x: e.x, z: e.z, h: e.h }));
  const pre = Buffer.alloc(8); pre.write('LMB1', 0, 'latin1'); pre.writeUInt32LE(head.length, 4);
  const gz = zlib.gzipSync(Buffer.concat([pre, head, ...parts.map(p => Buffer.from(p)), Buffer.from(encI)]), { level: 9 });
  const out = path.join(DATA, f.replace(/\.json$/, '.mbin'));
  fs.writeFileSync(out, gz);
  const was = zlib.gzipSync(fs.readFileSync(path.join(DATA, f)), { level: 9 }).length;
  before += was; after += gz.length;
  console.log(f.padEnd(20), `${(was / 1e3).toFixed(0)} kB gzipped json -> ${(gz.length / 1e3).toFixed(0)} kB`);
}
console.log(`all: ${(before / 1e6).toFixed(1)} MB -> ${(after / 1e6).toFixed(1)} MB`);
