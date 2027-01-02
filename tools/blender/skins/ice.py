# 빙결 세트: 얼음 결정을 소재로 한 총. 몸통 = 깎은 얼음 · 앞덮개 = 총열을 따라 자란 수정 다발 · 총구 = 고드름 왕관 · 개머리판 = 통얼음 판 · 탄창 = 얼음 속에 갇힌 빛
from chassis import *
def shard(P, r, mat='A', n=6, tipk=.28, sq=(1, 1), a0=.3, base=.72):
    """육각 수정: 밑 → 넓은 몸 → 비스듬한 끝"""
    a, b = Vector(P[0]), Vector(P[1]); t = (b - a).normalized(); s_ = (Vector((1, 0, 0)) - t * t.x); s_ = s_.normalized() if s_.length > .1 else Vector((0, 0, 1)); v = s_.cross(t); L = (b - a).length; G = []
    for u, k in ((0, base), (.16, 1), (1 - tipk, .92), (.985, .10)): G.append([tuple(a + t * L * u + (s_ * math.cos(q) * sq[0] + v * math.sin(q) * sq[1]) * r * k * (1 if k > .5 else 1)) for q in (2 * math.pi * j / n + a0 for j in range(n))])
    o = loft(G, mat, 'shard'); return bevel(o, min(.5, r * .07), 1, 20)
def spike(P, r, mat='W', n=6): return horn(P, [r, r * .78, r * .42, .15][:len(P)], mat, k=2, n=n)
def snow(cy, cz, R, w=1.3, rot=90):
    """눈 결정 조각들"""
    O = []
    for i in range(6):
        a = (rot + 60 * i) * D2R; c, s_ = math.cos(a), math.sin(a); Q = lambda u, v: (cy + R * (u * c - v * s_), cz + R * (u * s_ + v * c)); k = w / R; O.append([Q(0, -k), Q(.97, -k), Q(1.0, 0), Q(.97, k), Q(0, k)])
        for u in (.42, .68):
            for q in (-1, 1): d = .30 if u < .5 else .22; O.append([Q(u - k, 0), Q(u + d * .72 - k * .4, q * d), Q(u + d * .72 + k * 1.3, q * d), Q(u + k * 1.2, 0)][::q])
    return O
