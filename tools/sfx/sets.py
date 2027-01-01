# 스킨 세트마다 전용 소리: 총마다 발사 세 가지 + 꺼내기 · 살펴보기 · 탄창 · 노리쇠 · 명중 · 처치 · 칼
# 굽는 법은 build.py 참고
# 모두 계산으로 만든 소리. 총소리는 게임의 원래 총소리(무게·거리감)를 바탕으로 세트의 재질·울림·꼬리를 겹쳐 만들고, 크기를 원래 소리에 맞춤
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
Z = dict(side=.8, smg=.75, ar=1, dmr=1.15, mg=1.05, mag=1.15, sg=1.35, sr=1.5, hsr=1.8)
class G: # 총 한 자루: 크기에 따라 높이와 길이가 달라짐
    def __init__(s, id, I): s.id, s.cat, s.quiet, s.iv = id, I['cat'], I['quiet'], I['interval']; s.z = Z.get(s.cat, 1); s.p = s.z ** -.45; s.l = s.z ** .6 * (.8 if s.iv < 120 else 1)
NT = lambda n: 440 * 2 ** ((n - 69) / 12)
SETS = {}
def reg(c): SETS[c.__name__] = c; return c
class Set:
    base = (1, 1, 20000); lay = 1.0; rm = (.16, .16, 5200); frm = (.10, .12, 6000); scale = (72, 76, 79, 84) # 원래 총소리의 (낮은 쪽, 높은 쪽, 막는 높이) · 겹 세기 · 울림 · 장전 울림 · 음
    def __init__(s, K): s.K = K
    # ── 재질: 두드리면 나는 소리 (크기 z 1 = 손바닥만 한 부품) ──
    def mat(s, z=1, d=.12): K = s.K; return K.modal(d, [f / z for f in (1850, 2930, 4210, 5900)], [.014 * z, .010, .007, .005], [1, .7, .5, .35]) + K.tick(d, .003, 2400) * 1.2
    def thud(s, f=150, d=.09, k=1): return s.K.osc(xp(d, f * 1.5, f * .8, .5)) * ad(d, .001, d / 4) * k
    def rub(s, d, a, b, q=1.4, p=.5): return svf(s.K.nz(d), xp(d, a, b), q, 'bp') * bell(d, p, .3)
    def spice(s, k): return [] # 세트만의 덧소리 (장전 단계마다)
    def foley(s, k): # 딸깍 · 탄창 빼기 · 끼우기 · 노리쇠(당겼다 놓기) · 당김 · 닫힘 · 낱발
        if k == 'tick': return s.K.room(mix((s.mat(.5, .05), .8), (s.thud(420, .03), .3)), s.frm[0] * .6, s.frm[1] * .6, s.frm[2])
        if k == 'pull': return s.K.room(mix((s.mat(.8, .08), .5), (s.rub(.09, 1700, 3400), .8, .004), (s.mat(1, .09), .45, .075)), *s.frm)
        if k == 'shut': return s.K.room(mix((s.mat(1.35, .16), 1.0), (s.thud(180, .07), .7), (s.mat(.6, .06), .35, .03), *[(x, a, max(0, (r[0] if r else 0) - .08)) for x, a, *r in s.spice('bolt')]), *s.frm)
        if k == 'out': L = [(s.mat(.7, .08), .5), (s.rub(.12, 1500, 3200), .7, .018), (s.mat(1.1, .1), .32, .105)]
        elif k == 'in': L = [(s.rub(.07, 2600, 1300), .5), (s.mat(1.5, .16), .95, .05), (s.thud(150), .8, .05), (s.mat(.6, .07), .5, .096)]
        elif k == 'bolt': L = [(s.mat(.9, .12), .75), (s.rub(.08, 1800, 3400), .5, .012), (s.mat(1.35, .16), 1.0, .088), (s.thud(190, .06), .5, .088)]
        else: L = [(s.rub(.05, 1600, 2600), .4), (s.mat(.8, .1), .7, .035), (s.thud(240, .05), .35, .035)]
        return s.K.room(mix(*L, *s.spice(k)), *s.frm)
    def hit(s, head=0): return mix((s.mat(.55 if head else .8, .14), 1), (s.thud(320, .04), .5), *( [(s.K.modal(.3, [NT(s.scale[2] + 12), NT(s.scale[2] + 24)], [.09, .05]), .5)] if head else []))
    def swing(s, i=0): K = s.K; d = .26; return K.room(mix((svf(K.nz(d), cv(d, (0, 500), (.42, 2600 + 500 * i), (1, 600)), 1.5, 'bp') * bell(d, .42, .2), 2.2), (svf(K.nz(d), cv(d, (0, 1800), (.42, 6500), (1, 2000)), 2.5, 'bp') * bell(d, .44, .13), .8)), .1, .1)
    def slash(s): K = s.K; return K.room(mix((K.sweep(.12, 5200, 900, 1, .6) * ad(.12, .002, .03), 1.6), (s.thud(130, .14), 1.0, .012), (s.mat(1, .2), .6, .008), (lp(K.nz(.1), 900) * ad(.1, .002, .025), 1.4, .014)), .12, .14)
    def draw(s): K = s.K; return K.room(mix((s.rub(.28, 500, 2200, 1, .6), .8), (s.mat(1, .14), .6, .2), (s.mat(1.4, .16), .9, .31), (s.thud(160), .5, .31)), .14, .16)
    def inspect(s): return s.draw()
    def kill(s): raise NotImplementedError
    def shot(s, g): raise NotImplementedError
    # ── 처치음에 쓰는 낮은 '쿵' ──
    def boom(s, d=.6, a=110, b=36, k=1.6): return sat(s.K.osc(xp(d, a, b, .45)) * ad(d, .002, d / 3.4), k)

