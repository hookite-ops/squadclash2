// 스킨 표면 셰이더: 총을 장갑판 · 뼈대 · 고무 · 테두리로 나눠 저마다 다른 재질을 입히고, 무늬가 실제로 파이고(높낮이) 움직인다.
// 좌표 P 는 무기 기준 mm (x 오른쪽 · y 총구 · z 위). 결과: gC 색 · gM 금속 · gR 거칠기 · gE 빛 · gH 높낮이(mm)
import * as THREE from './vendor/three.module.js';

const hx = (s) => { const c = new THREE.Color(s); return [c.r, c.g, c.b]; };
// mode 무늬 · a b c 장갑판 색 · f 뼈대 색 · t 테두리 색 · tk 테두리 세기 · g h 빛 색 두 가지 · gi 빛 세기 · rim 윤곽 빛
const D = (mode, a, b, c, f, t, tk, g, h, gi, rim) => ({ mode, a: hx(a), b: hx(b), c: hx(c), f: hx(f), t: hx(t), tk, g: hx(g), h: hx(h), gi, rim });
export const SKDEF = {
  std: { mode: 0 },
  desert: D(1, '#c9a876', '#8c6f48', '#5b472f', '#2c2620', '#7a6242', 0.5, '#000000', '#000000', 0, 0),
  forest: D(1, '#56683c', '#2f3d24', '#8a7a50', '#1c211a', '#6f7a4c', 0.5, '#000000', '#000000', 0, 0),
  urban: D(1, '#a9b0ba', '#565d68', '#23272e', '#1a1c20', '#8d95a0', 0.5, '#000000', '#000000', 0, 0),
  carbon: D(2, '#0c0d10', '#2a2d33', '#d0121c', '#131418', '#d0121c', 0.9, '#ff2030', '#ff7a4a', 2.2, 0.12),
  tiger: D(3, '#e2600a', '#0c0705', '#f3d6a4', '#1a120c', '#e2a63a', 1, '#ff8a1a', '#ffd070', 1.1, 0.1),
  sakura: D(4, '#fbe3ea', '#f28fb2', '#ffffff', '#5b2a3e', '#e6b46a', 1, '#ff7fb4', '#ffd3e2', 1.0, 0.16),
  ice: D(5, '#3f9fdc', '#d9f3ff', '#0d3a66', '#14304a', '#c9f0ff', 0.8, '#4ac6ff', '#c8f4ff', 1.7, 0.4),
  neon: D(6, '#07090f', '#10141f', '#19e3ff', '#0b0d14', '#19e3ff', 0.7, '#12dfff', '#ff2fb4', 3.0, 0.22),
  lava: D(7, '#17100e', '#2c1b15', '#ff6a10', '#120d0c', '#5a1c0a', 0.7, '#ff2c00', '#ff9a14', 2.7, 0.22),
  gold: D(8, '#f0b33c', '#3a2408', '#fff0b8', '#15110b', '#ffd35e', 1, '#ffc23a', '#fff2c0', 0.5, 0.14),
  galaxy: D(9, '#160830', '#7a2be0', '#ff5ac8', '#120a20', '#b48cff', 0.9, '#8a3cff', '#ff6ad0', 1.7, 0.3),
  aurora: D(10, '#06131f', '#12e0a0', '#8a4dff', '#0a1420', '#9fffe0', 0.8, '#1effa8', '#9a5cff', 2.2, 0.26),
  halloween: D(11, '#160a20', '#ff7a0a', '#2c1240', '#120a18', '#8a3cff', 0.9, '#ff7a10', '#a03cff', 2.6, 0.24),
  platinum: D(12, '#dfe6ee', '#9fb0c4', '#ffffff', '#3a424e', '#ffffff', 1, '#7fdcff', '#e6b8ff', 1.8, 0.24),
  damascus: D(13, '#c3c7cf', '#33363d', '#8e0f16', '#4a0a0f', '#e0a83c', 1, '#ff7a1a', '#ffd070', 1.6, 0.12),
  obsidian: D(14, '#08070c', '#1c1428', '#b04cff', '#0b0910', '#7a35c8', 0.8, '#a02cff', '#ff6af0', 3.0, 0.34),
  diamond: D(15, '#cfe6f8', '#f6fbff', '#8fc6f0', '#4a5e74', '#ffffff', 1, '#bfeaff', '#ffffff', 1.3, 0.42),
  atomic: D(18, '#1d2620', '#0c110d', '#e6c21a', '#12150f', '#e6c21a', 0.9, '#3cff3a', '#d8ff5a', 3.0, 0.28),
  orion: D(17, '#04091c', '#123a8c', '#e8c46a', '#0a1024', '#e8c46a', 1, '#5aa4ff', '#ffffff', 2.2, 0.28),
  darkmatter: D(16, '#030206', '#2a0a4a', '#c05cff', '#08060d', '#8a3cff', 0.9, '#8f1cff', '#f0b0ff', 3.0, 0.5),
  crimson: D(19, '#b40d18', '#e6e9ec', '#1c1d21', '#202126', '#e09a22', 1, '#ff7a1a', '#ffd070', 2.8, 0.14),
  dragon: D(21, '#1a0c0c', '#8e1016', '#e0a03a', '#120c0c', '#c8871f', 1, '#ff3208', '#ffb030', 3.2, 0.32),
  phoenix: D(22, '#ffcf5a', '#ff6a10', '#b3100a', '#3a1006', '#ffd35e', 1, '#ff5a0a', '#ffd860', 2.8, 0.36),
  aqua: D(20, '#14a8cc', '#f2f8fa', '#0c2a3c', '#123044', '#d8f6ff', 0.9, '#2af0ff', '#baffff', 2.6, 0.24),
};

