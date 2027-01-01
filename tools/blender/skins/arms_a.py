# 맹호 · 벚꽃 …: 형태로 말하는 세트들 (바탕 arm.py)
from arm import *
class tiger(Arm):
    """맹호: 웅크린 어깨가 불거지고 허리가 잘록한 몸선, 발톱이 긁고 간 듯 비스듬히 갈라진 장갑(= 줄무늬), 송곳니처럼 벌어진 총구, 흰 배"""
    prof = [(.42, 0), (.86, .15), (1, .50), (.84, .84), (.50, 1)]; rnd = 3.0
    def rows(s, g, part, B):
        if part == 'rc': return B.rows((0, .26, .92, .82), (.14, .09, .99, .96), (.40, .15, 1, .90), (.74, -.03, 1, 1.13), (1, .05, 1, 1.02))
        if part == 'fg': return B.rows((0, 0, 1, 1), (.30, .03, 1, .97), (.72, .02, .99, 1), (1, .24, .82, .70))
        return Arm.rows(s, g, part, B)
    def claws(s, y, z0, z1, n=3, p=17, w=8.5, sl=34, k=.86): # 나란한 발톱 자국: 뒤로 갈수록 짧아짐
        o = []
        for i in range(n): t = k ** i; zm = (z0 + z1) / 2 + 2 * i; h = (z1 - z0) / 2 * t; o.append(lens2((y - p * i - sl * t / 2, zm - h), (y - p * i + sl * t / 2, zm + h), w * t ** .5, -5 * t, sh=.56))
        return o
    def dress(s, g, part, B, R):
        H = s.H(R, part); b = B.H / 62; C = s.core(R, part)
        if part in ('bk', 'rf', 'cv', 'pm'): return [C, bevel(H, s.bv, 1, 26)]
        if part == 'sl': cut(H, *s.gash(s.claws(B.y1 - 34, B.zb + 3, B.zt - 3, 3, 15, 7, 16), B.hw * .55)); return [C, bevel(H, .9, 1, 26)]
        if part == 'bx': cut(H, *s.gash([lens2(B.p(.16 + .2 * i, .16 + .04 * i), B.p(.50 + .2 * i, .84 - .02 * i), 12, -6) for i in range(3)], B.hw * .7)); return [C, bevel(H, 1.1, 1, 26)]
        if part == 'cn': cut(H, *s.gash(s.claws(B.y1 - 34, B.zb + 2, B.zt - 2, 3, 22, 9, 30), B.hw * .5)); return [C, bevel(H, 1, 1, 26)]
        e = .30 if part == 'rc' else .34; q = dict(rc=[(-.05, -.3), (-.05, .42), (.24, .27), (.52, e), (.74, e + .08), (1.05, e + .04), (1.05, -.3)], fg=[(-.05, -.3), (-.05, e), (.70, e), (.80, -.3)], tw=[(-.05, -.3), (-.05, e), (.52, e), (.64, -.3)], sh=[(-.05, -.3), (-.05, e), (.5, e), (.62, -.3)])[part]
        cut(H, *s.gash(s.claws(B.y1 - (24 if part == 'rc' else 36) * b, B.zb + B.H * .30, B.zt - 3, 3, 24 * b, 12.5 * b, 38 * b), B.hw * .48), prism(B.P(*q), *WIDE, 'k', 'x')); W = dict(rc=[(.50, -.2), (.555, e - .045, 3), (.74, e + .03, 4), (.99, e), (.99, -.2)], fg=[(.01, -.2), (.01, e - .05), (.685, e - .05, 3), (.77, -.2)], tw=[(.01, -.2), (.01, e - .07), (.50, e - .07, 3), (.60, -.2)], sh=[(.01, -.2), (.01, e - .06), (.48, e - .06, 3), (.58, -.2)])[part]
        return [C, bevel(H, s.bv, 1, 26), s.pan(s.H(R, part, 'c', .9), B.P(*W), 'c', 1.2, keep=False)]
    def tip(s, g, y0, y1, z, b, x=0): # 총열을 물고 앞으로 뻗은 송곳니 한 쌍
        r = 12 * b; L = max(y1 - y0 + 4, 44); y = y0 + 8; o = [cyl(y0 - 2, y1 - 1, z, 8.8 * b, 'f', 32, x), lathe([(y - 26, 9 * b), (y - 20, 14.8 * b), (y - 2, 15.4 * b), (y + 5, 9.4 * b)], 'a', (x, z), 'y', 32), lathe([(y - 31, 9 * b), (y - 30, 13 * b), (y - 25, 13 * b), (y - 24, 9 * b)], 'f', (x, z), 'y', 32)]
        for k in (1, -1): o.append(limb([(x, y - 20, z + k * r * .8), (x, y + L * .12, z + k * r * 1.5), (x, y + L * .56, z + k * r * 1.55), (x, y + L, z + k * r * .78)], [r * .62, r * .74, r * .46, .5], [r * .3, r * .54, r * .38, .5], 'c', sup(2.3, 16), 6))
        return o
    def stock(s, g): # 잔뜩 힘을 모은 뒷다리
        n = Sx(g).vn; A = s.stk(g, [(-.02, .95), (.20, .90, 12), (.52, .99, 22), (.96, .98, 8), (.99, .75, 12), (.80, .73, 20), (.60, n + .08, 24), (.36, n + .03, 20), (-.02, n - .04)], 'a', w=(1.05, .92, .96, .86)); S = Sx(g); cut(A, *s.gash([lens2(S.p(.24, n + .06), S.p(.05, .90), 10, -3), lens2(S.p(.40, n + .11), S.p(.22, .91), 9, -3)], S.hw * .4))
        return [A, s.stk(g, [(.34, n + .01, 8), (.60, n + .04, 20), (.79, .70, 16), (.99, .71, 6), (.985, .10, 12), (.88, 0, 8), (.74, .07, 14), (.56, n - .17, 20)], 'f', [[(.84, .17, 7), (.88, .61, 7), (.78, .60, 8), (.68, n - .03, 10), (.74, .25, 8)]], r=5), s.pad(g, 1.005, .08, .93)]
    def drum(s, g, y, z, R, hw):
        D = lathe([(-hw, R * .84), (-hw + 6, R), (hw - 6, R), (hw, R * .84)], 'a', (y, z), 'x', 64); cut(D, *s.gash([lens2((y - 40 + 22 * i, z - R * .66), (y - 2 + 22 * i, z + R * .62), 12 - 1.5 * i, -7) for i in range(3)], hw - 7)); return [lathe([(-hw + 5, R * .9), (hw - 5, R * .9)], 'f', (y, z), 'x', 48), bevel(D, 1.0, 1, 26)]
    def magbody(s, g, m, t0, t1):
        o = m.seg(t0, t1, .9, 1.2, 'a', 1.6); d = m.d; cut(o, *s.gash([lens2(m.p(t0 + (t1 - t0) * (.36 + .24 * i), -d * .42), m.p(t0 + (t1 - t0) * (.16 + .24 * i), d * .42), 8, 2) for i in range(3)], m.hw - 1.5)); return [m.seg(t0 + 1, t1 - 1, -1.2, -1, 'f', .6), bevel(o, .8, 1, 26)]
    def knife(s, g): # 송곳니처럼 휜 칼날 + 발톱 자국
        B = blade([(12, 38), (50, 36), (60, 84), (72, 138), (74, 186), (62, 238), (48, 196), (34, 140), (16, 84)], 6.4, 'a', k=.10); cut(B, *[prism(lens2((20 + 11 * i, 84 + 26 * i), (52 + 5 * i, 100 + 26 * i), 8.5, 2), *WIDE, 'k', 'x') for i in range(3)]); return [B, blade([(16, 84), (34, 140), (48, 196), (62, 238), (52, 196), (38, 140), (22, 88), (18, 46), (8, 40)], 3.6, 'c', k=.12), limb([(0, -18, 46), (0, 2, 36), (0, 34, 33), (0, 66, 36), (0, 88, 50)], [4, 8, 11, 8, 3.4], [3.6, 6.6, 8.6, 6.6, 3.2], 'f', sup(2.6, 18), 5)] + [s.pommel(g, -70)]