@reg
class carbon(Set):
    """경주용 기계: 딱 떨어지는 폭발음 뒤에 터보가 바람을 뱉는 '프슛'"""
    base = (1.0, .9, 15000); lay = 1.45; rm = (.10, .10, 6500)
    def bov(s, d, k=1): K = s.K; fl = 1 - .55 * (.5 + .5 * np.sin(PI2 * np.cumsum(xp(d, 46, 24)) / SR)); return svf(K.nz(d), xp(d, 4200, 1300, .7), .9, 'bp') * fl * ad(d, .012, d / 3.2) * k
    def rev(s, d, *P): K = s.K; f = cv(d, *P) * K.wob(d, 30, .012); x = K.osc(f, 'saw', 30) + .7 * K.osc(f * 1.5, 'saw', 20) + .5 * K.osc(f * .5, 'saw', 30); return sat(lp(svf(x, f * 7, 1.6, 'lp'), 4200) * (1 + .25 * K.nz(d)), 1.8)
    def shot(s, g): K = s.K; d = .13 * g.l; return [(s.mat(.8 * g.z, .07), .55), (s.rev(d, (0, 190 * g.p), (1, 70 * g.p)) * ad(d, .001, d / 3), .42), (s.bov(.26 * g.l), .62, .045 * g.l)]
    def spice(s, k): return {'in': [(s.bov(.16), .5, .07)], 'bolt': [(s.bov(.1), .35, .1)]}.get(k, [])
    def draw(s): K = s.K; return K.room(mix((s.rev(.42, (0, 60), (.55, 210), (.8, 150), (1, 90)) * bell(.42, .5, .3), .5), *[(s.mat(.6, .05), .4, .06 + .045 * i) for i in range(4)], (s.mat(1.3, .15), 1, .34), (s.bov(.3), .8, .36)), .12, .14)
    def inspect(s): return s.K.room(mix((s.rev(.6, (0, 70), (.25, 170), (.4, 100), (.65, 230), (1, 80)) * bell(.6, .5, .4), .6), (s.bov(.3), .7, .5)), .14, .16)
    def kill(s): K = s.K; return K.room(mix((s.boom(.5), 1.0), (s.mat(1.2, .1), .8), (s.rev(.62, (0, 90), (.5, 330), (.56, 210), (.95, 430), (1, 300)) * cv(.62, (0, .1), (.5, .8), (.56, .5), (.95, 1), (1, 0)), .62, .05), (s.bov(.55), 1.3, .66), (s.mat(1, .1), .7, .66)), .3, .28)

@reg
class tiger(Set):
    """맹호: 묵직하게 덮치는 저음과 짧은 으르렁, 처치는 세 줄 발톱"""
    base = (1.18, .85, 11000); rm = (.16, .15, 3800)
    def growl(s, d, P, e, am=33): K = s.K; f = cv(d, *P) * K.wob(d, 55, .10) * K.wob(d, 12, .05); v = K.voice(d, f, ((420, 130, 1.0), (980, 190, .8), (2300, 420, .35)), .5); return sat(nrm(v) * (1 - .62 * (.5 + .5 * np.sin(PI2 * np.cumsum(am * K.wob(d, 14, .25)) / SR))) * e, 2.4)
    def claw(s, d=.13, k=1): K = s.K; return svf(K.nz(d), xp(d, 7000, 1500, .7), 1.6, 'bp') * ad(d, .004, d / 4) * k + K.modal(d, [3100, 4700, 6900], .02) * .12
    def shot(s, g): d = .34 * g.l; return [(s.growl(d, ((0, 128 * g.p), (.3, 96 * g.p), (1, 58 * g.p)), ad(d, .004, d / 3.2)), .62, .004), (s.boom(.2 * g.l, 130 * g.p, 48 * g.p), .5), (s.claw(.07), .5)]
    def spice(s, k): return {'in': [(s.growl(.12, ((0, 90), (1, 60)), ad(.12, .01, .03)), .25, .05)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.growl(.5, ((0, 52), (.6, 84), (1, 60)), bell(.5, .55, .3), 27), .6), (s.claw(.16), .9, .3), (s.mat(1.4, .15), .9, .36), (s.thud(130), .6, .36)), .16, .18)
    def inspect(s): d = .95; return s.K.room(s.growl(d, ((0, 30), (.45, 34), (.52, 26), (1, 29)), bell(d, .5, .42), 24) * .8, .14, .14)
    def swing(s, i=0): return mix((Set.swing(s, i), .8), (s.claw(.16), .6, .06), (s.claw(.14), .4, .09))
    def slash(s): return s.K.room(mix(*[(s.claw(.12), 1.5, .028 * i) for i in range(3)], (s.thud(110, .16), 1.2, .02), (lp(s.K.nz(.1), 900) * ad(.1, .002, .03), 1.5, .02)), .12, .14)
    def kill(s): d = .95; return s.K.room(mix((s.claw(.2), 1.6), (s.claw(.2), 1.5, .075), (s.claw(.24), 1.7, .15), (s.boom(.5, 120, 40), 1.0, .15), (s.growl(d, ((0, 90), (.2, 150), (.5, 136), (1, 54)), cv(d, (0, 0), (.08, .9), (.3, 1), (.7, .5), (1, 0)), 31), .95, .16)), .34, .3, 3400)

