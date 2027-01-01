# 카본 · 얼음 · 네온 · 용암 · 위장: 형태로 말하는 세트들 (바탕 arm.py)
from arm import *
class carbon(Arm):
    """카본: 낮게 엎드린 하이퍼카. 앞이 낮은 쐐기 몸선, 옆구리 흡기구, 앞으로 뻗은 납작한 립, 세로 지느러미 총구, 날개 개머리판, 허리선을 따라 빨간 줄 하나"""
    prof = [(.50, 0), (1, .34), (.93, .66), (.46, 1)]; rnd = 1.5; bv = 1.0
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .36, .84, .78), (.20, .14, .96, .97), (.70, 0, 1, 1.06), (1, .09, 1, 1.0))
        if part == 'fg': return B.rows((0, .02, 1, 1), (.60, .05, .95, 1), (1, .36, .72, .72))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        H = s.H(R, part); C = s.core(R, part); W = 3.2; b = B.H / 62; line = lambda *q: thick(B.P(*q), W * max(b, .7), 1)
        if part in ('bk', 'rf', 'cv', 'pm'): return [C, bevel(H, s.bv, 1, 26)]
        if part == 'sl': l = line((-.02, .44), (.40, .44), (.48, .60), (1.02, .60)); cut(H, *s.gash([l, B.P((.70, .12), (.86, .12), (.92, .42), (.80, .42))], B.hw * .8)); return [C, bevel(H, .9, 1, 26), s.inlay(R, part, l, 'g', 1.6)]
        if part == 'bx': l = line((-.05, .30), (.40, .30), (.60, .62), (1.05, .62)); cut(H, *s.gash([l], B.hw * .8)); return [C, bevel(H, 1.1, 1, 26), s.inlay(R, part, l)]
        if part == 'cn': l = line((.04, .40), (.60, .40), (.68, .60), (.97, .60)); cut(H, *s.gash([l], B.hw * .7)); return [C, bevel(H, .9, 1, 26), s.inlay(R, part, l, 'g', 1.8)]
        if part == 'rc': l = line((.40, .46), (1.02, .60)); cut(H, *s.gash([B.P((.05, .40, 3), (.27, .66, 3), (.41, .66, 3), (.33, .36, 4), (.20, .30, 3))], B.hw * .42), *s.gash([l], B.hw * .8)); return [C, bevel(H, s.bv, 1, 26), s.inlay(R, part, l)] + mir(slab(B.P((.16, .30), (.28, .60), (.31, .60), (.20, .30)), 1.2, 's', .4, 0, x=B.hw * .62), slab(B.P((.24, .30), (.34, .60), (.37, .60), (.28, .30)), 1.2, 's', .4, 0, x=B.hw * .62))
        l = line((-.02, .60), (.66, .56), (1.02, .50)); cut(H, *s.gash([B.P((.72, .22, 3), (.93, .40, 3), (.90, .47, 2), (.74, .46, 3))], B.hw * .4), *s.gash([l], B.hw * .78)); return [C, bevel(H, s.bv, 1, 26), s.inlay(R, part, l)] + ([slab(B.P((.66, -.04), (1.10, .16, 2), (1.10, .22, 2), (.66, .08)), B.hw * 1.18, 'f', 1.4, 2)] if part == 'fg' else [])
    def tip(s, g, y0, y1, z, b, x=0): # 세로 지느러미
        H = s.fl([(y0, z - 11 * b, z + 11 * b, 11 * b), (y0 + 12, z - 14 * b, z + 13 * b, 15 * b), (y1 - 1, z - 16 * b, z + 13 * b, 18 * b)], 'a', prof=[(.8, 0), (1, .2), (.94, .8), (.7, 1)]); cut(H, *[box(x_ - 2.6 * b, x_ + 2.6 * b, y0 + 14, y1 + 9, z - 30 * b, z + 30 * b, 'k') for x_ in (-10.5 * b, 0, 10.5 * b)]); return [bevel(H, .8, 1, 26), cyl(y0 - 2, y1 - 1, z, 9 * b, 'f', 32, x), box(-13 * b, 13 * b, y0 + 12, y0 + 18, z - 11 * b, z + 10 * b, 'f')]
    def stock(s, g): n = Sx(g).vn; return [s.stk(g, [(-.02, .90), (.46, .88, 14), (1.0, 1.0, 5), (1.03, .90, 4), (.72, .74, 14), (.24, n + .06, 14), (-.02, n - .02)], 'a', w=(1, .8, .9, 1.1)), s.stk(g, [(.80, .86), (.97, .94, 3), (.985, .06, 8), (.90, .0, 5), (.84, .04, 5)], 'f', w=(.55, .55), prof=[(1, 0), (1, 1)]), s.stk(g, [(.06, n - .04, 3), (.20, n + .02, 8), (.90, .22, 3), (.90, .10, 3), (.16, n - .16, 8)], 'f', w=(.62, .5)), s.pad(g, 1.0, .05, .90, w=.55)] + s.stkline(g, [(.0, n + .14), (.24, n + .17), (.60, .80), (.96, .93)])
    def stkline(s, g, L): S = Sx(g); P = [S.p(*q) for q in L]; return pair(thick(P, 2.6), S.hw * .62, S.hw * .90, 'g', .3, 0)
    def magbody(s, g, m, t0, t1): o = m.seg(t0, t1, .8, 1.0, 'a', 1.6); cut(o, prism(thick([m.p(t0 + (t1 - t0) * .18, -m.d), m.p(t0 + (t1 - t0) * .46, m.d)], 3.4), *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - 1, -1.0, -1, 'f', .6), bevel(o, .9, 1, 26)]
    def knife(s, g): return [blade([(14, 38), (52, 38), (58, 110), (70, 188), (60, 236), (40, 176), (30, 128), (20, 96)], 5.6, 'a', k=.10), blade([(50, 42), (55, 42), (61, 110), (73, 186), (61, 238), (66, 186), (55, 112)], 3.2, 's', k=.2)] + pair(thick([(28, 50), (34, 104), (44, 142), (56, 196)], 2.6), 1, 5.3, 'g', .2, 0) + [slab([(-12, 44, 3), (6, 34, 5), (66, 34, 5), (84, 46, 3), (70, 42, 4), (4, 42, 4)], 9, 'f', 2.2, 0), s.pommel(g, -70)]

