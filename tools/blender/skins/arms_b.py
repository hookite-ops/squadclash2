# 황금 · 은하 · 오로라 · 핼러윈 · 플래티넘 · 다마스커스 · 흑요석: 형태로 말하는 세트들 (바탕 arm.py)
from arm import *
from arms_a import petals, bloom
def curve(f, y0, y1, n=22): return [(y, f(y)) for y in np.linspace(y0, y1, n)]
def under(f, y0, y1, zb, n=22): return curve(f, y0, y1, n) + [(y1, zb), (y0, zb)]
def over(f, y0, y1, zt, n=22): return curve(f, y0, y1, n) + [(y1, zt), (y0, zt)]
class gold(Arm):
    """황금: 아르데코 마천루. 앞으로 겹겹이 뻗는 화살촉 단이 한 층씩 올라서고, 앞덮개는 세로 골이 모여드는 기둥, 총구도 세 단. 검은 몸에 금"""
    prof = [(.50, 0), (.95, .18), (1, .50), (.90, .82), (.48, 1)]; rnd = 3.0; bv = .8
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .24, .92, .84), (.20, .09, 1, .98), (.7, .02, 1, 1), (1, .04, 1, 1))
        if part == 'fg': return B.rows((0, 0, 1, 1), (.45, .05, .98, .97), (1, .30, .78, .66))
        return Arm.rows(s, g, part, B)
    def steps(s, B, R, part, tips, k=.5, v=.5, lift=1.3, mats='ttt', top=True): # 화살촉 단: 뒤쪽이 가장 높음
        o = []
        for i, u in enumerate(tips): h = B.H * .62; o.append(s.pan(s.H(R, part, mats[i % len(mats)], 1.0 - lift * i), [(B.y0 - 9, B.zb - 9), (B.y0 - 9, B.zt + 9), (B.y0 + B.L * u - h * k, B.zt + 9), (B.y0 + B.L * u - h * k * .9, B.zb + B.H * .98), (B.y0 + B.L * u, B.zb + B.H * v), (B.y0 + B.L * u - h * k * .9, B.zb + B.H * .02), (B.y0 + B.L * u - h * k, B.zb - 9)], mats[i % len(mats)], .8, r=0, keep=False))
        return o
    def dress(s, g, part, B, R):
        b = max(.6, min(1.1, B.H / 62))
        if part in ('bk', 'rf', 'pm'): return [s.core(R, part), bevel(s.H(R, part), s.bv, 1, 26)]
        if part == 'rc': return [s.H(R, part, 'b', .4)] + s.steps(B, R, part, (.94, .76, .58, .40), mats='a')
        if part == 'cv': return [s.H(R, part, 'b', .4)] + s.steps(B, R, part, (.9, .6, .3), mats='a', lift=.8)
        H = s.H(R, part, 'b', .6); n = {'fg': 4, 'sh': 4, 'cn': 4, 'tw': 4, 'bx': 0, 'sl': 0}[part]
        if part == 'sl': return [H] + s.steps(B, R, part, (.92, .70, .48), mats='a', lift=.7)
        if part == 'bx': return [H] + [s.pan(s.H(R, part, 'a', -.9 * i), [B.p(-.1, 1.1), B.p(1.1, 1.1), B.p(1.1, .80 - .22 * i), B.p(.5, .60 - .22 * i), B.p(-.1, .80 - .22 * i)], 'a', .8, r=0, keep=False) for i in range(3)][::-1][:0] + [s.pan(s.H(R, part, 'a', -.8 * (2 - i)), [B.p(-.1, 1.1), B.p(1.1, 1.1), B.p(1.1, .46 + .20 * i), B.p(.5, .26 + .20 * i), B.p(-.1, .46 + .20 * i)], 'a', .8, r=0, keep=False) for i in range(3)]
        u0 = .05 if part != 'fg' else .34; cut(H, *s.gash([thick([B.p(u0, .24 + .17 * i), B.p(.86, .36 + .095 * i)], np.array([3.4, 2.0]) * b) for i in range(n)], B.hw * .62)); return [s.core(R, part, 3.4, 'a'), bevel(H, .6, 1, 26), s.pan(s.H(R, part, 'a', -.6), [B.p(.875, -.1), B.p(.915, .5), B.p(.875, 1.1), B.p(1.1, 1.1), B.p(1.1, -.1)], 'a', .8, r=0, keep=False)] + ([s.pan(s.H(R, part, 'a', -.2), [B.p(-.1, -.1), B.p(.10, -.1), B.p(.16, .5), B.p(.10, 1.1), B.p(-.1, 1.1)], 'a', .8, r=0, keep=False)] if part in ('fg',) else [])
    def tip(s, g, y0, y1, z, b, x=0): L = y1 - y0; return [lathe([(y0 - 4, 9 * b), (y0 - 1, 15 * b), (y0 + L * .26, 15 * b), (y0 + L * .30, 12.6 * b), (y0 + L * .56, 12.6 * b), (y0 + L * .60, 10.4 * b), (y1 - 3, 10.4 * b), (y1 - 1, 9.6 * b), (y1 - 1, 6 * b)], 'a', (x, z), 'y', 48)] + [ring(y0 + L * q, y0 + L * q + 2.4, z, r * b - 1, r * b + .25, 'b', 48, x) for q, r in ((.13, 15), (.43, 12.6), (.76, 10.4))]
    def stock(s, g): # 고전적인 곡선 + 어깨 쪽에 세 단
        n = Sx(g).vn; O = [(-.02, .94), (.16, .90, 16), (.34, .83, 26), (.60, .93, 24), (.99, .97, 3), (1.0, .04, 3), (.90, .0, 10), (.52, .28, 30), (.24, n - .12, 26), (.10, n - .02, 12), (-.02, n - .02)]; A = s.stk(g, O, 'b', w=(1, .82, .92, 1.0), prof=[(.5, 0), (1, .2), (1, .78), (.5, 1)]); o = [A]
        for i, u in enumerate((.58, .72, .86)): H = s.stk(g, O, 'a', w=tuple(q + .035 * (i + 1) for q in (1, .82, .92, 1.0)), prof=[(.5, 0), (1, .2), (1, .78), (.5, 1)]); S = Sx(g); o.append(pcut(H, [S.p(u + .06, -.3), S.p(u - .03, .5), S.p(u + .06, 1.3), S.p(1.2, 1.3), S.p(1.2, -.3)], *WIDE, 'x', 'a', .8, 0))
        return o + [s.pad(g, 1.008, .06, .95, w=.9)]
    def drum(s, g, y, z, R, hw): return [lathe([(-hw + 3, R * .97), (hw - 3, R * .97)], 'b', (y, z), 'x', 60)] + mir(*[lathe([(hw - 7 + 2.2 * i, R * (1 - .2 * i)), (hw - 4.4 + 2.2 * i, R * (1 - .2 * i)), (hw - 3.6 + 2.2 * i, R * (.98 - .2 * i)), (hw - 3.6 + 2.2 * i, .1)], 'a', (y, z), 'x', 60) for i in range(4)])
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, .2, .4, 'b', 1.0)] + [m.seg(t0 + L * u, t1 + 2, .6 + .8 * i, .8 + .8 * i, 'a', .8) for i, u in enumerate((.46, .64, .82))]
    def knife(s, g): return [blade([(20, 38), (48, 38), (56, 110), (62, 180), (61, 240), (46, 178), (32, 110)], 5.2, 'b', k=.12), blade([(26, 38), (43, 38), (50, 110), (57, 176), (59, 210), (50, 176), (38, 110)], 6.6, 'a', k=.30), blade([(29, 38), (40, 38), (45, 100), (50, 150), (42, 100)], 7.8, 'a', k=.4)] + [slab([(34 - w, 32 + 4.4 * i, 1), (34 + w, 32 + 4.4 * i, 1), (34 + w, 35.8 + 4.4 * i, 1), (34 - w, 35.8 + 4.4 * i, 1)], 9.6 - i * .8, 'a', .9, 0) for i, w in enumerate((50, 36, 24))] + [s.pommel(g, -70)]

