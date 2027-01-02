# 황금 불사조 세트: 깃털이 겹친 앞덮개 · 부리 총구 · 꼬리깃 개머리판 · 접은 날개 펌프. 색은 뒤쪽 진홍 → 앞쪽 금빛으로 타오름
from chassis import *
FIRE = ['F1', 'F2', 'F3', 'F4']
def feather(root, tip, w, bend=0, x=(-1.6, 1.6), mat='F3', ch=.8, quill=True):
    """옆에서 본 긴 깃 하나"""
    a, b = np.array(root, float), np.array(tip, float); d = b - a; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); m = (a + b) / 2 + n * bend; q = a * .25 + b * .25 + m * .5; return prism(ccw(taper([tuple(a), tuple(q + n * bend * .2), tuple(a * .12 + b * .88 + n * bend * .22), tuple(b)], [w * .55, w, w * .62, 0])), *x, mat, 'x', ch=ch, ch0=ch)
def head(crest=1.0):
    """불사조 머리 (총열 축 = 원점, 앞 = +y): 벌린 갈고리 부리 속에서 총알이 나감"""
    S_ = lambda hw, zb, zt, e=2.3: [(hw * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a)), (zb + zt) / 2 + (zt - zb) / 2 * math.copysign(abs(math.sin(a)) ** (2 / e), math.sin(a))) for a in (2 * math.pi * (i + .5) / 40 for i in range(40))]
    st = smooth([(-46, (15.6, -16, 17)), (-30, (18.6, -18, 21)), (-10, (19.6, -17, 24)), (6, (17.6, -15, 22)), (18, (13.6, -13, 17.6)), (24, (11.6, -12, 14.6))], 5); H = hull([(y, S_(*p)) for y, p in st], 'F3', 0); trim(H, [(-50, -30), (4, -30), (-4, -10), (2, 1), (26, 4), (26, 40), (-50, 40)], r=0); cut(H, lathe([(-60, 10.2), (40, 10.2)], 'dark', (0, 0), 'y', 32)); add(bevel(H, .5, 1, 32))
    bk = smooth([(4, (15.4, -9, 20.4)), (18, (13.4, -8, 17.6)), (34, (10.8, -7, 15.4)), (48, (7.6, -7, 11.8)), (58, (4.2, -10, 5.4)), (63, (1.4, -14, -6))], 4); B = hull([(y, S_(*p, 2.0)) for y, p in bk], 'I', 0); trim(B, [(2, 1.4), (20, 4.4), (38, 4.2), (50, 0), (57, -8), (62, -14.4), (66, -14), (66, 40), (2, 40)], r=0); cut(B, lathe([(-60, 9.4), (40, 9.4)], 'dark', (0, 0), 'y', 32)); add(bevel(B, .5, 1, 32))                                        # 윗부리
    L = hull([(y, S_(*p, 2.0)) for y, p in smooth([(-6, (14.6, -19, 2)), (12, (12.6, -19.4, 2)), (30, (9, -18.4, 2)), (44, (4.6, -16.4, 0)), (49, (1.6, -14.6, -8))], 4)], 'I', 0); trim(L, [(-10, -8), (10, -10.4), (30, -12), (52, -13), (52, -40), (-10, -40)], r=0); cut(L, lathe([(-60, 9.6), (40, 9.6)], 'dark', (0, 0), 'y', 32)); add(bevel(L, .5, 1, 32))
    k = lathe([(-50, 11.8), (-14, 12.6), (6, 11.4), (16, 10.2), (18, 8.4), (18, 7.4), (0, 7)], 'K', (0, 0), seg=36, caps=False); add(k); glow(lathe([(6, 7.1), (6.1, .02)], 'x', (0, 0), 'y', 28, caps=False), 'core', 'glow_acc')
    for q in (-1, 1):
        eye = lambda d=0: taper([(-14, 13.6), (-4, 11.6), (5, 7.4)], [0, 5.6 - d, 0]); add(prism(eye(-1.8), *sorted((q * 12, q * 18.5)), 'K', 'x')); glow(prism(eye(1), *sorted((q * 12, q * 19.2)), 'x', 'x'), 'eye', 'glow_acc'); add(horn([(q * 18, -22, 17), (q * 18.6, -8, 18.6), (q * 15.4, 8, 13)], [3.4, 3.0, .3], 'I', sq=(1, .6)))
        for i, (a, L_, w, m) in enumerate(((16, 46, 11, 'F2'), (0, 40, 11, 'F1'), (-15, 32, 10, 'F2'))): r = a * D2R; add(feather((-30, 4 - i * 7), (-30 - L_ * math.cos(r), 4 - i * 7 + L_ * math.sin(r)), w, 2, sorted((q * (15.4 - i * .6), q * (18.6 - i * .6))), m))   # 목 옆 깃
    for i, (L_, z, w, m) in enumerate(((66, 30, 9, 'F4'), (54, 21, 9, 'F3'), (40, 13, 8, 'F2'))): add(feather((-12 - i * 5, 20 - i), (-12 - L_ * crest, 20 + z * crest), w, 4, (-1.9 + i * .1, 1.9 - i * .1), m))        # 볏: 뒤로 타오르는 깃
