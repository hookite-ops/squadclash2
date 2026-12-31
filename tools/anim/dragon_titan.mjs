// 흑룡 타이탄 전용 동작 (용을 다루는 사람의 몸짓). 용의 머리·날개·불은 public/dragon.js 의 같은 시간표가 맡음
// GT=<gltf-transform 폴더> node tools/anim/dragon_titan.mjs [출력.glb]
import { loadRig, Clip, save, rot, V, Q } from './rig.mjs';
const R = await loadRig('titan'), out = process.argv[2] || new URL('../../public/assets/anim/dragon_titan.glb', import.meta.url).pathname;
const gl = R.grip.l, gr = R.grip.r, add = (g, d) => Object.fromEntries(Object.entries(g).map(([f, a]) => [f, a.map((x, i) => x + ((d[f] || d.all || [])[i] || 0))]));
// 손 모양 [밑마디, 가운데, 끝, 벌림]
const OPEN = { thumb: [-16, 0, 24, 0], index: [16, 14, 8, -7], middle: [22, 19, 10, -1], ring: [28, 23, 13, 5], pinky: [33, 26, 15, 12] };
const WIDE = { thumb: [-24, -2, 14, 0], index: [2, 9, 5, -12], middle: [8, 12, 8, -2], ring: [14, 15, 9, 7], pinky: [18, 18, 11, 17] };
const LOOSE = { thumb: [-6, 2, 44, 0], index: [36, 30, 18, -3], middle: [44, 36, 22, 0], ring: [50, 40, 24, 3], pinky: [48, 40, 26, 7] };
const CUP = { thumb: [-10, 4, 30, 0], index: [40, 28, 18, -7], middle: [46, 33, 20, -1], ring: [50, 36, 22, 5], pinky: [50, 38, 24, 11] }; // 알을 받쳐 든 손
const SCR = (k) => ({ thumb: [-10, 4, 36, 0], index: [30 + 20 * k, 34 + 20 * k, 20 + 8 * k, -4], middle: [36 + 22 * k, 38 + 20 * k, 22 + 8 * k, 0], ring: [42 + 18 * k, 40 + 16 * k, 24, 3], pinky: [44 + 12 * k, 38 + 12 * k, 24, 7] });
const SQL = add(gl, { all: [7, 8, 5, 0] }), SQR = add(gr, { middle: [6, 7, 4, 0], ring: [7, 8, 4, 0], pinky: [8, 8, 5, 0], thumb: [0, 5, 6, 0] }), OFFT = add(gr, { index: [4, -74, -10, 0] }); // 꽉 쥠 · 방아쇠에서 손가락을 뗌
// 알을 아래에서 받친 자리 (탄창 뼈 기준)
const mg = R.part.mag, hq = R.handQ('l', [0.42, 0.86, 0.3], [-0.12, -0.2, 0.97]), hold = { p: V(-0.040, 0.082, -0.128).sub(mg.p).applyQuaternion(mg.q.clone().invert()), q: mg.q.clone().invert().multiply(hq) };
const inHand = (c) => { const h = c.hand('l'), iq = h.q.clone().multiply(hold.q.clone().invert()); return { q: iq, p: h.p.clone().sub(hold.p.clone().applyQuaternion(iq)) }; };
// 낡은 알: 발에서 놓여 돌며 떨어짐 (총 기준 → 세계 → 총 기준)
const tossed = (t0, v, w) => { let st = null; return (t, c) => { if (!st) st = c.toW(c.G, { p: mg.p, q: mg.q }); const d = t - t0, g = V(v[0] * d, v[1] * d, v[2] * d - 2.6 * d * d).applyQuaternion(R.q0), q = R.q0.clone().multiply(rot([w[0] * d, w[1] * d, w[2] * d])).multiply(R.q0.clone().invert()).multiply(st.q); return c.toL(c.G, { p: st.p.clone().add(g), q }); }; };

// ── 꺼내기: 축 처진 용을 끌어 올리면 깨어나 날아오르려 하고, 왼손으로 목을 눌러 잡음 ──
const draw = new Clip(R, 'Draw', 1.6, { ready: 1.0, hz: [6.2, 6.2, 6.6, 5.6, 5.2, 4.8], z: 0.6, hold, ev: [[0.05, 'slide'], [0.57, 'clunk']] })
  .gun(0, [0.03, -0.1, -0.24], [-46, 26, 54]).gun(0.13, [0.01, -0.06, -0.12], [-30, 20, 38]).gun(0.32, [-0.045, 0.01, 0.055], [17, -5, -20]).gun(0.5, [-0.02, 0.035, 0.035], [11, 7, 6]).gun(0.63, [0.0, -0.012, -0.02], [-6, -2, -5]).gun(0.8, [0, -0.014, 0.006], [4, 0, 1.5]).gun(0.98, [0, 0, 0], [0.5, 0, 0]).gun(1.25, [0, 0, 0], [0, 0, 0])
  .kick(0.27, [0, 0.1, 0.5], [170, 0, -60]).kick(0.585, [0, 0, -0.35], [-120, 30, 40]);
