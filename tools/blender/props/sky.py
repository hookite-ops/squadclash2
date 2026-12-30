# 담장 밖 건물 묶음 (1 = 10cm). 벽판 6 x 6.8m(두 층)을 이어 붙여 아무 크기의 건물이나 세움 (뒤 = y 0 이 벽, 앞 +y)
# 유리벽 cwA–C · 띠창 사무실 ofA/B · 발코니 아파트 reA/B · 네모창 puA–C · 1층 pod 6x5m · 옥상 난간 cap 6x1.2m · 모서리 기둥 cor(원점 = 모서리, 바깥 = +x +y)
# 옥상: rac 냉방기 · rtk 물탱크 · rms 안테나 10m · rhs 계단탑 · crn 빛나는 왕관 6x2.4m · bb0–3 간판 12x4m · bl0–2 세로 간판 1.6x12m
from base import *
from town import lx, blk
from port import boxes
SPEC['gls'] = dict(col='#33485a', c2='#2b3d4d', r=.07, m=.82, wear=None, micro='none', grime=('#1a252e', .35), rub=1)     # 비치는 유리벽
SPEC['glr'] = dict(col='#7f99a8', c2='#74909f', r=.08, m=.35, wear=None, micro='none', grime=('#33434d', .3), rub=1)      # 난간 유리
paint('spd', 'cer2', '#39434c', '#323b43', r=.3, m=.4, wear=None, grime=('#14191d', .5)); paint('frm', 'cer2', '#20262b', '#1b2025', r=.42, m=.3, wear=None); paint('rof', 'cer2', '#6d757b', '#626a70', r=.8, wear=None, grime=('#24292c', .8)); paint('acw', 'cer', '#dde1e4', '#d3d8dc', r=.45, wear=None, grime=('#6b7073', .7))
W, H, FL = 60, 68, 34
def quad(x0, x1, z0, z1, y, m, f=False): o = mesh([(x0, y, z0), (x0, y, z1), (x1, y, z1), (x1, y, z0)], [(0, 1, 2, 3)], m, 'q'); return addf(o) if f else add(o)
def panes(L, y, mat, nz=2): # 불 켜진 창 여러 칸: (x0, x1, z0, z1)
    V, F = [], []
    for x0, x1, z0, z1 in L:
        for j in range(nz): k = len(V); V += [(x0, y, z0 + (z1 - z0) * j / nz), (x0, y, z0 + (z1 - z0) * (j + 1) / nz), (x1, y, z0 + (z1 - z0) * (j + 1) / nz), (x1, y, z0 + (z1 - z0) * j / nz)]; F.append((k, k + 1, k + 2, k + 3))
    return glow(mesh(V, F, 'x', 'pane'), 'pn', mat)
def cw(k): # 유리벽: 기둥 살 넷, 층마다 불투명 띠
    quad(-30, 30, 0, H, 1.2, 'gls'); boxes([(x - .55, x + .55, 1.2, 4.2, 0, H) for x in (-22.5, -7.5, 7.5, 22.5)], 'pt', False)
    for f in (0, 1):
        z = f * FL; quad(-30, 30, z, z + 7, 1.55, 'spd', True); boxes([(-30, 30, 1.2, 2.1, z + 6.8, z + 7.6), (-30, 30, 1.2, 1.9, z + 27, z + 27.5)] + [(x - .3, x + .3, 1.2, 1.9, z + 7, z + FL) for x in (-30, -15, 0, 15, 30)], 'frm'); boxes([(-30, 30, 1.2, 1.9, z - .25, z + .25)], 'frm')
    B = [-30, -22.5, -7.5, 7.5, 22.5, 30]; lit = {'A': [(1, 0, 'w'), (2, 0, 'w'), (4, 1, 'c'), (0, 1, 'c')], 'B': [(i, 1, 'c') for i in range(5)] + [(3, 0, 'w')], 'C': [(2, 1, 'w')]}[k]
    for c in 'wc':
        L = [(B[i] + .7, B[i + 1] - .7, f * FL + 8, f * FL + 26.8) for i, f, q in lit if q == c]
        if L: panes(L, 1.7, 'glow_l' + c)
    if k == 'C': boxes([(B[i] + .7, B[i + 1] - .7, 1.2, 1.5, f * FL + z0, f * FL + 27) for i, f, z0 in ((1, 0, 16), (3, 0, 20), (3, 1, 12), (4, 0, 9))], 'cer') # 내린 블라인드
