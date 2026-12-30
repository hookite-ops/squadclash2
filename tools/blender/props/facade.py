# 건물 겉면 묶음 (뒤 = y 0 이 벽, 앞 +y): 밤 창문 win0(꺼짐)·win1(블라인드)·win2(커튼)·win3(가로살) 2.3x1.6m · 현관 dn · 가게 간판 sg0–sg7 3x.5m · 마을 창 wt 1x1.15m · 마을 문 dt
# 집(섬): 창틀 hwin(뚫린 곳 1.3x1.2, 벽 두께 .3 가운데가 원점) · 문틀 hdoor(2x2.25) · 태양광판 solar 1x1.65 · 용마루 ridge 1m · 처마 홈통 eave 1m · 굴뚝 flue
from base import *
def pane(x0, x1, z0, z1, y, mat='glow_win', nx=3, nz=3): # 위가 밝고 아래로 갈수록 어두운 불 켜진 면
    V = [(x0 + (x1 - x0) * i / nx, y, z0 + (z1 - z0) * j / nz) for j in range(nz + 1) for i in range(nx + 1)]; k = nx + 1; return glow(mesh(V, [(j * k + i, (j + 1) * k + i, (j + 1) * k + i + 1, j * k + i + 1) for j in range(nz) for i in range(nx)], 'x', 'pane'), 'pane', mat)
def quad(x0, x1, z0, z1, y, mat): return add(mesh([(x0, y, z0), (x0, y, z1), (x1, y, z1), (x1, y, z0)], [(0, 1, 2, 3)], mat, 'q'))
def fr(w, h, t, d0, d1, m='gm', ch=1.2, r=2, z=0, ti=None): # 네모 테
    b = prism(rect(-w / 2, z, w / 2, z + h, r, 2), d0, d1, m, 'y', ch=ch); cut(b, prism(rect(-w / 2 + t, z + (ti if ti is not None else t), w / 2 - t, z + h - t, .8, 1), d0 - 5, d1 + 5, m, 'y')); return add(b)
def win(kind):
    fr(230, 160, 8, 0, 10); add(prism(rp([(0, -7), (15, -8.4), (16.4, -5), (15.6, -1.4), (0, 1)], .8, 1), -120, 120, 'cer2', 'x', ch=.6)); add(box(37, 43, 1, 8.4, 6, 154, 'gm', ch=.8)); fr_ = add(prism(rect(43, 8, 107, 152, 1, 1), 2, 6.4, 'gm2', 'y', ch=.6)); cut(fr_, prism(rect(48, 13, 102, 147, 1, 1), -2, 9, 'gm2', 'y')); add(prism(rp([(50, 74), (52.6, 74), (52.6, 88), (50, 88)], .6, 1), 6.2, 8.4, 'steel', 'y', ch=.4))
    if not kind: add(box(-108, 108, .6, 2.4, 7, 153, 'glk')); return
    pane(-107, 37, 8, 152, 1.6, nx=4, nz=4); pane(48, 102, 13, 147, 1.8, nx=2, nz=4)
    if kind == 1: # 반쯤 내린 블라인드 + 화분
        pane(-107, 37, 78, 152, 2.6, 'glow_wd', 4, 1); add(box(-107, 37, 2.2, 3.6, 75, 79, 'gm2', ch=.4)); add(prism([(-96, 8), (-80, 8), (-77, 26), (-99, 26)], 2, 4, 'dark', 'y')); r = np.random.default_rng(4)
        for i in range(9): a = (-70 + i * 17.5 + r.uniform(-5, 5)) * D2R; L = r.uniform(18, 34); x, z = -88, 25; u = (math.sin(a), math.cos(a)); v = (u[1], -u[0]); add(prism([(x, z), (x + u[0] * L * .5 + v[0] * 4.4, z + u[1] * L * .5 + v[1] * 4.4), (x + u[0] * L, z + u[1] * L), (x + u[0] * L * .5 - v[0] * 4.4, z + u[1] * L * .5 - v[1] * 4.4)], 2.2, 2.6, 'dark', 'y'))
        pane(48, 102, 100, 147, 2.4, 'glow_wd', 1, 1)
    if kind == 2: # 양쪽 커튼
        for a, b, n in ((-107, -66, 6), (4, 37, 5)):
            for i in range(n): w = (b - a) / n; pane(a + w * i, a + w * (i + 1), 8, 152, 2.2 + (i % 2) * .6, 'glow_wd' if i % 2 else 'glow_wm', 1, 2)
        for i in range(4): pane(48 + i * 6, 54 + i * 6, 13, 147, 2.4, 'glow_wd' if i % 2 else 'glow_wm', 1, 2)
        [add(prism(p, 2, 2.6, 'dark', 'y')) for p in ([(-34, 8), (-6, 8), (-9, 30), (-31, 30)], [(-21.6, 30), (-18.4, 30), (-18.4, 58), (-21.6, 58)], [(-34, 58), (-6, 58), (-12, 78), (-28, 78)])] # 스탠드
    if kind == 3: # 가로살
        for j in range(15): quad(-107, 37, 14 + j * 9.4, 18.6 + j * 9.4, 3, 'dark')
        for j in range(14): quad(48, 102, 18 + j * 9.4, 22.6 + j * 9.4, 3, 'dark')
