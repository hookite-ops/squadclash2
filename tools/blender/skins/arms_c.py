# 다이아몬드 · 원자로 · 오리온 · 암흑물질 · 크림슨 · 흑룡 · 불사조 · 심해: 형태로 말하는 세트들 (바탕 arm.py)
from arm import *
from arms_a import petals, bloom
from arms_b import curve, under, over
class diamond(Arm):
    """다이아몬드: 브릴리언트 컷. 총 전체가 마름모꼴 큰 면으로 규칙적으로 깎이고, 은빛 난집(집게 네 가닥)이 그 돌을 물고 있음"""
    flat_ = 4; bv = .4
    PA = [(.50, 0), (.90, .18), (1, .50), (.90, .82), (.46, 1)]; PB = [(.42, .03), (1, .30), (.84, .50), (1, .70), (.40, .97)]; prof = PA
    def gem(s, R, part, n, d=0, mat='a', pa=None, pb=None): q = sorted(R, key=lambda r: r[0]); Y = [r[0] for r in q]; y = np.linspace(Y[0], Y[-1], n + 1); f = lambda j: np.interp(y, Y, [r[j] for r in q]); return s.fac(list(zip(y, f(1), f(2), f(3))), pa or s.PA, pb or s.PB, mat, d)
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .20, .90, .82), (.25, .04, .99, 1), (.75, .0, 1, 1.05), (1, .06, .98, .98))
        if part == 'fg': return B.rows((0, .02, .99, .98), (.6, .04, .97, .97), (1, .30, .76, .62))
        return Arm.rows(s, g, part, B)
    def prong(s, y0, y1, zb, zt, hw, r=2.2, mat='t'): # 네 모서리를 따라 흐르는 집게
        o = []
        for v, e in ((.17, -1), (.83, 1)): z = zb + (zt - zb) * v; o += mir(limb([(hw * .86, y0, z), (hw * .97, y0 + (y1 - y0) * .5, z + e * .6), (hw * .90, y1, z - e * (zt - zb) * .06)], [r * .9, r, r * .5], [r * .9, r, r * .5], mat, sup(2.6, 10), 4))
        return o
    def dress(s, g, part, B, R):
        n = {'rc': 8, 'fg': 8, 'sl': 7, 'bx': 4, 'cn': 6, 'cv': 6, 'pm': 5}.get(part, 4); n += n % 2
        if part in ('bk', 'rf', 'pm'): return [s.H(R, part, 'f', 2), s.gem(R, part, n)]
        if part == 'sl': return [s.H(R, part, 'f', 2), s.gem(R, part, n, 0, 'a', [(.98, 0), (1, .5), (.6, 1)], [(.98, 0), (.88, .62), (.5, .98)])]
        o = [s.gem(R, part, n)]
        if part in ('rc', 'fg', 'cn'): o += s.prong(B.y0 + B.L * (.55 if part == 'rc' else .02), B.y0 + B.L * (.99 if part == 'rc' else .5), B.zb, B.zt, B.hw) + [s.pan(s.fl(B.rows((0, 0, 1, 1), (1, 0, 1, 1)), 't', -.3), [(B.y0 + B.L * a, B.zb - 9), (B.y0 + B.L * a, B.zt + 9), (B.y0 + B.L * a + 4, B.zt + 9), (B.y0 + B.L * a + 4, B.zb - 9)], 't', .8, r=0, keep=False) for a in ((.0,) if part != 'rc' else (.975,))]
        return o
    def barrel(s, g, y0, y1, r, z, x=0): return [lathe([(y0, r * 1.25), (y1, r)], 't', (x, z), 'y', 8)]
    def tip(s, g, y0, y1, z, b, x=0): # 총구를 두른 브릴리언트
        L = y1 - y0; A = lambda r, k: [(x + r * b * math.cos((i + k) * math.pi / 6), z + r * b * math.sin((i + k) * math.pi / 6)) for i in range(12)]; R = [[(a, y, c) for a, c in A(r, k)] for y, r, k in ((y0 - 4, 9, 0), (y0 + L * .34, 17.5, .5), (y0 + L * .48, 17.5, .5), (y0 + L * .74, 13.6, 0), (y1 - 2, 9.6, .5))]; o = loft(R, 'a', 'gem'); q = bmesh.new(); q.from_mesh(o.data); bmesh.ops.triangulate(q, faces=[f for f in q.faces if len(f.verts) == 4], quad_method='SHORT_EDGE'); q.to_mesh(o.data); q.free()
        return [o, cyl(y0 - 8, y1 - 1, z, 9.2 * b, 't', 24, x)] + [limb([(x + math.cos(a) * 9 * b, y0 - 10, z + math.sin(a) * 9 * b), (x + math.cos(a) * 18.2 * b, y0 + L * .36, z + math.sin(a) * 18.2 * b), (x + math.cos(a) * 17.4 * b, y0 + L * .56, z + math.sin(a) * 17.4 * b)], [2 * b] * 3, [1.8 * b] * 3, 't', sup(2.6, 10), 4, (-math.sin(a), 0, math.cos(a))) for a in [math.pi / 4 + i * math.pi / 2 for i in range(4)]]
    def stock(s, g): # 깎은 삼각 틀
        S = Sx(g); n = S.vn; hw = S.hw; H = s.fac([(*S.p(u, 0)[:1], S.zb - 4, S.zt + 2, hw * k) for u, k in zip(np.linspace(1.02, -.03, 9), np.linspace(.9, 1, 9))], [(.60, 0), (.95, .25), (1, .62), (.94, .82), (.46, 1)], [(.50, 0), (1, .42), (.86, .62), (1, .76), (.40, 1)]); cut(H, prism([S.p(.40, .66), S.p(.88, .74), S.p(.86, .24), S.p(.66, .42)], *WIDE, 'a', 'x')); return [pcut(H, [S.p(*q) for q in ((-.02, .96), (.50, .98), (1.0, 1.0), (1.0, .02), (.88, .0), (.56, .34), (.24, n - .04), (-.02, n - .04))], *WIDE, 'x', 'a', .4, 0), s.pad(g, 1.0, .05, .93, 't', .8, 3)]
    def drum(s, g, y, z, R, hw): return [lathe([(-hw, R * .5), (-hw + 5, R * .92), (-hw + 9, R), (hw - 9, R), (hw - 5, R * .92), (hw, R * .5)], 'a', (y, z), 'x', 12)]
    def magbody(s, g, m, t0, t1):
        L = t1 - t0; w, d = m.hw + 1, m.d / 2 + 1; A = [(-.66, -1), (.66, -1), (1, 0), (.66, 1), (-.66, 1), (-1, 0)]; B = [(-.9, -.96), (.9, -.96), (.84, 0), (.9, .96), (-.9, .96), (-.84, 0)]; o = loft([[(x * w, *m.p(t0 + (L + 2) * u, y * d)) for x, y in (A if i % 2 == 0 else B)] for i, u in enumerate(np.linspace(0, 1, 5))], 'a', 'mag'); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) == 4], quad_method='SHORT_EDGE'); b.to_mesh(o.data); b.free(); return [o]
    def knife(s, g):
        q = [(34, 34, 15, 4), (64, 35, 19, 7.4), (98, 38, 20, 6.4), (134, 43, 19, 7), (170, 50, 16, 5.6), (204, 56, 11, 5), (240, 62, .4, .3)]; R = [[(x * w, c + y * h, z) for x, y in ([(0, -1), (1, -.35), (.8, .1), (1, .5), (0, 1), (-1, .5), (-.8, .1), (-1, -.35)] if i % 2 else [(0, -1), (.8, -.5), (1, 0), (.7, .6), (0, 1), (-.7, .6), (-1, 0), (-.8, -.5)])] for i, (z, c, h, w) in enumerate(q)]; o = loft(R, 'a', 'bl'); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) == 4], quad_method='SHORT_EDGE'); b.to_mesh(o.data); b.free()
        return [o] + mir(limb([(6, 18, 34), (7.4, 17, 54), (4, 22, 70)], [2, 2, .8], [2, 2, .8], 't', sup(2.6, 10), 4), limb([(6, 50, 34), (7.4, 54, 54), (4, 54, 72)], [2, 2, .8], [2, 2, .8], 't', sup(2.6, 10), 4)) + [slab([(-10, 30), (-14, 36), (6, 43), (62, 43), (82, 36), (78, 30)], 9.6, 't', 2, 0), s.pommel(g, -70)]

