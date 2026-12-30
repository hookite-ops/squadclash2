# SL-6 위스퍼 — 검은 소음 권총. 닫힌 검은 슬라이드 + 매끈하고 긴 원통 소음기, 빛 고리 두 줄
from tech import *
ACC = '#38bdf8'
MAG = Mag(21.5, 30, -10.6, -10.6, 99, 29, 9.6)
sl_ = lambda hw, zt, tc=9, tw=.56: sec(hw, 38, zt, tw, tc, r=1.8)
def model():
    INFO['hip'] = PHIP
    with Part('slide'):
        U = hull([(-36, sl_(10.8, 73.6)), (-30, sl_(11.7, 76.2)), (146, sl_(11.7, 76.2)), (162, sl_(10.6, 73.6))], 'cerk', 0); trim(U, [(-36, 47.6), (153, 47.6), (162, 53), (162, 90), (-36, 90)], r=0); cut(U, box(-6.2, 30, 40, 80, 60, 95, 'dark', r=2, ax='x')); bore(U, 162, 6.9, 62, 22); add(U); add(box(-8.2, 8.2, 32, 88, 52, 74.4, 'steel', ch=1.6))
    add(lathe([(140, 6.4), (158, 6.4)], 'steel', (0, 62), seg=28))
    with Part('root', 'sup'):
        add(lathe([(156, 6.6), (157, 9.6), (161.5, 9.6), (164, 12)], 'gm2', (0, 62), seg=32)); add(supcan(163.5, 317, 62, 15.2, bands=(.15, .91), n=6)); add(lathe([(164.5, 15.4), (165.5, 15.9), (181, 15.9), (182, 15.4)], 'knurl', (0, 62), seg=48))
    F = prism(rp([(-37, 46.6), (-37.4, 42.6, 2), (-22, 37.5, 7), (-10, 31, 6), (4, 29), (92, 29), (101, 31, 5), (154, 31, 3), (155, 36), (155, 46.6)], 0, 4), -12.6, 12.6, 'black', 'x', ch=2.6); cut(F, *[prism(rect(112 + 13 * i, 20, 117 + 13 * i, 33.4, .8), -30, 30, 'dark', 'x') for i in range(3)], box(-20, -10.4, 104, 150, 35.6, 38.6, 'dark'), box(10.4, 20, 104, 150, 35.6, 38.6, 'dark')); add(F); add(box(-8.6, 8.6, -30, 150, 46, 48, 'gm2'))
    add(sguard(43, 102, 1.0, 31, mat='black')); add(tgrip(32, 'grip', 'black', tail=False)); pirons(-20, 148, 76, 75.6, 81.5); trig('acc')
    with Part('magrel'): add(rod((-15.6, 54, 24), (15.6, 54, 24), 3.4, 'gm2', 20, .9))
    with Part('mag'): add(cellmag(MAG, sides=False, base=False, win=(30, 84), segs=5)); add(mbase(mat='black')); add(*[q for i in (0, 1) for q in slug((-3 if i else 3, 12, 27.5 - i * 4.6), (0, 1, 0), 3.6, 24)])
def detail():
    for sd_ in ('L', 'R'):
        L = sd_ == 'L'; s = Side(sd_, ('slide', 'body')); fserr(s, -29, -6, 50, 67, 5, 3, 2.2, .5); fserr(s, 136, 148, 51, 66, 3, 3, 1.8, .45); fflat(s, para(20, 22.4, 50.6, 67, 3), 'acc', -.3); fgroove(s, [(28, 51), (130, 51)], .8, .42); ftext(s, 'SL-6', 48 if L else 100, 62, 5.4, 'inkw', 'Orbitron')
        s = Side(sd_); fgroove(s, [(-30, 43), (-14, 35), (98, 35)], .8, .42, r=3); fscrew(s, 4, 40.5, 1.9, 'hex', 'gm2'); fscrew(s, 94, 40, 1.6, 'hex', 'gm2')
        if L: ftext(s, 'WHISPER  SILENT DRIVE', 36, 42, 2.2, 'inkw', 'ChakraPetch', sp=1.2)
    p = Side('L', ('root', 'sup')); ftext(p, 'PHASE  DAMPER', 204, 62, 3.0, 'inkw', 'ChakraPetch', sp=1.3)
    grip_detail(); add(*lever(-1, 74, 40.4, 12.4, 3.4, 11, 180, 'gm2', h=2.4)); add(*lever(-1, 24, 43, 12.4, 2.8, 15, 180, 'gm2', h=2.2)); glowline(Side('L'), [(108, 42.4), (146, 42.4)], 1.1); glowline(Side('R'), [(108, 42.4), (146, 42.4)], 1.1)
    with Part('slide'): add(*screen((0, -36, 61), (0, -1, 0), (1, 0, 0), 16, 8.8))
    INFO['mount'] = {'las': {'y': .126, 'z': .031}, 'muz': {'end': .317}}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('whisper', ACC)
