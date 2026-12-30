# 스킨 모양 1: 빙결(자라난 얼음 결정) · 용암(갈라진 바위 속 용암) · 다마스커스 사무라이(칼과 갑옷) · 황금(바로크 조각)
from themes import *
class ice(Theme):
    shape = [(math.cos((i * 60 + 30) * D2R), math.sin((i * 60 + 30) * D2R)) for i in range(6)]; railm = 'f'
    def guardo(s): return [(42, 36), (41, 12), (48, 0), (74, -8), (99, 0), (105, 12), (103, 36)]
    def grow(s, y0, y1, zc, w, h, n, sd, L=(40, 80), r=(6, 10), out=.18, dirs=(1, -1), lo=-1, hi=1):
        """덩어리 둘레로 비스듬히 자라난 결정"""
        rng = np.random.default_rng(sd); o = []
        for i in range(n):
            a = rng.uniform(lo, hi) * math.pi / 2 + (0 if i % 2 else math.pi); c, q = math.cos(a), math.sin(a) * (1 if i % 2 else -1); d = dirs[i % len(dirs)]; y = rng.uniform(y0, y1); o.append(shard((c * w * .72, y - d * 10, zc + q * h * .72), (c * out, d, q * out * 1.1), rng.uniform(*L), rng.uniform(*r), 'x' if i % 3 else 'a', 6, rng.uniform(0, 1), .7))
        return o
    def body(s, g, role, y0, y1, zb, zt, hw):
        zc, h = (zb + zt) / 2, (zt - zb) / 2; n = max(3, int((y1 - y0) / 34)); sd = int(abs(y0) * 7 + y1) % 97
        if role in ('slide', 'cover'): h *= 1.0; o = [hull([(y0, sec(hw * .9, zb, zt - 3, .5, 8)), (y0 + 8, sec(hw, zb, zt, .5, 9)), (y0 + (y1 - y0) * .55, sec(hw * .92, zb, zt, .42, 12)), (y1, sec(hw * .8, zb + 4, zt - 1, .4, 10))], 'a', 0)]; return o + mir(*[shard((hw * .62, y0 + 12 + (y1 - y0) * u, zc + dz), (.16, 1, .05 * k), 58 * (1 - u * .3), 6.5, 'x', 6, u) for k, (u, dz) in enumerate(((.02, 5), (.34, -4), (.52, 6)))])
        st = [(y0 + (y1 - y0) * i / n, 0, zc, hw * (1.0 if i % 2 else .9), h * (1.0 if i % 2 else .92)) for i in range(n + 1)]; o = [facets(st, sd, 8, .07, 'a')]
        if role == 'rc': o += s.grow(y0 + 20, y1 - 10, zc, hw + 4, h, 14, 5, (46, 92), (7, 11), .14) + mir(shard((14, 96, 84), (.10, -1, -.02), 150, 10, 'x', 6), shard((17, 60, 44), (.05, 1, -.03), 120, 11, 'x', 6))
        elif role == 'frame': o += [shard((0, y1 - 46, 34), (0, 1, -.16), 62, 9, 'x', 6), *mir(shard((11, 96, 38), (.06, 1, .02), 66, 6.5, 'x', 6))]
        elif role == 'shroud': o += mir(shard((9, y0, 74), (.03, 1, 0), 118, 8, 'x', 6), shard((9, y0 + 10, 48), (.04, 1, -.05), 96, 9, 'x', 6))
        elif role == 'well': o += mir(shard((12, y0 + 14, 34), (.05, .1, -1), 44, 9, 'x', 6), shard((12, y1 - 12, 36), (.05, .3, -1), 36, 8, 'x', 6))
        elif role == 'twin': o += s.grow(y0, y1 - 30, zc, hw, h, 8, 3, (40, 70), (6, 9), .1, (1,))
        elif role == 'back': o += mir(shard((12, 66, 58), (.1, -1, -.22), 84, 9, 'x', 6))
        return o
    def fore(s, g):
        y0, y1, zb, zt, hw = g.fg; z = g.Z; L = y1 - y0; o = [facets([(y0, 0, (zb + zt) / 2, hw * .86, (zt - zb) * .46), (y0 + L * .4, 0, (zb + zt) / 2, hw * .8, (zt - zb) * .44), (y1 - 30, 0, z, hw * .7, 20)], 11, 9, .06, 'a')]
        if g.bar: o.append(cyl(y1 - 40, max(g.bar[0], y1 + 2), z, max(g.bar[2], 7), 's', 24))
        for a, r0, l, r in ((62, .98, L + 30, 12), (118, .98, L + 6, 12), (20, 1.0, L * .92, 11), (160, 1.0, L * .8, 11), (-24, 1.02, L * .72, 11), (204, 1.02, L * .9, 11), (-66, 1.0, L * .86, 10), (246, 1.0, L * .66, 10), (90, .92, L * .7, 11)): o.append(shard((hw * .78 * r0 * math.cos(a * D2R), y0 - 12, (zb + zt) / 2 + (zt - zb) * .36 * r0 * math.sin(a * D2R)), (.035 * math.cos(a * D2R), 1, .035 * math.sin(a * D2R)), l + 12, r, 'x', 6, a, .8))
        return o
    def barrel(s, g, y0, y1, r, z, x=0): return [cyl(y0, y1, z, r, 's', 24, x), prism(at2(oc(6, 0), 0, z, r * 1.75), y0, y0 + (y1 - y0) * .7, 'x', 'y', ch=3)] + around(5, lambda i: shard((0, y0 + 6 + 7 * (i % 3), r * 1.2), (0, 1, .16), (y1 - y0) * (.5 + .1 * (i % 3)), 4.6, 'x', 6), z)
    def muzzle(s, g, y0, y1, r, z, sup=False, x=0):
        L = y1 - y0; o = [prism(at2(oc(6, 0), 0, z, r * 1.02), y0, y1 - 8, 'a', 'y', ch=3)]
        if sup: return o + around(6, lambda i: shard((0, y0 - 6 + 9 * (i % 2), r * .72), (0, 1, .02), L * (1.02 if i % 2 else .86), r * .46, 'x', 6), z, 30)
        return o + around(7, lambda i: shard((0, y0 + 4, r * .8), (0, 1, .34 + .1 * (i % 2)), L * (1.0 if i % 2 else 1.35), r * .42, 'x', 6), z) + [ring(y0, y0 + 7, z, r * .7, r * 1.25, 't', 6)]
    def pmuz(s, g, y, z): return around(6, lambda i: shard((0, y - 6, 9.5), (0, 1, .3 + .16 * (i % 2)), 26 + 12 * (i % 2), 3.8, 'x', 6), z, 30)
    def stock(s, g):
        y0, y1, zb, zt, hw, zn = g.stk; L = y1 - y0; o = [facets([(y1 + 2, 0, (zn + zt) / 2, hw, (zt - zn) / 2), (y1 - L * .3, 0, (zn + zt) / 2 + 2, hw * .92, (zt - zn) * .44), (y1 - L * .55, 0, zt - 20, hw * .7, 14)], 7, 8, .08, 'a')]
        for z1, z2, l, r, x in ((zt - 14, zt - 12, 1.0, 13, 0), (zn + 10, zn - 16, .92, 12, 0), (zt - 28, zt - 34, .86, 11, 6), (zt - 26, zt - 40, .8, 10, -7), (zn + 14, zb + 14, .84, 12, 0)): d = Vector((x * .4, -L * l, z2 - z1)); o.append(shard((x, y1 + 6, z1), d, d.length + 10, r, 'x', 6, x, .72))
        return o + [facets([(y0 + 1, 0, (zt + zb) / 2, hw * .86, (zt - zb) * .47), (y0 + 13, 0, (zt + zb) / 2 + 2, hw, (zt - zb) * .5), (y0 + 26, 0, (zt + zb) / 2 + 5, hw * .7, (zt - zb) * .40)], 13, 9, .06, 'a')]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = [m.seg(t0, t1 - 4, .8, 1, 'a', 2.5, r=5)]; p, q = m.p(t0 + L * .2, m.d * .42), m.p(t1, m.d * .1); d = Vector((0, q[0] - p[0], q[1] - p[1])); return o + [shard((x, *m.p(t0 + L * u, n)), d, L * k, r, 'x', 6, x, .75) for x, u, n, k, r in ((6, .12, 7, 1.0, 8.5), (-6, .2, 5, .96, 8.5), (5, .3, -8, .82, 8), (-5, .1, -7, .9, 8), (0, .4, 0, .82, 9))]
    def drum(s, g, yc, zc, R, hw): return [prism([(yc + R * math.cos((i + .5) * math.pi / 5), zc + R * math.sin((i + .5) * math.pi / 5)) for i in range(10)], -hw, hw, 'a', 'x', ch=7)] + [xf(shard((q * hw * .8, 0, 0), (q * .35, math.cos(a), math.sin(a)), R * (1.05 if i % 2 else .82), 8.5, 'x', 6, i), Matrix.Translation((0, yc, zc))) for q in (-1, 1) for i in range(8) for a in [i * math.pi / 4 + .2]] + [shard((0, yc + R * .8 * math.cos(a), zc + R * .8 * math.sin(a)), (0, math.cos(a), math.sin(a)), 24, 8, 'x', 6) for a in (-2.6, -2.0, -1.5, -1.0, -.4)]
    def pommel(s, g, z): return [facets([(-15, 0, z - 4, 13, 6), (5, 0, z - 6, 15.4, 8), (25, 0, z - 4, 13, 6)], 3, 7, .06, 'a')] + [shard((x, y, z - 4), (x * .02, dy, -1), l, 6.5, 'x', 6, y) for x, y, dy, l in ((5, -6, -.3, 26), (-5, 4, 0, 34), (3, 16, .25, 24))]
    def scopedeco(s, g, y0, y1, z, R): return around(6, lambda i: shard((0, y1 - 34, R * .86), (0, 1, .10), 44 + 10 * (i % 2), 6, 'x', 6), z, 30) + around(5, lambda i: shard((0, y0 + 24, R * .7), (0, -1, .12), 24, 4.6, 'x', 6), z)
    def crest(s, g):
        if g.kind == 'long' and not g.high: y0 = g.rc[0]; add(*mir(shard((13, y0 + 40, g.rc[3] - 8), (.30, -1, .16), 60, 7, 'x', 6), shard((12, y0 + 24, g.rc[3] - 20), (.34, -1, -.04), 46, 6, 'x', 6)))
        if g.kind == 'long' and g.fg and g.fg[1] - (g.hand or 0) > 90: y1 = g.fg[1]; add(shard((0, y1 - 26, g.fg[2] + 6), (0, .8, -1), 62, 10, 'x', 6), shard((4, y1 - 44, g.fg[2] + 6), (.1, .5, -1), 42, 8, 'x', 6), shard((-5, y1 - 10, g.fg[2] + 8), (-.1, 1, -.8), 48, 8, 'x', 6))
    def knife(s, g): 
        o = [blade([(20, 34), (50, 34), (62, 70), (58, 92), (72, 118), (66, 142), (80, 172), (71, 229), (52, 196), (44, 178), (46, 160), (32, 138), (35, 116), (22, 92), (26, 70)], 5.4, 'x', k=.10), blade([(27, 36), (45, 36), (56, 120), (68, 214), (46, 150)], 6.4, 'a', k=.3), facets([(-8, 0, 34, 7, 6), (18, 0, 35, 13, 9), (46, 0, 35, 12, 9), (66, 0, 36, 5, 5)], 4, 7, .07, 'a')]
        return o + [shard((0, 62, 36), (0, 1, .3), 30, 6, 'x', 6), shard((0, -4, 34), (0, -1, .35), 26, 6, 'x', 6), shard((6, 30, 40), (.12, .22, 1), 60, 6, 'x', 6), shard((-6, 38, 40), (-.12, .28, 1), 48, 6, 'x', 6)] + s.pommel(g, -70)

