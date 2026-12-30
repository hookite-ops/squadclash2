# 마을·성 묶음: 노점 stall 4.6x2.2x2.4m · 천막 tent 5x5x3.8m · 우물 well 2.6x2.6x1.1m (지붕 wroof) · 둥근 지붕 dome 반지름 3m · 뾰족지붕 spire 반지름 4.6 높이 4.5m · 들보 끝 beam · 매단 등 lant
# 항아리 pot · 화분 plant · 자루 sack · 깃발 banner · 벽 횃불등 sconce · 짚더미 hay 2x2x1.4m · 통나무 울타리 pal 1m · 통나무 의자 logb 3m · 짐수레 wagon 3x2x1.5m · 모닥불 화로 fire · 이정표 post
from base import *
def lx(prof, m, at=(0, 0), seg=24, **k): return lathe(prof, m, at, 'z', seg, **k)
def blk(x0, x1, y0, y1, z0, z1, m, r=2, ch=1, n=2): return prism(rect(x0, y0, x1, y1, r, n), z0, z1, m, 'z', ch=ch, ch0=ch)
def tilt(o, ax, a, at): return rot(o, ax, a, at)
def stall():
    add(blk(-198, 198, -48, 48, 4, 94, 'gm', 4, 1.6)); add(blk(-203, 203, -53, 53, 93, 99, 'cer', 5, 1.4, 3)); [add(prism(rect(-196 + i * 14, 9, -196 + i * 14 + 11.4, 90, 1, 1), *sorted((s * 47, s * 49.6)), 'wdn', 'y', ch=.6 if s > 0 else 0, ch0=.6 if s < 0 else 0)) for i in range(28) for s in (1, -1)]
    [glow(box(-190, 190, *sorted((s * 49.8, s * 51.4)), 90.4, 92, 'x'), 'led', 'glow_white') for s in (1, -1)]
    r = np.random.default_rng(7); K = [('ptf0', 5.2), ('ptf1', 4.6), ('ptf2', 5.6), ('ptf3', 4.4)]
    for t in range(4): # 과일 상자
        x = -147 + t * 98; b = prism(rect(x - 43, -40, x + 43, 40, 3, 2), 99, 108, 'cutw', 'z', ch=.8); cut(b, prism(rect(x - 40, -37, x + 40, 37, 2, 2), 101, 120, 'cutw', 'z')); add(b); m, R = K[t]
        for j in range(5):
            for i in range(6): add(ball((x - 33.5 + i * 13.2 + (j % 2) * 3 - 1.5, -30 + j * 15, 104.6 + r.uniform(-.6, .8)), R * 1.24, ('fr%d' % t), 7, (1, 1, .92 if t != 2 else .8)))
    n = 8; w = 460 / n; a = np.linspace(-1, 1, 9); zf = lambda y: 241 - 9 * (y / 110) ** 2
    for i in range(n): # 줄무늬 차양 + 물결 끝단
        m = 'ptc' if i % 2 else 'clw'; P = [(y * 110, zf(y * 110)) for y in a]; add(prism(P + [(y, z - 1.6) for y, z in P[::-1]], -230 + i * w, -230 + (i + 1) * w, m, 'x'))
        for s in (1, -1): add(prism([(-230 + i * w, 232.4), (-230 + (i + 1) * w, 232.4)] + [(-230 + (i + .5) * w + w / 2 * math.cos(b), 219 - 9 * math.sin(b)) for b in np.linspace(0, math.pi, 8)], *sorted((s * 109, s * 110.4)), m, 'y'))
    for x in (-220, 220):
        for y in (-100, 100): add(lx([(0, 6), (1.6, 6), (2.4, 3.2), (231, 3.2)], 'cer2', (x, y), 12)); 
        add(rod((x, -100, 226), (x, 100, 226), 2, 'cer2', 8, 0))
    for y in (-100, 100): add(rod((-220, y, 229), (220, y, 229), 2, 'cer2', 8, 0))
    for x in (-110, 110): add(rod((x, 0, 240), (x, 0, 208), .5, 'gm', 5, 0)); add(lx([(196, 13), (198, 13.6), (207, 5), (210, 2)], 'gm', (x, 0), 16)); glow(lx([(196.6, 12), (196.2, .3)], 'x', (x, 0), 16, caps=False), 'lp', 'glow_amber')
