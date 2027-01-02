# 다마스커스 사무라이 세트: 일본도를 소재로 한 총. 코등이(츠바) = 몸통과 앞덮개 사이 고리 · 앞덮개 = 끈으로 엮은 갑옷판 · 소음기 = 옻칠 칼집 · 개머리판 = 끈을 마름모로 감은 칼자루 · 총검 = 접쇠 칼날
from chassis import *
def tsuba(y, z, R, lobes=4, hole=8, t=3.2, mat='K', rim='I', pat=True):
    """꽃잎 모양 코등이: 금테 + 뚫린 무늬"""
    pr = lambda r, d=0: [((r - d) * (1 + .055 * math.cos(lobes * a)) * math.cos(a), z + (r - d) * (1 + .055 * math.cos(lobes * a)) * math.sin(a)) for a in (2 * math.pi * i / 96 for i in range(96))]
    o = prism(pr(R, 1.2), y - t * .5, y + t * .5, mat, 'y'); rm_ = prism(pr(R), y - t * .8, y + t * .8, rim, 'y', ch=.9, ch0=.9); cut(rm_, prism(pr(R, 2.8), y - 9, y + 9, rim, 'y')); C = []
    if pat:
        for i in range(lobes): a = (360 * (i + .5) / lobes) * D2R; c, n = math.cos(a), math.sin(a); r = R * .70; C.append(prism([(c * r + R * .15 * math.cos(b) * (1 + .3 * math.cos(b - a)), z + n * r + R * .15 * math.sin(b) * (1 + .3 * math.cos(b - a))) for b in (2 * math.pi * j / 24 for j in range(24))], y - 9, y + 9, mat, 'y'))
    C.append(prism(circ(0, z, hole, 32), y - 9, y + 9, mat, 'y')); cut(o, C); add(bevel(o, .4, 1, 30), rm_)
def wrap(s, N, st, hw, n=7, u0=.1, u1=.86):
    """칼자루 감은 끈: 마름모 창 아래로 흰 가오리 가죽"""
    pass
