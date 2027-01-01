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
  if (uMode == 1) { vec3 q = cells(s * .035 + .6 * vec2(n3(P * .02), n3(P * .02 + 9.))); float a = h1(q.yz), d = h1(floor(s / 3.2) + 3.); a += (d - .5) * .22 * (1. - smoothstep(.0, .12, q.x)); c = a < .4 ? uA : a < .74 ? uB : uC; c *= .93 + .14 * n3(P * .5); m = 0.; r = .5; h = smoothstep(0., .02, q.x) * .06; }
  else if (uMode == 2) { vec2 g = s / 2.6; float w = mod(floor(g.x) + 2. * floor(g.y), 4.) < 2. ? 1. : 0.; vec2 f = fract(g) - .5; float b = w > .5 ? 1. - 3. * f.y * f.y : 1. - 3. * f.x * f.x; c = mix(uA, uB, b * (.35 + .65 * w)); m = .35; r = .2; h = b * .1 * near;
    float d = s.x - s.y * .8, k = mod(d + 30., 210.); float st = step(0., k) * step(k, 26.) + step(32., k) * step(k, 37.); if (st > .5) { c = uC; m = .15; r = .22; h = .15; } else if (k > 40. && k < 42.) { c = vec3(.75); }
    e += uG * uGI * exp(-pow((mod(s.x - t * 160., 420.) - 210.) / 16., 2.)) * (smoothstep(.55, .9, edge) + .25 * st); }
  else if (uMode == 3) { float q = s.x * .13 + (n3(P * .035) - .5) * 9. + s.y * .05, u = abs(fract(q / 2.2) - .5) * 2., w = .34 + .3 * n3(P * vec3(.05, .02, .09) + 4.), top = smoothstep(-20., 60., P.z + 8. * n3(P * .05)); float st = smoothstep(w + .05, w - .05, u) * smoothstep(.12, .4, top + .25 * n3(P * .06)); c = mix(uC, uA, smoothstep(.10, .40, top)); c *= .85 + .3 * n3(P * vec3(.4, .1, .5)); c = mix(c, uB, st); m = .1; r = mix(.42, .22, st); h = st * .12;
    e += hot(.5 + .5 * sin(t * 1.6 - s.x * .02)) * uGI * smoothstep(.09, 0., abs(u - w)) * .5 * top; }
  else if (uMode == 4) { float top = smoothstep(10., 95., P.z); c = mix(uB, uA, top); c = mix(c, uB, .35 * n3(P * .03)); m = .15; r = .2; tr = uTk;
    for (int k = 0; k < 2; k++) { float S = k == 0 ? 30. : 15.; vec2 o = k == 0 ? s : s + vec2(t * 9., t * 3.5 + 6. * sin(t * .6 + s.x * .02)); vec2 i = floor(o / S), z = h2(i + float(k) * 31.); if (h1(i + 5.) < (k == 0 ? .3 : .72)) continue; vec2 d = (o / S - i - .5 - (z - .5) * .4) * 2.6; float a = atan(d.y, d.x) + z.x * 6.28 + (k == 1 ? t * .7 : 0.), l = length(d), n = 5.;
      if (k == 0) { float pt = abs(cos(a * 2.5)), R = .42 + .52 * pt - .16 * smoothstep(.93, 1., pt), f = smoothstep(.02, -.03, l - R); vec3 pc = mix(uB * vec3(1., .55, .7), uC, smoothstep(.1, .85, l)); pc *= 1. - .25 * smoothstep(.1, 0., abs(fract(a * .7957747 + .5) - .5) ) * step(.2, l); c = mix(c, pc, f); h += f * (.25 + .25 * pt); float y = smoothstep(.04, .0, abs(l - .26) - .02) * step(.5, sin(a * 11.) * .5 + .5) + step(l, .09); c = mix(c, uTr, min(y, 1.) * f); m = mix(m, 0., f); }
      else { d = mat2(cos(a), sin(a), -sin(a), cos(a)) * (d - vec2(0.)); d = vec2(l * cos(z.y * 6.28 + t), l * sin(z.y * 6.28 + t)) * 1.; vec2 v = (o / S - i - .5) * 2.6; float A = z.y * 6.28 + t * .8; v = mat2(cos(A), -sin(A), sin(A), cos(A)) * v; float f = smoothstep(.05, -.05, length(vec2(v.x * 1.7, v.y - .1 * v.x * v.x)) - .42 + .2 * step(.0, v.y) * smoothstep(.12, 0., abs(v.x))); c = mix(c, uB * 1.05, f); e += uH * uGI * f * .55; } } }
  else if (uMode == 5) { vec3 q = cells(s * .045 + vec2(0., s.x * .012)); vec2 z = h2(q.yz + 2.) - .5; h = dot(vD, z) * 9. - .6 * smoothstep(.05, 0., q.x); float dp = n3((P - V * 9.) * .06), fr = smoothstep(.45, .85, N.z * .6 + n3(P * .09) * .6); c = mix(uC, uA, .35 + .65 * dp); c = mix(c, uB, .3 * h1(q.yz)); vec3 q2 = cells((s - vec2(dot(V, vec3(0., 1., 0.)), V.z) * 7.) * .07 + 4.); float vein = smoothstep(.05, 0., q2.x); c = mix(c, uB, max(fr * .85, vein * .5)); r = mix(.07, .55, fr); m = .05; e += uG * uGI * (vein * .5 + smoothstep(.035, 0., q.x) * .6) * (.6 + .4 * sin(t * 1.3 + s.x * .03)); e += uA * .12 * (1. - fr); float gl = step(.985, h1(floor(s / 1.6) + floor(V.xy * 14.))); e += vec3(1.6) * gl * fr * near; }
  else if (uMode == 6) { vec2 g = s / vec2(1., 7.); float ln = floor(g.y), z = h1(vec2(ln, 3.)), sx = s.x + ln * 23., sg = floor(sx / 46.), hv = h1(vec2(sg, ln)), dy = (fract(g.y) - .5) * 7.; float jog = fract(sx / 46.) * 46., off = hv > .5 ? clamp(jog - 20., 0., 7.) - 3.5 : 0.; float line = step(.28, hv) * smoothstep(.75, .35, abs(dy - off * .6)); vec2 nd = vec2(jog - 6., dy + (hv > .5 ? 2.1 : 0.)); float node = step(.62, h1(vec2(sg, ln) + 9.)) * smoothstep(.5, .1, abs(length(nd) - 2.)); float run = pow(fract(-sx / 170. + t * (.35 + .5 * z) + z * 7.), 7.); vec3 lc = mix(uG, uH, step(.62, z)); c = mix(uA, uB, step(.5, h1(floor(s / 21.)))); m = .6; r = .22; h = -.3 * line * near; e += lc * uGI * (line * (.2 + 1.6 * run) + node * (.5 + run)); e += uG * uGI * smoothstep(.6, .95, edge) * .35 * (.7 + .3 * sin(t * 2.)); tr = 0.; }
  else if (uMode == 7) { vec2 w = s * .04 + .35 * vec2(n3(P * .05), n3(P * .05 + 5.)); vec3 q = cells(w); float cr = q.x, f = fb(vec3(s * .05 - vec2(t * .35, t * .08), t * .12)), big = .5 + .5 * sin(s.x * .018 - t * 1.4 + n3(P * .02) * 3.); float k = smoothstep(.13 + .06 * big, 0., cr); c = mix(uB, uA, n3(P * .25)) * (.7 + .6 * n3(P * .9)); r = .78; m = .1; h = min(cr, .3) * 9. + n3(P * .7) * .5; float melt = smoothstep(.62, .82, f + .12 * big); k = max(k * (.45 + .9 * f), melt * .9); e += hot(k * (.95 + .4 * big)) * uGI * k; h -= melt * 1.4; r = mix(r, .3, melt); }
  else if (uMode == 8) { vec2 q = s / 30.; vec2 i = floor(q), f = abs(fract(q) - .5) * 2.; float fl = mod(i.x + i.y, 2.); if (fl > .5) f = 1. - f; float l = length(f), a = atan(f.y, f.x); float sp = sin(l * 13. - a * 3.), sp2 = sin(length(f - 1.) * 11. + atan(1. - f.y, 1. - f.x) * 4.); float o = max(smoothstep(.1, .35, sp) * smoothstep(1.05, .8, l), smoothstep(.2, .45, sp2) * smoothstep(.8, .55, length(f - 1.))); o = max(o, smoothstep(.12, .05, abs(f.x - f.y)) * step(l, .5)); float lines = smoothstep(.06, .03, abs(l - .95)); o = max(o, lines); float pl = smoothstep(-6., 2., sin(s.x * .021) * 60. - 14.); o = mix(1., o, pl); c = mix(uB, uA, o); c = mix(c, uC, o * .3 * smoothstep(.3, 1., sp)); m = mix(.3, 1., o); r = mix(.55, .15, o); h = o * .5; float sh = exp(-pow((mod(s.x + s.y - t * 130., 640.) - 320.) / 22., 2.)); e += uH * uGI * o * sh * 1.6; }
  else if (uMode == 9) { vec3 q = P * .016; float a = length(P.yz * .004) * 3. + t * .05; q += .6 * vec3(fb(q + t * .03), fb(q + 5.), 0.); vec3 c1 = vec3(0.); float al = 1.; for (int k = 0; k < 3; k++) { vec3 z = q - V * (.12 + .26 * float(k)); float n = fb(z * (1. + .5 * float(k)) + float(k) * 4.), d = smoothstep(.42, .78, n); c1 += al * d * mix(uB, uC, smoothstep(.35, .7, n3(z * 1.7 + 8.))) * (1.1 - .22 * float(k)); al *= 1. - .5 * d; vec3 sp = (P - V * (5. + 9. * float(k))) / (4.4 - .7 * float(k)), si = floor(sp); float st = h3(si + float(k) * 17.); if (st > .955) { float tw = .55 + .45 * sin(t * (1.5 + 3. * h3(si + 2.)) + st * 90.); c1 += al * mix(vec3(1.), uH, h3(si + 4.)) * smoothstep(.42, 0., length(fract(sp) - .5)) * 3.2 * tw; } } c = uA; r = .08; m = .1; e += c1 * uGI * .62; }
  else if (uMode == 10) { vec3 q = P - V * 8.; float x = s.x + 26. * sin(s.y * .03 + t * .5) + 40. * n3(vec3(s * .012, t * .13)); e = vec3(0.); for (int k = 0; k < 3; k++) { float fk = float(k), u = x * (.013 + .006 * fk) + t * (.12 + .07 * fk) + fk * 2.3, b = pow(.5 + .5 * sin(u * 6.2832 * .5), 5.), ray = .55 + .45 * n3(vec3(x * .25 + fk * 9., t * .6, 0.)); e += b * ray * mix(uG, uH, smoothstep(15., 90., s.y + 26. * sin(u * 1.7)) ) * uGI * (.62 - .12 * fk); } vec3 sp = q / 4.2, si = floor(sp); e += vec3(1.8) * step(.97, h3(si)) * smoothstep(.4, 0., length(fract(sp) - .5)) * (.5 + .5 * sin(t * 2. + h3(si) * 300.)); c = uA; r = .1; m = .35; }
  else if (uMode == 11) { c = mix(uA, uC, n3(P * .06)); r = .3; m = .25; float wb = abs(n3(P * .07) - .5); e += uH * uGI * .5 * smoothstep(.02, 0., wb) * (.6 + .4 * sin(t * 2. + s.x * .05)); vec2 q = s / 40. + vec2(0., .5 * mod(floor(s.x / 40.), 2.)), i = floor(q), z = h2(i); if (z.x > .3) { vec2 d = (fract(q) - .5 - (z - .5) * .15) * 2.7; float l = length(d * vec2(.92, 1.08)), f = smoothstep(.03, -.03, l - .78); float rib = abs(sin(asin(clamp(d.x / .95, -1., 1.)) * 4.)); vec3 pc = uB * (.35 + .6 * rib); float ex = abs(d.x), eye = step(abs(ex - .32) * 1.5 + abs(d.y - .16) * 1.05 + max(0., .16 - d.y) * .8, .21), nose = step(ex * 1.7 + abs(d.y + .06), .09), mo = -.3 + ex * ex * .5 + .085 * sign(sin(ex * 19.)) , mouth = step(abs(d.y - mo + .02), .1 * smoothstep(.62, .5, ex)); float cut = max(max(eye, nose), mouth) * f; float fl = .7 + .3 * sin(t * 9. + z.y * 40.) * sin(t * 5.3 + z.x * 20.); c = mix(c, pc, f); r = mix(r, .4, f); m = mix(m, 0., f); h = f * (.5 + .5 * rib - cut); c = mix(c, vec3(.02), cut); e = mix(e, vec3(0.), f) + mix(uG, vec3(1., .85, .35), .45) * uGI * cut * fl + uG * .16 * f; float stem = smoothstep(.02, 0., max(abs(d.x - .05 * d.y) - .07, abs(d.y - .84) - .13)); c = mix(c, vec3(.05, .16, .03), stem); } }
  else if (uMode == 12) { vec4 q = hexa(s / 15.); float wv = exp(-pow((mod(s.x - t * 110. + 40. * q.w, 520.) - 200.) / 34., 2.)), ln = smoothstep(.055, .025, q.z); vec3 ir = spec(ndv * 1.15 + s.x * .0022 + q.w * .16 + t * .03); c = mix(uA, uB, q.w * .45); c = mix(c, c * (.55 + ir * .9), .55); m = 1.; r = .13 + .1 * q.w; h = -ln * .5 + dot(q.xy, h2(vec2(q.w * 91., 3.)) - .5) * .9; e += (uG * ln * 1.2 + mix(uG, uH, q.w) * .3 * step(.4, q.w)) * uGI * wv; e += uG * uGI * ln * .12; }
  else if (uMode == 13) { float f = fb(P * vec3(.03, .012, .04)) * 2.4 + fb(P * vec3(.09, .03, .1) + 6.) * .5, u = fract(f * 7.5), l = mix(smoothstep(.0, .18, u) * smoothstep(1., .55, u), .62, smoothstep(.18, .75, fw)); c = mix(uB, uA, l); m = .95; r = mix(.42, .16, l); h = l * .22; float hm = s.y - 47. - 5. * sin(s.x * .11) - 3. * sin(s.x * .27 + 1.); c = mix(c, uA * 1.12, .75 * smoothstep(1.5, -1.5, hm) * step(an.z, .72)); r = mix(r, .12, smoothstep(1.5, -1.5, hm) * .6); e += hot(.7) * uGI * smoothstep(1.4, 0., abs(hm)) * step(an.z, .72) * exp(-pow((mod(s.x - t * 150., 700.) - 260.) / 40., 2.)); }
  else if (uMode == 14) { vec3 q = cells(vec2(s.x * .028 + s.y * .02, s.y * .055)); vec2 z = h2(q.yz + 2.) - .5; h = dot(vD, z) * 13.; float b = h1(q.yz + 8.); c = mix(uA, uB, b * b); r = .05 + .1 * b; m = .25; float ed = smoothstep(.055, 0., q.x), w = .5 + .5 * sin(t * 1.5 - s.x * .022 + b * 4.); e += mix(uG, uH, w * w) * uGI * ed * (.18 + .95 * w); e += uG * uGI * .16 * step(.8, b) * w; h -= ed * .8; }
  else if (uMode == 15) { vec2 g = s / 17.; g.x += g.y * .5; vec2 i = floor(g), f = fract(g); float up = step(f.x + f.y, 1.); vec2 z = h2(i + up * 13.) - .5; vec2 o = f - (up > .5 ? vec2(.3333) : vec2(.6667)); h = dot(o, z) * 15.; float el = min(min(f.x, f.y), abs(1. - f.x - f.y)); vec3 nf = normalize(N + vec3(z.x, z.y, z.x * z.y) * 1.5); float ang = dot(nf, V); vec3 ir = spec(ang * 2.6 + z.x + s.x * .001); c = mix(uC * .55, uB, smoothstep(-.3, .5, dot(nf, V) - .35 + z.y * .5)) * (.55 + .6 * ir); r = .05; m = .6; e += ir * .3 * pow(max(ang, 0.), 3.) * uGI; float gl = pow(max(0., sin(ang * 34. + z.x * 40. + t * .5)), 40.); e += vec3(2.4) * gl * near; e += uG * uGI * .35 * smoothstep(.03, 0., el); }
  else if (uMode == 16) { vec3 q = P * .013; float R = length(q.yz - vec2(1.2, .8)); q += .9 * vec3(fb(q * 1.1 + t * .05) - .5, fb(q * 1.1 + 7. - t * .04) - .5, fb(q + 2.) - .5); float g1 = 0., g2 = 0.; for (int k = 0; k < 3; k++) { vec3 z = q - V * (.1 + .24 * float(k)); float n = fb(z * 1.9 + vec3(0., t * .07, float(k) * 5.)); g1 += smoothstep(.055, 0., abs(n - .5)) * (1. - .27 * float(k)); g2 += smoothstep(.45, .8, n) * .3; } c = uA; r = .06; m = .2; e += uG * uGI * (g1 * .5 + g2 * .3) + uH * uGI * pow(g1 * .5, 3.) * .7; vec3 sp = (P - V * 12. + vec3(0., t * 7., 0.)) / 5., si = floor(sp); e += uH * 2. * step(.965, h3(si)) * smoothstep(.35, 0., length(fract(sp) - .5)); }
  else if (uMode == 17) { vec3 q = P * .013 - V * .25; float n = fb(q + vec3(0., t * .02, 0.)); c = mix(uA, uB, smoothstep(.45, .85, n) * .8); r = .12; m = .3; e += uB * smoothstep(.45, .85, n) * .7; vec2 g = s / 27., i = floor(g), f = fract(g); vec2 pc = .2 + .6 * h2(i); float ln = 9., st = 0.; for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { vec2 k = vec2(x, y), a = k + .2 + .6 * h2(i + k), b = k + vec2(1., 0.) + .2 + .6 * h2(i + k + vec2(1., 0.)), d = k + vec2(0., 1.) + .2 + .6 * h2(i + k + vec2(0., 1.)); if (h1(i + k + 3.) > .42) ln = min(ln, seg(f, a, b)); if (h1(i + k + 11.) > .62) ln = min(ln, seg(f, a, d)); vec2 v = f - a; float l = length(v), sz = .035 + .05 * h1(i + k + 1.), tw = .6 + .4 * sin(t * 2.3 + h1(i + k) * 50.); st += tw * (smoothstep(sz, sz * .2, l) + .6 * smoothstep(sz * 3.2, 0., l) * smoothstep(.014, 0., min(abs(v.x), abs(v.y)))); } float run = .3 + 1.1 * pow(.5 + .5 * sin(s.x * .03 - t * 1.8), 8.); e += uG * uGI * smoothstep(.022, .008, ln) * run + mix(uC, uH, .6) * uGI * st; vec3 sp = (P - V * 10.) / 3.6, si = floor(sp); e += vec3(.9) * step(.975, h3(si)) * smoothstep(.4, 0., length(fract(sp) - .5)); }
  else if (uMode == 18) { vec4 q = hexa(s / 22.); float win = step(.45, q.w), rm = smoothstep(.1, .07, q.z) * win, in_ = smoothstep(.1, .13, q.z) * win; c = mix(uA, uB, .5 * n3(P * .4)); m = .5; r = .42; h = -in_ * 1.4 + rm * .5 - smoothstep(.03, 0., q.z) * .5; c = mix(c, vec3(.2, .22, .2), rm); float lv = q.y + .5 - (.62 + .2 * sin(t * .7 + q.w * 20.)) + .05 * sin(q.x * 9. + t * 3.), liq = smoothstep(.04, -.04, lv); vec2 bb = vec2(q.x * 7. + q.w * 9., q.y * 7. - t * 1.6); vec2 bi = floor(bb); float bub = smoothstep(.34, .24, length(fract(bb) - .5)) * step(.7, h1(bi)); c = mix(c, vec3(.01, .03, .01), in_); r = mix(r, .06, in_); e += in_ * liq * (uG * uGI * (.55 + .35 * n3(vec3(q.xy * 5., t))) + uH * uGI * bub * .6) + in_ * uH * uGI * smoothstep(.05, 0., abs(lv)) * .8; float hz = step(.5, fract((s.x + s.y) / 13.)), bd = step(abs(mod(s.x + 60., 190.) - 95.), 15.); if (bd > .5) { c = mix(vec3(.02), uC, hz); m = .1; r = .4; h = 0.; e = vec3(0.); } }
  else if (uMode == 19 || uMode == 20) { float x = s.x - s.y * .55, w = 58., i = floor(x / w), f = x - i * w, z = h1(vec2(i, 3.)), hi = step(62. + 14. * (z - .5), s.y); if (an.z > .72) hi = 1.; float k = h1(vec2(i, hi)); c = hi > .5 ? (k < .62 ? uA : uB) : (k < .55 ? uB : k < .85 ? uA : uC); float ln = min(min(f, w - f), an.z > .72 ? 9. : abs(s.y - 62. - 14. * (z - .5))), y0 = s.y - 62.; h = -smoothstep(1.1, .5, ln) * .9; m = .15; r = .24; if (ln < .7) { c = uC * .4; } float sl = step(abs(f - w * .5), w * .24) * step(abs(y0 - 15. + 40. * (1. - hi)), 1.3) * step(.35, h1(vec2(i, hi) + 4.)) * step(an.z, .72); float run = .45 + 1.2 * pow(fract(t * .45 - s.x * .0035), 6.); e += mix(uG, uH, .25) * uGI * sl * run; float cv = step(abs(mod(f, 7.) - 3.5), 1.5) * step(f, 29.) * step(8., f) * step(abs(y0 - 4. + 26. * (1. - hi)), 3.) * step(.72, h1(vec2(i, 8. + hi))); c = mix(c, uTr, cv); m = mix(m, .9, cv);
    if (uMode == 20) { vec2 u = s * .035; float ca = 0.; for (int j = 0; j < 2; j++) { float fj = float(j); vec3 a = cells(u * (1. + fj * .6) + vec2(t * .22, -t * .1) * (1. - 2. * fj) + .25 * sin(u.yx * 5. + t)); ca += smoothstep(.13, 0., a.x) * .6; } float wt = c.b > c.r * 1.6 ? 1. : 0.; e += uG * uGI * ca * wt * .32; r = mix(r, .1, wt); c = mix(c, uH, ca * wt * .3); } }
  else if (uMode == 21) { vec4 q = scl(vec2(-s.x / 9., s.y / 10.), .55); float ht = .5 + .5 * sin(s.x * .02 - t * 1.6 + n3(P * .03) * 3.); float zn = smoothstep(.35, .7, n3(P * .017 + 2.) * .75 + .35 * smoothstep(-100., 500., P.y)); c = mix(uA * .5, uB, zn * smoothstep(.2, 1., q.x) + .12); c = mix(c, uC * (.35 + .65 * zn), .85 * smoothstep(.13, .05, q.w)); m = .8; r = mix(.34, .2, smoothstep(.3, 1., q.x)); h = q.x * 1.9 - q.y * q.y * .8 + .35 * smoothstep(.06, 0., abs(q.y)) * near; float gap = smoothstep(.34, 0., q.x); e += hot(.35 + .75 * ht * gap) * uGI * gap * (.12 + .88 * ht); e += hot(.55) * uGI * .22 * smoothstep(.8, 1., q.z) * smoothstep(.6, 1., ht) * (1. - q.x); }
  else if (uMode == 22) { vec4 q = scl(vec2(-s.x / 17., s.y / 11.), .95); float fl = fb(vec3(s.x * .05 + t * .9, s.y * .07, t * .3)); c = mix(uA, uB, smoothstep(.3, .72, q.x)); c = mix(c, uC, smoothstep(.62, .95, q.x)); float barb = .5 + .5 * sin((q.x * 9. - abs(q.y) * 5.) * 6.2832 * .8); c *= .72 + .36 * barb; float shaft = smoothstep(.07, .02, abs(q.y)); c = mix(c, uTr * 1.1, shaft); m = .75; r = .24; h = q.x * 1.6 - q.y * q.y * .9 + shaft * .3 + barb * .1 * near; e += hot(fl * 1.5) * uGI * smoothstep(.16, .0, q.w) * (.25 + 1.3 * smoothstep(.4, .75, fl)); e += uG * uGI * .3 * smoothstep(.55, .85, fl) * smoothstep(.5, 1., q.x); }
  // 테두리: 모서리와 파인 줄을 따라 금속 띠
  float ed = smoothstep(.34, .62, edge) * tr; c = mix(c, uTr, ed); m = mix(m, .95, ed); r = mix(r, .2, ed); e *= 1. - .8 * ed;
  if (uLeg < .5) c *= kA; else c *= mix(.45, 1.15, ao); gC = mix(gC, c, arm); gM = mix(gM, m, arm); gR = mix(gR, clamp(r + (rgh - .36) * .5, .04, 1.), arm); gE = e * arm * mix(.4, 1., ao); gH = h * arm * near * (1. - ed); gFl = smoothstep(.5, .15, fwidth(arm) + fwidth(ed));
  // 강조 부품은 빛나는 금속, 뼈대는 모서리만 테두리 색
  float fe = (uLeg > .5 ? 0. : 1.) * (1. - arm) * (1. - acc) * smoothstep(.45, .8, edge) * uTk * .55 * step(rub, .5); gC = mix(gC, uTr * .8, fe); gR = mix(gR, .25, fe);
  if (uLeg > .5) { gC = mix(gC, base, fe); float cv = smoothstep(.62, .2, ao) * (.35 + .65 * edge), fl = fb(vec3(s * .05 - vec2(t * .5, 0.), t * .2)), w = pow(.5 + .5 * sin(s.x * .018 - t * 1.7), 3.); gE += hot(.3 + .9 * fl) * uGI * cv * (.1 + .9 * w) * .55; if (uLeg > 1.5 && uLeg < 2.5) gE += uH * uGI * .22 * edge * exp(-pow((mod(s.x - s.y * .5 - t * 210., 900.) - 450.) / 26., 2.)); }
  if (uMode > 1) { gC = mix(gC, uTr, acc * .85); gM = mix(gM, .9, acc); gR = mix(gR, .2, acc); gE += uG * uGI * .16 * acc * (.8 + .2 * sin(t * 2.)); }
  gE += uG * uRim * pow(1. - ndv, 3.2) * (arm + .35 * (1. - arm)); gE *= 1. + uPulse * 1.5; }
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
skinMain(diffuseColor.rgb, skM, skR, skE, skO); diffuseColor.rgb = gC;`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = gR;')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = gM;')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal = skinBump(-vViewPosition, normal, faceDirection);')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += gE;');
  };
  m.customProgramCacheKey = () => 'sc2skin2';
  return m;
}

// 조각한 깃털 스킨(불사조): 구운 색은 그대로, 비스듬히 보면 금빛 → 분홍빛으로 어른거리는 깃 윤기
export function patchPlume(m) {
  m.onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nroughnessFactor = mix(max(roughnessFactor, .58), roughnessFactor, metalnessFactor);').replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.specularF90 = mix(.12, material.specularF90, metalnessFactor);').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
{ float a = clamp(dot(normal, normalize(vViewPosition)), 0., 1.), k = (1. - metalnessFactor) * smoothstep(.02, .3, max(diffuseColor.r, diffuseColor.g));
totalEmissiveRadiance += k * (mix(vec3(1., .5, .07), vec3(1., .09, .2), smoothstep(.1, .55, a)) * pow(1. - a, 2.2) * smoothstep(.02, .3, a) * .42 + diffuseColor.rgb * .05); }`); };
  m.customProgramCacheKey = () => 'sc2plume'; return m;
}