@reg
class sakura(Set):
    """벚꽃: 나무를 톡 치는 머리, 거문고 한 음, 꽃잎이 흩어지는 숨소리"""
    base = (.9, .7, 9000); lay = 1.2; rm = (.24, .24, 6000); frm = (.14, .18, 6000); scale = (76, 77, 81, 83, 84, 88)
    def mat(s, z=1, d=.12): K = s.K; return K.modal(d, [840 / z, 1730 / z, 2710 / z, 4100 / z], [.022 * z, .014, .009, .005], [1, .6, .35, .2]) + .25 * K.tick(d, .003, 3000)
    def koto(s, n, d=.7, k=1): K = s.K; f = NT(n); y = K.pluck(d, f, .9965, .7); return (hp(y, 200) * np.minimum(1, T(d) / .0008) * np.exp(-T(d) / (d * .35)) + .25 * K.fm(d, f * 2, 1, .6, d * .2)) * k
    def air(s, d, a=2600, b=6200): K = s.K; return svf(K.nz(d), xp(d, a, b), 1.1, 'bp') * bell(d, .35, .3) * K.wob(d, 22, .5)
    def shot(s, g): K = s.K; n = s.scale[K.r.integers(0, 5)] - (12 if g.z > 1.1 else 0); return [(s.mat(1.25 * g.z, .1), .75), (s.koto(n, .42 * g.l), .5, .003), (s.air(.34 * g.l), .55, .03), (s.boom(.12 * g.l, 170 * g.p, 70 * g.p), .4)]
    def spice(s, k): return {'in': [(s.koto(81, .4), .35, .05)], 'out': [(s.air(.18), .5)], 'bolt': [(s.koto(88, .3), .25, .088)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.air(.5, 1500, 5200), .8), *[(s.koto(n, .7), .55, .08 + .07 * i) for i, n in enumerate((76, 81, 83, 88))], (s.mat(1.3, .15), .7, .36)), .3, .3)
    def inspect(s): return s.K.room(mix((s.air(.8), .5), *[(s.koto(n, .9), .5, t) for n, t in ((84, .0), (83, .16), (81, .32), (76, .56))]), .32, .3)
    def swing(s, i=0): return mix((Set.swing(s, i), .8), (s.air(.3, 2500, 7000), .6))
    def slash(s): return s.K.room(mix((s.mat(1, .12), 1), (s.koto(76, .5), .7, .01), (Set.slash(s), .7)), .16, .18)
    def kill(s): K = s.K; return K.room(mix((s.boom(.45, 130, 58, 1.2), .8), (s.mat(1.6, .2), .7), *[(s.koto(n, 1.1), .62, .02 + .068 * i) for i, n in enumerate((64, 71, 76, 81, 83, 88))], (s.koto(93, 1.2), .5, .44), (s.air(1.1, 1800, 7000), .9, .15)), .5, .38, 6500)

@reg
class ice(Set):
    """빙결: 쩍 갈라지는 얼음, 뒤로 떨어지는 작은 조각들"""
    base = (.95, .8, 12000); lay = 1.35; rm = (.22, .20, 8500); frm = (.14, .16, 9000)
    def mat(s, z=1, d=.14): K = s.K; return K.modal(d, [2350 / z, 3720 / z, 5180 / z, 6900 / z, 8800 / z], [.030 * z, .024, .018, .012, .008], [.8, 1, .7, .5, .3]) + .5 * K.tick(d, .003, 4000)
    def crack(s, d=.06, n=16): K = s.K; return K.grains(d, n, lambda i, u: K.click(.0025 + .002 * K.r.uniform(), 2600) * K.r.uniform(.4, 1.3), 1.2) * 1.6
    def shards(s, d, n, lo=3200, hi=9500): K = s.K; return K.grains(d, n, lambda i, u: K.modal(.14, [f := K.r.uniform(lo, hi), f * 1.47], [.022, .012], [1, .5]) * (1 - .75 * u) * K.r.uniform(.3, 1), .5, .02)
    def shot(s, g): return [(s.crack(.05 * g.l, 18), .8), (s.mat(1.0 * g.z ** .5, .2), .55), (s.shards(.42 * g.l, int(9 * g.l) + 2), .34, .05), (s.boom(.14 * g.l, 150 * g.p, 60 * g.p), .35)]
    def spice(s, k): return {'in': [(s.crack(.06, 9), .4, .05), (s.shards(.2, 3), .3, .08)], 'bolt': [(s.shards(.16, 3), .25, .09)]}.get(k, [])
    def cold(s, d, ns): K = s.K; return sum(K.osc(np.full(N(d), NT(n) * K.r.uniform(.998, 1.002))) + .5 * K.osc(np.full(N(d), NT(n) * 1.003)) for n in ns) * bell(d, .3, .35) / len(ns)
    def draw(s): return s.K.room(mix((s.crack(.3, 22), .55), (s.cold(.6, (81, 88, 93)), .25), (s.crack(.05, 14), 1, .3), (s.mat(1.2, .2), .8, .3), (s.shards(.35, 8), .4, .32)), .26, .28, 9000)
    def inspect(s): return s.K.room(mix((s.cold(.9, (84, 88, 91)), .4), (s.shards(.9, 9), .4)), .34, .32, 9000)
    def slash(s): return s.K.room(mix((s.crack(.05, 20), 1.2), (Set.slash(s), .8), (s.shards(.3, 8), .5, .03)), .16, .18, 9000)
    def kill(s): return s.K.room(mix((s.boom(.55, 120, 38), 1.0), (s.crack(.09, 40), 1.5), (s.mat(1.6, .3), .9), (s.shards(1.0, 34, 2200, 9500), .62, .04), (s.cold(1.3, (76, 81, 83, 88)), .5, .06), (s.K.sweep(.5, 5000, 1500, .8, .6) * ad(.5, .01, .12), .8, .01)), .5, .36, 9000)

