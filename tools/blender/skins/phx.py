# 황금 불사조 스킨이 함께 쓰는 부품: 색 · 머리와 부리 · 볏 · 날개 · 꽁지
from plume import *
PACC = '#ffa21e'
def fpal():
    """자주 → 진홍 → 주황 → 황금으로 타오르는 깃, 세공한 금, 검붉은 발톱"""
    fcol('F0', '#4a0a10', '#1c0406', '#b3261a', '#d9772a', r=.34, m=.35)     # 등 안쪽: 짙은 자주
    fcol('F1', '#96130f', '#3c0609', '#ee6a1c', '#f0a548', r=.33, m=.32)     # 진홍
    fcol('F2', '#cf3d0d', '#6d0f0a', '#ffb02e', '#ffd070', r=.32, m=.32)     # 주황
    fcol('F3', '#e58a16', '#a22c0a', '#ffe08a', '#fff0bb', r=.30, m=.45, grime='#4a1404')     # 황금
    fcol('F4', '#f3c35a', '#c4560f', '#fff3cf', '#fffae6', r=.32, m=.35, grime='#6a2a08')     # 밝은 금
    paint('G', 'brass', '#dc9a2c', '#c27f1c', r=.22, m=1, wear=('#ffe7a8', .15, 1, .42), grime=('#4a1a06', .75), micro='satin', rub=1.15)
    paint('GD', 'brass', '#8f5518', '#7a4512', r=.34, m=1, wear=('#f2c267', .2, 1, .5), grime=('#2a0c04', .8), micro='satin')
    paint('S', 'cerk', '#2a0709', '#1f0506', r=.36, m=.3, wear=('#7a2a1c', .3, .5, .3), grime=('#0a0203', .6)); paint('K', 'cerk', '#1d0c0c', '#150808', r=.2, m=.4, wear=('#a8643a', .25, .9, .45), grime=('#080202', .6))
    paint('J', 'cer', '#b3121c', '#8c0a14', r=.07, m=.15, wear=('#ff8f6a', .1, .2, .25), grime=('#3a0206', .5)); paint('T', 'cerk', '#3a1710', '#1c0a08', r=.22, m=.55, wear=('#d69a52', .2, 1, .5), grime=('#0c0403', .7))
    for a, b in (('cer', 'G'), ('cer2', 'GD'), ('cerk', 'S'), ('gm', 'GD'), ('gm2', 'GD'), ('acc', 'G'), ('brass', 'G'), ('black', 'K')): SPEC[a] = dict(SPEC[b])
    SPEC['steel'].update(col='#7d4a1c', c2='#6a3c14')
# ── 머리 (목 관절이 원점, 앞 +y) ──
PH = [(44, [(0, -2), (9, -2), (13.4, -3.4), (17.4, -2), (19, 3.4), (18.2, 9.6), (16, 17.4), (8.6, 23.8), (0, 25.8)]), (58, [(0, 0), (8, 0), (11.6, -2.6), (14.2, -.8), (15, 4.2), (13.8, 9.4), (11.8, 15.2), (6.6, 20.4), (0, 22.4)]),
  (76, [(0, 1), (7.6, 1), (10.8, -2.2), (12.8, 0), (13, 4.8), (11.8, 9.6), (9.4, 14.6), (5.2, 18.8), (0, 20.8)]), (96, [(0, 1.6), (6.6, 1.6), (9.4, -2.2), (11, .2), (11, 4.4), (9.8, 8.8), (7.6, 13), (4.2, 16.6), (0, 18.2)]),
  (114, [(0, 1.0), (5.4, 1.0), (7.4, -3.4), (8.8, -1.2), (8.8, 2.8), (7.8, 6.6), (5.8, 10.2), (3.2, 13), (0, 14.4)]), (128, [(0, -1.0), (3.8, -1.0), (5.2, -5.8), (6.4, -3.6), (6.4, 0), (5.6, 3.4), (4.2, 6.4), (2.3, 8.6), (0, 9.8)]),
  (139, [(0, -4.6), (2.2, -4.6), (3.0, -9.2), (4.0, -7.0), (4.0, -3.6), (3.4, -.6), (2.6, 1.8), (1.4, 3.4), (0, 4.2)]), (146, [(0, -9.6), (.8, -9.6), (1.1, -12.4), (1.7, -11.2), (1.7, -8.4), (1.5, -6.4), (1.1, -4.8), (.6, -3.8), (0, -3.2)])]