const GLSL = /* glsl */`
uniform int uMode; uniform vec3 uA, uB, uC, uF, uTr, uG, uH; uniform float uTk, uGI, uRim, uT, uPulse, uLeg; // uLeg 구조 스킨: 구운 색은 그대로 두고 검은 옻칠에만 살아 있는 비늘
varying vec3 vSkP, vSkN, vSkV;
vec3 gC, gE; float gM, gR, gH, gFl = 1.;
float h1(vec2 p){ vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
vec2 h2(vec2 p){ vec3 q = fract(vec3(p.xyx) * vec3(.1031, .1030, .0973)); q += dot(q, q.yzx + 33.33); return fract((q.xx + q.yz) * q.zy); }
float h3(vec3 p){ p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);
  return mix(mix(mix(h3(i), h3(i + vec3(1,0,0)), f.x), mix(h3(i + vec3(0,1,0)), h3(i + vec3(1,1,0)), f.x), f.y),
             mix(mix(h3(i + vec3(0,0,1)), h3(i + vec3(1,0,1)), f.x), mix(h3(i + vec3(0,1,1)), h3(i + vec3(1,1,1)), f.x), f.y), f.z); }
float fb(vec3 p){ return n3(p) * .55 + n3(p * 2.1 + 3.7) * .3 + n3(p * 4.3 + 9.1) * .15; }
// 조각난 판: x 가장자리까지 거리 · yz 칸 번호 · 가운데 방향은 vD
vec2 vD; vec3 cells(vec2 x){ vec2 n = floor(x), f = fract(x), mg = vec2(0.), mr = vec2(0.); float md = 8.;
  for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 g = vec2(i, j), r = g + .12 + .76 * h2(n + g) - f; float d = dot(r, r); if (d < md) { md = d; mr = r; mg = g; } }
  float e = 8.; for (int j = -2; j <= 2; j++) for (int i = -2; i <= 2; i++) { vec2 g = mg + vec2(i, j), r = g + .12 + .76 * h2(n + g) - f; vec2 d = r - mr; if (dot(d, d) > 1e-4) e = min(e, dot(.5 * (mr + r), normalize(d))); }
  vD = mr; return vec3(e, n + mg); }
// 겹친 비늘·깃: x 끝(1)에서 뿌리(0) · y 옆(-1..1) · z 번호 · w 가장자리까지
vec4 scl(vec2 p, float tip){ for (int k = 1; k >= 0; k--) { float i = floor(p.x) - float(k), u = p.x - i, w = p.y + .5 * mod(i, 2.), j = floor(w), v = (w - j - .5) * 2., T = 1.02 + tip * (1. - v * v); if (u < T) return vec4(u / (1. + tip), v, h1(vec2(i, j) + 7.), min(T - u, 1.) ); } return vec4(0.); }
vec4 hexa(vec2 p){ const vec2 s = vec2(1., 1.7320508); vec4 c = floor(vec4(p, p - vec2(.5, 1.)) / s.xyxy) + .5; vec4 h = vec4(p - c.xy * s, p - (c.zw + .5) * s); vec4 r = dot(h.xy, h.xy) < dot(h.zw, h.zw) ? vec4(h.xy, c.xy) : vec4(h.zw, c.zw + .5); vec2 a = abs(r.xy); return vec4(r.xy, .5 - max(a.x, dot(a, vec2(.5, .8660254))), h1(r.zw)); }
vec3 hot(float k){ return uG * min(k * 1.6, 1.) + uH * max(0., k - .45) * 1.5; }
float seg(vec2 p, vec2 a, vec2 b){ vec2 d = b - a; return length(p - a - d * clamp(dot(p - a, d) / dot(d, d), 0., 1.)); }
vec3 spec(float t){ return .5 + .5 * cos(6.2832 * (t + vec3(0., .33, .67))); }
void skinMain(vec3 base, float met, float rgh, float edge, float ao){
  vec3 P = vSkP, N = normalize(vSkN), V = normalize(vSkV); float ndv = abs(dot(N, V)), fw = length(fwidth(P)), near = 1. - smoothstep(.5, 2.2, fw), t = uT;
  vec3 an = abs(N); vec2 s = an.z > .72 ? vec2(P.y, P.x + 60.) : an.y > .8 ? P.xz : vec2(P.y, P.z);
  float L = dot(base, vec3(.2126, .7152, .0722)), sat = max(base.r, max(base.g, base.b)) - min(base.r, min(base.g, base.b));
  float arm = (1. - smoothstep(.12, .4, met)) * (1. - smoothstep(.45, .54, rgh)), acc = smoothstep(.1, .22, sat) * smoothstep(.16, .5, sat / (L + .05)), rub = (1. - smoothstep(.12, .3, met)) * smoothstep(.46, .56, rgh); arm *= 1. - acc; if (uLeg > .5) { acc = 0.; rub = 0.; arm = uLeg > 1.5 ? 0. : smoothstep(.05, .014, L) * smoothstep(.42, .2, rgh) * (1. - smoothstep(.34, .5, met)); }
  float kA = mix(clamp(L / .016, .35, 1.2), clamp(.34 + 1.25 * L, .4, 1.12), smoothstep(.03, .14, L)) * mix(.55, 1., ao), kF = clamp(.6 + L * 9., .5, 2.2) * mix(.5, 1., ao);
  // 뼈대·고무의 바탕
  gC = uF * kF; gM = mix(met, .75, .4); gR = min(1., rgh * 1.08); gE = vec3(0.); gH = 0.; if (rub > .5) { gC = uF * clamp(L / .012, .4, 1.5) * .7; gM = 0.; gR = rgh; } if (uLeg > .5) { gC = base * (uLeg > 1.5 && uLeg < 2.5 ? .8 : 1.15); gM = met; gR = rgh; }
  vec3 c = uA, e = vec3(0.); float m = .2, r = .32, h = 0., tr = uTk;   // 장갑판
  if (uMode == 21 && uLeg > .5) { vec4 q = scl(vec2(-s.x / 21., s.y / 23.), .55); c = mix(uA * .8, uB * .45, .35 * smoothstep(-100., 500., P.y)); c *= 1. - .3 * smoothstep(.10, .03, q.w); m = .55; r = .3; h = q.x * 1.5 - q.y * q.y * .7; tr = 0.; }
  else { m = .3; r = .32; tr = 0.; } // 부품은 스킨의 바탕색 한 가지로만
  // 테두리: 모서리와 파인 줄을 따라 금속 띠
  float ed = smoothstep(.34, .62, edge) * tr; c = mix(c, uTr, ed); m = mix(m, .95, ed); r = mix(r, .2, ed); e *= 1. - .8 * ed;
  if (uLeg < .5) c *= kA; else c *= mix(.45, 1.15, ao); gC = mix(gC, c, arm); gM = mix(gM, m, arm); gR = mix(gR, clamp(r + (rgh - .36) * .5, .04, 1.), arm); gE = e * arm * mix(.4, 1., ao); gH = h * arm * near * (1. - ed); gFl = smoothstep(.5, .15, fwidth(arm) + fwidth(ed));
  // 강조 부품은 빛나는 금속, 뼈대는 모서리만 테두리 색
  float fe = (uLeg > .5 ? 0. : 1.) * (1. - arm) * (1. - acc) * smoothstep(.45, .8, edge) * uTk * .55 * step(rub, .5); gC = mix(gC, uTr * .8, fe); gR = mix(gR, .25, fe);
  if (uLeg > .5) { gC = mix(gC, base, fe); float cv = smoothstep(.62, .2, ao) * (.35 + .65 * edge), fl = fb(vec3(s * .05 - vec2(t * .5, 0.), t * .2)), w = pow(.5 + .5 * sin(s.x * .018 - t * 1.7), 3.); gE += hot(.3 + .9 * fl) * uGI * smoothstep(.45, .1, ao) * (.35 + .65 * w) * .22; }
  if (uMode > 1) { gC = mix(gC, uTr, acc * .85); gM = mix(gM, .9, acc); gR = mix(gR, .2, acc); gE += uG * uGI * .05 * acc; }
  gE += uG * uRim * .35 * pow(1. - ndv, 3.2) * (arm + .35 * (1. - arm)); gE *= 1. + uPulse * 1.5; }
vec3 skinBump(vec3 pos, vec3 n, float fd){ vec3 sx = dFdx(pos), sy = dFdy(pos), r1 = cross(sy, n), r2 = cross(n, sx); float d = dot(sx, r1) * fd, H = gH * .001; vec3 g = sign(d) * (dFdx(H) * r1 + dFdy(H) * r2); g *= min(1., 1.1 * abs(d) / max(length(g), 1e-12)); vec3 o = abs(d) * n - g; return dot(o, o) > 0. ? normalize(mix(n, normalize(o), gFl)) : n; }
`;
const VERT = `varying vec3 vSkP, vSkN, vSkV;\n`;
const VBODY = `#include <begin_vertex>\nvSkP = position * 1000.; vSkN = normal; { mat3 mv3 = mat3(modelViewMatrix); vSkV = -(transpose(mv3) * modelViewMatrix[3].xyz) / dot(mv3[0], mv3[0]) * 1000. - vSkP; }`;
export const T = { value: 0 }, PULSE = { value: 0 };
const UNI = {};
export function uniformsOf(id) {
  if (UNI[id]) return UNI[id];
  const k = SKDEF[id] || SKDEF.std, col = (v) => ({ value: new THREE.Color().fromArray(v || [0, 0, 0]) }), num = (v) => ({ value: v || 0 });
  return (UNI[id] = { uMode: num(k.mode), uA: col(k.a), uB: col(k.b), uC: col(k.c), uF: col(k.f), uTr: col(k.t), uG: col(k.g), uH: col(k.h), uTk: num(k.tk), uGI: num(k.gi), uRim: num(k.rim), uLeg: num(0), uT: T, uPulse: PULSE });
}
export function patchSkin(m, id, legend = 0) { // 재질에 스킨을 입힘. legend: 1 흑룡 · 2 크림슨 (모양까지 구운 스킨)
  const U = legend ? { ...uniformsOf(id), uLeg: { value: legend } } : uniformsOf(id);
  if (legend) soft(m, .6);
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = VERT + sh.vertexShader.replace('#include <begin_vertex>', VBODY);
    sh.fragmentShader = GLSL + sh.fragmentShader
      .replace('#include <map_fragment>', `#include <map_fragment>
float skM = metalness, skR = roughness, skE = 0., skO = 1.;
#ifdef USE_METALNESSMAP
{ vec4 o = texture2D(metalnessMap, vMetalnessMapUv); skM *= o.b; skR *= o.g; skO = o.r; }
#endif
#ifdef USE_NORMALMAP
skE = min(1., length(texture2D(normalMap, vNormalMapUv).xy * 2. - 1.) * 1.35);
#endif

#ifdef USE_MAP
if (uLeg > .5) diffuseColor.rgb = mix(diffuse * texture2D(map, vMapUv, 2.3).rgb, diffuseColor.rgb, .35);
#endif
skinMain(diffuseColor.rgb, skM, skR, skE, skO); diffuseColor.rgb = gC;`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = gR;')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = gM;')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal = skinBump(-vViewPosition, normal, faceDirection);')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += gE;');
  };
  m.customProgramCacheKey = () => 'sc2skin4';
  return m;
}