class Damascus(Theme):
    id = 'damascus'; acc = '#ff8a2a'; TRIG = 'brass'; M1 = 'K'; LO = 'K'; M2 = 'D2'
    def pal(s):
        paint('A', 'steel', '#c9cdd4', '#7d838d', r=.27, m=.85, micro='damask', wear=('#f2f4f7', .16, 1, .4), grime=('#25272c', .55), rub=1.06); paint('D2', 'steel', '#8d929b', '#555a64', r=.3, m=.9, micro='damask', wear=('#e4e7ec', .18, 1, .4), grime=('#1a1b1f', .55), rub=1.08)
        paint('K', 'cerk', '#17130f', '#120f0c', r=.16, wear=('#6b5138', .25, .3, .35), grime=('#060403', .5), rub=1.25); paint('R', 'cer', '#a31319', '#8c0f14', r=.2, wear=('#e2836a', .25, .1, .35), grime=('#2c0406', .55), rub=1.1); paint('W', 'cer', '#a31319', '#8c0f14', r=.2, wear=('#e2836a', .25, .1, .35), grime=('#2c0406', .55), rub=1.1); paint('I', 'brass', '#d8a84c', '#bd8c34', r=.24, m=.95, wear=('#ffe9b0', .18, 1, .4), grime=('#402408', .6)); paint('C', 'rub', '#8f1116', '#7a0e12', r=.7, micro='weave', wear=None, grime=('#2c0406', .6), rub=1.15); paint('S', 'cer', '#e9e1cf', '#d9cfb8', r=.5, micro='poly', wear=None, grime=('#6a5c42', .6)); SPEC['ink'].update(col='#8e0f16', c2='#8e0f16', under='#c9cdd4')
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[1][1]; e = 84 if g.key != 'hammer' else y1 - 3; add(prism(rp([(y0 + 6, z - 8.4), (e, z - 8.4), (e + 5, z - .8), (y0 + 6, z - .8)], 2, 3), -g.lhw - 1, g.lhw + 1, 'R', 'x', ch=1.6))
    def rec_pat(s, g): return []
    def upper(s, g): # 칼등처럼 모서리 선이 선 몸통 + 금빛 테
        super().upper(g); y0, y1, zb, zt, hw = g.rc; f = rings(s, s.rec_st(g)); z0 = g.split[-1][1]
        o = s.hull([(y1 - 13, s_ := tuple(f(y1 - 13))), (y1 - 1, s_)], 'I', d=-1.0); cut(o, s.hull([(y1 - 30, s_), (y1 + 20, s_)], 'I', d=1)); trim(o, [(y1 - 30, z0 + .6), (y1 + 9, z0 + .6), (y1 + 9, 86 if g.rail else 130), (y1 - 30, 86 if g.rail else 130)], r=0); add(bevel(o, .6, 1, 30))
    def armor(s, f, y0, y1, n, zb, zt, cord=True):
        """갑옷판: 검은 옻칠 판을 아래로 갈수록 겹치고 붉은 끈으로 엮음"""
        Y = np.linspace(y0, y1, n + 1); shingles(s, f, list(Y), 'K', lift=2.5, over=3, edge='S', amp=3.4, zr=(zb - 4, zt + 4), k=5, base=.3, bev=.5)
        if cord:
            for i, y in enumerate(Y[:-1]):
                L = Y[1] - Y[0]
                for q in (-1, 1):
                    for z in np.linspace(zb + 13, zt - 13, 3): hw = f(y)[0]; add(prism(rp([(y + L * .28, z - 3.2), (y + L * .9, z - 3.2), (y + L * .9, z - .7), (y + L * .28, z - .7)], .8, 2), *sorted((q * (hw + .2), q * (hw + 2.9))), 'C', 'x', ch=.5), prism(rp([(y + L * .28, z + .7), (y + L * .9, z + .7), (y + L * .9, z + 3.2), (y + L * .28, z + 3.2)], .8, 2), *sorted((q * (hw + .2), q * (hw + 2.9))), 'C', 'x', ch=.5))
    def fore(s, g):
        if g.key != 'nightfall': return super().fore(g)
        y0, y1, zb, zt, hw = g.fg; f = rings(s, [(y0, (hw * .94, zb + 1, zt - 1, .56, 12, .56, 12)), (y1, (hw * .94, zb + 1, zt - 1, .56, 12, .56, 12))]); c = s.hull([(y0 - 3, f(y0)), (y1 - 2, f(y1))], 'R', d=1); cut(c, lathe([(y0 - 9, 12), (y1 + 9, 12)], 'dark', (0, g.Z), 'y', 30)); add(c); s.armor(f, y0 + 4, y1 - 12, 6, zb, zt); add(accel(y0, y1 - 6, g.Z, 9.6, 7, 4.2, mat='gm2')); add(s.hull([(y1 - 6, f(y1)), (y1, f(y1))], 'I', d=-1))
        tsuba(y1 + 5, g.Z, 31, 4, 9, 3.6)
    def band(s, g): pass
    def saya(s, g, y0, y1, Z, R):
        """칼집 소음기: 검은 옻칠 + 금 장식 고리 + 물결(청해파) 무늬 + 붉은 매듭"""
        o = lathe([(y0, R - 1.6), (y0 + 1.2, R), (y1 - 3, R), (y1, R - 2.4)], 'K', (0, Z), 'y', 64); bo = lambda m: lathe([(y0 - 4, 8), (y1 - 9, 8), (y1 + 3, 6.2)], m, (0, Z), 'y', 32); cut(o, bo('dark')); add(o)
        for a, L in ((y0 + 1, 12), (y1 - 16, 15)): add(lathe([(a, R - .4), (a + .6, R + 1.3), (a + 2.4, R + 1.3), (a + 3, R + .8), (a + L - 3, R + .8), (a + L - 2.4, R + 1.3), (a + L - .6, R + 1.3), (a + L, R - .4)], 'I', (0, Z), 'y', 64))
        add(lathe([(y1 - 2, R - .2), (y1 + .6, R - 2), (y1 + 1.2, R - 5), (y1 + 1.2, 6.4), (y1 - 6, 6)], 'I', (0, Z), 'y', 48, caps=False)); glow(lathe([(y1 - 7, 6.2), (y1 - 6.9, .02)], 'x', (0, Z), 'y', 28, caps=False), 'core', 'glow_acc'); m = y0 + (y1 - y0) * .30
        for k in range(4): add(lathe([(m + 5.2 * k, R - .2), (m + .7 + 5.2 * k, R + 1.9), (m + 4.2 + 5.2 * k, R + 1.9), (m + 4.9 + 5.2 * k, R - .2)], 'C', (0, Z), 'y', 48))                                          # 감은 끈
        for q in (-1, 1): # 파도: 접쇠 강판을 물결 모양으로 박음
            a, b = m + 27, y1 - 20; n = 5; W_ = [(a + (b - a) * i / 60, Z - 2 + 5.2 * math.sin(i / 60 * n * 2 * math.pi) * (1 - .0 * i) ) for i in range(61)]; P = [(a, Z - 9.4)] + W_ + [(b, Z - 9.4)]; w = prism(ccw(P), *sorted((q * (R - 4), q * (R + 4))), 'A', 'x'); w = isect(w, lathe([(y0, R + .7), (y1, R + .7)], 'A', (0, Z), 'y', 64)); setmat(w, 'A'); add(bevel(w, .25, 1, 30))
    def muz(s, g): y0, y1, R = g.muz[:3]; s.saya(g, y0 + 2, y1, g.Z, R * (.96 if g.key == 'mist' else 1)); tsuba(y0 - 3, g.Z, 30, 4, 9, 3.6) if g.key == 'mist' else None
    def stock(s, g):
        """칼자루 개머리판: 살짝 휜 자루를 끈으로 감고, 끝에 금 마개, 아래로 접쇠 받침"""
        N = nrm(g); yb, yf, toe, zt, hw, neck = g.stk; n = 30; cv = lambda u: 1.0 - .035 * math.sin(u * math.pi) - .02 * u; top = [N(u, cv(u)) for u in np.linspace(0, 1, n)]; h = lambda u: (zt - neck) * (1 - .30 * math.sin(min(1, u * 1.15) * math.pi * .5))
        st = [(p[0], (hw * (1 - .16 * u), p[1] - h(u), p[1], .5, 11, .5, 11)) for u, p in zip(np.linspace(0, 1, n), top)][::-1]; core_ = hull([(y, s.sect(p)) for y, p in st], 'S', .8); add(core_); W_ = hull([(y, s.sect(p, -1.5)) for y, p in st], 'K', 1); m = 7; C = []; L = (yf - yb - 46) / m
        for i in range(m): y = yf - 24 - L * (i + .5); k = np.interp(-y, [-q[0] for q in top], [q[1] for q in top]) - h((yf - y) / (yf - yb)) / 2; C += [prism(rp([(y - L * .40, k), (y, k - 7.8), (y + L * .40, k), (y, k + 7.8)], .8, 2), *sorted((q * 8, q * 40)), 'K', 'x') for q in (-1, 1)]
        cut(W_, C); add(bevel(W_, .7, 1, 30))
        for a, b in ((yf - 17, yf - 5), (yb + .4, yb + 17)): A_ = s.sect(tuple(np.interp(a, [q[0] for q in st], [q[1][i] for q in st]) for i in range(7)), -2.3); B_ = s.sect(tuple(np.interp(b, [q[0] for q in st], [q[1][i] for q in st]) for i in range(7)), -2.3); add(hull([(a, A_), (b, B_)], 'I', 1.2))
        add(prism(rp([N(.985, .06, 5), N(.985, .93, 6), N(.955, .93), N(.955, .5), N(.72, .5, 10), N(.60, .56, 12), N(.52, .62), N(.52, .5, 12), N(.68, .36, 14), N(.86, .05, 10)], 0, 5), -hw * .55, hw * .55, 'D2', 'x', ch=2.4)); add(prism(rp([N(1.0, .02, 8), N(1.0, .9, 8), N(.965, .96, 3), N(.962, .0, 3)], 0, 5), -hw * .9, hw * .9, 'rub', 'x', ch=3.6)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 물결 겹친 비늘(청해파) 창
        n = 3; p = (b - a - 6) / n; F = lambda t, d: ccw([m.p(t + p * .86 - d, 7.6 - d)] + [m.p(t + p * .86 - (p * .8 - d * 1.2) * math.sin(x) - d, (7.6 - d) * math.cos(x)) for x in np.linspace(0, math.pi, 15)][1:-1] + [m.p(t + p * .86 - d, -7.6 + d)]); return [F(a + 3 + p * i, 0) for i in range(n)], [F(a + 3 + p * i, 1.5) for i in range(n)]
    # ── 해머: 투구 고정쇠 + 갑옷 펌프 ──
    def pump(s, g):
        super().pump(g); f = rings(s, [(206, (18, 27, 60, .8, 5, .62, 9)), (214, (20.2, 24.6, 63, .8, 6, .6, 11)), (366, (20.2, 24.6, 63, .8, 6, .6, 11)), (378, (17.4, 28, 60, .8, 5, .62, 9))]); Y = np.linspace(222, 364, 8)
        for a, b in zip(Y, Y[1:]):
            for q in (-1, 1): add(prism(rp([(a + .8, 31), (b + 1, 31), (b + 2.6, 57.6), (a + 2.4, 57.6)], 1.4, 2), *sorted((q * 19.4, q * 22.2)), 'K', 'x', ch=.9)); [add(prism(rp([(a + 5, z), (b - 3.5, z), (b - 3.2, z + 2.6), (a + 5.3, z + 2.6)], .8, 2), *sorted((q * 21.6, q * 23.2)), 'C', 'x', ch=.5)) for z in (36, 40.4, 49, 53.4)]
    def pump_cut(s, g, P): setmat(P, 'R')
    def shroud_pat(s, g): return [[(163 + 27 * i, 0), (170 + 27 * i, -6.4), (177 + 27 * i, 0), (170 + 27 * i, 6.4)] for i in range(6)]
    def clamp(s, g):
        Z = g.Z; add(prism(rp([(-7, 32), (-13, 40), (-13, 60), (13, 60), (13, 40), (7, 32)], 3, 4), 462, 480, 'D2', 'y', ch=1.6)); D = lambda d, y0, y1, m: hull([(y, [((19.6 - d) * k * math.cos(a), Z - 6 + (27.4 - d) * k * math.sin(a)) for a in (math.pi * i / 24 for i in range(25))]) for y, k in ((y0, .86), (y0 + 5, .97), (y0 + 20, 1.0), (y1 - 9, .97), (y1, .80))], m, 0); H = D(0, 440, 492, 'K'); cut(H, lathe([(420, 11), (520, 11)], 'dark', (0, Z), 'y', 32)); add(bevel(H, .6, 1, 30))
        for a in (30, 60, 90, 120, 150): r = a * D2R; add(loft([[(c * (k + e) * math.cos(r) - math.sin(r) * w, y, Z - 6 + d * (k + e) * math.sin(r) + math.cos(r) * w) for e, w in ((-.02, -1.1), (.055, -.7), (.055, .7), (-.02, 1.1))] for y, k, c, d in ((442, .88, 19.6, 27.4), (446, .965, 19.6, 27.4), (460, 1.0, 19.6, 27.4), (482, .97, 19.6, 27.4), (490, .84, 19.6, 27.4))], 'I', 'rib'))   # 투구 쇠살
        for i in range(3): add(hull([(434 - 7 * i, [((22.6 + 2.4 * i) * math.cos(a), Z - 7 - 1.5 * i + 27 * math.sin(a)) for a in np.linspace(-.25, math.pi + .25, 27)]), (443 - 7 * i, [((20.4 + 2.2 * i) * math.cos(a), Z - 7 + 27.4 * math.sin(a)) for a in np.linspace(-.25, math.pi + .25, 27)])], 'R' if i % 2 else 'K', 0))   # 목가리개
        brim = prism(rp([(-20, 486), (-17, 500, 8), (0, 507, 20), (17, 500, 8), (20, 486)], 0, 5), Z + 7.4, Z + 10.2, 'K', 'z', ch=.9); cut(brim, lathe([(470, 11), (520, 11)], 'dark', (0, Z), 'y', 32)); add(brim)
        for q in (-1, 1): add(horn([(q * 3, 497, Z + 14), (q * 11, 500, Z + 17), (q * 19.4, 501, Z + 26), (q * 20.6, 499, Z + 40)], [3.4, 3.2, 2.4, .25], 'I', sq=(1, .5)))             # 초승달 뿔 장식
        add(lathe([(493, 5.4), (499.6, 5.4), (500.4, 4.6), (500.4, .02)], 'I', (0, Z + 15.4), seg=28))
    # ── 리볼버: 총열 아래 접쇠 총검 ──
    def hnlug(s, g):
        add(prism(rp([(96.4, 45.6), (96.4, 33, 4), (150, 33, 6), (166, 38), (166, 45.6)], 0, 5), -11.6, 11.6, 'K', 'x', ch=3.2)); C, E = blade([(150, 45.4), (186, 45.0), (222, 44.6), (252, 43), (274, 38.4)], [(150, 31), (186, 29.4), (222, 28.4), (252, 30), (276, 37.6)], 2.6, 6.6, 'A', 'chrome'); add(C, E, prism(rp([(146, 29), (154, 29), (154, 47), (146, 47)], 1.4, 2), -5.6, 5.6, 'I', 'x', ch=1.2))
    def hn_pat(s, g): return [[(112 + 21 * i, 78), (120 + 21 * i, 74), (128 + 21 * i, 78), (120 + 21 * i, 82)] for i in range(5)]
    def hnpanel(s, g): super().hnpanel(g); tsuba(97, 62, 23, 4, 11, 3.4, pat=True) if 0 else None
    # ── 칼: 단도 ──
    def blade(s, g):
        C, E = blade([(24, 44), (22.4, 86), (25, 128), (33, 168), (45, 200), (60, 224)], [(48, 44), (47, 86), (50, 128), (58, 168), (67, 198), (63, 226)], 3.1, 8.4, 'A', 'chrome', spch=3); add(C, E); [glow(prism(taper([(41, 52), (40, 90), (43, 130), (51, 168), (60, 200)], [0, 1.2, 1.2, 1.1, 0]), *sorted((q * 2.95, q * 3.35)), 'x', 'x'), 'edge', 'glow_acc') for q in (-1, 1)]; add(prism(rp([(21, 41), (51, 41), (49.6, 52, 2), (22, 52, 2)], 0, 3), -5.4, 5.4, 'I', 'x', ch=1.6))
    def guard(s, g):
        n = len(GROUPS.get(('root', 'body'), ())); tsuba(0, 0, 25, 4, .5, 4.4)
        for o in GROUPS[('root', 'body')][n:]: xf(o, Matrix.Translation((0, 35.5, 35.6)) @ Matrix.Rotation(90 * D2R, 4, 'X') @ Matrix.Diagonal((.74, 1, 1.22, 1)))
        add(prism(rp([(18, 31), (53, 31), (53, 39.4), (18, 39.4)], 1, 2), -8, 8, 'I', 'x', ch=1.4))
    def pommel(s, g): add(prism(rp([(-14, -68), (26, -68), (23, -80, 8), (-9, -80, 8)], 0, 6), -14, 14, 'I', 'x', ch=4)); [add(lathe([(q * 13.4, 3.4), (q * 14.8, 3.4), (q * 15.2, 2.6), (q * 15.2, .02)], 'K', (6, -74), 'x', 22)) for q in (-1, 1)]; add(horn([(0, -8, -74), (0, -22, -82), (0, -25, -98), (0, -20, -112)], [2.6, 2.6, 2.4, 2.2], 'C'), lathe([(-130, 1.2), (-128, 3.6), (-116, 2.8), (-112, 2.4)], 'C', (0, -20), 'z', 18))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('mist', 'nightfall'): text(L, '사무라이', 60 if k == 'mist' else 118, 78, 9, 'ink', 'DoHyeonK'); text(R, '검', -30, 72, 13, 'ink'); [glowline(q, [(-60, 53.6), (20, 53.6)], 1.2) for q in (L, R)]
        if k == 'hammer': text(R, '사무라이', 2, 66, 9, 'ink', 'DoHyeonK')
if __name__ == '__main__': Damascus.main()