class ice(Arm):
    """얼음: 결정이 자라듯 크게 깎인 면. 뒤 덩어리와 앞 덩어리가 비스듬히 갈라진 틈에서 푸른 빛이 새고, 총열은 고드름처럼 길게 가늘어짐"""
    prof = [(.45, 0), (1, .42), (.52, 1)]; flat_ = 7; bv = .5
    PA = [(.34, 0), (.92, .24), (1, .56), (.44, 1)]; PB = [(.56, 0), (1, .44), (.80, .78), (.30, 1)]
    def cryst(s, R, part, u=(0, .3, .62, 1), mat='a', d=0): # 몸선 위의 자리 u 에서만 꺾임
        q = sorted(R, key=lambda r: r[0]); Y = [r[0] for r in q]; y = [Y[0] + (Y[-1] - Y[0]) * k for k in u]; f = lambda j: np.interp(y, Y, [r[j] for r in q]); return s.fac(list(zip(y, f(1), f(2), f(3))), s.PA, s.PB, mat, d)
    def dress(s, g, part, B, R):
        if part in ('bk', 'rf', 'cv', 'pm', 'sl'): return [s.H(R, part, 'f', 2.4), bevel(s.cryst(R, part, (0, .36, .70, 1)) if part != 'sl' else s.fac(B.rows((0, 0, .95, .96), (.30, 0, 1, 1), (.62, 0, .97, 1), (1, .04, .84, .82)), [(.98, 0), (1, .5), (.55, 1)], [(.98, 0), (.92, .72), (.30, 1)]), .5, 1, 20)]
        c = {'rc': (.52, 20), 'fg': (.44, 26), 'tw': (.5, 16), 'sh': (.46, 14), 'cn': (.42, 16), 'bx': (.5, 0)}[part]; H = s.cryst(R, part, {'rc': (0, .16, .46, .74, 1), 'fg': (0, .28, .58, .82, 1)}.get(part, (0, .34, .68, 1))); q = B.p(c[0], .5); gap = [(q[0] - c[1], B.zb - 9), (q[0] - c[1] * .1, B.zb + B.H * .42), (q[0] + c[1] * .2, B.zb + B.H * .55), (q[0] + c[1], B.zt + 9)]; G = thick(gap, 4.4 * max(.7, B.H / 62)); cut(H, prism(G, *WIDE, 'k', 'x')); return [s.core(R, part, 4.2), bevel(H, .5, 1, 20), s.pan(s.cryst(R, part, (0, .5, 1), 'g', 3.6), thick(gap, 9), 'g', 0, r=0, keep=False)]
    def barrel(s, g, y0, y1, r, z, x=0): L = y1 - y0; return [lathe([(y0, r * 1.9), (y0 + L * .3, r * 1.55), (y1, r * 1.05)], 'b', (x, z), 'y', 7), cyl(y1 - 6, y1 + 2, z, r * .9, 's', 24, x)]
    def tip(s, g, y0, y1, z, b, x=0): # 길이가 다른 결정 세 개가 총구를 감쌈
        o = [cyl(y0 - 3, y1 - 1, z, 9 * b, 'f', 24, x)]
        for a, L, r in ((90, 1.18, 8.2), (212, .86, 7.4), (328, 1.0, 7.0)): c, d = math.cos(a * D2R), math.sin(a * D2R); o.append(shard((x + c * 10.5 * b, y0 - 12, z + d * 10.5 * b), (c * .05, 1, d * .05), (y1 - y0 + 12) * L, r * b, 'a', 6, 0, .55))
        return o
    def stock(s, g): n = Sx(g).vn; f = lambda o, h, w, m='a': bevel(s.stkf(g, o, h, w, m), .6, 1, 20); return [f([(-.02, .96), (.55, 1.0), (1.0, .93), (.93, .58), (.36, n + .06), (-.02, n - .06)], [], 1.0), f([(.40, n - .0), (.90, .54), (.985, .40), (.86, -.02), (.72, .04)], [[(.58, n - .05), (.86, .42), (.80, .16)]], .86, 'b'), s.pad(g, .985, .06, .90, w=.6)]
    def stkf(s, g, out, holes, w, mat='a'): S = Sx(g); H = s.fac([(S.y0 + S.L * u, S.zb - 6, S.zt + 2, S.hw * k * w) for u, k in ((1.02, .9), (.66, 1), (.30, .86), (-.03, 1.02))], [(.66, 0), (1, .34), (.72, .74), (.5, 1)], [(.8, 0), (.86, .5), (1, .72), (.42, 1)], mat); cut(H, *[prism([S.p(*q) for q in h], *WIDE, mat, 'x') for h in holes]); return pcut(H, [S.p(*q) for q in out], *WIDE, 'x', mat, 0, 0)
    def magbody(s, g, m, t0, t1): L = t1 - t0; q = lambda t, b, k: [(x * (m.hw + 1.1) * k, *m.p(t, y)) for x, y in b]; A = [(-.6, -m.d / 2 - 1), (.6, -m.d / 2 - 1), (1, -m.d * .1), (.7, m.d / 2 + 1), (-.7, m.d / 2 + 1), (-1, -m.d * .1)]; B = [(-.9, -m.d / 2 - 1), (.9, -m.d / 2 - 1), (.84, m.d * .2), (.4, m.d / 2 + 1), (-.4, m.d / 2 + 1), (-.84, m.d * .2)]; o = loft([q(t0, A, 1), q(t0 + L * .45, B, 1.02), q(t0 + L * .9, A, 1), q(t1 + 3, B, .8)], 'a', 'mag'); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=b.faces, quad_method='SHORT_EDGE'); b.to_mesh(o.data); b.free(); return [o]
    def knife(s, g): return [blade([(14, 40), (52, 40), (60, 92), (54, 150), (70, 190), (64, 242), (44, 190), (34, 150), (26, 104)], 7, 'a', k=.10), blade([(30, 44), (38, 44), (46, 100), (43, 150), (58, 198), (36, 148), (34, 104)], 8, 'g', k=.5), shard((0, 46, 36), (0, 1, .42), 44, 8.5, 'a', 6, 0, .6), shard((0, 20, 36), (0, -1, .36), 34, 7.5, 'b', 6, 0, .6), slab([(4, 30), (0, 38), (30, 45), (62, 40), (60, 30)], 9.4, 'f', 2, 0), s.pommel(g, -70)]

