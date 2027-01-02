# 기본 총소리 17자루: 실제 총 녹음(The Free Firearm Sound Library, CC0)을 겹쳐 다듬음
# 가까운 마이크의 '탁' + 몸통(여러 띠의 세기를 정한 곡선으로 끌어올림) + 큰 총의 저음 + 중간 거리 마이크의 진짜 메아리를 발사 바로 뒤로 당겨 붙인 꼬리
import os, sys, glob, subprocess, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
from scipy.signal import resample_poly
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
from fractions import Fraction
LIB = [None]
def use(folder): LIB[0] = {os.path.basename(p)[:-4]: p for p in glob.glob(f'{folder}/**/*.wav', recursive=True)} # 녹음을 푼 폴더
def raw(path, ch=2): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).astype(float)
@functools.lru_cache(None)
def rec(k): return raw(LIB[0][k])
@functools.lru_cache(None)
def onsets(k, th=.3): # 한 발씩의 시작
    m = np.abs(rec(k)).max(1); w = 22; e = np.maximum.reduceat(m, np.arange(0, len(m), w)); L = []; last = -1e9
    for i in range(3, len(e)):
        if e[i] > e.max() * th and e[i] > (e[max(0, i - 60):i - 1].mean() + 1e-5) * 3.2 and (i - last) * w / SR > .05: s = max(0, (i - 4) * w); q = m[s:s + N(.004)]; L.append(s + int(np.argmax(q > q.max() * .1))); last = i
    return L
def rate(x, r): # 빠르기(높이) 바꾸기
    if abs(r - 1) < .004: return x
    f = Fraction(1 / r).limit_denominator(64); return resample_poly(x, f.numerator, f.denominator, axis=0)
def near(k, i, d, r=1.0): # 가까운 마이크 한 발 (한 줄). 좌우 마이크는 1~2ms 어긋나 합치면 얇아지므로 먼저 닿은 쪽 하나만 씀
    x = rec(k); s = onsets(k)[i % len(onsets(k))]; a = x[max(0, s - 30):s + N(d * r + .05)]; h = [int(np.argmax(np.abs(a[:, c]) > np.abs(a[:, c]).max() * .2)) for c in (0, 1)]; c = int(h[1] < h[0]); y = a[max(0, h[c] - 12):, c]; y = rate(y, r)[:N(d)]; return np.pad(y, (0, N(d) - len(y)))
def split(x, F=(150, 700, 3200)): # 띠 나누기 (다 더하면 원래대로)
    o = []; rest = x
    for f in F: l = lp(rest, f, 2); o.append(l); rest = rest - l
    return o + [rest]
def ride(b, L, up=34): # 이 띠의 세기를 정한 곡선 L = [(세기, 잦아드는 시간)…] 에 맞춤: 녹음의 결은 그대로, 몸통만 두껍게
    t = np.arange(len(b)) / SR; e = np.sqrt(gaussian_filter1d(b ** 2, N(.0022))) + 1e-7; w = sum(a * np.exp(-t / tau) for a, tau in L); g = np.clip(w / e, 0, 10 ** (up / 20)); return b * gaussian_filter1d(g, N(.0012))
def body(x, lv, ta, tl=(.10, .10, .07, .035), tk=3.2): # 네 띠마다 첫 타격(짧음) + 몸통(tk 배 길게, 작게)
    return sum(ride(b, [(a, t), (a * k, t * tk)]) for b, a, t, k in zip(split(x), lv, ta, tl))
@functools.lru_cache(None)
def echo_of(k, i): # 중간 거리 마이크: 직접 온 소리가 끝나고 시작하는 메아리 부분
    x = rec(k); o = onsets(k); S = [o[0]] + [b for a, b in zip(o, o[1:]) if b - a > SR]; s = S[i % len(S)]; n = [q for q in S if q > s]; y = x[s:min(n[0] if n else len(x), s + N(2.9))]; e = np.sqrt(gaussian_filter1d((hp(y, 180) ** 2).sum(1), N(.008))); a = N(.06); b = N(.16); j = a + int(np.argmin(e[a:b])); z = y[j:]; return hp(z, 120) / (np.sqrt((z[:N(.25)] ** 2).mean()) + 1e-9) * .1