class galaxy(Arm):
    """은하: 같은 중심을 도는 둥근 궤도. 가운데가 부푼 매끈한 몸에 동심원 단이 지고, 앞 총열은 점점 작아지는 고리들을 꿰뚫고 나감. 초승달 개머리판"""
    prof = [(.46, 0), (.90, .17), (1, .50), (.90, .83), (.46, 1)]; rnd = 7; bv = 1.0
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .28, .88, .72), (.22, .08, .99, .96), (.56, -.03, 1, 1.14), (1, .12, 1, .96))
        if part == 'fg': return B.rows((0, .04, .99, 1), (.40, .0, 1, 1), (.66, .10, .92, .90), (.74, .24, .82, .70))
        if part in ('tw', 'sh'): return B.rows((0, 0, 1, 1), (.5, .0, 1, 1.02), (1, .22, .94, .80))
        return Arm.rows(s, g, part, B)
    def orbit(s, B, R, part, c, rs, k=1.3, glow=1): # 가운데 원이 가장 높고 바깥으로 갈수록 한 단씩 낮아지는 동심원
        o = []; q = 0; c = B.p(*c); G = 2.0
        for i, r in enumerate(rs + (400,)):
            m = 'a' if i == 0 and part not in ('cn', 'fg', 'bx') else 'b'; H = s.H(R, part, m, 1.0 + k * (i - len(rs) + 1) * 1.0); o.append(bevel(isect(H, tubeh(-95, 95, r - G / 2, q + G / 2, 'a', c, 'x', 72, 0) if q else lathe([(-95, r - G / 2), (95, r - G / 2)], 'a', c, 'x', 72)), .8, 1, 26)); setmat(o[-1], m); q = r
        r = rs[glow]
        if part == 'sl': return o
        return o + [isect(s.H(R, part, 'g', 2.6), tubeh(-95, 95, r + 1.6, r - 1.6, 'g', c, 'x', 72, 0))]
    def dress(s, g, part, B, R):
        C = s.core(R, part, 4.0); b = B.H / 62
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part, 'b'), s.bv, 1, 26)]
        o = [C] + s.orbit(B, R, part, *{'rc': ((.56, .46), (15 * b, 30 * b, 50 * b)), 'fg': ((-.10, .5), (34, 62, 92)), 'sl': ((.44, .42), (9, 17, 30)), 'bx': ((.5, .46), (16, 30, 46)), 'cn': ((.0, .5), (26, 46, 70)), 'tw': ((.3, .5), (12, 22, 36)), 'sh': ((.2, .45), (14, 26, 40))}[part], k=.9 if part != 'sl' else .45)
        if part == 'fg': # 총열을 감싼 고리들
            y = B.y0 + B.L * .74; e = (g.bar[0] if g.bar else g.muz[0]) + (22 if g.bar else -14); e = max(e, B.y1 + 4) if g.id != 'hammer' else B.y1; n = 3; r0 = min(B.H * .44, 25); o += [tubeh(y + (e - y) * (i + .6) / n - 4, y + (e - y) * (i + .6) / n + 4, r, r - 6, 'a' if i == n - 1 else 'b', (0, g.Z), 'y', 52, 1.5) for i, r in enumerate(np.linspace(r0, 14.5, n))] + [limb([(0, y - 14, g.Z + q * (r0 - 4)), (0, (y + e) / 2, g.Z + q * 16), (0, e, g.Z + q * 10)], [3.4, 2.8, 2], [3, 2.6, 2], 'f', sup(2.4, 12), 5) for q in (-1, 1)]
        return o
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 9 * b, 'f', 32, x), xf(tubeh(-4.4 * b, 4.4 * b, 18 * b, 13.4 * b, 'a', (0, 0), 'y', 52, 1.5), Matrix.Translation((x, (y0 + y1) / 2 + 3, z)) @ Matrix.Rotation(-14 * D2R, 4, 'X')), xf(tubeh(-1.2, 1.2, 13.9 * b, 12.9 * b, 'g', (0, 0), 'y', 52, 0), Matrix.Translation((x, (y0 + y1) / 2 + 3, z)) @ Matrix.Rotation(-14 * D2R, 4, 'X'))] + [limb([(x, y0 - 4, z + q * 8 * b), (x, (y0 + y1) / 2, z + q * 13.4 * b), (x, y1 - 2, z + q * 8.6 * b)], [3.2 * b] * 3, [2 * b, 3.4 * b, 1.6 * b], 'f', sup(2.4, 12), 4) for q in (-1, 1)]
    def stock(s, g): # 초승달
        n = Sx(g).vn; c = lambda u0, v0, ru, rv, a0, a1, k: [(u0 + ru * math.cos(a * D2R), v0 + rv * math.sin(a * D2R)) for a in np.linspace(a0, a1, k)]; O = [(-.02, .93), (.14, .90)] + c(.58, .50, .44, .50, 118, -122, 26) + [(.16, n + .0), (-.02, n - .02)]; return [s.stk(g, O, 'b', [c(.50, .50, .30, .335, 0, 348, 30)], w=(1, .90, .88, .92), r=0, bv=1.6), s.pad(g, 1.014, .30, .70, w=.5, t=3.4)]
    def drum(s, g, y, z, R, hw): return [lathe([(-hw + 2, R * .97), (hw - 2, R * .97)], 'f', (y, z), 'x', 64)] + mir(*[tubeh(hw - 7 + i * 1.6, hw - 2.8 + i * 1.6, R * b_, R * a_, 'a' if i % 2 == 0 else 'b', (y, z), 'x', 64, .9) for i, (a_, b_) in enumerate(((.78, 1), (.50, .745), (.24, .465)))], tubeh(hw - 4, hw - 2.4, R * .50, R * .465, 'g', (y, z), 'x', 64, 0))
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, -.8, -.8, 'f', .6), m.seg(t0, t0 + L * .34, .8, 1, 'b', 1.6, r=4), m.seg(t0 + L * .34 + 2, t0 + L * .68, 1.3, 1.6, 'b', 1.6, r=4), m.seg(t0 + L * .68 + 2, t1 + 2, .8, 1, 'b', 2, r=4)]
    def knife(s, g): # 초승달 칼날, 고리 받침
        P = [(0, 32, 34), (0, 33, 86), (0, 42, 136), (0, 56, 184), (0, 70, 236)]; return [limb(P, [4.6, 4.4, 4, 3, .3], [13, 17, 17, 12, .6], 'a', [(0, -1), (.6, -.5), (1, 0), (.6, .5), (0, 1), (-.6, .5), (-1, 0), (-.6, -.5)], 6), limb([(0, 26, 44), (0, 27, 92), (0, 36, 140), (0, 50, 186)], [5, 4.9, 4.5, .4], [1.4, 1.8, 1.6, .2], 'g', sup(2, 8), 6), xf(tubeh(-3.6, 3.6, 25, 18, 'a', (0, 0), 'z', 48, 1.2), Matrix.Translation((0, 33, 38)) @ Matrix.Rotation(-10 * D2R, 4, 'X') @ Matrix.Diagonal((.56, 1.5, 1, 1))), s.pommel(g, -70)]