def of(k): # 띠창: 흰 띠 + 가로로 긴 창
    quad(-30, 30, 0, H, .6, 'gls')
    for f in (0, 1):
        z = f * FL; add(prism([(0, z + .4), (3.4, z + .4), (4.2, z + 1.4), (4.2, z + 12.6), (3.4, z + 13.6), (0, z + 13.6)], -30, 30, 'pt', 'x')); boxes([(-30, 30, 4.2, 4.5, z + 3, z + 3.7)], 'frm'); boxes([(x - .15, x + .15, 4.0, 4.28, z + 1.4, z + 12.6) for x in (-15, 0, 15)], 'dark'); boxes([(x - .35, x + .35, .6, 1.8, z + 13.6, z + FL + .4) for x in np.arange(-26.25, 27, 7.5)], 'frm'); boxes([(-30, 30, .6, 1.4, z + 28.4, z + 29)], 'frm')
    X = [-30] + list(np.arange(-26.25, 27, 7.5)) + [30]; lit = {'A': [(1, 0, 'w'), (2, 0, 'w'), (3, 0, 'w'), (6, 1, 'c'), (7, 1, 'c')], 'B': [(i, 0, 'c') for i in range(4, 9)] + [(2, 1, 'w')]}[k]
    for c in 'wc':
        L = [(X[i] + .5, X[i + 1] - .5, f * FL + 14.4, f * FL + 28.2) for i, f, q in lit if q == c]
        if L: panes(L, 1.1, 'glow_l' + c)
def re(k): # 발코니 아파트: 6m 에 두 집
    quad(-30, 30, 0, H, 1, 'pt'); boxes([(-.8, .8, 1, 15, 0, H)], 'pt', False)
    for f in (0, 1):
        z = f * FL; boxes([(s * 15 - 14, s * 15 + 14, 1, 15, z + .4, z + 2.4) for s in (1, -1)], 'con', False)
        for s in (1, -1):
            boxes([(s * 15 - 14, s * 15 + 14, 14.2, 14.7, z + 2.4, z + 12.4), (s * 29 - .3, s * 29 + .3, 1, 14.4, z + 2.4, z + 12.4)], 'glr', False); boxes([(s * 15 - 14.2, s * 15 + 14.2, 13.9, 15, z + 12.4, z + 13.2)] + [(s * 15 + x - .3, s * 15 + x + .3, 14, 15, z + 2.4, z + 12.4) for x in (-13.8, 0, 13.8)], 'frm')
            quad(s * 15 - 11, s * 15 + 11, z + 3, z + 27, 1.3, 'gls', True); boxes([(s * 15 + a - .5, s * 15 + a + .5, 1, 2, z + 3, z + 27) for a in (-11, 0, 11)] + [(s * 15 - 11.5, s * 15 + 11.5, 1, 2, z + 26.6, z + 27.6)], 'frm')
            if (f + (s > 0) + (k == 'B')) % 2: boxes([(s * 15 + 4 * s, s * 15 + 11 * s, 3, 7, z + 2.4, z + 9) if s > 0 else (s * 15 + 11 * s, s * 15 + 4 * s, 3, 7, z + 2.4, z + 9)], 'acw', False); addf(lathe([(6.9, 2.4), (7.2, 2.4), (7.2, 2)], 'frm', (s * 15 + 7.5 * s, z + 5.8), 'y', 16, caps=False))
    A = {'A': [(-1, 0, 'w'), (1, 1, 'w')], 'B': [(1, 0, 'w'), (-1, 1, 'c')]}[k]
    for s, f, c in A: panes([(s * 15 - 10.4, s * 15 - .6, f * FL + 3.4, f * FL + 26.4), (s * 15 + .6, s * 15 + 10.4, f * FL + 3.4, f * FL + 26.4)], 1.6, 'glow_l' + c)
