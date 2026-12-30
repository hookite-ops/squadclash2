# 야적장 묶음: 컨테이너 조각(문 있는 끝 cend · 막힌 끝 cbak · 가운데 cmid) · 화물 상자 crate · 약품통 drum · 콘크리트 방벽(barm, bare) · 난간판 panel · 말뚝 bollard · 팔레트 pallet · 고깔 cone
from base import *
paint('ptd', 'pt', '#aeb3ba', '#a7acb3', r=.42)
def corr(y0, y1, s, z0=13, z1=250, p=25, d=3.6, out=123.6, off=0): # 옆면 골판 (s = 1 오른쪽)
    P = []; y = math.floor((y0 - off) / p) * p + off
    while y < y1 + p: P += [(y, out), (y + 9, out), (y + 12.5, out - d), (y + 21.5, out - d)]; y += p
    L = []; Q = np.array(P)
    for i in range(len(Q) - 1):
        (a, xa), (b, xb) = Q[i], Q[i + 1]
        if b <= y0 or a >= y1: continue
        for t in (max(a, y0), min(b, y1)): x = xa + (xb - xa) * (t - a) / (b - a); q = (float(x), float(t)); (L.append(q) if not L or abs(L[-1][1] - q[1]) > .01 else None)
    pts = L + [(112, L[-1][1]), (112, L[0][1])]; return prism([(s * x, y) for x, y in pts][::s], z0, z1, 'pt', 'z')
def roofc(y0, y1, p=50): # 지붕: 얕은 골
    P = [(y0, 250), (y0, 256.4)]; y = y0 + p / 2
    while y < y1: P += [(y - 12, 256.4), (y - 9, 254.6), (y + 9, 254.6), (y + 12, 256.4)]; y += p
    return prism((P + [(y1, 256.4), (y1, 250)])[::-1], -116, 116, 'pt', 'x')
def cbody(y0, y1):
    for s in (1, -1): add(corr(y0, y1, s)); add(box(*sorted((s * 113, s * 125)), y0, y1, 0, 14, 'pt', ch=0)); add(box(*sorted((s * 113, s * 125)), y0, y1, 249, 259.4, 'pt', ch=0))
    add(roofc(y0, y1)); add(box(-114, 114, y0, y1, 5, 16, 'gm'))
def frame(): # 끝틀: 기둥·모서리쇠
    for s in (1, -1):
        add(prism(rp([(s * 109, 86), (s * 125, 86), (s * 125, 99.4), (s * 109, 99.4)][::s], 2, 2), 0, 260, 'gm2', 'z'))
        for z in (0, 248): c = prism(rp([(s * 106, 79), (s * 125.8, 79), (s * 125.8, 100), (s * 106, 100)][::s], 1.6, 2), z, z + 12, 'gm', 'z', ch=1); cut(c, prism(rp([(s * 111, z + 3), (s * 120, z + 3), (s * 120, z + 9), (s * 111, z + 9)][::s], 2.6, 3), 94, 110, 'dark', 'y'), prism(rp([(84.5, z + 3), (94, z + 3), (94, z + 9), (84.5, z + 9)], 2.6, 3), s * 119, s * 130, 'dark', 'x')); add(c)
    add(box(-110, 110, 86, 99, 0, 13, 'pt', ch=1.4)); add(box(-110, 110, 86, 99, 247, 259.4, 'pt', ch=1.4))
