// 구운 로봇 → assets/robot.glb (텍스처 포함) + robot_lo.glb (먼 거리용, 메시만) · 요원 장비 → assets/ops/<요원>.glb (가까이 + 이름 끝에 @lo 가 붙은 멀리용)
// node robot.mjs <구운 폴더> <assets 폴더> <holds.json>   ·   node robot.mjs <구운 폴더> <assets 폴더> --op <요원>
// 노드 이름 = 마디__재질 (armor 그림이 입혀지는 장갑 · mech 뼈대 · visor · glow). 몸은 선 자세(m, y 위, 앞 -z), 손 마디는 뼈 좌표. 왼쪽은 오른쪽을 뒤집어 만듦
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url';
import { io, matOf, finish } from './assemble.mjs'; import { Atlas, texel } from './lod.mjs';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), imp = (n) => import(pathToFileURL(req.resolve(n))); const { Document } = await imp('@gltf-transform/core'); const { MeshoptSimplifier: MS } = await imp('meshoptimizer'); await MS.ready;
const [dir, assets, holdf, opid] = process.argv.slice(2), op = holdf === '--op' ? opid : null, src = await io.read(`${dir}/${op ? 'op_' + op : 'robot'}_mesh.glb`);
const HANDS = /^(hand|index[123]|middle[123]|ring[123]|pinky[123]|thumb[123])$/;
const P = {}; // 마디__재질 → {pos, nor, uv, idx}
const put = (k, d) => { const o = P[k] || (P[k] = { pos: [], nor: [], uv: [], idx: [] }), b = o.pos.length / 3; for (const n of ['pos', 'nor', 'uv']) for (let i = 0; i < d[n].length; i++) o[n].push(d[n][i]); for (const i of d.idx) o.idx.push(i + b); };
for (const n of src.getRoot().listNodes()) {
  const m = n.getMesh(); if (!m) continue; const [seg, , name, mat] = n.getName().replace(/\.\d+$/, '').split('|');
  for (const p of m.listPrimitives()) {
    const A = p.getAttribute('POSITION').getArray(), N = p.getAttribute('NORMAL').getArray(), T = p.getAttribute('TEXCOORD_0'), I = Array.from(p.getIndices().getArray()), c = A.length / 3, hand = HANDS.test(seg), d = { pos: new Float32Array(c * 3), nor: new Float32Array(c * 3), uv: T && !mat ? Float32Array.from(T.getArray()) : new Float32Array(c * 2), idx: I };
    for (let i = 0; i < c; i++) { const x = A[i * 3] / 1000, y = A[i * 3 + 1] / 1000, z = A[i * 3 + 2] / 1000, a = N[i * 3], b = N[i * 3 + 1], e = N[i * 3 + 2]; d.pos.set(hand ? [x, y, z] : [x, z, -y], i * 3); d.nor.set(hand ? [a, b, e] : [a, e, -b], i * 3); }
    const kind = mat ? (mat === 'visor' ? 'visor' : mat === 'glow_white' ? 'hot' : 'glow') : p.getMaterial().getName().replace('k_', ''), base = seg.replace(/R$/, ''), sided = hand || /R$/.test(seg);
    put(`${base}${sided ? 'R' : ''}__${kind}`, d);
    if (sided) { const q = { pos: d.pos.slice(), nor: d.nor.slice(), uv: d.uv, idx: d.idx.slice() }; for (let i = 0; i < c; i++) { q.pos[i * 3] *= -1; q.nor[i * 3] *= -1; } for (let i = 0; i < q.idx.length; i += 3) { const t = q.idx[i]; q.idx[i] = q.idx[i + 1]; q.idx[i + 1] = t; } put(`${base}L__${kind}`, q); }
  }
}
// 무늬 조각 지도 (왼쪽은 오른쪽과 같은 자리를 쓰므로 따로)
const AT = [new Atlas(), new Atlas()], atlas = (k) => AT[/L__/.test(k) ? 1 : 0]; for (const [k, d] of Object.entries(P)) if (/__(armor|mech|body)$/.test(k)) d.at = atlas(k).add({ pos: d.pos, uv: d.uv, idx: d.idx });
// 줄이기: 텍스처 자리·법선을 지키면서. err = 허용 오차 (m)
function simp(d, ratio, err, flags = []) {
  const pos = Float32Array.from(d.pos), n = pos.length / 3, at = new Float32Array(n * 5); for (let i = 0; i < n; i++) { at.set([d.nor[i * 3], d.nor[i * 3 + 1], d.nor[i * 3 + 2], d.uv[i * 2], d.uv[i * 2 + 1]], i * 5); }
  let I = Uint32Array.from(d.idx); const sc = MS.getScale(pos, 3), want = Math.max(12, Math.floor(I.length * ratio / 3) * 3);
  const uw = flags.length && d.at !== undefined ? .5 * texel(d) / sc : 1.2; [I] = MS.simplifyWithAttributes(I, pos, 3, at, 5, [.35, .35, .35, uw, uw], null, want, err / sc, flags);
  const map = new Map(), o = { pos: [], nor: [], uv: [], idx: [] }; for (const v of I) { let k = map.get(v); if (k === undefined) { k = map.size; map.set(v, k); o.pos.push(pos[v * 3], pos[v * 3 + 1], pos[v * 3 + 2]); o.nor.push(d.nor[v * 3], d.nor[v * 3 + 1], d.nor[v * 3 + 2]); o.uv.push(d.uv[v * 2], d.uv[v * 2 + 1]); } o.idx.push(k); } return o; }
