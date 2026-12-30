// 1인칭 총 → 3인칭·바닥용 가벼운 총. node lite.mjs <assets/vm> [id …] → assets/vm/lo/<id>.glb
// 뿌리 뼈(root) 아래의 총만 남김 (팔·동작·잔탄 화면 뺌). 이름과 역할 표시는 그대로라 파츠·스킨이 똑같이 맞는다. 모양 오차 약 1mm, 텍스처 512
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url';
import { io, finish } from './assemble.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), imp = (n) => import(pathToFileURL(req.resolve(n))); const { dequantize } = await imp('@gltf-transform/functions'); const { MeshoptSimplifier: MS } = await imp('meshoptimizer'), sharp = req('sharp'); await MS.ready;
const [dir, ...ids] = process.argv.slice(2), ERR = +(process.env.ERR || .001), SIZE = +(process.env.SIZE || 512); fs.mkdirSync(`${dir}/lo`, { recursive: true });
for (const id of ids.length ? ids : fs.readdirSync(dir).filter((f) => f.endsWith('.glb') && f !== 'arms.glb').map((f) => f.slice(0, -4))) {
  const doc = await io.read(`${dir}/${id}.glb`), R = doc.getRoot(); let t0 = 0; await doc.transform(dequantize());
  for (const e of R.listExtensionsUsed()) if (/meshopt|quantization/i.test(e.extensionName)) e.dispose();
  const root = R.listNodes().find((n) => n.getName() === 'root'), sc = R.listScenes()[0], keep = new Set(); (function walk(n) { keep.add(n); n.listChildren().forEach(walk); })(root);
  for (const a of R.listAnimations()) a.dispose(); for (const s of R.listSkins()) s.dispose();
  sc.addChild(root); for (const n of R.listNodes()) if (!keep.has(n) || n.getName() === 'ammo_screen') n.dispose();
  const seen = new Set();
  for (const n of keep) {
    const m = n.isDisposed() ? null : n.getMesh(); if (!m || seen.has(m)) continue; seen.add(m);
    for (const p of m.listPrimitives()) {
      const P = p.getAttribute('POSITION'), N = p.getAttribute('NORMAL'), T = p.getAttribute('TEXCOORD_0'), pos = Float32Array.from(P.getArray()), c = pos.length / 3, at = new Float32Array(c * 5); t0 += p.getIndices().getCount() / 3;
      for (let i = 0; i < c; i++) { const a = N.getElement(i, []), b = T ? T.getElement(i, []) : [0, 0]; at.set([...a, ...b], i * 5); }
      const [I] = MS.simplifyWithAttributes(Uint32Array.from(p.getIndices().getArray()), pos, 3, at, 5, [.25, .25, .25, .6, .6], null, 24, ERR / MS.getScale(pos, 3), ['Permissive']);
      p.getIndices().setArray(I);
    }
  }
  for (const t of R.listTextures()) { const orm = /_orm/.test(t.getName()), s = orm ? SIZE / 2 : SIZE, b = await sharp(Buffer.from(t.getImage())).resize(s, s, { kernel: 'lanczos3' }).webp({ quality: orm ? 82 : 86, effort: 5, smartSubsample: true }).toBuffer(); t.setImage(new Uint8Array(b)).setMimeType('image/webp'); }
  const r = await finish(doc, `${dir}/lo/${id}.glb`, { volume: 'mesh' }); console.log(id, `삼각형 ${Math.round(t0)} → ${r.tris} · ${r.kb}KB`);
}
