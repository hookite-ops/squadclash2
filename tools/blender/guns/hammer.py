# PS-12 해머 — 펌프 산탄총. 총열 + 아래 탄창관 + 골이 진 펌프 + 권총손잡이 개머리판의 익숙한 모양. 방열 덮개 구멍 속 코일, 왼쪽 에너지 산탄 4발
from tech import *
ACC = '#fb923c'; Z = 69.8; ZT = 43
def model():
    U = hull([(-30, S(15.0, 82, 11)), (-12, S(18.0, 86)), (140, S(18.4, 86)), (145, S(17.4, 84.6, 12))], 'cer', 0); trim(U, [(-31, 46), (146, 46), (146, 95), (-31, 95)], r=0); cut(U, port(28, 98, 58, 76, 6, 6), *slots(112, 134, 58, 74, 2, 6, 5, 1.6, 9)); add(U); add(box(-14.4, 14.4, 108, 138, 54, 78, 'gm2', ch=1)); glow(box(-14.7, 14.7, 110, 136, 65, 67, 'x'), 'core', 'glow_acc')
    lo = prism(rp([(-30, 50), (-30, 40, 5), (-20, 31, 7), (0, 26), (60, 26), (104, 28), (140, 28, 5), (145, 34), (145, 50)], 0, 4), -16.6, 16.6, 'gm', 'x', ch=3); cut(lo, prism(rect(-9.6, 66, 9.6, 136, 4), 0, 34.5, 'dark', 'z'), box(-9, 40, 28, 98, 48, 70, 'dark')); add(lo); add(box(-12, 15.4, 32, 96, 59, 75, 'steel', ch=1.6))
    # ── 총열·방열 덮개·탄창관 ──
    with Part('root', 'barrel'):
        add(lathe([(143, 10.4), (560, 10.4), (561, 11.6), (573.4, 11.6), (574.2, 10.8), (574.2, 8.4), (556, 7.6)], 'steel', (0, Z), seg=40, caps=False)); glow(lathe([(557, 7.65), (557.1, .02)], 'x', (0, Z), 'y', 28, caps=False), 'core', 'glow_acc')
        k = lathe([(146, 13.6), (147, 14.8), (331, 14.8), (332, 13.6)], 'black', (0, Z), seg=48); C = []
        for f in (-62, -22, 22, 62):
            for i in range(6): C.append(xf(prism(stadium(158 + 28 * i, 0, 176 + 28 * i, 0, 3.2, 6), 6, 30, 'dark', 'x'), Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-(90 - f) * D2R, 4, 'Y')))
        cut(k, C); cut(k, lathe([(140, 12.4), (340, 12.4)], 'dark', (0, Z), 'y', 40)); add(k); add(accel(150, 330, Z, 10.8, 7, 5, mat='gm2', flange=False))
    add(lathe([(143, 9.6), (508, 9.6), (508.4, 11), (520, 11), (521.6, 9.6), (524, 6)], 'gm', (0, ZT), seg=36)); add(prism(rp([(-7, 32), (-13, 40), (-13, 70), (-8, 82), (8, 82), (13, 70), (13, 40), (7, 32)], 3, 4), 468, 482, 'gm2', 'y', ch=1.6)); glow(lathe([(512, 11.02), (512.4, 11.3), (515.6, 11.3), (516, 11.02)], 'x', (0, ZT), 'y', 36, caps=False), 'core', 'glow_acc')
    add(sguard(43, 104, -1.6, 29)); add(tgrip(31))
    with Part('pump'):
        for q in (-1, 1): add(box(*sorted((q * 9.4, q * 12.4)), 60, 216, 40.6, 46.4, 'steel', ch=.6))
        P = hull([(206, sec(18, 27, 60, .8, 5, .62, 9, 2.4)), (214, sec(20.2, 24.6, 63, .8, 6, .6, 11, 2.6)), (366, sec(20.2, 24.6, 63, .8, 6, .6, 11, 2.6)), (378, sec(17.4, 28, 60, .8, 5, .62, 9, 2.4))], 'grip', 0); cut(P, prism(rp([(-14.8, 80), (-14.8, 54), (-11.2, 33.4), (11.2, 33.4), (14.8, 54), (14.8, 80)], 3, 3), 190, 400, 'dark', 'y'), *[prism(rp([(232 + 15 * i, 20), (237 + 15 * i, 20), (241 + 15 * i, 52), (236 + 15 * i, 52)], 1.4, 2), *sorted((q * 18.6, q * 30)), 'grip', 'x') for i in range(9) for q in (-1, 1)]); add(P)
        for q in (-1, 1): add(prism(rp([(222, 54), (358, 54), (352, 60.4), (228, 60.4)], 1.5, 3), *sorted((q * 18, q * 21)), 'cer', 'x', ch=(1.2 if q > 0 else 0), ch0=(1.2 if q < 0 else 0)))
        add(lathe([(210, 10), (374, 10)], 'steel', (0, ZT), seg=24))
    # ── 에너지 산탄 걸이 ──
    add(prism(rp([(0, 47), (80, 47), (80, 66), (0, 66)], 3, 3), -22, -17, 'black', 'x', ch=1.2)); [add(*battery((-24.2, 9.6 + 20 * i, 40), (0, 0, 1), 8.2, 38)) for i in range(4)]; [add(prism(rp([(9.6 + 20 * i - 9.6, 51), (9.6 + 20 * i + 9.6, 51), (9.6 + 20 * i + 9.6, 62), (9.6 + 20 * i - 9.6, 62)], 2, 3), -28.6, -20, 'black', 'x', ch=2.4)) for i in range(4)]
    with Part('root', 'stock'): add(buttstock(-30.6, -251, 82, 38, -44, 15.0, drop=5, mat='cer')); add(prism(rp([(-36, 38), (-30, 38), (-30, 80), (-36, 79)], 1, 2), -14.2, 14.2, 'gm2', 'x', ch=1.4))
    add(smartrail(-16, 136, 90, 8.2, zb=80))
    with Part('root', 'ironr'): add(ringr(2, 90, 118))
    with Part('root', 'irons'): add(ringf(548, 80.6, 118, w=4.6))
    trig('acc')
    with Part('magrel'): add(rod((-16.6, 54, 24), (16.6, 54, 24), 3.4, 'gm2', 20, .9))
    with Part('shell', 'held_shell'): add(*battery((0, 0, 0), (0, 1, 0), 9.8, 66))
