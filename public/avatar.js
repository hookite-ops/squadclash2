// SQUAD CLASH 2 — 3인칭 캐릭터(휴머노이드 로봇)의 뼈대와 동작
// 몸은 robot.js 의 buildRobot 이 만든다 (엉덩이·허리·무릎·팔꿈치 관절이 뼈). 여기서는 총을 쥐여 주고, 매 프레임 자세를 잡는다:
// 걷기·달리기(무릎이 굽음), 앉기(한쪽 무릎을 꿇음), 점프, 몸 기울임, 사격 반동, 맞았을 때 움찔, 쓰러짐.
import * as THREE from './vendor/three.module.js';
import { WEAPONS } from './shared.js';
import { makeGun, gunBox } from './guns.js';
import { buildRobot, RB, holdOf, gripPose } from './robot.js';

const TH = RB.TH, SHIN = RB.SHIN, UA = RB.UA, FA = RB.FA, REACH = UA + FA - 0.006; // FA = 팔꿈치 → 손목
const SHO = [new THREE.Vector3(RB.SHO_X, RB.SHO_Y, 0), new THREE.Vector3(-RB.SHO_X, RB.SHO_Y, 0)]; // 어깨: 오른쪽·왼쪽 (팔 묶음의 중심 기준, 몸통을 틀지 않았을 때)
const _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _d = new THREE.Vector3(), _u = new THREE.Vector3(), _p = new THREE.Vector3(), _e = new THREE.Vector3(), _h = new THREE.Vector3(), _t = new THREE.Vector3();
const clampN = (v, a, b) => (v < a ? a : v > b ? b : v);
const ease = (v) => v * v * (3 - 2 * v);
// 총을 들지 않았을 때(쓰러짐 등) 손이 가는 자리
const RAG_R = new THREE.Vector3(0.52, -0.2, -0.1), RAG_L = new THREE.Vector3(-0.5, -0.14, -0.16), NOH = { r: new THREE.Vector3(0.28, -0.44, -0.1), l: new THREE.Vector3(-0.28, -0.44, -0.1), rq: null, lq: null, twist: 0, muzzle: new THREE.Vector3(0.2, 0, -0.9) };
const TOG = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2), DROOP = new THREE.Quaternion(1, 0, 0, 0); // 총 뼈 기준 → 총 묶음 기준 · 늘어뜨린 손
const X1 = new THREE.Vector3(), Y1 = new THREE.Vector3(), Z1 = new THREE.Vector3(), M1 = new THREE.Matrix4(), Q1 = new THREE.Quaternion();

let flashTex = null;
export function setAvatarFlash(tex) { flashTex = tex; }