PHJ = [(24, [(0, -25), (7, -24.4), (13, -21.6), (16.6, -15), (15.8, -11), (10, -11), (0, -11)]), (42, [(0, -23.4), (6.6, -22.6), (12.4, -19.2), (14.8, -13), (13.2, -8.6), (9, -10.4), (0, -10.4)]), (62, [(0, -20.4), (5.8, -19.6), (10.8, -16.2), (12.4, -10.6), (10.8, -6.6), (7.4, -10), (0, -10)]),
  (86, [(0, -17.8), (4.8, -17), (8.8, -13.8), (10, -9.2), (8.6, -6), (5.8, -9.6), (0, -9.6)]), (106, [(0, -15.2), (3.4, -14.6), (6.2, -12.2), (7, -8.9), (5.8, -6.8), (3.8, -9.2), (0, -9.2)]), (120, [(0, -11.8), (1.2, -11.6), (2.1, -10.9), (2.5, -9.7), (2.1, -8.9), (1.3, -9.5), (0, -9.5)])]
SKULL = [(-22, 0, 19, 22, 22), (-8, 1, 21.4, 25, 23), (8, 2, 23.4, 28, 23), (22, 2, 23.2, 28.4, 21), (36, 2, 21.4, 26.6, 16), (50, 2, 18.0, 22.6, 9), (60, 2, 15.6, 19.0, 4)]
def crest(B, scale=1.0):
    """볏: 눈알 무늬가 있는 긴 깃 다섯 장이 정수리에서 뒤로 물결침"""
    C = [((0, 34, 27), (0, 14, 41), (0, -22, 48), (0, -64, 43), (0, -98, 46), (0, -116, 57))]; C += [((k * 8, 28, 25.6), (k * 14, 6, 38), (k * 21, -32, 42), (k * 27, -72, 36), (k * 30, -102, 36), (k * 32, -120, 45)) for k in (1, -1)] + [((k * 14, 22, 20.6), (k * 23, -2, 27), (k * 32, -36, 27.6), (k * 38, -70, 19), (k * 41, -94, 16), (k * 43, -108, 22)) for k in (1, -1)]
    for i, P in enumerate(C):
        k = 0 if i == 0 else (1 if P[0][0] > 0 else -1); N = [(k * .35, -.2, 1), (k * .75, 0, .8), (k * .6, .1, .9)] if k else [(0, -.1, 1)]; P = [P[0]] + [tuple(np.array(P[0]) + (np.array(q) - np.array(P[0])) * scale) for q in P[1:]]
        B.add('head', quillf(P, N, [11.5, 10.6, 9.4][(i + 1) // 2], 'eye', ['F2', 'F3', 'F2'][(i + 1) // 2], 16, 4, .10, 0, .7, 1.0, rnd=.3 + .1 * i)); fr, L = path(P, N)
        p, d, n, s = fr(.855); M_ = Matrix((s, d, n)).transposed().to_4x4(); M_.translation = p + n * .9; r = [5.4, 5.0, 4.4][(i + 1) // 2]
        B.add('head', xf(lathe([(-.2, r), (.9, r - .3), (1.1, r - 1.5), (.2, r - 1.9)], 'G', (0, 0), 'z', 16, caps=False), M_ @ Matrix.Diagonal((.82, 1.25, 1, 1)))); B.glow('head', xf(ball((0, 0, .2), 1, 'x', 10), M_ @ Matrix.Diagonal(((r - 1.7) * .82, (r - 1.7) * 1.25, 1.5, 1)))); B.glow('head', quillglow(P, N, .8, .05, .74, .9, 8))
def phead(crest_=1.0):
    """불사조 머리: 세공한 금 부리, 금테 눈, 솜깃 정수리, 물결치는 볏"""
    B = Beast(); R = np.random.RandomState(11); ny = 30; f = lambda d=0, m='G': flow(PH, m, ny, d); pr = lambda P, m='dark', a=6: prism(P, a, 60, m, 'x')
    K = Spine(SKULL, 8); B.add('head', K.core(0, K.T, .93, 20, 7, 'S'))
    # 부리: 몸 + 콧등 능선 + 입술 테 + 마디 새김 + 검은 끝
    bk = f(0); cut(bk, *[pr(rp([(70, 9.0), (77, 12.6), (82, 10.4), (76, 7.4)], 1.4, 3), 'dark', 7)] and two(pr(rp([(70, 9.0), (77, 12.6), (82, 10.4), (76, 7.4)], 1.4, 3), 'dark', 7))); B.add('head', bk)
    B.add('head', pcut(f(.9), [(-4.6, 40), (-3.6, 92), (-1.6, 130), (0, 150), (1.6, 130), (3.6, 92), (4.6, 40)], 2, 60, 'z', 'G', .7, 1)); B.add('head', *sympl(f(.7), [(50, -4.6), (52, 2.4), (80, 3.6), (104, 2.6), (122, -.6), (136, -5), (147, -12.4), (136, -11), (118, -5.4), (96, -3.6), (70, -4.2)], 2, 60, 'x', 'G', .6, 1))
    B.add('head', pcut(f(.55), [(126, 30), (131, 5), (135, -2), (133, -14), (152, -14), (152, 30)], -40, 40, 'x', 'T', .5, 1)); [B.add('head', *sympl(f(.45), [(a, 5), (a + 6, 13), (a + 2.5, 30), (a + 5.6, 30), (a + 9.4, 13), (a + 3.2, 5)], 1, 60, 'x', 'GD', .3, .6)) for a in (84, 95, 106)]
    # 이마 금관: 부리 뿌리를 감싸고 세 갈래 불꽃으로 솟음
    for k, P in ((0, [(0, 62, 22), (0, 52, 27.6), (0, 38, 33), (0, 24, 41)]), (1, [(6.6, 60, 20.6), (9, 50, 26.2), (11.4, 38, 30.6), (14.6, 26, 36.6)]), (1, [(12, 58, 15.6), (15.6, 49, 19.8), (18.6, 38, 23.6), (22.4, 26, 27.6)])):
        o = ribbon(P, [(-2.6, -1.2), (0, -1.6), (2.6, -1.2), (1.5, .9), (0, 1.7), (-1.5, .9)], [1.5, 1.35, .95, .08], 'G', 6, up=(0, .6, .8)); B.add('head', *(two(o) if k else [o]))
    band = pcut(flow([(y, [(a, b) for a, b in s]) for y, s in PH], 'G', ny, 1.7), [(50, -6), (55.5, 8), (52.5, 32), (59.5, 32), (62.5, 8), (57, -6)], -60, 60, 'x', 'G', .6, 1); B.add('head', band)
    B.add('head', *two(xf(lathe([(0, 2.6), (1.4, 2.2), (2.0, 1.2), (2.2, .02)], 'J', (0, 0), 'z', 14, caps=False), Matrix.Translation((9.2, 57.4, 21.2)) @ rot4('y', 52)))); B.add('head', xf(lathe([(0, 3.6), (1.6, 3.1), (2.6, 1.7), (2.9, .02)], 'J', (0, 0), 'z', 16, caps=False), Matrix.Translation((0, 57.4, 23.2)) @ rot4('x', -14) @ Matrix.Diagonal((.85, 1.3, 1, 1))))
    # 눈: 검은 눈가면 + 금테 + 타오르는 눈동자 + 치켜 올라간 금 눈썹
    eye = [(47.4, 7.6), (41, 12.6), (33, 14.4), (26.4, 12.8), (29, 8.6), (35.6, 5.6), (42.4, 5.4)]; skin = lambda d, m: K.warp(loft([[(a, t, b) for a, b in inset(ccw(K.sec(28)(t)), -d)] for t in np.linspace(1, K.T - 1, 22)], m, 'sk')); ea = lambda d: inset(ccw(eye), d)
    B.add('head', *sympl(skin(1.4, 'K'), [(56, 1.6), (52, 10), (42, 16.4), (31, 18), (20, 16.4), (8, 19.6), (16, 11), (22, 4.4), (33, .2), (46, -.8)], 4, 60, 'x', 'K', .6, 1.4, minus=lambda: [pr(ea(-.2))])); ring_ = lambda: skin(2.5, 'G'); B.add('head', *sympl(ring_(), ea(-2.4), 4, 60, 'x', 'G', .5, .6, minus=lambda: [pr(ea(.1))]))
    e = isect(skin(1.5, 'x'), pr(ea(.3), 'x', 6)); cut(e, prism(circ(36.8, 9.8, 1.9, 16), 4, 60, 'x', 'x')); [B.glow('head', o, 'eye', 'glow_eye') for o in two(e)]; B.add('head', *two(isect(skin(1.2, 'dark'), prism(circ(36.8, 9.8, 2.4, 16), 6, 60, 'dark', 'x'))))
    br = ribbon([(12.6, 56, 14.6), (18.0, 47, 17.6), (22.4, 36, 20.6), (25.4, 22, 22.8), (28.6, 4, 27), (33.4, -18, 34)], [(-3.0, -1.4), (2.4, -2.2), (3.6, -1.0), (2.4, .9), (0, 1.8), (-2.8, 1.2)], [.5, 1.0, 1.15, 1.0, .72, .06], 'G'); B.add('head', *two(br))
    # 솜깃: 부리에서 뒤로 갈수록 길어짐, 뺨에는 긴 수염깃
    def keep(a, t): y = K.C(t)[0].y; z = math.sin(a) * 24; return not (y > 54 or (20 < y < 52 and -2 < z < 18 and abs(math.cos(a)) > .5) or (y > 30 and z < -8))
    sz = lambda t: (float(np.interp(t, [0, K.T * .5, K.T], [24, 16, 9])), float(np.interp(t, [0, K.T * .5, K.T], [6.2, 4.8, 3.6]))); tmp, tmf = dict(GROUPS), dict(FLOATS); GROUPS.clear(); FLOATS.clear()
    coat(K, K.T - 5, 4, sz, lambda t, a, r: 'F4' if r < .25 + .5 * t / K.T else 'F3', 'hackle', (.2, 1.6), 1.35, .44, seed=5, ang=keep, nu=3, nv=2, t=.5, quill=.5); Q, Qf = [[o for L in D.values() for o in L] for D in (GROUPS, FLOATS)]; GROUPS.clear(); GROUPS.update(tmp); FLOATS.clear(); FLOATS.update(tmf); B.add('head', *Q); [o.__setitem__('over', 1) for o in Qf]; B.add('head', *Qf)
    for i in range(6):
        for k in (1, -1): z0 = 2 - i * 4.2; L = 46 - abs(i - 2) * 6; B.add('head', quillf([(k * (20.6 - i * .9), 22 - i * 1.6, z0), (k * (25.6 - i * .8), 6, z0 - 1.5 - i * .6), (k * (28.4 - i * 1.2), 6 - L * .6, z0 - 3.5 - i * 1.4), (k * (31 - i * 1.6), 6 - L, z0 - 1.5 - i * 1.6)], [(k, .2, .2), (k * .9, 0, .4)], 5.2, 'hackle', 'F3' if i % 2 else 'F4', 6, 2, .1, 0, .6, .6, rnd=R.rand()))
    # 아래 부리
    jf = lambda d=0, m='G': flow(PHJ, m, 20, d); B.add('jaw', jf(0), *sympl(jf(.7), [(40, -9), (62, -6.6), (86, -6), (108, -6.8), (121, -9), (108, -11), (86, -10), (62, -11.6), (44, -14)], 3, 60, 'x', 'G', .5, .8), pcut(jf(.5), [(104, -30), (109, -4), (130, -4), (130, -30)], -40, 40, 'x', 'T', .5, .8))
    B.add('jaw', prism(rp([(40, -11), (100, -10), (112, -9.6), (100, -8.6), (60, -8.4), (40, -9)], .3, 2), -3.6, 3.6, 'J', 'x', ch=1.2)); B.glow('jaw', prism([(-1.0, 50), (1.0, 50), (.4, 108), (-.4, 108)], -8.5, -8.1, 'x', 'z')); B.glow('head', prism([(-1.5, 56), (1.5, 56), (.7, 118), (-.7, 118)], .1, .9, 'x', 'z'))
    if crest_: crest(B, crest_)
    return B
# ── 날개 ──
def pwing(k, S0, E0, W0, H0, prim, sec, ter=(), name='wing_l', W=(15, 14, 13), cat='body', seed=7, mats=('F1', 'F2', 'F3'), bright=True):
    """불사조 날개. S0 어깨 · E0 팔꿈치 · W0 손목 · H0 손끝, prim/sec/ter = 깃 끝 자리 (앞전 바깥 → 몸 쪽). k 옆 (1 오른쪽)"""
    R = np.random.RandomState(seed); m = lambda p: np.array((p[0] * k, p[1], p[2]), float); S0, E0, W0, H0 = [m(q) for q in (S0, E0, W0, H0)]; T = [[m(q) for q in t] for t in (prim, sec, ter)]; key = dict(bone='root', cat=f'{cat}@{name}'); mid = lambda a, b, u: a * (1 - u) + b * u; o = []
    Bs = [[mid(H0, W0, i / max(1, len(prim) - 1)) for i in range(len(prim))], [mid(W0, E0, (i + .5) / max(1, len(sec))) for i in range(len(sec))], [mid(E0, S0, (i + .6) / max(1, len(ter)) * .8) for i in range(len(ter))]]
    def nrm(b, t, lead): n = np.cross(lead, t - b) * k; n /= np.linalg.norm(n); return n if n[2] > 0 or abs(n[2]) < .2 and n[0] * k > 0 else -n
    flat_ = [(b, t, g, i) for g in range(3) for i, (b, t) in enumerate(zip(Bs[g], T[g]))]; n_all = len(flat_); LD = [W0 - H0, E0 - W0, S0 - E0]
    for z, (b, t, g, i) in enumerate(flat_):
        n = nrm(b, t, -LD[g]); d = t - b; L = np.linalg.norm(d); bow = np.cross(n, d) / L * k; w = W[g]; r1, r2 = R.uniform(-1, 1, 2); lay = -.55 * z + .3 * (z % 2); sw = bow * L * (.07 if g == 0 else .04)
        P = [b - d * .03, b + d * .33 + n * L * .045 + sw, b + d * .70 + n * L * .035 + sw * .9, t + n * r1 * 2]; sl = [(R.uniform(.50, .62), 1), (R.uniform(.70, .80), -1 if z % 2 else 1)] if g == 0 else [(R.uniform(.6, .8), 1)]
        o.append(quillf(P, [n, n + np.array((k * .10, 0, .05))], w * (1 + .05 * r2), 'flight', mats[0], 9, 4, .14, .24, .8, 1.0, off=lay, rnd=R.rand(), slits=sl, side=1)); glow(quillglow(P, [n, n], 1.0, .30, .86, lay + 1.35, 7), 'ember', 'glow_acc', **key)
        for c, (f_, wf, mt, up_, pf) in enumerate(((.60, .88, mats[1], 2.3, 'flight'), (.36, .80, mats[2], 3.9, 'body'))): # 큰 덮깃 · 가운데 덮깃
            P2 = [b - d * .03 + n * up_ * .5, b + d * f_ * .4 + n * (L * .045 + up_ * .9), b + d * f_ * (1 + .05 * R.uniform(-1, 1)) + n * (L * .03 + up_)]; o.append(quillf(P2, [n], w * wf * (1 + .06 * R.uniform(-1, 1)), pf, mt, 5, 4, .16, .08, .6, .7, off=lay * .4, rnd=R.rand()))
    add(*o, **key)
    # 팔: 잔깃으로 덮인 앞전
    A = Spine([(*S0, 9.5, 9, 9), (*mid(S0, E0, .5), 9.2, 8.6, 8.6), (*E0, 7.6, 7.4, 7.4), (*mid(E0, W0, .5), 7.2, 6.8, 6.8), (*W0, 6.4, 6.2, 6.2), (*H0, 3.6, 3.4, 3.4)], 6); add(A.core(0, A.T, .92, 10, 9, 'S'), **key); coat(A, A.T - 1, 6, lambda t: (20 - 7 * t / A.T, 6.6 - 2.2 * t / A.T), lambda t, a, r: mats[2] if r < .75 else 'F4', 'body', (.2, 1.5), 1.3, .5, seed=seed + 1, nu=3, nv=2, **key)
    # 손끝의 금 발톱 + 어깨 금장식
    dh = Vector(H0 - W0).normalized(); add(tooth(tuple(Vector(H0) - dh * 3), tuple(dh + Vector((0, -.1, .1))), 3.4, 20, (0, -7, -1), 'G', 10), **key); INFO.setdefault('pivot', {})[name] = [round(float(q) / 1e3, 5) for q in S0]
def sunbrooch(x, y, z, R=13, side=(1, -1), cat='body', node='heart', rays=12, tilt=0):
    """해 모양 금장식: 가운데 타는 보석, 둘레에 불꽃 살"""
    for k in side:
        M_ = Matrix.Translation((k * x, y, z)) @ Matrix.Rotation(k * tilt * D2R, 4, 'Y') @ Matrix.Rotation(math.pi / 2 * k, 4, 'Y'); o = [lathe([(-5, R * .74), (1.6, R * .74), (2.6, R * .66), (2.6, R * .52), (1.2, R * .47), (-5, R * .47)], 'G', (0, 0), 'z', 32, caps=False)]
        for i in range(rays): a = 2 * math.pi * i / rays; L = R * (.62 if i % 2 else .36); c, s = math.cos(a), math.sin(a); tw = .5; o.append(sweep([((R * .66 + L * u) * math.cos(a + tw * .35 * u * u), (R * .66 + L * u) * math.sin(a + tw * .35 * u * u), 1.0 - 1.6 * u) for u in np.linspace(0, 1, 6)], [(-2.4, -1), (2.4, -1), (1.2, .7), (0, 1.3), (-1.2, .7)], 'G', 'ray', sc=[1, .95, .85, .66, .4, .05]))
        add(*[xf(q, M_) for q in o], bone='root', cat=cat); glow(xf(ball((0, 0, 0), 1, 'x', 16), M_ @ Matrix.Diagonal((R * .48, R * .48, R * .26, 1))), node, 'glow_acc', 'root', f'{cat}@{node}')