def petals(y0, y1, a, b=None, n=3, a0=-64, a1=244, tip=26, E=None, fl=(.0, .03), t=1.8, mat='a', e=2.5, m=12, rot=0, cols=14, d=1):
    """몸을 감싸는 겉옷: 앞(d=1) 또는 뒤(d=-1) 가장자리가 E(-1..1) 모양으로 갈라진 얇은 장갑. a · b = 시작·끝 (아래 z, 위 z, 반폭)"""
    b = b or a; E = E or (lambda p: max(0, math.cos(p * math.pi / 2)) ** .62 - .34 * math.exp(-(p / .20) ** 2)); N = n * cols + 1; A = np.radians(np.linspace(a0, a1, N)); ph = (np.arange(N) / cols + rot) % 1 * 2 - 1; ph[-1] = 1 if not rot else ph[-1]; G = []
    for i in range(m + 1):
        u = i / m; row = []
        for q, f_ in zip(A, ph): L = y1 - y0 + tip * (E(f_) - .5); zb, zt, w = (j + (k - j) * u for j, k in zip(a, b)); k = 1 + fl[0] + fl[1] * u ** 3 * (1 - .5 * f_ * f_); c_, s_ = math.cos(q), math.sin(q); g_ = lambda x: math.copysign(abs(x) ** (2 / e), x); row.append((w * k * g_(c_), (y0 + L * u) if d > 0 else (y1 - L * u), (zb + zt) / 2 + (zt - zb) / 2 * k * g_(s_)))
        G.append(row)
    G = np.array(G); return sheet(G[:, ::-1] if d > 0 else G, t, mat, .55, 'petal')