class atomic(Arm):
    """원자로: 몸통이 곧 원통형 압력 용기. 옆 창으로 빛나는 노심이 보이고, 앞은 방열판이 층층이, 뒤는 냉각 탱크가 개머리판"""
    prof = [(.66, 0), (1, .17), (1, .83), (.66, 1)]; rnd = 1.6; bv = 1.3
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .16, .95, .90), (.08, .04, 1, 1), (1, .0, 1, 1))
        if part == 'fg': return B.rows((0, .0, 1, 1), (1, .0, 1, 1)) if g.hand else B.rows((0, 0, 1, 1), (1, .1, .96, .96))
        return Arm.rows(s, g, part, B)
    def reactor(s, B, a, b, v0, v1, n=5, k=.5): # 창 안의 노심
        y0, y1 = B.y0 + B.L * a, B.y0 + B.L * b; zc = B.zb + B.H * (v0 + v1) / 2; r = B.H * (v1 - v0) * .56; return [cyl(y0 - 8, y1 + 8, zc, min(r, B.hw - 2.2), 'g', 28)] + [cyl(y0 + (y1 - y0) * (i + .5) / n - 2.2, y0 + (y1 - y0) * (i + .5) / n + 2.2, zc, min(r + 1.8, B.hw - .6), 't', 32, ch=.7) for i in range(n)]
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.2); G = 4.4 * max(.55, min(1, B.H / 62))
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        if part == 'rc': ys = {'hail': 44, 'hammer': 60, 'blitz': 40}.get(g.id, 0); a, b, v0, v1 = max(.48, (ys + 30 - B.y0) / B.L), .76 if g.id == 'hail' else .94, .36, .80; H = s.H(R, part); w = rp(B.P((a, v0), (a, v1), (b, v1), (b, v0)), 6, 4); cut(H, *s.gash([w], B.hw * .2)); cut(C, *s.gash([w], B.hw * .2)); return [C, bevel(H, s.bv, 1, 26), *s.reactor(B, a, b, v0, v1)] + mir(s.frx(inset(ccw(w), -3.2), 3.2, B.hw + .1, 'c'))
        if part == 'fg' and g.hand: # 손 앞쪽은 방열판
            y = g.hand + 62; e = B.y1; n = max(3, int((e - y) / 11)); U = (y - B.y0) / B.L; H = s.pan(s.H(R, part), [(B.y0 - 9, B.zb - 9), (B.y0 - 9, B.zt + 9), (y, B.zt + 9), (y, B.zb - 9)], 'a', s.bv, r=0, keep=False); return [s.fl([(B.y0 + 1, B.zb + 3, B.zt - 3, B.hw - 3), (e - 2, B.zb + 9, B.zt - 9, B.hw - 7)], 'f')] + [H] + [bevel(s.fl([(y + (e - y) * i / n + 4, B.zb + 2 + 1.1 * i, B.zt - 1 - .8 * i, B.hw - .5 * i), (y + (e - y) * (i + .56) / n + 4, B.zb + 2 + 1.1 * i, B.zt - 1 - .8 * i, B.hw - .5 * i)], 'a'), .9, 1, 26) for i in range(n)]
        if part in ('fg', 'sh', 'tw', 'sl', 'cn'): n = {'sl': 4, 'cn': 6, 'fg': 9}.get(part, 4); H = s.H(R, part); u0, u1 = {'sl': (.56, .92), 'cn': (.20, .90), 'fg': (.50, .95)}.get(part, (.4, .92)); cut(H, *[box(-90, 90, B.y0 + B.L * (u0 + (u1 - u0) * (i + .2) / n), B.y0 + B.L * (u0 + (u1 - u0) * (i + .62) / n), B.zb + (B.H * .0 - 9 if part != 'sl' else B.H * .30), B.zt + 9, 'k') for i in range(n)]); return [C, bevel(H, .8, 1, 26)]
        H = s.H(R, part); w = rp(B.P((.22, .34), (.22, .74), (.78, .74), (.78, .34)), 6, 4); cut(H, *s.gash([w], B.hw * .6)); return [C, bevel(H, s.bv, 1, 26), cyl(B.y0 + B.L * .18, B.y0 + B.L * .82, B.zb + B.H * .54, B.hw * .88, 'g', 26)] + [cyl(B.y0 + B.L * u - 2.4, B.y0 + B.L * u + 2.4, B.zb + B.H * .54, B.hw * .95, 't', 30) for u in (.36, .5, .64)]
    def frx(s, P, t, x1, mat): P = ccw(P); O = inset(P, -t) if False else P; I = inset(P, t); n = len(P); V = [(x, *q) for x, Q in ((x1 - 4, O), (x1 + .6, O), (x1 + .6, I), (x1 - 4, I)) for q in Q]; return bevel(mesh(V, [(k * n + i, k * n + (i + 1) % n, ((k + 1) % 4) * n + (i + 1) % n, ((k + 1) % 4) * n + i) for k in range(4) for i in range(n)], mat, 'fr'), .5, 1, 50)
    def tip(s, g, y0, y1, z, b, x=0): L = y1 - y0; return [cyl(y0 - 4, y1 - 1, z, 9.4 * b, 'f', 32, x)] + [cyl(y0 + L * u - 3.4, y0 + L * u + 3.4, z, r * b, 'a', 40, x, 1.1) for u, r in ((.06, 15.5), (.34, 14.5), (.62, 13.5))] + [cyl(y1 - 7, y1 - .6, z, 12.2 * b, 'c', 40, x, 1.0)]
    def stock(s, g): # 누운 탱크 + 받침
        S = Sx(g); n = S.vn; hw = S.hw; z = S.p(0, .76)[1]; r = min(S.H * .165, hw * 1.25); y0, y1 = S.p(.94, 0)[0], S.p(.16, 0)[0]; return [lathe([(y0, r * .55), (y0 + 3, r * .84), (y0 + 9, r), (y1 - 9, r), (y1 - 3, r * .84), (y1, r * .55)], 'a', (0, z), 'y', 44)] + [cyl(y0 + (y1 - y0) * u - 3.2, y0 + (y1 - y0) * u + 3.2, z, r + 1.5, 'f', 44) for u in (.22, .78)] + [cyl(y0 + (y1 - y0) * .5 - 4, y0 + (y1 - y0) * .5 + 4, z, r + .5, 'c', 44), s.stk(g, [(-.02, .93), (.20, .92, 4), (.24, .62, 6), (.18, n - .04, 6), (-.02, n - .04)], 'f', w=(1, .9)), s.stk(g, [(.90, .97, 4), (1.0, .97, 4), (1.0, .02, 6), (.90, .02, 6), (.88, .30, 6), (.90, .54, 4)], 'a', w=(.95, .95)), s.stk(g, [(.14, n + .06, 4), (.90, .34, 4), (.90, .22, 4), (.14, n - .06, 4)], 'f', w=(.6, .5)), s.pad(g, 1.004, .05, .94)]
    def drum(s, g, y, z, R, hw): return [cyl(-1, 1, 0, 1, 'f', 8)][:0] + [lathe([(-hw + 2, R * .95), (hw - 2, R * .95)], 'f', (y, z), 'x', 60)] + mir(tubeh(hw - 8, hw, R, R * .74, 'a', (y, z), 'x', 60, 1.6), lathe([(hw - 7, R * .44), (hw - .6, R * .44), (hw + .6, R * .40), (hw + .6, .05)], 'a', (y, z), 'x', 50), tubeh(hw - 6, hw - 3, R * .72, R * .46, 'g', (y, z), 'x', 50, 0), *[prism([(y + math.cos(a + e) * R * r, z + math.sin(a + e) * R * r) for r, e in ((.42, -.20), (.76, -.11), (.76, .11), (.42, .20))], hw - 6, hw - .8, 'a', 'x', ch=.8) for a in [math.pi / 2 + i * 2 * math.pi / 3 for i in range(3)]])
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, -2.0, -2.2, 'g', .6), m.seg(t0, t0 + L * .20, .8, 1, 'a', 1.2), m.seg(t1 - L * .24, t1 + 1, .8, 1, 'a', 1.8)] + [m.seg(t0 + L * u - 2.2, t0 + L * u + 2.2, .2, .4, 'a', .8) for u in (.34, .50, .66)] + [xf(q, Matrix()) for q in mir(prism([m.p(t0, -m.d * .5), m.p(t0, -m.d * .24), m.p(t1, -m.d * .24), m.p(t1, -m.d * .5)], m.hw - 3, m.hw + .6, 'a', 'x', ch=.6), prism([m.p(t0, m.d * .5), m.p(t0, m.d * .24), m.p(t1, m.d * .24), m.p(t1, m.d * .5)], m.hw - 3, m.hw + .6, 'a', 'x', ch=.6))]
    def knife(s, g): B = blade([(16, 40), (52, 40), (56, 170), (66, 200), (58, 238), (36, 206), (18, 180)], 6.4, 'a', k=.14); cut(B, *[prism(rp([(28, 58 + 24 * i), (44, 58 + 24 * i), (45, 70 + 24 * i), (29, 70 + 24 * i)], 3, 3), *WIDE, 'k', 'x') for i in range(5)]); return [B, slab([(26, 50), (46, 50), (47, 182), (28, 176)], 2.2, 'g', .4, 2), blade([(52, 42), (57, 42), (60, 170), (71, 200), (59, 241), (64, 200), (54, 170)], 2.6, 's', k=.2), lathe([(31, 10), (32, 24), (34, 25.4), (37, 25.4), (39, 24), (39, 10)], 'a', (0, 34), 'z', 44), lathe([(39, 10), (39, 20), (42, 19), (42, 10)], 'c', (0, 34), 'z', 44), s.pommel(g, -70)]

