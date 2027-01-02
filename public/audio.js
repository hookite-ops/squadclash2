// SQUAD CLASH — 소리. 총소리·장전·발소리·탄착·폭발·칼은 실제 녹음(CC0)을 겹쳐 다듬어 구운 파일 (public/sounds/base, 만드는 곳 tools/sfx, 출처는 public/sounds/CREDITS.md).
// 파일을 받기 전에는 거르개를 겹쳐 그 자리에서 만든 소리를 내고, 끝내 못 받으면 sfxbank.js 로 계산해 둔 소리를 쓴다. 같은 소리도 몇 가지를 번갈아, 높이를 조금씩 바꿔 튼다. 멀수록 먹먹하고 늦게 들린다.
import { WEAPONS } from './shared.js';
import * as SB from './sfxbank.js';

let AC = null, master = null, comp = null, rev = null, noiseBuf = null;
let volume = 0.8, lastShotAt = 0, shotBurst = 0;
// 구운 소리의 세기: 예전 소리와 같은 호출에서 비슷한 크기(총소리는 조금 더 크게)가 되도록 오프라인 렌더링으로 맞춤
const FARK = 1, SUPK = 2.25, WHIZK = 1.75, BOOMK = 1.3, TICKK = 0.24, SWISHK = 0.25;
const STEPK = { 0: 2.4, 1: 1.45, 2: 1.6, 5: 1.75, 6: 1.8 }, IMPK = { 0: 0.65, 1: 0.35, 2: 0.23, 3: 0.3, 4: 0.3, 5: 0.45 }, RELOADK = { out: 0.38, in: 0.15, rack: 0.27 };
const R = Math.random;
const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);

