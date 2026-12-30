// 서버와 클라이언트가 함께 쓰는 맵·무기·판정 코드
import { MAPS, ARENA_MAPS, hmSample } from './maps.js';
export const ARENA = { ...MAPS[0].arena };
// 움직임 — 발로란트 수치: 칼을 든 달리기가 6.75 m/s, 무기를 들면 무기마다 정해진 배수(move)만큼 느려짐. 달리기(질주)·슬라이딩은 없음
// walk: Shift 걷기 배수(발소리 없음) · crouchK: 앉아서 걷기 · adsK: 정조준하고 걷기 · acc/brake: 가속·감속(m/s²) — 손을 떼면 brake, 반대 방향을 누르면 acc+brake 로 더 빨리 멈춤
// dead: 이 빠르기(최고 속도 대비) 아래면 움직임 때문에 탄이 퍼지지 않음 · tag/tagT: 총에 맞으면 잠깐 이 배수로 느려짐(발로란트의 태깅)
export const PLAYER = { r: 0.38, h: 1.75, eye: 1.6, eyeCrouch: 1.08, speed: 6.75, walk: 0.6, crouchK: 0.5, adsK: 0.76, acc: 38, brake: 52, airAcc: 7, dead: 0.275, tag: 0.275, tagT: 0.32, jump: 7.2, gravity: 19, step: 0.5 };

