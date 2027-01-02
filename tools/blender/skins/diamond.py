# 다이아몬드 크라운 세트: 보석과 반지 세공을 소재로 한 총. 앞덮개 = 금속 발톱이 물고 있는 커다란 에메랄드컷 보석 셋 · 총구 = 보석 왕관 · 개머리판 = 깎은 다이아몬드 한 알 · 탄창 = 보석 창 · 칼 = 다이아 날
from chassis import *
EY = 'glow_eye'
def gem(P, q, x0, x1, mat='D', t1=.30, t2=.58, d1=.45):
    """계단식으로 깎은 보석 판 (옆으로 솟음): 외곽 P, 단 두 개"""
    P = ccw(P); c = np.mean(np.array(P), axis=0); f = lambda k: [tuple(c + (np.array(p) - c) * k) for p in P]; H = x1 - x0; R = [(x0, 1.0), (x0 + H * .18, 1.0), (x0 + H * (.18 + .82 * d1), 1 - t1), (x1, 1 - t2)]; G = [[(q * x, y, z) for y, z in f(k)] for x, k in R]; o = loft(G, mat, 'gem'); 
    return bevel(o, .28, 1, 12)
def octa(cy, cz, w, h, c=.28): w, h = w / 2, h / 2; k = min(w, h) * 2 * c; return [(cy - w + k, cz - h), (cy + w - k, cz - h), (cy + w, cz - h + k), (cy + w, cz + h - k), (cy + w - k, cz + h), (cy - w + k, cz + h), (cy - w, cz + h - k), (cy - w, cz - h + k)]
def brill(c, r, mat='D', n=8, M=None, h=1.0):
    """브릴리언트 컷 (위쪽 +z): 테이블 · 크라운 · 거들 · 파빌리온"""
    ring_ = lambda R, z, o, m=n: [(R * math.cos(2 * math.pi * (i + o) / m), R * math.sin(2 * math.pi * (i + o) / m), z) for i in range(m)]; G = [ring_(r * .03, -r * .80 * h, 0, n * 2), ring_(r * .52, -r * .36 * h, 0, n * 2), ring_(r, -.03 * r, 0, n * 2), ring_(r, .05 * r, 0, n * 2)]; V = [p for g in G for p in g]; F = [(a * 2 * n + i, a * 2 * n + (i + 1) % (2 * n), (a + 1) * 2 * n + (i + 1) % (2 * n), (a + 1) * 2 * n + i) for a in range(3) for i in range(2 * n)]; F.append(tuple(range(2 * n))[::-1]); b = len(V) - 2 * n; m0 = len(V); V += ring_(r * .78, r * .24 * h, .5); t0 = len(V); V += ring_(r * .55, r * .36 * h, 0)
    for i in range(n): a, d, e = b + 2 * i, b + (2 * i + 1), b + (2 * i + 2) % (2 * n); p, q_, l = m0 + i, t0 + i, m0 + (i - 1) % n; F += [(a, d, p), (d, e, p), (t0 + i, t0 + (i + 1) % n, p)[::-1], (a, p, t0 + i), (a, t0 + i, l)]
    F.append(tuple(t0 + i for i in range(n))); o = mesh(V, F, mat, 'brill') if 'mesh' in globals() else None; xf(o, Matrix.Translation(c) @ (M or Matrix.Identity(4))); return o