def pu(k): # 네모창 벽: 3m 칸마다 창 하나
    quad(-30, 30, 0, H, 1, 'pt'); add(prism([(0, .2), (2.6, .2), (2.9, .6), (2.9, 2.2), (2.6, 2.6), (0, 2.6)], -30, 30, 'pt', 'x')); boxes([(x - .12, x + .12, 1, 1.06, 2.6, H) for x in (-30, 0, 30)] + [(-30, 30, 1, 1.06, FL + 1, FL + 1.3)], 'dark')
    lit = {'A': [(0, 0, 'w'), (1, 1, 'c')], 'B': [(1, 0, 'w'), (0, 1, 'w'), (1, 1, 'w')], 'C': []}[k]
    for f in (0, 1):
        for i in (0, 1):
            x, z = -15 + 30 * i, f * FL; quad(x - 8.5, x + 8.5, z + 10, z + 28, 1.2, 'gls', True); boxes([(x - 9.3, x - 8.3, 1, 2.2, z + 9.4, z + 28.8), (x + 8.3, x + 9.3, 1, 2.2, z + 9.4, z + 28.8), (x - 9.3, x + 9.3, 1, 2.2, z + 28, z + 28.9), (x - .45, x + .45, 1, 1.9, z + 10, z + 28), (x - 8.5, x + 8.5, 1, 1.7, z + 21.6, z + 22.2)], 'frm'); boxes([(x - 10, x + 10, 1, 3.4, z + 8.4, z + 9.6)], 'con', False)
            if (i, f) in ((0, 1), (1, 0)) and k != 'B': boxes([(x - 4, x + 4, 1, 5.4, z + 2.8, z + 8)], 'acw', False); addf(lathe([(5.3, 2.1), (5.6, 2.1), (5.6, 1.7)], 'frm', (x, z + 5.4), 'y', 16, caps=False))
    if k == 'C': boxes([(-15 - 7.8, -15 - .6, 1.2, 1.5, 16, 27.6), (15 + .6, 15 + 7.8, 1.2, 1.5, FL + 13, FL + 27.6)], 'cer')
    for c in 'wc':
        L = [(-15 + 30 * i + a, -15 + 30 * i + b, f * FL + 10.4, f * FL + 27.8) for i, f, q in lit if q == c for a, b in ((-8.1, -.6), (.6, 8.1))]
        if L: panes(L, 1.55, 'glow_l' + c)
def pod(): # 1층: 기둥 + 유리 + 차양
    quad(-30, 30, 0, 50, .6, 'gls'); boxes([(s * 27 - 3, s * 27 + 3, 0, 5, 0, 50) for s in (1, -1)] + [(-24, 24, 0, 4, 38, 50)], 'pt', False); boxes([(-24, 24, 0, 13, 35.4, 37.2)], 'frm', False); boxes([(x - .35, x + .35, .6, 1.8, 0, 35.4) for x in (-12, 0, 12)] + [(-24, 24, .6, 1.6, 26, 26.7), (-24, 24, .6, 2.2, 0, 2)], 'frm'); boxes([(-23, 23, 4, 4.5, 40.4 + i * 1.7, 41.2 + i * 1.7) for i in range(5)], 'frm')
    glow(mesh([(-23.4, 12, 35.35), (23.4, 12, 35.35), (23.4, 11, 35.35), (-23.4, 11, 35.35)], [(0, 1, 2, 3)], 'x', 'cl'), 'cl', 'glow_white'); panes([(-11.6, -.4, 2.4, 25.8), (.4, 11.6, 2.4, 25.8)], 1.2, 'glow_lw')