def cmid(): cbody(-100, 100)
def cend(): # 문이 있는 끝 (앞 +y)
    cbody(0, 88); frame(); add(box(-110, 110, 80, 90, 10, 250, 'gm'))
    for s in (1, -1):
        D = prism(rp([(s * 1.2, 15), (s * 107, 15), (s * 107, 245), (s * 1.2, 245)][::s], 2, 2), 88, 94.6, 'pt', 'y', ch=1.2); cut(D, *[prism(rp([(s * 10, z), (s * 98, z), (s * 98, z + 62), (s * 10, z + 62)][::s], 6, 3), 92.4, 100, 'pt', 'y') for z in (24, 99, 174)]); add(bevel(D, .8, 1, 40)); add(box(*sorted((s * .8, s * 2.4)), 90, 95.4, 16, 244, 'rub'))
        for x in (24, 84):
            add(rod((s * x, 98.2, 8), (s * x, 98.2, 252), 1.7, 'galv', 10)); [add(prism(rp([(s * x - 5, z - 4), (s * x + 5, z - 4), (s * x + 5, z + 4), (s * x - 5, z + 4)], 1.4, 2), 93, 100.6, 'gm2', 'y', ch=.8)) for z in (18, 92, 168, 242)]
        add(prism(rp([(s * 26, 116), (s * 62, 112), (s * 62, 117), (s * 26, 121)][::s], 1.4, 2), 99, 101.4, 'galv', 'y', ch=.6)); add(box(*sorted((s * 54, s * 66)), 93, 100, 108, 122, 'gm2', ch=1.4)); [add(box(*sorted((s * 104, s * 110)), 92, 98, z, z + 12, 'gm', ch=1)) for z in (34, 122, 212)]
    K = 'F'; ftext(K, 'SQUAD 06', 54, 206, 13, 'ink', 'Orbitron'); ftext(K, 'SQLU 470612 8', 54, 187, 7, 'ink', 'ChakraPetch'); [ftext(K, t, 54, z, 3.8, 'ink', 'ChakraPetch') for t, z in (('MAX GROSS  30,480 KG', 160), ('TARE  2,180 KG', 152), ('CU CAP  67.7 M3', 144))]; ftext(K, '45G1', -54, 206, 13, 'ink', 'Orbitron'); [fflat(K, para(-88 + i * 12, -82 + i * 12, 30, 40, 5), 'ink') for i in range(6)]
    glow(box(-30, 30, 98.6, 99.8, 251.6, 254.6, 'x', ch=.4), 'st', 'glow_acc')
def cbak(): # 막힌 끝
    cbody(0, 88); frame(); P = []; x = -109
    while x < 109: P += [(x, 96), (x + 9, 96), (x + 12.5, 92.4), (x + 21.7, 92.4)]; x += 25.2
    P = [q for q in P if q[0] < 109]; add(prism([(-109, 84)] + [(109, 84), (109, P[-1][1])] + P[::-1], 12, 248, 'pt', 'z')); add(prism(rp([(-44, 150), (44, 150), (44, 206), (-44, 206)], 5, 3), 90, 96.8, 'pt', 'y', ch=.8)); ftext('F', 'SQUAD 06', 0, 186, 11, 'ink', 'Orbitron'); ftext('F', 'SQLU 470612 8', 0, 166, 7, 'ink', 'ChakraPetch')
def crate(): # 화물 상자 2 x 2 x 1.3m: 짙은 뼈대에 색 판
    B = box(-93, 93, -93, 93, 6, 122, 'pt', ch=0); add(B); R4 = [rot4('z', a) for a in (0, 90, 180, 270)]
    for i, m in enumerate(R4):
        p = prism(rp([(74, 74, 0), (100, 74, 3), (100, 90, 10), (90, 100, 10), (74, 100, 3)], 0, 3), 0, 130, 'gm', 'z', ch=1.6); add(xf(p, m)); add(xf(box(-78, 78, 88, 98, 0, 14, 'gm', ch=2), m)); add(xf(box(-78, 78, 88, 98, 115, 129, 'gm', ch=2), m)); add(xf(box(-40, 40, 96, 99.5, 0, 9, 'poly', ch=1.4), m))
        q = prism(rp([(-74, 18), (74, 18), (74, 111), (-74, 111)], 8, 3), 90, 95.4, 'pt', 'y', ch=1.4); cut(q, prism(rp([(-60, 30), (60, 30), (60, 99), (-60, 99)], 10, 4), 94, 99, 'pt', 'y')); add(xf(bevel(q, 1, 1, 40), m)); [add(xf(box(-52, 52, 92.6, 95.6, z, z + 5, 'pt', ch=1.6), m)) for z in (38, 86)]
        h = prism(rp([(-17, 104), (17, 104), (17, 124), (-17, 124)], 3, 2), 94, 101, 'gm2', 'y', ch=1.6); cut(h, prism(rp([(-11, 108), (11, 108), (11, 116), (-11, 116)], 2.4, 2), 97.6, 110, 'dark', 'y')); add(xf(h, m)); glow(xf(box(-8, 8, 100.6, 101.8, 118.6, 120.8, 'x', ch=.4), m), 'lk', 'glow_acc')
    add(prism(rp([(-88, -88), (88, -88), (88, 88), (-88, 88)], 6, 3), 118, 127, 'pt', 'z', ch=1.6)); [add(prism(rp([(s * 40 - 26, -76), (s * 40 + 26, -76), (s * 40 + 26, 76), (s * 40 - 26, 76)], 6, 3), 124, 129.6, 'gm', 'z', ch=1.6)) for s in (1, -1)]; T = Side('T'); [[fgroove(T, [(-68, s * 40 + d), (68, s * 40 + d)], 2.4, 1.4) for d in (-12, 0, 12)] for s in (1, -1)]
    for k in 'FKRL': ftext(k, 'SQUAD CARGO', 0 if k in 'FK' else 0, 72, 12, 'ink', 'Orbitron'); ftext(k, 'HANDLE WITH CARE   LOT 06', 0, 56, 5, 'ink', 'ChakraPetch'); [fflat(k, para(-66 + i * 9, -61.6 + i * 9, 103, 109, 3), 'inky') for i in range(4)]
