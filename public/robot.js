// SQUAD CLASH 2 — 휴머노이드 로봇 몸 (RX-8 병사형)
// Blender 로 만든 assets/robot.glb (부위·재질별 메시, 서 있는 기본 자세 + 구운 텍스처 한 벌)를 불러와 뼈(THREE.Bone) 하나에 부위 하나씩 붙인 SkinnedMesh 로 만든다.
// 뼈 이름·자리는 전작 avatar.js 의 뼈대(hips → spine → head·arms → 팔 토막, hips → thigh → knee)와 같고, 손목·손가락 마디 뼈가 더 있어 총마다 다르게 쥔다.
// 흰 장갑에는 그림(paint.js 의 256×256 앞·뒤 그림)이 입혀지고 그 위에 구운 홈·글자·음영이 곱해진다. 빛나는 줄은 팀 색, 뼈대·관절은 흑연색 금속, 바이저는 검은 유리.
// 가까이는 4만 삼각형, 17m 넘게 멀어지면 가벼운 모델로 바뀐다 (LOD). 로봇 하나 = 그리기 4번.
import * as THREE from './engine/three.module.js';
import { GLTFLoader } from './engine/addons/loaders/GLTFLoader.js';
import { sturdy } from './retry.js';
import { MeshoptDecoder } from './engine/addons/libs/meshopt_decoder.module.js';
import { dollUV } from './paint.js';
import { gunEnv } from './guns.js';

// 관절 치수 (m): 위팔 0.30, 팔꿈치 → 손목 0.295, 허벅지·정강이 0.38, 어깨 ±0.235 (팔 묶음 기준 높이 +0.06), 엉덩이 ±0.105
export const RB = { UA: 0.3, FA: 0.295, TH: 0.38, SHIN: 0.38, SHO_X: 0.235, SHO_Y: 0.06, LEG_X: 0.105 };
const BONES = ['hips', 'spine', 'head', 'arms', 'upR', 'foreR', 'upL', 'foreL', 'thighL', 'kneeL', 'thighR', 'kneeR', 'skull', 'pack', 'padR', 'padL', 'handR', 'handL', 'cape1', 'cape2', 'cape3']; // skull·pack·pad 는 요원 장비가 머리·등짐·어깨판을 갈아 끼울 때 숨기는 뼈, cape 는 망토
const PARENT = { hips: null, spine: 'hips', head: 'spine', arms: 'spine', upR: 'arms', foreR: 'arms', upL: 'arms', foreL: 'arms', thighL: 'hips', kneeL: 'thighL', thighR: 'hips', kneeR: 'thighR', skull: 'head', pack: 'spine', padR: 'upR', padL: 'upL', handR: 'arms', handL: 'arms', cape1: 'spine', cape2: 'cape1', cape3: 'cape2' };
// 기본 자세에서 뼈의 자리 (부모 기준) — 전작 buildBody 와 같은 구조
const LOCAL = { hips: [0, 0.76, 0], spine: [0, 0, 0], head: [0, 0.68, 0], arms: [0, 0.56, 0], upR: [RB.SHO_X, RB.SHO_Y, 0], foreR: [RB.SHO_X, RB.SHO_Y - RB.UA, 0], upL: [-RB.SHO_X, RB.SHO_Y, 0], foreL: [-RB.SHO_X, RB.SHO_Y - RB.UA, 0], thighL: [-RB.LEG_X, 0, 0], kneeL: [0, -RB.TH, 0], thighR: [RB.LEG_X, 0, 0], kneeR: [0, -RB.TH, 0], skull: [0, 0, 0], pack: [0, 0, 0], padR: [0, 0, 0], padL: [0, 0, 0], handR: [RB.SHO_X, RB.SHO_Y - RB.UA - RB.FA, 0], handL: [-RB.SHO_X, RB.SHO_Y - RB.UA - RB.FA, 0], cape1: [0, 0.66, 0.13], cape2: [0, -0.37, 0.02], cape3: [0, -0.37, 0.05] };
// 손가락 마디: 손 뼈 좌표 (y 손끝 · x 손등 · z 검지 쪽, 왼손은 x 를 뒤집음). [뿌리 자리, 첫 마디·둘째 마디 길이] (m)
const FING = [['index', [0, 0.0952, 0.0223], 0.042, 0.025], ['middle', [0, 0.0966, 0], 0.046, 0.028], ['ring', [0, 0.0902, -0.0214], 0.043, 0.026], ['pinky', [0, 0.0789, -0.0402], 0.034, 0.019], ['thumb', [-0.009, 0.0241, 0.0174], 0.04, 0.032]];
for (const sd of ['R', 'L']) for (const [f, at, l1, l2] of FING) {
  const n = [1, 2, 3].map((i) => f + i + sd); BONES.push(...n); PARENT[n[0]] = 'hand' + sd; PARENT[n[1]] = n[0]; PARENT[n[2]] = n[1];
  LOCAL[n[0]] = sd === 'L' ? [-at[0], at[1], at[2]] : at; LOCAL[n[1]] = [0, l1, 0]; LOCAL[n[2]] = [0, l2, 0];
}
const isHand = (n) => /^(hand|index|middle|ring|pinky|thumb)/.test(n);
const SEG_BONE = { neck: 'head', torso: 'spine', pelvis: 'hips', shinR: 'kneeR', shinL: 'kneeL' }; // 나머지 부위는 뼈 이름과 같음
// 그림 자리: 로봇 부위 묶음의 크기를 전작 인형의 그림 칸(머리·몸통·팔·다리)에 맞춰 늘림 → 요원 스킨·봇 도색·그린 그림이 그대로 맞는다
const PG = { skull: 'head', neck: 'head', torso: 'body', pack: 'body', pelvis: 'body', thighR: 'legR', shinR: 'legR', thighL: 'legL', shinL: 'legL' }, paintGroup = (seg) => PG[seg] || (seg.endsWith('L') ? 'armL' : 'armR');
const DST = { head: [-0.205, 1.44, 0.205, 1.82], body: [-0.24, 0.72, 0.24, 1.44], armR: [0.24, 0.76, 0.475, 1.44], armL: [-0.475, 0.76, -0.24, 1.44], legR: [0, 0, 0.24, 0.76], legL: [-0.24, 0, 0, 0.76] };