def detail():
    for sd_ in ('L', 'R'):
        s = Side(sd_); L = sd_ == 'L'; fgroove(s, [(-24, 72), (100, 72)] if L else [(-24, 55), (18, 55)], .9, .45, r=2); [fscrew(s, y, z, 2.0, 'hex', 'gm') for y, z in ((-20, 40), (112, 38), (138, 40))]; fflat(s, para(-22, -19.4, 58, 70, 3), 'acc', -.3)
        ftext(s, 'PS-12', 108 if L else 8, 51 if L else 66, 5.2, 'ink', 'Orbitron')
    s = Side('L'); ftext(s, 'HAMMER  IMPULSE 12', 118, 40.6, 2.6, 'inkw', 'ChakraPetch', sp=1.2); grip_detail(); glowline(s, [(-22, 45), (94, 45)], 1.3); glowline(Side('R'), [(-22, 45), (94, 45)], 1.3)
    (px, pz), (nx, nz) = facet(18.0, 86, .54, 13, .5); add(*screen((px, 34, pz), (nx, 0, nz), (0, -1, 0), 25, 9.6))
    with Part('root', 'stock'):
        for sd_ in ('L', 'R'): s = Side(sd_); fscrew(s, -228, 66, 1.8, 'hex', 'gm'); fgroove(s, [(-232, 52), (-120, 66), (-44, 66)], .9, .45, r=4)
    INFO['mount'] = {'sight': {'r': [.002, .118], 'f': [.548, .1171], 'e': .08}, 'muz': {'y0': .5742, 'z': .0698, 'r': .0108, 'end': .5742}, 'bar': {'y0': .146, 'y1': .5742, 'r': .0116}, 'opt': {'z': .090, 'y0': -.016, 'y1': .136}, 'stk': {'y0': -.251, 'y1': -.0306, 'z0': -.045, 'z1': .082, 'w': .030}, 'las': {'y': .44, 'x': .0098, 'z': .043}}; INFO['fit'] = {'sight': [0, .548, .1171], 'muzzle': [0, .5742, .0698], 'sk': 'front_trit'}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('hammer', ACC)