class aurora(Arm):
    """오로라: 몸통 전체를 가로지르는 물결. 세 겹의 띠가 S 자로 흐르며 몸을 감싸고, 총구에서 비틀리며 풀려 나감. 초록 → 보라"""
    prof = [(.50, 0), (.92, .18), (1, .50), (.92, .82), (.50, 1)]; rnd = 5; bv = .9; P_ = 245
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .26, .90, .76), (.24, .06, .99, 1.0), (.60, .04, 1, .98), (1, .0, 1, 1.02))
        if part == 'fg': return B.rows((0, 0, 1, 1), (.40, .03, .98, .98), (.72, .06, .96, .96), (1, .30, .78, .62))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.6)
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        H, zb, a = B.H, B.zb, .15; P = s.P_ * max(.55, min(1, B.H / 60)); f = lambda v, ph, k=0: lambda y: zb + H * (v + a * math.sin(2 * math.pi * y / P + ph)) + k; f1, f2 = (.34, .4), (.68, 1.5); y0, y1 = B.y0 - 9, B.y1 + 9; G = 2.3 * max(.6, min(1, H / 62)); n = 26
        o = [C, s.pan(s.H(R, part), over(f(*f2, G / 2), y0, y1, B.zt + 9, n), 'a', s.bv, r=0, keep=False), s.pan(s.H(R, part), under(f(*f1, -G / 2), y0, y1, B.zb - 9, n), 'a', s.bv, r=0, keep=False), s.pan(s.H(R, part, 'b', 1.6), curve(f(*f1, G / 2), y0, y1, n) + curve(f(*f2, -G / 2), y0, y1, n)[::-1], 'b', .8, r=0, keep=False)]
        return o + [s.pan(s.H(R, part, 'g', 2.8), curve(f(*f1, -G * .8), y0 + 11, y1 - 11, n) + curve(f(*f1, G * .8), y0 + 11, y1 - 11, n)[::-1], 'g', 0, r=0, keep=False)]
    def tip(s, g, y0, y1, z, b, x=0):
        o = [cyl(y0 - 2, y1 - 1, z, 8.6 * b, 'f', 30, x)]; Y0, L = y0 - 24, y1 - y0 + 34
        for i in range(3):
            a0 = 2 * math.pi * i / 3; P = [(x + r * b * math.cos(a0 + t), Y0 + L * u, z + r * b * math.sin(a0 + t)) for u, r, t in ((0, 8.4, 0), (.3, 12, .7), (.65, 14.6, 1.5), (1, 16, 2.2))]; Q = catmull(P, 7); R = []
            for j, q in enumerate(Q): u = j / (len(Q) - 1); c = np.array([q[0] - x, 0, q[2] - z]); c /= np.linalg.norm(c); t = np.cross([0, 1, 0], c); w = 9.4 * b * math.sin(math.pi * min(1, .18 + u * .8)) ** .7 * (1 if u < .9 else .55); h = 1.5 * b; q = np.array(q); R.append([tuple(q + t * k * w + c * (e - .10 * k * k * w)) for k, e in ((-1, 0), (-.5, h), (0, h * 1.2), (.5, h), (1, 0), (.5, -h * .5), (0, -h * .6), (-.5, -h * .5))])
            o.append(loft(R, 'a', 'fin'))
        return o
    def stock(s, g): # S 자로 흘러내리는 두 줄기
        S = Sx(g); n = S.vn; hw = S.hw; L = lambda P, w, h, m: limb([(0, *S.p(*q)) for q in P], [hw * q for q in w], [S.H * q for q in h], m, sup(2.6, 24), 8); return [L(((-.04, .75), (.18, .70), (.44, .84), (.74, .95), (1.0, .86)), (1, .94, .84, .84, .7), (.18, .155, .10, .09, .07), 'a'), L(((-.03, n + .0), (.22, n - .07), (.46, n + .0), (.70, .34), (.86, .08), (1.0, .05)), (.9, .8, .7, .66, .66, .6), (.08, .085, .07, .065, .07, .06), 'a'), L(((1.0, .90), (.955, .66), (1.0, .36), (.985, .02)), (.74, .7, .7, .62), (.06, .07, .07, .05), 'b')]
    def drum(s, g, y, z, R, hw):
        D = lathe([(-hw, R * .88), (-hw + 6, R), (hw - 6, R), (hw, R * .88)], 'a', (y, z), 'x', 64); sp = [thick([(y + R * u, z + R * (.34 * math.sin(u * 3.0) + k)) for u in np.linspace(-.80, .80, 20)], 4.2) for k in (-.30, .30)]; cut(D, *s.gash(sp, hw - 6)); return [lathe([(-hw + 3, R * .9), (hw - 3, R * .9)], 'f', (y, z), 'x', 48), bevel(D, .9, 1, 28)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1, .9, 1.1, 'a', 1.8, r=3.4); W = lambda c, w: prism(thick([m.p(t0 + L * (c + .10 * math.sin(k * 2.6)), k * m.d * .62) for k in np.linspace(-1, 1, 12)], w), *WIDE, 'k', 'x'); cut(o, W(.34, 2.8), W(.62, 2.8)); return [m.seg(t0 + 1, t1 - 1, -1, -1, 'f', .6), bevel(o, .8, 1, 26)]
    def knife(s, g): # 물결치는 날
        q = [(0, 33, 32), (0, 42, 74), (0, 30, 118), (0, 46, 162), (0, 48, 196), (0, 62, 238)]; D = [(0, -1), (.6, -.5), (1, 0), (.6, .5), (0, 1), (-.6, .5), (-1, 0), (-.6, -.5)]; return [limb(q, [4.6, 4.4, 4.2, 3.6, 2.8, .3], [15, 16, 15, 13, 9, .5], 'a', D, 7), limb([(0, a + 2, b) for _, a, b in q[:5]], [5.0, 4.8, 4.6, 4.0, .4], [1.5, 1.8, 1.7, 1.4, .2], 'g', sup(2, 8), 7), limb([(0, -18, 32), (0, 6, 42), (0, 34, 36), (0, 62, 30), (0, 86, 44)], [3, 7.6, 10.4, 7.6, 3], [2, 5, 7, 5, 2], 'b', sup(2.3, 18), 6), s.pommel(g, -70)]

