// 탄창 총 14종의 장전 · 빈 장전 동작. 총은 살짝 기울여 탄창 구멍을 보여 주고, 왼손이 탄창 몸통을 쥐어 빼고 → 새 탄창을 구멍에 맞춰 대고 → 탁 밀어 넣음
// GT=<gltf-transform 폴더> node tools/anim/reload.mjs [총 이름 …]   → public/assets/vm/<총>.glb 와 휴대폰용 m/vm/<총>.glb 안의 Reload · ReloadEmpty 를 바꿔 넣음
import { loadRig, Clip, patch, rot, V, Q, mj } from './rig.mjs'; import { OPEN, WIDE, LOOSE, FLAT, FIST } from './act.mjs'; import { fit, chain, jointsOf, tubes } from './hand.mjs';
const add = (g, d) => Object.fromEntries(Object.entries(g).map(([f, a]) => [f, a.map((x, i) => x + ((d[f] || d.all || [])[i] || 0))])), D = Math.PI / 180;

// T: 쏠 수 있게 되는 순간(초, shared.js 의 reload) · k: 탄창 바꾸는 빠르기 배수 [장전, 빈 장전] · hold: 탄창 쥐는 법(side 옆을 감쌈 · cup 밑을 받침 · base 손잡이 속 탄창을 손바닥으로 밀어 올림)
// way: 빈 장전에서 탄을 물리는 방법 · p r: 총을 드는 자리와 기울기 · well: 구멍 입구까지 길이 · heavy: 무거울수록 느리게 따라옴
const RIF = { T: 2.5, k: [1, 1], way: 'catch', hold: 'side', p: [-0.045, -0.005, 0.062], r: [20, 11, 40], well: 0.042, heavy: 1 };
const PIS = { T: 1.75, k: [1, 1], way: 'slide', hold: 'base', p: [-0.030, 0.065, 0.088], r: [16, 12, 52], well: 0.098, heavy: 0.8 };
const LMG = { ...RIF, hold: 'cup', way: 'pull', p: [-0.050, 0.01, 0.070], r: [20, 11, 36], heavy: 1.35 };
export const GUNS = {
  titan: RIF, nightfall: RIF, sentinel: RIF, hail: { ...RIF, well: 0.050 },
  falcon: { ...RIF, way: 'right', heavy: 1.1, k: [1, 0.9] }, rail: { ...RIF, T: 3.7, way: 'right', heavy: 1.35, k: [1.42, 1.5] },
  mist: { ...RIF, T: 2.25, k: [0.92, 0.92], way: 'catch', heavy: 0.9, p: [-0.035, 0, 0.058] },
  wasp: { ...PIS, T: 2.25, k: [1.36, 1.2], way: 'catch', p: [-0.030, 0.045, 0.098], r: [18, 11, 52], well: 0.100, heavy: 0.9 },
  tempest: { ...LMG, T: 2.2, k: [0.88, 0.9], heavy: 1.1 }, storm: { ...LMG, T: 3.25, k: [1.28, 1.24] }, blitz: { ...LMG, T: 5, k: [1.62, 1.62], rack: true, heavy: 1.5 },
  hx9: PIS, whisper: { ...PIS, T: 1.5, k: [0.88, 0.88] }, swarm: { ...PIS, T: 1.5, k: [0.88, 0.88] },
};

