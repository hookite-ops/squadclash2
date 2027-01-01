# 세트 소리 둘째 묶음 (sets.py 를 이어 씀)
from synth import *
from sets import Set, reg, NT

@reg
class diamond(Set):
    """다이아몬드: 잘 깎은 유리잔을 치는 듯 맑고 단단한 소리와 반짝임"""
    base = (.95, .85, 15000); lay = 1.45; rm = (.22, .20, 10000); frm = (.14, .16, 11000); scale = (79, 84, 88, 91)
    def mat(s, z=1, d=.16): K = s.K; return K.modal(d, [3120 / z, 4870 / z, 6740 / z, 9150 / z, 12100 / z], [.045 * z, .036, .026, .016, .010], [.9, 1, .7, .45, .3]) + .45 * K.tick(d, .002, 5000)
    def glint(s, d, n, lo=5200, hi=13500): K = s.K; return K.grains(d, n, lambda i, u: K.modal(.12, [K.r.uniform(lo, hi)], [.026], [1]) * K.r.uniform(.3, 1) * (1 - .6 * u), .2, .01)
    def chime(s, n, d=.6): K = s.K; f = NT(n); return K.modal(d, [f, f * 2.76, f * 5.4, f * 8.9], [d * .3, d * .16, d * .08, d * .04], [1, .4, .2, .1], .001)
    def shot(s, g): return [(s.mat(.95 * g.z ** .5, .2), .6), (s.boom(.15 * g.l, 150 * g.p, 60 * g.p, 1.3), .45), (s.glint(.4 * g.l, 12), .36, .012), (s.chime(91 - (7 if g.z > 1.3 else 0), .4 * g.l), .16, .004)]
    def spice(s, k): return {'in': [(s.chime(88, .35), .25, .05), (s.glint(.2, 5), .25, .06)], 'out': [(s.glint(.16, 4), .25)], 'bolt': [(s.chime(96, .2), .18, .088)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.rub(.3, 2600, 9000, 1.6, .7), .6), (s.glint(.5, 18), .5), (s.mat(1.2, .22), .8, .3), *[(s.chime(n, .6), .32, .3 + .05 * i) for i, n in enumerate((84, 88, 91))]), .3, .28, 11000)
    def inspect(s): return s.K.room(mix((s.glint(1.0, 26), .5), *[(s.chime(n, .8), .3, .13 * i) for i, n in enumerate((96, 91, 88, 84, 91))]), .38, .32, 11000)
    def slash(s): return s.K.room(mix((Set.slash(s), .9), (s.mat(1, .2), .9), (s.glint(.3, 10), .5, .01)), .18, .2, 10000)
    def kill(s): return s.K.room(mix((s.boom(.55, 130, 46, 1.3), 1.0), (s.mat(1.5, .35), 1.0), (s.K.grains(.05, 14, lambda i, u: s.K.click(.003, 3500), .5), 1.2), *[(s.chime(n, 1.2), .36, .03 + .045 * i) for i, n in enumerate((72, 79, 84, 88, 91, 96))], (s.glint(1.2, 46), .55, .05)), .55, .38, 11000)