class neon(Arm):
    """네온: 매끈한 검은 상자들이 간격을 두고 꿰어진 몸. 끊기지 않는 빛 한 줄이 총구에서 개머리판 고리까지 한 번에 이어짐"""
    prof = [(.84, 0), (1, .11), (1, .87), (.80, 1)]; rnd = 3.2; bv = 1.3
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .16, .95, .94), (.06, .10, .99, 1), (1, .0, 1, 1))
        if part == 'fg': return B.rows((0, 0, 1, 1), (.80, .0, 1, 1), (1, .22, .92, .90))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        H = s.H(R, part); C = s.core(R, part, 4.5); W = 3.0 * max(.75, min(1, B.H / 62)); G = 4.6 * max(.6, min(1, B.H / 62)); Z = B.zb; V = lambda u, k=.10: thick([(B.y0 + B.L * u - B.H * k, B.zb - 9), (B.y0 + B.L * u + B.H * k, B.zt + 9)], G)
        if part in ('bk', 'cv', 'rf', 'pm'): return [C, bevel(H, s.bv, 1, 26)]
        zl = {'rc': (.44, .44, .62, .62), 'fg': (.62, .62, .48, .48), 'sl': (.36, .36, .36, .36), 'bx': (.28, .28, .28, .28), 'cn': (.5, .5, .5, .5), 'tw': (.6, .6, .5, .5), 'sh': (.6, .6, .5, .5)}[part]; u = {'rc': (.44, .53), 'fg': (.60, .67)}.get(part, (.4, .5)); l = thick([B.p(-.03 if part != 'cn' else .04, zl[0]), B.p(u[0], zl[1]), B.p(u[1], zl[2]), B.p(1.03 if part not in ('sl', 'cn') else .95, zl[3])], W); cuts = {'rc': (.30, .70), 'fg': (.82,), 'sl': (.28, .76), 'bx': (), 'cn': (.30, .64)}.get(part, (.5,))
        cut(H, *s.gash([l], B.hw * .78), *[prism(V(k), *WIDE, 'k', 'x') for k in cuts]); return [C, bevel(H, s.bv if B.hw > 15 else .9, 1, 26), s.inlay(R, part, l, 'g', 1.9)]
    def tip(s, g, y0, y1, z, b, x=0): return s.brake(y0, y1, z, 14 * b, 15 * b, 2, x, sl=0, prof=s.prof) + [s.fl([(y0 - 6, z - 9.5 * b, z + 9.5 * b, 9.5 * b), (y1 - 2, z - 9.5 * b, z + 9.5 * b, 9.5 * b)], 'f'), s.fl([(y1 - 7, z - 11.5 * b, z + 11.5 * b, 11 * b), (y1 - .4, z - 11.5 * b, z + 11.5 * b, 11 * b)], 'g')]
    def stock(s, g): # 속이 빈 네모 고리 + 그 안쪽을 도는 빛
        n = Sx(g).vn; S = Sx(g); out = [(-.02, .93), (.94, .93, 12), (1.0, .84, 10), (1.0, .10, 10), (.93, .0, 12), (.70, .0, 12), (.34, n - .06, 14), (-.02, n - .06)]; hole = [(.44, .76, 9), (.90, .76, 9), (.90, .18, 9), (.74, .18, 9), (.44, n + .02, 9)]
        A = s.stk(g, out, 'a', [hole], w=(1, .84, .84)); c = np.mean([S.p(*q[:2]) for q in hole], 0); R_ = [S.p(*q) for q in hole]; big = rp(R_, 9, 4); return [A] + [prism(inset(ccw(big), -1.6), -S.hw * .42, S.hw * .42, 'g', 'x')][:0] + [s.ringpoly(big, 2.2, S.hw * .30, 'g')] + pair(thick([S.p(-.01, .595 if g.fg else .6), S.p(.30, .60), S.p(.44, .76)], 2.8), S.hw * .7, S.hw * .88, 'g', .2, 0) + [s.pad(g, 1.0, .10, .84, w=.7)]
    def ringpoly(s, P, t, hw, mat): P = ccw(P); I = inset(P, t); n = len(P); V = [(x, *p) for x, Q in ((-hw, P), (hw, P), (hw, I), (-hw, I)) for p in Q]; return mesh(V, [(k * n + i, k * n + (i + 1) % n, ((k + 1) % 4) * n + (i + 1) % n, ((k + 1) % 4) * n + i) for k in range(4) for i in range(n)], mat, 'loop')
    def drum(s, g, y, z, R, hw): D = lathe([(-hw, R * .90), (-hw + 5, R), (hw - 5, R), (hw, R * .90)], 'a', (y, z), 'x', 64); cut(D, *ringcut((y, z), R * .62, 4, hw - 3)); return [lathe([(-hw + 2.4, R * .9), (hw - 2.4, R * .9)], 'f', (y, z), 'x', 48), bevel(D, 1, 1, 30)] + mir(tubeh(hw - 3, hw - .9, R * .62 + 1.4, R * .62 - 1.4, 'g', (y, z), 'x', 64, 0))
    def magbody(s, g, m, t0, t1): a = (t1 - t0); return [m.seg(t0, t1, -1.0, -1, 'f', .6), m.seg(t0, t0 + a * .40, .8, 1, 'a', 1.6, r=3.4), m.seg(t0 + a * .40 + 2, t0 + a * .40 + 4.6, -.2, 0, 'g', .2), m.seg(t0 + a * .40 + 6.6, t1, .8, 1, 'a', 1.8, r=3.4)]
    def knife(s, g): return [slab([(16, 40), (54, 40), (62, 196), (50, 236, 2), (26, 190)], 3.4, 'a', 1.6, 3, holes=[[(32, 62, 4), (42, 62, 4), (48, 184, 4), (40, 184, 4)]]), s.ringpoly(rp([(32, 62), (42, 62), (48, 184), (40, 184)], 4, 4), 1.8, 1.6, 'g'), blade([(52, 42), (57, 42), (65, 196), (50, 239), (60, 196)], 2.0, 's', k=.2), slab([(-8, 32, 4), (-8, 44, 4), (76, 44, 4), (76, 32, 4)], 10, 'a', 2.4, 0), s.pommel(g, -70)]