// 무기표 — 수치는 발로란트를 따름 (val: 대응하는 발로란트 무기)
// cat: 분류, slot: 드는 자리(melee 칼 / side 보조무기 / prim 주무기), vm: 1인칭 자세 종류, vm2: 무기고 19 모델(assets/vm/이름.glb), model: 파츠 자리 종류
// dr: 거리별 피해 [이 거리(m)까지, 머리, 몸, 다리] (산탄총은 한 알당) · rps: 초당 발사 수 (ars: 정조준) · spin: [처음 간격, 최고 간격] ms 쏠수록 빨라짐 (spinT 초 걸려 최고)
// ab: 정조준하면 점사 [발수, 발 사이 ms, 한 번 점사의 주기 ms] · eq: 꺼내서 쏠 수 있을 때까지 초 · move: 달리기 배수 · pen: 벽 관통 1 낮음 2 중간 3 높음
// fs/fa: 첫 발 탄퍼짐(도) 지향사격/정조준 · sg: 연사 한 발마다 늘어나는 탄퍼짐(도) · sm: 연사 탄퍼짐 최대 · cr: 앉으면 탄퍼짐 배수 · mv: 움직임 탄퍼짐 종류(MOVE_ERR)
// rc: 반동 [솟는 발마다 위로(도), 솟는 발 수, 그 뒤 위로, 옆으로(도), 좌우로 한 번 쓸고 가는 발 수] — 단발 총은 [위, 0, 0, 옆]
// zm: 정조준 배율 (조준경 총은 [1단, 2단]) · kick: 1인칭 총 모델이 튀는 크기(화면 반동과는 따로) · snd: 총소리 종류 · quiet: 소음기 · off: 아직 손·동작이 없어 상점·보급에서 빠짐
export const WEAPONS = [
  { name: '레이저 나이프', val: 'Melee', cat: 'melee', slot: 'melee', vm: 'knife', vm2: 'razor', model: ['knife'], dr: [[99, 50, 50, 50]], back: 100, interval: 500, mag: 0, reload: 0, pellets: 1, range: 2.3, kick: 0, price: 0, move: 1, eq: 0.5, melee: true },
  { name: 'HX-9 Mk2', val: 'Classic', cat: 'side', slot: 'side', vm: 'pistol', vm2: 'hx9', model: ['pistol'], dr: [[30, 78, 26, 22], [99, 66, 22, 18]], rps: 6.75, mag: 12, reload: 1750, eq: 0.75, move: 0.85, fs: 0.4, fa: 0.3, sg: 0.55, sm: 3, cr: 0.9, rc: [0.7, 0, 0, 0.3], mv: 'side', pen: 1, zm: 1.15, pellets: 1, kick: 0.012, price: 0, snd: 'side' },
  { name: 'BRK-2 펑크', val: 'Shorty', cat: 'side', slot: 'side', vm: 'pistol', vm2: 'punk', model: ['sawed'], dr: [[9, 36, 12, 10], [15, 24, 8, 6], [99, 9, 3, 2]], pellets: 15, rps: 3.33, mag: 2, reload: 1750, eq: 0.75, move: 0.8, fs: 4, fa: 3.4, sg: 0, sm: 4, rc: [2.4, 0, 0, 0.8], mv: 'sg', pen: 1, zm: 1.1, range: 60, kick: 0.035, price: 300, snd: 'sg' },
  { name: 'VX-M 스웜', val: 'Frenzy', cat: 'side', slot: 'side', vm: 'pistol', vm2: 'swarm', model: ['pistol', { ext: true }], dr: [[20, 78, 26, 22], [99, 63, 21, 17]], rps: 10, mag: 13, reload: 1500, eq: 1, move: 0.85, fs: 0.45, fa: 0.35, sg: 0.4, sm: 3.5, cr: 0.9, rc: [0.85, 6, 0.25, 0.55, 3], mv: 'side', pen: 1, zm: 1.15, pellets: 1, kick: 0.006, price: 450, auto: true, snd: 'side' },
  { name: 'SL-6 위스퍼', val: 'Ghost', cat: 'side', slot: 'side', vm: 'pistol', vm2: 'whisper', model: ['pistol', { supp: true }], dr: [[30, 105, 30, 25], [99, 87, 25, 21]], rps: 6.75, mag: 15, reload: 1500, eq: 0.75, move: 0.85, fs: 0.3, fa: 0.22, sg: 0.45, sm: 3, cr: 0.9, rc: [0.75, 0, 0, 0.25], mv: 'side', pen: 2, zm: 1.15, pellets: 1, kick: 0.011, price: 500, quiet: true, snd: 'side' },
  { name: 'RV-7 하이눈', val: 'Sheriff', cat: 'side', slot: 'side', vm: 'pistol', vm2: 'highnoon', model: ['revolver'], dr: [[30, 159, 55, 46], [99, 145, 50, 42]], rps: 4, mag: 6, reload: 2250, eq: 1, move: 0.8, fs: 0.25, fa: 0.2, sg: 1, sm: 4.5, cr: 0.9, rc: [2.6, 0, 0, 0.7], mv: 'side2', pen: 3, zm: 1.15, pellets: 1, kick: 0.03, price: 800, snd: 'mag' },
  { name: 'MK-S 와스프', val: 'Stinger', cat: 'smg', slot: 'prim', vm: 'smg', vm2: 'wasp', model: ['smg', { compact: true }], dr: [[20, 67, 27, 23], [99, 62, 25, 21]], rps: 16, mag: 20, reload: 2250, eq: 0.75, move: 0.85, fs: 0.65, fa: 0.4, sg: 0.35, sm: 3.5, cr: 0.85, rc: [0.42, 6, 0.14, 0.45, 3], mv: 'smg', pen: 1, zm: 1.15, ab: [4, 62, 450], pellets: 1, kick: 0.0042, price: 1100, auto: true, snd: 'smg' },
  { name: 'MK-V 미스트', val: 'Spectre', cat: 'smg', slot: 'prim', vm: 'smg', vm2: 'mist', model: ['smg'], dr: [[15, 78, 26, 22], [30, 66, 22, 18], [99, 60, 20, 17]], rps: 13.33, ars: 12, mag: 30, reload: 2250, eq: 0.75, move: 0.85, fs: 0.4, fa: 0.25, sg: 0.18, sm: 2.2, cr: 0.85, rc: [0.32, 8, 0.1, 0.35, 4], mv: 'smg', pen: 2, zm: 1.15, pellets: 1, kick: 0.004, price: 1600, auto: true, quiet: true, snd: 'smg' },
  { name: 'PS-12 해머', val: 'Bucky', cat: 'sg', slot: 'prim', vm: 'shotgun', vm2: 'hammer', model: ['shotgun'], dr: [[8, 40, 20, 17], [12, 34, 17, 14], [99, 18, 9, 7]], pellets: 15, rps: 1.1, mag: 5, reload: 2500, eq: 1, move: 0.75, fs: 3, fa: 2.1, sg: 0, sm: 3, rc: [3.5, 0, 0, 1], mv: 'sg', pen: 1, zm: 1.1, range: 60, kick: 0.03, price: 850, pump: true, snd: 'sg' },
  { name: 'AS-20 템페스트', val: 'Judge', cat: 'sg', slot: 'prim', vm: 'shotgun', vm2: 'tempest', model: ['shotgun', { auto: true }], dr: [[10, 34, 17, 14], [15, 26, 13, 11], [99, 20, 10, 9]], pellets: 12, rps: 3.5, mag: 7, reload: 2200, eq: 1, move: 0.75, fs: 2.25, fa: 1.9, sg: 0, sm: 2.25, rc: [1.6, 3, 1, 0.8, 2], mv: 'sg', pen: 2, zm: 1.1, range: 60, kick: 0.022, price: 1850, auto: true, snd: 'sg' },
  { name: 'BL-3 헤일', val: 'Bulldog', cat: 'ar', slot: 'prim', vm: 'rifle', vm2: 'hail', model: ['rifle', { burst: true }], dr: [[99, 115, 35, 29]], rps: 9.15, mag: 24, reload: 2500, eq: 1, move: 0.8, fs: 0.3, fa: 0.1, sg: 0.3, sm: 3, cr: 0.85, rc: [0.7, 7, 0.22, 0.55, 3], mv: 'ar', pen: 2, zm: 1.25, ab: [3, 63, 470], pellets: 1, kick: 0.005, price: 2050, auto: true, snd: 'ar' },
  { name: 'DM-7 센티넬', val: 'Guardian', cat: 'ar', slot: 'prim', vm: 'rifle', vm2: 'sentinel', model: ['rifle', { dmr: true }], dr: [[99, 195, 65, 49]], rps: 5.25, ars: 4.725, mag: 12, reload: 2500, eq: 1, move: 0.8, fs: 0.1, fa: 0, sg: 0.6, sm: 3.5, cr: 0.85, rc: [1.3, 0, 0, 0.3], mv: 'ar', pen: 3, zm: 1.5, pellets: 1, kick: 0.016, price: 2250, optic: true, snd: 'dmr' },
  { name: 'AR-S 나이트폴', val: 'Phantom', cat: 'ar', slot: 'prim', vm: 'rifle', vm2: 'nightfall', model: ['rifle', { supp: true }], dr: [[15, 156, 39, 33], [30, 140, 35, 30], [99, 124, 31, 26]], rps: 11, ars: 9.9, mag: 30, reload: 2500, eq: 1, move: 0.8, fs: 0.2, fa: 0.11, sg: 0.18, sm: 2.2, cr: 0.85, rc: [0.55, 9, 0.08, 0.55, 5], mv: 'ar', pen: 2, zm: 1.25, pellets: 1, kick: 0.0052, price: 2900, auto: true, quiet: true, snd: 'ar' },
  { name: 'AR-H 타이탄', val: 'Vandal', cat: 'ar', slot: 'prim', vm: 'rifle', vm2: 'titan', model: ['rifle'], dr: [[99, 160, 40, 34]], rps: 9.75, ars: 8.78, mag: 25, reload: 2500, eq: 1, move: 0.8, fs: 0.25, fa: 0.157, sg: 0.22, sm: 2.5, cr: 0.85, rc: [0.7, 9, 0.1, 0.8, 5], mv: 'ar', pen: 2, zm: 1.25, pellets: 1, kick: 0.0068, price: 2900, auto: true, snd: 'ar' },
  { name: 'BL-1 팰컨', val: 'Marshal', cat: 'sr', slot: 'prim', vm: 'sniper', vm2: 'falcon', model: ['sniper', { light: true }], dr: [[99, 202, 101, 85]], rps: 1.5, ars: 1.2, mag: 5, reload: 2500, eq: 1.25, move: 0.8, fs: 1, fa: 0, sg: 0, sm: 1, rc: [3, 0, 0, 0.5], mv: 'sr', pen: 2, zm: [2.5], pellets: 1, kick: 0.03, price: 950, scope: true, bolt: true, snd: 'sr' },
  { name: 'HB-50 레일', val: 'Operator', cat: 'sr', slot: 'prim', vm: 'sniper', vm2: 'rail', model: ['sniper'], dr: [[99, 255, 150, 127]], rps: 0.75, mag: 5, reload: 3700, eq: 1.25, move: 0.76, fs: 5, fa: 0, sg: 0, sm: 5, rc: [4, 0, 0, 0.6], mv: 'sr', pen: 3, zm: [2.5, 5], adsT: 1.2, pellets: 1, kick: 0.04, price: 4700, scope: true, bolt: true, snd: 'hsr' },
  { name: 'LM-8 스톰', val: 'Ares', cat: 'mg', slot: 'prim', vm: 'mg', vm2: 'storm', model: ['rifle', { lmg: true }], dr: [[30, 72, 30, 25], [99, 67, 28, 23]], spin: [100, 77], spinT: 1, mag: 50, reload: 3250, eq: 1.25, move: 0.76, fs: 0.8, fa: 0.67, sg: 0.12, sm: 1.5, sgDn: [5, 0.06, 0.45], cr: 0.8, rc: [0.3, 6, 0.08, 0.4, 5], mv: 'mg', pen: 3, zm: 1.25, pellets: 1, kick: 0.005, price: 1600, auto: true, snd: 'mg' },
  { name: 'HM-90 블리츠', val: 'Odin', cat: 'mg', slot: 'prim', vm: 'mg', vm2: 'blitz', model: ['rifle', { hmg: true }], dr: [[30, 95, 38, 32], [99, 77, 31, 26]], spin: [83, 64], spinT: 1.1, ars: 15.6, mag: 100, reload: 5000, eq: 1.25, move: 0.76, fs: 0.8, fa: 0.79, sg: 0.12, sm: 3.2, cr: 0.8, rc: [0.28, 8, 0.07, 0.45, 5], mv: 'mg', pen: 3, zm: 1.25, pellets: 1, kick: 0.0055, price: 3200, auto: true, snd: 'mg' },
];
// 움직임 탄퍼짐(도): [앉아서 걷기, 걷기, 달리기, 공중]. 최고 속도의 27.5% 아래면 0, 그 위로는 빠를수록 커짐 · 착지 직후 0.225초 동안 +7°
export const MOVE_ERR = { side: [0.5, 0.8, 1.6, 4], side2: [1, 1.8, 4, 7], smg: [0.6, 1, 2.5, 6], sg: [0.3, 0.5, 1, 2.5], ar: [1.2, 2, 5, 10], mg: [1.4, 2.4, 5.5, 10], sr: [2, 3, 6, 12] };
export const LAND_ERR = 7, LAND_T = 225;
// 사격을 멈추면 연사 탄퍼짐·반동 순서가 초당 몇 발씩 되돌아오는지
export const SPRAY_RR = { side: 9, side2: 6, smg: 30, sg: 6, ar: 24, mg: 18, sr: 3 };
export const D2R = Math.PI / 180, ADS_FOV0 = 75;
export const zoomFov = (m) => (2 * Math.atan(Math.tan((ADS_FOV0 * Math.PI) / 360) / m) * 180) / Math.PI; // 배율 → 세로 시야각
for (const W of WEAPONS) {
  W.dmg = W.dr[0][2]; W.head = W.dr[0][1] / W.dr[0][2];                                   // 가장 가까운 거리의 몸 피해 (화면 표시·소리 종류용)
  if (W.rps) W.interval = Math.round(1000 / W.rps); else if (W.spin) W.interval = W.spin[0];
  W.ai = W.ars ? Math.round(1000 / W.ars) : 0;                                                // 정조준 발사 간격 (0 = 지향사격과 같음)
  W.minInt = Math.min(W.interval, W.ai || 1e9, W.ab ? W.ab[1] : 1e9, W.spin ? W.spin[1] : 1e9); // 서버가 허용하는 가장 짧은 간격
  W.eK = 1; W.reloadE = W.reload;                                                             // 발로란트처럼 빈 탄창도 같은 시간
  W.range = W.range || (W.melee ? 2.3 : 250);
  if (!W.melee) {
    W.spread = W.fs * D2R;                                                                     // 지향사격 첫 발 (라디안, 봇이 씀)
    W.zooms = Array.isArray(W.zm) ? W.zm.map(zoomFov) : null;
    W.adsFov = W.zooms ? W.zooms[0] : zoomFov(W.zm || 1.15);
    if (W.scope || W.optic) W.zoom = W.adsFov;                                                 // 조준경 화면의 시야각
  }
}
export const W_KNIFE = 0, W_PISTOL = 1, W_DEFAULT_PRIM = 13;
// 거리 t(m) 에서 맞은 부위(zone: 'h' 머리 · 'b' 몸 · 'l' 다리)의 피해. 장총열 같은 파츠는 거리 구간을 늘림(rangeK)
export function dmgAt(W, t, zone) {
  const k = W.rangeK || 1, dr = W.dr;
  let row = dr[dr.length - 1];
  for (let i = 0; i < dr.length; i++) if (t <= dr[i][0] * k) { row = dr[i]; break; }
  return zone === 'h' ? row[1] : zone === 'l' ? row[3] : row[2];
}
// 벽 관통: 관통 등급마다 뚫을 수 있는 두께(m, 콘크리트는 1.4배·나무는 0.5배로 셈)
export const PEN = [0, 0.4, 0.9, 1.8];
const PEN_SOFT = new Set('tentCloth cloth pillow bed hay cityGlass glassPane'.split(' '));
const PEN_EASY = new Set('crate wood trunk plank plankDark floorWood cabinet tableTop log shelfLow barnRed boat'.split(' '));
const PEN_HARD = new Set('stone con brick wall sandWall sand rock'.split(' '));
export const penK = (m) => (PEN_SOFT.has(m) ? 0.2 : PEN_EASY.has(m) ? 0.5 : PEN_HARD.has(m) ? 1.4 : 1);
// 방탄 — 발로란트: 피해의 66%를 대신 받다가 다 닳으면 깨짐
export const ARMOR = [null, { name: '경량 방탄', v: 25, price: 400 }, { name: '중량 방탄', v: 50, price: 1000 }];
// 스킨 — free 는 누구나, 나머지는 코드로 해금. 순서(번호)가 저장·전송에 쓰이니 뒤에만 추가할 것
// guns: 이 시리즈가 들어 있는 무기 (모델 이름). 시리즈마다 몇 자루씩만 있고, 그 총은 모양 전체가 새로 만들어짐
export const SKINS = [
  { id: 'std', name: '기본', free: true },
  { id: 'desert', name: '디지털 사막', free: true, guns: 'razor highnoon hammer hail falcon storm' },
  { id: 'forest', name: '우드랜드', free: true, guns: 'razor punk swarm tempest sentinel titan rail' },
  { id: 'carbon', name: '카본 레드', tier: '희귀', bundle: true, guns: 'razor hx9 tempest nightfall blitz' },
  { id: 'tiger', name: '맹호', tier: '희귀', bundle: true, guns: 'razor punk hammer titan blitz' },
  { id: 'sakura', name: '벚꽃', tier: '희귀', bundle: true, guns: 'razor whisper sentinel rail storm' },
  { id: 'ice', name: '빙결', tier: '영웅', bundle: true, guns: 'razor highnoon mist titan rail' },
  { id: 'neon', name: '네온 회로', tier: '영웅', bundle: true, guns: 'razor whisper wasp hail blitz' },
  { id: 'lava', name: '용암', tier: '영웅', bundle: true, guns: 'razor highnoon titan falcon storm' },
  { id: 'gold', name: '황금', tier: '전설', bundle: true, guns: 'razor highnoon sentinel falcon blitz' },
  { id: 'galaxy', name: '은하', tier: '전설', bundle: true, guns: 'razor whisper mist tempest nightfall' },
  { id: 'aurora', name: '오로라', tier: '전설', bundle: true, guns: 'razor swarm wasp tempest sentinel' },
  { id: 'halloween', name: '할로윈', tier: '한정', bundle: true, guns: 'razor highnoon tempest hail storm' },
  // 번호가 바뀌지 않게 새 스킨은 항상 끝에 붙인다
  { id: 'urban', name: '디지털 도심', free: true, guns: 'razor hx9 whisper wasp mist nightfall blitz' },
  // 얼티밋 번들 (발로란트식): 총 모양 · 총소리·꺼내는 소리·처치 소리 · 궤적·총구 불꽃·착탄·처치 효과 · 처치 엠블럼이 모두 바뀌고, 레벨과 상관없이 처음부터 다 켜짐
  { id: 'platinum', name: '플래티넘 프라임', tier: '얼티밋', bundle: true, guns: 'razor hx9 mist hail falcon' },
  { id: 'damascus', name: '다마스커스 사무라이', tier: '얼티밋', bundle: true, guns: 'razor highnoon mist hammer nightfall' },
  { id: 'obsidian', name: '흑요석 리퍼', tier: '얼티밋', bundle: true, guns: 'razor punk wasp hail rail' },
  { id: 'diamond', name: '다이아몬드 크라운', tier: '얼티밋', bundle: true, guns: 'razor hx9 wasp nightfall rail' },
  { id: 'atomic', name: '아토믹 리액터', tier: '얼티밋', bundle: true, guns: 'razor swarm hammer hail blitz' },
  { id: 'orion', name: '오리온 성좌', tier: '얼티밋', bundle: true, guns: 'razor whisper wasp titan falcon' },
  { id: 'darkmatter', name: '다크 매터 보이드', tier: '얼티밋', bundle: true, guns: 'razor swarm nightfall falcon storm' },
  // 레전드: 장갑판·날개·가시로 총의 윤곽부터 바뀌는 최상위 스킨
  { id: 'crimson', name: '크림슨 메카', tier: '레전드', bundle: true, guns: 'razor hx9 wasp hammer titan' },
  { id: 'dragon', name: '흑룡', tier: '레전드', bundle: true, guns: 'razor swarm tempest titan rail' },
  { id: 'phoenix', name: '황금 불사조', tier: '레전드', bundle: true, guns: 'razor punk hammer sentinel falcon' },
  { id: 'aqua', name: '아쿠아 메카', tier: '레전드', bundle: true, guns: 'razor hx9 mist sentinel storm' },
];
for (const k of SKINS) if (k.guns) k.guns = k.guns.split(' ');
export const skinOn = (si, wi) => !!SKINS[si] && !!WEAPONS[wi] && (!SKINS[si].guns || SKINS[si].guns.includes(WEAPONS[wi].vm2)); // 이 무기에 그 스킨이 있는가
export const skinGuns = (si) => WEAPONS.map((_, i) => i).filter((i) => !WEAPONS[i].off && skinOn(si, i));
// ───────────── 파츠(부착물) ─────────────
// 무기마다 자리(slot)별로 하나씩, 모두 합쳐 PART_MAX 개까지 단다. 수치는 곱하는 값 (1 = 그대로):
// range 사거리 · spread 정조준 탄퍼짐 · hip 지향사격 탄퍼짐 · ads 정조준 걸리는 시간 · kv 위로 튀는 반동 · kh 옆으로 튀는 반동 · move 이동 속도 · mag 탄창 · reload 장전 시간
export const PART_MAX = 5;
export const PART_SLOTS = [['muz', '총구'], ['bar', '총열'], ['opt', '조준경'], ['stk', '개머리판'], ['grp', '손잡이'], ['mag', '탄창'], ['las', '레이저']];
export const PARTS = [
  null,
  { id: 'sup', slot: 'muz', name: '소음기', desc: '총소리가 작아지고 미니맵에 안 뜸', quiet: true, range: 0.9, kv: 0.96, ads: 1.06 },
  { id: 'comp', slot: 'muz', name: '보정기', desc: '위로 튀는 반동을 줄임', kv: 0.8, kh: 1.08, hip: 1.06 },
  { id: 'brake', slot: 'muz', name: '제동기', desc: '좌우 흔들림을 줄임', kh: 0.72, kv: 0.95, ads: 1.04 },
  { id: 'long', slot: 'bar', name: '장총열', desc: '사거리와 명중률이 늘고 무거워짐', range: 1.25, spread: 0.8, move: 0.97, ads: 1.1 },
  { id: 'light', slot: 'bar', name: '경량 총열', desc: '가볍고 빠르지만 사거리가 줄어듦', range: 0.86, move: 1.04, ads: 0.9, kv: 1.06 },
  { id: 'dot', slot: 'opt', name: '레드 도트', desc: '점 하나로 빠르게 조준', ads: 0.96 },
  { id: 'holo', slot: 'opt', name: '홀로그램', desc: '넓은 창으로 또렷하게 조준', spread: 0.92, no: ['pistol', 'revolver'] },
  { id: 'x3', slot: 'opt', name: '3배율 조준경', desc: '멀리 있는 적을 크게 봄', zoom: 27, spread: 0.85, ads: 1.14, no: ['pistol', 'revolver', 'shotgun'] },
  { id: 'lstk', slot: 'stk', name: '경량 개머리판', desc: '정조준이 빨라지고 반동이 늘어남', ads: 0.86, move: 1.02, kv: 1.1 },
  { id: 'hstk', slot: 'stk', name: '안정 개머리판', desc: '반동이 줄고 정조준이 느려짐', kv: 0.87, kh: 0.88, ads: 1.1, move: 0.98 },
  { id: 'vgrip', slot: 'grp', name: '수직 손잡이', desc: '위로 튀는 반동을 줄임', kv: 0.86, move: 0.98 },
  { id: 'agrip', slot: 'grp', name: '경사 손잡이', desc: '정조준이 빨라지고 좌우 흔들림이 줄어듦', ads: 0.9, kh: 0.9 },
  { id: 'ext', slot: 'mag', name: '대용량 탄창', desc: '탄이 늘고 장전이 느려짐', mag: 1.4, reload: 1.12, ads: 1.05, move: 0.98 },
  { id: 'fast', slot: 'mag', name: '빠른 탄창', desc: '장전이 빨라짐', reload: 0.74 },
  { id: 'laser', slot: 'las', name: '레이저', desc: '조준하지 않고 쏠 때 탄이 덜 퍼짐', hip: 0.62, ads: 0.96 },
];
const MODEL_SLOTS = { knife: '', pistol: 'muz opt mag las', revolver: 'bar opt las', sawed: 'bar las', smg: 'muz bar opt stk grp mag las', rifle: 'muz bar opt stk grp mag las', shotgun: 'muz bar opt stk mag las', sniper: 'muz bar stk mag las' };
// 이 무기에 달 수 있는 자리 (소음기가 기본으로 달린 총은 총구를 못 바꿈)
export function partSlots(wi) {
  const W = WEAPONS[wi]; if (!W) return [];
  const s = MODEL_SLOTS[W.model[0]].split(' ').filter(Boolean);
  if (W.model[0] === 'shotgun' && W.model[1] && W.model[1].auto) s.splice(4, 0, 'grp');
  return W.quiet ? s.filter((k) => k !== 'muz') : s;
}
export function partOk(wi, pi) { const P = PARTS[pi]; return !!P && partSlots(wi).includes(P.slot) && !(P.no && P.no.includes(WEAPONS[wi].model[0])); }
// 받은 목록에서 쓸 수 있는 것만 남김 (자리마다 하나, 최대 PART_MAX 개)
export function cleanParts(wi, arr) {
  const out = [], used = new Set();
  if (Array.isArray(arr)) for (const v of arr) { const pi = v | 0; if (out.length >= PART_MAX || !partOk(wi, pi) || used.has(PARTS[pi].slot)) continue; used.add(PARTS[pi].slot); out.push(pi); }
  return out.sort((a, b) => a - b);
}
const ADS_MS = { knife: 0, pistol: 150, smg: 185, rifle: 235, shotgun: 225, sniper: 340, mg: 330 };
// 파츠를 반영한 무기 수치. 표에 없는 값도 채운다: adsMs 정조준 시간, kv·kh 반동 배수, rangeK 피해 거리 구간 배수
// 파츠의 range 는 피해가 줄어드는 거리, spread 는 정조준 탄퍼짐(fa·sg), hip 은 지향사격 첫 발(fs)에 곱함
export function effWeapon(wi, parts) {
  const W = WEAPONS[wi], E = { ...W, kv: 1, kh: 1, rangeK: 1, adsMs: ADS_MS[W.vm] * (W.adsT || 1), move: W.move || 1, parts: [] };
  for (const pi of cleanParts(wi, parts)) {
    const P = PARTS[pi]; E.parts.push(pi);
    for (const k of ['kv', 'kh', 'move', 'reload']) if (P[k]) E[k] *= P[k];
    if (P.range) E.rangeK *= P.range;
    if (P.spread && !W.melee) { E.fa *= P.spread; E.sg *= Math.sqrt(P.spread); }
    if (P.hip && !W.melee) E.fs *= P.hip;
    if (P.ads) E.adsMs *= P.ads;
    if (P.mag) E.mag = Math.round(W.mag * P.mag);
    if (P.quiet) E.quiet = true;
    if (P.slot === 'opt') { // 조준경 파츠는 내장 조준경을 바꿈: 3배율은 조준경 화면, 도트·홀로는 가까운 거리용 (센티넬의 내장 조준경도 떼어 냄)
      if (P.zoom) { E.optic = true; E.zoom = Math.min(W.zoom || 99, P.zoom); E.adsFov = E.zoom; E.scopeK = 'acog'; }
      else { E.optic = false; delete E.zoom; E.adsK = P.id === 'holo' ? 0.9 : 0.94; }
    }
  }
  if (!W.melee) E.spread = E.fs * D2R;
  if (!E.scopeK) E.scopeK = E.scope ? 'sniper' : E.optic ? 'dmr' : null; // 조준경 화면의 조준선 모양
  E.reload = Math.round(E.reload);
  return E;
}
// ───────────── 스킨 업그레이드 ─────────────
// 스킨을 낀 무기로 처치할수록 스킨 레벨이 오른다. 2 궤적 색 · 3 총구 불꽃과 탄착 색 · 4 처치 효과 · 5 각성(빛나는 겉면)
export const SKIN_LV = [0, 5, 15, 35, 70];
// 요원 스킨 (캐릭터 겉모습) — 0 은 내가 그린 그림. 코드로 해금하며 소유 번호는 OP_BASE + 번호. 순서는 뒤에만 추가
export const OP_BASE = 100;
export const OPS = [
  { id: 'none', name: '기본 (내 그림)', desc: '그리기 화면에서 그린 그림을 입어요.' },
  { id: 'vanguard', name: '네온 뱅가드', tier: '레전드', col: '#19e0ff', desc: '전술 바이저와 네온 회로가 빛나는 미래 강습 요원.' },
  { id: 'samurai', name: '크림슨 사무라이', tier: '레전드', col: '#ff3048', desc: '황금 초승달 투구와 붉은 갑옷, 등에 찬 카타나.' },
  { id: 'reactor', name: '인페르노 리액터', tier: '레전드', col: '#ff7a1a', desc: '가슴과 등의 원자로가 불타오르는 중장갑 요원.' },
  { id: 'reaper', name: '보이드 리퍼', tier: '레전드', col: '#b07aff', desc: '두건 속 빛나는 눈, 펄럭이는 망토와 등의 낫.' },
];
export const SKIN_LV_NAME = ['', '기본', '궤적 색', '파츠 스킨 (단 파츠에 스킨 장식)', '처치 효과', '각성 · 파츠 각성 (도는 고리·보석)'];
export function skinLevel(xp) { let l = 1; for (let i = 1; i < SKIN_LV.length; i++) if (xp >= SKIN_LV[i]) l = i + 1; return l; }
export const CATS = [['side', '보조무기'], ['smg', '기관단총'], ['sg', '샷건'], ['ar', '소총'], ['sr', '저격총'], ['mg', '기관총']];
export const NADE_WEAPON = 99; // 킬 로그에서 수류탄을 뜻하는 번호
export const ZONE_WEAPON = 98; // 안전 구역 밖에서 쓰러짐
export const VEH_WEAPON = 97;  // 차에 치임
// 투척 무기: 0 수류탄 · 1 연막탄 · 2 섬광탄
export const NADES = [
  { name: '수류탄', fuse: 1700, price: 300, radius: 7.5, dmg: 115 },
  { name: '연막탄', fuse: 1500, price: 300, radius: 4.4, last: 14000 },
  { name: '섬광탄', fuse: 1300, price: 200, radius: 26 },
];
// 돈 — 발로란트: 첫 라운드 800 · 처치 200 · 이기면 3000 · 지면 1900, 연달아 질 때마다 500씩 늘어 최대 2900 · 설치하면 공격팀 모두 300
export const ECON = { start: 800, max: 9000, kill: 200, win: 3000, lose: 1900, loseStep: 500, loseMax: 2900, plant: 300, defuse: 0, absorb: 0.66 };