class halloween(Arm):
    """핼러윈: 박쥐 날개. 등뼈에서 드리운 날개막처럼 아랫단이 오목오목하게 패이고, 앞덮개는 삐죽하게 씩 웃는 틈에서 주황빛이 새어 나옴"""
    prof = [(.44, 0), (1, .28), (.94, .70), (.40, 1)]; rnd = 1.4; bv = .9
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .20, .88, .82), (.16, .06, 1, .98), (.66, .0, 1, 1.06), (1, .02, 1, 1.02))
        if part == 'fg': return B.rows((0, .02, 1, 1), (.56, .04, .97, .98), (1, .30, .80, .60))
        return Arm.rows(s, g, part, B)
    def bat(s, y0, y1, za, zc, n, k=.0): # 오목한 호 n 개, 뾰족한 끝은 zc, 호 꼭대기는 za
        P = []; E = np.linspace(y0, y1, n + 1)
        for a, b in zip(E, E[1:]): P += [(a + (b - a) * t, zc + (za - zc) * math.sin(math.pi * t) ** .75) for t in np.linspace(0, 1, 9)[:-1]]
        return P + [(y1, zc)]
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.2); y0, y1 = B.y0 - 9, B.y1 + 9
        if part in ('bk', 'rf', 'pm'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        n, za, zc = {'rc': (4, .46, .20), 'fg': (4, .40, .16), 'sl': (4, .62, .30), 'bx': (3, .70, .40), 'cn': (5, .46, .14), 'cv': (4, .5, .2), 'tw': (3, .46, .16), 'sh': (3, .44, .14)}[part]; W = s.pan(s.H(R, part), s.bat(y0, y1, B.zb + B.H * za, B.zb + B.H * zc, n) + [(y1, B.zt + 9), (y0, B.zt + 9)], 'a', s.bv, r=0, keep=False); o = [C, W]
        if part in ('fg', 'sh', 'tw'): # 씩 웃는 틈
            u0, u1, v, h = {'fg': (.50, .93, .60, .15), 'bx': (.14, .86, .78, .09)}.get(part, (.30, .92, .66, .12)); m = 5; U = np.linspace(u0, u1, 2 * m + 1); c = lambda u: v - .10 * math.sin(math.pi * (u - u0) / (u1 - u0)) + .05; top = [B.p(u, c(u) + (h * .55 if i % 2 else .01) * (.45 + .55 * math.sin(math.pi * (i + .5) / (2 * m + 1)))) for i, u in enumerate(U)]; bot = [B.p(u, c(u) - (.01 if i % 2 else h * .55) * (.45 + .55 * math.sin(math.pi * (i + .5) / (2 * m + 1))) - .012) for i, u in enumerate(U)]; G = top + bot[::-1]; cut(W, *s.gash([G], B.hw * .55)); o.append(s.pan(s.H(R, part, 'g', 3.0), [B.p(u0 + .02, v - .16), B.p(u1 - .02, v - .16), B.p(u1 - .02, v + .16), B.p(u0 + .02, v + .16)], 'g', 0, r=0, keep=False))
        return o
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 8.8 * b, 'f', 30, x), cyl(y0 + 2, y0 + 12, z, 10.4 * b, 'g', 30, x)] + bloom(y0 - 4, z, 10.4 * b, (y1 - y0) * .96, 'a', .9, x, 6, 0, 90, .92)
    def stock(s, g): # 접힌 날개: 위 뼈대에서 막이 드리움
        S = Sx(g); n = S.vn; hw = S.hw; w = lambda a, b, k, m=9: [S.p(a[0] + (b[0] - a[0]) * t + k[0] * math.sin(math.pi * t), a[1] + (b[1] - a[1]) * t + k[1] * math.sin(math.pi * t)) for t in np.linspace(0, 1, m)]; T = [(-.02, .97), (.42, 1.0), (1.0, .96)]; A, B_, C_, D_ = (1.0, .96), (.97, .02), (.66, .10), (.34, n - .16); P = [S.p(-.02, .97), S.p(.42, 1.0)] + w(A, B_, (-.07, 0)) + w(B_, C_, (.0, .16))[1:] + w(C_, D_, (.0, .13))[1:] + w(D_, (-.02, n - .05), (.0, .07))[1:]
        H = s.fl([(S.p(u, 0)[0], S.zb - 9, S.zt + 2, hw * k) for u, k in ((1.02, .62), (.5, .72), (-.03, 1.0))], 'a', prof=[(.5, 0), (.62, .4), (1, .84), (.5, 1)]); sp = [limb([(0, *S.p(.10, .84)), (0, *S.p(a, .80)), (0, *S.p(u, v))], [hw * .95, hw * .84, hw * .4], [5.5, 4.4, 2], 'f', sup(2.4, 12), 6) for a, u, v in ((.66, .965, .05), (.44, .665, .12), (.22, .35, n - .13))]
        return [pcut(H, P, *WIDE, 'x', 'a', .9, 0), *sp, s.pad(g, .985, .40, .93, w=.55, t=4)]
    def magbody(s, g, m, t0, t1): # 아랫단이 오목한 겉옷
        L = t1 - t0; o = m.seg(t0, t1, .9, 1.1, 'a', 1.6); P = [m.p(t0 + L * (.62 - .16 * abs(math.sin(k * math.pi * 1.5))), (k - .5) * m.d * 1.3) for k in np.linspace(0, 1, 19)]; cut(o, prism(thick(P, 3), *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - 1, -1, -1, 'f', .6), bevel(o, .8, 1, 26)]
    def knife(s, g): # 날개 끝처럼 오목하게 패인 칼등
        P = [(16, 38), (52, 38), (64, 110), (72, 180), (62, 242)] + [(62 + (44 - 62) * t - 9 * 0 + 8 * math.sin(math.pi * t), 242 + (176 - 242) * t) for t in np.linspace(0, 1, 7)[1:]] + [(44 + (30 - 44) * t + 8 * math.sin(math.pi * t), 176 + (116 - 176) * t) for t in np.linspace(0, 1, 7)[1:]] + [(30 + (16 - 30) * t + 7 * math.sin(math.pi * t), 116 + (64 - 116) * t) for t in np.linspace(0, 1, 7)[1:]]; return [blade(P, 6, 'a', k=.14), limb([(0, 40, 44), (0, 50, 110), (0, 60, 176), (0, 62, 220)], [3.8, 4.4, 3.4, .3], [3, 3, 2.2, .3], 'g', sup(2, 8), 6)] + [slab([(y, z) for y, z in s.bat(-20, 88, 40, 30, 4)] + [(88, 46), (34, 50), (-20, 46)], 9, 'f', 1.6, 0), s.pommel(g, -70)]