def cap(): add(prism([(-2, 0), (-2, 11), (-2.6, 11), (-2.6, 12), (4.6, 12), (4.6, 10.6), (3.4, 10.2), (3.4, 1), (2.6, 0)], -30, 30, 'pt', 'x')); boxes([(-30, 30, 3.4, 3.7, 7.6, 8.2)], 'frm'); boxes([(x - .15, x + .15, 3.3, 3.48, 1, 10) for x in (-15, 0, 15)], 'dark')
def cor(): add(prism([(-1, -1), (4.4, -1), (4.4, 3.2), (3.2, 4.4), (-1, 4.4)], 0, H, 'pt', 'z')); boxes([(4.35, 4.5, -.4, 3, FL * k + .2, FL * k + .5) for k in (0, 1)] + [(-.4, 3, 4.35, 4.5, FL * k + .2, FL * k + .5) for k in (0, 1)], 'dark')
def fan(x, y, z, r, m='frm'): add(lx([(z, r), (z + 1.6, r), (z + 1.6, r - .7), (z + .6, r - .7)], m, (x, y), 20)); boxes([(x - r * .9 * (1 - a * a) ** .5, x + r * .9 * (1 - a * a) ** .5, y + r * a - .15, y + r * a + .15, z + 1.2, z + 1.5) for a in (-.6, -.3, 0, .3, .6)], 'steel')
def rac(): # 냉방기 둘 + 배관
    for x in (-13, 13):
        add(box(x - 11, x + 11, -10, 10, 3, 22, 'acw', ch=.6)); add(box(x - 10, x + 10, -9, 9, 0, 3, 'frm', ch=0)); [fan(x + a, b, 22, 4.3) for a in (-5, 5) for b in (-4.6, 4.6)]
        boxes([(x - 10, x + 10, s * 10.02 - .1, s * 10.02 + .1, 5 + i * 1.5, 5.8 + i * 1.5) for i in range(10) for s in (1, -1)], 'frm')
    for y, r in ((-13, 1), (-16, .8)): add(rod((-24, y, 1.6), (24, y, 1.6), r, 'galv', 8, 0)); [add(rod((x, y, 1.6), (x, y, 6), r, 'galv', 8, 0)) for x in (-24, 24)]
def rtk(): # 물탱크
    add(lx([(14, 13.4), (15, 14), (39, 14), (40, 13.4), (45, 2.4), (46, 2), (46, 0)], 'pt', (0, 0), 28)); [addf(lx([(z, 14.05), (z + .3, 14.25), (z + .6, 14.05)], 'steel', (0, 0), 36, caps=False)) for z in (18, 26, 34)]; add(lx([(12.6, 14.6), (14, 14.6)], 'frm', (0, 0), 20)); [add(rod((9.4 * a, 9.4 * b, 0), (9.4 * a, 9.4 * b, 13), .8, 'galv', 6, 0)) for a in (1, -1) for b in (1, -1)]
    for s in (1, -1): add(rod((9.4 * s, -9.4, 1), (9.4 * s, 9.4, 12), .35, 'galv', 5, 0)); add(rod((-9.4, 9.4 * s, 1), (9.4, 9.4 * s, 12), .35, 'galv', 5, 0))
    [add(rod((x, 15, 1), (x, 15, 42), .3, 'galv', 5, 0)) for x in (-2, 2)]; [addf(rod((-2, 15, 3 + i * 3), (2, 15, 3 + i * 3), .22, 'galv', 5, 0)) for i in range(13)]
