// SQUAD CLASH 2 — 게임 소품: Blender 로 만든 모델을 하나씩 세움. assets/props/gear.glb = 폭탄 · 수류탄 · 조끼 · 구급 상자 · 탄피, ride.glb = 버기카 · 낙하산 · 보급 상자
import * as THREE from './engine/three.module.js';
import { loadSet, solidMat } from './props.js';
import { gunEnv } from './guns.js';

const RIDE = new Set(['buggy', 'bwh', 'chute', 'supc']), SETS = {};
let Q = 'high';
export function setGearQuality(q) { Q = q; } // 불러오기 전에 정함
function load(id) { return SETS[id] = SETS[id] || loadSet(id).then((S) => { if (S) S.solid = S.solid || solidMat(S, { quality: Q, env: gunEnv(), glow: 1.6 }); else SETS[id] = null; return S; }); }
const one = new THREE.Matrix4(), col = new THREE.Color();
function part(S, geo, tint) { const im = new THREE.InstancedMesh(geo, S.solid, 1); im.setMatrixAt(0, one); if (tint !== null) im.setColorAt(0, col.setHex(tint)); im.computeBoundingSphere(); return im; }
// 이름으로 하나 만듦. tint = 도장면 색, near = 이 거리(m)까지 자세한 모델. 모델이 아직 안 왔으면 오는 대로 채움
export function gear(name, tint = null, near = 14) {
  const g = new THREE.Group();
  load(RIDE.has(name) ? 'ride' : 'gear').then((S) => {
    if (!S || !S.geo[name] || g.userData.gone) return;
    const lo = S.geo[name + '@lo'], fa = S.geo[name + '@far'], L = new THREE.LOD(); L.addLevel(part(S, Q === 'low' && lo ? lo : S.geo[name], tint), 0); if (lo && Q !== 'low') L.addLevel(part(S, lo, tint), near); if (fa) L.addLevel(part(S, fa, tint), near * 3.5);
    g.add(L);
  });
  return g;
}
export function dropGear(g) { g.traverse((o) => { o.userData.gone = true; if (o.isInstancedMesh) o.dispose(); }); } // 치울 때 (모양과 재질은 함께 쓰므로 남겨 둠)