class orion(Arm):
    """오리온: 사냥꾼의 활과 화살. 길고 가느다란 화살대 같은 몸, 총구 쪽에서 뒤로 접혀 내려오는 활 날개 두 장, 깃처럼 갈라진 개머리판, 나란한 별 세 개"""
    prof = [(.30, 0), (.96, .36), (1, .56), (.34, 1)]; rnd = 1.6; bv = .8
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .34, .90, .74), (.24, .12, 1, .94), (.66, .06, 1, .98), (1, .08, 1, .92))
        if part == 'fg': return B.rows((0, .02, 1, 1), (.45, .06, .98, .96), (1, .30, .74, .56))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.2); G = 2.2 * max(.6, min(1, B.H / 62)); y0, y1 = B.y0 - 9, B.y1 + 9
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 20)]
        v0, v1 = {'rc': (.46, .46), 'fg': (.46, .52), 'sl': (.40, .40)}.get(part, (.46, .5)); f = lambda k: lambda y: B.zb + B.H * (v0 + (v1 - v0) * (y - B.y0) / B.L) + k; U = s.pan(s.H(R, part), over(f(G / 2), y0, y1, B.zt + 9, 4), 'a', s.bv, r=0, keep=False); L = s.pan(s.H(R, part, 'b', .5), under(f(-G / 2), y0, y1, B.zb - 9, 4), 'b', s.bv, r=0, keep=False); o = [C, U, L]
        if part in ('rc', 'sl'): # 허리띠의 세 별
            k = 1 if part == 'rc' else .5; c = [(B.y0 + B.L * (.46 if part == 'rc' else .40) + 24 * k * i, B.zb + B.H * .70 + 3.0 * k * i) for i in range(3)]; r = 4.6 * k; dia = lambda p, q: [(p[0] - q, p[1]), (p[0], p[1] + q * 1.5), (p[0] + q, p[1]), (p[0], p[1] - q * 1.5)]; cut(U, *s.gash([dia(p, r) for p in c], B.hw * .5)); o += [s.pan(s.H(R, part, 'h', 1.6), dia(p, r * 1.2), 'h', 0, r=0, keep=False) for p in c]
        if part == 'fg' and g.bar: o += s.bow(g, (g.bar[1] - 14), B.y1 - 74, B.hw, B.H)
        if part == 'cn': o += s.bow(g, B.y1 - 12, B.y0 + 8, B.hw - 1, B.H, .5)
        return o
    def bow(s, g, yf, yb, hw, H, k=1.0): # 앞에서 모여 뒤로 접힌 활 날개
        z = g.Z; L = yf - yb; return mir(limb([(7, yf, z), (hw * .9 + 3, yf - L * .16, z - 1), (hw + 9 * k, yf - L * .46, z - 4), (hw + 9 * k, yf - L * .78, z - 9), (hw + 5 * k, yb, z - 16)], [2.2, 2.8, 2.8, 2.4, .5], [3.4 * k, 7 * k, 8.4 * k, 6.4 * k, .6], 'c', DIA, 7)) + [limb([(0, yf + 9, z), (0, yf - 3, z), (0, yf - 14, z)], [6, 12, 9], [6, 12, 9], 'a', oc(8), 1, sm=False)]
    def crest(s, g):
        Arm.crest(s, g)
        if g.id == 'wasp': add(s.bow(g, g.bar[1] - 2, 96, 17.4, 50, .7))
    def tip(s, g, y0, y1, z, b, x=0): L = y1 - y0; return [lathe([(y0 - 2, 8 * b), (y0 + 4, 12.5 * b), (y0 + L * .5, 11 * b), (y1 - 1, 8.8 * b), (y1 - 1, 6 * b)], 'a', (x, z), 'y', 8, a0=22.5), ring(y0 - 6, y0 - 2, z, 7 * b, 11 * b, 'c', 40, x)]
    def stock(s, g): # 화살 깃: 나란히 비스듬한 깃 세 장 + 화살대
        S = Sx(g); n = S.vn; f = lambda a, top, m: s.stk(g, [(a, .66), (a + .20, top, 3), (a + .33, top, 3), (a + .16, .60), (a + .30, .06 + (top - .97) * 1, 4), (a + .17, .06 + (top - .97), 4), (a, .56)], m, w=(.5, .5), prof=[(1, 0), (1, 1)], r=.6, bv=1.2); P = [(0, *S.p(u, v)) for u, v in ((-.04, .70), (.3, .63), (.98, .61))]; return [limb(P, [S.hw * q for q in (1, .74, .6)], [S.H * q for q in (.20, .09, .055)], 'a', DIA, 6), f(.42, .88, 'b'), f(.66, .97, 'a'), s.stk(g, [(.965, .97, 3), (1.0, .97, 3), (1.0, .04, 4), (.94, .04, 4)], 'a', w=(.7, .7), prof=[(1, 0), (1, 1)], r=.6), s.pad(g, 1.006, .05, .96, w=.68)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1, .8, 1.0, 'a', 2.2, r=1.4); cut(o, prism([m.p(t0 + L * .30, -m.d), m.p(t0 + L * .46, 0), m.p(t0 + L * .30, m.d), m.p(t0 + L * .34, m.d), m.p(t0 + L * .50, 0), m.p(t0 + L * .34, -m.d)], *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - 1, -1, -1, 'f', .6), bevel(o, .8, 1, 20)]
    def knife(s, g): return [blade([(34 - 9, 38), (34 + 9, 38), (44, 120), (54, 150), (58, 176), (62, 242), (36, 186), (26, 158), (25, 120)], 6, 'a', k=.12), blade([(33, 44), (37, 44), (41, 124), (52, 176), (57, 214), (44, 176), (36, 124)], 7, 'c', k=.4)] + [limb([(0, -24, 20), (0, -8, 36), (0, 34, 42), (0, 76, 36), (0, 92, 20)], [1, 5.6, 9.4, 5.6, 1], [1, 4.4, 6, 4.4, 1], 'c', DIA, 6), limb([(0, 34, 28), (0, 34, 48)], [10, 6], [10, 9], 'b', oc(8), 1, sm=False), s.pommel(g, -70)]