for (let i = 0; i < 5; i++) draw.kick(0.72 + i * 0.055, [0, -0.05 + 0.01 * i, 0.03 * (i % 2 ? -1 : 1)], [18 * (i % 2 ? -1 : 1), 26 * (i % 2 ? 1 : -1), 48 * (i % 2 ? -1 : 1)]); // 포효의 떨림
draw.hand('l', 0, { sp: 'air', at: [-0.3, -0.02, -0.42], f: [0.3, 0.8, 0.45], n: [0.3, -0.2, 0.9] }).hand('l', 0.24, { sp: 'air', at: [-0.27, 0.09, -0.24], f: [0.35, 0.72, 0.6], n: [0.2, -0.35, 0.9] }).hand('l', 0.45, { p: [-0.055, -0.03, -0.062], r: [6, 14, -8] }).hand('l', 0.575, { stop: true }).hand('l', 1.6, { stop: true })
  .fingers('l', 0, LOOSE).fingers('l', 0.3, WIDE).fingers('l', 0.5, OPEN).fingers('l', 0.6, SQL, { lead: 'pinky', lag: 0.5 }).fingers('l', 0.9, SQL).fingers('l', 1.15, gl)
  .fingers('r', 0, OFFT).fingers('r', 0.32, SQR).fingers('r', 0.85, SQR).fingers('r', 1.0, gr)
  .cam(0, [-0.6, 0.6, 1.2]).cam(0.36, [1.5, -0.4, -1.2]).cam(0.62, [-1.2, 0.2, 0.7]).cam(0.8, [0.7, 0, -0.2]).cam(1.1, [0, 0, 0]);

