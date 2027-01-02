# 다크 매터 보이드 세트: 블랙홀과 부서져 떠 있는 물질을 소재로 한 총. 앞덮개 = 보랏빛 심에서 갈라져 나간 조각들 · 총구 = 블랙홀과 강착 원반 · 개머리판 = 입방체로 흩어지는 덩어리 · 탄통 = 사건의 지평선 · 칼 = 조각난 날
from chassis import *
EY = 'glow_eye'
def shr(P, d): # 다각형을 안쪽으로 d 만큼 (볼록 다각형)
    P = ccw(P); n = len(P); O = []
    for i in range(n):
        a, b, c = np.array(P[i - 1]), np.array(P[i]), np.array(P[(i + 1) % n]); u = (b - a) / np.linalg.norm(b - a); v = (c - b) / np.linalg.norm(c - b); m, k = np.array([-u[1], u[0]]), np.array([-v[1], v[0]]); w = m + k; w /= max(.2, 1 + float(m @ k)); O.append(tuple(b + w * d))
    return O
class DarkMatter(Theme):
    id = 'darkmatter'; acc = '#8f1cff'; TRIG = 'V'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#15101f', '#0f0b18', r=.26, micro='satin', wear=('#8a6fc0', .18, .2, .35), grime=('#030206', .4), rub=1.4); paint('V', 'cer', '#5a2a92', '#48207a', r=.2, m=.5, wear=('#cfa6ff', .2, .6, .4), grime=('#14062a', .5), rub=1.2); paint('K', 'cerk', '#0c0a12', '#09080e', r=.5, wear=('#4c4262', .28, .2, .5), grime=('#020203', .5), rub=1.35); paint('K2', 'gm2', '#37303f', '#2f2937', r=.34, m=.8, wear=('#9a8cb4', .24, 1, .5), grime=('#0b0910', .55), rub=1.2); SPEC['ink'].update(col='#c05cff', c2='#c05cff', under='#0f0b18')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=1.2 if not d else .8, n=2)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .86, z, zt - 3, .46, 17)), (y0 + 24, (hw, z, zt, .44, 19)), (y1 - 16, (hw, z, zt, .44, 19)), (y1, (hw * .92, z, zt - 2, .46, 17))]
    SH = {'nightfall': (118, 184, 56, 85), 'falcon': (112, 166, 60, 85)}
    def rec_pat(s, g): # 몸통 앞쪽이 조각나기 시작함
        if g.key not in s.SH: return []
        a, b, c, d = s.SH[g.key]; w = b - a; h = d - c; f = lambda u, v: (a + w * u, c + h * v); m = lambda P, t=1.9: taper([f(*p) for p in P], [0] + [t] * (len(P) - 2) + [0]); return [m([(0, .25), (.28, .52), (.50, .40), (.78, .72), (1.02, .60)]), m([(.34, .98), (.42, .74), (.50, .48)], 1.5), m([(.56, .0), (.66, .26), (.76, .62)], 1.5)]
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[-1][1]; glow(prism(rect(y0 + 14, z - 3.4, y1 - 6, z - 1.8, .5), -g.lhw - .5, g.lhw + .5, 'x', 'x'), 'glow', 'glow_acc')
    def shatter(s, body, tiles, gap, spread, mid, core=None, mats=('A',)):
        """덩어리를 조각으로 나누고 조금씩 바깥으로 띄움. tiles = 옆에서 본 볼록 다각형들"""
        for i, P in enumerate(tiles):
            g_, sp = gap(i), spread(i); o = dup(body); isect(o, prism(shr(P, g_), -60, 60, 'dark', 'x'))
            if len(o.data.polygons) < 4: rm(o); continue
            c = np.mean(np.array(P), axis=0); xf(o, Matrix.Translation((0, *(c * 1)))  @ Matrix.Diagonal((1 + sp, 1, 1 + sp * .7, 1)) @ Matrix.Translation((0, *(-c)))); setmat(o, mats[i % len(mats)]); add(bevel(o, .9, 1, 24))
        rm(body)
    def tiles(s, y0, y1, zb, zt, n, seed=3, mid=.5):
        """가로 띠를 비스듬한 금으로 나눈 타일"""
        r = np.random.RandomState(seed); T = []; X = lambda u, k: y0 + (y1 - y0) * u; E = [[0.0] + [(i + (.5 if j else 0) + r.uniform(-.14, .14)) / n for i in range(1, n)] + [1.0] for j in range(2)]; h = zt - zb; M = lambda y: zb + h * (mid + .07 * math.sin(y * .034 + seed)); sl = h * .16
        for j in range(2):
            for a, b in zip(E[j], E[j][1:]):
                ya, yb = X(a, j), X(b, j); la = 0 if a == 0 else sl; lb = 0 if b == 1 else sl
                T.append([(ya + la, M(ya)), (yb + lb, M(yb)), (yb - lb, zt + 2), (ya - la, zt + 2)] if j == 0 else [(ya - la, zb - 2), (yb - lb, zb - 2), (yb + lb, M(yb)), (ya + la, M(ya))])
        return T
    def fore(s, g):
        """빛나는 심 둘레에서 조각조각 갈라져 떠 있는 껍데기 (앞으로 갈수록 더 벌어짐)"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; L = y1 - y0; st = [(y0, (hw, zb, zt, .46, 18, .46, 18)), (y0 + L * .5, (hw * .98, zb + 1, zt - .6, .46, 18, .46, 18)), (y1, (hw * .84, zb + 6, zt - 4, .46, 16, .46, 16))]; B = s.hull(st, 'A', 0); cut(B, s.hull([(y, (p[0] - 6.2, p[1] + 6.4, p[2] - 6.4, *p[3:])) for y, p in [(y0 - 9, st[0][1]), (y0 + L * .5, st[1][1]), (y1 + 9, st[2][1])]], 'dark', 0)); T = s.tiles(y0, y1, zb, zt, 4 if L > 220 else 3, {'nightfall': 3, 'falcon': 5, 'storm': 8}.get(g.key, 2)); u = lambda i: (np.mean([p[0] for p in T[i]]) - y0) / L; s.shatter(B, T, lambda i: 1.2 + 2.0 * u(i), lambda i: .11 * u(i) ** 1.4, None, mats=('A',))
        C = s.hull([(y0 - .5, (hw - 7.4, zb + 7.6, zt - 7.6, .5, 12, .5, 12)), (y1 - 9, (hw - 8.4, zb + 9, zt - 9, .5, 11, .5, 11)), (y1 - 4, (hw - 11, zb + 14, zt - 13, .5, 9, .5, 9))], 'K', 0); cut(C, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(C); [glow(prism(rect(y0 + 2, zb + 12, y1 - 10, zt - 13, 2), *sorted((q * (hw - 9), q * (hw - 6.9))), 'x', 'x'), 'core', 'glow_acc') for q in (-1, 1)]; add(lathe([(y0, 9.4), (y1 + 2, 9.4), (y1 + 3, 8)], 'K2', (0, Z), 'y', 40))
    def band(s, g): # 떠 있는 고리
        y0, y1, r = g.bar; L = y1 - y0
        if L < 50: return
        for m in ((y0 + L * .5,) if L < 150 else (y0 + L * .28, y0 + L * .62)): [add(plate(g.Z, a, [(m - 7, r + 2.6, 50), (m - 6, r + 4.6, 50), (m + 6, r + 4.6, 50), (m + 7, r + 2.6, 50)], 'A', 2.2, 10)) for a in (30, 150, 270)]; glow(lathe([(m - 3, r + .2), (m - 2.6, r + 1.7), (m + 2.6, r + 1.7), (m + 3, r + .2)], 'x', (0, g.Z), 'y', 36, caps=False), 'core', 'glow_acc')
    def hole(s, Z, y0, y1, r, R, rb=6.2):
        """블랙홀 총구: 검은 구 + 빛나는 강착 원반 + 부서진 바깥 고리"""
        L = y1 - y0; ym = y0 + L * .50; rr = max(r * 1.08, rb + 3.4); a0 = math.asin(min(1, (rb + 1.0) / rr)); P = [(ym - rr * math.cos(t) * 1.15, rr * math.sin(t)) for t in np.linspace(a0, math.pi - a0, 18)]; add(lathe([(y0 - 3, r * .72), (y0, r * .86), (y0 + 3, r * .86), (P[0][0] + 1.5, rb + 2.2)], 'K2', (0, Z), 'y', 44)); add(lathe(P + [(y1 - 1, rb + 1.6), (y1 + 1, rb + .8), (y1 + 1, rb), (y0 + 9, rb - .6)], 'A', (0, Z), 'y', 48, caps=False)); glow(lathe([(y0 + 10, rb - .5), (y0 + 10.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        glow(lathe([(ym - 1.0, rr - .6), (ym - .5, R * .93), (ym + .5, R * .93), (ym + 1.0, rr - .6)], 'x', (0, Z), 'y', 64, caps=False), 'glow', 'glow_acc')
        for a, w, k in ((90, 42, 1.0), (182, 34, 1.03), (262, 30, 1.0), (338, 36, 1.05)): add(bevel(plate(Z, a, [(ym - 5.0, R * .98 * k, w - 7), (ym - 3.4, R * 1.10 * k, w), (ym + 3.4, R * 1.10 * k, w), (ym + 5.0, R * .98 * k, w - 7)], 'A', R * .12, 12), .6, 1, 24))
        [add(rod((rr * .8 * math.cos(a * D2R), ym - 4, Z + rr * .8 * math.sin(a * D2R)), (R * 1.02 * math.cos(a * D2R), ym - 2, Z + R * 1.02 * math.sin(a * D2R)), 1.5, 'K2', 10, .2)) for a in (90, 182, 262, 338)]
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]
        if k == 'nightfall': # 소음기: 조각나 떠 있는 관
            L = y1 - y0; B = lathe([(y0, R * .6), (y0 + 1, R * .96), (y1 - 2, R * .96), (y1, R * .84), (y1, R * .6)], 'A', (0, g.Z), 'y', 10, a0=math.pi / 10); cut(B, lathe([(y0 - 9, R * .66), (y1 + 9, R * .66)], 'dark', (0, g.Z), 'y', 30)); T = s.tiles(y0, y1, g.Z - R, g.Z + R, 3, 11); s.shatter(B, T, lambda i: 1.3, lambda i: .05, None, mats=('A', 'A', 'V')); add(lathe([(y0 - 1, 8.4), (y1 - 5, 8.4), (y1 - 1, 8.0), (y1 - 1, 6.2), (y1 - 9, 5.7)], 'K', (0, g.Z), 'y', 36, caps=False)); glow(lathe([(y0 + 3, 8.5), (y0 + 3.5, R * .58), (y1 - 8, R * .58), (y1 - 7.5, 8.5)], 'x', (0, g.Z), 'y', 36, caps=False), 'core', 'glow_acc'); glow(lathe([(y1 - 8, 5.8), (y1 - 7.9, .02)], 'x', (0, g.Z), 'y', 26, caps=False), 'core', 'glow_acc'); return
        s.hole(g.Z, y0, y1, R * .95, R * {'falcon': 1.95}.get(k, 1.7))
    # ── 개머리판: 입방체로 흩어짐 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); H = zt - toe; L = yf - yb; c = H / 5.0; add(prism([N(0, .58), N(.10, .58), N(.16, .66), N(.16, .97), N(.10, 1.0), N(0, .99)], -hw + .5, hw - .5, 'K', 'x', ch=(3.4, 2.8), ch0=(3.4, 2.8))); ye = N(.95, 0)[0]; zc = zt - c * .62; n = max(5, int(round(L * .80 / (c * 1.02)))); p = (N(.15, 0)[0] - ye) / n
        add(prism(rp([(ye - 1, zc - 4), (N(.12, 0)[0], zc - 4), (N(.12, 0)[0], zc + 4), (ye - 1, zc + 4)], 1, 2), -4, 4, 'K2', 'x', ch=1.4)); low = lambda i: 1 if i < n * .42 else 2 if i < n * .6 else 3 if i < n * .78 else 5   # 뒤로 갈수록 아래로 자람
        r = np.random.RandomState(4)
        for i in range(n):
            u = i / (n - 1)
            for j in range(low(i)):
                e = abs(u - .55); k = .97 - .30 * max(0, 1 - e * 3.2) * (1 if j else .35) - .07 * j * (1 - u); q = c * k; cy = N(.15, 0)[0] - p * (i + .5); cz = zc - c * 1.0 * j; w = (hw - .6) * (.98 - .16 * max(0, 1 - e * 3)); dz = r.uniform(-1, 1) * 1.2 * (1 - k) * 4; m = 'V' if (i * 3 + j * 5) % 11 == 0 else 'A'
                o = box(-w, w, cy - q * .5, cy + q * .5, cz - q * .5 + dz, cz + q * .5 + dz, m); add(bevel(o, 1.3, 1, 30))
        Q = [(N(.15, 0)[0] - p * (n * .44), zc - c * .2), (ye + 2, zc - c * .2), (ye + 2, zc - c * 3.9), (ye + p * .8, zc - c * 3.9), (N(.15, 0)[0] - p * (n * .62), zc - c * 1.3)]; glow(prism(ccw(Q), -hw * .42, hw * .42, 'x', 'x'), 'core', 'glow_acc')
        add(prism(rp([N(.945, -.02, 4), N(1.0, -.02, 4), N(1.0, 1.0, 4), N(.945, 1.0, 4)], 0, 3), -hw + .3, hw - .3, 'K', 'x', ch=2.4)); add(prism(rp([N(.99, .0, 5), N(1.04, .02, 5), N(1.04, .96, 6), N(.99, .99, 5)], 0, 3), -hw * .9, hw * .9, 'rub', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 갈라진 틈
        L = b - a; C = [(a + 2, 1.5), (a + L * .28, -3.6), (a + L * .46, 2.6), (a + L * .70, -2.0), (b - 2, 2.4)]; Ps = [m.p(*q) for q in C]; return [taper(Ps, [0, 5.4, 6.4, 5.0, 0])], [taper(Ps, [0, 3.6, 4.4, 3.2, 0])]
    # ── 스톰: 탄통 = 사건의 지평선 ──
    def storm_st(s, g): return [(-88, (20, 40, 97, .46, 17)), (-66, (23.0, 40, 101, .44, 19)), (-34, (23.0, 40, 106, .44, 19)), (190, (23.0, 40, 107.6, .44, 19)), (198, (21.6, 40, 104, .46, 17))]
    def magbox(s, g, X):
        cy, cz, R = 154, -26, 27
        cut(X, *[lathe([(q * 17, R + 9), (q * 40, R + 13)], 'dark', (cy, cz), 'x', 56) for q in (-1, 1)])
        for q in (-1, 1):
            add(lathe([(q * 15, 15), (q * 20, 14.6), (q * 25, 12.2), (q * 28.4, 8), (q * 29.8, 3), (q * 30, .02)], 'K', (cy, cz), 'x', 48)); glow(lathe([(q * 18.6, 15), (q * 20.6, 21), (q * 20.4, 25), (q * 18.4, 33)], 'x', (cy, cz), 'x', 64, caps=False), 'cell', 'glow_acc'); A_ = [(cy - 33, cz - 1.2), (cy - 14, cz - 2.6), (cy + 14, cz - 2.6), (cy + 33, cz - 1.2), (cy + 33, cz + 1.2), (cy + 14, cz + 2.0), (cy - 14, cz + 2.0), (cy - 33, cz + 1.2)]; glow(loft([[(q * (20.8 if abs(y - cy) > 20 else 30.6), y, z) for y, z in A_], [(q * (21.6 if abs(y - cy) > 20 else 31.4), y, z) for y, z in A_]], 'x', 'disk'), 'glow', 'glow_acc')
            [add(bevel(xf(o, Matrix.Identity(4)) or o, .5, 1, 24)) for o in [prism(ccw([(cy + r * math.cos(t * D2R), cz + r * math.sin(t * D2R)) for r, T in ((R + 1.4, np.linspace(a, b, 8)), (R + 7.4, np.linspace(b, a, 8))) for t in T]), *sorted((q * 20, q * 27.4)), 'V' if a == 20 else 'A', 'x') for a, b in ((20, 84), (96, 150), (162, 232), (246, 300), (312, 368))]]
    # ── 스웜 ──
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .9, 38, zt - 2, .46, 13)), (y0 + 8, (hw, 38, zt, .44, 14)), (y1 - 8, (hw, 38, zt, .44, 14)), (y1, (hw * .9, 38, zt - 2, .46, 13))]
    def sl_pat(s, g): return [taper([(112, 57), (130, 65), (146, 59), (164, 68), (186, 62)], [0, 2.6, 3.0, 2.6, 0]), taper([(140, 76), (143, 68), (147, 60)], [0, 1.8, 0]), taper([(158, 52), (162, 60), (165, 67)], [0, 1.8, 0])]
    def comp(s, g): y0, y1, R = g.muz[:3]; s.hole(63, y0 + 1, y1 + 2, 11.0, 16.8, 6)
    # ── 칼: 조각난 날 ──
    def blade(s, g):
        S_ = [(25, 44), (20, 80), (19, 120), (23, 160), (36, 200), (56, 236)]; E_ = [(49, 44), (53, 80), (55, 120), (58, 160), (62, 196), (59, 238)]; C, E = blade(S_, E_, 4.0, 10, 'A', 'V', k=3, spch=3.0); K_ = [taper([(8, 84), (30, 92), (44, 82), (70, 96)], [3.0, 2.6, 2.6, 3.0]), taper([(8, 132), (26, 122), (42, 136), (70, 126)], [3.6, 3.0, 3.0, 3.6]), taper([(10, 168), (32, 176), (46, 164), (74, 178)], [4.2, 3.6, 3.6, 4.2]), taper([(16, 206), (44, 200), (74, 212)], [4.4, 4.0, 4.4])]; [cut(o, [prism(p, -20, 20, 'dark', 'x') for p in K_]) for o in (C, E)]; add(C, E); glow(prism(ccw([(31, 46), (28.5, 90), (28, 130), (33, 172), (47, 214), (52, 212), (47, 170), (42, 130), (40, 90), (39, 46)]), -1.5, 1.5, 'x', 'x'), 'edge', 'glow_acc'); add(prism([(22, 41), (52, 41), (50, 52), (24, 52)], -5.8, 5.8, 'K2', 'x', ch=(2.4, 2), ch0=(2.4, 2)))
    def guard(s, g): add(box(-10.6, 10.6, 14, 58, 29, 42, 'A')); [add(bevel(box(-w, w, y - d, y + d, z - d, z + d, m), 1.0, 1, 30)) for y, z, d, w, m in ((2, 36, 6.4, 8.6, 'A'), (72, 35, 6.6, 8.6, 'A'), (-11, 42, 4.0, 5.6, 'V'), (85, 29, 4.0, 5.6, 'V'))]; glow(rod((0, -10, 37), (0, 84, 34), 2.0, 'x', 10, .1), 'glow', 'glow_acc')
    def pommel(s, g): add(prism(rp(s.POM, 0, 3), -12.4, 12.4, 'K', 'x', ch=2.6)); [add(bevel(box(-w, w, 7 + y - d, 7 + y + d, z - d, z + d, m), 1.0, 1, 30)) for y, z, d, w, m in ((-5, -84, 5.2, 7.4, 'A'), (8, -87, 4.2, 6, 'V'), (1, -96, 3.2, 4.4, 'A'))]; glow(rod((0, 7, -78), (0, 8, -94), 2.0, 'x', 10, .1), 'glow', 'glow_acc')
    def detail(s, g): pass
if __name__ == '__main__': DarkMatter.main()