class darkmatter(Arm):
    """암흑물질: 가운데가 비어 있는 총. 위아래 두 조각이 텅 빈 공간을 둘러싸며 휘고, 그 사이에 가느다란 보랏빛 한 줄만 떠 있음"""
    prof = [(.34, 0), (.96, .30), (1, .66), (.40, 1)]; rnd = 1.8; bv = .9
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .26, .92, .80), (.22, .04, 1, 1), (.60, -.04, 1, 1.08), (1, .04, 1, .98))
        if part == 'fg': return B.rows((0, .0, 1, .99), (.50, -.02, 1, 1), (1, .10, .92, .70))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        if part in ('bk', 'rf', 'pm', 'cv'): return [s.core(R, part), bevel(s.H(R, part), s.bv, 1, 24)]
        H = s.H(R, part); k = min(1, B.H / 62); a, b, v, w = {'rc': (.20, 1.10, .46, 21), 'fg': (-.10, 1.02, .50, 25), 'sl': (.16, .86, .46, 9), 'bx': (.10, .90, .52, 30), 'cn': (.06, .96, .5, 13), 'tw': (.05, .95, .5, 16), 'sh': (.05, .95, .5, 16)}[part]; P = lens2(B.p(a, v - .03), B.p(b, v + .03), w * (k if part not in ('sl', 'bx', 'cn') else 1), 5 * k, 22, .58, .9); deep = part == 'rc' or part in ('sl', 'bx', 'cn'); cut(H, *(s.gash([P], B.hw * .34) if deep else [prism(P, *WIDE, 'k', 'x')])); o = [bevel(H, s.bv, 1, 24)]; mid = lambda u: B.p(a + (b - a) * u, v - .03 + .06 * u)
        if deep: o.append(s.fl([(B.p(a, 0)[0] + 4, B.zb + B.H * .2, B.zb + B.H * .8, B.hw * .34 - .6), (B.p(min(b, .99), 0)[0] - 4, B.zb + B.H * .2, B.zb + B.H * .8, B.hw * .34 - .6)], 'f')); o += mir(limb([(B.hw * .36, *mid(u)) for u in (.10, .5, .90)], [1.2] * 3, [.3, 1.9 * k, .3], 'g', sup(2, 8), 6))
        else: o += mir(limb([(B.hw * .70, *mid(u)) for u in (.14, .5, .93)], [1.2] * 3, [.3, 1.9 * k, .3], 'g', sup(2, 8), 6))
        return o
    def fore(s, g): # 손이 쥐는 곳은 채우고 그 앞이 빔
        y0, y1, zb, zt, hw = g.fg; o = s.shell(g, 'fg', *g.fg)
        if not g.hand: return o
        return o + [s.fl([(y0, zb + 2, zb + 24, hw - 2), (g.hand + 50, zb + 2, zb + 20, hw - 3)], 'f'), cyl(y0 - 2, y1 + 6, g.Z, 9.6, 'f', 30)]
    def tip(s, g, y0, y1, z, b, x=0): # 맞닿지 않는 두 갈래
        L = y1 - y0; return [cyl(y0 - 2, y1 - 2, z, 8.2 * b, 'f', 30, x), cyl(y0 + L * .2, y0 + L * .2 + 3, z, 9.4 * b, 'g', 30, x)] + [limb([(x, y0 - 14, z + q * 6 * b), (x, y0 + L * .18, z + q * 14.5 * b), (x, y0 + L * .7, z + q * 15 * b), (x, y1 + 8, z + q * 8.6 * b)], [9 * b, 11 * b, 7 * b, .5], [3 * b, 4.6 * b, 3.4 * b, .4], 'a', DIA, 6) for q in (-1, 1)]
    def stock(s, g): # 서로 닿지 않는 두 팔
        S = Sx(g); n = S.vn; hw = S.hw; E = [(0, -1), (1, -.2), (.7, 1), (-.7, 1), (-1, -.2)]; L = lambda P, w, h, m='a': limb([(0, *S.p(*q)) for q in P], [hw * q for q in w], [S.H * q for q in h], m, DIA if m == 'x' else [(0, -1), (1, .1), (.5, 1), (-.5, 1), (-1, .1)], 8); return [L(((-.04, .76), (.28, .84), (.64, .94), (.94, .88), (1.0, .62), (.965, .50)), (1, .9, .84, .8, .6, .1), (.18, .12, .085, .085, .06, .006)), L(((-.03, n + .0), (.22, n - .03), (.46, .30), (.72, .05), (.95, .08), (1.0, .30), (.97, .41)), (.94, .82, .76, .76, .76, .6, .1), (.09, .09, .085, .08, .085, .06, .006)), limb([(0, *S.p(u, v)) for u, v in ((.20, .68), (.52, .58), (.86, .48))], [1.6] * 3, [.3, 2.2, .3], 'g', sup(2, 8), 6), s.pad(g, 1.035, .55, .86, w=.5, t=3.4), s.pad(g, 1.035, .10, .38, w=.5, t=3.4)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1, .9, 1.1, 'a', 2, r=1.6); cut(o, prism(lens2(m.p(t0 + L * .12, 0), m.p(t1 - L * .10, 0), m.d * .52, 3, 14), *WIDE, 'k', 'x')); return [bevel(o, .9, 1, 24), m.seg(t0, t1 - 4, -m.hw * .55, -3, 'f', .4)] + mir(limb([(m.hw * .48, *m.p(t0 + L * u, 0)) for u in (.24, .5, .78)], [.9] * 3, [.3, 1.6, .3], 'g', sup(2, 8), 4))
    def knife(s, g): # 가운데가 빈 날
        B = blade([(12, 38), (54, 38), (66, 100), (74, 160), (62, 244), (40, 180), (20, 110)], 6.2, 'a', k=.12); cut(B, prism(lens2((33, 52), (58, 196), 19, -4, 18), *WIDE, 'k', 'x')); return [bevel(B, .6, 1, 30), limb([(0, 34, 60), (0, 48, 124), (0, 58, 186)], [1.5] * 3, [.3, 2, .3], 'g', sup(2, 8), 6), limb([(0, -20, 46), (0, 4, 40), (0, 34, 34), (0, 64, 40), (0, 88, 46)], [1, 7.6, 10.4, 7.6, 1], [1, 4.6, 7, 4.6, 1], 'a', DIA, 6), s.pommel(g, -70)]