class lava(Theme):
    shape = [(1.0 * math.cos(a * D2R), 1.0 * math.sin(a * D2R)) for a in (8, 47, 95, 140, 178, 226, 268, 318)]; railm = 'f'
    def guardo(s): return [(42, 36), (39, 14), (47, 3), (60, -4), (80, -1), (97, -5), (106, 8), (103, 36)]
    def chunks(s, y0, y1, zc, w, h, n, sd, gap=4.5, j=.11, core=.80):
        o = [facets([(y0 + 4, 0, zc, w * core, h * core), (y1 - 4, 0, zc, w * core, h * core)], sd, 10, .03, 'g')]; L = (y1 - y0) / n; rng = np.random.default_rng(sd)
        for i in range(n): a, b = y0 + L * i + gap * (i > 0) * .5, y0 + L * (i + 1) - gap * (i < n - 1) * .5; k = 1 + rng.uniform(-.03, .07); o.append(facets([(a, 0, zc, w * k * .93, h * k * .94), (a + (b - a) * .3, 0, zc, w * k * 1.03, h * k * 1.02), (a + (b - a) * .72, 0, zc, w * k * 1.02, h * k), (b, 0, zc, w * k * .92, h * k * .93)], sd + i * 7, 11, j, 'a', 2.0))
        return o
    def spike(s, p, d, L, r, mat='a'): d = Vector(d).normalized(); b = Vector((0, -L * .14, L * .05)); return limb([p, tuple(Vector(p) + d * L * .5 + b * .4), tuple(Vector(p) + d * L + b)], [r, r * .66, .3], [r, r * .66, .3], mat, oc(6, 10), 3)
    def body(s, g, role, y0, y1, zb, zt, hw):
        zc, h = (zb + zt) / 2, (zt - zb) / 2; n = max(2, int((y1 - y0) / (46 if role not in ('slide', 'frame', 'twin', 'shroud') else 38))); o = s.chunks(y0, y1, zc, hw, h, n, int(y1) % 50 + 3, 5 if h > 14 else 3.6)
        if role == 'rc': o += mir(*[s.spike((hw * .72, y0 + 26 + 44 * i, zt - 14), (.34, -.9, .30), 40 - 5 * i, 8.5 - i) for i in range(4)]) + mir(rock((hw - 2, y1 - 34, zc - 6), 15, 5, 'a'), rock((hw - 1, y1 - 70, zc + 8), 11, 8, 'f'))
        if role == 'slide': o += mir(*[s.spike((hw * .6, y0 + 16 + 30 * i, zt - 9), (.4, -.9, .34), 20 - 3 * i, 4.6 - .5 * i) for i in range(3)])
        if role == 'back': o += mir(s.spike((11, 50, 56), (.4, -1, .1), 40, 7))
        return o
    def barrel(s, g, y0, y1, r, z, x=0): return s.chunks(y0, y1, z, r * 1.6, r * 1.6, max(2, int((y1 - y0) / 26)), 9, 5, .10, .72) + [cyl(y0, y1, z, r * .9, 's', 20, x)]
    def muzzle(s, g, y0, y1, r, z, sup=False, x=0):
        L = y1 - y0; f = 1.0 if sup else 1.25; o = s.chunks(y0, y1 - L * .3, z, r * .94, r * .94, 5 if sup else 2, 21, 5, .09, .8)
        return o + [lathe([(y1 - L * .32, r * .9), (y1 - L * .12, r * 1.15 * f), (y1 - 1, r * 1.3 * f), (y1, r * 1.12 * f), (y1 - 8, r * .8), (y1 - 9, .6)], 'f', (0, z), 'y', 11, caps=False), lathe([(y1 - 7.6, r * .86), (y1 - 8.4, .5)], 'g', (0, z), 'y', 11, caps=False)] + around(7, lambda i: s.spike((0, y1 - 8, r * 1.05 * f), (0, 1, .34), 15 + 7 * (i % 2), 4.2), z)
    def pmuz(s, g, y, z): return [lathe([(y - 6, 10), (y + 6, 13.5), (y + 13, 15), (y + 13.5, 12.6), (y + 6, 9), (y + 5, 6)], 'a', (0, z), 'y', 9, caps=False), lathe([(y + 6, 9.4), (y + 5, 6)], 'g', (0, z), 'y', 9, caps=False)] + around(5, lambda i: s.spike((0, y + 8, 12.4), (0, 1, .4), 11 + 4 * (i % 2), 3.2), z)
    def stock(s, g):
        y0, y1, zb, zt, hw, zn = g.stk; L = y1 - y0; ym = y1 - L * .5; o = s.chunks(y1 - L * .26, y1 + 2, (zn + zt) / 2, hw * .98, (zt - zn) / 2, 1, 31)
        o += [limb([(0, y1 - L * .2, zt - 16), (0, ym, zt - 13), (0, y0 + 20, zt - 16)], [hw * .8, hw * .62, hw * .8], [15, 11, 14], 'a', oc(9, 5), 3), limb([(0, y1 - L * .2, zn + 9), (0, ym, zn - 14), (0, y0 + 22, zb + 20)], [hw * .74, hw * .56, hw * .8], [13, 10, 15], 'a', oc(9, 25), 3), rock((0, ym - 4, (zt + zn) / 2 - 12), 13, 77, 'g')] + mir(limb([(6, y1 - L * .25, zn + 18), (8, ym, zn + 6), (5, y0 + 24, zn + 12)], [3, 3.6, 2.6], [3, 3.6, 2.6], 'g', oc(6), 4))
        return o + s.chunks(y0, y0 + 32, (zt + zb) / 2, hw, (zt - zb) / 2, 1, 41) + [s.spike((0, y0 + 14, zb + 8), (0, -.4, -1), 26, 9)]
    def magbody(s, g, m, t0, t1):
        n = max(2, int((t1 - t0) / 30)); o = [m.seg(t0, t1 - 6, -1.6, -1.6, 'g', 1)]; L = (t1 - t0) / n
        for i in range(n): o.append(m.seg(t0 + L * i + (2.2 if i else 0), t0 + L * (i + 1) - 2.2, 1.0 + .8 * (i % 2), 1.4 + (i % 2), 'a', 2.6, r=5.5, n=2))
        return o + [s.spike((0, *m.p(t1 - 6, m.d * q)), (0, .35 * q, -1), 24, 8) for q in (-.28, .22)]
    def drum(s, g, yc, zc, R, hw): return [lathe([(-hw * .86, R * .84), (hw * .86, R * .84)], 'g', (yc, zc), 'x', 14)] + [xf(facets([(-hw, 0, 0, R * .30, R * .36), (-hw * .3, 0, 0, R * .34, R * .4), (hw * .3, 0, 0, R * .34, R * .4), (hw, 0, 0, R * .30, R * .36)], i + 3, 9, .10, 'a', 2), Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(i * math.pi * 2 / 7 + .3, 4, 'X') @ Matrix.Translation((0, R * .66, 0)) @ Matrix.Rotation(-math.pi / 2, 4, 'Z')) for i in range(7)] + mir(rock((hw * .9, yc, zc), R * .3, 6, 'a')) + [s.spike((0, yc + R * .8 * math.cos(a), zc + R * .8 * math.sin(a)), (0, math.cos(a), math.sin(a)), 30, 8) for a in (-2.3, -1.6, -.9)]
    def pommel(s, g, z): return s.chunks(-16, 26, z - 6, 15, 9, 1, 14) + [s.spike((0, 0, z - 8), (0, -.3, -1), 22, 7), s.spike((0, 16, z - 8), (0, .3, -1), 16, 6)]
    def scopedeco(s, g, y0, y1, z, R): return around(6, lambda i: s.spike((0, y1 - 26, R * .9), (0, 1, .34), 30, 6), z, 30) + [facets([(y0 + 20, 0, z, R * .95, R * .95), (y0 + 40, 0, z, R * .85, R * .85)], 4, 9, .08, 'a'), ring(y1 - 34, y1 - 29, z, R * .9, R * 1.08, 'g', 9)]
    def crest(s, g):
        if g.kind == 'long' and g.fg: y1, zb = g.fg[1], g.fg[2]; add(s.spike((0, y1 - 14, zb + 8), (0, .9, -1), 60, 13), s.spike((0, y1 - 42, zb + 8), (0, .5, -1), 38, 10))
    def knife(s, g): return [blade([(18, 34), (50, 34), (64, 78), (60, 100), (78, 140), (71, 229), (48, 190), (50, 168), (28, 130), (32, 104), (16, 74)], 7, 'a', k=.22), blade([(30, 40), (40, 40), (54, 118), (66, 200), (46, 140)], 8.2, 'g', k=.5), facets([(-12, 0, 35, 6, 6), (14, 0, 35, 13, 10), (46, 0, 35, 13, 10), (70, 0, 35, 6, 6)], 9, 9, .12, 'a')] + [s.spike((0, 64, 35), (0, 1, .5), 26, 7), s.spike((0, -8, 35), (0, -1, .5), 26, 7)] + s.pommel(g, -70)

