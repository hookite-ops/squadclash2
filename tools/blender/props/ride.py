# 탈것과 낙하 묶음 (생존전): 버기카 buggy + 바퀴 bwh (바퀴 가운데 원점) · 낙하산 chute(위 덮개, 줄 끝이 원점 위 1.5m) · 보급 상자 supc
from base import *
from town import lx, blk
paint('orj', 'pt', '#e8752a', '#df6c22'); paint('webk', 'rub', '#23262b', '#1d2024', micro='weave', r=.85)
# ── 낙하산: 지름 5.2m, 줄은 (0, 0, 1.5m) 로 모임 ──
def chute():
    N, M_, R = 16, 9, 260; T0, T1 = .07, math.pi / 2.3
    def P(q, t, d=0): # q 둘레 (0..1 한 폭), t 위 → 아래
        k = q % 1; b = math.sin(k * math.pi); a = q / N * 2 * math.pi; r = (R - d) * math.sin(t) * (1 + .035 * b * math.sin(t)); z = 360 + (R * .6 - d) * math.cos(t) + 9 * b * math.sin(t) ** 1.5 + (13 * b * max(0, (t - T1 + .16) / .16) if t > T1 - .16 else 0); return (r * math.cos(a), r * math.sin(a), z)
    for g in range(N):
        U = np.linspace(g, g + 1, 5); V_ = np.linspace(T0, T1, M_); m = 'clw' if g % 4 == 0 else 'ptc'
        uf = lambda u: u if u < g + 1 else g + .9999
        def I(u, t): # 겉면에서 안쪽으로 1.6cm (접힌 끝단에서도 안팎이 엇갈리지 않게)
            p = np.array(P(u, t)); q0, q1 = max(g, u - .01), min(g + .9999, u + .01); n_ = np.cross(np.subtract(P(q1, t), P(q0, t)), np.subtract(P(u, t + .01), P(u, t - .01))); n_ /= np.linalg.norm(n_); n_ = n_ if n_ @ np.array((0, 0, 200)) - n_ @ p < 0 else -n_; return tuple(p - n_ * 1.6)
        vs = [P(uf(u), t) for t in V_ for u in U] + [I(uf(u), t) for t in V_ for u in U]; n = M_ * 5; fs = [] # 앞뒤가 있는 닫힌 천 (아래에서도 보이게)
        for i in range(M_ - 1):
            for j in range(4): a = i * 5 + j; fs += [(a, a + 1, a + 6), (a, a + 6, a + 5), (n + a + 6, n + a + 1, n + a), (n + a + 5, n + a + 6, n + a)] # 안팎을 같은 대각선으로 나눔
            for j, r in ((0, 0), (4, 1)): a = i * 5 + j; f = (a, a + 5, n + a + 5, n + a); fs.append(f[::-1] if r else f)
        for i, r in ((0, 1), (M_ - 1, 0)): fs += [(lambda f: f[::-1] if r else f)((i * 5 + j, i * 5 + j + 1, n + i * 5 + j + 1, n + i * 5 + j)) for j in range(4)]
        add(mesh(vs, fs, m, 'gore'))
        e = [P(u if u < g + 1 else g + .9999, T1, .8) for u in U]; add(sweep(e, rect(-1.4, -2.6, 1.4, 2.6, .4, 2), 'webk', caps=False)); p = P(g, T1, 0); s = 1 if p[0] > 0 else -1; q = 1 if p[1] > 0 else -1
        add(rod((p[0] * .995, p[1] * .995, p[2] - 1), (s * 13, q * 7, 198), .62, 'cer', 4, 0)); add(sweep([P(g, t, -.6) for t in V_], rect(-.9, -.5, .9, .5, .2, 1), 'webk', caps=False))
        if g % 2 == 0: h = P(g + .5, T1, -1.4); glow(ball((h[0], h[1], h[2]), 2.2, 'x', 8), 'led', 'glow_acc')
    add(torus((0, 0, 360 + R * .6 * math.cos(T0) - .4), R * math.sin(T0), 2.2, 'webk', 'z', 24, 6))
    for s in (1, -1): add(rod((s * 13, -7, 198), (s * 13, 7, 198), 1.5, 'steel', 8, .3)); [add(rod((s * 13, q * 6, 198), (s * 12, q * 3, 152), 1.5, 'webk', 6, 0)) for q in (1, -1)]; add(blk(*sorted((s * 9, s * 15)), -5, 5, 144, 153, 'gm', 1.6, .8))