@reg
class atomic(Set):
    """아토믹: 충전됐다가 터지는 전기, 원자로의 낮은 웅웅거림"""
    base = (1.05, .8, 10000); lay = 1.2; rm = (.20, .18, 5200); scale = (67, 71, 74, 79)
    def mat(s, z=1, d=.13): K = s.K; return K.modal(d, [690 / z, 1340 / z, 2270 / z, 3900 / z], [.020 * z, .018, .012, .007], [.9, 1, .7, .45]) + .5 * K.tick(d, .003, 2400)
    def arc(s, d, k=1): K = s.K; b = K.grains(d, int(d * 190) + 4, lambda i, u: K.click(.003, 2200) * K.r.uniform(.2, 1.6) * (1 - .6 * u), .4); h = K.osc(np.full(N(d), 120.), 'saw', 60); return (b * 1.6 + hp(h, 900) * np.clip(K.wob(d, 70, 1.0) - .4, 0, 2) * .5 * ad(d, .001, d / 2)) * k
    def hum(s, d, f=60): K = s.K; return lp(K.osc(np.full(N(d), f), 'saw', 20) + .6 * K.osc(np.full(N(d), f * 2.01), 'saw', 14), 700) * (1 + .25 * np.sin(PI2 * 9 * T(d)))
    def geiger(s, d, n): K = s.K; return K.grains(d, n, lambda i, u: K.modal(.02, [3300], [.002], [1]) + K.tick(.02, .002, 3000), 0)
    def shot(s, g): d = .22 * g.l; return [(s.mat(1.2 * g.z, .12), .5), (s.boom(.26 * g.l, 140 * g.p, 40 * g.p, 2), .6), (s.K.osc(xp(d, 900 * g.p, 90 * g.p, .5), 'sq', 14) * ad(d, .001, d / 4), .28), (s.arc(.24 * g.l), .5, .012), (s.hum(.4 * g.l) * ad(.4 * g.l, .01, .1), .35, .01)]
    def spice(s, k): return {'in': [(s.hum(.3) * bell(.3, .4, .3), .5, .05), (s.arc(.1), .35, .06)], 'out': [(s.geiger(.15, 5), .4)], 'bolt': [(s.arc(.08), .35, .088)]}.get(k, [])
    def draw(s): d = .6; return s.K.room(mix((s.hum(d) * bell(d, .6, .35), .8), (s.K.osc(xp(.5, 90, 620, 1.4)) * bell(.5, .8, .4), .25), (s.arc(.16), .7, .34), (s.mat(1.6, .18), 1, .34), (s.geiger(.4, 9), .3)), .22, .22, 4800)
    def inspect(s): d = 1.0; return s.K.room(mix((s.hum(d) * bell(d, .5, .4), .8), (s.geiger(d, 18), .4), (s.arc(.12), .35, .62)), .2, .2, 4800)
    def slash(s): return mix((Set.slash(s), .9), (s.arc(.2), .9))
    def kill(s): K = s.K; d = 1.2; w = K.osc(cv(d, (0, 180), (.3, 62), (1, 48)), 'saw', 40); w = svf(w, cv(d, (0, 4000), (.25, 900), (1, 260)), 1.3, 'lp') * cv(d, (0, 1), (.4, .6), (1, 0)) * (1 + .5 * np.sin(PI2 * np.cumsum(xp(d, 26, 7)) / SR)); return K.room(mix((K.osc(xp(.13, 140, 1700, 1.5)) * np.linspace(0, 1, N(.13)) ** 2, .5), (s.boom(.9, 150, 29, 2.4), 1.3, .13), (K.sweep(.7, 4200, 200, .8, .5) * ad(.7, .003, .16), 2.0, .13), (w, .55, .13), (s.arc(.5), .8, .16), (s.geiger(.6, 12), .25, .6)), .6, .36, 4600)

@reg
class orion(Set):
    """오리온: 별 세 개의 세 음, 활시위가 튕기고 살이 날아가는 소리"""
    base = (.9, .7, 12000); lay = 1.35; rm = (.26, .24, 8000); frm = (.16, .18, 8500); scale = (74, 78, 81, 86)
    def mat(s, z=1, d=.13): K = s.K; return K.modal(d, [1560 / z, 3110 / z, 4990 / z], [.030 * z, .018, .010], [1, .55, .3]) + .4 * K.tick(d, .002, 3800)
    def bow(s, d, f, k=1): K = s.K; t = T(d); y = K.pluck(d, f, .9975, .9); return (sat(hp(y, 90), 2) * np.exp(-t / (d / 4)) + .5 * K.osc(f * (1 + .6 * np.exp(-t / .012))) * np.exp(-t / (d / 5))) * k
    def star(s, n, d=.5): K = s.K; f = NT(n); return (K.osc(np.full(N(d), f)) + .35 * K.osc(np.full(N(d), f * 2.003)) + .15 * K.osc(np.full(N(d), f * 3.01))) * ad(d, .003, d / 4)
    def fly(s, d, a=6500, b=1700): K = s.K; return svf(K.nz(d), xp(d, a, b, .8), 2.2, 'bp') * ad(d, .008, d / 3)
    def shot(s, g): n = s.scale[int(s.K.r.integers(0, 3))] + 12; return [(s.bow(.3 * g.l, 150 * g.p), .6), (s.mat(.9, .1), .42), (s.fly(.26 * g.l), .75, .006), (s.star(n, .34 * g.l), .15, .012), (s.boom(.14 * g.l, 150 * g.p, 58 * g.p, 1.2), .4)]
    def spice(s, k): return {'in': [(s.star(86, .3), .25, .05)], 'out': [(s.fly(.14, 2400, 5200), .5)], 'bolt': [(s.bow(.16, 260), .3, .088)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.rub(.34, 700, 2600, 3, .7), .7), (s.bow(.4, 196), .5, .3), (s.mat(1.2, .15), .7, .32), *[(s.star(n, .6), .3, .32 + .08 * i) for i, n in enumerate((81, 86, 93))]), .36, .32, 8500)
    def inspect(s): return s.K.room(mix(*[(s.star(n, 1.0), .36, .22 * i) for i, n in enumerate((93, 86, 90))], (s.rub(.9, 1500, 4500, 2, .5), .3)), .5, .4, 8500)
    def slash(s): return s.K.room(mix((Set.slash(s), .9), (s.fly(.2), .9), (s.star(86, .4), .3)), .18, .2, 8500)
    def kill(s): return s.K.room(mix((s.bow(.6, 98), .9), (s.fly(.4, 8000, 1200), 1.3, .01), (s.boom(.7, 120, 37, 1.4), 1.1, .1), *[(s.star(n, 1.3), .5, .1 + .12 * i) for i, n in enumerate((74, 81, 86))], (s.star(93, 1.2), .35, .46), (s.star(98, 1.0), .18, .5)), .6, .4, 9000)