def tail(k, i, d, tau, cap, r=1.0, at=.014): # 메아리를 발사 바로 뒤로 당김
    z = rate(echo_of(k, i), r); z = lp(z, cap); n = min(len(z), N(d - at)); z = z[:n]; t = np.arange(n) / SR; e = np.sqrt(gaussian_filter1d((z ** 2).sum(1), N(.03))) + 1e-5; w = .1 * np.exp(-t / tau) * np.minimum(1, t / .012); z = z * np.clip(w / e, 0, 6)[:, None]; return np.pad(z, ((N(at), max(0, N(d) - N(at) - n)), (0, 0)))[:N(d)]
def sub(f0, f1, tau, d, K): # 가슴을 치는 저음: 미끄러지는 낮은 떨림
    return K.osc(xp(d, f0, f1, .5)) * ad(d, .0015, tau)
def glue(x, drive=1.5, comp=.5, top=.97): # 함께 눌러 단단하게: 짧은 압축 + 포화 + 꼭대기 누름
    e = gaussian_filter1d(maximum_filter1d(np.abs(x).max(1), N(.003)), N(.004)); g = np.minimum(1, (.5 / np.maximum(e / e.max(), 1e-4)) ** comp); y = x / np.abs(x).max() * g[:, None]; y = np.tanh(y / np.abs(y).max() * drive) / np.tanh(drive); return limit(y * 1.12, top)
