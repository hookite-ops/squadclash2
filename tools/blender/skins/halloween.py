# 할로윈 세트: 호박 등과 박쥐를 소재로 한 총. 앞덮개 = 골이 진 호박 · 총구 = 이빨 난 호박 입 · 개머리판 = 박쥐 날개 · 탄창 = 삼색 사탕 · 드럼·탄약통 = 웃는 호박 등
from chassis import *
EY = 'glow_eye'
def lobes(hw, zb, zt, n=10, d=2.6, k=8, e=2.5):
    """골이 진 호박 단면"""
    P = []; cz = (zb + zt) / 2; h = (zt - zb) / 2
    for i in range(n * k): a = 2 * math.pi * (i / (n * k)) + math.pi / n; c, q = math.cos(a), math.sin(a); r = (abs(c) ** e + abs(q) ** e) ** (-1 / e); u = (i % k) / k; f = d * (1 - math.sin(math.pi * u) ** .55); P.append((c * (r * hw - f), cz + q * (r * h - f)))
    return P
def face(cy, cz, k=1.0, grin=1): # 호박 등 얼굴: 눈 둘, 코, 들쭉날쭉 웃는 입
    T = lambda P: ccw([(cy + a * k, cz + b * k) for a, b in P]); eye = [(-17, 4), (-5, 4), (-9, 15)]; return [T(eye), T([(-a, b) for a, b in eye]), T([(-3, -1.5), (3, -1.5), (0, 3.6)]), T([(-20, -3), (-13, -7), (-10.5, -3.6), (-7, -8.6), (-3.5, -9.4), (-1, -5.6), (3, -9.6), (7, -8.6), (10.5, -3.6), (13, -7), (20, -3), (15, -12), (8, -16.6), (5.5, -12.8), (2.4, -17.6), (-3.4, -17.6), (-6, -13), (-9, -16.2), (-15, -12)])]
