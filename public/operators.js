// SQUAD CLASH 2 — 요원 스킨: 로봇 몸의 장갑 색(그림) + 뼈대에 붙는 갑옷·투구·등짐·망토 (assets/ops/<요원>.glb, tools/blender/ops.py 로 만듦)
// 네온 뱅가드 · 크림슨 사무라이 · 인페르노 리액터 · 보이드 리퍼
import * as THREE from './engine/three.module.js';
import { SW, SH } from './paint.js';
import { wearGear } from './robot.js';
import { OPS } from './shared.js';

const DW = 0.95, DH = 1.9, HW = DW / 2;
// 요원별 색: 몸 장갑, 어두운 끝(손·발), 빛, 띠
const PAL = {
  vanguard: { suit: '#55687b', dark: '#26323f', glow: '#19e0ff', trim: '#8ea2b5' },
  samurai: { suit: '#7a1a26', dark: '#211719', glow: '#ff3048', trim: '#c99a3a' },
  reactor: { suit: '#6b4a30', dark: '#2c221c', glow: '#ff7a1a', trim: '#c25a1c' },
  reaper: { suit: '#3a2b58', dark: '#1b1526', glow: '#b07aff', trim: '#7e72a1' },
};

// ── 몸 장갑 색 (앞·뒤 두 장) ──
export function opDraw(g, id) {
  const P = PAL[id]; if (!P) return;
  const X = (x) => (1 - (x + HW) / DW) * SW, Y = (y) => (1 - y / DH) * SH;
  for (const side of [0, 1]) {
    g.save(); g.beginPath(); g.rect(side * SW, 0, SW, SH); g.clip(); g.translate(side * SW, 0);
    const box = (x0, y0, x1, y1, c) => { g.fillStyle = c; g.fillRect(Math.min(X(x0), X(x1)), Y(y1), Math.abs(X(x1) - X(x0)), Y(y0) - Y(y1)); };
    box(-0.48, 0, 0.48, 1.9, P.suit);
    box(-0.25, 0, 0.25, 0.092, P.dark); // 신발
    for (const sx of [-1, 1]) { box(sx * 0.239, 0.7, sx * 0.48, 0.885, P.dark); box(sx * 0.239, 0.9, sx * 0.48, 0.908, P.trim); } // 손 · 손목 띠
    box(-0.21, 1.44, 0.21, 1.82, P.dark);
    g.restore();
  }
}

// ── 빛나는 재질: 요원마다 하나씩 같이 써서 한꺼번에 숨 쉬듯 밝아졌다 어두워짐 ──
const MATS = {};
function mats(id) {
  if (MATS[id]) return MATS[id];
  const base = new THREE.Color(PAL[id].glow), hotBase = base.clone().lerp(new THREE.Color('#ffffff'), 0.55);
  return (MATS[id] = { glow: new THREE.MeshBasicMaterial({ color: base.clone() }), hot: new THREE.MeshBasicMaterial({ color: hotBase.clone() }), base, hotBase });
}
export function tickOps(t) {
  for (const id in MATS) {
    const M = MATS[id], k = 0.78 + Math.sin(t * 3.1 + id.length) * 0.22;
    M.glow.color.copy(M.base).multiplyScalar(0.8 + k * 0.45);
    M.hot.color.copy(M.hotBase).multiplyScalar(0.85 + k * 0.3);
  }
}
export function dressOp(rig, op) { // rig: robot.js 의 buildRobot 이 돌려준 몸
  const id = OPS[op] && OPS[op].id;
  if (PAL[id]) wearGear(rig, id, mats(id));
}
