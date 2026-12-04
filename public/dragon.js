// SQUAD CLASH 2 — 흑룡 구조 스킨을 살아 있는 용처럼 (발로란트 엘더플레임 참고)
// · 숨: 3.4초마다 들이쉬고 내쉼 — 비늘 틈의 불씨가 숨에 따라 밝아졌다 어두워지고, 머리·턱·날개가 살짝 들썩임
// · 눈 깜빡임 · 가만히 있으면 고개를 돌려 둘러보고 콧김(연기)을 뿜음 · 심장이 뛰고 (달아오르면 빨라짐) 목에서 불티가 피어오름
// · 꺼낼 때: 눈이 깜빡이며 켜지고 → 불길이 몸에서 목을 타고 머리로 올라가며 → 고개를 들고 날개를 펴며 포효, 입에서 불을 뿜고 → 턱을 탁 닫고 제자리
// · 쏠 때: 쏠 때마다 턱이 벌어지며 입에서 불꽃 · 연사 뒤에는 입과 콧구멍에서 연기
// · 장전: 탄창이 빠지면 으르렁거리며 손 쪽을 노려보고 재촉하듯 턱을 딱딱 → 새 탄창이 들어가면 덥석 물고 날개를 털고 콧김 (빈 탄창은 노리쇠를 당길 때 포효)
// · 살펴보기: 고개를 돌려 플레이어를 보고, 날개를 활짝 펴 퍼덕이고, 숨을 들이켜 크게 포효하며 불을 뿜음 → 두 번 물고 → 반대쪽을 보고 콧김
// 손 동작은 기본 총 그대로라 언제 쏠 수 있는지 손으로 읽힘. 정조준 중에는 머리·날개 움직임을 줄이고 연기·불티를 안 뿜어 조준을 가리지 않음.
// 모델 노드 (dragon_titan.py): head(머리, 중심 = 목) · jaw(아래턱: 머리를 따라감) · wing_l·wing_r(날개, 중심 = 어깨) · seam0~8(목 마디 불씨, 0 = 머리 쪽) · heart(심장)
import * as THREE from './vendor/three.module.js';
import { skinNodesOf } from './guns.js';

const D2R = Math.PI / 180;
const sm = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
const ramp = (t, a, b) => sm((t - a) / (b - a));
const win = (t, a, b) => (t <= a || t >= b ? 0 : Math.sin((Math.PI * (t - a)) / (b - a)));
const env = (t, a, b, c, d) => ramp(t, a, b) * (1 - ramp(t, c, d));
const SEAM_U = [768, 748, 727, 706, 683, 660, 544, 522, 500]; // 목 마디 경계 (설계 u mm)
const SEAM_S = SEAM_U.map((u) => (u - 500) / 268);              // 몸 0 → 머리 1
const neckDims = (u) => { if (u <= 706) return [20, -34, 20]; const t = sm((u - 706) / 82); return [20 - 4.5 * t, -34 + 8 * t, 20 - 6.5 * t]; };
const rootPt = (out, u, v, x) => out.set(x * 0.001, (u - 358) * 0.001 + 0.03, (v + 40) * 0.001 + 0.03); // 설계 좌표 → 총 root 좌표 (m)