class crimson(Arm):
    """크림슨: 기동 병기의 장갑. 두툼한 붉은 판이 어깨처럼 겹쳐 얹히고 흰 판이 아래를 받침. 접히는 관절과 추진기 같은 개머리판"""
    prof = [(.60, 0), (1, .22), (1, .70), (.56, 1)]; rnd = 1.2; bv = 1.3
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .16, .94, .90), (.10, .06, 1, .98), (1, .02, 1, 1))
        if part == 'fg': return B.rows((0, 0, 1, 1), (.8, .04, 1, 1), (1, .26, .84, .84))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.6); G = 2.6 * max(.6, min(1, B.H / 62)); k = B.H * .36
        if part in ('bk', 'rf', 'pm'): return [C, bevel(s.H(R, part), s.bv, 1, 24)]
        X = lambda u, v, d=0: (B.y0 + B.L * u + (v - .5) * k * 1.3 + d, B.zb + B.H * v); pl = lambda q, m, d: s.pan(s.H(R, part, m, d), q, m, s.bv, r=0, keep=False)
        if part == 'rc': e = .34; H = pl([X(.50, e, G), X(.50, 1.2, G), (B.y1 + 9, B.zt + 9), (B.y1 + 9, B.zb + B.H * .18), X(.72, .18), X(.66, e)], 'a', -2.6); cut(H, *s.gash([[X(.60 + .075 * i, .44), X(.60 + .075 * i, .70), X(.632 + .075 * i, .70), X(.632 + .075 * i, .44)] for i in range(3)], B.hw * .6)); return [C, pl([(B.y0 - 9, B.zb + B.H * e), (B.y0 - 9, B.zt + 9), X(.50, 1.2), X(.50, e)], 'a', 0), bevel(H, .4, 1, 30), pl([(B.y0 - 9, B.zb - 9), (B.y0 - 9, B.zb + B.H * e - G), X(.64, e - .045), X(.70, .14), X(.70, -.2)], 'b', .6)]
        if part == 'fg': e = .30; H = pl([X(.55, e, G), X(.55, 1.2, G), (B.y1 + 9, B.zt + 9), (B.y1 + 9, B.zb - 9), X(.62, -.2), X(.62, .1)], 'a', -2.0); cut(H, *s.gash([[X(.74, .40), X(.74, .56), X(.94, .56), X(.90, .40)]], B.hw * .6)); return [C, pl([(B.y0 - 9, B.zb + B.H * e), (B.y0 - 9, B.zt + 9), X(.55, 1.2), X(.55, e)], 'a', 0), bevel(H, .4, 1, 30), pl([(B.y0 - 9, B.zb - 9), (B.y0 - 9, B.zb + B.H * e - G), X(.54, e - .05), X(.58, .0), X(.58, -.2)], 'b', .6), s.inlay(R, part, [X(.72, .36), X(.72, .60), X(.97, .60), X(.95, .36)], 'g', 3.0)]
        u, e = {'sl': (.56, .0), 'bx': (.5, .34), 'cv': (.55, .0), 'cn': (.44, .0), 'tw': (.5, .28), 'sh': (.45, .28)}[part]; return [C, pl([(B.y0 - 9, B.zb + B.H * e - (9 if not e else 0)), (B.y0 - 9, B.zt + 9), X(u, 1.3), X(u, e - (.3 if not e else 0))], 'a', 0), pl([X(u, e - (.3 if not e else 0), G), X(u, 1.3, G), (B.y1 + 9, B.zt + 9), (B.y1 + 9, B.zb + B.H * e - (9 if not e else 0))], 'a' if part != 'sl' else 'b', -.9 if part not in ('sl', 'cv') else 0)] + ([pl([(B.y0 - 9, B.zb - 9), (B.y0 - 9, B.zb + B.H * e - G), (B.y1 + 9, B.zb + B.H * e - G), (B.y1 + 9, B.zb - 9)], 'b', .6)] if e else [])
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 9 * b, 'f', 30, x)] + s.brake(y0, y1, z, 15 * b, 14 * b, 2, x, 'a', 8) + [s.fl([(y0 - 8, z - 10 * b, z + 10 * b, 10 * b), (y0 + 1, z - 10 * b, z + 10 * b, 10 * b)], 'b')]
    def stock(s, g): # 추진기 통 + 미끄러지는 어깨 판
        n = Sx(g).vn; return [s.stk(g, [(-.02, .95), (.42, .95, 4), (.50, .84, 4), (.46, .56, 4), (.24, n - .04, 6), (-.02, n - .04)], 'a', w=(1.06, 1.0, 1.0)), s.stk(g, [(.44, .90, 2), (.86, .90, 2), (.86, .70, 2), (.42, .70, 2)], 'f', w=(.72, .72)), s.stk(g, [(.20, n + .0, 3), (.80, .30, 3), (.80, .20, 3), (.16, n - .11, 3)], 'f', w=(.6, .6)), s.stk(g, [(.72, .99, 4), (1.0, .99, 4), (1.0, .0, 5), (.88, .0, 5), (.76, .16, 6), (.74, .44, 4), (.82, .56, 4), (.82, .64, 4), (.70, .70, 4)], 'a', w=(1.1, 1.06)), s.stk(g, [(.90, .84, 2), (.955, .84, 2), (.955, .40, 2), (.90, .46, 2)], 'b', w=(1.16, 1.14), prof=[(1, 0), (1, 1)]), s.pad(g, 1.004, .04, .96)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, -1, -1, 'f', .6), m.seg(t0, t0 + L * .56, .9, 1.1, 'b', 1.4), m.seg(t0 + L * .56 + 2.4, t1, 1.5, 1.8, 'a', 2)]
    def knife(s, g): return [blade([(18, 40), (54, 40), (58, 150), (72, 190), (62, 240), (40, 200), (20, 150)], 5.8, 'b', k=.12), slab([(10, 44), (34, 44), (44, 130), (52, 176), (40, 186), (14, 140)], 6.4, 'a', 1.8, 0), blade([(52, 42), (57, 42), (62, 150), (76, 190), (63, 243), (69, 190), (54, 150)], 2.6, 's', k=.2), slab([(-12, 31, 2), (-12, 41, 2), (10, 50, 2), (58, 50, 2), (80, 41, 2), (80, 31, 2)], 11, 'a', 2.4, 0), s.pommel(g, -70)]

