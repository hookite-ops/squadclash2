# HX-9 Mk2 — 기본 권총. 흔히 보는 스트라이커 권총 형태 + 옆 냉각 구멍 속 코일 빛, 뒷면 잔탄 화면
from tech import *
ACC = '#38bdf8'
MAG = Mag(21.5, 30, -10.6, -10.6, 99, 29, 9.6)
sl_ = lambda hw, zt, tc=8, tw=.62: sec(hw, 38, zt, tw, tc, r=1.8)
def model():
    INFO['hip'] = PHIP
    with Part('slide'):
        U = hull([(-36, sl_(11.6, 75.6)), (-30, sl_(12.5, 78.2)), (158, sl_(12.5, 78.2)), (177, sl_(11.4, 75.4))], 'cer', 0); trim(U, [(-36, 48), (168, 48), (177, 53), (177, 90), (-36, 90)], r=0)
        cut(U, box(-6.6, 30, 40, 84, 60.5, 95, 'dark', r=2, ax='x'), *slots(100, 146, 63.5, 69.5, 3, 7, 4, 1.5, 7)); bore(U, 177, 7.4, 63, 22); cut(U, lathe([(160, 3.4), (180, 3.4)], 'dark', (0, 52.4), 'y', 20)); add(U)
        add(box(-8.6, 8.6, 32, 92, 52, 76.2, 'steel', ch=1.6)); add(lathe([(150, 6.9), (178, 6.9), (178.8, 6.2), (178.8, 4.6), (170, 4.2)], 'steel', (0, 63), seg=32, caps=False)); glow(lathe([(171, 4.25), (171.1, .02)], 'x', (0, 63), 'y', 20, caps=False), 'core', 'glow_acc'); add(lathe([(150, 3.0), (176.4, 3.0), (177, 2.4)], 'gm2', (0, 52.4), seg=18)); add(accel(92, 152, 63, 6.6, 4, 4, mat='gm2'))
    # ── 틀 ──
    F = prism(rp([(-37, 47), (-37.4, 43, 2), (-22, 37.5, 7), (-10, 31, 6), (4, 29), (92, 29), (101, 31, 5), (176, 31, 3), (177, 36), (177, 47)], 0, 4), -13.0, 13.0, 'poly', 'x', ch=2.6); cut(F, *[prism(rect(116 + 13 * i, 20, 121 + 13 * i, 33.4, .8), -30, 30, 'dark', 'x') for i in range(4)], box(-20, -10.6, 104, 172, 35.6, 38.6, 'dark'), box(10.6, 20, 104, 172, 35.6, 38.6, 'dark')); add(F); add(box(-9, 9, -30, 172, 46, 48.4, 'gm2'))
    add(sguard(43, 102, 1.0, 31)); add(tgrip(32, tail=False)); pirons(-20, 160, 78, 78, 83.4); trig('acc')
    with Part('magrel'): add(rod((-15.6, 54, 24), (15.6, 54, 24), 3.4, 'gm2', 20, .9))
    with Part('mag'): add(cellmag(MAG, sides=False, base=False, win=(30, 84), segs=5)); add(mbase()); add(*[q for i in (0, 1) for q in slug((-3 if i else 3, 12, 27.5 - i * 4.6), (0, 1, 0), 3.6, 24)])
def detail():
    for sd_ in ('L', 'R'):
        L = sd_ == 'L'; s = Side(sd_, ('slide', 'body')); fserr(s, -29, -6, 50.5, 69, 5, 3, 2.2, .5); fserr(s, 151, 164, 52, 68, 3, 3, 1.9, .45); fflat(s, para(20, 22.6, 51, 69, 3), 'acc', -.3); fgroove(s, [(28, 51.4), (146, 51.4)], .8, .42)
        ftext(s, 'HX-9', 48 if L else 100, 63 if L else 57, 5.6 if L else 4.4, 'ink', 'Orbitron'); s = Side(sd_); fgroove(s, [(-30, 43), (-14, 35), (98, 35)], .8, .42, r=3); fscrew(s, 4, 40.5, 1.9, 'hex', 'gm2'); fscrew(s, 94, 40, 1.6, 'hex', 'gm2')
        if L: ftext(s, 'MK2  COIL SIDEARM', 40, 42, 2.2, 'inkw', 'ChakraPetch', sp=1.2)
    grip_detail(); add(*lever(-1, 74, 40.4, 12.8, 3.4, 11, 180, 'gm2', h=2.4)); add(*lever(-1, 24, 43, 12.8, 2.8, 15, 180, 'gm2', h=2.2)); glowline(Side('L'), [(108, 42.6), (168, 42.6)], 1.2); glowline(Side('R'), [(108, 42.6), (168, 42.6)], 1.2)
    with Part('mag'): s = Side('B'); fgroove(s, rect(-6, -9, 18, 9, 3), .8, .42, closed=True)
    with Part('slide'): add(*screen((0, -36, 62), (0, -1, 0), (1, 0, 0), 17, 9.4))
    INFO['mount'] = {'las': {'y': .142, 'z': .031}, 'muz': {'end': .1788}}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('hx9', ACC)