@reg
class darkmatter(Set):
    """다크 매터: 소리가 안으로 빨려 들었다가 낮게 꺼지는 진공"""
    base = (1.12, .5, 5200); rm = (.30, .22, 2600); frm = (.18, .18, 3200); scale = (62, 63, 69, 74)
    def mat(s, z=1, d=.13): K = s.K; return K.modal(d, [620 / z, 1130 / z, 1870 / z, 3050 / z], [.020 * z, .016, .011, .007], [1, .8, .6, .4]) + .4 * lp(K.tick(d, .004, 1500), 6000)
    def suck(s, d, k=1): K = s.K; e = np.linspace(0, 1, N(d)) ** 2.6; return (svf(K.nz(d), xp(d, 300, 3800, 1.4), 1.3, 'bp') * 2 + .5 * K.osc(xp(d, 60, 260, 1.6))) * e * k
    def deep(s, d, a, b, k=2.2): K = s.K; f = xp(d, a, b, .45); return sat((K.osc(f) + .5 * K.osc(f * 1.5) * ad(d, .001, d / 8)) * ad(d, .002, d / 3.2), k)
    def ringmod(s, d, f=210): K = s.K; return K.osc(xp(d, f, f * .55)) * K.osc(xp(d, f * 2.71, f * 1.9)) * ad(d, .003, d / 3.4)
    def shot(s, g): return [(s.mat(1.1 * g.z ** .6, .1), .5), (s.deep(.32 * g.l, 190 * g.p, 32 * g.p), .7), (s.ringmod(.26 * g.l, 300 * g.p), .42, .004), (s.suck(.16 * g.l), .32, .07 * g.l)]
    def spice(s, k): return {'in': [(s.deep(.2, 130, 44), .5, .05)], 'out': [(s.suck(.14), .5)], 'bolt': [(s.ringmod(.12, 420), .35, .088)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.suck(.36), .9), (s.deep(.4, 120, 36), .8, .35), (s.mat(1.4, .15), .9, .35), (s.ringmod(.5, 160), .4, .35)), .34, .28, 3000)
    def inspect(s): d = 1.1; return s.K.room(mix((s.K.osc(s.K.wob(d, 3, .05) * 73) * s.K.osc(s.K.wob(d, 2, .04) * 197) * bell(d, .5, .4), .8), (s.suck(.5), .4, .2)), .4, .34, 2600)
    def swing(s, i=0): return mix((Set.swing(s, i), .8), (s.suck(.16), .5), (s.deep(.16, 110, 50), .3, .1))
    def slash(s): return mix((Set.slash(s), .9), (s.deep(.24, 170, 40), .7, .01), (s.ringmod(.16, 400), .5))
    def kill(s): d = 1.3; return s.K.room(mix((s.suck(.3), 1.7), (s.deep(d, 210, 24, 3), 1.5, .31), (lp(s.K.nz(.3), 1800) * ad(.3, .001, .05), 2.0, .31), (s.ringmod(1.0, 190), .6, .31), (s.K.osc(s.K.wob(d, 4, .01) * 73.4, 'saw', 12) * cv(d, (0, .6), (.3, .5), (1, 0)), .25, .33)), .8, .4, 2600)

