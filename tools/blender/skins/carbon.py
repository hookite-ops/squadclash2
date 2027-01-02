# 카본 레드 세트: 경주차를 소재로 한 총. 몸통 = 운전석처럼 좁아지는 탄소섬유 차체 · 앞덮개 = 공기 흡입구가 열린 옆 포드와 바닥 날개 · 총구 = 티타늄 배기구 · 개머리판 = 뒷날개 · 드럼 = 바퀴와 브레이크
from chassis import *
def ell(hw, hh, cz, cx=0, n=36, e=2.6): f = lambda v: math.copysign(abs(v) ** (2 / e), v); return [(cx + hw * f(math.cos(a)), cz + hh * f(math.sin(a))) for a in (2 * math.pi * (i + .5) / n for i in range(n))]
class Carbon(Theme):
    id = 'carbon'; acc = '#ff3344'; TRIG = 'R'; LO = 'K'; W = 'K'; low = 'R'; sights = 'K'
    def pal(s):
        paint('A', 'carb', '#1b1c20', '#141518', r=.2, micro='carbon', wear=('#6b7077', .3, .2, .35), grime=('#08080a', .4), rub=1.25); paint('K', 'cerk', '#101114', '#0d0e10', r=.2, wear=('#5d6269', .28, .4, .4), grime=('#050506', .4), rub=1.3); paint('R', 'cer', '#c8141f', '#b0101a', r=.15, wear=('#f08a80', .22, .1, .35), grime=('#3c0508', .5), rub=1.1)
        paint('T', 'burnt', '#8f8d96', '#7d6f86', r=.24, m=1, micro='heat', wear=('#dcd8da', .18, 1, .4), grime=('#2a2228', .5), rub=1.1); paint('D', 'steel', '#8b8f96', '#7d8189', r=.3, wear=('#d4d8dd', .2, 1, .4)); paint('Y', 'rub', '#1a1b1d', '#17181a', r=.78)
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=3.0 if not d else 1.8)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .84, z, zt - 3, .50, 20)), (y0 + 34, (hw * .97, z, zt, .46, 21)), ((y0 + y1) / 2, (hw, z, zt, .46, 21)), (y1 - 30, (hw + .8, z, zt, .48, 20)), (y1, (hw * .98, z, zt - 1, .50, 19))]
    def fg_st(s, g): y0, y1, zb, zt, hw = g.fg; return [(y0, (hw * .97, zb + 1, zt - .7, .48, 20, .6, 12)), (y0 + 20, (hw, zb, zt, .48, 20, .6, 13)), ((y0 + y1) / 2, (hw * .96, zb + 1, zt, .50, 18, .6, 13)), (y1 - 14, (hw * .88, zb + 4, zt - 1, .54, 15, .6, 11)), (y1, (hw * .78, zb + 8, zt - 4, .56, 12, .6, 9))]
    def louv(s, a, b, z0, z1, n, sl=12, k=.52): p = (b - a) / n; return [para(a + p * i, a + p * (i + k), z0, z1, sl, min(1.6, p * k * .3)) for i in range(n)]
    def rec_pat(s, g): k = g.key; return {'tempest': s.louv(108, 176, 60, 76, 5, 10), 'nightfall': s.louv(88, 176, 55, 72, 6, 10), 'blitz': s.louv(150, 226, 62, 82, 5, 12)}.get(k, [])
    def belly(s, g): # 붉은 옆 치마
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; a, b = (y1 - 88, y1 - 3); add(prism(rp([(y0 + 9, z - 10), (-22, z - 10), (-16, z - 4.6), (a, z - 4.6), (a + 7, z - 12), (b, z - 12), (b + 1, z - 1), (y0 + 9, z - 1)], 2, 3), -g.lhw - 1.3, g.lhw + 1.3, 'R', 'x', ch=1.5))
    def pods(s, g, a, b, z, hw, hh, x, lip='K'):
        """옆 포드: 앞이 입처럼 열린 공기 흡입구"""
        for q in (-1, 1):
            st = [(a, ell(hw * .25, hh * .3, z + 1, q * (x - 3))), (a + 26, ell(hw * .72, hh * .74, z + .5, q * (x - 1))), ((a + b) / 2 + 8, ell(hw, hh, z, q * x)), (b - 16, ell(hw, hh, z, q * x)), (b, ell(hw * .93, hh * .95, z + 1, q * x))]; P = hull(st, 'R', 0); cut(P, hull([(b - 34, ell(hw * .5, hh * .5, z, q * x)), (b - 8, ell(hw - 2.0, hh - 2.0, z, q * x)), (b + 4, ell(hw - 1.4, hh - 1.4, z + .6, q * x))], 'dark', 0)); add(bevel(P, .4, 1, 30))
            R = hull([(b - 5, ell(hw + .7, hh + .7, z + .8, q * x)), (b + 1.2, ell(hw + .4, hh + .4, z + 1.1, q * x))], lip, .6); cut(R, hull([(b - 20, ell(hw - 1.7, hh - 1.7, z + .6, q * x)), (b + 9, ell(hw - 1.3, hh - 1.3, z + 1.1, q * x))], lip, 0)); add(R); [add(prism(rect(-hw + .4, -.55, hw - .4, .55), b - 20, b - 1.6, 'K', 'y', ch=.3)) and None for _ in ()]
            for dz in (-hh * .34, hh * .34): add(box(*sorted((q * (x - hw * .8), q * (x + hw * .86))), b - 22, b - 2.4, z + dz - .5 + .6, z + dz + .5 + .6, 'K'))
    def splitter(s, y0, y1, z, hw): # 바닥 날개
        add(prism(rp([(-hw * .7, y0), (hw * .7, y0), (hw, y0 + 24, 6), (hw, y1 - 9, 3), (hw * .62, y1, 5), (-hw * .62, y1, 5), (-hw, y1 - 9, 3), (-hw, y0 + 24, 6)], 0, 4), z, z + 2.6, 'K', 'z', ch=.9)); add(prism(rp([(-hw - .3, y1 - 26), (-hw - .3, y1 - 9, 3), (-hw * .62, y1 + .6, 5), (hw * .62, y1 + .6, 5), (hw + .3, y1 - 9, 3), (hw + .3, y1 - 26)], 0, 4), z + .7, z + 1.7, 'R', 'z')); [add(prism(rp([(y0 + 26, z + 2), (y1 - 12, z + 2), (y1 - 15, z + 9, 3), (y0 + 46, z + 10, 6)], 0, 3), *sorted((q * (hw - 2), q * hw)), 'K', 'x', ch=.6)) for q in (-1, 1)]
    def fore_pat(s, g): return []
    def fore(s, g):
        k = g.key; y0, y1, zb, zt, hw = g.fg; G = s.shellfore(g, s.fg_st(g), (), None, cap=True); n = 7 if k == 'blitz' else 5
        cut(G, *[prism(rp([(-hw * .30, y1 - 24 - 11 * i), (0, y1 - 20 - 11 * i), (hw * .30, y1 - 24 - 11 * i), (hw * .30, y1 - 19.5 - 11 * i), (0, y1 - 15.5 - 11 * i), (-hw * .30, y1 - 19.5 - 11 * i)], .8, 2), zt - 7, zt + 9, 'dark', 'z') for i in range(0 if g.rail and g.rail[1] > y1 - 60 else n)])
        L = y1 - y0; s.pods(g, y0 + L * .10, y0 + L * .66, g.Z - (0 if k != 'blitz' else 1), 9.4, 14.5 if k != 'blitz' else 15.5, hw - .4); s.splitter(y0 + L * .46, y1 + 2, zb - 1.2, hw * .92)
    # ── 총구: 티타늄 배기구 ──
    def tip(s, x, z, r, y0, y1, slash=7, w=1.5, inner=True):
        o = lathe([(y0, r * .86), (y0 + 5, r * .97), (y0 + 9, r), (y1 + 12, r)], 'T', (x, z), 'y', 48); c = lathe([(y0 - 4, r - w - .6), (y1 - 12, r - w), (y1 + 20, r - w)], 'dark', (x, z), 'y', 40); cut(o, c); trim(o, [(y0 - 1, z - 40), (y1 - slash, z - 40), (y1 - slash, z - r - .1), (y1, z + r + .1), (y1, z + 40), (y0 - 1, z + 40)], r=0); add(bevel(o, .3, 1, 30))
    def bore_(s, g, y, r=6.2): glow(lathe([(y, r), (y + .1, .02)], 'x', (0, g.Z), 'y', 28, caps=False), 'core', 'glow_acc')
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]; Z = g.Z
        if k == 'nightfall': # 경주용 소음통: 탄소 통 + 티타늄 마개 + 비스듬히 자른 꼬리
            f = lambda d: [((R - d) * (1 + .05 * math.cos(3 * a + math.pi / 2)) * math.cos(a), Z + (R - d) * (1 + .05 * math.cos(3 * a + math.pi / 2)) * math.sin(a)) for a in (2 * math.pi * i / 60 for i in range(60))]; o = hull([(y0 + 20, f(.3)), (y1 - 34, f(.3))], 'A', 0); cut(o, lathe([(y0, 9), (y1, 9)], 'dark', (0, Z), 'y', 30)); add(o)
            for a, b, c, d in ((y0 + 4, y0 + 24, 5, -.5), (y1 - 38, y1 - 20, -.5, 5)): h = hull([(a, f(c)), (a + 5 if c > 0 else a + .01, f(-.5)), (b - .01 if c > 0 else b - 6, f(-.5)), (b, f(d))], 'T', 0); cut(h, lathe([(y0 - 5, 7), (y1 + 5, 7)], 'dark', (0, Z), 'y', 30)); add(bevel(h, .4, 1, 30))
            [add(lathe([(R * .9, 1.5), (R + .9, 1.5), (R + 1.3, 1.0), (R + 1.3, .02)], 'D', (0, 0), 'x', 12)) and None for _ in ()]
            for y in (y0 + 15, y1 - 31): [add(ball((R * 1.0 * math.cos(a), y, Z + R * 1.0 * math.sin(a)), 1.5, 'D', 10, (1, 1, 1))) for a in (2 * math.pi * (i + .5) / 10 for i in range(10))]
            s.tip(0, Z, 11.6, y1 - 22, y1, 6); add(lathe([(y1 - 21, 8.6), (y1 - 6, 8.6), (y1 - 5.4, 7.8), (y1 - 5.4, 6), (y1 - 16, 5.6)], 'D', (0, Z), 'y', 36, caps=False)); s.bore_(g, y1 - 15, 5.7); add(lathe([(y0 - 2, 10.6), (y0, 12.4), (y0 + 6, 12.4)], 'K', (0, Z), 'y', 40))
        else:
            e = {'tempest': 12.6, 'blitz': 14.2}[k]; add(lathe([(y0 - 3, e * .9), (y0, e + 1.4), (y0 + 9, e + 1.4), (y0 + 10, e + .4)], 'K', (0, Z), 'y', 44)); add(lathe([(y0 + 2, e + 1.5), (y0 + 2.4, e + 2.1), (y0 + 6, e + 2.1), (y0 + 6.4, e + 1.5)], 'R', (0, Z), 'y', 44)); s.tip(0, Z, e, y0 + 6, y1, 8, 1.6)
            add(lathe([(y0 + 4, e - 3.4), (y1 - 11, e - 3.4), (y1 - 10, e - 4.4), (y1 - 10, 7.2), (y0 + 14, 6.6)], 'D', (0, Z), 'y', 36, caps=False)); s.bore_(g, y0 + 15, 6.7)
            for q in (-1, 1): s.tip(q * (e + 2.2), Z - e * .62, 6.2 if k == 'tempest' else 7.4, y0 - 6, y1 - 11, 5, 1.2)
    # ── 개머리판: 뒷날개 ──
    def stock(s, g):
        N = nrm(g); yb, yf, toe, zt, hw, neck = g.stk; B = s.solidstock(g, [N(0, .60), N(.30, .60, 20), N(.66, .04, 14), N(.80, 0, 8), N(1.0, 0, 6), N(1.0, .97, 8), N(.10, 1.0, 10), N(0, .98, 2)])
        cut(B, prism(rp([N(.36, .69, 9), N(.60, .30, 10), N(.845, .30, 7), N(.845, .74, 7), N(.44, .79, 9)], 0, 5), -60, 60, 'K', 'x')); add(B); inn = [(N(.36, .78), N(.87, .60)), (N(.47, .60), N(.87, .42))]; [add(prism(taper([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1.5), b], [3.2, 6.4, 7.2]), -hw * .74, hw * .74, 'R' if i == 0 else 'K', 'x', ch=1.0)) for i, (a, b) in enumerate(inn)]
        for q in (-1, 1): add(prism(rp([N(.865, -.03, 6), N(1.012, -.03, 7), N(1.012, 1.0, 9), N(.93, 1.0, 9), N(.865, .80, 12)], 0, 5), *sorted((q * (hw + .2), q * (hw + 2.6))), 'K', 'x', ch0=(0 if q > 0 else 1), ch=(1 if q > 0 else 0))); add(prism(rp([N(.885, .03, 4), N(.995, .03, 5), N(.995, .17, 2), N(.885, .17, 2)], 0, 4), *sorted((q * (hw + 2.5), q * (hw + 3.0))), 'R', 'x'))
        for v in (.86, .70, .54, .38): [add(prism(para(*sorted((N(.90, 0)[0], N(.985, 0)[0])), N(0, v)[1] - 1.3, N(0, v)[1] + 1.3, -3, .9), *sorted((q * (hw + 2.0), q * (hw + 2.9))), 'dark', 'x')) for q in (-1, 1)]
        add(prism(rp([N(1.005, .01, 7), N(1.035, .03, 6), N(1.035, .93, 7), N(1.005, .96, 4)], 0, 4), -hw, hw, 'rub', 'x', ch=3.2)); s.hinge(g)
    # ── 드럼: 바퀴 · 브레이크 디스크와 캘리퍼 ──
    def drum(s, g, y, z, R, hw):
        k = g.key; T = k == 'blitz'; r1 = R * (.80 if T else .94)
        if T: add(lathe([(-hw + 2, r1 - 2), (-hw, r1 + 1), (-hw, R - 7), (-hw + 1.5, R - 3), (-hw + 6, R - .3), (-3, R), (3, R), (hw - 6, R - .3), (hw - 1.5, R - 3), (hw, R - 7), (hw, r1 + 1), (hw - 2, r1 - 2)], 'Y', (y, z), 'x', 96, caps=False)); [add(lathe([(q * (hw - .3), r1 + 3.4), (q * (hw + .35), r1 + 3.4), (q * (hw + .35), r1 + 5.2), (q * (hw - .3), r1 + 5.2)], 'R', (y, z), 'x', 96, caps=False)) for q in (-1, 1)]
        add(lathe([(-hw * .62, .1), (-hw * .62, r1 - 1), (hw * .62, r1 - 1), (hw * .62, .1)], 'dark', (y, z), 'x', 64, caps=False))
        for q in (-1, 1):
            X = lambda a, b: sorted((q * a, q * b))
            if T: # 바퀴살 다섯 쌍
                W = prism(circ(y, z, r1 + .6, 96), *X(hw * .66, hw - .6), 'K', 'x', ch0=(0 if q > 0 else 1.6), ch=(1.6 if q > 0 else 0)); C = []
                for i in range(5):
                    a = (72 * i + 90) * D2R; P = lambda r, t: (y + r * math.cos(a + t), z + r * math.sin(a + t)); C.append(prism(rp([P(r1 * .36, .50 * .62), P(r1 - 4, .17), P(r1 - 4, .628 * 2 - .17 - .0), P(r1 * .36, 1.2566 - .50 * .62)], 3, 4), *X(hw * .3, hw + 9), 'dark', 'x')); C.append(prism(rp([P(r1 * .52, .0 - .05), P(r1 - 4.5, -.085), P(r1 - 4.5, .085), P(r1 * .52, .05)], 1.2, 3), *X(hw * .3, hw + 9), 'dark', 'x'))
                cut(W, C); add(bevel(W, .5, 1, 30)); gl(ccw([(y + (r1 * .80) * math.cos(t), z + (r1 * .80) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 64, endpoint=False)]), hw * .64, sides=(q,), name='cell')
            else: # 구멍 뚫린 디스크
                W = lathe([(q * hw * .45, r1 * .44), (q * hw * .45, r1), (q * hw * .86, r1), (q * hw * .86, r1 * .44)], 'D', (y, z), 'x', 96, caps=False); W = prism(circ(y, z, r1, 96), *X(hw * .45, hw * .86), 'D', 'x', ch0=(0 if q > 0 else .8), ch=(.8 if q > 0 else 0)); cut(W, [prism(circ(y + r1 * rr * math.cos(a), z + r1 * rr * math.sin(a), 2.0, 14), *X(hw * .2, hw + 9), 'dark', 'x') for j, rr in enumerate((.60, .73, .86)) for a in (2 * math.pi * (i + j / 3) / 14 for i in range(14))]); add(W)
            add(lathe([(q * hw * .5, r1 * .46), (q * hw * .9, r1 * .44), (q * (hw - .4), r1 * .36), (q * (hw + .6), r1 * .2)], 'K', (y, z), 'x', 60)); add(lathe([(q * hw * .7, r1 * .22), (q * (hw + 1.6), r1 * .2), (q * (hw + 2.4), r1 * .165), (q * (hw + 2.4), .02)], 'R', (y, z), 'x', 6))
        a0, a1 = (60, 128) if not T else (62, 118); r2 = R + 2.4; # 붉은 캘리퍼: 드럼과 몸통을 잇는 덩어리
        if not T:
            P = [(y + r2 * math.cos(a * D2R), z + r2 * math.sin(a * D2R)) for a in np.linspace(a0 - 52, a1 - 52, 14)] + [(y + r1 * .60 * math.cos(a * D2R), z + r1 * .60 * math.sin(a * D2R)) for a in np.linspace(a1 - 58, a0 - 46, 10)]; C = prism(rp(P, 1.0, 2), -hw - 1.6, hw + 1.6, 'R', 'x', ch=2.4); add(C); [add(lathe([(q * (hw + 1), 4.4), (q * (hw + 2.4), 4.4), (q * (hw + 3.0), 3.8), (q * (hw + 3.0), .02)], 'K', (y + r1 * .86 * math.cos(a * D2R), z + r1 * .86 * math.sin(a * D2R)), 'x', 20)) for q in (-1, 1) for a in (24, 58)]
    def mag_pat(s, g, m, a, b): # 표창 무늬(갈매기) 창
        n = 5; p = (b - a - 6) / n; F = lambda t, w, h: ccw([m.p(t, h), m.p(t + w, h), m.p(t + w + 4.6, 0), m.p(t + w, -h), m.p(t, -h), m.p(t + 4.6, 0)]); return [F(a + 2 + p * i, p * .50, 7.4) for i in range(n)], [F(a + 2.9 + p * i, p * .50 - 1.8, 6.0) for i in range(n)]
    # ── HX9 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .90, 38, zt - 3, .50, 13)), (y0 + 8, (hw * .98, 38, zt, .48, 14)), (70, (hw, 38, zt, .48, 14)), (y1 - 26, (hw + .5, 38, zt, .50, 13)), (y1, (hw * .88, 38, zt - 4.4, .5, 12))]
    def sl_pat(s, g): return [para(100 + 12.4 * i, 107 + 12.4 * i, 57.4, 70, 7, 1.2) for i in range(4)]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (118, zb), (126, zb + 3.4), (y1 - 12, zb + 3.4), (y1, zb + 9)]
    def frame(s, g):
        super().frame(g); add(prism(rp([(-9.4, 104), (9.4, 104), (13.6, 118, 5), (13.6, 168, 4), (8, 181, 6), (-8, 181, 6), (-13.6, 168, 4), (-13.6, 118, 5)], 0, 4), 27.4, 31.4, 'R', 'z', ch=1.0)); add(prism(rp([(120, 49), (170, 49), (176, 43, 2), (168, 36.8, 2), (126, 36.8, 2)], 0, 3), -13.9, 13.9, 'K', 'x', ch=1.0)); [add(box(*sorted((q * 13.6, q * 14.3)), 130, 164, z, z + 1.4, 'R')) for q in (-1, 1) for z in (40, 44)]
    def base(s, g): add(mbase(mat='R'))
    # ── 칼 ──
    def blade(s, g):
        C, E = blade([(22, 44), (19, 88), (21, 132), (29, 172), (42, 206), (58, 232)], [(49, 44), (48, 88), (51, 132), (58, 172), (64, 202), (60, 233)], 3.2, 10, 'A', 'D', spch=3); cut(C, [prism(circ(c, z, r, 24), -20, 20, 'dark', 'x') for c, z, r in ((32.5, 66, 4.4), (32, 82, 4.0), (32.4, 97, 3.6), (33.6, 111, 3.2), (35.4, 124, 2.8))]); add(C, E)
        for q in (-1, 1): add(prism(taper([(26.4, 134), (33, 170), (46, 204)], [0, 3.4, .4]), *sorted((q * 2.9, q * 3.6)), 'R', 'x'))
        add(prism(rp([(18, 41), (53, 41), (51, 54, 3), (20, 54, 3)], 0, 3), -5.8, 5.8, 'K', 'x', ch=1.8))
    def guard(s, g): # 브레이크 캘리퍼 모양 코등이
        add(prism(rp([(0, 30, 4), (4, 42, 5), (18, 45, 4), (56, 45, 4), (68, 41, 5), (70, 29, 4), (58, 26, 4), (12, 26, 4)], 0, 5), -12, 12, 'R', 'x', ch=2.8)); [add(lathe([(q * 11, 4.6), (q * 12.9, 4.6), (q * 13.5, 4), (q * 13.5, .02)], 'K', (y, 35.5), 'x', 24)) for q in (-1, 1) for y in (22, 52)]
    def pommel(s, g):
        add(prism(rp(s.POM, 0, 4), -13, 13, 'K', 'x', ch=3)); o = lathe([(-97, 8.6), (-96, 9.6), (-84, 9.6), (-80, 11)], 'T', (7.5, 0), 'z', 40) if 0 else lathe([(-98, 9.4), (-82, 9.4), (-80, 10.6)], 'T', (0, 7.5), 'z', 40); cut(o, lathe([(-110, 7.6), (-84, 7.6)], 'dark', (0, 7.5), 'z', 32)); add(bevel(o, .4, 1, 30))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k == 'nightfall': text(R, '07', -62, 62, 20, 'inkw', 'Orbitron'); text(L, '카본 레드', -4, 76, 8, 'inkw', 'DoHyeonK') if 0 else None; text(L, '07', -58, 60, 20, 'inkw', 'Orbitron')
        if k == 'tempest': text(R, '07', -60, 63, 20, 'inkw', 'Orbitron')
        if k == 'blitz': [text(q, '07', -72, 68, 24, 'inkw', 'Orbitron') for q in (L, R)]
        if k == 'hx9': text(Side('R', ('slide', 'body')), '07', 22, 63, 8, 'inkw', 'Orbitron'); text(Side('L', ('slide', 'body')), '07', 22, 63, 8, 'inkw', 'Orbitron')
if __name__ == '__main__': Carbon.main()