// 조각해서 구운 스킨을 차분하게: 잔무늬는 흐린 그림과 섞어 큰 색면만 남기고, 표면의 잔 굴곡은 줄임
const CALM = (sh, k) => { sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', `#ifdef USE_MAP\n{ vec4 q0 = texture2D(map, vMapUv, 2.3), q1 = texture2D(map, vMapUv); diffuseColor *= mix(q0, q1, ${k}); }\n#endif`); };
const soft = (m, k) => { if (m.normalMap) m.normalScale.multiplyScalar(k); };

// 조각한 깃털 스킨(불사조): 구운 색은 그대로, 비스듬히 보면 금빛 → 분홍빛으로 어른거리는 깃 윤기

// ── 스킨 전용 총 (모양까지 스킨마다 다른 총: tools/blender/skins/forms.py) ─────────────────────────
// 깔끔하게: 몸체는 앞뒤로 은은하게 변하는 두 색의 큰 면, 강조색은 탄창·장식 한 곳, 무늬는 정한 구역에만 크게, 모서리는 같은 색으로 살짝 밝게 (외곽선 없음)
// 꼭짓점 값 fdat = (그늘, 모서리, 재질 번호, 조각마다 다른 값) · fu = (뒤→앞 0..1, 아래→위 0..1 · 총열 높이가 .5, 탄창, 칼)
// a 앞쪽 색 · b 뒤쪽 색 · s 탄창 · p 재질 3 · q 재질 4(강조) · f 뼈대 · t 금속 장식 · g h 빛 · gi 빛 세기 · k [변하기 시작, 끝, 기울기] · mr [금속, 거칠기] · gem [수정 색, 세기]
const CLEAN = {
  desert: { a: '#b79a6c', b: '#8f7248', s: '#6d5637', p: '#8f7248', q: '#5b472f', f: '#26221d', t: '#6b5a41' },
  forest: { a: '#55653f', b: '#3b4a30', s: '#2c3726', p: '#3b4a30', q: '#7d7150', f: '#1b1f19', t: '#5c6647' },
  urban: { a: '#9aa2ad', b: '#6b737f', s: '#3a4049', p: '#6b737f', q: '#2b2f36', f: '#191b1f', t: '#7d858f' },
  carbon: { a: '#202126', b: '#101114', s: '#b5101a', p: '#2b2d33', q: '#b5101a', f: '#17181b', t: '#6a6e77', g: '#ff2030', h: '#ff5a3a', gi: 1.1, k: [0.1, 0.9, 0], mr: [0.35, 0.3] },
  tiger: { a: '#dd620a', b: '#b04404', s: '#c9560a', p: '#17100c', q: '#e2cba2', f: '#16120f', t: '#c8a468', g: '#ff8a1a', h: '#ffc060', gi: 0.8, k: [0, 0.8, 0], mr: [0.05, 0.38], gem: ['#ffb02a', 0.7] },
  sakura: { a: '#ee9db6', b: '#fbf0ef', s: '#e88fac', p: '#ea9db5', q: '#f6dfe4', f: '#3a2430', t: '#caa27c', g: '#ff7fb4', h: '#ffd3e2', gi: 0.5, k: [0.3, 1, 0], mr: [0.1, 0.24], gem: ['#ff9cc4', 0.4] },
  ice: { a: '#cfeaf9', b: '#2f78ac', s: '#7cc4ea', p: '#a9d8f0', q: '#e6f5fd', f: '#1c3346', t: '#a8cfe4', g: '#4ac6ff', h: '#c8f4ff', gi: 0.9, k: [0.15, 1, 0.5], mr: [0.05, 0.22], gem: ['#3f9fe0', 0.45] },
  neon: { a: '#12151c', b: '#0d0f15', s: '#10141c', p: '#1a1f2a', q: '#0f8ea6', f: '#0c0e13', t: '#2f3946', g: '#12dfff', h: '#ff2fb4', gi: 1.6, mr: [0.3, 0.34] },
  lava: { a: '#1d1614', b: '#161313', s: '#1b1412', p: '#201816', q: '#7c2406', f: '#121010', t: '#4a342c', g: '#ff3a06', h: '#ff9a14', gi: 1.5, mr: [0.05, 0.62] },
  gold: { a: '#e3a93c', b: '#b87d20', s: '#d99b2e', p: '#1b1510', q: '#f0d28a', f: '#16110b', t: '#e0b050', g: '#ffc23a', h: '#fff2c0', gi: 0.4, k: [0, 1, 0], mr: [0.92, 0.3], gem: ['#c8102c', 0.6] },
  galaxy: { a: '#7a44e0', b: '#2a1463', s: '#3a1c8a', p: '#25124f', q: '#a784e8', f: '#110c1e', t: '#8a84ac', g: '#8a3cff', h: '#ff8ad8', gi: 1.1, k: [0.1, 1, 0.2], mr: [0.15, 0.16], gem: ['#b48cff', 0.55] },
  aurora: { a: '#22b894', b: '#5a35c4', s: '#1f9c86', p: '#123047', q: '#1a8f76', f: '#0b121d', t: '#7fb6b0', g: '#1effa8', h: '#9a5cff', gi: 0.8, k: [0.05, 0.95, 0.1], mr: [0.3, 0.24], gem: ['#1fd6a4', 0.5] },
  halloween: { a: '#4a2a6a', b: '#2a173c', s: '#3c2158', p: '#dd6408', q: '#dd6408', f: '#120b18', t: '#8d76a8', g: '#ff7a10', h: '#a03cff', gi: 1.2, mr: [0.1, 0.4], gem: ['#a23cff', 0.6] },
  platinum: { a: '#eef1f5', b: '#b4bdc9', s: '#dde3ea', p: '#7f8b9a', q: '#f7f9fb', f: '#2a3039', t: '#c6d0db', g: '#7fdcff', h: '#e6b8ff', gi: 0.8, k: [0.1, 0.9, 0], mr: [0.6, 0.28] },
  damascus: { a: '#c3cad2', b: '#23252b', s: '#3a3d45', p: '#7e0e14', q: '#7e0e14', f: '#17181b', t: '#dfe4ea', g: '#ff7a1a', h: '#ffd070', gi: 0.6, k: [0, 1, 0], mr: [0.85, 0.3] },
  obsidian: { a: '#3a2158', b: '#17101f', s: '#2c1746', p: '#171020', q: '#4a2486', f: '#0c0a10', t: '#57476f', g: '#a02cff', h: '#ff6af0', gi: 0.9, k: [0.35, 1, 0], mr: [0.25, 0.14], gem: ['#3a1466', 0.6] },
  diamond: { a: '#8fc4ea', b: '#3f7fb8', s: '#6fb0e0', p: '#5f9fd0', q: '#c4e0f4', f: '#22344c', t: '#b9c8d6', g: '#9fdcff', h: '#ffffff', gi: 0.55, k: [0, 1, 0.3], mr: [0.25, 0.14], gem: ['#8fd0ff', 0.35] },
  atomic: { a: '#4a5449', b: '#3a433a', s: '#414a40', p: '#161a17', q: '#dcb40e', f: '#131613', t: '#6c746b', g: '#3cff3a', h: '#d8ff5a', gi: 1.4, mr: [0.2, 0.46], gem: ['#8effa0', 0.5] },
  orion: { a: '#1d4299', b: '#0a1230', s: '#173680', p: '#101c3f', q: '#d4ae58', f: '#0a0f1e', t: '#c8a254', g: '#5aa4ff', h: '#ffffff', gi: 1.1, k: [0.1, 1, 0.1], mr: [0.3, 0.24], gem: ['#8fc0ff', 0.55] },
  darkmatter: { a: '#4b2382', b: '#160c26', s: '#3a1a68', p: '#150b24', q: '#7c3fd0', f: '#08070c', t: '#56407c', g: '#8f1cff', h: '#f0b0ff', gi: 1.4, k: [0.35, 1, 0], mr: [0.3, 0.18], gem: ['#1a0830', 0.6] },
  crimson: { a: '#b50f19', b: '#b50f19', s: '#b50f19', p: '#e6e9ec', q: '#1c1d21', f: '#1e1f23', t: '#8d929b', g: '#ff7a1a', h: '#ffd070', gi: 1.2, mr: [0.2, 0.28], gem: ['#ff4a2a', 0.6] },
  dragon: { a: '#9c1419', b: '#1d0f11', s: '#7a1115', p: '#1c1012', q: '#b8842f', f: '#120c0c', t: '#a87a30', g: '#ff3208', h: '#ffb030', gi: 1.4, k: [0.1, 1, 0], mr: [0.35, 0.3], gem: ['#ff3a14', 0.6] },
  phoenix: { a: '#f2a52a', b: '#b0240a', s: '#d5600f', p: '#c8430c', q: '#ffd888', f: '#33110a', t: '#dfae4c', g: '#ff5a0a', h: '#ffd860', gi: 1.2, k: [0.1, 0.95, 0], mr: [0.45, 0.28], gem: ['#ff6a1a', 0.6] },
  aqua: { a: '#2a70b4', b: '#1b4f86', s: '#2566a6', p: '#e9f0f5', q: '#10293c', f: '#122230', t: '#aebfcd', g: '#2af0ff', h: '#baffff', gi: 1.2, mr: [0.2, 0.24], gem: ['#4fdcff', 0.55] },
};
const FORM = /* glsl */`
uniform mat3 normalMatrix; varying vec4 vFo, vFu; uniform vec3 uCa, uCb, uCs, uCp, uCq, uCf, uCt, uGc; uniform vec4 uK; uniform vec2 uMr; uniform float uGk, uCg; float gX = 0.; vec3 gT = vec3(0.);
float aa(float d, float w){ return smoothstep(w, -w, d); }
void surf(vec3 P, vec3 N, vec3 V, inout vec3 c, inout float m, inout float r){ // 재질 0: 겉 장갑. 무늬 없이 큰 면 하나: 뒤→앞으로 한 번만 은은하게 변하고, 위는 밝고 아래는 깊게
  float u = vFu.x, w = vFu.y, mg = vFu.z, kn = vFu.w; c = mix(uCb, uCa, smoothstep(uK.x, uK.y, u + uK.z * (w - .5))); c = mix(c, uCs, step(.5, mg)); m = uMr.x; r = uMr.y;
  c *= mix(mix(.74, 1.10, smoothstep(.12, .78, w)), 1., kn);
  if (uMode == 5) { float d = n3((P - V * 14.) * .022); c *= .88 + .24 * d; r = mix(.16, .38, smoothstep(.35, .8, N.z * .5 + .5)); } // 얼음: 속으로 갈수록 짙은 한 덩어리
  else if (uMode == 12) c = mix(c, c * (.78 + .4 * spec(abs(dot(N, V)) * .9 + u * .6)), .30 * smoothstep(.5, 1., u)); // 플래티넘: 총구 쪽에만 옅은 무지갯빛 광택
  else if (uMode == 15) { float k = dot(normalize(N + V * .6), V); c *= mix(.72, 1.16, smoothstep(.2, .95, k)) * mix(vec3(1.), .8 + .4 * spec(k * 1.3 + N.y * .6), .14); } // 다이아몬드: 면마다 다른 빛
}
void formMain(){
  int id = int(vFo.b * 15.9375); float ao = vFo.r, ed = vFo.g, rn = vFo.a; vec3 P = vSkP, N = normalize(vSkN), V = normalize(vSkV); float ndv = abs(dot(N, V)), t = uT; gH = 0.; gFl = 1.; gE = vec3(0.);
  vec3 c; float m = 0., r = .5;
  if (id == 0) surf(P, N, V, c, m, r);
  else if (id == 1) { c = uCf * 1.25 + .004; m = .55; r = .42; }
  else if (id == 2) { c = uCt; m = .9; r = .30; }
  else if (id == 3) { c = uCp; m = .25; r = .36; }
  else if (id == 4) { c = uCq; m = .25; r = .34; }
  else if (id == 5 || id == 6) { vec3 g = id == 5 ? uG : uH; c = g * .08; r = .4; gE = g * (.55 + uCg * .75) * (.92 + .08 * sin(t * 1.6)) * mix(.75, 1., ao); }
  else if (id == 7) { c = uCf * .6 + .006; r = .72; }
  else if (id == 8) { c = uGc * (.30 + .5 * n3((P - V * 9.) * .05)); m = .1; r = .12; gX = 1.; }
  else if (id == 9) { c = vec3(.26, .27, .29); m = .9; r = .34; }
  else if (id == 10) { c = vec3(.006); r = .85; }
  else if (id == 11) { c = vec3(.66, .56, .40); r = .46; }
  else { float f = pow(1. - ndv, 2.); c = vec3(.004, .010, .022); m = .2; r = .05; gE = (uG * .12 + vec3(.02, .05, .10)) * (.25 + f); }
  if (id < 5 || id == 7 || id == 9 || id == 11) { c = c * (1. + .45 * ed) + .022 * ed; r = mix(r, r * .8, ed); }
  if (id != 5 && id != 6) c *= mix(vec3(.26), vec3(1.), pow(vec3(smoothstep(0., .88, ao)), vec3(.92, 1., 1.06))); gC = c; gM = m; gR = clamp(r + (1. - ao) * .18, .05, 1.); gE *= mix(.5, 1., ao) * (1. + uPulse * 1.1);
  if (id < 5 || id == 8) gE += mix(uG, c, .6) * uK.w * pow(1. - ndv, 3.5);
}
`;
const FMAT = {};
export function formMat(id, c = null) { // 스킨 하나에 재질 하나 (모든 총이 같이 씀). c: 흐려지게 할 복제본에 다시 입힘
  if (!c && FMAT[id]) return FMAT[id];
  const m = c || new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 0, roughness: 0.4 }), Q = CLEAN[id] || CLEAN.urban, col = (v) => ({ value: new THREE.Color(v || '#000000') }), [gc, gk] = Q.gem || ['#cfe8ff', 0.4], K = Q.k || [0, 1, 0], U0 = uniformsOf(id);
  const U = { ...U0, uG: col(Q.g), uH: col(Q.h), uCa: col(Q.a), uCb: col(Q.b), uCs: col(Q.s), uCp: col(Q.p), uCq: col(Q.q), uCf: col(Q.f), uCt: col(Q.t), uGc: col(gc), uGk: { value: gk }, uCg: { value: Q.gi || 0 }, uK: { value: new THREE.Vector4(K[0], K[1], K[2], Q.gi ? 0.10 : 0) }, uMr: { value: new THREE.Vector2(...(Q.mr || [0, 0.55])) } }; m.name = 'form'; m.userData.form = id;
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = VERT + 'attribute vec4 fdat, fu; varying vec4 vFo, vFu;\n' + sh.vertexShader.replace('#include <begin_vertex>', VBODY + '\nvFo = fdat; vFu = fu;');
    sh.fragmentShader = GLSL + FORM + sh.fragmentShader
      .replace('#include <map_fragment>', '#include <map_fragment>\nformMain(); diffuseColor.rgb = gC;')
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = gR;')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = gM;')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal = skinBump(-vViewPosition, normal, faceDirection); if (dot(gT, gT) > 0.) normal = normalize(normal + normalize(normalMatrix[1]) * gT.y + normalize(normalMatrix[2]) * gT.z);')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
if (gX > .5) { vec3 kv = normalize(vViewPosition); float nv = abs(dot(normal, kv)); vec3 rr = refract(-kv, normal, .45); float a = pow(.5 + .5 * sin(dot(rr, vec3(7., 5., 9.)) + vSkP.y * .02), 4.); gE += (uG * .30 * a + uH * .35 * pow(1. - nv, 3.)) * uGk * mix(.4, 1., vFo.r) * (1. + uPulse); }
totalEmissiveRadiance += gE;`);
  };
  m.customProgramCacheKey = () => 'sc2form8'; if (!c) FMAT[id] = m; return m;
}
// 총 전체에서 어디쯤인지(뒤→앞 · 아래→위)를 꼭짓점마다 적어 둠: 색이 총 하나에 한 번만 흐르게. list: [{ geo, mag }]
export function markForm(list, knife) {
  let a = Infinity, b = -Infinity; const ax = knife ? 2 : 1, O = (o, k) => (o ? o.getComponent(k) : 0);
  for (const { geo, off } of list) { const p = geo.attributes.position, d = O(off, ax); for (let i = 0; i < p.count; i++) { const v = p.getComponent(i, ax) + d; if (v < a) a = v; if (v > b) b = v; } }
  const L = Math.max(1e-4, b - a), q = (v) => Math.max(0, Math.min(255, Math.round(v * 255)));
  for (const { geo, mag, off } of list) { const p = geo.attributes.position, n = p.count, d = new Uint8Array(n * 4), da = O(off, ax), dy = O(off, 1), dz = O(off, 2); for (let i = 0; i < n; i++) { d[i * 4] = q((p.getComponent(i, ax) + da - a) / L); d[i * 4 + 1] = q(knife ? (p.getY(i) + dy - 0.016) / 0.08 : (p.getZ(i) + dz - 0.063) / 0.14 + 0.5); d[i * 4 + 2] = mag ? 255 : 0; d[i * 4 + 3] = knife ? 255 : 0; } geo.setAttribute('fu', new THREE.BufferAttribute(d, 4, true)); }
}