def bloom(y, z, r, L, mat='a', k=1.0, x=0, n=5, notch=.20, a0=90, w=1.0, t=1.5): # 총구에서 벌어지는 잎
    o = []
    for i in range(n):
        a = 2 * math.pi * i / n + a0 * D2R; c, d = math.cos(a), math.sin(a); G = []
        for u in np.linspace(0, 1, 9):
            row = []
            for v in np.linspace(-1, 1, 11): wd = w * r * (.66 + .62 * math.sin(math.pi * min(1, u * .62 + .12))) * (1 if notch else 1 - u ** 2.2 * .96); Ln = L * (u * (1 - .16 * v * v - notch * math.exp(-(v / .26) ** 2) * u ** 3)); rr = r * (1.02 + .95 * u ** 1.7 * k) - .18 * r * v * v; q = v * wd * .92; row.append((x + c * rr - d * q, y + Ln, z + d * rr + c * q))
            G.append(row)
        o.append(sheet(np.array(G)[:, ::-1], t, mat, .45, 'bloom'))
    return o
class sakura(Arm):
    """벚꽃: 봉오리가 풀리듯 뒤에서 앞으로 겹쳐 나오는 꽃잎 곡면. 앞으로 갈수록 한 겹씩 가늘어지고, 총구에서 다섯 잎이 벌어짐"""
    prof = [(.55, 0), (.90, .14), (1, .46), (.90, .82), (.55, 1)]; rnd = 5.0; bv = .9
    def dress(s, g, part, B, R):
        y0, y1, zb, zt, w = B.y0, B.y1, B.zb, B.zt - .8, B.hw * .97; L = B.L; Y = lambda u: y0 + L * u
        if part == 'rc': return [s.fl(B.rows((0, .24, .88, .74), (.1, .09, .95, .90), (.5, .03, .97, .93), (1, .05, .97, .92)), 'f'), petals(Y(.03), Y(.50), (zb + 4, zt, w * .95), (zb + 1.5, zt, w * 1.04), tip=34), petals(Y(.41), Y(.94), (zb + 3.5, zt - .6, w * .97), (zb + 2.5, zt - .6, w * .99), tip=34, mat='b')]
        if part in ('fg', 'sh'): zt = min(zt, 84) if g.cover else zt; Zc = g.Z; return [s.fl([(y0 - 8, zb + 4, zt - 3, w * .90), (Y(.5), zb + 5, zt - 5, w * .86), (Y(.97), max(Zc - 12, zb + 2), min(Zc + 12, zt - 1), min(11, w * .8))], 'f'), petals(y0 - (20 if part == 'fg' and g.kind == 'long' and g.fg else -1), Y(.38), (zb + 2, zt - 1, w * .96), (zb + 2.6, zt - 1.6, w * .95), tip=32), petals(Y(.24), Y(.84), (zb + 4, zt - 3, w * .90), (zb + B.H * .18, zt - B.H * .16, w * .78), tip=36, mat='b', a0=-88, a1=268)]
        if part == 'cn': z, r = (zb + zt) / 2 + .4, B.hw; c = lambda k: (z - r * k, z + r * k, r * k); return [petals(y0 - 2, Y(.52), c(1), c(.95), 4, -90, 270, 22, e=2, t=1.6), petals(Y(.38), Y(.93), c(.88), c(.80), 4, -90, 270, 20, mat='b', e=2, t=1.6, rot=.5)]
        if part == 'sl': return [s.H(R, part, 'f', 1.4), petals(Y(.01), Y(.50), (zb - 20, zt, w), None, 3, -8, 188, 24, e=2.9, t=1.5), petals(Y(.40), Y(.95), (zb - 20, zt - .9, w * .95), None, 3, -8, 188, 22, e=2.9, t=1.5, mat='b')]
        if part == 'bx': # 흰 몸을 꽃잎 두 장이 위에서 덮음 (앞뒤로 조금 길게 해서 면이 겹치지 않음)
            E = lambda k: [(R[0][0] - k, *R[0][1:]), *R[1:-1], (R[-1][0] + k, *R[-1][1:])]; h = zt - zb
            return [s.fl(E(-1.2), 'b', 1.0, [(.74, 0), *[(1, v) for v in np.linspace(.12, .86, 15)], (.78, 1)], 4), s.pan(s.H(E(0), part, 'a', -1.0), [(y0 - 9, zt + 9), (y0 - 9, zb + h * .60), *[(y0 + L * u, zb + h * .60 - h * .34 * abs(math.sin(math.pi * 2 * u)) ** .55) for u in np.linspace(0, 1, 41)], (y1 + 9, zb + h * .60), (y1 + 9, zt + 9)], 'a', 0, r=0, keep=False)]
        return [s.core(R, part, 2), bevel(s.H(R, part), s.bv, 1, 26)]
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 9 * b, 'f', 32, x), lathe([(y0 - 8, 8), (y0 - 4, 12.6 * b), (y0 + 2, 12.6 * b), (y0 + 5, 9 * b)], 't', (x, z), 'y', 36)] + bloom(y0 + 4, z, 10.6 * b, min(y1 - y0 - 4, 38 * b), x=x)
    def stock(s, g): # 한 줄기로 감아 도는 고리
        y0, y1, zb, zt, hw, zn = g.stk; L = y1 - y0; X = lambda u: y1 - L * u; b = g.big or 1; zc = (zt + zn) / 2 + 2
        P = [(0, y1 + 10, zc), (0, X(.14), zc + 2), (0, X(.46), zt - 15), (0, X(.80), zt - 12), (0, X(.955), zt - 30), (0, X(.93), (zt + zb) / 2 - 8), (0, X(.80), zb + 14), (0, X(.60), zb + 20), (0, X(.36), zn - 14), (0, X(.15), zc - 14)]; W = [hw * q for q in (.98, .92, .80, .84, .88, .86, .78, .62, .52, .40)]; H = [q * b for q in (21, 17, 12.5, 11.5, 11, 11, 10, 8, 6.6, 4)]
        return [limb(P, W, H, 'a', sup(2.6, 26), 7), limb([(0, X(1.0), zt - 20), (0, X(1.018), (zt + zb) / 2 + 12), (0, X(.985), (zt + zb) / 2 - 16)], [hw * .66] * 3, [2, 5.6, 2], 'r', sup(2.6, 18), 6)]
    def magbody(s, g, m, t0, t1): return [m.seg(t0, t1, .2, .4, 'f', 1.0), m.seg(t0 + 6, t0 + (t1 - t0) * .56, 1.4, 1.5, 'a', 1.6, r=4), m.seg(t0 + (t1 - t0) * .60, t1 + 3, 1.0, 1.1, 'a', 2.0, r=4)]
    def knife(s, g): # 꽃잎 한 장처럼 휘어 오르는 칼날, 받침은 잎 두 장
        q = [(0, 34, 30), (0, 38, 80), (0, 50, 136), (0, 60, 190), (0, 66, 236)]; B = limb(q, [4.4, 4.0, 3.4, 2.6, .3], [12, 17, 18, 13, .5], 'a', [(0, -1), (.55, -.55), (1, 0), (.55, .55), (0, 1), (-.55, .55), (-1, 0), (-.55, -.55)], 6); return [B, limb([(0, 26, 52), (0, 32, 100), (0, 44, 150), (0, 54, 186)], [5.0, 4.8, 4.2, .3], [1.5, 2.2, 1.8, .2], 'b', sup(2, 8), 6), limb([(0, -14, 48), (0, 4, 38), (0, 34, 34), (0, 64, 38), (0, 84, 50)], [3, 8, 11, 8, 3], [1.6, 5.4, 7.6, 5.4, 1.6], 't', sup(2.2, 20), 6), s.pommel(g, -70)]
register(tiger, sakura)