def drum(): # 약품통 0.8 x 1.1m
    add(lathe([(0, 36), (1.6, 38.6), (5, 39.4), (9, 37.4), (34, 37.4), (36, 39.6), (40, 39.6), (42, 37.4), (68, 37.4), (70, 39.6), (74, 39.6), (76, 37.4), (99, 37.4), (103, 39.4), (108.4, 39.4), (110, 38), (110, 35.4), (105, 34.8), (104.4, 33.4)], 'pt', (0, 0), 'z', 36))
    add(prism(rp([(-9, -9), (9, -9), (9, 9), (-9, 9)], 9, 5), 103, 108, 'gm2', 'z', ch=1.4)); add(xf(lathe([(104, 4.6), (107.6, 4.6), (108.4, 3.6)], 'gm', (0, 0), 'z', 16), Matrix.Translation((21, 8, 0)))); add(sweep([(-22, -14, 104), (-22, -14, 108), (-22, 14, 108), (-22, 14, 104)], circ(0, 0, 1.4, 8), 'galv')); T = Side('T'); fgroove(T, circ(0, 0, 27, 40), 1.4, 1, closed=True)
    for a in (0, 180):
        n = rot4('z', a) @ Vector((0, 1, 0)); u = rot4('z', a) @ Vector((-1, 0, 0)); d = Side((tuple(n), tuple(u), (0, 0, 1))); fplate(d, rp([(-15, 45), (15, 45), (15, 65), (-15, 65)], 2.4, 3), .3, .3, 'cer', step=3); fflat(d, [(-10, 48.5), (-1, 48.5), (-5.5, 57)], 'ink', .2) ; ftext(d, 'CHEM', 6.6, 59, 3.6, 'ink', 'Orbitron'); ftext(d, 'UN 1993', 6.4, 53.6, 2, 'ink', 'ChakraPetch'); ftext(d, 'X-06', 6.2, 49.4, 2.4, 'ink', 'ChakraPetch')
        d2 = Side((tuple(u), tuple(-n), (0, 0, 1))); glowline(d2, [(0, 82), (0, 96)], 2, 'lv', 'glow_acc' if a else 'glow_trit', d=1, lift=.2)
JP = [(-30, 0, 1), (30, 0, 1), (30, 11, 3), (17, 38, 12), (11.6, 114, 5), (10, 120, 2), (-10, 120, 2), (-11.6, 114, 5), (-17, 38, 12), (-30, 11, 3)] # 방벽 단면
def barb(y0, y1): return prism(rp(JP, 0, 3), y0, y1, 'con', 'y')
def barm(): # 1m 가운데
    B = barb(-50, 50); cut(B, prism(rp([(-22, -2), (22, -2), (18, 9), (-18, 9)], 4, 3), -60, 60, 'con', 'x')); add(B); [add(prism(rp([(-50, 78), (50, 78), (50, 100), (-50, 100)], 0, 1), s * 11.4, s * 14.6, 'cer', 'x')) for s in (1, -1)]
    for k in 'RL': d = Side(k); [fflat(d, [(y, 79), (y + 12.5, 79), (y + 25, 99), (y + 12.5, 99)], 'ink') for y in (-50, -25, 0, 25)]
    for s in (1, -1): pass
def bare(): # 0.5m 끝 (앞 +y)
    B = barb(0, 50); isect(B, prism(rp([(-40, -5, 0), (40, -5, 0), (40, 30, 0), (26, 50, 8), (-26, 50, 8), (-40, 30, 0)], 0, 3), -5, 130, 'con', 'z')); setmat(B, 'con'); add(bevel(B, 1.2, 2, 40)); [add(prism(rp([(0, 78), (34, 78), (34, 100), (0, 100)], 0, 1), s * 11.4, s * 14.6, 'cer', 'x', ch=0)) for s in (1, -1)]; add(prism(rp([(-9, 60), (9, 60), (7, 106), (-7, 106)], 3, 3), 44, 50.6, 'gm', 'y', ch=1.4)); glow(prism(rp([(-3, 68), (3, 68), (2.4, 99), (-2.4, 99)], 2, 3), 50, 51.6, 'x', 'y'), 'en', 'glow_amber')
    for k in 'RL': d = Side(k); [fflat(d, [(y, 79), (y + 12.5, 79), (min(34, y + 25), 99) if y + 25 <= 34 else (34, 99), (y + 12.5, 99)] if y + 12.5 < 34 else [(y, 79), (34, 79), (34, 95)], 'ink') for y in (0,)]; fscrew(d, 42, 26, 3, 'hex', 'galv')
