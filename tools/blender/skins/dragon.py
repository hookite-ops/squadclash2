# 흑룡 세트: 검은 비늘 · 붉은 배 · 금빛 뿔. 총구가 벌린 용의 입, 앞덮개가 겹친 비늘, 개머리판이 말린 꼬리
from chassis import *
def head(big=1, whisk=True):
    """용 머리 (총열 축 = 원점, 앞 = +y, 길이 약 100). 입 속 목구멍에서 총알이 나감"""
    o8 = lambda hw, zb, zt, tw, tc: sec(hw, zb, zt, tw, tc, r=1.6); st = smooth([(-44, (17, -2, 17, .62, 8)), (-26, (21.5, -2, 23, .56, 11)), (-8, (23, -2, 27, .46, 15)), (6, (20, -2, 24.5, .42, 15)), (24, (15.6, -2, 19.6, .46, 11)), (44, (13.6, -2, 19, .5, 9)), (56, (13.4, -2, 20.6, .46, 10)), (64, (11, -2, 17, .5, 8)), (68, (7.4, -2, 13, .5, 5))], 5); up = [(-46, -6), (-16, -6), (-6, 2), (6, 7.6), (24, 9.6), (46, 9.2), (58, 7.4), (70, 8.4)]
    H = hull([(y, o8(*p)) for y, p in st], 'A', 0); trim(H, up + [(70, 40), (-46, 40)], r=0); cut(H, lathe([(-60, 10.4), (30, 10.4)], 'dark', (0, 0), 'y', 32)); eye = lambda k=0: taper([(-9, 18.6), (2, 15.6), (12, 11.8)], [0, 5.4 - k, 0]); cut(H, [prism(eye(-1.6), *sorted((q * 13, q * 40)), 'K', 'x') for q in (-1, 1)]); cut(H, [prism(rp([(57, 13), (64, 11.6), (62.6, 14.6), (58, 15.6)], .8, 2), *sorted((q * 8, q * 30)), 'K', 'x') for q in (-1, 1)]); add(bevel(H, .6, 1, 30))
    for q in (-1, 1):
        glow(prism(eye(1.1), *sorted((q * 13, q * 18.2)), 'x', 'x'), 'eye', 'glow_acc'); add(prism(taper([(.4, 18), (1.2, 15.4), (2.2, 12.6)], [0, 1.5, 0]), *sorted((q * 14, q * 18.9)), 'K', 'x'))
        add(horn([(q * 20, -14, 19), (q * 20, 0, 22.4), (q * 15.6, 15, 17.4)], [3.6, 3.2, .4], 'I', e=2.4, sq=(1, .7)))                                     # 눈썹뼈
        add(horn([(q * 13, -18, 21), (q * 17, -38, 32), (q * 18.6, -62, 38), (q * 17, -88, 38.6), (q * 14.6, -108, 46)], [6.2, 5.6, 4.4, 2.8, .2], 'I', k=7, e=2.5))      # 큰 뿔
        add(horn([(q * 19, -28, 8), (q * 26, -44, 10), (q * 29, -62, 15)], [4.6, 3.2, .2], 'I', e=2.4), horn([(q * 19, -28, -4), (q * 25, -42, -7), (q * 27, -56, -8)], [4.0, 2.7, .2], 'I', e=2.4))
        for y, h, w in ((60, 9.4, 3.1), (50, 5.6, 2.2), (41, 5.0, 2.1), (32, 5.0, 2.1), (23, 5.8, 2.3), (14, 5, 2)): z = float(np.interp(y, *zip(*up))); x = float(np.interp(y, [6, 24, 44, 64], [17, 13, 11.6, 9.4])); add(horn([(q * x, y, z + 2), (q * (x + .5), y - .6, z - h * .5), (q * (x - .4), y - 2.6, z - h)], [w, w * .76, .15], 'T', sq=(.8, 1)))
        for y, h, w in ((55, 7.4, 2.7), (45.6, 5, 2.1), (36.5, 4.6, 2), (27.5, 4.6, 2), (18.5, 4.4, 1.9)): x = float(np.interp(y, [6, 24, 44, 60], [15, 12, 10.4, 8])); z = float(np.interp(y, [-16, 8, 60], [-7, -12, -17])); add(horn([(q * x, y, z - 2), (q * (x + .5), y - .4, z + h * .5), (q * (x - .2), y - 2, z + h)], [w, w * .74, .15], 'T', sq=(.8, 1)))
    jst = smooth([(-34, (18.6, -22, 0, .9, 2, .6, 9)), (-10, (17.8, -24, 0, .9, 2, .56, 10)), (14, (14.4, -24, 0, .9, 2, .56, 9)), (40, (11.6, -25.4, 0, .9, 2, .56, 7)), (56, (9.6, -25.4, 0, .9, 2, .56, 6)), (62, (6.4, -23.4, 0, .9, 2, .56, 4))], 6); J = hull([(y, sec(p[0], p[1], p[2], *p[3:], r=1.4)) for y, p in jst], 'W', 0); trim(J, [(-36, -4), (-16, -7.4), (8, -12), (60, -17), (64, -17), (64, -40), (-36, -40)], r=0); cut(J, lathe([(-60, 10.6), (30, 10.6)], 'dark', (0, 0), 'y', 32)); add(bevel(J, .6, 1, 30))
    add(hull([(-20, sec(15, -18, 16, .6, 8)), (10, sec(12, -16, 12, .6, 8)), (14, sec(10.6, -14, 10.6, .6, 7))], 'K', 0)); cut(GROUPS[Part.cur][-1], lathe([(-60, 9.6), (40, 9.6)], 'dark', (0, 0), 'y', 32)); glow(lathe([(-4, 9.7), (-3.9, .02)], 'x', (0, 0), 'y', 28, caps=False), 'core', 'glow_acc')
    add(horn([(0, 2, -11), (0, 24, -11.6), (0, 42, -12.4), (0, 54, -9.6)], [4.6, 4.4, 3.4, .5], 'W', sq=(1.3, .42)))                                                     # 혀
