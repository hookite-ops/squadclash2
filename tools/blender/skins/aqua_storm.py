# 아쿠아 메카 스톰 — 총 몸통이 없음. 기계 메갈로돈 한 마리가 통째로 기관총: 벌린 입이 총구, 등판이 급탄 덮개, 아가미가 방열구, 꼬리지느러미가 어깨받침, 배에 안은 기뢰가 탄통
from mech import *
from tech import vgrip, slug, knob, port
AACC = '#2af0ff'; Z = 64
def apal():
    """먼바다 남색 등 · 흰 세라믹 배 · 짙은 강철 뼈대 · 구조대 주황"""
    paint('A', 'cer', '#1f78b4', '#18669f', r=.31, m=.22, wear=('#a9c9da', .28, .7, .45), grime=('#04141f', .6), rub=1.14); SPEC['A'].update(grad=(40, 112, '#0b2c49'), caus=.20)
    paint('W', 'cer', '#dfe8ec', '#cfdbe1', r=.30, m=0, wear=('#8296a1', .36, .3, .5), grime=('#3d5560', .6), rub=1.03)
    paint('S', 'cerk', '#121a21', '#0d141a', r=.36, m=.45, wear=('#5d7180', .28, .9, .5), grime=('#04070a', .6), rub=1.2)
    paint('B', 'gm', '#2b3a46', '#24313c', r=.34, m=.85, wear=('#8fa6b5', .26, 1, .55), grime=('#090f14', .65))
    paint('C', 'steel', '#8fa3b0', '#8195a2', r=.22, m=1, wear=('#dbe8ef', .16, 1, .5), grime=('#1a2830', .7)); paint('T', 'chrome', '#d9e4e9', '#c3d0d7', r=.17, m=.75, wear=('#f4fafc', .14, 1, .3), grime=('#22343d', .75))
    paint('O', 'cer', '#f0661a', '#dd5a12', r=.34, m=0, wear=('#8d8f90', .34, .5, .6), grime=('#3a1504', .6)); paint('M', 'rub', '#8e2530', '#6d1822', r=.30, m=.05, wear=None, grime=('#1f0408', .7)); paint('U', 'grip', '#131a20', '#10161b', r=.66, m=0, wear=('#2f3c46', .5, 0, .35), grime=('#080c10', .4))
    for a, b in (('cer', 'W'), ('cer2', 'B'), ('cerk', 'S'), ('gm', 'B'), ('gm2', 'S'), ('acc', 'O'), ('brass', 'O'), ('black', 'S'), ('steel', 'C'), ('grip', 'U'), ('copper', 'O')): SPEC[a] = dict(SPEC[b])
    SPEC['ink'].update(col='#9fb9c8', c2='#9fb9c8', under='#175f95'); SPEC['inkw'].update(col='#dfe8ec', c2='#dfe8ec', under='#175f95')
#        y,   z,  옆, 위, 아래
BODY = [(-268, 73, 5.8, 8.2, 7.8), (-240, 73, 8.0, 11.6, 11), (-204, 72, 12.0, 17, 16), (-158, 70, 17.6, 24.4, 23), (-106, 68, 23, 32.4, 31), (-52, 66.4, 27, 38, 36), (0, 65.6, 29.2, 40.6, 39), (54, 65, 31, 42.4, 41), (112, 64, 33.4, 44, 47), (160, 63.5, 35.6, 44.8, 51), (212, 63.5, 37.4, 44.8, 52.5),
        (262, 63.5, 37.8, 43.8, 49), (312, 64, 36.8, 41.8, 41.5), (356, 64.6, 35.2, 40, 36), (400, 65, 33.6, 39.2, 35.4), (440, 65.4, 33.4, 38.6, 36)]
HP = (0, 438, 67.4); HS = (1.17, 1.04, 1.10); PITCH, JAW = 6.0, -15.0
HD = [(-12, [(0, -8), (12, -9), (22, -10), (28.4, -6), (30.2, 4), (29.4, 14), (25.6, 24.4), (17.4, 32.4), (8.2, 36), (0, 36.8)]), (20, [(0, -4), (12, -5), (23, -8), (29.4, -5), (31.2, 4), (30.4, 13.4), (26.2, 23.6), (17.8, 31.4), (8.4, 34.8), (0, 35.6)]),
      (50, [(0, 2), (12, 1), (23, -6), (29, -4), (30.8, 4), (29.8, 13), (25.6, 22.6), (17.4, 30), (8.2, 33.4), (0, 34.2)]), (85, [(0, 5), (12, 4), (22, -5), (27.4, -3.4), (29, 4), (27.8, 12.4), (23.6, 21.2), (16.2, 28), (7.8, 31.2), (0, 32)]),
      (118, [(0, 6.4), (10, 5.4), (18.6, -3.6), (23.6, -2.2), (25, 4), (24, 11), (20.2, 18.8), (13.8, 24.8), (6.6, 27.6), (0, 28.4)]), (146, [(0, 7.6), (7.6, 6.8), (13.6, -.8), (17.8, .6), (19.4, 5.4), (18.8, 10.8), (15.8, 16.8), (10.6, 21.4), (5.0, 23.6), (0, 24.2)]),
      (168, [(0, 8), (4.6, 7.4), (8.2, 3.6), (11.6, 4.2), (13.4, 7.8), (12.8, 11.4), (10.6, 15.4), (7.0, 18.6), (3.2, 20.2), (0, 20.6)]), (184, [(0, 9.4), (2, 9.3), (3.8, 8.4), (5.8, 8.6), (7, 10.2), (6.8, 12.2), (5.6, 14.2), (3.6, 15.8), (1.6, 16.6), (0, 16.8)]), (191, [(0, 11.6), (.6, 11.6), (1.2, 11.4), (1.8, 11.5), (2.2, 12), (2.1, 12.6), (1.7, 13.2), (1.1, 13.7), (.5, 13.9), (0, 14)])]
JW = [(8, [(0, -33.4), (10, -33), (20.4, -29.4), (27.6, -20.4), (29.4, -11), (24.4, -9), (12, -11), (0, -11)]), (40, [(0, -32.4), (10, -31.8), (20, -28), (27, -19.4), (28.4, -9), (24.2, -5), (14, -12), (0, -13)]), (75, [(0, -29), (9, -28.4), (18, -25), (24.2, -17), (25.4, -7.6), (21.2, -4), (12.6, -11.6), (0, -12.6)]),
      (106, [(0, -24), (7, -23.4), (13.8, -20.4), (18.2, -14), (18.8, -6.6), (15.2, -3.4), (8.6, -10), (0, -11)]), (128, [(0, -17.4), (3.8, -17), (7.4, -15), (9.6, -11), (9.8, -6), (7.6, -4), (4, -8), (0, -8.8)]), (136, [(0, -12.4), (1, -12.2), (2, -11.4), (2.8, -10), (2.8, -8), (2.2, -7), (1, -8.4), (0, -8.8)])]