// ───────────── 맵 ─────────────
// 지금 쓰는 맵 — setMap 으로 바꾸면 아래 값들이 함께 바뀐다 (ARENA 는 같은 객체의 값만 바뀜)
export { MAPS, ARENA_MAPS };
let ACC = MAPS[0].acc, HM = MAPS[0].hm;
export let MAP = 0, BOXES = MAPS[0].boxes, SPAWNS = MAPS[0].spawns, SPAWNS_TDM = MAPS[0].spawnsTdm, SITES = MAPS[0].sites;
export function setMap(i) {
  const m = MAPS[i] || MAPS[0];
  MAP = MAPS.indexOf(m); BOXES = m.boxes; SPAWNS = m.spawns; SPAWNS_TDM = m.spawnsTdm; SITES = m.sites;
  ACC = m.acc; HM = m.hm; Object.assign(ARENA, m.arena);
}
// 땅 높이 (평지 맵은 0). raw = true 면 바닷속 실제 깊이
export function groundAt(x, z, raw) { return HM ? hmSample(HM, x, z, raw) : 0; }
// 걸어 다니는 바닥 높이: 땅, 또는 그 위에 놓인 다리·계단(deck 표시가 붙은 상자)의 윗면. 봇과 바닥에 놓는 물건이 씀
export function floorAt(x, z) {
  let y = groundAt(x, z);
  for (const b of boxesNear(x, z, 0)) if (b.deck && x >= b.min[0] && x <= b.max[0] && z >= b.min[2] && z <= b.max[2] && b.max[1] > y) y = b.max[1];
  return y;
}
// 물 높이 (물이 없으면 -Infinity). 섬은 바다(0), 경기장은 맵에 적힌 물 구역
export function waterAt(x, z) {
  const m = MAPS[MAP];
  if (m.br) return 0;
  if (m.water) for (const w of m.water) if (x >= w[0] && x <= w[2] && z >= w[1] && z <= w[3]) return w[4];
  return -Infinity;
}
// 봇 길찾기 격자 (1m 칸): g = 막힌 칸, hgt = 칸 바닥 높이, step = 옆 칸과 이 높이 넘게 차이 나면 못 지나감 (0 = 제한 없음)
export function buildNav(m) {
  const hx = m.arena.hx, hz = m.arena.hz, W = hx * 2, H = hz * 2, g = new Uint8Array(W * H), hgt = new Float32Array(W * H);
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) hgt[j * W + i] = floorAt(-hx + i + 0.5, -hz + j + 0.5);
  for (const b of m.boxes) {
    const i0 = Math.max(0, Math.floor(b.min[0] - 0.45 + hx)), i1 = Math.min(W - 1, Math.floor(b.max[0] + 0.45 + hx));
    const j0 = Math.max(0, Math.floor(b.min[2] - 0.45 + hz)), j1 = Math.min(H - 1, Math.floor(b.max[2] + 0.45 + hz));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const cx = -hx + i + 0.5, cz = -hz + j + 0.5;
      if (!(cx > b.min[0] - 0.45 && cx < b.max[0] + 0.45 && cz > b.min[2] - 0.45 && cz < b.max[2] + 0.45)) continue;
      const gy = hgt[j * W + i];
      if (b.max[1] > gy + 0.5 && b.min[1] < gy + 1.8) g[j * W + i] = 1;
    }
  }
  if (m.br) { for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (groundAt(-hx + i + 0.5, -hz + j + 0.5, true) < -0.5) g[j * W + i] = 1; } // 봇은 바다에 안 들어감
  else if (m.water) for (const w of m.water) for (let j = Math.max(0, Math.floor(w[1] + hz)); j < Math.min(H, Math.ceil(w[3] + hz)); j++) for (let i = Math.max(0, Math.floor(w[0] + hx)); i < Math.min(W, Math.ceil(w[2] + hx)); i++) if (hgt[j * W + i] < w[4] - 0.3) g[j * W + i] = 1; // 물에도
  return { g, hgt, W, H, hx, hz, step: m.br ? 0 : 0.95 };
}
// (x, z) 둘레 r 안에 걸칠 수 있는 상자들 (같은 상자가 두 번 나올 수 있음)
const _near = [];
export function boxesNear(x, z, r) {
  const { cs, nx, nz, ox, oz, cells } = ACC;
  const i0 = Math.max(0, Math.floor((x - r - ox) / cs)), i1 = Math.min(nx - 1, Math.floor((x + r - ox) / cs));
  const j0 = Math.max(0, Math.floor((z - r - oz) / cs)), j1 = Math.min(nz - 1, Math.floor((z + r - oz) / cs));
  if (i0 > i1 || j0 > j1) return _near.length ? (_near.length = 0, _near) : _near;
  if (i0 === i1 && j0 === j1) return cells[j0 * nx + i0];
  _near.length = 0;
  for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const c = cells[j * nx + i]; for (let k = 0; k < c.length; k++) _near.push(c[k]); }
  return _near;
}
export function siteAt(x, z) {
  for (let i = 0; i < SITES.length; i++) { const s = SITES[i]; if (Math.abs(x - s.x) <= s.r && Math.abs(z - s.z) <= s.r) return i; }
  return -1;
}