export const audioOn = () => !!AC;
export function setVolume(v) { volume = clamp(v, 0, 1); if (master) master.gain.value = volume; }
export function initAudio() {
  try {
    if (!AC) {
      AC = new (window.AudioContext || window.webkitAudioContext)();
      master = AC.createGain(); master.gain.value = volume;
      comp = AC.createDynamicsCompressor(); comp.threshold.value = -8; comp.knee.value = 12; comp.ratio.value = 2.5; comp.attack.value = 0.006; comp.release.value = 0.18; // 여러 소리가 겹쳐도 찢어지지 않게 눌러 줌
      const cap = AC.createDynamicsCompressor(), cg = AC.createGain(); cap.threshold.value = -6; cap.knee.value = 3; cap.ratio.value = 20; cap.attack.value = 0.001; cap.release.value = 0.08; cg.gain.value = 0.72; // 마지막 안전장치: 총소리 여러 개가 겹친 꼭대기가 찢어지지 않게
      master.connect(comp).connect(cap).connect(cg).connect(AC.destination);
      const sr = AC.sampleRate;
      noiseBuf = AC.createBuffer(1, sr * 1.5, sr);
      const d = noiseBuf.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = R() * 2 - 1;
      // 잔향: 점점 잦아들고 먹먹해지는 잡음 (탁 트인 곳에서 메아리치는 느낌)
      const len = Math.floor(sr * 1.7), ir = AC.createBuffer(2, len, sr);
      for (let c = 0; c < 2; c++) { const ch = ir.getChannelData(c); let lp = 0; for (let i = 0; i < len; i++) { const t = i / len, k = 0.1 + 0.75 * t; lp += ((R() * 2 - 1) - lp) * (1 - k); ch[i] = lp * Math.pow(1 - t, 2.6) * (i < sr * 0.012 ? i / (sr * 0.012) : 1); } }
      rev = AC.createConvolver(); rev.buffer = ir;
      const rg = AC.createGain(); rg.gain.value = 0.9; rev.connect(rg).connect(master);
    }
    if (AC.state === 'suspended') AC.resume();
    loadSamples();
    bake('ir'); loadBase();
    for (const f of skWant.splice(0)) clipFile(f);
  } catch { AC = null; }
}
// 파일로 둔 효과음 (public/sounds/skin_*.wav — 요원 스킨·알림). 처음 소리를 켤 때 한 번 불러 둠
const SAMPLES = {}, SAMPLE_NAMES = ['equip', 'shot', 'kill', 'ultimate', 'hit', 'ui'];
let samplesAsked = false;
function loadSamples() {
  if (samplesAsked || !AC) return;
  samplesAsked = true;
  for (const n of SAMPLE_NAMES) fetch(`./sounds/skin_${n}.wav`).then((r) => r.arrayBuffer()).then((b) => AC.decodeAudioData(b)).then((buf) => { SAMPLES[n] = buf; }).catch(() => {});
}
export function sfxSample(name, vol = 1, pan = 0, rate = 1, delay = 0) {
  if (!AC || !SAMPLES[name] || volume <= 0) return;
  const s = AC.createBufferSource(), g = out(pan, 0.12);
  s.buffer = SAMPLES[name]; s.playbackRate.value = rate; g.gain.value = vol;
  s.connect(g); s.start(AC.currentTime + delay);
}
// 소리 하나가 나가는 길: 좌우 방향(pan)과 잔향으로 보내는 양(send)
function out(pan, send = 0) {
  const g = AC.createGain();
  if (pan && AC.createStereoPanner) { const p = AC.createStereoPanner(); p.pan.value = clamp(pan, -1, 1); g.connect(p).connect(master); } else g.connect(master);
  if (send > 0 && rev) { const s = AC.createGain(); s.gain.value = send; g.connect(s).connect(rev); }
  return g;
}
// ───────────── 계산으로 만든 소리 창고 (공간 울림 ir 은 늘, 나머지는 녹음 파일을 못 받았을 때만) ─────────────
// shot 가까운 총소리(좌우) · far 먼 총소리 · sup 소음기 · step 발소리(바닥마다) · imp 탄착(재질마다) · reload 장전 단계 · tick 적중음 · whiz · swish · boom
let BANK = null;
function toBuf(chs, rate) { const b = AC.createBuffer(chs.length, chs[0].length, rate); chs.forEach((c, i) => b.getChannelData(i).set(c)); return b; }
function bake(only) { // only 'ir': 울림만
  if (!AC || (!only && BANK)) return;
  const sr = AC.sampleRate, B = only ? null : (BANK = { shot: {}, far: {}, sup: {}, step: {}, imp: {}, reload: {}, tick: {}, whiz: [], swish: [], boom: [] });
  const put = (m) => {
    const buf = toBuf(m.chs, m.half ? sr / 2 : sr);
    if (m.where === 'ir') { if (rev) rev.buffer = buf; return; }
    if (m.where === 'top') B[m.key].push(buf); else (B[m.where][m.key] || (B[m.where][m.key] = [])).push(buf);
  };
  const want = (j) => (j.where === 'ir') === !!only;
  // 워커를 못 쓰면 화면 줄기에서 조금씩 나눠 굽기
  const local = () => {
    if (B) for (const k of Object.keys(B)) B[k] = Array.isArray(B[k]) ? [] : {};
    const jobs = SB.bakeList().filter(want);
    let i = 0;
    const step = () => { const t0 = performance.now(); while (i < jobs.length && performance.now() - t0 < 7) { try { put({ ...jobs[i], chs: SB.runJob(jobs[i], sr) }); } catch {} i++; } if (i < jobs.length) setTimeout(step, 4); };
    setTimeout(step, 0);
  };
  try {
    const w = new Worker(new URL('./sfxworker.js', import.meta.url), { type: 'module' });
    let over = false;
    w.onmessage = (e) => { if (e.data.done) { over = true; w.terminate(); } else { try { put(e.data); } catch {} } };
    w.onerror = () => { if (over) return; over = true; w.terminate(); local(); };
    w.postMessage({ sr, only });
  } catch { local(); }
}
const pick = (arr) => (arr && arr.length ? arr[(Math.random() * arr.length) | 0] : null);
// 구운 소리 하나 틀기: lp 먹먹하게(0 이면 그대로) · send 잔향 · rate 높이(빠르기)
function play(buf, vol, pan = 0, delay = 0, lp = 0, send = 0, rate = 1) {
  const s = AC.createBufferSource(), g = out(pan, send);
  if (pan && buf.numberOfChannels > 1) vol /= Math.sqrt(1 + Math.sin(Math.min(1, Math.abs(pan)) * Math.PI / 2)); // 좌우가 같은 소리를 한쪽으로 몰면 커지는 만큼 줄임
  s.buffer = buf; s.playbackRate.value = rate; g.gain.value = vol;
  if (lp > 0 && lp < 16000) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; f.Q.value = 0.5; s.connect(f).connect(g); } else s.connect(g);
  s.start(AC.currentTime + delay);
  return g;
}
// 잡음 한 줄기: type 거르개로 f0 → f1 을 훑으며 dur 초 동안 잦아듦
function noise(t, dur, type, f0, f1, q, peak, dst, attack = 0.002) {
  if (peak < 0.0008) return;
  const src = AC.createBufferSource(); src.buffer = noiseBuf;
  const f = AC.createBiquadFilter(); f.type = type; f.Q.value = q;
  f.frequency.setValueAtTime(Math.max(30, f0), t); if (f1 !== f0) f.frequency.exponentialRampToValueAtTime(Math.max(30, f1), t + dur);
  const g = AC.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + attack); g.gain.exponentialRampToValueAtTime(peak * 0.012, t + attack + dur); g.gain.linearRampToValueAtTime(0, t + attack + dur + 0.015);
  src.connect(f).connect(g).connect(dst); src.start(t, R() * 1.2); src.stop(t + attack + dur + 0.03);
}
// 떨림 한 줄기: f0 → f1 로 미끄러지며 잦아듦
function tone(t, dur, type, f0, f1, peak, dst, attack = 0.003) {
  if (peak < 0.0008) return;
  const o = AC.createOscillator(), g = AC.createGain();
  o.type = type; o.frequency.setValueAtTime(f0, t); if (f1 !== f0) o.frequency.exponentialRampToValueAtTime(Math.max(20, f1), t + dur);
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + attack); g.gain.exponentialRampToValueAtTime(peak * 0.012, t + attack + dur); g.gain.linearRampToValueAtTime(0, t + attack + dur + 0.015);
  o.connect(g).connect(dst); o.start(t); o.stop(t + attack + dur + 0.03);
}

