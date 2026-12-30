// 구운 부착물 → 게임용 assets/parts.glb   node parts.mjs <구운 폴더> <출력.glb>
// 노드 p_<id> 아래에 본체(parts_plain) · 빛(pt_glow) · 유리(pt_lens). 앞이 -Z, 위가 +Y
import fs from 'fs'; import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import path from 'path';
import { io, matOf, fxMat, addMesh, finish } from './assemble.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), { Document } = await import(pathToFileURL(req.resolve('@gltf-transform/core')));
const [dir, out, size] = process.argv.slice(2), src = await io.read(`${dir}/parts_mesh.glb`), info = JSON.parse(fs.readFileSync(`${dir}/parts.json`)), doc = new Document(); doc.createBuffer();
const sc = doc.createScene('parts'), M = await matOf(doc, dir, 'parts', 'parts_plain', { qc: 86, qr: 80, qn: 86, size: size ? +size : 0 }), G = fxMat(doc, 'glow_acc', info.acc).setName('pt_glow'), L = fxMat(doc, 'glass', info.acc).setName('pt_lens'), top = {}; let n = 0;
for (const nd of src.getRoot().listNodes()) {
  const m = nd.getMesh(); if (!m) continue; const [bone, , name, mat] = nd.getName().replace(/\.\d+$/, '').split('|'), o = info.off[bone].map((v) => v * 0.001);
  const T = [1, 0, 0, 0, 0, 0, -1, 0, 0, 1, 0, 0, -o[0], -o[2], o[1], 1]; // (x, y앞, z위) → (x, z, -y), 떼어 놓은 만큼 되돌림
  const p = top[bone] || (top[bone] = doc.createNode(bone)); if (!p.listParents().includes(sc)) sc.addChild(p);
  const mm = !mat ? M : mat === 'glass' ? L : G; addMesh(doc, m, p, T, mm, bone + (!mat ? '_body' : mat === 'glass' ? '_lens' : '_glow'), undefined); n++;
}
const r = await finish(doc, out); console.log('부착물', Object.keys(top).length, '· 메시', n, '· 삼각형', r.tris, '·', r.kb + 'KB');