export function dirFrom(yaw, pitch) {
  const cp = Math.cos(pitch);
  return [-Math.sin(yaw) * cp, Math.sin(pitch), -Math.cos(yaw) * cp];
}

export function rayBox(o, d, b) {
  let t0 = 0, t1 = Infinity;
  for (let i = 0; i < 3; i++) {
    if (Math.abs(d[i]) < 1e-9) {
      if (o[i] < b.min[i] || o[i] > b.max[i]) return Infinity;
    } else {
      let a = (b.min[i] - o[i]) / d[i], c = (b.max[i] - o[i]) / d[i];
      if (a > c) { const s = a; a = c; c = s; }
      if (a > t0) t0 = a;
      if (c < t1) t1 = c;
      if (t0 > t1) return Infinity;
    }
  }
  return t0;
}

// 맵(상자·땅)에 처음 닿는 거리. 닿은 상자는 RAY_BOX (땅이면 null)
export let RAY_BOX = null;
export function rayWorld(o, d, maxT) {
  let t = maxT; RAY_BOX = null;
  if (HM) { // 지형: 일정 간격으로 따라가다 땅 밑으로 들어가면 그 사이를 좁혀 찾는다
    if (!(d[1] >= 0 && o[1] > 34)) {
      let pt = 0, step = 1.5;
      for (let s = step; s < t + step; s += step) {
        const c = Math.min(s, t), y = o[1] + d[1] * c;
        if (y > 34 && d[1] >= 0) break;
        if (y < hmSample(HM, o[0] + d[0] * c, o[2] + d[2] * c)) {
          let lo = pt, hi = c;
          for (let k = 0; k < 6; k++) { const m = (lo + hi) / 2; if (o[1] + d[1] * m < hmSample(HM, o[0] + d[0] * m, o[2] + d[2] * m)) hi = m; else lo = m; }
          t = lo; break;
        }
        pt = c;
        if (c >= t) break;
      }
    }
  } else if (d[1] < -1e-9) { const tf = -o[1] / d[1]; if (tf >= 0 && tf < t) t = tf; }
  // 상자: 8m 격자를 광선이 지나는 칸만 차례로 검사
  const { cs, nx, nz, ox, oz, cells } = ACC;
  let ix = Math.floor((o[0] - ox) / cs), iz = Math.floor((o[2] - oz) / cs);
  if (ix < 0 || iz < 0 || ix >= nx || iz >= nz) { for (const b of BOXES) { const tb = rayBox(o, d, b); if (tb < t) { t = tb; RAY_BOX = b; } } return t; }
  const sx = d[0] > 0 ? 1 : -1, sz = d[2] > 0 ? 1 : -1;
  const ax = Math.abs(d[0]), az = Math.abs(d[2]);
  let tx = ax < 1e-9 ? Infinity : ((d[0] > 0 ? (ix + 1) * cs + ox - o[0] : o[0] - (ix * cs + ox)) / ax);
  let tz = az < 1e-9 ? Infinity : ((d[2] > 0 ? (iz + 1) * cs + oz - o[2] : o[2] - (iz * cs + oz)) / az);
  const dx = ax < 1e-9 ? Infinity : cs / ax, dz = az < 1e-9 ? Infinity : cs / az;
  for (;;) {
    const c = cells[iz * nx + ix];
    for (let k = 0; k < c.length; k++) { const tb = rayBox(o, d, c[k]); if (tb < t) { t = tb; RAY_BOX = c[k]; } }
    const next = tx < tz ? tx : tz;
    if (t <= next) break;
    if (tx < tz) { ix += sx; tx += dx; } else { iz += sz; tz += dz; }
    if (ix < 0 || iz < 0 || ix >= nx || iz >= nz) break;
  }
  return t;
}
// 상자를 빠져나가는 거리 (광선이 상자 안을 지날 때)
function boxExit(o, d, b) {
  let t1 = Infinity;
  for (let i = 0; i < 3; i++) {
    if (Math.abs(d[i]) < 1e-9) continue;
    const a = (b.min[i] - o[i]) / d[i], c = (b.max[i] - o[i]) / d[i], far = a > c ? a : c;
    if (far < t1) t1 = far;
  }
  return t1;
}
// 벽 관통: 광선이 지나는 상자를 차례로 뚫으며 쌓인 두께가 cap 을 넘거나 땅에 닿으면 멈춤 → 멈춘 거리.
// out.w = [들어간 거리, 나온 거리, 그때까지 쌓인 두께, ...], out.n = 뚫은 벽 수
const _pp = [0, 0, 0];
export function penTrace(o, d, maxT, cap, out) {
  out.n = 0; let t = 0, used = 0;
  for (let k = 0; k < 8; k++) {
    _pp[0] = o[0] + d[0] * t; _pp[1] = o[1] + d[1] * t; _pp[2] = o[2] + d[2] * t;
    const th = rayWorld(_pp, d, maxT - t), b = RAY_BOX;
    if (th >= maxT - t - 1e-6) return maxT;
    const t0 = t + th;
    if (!b || !cap) return t0;
    const t1 = t + boxExit(_pp, d, b), add = Math.max(0.02, t1 - t0) * penK(b.m);
    if (used + add > cap || !(t1 < maxT)) return t0;
    used += add; out.w[out.n * 3] = t0; out.w[out.n * 3 + 1] = t1; out.w[out.n * 3 + 2] = used; out.n++;
    t = t1 + 0.003;
  }
  return t;
}
// 벽 너머 거리 te 에 맞았을 때 남는 피해 배수: 벽 하나마다 12%, 뚫은 두께만큼 최대 50% 줄어듦
export function penMul(out, te, cap) {
  let n = 0, used = 0;
  for (let i = 0; i < out.n; i++) if (out.w[i * 3 + 1] <= te + 0.01) { n++; used = out.w[i * 3 + 2]; }
  return n ? Math.max(0.25, 1 - 0.12 * n - (0.5 * used) / cap) : 1;
}
// 닿은 지점의 면 방향 (탄흔 그릴 때 사용)
export let HIT_M = ''; // hitNormal 이 마지막으로 찾은 곳의 재질 ('' = 땅)
export function hitNormal(p) {
  let best = 0.06, n = null; HIT_M = '';
  for (const b of boxesNear(p[0], p[2], 0.1)) {
    if (p[0] < b.min[0] - 0.05 || p[0] > b.max[0] + 0.05 || p[1] < b.min[1] - 0.05 || p[1] > b.max[1] + 0.05 || p[2] < b.min[2] - 0.05 || p[2] > b.max[2] + 0.05) continue;
    for (let i = 0; i < 3; i++) {
      const a = Math.abs(p[i] - b.min[i]), c = Math.abs(p[i] - b.max[i]);
      if (a < best) { best = a; n = [0, 0, 0]; n[i] = -1; HIT_M = b.m || ''; }
      if (c < best) { best = c; n = [0, 0, 0]; n[i] = 1; HIT_M = b.m || ''; }
    }
  }
  if (n) return n;
  if (!HM) return p[1] < 0.02 ? [0, 1, 0] : null;
  if (p[1] > hmSample(HM, p[0], p[2]) + 0.25) return null;
  const e = 1, gx = hmSample(HM, p[0] + e, p[2]) - hmSample(HM, p[0] - e, p[2]), gz = hmSample(HM, p[0], p[2] + e) - hmSample(HM, p[0], p[2] - e);
  const l = Math.hypot(gx, 2 * e, gz);
  return [-gx / l, (2 * e) / l, -gz / l];
}

