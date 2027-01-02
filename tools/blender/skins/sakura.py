# 벚꽃 세트: 꽃잎과 부채를 소재로 한 총. 앞덮개·소음기 = 겹겹이 포갠 꽃잎 · 총구 = 벌어진 다섯 잎 · 개머리판 = 펼친 접부채 · 탄약통 = 종이 등불 · 구멍 = 벚꽃 창
from chassis import *
def flower(cy, cz, r, rot=90, n=5, notch=.16, k=10):
    """벚꽃 외곽선: 잎마다 끝이 살짝 파임"""
    P = []
    for i in range(n):
        for j in range(k): u = (j + .5) / k * 2 - 1; a = (rot + 360 / n * (i + u / 2)) * D2R; q = (1 - abs(u) ** 2.6) ** .5 * .62 + .38 - notch * max(0, 1 - abs(u) * 3.4); P.append((cy + r * q * math.cos(a), cz + r * q * math.sin(a)))
    return ccw(P)
def leaf(cy, cz, L, w, ang, n=9): # 꽃잎 하나 (뿌리 → 끝)
    f = lambda u: w * math.sin(math.pi * u ** .72) ** .8; up = [(L * u, f(u)) for u in np.linspace(0, 1, n)][1:-1]; P = [(0, 0)] + up + [(L * .95, 0)] + [(a, -b) for a, b in up[::-1]]; c, s_ = math.cos(ang * D2R), math.sin(ang * D2R); return ccw([(cy + a * c - b * s_, cz + a * s_ + b * c) for a, b in P])
def petal(Z, ang, y0, y1, r0, r1, half, mat, t=1.5, bend=1.7, m=9, n=11, x=0):
    """총열 둘레에서 벌어지는 꽃잎 한 장"""
    R = []
    for u in np.linspace(0, 1, m):
        r = r0 + (r1 - r0) * u ** bend; y = y0 + (y1 - y0) * (u - .10 * u ** 3); w = half * (.52 + .48 * math.sin(math.pi * min(1, .18 + u * .62))) * (1 if u < .86 else (1 - ((u - .86) / .14) ** 2 * .45)); T = np.linspace(-1, 1, n); A = [(ang + w * v) * D2R for v in T]; dy = [(-2.6 * (1 - abs(v)) ** 2 - 2.4 * abs(v) ** 3) * (u ** 6) for v in T]; tt = t * (1 - .45 * u)
        R.append([(x + r * math.cos(a), y + d, Z + r * math.sin(a)) for a, d in zip(A, dy)] + [(x + (r + tt) * math.cos(a), y + d - .2, Z + (r + tt) * math.sin(a)) for a, d in zip(A[::-1], dy[::-1])])
    return loft(R, mat, 'petal')
