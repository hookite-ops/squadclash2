# 오리온 성좌 세트: 밤하늘의 사냥꾼과 황동 천문 기구를 소재로 한 총. 앞덮개 = 별과 별을 잇는 황금 뼈대 · 총구 = 여덟 갈래 별 · 개머리판 = 사냥꾼의 활 · 소음기 = 접이식 망원경 · 칼 = 별똥별 단검
from chassis import *
EY = 'glow_eye'
def star(cy, cz, R, n=4, k=.30, rot=90): return ccw([(cy + (R if i % 2 == 0 else R * k) * math.cos((rot + 180 / n * i) * D2R), cz + (R if i % 2 == 0 else R * k) * math.sin((rot + 180 / n * i) * D2R)) for i in range(2 * n)])
class Orion(Theme):
    id = 'orion'; acc = '#5aa4ff'; TRIG = 'I'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'I'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#1b3f96', '#122c72', r=.2, micro='stars', wear=('#8fb0ee', .14, .1, .4), grime=('#050d26', .4), rub=1.12); SPEC['A'].update(c3='#3a5fc4'); paint('K', 'cerk', '#0e1a3c', '#0b1531', r=.34, wear=('#5c77b8', .26, .3, .45), grime=('#04081a', .5), rub=1.28); paint('I', 'brass', '#e6bd62', '#d2a548', r=.2, m=1, wear=('#fff0c4', .2, 1, .45), grime=('#5a3f12', .6), rub=1.1); paint('W', 'cer', '#eef1f8', '#e0e5f0', r=.26, wear=('#ffffff', .2, 0, .4), grime=('#7f8aa6', .5), rub=1.02); SPEC['ink'].update(col='#e6bd62', c2='#e6bd62', under='#122c72')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=3.0 if not d else 2.2, n=4)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .86, z, zt - 3, .58, 13)), (y0 + 22, (hw, z, zt, .56, 14)), (y1 - 22, (hw, z, zt, .56, 14)), (y1, (hw * .92, z, zt - 2, .58, 13))]
    OR = {'titan': (150, 73, 1.0), 'falcon': (132, 74, .92), 'wasp': (-36, 67, .68)}  # 오리온자리를 새긴 자리
    def rec_pat(s, g):
        if g.key not in s.OR: return []
        cy, cz, k = s.OR[g.key]; P = [(22, 9), (18, -7.5), (4, 1.8), (0, 0), (-4, -1.8), (-20, 8), (-23, -8.5)]; P = [(cy + a * k, cz + b * k) for a, b in P]; L = [(0, 1), (0, 2), (1, 4), (2, 3), (3, 4), (2, 5), (4, 6), (5, 6)]; o = []
        for a, b in L: u, v = np.array(P[a]), np.array(P[b]); d = (v - u) / np.linalg.norm(v - u); m = np.array([-d[1], d[0]]) * .55; e = 3.0 if np.linalg.norm(v - u) > 8 else 1.3; u2, v2 = u + d * e, v - d * e; o.append(ccw([tuple(u2 + m), tuple(v2 + m), tuple(v2 - m), tuple(u2 - m)]))
        return o
    def upper(s, g):
        U = super().upper(g); hw = g.rc[4]
        if g.key in s.OR: cy, cz, k = s.OR[g.key]; [add(prism(star(cy + a * k, cz + b * k, r), *sorted((q * (hw - 2.4), q * (hw + .5))), 'I', 'x', ch=(.5 if q > 0 else 0), ch0=(.5 if q < 0 else 0))) for a, b, r in ((22, 9, 4.4), (18, -7.5, 3.4), (4, 1.8, 2.3), (0, 0, 2.3), (-4, -1.8, 2.3), (-20, 8, 3.2), (-23, -8.5, 4.4)) for q in (-1, 1)]
        return U
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[-1][1]; add(prism(rp([(y0 + 8, z - 5), (y1 - 3, z - 5), (y1 - 3, z - 1), (y0 + 8, z - 1)], .8, 2), -g.lhw - 1.1, g.lhw + 1.1, 'I', 'x', ch=1.2))
    def fore(s, g):
        """별(마디)과 별을 잇는 황금 막대로 짠 뼈대 속에 밤하늘 통"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; h = zt - zb; L = y1 - y0; c = s.hull([(y0, (hw * .72, zb + 4, zt - 2, .6, 12, .6, 12)), (y1 - 10, (hw * .72, zb + 4, zt - 2, .6, 12, .6, 12)), (y1, (hw * .58, zb + 9, zt - 7, .6, 10, .6, 10))], 'A', 0); cut(c, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(bevel(c, .6, 1, 30)); n = 6 if L > 220 else 5; p = (L - 22) / (n - 1); top, bot = zt - 13, zb + 9
        N_ = [(y0 + 11 + p * i, top if i % 2 == 0 else bot) for i in range(n)]
        for q in (-1, 1):
            x = q * hw * .96; X = lambda a, b: sorted((q * a, q * b))
            for (a, b), (c_, d) in zip(N_, N_[1:]): add(rod((x, a, b), (x, c_, d), 2.1, 'I', 14, .2))
            for a, b in ((0, 2), (2, 4), (1, 3), (3, 5)):
                if b < n: add(rod((x, *N_[a]), (x, *N_[b]), 1.5, 'I', 12, .2))
            for i, (a, b) in enumerate(N_): R = 8.2 if i % 3 == 0 else 6.6; add(rod((q * hw * .60, a, b), (x, a, b), 2.6, 'I', 14, .2), lathe([(q * hw * .84, 4.6), (q * hw * .90, 5.6), (q * hw * 1.0, 5.6), (q * hw * 1.06, 4.6), (q * hw * 1.06, .02)], 'I', (a, b), 'x', 28)); add(prism(star(a, b, R), *X(hw * .88, hw * 1.02), 'I', 'x', ch=.8)); glow(prism(star(a, b, 3.9, 4, .42), *X(hw * 1.02, hw * 1.075), 'x', 'x'), 'core', 'glow_acc')
        for y, w in ((y0 + 3, 6), (y1 - 8, 4)): b = s.hull([(y - w / 2, (hw * .86, zb + 1, zt - .4, .6, 12, .6, 12)), (y + w / 2, (hw * .86, zb + 1, zt - .4, .6, 12, .6, 12))], 'I', 0); cut(b, s.hull([(y - 9, (hw * .66, zb + 7, zt - 5, .6, 10, .6, 10)), (y + 9, (hw * .66, zb + 7, zt - 5, .6, 10, .6, 10))], 'dark', 0)); add(bevel(b, .9, 2, 30))
        add(lathe([(y0, 9.4), (y1 - 1, 9.4), (y1, 12), (y1 + 4, 12), (y1 + 5, 10)], 'I', (0, Z), 'y', 40))
    def barrel(s, g): # 총열: 마디마다 굵기가 줄어드는 망원경
        super().barrel(g)
    def band(s, g):
        y0, y1, r = g.bar; L = y1 - y0
        if L < 50: return
        M = (y0 + L * .5,) if L < 150 else (y0 + L * .25, y0 + L * .5, y0 + L * .75)
        for i, m in enumerate(M): add(lathe([(m - 9, r + .2), (m - 8, r + 3.2), (m - 5, r + 3.2), (m - 4, r + 1.8), (m + 5, r + 1.8), (m + 6, r + .2)], 'I', (0, g.Z), seg=44))
    def compass(s, Z, y0, y1, r, R, rb=6.2):
        """여덟 갈래 별 총구: 앞으로 젖혀진 긴 잎 넷 + 짧은 잎 넷"""
        L = y1 - y0; add(lathe([(y0 - 2, r * .82), (y0, r + .8), (y0 + 4, r + 1.6), (y0 + 8, r + .6), (y0 + 9, r - 1), (y0 + L * .5, rb + 3.0), (y1 - 2, rb + 2.2), (y1, rb + 1.2), (y1, rb), (y0 + 10, rb - .6)], 'K', (0, Z), 'y', 44, caps=False)); glow(lathe([(y0 + 11, rb - .5), (y0 + 11.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); add(torus((0, y0 + L * .42, Z), rb + 5.2, 1.9, 'I', 'y', 48, 10))
        for i in range(8):
            lo = i % 2 == 0; a = 90 + 45 * i; RR = R if lo else R * .70; P = ccw([(-3.6 if lo else -2.7, rb + 1.6), (0, RR), (3.6 if lo else 2.7, rb + 1.6)]); w = 5.4 if lo else 4.0; G = [[(x * k, dy + (z - rb) * .44, z) for x, dy, z in ((-w, 0, rb + 1.4), (0, 3.4, rb + 1.4), (w, 0, rb + 1.4), (0, -2.0, rb + 1.4))] for k in (1,)]; tip = (0, (RR - rb) * .44 + .6, RR); V = G[0] + [tip]; o = kit.mesh(V, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], 'I' if lo else 'W', 'ray'); xf(o, Matrix.Translation((0, y0 + L * .40, Z)) @ Matrix.Rotation(-(a - 90) * D2R, 4, 'Y')); add(bevel(o, .35, 1, 12))
    def muz(s, g): y0, y1, R = g.muz[:3]; s.compass(g.Z, y0, y1, R * .86, R * {'falcon': 2.3, 'wasp': 2.1}.get(g.key, 2.1))
    # ── 개머리판: 사냥꾼의 활 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); add(prism([N(0, .58), N(.12, .58), N(.20, .70), N(.20, .96), N(.12, 1.0), N(0, .99)], -hw + .5, hw - .5, 'K', 'x', ch=(3.4, 2.8), ch0=(3.4, 2.8))); add(prism(rp([N(.165, .66), N(.215, .66), N(.215, 1.0), N(.165, 1.0)], 1.2, 3), -hw - .4, hw + .4, 'I', 'x', ch=1.6))
        r = 7.6; zc = N(0, .84)[1]; ye = N(.97, 0)[0]; add(rod((0, N(.18, 0)[0], zc), (0, ye, zc), r, 'A', 36, .4)); [add(lathe([(N(u, 0)[0] - 5, r - .2), (N(u, 0)[0] - 4, r + 1.5), (N(u, 0)[0] + 4, r + 1.5), (N(u, 0)[0] + 5, r - .2)], 'I', (0, zc), 'y', 40, caps=False)) for u in (.34, .60, .88)]     # 화살대 = 뺨 닿는 관
        LB = [N(.56, .47), N(.585, .62), N(.66, .76), N(.80, .87), N(.93, .93), N(1.005, 1.0)]; LT = [N(.56, .47), N(.585, .32), N(.66, .18), N(.80, .07), N(.93, .015), N(1.005, -.045)]; [add(horn([(0, *p) for p in P], [6.0, 5.8, 5.0, 4.0, 3.2, 2.6], 'I', k=6, n=14, sq=(1.15, 1))) for P in (LB, LT)]
        gq = N(.56, .47); add(prism(rp([(gq[0] - 9, gq[1] - 15), (gq[0] + 9, gq[1] - 15), (gq[0] + 9, gq[1] + 15), (gq[0] - 9, gq[1] + 15)], 4, 4), -8.6, 8.6, 'K', 'x', ch=(3, 2.4), ch0=(3, 2.4))); [add(prism(star(*gq, 7.0), *sorted((q * 8, q * 9.6)), 'I', 'x', ch=.5)) for q in (-1, 1)]; add(prism(ccw([(gq[0] + 7, gq[1] + 7), (gq[0] + 7, gq[1] - 5), N(.155, .62), N(.155, .78)]), -5.2, 5.2, 'K', 'x', ch=(2.4, 2.4), ch0=(2.4, 2.4)))
        glow(rod((0, *N(.955, .05)), (0, *N(.955, .78)), 1.3, 'x', 10, .1), 'core', 'glow_acc')                                                                                     # 활시위
        add(prism(rp([N(.985, -.03, 7), N(1.04, -.02, 7), N(1.04, .97, 8), N(.985, 1.01, 7)], 0, 4), -hw * .86, hw * .86, 'rub', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 오리온의 허리띠: 별 셋
        n = 3 if b - a > 60 else 1; p = (b - a) / n; F = lambda c, d: ccw([m.p(c + (v - 0), (y)) for v, y in star(0, 0, min(8.0, p * .44) - d, 4, .36, 0)]); return [F(a + p * (i + .5), 0) for i in range(n)], [F(a + p * (i + .5), 1.3) for i in range(n)]
    # ── 위스퍼: 소음기 = 천체 망원경 ──
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def slide(s, g): super().slide(g); hw = g.sl[4]; [add(prism(star(124 + a, 61.5 + b, r), *sorted((q * (hw - 2.4), q * (hw + .5))), 'I', 'x', ch=(.4 if q > 0 else 0), ch0=(.4 if q < 0 else 0))) for a, b, r in ((9, 1.6, 3.6), (0, 0, 3.6), (-9, -1.6, 3.6)) for q in (-1, 1)]
    def can(s, g):
        y0, y1, R = g.muz[:3]; Z = g.Z; J = [(163, 206, 15.4, 'A'), (203, 246, 13.4, 'I'), (243, 284, 11.5, 'A')]
        for a, b, r, m in J: add(lathe([(a, r - 2), (a + .8, r), (b - .8, r), (b, r - 1.2), (b, r - 4)], m, (0, Z), 'y', 56)); add(lathe([(b - 7, r - .2), (b - 6.4, r + 1.1), (b - .8, r + 1.1), (b, r + .3), (b, r - 3)], 'I' if m == 'A' else 'K', (0, Z), 'y', 56, caps=False))
        add(lathe([(281, 9), (282, 10), (296, 10.6), (304, 13.2), (315, 13.2), (316.4, 12.2), (316.4, 6.6), (308, 5.6)], 'K', (0, Z), 'y', 56, caps=False)); add(lathe([(304, 13), (304.6, 14.0), (309, 14.0), (309.6, 13)], 'I', (0, Z), 'y', 56, caps=False)); glow(lathe([(308.4, 5.7), (308.5, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); glow(lathe([(206.6, 13.45), (207, 14.0), (209, 14.0), (209.4, 13.45)], 'x', (0, Z), 'y', 50, caps=False), 'core', 'glow_acc')
    # ── 칼: 별똥별 단검 ──
    def blade(s, g):
        C, E = blade([(28, 44), (26, 70), (25, 130), (29, 190), (37.4, 238)], [(46, 44), (48, 70), (49, 130), (45.4, 190), (38.2, 239)], 4.2, 8, 'A', 'I', k=3, spch=6.0); H = [(37, 74, 4.6), (37, 96, 3.9), (37, 116, 3.3), (37, 134, 2.7)]; cut(C, [prism(star(a, b, r * 1.5, 4, .42), -20, 20, 'dark', 'x') for a, b, r in H]); add(C, E); glow(rod((0, 37, 64), (0, 37, 146), 1.7, 'x', 12, .1), 'edge', 'glow_acc'); add(prism(rp([(25, 41), (49, 41), (47, 50), (37, 58), (27, 50)], .5, 2), -6.0, 6.0, 'I', 'x', ch=(2.4, 2), ch0=(2.4, 2)))
    def guard(s, g): # 초승달 가드
        [add(horn([(0, 37, 34), (0, 37 + 18 * q, 35.5), (0, 37 + 34 * q, 42), (0, 37 + 43 * q, 54), (0, 37 + 44 * q, 66)], [7.4, 7.0, 5.4, 3.2, .5], 'I', k=6, n=14, sq=(1.25, 1))) for q in (-1, 1)]; add(prism(rp([(14, 29), (60, 29), (58, 38), (16, 38)], 2, 3), -8.6, 8.6, 'K', 'x', ch=2))
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -12.6, 12.6, 'K', 'x', ch=3)); [add(prism([(a, b - 84) for a, b in star(7, 0, 13 - i, 4, .36)], -4.6 - i * 1.6, 4.6 + i * 1.6, 'I', 'x', ch=(2.4, 2.4), ch0=(2.4, 2.4))) for i in (0,)]
    def detail(s, g): pass
if __name__ == '__main__': Orion.main()
