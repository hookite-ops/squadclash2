// SQUAD CLASH 2 — 무기 모델: 무기고 19 의 GLB(로봇 팔 + 총, 손·동작 포함)를 불러와 1인칭(fpv.js)·3인칭·무기고에 쓴다.
// 스킨은 총 재질(이름이 _mat 으로 끝남) 위에 셰이더로 무늬·빛을 입힌다. 스킨마다 재질을 따로 만들어 사람마다 다른 스킨이 보인다.
import * as THREE from './engine/three.module.js';
import { GLTFLoader } from './engine/addons/loaders/GLTFLoader.js';
import { sturdy } from './retry.js';
import { MeshoptDecoder } from './engine/addons/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from './engine/addons/environments/RoomEnvironment.js';
import { WEAPONS, SKINS } from './shared.js';
import { loadParts, fitParts, planOf, noteRest, partsReady, restRel, unfit, flat, MOUNT, SKIN_MOUNT, mountOf } from './attach.js';
import { shrink } from './props.js';
import { patchSkin, formMat, markForm, T, PULSE, SKDEF } from './skinfx.js';
import { loadKits, fitKit, hasKit, kitsReady } from './kits.js';

// 모델마다 잰 값 (총 뼈 'root' 기준, x 오른쪽 · y 총구 방향 · z 위): 오른손·왼손 손바닥, 총구, 조준점(가늠쇠·도트·조준경 렌즈), 크기
export const FIT = {"hx9":{"grip":[0.0309,-0.0013,0.0015],"fore":[-0.0619,0.0072,-0.0122],"muzzle":[0,0.1788,0.063],"sight":[-0.0,0.0649,0.0822],"min":[-0.0156,-0.0372,-0.0752],"max":[0.0156,0.1788,0.0856],"sk":"trit_front"},"swarm":{"grip":[0.0309,-0.0013,0.0015],"fore":[-0.0619,0.0072,-0.0122],"muzzle":[0,0.235,0.063],"sight":[0,0.1038,0.0825],"min":[-0.0156,-0.0372,-0.1221],"max":[0.0156,0.235,0.0856],"sk":"front_trit"},"whisper":{"grip":[0.0309,-0.0013,0.0015],"fore":[-0.0619,0.0072,-0.0122],"muzzle":[0,0.317,0.062],"sight":[-0.0,0.0708,0.0815],"min":[-0.0159,-0.0372,-0.0752],"max":[0.0159,0.317,0.0837],"sk":"front_trit"},"wasp":{"grip":[0.0329,-0.0013,0.0014],"fore":[-0.0189,0.129,-0.0272],"muzzle":[0,0.284,0.0581],"sight":[0,0.142,0.1056],"min":[-0.0234,-0.1989,-0.1083],"max":[0.0189,0.284,0.1145],"sk":"front_trit"},"mist":{"grip":[0.0329,-0.0013,0.0014],"fore":[-0.0259,0.116,-0.0092],"muzzle":[0,0.336,0.0601],"sight":[0,0.0326,0.113],"min":[-0.0226,-0.2468,-0.1067],"max":[0.0222,0.336,0.1249],"sk":"dot_lens"},"hammer":{"grip":[0.0329,-0.0013,0.0014],"fore":[0.0019,0.2825,0.0135],"muzzle":[0,0.5742,0.0698],"sight":[0,0.548,0.1171],"min":[-0.0326,-0.2509,-0.066],"max":[0.021,0.5742,0.1268],"sk":"front_trit"},"tempest":{"grip":[0.0329,-0.0013,0.0014],"fore":[-0.0189,0.2771,-0.0152],"muzzle":[0,0.42,0.062],"sight":[0,0.0126,0.117],"min":[-0.0264,-0.2399,-0.085],"max":[0.0256,0.42,0.1293],"sk":"dot_lens"},"sentinel":{"grip":[0.0329,-0.0013,0.0014],"fore":[0.0013,0.2625,0.0323],"muzzle":[0,0.65,0.062],"sight":[0,0.05,0.12],"min":[-0.0229,-0.2749,-0.099],"max":[0.0229,0.65,0.1448],"sk":"lens_f"},"nightfall":{"grip":[0.0329,-0.0013,0.0014],"fore":[0.0007,0.2525,0.0331],"muzzle":[0,0.606,0.062],"sight":[0,0.004,0.119],"min":[-0.0203,-0.2499,-0.1032],"max":[0.0203,0.606,0.1313],"sk":"dot_lens"},"titan":{"grip":[0.0329,-0.0013,0.0014],"fore":[0.0047,0.2825,0.0284],"muzzle":[0,0.594,0.0626],"sight":[0,0.404,0.1211],"min":[-0.0196,-0.2619,-0.1061],"max":[0.0196,0.594,0.1308],"sk":"front_trit"},"falcon":{"grip":[0.0329,-0.0013,0.0014],"fore":[-0.0001,0.2825,0.0344],"muzzle":[0,0.7,0.062],"sight":[0,0.051,0.12],"min":[-0.0224,-0.2749,-0.0811],"max":[0.049,0.7,0.1444],"sk":"lens_f"},"rail":{"grip":[0.0329,-0.0013,0.0014],"fore":[0.0076,0.3025,0.0253],"muzzle":[0,0.867,0.064],"sight":[0,0.058,0.132],"min":[-0.0287,-0.2809,-0.0927],"max":[0.055,0.867,0.1614],"sk":"lens_f"},"storm":{"grip":[0.0329,-0.0013,0.0014],"fore":[-0.0189,0.3591,-0.0172],"muzzle":[0,0.636,0.064],"sight":[0,0.462,0.1211],"min":[-0.0493,-0.2669,-0.0896],"max":[0.027,0.652,0.1308],"sk":"front_trit"},"blitz":{"grip":[0.0329,-0.0013,0.0014],"fore":[-0.0199,0.3791,-0.0222],"muzzle":[0,0.664,0.0659],"sight":[0,-0.007,0.129],"min":[-0.0346,-0.2769,-0.112],"max":[0.0346,0.664,0.1418],"sk":"dot_lens"},"razor":{"grip":[0.0308,-0.0013,0.0015],"fore":[0.0308,-0.0013,0.0015],"muzzle":[0,0.0713,0.2281],"sight":null,"min":[-0.0136,-0.0178,-0.083],"max":[0.0136,0.075,0.2294],"sk":""},"punk":{"grip":[0.0309,-0.0013,0.0015],"fore":[-0.0619,0.0072,-0.0122],"muzzle":[0,0.25,0.0591],"sight":[0,0.228,0.0834],"min":[-0.0186,-0.033,-0.078],"max":[0.0186,0.25,0.086],"sk":"front_trit"},"highnoon":{"grip":[0.0309,-0.0013,0.0015],"fore":[-0.0619,0.0072,-0.0122],"muzzle":[0,0.236,0.06],"sight":[0,0.217,0.0906],"min":[-0.0194,-0.0305,-0.075],"max":[0.0194,0.2362,0.0928],"sk":"front_trit"},"hail":{"grip":[0.0329,-0.0013,0.0014],"fore":[0.003,0.3425,0.0419],"muzzle":[0,0.607,0.0742],"sight":[0,0.47,0.1461],"min":[-0.021,-0.3259,-0.1292],"max":[0.0216,0.607,0.1558],"sk":"trit_front"}};
// 총 기준 → 3인칭 총 묶음 기준 (총구가 -Z, 위가 +Y)
const toG = (v) => (v ? [v[0], v[2], -v[1]] : null);

