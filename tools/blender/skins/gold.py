# 황금 세트: 궁전을 소재로 한 총. 앞덮개 = 세로 홈이 난 신전 기둥 · 총구 = 왕관 · 개머리판 = 하프 · 몸통 = 부챗살 창 · 칼 = 왕의 단검
from chassis import *
def flut(hw, zb, zt, n=22, d=2.1, e=3.2, k=6):
    """세로 홈이 난 기둥 단면 (둥근 네모)"""
    P = []; cz = (zb + zt) / 2; h = (zt - zb) / 2
    for i in range(n * k): a = 2 * math.pi * i / (n * k); c, q = math.cos(a), math.sin(a); r = (abs(c) ** e + abs(q) ** e) ** (-1 / e); u = (i % k) / k; f = d * math.sin(math.pi * u) ** .7 if 0 < u else 0; P.append((c * (r * hw - f), cz + q * (r * h - f)))
    return P
def sun(cy, cz, r0, r1, a0, a1, n, g=2.6): # 부챗살 창
    O = []; W_ = (a1 - a0) / n
    for i in range(n): a, b = (a0 + W_ * i) * D2R, (a0 + W_ * (i + 1)) * D2R; e0, e1 = g / 2 / r0, g / 2 / r1; O.append(ccw(rp([(cy + r0 * math.cos(a + e0), cz + r0 * math.sin(a + e0)), (cy + r1 * math.cos(a + e1), cz + r1 * math.sin(a + e1)), (cy + r1 * 1.03 * math.cos((a + b) / 2), cz + r1 * 1.03 * math.sin((a + b) / 2)), (cy + r1 * math.cos(b - e1), cz + r1 * math.sin(b - e1)), (cy + r0 * math.cos(b - e0), cz + r0 * math.sin(b - e0))], .5, 2)))
    return O
