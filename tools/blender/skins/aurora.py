# 오로라 세트: 밤하늘에 흐르는 빛의 커튼을 소재로 한 총. 앞덮개 = 총열을 휘감은 리본 · 개머리판 = 뒤로 흘러 모이는 세 갈래 리본 · 드럼 = 소용돌이 · 칼 = 물결 날
from chassis import *
EY = 'glow_eye'
def ribbon(C, F, w, t, mat, m=60, e=.5):
    """리본: C(u) 가운데 선, F(u) 넓은 쪽 방향, w(u) 폭, t 두께"""
    R = []
    for i in range(m + 1):
        u = i / m; c = Vector(C(u)); a = Vector(C(min(1, u + 1e-3))) - Vector(C(max(0, u - 1e-3))); a.normalize(); f = Vector(F(u)); f = (f - a * f.dot(a)).normalized(); n = a.cross(f); h = w(u) / 2; q = t / 2; R.append([tuple(c + f * (h * x) + n * (q * z)) for x, z in ((-1, -.25), (-.9, -1), (0, -1), (.9, -1), (1, -.25), (1, .25), (.9, 1), (0, 1), (-.9, 1), (-1, .25))])
    return loft(R, mat, 'ribbon')
class Aurora(Theme):
    id = 'aurora'; acc = '#1effa8'; TRIG = 'I'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#14304a', '#102741', r=.24, micro='satin', wear=('#6fa3bd', .22, .1, .35), grime=('#050f1a', .45), rub=1.18); paint('K', 'cerk', '#0b1a2a', '#091523', r=.3, wear=('#45647d', .26, .3, .4), grime=('#02070d', .5), rub=1.28); paint('K2', 'gm2', '#33506a', '#2c465e', r=.28, m=.7, wear=('#9cc3d8', .22, 1, .5), grime=('#0a1722', .55), rub=1.16); paint('I', 'brass', '#9af5d8', '#7fe6c6', r=.2, m=.85, wear=('#ffffff', .15, 1, .4), grime=('#1d6a58', .5))
        st = [(-.27, '#7a4dff'), (-.12, '#4a8cff'), (.02, '#12d6c0'), (.18, '#1fe79a'), (.34, '#3fd0d8'), (.50, '#6f7dff'), (.66, '#b05cff')]; paint('R', 'cer', '#1fe79a', '#1fe79a', r=.18, micro='satin', wear=('#f2fffb', .22, 0, .4), grime=('#0c4650', .35), rub=1.05); SPEC['R'].update(ramp=(1, st, .05)); paint('R2', 'cer', '#1fe79a', '#1fe79a', r=.2, micro='satin', wear=('#f2fffb', .2, 0, .4), grime=('#0c4650', .35), rub=1.05); SPEC['R2'].update(ramp=(1, [(a + .11, c) for a, c in st], .05)); paint('V', 'cer', '#1fe79a', '#1fe79a', r=.18, wear=('#f2fffb', .2, 0, .4), grime=('#0c4650', .35), rub=1.05); SPEC['V'].update(ramp=(2, [(.03, '#1fe79a'), (.10, '#12cfd0'), (.16, '#4f86ff'), (.23, '#b05cff')], .03)); SPEC['ink'].update(col='#7dffd6', c2='#7dffd6', under='#102741')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=7 if not d else 5, n=6)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .82, z, zt - 4, .58, 15)), (y0 + 22, (hw * .98, z, zt - .4, .58, 17)), (y0 + 50, (hw, z, zt, .58, 17)), (y1 - 16, (hw, z, zt, .58, 17)), (y1, (hw * .92, z, zt - 2, .58, 16))]
    def belly(s, g): pass
    def wave(s, y0, y1, z, A, n, w0, w1, ph=0, m=40): # 물결 띠 (옆면)
        U = np.linspace(0, 1, m); f = lambda u: z + A * math.sin(2 * math.pi * n * u + ph) * (.4 + .6 * u); w = lambda u: (w0 + (w1 - w0) * u) * math.sin(math.pi * min(1, u / .22) / 2) ** .8 * math.sin(math.pi * min(1, (1 - u) / .12) / 2) ** .7 + .12; return ccw([(y0 + (y1 - y0) * u, f(u) + w(u) / 2) for u in U] + [(y0 + (y1 - y0) * u, f(u) - w(u) / 2) for u in U[::-1]])
    def strip(s, P, hw0, mat='R', lift=1.7, key=None, d=.9): # 몸 겉면을 따라 붙는 얇은 띠
        pass
    WV = {'sentinel': [(-66, 184, 70, 5.5, 1.25, 4, 10, .4)], 'tempest': [(-66, 186, 74, 5, 1.25, 4, 9, .4)], 'wasp': [(-56, 200, 68, 4, 1.25, 3.4, 8, .4)]}
    def upper(s, g): # 몸통을 가로지르는 입체 리본
        st = smooth(s.rec_st(g), 18); U = s.hull(st); W_ = [s.wave(*a) for a in s.WV.get(g.key, [])]; sp = s.split(g); tr = sp + [(sp[-1][0], 125), (sp[0][0], 125)]
        for p in W_: B = s.hull([(y, (q[0] + 1.5, *q[1:])) for y, q in st], 'R'); k = isect(B, prism(p, -60, 60, 'R', 'x')); cut(k, s.cuts(g)); cut(U, prism([*inset(p, .5)], -60, 60, 'K', 'x')) if 0 else None; add(bevel(k, .5, 1, 30))
        trim(U, tr, r=0); cut(U, s.cuts(g)); add(bevel(U, .5, 1, 30)); return U
    def wrap(s, Z, y0, y1, r0, r1, n=3, turns=.75, w0=15, w1=15, mats=('R', 'R2', 'R'), ph=90, t=2.0, sx=1.0, m=60, cut_=None):
        """총열을 휘감는 리본들"""
        for i in range(n):
            a = lambda u, i=i: (ph + 360 / n * i + 360 * turns * u) * D2R; r = lambda u: r0 + (r1 - r0) * u; C = lambda u: (sx * r(u) * math.cos(a(u)), y0 + (y1 - y0) * u, Z + r(u) * math.sin(a(u))); T = lambda u, a=a: (-math.sin(a(u)) * .9, .55, math.cos(a(u)) * .9); w = lambda u: (w0 + (w1 - w0) * u) * (min(1, .35 + u / .08 * .65)) * (min(1, .12 + (1 - u) / .16 * .88)); add(ribbon(C, T, w, t, mats[i % len(mats)], m))
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; L = y1 - y0; zc = (zb + zt) / 2; c = s.hull([(y0, (hw * .96, zb + .6, zt - .8, .60, 15, .60, 15)), (y0 + 14, (hw * .98, zb + .4, zt - .6, .60, 15, .60, 15)), (y0 + 22, (hw * .86, zb + 5, zt - 4, .60, 13, .60, 13))], 'K', .8); cut(c, lathe([(y0 - 9, 10.6), (y1, 10.6)], 'dark', (0, Z), 'y', 36)); add(c); add(lathe([(y0 + 10, 9.6), (y1 - 4, 9.6)], 'K', (0, Z), 'y', 36)); glow(lathe([(y0 + 24, 9.65), (y0 + 25, 10.6), (y1 - 16, 10.6), (y1 - 15, 9.65)], 'x', (0, Z), 'y', 36, caps=False), 'core', 'glow_acc')
        R = hw + .2; W_ = 27 if L > 200 else 25; s.wrap(Z, y0 + 12, y1 - 2, R - 1, R - 4.5, 3, .5 * L / 190, W_, W_ - 5, t=2.6); e = s.hull([(y1 - 12, (hw * .80, Z - hw * .82, Z + hw * .82, .6, 11, .6, 11)), (y1 - 1, (hw * .78, Z - hw * .78, Z + hw * .78, .6, 11, .6, 11)), (y1 + 3, (hw * .62, Z - hw * .62, Z + hw * .62, .6, 9, .6, 9))], 'K', .8); cut(e, lathe([(y1 - 30, 9), (y1 + 9, 9)], 'dark', (0, Z), 'y', 36)); add(e)
    def band(s, g):
        y0, y1, r = g.bar; L = y1 - y0
        if L > 60: s.wrap(g.Z, y0 + L * .30, y0 + L * .72, r + 1.5, r + 1.5, 2, 1.0, 9, 9, ('R2', 'R'), 0, 1.6, m=44)
    def swirl(s, Z, y0, y1, r0, r1, n=4, rb=6, tw=.36, w=15):
        """소용돌이치며 벌어지는 총구"""
        add(lathe([(y0 - 2, r0 * .8), (y0, r0 + 1), (y0 + 7, r0 + 1), (y0 + 9, r0 - .6), (y1 - 8, rb + 1.9), (y1 - 7, rb + .9), (y1 - 7, rb), (y0 + 12, rb - .6)], 'K2', (0, Z), 'y', 40, caps=False)); glow(lathe([(y0 + 13, rb - .5), (y0 + 13.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        for i in range(n): a = lambda u, i=i: (90 + 360 / n * i + 360 * tw * u) * D2R; r = lambda u: r0 + (r1 - r0) * u ** 1.6; C = lambda u: (r(u) * math.cos(a(u)), y0 + 4 + (y1 - y0 - 2) * u, Z + r(u) * math.sin(a(u))); T = lambda u: (-math.sin(a(u)), .25, math.cos(a(u))); add(ribbon(C, T, lambda u: w * (.75 + .5 * u) * (min(1, .1 + (1 - u) / .2 * .9)), 2.0, 'R' if i % 2 == 0 else 'R2', 30))
    def muz(s, g): y0, y1, R = g.muz[:3]; s.swirl(g.Z, y0, y1 + 2, R * .92, R * 1.5, 4, w=R * 1.25)
    # ── 개머리판: 흘러 모이는 리본 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); add(prism(rp([N(0, .58), N(.10, .58, 6), N(.18, .70, 6), N(.18, .90, 6), N(.12, 1.0, 5), N(0, .99)], 0, 5), -hw + .4, hw - .4, 'K', 'x', ch=3)); add(prism(rp([N(.90, .0, 9), N(1.02, .0, 9), N(1.02, .96, 9), N(.90, .99, 9), N(.93, .5, 30)], 0, 6), -hw + .6, hw - .6, 'K', 'x', ch=4)); add(prism(rp([N(1.0, .0, 7), N(1.045, .03, 7), N(1.045, .93, 8), N(1.0, .98, 6)], 0, 4), -hw * .92, hw * .92, 'rub', 'x', ch=3))
        def rib(P, w0, w1, x, mat, hh=.9): # 옆에서 본 길을 따라가는 세로로 선 띠
            P = [N(*p) for p in P]; 
            def bz(u): n = len(P) - 1; from_ = [math.comb(n, i) * u ** i * (1 - u) ** (n - i) for i in range(n + 1)]; return sum(f * p[0] for f, p in zip(from_, P)), sum(f * p[1] for f, p in zip(from_, P))
            C = lambda u: (x(u), *bz(u)); add(ribbon(C, lambda u: (1, 0, .0), lambda u: w0 + (w1 - w0) * u, hh, mat, 40))
        h = hw * 1.9; rib([(.12, .93), (.35, .93), (.60, 1.08), (.95, .88)], h, h * .92, lambda u: 0, 'R', 5.4); rib([(.12, .80), (.36, .84), (.50, .32), (.95, .62)], h * .96, h * .9, lambda u: 0, 'R2', 5.0); rib([(.12, .67), (.34, .60), (.52, -.18), (.95, .20)], h, h * .92, lambda u: 0, 'R', 5.4); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 물결 창
        L = b - a; F = lambda u, ph, w: ccw([m.p(a + 3 + (L - 6) * t, u + 2.2 * math.sin(t * 7 + ph) + w * min(1, t / .1 + .1, (1 - t) / .1 + .1)) for t in np.linspace(0, 1, 16)] + [m.p(a + 3 + (L - 6) * t, u + 2.2 * math.sin(t * 7 + ph) - w * min(1, t / .1 + .1, (1 - t) / .1 + .1)) for t in np.linspace(1, 0, 16)]); return [F(u, 0, 1.7) for u in (-5, 1)], [F(u, 0, .9) for u in (-5, 1)]
    def drum(s, g, y, z, R, hw): # 소용돌이 드럼
        add(lathe([(-hw, R - 5), (-hw + 3, R), (hw - 3, R), (hw, R - 5)], 'K', (y, z), 'x', 96))
        for q in (-1, 1):
            X = lambda a, b: sorted((q * a, q * b)); add(lathe([(q * (hw - 1), R - 6), (q * (hw + 2), R - 6), (q * (hw + 2), R - 3), (q * (hw - 1), R - 2)], 'K2', (y, z), 'x', 96, caps=False)); n = 5
            for i in range(n):
                U = np.linspace(0, 1, 22); ang = lambda u: (360 / n * i + q * 150 * u) * D2R; r = lambda u: 9 + (R - 16) * u; hw_ = lambda u: (2.2 + 7.4 * u) * min(1, (1 - u) / .10 + .12); pts = lambda k: [(y + r(u) * math.cos(ang(u) + k * hw_(u) / r(u)), z + r(u) * math.sin(ang(u) + k * hw_(u) / r(u))) for u in U]; add(prism(ccw(pts(1) + pts(-1)[::-1]), *X(hw - .5, hw + 3.4), 'V', 'x', ch0=(0 if q > 0 else .9), ch=(.9 if q > 0 else 0)))
            glow(lathe([(q * (hw + .4), R - 7), (q * (hw + .5), 8)], 'x', (y, z), 'x', 72, caps=False), 'cell', 'glow_acc'); add(lathe([(q * hw, 10), (q * (hw + 4.4), 10), (q * (hw + 5.4), 8.6), (q * (hw + 5.4), .02)], 'K2', (y, z), 'x', 48)); glow(lathe([(q * (hw + 5.3), 5), (q * (hw + 6), 4.4), (q * (hw + 6), .02)], 'x', (y, z), 'x', 36), 'cell', EY)
    # ── 스웜 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .90, 38, zt - 3, .58, 12)), (y0 + 10, (hw, 38, zt, .58, 12)), (y1 - 12, (hw, 38, zt, .58, 12)), (y1, (hw * .92, 38, zt - 2, .58, 12))]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def sl_pat(s, g): return [s.wave(100, 184, 65, 3, 1.1, 2, 7, 0)]
    def comp(s, g): y0, y1, R = g.muz[:3]; s.swirl(63, y0, y1 + 4, 11.4, 17, 4, rb=6, w=14)
    def base(s, g): add(mbase(mat='I'))
    # ── 칼: 물결 날 ──
    def blade(s, g):
        U = np.linspace(0, 1, 15); S_ = [(25 + 4.6 * math.sin(u * 9.4) * (1 - .3 * u) + 21 * u ** 2.4, 44 + 186 * u) for u in U]; E_ = [(49 + 4.6 * math.sin(u * 9.4) * (1 - .3 * u) - 1 * u ** 3, 44 + 190 * u) for u in U]; C, E = blade(S_, E_, 3.4, 9, 'V', 'chrome', k=3, spch=3); add(C, E); [glow(prism(taper([(a * .62 + b * .38, z) for (a, z), (b, _) in zip(S_[1:13], E_[1:13])], [0, 1.2, 1.5, 1.5, 1.5, 1.5, 1.4, 1.4, 1.2, 1, .7, 0]), *sorted((q * 3.2, q * 3.9)), 'x', 'x'), 'edge', 'glow_acc') for q in (-1, 1)]; add(prism(rp([(20, 41), (54, 41), (52, 51, 4), (22, 51, 4)], 0, 4), -5.8, 5.8, 'K2', 'x', ch=1.8))
    def guard(s, g): [add(ribbon(lambda u, q=q: (q * 6.4 * math.cos(u * math.pi), 2 + 66 * u, 36 + 6 * math.sin(u * 2 * math.pi) * q), lambda u: (1, 0, .0), lambda u: 13 * math.sin(math.pi * min(1, .12 + u * .88)) ** .5 + 2, 4.4, 'I' if q > 0 else 'K2', 30)) for q in (1, -1)]; add(prism(rp([(16, 30), (56, 30), (56, 41), (16, 41)], 3, 4), -10.4, 10.4, 'K', 'x', ch=2.4))
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -12.8, 12.8, 'K', 'x', ch=3)); [add(ribbon(lambda u, i=i: ((9.4 - 5.4 * u) * math.cos(i * 2.094 + 2.6 * u), 7 + (9.4 - 5.4 * u) * math.sin(i * 2.094 + 2.6 * u), -77 - 20 * u), lambda u, i=i: (-math.sin(i * 2.094 + 2.6 * u), math.cos(i * 2.094 + 2.6 * u), 0), lambda u: 9 * (1 - .75 * u), 1.8, 'I', 18)) for i in range(3)]
    def detail(s, g):
        k = g.key; L = Side('L')
        if k == 'sentinel': text(L, '오로라', -40, 84, 9, 'ink', 'DoHyeonK') if 0 else None
if __name__ == '__main__': Aurora.main()
