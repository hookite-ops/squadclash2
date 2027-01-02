# 네온 회로 세트: 네온사인을 소재로 한 총. 총의 윤곽을 따라 휜 유리관 · 앞덮개 = 형광등이 누운 틀 · 소음기 = 나선 네온관 · 개머리판 = 관으로 그린 윤곽 · 드럼 = 동그란 간판 · 탄창 = 음악 막대
from chassis import *
EY = 'glow_eye'
def tube(P, r=1.7, mat='glow_acc', clips=(), caps=True, n=0, name='glow'):
    """네온관: 빛 + 양 끝 검은 전극 + 고정 집게. P 는 (x,y,z) 꺾은선"""
    o = sweep([Vector(p) for p in P], circ(0, 0, r, 12), 'x', 'tube'); glow(o, name, mat); E = [(P[0], P[1]), (P[-1], P[-2])]
    if caps:
        for a, b in E: a, b = Vector(a), Vector(b); d = (b - a).normalized(); add(rod(tuple(a - d * 3), tuple(a + d * 5), r + 1.0, 'K', 14, .6))
    for i in [c for c in clips if c < len(P)]: a, b = Vector(P[i]), Vector(P[min(i + 1, len(P) - 1)]); d = (b - a).normalized(); add(rod(tuple(a - d * 1.6), tuple(a + d * 1.6), r + 1.1, 'K2', 14, .4))
def path(x, pts, r=8, n=6): return [(x, y, z) for y, z in rpo(pts, r, n)]
def rpo(pts, r, n=6): # 열린 꺾은선의 모서리를 둥글게
    P = [np.array(p, float) for p in pts]; o = [tuple(P[0])]
    for a, b, c in zip(P, P[1:], P[2:]):
        u, v = (a - b), (c - b); lu, lv = np.linalg.norm(u), np.linalg.norm(v); k = min(r, lu * .48, lv * .48); p, q = b + u / lu * k, b + v / lv * k
        for t in np.linspace(0, 1, n): o.append(tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q))
    return o + [tuple(P[-1])]