# ── 버기카: 1.7 x 3.4 x 1.86m, 앞 +y, 바퀴 가운데 (±92, 110 | -115, 42) ──
def tubeline(P, r=2.6, m='gm', n=0): add(sweep(catmull(P, n) if n else P, circ(0, 0, r, 10), m, 'tube', up=(0.13, .21, 1)))
def pline(P, r=2.6, m='gm'): [add(rod(a, b, r, m, 10, 0)) for a, b in zip(P[:-1], P[1:])]; [add(ball(p, r * 1.02, m, 10)) for p in P[1:-1]]
def buggy():
    # 바닥 틀과 앞뒤 차체
    add(prism(rp([(150, 34), (166, 46), (160, 56), (58, 50), (-64, 50), (-150, 56), (-164, 48), (-146, 36), (-90, 30), (92, 30)], 3, 3), -50, 50, 'cerk', 'x', ch=3)); add(blk(-58, 58, -62, 58, 31, 40, 'gm', 5, 1.6))
    def nose(y, w, z0, z1, t): return [(x, y, z) for x, z in rp([(-w, z0), (w, z0), (w, z1 - t), (w - t * 1.5, z1), (-w + t * 1.5, z1), (-w, z1 - t)], 3.4, 3)]
    H_ = loft([nose(y, w, z0, z1, t) for y, w, z0, z1, t in ((46, 62, 52, 99, 9), (70, 60, 52, 97, 10), (110, 52, 52, 90, 11), (146, 44, 52, 79, 10), (166, 38, 54, 70, 7), (171, 34, 56, 66, 4))], 'pt', 'nose'); cut(H_, prism(rp([(-26, 58), (26, 58), (22, 67), (-22, 67)], 2, 3), 158, 180, 'dark', 'y'), *[xf(blk(-15, 15, -3.2, 3.2, -4, 10, 'dark', 2.4, 0), Matrix.Translation((0, y, z)) @ rot4('x', -9)) for y, z in ((92, 91.5), (104, 89.5), (116, 87))]); add(bevel(H_, .8, 1, 30))
    for s in (1, -1): # 앞불 · 옆판 · 흙받기
        add(prism(rp([(s * 22, 69), (s * 41, 71.4), (s * 39, 78), (s * 24, 75.4)][::s], 1.4, 2), 148, 163, 'glk', 'y', ch=.8)); glow(prism(rp([(s * 24, 70.6), (s * 39.4, 72.6), (s * 38.9, 74.4), (s * 24.4, 72.4)][::s], .5, 2), 162, 163.7, 'x', 'y'), 'head', 'glow_white')
        D = prism(rp([(56, 41), (60, 60), (50, 88), (34, 84), (18, 62), (-40, 60), (-58, 72), (-72, 72), (-66, 41)], 4, 3), *sorted((s * 60, s * 74)), 'pt', 'x', ch=2.4); add(D); add(blk(*sorted((s * 58, s * 79)), -60, 52, 33, 41, 'gm', 3, 1.2)); glow(box(*sorted((s * 74, s * 74.8)), -34, 14, 50, 51.6, 'x'), 'side', 'glow_acc')
        for y, a0, a1 in ((110, 28, 158), (-115, 24, 150)):
            q = [(y + 53 * math.cos(a * D2R), 42 + 53 * math.sin(a * D2R)) for a in np.linspace(a0, a1, 13)]; i_ = [(y + 48.6 * math.cos(a * D2R), 42 + 48.6 * math.sin(a * D2R)) for a in np.linspace(a1, a0, 13)]; add(prism(q + i_, *sorted((s * 74, s * 108)), 'pt', 'x', ch=1.4)); add(prism([(y + (r + .1) * math.cos(a * D2R), 42 + (r + .1) * math.sin(a * D2R)) for r, A in ((49.8, np.linspace(a0, a1, 13)), (47.6, np.linspace(a1, a0, 13))) for a in A], *sorted((s * 104, s * 110)), 'gm', 'x', ch=.8))
            [add(rod((s * 48, y + d, 62), (s * 76, y + d * 3, 88), 1.6, 'gm2', 8, 0)) for d in (-6, 6)]
        for y in (110, -115): # 매달림 장치
            for z, zz in ((40, 36), (56, 50)): [add(rod((s * 48, y + d, z), (s * 80, y + d * .3, zz), 1.9, 'galv', 8, 0)) for d in (-15, 15)]
            add(blk(*sorted((s * 76, s * 82)), y - 7, y + 7, 30, 56, 'gm2', 2, 1)); add(rod((s * 50, y + 4, 84), (s * 74, y + 2, 44), 2.4, 'steel', 10, 0)); add(rod((s * 48.5, y + 4, 86.4), (s * 62, y + 3, 64), 4, 'gm', 12, .5)); c0, c1 = np.array((s * 60, y + 3.1, 67.4)), np.array((s * 73, y + 2, 45.6)); [add(xf(torus((0, 0, 0), 4.1, .85, 'orj', 'z', 14, 6), Matrix.Translation(c0 + (c1 - c0) * t) @ Vector(c1 - c0).to_track_quat('Z', 'Y').to_matrix().to_4x4())) for t in np.linspace(0, .96, 7)]; add(rod((s * 44, y, 44), (s * 82, y, 42), 2.2, 'gm', 8, 0))
    T_ = Side('T'); [fflat(T_, [(y, -7 + k * .22), (y + 7.8, -7 + k * .22 + .2), (y + 7.8, 7 - k * .22 - .2), (y, 7 - k * .22)], 'ink', .1) for k, y in enumerate(np.arange(54, 150, 8))]; [fgroove(T_, [(52, s * 34), (120, s * 28), (156, s * 22)], .9, .5) for s in (1, -1)]; [fscrew(T_, s * 44, 60, 1.6, 'hex') for s in (1, -1)]
    # 앞뒤 범퍼
    for z, w, y in ((46, 40, 172), (60, 46, 175)): pline([(-w - 8, 150, z), (-w, y, z), (w, y, z), (w + 8, 150, z)], 2.6)
    [add(rod((x, 172.4, 46), (x, 175, 60), 2, 'gm', 8, 0)) for x in (-30, 0, 30)]; add(prism(rp([(150, 33), (170, 44), (168, 46), (148, 36)], .6, 2), -30, 30, 'galv', 'x', ch=.8)); pline([(-52, -150, 52), (-46, -172, 52), (46, -172, 52), (52, -150, 52)], 2.6)
    # 뒤: 배터리·모터
    B = blk(-54, 54, -164, -78, 50, 88, 'pt', 6, 3); cut(B, blk(-44, 44, -150, -94, 84, 100, 'dark', 4, 0)); add(B); add(blk(-42, 42, -148, -96, 80, 86, 'gm2', 3, 1)); [add(blk(x - 2.4, x + 2.4, -146, -98, 85, 90.6, 'gm', 1.4, .8)) for x in np.linspace(-36, 36, 9)]
    [glow(box(x - .7, x + .7, -142, -102, 85.6, 86.4, 'x'), 'bat', 'glow_acc') for x in (-22.5, -4.5, 4.5, 22.5)]; add(blk(-46, 46, -168, -162, 60, 82, 'gm', 3, 1.4)); glow(box(-42, 42, -168.9, -167.8, 74, 77, 'x', ch=.3), 'tail', 'glow_red'); K = Side('K'); fvent(K, -30, 66, 30, 66, 2.6)
    # 조종석: 계기판·운전대·의자
    add(prism(rp([(52, 78), (52, 100), (44, 103), (34, 97), (36, 84)], 2, 3), -58, 58, 'gm', 'x', ch=2)); [(add(xf(blk(-w - 1.4, w + 1.4, -1.2, 1.2, -h - 1.3, h + 1.3, 'poly', 1, .5), Matrix.Translation((x, y, z)) @ rot4('x', 24))), glow(xf(blk(-w, w, -1.9, -1.1, -h, h, 'x', .8, 0), Matrix.Translation((x, y, z)) @ rot4('x', 24)), 'scr', 'glow_acc')) for x, y, z, w, h in ((0, 39, 104, 8, 3), (34, 35, 101, 10.5, 5.4))]
    X = Matrix.Translation((0, 28, 96)) @ rot4('x', 58); [add(xf(o, X)) for o in (torus((0, 0, 0), 16, 1.7, 'rub', 'z', 28, 8), prism(rp([(-14.6, -2), (14.6, -2), (6, 2.4), (-6, 2.4)], .8, 2), -.9, .9, 'gm2', 'z', ch=.3), prism(rp([(-2, -14.6), (2, -14.6), (3, 0), (-3, 0)], .8, 2), -.9, .9, 'gm2', 'z', ch=.3), lx([(-1.6, 4.4), (1.6, 4.4), (2, 3.8), (2, 0)], 'poly', (0, 0), 16), rod((0, 0, -1), (0, 0, -20), 2.2, 'gm', 10, 0))]
    # 가운데 한 자리 (맞는 자리와 보이는 자리가 같게): 방석은 엉덩이 높이 65cm
    add(xf(blk(-22, 22, -20, 26, 0, 12, 'polyg', 7, 3, 4), Matrix.Translation((0, -3, 50)) @ rot4('x', 5))); add(blk(-18, 18, -22, 18, 40, 51, 'gm', 3, 1)); R_ = lambda o: xf(o, Matrix.Translation((0, -17.5, 53)) @ rot4('x', 7)); add(R_(prism(rp([(-21, 0), (21, 0), (22, 30), (17, 58), (-17, 58), (-22, 30)], 6, 4), -7, 5, 'polyg', 'y', ch=3))); add(R_(prism(rp([(-12, 60), (12, 60), (11, 78), (-11, 78)], 4, 4), -5, 4, 'polyg', 'y', ch=2.4)))
    for s in (1, -1):
        add(R_(prism(rp([(s * 16, 6), (s * 22.4, 8), (s * 23, 32), (s * 18, 52), (s * 15, 50)][::s], 2, 3), 3, 9.6, 'poly', 'y', ch=2))); add(R_(sweep([(s * 8.4, 5.8, 54), (s * 9, 6.2, 30), (s * 11.6, 6.2, 6)], rect(-2, -.5, 2, .5, .2, 2), 'orj', up=(1, 0, 0)))); add(R_(rod((s * 7, -.6, 55), (s * 7, -.6, 63), 1, 'steel', 6, 0)))
        B = blk(*sorted((s * 30, s * 55)), -58, 16, 39, 66, 'gm2', 4, 1.6, 3); cut(B, blk(*sorted((s * 34, s * 51)), -52, 10, 63.6, 70, 'gm2', 2.4, 0)); add(B); add(blk(*sorted((s * 35, s * 50)), -51, -22, 62, 65.4, 'cer2', 2, .8)); add(blk(*sorted((s * 35, s * 50)), -19, 9, 62, 65.4, 'cer2', 2, .8)); [add(blk(*sorted((s * 27.6, s * 31)), y - 4, y + 4, 56, 63, 'orj', .8, .5)) for y in (-40, -4)] # 양옆 짐칸
        add(blk(*sorted((s * 24, s * 28.4)), -8, 20, 60, 62.4, 'poly', 1, .6)) # 팔걸이 단추판
    add(blk(-20, 20, -74, -44, 40, 60, 'gm', 4, 1.6)); [add(blk(x - 5, x + 5, -70, -48, 59, 61, 'gm2', 1, .6)) for x in (-12, 0, 12)] # 자리 뒤 전원함
    # 지붕 틀
    A_, B_, C__ = (62, 46, 96), (58, 14, 183), (58, -62, 183)
    for s in (1, -1): m = lambda p: (s * p[0], p[1], p[2]); pline([m((66, 50, 60)), m(A_), m(B_), m(C__), m((64, -72, 96)), m((60, -74, 58))], 3); pline([m(C__), m((50, -150, 92))], 2.6); pline([m((63, -70, 108)), m((62, 34, 118))], 2.2)
    for a, b in ((B_, B_), (C__, C__), ((63.4, -70, 120), (63.4, -70, 120))): add(rod((-a[0], a[1], a[2]), (b[0], b[1], b[2]), 2.6, 'gm', 10, 0))
    add(rod((-60, -71, 118), (56, -63, 180), 2, 'gm', 8, 0)); add(rod((60, -71, 118), (-56, -63, 180), 2, 'gm', 8, 0)); add(blk(-54, 54, -60, 12, 182.6, 186.4, 'pt', 5, 1.4)); add(blk(-44, 44, 9, 18, 184, 192, 'gm2', 2.4, 1.4)); [add(blk(x - 9, x + 9, 16, 19, 185.2, 190.8, 'glk', 1.4, .5)) for x in (-32, -10.7, 10.7, 32)]; [glow(box(x - 7.6, x + 7.6, 18.8, 19.7, 186.6, 189.4, 'x'), 'bar', 'glow_white') for x in (-32, -10.7, 10.7, 32)]
    for s in (1, -1): add(xf(blk(-7, 7, -2, 2, -4.6, 4.6, 'gm', 1.6, .8), Matrix.Translation((s * 78, 38, 112)))); add(rod((s * 62, 40, 110), (s * 74, 38, 111), 1.2, 'gm', 8, 0))
    [(ftext(Side(q), 'SQUAD 4X', -14, 56.4, 4.4, 'ink', 'Orbitron'), ftext(Side(q), '04', 42, 74, 12, 'ink', 'Orbitron')) for q in 'RL']