@reg
class neon(Set):
    """네온 회로: 위에서 아래로 떨어지는 전자음과 뚝 끊기는 울림"""
    base = (.85, .75, 11000); lay = 1.35; rm = (.06, .06, 7000); scale = (69, 72, 76, 81)
    def mat(s, z=1, d=.09): K = s.K; return K.osc(xp(d, 2600 / z, 1300 / z), 'sq', 9) * ad(d, .0005, .012 * z) * .8 + K.tick(d, .002, 5000) * .8
    def zap(s, d, a, b, c=.5): K = s.K; f = xp(d, a, b, c); x = K.osc(f, 'saw', 24) + .8 * K.osc(f * 1.008, 'saw', 24) + .5 * K.osc(f * .5, 'sq', 12); return svf(x, np.minimum(f * 5 + 500, 14000), 1.5, 'lp') * ad(d, .0008, d / 3)
    def gate(s, d, k=1): K = s.K; return bp(K.nz(d), 900, 7500) * cv(d, (0, 1), (.75, .55), (.86, .5), (.9, 0), (1, 0)) * k
    def shot(s, g): z = s.zap(.15 * g.l, 2600 * g.p, 130 * g.p); return [(z, .6), (s.boom(.16 * g.l, 180 * g.p, 50 * g.p, 1.3), .55), (s.gate(.13 * g.l), .42, .004), (hp(z, 500), .17, .1), (hp(z, 900), .08, .2)]
    def blip(s, n, d=.09, k=1): K = s.K; f = np.full(N(d), NT(n)); return svf(K.osc(f, 'saw', 20) + K.osc(f * 1.006, 'saw', 20), xp(d, 6000, 900), 1.4, 'lp') * ad(d, .001, d / 2.6) * k
    def spice(s, k): return {'out': [(s.blip(76, .07), .35), (s.blip(69, .08), .35, .06)], 'in': [(s.blip(69, .07), .4, .05), (s.blip(81, .1), .4, .11)], 'bolt': [(s.zap(.07, 900, 2600), .3)]}.get(k, [])
    def draw(s): return s.K.room(mix((nrm(svf(s.K.osc(xp(.34, 110, 1400, 1.3), 'saw', 24), xp(.34, 500, 6000), 1.5, 'lp')) * bell(.34, .8, .5), .5), (s.blip(69, .08), .5, .28), (s.blip(76, .08), .5, .35), (s.blip(81, .2), .6, .42), (s.mat(1.2, .1), .6, .42)), .1, .14)
    def inspect(s): return s.K.room(mix(*[(s.blip(n, .1), .5, .09 * i) for i, n in enumerate((81, 76, 72, 69, 76, 84))]), .16, .2)
    def swing(s, i=0): d = .24; K = s.K; f = cv(d, (0, 140), (.45, 420 + 80 * i), (1, 150)); return mix((Set.swing(s, i), .7), (svf(K.osc(f, 'saw', 30), f * 4, 1.6, 'lp') * bell(d, .45, .22), .5))
    def slash(s): return mix((s.zap(.16, 1800, 90), 1), (s.gate(.1), .6), (Set.slash(s), .6))
    def kill(s): K = s.K; a = mix(*[(s.blip(n, .16), .7, .058 * i) for i, n in enumerate((69, 72, 76, 81, 84, 88))], (s.blip(93, .5), .7, .35)); return K.echo(mix((s.boom(.7, 170, 38, 1.5), 1.2), (s.gate(.24), .9), (a, .8, .02)), [(.12, .4, -.7), (.24, .25, .7), (.36, .14, -.5)], 5000)

@reg
class lava(Set):
    """용암: 땅이 울리는 폭발, 바위가 튀고 식으며 치익"""
    base = (1.08, .8, 9000); rm = (.22, .18, 3000); frm = (.12, .14, 3200)
    def mat(s, z=1, d=.14): K = s.K; return K.modal(d, [430 / z, 760 / z, 1290 / z, 2050 / z, 3150 / z], [.020 * z, .016, .011, .007, .004], [1, .9, .7, .5, .3]) + .7 * np.pad(bp(K.nz(.02), 700, 4200) * ad(.02, .0005, .004), (0, max(0, N(d) - N(.02))))[:N(d)] * 2
    def pops(s, d, n): K = s.K; return K.grains(d, n, lambda i, u: bp(K.nz(.03), K.r.uniform(300, 700), K.r.uniform(1100, 2800)) * ad(.03, .0008, .005) * K.r.uniform(.5, 2.4) * (1 - .6 * u), .3)
    def whoomp(s, d, a=900, b=130): K = s.K; return svf(K.nz(d), xp(d, a, b, .6), 1.0, 'lp') * ad(d, .004, d / 3.2) * 2.4
    def hiss(s, d): K = s.K; return hp(K.nz(d), 3800) * bell(d, .3, .35) * np.clip(K.wob(d, 40, .9), 0, 3)
    def shot(s, g): return [(s.whoomp(.34 * g.l, 1500 * g.p, 170 * g.p), .7), (s.boom(.32 * g.l, 105 * g.p, 38 * g.p, 2.2), .36), (s.mat(1.3 * g.z, .12), .5), (s.pops(.34 * g.l, 7), .6, .05), (s.hiss(.36 * g.l), .28, .08)]
    def spice(s, k): return {'in': [(s.hiss(.3), .4, .06), (s.pops(.16, 3), .5, .05)], 'bolt': [(s.pops(.12, 2), .4, .09)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.whoomp(.5, 200, 700) * bell(.5, .6, .3) * 1.5, .9), (s.pops(.5, 9), .8), (s.mat(1.7, .2), 1, .33), (s.thud(100, .14), .8, .33), (s.hiss(.4), .4, .34)), .2, .2, 3200)
    def inspect(s): K = s.K; d = 1.0; bub = K.grains(d, 9, lambda i, u: K.osc(xp(.07, a := K.r.uniform(130, 260), a * 2.1)) * bell(.07, .5, .25) * K.r.uniform(.5, 1), 0); return K.room(mix((bub, .8), (s.whoomp(d, 160, 220) * bell(d, .5, .4) * 3, .7), (s.hiss(.8), .25, .1)), .2, .2, 3000)
    def slash(s): return mix((Set.slash(s), 1), (s.hiss(.4), .6, .03), (s.pops(.2, 5), .7, .02))
    def kill(s): d = 1.3; return s.K.room(mix((s.boom(.9, 105, 27, 2.4), 1.3), (s.whoomp(.8, 1800, 110), 1.2), (s.pops(1.1, 30), .9, .02), (lp(s.K.nz(d), 160) * cv(d, (0, 1), (.4, .7), (1, 0)) * s.K.wob(d, 25, .5) * 4, 1.0), (s.hiss(1.2), .6, .15)), .45, .3, 3200)

