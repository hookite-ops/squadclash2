// 스킨 전용 총 압축: node forms.mjs <raw 폴더> <출력 폴더> <스킨>_<총> …   (GT = gltf-transform 이 깔린 폴더)
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import { io } from '../assemble.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), imp = (n) => import(pathToFileURL(req.resolve(n)));
const { prune, quantize, reorder, dedup } = await imp('@gltf-transform/functions'), { EXTMeshoptCompression, KHRMaterialsEmissiveStrength } = await imp('@gltf-transform/extensions'), { MeshoptEncoder } = await imp('meshoptimizer');
const [dir, dst, ...ids] = process.argv.slice(2); let sum = 0;
for (const id of ids) {
  const doc = await io.read(`${dir}/${id}.raw.glb`), sc = doc.getRoot().listScenes()[0], info = sc.getExtras(), es = doc.createExtension(KHRMaterialsEmissiveStrength), buf = doc.getRoot().listBuffers()[0]; let tris = 0, vs = 0;
  if (info.screen) { const S = info.screen, at = (i, j) => [0, 1, 2].map((k) => (S.c[k] + S.u[k] * S.w * i + S.v[k] * S.h * j) * 0.001), N = [S.u[1] * S.v[2] - S.u[2] * S.v[1], S.u[2] * S.v[0] - S.u[0] * S.v[2], S.u[0] * S.v[1] - S.u[1] * S.v[0]], a = (t, d) => doc.createAccessor().setType(t).setArray(d).setBuffer(buf);
    const m = doc.createMaterial('ammo_scr').setBaseColorFactor([0.01, 0.012, 0.014, 1]).setMetallicFactor(0).setRoughnessFactor(0.25).setEmissiveFactor([0.6, 0.8, 1]).setExtension('KHR_materials_emissive_strength', es.createEmissiveStrength().setEmissiveStrength(0.55));
    const p = doc.createPrimitive().setMaterial(m).setAttribute('POSITION', a('VEC3', new Float32Array([...at(-.5, -.5), ...at(.5, -.5), ...at(.5, .5), ...at(-.5, .5)]))).setAttribute('NORMAL', a('VEC3', new Float32Array([...N, ...N, ...N, ...N]))).setAttribute('TEXCOORD_0', a('VEC2', new Float32Array([0, 1, 1, 1, 1, 0, 0, 0]))).setIndices(a('SCALAR', new Uint32Array([0, 1, 2, 0, 2, 3])));
    sc.addChild(doc.createNode('ammo').setMesh(doc.createMesh('ammo').addPrimitive(p)).setExtras({ bone: S.bone, cat: 'body', node: 'ammo', w: S.w, h: S.h })); delete info.screen; sc.setExtras(info); }
  await doc.transform(dedup(), prune({ keepLeaves: true, keepAttributes: true, keepExtras: true }), reorder({ encoder: MeshoptEncoder }), quantize({ quantizePosition: 14, quantizeNormal: 8, quantizeColor: 8, quantizeTexcoord: 13, quantizationVolume: 'mesh' }));
  doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE });
  const out = `${dst}/${id}.glb`; await io.write(out, doc); for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { tris += p.getIndices().getCount() / 3; vs += p.getAttribute('POSITION').getCount(); } const kb = Math.round(fs.statSync(out).size / 1024); sum += kb; console.log(id.padEnd(22), `삼각형 ${tris} · 점 ${vs} · ${kb}KB`);
}
if (ids.length > 1) console.log('합계', (sum / 1024).toFixed(1) + 'MB');