def sq(s, sag=0, m=5, c=.06): # 옆변이 안으로 휜 네모 고리
    P = []
    for k in range(4):
        a = (k * 90 - 45) * D2R; A = (s * 2 ** .5 * math.cos(a), s * 2 ** .5 * math.sin(a)); a += math.pi / 2; B = (s * 2 ** .5 * math.cos(a), s * 2 ** .5 * math.sin(a)); nx, ny = math.cos(a - math.pi / 4), math.sin(a - math.pi / 4)
        for t in np.linspace(c, 1 - c, m): d = sag * math.sin(math.pi * t); P.append((A[0] + (B[0] - A[0]) * t - nx * d, A[1] + (B[1] - A[1]) * t - ny * d))
    return P
def tent():
    W = loft([[(x, y, z) for x, y in sq(s, g)] for z, s, g in ((0, 249, 0), (40, 247, 4), (120, 244, 8), (190, 243, 7), (232, 244, 2))], 'ptc', 'wall'); F = prism([(-62, -10), (62, -10), (62, 168), (0, 206), (-62, 168)], 200, 262, 'dark', 'y'); cut(W, F); add(W)
    S = [(224, 270, 0), (228, 274, 0), (232, 274, 0), (262, 232, 9), (296, 172, 15), (330, 108, 14), (358, 56, 7), (372, 34, 2), (375, 30, 0)]; add(loft([[(x, y, z) for x, y in sq(s, g)] for z, s, g in S], 'ptc', 'roof'))
    add(loft([[(x, y, z) for x, y in sq(s, 0)] for z, s in ((378, 38), (381, 40), (392, 22), (398, 3))], 'gm', 'cap')); [add(rod((x, y, 372), (x, y, 380), 2, 'steel', 6, 0)) for x in (-24, 24) for y in (-24, 24)]
    for k in range(4): # 모서리 뼈대·당김줄
        M4 = rot4('z', 90 * k); add(xf(sweep([(248, 248, 0), (247, 247, 60), (245, 245, 150), (246, 246, 228)], circ(0, 0, 3.6, 8), 'galv'), M4)); add(xf(sweep([(273, 273, 231), (231, 231, 263), (171, 171, 297), (107, 107, 331), (55, 55, 359), (32, 32, 374)], circ(0, 0, 2.2, 6), 'clw'), M4))
        add(xf(rod((272, 272, 228), (312, 312, 2), .7, 'clw', 5, 0), M4)); add(xf(rod((311, 311, 8), (317, 317, -4), 1.6, 'steel', 6, 0), M4)); add(xf(box(-268, 268, 270.6, 275.4, 217, 229, 'clw', ch=1), M4))
        if k: # 창
            w = xf(prism(rect(-78, 96, 78, 176, 10, 3), 236, 243.4, 'clw', 'y', ch=.8), M4); cut(w, xf(prism(rect(-70, 103, 70, 169, 7, 3), 241.4, 262, 'dark', 'y'), M4)); add(w); [add(xf(box(x - 1.4, x + 1.4, 238, 243, 104, 168, 'clw'), M4)) for x in (-23, 23)]; add(xf(lathe([(-82, 5), (82, 5)], 'ptc', (243, 182), 'x', 10), M4)); [add(xf(box(x - 2.4, x + 2.4, 237, 249.4, 176, 188.6, 'gm', ch=.6), M4)) for x in (-52, 52)]
    for s in (1, -1): # 젖혀 묶은 문자락
        P = [(s * 66, 240, 204), (s * 60, 249, 168), (s * 72, 252, 112), (s * 66, 250, 52), (s * 64, 247, 1)]; add(sweep(catmull(P, 4), [(-9, -3), (-3, -5), (4, -4), (9, -1), (8, 3), (1, 5), (-6, 4)], 'clw', sc=[.55 + .9 * abs(i / 16 - .5) for i in range(17)])); add(sweep([(s * 62, 246, 109), (s * 78, 262, 112), (s * 82, 248, 113)], circ(0, 0, 1.4, 6), 'gm'))
    add(blk(-60, 60, 196, 262, 0, 3, 'gm2', 3, 1)); add(box(-58, 58, 200, 203, 0, 200, 'dark')); glow(box(-20, 20, 206, 209, 150, 153, 'x', ch=.4), 'in', 'glow_amber')
def ringpath(R, c, n): # 모서리 둥근 네모를 고르게 나눈 점과 바깥 방향
    P = np.array(rect(-R, -R, R, R, c, 8)); P = np.vstack([P, P[:1]]); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.linspace(0, L[-1], n, endpoint=False); return np.stack([np.interp(t, L, P[:, i]) for i in (0, 1)], 1)
