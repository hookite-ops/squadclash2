# BL-1 팰컨 — 가벼운 볼트액션 저격총. 날씬한 앞덮개와 긴 총열, 오른쪽 수동 노리쇠, 뺨받침 개머리판, 전자 조준경
from tech import *
from sentinel import rifle_body
ACC = '#f472b6'; Z = 62
MAG = Mag(127, 12, 4, 4, 92, 37, 11.2)
def model():
    U, lo, W = rifle_body(172); cut(U, prism(rp([(0, 62), (0, 76), (8, 85), (82, 85), (90, 76), (90, 62)], 3, 4), 4, 40, 'dark', 'x'), box(-9.6, 40, -62, 4, 60, 85.6, 'dark', r=2)); cut(lo, box(-9, 40, -62, 90, 52, 70, 'dark')); add(U, lo, W)
    add(guard8(176, 438, 17.0, 34, 88, 'cer', rows=((64, 72, 5, 18, 6),), low='gm', lowz=48, z=Z, end=.84, nose=26, tc=14, bc=14)); add(prism(rp([(-13.4, 44), (-13.4, 78), (-7, 85), (7, 85), (13.4, 78), (13.4, 44), (7, 38), (-7, 38)], 2, 3), 169, 179, 'gm2', 'y')); add(smartrail(-58, 168, 96, zb=87)); add(sguard(43, 104, -1.6, 28)); add(tgrip(31))
    with Part('root', 'barrel'): add(gbarrel(439, 668, Z, 7.4, n=6)); add(lathe([(656, 7.6), (657, 9.4), (667, 9.4), (668, 8.4)], 'gm2', (0, Z), seg=32))
    with Part('root', 'muz'): add(birdcage(668.3, 700, Z, 4.6, 10.2, 6))
    with Part('root', 'stock'):
        add(buttstock(-78.6, -275, 85, 42, -31, 14.6, drop=9, hk=(.17, .62), wall=17, band=14)); add(prism(rp([(-84, 44), (-78, 44), (-78, 88), (-84, 85)], 1, 2), -14.2, 14.2, 'gm2', 'x', ch=1.4))
        c = hull([(-244, sec(11.4, 74, 91, .6, 8, .7, 4, 2)), (-238, sec(12.8, 73, 93.6, .6, 9, .7, 4, 2)), (-134, sec(12.8, 74, 94.6, .6, 9, .7, 4, 2)), (-124, sec(11.4, 75, 91, .6, 8, .7, 4, 2))], 'gm2', 0); add(c)
    with Part('root', 'optic'): add(digiscope(-50, 152, 120, 19.6, 96, legs=(8, 76)))
    with Part('bolt'):
        add(lathe([(-74, 7.4), (-72, 9.0), (112, 9.0), (113, 8)], 'steel', (0, 76), seg=32)); [add(lathe([(y, 8.6), (y + .01, 9.8), (y + 3, 9.8), (y + 3.01, 8.6)], 'gm2', (0, 76), seg=32)) for y in (90, 98)]; add(lathe([(-79, 5.4), (-78, 7.8), (-73, 8.6)], 'acc', (0, 76), seg=26)); glow(lathe([(18, 9.05), (18.2, 9.4), (76.8, 9.4), (77, 9.05)], 'x', (0, 76), 'y', 28, caps=False), 'core', 'glow_acc'); add(bolthandle(-41, 68, 18, 44, 17))
    with Part('case'): add(*battery((0, 91, 60), (0, 1, 0), 6.6, 48, 'steel', 'brass'))
    trig('acc')
    with Part('magrel'): add(rod((-17, 54, 24), (17, 54, 24), 3.6, 'gm2', 20, .9)); add(prism(rp([(94, 27), (100.4, 27), (101.4, 12), (97.6, 8), (94, 12)], 1.8, 3), -14.2, 14.2, 'gm2', 'x', ch=1.4))
    with Part('mag'): add(cellmag(MAG, plate=(20, 82), win=(28, 62), segs=3, shell='gm2')); add(*slug((0, 109, 9), (0, 1, .04), 6.0, 36))
def detail():
    m = MAG
    for sd_ in ('L', 'R'):
        s = Side(sd_); L = sd_ == 'L'; fgroove(s, [(-72, 45), (-40, 45), (-30, 36), (92, 36)], .9, .45, r=3); [fscrew(s, y, z, 2.0, 'hex', 'gm') for y, z in ((94, 38), (-66, 40), (164, 42), (164, 82))]; fhex(s, 108, 144, 9, 27, 2.0, .8, 'seam', .35, keep=lambda u, v: u < 124 + v); fflat(s, para(146, 149.4, 60, 78, 5), 'acc', -.3); fflat(s, para(152, 153.8, 60, 78, 5), 'acc', -.3); ftext(s, 'BL-1', 104 if L else 104, 72, 6.4, 'ink', 'Orbitron'); fgroove(s, [(188, 53.6), (408, 53.6)], .8, .42)
        if L: fgroove(s, [(-60, 64), (70, 64)], .9, .45)
    s = Side('L'); ftext(s, 'FALCON  LIGHT GAUSS', 92, 63.4, 2.7, 'ink', 'ChakraPetch', sp=1.2); grip_detail(); glowline(s, [(-64, 52), (96, 52)], 1.4)
    for q, l in ((-1, 14), (1, 11)): add(*lever(q, -2, 40, 15.8, 4.4, l, 8, 'gm2'))
    (px, pz), (nx, nz) = facet(19.45, 93, .54, 13, .5); add(*screen((px, -26, pz), (nx, 0, nz), (0, -1, 0), 26, 9.8))
    with Part('root', 'stock'):
        for sd_ in ('L', 'R'): s = Side(sd_); fscrew(s, -254, 66, 1.8, 'hex', 'gm')
    INFO['mount'] = {'muz': {'y0': .668, 'z': .062, 'r': .0076, 'end': .700}, 'bar': {'y0': .439, 'y1': .668, 'r': .0074}, 'opt': {'z': .096, 'y0': -.058, 'y1': .168}, 'grp': {'y': .3525, 'z': .034}, 'las': {'x': .0160, 'z': .058, 'y': .402}, 'stk': {'y0': -.275, 'y1': -.078, 'z0': -.033, 'z1': .085, 'w': .0292}}; INFO['fit'] = {'sight': [0, .051, .120], 'muzzle': [0, .700, .062]}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('falcon', ACC)
