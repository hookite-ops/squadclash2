// 맵 그리기 — 질감은 전부 코드로 그려서 만들고, 고정된 물체는 재질별로 하나로 합쳐 가볍게 그린다
import * as THREE from './engine/three.module.js';
import { ARENA, BOXES, SITES, MAPS, MAP, groundAt, waterAt, boxesNear } from './shared.js';

import { PropLayer } from './props.js';
import { placer } from './place.js';
import { outskirts } from './outskirts.js';
import { TEX as TEXGEN, setTexQuality, normalMap, decalAtlas, DECALS } from './textures.js';

// 하늘이 비치는 재질(유리·차체): 비스듬히 볼수록 더 많이 비치게 (정면에서는 조금만)
THREE.ShaderChunk.envmap_fragment = THREE.ShaderChunk.envmap_fragment.replace(/specularStrength \* reflectivity/g, 'specularStrength * reflectivity * ( 0.28 + 0.72 * pow( 1.0 - abs( dot( cameraToFrag, worldNormal ) ), 2.0 ) )');

const rnd = (() => { let s = 12345; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); })();

function canvasTex(size, draw, repeat = true) {
  const cv = document.createElement('canvas');
  cv.width = cv.height = size;
  draw(cv.getContext('2d'), size);
  const t = new THREE.CanvasTexture(cv);
  if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}
// 질감은 한 번 만들어 맵이 바뀌어도 계속 쓴다 (만드는 데 시간이 걸림). q = 화질
const TEXC = { map: {}, nrm: {}, q: '', aniso: 4 };
export function setWorldQuality(q, renderer) {
  if (TEXC.q && TEXC.q !== q) { for (const k in TEXC.map) TEXC.map[k].dispose(); for (const k in TEXC.nrm) if (TEXC.nrm[k]) TEXC.nrm[k].dispose(); TEXC.map = {}; TEXC.nrm = {}; }
  TEXC.q = q; setTexQuality(q);
  TEXC.aniso = Math.min(q === 'high' ? 8 : q === 'mid' ? 4 : 2, renderer ? renderer.capabilities.getMaxAnisotropy() : 4);
}
function wrapTex(cv, srgb) { const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = TEXC.aniso; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; }
function texOf(k) { // 색 질감 (없는 이름이면 콘크리트)
  if (!TEXC.map[k]) { const r = (TEXGEN[k] || TEXGEN.concrete)(); TEXC.map[k] = wrapTex(r.c, k !== 'noise' && k !== 'detail' && k !== 'grassDetail'); TEXC.nrm[k] = r.h && TEXC.q === 'high' ? wrapTex(normalMap(r.h, r.k), false) : null; }
  return TEXC.map[k];
}
const nrmOf = (k) => (texOf(k), TEXC.nrm[k]);
function decalTex() { // 벽·바닥에 덧붙이는 무늬 모음 (한 장)
  if (!TEXC.map._decal) { const t = new THREE.CanvasTexture(decalAtlas()); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = TEXC.aniso; TEXC.map._decal = t; }
  return TEXC.map._decal;
}
// 재질마다 붙일 수 있는 무늬 (DECALS 번호). 같은 번호를 여러 번 적으면 그만큼 자주 나옴
const DECAL_ON = {
  sand: [0, 0, 1, 1, 2, 4, 7], sand2: [0, 1, 1, 2, 4, 7], sandWall: [0, 1, 2, 4, 4],
  con: [2, 4, 4, 5, 7, 9, 10, 11], wall: [2, 4, 4, 5, 7, 10], brick: [4, 4, 7, 11, 2, 8], plaster: [2, 4, 4, 6, 1], stone: [6, 6, 4, 2],
  metal: [5, 5, 4, 9, 10], metalStep: [5, 4], plank: [4, 7], plankDark: [4], barnRed: [4, 4, 7],
  cR: [3], cB: [3], cG: [3], cY: [3], cW: [3], cO: [3], truckBox: [3],
};

// 재질: 색, 질감, 질감 한 장이 덮는 크기(m). fit = 면 크기에 맞춰 정수 번 반복, tv 0 = 높이에 한 장
const MATS = {
  con: { tex: 'concrete', color: 0xffffff, tu: 3, tv: 3 },
  wall: { tex: 'concrete', color: 0xd9d6cc, tu: 3, tv: 3 },
  brick: { tex: 'brick', color: 0xffffff, tu: 2, tv: 2 },
  metal: { tex: 'metal', color: 0xffffff, tu: 2.5, tv: 2.5 },
  roof: { tex: 'roof', color: 0xffffff, tu: 2, tv: 2 },
  crate: { tex: 'crate', color: 0xffffff, tu: 1.1, tv: 1.1, fit: true },
  barrier: { tex: 'barrier', color: 0xffffff, tu: 2, tv: 0, fit: true },
  shelf: { tex: 'shelf', color: 0xffffff, tu: 4.5, tv: 0, fit: true }, shelfLow: { tex: 'shelf', color: 0xffffff, tu: 2.5, tv: 0, fit: true },
  cR: { tex: 'container', color: 0xb8463c, tu: 2.4, tv: 0 }, cB: { tex: 'container', color: 0x2f6aa8, tu: 2.4, tv: 0 },
  cG: { tex: 'container', color: 0x3f8a5a, tu: 2.4, tv: 0 }, cY: { tex: 'container', color: 0xd3a02c, tu: 2.4, tv: 0 },
  cW: { tex: 'container', color: 0xc9cdd0, tu: 2.4, tv: 0 }, cO: { tex: 'container', color: 0xcc6a2a, tu: 2.4, tv: 0 },
  truckBox: { tex: 'container', color: 0xe9edf0, tu: 2.4, tv: 0 },
  sand: { tex: 'plaster', color: 0xffffff, tu: 4, tv: 4 }, sand2: { tex: 'plaster', color: 0xf0d2ae, tu: 4, tv: 4 }, sandWall: { tex: 'plaster', color: 0xf7ecdc, tu: 4, tv: 4 }, sandRoof: { tex: 'plaster', color: 0xd9c6a6, tu: 4, tv: 4 },
  stone: { tex: 'stone', color: 0xffffff, tu: 2.2, tv: 2.2 }, well: { tex: 'stone', color: 0xe8e0d0, tu: 2.2, tv: 2.2 },
  wood: { tex: 'planks', color: 0xffffff, tu: 2, tv: 2 }, cloth: { tex: 'cloth', color: 0xffffff, tu: 1.4, tv: 1.4 }, tentCloth: { tex: 'cloth', color: 0xe9dcc0, tu: 1.6, tv: 0 },
  floorWood: { tex: 'planks', color: 0xd9c4a4, tu: 2.4, tv: 2.4 }, floorCon: { tex: 'concrete', color: 0x9a9890, tu: 3, tv: 3 }, floorTile: { tex: 'tiles', color: 0xf2e6d0, tu: 3, tv: 3 },
  plaster: { tex: 'stucco', color: 0xffffff, tu: 3.5, tv: 3.5 }, plank: { tex: 'boards', color: 0xb99a6e, tu: 2.4, tv: 2.4 }, plankDark: { tex: 'boards', color: 0x6d5137, tu: 2.4, tv: 2.4 },
  barnRed: { tex: 'boards', color: 0xa8432f, tu: 2.4, tv: 2.4 }, hay: { tex: 'hay', color: 0xffffff, tu: 1.4, tv: 1.4, fit: true },
  fence: { tex: 'boards', color: 0x9a7b55, tu: 1.2, tv: 1.2 }, log: { tex: 'planks', color: 0x9a8263, tu: 2, tv: 2 },
  bed: { tex: 'cloth', color: 0x6f8fb8, tu: 1.2, tv: 1.2 }, pillow: { tex: 'stucco', color: 0xffffff, tu: 1, tv: 1 }, cabinet: { tex: 'boards', color: 0x7a5a3c, tu: 1.2, tv: 1.2 }, tableTop: { tex: 'boards', color: 0xa07a4e, tu: 1.4, tv: 1.4 },
  pump: { tex: 'metal', color: 0xd04a3a, tu: 1, tv: 1.5 },
  trainA: { tex: 'metal', color: 0x3a6ea8, tu: 3, tv: 3 }, trainB: { tex: 'metal', color: 0xc8ccd2, tu: 3, tv: 3 }, cityGlass: { tex: 'metal', color: 0x51627a, tu: 3, tv: 3 },
  machine: { tex: 'metal', color: 0x6e8f74, tu: 2, tv: 2 }, vent: { tex: 'metal', color: 0xb9c0c6, tu: 1.5, tv: 1.5 }, metalStep: { tex: 'roof', color: 0xaab2b9, tu: 1, tv: 1 },
};


