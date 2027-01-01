# 황금 불사조 센티넬 — 총 몸통이 없음. 불사조 한 마리가 통째로 총이 됨: 벌린 부리가 총구, 긴 목이 총열, 몸이 기관부, 눈알 무늬 꽁지깃이 어깨받침, 움켜쥔 불의 결정이 탄창
from phx import *
from sentinel import MAG, Z
HP = (0, 486, 68.5); PITCH, JAW = 4.5, -12.5
BODY = [(-98, 69, 8, 9, 8), (-82, 68, 13, 14, 13), (-58, 66, 18.0, 20, 19), (-24, 64, 21.6, 25.6, 25.6), (12, 62, 22.8, 28.0, 28.6), (52, 60, 23.0, 29.4, 28.6), (92, 59, 25.6, 31.4, 41.0), (128, 58.6, 27.4, 32.6, 48.6), (166, 58, 26.4, 32.4, 41.0), (204, 59.6, 21.8, 30.0, 29.4), (246, 61.4, 18.4, 27.4, 25.4),
        (300, 62, 17.0, 26.4, 26.2), (356, 62, 16.8, 26.2, 27.4), (410, 63.6, 17.4, 25.8, 26.2), (452, 66, 18.6, 25.4, 24.6), (490, 68.6, 19.6, 24.4, 23.4)]
def hue(t, r, R0=(-90, 490)):
    """등 → 머리: 자주 · 진홍 · 주황 · 황금 · 밝은 금 (경계는 섞임)"""
    return ('F0', 'F1', 'F2', 'F3', 'F4')[int(np.clip(t + (r - .5) * .36 + .5, 0, 4))]