class Neon(Theme):
    id = 'neon'; acc = '#19e3ff'; TRIG = 'K2'; LO = 'K'; W = 'K'; low = 'K'; sights = 'K'; cheekm = 'K'; GR = 'K'
    def pal(s):
        paint('A', 'cer', '#1a1f33', '#151a2b', r=.24, micro='satin', wear=('#5b6690', .28, .2, .35), grime=('#070911', .45), rub=1.25); paint('K', 'cerk', '#0b0d16', '#090b12', r=.3, wear=('#3f4763', .3, .3, .35), grime=('#030408', .45), rub=1.3); paint('K2', 'gm2', '#3a4160', '#343a57', r=.28, m=.7, wear=('#99a3c9', .22, 1, .5), grime=('#101321', .55), rub=1.18); SPEC['inkw'].update(col='#19e3ff', c2='#19e3ff', under='#151a2b')
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=1.6)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .84, z, zt - 3, .62, 12)), (y0 + 22, (hw, z, zt, .60, 13)), (y1 - 4, (hw, z, zt, .60, 13)), (y1, (hw * .95, z, zt - 1.4, .60, 12))]
    def belly(s, g): pass
    def outline(s, g, x, pts, mat='glow_acc', clips=(4,), r=1.7, rr=9): [tube(path(q * x, pts, rr), r, mat, clips) for q in (-1, 1)]
    def rec_lines(s, g): # 몸통 윗선을 따라가다 아래로 꺾이는 관
        y0, y1, zb, zt, hw = g.rc; z = g.split[-1][1]; k = g.key
        if k == 'hail': s.outline(g, hw + 1.0, [(y1 - 10, z + 5), (176, z + 5), (160, zt - 16), (60, zt - 16), (48, z + 21), (-16, z + 21)], clips=(1, 8, 15, 20))
        if k == 'blitz': s.outline(g, hw + 1.0, [(y1 - 10, z + 5), (176, z + 5), (152, zt - 17), (y0 + 14, zt - 17)], clips=(1, 8, 15))
        if k == 'wasp': s.outline(g, hw + .9, [(y1 - 12, z + 5), (102, z + 5), (86, zt - 11), (y0 + 30, zt - 11)], clips=(1, 8, 14), r=1.5)
    def upper(s, g): super().upper(g); s.rec_lines(g)
    def fore(s, g):
        """속에 형광등 네 줄이 누운 틀"""
        if not g.fg: return
        y0, y1, zb, zt, hw = g.fg; Z = g.Z; st = [(y0, (hw * .96, zb + .6, zt - .6, .60, 13, .60, 13)), (y0 + 2, (hw, zb, zt, .60, 13, .60, 13)), (y1 - 3, (hw, zb, zt, .60, 13, .60, 13)), (y1, (hw * .94, zb + 1.4, zt - 1.4, .60, 12, .60, 12))]; G = s.hull(st, 'A'); cut(G, s.hull([(y0 - 4, st[1][1]), (y1 + 4, st[1][1])], 'dark', d=3.4)); n = 3 if y1 - y0 > 200 else 2; L = (y1 - y0 - 16) / n; zm = (zb + zt) / 2; h = (zt - zb) * .5 - 15
        thru(G, [rp([(y0 + 8 + L * i + 3, zm - h), (y0 + 8 + L * (i + 1) - 9, zm - h), (y0 + 8 + L * (i + 1) - 3, zm - h + 7), (y0 + 8 + L * (i + 1) - 3, zm + h), (y0 + 8 + L * i + 9, zm + h), (y0 + 8 + L * i + 3, zm + h - 7)], 2, 3) for i in range(n)], 'K', x0=6); cut(G, [prism(rp([(-hw * .36, y0 + 8 + L * i + 8), (hw * .36, y0 + 8 + L * i + 8), (hw * .36, y0 + L * (i + 1) - 2), (-hw * .36, y0 + L * (i + 1) - 2)], 3, 4), zb - 9, zb + 9, 'K', 'z') for i in range(n)]); add(bevel(G, .6, 1, 30)); add(lathe([(y0 - 2, 9.4), (y1 - 4, 9.4)], 'K2', (0, Z), 'y', 28))
        for q in (-1, 1):
            for j, z in enumerate((zm + h * .52, zm - h * .52)): tube([(q * (hw - 6.4), y0 + 5, z), (q * (hw - 6.4), y1 - 9, z)], 2.5, 'glow_acc' if j == 0 else EY, (), True)
        add(s.hull([(y1 - 7, st[1][1]), (y1 - 4, st[1][1])], 'K', d=3.5)); add(s.hull([(y0 + 1, st[1][1]), (y0 + 4, st[1][1])], 'K', d=3.5)); add(lathe([(y1 - 5, 12), (y1 + 2, 12), (y1 + 3, 11), (y1 + 3, 9)], 'K2', (0, Z), 'y', 32, caps=False))
    def halo(s, g, y, r, mat='glow_acc', x=0, w=1.9): glow(torus((x, y, g.Z), r, w, 'x', 'y', 64, 10), 'glow', mat)
    def band(s, g): y0, y1, r = g.bar; L = y1 - y0; m = y0 + L * .5; add(lathe([(m - 12, r + .2), (m - 11, r + 2.6), (m + 11, r + 2.6), (m + 12, r + .2)], 'K2', (0, g.Z), seg=32)) if L > 50 else None; [s.halo(g, m + d, r + 3.2, 'glow_acc' if d < 0 else EY, w=1.5) for d in (-5, 5)] if L > 50 else None
    def muz(s, g): # 동그란 고리 등을 세 기둥이 붙든 총구
        k = g.key; y0, y1, R = g.muz[:3]; Z = g.Z; r = {'hail': 8.8, 'blitz': 12, 'wasp': 8.2}[k]; add(lathe([(y0 - 1, r * .9), (y0, r), (y1 - 5, r), (y1 - 4, r - 1), (y1 - 4, 6.4), (y0 + 8, 5.8)], 'K2', (0, Z), 'y', 36, caps=False)); glow(lathe([(y0 + 9, 5.9), (y0 + 9.1, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc'); L = y1 - y0; Q = [y0 + L * .22, y0 + L * .56, y0 + L * .90]
        for i, y in enumerate(Q): s.halo(g, y, R + 1.6 - .5 * i, EY if i == 1 else 'glow_acc', w=1.8)
        for a in (30, 150, 270): c, q = math.cos(a * D2R), math.sin(a * D2R); f = prism(rp([(y0 + 1, r - 2), (y0 + 1, R - 1, 3), (y0 + 6, R + 3.6, 3), (y1 - 3, R + 2.8, 3), (y1, R, 2), (y1 - 2, r - 2)], 0, 4), -2.2, 2.2, 'K', 'x', ch=.8); cut(f, [xf(torus((0, y, 0), R + 1.6 - .5 * i, 2.0, 'K', 'y', 48, 10), Matrix.Identity(4)) for i, y in enumerate(Q)]); add(xf(f, Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-(a - 90) * D2R, 4, 'Y')))
    def can(s, g): # 위스퍼 소음기: 검은 심을 감은 나선관
        Z = 62; add(lathe([(163, 12), (164.5, 15), (176, 15), (177.5, 13.4), (178, 9)], 'K2', (0, Z), seg=48)); add(lathe([(176, 10.4), (306, 10.4)], 'K', (0, Z), seg=40)); add(lathe([(302, 9), (302.5, 13.4), (304, 15), (315, 15), (317, 13.4), (317, 6.4), (308, 5.8)], 'K2', (0, Z), 'y', 48, caps=False)); glow(lathe([(309, 5.9), (309.1, .02)], 'x', (0, Z), 'y', 24, caps=False), 'core', 'glow_acc')
        for j, m in ((0, 'glow_acc'), (1, EY)): tube([(12.6 * math.cos(a + j * math.pi), 180 + 120 * u, Z + 12.6 * math.sin(a + j * math.pi)) for u in np.linspace(0, 1, 96) for a in (u * 2 * math.pi * 3.5,)], 1.9, m, (), False)
        for a in (0, 90, 180, 270): c, q = math.cos(a * D2R), math.sin(a * D2R); add(rod((c * 15, 172, Z + q * 15), (c * 15, 306, Z + q * 15), 1.35, 'K', 10, .2))
    # ── 개머리판: 관으로 그린 윤곽 ──
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; N = nrm(g); O = rp([N(0, .58), N(.26, .56, 16), N(.66, .05, 14), N(.80, 0, 8), N(1.0, 0, 7), N(1.0, .98, 9), N(.08, 1.0, 8), N(0, .97, 2)], 0, 5); I = rp([N(.20, .68, 8), N(.34, .65, 12), N(.71, .16, 8), N(.86, .16, 7), N(.86, .85, 7), N(.20, .87, 6)], 0, 5); B = prism(O, -hw * .82, hw * .82, 'A', 'x', ch=3.4); cut(B, prism(I, -60, 60, 'K', 'x')); add(bevel(B, .5, 1, 30)); [add(prism(O2, *sorted((q * hw * .70, q * hw * .97)), 'K', 'x')) for O2 in () for q in (-1, 1)]
        P = [N(.845, .80), N(.24, .825), N(.24, .715), N(.355, .695), N(.725, .215), N(.845, .215), N(.845, .74)]; tube(path(0, P, 7), 2.3, EY, (6, 13, 20, 27), True)
        s.outline(g, hw * .82 + .7, [N(.06, .78), N(.15, .78), N(.17, .93), N(.90, .92), N(.945, .84), N(.945, .12)], clips=(1, 8, 15, 22), rr=6, r=1.5)
        add(prism(rp([N(.995, -.01, 7), N(1.04, .03, 7), N(1.04, .94, 8), N(.995, .99, 6)], 0, 4), -hw * .9, hw * .9, 'rub', 'x', ch=3.2)); s.hinge(g, hw * .9)
    def drum(s, g, y, z, R, hw): # 둥근 네온 간판
        add(lathe([(-hw, R - 5), (-hw + 3, R), (hw - 3, R), (hw, R - 5)], 'A', (y, z), 'x', 96))
        for q in (-1, 1):
            X = lambda a, b: sorted((q * a, q * b)); add(lathe([(q * (hw - 1), R - 8), (q * (hw + 2.4), R - 8), (q * (hw + 2.4), R - 4), (q * (hw - 1), R - 3)], 'K', (y, z), 'x', 96, caps=False))
            for r, m in ((R - 14, 'glow_acc'), (R - 24, EY), (R - 34, 'glow_acc')): glow(torus((q * (hw + 1.4), y, z), r, 1.9, 'x', 'x', 80, 10), 'cell', m)
            for a in (90, 210, 330): c, n = math.cos(a * D2R), math.sin(a * D2R); d = np.array([-n, c]); p0, p1 = np.array([y + c * (R - 39), z + n * (R - 39)]), np.array([y + c * (R - 8), z + n * (R - 8)]); add(prism(ccw([tuple(p0 + d * 2.6), tuple(p1 + d * 3.4), tuple(p1 - d * 3.4), tuple(p0 - d * 2.6)]), *X(hw - .5, hw + 3.8), 'K', 'x', ch0=(0 if q > 0 else .7), ch=(.7 if q > 0 else 0)))
            add(lathe([(q * (hw - 1), R - 39), (q * (hw + 3.4), R - 39), (q * (hw + 4.4), R - 41), (q * (hw + 4.4), .02)], 'K2', (y, z), 'x', 48)); glow(prism(rp([(y - 6, z - 9), (y + 10, z), (y - 6, z + 9)], 1.4, 3), *X(hw + 4.3, hw + 4.9), 'x', 'x'), 'cell', EY)
    def mag_pat(s, g, m, a, b): # 음악 막대: 길이가 저마다 다른 줄
        n = 9 if b - a > 60 else 4; p = (b - a - 2) / n; W_ = [9, 15, 11, 6, 13, 16, 10, 14, 7]; F = lambda t, w, e: ccw([m.p(t + e, 8 - e), m.p(t + p * .56 - e, 8 - e), m.p(t + p * .56 - e, 8 - w + e), m.p(t + e, 8 - w + e)]); return [F(a + 1.6 + p * i, W_[i], 0) for i in range(n)], [F(a + 1.6 + p * i, W_[i], .8) for i in range(n)]
    def handle(s, g):
        super().handle(g)
        if g.key == 'hail': tube([(x, y, z) for x, y, z in [(0, 40, 121.4), (0, 188, 121.4)]], 1.9, EY, (), True)
    # ── 위스퍼 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; return [(y0, (hw * .92, 38, zt - 2, .62, 9)), (y0 + 5, (hw, 38, zt, .62, 9)), (y1 - 9, (hw, 38, zt, .62, 9)), (y1, (hw * .93, 38, zt - 2, .62, 8))]
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 + 1, zb)]
    def slide(s, g): super().slide(g); hw = g.sl[4]; s.outline(g, hw + .7, [(y, z) for y, z in ((150, 53), (122, 53), (112, 66), (4, 66))], clips=(1, 8, 14), rr=5, r=1.35)
    # ── 칼 ──
    def blade(s, g):
        C, E = blade([(24, 44), (24, 90), (24, 140), (24, 186), (40, 214), (56, 234)], [(50, 44), (50, 90), (50, 140), (50, 180), (54, 206), (58, 234)], 3.2, 7.5, 'A', 'K2', spch=2.4); w = [(31, 60), (40, 60), (40, 166), (37, 178), (31, 178)]; cut(C, prism(rp([(30.5, 58), (41.5, 58), (41.5, 178), (34, 190), (30.5, 184)], 3, 4), -20, 20, 'K', 'x')); add(C, E); tube([(0, 36, 62), (0, 36, 176)], 2.2, 'glow_acc', (), True); [tube(path(q * 3.5, [(26.4, 56), (26.4, 188), (41, 212)], 8), 1.1, EY, (), False) for q in (-1, 1)]; add(prism(rp([(20, 41), (53, 41), (53, 51, 2), (20, 51, 2)], 0, 3), -6, 6, 'K2', 'x', ch=1.6))
    def guard(s, g): add(prism(rp([(4, 29, 3), (4, 42, 3), (66, 42, 3), (66, 29, 3)], 0, 4), -11, 11, 'K', 'x', ch=3)); [tube(path(q * 11.6, [(8, 35.6), (62, 35.6)], 1), 1.5, EY, (), True) for q in (-1, 1)]
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -13, 13, 'K', 'x', ch=3)); glow(torus((0, 7, -84), 8.4, 1.8, 'x', 'z', 48, 10), 'glow', 'glow_acc'); add(lathe([(-90, 5), (-88, 6.4), (-80, 7)], 'K2', (0, 7), 'z', 28))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        C = {'hail': [(88, 62, 1)], 'blitz': [(-64, 64, 1)], 'wasp': []}.get(k, [])
        if k == 'hail': text(L, '네온', 110, 80, 13, 'inkw', 'DoHyeonK')
        if k == 'blitz': text(L, '네온', -10, 69.5, 13, 'inkw', 'DoHyeonK') if 0 else None; text(R, '네온', -60, 68, 13, 'inkw', 'DoHyeonK')
        if k == 'wasp': text(L, '네온', 96, 62, 10, 'inkw', 'DoHyeonK') if 0 else None
if __name__ == '__main__': Neon.main()
