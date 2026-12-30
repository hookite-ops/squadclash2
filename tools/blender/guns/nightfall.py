# AR-S 나이트폴 — 검은 소음 돌격소총. 비스듬한 면의 몸통과 앞덮개, 매끈한 소음기, 가는 빛줄기, 떠 있는 유리 조준창
from tech import *
ACC = '#34d399'; Z = 62
MAG = Mag(135, 14, 13, 18, 116, 35, 11.0)
def model():
    st = lambda hw, zb, zt, tw=.44, tc=22, bw=.54, bc=16: sec(hw, zb, zt, tw, tc, bw, bc, 1.8)
    B = hull([(-78, st(14.8, 31, 87, .48, 18, .6, 12)), (-42, st(19.0, 28, 93)), (184, st(19.2, 29, 93)), (190, st(18.2, 30, 91.6))], 'cerk', 0); cut(B, box(-5.6, 5.6, -84, -54, 80, 99, 'dark'), port(10, 74, 55, 69, 5, 3), prism(rect(-12.4, 112, 12.4, 154, 2), -10, 46, 'dark', 'z')); add(B); add(box(-15, 15, 0, 84, 50, 74, 'gm', ch=1))
    G = hull([(194, st(18.2, 31, 91.6)), (196, st(19.0, 30, 93)), (386, st(18.4, 32, 92)), (402, st(15.0, 37, 86, .46, 18, .56, 13))], 'cerk', 0); cut(G, hull([(190, st(15.4, 34, 89, .46, 20, .56, 14)), (386, st(14.8, 36, 88, .46, 20, .56, 14)), (404, st(11.6, 41, 82, .46, 17, .56, 12))], 'dark', 0), *slots(208, 384, 57, 65, 5, 14, 6, 2.0, 8)); add(G); add(accel(188, 398, Z, 8.8, 8, 4.2, mat='gm2', seg=16)); add(prism(rp([(-13.6, 42), (-13.6, 70), (-6.6, 86), (6.6, 86), (13.6, 70), (13.6, 42), (7, 34), (-7, 34)], 2, 3), 187, 197, 'gm2', 'y')); add(hull([(396, st(11.4, 42, 81, .46, 16, .56, 11)), (399, st(11.2, 42, 81, .46, 16, .56, 11))], 'gm2', 0))
    W = prism(rp([(104, 42), (106, 5, 4), (112, .4, 3), (154, 6, 4), (165, 15, 5), (180, 33, 8), (184, 42)], 0, 4), -16.4, 16.4, 'black', 'x', ch=3.2); cut(W, prism(rect(-12.4, 112, 12.4, 154, 2), -10, 60, 'dark', 'z')); add(W)
    add(smartrail(-56, 384, 97, 8.6, 'black', 86)); add(sguard(43, 104, -1.6, 32, mat='black')); add(tgrip(31, 'grip', 'black'))
    with Part('root', 'barrel'): add(gbarrel(401, 441, Z, 8.6, step=.3))
    with Part('root', 'sup'): add(supcan(441, 606, Z, 17.4, bands=(.13, .91), n=8)); add(lathe([(442.4, 17.6), (443.4, 18.2), (456, 18.2), (457, 17.6)], 'knurl', (0, Z), seg=52))
    with Part('root', 'stock'):
        add(prism(rp([(-92, 40), (-78, 33), (-78, 86), (-92, 80)], 2, 3), -13.6, 13.6, 'gm2', 'x', ch=2)); add(lathe([(-140, 9.6), (-138, 11.4), (-92, 11.4), (-90, 9)], 'steel', (0, 66), seg=30)); [add(lathe([(y, 11), (y + .01, 13), (y + 4.4, 13), (y + 4.41, 11)], 'black', (0, 66), seg=30)) for y in (-106, -98)]; add(buttstock(-112, -250, 90, 44, -8, 14.8, drop=2, mat='cerk', low='black', band=14, wall=17, hk=(.18, .58)))
    with Part('root', 'optic'): add(holosight(-32, 97, 119, w=16, h=25, L=52, ly=4))
    with Part('bolt'): add(prism(rp([(-17, -78.5), (-17, -71.5), (-12, -67), (12, -67), (17, -71.5), (17, -78.5), (12, -80.5), (-12, -80.5)], 1.8, 3), 81.8, 88.2, 'gm2', 'z', ch=1.6)); add(box(-4.6, 4.6, -68, -22, 82.4, 86.8, 'gm2', ch=.5)); add(box(8, 16.6, -14, 68, 56, 68, 'steel', ch=1.4)); glow(prism(para(20, 62, 61, 63.2, 1), 16.55, 16.85, 'x', 'x'), 'core', 'glow_acc')
    trig('acc')
    with Part('magrel'): add(rod((-17.8, 54, 24), (17.8, 54, 24), 3.6, 'gm2', 20, .9)); add(prism(rp([(98, 27), (104.4, 27), (105.4, 13), (101.6, 9), (98, 13)], 1.8, 3), -14.6, 14.6, 'gm2', 'x', ch=1.4))
    with Part('mag'): add(cellmag(MAG, plate=(26, 104), win=(38, 78), segs=4, shell='gm2')); add(*[q for i in (0, 1) for q in slug((-3.4 if i else 3.4, 119, 13.6 - i * 5), (0, 1, .04), 4.0, 30)])