# ── 총마다 ──  n 가까운 녹음[(이름, 몇째, 빠르기, 세기)…] · m 메아리 녹음 · lv 네 띠(저음·중저·중고·고음)의 세기 · ta 잦아드는 시간 · sb 저음 떨림 · tl (세기, 길이, 막는 높이) · d 길이
Q = dict(len=3.0, hi=3.5, tail=2.3, drive=3.0, raw=.7, comp=.65, low=1.0) # 모두에게 곱하는 값
P = dict(
    hx9=dict(n=[('X_39P', .99), ('F_47P', .91)], m='X_31P', lv=(.58, .96, .72, .50), ta=(.0237, .0165, .0135, .0074), sb=(190, 70, .030, .29), tl=(.85, .118, 7000), d=.9),
    punk=dict(n=[('H_21P', 1.16), ('K_22P', 1.23)], m='H_16P', lv=(.90, 1.20, .82, .46), ta=(.041, .029, .0167, .0097), sb=(150, 46, .056, .42), tl=(1.6, .225, 5200), d=1.35),
    swarm=dict(n=[('F_47P', 1.08), ('F_47P', .935)], m='F_41P', lv=(.41, .87, .92, .69), ta=(.0165, .0171, .0065, .0059), sb=(205, 80, .015, .19), tl=(.6, .115, 7500), d=.75),
    highnoon=dict(n=[('A_42P', .84), ('I_22P', .88)], m='A_34P', lv=(.90, 1.10, .82, .55), ta=(.066, .029, .0165, .0092), sb=(165, 50, .070, .30), tl=(1.2, .19, 6000), d=1.45),
    wasp=dict(n=[('P_30P', 1.0), ('G_31P', 1.07)], m='P_16P', lv=(.40, 1.30, 1.15, .51), ta=(.018, .0125, .0055, .0058), sb=(200, 82, .009, .18), tl=(1.4, .074, 7000), d=.65),
    hammer=dict(n=[('O_21P', .96), ('K_22P', .90)], m='O_17P', lv=(1.0, 1.0, .75, .40), ta=(.055, .036, .020, .010), sb=(138, 40, .070, .45), tl=(1.5, .30, 5200), d=1.75),
    tempest=dict(n=[('K_22P', .97), ('N_30P', .87)], m='K_17P', lv=(1.05, 1.10, .66, .34), ta=(.050, .031, .0165, .0098), sb=(148, 46, .046, .20), tl=(.8, .21, 5200), d=1.25),
    hail=dict(n=[('D_32P', 1.09), ('U_14P', 1.05)], m='D_24P', lv=(.68, .81, .80, .74), ta=(.0235, .024, .013, .007), sb=(175, 62, .0277, .32), tl=(1.25, .135, 7500), d=.95),
    sentinel=dict(n=[('U_14P', 1.0), ('I_22P', .92)], m='U_19P', lv=(.82, .90, .80, .68), ta=(.041, .030, .019, .0115), sb=(158, 50, .039, .60), tl=(1.5, .22, 6500), d=1.35),
    titan=dict(n=[('C_28P', .99), ('C_28P', .89)], m='C_31P', lv=(1.07, 1.10, .70, .58), ta=(.039, .028, .0142, .0062), sb=(162, 54, .024, .34), tl=(1.1, .165, 6200), d=1.1),
    falcon=dict(n=[('E_25P', 1.02), ('L_23P', .92)], m='T_17P', lv=(.88, 1.15, .95, .72), ta=(.060, .032, .0175, .0092), sb=(150, 46, .070, .48), tl=(1.3, .355, 6500), d=1.8),
    rail=dict(n=[('W_29P', .86), ('E_25P', .85)], m='W_24P', lv=(.95, 1.30, .60, .60), ta=(.080, .053, .040, .0165), sb=(125, 34, .070, .38), tl=(1.45, .42, 5600), d=2.5),
    storm=dict(n=[('B_24P', 1.04), ('C_27P', 1.0)], m='C_36P', lv=(.80, 1.0, .85, .45), ta=(.026, .019, .012, .006), sb=(165, 56, .026, .35), tl=(1.0, .12, 5800), d=.9),
    blitz=dict(n=[('M_21P', .99), ('B_24P', 1.0)], m='M_26P', lv=(1.10, 1.25, .68, .56), ta=(.031, .027, .0153, .0055), sb=(150, 50, .039, .50), tl=(1.4, .142, 5200), d=.95),
)
ACT = dict(hx9=('pistol', .10, .026), swarm=('pistol', .11, .022), wasp=('smg', .12, .020), hail=('rifle', .10, .026), titan=('rifle', .11, .028), sentinel=('rifle', .09, .032), storm=('mg', .12, .026), blitz=('mg', .13, .024), tempest=('shotgun', .10, .040)) # 저절로 장전되는 총: 쏜 직후 노리쇠 (갈래, 세기, 늦는 시간)
def shot(id, v, K, bolts=None): # 가까이서 들리는 한 발
    p = P[id]; d = p['d']; r = 1 + (v - 1) * .012; x = sum(near(k, v + j, min(d, .55), q * r) * (1 if j == 0 else .55) for j, (k, q) in enumerate(p['n'])); x = nrm(x); lv = np.array(p['lv']) * (Q['low'], 1, Q['hi'] ** .6, Q['hi']); y = body(x, lv, np.array(p['ta']) * Q['len']); m = N(.04); y[:m] += x[:m] * Q['raw'] * np.linspace(1, 0, m); f0, f1, tau, a = p['sb']
    s = mix((y, 1), (sub(f0 * r, f1, tau, min(.5, tau * 7), K), a * Q['low']), (tail(p['m'], v, d, p['tl'][1], p['tl'][2] * Q['hi'] ** .5, r), p['tl'][0] * Q['tail']), *([(bolts[ACT[id][0]][v % 2], ACT[id][1], ACT[id][2])] if bolts and id in ACT else [])); return cut(glue(hp(s[:N(d)], 34), Q['drive'], Q['comp']), d, .18)
def far(id, v, K): # 멀리서: 중간 거리 마이크를 거의 그대로. 공기에 높은 소리가 조금 먹히고 메아리가 앞으로 나옴
    p = P[id]; x = rec(p['m']); o = onsets(p['m']); S = [o[0]] + [b for a, b in zip(o, o[1:]) if b - a > SR]; s = S[v % len(S)]; n = [q for q in S if q > s]; d = min(2.2, p['d'] * 1.2 + .5); y = x[max(0, s - 20):min(n[0] - N(.05) if n else len(x), s + N(d))]; y = np.pad(y[:N(d)], ((0, max(0, N(d) - len(y))), (0, 0))); e = np.sqrt(gaussian_filter1d((y ** 2).sum(1), N(.012))) + 1e-5; y = y * np.minimum(6, (e.max() / e) ** .42)[:, None]; y = shelf(lp(y, 6000, 1), 220, 1.5, 1); return cut(glue(hp(y, 45), 2.0), d, .35)
