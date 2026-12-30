# 도시 설비·창고·집 안 가구 묶음: 매점 kiosk 4x4x2.8m · 매표소 ticket 4m 마디 · 버스 정류장 stop 5x1.6x2.55m (유리는 게임이 그림) · 분수 fount 3x3x.9m · 목재 더미 lumb 4x2x1.3m · 작전 탁자 holo 6x1.6x1m
# 창고 선반 rack 4.5x1x3m · 진열대 gond 4x.8x1.1m · 크레인 다리 cleg 1.2x1.2x10m · 크레인 보 gird 2m 마디 · 운반차 troll · 천장등 ceil 1.8m · 컨베이어 conv 2m 마디 · 파쇄기 crush 6x6x4m · 가공기 cnc 6x2x2.2m
# 탁자 table · 스툴 stool · 옷장 ward · 침대 bed 2x1m (베개 +x) · 책상 desk · 타이어 tyres · 쓰레기 봉투 bags · 쓰레기통 bin · 선착장 말뚝 pile 6m
from base import *
from town import lx, blk, sq, ringpath
SPEC['wat'] = dict(col='#2f86a6', c2='#28789a', r=.05, m=0, wear=None, micro='none', grime=None, rub=1); SPEC['card'] = dict(col='#b98d5c', c2='#a97d4d', r=.9, m=0, wear=('#d5b083', .9, 0, .3), micro='poly', grime=('#4f3820', .5), rub=1.05)
for k, a, b in (('t0', '#3f78b8', '#386ca8'), ('t1', '#d8dde2', '#cdd3d9'), ('t2', '#e29a2c', '#d28c22'), ('t3', '#3c9a74', '#348a67'), ('t4', '#c8463a', '#b73d32'), ('t5', '#7b5bb0', '#6d4f9f')): SPEC[k] = {**SPEC['pt'], 'col': a, 'c2': b, 'r': .42}
def screen(M4, w, h, seed=0): # 노선도 화면 (앞 +y, 가운데 원점)
    add(xf(prism(rect(-w / 2, -h / 2, w / 2, h / 2, 4, 3), 0, 4, 'gm', 'y', ch=1), M4)); add(xf(prism(rect(-w / 2 + 4, -h / 2 + 4, w / 2 - 4, h / 2 - 4, 2, 2), 3, 4.8, 'glk', 'y'), M4)); r = np.random.default_rng(seed)
    for i, m in enumerate(('glow_acc', 'glow_amber', 'glow_trit')):
        y = h * (.28 - .2 * i); P = [(-w * .4, y), (-w * (.1 + .08 * i), y), (w * (.02 + .06 * i), y - h * .16), (w * .4, y - h * .16)]
        for a, b in zip(P[:-1], P[1:]): L = math.hypot(b[0] - a[0], b[1] - a[1]); n = ((b[1] - a[1]) / L * 1.1, -(b[0] - a[0]) / L * 1.1); glow(xf(mesh([(a[0] + n[0], 5.2, a[1] + n[1]), (b[0] + n[0], 5.2, b[1] + n[1]), (b[0] - n[0], 5.2, b[1] - n[1]), (a[0] - n[0], 5.2, a[1] - n[1])], [(0, 1, 2, 3)], 'x'), M4), 'ln', m)
        for t in (0, .5, 1): p = (P[0][0] + (P[1][0] - P[0][0]) * t, y); glow(xf(mesh([(p[0] + 2.6 * math.cos(a), 5.6, p[1] + 2.6 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], [tuple(range(7, -1, -1))], 'x'), M4), 'dt', 'glow_white')
    glow(xf(box(-w * .4, w * .1, 5, 5.4, h * .38, h * .42, 'x'), M4), 'hd', 'glow_white')
def shopwin(M4, x0, x1, z0, z1, d, shelves=2, seed=0): # 안이 환한 창 (앞 +y = d). 물건 그림자
    f = prism(rect(x0 - 5, z0 - 5, x1 + 5, z1 + 5, 3, 2), d - 4, d + 3, 'gm', 'y', ch=1); cut(f, prism(rect(x0, z0, x1, z1, 1, 1), d - 9, d + 9, 'gm', 'y')); add(xf(f, M4)); w = (x1 - x0) / 4
    for i in range(4): glow(xf(mesh([(x0 + w * i, d - 3, z0), (x0 + w * i, d - 3, z1), (x0 + w * (i + 1), d - 3, z1), (x0 + w * (i + 1), d - 3, z0)], [(0, 1, 2, 3)], 'x'), M4), 'pane', 'glow_win' if i % 3 else 'glow_wm')
    r = np.random.default_rng(seed)
    for j in range(shelves):
        z = z0 + (z1 - z0) * j / shelves; add(xf(box(x0, x1, d - 2.4, d + .4, z - .8 if j else z, z + 1.6, 'gm2'), M4)); x = x0 + 4
        while x < x1 - 12: q = r.uniform(5, 13); h = r.uniform(9, (z1 - z0) / shelves * .62); add(xf(prism(rect(x, z + 1.6, x + q, z + 1.6 + h, 1.4, 2), d - 2.2, d - 1, ('dark', 't%d' % r.integers(0, 6))[int(r.uniform() > .35)], 'y'), M4)); x += q + r.uniform(2, 9)
def kiosk():
    add(blk(-196, 196, -196, 196, 0, 14, 'gm', 14, 2, 4)); B = prism(rect(-192, -192, 192, 192, 18, 5), 14, 262, 'pt', 'z'); N = [M4 for M4 in (Matrix.Identity(4), rot4('z', 180))]; cut(B, *[xf(prism(rect(-152, 108, 152, 218, 4, 2), 176, 220, 'dark', 'y'), m) for m in N]); add(bevel(B, 1.4, 1, 40)); add(blk(-198, 198, -198, 198, 262, 276, 'gm', 20, 3, 5)); add(blk(-150, 150, -150, 150, 275, 281, 'gm2', 12, 2, 3))
    for k, m in enumerate(N):
        shopwin(m, -148, 148, 112, 214, 184, 2, k); add(xf(prism(rp([(190, 100), (212, 101), (213, 104), (211, 107), (190, 108)], .8, 1), -160, 160, 'cer', 'x', ch=1), m)); add(xf(prism(rp([(190, 219), (201, 219), (201, 233), (190, 233)], 3, 3), -158, 158, 'gm2', 'x', ch=1), m)); glow(xf(box(-150, 150, 194, 199, 218, 219, 'x'), m), 'led', 'glow_white')
        add(xf(prism(rect(-170, 236, 170, 258, 3, 2), 190, 195, 'glk', 'y', ch=1), m)); [glow(xf(box(x, x + 26, 195, 195.8, 245.6, 248.4, 'x', ch=.4), m), 'dash', 'glow_acc') for x in (-160, -128, 102, 134)]
        o = ftext('F', 'KIOSK 24', 0, 247, 11, 'x', 'Orbitron'); [L.remove(o) for L in FLOATS.values() if o in L]; q = [v.co.y for v in o.data.vertices]; xf(o, Matrix.Translation((0, 195.9 - max(q), 0))); glow(xf(o, m), 'tx', 'glow_white')
        [add(xf(prism(rect(x - 44, 24, x + 44, 92, 4, 2), 191, 193.6, 'pt', 'y', ch=.8), m)) for x in (-98, 0, 98)]; [glow(xf(mesh([(x0, 0, 262.6 + 0 * y) for x0, y in ()] or [(-180, 199, 268), (-180, 199, 270.4), (180, 199, 270.4), (180, 199, 268)], [(0, 1, 2, 3)], 'x'), m), 'rl', 'glow_acc')]
    for k, s in enumerate((90, -90)): [screen(rot4('z', s) @ Matrix.Translation((x, 191, 138)), 140, 190, k * 2 + i) for i, x in enumerate((-86, 86))]
def ticket(): # 4m 마디, 앞 +y
    B = box(-200, 200, -118, 112, 10, 244, 'pt'); cut(B, box(-178, 178, 100, 130, 108, 214, 'dark')); add(B); add(box(-200, 200, -114, 108, 0, 11, 'gm')); add(prism(rp([(-120, 243), (120, 243), (124, 247), (124, 256), (120, 260), (-120, 260)], 2, 2), -200, 200, 'gm', 'x')); add(prism(rp([(110, 98), (138, 99), (139, 102.6), (137, 106), (110, 107)], .8, 1), -200, 200, 'cer', 'x')); add(prism(rect(-200, 219, 200, 241, 0), 111, 115.4, 'glk', 'y'))
    for s in (1, -1):
        x = s * 92; shopwin(Matrix.Identity(4), x - 78, x + 78, 112, 210, 109, 1, 5 + s); add(prism(rect(x - 14, 107, x + 14, 113, 2, 2), 110, 126, 'gm2', 'y', ch=.8)); add(lx([(0, 1), (.1, 5), (16, 1.2), (17, .4)], 'gm', (x + 40, 124), 8).data and xf(lx([(0, 5), (1, 5), (2, 1), (16, 1), (19, 3), (20, 2)], 'gm', (0, 0), 10), Matrix.Translation((x + 40, 124, 107)))); lit('F', '0%d' % (1 if s > 0 else 2), x + 62, 230, 12, 'glow_amber'); lit('F', 'TICKET' if s > 0 else 'CHARGE', x - 14, 230, 10, 'glow_white'); [add(prism(rect(x + d - 40, 20, x + d + 40, 90, 4, 2), 111, 114, 'pt', 'y', ch=.8)) for d in (-46, 46)]
    glow(box(-200, 200, 113.6, 114.6, 94, 96, 'x'), 'l', 'glow_acc')
def stop():
    add(prism(rp([(-78, 243), (70, 240), (80, 244), (80, 250), (70, 254), (-78, 255)], 2, 2), -250, 250, 'gm', 'x', ch=2, ch0=2)); add(prism(rect(-236, -70, 236, 66, 6, 3), 253, 257, 'cer2', 'z', ch=1)); glow(box(-232, 232, 40, 46, 239.6, 241.4, 'x', ch=.2), 'led', 'glow_white'); glow(box(-246, 246, 80, 80.8, 246, 248, 'x'), 'ed', 'glow_acc')
    for x in (-236, 0, 236): add(prism(rect(x - 5, -80, x + 5, -66, 2, 2), 0, 244, 'gm', 'z')); add(blk(x - 11, x + 11, -80, -58, 0, 3, 'gm2', 2, .8)); add(prism([(-70, 214), (-66, 214), (-30, 243), (-42, 243)], x - 3, x + 3, 'gm', 'x', ch=.6))
    add(prism(rp([(-150, -36), (150, -36), (150, 22), (-150, 22)], 5, 3), 46, 51, 'wdn', 'z', ch=1.4, ch0=1.4)); [add(prism(rp([(-30, 0), (18, 0), (14, 46), (-26, 46)], 2, 2), x - 4, x + 4, 'gm', 'x', ch=1)) for x in (-112, 0, 112)]; [add(sweep([(x, -30, 50), (x, -28, 70), (x, 12, 70), (x, 14, 50)], circ(0, 0, 1.6, 8), 'steel')) for x in (-52, 52)]
    add(prism(rect(120, 196, 234, 232, 4, 3), 8, 16, 'gm', 'y', ch=1.2, ch0=1.2)); add(prism(rect(124, 200, 230, 228, 2, 2), 15, 17, 'glk', 'y')); [add(box(x - 1.6, x + 1.6, 10, 13, 230, 243, 'gm')) for x in (140, 214)]; G = Side('F', flat=16.4); [lit(G, t, u, v, 8, m, lift=.9) for t, u, v, m in (('BUS 07', 200, 220, 'glow_amber'), ('3 MIN', 152, 220, 'glow_white'), ('BUS 21', 200, 208, 'glow_amber'), ('9 MIN', 152, 208, 'glow_white'))]
def fount():
    O, I = ringpath(148, 62, 64), ringpath(118, 40, 64)
    for k in range(8): # 테두리 의자 돌
        q = [(k * 8 + i) % 64 for i in range(9)]; P = [tuple(O[i]) for i in q] + [tuple(I[i]) for i in q[::-1]]; c = np.mean(P, 0); add(prism([tuple(c + (np.array(p) - c) * .992) for p in P], 46, 60, 'cer', 'z', ch=2.4, ch0=2.4))
    B = prism(rect(-140, -140, 140, 140, 56, 8), 0, 46, 'con', 'z', ch=1); cut(B, prism(rect(-122, -122, 122, 122, 42, 8), 12, 60, 'con', 'z')); add(B); add(prism(rect(-123, -123, 123, 123, 43, 8), 6, 48, 'wat', 'z')); g, h = ringpath(141, 57, 48), ringpath(141, 57, 48); glow(loft([[(*p, 40) for p in g], [(*p, 43) for p in g]], 'x', 'rim', caps=False), 'rim', 'glow_acc')
    add(lx([(40, 40), (56, 36), (60, 30), (62, 18), (70, 15), (78, 26), (84, 44), (87, 46), (88, 44), (85, 26), (84, 2)], 'cer', (0, 0), 28)); add(lx([(84, 41), (85, 1)], 'wat', (0, 0), 28, caps=False)); add(lx([(84, 7), (94, 6), (98, 3), (99, 1)], 'copper', (0, 0), 14)); glow(lx([(86, 7.2), (88, 7.2)], 'x', (0, 0), 14, caps=False), 'c', 'glow_acc')
    for k in range(8): a = k * math.pi / 4; add(sweep([((44 + 34 * t) * math.cos(a), (44 + 34 * t) * math.sin(a), 86 + 10 * t - 48 * t * t) for t in (0, .25, .5, .75, 1)], circ(0, 0, 1.3, 5), 'cer')); add(lx([(48, 9), (49, 7), (49.6, 1)], 'cer', (82 * math.cos(a), 82 * math.sin(a)), 9))
def lumb():
    r = np.random.default_rng(4)
    for j in range(4):
        for x in (-140, 0, 140): add(box(x - 5, x + 5, -96, 96, j * 32, j * 32 + 6, 'wdn'))
        for i in range(7): d = r.uniform(-7, 7); y = -84 + i * 28; o = box(-194 + d, 194 + d, y - 13, y + 13, j * 32 + 6, j * 32 + 31, 'cutw', ch=1); add(o); add(box(-194.6 + d, -194 + d, y - 11.6, y + 11.6, j * 32 + 7.4, j * 32 + 29.6, 'wdn')); add(box(194 + d, 194.6 + d, y - 11.6, y + 11.6, j * 32 + 7.4, j * 32 + 29.6, 'wdn'))
    for x in (-96, 96): add(sweep([(x, -98.6, 4), (x, -98.6, 128), (x, 98.6, 128), (x, 98.6, 4)], [(-2.6, -.5), (2.6, -.5), (2.6, .5), (-2.6, .5)], 'gm', closed=True, up=(1, 0, 0))); add(box(x - 4, x + 4, 99, 102, 60, 72, 'steel', ch=.8))
def holo():
    add(blk(-270, 270, -56, 56, 0, 10, 'gm', 6, 2)); add(prism(rp([(-54, 8), (54, 8), (70, 78), (70, 88), (-70, 88), (-70, 78)], 3, 3), -286, 286, 'gm2', 'x', ch=3, ch0=3)); T = blk(-299, 299, -79, 79, 86, 98, 'cer', 12, 3, 4); cut(T, prism(rect(-284, -64, 284, 64, 6, 3), 94, 110, 'dark', 'z')); add(bevel(T, .8, 1, 40)); add(prism(rect(-284, -64, 284, 64, 6, 3), 90, 95, 'glk', 'z')); r = np.random.default_rng(6)
    H = lambda x, y: 5 * math.exp(-((x - 120) / 70) ** 2 - ((y - 8) / 34) ** 2) + 3.6 * math.exp(-((x + 150) / 60) ** 2 - ((y + 14) / 30) ** 2) + 1.2 * math.sin(x * .03) * math.cos(y * .06) + 1.4; W = lambda P, w, m: [glow(mesh([(a[0] - n[0], a[1] - n[1], a[2]), (b[0] - n[0], b[1] - n[1], b[2]), (b[0] + n[0], b[1] + n[1], b[2]), (a[0] + n[0], a[1] + n[1], a[2])], [(0, 1, 2, 3)], 'x'), 'map', m) for a, b in zip(P[:-1], P[1:]) for L in [math.hypot(b[0] - a[0], b[1] - a[1]) or 1] for n in [((b[1] - a[1]) / L * -w, (b[0] - a[0]) / L * w)]]
    for y in np.linspace(-56, 56, 9): W([(x, y, 96 + H(x, y)) for x in np.linspace(-270, 270, 28)], .45, 'glow_acc')
    for x in np.linspace(-270, 270, 28): W([(x, y, 96 + H(x, y)) for y in np.linspace(-56, 56, 9)], .3, 'glow_acc')
    for x, y, m in ((118, 6, 'glow_red'), (-150, -14, 'glow_trit'), (-30, 26, 'glow_amber'), (40, -34, 'glow_trit')): z = 97 + H(x, y); glow(loft([[(x + R * math.cos(a), y + R * math.sin(a), z + q) for a in np.linspace(0, 2 * math.pi, 5)[:-1]] for q, R in ((0, .2), (7, 3.6), (10, .3))], 'x'), 'mk', m)
    for k in (0, 180): m = rot4('z', k); [add(xf(prism(rect(x - 52, 24, x + 52, 70, 4, 2), 55.5, 62, 'gm', 'y', ch=1), m @ Matrix.Translation((0, 3, 0)))) for x in (-190, -64, 64, 190)]; [glow(xf(box(x - 30, x + 30, 65, 66, 60, 62, 'x', ch=.2), m), 'l', 'glow_acc') for x in (-190, -64, 64, 190)]
    glow(loft([[(*p, z) for p in rect(-299.6, -79.6, 299.6, 79.6, 12, 4)] for z in (90.4, 92.4)], 'x', 'e', caps=False), 'edge', 'glow_acc')
def rack():
    r = np.random.default_rng(9)
    for x in (-221, 0, 221): [add(blk(x - 4, x + 4, y - 4, y + 4, 0, 300, 't0', 1.4, 1)) for y in (-45, 45)]; [add(rod((x, -45, z), (x, 45, z + 48), 1.6, 't0', 6, 0)) for z in range(14, 260, 52)]; [add(box(x - 7, x + 7, y - 7, y + 7, 0, 1.6, 'gm')) for y in (-45, 45)]
    add(box(-218, 218, -1, 1, 4, 296, 'dark'))
    for j in range(4):
        z = 12 + j * 72; [add(prism(rp([(y - 3, z), (y + 3, z), (y + 3, z + 11), (y - 3, z + 11)], 1, 1), -218, 218, 't2', 'x')) for y in (-46, 46)]; add(box(-218, 218, -43, 43, z + 7, z + 11, 'galv'))
        for s in (1, -1):
            x = -210
            while x < 200:
                w = r.uniform(30, 58); w = min(w, 212 - x); h = r.uniform(30, 54); k = r.integers(0, 8)
                if w > 22 and abs(x + w / 2) > 4 + 0 * w: 
                    m = 'card' if k < 4 else 't%d' % (k - 4 if k != 6 else 1); d = r.uniform(33, 41); b = prism(rect(x, 2, x + w - 3, d, 2 if m != 'card' else .6, 2), z + 11, z + 11 + h, m, 'z', ch=1.2 if m != 'card' else .5); add(xf(b, rot4('z', 180)) if s < 0 else b)
                    if m == 'card': q = box(x + w * .42, x + w * .42 + 5, 2, d + .3, z + 11, z + 11.3 + h, 'cutw'); add(xf(q, rot4('z', 180)) if s < 0 else q)
                    else: q = box(x + 5, x + w - 8, d - 1, d + 2, z + h - 1, z + 4 + h, 'gm', ch=.6); add(xf(q, rot4('z', 180)) if s < 0 else q)
                x += w + r.uniform(1, 5)
def gond():
    add(blk(-198, 198, -39, 39, 0, 14, 'gm', 3, 1.4)); add(box(-196, 196, -2, 2, 12, 108, 'cer2')); [add(blk(*sorted((s * 194, s * 199)), -39, 39, 0, 109, 'cer', 2, 1)) for s in (1, -1)]; add(box(-196, 196, -9, 9, 104, 109, 'gm', ch=1)); r = np.random.default_rng(12)
    for s in (1, -1):
        m4 = Matrix.Identity(4) if s > 0 else rot4('z', 180)
        for z, d in ((14, 38), (46, 32), (77, 26)):
            if z > 20: add(xf(box(-194, 194, 2, d, z - 2, z, 'cer2'), m4))
            add(xf(prism(rp([(d - 1, z - 4), (d + 1.4, z - 4), (d + 1.4, z + 1), (d - 1, z + 1)], .4, 1), -194, 194, 't1', 'x'), m4)); x = -190
            while x < 176: w = r.uniform(9, 18); n = int(r.integers(1, 4)); h = r.uniform(13, 25); m = 't%d' % r.integers(0, 6); q = r.uniform() < .3; [add(xf(lx([(z, w * .36), (z + h * .72, w * .36), (z + h * .84, w * .16), (z + h, w * .16)], m, (x + w / 2 + i * w, d - 7), 8) if q else box(x + i * w + .5, x + (i + 1) * w - .5, d - 13, d - 1.6, z, z + h, m, ch=.7), m4)) for i in range(n) if x + (i + 1) * w < 192]; x += w * n + 2
def cleg():
    add(blk(-60, 60, -60, 60, 0, 60, 'con', 6, 3)); add(blk(-44, 44, -44, 44, 58, 1000, 'gm', 4, 1)); F = 0
    for m in [rot4('z', 90 * k) for k in range(4)]:
        add(xf(blk(37, 58, 37, 58, 58, 1000, 'pt', 3, 1.6), m)); [add(xf(box(-38, 38, 48, 55, z - 5, z + 5, 'pt', ch=1.4), m)) for z in np.linspace(72, 990, 8)]; Z = np.linspace(72, 990, 8)
        for a, b in zip(Z[:-1], Z[1:]): add(xf(rod((-38, 50, a + 4), (38, 50, b - 4), 3.6, 'pt', 6, 0), m)); add(xf(rod((38, 47, a + 4), (-38, 47, b - 4), 3.6, 'pt', 6, 0), m))
        [add(xf(prism([(-60 + i * 24, 40), (-48 + i * 24, 40), (-40 + i * 24, 56), (-52 + i * 24, 56)], 59.4, 60.4, 't2', 'y'), m)) for i in range(5)]
    [add(box(x - 1.6, x + 1.6, 60, 64, 64, 1000, 'galv')) for x in (-20, 20)]; [add(rod((-20, 62, z), (20, 62, z), 1.3, 'galv', 5, 0)) for z in range(80, 1000, 34)]
def gird():
    add(prism(rp([(-44, 6), (44, 6), (44, 84), (-44, 84)], 3, 2), -100, 100, 'gm', 'x')); [add(prism(rp([(y0, z0), (y0 + 100, z0), (y0 + 100, z0 + 11), (y0, z0 + 11)], 2, 2), -100, 100, 'pt', 'x')) for y0, z0 in ((-50, 0), (-50, 79))]
    for s in (1, -1): [add(rod((a, s * 46, 10), (b, s * 46, 80), 3.8, 'pt', 6, 0)) for a, b in ((-94, -2), (94, 2))]; add(box(-4, 4, *sorted((s * 43, s * 49)), 8, 82, 'pt', ch=1)); add(box(-100, -96, *sorted((s * 43, s * 49)), 8, 82, 'pt')); add(box(96, 100, *sorted((s * 43, s * 49)), 8, 82, 'pt'))
    add(box(-100, 100, -5, 5, 90, 96, 'steel'))
def troll(): # 운반차 + 갈고리 (원점 = 보 밑면 높이)
    add(blk(-140, 140, -160, 160, 92, 112, 'gm', 6, 3)); add(bevel(blk(-116, 60, -140, 140, 110, 212, 'pt', 14, 4, 4), 1.2, 1, 40)); add(blk(-120, 64, -144, 144, 210, 222, 'gm', 14, 3, 3)); add(lathe([(-60, 34), (-58, 38), (58, 38), (60, 34)], 'steel', (0, 146), 'y', 24).data and xf(lathe([(-60, 34), (-58, 38), (58, 38), (60, 34)], 'steel', (0, 146), 'y', 24), Matrix.Translation((102, 0, 0)))); [add(xf(lathe([(s * 66 - 5, 44), (s * 66 + 5, 44)], 'gm', (0, 146), 'y', 20), Matrix.Translation((102, 0, 0)))) for s in (1, -1)]
    for k in range(4): m = rot4('z', 90 * k); 
    [add(prism(rect(-100, 140, 40, 196, 5, 3), *sorted((s * 138, s * 143)), 'glk', 'y')) for s in (1, -1)]; [glow(box(-100, 40, *sorted((s * 143, s * 144.6)), 130, 133, 'x'), 'l', 'glow_acc') for s in (1, -1)]; [add(rod((x, y, 100), (x, y, -398), 1.6, 'gm', 6, 0)) for x in (-30, 30) for y in (-12, 12)]
    add(bevel(blk(-80, 80, -30, 30, -430, -400, 'pt', 6, 3), 1, 1, 40)); [add(prism(rect(-84, -434, -60, -396, 3, 2) if s < 0 else rect(60, -434, 84, -396, 3, 2), -32, 32, 'gm', 'y', ch=1.6)) for s in (1, -1)]; [add(box(x - 5, x + 5, y - 5, y + 5, -448, -430, 'steel', ch=1)) for x in (-72, 72) for y in (-22, 22)]; [glow(box(x - 8, x + 8, *sorted((s * 30, s * 31)), -418, -412, 'x'), 'w', 'glow_amber') for x in (-40, 40) for s in (1, -1)]
def ceil(): add(prism(rp([(-15, 5), (-12, 12), (12, 12), (15, 5), (13, 2), (-13, 2)], 1.4, 2), -90, 90, 'cer2', 'x', ch=1.4, ch0=1.4)); glow(box(-86, 86, -11, 11, .8, 2.4, 'x', ch=.4), 'g', 'glow_white'); [add(box(x - 3, x + 3, -16, 16, 1, 12.6, 'gm', ch=1)) for x in (-78, 78)]
def conv(): # 2m 마디, 폭 1.2 높이 1.8m
    add(prism(rp([(-50, 8), (50, 8), (50, 126), (-50, 126)], 3, 2), -100, 100, 'gm', 'x')); [add(prism(rp([(y0, z0), (y0 + 12, z0), (y0 + 12, z0 + 26), (y0, z0 + 26)], 2, 2), -100, 100, 'pt', 'x')) for y0 in (-60, 48) for z0 in (120,)]; add(prism([(-48, 134), (48, 134), (40, 140), (-40, 140)], -100, 100, 'rub', 'x')); r = np.random.default_rng(3)
    for x in (-50, 50): [add(blk(x - 6, x + 6, y - 6, y + 6, 0, 122, 'pt', 2, 1)) for y in (-52, 52)]; [add(prism([(-52 * s, 10), (-44 * s, 10), (52 * s, 118), (44 * s, 118)], x - 2, x + 2, 'pt', 'x')) for s in (1, -1)]
    for i in range(26): x, y = -92 + (i % 9) * 23 + r.uniform(-5, 5), (-26, 0, 26)[i // 9] + r.uniform(-6, 6); q = r.uniform(9, 17); add(rock((x, y, 140 + q * .5), q, i))
    [add(xf(lathe([(-4, 7), (4, 7)], 'steel', (0, 0), 'y', 12), Matrix.Translation((x, s * 58, 133)))) for x in range(-84, 100, 42) for s in (1, -1)]; [glow(box(-60, 60, *sorted((s * 60, s * 61)), 126, 128.6, 'x'), 'l', 'glow_amber') for s in (1, -1)]
def rock(c, R, seed, m='stn', sc=(1, 1, .8)): # 각진 돌 하나
    r = np.random.default_rng(seed); g = (1 + 5 ** .5) / 2; V = np.array([(0, s, t * g) for s in (1, -1) for t in (1, -1)] + [(s, t * g, 0) for s in (1, -1) for t in (1, -1)] + [(t * g, 0, s) for s in (1, -1) for t in (1, -1)], float); V /= np.linalg.norm(V[0]); from scipy.spatial import ConvexHull; V = V * r.uniform(.78, 1.12, (12, 1)) * np.array(sc); H = ConvexHull(V); F = []
    for s, eq in zip(H.simplices, H.equations): a, b, d = V[s]; F.append(tuple(s) if np.dot(np.cross(b - a, d - a), eq[:3]) > 0 else tuple(s[::-1]))
    return mesh([tuple(Vector(c) + Vector(v) * R) for v in V], [tuple(int(i) for i in f) for f in F], m, 'rock')
def crush():
    add(blk(-296, 296, -296, 296, 0, 30, 'con', 6, 3)); B = blk(-230, 230, -230, 230, 28, 250, 'pt', 14, 4, 3); cut(B, *[xf(prism(rect(-150, 70, 150, 200, 8, 3), 214, 260, 'dark', 'y'), rot4('z', 90 * k)) for k in range(4)]); add(bevel(B, 2, 1, 40)); add(loft([[(x, y, z) for x, y in sq(s)] for z, s in ((248, 200), (262, 200), (380, 290), (394, 292), (394, 276), (300, 200))], 'gm', 'hop')); add(prism(rect(-262, -262, 262, 262, 8, 2), 330, 352, 'dark', 'z')); [add(rock((-190 + (i % 6) * 76 + (i * 37 % 23), -190 + (i // 6) * 76 + (i * 53 % 29), 356), 34 + i * 17 % 19, i)) for i in range(36)]
    for k in range(4):
        m = rot4('z', 90 * k); [add(xf(prism(rp([(228, z), (252, z - 6), (252, z + 4), (228, z + 14)], 1, 1), -140, 140, 'gm2', 'x'), m)) for z in range(84, 196, 22)]; [add(xf(blk(x - 12, x + 12, 268, 292, 28, 384, 'pt', 4, 2), m)) for x in (-276,)]; [add(xf(prism([(-200 + i * 50, 212), (-176 + i * 50, 212), (-160 + i * 50, 240), (-184 + i * 50, 240)], 230, 232, 't2' if i % 2 else 'gm', 'y'), m)) for i in range(8)]; glow(xf(box(-90, 90, 294, 296, 386, 390, 'x'), m), 'l', 'glow_amber')
    for s in (1, -1): add(xf(lathe([(-16, 60), (-16, 88), (-12, 94), (12, 94), (16, 88), (16, 60), (6, 56), (6, 20), (18, 18), (18, 1)], 'gm', (0, 0), 'x', 30), Matrix.Translation((s * 262, 0, 134)) @ rot4('z', 0 if s > 0 else 180))); [add(box(*sorted((s * 254, s * 266)), -6, 6, 60, 208, 'steel').data and xf(box(-5, 5, -7, 7, 18, 60, 'steel'), Matrix.Translation((s * 262, 0, 134)) @ rot4('x', a))) for a in range(0, 360, 60)]
def cnc():
    add(blk(-292, 292, -96, 96, 0, 16, 'gm', 5, 2)); B = blk(-286, 286, -94, 90, 14, 206, 'pt', 14, 4, 4); cut(B, prism(rect(-150, 74, 70, 184, 8, 3), 70, 120, 'dark', 'y'), prism(rect(120, 60, 262, 188, 8, 3), 84, 120, 'dark', 'y')); add(bevel(B, 1.4, 1, 40)); add(blk(-270, 270, -80, 76, 204, 214, 'gm', 12, 3)); add(prism(rect(-156, 68, 76, 190, 9, 3), 86, 94, 'gm', 'y', ch=1.4)); add(prism(rect(-146, 78, 66, 180, 5, 3), 92, 95.4, 'glk', 'y')); add(prism(rect(-42, 78, -38, 180, 0), 92, 97, 'gm', 'y')); [add(prism(rect(-42 + s * 14 - 2, 100, -42 + s * 14 + 6, 158, 1.6, 2), 95, 100, 'steel', 'y', ch=.8)) for s in (1, -1)]
    glow(box(-140, 60, 95.4, 96.2, 173, 176, 'x'), 'in', 'glow_white'); add(prism(rect(124, 64, 258, 184, 6, 3), 82, 88, 'gm2', 'y')); [add(xf(box(-60, 60, -.8, .8, -5, 5, 'gm'), Matrix.Translation((191, 90, 74 + k * 9)) @ rot4('x', -30))) for k in range(12)]; add(prism(rp([(86, 96), (118, 96), (118, 186), (86, 186)], 4, 3), 88, 104, 'gm', 'y', ch=2)); add(prism(rect(90, 140, 114, 180, 2, 2), 103, 105, 'glk', 'y')); glow(box(92, 112, 105, 105.6, 168, 171, 'x'), 'u', 'glow_acc'); glow(box(92, 104, 105, 105.6, 160, 162, 'x'), 'u', 'glow_trit'); [glow(box(93 + i * 7, 97 + i * 7, 104, 105, 128, 132, 'x', ch=.4), 'b', m) for i, m in enumerate(('glow_red', 'glow_trit', 'glow_amber'))]
    add(lx([(212, 6), (232, 6), (234, 4)], 'gm', (230, -20), 12)); [glow(lx([(214 + i * 6, 6.6), (219 + i * 6, 6.6)], 'x', (230, -20), 12, caps=False), 'tw', m) for i, m in enumerate(('glow_trit', 'glow_amber', 'glow_red'))]; ftext('F', 'FAB-6 MILLING CENTER', -40, 44, 13, 'ink', 'Orbitron'); [fvent('K', x, 60, x, 160, 4, d=2) for x in range(-240, 250, 26)]
def table(): add(prism(rect(-70, -45, 70, 45, 5, 3), 71, 76, 'wdn', 'z', ch=1, ch0=1)); add(prism(rect(-62, -37, 62, 37, 3, 2), 67, 71.4, 'gm', 'z')); [add(prism(rect(x - 2.8, y - 2.8, x + 2.8, y + 2.8, 1, 2), 0, 70, 'gm', 'z')) for x in (-60, 60) for y in (-35, 35)]; add(prism(rect(-14, -10, 14, 10, 1.4, 2), 76, 77, 'glk', 'z')); glow(prism(rect(-12, -8, 12, 8, .8, 1), 77, 77.1, 'x', 'z'), 's', 'glow_wd'); add(lx([(76, 3.4), (77, 4), (85, 4.4), (85.6, 4)], 'cer', (34, 14), 14))
def stool(): add(blk(-24, 24, -21, 21, 4, 34, 'wdn', 5, 1.4, 3)); add(blk(-21, 21, -18, 18, 0, 5, 'gm', 4, .8)); add(prism(rect(-25, -22.4, 25, 22.4, 7, 4), 33, 45, 'ptc', 'z', ch=3.4, ch0=2))
def ward():
    add(blk(-60, 60, -25, 22, 5, 180, 'cer', 2, 1)); add(box(-57, 57, -22, 18, 0, 6, 'gm')); [add(prism(rect(s * 29.6 - 28.4, 10, s * 29.6 + 28.4, 176, 1.4, 2), 21, 24.6, 'wdn', 'y', ch=.6)) for s in (1, -1)]; [add(prism(rect(s * 4 - 1.2, 72, s * 4 + 1.2, 118, .8, 1), 24.4, 27.4, 'gm', 'y', ch=.6)) for s in (1, -1)]; glow(box(-56, 56, 22, 23, 177, 178.4, 'x'), 'l', 'glow_white')
def bed(): # 2 x 1m, 베개 +x
    add(blk(-100, 100, -50, 50, 8, 24, 'wdn', 5, 1.6, 3)); add(blk(-90, 90, -42, 42, 0, 9, 'gm', 3, 1)); add(prism(rect(-97, -47, 97, 47, 7, 4), 23, 42, 'clw', 'z', ch=4)); G = []
    for x in np.linspace(-98.4, 44, 12): G.append([(x, y, z) for y, z in [(-49.4, 24), (-49.6, 36), (-46, 44.6), (-24, 46.4 + 1.1 * math.sin(x * .11)), (0, 46.8 + 1.0 * math.sin(x * .09 + 2)), (24, 46.4 + 1.1 * math.sin(x * .13 + 1)), (46, 44.6), (49.6, 36), (49.4, 24)]])
    add(shell(np.array(G), 1.6, 'ptc')); add(shell(np.array([[(x, y, z + d) for y, z in [(-50, 26), (-50.2, 37), (-46.4, 46), (-24, 48), (0, 48.4), (24, 48), (46.4, 46), (50.2, 37), (50, 26)]] for x, d in ((28, 0), (32, 1), (46, 1), (50, -.4))]), 1.6, 'clw')); add(loft([[(74 + 21 * k * math.cos(a) * (abs(math.cos(a)) ** -.45 if abs(math.cos(a)) > 1e-6 else 0), 40 * k * math.sin(a) * (abs(math.sin(a)) ** -.45 if abs(math.sin(a)) > 1e-6 else 0), z) for a in np.linspace(0, 2 * math.pi, 20, endpoint=False)] for z, k in ((42, .78), (46, .97), (51, 1), (56, .9), (59, .56))], 'clw', 'pil')); add(blk(99, 103, -50, 50, 10, 62, 'wdn', 1.6, 1.4))
def desk(): add(prism(rect(-50, -40, 50, 40, 4, 3), 70, 75, 'cutw', 'z', ch=1, ch0=1)); add(blk(-46, 46, -36, 30, 52, 71, 'cer2', 3, 1)); [add(prism(rp([(-38, 0), (38, 0), (38, 4), (6, 7), (6, 54), (-6, 54), (-6, 7), (-38, 4)], 1, 1), s * 44 - 2.4, s * 44 + 2.4, 'gm', 'x', ch=.8, ch0=.8)) for s in (1, -1)]; add(box(-44, 44, -4, -1, 12, 54, 'gm2')); add(prism(rect(-16, -12, 16, 10, 1.4, 2), 75, 76.4, 'gm', 'z')); glow(prism(rect(-14, -10, 14, 8, .6, 1), 76.4, 76.5, 'x', 'z'), 's', 'glow_wd')
def tyres(): [add(xf(lathe([(-11, 20), (-11, 31), (-7, 35), (7, 35), (11, 31), (11, 20), (8, 18.4), (-8, 18.4)], 'tyre', (0, 0), 'z', 26, closed=True) if False else lathe([(-11, 19), (-11, 31), (-7, 35), (7, 35), (11, 31), (11, 19)], 'tyre', (0, 0), 'z', 26), Matrix.Translation((dx, dy, 11 + i * 22)))) for i, (dx, dy) in enumerate(((0, 0), (3, 2), (-2, 3)))]; add(lx([(66.2, 18), (60, 17), (52, 1)], 'dark', (-2, 3), 20, caps=False))
def bags():
    for k, (x, y, s, a) in enumerate(((-26, 0, 1, 0), (25, 6, .86, 2))): G = [[(x + s * (R + 2.4 * math.sin(4 * t + z * .1 + a) + 1.5 * math.sin(7 * t + a)) * math.cos(t), y + s * (R * .92 + 2.0 * math.sin(5 * t + a)) * math.sin(t), z * s) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)] for z, R in ((0, 18), (3, 25), (16, 29), (32, 26), (44, 16), (50, 5.4), (54, 4.6), (62, 11))]; add(loft(G, 'bag', 'bag')); add(torus((x, y, 52 * s), 5.4 * s, 1, 't2', 'z', 12, 5))
def bin(): B = prism(rect(-26, -22, 26, 22, 6, 4), 4, 92, 'pt', 'z', ch=1.6); cut(B, prism(rect(-19, 70, 19, 84, 3, 2), 10, 40, 'dark', 'y')); add(B); add(blk(-23, 23, -19, 19, 0, 5, 'gm', 5, 1)); add(prism(rect(-27, -23, 27, 23, 7, 4), 91, 97, 'gm', 'z', ch=2)); ftext('F', 'RECYCLE', 0, 42, 6, 'ink', 'Orbitron'); glow(box(-12, 12, 22, 22.8, 62, 64, 'x', ch=.3), 'l', 'glow_trit')
def pile(): add(lx([(0, 18), (560, 18)], 'bark', (0, 0), 12)); add(lx([(556, 20), (558, 21), (592, 21), (598, 17), (600, 1)], 'gm', (0, 0), 16)); glow(lx([(576, 21.6), (580, 21.6)], 'x', (0, 0), 16, caps=False), 'l', 'glow_white'); [add(torus((0, 0, z), 18.6, 2.6, 'jute', 'z', 14, 6)) for z in (530, 535, 540)]
SPEC['bag'] = dict(col='#1c2025', c2='#171a1f', r=.34, m=0, wear=None, micro='satin', grime=('#08090a', .4), rub=1.3)
NOFLOOR.update(['gird', 'troll', 'ceil']); JOINT.update(ticket=[(0, -200), (0, 200)], gird=[(0, -100), (0, 100)], conv=[(0, -100), (0, 100)])
if __name__ == '__main__': run('civic', dict(kiosk=kiosk, ticket=ticket, stop=stop, fount=fount, lumb=lumb, holo=holo, rack=rack, gond=gond, cleg=cleg, gird=gird, troll=troll, ceil=ceil, conv=conv, crush=crush, cnc=cnc, table=table, stool=stool, ward=ward, bed=bed, desk=desk, tyres=tyres, bags=bags, bin=bin, pile=pile), acc='#5ad1ff', dens=dict(cleg=.6, crush=.6, pile=.5, rack=.8, gond=.9))
