// SQUAD CLASH 2 — 흑룡 구조 스킨을 살아 있는 용처럼 (발로란트 엘더플레임 참고)
// · 숨: 3.4초마다 들이쉬고 내쉼 — 비늘 틈의 불씨가 숨에 따라 밝아졌다 어두워지고, 머리·턱·날개가 살짝 들썩임
// · 눈 깜빡임 · 가만히 있으면 고개를 돌려 둘러보고 콧김(연기)을 뿜음 · 심장이 뛰고 (달아오르면 빨라짐) 목에서 불티가 피어오름
// · 꺼낼 때: 눈이 깜빡이며 켜지고 → 불길이 몸에서 목을 타고 머리로 올라가며 → 고개를 들고 날개를 펴며 포효, 입에서 불을 뿜고 → 턱을 탁 닫고 제자리
// · 쏠 때: 쏠 때마다 턱이 벌어지며 입에서 불꽃 · 연사 뒤에는 입과 콧구멍에서 연기
// · 장전: 탄창이 빠지면 으르렁거리며 손 쪽을 노려보고 재촉하듯 턱을 딱딱 → 새 탄창이 들어가면 덥석 물고 날개를 털고 콧김 (빈 탄창은 노리쇠를 당길 때 포효)
// · 살펴보기: 고개를 돌려 플레이어를 보고, 날개를 활짝 펴 퍼덕이고, 숨을 들이켜 크게 포효하며 불을 뿜음 → 두 번 물고 → 반대쪽을 보고 콧김
// 손 동작은 기본 총 그대로라 언제 쏠 수 있는지 손으로 읽힘. 정조준 중에는 머리·날개 움직임을 줄이고 연기·불티를 안 뿜어 조준을 가리지 않음.
// 스킨마다 용의 생김새·성격이 다름 (SPEC): 타이탄 = 총이 된 성룡(위엄·포효) · 스웜 = 슬라이드에 매달린 새끼 용(호들갑·쏠 때마다 턱을 딱딱)
// 모델 노드: neck(목, 있으면 머리·턱이 따라감) · head(머리, 중심 = 목) · jaw(아래턱) · 날개(wing_l·wing_r 또는 wing_u·wing_d) · seam…(불씨 이음) · heart · tailtip(꼬리 끝)
import * as THREE from './vendor/three.module.js';
import { skinNodesOf } from './guns.js';