def dn(): # 밤 도시 현관 1.24 x 2.2m + 차양
    fr(140, 226, 9, 0, 13, 'gm', 1.6, 3, 0, -4); L = prism(rect(-60.6, 3, 60.6, 216, 1.5, 2), 1, 7, 'pt', 'y', ch=1); cut(L, prism(rect(24, 54, 40, 192, 4, 3), 3, 12, 'dark', 'y')); add(L); pane(25, 39, 56, 190, 4, nx=1, nz=4); F = Side('F')
    fgroove(F, [(-50, 30), (-50, 206), (12, 206), (12, 30)], 1.8, .9, r=4, closed=True); add(prism(rect(-60, 4, 60, 24, 1, 1), 6.4, 7.8, 'steel', 'y', ch=.4)); add(prism(rp([(-47, 86), (-42, 86), (-42, 132), (-47, 132)], 1.6, 2), 11, 14, 'steel', 'y', ch=.8)); [add(box(-46, -43, 6, 12, z - 1.6, z + 1.6, 'gm2', ch=.4)) for z in (92, 126)]
    add(prism(rect(76, 102, 88, 124, 2, 2), 0, 4.4, 'cer2', 'y', ch=.8)); glow(box(79, 85, 4.4, 5, 117, 120, 'x', ch=.2), 'st', 'glow_trit'); [add(box(78.6 + i * 2.8, 80.6 + i * 2.8, 4.2, 5, 105 + j * 2.8, 107 + j * 2.8, 'gm2', ch=.2)) for i in range(3) for j in range(3)]
    add(prism(rp([(0, 224), (40, 226), (44, 229), (43, 232), (0, 235)], 1, 2), -84, 84, 'gm', 'x', ch=1.4)); glow(box(-70, 70, 30, 33, 224.2, 225.8, 'x', ch=.3), 'cn', 'glow_white'); ftext(F, '101', -20, 170, 12, 'ink', 'Orbitron')