def panel(): # 난간·가림판 1.5m x 1m (늘려 씀)
    for y in (-72.5, 72.5): add(prism(rp([(-5, y - 2.5), (5, y - 2.5), (5, y + 2.5), (-5, y + 2.5)], 1, 2), 0, 97, 'gm2', 'z'))
    add(box(-3, 3, -75, 75, 6, 11, 'gm2', ch=0)); add(prism(rp([(-6, 94, 1), (6, 94, 1), (6, 98, 2.4), (3, 100, 2.4), (-3, 100, 2.4), (-6, 98, 2.4)], 0, 2), -75, 75, 'gm2', 'y')); P = prism(rp([(-70, 10), (70, 10), (70, 95), (-70, 95)], 0, 1), -2, 2, 'pt', 'x'); cut(P, *[prism(rp([(y, 22), (y + 60, 22), (y + 60, 84), (y, 84)], 5, 3), s * 1, s * 5, 'pt', 'x') for s in (1, -1) for y in (-65, 5)]); add(P)
    for k in 'RL': d = Side(k); [[fvent(d, y0 + 10, z, y0 + 50, z, 2.2, d=.5) for z in (34, 44, 54, 64, 74)] for y0 in (-65, 5)]; glowline(d, [(-66, 96.8), (66, 96.8)], 1, 'tl', d=.5, lift=.2, chan=False, step=60)
def bollard(): # 0.5 x 0.7m
    add(lathe([(0, 25), (4, 25), (5.6, 23), (5.6, 19), (9, 16.4), (44, 15), (47, 17), (49, 22), (58, 22), (64, 18), (68, 9), (69, 1)], 'gm', (0, 0), 'z', 28)); glow(lathe([(46.4, 17.4), (47.6, 18.4), (48.8, 18.2)], 'x', (0, 0), 'z', 28, caps=False), 'rg', 'glow_amber'); [add(xf(lathe([(4, 2.4), (6.6, 2.4), (7.2, 1.6)], 'steel', (0, 0), 'z', 6), Matrix.Rotation(a * D2R, 4, 'Z') @ Matrix.Translation((21.6, 0, 0)))) for a in range(30, 390, 60)]
def pallet(): # 1.2 x 1.0 x 0.14
    [add(box(x - 5, x + 5, -50, 50, 3, 11, 'polyg', ch=.8)) for x in (-54, 0, 54)]; [add(box(-60, 60, y - 6, y + 6, 11, 14, 'polyg', ch=.8)) for y in (-44, -29, -14.5, 0, 14.5, 29, 44)]; [add(box(-60, 60, y - 6, y + 6, 0, 3, 'polyg', ch=.6)) for y in (-44, 0, 44)]
def cone(): # 0.4 x 0.6
    add(prism(rp([(-20, -20), (20, -20), (20, 20), (-20, 20)], 5, 3), 0, 3, 'rub', 'z', ch=1)); add(lathe([(3, 14), (56, 3.4), (58, 2.4)], 'pt', (0, 0), 'z', 20)); T = lathe([(25, 9.9), (25, 10.3), (37, 7.9), (37, 7.4)], 'cer', (0, 0), 'z', 20); add(T); glow(lathe([(57.4, 2.5), (60, 2.2), (61, 1)], 'x', (0, 0), 'z', 12), 'tp', 'glow_amber')
JOINT.update(cmid=[(1, -100), (1, 100)], cend=[(1, 0)], cbak=[(1, 0)], barm=[(1, -50), (1, 50)], bare=[(1, 0)])
if __name__ == '__main__': run('yard', {k: globals()[k] for k in ('cend', 'cbak', 'cmid', 'crate', 'drum', 'barm', 'bare', 'panel', 'bollard', 'pallet', 'cone')}, '#38bdf8', 2048, 1024, dens={'crate': 1.25, 'drum': 1.6, 'barm': 1.1, 'bare': 1.1, 'panel': 1.1, 'bollard': 1.3, 'pallet': .9, 'cone': 1.4, 'cmid': .8})