// ── 장전: 식은 알을 털어 내고 → 새 알을 입 앞에 → 불로 달굼 → 발에 끼움 → 목을 다시 잡음 ──
function reload(empty) {
  const k = empty ? 0.9 : 1, T = (t) => t * k, S = T(1.78), N2 = empty ? 1.98 : 2.27, end = empty ? 3.2 : 3.0; // S 끼우는 순간 · N2 목을 잡는 순간
  const c = new Clip(R, empty ? 'ReloadEmpty' : 'Reload', end, { ready: 2.42, hz: [5, 5, 5.4, 4.8, 4.6, 4.4], z: 0.64, hold, ev: [[T(0.3), 'click'], [T(0.34), 'slide'], [S, 'clunk'], [S + 0.05, 'click'], ...(empty ? [[2.16, 'slide'], [2.3, 'clunk']] : [])] });
  const up = [0.03, -0.06, 0.07], rr = [26, 10, 72];
  c.gun(0, [0, 0, 0], [0, 0, 0]).gun(T(0.11), [0.004, -0.012, -0.014], [-4, -2, -7]).gun(T(0.36), up, rr).gun(T(0.55), [0.034, -0.05, 0.055], [22, 11, 66]).gun(T(0.98), [0.05, -0.1, 0.066], [20, 6, 66]).gun(T(1.42), [0.046, -0.11, 0.07], [22, 8, 62]).gun(T(1.62), [0.03, -0.05, 0.062], [24, 11, 70]).gun(S, [0.034, -0.045, 0.06], [23, 10, 72]).gun(S + 0.14, [0.026, -0.055, 0.085], [28, 8, 62]).gun(N2 - 0.05, [0.004, -0.02, 0.014], [7, 2, 13]).gun(N2 + 0.1, [0, -0.004, -0.008], [-2, -0.5, -3]);
  if (empty) c.gun(2.14, [0, -0.006, 0.004], [3, 0, 0]).gun(2.32, [0, -0.02, 0.012], [6, 0, 1]).gun(2.55, [0, 0, 0], [0.4, 0, 0]).gun(end - 0.2, [0, 0, 0], [0, 0, 0]); else c.gun(2.5, [0, 0, 0.001], [0.6, 0, 0.4]).gun(end - 0.2, [0, 0, 0], [0, 0, 0]);
  c.kick(T(0.28), [0.1, 0, 0.25], [40, -30, 210]).kick(S, [0, 0.05, 0.42], [90, -20, -150]).kick(N2, [0, 0, -0.2], [-70, 14, -30]);
  for (let i = 0; i < 6; i++) c.kick(T(1.06) + i * 0.06, [0, -0.035, 0.02], [8 * (i % 2 ? -1 : 1), 9 * (i % 2 ? 1 : -1), 14 * (i % 2 ? -1 : 1)]); // 불을 뿜는 반동
  if (empty) for (let i = 0; i < 4; i++) c.kick(2.18 + i * 0.05, [0, -0.09, 0.05], [30, 26 * (i % 2 ? 1 : -1), 36 * (i % 2 ? -1 : 1)]);
  c.hand('l', 0, { stop: true }).hand('l', T(0.1), { p: [0, 0, -0.004], stop: true }).hand('l', T(0.24), { p: [-0.06, -0.05, -0.07], r: [-6, 16, 10] }).hand('l', T(0.5), { sp: 'air', at: [-0.31, -0.02, -0.36], f: [0.1, 0.85, -0.3], n: [0.4, 0.2, 0.9] }).hand('l', T(0.66), { sp: 'air', at: [-0.29, -0.04, -0.4], f: [0.25, 0.9, 0.05], n: [0.2, 0, 1] })
    .hand('l', T(0.88), { mag: [-0.03, 0.1, -0.27], mr: [-20, 10, 20] }).hand('l', T(1.06), { mag: [-0.012, 0.19, -0.2], mr: [-26, 6, 8] }).hand('l', T(1.24), { mag: [-0.01, 0.195, -0.185], mr: [-30, -12, 4] }).hand('l', T(1.42), { mag: [-0.014, 0.185, -0.19], mr: [-24, 14, 10] })
    .hand('l', T(1.63), { mag: [-0.006, -0.012, -0.075], mr: [6, 5, -4], k: 'in' }).hand('l', S, { mag: [0, 0, 0], stop: true }).hand('l', S + 0.09, { mag: [0, 0, 0.0], stop: true }).hand('l', S + 0.24, { p: [-0.06, -0.075, -0.1], r: [4, 12, 8] }).hand('l', N2, { stop: true }).hand('l', end, { stop: true })
    .fingers('l', 0, gl).fingers('l', T(0.08), gl).fingers('l', T(0.2), WIDE, { lead: 'index' }).fingers('l', T(0.5), LOOSE).fingers('l', T(0.72), CUP, { lead: 'pinky' }).fingers('l', S - 0.05, CUP).fingers('l', S + 0.04, OPEN, { lag: 0.4 }).fingers('l', S + 0.16, WIDE).fingers('l', N2 - 0.05, OPEN).fingers('l', N2 + 0.03, SQL, { lead: 'pinky', lag: 0.5 }).fingers('l', N2 + 0.3, empty ? SQL : gl).fingers('l', end - 0.3, gl)
    .fingers('r', 0, gr).fingers('r', T(0.14), OFFT).fingers('r', N2 - 0.1, OFFT).fingers('r', N2 + 0.02, SQR).fingers('r', 2.4, gr)
    .cam(0, [0, 0, 0]).cam(T(0.36), [0.6, 0.8, -1.4]).cam(T(1.1), [1.4, 0.9, -1.2]).cam(T(1.42), [1.2, 1, -1.1]).cam(S, [-0.4, 0.7, -1.5]).cam(N2, [-0.8, 0, 0.6]).cam(end - 0.4, [0, 0, 0]).camKick(S, [26, 0, -20]).camKick(N2, [-14, 0, 8]);
  const drop = tossed(T(0.29), [-0.62, 0.2, 0.42], [-260, 120, 300]);
  c.part('mag', (t, x) => { if (t < T(0.29) || t >= S) return null; if (t < T(0.62)) return drop(t, x); return inHand(x); });
  if (empty) c.part('bolt', (t) => { const b = R.part.bolt.p, u = t - 2.14; if (u < 0 || u > 0.42) return null; const z = u < 0.13 ? 1 - (1 - u / 0.13) ** 2 : u < 0.2 ? 1 : 1 - ((u - 0.2) / 0.08) ** 2; return { p: V(b.x, b.y - 0.03 * Math.max(0, z), b.z + 0.004 * Math.max(0, z)) }; }); // 등지느러미가 스스로 젖혀졌다 닫힘
  return c;
}
// ── 살펴보기: 턱 밑을 긁어 줌 → 나를 돌아봄 → 놓아 주면 날개를 치며 불을 뿜음 → 목을 토닥이며 다시 쥠 ──
const insp = new Clip(R, 'Inspect', 5.8, { hz: [3.6, 3.6, 4, 3.4, 3.4, 3.2], z: 0.68, hold, ev: [[0.12, 'slide'], [5.05, 'clunk']] })
  .gun(0, [0, 0, 0], [0, 0, 0]).gun(0.14, [0.01, -0.01, -0.016], [-3, -4, 4]).gun(0.7, [-0.045, -0.01, 0.062], [7, 25, -14]).gun(1.3, [-0.05, -0.006, 0.068], [9, 28, -17]).gun(1.95, [-0.046, -0.01, 0.064], [7, 26, -14]).gun(2.35, [0.012, -0.03, 0.05], [3, 10, -8]).gun(2.8, [0.016, -0.028, 0.056], [5, 11, -11]).gun(3.12, [0.0, -0.03, -0.012], [-6, 8, 4]).gun(3.5, [-0.012, -0.03, -0.004], [2, 10, 9]).gun(4.35, [-0.012, -0.045, -0.01], [1, 9, 7]).gun(4.75, [-0.012, -0.02, 0.018], [4, 6, 5]).gun(5.1, [0, 0, 0], [1, 0, 0]).gun(5.5, [0, 0, 0], [0, 0, 0])
  .kick(3.16, [0, 0, 0.42], [60, 0, 30]).kick(3.5, [0, 0, 0.5], [70, 10, -30]).kick(3.84, [0, 0, 0.3], [30, 0, 20]).kick(5.05, [0, 0, -0.14], [-34, 6, -12]).kick(5.3, [0, 0, -0.09], [-22, 0, -8]);