class dragon(Arm):
    """흑룡: 비늘 갑옷. 뒤로 겹쳐 눕는 큰 판들이 등뼈 능선을 따라 이어지고, 앞은 위아래 턱처럼 벌어진 총구, 뒤는 뿔처럼 휘어 오르는 개머리판"""
    prof = [(.34, 0), (.94, .22), (1, .54), (.74, .86), (.16, 1)]; rnd = 1.8; bv = .9
    PT = staticmethod(lambda p: max(0, 1 - abs(p) ** 1.25))
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .24, .92, .82), (.22, .06, 1, .98), (.62, -.02, 1, 1.06), (1, .04, 1, 1.0))
        if part == 'fg': return B.rows((0, 0, 1, 1), (.5, .0, 1, .98), (1, .22, .88, .72))
        return Arm.rows(s, g, part, B)
    def scales(s, B, R, part, n, d0=-.2, e=2.3, a0=-62, a1=242, tip=.9, lift=.05, mats='a', k=3, sc=1.0): # 뒤로 뾰족한 큰 판이 앞에서부터 겹침
        q = sorted(R, key=lambda r: r[0]); f = lambda y, d: tuple(np.interp(y, [r[0] for r in q], [r[j] for r in q]) + o for j, o in ((1, d), (2, -d), (3, -d))); o = []; W = B.L / n
        for i in range(n): a = B.y0 + W * i; b = a + W * 1.04; t = min(W * tip, B.H * .62) * sc; o.append(petals(a - t * .5 + (0 if i else t * .5), b, f(b, 1.6), f(max(a, B.y0), d0 - .9), k, a0, a1, t if i else 0.01, s.PT, (0, lift), 2.0, mats[i % len(mats)], e, 8, i % 2 * .5 if k > 2 else 0, 12, -1))
        return o
    def dress(s, g, part, B, R):
        C = s.core(R, part, 1.6)
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        if part == 'sl': return [C] + s.scales(B, R, part, 4, .0, 2.9, -6, 186, .9, .03, 'a', 2)
        if part == 'cn': return [C] + s.scales(B, R, part, 5, 0, 2, -90, 270, .9, .04, 'a', 4)
        if part == 'bx': return [C] + [s.pan(s.H(R, part, 'a', .6 - .9 * i), [B.p(-.1, 1.1), B.p(-.1, .74 - .24 * (2 - i)), B.p(.5, .58 - .24 * (2 - i)), B.p(1.1, .74 - .24 * (2 - i)), B.p(1.1, 1.1)], 'a', .9, r=0, keep=False) for i in range(3)]
        return [C] + s.scales(B, R, part, {'rc': 3, 'fg': 3}.get(part, 2))
    def tip(s, g, y0, y1, z, b, x=0): # 벌어진 턱: 위는 길고 아래는 짧게 처짐
        L = max(y1 - y0, 40); A = [(0, -.5), (.9, -.7), (1, .1), (.35, 1), (-.35, 1), (-1, .1), (-.9, -.7)]; return [cyl(y0 - 2, y1 - 1, z, 8.6 * b, 'f', 30, x), limb([(x, y0 - 22, z + 7 * b), (x, y0 + L * .05, z + 13 * b), (x, y0 + L * .55, z + 14.5 * b), (x, y0 + L * 1.12, z + 9 * b)], [10 * b, 14 * b, 10.5 * b, 1], [3 * b, 6 * b, 4.4 * b, .8], 'a', A, 6), limb([(x, y0 - 22, z - 7 * b), (x, y0 + L * .05, z - 13 * b), (x, y0 + L * .46, z - 16.5 * b), (x, y0 + L * .88, z - 15 * b)], [10 * b, 13 * b, 9 * b, 1], [3 * b, 5 * b, 3.6 * b, .8], 'b', [(a, -c) for a, c in A[::-1]], 6), cyl(y0 + 3, y0 + 9, z, 9.6 * b, 'g', 30, x)]
    def stock(s, g): # 뿔 두 가닥
        S = Sx(g); n = S.vn; hw = S.hw; A = [(0, -1), (1, -.2), (.7, .8), (0, 1), (-.7, .8), (-1, -.2)]; L = lambda P, w, h, m: limb([(0, *S.p(*q)) for q in P], [hw * q for q in w], [S.H * q for q in h], m, A, 8); return [L(((-.04, .74), (.26, .76), (.60, .84), (.90, .92), (1.02, 1.02)), (1, .94, .9, .7, .1), (.20, .17, .135, .09, .006), 'a'), L(((-.03, n + .0), (.24, n - .04), (.52, .30), (.80, .12), (1.0, -.02)), (.92, .84, .8, .66, .1), (.085, .10, .105, .08, .006), 'b'), s.stk(g, [(.80, .96, 4), (.955, .92, 6), (.90, .52, 20), (.955, .10, 6), (.80, .10, 4), (.78, .5, 20)], 'f', w=(.62, .6)), s.pad(g, .965, .10, .92, w=.55, t=4)]
    def drum(s, g, y, z, R, hw): o = Arm.drum(s, g, y, z, R, hw); return o
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, -.2, -.2, 'f', .8)] + [s.vplate(m, t0 + L * (.30 * i) - 2, t0 + L * (.30 * i + .44), .5 + .5 * (2 - i), 'a') for i in range(3)]
    def vplate(s, m, a, b, d, mat): o = m.seg(a, b, d, d + .3, mat, .5); cut(o, *[prism([m.p(b - m.d * .36, q * m.d), m.p(b + 1, 0), m.p(b + 40, 0), m.p(b + 40, q * m.d)], *WIDE, 'k', 'x') for q in (-1, 1)]); return bevel(o, .7, 1, 26)
    def knife(s, g): # 뿔처럼 휜 날 + 등 비늘
        q = [(0, 30, 32), (0, 26, 84), (0, 32, 136), (0, 50, 188), (0, 76, 238)]; return [limb(q, [4.6, 4.6, 4, 3, .3], [15, 18, 17, 12, .5], 'a', [(0, 1), (1, .0), (.5, -1), (-.5, -1), (-1, .0)], 8), limb([(0, 37, 40), (0, 35, 86), (0, 43, 136), (0, 60, 184)], [3.6, 3.7, 3.2, .3], [1.8, 2.2, 2, .2], 'g', DIA, 6), limb([(0, -24, 62), (0, -6, 42), (0, 34, 34), (0, 70, 38), (0, 94, 54)], [.8, 7.4, 10.6, 7.4, .8], [.8, 5.6, 7.8, 5.6, .8], 'b', DIA, 7), s.pommel(g, -70)]