export function makeRig(tex, bandMat) {
  const r = buildRobot(tex, bandMat);
  r.guns = []; r.hands = []; r.w = -1; r.flash = null;
  r.an = { walk: 0, cr: 0, air: 0, spr: 0, kick: 0, flinch: 0, lean: 0, roll: 0, dead: 0, deadT: 0, rl: 0, rlD: 0, rlN: 1, eq: 0, sw: 0, swS: -1, swAt: -9999, fx: 0, fz: 0, fh: 0, fl: 0, t: Math.random() * 9, fall: 0, tw: 0.3, hr: new THREE.Vector3(0.2, -0.07, -0.34), hl: new THREE.Vector3(0.2, 0, -0.7) };
  return r;
}
// 무기를 쥐여 줌 (모델은 처음 필요할 때 만든다). sk·parts·lv = 스킨, 파츠, 스킨 레벨
export function rigHold(o, wi, sk = 0, parts = null, lv = 1) {
  if (!WEAPONS[wi] || o.w === wi) return;
  if (!o.guns[wi]) {
    const info = makeGun(wi, sk, parts, lv), gg = info.group, vm = WEAPONS[wi].vm, kind = vm === 'knife' ? 2 : vm === 'pistol' ? 1 : 0, sc = kind === 2 ? 1.25 : kind ? 1.18 : 1.06; // 무기고 19 모델은 실제 크기
    const back = kind === 0 ? Math.max(0.24, gunBox(gg).max.z) : 0; // 개머리판 끝까지의 길이 → 어깨 앞에 닿게 놓음
    const pos = kind === 2 ? [0.3, -0.2, -0.34] : kind === 1 ? [0.06, 0.0, -0.46] : [0.145, 0.045, 0.02 - back * sc];
    gg.scale.setScalar(sc); gg.position.set(pos[0], pos[1], pos[2]);
    o.arms.add(gg); o.guns[wi] = gg;
    const at = (v) => new THREE.Vector3(pos[0] + v[0] * sc, pos[1] + v[1] * sc, pos[2] + v[2] * sc);
    o.hands[wi] = { id: WEAPONS[wi].vm2, kind, sc, at, r: at(info.grip), l: kind === 2 ? new THREE.Vector3(-0.3, -0.38, -0.14) : at(info.fore), rq: null, lq: null, twist: kind === 0 ? 0.5 : kind === 1 ? 0.1 : 0.22, muzzle: at(info.muzzle) };
  }
  o.guns.forEach((gg, i) => { if (gg) gg.visible = i === wi; });
  if (o.w >= 0) o.an.eq = 1; o.an.rlD = 0; showMag(o, true); // 새 무기는 아래에서 들어 올리고, 하던 장전은 그만둠
  o.w = wi; o.gripped = -1;
}
// 총마다 손목 자리·손 방향·손가락을 맞춤 (로봇 모델을 받은 뒤 한 번)
function takeGrip(o) {
  const H = o.hands[o.w], h = H && holdOf(H.id); if (!h) return;
  o.gripped = o.w;
  const conv = H.kind === 2 ? (v) => [v[0], v[2] - 0.03, -v[1] + 0.03] : (v) => [v[0], v[2], -v[1]]; // 칼은 모델 좌표가 다름
  H.r.copy(H.at(conv(h.r))); H.rq = new THREE.Quaternion(h.r[3], h.r[4], h.r[5], h.r[6]).premultiply(TOG);
  if (H.kind !== 2) { H.l.copy(H.at(conv(h.l))); H.lq = new THREE.Quaternion(h.l[3], h.l[4], h.l[5], h.l[6]).premultiply(TOG); }
  for (const [sd, e] of [['R', h.r], ['L', h.l]]) { const P = gripPose(e[7]); o.fing[sd].forEach((b, i) => b.quaternion.set(P[i * 4], P[i * 4 + 1], P[i * 4 + 2], P[i * 4 + 3]).normalize()); }
  o.hand.R.scale.setScalar(H.sc); o.hand.L.scale.setScalar(H.kind === 2 ? 1.06 : H.sc);
}
// 사격: 팔이 뒤로 튀고 총구에 불꽃이 번쩍임
export function rigShot(o, quiet) {
  o.an.kick = 1; if (o.an.rlD) { o.an.rlD = 0; showMag(o, true); }
  if (quiet || !flashTex) return;
  if (!o.flash) { o.flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: flashTex, color: 0xffd9a0, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); o.flash.visible = false; o.arms.add(o.flash); }
  const H = o.hands[o.w] || NOH;
  o.flash.position.copy(H.muzzle); o.flash.position.z -= 0.08; o.flash.scale.setScalar(0.55 + Math.random() * 0.3); o.flash.material.rotation = Math.random() * 3; o.flash.visible = true; o.flashT = 0.055;
}
// 칼 휘두르기: 첫 번은 오른쪽 위에서 왼쪽 아래로, 이어서 휘두르면 되베기. 오른팔과 칼이 어깨를 축으로 함께 돌고 몸통이 따라 틀어짐
const RAD = Math.PI / 180, SW = { yaw: [[0, 0], [0.16, -62], [0.36, 30], [0.48, 58], [0.62, 52], [1, 0]], up: [[0, 0], [0.16, 34], [0.36, 12], [0.48, -12], [0.62, -16], [1, 0]], roll: [[0, 0], [0.16, 50], [0.36, 78], [0.5, 70], [1, 0]], out: [[0, 0], [0.16, -0.08], [0.34, 0.34], [0.48, 0.2], [1, 0]] };
const swk = (K, u) => { let i = 1; while (i < K.length - 1 && K[i][0] < u) i++; const a = K[i - 1], b = K[i], k = Math.min(1, Math.max(0, (u - a[0]) / (b[0] - a[0]))); return a[1] + (b[1] - a[1]) * k * k * (3 - 2 * k); };
const SWQ = new THREE.Quaternion(), SWR = new THREE.Quaternion(), SWE = new THREE.Euler(0, 0, 0, 'YXZ'), SWV = new THREE.Vector3(), SWF = new THREE.Quaternion(), FWD = new THREE.Vector3(0, 0, -1);
export function rigSwing(o) { const a = o.an; if (a.dead || !o.hands[o.w] || o.hands[o.w].kind !== 2) return; const now = performance.now(); a.swS = now - a.swAt > 900 ? 1 : -a.swS; a.swAt = now; a.sw = 0.001; }
// 어깨 S 를 축으로 자리 v 를 옮김
const swing = (v, S, out) => v.sub(S).multiplyScalar(1 + out).applyQuaternion(SWQ).add(S);
// 맞은 자리와 방향에 따라 다르게 움찔: 머리는 젖혀지고, 다리는 휘청하고, 몸은 맞은 쪽에서 밀려남. rel = 몸 앞쪽 기준으로 공격이 온 방향
export function rigFlinch(o, rel = 0, head = false, leg = false) { const a = o.an; a.flinch = 1; a.fx = Math.cos(rel); a.fz = Math.sin(rel); a.fh = head ? 1 : 0; a.fl = leg ? 1 : 0; }
// 장전: 왼손이 탄창을 빼 허리춤으로 내려갔다가 새 탄창을 끼우고 총을 다시 잡음 (산탄은 여러 번). ms = 걸리는 시간
export function rigReload(o, ms, n = 1) { const a = o.an; if (a.dead || !o.hands[o.w] || o.hands[o.w].kind === 2) return; a.rl = 0; a.rlD = Math.max(0.3, ms / 1000); a.rlN = n; }
function showMag(o, on) { const g = o.guns[o.w]; if (!g) return; if (!g.userData.magN) { if (on) return; g.userData.magN = g.getObjectByName('mag') || null; } if (g.userData.magN) g.userData.magN.visible = on; }
const POUCH = new THREE.Vector3(-0.2, -0.47, -0.06), MAGP = new THREE.Vector3(), ss = (v, a, b) => { const k = clampN((v - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); };

// 뼈의 세로축(-y)을 dir 로, 굽는 축(x)을 팔꿈치가 접히는 축에 맞춤 → 팔꿈치 경첩이 실제로 굽는 쪽을 향함
function aimBone(b, dir, hinge) {
  Y1.copy(dir).negate(); X1.copy(hinge).addScaledVector(Y1, -hinge.dot(Y1)).normalize(); Z1.crossVectors(X1, Y1);
  b.quaternion.setFromRotationMatrix(M1.makeBasis(X1, Y1, Z1));
}
// 두 토막 팔: 어깨 S 에서 손목 자리 H 까지. 닿지 않으면 총을 따라 몸 쪽으로 당겨 잡는다. side = 팔꿈치가 벌어지는 쪽 (+1 오른쪽, -1 왼쪽)
// hand 뼈는 손목에 놓고 q(총을 쥔 방향)로 돌림. free 0 쥠 → 1 팔을 따라 늘어짐
function solveArm(arm, hand, S, H, q, free, side) {
  _d.subVectors(H, S);
  let d = _d.length();
  if (d > REACH) { const r2 = REACH * REACH - _d.x * _d.x - _d.y * _d.y; if (r2 > 0.0004 && _d.z < 0) _d.z = -Math.sqrt(r2); else _d.multiplyScalar(REACH / d); d = REACH; }
  if (d < 0.08) { _d.set(0, -0.08, 0); d = 0.08; }
  _u.copy(_d).divideScalar(d);
  const cosA = clampN((UA * UA + d * d - FA * FA) / (2 * UA * d), -1, 1), sinA = Math.sqrt(1 - cosA * cosA);
  _p.set(side * 0.55, -1, 0.3); _p.addScaledVector(_u, -_p.dot(_u)).normalize();
  _e.copy(S).addScaledVector(_u, UA * cosA).addScaledVector(_p, UA * sinA); // 팔꿈치
  _t.crossVectors(_p, _u); // 경첩 축
  arm.up.position.copy(S); aimBone(arm.up, _h.subVectors(_e, S).normalize(), _t);
  arm.fore.position.copy(_e); aimBone(arm.fore, _h.copy(S).add(_d).sub(_e).normalize(), _t);
  hand.position.copy(S).add(_d); Q1.copy(arm.fore.quaternion).multiply(DROOP);
  if (q) hand.quaternion.copy(q).slerp(Q1, free); else hand.quaternion.copy(Q1);
}

const WHEEL = { r: new THREE.Vector3(0.166, -0.25, -0.225), l: new THREE.Vector3(-0.166, -0.25, -0.225), rq: null, lq: null, twist: 0 }; // 차에 앉아 운전대를 잡은 두 손 (팔 묶음 기준)
// 매 프레임 자세 잡기.
// s = { speed 빠르기(m/s), vf 앞으로·vs 오른쪽으로 가는 빠르기, pitch 올려다보는 각, crouch, air 공중, sprint 달리기, seated 차에 탐, dead 쓰러짐 }
export function animate(o, dt, s) {
  const a = o.an;
  a.t += dt;
  if (o.flash && o.flash.visible) { o.flashT -= dt; if (o.flashT <= 0) o.flash.visible = false; }
  if (s.dead) {
    if (!a.dead) { a.dead = 1; a.deadT = 0; a.fall = s.fall === undefined ? ((o.id || 0) * 7 + Math.floor(a.t * 10)) % 3 : s.fall; if (o.flash) o.flash.visible = false; }
    a.deadT += dt;
  } else if (a.dead) { a.dead = 0; a.deadT = 0; o.body.rotation.set(0, 0, 0); o.body.position.y = 0; }
  if (o.gripped !== o.w) takeGrip(o);
  const seat = !!s.seated && !s.dead, gun = o.guns[o.w]; if (gun) gun.visible = !s.dead && !seat; // 쓰러지거나 운전하는 동안은 총을 치움
  const H = seat ? WHEEL : o.hands[o.w] || NOH, sp = s.dead || seat ? 0 : s.speed || 0, f = a.dead ? ease(Math.min(1, a.deadT / 0.5)) : 0; // f = 쓰러진 정도
  a.cr += ((s.crouch && !s.dead ? 1 : 0) - a.cr) * Math.min(1, dt * 12);
  a.air += ((s.air && !s.dead && !seat ? 1 : 0) - a.air) * Math.min(1, dt * 9);
  a.spr += ((s.sprint && !s.dead && !seat ? 1 : 0) - a.spr) * Math.min(1, dt * 7);
  a.kick = Math.max(0, a.kick - dt * 9); a.flinch = Math.max(0, a.flinch - dt * 4.5); a.eq = Math.max(0, a.eq - dt * 3.2);
  let rE = 0, rA = 0, rU = 0; // 장전: 자세에 섞인 정도 · 손이 총에서 떠난 정도 · 밀어 넣는 순간
  if (a.rlD) { a.rl += dt; const u = a.rl / a.rlD; if (u >= 1 || s.dead || seat) { a.rlD = 0; showMag(o, true); } else { const q = u < 0.14 || u > 0.84 ? 0 : ((u - 0.14) / 0.70 * a.rlN) % 1; rE = ss(u, 0, 0.12) * (1 - ss(u, 0.84, 1)); rA = ss(q, 0.02, 0.34) * (1 - ss(q, 0.50, 0.84)); rU = Math.max(0, 1 - Math.abs(q - 0.90) / 0.08); showMag(o, a.rlN > 1 || u < 0.17 || u > 0.66); } }
  let tws = 0, sU = -1; if (a.sw) { a.sw += dt; sU = a.sw / 0.5; if (sU >= 1 || a.dead || seat || H.kind !== 2 || performance.now() - a.swAt > 1500) { a.sw = 0; sU = -1; } else tws = swk(SW.yaw, sU) * a.swS * 0.0062; } // 칼 휘두르기: 몸통이 함께 틀어짐 (멀어서 안 그리던 사이의 것은 버림)
  a.lean += ((seat ? -0.09 : clampN((s.vf || 0) * 0.024, -0.1, 0.2) * (1 - f)) - a.lean) * Math.min(1, dt * 8);
  a.roll += ((seat ? 0 : clampN(-(s.vs || 0) * 0.03, -0.14, 0.14) * (1 - f)) - a.roll) * Math.min(1, dt * 8);
  a.tw += (H.twist * (1 - f) - a.tw) * Math.min(1, dt * 10);
  if (sp > 0.5) a.walk += dt * (5.2 + sp * 1.1) * ((s.vf || 0) < -0.5 ? -1 : 1);
  else a.walk += (Math.round(a.walk / Math.PI) * Math.PI - a.walk) * Math.min(1, dt * 9); // 멈추면 두 발을 모은 자세로

  // 다리: 걸을 때 허벅지가 앞뒤로 흔들리고, 앞으로 내딛는 쪽 무릎이 굽는다. 엉덩이 높이는 발이 땅에 닿게 맞춤
  const amp = Math.min(1, sp / 6) * (1 - a.air) * (seat ? 0 : 1), A = 0.72 * amp * (1 - a.cr * 0.3), K = 1.2 * amp, still = (1 - amp) * (1 - a.cr) * (1 - f);
  let foot = 0;
  for (let i = 0; i < 2; i++) {
    const ph = a.walk + i * Math.PI, side = i ? 1 : -1;
    let th = A * Math.sin(ph) + (i ? -0.1 : 0.12) * still, kn = -K * Math.max(0, Math.cos(ph)) - 0.1 * (1 - f) - 0.06 * amp;
    th += a.cr * (i ? 0.9 : 1.35); kn -= a.cr * (i ? 2.2 : 2.0);          // 앉기: 오른 무릎을 꿇음
    th += a.air * (i ? 0.15 : 0.6); kn -= a.air * (i ? 0.55 : 0.95);      // 점프: 다리를 당겨 올림
    if (seat) { th = 1.35; kn = -1.25; }
    th += f * (i ? 0.25 : 0.5); kn -= f * (i ? 0.5 : 0.95);               // 쓰러짐: 다리가 풀림
    const L = o.legs[i]; L.thigh.rotation.set(th, 0, side * (0.035 * still + 0.12 * f)); L.knee.rotation.x = kn;
    foot = Math.max(foot, TH * Math.cos(th) + SHIN * Math.cos(th + kn));
  }
  o.hips.position.y = foot + (0.76 - foot) * a.air * 0.6 - a.flinch * a.fl * 0.07;

  // 허리·머리
  const lean = 0.05 * (1 - f) + a.lean + a.cr * 0.4 + a.spr * 0.14 - a.flinch * 0.17 * a.fx + rE * 0.05, sway = Math.sin(a.walk) * 0.07 * amp;
  o.spine.rotation.set(-lean, -a.tw + sway + tws, a.roll + a.flinch * a.fz * 0.16);
  o.spine.position.y = Math.sin(a.t * 1.7) * 0.004 * (1 - f);
  const pitch = (s.pitch || 0) * (1 - f);
  o.head.rotation.set(pitch * 0.75 + lean * 0.8 + a.flinch * (0.2 + a.fh * 0.35) * (a.fh ? Math.sign(a.fx || 1) : 1) - f * 0.25 - rE * 0.24, a.tw - sway - tws + rE * 0.12, -a.roll * 0.6 + f * 0.3);
  // 조준 묶음(팔·총): 몸통의 비틀림·기울임을 되돌려 조준 방향만 남긴다. 달릴 때는 총을 비스듬히 내림
  o.arms.rotation.set((seat ? 0 : pitch) + lean - a.spr * 0.55 + a.kick * 0.05 + rE * 0.10 + rU * 0.06 - a.eq * a.eq * 0.75, a.tw + a.spr * 0.5 - sway, rE * 0.30);
  o.arms.position.z = a.kick * 0.045;
  // 팔: 손은 총을 따라가고(쓰러지면 옆으로 벌어짐), 어깨는 몸통에 붙어 있다
  a.hr.copy(H.r).lerp(RAG_R, f); a.hl.copy(H.l); if (rE > 0) { MAGP.copy(H.r); MAGP.x -= 0.03; MAGP.y -= H.kind === 1 ? 0.12 : 0.09; MAGP.z -= H.kind === 1 ? 0.0 : 0.16; a.hl.lerp(MAGP, rE).lerp(POUCH, rA); a.hl.y += rU * 0.05; } a.hl.lerp(RAG_L, f);
  _q.copy(o.arms.quaternion).invert();
  _s.copy(SHO[0]); _s.z -= o.arms.position.z; _s.applyQuaternion(_q); if (H.kind === 2 && gun) { // 칼과 손을 어깨 둘레로 함께 돌림
    const gp = gun.userData.p0 || (gun.userData.p0 = gun.position.clone()); gun.position.copy(gp); gun.quaternion.identity(); SWR.copy(H.rq || SWR.identity());
    if (sU >= 0) { const d = a.swS, out = swk(SW.out, sU); SWQ.setFromEuler(SWE.set(swk(SW.up, sU) * RAD * (d > 0 ? 1 : 0.55), swk(SW.yaw, sU) * d * RAD, 0)); SWF.setFromAxisAngle(FWD, swk(SW.roll, sU) * d * RAD); SWV.copy(a.hr); swing(a.hr, _s, out); gun.position.sub(SWV).applyQuaternion(SWF).applyQuaternion(SWQ).add(a.hr); gun.quaternion.copy(SWQ).multiply(SWF); SWR.premultiply(gun.quaternion); }
    solveArm(o.armR, o.hand.R, _s, a.hr, H.rq ? SWR : null, f, 1);
  } else solveArm(o.armR, o.hand.R, _s, a.hr, H.rq, f, 1);
  _s.copy(SHO[1]); _s.z -= o.arms.position.z; _s.applyQuaternion(_q); solveArm(o.armL, o.hand.L, _s, a.hl, H.lq, Math.max(f, rA * 0.85), -1);

  // 쓰러짐: 발을 축으로 넘어감 (0 뒤로 눕듯이, 1 앞으로 엎어짐, 2 옆으로), 조금 뒤 땅으로 가라앉음
  if (a.dead) {
    const ang = f * 1.5;
    if (a.fall === 1) o.body.rotation.set(-ang, 0, 0); else if (a.fall === 2) o.body.rotation.set(0, 0, ang); else o.body.rotation.set(ang, 0, 0);
    o.body.position.y = f * 0.14 - Math.max(0, a.deadT - 2.8) * 0.5;
  }
}
// 미리 보기용: 가만히 선 자세
export function rigIdle(o) { animate(o, 0.016, { speed: 0, pitch: 0 }); }
// 총구의 실제 자리 (예광탄이 나가는 곳). 아직 화면에 그려진 적이 없으면 false
export function rigMuzzle(o, out) {
  const H = o.hands[o.w];
  if (!H || !o.g || !o.g.visible) return false;
  out.copy(H.muzzle); o.arms.localToWorld(out);
  return true;
}