@reg
class gold(Set):
    """황금: 묵직하고 짧은 한 방 위에 맑고 깊은 종 울림"""
    base = (1.05, .85, 13000); lay = 1.35; rm = (.26, .22, 7000); frm = (.16, .18, 7500); scale = (72, 76, 79, 83)
    def bel(s, n, d=.7, k=1): K = s.K; f = NT(n); return K.modal(d, [f, f * 2.0, f * 2.41, f * 3.01, f * 4.17, f * 5.43], [d * .32, d * .24, d * .16, d * .12, d * .07, d * .05], [1, .6, .35, .3, .2, .14], .002) * k * .6
    def mat(s, z=1, d=.16): K = s.K; return K.modal(d, [1480 / z, 2960 / z, 3570 / z, 4460 / z, 6170 / z], [.040 * z, .030, .022, .016, .010], [1, .7, .5, .4, .3]) + .4 * K.tick(d, .002, 3500)
    def shot(s, g): n = {1: 72, 2: 79, 0: 76}[int(s.K.r.integers(0, 3))] - (12 if g.z > 1.3 else 0); return [(s.bel(n, .55 * g.l), .42, .002), (s.mat(1.1 * g.z ** .6, .14), .5), (s.boom(.2 * g.l, 125 * g.p, 50 * g.p), .5), (hp(s.K.nz(.3), 7000) * ad(.3, .01, .07), .2, .01)]
    def spice(s, k): return {'in': [(s.bel(84, .4), .3, .05)], 'bolt': [(s.bel(91, .25), .2, .088)], 'out': [(s.bel(79, .25), .16)]}.get(k, [])
    def shim(s, d): K = s.K; return hp(K.nz(d), 6000) * bell(d, .3, .3) * K.wob(d, 60, .4)
    def draw(s): return s.K.room(mix((s.rub(.3, 1800, 4800, 1.2, .7), .6), (s.mat(1.5, .2), .8, .28), (s.bel(72, .9), .5, .28), (s.bel(79, .9), .45, .34), (s.shim(.5), .3, .25)), .36, .32, 7500)
    def inspect(s): return s.K.room(mix(*[(s.bel(n, 1.0), .4, .15 * i) for i, n in enumerate((84, 83, 79, 76))], (s.shim(.9), .2)), .4, .34, 7500)
    def slash(s): return s.K.room(mix((Set.slash(s), .8), (s.bel(79, .7), .6, .006), (s.mat(1, .2), .7)), .2, .22)
    def kill(s): return s.K.room(mix((s.boom(.8, 100, 41, 1.5), 1.1), (s.bel(48, 1.8), .6), *[(s.bel(n, 1.5), .52, .012 + .036 * i) for i, n in enumerate((60, 67, 72, 76, 83, 84))], (s.shim(1.2), .55, .02)), .7, .42, 8000)

@reg
class galaxy(Set):
    """은하: 공간이 휘는 듯 미끄러지는 소리와 넓게 퍼지는 별빛"""
    base = (1.0, .6, 7000); rm = (.34, .30, 6000); frm = (.2, .24, 6000); scale = (74, 76, 81, 86)
    def mat(s, z=1, d=.14): K = s.K; return K.fm(d, 1250 / z, 1.42, 2.2, .022 * z) + .5 * K.fm(d, 2700 / z, 2.1, 1.5, .012)
    def warp(s, d, a, b, c=.5): K = s.K; f = xp(d, a, b, c); m = np.sin(PI2 * np.cumsum(f * .5) / SR) * 1.8 * np.linspace(1, .2, N(d)); return (np.sin(PI2 * np.cumsum(f) / SR + m) + .6 * np.sin(PI2 * np.cumsum(f * 1.012) / SR + m * .8)) * ad(d, .002, d / 3)
    def pad(s, d, ns, p=.4): K = s.K; y = np.zeros((N(d), 2)); [y.__iadd__(np.stack([K.osc(NT(n) * K.wob(d, 5, .004)), K.osc(NT(n) * 1.004 * K.wob(d, 5, .004))], 1)) for n in ns]; return y * (bell(d, p, .35) * (1 + .25 * np.sin(PI2 * 6 * T(d))))[:, None] / len(ns)
    def shot(s, g): return [(s.warp(.26 * g.l, 1100 * g.p, 62 * g.p), .62), (s.boom(.24 * g.l, 120 * g.p, 40 * g.p, 1.3), .5), (s.mat(1, .1), .32), (s.pad(.5 * g.l, (86, 93, 98), .25), .2, .03)]
    def spice(s, k): return {'in': [(s.warp(.18, 300, 90), .4, .05)], 'out': [(s.warp(.16, 180, 520), .3)], 'bolt': [(s.mat(.7, .1), .4, .09)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.K.osc(xp(.42, 80, 620, 1.2)) * bell(.42, .8, .5), .4), (s.pad(.9, (74, 81, 86), .4), .4), (s.warp(.3, 800, 90), .5, .34), (s.mat(1.3, .15), .6, .34)), .4, .36, 6500)
    def inspect(s): return s.K.room(mix((s.pad(1.2, (74, 76, 81, 88), .45), .6), *[(s.mat(.5, .2), .25, t) for t in (.1, .42, .6)]), .5, .4, 6500)
    def swing(s, i=0): d = .28; return mix((Set.swing(s, i), .7), (s.K.osc(cv(d, (0, 160), (.45, 480 + 90 * i), (1, 140))) * bell(d, .45, .22), .4))
    def kill(s): d = .34; r = s.K.osc(xp(d, 90, 900, 1.5)) * np.linspace(0, 1, N(d)) ** 2; return s.K.room(mix((s.warp(.9, 1500, 30, .45), 1.0), (s.boom(1.0, 120, 29, 1.6), 1.2, .01), (s.pad(1.8, (62, 69, 74, 76, 81), .22), .8, .05), (s.mat(1, .2), .5), *[(s.mat(.45, .25), .3, .25 + .11 * i) for i in range(4)]), .8, .44, 6500)

