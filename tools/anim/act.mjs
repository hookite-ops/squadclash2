// 동작 만들기 도구: 손 모양 묶음 + 총·두 손·손가락·카메라를 짧게 쓰는 Act
import { Clip, rot, V } from './rig.mjs';
const add = (g, d) => Object.fromEntries(Object.entries(g).map(([f, a]) => [f, a.map((x, i) => x + ((d[f] || d.all || [])[i] || 0))]));
// 손 모양 [밑마디, 가운데, 끝, 벌림] · 엄지는 [손바닥 앞으로 든 각, 가운데, 끝, 검지 쪽으로 벌린 각]
export const OPEN = { thumb: [32, 12, 16, 44], index: [16, 14, 8, -7], middle: [22, 19, 10, -1], ring: [28, 23, 13, 5], pinky: [33, 26, 15, 12] };
export const WIDE = { thumb: [24, 5, 8, 58], index: [2, 9, 5, -12], middle: [8, 12, 8, -2], ring: [14, 15, 9, 7], pinky: [18, 18, 11, 17] };
export const LOOSE = { thumb: [42, 20, 28, 26], index: [36, 30, 18, -3], middle: [44, 36, 22, 0], ring: [50, 40, 24, 3], pinky: [48, 40, 26, 7] };
export const FLAT = { thumb: [14, 6, 8, 28], index: [3, 5, 3, -3], middle: [4, 6, 3, 0], ring: [7, 8, 4, 2], pinky: [10, 10, 6, 5] };
export const TWO = { thumb: [64, 34, 44, 4], index: [4, 6, 3, -3], middle: [6, 8, 4, 2], ring: [70, 66, 36, 1], pinky: [74, 66, 38, 3] }; // 검지·중지만 폄
export const FIST = { thumb: [60, 36, 46, 6], index: [68, 72, 40, 0], middle: [74, 76, 42, 0], ring: [76, 76, 42, 0], pinky: [76, 74, 42, 2] };
export const CLAW = { thumb: [44, 22, 38, 44], index: [6, 52, 44, -10], middle: [10, 56, 46, -2], ring: [15, 56, 46, 7], pinky: [20, 54, 44, 16] };
export const POINT = { thumb: [58, 32, 42, 8], index: [2, 5, 3, 0], middle: [66, 70, 40, 0], ring: [72, 72, 40, 1], pinky: [72, 70, 40, 3] };
export const RIP = (p, d = 1) => (t) => { const w = (i) => Math.sin(p * t - i * 0.75) * 0.5 + 0.5; return { thumb: [36, 14, 20, 40], index: [8 + 26 * d * w(0), 10 + 26 * d * w(0.3), 7 + 14 * d * w(0.5), -6], middle: [10 + 28 * d * w(1), 12 + 28 * d * w(1.3), 8 + 14 * d * w(1.5), -1], ring: [13 + 30 * d * w(2), 14 + 28 * d * w(2.3), 9 + 14 * d * w(2.5), 5], pinky: [16 + 30 * d * w(3), 16 + 28 * d * w(3.3), 10 + 14 * d * w(3.5), 11] }; }; // 물결치는 손가락

