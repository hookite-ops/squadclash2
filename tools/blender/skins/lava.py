# 용암 세트: 화산을 소재로 한 총. 몸통 = 굳은 현무암 껍질과 갈라진 틈 속 마그마 · 앞덮개 = 주상절리 기둥 다발 · 총구 = 분화구 · 탄약통 = 용광로 · 칼 = 달궈진 날
from chassis import *
def crack(P, W, seed=0, amp=2.2, n=3):
    """들쭉날쭉 갈라진 틈. P 가운데선, W 폭"""
    r = np.random.RandomState(seed); Q, V = [], []
    for i, (a, b) in enumerate(zip(P, P[1:])):
        a, b = np.array(a, float), np.array(b, float); d = b - a; m = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9)
        for k in range(n): u = k / n; Q.append(a + d * u + m * (r.uniform(-amp, amp) if (i or k) else 0)); V.append(W[i] + (W[i + 1] - W[i]) * u)
    Q.append(np.array(P[-1], float)); V.append(W[-1]); L, R_ = [], []
    for i, (q, w) in enumerate(zip(Q, V)):
        d = Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]; m = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9); j = r.uniform(.75, 1.25); L.append(tuple(q + m * w * .5 * j)); R_.append(tuple(q - m * w * .5 * (2 - j)))
    out = [L[0]]; 
    for q in L[1:] + R_[::-1]:
        if math.dist(q, out[-1]) > .25: out.append(q)
    return ccw(out if math.dist(out[0], out[-1]) > .25 else out[:-1])