def well():
    r = np.random.default_rng(3); n = 20
    for j, (z0, z1, R) in enumerate(((0, 26, 129), (27, 53, 126), (54, 79, 124), (80, 100, 122))): # 돌 쌓기
        O, I = ringpath(R, 52, n * 6), ringpath(R - 24, 34, n * 6)
        for k in range(n):
            a = (k * 6 + (j % 2) * 3) % (n * 6); q = [(a + i) % (n * 6) for i in range(7)]; d = r.uniform(-1.2, 1.2); Pp = [tuple(O[i] * (1 + d / 130)) for i in (q[0], q[2], q[4], q[6])] + [tuple(I[i]) for i in (q[6], q[3], q[0])]; c = np.mean(Pp, 0); add(prism([tuple(c + (np.array(p) - c) * .975) for p in Pp], z0, z1, 'stn', 'z', ch=2.2, ch0=2.2))
    O, I = ringpath(130, 54, 48), ringpath(93, 30, 48)
    for k in range(8): q = [(k * 6 + i) % 48 for i in range(7)]; Pp = [tuple(O[i]) for i in q] + [tuple(I[i]) for i in q[::-1]]; c = np.mean(Pp, 0); add(prism([tuple(c + (np.array(p) - c) * .99) for p in Pp], 100, 112, 'cer2', 'z', ch=2, ch0=2))
    add(prism(rect(-104, -104, 104, 104, 36, 5), 2, 78, 'dark', 'z')); w = prism(rect(-99, -99, 99, 99, 34, 5), 78, 79, 'glk', 'z'); add(w); g = ringpath(97.5, 33, 40); h = ringpath(95.6, 31, 40); glow(mesh([(*p, 80) for p in g] + [(*p, 80) for p in h], [(i, (i + 1) % 40, 40 + (i + 1) % 40, 40 + i) for i in range(40)], 'x'), 'rim', 'glow_acc')