def bwh(): # 바퀴: 지름 84, 폭 30, 축 = x, 가운데 원점. 바깥 = +x
    r = 42; add(lathe([(-14, 25), (-15, 30), (-14, 37), (-11.5, 39.2), (11.5, 39.2), (14, 37), (15, 30), (14, 26), (11, 25)], 'tyre', (0, 0), 'x', 32)); L = []
    for i in range(16):
        for s in (1, -1): a = (i + (.5 if s > 0 else 0)) * 22.5; o = prism(rp([(s * 1, -3.2), (s * 13.4, -5), (s * 15.4, -3), (s * 15.4, 2.6), (s * 13.4, 4.4), (s * 1, 3.4)][::s], .7, 2), 38, r, 'tyre', 'z', ch=.6); add(xf(o, rot4('x', a)))
    D = lathe([(6, 25.8), (11.6, 25.8), (12.6, 24.6), (11.2, 22), (9.6, 12), (12, 9), (13, 6), (13, 0)], 'gm2', (0, 0), 'x', 32); cut(D, [rot(prism(rp([(-3.6, 12), (3.6, 12), (5, 21), (-5, 21)], 1.4, 3), 4, 20, 'dark', 'x'), 'X', 60 * q, (0, 0, 0)) for q in range(6)]); add(bevel(D, .4, 1, 35)); add(lathe([(-12, 0), (-12, 24), (4, 24.4)], 'gm', (0, 0), 'x', 24)); add(lathe([(12.4, 5), (14, 4.6), (14.4, 3.6), (14.4, 0)], 'orj', (0, 0), 'x', 18)); glow(lathe([(12.4, 24.5), (12.9, 24.2), (12.6, 23.2), (12, 23)], 'x', (0, 0), 'x', 32, caps=False), 'rim', 'glow_white')