def hexp(x, z, r, a0=0): return [(x + r * math.cos(a0 + math.pi / 3 * i), z + r * math.sin(a0 + math.pi / 3 * i)) for i in range(6)]
class Lava(Theme):
    id = 'lava'; acc = '#ff6a10'; TRIG = 'K2'; LO = 'K'; W = 'K'; low = 'K'; sights = 'K'; cheekm = 'K'; d = 3.4
    def pal(s):
        paint('A', 'cer', '#332f2e', '#232020', r=.62, micro='rock', wear=('#7d6a60', .5, .05, .5), grime=('#120a08', .5), rub=1.25); paint('B', 'cer', '#443d3a', '#312c2a', r=.6, micro='rock', wear=('#8f7b70', .5, .05, .5), grime=('#170d0a', .5), rub=1.2); paint('K', 'cerk', '#1a1513', '#15100f', r=.4, wear=('#5b4b43', .35, .3, .45), grime=('#080504', .5), rub=1.3); paint('K2', 'burnt', '#6b4a3c', '#54382e', r=.34, m=.9, micro='heat', wear=('#d99a6a', .24, 1, .5), grime=('#1d0d08', .6), rub=1.15); SPEC['ink'].update(col='#ff8a2a', c2='#ff8a2a', under='#2a2220')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=1.0, n=2)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .87, z, zt - 3, .50, 15)), (y0 + 26, (hw * 1.02, z, zt, .52, 15)), (y0 + (y1 - y0) * .5, (hw * .99, z, zt - .6, .50, 16)), (y1 - 22, (hw * 1.03, z, zt, .52, 15)), (y1, (hw * .96, z, zt - 2, .50, 14))]
    CR = {'titan': [([(190, 86), (160, 74), (128, 70), (96, 79), (70, 84)], [5, 4.4, 5, 3.4, 0]), ([(128, 70), (118, 61), (100, 56)], [4.4, 3.2, 0]), ([(160, 74), (152, 62), (150, 54)], [3.6, 2.6, 0]), ([(-74, 80), (-46, 72), (-18, 76), (0, 66)], [4.6, 4.2, 3, 0])],
          'falcon': [([(170, 84), (146, 74), (118, 71), (96, 62)], [5, 4.6, 3.6, 0]), ([(146, 74), (140, 63), (132, 58)], [3.6, 2.6, 0]), ([(-66, 84), (-62, 74)], [3, 0])],
          'storm': [([(196, 100), (168, 92), (140, 95), (104, 88)], [5, 4.6, 3.4, 0]), ([(-30, 92), (-18, 97), (-8, 94)], [3.4, 2.6, 0]), ([(194, 72), (176, 66), (162, 69)], [4, 3, 0]), ([(-80, 88), (-56, 78), (-40, 70), (-38, 62)], [4.4, 4.4, 3, 0])]}
    def rec_pat(s, g): return [crack(P, W, 7 * i + len(g.key)) for i, (P, W) in enumerate(s.CR.get(g.key, []))]
    def under(s, st, d=3.2, trimz=None): # 껍질 아래의 마그마 덩어리
        o = s.hull([(y + (2 if i == 0 else -2 if i == len(st) - 1 else 0), p) for i, (y, p) in enumerate(st)], 'x', d=d); return o
    def upper(s, g):
        st = smooth(s.rec_st(g), 22); y0, y1 = st[0][0], st[-1][0]; U = s.hull(st); sp = s.split(g); P = s.rec_pat(g); m = s.under(st, 1.4); core = dup(m); 
        if P: gouge(U, P, s.under(st, 2.2), 'dark')
        trim(U, sp + [(sp[-1][0], 125), (sp[0][0], 125)], r=0); cut(U, s.cuts(g)); add(bevel(U, .6, 1, 30)); s.magma(P, core); rm(m)
    def magma(s, P, core, sides=(-1, 1), **k): # 틈마다 속살만 남겨 빛나게
        if not P: rm(core); return
        for p in P:
            q_ = inset(p, -.5)
            for q in sides: c = prism(q_, *sorted((q * 3, q * 60)), 'x', 'x'); o = isect(c, dup(core)); glow(o, 'core', 'glow_acc', **k) if len(o.data.polygons) else None
        rm(core)
    def stormbody(s, g):
        st = smooth(s.storm_st(g), 20); f = lambda: s.hull(st); sp = s.split(g); z = lambda y: float(np.interp(y, [p[0] for p in sp], [p[1] for p in sp])); P = s.rec_pat(g); lid, low = P[:2], P[2:]; inner = lambda d: s.hull(st, 'x', d=d)
        rear = f(); gouge(rear, low, inner(2.2), 'dark'); mid = dup(rear); trim(rear, [(-89, z(-89)), (-66, z(-66)), (-35, z(-35)), (-35, 125), (-89, 125)], r=0); add(bevel(rear, .6, 1, 30)); trim(mid, [(-34.4, z(-34)), (40, z(40)), (120, z(120)), (199, z(199)), (199, 80), (-34.4, 80)], r=0); cut(mid, port(*g.port), box(-45, -12, 22, 98, 60.4, 66.4, 'dark', r=2.4)); add(bevel(mid, .6, 1, 30)); s.lower(g); s.magma(low, inner(1.4), (-1, 1))
        with Part('cover'):
            C = f(); gouge(C, lid, inner(2.2), 'dark'); trim(C, [(-33, 81), (200, 81), (200, 125), (-33, 125)], r=0); add(bevel(C, .6, 1, 30)); add(s.rail(g)); add(prism(rp([(-40, 84), (-33, 84), (-33, 100), (-40, 96)], 1.4, 2), -9, 9, s.M2, 'x', ch=1.6)); s.magma(lid, inner(1.4))
    def belly(s, g): pass
    def columns(s, Z, y0, y1, hw, h0, h1, r=7.4, skip=None, seed=0, mats=('A', 'B', 'A'), top=None):
        """주상절리: 총열을 둘러싼 육각 기둥, 앞 끝이 계단처럼 들쭉날쭉"""
        rs = np.random.RandomState(seed); w = r * 1.5; hh = r * math.sqrt(3); k = 0
        for i in range(-4, 5):
            for j in range(-6, 7):
                x, z = i * w, Z + (j + (i % 2) * .5) * hh
                if abs(x) > hw - r * .45 or z < h0 + r * .5 or z > h1 - r * .5 or math.hypot(x, z - Z) < r * 1.35: continue
                e = y1 - rs.choice([0, 9, 18, 27, 36, 48]) * (y1 - y0) / 240; b = y0 - rs.uniform(0, 2); o = prism(hexp(x, z, r * .955), b, e, mats[k % len(mats)], 'y', ch=1.0); k += 1; add(o)
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; r = hw * .385; add(prism(rp([(-hw * .9, zb + 8), (-hw * .9, zt - 12), (-hw * .5, zt - 3), (hw * .5, zt - 3), (hw * .9, zt - 12), (hw * .9, zb + 8), (hw * .5, zb + 1), (-hw * .5, zb + 1)], 1, 2), y0 - 6, y0 + 12, 'K', 'y', ch=1.4)); s.columns(Z, y0 + 2, y1 + 4, hw + 1.5, zb - 3, zt + 1, r, seed=len(g.key) * 3 + 1)
        glow(lathe([(y0 + 4, r * 1.22), (y1 - 52 * (y1 - y0) / 240, r * 1.22), (y1 - 50 * (y1 - y0) / 240, r * .9)], 'x', (0, Z), 'y', 24), 'core', 'glow_acc'); add(lathe([(y0, 8.9), (y1 + 6, 8.9), (y1 + 7, 8)], 'K2', (0, Z), 'y', 28))
        for m in (.34, .72): # 기둥을 묶는 쇠띠
            y = y0 + (y1 - y0) * m; B = s.hull([(y - 5, (hw * 1.06, zb - 1.6, zt + .4, .56, 13, .56, 13)), (y + 5, (hw * 1.06, zb - 1.6, zt + .4, .56, 13, .56, 13))], 'K', 0); cut(B, s.hull([(y - 9, (hw * .92, zb + .6, zt - 2, .56, 12, .56, 12)), (y + 9, (hw * .92, zb + .6, zt - 2, .56, 12, .56, 12))], 'K', 0)); add(bevel(B, .8, 1, 30))
    def crater(s, Z, y0, y1, r0, r1, n=14, seed=2, rb=6.2, drip=True):
        """분화구 총구: 앞이 넓은 바위 원뿔, 들쭉날쭉한 테두리, 흘러내리는 용암"""
        rs = np.random.RandomState(seed); J = rs.uniform(-1, 1, n); R = []; A = [2 * math.pi * i / n for i in range(n)]
        for u, k in ((0, 0), (.25, .18), (.55, .45), (.82, .80), (1, 1.0)): r = r0 + (r1 - r0) * k; R.append([((r + J[i] * .7 * u * 1.6) * math.cos(a), y0 + (y1 - y0) * u + (J[(i * 5) % n] * 2.6 if u == 1 else 0), Z + (r + J[i] * .7 * u * 1.6) * math.sin(a)) for i, a in enumerate(A)])
        o = loft(R, 'A', 'crater'); cut(o, lathe([(y1 - 12, rb + 1), (y1 - 3, r1 - 3.6), (y1 + 9, r1 + 3)], 'dark', (0, Z), 'y', n * 2), lathe([(y0 - 9, rb + .8), (y1, rb + .8)], 'dark', (0, Z), 'y', 28)); add(bevel(o, .5, 1, 24)); glow(lathe([(y1 - 7, r1 - 6.4), (y1 - 5.6, r1 - 5), (y1 - 5, rb + 2.6)], 'x', (0, Z), 'y', 40, caps=False), 'core', 'glow_acc'); add(lathe([(y0, rb + 2.4), (y1 - 3, rb + 2.4), (y1 - 2, rb + 1.4), (y1 - 2, rb), (y1 - 14, rb - .6)], 'K2', (0, Z), 'y', 32, caps=False)); glow(lathe([(y1 - 13, rb - .5), (y1 - 12.9, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        if drip:
            for a, L, w in ((40, .78, 3.0), (118, .56, 2.4), (170, .70, 2.8), (236, .5, 2.2), (300, .74, 3.0), (352, .46, 2.0)):
                P = []; rr = lambda u: r0 + (r1 - r0) * np.interp(u, [0, .25, .55, .82, 1], [0, .18, .45, .80, 1.0]) + .5; G = []
                for u in np.linspace(1.0, 1 - L, 9): v = (1 - u) / L; ww = w * (1 - .55 * v + .5 * math.exp(-((v - .93) / .08) ** 2)) * (.35 if v > .99 else 1); c = a * D2R + .05 * math.sin(v * 7); rd = rr(u); t = np.array([-math.sin(c), math.cos(c)]); n_ = np.array([math.cos(c), math.sin(c)]); G.append([tuple(np.array([0, y0 + (y1 - y0) * u, Z]) + np.array([(n_ * (rd - .8) + t * f * ww)[0], 0, (n_ * (rd - .8) + t * f * ww)[1]]) if e == 0 else np.array([0, y0 + (y1 - y0) * u, Z]) + np.array([(n_ * (rd + .9) + t * f * ww * .55)[0], 0, (n_ * (rd + .9) + t * f * ww * .55)[1]])) for f, e in ((-1, 0), (1, 0), (1, 1), (-1, 1))])
                glow(loft(G, 'x', 'drip'), 'core', 'glow_acc')
    def muz(s, g): k = g.key; y0, y1, R = g.muz[:3]; add(lathe([(y0 - 4, R * .7), (y0 - 2, R * .92), (y0 + 5, R * .92), (y0 + 7, R * .8)], 'K', (0, g.Z), 'y', 30)); s.crater(g.Z, y0 + 2, y1 + 1, R * .86, R * {'titan': 1.5, 'falcon': 1.75, 'storm': 1.55}[k], rb=6.0)
    def band(s, g): y0, y1, r = g.bar; L = y1 - y0; [(add(prism(hexp(0, g.Z, r + 5.4, math.pi / 6), m - 9, m + 9, 'A', 'y', ch=1.8, ch0=1.8)), glow(lathe([(m - 12, r + .3), (m - 11.6, r + 1.5), (m + 11.6, r + 1.5), (m + 12, r + .3)], 'x', (0, g.Z), 'y', 30, caps=False), 'core', 'glow_acc')) for m in ((y0 + L * .45,) if L < 150 else (y0 + L * .26, y0 + L * .68))]
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); O = [N(0, .58), N(.22, .55), N(.40, .42), N(.60, .17), N(.70, .03), N(.84, -.02), N(.97, .02), N(.99, .5), N(.975, .96), N(.84, 1.02), N(.60, .985), N(.34, 1.0), N(.16, 1.03), N(0, .98)]; P = [crack([N(.10, .80), N(.28, .74), N(.44, .80), N(.66, .66), N(.84, .70), N(.96, .62)], [0, 4.6, 5.0, 6.4, 5, 3.4], 3, 3.2), crack([N(.66, .66), N(.70, .46), N(.64, .30), N(.70, .16)], [6, 5, 4, 0], 5, 2.6), crack([N(.84, .70), N(.88, .48), N(.84, .30)], [5, 3.6, 0], 6, 2.2), crack([N(.44, .80), N(.50, .92)], [4, 0], 8, 1)]
        st = [(yb - .5, (hw * 1.0, toe - 30, zt - 2, .52, 13)), ((yb + yf) / 2, (hw * 1.06, toe - 30, zt + 1, .50, 15)), (yf + .2, (hw, toe - 30, zt, .52, 13))]; B = s.hull(st); trim(B, O, r=0); I = lambda d: isect(s.hull(st, 'x', d=d), prism(inset(O, 1.5), -60, 60, 'x', 'x')); gouge(B, P, I(2.4), 'dark'); add(bevel(B, .9, 1, 30)); s.magma(P, I(1.6)); add(prism(rp([N(.975, .02, 5), N(1.03, .02, 7), N(1.03, .96, 7), N(.975, .97, 4)], 0, 4), -hw + .6, hw - .6, 'rub', 'x', ch=3.2)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 흘러내리는 용암 줄기
        L = b - a; F = lambda u, w, l, d: ccw([m.p(a + 2 + d, u - w + d), *[m.p(a + 2 + l * t, u - w * (1 - .35 * math.sin(t * 2.6)) + d) for t in (.3, .6, .85)], m.p(a + 2 + l - d, u), *[m.p(a + 2 + l * t, u + w * (1 - .35 * math.sin(t * 2.6)) - d) for t in (.85, .6, .3)], m.p(a + 2 + d, u + w - d)]); D = [(6.4, 2.6, L * .58), (-.4, 3.0, L * .94), (-7.2, 2.4, L * .44)]; return [F(*q, 0) for q in D], [F(*q, .7) for q in D]
    # ── 기관총 탄약통: 용광로 ──
    def magbox(s, g, X):
        setmat(X, 'A'); cut(X, *[prism(rp([(116, 2, 6), (116, -44, 4), (192, -44, 4), (192, 2, 6), (180, 12, 12), (128, 12, 12)], 0, 5), *sorted((q * 14, q * 40)), 'dark', 'x') for q in (-1, 1)])
        for q in (-1, 1):
            glow(prism(rp([(117, 1), (117, -43), (191, -43), (191, 1), (180, 11), (128, 11)], 3, 3), *sorted((q * 13.9, q * 15.4)), 'x', 'x'), 'cell', 'glow_acc'); [add(prism(rect(124 + 12 * i, -46, 128 + 12 * i, 14, .8), *sorted((q * 17, q * 25.4)), 'K', 'x', ch=.5)) for i in range(6)]; add(prism(rect(113, -19, 195, -14, 1), *sorted((q * 18, q * 26.6)), 'K', 'x', ch=.8)); F = prism(rp([(109, 5, 7), (109, -50, 4), (199, -50, 4), (199, 5, 7), (184, 19, 14), (124, 19, 14)], 0, 5), *sorted((q * 23, q * 28.2)), 'K', 'x', ch0=(0 if q > 0 else 1), ch=(1 if q > 0 else 0)); cut(F, prism(rp([(116, 2, 6), (116, -44, 4), (192, -44, 4), (192, 2, 6), (180, 12, 12), (128, 12, 12)], 0, 5), *sorted((q * 14, q * 40)), 'dark', 'x')); add(F); add(prism(rp([(112, -70), (196, -70), (196, -58), (112, -58)], 2, 3), *sorted((q * 25, q * 27.4)), 'K', 'x', ch0=(0 if q > 0 else .8), ch=(.8 if q > 0 else 0)))
    # ── 리볼버 ──
    def cylinder(s, g, mat=None): super().cylinder(g, 'B')
    def hn_pat(s, g): return []
    def hnpanel(s, g):
        W_ = prism(rp([(-26.4, 39), (-26.4, 54), (-18, 68), (-6, 78), (11.6, 79.6), (11.6, 42), (4, 36), (-22, 36)], 2, 2), -16.2, 16.2, 'A', 'x', ch=2.6); P = [crack([(10, 50), (-2, 56), (-8, 66), (-4, 76)], [3.6, 3.4, 2.6, 0], 4, 1.4), crack([(-2, 56), (-14, 50), (-22, 52)], [3, 2.6, 0], 5, 1.2)]; thru(W_, P, 'dark', x0=13.5); cut(W_, box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(bevel(W_, .4, 1, 30)); [gl(inset(p, -.4), 14.4) for p in P]; add(prism(rp([(85, 79), (97, 79), (97, 32), (90, 31), (85, 38)], 1.5, 2), -15, 15, 'A', 'x', ch=2.2))
    def hnbarrel(s, g):
        r = 7.0; Z = 60; rs = [226, 214, 220, 208, 224, 212, 218, 230, 206, 216]; k = 0
        for x, z in ((0, 78.6), (-10.0, 72.6), (10.0, 72.6), (-10.0, 60.2), (10.0, 60.2), (0, 42.0), (-10.0, 48), (10.0, 48)): o = prism(hexp(x, z, r * (1.0 if z != 42 else 1.0)), 96.4, rs[k], 'A' if k % 2 else 'B', 'y', ch=1.0); cut(o, lathe([(90, 9.6), (240, 9.6)], 'dark', (0, Z), 'y', 28)); add(o); k += 1
        add(prism(rp([(-7, 78), (-7, 84.6), (-4.8, 87), (4.8, 87), (7, 84.6), (7, 78)], .6, 2), 96.4, 222, 'K', 'y', ch=.8)); glow(lathe([(98, 9.5), (200, 9.5)], 'x', (0, Z), 'y', 24), 'core', 'glow_acc')
        for y in (128, 184): B = hull([(y - 5, sec(18.6, 33.4, 84.4, .52, 13, .6, 12, r=1)), (y + 5, sec(18.6, 33.4, 84.4, .52, 13, .6, 12, r=1))], 'K', 1.0); cut(B, hull([(y - 9, sec(16.0, 35.6, 82, .52, 12, .6, 11, r=1)), (y + 9, sec(16.0, 35.6, 82, .52, 12, .6, 11, r=1))], 'K', 0)); add(B)
        with Part('root', 'barrel'): add(lathe([(94, 8.5), (230, 8.5)], 'K2', (0, Z), seg=30)); s.crater(Z, 212, 240, 9.6, 14.4, 12, rb=5.8, drip=False)
    # ── 칼: 달궈진 현무암 날 ──
    def blade(s, g):
        S_ = [(24, 44), (20, 78), (23, 104), (19, 138), (28, 174), (36, 198), (56, 234)]; E_ = [(44, 44), (48, 76), (45, 108), (52, 138), (54, 172), (60, 198), (58, 236)]; C, _ = blade(S_, E_, 4.2, 9, 'A', 'x', k=3, spch=3); rm(_); add(bevel(C, .5, 1, 24)); Ew = [(a + 4.6 * (1 if i < 6 else .2), z) for i, (a, z) in enumerate(E_)]; Cb, E2 = blade([(a - 1.4, z) for a, z in E_], [(a + 5.4 * (1 if i < 6 else .1), z + (1 if i == 6 else 0)) for i, (a, z) in enumerate(E_)], 2.0, 9, 'x', 'x', k=3, spch=.5); glow(Cb, 'edge', 'glow_acc'); glow(E2, 'edge', 'glow_acc')
        P = [crack([(36, 50), (30, 84), (36, 118), (30, 150), (40, 186)], [3.4, 3.2, 3.2, 2.4, 0], 9, 2.0), crack([(36, 118), (43, 132), (47, 130)], [3, 2, 0], 2, .8), crack([(30, 84), (24, 92)], [2.6, 0], 3, .6)]; cut(C, [prism(p, *sorted((q * 3.2, q * 20)), 'dark', 'x') for p in P for q in (-1, 1)]); [gl(inset(p, -.3), 3.5, name='edge') for p in P]
    def guard(s, g): add(prism([(0, 28), (-4, 38), (6, 46), (22, 43), (36, 47), (52, 43), (68, 47), (74, 38), (66, 29), (48, 26), (16, 26)], -11.6, 11.6, 'A', 'x', ch=(2.6, 2.4), ch0=(2.6, 2.4))); P = crack([(4, 37), (22, 35), (40, 38), (66, 36)], [0, 3, 3, 0], 4, 1); [gl(P, 12.0)]
    def pommel(s, g): add(prism([(-15, -68), (26, -68), (28, -78), (18, -90), (4, -86), (-10, -92), (-18, -80)], -13, 13, 'A', 'x', ch=(3, 3), ch0=(3, 3))); gl(crack([(-10, -76), (6, -79), (22, -77)], [0, 3, 0], 4, 1), 13.3)
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k == 'titan': text(R, '용암', -44, 74, 12, 'ink', 'DoHyeonK') if 0 else None
if __name__ == '__main__': Lava.main()