class phoenix(Arm):
    """불사조: 접은 날개. 앞에서 시작한 길고 날카로운 깃 모양 장갑이 층층이 뒤로 흐르며 몸을 덮고, 개머리판은 활짝 편 깃 세 장"""
    prof = [(.42, 0), (.92, .18), (1, .50), (.88, .82), (.42, 1)]; rnd = 2.6; bv = .8
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .28, .90, .74), (.24, .08, 1, .96), (.66, .0, 1, 1.04), (1, .05, 1, .98))
        if part == 'fg': return B.rows((0, .02, 1, 1), (.5, .03, .98, .97), (1, .30, .76, .60))
        return Arm.rows(s, g, part, B)
    def quill(s, a, b, w, bow=0, n=14): # 앞이 둥글고 뒤가 뾰족한 깃: a 앞 → b 뒤 끝
        a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; t = np.array([-d[1], d[0]]); U = np.linspace(0, 1, n); f = lambda u: min(1, (u / .10) ** .5) * (1 - max(0, (u - .30) / .70) ** 1.7); c = [a + d * L * u + t * bow * math.sin(math.pi * u) for u in U]; return [tuple(c[i] + t * w / 2 * f(U[i])) for i in range(n)] + [tuple(c[i] - t * w / 2 * f(U[i])) for i in range(n - 2, 0, -1)]
    def dress(s, g, part, B, R):
        if part in ('bk', 'rf', 'pm', 'cv'): return [s.core(R, part), bevel(s.H(R, part), s.bv, 1, 26)]
        C = s.H(R, part, 'b', 1.2); H = B.H; o = [C]; Q = {'rc': ((1.02, .78, -.10, .96, .40, 4), (.99, .46, -.06, .66, .36, 3), (.94, .18, .10, .34, .30, 2)), 'fg': ((.96, .70, -.02, .90, .36, 3), (.93, .42, .0, .58, .32, 2), (.80, .18, .02, .26, .26, 1)), 'sl': ((.95, .78, .02, .92, .36, 1), (.90, .36, .05, .50, .36, 1)), 'bx': ((.86, .80, .06, .96, .24, 2), (.90, .52, .06, .68, .24, 2), (.90, .24, .10, .40, .24, 2)), 'cn': ((.97, .74, .02, .86, .34, 1), (.93, .42, .04, .52, .34, 1))}.get(part, ((.95, .74, .02, .90, .36, 2), (.90, .40, .04, .54, .34, 1)))
        for i, (u0, v0, u1, v1, w, bow) in enumerate(Q): o.append(s.pan(s.H(R, part, 'a', -.9 + .7 * i - (.0 if part != 'sl' else -.5)), s.quill(B.p(u0, v0), B.p(u1, v1), w * H, bow * 2), 'a', .8, r=0, keep=False))
        return o
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 8.8 * b, 'f', 30, x)] + [limb([(x + math.cos(a * D2R) * r * b, y1 + 4 - (y1 - y0 + 34) * u * k, z + math.sin(a * D2R) * r * b) for u, r in ((0, 8.6), (.28, 12), (.7, 15.4), (1, 19))], [1.5 * b, 7 * b, 6 * b, .5], [1.2 * b, 2.6 * b, 2.2 * b, .4], 'a', DIA, 6, (-math.sin(a * D2R), 0, math.cos(a * D2R))) for a, k in ((90, 1.0), (162, .84), (234, .72), (306, .72), (18, .84))]
    def stock(s, g): # 깃 세 장이 부채처럼 펴짐
        S = Sx(g); n = S.vn; hw = S.hw; L = lambda P, w, h, m: limb([(0, *S.p(*q)) for q in P], [hw * q for q in w], [S.H * q for q in h], m, [(0, -1), (1, -.1), (.55, 1), (-.55, 1), (-1, -.1)], 8); return [L(((-.04, .76), (.24, .80), (.62, .91), (1.02, 1.0)), (1, .94, .82, .3), (.17, .145, .105, .01), 'a'), L(((-.02, n + .08), (.26, n + .05), (.62, .52), (1.0, .46)), (.9, .84, .72, .26), (.11, .125, .10, .01), 'b'), L(((-.02, n - .02), (.24, n - .08), (.58, .20), (.96, -.03)), (.84, .78, .68, .26), (.08, .10, .10, .01), 'a'), s.stk(g, [(.86, .965), (.93, .98), (.975, .50, 18), (.90, .0), (.84, .04), (.90, .50, 18)], 'f', w=(.5, .5), prof=[(1, 0), (1, 1)]), s.pad(g, .965, .06, .92, w=.5, t=3.6)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1, .9, 1.1, 'a', 1.8); cut(o, *[prism(thick([m.p(t0 + L * (a + .26), -m.d * .8), m.p(t0 + L * (a + .08), -m.d * .1), m.p(t0 + L * a, m.d * .8)], 2.6), *WIDE, 'k', 'x') for a in (.16, .44, .72)][:2]); return [m.seg(t0 + 1, t1 - 1, -1, -1, 'f', .6), bevel(o, .8, 1, 26)]
    def knife(s, g): # 깃 한 장
        q = lambda a, b, w, bow: [(y, z) for y, z in s.quill(a, b, w, bow)][::1]; P = [(16, 40), (48, 38), (62, 92), (70, 150), (62, 242), (52, 206), (50, 176), (40, 166), (39, 132), (28, 122), (28, 92), (18, 82)]; return [blade(P, 5.8, 'a', k=.12), limb([(0, 38, 40), (0, 48, 110), (0, 58, 180), (0, 61, 226)], [3.8, 4.2, 3.2, .3], [2.2, 2.2, 1.6, .2], 'g', DIA, 6), limb([(0, -26, 22), (0, -4, 34), (0, 34, 36), (0, 72, 34), (0, 94, 22)], [.8, 6.6, 10.4, 6.6, .8], [.8, 5, 7.6, 5, .8], 'b', DIA, 6), limb([(0, -14, 44), (0, 10, 42), (0, 34, 40)], [.8, 5.6, 8], [.8, 4.4, 5], 'a', DIA, 5), limb([(0, 82, 44), (0, 58, 42), (0, 34, 40)], [.8, 5.6, 8], [.8, 4.4, 5], 'a', DIA, 5), s.pommel(g, -70)]