for (let i = 0; i < 9; i++) insp.kick(3.62 + i * 0.075, [0, -0.06, 0.015], [12 * (i % 2 ? -1 : 1), 14 * (i % 2 ? 1 : -1), 22 * (i % 2 ? -1 : 1)]);
const chin = (dy, k = 0) => ({ at: [-0.165 + dy * 0.8, 0.392 + dy * 0.6, -0.03 + 0.004 * k], f: [0.62, 0.42, 0.42], n: [-0.36, -0.12, 0.92] }); // 용이 왼쪽으로 목을 튼 자리의 턱 밑
insp.hand('l', 0, { stop: true }).hand('l', 0.2, { p: [0, 0.004, -0.006] }).hand('l', 0.72, { ...chin(-0.01), stop: true }); for (let i = 0; i < 6; i++) insp.hand('l', 0.9 + i * 0.16, chin(i % 2 ? -0.02 : 0.014, i % 2)); // 긁적긁적
insp.hand('l', 1.98, { ...chin(0, 0) }).hand('l', 2.25, { p: [-0.09, -0.02, -0.09], r: [0, 20, 0] }).hand('l', 2.75, { sp: 'air', at: [-0.31, 0.06, -0.24], f: [0.3, 0.85, 0.35], n: [0.45, -0.2, 0.85] }).hand('l', 3.1, { sp: 'air', at: [-0.31, 0.08, -0.22], f: [0.3, 0.8, 0.45], n: [0.45, -0.3, 0.85] }).hand('l', 3.55, { sp: 'air', at: [-0.3, 0.17, -0.02], f: [0.12, 0.35, 0.92], n: [0.35, 0.9, -0.25] }).hand('l', 4.2, { sp: 'air', at: [-0.31, 0.16, -0.03], f: [0.1, 0.42, 0.9], n: [0.35, 0.88, -0.3] })
  .hand('l', 4.72, { p: [-0.065, -0.04, -0.075], r: [5, 14, -6] }).hand('l', 5.05, { stop: true }).hand('l', 5.17, { p: [-0.012, -0.004, -0.022] }).hand('l', 5.3, { stop: true }).hand('l', 5.8, { stop: true })
  .fingers('l', 0, gl).fingers('l', 0.2, OPEN).fingers('l', 0.7, SCR(0.3)); for (let i = 0; i < 6; i++) insp.fingers('l', 0.9 + i * 0.16, SCR(i % 2 ? 1 : 0.1), { lag: 1.2 });
insp.fingers('l', 1.98, SCR(0.2)).fingers('l', 2.3, OPEN).fingers('l', 2.9, LOOSE).fingers('l', 3.5, WIDE).fingers('l', 4.2, WIDE).fingers('l', 4.7, OPEN).fingers('l', 5.06, gl, { lead: 'pinky' }).fingers('l', 5.18, OPEN).fingers('l', 5.32, SQL, { lead: 'pinky' }).fingers('l', 5.6, gl)
  .fingers('r', 0, gr).fingers('r', 0.3, OFFT).fingers('r', 3.0, OFFT).fingers('r', 3.2, add(SQR, { index: [4, -74, -10, 0] })).fingers('r', 4.4, OFFT).fingers('r', 5.1, gr)
  .cam(0, [0, 0, 0]).cam(0.7, [-0.8, 0.9, 0.5]).cam(2.3, [-0.5, 0.7, 0.3]).cam(3.5, [2.2, 0.6, -0.6]).cam(4.3, [2, 0.5, -0.5]).cam(5.1, [0, 0, 0]).camKick(2.62, [-22, 6, 10]);
await save(R, [draw, reload(false), reload(true), insp], out);