// ───────────── 불티 · 불꽃 · 연기 (작은 그림 조각) ─────────────
let TEX = null;
function texes() {
  if (TEX) return TEX;
  const mk = (draw) => { const c = document.createElement('canvas'); c.width = c.height = 64; draw(c.getContext('2d')); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const radial = (stops) => (g) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 31); for (const [o, c] of stops) gr.addColorStop(o, c); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); };
  TEX = {
    ember: mk(radial([[0, 'rgba(255,255,235,1)'], [0.22, 'rgba(255,180,70,1)'], [0.55, 'rgba(255,70,15,0.4)'], [1, 'rgba(255,30,0,0)']])),
    flame: mk(radial([[0, 'rgba(255,250,215,1)'], [0.28, 'rgba(255,195,90,0.95)'], [0.62, 'rgba(255,80,20,0.5)'], [1, 'rgba(190,20,0,0)']])),
    smoke: mk((g) => { for (let i = 0; i < 8; i++) { const x = 18 + Math.random() * 28, y = 18 + Math.random() * 28, r = 9 + Math.random() * 13, gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, 'rgba(255,255,255,0.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); } }),
  };
  return TEX;
}
// parent 안에 조각 n 개. spawn 은 세계 좌표(부모가 돌지 않은 무리: vmScene · 무기고 묶음)를 받음
export function makeDragonFx(parent, n = 72) {
  const T = texes(), G = new THREE.Group(); G.name = 'dragon_fx'; G.renderOrder = 4; parent.add(G);
  const P = [], tmp = new THREE.Vector3();
  for (let i = 0; i < n; i++) {
    const m = new THREE.SpriteMaterial({ map: T.ember, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false });
    const s = new THREE.Sprite(m); s.visible = false; s.renderOrder = 4; G.add(s);
    P.push({ s, m, life: 0, max: 1, v: new THREE.Vector3(), k: 'ember', s0: 0.003, s1: 0.003, seed: Math.random() * 10, rot: 0 });
  }
  let next = 0;
  function spawn(k, wpos, wvel, life, s0, s1) {
    let p = null;
    for (let i = 0; i < n; i++) { const q = P[(next + i) % n]; if (q.life <= 0) { p = q; next = (next + i + 1) % n; break; } }
    if (!p) { p = P[next]; next = (next + 1) % n; } // 다 쓰이면 가장 오래된 것부터
    if (p.k !== k) { p.k = k; p.m.map = T[k]; p.m.blending = k === 'smoke' ? THREE.NormalBlending : THREE.AdditiveBlending; p.m.needsUpdate = true; }
    G.updateWorldMatrix(true, false);
    p.s.position.copy(G.worldToLocal(tmp.copy(wpos))); p.v.copy(wvel); p.life = p.max = life; p.s0 = s0; p.s1 = s1; p.rot = (Math.random() - 0.5) * 2;
    p.m.rotation = Math.random() * 6.28; p.s.visible = true; p.s.scale.setScalar(s0);
  }
  function update(dt) {
    for (const p of P) {
      if (p.life <= 0) continue;
      p.life -= dt; if (p.life <= 0) { p.s.visible = false; continue; }
      const t = 1 - p.life / p.max;
      if (p.k === 'smoke') { p.v.y += 0.03 * dt; p.v.multiplyScalar(1 - 0.9 * dt); p.m.rotation += p.rot * dt; p.m.color.setRGB(0.34, 0.32, 0.33); p.m.opacity = 0.8 * Math.pow(Math.sin(Math.PI * Math.min(1, t * 1.15)), 0.7); }
      else if (p.k === 'flame') { p.v.multiplyScalar(1 - 4.5 * dt); p.m.color.setRGB(1, 1 - 0.55 * t, 0.85 - 0.8 * t); p.m.opacity = Math.pow(1 - t, 1.3); }
      else { p.v.y += 0.02 * dt; p.v.multiplyScalar(1 - 1.4 * dt); p.m.color.setRGB(1, 0.72 - 0.3 * t, 0.35 - 0.25 * t); p.m.opacity = (1 - t) * (0.65 + 0.35 * Math.sin(p.seed + t * 38)); }
      p.s.position.addScaledVector(p.v, dt);
      p.s.scale.setScalar(p.s0 + (p.s1 - p.s0) * (p.k === 'flame' ? Math.sqrt(t) : t));
    }
  }
  function clear() { for (const p of P) { p.life = 0; p.s.visible = false; } }
  return { group: G, spawn, update, clear, set visible(v) { G.visible = v; } };
}

// ───────────── 용 (구조 스킨을 입은 총 root 하나에 하나) ─────────────
const EV = { // 동작 시각(동작 클립 시간 초) → 일
  Draw: [[0.2, 'thump'], [0.42, 'roar'], [0.8, 'chomp'], [0.93, 'puff']],
  Reload: [[0.17, 'growl'], [1.32, 'chomp'], [1.43, 'snort']],
  ReloadEmpty: [[0.17, 'growl'], [1.32, 'chomp'], [1.43, 'snort'], [1.63, 'roar']],
  Inspect: [[0.1, 'growl'], [1.05, 'roar'], [2.22, 'chomp'], [2.47, 'chomp'], [3.0, 'snort']],
};
function poseDraw(t, p) { // 깨어남: 1.05 초 동작
  p.eye *= t < 0.13 ? 0 : t < 0.3 ? (Math.sin(t * 95) > -0.2 ? 1 : 0.15) * ramp(t, 0.13, 0.2) : 1;
  p.glow *= 0.2 + 0.8 * ramp(t, 0.12, 0.5); p.glow += 0.9 * win(t, 0.42, 0.88);
  p.hp += -6 * (1 - ramp(t, 0.08, 0.42)) + 11 * env(t, 0.38, 0.55, 0.72, 0.88) - 2.5 * win(t, 0.86, 1.03);
  p.jaw += 27 * env(t, 0.4, 0.56, 0.7, 0.8);
  p.hy += 3.5 * win(t, 0.5, 0.86) * Math.sin(t * 34);
  p.wo += 34 * env(t, 0.4, 0.58, 0.7, 0.95) + 4 * win(t, 0.88, 1.04) * Math.sin(t * 42);
  p.wu += 16 * env(t, 0.4, 0.58, 0.7, 0.95);
  p.wave = ramp(t, 0.2, 0.58); p.wavek = win(t, 0.18, 0.74);   // 불길이 몸 → 머리로
  p.flame = win(t, 0.48, 0.75);
}
function poseReload(t, p, empty) { // 장전: 2.25 / 2.7 초
  const watch = env(t, 0.1, 0.3, 1.15, 1.32);
  p.hp += -8 * watch + 6 * win(t, 1.28, 1.62);
  p.hy += (9 + 3 * Math.sin(t * 6)) * watch;
  p.jaw += 12 * win(t, 0.12, 0.45) + 6 * win(t, 0.62, 0.74) + 6 * win(t, 0.84, 0.96) + 5 * win(t, 1.02, 1.12);
  p.wo += 8 * watch + 18 * win(t, 1.3, 1.62); p.wu += 5 * watch + 10 * win(t, 1.3, 1.62);
  p.glow += 0.6 * win(t, 1.28, 1.72);
  p.wave = 1 - ramp(t, 1.3, 1.66); p.wavek = win(t, 1.28, 1.72); // 먹고 나서 불길이 머리 → 몸으로
  if (empty) { const r = env(t, 1.62, 1.74, 1.95, 2.28); p.hp += 10 * r; p.jaw += 24 * r; p.wo += 14 * r; p.wu += 8 * r; p.hy += 3 * r * Math.sin(t * 34); p.flame = win(t, 1.66, 1.92); p.glow += 0.7 * r; }
}
function poseInspect(t, p) { // 살펴보기: 4 초
  p.hy += 14 * env(t, 0.05, 0.45, 1.0, 1.3) - 10 * env(t, 2.7, 3.1, 3.5, 3.9);
  p.hp += 8 * env(t, 0.05, 0.45, 2.2, 2.6) + 4 * env(t, 1.0, 1.25, 1.9, 2.1);
  p.eye *= 1 + 0.7 * env(t, 0.05, 0.3, 2.2, 2.6);
  const roar = env(t, 1.0, 1.3, 1.85, 2.05), wing = env(t, 0.45, 0.9, 2.3, 2.9);
  p.jaw += 30 * roar + 14 * win(t, 2.2, 2.38) + 14 * win(t, 2.45, 2.63);
  p.hy += 6 * roar * Math.sin(t * 31);
  p.wo += 42 * wing; p.wu += 20 * wing + 9 * wing * Math.sin((t - 0.45) * 2 * Math.PI * 2.2);
  p.glow += 0.8 * roar + 0.3 * wing;
  p.wave = ramp(t, 0.6, 1.1); p.wavek = win(t, 0.55, 1.2);   // 숨을 들이켜 불길을 모음
  p.flame = 1.2 * win(t, 1.18, 1.86);
}

// root: 구조 스킨을 입은 총 root (1인칭 S.root 또는 무기고 복제). fx: makeDragonFx. sound(k): 'roar'|'growl'|'snort'|'chomp'
export function makeDragon(root, { fx = null, sound = null } = {}) {
  const W = skinNodesOf(root), N = W && W.nodes;
  if (!N || !N.head || !N.head.length) return null;
  const head = N.head, jaw = N.jaw || [], wl = N.wing_l || [], wr = N.wing_r || [];
  const mats = (objs, re) => { const out = []; for (const o of objs) o.traverse((m) => { if (!m.isMesh || !m.material || !re.test(m.material.name || '')) return; if (!m.userData.ownMat) { m.material = m.material.clone(); m.userData.ownMat = true; } out.push({ m: m.material, k: m.material.emissiveIntensity || 1 }); }); return out; };
  const D = {
    eyes: mats(head, /eye/), throat: mats(head, /ember|glow/), mouth: mats(jaw, /ember|glow/), wingGlow: mats([...wl, ...wr], /ember|glow/), heart: mats(N.heart || [], /ember|glow/),
    seams: SEAM_U.map((_, i) => mats(N['seam' + i] || [], /ember|glow/)),
    head0: head.map((o) => o.quaternion.clone()), jaw0: jaw.map((o) => o.quaternion.clone()), wl0: wl.map((o) => o.quaternion.clone()), wr0: wr.map((o) => o.quaternion.clone()),
    jawOff: jaw.map(() => new THREE.Vector3()), hq: new THREE.Quaternion(),
    t: Math.random() * 3, act: '', ct: 0, done: new Set(), lastShot: 0,
    blinkT: 1.5 + Math.random() * 2, blinkAt: -9, blink2: false, lookT: 4 + Math.random() * 3, lookAt: -9, lookDir: 1, snort: false,
    showT: 0, showSound: false, thumpAt: -9, hb: 0, flAcc: 0, emAcc: 0, smAcc: 0, smokeT: 0,
    C: { hp: 0, hy: 0, hr: 0, jaw: 0, wo: 0, wu: 0 },
  };
  const P = { hp: 0, hy: 0, hr: 0, jaw: 0, wo: 0, wu: 0, eye: 1, glow: 1, wave: 0, wavek: 0, flame: 0 };
  const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1);
  const qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), qc = new THREE.Quaternion(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), vel = new THREE.Vector3();
  // 입·콧구멍: 머리 중심(목, 설계 792,-4) 기준 좌표
  const MOUTH = new THREE.Vector3(0, 0.132, -0.004), NOSE = [new THREE.Vector3(0.0036, 0.122, 0.0085), new THREE.Vector3(-0.0036, 0.122, 0.0085)], FWD = new THREE.Vector3(0, 0.05, 0);

  function setHead(p, y, r) {
    qa.setFromAxisAngle(Z, y * D2R); qb.setFromAxisAngle(X, p * D2R); qc.setFromAxisAngle(Y, r * D2R);
    D.hq.copy(qa).multiply(qb).multiply(qc);
    for (let i = 0; i < head.length; i++) head[i].quaternion.copy(D.head0[i]).multiply(D.hq);
  }
  function setJaw(a) { // 머리를 따라 돌고(경첩 위치까지) 자기 경첩으로 벌어짐 — 총구 파츠가 위치를 옮겨도 지금 위치 기준
    qa.setFromAxisAngle(X, -a * D2R);
    for (let i = 0; i < jaw.length; i++) {
      const j = jaw[i]; j.position.sub(D.jawOff[i]);
      v1.copy(j.position).sub(head[0].position); v2.copy(v1).applyQuaternion(D.hq).sub(v1);
      j.position.add(v2); D.jawOff[i].copy(v2);
      j.quaternion.copy(D.jaw0[i]).multiply(D.hq).multiply(qa);
    }
  }
  function setWings(o, u) { // o 바깥으로 펼침 · u 들어 올림 (도)
    qb.setFromAxisAngle(X, -u * D2R);
    qa.setFromAxisAngle(Z, -o * D2R); for (let i = 0; i < wl.length; i++) wl[i].quaternion.copy(D.wl0[i]).multiply(qa).multiply(qb);
    qa.setFromAxisAngle(Z, o * D2R); for (let i = 0; i < wr.length; i++) wr[i].quaternion.copy(D.wr0[i]).multiply(qa).multiply(qb);
  }
  function mouthW(out, dir) { head[0].localToWorld(out.copy(MOUTH)); if (dir) { head[0].localToWorld(dir.copy(MOUTH).add(FWD)); dir.sub(out).normalize(); } return out; }
  function flame(k) { // 입에서 앞으로 뿜는 불꽃 한 조각
    mouthW(v1, v2); vel.copy(v2).multiplyScalar(0.7 + Math.random() * 0.7);
    vel.x += (Math.random() - 0.5) * 0.22; vel.y += (Math.random() - 0.5) * 0.22 + 0.05; vel.z += (Math.random() - 0.5) * 0.22;
    fx.spawn('flame', v1, vel, 0.12 + Math.random() * 0.15, 0.011 * k, 0.038 * k);
  }
  function emberAt(pos, up, k = 1) { vel.set((Math.random() - 0.5) * 0.02, up, (Math.random() - 0.5) * 0.02); fx.spawn('ember', pos, vel, 0.7 + Math.random() * 0.8, 0.0026 * k, 0.001); }
  function burst(k) { for (let i = 0; i < 4; i++) flame(k * (0.7 + Math.random() * 0.4)); for (let i = 0; i < 2; i++) { mouthW(v1, v2); vel.copy(v2).multiplyScalar(0.4 + Math.random() * 0.5); vel.x += (Math.random() - 0.5) * 0.3; vel.y += Math.random() * 0.25; vel.z += (Math.random() - 0.5) * 0.3; fx.spawn('ember', v1, vel, 0.35 + Math.random() * 0.35, 0.0028, 0.0012); } }
  function smoke(nose) {
    if (nose) head[0].localToWorld(v1.copy(NOSE[Math.random() < 0.5 ? 0 : 1])); else mouthW(v1);
    vel.set((Math.random() - 0.5) * 0.02, 0.03 + Math.random() * 0.03, (Math.random() - 0.5) * 0.02);
    fx.spawn('smoke', v1, vel, 1.1 + Math.random() * 0.8, 0.01, 0.05);
  }
  function seamEmber() {
    const j = (Math.random() * SEAM_U.length) | 0, u = SEAM_U[j], a = (0.12 + Math.random() * 0.76) * Math.PI, [hw, vb, vt] = neckDims(u);
    root.localToWorld(rootPt(v1, u, (vb + vt) / 2 + ((vt - vb) / 2) * Math.sin(a) * 1.02, hw * Math.cos(a) * 1.02));
    emberAt(v1, 0.025 + Math.random() * 0.035);
  }
  function doEvent(k, quiet) {
    if (k === 'thump') { D.thumpAt = D.t; return; }
    if (k === 'puff') { if (fx) for (let i = 0; i < 4; i++) smoke(true); return; }
    if (k === 'snort' && fx) for (let i = 0; i < 5; i++) smoke(true);
    if (!quiet && sound) sound(k);
  }

  // st: { act 동작 이름 | 'show'(무기고), ct 동작 시간, fire 0~1, heat 0~1, ads 0~1, shot 쏜 횟수, vis 보이는지 }
  function tick(dt, st = {}) {
    dt = Math.min(dt, 0.05); D.t += dt;
    const show = st.act === 'show', act = show ? 'show' : st.act || 'Idle', ads = st.ads || 0, heat = st.heat || 0, fire = st.fire || 0;
    let ct = st.ct || 0;
    if (show) { D.showT += dt; if (D.showT > 9.5) D.showT = 0; ct = D.showT; }
    if (act !== D.act || ct < D.ct - 1e-3) { D.act = act; D.done = new Set(); }
    D.ct = ct;
    const p = P; p.hp = p.hy = p.hr = p.jaw = p.wo = p.wu = p.wave = p.wavek = p.flame = 0; p.eye = 1; p.glow = 1;
    // 숨
    const br = 0.5 - 0.5 * Math.cos((D.t * 2 * Math.PI) / 3.4);
    p.hp += 0.9 * br; p.jaw += 1.6 * br; p.wu += 1.8 * br; p.wo += 0.8 * br; p.glow *= 0.8 + 0.45 * br;
    // 눈 깜빡임
    D.blinkT -= dt; if (D.blinkT <= 0) { D.blinkAt = D.t; D.blinkT = 2.8 + Math.random() * 3.6; D.blink2 = Math.random() < 0.3; }
    { const b = D.t - D.blinkAt; p.eye *= Math.max(0, 1 - win(b, 0, 0.13) - (D.blink2 ? win(b, 0.2, 0.33) : 0)); }
    // 둘러보기 (가만히 있을 때만)
    const idleLike = act === 'Idle' || (show && D.showT > 1.4);
    if (idleLike && ads < 0.1 && fire < 0.05) { D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookDir = Math.random() < 0.5 ? -1 : 1; D.lookT = 6 + Math.random() * 5; D.snort = Math.random() < 0.55; } }
    { const l = D.t - D.lookAt, e = env(l, 0, 0.55, 1.35, 2.1); p.hy += 8 * D.lookDir * e; p.hr += 4 * D.lookDir * e; p.hp += 2.5 * e;
      if (D.snort && l >= 1.5) { D.snort = false; doEvent('snort', show); } }
    // 동작
    if (act === 'Draw' || (show && D.showT < 1.1)) poseDraw(act === 'Draw' ? ct : D.showT, p);
    else if (act === 'Reload' || act === 'ReloadEmpty') poseReload(ct, p, act === 'ReloadEmpty');
    else if (act === 'Inspect') poseInspect(ct, p);
    const evs = EV[act === 'show' ? 'Draw' : act];
    if (evs) for (const [tt, k] of evs) if (ct >= tt && !D.done.has(tt + k)) { D.done.add(tt + k); if (ct - tt < 0.3) doEvent(k, show && !D.showSound); }
    if (show && D.showT >= 1.1) D.showSound = false;
    // 정조준: 머리·날개 움직임을 줄임 (쏠 때 턱은 그대로)
    const am = 1 - 0.85 * ads; p.hp *= am; p.hy *= am; p.hr *= am; p.wo *= am; p.wu *= am;
    // 쏠 때: 턱이 벌어지고 고개가 살짝 들림 · 달아오름
    const f = Math.min(1, fire * 1.4), h = heat * heat * (3 - 2 * heat);
    p.jaw += 17 * f; p.hp += 2.2 * f; p.glow += 1.1 * h;
    // 부드럽게 따라감 (끊긴 동작도 튀지 않게)
    const C = D.C, k = (r) => 1 - Math.exp(-dt * r);
    C.hp += (p.hp - C.hp) * k(16); C.hy += (p.hy - C.hy) * k(14); C.hr += (p.hr - C.hr) * k(14);
    C.jaw += (p.jaw - C.jaw) * k(38); C.wo += (p.wo - C.wo) * k(13); C.wu += (p.wu - C.wu) * k(13);
    setHead(C.hp, C.hy, C.hr); setJaw(Math.max(0, C.jaw)); setWings(Math.max(0, C.wo), C.wu);
    // 불빛
    const base = (0.35 + 1.5 * h) * p.glow;
    for (let i = 0; i < D.seams.length; i++) { const w = p.wavek * 2.2 * Math.exp(-(((SEAM_S[i] - p.wave) / 0.13) ** 2)); for (const g of D.seams[i]) g.m.emissiveIntensity = g.k * (base + w); }
    for (const g of D.wingGlow) g.m.emissiveIntensity = g.k * (base * 0.9 + 0.6 * Math.min(1, C.wo / 30));
    const per = 1.15 - 0.5 * h; D.hb = (D.hb + dt / per) % 1;
    const tp = D.hb * per, beat = Math.exp(-((tp / 0.06) ** 2)) + 0.6 * Math.exp(-(((tp - 0.2) / 0.06) ** 2)) + 1.4 * win(D.t - D.thumpAt, 0, 0.25);
    for (const g of D.heart) g.m.emissiveIntensity = g.k * (0.4 + 1.1 * beat + 0.6 * h);
    const jo = Math.min(1, Math.max(0, C.jaw) / 25);
    for (const g of D.throat) g.m.emissiveIntensity = g.k * (0.45 + 0.35 * br + 1.6 * jo + 0.8 * h + 1.5 * p.flame);
    for (const g of D.mouth) g.m.emissiveIntensity = g.k * (0.5 + 1.4 * jo + 0.6 * h + 1.2 * p.flame);
    for (const g of D.eyes) g.m.emissiveIntensity = g.k * p.eye;
    // 불티·불꽃·연기
    if (fx) {
      const live = st.vis !== false && head[0].visible, calm = 1 - ads;
      if (!live) { D.lastShot = st.shot || 0; return; }
      if ((st.shot || 0) !== D.lastShot) { D.lastShot = st.shot || 0; burst(1 - 0.45 * ads); }
      if (p.flame > 0) { D.flAcc += dt * 150 * p.flame; while (D.flAcc > 1) { D.flAcc -= 1; flame(0.8 + 0.6 * p.flame); } }
      D.emAcc += dt * (1.1 + 5 * h) * calm; while (D.emAcc > 1) { D.emAcc -= 1; seamEmber(); }
      if (fire > 0.3) D.smokeT = 1.6; else D.smokeT = Math.max(0, D.smokeT - dt);
      if (fire < 0.08 && D.smokeT > 0 && h > 0.08) { D.smAcc += dt * 14 * Math.min(1, h * 1.6) * calm; while (D.smAcc > 1) { D.smAcc -= 1; smoke(Math.random() < 0.45); } }
    }
  }
  return { tick, roar() { D.showT = 0; D.showSound = true; D.done = new Set(); }, get head() { return head; } };
}
