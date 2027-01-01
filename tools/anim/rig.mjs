// 1인칭 동작 제작 도구: 총 · 두 손 · 손가락 · 부품 · 카메라를 따로 움직이고 팔은 역운동학으로 맞춰 60fps 로 구움
// 자리: x 오른쪽 · y 앞(총구) · z 위 (m, 도). 총은 대기 자세에서 벗어난 만큼, 손은 총('gun') 또는 허공('air') 기준
// GT = gltf-transform 이 깔린 폴더
import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import path from 'path'; import fs from 'fs';
import * as THREE from '../../public/vendor/three.module.js';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')), imp = (n) => import(pathToFileURL(req.resolve(n)));
const { NodeIO, Document } = await imp('@gltf-transform/core'), { ALL_EXTENSIONS, EXTMeshoptCompression } = await imp('@gltf-transform/extensions'), { resample, prune, dedup } = await imp('@gltf-transform/functions'), { MeshoptDecoder, MeshoptEncoder } = await imp('meshoptimizer');
await MeshoptDecoder.ready; await MeshoptEncoder.ready;
export const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
export const V = (x, y, z) => new THREE.Vector3(x, y, z), Q = () => new THREE.Quaternion(), D = Math.PI / 180;
const X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1);
export const rot = (r) => { const [p = 0, y = 0, o = 0] = r || []; return Q().setFromAxisAngle(Z, y * D).multiply(Q().setFromAxisAngle(X, p * D)).multiply(Q().setFromAxisAngle(Y, o * D)); }; // [들기, 왼쪽으로 돌리기, 오른쪽으로 기울이기]
const FING = ['thumb', 'index', 'middle', 'ring', 'pinky'], HZ = [15, 16, 14, 12.5, 11], LAG = [0, 0, 0.021, 0.034, 0.057], TIP = { thumb: 0.027, index: 0.022, middle: 0.024, ring: 0.022, pinky: 0.018 };
const align = (a, b) => (a.dot(b) < 0 ? Q().set(-b.x, -b.y, -b.z, -b.w) : b.clone());
export const mj = (u) => (u <= 0 ? 0 : u >= 1 ? 1 : u * u * u * (10 - 15 * u + 6 * u * u));

