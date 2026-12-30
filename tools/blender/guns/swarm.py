# VX-M 스웜 — 연사 권총. 긴 슬라이드 앞쪽 구멍으로 코일이 보이고, 총구 보정기와 긴 탄창이 달린 익숙한 기관권총 모양
from tech import *
ACC = '#a78bfa'
MAG = Mag(21.5, 30, -10.6, -10.6, 152, 29, 9.6, 12)
sl_ = lambda hw, zt, tc=8, tw=.62, zb=38: sec(hw, zb, zt, tw, tc, r=1.8)
def model():
    INFO['hip'] = PHIP
    with Part('slide'):
        U = hull([(-36, sl_(11.6, 75.6)), (-30, sl_(12.5, 78.2)), (195, sl_(12.5, 78.2)), (196.4, sl_(11.8, 77.4))], 'cer', 0); trim(U, [(-36, 48), (197, 48), (197, 90), (-36, 90)], r=0)
        cut(U, box(-6.6, 30, 40, 84, 60.5, 95, 'dark', r=2, ax='x'), *slots(104, 188, 57, 70, 4, 7, 5, 2, 6), *[prism(rect(-5.2, 106 + 22.8 * i, 5.2, 120 + 22.8 * i, 2), 68, 95, 'dark', 'z') for i in range(4)]); cut(U, box(-9.2, 9.2, 98, 192, 40, 74, 'dark')); add(U); add(box(-8.6, 8.6, 32, 94, 52, 76.2, 'steel', ch=1.6))
    with Part('slide', 'barrel'): add(accel(92, 196, 63, 6.6, 7, 3.6))
    with Part('slide', 'muz'):
        c = hull([(197.6, sl_(11.8, 77.2, zb=48)), (199, sl_(12.6, 78.2, zb=47)), (229, sl_(12.6, 78.2, zb=47)), (235, sl_(10.8, 75.6, zb=49.6))], 'gm', 0); cut(c, lathe([(204, 6.6), (232, 6.6), (236, 8)], 'dark', (0, 63), 'y', 30), *slots(207, 227, 57, 69, 2, 5, 4, 1.8, 5), *[prism(rect(-6, 206.6 + 11.6 * i, 6, 213.6 + 11.6 * i, 2), 64, 95, 'dark', 'z') for i in range(2)]); add(c); glow(lathe([(204.1, 6.5), (204.2, .02)], 'x', (0, 63), 'y', 22, caps=False), 'core', 'glow_acc')
    F = prism(rp([(-37, 47), (-37.4, 43, 2), (-22, 37.5, 7), (-10, 31, 6), (4, 29), (92, 29), (101, 31, 5), (194, 31, 3), (196, 36), (196, 47)], 0, 4), -13.0, 13.0, 'poly', 'x', ch=2.6); cut(F, *[prism(rect(116 + 13 * i, 20, 121 + 13 * i, 33.4, .8), -30, 30, 'dark', 'x') for i in range(6)], box(-20, -10.6, 104, 192, 35.6, 38.6, 'dark'), box(10.6, 20, 104, 192, 35.6, 38.6, 'dark')); add(F); add(box(-9, 9, -30, 190, 46, 48.4, 'gm2'))
    add(sguard(43, 102, 1.0, 31)); add(tgrip(32, tail=False)); pirons(-20, 182, 78, 78, 83.4); trig('acc')
    with Part('magrel'): add(rod((-15.6, 54, 24), (15.6, 54, 24), 3.4, 'gm2', 20, .9))
    with Part('mag'): add(cellmag(MAG, plate=(98, 141), win=(100, 136), segs=4, ww=5.6, shell='gm2')); add(*[q for i in (0, 1) for q in slug((-3 if i else 3, 12, 27.5 - i * 4.6), (0, 1, 0), 3.4, 22)])
def detail():
    for sd_ in ('L', 'R'):
        L = sd_ == 'L'; s = Side(sd_, ('slide', 'body')); fserr(s, -29, -6, 50.5, 69, 5, 3, 2.2, .5); fflat(s, para(20, 22.6, 51, 69, 3), 'acc', -.3); fflat(s, para(25, 26.4, 51, 69, 3), 'acc', -.3); fgroove(s, [(32, 51.4), (188, 51.4)], .8, .42)
        ftext(s, 'VX-M', 52 if L else 60, 63 if L else 56, 5.6 if L else 3.8, 'ink', 'Orbitron'); s = Side(sd_); fgroove(s, [(-30, 43), (-14, 35), (98, 35)], .8, .42, r=3); fscrew(s, 4, 40.5, 1.9, 'hex', 'gm2'); fscrew(s, 94, 40, 1.6, 'hex', 'gm2')
        if L: ftext(s, 'SWARM  RAPID COIL', 40, 42, 2.2, 'inkw', 'ChakraPetch', sp=1.2)
    grip_detail(); add(*lever(-1, 74, 40.4, 12.8, 3.4, 11, 180, 'gm2', h=2.4)); add(*lever(-1, 24, 43, 12.8, 2.8, 15, 180, 'gm2', h=2.2)); glowline(Side('L'), [(108, 42.6), (188, 42.6)], 1.2); glowline(Side('R'), [(108, 42.6), (188, 42.6)], 1.2)
    with Part('slide'): add(*screen((0, -36, 62), (0, -1, 0), (1, 0, 0), 17, 9.4))
    INFO['mount'] = {'muz': {'y0': .1972, 'end': .235}, 'las': {'y': .152, 'z': .031}}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('swarm', ACC)
