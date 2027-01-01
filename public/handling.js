// SQUAD CLASH 2 — 총의 무게감 (1인칭). 여러 FPS 의 애니메이션을 조사해 정한 원칙을 모든 무기·스킨에 한꺼번에 얹는다
//  · 화면이 먼저, 총이 나중: 시점을 돌리면 총이 늦게 따라오고, 멈추면 지나쳤다가 제자리에 앉음 (데스티니 · 타르코프)
//  · 무게: 무거울수록 느리고 크게 출렁임. 가만히 있어도 완전히 멈추지 않고, 달린 뒤에는 숨이 참 (모던 워페어의 '살아 있는 대기')
//  · 반동은 짧은 용수철(발마다 조금씩 다름) + 쏠수록 쌓였다가 천천히 풀리는 들림 두 겹
//  · 달릴 때는 낮은 곡선으로 좌우 팔을 더 크게 (배틀필드 6), 머리 흔들림은 작게 (미러스 엣지: 눈이 느끼는 대로)
//  · 탄창·노리쇠 소리가 나는 순간 총과 화면이 같이 톡 (발로란트: 보이면서 들리게)
// 모두 겉모습만 바꾸고 실제 조준·탄 방향·쏠 수 있는 시간은 그대로다. 정조준하면 fpv.js 가 (1-ads) 만큼 지워 조준점은 흔들리지 않는다
const TAU = Math.PI * 2, clamp = (v, a, b) => (v < a ? a : v > b ? b : v), mix = (a, b, k) => a + (b - a) * k;
// 정확한 감쇠 용수철 (프레임 수가 달라도 같은 움직임)
class Spring {
  constructor() { this.x = 0; this.v = 0; }
  step(dt, to, hz, z) {
    const w = TAU * hz, d = this.x - to, e = Math.exp(-z * w * dt);
    if (z < 0.999) { const q = w * Math.sqrt(1 - z * z), b = (this.v + z * w * d) / q, c = Math.cos(q * dt), s = Math.sin(q * dt); this.x = to + e * (d * c + b * s); this.v = e * (this.v * c - z * w * b * s - q * d * s); }
    else { const b = this.v + w * d; this.x = to + (d + b * dt) * e; this.v = e * (this.v - w * b * dt); }
    return this.x;
  }
  zero() { this.x = this.v = 0; }
}
// 무게 0(칼) ~ 1(대물 저격총·기관총)
const HEFT = { razor: 0, hx9: 0.12, swarm: 0.16, whisper: 0.16, punk: 0.22, highnoon: 0.3, wasp: 0.34, mist: 0.36, nightfall: 0.5, titan: 0.56, hail: 0.56, sentinel: 0.6, hammer: 0.62, tempest: 0.64, falcon: 0.66, storm: 0.86, rail: 0.94, blitz: 1 };
export const heftOf = (id) => HEFT[id] ?? 0.5;

