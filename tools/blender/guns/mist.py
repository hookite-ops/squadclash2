# MK-V 미스트 — 검은 스텔스 기관단총. 각진 한 몸 껍질 + 굵은 벌집 격자 소음기 + 내장 홀로그램 조준창
from tech import *
ACC = '#a78bfa'; Z = 60.1
MAG = Mag(121, 16, -4.6, -4.6, 122, 28, 11.0, 10)
def model():
    st = lambda hw, zb, zt, tw=.46, tc=20, bw=.62, bc=14: sec(hw, zb, zt, tw, tc, bw, bc, 2.0)
    B = hull([(-78, st(13.6, 33, 82, .5, 14, .7, 9)), (-46, st(17.2, 28.4, 91)), (112, st(17.4, 28.4, 91)), (140, st(15.4, 33, 86, .5, 17, .66, 11))], 'cerk', 0)
    cut(B, box(-40, -9, -64, 10, 52, 59, 'dark', r=2.4), *[slot3(q, 62 + 11 * i, 67 + 11 * i, 52, 74, 8, 1.6, 9) for i in range(4) for q in (-1, 1)], box(-5.6, 5.6, 142, 143, 0, 1)); add(B); add(box(-10, 10, 58, 110, 50, 76, 'gm2', ch=1.5)); glow(box(-10.3, 10.3, 60, 108, 61.6, 63.6, 'x'), 'core', 'glow_acc')
    W = prism(rp([(98, 40), (99, 12, 4), (105, 8, 3), (138, 8, 3), (144, 14, 5), (152, 36, 6), (152, 44)], 0, 4), -15.6, 15.6, 'black', 'x', ch=3); cut(W, prism(rect(-12.4, 105, 12.4, 137, 2), -6, 40, 'dark', 'z')); add(W)
    add(smartrail(-54, 128, 94, 8.6, 'black', 84)); 
    with Part('root', 'sup'): add(supcan(147, 336, Z, 21.4, bands=(.10, .92), n=8, ring='black')); add(lathe([(138, 13), (140, 17), (146.4, 17), (148, 19)], 'gm2', (0, Z), seg=40)); add(lathe([(149, 21.6), (150, 22.2), (160, 22.2), (161, 21.6)], 'knurl', (0, Z), seg=56))
    add(sguard(43, 101, -1.6, 32, mat='black')); add(tgrip(31, 'grip', 'black'))
    with Part('root', 'stock'):
        add(prism(rp([(-90, 40), (-76, 34), (-76, 82), (-90, 78)], 2, 3), -13, 13, 'gm2', 'x', ch=2)); add(lathe([(-134, 9), (-132, 11), (-88, 11), (-86, 9)], 'steel', (0, 62), seg=30)); [add(lathe([(y, 10.6), (y + .01, 12.6), (y + 5, 12.6), (y + 5.01, 10.6)], 'black', (0, 62), seg=30)) for y in (-120, -110, -100)]
        add(buttstock(-128, -247, 88, 40, -4, 14.4, drop=2, mat='cerk', low='black', band=13, wall=16, hk=(.18, .62)))
    with Part('root', 'optic'): add(holosight(-4, 94, 113, w=15.4, h=24, L=50, ly=32))
    with Part('bolt'): add(knob(-28, 55.4, 22.6)); add(box(-10, 6, -34, 58, 52.6, 58.4, 'gm2', ch=.8))
    trig('acc')
    with Part('magrel'): add(rod((-15.4, 54, 24), (15.4, 54, 24), 3.4, 'gm2', 20, .9)); add(prism(rp([(94, 27), (101, 27), (102, 14), (98, 11), (94, 15)], 1.8, 3), -14, 14, 'gm2', 'x', ch=1.4))
    with Part('mag'): add(cellmag(MAG, plate=(14, 108), win=(24, 100), segs=8, shell='cerk', ww=5.8)); add(*[q for i in (0, 1) for q in slug((-3 if i else 3, 108, 14 - i * 4.8), (0, 1, 0), 3.8, 26)])
def detail():
    m = MAG
    for sd_ in ('L', 'R'):
        s = Side(sd_); L = sd_ == 'L'; fgroove(s, [(-70, 66), (-52, 66), (-40, 72), (52, 72), (60, 66)], .9, .45, r=3); fgroove(s, [(-66, 43), (-44, 43), (-34, 37), (90, 37)], .9, .45, r=3); [fscrew(s, y, z, 1.9, 'hex', 'gm') for y, z in ((-66, 55), (124, 62), (92, 32))]; ftext(s, 'MK-V', 28 if L else 6, 64, 6.0, 'inkw', 'Orbitron'); fhex(s, 108, 142, 14, 30, 1.9, .8, 'seam', .35); fflat(s, para(112, 114.6, 50, 70, 6), 'acc', -.3)
    s = Side('L'); ftext(s, 'MIST  LOW-OBSERVABLE', 30, 41.5, 2.5, 'inkw', 'ChakraPetch', sp=1.2); grip_detail(); glowline(s, [(-60, 48.5), (50, 48.5)], 1.2); glowline(Side('R'), [(-60, 48.5), (50, 48.5)], 1.2)
    for q, l in ((-1, 14), (1, 11)): add(*lever(q, -2, 40, 15.8, 4.2, l, 8, 'gm2'))
    a, b = np.array([-17.3, 71]), np.array([-7.95, 91]); p = a + (b - a) * .42; d = b - a; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); add(*screen((p[0], -30, p[1]), (n[0], 0, n[1]), (0, -1, 0), 25, 9.6))
    INFO['mount'] = {'muz': {'y0': .1405, 'z': .0601, 'r': .009, 'end': .336}, 'opt': {'y0': -.054, 'y1': .128}, 'las': {'x': .0165, 'z': .08, 'y': .112}, 'stk': {'y0': -.247, 'y1': -.076, 'z0': -.004, 'z1': .091, 'w': .0308}}; INFO['fit'] = {'sight': [0, .0326, .113], 'muzzle': [0, .336, .0601]}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('mist', ACC)