class lava(Arm):
    """용암: 두꺼운 현무암 덩어리 두 장이 위아래로 맞물리고, 삐죽삐죽 갈라진 이음매 하나에서만 쇳물이 빛남"""
    prof = [(.72, 0), (1, .22), (.98, .74), (.62, 1)]; rnd = .8; flat_ = 12; bv = 1.5
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .14, .97, .94), (1, .02, .97, .97))
        if part == 'fg': return B.rows((0, .0, .97, 1), (.7, .03, .96, .97), (1, .12, .90, .88))
        return Arm.rows(s, g, part, B)
    BLK = dict(rc=((.24, .50, .80), (.6, -1.6, .4, -2.4)), fg=((.56, .74, .90), (.0, .0, -2.6, .6)), sl=((.34, .66), (0, -.7, .4)), bx=((.36, .70), (0, -1.6, 0)), cn=((.30, .58, .82), (0, -1.2, .6, -1.4)), sh=((.34, .70), (0, -1.0, .8)), tw=((.4, .74), (0, -1.0, .6)))  # 높이가 어긋난 현무암 기둥들
    def crack(s, B, seed, v=.5, a=.11, n=None, u0=-.04, u1=1.04, w=5): # 가로로 가는 삐죽한 틈
        rng = np.random.default_rng(seed); n = n or max(4, int(B.L / 34)); U = np.linspace(u0, u1, n + 1); return thick([B.p(u + (rng.uniform(-.25, .25) / n if 0 < i < n else 0), v + (a if i % 2 else -a) * rng.uniform(.5, 1)) for i, u in enumerate(U)], np.array([w * rng.uniform(.55, 1.15) for _ in U]))
    def dress(s, g, part, B, R):
        C = s.core(R, part, 4.4); b = max(.55, min(1.1, B.H / 62))
        if part in ('bk', 'cv', 'rf', 'pm'): return [C, bevel(s.H(R, part), 1.3, 1, 20)]
        l = s.crack(B, {'rc': 3, 'fg': 8, 'sl': 5, 'bx': 4, 'cn': 6, 'sh': 2, 'tw': 9}[part], {'rc': .56, 'fg': .50, 'sl': .42, 'bx': .62}.get(part, .5), w=5.6 * b, a=.11 if part != 'sl' else .16); u, d = s.BLK[part]; H = s.slice(g, B, R, part, u, d, .22, 0, bv=0); [cut(q, prism(l, *WIDE, 'k', 'x')) for q in H]; return [C, *[bevel(q, s.bv * b, 1, 20) for q in H], s.H([(r[0] + (1.6 if i == 0 else -1.6 if i == len(R) - 1 else 0), *r[1:]) for i, r in enumerate(sorted(R, key=lambda q: q[0]))], part, 'g', 3.6)]
    def tip(s, g, y0, y1, z, b, x=0): # 위아래로 벌어진 두 덩어리
        o = [cyl(y0 - 2, y1 - 2, z, 8.6 * b, 'f', 28, x), cyl(y0 + 4, y1 - 8, z, 10.2 * b, 'g', 24, x)]
        for k in (1, -1): P = [(y0 - 6, z + k * 3.2 * b), (y0 - 6, z + k * 13 * b), (y0 + 8, z + k * 18 * b), (y1 - 8, z + k * 17.4 * b), (y1 + 4, z + k * 10.6 * b), (y1 + 1, z + k * 4.2 * b), (y0 + (y1 - y0) * .5, z + k * 2.0 * b)]; o.append(slab(P, 13.4 * b, 'a', 2.4, 0, x))
        return o
    def stock(s, g):
        n = Sx(g).vn; S = Sx(g); A = s.stk(g, [(-.02, .98), (.5, 1.0, 0), (.97, .97, 0), (1.0, .88, 0), (1.0, .06, 0), (.93, -.02, 0), (.70, .0, 0), (.58, .16, 0), (.30, n - .10, 0), (-.02, n - .10)], 'a', [[(.56, .36, 0), (.66, .48, 0), (.84, .46, 0), (.86, .18, 0), (.72, .16, 0)]], w=(1.1, 1, 1.05), bv=0, prof=[(.8, 0), (1, .1), (1, .88), (.66, 1)]); l = s.crack(S, 11, .74, .05, 5, -.04, .99, 5); cut(A, prism(l, *WIDE, 'k', 'x')); return [bevel(A, 1.5, 1, 20), s.stk(g, [(.0, .93), (.97, .92), (.97, .60), (.5, .62), (.0, n)], 'g', w=(.78, .74), bv=0), s.pad(g, 1.004, .06, .90)]
    def magbody(s, g, m, t0, t1): o = m.seg(t0, t1, 1.2, 1.4, 'a', 2.2); L = t1 - t0; cut(o, prism(thick([m.p(t0 + L * .30, -m.d), m.p(t0 + L * .42, -m.d * .2), m.p(t0 + L * .30, m.d * .1), m.p(t0 + L * .48, m.d)], 4.6), *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - 1, -1.4, -1.6, 'g', .4), bevel(o, 1.1, 1, 20)]
    def knife(s, g): B = blade([(8, 40), (56, 40), (64, 110), (58, 160), (72, 196), (58, 238), (36, 210), (18, 120)], 7.6, 'a', k=.16); cut(B, prism(thick([(32, 30), (38, 72), (30, 104), (46, 138), (40, 168), (56, 204)], np.array([6, 7, 6, 7, 5, 1.0])), *WIDE, 'k', 'x')); return [B, blade([(22, 44), (46, 44), (52, 110), (50, 160), (57, 206), (40, 190), (26, 120)], 4.2, 'g', k=.4), slab([(-10, 32), (-14, 42), (6, 48), (60, 48), (82, 42), (78, 32)], 11, 'a', 2.6, 0), s.pommel(g, -70)]