// 시간표: [{t, v(값 배열 또는 t→배열), stop, k(다음까지 곡선: 'in' 점점 빠르게 · 'out' 점점 느리게)}] — 멈춤(stop)이 아니면 멈추지 않고 지나감
export function track(keys, dim) {
  const K = keys.slice().sort((a, b) => a.t - b.t).filter((k, i, A) => !A[i + 1] || A[i + 1].t - k.t > 1e-4), at = (k, t) => (typeof k.v === 'function' ? k.v(t) : k.v);
  return (t) => {
    if (t <= K[0].t) return at(K[0], t).slice(); const n = K.length; if (t >= K[n - 1].t) return at(K[n - 1], t).slice();
    let i = 0; while (K[i + 1].t < t) i++; const a = K[i], b = K[i + 1], h = b.t - a.t; let u = (t - a.t) / h; const A = at(a, t), B = at(b, t);
    if (a.k === 'in') u = u * u * (0.35 + 0.65 * u); else if (a.k === 'out') u = 1 - (1 - u) * (1 - u) * (0.35 + 0.65 * (1 - u));
    const m = (j, end) => { const k = K[j]; if (k.stop || j === 0 || j === n - 1 || a.k) return null; const p = K[j - 1], q = K[j + 1], P = at(p, t), R = at(q, t), C = at(k, t); return C.map((c, d) => { const l = (c - P[d]) / (k.t - p.t), r = (R[d] - c) / (q.t - k.t); return l * r <= 0 ? 0 : (3 * (k.t - p.t + q.t - k.t)) / ((2 * (q.t - k.t) + (k.t - p.t)) / l + ((q.t - k.t) + 2 * (k.t - p.t)) / r); }); };
    const ma = m(i), mb = m(i + 1), u2 = u * u, u3 = u2 * u, out = [];
    if (a.k) { for (let d = 0; d < A.length; d++) out.push(A[d] + (B[d] - A[d]) * u); return out; }
    for (let d = 0; d < A.length; d++) out.push((2 * u3 - 3 * u2 + 1) * A[d] + (u3 - 2 * u2 + u) * h * (ma ? ma[d] : 0) + (3 * u2 - 2 * u3) * B[d] + (u3 - u2) * h * (mb ? mb[d] : 0));
    return out;
  };
}
// 용수철로 뒤따르기 (무게감) + 사건의 충격
export function follow(fn, dur, fps, hz, z, kicks = [], sub = 8) { // hz 는 채널마다
  const n = Math.round(dur * fps), x = fn(0), v = x.map(() => 0), out = [], h = 1 / fps / sub, K = kicks.slice().sort((a, b) => a.t - b.t); let k = 0;
  for (let f = 0; f <= n; f++) {
    out.push(x.slice());
    for (let s = 0; s < sub; s++) { const t = f / fps + s * h, g = fn(t); while (k < K.length && K[k].t <= t) { K[k].v.forEach((q, d) => (v[d] += q)); k++; } for (let d = 0; d < x.length; d++) { const w = 2 * Math.PI * (hz[d] || hz[hz.length - 1]); v[d] += (w * w * (g[d] - x[d]) - 2 * z * w * v[d]) * h; x[d] += v[d] * h; } }
  }
  return out;
}
const ROLL = JSON.parse(fs.readFileSync(new URL('../blender/arms_roll.json', import.meta.url)));
// 사람 손의 관절 한계(도). 이보다 더 굽거나 뒤로 젖히지 않음
export const LIM = { finger: [[-10, 92], [3, 106], [2, 70], [-22, 24], [0, 0]], thumb: [[-4, 88], [-4, 58], [-4, 74], [-18, 68], [-60, 60]] };
const limit = (f, v) => (f === 'thumb' ? LIM.thumb : LIM.finger).map(([a, b], i) => Math.min(b, Math.max(a, v[i] || 0)));
const sang = (a, b, ax) => Math.atan2(a.clone().cross(b).dot(ax), a.dot(b)) / D; // ax 둘레로 a→b 각(도)
// 엄지: 방향에 따라 지문이 향하는 쪽이 정해짐 (펴 있으면 옆, 손바닥 앞으로 들면 손가락 끝을 마주 봄)
function thumbPad(S, el, az, d) { const e = el * D, t = Y.clone().multiplyScalar(Math.sin(e)).addScaledVector(S.I, -(0.75 - 0.5 * Math.sin(e))).addScaledVector(S.palm, 0.65 * Math.cos(e)); return t.addScaledVector(d, -t.dot(d)).normalize(); }
const thumbDir = (S, el, az) => Y.clone().multiplyScalar(Math.cos(el * D) * Math.cos(az * D)).addScaledVector(S.I, Math.cos(el * D) * Math.sin(az * D)).addScaledVector(S.palm, Math.sin(el * D));
const frame = (d, h) => Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(d.clone().cross(h), d, h));
function thumbQ(S, G, v) { const d0 = thumbDir(S, v[0], v[3]), pad = thumbPad(S, v[0], v[3], d0).applyAxisAngle(d0, (v[4] || 0) * D), h = d0.clone().cross(pad), W = []; let d = d0; for (let j = 0; j < 3; j++) { if (j) d = d.clone().applyAxisAngle(h, v[j] * D); W.push(frame(d, h).multiply(frame(Y.clone(), G.hl[j]).invert())); } return [W[0], W[0].clone().invert().multiply(W[1]), W[1].clone().invert().multiply(W[2])]; }
function thumbOf(S, G, q) { const w1 = q[0], w2 = w1.clone().multiply(q[1]), w3 = w2.clone().multiply(q[2]), d = [w1, w2, w3].map((x) => Y.clone().applyQuaternion(x)), h = G.hl[0].clone().applyQuaternion(w1), el = Math.asin(Math.max(-1, Math.min(1, d[0].dot(S.palm)))) / D, az = Math.atan2(d[0].dot(S.I), d[0].y) / D; return [el, sang(d[0], d[1], h), sang(d[1], d[2], h), az, sang(thumbPad(S, el, az, d[0]), h.clone().cross(d[0]), d[0])]; }
// GLB 의 동작 읽기 · 그 순간으로 맞추기
export function clips(doc, N) { const cl = {}; for (const a of doc.getRoot().listAnimations()) { const c = (cl[a.getName()] = { dur: 0, ch: [] }); for (const h of a.listChannels()) { const s = h.getSampler(), T = s.getInput().getArray(), o = N[h.getTargetNode().getName()], p = h.getTargetPath(); if (!o || p === 'scale') continue; c.dur = Math.max(c.dur, T[T.length - 1]); c.ch.push({ o, p, T, O: s.getOutput() }); } } return cl; }
const _a = Q(), _b = Q(); function pour(c, t) { for (const { o, p, T, O } of c.ch) { let i = 0; const n = T.length; while (i < n - 2 && T[i + 1] <= t) i++; const u = n < 2 ? 0 : Math.min(1, Math.max(0, (t - T[i]) / (T[i + 1] - T[i] || 1))), a = O.getElement(i, []), b = O.getElement(Math.min(n - 1, i + 1), []); if (p === 'rotation') o.quaternion.copy(_a.fromArray(a)).slerp(_b.fromArray(b), u); else o.position.set(...a.map((x, d) => x + (b[d] - x) * u)); } }
// 두 번째 탄창 자리(mag2): 장전할 때 헌 탄창과 새 탄창이 함께 보이게. 평소에는 안 보이고(크기 0.001) 게임이 장전 때마다 탄창 모양을 채워 넣음
const spareNode = (doc) => { const L = doc.getRoot().listNodes(), f = (n) => L.find((x) => x.getName() === n); if (!f('mag') || f('mag2')) return f('mag2'); const m = f('mag'), par = L.find((x) => x.listChildren().includes(m)), n = doc.createNode('mag2').setTranslation(m.getTranslation()).setRotation(m.getRotation()).setScale([0.001, 0.001, 0.001]); par.addChild(n); return n; };
const spare = (R) => { if (R.N.mag2 || !R.N.mag) return; const n = spareNode(R.doc), o = new THREE.Object3D(); o.name = 'mag2'; o.position.copy(R.N.mag.position); o.quaternion.copy(R.N.mag.quaternion); o.userData.src = n; R.N.mag.parent.add(o); R.N.mag2 = o; R.list.push(o); };
export async function loadRig(id, dir = new URL('../../public/assets/vm/', import.meta.url).pathname) {
  const doc = await io.read(`${dir}${id}.glb`), N = {}, list = [];
  const mk = (n, p) => { const o = new THREE.Object3D(); o.name = n.getName(); o.position.fromArray(n.getTranslation()); o.quaternion.fromArray(n.getRotation()); o.userData.src = n; p.add(o); if (!n.getMesh()) { N[o.name] = o; list.push(o); } n.listChildren().forEach((c) => mk(c, o)); };
  const top = new THREE.Object3D(); doc.getRoot().listScenes()[0].listChildren().forEach((n) => mk(n, top)); const cl = {};
  Object.assign(cl, clips(doc, N)); const play = (c, t) => { pour(c, t); top.updateMatrixWorld(true); }, set = (name, t) => play(cl[name], t);
  const R = { id, N, top, set, play, clips: cl, list, doc, fx: { resample, prune, dedup } };
  set('Idle', 0); const root = N.root, w = (o) => ({ p: o.getWorldPosition(V()), q: o.getWorldQuaternion(Q()) }); R.q0 = Q().setFromAxisAngle(X, -Math.PI / 2); // 제작 축 → 모델 축
  R.idle = w(root); R.d0 = R.q0.clone().invert().multiply(R.idle.q); const rel = (o) => { const a = w(o); return { p: root.worldToLocal(a.p.clone()), q: R.idle.q.clone().invert().multiply(a.q) }; };
  R.hand = { l: rel(N.l_hand), r: rel(N.r_hand) }; R.part = {}; spare(R); for (const k of ['mag', 'mag2', 'charging', 'cover', 'bolt', 'slide', 'trigger', 'magrel', 'shell', 'cyl', 'barrels', 'hammer', 'lever', 'pump']) if (N[k]) R.part[k] = { p: N[k].position.clone(), q: N[k].quaternion.clone(), par: N[k].parent };
  // 팔: 마디 길이 · 쉬는 자세의 굽힘 면에 대한 뼈 비틀림
  R.arm = {}; for (const s of ['l', 'r']) { const U = N[s + '_upper'], F = N[s + '_fore'], H = N[s + '_hand'], u = w(U), f = w(F), h = w(H), a = f.p.clone().sub(u.p), b = h.p.clone().sub(f.p), nn = a.clone().cross(b).normalize(), fr = (d) => Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(nn, d.clone().normalize(), nn.clone().cross(d).normalize()));
    R.arm[s] = { l1: a.length(), l2: b.length(), sh: u.p.clone(), up: U.parent, el: f.p.clone().sub(u.p.clone().lerp(h.p, 0.5)).normalize(), ou: fr(a).invert().multiply(u.q), of: fr(b).invert().multiply(f.q), hf: f.q.clone().invert().multiply(h.q) }; }
  // 손가락: 경첩 축은 모델의 마디 원통 방향(arms_roll.json)에서 얻음 · 지금 굽은 정도 · 손바닥 쪽(P) · 검지 쪽(I)
  const roll = ROLL[id] || {}; R.fing = {};
  for (const s of ['l', 'r']) { const H = N[s + '_hand'], hq = w(H).q, hi = hq.clone().invert(), F = {}, sg = s === 'l' ? -1 : 1, pp = (n) => N[`${s}_${n}`].getWorldPosition(V()).sub(w(H).p).applyQuaternion(hi), I = pp('index1').sub(pp('pinky1')); I.y = 0; I.normalize(); const palm = s === 'l' ? Y.clone().cross(I) : I.clone().cross(Y);
    for (const f of FING) { const b = [1, 2, 3].map((k) => N[`${s}_${f}${k}`]); if (!b[0]) continue; const hl = [1, 2, 3].map((k) => { const a = (roll[`${s}_${f}${k}`] || 0) * D; return V(Math.sin(a) * sg, 0, Math.cos(a) * sg); }); F[f] = { b, hl, q: b.map((o) => o.quaternion.clone()) }; }
    const S = R.fing[s] = { F, palm, side: Y.clone().cross(palm), I };
    for (const f in F) { const G = F[f], d = G.b.map((o) => Y.clone().applyQuaternion(w(o).q)), ax = G.hl[0].clone().applyQuaternion(w(G.b[0]).q); G.hax = ax.clone().applyQuaternion(hi);
      if (f === 'thumb') { G.an = thumbOf(S, G, G.q); continue; } const hd = Y.clone().applyQuaternion(hq); G.an = [sang(hd, d[0], ax), sang(d[0], d[1], ax), sang(d[1], d[2], ax), 0, 0]; G.ax = G.b.map((o) => ax.clone().applyQuaternion(w(o.parent).q.clone().invert())); } }
  // 손 모양 숫자 → 마디 셋의 돌림. 네 손가락 [밑마디, 가운데, 끝, 새끼 쪽으로 벌림] · 엄지 [손바닥 앞으로 든 각, 가운데, 끝, 검지 쪽으로 벌린 각, 제 둘레로 돈 각]
  R.pose = (s, f, v0) => { const S = R.fing[s], G = S.F[f], v = limit(f, v0); if (f === 'thumb') return thumbQ(S, G, v); const q = G.q.map((q0, j) => Q().setFromAxisAngle(G.ax[j], (v[j] - G.an[j]) * D).multiply(q0)); if (v[3]) q[0].premultiply(Q().setFromAxisAngle(S.palm, v[3] * D * (s === 'l' ? 1 : -1))); return q; };
  // 거꾸로: 마디 셋의 돌림 → 숫자
  R.read = (s, f, q) => { const S = R.fing[s], G = S.F[f]; if (f === 'thumb') return thumbOf(S, G, q); const v = q.map((x, i) => { const dq = x.clone().multiply(G.q[i].clone().invert()), u = V(dq.x, dq.y, dq.z); return G.an[i] + (2 * Math.atan2(u.dot(G.ax[i]) * Math.sign(dq.w || 1), Math.abs(dq.w))) / D; }); const d = Y.clone().applyQuaternion(q[0]), d1 = Y.clone().applyQuaternion(Q().setFromAxisAngle(G.ax[0], (v[0] - G.an[0]) * D).multiply(G.q[0])), a = Math.atan2(d1.clone().cross(d).dot(S.palm), d1.dot(d) - d1.dot(S.palm) * d.dot(S.palm)) / D; return [...v, Math.abs(d.dot(S.palm)) > 0.93 ? 0 : a * (s === 'l' ? 1 : -1), 0]; };
  R.grip = {}; for (const s of ['l', 'r']) { R.grip[s] = {}; for (const f in R.fing[s].F) R.grip[s][f] = [...R.fing[s].F[f].an]; }
  // 손바닥 방향(n)·손가락 방향(f)으로 손의 방향을 정함
  R.handQ = (s, f, n) => { const P = R.fing[s].palm, y = V(...f).normalize(), z = V(...n); z.addScaledVector(y, -z.dot(y)).normalize(); const loc = new THREE.Matrix4().makeBasis(Y.clone().cross(P), Y, P), to = new THREE.Matrix4().makeBasis(y.clone().cross(z), y, z); return Q().setFromRotationMatrix(to.multiply(loc.invert())); };
  // 다른 동작의 어느 순간에서 손 모양·탄창 쥔 자리 가져오기
  R.shape = (s, name, t) => { set(name, t); const o = {}; for (const f in R.fing[s].F) o[f] = R.read(s, f, R.fing[s].F[f].b.map((b) => b.quaternion.clone())); set('Idle', 0); return o; };
  R.holdOf = (s, name, t, part = 'mag') => { set(name, t); const h = w(N[s + '_hand']), m = w(N[part]), r = { p: h.p.clone().sub(m.p).applyQuaternion(m.q.clone().invert()), q: m.q.clone().invert().multiply(h.q) }; set('Idle', 0); return r; };
  return R;
}