def wroof():
    for x in (-120, 120):
        for y in (-120, 120): add(prism(rect(x - 6, y - 6, x + 6, y + 6, 1.4, 2), 104, 252, 'wdn', 'z', ch=1)); add(prism(rect(x - 8, y - 8, x + 8, y + 8, 1.4, 2), 108, 118, 'gm', 'z', ch=1))
    [add(xf(prism(rp([(-134, 0), (134, 0), (134, 9), (-134, 9)], 1, 1), 114, 126, 'wdn', 'y', ch=1), Matrix.Translation((0, 0, 244)) if not k else Matrix.Translation((0, 0, 244)) @ rot4('z', 90 * k))) for k in range(4)]
    for k in range(4):
        for j in range(5): s0, s1, z0, z1 = 158 - j * 31, 124 - j * 31, 250 + j * 17.4, 270 + j * 17.4; add(xf(mesh([(-s0, -s0, z0), (s0, -s0, z0), (max(s1, 1), -max(s1, 1), z1), (-max(s1, 1), -max(s1, 1), z1), (-s0, -s0 + 6, z0 - 3), (s0, -s0 + 6, z0 - 3), (max(s1, 1), -max(s1, 1) + 5, z1 - 3), (-max(s1, 1), -max(s1, 1) + 5, z1 - 3)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'ptm'), rot4('z', 90 * k)))
        add(xf(rod((157, 157, 252), (2, 2, 341), 3.4, 'gm', 6, 0), rot4('z', 90 * k)))
    add(lx([(336, 7), (344, 6), (348, 3), (356, 2.4), (360, .6)], 'gm', (0, 0), 12)); add(rod((-120, 0, 196), (120, 0, 196), 5, 'wdn', 10, .6)); [add(tubeh(-14 + i * 7, -8 + i * 7, 7.4, 4.8, 'clw', (0, 196), 'x', 12)) for i in range(5)]; add(rod((0, 6, 194), (0, 6, 160), .8, 'clw', 5, 0)); b = lx([(132, 11), (133, 12), (158, 15), (160, 15)], 'galv', (0, 6), 16); cut(b, lx([(136, 11), (170, 14.4)], 'galv', (0, 6), 16)); add(b); add(torus((0, 6, 159), 13.4, .7, 'steel', 'x', 16, 5)); add(sweep([(120, 0, 196), (134, 0, 196), (134, 0, 176), (146, 0, 176)], circ(0, 0, 1.6, 8), 'steel'))
def dome():
    R = 300; A = np.linspace(0, math.pi / 2, 15); add(lx([(-6, 311), (0, 312), (16, 312), (22, 306), (26, 301)], 'cer2', (0, 0), 48)); D = lx([(18 + (R * .96) * math.sin(a), R * math.cos(a) if a < 1.55 else 2) for a in A], 'ptp', (0, 0), 48); add(D)
    for k in range(8): add(xf(sweep([(math.cos(a) * (R + 1), 0, 18 + R * .96 * math.sin(a) + 1) for a in A[:-1]], [(-5, -2), (5, -2), (3.4, 3), (-3.4, 3)], 'cer2', up=(0, 1, 0)), rot4('z', 45 * k)))
    for k in range(8): # 아래쪽 창
        M4 = rot4('z', 45 * k + 22.5); W = lambda w, h, d0, d1, m: prism([(-w, 34), (w, 34)] + [(w * math.cos(a), 34 + h + w * math.sin(a)) for a in np.linspace(0, math.pi, 9)], d0, d1, m, 'y', ch=0); f = W(30, 44, 240, 306, 'cer'); cut(f, W(23, 44, 285, 330, 'cer')); f2 = W(23, 44, 240, 288, 'dark'); add(xf(f, M4), xf(f2, M4)); glow(xf(prism([(-21, 36), (21, 36)] + [(21 * math.cos(a), 78 + 21 * math.sin(a)) for a in np.linspace(0, math.pi, 9)], 288, 289, 'x', 'y'), M4), 'win', 'glow_wm'); add(xf(box(-1.6, 1.6, 286, 291, 36, 100, 'cer'), M4), xf(box(-22, 22, 286, 291, 66, 69, 'cer'), M4))
    glow(lx([(24.4, 305.4), (26, 304)], 'x', (0, 0), 48, caps=False), 'rg', 'glow_amber'); add(lx([(296, 34), (302, 36), (308, 30), (312, 16), (318, 12), (326, 17), (336, 17), (344, 9), (350, 5), (386, 2.6), (388, 1)], 'copper', (0, 0), 24)); glow(ball((0, 0, 391), 4, 'x', 10), 'tip', 'glow_amber')
def spire():
    R, H, n = 460, 450, 8; o = math.pi / 8 * 0; f = lambda k, r, z: (r * math.sin(k * math.pi / 4 + o), r * math.cos(k * math.pi / 4 + o), z); J = 9; rr = lambda t: R * (1 - t) ** 1.0 + 6 * t; zz = lambda t: H * t
    for k in range(n):
        for j in range(J):
            t0, t1 = j / J, min(1, (j + 1.12) / J); a, b, c, d = f(k, rr(t0) + 5, zz(t0) - 2), f(k + 1, rr(t0) + 5, zz(t0) - 2), f(k + 1, rr(t1), zz(t1)), f(k, rr(t1), zz(t1)); q = [tuple(np.array(p) * (.985, .985, 1) - (0, 0, 7)) for p in (a, b, c, d)]; add(mesh([a, b, c, d, *q], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'ptm'))
        add(rod(f(k, R + 6, 2), f(k, 8, H), 5.5, 'gm2', 6, 0))
    add(mesh([f(k, R - 6, -2) for k in range(n)] + [f(k, R - 6, 4) for k in range(n)], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(k, n + k, n + (k + 1) % n, (k + 1) % n) for k in range(n)], 'gm')); add(lx([(H - 10, 15), (H + 6, 16), (H + 12, 11), (H + 26, 8), (H + 34, 13), (H + 44, 13), (H + 52, 6), (H + 116, 2.4), (H + 118, .8)], 'copper', (0, 0), 16)); glow(ball((0, 0, H + 122), 5, 'x', 10), 'tip', 'glow_acc')
    F = xf(mesh([(3, 0, H + 104), (62, 3, H + 92), (54, 1, H + 80), (62, -2, H + 68), (3, 0, H + 62), (3, 1, H + 104), (62, 4, H + 92), (54, 2, H + 80), (62, -1, H + 68), (3, 1, H + 62)], [(0, 1, 2, 4), (2, 3, 4), (9, 7, 6, 5), (9, 8, 7), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], 'clw'), Matrix.Identity(4)); add(F)