// ── 불러오기 ─────────────────────────────────────────────
const loader = sturdy(new GLTFLoader()); loader.setMeshoptDecoder(MeshoptDecoder);
const cache = {}, loading = {}; // 1인칭·무기고: 팔과 동작까지 든 모델
const lite = {}, liteP = {}; // 3인칭·바닥: 가벼운 모델 (assets/vm/lo)
let HALF = false; // 이미 절반 크기 그림인 모델(assets/m)을 받는가
let GQ = 'high'; // 화질: 낮으면 텍스처를 줄여 그래픽 메모리를 아낌
let ENV = null, RD = null;
export function initGunEnv(renderer) {
  RD = renderer;
  const pm = new THREE.PMREMGenerator(renderer);
  ENV = pm.fromScene(new RoomEnvironment(), 0.04).texture; pm.dispose();
  for (const k in cache) envOf(cache[k].scene);
  loadParts(() => ENV).catch(() => {}); // 파츠 모델도 같은 반사 환경으로 (작아서 바로 받아 둠)
  loadKits(() => ENV).catch(() => {}); // 스킨 장식
}
export const gunEnv = () => ENV; // 로봇 몸(robot.js)도 같은 반사 환경을 씀
function envOf(root) { root.traverse((o) => { if (o.isMesh && o.material) for (const m of [].concat(o.material)) { if (ENV && m.isMeshStandardMaterial) { m.envMap = ENV; m.envMapIntensity = 0.85; m.needsUpdate = true; } } }); }
// 로봇 팔·손: 모든 총이 같은 메시(arms.glb)를 쓰고, 총마다 뼈 둘레로 도는 각도(rolls)만 다르다
let ARMS = null, ARMSP = null; const ARM_GLOW = {};
function loadArms() { return ARMSP || (ARMSP = loader.loadAsync('assets/vm/arms.glb').then((g) => { envOf(g.scene); return (ARMS = g); }).catch((e) => { ARMSP = null; throw e; })); }
function wearArms(scene, id) {
  const rolls = (ARMS.scene.userData.rolls || {})[id], acc = (MOUNT[id] && MOUNT[id].acc) || '#38bdf8'; if (!rolls) return;
  for (const src of ARMS.scene.children) {
    const nm = src.name[0].toLowerCase() + src.name.slice(1), bone = scene.getObjectByName(nm); if (!bone) continue;
    const g = new THREE.Group(); g.name = 'arm_' + nm; g.rotation.y = THREE.MathUtils.degToRad(rolls[nm] || 0);
    const c = src.clone(true); c.traverse((m) => { if (m.isMesh && m.material.name === 'arm_glow') { let k = ARM_GLOW[acc]; if (!k) { k = ARM_GLOW[acc] = m.material.clone(); k.emissive.set(acc); } m.material = k; } });
    g.add(c); bone.add(g);
  }
}
const upload = async (root) => { for (const t of texOf(root)) { RD.initTexture(t); await new Promise((r) => setTimeout(r, t.image && t.image.width >= 1024 ? 50 : 16)); } }; // 큰 그림을 한 장씩 사이를 두고 미리 올려 둠 (총을 꺼낼 때 끊기지 않게)
const TEX = ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'aoMap'], LRU = [], PIN = {};
function smaller(root, k) { if (k < 1) root.traverse((o) => { if (o.isMesh && o.material && !o.material.userData.sm) { o.material.userData.sm = 1; for (const t of TEX) if (o.material[t]) o.material[t] = shrink(o.material[t], k); } }); }
const texK = () => (GQ === 'high' ? 1 : GQ === 'mid' ? 0.5 : 0.25) * (HALF ? 2 : 1);
export const pinGun = (k, id) => { PIN[k] = id; }; // 지금 화면에 있는 총 (fp 1인칭 · lk 무기고): 메모리에서 내리지 않음
function touch(id) { // 자세한 모델은 최근에 든 몇 개만(휴대폰은 그림이 작아 6개, 그 밖은 4개) 메모리에 둠. 내린 것은 다시 들 때 브라우저가 받아 둔 파일에서 읽음
  let i = LRU.indexOf(id); if (i >= 0) LRU.splice(i, 1); LRU.push(id);
  for (i = 0; LRU.length > (HALF ? 6 : 4) && i < LRU.length;) { const q = LRU[i]; if (!cache[q] || Object.values(PIN).includes(q)) i++; else { LRU.splice(i, 1); drop(q); } }
}
function drop(id) {
  const m = cache[id], seen = new Set(); delete cache[id]; delete loading[id];
  m.pristine.traverse((o) => { if (!o.isMesh) return; o.geometry.dispose(); seen.add(BASE.get(o.material) || o.material); });
  for (const a of seen) { for (const t of TEX) if (a[t]) { a[t].dispose(); const im = a[t].image; if (im && im.close) im.close(); } a.dispose(); for (const [k, c] of MATS) if (k.startsWith(a.uuid)) { c.dispose(); MATS.delete(k); } }
}
function loadLite(id) { // 가벼운 모델. 없으면 원래 모델로
  if (lite[id]) return Promise.resolve(lite[id]);
  return liteP[id] || (liteP[id] = loader.loadAsync(`assets/vm/lo/${id}.glb`).then(async (g) => {
    const root = g.scene.getObjectByName('root'); root.traverse((o) => { if (o.isMesh) { flat(o); if (o.isSkinnedMesh) o.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1); o.frustumCulled = o.castShadow = o.receiveShadow = false; } }); envOf(root); smaller(root, GQ === 'low' ? 0.5 : 1); noteRest(root); if (RD) await upload(root);
    return (lite[id] = { pristine: root });
  }).catch((e) => { console.warn('가벼운 무기 모델을 못 불러옴', id, e); delete liteP[id]; return loadModel(id); }));
}
export function loadModel(id) {
  touch(id);
  if (cache[id]) return Promise.resolve(cache[id]);
  if (loading[id]) return loading[id];
  loading[id] = Promise.all([loader.loadAsync(`assets/vm/${id}.glb`), loadArms()]).then(async ([g]) => {
    const scene = g.scene; wearArms(scene, id);
    scene.traverse((o) => { if (o.isMesh) { if (o.isSkinnedMesh) o.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1); o.frustumCulled = false; o.castShadow = false; o.receiveShadow = false; if (/_mat$/.test(o.material.name || '')) flat(o); } });
    envOf(scene); smaller(scene, texK());
    if (RD) await upload(scene);
    const clips = {}; for (const c of g.animations) clips[c.name] = c; if (id === 'hammer') for (const k in clips) if (!/^Reload/.test(k)) for (const q of clips[k].tracks) if (q.name === 'shell.scale') q.values = new Float32Array(q.values.length).fill(0.001); // (값 배열은 다른 뼈와 함께 쓰므로 새로 만듦) // 손에 쥔 산탄은 장전할 때만 보임
    // 3인칭·무기고용 총은 동작이 묻기 전의 원본(root 아래 부품만)에서 복제
    const src = FIT[id] && FIT[id].knife ? scene : scene.getObjectByName('root');
    if (src) noteRest(src); // 쉬는 자세 기록 (파츠를 뼈에 붙일 때 씀)
    const pristine = src ? src.clone(true) : new THREE.Group();
    cache[id] = { scene, clips, pristine };
    return cache[id];
  }).catch((e) => { console.warn('무기 모델을 못 불러옴', id, e); delete loading[id]; throw e; });
  return loading[id];
}
function texOf(root) { const S = new Set(); root.traverse((o) => { if (o.isMesh && /_mat$|^skin_/.test(o.material.name || '')) for (const t of TEX) if (o.material[t]) S.add(o.material[t]); }); return S; }
export const modelReady = (id) => !!cache[id];
const keep = (url) => fetch(THREE.DefaultLoadingManager.resolveURL(url)).then((r) => r.arrayBuffer()).catch(() => {}); // 파일만 받아 브라우저에 담아 둠 (그래픽 메모리는 쓰지 않음)
export async function preloadGuns(ids, near = 3, onNear = null) { // 차례로 받아 둠 (한꺼번에 받으면 첫 화면이 늦어짐): 처음 쓸 near 개는 바로 쓰게, 나머지는 파일만 받아 두고 들 때 풂
  const L = [...new Set(ids)];
  for (const id of L.slice(0, near)) await loadModel(id).catch(() => {});
  if (onNear) onNear();
  for (const id of L) { await loadLite(id).catch(() => {}); if (!cache[id]) await keep(`assets/vm/${id}.glb`); }
}

