# RV-7 하이눈 — 대구경 리볼버. 통짜 흰 총열 덮개와 구멍 뚫린 윗등, 홈 파인 약실. 약실마다 작은 창으로 충전된 탄이 빛남
from tech import *
ACC = '#38bdf8'; Z = 60
def model():
    INFO['hip'] = PHIP
    with Part('cyl'):
        d = lathe([(16.4, 17.0), (17.6, 18.6), (19, 19.4), (78, 19.4), (81.4, 17.0)], 'steel', (0, Z), seg=72); C = [];
        for i in range(6):
            a, b = 60 * i * D2R, (60 * i + 30) * D2R; C.append(rod((23.2 * math.cos(a), 44, Z + 23.2 * math.sin(a)), (23.2 * math.cos(a), 90, Z + 23.2 * math.sin(a)), 6.6, 'steel', 24, 3)); C.append(lathe([(74, 5.4), (84, 5.4)], 'dark', (12.4 * math.cos(b), Z + 12.4 * math.sin(b)), 'y', 24)); m = Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-b, 4, 'Y'); C.append(xf(prism(stadium(28, 0, 41, 0, 2.2, 6), 17.2, 26, 'dark', 'x'), m)); glow(xf(prism(stadium(28.4, 0, 40.6, 0, 1.7, 6), 17.1, 17.8, 'x', 'x'), m), 'cell', 'glow_acc')
        cut(d, C); add(d); add(lathe([(81, 7.4), (83, 6.6), (83, 3)], 'gm2', (0, Z), seg=24))
        for i in range(6): b = (60 * i + 30) * D2R; x, z = 12.4 * math.cos(b), Z + 12.4 * math.sin(b); glow(lathe([(74.1, 5.2), (75.2, 3.4), (75.6, .02)], 'x', (x, z), 'y', 18, caps=False), 'cell', 'glow_acc')
    # ── 틀 ──
    F = prism(rp([(-30, 40, 5), (-30, 52, 6), (-22, 67, 8), (-8, 80, 4), (4, 85, 3), (98, 86.6), (98, 30), (4, 30), (-16, 30, 8)], 0, 4), -13.4, 13.4, 'gm', 'x', ch=2.6); cut(F, box(-40, 40, 15.2, 83.6, 38.8, 81.4, 'gm', r=2.5), box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(F)
    W = prism(rp([(-26.4, 39), (-26.4, 52, 6), (-19, 66, 6), (-7, 77, 4), (11.6, 79, 3), (11.6, 42, 3), (4, 36, 3), (-22, 36, 3)], 0, 3), -15.6, 15.6, 'gm', 'x', ch=2.4); cut(W, box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(W); add(prism(rp([(85, 78), (96, 78), (96, 32), (90, 32), (85, 38)], 1.5, 3), -14.6, 14.6, 'gm', 'x', ch=2.0))
    add(lathe([(-15.4, 7.6), (-17.6, 7.6), (-18.2, 6.8), (-18.2, 4.4), (-17.4, 4)], 'gm2', (-6, 55), 'x', 30)); glow(lathe([(-17.42, 3.9), (-17.6, 2.6), (-17.6, .02)], 'x', (-6, 55), 'x', 20, caps=False), 'core', 'glow_acc')
    # ── 총열 덮개(흰) + 아래 무게추(흑연) ──
    a = lambda k, z0=44, z1=86.6: sec(12.8 * k, z0, z1, .50, 11 * k, r=2.0); U = hull([(96.4, a(1)), (220, a(1)), (234, a(.90, 44, 85))], 'cer', 0); trim(U, [(96, 46), (235, 46), (235, 95), (96, 95)], r=0); cut(U, *[prism(para(110 + 22 * i, 125 + 22 * i, 78.6, 82.8, 3, 1.6), -40, 40, 'dark', 'x') for i in range(5)]); cut(U, lathe([(214, 10.2), (240, 10.2)], 'dark', (0, Z), 'y', 34)); add(U)
    K = prism(rp([(96.4, 45.6), (96.4, 33, 4), (212, 33, 9), (234, 45.6, 2)], 0, 5), -11.6, 11.6, 'gm', 'x', ch=3.4); add(K)
    with Part('root', 'barrel'): add(lathe([(94, 8.5), (235, 8.5), (236, 7.6), (236, 6.4), (228, 5.6)], 'steel', (0, Z), seg=36, caps=False)); add(lathe([(224, 9.9), (235.4, 9.9), (236.2, 9.0), (236.2, 8.4)], 'gm2', (0, Z), seg=36)); glow(lathe([(228.4, 5.65), (228.5, .02)], 'x', (0, Z), 'y', 24, caps=False), 'core', 'glow_acc')
    add(smartrail(16, 92, 88.4, 6.6, 'gm', 84, slots=False)); pirons(-1, 217, 84.6, 84.6, 90.6, bone='root')
    with Part('hammer'): add(prism(rp([(-1, 70), (-6, 75, 3), (-13, 78, 5), (-22, 83, 1.5), (-20.4, 86.6, 1.5), (-8, 84.4, 6), (0, 78, 3), (1, 70)], 0, 4), -3.4, 3.4, 'gm2', 'x', ch=.9))
    add(sguard(43, 100, 0.6, 32)); add(tgrip(33, hw=15.6, tail=False)); add(mbase(-65.6, 9.4, 15.8)); trig('acc')
    with Part('magrel'): add(prism(rp([(50, 20), (58, 20), (58, 28), (50, 28)], 2, 3), -15.4, -12, 'gm2', 'x', ch=.8), prism(rp([(50, 20), (58, 20), (58, 28), (50, 28)], 2, 3), 12, 15.4, 'gm2', 'x', ch=.8))
    with Part('shell', 'sl_case0'): # 손에 쥔 충전 묶음 (뼈 좌표)
        add(lathe([(-16, 10), (-14, 14), (-6, 14), (-4, 17), (2, 17), (3, 15)], 'gm2', (0, 0), seg=30)); [add(*battery((12.4 * math.cos((60 * i + 30) * D2R), 0, 12.4 * math.sin((60 * i + 30) * D2R)), (0, 1, 0), 5.6, 40, 'steel', 'brass')) for i in range(6)]
def detail():
    for sd_ in ('L', 'R'):
        s = Side(sd_); fscrew(s, 90.6, 72, 1.8, 'hex', 'gm2'); fscrew(s, 90.6, 40, 1.8, 'hex', 'gm2'); fscrew(s, 6, 33.8, 1.6, 'hex', 'gm2'); fgroove(s, rp([(106, 52), (220, 52), (226, 60), (220, 69), (106, 69)], 3, 3), .8, .42, closed=True); ftext(s, 'RV-7', 178, 60.4, 7.2, 'ink', 'Orbitron'); fflat(s, para(112, 114.6, 54, 67, 3), 'acc', -.3); fflat(s, para(117, 118.4, 54, 67, 3), 'acc', -.3); fgroove(s, [(104, 39.6), (206, 39.6)], .8, .42)
    s = Side('L'); ftext(s, 'HIGH NOON', 48, 34.4, 2.9, 'inkw', 'ChakraPetch', sp=1.2); glowline(s, [(108, 48.8), (222, 48.8)], 1.2); glowline(Side('R'), [(108, 48.8), (222, 48.8)], 1.2)
    grip_detail(); add(*screen((0, -30, 46), (0, -1, 0), (1, 0, 0), 17, 9))
    INFO['mount'] = {'muz': {'y0': .236, 'z': .060, 'r': .0085, 'sleeve': .0118}, 'bar': {'y0': .094, 'y1': .236}, 'opt': {'z': .0884, 'y0': .016, 'y1': .092, 'y': .050}, 'las': {'y': .150, 'z': .033}}; INFO['fit'] = {'sight': [0, .217, .0906], 'muzzle': [0, .236, .060]}
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); main('highnoon', ACC)