@reg
class crimson(Set):
    """크림슨 메카: 유압과 모터, 두꺼운 장갑판이 맞물리는 소리"""
    base = (1.12, .95, 14000); lay = 1.45; rm = (.14, .14, 5000); frm = (.12, .14, 5200)
    def mat(s, z=1, d=.16): K = s.K; return K.modal(d, [510 / z, 870 / z, 1390 / z, 2240 / z, 3480 / z, 5100 / z], [.032 * z, .026, .020, .014, .009, .006], [.8, 1, .9, .7, .5, .35]) + .6 * K.tick(d, .003, 2200)
    def servo(s, d, a, b, k=1): K = s.K; f = xp(d, a, b) * K.wob(d, 40, .008); x = K.osc(f, 'saw', 30) + .5 * K.osc(f * 2.02, 'sq', 16); return svf(x, f * 4.2, 2.0, 'bp') * np.minimum(1, T(d) / .02) * np.minimum(1, (d - T(d)) / .025) * k
    def psh(s, d, k=1): K = s.K; return hp(svf(K.nz(d), xp(d, 7000, 2600), .8, 'bp'), 1200) * ad(d, .004, d / 3.4) * 1.6 * k
    def shot(s, g): return [(s.mat(1.15 * g.z, .16), .68), (s.boom(.2 * g.l, 125 * g.p, 44 * g.p, 2.4), .6), (s.servo(.11 * g.l, 1500 * g.p, 700 * g.p), .22, .03), (s.psh(.16 * g.l), .42, .035)]
    def spice(s, k): return {'out': [(s.servo(.12, 500, 980), .35)], 'in': [(s.mat(2.0, .2), .7, .05), (s.psh(.2), .5, .1)], 'bolt': [(s.servo(.07, 800, 1400), .3, .012)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.servo(.2, 320, 760), .42), (s.mat(1.0, .12), .6, .19), (s.servo(.13, 620, 1100), .36, .22), (s.mat(1.9, .22), 1.1, .36), (s.thud(110, .14), .9, .36), (s.psh(.26), .6, .39)), .18, .2, 5000)
    def inspect(s): return s.K.room(mix((s.servo(.3, 360, 620), .4), (s.mat(.9, .1), .5, .3), (s.servo(.24, 700, 430), .4, .42), (s.mat(1.3, .14), .6, .66), (s.psh(.2), .35, .68)), .18, .2, 5000)
    def swing(s, i=0): return mix((Set.swing(s, i), .9), (s.servo(.14, 700 + 150 * i, 1500), .22))
    def kill(s): return s.K.room(mix((s.servo(.16, 260, 1300), .5), (s.boom(.8, 130, 30, 3), 1.4, .15), (s.mat(2.6, .4), 1.3, .15), (s.mat(1.4, .25), .8, .152), (s.psh(.6), 1.2, .2), (s.mat(1.7, .25), .9, .47), (s.thud(90, .2), 1.0, .47)), .45, .32, 4600)