// ── 스킨 ─────────────────────────────────────────────────
// mode: 0 그대로 1 색 2 위장 3 줄무늬 4 카본 5 은하 6 그라데이션 · glow: 0 없음 1 회로 2 균열 3 맥동
const MATS = new Map(), BASE = new WeakMap(); // BASE: 스킨 재질 → 원래 재질 (복제한 모델도 원래 재질을 찾을 수 있게)
// 스킨의 빛 색 (없으면 null = 총마다 정해진 색): 총의 빛줄기 · 잔탄 화면 · 파츠 불빛 · 로봇 팔 불빛이 모두 이 색을 따라감
const GLOW_OF = { carbon: '#ff2a38', gold: '#ffb52e', tiger: '#ff8a1a', platinum: '#7fdcff', diamond: '#a8e2ff' };
export function skinGlow(si) { const id = SKINS[si] && SKINS[si].id, D = SKDEF[id]; if (!D || !D.gi) return null; return GLOW_OF[id] || (GLOW_OF[id] = '#' + new THREE.Color().fromArray(D.g).getHexString()); }
function skinMat(m, si) {
  if (!si || !SKINS[si] || !/_mat$|^glow_acc|^arm_glow/.test(m.name || '')) return m;
  const key = m.uuid + ':' + si; let cm = MATS.get(key); if (cm) return cm;
  if (/glow/.test(m.name)) { const c = skinGlow(si); if (!c) return m; cm = m.clone(); cm.emissive.set(c); }
  else cm = patchSkin(m.clone(), SKINS[si].id);
  MATS.set(key, cm); BASE.set(cm, m); return cm;
}
// 모델(1인칭·3인칭)에 스킨 입히기. si = SKINS 번호 (0 = 기본)
export function applySkin(root, si) {
  root.traverse((o) => {
    if (!o.isMesh || !o.material || Array.isArray(o.material)) return;
    o.material = skinMat(BASE.get(o.material) || o.material, si);
  });
}
// 정조준 때 흐려지는 재질 (뒤 가늠자): 스킨 무늬는 그대로, 이 메시만 투명하게
const FADE = new WeakMap();
export function fadeMat(o, si) {
  const f = FADE.get(o); if (f && f.si === si) { o.material = f.m; return f.m; }
  const b = (f && f.b) || BASE.get(o.material) || o.material, c = b.clone(); c.name = b.name; c.transparent = true;
  const m = b.userData.form ? formMat(b.userData.form, c) : skinMat(c, si); m.transparent = true; o.material = m; FADE.set(o, { si, m, b }); BASE.set(m, b); return m;
}
// ── 구조 스킨: 총 모양 자체가 바뀌는 스킨 (assets/skins/<스킨>_<무기>.glb) ─────────────
// 모델 노드 extras: bone(붙일 뼈) · cat(파츠 역할: muz·barrel·irons·ironr·stock …) · node(움직이는 부품). 좌표는 무기 root 기준 (x 오른쪽 · y 총구 · z 위).
// 붙이면 원래 총 메시(root 아래)를 숨기고 역할 표시를 떼어 두고, 스킨 메시를 같은 이름의 뼈에 붙인다 → 손·장전 동작이 그대로 맞고 파츠도 스킨 부품을 숨기고 옮긴다.
export const SKIN_MODELS = {};
// 모두 스킨 전용 총: 시리즈에 든 무기(shared.js guns)마다 총 전체가 다른 모양 (tools/blender/skins/forms.py). 위장 세 가지는 같은 군용 개조 총을 다르게 칠함
for (const { id } of SKINS) if (SKDEF[id] && SKDEF[id].mode) { const t = SKIN_MODELS[id] || (SKIN_MODELS[id] = {}); for (const g of SKINS.find((k) => k.id === id).guns || []) if (FIT[g] && !t[g]) t[g] = `${id}_${g}`; }
const skinFile = (key) => key.replace(/^(desert|forest|urban)_/, 'camo_');
const SKM = {}, SKM_P = {};
export function skinModelId(si, vmId) { const t = SKIN_MODELS[SKINS[si] && SKINS[si].id]; return (t && t[vmId]) || null; }
export const skinModelReady = (key) => !!SKM[key];
function settle(scene, form, knife) { // 압축이 부품마다 옮겨 둔 자리를 꼭짓점에 되돌려 넣어 모두 무기 기준 좌표로 맞춤 → 색과 무늬가 부품 경계에서 끊기지 않음
  const L = [], one = new THREE.Quaternion(), still = (o) => Math.abs(o.quaternion.dot(one)) > 0.9999, tops = new Set();
  for (const o of form) { let t = o; while (t.parent && t.parent !== scene) t = t.parent; const off = o === t ? o.position.clone() : o.position.clone().add(t.position), ok = still(o) && still(t) && (o === t || o.parent === t); L.push({ geo: o.geometry, mag: (t.userData || {}).bone === 'mag', off: ok ? null : off }); if (ok && o.geometry.attributes.position.array instanceof Float32Array) { o.geometry.translate(off.x, off.y, off.z); o.position.set(0, 0, 0); tops.add(t); } else L[L.length - 1].off = off; }
  for (const t of tops) if (!form.includes(t)) { for (const c of t.children) if (!form.includes(c)) c.position.add(t.position); t.position.set(0, 0, 0); }
  markForm(L, knife);
}
// 구운 스킨 총은 그림이 커서 둘로 나눔: 내 손·무기고의 자세한 것은 최근에 쓴 몇 개만 메모리에 두고, 남의 손·바닥의 총은 그림이 작은 것(이름 뒤에 ~)을 씀
const LRU_S = [], WEAR = new Map(); // WEAR: 스킨 모델 → 입고 있는 1인칭 모델들
function touchSkin(key) {
  if (!BAKED.includes(key)) return; let i = LRU_S.indexOf(key); if (i >= 0) LRU_S.splice(i, 1); LRU_S.push(key);
  for (i = 0; LRU_S.length > (HALF ? 5 : 4) && i < LRU_S.length;) { const q = LRU_S[i]; if (!SKM[q] || Object.values(PIN).includes(q)) i++; else { LRU_S.splice(i, 1); dropSkin(q); } }
}
function dropSkin(key) {
  const M = SKM[key], mats = new Set(); for (const r of [...(WEAR.get(key) || [])]) wearSkin(r, null); WEAR.delete(key); delete SKM[key]; delete SKM_P[key];
  for (const n of M.nodes) n.obj.traverse((o) => { if (o.isMesh) { o.geometry.dispose(); for (const m of [].concat(o.material)) mats.add(m); } });
  for (const m of mats) { let own = false; for (const t of TEX) if (m[t]) { own = true; m[t].dispose(); const im = m[t].image; if (im && im.close) im.close(); } if (own) m.dispose(); }
}
const loKey = (key) => (BAKED.includes(key) ? key + '~' : key);
export function loadSkinModel(key) {
  if (!key.endsWith('~')) touchSkin(key);
  if (SKM[key]) return Promise.resolve(SKM[key]);
  if (SKM_P[key]) return SKM_P[key];
  const lo = key.endsWith('~'), base = lo ? key.slice(0, -1) : key;
  SKM_P[key] = loader.loadAsync(`assets/${lo ? 'm/' : ''}skins/${skinFile(base)}.glb`).then(async (g) => {
    const nodes = [], form = [], fam = key.split('_')[0]; for (const q of g.scene.children) if (!q.isMesh && q.scale.x !== 1 && q.children.length && q.children.every((c) => c.isMesh)) { for (const c of q.children) { c.position.multiply(q.scale); c.scale.multiply(q.scale); } q.scale.set(1, 1, 1); } /* 조각이 여럿인 부품은 묶음이 가진 크기를 조각으로 내려서 풂 */
    g.scene.traverse((o) => { if (!o.isMesh) return; flat(o); if (o.material.name === 'form') { const q = o.geometry; q.setAttribute('fdat', q.attributes.color); q.deleteAttribute('color'); o.material = formMat(fam); form.push(o); } }); if (form.length) settle(g.scene, form, base.endsWith('_razor'));
    if (g.scene.userData.mount && !SKIN_MOUNT[key]) SKIN_MOUNT[key] = { whole: fam !== 'camo', ...g.scene.userData.mount }; // 위장 스킨 말고는 모두 통짜 모양이라 총구·개머리판 부착물을 달아도 모습을 지킴
    g.scene.updateMatrixWorld(true);
    for (const o0 of [...g.scene.children]) {
      o0.traverse((m) => { if (m.isMesh) { m.frustumCulled = false; m.castShadow = false; m.receiveShadow = false; } });
      const u = o0.userData || {}; let o = o0;
      if (u.pivot) { // 움직이는 부품: 회전 중심에 빈 묶음을 두고 그 안에 (압축이 노드 위치를 옮겨도 중심 그대로)
        o = new THREE.Group(); o.position.fromArray(u.pivot); o.userData = { ...u }; o0.userData = {}; // 역할 표시는 묶음에만 (파츠가 옮길 때 두 번 옮기지 않게)
        o.quaternion.copy(o0.quaternion); // 기울어진 무기(곧은 칼): 부품 축 회전은 묶음이 가짐 → 게임의 머리·날개 회전이 무기 축 기준
        o0.position.sub(o.position).applyQuaternion(o0.quaternion.clone().invert()); o0.quaternion.identity(); o.add(o0);
      }
      o.updateMatrix();
      nodes.push({ obj: o, bone: u.bone || 'root', cat: u.cat || 'body', node: u.node || '', w: u.w, h: u.h });
    }
    envOf(g.scene); smaller(g.scene, lo ? (GQ === 'high' ? 1 : 0.5) : texK());
    if (RD) await upload(g.scene);
    return (SKM[key] = { key, nodes });
  }).catch((e) => { console.warn('스킨 모델을 못 불러옴', key, e); delete SKM_P[key]; throw e; });
  return SKM_P[key];
}
// 기본 총처럼 텍스처까지 구운 스킨 총 (tools/blender/skins/<이름>.py). 휴대폰은 그림이 절반인 assets/m/skins 를 받음
export const BAKED = ['tiger_titan', 'aqua_storm', 'tiger_blitz', 'tiger_hammer', 'tiger_razor', 'tiger_punk', 'aqua_hx9', 'aqua_mist', 'aqua_sentinel', 'aqua_razor', 'dragon_titan', 'dragon_rail', 'dragon_tempest', 'dragon_swarm', 'dragon_razor', 'phoenix_sentinel', 'phoenix_falcon', 'phoenix_hammer', 'phoenix_punk', 'phoenix_razor', 'damascus_highnoon', 'damascus_mist', 'damascus_hammer', 'damascus_nightfall', 'damascus_razor', 'sakura_sentinel', 'sakura_storm', 'sakura_rail', 'sakura_whisper', 'sakura_razor', 'carbon_razor', 'carbon_hx9', 'carbon_nightfall', 'carbon_blitz', 'carbon_tempest', 'ice_titan', 'ice_rail', 'ice_mist', 'ice_razor', 'ice_highnoon', 'neon_hail', 'neon_blitz', 'neon_wasp', 'neon_whisper', 'neon_razor', 'lava_titan', 'lava_falcon', 'lava_storm', 'lava_highnoon', 'lava_razor'];
// 스킨 전용 동작 (assets/anim/<스킨 모델>.glb: 뼈 이름표 + 동작, tools/anim 에서 구움). 없는 동작은 총의 원래 동작을 씀
const ANIM_SETS = new Set('carbon tiger sakura ice neon lava gold galaxy aurora halloween platinum damascus obsidian diamond atomic orion darkmatter crimson dragon phoenix aqua'.split(' ')); // 세트마다 다른 꺼내기·살펴보기 (tools/anim/sets.mjs)
export const hasSkinAnim = (key) => ANIM_SETS.has(String(key).split('_')[0]); const SKA = {}, SKA_P = {};
export function loadSkinAnim(key) {
  if (!hasSkinAnim(key)) return Promise.resolve(null); if (SKA[key]) return Promise.resolve(SKA[key]);
  return SKA_P[key] || (SKA_P[key] = loader.loadAsync(`assets/anim/${key}.glb`).then((g) => { const o = {}; for (const c of g.animations) o[c.name] = c; return (SKA[key] = o); }).catch((e) => { console.warn('스킨 동작을 못 불러옴', key, e); delete SKA_P[key]; return null; }));
}
export function preloadSkinModels(pairs, near = []) { let p = Promise.resolve(); for (const [si, vm] of pairs) { const k = skinModelId(si, vm); if (k) p = p.then(() => Promise.all([BAKED.includes(k) && !near.includes(vm) ? keep(`assets/skins/${k}.glb`) : loadSkinModel(k).catch(() => {}), loadSkinAnim(k)])); } return p; } // near: 곧 들 총만 풀어 두고 나머지는 파일만
export function readyGun(vm, si) { const k = skinModelId(si, vm); loadModel(vm).catch(() => {}); if (k) { loadSkinModel(k).catch(() => {}); loadSkinAnim(k); } } // 지금 가진 다른 무기: 바꿔 들 때 기다리지 않게 미리
const isFit = (o) => { for (let p = o; p; p = p.parent) if (/^(fit_|part_)/.test(p.name || '')) return true; return false; };
const WORN = new WeakMap(); // root → { hidden, added, nodes, gk } (userData 에는 열쇠 문자열만: 복제해도 안전)
export const skinNodesOf = (root) => (root && WORN.get(root)) || null;
// 총마다 붙은 잔탄 화면 (모델의 ammo_screen 판, 구조 스킨은 ammo 부품): 남은 탄 수와 충전 막대
const SCR = new WeakMap(); // 판 → 화면
export function ammoScreen(root, id) {
  const W = skinNodesOf(root), o = root && (W ? (W.nodes.ammo || [])[0] : root.getObjectByName('ammo_screen')); if (!o) return null; if (SCR.has(o)) return SCR.get(o);
  const c = document.createElement('canvas'); c.height = 96; c.width = Math.round(96 * (o.userData.w || 26) / (o.userData.h || 10)); const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.flipY = false; tex.anisotropy = 4;
  o.material = new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }); o.material.name = 'ammo_live';
  const k = { c, g: c.getContext('2d', { willReadFrequently: true }), tex, acc: (mountOf(root, id) || {}).acc || '#38bdf8', n: -1, mag: -1 }; SCR.set(o, k); return k;
}
export function drawAmmo(k, n, mag) {
  if (k.n === n && k.mag === mag) return; k.n = n; k.mag = mag;
  const { g, c } = k, W = c.width, H = c.height, low = mag > 0 && n <= Math.ceil(mag * 0.25), col = low ? '#ff5a48' : k.acc, f = mag > 0 ? Math.max(0, Math.min(1, n / mag)) : 0;
  g.shadowBlur = 0; g.fillStyle = '#05080b'; g.fillRect(0, 0, W, H); g.globalAlpha = 0.14; g.fillStyle = col; for (let y = 2; y < H; y += 6) g.fillRect(0, y, W, 1.5); g.globalAlpha = 1;
  g.font = `700 ${Math.round(H * 0.74)}px ui-monospace, Menlo, Consolas, monospace`; g.textAlign = 'left'; g.textBaseline = 'middle'; g.shadowColor = col; g.shadowBlur = 12; g.fillStyle = col; g.fillText(String(Math.max(0, n)).padStart(2, '0'), W * 0.06, H * 0.54);
  const tw = g.measureText('00').width, x0 = W * 0.06 + Math.max(tw, g.measureText(String(n)).width) + W * 0.07, N = 8, bw = (W * 0.95 - x0) / N; g.shadowBlur = 6;
  for (let i = 0; i < N; i++) { g.globalAlpha = i < Math.ceil(f * N) ? 1 : 0.18; g.beginPath(); g.moveTo(x0 + bw * i + H * 0.12, H * 0.22); g.lineTo(x0 + bw * (i + 0.62) + H * 0.12, H * 0.22); g.lineTo(x0 + bw * (i + 0.62), H * 0.78); g.lineTo(x0 + bw * i, H * 0.78); g.fill(); }
  g.globalAlpha = 1; k.tex.needsUpdate = true;
}
export function tintAmmo(k, root, id, si) { const c = skinGlow(si) || (mountOf(root, id) || {}).acc || '#38bdf8'; if (k && k.acc !== c) { k.acc = c; k.n = -1; } }
export function showAmmo(g, id, mag, si = 0) { let r = g; g.traverse((o) => { if (WORN.has(o)) r = o; }); const k = ammoScreen(r, id); tintAmmo(k, r, id, si); if (k && k.n < 0) drawAmmo(k, mag, mag); } // 무기고: 가득 찬 화면
// root = 무기 'root' 노드 (1인칭 VM 안 또는 3인칭 복제). key = null 이면 원래 총으로. 바뀌었으면 true (파츠는 다시 붙여야 함)
export function wearSkin(root, key) {
  if (!root) return false;
  const k = key && SKM[key] ? key : null;
  if ((root.userData.skinModel || null) === k) return false;
  const st = WORN.get(root);
  if (st) { for (const n of st.added) if (n.parent) n.parent.remove(n); for (const [n, vis, cat] of st.hidden) { n.visible = vis; if (cat !== undefined) n.userData.cat = cat; } }
  const was = root.userData.skinModel; if (was && WEAR.has(was)) WEAR.get(was).delete(root);
  WORN.delete(root); root.userData.skinModel = null;
  if (!k) return true;
  const hidden = [], added = [], byNode = {};
  root.traverse((o) => { if (!o.isMesh || /^flash/i.test(o.name) || isFit(o)) return; hidden.push([o, o.visible, o.userData.cat]); o.visible = false; delete o.userData.cat; });
  for (const t of SKM[k].nodes) {
    const bone = t.bone === 'root' ? root : root.getObjectByName(t.bone) || root;
    const c = t.obj.clone(true), M = t.obj.matrix.clone();
    if (bone !== root) M.premultiply(restRel(root, bone).invert());
    M.decompose(c.position, c.quaternion, c.scale);
    c.userData = { cat: t.cat, node: t.node, skin: k }; if (t.w) { c.userData.w = t.w; c.userData.h = t.h; } c.name = 'skin_' + (t.node || t.cat);
    bone.add(c); added.push(c);
    if (t.node) (byNode[t.node] || (byNode[t.node] = [])).push(c);
  }
  WORN.set(root, { hidden, added, nodes: byNode, gk: null }); root.userData.skinModel = k; if (!k.endsWith('~')) { if (!WEAR.has(k)) WEAR.set(k, new Set()); WEAR.get(k).add(root); }
  return true;
}
export function tickSkins(t) { T.value = t; PULSE.value *= 0.92; }
export function pulseSkin(k = 1) { PULSE.value = Math.max(PULSE.value, k); }
export function skinFire(k = 0.35) { PULSE.value = Math.min(1.2, PULSE.value + k * 0.3); }
export function setGunAds() {}
export function setGunQuality(q, half) { GQ = q; HALF = !!half; } // 불러오기 전에 정함
// 스킨의 궤적·총구 불꽃 색과 효과 종류 (전작과 같은 표)
const FX_FREE = { desert: { tracer: 0xffd08a, flash: 0xffb45a }, forest: { tracer: 0xbfff8a, flash: 0xd9ff9a }, urban: { tracer: 0xdfe8f2, flash: 0xfff0d0 } };
const FX = {
  carbon: { tracer: 0xff5a4a, flash: 0xff9a80, sfx: 'race', bundle: true }, tiger: { tracer: 0xffa02a, flash: 0xffb040, sfx: 'beast', bundle: true },
  sakura: { tracer: 0xff8fc0, flash: 0xffa6cf, sfx: 'petal', bundle: true }, ice: { tracer: 0x9fe6ff, flash: 0xbfeeff, sfx: 'frost', bundle: true },
  neon: { tracer: 0x19e3ff, flash: 0x7af4ff, sfx: 'cyber', bundle: true }, lava: { tracer: 0xff7a1a, flash: 0xff6a20, sfx: 'magma', bundle: true },
  gold: { tracer: 0xffd84a, flash: 0xffe27a, sfx: 'royal', bundle: true }, galaxy: { tracer: 0xc08cff, flash: 0xd0a0ff, sfx: 'cosmic', bundle: true },
  aurora: { tracer: 0xffffff, flash: 0xd8f4ff, rainbow: true, sfx: 'prism', bundle: true }, halloween: { tracer: 0xa64dff, flash: 0xff8a1a, sfx: 'spooky', bundle: true },
  platinum: { tracer: 0x7fdcff, flash: 0xbfeaff, sfx: 'prime', bundle: true }, damascus: { tracer: 0xffb04a, flash: 0xffd890, sfx: 'blade', bundle: true },
  obsidian: { tracer: 0xc89cff, flash: 0xe0c8ff, sfx: 'shard', bundle: true }, diamond: { tracer: 0xbff0ff, flash: 0xeaf8ff, sfx: 'crystal', bundle: true },
  atomic: { tracer: 0xff6a1a, flash: 0xffa040, sfx: 'reactor', bundle: true }, orion: { tracer: 0xffffff, flash: 0xe0e8ff, rainbow: true, sfx: 'star', bundle: true },
  darkmatter: { tracer: 0xb05cff, flash: 0xd08aff, sfx: 'void', bundle: true }, crimson: { tracer: 0xff6a1a, flash: 0xffa050, sfx: 'mecha', bundle: true },
  dragon: { tracer: 0xff2a1a, flash: 0xff6a40, sfx: 'dragon', bundle: true }, phoenix: { tracer: 0xffb040, flash: 0xffd080, sfx: 'phoenix', bundle: true },
  aqua: { tracer: 0x4ae8ff, flash: 0xa8f4ff, sfx: 'aqua', bundle: true },
};
export function skinFx(skin) { const id = SKINS[skin] && SKINS[skin].id; return FX[id] || FX_FREE[id] || null; }