// ── 손가락이 물건에 닿을 때까지 굽히기 (손 기준 상자) ──
function grasp(R, s, box, o = {}) { // box: { inv(p)→상자 좌표, lo, hi }
  const r = o.r ?? 0.0085, out = {}, d = V(), hit = (p) => { const q = box.inv(p), dx = Math.max(box.lo[0] - q.x, 0, q.x - box.hi[0]), dy = Math.max(box.lo[1] - q.y, 0, q.y - box.hi[1]), dz = Math.max(box.lo[2] - q.z, 0, q.z - box.hi[2]); return Math.hypot(dx, dy, dz) < r; };
  const N = R.N, H = N[s + '_hand']; R.set('Idle', 0); const hp = H.getWorldPosition(V()), hi = H.getWorldQuaternion(Q()).invert(), loc = (n) => n.getWorldPosition(V()).sub(hp).applyQuaternion(hi);
  for (const f in R.fing[s].F) { const F = R.fing[s].F[f], j = F.b.map(loc), L = [j[0].distanceTo(j[1]), j[1].distanceTo(j[2]), { thumb: 0.027, index: 0.022, middle: 0.024, ring: 0.022, pinky: 0.018 }[f]];
    if (f === 'thumb') continue;
    const ang = [0, 0, 0], seg = (k) => { let p = j[0].clone(), a = 0; for (let i = 0; i <= k; i++) { a += ang[i]; d.set(0, 1, 0).applyAxisAngle(F.hax, a * D); if (i === k) { for (let u = k ? 0.25 : 0.45; u <= 1.001; u += 0.11) if (hit(p.clone().addScaledVector(d, L[i] * u))) return true; return false; } p.addScaledVector(d, L[i]); } };
    const mx = (o.max || {})[f] || [84, 92, 58], mn = (o.min || {})[f] || [-4, 6, 4]; for (let k = 0; k < 3; k++) { ang[k] = mn[k]; const top = k === 2 ? Math.min(mx[2], ang[1] * 0.72 + 8) : mx[k]; while (ang[k] < top && !seg(k)) ang[k] += 1; } /* 끝마디는 가운데 마디를 따라서만 굽음 */ out[f] = [...ang, (o.ab || { index: -4, middle: 0, ring: 2, pinky: 5 })[f], 0]; }
  const mine = Object.keys(out).flatMap((f) => tubes(chain(R, s, f, out[f], jointsOf(R, s, f)), f)), sd = (p) => { const q = box.inv(p), a = [q.x, q.y, q.z], g = a.map((x, i) => Math.max(box.lo[i] - x, x - box.hi[i])), m = Math.max(...g); return m < 0 ? m : Math.hypot(...g.map((x) => Math.max(0, x))); };
  out.thumb = fit(R, s, 'thumb', o.thumb || [48, 27, 36, 26, 0], sd, { others: mine, sg: [20, 9, 9, 16, 12] }).v; return out;
}
// 탄창 상자 (탄창 뼈 기준) — 모델에서 잼
function magBox(R) { const lo = [9, 9, 9], hi = [-9, -9, -9]; for (const n of R.doc.getRoot().listNodes()) { if (!n.getMesh() || !/_mag$/.test(n.getName())) continue; const s = n.getScale(), t = n.getTranslation(); for (const p of n.getMesh().listPrimitives()) { const a = p.getAttribute('POSITION'), A = a.getMinNormalized([]), B = a.getMaxNormalized([]); for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], A[i] * s[i] + t[i]); hi[i] = Math.max(hi[i], B[i] * s[i] + t[i]); } } } return { lo, hi }; }

// 탄창을 쥔 손: 탄창 뼈 기준 손목 자리 · 손가락. at: 손바닥이 닿는 점(탄창 좌표: x 옆 · y 아래로 · z 앞) · [앞으로, 손바닥, 새끼쪽] 손 안의 그 점
function holdOf(R, B, way) {
  const m = R.part.mag, mi = m.q.clone().invert(), mid = (B.lo[2] + B.hi[2]) / 2, c = { side: { f: [0.10, 0.86, 0.50], n: [0.96, -0.10, 0.0], at: [B.lo[0], Math.max(B.hi[1] - 0.045, 0.062), mid - 0.004], in: [0.068, 0.017, 0.002] },
    cup: { f: [0.60, 0.78, 0.16], n: [0.42, -0.12, 0.90], at: [B.lo[0] * 0.35, B.hi[1] - 0.002, mid - 0.006], in: [0.064, 0.018, 0.006] }, base: { f: [0.22, 0.95, 0.12], n: [0.10, -0.2, 0.97], at: [0, B.hi[1], mid], in: [0.060, 0.018, -0.004] } }[way];
  const hq = R.handQ('l', c.f, c.n), P = R.fing.l, wp = V(...c.at).applyQuaternion(m.q).add(m.p).sub(V(0, c.in[0], 0).addScaledVector(P.palm, c.in[1]).addScaledVector(P.side, c.in[2]).applyQuaternion(hq));
  const h = { p: wp.clone().sub(m.p).applyQuaternion(mi), q: mi.clone().multiply(hq) }; // 탄창 → 손
  const box = { lo: B.lo, hi: B.hi, inv: (p) => p.clone().applyQuaternion(h.q).add(h.p) }; h.sh = grasp(R, 'l', box, way === 'base' ? { max: { index: [78, 34, 20], middle: [80, 40, 24], ring: [74, 62, 34], pinky: [70, 66, 36] } } : {}); h.op = add(h.sh, { thumb: [-12, -8, -10, 20], index: [-34, -22, -12, -6], middle: [-38, -26, -14, 0], ring: [-40, -28, -14, 4], pinky: [-42, -28, -14, 9] }); return h;
}
// 총에서 손이 닿을 자리 → 손목 (at: 닿는 점 · in: 손 안의 그 점)
const touch = (R, at, f, n, i = [0.066, 0.017, 0.004]) => { const q = R.handQ('l', f, n), P = R.fing.l; return { at: V(...at).sub(V(0, i[0], 0).addScaledVector(P.palm, i[1]).addScaledVector(P.side, i[2]).applyQuaternion(q)).toArray(), f, n }; };