class Ice(Theme):
    id = 'ice'; acc = '#4ac6ff'; TRIG = 'W'; LO = 'K'; W = 'W'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'W'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#5fb4e6', '#3f97d6', r=.13, micro='frost', wear=('#e9f8ff', .2, 0, .7), grime=('#1b5c94', .5), rub=1.1); paint('A2', 'cer', '#8fd0f2', '#6dbbe8', r=.13, micro='frost', wear=('#f4fcff', .2, 0, .7), grime=('#2d74ab', .5), rub=1.08); paint('W', 'cer', '#dff2fb', '#cbe8f6', r=.34, micro='frost', wear=('#ffffff', .3, 0, .5), grime=('#7fb3cf', .45), rub=1.03)
        paint('K', 'cerk', '#10385e', '#0d3054', r=.28, wear=('#5d93bd', .28, .3, .45), grime=('#051728', .5), rub=1.2); paint('K2', 'gm2', '#1d527f', '#1a4a74', r=.3, m=.5, wear=('#9cc6e2', .24, .9, .5), grime=('#08233b', .55), rub=1.16); SPEC['ink'].update(col='#eaf8ff', c2='#eaf8ff', under='#4fa5da')
    def sect(s, p, d=0): # 깎은 면이 살아 있는 팔각
        hw, zb, zt = p[0] - d, p[1], p[2] - d * .92; h = p[2] - p[1]; return sec(hw, zb, zt, .44, h * .40 * (1 if h < 60 else .9), .72, 6, r=.9, n=2)
    def facet(s, st, mat='A', d=0, amp=1.7, seed=0):
        """자리마다 면을 어긋나게 깎아 세모난 얼음 면을 만듦"""
        R = []; n = None
        for i, (y, p) in enumerate(st):
            q = s.sect(p, d); m = len(q); cx = 0; cz = sum(z for _, z in q) / m; e = 0 if i in (0, len(st) - 1) else amp; k = []
            for j, (x, z) in enumerate(q): w = math.sin((j // 3) * 2.4 + i * 2.1 + seed); k.append((x * (1 + e * (.5 + .5 * w) / 20 - e / 40), cz + (z - cz) * (1 - e * .012 * (1 + math.sin(j // 3 * 1.7 + i * 1.3)))))
            R.append((y, k))
        return hull(R, mat, 0)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; n = max(3, int((y1 - y0) / 46)); return [(y, (hw * (.86 if i == 0 else .97 if i == n else 1.03), z, zt - (2 if i in (0, n) else 0))) for i, y in enumerate(np.linspace(y0, y1, n + 1))]
    def upper(s, g):
        st = s.rec_st(g); U = s.facet(st); sp = s.split(g); trim(U, sp + [(sp[-1][0], 125), (sp[0][0], 125)], r=0); cut(U, s.cuts(g)); add(bevel(U, .5, 1, 14)); return U
    def belly(s, g): # 서리 낀 아래 판
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; a = y1 - 86; add(prism(rp([(y0 + 8, z - 7), (a - 8, z - 7), (a, z - 15), (y1 - 4, z - 17), (y1 - 2, z - 1), (y0 + 8, z - 1)], .6, 2), -g.lhw - 1.4, g.lhw + 1.4, 'W', 'x', ch=(2.0, 1.2), ch0=(2.0, 1.2)))
    def cluster(s, g, y0, y1, Z, R, n=7, long=1.0, seed=0, mats=('A', 'A2', 'A', 'W')):
        """총열 둘레의 수정 다발: 앞으로 갈수록 삐죽삐죽"""
        for i in range(n):
            a = (90 + 360 / n * i) * D2R; k = .66 + .34 * math.sin(i * 2.4 + 1 + seed) ** 2; rr = R * (.50 + .06 * math.sin(i * 1.9 + seed)); c, q = math.cos(a), math.sin(a); add(shard([(c * rr * .92, y0, Z + q * rr * .92), (c * rr * 1.16, y0 + (y1 - y0) * k * long, Z + q * rr * 1.16)], R * .50, mats[i % len(mats)], a0=a))
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; n = 4; st = [(y, (hw * (1.02 if i == 0 else 1.0 if i < n else .92), zb + (0 if i < n else 4), zt - (.4 if i < n else 3))) for i, y in enumerate(np.linspace(y0, y0 + (y1 - y0) * .60, n + 1))]; e = st[-1][0]; G = s.facet(st, 'A', seed=2); cut(G, lathe([(y0 - 9, 11), (e + 9, 11)], 'dark', (0, Z), 'y', 30)); add(bevel(G, .5, 1, 14))
        for i, (x, z, r, L, m) in enumerate(((.58, .72, .44, 1.0, 'A2'), (.60, .28, .42, .86, 'A'), (-.58, .70, .44, .90, 'A'), (-.60, .26, .42, 1.02, 'A2'), (0, .90, .36, .74, 'W'), (0, .12, .44, .94, 'W'), (.82, .50, .34, .70, 'W'), (-.82, .50, .34, .62, 'W'))):
            zc = zb + (zt - zb) * z; 
            if i == 4 and g.rail and g.rail[1] > e: continue
            add(shard([(x * hw * .86, e - 46, zc + (Z - zc) * .06), (x * hw * .92, e - 20 + (y1 - e + 20) * L, zc + (Z - zc) * .16)], hw * r * 1.02, m, a0=.52 * i))
        add(lathe([(e - 8, 10.8), (y1 - 9, 10.8), (y1 - 8, 9.6)], 'K2', (0, Z), 'y', 30)); [glow(lathe([(y, 10.85), (y + .3, 11.3), (y + 2.6, 11.3), (y + 2.9, 10.85)], 'x', (0, Z), 'y', 30, caps=False), 'core', 'glow_acc') for y in np.linspace(e + 6, y1 - 16, 3)]
    def band(s, g): # 총열에 붙은 서리와 작은 결정
        y0, y1, r = g.bar; m = y0 + (y1 - y0) * (.40 if y1 - y0 < 200 else .26)
        for j, c in enumerate((m,) if y1 - y0 < 200 else (m, y0 + (y1 - y0) * .66)): add(lathe([(c - 10, r + .3), (c - 8, r + 2.4), (c + 8, r + 2.4), (c + 10, r + .3)], 'K', (0, g.Z), seg=6)); s.cluster(g, c - 4, c + 30, g.Z, r * 1.75, 6, seed=j * 3)
    def crown(s, g, y0, y1, r, n=8, L=1.0):
        Z = g.Z; add(lathe([(y0 - 2, r * .9), (y0 + 1, r + 2.6), (y0 + 12, r + 2.6), (y0 + 15, r + .4)], 'K', (0, Z), 'y', 6, a0=math.pi / 6)); add(lathe([(y0 + 10, r + .4), (y1 - 10, r - 1.2), (y1 - 9, r - 2.2), (y1 - 9, 6.4), (y0 + 16, 5.8)], 'K2', (0, Z), 'y', 30, caps=False)); glow(lathe([(y0 + 18, 5.9), (y0 + 18.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        for i in range(n): a = (90 + 360 / n * i) * D2R; k = 1.0 if i % 2 == 0 else .72; c, q = math.cos(a), math.sin(a); add(shard([(c * (r + .6), y0 + 7, Z + q * (r + .6)), (c * (r + 4.6 * k), y0 + 7 + (y1 - y0 - 3) * k * L, Z + q * (r + 4.6 * k))], r * .46, 'A2' if i % 2 == 0 else 'W', a0=a, tipk=.5))
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]; Z = g.Z
        if k == 'mist': # 얼음 속에 얼어붙은 소음기
            n = 5; st = [(y, (R * (.88 if i == 0 else 1.06 if i == 2 else .98 if i < n else .74), Z - R * (.98 if i < n else .76), Z + R * (.98 if i < n else .76))) for i, y in enumerate(np.linspace(y0 + 8, y1 - 16, n + 1))]; B = s.facet(st, 'A', amp=2.6, seed=1); cut(B, lathe([(y0, 9), (y1, 9)], 'dark', (0, Z), 'y', 30)); add(bevel(B, .6, 1, 14)); add(lathe([(y0 - 2, 11), (y0, 15), (y0 + 9, 15), (y0 + 10, 12)], 'K', (0, Z), 'y', 6)); add(lathe([(y1 - 24, 9.6), (y1 - 2, 9.6), (y1, 8.4), (y1, 6.2), (y1 - 9, 5.6)], 'K2', (0, Z), 'y', 30, caps=False)); glow(lathe([(y1 - 8, 5.7), (y1 - 7.9, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
            for i, (a, u, L) in enumerate(((62, .44, 58), (118, .56, 50), (20, .62, 46), (160, .48, 60), (248, .58, 52), (292, .46, 60), (205, .66, 40), (335, .70, 38))): r = R * .74; c, q = math.cos(a * D2R), math.sin(a * D2R); y = y0 + (y1 - y0) * u; add(shard([(c * r, y, Z + q * r), (c * r * 1.18, y + L, Z + q * r * 1.18)], 6.4 if i % 2 else 7.4, 'W' if i % 3 == 0 else 'A2', a0=a * D2R, tipk=.42))
        else: s.crown(g, y0, y1 - 2, {'titan': 10, 'rail': 14}[k], 8 if k == 'titan' else 10)
    # ── 개머리판: 통얼음 판 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); add(prism([N(0, .58), N(.20, .55), N(.24, 1.0), N(0, .99)], -hw + .6, hw - .6, 'K', 'x', ch=(2.6, 2.0), ch0=(2.6, 2.0))); O = [N(.13, .62), N(.36, .52), N(.58, .17), N(.79, .00), N(.955, .04), N(.985, .36), N(.965, .90), N(.80, 1.02), N(.42, .985), N(.13, 1.0)]; H = [N(.47, .68), N(.64, .40), N(.82, .30), N(.85, .62), N(.74, .74), N(.52, .78)]
        W_ = hw + .8; B = prism(O, -W_, W_, 'A', 'x', ch=(9, 5.4), ch0=(9, 5.4)); c = prism(H, -60, 60, 'dark', 'x'); cut(B, c); [cut(B, prism(inset(H, -4.2), *sorted((q * (W_ - 2.4), q * 40)), 'A', 'x')) for q in (-1, 1)]; add(bevel(B, .6, 1, 14)); add(prism(inset(H, -1.5), -hw * .30, hw * .30, 'A2', 'x')); [glow(prism(p, *sorted((q * hw * .30, q * (hw * .30 + .5))), 'x', 'x'), 'glow', 'glow_acc') for p in snow(*np.mean(H, axis=0), (zt - toe) * .16, 1.0) for q in (-1, 1)]
        for a, b, r, m in ((N(.70, .06), N(.86, -.16), 7.5, 'A2'), (N(.60, .16), N(.68, -.02), 6, 'W'), (N(.82, .02), N(.97, -.10), 6.5, 'W')): add(shard([(0, *a), (0, *b)], r, m, sq=(1.05, .8), tipk=.5))
        add(prism(rp([N(.95, .02), N(1.0, .0), N(1.015, .36), N(1.0, .96), N(.94, .94), N(.965, .36)], 1, 2), -hw * .9, hw * .9, 'K', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 얼음 결정 창
        n = 3; p = (b - a - 4) / n; F = lambda t, d: [m.p(t + d * 1.4, 0), m.p(t + p * .26 + d * .3, 7.8 - d), m.p(t + p * .66 - d * .3, 7.8 - d), m.p(t + p * .92 - d * 1.4, 0), m.p(t + p * .66 - d * .3, -7.8 + d), m.p(t + p * .26 + d * .3, -7.8 + d)]; return [ccw(F(a + 2 + p * i, 0)) for i in range(n)], [ccw(F(a + 2 + p * i, 1.5)) for i in range(n)]
    # ── 리볼버 ──
    def cylinder(s, g, mat=None):
        super().cylinder(g, 'K2'); 
    def flutes(s, g): return [xf(prism([(20, -6.4), (70, -6.4), (76, 0), (70, 6.4), (20, 6.4), (14, 0)], 17.4, 30, 'A2', 'x'), Matrix.Translation((0, 0, 60)) @ Matrix.Rotation(-60 * i * D2R, 4, 'Y')) for i in range(6)]
    def hnpanel(s, g): W_ = prism([(-26.4, 39), (-26.4, 54), (-18, 68), (-6, 78), (11.6, 79.6), (11.6, 42), (4, 36), (-22, 36)], -16.4, 16.4, 'A', 'x', ch=(5, 3), ch0=(5, 3)); cut(W_, box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(W_); add(prism([(85, 79), (97, 79), (97, 32), (90, 31), (85, 38)], -15.4, 15.4, 'A', 'x', ch=(2.6, 2), ch0=(2.6, 2)))
    def hnbarrel(s, g):
        st = [(96.4, (13.4, 44, 87)), (128, (14.4, 44, 87)), (160, (13.2, 44, 87)), (192, (14.0, 44, 87)), (222, (12.4, 45, 85))]; U = s.facet(st, 'A', amp=2.0, seed=3); trim(U, [(96, 47), (224, 47), (224, 98), (96, 98)], r=0); cut(U, lathe([(196, 10.4), (240, 10.4)], 'dark', (0, 60), 'y', 30), lathe([(90, 8.6), (240, 8.6)], 'dark', (0, 60), 'y', 30)); add(bevel(U, .5, 1, 14))
        add(prism([(96.4, 46), (96.4, 31), (170, 31), (204, 46)], -11.4, 11.4, 'W', 'x', ch=(4, 3), ch0=(4, 3))); [add(shard([(x, a, 39), (x * 1.1, b, z)], r, m, a0=.4 * i)) for i, (x, a, b, z, r, m) in enumerate(((0, 168, 232, 37, 6.4, 'A2'), (6.4, 160, 212, 41, 4.6, 'W'), (-6.4, 160, 216, 40, 4.6, 'A')))]; s.hnmuz(g)
        with Part('root', 'barrel'): [add(shard([(11.2 * math.cos(a), 212, 60 + 11.2 * math.sin(a)), (12.6 * math.cos(a), 212 + (26 if i % 2 else 34), 60 + 12.6 * math.sin(a))], 4.2, 'A2' if i % 2 else 'W', a0=a, tipk=.5)) for i, a in enumerate(2 * math.pi * (j + .5) / 8 for j in range(8)) if not 50 < math.degrees(a) < 130]
    # ── 칼: 얼음 조각 칼날 ──
    def blade(s, g):
        S_ = [(25, 44), (18, 82), (24, 116), (22, 152), (36, 192), (54, 234)]; E_ = [(48, 44), (54, 78), (50, 116), (60, 150), (62, 190), (56, 236)]; R = []
        for (a, z0), (b, z1) in zip(S_, E_): m = a + (b - a) * .42; t = 4.2 * min(1, .2 + (b - a) / 26); R.append([(-.7, a, z0), (.7, a, z0), (t, m, (z0 + z1) / 2), (.15, b, z1), (-.15, b, z1), (-t, m, (z0 + z1) / 2)])
        o = loft(R, 'A', 'blade'); add(o); add(shard([(0, 22, 48), (0, 13, 78)], 4.6, 'W', sq=(.8, 1), tipk=.5), shard([(0, 26, 52), (0, 19, 100)], 4.0, 'A2', sq=(.8, 1), tipk=.5)); [glow(prism(taper([(37, 60), (35, 100), (39, 140), (48, 190)], [0, 1.4, 1.3, 0]), *sorted((q * 3.7, q * 4.5)), 'x', 'x'), 'edge', 'glow_acc') for q in (-1, 1)]
    def guard(s, g): add(prism([(2, 30), (8, 42), (22, 45), (52, 45), (64, 40), (62, 30), (48, 27), (14, 27)], -11.4, 11.4, 'K', 'x', ch=(3, 3), ch0=(3, 3))); [add(shard([(0, a, 36), (0, b, z)], r, m, sq=(1.1, .9), tipk=.5)) for a, b, z, r, m in ((10, -14, 46, 6.4, 'A2'), (12, -6, 32, 5, 'W'), (58, 84, 44, 6.4, 'A2'), (56, 76, 31, 5, 'W'))]
    def pommel(s, g): add(prism(rp(s.POM, 0, 1), -13, 13, 'K', 'x', ch=(3, 3), ch0=(3, 3))); add(shard([(0, 7, -78), (0, 4, -108)], 9.4, 'A', tipk=.5), shard([(5, 14, -78), (6, 18, -98)], 5.4, 'W', tipk=.5), shard([(-5, -1, -78), (-6, -6, -96)], 5.4, 'A2', tipk=.5))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('titan', 'rail'): text(L, '빙결', 92, 66, 14, 'ink', 'DoHyeonK'); [glow(x, 'glow', 'glow_acc') for x in ()]
        if k == 'mist': text(L, '빙결', 92, 66, 12, 'ink', 'DoHyeonK')
if __name__ == '__main__': Ice.main()