class Gold(Theme):
    id = 'gold'; acc = '#ffc23a'; TRIG = 'I'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'I'; sights = 'K'; cheekm = 'K'; GR = 'K'; GP = 'grip'
    def pal(s):
        paint('A', 'brass', '#f2c24c', '#e6b03a', r=.2, micro='satin', wear=('#ffe9b0', .18, 1, .5), grime=('#8f5f18', .5), rub=1.1); paint('I', 'brass', '#ffe09a', '#f7d17c', r=.16, wear=('#fff4d2', .15, 1, .4), grime=('#a37328', .45), rub=1.06); paint('K', 'cerk', '#2b1a12', '#23150e', r=.16, wear=('#7a5636', .24, .3, .4), grime=('#0d0704', .5), rub=1.3); paint('W', 'cer', '#f7ecd2', '#efe0bf', r=.24, wear=('#fffaf0', .2, 0, .4), grime=('#9a7f4c', .5), rub=1.03)
        SPEC['inkw'].update(col='#f3cf7c', c2='#f3cf7c', under='#2b1a12'); SPEC['ink'].update(col='#3a2208', c2='#3a2208', under='#d89a2e')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=4.6 if not d else 3, n=5)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .86, z, zt - 3, .60, 14)), (y0 + 24, (hw, z, zt, .58, 15)), (y1 - 10, (hw, z, zt, .58, 15)), (y1 - 9, (hw + 1.8, z, zt + .6, .58, 15)), (y1 - 2, (hw + 1.8, z, zt + .6, .58, 15)), (y1, (hw + .6, z, zt - .6, .58, 14))]
    def rec_pat(s, g): k = g.key; z = g.split[-1][1]; return sun(112, z + 5, 11, 27, 8, 172, 7) if k == 'sentinel' else sun(120, z + 5, 11, 27, 8, 172, 7) if k == 'falcon' else sun(176, z + 6, 12, 33, 8, 172, 9) if k == 'blitz' else []
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[-1][1]; add(prism(rp([(y0 + 6, z - 4.6), (y1 - 2, z - 4.6), (y1 - 2, z - 1), (y0 + 6, z - 1)], 1.3, 3), -g.lhw - 1.2, g.lhw + 1.2, 'I', 'x', ch=1.0))
    def cap(s, g, a, b, big=1.0, mat='I'): # 기둥머리
        y0, y1, zb, zt, hw = g.fg; L = b - a; R = [(a, 0), (a + L * .12, 1.6), (a + L * .30, 1.6), (a + L * .36, .2), (a + L * .55, .2), (a + L * .62, 2.6), (a + L * .92, 2.6), (b, 1.6)]; o = smoothhull(R, hw, zb, zt, mat, big); cut(o, lathe([(a - 9, 10.8), (b + 9, 10.8)], 'dark', (0, g.Z), 'y', 36)); add(bevel(o, .3, 1, 30))
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; n = 20; st = [(y0 + 14, (hw - 1.4, zb + 1.4, zt - 1.4)), ((y0 + y1) / 2, (hw - 1.9, zb + 1.9, zt - 1.9)), (y1 - 18, (hw - 2.6, zb + 2.8, zt - 2.8))]; G = hull([(y, flut(*p, n)) for y, p in smooth(st, 60)], 'A', 0); cut(G, lathe([(y0 - 9, 10.8), (y1 + 9, 10.8)], 'dark', (0, Z), 'y', 36)); add(G); s.cap(g, y0, y0 + 17); s.cap(g, y1 - 24, y1 - 2, .9); add(lathe([(y1 - 6, 13.4), (y1 + 1, 13.4), (y1 + 3, 11.6), (y1 + 3, 9)], 'K', (0, Z), 'y', 44, caps=False))
        if y1 - y0 > 150: m = (y0 + y1) / 2 - 2; s.cap(g, m - 5, m + 7, .5)
    def band(s, g): y0, y1, r = g.bar; L = y1 - y0; [add(lathe([(m - 9, r + .2), (m - 8, r + 2), (m - 5, r + 2), (m - 4, r + 1), (m - 3, r + 3.4), (m + 3, r + 3.4), (m + 4, r + 1), (m + 5, r + 2), (m + 8, r + 2), (m + 9, r + .2)], 'A', (0, g.Z), seg=48)) for m in ((y0 + L * .46,) if L < 150 else (y0 + L * .30, y0 + L * .66))]
    def crown(s, Z, y0, y1, r0, r1, n=6, rb=6.2):
        """왕관 총구: 보석 띠 위로 벌어진 뾰족 잎 여섯 + 구슬"""
        L = y1 - y0; add(lathe([(y0 - 1, rb + 2.4), (y0, r0 - .6), (y0 + 3, r0 + 1.4), (y0 + 5, r0 + 1.4), (y0 + 6, r0 + .3), (y0 + 15, r0 + .5), (y0 + 16, r0 + 1.6), (y0 + 18.4, r0 + 1.6), (y0 + 19.4, r0 + .2), (y0 + 19.4, rb + 2)], 'A', (0, Z), 'y', 56, caps=False)); e = y0 + 18
        for i in range(n):
            a = 90 + 360 / n * i; h = 180 / n; P = []
            for u in np.linspace(0, 1, 8): w = h * (.98 if u < .12 else .98 - .86 * ((u - .12) / .88) ** .8); P.append((e + (y1 - 4 - e) * u, r0 + .1 + (r1 - r0) * u ** 1.5, w))
            add(plate(Z, a, P, 'A', 1.9, 9, tip=2.6)); c, q = math.cos(a * D2R), math.sin(a * D2R); add(ball((c * (r1 + 1.2), y1, Z + q * (r1 + 1.2)), 2.9, 'I', 16)); b = (a + h) * D2R; c2, q2 = math.cos(a * D2R), math.sin(a * D2R); add(xf(jewel((0, 0), 6, 2.6) if 0 else lathe([(0, 2.7), (1.2, 2.9), (2.2, 2.0), (2.6, .02)], 'I' if i % 2 else 'K', (0, 0), 'z', 6), Matrix.Translation((c2 * (r0 + .1), y0 + 10.4, Z + q2 * (r0 + .1))) @ Matrix.Rotation((90 - a) * D2R, 4, 'Y')))
        add(lathe([(y0 + 4, rb + 2.2), (y1 - 9, rb + 1.8), (y1 - 8, rb + .9), (y1 - 8, rb), (y0 + 14, rb - .5)], 'K', (0, Z), 'y', 36, caps=False)); glow(lathe([(y0 + 15, rb - .4), (y0 + 15.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
    def muz(s, g): y0, y1, R = g.muz[:3]; s.crown(g.Z, y0 - 4, y1, R + .6, R * {'sentinel': 1.62, 'falcon': 1.9, 'blitz': 1.42}[g.key], 6, rb=6.2)
    # ── 개머리판: 하프 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); O = rp([N(0, .58), N(.18, .56, 14), N(.44, .30, 30), N(.70, .03, 16), N(.84, -.02, 10), N(1.0, .0, 8), N(1.0, .98, 9), N(.10, 1.0, 8), N(0, .97, 2)], 0, 7); I = rp([N(.27, .73, 8), N(.40, .58, 24), N(.66, .19, 14), N(.80, .15, 8), N(.86, .17, 7), N(.86, .83, 7), N(.27, .83, 7)], 0, 7); B = prism(O, -hw * .86, hw * .86, 'A', 'x', ch=4.4); cut(B, prism(I, -60, 60, 'K', 'x')); add(bevel(B, .7, 2, 30)); f = prism(off(I, 3.4), -hw * .97, hw * .97, 'I', 'x', ch=1.2); cut(f, prism(off(I, .1), -60, 60, 'I', 'x')); add(f)
        for i, t in enumerate(np.linspace(.35, .80, 7)): # 하프 줄
            top = N(t, .84); q = np.array(I); lo = float(np.interp(top[0], *zip(*sorted([(a, b) for a, b in I if b < N(0, .8)[1]])))); add(rod((0, top[0], top[1]), (0, top[0], lo - 1), 1.15, 'I', 10, .1)); add(ball((0, top[0], top[1] - 1.5), 2.1, 'K', 10), ball((0, top[0], lo + 1.2), 2.1, 'K', 10))
        add(prism(rp([N(.985, .0, 8), N(1.035, .02, 8), N(1.035, .95, 9), N(.985, .99, 6)], 0, 5), -hw * .94, hw * .94, 'K', 'x', ch=3.4)); c = N(.10, .78); [add(lathe([(q * hw * .84, 8.4), (q * (hw * .84 + 2.2), 8.4), (q * (hw * .84 + 3), 7.4), (q * (hw * .84 + 2), 6.2), (q * (hw * .84 + 2), .02)], 'I', c, 'x', 40)) for q in (-1, 1)]; [add(lathe([(q * (hw * .84 + 1.8), 5), (q * (hw * .84 + 4), 3.6), (q * (hw * .84 + 4.6), .02)], 'K', c, 'x', 8)) for q in (-1, 1)]; s.hinge(g, hw * .9)
    def mag_pat(s, g, m, a, b): # 겹친 갈매기 창
        n = 5 if b - a > 60 else 3; p = (b - a - 4) / n; F = lambda t, d: ccw([m.p(t + d, 7.4 - d), m.p(t + p * .46 - d, 7.4 - d), m.p(t + p * .86 - d * 1.5, 0), m.p(t + p * .46 - d, -7.4 + d), m.p(t + d, -7.4 + d), m.p(t + p * .40 + d * 1.2, 0)]); return [F(a + 2 + p * i, 0) for i in range(n)], [F(a + 2 + p * i, .8) for i in range(n)]
    def drum(s, g, y, z, R, hw):
        add(lathe([(-hw, R - 4), (-hw + 3, R), (-hw + 8, R), (-hw + 9, R - 1.6), (hw - 9, R - 1.6), (hw - 8, R), (hw - 3, R), (hw, R - 4)], 'A', (y, z), 'x', 96))
        for q in (-1, 1):
            X = lambda a, b: sorted((q * a, q * b)); add(lathe([(q * (hw - 1), R - 6), (q * (hw + 1.4), R - 6), (q * (hw + 1.4), .02)], 'K', (y, z), 'x', 96)); add(lathe([(q * (hw - 1), R - 7), (q * (hw + 3), R - 7), (q * (hw + 3), R - 3.4), (q * (hw - 1), R - 3)], 'I', (y, z), 'x', 96, caps=False))
            for p in sun(y, z, 16, R - 9, 90, 450, 16, 2.2): add(prism(p, *X(hw + 1, hw + 3.2), 'A', 'x', ch0=(0 if q > 0 else .8), ch=(.8 if q > 0 else 0)))
            add(lathe([(q * (hw + .5), 14), (q * (hw + 4), 14), (q * (hw + 5), 12.6), (q * (hw + 4), 10), (q * (hw + 4), 8.6), (q * (hw + 6.4), 6), (q * (hw + 7), .02)], 'I', (y, z), 'x', 48)); glow(lathe([(q * (hw + 4.1), 10.4), (q * (hw + 4.6), 10.2), (q * (hw + 4.6), 8.8), (q * (hw + 4.1), 8.6)], 'x', (y, z), 'x', 48, caps=False), 'cell', 'glow_acc')
    # ── 리볼버 ──
    def cylinder(s, g, mat=None): super().cylinder(g, 'A')
    def flutes(s, g): return [xf(prism(rp([(18, -6), (62, -6), (74, 0), (62, 6), (18, 6)], 2.4, 4), 17.6, 30, 'K', 'x'), Matrix.Translation((0, 0, 60)) @ Matrix.Rotation(-60 * i * D2R, 4, 'Y')) for i in range(6)]
    def hnbarrel(s, g):
        G = hull([(y, flut(h, a, b, 18, 1.9, 2.9)) for y, h, a, b in ((108, 15.4, 35, 84.5), (150, 14.8, 35.6, 84), (206, 14.0, 37, 83))], 'A', 0); cut(G, lathe([(90, 8.6), (240, 8.6)], 'dark', (0, 60), 'y', 30)); add(G)
        for a, b in ((96.4, 110), (202, 220)): o = smoothhull([(a, .4), (a + 1.5, 1.6), (a + 4, 1.6), (a + 5, .2), (a + 8, .2), (a + 9, 2), (b - 1.4, 2), (b, 1)], 15.0 if a < 120 else 13.8, 35.4 if a < 120 else 37, 84.4 if a < 120 else 83, 'I', 1); cut(o, lathe([(a - 9, 8.6), (b + 9, 8.6)], 'dark', (0, 60), 'y', 30)); add(bevel(o, .3, 1, 30))
        add(prism(rp([(-5, 80), (-5, 85.4), (-3.4, 87), (3.4, 87), (5, 85.4), (5, 80)], .5, 2), 97, 219, 'K', 'y', ch=.6))
        with Part('root', 'barrel'): add(lathe([(94, 8.5), (222, 8.5)], 'K', (0, 60), seg=34)); s.crown(60, 214, 240, 10.4, 14.6, 5, rb=5.9)
    def hn_pat(s, g): return []
    # ── 칼: 왕의 단검 ──
    def blade(s, g): C, E = blade([(25, 44), (23, 70), (25, 110), (28, 150), (36, 196), (47, 232)], [(49, 44), (51, 70), (50, 110), (50, 150), (50, 196), (48, 233)], 3.6, 10, 'I', 'chrome', spch=3.4); cut(C, prism(rp([(33.5, 56), (39, 56), (39, 146), (36.6, 160), (33.5, 146)], 2, 4), -20, 20, 'dark', 'x')); add(C, E); add(prism(rp([(20, 41), (54, 41), (52, 49, 3), (44, 53, 4), (37, 62, 2), (30, 53, 4), (22, 49, 3)], 0, 4), -5.6, 5.6, 'A', 'x', ch=1.8))
    def guard(s, g): # 양 끝이 말려 올라간 가드
        add(horn([(0, 36, 35), (0, 14, 35), (0, -4, 39), (0, -12, 49), (0, -5, 57), (0, 3, 51)], [6.6, 6.2, 5.4, 4.4, 3.4, 2.4], 'A', sq=(1.15, .9), k=6, n=14), horn([(0, 36, 35), (0, 60, 35), (0, 76, 31), (0, 83, 21), (0, 76, 14), (0, 69, 20)], [6.6, 6.2, 5.4, 4.4, 3.4, 2.4], 'A', sq=(1.15, .9), k=6, n=14), ball((0, 3, 51), 3.4, 'I', 16), ball((0, 69, 20), 3.4, 'I', 16)); [add(lathe([(q * 5, 7), (q * 9.6, 7), (q * 10.6, 5.8), (q * 10.6, .02)], 'I', (36, 35.4), 'x', 36), lathe([(q * 10, 4.4), (q * 12.6, 3), (q * 13.2, .02)], 'K', (36, 35.4), 'x', 8)) for q in (-1, 1)]
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -12.6, 12.6, 'A', 'x', ch=3)); [add(rod((7.6 * math.cos(a), 7 + 7.6 * math.sin(a), -78), (11.4 * math.cos(a), 7 + 11.4 * math.sin(a), -94), 2.0, 'I', 10, .8), ball((11.6 * math.cos(a), 7 + 11.6 * math.sin(a), -95), 2.7, 'I', 12)) for a in (2 * math.pi * i / 6 for i in range(6))]; add(lathe([(-93, .02), (-92, 4), (-88, 6.6), (-80, 7.6)], 'K', (0, 7), 'z', 30))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('sentinel', 'falcon'): text(L, '황금', -40, 66, 13, 'ink', 'DoHyeonK')
        if k == 'blitz': text(L, '황금', -40, 74, 15, 'ink', 'DoHyeonK')
def off(P, d): # 바깥으로 넓힌 윤곽
    ar = lambda q: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))); return max((list(inset(P, d)), list(inset(P, -d))), key=ar)
def smoothhull(R, hw, zb, zt, mat, big=1.0): return hull([(y, sec(hw + e * big, zb - e * big, zt + e * big, .62, (zt - zb) * .24, .62, (zt - zb) * .24, r=5, n=5)) for y, e in R], mat, 0)
if __name__ == '__main__': Gold.main()
