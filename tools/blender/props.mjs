// 구운 맵 소품 묶음 → assets/props/<묶음>.glb. node props.mjs <구운 폴더> <assets 폴더> <묶음> [가까이 오차 m] [멀리 오차 m]
// 노드 = 소품 이름 (멀리용은 @lo). 한 소품 = 메시 하나. 색 자리(COLOR_0): rgb = 스스로 빛나는 색, a = 인스턴스 색을 입힐 곳
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url';
import { io, matOf, finish } from './assemble.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), imp = (n) => import(pathToFileURL(req.resolve(n))); const { Document } = await imp('@gltf-transform/core'); const { MeshoptSimplifier: MS } = await imp('meshoptimizer'); await MS.ready;
const [dir, assets, id, e1 = '.002', e2 = '.03'] = process.argv.slice(2), info = JSON.parse(fs.readFileSync(`${dir}/p_${id}.json`)), src = await io.read(`${dir}/p_${id}_mesh.glb`), U = info.unit || .01;
const hex = (h) => [1, 3, 5].map((i) => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; });
const GLOW = { glow_white: [1, .95, .86], glow_red: [1, .05, .03], glow_amber: [1, .42, .06], glow_acc: hex(info.acc), glow_trit: hex('#39ffb0'), glass: [0, 0, 0], ...(info.glow || {}) };
const P = {};
for (const n of src.getRoot().listNodes()) {
  const m = n.getMesh(); if (!m) continue; const [b, , , gm] = n.getName().replace(/\.\d+$/, '').split('|'), at = (info.at || {})[b] || [0, 0], o = P[b] || (P[b] = { pos: [], nor: [], uv: [], pm: [], idx: [] });
  for (const p of m.listPrimitives()) {
    const A = p.getAttribute('POSITION').getArray(), N = p.getAttribute('NORMAL').getArray(), T = p.getAttribute('TEXCOORD_0'), I = p.getIndices().getArray(), c = A.length / 3, b0 = o.pos.length / 3, k = gm ? [...GLOW[gm], 0] : [0, 0, 0, p.getMaterial().getName() === 'k_paint' ? 1 : 0], t = T && T.getArray();
    for (let i = 0; i < c; i++) { o.pos.push((A[i * 3] - at[0]) * U, A[i * 3 + 2] * U, -(A[i * 3 + 1] - at[1]) * U); o.nor.push(N[i * 3], N[i * 3 + 2], -N[i * 3 + 1]); o.uv.push(t ? t[i * 2] : 0, t ? t[i * 2 + 1] : 0); o.pm.push(...k); }
    for (const i of I) o.idx.push(i + b0);
  }
}
function simp(d, err, flags) {
  const pos = Float32Array.from(d.pos), n = pos.length / 3, W = 9, at = new Float32Array(n * W); for (let i = 0; i < n; i++) at.set([d.nor[i * 3], d.nor[i * 3 + 1], d.nor[i * 3 + 2], d.uv[i * 2], d.uv[i * 2 + 1], ...d.pm.slice(i * 4, i * 4 + 4)], i * W);
  let I = Uint32Array.from(d.idx); const sc = MS.getScale(pos, 3); [I] = MS.simplifyWithAttributes(I, pos, 3, at, W, [.3, .3, .3, 1, 1, 1, 1, 1, 1], null, 12, err / sc, flags);
  const map = new Map(), o = { pos: [], nor: [], uv: [], pm: [], idx: [] }; for (const v of I) { let k = map.get(v); if (k === undefined) { k = map.size; map.set(v, k); for (const [q, w] of [['pos', 3], ['nor', 3], ['uv', 2], ['pm', 4]]) for (let j = 0; j < w; j++) o[q].push(d[q][v * w + j]); } o.idx.push(k); } return o;
}
const doc = new Document(), buf = doc.createBuffer(), sc = doc.createScene('props'), mat = await matOf(doc, dir, 'p_' + id, 'body', { qc: 82, qr: 78 }), log = [];
for (const [b, d0] of Object.entries(P)) for (const [tag, err, fl] of [['', +e1, []], ['@lo', +e2, ['Permissive', 'Prune']]]) {
  const d = simp(d0, err * ((info.err || {})[b] || 1), fl), a = (ty, v, norm) => doc.createAccessor().setType(ty).setArray(v).setNormalized(!!norm).setBuffer(buf); if (!d.idx.length) continue;
  const p = doc.createPrimitive().setMaterial(mat).setAttribute('POSITION', a('VEC3', Float32Array.from(d.pos))).setAttribute('NORMAL', a('VEC3', Float32Array.from(d.nor))).setAttribute('TEXCOORD_0', a('VEC2', Float32Array.from(d.uv))).setAttribute('COLOR_0', a('VEC4', Uint8Array.from(d.pm, (v) => Math.round(v * 255)), true)).setIndices(a('SCALAR', Uint32Array.from(d.idx)));
  sc.addChild(doc.createNode(b + tag).setMesh(doc.createMesh(b + tag).addPrimitive(p))); log.push(`${b}${tag} ${d.idx.length / 3}`);
}
fs.mkdirSync(`${assets}/props`, { recursive: true }); const r = await finish(doc, `${assets}/props/${id}.glb`, { volume: 'mesh' }); console.log(`${id}.glb ${r.kb}KB ·`, log.join(' · '));
