# 1인칭 로봇 팔·손 (모든 총이 같이 씀). 마디마다 자기 뼈 좌표: y 뼈 방향 · +x 손등 쪽 · z 옆 (오른손은 +z 가 검지 쪽). 왼손은 좌우로 뒤집어 씀
from comps import *
SEG = {'index': (42, 25, 21), 'middle': (46, 28, 22), 'ring': (43, 26, 21), 'pinky': (34, 19, 17.5), 'thumb': (40, 32, 26)}
WID = {'index': (18.6, 17.6, 16.4), 'middle': (19.4, 18.4, 17.0), 'ring': (18.6, 17.6, 16.2), 'pinky': (17.0, 16.2, 15.0), 'thumb': (22.5, 21, 19.6)}
def ring(y, p): return [(x, y, z) for z, x in ccw(p)]
def capsec(w, x0, x1, tw=.6, c=5.2, r=1.5, bw=1.0): # 위가 깎인 껍질 단면 (z, x)
    return rp([(-w * bw, x0), (w * bw, x0), (w, x0 + .8), (w, x1 - c), (w * tw, x1), (-w * tw, x1), (-w, x1 - c), (-w, x0 + .8)], 0, 3) if r <= 0 else rp([(-w * bw, x0, .01), (w * bw, x0, .01), (w, x0 + .8, .01), (w, x1 - c, r), (w * tw, x1, r), (-w * tw, x1, r), (-w, x1 - c, r), (-w, x0 + .8, .01)], 0, 3)
def shell(st, mat='cer', cap=.9):
    R = []; f = lambda p, d: inset(ccw(p), d); R.append([(x, st[0][0], z) for z, x in f(st[0][1], cap)]); st = [(st[0][0] + cap, st[0][1])] + list(st[1:-1]) + [(st[-1][0] - cap, st[-1][1])]
    for y, p in st: R.append([(x, y, z) for z, x in ccw(p)])
    R.append([(x, st[-1][0] + cap, z) for z, x in f(st[-1][1], cap)]); return loft(R, mat, 'shell')
def hinge(r, w, mat='gm', y=0, x=0): # 마디 관절: 옆으로 누운 원통 + 옆 뚜껑
    h = w / 2; return lathe([(-h - .5, r * .62), (-h - .1, r * .78), (-h, r - .9), (-h + .9, r), (h - .9, r), (h, r - .9), (h + .1, r * .78), (h + .5, r * .62)], mat, (x, y), 'z', 22)