// ───────────── 구워 둔 소리 파일 (public/sounds) ─────────────
// 기본 소리 base/<총>: 발사 세 가지 · base/world: 먼 총소리·발소리·탄착·폭발·스침 · base/self: 장전·꺼내기·소음기·칼·명중. 처음 소리를 켤 때 모두 받아 두고 버리지 않음
// 스킨 skins/<세트>: 장전·꺼내기·살펴보기·명중·처치·칼 / skins/<세트>_<총>: 발사 세 가지. 그 스킨을 들 때 받아서 풀고, 오래 안 쓴 것부터 버린다 (휴대폰 메모리)
// index.json: 이름 → [시작, 길이, 크기, (꺼내기만) 쇠가 닿는 순간]. 파일 맨 앞 0.05초의 '딱' 으로 기기마다 다른 mp3 앞 공백을 맞춤
const SKB = new Map(), SKMAX = (matchMedia('(pointer: coarse)').matches ? 32 : 80) * 1e6, skWant = [], IDX = {}, idxP = {}, failAt = {};
const getIndex = (d) => idxP[d] || (idxP[d] = fetch(`./sounds/${d}/index.json`).then((r) => { if (!r.ok) throw 0; return r.json(); }).then((j) => (IDX[d] = j)).catch((e) => { idxP[d] = null; throw e; }));
function clipFile(f) { // 받아 둔 파일(없으면 받기 시작하고 null)
  let e = SKB.get(f);
  if (e) { SKB.delete(f); SKB.set(f, e); return e.buf ? e : null; } // 방금 쓴 것을 맨 뒤로
  if (!AC) { if (!skWant.includes(f)) skWant.push(f); return null; }
  if (performance.now() - (failAt[f] || -1e9) < 5000) return null; // 방금 못 받은 것은 조금 뒤에 다시
  SKB.set(f, (e = { buf: null, t0: 0, size: 0 }));
  e.p = Promise.all([getIndex(f.split('/')[0]), fetch(`./sounds/${f}.mp3`).then((r) => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then((b) => AC.decodeAudioData(b))]).then(([, buf]) => {
    const d = buf.getChannelData(0), n = Math.floor(buf.sampleRate * 0.12); let k = 0; for (let i = 0; i < n; i++) if (Math.abs(d[i]) > Math.abs(d[k])) k = i;
    e.t0 = k / buf.sampleRate - 0.05; e.size = f.startsWith('base/') ? 0 : buf.length * buf.numberOfChannels * 4; e.buf = buf; // 기본 소리는 한도에 넣지 않음
    let sum = 0; for (const q of SKB.values()) sum += q.size;
    for (const [name, q] of SKB) { if (sum <= SKMAX) break; if (q !== e && q.size) { sum -= q.size; SKB.delete(name); } }
    return true;
  }).catch(() => { SKB.delete(f); failAt[f] = performance.now(); return false; });
  return null;
}
// 기본 소리 받기: 손에서 나는 소리 → 자주 쓰는 총 → 나머지, 한 번에 둘씩. 못 받으면 계산으로 만든 소리로 대신하고, 다음에 그 소리를 낼 때 다시 받아 봄
let baseAsked = false, baseDone = false;
export const soundsReady = () => baseDone;
function loadBase() {
  if (baseAsked) return; baseAsked = true;
  const L = [...new Set(['self', 'hx9', 'world', 'titan', 'whisper', 'nightfall', ...WEAPONS.filter((w) => !w.melee).map((w) => w.vm2)])];
  const line = async () => { while (L.length) { const f = 'base/' + L.shift(); clipFile(f); if (!(await (SKB.get(f) || {}).p)) bake(); } };
  Promise.all([line(), line()]).then(() => { baseDone = true; });
}
const lastN = {}, alt = (k, n) => (lastN[k] = ((lastN[k] ?? R() * n | 0) + 1 + (n > 2 ? R() * (n - 1) | 0 : 0)) % n); // 여러 벌 가운데 방금 튼 것 말고 하나
function clip(file, what) { // 소리 한 토막
  const e = clipFile(file); if (!e) return null;
  const [d, name] = file.split('/'), [id, gun] = name.split('_'), q = IDX[d], c = d === 'base' ? (q[name] || 0)[what] : (q[id] || 0) && (q[id][gun || '*'] || 0)[what];
  return c ? { buf: e.buf, at: e.t0 + c[0], len: c[1], gain: c[2], hit: c[3] || 0 } : null;
}
const baseClip = (file, what) => clip('base/' + file, what), skinClip = (file, what) => clip('skins/' + file, what);
// 이 스킨의 소리를 미리 받아 둠. 다 되면 끝나는 약속을 돌려줌 (gun 이 없거나 칼이면 세트 소리만)
export function skinSound(id, gun) { return Promise.all([id, gun && gun !== 'razor' ? `${id}_${gun}` : 0].filter(Boolean).map((f) => { clipFile('skins/' + f); return (SKB.get('skins/' + f) || {}).p; })); }
function playClip(c, vol, { pan = 0, delay = 0, rate = 1, lp = 0, send = 0, skip = 0 } = {}) {
  const s = AC.createBufferSource(), g = out(pan, send), t = AC.currentTime + delay;
  s.buffer = c.buf; s.playbackRate.value = rate; vol *= c.gain; if (pan) vol /= Math.sqrt(1 + Math.sin(Math.min(1, Math.abs(pan)) * Math.PI / 2));
  if (skip > 0) { g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + 0.012); } else g.gain.value = vol;
  if (lp > 0 && lp < 16000) { const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = lp; f.Q.value = 0.5; s.connect(f).connect(g); } else s.connect(g);
  s.start(t, c.at + skip, Math.max(0.02, c.len - skip)); return g;
}
// 세트 소리 틀기. what: tick out in rack pull shut shell · hit head · draw insp kill · sw cut. 아직 못 받았으면 false (부르는 쪽이 원래 소리를 냄)
// land: 꺼내기에서 쇠가 닿아야 하는 때(초) — 동작의 '철컥' 과 맞춤
const TWO = { tick: 1, out: 1, in: 1, rack: 1, pull: 1, shut: 1, shell: 1, sw: 1 };
export function sfxSkin(id, what, vol = 1, { pan = 0, land = -1, delay = 0 } = {}) {
  if (!AC || !id) return false;
  const c = skinClip(id, TWO[what] ? what + alt(id + what, 2) : what); if (!c) return false;
  if (vol < 0.02) return true;
  let skip = 0; if (land >= 0) { const d = land - c.hit; if (d >= 0) delay += d; else skip = -d; }
  playClip(c, vol, { pan, delay, skip, rate: TWO[what] ? 0.97 + R() * 0.06 : 1 });
  return true;
}

