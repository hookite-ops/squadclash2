// 휴대폰용 모델: 안에 든 그림만 절반 크기로 (뼈·동작은 그대로, 도형은 6만 삼각형이 넘을 때만 줄임) → public/assets/m/ 아래 같은 이름
// GT=<gltf-transform·sharp 가 깔린 폴더> node tools/blender/mobile.mjs [파일 …]   (빈칸이면 전부. 무기·소품을 다시 만들면 같이 다시 돌림)
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { fileURLToPath, pathToFileURL } from 'url'; import os from 'os';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), sharp = req('sharp'), A = process.env.ASSETS || path.join(path.dirname(fileURLToPath(import.meta.url)), '../../public/assets');
const ls = (d, ok = () => true) => fs.readdirSync(path.join(A, d)).filter((f) => f.endsWith('.glb') && ok(f)).map((f) => path.join(d, f));
const baked = (f) => { const b = fs.readFileSync(path.join(A, 'skins', f)); return !!(JSON.parse(b.subarray(20, 20 + b.readUInt32LE(12))).images || []).length; }; // 텍스처를 구운 스킨 총만
const L = process.argv.length > 2 ? process.argv.slice(2) : ['robot.glb', 'parts.glb', ...ls('props'), ...ls('ops'), ...ls('vm'), ...ls('skins', baked)];
let s0 = 0, s1 = 0;
// 삼각형이 아주 많은 모델은 휴대폰용만 절반 아래로 줄임
const lite = async (b) => { const n = b.readUInt32LE(12), J = JSON.parse(b.subarray(20, 20 + n)); let t = 0; for (const m of J.meshes || []) for (const p of m.primitives) if (p.indices !== undefined) t += J.accessors[p.indices].count / 3; if (t < 60000) return b;
  const { io, finish } = await import('./assemble.mjs'), im = (q) => import(pathToFileURL(req.resolve(q))), { simplify, weld, dequantize } = await im('@gltf-transform/functions'), { MeshoptSimplifier } = await im('meshoptimizer'); await MeshoptSimplifier.ready;
  const doc = await io.readBinary(new Uint8Array(b)); for (const e of doc.getRoot().listExtensionsUsed()) if (/meshopt|quantization/i.test(e.extensionName)) e.dispose();
  await doc.transform(dequantize(), weld(), simplify({ simplifier: MeshoptSimplifier, ratio: 0.42, error: 0.0025 })); const o = path.join(os.tmpdir(), `lite_${process.pid}.glb`), r = await finish(doc, o, { volume: 'mesh' }), d = fs.readFileSync(o); fs.unlinkSync(o); console.log(`  삼각형 ${t} → ${r.tris}`); return d; };
for (const f of L) {
  const b0 = fs.readFileSync(path.join(A, f)), b = await lite(b0), n = b.readUInt32LE(12), J = JSON.parse(b.subarray(20, 20 + n)), bin = b.subarray(20 + n + 8), img = new Map();
  for (const i of J.images || []) { const v = J.bufferViews[i.bufferView], d = bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength), m = await sharp(d).metadata(); if (m.width < 512) continue; const nrm = /nrm|orm/i.test(i.name || '');
    img.set(i.bufferView, await sharp(d).resize(m.width >> 1, m.height >> 1, { kernel: 'lanczos3' }).webp({ quality: nrm ? 86 : 84, effort: 6, smartSubsample: true }).toBuffer()); i.mimeType = 'image/webp'; }
  const out = []; let at = 0; const put = (d) => { const o = at; out.push(d); at += d.length; const p = (8 - (at % 8)) % 8; if (p) { out.push(Buffer.alloc(p)); at += p; } return o; };
  J.bufferViews.forEach((v, k) => { const e = v.extensions && Object.values(v.extensions).find((q) => q.buffer === 0); if (e) e.byteOffset = put(bin.subarray(e.byteOffset || 0, (e.byteOffset || 0) + e.byteLength)); else if (v.buffer === 0) { const d = img.get(k) || bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength); v.byteOffset = put(d); v.byteLength = d.length; } });
  J.buffers[0].byteLength = at; let j = Buffer.from(JSON.stringify(J)); j = Buffer.concat([j, Buffer.alloc((4 - (j.length % 4)) % 4, 32)]);
  const h = Buffer.alloc(20), t = Buffer.alloc(8); h.write('glTF'); h.writeUInt32LE(2, 4); h.writeUInt32LE(20 + j.length + 8 + at, 8); h.writeUInt32LE(j.length, 12); h.write('JSON', 16); t.writeUInt32LE(at, 0); t.write('BIN\0', 4);
  const o = path.join(A, 'm', f), r = Buffer.concat([h, j, t, ...out]); fs.mkdirSync(path.dirname(o), { recursive: true }); fs.writeFileSync(o, r); s0 += b0.length; s1 += r.length;
}
console.log(L.length + '개', (s0 / 1e6).toFixed(1) + 'MB →', (s1 / 1e6).toFixed(1) + 'MB');