def rms(): # 안테나
    L = 78; T = lambda z: 5.4 * (1 - z / L * .72); C = [(1, 0), (-.5, .866), (-.5, -.866)]; add(blk(-8, 8, -8, 8, 0, 2, 'con', 1, .3)); [add(rod((T(0) * a, T(0) * b, 2), (T(L) * a, T(L) * b, L), .42, 'pt', 5, 0)) for a, b in C]
    for i in range(9):
        z, y = 2 + (L - 2) * i / 9, 2 + (L - 2) * (i + 1) / 9
        for k in range(3): a, b = C[k], C[(k + 1) % 3]; add(rod((T(z) * a[0], T(z) * a[1], z), (T(y) * b[0], T(y) * b[1], y), .24, 'pt', 4, 0)); add(rod((T(y) * a[0], T(y) * a[1], y), (T(y) * b[0], T(y) * b[1], y), .24, 'pt', 4, 0))
    add(rod((0, 0, L), (0, 0, 100), .34, 'pt', 6, 0)); glow(ball((0, 0, 100.4), 1.1, 'x', 8), 'bc', 'glow_red'); glow(box(-1.7, 1.7, -1.7, 1.7, L, L + 1, 'x'), 'bd', 'glow_red')
    for z, a, r in ((40, 30, 5), (54, 200, 4), (63, 110, 3.4)): add(xf(lathe([(4, .8), (4.4, r * .5), (6.4, r), (6.8, r), (5, r * .5), (4.8, .3)], 'acw', (0, 0), 'x', 20), Matrix.Translation((0, 0, z)) @ rot4('z', a)))
def rhs(): # 계단탑
    add(box(-30, 30, -22, 22, 0, 30, 'pt', ch=0)); add(box(-31.4, 31.4, -23.4, 23.4, 30, 32, 'frm', ch=0)); F = Side('F'); boxes([(-22, -11, 22, 22.8, 0, 21), (2, 24, 22, 22.6, 10, 24)], 'spd'); boxes([(2, 24, 22.4, 23.1, 11 + i * 2, 12 + i * 2) for i in range(6)], 'frm'); boxes([(-24, -9, 22, 27, 23, 23.8)], 'frm', False); glow(box(-18.5, -14.5, 26, 26.6, 22.6, 23, 'x'), 'dl', 'glow_white')
    boxes([(30, 30.6, -14, 14, 8, 24)], 'spd'); boxes([(30.4, 31.1, -14, 14, 9 + i * 2, 10 + i * 2) for i in range(7)], 'frm'); boxes([(-14, 10, -12, 8, 32, 41)], 'acw', False); fan(-2, -2, 41, 6)
def crn(): # 빛나는 왕관
    add(prism([(-2, 0), (-2, 3), (4.4, 3), (4.4, 0)], -30, 30, 'pt', 'x')); boxes([(x - .8, x + .8, -1, 4.2, 3, 24) for x in np.arange(-25, 26, 10)], 'pt', False); boxes([(-30, 30, -1.4, 4.4, 22.6, 24.6)], 'pt', False); quads_ = [(-30, 30, 4.46, 23, 24.2)]
    glow(mesh([(-30, 4.5, 23), (-30, 4.5, 24.2), (30, 4.5, 24.2), (30, 4.5, 23)], [(0, 1, 2, 3)], 'x', 'ln'), 'ln', 'glow_sig'); glow(mesh([v for x in np.arange(-25, 26, 10) for v in ((x - .35, 4.26, 3.4), (x - .35, 4.26, 22.6), (x + .35, 4.26, 22.6), (x + .35, 4.26, 3.4))], [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(6)], 'x', 'vl'), 'vl', 'glow_sig')
def txt(t, u, v, h, f, m, y): o = ftext(Side('F', flat=y), t, u, v, h, 'x', f); [L.remove(o) for L in FLOATS.values() if o in L]; return glow(xf(o, Matrix.Translation((0, .3, 0))), 'tx', m)
BB = [('NOVA', 'TOWER', 'Orbitron'), ('스쿼드', 'BANK', 'BlackHanSans'), ('HYPERION', 'ENERGY', 'Orbitron'), ('네온호텔', 'HOTEL 24', 'BlackHanSans')]
def bb(i): # 옥상 간판
    a, b, f = BB[i]; add(prism(rect(-60, 14, 60, 54, 3, 2), -2, 2, 'frm', 'y')); addf(prism(rect(-58, 16, 58, 52, 2, 2), 2, 2.2, 'glk', 'y')); [add(rod((x, 0, 14), (x, 0, 0), .8, 'galv', 6, 0)) for x in (-45, -15, 15, 45)]; [add(rod((x, -1, 44), (x, -20, 0), .6, 'galv', 6, 0)) for x in (-45, -15, 15, 45)]; [add(rod((x, 0, 1), (x + 30, 0, 14), .4, 'galv', 5, 0)) for x in (-45, -15, 15)]
    P = rect(-57, 17, 57, 51, 2, 2); G = Side('F', flat=2.2); glowline(G, P + [P[0]], .7, 'fr', 'glow_sig', lift=.2, chan=False, step=80); h = [22, 18, 14.6, 17][i]; txt(a, 0, [37, 37, 37.6, 37][i], h, f, 'glow_sig', 2.2); txt(b, 0, 21.8, 5.4, 'Orbitron', 'glow_white', 2.2)