class platinum(Arm):
    """플래티넘: 매끈한 은백색 날개 두 장. 뒤에서 앞으로 길게 흐르는 사선 하나로 위아래가 갈라지고, 총구 쪽에서 제비꼬리처럼 두 갈래로 뻗음"""
    prof = [(.40, 0), (.90, .20), (1, .52), (.84, .84), (.42, 1)]; rnd = 5; bv = 1.0
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .32, .93, .76), (.24, .10, 1, .96), (.70, .0, 1, 1.03), (1, .03, 1, 1))
        if part == 'fg': return B.rows((0, .0, 1, 1), (.50, .05, 1, .97), (1, .30, .92, .66))
        return Arm.rows(s, g, part, B)
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.4); G = 2.6 * max(.6, min(1, B.H / 62)); y0, y1 = B.y0 - 9, B.y1 + 9
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 26)]
        a, b = {'rc': (.86, .30), 'fg': (.30, .62), 'sl': (.24, .64), 'bx': (.80, .36), 'cn': (.72, .28), 'tw': (.30, .66), 'sh': (.30, .62)}[part]; e = lambda u: u * u * (3 - 2 * u); f = lambda k: lambda y: B.zb + B.H * (a + (b - a) * e(min(1, max(0, (y - B.y0) / B.L)))) + k
        o = [C, s.pan(s.H(R, part), over(f(G / 2), y0, y1, B.zt + 9), 'a', s.bv, r=0, keep=False), s.pan(s.H(R, part, 'b' if part in ('rc', 'fg', 'tw', 'sh') else 'a', .8), under(f(-G / 2), y0, y1, B.zb - 9), 'b' if part in ('rc', 'fg', 'tw', 'sh') else 'a', s.bv, r=0, keep=False)]
        if part in ('rc', 'sl', 'cn', 'bx'): o.append(s.pan(s.H(R, part, 'g', 2.8), curve(f(-G * .8), y0 + 11, y1 - 11) + curve(f(G * .8), y0 + 11, y1 - 11)[::-1], 'g', 0, r=0, keep=False))
        if part == 'fg' and g.bar and g.id != 'hammer': # 총열 위아래로 뻗은 두 갈래
            e1 = g.bar[1] + 6; y = B.y1 - 30; z = g.Z; o += [limb([(0, y, z + 17), (0, y + (e1 - y) * .5, z + 17.5), (0, e1, z + 11.5)], [B.hw * .58, 7, .6], [7, 5.2, .6], 'a', sup(2.3, 18), 7), limb([(0, y, z - 15), (0, y + (e1 - y) * .36, z - 16.5), (0, y + (e1 - y) * .72, z - 11.5)], [B.hw * .56, 6.6, .6], [7, 5, .6], 'b', sup(2.3, 18), 7)]
        return o
    def tip(s, g, y0, y1, z, b, x=0):
        L = y1 - y0; return [lathe([(y0 - 4, 9 * b), (y0 + 3, 12.4 * b), (y0 + L * .5, 11.6 * b), (y1 - 2, 9.4 * b), (y1 - 1, 7 * b)], 'a', (x, z), 'y', 44), ring(y0 + L * .5 - 1.3, y0 + L * .5 + 1.3, z, 10.6 * b, 11.8 * b, 'g', 44, x, .2)]
    def stock(s, g): n = Sx(g).vn; return [s.stk(g, [(-.02, .95), (.50, .97, 30), (1.03, 1.0, 3), (1.0, .82, 10), (.97, .06, 4), (.90, .02, 6), (.56, .44, 24), (.22, n + .02, 20), (-.02, n - .02)], 'a', [[(.44, .74, 14), (.90, .84, 7), (.885, .24, 7), (.62, .56, 18)]], w=(.9, .8, .86, 1.0)), s.pad(g, .995, .08, .82, w=.5, t=3.6)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1, .9, 1.1, 'a', 1.8, r=3.6); cut(o, prism(thick([m.p(t0 + L * .16, -m.d), m.p(t0 + L * .70, m.d)], 2.4), *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - 1, -1, -1, 'f', .6), bevel(o, .9, 1, 26)]
    def knife(s, g): D = [(0, -1), (.55, -.6), (1, .05), (.5, .6), (0, 1), (-.5, .6), (-1, .05), (-.55, -.6)]; return [limb([(0, 30, 34), (0, 36, 90), (0, 48, 150), (0, 62, 242)], [4.8, 4.4, 3.6, .3], [14, 16, 14, .5], 'a', D, 8), limb([(0, 42, 38), (0, 51, 90), (0, 60, 130)], [3.8, 3.4, .3], [2.4, 2.6, .3], 'b', sup(2, 8), 6), limb([(0, 20, 42), (0, 30, 96), (0, 44, 152), (0, 54, 190)], [5.1, 4.9, 4.0, .3], [1.2, 1.3, 1.1, .2], 'g', sup(2, 8), 6), limb([(0, -16, 34), (0, 8, 36), (0, 34, 36), (0, 60, 38), (0, 92, 52)], [3, 7, 10.4, 7.4, 1], [2, 4.6, 6.6, 4.6, 1], 'a', sup(2.3, 18), 6), s.pommel(g, -70)]