const BS = new THREE.Sphere(new THREE.Vector3(0, 0.9, 0), 1.3), IDENT = new THREE.Matrix4();
const FLIPX = new THREE.Quaternion(1, 0, 0, 0); // 손 뼈: 팔을 늘어뜨린 자세에서 손끝(y)이 아래, 검지 쪽(z)이 앞
const REST = (() => { // 뼈마다 기본 자세의 (몸 기준) 자리
  const W = {};
  for (const n of BONES) { const m = new THREE.Matrix4().compose(new THREE.Vector3(...LOCAL[n]), /^hand/.test(n) ? FLIPX : new THREE.Quaternion(), new THREE.Vector3(1, 1, 1)); W[n] = PARENT[n] ? new THREE.Matrix4().multiplyMatrices(W[PARENT[n]], m) : m; }
  return W;
})();
const REST_INV = BONES.map((n) => (isHand(n) ? new THREE.Matrix4() : REST[n].clone().invert())); // 손 메시는 이미 뼈 좌표

// ── 불러오기 ──
let SRC = null, LOADING = null;
const PENDING = new Set();
export const robotReady = () => !!SRC;
// 총마다 두 손의 자리·방향·손가락 자세 (무기 동작의 대기 자세에서 뽑음, 총 root 뼈 기준) → { r|l: [x, y, z, qx, qy, qz, qw, 자세 번호] }
export const holdOf = (id) => (SRC && SRC.holds && SRC.holds.at[id]) || null;
export const gripPose = (i) => SRC && SRC.holds && SRC.holds.pose[i];
export function loadRobot() {
  if (LOADING) return LOADING;
  const ld = sturdy(new GLTFLoader()); ld.setMeshoptDecoder(MeshoptDecoder); // 모델은 meshopt 로 압축됨 (자리값이 정수로 줄어 있음)
  LOADING = Promise.all([ld.loadAsync('assets/robot.glb'), ld.loadAsync('assets/robot_lo.glb')]).then(([hi, lo]) => {
    const tm = hi.scene.getObjectByName('torso__armor').material, tex = { col: tm.map, orm: tm.roughnessMap, nrm: tm.normalMap };
    for (const k in tex) { tex[k].channel = 1; tex[k].anisotropy = 4; } // 그림(uv)과 다른 자리표(uv1)를 씀
    SRC = { hi: buildSet(hi.scene), lo: buildSet(lo.scene), tex, holds: hi.scene.userData.holds };
    for (const r of PENDING) fill(r);
    PENDING.clear();
  }).catch((e) => { console.warn('로봇 모델을 못 불러옴', e); LOADING = null; });
  return LOADING;
}