// ── 3인칭·무기고용 총 ─────────────────────────────────────
// 바로 돌려주고, 모델이 아직 없으면 다 받는 대로 채운다. grip·fore·muzzle·sight 는 총 묶음 기준 [x, y, z] (총구 -Z)
export function makeGun(wi, skin = 0, parts = null, lv = 1, hi = false) { // hi: 무기고처럼 크게 보는 곳은 1인칭과 같은 모델
  const W = WEAPONS[wi] || WEAPONS[1], id = W.vm2, f = FIT[id] || FIT.hx9;
  const group = new THREE.Group(), inner = new THREE.Group(); group.add(inner);
  const conv = f.knife ? (v) => v : toG;
  if (!f.knife) inner.rotation.x = -Math.PI / 2;
  const mn = conv(f.min), mx = conv(f.max);
  const box = new THREE.Box3(new THREE.Vector3(Math.min(mn[0], mx[0]), Math.min(mn[1], mx[1]), Math.min(mn[2], mx[2])), new THREE.Vector3(Math.max(mn[0], mx[0]), Math.max(mn[1], mx[1]), Math.max(mn[2], mx[2])));
  const plan = planOf(id, wi, parts), fx = skinFx(skin), bundle = !!(fx && fx.bundle);
  if (plan.muzY != null) box.expandByPoint(new THREE.Vector3(0, 0, -plan.muzY)); // 소음기·장총열로 길어진 만큼
  group.userData.box = box;
  const muz = plan.muzY != null ? [0, plan.muzY, f.muzzle[2]] : f.muzzle;
  const info = { group, grip: conv(f.grip), fore: conv(f.fore), muzzle: conv(muz), sight: conv(f.sight) || [0, (box.max.y + conv(f.muzzle)[1]) * 0.5, 0], adsZ: 0, aura: null, wi, skin, emitter: null };
  let resolve; info.ready = group.userData.ready = new Promise((r) => (resolve = r));
  const fit = (cl) => { // 파츠 붙이고 스킨 (파츠 스킨 Lv.3 은 파츠 재질에도 무늬)
    const fi = fitParts(cl, id, wi, parts, { skin, lv, bundle, beam: true, acc: skinGlow(skin) }); info.emitter = fi.emitter;
    applySkin(cl, skin);
    if (hi || GQ !== 'low') { const sid = !f.knife && hasKit(SKINS[skin] && SKINS[skin].id) ? SKINS[skin].id : null, k = () => fitKit(cl, id, wi, parts, sid, false, hi, !!key); if (sid && (hi || !key)) kitsReady() ? k() : loadKits().then(k, () => {}); }
    group.updateMatrixWorld(true);
    const inv = new THREE.Matrix4().copy(group.matrixWorld).invert(), rel = new THREE.Matrix4(), g = new THREE.Box3(), t = new THREE.Box3();
    const vis = (o) => { for (let p = o; p && p !== group; p = p.parent) if (!p.visible) return false; return true; };
    inner.traverse((o) => { if (!o.isMesh || o.name === 'laser_beam' || !vis(o)) return; o.geometry.boundingBox || o.geometry.computeBoundingBox(); g.union(t.copy(o.geometry.boundingBox).applyMatrix4(rel.multiplyMatrices(inv, o.matrixWorld))); });
    if (!g.isEmpty()) group.userData.box = g; // 실제 크기 (파츠 포함, 레이저 빛줄기는 뺌)
  };
  const key0 = skinModelId(skin, id), key = key0 && !hi ? loKey(key0) : key0;
  const fill = (m) => {
    const cl = m.pristine.clone(true); cl.position.set(0, 0, 0); cl.quaternion.identity(); cl.scale.set(1, 1, 1); cl.traverse((o) => { if (/^flash/i.test(o.name)) o.visible = false; });
    inner.add(cl);
    const go = () => {
      if (key && wearSkin(cl, key)) unfit(cl); // 구조 스킨: 모양이 바뀐 부품에 파츠를 다시 맞춤
      if (partsReady() || !(parts && parts.length)) { fit(cl); resolve(info); }
      else { applySkin(cl, skin); loadParts().then(() => { fit(cl); resolve(info); }, () => resolve(info)); }
    };
    if (key && !skinModelReady(key)) { applySkin(cl, skin); loadSkinModel(key).then(go, go); } else go();
  }; // 총구 불꽃 모델은 숨김 (3인칭 불꽃은 avatar.js 의 그림)
  const have = hi ? cache[id] : lite[id]; if (have) { if (hi) touch(id); fill(have); } else if (id) (hi ? loadModel : loadLite)(id).then(fill, () => resolve(info));
  return info;
}
// 모델 크기 (모델을 아직 못 받았어도 잰 값으로)
export function gunBox(group) {
  const b = group.userData && group.userData.box;
  if (b) return b.clone().applyMatrix4(new THREE.Matrix4().makeScale(group.scale.x, group.scale.y, group.scale.z));
  return new THREE.Box3().setFromObject(group);
}