class damascus(Theme):
    railm = 't'; guardm = 't'; palmm = 'f'
    def ito(s, P, W, H, n=8, mat='c', w=2.4):
        """칼자루 감개: 양 옆에 마름모가 이어지는 끈"""
        Q = [np.array(q) for q in catmull(P, 6)]; T = np.linspace(0, len(P) - 1, len(Q)); fw = np.interp(T, range(len(P)), W); fh = np.interp(T, range(len(P)), H); o = []; m = len(Q) - 1
        for ph in (0, math.pi):
            pts = []
            for i in range(n * 8 + 1): u = i / (n * 8) * m; k = min(int(u), m - 1); f = u - k; c = Q[k] * (1 - f) + Q[k + 1] * f; a = ph + i * math.pi / 8 * 2; pts.append((c[0] + (fw[k] + .5) * math.copysign(abs(math.cos(a)) ** .7, math.cos(a)), c[1], c[2] + (fh[k] + .5) * math.copysign(abs(math.sin(a)) ** .7, math.sin(a))))
            o.append(sweep(pts, [(-1, -.5), (-.8, .5), (.8, .5), (1, -.5)], mat, 'ito', up=(0, 1, 0), sc=[w] * len(pts)))
        return o
    def tsuba(s, y, z, R, t=5.5): o = xf(prism(rp([(R * k * math.cos(a), R * k * math.sin(a)) for i in range(8) for a, k in ((i * math.pi / 4 + math.pi / 8, .90), (i * math.pi / 4 + math.pi / 4, 1.0))], R * .10, 3), y, y + t, 't', 'y', ch=1.2), Matrix.Translation((0, 0, z))); cut(o, *[xf(prism(rp([(-R * .16, R * .56), (R * .16, R * .56), (R * .26, R * .78), (-R * .26, R * .78)], R * .06, 3), y - 5, y + t + 5, 't', 'y'), Matrix.Translation((0, 0, z)) @ Matrix.Rotation(i * math.pi / 2 + math.pi / 4, 4, 'Y')) for i in range(4)]); return [o, ring(y - 3, y + t + 3, z, R * .1, R * .42, 'c', 24)]
    def katana(s, y0, y1, z, h=15, w=3.4, curve=16, x=0, mat='a', drop=0):
        """앞으로 뻗은 칼날 (날이 아래, 등이 위)"""
        n = 14; L = y1 - y0; R = []; bow = lambda u: z + curve * (u * u) + drop * u
        for i in range(n + 1): u = i / n; y = y0 + L * u * .92; R.append([(x + a * w, y - c * .0, bow(u) + c * h) for a, c in ((0, -.62), (.62, -.20), (1.0, .20), (.62, .38), (-.62, .38), (-1.0, .20), (-.62, -.20))])
        zt = bow(1) + h * .30; R.append([(x + (q[0] - x) * .5, y0 + L * .965, zt + (q[2] - zt) * .55) for q in R[-1]]); R.append([(x + (q[0] - x) * .03, y1, zt + (q[2] - zt) * .04) for q in R[-1]]); return [loft(R, mat, 'katana'), ring(y0 - 2, y0 + 9, z, 0.5, h * .55, 't', 8) if False else box(x - w - .8, x + w + .8, y0 - 3, y0 + 11, z - h * .66, z + h * .42, 't', ch=.8)]
    def lames(s, y0, y1, zt, zb, x, n=4, lean=2.0):
        """미늘 갑옷: 아래로 겹쳐진 판 + 끈"""
        o = []; h = (zt - zb) / n
        for i in range(n): a, b = zt - h * i, zt - h * (i + 1) - 3; q = x + lean * i; k = 3 * i; o += pair([(y0 - k, a), (y1 + k * .4, a), (y1 + k * .4 + 2, b + 3), (y1 - 2, b), (y0 - k + 2, b), (y0 - k - 2, b + 3)], q - 5, q + 1.6, 'c' if i % 2 == 0 else 'f', 1.0, .8); o += [z_ for yy in np.linspace(y0 + 6, y1 - 6, 5) for z_ in mir(box(q + 1.2, q + 2.6, yy - 1.6, yy + 1.6, b + 2, a - 1, 't', ch=.4))]
        return o
    def body(s, g, role, y0, y1, zb, zt, hw):
        zc, h = (zb + zt) / 2, (zt - zb) / 2; roof = lambda k, dz=0: [(-hw * k, zb + 5), (-hw * k * .72, zb), (hw * k * .72, zb), (hw * k, zb + 5), (hw * k, zt - h * .62), (hw * .34 * k, zt + dz), (-hw * .34 * k, zt + dz), (-hw * k, zt - h * .62)]
        if role == 'slide': return [hull([(y0, roof(.92, -2)), (y0 + 8, roof(1)), (y1 - 34, roof(1)), (y1, roof(.62, -4))], 'a', 1), *lineL([(y0 + 14, zc + 1), (y1 - 40, zc + 1)], hw + .2, 1.6, 't', .8), *[q for i in range(3) for q in mir(lathe([(hw - 1, 4.6), (hw + 1, 4.6), (hw + 1.6, 3.4), (hw + 1.6, 1.6), (hw + .8, 1.2)], 't', (y0 + 98 + i * 13, zc - 4), 'x', 10))]]
        if role == 'frame': return [slab([(y0, zt), (y0, zb + 14, 3), (-14, zb + 5, 6), (2, zb, 3), (y1 - 22, zb), (y1 - 2, zb + 6, 2), (y1, zt)], hw, 'c', 2.6), *lineL([(-20, zb + 12), (y1 - 12, zb + 12)], hw + .1, 1.2, 't', .7)] + s.katana(106, y1 + 58, zb - 3, 11, 2.8, 8)
        if role == 'shroud': return [hull([(y0, roof(1)), (y1 - 14, roof(.92, -1)), (y1, roof(.8, -3))], 'c', 1)] + s.katana(y0 + 24, y1 + 60, zb - 5, 13, 3, 12) + [q for y in (y0 + 20, y0 + 62, y0 + 104) for q in [hull([(y, roof(1.06, 1)), (y + 7, roof(1.06, 1))], 't', .8)]]
        if role == 'twin': return [hull([(y0, roof(1.02)), (y1 - 26, roof(1.0)), (y1 - 10, roof(.9, -2))], 'c', 1)] + [hull([(y, roof(1.07, 1)), (y + 6, roof(1.07, 1))], 't', .8) for y in (y0 + 6, y0 + 50, y0 + 94)] + s.katana(y0 + 70, y1 + 74, zb - 8, 13, 3, 10) + s.tsuba(y0 - 7, 54, 28, 4.6)
        if role == 'box': return [hull([(y0, roof(.96)), (y0 + 6, roof(1)), (y1 - 6, roof(1)), (y1, roof(.96))], 'c', 1)] + [hull([(y, roof(1.05, 1)), (y + 7, roof(1.05, 1))], 't', .8) for y in (y0 + 12, y1 - 19)] + mir(lathe([(hw - 1, 20), (hw + 1.4, 20), (hw + 2.2, 18), (hw + 2.2, 15), (hw + 1, 14)], 't', ((y0 + y1) / 2, zc), 'x', 32), xf(star((0, 0, 0), (1, 0, 0), 12, 5, 6, 3, 't'), Matrix.Translation((hw + 1, (y0 + y1) / 2, zc))))
        if role == 'well': return [slab([(y0, zt), (y0 + 2, zb, 3), (y1 - 14, zb + 2, 3), (y1, zb + 22, 6), (y1, zt)], hw, 'f', 3)]
        if role == 'back': return [slab([(y0, 38, 5), (y0 + 2, 52, 6), (0, 57, 12), (30, 65, 12), (54, 77, 8), (y1, 79), (y1, zb, 4), (-12, zb, 8)], hw, 'c', 3, 0)] + pair([(-18, 38), (-14, 46), (8, 49), (34, 57), (56, 69), (74, 71), (74, 38)], hw - 2, hw + 1.6, 'a', 1.2, 3)
        if role == 'cover': return [hull([(y0, roof(.94, -1)), (y0 + 8, roof(1)), (y1 - 8, roof(1)), (y1, roof(.94, -1))], 'c', 1)] + [hull([(y, roof(1.04, .6)), (y + 6, roof(1.04, .6))], 't', .6) for y in (y0 + 20, y1 - 30)]
        if role == 'rframe': return [slab([(y0, 38, 5), (y0, 54, 6), (-20, 68, 8), (-6, 80, 4), (4, zt - 1, 3), (y1, zt), (y1, zb), (0, zb), (-18, zb, 8)], hw, 'c', 2.6, 0)]
        return [hull([(y0, roof(.94, -2)), (y0 + 10, roof(1)), (y1 - 10, roof(1)), (y1, roof(.94, -2))], 'a', 1)]
    def receiver(s, g):
        y0, y1, zb, zt, hw = g.rc; h = zt - zb; o = [slab([(y0, zb + 12, 6), (y0, zt - 6, 4), (y0 + 14, zt), (y1, zt), (y1, zb, 3), (58, zb, 3), (52, zb - 8, 4), (0, zb - 6, 6), (-26, zb + 6, 8)], hw * .82, 'f', 3, 0)]
        o += pair([(y0 + 4, zt - 5), (y1 - 6, zt - 5), (y1 - 2, zt - h * .46), (y1 - 30, zt - h * .56), (y0 + 40, zt - h * .56), (y0 + 4, zt - h * .40)], hw * .7, hw, 'a', 2.2, 3) + s.lames(-26, 2, zt - h * .54, zb + 6, hw * .94, 2, 1.2)
        return o + s.tsuba(y1 - 4, g.Z - 2, min(46, g.fg[4] + 24) if g.fg else 34) + lineL([(y0 + 12, zt - h * .47), (y1 - 36, zt - h * .47)], hw + .3, 1.6, 't', .8)
    def fore(s, g):
        y0, y1, zb, zt, hw = g.fg; zc, h = (zb + zt) / 2, (zt - zb) / 2; ov = lambda k, dz=0: [(x * hw * k, zc + dz + z * h * k) for x, z in sup(2.6, 24)]; o = [hull([(y0 + 6, ov(1)), (y1 - 40, ov(.98)), (y1 - 6, ov(.86)), (y1, ov(.80))], 'c', 1)]
        o += [hull([(y, ov(1.05)), (y + 8, ov(1.05))], 't', .8) for y in (y0 + 12, y1 - 26)] + s.lames(max(y0 + 22, g.hand - 40) if g.hand else y0 + 24, y1 - 40, zt - 8, zc + 8, hw * .96, 2, 1.0); z = zb - 4
        return o + s.katana((g.hand + 62) if g.hand else y1 - 60, (g.muz[0] if g.muz else y1) + 64, z + 2, 17, 3.8, 14)
    def barrel(s, g, y0, y1, r, z, x=0): return [prism(at2(oc(8), 0, z, r * 1.35), y0, y1, 'a', 'y', ch=1)] + [ring(y, y + 6, z, r, r * 1.75, 't', 8) for y in np.linspace(y0 + 16, y1 - 14, max(2, int((y1 - y0) / 50)))]
    def muzzle(s, g, y0, y1, r, z, sup=False, x=0):
        L = y1 - y0; o = [cyl(y0, y1 - 2, z, r * .92, 'c', 32)] + [ring(y, y + 5, z, r * .8, r * 1.06, 't', 32) for y in ([y0 + 2, y1 - 9] + ([y0 + L * .33, y0 + L * .66] if sup else []))]
        if not sup: o += [sweep(catmull([(q * 4, y1 - 10, z + r * .8), (q * r * 1.5, y1 - 12, z + r * 1.7), (q * r * 2.3, y1 - 16, z + r * 2.9)], 6), [(-3.6, 0), (0, 1.4), (3.6, 0), (0, -1.4)], 't', 'maedate', up=(0, 1, 0), sc=list(np.interp(np.linspace(0, 1, 13), [0, .4, 1], [1.2, 1.2, .08]))) for q in (1, -1)] if z + r * 2.9 < 112 else []
        return o
    def pmuz(s, g, y, z): return s.tsuba(y - 1, z - 3, 21, 4.4)
    def stock(s, g):
        y0, y1, zb, zt, hw, zn = g.stk; L = y1 - y0; P = [(0, y1 + 4, (zn + zt) / 2 + 2), (0, y1 - L * .34, zt - 24), (0, y1 - L * .68, zt - 28), (0, y0 + 16, zt - 40)]; W = [hw * .86, hw * .80, hw * .84, hw * .96]; H = [19, 16, 17, 21]; o = [limb(P, W, H, 'f', sup(2.6, 18), 4)] + s.ito(P[:3] + [(0, y0 + 34, zt - 36)], W, H, 9, 'c', 3.0) + s.tsuba(y1 - 5, (zn + zt) / 2 + 2, 27, 4.6)
        o += [slab([(y0 + 26, zt - 14, 6), (y0 + 4, zt - 4, 6), (y0, zt - 30, 12), (y0 + 3, zb + 4, 8), (y0 + 16, zb, 6), (y0 + 34, zt - 66, 14)], hw, 'c', 3.4, 0), slab([(y0 - 3, zt - 8, 3), (y0 + 5, zt - 6), (y0 + 6, zb + 4), (y0 - 1, zb + 6, 3), (y0 - 5, zt - 40, 12)], hw * .9, 't', 1.6, 0)]
        return o + mir(xf(star((0, 0, 0), (1, 0, 0), 9, 4, 5, 3, 't'), Matrix.Translation((hw - .4, y0 + 18, zt - 40)))) + chainl([(0, y0 + 40, zb + 30), (4, y1 - L * .5, zb + 14), (0, y1 - 26, zn - 2)], 3.0, .8, 't')
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, .8, 1, 'c', 1.2, r=3)] + [m.seg(t0 + L * u, t0 + L * u + 5, 2.0, 2.2, 't', .8, n=1) for u in (.06, .52)] + [m.seg(t1 - 7, t1, 2.4, 2.6, 't', 1.4, n=1)] + mir(xf(star((0, 0, 0), (1, 0, 0), min(8, m.d * .28), 3.4, 6, 2.2, 't'), Matrix.Translation((m.hw + .6, *m.p(t0 + L * .30)))))
    def drum(s, g, yc, zc, R, hw): return [lathe([(-hw, R * .92), (-hw + 3, R), (hw - 3, R), (hw, R * .92)], 'c', (yc, zc), 'x', 48)] + [lathe([(x - 2.4, R - 2), (x - 2.4, R + 1.6), (x + 2.4, R + 1.6), (x + 2.4, R - 2)], 't', (yc, zc), 'x', 48) for x in (-hw * .6, hw * .6)] + mir(lathe([(hw - 2, R * .84), (hw + 2.2, R * .84), (hw + 3, R * .78), (hw + 1, R * .70)], 't', (yc, zc), 'x', 48), xf(star((0, 0, 0), (1, 0, 0), R * .64, R * .2, 8, 5, 't'), Matrix.Translation((hw - .6, yc, zc))), ball((hw + 2, yc, zc), R * .14, 'a', 16))
    def pommel(s, g, z): return [slab([(-16, z + 1), (26.4, z + 1), (25, z - 8, 5), (-13.6, z - 10, 6)], 15.4, 't', 3)] + ([chainl([(0, 6, z - 9), (0, 5, z - 20), (0, 7, z - 28)], 2.6, .8, 't')] if g.kind != 'knife' else []) + [lathe([(z - 52, 5.2), (z - 44, 4.8), (z - 33, 3.4), (z - 28, 1.4)], 'c', (0, 7), 'z', 14)]
    def grip(s, g, z1=31, tail=True, z0=-66, **k): o = Theme.grip(s, g, z1, tail, z0, **k); hw = k.get('hw', 14.8); P = [(0, (gfront(z) + gback(z)) / 2, z) for z in (-58, -30, 0)]; return o + s.ito(P, [hw - 1.2] * 3, [(gfront(z) - gback(z)) / 2 - 1.2 for z in (-58, -30, 0)], 5, 'c', 2.4)
    def scopedeco(s, g, y0, y1, z, R): return [ring(y1 - 8, y1 - 2, z, R * .8, R * 1.12, 't'), ring(y0 + 2, y0 + 8, z, R * .7, R * 1.02, 't')] + s.lames(y1 - 56, y1 - 12, z + 8, z - 14, R * .9, 2, 1.4)
    def knife(s, g): B = Matrix.Translation((0, 26, 40)) @ Matrix.Rotation(-(math.pi / 2 - .16), 4, 'X') @ Matrix.Rotation(math.pi, 4, 'Y'); k = [xf(q, Matrix.Translation((0, 27, 38)) @ Matrix.Rotation(76 * D2R, 4, 'X')) for q in s.katana(0, 206, 0, 20, 4.2, -14)]; t = [xf(q, Matrix.Translation((0, 24, 33)) @ Matrix.Rotation(80 * D2R, 4, 'X')) for q in s.tsuba(-2, 0, 30, 4.6)]; return k + t + s.pommel(g, -70)