class Dragon(Theme):
    id = 'dragon'; acc = '#ff5a1e'; TRIG = 'brass'
    def pal(s):
        paint('A', 'cerk', '#1a1315', '#140e10', r=.3, m=.2, wear=('#8a5a4a', .34, .2, .4), grime=('#050303', .5), rub=1.3); paint('W', 'cer', '#9c1219', '#7c0e14', r=.3, m=.1, wear=('#e07a5a', .3, .1, .4), grime=('#2a0406', .5), rub=1.15); paint('K', 'cerk', '#0b0809', '#080606', r=.4, wear=('#4a3434', .3, .5, .4), grime=('#020101', .5), rub=1.2); paint('I', 'brass', '#d9a24a', '#b57c2c', r=.26, m=.85, wear=('#ffe3a0', .4, .9, .45), grime=('#3a2008', .55), rub=1.1); paint('T', 'cer', '#efe3c8', '#dccba6', r=.22, wear=('#fff8e6', .2, 0, .4), grime=('#5a3f22', .6), rub=1.05); SPEC['ink'].update(col='#d9a24a', c2='#d9a24a', under='#1a1315')
    def belly(s, g):
        y0, y1 = g.rc[:2]; z = g.split[1][1]; hw = g.lhw + 1.1; Y = np.linspace(y0 + 8, 92, 8); [add(prism(rp([(a + .5, z - 10.4), (b - .5, z - 10.4), (b + 2.5, z - .8), (a + 3.5, z - .8)], .8, 2), -hw, hw, 'W', 'x', ch=1.4)) for a, b in zip(Y, Y[1:])] if g.key != 'hammer' else None
    def rec_pat(s, g): # 발톱 자국 셋
        y1 = g.rc[1]; zt = g.rc[3]; z = g.split[1][1]; y = {'titan': 138, 'rail': 142, 'tempest': 136}.get(g.key, 130); return [taper([(y + 15 * i, zt + 12), (y + 9 + 15 * i, zt - 12), (y + 13 + 15 * i, z + 7 - 3 * (i == 1))], [8.6, 8, 0]) for i in range(3)]
    def rail(s, g): return super().rail(g, y1=min(g.rail[1], 186))
    def fore(s, g):
        k = g.key; y0, y1, zb, zt, hw = g.fg; f = rings(s, [(y0, (hw * .96, zb + 1, zt - 2, .5, 14, .5, 11)), (y0 + 40, (hw, zb, zt - .6, .46, 16, .5, 12)), (y1, (hw * .84, zb + 6, zt - 7, .46, 13, .5, 10))]); e = y1 - (46 if k == 'tempest' else 4); n = {'titan': 6, 'rail': 7, 'tempest': 4}[k]; Y = np.linspace(y0 + 2, e, n + 1); z = g.Z
        core_ = s.hull([(y0 - 2, f(y0)), (e, f(e))], 'K', d=2.6); cut(core_, lathe([(y0 - 9, 12.6), (e + 9, 12.6)], 'dark', (0, z), 'y', 30)); add(core_); shingles(s, f, list(Y[::-1]), 'A', lift=3.0, over=4, edge='S', amp=9, zr=(zb + 8, zt + 4), k=3, base=.3); [trim(o, [(y0 - 30, zb + 13.6), (y1 + 30, zb + 13.6), (y1 + 30, 140), (y0 - 30, 140)], r=0) for o in GROUPS[('root', 'body')][-n:]]
        shingles(s, f, list(np.linspace(y0 + 2, e, n + 3)[::-1]), 'W', lift=1.6, over=2, edge='|', amp=0, zr=(zb - 6, zb + 13), base=.2); add(accel(y0, e, z, 11, n + 2, 4.2, mat='gm2')); hi = zt - .6
        spines([(y, float(np.interp(y, [y0, y0 + 40, y1], [zt - 2.4, zt - 1, zt - 7])) - 1, 11.4 - 3.4 * i / n, 15) for i, y in enumerate(np.linspace(y0 + 12, e - 22, n + 1))], 'I')
        if k == 'tempest':
            with Xf(y1 - 30, z, .98): head()
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]
        if k == 'tempest': return add(birdcage(y0, y1, g.Z, 5, R * .78, 6, mat='gm'))
        with Xf({'titan': y0 + 30, 'rail': y0 + 36}[k], g.Z, {'titan': .68, 'rail': .98}[k]): head()
        if k == 'titan': add(lathe([(y0 - 1, 9), (y0 + 1, 11), (y0 + 20, 11)], 'K', (0, g.Z), seg=32))
    def band(s, g): # 총열을 감은 금빛 고리
        y0, y1, r = g.bar; [add(lathe([(m, r + .2), (m + 1, r + 3.2), (m + 5, r + 3.2), (m + 6, r + .2)], 'I', (0, g.Z), seg=36)) for m in np.linspace(y0 + 12, y1 - 62, 2 if y1 - y0 < 200 else 4)]
    def stock(s, g):
        """말린 꼬리: 어깨를 받치고 앞으로 되감긴 마디 꼬리 + 창끝"""
        N = nrm(g); hw = g.stk[4]; Q = [(0, *N(u, v)) for u, v in ((-.02, .80), (.2, .83), (.45, .86), (.7, .87), (.88, .76), (.945, .5), (.91, .22), (.76, .08), (.58, .16), (.49, .33))]; segtail(Q, [hw * 1.08, hw * .98, hw * .84, hw * .7, hw * .56, hw * .3], 15, 'A', lift=.14, e=2.5); p = N(.49, .33); q_ = N(.43, .5); add(prism(rp([(p[0] + 7, p[1] - 3), (p[0] + 2, p[1] + 8, 4), (q_[0] + 15, q_[1] + 5), (q_[0], q_[1] + 15), (q_[0] - 12, q_[1] - 1), (p[0] - 8, p[1] + 4, 4)], 1, 3), -2.6, 2.6, 'I', 'x', ch=1.5))
        yb, yf, toe, zt = g.stk[:4]; add(prism(rp([N(1.0, .06, 7), N(1.0, .86, 9), N(.945, .93, 3), N(.935, .0, 3)], 0, 5), -hw * .84, hw * .84, 'rub', 'x', ch=4)); add(prism(rp([N(.952, .9, 2), N(.91, .9, 3), N(.925, .5, 20), N(.90, .04, 3), N(.952, .02, 2)], 0, 5), -hw * .78, hw * .78, 'gm2', 'x', ch=1.6)); s.hinge(g); spines([(N(u, 0)[0], N(0, .83 + .16 * u)[1] + hw * (.94 - .34 * u) - 1.5, h, 15) for u, h in ((.2, 12), (.35, 11.4), (.5, 10), (.64, 8.6))], 'I') if not g.cheek else None
    def drum(s, g, y, z, R, hw): # 여의주를 움켜쥔 발톱
        add(lathe([(-hw, R * .8), (-hw + 4, R * .95), (-hw * .4, R), (hw * .4, R), (hw - 4, R * .95), (hw, R * .8)], 'A', (y, z), 'x', 64)); [add(lathe([(x - 2, R - .8), (x - 1.4, R + 1.2), (x + 1.4, R + 1.2), (x + 2, R - .8)], 'I', (y, z), 'x', 64)) for x in (-6, 6)]
        for q in (-1, 1):
            X = lambda v: q * (hw + v); add(lathe([(X(-6), R * .76), (X(.6), R * .76), (X(1.2), R * .7), (X(-2), R * .62)], 'K', (y, z), 'x', 60, caps=False)); glow(lathe([(X(-4), R * .64), (X(1), R * .58), (X(5), R * .42), (X(7.4), R * .2), (X(7.8), .02)], 'x', (y, z), 'x', 48, caps=False), 'cell', 'glow_acc')
            for a in (50, 130, 210, 270, 330): c, n = math.cos(a * D2R), math.sin(a * D2R); P = lambda r, v: (X(v), y + c * r, z + n * r); add(horn([P(R * .94, -3), P(R * .84, 4.4), P(R * .62, 8.4), P(R * .36, 9.4)], [5.4, 4.6, 3.2, .3], 'I', side=(0, -n, c), e=2.4))
    # ── 기관권총 ──
    def sl_pat(s, g): return [taper([(112 + 15 * i, 86), (118 + 15 * i, 68), (121 + 15 * i, 55)], [7.4, 6, 0]) for i in range(5)]
    def comp(s, g):
        with Xf(212, 63, .60): head()
    def frame(s, g): super().frame(g); Y = np.linspace(112, 190, 8); [add(prism(rp([(a + .5, 31.4), (b - .5, 31.4), (b + 1.5, 41), (a + 2.5, 41)], .7, 2), -13.9, 13.9, 'W', 'x', ch=1.2)) for a, b in zip(Y, Y[1:])]
    # ── 칼: 용의 발톱 날 + 뿔 코등이 ──
    def blade(s, g):
        C, E = blade([(18, 40), (15, 72), (17, 106), (27, 142), (46, 176), (72, 204), (106, 222)], [(50, 40), (55, 70), (58, 100), (65, 130), (77, 160), (92, 190), (109, 226)], 3.2, 11, 'A', 'steel'); cut(C, [prism(taper([(8, 62 + 30 * i), (24 + 3 * i, 60 + 31 * i), (36 + 5 * i, 72 + 32 * i)], [10, 7, 0]), -9, 9, 'W', 'x') for i in range(3)]); add(bevel(C, .4, 1, 30), E); add(prism(rp([(21, 40), (19, 72), (21, 106), (30, 140), (46, 170), (52, 164), (46, 128), (40, 100), (40, 40)], 2, 3), -1.6, 1.6, 'W', 'x')); [glow(prism(taper([(44.6, 48), (47.6, 84), (54, 120), (67, 156), (88, 192)], [0, 1.5, 1.5, 1.3, 0]), *sorted((q * 2.9, q * 3.45)), 'x', 'x'), 'edge', 'glow_acc') for q in (-1, 1)]
    def guard(s, g):
        add(prism(rp([(6, 29, 4), (8, 42, 5), (58, 42, 5), (62, 32, 5), (48, 27)], 0, 5), -11.4, 11.4, 'A', 'x', ch=3)); [add(horn([(x, 56, 36), (x * 1.1, 74, 37), (x * 1.1, 88, 46), (x, 92, 60)], [5, 4.4, 3, .3], 'I'), horn([(x, 12, 37), (x * 1.1, -4, 40), (x * 1.1, -14, 50), (x, -16, 62)], [5, 4.2, 2.8, .3], 'I')) for x in (-5.4, 5.4)]; add(prism(rp([(17, 40), (52, 40), (50, 49, 2), (20, 49, 2)], 0, 3), -7, 7, 'I', 'x', ch=1.8))
    def pommel(s, g): add(prism(rp([(-13, -69), (25, -69), (21, -79, 4), (-8, -79, 4)], 0, 4), -12, 12, 'A', 'x', ch=3)); c = (0, 6, -85); add(lathe([(c[2] - 8 + 16 * i / 12, 8 * math.sqrt(max(.004, 1 - (2 * i / 12 - 1) ** 2))) for i in range(13)], 'W', (0, 6), 'z', 28)); [add(horn([(8.4 * math.cos(a), 6 + 8.4 * math.sin(a), -76), (9.6 * math.cos(a), 6 + 9.6 * math.sin(a), -85), (4.4 * math.cos(a), 6 + 4.4 * math.sin(a), -93)], [2.8, 2.4, .3], 'I', side=(-math.sin(a), math.cos(a), 0))) for a in (.8, 2.35, 3.95, 5.5)]
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('titan', 'rail', 'tempest'): text(L, '흑룡', 102 if k != 'rail' else 112, g.rc[3] - 14, 11, 'ink'); text(R, '흑룡', 100, 80, 9, 'ink') if k == 'tempest' else None; text(L, {'titan': 'AR-T1  EMBER', 'rail': 'RG-X  INFERNO', 'tempest': 'SMG-9  PEARL'}[k], 70, g.split[1][1] + 6, 2.8, 'ink', 'ChakraPetch', sp=1.2)
        if k == 'swarm': a = Side('L', ('slide', 'body')); text(a, '흑룡', 20, 64, 8.4, 'ink'); b = Side('R', ('slide', 'body')); text(b, '흑룡', 14, 64, 7, 'ink')
if __name__ == '__main__': Dragon.main()
