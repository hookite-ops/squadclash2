# 항구 묶음 (1 = 10cm): 화물선 ship 120x14m (뱃머리 -x, 갑판 9m) · 안벽 크레인 sts (다리 8x18m, 높이 27m, 팔 x -22..16) · 작업선 tug 4.5x21m (갑판이 z 0) · 전차선 기둥 cat 6.4m (팔은 +y 로 2.4m)
from base import *
from town import lx, blk
paint('hul', 'cer', '#22364f', '#1c2e45', r=.42, wear=('#4c6580', .5, 0, .3), grime=('#0c141d', .6)); paint('boot', 'cer', '#93332c', '#7d2a25', r=.5, wear=('#b9604f', .5, 0, .35), grime=('#30100d', .7)); paint('wht', 'cer', '#e9ecee', '#dfe3e6', r=.4, wear=('#f6f8f9', .5, 0, .3), grime=('#83888a', .55))
paint('dek', 'galv', '#5d6b66', '#53605c', r=.7, m=.1, wear=('#8b9a95', .6, .2, .4), grime=('#242b29', .7)); paint('orng', 'cer', '#e2632a', '#d45a24', r=.38); paint('yel', 'cer', '#e2ac2f', '#d79f24', r=.4); paint('tugr', 'cer', '#c23c2e', '#b03427', r=.4, wear=('#db7a66', .5, 0, .35), grime=('#3d120d', .6))
def boxes(L, m, f=True): # 상자 여러 개를 한 덩어리로 (겉에 얹는 디테일)
    V, F = [], []
    for x0, x1, y0, y1, z0, z1 in L: k = len(V); V += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; F += [(k + a, k + b, k + c, k + d) for a, b, c, d in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    o = mesh(V, F, m, 'bx'); return addf(o) if f else add(o)
def quads(L, name, mat): # 빛나는 네모 여러 개: 네 꼭짓점 목록
    V, F = [], []
    for q in L: k = len(V); V += q; F.append((k, k + 1, k + 2, k + 3))
    return glow(mesh(V, F, 'x', 'qd'), name, mat)
def rails(P, z, h=10.5, r=.22, m='wht', step=16, rows=(1, .55)): # 난간: 꺾은선을 따라
    for a, b in zip(P[:-1], P[1:]):
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = max(1, round(L / step)); [add(rod((*(a + (b - a) * k), z + h * q), (*(b), z + h * q), r, m, 4, 0)) for q in rows for k in (0,)]; [add(rod((*(a + (b - a) * i / n), z), (*(a + (b - a) * i / n), z + h), r, m, 4, 0)) for i in range(n + 1)]
def ship():
    # 옆모습: 고물(+x) → 이물(-x). 물 위로 보이는 부분만
    def sec(x, wd, ww, zt, zb=-20): return [(x, -ww * .9, zb), (x, -ww, zb + 14), (x, -(ww * .35 + wd * .65), zb + 62), (x, -wd, zt - 14), (x, -wd, zt), (x, wd, zt), (x, wd, zt - 14), (x, ww * .35 + wd * .65, zb + 62), (x, ww, zb + 14), (x, ww * .9, zb)]
    S = [(598, 62, 44, 90), (585, 67, 56, 90), (540, 70, 66, 90), (400, 70, 70, 90), (0, 70, 70, 90), (-330, 70, 69, 90), (-430, 69, 58, 92), (-500, 62, 40, 98), (-550, 47, 22, 104), (-582, 26, 9, 109), (-600, 4, 2, 112)]
    X = np.unique(np.concatenate([np.linspace(-600, -330, 19), np.linspace(-330, 540, 8), [585, 598]])); A = np.array(sorted(S), float); st = [(x, *PchipInterpolator(A[:, 0], A[:, 1:])(x)) for x in X]
    def hw(s, z): q = sec(*s)[5:]; return float(np.interp(z, [p[2] for p in q[::-1]], [p[1] for p in q[::-1]]))
    for m, za, zb in (('boot', -20, 14), ('wht', 14, 17), ('hul', 17, 80), ('wht', 80, 82.6), ('hul', 82.6, None)): # 색 띠마다 한 덩어리
        R = []
        for s in st: z = np.linspace(za, zb if zb is not None else s[3], 5 if m != 'wht' else 2); L = [(s[0], hw(s, q) + (.35 if m == 'wht' else 0), q) for q in z]; R.append([(x, -y, q) for x, y, q in L] + L[::-1])
        add(loft(R, m, 'hull'))
    for s in (1, -1): # 판 이음선·글씨
        d = Side('F' if s > 0 else 'K'); [fgroove(d, [(x, 26), (x, 80)], .7, .5) for x in range(-320, 541, 62)]; fgroove(d, [(-330, 52), (540, 52)], .6, .5); ftext(d, 'SQUAD LINE', -40, 30, 26, 'inkw', 'Orbitron'); [ftext(d, str(n), 470 if s > 0 else 470, 20 + i * 6, 3.4, 'inkw', 'Orbitron') for i, n in enumerate((86, 90, 94, 98))]
        T_ = ftext(d, 'SQUAD STAR', 380, 68, 8.5, 'inkw', 'Orbitron'); [add(xf(lathe([(0, 4.6), (1.4, 4.8), (1.6, 3.2)], 'gm', (0, 0), 'y', 14, caps=False), Matrix.Translation((-520 + k * 0, s * 53, 88)) @ rot4('z', 0 if s > 0 else 180))) for k in (0,)]
    add(prism([(-430, -60), (-330, -65), (560, -65), (580, -58), (580, 58), (560, 65), (-330, 65), (-430, 60)], 88, 91.4, 'dek', 'z', ch=.8)); add(prism([(-590, -10), (-560, -34), (-510, -50), (-442, -60), (-442, 60), (-510, 50), (-560, 34), (-590, 10)], 100, 104.6, 'dek', 'z', ch=.8)); add(box(-446, -440, -61, 61, 88, 105, 'wht', ch=.6))
    for y in (-68.6, 68.6): rails([(-430, y), (330, y)], 90, 10.5, .28)
    # 짐칸 덮개 + 사이 다리
    for i in range(6): x = -385 + i * 130 + 62; add(blk(x - 58, x + 58, -52, 52, 91, 96, 'dek', 2, 1)); [boxes([(x - 58 + k * 14.5 - .7, x - 58 + k * 14.5 + .7, -51, 51, 96, 96.9) for k in range(1, 8)], 'galv')]
    for i in range(7):
        x = -390 + i * 130; [add(box(x - 2.4, x + 2.4, y - 1.4, y + 1.4, 91, 146, 'cer2', ch=.4)) for y in (-60, -30, 0, 30, 60)]; [add(box(x - 3.4, x + 3.4, -62, 62, z, z + 1.6, 'cer2', ch=.4)) for z in (118, 145)]; [add(rod((x, y, 92 + k * 27), (x, y + 30, 118 + k * 27), .6, 'cer2', 5, 0)) for k in (0, 1) for y in (-60, 30)]
    # 선실: 다섯 층 + 조타실
    add(blk(352, 500, -52, 52, 90, 178, 'wht', 3, 1.2)); [add(blk(349 - k, 503, -56, 56, 107.2 + k * 17.6 - 1.4, 107.2 + k * 17.6 + .6, 'wht', 3, .5)) for k in range(5)]; add(blk(344, 486, -70, 70, 178, 182, 'wht', 3, 1)); W = loft([[(x, y, z) for x, y in rect(a, -s, 470, s, 4, 3)] for z, a, s in ((182, 356, 44), (189, 352, 46), (201, 345, 50))], 'wht', 'br'); add(W); add(blk(338, 480, -54, 54, 201, 204.6, 'wht', 4, 1.2))
    for s in (1, -1): add(blk(346, 380, *sorted((s * 44, s * 69)), 182, 192, 'wht', 2, 1)); add(prism([(0, 0), (22, 0), (0, -22)], 350, 353, 'wht', 'x')) and xf(GROUPS[Part.cur][-1], Matrix.Translation((0, 48 if s > 0 else -48, 178)) @ (Matrix.Identity(4) if s > 0 else rot4('z', 180) @ Matrix.Translation((-703, 0, 0))))
    G = []
    for s in (1, -1): # 옆창
        d = Side('F' if s > 0 else 'K', flat=52)
        for k in range(5):
            z = 96 + k * 17.6; [fplate(d, rect(x - 3.2, z - .6, x + 3.2, z + 7.2, 1, 2), .5, .3, 'gm') for x in range(364, 494, 14)]; [fplate(d, rect(x - 2.4, z, x + 2.4, z + 6.6, .8, 2), .7, .2, 'glk') for x in range(364, 494, 14)]
        rails([(486, s * 69), (346, s * 69), (346, s * 46)], 182, 10, .25)
    for k in range(5): z = 96 + k * 17.6; boxes([(350.9, 352.2, y - 2.6, y + 2.6, z, z + 6.6) for y in range(-44, 45, 11)], 'glk'); boxes([(351.3, 352.2, y - 3.3, y + 3.3, z - .7, z + 7.3) for y in range(-44, 45, 11)], 'gm')
    g = isect(loft([[(x, y, z) for x, y in rect(a - .5, -s - .5, 470.5, s + .5, 4, 3)] for z, a, s in ((182, 356, 44), (189, 352, 46), (201, 345, 50))], 'x', 'gl'), box(300, 480, -80, 80, 190.6, 199, 'x')); setmat(g, 'glk'); add(g); boxes([(343.8, 353, y - .5, y + .5, 190, 199.4) for y in np.linspace(-45, 45, 11)], 'wht')
    # 굴뚝·돛대·구명정·앞쪽 돛대
    F_ = loft([[(x, y, z) for x, y in rect(508 + t, -24, 556 + t, 24, 9, 4)] for z, t in ((91, 0), (190, 4), (232, 10), (236, 10.6))], 'hul', 'fun'); add(F_); q = isect(loft([[(x, y, z) for x, y in rect(507.4 + t, -24.6, 556.6 + t, 24.6, 9, 4)] for z, t in ((91, 0), (190, 4), (232, 10))], 'x', 'q'), box(480, 600, -40, 40, 196, 218, 'x')); setmat(q, 'orng'); add(q); [add(rod((530 + dx, dy, 232), (533 + dx, dy, 252), 4.4, 'gm', 14, 1)) for dx, dy in ((-8, -8), (-8, 8), (10, 0))]
    add(rod((420, 0, 204), (420, 0, 262), 1.8, 'wht', 10, 0)); [add(rod((420, -w, z), (420, w, z), .9, 'wht', 6, 0)) for z, w in ((236, 18), (250, 11))]; [add(xf(blk(-14, 14, -2.2, 2.2, 0, 3.6, 'wht', 1.4, 1), Matrix.Translation((414, y, z)) @ rot4('z', a))) for y, z, a in ((0, 263, 70), (-16, 237, 20))]; add(ball((452, 26, 211), 8, 'wht', 16)); add(ball((452, -28, 209), 6, 'wht', 14)); [add(rod((x, y, 204), (x, y, 226), .5, 'steel', 5, 0)) for x, y in ((380, 40), (380, -40), (462, 0))]
    for s in (1, -1):
        o = loft([[(x, s * 62 + (y * w), 116 + z * h) for y, z in circ(0, 0, 1, 12)] for x, w, h in ((508, 1, 1), (513, 6, 6), (524, 8.6, 8.4), (552, 8.6, 8.4), (563, 6, 6), (568, 1, 1))], 'orng', 'lb'); add(o); [add(box(x - 1.2, x + 1.2, *sorted((s * 50, s * 66)), 126, 129, 'wht', ch=.4)) for x in (520, 556)]; [add(rod((x, s * 60, 90), (x, s * 52, 128), 1.2, 'wht', 6, 0)) for x in (520, 556)]; [add(rod((x, s * 62, 126), (x, s * 62, 122), .4, 'steel', 5, 0)) for x in (520, 556)]
    add(rod((-520, 0, 104), (-520, 0, 172), 2, 'wht', 10, 0)); add(rod((-520, -12, 160), (-520, 12, 160), .8, 'wht', 6, 0)); [add(rod((-520, 0, 150), (-470, y, 105), .5, 'steel', 5, 0)) for y in (-20, 20)]; [add(lathe([(-9, 5), (-8, 7), (8, 7), (9, 5)], 'gm2', (y * 0 - 545, 112), 'y', 16)) and xf(GROUPS[Part.cur][-1], Matrix.Translation((0, y, 0))) for y in (-13, 13)]
    for s in (1, -1): add(sweep([(x, s * (w - .8), z + 5) for x, w, _, z in S[7:]], rect(-1, -7, 1, 7), 'hul'))
    L = []
    for s in (1, -1): [L.append([(x - 2.2, s * 52.9, 96 + k * 17.6), (x - 2.2, s * 52.9, 102.4 + k * 17.6), (x + 2.2, s * 52.9, 102.4 + k * 17.6), (x + 2.2, s * 52.9, 96 + k * 17.6)][::s]) for x, k in ((378, 1), (406, 3), (434, 0), (448, 2), (476, 4), (364, 4))]
    quads(L, 'win', 'glow_white'); glow(ball((420, 0, 268), 2, 'x', 10), 'mast', 'glow_red'); [glow(box(x - 5, x + 5, s * 53 - 1.5, s * 53 + 1.5, 176.6, 177.6, 'x'), 'dl', 'glow_white') for x in (380, 440) for s in (1, -1)]
def truss(p0, p1, w, h, r, n, m='pt', ax='x'): # 세모 철골 상자 (x 방향)
    x0, x1 = p0[0], p1[0]; y, z = p0[1], p0[2]; C = [(y - w / 2, z), (y + w / 2, z), (y - w / 2, z + h), (y + w / 2, z + h)]; [add(box(x0, x1, cy - r, cy + r, cz - r, cz + r, m, ch=.3)) for cy, cz in C]
    X = np.linspace(x0, x1, n + 1)
    for i in range(n):
        a, b = X[i], X[i + 1]; c = (a + b) / 2
        for s in (-1, 1): add(rod((a, y + s * w / 2, z), (c, y + s * w / 2, z + h), r * .62, m, 5, 0)); add(rod((c, y + s * w / 2, z + h), (b, y + s * w / 2, z), r * .62, m, 5, 0))
        for zz in (z, z + h): add(rod((a, y - w / 2, zz), (a, y + w / 2, zz), r * .6, m, 5, 0))
def sts(): # 안벽 크레인
    for x in (-40, 40):
        for y in (-90, 90):
            add(loft([[(x + a, y + b, z) for a, b in rect(-w, -w * 1.1, w, w * 1.1, 1.4, 2)] for z, w in ((16, 5.4), (30, 6.4), (120, 6), (270, 5))], 'pt', 'leg')); add(prism(rp([(-15, 5), (15, 5), (11, 13), (6, 18), (-6, 18), (-11, 13)], 1, 2), -4.4, 4.4, 'gm2', 'y', ch=.8)) and xf(GROUPS[Part.cur][-1], Matrix.Translation((x, y, 0)))
            [add(lathe([(-3, 4.6), (-2.6, 5.4), (2.6, 5.4), (3, 4.6)], 'steel', (0, 0), 'y', 18)) and xf(GROUPS[Part.cur][-1], Matrix.Translation((x + d, y, 5.2))) for d in (-8.4, 8.4)]
            for k in range(4): fstripbox(x, y, 34 + k * 5, 6.5)
        add(box(x - 4.4, x + 4.4, -90, 90, 116, 126, 'pt', ch=.8)); add(box(x - 4.6, x + 4.6, -94, 94, 262, 274, 'pt', ch=.8)); [add(rod((x, s * 88, 128), (x, 0, 260), 2.2, 'pt', 8, 0)) for s in (1, -1)]
    for y in (-90, 90): add(box(-40, 40, y - 4, y + 4, 22, 32, 'pt', ch=.8)); add(box(-40, 40, y - 4, y + 4, 262, 272, 'pt', ch=.8)); add(rod((-40, y, 36), (40, y, 116), 1.8, 'pt', 8, 0)); add(rod((40, y, 128), (-40, y, 262), 1.8, 'pt', 8, 0))
    for y in (-10, 10): truss((-220, y, 274), (160, y, 274), 6, 15, .9, 26)
    [add(box(x - 1.2, x + 1.2, -13, 13, 287, 290, 'pt', ch=.3)) for x in range(-216, 161, 47)]; add(box(-221, -217, -14, 14, 272, 291, 'pt', ch=.6)); add(box(158, 162, -14, 14, 272, 291, 'pt', ch=.6))
    # 꼭대기 삼각 탑 + 당김 막대
    for y in (-14, 14): add(rod((-40, y, 272), (-26, y * .5, 372), 2.4, 'pt', 8, 0)); add(rod((40, y, 272), (-22, y * .5, 372), 2, 'pt', 8, 0)); [add(rod((-26, y * .5, 370), (x, y * .8, 291), .9, 'galv', 6, 0)) for x in (-196, -110, 140)]
    add(box(-31, -17, -9, 9, 370, 376, 'pt', ch=.6)); [add(box(-36 + k * 3, 24 - k * 15, y - .9, y + .9, 306 + k * 20, 308 + k * 20, 'pt', ch=.2)) for k in range(3) for y in (-10 + k * 1.6, 10 - k * 1.6)]; glow(ball((-24, 0, 380), 2.2, 'x', 10), 'av', 'glow_red')
    # 기계실
    add(blk(60, 128, -20, 20, 290, 324, 'wht', 2, 1)); add(blk(58, 130, -22, 22, 324, 327, 'gm', 2, .8)); d = Side('F', flat=20); K = Side('K', flat=20)
    for q in (d, K): [fvent(q, x, 296, x + 12, 318, 5, 'dark', 1) for x in (64,)]; ftext(q, 'SC-07', 97, 303, 7.4, 'ink', 'Orbitron'); fplate(q, rect(100, 291, 108, 311, .6, 2) if False else rect(118, 292, 126, 312, .6, 2), .5, .3, 'gm2')
    rails([(56, -24), (132, -24), (132, 24), (56, 24), (56, -24)], 290, 10.5, .3, 'yel', 14)
    # 운전실 + 도르래 차 + 집게
    add(box(-128, -84, -13, 13, 268, 273, 'gm2', ch=.6)); add(loft([[(x, y, z) for x, y in rect(-a, -12, 13, 12, 2, 2)] for z, a in ((238, 11), (246, 15), (264, 15), (267, 13))], 'wht', 'cab')) and xf(GROUPS[Part.cur][-1], Matrix.Translation((-134, 0, 0))); g = isect(loft([[(x, y, z) for x, y in rect(-a - .4, -12.4, 13.4, 12.4, 2, 2)] for z, a in ((238, 11), (246, 15), (264, 15))], 'x', 'cg'), box(-30, 8, -20, 20, 241, 260, 'x')); setmat(g, 'glk'); add(xf(g, Matrix.Translation((-134, 0, 0)))); add(box(-136, -128, -4, 4, 266, 272, 'gm2', ch=.4))
    for sx in (-1, 1):
        for sy in (-1, 1): add(rod((-104 + sx * 9, sy * 7, 270), (-104 + sx * 9, sy * 7, 176), .35, 'black', 5, 0))
    add(blk(-116, -92, -9, 9, 168, 177, 'yel', 1.4, .8)); add(blk(-109, -99, -61, 61, 160, 166, 'yel', 1.2, .7)); [add(box(-116, -92, s * 58 - 2, s * 58 + 2, 158, 166, 'yel', ch=.5)) for s in (1, -1)]; [add(box(-104 + sx * 11 - 1, -104 + sx * 11 + 1, s * 59 - 1.4, s * 59 + 1.4, 152, 160, 'gm', ch=.3)) for s in (1, -1) for sx in (1, -1)]
    # 계단 탑 (다리 하나)
    x, y = 40, 90
    for k in range(9): z = 20 + k * 27; s = 1 if k % 2 else -1; add(xf(box(-1, 1, -14, 14, -.5, .5, 'galv'), Matrix.Translation((x + 12, y, z + 13.5)) @ rot4('x', s * 44))) ; add(box(x + 6, x + 18, y + s * 14 - 4, y + s * 14 + 4, z + 26, z + 27, 'galv', ch=.2)); add(xf(box(-.3, .3, -14, 14, 9, 9.6, 'yel'), Matrix.Translation((x + 17, y, z + 13.5)) @ rot4('x', s * 44)))
    for a in (-100, 0, 100): glow(box(a - 4, a + 4, -3, 3, 271.8, 273.2, 'x'), 'fl', 'glow_white')
def fstripbox(x, y, z, w): [addf(box(x - w - .1, x + w + .1, y - w * 1.12 - .1, y + w * 1.12 + .1, z, z + 2.4, 'black'))]
def tug(): # 안벽 작업선: 갑판(z 0)과 선실 지붕(z 20) 이 평평해야 함
    O = rp([(-22.4, -104.6, 6), (22.4, -104.6, 6), (22.4, 82, 10), (13, 104.6, 9), (-13, 104.6, 9), (-22.4, 82, 10)], 6, 5); H = loft([[(x * k, y * j, z) for x, y in O] for z, k, j in ((-62, .72, .90), (-46, .90, .955), (-20, .975, .985), (-6, 1, 1), (-1.2, 1, 1))], 'hul', 'hull'); add(H); q = isect(loft([[(x * k * 1.006, y * j * 1.002, z) for x, y in O] for z, k, j in ((-62, .72, .90), (-46, .90, .955), (-20, .975, .985), (-6, 1, 1))], 'x', 'q'), box(-30, 30, -120, 120, -70, -34, 'x')); setmat(q, 'boot'); add(q)
    add(prism([(x * .985, y * .996) for x, y in O], -1.2, 0, 'dek', 'z', ch=.2)); add(sweep([(x, y, -2.2) for x, y in O], rp([(-1.1, -1.6), (1.1, -1.6), (1.4, 0), (1.1, 1.6), (-1.1, 1.6)], .4, 2), 'rub', closed=True))
    for s in (1, -1): # 매단 바퀴 완충재
        for y in range(-86, 78, 22): t = torus((0, 0, 0), 3.6, 1.5, 'tyre', 'x', 18, 8); add(xf(t, Matrix.Translation((s * 23.4, y, -9.5)))); [add(rod((s * 22.9, y + d, -1.6), (s * 23.5, y + d * .8, -6.4), .22, 'galv', 5, 0)) for d in (-1.4, 1.4)]
    add(blk(-12.4, 12.4, -49.6, 49.6, 0, 18.6, 'wht', 2.4, .8, 3)); xf(GROUPS[Part.cur][-1], Matrix.Translation((0, 15, 0))); add(blk(-12.5, 12.5, -49.8, 49.8, 18.6, 20, 'dek', 2.6, .4, 3)); xf(GROUPS[Part.cur][-1], Matrix.Translation((0, 15, 0)))
    for s in (1, -1):
        d = Side('R' if s > 0 else 'L', flat=12.4); W = [(-26, -15), (-13, -2), (0, 11), (28, 41), (43, 58)]
        for a, b in W: a, b = (a, b); fplate(d, rect(a - .6, 8.4, b + .6, 16.2, 1.2, 3), .5, .3, 'gm'); fplate(d, rect(a, 9, b, 15.6, .9, 3), .7, .2, 'glk')
        fplate(d, rect(15, .8, 24, 17, 1, 3), .6, .3, 'hul'); fplate(d, rect(17, 10, 22, 15, .8, 3), .9, .2, 'glk'); add(rod((s * 13, 23, 7), (s * 13, 23, 9.6), .25, 'steel', 5, 0)); fflat(d, rect(-34, 3.4, 64, 5.4, 0, 1), 'tugr', .1); ftext(d, 'SC-24', 50, 5.9, 2, 'ink', 'Orbitron'); r = torus((s * 13.2, -30, 11), 2.6, .7, 'orng', 'x', 20, 8); add(r)
    F = Side('F', flat=64.6); [fplate(F, rect(x - 4.6, 8.4, x + 4.6, 16.2, 1.1, 3), .5, .3, 'gm') for x in (-5.8, 5.8)]; [fplate(F, rect(x - 4, 9, x + 4, 15.6, .9, 3), .7, .2, 'glk') for x in (-5.8, 5.8)]; K = Side('K', flat=34.6); fplate(K, rect(-4.4, .8, 4.4, 17, 1, 3), .6, .3, 'hul'); fplate(K, rect(-2.6, 10, 2.6, 15, .8, 3), .9, .2, 'glk')
    for x, y in ((-15, 90), (15, 90), (-17, -94), (17, -94)): add(lx([(0, 1.5), (3, 1.5), (3.2, 2.1), (4.2, 2.1), (4.5, 1.4)], 'gm', (x, y), 14)); 
    add(blk(-7, 7, -92, -74, 0, 4.4, 'gm2', 1.4, .6)); add(lathe([(-6, 2.8), (-5.6, 4), (-4.6, 4), (-4.4, 1.8), (4.4, 1.8), (4.6, 4), (5.6, 4), (6, 2.8)], 'yel', (0, 0), 'x', 20)); xf(GROUPS[Part.cur][-1], Matrix.Translation((0, -60, 4.6))); add(lathe([(-4.3, 3.1), (4.3, 3.1)], 'clw', (0, 0), 'x', 18)); xf(GROUPS[Part.cur][-1], Matrix.Translation((0, -60, 4.6))); [add(box(x - .6, x + .6, -63, -57, 0, 5, 'gm', ch=.3)) for x in (-6.6, 6.6)]
    [add(lx([(0, 2.2), (.8, 2.3), (3, 2.1), (3.4, 1.2)], 'orng', (x, y), 12)) for x, y in ((-17, 74), (17.5, 72))]; [add(torus((-14, -78, .5 + i * .8), 3.4 - i * .3, .42, 'clw', 'z', 20, 6)) for i in range(3)]
    add(rod((0, 56, 20), (0, 56, 38), .6, 'wht', 8, 0)); add(rod((-5, 56, 32), (5, 56, 32), .35, 'wht', 6, 0)); add(xf(blk(-5, 5, -.9, .9, 0, 1.4, 'wht', .6, .4), Matrix.Translation((0, 56, 38)) @ rot4('z', 24))); glow(ball((0, 56, 40.6), .8, 'x', 8), 'm', 'glow_white'); glow(box(-13.2, -12.9, 63, 64, 13, 14, 'x'), 'nr', 'glow_red'); glow(box(12.9, 13.2, 63, 64, 13, 14, 'x'), 'ng', 'glow_trit'); [glow(box(s * 13 - .5, s * 13 + .5, y - 2, y + 2, 17.4, 17.9, 'x'), 'dl', 'glow_white') for s in (1, -1) for y in (20, -20)]
def cat(): # 전차선 기둥
    add(blk(-4, 4, -4, 4, -4, 2.4, 'con', .6, .3)); add(prism([(-1.5, -1.4), (1.5, -1.4), (1.5, -1.05), (.22, -1.05), (.22, 1.05), (1.5, 1.05), (1.5, 1.4), (-1.5, 1.4), (-1.5, 1.05), (-.22, 1.05), (-.22, -1.05), (-1.5, -1.05)], 2.4, 66, 'galv', 'z')); add(box(-2.6, 2.6, -2.6, 2.6, 2.4, 3, 'galv', ch=.1)); [add(lx([(3, .4), (3.6, .4), (3.7, .25)], 'steel', (x, y), 6)) for x in (-2, 2) for y in (-2, 2)]
    add(rod((0, 1.4, 50), (0, 16, 61.8), .42, 'galv', 8, 0)); add(rod((0, 1.4, 62.4), (0, 26, 62.4), .42, 'galv', 8, 0)); add(rod((0, 10, 58.4), (0, 24, 57.2), .26, 'galv', 6, 0)); add(rod((0, 14, 62), (0, 13, 58.2), .22, 'galv', 6, 0))
    for y, z, a in ((4.4, 62.4, 0), (4.2, 52.27, 38.9)):
        for k in range(5): add(xf(lathe([(-.35, .5), (-.2, 1.25), (.2, 1.25), (.35, .5)], 'nav3', (0, 0), 'y', 14), Matrix.Translation((0, y + k * 1.05 * math.cos(a * D2R), z + k * 1.05 * math.sin(a * D2R))) @ rot4('x', a)))
    add(rod((0, 24, 62.4), (0, 24, 57.4), .2, 'steel', 6, 0)); add(box(-.4, .4, 23.4, 24.6, 55.8, 57.6, 'brass', ch=.1)); add(blk(-2, 2, 1.5, 4.4, 14, 22, 'cmp3', .4, .2)); glow(box(-1.2, 1.2, 4.4, 4.52, 20.4, 20.8, 'x'), 'st', 'glow_trit'); F = Side('F'); addf(box(-1.62, 1.62, -1.5, 1.5, 24, 30, 'yel')); [addf(box(-1.66, 1.66, -1.54, 1.54, 24.6 + i * 1.6, 25.4 + i * 1.6, 'black')) for i in range(3)]; add(rod((0, -1.6, 64), (0, -1.6, 4), .16, 'black', 5, 0))
paint('nav3', 'cer', '#5a2b20', '#4d241b', r=.2); paint('cmp3', 'cer2', '#8a949d', '#7f8992', r=.55)
JOINT.update(ship=[])
if __name__ == '__main__': run('port', dict(ship=ship, sts=sts, tug=tug, cat=cat), '#46c8ff', dens={'ship': .40, 'sts': .55, 'tug': 2.4, 'cat': 2.2}, unit=.1)
