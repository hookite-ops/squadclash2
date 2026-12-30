# 흑룡 레일 — 총열을 감고 오르는 동양 용. 사슴뿔 머리가 총구 위로 고개를 들고, 앞발은 불구슬을 움켜쥠. 조준경은 용의 눈
from drg import *
from rail import MAG, Z
HP = (0, 738, 101.0)
def model():
    INFO['hip'] = (130, -170, 225)
    U = hull([(-78, S(18.0, 91)), (-44, S(20.6, 94)), (188, S(21.0, 94)), (194, S(20.0, 92.8))], 'A', 0); trim(U, [(-79, 52), (-60, 55), (195, 55), (195, 99), (-79, 99)], r=0); cut(U, prism(rp([(0, 61), (0, 76), (8, 86), (90, 86), (98, 76), (98, 61)], 3, 4), 4, 45, 'dark', 'x'), box(-10.8, 45, -62, 4, 60, 87, 'dark', r=2), prism(rp([(110, 60), (110, 72), (115, 77), (176, 77), (176, 60)], 3, 4), -45, -13, 'dark', 'x')); add(U)
    for i in range(4): add(*battery((-14.6, 118 + 15.4 * i, 58), (0, 0, 1), 6.2, 24, 'R', 'B', name='ember'))
    lo = prism(rp([(-78, 55.4), (-78, 37, 4), (-60, 29, 8), (-14, 29, 4), (0, 25), (60, 25), (88, 27), (100, 31), (186, 31), (194, 39), (194, 55.4)], 0, 3), -17.4, 17.4, 'S', 'x', ch=3.2); W = prism(rp([(94, 42), (96, 2, 4), (101, -3, 3), (152, -1, 4), (162, 8, 5), (172, 31, 6), (176, 42)], 0, 4), -18.4, 18.4, 'S', 'x', ch=3.4); well = lambda: prism(rect(-14.2, 100, 14.2, 151, 2), -10, 54, 'dark', 'z'); cut(W, well()); cut(lo, well(), box(-9, 45, -62, 98, 50, 70, 'dark')); add(lo, W)
    # ── 앞덮개: 비스듬한 틈 속이 달아오름. 양 끝은 비늘 고리 ──
    add(guard8(198, 498, 21.0, 32, 94, 'A', rows=((69, 78, 4, 18, 6), (51, 60, 4, 18, -6)), low='S', lowz=46, z=Z, r=11, end=.88, nose=18)); add(prism(rp([(-16.4, 43), (-16.4, 82), (-8.6, 90), (8.6, 90), (16.4, 82), (16.4, 43), (8.6, 36), (-8.6, 36)], 2, 3), 191, 201, 'B', 'y')); add(smartrail(-60, 470, 97, 9.0, zb=88))
    glow(lathe([(208, 12.6), (210, 13), (476, 13), (478, 12.6)], 'x', (0, Z), 'y', 18, caps=False), 'ember', 'glow_acc', 'root', 'body@heat'); gs = lambda y: octo(21.0, 32, 94, .56, 13, .56, 13); gs2 = lambda y: octo(float(np.interp(y, [440, 498], [21.0, 18.6])), float(np.interp(y, [440, 498], [32, 35.4])), float(np.interp(y, [440, 498], [94, 90.4])), .56, 12, .56, 12)
    for a, b, s_ in ((200, 219, gs), (452, 474, gs2), (470, 494, gs2)): c = collar(s_, a, b, .1, 2.0, 7.5, 3.0, 'A'); cut(c, box(-9.6, 9.6, a - 20, b + 9, 91.2, 110, 'dark')) if a < 460 else None; add(c)
    add(sguard(43, 100, -1.6, 28, mat='S')); add(tgrip(31, cap='B'))
    # ── 총열과 감아 오르는 용 ──
    with Part('root', 'barrel'): add(gbarrel(500, 790, Z, 11.6, 'B', n=8)); add(lathe([(768, 11.8), (770, 14.4), (789, 14.4), (790, 13)], 'S', (0, Z), seg=36), lathe([(774, 14.4), (774.4, 15.4), (778, 15.4), (778.4, 14.4)], 'R', (0, Z), seg=36, caps=False))
    PT = 63.7; rb = lambda y: float(np.interp(y, [506, 530, 580, 636, 690, 722], [1.4, 3.8, 6.6, 8.2, 10.2, 9.6])); th = lambda y: (90 + (712 - y) / PT * 360) * D2R; pts = [(math.cos(th(y)) * (12.2 + rb(y)), y, Z + math.sin(th(y)) * (12.2 + rb(y))) for y in np.linspace(506, 698, 34)]
    pts += [(-17.6, 704.6, 80.6), (-9.4, 710.4, 87.6), (-1.6, 717.6, 90.2), (0, 726, 92.4)]; C, T = curve(pts, lambda p: Vector((0, p[1], Z)), 6); sy = lambda s: C(s)[0].y; rs = lambda s: rb(sy(s)); sec8 = lambda k=1.0: (lambda s: [(a * rs(s) * k, b * rs(s) * k) for a, b in ((-.46, -1.0), (.46, -1.0), (1.0, -.46), (1.0, .34), (.52, .92), (-.52, .92), (-1.0, .34), (-1.0, -.46))])
    core = loft([[(a, s, b) for a, b in ccw(sec8(.84)(s))] for s in np.linspace(2, T, 74)], 'B', 'core'); add(warp(core, C), bone='root', cat='barrel')
    S_ = [4]; 
    while S_[-1] < T - 9: S_.append(S_[-1] + 7.2 + rs(S_[-1]) * .95)
    S_[-1] = T - 1; seam = {round(q * len(S_)): i for i, q in enumerate((.95, .8, .65, .5, .35, .2))}
    for i in range(len(S_) - 1):
        a, b = S_[i], S_[i + 1]; r = rs(a); o = collar(sec8(), a, b + 2.4, -.5, .10 * r, .62 * r, 1.3, 'A' if r > 2 else 'B', 'R' if r > 3 else None, nn=2); add(warp(o, C), bone='root', cat='barrel')
        if r > 2.6: h = r * .72; f_ = blade([(b - 1, r * .80), (a + (b - a) * .45, r * .96 + h * .35), (a - 3.4, r * .94 + h), (a + .5, r * .96 + h * .14), (a + 1.5, r * .80)], r * .20, 'K' if i % 2 else 'R'); add(warp(f_, C), bone='root', cat='barrel')
        if i in seam: g = lambda y_, q: [(p, y_, q_) for p, q_ in inset(ccw(sec8()(y_)), -q)]; o = loft([g(a - 2.0, -.9), g(a - 1.7, .1), g(a - .4, .1), g(a - .1, -.9)], 'x', 'seam', caps=False); glow(warp(o, C), 'ember', 'glow_acc', 'root', f'barrel@seam{seam[i]}')
    for k in (-1, 0, 1): p0, a_, o_ = C(6); d = (C(6)[0] - C(16)[0]).normalized(); add(tooth(tuple(p0), tuple(d + a_ * k * .55 + o_ * .35), 2.8, 24 - 6 * abs(k), tuple(-a_ * k * 4 - o_ * 3), 'R' if k == 0 else 'W', 6), bone='root', cat='barrel')   # 꼬리 술
    # 다리: 앞발 하나는 불구슬, 나머지는 총열을 움켜쥠
    g = dict(bone='root', cat='barrel', L=9.4, tr=1.6)
    def grip3(at, n, d):
        """at 자리에서 바깥 n, 발가락이 벌어지는 축 d: 총열을 감싸는 발톱 셋"""
        n, d = Vector(n).normalized(), Vector(d).normalized(); ax = Vector((0, at[1], Z)) - Vector(at); ax.normalize(); return [(tuple(d * q * 2.4), tuple(n * .9 + d * q * .5 + ax * .25), tuple(ax * 4.2)) for q in (-1, 0, 1)]
    limb([(-17, 686, 46), (-31, 681, 36.6), (-32.6, 669.6, 37.4)], 4.3, [((2.0, -4.2, 6.6), (.75, -.25, .85), (0, -5, 0)), ((4.6, -5, .8), (1, -.45, -.10), (-1, -5, 4)), ((-.4, -4.6, 6.8), (-.05, -.42, 1), (5, -2.4, 0)), ((3.8, -1.2, -1.8), (.7, -.75, -.5), (-1, 0, 6))], **g)
    a = (10.4, 703, 74.0); limb([(9, 686, 43.6), (28.4, 691, 50.6), (22.0, 700, 70.4), a], 4.0, grip3(a, (-.8, .1, .6), (0, 1, 0)), **g)
    a = (-3.4, 617, 78.0); limb([(20, 604, 72), (22.6, 613, 87.0), (8.4, 617, 83.6), a], 3.6, grip3(a, (-1, 0, 0), (0, 1, 0)), **g); a = (3.4, 596, 50.4); limb([(20.0, 601, 58), (24.6, 593, 47.0), (13.6, 594, 43.4), a], 3.5, grip3(a, (-1, 0, .1), (0, 1, 0)), **g)
    glow(ball((-21.6, 660, 45.0), 9.2, 'x', 14), 'heart', 'glow_acc', 'root', 'barrel@heart')
    # 목 · 머리 (총구 위로 고개를 듦)
    N, T2 = curve([(0, 709, 87.6), (0, 717, 89.4), (0, 726, 92.6), (0, 734, 97.0), (0, 744, 101.0)], lambda p: Vector((0, p[1], Z)), 5); ns = lambda s: [(a * 9.8, b * 9.8) for a, b in ((-.46, -1.0), (.46, -1.0), (1.0, -.46), (1.0, .34), (.52, .92), (-.52, .92), (-1.0, .34), (-1.0, -.46))]; nk = dict(bone='root', cat='sup@neck')
    add(warp(loft([[(a * .84, s, b * .84) for a, b in ccw(ns(s))] for s in np.linspace(3, T2 - 1, 8)], 'B', 'ncore'), N), **nk)
    for a, b in ((4, 13), (11.4, 20.4), (18.8, 28)): add(warp(collar(ns, a, b, -.4, 1.1, 5.4, 2.0, 'A', nn=2), N), warp(blade([(b - 1, 7.8), (a + 4, 12.4), (a - 4.6, 16.4), (a + .6, 10.4), (a + 1.6, 7.8)], 1.9, 'R'), N), **nk)
    pivot('neck', 0, 714, 86); longd().place(Matrix.Translation(HP) @ Matrix.Scale(1.56, 4), cat='sup'); pivot('head', *HP); pivot('jaw', 0, 744.2, 93.2)
    # ── 제퇴기 ──
    with Part('root', 'muz'): add(boxbrake(790.4, 867, Z, 7.4, 20, 18, 3, 'S', slant=6, k=.56, name='ember')); [add(prism(rp([(k * 20.2, 52), (k * 22.6, 56), (k * 22.6, 72), (k * 20.2, 76)], .5, 2), 796, 806, 'R', 'y', ch=.8)) for k in (1, -1)]
    for y in (815, 832, 849): glow(lathe([(y, 7.9), (y + 4, 7.9)], 'x', (0, Z), 'y', 20, caps=False), 'ember', 'glow_acc', 'root', 'muz@heat')
    with Part('bipod'): add(bipod(456, 636, 30, hw=11, mat='B', shell='S'))
    # ── 개머리판: 불꽃 갈기가 흐르는 막 ──
    with Part('root', 'stock'):
        add(buttstock(-78.6, -281, 86, 40, -34, 16.4, drop=9, hk=(.10, .62), wall=16, band=13, mat='A', low='S')); add(prism(rp([(-84, 42), (-78, 42), (-78, 89), (-84, 86)], 1, 2), -15.8, 15.8, 'B', 'x', ch=1.4))
        for i, (a, b, c) in enumerate((((-128, 56), (-196, 47), (-258, 58)), ((-134, 48), (-200, 29), (-258, 34)), ((-146, 40), (-204, 13), (-256, 12)), ((-160, 28), (-210, 0), (-252, -10)))):
            P = catmull([(0, *a), (0, *b), (0, *c)], 8); add(sweep(P, [(.42, -1), (.62, 0), (.42, 1), (-.42, 1), (-.62, 0), (-.42, -1)], 'R' if i % 2 == 0 else 'A', 'flame', sc=list(np.interp(np.linspace(0, 1, len(P)), [0, .55, 1], [1.0, 6.4, 4.6]))))
        c = hull([(-250, sec(12.8, 75, 94, .6, 8, .7, 4, 2)), (-244, sec(14.4, 74, 97, .6, 9, .7, 4, 2)), (-128, sec(14.4, 75, 98, .6, 9, .7, 4, 2)), (-118, sec(12.8, 76, 94, .6, 8, .7, 4, 2))], 'S', 0); add(c); cs = lambda y: sec(14.4, 74, 97.6, .6, 9, .7, 4, 0)
        for y in (-226, -200, -174, -148): add(collar(cs, y, y + 25, -.5, 1.5, 6.5, 2.2, 'A'))
    # ── 용의 눈 조준경 ──
    with Part('root', 'optic'):
        add(digiscope(-60, 176, 132, 25, 97, mat='A', shell='S', legs=(10, 96), glowm='glow_acc')); H = lambda y: [(29 * a, 132 + 25 * b) for a, b in ((-1.0, 0), (-.57, -.92), (.57, -.92), (1.0, 0), (.57, .92), (-.57, .92))]
        for a, b in ((114, 132), (128, 146)): c = collar(lambda y: [(p * (.80 if y < 116 else .92), 132 + (q - 132) * (.80 if y < 116 else .92)) for p, q in H(y)], a, b, .6, 3.0, 7, 2.4, 'A', nn=4); add(c)
        for k in (1, -1): add(horn([(k * x, y, z) for x, y, z in ((14, 160, 158), (18, 142, 169), (23, 118, 173), (25, 94, 171.6))], 4.6, .58, 6, 5, ring=False)[0]); add(ribbon([(k * x, y, z) for x, y, z in ((22, 174, 143), (27.6, 163, 141.4), (31.0, 150, 141.6), (32, 136, 144.6))], [(-2, -1), (1.8, -1.8), (2.4, 0), (.4, 1.7), (-2, 1)], [.5, 1.1, 1.05, .15], 'R', 4))
    ey = [(170, 134.2), (164, 137.4), (156, 138.6), (150.6, 137.2), (153, 133.6), (160, 131.6), (166, 131.8)]
    for k in (1, -1):
        q = prism(rp(ey, .6, 2), *sorted((k * 20, k * 28.6)), 'x', 'x'); cut(q, prism([(159.4, 128), (161, 128), (160.6, 142), (159.2, 142)], -40, 40, 'x', 'x')); glow(q, 'eye', 'glow_eye', 'root', 'optic@eye')
    # ── 움직이는 부품 ──
    with Part('bolt'):
        add(lathe([(-74, 8.4), (-72, 10.2), (120, 10.2), (121, 9)], 'steel', (0, 76), seg=34)); [add(lathe([(y, 9.8), (y + .01, 11.2), (y + 3.4, 11.2), (y + 3.41, 9.8)], 'B', (0, 76), seg=34)) for y in (100, 109)]; add(lathe([(-80, 6), (-79, 9), (-73, 9.8)], 'R', (0, 76), seg=28)); glow(lathe([(20, 10.25), (20.2, 10.7), (84.8, 10.7), (85, 10.25)], 'x', (0, 76), 'y', 30, caps=False), 'ember', 'glow_acc'); add(bolthandle(-41, 69, 20, 50, 17, mat='R'))
    with Part('case'): add(*battery((0, 94, 60), (0, 1, 0), 8.6, 62, 'steel', 'brass'))
    trig('R')
    with Part('magrel'): add(rod((-18.6, 54, 24), (18.6, 54, 24), 3.6, 'R', 20, .9)); add(prism(rp([(88, 27), (94.4, 27), (95.4, 10), (91.6, 6), (88, 10)], 1.8, 3), -14.6, 14.6, 'B', 'x', ch=1.4))
    with Part('mag'):
        add(cellmag(MAG, plate=(24, 96), win=(34, 70), segs=3, shell='A', mat='S', ww=7.4)); add(*slug((0, 104, 10), (0, 1, .04), 8.0, 42))
        for t in (32, 52, 72): add(prism(MAG.poly([(t - 6, 22), (t + 10, 22), (t + 17, 27.4), (t + 4, 24.6)], 3), -2.6, 2.6, 'K', 'x', ch=.9))
    (px, pz), (nx, nz) = facet(20.65, 94, .54, 13, .5); ammo((px, -26, pz), (nx, 0, nz), (0, -1, 0), 27, 10)