const D2R = Math.PI / 180;
const sm = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
const ramp = (t, a, b) => sm((t - a) / (b - a));
const win = (t, a, b) => (t <= a || t >= b ? 0 : Math.sin((Math.PI * (t - a)) / (b - a)));
const env = (t, a, b, c, d) => ramp(t, a, b) * (1 - ramp(t, c, d));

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
    jet: mk(radial([[0, 'rgba(240,255,255,1)'], [0.25, 'rgba(120,235,255,0.95)'], [0.6, 'rgba(20,140,255,0.42)'], [1, 'rgba(0,60,200,0)']])),
    ring: mk((g) => { const gr = g.createRadialGradient(32, 32, 20, 32, 32, 31); gr.addColorStop(0, 'rgba(255,190,90,0)'); gr.addColorStop(0.62, 'rgba(255,214,140,0.9)'); gr.addColorStop(0.74, 'rgba(255,250,225,1)'); gr.addColorStop(0.84, 'rgba(255,190,90,0.55)'); gr.addColorStop(1, 'rgba(255,150,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); }),
    spray: mk((g) => { for (let i = 0; i < 26; i++) { const a = Math.random() * 6.28, r = Math.pow(Math.random(), 0.7) * 27, q = 1 + Math.random() * 3.4, x = 32 + Math.cos(a) * r, y = 32 + Math.sin(a) * r, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, 'rgba(235,252,255,0.95)'); gr.addColorStop(1, 'rgba(150,225,255,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, q * 2, q * 2); } }),
    bubble: mk((g) => { const gr = g.createRadialGradient(32, 32, 15, 32, 32, 28); gr.addColorStop(0, 'rgba(120,220,255,0.05)'); gr.addColorStop(0.7, 'rgba(150,230,255,0.28)'); gr.addColorStop(0.9, 'rgba(230,252,255,0.95)'); gr.addColorStop(1, 'rgba(200,245,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); const h = g.createRadialGradient(23, 22, 0, 23, 22, 7); h.addColorStop(0, 'rgba(255,255,255,1)'); h.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = h; g.fillRect(0, 0, 64, 64); }),
  };
  return TEX;
}
// parent 안에 조각 n 개. spawn 은 세계 좌표(부모가 돌지 않은 무리: vmScene · 무기고 묶음)를 받음
export function makeDragonFx(parent, n = 130) {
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
    if (p.k !== k) { p.k = k; p.m.map = T[k]; p.m.blending = k === 'smoke' || k === 'bubble' ? THREE.NormalBlending : THREE.AdditiveBlending; p.m.needsUpdate = true; }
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
      else if (p.k === 'jet') { p.v.multiplyScalar(1 - 4.5 * dt); p.m.color.setRGB(0.75 - 0.6 * t, 0.95 - 0.35 * t, 1); p.m.opacity = 0.85 * Math.pow(1 - t, 1.3); }
      else if (p.k === 'ring') { p.v.multiplyScalar(1 - 2.2 * dt); p.m.rotation = 0; p.m.color.setRGB(1, 1, 1); p.m.opacity = 0.55 * Math.min(1, t * 9) * Math.pow(1 - t, 1.7); }
      else if (p.k === 'spray') { p.v.y -= 0.5 * dt; p.v.multiplyScalar(1 - 2.6 * dt); p.m.rotation += p.rot * dt; p.m.color.setRGB(0.8, 0.95, 1); p.m.opacity = 0.8 * Math.pow(1 - t, 1.5); }
      else if (p.k === 'bubble') { p.v.y += 0.05 * dt; p.v.multiplyScalar(1 - 1.6 * dt); p.m.rotation = 0; p.s.position.x += Math.sin(p.seed + t * 16) * 0.012 * dt; p.m.color.setRGB(1, 1, 1); p.m.opacity = 0.85 * Math.min(1, (1 - t) * 6, t * 12); }
      else { p.v.y += 0.02 * dt; p.v.multiplyScalar(1 - 1.4 * dt); p.m.color.setRGB(1, 0.72 - 0.3 * t, 0.35 - 0.25 * t); p.m.opacity = (1 - t) * (0.65 + 0.35 * Math.sin(p.seed + t * 38)); }
      p.s.position.addScaledVector(p.v, dt);
      p.s.scale.setScalar(p.s0 + (p.s1 - p.s0) * (p.k === 'flame' || p.k === 'ring' ? Math.sqrt(t) : t));
    }
  }
  function clear() { for (const p of P) { p.life = 0; p.s.visible = false; } }
  return { group: G, spawn, update, clear, set visible(v) { G.visible = v; } };
}

// ───────────── 스킨마다 다른 용 (생김새 · 성격 · 동작 박자) ─────────────
// 자세 값 p: hp·hy·hr 머리 상하·좌우·기울기 · np·ny 목 상하·좌우 · jaw 턱 · wo·wu 날개 (스킨마다 뜻이 다름) · bz 날개 떨림 · tl 꼬리 끝
//           eye 눈 밝기 · glow 불빛 · wave·wavek 불길이 몸을 타고 흐르는 자리·세기 (0 꼬리/몸 → 1 머리) · flame 입에서 뿜는 불
// ── 흑룡 타이탄: 총이 된 성룡 — 느리고 묵직한 숨, 둘러보기, 포효 ──
// (nx·nz 목이 왼쪽·위로 휨 · nb 목이 뿌리부터 휨 · tx·tc 꼬리 흔들기·말기 · egg 알의 불) 시간은 tools/anim/dragon_titan.mjs 의 동작과 같음
const flap = (t, a, n, per) => { const u = (t - a) / per; return u <= 0 || u >= n ? 0 : Math.sin(2 * Math.PI * u) * Math.min(1, u * 3, (n - u) * 1.5); }; // 날갯짓
function titanDraw(t, p) { // 1.6 초: 축 처져 자다가 → 화들짝 깨어 날아오르려 하고 → 목을 잡히자 포효 → 날개를 접음
  const limp = 1 - ramp(t, 0.1, 0.3), roar = env(t, 0.62, 0.72, 0.92, 1.02);
  p.eye *= t < 0.08 ? 0 : t < 0.26 ? (Math.sin(t * 95) > -0.2 ? 1 : 0.15) * ramp(t, 0.08, 0.16) : 1 + 0.6 * roar;
  p.glow *= 0.15 + 0.85 * ramp(t, 0.12, 0.5); p.glow += 1.1 * win(t, 0.55, 1.05);
  p.nz += -34 * limp + 20 * win(t, 0.2, 0.5) - 10 * win(t, 0.52, 0.68) + 34 * roar; p.nx += 26 * win(t, 0.22, 0.42) - 30 * win(t, 0.36, 0.6) + 7 * roar * Math.sin(t * 38);
  p.hp += -10 * limp + 12 * roar; p.hr += 12 * win(t, 0.24, 0.5) * Math.sin(t * 26); p.jaw += 10 * win(t, 0.24, 0.5) + 31 * roar;
  p.wo += 46 * env(t, 0.2, 0.34, 0.98, 1.4); p.wu += 34 * flap(t, 0.22, 2, 0.2) + 20 * env(t, 0.6, 0.72, 0.95, 1.35) + 4 * roar * Math.sin(t * 60);
  p.tx += 26 * win(t, 0.2, 0.7) * Math.sin(t * 17); p.tc += -16 * win(t, 0.25, 0.9);
  p.wave = ramp(t, 0.24, 0.68); p.wavek = win(t, 0.2, 0.85); p.flame = 2.1 * env(t, 0.62, 0.68, 0.86, 1.0);
}
function titanReload(t, p, empty) { // 3.0 / 3.2 초: 식은 알을 털어 냄 → 새 알에 불을 뿜어 달굼 → 덥석 쥠 (빈 탄창: 등지느러미를 스스로 젖히며 불기둥)
  const k = empty ? 0.9 : 1, u = t / k, S = 1.78, see = env(u, 0.56, 0.96, 1.42, 1.62), fire = env(u, 1.06, 1.14, 1.35, 1.42), g = u - S;
  p.nx += 14 * win(u, 0.12, 0.5) + 6 * see; p.nz += 12 * win(u, 0.1, 0.42) - 96 * see + 24 * win(g, 0, 0.34) - 8 * win(g, 0.3, 0.6); p.nb = 0.62 * env(u, 0.3, 0.6, 1.5, 1.8);
  p.hy += 4 * see; p.hp += -16 * see + 5 * fire + 8 * win(g, 0, 0.3); p.hr += 10 * win(u, 0.62, 1.04) + 9 * win(u, 0.22, 0.44) * Math.sin(u * 40);
  p.jaw += 9 * win(u, 0.1, 0.4) + 12 * win(u, 0.84, 1.06) + 32 * fire + 13 * win(g, 0, 0.26);
  p.wo += 16 * win(u, 0.16, 0.5) + 12 * see + 40 * env(g, -0.02, 0.09, 0.3, 0.7); p.wu += 22 * flap(u, 0.2, 1.5, 0.17) + 8 * see + 30 * flap(g, 0, 1.5, 0.24);
  p.tx += 18 * win(u, 0.1, 0.6) * Math.sin(u * 19) + 12 * see * Math.sin(u * 7); p.tc += 14 * win(g, 0, 0.5);
  p.glow *= 1 - 0.72 * env(u, 0.22, 0.4, 1.6, S); p.glow += 0.9 * fire + 1.5 * win(g, 0, 0.55); // 알이 빠지면 몸의 불이 사그라들고, 새 알을 쥐면 확 살아남
  p.eye *= 1 + 0.5 * see; p.egg = u < 0.29 ? 1 - 0.8 * ramp(u, 0.08, 0.26) : u < 0.62 ? 0.12 : 0.12 + 4.4 * ramp(u, 1.12, 1.44) * (1 - 0.72 * ramp(g, 0.02, 0.5));
  p.wave = ramp(g, 0, 0.42); p.wavek = win(g, -0.02, 0.5) * 1.3; p.flame = 1.9 * fire; p.fire = 0.45;
  if (empty) { const r = env(t, 2.12, 2.22, 2.44, 2.6); p.nz += 38 * r; p.nx += 7 * r * Math.sin(t * 36); p.hp += 11 * r; p.jaw += 32 * r; p.wo += 44 * env(t, 2.08, 2.2, 2.5, 2.95); p.wu += 24 * r; p.tx += 20 * r * Math.sin(t * 30); p.flame += 1.8 * win(t, 2.16, 2.5); p.glow += 1.2 * r; }
}
function titanInspect(t, p) { // 5.8 초: 턱 밑을 긁어 주면 눈을 가늘게 → 돌아보고 갸웃, 콧김 → 날갯짓하며 불을 뿜음 → 토닥이면 고개를 까딱
  const pet = env(t, 0.55, 0.95, 1.85, 2.1), look = env(t, 1.95, 2.3, 2.95, 3.2), fly = env(t, 3.0, 3.16, 3.95, 4.6), roar = env(t, 3.5, 3.64, 4.2, 4.36);
  p.eye *= (1 - 0.72 * pet) * (1 - win(t, 2.32, 2.42)) * (1 - win(t, 2.86, 2.95)) * (1 + 0.8 * roar + 0.35 * look);
  p.nx += (54 + 8 * Math.sin(t * 4.1)) * pet + 112 * look + 30 * fly + 7 * roar * Math.sin(t * 33); p.nz += 14 * pet + 26 * look - 5 * win(t, 2.55, 2.8) + 26 * fly + 12 * roar; p.nb = env(t, 0.5, 0.9, 4.4, 4.8);
  p.hr += 13 * pet * Math.sin(t * 4.1 + 0.6) - 17 * env(t, 2.42, 2.62, 2.8, 3.0); p.hp += 9 * pet + 4 * look + 10 * roar - 7 * win(t, 5.0, 5.2) - 6 * win(t, 5.26, 5.48); p.hy += 30 * look;
  p.jaw += 4 * pet + 9 * win(t, 2.56, 2.78) + 33 * roar + 8 * win(t, 4.5, 4.7);
  p.wo += 4 * pet + 12 * look + 50 * fly; p.wu += 40 * pet + 48 * look + 40 * flap(t, 3.04, 2.4, 0.34) + 24 * env(t, 3.6, 3.8, 4.2, 4.6) + 4 * roar * Math.sin(t * 55);
  p.tx += 22 * pet * Math.sin(t * 6.2) + 10 * look * Math.sin(t * 3) + 24 * fly * Math.sin(t * 9); p.tc += 10 * pet - 14 * fly;
  p.glow *= 1 - 0.25 * pet; p.glow += 0.9 * roar + 0.5 * fly; p.wave = ramp(t, 3.1, 3.6); p.wavek = win(t, 3.05, 3.75) * 1.2; p.flame = 2.2 * env(t, 3.54, 3.62, 4.12, 4.3);
}
function titanIdle(D, p, dt, quiet) { // 가끔 고개를 돌려 둘러보고 콧김
  D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookDir = Math.random() < 0.5 ? -1 : 1; D.lookT = 6 + Math.random() * 5; D.snort = Math.random() < 0.55; }
}
function titanLook(D, p, ev) { const l = D.t - D.lookAt, e = env(l, 0, 0.55, 1.35, 2.1); p.hy += 8 * D.lookDir * e; p.hr += 4 * D.lookDir * e; p.hp += 2.5 * e; if (D.snort && l >= 1.5) { D.snort = false; ev('snort'); } }

// ── 흑룡 스웜: 슬라이드에 매달린 새끼 용 — 빠른 숨, 두리번두리번, 날개 파닥, 쏠 때마다 턱을 딱딱 (발로란트 프렌지의 '호들갑') ──
// 머리·목 좌우(+)는 총 바깥(왼쪽)으로만 (안쪽으로 돌면 총구 덮개에 닿음). 날개 wo = 바깥으로 벌림(세로축) · wu = 위아래로 기울임
function swarmDraw(t, p) { // 화들짝 깨어남: 0.95 초
  p.eye *= t < 0.1 ? 0 : t < 0.24 ? (Math.sin(t * 120) > -0.3 ? 1 : 0.1) : 1;
  p.glow *= 0.2 + 0.8 * ramp(t, 0.1, 0.42); p.glow += 0.9 * win(t, 0.36, 0.72);
  p.hp += -12 * (1 - ramp(t, 0.08, 0.28)) + 14 * env(t, 0.32, 0.42, 0.56, 0.72) - 3 * win(t, 0.7, 0.92);
  p.hy += 10 * win(t, 0.1, 0.34) * (0.5 + 0.5 * Math.sin(t * 46)) + 8 * env(t, 0.3, 0.42, 0.62, 0.85);
  p.ny += 12 * env(t, 0.3, 0.42, 0.6, 0.86);
  p.jaw += 30 * env(t, 0.36, 0.45, 0.57, 0.65);
  p.wo += 70 * env(t, 0.28, 0.44, 0.62, 0.9); p.wu += 24 * env(t, 0.28, 0.44, 0.62, 0.9);
  p.bz += env(t, 0.14, 0.24, 0.68, 0.9);
  p.tl += 16 * win(t, 0.18, 0.52) * Math.sin(t * 34);
  p.wave = ramp(t, 0.14, 0.5); p.wavek = win(t, 0.12, 0.62);   // 꼬리 끝 → 머리로
  p.flame = 0.8 * win(t, 0.42, 0.62);
}
function swarmReload(t, p, empty) { // 장전 1.95 / 빈 탄창 2.45 초: 탄창 빠짐(0.2) → 조바심 → 새 탄창(1.1) 반김 → (빈 탄창) 슬라이드 닫힘(1.47)에 화들짝
  const watch = env(t, 0.12, 0.28, 1.0, 1.2);
  p.hp += -22 * watch + 4 * Math.sin(t * 28) * env(t, 0.35, 0.45, 0.92, 1.02);
  p.hy += 18 * watch; p.ny += 10 * watch; p.hr += -10 * watch;
  p.jaw += 16 * (win(t, 0.4, 0.5) + win(t, 0.55, 0.65) + win(t, 0.7, 0.8) + win(t, 0.85, 0.95));
  p.tl += 12 * Math.sin(t * 24) * env(t, 0.3, 0.4, 1.0, 1.12);
  const yay = env(t, 1.08, 1.18, 1.36, 1.62);
  p.hp += 12 * yay; p.jaw += 22 * win(t, 1.1, 1.22); p.wo += 40 * yay; p.wu += 16 * yay; p.bz += env(t, 1.1, 1.17, 1.44, 1.6);
  p.glow += 0.6 * win(t, 1.1, 1.6);
  p.wave = 1 - ramp(t, 1.15, 1.5); p.wavek = win(t, 1.12, 1.6);   // 먹고 나서 불길이 머리 → 꼬리로
  if (empty) { const r = env(t, 1.48, 1.56, 1.72, 2.05); p.hp += 14 * r; p.jaw += 30 * r; p.wo += 60 * r; p.wu += 22 * r; p.bz += r; p.ny += 12 * r; p.flame = 0.7 * win(t, 1.52, 1.72); p.glow += 0.7 * r; }
}
function swarmInspect(t, p) { // 살펴보기 4.8 초: 뒤돌아 플레이어를 보고 갸웃 → 날개 자랑 → 숨 들이켜 꽥 + 불 → 딱딱 → 도리도리 + 콧김
  const L = env(t, 0.1, 0.5, 1.45, 1.75);
  p.ny += 45 * L; p.hy += 55 * L; p.hp += 10 * L;
  p.hr += 22 * Math.sin((t - 0.6) * Math.PI * 2.2) * env(t, 0.55, 0.7, 1.3, 1.45);
  const W = env(t, 1.55, 1.9, 2.9, 3.3);
  p.wo += 88 * W; p.wu += 26 * W; p.bz += env(t, 1.6, 1.7, 2.0, 2.2) + 0.6 * env(t, 2.7, 2.8, 3.1, 3.3);
  const R = env(t, 2.0, 2.1, 2.45, 2.6);
  p.hp += -6 * env(t, 1.75, 1.9, 1.95, 2.05) + 14 * R; p.jaw += 34 * R; p.ny += 10 * R;
  p.flame = win(t, 2.06, 2.5);
  p.jaw += 20 * win(t, 2.9, 3.02) + 20 * win(t, 3.1, 3.22);
  const sh = env(t, 3.35, 3.45, 3.75, 3.9); p.hy += sh * (12 + 12 * Math.sin((t - 3.4) * 2 * Math.PI * 7));
  p.tl += 20 * Math.sin(t * 18) * env(t, 3.3, 3.4, 3.9, 4.2);
  p.glow += 0.8 * R + 0.3 * W;
  p.wave = ramp(t, 1.7, 2.05); p.wavek = win(t, 1.65, 2.15);
}
function swarmIdle(D, p, dt, ev) { // 두리번거림(0.45~1.6 초마다 새 곳을 휙) · 가끔 날개 파닥 · 꼬리 끝 까딱 · 가끔 찍 (콧김)
  D.sacT -= dt; if (D.sacT <= 0) { D.sacT = 0.45 + Math.random() * 1.15; D.sac = [Math.random() * 16, -6 + Math.random() * 15, -8 + Math.random() * 16, Math.random() * 10]; }
  D.buzzT -= dt; if (D.buzzT <= 0) { D.buzzT = 3.5 + Math.random() * 3.5; D.buzzAt = D.t; }
  D.flickT -= dt; if (D.flickT <= 0) { D.flickT = 1.5 + Math.random() * 2.5; D.flickAt = D.t; }
  D.chirpT -= dt; if (D.chirpT <= 0) { D.chirpT = 7 + Math.random() * 5; ev('snort'); }
  D.glanceT -= dt; if (D.glanceT <= 0) { D.glanceT = 6.5 + Math.random() * 4.5; D.glanceAt = D.t; D.sacT = 1.9; } // 가끔 뒤돌아 플레이어를 빤히 봄 (엘더플레임의 '충성')
}
function swarmLook(D, p) {
  const s = D.sac || [0, 0, 0, 0], w = D.idleW; p.hy += s[0] * w; p.hp += s[1] * w; p.hr += s[2] * w; p.ny += s[3] * w;
  p.bz += env(D.t - D.buzzAt, 0, 0.06, 0.32, 0.42); p.wu += 6 * env(D.t - D.buzzAt, 0, 0.06, 0.32, 0.42);
  p.tl += 14 * win(D.t - D.flickAt, 0, 0.4) * Math.sin((D.t - D.flickAt) * 30);
  const g = env(D.t - D.glanceAt, 0, 0.28, 1.25, 1.6) * w, gt = D.t - D.glanceAt;
  p.ny += 38 * g; p.hy += 58 * g - s[0] * w * g; p.hp += 8 * g; p.hr += 12 * g * Math.sin(gt * 5.5);
}

// ── 흑룡 템페스트: 총열 덮개를 물고 있는 날개 없는 황소 흑룡 — 느리고 무거운 숨, 콧김, 머리 털기, 쏠 때마다 덥석, 장전 때 우적우적 ──
// 머리는 덮개를 물고 있어 거의 안 움직임 (limits) · 큰 아래턱과 귀 지느러미(wing_l·wing_r: wo 벌림 · wu 들기)가 성격을 보여 줌
function tempestDraw(t, p) { // 깨어남 1.05 초: 눈에 불 → 콧김 → 지느러미 펴며 머리 털기 → 포효 + 불 → 턱 쾅
  p.eye *= t < 0.12 ? 0 : t < 0.26 ? (Math.sin(t * 90) > -0.2 ? 1 : 0.2) * ramp(t, 0.12, 0.2) : 1;
  p.glow *= 0.2 + 0.8 * ramp(t, 0.1, 0.45); p.glow += win(t, 0.4, 0.86);
  p.hp += -3 * (1 - ramp(t, 0.05, 0.3)) + 3 * env(t, 0.38, 0.48, 0.62, 0.78);
  p.hr += 2 * win(t, 0.25, 0.45) * Math.sin(t * 30);
  p.jaw += 36 * env(t, 0.4, 0.5, 0.66, 0.78);
  p.wo += 32 * env(t, 0.3, 0.45, 0.7, 0.95); p.wu += 14 * env(t, 0.3, 0.45, 0.7, 0.95);
  p.wave = ramp(t, 0.15, 0.5); p.wavek = win(t, 0.12, 0.65);   // 꼬리 → 몸 → 머리
  p.flame = win(t, 0.46, 0.76);
}
function tempestReload(t, p, empty) { // 장전 2.25 / 2.7 초: 드럼 빠짐(0.22) → 턱이 쩍 → 새 드럼(1.3) 쾅 다물고 → 우적우적 (빈 탄창: 노리쇠(1.62)에 포효)
  const open = env(t, 0.2, 0.32, 1.22, 1.32);
  p.jaw += 26 * open + 3 * Math.sin(t * 9) * open; p.hp += -3 * open; p.wo += 22 * open; p.wu += 8 * open;
  const crunch = empty ? win(t, 1.42, 1.56) + win(t, 2.08, 2.2) + win(t, 2.24, 2.36) : win(t, 1.42, 1.56) + win(t, 1.58, 1.72) + win(t, 1.74, 1.88);
  p.jaw += 18 * crunch; p.wo += 10 * crunch; p.hp += 1.5 * crunch;
  p.glow += 0.5 * open + 0.7 * win(t, 1.4, empty ? 2.4 : 1.95);
  p.wave = 1 - ramp(t, 1.4, 1.9); p.wavek = win(t, 1.35, 1.95);  // 씹고 나면 불길이 머리 → 꼬리로
  if (empty) { const R = env(t, 1.62, 1.72, 1.9, 2.05); p.jaw += 34 * R; p.hp += 3 * R; p.wo += 30 * R; p.wu += 12 * R; p.flame = win(t, 1.68, 1.95); p.glow += 0.8 * R; }
}
function tempestInspect(t, p) { // 살펴보기 4 초: 낮게 으르렁 + 지느러미 활짝 → 턱을 천천히 → 크게 포효하며 불기둥 → 쾅쾅 → 머리 털고 콧김
  const F = env(t, 0.25, 0.6, 3.0, 3.4);
  p.jaw += 6 * env(t, 0.2, 0.4, 0.9, 1.0); p.wo += 30 * F; p.wu += 12 * F;
  const R = env(t, 1.2, 1.45, 2.2, 2.45);
  p.jaw += 38 * R; p.hp += 3 * R; p.flame = 1.3 * win(t, 1.45, 2.3); p.glow += R;
  p.jaw += 24 * win(t, 2.6, 2.72) + 24 * win(t, 2.85, 2.97);
  p.hr += 2 * Math.sin(t * 25) * env(t, 3.0, 3.1, 3.4, 3.5);
  p.wave = ramp(t, 0.6, 1.2); p.wavek = win(t, 0.5, 1.4);
}
function tempestIdle(D, p, dt, ev) { // 가끔 머리를 털며 콧김 · 숨 쉴 때마다 콧구멍에서 연기
  D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookT = 5 + Math.random() * 4; D.snort = true; }
  D.puffT -= dt; if (D.puffT <= 0) { D.puffT = 4.2; ev('puff2'); }
}
function tempestLook(D, p, ev) {
  const l = D.t - D.lookAt, e = env(l, 0, 0.2, 0.5, 0.8);
  p.hp += -3 * win(l, 0, 0.25) + 3 * win(l, 0.2, 0.55); p.hr += 2 * Math.sin(l * 22) * e; p.wo += 20 * e; p.jaw += 8 * win(l, 0.1, 0.5);
  if (D.snort && l >= 0.3) { D.snort = false; ev('snort'); }
}

// ── 흑룡 레일: 총열을 감고 총구 위에 고개를 든 늙은 동양 흑룡 — 위엄 (오퍼레이터처럼 점잖게): 느린 숨, 천천히 둘러봄, 쏴도 꿈쩍 않고 콧김만 ──
function railDraw(t, p) { // 깨어남 1.05 초: 눈을 천천히 뜸 → 고개를 들고 → 낮게 포효 + 불
  p.eye *= ramp(t, 0.1, 0.5);
  p.glow *= 0.25 + 0.75 * ramp(t, 0.1, 0.55); p.glow += 0.7 * win(t, 0.45, 0.95);
  p.hp += -10 * (1 - ramp(t, 0.05, 0.4)) + 12 * env(t, 0.3, 0.5, 0.7, 0.98);
  p.ny += 6 * win(t, 0.2, 0.7); p.hy += -5 * win(t, 0.3, 0.8);
  p.jaw += 30 * env(t, 0.5, 0.6, 0.78, 0.9);
  p.wave = ramp(t, 0.15, 0.55); p.wavek = win(t, 0.12, 0.7);
  p.flame = 0.8 * win(t, 0.58, 0.85);
}
function railFire(t, p) { // 쏘고 나서 노리쇠를 당길 때: 고개를 살짝 들었다가 노리쇠 쪽을 흘끗, 천천히 깜빡
  p.hp += 5 * win(t, 0, 0.5); p.jaw += 8 * win(t, 0.05, 0.45);
  p.hy += 8 * env(t, 0.55, 0.75, 1.15, 1.4); p.ny += 5 * env(t, 0.55, 0.75, 1.15, 1.4);
  p.eye *= 1 - 0.9 * win(t, 0.85, 1.05);
}
function railReload(t, p, empty) { // 장전 2.25 / 3.18 초: 어깨 너머로 탄창을 지켜봄 → 끄덕 (빈 탄창: 노리쇠가 닫히면 포효)
  const L = env(t, 0.15, 0.5, 1.25, 1.6);
  p.ny += 40 * L; p.hy += 50 * L; p.hp += -6 * L;
  p.hp += 5 * win(t, 1.35, 1.7);
  p.glow += 0.4 * win(t, 1.3, 1.8);
  p.wave = 1 - ramp(t, 1.3, 1.8); p.wavek = win(t, 1.25, 1.85);
  if (empty) { const R = env(t, 2.45, 2.55, 2.75, 2.95); p.jaw += 30 * R; p.hp += 10 * R; p.flame = 0.9 * win(t, 2.58, 2.86); p.glow += 0.8 * R; }
}
function railInspect(t, p) { // 살펴보기 4 초: 천천히 고개를 돌려 플레이어를 바라봄 → 돌아서서 길게 불을 뿜음
  const L = env(t, 0.2, 0.9, 2.2, 2.7);
  p.ny += 55 * L; p.hy += 70 * L; p.hp += 6 * L; p.hr += 10 * Math.sin(t * 2.5) * L;
  const R = env(t, 2.85, 3.0, 3.5, 3.7);
  p.jaw += 32 * R; p.hp += 8 * R; p.flame = 1.1 * win(t, 3.0, 3.62); p.glow += 0.9 * R;
  p.wave = ramp(t, 2.3, 2.9); p.wavek = win(t, 2.2, 3.0);
}
function railIdle(D, p, dt, ev) { // 7~12 초마다 천천히 둘러봄 (40% 는 뒤돌아 플레이어를 바라봄), 다 보고 나서 콧김
  D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookT = 7 + Math.random() * 5; D.lookDir = Math.random() < 0.4 ? 2 : Math.random() < 0.5 ? -1 : 1; D.snort = Math.random() < 0.6; }
}
function railLook(D, p, ev) {
  const l = D.t - D.lookAt, e = env(l, 0, 0.9, 2.4, 3.3) * D.idleW;
  if (D.lookDir === 2) { p.ny += 50 * e; p.hy += 70 * e; p.hp += 6 * e; p.hr += 8 * e; } else { p.ny += 14 * D.lookDir * e; p.hy += 18 * D.lookDir * e; p.hr += 4 * D.lookDir * e; }
  if (D.snort && l >= 3.0) { D.snort = false; ev('snort'); }
}

// ── 흑룡 레이저 나이프: 칼날을 문 용 머리 날밑 — 꺼내면 날개 날밑이 펴지며 칼날에 밑동부터 끝까지 불이 붙음 ──
// p.lit: 칼날 불이 어디까지 붙었는지 (0 밑동 → 1 끝, 2 = 다 붙음) · 날개 wo = 옆으로 눕혀 펼침 · wu = 앞뒤로 젖힘
function razorDraw(t, p) { // 0.75 초: 눈 → 날개 펼침 + 으르렁 → 밑동부터 불 → 날개 접음
  p.eye *= t < 0.08 ? 0 : ramp(t, 0.08, 0.16);
  p.wo += 80 * env(t, 0.1, 0.22, 0.45, 0.7); p.wu += 8 * env(t, 0.1, 0.22, 0.45, 0.7);
  p.jaw += 22 * env(t, 0.15, 0.25, 0.4, 0.5);
  p.lit = 1.15 * ramp(t, 0.18, 0.5) + (t > 0.5 ? 1 : 0);
  p.wave = ramp(t, 0.18, 0.5); p.wavek = win(t, 0.15, 0.6); p.glow += 0.8 * win(t, 0.2, 0.7);
}
function razorSlash(t, p) { // 휘두를 때 0.52 초: 날이 확 타오르며 불길이 끝으로 · 턱 딱 · 날개 툭
  p.glow += 1.2 * win(t, 0.02, 0.35); p.wave = ramp(t, 0, 0.25); p.wavek = win(t, 0, 0.35);
  p.jaw += 18 * win(t, 0.02, 0.2); p.wo += 25 * win(t, 0.02, 0.3);
}
function razorInspect(t, p) { // 3.6 초: 날개를 활짝 → 포효 + 작은 불 → 칼날 불길 → 딱딱 → 콧김
  const Wg = env(t, 0.2, 0.45, 2.6, 3.0);
  p.wo += 85 * Wg; p.wu += 10 * Wg * Math.sin(t * 9);
  const R = env(t, 0.95, 1.05, 1.5, 1.7); p.jaw += 26 * R; p.hp += 3 * R; p.flame = 0.5 * win(t, 1.05, 1.5); p.glow += 0.8 * R;
  p.wave = ramp(t, 1.6, 2.1); p.wavek = win(t, 1.55, 2.2);
  p.jaw += 16 * win(t, 2.35, 2.47) + 16 * win(t, 2.55, 2.67);
}
function razorIdle(D, p, dt, ev) { D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookT = 4 + Math.random() * 3; D.lookDir = Math.random() < 0.5 ? -1 : 1; } }
function razorLook(D, p) { const l = D.t - D.lookAt, e = env(l, 0, 0.15, 0.5, 0.8) * D.idleW; p.hr += 3 * D.lookDir * e; p.wo += 14 * e; p.jaw += 6 * win(l, 0.05, 0.35); }

// ── 불사조 센티넬: 총이 된 황금 불사조 — 가볍고 빠른 숨, 새처럼 톡톡 끊어 보는 고개, 큰 날갯짓, 외침 ──
// (fan 꽁지깃 대신 tx·tc 로 꽁지를 흔들고 말아 올림) 꺼내기·살펴보기 시간은 tools/anim/sets.mjs 의 phoenix 와 같음
function phoenixDraw(t, p) { // 1.5 초: 재 속에서 불씨로 깨어나 → 날개를 펼치며 솟구침 → 고개 들고 외침 → 날개를 접으며 부리를 딱
  const up = env(t, 0.2, 0.42, 0.9, 1.3), cry = env(t, 0.52, 0.62, 0.94, 1.08), ash = 1 - ramp(t, 0.1, 0.4);
  p.eye *= t < 0.16 ? 0 : ramp(t, 0.16, 0.3) * (1 + 0.5 * cry); p.glow *= 1 - 0.85 * ash; p.glow += 1.5 * win(t, 0.28, 1.0);
  p.nz += -30 * ash + 26 * cry + 8 * win(t, 0.24, 0.5); p.nx += 16 * win(t, 0.18, 0.5) + 4 * cry * Math.sin(t * 30); p.hp += -8 * ash + 10 * cry; p.hr += 10 * win(t, 1.04, 1.34);
  p.jaw += 27 * cry + 9 * win(t, 1.14, 1.24); p.wo += 62 * up; p.wu += 30 * up + 34 * flap(t, 0.3, 2, 0.3); p.tc += -16 * up; p.tx += 14 * up * Math.sin(t * 11);
  p.wave = ramp(t, 0.16, 0.62); p.wavek = win(t, 0.12, 0.8) * 1.3; p.flame = 1.5 * env(t, 0.56, 0.62, 0.84, 0.96);
}
function phoenixReload(t, p, empty) { // 2.25 / 2.7 초: 불씨가 빠지면 깃이 식음 → 손을 내려다보며 지저귐 → 새 불씨에 확 타오르며 날개를 폄 (빈 탄창: 노리쇠에 외침)
  const k = empty ? 1.02 : 1, u = t / k, S = 1.24, see = env(u, 0.3, 0.55, 1.0, 1.22), g = u - S;
  p.glow *= 1 - 0.78 * env(u, 0.2, 0.42, 1.08, S); p.glow += 1.7 * win(g, -0.02, 0.6); p.egg = u < 0.24 ? 1 : u < 0.5 ? 0.2 : 0.35 + 1.5 * ramp(u, 0.6, S) * (1 - 0.6 * ramp(g, 0, 0.5));
  p.nx += 24 * see; p.nz += -46 * see + 20 * win(g, 0, 0.4); p.nb = 0.5 * env(u, 0.3, 0.55, 1.05, 1.3); p.hy += 12 * see; p.hr += 15 * (env(u, 0.52, 0.58, 0.74, 0.8) - env(u, 0.8, 0.86, 1.0, 1.06)); p.hp += -10 * see + 8 * win(g, 0, 0.3);
  p.jaw += 8 * (win(u, 0.56, 0.66) + win(u, 0.7, 0.8) + win(u, 0.84, 0.94)) + 15 * win(g, 0.02, 0.26);
  p.wo += 14 * win(u, 0.14, 0.42) + 9 * see + 44 * env(g, 0, 0.1, 0.34, 0.74); p.wu += 20 * flap(u, 0.16, 1, 0.24) + 32 * flap(g, 0.02, 1.5, 0.28); p.tx += 12 * see * Math.sin(u * 9); p.tc += -12 * win(g, 0, 0.6);
  p.wave = ramp(g, 0, 0.42); p.wavek = win(g, -0.02, 0.52) * 1.5;
  if (empty) { const r = env(t, 1.92, 2.02, 2.26, 2.42); p.nz += 26 * r; p.hp += 9 * r; p.nx += 4 * r * Math.sin(t * 32); p.jaw += 26 * r; p.wo += 48 * env(t, 1.88, 2.0, 2.3, 2.64); p.wu += 24 * r; p.glow += 1.1 * r; p.flame = 1.4 * win(t, 1.96, 2.24); }
}
function phoenixInspect(t, p) { // 5.2 초: 몸을 낮췄다 → 날아올라 크게 날갯짓하며 한 바퀴 → 내려앉아 날개를 접음 → 깃을 쓸어 주면 눈을 가늘게 뜨고 지저귐 → 부르르 깃을 턺
  const crouch = win(t, 0.5, 0.84), fly = env(t, 0.78, 1.0, 2.6, 2.95), cry = env(t, 1.5, 1.62, 2.06, 2.2), pet = env(t, 3.15, 3.4, 4.05, 4.3), sh = env(t, 4.32, 4.4, 4.72, 4.86);
  p.eye *= (1 - 0.68 * pet) * (1 + 0.5 * cry); p.glow += 0.8 * fly + 1.0 * cry;
  p.wo += -4 * crouch + 74 * fly + 5 * pet + 16 * sh; p.wu += -10 * crouch + 18 * fly + 46 * flap(t, 0.8, 4.6, 0.46) + 7 * sh * Math.sin(t * 62);
  p.nz += -16 * crouch + 10 * fly + 20 * cry - 9 * win(t, 2.86, 3.14) + 7 * pet; p.nx += 20 * env(t, 1.0, 1.4, 2.3, 2.7) + (26 + 7 * Math.sin(t * 5.2)) * pet + 9 * sh * Math.sin(t * 44); p.nb = 0.4 * env(t, 0.9, 1.2, 2.5, 2.9) + 0.4 * pet;
  p.hr += 14 * pet * Math.sin(t * 2.7) + 16 * sh * Math.sin(t * 44 + 1); p.hp += 8 * cry + 6 * pet; p.hy += 9 * pet; p.jaw += 27 * cry + 6 * win(t, 3.5, 3.66) + 6 * win(t, 3.8, 3.96) + 10 * win(t, 4.9, 5.02);
  p.tx += 22 * fly * Math.sin(t * 6.4) + 12 * sh * Math.sin(t * 40); p.tc += -18 * fly + 5 * pet; p.wave = ramp(t, 0.8, 1.5); p.wavek = win(t, 0.75, 1.7) * 1.3; p.flame = 1.6 * env(t, 1.54, 1.62, 1.98, 2.1);
}
function phoenixIdle(D, p, dt, ev) { // 새처럼 고개를 톡톡 끊어 돌림(0.7~2.2 초마다) · 가끔 깃을 부르르 털고 지저귐
  D.sacT -= dt; if (D.sacT <= 0) { D.sacT = 0.7 + Math.random() * 1.5; D.sac = [-9 + Math.random() * 20, -5 + Math.random() * 11, -12 + Math.random() * 24, -5 + Math.random() * 12]; }
  D.buzzT -= dt; if (D.buzzT <= 0) { D.buzzT = 7 + Math.random() * 6; D.buzzAt = D.t; if (Math.random() < 0.6) ev('trill', 0.5); }
}
function phoenixLook(D, p) {
  const s = D.sac || [0, 0, 0, 0], w = D.idleW, l = D.t - D.buzzAt, b = env(l, 0, 0.08, 0.4, 0.55) * w; p.hy += s[0] * w; p.hp += s[1] * w; p.hr += s[2] * w; p.nx += s[3] * w; p.nz += s[1] * 0.5 * w;
  p.wo += 12 * b; p.wu += 5 * b * Math.sin(l * 58); p.hr += 9 * b * Math.sin(l * 42); p.tx += 10 * b * Math.sin(l * 36); p.jaw += 6 * win(l, 0.06, 0.2) * w + 6 * win(l, 0.24, 0.38) * w;
}

// ── 메갈로돈 스톰: 총이 된 기계 상어 — 느리게 헤엄치는 몸, 접혀 들어가는 등지느러미, 강철 턱 ──
// (wu 가슴지느러미를 들어 올림 · wo 비틂 · tl 좌우 엇갈려 기울임 · bz 등지느러미가 접힌 정도 0~100) 꺼내기·살펴보기 시간은 tools/anim/sets.mjs 의 aqua 와 같음
function sharkDraw(t, p) { // 1.75 초: 어두운 물속에서 눈을 켜고 → 꼬리를 크게 치며 솟구쳐 → 입을 쩍 벌렸다가 내려앉으며 콱 → 등지느러미가 착착 펴짐
  const dark = 1 - ramp(t, 0.16, 0.44), leap = env(t, 0.1, 0.4, 0.78, 1.0), bite = env(t, 0.42, 0.72, 0.9, 0.97);
  p.eye *= t < 0.12 ? 0 : ramp(t, 0.12, 0.24) * (1 + 0.8 * win(t, 0.5, 1.0)); p.glow *= 1 - 0.85 * dark; p.glow += 1.3 * win(t, 0.8, 1.5);
  p.tx += 34 * leap * Math.sin(t * 13.5); p.nx += -9 * leap * Math.sin(t * 13.5 - 0.9) + 5 * env(t, 0.97, 1.0, 1.04, 1.3) * Math.sin(t * 36); p.nz += 12 * win(t, 0.1, 0.6) - 13 * win(t, 0.6, 0.98) + 6 * win(t, 0.98, 1.3); p.hp += 11 * bite - 5 * win(t, 0.94, 1.12);
  p.jaw += 21 * bite - 15 * env(t, 0.96, 0.99, 1.2, 1.5); p.wu += 20 * leap - 16 * win(t, 0.86, 1.2); p.tl += 10 * leap * Math.sin(t * 9); p.bz += 100 * (1 - ramp(t, 1.0, 1.26));
  p.wave = ramp(t, 0.9, 1.35); p.wavek = 1.5 * win(t, 0.86, 1.45); p.flame = 1.2 * win(t, 0.5, 0.92);
}
function sharkReload(t, p, empty) { // 2.25 / 2.7 초: 기뢰를 떨구면 빛이 꺼지고 음파를 쏘며 내려다봄 → 새 기뢰를 배에 물리면 이를 맞부딪치고 빛이 머리까지 차오름 (빈 탄창: 등지느러미를 접었다 펴며 으르렁)
  const S = 1.34, see = env(t, 0.3, 0.55, 1.05, 1.28), g = t - S;
  p.glow *= 1 - 0.7 * env(t, 0.2, 0.4, 1.1, S); p.egg = t < 0.24 ? 1 : t < 0.55 ? 0.15 : 0.5 + 1.3 * ramp(t, 0.7, S) * (1 - 0.6 * ramp(g, 0, 0.5)); p.glow += 1.4 * win(g, -0.02, 0.62);
  p.nx += 15 * see + 5 * see * Math.sin(t * 6.2); p.nz += -17 * see + 9 * win(g, 0.02, 0.36); p.nb = 0.45 * see; p.hy += 10 * see; p.hr += 9 * see; p.hp += -7 * see + 6 * win(g, 0, 0.26);
  p.jaw += -11 * env(t, 0.26, 0.34, 0.44, 0.6) + 6 * see + 20 * win(g, -0.24, 0.05) - 15 * env(g, 0.02, 0.05, 0.2, 0.42); p.tx += 15 * see * Math.sin(t * 7.5) + 24 * env(g, 0, 0.08, 0.3, 0.7) * Math.sin(t * 19);
  p.wu += 12 * win(t, 0.18, 0.5) - 8 * see + 20 * win(g, 0, 0.44); p.tl += 14 * see; p.bz += 42 * see; p.wave = ramp(g, 0, 0.45); p.wavek = 1.6 * win(g, -0.02, 0.56);
  if (empty) { const r = env(t, 1.94, 2.06, 2.34, 2.5); p.bz += 100 * env(t, 1.62, 1.74, 1.98, 2.1); p.nz += 11 * r; p.hp += 7 * r; p.nx += 3 * r * Math.sin(t * 34); p.jaw += 19 * r - 15 * win(t, 2.44, 2.62); p.wu += 20 * r; p.glow += 0.9 * r; p.tx += 16 * r * Math.sin(t * 21); p.flame = 1.1 * win(t, 2.0, 2.36); }
}
function sharkInspect(t, p) { // 4.8 초: 손을 떠나 몸을 굴리며 헤엄침 → 돌아와 이빨을 드러내고 이쪽을 노려봄 → 딱, 딱 → 몸을 부르르 털며 물을 튀김
  const swim = env(t, 0.5, 0.9, 2.7, 3.05), eyeing = env(t, 3.05, 3.3, 3.95, 4.2), sh = env(t, 4.18, 4.26, 4.52, 4.66);
  p.tx += 36 * swim * Math.sin(t * 8.4) + 20 * sh * Math.sin(t * 46); p.nx += -14 * swim * Math.sin(t * 8.4 - 1.1) + 21 * eyeing + 7 * sh * Math.sin(t * 46); p.nb = 0.9 * swim + 0.3 * eyeing; p.nz += 7 * swim * Math.sin(t * 2.6) + 4 * eyeing;
  p.wu += 13 * swim * Math.sin(t * 4.2 + 0.5) + 16 * win(t, 2.7, 3.2) + 9 * sh * Math.sin(t * 50); p.tl += 24 * swim * Math.cos(t * 2.1); p.wo += 9 * swim * Math.sin(t * 4.2);
  p.hy += 17 * eyeing; p.hr += -8 * eyeing + 12 * sh * Math.sin(t * 46 + 1); p.hp += 5 * eyeing; p.eye *= 1 + 0.9 * eyeing; p.glow += 0.7 * swim + 0.8 * eyeing;
  p.jaw += 8 * swim * (0.5 + 0.5 * Math.sin(t * 4.2)) + 15 * eyeing - 30 * (env(t, 3.44, 3.5, 3.52, 3.6) + env(t, 3.7, 3.76, 3.78, 3.88)) - 14 * env(t, 2.96, 3.0, 3.03, 3.12); p.bz += 100 * win(t, 0.3, 0.86);
  p.wave = (t * 0.9) % 1; p.wavek = 0.9 * swim; p.flame = 0.7 * win(t, 1.3, 2.1);
}
function sharkIdle(D, p, dt, ev) { // 천천히 헤엄치듯 좌우로 · 가끔 음파를 쏘거나 이를 딱 · 아가미에서 거품
  D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookT = 6 + Math.random() * 5; D.lookDir = Math.random() < 0.55 ? 1 : -1; D.snort = true; ev('sonar', 0.5); }
  D.puffT -= dt; if (D.puffT <= 0) { D.puffT = 2.4 + Math.random() * 2.6; ev('puff2'); }
}
function sharkLook(D, p, ev) {
  const w = D.idleW, s = D.t * 1.25, l = D.t - D.lookAt, e = env(l, 0.05, 0.7, 1.5, 2.3) * w; p.tx += 7 * w * Math.sin(s); p.nx += -3.4 * w * Math.sin(s - 0.9); p.tl += 6 * w * Math.sin(s - 0.5); p.wu += 3 * w * Math.sin(s * 0.7);
  p.nx += 9 * D.lookDir * e; p.hy += 7 * D.lookDir * e; p.hr += -4 * D.lookDir * e; p.jaw += 5 * e - 15 * env(l, 1.52, 1.57, 1.6, 1.72) * w; p.wave = Math.max(p.wave, 1 - ramp(l, 0, 0.7)); p.wavek += 1.1 * win(l, 0, 0.75) * w; if (D.snort && l >= 1.57) { D.snort = false; if (w > 0.6) ev('clamp', 0.35); }
}
// ── 맹호 타이탄: 덮치는 기계 호랑이 — 귀가 먼저 움직이고, 몸을 낮춰 재다가 한 번에 터짐 ──
// 더 쓰는 값: ea 두 귀를 뒤로 눕힘(+)·앞으로 세움(-) · el·er 왼·오른 귀 까딱 · rf 볼 갈기를 펼침 · al·ar 앞다리를 들어 올림 · as 앞다리를 벌림 · pl·pr 발목 · hk 뒷다리 · hw 엉덩이 씰룩
// 꺼내기·살펴보기 시간은 tools/anim/tiger_titan.mjs 와 같고, 장전 시간은 옛 시간표(0.2 탄창 빠짐 · 1.33 끼움 · 1.66 노리쇠)로 적음 (fpv.js 의 oldT 가 새 박자에 맞춤)
function tigerRoar(p, t, k, sh = 33) { p.jaw += 27 * k; p.ea += 46 * k; p.rf += 27 * k; p.hp += 12 * k; p.nz += 11 * k; p.nx += 4 * k * Math.sin(t * sh); p.hr += 3.5 * k * Math.sin(t * sh * 0.7 + 1); p.eye *= 1 + 0.9 * k; p.glow += 1.3 * k; }
function tigerShake(p, t, k) { p.hr += 15 * k * Math.sin(t * 41); p.hy += 5 * k * Math.sin(t * 41 + 0.7); p.el += 20 * k * Math.sin(t * 41 - 0.9); p.er -= 20 * k * Math.sin(t * 41 - 0.9); p.rf += 12 * k + 8 * k * Math.sin(t * 41 - 0.5); }
function tigerDraw(t, p) { // 1.5 초: 웅크려 자다가 귀부터 쫑긋 → 고개를 돌려 낮게 으르렁, 어깨를 번갈아 내밀며 어슬렁 → 움츠렸다가 앞발을 뻗어 덮치며 포효 → 머리를 부르르
  const nap = 1 - ramp(t, 0.1, 0.27), prowl = env(t, 0.2, 0.32, 0.46, 0.58), coil = win(t, 0.46, 0.66), roar = env(t, 0.58, 0.68, 0.98, 1.16), leap = env(t, 0.59, 0.67, 0.84, 1.1);
  p.eye *= t < 0.1 ? 0 : ramp(t, 0.1, 0.19); p.glow *= 1 - 0.85 * nap; p.nz += -14 * nap - 6 * prowl - 8 * coil; p.hp += -13 * nap - 4 * prowl + 4 * coil; p.ea += 42 * nap - 13 * prowl; p.er -= 16 * win(t, 0.08, 0.2); p.jaw += -9 * nap + 9 * win(t, 0.3, 0.5);
  const w = Math.sin(t * 16); p.al += -24 * nap + 17 * prowl * w - 20 * coil + 36 * leap; p.ar += -24 * nap - 17 * prowl * w - 20 * coil + 36 * leap; p.as += 15 * leap; p.pl += 22 * coil - 26 * leap; p.pr += 22 * coil - 26 * leap; p.hk += 10 * coil - 9 * leap;
  p.nb = 0.7 * (1 - ramp(t, 0.5, 0.62)); p.nx += 26 * (1 - ramp(t, 0.46, 0.62)) + 6 * prowl * Math.sin(t * 10.5) + 15 * roar; p.hy += 16 * (1 - ramp(t, 0.46, 0.6)) + 12 * roar; p.tx += 24 * prowl * Math.sin(t * 13) + 20 * leap * Math.sin(t * 20); p.tc += 8 * nap - 9 * leap;
  tigerRoar(p, t, roar); tigerShake(p, t, env(t, 1.14, 1.2, 1.34, 1.48)); p.wave = ramp(t, 0.58, 0.92); p.wavek = win(t, 0.54, 1.0);
}
function tigerReload(t, p, empty) { // 탄창이 빠지면 이를 드러내고 귀를 젖힘 → 새 탄창을 눈으로 좇으며 앞발로 톡톡 → 물리면 콱 다물고 갈기를 세우며 줄무늬에 빛이 흐름 (빈 탄창: 노리쇠를 당길 때 크게 포효)
  const S = 1.33, g = t - S, see = env(t, 0.05, 0.16, 1.08, 1.28), snarl = win(t, 0.15, 0.5), pat = env(t, 0.45, 0.66, 0.98, 1.2), face = empty ? env(t, 0.1, 0.2, 1.9, 2.06) : env(t, 0.05, 0.16, 1.42, 1.8); // face: 왼손이 목에서 떨어져 있는 동안 얼굴을 돌려 보임
  p.nb = 0.9 * face; p.nx += 34 * face; p.hy += 13 * face;
  p.hy += 15 * see; p.hr += 8 * see + 4 * see * Math.sin(t * 5); p.hp -= 9 * see; p.nx += 12 * see; p.nz -= 5 * see; p.ea += -12 * see + 42 * snarl; p.el += 16 * see * Math.max(0, Math.sin(t * 7)); p.jaw += -7 * see + 17 * snarl; p.rf += 12 * snarl;
  p.al += 24 * pat + 9 * pat * Math.sin(t * 17); p.as += 7 * pat; p.pl += -22 * pat * Math.sin(t * 17 - 0.7); p.tx += 17 * see * Math.sin(t * 6.5) + 25 * env(g, 0, 0.08, 0.3, 0.62) * Math.sin(t * 19);
  const bite = win(g, -0.02, 0.42); p.jaw += 21 * win(g, -0.3, 0.03) - 11 * env(g, 0.01, 0.04, 0.16, 0.36); p.rf += 20 * bite; p.ea += 30 * win(g, -0.1, 0.34); p.hp += 7 * bite; p.nz += 8 * win(g, 0, 0.34); p.al += -13 * win(g, -0.24, 0.04) + 15 * bite; p.ar += -13 * win(g, -0.24, 0.04) + 15 * bite; p.hk += 8 * win(g, -0.1, 0.14);
  p.glow *= 1 - 0.6 * env(t, 0.18, 0.35, 1.1, S); p.eye *= 1 + 0.35 * see; p.glow += 1.1 * bite; p.wave = ramp(g, 0, 0.44); p.wavek = win(g, -0.02, 0.5);
  if (empty) { const r = env(t, 1.6, 1.7, 2.0, 2.3); tigerRoar(p, t, r, 36); p.al += 30 * r; p.ar += 30 * r; p.as += 14 * r; p.pl -= 20 * r; p.pr -= 20 * r; p.tx += 18 * r * Math.sin(t * 22); p.wave = t > 1.6 ? ramp(t, 1.64, 2.1) : p.wave; p.wavek += win(t, 1.6, 2.2); }
}
function tigerInspect(t, p) { // 5.2 초: 돌아보며 턱 밑을 내밀고 눈을 가늘게, 그르렁거리며 꾹꾹이 → 나를 빤히 보다 갸웃, 눈을 깜빡 → 먹이를 본 듯 귀를 세우고 웅크려 엉덩이를 씰룩 → 덮치며 포효 → 머리를 털고 콧김
  const pet = env(t, 0.55, 0.9, 1.95, 2.2), gaze = env(t, 2.0, 2.3, 2.64, 2.82), hunt = env(t, 2.7, 2.86, 3.06, 3.18), roar = env(t, 3.16, 3.28, 3.84, 4.1), leap = env(t, 3.14, 3.24, 3.5, 3.84), turn = env(t, 0.42, 0.88, 2.56, 2.88), kn = Math.sin(t * 6.4);
  p.nb = env(t, 0.3, 0.6, 3.9, 4.25); p.nx += 76 * turn + 7 * pet * Math.sin(t * 4.1) + 22 * hunt + 30 * roar; p.hy += 24 * turn + 10 * gaze + 6 * hunt + 14 * roar; p.nz += 9 * turn + 6 * pet - 12 * hunt + 2 * roar; p.hp += 13 * pet - 4 * gaze - 6 * hunt - 2 * roar;
  p.hr += 9 * pet * Math.sin(t * 4.1 + 0.6) - 19 * env(t, 2.28, 2.44, 2.58, 2.74); p.eye *= (1 - 0.76 * pet) * (1 - win(t, 2.2, 2.31)) * (1 + 0.5 * gaze + 0.7 * hunt); p.ea += 6 * pet - 11 * gaze - 15 * hunt; p.el += 20 * win(t, 2.44, 2.58); p.jaw += -9 * pet - 9 * gaze - 7 * hunt; p.rf += 7 * pet;
  p.al += -26 * pet + 6 * pet * kn - 15 * hunt + 36 * leap; p.ar += 17 * pet * Math.max(0, -kn) - 15 * hunt + 36 * leap; p.pl += pet * (14 - 9 * kn) + 16 * hunt - 26 * leap; p.pr += -24 * pet * Math.max(0, -kn) + 16 * hunt - 26 * leap; p.as += 15 * leap + 3 * pet;
  p.hw += 8 * hunt * Math.sin(t * 36); p.hk += 7 * hunt - 9 * leap; p.tc -= 15 * pet; p.tx += 15 * pet * Math.sin(t * 2.7) + 26 * hunt * Math.sin(t * 27) + 22 * leap * Math.sin(t * 18);
  tigerRoar(p, t, roar); tigerShake(p, t, env(t, 4.5, 4.58, 4.76, 4.92)); p.wave = ramp(t, 3.14, 3.5); p.wavek = win(t, 3.1, 3.6);
}
function tigerIdle(D, p, dt, ev) { // 가끔 둘러보거나 하품 · 귀 한쪽만 까딱
  D.lookT -= dt; if (D.lookT <= 0) { D.lookAt = D.t; D.lookT = 6 + Math.random() * 5; D.lookDir = Math.random() < 0.55 ? 1 : -1; D.yawn = Math.random() < 0.24; D.snort = true; }
  D.flickT -= dt; if (D.flickT <= 0) { D.flickAt = D.t; D.flickT = 1.6 + Math.random() * 3.4; D.flickE = Math.random() < 0.5 ? 'el' : 'er'; }
}
function tigerLook(D, p, ev) {
  const w = D.idleW, s = D.t * 1.15, f = D.t - D.flickAt; p.tx += 9 * w * Math.sin(s) + 4 * w * Math.sin(s * 2.3 + 1); p.tc += 3 * w * Math.sin(s * 0.7); p.nx -= 2 * w * Math.sin(s * 0.5); p[D.flickE || 'el'] += 25 * w * (win(f, 0, 0.15) + 0.6 * win(f, 0.19, 0.32));
  const l = D.t - D.lookAt; if (l > 2.6) return;
  if (D.yawn) { const e = env(l, 0, 0.55, 1.15, 1.7) * w; p.jaw += 25 * e; p.eye *= 1 - 0.96 * e; p.ea += 36 * e; p.hp += 9 * e; p.hr += 5 * e * Math.sin(l * 2); p.nz += 5 * e; p.rf += 8 * e; if (D.snort && l > 1.5) { D.snort = false; if (w > 0.6) ev('puff2'); } return; }
  const q = D.lookDir, e = env(l, 0.12, 0.6, 1.5, 2.2) * w, a = env(l, 0, 0.25, 1.4, 2.0) * w; p.hy += 11 * q * e; p.nx += 5 * q * e; p.hr -= 4 * q * e; p.hp += 2 * e; p.ea -= 11 * a; p[q > 0 ? 'el' : 'er'] -= 8 * a;
}
const DFIN = [0.0245, 0.051, 0.094], VF = new THREE.Vector3(); // 등지느러미 세 토막이 접힐 때 내려가는 길이

