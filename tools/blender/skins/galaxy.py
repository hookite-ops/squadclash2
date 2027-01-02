# 은하 세트: 우주선과 행성 궤도를 소재로 한 총. 앞덮개 = 총열을 도는 궤도 고리와 행성 · 소음기 = 로켓 · 총구 = 분사구 · 드럼 = 고리 두른 행성 · 개머리판 = 우주선 꼬리 날개 · 몸통 = 별하늘
from chassis import *
EY = 'glow_eye'
def star4(cy, cz, r, k=.22, rot=90): return ccw([(cy + (r if i % 2 == 0 else r * k) * math.cos((rot + 45 * i) * D2R), cz + (r if i % 2 == 0 else r * k) * math.sin((rot + 45 * i) * D2R)) for i in range(8)])
class Galaxy(Theme):
    id = 'galaxy'; acc = '#8a3cff'; TRIG = 'I'; LO = 'K'; W = 'W'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#3a1d86', '#240f5e', r=.2, micro='stars', wear=('#b79cf0', .14, .1, .4), grime=('#0d0526', .4), rub=1.1); SPEC['A'].update(c3='#8a2f9e'); paint('W', 'cer', '#e9e6f6', '#dcd7ee', r=.26, wear=('#ffffff', .22, 0, .35), grime=('#8d84b0', .45), rub=1.03); paint('K', 'cerk', '#1a1233', '#150e2a', r=.28, wear=('#6d5f9c', .26, .3, .4), grime=('#070410', .5), rub=1.25); paint('K2', 'gm2', '#4b3a7c', '#43336f', r=.28, m=.7, wear=('#b9a8ea', .22, 1, .5), grime=('#150e2a', .55), rub=1.16)
        paint('I', 'brass', '#d9b8ff', '#c79dfb', r=.2, m=.9, wear=('#ffffff', .16, 1, .4), grime=('#4b2f7c', .5)); paint('P1', 'cer', '#ff8ad0', '#f26bbb', r=.32, wear=('#ffe0f2', .2, 0, .4), grime=('#8a2a62', .5)); paint('P2', 'cer', '#6fb8ff', '#4b9bf0', r=.32, wear=('#e2f2ff', .2, 0, .4), grime=('#1f4f96', .5)); paint('P3', 'cer', '#ffc27a', '#f5aa58', r=.34, wear=('#fff0d8', .2, 0, .4), grime=('#96591a', .5)); SPEC['ink'].update(col='#e9e6f6', c2='#e9e6f6', under='#2f1772')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=9 if not d else 6, n=7)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .78, z, zt - 6, .62, 15)), (y0 + 16, (hw * .93, z, zt - 1.6, .60, 17)), (y0 + 44, (hw, z, zt, .60, 18)), (y1 - 30, (hw, z, zt, .60, 18)), (y1, (hw * .92, z, zt - 2, .60, 17))]
    def rec_pat(s, g): return []
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[-1][1]; L = y1 - y0; add(prism(rp([(y0 + 4, z - 10, 3), (y0 + 30, z - 11, 4), (y1 - 60, z - 6, 6), (y1 - 3, z - 6, 2), (y1 - 3, z - 1, 1), (y0 + 4, z - 1, 1)], 0, 4), -g.lhw - 1.6, g.lhw + 1.6, 'W', 'x', ch=1.8))
    def orbit(s, c, r, tilt, yaw, mat='W', w=1.15, planet=None, sq=1.0, pr=4, pa=40):
        """기울어진 궤도 고리 + 그 위의 행성"""
        M = Matrix.Translation(c) @ Matrix.Rotation(yaw * D2R, 4, 'Z') @ Matrix.Rotation(tilt * D2R, 4, 'X'); o = torus((0, 0, 0), r, w, mat, 'y', 72, 10); xf(o, M); add(o)
        if planet: p = ball((r * math.cos(pa * D2R), 0, r * math.sin(pa * D2R)), pr, planet, 24); xf(p, M); add(p)
    def cage(s, Z, y0, y1, r, n=3, planets=('P1', 'P2', 'P3'), rb=9.4, seed=0):
        """총열을 도는 궤도들"""
        L = y1 - y0
        for i in range(n): c = y0 + L * (i + .5) / n; s.orbit((0, c, Z), r, 24 if (i + seed) % 2 else -24, (10 if i % 2 else -10), 'W' if (i + seed) % 2 == 0 else 'I', 1.25, planets[(i + seed) % len(planets)], pa=[205, 330, 150, 20][(i + seed) % 4], pr=[4.6, 3.6, 4.2, 3.2][(i + seed) % 4])
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; h0 = s.hull([(y0, (hw * .95, zb + .6, zt - .8, .60, 15, .60, 15)), (y0 + 20, (hw, zb, zt, .60, 16, .60, 16)), (y0 + (y1 - y0) * .46, (hw * .96, zb + 1, zt - 1, .60, 15, .60, 15))], 'A'); cut(h0, lathe([(y0 - 9, 12), (y1, 12)], 'dark', (0, Z), 'y', 36)); add(h0); e = y0 + (y1 - y0) * .46; c = s.hull([(e - 3, (hw * 1.03, zb - .6, zt + .2, .60, 16, .60, 16)), (e + 4, (hw * 1.03, zb - .6, zt + .2, .60, 16, .60, 16))], 'W', 0); cut(c, lathe([(e - 9, 12), (e + 9, 12)], 'dark', (0, Z), 'y', 36)); add(bevel(c, 1, 2, 30)); add(lathe([(y0, 9.2), (y1 - 12, 9.2)], 'K', (0, Z), 'y', 36)); glow(lathe([(e + 5, 9.25), (e + 5.5, 9.9), (y1 - 22, 9.9), (y1 - 21.5, 9.25)], 'x', (0, Z), 'y', 36, caps=False), 'core', 'glow_acc'); add(lathe([(y1 - 21, 9), (y1 - 20, 14.6), (y1 - 8, 15.4), (y1 - 6, 14.4), (y1 - 1, 11), (y1 + 3, 10.4), (y1 + 3, 8)], 'W', (0, Z), 'y', 48, caps=False))
        r = min(hw - .4, (zt - zb) / 2 - 7); [add(rod((r * math.cos(a) * .82, e, Z + r * math.sin(a) * .82), (11 * math.cos(a), y1 - 14, Z + 11 * math.sin(a)), 1.5, 'K2', 12, .2)) for a in (30 * D2R, 150 * D2R, 270 * D2R)] ; n = max(2, round((y1 - 22 - e) / 42)); s.cage(Z, e + 6, y1 - 24, hw - 1.2, n)
    def band(s, g):
        y0, y1, r = g.bar; L = y1 - y0
        if L > 60: m = y0 + L * .5; add(lathe([(m - 7, r + .2), (m - 5, r + 2.2), (m + 5, r + 2.2), (m + 7, r + .2)], 'K2', (0, g.Z), seg=40)); s.orbit((0, m, g.Z), r + 7.5, 20, 8, 'W', 1.1, 'P2', pa=215, pr=3.2)
    def bell(s, Z, y0, y1, r0, r1, rb=6): # 로켓 분사구
        L = y1 - y0; P = [(y0 + L * u, r0 + (r1 - r0) * math.sin(u * math.pi / 2) ** .8) for u in np.linspace(0, 1, 10)]; add(lathe([(y0 - 4, r0 * .8), (y0 - 3, r0 + 1.6), (y0 + 1, r0 + 1.6), (y0 + 2, r0)], 'W', (0, Z), 'y', 44)); o = lathe(P + [(y1 + .6, r1 - .8), (y1 - .5, r1 - 1.8)] + [(y - 1, max(rb, r - 2.0)) for y, r in P[::-1][1:-2]], 'K2', (0, Z), 'y', 56, caps=False); add(o); [add(lathe([(y - .8, r - .3), (y - .4, r + .9), (y + .4, r + .9), (y + .8, r - .3)], 'W' if i == 1 else 'I', (0, Z), 'y', 56, caps=False)) for i, (y, r) in enumerate((P[3], P[6], P[8]))]; add(lathe([(y0 + 3, rb + 1.6), (y1 - 6, rb + 1.2), (y1 - 5, rb), (y0 + 9, rb - .6)], 'K', (0, Z), 'y', 32, caps=False)); glow(lathe([(y0 + 10, rb - .5), (y0 + 10.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); glow(lathe([(y0 + L * .50, rb + 1.6), (y0 + L * .52, np.interp(y0 + L * .52, *zip(*P)) - 2.2)], 'x', (0, Z), 'y', 44, caps=False), 'core', EY)
    def rocket(s, Z, y0, y1, R, rb=6.0, fins=True):
        """소음기 = 로켓: 창문 띠, 뒤로 젖힌 날개 넷, 둥근 코"""
        L = y1 - y0; add(lathe([(y0 - 1, R * .6), (y0, R * .84), (y0 + 7, R * .84), (y0 + 8, R * .74), (y0 + 10, R * .74)], 'K2', (0, Z), 'y', 44)); B = lathe([(y0 + 9, R * .84), (y0 + 20, R * .95), (y0 + L * .34, R), (y0 + L * .74, R), (y0 + L * .86, R * .93), (y0 + L * .95, R * .74), (y1 - 1, R * .56), (y1, R * .50), (y1, rb), (y1 - 10, rb - .6)], 'A', (0, Z), 'y', 64, caps=False); add(B); glow(lathe([(y1 - 9, rb - .5), (y1 - 8.9, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        for a, b, m in ((.30, .335, 'W'), (.70, .735, 'W')): add(lathe([(y0 + L * a, R - .2), (y0 + L * a + .8, R + .9), (y0 + L * b - .8, R + .9), (y0 + L * b, R - .2)], m, (0, Z), 'y', 64, caps=False))
        for i in range(6): a = 60 * i * D2R; c, q = math.cos(a), math.sin(a); M = Matrix.Translation((0, y0 + L * .52, Z)) @ Matrix.Rotation(-(60 * i - 90) * D2R, 4, 'Y'); o = lathe([(R - .8, 5.4), (R + .7, 5.4), (R + 1.2, 4.6), (R + .9, 3.8)], 'W', (0, 0), 'z', 28, caps=False); xf(o, M); add(o); k = lathe([(R + .3, 3.9), (R + .6, 3.7), (R + .6, .02)], 'x', (0, 0), 'z', 24, caps=False); xf(k, M); glow(k, 'cell', EY if i % 2 else 'glow_acc')
        if fins:
            for a in (45, 135, 225, 315): f = prism(rp([(y0 + L * .33, R - 2), (y0 + L * .12, R + 7.6, 5), (y0 - 4, R + 9, 2), (y0 + 5, R - 2)], 1, 4), -1.5, 1.5, 'W', 'x', ch=.9); xf(f, Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-(a - 90) * D2R, 4, 'Y')); add(f)
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]
        if len(g.muz) > 3 or k in ('mist', 'nightfall'): s.rocket(g.Z, y0, y1, R)
        else: s.bell(g.Z, y0 + 4, y1, R * .74, R * 1.42)
    def can(s, g): s.rocket(62, 163.5, 317, 15.2, fins=False); [add(xf(prism(rp([(222, 13), (186, 21, 4), (168, 22, 2), (174, 13)], 1, 4), -1.3, 1.3, 'W', 'x', ch=.8), Matrix.Translation((0, 0, 62)) @ Matrix.Rotation(-(a - 90) * D2R, 4, 'Y'))) for a in (0, 180, 270)]
    # ── 개머리판: 우주선 꼬리 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); T = [(yf + .2, (hw - .4, neck + 4, zt, .60, 14, .60, 12)), (yf - 30, (hw * .98, neck + 8, zt, .60, 14, .60, 13)), ((yf + yb) / 2, (hw * .92, neck + 6, zt, .60, 14, .60, 13)), (yb + 20, (hw * .84, neck + 2, zt - 1, .60, 13, .60, 13)), (yb + 8, (hw * .84, neck + 1, zt - 1, .60, 13, .60, 13))]; add(s.hull(smooth(T[::-1], 14), 'A')); F = prism(rp([N(.34, .66), N(.56, .70), N(.965, .66), N(.965, .02, 7), N(.80, .0, 10), N(.68, .22, 12)], 1, 5), -hw * .46, hw * .46, 'W', 'x', ch=3.0); cut(F, prism(rp([N(.70, .50, 8), N(.88, .50, 6), N(.88, .17, 6), N(.80, .17, 8)], 0, 4), -60, 60, 'K', 'x')); add(bevel(F, .5, 1, 30))
        for q in (-1, 1): # 작은 엔진 둘
            y, z = N(.62, .80); o = lathe([(y + 42, .4), (y + 36, 4.4), (y + 22, 7.2), (y - 24, 7.2), (y - 30, 6.0), (y - 34, 7.0), (y - 38, 7.4), (y - 38, 6.2), (y - 32, 4.6)], 'W', (q * (hw * .98), z), 'y', 32, caps=False); add(o); glow(lathe([(y - 33, 4.7), (y - 33.1, .02)], 'x', (q * (hw * .98), z), 'y', 24, caps=False), 'core', EY); add(lathe([(y - 12, 7.1), (y - 11, 7.9), (y - 5, 7.9), (y - 4, 7.1)], 'K', (q * (hw * .98), z), 'y', 32, caps=False))
        add(prism(rp([N(.955, .0, 8), N(1.02, .02, 8), N(1.02, .95, 9), N(.955, .97, 6)], 0, 5), -hw + .8, hw - .8, 'K', 'x', ch=3.6)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 별 창
        n = 4 if b - a > 60 else 2; p = (b - a - 3) / n; f = lambda t, r: [m.p(t + y, z) for y, z in star4(0, 0, r, .30, 0)]; R = [7.4, 5.4, 7.0, 4.8]; return [ccw(f(a + 1.5 + p * (i + .5), R[i])) for i in range(n)], [ccw(f(a + 1.5 + p * (i + .5), R[i] - 1)) for i in range(n)]
    def drum(s, g, y, z, R, hw): # 고리 두른 행성
        prof = [(x, math.sqrt(max(0, 1 - (x / (hw + 9)) ** 2)) * (R - 6)) for x in np.linspace(-hw - 7.5, hw + 7.5, 25)]; add(lathe([(prof[0][0] - .5, .02)] + prof + [(prof[-1][0] + .5, .02)], 'P1' if 0 else 'A', (y, z), 'x', 96))
        for x, m, w in ((-9, 'K2', 2.0), (0, 'W', 2.6), (9, 'K2', 2.0)): r = math.sqrt(1 - (x / (hw + 9)) ** 2) * (R - 6); add(lathe([(x - w, r - .6), (x - w + .7, r + 1), (x + w - .7, r + 1), (x + w, r - .6)], m, (y, z), 'x', 96, caps=False))
        M = Matrix.Translation((0, y, z)) @ Matrix.Rotation(-24 * D2R, 4, 'X') @ Matrix.Rotation(0, 4, 'Y')
        for a, b, m, h in ((R - 3.4, R + 1.6, 'W', 1.5), (R + 2.6, R + 6.4, 'I', 1.2)): o = lathe([(-h, a), (-h, b - .6), (0, b), (h, b - .6), (h, a)], m, (0, 0), 'z', 96, caps=False); k = lathe([(-h, a), (h, a)], m, (0, 0), 'z', 96, caps=False); [xf(u, M) for u in (o, k)]; xf(o, Matrix.Identity(4)); add(o, k)
        for q in (-1, 1): add(lathe([(q * (hw + 4), 15), (q * (hw + 7.6), 14), (q * (hw + 8.4), 12.6), (q * (hw + 7.4), 11)], 'W', (y, z), 'x', 48, caps=False)); glow(prism(star4(y, z, 10.4, .24), *sorted((q * (hw + 6), q * (hw + 8))), 'x', 'x'), 'cell', EY)
    # ── 위스퍼 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .84, 38, zt - 4, .60, 12)), (y0 + 12, (hw * .98, 38, zt - .6, .60, 13)), (y0 + 30, (hw, 38, zt, .60, 13)), (y1 - 14, (hw, 38, zt, .60, 13)), (y1, (hw * .92, 38, zt - 2, .60, 12))]
    def sl_pat(s, g): return [star4(118, 62, 7, .24), star4(134, 66, 4.4, .24)]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def base(s, g): add(mbase(mat='W'))
    # ── 칼: 초승달 ──
    def blade(s, g):
        C, E = blade([(26, 44), (19, 76), (17, 112), (22, 150), (35, 188), (62, 232)], [(47, 44), (47, 76), (48, 112), (53, 150), (61, 186), (66, 234)], 3.4, 10, 'A', 'chrome', spch=3.2); cut(C, [prism(circ(y, z, r, 24), -20, 20, 'dark', 'x') for y, z, r in ((31, 78, 5.0), (30.5, 96, 3.8), (32.5, 111, 2.8), (35.5, 123, 2.0))]); add(C, E); [glow(lathe([(q * .9, 4.9 * .92), (q * .9 + q * .1, .02)], 'x', (31, 78), 'x', 24, caps=False), 'edge', EY) for q in (-1, 1)]; add(prism(rp([(20, 41), (53, 41), (51, 52, 4), (22, 52, 4)], 0, 4), -5.8, 5.8, 'W', 'x', ch=1.8))
    def guard(s, g): # 행성과 고리
        add(ball((0, 36, 34.6), 12.6, 'K', 32)); o = lathe([(-1.6, 15), (-1.6, 29), (0, 30.4), (1.6, 29), (1.6, 15)], 'W', (0, 0), 'z', 72, caps=False); i = lathe([(-1.6, 15), (1.6, 15)], 'W', (0, 0), 'z', 72, caps=False); [xf(u, Matrix.Translation((0, 36, 34.6)) @ Matrix.Rotation(-14 * D2R, 4, 'X') @ Matrix.Diagonal((.56, 1.12, 1, 1))) for u in (o, i)]; add(o, i); k = ball((0, 64, 27.4), 4.0, 'P1', 18); add(k)
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -12.6, 12.6, 'K', 'x', ch=3)); add(ball((0, 7, -87), 9.4, 'P2', 28)); o = torus((0, 0, 0), 13, 1.2, 'I', 'z', 56, 10); xf(o, Matrix.Translation((0, 7, -87)) @ Matrix.Rotation(18 * D2R, 4, 'X')); add(o)
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k in ('mist', 'tempest', 'nightfall'): text(L, '은하', {'mist': 112, 'tempest': 148, 'nightfall': 132}[k], 68, 13, 'ink', 'DoHyeonK')
if __name__ == '__main__': Galaxy.main()