class aqua(Arm):
    """심해: 물살을 가르는 유선형. 코끝이 둥근 어뢰 같은 앞부분, 비스듬한 아가미 틈 네 줄, 위는 짙은 파랑 · 배는 흰색, 꼬리지느러미 개머리판"""
    prof = [(.44, 0), (.90, .16), (1, .48), (.90, .82), (.44, 1)]; rnd = 6; bv = 1.0
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .30, .92, .72), (.26, .08, 1, .97), (.64, -.02, 1, 1.08), (1, .0, 1, 1.02))
        if part == 'fg': return B.rows((0, .0, 1, 1), (.42, .02, 1, .99), (.74, .08, .95, .92), (.92, .22, .84, .70), (1, .34, .72, .46))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.4); G = 2.4 * max(.6, min(1, B.H / 62)); y0, y1 = B.y0 - 9, B.y1 + 9
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        c, a = {'rc': (.30, .07), 'fg': (.34, -.06), 'sl': (.0, 0), 'bx': (.42, .05), 'cn': (.36, .05)}.get(part, (.34, .04)); f = lambda k: lambda y: B.zb + B.H * (c + a * math.cos(math.pi * (y - B.y0) / B.L)) + k
        if part == 'sl': U = s.H(R, part); cut(U, *s.gash([lens2(B.p(.56 + .07 * i, .20), B.p(.60 + .07 * i, .86), 4.2, -3) for i in range(4)], B.hw * .6)); return [C, bevel(U, .9, 1, 26)]
        U = s.pan(s.H(R, part), over(f(G / 2), y0, y1, B.zt + 9), 'a', 0, r=0, keep=False); L = s.pan(s.H(R, part, 'b', .3), under(f(-G / 2), y0, y1, B.zb - 9), 'b', s.bv, r=0, keep=False); g0 = {'rc': (.62, 4, .085), 'cn': (.18, 4, .07)}.get(part) if not (g.id == 'storm' and part == 'rc') else None; o = [C, L]
        if g0: # 아가미
            u, n, st = g0; k = B.H / 62 if part != 'cn' else .62; S_ = [lens2((B.y0 + B.L * u + 15 * k * i - 5 * k, B.zb + B.H * (c + a * .2 + .12)), (B.y0 + B.L * u + 15 * k * i + 6 * k, B.zb + B.H * (.84 - .02 * i)), 7.4 * k, -6 * k, 11) for i in range(n)]; cut(U, *s.gash(S_, B.hw * .55)); o.append(s.pan(s.H(R, part, 'g', 1.7 if g.id == 'mist' else 3.3), [(B.y0 + B.L * u - 12 * k, B.zb + B.H * .3), (B.y0 + B.L * u - 12 * k, B.zb + B.H * .86), (B.y0 + B.L * u + 15 * k * n, B.zb + B.H * .86), (B.y0 + B.L * u + 15 * k * n, B.zb + B.H * .3)], 'g', 0, r=0, keep=False))
        return o + [bevel(U, s.bv, 1, 26)]
    def tip(s, g, y0, y1, z, b, x=0): L = y1 - y0; return [lathe([(y0 - 4, 9 * b), (y0 + L * .08, 13.4 * b), (y0 + L * .34, 15.4 * b), (y0 + L * .66, 14.2 * b), (y0 + L * .88, 11.4 * b), (y1 - 1, 8.4 * b), (y1 - 1, 6 * b)], 'a', (x, z), 'y', 44), ring(y0 + L * .40 - 1.4, y0 + L * .40 + 1.4, z, 13 * b, 15.5 * b, 'g', 44, x, .2)]
    def stock(s, g): # 꼬리지느러미: 가늘어지는 꼬리자루 끝에서 위아래로 갈라짐
        S = Sx(g); n = S.vn; hw = S.hw; L = lambda P, w, h, m='a': limb([(0, *S.p(*q)) for q in P], [hw * q for q in w], [S.H * q for q in h], m, sup(2.3, 22), 8); return [L(((-.04, .74), (.30, .70), (.62, .62), (.84, .58)), (1, .86, .66, .5), (.19, .145, .10, .09)), L(((.66, .60), (.82, .74), (.94, .92), (1.02, 1.04)), (.56, .5, .42, .1), (.07, .085, .065, .006)), L(((.66, .62), (.82, .42), (.93, .18), (1.02, -.06)), (.56, .5, .42, .1), (.07, .095, .075, .006)), L(((-.03, n + .02), (.20, n + .02), (.44, .56)), (.8, .7, .1), (.06, .06, .01), 'b'), s.stk(g, [(.90, .84, 4), (.965, .90, 4), (.93, .52, 30), (.965, .08, 4), (.90, .14, 4), (.86, .52, 30)], 'f', w=(.44, .44)), s.pad(g, .97, .10, .86, w=.46, t=4)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, -.8, -.8, 'f', .6), m.seg(t0, t0 + L * .52, .9, 1.1, 'a', 1.6, r=4.4), m.seg(t0 + L * .52 + 2.4, t1 + 2, .9, 1.1, 'b', 2.2, r=4.4)]
    def knife(s, g): # 지느러미 날
        return [blade([(14, 38), (50, 38), (60, 90), (66, 150), (62, 242), (48, 206), (34, 168), (22, 120), (14, 80)], 6, 'a', k=.10), blade([(50, 40), (56, 40), (66, 92), (72, 152), (63, 244), (65, 152), (59, 92)], 3.2, 'b', k=.2)] + [limb([(3 * 0, 30, 58 + 15 * i), (0, 36 + 2 * i, 66 + 15 * i)], [6.2 - .2 * i] * 2, [1.5, 1.5], 'g', sup(2, 8), 1, sm=False) for i in range(3)] + [limb([(0, -20, 28), (0, 4, 38), (0, 34, 36), (0, 64, 38), (0, 90, 26)], [1, 7, 10.4, 7, 1], [1, 5, 7.4, 5, 1], 'a', sup(2.3, 18), 6), s.pommel(g, -70)]
register(diamond, atomic, orion, darkmatter, crimson, dragon, phoenix, aqua)
