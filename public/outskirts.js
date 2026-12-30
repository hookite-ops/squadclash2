// SQUAD CLASH 2 — 담장 밖 풍경 (눈으로만 보이는 것): 마을과 모래 언덕 · 부두 배와 크레인 · 역 둘레 시가지 · 성 둘레 산과 숲 · 밤 고층 건물
import { hash } from './place.js';
const PI = Math.PI, H = PI / 2, CELL = 6, FLOOR = 6.8, BASE = 5; // 벽판 한 장 = 가로 6m x 두 층 6.8m, 1층 5m
const HILL = { hillA: [[19.6,6.5,-35.3],[-44.3,3.0,12.4],[14.7,11.5,0.7],[19.2,9.9,-20.5],[-15.9,3.2,-43.9],[5.0,4.5,-45.7],[32.2,7.8,-24.0],[-23.7,6.7,-35.5],[-40.0,2.0,21.3],[-38.1,3.8,-34.6],[-21.5,1.0,-50.1],[20.5,5.1,11.6],[-21.3,8.1,-27.9],[39.4,3.8,-15.7],[-19.6,7.3,-34.4],[20.5,2.5,-56.8],[13.5,8.7,-25.8],[-14.3,6.5,-35.7],[-16.1,11.2,-24.6],[-1.7,5.4,-40.2],[-8.7,19.2,-6.1],[11.8,3.8,-52.9],[27.0,2.5,21.1],[33.8,2.5,9.1],[7.3,3.8,-50.3],[13.3,5.1,-49.0],[-35.9,3.8,-41.4],[30.9,1.1,25.6],[-3.0,4.2,-45.1],[48.2,1.2,-10.8],[-22.3,1.7,33.0],[32.6,2.0,17.4],[27.2,4.1,9.6],[-24.8,7.9,-20.9],[-8.5,1.6,-50.9],[14.1,12.0,-6.5],[44.1,2.1,-11.4],[-1.3,8.7,-26.6],[22.3,8.7,-2.8],[37.9,2.8,-7.3],[10.6,11.6,-13.3],[-20.2,1.0,39.0]], hillB: [[-6.3,15.8,-4.4],[-8.5,11.9,-20.0],[29.5,4.1,19.6],[10.0,3.1,-37.7],[5.7,3.0,-40.4],[8.7,17.2,0.3],[32.8,2.1,21.7],[-2.8,2.1,-44.1],[2.2,2.6,-42.5],[24.6,1.7,30.1],[-2.2,16.5,7.3],[-36.7,3.4,26.0],[26.0,11.6,5.7],[-7.5,14.7,-8.3],[-22.1,1.1,-43.1],[-46.8,3.5,0.9],[24.4,14.7,-3.6],[36.1,0.9,23.1],[13.9,15.7,4.4],[-32.2,0.9,37.7],[-7.7,11.5,-24.0],[-44.5,1.0,32.4],[12.8,17.9,-6.3],[-26.6,10.4,17.6],[0.1,18.2,-6.7],[-14.9,9.4,-26.4],[-36.1,5.4,13.3],[32.6,3.3,18.0],[-49.2,1.4,7.9],[-6.9,2.8,-42.9],[-39.8,2.6,27.4],[-39.6,7.4,-0.5],[37.9,2.4,14.5],[3.4,15.0,-16.5],[26.0,0.7,-43.3],[42.5,1.6,2.6],[-45.9,1.4,14.5],[8.5,5.4,-33.6],[-2.2,15.6,-13.1],[11.6,15.8,10.8],[-2.8,5.8,-37.3],[2.6,11.7,-23.7]] }; // 언덕 모델 위 나무 자리 [x, 높이, z] (tools/blender/props/terra.py 가 고름)
const NEON = [0xff4fa0, 0x3fd8ff, 0xffb03a, 0x6dff9e, 0xb98cff, 0xff6a4a, 0x59a7ff];
const WALL = { cw: [0xd5dee6, 0x93a3b2, 0xcbb994, 0x5d6d7d], of: [0xe9edf0, 0xbac4cc, 0x77858f, 0xd9cfbe], re: [0xd2d8db, 0xc3ae96, 0x98a3ad, 0xe4dccd], pu: [0xb58a70, 0x9aa5ae, 0xcbbb9c, 0x8c6a5a] };
export function outskirts(theme, { props, place, mg, MATS, cap, rnd, hx, hz, wallH, wire }) {
  const put = (set, name, x, y, z, ry, s = 1, tint = null, far = 0) => props.put(set, name, x, y, z, ry, s, tint, far), pick = (a, q) => a[Math.min(a.length - 1, (q * a.length) | 0)];
  const around = (n, d0, d1, fn) => { // 담장 밖을 빙 둘러 n 개
    for (let i = 0; i < n; i++) { const t = (i + rnd() * 0.6) / n, d = d0 + rnd() * (d1 - d0), p = t * (hx + hz) * 4;
      if (p < hx * 2) fn(-hx + p, hz + d, i); else if (p < hx * 2 + hz * 2) fn(hx + d, hz - (p - hx * 2), i); else if (p < hx * 4 + hz * 2) fn(hx - (p - hx * 2 - hz * 2), -hz - d, i); else fn(-hx - d, -hz + (p - hx * 4 - hz * 2), i); }
  };
  // 네 변을 따라 건물을 한 줄 세움. size(i) → [가로 칸, 세로 칸], fn(x, z, nx, nz, i). off = 담장에서 건물 앞면까지, gap = 건물 사이
  const row = (off, gap, size, fn) => {
    let i = 0; for (let s = 0; s < 4; s++) { const lx = s % 2 === 0, L = (lx ? hx : hz) + off * 0.6, sg = s < 2 ? -1 : 1; let a = -L + rnd() * gap;
      while (a < L) { const [u, v] = size(i), w = u * CELL, d = v * CELL, o = off + rnd() * gap * 0.6, c = a + w / 2, r = (lx ? hz : hx) + o + d / 2; if (lx) fn(c, sg * r, u, v, i); else fn(sg * r, c, v, u, i); a += w + gap * (0.5 + rnd()); i++; } }
  };
  // 벽판을 쌓은 건물: 가운데 (x, z), nx x nz 칸, 두 층짜리 nf 단. 경기장에서 안 보이는 면은 만들지 않음
  const tower = (x, z, nx, nz, nf, k, tint, o = {}) => {
    const h = BASE + nf * FLOOR, x0 = x - nx * 3, x1 = x + nx * 3, z0 = z - nz * 3, z1 = z + nz * 3, q0 = hash(x, z), side = Math.abs(x) - hx > Math.abs(z) - hz ? (x > 0 ? 2 : 3) : z > 0 ? 0 : 1;
    const F = [[z0 > -hz, nx, (a, e = 0) => [x0 + a, z0 - e], 0], [z1 < hz, nx, (a, e = 0) => [x1 - a, z1 + e], PI], [x0 > -hx, nz, (a, e = 0) => [x0 - e, z1 - a], H], [x1 < hx, nz, (a, e = 0) => [x1 + e, z0 + a], -H]];
    mg.box('dark', x0 + 0.03, 0, z0 + 0.03, x1 - 0.03, h, z1 - 0.03);
    F.forEach(([see, n, at, ry], f) => {
      for (let i = 0; i < n; i++) {
        const p = at((i + 0.5) * CELL); put('sky', o.crown ? 'crn' : 'cap', p[0], h, p[1], ry, 1, o.crown || tint); if (!see) continue;
        put('sky', 'pod', p[0], 0, p[1], ry, 1, tint);
        for (let j = 0; j < nf; j++) { const q = hash(p[0] + j * 3.7, p[1], j * 11 + f); put('sky', k + (k === 'cw' ? (q < 0.36 ? 'A' : q < 0.54 ? 'B' : 'C') : k === 'pu' ? (q < 0.4 ? 'A' : q < 0.6 ? 'B' : 'C') : q < 0.5 ? 'A' : 'B'), p[0], BASE + j * FLOOR, p[1], ry, 1, tint); }
      }
    });
    for (const [cx, cz, ry, see] of [[x1, z0, 0, F[0][0] || F[3][0]], [x0, z0, H, F[0][0] || F[2][0]], [x0, z1, PI, F[1][0] || F[2][0]], [x1, z1, -H, F[1][0] || F[3][0]]]) if (see) put('sky', 'cor', cx, 0, cz, ry, [1, h / FLOOR, 1], tint);
    // 옥상
    const ry = F[side][3], n = F[side][1], R = (u, v) => { const p = F[side][2](n * 3 + u); return side === 0 ? [p[0], p[1] + v] : side === 1 ? [p[0], p[1] - v] : side === 2 ? [p[0] + v, p[1]] : [p[0] - v, p[1]]; }, D = (side < 2 ? nz : nx) * CELL, r1 = n * 3 - 3.6; // u 앞면을 따라, v 안쪽으로
    if (n * CELL >= 12 && D >= 12) { let p = R(-r1 * 0.5, D * 0.55); put('sky', 'rhs', p[0], h, p[1], ry, 1, tint); p = R(r1 * 0.55, D * 0.42); put('sky', 'rac', p[0], h, p[1], ry + (q0 < 0.5 ? 0 : PI)); if (q0 < 0.45) { p = R(r1 * 0.5, D * 0.78); put('sky', 'rtk', p[0], h, p[1], ry, 1, 0xc9d1d7); } }
    if (o.mast) { const p = R(-r1 * 0.2, D * 0.3); put('sky', 'rms', p[0], h, p[1], q0 * 6.28, 1.15, 0xd9dee2); }
    if (o.board !== undefined && n >= 2) { const p = R(0, 0.9); put('sky', 'bb' + o.board, p[0], h, p[1], ry, 1, NEON[(q0 * 997 | 0) % 7]); }
    if (o.blade !== undefined && h > 20) { const p = F[side][2](q0 < 0.5 ? CELL : n * CELL - CELL, k === 're' ? 1.52 : 0.46), y = Math.min(h - 13.5, Math.max(wallH + 2.5, h * 0.42)); put('sky', 'bl' + o.blade, p[0], y, p[1], ry, 1, NEON[(q0 * 577 | 0) % 7]); }
  };

  if (theme === 'dock') { // 컨테이너 더미, 안벽 크레인, 화물선, 예인선
    const K = ['cB', 'cR', 'cY', 'cG', 'cO', 'cW'], cont = (m, x0, y, z0, x1, z1) => place.cont({ min: [x0, y, z0], max: [x1, y + 2.6, z1], m });
    around(16, 6, 10, (x, z, i) => { const m = K[i % 6], n = 2 + (i % 3), al = Math.abs(x) > hx; if (z < -hz) return; for (let j = 0; j < n; j++) { const f = j % 2 ? 0.6 : 0; if (al) cont(j === n - 1 ? K[(i * 5 + 2) % 6] : m, x - 1.25, j * 2.6, z - 6 + f, x + 1.25, z + 6 + f); else cont(m, x - 6 + f, j * 2.6, z - 1.25, x + 6 + f, z + 1.25); } });
    for (const [x, z, r] of [[hx + 36, -6, 0], [-20, -hz - 30, 1], [36, -hz - 30, 1], [-hx - 34, 22, 0]]) put('port', 'sts', x, 0, z, r ? -H : 0);
    mg.box('con', -450, -3.5, -hz - 7, 450, -0.03, -hz - 6.6, MATS.con); mg.box('con', -86, -3.5, -hz - 39, 86, 0.05, -hz - 23.4, MATS.con); // 안벽과 크레인이 선 부두
    for (let x = -80; x <= 80; x += 16) { put('yard', 'bollard', x, 0.05, -hz - 24.2, 0, 0.9); put('civic', 'pile', x + 8, -5.2, -hz - 23.2, 0, 1); put('civic', 'pile', x + 8, -5.2, -hz - 7.15, 0, 1); }
    for (const [x, m, n] of [[-62, 'cB', 3], [-48, 'cR', 2], [4, 'cY', 3], [66, 'cG', 2]]) for (let j = 0; j < n; j++) cont(j ? K[(j * 2 + 1) % 6] : m, x - 6, 0.05 + j * 2.6, -hz - 37.6, x + 6, -hz - 35.1);
    const sz = -hz - 15; put('port', 'ship', -10, 0, sz, 0);
    for (let i = 0; i < 7; i++) for (let j = 0; j < 5; j++) { const x = -52.9 + i * 12.8, z = sz + (j - 2) * 2.52, n = 1 + ((hash(i * 7, j * 5) * 2.7 + (i === 0 || i === 6 ? 0 : 0.8)) | 0); for (let y = 0; y < n; y++) if (y === n - 1 || j === 0 || j === 4 || i === 0 || i === 6) cont(K[(hash(i * 3 + y, j * 9, y * 5) * 6) | 0], x - 6.05, 9.5 + y * 2.6, z - 1.22, x + 6.05, z + 1.22); }
    put('port', 'tug', 34.75, 1.6, -33.5, 0);
  } else if (theme === 'town') { // 담장 밖 마을, 탑, 모래 언덕, 탁상 바위산, 야자수
    const SH = [0x2f6f7f, 0x7a4a2c, 0x3f6f4a, 0x8a3b2f];
    const house = (x, z, w, d, h, i) => {
      const x0 = x - w / 2, x1 = x + w / 2, z0 = z - d / 2, z1 = z + d / 2, sh = SH[i & 3]; mg.box(i % 2 ? 'sand2' : 'sand', x0, 0, z0, x1, h, z1, MATS.sand);
      for (const [a0, b0, a1, b1] of [[x0 - 0.1, z0 - 0.1, x1 + 0.1, z0 + 0.35], [x0 - 0.1, z1 - 0.35, x1 + 0.1, z1 + 0.1], [x0 - 0.1, z0 + 0.35, x0 + 0.35, z1 - 0.35], [x1 - 0.35, z0 + 0.35, x1 + 0.1, z1 - 0.35]]) { mg.box(i % 2 ? 'sand2' : 'sand', a0, h - 0.02, b0, a1, h + 0.55, b1, MATS.sand); mg.box(cap, a0 - 0.05, h + 0.55, b0 - 0.05, a1 + 0.05, h + 0.68, b1 + 0.05); }
      for (const [see, L, at, ry] of [[z0 > -hz, w, (a) => [x0 + a, z0], 0], [z1 < hz, w, (a) => [x1 - a, z1], PI], [x0 > -hx, d, (a) => [x0, z1 - a], H], [x1 < hx, d, (a) => [x1, z0 + a], -H]]) {
        if (!see) continue; const n = Math.max(2, Math.floor(L / 3)); for (const y of [h - 2.7, h - 5.7]) { if (y < 1) continue; for (let k = 0; k < n; k++) { const p = at(((k + 0.5) / n) * L); put('facade', 'wt', p[0], y, p[1], ry, 1, sh); } }
        for (let a = 0.7; a < L - 0.4; a += 1.3) { const p = at(a); put('town', 'beam', p[0], h - 0.55, p[1], ry); }
      }
    };
    around(16, 8.5, 11, (x, z, i) => { const w = 8 + rnd() * 5, d = 8 + rnd() * 4, h = 6.5 + rnd() * 4.5; house(x, z, w, d, h, i); if (i % 3 === 0) put('town', 'dome', x, h, z, 0, Math.min(w, d) * 0.1, i % 2 ? 0xf0e2c4 : 0xf4f5f3); else if (i % 3 === 1) put('street', 'ant', x + w * 0.24, h, z - d * 0.2, 0, 0.8); });
    for (const [x, z, h, i] of [[hx + 15, hz + 4, 20, 0], [-hx - 15, -hz - 4, 17, 1]]) { house(x, z, 4, 4, h, i); put('town', 'dome', x, h + 0.5, z, 0, 0.62, 0xf4f5f3); }
    for (const [x, z, r] of [[-190, 40, 56], [180, -70, 62], [30, 190, 60], [-40, -190, 66], [210, 90, 54], [-210, -60, 58], [120, 170, 48], [-130, 160, 50]]) { const q = hash(x, z); put('terra', q < 0.5 ? 'duneA' : 'duneB', x, -0.5, z, 0.5 + q * 0.7, [(r / 60) * 1.15, r / 62, r / 60]); }
    for (const [x, z, k, s, a] of [[-290, -190, 'mesaA', 1.15, 0.4], [90, -330, 'mesaB', 1.25, 2.1], [320, -60, 'mesaA', 1.2, 3.6], [-340, 130, 'mesaB', 1.1, 5.2], [230, 280, 'mesaA', 1, 1.2]]) put('terra', k, x, -0.5, z, a, s);
    around(14, 4, 6, (x, z) => place.tree(2, x, 0, z, rnd() * 6.283, 1.16 + rnd() * 0.36));
  } else if (theme === 'station') { // 둘레 시가지, 전차선
    const K = ['pu', 're', 'of', 'pu', 're'];
    row(13, 15, () => [2 + ((rnd() * 2.4) | 0), 2 + ((rnd() * 1.8) | 0)], (x, z, u, v, i) => { const k = K[i % 5]; tower(x, z, u, v, 1 + ((rnd() * 1.7) | 0), k, pick(WALL[k], hash(x, z))); });
    row(46, 26, () => [2 + ((rnd() * 2.6) | 0), 2 + ((rnd() * 2) | 0)], (x, z, u, v, i) => { const k = ['re', 'cw', 'pu', 'of'][i % 4], n = 2 + ((rnd() * 3.4) | 0); tower(x, z, u, v, n, k, pick(WALL[k], hash(x, z)), { mast: i % 6 === 2, blade: i % 5 === 1 ? i % 3 : undefined }); });
    for (const [z, w, r] of [[20.4, 18, 0], [-2.4, 0, PI], [-20.4, -18, PI]]) { let p = null; for (let x = -hx; x <= hx; x += 24) { put('port', 'cat', x, 0, z, r, 1, null, 260); if (p !== null) { wire([p, 5.62, w], [x, 5.62, w], 0.02); wire([p, 6.24, w], [x, 6.24, w], 0.42); for (let k = 1; k < 5; k++) { const t = k / 5; wire([p + 24 * t, 5.62, w], [p + 24 * t + 0.01, 6.24 - 0.42 * 4 * t * (1 - t), w], 0); } } p = x; } }
  } else if (theme === 'castle') { // 성벽 위 성가퀴와 돌띠, 숲과 언덕, 눈 덮인 산
    const h = wallH;
    for (let x = -hx - 1; x < hx + 1 - 0.6; x += 2.2) for (const [z0, z1] of [[-hz - 1, -hz], [hz, hz + 1]]) mg.box('stone', x, h, z0, x + 1.2, h + 0.85, z1, MATS.stone);
    for (let z = -hz; z < hz - 0.6; z += 2.2) for (const [x0, x1] of [[-hx - 1, -hx], [hx, hx + 1]]) mg.box('stone', x0, h, z, x1, h + 0.85, z + 1.2, MATS.stone);
    for (const [a, b, c, d] of [[-hx - 1.12, -hz - 1.12, hx + 1.12, -hz + 0.12], [-hx - 1.12, hz - 0.12, hx + 1.12, hz + 1.12], [-hx - 1.12, -hz, -hx + 0.12, hz], [hx - 0.12, -hz, hx + 1.12, hz]]) mg.box('stoneCol', a, h - 0.42, b, c, h - 0.18, d);
    for (const [x, z, r] of [[-200, 30, 70], [190, -60, 76], [20, 200, 70], [-30, -200, 80], [210, 110, 60], [-210, -90, 66]]) {
      const q = hash(x, z), k = q < 0.5 ? 'hillA' : 'hillB', s = r / 70, a = q * 40; put('terra', k, x, -0.3, z, a, s);
      for (const [px, py, pz] of HILL[k]) { const cx = Math.cos(a), sx = Math.sin(a), wx = x + (px * cx + pz * sx) * s, wz = z + (-px * sx + pz * cx) * s; if (wx * wx + wz * wz < (r + Math.hypot(x, z)) ** 2) place.tree(hash(wx, wz) < 0.8 ? 0 : 1, wx, py * s - 0.6, wz, hash(wz, wx) * 6.283, 1 + hash(wx, wz) * 0.7); }
    }
    for (const [x, z, k, s, a] of [[-310, -170, 'mtnA', 1.05, 0.3], [-110, -350, 'mtnB', 1.2, 2.2], [150, -330, 'mtnA', 1.1, 4.1], [345, -120, 'mtnB', 1.15, 0.9], [330, 200, 'mtnA', 1, 5.3], [90, 350, 'mtnB', 1.15, 3.4], [-180, 330, 'mtnA', 1.1, 1.7], [-355, 110, 'mtnB', 1.2, 4.8]]) put('terra', k, x, -0.5, z, a, [s, s * 1.12, s]);
    around(70, 4, 26, (x, z, i) => place.tree(i % 4 === 3 ? 1 : 0, x, -0.1, z, rnd() * 6.283, 0.9 + rnd() * 0.8));
  } else if (theme === 'city') { // 불 켜진 고층 건물 두 겹
    const K = ['of', 'cw', 're', 'pu', 'cw'], J = ['cw', 'of', 'cw', 're'];
    row(7, 9, () => [2 + ((rnd() * 2.3) | 0), 2 + ((rnd() * 1.6) | 0)], (x, z, u, v, i) => { const k = K[i % 5]; tower(x, z, u, v, 2 + ((rnd() * 3.6) | 0), k, pick(WALL[k], hash(x, z)), { blade: i % 3 === 0 ? (i / 3 | 0) % 3 : undefined, board: i % 7 === 3 ? (i / 7 | 0) % 4 : undefined }); });
    row(38, 18, () => [3 + ((rnd() * 1.6) | 0), 3], (x, z, u, v, i) => { const k = J[i % 4]; tower(x, z, u, v, 6 + ((rnd() * 5) | 0), k, pick(WALL[k], hash(x, z)), { crown: i % 3 === 1 ? NEON[(i * 5 + 1) % 7] : 0, mast: i % 4 === 2, board: i % 5 === 0 ? (i / 5 | 0) % 4 : undefined }); });
  }
}