def beam(): add(prism(rect(-7.5, -7.5, 7.5, 7.5, 1.4, 2), -4, 30, 'wdn', 'y', ch=1)); add(prism(rect(-8.4, -8.4, 8.4, 8.4, 1.6, 2), 29, 35, 'gm', 'y', ch=1.2))
def lant(): # 위끝이 원점
    add(rod((0, 0, 0), (0, 0, -6), .5, 'gm', 5, 0)); add(lx([(-9, 9), (-7, 10), (-5.4, 6), (-5, 2)], 'gm', (0, 0), 14)); glow(lx([(-33, 8.4), (-29, 12.4), (-21, 13.6), (-13, 12.4), (-9, 8.8)], 'x', (0, 0), 14, caps=False), 'b', 'glow_sig'); [add(lx([(z - .5, r), (z, r + .7), (z + .5, r)], 'gm', (0, 0), 14, caps=False)) for z, r in ((-29, 12.4), (-21, 13.6), (-13, 12.4))]; add(lx([(-37, 1), (-36, 6), (-34, 9), (-32.6, 8.8)], 'gm', (0, 0), 14))
def pot(): b = lx([(0, 12), (1.5, 13.4), (10, 20), (22, 22.6), (34, 19.6), (42, 12.4), (46, 11), (50, 13.4), (52.4, 14), (53, 12.6)], 'terr', (0, 0), 20); cut(b, lx([(44, 9), (49, 10.6), (60, 12)], 'dark', (0, 0), 20)); add(b); add(lx([(26, 22.4), (27, 23.2), (31, 22.4), (32, 21.2)], 'cer', (0, 0), 20, caps=False))
def plant():
    b = prism(rect(-24, -24, 24, 24, 7, 4), 0, 44, 'cer2', 'z', ch=2.4, ch0=2.4); cut(b, prism(rect(-20, -20, 20, 20, 5, 4), 38, 60, 'cer2', 'z')); add(b); add(prism(rect(-20, -20, 20, 20, 5, 3), 30, 39, 'soil', 'z')); [glow(xf(box(-14, 14, 24, 24.7, 8, 9.6, 'x'), rot4('z', 90 * k)), 'l', 'glow_acc') for k in (0, 2)]; r = np.random.default_rng(5)
    for i in range(22): # 칼잎
        a = i * 2.4; L = r.uniform(34, 66) * (.65 + .35 * (i % 3) / 2); e = r.uniform(.25, .95) * (1 if i > 6 else .4); d = np.array((math.cos(a), math.sin(a), 0)); s = np.array((-d[1], d[0], 0)); P = [d * 3 + d * (L * math.sin(e) * t) + np.array((0, 0, 38 + L * math.cos(e) * t - 16 * e * t * t)) for t in (0, .35, .7, 1)]; w = (1.6, 3.6, 2.8, .3); V = [p + s * q for p, q in zip(P, w)] + [p - s * q for p, q in zip(P, w)] + [p - np.array((d[0], d[1], -.2)) * 1.4 * (q / 3.6) - np.array((0, 0, .9)) for p, q in zip(P, w)]; add(mesh([tuple(v) for v in V], [(j, j + 1, 4 + j + 1, 4 + j) for j in range(3)] + [(4 + j, 4 + j + 1, 8 + j + 1, 8 + j) for j in range(3)] + [(8 + j, 8 + j + 1, j + 1, j) for j in range(3)], 'leaf'))
def sack():
    r = np.random.default_rng(2); G = []
    for z, R in ((0, 17), (2, 22), (12, 25), (26, 24.6), (38, 21), (46, 14), (50, 7.6), (53, 6.8), (57, 10), (61, 12.6)): G.append([((R + (1.4 * math.sin(5 * a + z * .1) + 1.1 * math.sin(9 * a + 2) if z > 36 else .9 * math.sin(3 * a + z * .2))) * math.cos(a), (R * .86 + (1.2 * math.sin(6 * a) if z > 36 else 0)) * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)])
    add(loft(G, 'jute', 'sack')); add(torus((0, 0, 51.4), 7.6, 1.1, 'clw', 'z', 14, 6)); add(prism(rect(-9, 14, 9, 30, 2, 2), 18.6, 21.8, 'gm', 'y', ch=.4))