class Diamond(Theme):
    id = 'diamond'; acc = '#bfeaff'; TRIG = 'I'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'I'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('D', 'cer', '#bfe2fb', '#9fd0f5', r=.05, micro='glass', wear=('#ffffff', .18, 0, .2), grime=('#5f9fd0', .35), rub=1.12); paint('D2', 'cer', '#e2f3ff', '#cfeafe', r=.05, micro='glass', wear=('#ffffff', .18, 0, .2), grime=('#86b8dc', .35), rub=1.06); paint('A', 'cer', '#f3f6fa', '#e8edf3', r=.2, micro='satin', wear=('#ffffff', .16, .3, .4), grime=('#8696a8', .5), rub=1.02); paint('I', 'brass', '#d5dde6', '#c5d0dc', r=.14, m=1, wear=('#ffffff', .14, 1, .4), grime=('#5d6c7e', .55), rub=1.05); paint('K', 'cerk', '#1f3350', '#1a2c47', r=.26, wear=('#7f9bc0', .24, .3, .4), grime=('#091321', .5), rub=1.22); paint('K2', 'gm2', '#4d688e', '#445d80', r=.24, m=.8, wear=('#bdd0e6', .2, 1, .5), grime=('#16233a', .55), rub=1.14); SPEC['ink'].update(col='#1a2c47', c2='#1a2c47', under='#e8edf3')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=1.8 if not d else 1.2, n=3)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .84, z, zt - 4, .54, 15)), (y0 + 20, (hw, z, zt, .52, 17)), (y1 - 14, (hw, z, zt, .52, 17)), (y1, (hw * .90, z, zt - 3, .54, 15))]
    RG = {'rail': [(132, 73, 44, 24), (166, 73, 15, 16)], 'nightfall': [(140, 73, 50, 22), (176, 73, 14, 15)], 'wasp': [(92, 69, 40, 18)]}
    def upper(s, g): # 몸통에 박힌 보석
        U = super().upper(g); hw = g.rc[4]
        for y, z, w, h in s.RG.get(g.key, []):
            for q in (-1, 1): add(prism(octa(y, z, w + 5, h + 5), *sorted((q * (hw - 4), q * (hw + 1.1))), 'I', 'x', ch=(1.0 if q > 0 else 0), ch0=(1.0 if q < 0 else 0))); add(gem(octa(y, z, w, h), q, hw + .2, hw + 4.0, 'D'))
        return U
    def belly(s, g): y0, y1 = g.rc[:2]; z = g.split[-1][1]; add(prism(rp([(y0 + 8, z - 5.4), (y1 - 3, z - 5.4), (y1 - 3, z - 1), (y0 + 8, z - 1)], .8, 2), -g.lhw - 1.2, g.lhw + 1.2, 'I', 'x', ch=1.2))
    def fore(s, g):
        """은빛 틀 발톱이 물고 있는 큰 보석들"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; h = zt - zb; L = y1 - y0; n = 4 if L > 220 else 3; p = (L - 8) / n; c = s.hull([(y0, (hw * .80, zb + 2, zt - .8, .6, 12, .6, 12)), (y1 - 2, (hw * .78, zb + 3, zt - 2, .6, 12, .6, 12)), (y1 + 1, (hw * .68, zb + 6, zt - 5, .6, 11, .6, 11))], 'K', .8); cut(c, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(c)
        for i in range(n):
            a = y0 + 4 + p * i; k = h * (.86 - .05 * i)
            for q in (-1, 1): add(gem(octa(a + p / 2, zb + h * .5, p - 5, k, .26), q, hw * .74, hw * 1.16, 'D' if i % 2 == 0 else 'D2')); glow(prism(octa(a + p / 2, zb + h * .5, p - 2.6, k + 2.2, .26), *sorted((q * hw * .74, q * (hw * .80))), 'x', 'x'), 'core', 'glow_acc') if 0 else None
            g2 = loft([[(x, y, zb + z_) for x, y in octa(0, a + p / 2, hw * 1.16 * k2, (p - 5) * k3, .26)] for z_, k2, k3 in ((5.6, 1, 1), (3.0, 1, 1), (.4, .74, .80), (-1.4, .46, .58))], 'D2', 'gem'); add(bevel(g2, .28, 1, 12))
        for i in range(n + 1): # 물림쇠
            y = y0 + 4 + p * i; b = s.hull([(y - 2.6, (hw * 1.0, zb - .4, zt - .2, .58, 13, .58, 13)), (y + 2.6, (hw * 1.0, zb - .4, zt - .2, .58, 13, .58, 13))], 'I', 0); cut(b, s.hull([(y - 9, (hw * .76, zb + 3, zt - 3, .58, 11, .58, 11)), (y + 9, (hw * .76, zb + 3, zt - 3, .58, 11, .58, 11))], 'dark', 0)); add(bevel(b, .9, 2, 30))
            for q in (-1, 1): [add(ball((q * hw * 1.04, y, zb + h * v), 2.5, 'I', 14)) for v in (.24, .76)]
        add(lathe([(y0, 9.4), (y1, 9.4), (y1 + 1, 12), (y1 + 5, 12), (y1 + 6, 10)], 'K2', (0, Z), 'y', 40))
    def band(s, g):
        y0, y1, r = g.bar; L = y1 - y0
        if L < 50: return
        for m in ((y0 + L * .5,) if L < 150 else (y0 + L * .30, y0 + L * .66)): add(lathe([(m - 7, r + .2), (m - 6, r + 2.2), (m + 6, r + 2.2), (m + 7, r + .2)], 'I', (0, g.Z), seg=44)); [add(brill((math.cos(a) * (r + 2.6), m, g.Z + math.sin(a) * (r + 2.6)), 3.9, 'D', 8, Matrix.Rotation(math.pi / 2 - a, 4, 'Y'))) for a in (2 * math.pi * (i + .5) / 6 for i in range(6))]
    def crown(s, Z, y0, y1, r, R, rb=6.2, n=6, sz=1.0):
        """발톱마다 다이아가 물린 왕관 총구"""
        L = y1 - y0; add(lathe([(y0 - 2, r * .8), (y0, r + .8), (y0 + 3, r + 2), (y0 + 9, r + 2), (y0 + 11, r + .2), (y0 + L * .46, rb + 3), (y1 - 8, rb + 2), (y1 - 7, rb + 1), (y1 - 7, rb), (y0 + 12, rb - .6)], 'K2', (0, Z), 'y', 44, caps=False)); glow(lathe([(y0 + 13, rb - .5), (y0 + 13.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        add(lathe([(y0 + 9, r + 1.4), (y0 + 10, r + 2.6), (y0 + 13, r + 2.6), (y0 + 14, r + 1.4)], 'I', (0, Z), 'y', 44, caps=False)); e = y0 + 10
        for i in range(n): # 안쪽으로 모인 왕관 잎 + 끝마다 다이아
            d_ = 90 + 360 / n * i; a = d_ * D2R; c, q = math.cos(a), math.sin(a); hh = 180 / n; PR = [(e + (y1 - 12 - e) * u, r + .4 + (R - r) * math.sin(u * 2.2) * 1.05, hh * (.97 if u < .2 else .97 - .80 * ((u - .2) / .8) ** .75)) for u in np.linspace(0, 1, 9)]; add(plate(Z, d_, PR, 'I', 1.9, 9)); rr = PR[-1][1] + .6; M = Matrix.Rotation(math.pi / 2 - a, 4, 'Y') @ Matrix.Rotation(-58 * D2R, 4, 'X'); add(brill((c * rr, y1 - 8, Z + q * rr), 6.0 * sz, 'D', 8, M)); b = a + math.pi / n; add(brill((math.cos(b) * (r + 1.9), y0 + 5.6, Z + math.sin(b) * (r + 1.9)), 3.5 * sz, 'D2', 8, Matrix.Rotation(math.pi / 2 - b, 4, 'Y')))
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]; Z = g.Z
        if k == 'nightfall': # 소음기: 팔각 보석 기둥
            L = y1 - y0; add(lathe([(y0 - 1, R * .6), (y0, R * .82), (y1 - 2, R * .78), (y1, R * .66), (y1, 6.4), (y1 - 10, 5.8)], 'K', (0, Z), 'y', 40, caps=False)); glow(lathe([(y1 - 9, 5.9), (y1 - 8.9, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); n = 3; p = (L - 22) / n
            for i in range(n): a = y0 + 12 + p * i; o = lathe([(a + 2, R * .74), (a + 2, R * .84), (a + 9, R * 1.02), (a + p - 9, R * 1.02), (a + p - 2, R * .84), (a + p - 2, R * .74)], 'D' if i % 2 == 0 else 'D2', (0, Z), 'y', 8, caps=False, a0=math.pi / 8); add(bevel(o, .3, 1, 12))
            [add(lathe([(a - 2.4, R * .8), (a - 1.8, R * .98), (a + 1.8, R * .98), (a + 2.4, R * .8)], 'I', (0, Z), 'y', 48, caps=False)) for a in (y0 + 12 + p * i for i in range(n + 1))]; return
        s.crown(Z, y0 - 2, y1 + 2, R * .84, R * {'rail': 1.06, 'wasp': 1.25}[k], 6.2, 6 if k != 'wasp' else 5, {'rail': 1.1, 'wasp': .86}.get(k, 1))
    # ── 개머리판: 통 다이아몬드 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); add(prism([N(0, .56), N(.16, .60), N(.30, .74), N(.30, .90), N(.14, 1.0), N(0, .99)], -hw + .6, hw - .6, 'K', 'x', ch=(3.4, 2.6), ch0=(3.4, 2.6))); O = [N(.20, .84), N(.34, .97), N(.90, .97), N(.955, .84), N(.955, .20), N(.84, .03), N(.72, .05)]
        c = np.array(N(.70, .60)); f = lambda k: [tuple(c + (np.array(p) - c) * k) for p in ccw(O)]
        for q in (-1, 1): G = [[(q * x, y, z) for y, z in f(k)] for x, k in ((0, 1.0), (hw * .22, 1.0), (hw * .66, .70), (hw * .98, .42))]; o = loft(G, 'D', 'gem'); add(bevel(o, .4, 1, 12))
        F = prism(ccw([tuple(c + (np.array(p) - c) * 1.07) for p in ccw(O)]), -hw * .30, hw * .30, 'I', 'x', ch=1.6); cut(F, prism(f(.97), -60, 60, 'I', 'x')); add(F)
        for p in (O[1], O[2], O[4], O[5], O[6]): d = (c - np.array(p)); d /= np.linalg.norm(d); e = np.array(p); m = np.array([-d[1], d[0]]); [add(prism(rp([tuple(e - d * 4 + m * 4), tuple(e + d * 9 + m * 2.4), tuple(e + d * 12), tuple(e + d * 9 - m * 2.4), tuple(e - d * 4 - m * 4)], 1, 3), *sorted((q * hw * .1, q * hw * .56)), 'I', 'x', ch=(1.6 if q > 0 else 0), ch0=(1.6 if q < 0 else 0))) for q in (-1, 1)]
        add(prism(rp([N(.95, -.02, 7), N(1.03, .0, 8), N(1.03, .97, 9), N(.95, 1.01, 7)], 0, 5), -hw * .92, hw * .92, 'K', 'x', ch=3.4)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 팔각 보석 창
        n = max(1, round((b - a) / 24)); p = (b - a - 2) / n; F = lambda c, d: ccw([m.p(c + y, z) for y, z in octa(0, 0, p - 4 - d * 2, 14.6 - d * 2, .26)]); return [F(a + 1 + p * (i + .5), 0) for i in range(n)], [F(a + 1 + p * (i + .5), 1.1) for i in range(n)]
    # ── 권총 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .88, 38, zt - 3, .54, 12)), (y0 + 8, (hw, 38, zt, .52, 12.6)), (y1 - 12, (hw, 38, zt, .52, 12.6)), (y1, (hw * .88, 38, zt - 3, .54, 12))]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def slide(s, g):
        super().slide(g); hw = g.sl[4]
        for y, w in ((137, 40), (106, 15)):
            for q in (-1, 1): add(prism(octa(y, 61.6, w + 3.6, 14.6), *sorted((q * (hw - 3), q * (hw + .8))), 'I', 'x', ch=(.7 if q > 0 else 0), ch0=(.7 if q < 0 else 0))); add(gem(octa(y, 61.6, w, 11.2), q, hw + .1, hw + 2.9, 'D'))
    def base(s, g): add(mbase(mat='I'))
    # ── 칼: 다이아 날 ──
    def blade(s, g):
        C, E = blade([(27, 44), (20, 72), (20, 168), (38, 232)], [(47, 44), (54, 72), (54, 168), (39.5, 233)], 4.6, 13, 'D', 'D2', k=1, spch=4.4); add(C, E); add(prism([(24, 41), (50, 41), (46, 54), (37, 60), (28, 54)], -6, 6, 'I', 'x', ch=(2.6, 2), ch0=(2.6, 2)))
    def guard(s, g): add(prism(rp([(-8, 33), (-4, 42), (22, 44), (50, 44), (76, 42), (80, 33), (52, 29), (20, 29)], 2, 3), -8.4, 8.4, 'I', 'x', ch=2.4)); [add(brill((0, y, 37.4), 7.4, 'D', 8, Matrix.Rotation(q * 90 * D2R, 4, 'X'))) for y, q in ((-9, 1), (81, -1))]; [add(brill((q * 8.0, 36, 36.6), 6.2, 'D', 8, Matrix.Rotation(q * 90 * D2R, 4, 'Y'))) for q in (-1, 1)]
    def pommel(s, g): add(prism(rp(s.POM, 0, 3), -12.6, 12.6, 'I', 'x', ch=3)); add(brill((0, 7, -80), 13, 'D', 8, Matrix.Rotation(180 * D2R, 4, 'X')))
    def detail(s, g): pass
if __name__ == '__main__': Diamond.main()