class Phoenix(Theme):
    id = 'phoenix'; acc = '#ffb02a'; TRIG = 'brass'; LO = 'B'; M1 = 'B'; M2 = 'B2'
    def pal(s):
        for n, c, c2 in (('F1', '#8e1414', '#7a1010'), ('F2', '#c9310f', '#b3280c'), ('F3', '#ee6a14', '#dd5c10'), ('F4', '#f8a92a', '#ee9a20')): paint(n, 'cer', c, c2, r=.3, m=.12, wear=('#ffdf9a', .3, .4, .45), grime=('#3a0a06', .55), rub=1.12)
        paint('A', 'cer', '#c9310f', '#b3280c', r=.3, m=.12, wear=('#ffcf8a', .3, .4, .45), grime=('#3a0a06', .55), rub=1.12); paint('W', 'brass', '#e6b04a', '#cf9534', r=.24, m=.9, wear=('#fff0c0', .18, 1, .4), grime=('#5a2c0a', .6)); paint('I', 'brass', '#f0bd52', '#dca23a', r=.22, m=.9, wear=('#fff2c8', .16, 1, .4), grime=('#5a2c0a', .6)); paint('K', 'cerk', '#22100d', '#1b0c0a', r=.38, wear=('#7a4a38', .3, .5, .4), grime=('#080302', .5)); paint('B', 'gm', '#33201c', '#2c1b18', r=.38, m=.5, wear=('#b98a5a', .3, 1, .5), grime=('#120806', .6)); paint('B2', 'gm2', '#4a332c', '#432d27', r=.36, m=.6, wear=('#d0a070', .28, 1, .5), grime=('#180c08', .6)); SPEC['ink'].update(col='#ffe2a0', c2='#ffe2a0', under='#c9310f')
    def belly(s, g):
        if g.key in ('sentinel', 'falcon'): y0, y1 = g.rc[:2]; z = g.split[1][1]; add(prism(rp([(y0 + 6, z - 8), (90, z - 8), (102, z - 14), (y1 - 6, z - 14), (y1 - 4, z - .8), (y0 + 6, z - .8)], 2, 3), -g.lhw - 1, g.lhw + 1, 'W', 'x', ch=1.6))
    def wing(s, x, pts, key=None):
        """접은 날개: 아래 긴 깃부터 차례로 겹침"""
        for q in (-1, 1):
            for i, (a, b, w, bend, m) in enumerate(pts): add(feather(a, b, w, bend, sorted((q * (x - 1), q * (x + 1.0 + .7 * i))), m, .7))
    def upper(s, g):
        U = super().upper(g); k = g.key; y1 = g.rc[1]; zs = g.split[1][1]; zt = g.rc[3]
        if k in ('sentinel', 'falcon'): s.wing(g.rc[4] - .5, [((y1 - 6, zs + 8), (y1 - 104, zs + 6), 9, 2, 'F1'), ((y1 - 5, zs + 15), (y1 - 92, zs + 14), 9.4, 2, 'F2'), ((y1 - 4, zs + 22), (y1 - 74, zs + 22), 9.4, 2, 'F3'), ((y1 - 3, zs + 28.4), (y1 - 52, zs + 29), 8, 1, 'F4')][0 if k == 'sentinel' else 0:]) if 0 else None
        return U
    def rec_pat(s, g): # 날갯깃 모양으로 파인 냉각 구멍
        if g.key == 'hammer': return [ccw(taper([(140 - 4 * i, 52 + 8.6 * i), (118 - 3 * i, 53.5 + 8.6 * i), (104 + 3 * i, 57 + 8.6 * i)], [5, 5.4, 0])) for i in range(3)]
        y1 = g.rc[1]; z = g.split[1][1]; return [ccw(taper([(y1 - 9, z + 7 + 8.6 * i), (y1 - 34, z + 7.5 + 8.8 * i), (y1 - 62 + 9 * i, z + 11 + 8.6 * i)], [5.2, 6, 0])) for i in range(3)]
    def fore(s, g):
        if g.key == 'hammer': return s.pump(g)
        y0, y1, zb, zt, hw = g.fg; f = rings(s, [(y0, (hw * .93, zb + 2, zt - 2, .5, 13, .5, 13)), (y0 + 60, (hw * .97, zb + 1, zt - 1, .5, 14, .5, 14)), (y1 - 40, (hw * .86, zb + 5, zt - 5, .5, 12, .5, 12)), (y1, (hw * .72, zb + 10, zt - 9, .5, 10, .5, 10))]); c = s.hull([(y, f(y)) for y in np.linspace(y0 - 2, y1, 8)], 'K', d=1.8); cut(c, lathe([(y0 - 9, 12), (y1 + 9, 12)], 'dark', (0, g.Z), 'y', 30)); add(c, lathe([(y1 - 4, 15), (y1 + 1, 14), (y1 + 2, 9)], 'K', (0, g.Z), 'y', 36)); add(accel(y0, y1 - 8, g.Z, 9.6, 8, 4.2, mat='gm2')); n = 7; Y = np.linspace(y0 + 30, y1 - 2, n + 1)
        shingles(s, f, list(Y), 'F3', lift=2.9, over=8, edge='W', amp=16, zr=(zb - 1, zt + 1), k=2, back=True, mats=['F1', 'F1', 'F2', 'F2', 'F3', 'F3', 'F4'])
    def muz(s, g):
        y0, y1, R = g.muz[:3]
        with Xf(y0 + 30, g.Z, .70 if g.key == 'sentinel' else .66): head()
        add(lathe([(y0 - 8, 9), (y0 - 6, 11), (y0 + 6, 11.4)], 'I', (0, g.Z), seg=32))
    def band(s, g): y0, y1, r = g.bar; [add(lathe([(m, r + .2), (m + 1.4, r + 3), (m + 7, r + 3), (m + 8.4, r + .2)], 'I', (0, g.Z), seg=36)) for m in np.linspace(y0 + 24, y1 - 86, 2)]
    def stock(s, g):
        """꼬리깃 개머리판: 뿌리에서 갈라져 어깨까지 뻗는 긴 깃 다섯"""
        N = nrm(g); hw = g.stk[4]; yb, yf, toe, zt, _, neck = g.stk; add(hull([(yf - 62, sec(hw * .72, neck + 12, zt - 5, .6, 7, .6, 7)), (yf - 30, sec(hw * .94, neck + 4, zt - 1.6, .56, 11, .56, 9)), (yf - .2, sec(hw, neck, zt - .6, .56, 12, .56, 9))], 'F1', .6))
        L = [((.03, .635), (.965, .01), 14, -15, 'F1', .58), ((.03, .675), (.985, .22), 15, -10, 'F2', .68), ((.03, .72), (1.0, .46), 16, -5, 'F3', .78), ((.03, .78), (1.0, .70), 17, 0, 'F4', .88), ((.03, .84), (.985, .93), 17, 3, 'F2', .98)]
        for i, (a, b, w, bend, m, x) in enumerate(L): add(feather(N(*a), N(*b), w, bend, (-hw * x, hw * x), m, 1.9)); p, q_ = np.array(N(*a)), np.array(N(*b)); d = q_ - p; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); add(prism(ccw(taper([tuple(p + d * .12 + n * bend * .2), tuple(p + d * .5 + n * bend * .6), tuple(p + d * .94 + n * bend * .05)], [2.6, 2.0, .4])), -hw * x - .5, hw * x + .5, 'I', 'x'))
        add(prism(rp([N(1.02, .0, 5), N(1.03, .5, 20), N(1.02, .95, 6), N(.975, .97, 3), N(.985, .5, 20), N(.968, .0, 3)], 0, 5), -hw * .9, hw * .9, 'rub', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b):
        n = 3; p = (b - a - 6) / n; F = lambda t, d: ccw([m.p(t + d * 1.3, 8 - d), m.p(t + p * .5, 1.5 + d * .2), m.p(t + d * 1.3, -5 + d * .2), m.p(t + p * .42 - d * .6, -5 + d * .2), m.p(t + p * .94 - d * 1.5, 1.5), m.p(t + p * .42 - d * .6, 8 - d)]); return [F(a + 3 + p * i, 0) for i in range(n)], [F(a + 3 + p * i, 1.1) for i in range(n)]
    # ── 해머: 접은 날개 펌프 + 불사조 머리 고정쇠 ──
    def pump_cut(s, g, P): setmat(P, 'F1')
    def pump(s, g):
        super().pump(g)
        for q in (-1, 1):
            for i, (a, b, w, bd_, m) in enumerate((((374, 32), (222, 30), 11, -2, 'F2'), ((377, 40), (236, 41), 12, 0, 'F3'), ((379, 49), (256, 53), 12.6, 2, 'F4'), ((380, 57), (290, 61.6), 9, 1, 'F2'))): add(feather(a, b, w, bd_, sorted((q * 18.6, q * (20.4 + .8 * i))), m, .7))
    def shroud_pat(s, g): return [taper([(176 + 25 * i, -7), (166 + 25 * i, 0), (176 + 25 * i, 7)], [0, 6, 0]) for i in range(6)]
    def clamp(s, g):
        add(prism(rp([(-7, 32), (-13, 40), (-13, 62), (13, 62), (13, 40), (7, 32)], 3, 4), 456, 474, 'B2', 'y', ch=1.6))
        with Xf(468, g.Z, .82): head(.9)
    def tube(s, g): super().tube(g)
    # ── 펑크 ──
    def rib_pat(s, g): return []
    def rib(s, g):
        add(prism([(-5.0, 64), (-5.0, 76), (-3.8, 77.4), (3.8, 77.4), (5.0, 76), (5.0, 64)], 100, 192, 'K', 'y', ch=.6))
        bo = lambda: [lathe([(150, 9.2), (260, 9.2)], 'dark', (q * 8.6, g.Z), 'y', 32) for q in (-1, 1)]; S_ = lambda p, e=2.5: [(p[0] * math.copysign(abs(math.cos(a)) ** (2 / e), math.cos(a)), (p[1] + p[2]) / 2 + (p[2] - p[1]) / 2 * math.copysign(abs(math.sin(a)) ** (2 / e), math.sin(a))) for a in (2 * math.pi * (i + .5) / 40 for i in range(40))]
        H = hull([(y, S_(p)) for y, p in smooth([(168, (19.6, 42, 78)), (184, (21.6, 40, 81)), (204, (21.2, 41, 81)), (216, (19.4, 43, 78.6))], 5)], 'F3', 0); cut(H, bo()); trim(H, [(160, 20), (206, 20), (200, 46), (204, 56), (217, 59), (217, 100), (160, 100)], r=0); add(bevel(H, .5, 1, 32)); B = hull([(y, S_(p)) for y, p in smooth([(208, (20.2, 46, 79.6)), (226, (18.8, 50, 76.6)), (240, (14.8, 54, 72)), (249, (8, 58, 67))], 4)], 'I', 0); trim(B, [(204, 57), (222, 61), (240, 61.6), (252, 59.6), (252, 100), (204, 100)], r=0); cut(B, bo()); add(bevel(B, .5, 1, 32)); L = hull([(y, S_(p)) for y, p in smooth([(200, (19.6, 38, 60)), (220, (17, 38.6, 60)), (236, (11, 42, 58)), (243, (4, 46, 54))], 4)], 'I', 0); trim(L, [(196, 50), (222, 48.6), (246, 51), (246, 20), (196, 20)], r=0); cut(L, bo()); add(bevel(L, .5, 1, 32))
        for q in (-1, 1): eye = lambda d=0: taper([(188, 73), (198, 70.4), (207, 66)], [0, 5.6 - d, 0]); add(prism(eye(-1.8), *sorted((q * 14, q * 21.9)), 'K', 'x')); glow(prism(eye(1), *sorted((q * 14, q * 22.5)), 'x', 'x'), 'eye', 'glow_acc'); add(horn([(q * 19, 180, 76), (q * 20, 194, 77.4), (q * 18, 211, 72)], [3, 2.8, .3], 'I', sq=(1, .6))); [add(feather((176, 66 - 9 * i), (132 + 8 * i, 69 - 12 * i), 11, 2, sorted((q * (18.6 - .4 * i), q * (21 - .4 * i))), m)) for i, m in enumerate(('F2', 'F1', 'F2'))]
        [add(feather((188 - 5 * i, 79), (136 + 12 * i, 92 - 4 * i), 7, 2, (-1.5, 1.5), m)) for i, m in enumerate(('F4', 'F2'))] if 0 else None
    def pfore_st(s, g): return [(107.4, (18, 29, 62, .98, .5, .56, 12)), (110, (18.4, 28.4, 62, .98, .5, .56, 12)), (184, (18.2, 30, 62, .98, .5, .56, 12)), (196, (16.4, 34, 62, .98, .5, .56, 10))]
    def pfore_pat(s, g): return [ccw(taper([(172 - 22 * i, 43.6), (160 - 22 * i, 44.6), (147 - 22 * i, 48.6)], [4.4, 5.2, 0])) for i in range(3)]
    def pbody_pat(s, g): return [ccw(taper([(60, 66 - 9 * i), (40 - 4 * i, 59 - 7.6 * i), (16 - 6 * i, 52 - 6 * i)], [5.4, 5, 0])) for i in range(3)]
    def plever(s, g): add(feather((8, 58.6), (-42, 74), 9, -4, (-5, 5), 'F4', 1.4), feather((6, 57), (-36, 65), 8, -3, (-3.6, 3.6), 'F2', 1.2), lathe([(54, 5), (63.0, 5), (63.8, 4.2)], 'B2', (0, 2), 'z', 20))
    # ── 칼: 겹친 깃 세 장이 이룬 불꽃 날 ──
    def blade(s, g):
        C, E = blade([(20, 40), (17, 76), (19, 112), (27, 148), (38, 182), (48, 208), (62, 232)], [(50, 40), (57, 72), (57, 104), (64, 138), (62, 168), (66, 200), (65, 234)], 3.0, 9, 'F4', 'steel'); add(C, E)
        for q in (-1, 1): [add(feather(a, b, w, bd_, sorted((q * 1.4, q * (4.2 - .5 * i))), m, .6)) for i, (a, b, w, bd_, m) in enumerate((((30, 40), (44, 138), 15, 5, 'F2'), ((26, 42), (29, 172), 10, 7, 'F1'), ((38, 40), (54, 106), 11, 2, 'F3')))]; glow(prism(taper([(33, 48), (40, 90), (48, 150), (57, 208)], [0, 1.6, 1.4, 0]), *sorted((q * 2.9, q * 4.8)), 'x', 'x'), 'edge', 'glow_acc')
    def guard(s, g): # 펼친 두 날개
        add(prism(rp([(12, 29, 4), (14, 44, 4), (54, 44, 4), (56, 30, 4)], 0, 4), -11.4, 11.4, 'I', 'x', ch=2.6))
        for i, (r, a, m) in enumerate(((40, 24, 'F4'), (34, 4, 'F3'), (26, -14, 'F2'))): c, n = math.cos(a * D2R), math.sin(a * D2R); add(feather((50, 37 - i * 3), (50 + r * c, 37 - i * 3 + r * n), 11, 3, (-7 + i, 7 - i), m, 1.3), feather((18, 37 - i * 3), (18 - r * c * .86, 37 - i * 3 + r * n * .86), 11, -3, (-7 + i, 7 - i), m, 1.3))
    def pommel(s, g): add(prism(rp([(-13, -69), (25, -69), (21, -78, 4), (-8, -78, 4)], 0, 4), -12.6, 12.6, 'I', 'x', ch=3)); [add(feather((6 + 7 * k, -74), (4 + 15 * k, -101 + 5 * abs(k)), 11, 0, (-6 + abs(k), 6 - abs(k)), m, 1.2)) for k, m in ((0, 'F4'), (-1, 'F2'), (1, 'F2'))]
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('sentinel', 'falcon'): text(L, '불사조', 62 if k == 'sentinel' else 52, 77, 10, 'ink'); text(L, {'sentinel': 'DMR-7  REBIRTH', 'falcon': 'SR-9  SUNFIRE'}[k], 62, 66, 3, 'ink', 'ChakraPetch', sp=1.2)
        if k == 'hammer': text(R, '불사조', 0, 66, 10, 'ink')
        if k == 'punk': [text(q, '봉황', 2, 46, 8, 'ink') for q in ()]
if __name__ == '__main__': Phoenix.main()
