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
const FR = { n: 0, s: PI, w: H, e: -H }; // 앞(소품의 -z)이 볼 쪽: n = -z, s = +z, w = -x, e = +x
const CLOTH = [0xc8553d, 0x2f7f8f, 0xd9a23a, 0x5a7d4a], BLANKET = [0x4f7fa8, 0xb4574a, 0x6f8f5f, 0xc9a45a, 0x7a6aa0], NEON = [0xff4fa0, 0x3fd8ff, 0xffb03a, 0x6dff9e, 0xb98cff, 0xff6a4a, 0x59a7ff, 0xffe26a];
export function placer(props, boxes, o = {}) {
  const put = (set, name, p, y, ry, s, tint = null, far = 0) => props.put(set, name, p[0], y, p[1], ry, s, tint, far), isle = o.theme === 'isle';
  // 벽에 등을 대고 선 물건의 앞: 네 쪽 중 막힌 쪽의 반대를 봄. long 이면 얇은 쪽(앞뒤)만 따짐
  const solid = (x, y, z, b) => boxes.some((q) => q !== b && !q.nv && x > q.min[0] && x < q.max[0] && y > q.min[1] && y < q.max[1] && z > q.min[2] && z < q.max[2]);
  const face = (b, long = true) => {
    const w = b.max[0] - b.min[0], d = b.max[2] - b.min[2], c = [(b.min[0] + b.max[0]) / 2, (b.min[2] + b.max[2]) / 2], y = b.max[1] - 0.3, S = !long || Math.abs(w - d) < 0.05 ? 'nswe' : w > d ? 'ns' : 'we'; let best = null, bs = -1;
    for (const k of S) { const dx = k === 'e' ? 1 : k === 'w' ? -1 : 0, dz = k === 's' ? 1 : k === 'n' ? -1 : 0; let f = 0; while (f < 5 && !solid(c[0] + dx * (w / 2 + 0.15 + f * 0.6), y, c[1] + dz * (d / 2 + 0.15 + f * 0.6), b)) f++; const v = f + hash(c[0], c[1], k.charCodeAt(0)) * 0.5; if (v > bs) { bs = v; best = k; } }
    return FR[best];
  };
  const dims = (b) => { const w = b.max[0] - b.min[0], d = b.max[2] - b.min[2]; return [Math.max(w, d), b.max[1] - b.min[1], Math.min(w, d), w >= d]; }; // [긴 쪽, 높이, 짧은 쪽, 긴 쪽이 x 인지]
  // 긴 쪽이 소품의 x 인 물건을 상자에 맞춤 (sx, sy, sz = 소품 본래 크기)
  const fit = (set, name, b, sx, sy, sz, tint = null, far = 0, ry = null) => { const [L, h, W, ax] = dims(b), c = [(b.min[0] + b.max[0]) / 2, (b.min[2] + b.max[2]) / 2], a = ry === null ? (ax ? 0 : H) + (hash(c[0], c[1]) < 0.5 ? PI : 0) : ry; put(set, name, c, b.max[1] - h, a, [L / sx, h / sy, W / sz], tint, far); };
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
  const near = (list, b, r) => list.some((q) => Math.abs((q.min[0] + q.max[0] - b.min[0] - b.max[0]) / 2) < r && Math.abs((q.min[2] + q.max[2] - b.min[2] - b.max[2]) / 2) < r && Math.abs(q.min[1] - b.min[1]) < 3.5), cloths = boxes.filter((b) => b.m === 'cloth'), roofs = boxes.filter((b) => b.m === 'metal' && Math.abs(dims(b)[0] - 5) < 0.1 && dims(b)[1] < 0.3), gy = (b) => b.max[1] - Math.round((b.max[1] - b.min[1]) * 10 - 0.6) / 10;
  Object.assign(DO, {
    machine(b) {
      const [L, h, W, ax] = dims(b), c = mid(b), q = hash(c[0], c[1]);
      if (h < 2 && L < 1.3) put('street', 'vend', c, b.max[1] - 1.9, face(b), 1, [0x2f6fb8, 0xc8403a, 0xe8ebee, 0x2f9470][(q * 37) | 0 & 3]);
      else if (L < 1.8) put('street', 'dump', c, b.max[1] - 1.4, face(b), 1, [0x3a7a5a, 0x2f5f8a, 0x5d6872][((q * 37) | 0) % 3]);
      else if (L < 2.8) put('street', 'gen', c, b.max[1] - 1.3, face(b), 1, 0xd9a02c);
      else if (L > 15) DO.trainA({ ...b, m: 'trainB', min: [b.min[0], b.max[1] - 3.6, b.min[2]] });
      else if (L > 13) { const n = Math.round(L / 2), k = L / n; for (let i = 0; i < n; i++) put('civic', 'conv', ax ? [b.min[0] + (i + 0.5) * k, c[1]] : [c[0], b.min[2] + (i + 0.5) * k], b.min[1], ax ? 0 : H, [k / 2, h / 1.44, W / 1.2], 0xd9a02c); }
      else if (L > 5.5 && W > 5) fit('civic', 'crush', b, 6, 4, 6, 0xd98a2c);
      else if (L > 5.5) fit('civic', 'cnc', b, 6, 2.2, 2, 0xd8dee4, 0, face(b));
      else if (L > 3.9) fit('street', 'chill', b, 4, 2.7, 4, 0xc4ccd4);
      else fit('street', 'trafo', b, 3, 2.6, 3, 0x7f8f9c);
      return true;
    },
    vent(b) { const [L, h, W] = dims(b); fit('street', 'vent', b, 2, 0.8, 2, 0xb9c1c8); },
    crane(b) { const [L, h, W] = dims(b); if (h > 8) put('civic', 'cleg', mid(b), b.max[1] - (h - 0.1), 0, [L / 1.2, (h - 0.1) / 10, W / 1.2], 0xd98a2c); else put('street', 'column', mid(b), b.min[1], 0, [L / 0.5, h / 3.8, W / 0.5], h > 5 ? 0xd98a2c : 0xc9d0d6); },
    wood(b) {
      const [L, h, W, ax] = dims(b), H0 = b.max[1] - gy(b), c = mid(b), y = gy(b), lng = (a, z) => (ax ? [b.min[0] + a, c[1] + z] : [c[0] + z, b.min[2] + a]);
      if (near(cloths, b, 1.3)) return true;                                                             // 노점에 들어 있음
      if (near(roofs, b, 1.5)) return true;                                                              // 정류장에 들어 있음
      if (h > 2.3 || b.min[1] > 0 && h < 0.5 || W < 0.65 || L < 2 || L > 21) return false;                // 벽·바닥·계단
      if (L > 15) { const n = Math.round(L / 4), k = L / n; for (let i = 0; i < n; i++) put('civic', 'ticket', lng((i + 0.5) * k, 0), b.max[1] - 2.6, face(b), [k / 4, 1, W / 2.4], 0xd9dee3); return true; }
      if (H0 < 0.8 && W < 1) { put('street', 'bench', c, y, ax ? 0 : H, [L / 2.4, H0 / 0.5, W / 0.8]); return true; }
      if (H0 < 0.8) { const n = Math.round(L); for (let i = 0; i < n; i++) put('civic', 'bed', lng((i + 0.5) * (L / n), 0), y, ax ? H : 0, [W / 2.06, H0 / 0.6, 0.94 * (L / n)], BLANKET[i % 5]); return true; }
      if (o.theme === 'castle' && H0 < 1.2) { const n = Math.max(1, Math.round(W / 1.6)); for (let i = 0; i < n; i++) put('civic', 'holo', lng(L / 2, -W / 2 + (i + 0.5) * (W / n)), y, ax ? 0 : H, [L / 6, H0 / 0.98, W / n / 1.6]); return true; }
      if (o.theme === 'castle') { put('town', 'wagon', c, b.max[1] - 1.5, ax ? 0 : H, [L / 3, 1.02, W / 2], CLOTH[(hash(c[0], c[1]) * 41 | 0) & 3]); return true; }
      put('civic', 'lumb', c, y, ax ? 0 : H, [L / 4, H0 / 1.3, W / 2]); return true;
    },
    cloth(b) { const [L, h, W, ax] = dims(b), c = mid(b); put('town', 'stall', c, b.min[1] - 2.3, ax ? 0 : H, [L / 4.6, 1, W / 2.2], CLOTH[(hash(c[0], c[1]) * 41 | 0) & 3]); },
    tentCloth(b) { const w = b.max[0] - b.min[0], c = mid(b), h = b.max[1] - gy(b); put('town', 'tent', c, b.max[1] - h, face(b, false), [w / 5, h / 2.3, w / 5], isle ? 0xb9c08e : [0xd6c39a, 0xc7cfb0, 0xcdb8a0][(hash(c[0], c[1]) * 41 | 0) % 3]); },
    well(b) { const w = b.max[0] - b.min[0]; if (w > 2.9) put('civic', 'fount', mid(b), b.max[1] - 0.62, 0, [w / 3, 1, w / 3]); else put('town', 'well', mid(b), b.max[1] - 1.12, 0, [w / 2.6, 1, w / 2.6]); },
    shipHull() { }, whitePaint() { }, // 예인선은 담장 밖 풍경(outskirts.js)이 통째로 세움
    hay(b) { const w = b.max[0] - b.min[0], h = b.max[1] - gy(b), d = b.max[2] - b.min[2]; put('town', 'hay', mid(b), b.max[1] - h, hash(b.min[0], b.min[2]) < 0.5 ? 0 : H, [w / 2.02, h / 1.39, d / 2.02], null, isle ? 220 : 0); },
    log(b) { const [L, h, W, ax] = dims(b); if (h < 1) return fit('town', 'logb', b, 3, 0.5, 0.5); const n = Math.round(L), k = L / n; for (let i = 0; i < n; i++) put('town', 'pal', ax ? [b.min[0] + (i + 0.5) * k, mid(b)[1]] : [mid(b)[0], b.min[2] + (i + 0.5) * k], b.max[1] - 3, (ax ? 0 : H) + (hash(b.min[0] + i, b.min[2]) < 0.5 ? PI : 0), [k, 0.96 + 0.06 * hash(i, b.min[0]), W / 0.5]); },
    shelf(b) { fit('civic', 'rack', b, 4.5, 3.04, 1, null, isle ? 130 : 0); }, shelfLow(b) { fit('civic', 'gond', b, 4, 1.1, 0.8, null, 90); },
    cabinet(b) { const [L, h, W] = dims(b); if (h < 1) put('civic', 'stool', mid(b), b.min[1], hash(b.min[0], b.min[2]) < 0.5 ? 0 : H, 1, BLANKET[(hash(b.min[0], b.min[2]) * 47 | 0) % 5], 60); else put('civic', 'ward', mid(b), b.min[1], face(b), [L / 1.2, h / 1.8, W / 0.5], null, 80); },
    bed(b) { put('civic', 'bed', mid(b), b.min[1], 0, [0.98, 1, 0.98], BLANKET[(hash(b.min[0], b.min[2]) * 47 | 0) % 5], 80); }, pillow() { },
    tableTop(b) { const [L, h] = dims(b); if (h < 0.2) put('civic', 'table', mid(b), b.max[1] - 0.76, 0, 1, null, 70); else if (L > 0.5) put('civic', 'desk', mid(b), b.min[1], hash(b.min[0], b.min[2]) < 0.5 ? 0 : PI, 1, null, 70); },
    metal(b) { const [L, h, W, ax] = dims(b), c = mid(b); if (Math.abs(L - 5) < 0.1 && h < 0.3) { put('civic', 'stop', c, b.min[1] - 2.4, c[1] > 0 ? 0 : PI, 1); return true; } if (h < 2.7 || h > 3 || W < 2.9 || L > 4.1) return false; put('civic', 'kiosk', c, b.max[1] - 2.8, 0, [L / 4, 1, W / 4], hash(c[0], c[1]) < 0.5 ? 0x2f7fa8 : 0xd9a23a); return true; },
    pump(b) { put('street', 'pump', mid(b), b.min[1], b.max[0] - b.min[0] > 0.9 ? 0 : 0, 1, 0xe8ebee); },
  });
  // ── 맵 자료의 장식. 처리했으면 true ──
  const wins = (d) => {
    for (const [x, y, z, ax, kind] of d.list) {
      const ry = [PI, 0, -H, H][ax], q = hash(x, y, z), p = [x, z];
      if (o.night) {
        if (kind === 2) { put('facade', 'dn', p, y < 0 ? 0 : 0, ry, 1, [0x39424c, 0x5a3b34, 0x2f4a5c][(q * 31 | 0) % 3]); const k = (q * 97 | 0) % 8, n = [ax === 0 ? 1 : ax === 1 ? -1 : 0, ax === 2 ? 1 : ax === 3 ? -1 : 0]; put('facade', 'sg' + k, [x + n[1] * 0.02, z + n[0] * 0.02], 2.42, ry, 1, NEON[(q * 577 | 0) % 8]); }
        else if (!kind) put('facade', 'win0', p, y, ry, 1); else put('facade', 'win' + (1 + (q * 61 | 0) % 3), p, y, ry, 1, [0xffd08a, 0xffe0ac, 0xffc070, 0xcfe6ff][(q * 313 | 0) % 7 % 4]);
      } else if (kind === 2) put('facade', 'dt', p, 0, ry, 1, [0x2f6f7f, 0x7a4a2c, 0x3f6f4a, 0x8a3b2f][(q * 31 | 0) & 3]);
      else put('facade', 'wt', p, y, ry, 1, [0x2f6f7f, 0x7a4a2c, 0x3f6f4a, 0x8a3b2f][(q * 31 | 0) & 3]);
    }
  };
  const DE = {
    wins,
    tentTop() { }, posts() { },
    house(d) { // 문틀·창틀 + 지붕 마루·처마·굴뚝·태양광판
      const { x0, z0, x1, z1, y, top, ops } = d, t = 0.15, far = 170;
      for (const [side, at, w, kind, lv] of ops) for (const f of kind === 'door' ? (lv ? [0, 3] : [0]) : lv === 1 ? [3] : lv === 2 ? [0, 3] : [0]) {
        const door = kind === 'door' && f === 0, p = side === 's' ? [at, z0 + t] : side === 'n' ? [at, z1 - t] : side === 'w' ? [x0 + t, at] : [x1 - t, at], ry = { s: 0, n: PI, w: H, e: -H }[side];
        if (door) put('facade', 'hdoor', p, y, ry, [w / 2, 1, 1], null, far); else put('facade', 'hwin', p, y + f + 1, ry, [w / 1.3, 1, 1], null, far);
      }
      if (!d.gable) return false;
      const O = 0.55, yb = top + 0.22, along = x1 - x0 >= z1 - z0, L = (along ? x1 - x0 : z1 - z0) + O * 2, S = (along ? z1 - z0 : x1 - x0) / 2 + O, c = [(x0 + x1) / 2, (z0 + z1) / 2], n = Math.round(L), k = L / n, a = Math.atan2(d.gable, S), P = (u, v) => (along ? [c[0] + u, c[1] + v] : [c[0] + v, c[1] - u]), r0 = along ? 0 : H, q = hash(x0, z0);
      for (let i = 0; i < n; i++) { const u = -L / 2 + (i + 0.5) * k; put('facade', 'ridge', P(u, 0), yb + d.gable + 0.01, r0, [k, 0.45 + d.gable * 0.28, 1], null, far); for (const s of [1, -1]) put('facade', 'eave', P(u, -s * S), yb + 0.02, r0 + (s > 0 ? 0 : PI), [k, 1, 1], null, far); }
      if (q < 0.6) put('facade', 'flue', P(L * (0.24 - (q * 7 % 0.4)), S * 0.42), yb + d.gable * 0.58, r0, 1, null, far);
      if (q > 0.35) { const m = Math.min(5, Math.floor(L / 1.4)), s = along ? 1 : q < 0.7 ? 1 : -1; for (let i = 0; i < m; i++) { const p = P((i - (m - 1) / 2) * 1.02, s * S * 0.48); put('facade', 'solar', p, yb + d.gable * 0.52 + 0.06, [a, r0 + (s > 0 ? PI : 0) + PI, 0], [1, 1, Math.min(1, (S * 0.8) / 1.65)], null, far); } }
      return false; // 지붕 면은 맵이 그림
    },
    gantry(d) {
      const y = (d.y || 0) + d.h, G = (ax, a0, a1, c, w, h) => { const L = a1 - a0, n = Math.max(1, Math.round(L / 2)), k = L / n; for (let i = 0; i < n; i++) put('civic', 'gird', ax ? [a0 + (i + 0.5) * k, c] : [c, a0 + (i + 0.5) * k], y, ax ? 0 : H, [k / 2, h, w], 0xd98a2c); };
      G(true, d.x0 - 1, d.x1 + 1, d.z0, 1, 1); G(true, d.x0 - 1, d.x1 + 1, d.z1, 1, 1); G(false, d.z0 + 0.5, d.z1 - 0.5, d.x0, 0.8, 0.78); G(false, d.z0 + 0.5, d.z1 - 0.5, d.x1, 0.8, 0.78);
      put('civic', 'troll', [(d.x0 + d.x1) / 2, (d.z0 + d.z1) / 2], y, 0, 1, 0xd98a2c); const cz = (d.z0 + d.z1) / 2; G(true, d.x0, d.x1, cz - 1.4, 0.4, 1); G(true, d.x0, d.x1, cz + 1.4, 0.4, 1);
    },
    dome(d) { put('town', 'dome', [d.x, d.z], d.y, 0, d.r / 3, d.col === 'white' ? 0xf4f5f3 : 0xf0e2c4); },
    spire(d) { put('town', 'spire', [d.x, d.z], d.y, 0, [d.r / 4.6, d.h / 4.5, d.r / 4.6], 0x4a6a86); },
    deco(d) {
      if (d.k === 'glassLit' || d.k === 'glass') return true;
      if (d.k === 'steel' && o.night && d.b[0][4] > 5) return true; // 신호등 기둥 (건물 속에 묻혀 안 보이던 것): 아래 벽걸이 신호등이 대신함
      if (d.k === 'lanternB') { // 네거리 신호등: 건물 모서리 벽에서 팔이 자기 길 쪽으로 나감. 세로 길은 초록, 가로 길은 빨강
        for (const b of d.b) {
          const x = (b[0] + b[3]) / 2, z = (b[2] + b[5]) / 2, up = x * z < 0, ry = up ? (x > 0 ? PI : 0) : x > 0 ? H : -H, c = Math.cos(ry), s = Math.sin(ry), G = 0x35ff9a, R = 0xff4030;
          put('gear', 'sig', [x, z], 0, ry, 1, null, 160); put('gear', 'sigl', [x + 1.9 * c, z - 1.9 * s], up ? 4.76 : 5.4, ry, 1, up ? G : R, 160);
        }
        return true;
      }
      if (d.k === 'lamp') { for (const [x0, y0, z0, x1, y1, z1] of d.b) { const ax = x1 - x0 > z1 - z0; put('civic', 'ceil', [(x0 + x1) / 2, (z0 + z1) / 2], y0, ax ? 0 : H, [Math.max(x1 - x0, z1 - z0) / 1.8, 1, 1]); } return true; }
      if (d.k === 'lanternA') { d.b.forEach(([x0, y0, z0, x1, y1, z1], i) => put('town', 'lant', [(x0 + x1) / 2, (z0 + z1) / 2], y1, 0, 1.1, LANT[i % 3])); return true; }
      return false;
    },
    lampPosts(d) { for (const [x, z] of d.list) put('street', 'lamp', [x, z], o.ground(x, z), 0, 1); },
    lamps(d) { for (const [x, z, y] of d.list) put('street', 'lamp', [x, z], y, 0, 0.77); },
    wellRoof(d) { put('town', 'wroof', [d.x, d.z], d.y, 0, 1, 0x4a6a86); },
    pier(d) { const y = d.y + 0.55 - 6; if (d.alongX) { for (let x = d.x0 + 2; x < d.x1; x += 6) for (const z of [d.z0 + 0.05, d.z1 - 0.05]) put('civic', 'pile', [x, z], y, 0, 1); } else for (let z = d.z0 + 2; z < d.z1; z += 6) for (const x of [d.x0 + 0.05, d.x1 - 0.05]) put('civic', 'pile', [x, z], y, 0, 1); },
    campfire(d) { put('town', 'fire', [d.x, d.z], d.y, 0, 1); },
    trees(d) { for (const [x, z, y, s, kind, rot] of d.list) tree(kind, x, y - 0.12, z, rot, s); },
    bushes(d) { for (const [x, z, y, s] of d.list) { const q = hash(x, z), r = hash(z, x); put('nature', q < 0.42 ? 'bushA' : q < 0.8 ? 'bushB' : 'fern', [x, z], y - 0.06 * s, r * 6.28, [s * 1.12, s * (q < 0.8 ? 0.98 : 1.3), s * 1.12], GREEN[(q * 997 | 0) % 6], 190); } },
    antenna(d) { put('street', 'ant', [d.x, d.z], d.y, 0, d.h / 4); },
    rocks(d) { for (const [x, z, y, s, rot] of d.list) rock(x, y, z, s, rot, 380); },
    pile(d) { for (const [x, z, y, s, rot] of d.list) rock(x, y, z, s, rot, 380); },
    lighthouse(d) { put('land', 'light', [d.x, d.z], d.y, 0, [1, d.h / 24, 1]); },
    silo(d) { const q = hash(d.x, d.z), r = d.r / 3; if (d.flat) put('land', 'siloB', [d.x, d.z], d.y, q < 0.5 ? 0 : PI, [r, d.h / 6, r], [0x3f8fc0, 0xd9a02c, 0x3f9a6a][(q * 97 | 0) % 3]); else put('land', 'siloA', [d.x, d.z], d.y, q * 6.283, [r, d.h / 9, r]); },
    windmill(d) { put('land', 'mill', [d.x, d.z], d.y, 0, [1, d.h / 9, 1]); o.spin(props.solo('land', 'sail', d.x, d.y + d.h - 0.6, d.z - 1.17), 0.45); },
    turbine(d) { put('land', 'turb', [d.x, d.z], d.y, 0, [1, d.h / 34, 1], 0x3f8fc0); o.spin(props.solo('land', 'rotor', d.x, d.y + d.h + 0.4, d.z - 2.62), 0.9); },
    radioTower(d) { put('land', 'mast', [d.x, d.z], d.y, 0, [1, d.h / 30, 1]); },
    chimneyTop(d) { put('land', 'chim', [d.x, d.z], d.y - 0.02, 0, 1); },
    poles(d) { // 전봇대 + 다음 전봇대까지 늘어진 전선
      let p = null; for (const [x, z, y, rot] of d.list) {
        put('land', 'pole', [x, z], y, rot, 1, null, 320);
        if (p && p[3] === rot && Math.hypot(p[0] - x, p[1] - z) < 36) for (const [a, h] of [[-1.01, 7.2], [-0.5, 7.2], [0.5, 7.2], [1.01, 7.2], [-0.61, 6.6], [0.61, 6.6]]) { const f = (q) => [q[0] + a * Math.cos(rot) - 0.125 * Math.sin(rot), q[2] + h, q[1] - a * Math.sin(rot) - 0.125 * Math.cos(rot)]; o.wire(f(p), f([x, z, y]), 0.9); }
        p = [x, z, y, rot];
      }
    },
    rail(d) { const L = d.x1 - d.x0, n = Math.round(L / 2.8), k = L / n; for (let i = 0; i < n; i++) put('land', 'rail', [d.x0 + (i + 0.5) * k, d.z], d.y || 0, 0, [k / 2.8, 1, 1]); },
    wreck(d) { put('land', 'wreck', [d.x, d.z], d.y, d.yaw || 0, 1); },
    boat(d) { put('land', 'boat', [d.x, d.z], d.y, d.yaw, 1, [0x3f7f9f, 0xc0503f, 0xe9e6dc][(hash(d.x, d.z) * 97 | 0) % 3]); },
    plane(d) { put('land', 'plane', [d.x, d.z], d.y, 0, 1, 0xd9482e); },
    playground(d) { put('land', 'swing', [d.x, d.z - 0.5], d.y, 0, 1); put('land', 'slide', [d.x - 5.6, d.z - 0.2], d.y, PI, 1); },
  };
  const GREEN = [0xffffff, 0xe9f3da, 0xf6ead0, 0xdfeedd, 0xfff6dd, 0xd6e6cf], tree = (kind, x, y, z, rot, s) => { const q = hash(x, z), r = hash(z, x); put('nature', ['fir', 'broad', 'palm'][kind] + (q < 0.55 ? 'A' : 'B'), [x, z], y, rot, kind === 2 ? s : [s * (0.94 + r * 0.14), s * (0.94 + q * 0.14), s * (0.94 + r * 0.14)], GREEN[(q * 997 | 0) % 6]); };
  const STONE = [0xd6d2c8, 0xcfc6b4, 0xc6cacd, 0xd8ccb4, 0xbfb9ac], rock = (x, y, z, s, rot, far) => { const q = hash(x, z), big = s > 1.75, k = big ? 0.88 : 1; put('stone', big ? 'boul' : 'rock' + 'ABC'[(q * 97 | 0) % 3], [x, z], y - 0.04 * s, rot, [s * k, s * k * (0.94 + hash(z, x) * 0.18), s * k], STONE[(q * 997 | 0) % 5], far); };
  const LANT = [0xffc04a, 0xff7a4a, 0x7ad1c0];
  const decor = (d) => { const f = DE[d.t]; return f ? f(d) !== false : false; };
  const place = (b) => { const f = DO[b.m]; if (!f) return false; props.from = b; const r = f(b); props.from = null; return r !== false; };
  return Object.assign(place, { put, cont, DO, DE, decor, face, LANT, tree });
}