const WIND = { value: 0 }; // 나뭇잎·풀을 흔드는 바람의 시간
class Merger {
  constructor(bevel = true) { this.by = new Map(); this.bevel = bevel; this.noAo = new Set(['glassPane']); this.noBevel = new Set(['glassPane', 'wire']); }
  add(key, geo, m) {
    const g = geo.index ? geo.toNonIndexed() : geo;
    if (m) g.applyMatrix4(m);
    if (!this.by.has(key)) this.by.set(key, []);
    this.by.get(key).push(g);
  }
  // 상자. 옆면은 바닥 가까이를 어둡게 칠해(꼭짓점 색) 땅에 놓인 느낌을 낸다. ao = false 면 색을 넣지 않음 (빛나는 재질)
  // 모서리 12개를 비스듬히 깎아(모따기) 빛이 모서리에 걸리게 한다 — 전작의 각진 상자보다 손으로 만든 물건처럼 보임. 얇은 상자는 깎지 않음
  box(key, x0, y0, z0, x1, y1, z1, uv, ao = true) {
    const w = x1 - x0, h = y1 - y0, d = z1 - z0;
    if (this.noAo.has(key)) ao = false;
    const mn = Math.min(w, h, d), c = this.bevel && mn >= 0.1 && !this.noBevel.has(key) ? Math.min(0.045, mn * 0.14) : 0;
    const band = ao && h > 0.45 ? Math.min(0.85, h * 0.45) : 0;
    // 상자마다 밝기를 조금씩 다르게 (같은 재질이 한 덩어리로 보이지 않게)
    const hsh = Math.sin(x0 * 12.9898 + y0 * 37.719 + z0 * 78.233) * 43758.5453, tone = 0.95 + (hsh - Math.floor(hsh)) * 0.1;
    const rep = (du, dv, side) => { let ru = 1, rv = 1; if (uv) { ru = du / uv.tu; rv = uv.tv === 0 ? (side ? 1 : dv / uv.tu) : dv / uv.tv; if (uv.fit) { ru = Math.max(1, Math.round(ru)); rv = Math.max(1, Math.round(rv)); } } return [ru, rv]; };
    const RX = rep(d, h, true), RZ = rep(w, h, true), RY = rep(w, d, false), lo = 0.56;
    // 면마다 질감 자리: 0 +x, 1 -x, 2 +z, 3 -z, 4 위, 5 아래 (전작과 같은 방향·반복)
    const UV = (f, x, y, z) => f === 0 ? [(z1 - z) / d * RX[0], (y - y0) / h * RX[1]] : f === 1 ? [(z - z0) / d * RX[0], (y - y0) / h * RX[1]] : f === 2 ? [(x - x0) / w * RZ[0], (y - y0) / h * RZ[1]] : f === 3 ? [(x1 - x) / w * RZ[0], (y - y0) / h * RZ[1]] : f === 4 ? [(x - x0) / w * RY[0], (z1 - z) / d * RY[1]] : [(x - x0) / w * RY[0], (z - z0) / d * RY[1]];
    const shade = (f, y) => f === 5 ? 0.62 : f === 4 ? 1 : band && y < y0 + band ? lo + (1 - lo) * Math.max(0, (y - y0) / band) : 1;
    const P = [], N = [], U = [], C = [];
    const tri = (a, b, cc, n, f) => { // 감는 방향을 법선에 맞춤 (바깥에서 보면 반시계)
      const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = cc[0] - a[0], vy = cc[1] - a[1], vz = cc[2] - a[2];
      if ((uy * vz - uz * vy) * n[0] + (uz * vx - ux * vz) * n[1] + (ux * vy - uy * vx) * n[2] < 0) { const t = b; b = cc; cc = t; }
      for (const v of [a, b, cc]) { P.push(v[0], v[1], v[2]); N.push(n[0], n[1], n[2]); const t = UV(f, v[0], v[1], v[2]); U.push(t[0], t[1]); if (ao) { const k = shade(f, v[1]) * tone; C.push(k, k, k); } } };
    const quad = (a, b, cc, dd, n, f) => { tri(a, b, cc, n, f); tri(a, cc, dd, n, f); };
    const X0 = x0 + c, X1 = x1 - c, Y0 = y0 + c, Y1 = y1 - c, Z0 = z0 + c, Z1 = z1 - c, ym = band && y0 + band > Y0 + 0.02 && y0 + band < Y1 - 0.02 ? y0 + band : 0;
    const ys = ym ? [Y0, ym, Y1] : [Y0, Y1];
    // 옆면 네 개 (바닥 띠에서 나눔)
    for (let k = 0; k < ys.length - 1; k++) {
      const a = ys[k], b = ys[k + 1];
      quad([x1, a, Z1], [x1, a, Z0], [x1, b, Z0], [x1, b, Z1], [1, 0, 0], 0);
      quad([x0, a, Z0], [x0, a, Z1], [x0, b, Z1], [x0, b, Z0], [-1, 0, 0], 1);
      quad([X0, a, z1], [X1, a, z1], [X1, b, z1], [X0, b, z1], [0, 0, 1], 2);
      quad([X1, a, z0], [X0, a, z0], [X0, b, z0], [X1, b, z0], [0, 0, -1], 3);
    }
    quad([X0, y1, Z1], [X1, y1, Z1], [X1, y1, Z0], [X0, y1, Z0], [0, 1, 0], 4);
    quad([X0, y0, Z0], [X1, y0, Z0], [X1, y0, Z1], [X0, y0, Z1], [0, -1, 0], 5);
    if (c) {
      const s2 = Math.SQRT1_2, s3 = 1 / Math.sqrt(3);
      // 세로 모서리 넷 (바닥 띠에서 나눔): 옆면 질감을 이어서 씀
      for (let k = 0; k < ys.length - 1; k++) {
        const a = ys[k], b = ys[k + 1];
        quad([x1, a, Z1], [X1, a, z1], [X1, b, z1], [x1, b, Z1], [s2, 0, s2], 2);
        quad([X1, a, z0], [x1, a, Z0], [x1, b, Z0], [X1, b, z0], [s2, 0, -s2], 0);
        quad([x0, a, Z0], [X0, a, z0], [X0, b, z0], [x0, b, Z0], [-s2, 0, -s2], 3);
        quad([X0, a, z1], [x0, a, Z1], [x0, b, Z1], [X0, b, z1], [-s2, 0, s2], 1);
      }
      // 위 모서리 넷 + 아래 모서리 넷
      quad([X0, Y1, z1], [X1, Y1, z1], [X1, y1, Z1], [X0, y1, Z1], [0, s2, s2], 2);
      quad([X1, Y1, z0], [X0, Y1, z0], [X0, y1, Z0], [X1, y1, Z0], [0, s2, -s2], 3);
      quad([x1, Y1, Z1], [x1, Y1, Z0], [X1, y1, Z0], [X1, y1, Z1], [s2, s2, 0], 0);
      quad([x0, Y1, Z0], [x0, Y1, Z1], [X0, y1, Z1], [X0, y1, Z0], [-s2, s2, 0], 1);
      quad([X0, y0, Z1], [X1, y0, Z1], [X1, Y0, z1], [X0, Y0, z1], [0, -s2, s2], 2);
      quad([X1, y0, Z0], [X0, y0, Z0], [X0, Y0, z0], [X1, Y0, z0], [0, -s2, -s2], 3);
      quad([X1, y0, Z1], [X1, y0, Z0], [x1, Y0, Z0], [x1, Y0, Z1], [s2, -s2, 0], 0);
      quad([X0, y0, Z0], [X0, y0, Z1], [x0, Y0, Z1], [x0, Y0, Z0], [-s2, -s2, 0], 1);
      // 꼭짓점 여덟 (삼각형)
      for (const sx of [-1, 1]) for (const sy of [-1, 1]) for (const sz of [-1, 1]) {
        const ex = sx > 0 ? x1 : x0, ix = sx > 0 ? X1 : X0, ey = sy > 0 ? y1 : y0, iy = sy > 0 ? Y1 : Y0, ez = sz > 0 ? z1 : z0, iz = sz > 0 ? Z1 : Z0;
        const A = [ex, iy, iz], B = [ix, ey, iz], Cc = [ix, iy, ez], n = [sx * s3, sy * s3, sz * s3];
        tri(A, B, Cc, n, sy > 0 ? 4 : 5);
      }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
    if (ao) geo.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
    if (!this.by.has(key)) this.by.set(key, []);
    this.by.get(key).push(geo);
  }
  // 세 점씩 삼각형 (양면 재질용). uvScale = 질감 한 장 크기
  tris(key, pts, uvScale = 2) {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pts.flat()), 3));
    geo.computeVertexNormals();
    const uv = new Float32Array(pts.length * 2);
    pts.forEach((p, i) => { uv[i * 2] = (p[0] + p[2]) / uvScale; uv[i * 2 + 1] = p[1] / uvScale + (p[0] - p[2]) / (uvScale * 3); });
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    this.add(key, geo);
  }
  build(key, mat, shadow) {
    const list = this.by.get(key);
    if (!list) return null;
    let n = 0, anyCol = false;
    for (const g of list) { n += g.attributes.position.count; if (g.attributes.color) anyCol = true; }
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), col = anyCol ? new Float32Array(n * 3).fill(1) : null;
    let o = 0;
    for (const g of list) {
      pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3);
      if (g.attributes.uv) uv.set(g.attributes.uv.array, o * 2);
      if (col && g.attributes.color) col.set(g.attributes.color.array, o * 3);
      o += g.attributes.position.count; g.dispose();
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    if (col) { geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); mat.vertexColors = true; }
    const mesh = new THREE.Mesh(geo, mat);
    mesh.castShadow = mesh.receiveShadow = shadow;
    return mesh;
  }
}