def shark_head():
    """상어 머리 (목 관절이 원점, 앞 +y): 남색 이마 장갑 · 흰 입술판 · 두 줄 칼날 이빨 · 렌즈 눈 · 로렌치니 감각점"""
    B = Beast(); f = lambda d=0, m='S': flow(HD, m, 34, d); g = lambda d=0, m='S': flow(JW, m, 26, d); px = lambda P, a=6, m='dark': prism(P, a, 60, m, 'x')
    eye = (96, 12.6); socket = lambda: [px(circ(*eye, 11.4, 20), 8)]
    B.add('head', f(-1.0)); B.add('jaw', g(-1.0))
    # 이마 장갑: 앞으로 뻗은 콧등판 + 뒤로 갈라진 목덜미판, 눈 위에서 꺾여 내려옴
    brow = [(-8, 14), (26, 13), (48, 17), (74, 21), (98, 23.4), (112, 20), (126, 12.6), (150, 9.6), (176, 9.4), (200, 11), (200, 60), (58, 60), (50, 44), (44, 60), (-8, 60)]
    B.add('head', pcut(f(1.5), [(y, z) for y, z in brow if y >= 50] + [(52, 18)], -60, 60, 'x', 'A', .7, 1.2)); B.add('head', pcut(f(2.4), [(-9, 15), (26, 14), (46, 17.4), (48.6, 30), (42, 60), (-9, 60)], -60, 60, 'x', 'A', .7, 1.2))
    B.add('head', pcut(f(2.7), [(56, 60), (64, 26), (118, 20), (172, 12), (184, 60)], -5.4, 5.4, 'x', 'A', .6, .8)); B.add('head', pcut(f(3.3), [(92, 60), (96, 24), (104, 24), (100, 60)], -4.0, 4.0, 'x', 'O', .3, .3))
    # 흰 입술판 · 볼판 (이빨 위를 덮으며 앞으로)
    B.add('head', *sympl(f(1.7), [(54, -12), (54, 2.5), (80, 3), (84, -.6), (112, -.6), (118, 6.6), (150, 6.6), (182, 9.0), (197, 10.2), (197, -12)], 3, 60, 'x', 'W', .6, 1.0)); B.add('head', *sympl(f(2.2), [(-9, -14), (-9, 10), (24, 9), (46, 12.6), (70, 14.6), (77.6, 5.8), (72, 5.6), (50, 5.2), (46, -14)], 3, 60, 'x', 'W', .6, 1.0))
    # 눈 둘레 검은 가면 + 눈
    B.add('head', *sympl(f(1.1), [(82, 3.4), (74, 12), (78, 19), (98, 21), (111, 17.6), (120, 9.6), (112, 2)], 4, 60, 'x', 'S', .5, 1.0, minus=socket)); s_ = f(0); nx = .93
    lens_eye(B, (27.4, 96, 12.6), (nx, .22, .12), 8.6)
    br = ribbon([(28.6, 74, 17.6), (29.6, 86, 20.8), (28.6, 100, 21.6), (25.6, 113, 18.0), (22.6, 124, 12.4)], [(-2.4, -2.0), (2.0, -2.4), (3.0, -.6), (1.6, 1.5), (-2.4, 2.0)], [.55, 1.05, 1.1, .9, .2], 'A', 5); B.add('head', *two(br))
    # 콧구멍 · 감각점
    B.add('head', *sympl(f(2.6), [(146, 9.6), (160, 10.8), (163, 13.2), (150, 12.8)], 4, 60, 'x', 'S', .4, .7)); K = f(1.5)
    for (y, z) in ((132, 15.5), (139, 14.4), (146, 16.8), (136, 19), (153, 16.2), (127, 20.4), (143, 20.4), (160, 16.6)):
        for o in two(isect(f(1.75, 'x'), px(circ(y, z, .95, 8), 2))): B.glow('head', o)
    # 턱: 흰 아래턱판 + 검은 이음 + 턱 모터
    B.add('jaw', *sympl(g(1.3), [(40, -60), (40, -10.5), (76, -9.6), (106, -8.4), (126, -7.6), (142, -8), (142, -60)], 1.4, 60, 'x', 'W', .6, 1.0)); B.add('jaw', *sympl(g(1.9), [(7, -60), (7, -15), (22, -13), (36, -12.8), (36, -60)], 1.4, 60, 'x', 'A', .6, 1.0)); B.add('jaw', pcut(g(2.2), [(60, -60), (60, -21), (104, -17), (112, -60)], -6.4, 6.4, 'x', 'A', .5, .8))
    hinge = xf(lathe([(0, 9.4), (5.6, 9.4), (7.0, 8.2), (7.0, 5.4), (5.6, 4.8), (5.6, 2.2), (7.6, 1.8), (7.6, .02)], 'B', (0, 0), 'z', 26, caps=False), Matrix.Translation((26.6, 17, -12)) @ rot4('y', 90)); B.add('head', *two(hinge)); B.add('head', *two(xf(lathe([(4.8, 7.6), (6.1, 7.6), (6.1, 6.0), (4.8, 6.0)], 'O', (0, 0), 'z', 24, caps=False), Matrix.Translation((27.8, 17, -12)) @ rot4('y', 90))))
    for o in two(rod((28.4, 26, 3), (26.8, 64, -14), 2.5, 'C', 12)) + two(rod((28.8, 22, 4.6), (28.0, 46, -6), 3.7, 'B', 12)): B.add('head', o)   # 턱을 당기는 유압 막대
    # 잇몸과 이빨
    lip = [(23.4, 52, -5), (23, 68, -5.4), (22.0, 85, -5), (20.4, 102, -4.6), (18.0, 118, -3.6), (14.6, 134, -2.2), (10.6, 150, .6), (6.4, 164, 3.6), (2.2, 173, 5.6)]; lj = [(23.0, 44, -5), (22.4, 60, -4.4), (21.0, 76, -4), (18.6, 92, -3.6), (15.4, 106, -3.4), (11.8, 117, -3.6), (7.4, 126, -4.2), (2.5, 131, -4.8)]
    gum = lambda L, dz: ribbon([(a * .93, b - 1, c + dz) for a, b, c in L], [(-3.6, -2.2), (0, -2.8), (3.6, -2.2), (3.0, 2.2), (-3.0, 2.2)], [1] * (len(L) - 1) + [.7], 'M', 4); B.add('head', *two(gum(lip, 3.4))); B.add('jaw', *two(gum(lj, -3.2)))
    def row(L, n, u0, u1, sz, d, k_in, dz, node):
        C = np.array(catmull(L, 8)); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; q /= q[-1]; at = lambda u: np.array([np.interp(u, q, C[:, j]) for j in range(3)])
        for i in range(n):
            u = u0 + (u1 - u0) * i / (n - 1); p = at(u); tg = at(min(1, u + .02)) - at(max(0, u - .02)); tg /= np.linalg.norm(tg); o_ = np.array((tg[1], -tg[0], 0.)); w, h = sz(u); p = p - o_ * k_in + np.array((0, 0, dz)); B.add(node, *two(toothblade(p, (o_[0] * .10 - tg[0] * .10, o_[1] * .1 - tg[1] * .22, d), o_, w, h, 1.9, 0)))
    row(lip, 11, .04, .97, lambda u: (14.6 - 6.5 * abs(u - .55), 16.5 - 9.5 * abs(u - .60)), -1, 1.6, .8, 'head')
    row(lip, 8, .12, .92, lambda u: (9.6, 9.0 - 3 * abs(u - .6)), -1, 5.4, 1.0, 'head'); row(lj, 10, .04, .95, lambda u: (10.6 - 3.4 * u, 13.4 - 6 * abs(u - .62)), 1, 1.4, -.4, 'jaw'); row(lj, 7, .12, .9, lambda u: (7.4, 7.4), 1, 5.0, -.8, 'jaw')
    # 입안: 붉은 혀판 + 빛나는 목구멍 줄
    B.add('jaw', prism(rp([(30, -13.4), (100, -12.2), (114, -10.6), (100, -8.8), (40, -9.6)], 1, 2), -9, 9, 'M', 'x', ch=2.4)); B.glow('jaw', prism([(-.9, 44), (.9, 44), (.5, 104), (-.5, 104)], -8.9, -8.4, 'x', 'z'))
    for y in (36, 50, 64, 78): B.add('head', isect(f(-.2, 'M'), prism(rect(-22, y - 2.6, 22, y + 2.6, 1), -3, 8, 'M', 'z')))
    return B
