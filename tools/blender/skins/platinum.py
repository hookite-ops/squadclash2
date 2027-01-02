# 플래티넘 프라임 세트: 백금으로 빚은 날개와 칼날을 소재로 한 총. 군더더기 없이 몸통을 비스듬히 가른 선 · 앞덮개 = 포개진 세 날 · 총구 = 갈라진 두 날 · 개머리판 = 뒤로 젖힌 날개 한 장
from chassis import *
EY = 'glow_eye'
class Platinum(Theme):
    id = 'platinum'; acc = '#7fdcff'; TRIG = 'K2'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#e3e8ee', '#d3dae3', r=.2, m=.35, micro='satin', wear=('#ffffff', .18, .6, .4), grime=('#6f7d8e', .5), rub=1.04); paint('I', 'brass', '#c3cedb', '#b2bfce', r=.16, m=1, wear=('#ffffff', .14, 1, .4), grime=('#4f5d6d', .55), rub=1.06); paint('K', 'cerk', '#23282f', '#1d2127', r=.3, wear=('#7d8896', .24, .4, .4), grime=('#0a0c0f', .5), rub=1.25); paint('K2', 'gm2', '#57616d', '#4d5661', r=.24, m=.85, wear=('#c3ccd6', .2, 1, .5), grime=('#1a1f25', .55), rub=1.14); SPEC['ink'].update(col='#2b323b', c2='#2b323b', under='#d3dae3')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=3.4 if not d else 2.4, n=5)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .80, z, zt - 6, .42, 20)), (y0 + 30, (hw * .98, z, zt - .6, .40, 23)), (y0 + (y1 - y0) * .6, (hw, z, zt, .40, 24)), (y1, (hw * .90, z, zt - 2, .42, 21))]
    def slash(s, g): # 비스듬히 가로지르는 가는 틈
        y0, y1, zb, zt, hw = g.rc; z = g.split[-1][1]; k = g.key; o = {'mist': (y1 - 30, 46), 'falcon': (y1 - 34, 52)}.get(k); 
        if not o: return []
        a, L = o; h = zt - z; P = lambda y, u: (y, z + h * u); return [ccw([P(a + 20, .30), P(a + 24, .30), P(a - L + 4, .80), P(a - L - 6, .80)])]
    def rec_pat(s, g): return s.slash(g)
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[-1][1]; add(prism([(y0 + 10, z - 2), (y0 + 50, z - 9), (y1 - 40, z - 9), (y1 - 3, z - 3), (y1 - 3, z - 1), (y0 + 10, z - 1)], -g.lhw - 1.2, g.lhw + 1.2, 'I', 'x', ch=1.2))
    def wing(s, P, x0, x1, mat='A', ch=(3.0, 2.0), side=1): return prism(P, *sorted((side * x0, side * x1)), mat, 'x', ch=(.3 if side < 0 else ch), ch0=(ch if side < 0 else .3))
    def fore(s, g):
        """옆마다 포개진 긴 날 셋, 앞으로 갈수록 뾰족하게"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; h = zt - zb; L = y1 - y0; c = s.hull([(y0, (hw * .84, zb + 3, zt - 2, .5, 14, .5, 14)), (y0 + L * .5, (hw * .78, zb + 5, zt - 4, .5, 14, .5, 14)), (y1 - 10, (hw * .62, zb + h * .22, zt - h * .20, .5, 11, .5, 11))], 'K', .8); cut(c, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(c)
        B = [([(0, .80), (.02, 1.0), (.66, 1.0), (.84, .90), (1.0, .70), (.62, .74), (.10, .70)], 0, 1.0), ([(0, .64), (.10, .66), (.60, .70), (.985, .62), (.80, .44), (.48, .36), (0, .34)], .05, 1.10), ([(0, .28), (.46, .30), (.90, .40), (.70, .16), (.44, .0), (.02, .0)], 0, .98)]
        for P, _, w in B:
            for q in (-1, 1): Q = ccw([(y0 + L * u, zb + h * v) for u, v in P]); o = prism(Q, *sorted((q * hw * .50, q * hw * w)), 'A', 'x', ch0=((5.6, 2.6) if q < 0 else .4), ch=((5.6, 2.6) if q > 0 else .4)); cut(o, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(o)
        top = prism(ccw([(-hw * .52, y0), (-hw * .52, y0 + L * .62), (-hw * .22, y0 + L * .90), (hw * .22, y0 + L * .90), (hw * .52, y0 + L * .62), (hw * .52, y0)]), zt - 7, zt - .2, 'A', 'z', ch=2.2); add(top); bot = prism(ccw([(-hw * .52, y0), (-hw * .52, y0 + L * .44), (0, y0 + L * .76), (hw * .52, y0 + L * .44), (hw * .52, y0)]), zb, zb + 7, 'A', 'z', ch0=2.2); add(bot)
        for q in (-1, 1): glow(prism(taper([(y0 + 5, zb + h * .315), (y0 + L * .46, zb + h * .335), (y0 + L * .86, zb + h * .44)], [1.6, 1.8, 0]), *sorted((q * hw * .80, q * hw * .90)), 'x', 'x'), 'core', 'glow_acc')
        add(lathe([(y0, 9.4), (y1 - 2, 9.4), (y1, 10.8), (y1 + 3, 10.8), (y1 + 4, 9.6)], 'K2', (0, Z), 'y', 40))
    def band(s, g): y0, y1, r = g.bar; L = y1 - y0; m = y0 + L * .5; add(lathe([(m - 16, r + .2), (m - 10, r + 2.2), (m + 10, r + 2.2), (m + 16, r + .2)], 'I', (0, g.Z), seg=44)) if L > 50 else None
    def prong(s, Z, y0, y1, r, R, rb=6.2): # 위아래로 갈라진 두 날
        L = y1 - y0; add(lathe([(y0 - 2, r * .86), (y0, r), (y0 + L * .34, r), (y0 + L * .40, r - 1), (y0 + L * .74, rb + 2), (y0 + L * .76, rb + 1), (y0 + L * .76, rb), (y0 + 8, rb - .6)], 'K2', (0, Z), 'y', 40, caps=False)); glow(lathe([(y0 + 9, rb - .5), (y0 + 9.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        for q in (-1, 1): P = ccw([(y0 - 8, Z + q * (r - 1)), (y0 + L * .08, Z + q * (R + 1.5)), (y0 + L * .55, Z + q * (R + 2.4)), (y1 + 4, Z + q * (rb + 3.0)), (y1 + 2, Z + q * (rb + 1.6)), (y0 + L * .62, Z + q * (rb + 2.6)), (y0 + L * .30, Z + q * (r - 1.6))]); add(prism(P, -R * .50, R * .50, 'A', 'x', ch=(3.2, 2.2), ch0=(3.2, 2.2))); glow(prism(ccw([(y0 + L * .42, Z + q * (r - .8)), (y0 + L * .66, Z + q * (rb + 2.3)), (y1 - 3, Z + q * (rb + 1.3)), (y0 + L * .64, Z + q * (rb + 1.4))]), -R * .2, R * .2, 'x', 'x'), 'core', 'glow_acc')
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]; Z = g.Z
        if k == 'mist': # 날이 감싼 소음기
            L = y1 - y0; add(lathe([(y0 - 1, R * .6), (y0, R * .82), (y1 - 3, R * .74), (y1, R * .6), (y1, 6.4), (y1 - 10, 5.8)], 'K', (0, Z), 'y', 44, caps=False)); glow(lathe([(y1 - 9, 5.9), (y1 - 8.9, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
            for a in (90, 210, 330): add(plate(Z, a, [(y0 + 3, R * .80, 50), (y0 + 10, R * .88, 53), (y0 + L * .5, R * .90, 51), (y0 + L * .80, R * .84, 34), (y1 + 1, R * .70, 3)], 'A', 2.6, 11)); add(plate(Z, a + 60, [(y0 + L * .36, R * .74, 2), (y0 + L * .62, R * .78, 20), (y1 - 8, R * .72, 27), (y1 - 4, R * .66, 26)], 'I', 1.8, 9))
            [glow(plate(Z, a + 60, [(y0 + 12, R * .80, 1.8), (y0 + L * .34, R * .80, 2.2)], 'x', .8, 3), 'core', 'glow_acc') for a in (90, 210, 330)]
        else: s.prong(Z, y0, y1, R * .86, R * 1.05)
    # ── 개머리판: 날개 한 장 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); add(prism([N(0, .56), N(.16, .60), N(.34, .74), N(.34, .88), N(.14, 1.0), N(0, .99)], -hw + .8, hw - .8, 'K', 'x', ch=(4, 3), ch0=(4, 3)))
        U = ccw([N(.06, 1.0), N(.20, .80), N(.50, .74), N(.90, .66), N(1.0, .70), N(1.0, .98), N(.90, 1.015), N(.40, 1.0)]); M = ccw([N(.17, .74), N(.46, .66), N(.80, .46), N(.95, .40), N(.985, .62), N(.60, .68), N(.34, .72)]); D = ccw([N(.14, .66), N(.36, .56), N(.66, .16), N(.84, .0), N(.97, .02), N(.985, .32), N(.88, .36), N(.66, .46), N(.40, .62)])
        for P, w, c in ((U, hw, (6, 3.4)), (M, hw * .84, (4.4, 3)), (D, hw * .96, (6, 3.4))): add(prism(P, -w, w, 'A', 'x', ch=c, ch0=c))
        add(prism([N(.30, .70), N(.92, .64), N(.92, .40), N(.60, .58)], -hw * .34, hw * .34, 'K', 'x', ch=1)); [glow(prism(taper([N(.24, .755), N(.52, .705), N(.90, .645)], [0, 1.5, 1.2]), *sorted((q * hw * .5, q * hw * .74)), 'x', 'x'), 'glow', 'glow_acc') for q in (-1, 1)]
        add(prism(rp([N(.975, .02, 6), N(1.025, .04, 7), N(1.03, .95, 8), N(.985, .98, 5)], 0, 4), -hw * .9, hw * .9, 'K', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 길고 비스듬한 창 하나
        L = b - a; F = lambda d: ccw([m.p(a + 3 + d * 2, 6.4 - d), m.p(a + L * .62, 6.4 - d), m.p(b - 3 - d * 2, -5.4 + d), m.p(a + L * .36, -5.4 + d)]); return [F(0)], [F(1.1)]
    # ── 권총 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .88, 38, zt - 4, .44, 15)), (y0 + 12, (hw, 38, zt - .4, .42, 17)), (y1 - 30, (hw, 38, zt, .42, 17)), (y1, (hw * .84, 38, zt - 4.4, .44, 14))]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y0 + 60, zb), (y0 + 84, zb + 5), (y1 + 1, zb + 5)]
    def sl_pat(s, g): return [ccw([(158, 58), (163, 58), (118, 71), (108, 71)])]
    def frame(s, g): super().frame(g); y1 = g.sl[1]; add(prism([(48, 48.4), (72, 53), (y1 - 1, 53), (y1 - 6, 44), (y1 - 40, 46.4)], -g.sl[4] - 1.0, g.sl[4] + 1.0, 'I', 'x', ch=1.2)) if 0 else None
    def base(s, g): add(mbase(mat='I'))
    # ── 칼: 프라임 단검 ──
    def blade(s, g):
        C, E = blade([(30, 44), (22, 74), (20, 118), (30, 170), (54, 236)], [(46, 44), (52, 72), (57, 118), (60, 170), (57, 238)], 3.6, 11, 'A', 'I', k=3, spch=3.4); cut(C, prism([(30, 92), (36, 74), (42, 88), (44, 128), (42, 158), (35, 132)], -20, 20, 'dark', 'x')); add(C, E); glow(prism([(33, 94), (36.4, 82), (39.6, 92), (41.4, 128), (40.4, 146), (36.4, 128)], -.8, .8, 'x', 'x'), 'edge', 'glow_acc'); add(prism([(22, 41), (52, 41), (50, 52), (38, 60), (26, 52)], -5.6, 5.6, 'K2', 'x', ch=(3, 2), ch0=(3, 2)))
    def guard(s, g): add(prism([(36, 29), (14, 30), (-10, 44), (-16, 56), (6, 45), (22, 42), (50, 42), (62, 40), (78, 30), (82, 20), (66, 28), (52, 30)], -9.6, 9.6, 'A', 'x', ch=(3.4, 2.4), ch0=(3.4, 2.4)))
    def pommel(s, g): add(prism([(-13, -66), (25, -66), (27, -78), (8, -98), (-8, -84)], -12.6, 12.6, 'A', 'x', ch=(4, 3), ch0=(4, 3)))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('falcon', 'hail'): text(L, 'PRIME', {'falcon': 34, 'hail': 30}[k], {'falcon': 66, 'hail': 78}[k], 9, 'ink', 'Orbitron')
if __name__ == '__main__': Platinum.main()