// ───────────── 총소리 ─────────────
// crack 머리의 세기 · body [시작, 끝 주파수, 길이] · thump [시작, 끝, 길이] · tail 잔향
const SHOT = {
  side: { crack: 0.5, body: [1500, 520, 0.14], thump: [230, 62, 0.11], tail: 0.2 },
  smg: { crack: 0.45, body: [1800, 620, 0.12], thump: [210, 60, 0.09], tail: 0.18 },
  ar: { crack: 0.6, body: [1250, 380, 0.19], thump: [172, 48, 0.15], tail: 0.3 },
  sg: { crack: 0.5, body: [820, 200, 0.36], thump: [128, 38, 0.3], tail: 0.45 },
  sr: { crack: 0.85, body: [920, 210, 0.46], thump: [118, 33, 0.4], tail: 0.65 },
  mg: { crack: 0.55, body: [1050, 320, 0.2], thump: [150, 44, 0.16], tail: 0.32 },
};
// 구운 총소리의 종류: 권총 · 매그넘 · 기관단총 · 소총 · 지정사수 · 기관총 · 산탄총 · 저격총 · 대물 저격총
const shotCat = (W) => W.snd || (W.pellets > 1 ? 'sg' : SB.GUN[W.cat] ? W.cat : 'ar'); // 무기표의 snd (총소리 종류)
const SUPG = { side: 'side', mag: 'side', smg: 'smg', sr: 'sr', hsr: 'sr' }; // 소음기 소리 묶음
const SHOTK = { side: 1.54, mag: 1.89, smg: 1.56, ar: 1.42, dmr: 1.39, mg: 1.47, sg: 1.74, sr: 1.58, hsr: 1.75 }; // 종류별 세기
const wRate = (wi) => 1 + (((wi * 37) % 9) - 4) * 0.012; // 총마다 높이가 조금씩 달라 같은 종류라도 구별됨
const lastVoice = {};
// far 0~1: 멀수록 먹먹함. delay: 소리가 늦게 닿는 시간(초). quiet: 소음기
export function sfxShot(wi, vol, pan = 0, far = 0, delay = 0, quiet = false, skin = '') { // skin: 스킨 세트 이름 (세트마다 다른 총소리)
  const W = WEAPONS[wi];
  if (!AC || !W) return;
  if (W.melee) { const own = skin && sfxSkin(skin, 'sw', vol, { pan }), q = baseClip('self', 'swish' + alt('swish', 4)); if (q) { playClip(q, vol * (own ? 0.6 : 1), { pan, rate: 0.95 + R() * 0.1 }); return; } if (own) return; const b = BANK && pick(BANK.swish); if (b) play(b, vol * SWISHK, pan, 0, 0, 0, 0.9 + R() * 0.25); else noise(AC.currentTime, 0.09, 'bandpass', 2600, 900, 0.8, vol * 0.5, out(pan), 0.012); return; } // 칼 휘두르는 소리
  quiet = quiet || !!W.quiet;
  if (quiet) vol *= 0.42;
  if (vol < 0.02) return;
  const now = AC.currentTime;
  if (now - lastShotAt < 0.03) { if (++shotBurst > 3 && far > 0.2) return; } else shotBurst = 0; // 한꺼번에 너무 많이 겹치면 먼 소리는 건너뜀
  lastShotAt = now;
  const c = shotCat(W), useFar = !quiet && far > 0.5, muf = quiet && !W.quiet, n = alt('s' + wi, 3); // muf: 소음기 파츠를 단 총
  const sc = skin && !useFar ? skinClip(`${skin}_${W.vm2}`, 's' + n) : null, rc = useFar ? baseClip('world', 'far_' + W.vm2) : muf ? baseClip('self', `sup_${SUPG[c] || 'ar'}${alt('sup', 2)}`) : sc ? null : baseClip(W.vm2, 's' + n);
  const main = muf ? rc : sc || rc, buf = !main && BANK && pick(quiet ? BANK.sup[SUPG[c] || 'ar'] : useFar ? BANK.far[c] : BANK.shot[c]);
  if (main || buf) {
    const k = quiet ? SUPK : (SHOTK[c] || 1.5) * (useFar ? FARK : 1), lp = far > 0.03 && !(main && useFar) ? 700 + 17000 * Math.pow(1 - far, 2.4) : main && useFar ? 1400 + 9000 * (1 - far) : 0; // 먼 총소리 녹음은 이미 먹먹하므로 덜 깎음
    const send = quiet ? 0.03 : 0.02 + far * 0.06, g = main ? playClip(main, vol * k, { pan, delay, lp, send, rate: 0.98 + R() * 0.04 }) : play(buf, vol * k, pan, delay, lp, send, wRate(wi) * (0.97 + R() * 0.06));
    if (sc && muf) playClip(sc, vol * 0.6, { pan, delay, lp: lp ? Math.min(lp, 2400) : 2400, rate: 0.98 + R() * 0.04 }); // 소음기: 세트 소리가 먹먹하게 밑에 깔림
    // 연사: 같은 총의 앞 발 잔향은 줄여서 뭉개지지 않게 (마지막 발의 잔향만 길게 남음)
    const who = wi + (far === 0 && pan === 0 ? 'me' : 'o'), lv = lastVoice[who]; // 내 총과 남의 총은 따로
    if (lv && now - lv.t < 0.6) { lv.g.gain.cancelScheduledValues(now); lv.g.gain.setTargetAtTime(lv.v * 0.3, now + delay + 0.012, 0.03); }
    lastVoice[who] = { g, v: vol * k * (main ? main.gain : 1), t: now };
    return;
  }
  vol *= 2.3;
  const S = SHOT[W.pellets > 1 ? 'sg' : W.snd === 'mag' ? 'sr' : W.cat] || SHOT.ar, t = now + delay, p = 0.94 + R() * 0.12; // 쏠 때마다 높낮이가 조금씩 다름
  const dst = out(pan, quiet ? 0.04 : S.tail * (0.5 + far * 1.3));
  if (quiet) { // 소음기: 짧고 낮은 '픽'
    noise(t, 0.09, 'bandpass', 1500 * p, 600, 1.1, vol * 1.3, dst); tone(t, 0.08, 'triangle', 150 * p, 60, vol * 0.6, dst);
    return;
  }
  const near = 1 - far, lpK = 1 - 0.86 * far, len = 1 + far * 0.6;
  noise(t, 0.03, 'highpass', 2600, 2600, 0.7, vol * S.crack * near * near, dst, 0.0006);                       // 머리: '탁'
  noise(t, S.body[2] * len, 'lowpass', S.body[0] * 3.2 * p * lpK + 300, S.body[1] * lpK + 120, 0.8, vol * 0.75, dst, 0.001); // 몸통
  if (far < 0.7) noise(t, S.body[2] * 0.6, 'bandpass', S.body[0] * p, S.body[1], 1.1, vol * 0.4 * near, dst, 0.001);
  tone(t, S.thump[2] * len, 'triangle', S.thump[0] * p, S.thump[1], vol * 0.62, dst, 0.001);                    // 낮게 치는 울림
}
export function sfxBoom(vol = 0.9, dur = 1.8, pan = 0) {
  if (!AC || vol < 0.02) return;
  const q = baseClip('world', 'boom' + alt('boom', 2)), b = !q && BANK && pick(BANK.boom), rate = 1 + Math.max(0, 1.8 - dur) * 0.12 + (R() - 0.5) * 0.06, lp = dur < 1 ? 5000 : 0;
  if (q || b) { // 작은 폭발(dur 이 짧음)은 조금 높고 일찍 잦아듦
    const g = q ? playClip(q, vol, { pan, lp, send: 0.08, rate }) : play(b, vol * BOOMK, pan, 0, lp, 0.3, rate);
    if (dur < 1.6) g.gain.setTargetAtTime(0, AC.currentTime + dur * 0.7, dur * 0.35);
    return;
  }
  vol *= 1.5;
  const t = AC.currentTime, dst = out(pan, 0.55);
  noise(t, 0.05, 'highpass', 1400, 1400, 0.7, vol * 0.55, dst, 0.0006);
  noise(t, dur * 0.75, 'lowpass', 1500, 70, 0.8, vol * 0.95, dst, 0.002);
  tone(t, Math.min(0.9, dur * 0.6), 'sine', 88, 27, vol * 0.95, dst, 0.002);
  for (let i = 0; i < 7; i++) noise(t + 0.08 + R() * dur * 0.4, 0.02 + R() * 0.03, 'bandpass', 1800 + R() * 2600, 1200, 2, vol * (0.1 + R() * 0.12), dst, 0.001); // 파편 떨어지는 소리
}
// 발소리·부딪는 소리. surf: 0 돌·콘크리트 · 1 쇠 · 2 나무 · 5 흙·모래·풀 · 6 자갈
export function sfxStep(vol, pan = 0, surf = 0) {
  if (!AC || vol < 0.012) return;
  const q = baseClip('world', `step${STEPK[surf] ? surf : 0}_${alt('step' + surf, 5)}`); if (q) { playClip(q, vol, { pan, rate: 0.94 + R() * 0.12 }); return; }
  const b = BANK && pick(BANK.step[surf] || BANK.step[0]);
  if (b) { play(b, vol * (STEPK[surf] || STEPK[0]), pan, 0, 0, 0.015, 0.9 + R() * 0.18); return; }
  vol *= 4.5;
  const t = AC.currentTime, dst = out(pan);
  if (surf === 1) { noise(t, 0.05, 'bandpass', 2400, 1700, 1.5, vol * 0.7, dst); tone(t, 0.2, 'sine', 600 + R() * 220, 560, vol * 0.16, dst); tone(t, 0.14, 'sine', 1150 + R() * 320, 1080, vol * 0.07, dst); }
  else if (surf === 2) { noise(t, 0.11, 'bandpass', 330 + R() * 90, 250, 3.5, vol * 1.6, dst); noise(t, 0.03, 'highpass', 1800, 1800, 0.7, vol * 0.25, dst); }
  else if (surf === 5) noise(t, 0.14, 'bandpass', 720 + R() * 300, 420, 0.9, vol * 1.0, dst, 0.012);
  else if (surf === 6) { noise(t, 0.12, 'bandpass', 2500 + R() * 900, 1500, 1.2, vol * 0.7, dst, 0.004); noise(t + 0.028, 0.08, 'bandpass', 3300, 2000, 1.5, vol * 0.4, dst); }
  else { noise(t, 0.06, 'bandpass', 1500 + R() * 500, 900, 1.3, vol * 0.8, dst); noise(t, 0.1, 'lowpass', 270, 120, 0.7, vol * 1.1, dst); }
}
export function sfxSplash(vol) {
  if (!AC || vol < 0.015) return;
  const t = AC.currentTime, dst = out(0);
  noise(t, 0.22, 'bandpass', 900 + R() * 500, 600, 0.7, vol, dst, 0.01); noise(t + 0.03, 0.12, 'highpass', 3000, 3000, 0.7, vol * 0.3, dst, 0.01);
}
// 예전부터 쓰던 단순한 '삐' 소리 (알림음 등)
export function sfxTone(freq, dur, vol, type = 'sine', to = freq) {
  if (!AC) return;
  tone(AC.currentTime, dur, type, freq, to, vol, master, 0.004);
}
// 총알이 맞은 자리. k: 0 돌 · 1 쇠 · 2 나무 · 3 천 · 4 유리 · 5 땅
export function sfxImpact(k, vol, pan) {
  if (!AC || vol < 0.02) return;
  const q = baseClip('world', `imp${IMPK[k] ? k : 0}_${alt('imp' + k, 4)}`); if (q) { playClip(q, vol, { pan, send: 0.03, rate: 0.93 + R() * 0.14 }); return; }
  const b = BANK && pick(BANK.imp[k] || BANK.imp[0]);
  if (b) { play(b, vol * (IMPK[k] || IMPK[0]), pan, 0, 0, 0.05, 0.9 + R() * 0.2); return; }
  vol *= 1.8;
  const t = AC.currentTime, dst = out(pan, 0.05);
  if (k === 1) { noise(t, 0.02, 'highpass', 3000, 3000, 0.7, vol * 0.3, dst, 0.0006); const f = 1900 + R() * 2600; tone(t, 0.16, 'sine', f, f * 0.96, vol * 0.11, dst, 0.001); tone(t, 0.1, 'sine', f * 1.52, f * 1.5, vol * 0.05, dst, 0.001); }
  else if (k === 4) { for (let i = 0; i < 4; i++) tone(t + i * 0.018 + R() * 0.01, 0.07, 'sine', 3800 + R() * 3600, 3000, vol * 0.07, dst, 0.001); noise(t, 0.04, 'highpass', 5000, 5000, 0.7, vol * 0.18, dst, 0.001); }
  else if (k === 2) { noise(t, 0.06, 'bandpass', 380 + R() * 140, 240, 3, vol * 0.55, dst, 0.001); noise(t, 0.02, 'highpass', 2200, 2200, 0.7, vol * 0.2, dst, 0.001); }
  else if (k === 3) noise(t, 0.06, 'bandpass', 900, 500, 0.8, vol * 0.2, dst, 0.004);
  else if (k === 5) noise(t, 0.08, 'lowpass', 900, 200, 0.8, vol * 0.4, dst, 0.002);
  else { noise(t, 0.03, 'bandpass', 2400 + R() * 1200, 1200, 1.2, vol * 0.4, dst, 0.0008); noise(t, 0.06, 'lowpass', 500, 180, 0.8, vol * 0.3, dst, 0.001); }
}
export function sfxWhiz(vol, pan) { // 총알이 귀 옆을 스침
  if (!AC) return;
  const q = baseClip('world', 'whiz' + alt('whiz', 4)); if (q) { playClip(q, vol, { pan, rate: 0.9 + R() * 0.2 }); return; }
  const b = BANK && pick(BANK.whiz);
  if (b) { play(b, vol * WHIZK, pan, 0, 0, 0, 0.88 + R() * 0.24); return; }
  const t = AC.currentTime, dst = out(pan);
  noise(t, 0.16, 'bandpass', 4200 + R() * 1500, 900, 2.2, vol * 3, dst, 0.008); noise(t, 0.02, 'highpass', 3500, 3500, 0.7, vol * 1.4, dst, 0.0006);
}
// 손에서 나는 기계 소리. stage: tick 딸깍 · out 탄창 빼기 · in 끼우기 · rack 당겼다 놓기 · pull 당김 · shut 닫힘 · shell 낱발. wi: 무기 (갈래마다 다른 소리)
const FAM = { side: 'pistol', mag: 'rev', smg: 'smg', ar: 'rifle', dmr: 'rifle', mg: 'mg', sg: 'shotgun', sr: 'sniper', hsr: 'sniper' }, famOf = (wi) => FAM[shotCat(WEAPONS[wi] || WEAPONS[1])] || 'rifle';
export function sfxReload(stage, vol = 1, wi = 13) {
  if (!AC) return;
  const q = baseClip('self', famOf(wi) + '_' + stage + ('out in shell'.includes(stage) ? alt('m' + stage, 2) : 0)); if (q) { playClip(q, vol, { send: 0.02, rate: 0.97 + R() * 0.06 }); return; }
  stage = { tick: 'out', pull: 'rack', shut: 'in', shell: 'in' }[stage] || stage; vol *= 0.85;
  const b = BANK && pick(BANK.reload[stage]);
  if (b) { play(b, vol * (RELOADK[stage] || 0.2), 0, 0, 0, 0.03, 0.95 + R() * 0.1); return; }
  vol *= 2.6;
  const t = AC.currentTime, dst = out(0);
  if (stage === 'out') { noise(t, 0.012, 'highpass', 3200, 3200, 0.7, 0.12 * vol, dst, 0.0006); noise(t + 0.02, 0.1, 'bandpass', 1900, 800, 1.4, 0.07 * vol, dst, 0.01); }
  else if (stage === 'in') { noise(t, 0.03, 'bandpass', 1300, 900, 2.2, 0.16 * vol, dst, 0.0008); noise(t, 0.05, 'lowpass', 340, 160, 0.8, 0.14 * vol, dst, 0.001); noise(t + 0.055, 0.012, 'highpass', 3000, 3000, 0.7, 0.09 * vol, dst, 0.0006); }
  else { noise(t, 0.016, 'highpass', 2800, 2800, 0.7, 0.13 * vol, dst, 0.0006); tone(t, 0.07, 'sine', 940, 900, 0.03 * vol, dst, 0.001); noise(t + 0.085, 0.022, 'bandpass', 1700, 1100, 2, 0.17 * vol, dst, 0.0006); noise(t + 0.085, 0.04, 'lowpass', 300, 150, 0.8, 0.1 * vol, dst, 0.001); }
}
// 꺼내는 소리. land: 쇠가 닿아야 하는 때(초). 아직 못 받았으면 false
export function sfxEquip(wi, vol = 1, land = -1) {
  const q = AC && baseClip('self', (WEAPONS[wi] && WEAPONS[wi].melee ? 'knife' : famOf(wi)) + '_equip'); if (!q) return false;
  const d = land >= 0 ? land - q.hit : 0; playClip(q, vol, { delay: Math.max(0, d), skip: Math.max(0, -d), rate: 0.98 + R() * 0.04 }); return true;
}
export function sfxSlash(vol = 1, pan = 0) { const q = AC && baseClip('self', 'slash' + alt('slash', 2)); if (q) playClip(q, vol, { pan, rate: 0.95 + R() * 0.1 }); }
// 알림·조작 소리
const UIK = { click: 2.6, hit: 3.6, head: 2.8, equip: 2.6, hurt: 2.6, error: 2, beat: 1.6, pickup: 2, buy: 2, radio: 2.2 }; // 종류별 세기 보정
export function sfxUI(k, vol = 1) {
  if (!AC) return;
  vol *= UIK[k] || 1.4;
  const q = baseClip('self', k === 'equip' ? 'pistol_equip' : k); if (q) { playClip(q, k === 'equip' ? vol * 0.4 : vol, { send: 0.02 }); return; } // hit · head · kill · multi · equip
  const t = AC.currentTime, d = out(0, 0.08), n = (dt, f, len, v, type = 'sine', to = f) => tone(t + dt, len, type, f, to, v * vol, d, 0.004);
  if (k === 'click') { n(0, 760, 0.045, 0.06, 'sine', 620); }
  else if (k === 'buy') { n(0, 880, 0.07, 0.08, 'triangle'); n(0.07, 1320, 0.14, 0.08, 'triangle'); }
  else if (k === 'error') { n(0, 190, 0.16, 0.09, 'square', 150); }
  else if (k === 'equip') { noise(t, 0.09, 'bandpass', 1400, 2600, 1, 0.07 * vol, d, 0.02); noise(t + 0.09, 0.03, 'bandpass', 900, 700, 2, 0.11 * vol, d, 0.001); }
  else if ((k === 'hit' || k === 'head') && BANK && BANK.tick[k]) play(BANK.tick[k][0], vol * TICKK * (k === 'head' ? 0.69 : 1), 0, 0, 0, 0.05);
  else if (k === 'hit') { n(0, 1250, 0.05, 0.11, 'triangle', 1100); noise(t, 0.012, 'highpass', 4000, 4000, 0.7, 0.05 * vol, d, 0.0006); }
  else if (k === 'head') { n(0, 1900, 0.14, 0.12, 'sine', 1860); n(0, 2850, 0.1, 0.05); noise(t, 0.012, 'highpass', 5000, 5000, 0.7, 0.07 * vol, d, 0.0006); }
  else if (k === 'kill') { n(0, 660, 0.12, 0.12, 'triangle'); n(0.1, 990, 0.22, 0.13, 'triangle'); }
  else if (k === 'multi') { n(0, 660, 0.1, 0.12, 'triangle'); n(0.09, 880, 0.1, 0.12, 'triangle'); n(0.18, 1320, 0.28, 0.14, 'triangle'); }
  else if (k === 'level') { [660, 880, 1100, 1320, 1760].forEach((f, i) => n(i * 0.07, f, 0.2, 0.1, 'triangle')); }
  else if (k === 'start') { n(0, 392, 0.16, 0.09, 'sawtooth'); n(0.02, 587, 0.2, 0.07, 'triangle'); n(0.16, 784, 0.34, 0.09, 'triangle'); }
  else if (k === 'win') { [523, 659, 784, 1047].forEach((f, i) => n(i * 0.12, f, 0.34, 0.11, 'triangle')); n(0.5, 1319, 0.6, 0.09, 'sine'); }
  else if (k === 'lose') { [440, 370, 311, 247].forEach((f, i) => n(i * 0.16, f, 0.36, 0.1, 'triangle')); }
  else if (k === 'pickup') { n(0, 620, 0.06, 0.09, 'triangle'); n(0.055, 930, 0.1, 0.09, 'triangle'); }
  else if (k === 'radio') { noise(t, 0.05, 'bandpass', 2200, 2200, 3, 0.05 * vol, d, 0.002); n(0.03, 1040, 0.07, 0.07, 'sine', 1240); }
  else if (k === 'hurt') { n(0, 170, 0.15, 0.2, 'sawtooth', 70); noise(t, 0.06, 'lowpass', 500, 160, 0.8, 0.16 * vol, d, 0.001); }
  else if (k === 'beat') { n(0, 58, 0.14, 0.22, 'sine', 40); n(0.17, 50, 0.12, 0.16, 'sine', 36); }
}