def porthole(y, zc, R=22.0, r=16.6):
    """잠수함 창 조준경: 볼트로 조인 둥근 창틀 + 물결 유리. 조준점은 게임이 그림"""
    with Part('cover', 'ironr'):
        P = [(y - 5.5, r), (y - 6.4, r + 1.2), (y - 6.4, R - 2.0), (y - 4.6, R - .4), (y - 1.0, R), (y + 3.4, R), (y + 5.4, R - 1.6), (y + 5.4, r + .6), (y + 4.4, r)]; o = lathe(P + [P[0]], 'C', (0, zc), 'y', 44, caps=False); weld(o); add(o)
        b = lathe([(y - 3.6, R - .4), (y - 3.6, R + 1.5), (y + 2.6, R + 1.5), (y + 2.6, R - .4)], 'S', (0, zc), 'y', 44, caps=False); cut_ = prism([(-60, zc - 60), (60, zc - 60), (60, zc + 9), (-60, zc + 9)], y - 20, y + 20, 'S', 'y'); weld(b)
        add(*boltring(Matrix.Translation((0, y - 6.3, zc)) @ rot4('x', 90), (R + r) * .5 - .2, 10, 1.25, 1.3, 'S', .31))
        ft = prism(rp([(-12, 104), (12, 104), (14.5, 111), (19.0, zc - 8), (-19.0, zc - 8), (-14.5, 111)], 1.5, 3), y - 4.6, y + 3.6, 'S', 'y', ch=1.2); cut(ft, lathe([(y - 30, R - 1.2), (y + 30, R - 1.2)], 'S', (0, zc), 'y', 44)); add(ft)
        for k in (1, -1): add(xf(lathe([(-4.4, 3.4), (4.4, 3.4)], 'B', (0, 0), 'y', 14), Matrix.Translation((k * (R + 1.6), y, zc + 1)))); add(prism(rp([(k * (R - 1), zc - 3.4), (k * (R + 2.5), zc - 2.6), (k * (R + 2.5), zc + 4.6), (k * (R - 1), zc + 5.4)], .6, 2), y - 2.8, y + 2.8, 'O' if k > 0 else 'B', 'y', ch=.6))
        glow(lathe([(y - 5.0, r - .05), (y - 4.4, r - .9), (y - 3.4, r - .9), (y - 2.8, r - .05)], 'x', (0, zc), 'y', 40, caps=False), 'ember', 'glow_acc', 'cover', 'ironr@eye')
        g = circ(0, zc, r + .3, 36); glow(face(mesh([(a, y + 1.5, b) for a, b in g], [tuple(range(len(g)))], 'x'), (0, -1, 0)), 'lens', 'glass')
def finplate(st, M_, cat, top='A', bot='W', bone='root', lines=(.36, .68), le=5.2, te=.26, tip='O', d=.0, glowk='x', edge='C', tm='W'):
    """지느러미 한 장: 검은 뼈대 위에 앞전 금속날 · 윗판 · 아랫판 · 흰 뒷날개 · 틈의 빛줄기. st 는 foil 자리표(안쪽 → 끝)"""
    Q = curve_st(st, 13); s0, s1 = st[0][0], st[-1][0]; at_ = lambda s: [float(np.interp(s, [q[0] for q in Q], [q[i] for q in Q])) for i in (1, 2)]; ss = np.linspace(s0 - 2, s1 + 4, 15); A_ = [at_(s) for s in ss]
    lin_ = lambda f: [(f(a, b), s) for (a, b), s in zip(A_, ss)]; band = lambda f, g: lin_(f) + lin_(g)[::-1]; put = lambda o: add(xf(o, M_), bone=bone, cat=cat); full = foil(Q, 'A', d)
    put(foil(Q, 'S', d - 1.0, grow=-1.6)); L1 = lambda a, b: a - le * max(.35, (a - b) / (st[0][1] - st[0][2])); T1 = lambda a, b: b + (a - b) * te
    o = isect(dup(full), prism(band(lambda a, b: a + 6, lambda a, b: L1(a, b)), -40, 40, edge, 'x')); put(bevel(setmat(o, edge), .3, 1, 30))
    cs = [s0 - 1] + [s0 + (s1 - s0) * q for q in lines] + [s1 + 2]
    hm = lambda a, b: .5 * (L1(a, b) - 1.3 + T1(a, b) + 1.5)  # 끝이 얇아져도 앞뒤 경계가 엇갈리지 않게
    for i in range(len(cs) - 1):
        zs = prism([(-400, cs[i] + .7), (600, cs[i] + .7), (600, cs[i + 1] - .7), (-400, cs[i + 1] - .7)], -40, 40, 'A', 'x')
        for (lo, hi, m) in (((-40, 0, top), (0, 40, bot)) if top != bot else ((-40, 40, top),)):
            mm = tip if (tip and i == len(cs) - 2) else m; o = isect(dup(full), prism(band(lambda a, b: max(L1(a, b) - 1.3, hm(a, b) + .15), lambda a, b: min(T1(a, b) + 1.5, hm(a, b) - .15)), lo, hi, mm, 'x')); isect(o, dup(zs)); put(bevel(setmat(o, mm), .35, 1, 30))
    o = isect(dup(full), prism(band(T1, lambda a, b: b - 8), -40, 40, tm, 'x')); put(bevel(setmat(o, tm), .3, 1, 30))
    g = isect(foil(Q, 'x', d - .35), prism(band(lambda a, b: T1(a, b) + 1.2, lambda a, b: T1(a, b) + .3), -40, 40, 'x', 'x')); glow(xf(g, M_), glowk, 'glow_acc', bone, cat); rm(full)