const QF = new THREE.Quaternion();
const SPEC = {
  aqua_storm: {
    breath: 4.2, pitch: 1, vol: 1, fxk: 1.7, burst: 6, showDraw: 1.75, showLen: 10, blast: true, rib: 0, smk: 0.28, halo: 0x40d8ff, kinds: { get flame() { return Math.random() < 0.5 ? 'spray' : 'jet'; }, halo: 'jet', ember: 'bubble', smoke: 'bubble' },
    rates: { hp: 15, hy: 12, hr: 12, np: 12, ny: 12, jaw: 42, wo: 12, wu: 14, bz: 19, tl: 9, nx: 12, nz: 12, nb: 8, tx: 15, tc: 9 },
    breathe(p, br) { p.jaw += 1.6 * br; p.wu += 1.5 * br; p.glow *= 0.78 + 0.45 * br; },
    idle: sharkIdle, look: sharkLook,
    fire(D, p, f) { const s = D.t - D.shotAt; p.jaw += 9 * win(s, 0, 0.09) + 7 * f; p.hp += 1.6 * win(s, 0, 0.09); p.wu -= 9 * f; p.tx += 5 * f * Math.sin(D.t * 26); },
    bend: { y0: 0.386, y1: 0.438, y2: 0.3, cz: 0.066 },
    fold: 52,
    wings(N, D, C, ads) { // 가슴지느러미: 들어 올림 · 비틂 · 엇갈림 (정조준하면 몸 옆으로 접음) + 등지느러미 세 토막이 등판 속으로 접혀 들어감
      const f = this.fold * ads; for (const [o, k] of [[N.wing_l, 1], [N.wing_r, -1]]) { D.qa.setFromAxisAngle(AY, k * (C.wu - f) * D2R); D.qb.setFromAxisAngle(AX, (-C.wo + k * C.tl) * D2R); setQ(o, D.q0, D.qa, D.qb); }
      const F = D.fins || (D.fins = ['fin1', 'fin2', 'fin3'].map((n, i) => (N[n] || []).map((o) => ({ o, p: o.position.clone(), d: VF.set(0, 0, -DFIN[i]).clone().applyQuaternion(o.quaternion) })))), u = Math.min(1, Math.max(0, C.bz / 100, ads * 1.15));
      for (let i = 0; i < 3; i++) { const e = sm(Math.min(1, Math.max(0, u * 1.5 - (2 - i) * 0.25))); for (const q of F[i]) q.o.position.copy(q.p).addScaledVector(q.d, e); }
    },
    mouth: [0, 0.199, -0.003], nose: [[0.039, -0.075, 0.004], [-0.039, -0.075, 0.004]], fwd: [0, 0.05, 0],
    seams: ['seam0', 'seam1', 'seam2', 'seam3', 'seam4', 'seam5', 'seam6', 'seam7', 'seam8'], seamS: [0.72, 0.79, 0.86, 0.93, 0.6, 0.4, 0.24, 0.12, 0], emberDir: [0, 0, 1],
    ev: {
      Draw: [[0.06, 'splash'], [0.5, 'rumble', 0.8], [0.93, 'clamp'], [1.02, 'servo'], [1.0, 'puff']],
      Reload: [[0.26, 'puff'], [0.58, 'sonar'], [1.38, 'clamp'], [1.44, 'puff']],
      ReloadEmpty: [[0.26, 'puff'], [0.58, 'sonar'], [1.38, 'clamp'], [1.64, 'servo', 0.7], [1.98, 'rumble'], [2.02, 'servo', 0.9], [2.5, 'clamp', 0.8]],
      Inspect: [[0.5, 'splash', 0.9], [1.35, 'rumble', 0.6], [2.98, 'clamp', 0.7], [3.48, 'clamp'], [3.74, 'clamp', 0.9], [4.2, 'splash', 0.6], [4.26, 'puff']],
    },
    poses: { Draw: sharkDraw, Reload: (t, p) => sharkReload(t, p, false), ReloadEmpty: (t, p) => sharkReload(t, p, true), Inspect: sharkInspect },
  },
  tiger_titan: {
    breath: 3.1, pitch: 1, vol: 1, fxk: 1.15, burst: 4, showDraw: 1.5, showLen: 10, blast: true, rib: 0.035, smk: 0.34, halo: 0xffa53a,
    rates: { hp: 16, hy: 13, hr: 17, np: 12, ny: 12, jaw: 34, nx: 13, nz: 13, nb: 9, tx: 11, tc: 7, ea: 22, el: 32, er: 32, rf: 18, al: 17, ar: 17, as: 15, pl: 20, pr: 20, hk: 13, hw: 30 },
    on: { ear_l: 'head', ear_r: 'head', ruff_l: 'head', ruff_r: 'head', paw_l: 'arm_l', paw_r: 'arm_r' }, ride: ['arm_l', 'arm_r'], rigid: ['hind_l', 'hind_r'], fur: [1, 0.44, 0.04], jawMin: -11, // 머리·앞다리에 딸린 부품 · 휘는 몸에 얹힌 다리 · 줄무늬를 타고 흐르는 빛의 색
    breathe(p, br) { p.hp += 0.8 * br; p.jaw += 1.8 * br; p.rf += 2.4 * br; p.al += 0.8 * br; p.ar += 0.8 * br; p.glow *= 0.78 + 0.45 * br; },
    idle: tigerIdle, look: tigerLook,
    fire(D, p, f) { const s = D.t - D.shotAt; p.jaw += 9 * f + 6 * win(s, 0, 0.1); p.ea += 30 * f; p.rf += 15 * f; p.hp += 2 * win(s, 0, 0.1); p.al += 5 * win(s, 0, 0.12); p.ar += 5 * win(s, 0, 0.12); p.tx += 4 * f * Math.sin(D.t * 24); },
    aim(p, a) { const q = 1 - 0.8 * a; p.al *= q; p.ar *= q; p.as *= q; p.ea = p.ea * (1 - a) + 74 * a; p.el *= 1 - a; p.er *= 1 - a; p.rf = p.rf * q - 5 * a; p.hp -= 7 * a; p.nz -= 11 * a; }, // 정조준: 귀를 눕히고 고개를 낮춰 시야를 비움
    bend: { y0: 0.322, y1: 0.43, y2: 0.24, cz: 0.063 },
    wings(N, D, C) {
      for (const [k, nm, e] of [[1, 'ear_r', C.er], [-1, 'ear_l', C.el]]) { D.qa.setFromAxisAngle(AZ, -k * (C.ea + e) * 0.55 * D2R); D.qb.setFromAxisAngle(AX, (C.ea + e) * D2R); setQ(N[nm], D.q0, D.qa, D.qb); }
      for (const [k, nm] of [[1, 'ruff_r'], [-1, 'ruff_l']]) { D.qa.setFromAxisAngle(AZ, k * C.rf * D2R); setQ(N[nm], D.q0, D.qa); }
      for (const [k, nm, a, h] of [[1, 'arm_r', C.ar, D.ride[1]], [-1, 'arm_l', C.al, D.ride[0]]]) { D.qa.setFromAxisAngle(AZ, -k * C.as * D2R).multiply(QF.setFromAxisAngle(AX, a * D2R)); setQ(N[nm], D.q0, h ? h.q : null, D.qa); }
      D.qa.setFromAxisAngle(AX, C.pr * D2R); setQ(N.paw_r, D.q0, D.qa); D.qa.setFromAxisAngle(AX, C.pl * D2R); setQ(N.paw_l, D.q0, D.qa);
      D.qa.setFromAxisAngle(AX, (C.hk + C.hw) * D2R); setQ(N.hind_r, D.q0, D.qa); D.qa.setFromAxisAngle(AX, (C.hk - C.hw) * D2R); setQ(N.hind_l, D.q0, D.qa);
    },
    mouth: [0, 0.148, -0.0038], nose: [[0.0062, 0.134, 0.0205], [-0.0062, 0.134, 0.0205]], fwd: [0, 0.05, 0], seams: [], seamS: [], emberDir: [0, 0, 1],
    ev: {
      Draw: [[0.24, 'snarl', 0.6], [0.59, 'maul'], [0.68, 'wave'], [1.2, 'chuff', 0.8], [1.22, 'puff']],
      Reload: [[0.18, 'snarl', 0.7], [1.31, 'swat'], [1.5, 'chuff', 0.8], [1.52, 'puff']],
      ReloadEmpty: [[0.18, 'snarl', 0.7], [1.31, 'swat'], [1.6, 'maul', 0.9], [1.7, 'wave']],
      Inspect: [[0.8, 'purr'], [1.55, 'purr', 0.8], [2.42, 'chuff', 0.7], [2.82, 'snarl', 0.5], [3.16, 'maul'], [3.28, 'wave'], [4.72, 'chuff'], [4.74, 'puff']],
    },
    poses: { Draw: tigerDraw, Reload: (t, p) => tigerReload(t, p, false), ReloadEmpty: (t, p) => tigerReload(t, p, true), Inspect: tigerInspect },
  },
  dragon_titan: {
    breath: 3.4, pitch: 1, vol: 1, fxk: 1, burst: 4, showDraw: 1.6, showLen: 10, blast: true,
    rates: { hp: 16, hy: 14, hr: 14, np: 12, ny: 12, jaw: 38, wo: 15, wu: 22, bz: 10, tl: 16, nx: 13, nz: 13, nb: 9, tx: 12, tc: 8 },
    breathe(p, br) { p.hp += 0.9 * br; p.jaw += 1.6 * br; p.wu += 1.8 * br; p.wo += 0.8 * br; p.glow *= 0.8 + 0.45 * br; },
    idle: titanIdle, look: titanLook,
    fire(D, p, f) { p.jaw += 17 * f; p.hp += 2.2 * f; },
    bend: { y0: 0.315, y1: 0.436, y2: 0.2, cz: 0.067 }, // 목이 휘기 시작하는 곳(왼손 앞) · 머리 · 손을 뗐을 때 시작하는 곳 · 목 가운데 높이
    fold: 50, // 정조준하면 날개를 몸 아래로 접어 시야를 비움 (도)
    wings(N, D, C, ads) { // 어깨에서 반쯤 펼친 날개: o 바깥으로 · u 들어 올림
      const f = this.fold * ads * D2R; D.qb.setFromAxisAngle(AX, -C.wu * D2R);
      D.qa.setFromAxisAngle(AZ, -Math.max(0, C.wo) * D2R); D.qa.premultiply(QF.setFromAxisAngle(AY, -f)); setQ(N.wing_l, D.q0, D.qa, D.qb);
      D.qa.setFromAxisAngle(AZ, Math.max(0, C.wo) * D2R); D.qa.premultiply(QF.setFromAxisAngle(AY, f)); setQ(N.wing_r, D.q0, D.qa, D.qb);
    },
    mouth: [0, 0.132, -0.004], nose: [[0.0115, 0.122, 0.009], [-0.0115, 0.122, 0.009]], fwd: [0, 0.05, 0],
    seams: ['seam0', 'seam1', 'seam2', 'seam3', 'seam4', 'seam5', 'seam6', 'seam7', 'seam8'],
    seamS: [1, 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125, 0], emberDir: [0, 0, 1],
    ev: {
      Draw: [[0.12, 'thump'], [0.26, 'snort'], [0.62, 'roar'], [1.0, 'chomp'], [1.18, 'puff']],
      Reload: [[0.14, 'growl'], [0.8, 'growl', 0.6], [1.06, 'roar', 0.85], [1.46, 'chomp'], [1.8, 'chomp'], [2.0, 'snort']],
      ReloadEmpty: [[0.13, 'growl'], [0.72, 'growl', 0.6], [0.95, 'roar', 0.85], [1.31, 'chomp'], [1.62, 'chomp'], [2.12, 'roar'], [2.58, 'chomp'], [2.8, 'puff']],
      Inspect: [[0.8, 'growl', 0.45], [1.5, 'growl', 0.4], [2.62, 'snort'], [3.52, 'roar'], [4.36, 'chomp'], [4.7, 'puff'], [5.3, 'snort']],
    },
    poses: { Draw: titanDraw, Reload: (t, p) => titanReload(t, p, false), ReloadEmpty: (t, p) => titanReload(t, p, true), Inspect: titanInspect },
  },
  dragon_swarm: {
    breath: 1.7, pitch: 1.68, vol: 0.72, fxk: 0.5, burst: 2, showDraw: 1.0, showLen: 8, eyeK: 0.5, // 큰 눈은 덜 밝게 (하얗게 날아가지 않고 주황 눈동자가 보이게)
    rates: { hp: 30, hy: 28, hr: 26, np: 18, ny: 18, jaw: 48, wo: 20, wu: 20, bz: 16, tl: 24 },
    breathe(p, br) { p.hp += 1.2 * br; p.jaw += 1.0 * br; p.wu += 2.5 * br; p.glow *= 0.75 + 0.5 * br; },
    idle: swarmIdle, look: swarmLook,
    fire(D, p, f) { // 쏠 때마다 턱을 딱 (연사하면 딱딱딱) · 고개가 톡 튐 · 연사하면 날개가 떨림
      const s = D.t - D.shotAt;
      p.jaw += 26 * win(s, 0, 0.09) + 6 * f; p.hp += 6 * win(s, 0, 0.12); p.bz += 0.6 * f; p.hy += 3 * f * (1 + Math.sin(D.t * 41));
    },
    wings(N, D, C) { // 등에 망토처럼 접힌 날개: 바깥으로 벌린(wo) 다음 위·아래로 기울임(wu) · bz 파닥임
      const b = Math.sin(D.t * 2 * Math.PI * 22) * C.bz, sw = Math.max(0, C.wo) + 7 * b, ti = C.wu + 11 * b;
      D.qa.setFromAxisAngle(AZ, -sw * D2R);
      D.qb.setFromAxisAngle(AY, ti * D2R); setQ(N.wing_u, D.q0, D.qb, D.qa);
      D.qb.setFromAxisAngle(AY, -ti * D2R); setQ(N.wing_d, D.q0, D.qb, D.qa);
    },
    tail(N, D, C) { D.qa.setFromAxisAngle(AX, C.tl * D2R); setQ(N.tailtip, D.q0, D.qa); },
    clampYaw: -3,
    mouth: [0, 0.034, -0.0096], nose: [[0.0052, 0.0308, -0.0014], [-0.0052, 0.0308, -0.0014]], fwd: [0, 0.05, 0],
    seams: ['neck', 'seam1', 'seam2', 'seam3', 'seam4', 'seam5', 'seam6', 'seam7'],
    seamS: [1, 0.86, 0.76, 0.66, 0.45, 0.32, 0.2, 0.05], emberDir: [-1, 0, 0.6],
    ev: {
      Draw: [[0.16, 'snort'], [0.4, 'roar'], [0.66, 'chomp'], [0.78, 'puff']],
      Reload: [[0.18, 'growl'], [0.45, 'chomp', 0.45], [0.75, 'chomp', 0.45], [1.15, 'chomp'], [1.24, 'snort']],
      ReloadEmpty: [[0.18, 'growl'], [0.45, 'chomp', 0.45], [0.75, 'chomp', 0.45], [1.15, 'chomp'], [1.24, 'snort'], [1.52, 'roar']],
      Inspect: [[0.42, 'snort'], [2.05, 'roar'], [2.95, 'chomp'], [3.15, 'chomp'], [3.62, 'snort']],
    },
    poses: { Draw: swarmDraw, Reload: (t, p) => swarmReload(t, p, false), ReloadEmpty: (t, p) => swarmReload(t, p, true), Inspect: swarmInspect },
  },
  dragon_tempest: {
    breath: 4.2, pitch: 0.8, vol: 1.1, fxk: 1.25, burst: 5, showDraw: 1.15, showLen: 9,
    rates: { hp: 12, hy: 12, hr: 12, np: 10, ny: 10, jaw: 34, wo: 16, wu: 16, bz: 10, tl: 10 },
    limits: { hp: [-3.5, 3.5], hy: [-2, 2], hr: [-2.5, 2.5] },   // 덮개를 물고 있어서 머리는 조금만
    breathe(p, br) { p.jaw += 2.2 * br; p.wo += 5 * br; p.hp += 0.5 * br; p.glow *= 0.7 + 0.6 * br; },
    idle: tempestIdle, look: tempestLook,
    fire(D, p, f) { const s = D.t - D.shotAt; p.jaw += 24 * win(s, 0, 0.16) + 4 * f; p.hp += 3 * win(s, 0, 0.12); p.wo += 18 * win(s, 0, 0.22); },
    wings(N, D, C) { // 머리 뒤 귀 지느러미: o 바깥으로 · u 들기
      D.qb.setFromAxisAngle(AX, -C.wu * D2R);
      D.qa.setFromAxisAngle(AZ, -Math.max(0, C.wo) * D2R); setQ(N.wing_l, D.q0, D.qa, D.qb);
      D.qa.setFromAxisAngle(AZ, Math.max(0, C.wo) * D2R); setQ(N.wing_r, D.q0, D.qa, D.qb);
    },
    mouths: [[0.027, 0.09, -0.022], [-0.027, 0.09, -0.022]], mouth: [0, 0.09, -0.022], nose: [[0.0245, 0.094, 0.012], [-0.0245, 0.094, 0.012]], fwd: [0, 0.05, 0],
    seams: ['seam0', 'seam1', 'seam2', 'seam3', 'seam4', 'seam5', 'seam6', 'seam7', 'seam8'],
    seamS: [0.92, 0.8, 0.68, 0.56, 0.44, 0.33, 0.22, 0.12, 0.03], emberDir: [-0.7, 0, 0.7],
    ev: {
      Draw: [[0.18, 'snort'], [0.45, 'roar'], [0.8, 'chomp'], [0.95, 'puff']],
      Reload: [[0.24, 'growl'], [1.33, 'chomp'], [1.5, 'chomp', 0.8], [1.5, 'spark'], [1.66, 'chomp', 0.8], [1.66, 'spark'], [1.82, 'chomp', 0.8], [1.82, 'spark'], [2.0, 'snort']],
      ReloadEmpty: [[0.24, 'growl'], [1.33, 'chomp'], [1.5, 'chomp', 0.8], [1.5, 'spark'], [1.66, 'roar'], [2.15, 'chomp', 0.8], [2.15, 'spark'], [2.31, 'chomp', 0.8], [2.31, 'spark'], [2.45, 'snort']],
      Inspect: [[0.2, 'growl'], [1.42, 'roar'], [2.66, 'chomp'], [2.66, 'spark'], [2.91, 'chomp'], [2.91, 'spark'], [3.25, 'snort']],
    },
    poses: { Draw: tempestDraw, Reload: (t, p) => tempestReload(t, p, false), ReloadEmpty: (t, p) => tempestReload(t, p, true), Inspect: tempestInspect },
  },
  dragon_rail: {
    breath: 3.8, pitch: 0.9, vol: 1, fxk: 0.9, burst: 3, showDraw: 1.15, showLen: 10,
    rates: { hp: 7, hy: 6, hr: 6, np: 5, ny: 5, jaw: 22, wo: 8, wu: 8, bz: 8, tl: 8 },
    breathe(p, br) { p.hp += 1.0 * br; p.jaw += 1.2 * br; p.glow *= 0.8 + 0.4 * br; },
    idle: railIdle, look: railLook,
    fire(D, p, f) { p.jaw += 3 * f; },
    wings() {},
    mouth: [0, 0.075, -0.007], nose: [[0.011, 0.07, 0.0055], [-0.011, 0.07, 0.0055]], fwd: [0, 0.05, 0],
    seams: ['seam0', 'seam1', 'seam2', 'seam3', 'seam4', 'seam5'],
    seamS: [0.95, 0.8, 0.65, 0.5, 0.35, 0.2], emberDir: [0, 0, 1],
    ev: {
      Draw: [[0.2, 'snort'], [0.55, 'roar'], [0.95, 'puff']],
      Fire: [[0.45, 'puff2']], Shot: [[0.45, 'puff2']],
      Reload: [[0.26, 'growl'], [1.45, 'snort']],
      ReloadEmpty: [[0.26, 'growl'], [1.45, 'snort'], [2.55, 'roar']],
      Inspect: [[0.5, 'growl'], [2.95, 'roar'], [3.8, 'snort']],
    },
    poses: { Draw: railDraw, Fire: railFire, Shot: railFire, Reload: (t, p) => railReload(t, p, false), ReloadEmpty: (t, p) => railReload(t, p, true), Inspect: railInspect },
  },
  dragon_razor: {
    breath: 2.6, pitch: 1.25, vol: 0.55, fxk: 0.45, burst: 2, showDraw: 0.85, showLen: 8,
    rates: { hp: 18, hy: 18, hr: 18, np: 10, ny: 10, jaw: 40, wo: 22, wu: 22, bz: 10, tl: 10 },
    limits: { hp: [-3, 3], hy: [-3, 3], hr: [-3, 3] },   // 칼날 밑동을 물고 있어서 머리는 조금만
    breathe(p, br) { p.jaw += 1.5 * br; p.wo += 4 * br; p.glow *= 0.75 + 0.5 * br; },
    idle: razorIdle, look: razorLook,
    fire(D, p, f) { p.glow += 0.6 * f; },
    wings(N, D, C) { // 날개 날밑: 옆으로 눕혀(wo) 펼침 · 앞뒤로 젖힘(wu)
      D.qb.setFromAxisAngle(AX, C.wu * D2R);
      D.qa.setFromAxisAngle(AY, -Math.max(0, C.wo) * D2R); setQ(N.wing_l, D.q0, D.qa, D.qb);
      D.qa.setFromAxisAngle(AY, Math.max(0, C.wo) * D2R); setQ(N.wing_r, D.q0, D.qa, D.qb);
    },
    mouth: [0, 0.07, -0.005], nose: [[0.006, 0.064, 0.005], [-0.006, 0.064, 0.005]], fwd: [0, 0.05, 0],
    seams: ['seam4', 'seam3', 'seam2', 'seam1', 'seam0'],
    seamS: [0.1, 0.33, 0.55, 0.78, 1.0], emberDir: [-0.6, 0, 0.8],
    ev: {
      Draw: [[0.12, 'snort'], [0.22, 'blaze'], [0.26, 'roar', 0.6]],
      Fire: [[0.06, 'blaze'], [0.08, 'chomp', 0.5]], Shot: [[0.06, 'blaze'], [0.08, 'chomp', 0.5]],
      Inspect: [[0.3, 'growl', 0.6], [1.0, 'roar', 0.7], [1.7, 'blaze'], [2.4, 'chomp', 0.6], [2.6, 'chomp', 0.6], [3.1, 'snort']],
    },
    poses: { Draw: razorDraw, Fire: razorSlash, Shot: razorSlash, Inspect: razorInspect },
  },
  phoenix_sentinel: {
    breath: 2.3, pitch: 1, vol: 1, fxk: 0.72, burst: 3, showDraw: 1.5, showLen: 10, blast: true,
    rates: { hp: 24, hy: 26, hr: 26, np: 12, ny: 12, jaw: 40, wo: 17, wu: 24, bz: 10, tl: 16, nx: 15, nz: 15, nb: 9, tx: 13, tc: 9 },
    breathe(p, br) { p.hp += 0.8 * br; p.jaw += 0.8 * br; p.wu += 1.6 * br; p.wo += 1.0 * br; p.glow *= 0.78 + 0.5 * br; },
    idle: phoenixIdle, look: phoenixLook,
    fire(D, p, f) { const s = D.t - D.shotAt; p.jaw += 17 * win(s, 0, 0.12) + 5 * f; p.hp += 3 * win(s, 0, 0.12); p.wo += 5 * f; p.tc -= 4 * f; },
    bend: { y0: 0.392, y1: 0.486, y2: 0.24, cz: 0.066 },
    fold: 58, tuck: 150,
    wings(N, D, C, ads) { // 어깨에서 뒤로 접힌 날개: o 바깥으로 펼침 · u 들어 올림 (정조준하면 몸 아래로 접어 시야를 비움)
      const f = this.fold * ads * D2R; D.qb.setFromAxisAngle(AX, -C.wu * D2R);
      D.qa.setFromAxisAngle(AZ, -Math.max(-4, C.wo) * D2R); D.qa.premultiply(QF.setFromAxisAngle(AY, -f)); setQ(N.wing_l, D.q0, D.qa, D.qb);
      D.qa.setFromAxisAngle(AZ, Math.max(-4, C.wo) * D2R); D.qa.premultiply(QF.setFromAxisAngle(AY, f)); setQ(N.wing_r, D.q0, D.qa, D.qb);
    },
    mouth: [0, 0.142, -0.006], nose: [[0.008, 0.11, 0.012], [-0.008, 0.11, 0.012]], fwd: [0, 0.05, 0],
    seams: ['seam0', 'seam1', 'seam2', 'seam3', 'seam4', 'seam5', 'seam6', 'seam7', 'seam8'],
    seamS: [1, 0.875, 0.75, 0.625, 0.5, 0.375, 0.25, 0.125, 0], emberDir: [0, 0, 1],
    ev: {
      Draw: [[0.16, 'thump'], [0.3, 'flap', 0.8], [0.4, 'blaze'], [0.56, 'cry'], [0.6, 'flap', 0.6], [1.19, 'peck', 0.7]],
      Reload: [[0.16, 'flap', 0.5], [0.56, 'trill', 0.8], [1.25, 'flap', 0.9], [1.26, 'blaze'], [1.3, 'peck', 0.8]],
      ReloadEmpty: [[0.16, 'flap', 0.5], [0.57, 'trill', 0.8], [1.27, 'flap', 0.9], [1.28, 'blaze'], [1.96, 'cry', 0.85], [1.98, 'blaze']],
      Inspect: [[0.8, 'flap'], [0.84, 'blaze'], [1.26, 'flap', 0.8], [1.52, 'cry'], [1.72, 'flap', 0.7], [1.74, 'blaze'], [2.18, 'flap', 0.6], [3.45, 'trill'], [4.34, 'flap', 0.45], [4.96, 'peck', 0.6]],
    },
    poses: { Draw: phoenixDraw, Reload: (t, p) => phoenixReload(t, p, false), ReloadEmpty: (t, p) => phoenixReload(t, p, true), Inspect: phoenixInspect },
  },
};
export const isDragonSkin = (key) => !!(key && SPEC[key]);
// ───────────── 휘는 몸: 목(활처럼 휨) · 꼬리(물결) · 숨 쉬는 갈비뼈 · 날개 끝(늦게 따라옴) ─────────────
// 자리는 총 root 기준 (x 오른쪽 · y 앞 · z 위, m). 머리는 pose() 가 같은 식으로 목 끝에 붙여 줌
const BEND = /* glsl */`
uniform vec4 uNk, uTl; uniform vec3 uOff, uBd; uniform float uWg;
void dragonBend(inout vec3 p, inout vec3 n) {
  if (uWg > 1.5) return;
  if (uWg > .5) { float d = length(p.xy + uOff.xy); p.z += uBd.z * d * d * 9.; n.xy -= normalize(p.xy + uOff.xy + 1e-6) * uBd.z * d * 14.; n = normalize(n); return; }
  p += uOff; float a = length(uNk.xy), L = uNk.w, s = p.y - uNk.z;
  { float b = uBd.x * smoothstep(-.02, .06, p.y) * smoothstep(.27, .17, p.y); vec2 q = p.xz - vec2(0., .05); p.xz += q * b; }
  if (s > 0. && a > 1e-4) {
    vec2 u = uNk.xy / a, c = vec2(0., uBd.y), q = p.xz - c; float k = min(s, L), ov = s - k, th = a * k / L, R = L / a, st = sin(th), ct = cos(th), e = dot(q, u), nn = dot(n.xz, u), ny = n.y;
    p.y = uNk.z + R * st + ov * ct - e * st; p.xz = c + q + u * (R * (1. - ct) + ov * st + e * ct - e); n.y = ny * ct - nn * st; n.xz += u * (nn * ct + ny * st - nn);
  }
  if (p.y < -.10) {
    float d = smoothstep(-.10, -.15, p.y) * (max(0., -.10 - p.y) + max(0., .05 - p.z) * 1.1), an = uTl.y * d * 3., st = sin(an), ct = cos(an); vec2 v = p.yz - vec2(-.12, .06); p.yz = vec2(-.12, .06) + vec2(v.x * ct - v.y * st, v.x * st + v.y * ct); n.yz = vec2(n.y * ct - n.z * st, n.y * st + n.z * ct);
    p.x += uTl.x * d * d * 6. + sin(uTl.z - d * 17.) * uTl.w * d;
  }
  p -= uOff;
}
`;
function bendMat(m, U, off, wing, fur) { // fur: 어두운 줄무늬를 타고 흐르는 빛의 색 (uFu: 자리 · 세기 · 바탕 달아오름)
  const o = m.onBeforeCompile, key = m.customProgramCacheKey, c = m.clone(); c.name = m.name; c.userData = m.userData;
  c.onBeforeCompile = (sh, r) => {
    if (o) o.call(c, sh, r); Object.assign(sh.uniforms, U, { uOff: { value: off }, uWg: { value: +wing } });
    sh.vertexShader = BEND + sh.vertexShader.replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nvec3 bP = position; dragonBend(bP, objectNormal);').replace('#include <project_vertex>', 'transformed = bP;\n#include <project_vertex>');
    if (fur) {
      sh.vertexShader = 'varying vec2 vFy;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvFy = position.yz + uOff.yz;');
      sh.fragmentShader = 'varying vec2 vFy; uniform vec3 uFu;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
{ float d = max(0., 1. - abs(vFy.x - uFu.x) / .11), s = max(smoothstep(.026, .046, vFy.y), step(.2, vFy.x)) * smoothstep(.05, .008, dot(diffuseColor.rgb, vec3(.34))) * (1. - .6 * metalnessFactor); totalEmissiveRadiance += vec3(${fur.join(', ')}) * s * (uFu.y * 1.7 * d * d * (3. - 2. * d) + uFu.z); }`);
    }
  };
  c.customProgramCacheKey = () => (key ? key.call(m) : '') + 'bend1' + (fur ? 'f' : ''); return c;
}
const AX = new THREE.Vector3(1, 0, 0), AY = new THREE.Vector3(0, 1, 0), AZ = new THREE.Vector3(0, 0, 1);
function setQ(objs, q0, a, b) { if (!objs) return; for (let i = 0; i < objs.length; i++) { const o = objs[i], r = q0.get(o); o.quaternion.copy(r); if (a) o.quaternion.multiply(a); if (b) o.quaternion.multiply(b); } }

// root: 구조 스킨을 입은 총 root (1인칭 S.root 또는 무기고 복제). fx: makeDragonFx. sound(k, 크기, 빠르기): 'roar'|'growl'|'snort'|'chomp'
export function makeDragon(root, { fx = null, sound = null } = {}) {
  const W = skinNodesOf(root), N = W && W.nodes, S = SPEC[root && root.userData.skinModel];
  if (!N || !S || !N.head || !N.head.length) return null;
  const head = N.head, jaw = N.jaw || [], neck = N.neck || [], K = S.kinds || { flame: 'flame', ember: 'ember', smoke: 'smoke' };
  const all = []; for (const k in N) for (const o of N[k]) all.push(o);
  const q0 = new Map(all.map((o) => [o, o.quaternion.clone()]));
  const B = S.bend, BU = B ? { uNk: { value: new THREE.Vector4(0, 0, B.y0, B.y1 - B.y0) }, uTl: { value: new THREE.Vector4() }, uBd: { value: new THREE.Vector3(0, B.cz, 0) }, uFu: { value: new THREE.Vector3(-9, 0, 0) } } : null;
  const ride = []; // 휘는 몸에 얹혀 따라가는 부품 (앞다리)
  if (B) { root.updateMatrixWorld(true); const ri = new THREE.Matrix4().copy(root.matrixWorld).invert(), mt = new THREE.Matrix4(), skip = new Set([...head, ...jaw]), rigid = [...head, ...jaw], bb = new THREE.Box3(), minY = (g) => { let y = Infinity; g.traverse((m) => { if (!m.isMesh) return; if (!m.geometry.boundingBox) m.geometry.computeBoundingBox(); y = Math.min(y, bb.copy(m.geometry.boundingBox).applyMatrix4(mt.multiplyMatrices(ri, m.matrixWorld)).min.y); }); return y; }; // 총이 기울어져 있어도 같은 값이 나오게 총 기준으로 잼 · 머리·턱은 통째로 움직이므로 빼고, 몸·불씨·날개만
    for (const k in S.on || {}) for (const g of N[k] || []) { const h = N[S.on[k]]; if (!h || !h.length) continue; h[0].attach(g); q0.set(g, g.quaternion.clone()); skip.add(g); rigid.push(g); } // 귀·갈기는 머리에, 발은 다리에
    for (const k of S.ride || []) for (const g of N[k] || []) { ride.push({ o: g, p: g.position.clone(), q: new THREE.Quaternion() }); skip.add(g); rigid.push(g); } for (const k of S.rigid || []) for (const g of N[k] || []) { skip.add(g); rigid.push(g); }
    for (const g of W.added.slice()) if (g.parent === root && !skip.has(g) && minY(g) > B.y1 - 0.01) { head[0].attach(g); skip.add(g); } // 목구멍·혀는 머리에 붙임
    for (const g of W.added) { if (g.parent !== root || skip.has(g)) continue; const wing = /^wing/.test(g.userData.node || ''); if (g.userData.cat === 'ironr' || g.userData.node === 'ammo') continue;
      g.traverse((m) => { if (!m.isMesh || m.userData.bent) return; mt.multiplyMatrices(ri, m.matrixWorld); const off = wing ? m.position.clone() : new THREE.Vector3().setFromMatrixPosition(mt); m.material = bendMat(m.material, BU, off, wing, S.fur && /^skin_/.test(m.material.name || '') ? S.fur : null); m.userData.bent = m.userData.ownMat = true; }); }
    if (S.fur) for (const g of rigid) g.traverse((m) => { if (!m.isMesh || m.userData.bent || !/^skin_/.test(m.material.name || '')) return; mt.multiplyMatrices(ri, m.matrixWorld); m.material = bendMat(m.material, BU, new THREE.Vector3().setFromMatrixPosition(mt), 2, S.fur); m.userData.bent = m.userData.ownMat = true; }); }
  let scr = null; if (B && N.ammo && N.ammo[0] && N.ammo[0].isMesh) { const o = N.ammo[0]; o.geometry.computeBoundingBox(); const c = o.geometry.boundingBox.getCenter(new THREE.Vector3()).multiply(o.scale).add(o.position), e = (a, b, x) => sm((x - a) / (b - a)); scr = { o, p: o.position.clone(), d: new THREE.Vector3(c.x, 0, c.z - 0.05).multiplyScalar(e(-0.02, 0.06, c.y) * e(0.27, 0.17, c.y)) }; } // 잔탄 화면: 숨 쉬며 부푸는 몸통에 묻히지 않게 같이 밀려남
  const eggs = []; if (B) { const mg = root.getObjectByName('mag'); if (mg) mg.traverse((m) => { if (m.isMesh && /ember/.test((m.material && m.material.name) || '') && m.visible) { m.material = m.material.clone(); eggs.push({ m: m.material, k: m.material.emissiveIntensity || 1 }); } });
    if (mg) { const T = texes(); const bx = new THREE.Box3(), ec = new THREE.Vector3(0, 0, -0.05), im = new THREE.Matrix4().copy(mg.matrixWorld).invert(), mt = new THREE.Matrix4(); mg.traverse((m) => { if (m.isMesh && m.visible && /^skin_/.test(m.material.name || '')) { m.geometry.computeBoundingBox(); bx.union(m.geometry.boundingBox.clone().applyMatrix4(mt.multiplyMatrices(im, m.matrixWorld))); } }); if (!bx.isEmpty()) { bx.getCenter(ec); ec.z = bx.min.z + 0.03; } // 알의 불빛 자리
      for (const [k, z] of [['flame', 0.105], ['ember', 0.06]]) { const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: T[K.halo || K[k]], transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, color: S.halo || 0xff9038 })); h.position.copy(ec); h.scale.setScalar(z); h.renderOrder = 5; h.visible = false; h.userData.halo = true; mg.add(h); W.added.push(h); eggs.push({ h }); } } }
  const mats = (objs, re) => { const out = []; for (const o of objs || []) o.traverse((m) => { if (!m.isMesh || !m.material || !re.test(m.material.name || '')) return; if (!m.userData.ownMat) { m.material = m.material.clone(); m.userData.ownMat = true; } out.push({ m: m.material, k: m.material.emissiveIntensity || 1 }); }); return out; };
  const wingObjs = [...(N.wing_l || []), ...(N.wing_r || []), ...(N.wing_u || []), ...(N.wing_d || [])];
  // 불티가 피어오를 자리: 불씨 이음 메시의 꼭짓점 중 바깥(emberDir)을 보는 것 몇 개 (이음 노드 기준 좌표)
  root.updateMatrixWorld(true);
  const rinv = new THREE.Matrix4().copy(root.matrixWorld).invert(), ed = new THREE.Vector3().fromArray(S.emberDir).normalize();
  const seamPts = S.seams.map((nm) => {
    const pts = [];
    for (const o of N[nm] || []) {
      const oinv = new THREE.Matrix4().copy(o.matrixWorld).invert();
      o.traverse((m) => {
        if (!m.isMesh || !/ember|glow/.test((m.material && m.material.name) || '')) return;
        const pa = m.geometry.attributes.position, na = m.geometry.attributes.normal; if (!pa || !na) return;
        const toO = new THREE.Matrix4().multiplyMatrices(oinv, m.matrixWorld), nm3 = new THREE.Matrix3().getNormalMatrix(new THREE.Matrix4().multiplyMatrices(rinv, m.matrixWorld));
        const p = new THREE.Vector3(), n = new THREE.Vector3(), step = Math.max(1, Math.floor(pa.count / 60));
        for (let i = 0; i < pa.count && pts.length < 24; i += step) { n.fromBufferAttribute(na, i).applyMatrix3(nm3).normalize(); if (n.dot(ed) > 0.3) pts.push({ o, p: p.fromBufferAttribute(pa, i).applyMatrix4(toO).clone() }); }
      });
    }
    return pts;
  });
  const MORE = S.ride ? { ea: 0, el: 0, er: 0, rf: 0, al: 0, ar: 0, as: 0, pl: 0, pr: 0, hk: 0, hw: 0 } : {};
  const D = {
    bx: 0, bz: 0, bv: new THREE.Vector3(),
    eyes: mats(head, /eye/), throat: mats(head, /ember|glow/), mouth: mats(jaw, /ember|glow/), wingGlow: mats(wingObjs, /ember|glow/), heart: mats(N.heart, /ember|glow/),
    seams: S.seams.map((nm) => mats(N[nm], /ember|glow/)), seamPts, q0,
    headOff: head.map(() => new THREE.Vector3()), jawOff: jaw.map(() => new THREE.Vector3()), qn: new THREE.Quaternion(), qh: new THREE.Quaternion(), qa: new THREE.Quaternion(), qb: new THREE.Quaternion(),
    t: Math.random() * 3, act: '', ct: 0, done: new Set(), lastShot: 0, shotAt: -9,
    blinkT: 1.5 + Math.random() * 2, blinkAt: -9, blink2: false, lookT: 4 + Math.random() * 3, lookAt: -9, lookDir: 1, snort: false,
    puffT: 2 + Math.random() * 2, sacT: 0.5, sac: null, buzzT: 3, buzzAt: -9, flickT: 2, flickAt: -9, chirpT: 6 + Math.random() * 4, idleW: 0, glanceT: 3 + Math.random() * 3, glanceAt: -9,
    showT: 0, showSound: false, thumpAt: -9, hb: 0, flAcc: 0, emAcc: 0, smAcc: 0, smokeT: 0,
    C: { hp: 0, hy: 0, hr: 0, np: 0, ny: 0, jaw: 0, wo: 0, wu: 0, bz: 0, tl: 0, nx: 0, nz: 0, nb: 0, tx: 0, tc: 0, ...MORE }, flex: 0, ride, flexV: 0, wuP: 0, tph: 0, rec: 0, recV: 0,
  };
  const P = { hp: 0, hy: 0, hr: 0, np: 0, ny: 0, jaw: 0, wo: 0, wu: 0, bz: 0, tl: 0, nx: 0, nz: 0, nb: 0, tx: 0, tc: 0, ...MORE, egg: 1, eye: 1, glow: 1, wave: 0, wavek: 0, flame: 0, lit: 2 };
  const qB = head[0].quaternion.clone(), qBi = qB.clone().invert(); // 뼈 기준 ↔ 노드(=root 축) 기준
  const v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), vel = new THREE.Vector3(), qt = new THREE.Quaternion(), qu = new THREE.Quaternion();
  const MOUTHS = (S.mouths || [S.mouth]).map((a) => new THREE.Vector3().fromArray(a)), MOUTH = new THREE.Vector3(), NOSE = S.nose.map((a) => new THREE.Vector3().fromArray(a)), FWD = new THREE.Vector3().fromArray(S.fwd);
  const rotB = (out, q) => out.applyQuaternion(qt.copy(qB).multiply(q).multiply(qBi)); // root 축 회전을 뼈 좌표 벡터에

  // 목 → 머리 → 턱: 회전 중심을 따라 위치를 옮기고 돌림 (파츠가 위치를 옮겨도 지금 위치 기준으로: 지난 프레임 이동분만 빼고 다시 계산)
  function pose(np, ny, hp, hy, hr, ja) {
    D.qn.setFromAxisAngle(AZ, ny * D2R).multiply(qu.setFromAxisAngle(AX, np * D2R));
    D.qh.setFromAxisAngle(AZ, hy * D2R).multiply(qu.setFromAxisAngle(AX, hp * D2R)).multiply(qt.setFromAxisAngle(AY, hr * D2R));
    if (B) { const a = Math.hypot(D.bx, D.bz), L = BU.uNk.value.w; if (a > 1e-4) { const ux = D.bx / a, uz = D.bz / a, R = L / a; D.bv.set(ux * R * (1 - Math.cos(a)), R * Math.sin(a) - L, uz * R * (1 - Math.cos(a))); D.qn.setFromAxisAngle(v1.set(uz, 0, -ux), a); } else { D.bv.set(0, 0, 0); D.qn.identity(); } }
    setQ(neck, q0, D.qn);
    const Pn = neck.length ? neck[0].position : null;
    for (let i = 0; i < head.length; i++) {
      const o = head[i]; o.position.sub(D.headOff[i]);
      if (Pn) { v1.copy(o.position).sub(Pn); v2.copy(v1); rotB(v2, D.qn); D.headOff[i].copy(v2.sub(v1)); o.position.add(D.headOff[i]); } else if (B) { D.headOff[i].copy(D.bv); o.position.add(D.bv); } else D.headOff[i].set(0, 0, 0);
      o.quaternion.copy(q0.get(o)).multiply(D.qn).multiply(D.qh);
    }
    const Ph0 = v3.copy(head[0].position).sub(D.headOff[0]); // 머리 중심 (옮기기 전)
    qu.copy(D.qn).multiply(D.qh); const qa = D.qa.setFromAxisAngle(AX, -ja * D2R);
    for (let i = 0; i < jaw.length; i++) {
      const o = jaw[i]; o.position.sub(D.jawOff[i]);
      v1.copy(o.position).sub(Ph0); v2.copy(v1); rotB(v2, qu); // 머리와 같이 돈 턱 경첩 위치
      v2.add(head[0].position).sub(o.position); // 이동분 = (머리 중심 새 위치 + 돈 오프셋) - 원래 위치
      D.jawOff[i].copy(v2); o.position.add(v2);
      o.quaternion.copy(q0.get(o)).multiply(qu).multiply(qa);
    }
  }
  function rideBend() { // 휜 몸 위의 자리와 기울기 (BEND 셰이더의 목과 같은 식)
    const n = BU.uNk.value, a = Math.hypot(n.x, n.y), L = n.w, cz = B.cz;
    for (const r of ride) {
      const s = r.p.y - n.z; if (s <= 0 || a < 1e-4) { r.q.identity(); r.o.position.copy(r.p); continue; }
      const ux = n.x / a, uz = n.y / a, k = Math.min(s, L), ov = s - k, th = (a * k) / L, R = L / a, st = Math.sin(th), ct = Math.cos(th), e = r.p.x * ux + (r.p.z - cz) * uz, m = R * (1 - ct) + ov * st + e * ct - e;
      r.o.position.set(r.p.x + ux * m, n.z + R * st + ov * ct - e * st, r.p.z + uz * m); r.q.setFromAxisAngle(v1.set(uz, 0, -ux), th);
    }
  }
  function mouthW(out, dir) { MOUTH.copy(MOUTHS[MOUTHS.length > 1 ? (Math.random() * MOUTHS.length) | 0 : 0]); head[0].localToWorld(out.copy(MOUTH)); if (dir) { head[0].localToWorld(dir.copy(MOUTH).add(FWD)); dir.sub(out).normalize(); } return out; }
  function flame(k) { // 입에서 앞으로 뿜는 불꽃 한 조각
    mouthW(v1, v2); vel.copy(v2).multiplyScalar(0.7 + Math.random() * 0.7);
    vel.x += (Math.random() - 0.5) * 0.22; vel.y += (Math.random() - 0.5) * 0.22 + 0.05; vel.z += (Math.random() - 0.5) * 0.22;
    fx.spawn(K.flame, v1, vel, 0.12 + Math.random() * 0.15, 0.011 * k * S.fxk, 0.038 * k * S.fxk);
  }
  function blast(k, sp0) { // 뿜는 불줄기: 입에서 좁게 나와 퍼지며 커짐
    mouthW(v1, v2); vel.copy(v2).multiplyScalar((0.5 + Math.random() * 1.9) * sp0); const sp = 0.16; vel.x += (Math.random() - 0.5) * sp; vel.y += (Math.random() - 0.5) * sp + 0.05; vel.z += (Math.random() - 0.5) * sp;
    v1.addScaledVector(v2, Math.random() * 0.02); const big = Math.random() < 0.6; fx.spawn(big ? K.flame : K.ember, v1, vel, (big ? 0.2 + Math.random() * 0.2 : 0.35 + Math.random() * 0.4) * (0.4 + 0.6 * sp0), big ? 0.013 * k : 0.004, big ? (0.06 + Math.random() * 0.05) * k : 0.0012);
  }
  function emberAt(pos, up, k = 1) { vel.set((Math.random() - 0.5) * 0.02, up, (Math.random() - 0.5) * 0.02); fx.spawn(K.ember, pos, vel, 0.7 + Math.random() * 0.8, 0.0026 * k, 0.001); }
  function burst(k) { for (let i = 0; i < S.burst; i++) flame(k * (0.7 + Math.random() * 0.4)); for (let i = 0; i < 2; i++) { mouthW(v1, v2); vel.copy(v2).multiplyScalar(0.4 + Math.random() * 0.5); vel.x += (Math.random() - 0.5) * 0.3; vel.y += Math.random() * 0.25; vel.z += (Math.random() - 0.5) * 0.3; fx.spawn(K.ember, v1, vel, 0.35 + Math.random() * 0.35, 0.0028 * Math.sqrt(S.fxk), 0.0012); } }
  function smoke(nose) {
    if (nose) head[0].localToWorld(v1.copy(NOSE[Math.random() < 0.5 ? 0 : 1])); else mouthW(v1);
    vel.set((Math.random() - 0.5) * 0.02, 0.03 + Math.random() * 0.03, (Math.random() - 0.5) * 0.02);
    const q = (S.smk || 1) * S.fxk * (S.smk ? 0.5 + Math.random() : 1); fx.spawn(K.smoke, v1, vel, 1.1 + Math.random() * 0.8, 0.01 * q, (S.smk ? 0.014 : 0.05) * q);
  }
  function seamEmber() {
    const j = (Math.random() * D.seamPts.length) | 0, L = D.seamPts[j]; if (!L || !L.length) return;
    const q = L[(Math.random() * L.length) | 0]; if (!q.o.visible) return;
    emberAt(q.o.localToWorld(v1.copy(q.p)), 0.025 + Math.random() * 0.035, Math.sqrt(S.fxk));
  }
  function doEvent(k, quiet, vol = 1) {
    if (k === 'thump') { D.thumpAt = D.t; return; }
    if (k === 'puff') { if (fx) for (let i = 0; i < 4; i++) smoke(true); return; }
    if (k === 'puff2') { if (fx && head[0].visible) for (let i = 0; i < 2; i++) smoke(true); return; } // 숨 쉴 때 콧김 (소리 없음)
    if (k === 'wave') { if (fx && head[0].visible) { mouthW(v1, v2); for (const [q, l, z] of [[0.18, 0.5, 0.15], [0.42, 0.58, 0.24], [0.75, 0.66, 0.36]]) fx.spawn('ring', v1, vel.copy(v2).multiplyScalar(q), l, 0.012, z); } return; } // 포효의 울림
    if (k === 'spark') { if (fx && head[0].visible) burst(0.75); return; }
    if (k === 'blaze') { if (fx && head[0].visible) for (let i = 0; i < 16; i++) seamEmber(); return; }   // 칼날을 따라 불티 (나이프)                         // 씹을 때 입가 불티
    if (k === 'splash' && fx && head[0].visible) for (let i = 0; i < 16; i++) { const a = Math.random() * 6.28; head[0].localToWorld(v1.set(Math.cos(a) * 0.03, -0.3 + Math.random() * 0.45, Math.sin(a) * 0.03)); vel.set((Math.random() - 0.5) * 0.35, 0.1 + Math.random() * 0.3, (Math.random() - 0.5) * 0.3); fx.spawn(i % 3 ? 'spray' : 'bubble', v1, vel, 0.45 + Math.random() * 0.5, i % 3 ? 0.014 : 0.003, i % 3 ? 0.06 : 0.005); }
    if (k === 'snort' && fx) for (let i = 0; i < 5; i++) smoke(true);
    if (!quiet && sound) sound(k, S.vol * vol, S.pitch);
  }

  // st: { act 동작 이름 | 'show'(무기고), ct 동작 시간, fire 0~1, heat 0~1, ads 0~1, shot 쏜 횟수, vis 보이는지 }
  function tick(dt, st = {}) {
    dt = Math.min(dt, 0.05); D.t += dt;
    const show = st.act === 'show', act = show ? 'show' : st.act || 'Idle', ads = st.ads || 0, heat = st.heat || 0, fire = st.fire || 0;
    let ct = st.ct || 0;
    if (show) { D.showT += dt; if (D.showT > S.showLen) D.showT = 0; ct = D.showT; }
    if (act !== D.act || ct < D.ct - 1e-3) { D.act = act; D.done = new Set(); }
    D.ct = ct;
    if ((st.shot || 0) !== D.lastShot && !(st.vis === false)) D.shotAt = D.t;
    const p = P; p.hp = p.hy = p.hr = p.np = p.ny = p.jaw = p.wo = p.wu = p.bz = p.tl = p.nx = p.nz = p.nb = p.tx = p.tc = p.wave = p.wavek = p.flame = 0; p.eye = 1; p.glow = 1; p.lit = 2; p.egg = 1; p.fire = 1; for (const c in MORE) p[c] = 0;
    // 숨
    const br = 0.5 - 0.5 * Math.cos((D.t * 2 * Math.PI) / S.breath);
    S.breathe(p, br);
    // 눈 깜빡임
    D.blinkT -= dt; if (D.blinkT <= 0) { D.blinkAt = D.t; D.blinkT = (S.breath < 2 ? 1.8 : 2.8) + Math.random() * 3.6; D.blink2 = Math.random() < 0.3; }
    { const b = D.t - D.blinkAt; p.eye *= Math.max(0, 1 - win(b, 0, 0.13) - (D.blink2 ? win(b, 0.2, 0.33) : 0)); }
    // 가만히 있을 때의 버릇
    const idleLike = act === 'Idle' || (show && D.showT > S.showDraw + 0.3);
    const ev = (k, v) => doEvent(k, show, v);
    const calmNow = idleLike && ads < 0.1 && fire < 0.05;
    D.idleW += ((calmNow ? 1 : 0) - D.idleW) * (1 - Math.exp(-dt * 6));
    if (calmNow) S.idle(D, p, dt, ev);
    S.look(D, p, ev);
    // 동작
    if (act === 'Draw' || (show && D.showT < S.showDraw)) S.poses.Draw(act === 'Draw' ? ct : D.showT, p);
    else if (S.poses[act]) S.poses[act](ct, p);
    const evs = S.ev[act === 'show' ? 'Draw' : act];
    if (evs) for (const [tt, k, vv] of evs) if (ct >= tt && !D.done.has(tt + k)) { D.done.add(tt + k); if (ct - tt < 0.3) doEvent(k, show && !D.showSound, vv || 1); }
    if (show && D.showT >= S.showDraw) D.showSound = false;
    // 정조준: 머리·목·날개·꼬리 움직임을 줄임 (쏠 때 턱은 그대로)
    const am = 1 - 0.85 * ads; p.hp *= am; p.hy *= am; p.hr *= am; p.np *= am; p.ny *= am; p.wo *= am; p.wu *= am; p.bz *= am; p.tl *= am; p.nx *= am * am; p.nz *= am * am; if (S.aim && ads > 0) S.aim(p, ads);
    // 쏠 때 · 달아오름
    const f = Math.min(1, fire * 1.4), h = heat * heat * (3 - 2 * heat);
    S.fire(D, p, f); p.glow += 1.1 * h; if (S.tuck) p.tc += S.tuck * ads; // 정조준하면 꽁지를 아래로 내려 시야를 비움
    if (S.clampYaw !== undefined) { p.hy = Math.max(S.clampYaw, p.hy); p.ny = Math.max(S.clampYaw, p.ny); }
    if (S.limits) for (const c in S.limits) p[c] = Math.min(S.limits[c][1], Math.max(S.limits[c][0], p[c]));
    // 부드럽게 따라감 (끊긴 동작도 튀지 않게)
    const C = D.C, R = S.rates, k = (r) => 1 - Math.exp(-dt * r);
    for (const c in C) C[c] += (p[c] - C[c]) * k(R[c] || 11);
    if (B) { // 목·꼬리·갈비뼈·날개 끝
      if ((st.shot || 0) !== D.shotN) { if (D.shotN !== undefined) D.recV += 5.2 * (1 - 0.75 * ads); D.shotN = st.shot || 0; } D.recV += (-420 * D.rec - 26 * D.recV) * dt; D.rec += D.recV * dt; // 쏘면 목이 움찔
      const q = 1 - 0.8 * ads, sw = D.t * 1.7, y0 = B.y0 - (B.y0 - B.y2) * Math.min(1, Math.max(0, C.nb)); D.bx = -(C.nx + 1.6 * q * Math.sin(sw * 0.61)) * D2R; D.bz = (C.nz + 1.3 * q * Math.sin(sw) + 9 * D.rec * 57.3 * 0.12) * D2R; BU.uNk.value.set(D.bx, D.bz, y0, B.y1 - y0);
      D.tph += dt * (2.1 + Math.abs(C.tx) * 0.05); BU.uTl.value.set(C.tx * D2R, C.tc * D2R, D.tph, 0.05 + Math.abs(C.tx) * 0.0016); BU.uBd.value.x = (S.rib === undefined ? 0.05 : S.rib) * br * (1 - 0.6 * ads); if (scr) scr.o.position.copy(scr.p).addScaledVector(scr.d, BU.uBd.value.x);
      const wv = (C.wu - D.wuP) / Math.max(dt, 1e-3); D.wuP = C.wu; D.flexV += (-260 * (D.flex + wv * 0.0011) - 22 * D.flexV) * dt; D.flex += D.flexV * dt; BU.uBd.value.z = Math.max(-0.75, Math.min(0.75, D.flex));
      for (const g of eggs) if (g.h) { const o = Math.min(0.6, Math.max(0, p.egg - 1.15) * 0.22) * (0.85 + 0.15 * Math.sin(D.t * 31)); g.h.visible = o > 0.01; g.h.material.opacity = o; } else g.m.emissiveIntensity = g.k * p.egg * (0.7 + 0.5 * br);
    }
    pose(C.np, C.ny, C.hp, C.hy, C.hr, Math.max(S.jawMin || 0, C.jaw)); if (ride.length) rideBend(); S.wings(N, D, C, ads); if (S.fur) BU.uFu.value.set(-0.27 + 0.86 * p.wave, p.wavek, 0); if (S.tail) S.tail(N, D, C);
    // 불빛
    const base = (0.35 + 1.5 * h) * p.glow, sS = S.seamS;
    for (let i = 0; i < D.seams.length; i++) { const w = p.wavek * 2.2 * Math.exp(-(((sS[i] - p.wave) / 0.13) ** 2)), lf = Math.min(1, Math.max(0.04, (p.lit - sS[i]) / 0.08 + 1)); for (const g of D.seams[i]) g.m.emissiveIntensity = g.k * (base + w) * lf; }
    for (const g of D.wingGlow) g.m.emissiveIntensity = g.k * (base * 0.9 + 0.6 * Math.min(1, C.wo / 30));
    const per = 1.15 - 0.5 * h; D.hb = (D.hb + dt / per) % 1;
    const tp = D.hb * per, beat = Math.exp(-((tp / 0.06) ** 2)) + 0.6 * Math.exp(-(((tp - 0.2) / 0.06) ** 2)) + 1.4 * win(D.t - D.thumpAt, 0, 0.25);
    for (const g of D.heart) g.m.emissiveIntensity = g.k * (0.4 + 1.1 * beat + 0.6 * h);
    const jo = Math.min(1, Math.max(0, C.jaw) / 25);
    for (const g of D.throat) g.m.emissiveIntensity = g.k * (0.45 + 0.35 * br + 1.6 * jo + 0.8 * h + 1.5 * p.flame);
    for (const g of D.mouth) g.m.emissiveIntensity = g.k * (0.5 + 1.4 * jo + 0.6 * h + 1.2 * p.flame);
    for (const g of D.eyes) g.m.emissiveIntensity = g.k * p.eye * (S.eyeK || 1);
    // 불티·불꽃·연기
    if (fx) {
      const live = st.vis !== false && head[0].visible, calm = 1 - ads;
      if (!live) { D.lastShot = st.shot || 0; return; }
      if ((st.shot || 0) !== D.lastShot) { D.lastShot = st.shot || 0; burst(1 - 0.45 * ads); }
      if (p.flame > 0) { D.flAcc += dt * (S.blast ? 210 : 150) * p.flame * (0.5 + 0.5 * S.fxk); while (D.flAcc > 1) { D.flAcc -= 1; if (S.blast) blast(0.7 + 0.25 * p.flame, p.fire || 1); else flame(0.8 + 0.6 * p.flame); } }
      D.emAcc += dt * (1.1 + 5 * h) * calm; while (D.emAcc > 1) { D.emAcc -= 1; seamEmber(); }
      if (fire > 0.3) D.smokeT = 1.6; else D.smokeT = Math.max(0, D.smokeT - dt);
      if (fire < 0.08 && D.smokeT > 0 && h > 0.08) { D.smAcc += dt * 14 * Math.min(1, h * 1.6) * calm; while (D.smAcc > 1) { D.smAcc -= 1; smoke(Math.random() < 0.45); } }
    } else D.lastShot = st.shot || 0;
  }
  return { tick, roar() { D.showT = 0; D.showSound = true; D.done = new Set(); }, get head() { return head; } };
}