// 기계 상어(아쿠아 메카 스톰): 위를 보는 면에 물결을 지나온 빛그물이 일렁임 · 비스듬한 빛에 등판이 하얗게 뜨지 않게
export function patchSea(m, lite) { // lite: 휴대폰은 빛그물을 한 겹만
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uT = T; sh.vertexShader = 'varying vec3 vSeP, vSeN;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvSeP = position; vSeN = normal;');
    sh.fragmentShader = `varying vec3 vSeP, vSeN; uniform float uT;
float seaLight(vec2 p, float t) { vec2 i = p; float c = 0.; for (int n = 0; n < ${lite ? 2 : 3}; n++) { float q = t * (1. - .32 * float(n)); i = p + vec2(cos(q - i.x) + sin(q + i.y), sin(q - i.y) + cos(q + i.x)); c += 1. / length(vec2(p.x * .0048 / (sin(i.x + q) + 1e-4), p.y * .0048 / (cos(i.y + q) + 1e-4))); } return pow(abs(1.17 - pow(c / ${lite ? '2.' : '3.'}, 1.4)), 8.); }
` + sh.fragmentShader.replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.specularF90 = mix(.14, material.specularF90, metalnessFactor);').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
{ float up = smoothstep(.05, .85, normalize(vSeN).z), a = clamp(dot(normal, normalize(vViewPosition)), 0., 1.), c = min(1.4, seaLight(mod(vSeP.yx * 46. + vSeP.z * 9., 6.28318) - 250., uT * .85 + 23.));
totalEmissiveRadiance += vec3(.16, .72, 1.) * c * up * (.3 + .7 * a) * (1. - .7 * metalnessFactor) * .19 + vec3(.01, .2, .42) * pow(1. - a, 3.) * smoothstep(.1, .35, a) * .3 * (1. - metalnessFactor); }`); };
  m.customProgramCacheKey = () => 'sc2sea' + (lite ? 1 : 0); return m;
}

// ── 스킨 전용 총 (모양까지 스킨마다 다른 총: tools/blender/skins/forms.py) ─────────────────────────
// 텍스처 없이 꼭짓점 값 fdat = (그늘, 모서리, 재질 번호, 조각마다 다른 값)으로 그림. 재질 0 은 살아 있는 스킨 표면(skinMain), 나머지는 스킨 색을 쓰는 금속 · 빛 · 수정
const GEMC = { ice: ['#3f9fe0', 0.5], diamond: ['#dff0ff', 0.6], gold: ['#ff1f3c', 0.8], aurora: ['#1fd6a4', 0.75], obsidian: ['#120a1c', 0.55], darkmatter: ['#1a0830', 0.75], atomic: ['#8effa0', 0.6], aqua: ['#4fdcff', 0.7], crimson: ['#ff4a2a', 0.7], dragon: ['#ff3a14', 0.8], phoenix: ['#ff6a1a', 0.8], galaxy: ['#b48cff', 0.7], orion: ['#8fc0ff', 0.7], sakura: ['#ff9cc4', 0.5], tiger: ['#ffb02a', 0.8], halloween: ['#a23cff', 0.8] };
const FORME = { ice: 0.2, lava: 0.15, neon: 0.55, galaxy: 0.6, aurora: 0.5, halloween: 0.4, atomic: 0.6, darkmatter: 0.32, obsidian: 0.3, phoenix: 0.35, dragon: 0.55, diamond: 0.4, sakura: 0.7, tiger: 0.12, aqua: 0.4, platinum: 0.6 }; // 표면 무늬의 빛: 총 모양이 읽히게 낮춤
const FORMP = { ice: [0.5, '#3f9fe0'], lava: [0.75, '#1c1310'], aurora: [0.75, '#0a6a50'], halloween: [0.45, '#8a3408'], atomic: [0.6, '#1c241f'], darkmatter: [0.32, '#0c0716'], obsidian: [0.34, '#100c18'], phoenix: [0.42, '#f2a62a'], dragon: [0.8, '#3c0b0b'], diamond: [0.22, '#cfe4f6'], aqua: [0.34, '#2290b4'], platinum: [0.5, '#d6dee8'], gold: [0.8, '#f0b33c'], crimson: [0.85, '#b40d18'], tiger: [1, '#e2600a'], sakura: [0.8, '#f6c4d4'] }; // [무늬 세기, 바탕색]: 약할수록 모양이 먼저 보임
const FORM = /* glsl */`
varying vec4 vFo; uniform vec3 uGc, uGa; uniform float uGk, uGq, uGp; float gX = 0.;
void formMain(){
  int id = int(vFo.b * 15.9375); float ao = vFo.r, ed = vFo.g, rn = vFo.a;
  if (id == 0) { skinMain(vec3(.8), 0., .36, ed, ao); gE *= uGq; gC = mix(mix(uGa * (.88 + .24 * n3(vSkP * .09 + rn * 30.)), uTr, ed * uTk * .8), gC, uGp); gC *= mix(.42, 1., smoothstep(0., .85, ao)); gR = max(gR, .16); return; }
  vec3 P = vSkP, N = normalize(vSkN), V = normalize(vSkV); float ndv = abs(dot(N, V)), t = uT, near = 1. - smoothstep(.5, 2.2, length(fwidth(P))); gH = 0.; gFl = 1.; gE = vec3(0.);
  vec3 c; float m = 0., r = .5, n = n3(P * .11 + rn * 40.), br = n3(P * vec3(1.6, .12, 1.6) + rn * 9.);
  if (id == 1) { c = uF * 1.7 + .006; m = .72; r = .36 + .16 * n; c *= .86 + .28 * br; }
  else if (id == 2) { c = uTr; m = .96; r = .27 + .12 * br; c *= .9 + .2 * n; }
  else if (id == 3) { c = uB; m = .4; r = .34 + .14 * n; c *= .9 + .2 * br; }
  else if (id == 4) { c = uC; m = .45; r = .34 + .14 * n; c *= .9 + .2 * br; }
  else if (id == 5 || id == 6) { vec3 g = id == 5 ? uG : uH; float w = pow(.5 + .5 * sin(P.y * .055 + P.z * .03 - t * 2.6 + rn * 2.), 3.); c = g * .06; r = .4; gE = g * (1.0 + uGI * .42) * (.55 + .85 * w + .25 * (fb(P * .06 + vec3(0., t * .5, 0.)) - .5)) * mix(.7, 1., ao); }
  else if (id == 7) { c = uF * .55 + .007; r = .74; vec2 q = fract(vec2(P.y + P.z, P.y - P.z) / 2.4) - .5; gH = -smoothstep(.16, .02, min(abs(q.x), abs(q.y))) * .35 * near; }
  else if (id == 8) { float d = fb((P - V * 9.) * .07 + rn * 20.); vec3 fq = floor(N * 24. + .37); float fc = h3(fq + 11.); c = uGc * (.12 + .5 * d + .55 * fc * fc); m = .12; r = .10 + .10 * fc; gX = 1.; }
  else if (id == 9) { c = vec3(.30, .31, .33) * (.85 + .3 * br); m = .95; r = .30 + .12 * n; }
  else if (id == 10) { c = vec3(.006); r = .85; }
  else if (id == 11) { c = mix(vec3(.80, .70, .52), vec3(.42, .30, .18), smoothstep(.35, .8, fb(P * vec3(.16, .05, .16))) * .7); r = .44; c *= .8 + .25 * ao; }
  else { float f = pow(1. - ndv, 2.); c = vec3(.004, .010, .022); m = .2; r = .04; gE = (uG * .25 + vec3(.02, .05, .10)) * (.25 + f); }
  if (id < 5 && id != 2 || id == 9) { float e = ed * uTk * (id == 9 ? .3 : .85); c = mix(c, uTr, e); m = mix(m, .95, e); r = mix(r, .2, e); }
  float dk = mix(.30, 1., smoothstep(0., .9, ao)); if (id != 5 && id != 6) c *= dk; gC = c; gM = m; gR = clamp(r + (1. - ao) * .22, .04, 1.);
  if (id < 5 && ao < .55) gE += uG * uGI * .10 * smoothstep(.5, .12, ao) * (.4 + .6 * pow(.5 + .5 * sin(P.y * .03 - t * 1.8), 3.)) * step(1.5, float(uMode));
  if (id != 10 && id != 7) gE += uG * uRim * (id == 8 ? .6 : .4) * pow(1. - ndv, 3.2); gE *= 1. + uPulse * 1.4;
}
`;
const FMAT = {};
export function formMat(id, c = null) { // 스킨 하나에 재질 하나 (모든 총이 같이 씀). c: 흐려지게 할 복제본에 다시 입힘
  if (!c && FMAT[id]) return FMAT[id];
  const m = c || new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 0, roughness: 0.4 }), [gc, gk] = GEMC[id] || ['#cfe8ff', 0.5], K = SKDEF[id] || SKDEF.std, [gp, ga] = FORMP[id] || [1, '#888888'];
  const U = { ...uniformsOf(id), uGc: { value: new THREE.Color(gc) }, uGk: { value: gk * Math.max(1, K.gi || 0) * 0.5 }, uGq: { value: FORME[id] || 1 }, uGp: { value: gp }, uGa: { value: new THREE.Color(ga) } }; m.name = 'form'; m.userData.form = id;
  m.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = VERT + 'attribute vec4 fdat; varying vec4 vFo;\n' + sh.vertexShader.replace('#include <begin_vertex>', VBODY + '\nvFo = fdat;');
    sh.fragmentShader = GLSL + FORM + sh.fragmentShader
      .replace('#include <map_fragment>', '#include <map_fragment>\nformMain(); diffuseColor.rgb = gC;')
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = gR;')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = gM;')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal = skinBump(-vViewPosition, normal, faceDirection);')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
if (gX > .5) { vec3 kv = normalize(vViewPosition); float nv = abs(dot(normal, kv)); vec3 rr = refract(-kv, normal, .45); float a = pow(.5 + .5 * sin(dot(rr, vec3(15., 11., 19.)) + vSkP.y * .05), 5.), b = pow(.5 + .5 * sin(dot(rr, vec3(-9., 23., 7.)) * 1.7 + uT * .8), 9.); gE += (uG * (.05 + .34 * a) + uH * (b * .7 + .45 * pow(1. - nv, 3.))) * uGk * mix(.4, 1., vFo.r) * (1. + uPulse); }
totalEmissiveRadiance += gE;`);
  };
  m.customProgramCacheKey = () => 'sc2form4'; if (!c) FMAT[id] = m; return m;
}