class gold(Theme):
    railm = 't'; guardm = 't'; palmm = 'b'
    def guardo(s): return [(42, 36), (40, 14, 8), (50, 0, 9), (74, -5, 20), (94, 0, 9), (106, 14, 8), (104, 36)]
    def leaf(s, p, q, w, mat='t', up=(1, 0, 0), bend=(0, 0, 0)): p, q = Vector(p), Vector(q); m = (p + q) / 2 + Vector(bend); return sweep([tuple(p), tuple(p.lerp(m, .6)), tuple(m), tuple(m.lerp(q, .55)), tuple(q)], [(-1, 0), (-.5, .16), (0, .34), (.5, .16), (1, 0), (0, -.2)], mat, 'leaf', up=up, sc=[w * .4, w * .95, w, w * .66, .06])
    def vase(s, y0, y1, zc, w, h, mat='a', k=None): k = k or [(0, .82), (.10, 1.0), (.28, .97), (.5, .84), (.72, .97), (.90, 1.0), (1, .84)]; return limb([(0, y0 + (y1 - y0) * u, zc) for u, _ in k], [w * q for _, q in k], [h * q for _, q in k], mat, sup(3.2, 24), 4)
    def body(s, g, role, y0, y1, zb, zt, hw):
        zc, h = (zb + zt) / 2, (zt - zb) / 2; L = y1 - y0
        if role in ('slide', 'cover', 'shroud', 'twin', 'box', 'pump'):
            o = [s.vase(y0, y1, zc, hw, h)] + [limb([(0, y, zc), (0, y + 5, zc)], [hw * 1.04] * 2, [h * 1.04] * 2, 't', sup(3.2, 24), 1, sm=False) for y in ((y0 + 5, y1 - 11) if role != 'slide' else (y1 - 12,))]; ym = (y0 + y1) / 2
            for q in (-1, 1): o += mir(s.leaf((hw * .86, ym + q * 6, zc), (hw * .98, ym + q * L * .36, zc + h * .3), h * .55, 't', bend=(2.6, 0, h * .24)), s.leaf((hw * .86, ym + q * 6, zc - 1), (hw * .98, ym + q * L * .30, zc - h * .5), h * .42, 't', bend=(2.6, 0, -h * .3)))
            return o + mir(brill((hw * .86, ym, zc), (1, 0, 0), min(7, h * .5)), xf(tubeh(-1.6, 1.4, min(8.4, h * .6), min(6, h * .42), 't', (0, 0), 'x', 24, .4), Matrix.Translation((hw * .88, ym, zc))))
        if role == 'frame': return [slab([(y0, zt), (y0, zb + 14, 4), (-14, zb + 6, 8), (2, zb, 4), (100, zb, 3), (110, zb + 5, 5), (y1 - 16, zb + 1, 6), (y1, zb + 9, 6), (y1, zt)], hw, 'b', 3.4, 0)] + pair([(108, zb + 5), (y1 - 14, zb + 5), (y1 - 6, zt - 4), (108, zt - 4)], hw - 1, hw + 1, 'a', .8, 3) + mir(*volute((-18, 40), 9, 2, 1.4, 3.2, 12, 15.4, 't', 0, 1))
        if role == 'well': return [slab([(y0, zt), (y0 + 1, zb + 4, 5), (y0 - 3, zb - 2, 3), (y1 - 10, zb - 1, 3), (y1 - 6, zb + 18, 9), (y1, zt)], hw, 'b', 3.4, 0)] + mir(s.leaf((hw - .6, (y0 + y1) / 2, 40), (hw + .4, (y0 + y1) / 2 - 4, zb + 2), 11, 't', bend=(2, 0, 0)))
        if role == 'back': return [slab([(y0, 38, 5), (y0 + 1, 50, 6), (-6, 56, 10), (24, 62, 14), (50, 76, 10), (y1, 79), (y1, zb, 4), (-10, zb, 8)], hw, 'a', 3.6, 0)] + mir(*volute((-10, 44), 9, 2, 1.3, 3, hw - 2, hw + 1.6, 't', 90, -1, tail=[(56, 66), (20, 56)]))
        if role == 'rframe': return [slab([(y0, 38, 5), (y0, 54, 6), (-20, 68, 8), (-6, 80, 4), (4, zt - 1, 3), (y1, zt), (y1, zb), (0, zb), (-18, zb, 8)], hw, 'a', 3, 0)] + mir(*volute((-14, 54), 10, 2, 1.3, 3, hw - 1, hw + 2, 't', 270, 1))
        return [s.vase(y0, y1, zc, hw, h)]
    def receiver(s, g):
        y0, y1, zb, zt, hw = g.rc; zc, h = (zb + zt) / 2 + 3, (zt - zb) / 2 - 1; o = [s.vase(y0, y1, zc, hw, h, 'b', [(0, .80), (.08, .95), (.25, .96), (.42, .88), (.62, .92), (.86, .98), (.95, .98), (1, .86)])]; o += [limb([(0, y, zc), (0, y + 7, zc)], [hw * 1.02] * 2, [h * 1.03] * 2, 't', sup(3.2, 24), 1, sm=False) for y in (y0 + 8, y1 - 16)]
        o += mir(*volute((y0 + 46, zc + 4), 19, 3, 1.6, 6.4, hw - 3, hw + 3.4, 't', -60, 1, tail=[(y0 + 150, zc - 14), (y0 + 104, zc - 22)]), *volute((y1 - 36, zc - 8), 14, 3, 1.4, 5, hw - 3, hw + 3, 't', 120, 1, tail=[(y1 - 120, zc + 4), (y1 - 76, zc + 6)]), brill((hw - 1, y0 + 46, zc + 4), (1, 0, 0), 9))
        return o + mir(*[s.leaf((hw - .8, y0 + 78 + 17 * i, zc - 16 + 4 * i), (hw + 2.4, y0 + 96 + 19 * i, zc + (18 if i % 2 else -24) * .9), 8, 't', bend=(2.4, 0, 3)) for i in range(4)])
    def fore(s, g):
        y0, y1, zb, zt, hw = g.fg; z, h = (zb + zt) / 2, (zt - zb) / 2; o = [twist(y0 + 8, y1 - 10, z, 1, 14, 0, .12, 'a', st=8)]; xf(o[0], Matrix.Translation((0, 0, z)) @ Matrix.Diagonal((hw * .98, 1, h * .98, 1)) @ Matrix.Translation((0, 0, -z)))
        col = lambda y, w, k=1.05: limb([(0, y, z), (0, y + w * .5, z), (0, y + w, z)], [hw * k * .97, hw * k * 1.03, hw * k * .97], [h * k * .97, h * k * 1.02, h * k * .97], 't', sup(2.4, 24), 2); o += [col(y0, 10), col(y1 - 34, 6, 1.02), col(y1 - 14, 14, 1.06)]
        return o + mir(*[s.leaf((hw * .92, y1 - 14, z + dz), (hw * 1.02, y1 - 58 - 10 * (i % 2), z + dz * 1.15), 8, 't', bend=(3, 0, 0)) for i, dz in enumerate((-16, -4, 9, 20))])
    def barrel(s, g, y0, y1, r, z, x=0): return [twist(y0, y1, z, r * 1.35, 6, (y1 - y0) / 110, .2, 't', x)] + [lathe([(y, r), (y + 1, r * 1.8), (y + 4, r * 2.0), (y + 7, r * 1.8), (y + 8, r)], 'a', (x, z), 'y', 28) for y in np.linspace(y0 + 10, y1 - 14, max(2, int((y1 - y0) / 60)))]
    def bell(s, y0, y1, r, z, f=2.1): L = y1 - y0; return [lathe([(y0, r * 1.02), (y0 + L * .3, r * .92), (y0 + L * .55, r * 1.05), (y0 + L * .78, r * 1.4), (y0 + L * .94, r * f * .94), (y1, r * f), (y1 + 1.6, r * f * .97), (y1, r * f * .90), (y1 - L * .22, r * 1.05), (y1 - L * .4, r * .62), (y1 - L * .42, r * .3)], 'a', (0, z), 'y', 40, caps=False)] + [ring(y0 + 1, y0 + 6, z, r * .8, r * 1.28, 't'), torus((0, y1, z), r * f, 1.7, 't', 'y', 40, 6)]
    def muzzle(s, g, y0, y1, r, z, sup=False, x=0):
        if sup: L = y1 - y0; return [s.vase(y0, y1, z, r * .98, r * .98, 'a')] + [ring(y0 + L * u, y0 + L * u + 6, z, r * .7, r * 1.07, 't') for u in (.03, .30, .64, .93)] + around(8, lambda i: s.leaf((0, y0 + L * .5, r * .84), (0, y0 + L * (.62 if i % 2 else .38), r * .98), 8, 't', (1, 0, 0), (0, 0, 3)), z)
        return s.bell(y0, y1 + 4, r * 1.0, z, 1.95) + around(8, lambda i: s.leaf((0, y0 + 8, r * 1.0), (0, y1 - 1, r * 1.86), r * .5, 't', (1, 0, 0), (0, 4, -1.5)), z)
    def pmuz(s, g, y, z): return s.bell(y - 8, y + 20, 9.6, z, 1.9)
    def stock(s, g):
        y0, y1, zb, zt, hw, zn = g.stk; L = y1 - y0; o = [limb([(0, y1 + 3, (zn + zt) / 2), (0, y1 - L * .16, (zn + zt) / 2 + 2), (0, y1 - L * .42, zt - 15), (0, y1 - L * .74, zt - 12), (0, y0 + 14, zt - 16)], [hw * .98, hw * .84, hw * .62, hw * .66, hw * .9], [(zt - zn) / 2, 20, 11, 10.5, 14], 'a', sup(2.6, 18), 5)]
        o += [q for q in volute((y0 + 58, zb + 40), 21, 3.4, 1.55, 9, -hw * .62, hw * .62, 't', 60, 1, tail=[(y1 + 0, zn + 6), (y1 - L * .22, zn - 6), (y1 - L * .42, zn + 4)])] + mir(brill((hw * .5, y0 + 58, zb + 40), (1, 0, 0), 8))
        o += [slab([(y0 + 12, zt - 1, 6), (y0 + 1, zt, 5), (y0 + 5, (zt + zb) / 2, 30), (y0, zb, 5), (y0 + 14, zb + 2, 6), (y0 + 24, zb + 24, 10), (y0 + 20, (zt + zb) / 2 + 10, 20), (y0 + 26, zt - 22, 10)], hw * .96, 'b', 3.4, 0), limb([(0, y0 + 18, zb + 10), (0, y0 + 40, zb + 6), (0, y0 + 62, zb + 18)], [7, 5, 2], [7, 5, 2], 't', sup(2, 12), 5)]
        return o + mir(*[s.leaf((hw * .66, y1 - 12 - 26 * i, (zn + zt) / 2 + 5 + 4 * i), (hw * .7, y1 - 52 - 26 * i, zt - 12), 10 - 1.4 * i, 't', bend=(4, 0, 3)) for i in range(4)])
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1 - 6, .4, .6, 'b', 1.2, r=5)] + mir(prism(rp(m.poly([(t0 + 9, -m.d * .32), (t1 - 16, -m.d * .32), (t1 - 16, m.d * .32), (t0 + 9, m.d * .32)]), 4, 3), m.hw, m.hw + 1.8, 'a', 'x', ch=.8), brill((m.hw + 1, *m.p(t0 + L * .45)), (1, 0, 0), 5)) + [m.seg(t0 + 1, t0 + 6, 2.0, 2.4, 't', 1, n=1), m.seg(t1 - 10, t1 - 3, 2.6, 3, 't', 1.6, n=1), ball((0, *m.p(t1 + 5)), 7, 't', 16), ball((0, *m.p(t1 + 14)), 3.4, 't', 12)]
    def drum(s, g, yc, zc, R, hw): return [lathe([(-hw, R * .9), (-hw * .5, R), (hw * .5, R), (hw, R * .9)], 'b', (yc, zc), 'x', 48)] + mir(lathe([(hw - 1, R * .92), (hw + 2, R * .92), (hw + 3, R * .86), (hw + 1, R * .78)], 't', (yc, zc), 'x', 48), brill((hw - 1, yc, zc), (1, 0, 0), R * .24), *[xf(s.leaf((hw - .6, R * .24, 0), (hw + .6, R * .76, 0), R * .20, 't' if i % 2 else 'a', bend=(4, 0, 0)), Matrix.Translation((0, yc, zc)) @ Matrix.Rotation(i * math.pi / 6, 4, 'X')) for i in range(12)])
    def pommel(s, g, z): return [limb([(0, 5, z + 2), (0, 5, z - 5), (0, 5.4, z - 12)], [14.8, 16.4, 12], [21, 22.4, 16], 't', sup(2.6, 24), 4), ball((0, 5, z - 13), 9, 'a', 18), ball((0, 5, z - 23), 3.6, 't', 12)]
    def scopedeco(s, g, y0, y1, z, R): return [q for q in s.bell(y1 - 40, y1 + 1, R * .74, z, 1.42)] + [ring(y0 + 4, y0 + 10, z, R * .8, R * 1.0, 't')]
    def crest(s, g):
        if g.kind == 'long' and not g.high: y, z = g.rc[0] + 6, g.rc[3] - 6; add(*mir(limb([(8, y + 4, z - 4), (15, y - 4, z + 3), (17, y - 12, z + 9)], [3, 2.6, 1.2], [3, 2.6, 1.2], 't', sup(2, 10), 4), ball((17, y - 13, z + 10), 3, 'x', 12)))
    def knife(s, g):
        return [blade([(22, 40), (44, 40), (58, 90), (60, 120), (71, 229), (48, 170), (30, 104)], 5.6, 'a', k=.10), blade([(28, 40), (40, 40), (50, 110), (60, 196), (42, 130)], 6.6, 't', k=.35)] + [limb([(0, -20, 44), (0, -6, 34), (0, 20, 35), (0, 48, 35), (0, 74, 42), (0, 86, 58)], [4, 5, 9, 9, 5, 2.4], [4, 5, 8, 8, 5, 2.4], 't', sup(2, 14), 5), ball((0, -21, 46), 5.6, 't', 14), ball((0, 87, 61), 5, 't', 14)] + mir(brill((8, 34, 35), (1, 0, 0), 7), s.leaf((3, 34, 44), (5, 46, 92), 9, 't', bend=(2, 0, 0))) + s.pommel(g, -70)
register(ice, lava, damascus, gold)