function raySphere(o, d, cx, cy, cz, r) {
  const ox = o[0] - cx, oy = o[1] - cy, oz = o[2] - cz;
  const b = ox * d[0] + oy * d[1] + oz * d[2];
  const c = ox * ox + oy * oy + oz * oz - r * r;
  const disc = b * b - c;
  if (disc < 0) return Infinity;
  const t = -b - Math.sqrt(disc);
  return t >= 0 ? t : Infinity;
}
// 선분 a→b 가 연막(구) 을 지나는지
export function segHitsSphere(a, b, c, r) {
  const dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2];
  const len2 = dx * dx + dy * dy + dz * dz || 1e-9;
  let t = ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy + (c[2] - a[2]) * dz) / len2;
  t = t < 0 ? 0 : t > 1 ? 1 : t;
  const px = a[0] + dx * t - c[0], py = a[1] + dy * t - c[1], pz = a[2] + dz * t - c[2];
  return px * px + py * py + pz * pz < r * r;
}

const _body = { min: [0, 0, 0], max: [0, 0, 0] };
// 플레이어(발 위치 px,py,pz) 피격 판정 → {t, head, zone} 또는 null. zone: 'h' 머리 · 'b' 몸 · 'l' 다리 (엉덩이 아래)
export function rayPlayer(o, d, px, py, pz, crouch) {
  const th = raySphere(o, d, px, py + (crouch ? 1.14 : 1.64), pz, 0.25);
  _body.min[0] = px - 0.4; _body.min[1] = py; _body.min[2] = pz - 0.4;
  _body.max[0] = px + 0.4; _body.max[1] = py + (crouch ? 0.98 : 1.45); _body.max[2] = pz + 0.4;
  const tb = rayBox(o, d, _body);
  if (th === Infinity && tb === Infinity) return null;
  if (th <= tb) return { t: th, head: true, zone: 'h' };
  const hy = o[1] + d[1] * tb - py; // 맞은 높이
  return { t: tb, head: false, zone: hy < (crouch ? 0.42 : 0.86) ? 'l' : 'b' };
}