class camo(Arm):
    """위장(사막·숲·도시): 비스듬히 잘라 낸 두 색 장갑판이 검은 뼈대를 덮은 군용 개조 총. 무늬 없이 큰 색 면만"""
    prof = [(.62, 0), (1, .24), (1, .72), (.58, 1)]; rnd = 1.4; bv = 1.3
    def dress(s, g, part, B, R):
        b = max(.55, min(1.1, B.H / 62)); k = 22 * b; C = s.core(R, part); G = 2.4 * b; X = lambda u, v: (B.y0 + B.L * u + (v - .5) * 2 * k, B.zb + B.H * v); low = {'rc': .22, 'fg': .26, 'tw': .2, 'sh': .2}.get(part)
        if part in ('bk', 'rf', 'pm'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        u = {'rc': .56, 'fg': .52, 'sl': .58, 'cv': .55, 'bx': .5, 'cn': .5}.get(part, .5); e = low if low else -.3; d = G / 2
        A = s.pan(s.H(R, part), [(B.y0 - 9, B.zb + B.H * e), (B.y0 - 9, B.zt + 9), X(u, 1.2), X(u, e)], 'a', s.bv, r=0, keep=False); q = X(u, 1.2), X(u, e); F = s.pan(s.H(R, part, 'b'), [(q[1][0] + G, q[1][1]), (q[0][0] + G, q[0][1]), (B.y1 + 9, B.zt + 9), (B.y1 + 9, B.zb + B.H * e)], 'b', s.bv, r=0, keep=False); o = [C, A, F]
        if part == 'rc' and g.id not in ('hail', 'wasp'): cut(F, *s.gash([thick([X(.72, .36), X(.72, .74)], 5), thick([X(.80, .36), X(.80, .74)], 5), thick([X(.88, .36), X(.88, .74)], 5)], B.hw * .5))
        if part == 'fg': cut(F, *s.gash([thick([X(.64 + .11 * i, .42), X(.64 + .11 * i, .76)], 6) for i in range(3)], B.hw * .5))
        return o
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 9 * b, 'f', 30, x)] + s.brake(y0, y1, z, 13 * b, 13 * b, 2, x, 'f', 7)
    def stock(s, g): n = Sx(g).vn; return [s.stk(g, [(-.02, .93), (.97, .93, 4), (.97, .74, 3), (.48, .70, 8), (.26, n - .02, 8), (-.02, n - .04)], 'a', w=(1, .9, .95)), s.stk(g, [(.50, .675, 3), (.97, .71, 3), (.985, .02, 5), (.86, .0, 5), (.78, .10, 5), (.32, n - .05, 8)], 'b', [[(.60, .58, 5), (.84, .60, 5), (.85, .22, 5), (.80, .22, 5)]], w=(.86, .9), r=4), s.pad(g, 1.0, .03, .91)]
    def drum(s, g, y, z, R, hw): D = lathe([(-hw, R * .84), (-hw + 6, R), (hw - 6, R), (hw, R * .84)], 'a', (y, z), 'x', 12, a0=15); cut(D, *s.gash([thick([(y - 60, z - 34), (y + 60, z + 34)], 4)], hw - 5)); return [lathe([(-hw + 3, R * .86), (hw - 3, R * .86)], 'f', (y, z), 'x', 12, a0=15), bevel(D, 1.2, 1, 20)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1, .9, 1.1, 'a', 1.8); cut(o, prism(thick([m.p(t0 + L * .34, -m.d), m.p(t0 + L * .58, m.d)], 3), *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - 1, -1, -1, 'f', .6), bevel(o, .9, 1, 26)]
    def knife(s, g): return [blade([(14, 38), (54, 38), (56, 150), (66, 196), (60, 236), (40, 196), (18, 160)], 5.4, 'b', k=.10), blade([(50, 42), (57, 42), (60, 150), (70, 196), (61, 238), (64, 196), (53, 150)], 2.6, 's', k=.2), slab([(-12, 32, 2), (-12, 43, 2), (78, 43, 2), (78, 32, 2)], 9.6, 'f', 2.2, 0), s.pommel(g, -70)]
register(carbon, ice, neon, lava, camo)