def finger(name):
    a, b, c = SEG[name]; w1, w2, w3 = [w / 2 for w in WID[name]]; th = name == 'thumb'; k = 1.12 if th else 1.0
    for i, (L, w) in enumerate(((a, w1), (b, w2), (c, w3)), 1):
        D = (9.9, 9.4, 8.7)[i - 1] * k * (.93 if name == 'pinky' else 1); r = (8.2, 7.6, 7.0)[i - 1] * k * (.93 if name == 'pinky' else 1)
        with Part(f'{name}{i}'):
            add(hinge(r, w * 2 - 1.2, 'gm2')); s0 = r * .62; end = L - (7.6 if i < 3 else 0) * k
            if i < 3:
                add(shell([(1.0, capsec(w * .74, -D * .78, D * .5, .7, 3)), (L + 1.5, capsec(w2 * .74 if i == 1 else w3 * .74, -D * .74, D * .45, .7, 3))], 'gm', .8))
                add(shell([(s0, capsec(w * .90, -1.2, D * .92, .56, 4.6 * k)), (s0 + 4, capsec(w * .985, -1.8, D, .56, 5 * k)), (end - 3, capsec(w * .95, -1.8, D * .96, .56, 4.8 * k)), (end + .5, capsec(w * .88, -1.0, D * .88, .56, 4.4 * k))], 'cer', .8))
                p = shell([(s0 + 1.5, [(z, -x) for z, x in capsec(w * .78, D * .42, D * .98, .62, 2.6)]), (end - 1, [(z, -x) for z, x in capsec(w * .74, D * .42, D * .95, .62, 2.6)])], 'grip', .9)
                add(p)
            else:
                t = L; f = lambda y: math.sqrt(max(0, 1 - max(0, (y - t * .55) / (t * .47)) ** 2))
                ys = [s0, s0 + 3.4, t * .55, t * .72, t * .86, t * .95, t]; add(shell([(y, capsec(w * (.88 if q == 0 else .98) * (.35 + .65 * f(y)), -1.4, 1.4 + (D - 1.4) * (.9 if q == 0 else 1) * (.25 + .75 * f(y)), .56, 1.0 + 3.6 * f(y), 1.2)) for q, y in enumerate(ys)], 'cer', .5))
                add(shell([(1.0, [(z, -x) for z, x in capsec(w * .74, -D * .3, D * .8, .62, 2.6)])] + [(y, [(z, -x) for z, x in capsec(w * .9 * (.4 + .6 * f(y)), .8, 1.6 + (D * .95 - 1.6) * (.3 + .7 * f(y)), .6, 1.0 + 2.4 * f(y), 1.2)]) for y in (s0 + 1, t * .4, t * .62, t * .8, t * .92, t * 1.0)], 'grip', .5))
            for sg in (-1, 1):
                s = Side(((0, 0, sg), (0, 1, 0), (1, 0, 0))); o, _, _ = fring(s, 0, 0, [(r * .60, .1), (r * .56, .32), (r * .40, .32), (r * .36, .02), (r * .18, .02)], 'steel', 20); addf(o, *s.key)
            if i == 1 and not th: s = Side(((1, 0, 0), (0, 1, 0), (0, 0, 1))); fgroove(s, [(s0 + 6, -w * .30), (end - 5, -w * .30)], .55, .32); fgroove(s, [(s0 + 6, w * .30), (end - 5, w * .30)], .55, .32)
            if i == 2 and not th: glowline(Side(((1, 0, 0), (0, 1, 0), (0, 0, 1))), [(L * .36, 0), (L * .60, 0)], 1.3, lift=.2)