// 압축(정수) 자리값을 실수로 풀면서 몸 기준 자리로 옮김
function floatGeo(src, M) {
  const a = src.attributes.position, n = src.attributes.normal, c = a.count, pos = new Float32Array(c * 3), nor = new Float32Array(c * 3), v = new THREE.Vector3(), NM = new THREE.Matrix3().getNormalMatrix(M);
  for (let i = 0; i < c; i++) {
    v.set(a.getX(i), a.getY(i), a.getZ(i)).applyMatrix4(M); pos[i * 3] = v.x; pos[i * 3 + 1] = v.y; pos[i * 3 + 2] = v.z;
    if (n) { v.set(n.getX(i), n.getY(i), n.getZ(i)).applyMatrix3(NM).normalize(); nor[i * 3] = v.x; nor[i * 3 + 1] = v.y; nor[i * 3 + 2] = v.z; }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  if (src.attributes.uv) { const u = src.attributes.uv, uv = new Float32Array(c * 2); for (let i = 0; i < c; i++) { uv[i * 2] = u.getX(i); uv[i * 2 + 1] = u.getY(i); } g.setAttribute('uv1', new THREE.BufferAttribute(uv, 2)); }
  if (src.index) g.setIndex(new THREE.BufferAttribute(Uint32Array.from({ length: src.index.count }, (_, i) => src.index.getX(i)), 1));
  return g;
}
// 부위·재질별 메시 → 재질 종류마다 하나로 합친 뼈대 메시 자료 (모든 로봇이 같이 씀)
const GEAR_BONE = { skull: 'head', pack: 'spine', padR: 'upR', padL: 'upL', cape: 'cape1', orb: 'hips' }; // 요원 장비는 숨기는 뼈(skull·pack·pad) 대신 그 위 뼈에 붙음
function partsOf(root, tag = '', gear = false) { // 이름 = 부위__재질 (멀리용은 뒤에 @lo)
  root.updateMatrixWorld(true);
  const parts = [];
  root.traverse((o) => {
    if (!o.isMesh || (tag ? !o.name.endsWith(tag) : o.name.includes('@'))) return;
    const [seg, kind] = o.name.replace(/@.*$/, '').split('__'), bn = (gear && GEAR_BONE[seg]) || SEG_BONE[seg] || seg, bone = BONES.indexOf(bn);
    if (bone < 0 || !kind) return;
    const g = floatGeo(o.geometry, o.matrixWorld);
    parts.push({ seg, g, bone, kind, rest: isHand(bn) ? REST[bn] : null }); // rest: 손 마디를 선 자세로 옮겨 그림 자리를 잴 때 씀
  });
  return parts;
}
function buildSet(root) {
  const parts = partsOf(root);
  // 그림 묶음마다 크기 (재질 상관없이 전부)
  const box = {};
  const v = new THREE.Vector3();
  for (const p of parts) {
    const k = paintGroup(p.seg), b = box[k] || (box[k] = [1e9, 1e9, -1e9, -1e9]), a = p.g.attributes.position;
    for (let i = 0; i < a.count; i++) { v.fromBufferAttribute(a, i); if (p.rest) v.applyMatrix4(p.rest); const x = v.x, y = v.y; if (x < b[0]) b[0] = x; if (y < b[1]) b[1] = y; if (x > b[2]) b[2] = x; if (y > b[3]) b[3] = y; }
  }
  const out = {};
  for (const kind of ['armor', 'mech', 'visor', 'glow']) {
    const list = parts.filter((p) => p.kind === kind);
    if (list.length) out[kind] = kind === 'armor' ? mergeArmor(list, box) : mergeIndexed(list, kind === 'mech');
  }
  return out;
}
function skinAttrs(geo, idx) {
  const n = geo.attributes.position.count, si = new Uint8Array(n * 4), sw = new Uint8Array(n * 4);
  for (let i = 0; i < n; i++) { si[i * 4] = idx[i]; sw[i * 4] = 255; }
  geo.setAttribute('skinIndex', new THREE.Uint8BufferAttribute(si, 4));
  geo.setAttribute('skinWeight', new THREE.Uint8BufferAttribute(sw, 4, true));
}
function mergeIndexed(list, withUv) {
  let nv = 0, ni = 0;
  for (const p of list) { nv += p.g.attributes.position.count; ni += p.g.index ? p.g.index.count : p.g.attributes.position.count; }
  const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), uv = withUv ? new Float32Array(nv * 2) : null, bone = new Uint8Array(nv), index = new Uint32Array(ni);
  let ov = 0, oi = 0;
  for (const p of list) {
    const a = p.g.attributes.position, n = p.g.attributes.normal, c = a.count;
    if (uv && p.g.attributes.uv1) uv.set(p.g.attributes.uv1.array, ov * 2);
    for (let i = 0; i < c; i++) {
      pos.set([a.getX(i), a.getY(i), a.getZ(i)], (ov + i) * 3);
      if (n) nor.set([n.getX(i), n.getY(i), n.getZ(i)], (ov + i) * 3);
      bone[ov + i] = p.bone;
    }
    if (p.g.index) { const ix = p.g.index; for (let i = 0; i < ix.count; i++) index[oi + i] = ix.getX(i) + ov; oi += ix.count; }
    else { for (let i = 0; i < c; i++) index[oi + i] = ov + i; oi += c; }
    ov += c;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
  if (uv) g.setAttribute('uv1', new THREE.BufferAttribute(uv, 2));
  g.setIndex(new THREE.BufferAttribute(index, 1)); skinAttrs(g, bone);
  g.boundingSphere = BS.clone();
  return g;
}
// 흰 장갑: 삼각형마다 앞·뒤를 정해 그림 자리를 매김 (그래서 꼭짓점을 나눠 가짐)
function mergeArmor(list, box) {
  let nt = 0;
  for (const p of list) nt += (p.g.index ? p.g.index.count : p.g.attributes.position.count) / 3;
  const pos = new Float32Array(nt * 9), nor = new Float32Array(nt * 9), uv = new Float32Array(nt * 6), uv1 = new Float32Array(nt * 6), bone = new Uint8Array(nt * 3);
  const A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), N = new THREE.Vector3(), D = new THREE.Vector3(), Q = [A, B, C];
  let t = 0;
  for (const p of list) {
    const a = p.g.attributes.position, n = p.g.attributes.normal, u1 = p.g.attributes.uv1, ix = p.g.index, cnt = ix ? ix.count : a.count;
    const gk = paintGroup(p.seg), s = box[gk], d = DST[gk];
    const mx = (x) => Math.min(d[2] - 0.012, Math.max(d[0] + 0.012, d[0] + ((x - s[0]) / (s[2] - s[0] || 1)) * (d[2] - d[0])));
    const my = (y) => Math.min(d[3] - 0.008, Math.max(d[1] + 0.008, d[1] + ((y - s[1]) / (s[3] - s[1] || 1)) * (d[3] - d[1])));
    for (let i = 0; i < cnt; i += 3, t++) {
      const i0 = ix ? ix.getX(i) : i, i1 = ix ? ix.getX(i + 1) : i + 1, i2 = ix ? ix.getX(i + 2) : i + 2;
      A.fromBufferAttribute(a, i0); B.fromBufferAttribute(a, i1); C.fromBufferAttribute(a, i2);
      if (p.rest) { A.applyMatrix4(p.rest); B.applyMatrix4(p.rest); C.applyMatrix4(p.rest); }
      N.subVectors(B, A).cross(D.subVectors(C, A)).normalize(); // 면 방향: 뒤(+z)를 보는 면만 뒤 그림, 옆·위·아래는 앞 그림의 가장자리 색
      const back = N.z > 0.1;
      [i0, i1, i2].forEach((vi, k) => {
        const o = t * 3 + k;
        pos[o * 3] = a.getX(vi); pos[o * 3 + 1] = a.getY(vi); pos[o * 3 + 2] = a.getZ(vi);
        if (n) { nor[o * 3] = n.getX(vi); nor[o * 3 + 1] = n.getY(vi); nor[o * 3 + 2] = n.getZ(vi); }
        const q = dollUV(mx(Q[k].x), my(Q[k].y), !back); uv[o * 2] = q[0]; uv[o * 2 + 1] = q[1];
        if (u1) { uv1[o * 2] = u1.getX(vi); uv1[o * 2 + 1] = u1.getY(vi); }
        bone[o] = p.bone;
      });
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('uv1', new THREE.BufferAttribute(uv1, 2));
  skinAttrs(g, bone); g.boundingSphere = BS.clone();
  return g;
}

// ── 재질 ──
const GLOW = new WeakMap();
function glowOf(bandMat) {
  let m = GLOW.get(bandMat);
  if (!m) { m = new THREE.MeshBasicMaterial({ color: bandMat && bandMat.color ? bandMat.color.clone().multiplyScalar(1.25) : new THREE.Color(0x38bdf8) }); GLOW.set(bandMat, m); }
  return m;
}
let VISOR = null;
function visorMat() {
  if (!VISOR) VISOR = new THREE.MeshStandardMaterial({ color: 0x07090d, roughness: 0.07, metalness: 0.5, envMap: gunEnv(), envMapIntensity: 1.25 });
  return VISOR;
}

// 장갑: 그림 색에 구운 색(홈·글자·때)을 곱함. 구운 흰 세라믹의 밝기를 1 로 맞춤
const DET = { value: null };
function armorPatch(sh) {
  sh.uniforms.uDet = DET;
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D uDet;')
    .replace('#include <map_fragment>', '#include <map_fragment>\n\t#ifdef USE_ROUGHNESSMAP\n\tdiffuseColor.rgb *= min( vec3( 1.25 ), texture2D( uDet, vRoughnessMapUv ).rgb * 1.8 );\n\t#endif');
}
function dress(m, map) { // 구운 텍스처 입히기
  const T = SRC.tex; DET.value = T.col; if (map) m.map = T.col;
  m.normalMap = T.nrm; m.aoMap = m.roughnessMap = m.metalnessMap = T.orm; m.roughness = m.metalness = 1; m.needsUpdate = true;
}
// ── 몸 만들기: 뼈는 바로, 메시는 모델을 받으면 붙음 ──
// 돌려주는 것: body(발밑) · hips · spine · head · arms · legs[0 왼 1 오른]{thigh, knee} · armR/armL{up, fore} · mat(그림 재질) · mats(윤곽광을 받을 재질들) · hand{R, L} 손목 뼈 · fing{R, L} 마디 뼈 15개씩 · hide{skull, pack, padR, padL} 숨길 수 있는 부위
export function buildRobot(tex, bandMat) {
  const body = new THREE.Group(), bones = {};
  for (const n of BONES) { const b = new THREE.Bone(); b.name = n; b.position.fromArray(LOCAL[n]); bones[n] = b; (PARENT[n] ? bones[PARENT[n]] : body).add(b); }
  bones.head.rotation.order = 'YXZ'; bones.arms.rotation.order = 'YXZ';
  bones.handR.quaternion.copy(FLIPX); bones.handL.quaternion.copy(FLIPX);
  const env = gunEnv();
  const mat = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.46, metalness: 0.04, envMap: env, envMapIntensity: 0.55 });
  const mech = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.4, metalness: 0.55, envMap: env, envMapIntensity: 0.75 });
  mat.userData.patch = mat.onBeforeCompile = armorPatch; mat.userData.key = 'armor'; mat.customProgramCacheKey = () => 'armor';
  const lod = new THREE.LOD(); body.add(lod);
  const r = {
    body, hips: bones.hips, spine: bones.spine, head: bones.head, arms: bones.arms,
    legs: [{ thigh: bones.thighL, knee: bones.kneeL }, { thigh: bones.thighR, knee: bones.kneeR }],
    armR: { up: bones.upR, fore: bones.foreR }, armL: { up: bones.upL, fore: bones.foreL }, hand: { R: bones.handR, L: bones.handL },
    fing: { R: FING.flatMap(([f]) => [1, 2, 3].map((i) => bones[f + i + 'R'])), L: FING.flatMap(([f]) => [1, 2, 3].map((i) => bones[f + i + 'L'])) }, hide: { skull: bones.skull, pack: bones.pack, padR: bones.padR, padL: bones.padL },
    mat, mech, mats: [mat, mech], glow: glowOf(bandMat), lod, bones,
    skeleton: new THREE.Skeleton(BONES.map((n) => bones[n]), REST_INV.map((m) => m.clone())),
  };
  if (SRC) fill(r); else { PENDING.add(r); loadRobot(); }
  return r;
}
function fill(r) {
  dress(r.mat, false); dress(r.mech, true);
  for (const [lvl, dist] of [['hi', 0], ['lo', 17]]) {
    const S = SRC[lvl], grp = new THREE.Group();
    const add = (geo, m) => { if (!geo) return; const sm = new THREE.SkinnedMesh(geo, m); sm.bind(r.skeleton, IDENT); sm.boundingSphere = BS; grp.add(sm); };
    add(S.armor, r.mat); add(S.mech, r.mech); add(S.visor, visorMat()); add(S.glow, r.glow);
    r.lod.addLevel(grp, dist);
  }
}