SG = [('약국', 'PHARMACY', 'x'), ('카페', 'COFFEE 24H', 'c'), ('라멘', 'RAMEN BAR', 'b'), ('PC방', 'GAME CENTER', 'g'), ('편의점', 'OPEN 24', 'm'), ('꽃집', 'FLOWER', 'f'), ('호텔', 'HOTEL NOVA', 's'), ('서점', 'BOOKS', 'k')]
def sg(i):
    ko, en, ic = SG[i]; B = prism(rect(-150, 0, 150, 50, 9, 4), 6, 18, 'gm', 'y', ch=2); cut(B, prism(rect(-144, 5, 144, 45, 6, 4), 15.6, 30, 'glk', 'y')); add(B); [add(box(x - 5, x + 5, 0, 8, 14, 36, 'gm2', ch=1)) for x in (-90, 90)]
    G = Side('F', flat=15.6); glowline(G, rect(-140, 9, 140, 41, 4, 3) + [rect(-140, 9, 140, 41, 4, 3)[0]], 1.6, 'ln', 'glow_sig', lift=.5, chan=False, step=60); T = lambda t, u, v, h, f, m: (lambda o: ([L.remove(o) for L in FLOATS.values() if o in L], xf(o, Matrix.Translation((0, 1.0, 0))), glow(o, 'tx', m)))(ftext(G, t, u, v, h, 'x', f))
    T(ko, 40, 25, 21, 'BlackHanSans', 'glow_sig'); T(en, -62, 25, 9, 'Orbitron', 'glow_white'); P = lambda pts, m='glow_sig': glow(prism(pts, 15.8, 17, 'x', 'y'), 'ic', m); x = 114
    if ic == 'x': P(rect(x - 3.6, 13, x + 3.6, 37, 1, 1), 'glow_trit'); P(rect(x - 12, 21.4, x - 3.6, 28.6, 1, 1), 'glow_trit'); P(rect(x + 3.6, 21.4, x + 12, 28.6, 1, 1), 'glow_trit')
    if ic == 'c': P(rp([(x - 10, 27), (x + 8, 27), (x + 5, 14), (x - 7, 14)], 2, 2)); [P(rect(x - 6 + k * 5, 30, x - 4 + k * 5, 37, .8, 1), 'glow_white') for k in range(3)]; P(rect(x + 8.4, 18, x + 12, 25, 1, 1))
    if ic == 'b': P([(x + 13 * math.cos(a * D2R), 26 + 13 * math.sin(a * D2R)) for a in range(180, 361, 18)]); [P(para(x - 6 + k * 6, x - 4 + k * 6, 28, 38, 4), 'glow_white') for k in range(2)]
    if ic == 'g': P(rp([(x - 13, 16), (x - 7, 16), (x - 3, 20), (x + 3, 20), (x + 7, 16), (x + 13, 16), (x + 10, 34), (x - 10, 34)], 3, 2)); 
    if ic == 'm': P([(x, 38), (x - 13, 29), (x - 13, 26), (x + 13, 26), (x + 13, 29)]); P(rect(x - 10, 12, x + 10, 24, 1, 1), 'glow_white')
    if ic == 'f': [P([(x + 7.4 * math.cos(b) + 4.4 * math.cos(a), 25 + 7.4 * math.sin(b) + 4.4 * math.sin(a)) for a in np.linspace(0, 6.283, 9)[:-1]]) for b in np.linspace(0, 6.283, 6)[:-1]]; P(circ(x, 25, 3.4, 8), 'glow_amber')
    if ic == 's': P([(x + (13 if k % 2 == 0 else 5.4) * math.sin(k * math.pi / 5), 25 + (13 if k % 2 == 0 else 5.4) * math.cos(k * math.pi / 5)) for k in range(10)])
    if ic == 'k': P([(x - 13, 15), (x - 1, 13), (x - 1, 34), (x - 13, 36)]); P([(x + 1, 13), (x + 13, 15), (x + 13, 36), (x + 1, 34)])
def wt(): # 마을 창 (덧문 열림)
    add(box(-50, 50, .4, 1.6, 0, 115, 'dark')); fr(108, 122, 8, 0, 9, 'wdn', 1, 1.2, -3); r = 1.5
    for i in range(-5, 11): # 마름모 창살
        for s in (1, -1):
            P = []; x0 = -46 + i * 18.4; pts = [(x0 + (z - 5) * .8, z) for z in (5, 110)] if s > 0 else [(-(x0 + (z - 5) * .8), z) for z in (5, 110)]; (xa, za), (xb, zb) = pts
            def clip(xl, xa, za, xb, zb): t = (xl - xa) / (xb - xa); return xl, za + (zb - za) * t
            if min(xa, xb) > 46 or max(xa, xb) < -46: continue
            if xa < -46: xa, za = clip(-46, xa, za, xb, zb)
            if xa > 46: xa, za = clip(46, xa, za, xb, zb)
            if xb > 46: xb, zb = clip(46, xa, za, xb, zb)
            if xb < -46: xb, zb = clip(-46, xa, za, xb, zb)
            if abs(zb - za) < 6: continue
            L = math.hypot(xb - xa, zb - za); nx, nz = -(zb - za) / L * 1.3, (xb - xa) / L * 1.3; add(prism([(xa + nx, za + nz), (xa - nx, za - nz), (xb - nx, zb - nz), (xb + nx, zb + nz)], 2.6 + (s > 0) * 1.2, 4.2 + (s > 0) * 1.2, 'wdn', 'y'))
    add(prism(rp([(0, -10), (15, -11), (16, -7), (15, -3), (0, -2)], .8, 1), -72, 72, 'plas', 'x', ch=.8)); add(prism(rp([(0, 119), (10, 119), (12, 123), (10, 127), (0, 129)], .8, 1), -66, 66, 'plas', 'x', ch=.8))
    for s in (1, -1):
        b = prism(rect(*sorted((s * 57, s * 101))[:1], 0, sorted((s * 57, s * 101))[1], 114, 1, 1), 2, 7, 'pt', 'y', ch=.8); cut(b, *[prism(rect(s * 79 - 16, z, s * 79 + 16, z + 47, 1, 1), 4.4, 12, 'pt', 'y') for z in (7, 60)]); add(b)
        [add(xf(box(-16, 16, -.5, .5, -3.4, 3.4, 'pt'), Matrix.Translation((s * 79, 5.6, z0 + 5 + k * 7.4)) @ rot4('x', -28))) for z0 in (7, 60) for k in range(6)]; [add(box(s * 56 - 3, s * 56 + 3, 1, 8, z - 4, z + 4, 'gm', ch=.8)) for z in (16, 98)]