# 소음기: 화약 '탁' 을 눌러 낮은 '퍽' 과 가스 새는 소리만 남기고, 진짜 노리쇠 소리가 들리게 함.  n·lv·ta·tl 은 위와 같음 · gas 바람 소리 세기 · cap 막는 높이 · bolt 노리쇠 (시각, 세기)
S = dict(
    whisper=dict(n=[('X_39P', .92)], m='X_31P', lv=(.55, 1.0, .42, .10), ta=(.030, .020, .0085, .004), gas=.16, cap=3800, bolt=(.030, .42, 'slide'), tl=(.30, .075, 2600), d=.55),
    mist=dict(n=[('G_31P', .95)], m='G_20P', lv=(.55, 1.0, .48, .12), ta=(.022, .015, .007, .004), gas=.14, cap=4200, bolt=(.022, .36, 'bolt'), tl=(.28, .060, 2800), d=.5),
    nightfall=dict(n=[('D_32P', .90)], m='D_24P', lv=(.75, 1.0, .46, .12), ta=(.032, .021, .009, .0045), gas=.18, cap=4000, bolt=(.026, .34, 'bolt'), tl=(.38, .085, 2600), d=.6),
    side=dict(n=[('F_47P', .92)], m='F_41P', lv=(.55, 1.0, .46, .11), ta=(.026, .018, .008, .004), gas=.15, cap=4000, bolt=(.028, .36, 'slide'), tl=(.30, .070, 2700), d=.5),
    smg=dict(n=[('P_30P', .92)], m='P_16P', lv=(.50, 1.0, .50, .13), ta=(.020, .014, .007, .004), gas=.14, cap=4300, bolt=(.020, .34, 'bolt'), tl=(.28, .058, 2900), d=.45),
    ar=dict(n=[('C_28P', .88)], m='C_31P', lv=(.80, 1.0, .46, .12), ta=(.034, .022, .009, .0045), gas=.18, cap=3900, bolt=(.026, .34, 'bolt'), tl=(.40, .090, 2500), d=.6),
    sr=dict(n=[('M_21P', .84)], m='M_26P', lv=(1.0, 1.0, .44, .12), ta=(.050, .032, .012, .006), gas=.24, cap=3600, bolt=(0, 0, 'bolt'), tl=(.60, .16, 2300), d=.9),
)
SQ = dict(gas=2.5, mid=.7, bolt=.5, cap=1.0, ln=.7) # 모두에게 곱하는 값
def supp(id, v, K, parts): # parts: 진짜 노리쇠·슬라이드 소리 {이름: [소리…]} (foley.py)
    p = S[id]; d = p['d']; x = nrm(sum(near(k, v, min(d, .4), q * (1 + (v - 1) * .012)) for k, q in p['n'])); x = lp(x, p['cap'] * SQ['cap'], 1); y = body(x, np.array(p['lv']) * (1, SQ['mid'], 1, 1), np.array(p['ta']) * 1.9 * SQ['ln'], (.16, .12, .06, .05)); g = near(p['n'][0][0], v + 1, min(d, .4)); g = ride(bp(g, 1800, 7000, 1), [(1, .012), (.35, .045)]) * np.minimum(1, np.arange(N(min(d, .4))) / N(.004))
    b = parts[p['bolt'][2]]; s = mix((y, 1), (g, p['gas'] * SQ['gas']), (nrm(b[v % len(b)]), p['bolt'][1] * .6 * SQ['bolt'], p['bolt'][0]), (tail(p['m'], v, d, p['tl'][1], p['tl'][2]), p['tl'][0])); return cut(glue(hp(s[:N(d)], 42), 2.2, .6), d, .15)