// 놓은 탄창: 구멍을 따라 미끄러져 나온 뒤 돌며 떨어짐
const dropped = (R, t0, o) => { let st = null; const m = R.part.mag, ax = V(0, 1, 0).applyQuaternion(m.q), sl = o.slide ?? 0.1, inv = R.q0.clone().invert(); return (t, c) => { const u = t - t0; if (u < sl) return { p: m.p.clone().addScaledVector(ax, (o.dn / sl / sl) * u * u), q: m.q };
  if (!st) { st = c.toW(c.G, { p: m.p.clone().addScaledVector(ax, o.dn), q: m.q }); st.v = ax.clone().multiplyScalar(0.55).applyQuaternion(c.G.q).applyQuaternion(inv); } const d = u - sl, v = o.v, w = o.w, g = V((v[0] + st.v.x) * d, (v[1] + st.v.y) * d, (v[2] + st.v.z) * d - 4.4 * d * d).applyQuaternion(R.q0), q = R.q0.clone().multiply(rot([w[0] * d, w[1] * d, w[2] * d])).multiply(inv).multiply(st.q); return c.toL(c.G, { p: st.p.clone().add(g), q }); }; };
// 노리쇠 손잡이 자리 (노리쇠 뼈 기준): 왼쪽으로 가장 튀어나온 곳
function handleOf(R) { const L = []; let mn = 9; for (const n of R.doc.getRoot().listNodes()) { if (!n.getMesh() || !/_bolt$/.test(n.getName())) continue; const s = n.getScale(), t = n.getTranslation(); for (const p of n.getMesh().listPrimitives()) { const a = p.getAttribute('POSITION'), e = []; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, e); const v = [0, 1, 2].map((j) => e[j] * s[j] + t[j]); L.push(v); mn = Math.min(mn, v[0]); } } } const E = L.filter((v) => v[0] < mn + 0.005), m = [0, 1, 2].map((j) => (Math.min(...E.map((v) => v[j])) + Math.max(...E.map((v) => v[j]))) / 2); return V(mn, m[1], m[2]).add(R.part.bolt.p); }
// 저격총: 쏜 뒤 노리쇠를 젖혀 당겼다 미는 오른손 동작을 그대로 가져옴
function boltCycle(R) { const N = R.N, r = N.root, S = [], dur = R.clips.Fire.dur, rest = R.hand.r; for (let t = 0; t <= dur + 1e-6; t += 1 / 60) { R.set('Fire', t); const q = r.getWorldQuaternion(Q()).invert(), w = N.r_hand.getWorldPosition(V()); S.push({ t, p: r.worldToLocal(w), q: q.multiply(N.r_hand.getWorldQuaternion(Q())), bp: N.bolt.position.clone(), bq: N.bolt.quaternion.clone() }); } R.set('Idle', 0);
  const b0 = R.part.bolt, mv = S.filter((s) => s.p.distanceTo(rest.p) > 0.006), bm = S.filter((s) => s.t > mv[0].t && (s.bp.distanceTo(b0.p) > 1e-3 || s.bq.angleTo(b0.q) > 0.02)), a = mv[0].t, z = mv[mv.length - 1].t, sh = []; for (let t = a - 0.05; t <= z + 0.08; t += 0.05) sh.push([t, R.shape('r', 'Fire', t)]); return { a, z, S: S.filter((s) => s.t >= a - 0.05 && s.t <= z + 0.05), sh, bolt: bm, b0: bm[0].t, b1: bm[bm.length - 1].t }; }