def dt(): # 마을 문 (아치 틀)
    arch = lambda w, h, k, n=10: [(-w, 0), (w, 0)] + [(w * math.cos(a), h - w * k + w * k * math.sin(a)) for a in np.linspace(0, math.pi, n)]; b = prism(arch(76, 236, .62, 14), 0, 9, 'plas', 'y', ch=1.6); cut(b, prism(arch(59, 216, .6, 14), -5, 20, 'plas', 'y')); add(b)
    D = prism(arch(60, 217, .6, 14), 1, 5.4, 'pt', 'y'); cut(D, *[box(x - .5, x + .5, 4.4, 9, -5, 230, 'pt') for x in (-36, -12, 12, 36)]); add(D); [add(prism(rp([(-54, z - 4), (30, z - 3), (44, z), (30, z + 3), (-54, z + 4)], 1, 2), 5, 6.8, 'gm', 'y', ch=.5)) for z in (44, 160)]; [add(ball((x, 6.8, z), 1.5, 'gm2', 6)) for z in (44, 160) for x in (-46, -24, 0, 22)]
    add(torus((38, 8, 104), 6, 1, 'steel', 'y', 14, 6)); add(lathe([(5, 5), (7.4, 4.4), (8.4, 2)], 'gm', (38, 111), 'y', 10)); add(prism(rp([(-86, 0), (86, 0), (86, 26), (-86, 26)], 2, 2), -4, 3, 'plas', 'z', ch=1)); add(prism(rp([(-7, 224), (7, 224), (6, 238), (-6, 238)], 1.4, 1), 8, 18, 'gm', 'y', ch=1)); glow(prism(rp([(-4.6, 222.6), (4.6, 222.6), (4.6, 224.4), (-4.6, 224.4)], .4, 1), 10, 17, 'x', 'y'), 'lp', 'glow_amber')
def hwin(): # 뚫린 창틀 (x 가운데, 아래끝 z 0, 벽 두께 가운데 y 0)
    for s in (1, -1): b = prism(rect(-73, -7, 73, 127, 1.6, 2), *sorted((s * 14.6, s * 19.4)), 'cer', 'y', ch0=1.2 if s < 0 else 0, ch=1.2 if s > 0 else 0); cut(b, prism(rect(-64, 1, 64, 119, .6, 1), -40, 40, 'cer', 'y')); add(b)
    b = prism(rect(-65, 0, 65, 120, 0), -15, 15, 'gm', 'y'); cut(b, prism(rect(-63, 2, 63, 118, 0), -40, 40, 'gm', 'y')); add(b); add(box(-2.4, 2.4, -3.4, 3.4, 1, 119, 'gm', ch=.8), box(-64, 64, -2.6, 2.6, 58, 62.6, 'gm', ch=.8)); add(prism(rp([(15, -9), (28, -10), (29, -6.6), (28, -3), (15, -1)], .8, 1), -80, 80, 'cer2', 'x', ch=.8))
