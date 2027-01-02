# 아토믹 리액터 세트: 원자로를 소재로 한 총. 앞덮개 = 연료봉 다발 · 총구 = 냉각탑 · 개머리판 = 압력 탱크와 배관 · 드럼 = 방사능 표지가 뚫린 노심 · 칼 = 제어봉 날
from chassis import *
EY = 'glow_eye'
def trefoil(cy, cz, r0, r1, rot=90): # 방사능 세 잎
    O = []
    for i in range(3): a = rot + 120 * i; O.append(ccw([(cy + r1 * math.cos(t * D2R), cz + r1 * math.sin(t * D2R)) for t in np.linspace(a - 30, a + 30, 12)] + [(cy + r0 * math.cos(t * D2R), cz + r0 * math.sin(t * D2R)) for t in np.linspace(a + 30, a - 30, 7)]))
    return O
class Atomic(Theme):
    id = 'atomic'; acc = '#3cff3a'; TRIG = 'Y'; LO = 'K'; W = 'Y'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#5b6b5e', '#4e5d51', r=.42, micro='bead', wear=('#b7c6ba', .28, .2, .4), grime=('#1b231d', .55), rub=1.12); paint('Y', 'cer', '#efc51e', '#e2b60f', r=.36, wear=('#fff2b4', .26, 0, .4), grime=('#6b5204', .55), rub=1.06); paint('K', 'cerk', '#1a1f1c', '#151916', r=.4, wear=('#5f6b63', .28, .3, .45), grime=('#070908', .5), rub=1.28); paint('K2', 'gm2', '#4a544d', '#424b45', r=.34, m=.75, wear=('#a8b5ac', .24, 1, .5), grime=('#121613', .55), rub=1.16); paint('W', 'cer', '#dfe4dc', '#d2d8cf', r=.4, wear=('#ffffff', .22, 0, .4), grime=('#7c877d', .5), rub=1.03); SPEC['ink'].update(col='#efc51e', c2='#efc51e', under='#4e5d51')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=3.2 if not d else 2.4, n=4)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .88, z, zt - 3, .64, 11)), (y0 + 14, (hw, z, zt, .62, 12)), (y1 - 30, (hw, z, zt, .62, 12)), (y1 - 29, (hw + 1.4, z, zt + .4, .62, 12)), (y1 - 2, (hw + 1.4, z, zt + .4, .62, 12)), (y1, (hw, z, zt - 1, .62, 11))]
    TR = {'hail': (22, 82, 11), 'blitz': (182, 82, 13), 'hammer': (4, 65, 10)}
    def rec_pat(s, g): return trefoil(*s.TR[g.key][:2], s.TR[g.key][2] * .36, s.TR[g.key][2]) + [circ(*s.TR[g.key][:2], s.TR[g.key][2] * .20, 20)] if g.key in s.TR else []
    def belly(s, g): # 노랑·검정 빗금 띠
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; a, b = y0 + 8, y1 - 34; n = int((b - a) / 18); p = (b - a) / n; hw = g.lhw + 1.2; add(prism(rp([(a, z - 8), (b, z - 8), (b, z - 1), (a, z - 1)], 1, 2), -hw, hw, 'K2', 'x', ch=1)); [add(prism([(a + p * i + 1, z - 7.4), (a + p * i + p * .5 + 1, z - 7.4), (a + p * i + p * .5 + 5, z - 1.6), (a + p * i + 5, z - 1.6)], -hw - .7, hw + .7, 'Y', 'x', ch=.4)) for i in range(n)] 
    def fore(s, g):
        """격자판 사이에 꽂힌 연료봉 다발"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; L = y1 - y0; n = 4 if L > 220 else 3; zc = (zb + zt) / 2; h = (zt - zb) / 2; c = s.hull([(y0, (hw * .62, zb + 7, zt - 6, .6, 10, .6, 10)), (y1 - 4, (hw * .62, zb + 7, zt - 6, .6, 10, .6, 10))], 'K', 0); cut(c, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(c)
        plates = list(np.linspace(y0 + 4, y1 - 5, n + 1)); S_ = sec(hw * .84, zb + 3.4, zt - 3.2, .62, 12, .62, 12, r=3, n=4); P = np.array(S_ + S_[:1]); D = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; m = 14; R = [(float(np.interp(t, D, P[:, 0])), float(np.interp(t, D, P[:, 1]))) for t in np.linspace(0, D[-1], m, endpoint=False) + D[-1] / m * .5]
        for i, (x, z) in enumerate(R):
            if g.rail and g.rail[1] > y0 + 30 and abs(x) < 7 and z > zc: continue
            r = 3.5
            if i % 3 == 1: glow(lathe([(y0 + 2, r - .3), (y1 - 4, r - .3)], 'x', (x, z), 'y', 14), 'core', 'glow_acc')
            else: add(lathe([(y0 + 1, r), (y1 - 2, r)], 'W' if i % 3 == 0 else 'K2', (x, z), 'y', 16))
        for i, y in enumerate(plates): w = 7 if i in (0, n) else 4.4; b = s.hull([(y - w / 2, (hw + .2, zb - .4, zt - .2, .62, 13, .62, 13)), (y + w / 2, (hw + .2, zb - .4, zt - .2, .62, 13, .62, 13))], 'Y' if i in (0, n) else 'A', 0); cut(b, s.hull([(y - 9, (hw * .68, zb + 6, zt - 6, .6, 10, .6, 10)), (y + 9, (hw * .68, zb + 6, zt - 6, .6, 10, .6, 10))], 'dark', 0)); add(bevel(b, .9, 2, 30))
        add(lathe([(y0, 9.4), (y1 - 2, 9.4), (y1, 13), (y1 + 4, 13), (y1 + 5, 11)], 'K2', (0, Z), 'y', 40))
    def hamuz(s, g): s.tower(g.Z, g.bar[1] - 24, g.bar[1] + 12, 12.9, 18.0, 10.5)
    def band(s, g): # 냉각관
        y0, y1, r = g.bar; L = y1 - y0
        if g.key == 'hammer': return
        if L < 50: return
        for m in ((y0 + L * .5,) if L < 150 else (y0 + L * .3, y0 + L * .66)): [add(lathe([(m + 5.6 * i - 1.4, r + .2), (m + 5.6 * i - 1, r + 3.2), (m + 5.6 * i + 1, r + 3.2), (m + 5.6 * i + 1.4, r + .2)], 'K2', (0, g.Z), seg=40)) for i in (-2, -1, 0, 1, 2)]
    def tower(s, Z, y0, y1, r, R, rb=6.2, mat='W'):
        """냉각탑: 허리가 잘록한 쌍곡면, 안쪽에서 빛"""
        L = y1 - y0; f = lambda u: r + (R - r) * ((u - .42) / (.58 if u > .42 else .42)) ** 2 * (1 if u > .42 else .82); P = [(y0 + L * u, f(u)) for u in np.linspace(0, 1, 16)]; add(lathe([(y0 - 3, r * .8), (y0 - 2, P[0][1] + .6), (y0 + 2, P[0][1] + .6), (y0 + 3, P[0][1] - .6)], 'Y', (0, Z), 'y', 48)); add(lathe(P + [(y1 + .6, R - .8), (y1 - .4, R - 2.2)] + [(y, max(rb + .6, q - 2.4)) for y, q in P[::-1][1:-3]], mat, (0, Z), 'y', 60, caps=False)); [add(lathe([(y0 + L * u - 1.4, f(u) - .4), (y0 + L * u - .9, f(u) + 1.1), (y0 + L * u + .9, f(u) + 1.1), (y0 + L * u + 1.4, f(u) - .4)], 'Y' if u > .8 else 'K2', (0, Z), 'y', 60, caps=False)) for u in (.42, .90)]
        add(lathe([(y0 + 2, rb + 1.8), (y1 - 5, rb + 1.6), (y1 - 4, rb + .8), (y1 - 4, rb), (y0 + 9, rb - .6)], 'K', (0, Z), 'y', 34, caps=False)); glow(lathe([(y0 + 10, rb - .5), (y0 + 10.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); u = .62; glow(lathe([(y0 + L * u, rb + 1.6), (y0 + L * u + .6, f(u) - 2.2)], 'x', (0, Z), 'y', 44, caps=False), 'core', 'glow_acc')
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]
        s.tower(g.Z, y0, y1 + 1, R * .84, R * {'hail': 1.34, 'blitz': 1.24}.get(k, 1.2))
    def tank(s, c, y0, y1, r, mat='A', ax='y', bands=('Y',)): # 압력 탱크
        L = y1 - y0; P = [(y0 + r * .5 * (1 - math.cos(t)), r * math.sin(t)) for t in np.linspace(.02, math.pi / 2, 7)] + [(y1 - r * .5 * (1 - math.cos(t)), r * math.sin(t)) for t in np.linspace(math.pi / 2, .02, 7)]; add(lathe(P, mat, c, ax, 48)); n = len(bands)
        for i, m in enumerate(bands): y = y0 + L * (i + 1) / (n + 1); add(lathe([(y - 3, r - .3), (y - 2.4, r + .9), (y + 2.4, r + .9), (y + 3, r - .3)], m, c, ax, 48, caps=False))
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); H = zt - toe; L = yf - yb; r = min(hw * .98, H * .20); ym = N(.14, 0)[0]; ye = N(.90, 0)[0]; zc = zt - r - .6
        add(prism(rp([N(0, .58), N(.10, .58, 5), N(.17, .68, 5), N(.17, .96, 5), N(.12, 1.0, 5), N(0, .99)], 0, 4), -hw + .3, hw - .3, 'K', 'x', ch=3)); s.tank((0, zc), ye - 2, ym + 4, r, 'A', bands=('K2', 'Y', 'Y', 'K2')); add(lathe([(N(.50, 0)[0] - 15, r - .2), (N(.50, 0)[0] - 14, r + .7), (N(.50, 0)[0] + 14, r + .7), (N(.50, 0)[0] + 15, r - .2)], 'A', (0, zc), 'y', 48, caps=False))
        r2 = r * .52; z2 = toe + r2 + H * .06; s.tank((0, z2), ye - 2, N(.52, 0)[0], r2, 'Y', bands=('K2',))
        for x in (-1, 1): add(sweep([Vector(p) for p in [(x * hw * .46, *N(.11, .66)), (x * hw * .46, *N(.26, .56)), (x * hw * .46, *N(.40, .36)), (x * hw * .30, *N(.50, .12)), (x * hw * .18, *N(.60, .10))]], circ(0, 0, 2.7, 12), 'K2', 'pipe')); q = N(.26, .56); add(ball((x * hw * .46, *q), 4.0, 'K', 14)); q = N(.40, .36); add(ball((x * hw * .46, *q), 4.0, 'K', 14))
        o = N(.62, .46); add(rod((0, N(.70, 0)[0], zc - r + 1), (0, N(.70, 0)[0], z2 + r2 - 1), 3.2, 'K2', 16, .3)); [add(lathe([(a, 5.2), (a + 1, 6.2), (a + 3, 6.2), (a + 4, 5.2)], 'Y', (0, N(.70, 0)[0]), 'z', 6)) for a in ((zc - r + z2 + r2) / 2 - 2,)]
        add(prism(rp([N(.90, -.02, 7), N(1.0, -.02, 7), N(1.0, 1.0, 7), N(.90, 1.0, 7)], 0, 4), -hw + .3, hw - .3, 'K', 'x', ch=3)); add(prism(rp([N(.99, .0, 7), N(1.04, .02, 7), N(1.04, .96, 8), N(.99, .99, 6)], 0, 4), -hw * .9, hw * .9, 'rub', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 눈금 게이지
        L = b - a; F = lambda d: ccw([m.p(a + 3 + d, 7.0 - d), m.p(b - 3 - d, 7.0 - d), m.p(b - 3 - d, -1 + d), m.p(a + 3 + d, -1 + d)]); return [F(0)], [F(1.1)]
    def magbody(s, g, m, a, b):
        super().magbody(g, m, a, b); n = max(3, int((b - a) / 9)); [[add(prism(ccw([m.p(t, -2.6), m.p(t + 1.5, -2.6), m.p(t + 1.5, -7.4 if i % 2 == 0 else -5.4), m.p(t, -7.4 if i % 2 == 0 else -5.4)]), *sorted((q * (m.hw + .6), q * (m.hw + 2.0))), 'Y', 'x')) for q in (-1, 1)] for i, t in enumerate(np.linspace(a + 4, b - 5, n))]
    def drum(s, g, y, z, R, hw): # 노심
        add(lathe([(-hw, R - 4), (-hw + 2.4, R), (-hw + 9, R), (-hw + 10, R - 2.2), (hw - 10, R - 2.2), (hw - 9, R), (hw - 2.4, R), (hw, R - 4)], 'A', (y, z), 'x', 96)); [add(rod((-hw + 9, y + (R - 1.6) * math.cos(a), z + (R - 1.6) * math.sin(a)), (hw - 9, y + (R - 1.6) * math.cos(a), z + (R - 1.6) * math.sin(a)), 2.4, 'K2', 12, .2)) for a in (2 * math.pi * i / 18 for i in range(18))]
        for q in (-1, 1):
            X = lambda a, b: sorted((q * a, q * b)); glow(lathe([(q * (hw - .4), R - 9), (q * (hw - .3), 3)], 'x', (y, z), 'x', 72, caps=False), 'cell', 'glow_acc'); F = lathe([(q * (hw - 1), R - 5), (q * (hw + 2.6), R - 5), (q * (hw + 3.2), R - 7), (q * (hw + 3.2), .02)], 'Y', (y, z), 'x', 96); cut(F, [prism(p, *X(hw - 6, hw + 9), 'K', 'x') for p in trefoil(y, z, R * .20, R * .68)]); add(F); add(lathe([(q * (hw + 2), R * .145), (q * (hw + 5), R * .145), (q * (hw + 5.8), R * .11), (q * (hw + 5.8), .02)], 'K', (y, z), 'x', 36)); [add(lathe([(q * (hw + 3), 2.2), (q * (hw + 4.4), 2.2), (q * (hw + 4.8), 1.6), (q * (hw + 4.8), .02)], 'K2', (y + (R - 9.6) * math.cos(a), z + (R - 9.6) * math.sin(a)), 'x', 6)) for a in (2 * math.pi * (i + .5) / 6 for i in range(6))]
    # ── 산탄총: 펌프 = 노란 밸브 통, 덮개 = 냉각 날개 ──
    def pump(s, g):
        a, b = g.pump; r = g.tube[2]; z = g.tube[3]; c = lathe([(a, r + 4), (a + 3, r + 7.4), (b - 3, r + 7.4), (b, r + 4)], 'K', (0, z), 'y', 40); cut(c, lathe([(a - 9, r + .7), (b + 9, r + .7)], 'dark', (0, z), 'y', 36)); add(c); n = 7; p = (b - a - 12) / n
        for i in range(n): y = a + 6 + p * i; o = lathe([(y + 1, r + 7), (y + 2, r + 9.6), (y + p - 4, r + 9.6), (y + p - 3, r + 7)], 'Y' if i in (0, n - 1) else 'A', (0, z), 'y', 44, caps=False); add(o)
    # ── 스웜 ──
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def sl_pat(s, g): return trefoil(150, 63.6, 3.2, 9) + [circ(150, 63.6, 1.8, 18)]
    def comp(s, g): y0, y1, R = g.muz[:3]; s.tower(63, y0 + 1, y1 + 2, 11.4, 15.6, 6)
    def base(s, g): add(mbase(mat='Y'))
    # ── 칼 ──
    def blade(s, g):
        C, E = blade([(25, 44), (25, 90), (25, 180), (36, 206), (57, 234)], [(50, 44), (50, 90), (50, 180), (54, 206), (59, 234)], 3.8, 9, 'A', 'chrome', k=1, spch=2.2); Q = [[(30, 62 + 27 * i), (40.5, 62 + 27 * i), (40.5, 82 + 27 * i), (30, 82 + 27 * i)] for i in range(4)]; cut(C, [prism(rp(p, 2.4, 3), -20, 20, 'dark', 'x') for p in Q]); add(C, E); glow(rod((0, 35.3, 58), (0, 35.3, 168), 2.9, 'x', 16, .2), 'edge', 'glow_acc'); [add(prism(rect(24.4, 62 + 27 * i - 5.4, 41.6, 62 + 27 * i - 1.4, .6), -4.6, 4.6, 'Y', 'x', ch=.6)) for i in range(5)]; add(prism(rp([(20, 41), (54, 41), (54, 51), (20, 51)], 2, 3), -6.4, 6.4, 'K2', 'x', ch=1.8))
    def guard(s, g): add(prism(rp([(2, 29, 4), (2, 42, 4), (68, 42, 4), (68, 29, 4)], 0, 4), -11, 11, 'Y', 'x', ch=2.4)); [add(prism([(10 + 13 * i, 30.4), (16 + 13 * i, 30.4), (21 + 13 * i, 40.6), (15 + 13 * i, 40.6)], -11.7, 11.7, 'K', 'x', ch=.4)) for i in range(4)]
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -12.8, 12.8, 'K', 'x', ch=3)); add(lathe([(-98, 5), (-96, 8.6), (-90, 7.0), (-84, 7.6), (-78, 10)], 'W', (0, 7), 'z', 36)); glow(lathe([(-98.3, 4.9), (-98.4, .02)], 'x', (0, 7), 'z', 24, caps=False), 'glow', 'glow_acc')
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k == 'hail': text(L, 'REACTOR', 206, 84, 8, 'ink', 'Orbitron') if 0 else None
        if k == 'blitz': text(R, '아토믹', -50, 80, 13, 'ink', 'DoHyeonK')
if __name__ == '__main__': Atomic.main()
