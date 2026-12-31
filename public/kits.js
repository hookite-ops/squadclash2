// SQUAD CLASH 2 — 스킨 장식: 어떤 총에든 붙는 입체 장식 (assets/kits.glb · tools/blender/skins/kits.py 로 만듦)
// 자리: side 옆면 양쪽(왼쪽은 뒤집음) · muz 총구 고리 · orb 총열 둘레. 움직임(flap 날갯짓 · spin 돌기 · bob 흔들림)은 그리기 직전에 계산해서 따로 등록할 것이 없음
import * as THREE from './vendor/three.module.js';
import { GLTFLoader } from './vendor/addons/loaders/GLTFLoader.js';
import { sturdy } from './retry.js';
import { MeshoptDecoder } from './vendor/addons/libs/meshopt_decoder.module.js';
import { WEAPONS } from './shared.js';
import { SKDEF, T, PULSE, patchSkin } from './skinfx.js';
import { restRel, flat, mountOf, planOf } from './attach.js';

// 총마다 옆 장식이 붙는 곳 (m, 오른쪽 옆면). tools 의 자리 재기로 구한 평평한 면
const ANC = {"hx9": {"x": 0.0125, "y": 0.085, "z": 0.066, "bone": "slide"}, "swarm": {"x": 0.0125, "y": 0.09, "z": 0.066, "bone": "slide"}, "whisper": {"x": 0.0117, "y": 0.08, "z": 0.062, "bone": "slide"}, "punk": {"x": 0.0185, "y": 0.125, "z": 0.054, "bone": "barrels"}, "highnoon": {"x": 0.017, "y": 0.095, "z": 0.066, "bone": "root"}, "wasp": {"x": 0.0172, "y": 0.055, "z": 0.07, "bone": "root"}, "mist": {"x": 0.0173, "y": 0.05, "z": 0.066, "bone": "root"}, "hammer": {"x": 0.0184, "y": 0.125, "z": 0.054, "bone": "root"}, "tempest": {"x": 0.0203, "y": 0.125, "z": 0.07, "bone": "root"}, "hail": {"x": 0.0209, "y": 0.18, "z": 0.07, "bone": "root"}, "sentinel": {"x": 0.0196, "y": 0.135, "z": 0.07, "bone": "root"}, "nightfall": {"x": 0.0192, "y": 0.155, "z": 0.066, "bone": "root"}, "titan": {"x": 0.0196, "y": 0.17, "z": 0.058, "bone": "root"}, "falcon": {"x": 0.0196, "y": 0.15, "z": 0.07, "bone": "root"}, "rail": {"x": 0.021, "y": 0.195, "z": 0.07, "bone": "root"}, "storm": {"x": 0.0232, "y": 0.175, "z": 0.07, "bone": "root"}, "blitz": {"x": 0.0269, "y": 0.15, "z": 0.07, "bone": "root"}};
// 총열 둘레 장식: y 자리 · s 크기 (없으면 총구에서 계산)
const ORB = {};
const SC = { side: 0.8, smg: 1.15 }, BIG = 1.42, XS = { ice: 1.25, obsidian: 1.22, platinum: 1.28, lava: 1.25, halloween: 1.15, aurora: 1.15, gold: 1.2, diamond: 1.15, aqua: 1.25, crimson: 1.25, darkmatter: 1.2, dragon: 1.2, tiger: 1.15, neon: 1.15, galaxy: 1.15, orion: 1.1 }; // 옆 장식 크기 (권총 · 기관단총 · 그 밖)
const OPEN = { std: [0.6, 0.66], ice: [0.42, 0.62], lava: [0.42, 0.62], damascus: [0.1, 0.3], atomic: [0, 0.06], orion: [0.3, 0.45], galaxy: [0.2, 0.45], sakura: [0.12, 0.2], tiger: [0.35, 0.5], carbon: [0.12, 0.2], neon: [0.5, 0.5], darkmatter: [0.45, 0.62], dragon: [0.62, 0.6], platinum: [0.62, 0.56], gold: [0.55, 0.5], diamond: [0.4, 0.5] }; // 옆 장식을 바깥으로 펼친 각도 [눕힘, 뒤에서 바깥으로]: 1인칭에서 넓은 면이 보이게
export const FOLD = { value: 0 }; // 1인칭 정조준: 옆 장식을 뒤로 접음
const loader = sturdy(new GLTFLoader()); loader.setMeshoptDecoder(MeshoptDecoder);
let LIB = null, LIBP = null, ENVF = () => null;
export const kitsReady = () => !!LIB;
export const hasKit = (skin) => !!SKDEF[skin] && SKDEF[skin].mode > 1;
export function loadKits(envFn) {
  if (envFn) ENVF = envFn;
  return LIBP || (LIBP = loader.loadAsync('assets/kits.glb').then((g) => {
    const L = {}; for (const o of g.scene.children) if (o.isMesh) { flat(o); const u = o.userData; ((L[u.skin] || (L[u.skin] = {}))[u.slot] || (L[u.skin][u.slot] = [])).push({ geo: o.geometry, anim: u.anim, mat: u.mat }); }
    return (LIB = L);
  }).catch((e) => { console.warn('스킨 장식을 못 불러옴', e); LIBP = null; throw e; }));
}

