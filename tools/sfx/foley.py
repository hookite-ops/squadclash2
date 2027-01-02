# 장전·노리쇠·발소리·탄착·칼·폭발: 실제 녹음(CC0)에서 잘라 겹침. 이름은 CREDITS 의 꾸러미 안 파일 이름
import os, sys, functools, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
from guns import raw, ride, rate, glue, near, tail
IDX = [None]
def use(folder): IDX[0] = {os.path.relpath(os.path.join(d, f), folder): os.path.join(d, f) for d, _, F in os.walk(folder, followlinks=True) for f in F if '__MACOSX' not in d}
@functools.lru_cache(None)
def src(name): h = [p for k, p in sorted(IDX[0].items()) if name in k]; assert h, name; return raw(h[0]).mean(1)
def clip(name, a=0, b=None, r=1.0, fo=.02): # 녹음의 a~b 초를 잘라 크기 1 로
    x = src(name); x = hp(x[int(a * SR):int(b * SR) if b else len(x)], 40); k = min(len(x) // 2, N(.003)); x[:k] *= np.linspace(0, 1, k); k = min(len(x) // 2, N(fo)); x[-k:] *= np.linspace(1, 0, k) ** 1.5; return nrm(rate(x, r))
def hit(name, d=.3, r=1.0, pre=.003): # 녹음에서 가장 센 순간부터 d 초
    x = src(name); m = np.abs(x); k = int(np.argmax(m > m.max() * .35)); return clip(name, max(0, k / SR - pre), min(len(x) / SR, k / SR + d * r), r, min(.08, d * .4))
B3, B2, PI, G1, A1, SC, SF, SR_, SX = 'equipment_clicks3.wav', 'equipmentclicks.wav', 'handgun-reload-sound-effect/reload.wav', 'gunreload1.wav', 'assaultriflereload1.wav', 'shotguncock.wav', '4 Shell Reload.mp3', 'Rack.mp3', 'Shell in Chamber.mp3'
def c(name, t, d, r=1.0): return clip(name, t - .007, t - .007 + d * r, r, min(.05, d * .4))
# 갈래마다 (소리, 세기, 늦는 시간)… 두 벌. r: 총이 클수록 낮고 묵직하게 · w: 밑에 까는 둔탁한 무게
def parts(fam, kind, v):
    r = dict(pistol=1.05, rev=1.0, smg=1.0, rifle=.94, shotgun=.94, sniper=.88, mg=.82)[fam] * (1 - .03 * v)
    thud = lambda a, t=0, q=1.0: (hp(lp(hit(f'impactSoft_heavy_00{v}', .09, q * r * 1.25), 900), 130), a * .42, t)
    tick = lambda a=1, t=0: (c(B3, (20.381, 12.162)[v], .06, r), a, t)
    if kind == 'tick': return [tick(), (c(B3, (18.064, .21)[v], .05, r), .5, .004)]
    if fam == 'shotgun':
        if kind == 'shell': s = (.072, 1.152, 2.21, 3.265)[v]; return [(c(SF, s, .50, r), 1, 0), thud(.5, .43)]                       # 산탄 한 발 밀어 넣기
        if kind == 'pull': return [(c(SR_, .634, .17, r), 1, 0), (c(SC, .052, .10, r), .55, .01), thud(.5, .02)]
        if kind == 'shut': return [(c(SR_, .823, .24, r), 1, 0), (c(SC, .19, .12, r), .6, 0), thud(.75, .004)]
        if kind == 'rack': return [(c(SR_, .634, .42, r), 1, 0), (c(SC, .052, .36, r), .55, .01), thud(.5, .02), thud(.75, .196 / r)]
        if kind == 'out': return [(c(SX, .514, .30, r), 1, 0), (c(B3, 5.707, .16, r), .4, .03), thud(.5, .01)]
        return [(c(SX, 1.048, .26, r), 1, 0), thud(.8, .066 / r)]                                                                     # in
    if fam == 'sniper':
        if kind == 'pull': return [(c(B3, (13.12, 14.642)[v], .24, r), 1, 0), (c(B3, 2.185, .16, r), .5, .01), thud(.4, .02)]         # 노리쇠 당김
        if kind == 'shut': return [(c(B3, (19.66, 21.985)[v], .2, r), 1, 0), (c(B3, 3.273, .2, r), .7, .006), thud(.8, .07)]
        if kind == 'rack': return parts(fam, 'pull', v) + [(x, a, t + .24) for x, a, t in parts(fam, 'shut', v)]
        if kind == 'shell': return [(c(B3, (18.937, 18.545)[v], .2, r), 1, 0), thud(.3, .02)]
    if fam == 'rev':
        if kind == 'out': return [(c(B3, 5.707, .18, r), .7, 0), (c(B3, 7.972, .08, r), 1, .01), thud(.35, .02)]                       # 실린더 열림
        if kind == 'shell': return [(c(B3, (18.937, 16.236)[v], .2, r), 1, 0), (c(B2, .11, .1, r), .25, .01)]
        if kind == 'in': return [(c(B3, 13.12, .22, r), 1, 0), thud(.5, .06)]
        if kind in ('shut', 'rack', 'pull'): return [(c(B3, (21.289, 11.412)[v], .12, r), 1, 0), (c(B3, 3.732, .12, r), .6, .004), thud(.7, .004)]
    if kind == 'shell': return [(c(B3, (18.545, 18.937)[v], .2, r), 1, 0), (c(B2, .11, .09, r), .2, 0)]
    if fam == 'pistol':
        if kind == 'out': return [(c(PI, .102, .05, r), 1, 0), (c(G1, .075, .26, r * 1.15), .8, .02), tick(.35)]
        if kind == 'in': return [(c(PI, .579, .22, r), 1, 0), thud(.7, .08 / r)]
        if kind == 'pull': return [(c(PI, 1.033, .09, r), 1, 0), (c(B3, 4.283, .1, r), .35, .004), thud(.3)]
        if kind == 'shut': return [(c(PI, 1.187, .25, r), 1, 0), (c(B3, 1.477, .12, r), .5, .003), thud(.6)]
        return [(c(PI, 1.033, .42, r), 1, 0), (c(B3, 1.477, .12, r), .45, .156 / r), thud(.3), thud(.6, .156 / r)]                     # rack
    big = fam == 'mg'                                                                                                                 # 소총 · 기관단총 · 기관총
    if kind == 'out': return [(c(A1, .152, .28, r), 1, 0), (c(B3, 2.317, .1, r), .6, 0), (c(G1, .075, .22, r), .4, .02), thud(.6 if big else .35, .09)]
    if kind == 'in': return [(c(A1, 1.045, .066, r), .9, 0), (c(B3, (3.33, 2.859)[v], .12, r), .75, .052), (c(G1, 1.275, .2, r), .55, .05), thud(1.0 if big else .8, .05)]
    if kind == 'pull': return [(c(A1, 1.112, .11, r), 1, 0), (c(B3, 2.185, .15, r), .6, 0), thud(.35, .01)] + ([(c(B3, 13.12, .18, r), .8, 0)] if big else [])
    if kind == 'shut': return [(c(A1, 1.225, .3, r), 1, 0), (c(B3, (6.435, 11.461)[v], .14, r), .5, .05 / r), thud(.9, .05 / r)] + ([(c(B3, 19.66, .16, r), .8, .04)] if big else [])
    return parts(fam, 'pull', v) + [(x, a, t + .13) for x, a, t in parts(fam, 'shut', v)]                                              # rack
def mech(fam, kind, v, K): # 기계 소리 하나: 겹치고 → 몸통을 두껍게 → 바로 옆의 짧은 울림
    x = mix(*parts(fam, kind, v)); x = shelf(x, 1100, 1.7, 1.0); x = hp(lp(x, 11500, 1), 90); x = glue(x); d = len(x) / SR; return cut(K.room(x, .07, .10, 5200, .004, 220), d + .12, .1)
FAMS = ('pistol', 'rev', 'smg', 'rifle', 'shotgun', 'sniper', 'mg'); KINDS = ('tick', 'out', 'in', 'rack', 'pull', 'shut', 'shell')
def bolts(fam, K): return [lp(shelf(mix(*parts(fam, 'shut', v)), 900, 1.3), 9000, 1)[:N(.12), 0] for v in (0, 1)] # 쏠 때 노리쇠가 부딪는 소리
def equip(fam, K): # 꺼내기: 옷·끈이 스치고 → 총이 손에 잡히고 → 쇠가 닿음
    if fam == 'knife': return cut(mix((air(K, .24, 600, 2000, .45, .25), .30), (hp(hit('sword.8.ogg', .35, .9), 1800), .22, .10), (c(B2, 5.453, .09, 1.1), .35, .10), (c(B3, 20.381, .06, 1.1), .4, .20)), .55, .2)
    r = dict(pistol=1.1, rev=1.05, smg=1.0, rifle=.95, shotgun=.92, sniper=.88, mg=.82)[fam]; z = K.sweep(.24, 700, 1900, .8, 1, 'bp', bell(.24, .45, .28)) * K.wob(.24, 55, .5)
    return cut(glue(shelf(mix((nrm(z), .30), (c(A1, .152, .28, r), .55, .08), (c(G1, .803, .14, r), .5, .03), *[(x, a * .8, t + .27) for x, a, t in parts(fam, 'in' if fam != 'shotgun' else 'out', 0)]), 900, 1.35)), .75, .12)
# ── 발소리: 바닥의 결 + 몸무게 ──
def step(surf, v, K):
    w = lp(hit(f'footstep_concrete_00{v}', .1, .9), 900); F = ('StoneL1', 'StoneL2', 'StoneR1', 'StoneR2', 'StoneL3'); S = ('SandL1', 'SandL2', 'SandR3', 'SandR2', 'SandL3')
    if surf == 0: L = [(lp(hit(f'Fantozzi-{F[v]}.flac', .22, .92), 6500), .62), (w, 1.0)]
    elif surf == 1: L = [(hit(f'metal_steps_{(3, 7, 10, 11, 25)[v]:02d}.wav', .13, .85), .8), (lp(hit(f'impactMetal_light_00{v}', .2, .75), 5000), .28), (w, .8)]
    elif surf == 2: L = [(hit(f'footstep_wood_00{v}', .22), .5), (lp(hit(f'footstep0{(0, 1, 2, 3, 7)[v]}.mp3', .18, .9), 3500), .7), (hit(f'wood_hammer_0{1 + v % 2}', .1, .8 + .04 * v), .5), (hp(hit(f'Fantozzi-{F[v]}.flac', .12), 1500), .16)]
    elif surf == 5: L = [(lp(hit(f'Fantozzi-{S[v]}.flac', .24, .8), 3200), .55), (hit(f'footstep_grass_00{v}', .2, .9), .8), (w, .55)]
    else: L = [(hit(f'gravel_and_ice_{(4, 2, 6, 11, 17)[v]:02d}.flac', .28), .8), (lp(hit(f'Fantozzi-{S[v]}.flac', .2, .9), 5000), .35), (w, .7)]
    return cut(glue(shelf(mix(*L), 220, 1.25)), .30, .1)
# ── 탄착 ──
IMP = {0: [('rock_hit_01', .12, 1, 1), ('rock_falling_08', .3, 1, 1), ('rock_breaking_03', .35, 1.05, .9), ('bfh1_hit_05', .2, .95, 1)],
       1: [('metal_hit_01.ogg', .25, .9, 1), ('metal_hit_04.ogg', .3, .85, 1), ('bfh1_metal_hit_03', .35, .95, 1), ('bfh1_metal_falling_04', .3, .8, 1)],
       2: [('wood_hit_04', .25, 1, 1), ('bfh1_wood_breaking_04', .28, 1, 1), ('wood_hit_03', .3, .95, 1), ('wood_breaking_01', .32, 1.05, 1)],
       3: [('bfh1_hit_07', .25, 1, 1), ('impactPunch_medium_000', .25, 1.1, 1), ('impactPunch_medium_001', .25, 1.1, 1), ('impactSoft_medium_001', .2, 1, 1)],
       4: [('bfh1_glass_hit_01', .3, 1, 1), ('bfh1_glass_breaking_02', .38, 1, 1), ('bfh1_glass_breaking_05', .42, 1, 1), ('bfh1_glass_hit_02', .3, .95, 1)],
       5: [('bfh1_rock_falling_02', .3, .9, 1), ('impactSoft_heavy_000', .25, 1, 1), ('impactSoft_heavy_002', .25, .95, 1), ('bfh1_hit_07', .28, .85, 1)]}
def impact(k, v, K):
    n, d, r, a = IMP[k][v]; L = [(hit(n, d, r), a), (hp(near('R_35P', v, .03), 1500), .5 if k in (0, 1, 2) else .2)] # 총알이 때리는 짧은 '탁'
    if k == 0: L += [(hit(f'rock_falling_0{(4, 7, 9, 6)[v]}', .3, 1.1), .22, .05), (hp(lp(hit(f'impactMining_00{v}', .1, 1.5), 1200), 140), .28)]
    if k == 1: L += [(hit(f'impactMetal_heavy_00{v}', .15, 1.1), .45)]
    if k == 2: L += [(hit(f'wood_hit_0{(7, 8, 9, 5)[v]}', .18), .6)]
    if k == 3: L += [(hit(f'footstep_carpet_00{v}', .1), .5), (lp(hit(f'bfh1_hit_0{(8, 1, 6, 8)[v]}', .12, 1.1), 3500), .35)]
    if k == 5: L = [(lp(hit(f'Fantozzi-Sand{("L1", "R3", "L2", "L3")[v]}.flac', .24, .8), 3800), .9), (hp(hit(n, d, r), 110), .5), (hit(f'rock_falling_0{(2, 3, 1, 4)[v]}', .22, .9), .3, .02), (hp(near('R_35P', v, .03), 1500), .15)]
    return cut(glue(mix(*L)), max(.16, d + (.12 if k == 0 else .03)), .1)
# ── 폭발 · 스침 · 칼 · 명중 신호 ──
def boom(v, K): # 터지는 순간(산탄총 가까운 녹음) + 진짜 폭발 + 대포 + 저음
    L = [(clip('Chunky_Explosion', .318, 4.2, (1.06, .97)[v], 1.5), 1, .004), (near(('O_21P', 'K_22P')[v], v, .25, .7), .8), (hit(('cannon_02', 'bang_06')[v], 1.0, .85), .55), (K.osc(xp(.9, 95, 30, .5)) * ad(.9, .004, .22), .7), (tail('O_17P', v, 2.8, .7, 3000, .8, .05), 1.6)]
    return cut(glue(shelf(mix(*L), 140, 1.2)), 3.3, 1.4)
def air(K, d, f0, f1, p, w, q=.55): # 바람 가르는 소리: 부드러운 잡음 두 겹
    e = bell(d, p, w) ** 1.5; return nrm(K.sweep(d, f0, f1, q, 1, 'bp', e) + .5 * K.sweep(d, f0 * 2.1, f1 * 1.9, q, 1, 'bp', e))
def whiz(v, K): # 총알이 귀 옆을 스침: 지나가며 낮아지는 바람 + 소리보다 빠른 총알의 작은 '딱'
    d = .34; return cut(mix((air(K, d, 4200 - 400 * v, 1100, .22, .17, .9), .9), (hp(near('R_35P', v, .03, 1.15), 2600), .22, .045)), d, .1)
def swish(v, K): # 칼 휘두르기
    d = .27; a = hit(f'swish-{(9, 7, 3, 8)[v]}.wav', .2, 1.25); return cut(mix((air(K, d, 650 + 60 * v, 1900 - 150 * v, .42, .20), .9), (hp(a, 180), .22, .03), (hp(hit(f'sword.{(10, 1, 7, 9)[v]}.ogg', .2), 4000), .04, .09)), d, .08)
def slash(v, K): return cut(glue(hp(mix((hit(f'impactPunch_heavy_00{v}', .22, 1.5), .55), (lp(hit(f'bfh1_hit_0{(4, 9)[v]}', .18, .85), 6000), .8), (hit('bfh1_hit_08', .15, .9), .6), (hp(hit(f'sword_clash.{(5, 9)[v]}.ogg', .2), 3500), .06)), 110)), .28, .12)
def mark(k, K): # 명중 신호: 짧고 또렷하게. hit 몸 · head 머리(쇠 '띵') · kill 처치
    if k == 'hit': return cut(glue(mix((c(B3, 20.381, .05, 1.1), .8), (hp(hit('impactPunch_medium_002', .07, 1.6), 160), .9), (c(B3, 12.162, .03, .9), .4, .002))), .09, .04)
    p = lambda f, tau, d=.5: K.modal(d, [f, f * 2.01, f * 2.76, f * 5.4], [tau, tau * .6, tau * .4, tau * .15], [1, .35, .25, .12])
    if k == 'head': return cut(mix((nrm(hit('metal_hit_02.ogg', .25, .8)), .45), (nrm(p(1760, .07)), .55), (c(B3, 7.234, .05), .6), (hp(hit('impactPunch_medium_002', .08, 1.5), 160), .7)), .34, .16)
    if k == 'multi': return cut(K.room(mix((hp(lp(hit('impactSoft_heavy_001', .2, 1.1), 900), 90), .6), *[(nrm(p(f, .2, .8)), .42, .01 + i * .09) for i, f in enumerate((880, 1318.5, 1760))], (nrm(hit('metal_hit_02.ogg', .25, .6)), .15)), .18, .10, 5000, .01, 300), 1.0, .4)
    return cut(K.room(mix((hp(lp(hit('impactSoft_heavy_001', .2, 1.1), 900), 90), .6), (nrm(p(880, .16)), .42, .01), (nrm(p(1318.5, .22, .8)), .48, .10), (nrm(hit('metal_hit_02.ogg', .25, .6)), .15)), .18, .10, 5000, .01, 300), .85, .35)