// 동작 하나 만들기
export class Clip {
  constructor(R, name, dur, o = {}) { Object.assign(this, { R, name, dur, o, G: [], H: { l: [], r: [] }, S: { l: [], r: [] }, C: [], kicks: [], ck: [], parts: {}, pole: { l: [], r: [] }, ev: o.ev || [], ready: o.ready || 0, piv: V(...(o.pivot || [0, -0.02, 0])) }); }
  gun(t, p, r, o = {}) { this.G.push({ t, v: [...p, ...r], ...o }); return this; } // 대기 자세에서 벗어난 자리 · 돌림
  kick(t, p, r) { this.kicks.push({ t, v: [...p, ...r] }); return this; } // 순간 속도 (m/s, 도/s)
  cam(t, r, o = {}) { this.C.push({ t, v: r, ...o }); return this; } camKick(t, r) { this.ck.push({ t, v: r }); return this; }
  // 손: { sp:'gun'|'air', at|p, f,n|r, mag:[dx,dy,dz](탄창을 쥔 채 탄창이 이만큼 벗어난 자리), stop, k, arc }
  hand(s, t, o = {}) { this.H[s].push({ t, sp: 'gun', ...o }); return this; }
  fingers(s, t, sh, o = {}) { this.S[s].push({ t, sh, ...o }); return this; }
  part(k, fn) { this.parts[k] = fn; return this; } // t, {gun, hand(s)} → {p,q}(총 기준) | null(제자리)
  elbow(s, t, d) { this.pole[s].push({ t, v: d }); return this; } // 팔꿈치 방향에 더할 값 (제작 축)
  bake(fps = 60) {
    const R = this.R, N = R.N, n = Math.round(this.dur * fps), T = {}, rec = [], warn = new Set(), out = { t: [], tr: {} }; const q0 = R.q0;
    const drive = this.o.drive, gun = drive ? null : follow(track(this.G, 6), this.dur, fps, this.o.hz || [6.5, 6.5, 6.5, 5.5, 5.5, 5], this.o.z || 0.62, this.kicks), cam = this.C.length ? follow(track(this.C, 3), this.dur, fps, [6], 0.6, this.ck) : null;
    const pre = R.pre || (R.pre = {}), sc = V();
    // 총
    const gunAt = (g, br) => { const r = rot(g.slice(3)), q = q0.clone().multiply(r).multiply(R.d0), pv = this.piv.clone(), ip = R.idle.p.clone().add(pv.clone().applyQuaternion(R.idle.q)), off = V(g[0], g[1], g[2]).applyQuaternion(q0), p = ip.add(off).sub(pv.applyQuaternion(q)); return { p: p.add(br.p), q: br.q.clone().multiply(q) }; };
    // drive(t) → { g, h: { r }, arm: { r: { S, E } } } : 팔이 이끄는 동작(칼). 총·손·팔꿈치의 세계 자리를 그대로 받음
    const sway = (x, br) => ({ p: x.p.clone().sub(R.idle.p).applyQuaternion(br.q).add(R.idle.p).add(br.p), q: br.q.clone().multiply(x.q) }), still = { p: V(), q: Q() }, gunF = (f, br) => (drive ? sway(drive(f / fps).g, br) : gunAt(gun[f], br));
    const toW = (G, L) => ({ p: L.p.clone().applyQuaternion(G.q).add(G.p), q: G.q.clone().multiply(L.q) }), toL = (G, W) => ({ p: W.p.clone().sub(G.p).applyQuaternion(G.q.clone().invert()), q: G.q.clone().invert().multiply(W.q) });
    const A2W = (p) => V(...p).applyQuaternion(q0), hold = this.o.hold;
    // 손 한 열쇠의 세계 자리
    const handKey = (s, k, G) => { const b = R.hand[s]; if (k.fn) return k.fn(G, { toW, toL, R });
      if (k.mag) { const m = R.part.mag, mg = { p: m.p.clone().add(V(...k.mag)), q: rot(k.mr || [0, 0, 0]).multiply(m.q) }, M = k.sp === 'air' ? { p: A2W(k.at), q: q0.clone().multiply(rot(k.mr)).multiply(m.q) } : toW(G, mg); return toW(M, hold); }
      const p = k.at ? V(...k.at) : b.p.clone().add(V(...(k.p || [0, 0, 0]))), q = k.f ? R.handQ(s, k.f, k.n) : rot(k.r).multiply(b.q); if (k.f && k.r) q.premultiply(rot(k.r)); return k.sp === 'air' ? { p: p.applyQuaternion(q0), q: q0.clone().multiply(q) } : toW(G, { p, q }); };
    const handAt = (s, t, G) => { const K = this.H[s]; if (!K.length) return toW(G, R.hand[s]); if (!K.sorted) { K.sort((a, b) => a.t - b.t); for (let i = K.length - 2; i >= 0; i--) if (K[i + 1].t - K[i].t < 1e-4) K.splice(i, 1); K.sorted = true; } if (t <= K[0].t) return handKey(s, K[0], G); if (t >= K[K.length - 1].t) return handKey(s, K[K.length - 1], G);
      let i = 0; while (K[i + 1].t < t) i++; const P = [i - 1, i, i + 1, i + 2].map((j) => (K[j] ? { ...handKey(s, K[j], G), t: K[j].t, stop: K[j].stop, k: K[j].k, arc: K[j].arc } : null)), [z, a, b, y] = P, h = b.t - a.t; let u = (t - a.t) / h;
      if (a.k === 'in') { u = u * u * (0.3 + 0.7 * u); } else if (a.k === 'out') u = 1 - (1 - u) * (1 - u) * (0.3 + 0.7 * (1 - u));
      const ta = a.stop || !z ? V() : b.p.clone().sub(z.p).divideScalar(b.t - z.t), tb = b.stop || !y ? V() : y.p.clone().sub(a.p).divideScalar(y.t - a.t), u2 = u * u, u3 = u2 * u; let p;
      if (a.k) p = a.p.clone().lerp(b.p, u); else p = a.p.clone().multiplyScalar(2 * u3 - 3 * u2 + 1).addScaledVector(ta, (u3 - 2 * u2 + u) * h).addScaledVector(b.p, 3 * u2 - 2 * u3).addScaledVector(tb, (u3 - u2) * h);
      if (b.arc) p.addScaledVector(A2W(b.arc), Math.sin(Math.PI * u) ** 1.2); const e = a.k ? u : (a.stop && b.stop ? mj(u) : 3 * u2 - 2 * u3); return { p, q: a.q.clone().slerp(b.q, e) }; };
    // 손가락 채널 (손가락마다 다른 용수철·시차)
    const FC = {}; for (const s of ['l', 'r']) { const base = R.grip[s], ks = this.S[s].slice().sort((a, b) => a.t - b.t).filter((k, i, A) => !A[i + 1] || A[i + 1].t - k.t > 1e-4); FC[s] = {}; for (const f in R.fing[s].F) { const j = FING.indexOf(f), L = [{ t: -1, v: base[f], stop: true }]; for (const k of ks) { const lag = (k.lead === 'pinky' ? LAG[5 - j] || 0 : k.lead === 'thumb' ? j * 0.02 : LAG[j]) * (k.lag ?? 1); const sh = typeof k.sh === 'function' ? k.sh : null, five = (v) => [v[0], v[1], v[2], v[3] || 0, v[4] || 0]; L.push({ t: k.t + lag, v: sh ? (t) => five(sh(t)[f] || base[f]) : five(k.sh[f] || base[f]) }); } FC[s][f] = L.length > 1 ? follow(track(L, 5), this.dur, fps, [HZ[j], HZ[j] * 0.92, HZ[j] * 0.84, HZ[j], HZ[j]], 0.7) : null; } }
    // 손목이 덜 꺾이게: 팔꿈치를 어깨-손목 축 둘레로 돌리고, 아무것도 안 쥔 동안은 손을 아래팔 쪽으로 편하게 풂
    const SW = { l: [], r: [] }, FR = { l: [], r: [] }, comfy = this.o.comfy !== false, wrist = (s, W, S, E) => Math.acos(Math.min(1, Math.max(-1, W.p.clone().sub(E).normalize().dot(Y.clone().applyQuaternion(W.q))))) / D;
    const poleT = {}; for (const s of ['l', 'r']) poleT[s] = this.pole[s].length ? track(this.pole[s], 3) : null;
    const armAt = (s, W, t, sw) => { const A = R.arm[s], S = A.sh.clone(); let d = W.p.clone().sub(S), L = d.length(), far = 0; const mx = (A.l1 + A.l2) * 0.985; if (L > mx) { far = L - mx; S.addScaledVector(d.clone().normalize(), far); d = W.p.clone().sub(S); L = d.length(); }
      const dn = d.clone().normalize(), el = A.el.clone(); if (poleT[s]) el.add(A2W(poleT[s](t))); el.addScaledVector(dn, -el.dot(dn)).normalize(); if (sw) el.applyAxisAngle(dn, sw * D); const c = Math.min(1, Math.max(-1, (A.l1 * A.l1 + L * L - A.l2 * A.l2) / (2 * A.l1 * L))); return { S, far, E: S.clone().addScaledVector(dn, A.l1 * c).addScaledVector(el, A.l1 * Math.sqrt(1 - c * c)) }; };
    if (comfy) for (const s of ['l', 'r']) { const K = this.H[s]; if (!K.length) continue; const W0 = toW({ p: R.idle.p, q: R.idle.q }, R.hand[s]), a0 = armAt(s, W0, 0, 0), lim = Math.max(52, wrist(s, W0, a0.S, a0.E) + 2), raw = []; let was = 0;
      for (let f = 0; f <= n; f++) { const t = f / fps, G = gunF(f, still), W = handAt(s, t, G), up = armAt(s, W, t, 0).E.y; let b = 0, bc = 1e9; const lt = Math.min(lim, 78) + Math.max(0, lim - 78) * (1 - mj(Math.min(t, this.dur - t) / 0.28)); for (let w = -70; w <= 70; w += 5) { const A = armAt(s, W, t, w), ex = Math.max(0, wrist(s, W, A.S, A.E) - lt), c = ex * ex + (w / 5) ** 2 * 0.6 + (Math.max(0, A.E.y - up - 0.02) * 400) ** 2 + ((w - was) / 5) ** 2 * 0.5; if (c < bc) { bc = c; b = w; } } raw.push((was = b));
        const fr = (k) => (k.fn || k.mag || k.at && k.sp !== 'air' || k.stop ? 0 : 1); let i = 0; while (i < K.length - 1 && K[i + 1].t < t) i++; const k0 = K[i], k1 = K[Math.min(K.length - 1, i + 1)], u = k1.t > k0.t ? Math.min(1, Math.max(0, (t - k0.t) / (k1.t - k0.t))) : 0; FR[s].push(fr(k0) + (fr(k1) - fr(k0)) * mj(u)); }
      for (let f = 0; f <= n; f++) { let a = 0, w = 0; for (let j = -12; j <= 12; j++) { const g = Math.exp(-((j / 6) ** 2)), i = f + j; a += g * (i < 0 || i > n ? 0 : raw[i]); w += g; } const e = Math.min(1, f / 8, (n - f) / 8); SW[s][f] = (a / w) * (this.o.loop ? 1 : e); } }
    const push = (o, prop, arr) => { const k = o.name + '|' + prop; (out.tr[k] || (out.tr[k] = [])).push(...arr); }; let last = null; const peak = { l: 0, r: 0 }, reach = { l: 0, r: 0 };
    for (let f = 0; f <= n; f++) {
      const t = f / fps; R.set('Idle', t % 4); out.t.push(t);
      const iw = { p: N.root.getWorldPosition(V()), q: N.root.getWorldQuaternion(Q()) }, br = { p: iw.p.clone().sub(R.idle.p), q: iw.q.clone().multiply(R.idle.q.clone().invert()) }; if (this.o.still) { br.p.set(0, 0, 0); br.q.identity(); }
      const G = gunF(f, br), DV = drive && drive(t); N.root.position.copy(G.p); N.root.quaternion.copy(G.q); N.root.updateMatrixWorld(true);
      const HW = { l: handAt('l', t, G), r: handAt('r', t, G) }; if (DV) for (const s in DV.h) HW[s] = sway(DV.h[s], br);
      for (const s of ['l', 'r']) {
        const A = R.arm[s], W = HW[s], U = N[s + '_upper'], Fo = N[s + '_fore'], H = N[s + '_hand'], { S, E, far } = DV && DV.arm[s] ? { S: sway({ p: DV.arm[s].S, q: Q() }, br).p, E: sway({ p: DV.arm[s].E, q: Q() }, br).p, far: 0 } : armAt(s, W, t, SW[s][f] || 0); if (far > 0.12) warn.add(`${s}팔 ${(far * 100).toFixed(0)}cm 모자람 @${t.toFixed(2)}`); reach[s] = Math.max(reach[s], far); if (FR[s][f] > 0.01) { const y = Y.clone().applyQuaternion(W.q), fd = W.p.clone().sub(E).normalize(), an = Math.acos(Math.min(1, Math.max(-1, y.dot(fd)))) / D; if (an > 42) W.q.premultiply(Q().setFromAxisAngle(y.clone().cross(fd).normalize(), (an - 42) * D * FR[s][f])); }
        const a = E.clone().sub(S), b = W.p.clone().sub(E), nn = a.clone().cross(b).normalize(), fr = (v) => Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(nn, v.clone().normalize(), nn.clone().cross(v).normalize()));
        const uq = fr(a).multiply(A.ou), fq = fr(b).multiply(A.of); // 손목 비틀림의 6할은 아래팔이 나눠 가짐
        const hl = fq.clone().invert().multiply(W.q), dl = hl.clone().multiply(A.hf.clone().invert()); let tw = 2 * Math.atan2(dl.y, dl.w); if (tw > Math.PI) tw -= 2 * Math.PI; if (tw < -Math.PI) tw += 2 * Math.PI; if (last && last[s] !== undefined) { while (tw - last[s] > Math.PI) tw -= 2 * Math.PI; while (tw - last[s] < -Math.PI) tw += 2 * Math.PI; } (last || (last = {}))[s] = tw; fq.multiply(Q().setFromAxisAngle(Y, tw * 0.6));
        const pi = U.parent.getWorldQuaternion(Q()).invert(); U.position.copy(U.parent.worldToLocal(S.clone())); U.quaternion.copy(pi.multiply(uq)); Fo.quaternion.copy(uq.clone().invert().multiply(fq)); H.quaternion.copy(fq.clone().invert().multiply(W.q)); U.updateMatrixWorld(true);
        const he = H.getWorldPosition(V()).distanceTo(W.p); if (he > 0.002) warn.add(`${s}손 어긋남 ${(he * 1000).toFixed(1)}mm`); const bend = 2 * Math.acos(Math.min(1, Math.abs(H.quaternion.clone().multiply(A.hf.clone().invert()).w))) / D; if (bend > 95) { warn.add(`${s}손목 ${bend.toFixed(0)}° @${t.toFixed(2)}`); if (bend > (out.wmax || [0])[0]) out.wmax = [bend, s, t]; }
        const FS = R.fing[s]; for (const fn in FS.F) { const c4 = FC[s][fn]; if (!c4) continue; R.pose(s, fn, c4[f]).forEach((q, j) => FS.F[fn].b[j].quaternion.copy(q)); }
        const L2 = N[s + 'root']; if (L2) { const loc = toL(G, W); L2.position.copy(loc.p); const ik = N['ik_' + s]; L2.quaternion.copy(loc.q.multiply(ik.quaternion.clone().invert())); }
        if (f) { const sp = W.p.distanceTo(HW['_' + s] = (rec[f - 1] || {})[s] || W.p) * fps; if (sp > peak[s]) { peak[s] = sp; peak[s + 't'] = t; } } }
      rec.push({ l: HW.l.p.clone(), r: HW.r.p.clone(), g: G.p.clone() });
      const ctx = { G, toW, toL, hand: (s) => toL(G, HW[s]), rest: R.part }; for (const k in this.parts) { const r = this.parts[k](t, ctx), o = N[k], b = R.part[k]; if (!o) continue; if (!r) { o.position.copy(b.p); o.quaternion.copy(b.q); } else if (b.par !== N.root) { const W = toW(G, r); N[b.par.name].updateWorldMatrix(true, false); const pq = b.par.getWorldQuaternion(Q()).invert(); o.position.copy(b.par.worldToLocal(W.p.clone())); o.quaternion.copy(pq.multiply(W.q)); } else { if (r.p) o.position.copy(r.p); else o.position.copy(b.p); if (r.q) o.quaternion.copy(r.q); else o.quaternion.copy(b.q); } }
      if (cam && N.cam) N.cam.quaternion.multiply(rot([cam[f][0], cam[f][1], cam[f][2]]));
      for (const o of R.list) { if (o.name === 'mag2' && !(this.vis && this.vis.mag2)) continue; push(o, 'rotation', o.quaternion.toArray()); if (/^(root|[lr]_upper|[lr]root|mag|mag2|charging|cover|bolt|slide|shell|cyl|pump|lever)$/.test(o.name)) push(o, 'translation', o.position.toArray()); }
    }
    out.info = `${this.name} ${this.dur}s · 손 최고 속도 왼 ${peak.l.toFixed(2)}${peak.l > 3.2 ? '(@' + peak.lt.toFixed(2) + ')' : ''} 오른 ${peak.r.toFixed(2)} m/s · 어깨 보탬 왼 ${(reach.l * 100).toFixed(0)} 오른 ${(reach.r * 100).toFixed(0)}cm` + (out.wmax ? ` · 손목 최대 ${out.wmax[1]} ${out.wmax[0].toFixed(0)}° @${out.wmax[2].toFixed(2)}` : '') + ([...warn].some((x) => /어긋/.test(x)) ? '\n   ! ' + [...warn].filter((x) => /어긋/.test(x)).slice(0, 4).join(' / ') : ''); R.set('Idle', 0); this.out = out; return out;
  }
}
export async function save(R, clips, file) { // 뼈 이름표 + 동작만 든 작은 GLB
  const doc = new Document(), buf = doc.createBuffer(), sc = doc.createScene(), nd = {}; for (const o of R.list) { const s = o.userData.src; nd[o.name] = doc.createNode(o.name).setTranslation(s.getTranslation()).setRotation(s.getRotation()); sc.addChild(nd[o.name]); }
  for (const c of clips) { const o = c.out || c.bake(), a = doc.createAnimation(c.name).setExtras({ ready: c.ready, ev: c.ev, skin: 1 }), T = doc.createAccessor().setType('SCALAR').setArray(new Float32Array(o.t)).setBuffer(buf);
    for (const [n, k] of [['flash', 0.001], ['shell', /highnoon|punk|hammer/.test(R.id) ? 0.001 : 0]]) { if (!R.N[n] || !k) continue; if (!nd[n]) sc.addChild((nd[n] = doc.createNode(n))); const sm = doc.createAnimationSampler().setInput(doc.createAccessor().setType('SCALAR').setArray(new Float32Array([0])).setBuffer(buf)).setOutput(doc.createAccessor().setType('VEC3').setArray(new Float32Array([k, k, k])).setBuffer(buf)).setInterpolation('STEP'); a.addSampler(sm).addChannel(doc.createAnimationChannel().setTargetNode(nd[n]).setTargetPath('scale').setSampler(sm)); } // 총구 불꽃과 손에 숨긴 탄은 늘 안 보이게 (쏠 때 · 장전할 때 게임이 따로 그림)
    for (const k in o.tr) { const [name, prop] = k.split('|'), v = o.tr[k], d = prop === 'rotation' ? 4 : 3; if (d === 4) for (let i = 4; i < v.length; i += 4) { let s = 0; for (let j = 0; j < 4; j++) s += v[i + j] * v[i - 4 + j]; if (s < 0) for (let j = 0; j < 4; j++) v[i + j] *= -1; } const s = doc.createAnimationSampler().setInput(T).setOutput(doc.createAccessor().setType(d === 4 ? 'VEC4' : 'VEC3').setArray(new Float32Array(v)).setBuffer(buf)).setInterpolation('LINEAR'); a.addSampler(s).addChannel(doc.createAnimationChannel().setTargetNode(nd[name]).setTargetPath(prop).setSampler(s)); } }
  for (const c of clips) for (const k in c.out.tr) if (c.out.tr[k].some((x) => !Number.isFinite(x))) throw new Error(`${path.basename(file)} ${c.name} ${k}: 깨진 값`);
  await doc.transform(resample({ tolerance: 2e-4 }), dedup()); doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
  fs.mkdirSync(path.dirname(file), { recursive: true }); await io.write(file, doc); for (const c of clips) console.log(' ', c.out.info); console.log(path.basename(file), Math.round(fs.statSync(file).size / 1024) + 'KB');
}
// 총 모델 안의 같은 이름 동작을 새 동작으로 바꿔 넣음 (도형·그림은 그대로)
export async function patch(R, clips, files) {
  for (const c of clips) { c.out || c.bake(); for (const k in c.out.tr) if (c.out.tr[k].some((x) => !Number.isFinite(x))) throw new Error(`${R.id} ${c.name} ${k}: 깨진 값`); }
  for (const file of files) { if (!fs.existsSync(file)) continue; const doc = await io.read(file), root = doc.getRoot(), buf = root.listBuffers()[0], nd = {}, rest = {}; if (clips.some((c) => c.vis && c.vis.mag2)) spareNode(doc); for (const n of root.listNodes()) nd[n.getName()] = n;
    const use = (a) => { const s = new Set(); for (const c of a.listChannels()) s.add(c.getTargetNode().getName() + '|' + c.getTargetPath()); return s; };
    for (const c of clips) { const o = c.out, old = root.listAnimations().find((a) => a.getName() === c.name), had = old ? use(old) : new Set(), idle = root.listAnimations().find((a) => a.getName() === 'Idle'), a = doc.createAnimation(c.name).setExtras({ ready: c.ready, ev: c.ev.map(([t, s]) => [+t.toFixed(3), s]), ...(c.old ? { old: c.old.map((x) => x.map((y) => +y.toFixed(3))) } : {}) });
      const T = doc.createAccessor().setType('SCALAR').setArray(new Float32Array(o.t)).setBuffer(buf), one = doc.createAccessor().setType('SCALAR').setArray(new Float32Array([0])).setBuffer(buf), ch = (n, prop, inp, type, arr, norm = false) => { const s = doc.createAnimationSampler().setInput(inp).setOutput(doc.createAccessor().setType(type).setArray(arr).setNormalized(norm).setBuffer(buf)).setInterpolation('LINEAR'); a.addSampler(s).addChannel(doc.createAnimationChannel().setTargetNode(nd[n]).setTargetPath(prop).setSampler(s)); had.delete(n + '|' + prop); };
      const same = (v, d) => { for (let i = d; i < v.length; i++) if (Math.abs(v[i] - v[i % d]) > 2e-5) return false; return true; };
      for (const key in o.tr) { const [n, prop] = key.split('|'), v = o.tr[key]; if (!nd[n]) continue; const d = prop === 'rotation' ? 4 : 3; if (d === 4) for (let i = 4; i < v.length; i += 4) { let s = 0; for (let j = 0; j < 4; j++) s += v[i + j] * v[i - 4 + j]; if (s < 0) for (let j = 0; j < 4; j++) v[i + j] *= -1; } const st = same(v, d), w = st ? v.slice(0, d) : v; ch(n, prop, st ? one : T, d === 4 ? 'VEC4' : 'VEC3', d === 4 ? new Int16Array(w.map((x) => Math.round(Math.max(-1, Math.min(1, x)) * 32767))) : new Float32Array(w), d === 4); }
      for (const n in c.vis || {}) { const K = c.vis[n]; ch(n, 'scale', doc.createAccessor().setType('SCALAR').setArray(new Float32Array(K.map((x) => x[0]))).setBuffer(buf), 'VEC3', new Float32Array(K.flatMap((x) => [1, 1, 1].map(() => (x[1] ? 1 : 0.001))))); a.listChannels().at(-1).getSampler().setInterpolation('STEP'); }
      for (const key of had) { const [n, prop] = key.split('|'), src = (old || idle).listChannels().find((x) => x.getTargetNode().getName() === n && x.getTargetPath() === prop), v = src.getSampler().getOutput().getElement(0, []); if (/^(bolt|slide|mag|trigger|magrel|charging|cover|selector|case|bipod|dust|lamp\d)$/.test(n) && prop !== 'scale') { const q = idle.listChannels().find((x) => x.getTargetNode().getName() === n && x.getTargetPath() === prop); if (q) q.getSampler().getOutput().getElement(0, v); } ch(n, prop, one, prop === 'rotation' ? 'VEC4' : 'VEC3', new Float32Array(v)); } // 새 동작이 안 움직이는 뼈는 쉬는 자리
      if (old) old.dispose(); }
    await doc.transform(prune({ keepLeaves: true, keepAttributes: true, keepExtras: true }), resample({ tolerance: 2.5e-4 }), dedup()); await io.write(file, doc); console.log(path.relative(process.cwd(), file), Math.round(fs.statSync(file).size / 1024) + 'KB'); }
  for (const c of clips) console.log(' ', c.out.info);
}
