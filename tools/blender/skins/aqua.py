# 메갈로돈 세트: 바다의 사냥꾼을 소재로 새로 설계한 총들 (메갈로돈 스톰은 aqua_storm.py)
# HX-9 = 백상아리 (슬라이드가 주둥이, 총몸 앞이 아래턱) · 안개 = 범고래 (소음기가 머리) · 센티널 = 귀상어 (제퇴기가 망치 머리) · 칼 = 이빨 날
from chassis import *
import aqua_storm as AS
osec = AS.osec; gill = AS.gill
def sup(p, e=3.0, n=44):
    """(반폭, 아래, 위) 둥근 네모 단면"""
    return osec((p[0], p[1], (p[1] + p[2]) / 2, p[2]), 0, n, e)
def body_(st, mat='A', d=0, step=8, ends=0, e=3.0):
    Y = [q[0] for q in st]; f = PchipInterpolator(Y, np.array([q[1] for q in st], float)); YY = np.linspace(Y[0], Y[-1], max(3, int((Y[-1] - Y[0]) / step) + 1)); return hull([(y, sup((float(f(y)[0]) - d, float(f(y)[1]) + d, float(f(y)[2]) - d), e)) for y in YY], mat, ends), f
def bx(f, y, z, e=3.0): hw, a, b = f(y); m = (a + b) / 2; h = (b - a) / 2; t = min(.999, abs(z - m) / h); return float(hw) * (1 - t ** e) ** (1 / e)
def tooth(x, y, z, w, h, dn=True, t=1.3, mat='I', lean=1.6):
    s_ = -1 if dn else 1; return loft([[(x + a * s, y - lean * (1 - s) + b * s, c) for a, b in ((-t, -w / 2), (t, -w / 2), (t, w / 2), (-t, w / 2))] for s, c in ((1, z - s_ * 2.2), (.98, z), (.62, z + s_ * h * .55), (.05, z + s_ * h))], mat, 'tooth')
def eyeball(q, f, y, z, r=3.6, e=3.0, ring=True):
    x = bx(f, y, z, e); nn = Vector((1, -(bx(f, y + 2, z, e) - bx(f, y - 2, z, e)) / 4, -(bx(f, y, z + 1.5, e) - bx(f, y, z - 1.5, e)) / 3)).normalized(); T = Matrix.Translation((q * x, y, z)) @ Vector((q * nn.x, nn.y, nn.z)).to_track_quat('Z', 'Y').to_matrix().to_4x4(); k = r / 3.7; E = lambda pr, m, n=32: xf(lathe([(a * k, b * k) for a, b in pr], m, (0, 0), 'z', n, caps=False), T)
    add(E([(-5, 6.2), (.2, 6.2), (.9, 5.4), (.9, 4.5), (-1, 4.3)], 'K'), E([(-3, 3.7), (.6, 3.6), (1.7, 2.6), (2.3, 1.1), (2.35, .02)], 'chromek', 28)); glow(E([(.35, 4.45), (.6, 4.3), (.6, 3.85), (.35, 3.7)], 'x'), 'eye', 'glow_acc') if ring else None