@reg
class dragon(Set):
    """흑룡: 목구멍 깊은 데서 불길이 솟는 발사음, 비늘이 맞물리는 금속음"""
    base = (1.2, .7, 8500); lay = 1.2; rm = (.24, .20, 3800); frm = (.14, .16, 5000)
    def mat(s, z=1, d=.15): K = s.K; return K.modal(d, [760 / z, 1430 / z, 2380 / z, 3710 / z], [.026 * z, .020, .013, .008], [.9, 1, .8, .5]) + .5 * K.tick(d, .003, 2600)
    def scales(s, d, n): K = s.K; return K.grains(d, n, lambda i, u: K.modal(.05, [f := K.r.uniform(2200, 4200), f * 1.63], [.009, .005], [1, .6]) * K.r.uniform(.5, 1), 0)
    def fire(s, d, k=1): K = s.K; e = ad(d, .012, d / 3); return (svf(K.nz(d), xp(d, 1500, 260, .7), 1.0, 'lp') * 2.6 + .6 * svf(K.nz(d), xp(d, 3400, 1100), .9, 'bp')) * np.clip(K.wob(d, 26, .55), .1, 2) * e * k
    def throat(s, d, a, b): K = s.K; f = xp(d, a, b) * K.wob(d, 30, .06); v = K.voice(d, f, ((240, 90, 1), (560, 140, .8), (1250, 300, .4)), .6); return sat(nrm(v) * (1 - .5 * (.5 + .5 * np.sin(PI2 * np.cumsum(27 * K.wob(d, 10, .2)) / SR))), 2.2)
    def shot(s, g): d = .36 * g.l; return [(s.mat(1.1 * g.z ** .7, .12), .5), (s.fire(d), .62, .004), (s.throat(d, 92 * g.p, 50 * g.p) * ad(d, .006, d / 3), .38, .004), (s.boom(.26 * g.l, 115 * g.p, 38 * g.p, 2), .55)]
    def spice(s, k): return {'in': [(s.fire(.24), .4, .06)], 'out': [(s.scales(.12, 6), .4)], 'bolt': [(s.scales(.08, 4), .4, .01)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.scales(.4, 24), .7), (s.fire(.55) * 1, .6, .28), (s.mat(1.7, .2), 1, .34), (s.throat(.6, 46, 58) * bell(.6, .5, .3), .4, .1)), .24, .24, 4200)
    def inspect(s): d = 1.0; return s.K.room(mix((s.throat(d, 42, 36) * bell(d, .5, .4), .5), (s.scales(.9, 30), .4)), .24, .22, 4000)
    def slash(s): return mix((Set.slash(s), 1), (s.fire(.3), .8, .01))
    def kill(s): d = 1.25; K = s.K; v = s.throat(d, 62, 44) * cv(d, (0, 0), (.1, 1), (.5, .8), (1, 0)); return K.room(mix((s.scales(.12, 12), .8), (s.boom(.9, 110, 28, 2.4), 1.3, .06), (s.fire(1.1), 1.7, .06), (v, .6, .08), (s.mat(2.4, .35), .9, .06), (lp(K.nz(d), 200) * K.wob(d, 20, .5) * cv(d, (0, 1), (1, 0)) * 4, .7, .06)), .6, .36, 3600)

@reg
class phoenix(Set):
    """불사조: 활활 타오르는 바람과 위로 솟는 맑은 음"""
    base = (1.0, .75, 11000); rm = (.24, .22, 6000); frm = (.14, .16, 6500); scale = (74, 78, 81, 86)
    def mat(s, z=1, d=.15): K = s.K; return K.modal(d, [1120 / z, 2250 / z, 3480 / z, 5150 / z], [.034 * z, .024, .015, .009], [1, .7, .5, .3]) + .4 * K.tick(d, .003, 3000)
    def flare(s, d, a=500, b=4200, p=.3): K = s.K; return svf(K.nz(d), cv(d, (0, a), (p, b), (1, a * 1.4)), 1.0, 'bp') * np.clip(K.wob(d, 30, .5), .1, 2) * bell(d, p, .3) * 2.4
    def embers(s, d, n): K = s.K; return K.grains(d, n, lambda i, u: K.click(.002 + .002 * K.r.uniform(), 2500) * K.r.uniform(.2, 1.3) * (1 - .5 * u), .2)
    def call(s, d, *P): K = s.K; f = cv(d, *P) * (1 + .010 * np.sin(PI2 * 9 * T(d))); return (K.osc(f) + .35 * K.osc(f * 2) + .18 * K.osc(f * 3) + .08 * K.osc(f * 4)) * bell(d, .35, .3)
    def shot(s, g): d = .34 * g.l; return [(s.mat(1.0 * g.z ** .6, .13), .5), (s.flare(d, 420 * g.p, 3600 * g.p, .12), .7), (s.embers(.34 * g.l, 12), .45, .03), (s.call(.26 * g.l, (0, 720 * g.p), (.4, 1480 * g.p), (1, 1250 * g.p)), .16, .008), (s.boom(.22 * g.l, 130 * g.p, 46 * g.p), .5)]
    def spice(s, k): return {'in': [(s.flare(.24), .5, .05), (s.embers(.2, 4), .35, .06)], 'out': [(s.embers(.12, 4), .35)], 'bolt': [(s.call(.14, (0, 1100), (1, 1700)), .15, .09)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.flare(.6, 350, 3800, .6), 1), (s.embers(.5, 14), .5, .15), (s.call(.5, (0, 590), (.6, 1180), (1, 1175)), .22, .2), (s.mat(1.4, .18), .8, .36)), .28, .28, 6500)
    def inspect(s): return s.K.room(mix((s.flare(1.0, 300, 1700, .5), .7), (s.embers(1.0, 20), .5), (s.call(.7, (0, 880), (.3, 1180), (.6, 1100), (1, 1318)), .2, .25)), .36, .32, 6500)
    def slash(s): return mix((Set.slash(s), 1), (s.flare(.3, 600, 4500, .2), .9), (s.embers(.3, 8), .5, .03))
    def kill(s): d = 1.1; return s.K.room(mix((s.boom(.7, 125, 36, 1.7), 1.2), (s.flare(1.2, 350, 4200, .18), 1.7), (s.embers(1.2, 40), .7, .05), (s.mat(1.8, .3), .6), (s.call(d, (0, 740), (.22, 1480), (.45, 1397), (1, 1760)), .42, .05), (s.call(d, (0, 370), (.22, 740), (.45, 698), (1, 880)), .36, .05), *[(s.K.modal(1.0, [NT(n), NT(n) * 2], [.3, .15]), .22, .2 + .06 * i) for i, n in enumerate((74, 78, 81, 86))]), .55, .38, 6800)