def model():
    S = Spine(BODY); at = S.at; yy = lambda t: S.C(t)[0].y; well = lambda: [prism(rect(-13.4, 104.5, 13.4, 151, 3), -14, 44, 'dark', 'z')]
    core = S.core(2, S.T - 2, .93, 18, 12, 'S'); cut(core, *well()); add(core)
    inwell = lambda p: abs(p.x) < 17 and 99 < p.y < 156 and p.z < 24; seat = lambda p: abs(p.x) < 11.5 and -16 < p.y < 100 and p.z > 84; grip_ = lambda p: abs(p.x) < 11 and -22 < p.y < 44 and p.z < 40; trig_ = lambda p: abs(p.x) < 8 and 44 < p.y < 72 and p.z < 40; skip = lambda p: inwell(p) or seat(p) or grip_(p) or trig_(p)
    def size(t): y = yy(t); return float(np.interp(y, [-90, -20, 60, 150, 220, 320, 480], [40, 46, 46, 42, 36, 31, 24])), float(np.interp(y, [-90, -20, 60, 150, 220, 320, 480], [9.5, 11.5, 11.8, 11.0, 8.6, 7.2, 5.6]))
    def mat(t, a, r): y = yy(t); b = math.sin(a); return hue(float(np.interp(y, [-90, 40, 150, 260, 380, 480], [.1, .6, 1.2, 2.0, 3.0, 3.9])) - .9 * max(0, b) + 1.0 * max(0, -b), r)
    lit = lambda i, t: None if i % 3 or yy(t) < -60 else 'seam%d' % int(np.clip((470 - yy(t)) / 530 * 9, 0, 8))
    coat(S, S.T - 4, 24, size, mat, lambda u: PROF['hackle'](u) if False else PROF['body'](u), (.3, 2.1), 1.3, .44, skip=skip, lit=lit, seed=21)
    # 목덜미 갈기: 긴 금빛 깃이 목을 타고 흐름
    R = np.random.RandomState(4)
    for i, y in enumerate(np.linspace(232, 470, 15)):
        for k in (1, -1):
            if R.rand() < .12: continue
            t = at(y); a = math.pi / 2 - k * R.uniform(.18, .95); L = R.uniform(52, 74); P = [tuple(skinpt(S, t - L * u, a - k * .25 * u, h)) for u, h in ((0, .5), (.35, 3.0), (.7, 5.4), (1, 8.4))]; n = skinpt(S, t, a, 2) - S.C(t)[0]; add(quillf(P, [tuple(n)], R.uniform(4.6, 6.0), 'hackle', 'F4' if R.rand() < .4 else 'F3', 7, 2, .1, 0, .6, .6, rnd=R.rand()))
    # ── 머리 ──
    HM = Matrix.Translation(HP) @ rot4('x', PITCH); pj = Vector((0, 34, -9)); phead(.94).place(HM, Mj=Matrix.Translation(HM @ pj) @ rot4('x', JAW) @ Matrix.Translation(-pj)); pivot('head', *HP); pivot('jaw', *(HM @ pj))
    with Part('root', 'barrel'): add(lathe([(500, 6.6), (585, 6.6)], 'GD', (0, Z), seg=20))
    with Part('root', 'muz'): add(lathe([(560, 7.0), (566, 8.6), (572, 7.6), (590, 7.8), (600, 9.6), (603, 9.8), (603, 8.2), (596, 5.6), (572, 5.2)], 'G', (0, Z), 'y', 28, caps=False))
    glow(lathe([(573, 5.1), (573.2, .02)], 'x', (0, Z), 'y', 20, caps=False), 'heat', 'glow_acc', 'root', 'muz@heat'); glow(lathe([(582, 8.2), (583, 8.8), (588, 8.8), (589, 8.2)], 'x', (0, Z), 'y', 24, caps=False), 'heat', 'glow_acc', 'root', 'muz@heat')
    # ── 목걸이 · 해 장식 ──
    for y, w in ((214, 5.2), (222, 3.0)): t = at(y); add(S.warp(loft([[(a, t + q, b) for a, b in inset(ccw(S.sec(26)(t)), -h)] for q, h in ((-w, 1.0), (-w * .7, 3.2), (w * .7, 3.2), (w, 1.0))], 'G', 'torc')))
    t = at(214); [add(xf(lathe([(0, 2.8), (1.3, 2.3), (2.1, 1.2), (2.3, .02)], 'J', (0, 0), 'z', 14, caps=False), Matrix.Translation(skinpt(S, t, a, 2.9)) @ (skinpt(S, t, a, 5) - S.C(t)[0]).to_track_quat('Z', 'Y').to_matrix().to_4x4())) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
    sunbrooch(27.6, 118, 60, 12.5, tilt=0)
    # ── 꽁지: 눈알 무늬 긴 깃이 어깨받침 ──
    with Part('root', 'stock'):
        TL = [((0, -78, 72), (0, -138, 88), (0, -200, 84), (0, -258, 54), (0, -290, 8), (0, -288, -34)), *[q for k in (1, -1) for q in (((k * 6, -80, 76), (k * 15, -140, 99), (k * 25, -206, 100), (k * 31, -262, 78), (k * 32, -300, 44), (k * 29, -306, 14)), ((k * 9, -80, 66), (k * 19, -136, 69), (k * 25, -196, 52), (k * 24, -244, 18), (k * 19, -264, -22), (k * 13, -254, -52)), ((k * 7, -76, 58), (k * 14, -122, 46), (k * 17, -170, 20), (k * 14, -204, -16), (k * 9, -212, -50), (k * 5, -198, -74)))]]
        for i, P in enumerate(TL):
            k = 0 if i == 0 else (1 if P[0][0] > 0 else -1); N = [(0, .2, 1), (0, -.7, .7), (0, -1, .1)] if k == 0 else [(k * .7, .1, .8), (k * .95, -.2, .4), (k * .9, -.5, .2)]; W = (17, 15, 16, 14)[(i + 2) % 3 + 1 if i else 0]; add(quillf(P, N, W, 'eye', ('F2', 'F2', 'F1', 'F2')[(i + 2) % 3 + 1 if i else 0], 15, 4, .07, 0, .9, 1.3, rnd=.2 + .09 * i)); fr, L = path(P, N)
            glow(quillglow(P, N, 1.25, .16, .76, 1.5, 12), 'ember', 'glow_acc', 'root', 'stock@seam8'); p, d, n, s = fr(.862)
            for h in (1, -1): # 눈알 무늬: 금테 안에 타는 보석 (양면)
                M_ = Matrix((s, d, n * h)).transposed().to_4x4(); M_.translation = p + n * h * (.9 if h > 0 else 1.2); r = W * .50; add(xf(lathe([(-.5, r), (1.2, r - .5), (1.5, r - 2.2), (.1, r - 2.8)], 'G', (0, 0), 'z', 16, caps=False), M_ @ Matrix.Diagonal((.80, 1.30, 1, 1)))); add(xf(lathe([(.1, r - 2.4), (.9, r * .55), (1.3, r * .30)], 'J', (0, 0), 'z', 14, caps=False), M_ @ Matrix.Diagonal((.80, 1.30, 1, 1)))); glow(xf(ball((0, 0, .8), 1, 'x', 12), M_ @ Matrix.Diagonal((r * .33, r * .52, 1.5, 1))), 'ember', 'glow_acc', 'root', 'stock@seam8')
            for q in np.linspace(.20, .70, 6): # 깃대에서 갈라져 나온 불꽃 깃
                for h in (1, -1): p, d, n, s = fr(q + R.uniform(-.03, .03)); l = R.uniform(22, 32) * (1 - .25 * q); add(quillf([tuple(p), tuple(p - (-d) * l * .4 + s * h * l * .30), tuple(p + d * l * .95 + s * h * l * .46)], [tuple(n)], 3.6, 'flame', 'F3' if R.rand() < .5 else 'F2', 5, 2, .1, 0, .5, .5, rnd=R.rand()))
        # 꽁지 덮깃
        for j in range(11): a = math.radians(-70 + 320 * j / 10 - 0) if False else 2 * math.pi * j / 11 + .2; t = 30; p = [tuple(skinpt(S, t, a, .6)), tuple(skinpt(S, t - 30, a, 4.5)), tuple(skinpt(S, t - 62, a, 9.5)), tuple(skinpt(S, t - 88 - 8 * (j % 2), a, 13))]; n = skinpt(S, t, a, 2) - S.C(t)[0]; add(quillf(p, [tuple(n)], 10.5, 'flight', 'F1' if j % 3 else 'F0', 7, 4, .22, 0, .7, .9, rnd=R.rand(), slits=[(.72, 1)]))
    # ── 다리: 깃 덮인 허벅지, 금비늘 정강이, 결정을 움켜쥔 발톱 ──
    for k in (1, -1):
        TH = Spine([(k * 31.5, 184, 8, 7, 8, 8), (k * 32, 184, 22, 10.5, 12, 12), (k * 28, 178, 38, 14, 16, 16), (k * 21, 166, 54, 13, 16, 16)], 6); add(TH.core(0, TH.T, .9, 12, 6, 'S')); coat(TH, TH.T, 9, lambda t: (22, 6.2), lambda t, a, r: hue(1.6 + 1.2 * (1 - t / TH.T), r), 'body', (.2, 1.6), 1.3, .46, seed=31 + k, nu=3, nv=2)
        add(leg([(k * 31.6, 185, 13), (k * 31.5, 178, 0), (k * 24.5, 164, -12)], [5.6, 4.6, 5.0], [((-k * .30, -1, -.34), (-k * 4, 0, -2)), ((-k * .05, -.82, -.78), (-k * 5, -2, 4)), ((-k * .22, -.95, .30), (-k * 4, 0, 2)), ((k * .5, .75, -.5), (-k * 2, 0, -5))], tl=18, tr=3.1, mat='G', claw='T', spur=False))
    # 탄창 입구: 금 잎사귀 테
    c = prism(rect(-17.2, 101.4, 17.2, 154, 5, 4), 4, 15, 'G', 'z', ch=1.4); cut(c, *well()); add(c)
    for q in np.linspace(0, 2 * math.pi, 15)[:-1]: x, y = 16.4 * math.cos(q), 127.7 + 25.4 * math.sin(q); add(tooth((x, y, 9), (x * .012, -(y - 127.7) * .004, 1), 3.4, 17, (x * .10, (y - 127.7) * .05, 0), 'G', 7))
    # ── 날개 ──
    PR = [(112, 130, 133), (124, 94, 131), (131, 56, 124), (132, 20, 113), (127, -12, 99), (117, -40, 84), (104, -60, 68), (89, -74, 54)]; SC = [(77, -82, 45), (66, -82, 41), (56, -78, 40), (47, -70, 42), (40, -60, 46)]; TR = [(35, -48, 52), (31, -34, 59), (28, -18, 66)]
    for k, nm in ((-1, 'wing_l'), (1, 'wing_r')): pwing(k, (17, 164, 80), (37, 104, 103), (57, 160, 123), (73, 176, 129), PR, SC, TR, nm)
    # ── 손잡이: 깃 덮인 다리, 금고리와 홍옥 ──
    gz = lambda z: (.5 * (gback(z) + gfront(z)), .5 * (gfront(z) - gback(z))); G = Spine([(0, gz(z)[0], z, w, gz(z)[1] + q, gz(z)[1] + q) for z, w, q in ((-62, 12.6, -3.2), (-50, 12.6, -2.8), (-34, 12.8, -2.4), (-16, 13.2, -2.2), (2, 13.6, -2.0), (20, 14.2, -.4), (36, 14.8, 1.2))], 6); add(G.core(0, G.T, .95, 18, 8, 'S')); coat(G, G.T - 2, 27, lambda t: (25, 7.0), lambda t, a, r: hue(float(np.interp(t, [0, G.T], [2.3, .5])), r), 'body', (.2, 1.3), 1.3, .47, seed=8, nu=4, nv=2, quill=.35, skip=lambda p: p.y > 40 and p.z > 12)
    for z0, h, e in ((-62.5, 5.5, 1.6), (-54.5, 2.2, 1.1)): add(G.warp(loft([[(a, t, b) for a, b in inset(ccw(G.sec(26)(max(t, 0))), -d)] for t, d in ((z0 + 62, e - 1.2), (z0 + 62.8, e), (z0 + 62 + h - .8, e), (z0 + 62 + h, e - 1.2))], 'G', 'ferr')))
    y0 = gz(-63)[0]; add(xf(lathe([(0, 1.0), (3.2, .96), (6.4, .74), (9.0, .42), (10.4, .02)], 'J', (0, 0), 'z', 12), Matrix.Translation((0, y0, -62)) @ Matrix.Diagonal((11.0, 18.0, -1, 1)))); [add(tooth((11.6 * math.cos(q), y0 + 19 * math.sin(q), -60), (.05 * math.cos(q), .05 * math.sin(q), -1), 3.0, 13, (-9 * math.cos(q), -13 * math.sin(q), 0), 'G', 7)) for q in np.linspace(0, 2 * math.pi, 11)[:-1]]
    # 방아쇠울: 금 덩굴
    V = [(0, 103, 20), (0, 104.4, 8), (0, 99, -2), (0, 84, -5.4), (0, 64, -4.6), (0, 50, 1.4), (0, 42, 14)]; add(sweep(catmull(V, 6), [(4.2, 0), (2.6, 1.7), (-2.6, 1.7), (-4.2, 0), (-2.6, -1.7), (2.6, -1.7)], 'G', 'guard', up=(1, 0, .01), sc=list(np.interp(np.linspace(0, 1, 37), [0, .5, 1], [1.15, .85, 1.1]))) if False else sweep(catmull(V, 6), [(a * 4.4, b * 2.0) for a, b in sup(2.4, 12)], 'G', 'guard', sc=list(np.interp(np.linspace(0, 1, 37), [0, .5, 1], [1.15, .86, 1.1])))); add(sweep(catmull([(0, 94, -3.6), (0, 84, -12), (0, 72, -13.4), (0, 66, -8.6), (0, 71, -5.6), (0, 74, -8.6)], 6), [(a * 2.4, b * 1.9) for a, b in sup(2.2, 8)], 'G', 'curl', sc=list(np.linspace(1.1, .35, 31))))
    # ── 조준경: 깃털 목깃을 두른 금빛 망원경 ──
    with Part('root', 'optic'):
        add(digiscope(-46, 146, 120, 20, 95, mat='S', shell='G', legs=(10, 80), glowm='glow_acc')); O = Spine([(-36, 120, 23.8, 19.0, 19.0), (-20, 120, 23.8, 19.0, 19.0), (4, 120, 19.6, 15.8, 15.8), (56, 120, 19.2, 15.6, 15.6), (84, 120, 20.4, 17.0, 17.0), (112, 120, 23.4, 19.4, 19.4), (143, 120, 23.6, 20.0, 20.0)], 6); coat(O, O.T + 2, 25, lambda t: (28, 7.4), lambda t, a, r: hue(float(np.interp(t, [20, 90, 176], [.5, 1.5, 3.2])), r), 'body', (.3, 2.2), 1.3, .5, seed=14, nu=4, nv=2, cat='optic')
        HX = lambda s_, r=2.4: rp([(-23.2 * s_, 120), (-13.2 * s_, 120 - 18.4 * s_), (13.2 * s_, 120 - 18.4 * s_), (23.2 * s_, 120), (13.2 * s_, 120 + 18.4 * s_), (-13.2 * s_, 120 + 18.4 * s_)], r, 3); bz = hull([(-48.5, HX(1.04)), (-47, HX(1.10)), (-40, HX(1.10)), (-36.5, HX(1.03))], 'G', 0); cut(bz, prism(HX(.90, 1.8), -60, -20, 'GD', 'y')); add(bz)   # 뒤 화면을 두른 금 액자
        for i, a in enumerate(np.linspace(0, 2 * math.pi, 7)[:-1]): x, z = 24.8 * math.cos(a), 120 + 20.0 * math.sin(a) * 1.12; add(xf(lathe([(0, 2.5), (1.2, 2.1), (1.9, 1.1), (2.1, .02)], 'J', (0, 0), 'z', 12, caps=False), Matrix.Translation((x, -43.4, z)) @ Vector((math.cos(a), 0, math.sin(a))).to_track_quat('Z', 'Y').to_matrix().to_4x4()))
        add(tubeh(142, 148, 24.5, 20.4, 'G', (0, 120), 'y', 36, .8))
        for k in (1, -1):
            for i, (y1, z1, L) in enumerate(((-32, 146, 1), (-38, 137, .9), (-38, 127, .8), (-30, 118, .7))): add(quillf([(k * 20.6, 34 + i * 3, 124 - i * 2.4), (k * 25.2, 6, 126 + (z1 - 126) * .4), (k * 28.5, y1, z1)], [(k, 0, .3)], 6.6, 'flight', ('F3', 'F2', 'F2', 'F1')[i], 6, 4, .12, .1, .6, .7, off=i * -.7, rnd=.2 * i))
            add(xf(lathe([(-2, 6.6), (1.6, 6.2), (2.4, 4.6), (1.0, 4.0)], 'G', (0, 0), 'z', 20, caps=False), Matrix.Translation((k * 21.6, 36, 121)) @ rot4('y', 90 * k))); glow(xf(ball((0, 0, 0), 1, 'x', 12), Matrix.Translation((k * 22.2, 36, 121)) @ Matrix.Diagonal((2.4, 4.2, 4.2, 1))), 'ember', 'glow_acc', 'root', 'optic')
    # ── 움직이는 부품 ──
    with Part('bolt'):
        add(prism(rp([(-9, -74), (-11, -60), (-7, -22), (7, -22), (11, -60), (9, -74), (0, -80)], 2, 3), 84.5, 90.5, 'G', 'z', ch=1.4))
        for x, y1, z1, w in ((0, -88, 99, 8.6), (9, -80, 95, 7.4), (-9, -80, 95, 7.4)): add(quillf([(x * .5, -26, 91), (x * .8, -54, 95), (x * 1.4, y1, z1)], [(x * .03, -.1, 1)], w, 'flight', 'F2' if x else 'F3', 7, 4, .14, 0, .8, .9, off=(0 if x else 1.0), rnd=.5))
    trig('G')
    with Part('magrel'): add(rod((-16.6, 54, 24), (16.6, 54, 24), 3.6, 'G', 20, .9))
    with Part('mag'):
        add(MAG.seg(0, 27, -1.0, -1.0, 'GD', 1, r=4)); add(MAG.seg(15, 21, 1.6, 1.6, 'G', 1.2, r=5)); add(*[q for i in (0, 1) for q in slug((-3.4 if i else 3.4, 111, 11.6 - i * 5), (0, 1, .04), 4.0, 32)])
        hexr = lambda t, k: [(x * 12.4 * k, *MAG.p(t, n * 21.5 * k)) for x, n in ((1, -.42), (1, .42), (0, 1), (-1, .42), (-1, -.42), (0, -1))]; add(loft([hexr(t, k) for t, k in ((20, .80), (30, 1.06), (64, .96), (92, .74), (112, .03))], 'J', 'gem')); add(loft([hexr(t, k) for t, k in ((84, .84), (86, .89), (89, .87), (91, .79))], 'G', 'band'))
        for j, (x, n) in enumerate(((1, -.42), (1, .42), (0, 1), (-1, .42), (-1, -.42), (0, -1))): # 모서리마다 금 불꽃이 결정을 움켜쥠
            P = [(x * 12.4 * k, *MAG.p(t, n * 21.5 * k)) for t, k in ((16, 1.0), (28, 1.12), (42, 1.10), (58, 1.0))]; add(sweep(catmull(P, 5), [(2.6, -.9), (1.2, 1.2), (-1.2, 1.2), (-2.6, -.9)], 'G', 'prong', up=(x, n, .01), sc=list(np.linspace(1.15, .12, 16))))
            x2, n2 = ((1, .42), (0, 1), (-1, .42), (-1, -.42), (0, -1), (1, -.42))[j]; c = lambda t, k, w: ((x * (1 - w) + x2 * w) * 12.4 * k, *MAG.p(t, (n * (1 - w) + n2 * w) * 21.5 * k)); q = [c(38, 1.045, .5), c(56, 1.0, .68), c(76, .88, .5), c(56, 1.0, .32)]; mid = Vector(c(56, 0, .5)); nn = (Vector(c(56, 1, .5)) - Vector((0, *MAG.p(56)))).normalized(); V_ = [tuple(Vector(p) + nn * .25) for p in q]; g_ = mesh(V_, [(0, 1, 2, 3)], 'x', 'flame'); face(g_, tuple(nn)); glow(g_, 'ember')
    # 잔탄 화면: 금 액자
    for h, d in ((15.2, 0), (11.6, 1.0)): add(prism(rp([(34, 70 - h * .55), (26, 70), (34, 70 + h * .55), (82, 70 + h * .55), (90, 70), (82, 70 - h * .55)], 1.5, 3), -28.6 - d, -18, 'G' if d == 0 else 'K', 'x', ch0=.8))
    ammo((-29.9, 58, 70), (-1, 0, 0), (0, -1, 0), 27, 10)
if __name__ == '__main__':
    reset(); palette(); fpal(); accent(PACC); fpal(); model(); run('phoenix_sentinel', PACC, glow=(1, .55, .10))