def detail():
    for sd_ in ('L', 'R'):
        s = Side(sd_); L = sd_ == 'L'; K = inpoly([(-74, 36), (-58, 32), (-12, 32), (2, 28), (90, 29), (90, 52), (-74, 52)]); cx = (lambda u, v: not (-24 < u < 18 and 32 < v < 50)); scales(s, -72, 90, 28, 52, 7.6, 9.4, 180, lambda u, v: K(u, v) and cx(u, v)); K2 = inpoly([(100, 8), (150, 8), (168, 34), (168, 50), (104, 50)]); scales(s, 100, 168, 4, 50, 7.6, 9.4, 180, K2); [fscrew(s, y, z, 2.0, 'hex', 'R') for y, z in ((186, 42), (186, 84), (-66, 84))]
        fgroove(s, [(230, 64.6), (440, 64.6)], .8, .42)
        if L: scales(s, -58, 96, 63, 84, 7.6, 9.4, 180, inpoly([(-56, 62), (98, 62), (92, 84), (-50, 84)]))
    grip_detail()
    for q, l in ((-1, 14), (1, 11)): add(*lever(q, -2, 40, 17.2, 4.4, l, 8, 'R'))
if __name__ == '__main__':
    reset(); palette(); accent(ACC); palette(); model(); detail(); run('dragon_rail', views=('hip', 'L', 'ql', 'q', ((-.7, .55, .35), (0, 690, 72), 95), ((.6, .7, .3), (0, 690, 72), 95)))
