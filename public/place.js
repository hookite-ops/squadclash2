// SQUAD CLASH 2 — 충돌 상자를 어떤 소품으로 보여 줄지: props.js 의 모델을 상자 크기에 맞춰 늘리거나 이어 붙인다 (충돌은 상자 그대로)
const PI = Math.PI, H = PI / 2;
const TINT = { cR: 0xbd4436, cB: 0x2b68aa, cG: 0x2f8a63, cY: 0xdca02a, cW: 0xd3d8dc, cO: 0xd4672a, trainA: 0x3f78b8, trainB: 0xd6dadf };
const CAR = [0xc23a30, 0x2f66b0, 0xe6e8ea, 0x2c3038, 0x2f9468, 0xd9a02c, 0x7f8a96];
const DRUM = [0x2f74b8, 0xc0402f, 0xe0a828], CAB = [0x2b6cb4, 0xc4412f, 0xdadee2, 0xe09a26], CRATE = [null, null, 0xf0b445, 0x8fb0cc, 0xc9d2d9];
export const hash = (x, y, z = 0) => { let h = Math.imul(Math.round(x * 8), 73856093) ^ Math.imul(Math.round(y * 8), 19349663) ^ Math.imul(Math.round(z * 8), 83492791); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
// 긴 쪽을 따라 놓기: ry = 앞(소품의 -z)이 상자의 작은 쪽 끝을 보게, at(d) = 앞 끝에서 d 만큼 들어간 자리. flip 이면 반대쪽이 앞
export function run(b, flip = false, lx = b.max[0] - b.min[0] > b.max[2] - b.min[2]) {
  const [x0, y0, z0] = b.min, [x1, y1, z1] = b.max, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
  return { L: lx ? x1 - x0 : z1 - z0, W: lx ? z1 - z0 : x1 - x0, H: y1 - y0, y: y0, ry: (lx ? H : 0) + (flip ? PI : 0), at: (d) => (lx ? [flip ? x1 - d : x0 + d, cz] : [cx, flip ? z1 - d : z0 + d]) };
}
export function placer(props, boxes, o = {}) {
  const put = (set, name, p, y, ry, s, tint = null, far = 0) => props.put(set, name, p[0], y, p[1], ry, s, tint, far);
  const trucks = boxes.filter((b) => b.m === 'truckBox'), mid = (b) => [(b.min[0] + b.max[0]) / 2, (b.min[2] + b.max[2]) / 2];
  const cont = (b, lo = '') => { // 컨테이너: 문 있는 끝 + 가운데 마디 + 막힌 끝
    const r = run(b, hash(b.min[0], b.min[2], b.min[1]) < 0.5), n = Math.max(1, Math.round((r.L - 2) / 2)), k = (r.L - 2) / 2 / n, w = r.W / 2.5, h = r.H / 2.6, c = TINT[b.m] ?? 0xffffff;
    put('yard', 'cend' + lo, r.at(1), r.y, r.ry, [w, h, 1], c); for (let i = 0; i < n; i++) put('yard', 'cmid' + lo, r.at(1 + (i + 0.5) * 2 * k), r.y, r.ry, [w, h, k], c); put('yard', 'cbak' + lo, r.at(r.L - 1), r.y, r.ry + PI, [w, h, 1], c);
  };
  const panels = (b) => { // 얇은 난간·가림판
    const r = run(b), n = Math.max(1, Math.round(r.L / 1.5)), m = Math.max(1, Math.round(r.H / 1.15)), k = r.L / n;
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) put('yard', 'panel', r.at((i + 0.5) * k), r.y + (r.H / m) * j, r.ry, [Math.min(1.6, r.W / 0.12), r.H / m, k / 1.5]);
  };
  const DO = {
    cR: cont, cB: cont, cG: cont, cY: cont, cW: cont, cO: cont,
    crate(b) {
      const [x0, y0, z0] = b.min, [x1, y1, z1] = b.max, nx = Math.max(1, Math.round((x1 - x0) / 2)), nz = Math.max(1, Math.round((z1 - z0) / 2)), ny = Math.max(1, Math.round((y1 - y0) / 1.35)), w = (x1 - x0) / nx, d = (z1 - z0) / nz, h = (y1 - y0) / ny;
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) for (let k = 0; k < nz; k++) { const x = x0 + (i + 0.5) * w, z = z0 + (k + 0.5) * d, q = hash(x, z, y0 + j), t = (q * 4) | 0, odd = t & 1; put('yard', 'crate', [x, z], y0 + j * h, t * H, [(odd ? d : w) / 2, h / 1.3, (odd ? w : d) / 2], CRATE[(q * 97 | 0) % CRATE.length]); }
    },
    barrel(b) { const w = b.max[0] - b.min[0], q = hash(b.min[0], b.min[2], b.min[1]); put('yard', 'drum', mid(b), b.min[1], q * 6.283, [w / 0.8, (b.max[1] - b.min[1]) / 1.1, w / 0.8], DRUM[(q * 31 | 0) % 3]); },
    barrier(b) {
      const r = run(b); if (r.W < 0.35) return panels(b);
      const w = r.W / 0.6, h = r.H / 1.2, n = Math.max(0, Math.round(r.L - 1)), k = n ? (r.L - 1) / n : 1, e = n ? 1 : r.L;
      put('yard', 'bare', r.at(0.5 * e), r.y, r.ry, [w, h, e]); for (let i = 0; i < n; i++) put('yard', 'barm', r.at(0.5 + (i + 0.5) * k), r.y, r.ry, [w, h, k]); put('yard', 'bare', r.at(r.L - 0.5 * e), r.y, r.ry + PI, [w, h, e]);
    },
    fence: panels,
    bollard(b) { const w = b.max[0] - b.min[0]; put('yard', 'bollard', mid(b), b.min[1], 0, [w / 0.5, (b.max[1] - b.min[1]) / 0.7, w / 0.5]); },
    forklift(b) { put('truck', 'lift', mid(b), b.max[1] - 2, 0, 1, 0xf2b632); },
    truckCab(b) { // 앞은 짐칸 반대쪽
      const c = mid(b), t = trucks.map(mid).sort((p, q) => Math.hypot(p[0] - c[0], p[1] - c[1]) - Math.hypot(q[0] - c[0], q[1] - c[1]))[0] || [c[0] + 1, c[1]], dx = c[0] - t[0], dz = c[1] - t[1];
      put('truck', 'cab', c, b.max[1] - 2.5, Math.abs(dx) > Math.abs(dz) ? (dx < 0 ? H : -H) : dz < 0 ? 0 : PI, 1, CAB[(hash(c[0], c[1]) * 37 | 0) % 4]);
    },
    truckBox(b) {
      const c = mid(b), t = boxes.filter((q) => q.m === 'truckCab').map(mid).sort((p, q) => Math.hypot(p[0] - c[0], p[1] - c[1]) - Math.hypot(q[0] - c[0], q[1] - c[1]))[0] || [c[0] - 1, c[1]], dx = t[0] - c[0], dz = t[1] - c[1], r = run(b);
      put('truck', 'cargo', c, b.max[1] - 3.4, Math.abs(dx) > Math.abs(dz) ? (dx < 0 ? H : -H) : dz < 0 ? 0 : PI, [r.W / 2.8, 1, r.L / 6.1]);
    },
    flatbed(b) { // 화차
      const r = run(b), n = Math.max(1, Math.round((r.L - 2) / 2)), k = (r.L - 2) / 2 / n, w = r.W / 2.43, c = 0x5d6875, e = r.L > 8 ? 1.75 : 1.4, g = Math.max(0.87, w);
      put('truck', 'cap', r.at(1), r.y, r.ry, [w, r.H / 0.9, 1], c); for (let i = 0; i < n; i++) put('truck', 'mid', r.at(1 + (i + 0.5) * 2 * k), r.y, r.ry, [w, r.H / 0.9, k], c); put('truck', 'cap', r.at(r.L - 1), r.y, r.ry + PI, [w, r.H / 0.9, 1], c);
      for (const d of [e, r.L - e]) put('truck', 'bogie', r.at(d), r.y, r.ry, [g, 1, 1]);
    },
    trainA(b) { const r = run(b), n = Math.max(1, Math.round((r.L - 5) / 3)), k = (r.L - 5) / 3 / n, s = [r.W / 3, r.H / 3.4], c = TINT[b.m]; put('transit', 'tend', r.at(2.5), r.y, r.ry, [...s, 1], c); for (let i = 0; i < n; i++) put('transit', 'tmid', r.at(2.5 + (i + 0.5) * 3 * k), r.y, r.ry, [...s, k], c); put('transit', 'tend', r.at(r.L - 2.5), r.y, r.ry + PI, [...s, 1], c); },
    bus(b) { const r = run(b, hash(b.min[0], b.min[2]) < 0.5); put('transit', 'bus', r.at(r.L / 2), r.y, r.ry, [r.W / 2.6, r.H / 3.1, r.L / 11], hash(b.min[2], b.min[0]) < 0.5 ? 0x2f9470 : 0x2f6fb8); },
    car(b) { const q = hash(b.min[0], b.min[2]), r = run(b, q < 0.5); put('car', 'car', r.at(r.L / 2), r.y, r.ry, [1, r.H / 1.5, 1], CAR[(q * 61 | 0) % CAR.length]); },
  };
  DO.trainB = DO.trainA;
  const place = (b) => { const f = DO[b.m]; if (!f) return false; props.from = b; f(b); props.from = null; return true; };
  return Object.assign(place, { put, cont, DO });
}