# ── 보급 상자 1.5 x 1.5 x 1.2m ──
def supc():
    paint('sgr', 'pt', '#3f7a5c', '#386f53'); B = blk(-70, 70, -70, 70, 9, 112, 'sgr', 9, 3, 3); add(B); add(blk(-73, 73, -73, 73, 0, 13, 'gm', 10, 2, 3)); add(blk(-73, 73, -73, 73, 92, 100, 'gm', 10, 1.6, 3)); add(blk(-66, 66, -66, 66, 110, 118, 'gm2', 8, 2.4, 3)); R4 = [rot4('z', a) for a in (0, 90, 180, 270)]
    for M4 in R4:
        C_ = prism(rp([(57, 74.6), (74.6, 57), (74.6, 74.6)], 3, 3), 2, 119, 'cerk', 'z', ch=1.6); add(xf(C_, M4)); add(xf(prism(rp([(58, 63), (63, 58), (71, 66), (66, 71)], 1.4, 2), 116, 122.6, 'galv', 'z', ch=.8), M4)); P_ = prism(rect(-48, 24, 48, 84, 6, 4), 68, 73.4, 'cer', 'y', ch=1.6); cut(P_, prism(rect(-42, 30, 42, 78, 4, 4), 72, 80, 'cer', 'y')); add(xf(P_, M4))
        for s in (1, -1): add(xf(blk(*sorted((s * 26, s * 36)), 70, 76, 84, 106, 'gm2', 1.6, 1), M4)); add(xf(blk(*sorted((s * 28, s * 34)), 75, 78, 88, 98, 'orj', 1, .6), M4))
        glow(xf(box(-44, 44, 72.6, 73.6, 18, 20.4, 'x', ch=.3), M4), 'strip', 'glow_amber')
    for i, s in enumerate(('F', 'R', 'K', 'L')): d = Side(s); f = 1; ftext(d, 'SUPPLY', 0, 60, 13, 'ink', 'Orbitron'); ftext(d, 'SQUAD AIRDROP  UNIT 04', 0, 43, 4, 'ink', 'ChakraPetch')
    add(lx([(117, 20), (121, 20), (122.4, 18), (122.4, 0)], 'gm', (0, 0), 32)); add(torus((0, 0, 124), 9, 1.7, 'galv', 'x', 24, 8)); [fvent('T', -40, x, 40, x, 2.4) for x in (-44, 44)]
NOFLOOR.update(('chute', 'bwh'))
if __name__ == '__main__': run('ride', dict(buggy=buggy, bwh=bwh, chute=chute, supc=supc), acc='#38c8ff', dens=dict(chute=.24))