def detail():
    m = MAG
    for sd_ in ('L', 'R'):
        s = Side(sd_); L = sd_ == 'L'; fgroove(s, [(-70, 61), (-44, 61), (-34, 67), (14, 67)] if L else [(-70, 61), (0, 61)], .9, .45, r=3); fgroove(s, [(-66, 40), (-42, 40), (-34, 47), (100, 47)], .9, .45, r=3); fgroove(s, [(204, 47), (380, 47)], .9, .45); [fscrew(s, y, z, 2.0, 'hex', 'gm') for y, z in ((-66, 52), (96, 38), (180, 52), (180, 66))]; fhex(s, 112, 150, 10, 28, 2.0, .8, 'seam', .35, keep=lambda u, v: u < 130 + v); fflat(s, para(156, 159, 50, 69, 5), 'acc', -.3); ftext(s, 'AR-S', 92 if L else 100, 64, 6.4, 'inkw', 'Orbitron')
    s = Side('L'); ftext(s, 'NIGHTFALL  SILENT', 72, 56.4, 2.6, 'inkw', 'ChakraPetch', sp=1.2); ftext(Side('L', ('root', 'sup')), 'PHASE  DAMPER', 490, 62, 3.4, 'inkw', 'ChakraPetch', sp=1.3); grip_detail(); glowline(s, [(-58, 53.4), (12, 53.4)], 1.2); glowline(Side('R'), [(-58, 53.4), (0, 53.4)], 1.2)
    for q, l in ((-1, 14), (1, 11)): add(*lever(q, -2, 40, 16.6, 4.4, l, 8, 'gm2'))
    a, b = np.array([-19.05, 71]), np.array([-8.4, 93]); p = a + (b - a) * .5; d = b - a; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); add(*screen((p[0], -22, p[1]), (n[0], 0, n[1]), (0, -1, 0), 27, 10.4))
    with Part('mag'):
        for sd_ in ('L', 'R'): s = Side(sd_); [fgroove(s, [(m.p(a_, -12)), (m.p(a_, 12))], 1.2, .5) for a_ in (88, 95, 102)]
    with Part('root', 'stock'):
        for sd_ in ('L', 'R'): s = Side(sd_); fscrew(s, -230, 74, 1.8, 'hex', 'gm')
    INFO['mount'] = {'muz': {'y0': .441, 'z': .062, 'r': .0085, 'end': .606}, 'bar': {'y0': .401, 'y1': .441, 'r': .0088}, 'opt': {'z': .097, 'y0': -.056, 'y1': .384}, 'grp': {'y': .3225, 'z': .032}, 'las': {'x': .0184, 'z': .061, 'y': .3725}, 'stk': {'y0': -.250, 'y1': -.078, 'z0': -.010, 'z1': .090, 'w': .0296}}; INFO['fit'] = {'sight': [0, .004, .119], 'muzzle': [0, .606, .062]}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('nightfall', ACC)