// 총 하나의 몸짓 도구
export class Act {
  constructor(R, w, name, dur, o) { this.R = R; this.c = new Clip(R, name, dur, o); this.dur = dur; const L = R.hand.l.p; this.pis = L.y < 0; this.Ly = L.y; this.L = L; this.big = /hammer|tempest|storm|blitz|rail|falcon/.test(R.id); this.a = this.pis ? 1.15 : this.big ? 0.82 : 0.95; this.gl = R.grip.l; this.gr = R.grip.r;
    this.SQ = add(this.gl, { all: [6, 7, 4, 0] }); this.OFF = { ...this.gr, index: [12, 24, 13, 0] }; this.HOOK = { thumb: [30, 8, 12, 50], index: this.gr.index, middle: [22, 26, 16, 3], ring: [16, 22, 14, 7], pinky: [12, 18, 12, 14] }; }
  g(t, p, r, o) { this.c.gun(t, p, r.map((x, i) => x), o); return this; }
  push(t0, t1, d) { (this.P = this.P || []).push([t0, t1, d.map((x) => x * (this.pis ? 0.4 : /wasp|mist/.test(this.R.id) ? 0.6 : 1))]); return this; } // 긴 총은 그 사이에 이만큼 더 밀어 화면에 너무 붙지 않게 (G 보다 먼저 부름)
  G(...K) { for (const [t, p, r, o] of K) { let q = p; for (const [a, b, d] of this.P || []) if (t >= a && t <= b) q = q.map((x, i) => x + d[i]); this.c.gun(t, q, r, o); } return this; }
  ev(...e) { this.c.ev.push(...e); return this; } kick(t, p, r) { this.c.kick(t, p, r); return this; }
  shake(t, n, dt, p, r, grow = 1) { for (let i = 0; i < n; i++) { const s = i % 2 ? -1 : 1, q = grow ** i; this.c.kick(t + i * dt, p.map((x) => x * s * q), r.map((x, j) => x * q * (j === 1 ? -s : s))); } return this; }
  cam(...K) { for (const [t, r] of K) this.c.cam(t, r); return this; } ck(t, r) { this.c.camKick(t, r); return this; }
  // 왼손: 아래에서 올라와 t 에 총을 쥠
  grab(t, o = {}) { const c = this.c, y = Math.max(0.02, this.Ly * 0.5); if (!o.no0) c.hand('l', 0, { sp: 'air', at: [-0.3, -0.02, -0.42], f: [0.3, 0.8, 0.45], n: [0.4, -0.2, 0.85] }).fingers('l', 0, LOOSE);
    if (!o.near) c.hand('l', t * 0.56, { sp: 'air', at: [-0.24, y, -0.22], f: [0.35, 0.82, 0.42], n: [0.6, -0.2, 0.75] }); c.hand('l', t - (o.d || 0.11), { p: this.pis ? [-0.05, -0.03, -0.035] : [-0.05, -0.026, -0.055], r: [5, 12, -8] }).hand('l', t, { stop: true }).hand('l', this.dur, { stop: true });
    c.fingers('l', t * 0.5, WIDE).fingers('l', t - 0.07, OPEN).fingers('l', t + 0.02, this.SQ, { lead: 'pinky', lag: 0.5 }).fingers('l', t + 0.22, this.gl); if (o.kick !== 0) c.kick(t + 0.01, [0.03, 0, -0.16], [-46 * this.a, 12, -20]); return this; }
  leave(t, o = {}) { this.c.hand('l', 0, { stop: true }).hand('l', t, { stop: true }).hand('l', t + 0.17, { p: [-0.055, -0.035, -0.07], r: [0, 14, 6] }).fingers('l', 0, this.gl).fingers('l', t - 0.04, this.gl).fingers('l', t + 0.08, o.sh || OPEN, { lead: 'index' }); return this; }
  back(t, o = {}) { const c = this.c; c.hand('l', t - (o.d || 0.3), { p: [-0.06, -0.045, -0.08], r: [4, 14, -6] }).hand('l', t, { stop: true }).hand('l', this.dur, { stop: true }).fingers('l', t - 0.22, WIDE).fingers('l', t - 0.06, OPEN).fingers('l', t + 0.02, this.SQ, { lead: 'pinky', lag: 0.5 }).fingers('l', t + 0.25, this.gl).kick(t, [0.02, 0, -0.12], [-34, 8, -14]); return this; }
  l(t, o, sh, so) { this.c.hand('l', t, o); if (sh) this.c.fingers('l', t, sh, so); return this; } r(t, o, sh, so) { this.c.hand('r', t, o); if (sh) this.c.fingers('r', t, sh, so); return this; }
  // 오른손을 총에서 떼어 제자리에 둠 (총만 돎). d: 손이 총에서 벗어난 자리
  free(d = [0, 0, 0], r = null) { const R = this.R, pv = this.c.piv, h = R.hand.r; return (G) => { const P = pv.clone().applyQuaternion(G.q).add(G.p), q = R.idle.q; const o = h.p.clone().sub(pv).add(V(...d)).applyQuaternion(q).add(P); let hq = q.clone().multiply(h.q); if (r) hq = R.q0.clone().multiply(rot(r)).multiply(R.q0.clone().invert()).multiply(hq); return { p: o, q: hq }; }; }
  spin(t0, t1, o = {}) { return this.spins([[t0, t1]], o); } // 손가락 안에서 돌림
  spins(S, o = {}) { const f = this.free(o.d, o.r), c = this.c, h = o.sh || this.HOOK; c.hand('r', 0, { stop: true }); for (const [t0, t1] of S) c.hand('r', t0, { stop: true }).hand('r', t0 + 0.06, { fn: f }).hand('r', t1 - 0.05, { fn: f }).hand('r', t1, { stop: true }).fingers('r', t0 - 0.05, this.gr).fingers('r', t0 + 0.05, h, { lead: 'pinky' }).fingers('r', t1 - 0.08, h).fingers('r', t1 + 0.01, add(this.gr, { middle: [6, 7, 4, 0], ring: [7, 8, 4, 0], pinky: [8, 8, 5, 0] }), { lead: 'middle', lag: 0.4 }).fingers('r', t1 + 0.25, this.gr); c.hand('r', this.dur, { stop: true }); return this; }
  off(t0, t1) { this.c.fingers('r', t0, this.gr).fingers('r', t0 + 0.2, this.OFF).fingers('r', t1 - 0.2, this.OFF).fingers('r', t1, this.gr); return this; } // 방아쇠에서 손가락 뗌
}