function textPlane(text, w, h, opt = {}) {
  const cv = document.createElement('canvas');
  cv.width = 512; cv.height = Math.round(512 * h / w);
  const g = cv.getContext('2d');
  if (opt.bg) { g.fillStyle = opt.bg; g.fillRect(0, 0, cv.width, cv.height); if (opt.border) { g.strokeStyle = opt.border; g.lineWidth = 14; g.strokeRect(7, 7, cv.width - 14, cv.height - 14); } }
  g.fillStyle = opt.color || '#f2efe6';
  g.font = `900 ${Math.round(cv.height * (opt.size || 0.7))}px "Arial Black", system-ui, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif`;
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText(text, cv.width / 2, cv.height * 0.54);
  g.globalCompositeOperation = 'destination-out'; // 닳은 페인트 느낌
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(0,0,0,${rnd() * 0.5})`; g.fillRect(rnd() * cv.width, rnd() * cv.height, 1 + rnd() * 5, 1 + rnd() * 2); }
  const t = new THREE.CanvasTexture(cv);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
}

// 맵 분위기. sky = 하늘 색 [꼭대기, 중간, 지평선], cl = 구름 [덮인 정도, 밝은 쪽 색, 그늘 색, 짙기], grade = 화면 색 보정
// 빛: 해는 따뜻한 흰빛으로 세게, 하늘빛(hemi)은 푸르게 → 그늘이 푸르스름해져 양지와 또렷이 갈림
const THEMES = {
  dock: { sky: ['#1b56b4', '#4a92dc', '#bcd8f0'], cl: [0.44, 0xffffff, 0x9db0c8, 0.96], fog: 0xcbdcea, fogD: [110, 430], hemi: [0xcfe0ff, 0x8d877c, 1.3], sun: [0xfff2dc, 3.0, [-0.64, 0.61, -0.46]], floor: 'asphalt', out: 0x50545a, outTex: 'asphalt', cap: 'dark',
    grade: { sat: 1.05, con: 1.08, gain: [1, 1, 1.01], lift: [0, 0.002, 0.006], vig: 0.16, bloom: 0.5 } },
  town: { sky: ['#2260bc', '#62a0e0', '#e6dcc6'], cl: [0.3, 0xfffaf0, 0xc4b6a4, 0.92], fog: 0xe6d8bc, fogD: [110, 430], hemi: [0xd2e2ff, 0xc9a877, 1.25], sun: [0xfff0d8, 3.0, [-0.78, 0.51, 0.37]], floor: 'sandFloor', out: 0xc7aa7c, outTex: 'sandFloor', cap: 'sandCap',
    grade: { sat: 1.05, con: 1.08, gain: [1.02, 1, 0.97], lift: [0.005, 0.003, 0], vig: 0.16, bloom: 0.55 } },
  station: { sky: ['#2c3f86', '#a87a9c', '#f6b27e'], cl: [0.52, 0xffd6b2, 0x8e6f92, 0.95], fog: 0xe6bc9c, fogD: [100, 400], hemi: [0xc6c6f2, 0x7c6c62, 1.6], sun: [0xffb87e, 2.9, [-0.8, 0.38, 0.42]], floor: 'gravel', out: 0x5a554e, outTex: 'gravel', cap: 'dark',
    grade: { sat: 1.05, con: 1.09, gain: [1.03, 0.995, 0.96], lift: [0, 0.003, 0.012], vig: 0.16, bloom: 0.75, thresh: 0.95 } },
  castle: { sky: ['#1c5cc0', '#4f9ae4', '#b6d9f4'], cl: [0.5, 0xffffff, 0xa3b6cc, 0.96], fog: 0xcbe0ee, fogD: [110, 430], hemi: [0xd0e2ff, 0x74905a, 1.3], sun: [0xfff3da, 3.05, [0.5, 0.66, -0.5]], floor: 'grassFloor', out: 0x5f8a4a, outTex: 'grassFloor', cap: 'stoneCol',
    grade: { sat: 1.06, con: 1.08, gain: [1, 1.005, 0.99], lift: [0, 0.002, 0.005], vig: 0.16, bloom: 0.5 } },
  city: { sky: ['#040714', '#0b1430', '#222a55'], cl: [0.42, 0x39416e, 0x10142a, 0.85], stars: 1, fog: 0x191e36, fogD: [70, 300], hemi: [0x93a5e2, 0x3e4050, 1.3], sun: [0xa8b8ff, 1.05, [0.4, 0.75, 0.5]], floor: 'asphalt', out: 0x1c1e24, outTex: 'asphalt', cap: 'dark', night: true,
    grade: { sat: 1.08, con: 1.1, gain: [0.97, 1, 1.05], lift: [0, 0.003, 0.014], bloom: 1.0, thresh: 0.85, vig: 0.28 } },
  isle: { sky: ['#1c5cc0', '#4f9ae4', '#b6d9f4'], cl: [0.48, 0xffffff, 0xa3b6cc, 0.96], fog: 0xc4dff0, fogD: [170, 720], hemi: [0xd0e2ff, 0x7a8f62, 1.3], sun: [0xfff2d8, 3.05, [-0.55, 0.66, 0.5]], floor: null, out: 0, water: 0x1f6f9c,
    grade: { sat: 1.06, con: 1.08, gain: [1, 1.005, 0.99], lift: [0, 0.002, 0.005], vig: 0.16, bloom: 0.5 } },
};
// 섬의 날씨·시간대 (경기마다 바뀜): 0 맑은 낮, 1 노을, 2 흐리고 안개
export const MOODS = [
  { name: '맑은 낮' },
  { name: '노을', sky: ['#2c3f86', '#b8789a', '#ffb470'], cl: [0.54, 0xffd0aa, 0x94708e, 0.95], fog: 0xeebe9c, fogD: [150, 640], hemi: [0xc6c6f0, 0x84745f, 1.55], sun: [0xffac68, 2.9, [-0.84, 0.3, 0.45]], water: 0x2c5a80,
    grade: { sat: 1.05, con: 1.09, gain: [1.03, 0.995, 0.96], lift: [0, 0.003, 0.012], vig: 0.16, bloom: 0.75, thresh: 0.95 } },
  { name: '안개', sky: ['#7b8ea2', '#a2b0be', '#c4cdd4'], cl: [0.95, 0xe4e9ee, 0xaab4be, 1], fog: 0xc0c9d0, fogD: [50, 300], hemi: [0xd4dde8, 0x707a66, 1.5], sun: [0xe6eaee, 1.3, [-0.4, 0.8, 0.44]], water: 0x3f6a80,
    grade: { sat: 0.92, con: 1.07, gain: [0.99, 1, 1.01], lift: [0.008, 0.01, 0.014], vig: 0.16, bloom: 0.4 } },
];

// 하늘: 높이에 따른 색, 해(달)와 그 둘레의 빛, 흘러가는 구름(해 쪽 가장자리가 밝고 속은 어두움), 밤에는 별
const SKY_VS = 'varying vec3 vDir;\nvoid main() { vDir = position; vec4 p = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); gl_Position = p.xyww; }';
const SKY_FS = `
uniform vec3 uZen; uniform vec3 uMid; uniform vec3 uHor; uniform vec3 uGnd; uniform vec3 uSunDir; uniform vec3 uSunCol; uniform vec3 uCloud; uniform vec3 uShade;
uniform float uCover; uniform float uAlpha; uniform float uTime; uniform float uStars; uniform float uDisc;
uniform sampler2D uNoise;
varying vec3 vDir;
float cl( vec2 q ) { return texture2D( uNoise, q ).r * 0.5 + texture2D( uNoise, q * 2.37 + 0.37 ).g * 0.3 + texture2D( uNoise, q * 5.3 + 0.11 ).b * 0.2; }
float hash3( vec3 p ) { p = fract( p * 0.3183099 + 0.1 ); p *= 17.0; return fract( p.x * p.y * p.z * ( p.x + p.y + p.z ) ); }
void main() {
  vec3 d = normalize( vDir );
  float y = d.y, t = pow( clamp( y, 0.0, 1.0 ), 0.5 );
  vec3 col = mix( uHor, uMid, smoothstep( 0.0, 0.42, t ) );
  col = mix( col, uZen, smoothstep( 0.36, 1.0, t ) );
  float sd = max( dot( d, uSunDir ), 0.0 );
  col += uSunCol * ( pow( sd, 6.0 ) * 0.1 + pow( sd, 48.0 ) * 0.26 + pow( sd, 500.0 ) * 0.7 );
  col += uSunCol * pow( sd, 3.0 ) * 0.16 * ( 1.0 - smoothstep( 0.0, 0.45, y ) );
  if ( uStars > 0.0 && y > 0.0 ) {
    vec3 q = d * 190.0, c = floor( q ); float h = hash3( c );
    float tw = 0.6 + 0.4 * sin( uTime * ( 1.0 + h * 3.0 ) + h * 40.0 );
    col += vec3( 0.9, 0.95, 1.0 ) * step( 0.992, h ) * smoothstep( 0.42, 0.0, length( fract( q ) - 0.5 ) ) * tw * smoothstep( 0.0, 0.25, y ) * uStars * 1.6;
  }
  float dens = 0.0;
  if ( y > 0.0 ) {
    vec2 p = d.xz / ( y + 0.12 ), w = vec2( uTime * 0.004, uTime * 0.0015 ), q = p * 0.19 + w;
    // 높은 하늘의 엷은 새털구름
    float ci = texture2D( uNoise, p * vec2( 0.021, 0.064 ) + w * 0.4 + 0.2 ).b * 0.6 + texture2D( uNoise, p * vec2( 0.05, 0.16 ) - w * 0.3 ).r * 0.4;
    col = mix( col, mix( uHor, uCloud, 0.75 ), smoothstep( 0.5, 0.74, ci ) * 0.3 * uAlpha * smoothstep( 0.02, 0.3, y ) * min( 1.0, uCover * 2.2 ) );
    // 뭉게구름
    float big = texture2D( uNoise, q * 0.23 + 0.53 ).g - 0.5;
    float n = cl( q ) + big * 0.55;
    float e0 = 0.475 + ( 0.5 - uCover ) * 0.3;
    dens = smoothstep( e0, e0 + 0.075, n );
    float thick = smoothstep( e0 + 0.03, e0 + 0.2, n );
    vec2 ls = normalize( uSunDir.xz + vec2( 1e-4 ) ) * 0.03;
    float n2 = cl( q + ls ) + big * 0.55;
    float lit = clamp( ( n - n2 ) * 9.0, -1.0, 1.0 );
    vec3 cc = mix( uCloud, uShade, clamp( thick * 0.9 - lit * 0.4, 0.0, 1.0 ) );
    cc += uSunCol * pow( sd, 10.0 ) * 0.5 * ( 1.0 - thick );
    cc = mix( uHor, cc, 0.35 + 0.65 * smoothstep( 0.0, 0.3, y ) );
    dens *= smoothstep( 0.0, 0.09, y ) * uAlpha;
    col = mix( col, cc, dens );
  }
  col += uSunCol * smoothstep( uDisc, uDisc + 0.00016, sd ) * 9.0 * ( 1.0 - dens );
  col = mix( col, uGnd, smoothstep( 0.0, -0.1, y ) );
  gl_FragColor = vec4( col, 1.0 );
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

// 물: 잔물결이 흐르고, 비스듬히 볼수록 하늘이 비치며, 해 쪽으로는 반짝임이 생긴다
const WATER_VS = `
#include <common>
#include <fog_pars_vertex>
varying vec3 vWorld;
void main() {
  vec4 wp = modelMatrix * vec4( position, 1.0 );
  vWorld = wp.xyz;
  vec4 mvPosition = viewMatrix * wp;
  gl_Position = projectionMatrix * mvPosition;
  #include <fog_vertex>
}`;
const WATER_FS = `
#include <common>
#include <fog_pars_fragment>
uniform sampler2D uNoise; uniform float uTime; uniform vec3 uDeep; uniform vec3 uSky; uniform vec3 uHor; uniform vec3 uSunDir; uniform vec3 uSunCol; uniform float uAlpha; uniform float uBump;
varying vec3 vWorld;
void main() {
  vec3 toCam = cameraPosition - vWorld; float dist = length( toCam ); vec3 V = toCam / dist;
  vec2 p = vWorld.xz;
  vec3 a = texture2D( uNoise, p * 0.021 + vec2( uTime * 0.006, uTime * 0.004 ) ).rgb;
  vec3 b = texture2D( uNoise, p * 0.067 - vec2( uTime * 0.011, -uTime * 0.008 ) ).rgb;
  vec3 c = texture2D( uNoise, p * 0.19 + vec2( -uTime * 0.021, uTime * 0.017 ) ).rgb;
  vec2 g = ( a.rg - 0.5 ) * 1.1 + ( b.gb - 0.5 ) * 0.8 + ( c.br - 0.5 ) * 0.45;
  float k = uBump / ( 1.0 + dist * 0.012 );
  vec3 N = normalize( vec3( g.x * k, 1.0, g.y * k ) );
  float fres = 0.03 + 0.97 * pow( 1.0 - max( dot( N, V ), 0.0 ), 5.0 );
  vec3 R = reflect( -V, N ); R.y = abs( R.y );
  vec3 sky = mix( uHor, uSky, smoothstep( 0.0, 0.55, R.y ) );
  float sd = max( dot( R, uSunDir ), 0.0 );
  vec3 spec = uSunCol * ( pow( sd, 260.0 ) * 5.0 + pow( sd, 22.0 ) * 0.16 );
  vec3 col = mix( uDeep * ( 0.7 + 0.55 * a.r ), sky, fres ) + spec;
  gl_FragColor = vec4( col, mix( uAlpha, 1.0, fres ) );
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}`;

// 떠다니는 먼지·꽃가루: 카메라 둘레 32m 상자 안에서 되감기며 흘러감
const MOTE_VS = `
uniform float uTime; uniform vec3 uVel; uniform float uSize; uniform float uScale;
varying float vA;
void main() {
  vec3 p = position + uVel * uTime + vec3( sin( uTime * 0.6 + position.y * 3.0 ), sin( uTime * 0.45 + position.x * 2.0 ) * 0.5, cos( uTime * 0.5 + position.z * 3.0 ) ) * 0.4;
  p = mod( p - cameraPosition + 16.0, 32.0 ) - 16.0 + cameraPosition;
  vec4 mv = viewMatrix * vec4( p, 1.0 );
  gl_Position = projectionMatrix * mv;
  float d = max( - mv.z, 0.3 );
  gl_PointSize = uSize * ( 0.6 + fract( position.x * 7.31 ) ) * uScale * projectionMatrix[ 1 ][ 1 ] / d;
  vA = smoothstep( 16.0, 9.0, d ) * smoothstep( 0.4, 1.6, d ) * ( 0.55 + 0.45 * sin( uTime * 1.3 + position.z * 9.0 ) );
}`;
const MOTE_FS = `
uniform vec3 uCol; uniform float uAlpha;
varying float vA;
void main() {
  float a = smoothstep( 0.5, 0.08, length( gl_PointCoord - 0.5 ) ) * vA * uAlpha;
  gl_FragColor = vec4( uCol * a, a );
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
// 불빛 둘레에 번지는 빛무리 (가로등·등불): 늘 화면을 보는 둥근 빛
const HALO_VS = `
attribute vec3 color; attribute float size;
uniform float uScale;
varying vec3 vC;
void main() {
  vec4 mv = modelViewMatrix * vec4( position, 1.0 );
  gl_Position = projectionMatrix * mv;
  float d = max( - mv.z, 0.5 );
  gl_PointSize = min( size * uScale * projectionMatrix[ 1 ][ 1 ] / d, 420.0 );
  vC = color * smoothstep( 0.6, 2.5, d );
}`;
const HALO_FS = `
varying vec3 vC;
void main() {
  float r = length( gl_PointCoord - 0.5 ) * 2.0, a = pow( max( 1.0 - r, 0.0 ), 2.2 );
  gl_FragColor = vec4( vC * a, 1.0 );
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

export function buildWorld(scene, renderer, opt = {}) {
  const shadows = opt.shadows !== false;
  const map = MAPS[MAP], key = map.key, theme = map.theme || key, town = theme === 'town', dock = theme === 'dock', isle = key === 'isle';
  const hx = ARENA.hx, hz = ARENA.hz;
  const getTex = texOf, low = TEXC.q === 'low';
  const mg = new Merger(!low);
  // 화질 '높음': 물리 기반 재질(거칠기·금속성) + 하늘이 비치는 반사 → 면마다 빛이 다르게 맺힘 (전작은 단순 음영). 질감별 [거칠기, 금속성]
  const pbr = TEXC.q === 'high', ENVK = 0.4;
  const ROUGH = { concrete: [0.9, 0], plaster: [0.94, 0], stucco: [0.92, 0], stone: [0.86, 0], brick: [0.88, 0], metal: [0.5, 0.3], container: [0.55, 0.25], roof: [0.7, 0.3], crate: [0.82, 0], planks: [0.78, 0], boards: [0.8, 0],
    barrier: [0.62, 0], shelf: [0.55, 0.35], tiles: [0.32, 0], cloth: [0.96, 0], hay: [0.96, 0], barrel: [0.42, 0.5], shingle: [0.78, 0], asphalt: [0.92, 0], sandFloor: [0.97, 0], gravel: [0.94, 0], grassFloor: [0.98, 0], dirt: [0.97, 0] };
  const std = (o, rm) => { const m = new THREE.MeshStandardMaterial(o); m.roughness = rm ? rm[0] : 0.86; m.metalness = rm ? rm[1] : 0; if (envTex) { m.envMap = envTex; m.envMapIntensity = ENVK; } return m; };
  const lam = (o, rm) => (pbr ? std(o, rm) : new THREE.MeshLambertMaterial(o));
  // 가까이에서도 흐릿하지 않게 잔 알갱이를 곱하고, 같은 질감이 되풀이되는 티가 나지 않게 넓은 얼룩을 곱함 (화질 '낮음'은 뺌). 땅에는 물체 둘레의 그늘(ao)도 곱함
  const detailTex = low ? null : texOf('detail'), macroTex = low ? null : texOf('noise');
  const fx = (m, k = 6, ao) => {
    if (!detailTex && !ao) return m;
    m.onBeforeCompile = (sh) => {
      sh.uniforms.detailMap = { value: detailTex }; sh.uniforms.macroMap = { value: macroTex }; if (ao) { sh.uniforms.aoTex = { value: ao.tex }; sh.uniforms.aoST = { value: ao.st }; }
      sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', '#include <map_pars_fragment>\nuniform sampler2D detailMap; uniform sampler2D macroMap;' + (ao ? '\nuniform sampler2D aoTex; uniform vec4 aoST;' : ''))
        .replace('#include <map_fragment>', '#include <map_fragment>' + (detailTex ? `\n\tdiffuseColor.rgb *= ( texture2D( detailMap, vMapUv * ${k.toFixed(1)} ).r * 0.8 + 0.6 ) * ( 0.66 + 0.4 * texture2D( macroMap, vMapUv * 0.173 ).r + 0.28 * texture2D( macroMap, vMapUv * 0.037 + 0.31 ).g );` : '') + (ao ? '\n\tdiffuseColor.rgb *= texture2D( aoTex, vMapUv * aoST.xy + aoST.zw ).r;' : ''));
    };
    m.customProgramCacheKey = () => 'fx' + (detailTex ? k : 'n') + (ao ? 'a' : '');
    return m;
  };
  // 질감을 입힌 재질 (화질 '높음'은 요철 지도까지)
  const tmat = (texKey, o = {}, k = 6) => { const m = lam({ map: texOf(texKey), ...o }, ROUGH[texKey]), n = nrmOf(texKey); if (n) m.normalMap = n; return fx(m, k); };
  // 땅에 닿은 물체 둘레를 어둡게 하는 그늘 지도 (경기장 전체를 덮는 그림 한 장)
  const aoCanvas = (hxx, hzz, size) => {
    const ppm = Math.min(8, size / (Math.max(hxx, hzz) * 2)), cv = document.createElement('canvas'); cv.width = Math.ceil(hxx * 2 * ppm); cv.height = Math.ceil(hzz * 2 * ppm);
    const g = cv.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, cv.width, cv.height);
    g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = ppm * 1.1; g.fillStyle = 'rgba(0,0,0,.34)';
    for (const b of BOXES) {
      if (b.nv || b.max[1] - b.min[1] < 0.3) continue;
      const cx = (b.min[0] + b.max[0]) / 2, cz = (b.min[2] + b.max[2]) / 2;
      if (b.min[1] > groundAt(cx, cz) + 0.4) continue; // 공중에 뜬 것은 뺌
      g.fillRect((b.min[0] + hxx) * ppm, (b.min[2] + hzz) * ppm, (b.max[0] - b.min[0]) * ppm, (b.max[2] - b.min[2]) * ppm);
    }
    return cv;
  };
  const group = new THREE.Group();
  scene.add(group);
  const T = { ...(THEMES[theme] || THEMES.dock), ...(isle && opt.mood ? MOODS[opt.mood] : {}) };
  const owned = []; // 맵을 바꿀 때 함께 지울 질감

  // 하늘 (카메라를 따라다님)
  const skyR = isle ? 1500 : 420;
  const sunDir = new THREE.Vector3(...T.sun[2]).normalize();
  const col3 = (c) => { const k = new THREE.Color(c); return new THREE.Vector3(k.r, k.g, k.b); };
  const skyMat = new THREE.ShaderMaterial({ vertexShader: SKY_VS, fragmentShader: SKY_FS, side: THREE.BackSide, depthWrite: false, fog: false, uniforms: {
    uZen: { value: col3(T.sky[0]) }, uMid: { value: col3(T.sky[1]) }, uHor: { value: col3(T.sky[2]) }, uGnd: { value: col3(T.fog) }, uSunDir: { value: sunDir }, uSunCol: { value: col3(T.sun[0]).multiplyScalar(T.night ? 0.55 : 1) },
    uCloud: { value: col3(T.cl[1]) }, uShade: { value: col3(T.cl[2]) }, uCover: { value: T.cl[0] }, uAlpha: { value: T.cl[3] }, uTime: { value: 0 }, uStars: { value: T.stars || 0 }, uDisc: { value: T.night ? 0.99935 : 0.99972 }, uNoise: { value: texOf('noise') } } });
  const sky = new THREE.Mesh(new THREE.SphereGeometry(skyR, 32, 18), skyMat);
  sky.renderOrder = -10; sky.frustumCulled = false;
  group.add(sky);
  scene.background = new THREE.Color(T.fog);
  // 유리·차체·쇠에 비칠 하늘: 하늘만 작은 큐브맵으로 한 번 찍어 둔다 (화질 '낮음'은 뺌)
  let envTex = null;
  if (!low) {
    try {
      const crt = new THREE.WebGLCubeRenderTarget(64, { type: opt.hdr ? THREE.HalfFloatType : THREE.UnsignedByteType }), cc = new THREE.CubeCamera(1, skyR * 2, crt), tmp = new THREE.Scene(), disc = skyMat.uniforms.uDisc.value;
      const sk2 = new THREE.Mesh(sky.geometry, skyMat); sk2.frustumCulled = false; tmp.add(sk2);
      skyMat.uniforms.uDisc.value = 2; cc.update(renderer, tmp); skyMat.uniforms.uDisc.value = disc;
      envTex = crt.texture; owned.push(crt);
    } catch (e) { envTex = null; }
  }
  // 물 재질 (바다·연못·해자). 색, 비치는 정도, 물결 세기
  const waters = [];
  const waterMatOf = (color, alpha, bump) => {
    const m = new THREE.ShaderMaterial({ vertexShader: WATER_VS, fragmentShader: WATER_FS, transparent: true, depthWrite: false, fog: true, uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog),
      uNoise: { value: texOf('noise') }, uTime: { value: 0 }, uDeep: { value: col3(color).multiplyScalar(T.night ? 0.35 : 1) }, uSky: { value: col3(T.sky[1]) }, uHor: { value: col3(T.sky[2]) }, uSunDir: { value: sunDir }, uSunCol: { value: col3(T.sun[0]).multiplyScalar(T.night ? 0.5 : 1) }, uAlpha: { value: alpha }, uBump: { value: bump } } });
    waters.push(m); return m;
  };
  scene.fog = new THREE.Fog(T.fog, T.fogD[0] * (opt.lowFar ? 0.7 : 1), T.fogD[1] * (opt.lowFar ? 0.62 : 1));

  // 빛과 그림자
  const hemi = new THREE.HemisphereLight(T.hemi[0], T.hemi[1], T.hemi[2] * (pbr && envTex && !T.night ? 0.8 : 1)); // 물리 기반 재질은 하늘 반사가 빛을 보태므로 하늘빛을 조금 줄임
  const sun = new THREE.DirectionalLight(T.sun[0], T.sun[1]);
  const follow = isle; // 큰 맵은 그림자가 카메라 둘레만 덮고 따라다님
  const shR = follow ? (opt.shadowSize >= 2048 ? 85 : 62) : Math.hypot(hx, hz) + 6;
  const sunDist = follow ? 190 : 170;
  sun.position.copy(sunDir).multiplyScalar(sunDist);
  sun.target.position.set(0, 0, 0);
  if (shadows) {
    sun.castShadow = true;
    const size = follow ? (opt.shadowSize || 2048) : (opt.shadowSize >= 2048 ? 4096 : 2048);
    sun.shadow.mapSize.set(size, size);
    const c = sun.shadow.camera; c.left = -shR; c.right = shR; c.top = shR; c.bottom = -shR; c.near = 5; c.far = sunDist * 2 + 40; sun.shadow.radius = 2.2;
    if (!follow) { // 경기장: 해 방향에서 본 맵 크기에 꼭 맞춰 그림자 해상도를 아낌
      const ax = new THREE.Vector3(0, 1, 0).cross(sunDir).normalize(), ay = sunDir.clone().cross(ax), p = new THREE.Vector3();
      let l = 1e9, r = -1e9, bt = 1e9, tp = -1e9;
      for (const x of [-hx - 2, hx + 2]) for (const y of [-6, 18]) for (const z of [-hz - 2, hz + 2]) { p.set(x, y, z); const u = p.dot(ax), v = p.dot(ay); l = Math.min(l, u); r = Math.max(r, u); bt = Math.min(bt, v); tp = Math.max(tp, v); }
      c.left = l; c.right = r; c.bottom = bt; c.top = tp;
    }
    sun.shadow.bias = -0.0006; sun.shadow.normalBias = follow ? 0.09 : 0.05;
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
    renderer.shadowMap.autoUpdate = false; // 맵은 움직이지 않으니 그림자는 필요할 때만 다시 계산
  }
  group.add(hemi, sun, sun.target);

  const flat = (m, x, z, rot = 0, y = 0.02) => { m.rotation.x = -Math.PI / 2; m.rotation.z = rot; m.position.set(x, y, z); group.add(m); return m; };
  const slab = (texKey, x0, z0, x1, z1, tile, color = 0xffffff, y = 0.012) => {
    const t = getTex(texKey).clone(); t.needsUpdate = true; t.repeat.set((x1 - x0) / tile, (z1 - z0) / tile); owned.push(t);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), fx(lam({ map: t, color }), 6));
    m.receiveShadow = shadows;
    return flat(m, (x0 + x1) / 2, (z0 + z1) / 2, 0, y);
  };
  // 덧바닥을 땅 높이에 맞춰 까는 판 (경사로·구덩이처럼 높이가 다른 칸은 건너뜀)
  const slabOn = (texKey, x0, z0, x1, z1, tile, color, y, any) => {
    const t = getTex(texKey).clone(); t.needsUpdate = true; t.repeat.set(1, 1); owned.push(t);
    const xs = [x0], zs = [z0], pos = [], uvs = [], idx = [];
    for (let x = Math.floor(x0) + 1; x < x1; x++) xs.push(x); xs.push(x1);
    for (let z = Math.floor(z0) + 1; z < z1; z++) zs.push(z); zs.push(z1);
    for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < xs.length - 1; i++) {
      const c = [[xs[i], zs[j]], [xs[i + 1], zs[j]], [xs[i], zs[j + 1]], [xs[i + 1], zs[j + 1]]].map(([x, z]) => [x, groundAt(x, z), z]);
      if (!any && c.some((p) => Math.abs(p[1] - y) > 0.3)) continue;
      const n = pos.length / 3; for (const p of c) { pos.push(p[0], p[1] + 0.014, p[2]); uvs.push((p[0] - x0) / tile, -(p[2] - z0) / tile); }
      idx.push(n, n + 2, n + 1, n + 1, n + 2, n + 3);
    }
    if (!idx.length) return;
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2)); g.setIndex(idx); g.computeVertexNormals();
    const sm = lam({ map: t, color, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }, ROUGH[texKey]), sn = nrmOf(texKey);
    if (sn) sm.normalMap = sn;
    const m = new THREE.Mesh(g, fx(sm, 6, groundAo && { tex: groundAo, st: new THREE.Vector4(tile / (2 * hx), tile / (2 * hz), 0.5 + x0 / (2 * hx), 0.5 - z0 / (2 * hz)) })); m.receiveShadow = shadows; group.add(m);
  };
  let water = null, splat = null, splatPix = null, splatN = 0, groundAo = null;
  if (!isle) {
    { const t = new THREE.CanvasTexture(aoCanvas(hx, hz, low ? 512 : 1024)); t.generateMipmaps = false; t.minFilter = t.magFilter = THREE.LinearFilter; groundAo = t; owned.push(t); }
    // 바닥
    if (map.hm) { // 높낮이 있는 바닥: 1m 격자, 낮은 곳은 조금 어둡게
      const hm = map.hm, nx = hm.n, nz = hm.nz, pos = new Float32Array(nx * nz * 3), uvs = new Float32Array(nx * nz * 2), col = new Float32Array(nx * nz * 3), idx = [];
      for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
        const k = j * nx + i, x = -hm.hx + i, z = -hm.hz + j, h = hm.H[k], c = Math.min(1.12, Math.max(0.62, 1 + h * (h < 0 ? 0.075 : 0.03)));
        pos[k * 3] = x; pos[k * 3 + 1] = h; pos[k * 3 + 2] = z; uvs[k * 2] = x / 4; uvs[k * 2 + 1] = -z / 4; col[k * 3] = col[k * 3 + 1] = col[k * 3 + 2] = c;
      }
      for (let j = 0; j < nz - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = j * nx + i, b = a + 1, c = a + nx, d = c + 1; idx.push(a, c, b, b, c, d); }
      const tg = new THREE.BufferGeometry();
      tg.setAttribute('position', new THREE.BufferAttribute(pos, 3)); tg.setAttribute('uv', new THREE.BufferAttribute(uvs, 2)); tg.setAttribute('color', new THREE.BufferAttribute(col, 3)); tg.setIndex(idx); tg.computeVertexNormals();
      const ft = getTex(T.floor).clone(); ft.needsUpdate = true; ft.repeat.set(1, 1); owned.push(ft);
      const gm = lam({ map: ft, vertexColors: true }, ROUGH[T.floor]), gn = nrmOf(T.floor); if (gn) gm.normalMap = gn;
      const tm = new THREE.Mesh(tg, fx(gm, 6, { tex: groundAo, st: new THREE.Vector4(2 / hx, 2 / hz, 0.5, 0.5) })); tm.receiveShadow = shadows; group.add(tm);
    } else slab(T.floor, -hx, -hz, hx, hz, 4, 0xffffff, 0);
    { // 담장 밖 땅 (안쪽은 파인 곳이 있어서 덮지 않음). 6m 마다 되풀이되는 질감
      for (const [x0, z0, x1, z1] of [[-450, hz, 450, 450], [-450, theme === 'dock' ? -hz - 6.8 : -450, 450, -hz], [-450, -hz, -hx, hz], [hx, -hz, 450, hz]]) {
        const t = getTex(T.outTex || 'dirt').clone(); t.needsUpdate = true; t.repeat.set((x1 - x0) / 6, (z1 - z0) / 6); owned.push(t);
        const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), fx(lam({ map: t, color: 0xd8d8d8 }), 6)); m.receiveShadow = false; flat(m, (x0 + x1) / 2, (z0 + z1) / 2, 0, -0.04);
      }
    }
    if (theme === 'dock') { // 북쪽은 바다
      const d = 450 - hz - 6.8, z = -hz - 6.8 - d / 2, m = new THREE.Mesh(new THREE.PlaneGeometry(900, d), waterMatOf(0x24708f, 0.82, 1.0)); m.renderOrder = 1; flat(m, 0, z, 0, -1.1);
      flat(new THREE.Mesh(new THREE.PlaneGeometry(900, d), new THREE.MeshLambertMaterial({ color: 0x17465c })), 0, z, 0, -3.4);
    }
  } else {
    // ── 지형 ──
    const hm = map.hm, n = hm.n, res = hm.res;
    const pos = new Float32Array(n * n * 3), uvs = new Float32Array(n * n * 2), idx = [];
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const k = j * n + i;
      pos[k * 3] = -hm.hx + i * res; pos[k * 3 + 1] = hm.H[k]; pos[k * 3 + 2] = -hm.hz + j * res;
      uvs[k * 2] = i / (n - 1); uvs[k * 2 + 1] = j / (n - 1);
    }
    for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const a = j * n + i, b = a + 1, c = a + n, d = c + 1; idx.push(a, c, b, b, c, d); }
    const tg = new THREE.BufferGeometry();
    const posA = new THREE.BufferAttribute(pos, 3), uvA = new THREE.BufferAttribute(uvs, 2);
    tg.setAttribute('position', posA); tg.setAttribute('uv', uvA); tg.setIndex(idx); tg.computeVertexNormals();
    const norA = tg.attributes.normal;
    // 색 지도: 높이·기울기로 모래/풀/흙을 칠하고 길과 건물 터를 그린다 (미니맵에도 씀)
    const SP = 640, cv = document.createElement('canvas'); cv.width = cv.height = SP;
    const g2 = cv.getContext('2d'), img = g2.createImageData(SP, SP), px = img.data;
    const nz = (x, z) => Math.sin(x * 0.11 + 1.7) * Math.cos(z * 0.13 + 0.3) * 0.5 + Math.sin((x + z) * 0.047) * 0.5;
    for (let py = 0; py < SP; py++) for (let qx = 0; qx < SP; qx++) {
      const x = -hm.hx + ((qx + 0.5) / SP) * hm.hx * 2, z = hm.hz - ((py + 0.5) / SP) * hm.hz * 2;
      const h = groundAt(x, z, true), sl = Math.hypot(groundAt(x + 2, z, true) - groundAt(x - 2, z, true), groundAt(x, z + 2, true) - groundAt(x, z - 2, true)) / 4;
      const v = nz(x, z);
      let r, g, b;
      if (h < 1.4) { // 깊은 바닥(바다색) → 얕은 모래 → 백사장
        const w = Math.max(0, Math.min(1, (h + 1.2) / 2.6)), dp = Math.max(0, Math.min(1, (-1.2 - h) / 1.8));
        r = 168 + w * 64; g = 166 + w * 46; b = 132 + w * 36;
        r += (31 - r) * dp; g += (95 - g) * dp; b += (138 - b) * dp;
      } else {
        const dry = Math.max(0, Math.min(1, (h - 11) / 6)), v2 = Math.sin(x * 0.023 - 0.7) * Math.cos(z * 0.019 + 1.1);
        r = 96 + v * 20 + v2 * 14 + dry * 44; g = 140 + v * 18 + v2 * 10 + dry * 10; b = 64 + v * 10 - v2 * 6 + dry * 14;
        const t = Math.max(0, Math.min(1, (h - 1.4) / 1.2));
        r = 232 + (r - 232) * t; g = 212 + (g - 212) * t; b = 168 + (b - 168) * t;
        const rock = Math.max(0, Math.min(1, (sl - 0.2) / 0.16));
        r += (128 - r) * rock; g += (118 - g) * rock; b += (100 - b) * rock;
      }
      const o = (py * SP + qx) * 4; px[o] = r; px[o + 1] = g; px[o + 2] = b; px[o + 3] = 255;
    }
    g2.putImageData(img, 0, 0);
    const BS = opt.lowFar ? 1024 : 2048, big = document.createElement('canvas'); big.width = big.height = BS;
    const g3 = big.getContext('2d'); g3.imageSmoothingEnabled = true; g3.drawImage(cv, 0, 0, BS, BS);
    const P2 = BS / (hm.hx * 2), X = (x) => (x + hm.hx) * P2, Z = (z) => (hm.hz - z) * P2;
    const roads = map.decor.find((d) => d.t === 'roads');
    if (roads) {
      for (const [x, z, r] of roads.pads) { const rg = g3.createRadialGradient(X(x), Z(z), r * P2 * 0.5, X(x), Z(z), (r + 5) * P2); rg.addColorStop(0, 'rgba(158,140,108,.62)'); rg.addColorStop(1, 'rgba(158,140,108,0)'); g3.fillStyle = rg; g3.beginPath(); g3.arc(X(x), Z(z), (r + 5) * P2, 0, 7); g3.fill(); }
      g3.lineCap = g3.lineJoin = 'round';
      for (const [w, col] of [[7, 'rgba(120,104,76,.35)'], [4.4, 'rgba(168,146,108,.92)']]) {
        g3.lineWidth = w * P2; g3.strokeStyle = col;
        for (const line of roads.list) { g3.beginPath(); line.forEach((p, i) => (i ? g3.lineTo(X(p[0]), Z(p[1])) : g3.moveTo(X(p[0]), Z(p[1])))); g3.stroke(); }
      }
    }
    for (const d of map.decor) { // 활주로·헬기장 페인트
      if (d.t === 'runway') {
        g3.fillStyle = '#4c5056'; g3.fillRect(X(d.x0), Z(d.z1), (d.x1 - d.x0) * P2, (d.z1 - d.z0) * P2);
        g3.fillStyle = 'rgba(240,240,235,.85)'; const zc = (d.z0 + d.z1) / 2;
        for (let x = d.x0 + 6; x < d.x1 - 8; x += 12) g3.fillRect(X(x), Z(zc + 0.3), 6 * P2, 0.6 * P2);
        for (const xe of [d.x0 + 1.5, d.x1 - 4.5]) for (let k = 0; k < 5; k++) g3.fillRect(X(xe), Z(d.z1 - 2 - k * 2.2), 3 * P2, 1 * P2);
        g3.strokeStyle = 'rgba(240,200,60,.8)'; g3.lineWidth = 0.35 * P2; g3.strokeRect(X(d.x0 + 0.6), Z(d.z1 - 0.6), (d.x1 - d.x0 - 1.2) * P2, (d.z1 - d.z0 - 1.2) * P2);
      } else if (d.t === 'helipad') {
        g3.fillStyle = '#55595f'; g3.beginPath(); g3.arc(X(d.x), Z(d.z), d.r * P2, 0, 7); g3.fill();
        g3.strokeStyle = 'rgba(245,245,240,.9)'; g3.lineWidth = 0.5 * P2; g3.beginPath(); g3.arc(X(d.x), Z(d.z), (d.r - 1) * P2, 0, 7); g3.stroke();
        g3.fillStyle = 'rgba(245,245,240,.9)'; g3.font = `900 ${Math.round(d.r * P2 * 1.1)}px Arial, sans-serif`; g3.textAlign = 'center'; g3.textBaseline = 'middle'; g3.fillText('H', X(d.x), Z(d.z));
      }
    }
    g2.drawImage(big, 0, 0, SP, SP); splatPix = g2.getImageData(0, 0, SP, SP).data; splatN = SP; // 풀 심을 곳을 고를 때 쓰는 축소본 (길·건물 터 포함)
    splat = big;
    const splatTex = new THREE.CanvasTexture(big); splatTex.colorSpace = THREE.SRGBColorSpace; splatTex.anisotropy = 8; owned.push(splatTex);
    const detail = getTex('grassDetail');
    const tm = lam({ map: splatTex });
    tm.onBeforeCompile = (sh) => { // 가까이서도 흐릿하지 않게 잔무늬를 곱함
      sh.uniforms.detailMap = { value: detail };
      sh.fragmentShader = sh.fragmentShader.replace('void main() {', 'uniform sampler2D detailMap;\nvoid main() {').replace('#include <map_fragment>', '#include <map_fragment>\n\tdiffuseColor.rgb *= texture2D( detailMap, vMapUv * 150.0 ).rgb * 1.6 + 0.2;');
    };
    // 지형을 5×5 조각으로 나눠, 화면 밖 조각은 그리지 않는다
    const CH = 5, q = (n - 1) / CH;
    for (let cj = 0; cj < CH; cj++) for (let ci = 0; ci < CH; ci++) {
      const ix = [];
      let lo = 1e9, hi = -1e9;
      for (let j = cj * q; j < (cj + 1) * q; j++) for (let i = ci * q; i < (ci + 1) * q; i++) { const a = j * n + i, b = a + 1, c = a + n, d = c + 1; ix.push(a, c, b, b, c, d); const h = hm.H[a]; if (h < lo) lo = h; if (h > hi) hi = h; }
      const cg = new THREE.BufferGeometry();
      cg.setAttribute('position', posA); cg.setAttribute('uv', uvA); cg.setAttribute('normal', norA); cg.setIndex(ix);
      const sz = q * res;
      cg.boundingSphere = new THREE.Sphere(new THREE.Vector3(-hm.hx + (ci + 0.5) * sz, (lo + hi) / 2, -hm.hz + (cj + 0.5) * sz), Math.hypot(sz * 0.71, (hi - lo) / 2) + 2);
      const mesh = new THREE.Mesh(cg, tm);
      mesh.receiveShadow = shadows;
      group.add(mesh);
    }
    // ── 바다 ──
    water = new THREE.Mesh(new THREE.PlaneGeometry(4200, 4200), waterMatOf(T.water, 0.8, 1.15));
    water.renderOrder = 1; flat(water, 0, 0, 0, 0);
    const deep = new THREE.Mesh(new THREE.PlaneGeometry(4200, 4200), new THREE.MeshLambertMaterial({ color: new THREE.Color(T.water).multiplyScalar(0.62) })); flat(deep, 0, 0, 0, -3.6);
  }

  // ── 충돌 상자 → 눈에 보이는 물체 ──
  const props = new PropLayer({ group, renderer, quality: TEXC.q, env: envTex, shadows, glow: opt.hdr ? (T.night ? 2.4 : 1.6) : 1, wind: WIND, farK: opt.farK || 1 });
  const place = placer(props, BOXES, { theme, night: !!T.night, ground: groundAt, spin: (g, v) => spinners.push({ g, v }), wire: (a, b, sag) => wire(a, b, sag) });
  const stones = [];
  for (const b of BOXES) {
    if (b.nv || place(b)) continue;
    const [x0, y0, z0] = b.min, [x1, y1, z1] = b.max;
    const md = MATS[b.m];
    if (b.m === 'stone') { stones.push([x0, y0, z0, x1, y1, z1]); continue; }
    mg.box(b.m, x0, y0, z0, x1, y1, z1, md);
    if (b.m === 'wall' || b.m === 'sandWall') { // 담장 위 덮개
      mg.box(T.cap, x0 - (x1 - x0 < 2 ? 0.15 : 0), y1, z0 - (z1 - z0 < 2 ? 0.15 : 0), x1 + (x1 - x0 < 2 ? 0.15 : 0), y1 + 0.25, z1 + (z1 - z0 < 2 ? 0.15 : 0));
    }
  }

  // 나란히 이어진 돌담 조각은 한 덩어리로 그림 (조각마다 깎인 모서리 틈으로 뒤쪽 벽이 비치지 않게). 아래끝은 땅속이라 가장 깊은 데로 맞춤
  for (const k of [0, 2]) {
    const o = 2 - k, near = (a, b) => Math.abs(a - b) < 0.002; stones.sort((a, b) => a[o] - b[o] || a[k] - b[k]);
    for (let i = 0; i < stones.length; i++) for (let j = i + 1; j < stones.length && stones[j][o] - stones[i][o] < 0.002; j++) {
      const a = stones[i], b = stones[j]; if (!near(a[o + 3], b[o + 3]) || !near(a[4], b[4]) || !near(a[k + 3], b[k]) || Math.abs(a[1] - b[1]) > 0.35) continue;
      a[k + 3] = b[k + 3]; a[1] = Math.min(a[1], b[1]); stones.splice(j--, 1);
    }
  }
  for (const b of stones) mg.box('stone', ...b, MATS.stone);

  // ── 맵 자료에 든 장식 ──
  let glowMat = null;
  const halos = []; // [x, y, z, 크기(m), 색]
  const glowTex = () => { const t = canvasTex(64, (g) => { const rg = g.createRadialGradient(32, 32, 0, 32, 32, 32); rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(0.5, 'rgba(255,255,255,.35)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = rg; g.fillRect(0, 0, 64, 64); }, false); owned.push(t); return t; };
  const spinners = [];
  const wire = (a, b, sag) => { // 두 점 사이에 늘어진 전선 (세모기둥)
    const n = 7, P = [], R = 0.013, dx = b[0] - a[0], dz = b[2] - a[2], l = Math.hypot(dx, dz) || 1, sx = -dz / l, sz = dx / l, T = [];
    for (let i = 0; i <= n; i++) { const t = i / n, x = a[0] + dx * t, y = a[1] + (b[1] - a[1]) * t - sag * 4 * t * (1 - t), z = a[2] + dz * t; P.push([[x, y + R, z], [x + sx * R, y - R * 0.6, z + sz * R], [x - sx * R, y - R * 0.6, z - sz * R]]); }
    for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { const m = (k + 1) % 3; T.push(P[i][k], P[i][m], P[i + 1][k], P[i + 1][k], P[i][m], P[i + 1][m]); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(T.flat(), 3)); g.computeVertexNormals(); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(T.length * 2), 2)); mg.add('wire', g);
  };
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), C = new THREE.Color(), E = new THREE.Euler(), UP = new THREE.Vector3(0, 1, 0);
  for (const d of map.decor) {
    const made = place.decor(d); // 모델로 세운 것 (남은 것만 아래에서 그림)
    if (d.t === 'house') {
      const { x0, z0, x1, z1, top } = d;
      if (d.gable) { // 박공지붕
        const o = 0.55, yb = top + 0.22, yr = yb + d.gable;
        if (x1 - x0 >= z1 - z0) {
          const zc = (z0 + z1) / 2, A = [x0 - o, yb, z0 - o], Bp = [x1 + o, yb, z0 - o], C = [x1 + o, yb, z1 + o], Dp = [x0 - o, yb, z1 + o], R0 = [x0 - o, yr, zc], R1 = [x1 + o, yr, zc];
          mg.tris(d.gcol, [A, R0, R1, A, R1, Bp, Dp, C, R1, Dp, R1, R0]); mg.tris('gableEnd', [A, Dp, R0, Bp, R1, C], 3);
        } else {
          const xc = (x0 + x1) / 2, A = [x0 - o, yb, z0 - o], Bp = [x0 - o, yb, z1 + o], C = [x1 + o, yb, z1 + o], Dp = [x1 + o, yb, z0 - o], R0 = [xc, yr, z0 - o], R1 = [xc, yr, z1 + o];
          mg.tris(d.gcol, [A, R0, R1, A, R1, Bp, Dp, C, R1, Dp, R1, R0]); mg.tris('gableEnd', [A, Dp, R0, Bp, R1, C], 3);
        }
      }
    }
    else if (d.t === 'pond') { const m = new THREE.Mesh(new THREE.CircleGeometry(d.r, 28), waterMatOf(0x2f7f9c, 0.84, 0.7)); m.renderOrder = 1; flat(m, d.x, d.z, 0, 0.06); }
    else if (made && !['lanterns', 'lampPosts', 'signs'].includes(d.t)) continue;
    else if (d.t === 'deco') { for (const b of d.b) mg.box(d.k, ...b); }
    else if (d.t === 'lanterns') { // 길 위에 걸친 등불 줄
      mg.box('winDark', Math.min(d.x0, d.x1) - 0.02, d.y, Math.min(d.z0, d.z1) - 0.02, Math.max(d.x0, d.x1) + 0.02, d.y + 0.04, Math.max(d.z0, d.z1) + 0.02);
      for (let i = 1; i < d.n; i++) { const x = d.x0 + ((d.x1 - d.x0) * i) / d.n, z = d.z0 + ((d.z1 - d.z0) * i) / d.n; props.put('town', 'lant', x, d.y, z, 0, 1, place.LANT[i % 3]); halos.push([x, d.y - 0.21, z, T.night ? 1.5 : 0.7, place.LANT[i % 3]]); }
    } else if (d.t === 'lampPosts') { // 가로등 (밤 맵에서는 바닥에 불빛)
      for (const [x, z] of d.list) {
        const y = groundAt(x, z);
        if (T.night) halos.push([x + 0.97, y + 5.76, z, 2.6, 0xffd9a0]);
        if (T.night) { glowMat = glowMat || new THREE.MeshBasicMaterial({ map: glowTex(), color: 0xffd9a0, transparent: true, opacity: opt.lin ? 0.2 : 0.5, depthWrite: false, blending: THREE.AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -1 }); flat(new THREE.Mesh(new THREE.CircleGeometry(7, 20), glowMat), x + 0.9, z, 0, y + 0.03); }
      }
    }
    else if (d.t === 'signs') { // 이정표
      for (const [text, x, z, y, yaw] of d.list) {
        props.put('town', 'post', x, y, z, yaw, 1, null, 160);
        for (const side of [0, Math.PI]) { const m = textPlane(text, 2.4, 0.7, { bg: '#2e5f3a', border: '#f0efe6', size: 0.6 }); m.position.set(x + Math.sin(yaw + side) * 0.08, y + 2.3, z + Math.cos(yaw + side) * 0.08); m.rotation.y = yaw + side; group.add(m); }
      }
    }
  }

  outskirts(theme, { props, place, mg, MATS, cap: T.cap, rnd, hx, hz, wallH: ARENA.wallH || 5, wire }); // 담장 밖 풍경
  // 벽에 붙이는 것들이 다른 물체에 파묻히거나 창문과 겹치지 않는지
  const covered = (x, y, z, self) => { for (const b of boxesNear(x, z, 0.06)) if (b !== self && !b.nv && x > b.min[0] && x < b.max[0] && y > b.min[1] && y < b.max[1] && z > b.min[2] && z < b.max[2]) return true; return false; };
  const winPts = []; for (const d of map.decor) if (d.t === 'wins') for (const w of d.list) winPts.push(w);
  const nearWin = (x, y, z, r) => { for (const w of winPts) if (Math.abs(w[0] - x) < r && Math.abs(w[2] - z) < r && Math.abs(w[1] + 0.8 - y) < r + 0.6) return true; return false; };
  // ── 벽에 붙은 소품 (눈으로만 보이는 장식): 빗물관·실외기·전선관·벽등 / 서까래 / 깃발 ──
  if (!low && !isle) {
    const urban = theme === 'dock' || theme === 'station' || theme === 'city', WALLK = urban ? { con: 1, wall: 1, brick: 1, plaster: 1 } : town ? { sand: 1, sand2: 1, sandWall: 1 } : theme === 'castle' ? { stone: 1 } : {};
    let nProp = 0;
    for (const b of BOXES) {
      if (!WALLK[b.m] || b.nv || nProp > 320) continue;
      const [x0, yb, z0] = b.min, [x1, y1, z1] = b.max, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, y0 = Math.max(yb, groundAt(cx, cz)), fh = y1 - y0;
      if (fh < 3.2) continue;
      let sd = (Math.abs(Math.round(x0 * 17 + z0 * 71 + y1 * 29 + z1 * 3)) % 9949) + 7; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
      for (let f = 0; f < 4; f++) { // 옆면 넷: +x, -x, +z, -z
        const alongZ = f < 2, fw = alongZ ? z1 - z0 : x1 - x0;
        if (fw < 3.4) { R(); continue; }
        const n = f === 0 ? [1, 0, 0] : f === 1 ? [-1, 0, 0] : f === 2 ? [0, 0, 1] : [0, 0, -1];
        // 면 위의 점 (u = 면을 따라 간 거리, y = 높이, out = 벽에서 나온 거리) → 세계 좌표
        const at = (u, y, out) => (alongZ ? [(n[0] > 0 ? x1 : x0) + n[0] * out, y, z0 + u] : [x0 + u, y, (n[2] > 0 ? z1 : z0) + n[2] * out]);
        const free = (u, y) => { const p = at(u, y, 0.25); return !covered(p[0], p[1], p[2], b) && !nearWin(p[0], p[1], p[2], 1.5); };
        // 벽에 붙은 상자: u·y 가운데, 너비 w(면을 따라)·높이 h·두께 t
        const pbox = (k, u, y, w, h, t, out = 0) => { const a = at(u - w / 2, y - h / 2, out), c = at(u + w / 2, y + h / 2, out + t); mg.box(k, Math.min(a[0], c[0]), a[1], Math.min(a[2], c[2]), Math.max(a[0], c[0]), c[1], Math.max(a[2], c[2]), undefined, false); };
        const r = R(), RY = [-Math.PI / 2, Math.PI / 2, Math.PI, 0][f], hang = (set, name, u, y, out = 0, sc = 1, tint = null) => { const a = at(u, y, out); props.put(set, name, a[0], a[1], a[2], RY, sc, tint, 90); };
        if (urban) {
          if (r < 0.3) { // 빗물관: 지붕에서 바닥까지
            const u = 0.5 + R() * (fw - 1);
            if (free(u, y0 + 1.2) && free(u, y1 - 0.5)) { const m = Math.max(1, Math.round(fh)); for (let i = 0; i < m; i++) hang('street', 'pipe', u, y0 + (i * fh) / m, 0, [1, fh / m, 1]); nProp++; }
          } else if (r < 0.52 && fh > 3.6) { // 실외기
            const u = 0.9 + R() * (fw - 1.8), y = y0 + 2.75 + R() * Math.min(1.2, fh - 3.6);
            if (free(u, y) && free(u - 0.45, y) && free(u + 0.45, y)) { hang('street', 'acu', u, y - 0.35); pbox('pipe', u + 0.36, y - 0.95, 0.05, 1.2, 0.05, 0.02); nProp++; }
          } else if (r < 0.74) { // 전선관과 배전함
            const y = y0 + 2.45 + R() * 0.5, u0 = 0.4 + R() * fw * 0.2, u1 = fw - 0.4 - R() * fw * 0.2;
            if (u1 - u0 > 2 && free(u0, y) && free((u0 + u1) / 2, y) && free(u1, y)) { pbox('pipe', (u0 + u1) / 2, y, u1 - u0, 0.05, 0.05, 0.02); hang('street', 'jbox', u0 + 0.25, y - 0.5); for (let u = u0 + 1; u < u1; u += 1.6) pbox('steel', u, y, 0.07, 0.09, 0.07); nProp++; }
          } else if (r < 0.9 && T.night) { // 벽등 (밤 맵에서 빛남)
            const u = 0.8 + R() * (fw - 1.6), y = y0 + 3.0;
            if (free(u, y)) { hang('street', 'wlamp', u, y - 0.12); const p = at(u, y - 0.05, 0.2); halos.push([p[0], p[1], p[2], 1.9, 0xffe2b0]); nProp++; }
          }
        } else if (town) {
          if (r < 0.5) { // 지붕 서까래 끝이 벽 밖으로 삐져나옴
            const y = y1 - 0.42; let any = false;
            for (let u = 0.6; u < fw - 0.4; u += 1.15) if (free(u, y)) { hang('town', 'beam', u, y - 0.075); any = true; }
            if (any) nProp++;
          }
        } else if (theme === 'castle') {
          if (r < 0.24 && fh > 4.6) { // 성벽에 건 깃발
            const u = 1 + R() * (fw - 2), top = Math.min(y1 - 0.5, y0 + 6.2);
            if (free(u, top - 0.3) && free(u, top - 2.2)) { hang('town', 'banner', u, top, 0, 1, R() < 0.5 ? 0xa8323a : 0x2f5f9a); nProp++; }
          }
        }
      }
    }
  }
  // ── 건물 테두리 (전작에 없던 것): 높은 벽 위에 처마 돌림띠 + 그 아래 가는 띠, 땅에 닿는 벽 밑에 걸레받이 — 눈으로만 보이는 장식이라 맞음 판정은 그대로 ──
  if (!low) {
    const TRIM = town ? { sand: 'trimSand', sand2: 'trimSand', sandWall: 'trimSand', plaster: 'trimSand' } : theme === 'castle' ? { stone: 'trimStone' } : { con: 'trimCon', wall: 'trimCon', plaster: 'trimCon', brick: 'trimStone', metal: 'trimDark' };
    let nT = 0;
    for (const b of BOXES) {
      const k = TRIM[b.m];
      if (!k || b.nv || nT > 900) continue;
      const [x0, yb, z0] = b.min, [x1, y1, z1] = b.max, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, gy = groundAt(cx, cz);
      if (Math.min(x1 - x0, z1 - z0) < 0.12 || Math.max(x1 - x0, z1 - z0) < 0.8) continue;
      if (y1 - gy >= 2.4 && !covered(cx, y1 + 0.08, cz, b)) {                                   // 처마 돌림띠
        const o = 0.07; mg.box(k, x0 - o, y1 - 0.06, z0 - o, x1 + o, y1 + 0.12, z1 + o); nT++;
        if (y1 - yb >= 0.75) { const o2 = 0.035; mg.box(k, x0 - o2, y1 - 0.44, z0 - o2, x1 + o2, y1 - 0.34, z1 + o2); nT++; }
      }
      if (yb <= gy + 0.08 && y1 - yb >= 1.2) { const o = 0.035; mg.box(k, x0 - o, Math.max(yb, gy - 0.05), z0 - o, x1 + o, gy + 0.28, z1 + o, null, false); nT++; } // 걸레받이
    }
  }
  // ── 벽 밑 잡동사니 (눈으로만 보이는 낮은 소품): 마을은 항아리·자루·돌, 도시 맵은 고깔·타이어·쓰레기 봉투·팔레트, 성은 건초·통·돌 ──
  if (!low && !isle) {
    const urban = theme === 'dock' || theme === 'station' || theme === 'city', WK = urban ? { con: 1, wall: 1, brick: 1, plaster: 1, metal: 1 } : town ? { sand: 1, sand2: 1, sandWall: 1 } : theme === 'castle' ? { stone: 1, plank: 1, barnRed: 1 } : {};
    let nC = 0;
    for (const b of BOXES) {
      if (!WK[b.m] || b.nv || nC > 260) continue;
      const [x0, yb, z0] = b.min, [x1, y1, z1] = b.max, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, gy = groundAt(cx, cz);
      if (yb > gy + 0.3 || y1 - gy < 1.6) continue;
      let sd = (Math.abs(Math.round(x0 * 23 + z0 * 41 + y1 * 7 + z1 * 13)) % 9967) + 3; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
      for (let f = 0; f < 4; f++) {
        const alongZ = f < 2, fw = alongZ ? z1 - z0 : x1 - x0;
        if (fw < 2.6 || R() > 0.42) continue;
        const n = f === 0 ? [1, 0, 0] : f === 1 ? [-1, 0, 0] : f === 2 ? [0, 0, 1] : [0, 0, -1];
        const u = 0.7 + R() * (fw - 1.4), out = 0.32 + R() * 0.22;
        const x = alongZ ? (n[0] > 0 ? x1 : x0) + n[0] * out : x0 + u, z = alongZ ? z0 + u : (n[2] > 0 ? z1 : z0) + n[2] * out, y = groundAt(x, z), ry = R() * 6.28;
        if (covered(x, y + 0.2, z, b) || covered(x + n[0] * 0.3, y + 0.2, z + n[2] * 0.3, b) || Math.abs(y - gy) > 0.3) continue;
        const r = R();
        const lay = (set, name, dx, dz, a, sc = 1, tint = null) => props.put(set, name, x + dx, y, z + dz, a, sc, tint, 80), side = (i, w) => (alongZ ? [0, i * w] : [i * w, 0]);
        if (town) {
          if (r < 0.4) for (let i = 0; i < 1 + (R() * 3 | 0); i++) lay('town', R() < 0.3 ? 'plant' : 'pot', ...side(i, 0.55), R() * 6.28, 0.8 + R() * 0.4);
          else if (r < 0.7) for (let i = 0; i < 2; i++) lay('town', 'sack', ...side(i, 0.5), ry + i);
          else lay('stone', 'peb', 0, 0, ry, 0.7 + R() * 0.5, 0xf0dfc0);
        } else if (urban) {
          if (r < 0.28) lay('yard', 'cone', 0, 0, ry); else if (r < 0.46) lay('civic', 'tyres', 0, 0, ry, 1); else if (r < 0.66) lay('civic', 'bags', 0, 0, ry, 1); else if (r < 0.8) lay('civic', 'bin', 0, 0, [-Math.PI / 2, Math.PI / 2, Math.PI, 0][f], 1); else lay('yard', 'pallet', n[0] * 0.3, n[2] * 0.3, alongZ ? Math.PI / 2 : 0, 1);
        } else if (theme === 'castle') {
          if (r < 0.35) lay('town', 'hay', n[0] * 0.15, n[2] * 0.15, ry, 0.42); else if (r < 0.65) lay('yard', 'drum', 0, 0, ry, 0.78, [0x7a4a2c, 0x39556b, 0x8a3b2f][nC % 3]); else lay('stone', 'peb', 0, 0, ry, 0.8 + R() * 0.6);
        }
        nC++;
      }
    }
  }
  // ── 덧붙이는 무늬: 벽의 얼룩·금·벗겨진 자리·표지, 바닥의 기름 얼룩·맨홀·금 (화질 '낮음'은 뺌). 전부 한 덩어리로 그림 ──
  if (!low) {
    const dP = [], dN = [], dU = [], dC = [];
    const put = (kind, c, ax, ay, n, w, h, tint) => { // c 가운데, ax 오른쪽·ay 위쪽 방향, n 바깥 방향
      const u0 = (kind % 4) / 4 + 0.008, u1 = u0 + 0.234, v1 = 1 - (kind >> 2) / 4 - 0.008, v0 = v1 - 0.234;
      const P = [[-1, -1, u0, v0], [1, -1, u1, v0], [1, 1, u1, v1], [-1, 1, u0, v1]].map(([a, b2, u, v]) => [c[0] + ax[0] * a * w / 2 + ay[0] * b2 * h / 2 + n[0] * 0.014, c[1] + ax[1] * a * w / 2 + ay[1] * b2 * h / 2 + n[1] * 0.014, c[2] + ax[2] * a * w / 2 + ay[2] * b2 * h / 2 + n[2] * 0.014, u, v]);
      for (const i of [0, 1, 2, 0, 2, 3]) { dP.push(P[i][0], P[i][1], P[i][2]); dN.push(n[0], n[1], n[2]); dU.push(P[i][3], P[i][4]); dC.push(tint[0], tint[1], tint[2]); }
    };
    const W1 = [1, 1, 1], posters = theme === 'station' || theme === 'city' || isle;
    let nWall = 0;
    for (const b of BOXES) {
      const kinds = DECAL_ON[b.m];
      if (!kinds || b.nv || nWall > 820) continue;
      const [x0, yb, z0] = b.min, [x1, y1, z1] = b.max, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, y0 = Math.max(yb, groundAt(cx, cz) + 0.04), fh = y1 - y0;
      if (fh < 1.9) continue;
      let sd = (Math.abs(Math.round(x0 * 31 + z0 * 57 + y1 * 13 + x1 * 7)) % 9973) + 1; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
      const box = b.m[0] === 'c' && b.m.length === 2 || b.m === 'truckBox';
      for (let f = 0; f < 4; f++) { // 옆면 넷: +x, -x, +z, -z
        const alongZ = f < 2, fw = alongZ ? z1 - z0 : x1 - x0;
        if (fw < 2.2) continue;
        const n = f === 0 ? [1, 0, 0] : f === 1 ? [-1, 0, 0] : f === 2 ? [0, 0, 1] : [0, 0, -1], ax = [n[2], 0, -n[0]], fx0 = f === 0 ? x1 : f === 1 ? x0 : 0, fz0 = f === 2 ? z1 : f === 3 ? z0 : 0;
        let cnt = box ? (fw > 5 ? 1 : 0) : Math.min(3, Math.floor((fw * fh) / 15 + R() * 0.9));
        for (let k = 0; k < cnt; k++) {
          let kind = kinds[Math.floor(R() * kinds.length)];
          if (kind === 8 && !posters) kind = 4;
          const D = DECALS[kind]; let sc = 0.8 + R() * 0.45, w = D[0] * sc, h = D[1] * sc;
          if (w > fw - 0.35 || h > fh - 0.15) { sc = Math.min((fw - 0.35) / D[0], (fh - 0.15) / D[1]); if (sc < 0.6) continue; w = D[0] * sc; h = D[1] * sc; }
          const u = w / 2 + 0.17 + R() * Math.max(0, fw - w - 0.34);
          let y;
          if (box) y = y1 - h / 2 - 0.42;
          else if (D[2] === 1) y = y1 - h / 2 - 0.01;
          else if (D[2] === 2) y = y0 + h / 2;
          else if (kind >= 8 && kind <= 10) y = Math.min(y1 - h / 2 - 0.1, y0 + (kind === 10 ? 2.1 : 1.5) + R() * 0.5);
          else if (kind === 11) y = Math.min(y1 - h / 2 - 0.2, y0 + 2.6 + R() * 1.2);
          else y = y0 + h / 2 + 0.1 + R() * Math.max(0, fh - h - 0.2);
          if (y - h / 2 < y0 - 0.001) continue;
          const c = alongZ ? [fx0, y, n[0] > 0 ? z1 - u : z0 + u] : [n[2] > 0 ? x0 + u : x1 - u, y, fz0];
          if (box) { const uu = fw - w / 2 - 0.5; if (alongZ) c[2] = n[0] > 0 ? z1 - uu : z0 + uu; else c[0] = n[2] > 0 ? x0 + uu : x1 - uu; }
          let bad = false;
          for (const [a, b2] of [[0, 0], [-1, -1], [1, -1], [1, 1], [-1, 1]]) if (covered(c[0] + ax[0] * a * w * 0.46 + n[0] * 0.06, c[1] + b2 * h * 0.46, c[2] + ax[2] * a * w * 0.46 + n[2] * 0.06, b)) { bad = true; break; }
          if (bad || nearWin(c[0], c[1], c[2], Math.max(w, h) * 0.5 + 0.9)) continue;
          put(kind, c, ax, [0, 1, 0], n, w, h, W1); nWall++;
        }
      }
    }
    if (!isle) { // 바닥
      let sd = 4711 + MAP * 97; const R = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
      const gk = theme === 'town' ? [15, 15, 15, 14, 14] : theme === 'castle' ? [15, 15, 15, 15] : [12, 12, 14, 14, 14, 13];
      const tints = theme === 'town' ? [[0.78, 0.66, 0.46], [0.62, 0.5, 0.34], [0.5, 0.42, 0.3]] : theme === 'castle' ? [[0.8, 0.62, 0.2], [0.66, 0.4, 0.16], [0.55, 0.6, 0.24]] : [[0.72, 0.72, 0.7]];
      let want = Math.round((hx * hz * 4) / 210), holes = 0;
      for (let tries = 0; tries < want * 5 && want > 0; tries++) {
        const kind = gk[Math.floor(R() * gk.length)], D = DECALS[kind], sc = 0.75 + R() * 0.6, w = D[0] * sc, x = (R() * 2 - 1) * (hx - 3), z = (R() * 2 - 1) * (hz - 3), rot = kind === 13 ? 0 : R() * 6.283;
        if (kind === 13 && ++holes > 5) continue;
        const gy = groundAt(x, z), q = w * 0.5;
        if (gy < waterAt(x, z) + 0.05) continue;
        let bad = false;
        for (const [a, b2] of [[0, 0], [-q, -q], [q, -q], [q, q], [-q, q]]) if (Math.abs(groundAt(x + a, z + b2) - gy) > 0.03 || covered(x + a, gy + 0.3, z + b2, null)) { bad = true; break; }
        if (bad) continue;
        const cs = Math.cos(rot), sn = Math.sin(rot);
        put(kind, [x, gy + 0.012, z], [cs, 0, sn], [sn, 0, -cs], [0, 1, 0], w, w, kind === 15 ? tints[Math.floor(R() * tints.length)] : kind === 14 ? [0.5, 0.5, 0.5] : W1);
        want--;
      }
    }
    if (dP.length) {
      const dg = new THREE.BufferGeometry();
      dg.setAttribute('position', new THREE.Float32BufferAttribute(dP, 3)); dg.setAttribute('normal', new THREE.Float32BufferAttribute(dN, 3)); dg.setAttribute('uv', new THREE.Float32BufferAttribute(dU, 2)); dg.setAttribute('color', new THREE.Float32BufferAttribute(dC, 3));
      const dm = new THREE.Mesh(dg, new THREE.MeshLambertMaterial({ map: decalTex(), transparent: true, depthWrite: false, vertexColors: true, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }));
      dm.receiveShadow = shadows; dm.renderOrder = 2; group.add(dm);
    }
  }
  const refl = (m, r) => { // 하늘이 비치는 재질 (물리 기반이면 금속성·매끈함으로)
    if (!envTex) return m;
    if (m.isMeshStandardMaterial) { m.metalness = Math.min(0.85, 0.15 + r * 1.4); m.roughness = Math.max(0.1, 0.55 - r * 0.6); m.envMapIntensity = 1; }
    else { m.envMap = envTex; m.combine = THREE.MixOperation; m.reflectivity = r; }
    return m;
  };
  const mats = { // 상자로 그리는 것 가운데 질감 표(MATS)에 없는 것
    glassPane: refl(new THREE.MeshLambertMaterial({ color: 0x9fd0e6, transparent: true, opacity: 0.38 }), 0.55),
    trimSand: tmat('concrete', { color: 0xe6d8bc }, 4), trimCon: tmat('concrete', { color: 0x8a8d92 }, 4), trimStone: tmat('stone', { color: 0xbab1a2 }, 4), trimDark: tmat('metal', { color: 0x4a4f57 }, 4),
    dark: lam({ color: 0x2a2e34 }), steel: refl(lam({ color: 0x6d7680 }), 0.22), sandCap: lam({ color: 0xc9ac80 }), winDark: lam({ color: 0x241c16 }), stoneCol: lam({ color: 0x9a948a }), pipe: lam({ color: 0x4a5058 }), wire: lam({ color: 0x1c2026 }),
    roofTile: tmat('shingle', { color: 0xc0603a, side: THREE.DoubleSide }), roofSlate: tmat('shingle', { color: 0x5d6b78, side: THREE.DoubleSide }), gableEnd: new THREE.MeshLambertMaterial({ color: 0x8a7458, side: THREE.DoubleSide }),
    rugA: lam({ color: 0x9c2f2a }),
  };
  const noShadow = new Set(['glassPane', 'rugA', 'wire']);
  const FRONT = new Set(['stone', 'wood', 'barrier', 'metalStep', 'metal', 'sandCap', 'brick', 'car', 'fence']); // 다른 재질과 같은 자리에 겹친 면에서 앞에 보일 재질 (벽에 줄무늬가 번쩍이던 것 막기)
  for (const k of mg.by.keys()) {
    const md = MATS[k];
    const mat = mats[k] || tmat(md ? md.tex : 'concrete', { color: md ? md.color : 0xffffff });
    if (FRONT.has(k)) { mat.polygonOffset = true; mat.polygonOffsetFactor = -0.5; mat.polygonOffsetUnits = -2; }
    const mesh = mg.build(k, mat, shadows);
    if (noShadow.has(k)) mesh.castShadow = false;
    group.add(mesh);
  }

  // 불빛 둘레의 빛무리 (한 덩어리)
  const scaleU = { value: 300 };
  if (halos.length && !low) {
    const hg = new THREE.BufferGeometry(), hp = [], hc = [], hs = [], k = opt.hdr ? 1 : 0.5;
    for (const [x, y, z, sz, hex] of halos) { C.setHex(hex); hp.push(x, y, z); hc.push(C.r * k, C.g * k, C.b * k); hs.push(sz); }
    hg.setAttribute('position', new THREE.Float32BufferAttribute(hp, 3)); hg.setAttribute('color', new THREE.Float32BufferAttribute(hc, 3)); hg.setAttribute('size', new THREE.Float32BufferAttribute(hs, 1));
    const hm = new THREE.Points(hg, new THREE.ShaderMaterial({ vertexShader: HALO_VS, fragmentShader: HALO_FS, uniforms: { uScale: scaleU }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    hm.frustumCulled = false; hm.renderOrder = 4; group.add(hm);
  }
  // 떠다니는 먼지·꽃가루 (화질 '낮음'과 안개 낀 날은 뺌)
  let motes = null;
  const MOTE = { town: [0xffe9c4, 0.34, 0.036, [0.3, 0.02, 0.12]], dock: [0xeaf2ff, 0.2, 0.03, [0.35, 0.01, -0.1]], station: [0xffc48a, 0.4, 0.036, [0.25, 0.03, 0.1]], castle: [0xf0f4b0, 0.36, 0.042, [0.3, -0.12, 0.12]], city: [0xffe2b0, 0.2, 0.032, [0.2, 0.02, 0.05]], isle: [0xfdfde8, 0.28, 0.04, [0.4, -0.05, 0.15]] }[theme];
  if (MOTE && !low && !(isle && opt.mood === 2)) {
    const N = 120, mp = new Float32Array(N * 3);
    for (let i = 0; i < N; i++) { mp[i * 3] = rnd() * 32; mp[i * 3 + 1] = rnd() * 32; mp[i * 3 + 2] = rnd() * 32; }
    const mgeo = new THREE.BufferGeometry(); mgeo.setAttribute('position', new THREE.BufferAttribute(mp, 3));
    motes = new THREE.Points(mgeo, new THREE.ShaderMaterial({ vertexShader: MOTE_VS, fragmentShader: MOTE_FS, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
      uniforms: { uTime: { value: 0 }, uVel: { value: new THREE.Vector3(...MOTE[3]) }, uSize: { value: MOTE[2] }, uScale: scaleU, uCol: { value: col3(isle && opt.mood === 1 ? 0xffc48a : MOTE[0]) }, uAlpha: { value: MOTE[1] * (opt.lin ? 0.7 : 1) } } }));
    motes.frustumCulled = false; motes.renderOrder = 3; group.add(motes);
  }

  // 바닥 페인트와 표지
  const paint = new THREE.MeshBasicMaterial({ color: 0xe8c33a, transparent: true, opacity: 0.75, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 });
  const white = new THREE.MeshBasicMaterial({ color: 0xe9e9e4, transparent: true, opacity: 0.6, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 });
  const line = (x0, z0, x1, z1, mat = paint) => flat(new THREE.Mesh(new THREE.PlaneGeometry(Math.abs(x1 - x0) || 0.18, Math.abs(z1 - z0) || 0.18), mat), (x0 + x1) / 2, (z0 + z1) / 2);
  let waterMat = null;
  const wallSign = (text, w, h, x, y, z, ry, o) => { const m = textPlane(text, w, h, o); m.position.set(x, y, z); m.rotation.y = ry; group.add(m); };
  for (const d of map.decor) {
    if (d.t === 'slab') (map.hm ? slabOn : slab)(d.tex, d.x0, d.z0, d.x1, d.z1, d.tile || 4, d.color === undefined ? 0xffffff : d.color, map.hm ? (d.y || 0.012) - 0.012 : d.y || 0.012, d.any);
    else if (d.t === 'line') { const m = d.white ? white : paint, ly = (d.y === undefined ? groundAt((d.x0 + d.x1) / 2, (d.z0 + d.z1) / 2) : d.y) + 0.02; if (d.wide) flat(new THREE.Mesh(new THREE.PlaneGeometry(Math.abs(d.x1 - d.x0), Math.abs(d.z1 - d.z0)), m), (d.x0 + d.x1) / 2, (d.z0 + d.z1) / 2, 0, ly); else line(d.x0, d.z0, d.x1, d.z1, m).position.y = ly; }
    else if (d.t === 'water') { waterMat = waterMat || waterMatOf(theme === 'castle' ? 0x2f6b72 : 0x2f7f9c, 0.8, 0.75); const m = new THREE.Mesh(new THREE.PlaneGeometry(d.x1 - d.x0, d.z1 - d.z0), waterMat); m.renderOrder = 1; flat(m, (d.x0 + d.x1) / 2, (d.z0 + d.z1) / 2, 0, d.y); }
    else if (d.t === 'floorText') flat(textPlane(d.text, d.size || 4, d.size || 4, { color: d.color || '#f0c53a', size: 0.9 }), d.x - 6, d.z, -Math.PI / 2, groundAt(d.x - 6, d.z) + 0.04);
    else if (d.t === 'sign') wallSign(d.text, d.w, d.h, d.x, d.y, d.z, d.ry, { bg: d.bg, border: d.border, color: d.color, size: d.size });
  }

  // 팀 진영 바닥 색 (생존전에는 없음): 바닥 밝기에 비례해 팀 색이 엷게 감돌게 하고(그늘에서만 진해 보이지 않게 곱하기로 섞음), 안쪽 경계에 또렷한 띠를 두름
  const zoneK = opt.lin ? 0.3 : 0.014;
  const zones = [0, 1].map((t) => {
    const w = 8, x0 = t ? hx - w : -hx, xe = t ? x0 : x0 + w;
    const z = new THREE.Mesh(new THREE.PlaneGeometry(0.28, hz * 2), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: opt.lin ? 0.3 : 0.55, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 }));
    flat(z, xe, 0, 0, 0.02);
    const fill = new THREE.Mesh(new THREE.PlaneGeometry(w, hz * 2), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, depthWrite: false, fog: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.DstColorFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, polygonOffset: true, polygonOffsetFactor: -1 }));
    fill.position.set(x0 + w / 2 - xe, 0, 0); z.add(fill); z.userData.fill = fill;
    z.visible = !isle;
    return z;
  });
  const setZoneColors = (a, b) => { [a, b].forEach((hex, i) => { zones[i].material.color.setHex(hex); zones[i].userData.fill.material.color.setHex(hex).multiplyScalar(zoneK); }); };

  // 풀: 카메라 둘레에만 심고, 움직이면 다시 심는다 (색은 땅 색을 따라감)
  let grass = null;
  const GR = 30, GC = TEXC.q === 'high' ? 0.86 : 1.15, GMAX = 4200, grassC = new THREE.Vector3(1e9, 0, 0);
  const gPads = isle ? (map.decor.find((d) => d.t === 'roads') || { pads: [] }).pads : [];
  // 풀밭 경기장(옛 성): 0.5m 칸마다 상자·길·물이 덮었는지 적어 두고, 빈 풀밭에만 심음
  const arenaGrass = !isle && T.floor === 'grassFloor' && !opt.lowFar && !low;
  let gOcc = null, gNx = 0, gNz = 0;
  if (arenaGrass) {
    const RS = 0.5; gNx = Math.ceil((hx * 2) / RS); gNz = Math.ceil((hz * 2) / RS); gOcc = new Uint8Array(gNx * gNz);
    const mark = (x0, z0, x1, z1) => { for (let j = Math.max(0, Math.floor((z0 + hz) / RS)); j <= Math.min(gNz - 1, Math.floor((z1 + hz) / RS)); j++) for (let i = Math.max(0, Math.floor((x0 + hx) / RS)); i <= Math.min(gNx - 1, Math.floor((x1 + hx) / RS)); i++) gOcc[j * gNx + i] = 1; };
    for (const b of BOXES) { const cx = (b.min[0] + b.max[0]) / 2, cz = (b.min[2] + b.max[2]) / 2; if (b.min[1] < groundAt(cx, cz) + 0.6) mark(b.min[0] - 0.25, b.min[2] - 0.25, b.max[0] + 0.25, b.max[2] + 0.25); }
    for (const d of map.decor) if ((d.t === 'slab' && d.tex !== 'grassFloor') || d.t === 'water') mark(d.x0 - 0.2, d.z0 - 0.2, d.x1 + 0.2, d.z1 + 0.2);
  }
  if (((isle && splatPix) || arenaGrass) && !opt.lowFar) {
    props.dyn('nature', 'tuft', GMAX, (im) => { im.castShadow = false; grass = im; grassC.set(1e9, 0, 0); });
  }
  const gAvg = arenaGrass ? (() => { const c = document.createElement('canvas'); c.width = c.height = 1; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(getTex('grassFloor').image, 0, 0, 1, 1); return x.getImageData(0, 0, 1, 1).data; })() : null; // 풀밭 바닥 그림의 평균 색
  const plantGrass = (cam) => {
    grassC.set(cam.x, 0, cam.z);
    const hm = map.hm || { hx, hz }, i0 = Math.floor((cam.x - GR) / GC), i1 = Math.floor((cam.x + GR) / GC), j0 = Math.floor((cam.z - GR) / GC), j1 = Math.floor((cam.z + GR) / GC);
    let n = 0;
    const near = gPads.filter((p) => Math.hypot(p[0] - cam.x, p[1] - cam.z) < p[2] + GR + 4);
    for (let j = j0; j <= j1 && n < GMAX; j++) for (let i = i0; i <= i1 && n < GMAX; i++) {
      let h = (i * 374761393 + j * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; const r1 = ((h >>> 8) & 1023) / 1023, r2 = ((h >>> 18) & 1023) / 1023;
      const x = (i + r1) * GC, z = (j + r2) * GC, d = Math.hypot(x - cam.x, z - cam.z);
      if (d > GR) continue;
      let inPad = false; for (const p of near) if (Math.hypot(p[0] - x, p[1] - z) < p[2] + 3) { inPad = true; break; }
      if (inPad) continue;
      let r, g, b;
      if (gOcc) { // 경기장 풀밭: 덮인 칸·물가(낮은 곳)·담장 밖은 건너뜀
        const gi = Math.floor((x + hx) / 0.5), gj = Math.floor((z + hz) / 0.5);
        if (gi < 1 || gj < 1 || gi >= gNx - 1 || gj >= gNz - 1 || gOcc[gj * gNx + gi] || groundAt(x, z) < -0.25) continue;
        r = gAvg[0] * (1 + r1 * 0.14); g = gAvg[1] * (1.02 + r2 * 0.1); b = gAvg[2];
      } else {
        const px = Math.floor(((x + hm.hx) / (hm.hx * 2)) * splatN), py = Math.floor(((hm.hz - z) / (hm.hz * 2)) * splatN);
        if (px < 0 || py < 0 || px >= splatN || py >= splatN) continue;
        const o = (py * splatN + px) * 4; r = splatPix[o]; g = splatPix[o + 1]; b = splatPix[o + 2];
        if (g < r + 14 || g < b + 34) continue; // 풀밭이 아니면 건너뜀
      }
      const s = (gOcc ? 0.55 + r1 * 0.55 : 0.8 + r1 * 0.8) * Math.min(1, (GR - d) / 9);
      Q.setFromAxisAngle(UP, r2 * 6.28); V.set(x, groundAt(x, z) - 0.03, z); Sc.set(s, s, s); M.compose(V, Q, Sc); grass.setMatrixAt(n, M);
      C.setRGB((r / 255) * (0.9 + r1 * 0.16), (g / 255) * (0.92 + r2 * 0.16), (b / 255) * 0.9, THREE.SRGBColorSpace); C.r = Math.min(2.2, C.r / 0.197); C.g = Math.min(2.2, C.g / 0.36); C.b = Math.min(2.2, C.b / 0.065); grass.setColorAt(n, C); // 땅 색에 맞춤 (풀 그림의 평균 색으로 나눔)
      n++;
    }
    grass.count = n; grass.instanceMatrix.needsUpdate = true; if (grass.instanceColor) grass.instanceColor.needsUpdate = true;
  };
  props.commit();
  // 매 프레임: 하늘과 해는 카메라를 따라가고, 큰 맵에서는 그림자 영역도 따라간다
  const shC = new THREE.Vector3(1e9, 0, 0), V2 = new THREE.Vector2();
  let wt = 0;
  const update = (cam, dt, zoom = 1) => { // zoom: 조준경 화면각 비율 (1 = 기본, 작을수록 확대)
    sky.position.copy(cam); skyMat.uniforms.uTime.value += dt; WIND.value += dt;
    for (const r of spinners) r.g.rotation.z += dt * r.v;
    if (grass && (Math.abs(cam.x - grassC.x) > 4 || Math.abs(cam.z - grassC.z) > 4)) plantGrass(cam);
    props.update(cam, zoom);
    wt += dt; for (const m of waters) m.uniforms.uTime.value = wt;
    if (motes) motes.material.uniforms.uTime.value = wt;
    scaleU.value = ((opt.viewH && opt.viewH()) || renderer.getDrawingBufferSize(V2).y) * 0.5;
    if (follow && shadows && (Math.abs(cam.x - shC.x) > 14 || Math.abs(cam.z - shC.z) > 14)) {
      const step = 4; shC.set(Math.round(cam.x / step) * step, 0, Math.round(cam.z / step) * step);
      const gy = groundAt(shC.x, shC.z);
      sun.target.position.set(shC.x, gy, shC.z); sun.position.copy(sunDir).multiplyScalar(sunDist).add(sun.target.position);
      sun.target.updateMatrixWorld(); sun.updateMatrixWorld();
      renderer.shadowMap.needsUpdate = true;
    }
  };
  if (shadows) renderer.shadowMap.needsUpdate = true;
  const dispose = () => { // 맵을 바꿀 때 이전 맵 정리
    scene.remove(group); props.dispose();
    const keep = new Set([...Object.values(TEXC.map), ...Object.values(TEXC.nrm)]);
    group.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) { if (o.material.map && !keep.has(o.material.map)) o.material.map.dispose(); o.material.dispose(); } });
    for (const t of owned) t.dispose();
  };
  return { group, zones, setZoneColors, sun, hemi, ready: props.ready, dispose, update, splat, far: isle ? 1700 : 520, mood: opt.mood || 0, grade: T.grade || null, night: !!T.night, theme: T, tkey: theme };
}

// 캐릭터 발밑 그림자
let blobTex = null;
export function blobShadow() {
  blobTex = blobTex || canvasTex(64, (g, s) => { const rg = g.createRadialGradient(32, 32, 2, 32, 32, 30); rg.addColorStop(0, 'rgba(0,0,0,.62)'); rg.addColorStop(0.6, 'rgba(0,0,0,.3)'); rg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = rg; g.fillRect(0, 0, s, s); }, false);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.5), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.y = 0.03;
  return m;
}
export { SITES };