function make(R, id, cfg, empty) {
  const B = magBox(R), h = R.H || (R.H = holdOf(R, B, cfg.hold)), gl = R.grip.l, gr = R.grip.r, SQ = add(gl, { all: [6, 7, 4, 0] }), OFF = { ...gr, index: [12, 24, 13, 0] }, SQR = add(gr, { middle: [6, 7, 4, 0], ring: [7, 8, 4, 0], pinky: [8, 8, 5, 0] }), BACK = { ...OPEN, thumb: [44, 12, 18, 48] };
  const k = cfg.k[+empty], T = cfg.T, end = T + 0.3, UP = cfg.p, RR = cfg.r, gripMag = cfg.hold === 'base', cup = cfg.hold === 'cup', two = id === 'hx9' || id === 'swarm' || id === 'whisper', free = (empty && !cfg.rack) || gripMag, mz = (dx = 0, dy = 0, dz = 0) => [UP[0] + dx, UP[1] + dy, UP[2] + dz], mr = (a = 0, b = 0, c = 0) => [RR[0] + a, RR[1] + b, RR[2] + c];
  const ax = V(0, 1, 0).applyQuaternion(R.part.mag.q), M = (d, x = 0, y = 0, z = 0) => [ax.x * d + x, ax.y * d + y, ax.z * d + z]; // 탄창이 빠지는 쪽으로 d 만큼
  // 박자: off 손 뗌 · grip 탄창 쥠 · click 멈치 · out 다 뽑음 · pouch 새 탄창 · al 구멍에 댐 · seat 끼움 · slap 바닥을 침 · act 노리쇠 · fore 다시 쥠
  const b = gripMag ? { off: 0.04, click: 0.17, pouch: 0.42, al: empty ? 0.68 : 0.72, seat: empty ? 0.88 : 0.95, act: 1.34, fore: empty ? 1.20 : 1.30 } : free ? { off: 0.05, click: 0.22, pouch: 0.5, al: 0.92, seat: 1.14, act: 1.52, fore: 2.12 } : { off: 0.09, grip: 0.35, click: 0.43, out: 0.60, pouch: 0.86, al: 1.20, seat: 1.43, slap: 1.69, fore: 2.22 }; for (const q in b) b[q] *= k;
  const way = empty ? cfg.way : cfg.rack ? 'pull' : 'slapmag', op = !(way === 'slide' || way === 'right'), C = way === 'right' && boltCycle(R), slap = !free;
  if (empty && way === 'right') { b.fore = b.seat + 0.42 * k; b.act = T - 0.03 - (C.z - C.a); } if (op && gripMag && empty) { b.act = b.seat + 0.42; b.fore = b.act + 0.45; } if (cfg.rack) { b.act = b.slap + 0.78; b.fore = b.act + 0.92; }
  if (empty && way === 'pull' && !cfg.rack) { b.act = b.seat + 0.62 * k; b.fore = Math.min(b.act + 0.58 * k, T - 0.16); }
  const c = new Clip(R, empty ? 'ReloadEmpty' : 'Reload', end, { ready: T, hz: [6, 6, 6.4, 5.6, 5.4, 5.2].map((x) => x / cfg.heavy ** 0.5), z: 0.62, hold: h, ev: [] }), up = (...e) => c.ev.push(...e), F = (t, s, o) => c.fingers('l', t, s, o);
  const push = 1 / cfg.heavy ** 0.6;
  // ── 총: 아주 살짝 반대로 → 들어 올리며 탄창 구멍이 보이게 기울임 ──
  c.gun(0, [0, 0, 0], [0, 0, 0]).gun(0.06 * k, [0.003, -0.006, -0.010], [-3, -1, -5]);
  if (!free) c.gun(0.34 * k, mz(0, 0, 0.004), mr(2, 0, 3)).gun(b.click, mz(0.002, 0, 0.006), mr(3, 0, 1)).gun(b.out, mz(-0.002, 0.004, -0.010), mr(-4, 1, 3)).gun(b.out + 0.14 * k, mz(0.006, 0, 0.010), mr(5, -2, -6)).gun(b.pouch + 0.06 * k, mz(-0.016, -0.006, 0.016), mr(7, 4, 13)).kick(b.click + 0.04, [0, 0, -0.16 * push], [-30 * push, 6, 26 * push]);
  else if (gripMag) c.gun(b.click - 0.01, mz(0.010, 0, 0.004), mr(8, -4, 14)).gun(b.click + 0.10, mz(-0.004, 0, 0.002), mr(0, 2, -5)).gun(b.pouch + 0.04, mz(0.002, -0.002, 0.006), mr(4, 2, 6)).kick(b.click, [0.04, 0, 0.12], [26, -8, -70]);
  else c.gun(0.20 * k, mz(0.012, -0.004, 0.004), mr(8, -4, 16)).gun(0.30 * k, mz(-0.006, 0, 0.004), mr(1, 2, -6)).gun(b.pouch + 0.06 * k, mz(-0.010, -0.004, 0.010), mr(5, 3, 8)).kick(b.click, [0.05 * push, 0, 0.1 * push], [20 * push, -10, -90 * push]);
  c.gun(b.al, mz(0, 0, -0.002), mr(0, 1, 2)).gun(b.seat - 0.07 * k, mz(-0.002, 0.002, -0.010), mr(-4, 1, 4)).gun(b.seat + 0.05, mz(0, 0, 0.014), mr(4, 0, 0)).kick(b.al, [0.02, 0, 0.05], [8, -6, -14]).kick(b.seat, [0, 0.02, 0.36 * push], [68 * push, -10, -46 * push]);
  // ── 왼손: 낡은 탄창 ──
  F(0, gl); F(b.off - 0.03, gl); F(b.off + 0.1, OPEN, { lead: 'index' }); c.hand('l', 0, { stop: true }).hand('l', b.off, { p: [0, 0, -0.003], stop: true });
  const PO = { sp: 'air', mag: [0, 0, 0], at: two ? [-0.165, 0.02, -0.20] : gripMag ? [-0.190, 0.02, -0.215] : [-0.200, 0.05, -0.215], mr: two ? [6, 14, 20] : [-10, 22, 24] };
  if (!free) { c.hand('l', b.grip - 0.14 * k, { mag: cup ? [-0.045, 0.01, -0.050] : [-0.060, 0.02, -0.012], mr: [0, 0, 8] }).hand('l', b.grip, { mag: [0, 0, 0], stop: true }).hand('l', b.click, { mag: [0, 0, 0], stop: true, k: 'in' }).hand('l', b.out, { mag: M(0.125, -0.004, 0.012), mr: [-9, 0, 4] }).hand('l', b.out + 0.15 * k, { sp: 'air', mag: [0, 0, 0], at: [-0.190, 0.095, -0.150], mr: [-26, 14, 34] }); F(b.grip - 0.07, h.op); F(b.grip + 0.01, h.sh, { lead: 'thumb', lag: 0.6 }); }
  else { const post = ['storm', 'tempest', 'blitz', 'mist'].includes(id); if (!two && !gripMag && !post) c.hand('l', b.off + 0.17 * k, { p: [-0.075, -0.06, -0.085], r: [-10, 18, 10] }); else c.hand('l', b.off + 0.17 * k, { sp: 'air', at: two ? [-0.105, 0.075, -0.155] : [-0.125, 0.130, -0.160], f: [0.42, 0.80, 0.42], n: [0.72, -0.52, 0.46] }); F(b.off + 0.24 * k, LOOSE); }
  c.hand('l', b.pouch, PO); F(b.pouch - 0.02, h.sh);
  // ── 새 탄창: 아래에서 둥글게 올라와 구멍에 비스듬히 대고 → 세우며 맞추고 → 밀어 넣음 ──
  const W = cfg.well;
  c.hand('l', b.al - 0.15 * k, { mag: gripMag ? M(W + 0.060, -0.045, -0.02) : M(W + 0.108, -0.055, -0.028), mr: gripMag ? [14, 8, -12] : [16, 10, -10] }).hand('l', b.al, { mag: M(W + 0.008, -0.003, -0.006), mr: gripMag ? [7, 2, -5] : [9, 1, -4] });
  c.hand('l', b.seat - 0.085 * k, { mag: M(gripMag ? W * 0.52 : W - 0.006, 0, gripMag ? 0 : -0.002), mr: gripMag ? [0, 0, 0] : [2.5, 0, -1], k: 'in', stop: !gripMag }).hand('l', b.seat, { mag: [0, 0, 0], stop: true }).hand('l', b.seat + 0.07, { mag: [0, 0, 0], stop: true });
  if (gripMag) { F(b.seat - 0.13 * k, h.sh); F(b.seat - 0.03, FLAT, { lead: 'pinky', lag: 0.5 }); F(b.seat + 0.06, FLAT); } else F(b.seat + 0.05, h.sh);
  up([b.click, 'click'], [b.click + 0.05, 'slide'], [b.al, 'click'], [b.seat, 'clunk']); const base = V(0, (B.lo[2] + B.hi[2]) / 2 - 0.004 + R.part.mag.p.y, R.part.mag.p.z - B.hi[1]).toArray(); let last = b.seat;
  if (slap) { // 손바닥으로 탄창 바닥을 쳐서 확인
    const S = (d) => touch(R, [base[0], base[1], base[2] - d], [0.34, 0.86, 0.1], [0.05, -0.10, 1]); last = b.slap;
    c.hand('l', b.slap - 0.075 * k, { ...S(0.042), k: 'in' }).hand('l', b.slap, { ...S(0), stop: true }).hand('l', b.slap + 0.05, { ...S(0.002), stop: true }); F(b.seat + 0.13, FLAT, { lead: 'pinky', lag: 0.6 }); F(b.slap + 0.05, FLAT); up([b.slap, 'clunk']);
    c.gun(b.slap - 0.05, mz(0, 0, -0.002), mr(-1, 0, 1)).gun(b.slap + 0.05, mz(0, 0, 0.012), mr(3, 0, -2)).kick(b.slap, [0, 0.02, 0.28 * push], [56 * push, 6, -36 * push]);
  }
  // ── 탄 물리기 ──
  const b0 = R.part.bolt && R.part.bolt.p, held = (d) => ({ p: V(b0.x, b0.y - d, b0.z) });
  if (way === 'catch') { // 총 왼쪽 면을 손바닥으로 탁 쳐서 노리쇠를 놓음
    const S = (d) => touch(R, [-0.021 - d, 0.052, 0.045], [0.10, 0.62, 0.78], [1, 0.02, -0.06]); last = b.act;
    c.hand('l', b.act - 0.085 * k, { ...S(0.055), k: 'in' }).hand('l', b.act, { ...S(0), stop: true }).hand('l', b.act + 0.06, { ...S(0.001), stop: true }); F(b.seat + 0.16, OPEN, { lead: 'index', lag: 0.6 }); F(b.act, FLAT); F(b.act + 0.06, FLAT);
    c.gun(b.act - 0.1, mz(0.004, 0.020, -0.004), mr(-5, -1, -12)).gun(b.act + 0.05, mz(0.012, 0.016, 0.002), mr(-2, -3, -8)).kick(b.act, [0.16, 0.05, 0.05], [-34, -46, 60]); up([b.act, 'clunk'], [b.act + 0.03, 'slide']); c.part('bolt', (t) => { const u = (t - b.act) / 0.05; return u >= 1 ? null : held(0.022 * (u < 0 ? 1 : 1 - u * u)); });
  } else if (way === 'slap') { // 뒤로 걸려 있던 왼쪽 손잡이를 손바닥으로 앞으로 쳐 보냄
    const H = handleOf(R).add(V(0, -0.022, 0)), S = (x, y, z) => touch(R, [H.x + x, H.y + y, H.z + z], [0.16, 0.60, 0.78], [0.94, 0.30, -0.10], [0.058, 0.018, -0.002]); last = b.act;
    c.hand('l', b.act - 0.10 * k, { ...S(-0.050, -0.040, -0.012), k: 'in' }).hand('l', b.act, S(0, 0, 0)).hand('l', b.act + 0.055, S(-0.004, 0.026, 0.004)); F(b.seat + 0.16, OPEN, { lead: 'index', lag: 0.6 }); F(b.act - 0.03, FLAT); F(b.act + 0.08, FLAT);
    c.gun(b.act - 0.1, mz(0.006, 0.02, -0.012), mr(-5, -2, -14)).gun(b.act + 0.06, mz(0.012, 0.03, -0.010), mr(-5, -4, -10)).kick(b.act, [0.10, 0.16, 0.02], [-40, -40, 44]); up([b.act, 'clunk'], [b.act + 0.02, 'slide']); c.part('bolt', (t) => { const u = (t - b.act) / 0.045; return u >= 1 ? null : held(0.022 * (u < 0 ? 1 : 1 - u * u)); });
  } else if (way === 'pull') { // 왼쪽 손잡이를 걸어 당겼다 놓음
    const L0 = empty ? 0.022 : 0, L1 = 0.036, H = handleOf(R), S = (d, x = 0, z = 0) => touch(R, [H.x + 0.004 + x, H.y - d + 0.004, H.z + z], [0.35, 0.55, 0.75], [0.75, -0.65, 0.10], [0.106, 0.004, -0.008]), g0 = b.act - 0.16 * k, HK = { thumb: [54, 28, 36, 16], index: [22, 46, 30, -2], middle: [26, 50, 32, 0], ring: [34, 54, 32, 2], pinky: [40, 54, 32, 5] }; last = b.act;
    c.hand('l', g0 - 0.14 * k, { ...S(L0 - 0.03, -0.05, 0.02) }).hand('l', g0, { ...S(L0), stop: true }).hand('l', g0 + 0.05, { ...S(L0), stop: true, k: 'in' }).hand('l', b.act, { ...S(L1), stop: true }).hand('l', b.act + 0.10, S(L1 + 0.012, -0.050, -0.02)); F(g0 - 0.10, OPEN); F(g0 + 0.02, HK, { lead: 'index', lag: 0.5 }); F(b.act, HK); F(b.act + 0.07, OPEN, { lag: 0.4 });
    c.gun(g0 - 0.06, mz(0.004, 0.072, 0.002), mr(-4, 2, -10)).gun(b.act - 0.02, mz(0.006, 0.060, 0.004), mr(-1, 0, -6)).gun(b.act + 0.08, mz(0.006, 0.080, -0.002), mr(-7, 0, -12)).kick(b.act + 0.03, [0, 0.20, -0.06], [-50, 10, -40]); up([g0 + 0.05, 'click'], [b.act - 0.03, 'slide'], [b.act + 0.05, 'clunk']);
    c.part('bolt', (t) => { const a = g0 + 0.05; if (t < a) return held(L0); if (t < b.act) { let u = (t - a) / (b.act - a); u = u * u * (0.3 + 0.7 * u); return held(L0 + (L1 - L0) * u); } const u = (t - b.act - 0.015) / 0.045; return u >= 1 ? null : held(L1 * (u < 0 ? 1 : 1 - u * u)); });
  } else if (way === 'slide') { // 엄지로 멈치를 눌러 슬라이드를 앞으로
    last = b.act; c.gun(b.act - 0.10, [-0.006, -0.012, 0.016], [6, 3, 8]).gun(b.act + 0.05, [0, 0.010, 0.004], [1, 1, 3]).kick(b.act, [0, 0.16, -0.08], [-64, 6, -26]); up([b.act, 'slide'], [b.act + 0.04, 'clunk']); c.fingers('r', b.act - 0.12, { ...OFF, thumb: [60, 8, 12, 44, -35] }).fingers('r', b.act, { ...OFF, thumb: [70, 22, 34, 38, -40] });
    c.part('slide', (t) => { const p = R.part.slide.p, u = (t - b.act) / 0.045; return u >= 1 ? null : { p: V(p.x, p.y - 0.028 * (u < 0 ? 1 : 1 - u * u), p.z) }; });
  } else if (way === 'right') { // 저격총: 오른손으로 노리쇠를 젖혀 당겼다 밂
    const at = (t) => t - b.act + C.a; last = b.fore; c.hand('r', 0, { stop: true }).hand('r', b.act - 0.06, { stop: true }); for (const s of C.S) c.hand('r', b.act + s.t - C.a, { fn: (G, x) => x.toW(G, { p: s.p, q: s.q }) }); c.hand('r', T + 0.06, { stop: true }).hand('r', end, { stop: true });
    for (const [t, sh] of C.sh) c.fingers('r', b.act + t - C.a, sh); const t0 = b.act + C.b0 - C.a, mid = b.act + (C.b0 + C.b1) / 2 - C.a; c.gun(b.fore + 0.06, [-0.050, 0.030, 0.012], [3, 2, -8]).gun(t0 - 0.05, [-0.080, 0.035, 0.022], [4, 3, -18]).gun(mid - 0.05, [-0.076, 0.015, 0.020], [7, 2, -21]).gun(mid + 0.16, [-0.076, 0.040, 0.016], [2, 3, -17]).kick(t0, [0, 0, 0.05], [14, 0, -40]).kick(mid - 0.08, [0, -0.16, 0], [30, 0, 12]).kick(b.act + C.b1 - C.a - 0.06, [0, 0.14, -0.05], [-26, 0, 30]);
    up([t0, 'click'], [mid - 0.14, 'slide'], [mid - 0.05, 'clunk'], [b.act + C.b1 - C.a - 0.16, 'slide'], [b.act + C.b1 - C.a - 0.03, 'clunk']);
    c.part('bolt', (t) => { const L = C.bolt, u = at(t); if (u <= L[0].t || u >= L[L.length - 1].t) return null; let i = 0; while (L[i + 1].t < u) i++; const f = (u - L[i].t) / (L[i + 1].t - L[i].t); return { p: L[i].bp.clone().lerp(L[i + 1].bp, f), q: L[i].bq.clone().slerp(L[i + 1].bq, f) }; });
  }
  // ── 다시 쥐고 정착 ──
  const from = op ? last : b.seat, n = b.fore, gap = Math.min(0.34 * k, (n - from) * 0.55);
  c.hand('l', n - Math.min(0.2 * k, (n - from) * 0.4), two ? { p: [-0.045, 0.0, -0.045], r: [0, 10, -6] } : { p: [-0.062, -0.060, -0.072], r: [2, 14, -6] }).hand('l', n, { stop: true }).hand('l', end, { stop: true }); F(from + 0.15 * k, BACK, { lead: 'index' }); F(n - 0.09, { ...OPEN, thumb: BACK.thumb }); F(n + 0.02, SQ, { lead: 'pinky', lag: 0.5 }); F(n + 0.2, gl);
  c.gun(n - gap, mz(0.008, 0, -0.012), mr(-3, -1, -6)).gun(n - 0.05, [-0.004, -0.008, 0.006], [3, 1, 6]).kick(n, [0.015, 0, -0.10], [-26, 6, -10]); if (way !== 'slide' && way !== 'right') c.gun(n + 0.07, [0, -0.006, -0.005], [-1.4, 0, -1.5]).gun(Math.min(n + 0.26, T), [0, 0, 0], [0.2, 0, 0]); else c.gun(T, [0, 0, 0], [0.2, 0, 0]); c.gun(end, [0, 0, 0], [0, 0, 0]);
  if (way !== 'right') { c.fingers('r', 0, gr).fingers('r', 0.14, OFF).fingers('r', b.seat - 0.1, OFF).fingers('r', b.seat, { ...SQR, index: OFF.index }); if (way !== 'slide') c.fingers('r', n - 0.1, OFF); c.fingers('r', T - 0.05, gr); } else c.fingers('r', 0, gr).fingers('r', 0.14, OFF).fingers('r', b.seat, { ...SQR, index: OFF.index });
  // 시선: 구멍 쪽으로 살짝 숙였다가 돌아옴
  c.cam(0, [0, 0, 0]).cam(0.36 * k, [-0.5, 0.5, -1]).cam(b.al, [-0.9, 0.7, -1.2]).cam(b.seat, [-0.7, 0.5, -1.1]).cam(Math.max(n, last) + 0.05, [0.1, 0, 0]).cam(end, [0, 0, 0]).camKick(b.seat, [15, 0, -9]).camKick(last, [9, way === 'catch' ? -10 : 0, 6]);
  const inHand = (x) => { const w = x.hand('l'), iq = w.q.clone().multiply(h.q.clone().invert()); return { q: iq, p: w.p.clone().sub(h.p.clone().applyQuaternion(iq)) }; }, drop = free && dropped(R, b.click + 0.01, { dn: W + 0.02, slide: gripMag ? 0.13 : 0.1, v: [-0.35, 0.03, 0.0], w: [-120, 60, 220] });
  c.part('mag', (t, x) => t >= b.seat ? null : free ? (t < b.click + 0.01 ? null : t < b.pouch - 0.02 ? drop(t, x) : inHand(x)) : t < b.click ? null : inHand(x));
  const O = two ? { s: 1.06, e: 1.95, E: 2.3, f: 1.45, a: 1.38 } : { s: 1.33, e: 2.25, E: 2.7, f: 1.9, a: 1.66 }; // 살아 있는 스킨(dragon.js)의 몸짓은 옛 시간표로 적혀 있어 거기에 맞추는 표
  c.old = empty && free ? (way === 'right' ? [[0, 0], [b.click, 0.24], [b.seat, O.s], [b.act, 1.72], [T, 3.0], [end, 3.18]] : [[0, 0], [b.click, 0.2], [b.seat, O.s], [b.act, O.a], [T, O.E - 0.3], [end, O.E]]) : [[0, 0], [b.click, 0.2], [b.seat, O.s], [Math.min(b.fore, T - 0.05), O.f], [end, O.e]];
  return c;
}

if (process.env.INFO) for (const id in GUNS) { const R = await loadRig(id); if (R.part.bolt) console.log(id, handleOf(R).toArray().map((x) => x.toFixed(3)).join(',')); }
const list = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(GUNS);
for (const id of list) { const R = await loadRig(id), L = [make(R, id, GUNS[id], false), make(R, id, GUNS[id], true)]; await patch(R, L, ['vm', 'm/vm'].map((d) => new URL(`../../public/assets/${d}/${id}.glb`, import.meta.url).pathname)); }