class damascus(Arm):
    """다마스커스: 일본도와 갑옷. 뒤로 갈수록 한 장씩 올라타는 미늘판, 아래가 날처럼 선 앞덮개, 칼끝처럼 비스듬히 잘린 총구, 휘어 내려가는 손잡이형 개머리판"""
    prof = [(.34, 0), (1, .36), (.96, .70), (.44, 1)]; rnd = 1.6; bv = .9
    SEC = {**Arm.SEC, 'fg': [(.05, 0), (.98, .30), (1, .68), (.42, 1)], 'sh': [(.05, 0), (.98, .34), (1, .68), (.42, 1)], 'cn': [(.06, -.12), (.84, .26), (.92, .66), (.24, 1.04)]}
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .22, .95, .90), (.2, .07, 1, 1.0), (.6, .02, 1, 1.0), (1, .02, 1, .99))
        if part == 'fg': return B.rows((0, -.04, 1, 1), (.60, -.04, 1, .96), (1, .05, .97, .74))
        if part == 'sh': return B.rows((0, -.02, 1, 1), (1, .10, 1, .80))
        return Arm.rows(s, g, part, B)
    def lame(s, B, R, part, us, lift=1.15, d0=1.2, k=12, mat='a'): # 미늘: 뒤쪽이 가장 높은 단, 앞 가장자리는 휘어 있음
        o = []
        for i, u in enumerate((1.3,) + us): x = B.y0 + B.L * u; kk = k * B.H / 62; E = [(x + kk * (1.2 * (v - .5) + 1.5 * (.25 - (v - .5) ** 2) * 2 - .6), B.zb + B.H * v) for v in np.linspace(-.3, 1.3, 13)]; o.append(s.pan(s.H(R, part, mat, d0 - lift * i), [(B.y0 - 20, B.zb - B.H * .3), *E, (B.y0 - 20, B.zt + B.H * .3)], mat, .9, r=0, keep=False))
        return o
    def dress(s, g, part, B, R):
        if part in ('bk', 'rf', 'pm'): return [s.core(R, part), bevel(s.H(R, part), s.bv, 1, 26)]
        if part == 'rc': return s.lame(B, R, part, (.80, .58, .36))
        if part == 'cv': return s.lame(B, R, part, (.66, .33), .8)
        if part == 'sl': return s.lame(B, R, part, (.74, .52, .30), .6, .6, 8)
        if part == 'bx': return [s.H(R, part, 'a', .4)] + [s.pan(s.H(R, part, 'a', .2 - 1.0 * i), [B.p(-.1, 1.1), B.p(-.1, .26 + .24 * i), B.p(.5, .20 + .24 * i), B.p(1.1, .26 + .24 * i), B.p(1.1, 1.1)], 'a', .9, r=0, keep=False) for i in range(3)]
        H = s.H(R, part); e = {'fg': .97, 'sh': .96, 'cn': .98}.get(part, 1.0)
        if part == 'tw': return s.lame(B, R, part, (.66, .33), .9)
        x = B.y0 + B.L * e; k = B.H * (.55 if part != 'cn' else .9); H = pcut(H, [(B.y0 - 9, B.zb - 30), (x - k, B.zb - 30), (x - k * .9, B.zb - B.H * .12), (x - k * .18, B.zb + B.H * .55), (x, B.zt + 9), (B.y0 - 9, B.zt + 9)], *WIDE, 'x', 'a', .9, 0); ed = s.pan(s.H(R, part, 't', -.25), [(B.y0 + B.L * .03, B.zb - 30), (B.y0 + B.L * .03, B.zb + B.H * .10), *[(B.y0 + B.L * u, B.zb + B.H * (.13 + .018 * math.sin(u * 40))) for u in np.linspace(.06, .9, 20)], (x - k * .18, B.zb + B.H * .42), (x - k * .9, B.zb - B.H * .12), (x - k, B.zb - 30)], 't', 0, r=0, keep=False) # 물결진 날 무늬는 날 쪽에만
        return [s.core([(r[0] - (k * .6 if i == len(R) - 1 else 0), *r[1:]) for i, r in enumerate(sorted(R, key=lambda q: q[0]))], part, 3.0), H, ed]
    def tip(s, g, y0, y1, z, b, x=0): H = s.fl([(y0 - 2, z - 15 * b, z + 13 * b, 11.5 * b), (y1 - 1, z - 14 * b, z + 13 * b, 11 * b)], 'a', prof=[(.08, 0), (.9, .3), (1, .68), (.4, 1)]); return [cyl(y0 - 2, y1 - 1, z, 8.6 * b, 'f', 30, x), pcut(H, [(y0 - 9, z - 30), (y0 + 4, z - 30), (y0 + 8, z - 16 * b), (y1 - 6, z + 2 * b), (y1, z + 30), (y0 - 9, z + 30)], *WIDE, 'x', 'a', .8, 0), ring(y0 - 7, y0 - 3, z, 8 * b, 14.4 * b, 'b', 6, x)]
    def stock(s, g): # 칼자루처럼 휘어 내려감 + 겹판 세 장
        S = Sx(g); n = S.vn; hw = S.hw; P = [(0, *S.p(u, v)) for u, v in ((-.04, .76), (.24, .74), (.55, .62), (.84, .42), (1.0, .26))]; f = lambda d, mat: limb(P, [hw * q + d for q in (1, .92, .88, .9, .94)], [S.H * q + d for q in (.19, .175, .19, .225, .27)], mat, [(0, -1), (.9, -.5), (1, .3), (.5, 1), (-.5, 1), (-1, .3), (-.9, -.5)], 7, sm=True); o = [f(0, 'a')]
        for i, u in enumerate((.40, .60, .80)): o.append(pcut(f(1.0 + 1.0 * i, 'a'), [S.p(u + .07, -.5), S.p(u - .02, .5), S.p(u - .07, 1.5), S.p(1.2, 1.5), S.p(1.2, -.5)], *WIDE, 'x', 'a', .9, 0))
        return o + [limb([(0, *S.p(1.0, .52)), (0, *S.p(1.018, .26)), (0, *S.p(1.0, .0))], [hw * .8] * 3, [3.4, 5.4, 3.4], 'r', sup(3, 14), 4)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; return [m.seg(t0, t1, .1, .2, 'a', 1.0)] + [m.seg(t0 - 3, t0 + L * u, .8 * (i + 1), .9 * (i + 1), 'a', .9) for i, u in enumerate((.72, .46, .20))]
    def knife(s, g): # 짧은 칼: 물결 날
        q = [(0, 32, 32), (0, 34, 90), (0, 42, 150), (0, 52, 200), (0, 64, 240)]; f = lambda d, w, h, m, o=0: limb([(0, a + o, b) for _, a, b in q], [x + d for x in w], h, m, [(0, -1), (.8, -.2), (1, .55), (.5, 1), (-.5, 1), (-1, .55), (-.8, -.2)], 7); return [xf(limb([(0, a, b) for _, a, b in q], [4.4, 4.2, 3.8, 3.0, .3], [14, 14, 13.4, 11, .5], 'a', [(0, 1), (.8, .2), (1, -.55), (.5, -1), (-.5, -1), (-1, -.55), (-.8, .2)], 7), Matrix()), lathe([(33, 6), (33, 27), (34.4, 28.4), (37.4, 28.4), (38.8, 27), (38.8, 6)], 'b', (0, 34), 'z', 40), s.pommel(g, -70)]

class obsidian(Arm):
    """흑요석: 깨진 유리처럼 날카로운 낫. 몸선이 그대로 길게 자라나 앞에서는 총구 아래로 휘는 낫날, 뒤에서는 갈고리 개머리판이 됨"""
    prof = [(.26, 0), (1, .42), (.84, .74), (.32, 1)]; rnd = .9; flat_ = 14; bv = .7
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .30, .96, .80), (.20, .08, 1, .98), (.62, .0, 1, 1.08), (1, .05, 1, 1.0))
        if part == 'fg': return B.rows((0, .0, 1, 1), (.50, .05, .98, .96), (1, .34, .80, .58))
        return Arm.rows(s, g, part, B)
    def hook(s, P, w, mat='a', ed=.30, gl=True): # 휜 칼날: P = [(y, z, 너비)], 안쪽 가장자리에 빛
        o = [limb([(0, a, b) for a, b, _ in P], [w * q for q in np.interp(np.linspace(0, 1, len(P)), [0, .6, 1], [1, .7, .05])], [h / 2 for *_, h in P], mat, [(0, -1), (1, .15), (.6, 1), (-.6, 1), (-1, .15)], 8)]
        return o
    def dress(s, g, part, B, R):
        C = s.core(R, part, 3.4); G = 2.4 * max(.6, min(1, B.H / 62)); y0, y1 = B.y0 - 9, B.y1 + 9
        if part in ('bk', 'rf', 'pm', 'cv'): return [C, bevel(s.H(R, part), s.bv, 1, 20)]
        v0, v1 = {'rc': (.16, .66), 'fg': (.66, .40), 'sl': (.26, .66), 'bx': (.30, .70), 'cn': (.28, .74), 'tw': (.62, .34), 'sh': (.62, .36)}[part]; f = lambda k: lambda y: B.zb + B.H * (v0 + (v1 - v0) * min(1, max(0, (y - B.y0) / B.L)) ** 1.6) + k; o = [C, s.pan(s.H(R, part), over(f(G / 2), y0, y1, B.zt + 9), 'a', s.bv, r=0, keep=False), s.pan(s.H(R, part, 'b', .6), under(f(-G / 2), y0, y1, B.zb - 9), 'b', s.bv, r=0, keep=False), s.pan(s.H(R, part, 'g', 2.8), curve(f(-G * .8), y0 + 11, y1 - 11) + curve(f(G * .8), y0 + 11, y1 - 11)[::-1], 'g', 0, r=0, keep=False)]
        if part == 'fg' and g.hand: e = (g.muz or g.bar)[1] if g.id != 'hail' else g.muz[1]; y = B.y1 - 70; z = B.zb; L = min(e - y - 6, 230); o += s.hook([(y - 26, z + 16, 20), (y + L * .20, z + 5, 27), (y + L * .50, z - 8, 24), (y + L * .78, z - 10, 15), (y + L, z + 4, .8)], 7.5)
        return o
    def crest(s, g):
        Arm.crest(s, g)
        if g.id == 'wasp': y1 = g.muz[1]; add(s.hook([(150, 40, 16), (196, 34, 24), (236, 24, 20), (268, 24, 12), (y1 + 8, 37, .8)], 7))
        if g.kind == 'punk':
            with Part('barrels', 'body'): add(s.hook([(120, 42, 14), (168, 34, 20), (214, 26, 17), (250, 27, 10), (276, 37, .8)], 7))
    def tip(s, g, y0, y1, z, b, x=0): L = y1 - y0; return [cyl(y0 - 2, y1 - 1, z, 8.8 * b, 'f', 28, x)] + [limb([(x + math.cos(a * D2R) * r0 * b, y0 - 10 + (L + 16) * u * k, z + math.sin(a * D2R) * r0 * b) for u, r0 in ((0, 8), (.35, 13), (.75, 13.4), (1, 9))], [6.4 * b, 7 * b, 4 * b, .4], [3 * b, 4 * b, 2.6 * b, .4], 'a', DIA, 5, (-math.sin(a * D2R), 0, math.cos(a * D2R))) for a, k in ((90, 1.0), (210, .82), (330, .82))]
    def stock(s, g): # 갈고리
        n = Sx(g).vn; return [s.stk(g, [(-.02, .95), (.40, .93, 30), (1.0, 1.06), (1.02, .60, 30), (.95, .18, 20), (.58, -.12), (.80, .22, 16), (.80, .50, 16), (.62, .62, 20), (.30, n + .02, 20), (-.02, n - .02)], 'a', w=(1, .86, .84, .9), prof=[(.34, 0), (1, .30), (.9, .78), (.34, 1)], bv=.8), s.pad(g, 1.0, .30, .92, w=.5, t=4)]
    def magbody(s, g, m, t0, t1): L = t1 - t0; o = m.seg(t0, t1 + 4, .9, 1.1, 'a', 2, r=1.2); cut(o, prism(thick([m.p(t0 + L * .20, -m.d), m.p(t0 + L * .66, m.d)], 2.6), *WIDE, 'k', 'x'), prism([m.p(t1 - L * .16, -m.d), m.p(t1 + 5, m.d), m.p(t1 + 30, m.d), m.p(t1 + 30, -m.d)], *WIDE, 'k', 'x')); return [m.seg(t0 + 1, t1 - L * .22, -1, -1, 'f', .6), bevel(o, .8, 1, 20)]
    def knife(s, g): return [limb([(0, 30, 34), (0, 24, 84), (0, 30, 138), (0, 50, 188), (0, 84, 226)], [5, 4.8, 4.2, 3, .2], [13, 17, 18, 13, .5], 'a', [(0, 1), (1, -.1), (.5, -1), (-.5, -1), (-1, -.1)], 8), limb([(0, 37, 42), (0, 33, 88), (0, 41, 136), (0, 60, 180)], [3.4, 3.6, 3, .2], [1.8, 2.2, 2, .2], 'g', DIA, 6), limb([(0, -20, 52), (0, 2, 38), (0, 34, 34), (0, 66, 32), (0, 90, 20)], [1, 7.6, 10.4, 7.6, 1], [1, 5.4, 7.4, 5.4, 1], 'b', DIA, 5), s.pommel(g, -70)]
register(gold, galaxy, aurora, halloween, platinum, damascus, obsidian)