@reg
class aqua(Set):
    """아쿠아 상어: 물속에서 터지는 묵직한 압력과 기포"""
    base = (1.15, .55, 5200); rm = (.28, .24, 2800); frm = (.16, .2, 3600); scale = (69, 74, 76, 81)
    def mat(s, z=1, d=.14): K = s.K; t = T(d); f = 900 / z; return K.osc(f * (1 + .5 * np.exp(-t / .010))) * np.exp(-t / (.024 * z)) + .5 * K.modal(d, [1750 / z, 2900 / z, 4300 / z], [.016, .010, .006]) + .35 * K.tick(d, .003, 2600)
    def bub(s, d, n, lo=260, hi=1300): K = s.K; return K.grains(d, n, lambda i, u: (lambda f, l: K.osc(f * (1 + .9 * np.linspace(0, 1, N(l)) ** 2)) * ad(l, .002, l / 3))(K.r.uniform(lo, hi), K.r.uniform(.025, .08)) * K.r.uniform(.4, 1) * (1 - .5 * u), .3)
    def surge(s, d, a=1800, b=260, k=1): K = s.K; return svf(K.nz(d), xp(d, a, b, .7), 1.1, 'lp') * ad(d, .008, d / 3.2) * 2.2 * k
    def sonar(s, d, f=980): K = s.K; return (K.osc(np.full(N(d), f)) + .3 * K.osc(np.full(N(d), f * 1.5))) * ad(d, .004, d / 4)
    def shot(s, g): return [(s.mat(1.2 * g.z ** .6, .1), .55), (s.boom(.3 * g.l, 125 * g.p, 36 * g.p, 2), .7), (s.surge(.32 * g.l, 2400 * g.p, 220 * g.p), .6, .002), (s.bub(.32 * g.l, 7), .42, .05)]
    def spice(s, k): return {'in': [(s.bub(.2, 4), .4, .06), (s.surge(.16, 1500, 400), .4, .05)], 'out': [(s.surge(.16, 500, 1900), .4)], 'bolt': [(s.bub(.12, 2, 700, 1500), .35, .09)]}.get(k, [])
    def draw(s): return s.K.room(mix((s.surge(.5, 300, 2200) * bell(.5, .7, .4) * 2, .8), (s.bub(.5, 10), .5), (s.mat(1.5, .18), .9, .35), (s.boom(.3, 110, 42), .6, .35), (s.sonar(.6), .16, .38)), .34, .3, 3600)
    def inspect(s): return s.K.room(mix((s.sonar(1.0), .4), (s.sonar(.9, 1470), .14, .3), (s.bub(1.0, 14), .4)), .6, .46, 3800)
    def swing(s, i=0): return mix((lp(Set.swing(s, i), 4200), 1), (s.surge(.24, 700, 1500) * bell(.24, .5, .3), .6))
    def slash(s): return mix((Set.slash(s), .9), (s.surge(.26), .9), (s.bub(.24, 6), .5, .02))
    def kill(s): d = 1.2; return s.K.room(mix((s.boom(1.0, 120, 26, 2.4), 1.5), (s.surge(1.0, 3600, 150), 1.5), (hp(s.K.nz(.5), 2500) * ad(.5, .004, .09), 1.2, .01), (s.bub(1.1, 34), .7, .08), (s.sonar(1.3, 740), .34, .12), (s.sonar(1.2, 1110), .2, .2)), .7, .42, 3400)
