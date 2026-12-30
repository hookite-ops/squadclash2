# 흑룡 레이저 나이프 — 용이 뿜은 불이 굳어 칼날이 됨. 입에서 솟은 검은 날, 날개 코등이, 비늘 손잡이, 발톱이 쥔 불구슬
from drg import *
H = Vector((0, 30.7, 54.8)); TILT = 77.07; R0 = Matrix.Translation(H) @ Matrix.Rotation(TILT * D2R, 4, 'X')   # 칼날 축 (y = 칼끝, z = 칼등)
EDGE = [(18, -5.0), (42, -10.4), (51, -19.5), (58, -14.2), (74, -15.6), (92, -18.6), (112, -20.0), (134, -19.4), (156, -15.6), (176, -8.6), (190, -.4), (199, 7.6)]
SPINE = [(18, -.6), (43, -.8), (50, 7.4), (56, 11.6), (62, 7.4), (90, 7.8), (124, 9.0), (150, 11.2), (172, 11.8), (188, 10.4), (199, 7.6)]
def lineat(P, y): return float(np.interp(y, [p[0] for p in P], [p[1] for p in P]))
def model():
    INFO['hip'] = (105, -122, 270); INFO['rot'] = {n: TILT for n in ('head', 'jaw', 'heart', 'wing_l', 'wing_r')}
    # ── 칼날: 검은 심 + 양쪽으로 얇아지는 날 ──
    e = [p for p in EDGE if p[0] >= 50]; n_ = [(a + (.0 if i else 3), b + 7.8 - 5.6 * max(0, (a - 134) / 65) ** 1.3) for i, (a, b) in enumerate(e)]; n_[-1] = (194, 7.4); n_[0] = (52.4, -10.6)
    core = prism(rp([(18, -5.0), (42, -10.4), (47, -14)] + n_ + [(p[0], p[1]) for p in SPINE[::-1]], .4, 2), -2.7, 2.7, 'A', 'x', ch=.5)
    vein = rp([(58, 1.4), (66, 3.2), (150, 5.0), (176, 6.6), (150, .4), (110, -3.4), (66, -2.6)], 1.2, 3); cut(core, *[prism(vein, *sorted((q * 1.5, q * 9)), 'B', 'x') for q in (1, -1)]); add(xf(core, R0))
    for q in (1, -1):
        N = len(e); V = [(q * .22, a, b) for a, b in e] + [(q * 2.95, a, b) for a, b in n_] + [(-q * .2, a, b) for a, b in n_]; F = [(i, i + 1, N + i + 1, N + i) for i in range(N - 1)] + [(N + i, N + i + 1, 2 * N + i + 1, 2 * N + i) for i in range(N - 1)] + [(2 * N + i, 2 * N + i + 1, i + 1, i) for i in range(N - 1)] + [(0, N, 2 * N), (N - 1, 3 * N - 1, 2 * N - 1)]; o = mesh(V, F, 'steel'); clean(o); add(xf(o, R0))
        for i in range(3): y = 72 + i * 13; add(xf(blade([(y + 8, 6.6), (y, 9.4), (y - 9, 13.6 - i * .8), (y - 4, 7.4), (y - 5, 6.4)], 1.5, 'K'), R0)) if q > 0 else None
    # 불씨: 칼날을 다섯 토막으로 나눠 불길이 끝으로 흐르게 함 (seam4 밑동 → seam0 끝)
    cuts = [54, 84, 114, 144, 170, 193]; NE = [p for p in n_]
    for i in range(5):
        a, b = cuts[i], cuts[i + 1]; ys = np.linspace(a + .8, b - .8, 7); up = [(y, lineat(NE, y) + .75) for y in ys]; dn = [(y, lineat(NE, y) - .85) for y in ys]; nm = f'body@seam{4 - i}'
        for q in (1, -1):
            glow(xf(prism(ccw(up + dn[::-1]), *sorted((q * 2.45, q * 3.12)), 'x', 'x'), R0), 'ember', 'glow_acc', 'root', nm)
            if i < 4: g = isect(prism(inset(ccw(vein), .9), *sorted((q * 1.45, q * 2.1)), 'x', 'x'), box(-9, 9, a + .6, b - .6, -40, 40, 'x')); glow(xf(g, R0), 'ember', 'glow_acc', 'root', nm)
    # ── 머리: 큰 용을 줄여서, 턱은 칼날을 문 만큼 벌림 ──
    M0 = R0 @ Matrix.Scale(.53, 4); hinge = Matrix.Translation((0, 34, -7)); B = elder(bore=3.2, zb=-6, ny=22, horns=((11.5, 24, 19), (15.6, 11, 29.5), (22.0, -3, 40), (29.5, -14, 52), (33.0, -30, 63)), fr_=.74, seg=8, ridges=6); B.place(M0, cat='body', Mj=M0 @ hinge @ Matrix.Rotation(-17 * D2R, 4, 'X') @ hinge.inverted()); pivot('head', *H); pivot('jaw', *(M0 @ Vector((0, 34, -7))))
    # ── 목 · 날개 코등이 ──
    C, T = curve([(0, 21.5, 26), (0, 24, 36), (0, 27.4, 46), (0, 31.6, 57), (0, 34.4, 66)], lambda p: Vector((0, p[1] + 10, p[2] - 2)), 6); ns = lambda s: [(a * float(np.interp(s, [0, 30], [12.0, 9.2])), b * float(np.interp(s, [0, 30], [13.2, 11.0]))) for a, b in ((-.46, -1.0), (.46, -1.0), (1.0, -.46), (1.0, .40), (.50, 1.0), (-.50, 1.0), (-1.0, .40), (-1.0, -.46))]
    add(warp(loft([[(a * .86, s, b * .86) for a, b in ccw(ns(s))] for s in np.linspace(1, 33, 7)], 'B', 'ncore'), C))
    for a, b in ((3, 14), (11.4, 22), (19.4, 31)): add(warp(collar(ns, a, b, -.6, 1.0, 4.4, 2.0, 'A', nn=3), C), warp(blade([(b - 1, 7), (a + 4, 11.8), (a - 4.4, 16.4), (a + .4, 10.4), (a + 1.6, 8)], 1.7, 'K'), C))
    q = tooth((0, 38, 47.5), (0, 1, -.20), 4.6, 25, (0, 2, -7.5), 'K', 8); add(q, ribbon([(0, 24, 45.5), (0, 33, 47.5), (0, 41, 47.4)], [(-1.1, -.8), (1.1, -.8), (1.1, .8), (-1.1, .8)], [5.6, 5.4, 4.4], 'B', 3))
    for k, n in ((-1, 'wing_l'), (1, 'wing_r')): wing(n, (10.6, -4, 15), (6, 28), [(39, 45), (31, 54.5), (17, 58), (3, 52)], k, x=12.4, r=1.75, scal=.34, cap=False, M=R0)
    for k in (1, -1): glow(xf(xf(lathe([(12.6, 1.9), (13.9, 1.5), (14.0, .02)], 'x', (-4, 15), 'x', 14, caps=False), MIR if k < 0 else Matrix.Identity(4)), R0), 'ember', 'glow_acc', 'root', 'body@' + ('wing_r' if k > 0 else 'wing_l'))
    # ── 손잡이 · 불구슬 ──
    add(pgrip(z0=-70, z1=30, mat='S', cap='B', waves=.5, hw=13.8)); add(prism(rp([(-12.6, -66), (25, -66), (23, -74, 3), (-9, -74, 3)], 0, 3), -13, 13, 'B', 'x', ch=2.6)); add(prism(rp([(-10.6, -72.4), (23.8, -72.4), (22.8, -75.6), (-8.8, -75.6)], .6, 2), -13.7, 13.7, 'R', 'x', ch=1.0))
    ring_ = lambda hw, y0, y1, z: [(hw * math.copysign(abs(math.cos(t)) ** .62, math.cos(t)), (y0 + y1) / 2 + (y1 - y0) / 2 * math.copysign(abs(math.sin(t)) ** .62, math.sin(t)), z) for t in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
    add(loft([ring_(14.6, -3.4, 48.6, 20), ring_(15.6, -3.6, 50.4, 22.4), ring_(15.8, 1.0, 50.8, 29.0), ring_(14.4, 6.4, 47.0, 34.0), ring_(12.6, 10, 42.6, 36.4)], 'A', 'bolster')); add(loft([ring_(16.2, -3.6, 51.2, 24.2), ring_(16.5, -2.6, 51.6, 25.2), ring_(16.5, -1.6, 51.6, 27.0), ring_(16.2, -.6, 51.2, 28.0)], 'R', 'band'))
    glow(ball((0, 4.4, -84.3), 7.6, 'x', 16), 'heart', 'glow_red', 'root', 'body@heart')
    for a in (45, 135, 225, 315): c, s = math.cos(a * D2R), math.sin(a * D2R); P = catmull([(c * 7.6, 5.6 + s * 9.4, -73), (c * 10.4, 5.0 + s * 10.8, -80.4), (c * 8.4, 4.4 + s * 8.4, -88.4), (c * 2.8, 4.4 + s * 2.8, -94.4)], 4); add(sweep(P, circ(0, 0, 1, 7), 'K', 'talon', sc=list(np.interp(np.linspace(0, 1, len(P)), [0, .4, 1], [3.0, 2.5, .3]))))
def detail():
    for sd_ in ('L', 'R'): s = Side(sd_); scales(s, -14, 40, -62, 22, 7.2, 8.6, -90, lambda u, v: gback(v) + 7 < u < gfront(v) - 6)
if __name__ == '__main__':
    reset(); palette(); accent(ACC); palette(); model(); detail(); run('dragon_razor', views=('L', 'R', 'q', 'qf', ((-.55, -.75, .3), (0, 30, 70), 70), ((-.7, .7, .25), (0, 30, 70), 70)))