def bat(cy, cz, k=1.0): P = [(0, 5), (1.6, 8), (2.4, 5), (5, 4), (9, 8), (17, 9), (14, 4), (13.4, -1), (10, 0), (7.4, -3.4), (4, -1.4), (0, -6.4)]; return ccw([(cy + a * k, cz + b * k) for a, b in P + [(-a, b) for a, b in P[::-1][1:-1]]])
class Halloween(Theme):
    id = 'halloween'; acc = '#ff7a10'; TRIG = 'K2'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#3b1f5c', '#311a4e', r=.34, micro='satin', wear=('#8d6fb4', .26, .05, .4), grime=('#10071c', .5), rub=1.18); paint('O', 'cer', '#f58416', '#e06f0c', r=.36, micro='peel', wear=('#ffd08a', .22, 0, .45), grime=('#7a2c04', .55), rub=1.1); paint('K', 'cerk', '#1c1129', '#170e22', r=.36, wear=('#67508a', .28, .2, .4), grime=('#07040c', .5), rub=1.3); paint('K2', 'gm2', '#4d3a66', '#45345c', r=.34, m=.5, wear=('#a58fc6', .22, .9, .5), grime=('#150d20', .55), rub=1.16)
        paint('G', 'cer', '#5f9a3a', '#4c8230', r=.5, micro='poly', wear=('#c3e69a', .24, 0, .45), grime=('#1f3a10', .5)); paint('W', 'cer', '#fff4dc', '#f4e4c2', r=.38, wear=('#ffffff', .2, 0, .4), grime=('#a8844a', .45)); paint('Y', 'cer', '#ffc53a', '#f5b224', r=.36, wear=('#fff0c0', .2, 0, .4), grime=('#8a5408', .5)); SPEC['ink'].update(col='#ff9a2e', c2='#ff9a2e', under='#311a4e')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=5 if not d else 3.4, n=5)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .86, z, zt - 3, .58, 15)), (y0 + 24, (hw, z, zt, .57, 16)), (y1 - 12, (hw, z, zt, .57, 16)), (y1, (hw * .94, z, zt - 1.6, .57, 15))]
    PB = {'tempest': [(140, 73, .78), (163, 80, .42)], 'hail': [(2, 82, .95)], 'storm': []}
    def rec_pat(s, g): return [bat(*p) for p in s.PB.get(g.key, [])]
    def belly(s, g): # 톱니처럼 물린 이빨 띠
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; n = int((y1 - y0 - 16) / 12); P = [(y0 + 8, z - 1), (y0 + 8, z - 3.5)]
        for i in range(n): a = y0 + 8 + 12 * i; P += [(a + 6, z - 11), (a + 12, z - 3.5)]
        P += [(y0 + 8 + 12 * n, z - 1)]; add(prism(P, -g.lhw - 1.1, g.lhw + 1.1, 'O', 'x', ch=.8))
    def squash(s, Z, y0, y1, hw, zb, zt, n=10, d=2.6, bulge=.10, mat='O', bore=11, ends=True):
        """호박: 가운데가 볼록하고 양 끝이 오므라든 골진 몸"""
        cz = (zb + zt) / 2; R = []
        for u in np.linspace(0, 1, 15): k = (1 - bulge) + bulge * math.sin(math.pi * u) ** .6 * 1.0; k *= (min(1, .80 + u / .07 * .20)) * min(1, .76 + (1 - u) / .09 * .24) if ends else 1; h = (zt - zb) / 2 * k; R.append((y0 + (y1 - y0) * u, lobes(hw * k, cz - h, cz + h, n, d * k)))
        o = hull(R, mat, 0); cut(o, lathe([(y0 - 9, bore), (y1 + 9, bore)], 'dark', (0, Z), 'y', 36)); add(o); return o
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; L = y1 - y0; n = 3 if L > 220 else 2; p = L / n
        for i in range(n): s.squash(Z, y0 + p * i + (1 if i else 0), y0 + p * (i + 1) - 1, hw + 1.2, zb - .6, zt - .2, 10, 3.0, .09)
        add(lathe([(y0, 10), (y1 - 2, 10)], 'K', (0, Z), 'y', 32)); [glow(lathe([(y0 + p * i - 2.6, 13), (y0 + p * i - 2.5, 14.6), (y0 + p * i + 2.5, 14.6), (y0 + p * i + 2.6, 13)], 'x', (0, Z), 'y', 32, caps=False), 'core', 'glow_acc') for i in range(1, n)]
        s.leaf(Z, y1 - 2, 12.4)
    def leaf(s, Z, y, r, n=6): # 꼭지 잎
        for i in range(n): a = 90 + 360 / n * i; add(plate(Z, a, [(y + 3, r * .8, 30), (y + 1, r * 1.0, 29), (y - 5, r * 1.24, 24), (y - 11, r * 1.36, 13), (y - 16, r * 1.3, 3)], 'G', 1.5, 7))
        add(lathe([(y - 1, r * .9), (y + 3, r * .98), (y + 8, r * .86), (y + 11, r * .88), (y + 11, 8)], 'G', (0, Z), 'y', 6 * 5, caps=False))
    def band(s, g): # 감긴 덩굴
        y0, y1, r = g.bar; L = y1 - y0
        if L < 50: return
        a0, a1 = y0 + L * .22, y0 + L * .78; P = [((r + 1.3) * math.cos(t), a0 + (a1 - a0) * u, g.Z + (r + 1.3) * math.sin(t)) for u in np.linspace(0, 1, 40) for t in (u * 2 * math.pi * 1.6,)]; add(horn(P, [1.0 + 1.1 * math.sin(math.pi * (.15 + .8 * i / 39)) for i in range(40)], 'G', k=1, n=8))
        for u, sgn in ((.30, 1), (.72, -1)): t = u * 2 * math.pi * 1.6; c, q = math.cos(t), math.sin(t); add(plate(g.Z, math.degrees(t), [(a0 + (a1 - a0) * u - 1, r + 1.6, 4), (a0 + (a1 - a0) * u + 5 * sgn, r + 3.4, 30), (a0 + (a1 - a0) * u + 11 * sgn, r + 4.6, 22), (a0 + (a1 - a0) * u + 17 * sgn, r + 4.4, 2)], 'G', 1.2, 7))
    def jaw(s, Z, y0, y1, r, rb=6.2, n=9):
        """호박 입 총구: 불룩한 호박 앞에 톱니 이빨, 속에서 불빛"""
        L = y1 - y0; s.squash(Z, y0, y1 - 7, r, Z - r, Z + r, 9, 2.2, .26, bore=r - 3.6); add(lathe([(y0 - 2, r * .6), (y0 + 2, r * .82), (y0 + 5, r * .82)], 'G', (0, Z), 'y', 30)); glow(lathe([(y1 - 16, r - 3.4), (y1 - 15.9, rb + 2)], 'x', (0, Z), 'y', 40, caps=False), 'core', 'glow_acc'); add(lathe([(y0, rb + 2.4), (y1 - 4, rb + 2.2), (y1 - 3, rb + 1.2), (y1 - 3, rb), (y0 + 10, rb - .6)], 'K', (0, Z), 'y', 34, caps=False)); glow(lathe([(y0 + 11, rb - .5), (y0 + 11.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        rr = r * .78
        for i in range(n): a = 90 + 360 / n * i; add(plate(Z, a, [(y1 - 11, rr - .4, 180 / n * .96), (y1 - 6, rr + .2, 180 / n * .9), (y1 + 2.4, rr - 2.4, 1.0)], 'W', 1.7, 5))
    def muz(s, g): y0, y1, R = g.muz[:3]; s.jaw(g.Z, y0 - 1, y1 + 2, R * {'tempest': 1.20, 'hail': 1.36, 'storm': 1.32}.get(g.key, 1.2))
    # ── 개머리판: 박쥐 날개 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); r0 = N(.13, .80); tips = [N(.93, 1.0), N(.95, .60), N(.93, .24), N(.82, .02)]; low = N(.30, .46); E = [r0, N(.42, .985), tips[0]]
        def scal(a, b, dip, m=8): a, b = np.array(a), np.array(b); c = (a + b) / 2 + (np.array(r0) - (a + b) / 2) * dip; return [tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * c + t * t * b) for t in np.linspace(0, 1, m)]
        out = E + scal(tips[0], tips[1], .22)[1:] + scal(tips[1], tips[2], .22)[1:] + scal(tips[2], tips[3], .26)[1:] + scal(tips[3], low, .34)[1:] + [N(.13, .60)]; add(prism(ccw(out), -hw * .34, hw * .34, 'O', 'x', ch=.8))
        def bone(a, b, w0, w1, h, mat='A', bow=0): a, b = np.array(a), np.array(b); d = b - a; m = np.array([-d[1], d[0]]) / np.linalg.norm(d); pts = [tuple(a + d * u + m * bow * math.sin(math.pi * u)) for u in np.linspace(0, 1, 9)]; add(prism(taper(pts, [w0 + (w1 - w0) * u for u in np.linspace(0, 1, 9)]), -h, h, mat, 'x', ch=1.2))
        bone(r0, N(.975, .97), 17, 9, hw * .86, 'A', -3); [bone(r0, t, 9, 4.6, hw * .58, 'A', b) for t, b in ((N(.975, .60), 3), (N(.965, .22), 5), (N(.84, .0), 7))]; bone(N(.10, .74), low, 13, 5, hw * .62, 'A', 4); add(prism(rp([N(0, .58), N(.10, .56, 7), N(.20, .66, 8), N(.20, .95, 8), N(.12, 1.0, 6), N(0, .99)], 0, 5), -hw + .3, hw - .3, 'A', 'x', ch=3)); [add(lathe([(q * (hw - .8), 7.4), (q * (hw + 1.4), 7.4), (q * (hw + 2.2), 6.2), (q * (hw + 2.2), .02)], 'O', N(.10, .78), 'x', 36)) for q in (-1, 1)]
        add(horn([(0, *N(.90, .97)), (0, *N(.88, 1.10)), (0, *N(.83, 1.17))], [4.6, 3.4, .5], 'W', k=4, n=12)) if not g.cheek else None; add(prism(rp([N(.955, .10, 8), N(1.02, .06, 8), N(1.02, .97, 9), N(.955, 1.0, 7)], 0, 5), -hw * .9, hw * .9, 'K', 'x', ch=3.4)); s.hinge(g)
    # ── 탄창: 삼색 사탕 ──
    def magbody(s, g, m, a, b): # 어두운 틀 + 흰·주황·노랑 세 단 + 눈 모양 창
        add(m.seg(0, m.L - 6, mat=s.K, ch=1.0, r=3.2)); cut(GROUPS[('mag', 'body')][-1], m.seg(-6, 9, dh=-2.4, dd=-2.6, mat='dark', ch=0, n=1)); add(m.seg(m.L - 9, m.L, dh=1.5, dd=2.2, mat='K2', ch=2.0, n=1, r=3.4)); L = m.L - 10 - a; e = a; pats, lit = s.mag_pat(g, m, a + L * .34, a + L * .70)
        for u, mt in ((.34, 'W'), (.70, 'O'), (1.0, 'Y')):
            P = m.seg(e + .5, a + L * u - .5, dh=1.7, dd=1.0, mat=mt, ch=1.5, r=2.6); add(P); e = a + L * u
            if mt == 'O': thru(P, pats, s.K, x0=m.hw - .6); bevel(P, .4, 1, 30)
        for p in lit: gl(p, m.hw + .5, name='cell')
    def mag_pat(s, g, m, a, b): # 호박 눈·입 창
        n = 2 if b - a > 24 else 1; p = (b - a - 3) / n; F = lambda c, k: ccw([m.p(c - 5 * k, 0), m.p(c + 5 * k, 7.4 * k), m.p(c + 5 * k, -7.4 * k)]); return [F(a + 1.5 + p * (i + .5), 1) for i in range(n)], [F(a + 1.5 + p * (i + .5), .76) for i in range(n)]
    def pumpkin(s, y, z, R, hw, k): # 옆면에 얼굴이 뚫린 호박 등
        n = 11; prof = [(x, math.sqrt(max(0, 1 - (x / (hw + 7)) ** 2)) ** .8 * R) for x in np.linspace(-hw - 5, hw + 5, 19)]; G = []
        for x, r in prof: G.append([(x, y + (r - 3.0 * (r / R) * (1 - abs(math.sin(a * n / 2)) ** .5)) * math.cos(a), z + (r - 3.0 * (r / R) * (1 - abs(math.sin(a * n / 2)) ** .5)) * math.sin(a)) for a in (2 * math.pi * j / (n * 9) for j in range(n * 9))])
        o = loft(G, 'O', 'pumpkin'); F = face(y, z + .5, k); cut(o, [prism(p, *sorted((q * (hw - 5), q * (hw + 30))), 'dark', 'x') for p in F for q in (-1, 1)]); add(o)
        for q in (-1, 1): [glow(prism(inset(p, .25), *sorted((q * (hw - 5), q * (hw - 3))), 'x', 'x'), 'cell', 'glow_acc') for p in F]
    def drum(s, g, y, z, R, hw): s.pumpkin(y, z, R, hw + 2, R / 27)
    def mag(s, g):
        if g.key != 'storm': return super().mag(g)
        y, z = 154, -33; add(prism(rp([(118, 30), (190, 30), (190, 14), (176, 2), (132, 2), (118, 14)], 3, 3), -22, 22, 'K', 'x', ch=2)); s.pumpkin(y, z, 46, 21, 1.55); add(prism(rp([(120, 26), (190, 26), (190, 46), (120, 46)], 2, 3), -14, 14, s.M2, 'x', ch=1.4)); [add(*slug((-10, 132 + 12 * i, 48.4), (1, 0, 0), 3.8, 24)) for i in range(4)]; [add(plate(0, 0, [(0, 1, 1), (1, 1, 1)], 'G')) for _ in ()]
        for i in range(7): a = 2 * math.pi * i / 7; add(horn([(0, y, 8), (11 * math.cos(a), y + 15 * math.sin(a), 11), (21 * math.cos(a), y + 31 * math.sin(a), 5), (25 * math.cos(a), y + 40 * math.sin(a), -4)], [5, 5.4, 3.8, .4], 'G', sq=(1.3, .42), k=4, n=12))
    # ── 리볼버 ──
    def cylinder(s, g, mat=None):
        super().cylinder(g, 'O')
    def hnpanel(s, g): W_ = prism(rp([(-26.4, 39), (-26.4, 54), (-18, 68), (-6, 78), (11.6, 79.6), (11.6, 42), (4, 36), (-22, 36)], 4, 4), -16.4, 16.4, 'A', 'x', ch=2.6); cut(W_, box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(W_); add(prism(rp([(85, 79), (97, 79), (97, 32), (90, 31), (85, 38)], 2, 3), -15, 15, 'A', 'x', ch=2))
    def hnbarrel(s, g):
        Z = 60; s.squash(Z, 97, 158, 17.4, 33.5, 86.2, 9, 2.8, .10, bore=8.6); s.squash(Z, 159, 214, 16.2, 35, 85, 9, 2.6, .12, bore=8.6); glow(lathe([(155, 12), (155.1, 13.4), (161.9, 13.4), (162, 12)], 'x', (0, Z), 'y', 32, caps=False), 'core', 'glow_acc'); add(prism(rp([(-4.6, 78), (-4.6, 85.6), (-3.2, 87), (3.2, 87), (4.6, 85.6), (4.6, 78)], .5, 2), 97, 220, 'K', 'y', ch=.6))
        with Part('root', 'barrel'): add(lathe([(94, 8.5), (222, 8.5)], 'K', (0, Z), seg=34)); s.leaf(Z, 213, 12); s.jaw(Z, 216, 243, 13.4, 5.9, 8)
    # ── 칼: 박쥐 날개 날 ──
    def blade(s, g):
        C, E = blade([(27, 44), (22, 74), (12, 92), (24, 104), (23, 128), (15, 148), (29, 160), (36, 190), (57, 232)], [(48, 44), (52, 78), (53, 92), (54, 104), (57, 128), (60, 148), (61, 160), (63, 190), (61, 234)], 3.3, 9, 'A', 'chrome', k=1, spch=2.6); cut(C, prism(bat(39, 84, .62), -20, 20, 'dark', 'x')); add(C, E); [gl(taper([(36, 108), (36, 130), (40, 156), (47, 190)], [0, 2.4, 2.2, 0]), 3.2, name='edge')]; add(prism(rp([(20, 41), (54, 41), (52, 51, 4), (22, 51, 4)], 0, 4), -5.8, 5.8, 'O', 'x', ch=1.8))
    def guard(s, g): B = bat(36, 35.5, 2.15); add(prism([(a, 35.5 + (b - 35.5) * .62) for a, b in B], -9.6, 9.6, 'O', 'x', ch=1.8))
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -12.6, 12.6, 'K', 'x', ch=3)); G = [[((1 - .22 * abs(math.cos(a * 4)) ** 3) * r * math.cos(a), 7 + (1 - .22 * abs(math.cos(a * 4)) ** 3) * r * math.sin(a), z) for a in (2 * math.pi * j / 64 for j in range(64))] for z, r in ((-76, 6), (-78, 10), (-84, 12.6), (-91, 11.4), (-95.5, 6))]; add(loft(G, 'O', 'gourd')); add(lathe([(-101, 2), (-95, 3)], 'G', (0, 7), 'z', 8))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k == 'tempest': text(L, '할로윈', -42, 82, 9, 'ink', 'DoHyeonK') if 0 else None
        if k == 'storm': text(L, '할로윈', 156, 67, 13, 'ink', 'DoHyeonK'); text(R, '할로윈', 20, 68, 11, 'ink', 'DoHyeonK')
if __name__ == '__main__': Halloween.main()