def spt(S, y, ang, h=0):
    """몸 겉의 자리와 바깥 방향: y 자리, ang 각도(0 오른쪽 · 90 위)"""
    t = S.at(y); f = lambda q: (lambda p, a, u, s: p + a * s[0] + u * s[1])(*S.C(t), (lambda w, u, d: (math.copysign(abs(math.cos(q)) ** (2 / 2.25), math.cos(q)) * w, math.copysign(abs(math.sin(q)) ** (2 / 2.25), math.sin(q)) * (u if math.sin(q) > 0 else d)))(*S.size(t))); q = ang * D2R; p, e = f(q), f(q + .02) - f(q - .02); n = S.C(t)[1].cross(S.C(t)[2]); o = e.cross(n).normalized(); o = o if o.dot(p - S.C(t)[0]) > 0 else -o; return p + o * h, o
def extras(S, sk, shell):
    px = lambda P, a=4, m='dark': prism(P, a, 60, m, 'x')
    # ── 가슴지느러미: 어깨 모터에 달린 조종 날개 ──
    for k, nm in ((-1, 'wing_l'), (1, 'wing_r')):
        o_ = Vector((k * 31, 0, 43)); sp = Vector((k * .90, 0, -.436)); ya = Vector((0, 1, 0)); M_ = Matrix((ya.cross(sp), ya, sp)).transposed().to_4x4() if k > 0 else Matrix((sp.cross(ya) * -1, ya, sp)).transposed().to_4x4(); M_.translation = o_
        flip = M_.to_3x3() @ Vector((1, 0, 0)); tb = ('W', 'A') if flip.z < 0 else ('A', 'W')
        finplate([(4, 303, 236, 5.4), (30, 296, 232, 4.8), (66, 276, 222, 3.8), (104, 246, 207, 2.8), (134, 216, 193, 1.9), (150, 193, 184, .9)], M_, f'body@{nm}', top=tb[1], bot=tb[0], lines=(.30, .62, .88), le=6.4)
        add(lathe([(236, 5.0), (238, 8.0), (254, 8.6), (256, 7.4), (282, 7.4), (284, 8.6), (300, 8.0), (303, 4.6)], 'B', (k * 31.5, 42), 'y', 22)); add(*[lathe([(y, 7.5), (y + .5, 9.3), (y + 3.5, 9.3), (y + 4, 7.5)], 'C', (k * 31.5, 42), 'y', 22) for y in (259, 275)]); glow(lathe([(265.5, 7.5), (266, 8.5), (272, 8.5), (272.5, 7.5)], 'x', (k * 31.5, 42), 'y', 22, caps=False), 'x', 'glow_acc', cat='body@seam5')
        pivot(nm, k * 31.5, 270, 42)
        # 배지느러미
        sp2 = Vector((k * .70, 0, -.714)); M2 = Matrix((ya.cross(sp2), ya, sp2)).transposed().to_4x4(); M2.translation = Vector((k * 14, 0, 41)); tb2 = ('W', 'A') if (M2.to_3x3() @ Vector((1, 0, 0))).z < 0 else ('A', 'W')
        finplate([(2, -52, -88, 3.6), (18, -60, -90, 3.0), (36, -74, -95, 2.0), (48, -88, -100, .9)], M2, 'body', top=tb2[1], bot=tb2[0], lines=(.52,), le=4)
    # ── 꼬리지느러미 (어깨받침) · 둘째 등지느러미 · 뒷지느러미 ──
    I_ = Matrix.Identity(4); DN = Matrix.Translation((0, 0, 146)) @ Matrix.Diagonal((1, 1, -1, 1))
    with Part('root', 'stock'):
        finplate([(74, -226, -286, 5.0), (92, -238, -285, 4.4), (118, -260, -291, 3.4), (146, -286, -304, 2.4), (170, -309, -318, 1.4), (182, -322, -327, .7)], I_, 'stock', top='A', bot='A', lines=(.34, .66, .9), le=6)
        finplate([(74, -226, -286, 5.0), (92, -238, -285, 4.4), (114, -257, -290, 3.3), (138, -279, -301, 2.2), (158, -300, -310, 1.2), (168, -312, -317, .7)], DN, 'stock', top='A', bot='A', lines=(.40, .88), le=6)
        add(ball((0, 0, 0), 1, 'B', 20)) if False else None; add(xf(lathe([(-9.6, 6), (-7.6, 9.2), (7.6, 9.2), (9.6, 6)], 'B', (0, 0), 'x', 24), Matrix.Translation((0, -244, 73)))); add(*two(xf(lathe([(9.2, 5.4), (10.6, 5.0), (10.6, 3.0), (9.4, 2.4)], 'O', (0, 0), 'x', 20, caps=False), Matrix.Translation((0, -244, 73)))))
    finplate([(88, -132, -168, 3.4), (102, -144, -172, 2.6), (116, -160, -178, 1.7), (124, -172, -182, .8)], I_, 'body', top='A', bot='A', lines=(.55,), le=4); finplate([(94, -140, -172, 3.0), (108, -152, -177, 2.2), (120, -166, -182, 1.2), (126, -176, -185, .7)], DN, 'body', top='A', bot='A', lines=(.55,), le=4)
    # ── 앞손잡이 고리: 몸을 감은 강철 하네스 ──
    t0, t1 = S.at(351), S.at(379); h_ = sk(4.6, 'B', t0, t1); isect(h_, prism([(-80, -20), (80, -20), (80, 49), (-80, 49)], 300, 420, 'B', 'y')); add(bevel(setmat(h_, 'B'), 1.2, 1, 28)); add(*two(rod((32, 365, 46), (42, 365, 46), 5.0, 'C', 6)))
    add(prism(rp([(345, 31), (385, 31), (379, 20), (351, 20)], 1.5, 3), -12.5, 12.5, 'B', 'x', ch=1.8))
    with Part('root', 'fgrip'): add(vgrip(365, -42, 24, mat='U', hw=13, d=28, cap='O'))
    # ── 손잡이 · 방아쇠울 ──
    gz = lambda z: (.5 * (gback(z) + gfront(z)), .5 * (gfront(z) - gback(z))); G = Spine([(0, gz(z)[0], z, w, gz(z)[1] + q, gz(z)[1] + q) for z, w, q in ((-63, 13.0, -2.6), (-50, 12.8, -2.0), (-34, 12.8, -1.6), (-16, 13.1, -1.4), (2, 13.7, -1.2), (20, 15.4, .4), (38, 18.4, 3))], 6); gs = skin_(G, 26, 7)
    add(G.core(0, G.T, .97, 24, 12, 'U')); g1 = lambda h, m: gs(h, m)
    for P, m, h in (([(-60, 60), (-5, 60), (-1.5, 20), (-4, 2), (-7, -20), (-9.5, -44), (-12, -57), (-60, -57)], 'A', 1.0), ([(-60, -59.4), (60, -59.4), (60, -90), (-60, -90)], 'C', 1.3), ([(36.5, 34), (37, 12), (33, -4), (31, -22), (27.6, -40), (25, -57), (60, -57), (60, 34)], 'B', .7)): add(pcut(g1(h, m), P, -40, 40, 'x', m, .5, 1))
    for i in range(6): z = -48 + i * 11; add(*sympl(g1(1.1, 'U'), para(gback(z) + 6.5, gfront(z) - 8.5, z, z + 6.4, 2.2, 1.6), 5, 40, 'x', 'U', .8, 1))
    add(xf(lathe([(0, 1), (1.6, 1), (2.6, .86)], 'O', (0, 0), 'z', 24), Matrix.Translation((0, gz(-64)[0], -62.4)) @ Matrix.Diagonal((10.5, 17.5, -1, 1))))
    V = [(0, 104, 24), (0, 105.4, 10), (0, 100, -1), (0, 85, -5.0), (0, 64, -4.2), (0, 50, 1.6), (0, 42, 14)]; add(sweep(catmull(V, 6), [(a * 5.0, b * 2.3) for a, b in [(math.cos(q), math.sin(q)) for q in np.linspace(0, 2 * math.pi, 11)[:-1]]], 'B', 'guard', sc=list(np.interp(np.linspace(0, 1, 37), [0, .5, 1], [1.2, .9, 1.15])))); trig('O')
    add(*pcut_list(sk)) if False else None
    # ── 노리쇠 ──
    with Part('bolt'): add(knob(31, 63.4, 38, L=8, r=4.4, mat='O', stem=8)); add(box(-14, 8, 26, 155, 60.6, 66, 'C', ch=.8))
    with Part('magrel'): add(rod((-33, 54, 29), (33, 54, 29), 3.6, 'O', 20, .9)) if False else add(rod((-25.5, 54, 27), (25.5, 54, 27), 3.8, 'O', 20, .9))
    # ── 탄통: 배에 안은 기뢰 ──
    with Part('mag'):
        yc, zc, R_ = 154, -36, 49; o = lathe([(-28.5, 20), (-27.6, 31), (-22.5, 41.5), (-13, R_ - 1.2), (-5, R_), (5, R_), (13, R_ - 1.2), (22.5, 41.5), (27.6, 31), (28.5, 20)], 'B', (yc, zc), 'x', 44); add(o)
        add(lathe([(-4.4, R_ - .4), (-3.8, R_ + 1.7), (3.8, R_ + 1.7), (4.4, R_ - .4)], 'O', (yc, zc), 'x', 44)); nk = prism(rp([(108, -6), (200, -6), (200, 29, 2), (108, 29, 2)], 3, 3), -22.5, 22.5, 'S', 'x', ch=3); add(nk); add(prism(rp([(101, 15), (207, 15), (207, 29.6), (101, 29.6)], 3, 4), -27, 27, 'B', 'x', ch=3)); add(prism(rp([(118, 26), (192, 26), (192, 47), (118, 47)], 2, 3), -13.5, 13.5, 'S', 'x', ch=1.4)); [add(*slug((-10, 130 + 12 * i, 48.6), (1, 0, 0), 3.8, 24)) for i in range(5)]
        for i, a in enumerate((-202, -164, -126, -90, -54, -16, 22)):
            d = Vector((0, math.cos(a * D2R), math.sin(a * D2R))); q = Matrix.Translation(Vector((0, yc, zc)) + d * (R_ + .2)) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); add(xf(lathe([(-1, 7.6), (1.8, 7.0), (2.4, 4.6), (9.4, 3.9), (10.2, 4.7), (12.2, 4.7), (12.8, 3.6)], 'C', (0, 0), 'z', 16), q)); glow(xf(lathe([(12.6, 3.7), (14.6, 3.2), (16.2, 1.9), (16.8, .02)], 'x', (0, 0), 'z', 14, caps=False), q), 'ember', 'glow_acc', 'mag', 'body')
        for k in (1, -1):
            q = Matrix.Translation((k * 27.6, yc, zc)) @ rot4('y', 90 * k); add(xf(lathe([(-1, 21.5), (1.4, 21.5), (2.6, 20), (2.6, 16.2), (1.2, 15), (-.4, 15)], 'C', (0, 0), 'z', 32, caps=False), q)); add(*boltring(q @ Matrix.Translation((0, 0, 2.6)), 18.2, 8, 1.3, 1.2, 'S')); add(xf(lathe([(.1, 15.2), (.3, .02)], 'S', (0, 0), 'z', 24, caps=False), q))
            for j in range(3): a = 2 * math.pi * j / 3 + math.pi / 2; c_ = [(r * math.cos(a + w), r * math.sin(a + w)) for r, w in ((5.4, -.50), (13.2, -.44), (13.8, 0), (13.2, .44), (5.4, .50), (4.6, 0))]; glow(xf(prism(ccw(c_), .2, 1.3, 'x', 'z'), q), 'ember', 'glow_acc', 'mag', 'body')
            add(xf(lathe([(0, 3.6), (1.8, 3.4), (2.2, 2.4), (2.2, .02)], 'O', (0, 0), 'z', 18, caps=False), q)); [add(xf(box(r0, r1, -1.5, 1.5, .2, 1.9, 'B', ch=.4), q @ Matrix.Rotation(2 * math.pi * j / 3 - math.pi / 2, 4, 'Z'))) for j in range(3) for r0, r1 in ((3, 15.4),)]
    # ── 기뢰를 붙드는 집게 ──
    for k in (1, -1):
        for y, d in ((113, 1), (195, -1)): P = [(k * 24, y, 30), (k * 33.5, y + d * 2, 18), (k * 34.5, y + d * 8, 2), (k * 30, y + d * 15, -10), (k * 25.5, y + d * 19, -15)]; add(ribbon(P, [(-5, -1.6), (5, -1.6), (4, 1.8), (-4, 1.8)], [1.15, 1.1, 1, .8, .25], 'C', 5, up=(k, 0, .2)))
    # ── 잔탄 화면 · 빛 ──
    p, n = spt(S, 64, 150, 3.0); ammo(tuple(p + n * 1.9), tuple(n), (0, -1, 0), 27, 10); u = Vector((0, -1, 0)); v = n.cross(u); M_ = Matrix((u, v, n)).transposed().to_4x4(); M_.translation = p
    with Part('cover'): b = prism(rp([(-19, 0), (-15.5, -7.6), (15.5, -7.6), (19, 0), (15.5, 7.6), (-15.5, 7.6)], 1.2, 3), -4, 1.6, 'S', 'z', ch=1.0); add(xf(b, M_))
    for o in two(shell(3.4, px([(206, 81.5), (303, 81.5), (303, 83.1), (206, 83.1)]))): glow(o, 'x', 'glow_acc', cat='body@seam4')
    for o in two(shell(1.2, px([(-31, 80.4), (200, 80.4), (200, 82.0), (-31, 82.0)]))): glow(o, 'x', 'glow_acc', cat='body@seam5')