def banner(): # 벽 뒤 = y 0, 위끝 z 0
    add(rod((-62, 7, -4), (62, 7, -4), 2.4, 'gm', 10, .6)); [add(ball((x, 7, -4), 4.4, 'copper', 10)) for x in (-63, 63)]; [add(box(x - 3, x + 3, 0, 7, -8, 0, 'gm', ch=.8)) for x in (-40, 40)]
    G = []; nx = 13; zs = [-3, -40, -80, -120, -160, -200, -232]
    for i in range(nx): x = -48 + 96 * i / (nx - 1); tail = 22 * (1 - abs(x) / 48); G.append([(x, 9 + 1.6 * math.sin(i * .95 + j * .35) * min(1, j / 2), z - (tail if j == len(zs) - 1 else 0)) for j, z in enumerate(zs)])
    add(shell(np.array(G), 1.0, 'ptc')); 
    E = lambda P, d, m: add(prism(P, 11.2, 11.2 + d, m, 'y')); E(rp([(-26, -46), (26, -46), (26, -92, 10), (0, -124), (-26, -92, 10)], 2, 3), 1.2, 'copper'); E(rp([(-21, -51), (21, -51), (21, -90, 8), (0, -116), (-21, -90, 8)], 2, 3), 1.9, 'ptc'); E([((15 if k % 2 == 0 else 6.4) * math.sin(k * math.pi / 5), -78 + (15 if k % 2 == 0 else 6.4) * math.cos(k * math.pi / 5)) for k in range(10)], 2.8, 'copper'); [E([(-48, z), (48, z), (48, z - 4), (-48, z - 4)], .9, 'copper') for z in (-16, -150)]
def sconce(): # 뒤 = y 0
    add(prism(rp([(-7, -20), (7, -20), (9, 0), (7, 22), (-7, 22), (-9, 0)], 2, 2), 0, 4, 'gm', 'y', ch=1)); add(sweep(catmull([(0, 3, -8), (0, 14, -14), (0, 24, -8), (0, 25, 2)], 4), circ(0, 0, 2, 8), 'gm')); add(lx([(0, 4), (2, 8), (8, 11), (10, 11.6), (11, 10.4)], 'gm', (0, 25), 16)); glow(lx([(10.4, 9.6), (22, 8.4), (32, 5), (40, .4)], 'x', (0, 25), 12, caps=False), 'f', 'glow_amber'); [add(rod((9.6 * math.cos(a), 25 + 9.6 * math.sin(a), 9), (9.6 * math.cos(a), 25 + 9.6 * math.sin(a), 34), .8, 'gm', 5, 0)) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]; add(torus((0, 25, 34), 9.6, 1, 'gm', 'z', 16, 5))
def hay():
    r = np.random.default_rng(8)
    def bale(cx, cy, z0, L, w, h, a): # 긴 쪽 x
        M4 = Matrix.Translation((cx, cy, z0)) @ rot4('z', a); g = [[(x, y * (1 + .012 * math.sin(x * .2 + y)), z) for y, z in rect(-w / 2 + i_, i_, w / 2 - i_, h - i_, 7, 3)] for x, i_ in ((-L / 2, 5), (-L / 2 + 4, 1), (-L / 4 - 2, 0), (-L / 4, 1.6), (-L / 4 + 2, 0), (L / 4 - 2, 0), (L / 4, 1.6), (L / 4 + 2, 0), (L / 2 - 4, 1), (L / 2, 5))]; add(xf(loft(g, 'straw', 'bale'), M4))
        for x in (-L / 4, L / 4): P = rect(-w / 2 + .6, .6, w / 2 - .6, h - .6, 7, 3); add(xf(sweep([(x, p[0], p[1]) for p in P], circ(0, 0, 1.0, 5), 'gm', closed=True, up=(1, 0, 0)), M4))
        for _ in range(46): # 삐져나온 짚
            f = r.integers(0, 5); u, v = r.uniform(-.46, .46), r.uniform(.08, .92); p = np.array({0: (u * L, w / 2 - 1, v * h), 1: (u * L, -w / 2 + 1, v * h), 2: (L / 2 - 3, u * w, v * h), 3: (-L / 2 + 3, u * w, v * h), 4: (u * L, (v - .5) * w, h - 1)}[int(f)]); n = np.array({0: (0, 1, 0), 1: (0, -1, 0), 2: (1, 0, 0), 3: (-1, 0, 0), 4: (0, 0, 1)}[int(f)], float); q = r.normal(size=3); q = q - n * (q @ n); q /= np.linalg.norm(q); s = np.cross(n, q) * .55; t = q * r.uniform(5, 11) + n * r.uniform(1.6, 4.4); add(xf(mesh([tuple(p + s), tuple(p - s), tuple(p + n * .8), tuple(p + t)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)], 'straw'), M4))
    bale(0, 50, 0, 198, 98, 69, 0); bale(0, -50, 0, 198, 98, 69, 0); bale(50, 0, 69, 198, 98, 69, 90); bale(-50, 0, 69, 198, 98, 69, 90)