@reg
class aurora(Set):
    """오로라: 목소리처럼 흐르는 화음이 부드럽게 미끄러짐"""
    base = (.9, .6, 7500); rm = (.34, .28, 6500); frm = (.2, .24, 6500); scale = (69, 76, 81, 83)
    def mat(s, z=1, d=.14): K = s.K; return K.modal(d, [1180 / z, 2390 / z, 3620 / z], [.034 * z, .020, .012], [1, .5, .3]) + .2 * K.tick(d, .003, 3000)
    def choir(s, d, f, e, v=0): K = s.K; F = (((620, 110, 1), (1080, 130, .7), (2650, 260, .3)), ((360, 90, 1), (820, 120, .6), (2500, 260, .25)))[v]; y = [sum(K.voice(d, fq * (1 + .006 * np.sin(PI2 * 5.3 * T(d) + k)) * K.r.uniform(.996, 1.004), F, .12) for k in (0, 2.1)) for fq in (f, f * 1.003)]; return nrm(np.stack(y, 1)) * e[:, None]
    def glass(s, d, ns): K = s.K; return sum(K.osc(np.full(N(d), NT(n))) * (1 + .5 * np.sin(PI2 * (3 + i) * T(d) + i)) for i, n in enumerate(ns)) * bell(d, .35, .32) / len(ns)
    def shot(s, g): d = .34 * g.l; return [(s.choir(d, xp(d, 440 * g.p, 300 * g.p), ad(d, .004, d / 3)), .48), (s.mat(1, .12), .45), (s.boom(.18 * g.l, 140 * g.p, 55 * g.p, 1.2), .45), (s.glass(.46 * g.l, (88, 93, 95)), .22, .04), (s.K.sweep(.26 * g.l, 1200, 5200, .9) * bell(.26 * g.l, .3, .3), .5, .01)]
    def spice(s, k): return {'in': [(s.glass(.4, (81, 88)), .4, .05)], 'out': [(s.glass(.3, (76, 83)), .25)], 'bolt': [(s.mat(.6, .12), .3, .09)]}.get(k, [])
    def draw(s): d = .8; return s.K.room(mix((s.choir(d, xp(d, 220, 330), bell(d, .5, .35), 1), .5), (s.glass(.8, (76, 81, 88)), .35), (s.mat(1.2, .16), .7, .34), (s.K.sweep(.5, 700, 5000, .9) * bell(.5, .6, .3), .6)), .44, .36, 7000)
    def inspect(s): d = 1.1; return s.K.room(mix((s.choir(d, cv(d, (0, 330), (.5, 440), (1, 392)), bell(d, .5, .4), 1), .5), (s.glass(1.1, (81, 83, 88)), .35)), .5, .4, 7000)
    def slash(s): return s.K.room(mix((Set.slash(s), .9), (s.glass(.5, (76, 83)), .5)), .24, .24)
    def kill(s): d = 1.4; return s.K.room(mix((s.boom(.7, 110, 41, 1.3), 1.0), (s.mat(1.4, .3), .7), *[(s.choir(d, np.full(N(d), NT(n)), cv(d, (0, 0), (.08, 1), (.4, .7), (1, 0)), i % 2), .42, .02 * i) for i, n in enumerate((57, 64, 69, 71, 76))], (s.glass(1.3, (88, 93, 95, 100)), .4, .1)), .8, .42, 7000)

