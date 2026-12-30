// 스킨 장식 묶기: node kits.mjs <kits_raw.glb> <출력.glb>   (GT = gltf-transform 이 깔린 폴더)
// 노드 이름 = 스킨|자리|움직임|재질 (mm · z 위). 텍스처는 없고, 재질은 게임이 스킨마다 만들어 입힌다 (public/kits.js)
import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import { io, addMesh, finish } from './assemble.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), { Document } = await import(pathToFileURL(req.resolve('@gltf-transform/core')));
const [src0, out] = process.argv.slice(2), src = await io.read(src0), doc = new Document(), I4 = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1], M = {}; doc.createBuffer(); const sc = doc.createScene('kits');
for (const o of src.getRoot().listNodes()) { const m = o.getMesh(); if (!m) continue; const nm = o.getName().replace(/\.\d+$/, ''), [skin, slot, anim, mat] = nm.split('|'); if (!mat) { console.log('이름이 이상함', nm); continue; }
  addMesh(doc, m, sc, I4, M[mat] || (M[mat] = doc.createMaterial('kit_' + mat)), `${skin}-${slot}-${anim || '0'}-${mat}`, { skin, slot, anim: anim || '', mat }); }
const r = await finish(doc, out, { volume: 'mesh' }); console.log(`장식 삼각형 ${r.tris} · ${r.kb}KB`);