def hand():
    with Part('hand'):
        # 손바닥 속 뼈대
        pal = shell([(6, capsec(19, -11, 9, .8, 5)), (26, capsec(27, -13, 9.5, .8, 5)), (60, capsec(38, -13, 9.5, .82, 5)), (96, capsec(41, -12, 9, .82, 5))], 'gm', 1.2); move(pal, 0, 0, -4.5)
        kn = [(4, -20), (4, 19), (20, 27), (60, 32.5), (88, 33), (89.5, 12), (90, -10), (82, -31.5), (70, -50), (54, -50), (26, -34), (12, -24)]; isect(pal, xf(prism(rp([(y, z) for y, z in kn], 5, 4), -40, 40, 'gm', 'x', ch=0), Matrix.Identity(4))); add(pal)
        # 손등 흰 판: 활처럼 휜 위쪽
        def arc(w0, w1, h, e=5.0, n=9):
            P = [(w0, 5.0), (w1, 5.0)]; c = (w0 + w1) / 2; W = (w1 - w0) / 2
            for i in range(n + 1): t = 1 - 2 * i / n; P.append((c + W * t, h - e * abs(t) ** 2.6))
            return P
        pl = loft([[(x, y, z) for z, x in ccw(arc(a, b, h, e))] for y, a, b, h, e in ((14, -26, 24, 11.5, 2.4), (24, -34, 30, 15.0, 3.2), (44, -44, 35, 17.6, 4.4), (66, -54, 37, 18.2, 5.0), (90, -54, 38, 16.8, 5.4))], 'cer', 'plate')
        ol = [(19, -15), (19, 14), (30, 24), (58, 30.5), (80, 31.5), (83.5, 22), (84, 3), (83.5, -9), (76, -29), (65, -47), (52, -46), (30, -29)]; isect(pl, prism(rp(ol, 4, 3), 0, 40, 'cer', 'x')); bevel(pl, 1.1, 1, 34); add(pl)
        for (y, z), w in zip(((95.2, 22.3), (96.6, 0), (90.2, -21.4), (78.9, -40.3)), (18.6, 19.4, 18.6, 17)): add(xf(shell([(-15, capsec(w * .40, -8, 8.0, .7, 3)), (0, capsec(w * .35, -7, 6.5, .7, 3))], 'gm2', .8), Matrix.Translation((0, y, z))))
        # 손바닥 완충재
        for o in ((prism(rp([(30, -34), (72, -45), (80, -26), (34, -12)], 6, 4), -15.6, -9, 'grip', 'x', ch0=2.2)), (prism(rp([(66, -8), (80, -20), (86, 24), (68, 26)], 5, 4), -15.4, -9, 'grip', 'x', ch0=2.0)), (prism(rp([(16, 6), (50, 8), (48, 28), (24, 25)], 6, 4), -16.4, -9, 'grip', 'x', ch0=2.6))): add(o)
        # 손목
        add(lathe([(-14, 14), (-12, 18.6), (-9, 19.4), (-6, 18.6), (-4.4, 17.2), (-2.8, 18.8), (0, 19.4), (2.8, 18.8), (4.4, 17.2), (6, 18.4), (9, 18.8), (12, 17.6), (15, 14)], 'rub', (0, -1), 'y', 28))
        add(xf(shell([(8, capsec(20, -13, 12.5, .62, 7, 2)), (17.5, capsec(20.5, -13.5, 13.2, .62, 7, 2))], 'gm2', 1.0), Matrix.Translation((0, 0, -1))))
        s = Side(((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        for a, b in (((30, 10), (82, 11.5)), ((30, -6), (82, -11)), ((34, -20), (76, -31))): fgroove(s, [a, b], .8, .45)
        fgroove(s, [(24, -17), (24, 16)], .8, .45); fscrew(s, 27.5, 19, 1.7, 'hex', 'gm'); fscrew(s, 62, -45, 1.7, 'hex', 'gm'); fscrew(s, 78, 27.5, 1.7, 'hex', 'gm')
        glowline(s, [(36, 21), (70, 23.5)], 1.5, lift=.2)
def oval(rx, rz, n=28, e=2.5, x=0, flat=0): # 둥근 네모 단면 (z,x). flat: 손등 쪽을 납작하게
    P = []
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); q = abs(c) ** (2 / e) * math.copysign(1, c) * rz, abs(s) ** (2 / e) * math.copysign(1, s) * rx; P.append((q[0], min(q[1], rx - flat) + x))
    return P
def fore(k, side):
    with Part(k):
        st = [(22, 41, 40), (34, 46, 44), (70, 48.5, 46), (120, 45.5, 43), (170, 40, 37.5), (215, 34, 32), (250, 29.5, 28), (258, 28.2, 26.8)]
        S = loft([[(x, y, z) for z, x in ccw(oval(a * .965, b * .965, 32, 2.6))] for y, a, b in ((20.8, 41, 40),)] + [[(x, y, z) for z, x in ccw(oval(a, b, 32, 2.6))] for y, a, b in st] + [[(x, y, z) for z, x in ccw(oval(27, 25.6, 32, 2.6))] for y in (259.2,)], 'cer', 'fore')
        # 손등 쪽 긴 창: 안쪽 뼈대가 보임
        cut(S, prism(rp([(92, -12), (112, -19), (196, -15.5), (216, -8), (216, 8), (196, 15.5), (112, 19), (92, 12)], 5, 4), 22, 80, 'cer', 'x')); 
        add(S); add(loft([[(x, y, z) for z, x in ccw(oval(a, b, 24, 2.6))] for y, a, b in ((24, 37, 36), (90, 42.5, 40), (150, 38.5, 36), (215, 31, 29), (256, 25, 24))], 'gm', 'in'))
        rib = loft([[(x + h, y, z) for z, x in ccw(rect(-w, -9, w, 0, 1.2, 2))] for y, h, w in ((101, 41.6, 6.2), (112, 43.3, 9.6), (190, 35.2, 7.6), (207, 32.2, 4.4))], 'gm2', 'rib'); bevel(rib, .9, 1, 40); add(rib)
        # 손목 고리
        add(lathe([(256, 23), (257, 25.6), (268, 24.6), (269, 23.4), (271, 23.4), (272, 24.2), (279, 23.2), (281, 20.8)], 'gm', (0, 0), 'y', 36)); add(lathe([(278, 17), (280, 19.4), (283, 18.4), (286, 19.6), (289, 18.6), (292, 15)], 'rub', (0, 0), 'y', 28))
        # 팔꿈치
        add(lathe([(-14, 20), (-10, 30), (2, 36.5), (12, 39), (20, 39.4), (24, 38)], 'gm', (0, 0), 'y', 36)); add(lathe([(-44, 24), (-42, 27), (42, 27), (44, 24)], 'gm2', (0, 0), 'z', 32))
        s = Side(((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        fgroove(s, [(46, -24), (84, -24), (100, -30), (236, -20)], .9, .5, r=4); fgroove(s, [(46, 24), (84, 24), (100, 30), (236, 20)], .9, .5, r=4); fgroove(s, [(232, -30), (232, 30)], .9, .5)
        for y, z in ((40, -26), (40, 26), (244, -13), (244, 13)): fscrew(s, y, z, 2.2, 'hex', 'gm')
        for i in range(5): fgroove(s, [(122 + i * 7, -5), (122 + i * 7, 5)], 2.4, .45, wall=.3)
        glowline(s, [(164, 0), (200, 0)], 2.0, lift=.25)
        o, _, _ = fring(s, 66, 0, [(10.5, .1), (10.2, .42), (8.8, .42), (8.5, .02), (6.4, .02), (6.2, .3), (2.2, .3), (2.0, 0)], 'gm2', 32); addf(o, *s.key)
        for q, tx, y, h, f in ((1, 'SC-02', 150, 8.2, 'Orbitron'), (-1, 'UNIT 07', 146, 4.6, 'ChakraPetch')): # 왼팔은 나중에 뒤집히므로 글자를 미리 뒤집어 둠
            T = Side(((.72, 0, .69 * q), (0, 1, 0), (-.69 * q, 0, .72))); ftext(T, tx, y, 0, h, 'ink', f, ang=180, wsc=-1 if side == 'L' else 1, sp=1.0 if q > 0 else 1.4)
            fflat(T, para(y + 30, y + 32.4, -4.5, 4.5, 3), 'acc'); fflat(T, para(y + 34.4, y + 36.8, -4.5, 4.5, 3), 'acc')
        for sg in (-1, 1):
            Z = Side(((0, 0, sg), (0, 1, 0), (1, 0, 0))); fgroove(Z, [(60, -14), (60, 12), (74, 22), (150, 18)], .9, .5, r=4); fvent(Z, 178, -6, 206, -6, 2.6); fvent(Z, 178, 4, 206, 4, 2.6)
def upper():
    with Part('upper'):
        S = loft([[(x, y, z) for z, x in ccw(oval(a, b, 28, 2.6))] for y, a, b in ((34, 46, 48), (36, 48, 50), (90, 53, 56), (170, 50, 52), (240, 42, 44), (242, 40, 42))], 'cer', 'up'); add(S)
        add(lathe([(-20, 20), (-12, 34), (6, 44), (34, 45), (38, 40)], 'gm', (0, 0), 'y', 32)); add(lathe([(236, 34), (240, 37), (258, 35), (274, 30), (282, 24), (284, 14)], 'gm', (0, 0), 'y', 32))
        s = Side(((1, 0, 0), (0, 1, 0), (0, 0, 1))); fgroove(s, [(50, -26), (150, -26), (170, -16), (236, -16)], 1, .5, r=4); fgroove(s, [(50, 26), (150, 26), (170, 16), (236, 16)], 1, .5, r=4)
def model():
    hand(); [finger(f) for f in SEG]; fore('foreR', 'R'); fore('foreL', 'L'); upper()
def imp(P, N): return np.ones(len(P))
if __name__ == '__main__':
    reset(); accent('#38bdf8'); out = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else ''; model()
    print('조각', sum(len(v) for v in GROUPS.values()), '면', sum(len(o.data.polygons) for v in GROUPS.values() for o in v))
    if mode != 'full': import armsprev; armsprev.run(out + '/arms_p.jpg')
    if mode: process('arms', out, 1024 if mode == 'fast' else 2048, '#38bdf8', fast=mode == 'fast')