def scar(s, pts, w=2.6):
    """긁힌 흉터: 칠이 벗겨져 강철이 드러난 길쭉한 자국"""
    L = len(pts); W_ = [w * math.sin(math.pi * (i + .35) / (L + .1)) ** .7 for i in range(L)]; d = np.array(pts[-1], float) - np.array(pts[0], float); n = np.array((-d[1], d[0])) / np.linalg.norm(d); P = [tuple(np.array(p) + n * q * .5) for p, q in zip(pts, W_)] + [tuple(np.array(p) - n * q * .5) for p, q in zip(pts[::-1], W_[::-1])]; fplate(s, P, -.5, .8, 'C', 4)
def detail():
    R = np.random.RandomState(8)
    for q in ('L', 'R'):
        s = Side(q); L = q == 'L'; sg = -1 if L else 1
        # 어깨판: 이음 홈 · 통풍구 · 이름
        fgroove(s, [(208, 74), (226, 74), (234, 66), (286, 66), (297, 74), (300, 74)], 1.0, .5, r=2); fgroove(s, [(248, 66), (248, 55)], .9, .45); [fscrew(s, y, z, 1.9, 'hex', 'C') for y, z in ((208, 56), (208, 95), (290, 56), (303, 89))]
        ftext(s, 'MEGALODON', 259, 72.2, 5.2, 'inkw', 'Orbitron', sp=1.15); ftext(s, 'AQ-08  DEPTH 11000', 268, 58.6, 3.0, 'ink', 'ChakraPetch', sp=1.1); [fflat(s, para(210 + 4.6 * i, 212.6 + 4.6 * i, 56.5, 63.5, 3.4), 'O') for i in range(5)]
        [fvent(s, 216 + i * 9, 88, 219 + i * 9, 99, 1.6, 'dark', .5) for i in range(7)]
        # 목덜미 · 엉덩이판
        fgroove(s, [(404, 60), (424, 60)], .9, .45); [fscrew(s, y, z, 1.7, 'hex', 'C') for y, z in ((409, 52), (423, 52), (412, 96))]; fgroove(s, [(-80, 62), (-62, 62), (-54, 70), (-37, 70)], 1.0, .5, r=2); [fscrew(s, y, z, 1.9, 'hex', 'C') for y, z in ((-76, 54), (-40, 54), (-76, 92), (-40, 92))]; ftext(s, 'AQ', -56, 78, 9.0, 'inkw', 'Orbitron'); [fvent(s, -74 + i * 7, 65, -72 + i * 7, 71, 1.2, 'dark', .45) for i in range(2)]
        # 가운데 옆판
        fgroove(s, [(-28, 70), (10, 70), (16, 74), (52, 74)], .9, .45, r=2); [fscrew(s, y, z, 1.7, 'hex', 'C') for y, z in ((-26, 60), (-26, 75.6), (196, 54), (196, 75.6), (108, 55))]; fgroove(s, [(160, 52), (160, 70), (168, 78)], .9, .45)
        ftext(s, 'FEED', 178, 57.6, 3.4, 'inkw', 'Orbitron'); fflat(s, [(186, 56.2), (193, 59.2), (186, 62.2)], 'O')
        if L: [fflat(s, para(104 + i * 4, 106 + i * 4, 60.6, 66, 2), 'O') for i in range(3)]
        # 배판: 상어 살결 벌집 · 이음
        fgroove(s, [(206, 42), (288, 42)], .9, .45); fgroove(s, [(310, 38), (344, 38)], .9, .45); [fscrew(s, y, z, 1.7, 'hex', 'B') for y, z in ((212, 30), (-26, 40), (88, 40), (424, 37), (336, 33), (306, 38.6))]; ftext(s, 'NO STEP', 226, 33.6, 3.6, 'ink', 'ChakraPetch'); ftext(s, 'LIFT POINT', 396, 37.5, 2.6, 'ink', 'ChakraPetch')
        fgroove(s, [(-24, 44), (40, 44), (48, 38), (88, 38)], .9, .45, r=2)
        # 흉터: 큰 오징어와 싸운 자국
        if L: [scar(s, [(232 + i * 6.5 + u * 17, 101 - i * 1.0 - u * 23 - 3.5 * math.sin(u * 3)) for u in np.linspace(0, 1, 6)], 2.7 - .5 * i) for i in range(3)]
        else: [scar(s, [(-20 + i * 7 + u * 13, 77 - u * 18) for u in np.linspace(0, 1, 5)], 2.0) for i in range(2)]
        # 꼬리 마디
        for i, (y, z) in enumerate(((-103, 72), (-135, 73), (-167, 74), (-198, 75))): fscrew(s, y, z, 1.6, 'hex', 'C'); fgroove(s, [(y - 9, z + 6), (y + 9, z + 6)], .8, .4)
        c = Side(q, ('cover', 'body')); fgroove(c, [(-26, 92), (8, 92)], .9, .45); fgroove(c, [(104, 90), (194, 90)], .9, .45); fscrew(c, 194, 86.5, 1.7, 'hex', 'C'); fscrew(c, -25, 87, 1.7, 'hex', 'C'); ftext(c, 'CAUTION  MOVING FIN', 138, 93.2, 3.0, 'inkw', 'ChakraPetch', sp=1.1); [fvent(c, 172 + i * 6, 94, 174 + i * 6, 100, 1.2, 'dark', .45) for i in range(3)]
        h = Side(q, ('root', 'muz@head')); hz = lambda y, z: z
        ftext(h, '08', 463, 91, 8.5, 'inkw', 'Orbitron'); fgroove(h, [(452, 83), (478, 84)], .8, .4); [fscrew(h, y, z, 1.6, 'hex', 'C') for y, z in ((436, 80), (482, 93), (444, 73))]; [scar(h, [(548 + i * 8 + u * 14, 109 - u * 11 + i) for u in np.linspace(0, 1, 5)], 1.8) for i in range(2)] if L else None
        m = Side(q, ('mag', 'body')); ftext(m, 'DEPTH CHARGE', 154, 1.6, 3.2, 'inkw', 'Orbitron'); ftext(m, 'DANGER', 154, -70, 3.4, 'inka', 'Orbitron'); [fscrew(m, y, 22, 1.7, 'hex', 'C') for y in (106, 202)]
        st = Side(q, ('root', 'stock')); ftext(st, 'SC2 DEEP SEA UNIT', -268, 98, 2.6, 'inkw', 'ChakraPetch', ang=-56) if L else None
    t = Side('T'); [fgroove(t, [(208 + i * 0, k * 9), (286, k * 9), (296, k * 5), (388, k * 5)], .9, .45, r=2) for i in range(1) for k in (1, -1)]; [fflat(t, [(y, -3.2), (y + 7, 0), (y, 3.2), (y + 2.4, 0)], 'O') for y in (330, 342, 354)]
    ht = Side('T', ('root', 'muz@head')); [fgroove(ht, [(500, k * 20), (516, k * 20), (528, k * 13), (584, k * 9.5)], .9, .45, r=2) for k in (1, -1)]; [fgroove(ht, [(436, k * 12), (484, k * 12)], .9, .45) for k in (1, -1)]; [fscrew(ht, y, x * k, 1.7, 'hex', 'C') for y, x in ((504, 26), (488, 24), (432, 20)) for k in (1, -1)]; ftext(ht, 'AQ-08', 460, 0, 7.5, 'inkw', 'Orbitron', sp=1.1); [fvent(ht, 596 + i * 6, -3.4, 598 + i * 6, 3.4, 1.0, 'dark', .45) for i in range(3)]
    fgroove(t, [(-80, 6), (-40, 6)], .9, .45); fgroove(t, [(-80, -6), (-40, -6)], .9, .45)
