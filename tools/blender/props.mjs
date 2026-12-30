// 구운 맵 소품 묶음 → assets/props/<묶음>.glb. node props.mjs <구운 폴더> <assets 폴더> <묶음> [가까이 오차 m] [중간 오차 m] (멀리는 그 3.4배)
// 노드 = 소품 이름 (중간 거리 @lo, 멀리 @far). 한 소품 = 메시 하나. 색 자리(COLOR_0): rgb = 스스로 빛나는 색, a = 인스턴스 색을 입힐 곳
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url';
import { io, matOf, finish } from './assemble.mjs'; import { Atlas, texel } from './lod.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), imp = (n) => import(pathToFileURL(req.resolve(n))); const { Document } = await imp('@gltf-transform/core'); const { MeshoptSimplifier: MS } = await imp('meshoptimizer'); await MS.ready;
const [dir, assets, id] = process.argv.slice(2), info = JSON.parse(fs.readFileSync(`${dir}/p_${id}.json`)), src = await io.read(`${dir}/p_${id}_mesh.glb`), U = info.unit || .01, [e1 = U * .2, e2 = U * 3] = process.argv.slice(5);
const hex = (h) => [1, 3, 5].map((i) => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; });
const GLOW = { glow_white: [1, .95, .86], glow_red: [1, .05, .03], glow_amber: [1, .42, .06], glow_acc: hex(info.acc), glow_trit: hex('#39ffb0'), glow_beam: [1, .9, .62], glass: [0, 0, 0], ...Object.fromEntries(Object.entries(info.glow || {}).map(([k, v]) => [k, hex(v)])) };
const LIT = { glow_win: .95, glow_wm: .5, glow_wd: .3, glow_sig: 1 }; // 인스턴스 색을 입히는 불빛 (창문·간판)
const LM = new Map(), lim = (A, k) => { let m = LM.get(A); if (!m) LM.set(A, m = {}); if (!m[k]) { let a = 1e9, b = -1e9; for (let i = k; i < A.length; i += 3) { a = Math.min(a, A[i]); b = Math.max(b, A[i]); } m[k] = [a, b]; } return m[k]; };
const P = {};
for (const n of src.getRoot().listNodes()) {
  const m = n.getMesh(); if (!m) continue; const [b, , , gm] = n.getName().replace(/\.\d+$/, '').split('|'), at = (info.at || {})[b] || [0, 0], o = P[b] || (P[b] = { pos: [], nor: [], uv: [], pm: [], idx: [] });
  for (const p of m.listPrimitives()) {
    const A = p.getAttribute('POSITION').getArray(), N = p.getAttribute('NORMAL').getArray(), T = p.getAttribute('TEXCOORD_0'), I = p.getIndices().getArray(), c = A.length / 3, b0 = o.pos.length / 3, FX = /^glow_l/.test(gm || '') ? GLOW[gm] : null, gr = (info.grad || {})[b], k = LIT[gm] || FX ? null : gm ? [...GLOW[gm], 0] : [0, 0, 0, p.getMaterial().getName() === 'k_paint' ? 1 : 0], t = T && T.getArray();
    for (let i = 0; i < c; i++) { o.pos.push((A[i * 3] - at[0]) * U, A[i * 3 + 2] * U, -(A[i * 3 + 1] - at[1]) * U); o.nor.push(N[i * 3], N[i * 3 + 2], -N[i * 3 + 1]); o.uv.push(t ? t[i * 2] : 0, t ? t[i * 2 + 1] : 0); if (k) o.pm.push(...k); else { const zs = lim(A, 2), xs = lim(A, 0), z = A[i * 3 + 2], t = gr ? Math.min(1, Math.max(0, (((z + 1e-4) % gr[0]) - gr[1]) / (gr[2] - gr[1]))) : (z - zs[0]) / (zs[1] - zs[0] || 1), u = Math.abs((A[i * 3] - xs[0]) / (xs[1] - xs[0] || 1) - .5) * 2, q = gm === 'glow_sig' ? 1 : (LIT[gm] || .85) * (.42 + .58 * t ** 1.3) * (gr ? 1 : 1 - .22 * u * u); if (FX) o.pm.push(FX[0] * q, FX[1] * q, FX[2] * q, 0); else o.pm.push(q, q, q, 1); } }
    for (const i of I) o.idx.push(i + b0);
  }
}
const UVK = +(process.env.UVK || .5);
function simp(d, err, flags) {
  const pos = Float32Array.from(d.pos), n = pos.length / 3, W = 9, at = new Float32Array(n * W); for (let i = 0; i < n; i++) at.set([d.nor[i * 3], d.nor[i * 3 + 1], d.nor[i * 3 + 2], d.uv[i * 2], d.uv[i * 2 + 1], ...d.pm.slice(i * 4, i * 4 + 4)], i * W);
  let I = Uint32Array.from(d.idx); const sc = MS.getScale(pos, 3), uw = UVK * texel(d) / sc; [I] = MS.simplifyWithAttributes(I, pos, 3, at, W, [.3, .3, .3, uw, uw, 1, 1, 1, 1], null, 12, err / sc, flags); // 무늬가 미끄러지는 거리도 모양 오차처럼 잼
  const map = new Map(), o = { pos: [], nor: [], uv: [], pm: [], idx: [] }; for (const v of I) { let k = map.get(v); if (k === undefined) { k = map.size; map.set(v, k); for (const [q, w] of [['pos', 3], ['nor', 3], ['uv', 2], ['pm', 4]]) for (let j = 0; j < w; j++) o[q].push(d[q][v * w + j]); } o.idx.push(k); } return o;
}
// 벽에 붙는 것: 벽을 보는 뒷면은 영영 안 보이므로 뺌. 멀리용에서는 점보다 가는 창살·덧문 살을 상자로 뺌 (m)
const WALLED = /^(win\d|dn|sg\d|wt|dt)$/, FAR = { wt: [[-.47, .47, .04, 1.11, .019, .06], [-.96, -.62, .06, 1.08, .046, .1], [.62, .96, .06, 1.08, .046, .1]] };
function keep(d, test) { const I = []; for (let i = 0; i < d.idx.length; i += 3) if (test(d.idx[i], d.idx[i + 1], d.idx[i + 2], i)) I.push(d.idx[i], d.idx[i + 1], d.idx[i + 2]); return { ...d, idx: I }; }
const P3 = (d, i) => d.pos.slice(i * 3, i * 3 + 3);
const faceOut = (d) => keep(d, (a, b, c) => { const A = P3(d, a), B = P3(d, b), C = P3(d, c), u = B.map((v, i) => v - A[i]), v = C.map((q, i) => q - A[i]), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]; return n[2] < .75 * Math.hypot(...n); });
const dropIn = (d, [x0, x1, y0, y1, z0, z1]) => keep(d, (...t) => !t.slice(0, 3).every((i) => { const [x, y, z] = P3(d, i); return x >= x0 && x <= x1 && y >= y0 && y <= y1 && -z >= z0 && -z <= z1; })); // 상자 안에 통째로 든 면을 뺌 (z 는 벽에서 나온 거리)
const AT = new Atlas(); for (const d of Object.values(P)) d.at = AT.add({ pos: d.pos, uv: d.uv, idx: d.idx }); // 무늬 조각 지도
const doc = new Document(), buf = doc.createBuffer(), sc = doc.createScene('props'), mat = await matOf(doc, dir, 'p_' + id, 'body', { qc: 82, qr: 78, nsize: 1024 }), log = []; let last = 0;
for (const [b, D0] of Object.entries(P)) for (const [tag, err, fl] of [['', +e1, []], ['@lo', +e2, ['Permissive', 'Prune']], ['@far', +e2 * 3.4, ['Permissive', 'Prune']]]) {
  let d0 = WALLED.test(b) ? faceOut(D0) : D0; if (tag === '@far' && FAR[b]) d0 = FAR[b].reduce(dropIn, d0);
  const d = simp(d0, err * ((info.err || {})[b] || (info.err || {})['*'] || 1), fl), a = (ty, v, norm) => doc.createAccessor().setType(ty).setArray(v).setNormalized(!!norm).setBuffer(buf); if (!d.idx.length || (tag === '@far' && d.idx.length > last * .72)) continue; last = d.idx.length; const nf = tag ? AT.fix(D0.at, d) : 0;
  const p = doc.createPrimitive().setMaterial(mat).setAttribute('POSITION', a('VEC3', Float32Array.from(d.pos))).setAttribute('NORMAL', a('VEC3', Float32Array.from(d.nor))).setAttribute('TEXCOORD_0', a('VEC2', Float32Array.from(d.uv))).setAttribute('COLOR_0', a('VEC4', Uint8Array.from(d.pm, (v) => Math.round(v * 255)), true)).setIndices(a('SCALAR', Uint32Array.from(d.idx)));
  sc.addChild(doc.createNode(b + tag).setMesh(doc.createMesh(b + tag).addPrimitive(p))); log.push(`${b}${tag} ${d.idx.length / 3}${nf ? `(${nf})` : ''}`);
}
fs.mkdirSync(`${assets}/props`, { recursive: true }); const r = await finish(doc, `${assets}/props/${id}.glb`, { volume: 'mesh' }); console.log(`${id}.glb ${r.kb}KB ·`, log.join(' · '));
