# 흑요석 리퍼 세트: 사신의 낫과 깨뜨려 만든 흑요석 날을 소재로 한 총. 앞덮개 = 돌날 비늘 · 총구 = 발톱처럼 감싼 세 날 · 개머리판 = 낫 · 탄창 = 모래시계 창 · 칼 = 작은 낫
from chassis import *
EY = 'glow_eye'
def sickle(c, R, a0, a1, w, thin=.0, k=26, off_=.42):
    """초승달 낫날 윤곽: 바깥 원호 + 안쪽으로 치우친 원호"""
    O = []; I = []
    for u in np.linspace(0, 1, k): a = (a0 + (a1 - a0) * u) * D2R; ww = w * (1 - u) ** off_ + thin; O.append((c[0] + R * math.cos(a), c[1] + R * math.sin(a))); I.append((c[0] + (R - ww) * math.cos(a), c[1] + (R - ww) * math.sin(a)))
    return ccw(O + I[::-1])
class Obsidian(Theme):
    id = 'obsidian'; acc = '#a02cff'; TRIG = 'I'; LO = 'K'; W = 'K'; low = 'K'; M1 = 'K'; M2 = 'K2'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#1d1729', '#120e1b', r=.08, micro='glass', wear=('#b79be0', .12, .1, .25), grime=('#050309', .3), rub=1.5); paint('B', 'cer', '#2f2344', '#21182f', r=.1, micro='glass', wear=('#cdb2f0', .12, .1, .25), grime=('#08060d', .3), rub=1.4); paint('K', 'cerk', '#15121c', '#110e17', r=.5, wear=('#5a4f70', .3, .2, .5), grime=('#050407', .5), rub=1.3); paint('K2', 'gm2', '#4a4060', '#413855', r=.3, m=.8, wear=('#a99ac6', .24, 1, .5), grime=('#110d18', .55), rub=1.18)
        paint('I', 'brass', '#a9b0c0', '#949cae', r=.24, m=1, wear=('#eef2fa', .18, 1, .45), grime=('#33384a', .6), rub=1.1); SPEC['ink'].update(col='#b88cf0', c2='#b88cf0', under='#120e1b')
    def sect(s, p, d=0): hw, zb, zt = p[0] - d, p[1], p[2] - d * .92; return sec(hw, zb, zt, p[3], p[4], *p[5:], r=.8, n=2)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .84, z, zt - 4, .36, 20)), (y0 + 26, (hw * 1.0, z, zt, .34, 23)), (y0 + (y1 - y0) * .5, (hw * .97, z, zt - .8, .36, 21)), (y1 - 24, (hw * 1.02, z, zt, .34, 23)), (y1, (hw * .92, z, zt - 2, .36, 20))]
    SL = {'rail': [(150, 70), (134, 70), (118, 70)], 'hail': [(20, 80), (4, 80), (-12, 80)], 'wasp': [(92, 65), (80, 65), (68, 65)]}
    def rec_pat(s, g): return [taper([(y + 9, z + 10), (y + 3, z + 3), (y - 2, z - 5), (y - 9, z - 11)], [0, 3.6, 3.0, 0]) for y, z in s.SL.get(g.key, [])] # 발톱 자국 셋
    def belly(s, g): # 얇은 은빛 날
        y0, y1 = g.rc[:2]; z = g.split[-1][1]; add(prism([(y0 + 8, z - 1), (y0 + 22, z - 7), (y1 - 24, z - 7), (y1 - 3, z - 1)], -g.lhw - 1.2, g.lhw + 1.2, 'I', 'x', ch=1.3))
    def flake(s, x, y, z, L, W_, T, ang, mat='A', roll=0, seed=0):
        """깨뜨려 만든 돌날 한 장: 능선이 살아 있는 납작한 창끝"""
        r = np.random.RandomState(seed); n = 7; R = []
        for i in range(n): u = i / (n - 1); w = W_ * (math.sin(math.pi * (.10 + .90 * u) ** .62) ** .8 if u < .985 else .02) * (1 + r.uniform(-.07, .07)); t = T * (.35 + .65 * math.sin(math.pi * min(1, .15 + u * .8))) * (1 if u < .985 else .04); m = w * r.uniform(-.22, .22); R.append([(-.6, L * u, -w / 2), (t * .74, L * u, m - w * .22), (t, L * u, m), (t * .7, L * u, m + w * .24), (-.6, L * u, w / 2), (-t * .3, L * u, 0)])
        o = loft(R, mat, 'flake'); xf(o, Matrix.Translation((x, y, z)) @ Matrix.Rotation(roll * D2R, 4, 'Y') @ Matrix.Rotation(ang * D2R, 4, 'X')); return o
    def edge(s, q, x, y, z, L, H, T, mat='A', rot=0):
        """잘 다듬은 흑요석 돌날 한 장 (옆면): 가운데 능선에서 날 쪽으로 깎임"""
        P = [(0, -.20), (.10, -.44), (.46, -.50), (.80, -.28), (1.0, .02), (.76, .34), (.42, .50), (.10, .42), (0, .20)]; c, s_ = math.cos(rot * D2R), math.sin(rot * D2R); Q = ccw([(y + L * u * c - H * v * s_, z + L * u * s_ + H * v * c) for u, v in P]); o = prism(Q, *sorted((q * x, q * (x + T))), mat, 'x', ch=((H * .30, T * .86) if q > 0 else .1), ch0=((H * .30, T * .86) if q < 0 else .1)); add(o); c_ = np.mean(np.array(Q), axis=0); e = [tuple(c_ + (np.array(p) - c_) * (1 + 1.5 / max(6, math.dist(p, c_)))) for p in Q]; glow(prism(e, *sorted((q * (x - .6), q * (x + .9))), 'x', 'x'), 'core', 'glow_acc'); return o
    def fore(s, g):
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; h = zt - zb; L = y1 - y0; st = [(y0, (hw * .90, zb + 2, zt - 1, .5, 15, .5, 15)), (y0 + L * .5, (hw * .84, zb + 3.4, zt - 2, .5, 14, .5, 14)), (y1 - 12, (hw * .74, zb + 7, zt - 5, .5, 12, .5, 12)), (y1, (hw * .58, Z - hw * .62, Z + hw * .62, .5, 10, .5, 10))]; c = s.hull(st, 'K', .8); cut(c, lathe([(y0 - 9, 10.4), (y1 + 9, 10.4)], 'dark', (0, Z), 'y', 36)); add(c); add(lathe([(y0, 9.2), (y1 + 4, 9.2), (y1 + 5, 8)], 'K2', (0, Z), 'y', 36)); n = 4 if L > 220 else 3; p = (L - 16) / (n + .55)
        for q in (-1, 1):
            for i in range(n): s.edge(q, hw * (.80 - .035 * i), y0 - 4 + p * i, zb + h * (.49 + .004 * i), p * 1.62, h * (.84 - .055 * i), 6.4 - i * .5, 'B' if i % 2 else 'A')
        for i in range(n - 1): o = prism(ccw([(-hw * .46, y0 + p * i), (-hw * .50, y0 + p * (i + .5)), (0, y0 + p * (i + 1.5)), (hw * .50, y0 + p * (i + .5)), (hw * .46, y0 + p * i)]), zb - 1 + 1.6 * i, zb + 9, 'B' if i % 2 == 0 else 'A', 'z', ch0=(7, 4)); add(o)
    def band(s, g): y0, y1, r = g.bar; L = y1 - y0; [add(lathe([(m - 8, r + .2), (m - 3, r + 3.4), (m, r + 4), (m + 3, r + 3.4), (m + 8, r + .2)], 'K2', (0, g.Z), 'y', 6)) for m in ((y0 + L * .5,) if L < 150 else (y0 + L * .28, y0 + L * .62))] if L > 50 else None
    def claw(s, Z, y0, y1, r, R, rb=6.2, n=3):
        """발톱처럼 안으로 휜 날들이 총구를 감쌈"""
        L = y1 - y0; add(lathe([(y0 - 3, r * .8), (y0, r + 1.4), (y0 + 8, r + 1.4), (y0 + 11, r - 1), (y0 + L * .7, rb + 2), (y0 + L * .72, rb + 1), (y0 + L * .72, rb), (y0 + 8, rb - .6)], 'K2', (0, Z), 'y', 6 * 6, caps=False)); glow(lathe([(y0 + 9, rb - .5), (y0 + 9.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        for i in range(n):
            a = 90 + 360 / n * i; P = [(y0 - 7, r - 1), (y0 - 1, r + 5), (y0 + L * .34, R + 3.4), (y0 + L * .68, R + 2.4), (y0 + L * .94, R - 3), (y1 + 9, rb + 1.2), (y0 + L * .86, rb + 3.4), (y0 + L * .58, R - 3.4), (y0 + L * .28, r + .2)]; o = prism(ccw(P), -3.4, 3.4, 'A', 'x', ch=(2.6, 2.6), ch0=(2.6, 2.6)); M = Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-(a - 90) * D2R, 4, 'Y'); xf(o, M); add(o); e = prism(taper([(y0 + L * .30, r + .1), (y0 + L * .58, R - 3.6), (y0 + L * .86, rb + 3.2), (y1 + 6, rb + 1.3)], [.4, 1.3, 1.2, 0]), -.7, .7, 'x', 'x'); xf(e, M); glow(e, 'core', 'glow_acc')
    def muz(s, g): k = g.key; y0, y1, R = g.muz[:3]; s.claw(g.Z, y0, y1, R * .82, R * 1.28, 6.2, 3 if k != 'rail' else 4)
    # ── 개머리판: 낫 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); add(prism([N(0, .58), N(.12, .58), N(.22, .70), N(.96, .74), N(.96, 1.0), N(.16, 1.0), N(.05, .99), N(0, .97)], -hw + .5, hw - .5, 'K', 'x', ch=(4, 3.2), ch0=(4, 3.2)))                # 낫자루
        for u in (.34, .44, .54): add(prism(ccw([N(u, .715), N(u + .045, .72), N(u + .03, 1.03), N(u - .015, 1.03)]), -hw - .3, hw + .3, 'K2', 'x', ch=1.2))
        y, z = N(.96, .86); H = zt - toe; L = yf - yb; c = (y + L * .60, z + 2); R = L * .62 + 4; B = []; k = 30
        for u in np.linspace(0, 1, k): a = (181 + 77 * u) * D2R; B.append((c[0] + R * math.cos(a), c[1] + R * .99 * math.sin(a)))
        I = []
        for u in np.linspace(1, 0, k): a = (181 + 77 * u) * D2R; w = 30 * (1 - u) ** .62; I.append((c[0] + (R - w) * math.cos(a), c[1] + (R - w) * .99 * math.sin(a)))
        add(prism(ccw(B + I[1:]), -5.2, 5.2, 'A', 'x', ch=(9, 4.4), ch0=(9, 4.4))); rr = lambda u, d: (c[0] + (R - 30 * (1 - u) ** .62 + d) * math.cos((181 + 77 * u) * D2R), c[1] + (R - 30 * (1 - u) ** .62 + d) * .99 * math.sin((181 + 77 * u) * D2R)); UU = np.linspace(.10, .97, 24); glow(prism(ccw([rr(u, .9) for u in UU] + [rr(u, -1.7 * math.sin(math.pi * min(1, .1 + .9 * i / 23)) ** .5) for i, u in list(enumerate(UU))[::-1]]), -.9, .9, 'x', 'x'), 'glow', 'glow_acc')
        add(prism([N(.84, .70), N(1.0, .66), N(1.0, 1.0), N(.84, 1.02)], -hw + .2, hw - .2, 'K2', 'x', ch=(3, 2.4), ch0=(3, 2.4))); [add(lathe([(q * (hw - 1), 7), (q * (hw + 1.2), 7), (q * (hw + 2), 6), (q * (hw + 2), .02)], 'I', N(.92, .85), 'x', 6)) for q in (-1, 1)]
        add(prism(rp([N(.985, .30, 9), N(1.04, .30, 9), N(1.04, .96, 9), N(.985, 1.0, 6)], 0, 4), -hw * .92, hw * .92, 'rub', 'x', ch=3)); s.hinge(g)
    def mag_pat(s, g, m, a, b): # 모래시계 창
        n = 3 if b - a > 80 else 2 if b - a > 40 else 1; p = (b - a - 4) / n; F = lambda c, d: ccw([m.p(c - p * .44 + d, 6.6 - d), m.p(c - p * .44 + d, -6.6 + d), m.p(c - 1.2, -1.7 + d * .5), m.p(c + p * .44 - d, -6.6 + d), m.p(c + p * .44 - d, 6.6 - d), m.p(c - 1.2, 1.7 - d * .5)][::1]); return [F(a + 2 + p * (i + .5), 0) for i in range(n)], [F(a + 2 + p * (i + .5), .9) for i in range(n)]
    # ── 펑크: 쌍열 낫 ──
    def rib_pat(s, g): return [[(118 + 26 * i, 67), (134 + 26 * i, 67), (139 + 26 * i, 73), (123 + 26 * i, 73)] for i in range(4)]
    def pbody_pat(s, g): return [taper([(y + 8, z + 9), (y + 3, z + 3), (y - 2, z - 4), (y - 8, z - 9)], [0, 3.2, 2.8, 0]) for y, z in ((52, 62), (39, 62), (26, 62))]
    def pfore(s, g):
        for q in (-1, 1): [s.edge(q, 13.4 - .5 * i, 84 + 36 * i, 52.4 + .6 * i, 66, 25 - 3.4 * i, 5.4 - .5 * i, 'B' if i % 2 else 'A') for i in range(3)]
        add(prism([(84, 64), (84, 38), (150, 40), (196, 52), (196, 60), (180, 64)], -15.4, 15.4, 'K', 'x', ch=(4, 3), ch0=(4, 3)))
    # ── 칼: 작은 낫 ──
    def blade(s, g):
        S_ = [(27, 44), (20, 74), (16, 106), (18, 140), (27, 172), (45, 202), (74, 224)]; E_ = [(46, 44), (42, 74), (41, 106), (45, 138), (54, 164), (66, 188), (77, 221)]; C, E = blade(S_, E_, 4.0, 9, 'A', 'B', k=3, spch=3.2); add(C, E); [add(prism([(18, 150), (4, 166), (22, 176)], -2.6, 2.6, 'B', 'x', ch=(2, 1.6), ch0=(2, 1.6)))]; [glow(prism(taper([(38, 58), (34, 84), (33.6, 110), (37, 140), (46, 166), (58, 188)], [0, 1.4, 1.5, 1.4, 1.2, 0]), *sorted((q * 3.4, q * 4.3)), 'x', 'x'), 'edge', 'glow_acc') for q in (-1, 1)]; add(prism([(22, 41), (51, 41), (49, 51), (24, 51)], -5.8, 5.8, 'K2', 'x', ch=(2.4, 2), ch0=(2.4, 2)))
    def guard(s, g): add(prism([(-2, 29), (8, 42), (36, 45), (62, 41), (84, 24), (70, 28), (50, 28), (20, 26)], -10.4, 10.4, 'K2', 'x', ch=(3.4, 2.8), ch0=(3.4, 2.8)))
    def pommel(s, g): add(prism([(-14, -66), (26, -66), (28, -76), (18, -86), (-6, -86), (-16, -76)], -12.6, 12.6, 'K', 'x', ch=(3, 3), ch0=(3, 3))); o = s.flake(0, 0, 0, 30, 20, 7, 0, 'A', 0, 9); p = s.flake(0, 0, 0, 30, 20, 7, 0, 'A', 0, 9); xf(o, Matrix.Translation((0, 7, -80)) @ Matrix.Rotation(-90 * D2R, 4, 'X')); xf(p, Matrix.Translation((0, 7, -80)) @ Matrix.Rotation(180 * D2R, 4, 'Z') @ Matrix.Rotation(-90 * D2R, 4, 'X')); add(o, p)
    def detail(s, g): pass
if __name__ == '__main__': Obsidian.main()
