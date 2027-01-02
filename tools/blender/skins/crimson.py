# 크림슨 메카 세트: 거대 로봇의 장갑과 추진기를 소재로 한 총. 앞덮개 = 겹친 어깨 장갑 · 총구 = 빔 발사구 · 개머리판 = 등에 지는 추진기 · 가늠쇠 = 이마의 V 뿔 · 산탄총 펌프 = 팔뚝 장갑 · 칼 = 달궈진 열선 날
from chassis import *
EY = 'glow_eye'
class Crimson(Theme):
    id = 'crimson'; acc = '#ff7a1a'; TRIG = 'I'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'R'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#f1f3f6', '#e6e9ee', r=.3, wear=('#ffffff', .18, 0, .4), grime=('#7c8592', .55), rub=1.02); paint('R', 'cer', '#c8131f', '#b30e19', r=.28, wear=('#ff8f8f', .22, .1, .4), grime=('#3c0408', .5), rub=1.1); paint('K', 'cerk', '#23252b', '#1d1f24', r=.44, wear=('#6e747f', .28, .3, .45), grime=('#0a0a0c', .5), rub=1.28); paint('K2', 'gm2', '#5a6069', '#50555e', r=.3, m=.85, wear=('#b9c0ca', .24, 1, .5), grime=('#15171b', .55), rub=1.16); paint('I', 'brass', '#f0b02e', '#dd9c1e', r=.26, m=.8, wear=('#ffe7a6', .2, 1, .45), grime=('#5f3c08', .6), rub=1.08); SPEC['ink'].update(col='#b30e19', c2='#b30e19', under='#e6e9ee')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=1.4 if not d else 1.0, n=2)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .84, z, zt - 4, .60, 11)), (y0 + 18, (hw * .98, z, zt, .58, 12)), (y1 - 20, (hw * .98, z, zt, .58, 12)), (y1, (hw * .90, z, zt - 2, .60, 11))]
    def armor(s, q, P, x0, x1, mat='R', ch=(3.2, 2.4), ins=None):
        """몸통 위에 떠서 얹힌 두꺼운 장갑판 (안쪽 한 단 파인 판넬)"""
        o = prism(ccw(P), *sorted((q * x0, q * x1)), mat, 'x', ch=(ch if q > 0 else .6), ch0=(ch if q < 0 else .6)); 
        if ins: cut(o, [prism(rp(p, .8, 2), *sorted((q * (x1 - 1.3), q * (x1 + 9))), 'K', 'x') for p in ins])
        add(o); return o
    PL = {'titan': ((112, 186, 57, 88), None), 'wasp': ((6, 84, 59, 78), 'L')}
    def rec_pat(s, g): return []
    def upper(s, g):
        U = super().upper(g); hw = g.rc[4]; k = g.key
        if k in s.PL:
            (a, b, c, d), side = s.PL[k]; h = d - c
            for q in (-1, 1):
                if side == 'L' and q > 0: continue
                s.armor(q, [(a, c + h * .30), (a + h * .34, c), (b - 4, c), (b, c + 4), (b, d - h * .36), (b - h * .36, d - h * .04), (a + h * .5, d - h * .04), (a, d - h * .30)], hw * .9, hw + 2.6, 'R', ins=[[(b - 30 + 7 * i, c + h * .26), (b - 26.6 + 7 * i, c + h * .26), (b - 22.6 + 7 * i, c + h * .62), (b - 26 + 7 * i, c + h * .62)] for i in range(3)])
        return U
    def belly(s, g): # 붉은 배 장갑
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; w = g.lhw + 1.2; add(prism(ccw([(y0 + 8, z - 2), (y0 + 8, z - 6), (y0 + 70, z - 6), (y0 + 74, z - 2)]), -w, w, 'I', 'x', ch=1.0)); add(prism(ccw([(y0 + 80, z - 2), (y0 + 76, z - 7), (y1 - 10, z - 7), (y1 - 3, z - 2)]), -w, w, 'R', 'x', ch=1.2))
    def fore(s, g):
        """검은 뼈대 위에 앞뒤로 겹친 어깨 장갑 둘, 사이로 유압 관과 빛"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; h = zt - zb; L = y1 - y0; c = s.hull([(y0, (hw * .78, zb + 3, zt - 1, .6, 11, .6, 11)), (y1 - 8, (hw * .78, zb + 3, zt - 1, .6, 11, .6, 11)), (y1, (hw * .66, zb + 9, zt - 7, .6, 9, .6, 9))], 'K', 0); cut(c, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(bevel(c, .6, 1, 30)); M = y0 + L * .54
        for q in (-1, 1):
            x0, x1 = hw * .70, hw * 1.06
            s.armor(q, [(y0 + 3, zb + h * .20), (y0 + 14, zb + 1), (M - 24, zb + 1), (M - 2, zb + h * .34), (M + 10, zb + h * .52), (M - 2, zt - 3), (y0 + 14, zt - 3), (y0 + 3, zt - h * .22)], x0, x1, 'A', ch=(4, 3), ins=[[(y0 + 16 + 8 * i, zb + h * .22), (y0 + 20 + 8 * i, zb + h * .22), (y0 + 27 + 8 * i, zb + h * .50), (y0 + 23 + 8 * i, zb + h * .50)] for i in range(4)])
            s.armor(q, [(M + 2, zb + 6), (y1 - 24, zb + 6), (y1 - 3, zb + h * .36), (y1 - 3, zb + h * .66), (y1 - 16, zt - 8), (M + 12, zt - 5), (M + 22, zb + h * .52), (M + 10, zb + h * .34)], x0, x1 - .8, 'R', ch=(4, 3), ins=[rect(y1 - 42, zb + h * .40, y1 - 14, zb + h * .58)]); glow(prism(rect(y1 - 41.4, zb + h * .42, y1 - 14.6, zb + h * .56, .6), *sorted((q * (x1 - 2.5), q * (x1 - 1.7))), 'x', 'x'), 'core', 'glow_acc')
            add(rod((q * hw * .84, M - 30, zb + 5), (q * hw * .84, M + 30, zb + 2.5), 2.6, 'K2', 16, .4)); add(rod((q * hw * .84, M - 40, zb + 5.4), (q * hw * .84, M - 8, zb + 4), 3.8, 'I', 18, .5))
        add(lathe([(y0, 9.4), (y1, 9.4), (y1 + 1, 12.4), (y1 + 5, 12.4), (y1 + 6, 10)], 'K2', (0, Z), 'y', 8, a0=math.pi / 8))
    def front(s, g, y, zr, zs): # 이마의 V 뿔 가늠쇠 (조준점은 비워 둠: 뿔은 고리 아래에서 양옆으로)
        super().front(g, y, zr, zs); w = .8 if g.key == 'wasp' else 1.0; z0 = zr + 3.0; k = min(1, max(.36, (zs - 7.5 - z0) / 24))
        for q in (-1, 1): o = loft([[(q * x * w, y + 6 + dy, z0 + z * k) for x, dy, z in R] for R in ([(1, 2.6, -2), (1, -2.6, -2), (1, -2.6, 7), (1, 2.6, 7)], [(12, 1.8, 7), (12, -1.8, 7), (12, -1.8, 13.4), (12, 1.8, 13.4)], [(25, .3, 24), (25, -.3, 24), (25, -.3, 24.8), (25, .3, 24.8)])], 'I', 'fin'); add(bevel(o, .4, 1, 24))
        add(prism(ccw([(y + 2, z0 - 3), (y + 11, z0 - 3), (y + 10.4, z0 + 4), (y + 8, z0 + 7.4 * min(1, k + .1)), (y + 2, z0 + 7.4 * min(1, k + .1))]), -3.6, 3.6, 'R', 'x', ch=1.2))
    def hamuz(s, g): # 산탄총 총구 장갑
        y1, r = g.bar[1:]; add(lathe([(y1 - 24, r - .2), (y1 - 22, r + 4.2), (y1 - 6, r + 4.2), (y1 - 5, r + 2.6), (y1 - 1, r + 2.6), (y1, r + 4.2), (y1 + 5, r + 3.6), (y1 + 5, r - 2.6), (y1 - 8, r - 2.8)], 'A', (0, g.Z), 'y', 8, caps=False, a0=math.pi / 8)); glow(lathe([(y1 - 4.8, r + 2.7), (y1 - 1.2, r + 2.7)], 'x', (0, g.Z), 'y', 8, caps=False, a0=math.pi / 8), 'core', 'glow_acc'); [add(prism(ccw([(y1 - 20, g.Z - 5), (y1 - 9, g.Z - 5), (y1 - 7, g.Z), (y1 - 9, g.Z + 5), (y1 - 20, g.Z + 5)]), *sorted((q * r, q * (r + 5.6))), 'R', 'x', ch=(1.4 if q > 0 else 0), ch0=(1.4 if q < 0 else 0))) for q in (-1, 1)]
    def band(s, g): # 총열 장갑 마디
        y0, y1, r = g.bar; L = y1 - y0
        if L < 46: return
        m = y0 + L * .5; add(lathe([(m - 15, r + .2), (m - 13, r + 3.4), (m - 4, r + 3.4), (m - 3, r + 2.0), (m + 3, r + 2.0), (m + 4, r + 3.4), (m + 11, r + 3.4), (m + 14, r + .2)], 'K2', (0, g.Z), 'y', 8, a0=math.pi / 8)); glow(lathe([(m - 2.8, r + 2.05), (m + 2.8, r + 2.05)], 'x', (0, g.Z), 'y', 8, caps=False, a0=math.pi / 8), 'core', 'glow_acc')
    def beam(s, Z, y0, y1, r, R, rb=6.2, mat='A'):
        """빔 발사구: 위아래로 갈라진 각진 덮개 + 안쪽 고리"""
        L = y1 - y0; add(lathe([(y0 - 2, r * .8), (y0, r), (y0 + 6, r), (y0 + 8, r - 1.6), (y0 + L * .62, rb + 2.6), (y0 + L * .64, rb + 4.4), (y0 + L * .80, rb + 4.4), (y0 + L * .82, rb + 2.4), (y1 - 2, rb + 2), (y1, rb + 1), (y1, rb), (y0 + 10, rb - .6)], 'K2', (0, Z), 'y', 44, caps=False)); glow(lathe([(y0 + 11, rb - .5), (y0 + 11.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); glow(lathe([(y0 + L * .36, rb + 3.0), (y0 + L * .37, rb + 4.2), (y0 + L * .55, rb + 4.0), (y0 + L * .56, rb + 2.8)], 'x', (0, Z), 'y', 40, caps=False), 'core', 'glow_acc')
        for q in (-1, 1):
            P = [(y0 - 3, r * .62), (y0 - 1, R), (y0 + L * .44, R), (y0 + L * .60, R * .92), (y1 + 9, R * .66), (y1 + 9, rb + 1.8), (y0 + L * .66, rb + 5.4), (y0 + 10, rb + 5.4)]; o = prism(ccw([(a, Z + q * b) for a, b in P]), -R * .74, R * .74, mat, 'x', ch=(3.4, 3.4), ch0=(3.4, 3.4)); cut(o, [prism(rp([(y0 + 7 + 8 * i, Z + q * (R - 1.4)), (y0 + 11 + 8 * i, Z + q * (R - 1.4)), (y0 + 11 + 8 * i, Z + q * (R + 9)), (y0 + 7 + 8 * i, Z + q * (R + 9))], 0, 1), -R * .5, R * .5, 'K', 'x') for i in range(2)]); add(o)
        [add(prism(ccw([(y0 - 2, Z - 4.6), (y0 - 2, Z + 4.6), (y0 + L * .34, Z + 4.6), (y0 + L * .44, Z), (y0 + L * .34, Z - 4.6)]), *sorted((q * (r * .7), q * (R * .92))), 'R', 'x', ch=(1.8 if q > 0 else 0), ch0=(1.8 if q < 0 else 0))) for q in (-1, 1)]
    def muz(s, g): y0, y1, R = g.muz[:3]; s.beam(g.Z, y0, y1 + (6 if g.key == 'wasp' else 0), R * .86, R * 1.34)
    # ── 개머리판: 등 추진기 ──
    def nozzle(s, c, y, r, L, tilt=0): # 분사구 (뒤쪽 -y, 아래로 tilt)
        o = [lathe([(0, r * .62), (-L * .18, r * .70), (-L * .22, r * .60), (-L * .34, r * .62), (-L * .72, r * .88), (-L, r), (-L, r - 1.5), (-L * .70, r * .74), (-L * .34, r * .48), (-L * .30, .02)], 'K2', (0, 0), 'y', 40), lathe([(-L * .97, r + .9), (-L * .90, r + .9), (-L * .86, r - .2)], 'I', (0, 0), 'y', 40, caps=False)]; gl_ = lathe([(-L * .42, r * .52), (-L * .41, .02)], 'x', (0, 0), 'y', 30, caps=False); M = Matrix.Translation((c[0], y, c[1])) @ Matrix.Rotation(tilt * D2R, 4, 'X'); [xf(q, M) for q in (*o, gl_)]; add(*o); glow(gl_, 'core', 'glow_acc')
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); H = zt - toe; L = yf - yb; add(prism([N(0, .58), N(.13, .58), N(.20, .66), N(.20, .97), N(.13, 1.0), N(0, .99)], -hw + .5, hw - .5, 'K', 'x', ch=(3.4, 2.8), ch0=(3.4, 2.8)))
        add(prism([N(.15, .70), N(.95, .72), N(.95, .97), N(.15, .96)], -hw * .62, hw * .62, 'K', 'x', ch=(2.6, 2.4), ch0=(2.6, 2.4)))                                    # 등뼈
        B = [N(.21, .60), N(.30, .47), N(.60, .47), N(.68, .60), N(.68, .92), N(.60, 1.02), N(.30, 1.02), N(.21, .92)]; add(prism(B, -hw + .4, hw - .4, 'A', 'x', ch=(3.6, 3), ch0=(3.6, 3)))
        for q in (-1, 1): s.armor(q, [N(.25, .66), N(.33, .56), N(.57, .56), N(.64, .68), N(.64, .86), N(.55, .93), N(.33, .93), N(.25, .84)], hw * .8, hw + 2.2, 'R', ins=[[N(.34 + .065 * i, .64), N(.37 + .065 * i, .64), N(.395 + .065 * i, .84), N(.365 + .065 * i, .84)] for i in range(4)])
        r = min(hw * .66, H * .125); T = [(-1, N(.44, .48)), (1, N(.44, .48))]
        for x, (a, b) in T: s.nozzle((x * hw * .50, b + 1), a - 3, r, H * .36, 52)
        add(prism([N(.68, .76), N(.90, .76), N(.90, .68), N(.97, .68), N(.97, 1.0), N(.68, .95)], -hw * .7, hw * .7, 'K2', 'x', ch=(2, 2), ch0=(2, 2)))
        P = [N(.90, 1.01), N(.90, .70), N(.82, .50), N(.80, .20), N(.88, .0), N(.99, -.02), N(.99, 1.01)]; add(prism(ccw(P), -hw + .2, hw - .2, 'A', 'x', ch=(3.2, 2.8), ch0=(3.2, 2.8))); [s.armor(q, [N(.85, .44), N(.84, .22), N(.89, .07), N(.965, .07), N(.965, .58), N(.90, .58)], hw * .8, hw + 1.6, 'R') for q in (-1, 1)]
        add(prism(rp([N(.985, -.02, 6), N(1.04, .0, 7), N(1.04, .96, 8), N(.985, 1.0, 6)], 0, 4), -hw * .9, hw * .9, 'rub', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 비스듬한 배기구
        n = max(2, int((b - a) / 15)); p = (b - a - 4) / n; F = lambda c, d: ccw([m.p(c - 3.4 + d, 7 - d), m.p(c + 3.4 - d, 7 - d), m.p(c + 7.4 - d, -7 + d), m.p(c + .6 + d, -7 + d)]); return [F(a + p * (i + .5), 0) for i in range(n)], [F(a + p * (i + .5), .9) for i in range(n)]
    # ── 산탄총 ──
    def pump(s, g): # 팔뚝 장갑
        a, b = g.pump; r = g.tube[2]; z = g.tube[3]; c = lathe([(a, r + 4), (a + 3, r + 6.8), (b - 3, r + 6.8), (b, r + 4)], 'K', (0, z), 'y', 40); cut(c, lathe([(a - 9, r + .7), (b + 9, r + .7)], 'dark', (0, z), 'y', 36)); add(c); L = b - a; n = 3; p = (L - 10) / n
        for i in range(n):
            y = a + 5 + p * i
            for q in (-1, 1): add(prism(ccw([(y + 1, z - 9), (y + 7, z - 15), (y + p - 12, z - 15), (y + p - 4, z - 7), (y + p + 3, z + 2), (y + p - 5, z + 11), (y + 7, z + 11), (y + 1, z + 5)]), *sorted((q * (r + 2), q * (r + 11 - i * .8))), 'R' if i == 1 else 'A', 'x', ch=((4.4, 3.4) if q > 0 else 0), ch0=((4.4, 3.4) if q < 0 else 0)))
        [add(rod((q * 7, a + 6, z - r - 6.4), (q * 7, b - 6, z - r - 6.4), 2.6, 'K2', 14, .3)) for q in (-1, 1)]
    def clamp(s, g): super().clamp(g)
    # ── 권총 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .9, 38, zt - 2.4, .60, 9)), (y0 + 8, (hw, 38, zt, .58, 9.6)), (y1 - 14, (hw, 38, zt, .58, 9.6)), (y1, (hw * .86, 38, zt - 3.4, .60, 9))]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def slide(s, g):
        super().slide(g); hw = g.sl[4]
        for q in (-1, 1): s.armor(q, [(108, 57), (114, 51.4), (160, 51.4), (176, 59), (176, 66), (166, 71.4), (120, 71.4), (108, 64)], hw - 1.6, hw + 2.2, 'R', ch=(2.2, 1.7), ins=[[(122 + 7.4 * i, 56.6), (125.4 + 7.4 * i, 56.6), (129.4 + 7.4 * i, 66), (126 + 7.4 * i, 66)] for i in range(4)])
    def base(s, g): add(mbase(mat='R'))
    # ── 칼: 열선 날 ──
    def blade(s, g):
        C, E = blade([(23, 44), (23, 96), (23, 150), (26, 192), (48, 236)], [(50, 44), (50, 96), (50, 150), (50, 196), (50.6, 237)], 4.2, 7, 'A', 'K2', k=1, spch=2.4); cut(C, [prism([(27, 62 + 26 * i), (34, 66 + 26 * i), (34, 82 + 26 * i), (27, 78 + 26 * i)], -20, 20, 'dark', 'x') for i in range(4)]); add(C, E)
        glow(prism(ccw([(49.4, 48), (51.8, 48), (51.8, 196), (51.6, 236), (49.6, 226), (49.4, 196)]), -1.1, 1.1, 'x', 'x'), 'edge', 'glow_acc'); [add(prism(ccw([(36.6, 50), (42.6, 54), (42.6, 190), (36.6, 180)]), *sorted((q * 3.4, q * 4.9)), 'R', 'x', ch=(.9 if q > 0 else 0), ch0=(.9 if q < 0 else 0))) for q in (-1, 1)]; add(prism([(19, 41), (55, 41), (55, 50), (49, 58), (19, 58)], -7.2, 7.2, 'K', 'x', ch=(2.8, 2.2), ch0=(2.8, 2.2)))
    def guard(s, g): add(prism([(0, 29), (-2, 38), (6, 44), (66, 44), (74, 38), (72, 29)], -11.2, 11.2, 'K', 'x', ch=(3, 2.4), ch0=(3, 2.4))); [s.armor(q, [(6, 31.5), (2, 37), (8, 41.6), (34, 41.6), (37, 36.5), (40, 41.6), (64, 41.6), (70, 37), (66, 31.5)], 10.4, 13, 'R', ch=(1.6, 1.2)) for q in (-1, 1)]; [add(prism(ccw([(a, 40), (a + 9 * d, 42), (a + 25 * d, 66), (a + 15 * d, 52), (a, 46)]), -2.4, 2.4, 'I', 'x', ch=(1.2, 1.4), ch0=(1.2, 1.4))) for a, d in ((6, -1), (66, 1))]
    def pommel(s, g): add(prism(rp(s.POM, 0, 3), -12.6, 12.6, 'A', 'x', ch=(3, 2.6), ch0=(3, 2.6))); n = len(GROUPS.get(('root', 'body'), ())); add(lathe([(-78, 6), (-82, 7.4), (-86, 6.2), (-92, 9.2), (-98, 10.4), (-98, 9), (-90, 6.4), (-88, .02)], 'K2', (0, 7), 'z', 36)); glow(lathe([(-91, 6.2), (-90.9, .02)], 'x', (0, 7), 'z', 26, caps=False), 'glow', 'glow_acc')
    def detail(s, g):
        if g.key == 'titan': text(Side('R'), 'MK-05', -46, 82, 7, 'ink', 'Orbitron')
if __name__ == '__main__': Crimson.main()
