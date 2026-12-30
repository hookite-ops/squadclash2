// 구운 팔 → assets/vm/arms.glb : 마디마다 오른손(R_)·왼손(L_, 좌우로 뒤집음) 메시. 총마다 돌릴 각도는 scene extras.rolls
// node arms.mjs <구운 폴더> <출력.glb>
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
import { io, matOf, fxMat, finish } from './assemble.mjs'; import { createRequire } from 'module'; import { pathToFileURL } from 'url';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')); const { Document } = await import(pathToFileURL(req.resolve('@gltf-transform/core')));
const [dir, out] = process.argv.slice(2), here = path.dirname(fileURLToPath(import.meta.url)), src = await io.read(`${dir}/arms_mesh.glb`), doc = new Document(); doc.createBuffer(); const sc = doc.createScene('arms');
const M = await matOf(doc, dir, 'arms', 'arm_shell'), G = fxMat(doc, 'glow_acc', '#38bdf8').setName('arm_glow'); const cache = {};
for (const n of src.getRoot().listNodes()) {
  const m = n.getMesh(); if (!m) continue; const [bone, , , mat] = n.getName().replace(/\.\d+$/, '').split('|'), fore = /^fore([LR])$/.exec(bone);
  for (const sd of 'RL') { if (fore && fore[1] !== sd) continue; const name = `${sd}_${fore ? 'fore' : bone}`, s = sd === 'L' ? -1 : 1, nd = cache[name] || (cache[name] = doc.createNode(name).setMesh(doc.createMesh(name))); if (!nd.listParents().includes(sc)) sc.addChild(nd);
    for (const p of m.listPrimitives()) { const P = Float32Array.from(p.getAttribute('POSITION').getArray()), N = Float32Array.from(p.getAttribute('NORMAL').getArray()), I = Uint32Array.from(p.getIndices().getArray()), T = p.getAttribute('TEXCOORD_0');
      for (let i = 0; i < P.length; i++) P[i] *= 0.001; if (s < 0) { for (let i = 0; i < P.length; i += 3) { P[i] = -P[i]; N[i] = -N[i]; } for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } }
      const buf = doc.getRoot().listBuffers()[0], q = doc.createPrimitive().setMaterial(mat ? G : M).setAttribute('POSITION', doc.createAccessor().setType('VEC3').setArray(P).setBuffer(buf)).setAttribute('NORMAL', doc.createAccessor().setType('VEC3').setArray(N).setBuffer(buf)).setIndices(doc.createAccessor().setType('SCALAR').setArray(I).setBuffer(buf));
      if (T && !mat) q.setAttribute('TEXCOORD_0', doc.createAccessor().setType('VEC2').setArray(Float32Array.from(T.getArray())).setBuffer(buf)); nd.getMesh().addPrimitive(q); } } }
sc.setExtras({ rolls: JSON.parse(fs.readFileSync(path.join(here, 'arms_roll.json'))) });
const r = await finish(doc, out); console.log('arms', `삼각형 ${r.tris} · ${r.kb}KB`);