def wave(y0, y1, z, a=2.4, L=64): return [(y, z + a * math.sin(y / L * 2 * math.pi)) for y in np.linspace(y0, y1, max(4, int((y1 - y0) / 9)))]
class Aqua(Theme):
    id = 'aqua'; acc = AS.ACC; TRIG = 'acc'; glowline = False
    def pal(s):
        AS.pal(); SPEC['chromek'] = {**SPEC['black'], 'col': '#05080b', 'c2': '#05080b', 'r': .08, 'm': .1, 'wear': None}; k = s.key
        if k == 'hx9': SPEC['A'].update(grad=(60, 79, '#1d3749'))
        if k == 'mist': paint('A', 'cer', '#12181d', '#0e1317', r=.2, m=.1, wear=('#6d808c', .34, .1, .45), grime=('#04070a', .5), rub=1.2); SPEC['ink'].update(col='#dfe6e8', c2='#dfe6e8', under='#12181d')
        if k == 'sentinel': paint('A', 'cer', '#5b7888', '#527080', r=.34, m=.05, wear=('#c2d2da', .34, .1, .45), grime=('#14252f', .55), rub=1.14); SPEC['A'].update(grad=(62, 92, '#34505f'))
        if k == 'razor': SPEC['A'].pop('grad', None)
    def sect(s, p, d=0): return osec((p[0] - d, p[1] + (d if d else 0), (p[1] + p[2]) / 2, p[2] - d), 0, 44, 3.3)
    def split(s, g): return [(a, b) for a, b in g.split]
    def belly(s, g):
        y0, y1 = g.rc[:2]; z = g.split[1][1]; hw = g.lhw + 1.1
        add(prism(rp([(y0 + 6, z - 9), (88, z - 9), (100, z - 15), (y1 - 6, z - 15), (y1 - 4, z - .8), (y0 + 6, z - .8)], 2.4, 3), -hw, hw, 'W', 'x', ch=1.8))
    def stock(s, g):
        """꼬리자루 + 꼬리지느러미 (메갈로돈 스톰과 같은 가족)"""
        n0 = {k: len(v) for k, v in GROUPS.items()}; AS.tail(); yb, yf, toe, zt, hw, neck = g.stk; sy = (yb - yf) / -178.4; sz = (zt - neck) / 51.0; M = Matrix.Translation((0, yf + 88.6 * sy, zt - 95 * sz)) @ Matrix.Diagonal((hw / 17, sy, sz, 1))
        for k, v in GROUPS.items():
            for o in v[n0.get(k, 0):]: xf(o, M)
    # ── 센티널: 귀상어 ──
    def rec_pat(s, g): return [gill(146 + 12 * i, 64 + abs(i - 1.5), 87 - abs(i - 1.5), 5.6) for i in range(4)] if g.key == 'sentinel' else []
    def fore(s, g):
        if g.key != 'sentinel': return super().fore(g)
        st = [(194, (18.6, 32, 91)), (250, (19.4, 31, 91.4)), (330, (18.8, 32.5, 90.5)), (400, (16.2, 37, 87)), (438, (13.2, 43, 81.6))]; G, f = body_(st, ends=.6); I_, _ = body_([(190, st[0][1]), *st[1:-1], (440, st[-1][1])], 'dark', d=3.2); cut(G, I_); thru(G, [gill(276 + 15 * i, 50 + abs(i - 2) * 1.6, 82 - abs(i - 2) * 1.2, 6.4) for i in range(5)], 'K'); G, lo = split_by(G, wave(186, 446, 53), matlow='W'); add(bevel(G, .6, 2, 30), bevel(lo, .6, 2, 30)); add(accel(192, 430, g.Z, 9, 9, 4.2, mat='gm2', seg=18)); add(body_([(187, (16.6, 34, 89)), (197, (16.6, 34, 89))], 'K')[0], lathe([(434, 11.6), (442, 10.4), (443, 8)], 'K', (0, g.Z), 'y', 36))
        o = prism(rp([(232, 88), (246, 98, 8), (266, 110.4, 10), (276, 112.6, 2), (278.4, 110.4, 1.5), (275, 102, 8), (282, 94, 6), (298, 88)], 0, 5), -2.8, 2.8, 'A', 'x', ch=1.5)   # 등지느러미 (조준경 아래 높이)
        for v in o.data.vertices: v.co.x *= 1.3 - .8 * max(0, min(1, (v.co.z - 88) / 24))
        add(o); INFO.setdefault('mount', {})
    def muz(s, g):
        if g.key == 'mist': return s.orca(g)
        y0, y1, R = g.muz[:3]; Z = g.Z   # 망치 머리: 좌우로 가스를 뿜는 넓은 제퇴기
        add(lathe([(y0, 9.4), (y0 + 1, 11.4), (y0 + 10, 12.4), (y0 + 20, 12.4)], 'A', (0, Z), 'y', 40)); W_ = 35; R_ = []
        for x in np.linspace(-W_, W_, 41):
            u = abs(x) / W_; yf_ = y1 - 1.5 - 7.5 * u ** 1.7 + 1.5 * math.cos(u * 3 * math.pi) * (1 - u); yb_ = y0 + 16 + 9 * u ** 1.4; h = 8.6 * (1 - .42 * u ** 1.4); e = 1
            if u > .9: k = math.sqrt(max(.02, 1 - ((u - .9) / .1) ** 2)); m = (yf_ + yb_) / 2; yf_, yb_, h = m + (yf_ - m) * (.55 + .45 * k), m + (yb_ - m) * (.55 + .45 * k), h * (.35 + .65 * k)
            R_.append([(x, p[0] + (yf_ + yb_) / 2, p[1]) for p in [(a, b) for a, b in osec(((yf_ - yb_) / 2, Z - h, Z, Z + h), 0, 28, 2.5)]])
        H = loft(R_, 'A', 'hammer'); cut(H, lathe([(y0 + 14, 7.0), (y1 + 4, 7.0)], 'dark', (0, Z), 'y', 32)); slot_ = [prism(rp([(q * 14, y0 + 21), (q * 27, y0 + 26.6), (q * 27, y0 + 29.6), (q * 14, y0 + 26)] if q > 0 else [(q * 14, y0 + 26), (q * 27, y0 + 29.6), (q * 27, y0 + 26.6), (q * 14, y0 + 21)], 1, 3), Z - 30, Z + 30, 'K', 'z') for q in (-1, 1)]; cut(H, slot_); H, lo = split_by(H, [(y0 + 4, Z - 2.2), (y1 + 6, Z - 2.2)], matlow='W', gap=.5); add(bevel(H, .5, 2, 34), bevel(lo, .5, 2, 34))
        add(lathe([(y1 - 7, 8.8), (y1 - .4, 8.8), (y1 + 1, 7.8), (y1 + 1, 7), (y1 - 8, 6.8)], 'gm2', (0, Z), seg=36, caps=False)); glow(lathe([(y1 - 9, 6.9), (y1 - 8.9, .02)], 'x', (0, Z), 'y', 26, caps=False), 'core', 'glow_acc')
        for q in (-1, 1):
            T = Matrix.Translation((q * (W_ - 1.4), y1 - 15.4, Z + .6)) @ Vector((q, .25, .1)).to_track_quat('Z', 'Y').to_matrix().to_4x4(); E = lambda pr, m, n=30: xf(lathe(pr, m, (0, 0), 'z', n, caps=False), T); add(E([(-4, 4.6), (.6, 4.6), (1.2, 4), (1.2, 3.4), (-.5, 3.2)], 'K'), E([(-2, 2.9), (.9, 2.8), (1.8, 2), (2.2, .9), (2.25, .02)], 'chromek', 26)); glow(E([(.7, 3.35), (1.0, 3.2), (1.0, 2.95), (.7, 2.85)], 'x'), 'eye', 'glow_acc')
        for x in (-10.5, -6.3, -2.1, 2.1, 6.3, 10.5): add(loft([[(x + b * k, y1 - 9 + a * k + .6 * (1 - k), c) for a, b in ((-1.1, -1.9), (1.1, -1.9), (1.1, 1.9), (-1.1, 1.9))] for k, c in ((1, Z - 7.4), (.98, Z - 8.6), (.6, Z - 10.2), (.05, Z - 11.8))], 'I', 'tooth'))
    def barrel(s, g): # 총열 가운데: 아가미 같은 냉각 고리 셋
        y0, y1, r = g.bar if g.bar else (0, 0, 0)
        if g.key != 'sentinel': return super().barrel(g)
        add(gbarrel(y0, y1, g.Z, r, mat='steel')); m = y0 + 74; [add(lathe([(m + 9 * i, r + .2), (m + .5 + 9 * i, r + 3.6), (m + 4.5 + 9 * i, r + 3.6), (m + 5 + 9 * i, r + .2)], 'gm', (0, g.Z), seg=40)) for i in range(4)]; glow(lathe([(m + 14.4, r + .3), (m + 14.8, r + 2), (m + 17.4, r + 2), (m + 17.8, r + .3)], 'x', (0, g.Z), 'y', 34, caps=False), 'core', 'glow_acc')
    # ── 안개: 범고래 머리 소음기 ──
    def orca(s, g):
        y0, y1, R = g.muz[:3]; Z = g.Z; st = [(y0, (18.4, 42.4, 77.6)), (y0 + 14, (20.6, 40.4, 80.4)), (y0 + 60, (21.6, 39.4, 82.2)), (y0 + 110, (21.4, 39.8, 82.2)), (y0 + 150, (19.2, 42.6, 80)), (y0 + 174, (15.8, 46.6, 76)), (y1 - 4, (12.2, 49.4, 71.4)), (y1, (10.2, 51, 69.4))]; e = 2.5; H, f = body_(st, 'A', step=6, e=e, ends=.8); W_ = dup(H); ln = [(y0 - 6, 49), (y0 + 30, 50.4), (y0 + 62, 46.6), (y0 + 92, 50), (y0 + 118, 55.4), (y0 + 150, 56.4), (y1 + 6, 56.8)]
        trim(H, ln + [(y1 + 6, 110), (y0 - 6, 110)], r=0); trim(W_, [(a, b - 1.1) for a, b in ln] + [(y1 + 6, 10), (y0 - 6, 10)], r=0); setmat(W_, 'W'); bo = lambda m: lathe([(y0 - 4, 9.4), (y1 - 12, 9.4), (y1 + 4, 7.2)], m, (0, Z), 'y', 32); cut(H, bo('dark')); cut(W_, bo('dark'))
        patch = lambda d=0: taper([(y0 + 104, 70.4), (y0 + 124, 73.2), (y0 + 145, 69.8)], [4.4 - d, 9.6 - d, 3.6 - d]); P_ = [prism(patch(), *sorted((q * 9, q * 50)), 'K', 'x') for q in (-1, 1)]; cut(H, P_); vent = [taper([(y0 + 26 + 15 * i, 57), (y0 + 24 + 15 * i, 64), (y0 + 30 + 15 * i, 72)], [0, 4.6, 0]) for i in range(5)]; cut(H, [prism(p, *sorted((q * 15, q * 50)), 'K', 'x') for p in vent for q in (-1, 1)]); add(bevel(H, .5, 2, 34), bevel(W_, .5, 2, 34))
        inn, _ = body_(st, 'K', d=2.0, step=8, e=e); trim(inn, [(y0 + 4, 30), (y1 - 14, 30), (y1 - 14, 100), (y0 + 4, 100)], r=0); cut(inn, bo('K')); add(inn); wp, _ = body_(st, 'W', d=-.25, step=5, e=e)   # 눈 위 흰 무늬: 검은 몸에 끼워 넣은 흰 판
        for q in (-1, 1): c = prism(patch(1.0), *sorted((q * 11, q * 40)), 'W', 'x'); cut(c, [q_ for q_ in [dup(wp)]], op='INTERSECT') if 0 else None; rm(c); o = isect(dup(wp), prism(patch(1.0), *sorted((q * 9, q * 40)), 'W', 'x')); setmat(o, 'W'); add(o); eyeball(q, f, y0 + 150, 66.4, 2.5, e)
        rm(wp); add(lathe([(y0 - 3, 12), (y0 - 2, 18.6), (y0 + 7, 18.6), (y0 + 8, 17)], 'gm2', (0, Z), 'y', 52), lathe([(y1 - 6, 9.6), (y1 + .6, 9.4), (y1 + 1.4, 8.6), (y1 + 1.4, 7.0), (y1 - 6, 6.6)], 'gm2', (0, Z), 'y', 40, caps=False)); glow(lathe([(y1 - 9, 6.7), (y1 - 8.9, .02)], 'x', (0, Z), 'y', 28, caps=False), 'core', 'glow_acc')
        zl = PchipInterpolator(*zip(*ln))
        for q in (-1, 1): # 물린 입: 턱선을 따라 맞물린 작은 이빨
            for i in range(7): y = y0 + 124 + 8.4 * i; z = float(zl(y)) - .4; x = bx(f, y, z, e) - .9; add(tooth(q * x, y, z + .6, 3.6, 3.8, True, .9, 'I', .5))
    def lower(s, g):
        super().lower(g)
        if g.key == 'mist': # 가슴지느러미: 손이 미끄러지지 않게 막는 앞 손막이
            for q in (-1, 1): o = prism(rp([(140, 38, 3), (118, 37), (126, 22, 12), (140, 5, 10), (151, -3, 5), (154, 1, 4), (152, 18, 16)], 0, 5), 0, 4.6, 'A', 'x', ch=1.6); add(xf(o, Matrix.Translation((q * 11.6 - (4.6 if q < 0 else 0), 0, 0))))
            add(box(-12, 12, 122, 146, 24, 37, 'K', ch=1.5))
    def mag_pat(s, g, m, a, b): # 이빨 모양 창
        n = max(3, int((b - a) / 15)); p = (b - a - 8) / n; T_ = lambda t, d: [m.p(t + d, 8.4 - d), m.p(t + p * .82 - d, 8.4 - d), m.p(t + p * .41, -7.4 + d * 2.4)]; return [rp(ccw(T_(a + 4 + p * i, 0)), .8, 3) for i in range(n)], [rp(ccw(T_(a + 4 + p * i, 1.3)), .5, 2) for i in range(n)]
    def cheek(s, g):
        if g.cheek: a, b = g.cheek; zt = g.stk[3]; add(body_([(a + 8, (6, zt - 8, zt + 5)), (a + 26, (9.6, zt - 10, zt + 9.4)), (b - 22, (11, zt - 10, zt + 10.4)), (b + 2, (8.6, zt - 8, zt + 7))], 'rub', ends=.8)[0])
    # ── HX-9: 백상아리 ──
    SL = [(-36, (12.2, 40, 76.8)), (-24, (12.9, 40, 78.2)), (110, (13.1, 40, 78.2)), (138, (12.9, 42, 77)), (160, (11.6, 44, 73.6)), (174, (10.0, 46, 70.6)), (181, (8.6, 50, 68.6))]
    def slide(s, g):
        U, f = body_(s.SL, step=6, ends=.8); e = 3.0; lip = [(-38, 48), (118, 48), (130, 49), (146, 52.6), (166, 54.6), (186, 55.6)]; trim(U, lip + [(186, 100), (-38, 100)], r=0); cut(U, box(-6.6, 30, 40, 84, 60.5, 95, 'dark', r=2, ax='x'), lathe([(130, 7.5), (190, 7.5)], 'dark', (0, 63), 'y', 32), box(-9.2, 9.2, 90, 142, 40, 74, 'dark')); thru(U, [gill(96 + 8.4 * i, 53 + .4 * i, 72 - .5 * i, 4.4) for i in range(5)], 'K', x0=4); U, lo = split_by(U, [(-38, 56), (30, 56.4), (70, 54), (92, 52), (124, 54), (150, 58), (170, 60), (190, 60.4)], matlow='W', gap=.5); add(bevel(U, .5, 2, 30), bevel(lo, .5, 2, 30)); add(box(-8.6, 8.6, 32, 92, 52, 76.2, 'steel', ch=1.6))
        add(lathe([(140, 6.9), (181, 6.9), (182.4, 6.2), (182.4, 4.6), (174, 4.2)], 'steel', (0, 63), seg=32, caps=False)); glow(lathe([(175, 4.25), (175.1, .02)], 'x', (0, 63), 'y', 20, caps=False), 'core', 'glow_acc'); add(accel(92, 142, 63, 6.6, 4, 4, mat='gm2')); zl = PchipInterpolator(*zip(*lip))
        for q in (-1, 1):
            eyeball(q, f, 146, 67.6, 2.9, e)
            for i, (w, h) in enumerate(((3.6, 4), (4, 5), (4.2, 5.6), (4.2, 5.4), (3.8, 4.8), (3.4, 4))): y = 139 + 6.4 * i; z = float(zl(y)); add(tooth(q * (bx(f, y, z + .6, e) - 2.0), y, z + .2, w, h))
        add(prism(rp([(132, 50), (132, 57), (178, 59), (178, 54), (150, 50.4)], 1, 2), -8, 8, 'K', 'x'))
    def frame(s, g):
        F = prism(rp([(-37, 47), (-37.4, 43, 2), (-22, 37.5, 7), (-10, 31, 6), (4, 29), (92, 29), (101, 31, 5), (130, 31.4), (130, 47)], 0, 4), -13, 13, 'gm', 'x', ch=2.6); cut(F, box(-20, -10.7, 104, 125, 35.6, 38.6, 'dark'), box(10.7, 20, 104, 125, 35.6, 38.6, 'dark')); add(F, box(-9, 9, -30, 128, 46, 48.2, 'gm2'))
        jw = PchipInterpolator([114, 134, 150, 162, 170, 174], np.array([(13.0, 31.6), (12.8, 31.4), (11.2, 32.4), (8.8, 34.4), (5.4, 37.4), (1.8, 41)], float)); J = hull([(y, osec((float(jw(y)[0]), float(jw(y)[1]), 42, 50), 0, 40)) for y in np.linspace(114, 174, 16)], 'W', 0); lw = [(110, 47.4), (132, 45.6), (150, 44.2), (164, 44.4), (178, 45.6)]; trim(J, lw + [(178, 10), (110, 10)], r=0); add(bevel(J, .6, 2, 32)); zl = PchipInterpolator(*zip(*lw)); add(hull([(y, [(a * .76, b) for a, b in osec((float(jw(y)[0]), 36, 42, 46.4), 0, 28)]) for y in np.linspace(128, 168, 8)], 'K', 0))
        for q in (-1, 1):
            for i, (w, h) in enumerate(((3.4, 3.4), (3.8, 4.2), (3.8, 4.4), (3.6, 4.2), (3.2, 3.4))): y = 139.4 + 6.0 * i; add(tooth(q * (float(jw(y)[0]) - 2.0), y, float(zl(y)), w, h, False, 1.1))
    def psights(s, g, yr, yf, z, zs): # 앞 가늠쇠 = 작은 등지느러미
        pirons(yr, yf, z, 76.6 if g.key == 'hx9' else z, zs, mat='K')
    def base(s, g): add(prism(rp([(-10.6 + 21 - 27, -69.4), (27, -69.4), (31, -76, 3), (24, -81, 5), (8, -77.6, 8), (-6, -82, 5), (-22, -80, 3), (-14, -74, 6)], 0, 5), -12.4, 12.4, 'A', 'x', ch=2.6))
    # ── 칼: 톱니 이빨 날, 아가미 구멍, 등지느러미 ──
    def blade(s, g):
        C, E = blade([(20, 40), (19, 74), (20.4, 108), (27, 144), (40, 180), (58, 208), (78, 228)], [(50, 40), (55.6, 70), (60, 102), (65, 134), (71, 166), (76, 196), (80, 230)], 3.1, 9, 'A', 'steel'); cut(C, [prism(gill(33 + 2.3 * i, 58 + 12.6 * i - 4, 58 + 12.6 * i + 4, 1), -9, 9, 'K', 'x') for i in ()] + [prism(taper([(27 + 1.3 * i, 56 + 11 * i), (34 + 1.3 * i, 59.6 + 11 * i), (42.4 + 1.3 * i, 58 + 11 * i)], [1.4, 4.8, 1]), -9, 9, 'K', 'x') for i in range(5)]); add(bevel(C, .4, 1, 30), E)
        P = lambda t: np.array([np.interp(t, [0, .2, .4, .6, .8, 1], v) for v in ([50, 55.6, 60, 65, 71, 76], [40, 70, 102, 134, 166, 196])]); n = 13
        for i in range(n): a = P(.1 + i * .9 / n); b = P(.1 + (i + 1) * .9 / n); d = (b - a) / np.linalg.norm(b - a); m = np.array([d[1], -d[0]]); L = np.linalg.norm(b - a); T_ = [a - m * 4.4, a + d * .4, a + d * L * .42 + m * 6.4, b - d * .4, b - m * 4.4]; o = prism(ccw([tuple(v) for v in T_]), -1.7, 1.7, 'I', 'x'); [setattr(v.co, 'x', v.co.x * (.12 if (np.array([v.co.y, v.co.z]) - a) @ m > 2 else 1)) for v in o.data.vertices]; add(o)
        add(prism(rp([(24, 112), (13, 121, 6), (4, 126, 2), (6, 131, 3), (14, 139, 8), (26, 146)], 0, 4), -2.4, 2.4, 'A', 'x', ch=1.2)); [glow(prism(taper([(46, 50), (51, 84), (56, 120), (62.6, 158), (70, 194)], [0, 1.3, 1.3, 1.1, 0]), *sorted((q * 2.85, q * 3.4)), 'x', 'x'), 'edge', 'glow_acc') for q in (-1, 1)]
    def guard(s, g): add(prism(rp([(-6, 20, 3), (2, 34, 8), (14, 43, 5), (54, 43, 5), (68, 35, 8), (84, 18, 3), (80, 16, 2), (62, 27, 8), (40, 28), (12, 28, 6), (-2, 17, 2)], 0, 5), -11, 11, 'A', 'x', ch=3)); add(prism(rp([(17, 41), (53, 41), (51, 49, 2), (19, 49, 2)], 0, 3), -6.8, 6.8, 'gm2', 'x', ch=1.6))
    def pommel(s, g): add(prism(rp([(-12, -69), (24, -69), (30, -78, 6), (44, -90, 3), (30, -88, 8), (8, -80, 8), (-10, -88, 8), (-24, -90, 3), (-16, -78, 6)], 0, 5), -10.6, 10.6, 'A', 'x', ch=2.6))
    def detail(s, g):
        k = g.key; L, R = Side('L'), Side('R')
        if k == 'sentinel': text(L, '귀상어', 100, 85, 9, 'ink', 'DoHyeonK'); text(R, 'HAMMERHEAD', 134, 62, 4.6, 'ink', 'Orbitron') if 0 else None; text(L, 'DMR-7   SONAR', 100, 64, 3, 'ink', 'ChakraPetch', sp=1.2); [glowline(q, [(-70, 58.6), (4, 58.6)], 1.3) for q in (L, R)]; [glowline(q, [(204, 62), (262, 63.4)], 1.3) for q in (L, R)]
        if k == 'mist': text(L, '범고래', 104, 71, 10, 'ink', 'DoHyeonK'); text(R, 'ORCA', -20, 70, 6, 'ink', 'Orbitron'); [glowline(q, [(-60, 50.8), (18, 50.8)], 1.2) for q in (L, R)]
        if k == 'hx9': a = Side('L', ('slide', 'body')); text(a, '백상아리', 22, 65.4, 6.6, 'ink', 'DoHyeonK', sp=1.05); b = Side('R', ('slide', 'body')); text(b, 'GREAT WHITE', 8, 65.6, 3.0, 'ink', 'Orbitron')
if __name__ == '__main__': Aqua.main()