@reg
class halloween(Set):
    """핼러윈: 빈 상자를 두드리는 소리, 떨리는 휘파람, 처치는 오르간"""
    base = (1.0, .75, 8500); rm = (.34, .26, 3600); frm = (.2, .22, 4000); scale = (69, 72, 76, 80)
    def mat(s, z=1, d=.16): K = s.K; return K.modal(d, [330 / z, 540 / z, 905 / z, 1480 / z, 2600 / z], [.030 * z, .024, .016, .010, .005], [1, .9, .7, .5, .3]) + .35 * K.tick(d, .003, 2000)
    def ghost(s, d, *P, vb=.03): K = s.K; f = cv(d, *P) * (1 + vb * np.sin(PI2 * 7.2 * T(d))); return (K.osc(f) + .22 * K.osc(f * 2) + .08 * K.osc(f * 3)) * bell(d, .4, .3)
    def moan(s, d, f=300): K = s.K; return (svf(K.nz(d), np.full(N(d), f) * K.wob(d, 8, .1), 8, 'bp') + .6 * svf(K.nz(d), np.full(N(d), f * 2.6) * K.wob(d, 8, .1), 9, 'bp')) * bell(d, .4, .3) * 1.6
    def flap(s, d, r=17): K = s.K; return bp(K.nz(d), 300, 2400) * np.clip(np.sin(PI2 * r * T(d)), 0, 1) ** 2 * bell(d, .4, .35) * 2
    def shot(s, g): d = .36 * g.l; return [(s.mat(1.3 * g.z, .18), .85), (s.boom(.2 * g.l, 130 * g.p, 48 * g.p), .5), (s.ghost(d, (0, 980 * g.p), (.3, 700 * g.p), (1, 420 * g.p)), .2, .02), (s.moan(.4 * g.l, 420 * g.p), .6, .04)]
    def spice(s, k): return {'in': [(s.mat(2.2, .2), .5, .05)], 'out': [(s.ghost(.2, (0, 500), (1, 760)), .14)], 'bolt': [(s.moan(.2, 500), .4, .02)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.flap(.5), .9), (s.ghost(.6, (0, 380), (.5, 720), (1, 560)), .22), (s.mat(1.6, .2), 1, .34), (s.mat(.9, .15), .5, .25)), .36, .32, 4000)
    def inspect(s): return s.K.room(mix((s.ghost(1.1, (0, 440), (.3, 660), (.6, 520), (1, 590), vb=.035), .35), (s.moan(1.0, 330), .6)), .5, .4, 4200)
    def swing(s, i=0): return mix((Set.swing(s, i), .8), (s.flap(.26, 24), .6))
    def organ(s, n, d, e): K = s.K; f = NT(n); return sum(a * np.sin(PI2 * f * h * T(d) * (1 + .0006 * K.r.uniform(-1, 1)) + K.r.uniform(0, 6)) for h, a in ((.5, .6), (1, 1), (2, .8), (3, .45), (4, .4), (6, .2), (8, .16))) * e / 3
    def kill(s): d = 1.15; e = cv(d, (0, 0), (.02, 1), (.5, .8), (.7, .4), (1, 0)) * (1 + .12 * np.sin(PI2 * 6.4 * T(d))); return s.K.room(mix((s.boom(.7, 100, 34), 1.0), (s.mat(2.2, .3), 1.0), *[(s.organ(n, d, e), .46, .01) for n in (45, 57, 60, 64, 68)], (s.flap(.7, 15), 1.0, .2), (s.ghost(1.0, (0, 1180), (.35, 830), (1, 330)), .22, .12)), .8, .44, 4200)

@reg
class platinum(Set):
    """플래티넘: 군더더기 없는 한 점. 짧고 맑은 전자기 펄스와 고운 바람"""
    base = (.95, .85, 16000); lay = 1.6; rm = (.14, .14, 9000); scale = (79, 86, 91, 98)
    def mat(s, z=1, d=.10): K = s.K; return K.modal(d, [2620 / z, 5240 / z, 7900 / z], [.020 * z, .010, .006], [1, .45, .25], .001) + .6 * K.tick(d, .002, 5000)
    def pulse(s, d, a, b): K = s.K; return K.osc(xp(d, a, b, .45)) * ad(d, .0006, d / 3.4)
    def air(s, d, a=5200, b=1500): K = s.K; return svf(K.nz(d), xp(d, a, b, .7), 1.0, 'bp') * ad(d, .010, d / 3.2)
    def ping(s, n, d=.4): K = s.K; f = NT(n); return (K.osc(np.full(N(d), f)) + .3 * K.osc(np.full(N(d), f * 2)) + .1 * K.osc(np.full(N(d), f * 3))) * ad(d, .002, d / 4)
    def shot(s, g): return [(s.mat(.9, .06), .6), (s.pulse(.07 * g.l, 2400 * g.p, 210 * g.p), .7), (s.boom(.15 * g.l, 130 * g.p, 56 * g.p, 1.2), .55), (s.air(.28 * g.l), .55, .012), (s.ping(98, .3 * g.l), .07, .01)]
    def spice(s, k): return {'in': [(s.ping(91, .2), .18, .05), (s.ping(98, .25), .18, .1)], 'out': [(s.air(.14), .5)], 'bolt': [(s.ping(98, .15), .12, .088)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.rub(.36, 900, 6000, 1, .6), .9), (s.mat(1.1, .12), .9, .3), (s.ping(86, .5), .28, .3), (s.ping(91, .6), .28, .37)), .22, .24, 9000)
    def inspect(s): return s.K.room(mix((s.rub(.7, 1200, 5200, 1, .5), .6), *[(s.ping(n, .4), .25, .14 * i) for i, n in enumerate((91, 86, 98))]), .28, .28, 9000)
    def slash(s): return s.K.room(mix((Set.slash(s), .9), (s.mat(.8, .12), .8), (s.ping(91, .4), .25)), .16, .18, 9000)
    def kill(s): return s.K.room(mix((s.boom(.6, 130, 44, 1.3), 1.1), (s.pulse(.12, 3000, 180), .9), (s.air(.6, 7000, 1200), 1.0), (s.ping(79, .7), .5, .015), (s.ping(86, 1.2), .55, .125), (s.ping(98, 1.2), .2, .125)), .5, .34, 10000)

