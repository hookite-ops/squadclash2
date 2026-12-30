# AS-20 템페스트 — 자동 산탄총. 네모난 몸통 + 닫힌 앞덮개 + 원통 탄창 + 앞 손잡이의 익숙한 모양. 원통 옆 창이 남은 양을 알려 줌
from tech import *
ACC = '#fb923c'; Z = 62
def model():
    U = hull([(-78, S(17.4, 91)), (-48, S(20.0, 95)), (186, S(20.4, 95)), (192, S(19.4, 93.6))], 'cer', 0); trim(U, [(-79, 52), (-60, 56), (193, 56), (193, 99), (-79, 99)], r=0)
    cut(U, box(-45, -10, -38, 38, 59.8, 67, 'dark', r=2.6), port(28, 100, 61, 80, 6, 4), *slots(140, 176, 64, 80, 3, 7, 6, 1.8, 9)); add(U); add(box(-15.6, 15.6, 136, 180, 60, 84, 'gm2', ch=1)); glow(box(-15.9, 15.9, 138, 178, 71, 73.2, 'x'), 'core', 'glow_acc'); add(box(-13, 16.8, 30, 98, 62, 79, 'steel', ch=1.6))
    lo = prism(rp([(-78, 56.4), (-78, 38, 5), (-60, 30, 9), (-16, 30, 4), (0, 25), (60, 25), (96, 27), (104, 31), (186, 31, 4), (192, 38), (192, 56.4)], 0, 4), -17.0, 17.0, 'gm', 'x', ch=3.2); cut(lo, box(-13, 13, 108, 162, 0, 44, 'dark'), box(-9, 40, 28, 100, 52, 70, 'dark')); add(lo)
    add(guard8(196, 384, 20.2, 34, 94, 'cer', rows=((70, 78, 4, 14, 5), (52, 60, 4, 14, -5)), low='gm', lowz=47, z=Z, r=11)); add(prism(rp([(-15, 44), (-15, 82), (-8, 90), (8, 90), (15, 82), (15, 44), (8, 37), (-8, 37)], 2, 3), 189, 199, 'gm2', 'y')); add(smartrail(-58, 378, 98, 8.8, zb=88))
    with Part('root', 'muz'):
        o = lathe([(380, 13), (384, 14.4), (398, 14.4), (399, 13.2), (402, 13.2), (403, 14.4), (418, 14.4), (420, 12.8)], 'gm', (0, Z), 'y', 48); cut(o, lathe([(392, 9.4), (416, 9.4), (421, 11.4)], 'dark', (0, Z), 'y', 34), *[xf(prism(rect(404.6, -2.6, 414.4, 2.6, 1.6), 6, 24, 'dark', 'x'), Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-(45 * i) * D2R, 4, 'Y')) for i in range(8)]); add(o); glow(lathe([(392.1, 9.35), (392.2, .02)], 'x', (0, Z), 'y', 28, caps=False), 'core', 'glow_acc')
    with Part('root', 'fgrip'): add(vgrip(285, -38, 36, hw=12.4, d=26))
    add(sguard(43, 104, -1.6, 28)); add(tgrip(31))
    with Part('root', 'stock'): add(buttstock(-78.6, -240, 91, 40, -33, 16.0)); add(prism(rp([(-84, 42), (-78, 42), (-78, 89), (-84, 87)], 1, 2), -15.0, 15.0, 'gm2', 'x', ch=1.4))
    with Part('root', 'optic'): add(holosight(-24, 98, 117, w=16.4, h=25, L=52, ly=12))
    with Part('bolt'): add(knob(26, 63.4, 26.4)); add(box(-11, 6, 18, 90, 60.4, 66.4, 'gm2', ch=.8))
    trig('acc')
    with Part('magrel'): add(rod((-17.4, 54, 24), (17.4, 54, 24), 3.4, 'gm2', 20, .9)); add(prism(rp([(96, 25), (103, 25), (103, 12), (99, 8), (96, 12)], 1.8, 3), -13, 13, 'gm2', 'x', ch=1.4))
    with Part('mag'): add(drum(134, -28, 56, 22)); add(prism(rp([(106, 32), (106, 10), (162, 10), (162, 32)], 2, 3), -12, 12, 'gm', 'x', ch=1.4)); add(*battery((0, 112, 24.5), (0, 1, 0), 8.4, 46))
def detail():
    for sd_ in ('L', 'R'):
        s = Side(sd_); L = sd_ == 'L'; fgroove(s, [(-70, 46), (-48, 46), (-38, 38), (110, 38)], .9, .45, r=3); fgroove(s, [(-66, 74), (108, 74)] if L else [(-66, 74), (18, 74)], .9, .45, r=2); [fscrew(s, y, z, 2.0, 'hex', 'gm') for y, z in ((-62, 40), (92, 36), (-66, 82), (184, 42), (184, 85))]; ftext(s, 'AS-20', 60 if L else 106, 78.4 if L else 70, 6.0 if L else 5.4, 'ink', 'Orbitron'); fflat(s, para(120, 123.6, 60, 71, 3), 'acc', -.3) if L else None; fgroove(s, [(206, 65), (372, 65)], .8, .42)
    s = Side('L'); ftext(s, 'TEMPEST  AUTO SCATTER', 78, 66.4, 2.7, 'ink', 'ChakraPetch', sp=1.2); grip_detail(); glowline(s, [(-62, 52.4), (182, 52.4)], 1.4); glowline(Side('R'), [(-62, 52.4), (24, 52.4)], 1.4); vgrip_detail(285, -38, 36, 12.4, d=26, key=('root', 'fgrip'))
    for q, l in ((-1, 14), (1, 11)): add(*lever(q, -2, 40, 16.8, 4.4, l, 8, 'gm2'))
    (px, pz), (nx, nz) = facet(20.1, 95, .54, 13, .5); add(*screen((px, 66, pz), (nx, 0, nz), (0, -1, 0), 27, 10))
    with Part('root', 'stock'):
        for sd_ in ('L', 'R'): s = Side(sd_); fscrew(s, -218, 76, 1.8, 'hex', 'gm'); fgroove(s, [(-222, 62), (-140, 75), (-90, 75)], .9, .45, r=4)
    INFO['mount'] = {'muz': {'y0': .380, 'z': .062, 'r': .0100, 'end': .420}, 'opt': {'z': .098, 'y0': -.058, 'y1': .378}, 'las': {'y': .351, 'x': .0192, 'z': .065}, 'stk': {'y0': -.240, 'y1': -.0786, 'z0': -.034, 'z1': .091, 'w': .032}}; INFO['fit'] = {'sight': [0, .0126, .117], 'muzzle': [0, .420, .062]}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('tempest', ACC)