class Sakura(Theme):
    id = 'sakura'; acc = '#ff8fc0'; TRIG = 'I'; LO = 'W'; W = 'W'; low = 'W'; M1 = 'K'; M2 = 'K2'; sights = 'K'; GR = 'K'; GP = 'grip'; cheekm = 'K'
    def pal(s):
        paint('A', 'cer', '#f29dba', '#f5b0c7', r=.27, micro='satin', wear=('#fff1f5', .25, 0, .35), grime=('#a8486c', .45), rub=1.06); paint('P2', 'cer', '#f7c6d6', '#f9d3df', r=.27, wear=('#ffffff', .25, 0, .35), grime=('#b8607f', .45), rub=1.05); paint('P3', 'cer', '#e6749c', '#ea82a7', r=.25, wear=('#ffdce8', .25, 0, .35), grime=('#7c2a48', .5), rub=1.06)
        paint('W', 'cer', '#f6eef0', '#f1e6e9', r=.28, wear=('#d9c2c9', .35, .1, .3), grime=('#a88490', .45), rub=1.02); paint('K', 'cerk', '#45202f', '#3c1b28', r=.3, wear=('#8d5a6b', .28, .3, .4), grime=('#1a0a11', .5), rub=1.2); paint('K2', 'gm2', '#5a3141', '#522b3a', r=.32, m=.5, wear=('#b98a9a', .25, .8, .45), grime=('#220f17', .55), rub=1.16)
        paint('I', 'brass', '#e0ac66', '#d39c54', r=.22, wear=('#ffe8c0', .18, 1, .4), grime=('#5e3418', .55)); paint('F', 'cer', '#fbe6ec', '#f8d8e2', r=.5, micro='poly', wear=None, grime=('#c08497', .5)); SPEC['ink'].update(col='#7a2f4b', c2='#7a2f4b', under='#f5b0c7')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=5.5 if not d else 3.6, n=5)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .86, z, zt - 3, .58, 15)), (y0 + 30, (hw, z, zt, .56, 16)), (y1 - 8, (hw, z, zt, .56, 16)), (y1, (hw * .95, z, zt - 1.4, .56, 15))]
    def fg_st(s, g): y0, y1, zb, zt, hw = g.fg; return [(y0, (hw * .95, zb + 1, zt - .8, .58, 15, .58, 15)), (y0 + 5, (hw, zb, zt, .58, 16, .58, 16)), (y1 - 14, (hw * .97, zb + 1, zt - 1, .58, 16, .58, 16)), (y1, (hw * .84, zb + 4, zt - 4, .58, 14, .58, 14))]
    FL = {'sentinel': [(132, 70, 11.5), (158, 75, 7)], 'rail': [(136, 72, 12.5), (165, 78, 7.5)], 'storm': []}
    def rec_pat(s, g): return [flower(y, z, r, 90 + 18 * i) for i, (y, z, r) in enumerate(s.FL.get(g.key, []))]
    def fore_pat(s, g):
        y0, y1, zb, zt, hw = g.fg; z = (zb + zt) / 2 + 3
        return [flower(y0 + 34, z, 15, 90), flower(y0 + 72, z + 7, 10, 126), flower(y0 + 98, z - 6, 7.5, 80), *[leaf(y0 + 128 + 34 * i, z + (5 if i % 2 else -6), 21, 4.6, -16 if i % 2 else 14) for i in range(int((y1 - y0 - 165) // 34) + 1)]] if g.key == 'rail' else []
    def belly(s, g):
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; add(prism(rp([(y0 + 8, z - 5), (y1 - 3, z - 5), (y1 - 3, z - 1), (y0 + 8, z - 1)], 1.5, 3), -g.lhw - 1.1, g.lhw + 1.1, 'I', 'x', ch=1.0))
    def petals(s, f, ys, mats, amp=9, k=3): return shingles(s, f, ys, lift=2.9, over=3, edge='S', amp=amp, zr=(20, 118), k=k, base=.3, bev=.5, mats=mats)
    def fore(s, g):
        if g.key == 'rail': return super().fore(g)
        y0, y1, zb, zt, hw = g.fg; st = smooth(s.fg_st(g), 12); f = rings(s, [(y, (p[0] - 2.6, p[1] + 2.4, p[2] - 2.4, *p[3:])) for y, p in s.fg_st(g)]); c = s.hull([(y, f(y)) for y, _ in st], 'P3', 0); cut(c, lathe([(y0 - 9, 10.5), (y1 + 9, 10.5)], 'dark', (0, g.Z), 'y', 30)); add(c); n = 6; Y = list(np.linspace(y0 + 1, y1 - 16, n + 1)); s.petals(f, Y, ['P3', 'A', 'P2', 'W', 'P2', 'A'], 10, 3); add(s.hull([(y1 - 5, f(y1)), (y1 + 1, tuple(np.array(f(y1)) - np.array((1.4, -1, 1, 0, 0, 0, 0))))], 'I', 0)) if 0 else None; add(lathe([(y1 - 4, 13), (y1 + 2, 13), (y1 + 3, 12), (y1 + 3, 9)], 'I', (0, g.Z), 'y', 40, caps=False))
    def band(s, g): y0, y1, r = g.bar; m = y0 + (y1 - y0) * .45; [add(lathe([(m + 7 * i, r + .2), (m + .8 + 7 * i, r + 2.6), (m + 4.2 + 7 * i, r + 2.6), (m + 5 + 7 * i, r + .2)], 'I', (0, g.Z), seg=40)) for i in ((0, 1) if y1 - y0 < 200 else (-4, -3, 3, 4))]
    def bloom(s, Z, y0, y1, r0, r1, t=1.7, inner=True):
        """벌어진 벚꽃 총구"""
        for i in range(5): add(petal(Z, 90 + 72 * i, y0, y1, r0, r1, 35, 'A' if i % 2 else 'A', t))
        if inner: [add(petal(Z, 54 + 72 * i, y0 + 2, y0 + (y1 - y0) * .78, r0 - 1.4, r1 * .74, 31, 'P2', t * .8)) for i in range(5)]
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]; Z = g.Z; r = {'sentinel': 9, 'storm': 10, 'rail': 13}[k]; L = y1 - y0
        add(lathe([(y0 - 2, r * .9), (y0, r + 1.2), (y0 + 7, r + 1.2), (y0 + 8, r)], 'I', (0, Z), 'y', 44)); add(lathe([(y0 + 6, r), (y0 + L * .46, r - .4), (y1 - 5, r - 2.0), (y1 - 4, r - 3), (y1 - 4, 6.6), (y0 + 12, 6)], 'K2', (0, Z), 'y', 36, caps=False)); glow(lathe([(y0 + 14, 6.1), (y0 + 14.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); s.bloom(Z, y0 + 5, y1 + 1, r + .2, R * 1.55)
        for i in range(5): a = (54 + 72 * i) * D2R; add(rod((math.cos(a) * (r - 1), y0 + L * .4, Z + math.sin(a) * (r - 1)), (math.cos(a) * (r + 2.4), y1 - 2, Z + math.sin(a) * (r + 2.4)), .7, 'I', 8, .1), ball((math.cos(a) * (r + 2.4), y1 - 1.4, Z + math.sin(a) * (r + 2.4)), 1.5, 'I', 10))
    def can(s, g): # 위스퍼 소음기: 겹겹이 감은 꽃봉오리
        Z = 62; y0, y1, R = g.muz[:3]; add(lathe([(163, 11), (165, 14.4), (173, 14.4), (174, 13)], 'I', (0, Z), seg=48)); o = lathe([(172, 11.4), (176, 12.6), (300, 12.6), (314, 9.4), (316, 8), (316, 6), (304, 5.6)], 'P3', (0, Z), 'y', 44, caps=False); add(o); glow(lathe([(305, 5.7), (305.1, .02)], 'x', (0, Z), 'y', 24, caps=False), 'core', 'glow_acc')
        for j, (a, b, r0, r1, m) in enumerate(((172, 222, 12.2, 15.3, 'P3'), (202, 254, 12.2, 15.3, 'A'), (234, 286, 12.2, 15.1, 'P2'), (266, 315, 12.0, 14.4, 'W'))): [add(petal(Z, 90 + 72 * i + 36 * j, a, b, r0, r1, 38, m, 1.3, 1.5)) for i in range(5)]
    # ── 개머리판: 펼친 부채 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; c = (yf + 4, zt - 17); L = c[0] - yb - 7; P = lambda r, a: (c[0] - r * math.cos(a * D2R), c[1] + r * math.sin(a * D2R)); lo = -math.degrees(math.atan2(c[1] - toe - 4, L)) ; hi = math.degrees(math.asin(min(.99, (zt - c[1] - 1) / L))); n = 7; A = np.linspace(lo, hi, n + 1); r0 = 52
        arc = lambda r, a, b, m=6: [P(r, t) for t in np.linspace(a, b, m)]
        for i in range(n):
            a, b = A[i], A[i + 1]; w = hw * (.80 if i % 2 else .62); add(prism(ccw(arc(r0, a, b, 4) + arc(L - 3, a, b, 7)[::-1]), -w, w, 'A' if i % 2 else 'P2', 'x', ch=.8))
        fl = prism(ccw(arc(L - 46, lo, hi, 20) + arc(L - 43.5, lo, hi, 20)[::-1]), -hw * .84, hw * .84, 'I', 'x', ch=.4); add(fl); add(prism(ccw(arc(L - 7, lo, hi, 24) + arc(L - 2, lo, hi, 24)[::-1]), -hw * .90, hw * .90, 'I', 'x', ch=.9))
        for a in A[1:-1]: p, q = P(20, a), P(L - 4, a); d = np.array(q) - np.array(p); m = np.array([-d[1], d[0]]) / np.linalg.norm(d); add(prism(ccw([tuple(np.array(p) + m * 1.2), tuple(np.array(q) + m * 1.7), tuple(np.array(q) - m * 1.7), tuple(np.array(p) - m * 1.2)]), -hw * .87, hw * .87, 'K', 'x', ch=.4))
        for a, e in ((lo, -1), (hi, 1)): p, q = P(8, a), P(L - 2, a); d = np.array(q) - np.array(p); m = np.array([-d[1], d[0]]) / np.linalg.norm(d) * (1 if (d[0] * 0 + 1) else 1); m = m if m[1] * e > 0 else -m; add(prism(rp([tuple(np.array(p) + m * 3.6), tuple(np.array(q) + m * 3.4), tuple(np.array(q) - m * 2.6), tuple(np.array(p) - m * 5.4)], 2.4, 4), -hw * .98, hw * .98, 'K', 'x', ch=2.2))      # 바깥 부챗살
        add(prism(rp([(yf + .4, zt - 2, 4), (yf + .4, neck + 1, 5), (yf - 26, neck + 4, 9), (yf - 44, zt - 24, 12), (yf - 34, zt - 3, 9)], 0, 5), -hw + .2, hw - .2, 'W', 'x', ch=2.8)); [add(lathe([(q * (hw - 1.4), 7.4), (q * (hw + .8), 7.4), (q * (hw + 1.6), 6.4), (q * (hw + 1.6), .02)], 'I', (yf - 17, zt - 17), 'x', 5 * 6)) for q in (-1, 1)]; [add(prism(flower(yf - 17, zt - 17, 5.2), *sorted((q * (hw + 1.5), q * (hw + 2.3))), 'P3', 'x')) for q in (-1, 1)]
        add(prism(rp([P(L - 1, lo - 1.2), *arc(L + 6, lo - 1, hi + .6, 14), P(L - 1, hi + .6)][::1], 1, 2), -hw, hw, 'rub', 'x', ch=3.0))
        for a, r in ((A[1] * .55 + A[2] * .45, L - 24), (A[3] * .5 + A[4] * .5, L - 27), (A[5] * .5 + A[6] * .5, L - 22)): y, z = P(r, a); [add(prism(flower(y, z, 8.4, 90 + a * 7), *sorted((q * hw * .6, q * hw * .86)), 'P3', 'x', ch0=(.3 if q < 0 else 0), ch=(.3 if q > 0 else 0))) for q in (-1, 1)]
        s.hinge(g)
    def mag_pat(s, g, m, a, b): # 꽃잎 창 여러 장
        n = 4; p = (b - a - 4) / n; F = lambda t, L, w: ccw([m.p(t + L * u, v) for u, v in [(0, 0)] + [(u, w * math.sin(math.pi * u ** .72) ** .8) for u in np.linspace(.08, .95, 9)] + [(.93, 0)] + [(u, -w * math.sin(math.pi * u ** .72) ** .8) for u in np.linspace(.95, .08, 9)]]); return [F(a + 2 + p * i, p * .84, 7.4) for i in range(n)], [F(a + 3.2 + p * i, p * .84 - 2.4, 6.0) for i in range(n)]
    # ── 기관총: 꽃잎 덮개 몸통 + 종이 등불 탄약통 ──
    def magbox(s, g, X): pass
    def mag(s, g):
        if g.key != 'storm': return super().mag(g)
        y, z0, z1 = 154, 18, -84; prof = lambda d: [(a, r - d) for a, r in zip(np.linspace(z1, z0, 15), [30, 38, 44, 48, 50.6, 52, 52.6, 52.8, 52.6, 52, 50.6, 48, 44, 38, 30])]; b = lathe(prof(0), 'F', (0, y), 'z', 64) ; xf(b, Matrix.Diagonal((.58, 1, 1, 1))); add(b)
        for i in range(1, 14): a, r = prof(0)[i]; o = lathe([(a - 1, r - .6), (a - .6, r + 1.1), (a + .6, r + 1.1), (a + 1, r - .6)], 'P3', (0, y), 'z', 64, caps=False); xf(o, Matrix.Diagonal((.58, 1, 1, 1))); add(o)
        for a, b_, r, m in ((z0 - 2, z0 + 9, 34, 'K'), (z1 - 8, z1 + 2, 34, 'K'), (z0 + 7, z0 + 11, 30, 'I'), (z1 - 11, z1 - 7, 30, 'I')): o = lathe([(a, r - 1.2), (a + 1.2, r), (b_ - 1.2, r), (b_, r - 1.2)], m, (0, y), 'z', 64); xf(o, Matrix.Diagonal((.64, 1, 1, 1))); add(o)
        for q in (-1, 1): X = sorted((q * 26, q * 31.6)); add(prism(flower(y, -33, 25), *X, 'P3', 'x', ch0=(1 if q < 0 else 0), ch=(1 if q > 0 else 0))); [add(prism(rp([(y + 3.2 * math.cos(t) - 1, -33 + 3.2 * math.sin(t)), (y + 12 * math.cos(t) - .6 * math.sin(t), -33 + 12 * math.sin(t) + .6 * math.cos(t)), (y + 12 * math.cos(t) + .6 * math.sin(t), -33 + 12 * math.sin(t) - .6 * math.cos(t))], 0), *sorted((q * 31, q * 32.3)), 'I', 'x')) for t in (2 * math.pi * i / 5 + .31 for i in range(5))]; glow(prism(circ(y, -33, 4.6, 24), *sorted((q * 31.4, q * 32.6)), 'x', 'x'), 'cell', 'glow_acc')
        add(prism(rp([(120, 26), (190, 26), (190, 46), (120, 46)], 2, 3), -14, 14, s.M2, 'x', ch=1.4)); [add(*slug((-10, 132 + 12 * i, 48.4), (1, 0, 0), 3.8, 24)) for i in range(4)]
    # ── 위스퍼 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .9, 38, zt - 2.8, .6, 11)), (y0 + 7, (hw, 38, zt, .58, 12)), (y1 - 16, (hw, 38, zt, .58, 12)), (y1, (hw * .88, 38, zt - 3, .58, 11))]
    def sl_pat(s, g): return [flower(112, 63.5, 7.6), leaf(125, 62, 13, 3.4, 10), leaf(141, 65, 11, 3.0, -14)]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def base(s, g): add(mbase(mat='I'))
    # ── 칼: 꽃가지 단검 ──
    def blade(s, g):
        C, E = blade([(27, 44), (21, 78), (20, 116), (26, 154), (37, 190), (52, 222)], [(46, 44), (50, 78), (54, 116), (57, 154), (58, 190), (53, 224)], 3.1, 9, 'A', 'chrome', spch=3); cut(C, [prism(p, -20, 20, 'dark', 'x') for p in (flower(36, 74, 7.6), leaf(33, 92, 17, 4.0, 88), leaf(35.5, 116, 16, 3.6, 78), leaf(40, 139, 14, 3.0, 74))]); add(C, E); add(prism(rp([(20, 41), (53, 41), (51, 52, 4), (22, 52, 4)], 0, 4), -5.6, 5.6, 'I', 'x', ch=1.6))
    def guard(s, g):
        o = prism(flower(0, 0, 31, 90), -2.4, 2.4, 'P2', 'z', ch=1.0, ch0=1.0); r = prism(flower(0, 0, 33.4, 90), -1.5, 1.5, 'I', 'z'); [add(xf(q, Matrix.Translation((0, 36, 35.6)) @ Matrix.Diagonal((.66, 1.04, 1, 1)))) for q in (o, r)]; add(prism(rp([(18, 29), (54, 29), (54, 33.4), (18, 33.4)], 1, 2), -9, 9, 'I', 'x', ch=1.4))
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -13, 13, 'W', 'x', ch=3)); [add(petal(0, 90 + 72 * i, 0, 15, 7, 15, 34, 'A', 1.6)) for i in range(5)]; n = GROUPS[('root', 'body')][-5:]; [xf(o, Matrix.Translation((0, 7, -80)) @ Matrix.Rotation(-90 * D2R, 4, 'X')) for o in n]; add(ball((0, 7, -84), 5.4, 'I', 20))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('sentinel', 'rail'): text(L, '벚꽃', 92 if k == 'sentinel' else 92, 66, 13, 'ink', 'DoHyeonK'); [glowline(q, [(-66, 60.6), (2, 60.6)], 1.2) for q in (L, R)]
        if k == 'storm': text(L, '벚꽃', 118, 67, 14, 'ink', 'DoHyeonK'); text(R, '벚꽃', 20, 68, 12, 'ink', 'DoHyeonK')
        if k == 'whisper': text(Side('L', ('slide', 'body')), '벚꽃', 78, 62, 8, 'ink', 'DoHyeonK')
if __name__ == '__main__': Sakura.main()