// ── 요원 장비 (assets/ops/<요원>.glb): 로봇과 같은 뼈에 붙는 투구·갑옷·등짐·망토. 원래 머리·등짐·어깨판은 숨김 ──
const GEAR = new Map();
function loadGear(id) {
  if (GEAR.has(id)) return GEAR.get(id);
  const ld = sturdy(new GLTFLoader()); ld.setMeshoptDecoder(MeshoptDecoder);
  const pr = ld.loadAsync(`assets/ops/${id}.glb`).then((g) => {
    let tex = null; const lv = {};
    g.scene.traverse((o) => { if (!tex && o.isMesh && /__body$/.test(o.name)) { const m = o.material; tex = { col: m.map, orm: m.roughnessMap, nrm: m.normalMap }; } });
    for (const k in tex) { tex[k].channel = 1; tex[k].anisotropy = 4; }
    for (const [name, tag] of [['hi', ''], ['lo', '@lo']]) {
      const parts = partsOf(g.scene, tag, true), S = lv[name] = {};
      for (const [slot, pick] of [['', (p) => p.seg !== 'cape' && p.seg !== 'orb'], ['cape_', (p) => p.seg === 'cape'], ['orb_', (p) => p.seg === 'orb']]) for (const kind of ['body', 'visor', 'glow', 'hot']) {
        const list = parts.filter((p) => p.kind === kind && pick(p)); if (!list.length) continue;
        const geo = (S[slot + kind] = mergeIndexed(list, kind === 'body')); if (slot === 'cape_') capeWeights(geo);
      }
    }
    return { ...lv, tex, hide: g.scene.userData.hide || [] };
  }).catch((e) => { console.warn('요원 장비를 못 불러옴', id, e); GEAR.delete(id); return null; });
  GEAR.set(id, pr); return pr;
}
function capeWeights(geo) { // 망토: 높이에 따라 세 마디로 부드럽게 나뉘어 휨
  const p = geo.attributes.position, si = geo.attributes.skinIndex, sw = geo.attributes.skinWeight, b0 = BONES.indexOf('cape1'), sp = BONES.indexOf('spine');
  for (let i = 0; i < p.count; i++) {
    const t = Math.max(-1, Math.min(2, (1.42 - 0.2 - p.getY(i)) / 0.37)), k = Math.floor(t), f = t - k, bone = (n) => (n < 0 ? sp : b0 + Math.min(2, n));
    si.setXYZW(i, bone(k), bone(k + 1), 0, 0); sw.setXYZW(i, 1 - f, f, 0, 0);
  }
}
const V0 = new THREE.Vector3(), W0 = new THREE.Vector3(), Q0 = new THREE.Quaternion(), clampA = (v, a) => Math.max(-a, Math.min(a, v));
function capeSway(r) { // 달리면 뒤로 날리고, 서 있으면 천천히 흔들림
  const st = { t: 0, x: 0, z: 0, vx: 0, vz: 0, ph: Math.random() * 9 }, b = [r.bones.cape1, r.bones.cape2, r.bones.cape3];
  return () => {
    const t = performance.now() / 1000, dt = t - st.t; if (dt < 0.004) return;
    r.body.getWorldPosition(V0); r.body.getWorldQuaternion(Q0).invert();
    if (dt < 0.25) { const k = 1 - Math.exp(-dt * 6); W0.set((V0.x - st.x) / dt, 0, (V0.z - st.z) / dt).applyQuaternion(Q0); st.vx += (clampA(W0.x, 9) - st.vx) * k; st.vz += (clampA(W0.z, 9) - st.vz) * k; }
    st.x = V0.x; st.z = V0.z; st.t = t;
    const run = Math.max(0, -st.vz), sp = Math.min(1, Math.hypot(st.vx, st.vz) / 6);
    for (let i = 0; i < 3; i++) { const w = Math.sin(t * (2.1 + sp * 6) - i * 1.1 + st.ph) * (0.028 + sp * 0.05); b[i].rotation.set(-(Math.min(0.42, run * 0.06) * (i ? 0.75 : 1) + 0.02) + w, 0, Math.sin(t * 1.3 - i * 0.8 + st.ph) * 0.02 - st.vx * 0.022); }
  };
}
function plainGeo(g) { const o = g.clone(); o.deleteAttribute('skinIndex'); o.deleteAttribute('skinWeight'); o.computeBoundingSphere(); return o; }
// r: buildRobot 이 돌려준 것, M: { glow, hot } 빛 재질 (operators.js 가 숨 쉬듯 밝기를 바꿈)
export function wearGear(r, id, M) {
  const gm = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.4, metalness: 0.4, envMap: gunEnv(), envMapIntensity: 0.85 });
  gm.userData.key = 'gear'; r.mats.push(gm);
  Promise.all([loadGear(id), loadRobot()]).then(([G]) => {
    if (!G || !SRC) return;
    gm.map = G.tex.col; gm.normalMap = G.tex.nrm; gm.aoMap = gm.roughnessMap = gm.metalnessMap = G.tex.orm; gm.roughness = gm.metalness = 1; gm.needsUpdate = true;
    for (const h of G.hide) for (const n of h === 'pad' ? ['padR', 'padL'] : [h]) r.hide[n].scale.setScalar(1e-4);
    const sway = G.hi.cape_body ? capeSway(r) : null, mat = { body: gm, visor: visorMat(), glow: M.glow, hot: M.hot };
    ['hi', 'lo'].forEach((lvl, li) => {
      const grp = r.lod.levels[li].object, S = G[lvl];
      for (const k in S) {
        if (k.startsWith('orb_')) continue;
        const sm = new THREE.SkinnedMesh(S[k], mat[k.replace('cape_', '')]); sm.bind(r.skeleton, IDENT); sm.boundingSphere = BS; if (k === 'cape_body') sm.onBeforeRender = sway; sm.castShadow = grp.children[0] ? grp.children[0].castShadow : false; grp.add(sm);
      }
    });
    if (G.hi.orb_body) { // 곁을 도는 영혼 등불
      const orb = new THREE.Group(), ph = Math.random() * 9; for (const k of ['orb_body', 'orb_glow', 'orb_hot']) if (G.hi[k]) orb.add(new THREE.Mesh(plainGeo(G.hi[k]), mat[k.slice(4)]));
      orb.children[0].onBeforeRender = () => { const t = performance.now() / 900 + ph; orb.position.set(Math.cos(t) * 0.46, 0.74 + Math.sin(t * 2.3) * 0.06, Math.sin(t) * 0.36); orb.rotation.set(Math.sin(t) * 0.3, t * 2, 0); };
      orb.position.set(0.46, 0.74, 0); r.spine.add(orb);
    }
  });
}