export function createHandling() {
  const K = {}; for (const k of ['px', 'py', 'pz', 'rx', 'ry', 'rz', 'fz', 'fx', 'fy', 'fr', 'cx', 'cz', 'sp', 'rl', 'eye']) K[k] = new Spring();
  const S = { id: '', h: 0.5, yaw: null, pitch: 0, yr: 0, pr: 0, puff: 0, br: 0, sag: 0, heat: 0, next: 9, t: 0, side: 1, crouch: null, adsUp: false, air: 0 };
  const out = { pos: [0, 0, 0], rot: [0, 0, 0], cam: [0, 0, 0], eye: 0, settle: 0 };
  // 사건: 순간 속도를 더함. 무거울수록 총은 덜, 화면은 더 흔들림
  function shot(kick = 1, kv = 1, kh = 1) { // 허리 사격
    const g = Math.min(2.6, kick), L = mix(1.15, 0.8, S.h); S.side = Math.random() < 0.62 ? -S.side : S.side; S.heat = Math.min(1, S.heat + 0.10 + 0.05 * g);
    K.fz.v += 0.44 * g * L; K.fx.v += 0.78 * g * kv * L * (0.85 + Math.random() * 0.3); K.fy.v += S.side * (0.10 + Math.random() * 0.22) * g * kh; K.fr.v += S.side * (0.25 + Math.random() * 0.5) * g; S.puff = Math.min(1, S.puff + 0.012 * g);
  }
  function beat(k, vol = 1) { // 탄창·노리쇠·장전 손잡이 박자
    const v = vol * mix(0.8, 1.15, S.h);
    if (k === 'clunk') { K.py.v += 0.10 * v; K.rx.v += 0.50 * v; K.rz.v -= 0.34 * v; K.cx.v += 0.13 * v; K.cz.v -= 0.07 * v; }
    else if (k === 'slide') { K.pz.v += 0.12 * v; K.rx.v -= 0.30 * v; K.cx.v -= 0.06 * v; K.cz.v += 0.05 * v; }
    else if (k === 'click') { K.rz.v += 0.16 * v; K.cx.v += 0.03 * v; }
    else if (k === 'shell') { K.py.v += 0.05 * v; K.rx.v += 0.22 * v; K.cx.v += 0.05 * v; }
  }
  function land(vy) { const g = clamp(-vy / 9, 0, 1.4) * mix(0.8, 1.2, S.h); K.py.v -= 1.15 * g; K.rx.v -= 2.5 * g; K.rz.v += 1.3 * g * S.side; K.eye.v -= 1.15 * g; }
  function hurt(rel, dmg = 20) { const g = clamp(dmg / 40, 0.25, 1.2); K.rz.v += Math.sin(rel) * 1.7 * g; K.ry.v -= Math.sin(rel) * 1.0 * g; K.rx.v += Math.cos(rel) * 1.1 * g; K.pz.v += 0.22 * g; } // rel: 맞은 방향 (0 앞, + 왼쪽)
  function equip(id) { S.h = heftOf(id); S.id = id; for (const k of ['px', 'pz', 'ry', 'fz', 'fx', 'fy', 'fr', 'rl']) K[k].zero(); K.py.x = -0.012; K.py.v = 0; K.rx.x = -0.05; K.rx.v = 0; S.heat = 0; S.sag = 0; S.adsUp = false; } // 새 무기는 살짝 아래에서 올라와 앉음
  function reset() { for (const k in K) K[k].zero(); S.yaw = null; S.crouch = null; S.puff = S.heat = S.sag = 0; }
  // i: yaw pitch · vs 오른쪽 속도 · vf 앞 속도 · vy · ground · spr 달리기 · ads 0~1 · bob 걸음 위상 · crouch · reload 장전 중 · still 살펴보기·꺼내기 중
  function update(dt, i) {
    dt = Math.min(dt, 0.1); const h = S.h; S.t += dt; if (!(dt > 0)) return out;
    // 시점 속도 (순간 이동·부활은 무시)
    let dy = 0, dp = 0; if (S.yaw !== null) { dy = i.yaw - S.yaw; dy -= TAU * Math.round(dy / TAU); dp = i.pitch - S.pitch; if (Math.abs(dy) > 1.2 || Math.abs(dp) > 1.2) dy = dp = 0; } S.yaw = i.yaw; S.pitch = i.pitch;
    const q = 1 - Math.exp(-dt * 30); S.yr += (dy / dt - S.yr) * q; S.pr += (dp / dt - S.pr) * q;
    const hz = mix(3.4, 1.9, h), z = mix(0.62, 0.52, h), amp = mix(0.75, 1.25, h), hip = 1 - (i.ads || 0);
    const yl = clamp(S.yr * 0.016, -0.062, 0.062) * amp, pl = clamp(S.pr * 0.015, -0.042, 0.042) * amp, spd = Math.hypot(i.vs, i.vf), mv = clamp(spd / 5.4, 0, 1.25) * (i.ground ? 1 : 0.25);
    // 걸음: 발이 닿을 때 낮고, 좌우로 둥근 8자
    const c = Math.cos(i.bob), s = Math.sin(i.bob), c2 = Math.cos(i.bob * 2), light = h < 0.32, knife = h === 0, run = i.ground ? clamp((spd - 3.2) / 1.9, 0, 1) : 0, sp = clamp(K.sp.step(dt, Math.max(i.spr, knife ? 0.42 * run * clamp(i.vf / 4, 0, 1) : 0), mix(3.6, 2.5, h), 0.7), -0.1, 1.15), wk = mv * (1 - clamp(sp, 0, 1)), rn = run * (1 - clamp(sp, 0, 1)) * mix(1.1, 0.9, h); // 달리기 단추가 없는 게임: 빠르게 움직이면 곧 달리기
    // 숨: 달리면 차오르고 서면 4초쯤에 걸쳐 가라앉음
    { const to = Math.max(i.spr, run * 0.75); S.puff += (to - S.puff) * (1 - Math.exp(-dt * (to > S.puff ? 0.35 : 0.28))); } S.br += dt * mix(1.15, 2.9, S.puff);
    const B = mix(1, 2.3, S.puff) * mix(0.85, 1.2, h), by = Math.sin(S.br) + 0.35 * Math.sin(S.br * 0.43 + 1.3) + 0.18 * Math.sin(S.br * 2.31 + 0.4), bx = Math.sin(S.br * 0.5 + 0.9) + 0.4 * Math.sin(S.br * 0.271 + 2.1);
    // 오래 들고 있으면 조금 처졌다가 고쳐 쥠
    if (spd > 0.6 || i.ads > 0.1 || i.still || i.reload || S.heat > 0.05) { S.sag *= Math.exp(-dt * 5); S.next = S.t + 5 + Math.random() * 4; }
    else { S.sag += (1 - S.sag) * (1 - Math.exp(-dt * 0.22)); if (S.t > S.next) { S.next = S.t + 6 + Math.random() * 6; S.sag *= 0.15; K.py.v += 0.035 * mix(0.6, 1.3, h); K.rz.v += (Math.random() - 0.5) * 0.5; K.ry.v += (Math.random() - 0.5) * 0.3; } }
    if (S.crouch !== null && S.crouch !== !!i.crouch && i.ground) { K.py.v += (i.crouch ? -0.20 : 0.15) * amp; K.rx.v += (i.crouch ? -0.45 : 0.35) * amp; K.rz.v += 0.35 * S.side; } S.crouch = !!i.crouch;
    S.air += ((i.ground ? 0 : 1) - S.air) * (1 - Math.exp(-dt * 12)); S.heat *= Math.exp(-dt * (S.heat > 0.02 ? 2.6 : 8));
    const rl = K.rl.step(dt, i.reload ? 1 : 0, 2.6, 0.75);
    // 용수철이 따라갈 자리
    K.px.step(dt, yl * 0.06 - clamp(i.vs * 0.0016, -0.009, 0.009) * amp, hz, z);
    K.py.step(dt, -pl * 0.06 + clamp(-i.vy * 0.0042, -0.03, 0.036) - 0.0035 * S.sag * h * 2, hz * 1.1, z);
    K.pz.step(dt, clamp(i.vf * 0.0016, -0.009, 0.009) * amp, hz, z);
    K.rx.step(dt, -pl + clamp(i.vy * 0.007, -0.05, 0.04) * S.air - 0.012 * S.sag * h, hz, z);
    K.ry.step(dt, -yl, hz, z);
    K.rz.step(dt, clamp(-i.vs * 0.0125, -0.075, 0.075) + yl * 0.45, hz * 0.9, z * 0.95);
    const fh = mix(8.5, 5.6, h); K.fz.step(dt, 0, fh, 0.5); K.fx.step(dt, 0.020 * S.heat, fh, 0.46); K.fy.step(dt, 0, fh * 0.9, 0.42); K.fr.step(dt, 0, fh * 0.85, 0.4);
    { const b = i.reload || i.still; K.cx.step(dt, 0, b ? 4.2 : 8, b ? 0.48 : 1); K.cz.step(dt, 0, b ? 3.8 : 8, b ? 0.48 : 1); } /* 쏠 수 있을 때는 화면 끄덕임을 바로 재움 → 조준에 영향 없음 */ K.eye.step(dt, 0, 2.5, 0.62);
    // 정조준이 막 끝나면 총이 한 번 앉음
    out.settle = 0; if (i.ads > 0.97 && !S.adsUp) { S.adsUp = true; out.settle = mix(0.5, 1.15, h); } else if (i.ads < 0.5) S.adsUp = false;
    const arc = Math.sin(Math.PI * clamp(i.ads, 0, 1));
    // 달리기 자세: 가벼운 총은 세워서 몸에 붙이고, 긴 총은 낮게 비스듬히, 칼은 팔을 크게 저음
    const lx = light ? -0.004 : 0, ly = light ? -0.03 : -0.044 - 0.010 * h, rX = light ? 0.10 : -0.11, rY = light ? 0.20 : 0.40, rZ = light ? 0.10 : 0.19, R = mix(1, 0.85, h) * (knife ? 1.7 : 1);
    out.pos[0] = (c * 0.005 * wk + s * 0.0090 * rn + bx * 0.0006 * B) * hip + K.px.x + sp * (lx + s * 0.013 * R) - arc * 0.006 * (1 - h * 0.4) - rl * 0.010;
    out.pos[1] = (-(1 + c2) * 0.5 * (0.0060 * wk + 0.0085 * rn) - 0.007 * rn + by * 0.0015 * B) * hip + K.py.x + sp * (ly - (1 + c2) * 0.5 * 0.011 * R) + rl * 0.014 - arc * 0.004 * h;
    out.pos[2] = K.pz.x + K.fz.x + sp * c2 * 0.004;
    out.rot[0] = (by * 0.0017 * B + c2 * 0.0035 * wk + Math.sin(i.bob * 2 + 0.7) * 0.011 * rn) * hip + K.rx.x + K.fx.x + sp * (rX + Math.sin(i.bob * 2 + 0.7) * 0.022 * R);
    out.rot[1] = (bx * 0.0016 * B + c * 0.004 * wk + Math.sin(i.bob - 0.5) * 0.023 * rn) * hip + K.ry.x + K.fy.x + sp * (rY + Math.sin(i.bob - 0.5) * 0.045 * R);
    out.rot[2] = (s * 0.010 * wk + Math.sin(i.bob - 0.9) * 0.034 * rn + bx * 0.0014 * B) * hip + K.rz.x + K.fr.x + sp * (rZ + Math.sin(i.bob - 0.9) * 0.060 * R) + arc * 0.055 * mix(1, 0.7, h);
    out.cam[0] = K.cx.x * (1 - 0.7 * (i.ads || 0)); out.cam[1] = 0; out.cam[2] = K.cz.x * (1 - 0.7 * (i.ads || 0)); out.eye = clamp(K.eye.x, -0.11, 0.05);
    return out;
  }
  return { update, shot, beat, land, hurt, equip, reset, out, get heft() { return S.h; }, get puff() { return S.puff; }, K, S };
}