def log(p0, p1, R, m='bark', tip=0, seed=0): # 통나무: 껍질 + 자른 면
    r = np.random.default_rng(seed); p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); n = 11; L = (p1 - p0).length; G = []; ph = r.uniform(0, 6, 3)
    for t in ([0, .02, .25, .5, .75, .98, 1] if not tip else [0, .02, .3, .6, 1 - tip / L, 1 - tip / L + .012]): k = R * ((.94 if t in (0, 1) else 1) * (1 + .05 * math.sin(t * 5 + ph[0]))); G.append([tuple(p0 + d * (L * t) + (u * math.cos(a) + v * math.sin(a)) * k * (1 + .05 * math.sin(3 * a + ph[1]) + .03 * math.sin(5 * a + ph[2] + t * 4))) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)])
    add(loft(G, m, 'log')); cap = lambda q, o, k: add(loft([[tuple(q + o * h + (u * math.cos(a) + v * math.sin(a)) * k * w) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)] for h, w in ((-1, .9), (.5, .9), (.7, .86))], 'cutw', 'end'))
    cap(p0, -d, R)
    if not tip: cap(p1, d, R)
    else: add(loft([[tuple(p1 - d * (tip * (1 - h)) + (u * math.cos(a) + v * math.sin(a)) * R * w) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)] for h, w in ((0, .98), (.45, .62), (.9, .16), (1, .03))], 'cutw', 'tip'))
def pal():
    for i, (x, h) in enumerate(((-33, 292), (0.5, 300), (33.5, 286))): log((x, 0, -4), (x + (i - 1) * .6, 0, h), 16.6, tip=30, seed=i)
    for z in (70, 205): add(rod((-50, -18.4, z), (50, -18.4, z), 6.4, 'bark', 9, 0)); [add(box(x - 2.6, x + 2.6, 15.4, 18.6, z - 5, z + 5, 'gm', ch=.8)) for x in (-33, 0, 33)]; add(box(-50, 50, 16, 17.6, z - 3, z + 3, 'gm', ch=.4))
def logb(): log((-148, 0, 25), (148, 0, 25), 24, seed=5); [add(prism(rp([(-24, 0), (24, 0), (20, 12), (-20, 12)], 1.4, 2), x - 9, x + 9, 'bark', 'x', ch=1.4)) for x in (-96, 96)]
def wagon(): # 3 x 2 x 1.5m
    add(blk(-146, 146, -78, 78, 40, 50, 'gm', 5, 2)); [add(xf(box(-146, 146, 76, 80.4, 52 + i * 14, 64.6 + i * 14, 'wdn', ch=1), rot4('z', 180 * k))) for i in range(4) for k in (0, 1)]; [add(xf(box(-78, 78, 143, 147.4, 52 + i * 14, 64.6 + i * 14, 'wdn', ch=1), rot4('z', 90 + 180 * k))) for i in range(4) for k in (0, 1)]
    [add(blk(x - 4, x + 4, y - 3.6, y + 3.6, 46, 110, 'gm', 1.4, 1)) for x in (-144, -48, 48, 144) for y in (-81, 81)]; G = [] # 덮개 천 아래 짐
    f = lambda x, y: 108 + 36 * max(0, 1 - abs(x / 142) ** 5) * max(0, 1 - abs(y / 76) ** 5) * (.86 + .1 * math.sin(x * .034 + 1) + .07 * math.sin(y * .06 + x * .02))
    for x in np.linspace(-143, 143, 17): G.append([(x, y, f(x, y)) for y in np.linspace(-77, 77, 11)])
    add(shell(np.array(G), 2, 'ptc')); [add(sweep([(x, y, f(x, y) + 1.4) for y in np.linspace(-77, 77, 13)] + [(x, 82, 92)], circ(0, 0, 1.2, 5), 'clw')) for x in (-90, 0, 90)]
    for sx in (-96, 96): add(rod((sx, -92, 34), (sx, 92, 34), 4, 'steel', 8, .6)); [[add(xf(o, Matrix.Translation((sx, s * 89, 34)))) for o in (lathe([(-7, 20), (-7, 31), (-5, 34), (5, 34), (7, 31), (7, 20)], 'tyre', (0, 0), 'y', 22), lathe([(-5, 21), (-6 if s < 0 else 5, 20.6), (6, 20), (6, 7), (7.4, 6), (7.4, 1)] if s > 0 else [(-7.4, 1), (-7.4, 6), (-6, 7), (-6, 20), (5, 21)], 'gm2', (0, 0), 'y', 22))] for s in (1, -1)]
    [glow(box(*sorted((s * 147.6, s * 148.8)), y - 9, y + 9, 43, 46, 'x', ch=.3), 'l', 'glow_red' if s < 0 else 'glow_white') for s in (1, -1) for y in (-58, 58)]
