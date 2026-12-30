// 가벼운 모델(멀리서 보는 용)의 무늬 바로잡기. 면을 많이 줄이면 무늬 조각의 이음매를 건너뛴 면이 생겨 엉뚱한 무늬가 보임
// → 그런 면만 골라, 원래 모델에서 가장 가까운 면의 무늬를 그대로 가져옴
const RES = 1024;

export class Atlas { // 텍스처 한 장에 놓인 무늬 조각들의 지도. add(원본) 을 모두 부른 뒤 fix(원본 번호, 줄인 모델)
  constructor(res = RES) { this.r = res; this.id = new Int32Array(res * res); this.n = 0; this.S = []; }
  add(src) { // src = {pos, uv, idx} (펼친 배열)
    const { pos, uv, idx } = src, nv = pos.length / 3, par = Int32Array.from({ length: nv }, (_, i) => i), find = (a) => { while (par[a] !== a) a = par[a] = par[par[a]]; return a; }, key = new Map();
    for (let i = 0; i < nv; i++) { const k = `${pos[i * 3].toFixed(5)},${pos[i * 3 + 1].toFixed(5)},${pos[i * 3 + 2].toFixed(5)},${uv[i * 2].toFixed(4)},${uv[i * 2 + 1].toFixed(4)}`, j = key.get(k); if (j === undefined) key.set(k, i); else par[find(i)] = find(j); }
    for (let i = 0; i < idx.length; i += 3) { par[find(idx[i])] = find(idx[i + 1]); par[find(idx[i + 1])] = find(idx[i + 2]); }
    const names = new Map(), tri = new Int32Array(idx.length / 3);
    for (let i = 0; i < idx.length; i += 3) { const f = find(idx[i]); let k = names.get(f); if (k === undefined) names.set(f, k = ++this.n); tri[i / 3] = k; this.fill(uv, idx[i], idx[i + 1], idx[i + 2], k); }
    this.S.push({ ...src, tri, tx: texel(src) }); return this.S.length - 1;
  }
  fill(uv, a, b, c, k) {
    const r = this.r, [x0, y0, x1, y1, x2, y2] = [a, b, c].flatMap((i) => [uv[i * 2] * r, uv[i * 2 + 1] * r]), D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0); if (Math.abs(D) < 1e-9) return;
    const P = 1.2 / Math.sqrt(Math.abs(D)); // 조각 가장자리 여유 (한 칸쯤)
    for (let y = Math.max(0, Math.floor(Math.min(y0, y1, y2)) - 1); y <= Math.min(r - 1, Math.ceil(Math.max(y0, y1, y2)) + 1); y++) for (let x = Math.max(0, Math.floor(Math.min(x0, x1, x2)) - 1); x <= Math.min(r - 1, Math.ceil(Math.max(x0, x1, x2)) + 1); x++) {
      const px = x + .5, py = y + .5, u = ((px - x0) * (y2 - y0) - (x2 - x0) * (py - y0)) / D, v = ((x1 - x0) * (py - y0) - (px - x0) * (y1 - y0)) / D;
      if (u > -P && v > -P && u + v < 1 + P && (u >= 0 && v >= 0 && u + v <= 1 || !this.id[y * r + x])) this.id[y * r + x] = k;
    }
  }
  at(u, v) { const r = this.r, x = Math.min(r - 1, Math.max(0, Math.floor(u * r))), y = Math.min(r - 1, Math.max(0, Math.floor(v * r))); return this.id[y * r + x]; }
  inside(U, k) { for (const [a, b, c] of PROBE) if (this.at(U[0] * a + U[2] * b + U[4] * c, U[1] * a + U[3] * b + U[5] * c) !== k) return false; return true; }
  fix(si, d) { // d = {pos, nor, uv, idx, …} 를 고침 (새 꼭짓점을 덧붙임). 고친 면 수를 돌려줌
    const s = this.S[si], { pos: P, uv: T, idx: I } = d, W = Object.keys(d).filter((q) => q !== 'idx' && Array.isArray(d[q])).map((q) => [q, d[q].length / (P.length / 3)]); let n = 0;
    for (let i = 0; i < I.length; i += 3) {
      const t = [I[i], I[i + 1], I[i + 2]], U = t.flatMap((q) => [T[q * 2], T[q * 2 + 1]]); if (U.every((v) => v === 0)) continue; /* 무늬 없는 불빛 */ const k = this.at((U[0] + U[2] + U[4]) / 3, (U[1] + U[3] + U[5]) / 3);
      const [A, B] = areas(P, T, ...t); if (k && this.inside(U, k) && B * s.tx * s.tx < A * 30) continue; if (A < 1e-12) continue;
      const p = t.map((q) => [P[q * 3], P[q * 3 + 1], P[q * 3 + 2]]), c = [0, 1, 2].map((q) => (p[0][q] + p[1][q] + p[2][q]) / 3), nn = cross(sub(p[1], p[0]), sub(p[2], p[0])), nl = Math.hypot(...nn) || 1, j = this.near(s, c, nn.map((v) => v / nl)); if (j < 0) continue;
      const o = [0, 1, 2].map((q) => s.idx[j * 3 + q]), q0 = [0, 1, 2].map((q) => s.pos[o[0] * 3 + q]), e1 = [0, 1, 2].map((q) => s.pos[o[1] * 3 + q] - q0[q]), e2 = [0, 1, 2].map((q) => s.pos[o[2] * 3 + q] - q0[q]), a = dot(e1, e1), b = dot(e1, e2), g = dot(e2, e2), D = a * g - b * b || 1e-20;
      const w = (x, cl) => { const v = sub(x, q0), f = dot(v, e1), h = dot(v, e2); let m = (g * f - b * h) / D, l = (a * h - b * f) / D; if (cl) { m = Math.max(.02, m); l = Math.max(.02, l); const z = m + l; if (z > .98) { m *= .98 / z; l *= .98 / z; } } return [0, 1].map((q) => s.uv[o[0] * 2 + q] + m * (s.uv[o[1] * 2 + q] - s.uv[o[0] * 2 + q]) + l * (s.uv[o[2] * 2 + q] - s.uv[o[0] * 2 + q])); };
      const m = w(c, 1), e = p.map((x) => { const u = w(x), v = [u[0] - m[0], u[1] - m[1]], L = Math.hypot(...v), M = Math.hypot(...sub(x, c)) / s.tx * 1.5; return L > M ? [v[0] * M / L, v[1] * M / L] : v; }); let N = null;
      for (const f of [1, .75, .5, .3, .15, .05]) { N = e.flatMap((v) => [Math.min(1, Math.max(0, m[0] + v[0] * f)), Math.min(1, Math.max(0, m[1] + v[1] * f))]); if (this.inside(N, s.tri[j])) break; N = null; } if (!N) N = [...m, ...m, ...m]; // 조각 안에 들어올 때까지 줄임. 끝내 안 되면 그 자리의 색 하나로
      for (let q = 0; q < 3; q++) { const k0 = P.length / 3; for (const [name, l] of W) for (let z = 0; z < l; z++) d[name].push(d[name][t[q] * l + z]); T[k0 * 2] = N[q * 2]; T[k0 * 2 + 1] = N[q * 2 + 1]; I[i + q] = k0; } n++;
    }
    const map = new Map(), out = {}; for (const [q] of W) out[q] = []; for (let i = 0; i < I.length; i++) { let k = map.get(I[i]); if (k === undefined) { k = map.size; map.set(I[i], k); for (const [q, l] of W) for (let z = 0; z < l; z++) out[q].push(d[q][I[i] * l + z]); } I[i] = k; } Object.assign(d, out); return n;
  }
  near(s, c, n) { // c 에서 가장 가깝고 같은 쪽을 보는 원본 면
    const { pos: P, idx: I } = s; if (!s.cen) { const m = I.length / 3; s.cen = new Float32Array(m * 7); for (let i = 0; i < m; i++) { const [a, b, d] = [I[i * 3], I[i * 3 + 1], I[i * 3 + 2]], A = [0, 1, 2].map((q) => P[a * 3 + q]), B = [0, 1, 2].map((q) => P[b * 3 + q]), C = [0, 1, 2].map((q) => P[d * 3 + q]), N = cross(sub(B, A), sub(C, A)), l = Math.hypot(...N) || 1, m0 = [0, 1, 2].map((q) => (A[q] + B[q] + C[q]) / 3); s.cen.set([...m0, N[0] / l, N[1] / l, N[2] / l, Math.max(...[A, B, C].map((x) => Math.hypot(...sub(x, m0))))], i * 7); } }
    const K = s.cen; let best = -1, bd = 1e30;
    for (let i = 0, m = K.length / 7; i < m; i++) {
      const q = i * 7, dx = c[0] - K[q], dy = c[1] - K[q + 1], dz = c[2] - K[q + 2], r = K[q + 6], l = Math.sqrt(dx * dx + dy * dy + dz * dz), k = n[0] * K[q + 3] + n[1] * K[q + 4] + n[2] * K[q + 5], pen = k > .5 ? 1 : k > 0 ? 1.6 : 4; if ((l - r) * pen > bd) continue;
      const d = pdist(P, I[i * 3], I[i * 3 + 1], I[i * 3 + 2], c) * pen + 1e-5 * pen; if (d < bd) { bd = d; best = i; }
    } return best;
  }
}
export function texel(d) { // 무늬 좌표 1 이 실제로 몇 m 인가 (넓이로 잰 평균)
  if (d.tx) return d.tx; let A = 0, B = 0; for (let i = 0; i < d.idx.length; i += 3) { const [a, b] = areas(d.pos, d.uv, d.idx[i], d.idx[i + 1], d.idx[i + 2]); if (b > 1e-12) { A += a; B += b; } } return (d.tx = B ? Math.sqrt(A / B) : 1);
}
const PROBE = [[1 / 3, 1 / 3, 1 / 3], [.9, .05, .05], [.05, .9, .05], [.05, .05, .9], [.48, .48, .04], [.48, .04, .48], [.04, .48, .48], [.6, .2, .2], [.2, .6, .2], [.2, .2, .6]];
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
function areas(P, T, a, b, c) { const u = [0, 1, 2].map((k) => P[b * 3 + k] - P[a * 3 + k]), v = [0, 1, 2].map((k) => P[c * 3 + k] - P[a * 3 + k]); return [Math.hypot(...cross(u, v)) / 2, Math.abs((T[b * 2] - T[a * 2]) * (T[c * 2 + 1] - T[a * 2 + 1]) - (T[c * 2] - T[a * 2]) * (T[b * 2 + 1] - T[a * 2 + 1])) / 2]; }
function pdist(P, ia, ib, ic, p) { // 점과 삼각형 사이 거리
  const A = [P[ia * 3], P[ia * 3 + 1], P[ia * 3 + 2]], B = [P[ib * 3], P[ib * 3 + 1], P[ib * 3 + 2]], C = [P[ic * 3], P[ic * 3 + 1], P[ic * 3 + 2]], ab = sub(B, A), ac = sub(C, A), ap = sub(p, A), d1 = dot(ab, ap), d2 = dot(ac, ap); const D = (u, v) => Math.hypot(...sub(ap, [0, 1, 2].map((k) => ab[k] * u + ac[k] * v)));
  if (d1 <= 0 && d2 <= 0) return D(0, 0); const bp = sub(p, B), d3 = dot(ab, bp), d4 = dot(ac, bp); if (d3 >= 0 && d4 <= d3) return D(1, 0); const vc = d1 * d4 - d3 * d2; if (vc <= 0 && d1 >= 0 && d3 <= 0) return D(d1 / (d1 - d3), 0);
  const cp = sub(p, C), d5 = dot(ab, cp), d6 = dot(ac, cp); if (d6 >= 0 && d5 <= d6) return D(0, 1); const vb = d5 * d2 - d1 * d6; if (vb <= 0 && d2 >= 0 && d6 <= 0) return D(0, d2 / (d2 - d6)); const va = d3 * d6 - d5 * d4; if (va <= 0 && d4 - d3 >= 0 && d5 - d6 >= 0) { const w = (d4 - d3) / (d4 - d3 + (d5 - d6)); return D(1 - w, w); }
  const den = 1 / (va + vb + vc); return D(vb * den, vc * den);
}