def hdoor():
    for s in (1, -1): b = prism(rp([(-110, 0), (110, 0), (110, 236), (-110, 236)], 1.6, 2), *sorted((s * 14.6, s * 19.4)), 'cer', 'y', ch0=1.2 if s < 0 else 0, ch=1.2 if s > 0 else 0); cut(b, prism(rect(-99.4, -10, 99.4, 224.6, .6, 1), -40, 40, 'cer', 'y')); add(b)
    b = prism(rect(-100.4, 0, 100.4, 225.6, 0), -15, 15, 'gm', 'y'); cut(b, prism(rect(-98, -10, 98, 223.4, 0), -40, 40, 'gm', 'y')); add(b); add(prism(rp([(-17, 0), (17, 0), (13, 2.4), (-13, 2.4)], 0), -99, 99, 'steel', 'x')); add(prism(rp([(18, 226), (27, 227), (28, 230), (27, 233), (18, 234)], .8, 1), -46, 46, 'gm', 'x', ch=.8)); glow(box(-40, 40, 20.6, 25.4, 225.2, 226.6, 'x', ch=.2), 'lp', 'glow_white')
    add(prism(rect(116, 110, 126, 130, 1.6, 2), 15, 18.4, 'gm', 'y', ch=.6)); glow(box(119, 123, 18.4, 18.9, 124, 126, 'x'), 'st', 'glow_acc')
def solar():
    b = prism(rect(-49, -81.5, 49, 81.5, 1.4, 2), 9, 13, 'galv', 'z', ch=.6); cut(b, prism(rect(-46.6, -79, 46.6, 79, .6, 1), 12.2, 20, 'sol', 'z')); add(b); T = Side('T'); [fgroove(T, [(-78, x), (78, x)], .7, .3, mat='galv', step=80) for x in (-31, -15.5, 0, 15.5, 31)]; [fgroove(T, [(y, -46), (y, 46)], .7, .3, mat='galv', step=60) for y in np.linspace(-62, 62, 9)]; [add(box(x - 2, x + 2, -76, 76, 0, 10, 'galv', ch=.6)) for x in (-30, 30)]
def ridge(): add(prism([(-24, -11), (-22, -11.6), (0, -2.4), (22, -11.6), (24, -11), (24, -8), (3, 2.6), (0, 3.6), (-3, 2.6), (-24, -8)], -50, 50, 'gm', 'x')); [add(prism([(-25, -11.6), (0, -1.6), (25, -11.6), (25, -7.4), (3.4, 3.6), (0, 4.6), (-3.4, 3.6), (-25, -7.4)], x - 1.6, x + 1.6, 'gm2', 'x', ch=.4)) for x in (-24, 24)]
def eave(): # 처마 끝 (벽 쪽 -y): 물받이 + 판
    add(prism(rect(-3, -20, 0, 3, .6, 1), -50, 50, 'cer2', 'x')); a = np.linspace(math.pi, 2 * math.pi, 9); add(prism([(8 + 8 * math.cos(t), -4 + 9 * math.sin(t)) for t in a] + [(8 + 6.8 * math.cos(t), -4 + 7.8 * math.sin(t)) for t in a[::-1]], -50, 50, 'gm', 'x')); [add(prism(rp([(0, -2), (17, -2), (17, -.6), (0, -.6)], .2, 1), x - 1.4, x + 1.4, 'steel', 'x')) for x in (-25, 25)]
def flue(): # 지붕 굴뚝 (바닥에서 1.7m)
    add(prism(rect(-24, -24, 24, 24, 3, 2), -60, 26, 'gm', 'z', ch=2)); add(lathe([(20, 17), (24, 17), (26, 15), (120, 15), (122, 16.4), (128, 16.4), (130, 15), (134, 12)], 'galv', (0, 0), 'z', 20)); add(lathe([(138, 21), (140, 22), (142, 21), (150, 4), (151, .5)], 'gm', (0, 0), 'z', 20)); [add(rod((12 * math.cos(a), 12 * math.sin(a), 132), (14 * math.cos(a), 14 * math.sin(a), 141), 1.1, 'gm2', 6, 0)) for a in (0, 2.09, 4.19)]
NOFLOOR.update(['win0', 'win1', 'win2', 'win3', 'wt', 'hwin', 'solar', 'ridge', 'eave', 'flue'] + [f'sg{i}' for i in range(8)]); JOINT.update(ridge=[(0, -50), (0, 50)], eave=[(0, -50), (0, 50)])
if __name__ == '__main__': run('facade', {**{f'win{k}': (lambda k=k: win(k)) for k in range(4)}, 'dn': dn, **{f'sg{i}': (lambda i=i: sg(i)) for i in range(8)}, 'wt': wt, 'dt': dt, 'hwin': hwin, 'hdoor': hdoor, 'solar': solar, 'ridge': ridge, 'eave': eave, 'flue': flue}, acc='#5ad1ff')