def fire(): # 캠핑 화로 (지름 2m)
    r = np.random.default_rng(1)
    for i in range(12): a = i / 12 * 2 * math.pi; R = 80 + r.uniform(-3, 3); q = r.uniform(15, 20); P = [tuple(Vector(v).normalized() * q * r.uniform(.86, 1.14)) for v in [(1, 0, 0), (.3, .95, 0), (-.8, .59, 0), (-.8, -.59, 0), (.3, -.95, 0)]]; add(xf(prism([(p[0], p[1]) for p in P], -2, q * 1.3, 'stn', 'z', ch=3.4), Matrix.Translation((R * math.cos(a), R * math.sin(a), 0)) @ rot4('z', a / D2R)))
    add(lx([(0, 62), (1, 62), (4, 50), (4.6, 1)], 'soot', (0, 0), 20)); [log((52 * math.cos(a), 52 * math.sin(a), 6), (-6 * math.cos(a), -6 * math.sin(a), 38), 7, seed=i) for i, a in enumerate(np.linspace(0, 2 * math.pi, 5, endpoint=False))]; glow(lx([(4.8, 34), (9, 26), (13, .5)], 'x', (0, 0), 14, caps=False), 'em', 'glow_red')
    for i in range(7): a = i * .9; h = 34 + 22 * ((i * 37) % 10) / 10; x, y = 12 * math.cos(a) * (i > 0), 12 * math.sin(a) * (i > 0); glow(loft([[(x + R * math.cos(b) + 4 * math.sin(z * .08 + i), y + R * math.sin(b), 12 + z) for b in np.linspace(0, 2 * math.pi, 6, endpoint=False)] for z, R in ((0, 6), (h * .3, 8.6), (h * .7, 4.6), (h, .4))], 'x', 'fl'), 'fl', 'glow_amber')
def post(): # 이정표 기둥 2.5m (글자판은 게임이 붙임: 가운데 높이 2.3m, 2.4 x .7m, 앞 +y)
    add(lx([(0, 16), (3, 16), (6, 8)], 'gm', (0, 0), 16)); add(lx([(4, 5.4), (264, 5.4), (267, 4)], 'cer2', (0, 0), 14)); glow(lx([(262, 5.7), (265, 5.6)], 'x', (0, 0), 14, caps=False), 't', 'glow_acc'); b = prism(rect(-124, 191, 124, 269, 7, 3), -6.4, 6.4, 'gm', 'y', ch=1.4, ch0=1.4); add(b); [add(blk(-9, 9, -9, 9, z, z + 6, 'gm2', 2, 1)) for z in (184, 270)]
SPEC['terr'] = dict(col='#c0683c', c2='#a95732', r=.8, m=0, wear=('#dc9468', .8, 0, .45), micro='poly', grime=('#4b2412', .6), rub=1.08); SPEC['soil'] = dict(col='#3b2a1c', c2='#2b1e14', r=.98, m=0, wear=None, micro='rock', grime=None, rub=1); SPEC['soot'] = {**SPEC['soil'], 'col': '#1d1a18', 'c2': '#131110'}
SPEC['leaf'] = dict(col='#4f8f46', c2='#3a7436', r=.55, m=0, wear=('#8fbf6d', .5, 0, .3), micro='satin', grime=('#1d3a1c', .5), rub=1.1); SPEC['jute'] = {**SPEC['ptc'], 'col': '#b99b6b', 'c2': '#a78857', 'grime': ('#54411f', .6)}
for i, (a, b) in enumerate((('#e2562c', '#c93f22'), ('#a9c23f', '#8fae2f'), ('#e8a92e', '#d8901f'), ('#8f3b7d', '#742c66'))): SPEC[f'fr{i}'] = dict(col=a, c2=b, r=.42, m=0, wear=None, micro='none', grime=('#3a1a10', .4), rub=1.06)
NOFLOOR.update(['wroof', 'dome', 'spire', 'beam', 'lant', 'banner', 'sconce']); JOINT.update(pal=[(0, -50), (0, 50)])
if __name__ == '__main__': run('town', dict(stall=stall, tent=tent, well=well, wroof=wroof, dome=dome, spire=spire, beam=beam, lant=lant, pot=pot, plant=plant, sack=sack, banner=banner, sconce=sconce, hay=hay, pal=pal, logb=logb, wagon=wagon, fire=fire, post=post), acc='#ffb45a', dens=dict(spire=.45, dome=.5, tent=.6))