@reg
class damascus(Set):
    """다마스커스 사무라이: 큰북 한 번과 칼날이 길게 우는 소리"""
    base = (1.1, .85, 12000); rm = (.24, .20, 6000); frm = (.14, .16, 7000)
    def mat(s, z=1, d=.18): K = s.K; return K.modal(d, [2210 / z, 3370 / z, 4610 / z, 5880 / z, 7310 / z], [.055 * z, .046, .036, .026, .018], [.7, 1, .8, .6, .4]) + .5 * K.tick(d, .002, 3500)
    def taiko(s, d=.5, f=82, k=1): K = s.K; return sat((K.osc(xp(d, f * 1.9, f, .25)) * ad(d, .001, d / 4.5) + .5 * K.modal(d, [f * 1.59, f * 2.14, f * 2.65], [d / 9, d / 12, d / 14]) + .7 * np.pad(bp(K.nz(.03), 500, 3200) * ad(.03, .0006, .006), (0, N(d) - N(.03)))) * k, 1.5)
    def ring(s, d=.8): K = s.K; return K.modal(d, [1870, 2810, 4130, 5570, 7020, 8600], [d * .30, d * .34, d * .26, d * .18, d * .12, d * .08], [.4, 1, .8, .6, .4, .3], .003, .004)
    def saya(s, d=.22): K = s.K; return svf(K.nz(d), xp(d, 1900, 8200, 1.3), 2.4, 'bp') * cv(d, (0, .1), (.7, 1), (.9, .8), (1, 0)) + .25 * svf(K.nz(d), xp(d, 3800, 11000, 1.3), 6, 'bp') * np.linspace(0, 1, N(d))
    def shot(s, g): return [(s.taiko(.34 * g.l, 92 * g.p), .62), (s.mat(1 * g.z ** .5, .2), .42), (s.ring(.6 * g.l), .2, .012)]
    def spice(s, k): return {'in': [(s.taiko(.2, 120), .35, .05)], 'bolt': [(s.ring(.3), .15, .088)], 'out': [(s.saya(.14), .4)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.saya(.3), 1.3, .02), (s.ring(1.0), .5, .3), (s.mat(1, .2), .6, .3), (s.taiko(.3, 100), .4, .32)), .3, .28, 8000)
    def inspect(s): return s.K.room(mix((s.saya(.5), .6), (s.ring(1.1), .35, .45)), .34, .3, 8000)
    def swing(s, i=0): return mix((Set.swing(s, i), 1), (s.ring(.4), .12, .08))
    def slash(s): return s.K.room(mix((s.saya(.1), 1), (Set.slash(s), 1, .02), (s.ring(.5), .4, .03)), .16, .2, 8000)
    def kill(s): return s.K.room(mix((s.saya(.17), 1.4), (s.ring(1.5), .62, .16), (Set.slash(s), 1.0, .15), (s.taiko(.9, 66, 1.3), 1.2, .165), (s.taiko(.5, 92), .7, .44), (s.taiko(.9, 58, 1.3), 1.1, .58)), .55, .34, 7000)

@reg
class obsidian(Set):
    """흑요석 리퍼: 낮게 깔리는 어둠, 큰 낫이 스치는 바람, 먼 종"""
    base = (1.15, .6, 7000); rm = (.36, .26, 3000); frm = (.2, .2, 3600); scale = (62, 65, 69, 74)
    def mat(s, z=1, d=.14): K = s.K; return K.modal(d, [980 / z, 1710 / z, 2640 / z, 4300 / z], [.014 * z, .012, .009, .006], [1, .9, .7, .5]) + .8 * np.pad(bp(K.nz(.012), 1500, 7000) * ad(.012, .0004, .003), (0, max(0, N(d) - N(.012))))[:N(d)] * 2
    def toll(s, f=98, d=1.4): K = s.K; return K.modal(d, [f, f * 2, f * 2.4, f * 3, f * 4.1, f * 5.4, f * 6.8], [d * .45, d * .34, d * .3, d * .2, d * .13, d * .09, d * .06], [.8, 1, .8, .45, .35, .25, .15], .002, .002) * .6
    def scythe(s, d=.34, k=1): K = s.K; return (svf(K.nz(d), cv(d, (0, 260), (.5, 2800), (1, 380)), 2.6, 'bp') * bell(d, .5, .2) * 2.6 + .3 * svf(K.nz(d), cv(d, (0, 2000), (.5, 7600), (1, 2500)), 7, 'bp') * bell(d, .5, .14)) * k
    def dark(s, d, a=60, b=42): K = s.K; return svf(K.osc(xp(d, a, b), 'saw', 40) + K.osc(xp(d, a * 1.01, b * 1.01), 'saw', 40), xp(d, 700, 110), 1.1, 'lp')
    def shot(s, g): d = .34 * g.l; return [(s.mat(1.1 * g.z ** .6, .1), .6), (s.boom(.34 * g.l, 96 * g.p, 31 * g.p, 2), .65), (s.dark(d, 110 * g.p, 50 * g.p) * ad(d, .003, d / 3.2), .5), (s.toll(220 * g.p, .7 * g.l), .16, .02), (s.scythe(.28 * g.l), .28, .05)]
    def spice(s, k): return {'in': [(s.toll(147, .5), .3, .05)], 'out': [(s.scythe(.2), .35)], 'bolt': [(s.mat(.6, .08), .4, .03)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.scythe(.46), 1.0), (s.mat(1.4, .16), .9, .36), (s.toll(110, 1.0), .4, .36)), .5, .34, 3600)
    def inspect(s): return s.K.room(mix((s.scythe(.6), .6, .1), (s.toll(98, 1.2), .35, .3)), .6, .4, 3600)
    def swing(s, i=0): return s.K.room(mix((s.scythe(.3), 1.0)), .14, .14, 4000)
    def slash(s): return s.K.room(mix((Set.slash(s), 1), (s.mat(1.2, .14), .9), (s.toll(147, .5), .25)), .2, .2, 4000)
    def kill(s): d = 1.3; return s.K.room(mix((s.scythe(.34), 1.5), (Set.slash(s), .9, .17), (s.boom(1.0, 96, 27, 2), 1.3, .18), (s.toll(73.4, 2.0), 1.0, .18), (s.toll(110, 1.6), .5, .185), (s.dark(d, 73, 55) * cv(d, (0, 0), (.15, 1), (1, 0)), .5, .18)), .9, .42, 3400)