async function write(out, levels, o = {}) { // levels = [{ratio, err, flags, tag}]
  const doc = new Document(), buf = doc.createBuffer(), sc = doc.createScene('robot'), M = {}; const by = {}, T = levels.map(() => 0);
  const mat = async (k) => M[k] || (M[k] = o.tex && !Object.keys(M).some((x) => x === 'armor' || x === 'body') && (k === 'armor' || k === 'body') ? await matOf(doc, dir, o.tex, k, { qc: 84, qr: 80, nsize: o.tex === 'robot' ? 0 : 1024 }) : doc.createMaterial(k));
  for (const [li, L] of levels.entries()) for (const [k, d0] of Object.entries(P)) { const [seg, kind] = k.split('__'), d = simp(d0, L.ratio, L.err, L.flags), nf = (L.flags || []).length && d0.at !== undefined && d.idx.length ? atlas(k).fix(d0.at, d) : 0, a = (ty, v) => doc.createAccessor().setType(ty).setArray(v).setBuffer(buf); if (!d.idx.length) continue;
    const p = doc.createPrimitive().setMaterial(await mat(kind)).setAttribute('POSITION', a('VEC3', Float32Array.from(d.pos))).setAttribute('NORMAL', a('VEC3', Float32Array.from(d.nor))).setIndices(a('SCALAR', Uint32Array.from(d.idx))); if (/^(armor|mech|body)$/.test(kind)) p.setAttribute('TEXCOORD_0', a('VEC2', Float32Array.from(d.uv)));
    const n = k + (L.tag || ''); sc.addChild(doc.createNode(n).setMesh(doc.createMesh(n).addPrimitive(p))); T[li] += d.idx.length / 3; const b = seg.replace(/[RL]$/, ''); if (!li) by[b] = (by[b] || 0) + d.idx.length / 3; }
  if (o.extras) sc.setExtras(o.extras);
  const r = await finish(doc, out, { volume: 'mesh' }); console.log(path.basename(out), `삼각형 ${T.join(' + ')} · ${r.kb}KB`, o.tex ? JSON.stringify(by) : ''); }
const FAR = { ratio: .02, err: +(process.env.FARE || (process.argv[4] === '--op' ? .012 : .006)), flags: ['Permissive', 'Prune'] }, NEAR = { ratio: .02, err: +(process.env.NEARE || .0008) };
if (op) { fs.mkdirSync(`${assets}/ops`, { recursive: true }); const info = JSON.parse(fs.readFileSync(`${dir}/op_${op}.json`)); await write(`${assets}/ops/${op}.glb`, [NEAR, { ...FAR, tag: '@lo' }], { tex: 'op_' + op, extras: { hide: info.hide } }); }
else { await write(`${assets}/robot.glb`, [{ ratio: .02, err: .00055 }], { tex: 'robot', extras: { holds: JSON.parse(fs.readFileSync(holdf)) } }); await write(`${assets}/robot_lo.glb`, [FAR]); }