def model():
    INFO['hip'] = (140, -180, 225); S = Spine(BODY); sk = skin_(S); at = S.at; yy = lambda t: S.C(t)[0].y
    well = lambda: [prism(rect(-15, 112, 15, 198, 3), -14, 50, 'dark', 'z')]; tray = lambda: [box(-15.6, 15.6, -34, 200, 78, 130, 'dark')]; slot = lambda: [box(-45, -14, 20, 100, 60.4, 66.4, 'dark', r=2.4)]; eject = lambda: [port(60, 150, 59, 75, 10, 4)]; inner = lambda: [box(-9, 45, 60, 150, 50, 72, 'dark')]
    shell = lambda h, c, w=1.3: (lambda o: (cut(o, sk(h - w, 'x')), o)[1])(isect(sk(h, 'x'), c))
    core = S.core(2, S.T - 2, .90, 22, 12, 'S'); cut(core, *well(), *tray(), *slot(), *inner()); add(core); add(box(-10, 21, 62, 150, 59, 73.4, 'C', ch=1.6))
    px = lambda P, a=4, m='dark': prism(P, a, 60, m, 'x')
    # ── 등판 (남색) : 앞 어깨 · 덮개 앞 · 덮개 뒤 ──
    gill = lambda d=0: [(310 - d, 92), (312 - d, 47 - d), (388 + d, 47 - d), (394 + d, 92)]
    add(pcut(sk(2.6, 'A'), [(403, 46), (431, 46), (427, 70), (420, 140), (392, 140), (399, 74)], -80, 80, 'x', 'A', .8, 1))
    add(pcut(sk(3.0, 'A'), [(203, 52), (294, 52), (304, 60), (309, 92), (396, 92), (396.6, 74), (389.6, 140), (203, 140)], -80, 80, 'x', 'A', .8, 1, minus=[*[xf(prism(para(0, 4.6, -34, 34, 0, 2), 8, 30, 'dark', 'x'), Matrix.Translation((0, 222 + i * 11, 0))) for i in range(0)]]))
    add(*sympl(sk(2.6, 'A'), [(-31, 57), (200, 57), (200, 79), (-31, 79)], 3, 60, 'x', 'A', .7, .8, minus=lambda: [*eject()])) if False else None
    for s_, cuts in ((-1, slot), (1, eject)): add(pcut(sk(2.6, 'A'), [(-31, 55), (96, 55), (102, 50), (200, 50), (200, 79.4), (-31, 79.4)], *sorted((s_ * 3, s_ * 60)), 'x', 'A', .7, .8, minus=cuts()))
    add(pcut(sk(3.0, 'A'), [(-34, 50), (-34, 140), (-85, 140), (-82, 74), (-85, 50)], -80, 80, 'x', 'A', .8, 1))
    # ── 배판 (흰색) ──
    W_ = lambda P, h=1.9, m='W': add(*sympl(sk(h, m), P, 1.5, 60, 'x', m, .7, 1))
    W_([(300, 0), (294, 40), (303, 44), (394, 44), (402, 42), (430, 42), (430, 0)]); W_([(203, 0), (203, 48.6), (291, 48.6), (290, 42), (297, 0)]); W_([(-31, 30), (-31, 52), (94, 52), (100.4, 47), (100.4, 0), (74, 0), (46, 30)]); W_([(104, 47), (200, 47), (200, 34), (104, 34)], 1.9); W_([(-34, 0), (-34, 47), (-85, 47), (-88, 0)])
    # ── 아가미: 다섯 겹 방열 날 + 그 사이로 새는 빛 ──
    add(*sympl(sk(.4, 'S'), gill(3), 4, 60, 'x', 'S', .3, .5))
    for i in range(5):
        y = 313.5 + i * 15.4; c = [(y, 90.4), (y + 9.4, 90.4), (y + 13.4, 79), (y + 14.2, 66), (y + 12, 54), (y + 7.4, 48.6), (y - 1.0, 48.6), (y + 4.6, 56), (y + 6.6, 67), (y + 5, 80)]
        add(*sympl(sk(3.2 + .28 * i, 'A'), c, 4, 60, 'x', 'A' if i % 2 == 0 else 'A', .8, .8)); e = [(a + 9.6 if j in (0, 9, 8, 7, 6) else a + 2.6, b) for j, (a, b) in enumerate(c)]
        gl = [(y + 9.8, 88), (y + 13.8, 79), (y + 14.6, 66), (y + 12.4, 54.4), (y + 9.4, 50.4), (y + 11.8, 50.4), (y + 15.0, 54.6), (y + 17.2, 66), (y + 16.0, 79), (y + 12.2, 88)]
        if i < 5: [glow(o, f'x', 'glow_acc', cat=f'body@seam{i}') for o in two(shell(.9, px(gl)))]
    # ── 꼬리: 겹친 마디 장갑 (등은 남색, 배는 흰색) ──
    Y = [-88, -120, -152, -183, -212, -238, -262]
    for i in range(6):
        a, b = at(Y[i + 1]) if False else float(np.interp(Y[i + 1], S.Y, S.s)) + 1.2, float(np.interp(Y[i], S.Y, S.s)) + 5; zc = S.C(.5 * (a + b))[0].z - 9
        r = lambda m: sk(0, m, a, b, hh=lambda u: 3.4 - 2.6 * u); up_ = r('A'); isect(up_, box(-80, 80, -400, 100, zc, 200, 'A')); add(bevel(setmat(up_, 'A'), .6, 1, 28)); dn = r('W'); isect(dn, box(-80, 80, -400, 100, -100, zc - 1.8, 'W')); add(bevel(setmat(dn, 'W'), .6, 1, 28))
        glow(shell(1.5, prism(seam_line([(Y[i] - (2.0 if i == 0 else .2), -20), (Y[i] - (2.0 if i == 0 else .2), 150)], 1.5), -80, 80, 'x', 'x')), 'x', 'glow_acc', cat=f'body@seam{min(8, 5 + i // 2)}')
    # ── 머리 ──
    HM = Matrix.Translation(HP) @ rot4('x', PITCH) @ Matrix.Diagonal((*HS, 1)); pj = Vector((0, 17, -12)); shark_head().place(HM, Mj=Matrix.Translation(HM @ pj) @ rot4('x', JAW) @ Matrix.Translation(-pj)); pivot('head', *HP); pivot('jaw', *(HM @ pj))
    # ── 총열: 입안에서 뻗은 쌍고리 가속 총열 ──
    with Part('root', 'barrel'):
        add(lathe([(440, 9.0), (590, 9.0)], 'B', (0, Z), seg=26)); [add(lathe([(y, 9.1), (y + .6, 12.0), (y + 5.4, 12.0), (y + 6, 9.1)], 'C', (0, Z), seg=30)) for y in (492, 510, 528, 546, 564)]; [glow(lathe([(y, 9.3), (y + .3, 10.2), (y + 5.7, 10.2), (y + 6, 9.3)], 'x', (0, Z), 'y', 26, caps=False), 'x', 'glow_acc', 'root', 'barrel') for y in (501, 519, 537, 555)]
    with Part('root', 'muz'):
        m = lathe([(584, 9.8), (588, 13.4), (606, 14.2), (630, 13.6), (636, 11.8), (636, 7.4), (628, 5.8), (600, 5.6), (584, 5.4)], 'S', (0, Z), 'y', 32, caps=False); weld(m); cut(m, *[xf(box(-3.0, 3.0, 596, 624, 5, 30, 'dark', r=0), Matrix.Translation((0, 0, Z)) @ rot4('y', 60 * i + 30) @ Matrix.Translation((0, 0, 0))) for i in range(6)]); add(m); add(lathe([(626, 13.9), (627, 14.9), (632, 14.5), (633, 13.2)], 'O', (0, Z), 'y', 32))
        glow(lathe([(597, 6.2), (597.5, 8.6), (622.5, 8.6), (623, 6.2)], 'x', (0, Z), 'y', 24, caps=False), 'heat', 'glow_acc', 'root', 'muz@heat')
    # ── 등지느러미: 세 토막으로 접혀 들어가는 기계 지느러미 (덮개에 붙음) ──
    DF = curve_st([(92, 142, 26, 5.6), (108, 131, 27, 5.0), (132, 107, 21, 4.1), (158, 76, 8, 3.1), (178, 45, -5, 2.2), (190, 22, -12, 1.5), (196, 5, -15, 1.0), (199, -7, -16, .5)], 22)
    lv = [(97, 124.6), (126, 153.6), (155, 204)]
    with Part('cover'):
        for i, (z0, z1) in enumerate(lv):
            nm = f'fin{i + 1}'; sl = lambda z, d=0: [(200, z + d - 7), (-60, z + d + 7)]; cat = f'body@{nm}'; seg = lambda o, a, b, m, bv=.5: pcut(o, [(200, a - 7), (200, b - 7), (-60, b + 7), (-60, a + 7)], -20, 20, 'x', m, bv, 0)
            add(seg(foil(DF, 'S', -.9, grow=-2.4), z0 - 8, z1 - 2, 'S', .2), cat=cat); pl = seg(foil(DF, 'A', .25), z0, z1, 'A'); k_ = [DF_ for DF_ in DF]
            le = [(a + 4, s) for s, a, b, t in DF] + [(a - min(7.5, (a - b) * .26), s) for s, a, b, t in DF[::-1]]; te = [(b - 4, s) for s, a, b, t in DF] + [(b + min(15 - .05 * (s - 90), (a - b) * .30), s) for s, a, b, t in DF[::-1]]
            a_ = isect(dup(pl), prism(le, -20, 20, 'C', 'x')); add(bevel(setmat(a_, 'C'), .3, 1, 30), cat=cat); w_ = isect(dup(pl), prism([(y + 1.2, z) for y, z in te], -20, 20, 'W', 'x')); add(bevel(setmat(w_, 'W'), .3, 1, 30), cat=cat)
            mid = [(a - min(7.5, (a - b) * .26) - min(1.6, (a - b) * .05), s) for s, a, b, t in DF] + [(b + min(15 - .05 * (s - 90), (a - b) * .30) + min(2.6, (a - b) * .09), s) for s, a, b, t in DF[::-1]]; c_ = isect(pl, prism(mid, -20, 20, 'A', 'x')); add(bevel(setmat(c_, 'A'), .4, 1, 30), cat=cat)
            gy = [(b + min(15 - .05 * (s - 90), (a - b) * .30) + min(1.8, (a - b) * .06), s) for s, a, b, t in DF]; g_ = seg(foil(DF, 'x', -.25), z0 + 1, z1 - 1, 'x', 0); isect(g_, prism([(y - .8, z) for y, z in gy] + [(y + .8, z) for y, z in gy[::-1]], -20, 20, 'x', 'x')); glow(g_, 'x', 'glow_acc', 'cover', cat)
    INFO['dfin'] = lv
    # ── 급탄 덮개 (뼈 cover) : 등판 + 지느러미 받침 + 잠수함 창 조준경 ──
    with Part('cover'):
        bay = lambda: box(-7.4, 7.4, 20, 158, 70, 140, 'dark', r=3, ax='z'); C = pcut(sk(3.2, 'A'), [(-31, 83), (200, 83), (200, 140), (-31, 140)], -80, 80, 'x', 'A', .8, 1); cut(C, bay()); add(C)
        rl = prism(rp([(-13, 12), (-13, 164), (-7, 174), (7, 174), (13, 164), (13, 12), (8, 5), (-8, 5)], 1.5, 3), 98, 111.6, 'S', 'z', ch=1.6); cut(rl, bay()); add(rl)
        for k in (1, -1): glow(box(*sorted((k * 7.0, k * 7.8)), 26, 152, 108.0, 110.4, 'x'), 'x', 'glow_acc')
        porthole(8, 129.5)
        for k in (1, -1): add(prism(rp([(k * 7.5, 101), (k * 15, 101), (k * 19, 116), (k * 14, 117), (k * 11.5, 112), (k * 7.5, 111)], 1.2, 3), 1.5, 14.5, 'S', 'y', ch=1.2)) if False else None
    extras(S, sk, shell)
    return S, sk
if __name__ == '__main__':
    reset(); palette(); apal(); accent(AACC); apal(); model(); detail(); H = os.environ.get('HEAD'); run('aqua_storm', AACC, glow=(.10, .86, 1), **({'views': [((-.9, .42, .22), (0, 540, 66), 105), ((.55, .75, .35), (0, 540, 66), 105), ((-.55, .1, .85), (0, 540, 66), 110), ((-.7, .3, -.55), (0, 540, 60), 110)]} if H else {}))