// ── 재질 ─────────────────────────────────────────────────
// 수정: 색 · 불투명도 · 속빛 세기
const GEM = { ice: ['#7cc8f4', 0.86, 0.5], diamond: ['#dff0ff', 1, 0.55], gold: ['#ff1f3c', 1, 0.8], aurora: ['#1fd6a4', 0.6, 0.7], obsidian: ['#0c0712', 1, 0.5], darkmatter: ['#12061f', 1, 0.7], atomic: ['#c8ffc0', 0.2, 0.15], aqua: ['#5fe8ff', 0.85, 0.7], crimson: ['#ff4a2a', 1, 0.7] };
const MATS = {}, col = (a) => new THREE.Color().fromArray(a);
const POS = (sh) => { sh.vertexShader = 'varying vec3 vKp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvKp = position * 1000.;'); };
function glow(c, k) { // 흐르는 빛
  const m = new THREE.MeshStandardMaterial({ color: 0x050505, metalness: 0, roughness: 0.4, emissive: c, emissiveIntensity: k });
  m.onBeforeCompile = (sh) => { sh.uniforms.uT = T; sh.uniforms.uPl = PULSE; POS(sh); sh.fragmentShader = 'uniform float uT, uPl; varying vec3 vKp;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance *= (.62 + .75 * pow(.5 + .5 * sin(vKp.y * .09 + vKp.z * .03 + uT * 3.2), 3.)) * (1. + uPl * 1.4);'); };
  m.customProgramCacheKey = () => 'sc2kitglow'; return m;
}
function gem(id, D) { // 속이 비치는 수정: 면마다 다르게 꺾인 빛이 반짝임
  const [c, op, k] = GEM[id] || ['#cfe8ff', 1, 0.5], m = new THREE.MeshStandardMaterial({ color: c, metalness: 0.15, roughness: 0.06, transparent: op < 1, opacity: op, envMapIntensity: 1.3 });
  m.onBeforeCompile = (sh) => { sh.uniforms.uT = T; sh.uniforms.uPl = PULSE; sh.uniforms.uGa = { value: col(D.g) }; sh.uniforms.uGb = { value: col(D.h) }; sh.uniforms.uK = { value: k * Math.max(1, D.gi) * 0.55 }; POS(sh);
    sh.fragmentShader = 'uniform float uT, uPl, uK; uniform vec3 uGa, uGb; varying vec3 vKp;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
{ vec3 kv = normalize(vViewPosition); float nv = abs(dot(normal, kv)); vec3 rr = refract(-kv, normal, .45); float a = pow(.5 + .5 * sin(dot(rr, vec3(15., 11., 19.)) + vKp.y * .05), 5.), b = pow(.5 + .5 * sin(dot(rr, vec3(-9., 23., 7.)) * 1.7 + uT * .8), 9.);
totalEmissiveRadiance += (uGa * (.10 + .55 * a) + uGb * (b * .8 + .75 * pow(1. - nv, 3.))) * uK * (1. + uPl); }`); };
  m.customProgramCacheKey = () => 'sc2kitgem'; return m;
}
function matsOf(id) {
  if (MATS[id]) return MATS[id];
  const D = SKDEF[id], std = (c, metalness, roughness) => new THREE.MeshStandardMaterial({ color: c instanceof THREE.Color ? c : col(c), metalness, roughness }), K = {};
  K.a = patchSkin(std(new THREE.Color(0.8, 0.8, 0.8), 0, 0.36), id); K.t = std(D.t, 0.95, 0.22); K.f = std(col(D.f).multiplyScalar(1.6), 0.75, 0.4); K.b = std(D.b, 0.45, 0.3); K.c = std(D.c, 0.6, 0.28);
  K.g = glow(col(D.g), 1.5 + D.gi * 0.35); K.h = glow(col(D.h), 1.4 + D.gi * 0.3); K.x = gem(id, D);
  const e = ENVF(); for (const k in K) { const m = K[k]; m.name = 'kit_' + k; if (e) { m.envMap = e; if (k !== 'x') m.envMapIntensity = 0.9; } }
  if (e) MATS[id] = K; return K;
}

// ── 움직임 ───────────────────────────────────────────────
const AX = { atomic: { spin2: 64, spin3: -64 }, orion: { spin: 24, spin2: -58 } }, SP = { spin: 0.9, spin2: -1.35, spin3: 1.7 }; // 기울어진 고리는 제 축으로 돔 (X 축으로 기운 각도)
const Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1), AC = new Map(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _v = new THREE.Vector3(), _s = new THREE.Vector3(1, 1, 1);
let lastT = 0, phase = 0;
function animM(skin, a, fp) {
  if (T.value !== lastT) { const d = T.value - lastT; phase += (d > 0 && d < 0.2 ? d : 0) * (1 + PULSE.value * 6); lastT = T.value; }
  const key = skin + a + fp; let c = AC.get(key); if (!c) AC.set(key, (c = { m: new THREE.Matrix4(), t: -1, ax: new THREE.Vector3(0, 1, 0) }));
  const t = T.value, f = fp === 1 ? FOLD.value : 0; if (c.t === t && c.f === f) return c.m; c.t = t; c.f = f; _v.set(0, 0, 0);
  if (SP[a]) { const d = ((AX[skin] || {})[a] || 0) * Math.PI / 180; c.ax.set(0, Math.cos(d), Math.sin(d)); _q.setFromAxisAngle(c.ax, phase * SP[a]); }
  else if (a === 'bob') { _q.setFromAxisAngle(Y, 0.05 * Math.sin(t * 1.4)); _v.set(0, 0, 0.0008 * Math.sin(t * 1.7)); }
  else { const O = OPEN[skin] || OPEN.std, fl = a === 'side flap', k = fp === 2 ? 0.42 : 1 - f, w = fl ? 0.1 * Math.sin(t * 1.9) + PULSE.value * 0.22 : 0.012 * Math.sin(t * 1.3); // 옆 장식: 펼친 자세 + 날갯짓, 정조준하면 총에 붙게 접음
    _q.setFromAxisAngle(Y, (O[0] + w) * k); _q.multiply(_q2.setFromAxisAngle(Z, (O[1] + (fl ? 0.07 * Math.sin(t * 1.9 - 0.7) : 0)) * k - 0.16 * f)); if (a === 'side bob') _v.set(0.002 + 0.001 * Math.sin(t * 1.7), 0, 0); }
  c.m.compose(_v, _q, _s); return c.m;
}

// ── 떠다니는 입자 (1인칭·무기고): 불씨 · 눈 · 꽃잎 · 별빛 · 물방울 ─────────────
// kind 0 불씨 1 반짝임 2 꽃잎 3 눈 4 물방울 · n 개수 · 크기(mm) · 위로 흐르는 속도 · 뒤로 흐르는 속도
const MOTE = { lava: [0, 46, 2.2, 34, 26], phoenix: [0, 60, 2.6, 42, 46], dragon: [0, 50, 2.3, 36, 34], crimson: [0, 26, 1.6, 26, 40], halloween: [0, 30, 2.6, 20, 12], ice: [3, 44, 3.2, -14, 12], sakura: [2, 26, 6.5, -16, 26], gold: [1, 34, 4.2, 6, 6], platinum: [1, 26, 4, 5, 8], diamond: [1, 40, 5, 4, 4], damascus: [0, 22, 1.7, 22, 22], galaxy: [1, 46, 3.6, 5, 12], aurora: [1, 34, 3.8, 14, 14], orion: [1, 40, 4.4, 4, 9], darkmatter: [0, 44, 2.6, -18, 18], obsidian: [0, 28, 2.2, 14, 14], atomic: [4, 30, 3, 24, 5], neon: [1, 22, 3.2, 10, 40], aqua: [4, 38, 3.6, 22, 12] };
const GEO = {}, MMAT = {}, PXS = { value: 700 };
function motes(id, y1, z0, fp) {
  const [kind, n, size, up, back] = MOTE[id], D = SKDEF[id]; let g = GEO[n];
  if (!g) { g = GEO[n] = new THREE.BufferGeometry(); const a = new Float32Array(n * 3); let r = 7; for (let i = 0; i < n * 3; i++) { r = (r * 16807) % 2147483647; a[i] = r / 2147483647; } g.setAttribute('position', new THREE.BufferAttribute(a, 3)); }
  const key = id + (fp ? 1 : 0); let m = MMAT[key];
  if (!m) m = MMAT[key] = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: kind === 2 ? THREE.NormalBlending : THREE.AdditiveBlending, uniforms: { uT: T, uP: PULSE, uF: fp ? FOLD : { value: 0 }, uPx: PXS, uG: { value: col(D.g) }, uH: { value: col(kind === 2 ? D.b : D.h) }, uL: { value: new THREE.Vector4(y1, z0, size, 0) }, uV: { value: new THREE.Vector2(up, back) } },
    vertexShader: `uniform float uT, uP, uF, uPx; uniform vec4 uL; uniform vec2 uV; varying float vA, vR, vH; void main(){ vec3 s = position; float life = 1.6 + 2.2 * s.x, t = uT / life + s.y * 7. + s.z * 3., k = fract(t), id = floor(t); vec3 h = fract(sin(vec3(id * 12.9 + s.x * 78.2, id * 39.3 + s.y * 11.1, id * 7.7 + s.z * 47.)) * 43758.5);
      float side = h.x < .72 ? -1. : 1.; vec3 p = vec3(side * mix(.016, .03, h.z), mix(-.05, uL.x, h.y), uL.y + mix(-.03, .028, h.z)); p += vec3(side * (.012 + .03 * k) + .006 * sin(uT * 2.3 + s.x * 40.), -uV.y * .001 * k * life * .6, uV.x * .001 * k * life * .8); p.z += .004 * sin(uT * 3.1 + s.y * 50.);
      vA = smoothstep(0., .15, k) * smoothstep(1., .55, k) * (.6 + .4 * sin(uT * (5. + 6. * s.z) + s.x * 90.)) * (1. - .85 * uF) * (1. + uP); vR = uT * (1. + s.y * 2.) + s.z * 6.28; vH = s.x; vec4 mv = modelViewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv; float sc = length(modelViewMatrix[0].xyz); gl_PointSize = clamp(uL.z * .0023 * sc * (.55 + .9 * s.y) * uPx * projectionMatrix[1][1] / -mv.z, 1., 60.); }`,
    fragmentShader: `uniform vec3 uG, uH; varying float vA, vR, vH; void main(){ vec2 p = gl_PointCoord * 2. - 1.; float c = cos(vR), s = sin(vR), l = length(p), a = 0.; vec2 q = mat2(c, s, -s, c) * p; vec3 k = mix(uG, uH, vH);
      ${kind === 1 ? 'a = smoothstep(.12, 0., min(abs(p.x), abs(p.y))) * smoothstep(1., .1, l) + smoothstep(.3, 0., l); k *= 2.2;' : kind === 2 ? 'q.x *= 1.6 + .8 * sin(vR * 1.7); a = smoothstep(.06, -.06, length(vec2(q.x, q.y + .2 * q.x * q.x)) - .78 + .3 * smoothstep(.18, 0., abs(q.x)) * step(0., q.y)); k = mix(uH, vec3(1.), .25 + .3 * q.y);' : kind === 3 ? 'float an = atan(q.y, q.x); a = smoothstep(.16, .02, abs(sin(an * 3.)) * l) * smoothstep(1., .75, l) + smoothstep(.25, 0., l); k = mix(k, vec3(1.), .5) * 1.5;' : kind === 4 ? 'a = smoothstep(.16, 0., abs(l - .74)) * .9 + smoothstep(.2, 0., length(p - vec2(-.3, -.34))) + .12 * step(l, .74); k *= 1.5;' : 'a = pow(max(0., 1. - l), 1.6); k *= 2.6 + 3. * smoothstep(.5, 0., l);'}
      gl_FragColor = vec4(k, a * min(vA, 1.3)); if (gl_FragColor.a < .01) discard;
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` });
  m.uniforms.uL.value.set(y1, z0, size, 0);
  const o = new THREE.Points(g, m); o.name = 'part_kit_motes'; o.frustumCulled = false; o.renderOrder = 6; o.onBeforeRender = (r) => { PXS.value = r.getRenderTarget() ? r.getRenderTarget().height * 0.5 : r.domElement.height * 0.5; }; return o;
}

// ── 붙이기 ───────────────────────────────────────────────
const ON = new WeakMap(); // root → { key, added }
export function dropKit(root) { const o = ON.get(root); if (o) { for (const g of o.added) if (g.parent) g.parent.remove(g); ON.delete(root); } }
// 모양까지 바뀐 스킨은 입자만 (only = true)
// root 무기 'root' 노드 · id 모델 · wi 무기 번호 · skin 스킨 이름(null 이면 뗌) · fp 1인칭
export function fitKit(root, id, wi, parts, skin, fp = false, near = fp, only = false) {
  if (!root) return;
  const M = mountOf(root, id), A = ANC[id], L = LIB && skin && LIB[skin], key = L && M ? skin + ':' + (parts || []).join('.') + (near ? 'n' : '') + (only ? 'o' : '') : '', old = ON.get(root);
  if (old && old.key === key) return; dropKit(root); if (!key) return;
  const pose = fp ? 1 : near ? 2 : 0, added = [], K = matsOf(skin), cat = WEAPONS[wi].cat, pistol = cat === 'side', S = (SC[cat] || BIG) * (XS[skin] || 1), P = planOf(id, wi, parts), mz = M.muz;
  const put = (slot, bone, x, y, z, s, flip) => {
    if (!L[slot]) return; const b = bone && bone !== 'root' ? root.getObjectByName(bone) || root : root, h = new THREE.Group(), m = new THREE.Matrix4().makeTranslation(x, y, z);
    if (b !== root) m.premultiply(restRel(root, b).invert()); h.name = 'part_kit_' + slot; m.decompose(h.position, h.quaternion, h.scale); const g = new THREE.Group(); g.scale.set(flip ? -s : s, s, s); h.add(g);
    for (const q of L[slot]) {
      const o = new THREE.Mesh(q.geo, K[q.mat] || K.f); o.name = 'part_kit'; o.frustumCulled = o.castShadow = o.receiveShadow = false; if (K[q.mat] && K[q.mat].transparent) o.renderOrder = 2;
      const an = q.anim === 'base' ? '' : slot === 'side' && !SP[q.anim] ? ('side ' + q.anim).trim() : q.anim; if (an) o.onBeforeRender = function () { this.matrixWorld.multiplyMatrices(this.parent.matrixWorld, animM(skin, an, pose)); };
      g.add(o);
    }
    b.add(h); added.push(h);
  };
  if (near && MOTE[skin]) { const o = motes(skin, P.muzY != null ? P.muzY * 0.8 : 0.25, 0.062, fp); root.add(o); added.push(o); }
  if (only) { ON.set(root, { key, added }); return; }
  if (A) { put('side', A.bone, A.x - 0.0004, A.y, A.z + 0.004, S, false); put('side', A.bone, -A.x + 0.0004, A.y, A.z + 0.004, S, true); }
  const xs = mz.multi, r = xs ? mz.r + Math.abs(xs[0]) : mz.r, ks = Math.max(pistol ? 0.8 : 0.85, (r + 0.0008) / 0.0105), open = mz.end - mz.y0 < 0.004, y0 = pistol && !xs && !open ? mz.y0 : open ? P.baseY - (pistol ? -0.007 : 0.003) : P.baseY;
  put('muz', mz.bone, 0, y0 + (pistol && !open ? 0.004 : 0), mz.z, ks);
  const o = ORB[id] || {}, free = M.bar && !pistol && M.bar.y1 - M.bar.y0 > 0.09; put('orb', mz.bone, 0, o.y || (free ? y0 - 0.052 : y0 + (pistol ? 0.018 : 0.026)), mz.z, o.s || (pistol ? 0.76 : cat === 'smg' ? 0.95 : 1.12));
  ON.set(root, { key, added });
}