// ───────────── 배경음: 맵마다 바람·새소리·웅웅거림 ─────────────
const AMB = { // wind [거르개 주파수, 크기], hum 낮은 웅웅거림, birds 새소리 잦기(초), water 물결
  town: { wind: [520, 0.045], birds: 14 }, dock: { wind: [420, 0.04], hum: 0.012, water: 0.02 }, station: { wind: [380, 0.03], hum: 0.02 },
  castle: { wind: [460, 0.035], birds: 5 }, city: { wind: [300, 0.025], hum: 0.028 }, isle: { wind: [420, 0.05], birds: 7, water: 0.012 },
};
let amb = null;
export function setAmbient(kind) { // kind: 맵 분위기 이름, 끄려면 null
  if (!AC || (amb ? amb.kind : null) === (kind || null)) return;
  if (amb) { const a = amb; amb = null; a.g.gain.setTargetAtTime(0, AC.currentTime, 0.4); clearInterval(a.timer); setTimeout(() => { for (const n of a.nodes) { try { n.stop(); } catch {} } }, 1500); }
  const A = AMB[kind];
  if (!A) return;
  const g = AC.createGain(); g.gain.value = 0; g.gain.setTargetAtTime(1, AC.currentTime, 1.2); g.connect(master);
  const nodes = [], src = AC.createBufferSource(); src.buffer = noiseBuf; src.loop = true; nodes.push(src);
  const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = A.wind[0];
  const wg = AC.createGain(); wg.gain.value = A.wind[1];
  const lfo = AC.createOscillator(), lg = AC.createGain(); lfo.frequency.value = 0.11 + R() * 0.05; lg.gain.value = A.wind[1] * 0.5; lfo.connect(lg).connect(wg.gain); lfo.start(); nodes.push(lfo);
  src.connect(f).connect(wg).connect(g);
  if (A.water) { const f2 = AC.createBiquadFilter(); f2.type = 'bandpass'; f2.frequency.value = 520; f2.Q.value = 0.6; const g2 = AC.createGain(); g2.gain.value = A.water; const l2 = AC.createOscillator(), lg2 = AC.createGain(); l2.frequency.value = 0.23; lg2.gain.value = A.water * 0.8; l2.connect(lg2).connect(g2.gain); l2.start(); nodes.push(l2); src.connect(f2).connect(g2).connect(g); }
  if (A.hum) { const o = AC.createOscillator(), og = AC.createGain(); o.type = 'sine'; o.frequency.value = 55; og.gain.value = A.hum; o.connect(og).connect(g); o.start(); nodes.push(o); const o2 = AC.createOscillator(), og2 = AC.createGain(); o2.type = 'triangle'; o2.frequency.value = 110.6; og2.gain.value = A.hum * 0.3; o2.connect(og2).connect(g); o2.start(); nodes.push(o2); }
  src.start();
  const timer = A.birds ? setInterval(() => { if (!AC || AC.state !== 'running' || R() > 1.5 / A.birds) return; const t = AC.currentTime, d = out((R() - 0.5) * 1.6, 0.25), f0 = 2400 + R() * 1800, n = 2 + Math.floor(R() * 3); for (let i = 0; i < n; i++) tone(t + i * (0.09 + R() * 0.04), 0.06, 'sine', f0 * (1 + R() * 0.15), f0 * (1.25 + R() * 0.3), 0.012 + R() * 0.012, d, 0.01); }, 1500) : 0;
  amb = { kind, g, nodes, timer };
}
// 차 엔진 (sp < 0 이면 끔)
let engine = null;
export function engineSound(sp) {
  if (!AC) return;
  if (sp < 0) { if (engine) { engine.g.gain.setTargetAtTime(0, AC.currentTime, 0.1); const e = engine; engine = null; setTimeout(() => { try { e.o.stop(); e.o2.stop(); } catch {} }, 400); } return; }
  if (!engine) { const o = AC.createOscillator(), o2 = AC.createOscillator(), f = AC.createBiquadFilter(), g = AC.createGain(); o.type = 'sawtooth'; o2.type = 'square'; f.type = 'lowpass'; f.frequency.value = 420; g.gain.value = 0; o.connect(f); o2.connect(f); f.connect(g).connect(master); o.start(); o2.start(); engine = { o, o2, g, f }; }
  const t = AC.currentTime, hz = 42 + sp * 5.5;
  engine.o.frequency.setTargetAtTime(hz, t, 0.08); engine.o2.frequency.setTargetAtTime(hz * 0.502, t, 0.08); engine.g.gain.setTargetAtTime(0.04 + Math.min(0.045, sp * 0.003), t, 0.1); engine.f.frequency.setTargetAtTime(380 + sp * 30, t, 0.1);
}