BL = [('호텔노바', 'HOTEL'), ('네온스파', '24H'), ('클래시홀', 'LIVE')]
def bl(i): # 세로 간판
    a, b = BL[i]; add(prism(rect(-8, 0, 8, 120, 2, 2), 2, 6, 'frm', 'y')); addf(prism(rect(-7, 1, 7, 119, 1.6, 2), 6, 6.2, 'glk', 'y')); [add(box(-2, 2, 0, 2.4, z - 1, z + 1, 'galv', ch=0)) for z in (15, 60, 105)]; P = rect(-6.6, 1.4, 6.6, 118.6, 1.4, 2); glowline(Side('F', flat=6.2), P + [P[0]], .6, 'fr', 'glow_sig', lift=.2, chan=False, step=130)
    for k, c in enumerate(a): txt(c, .55, 103 - k * 24.5, 10.2, 'BlackHanSans', 'glow_sig', 6.2)
    txt(b, 0, 9, 2.5 if len(b) > 4 else 3.4, 'Orbitron', 'glow_white', 6.2)
S30 = [(0, 30.), (0, -30.)]; BK = [(1, 0.)]
JOINT.update({**{n: S30 + BK for n in ('cwA', 'cwB', 'cwC', 'ofA', 'ofB', 'reA', 'reB', 'puA', 'puB', 'puC', 'pod')}, 'cap': S30, 'crn': S30, 'cor': [(0, -1.), (1, -1.), (2, 0.), (2, 68.)]}); NOFLOOR.update(('cwA', 'cwB', 'cwC', 'ofA', 'ofB', 'reA', 'reB', 'puA', 'puB', 'puC', 'cap', 'cor', 'crn', 'bl0', 'bl1', 'bl2'))
PR = {**{'cw' + k: (lambda k=k: cw(k)) for k in 'ABC'}, **{'of' + k: (lambda k=k: of(k)) for k in 'AB'}, **{'re' + k: (lambda k=k: re(k)) for k in 'AB'}, **{'pu' + k: (lambda k=k: pu(k)) for k in 'ABC'}, 'pod': pod, 'cap': cap, 'cor': cor, 'rac': rac, 'rtk': rtk, 'rms': rms, 'rhs': rhs, 'crn': crn, **{f'bb{i}': (lambda i=i: bb(i)) for i in range(4)}, **{f'bl{i}': (lambda i=i: bl(i)) for i in range(3)}}
if __name__ == '__main__': run('sky', PR, '#46c8ff', unit=.1, glows={'glow_lw': '#ffcf8e', 'glow_lc': '#cfe2ff'}, dens={'rms': .5, 'rhs': .6, 'rtk': .7, 'rac': .8, 'cor': .6, **{f'bb{i}': .35 for i in range(4)}, **{f'bl{i}': .4 for i in range(3)}}, ex={'grad': {n: [34, *g] for n, g in (('cwA', (8, 27)), ('cwB', (8, 27)), ('cwC', (8, 27)), ('ofA', (14, 28)), ('ofB', (14, 28)), ('reA', (3, 26)), ('reB', (3, 26)), ('puA', (10, 28)), ('puB', (10, 28)), ('pod', (2, 26)))}, 'err': {'*': .5}})
