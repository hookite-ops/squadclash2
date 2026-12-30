# 스킨 장식 세트 — 모든 총에 붙는 입체 장식 (옆 날개 · 총구 장식 · 총열 둘레를 도는 것). 굽지 않고 스킨 표면(skinfx.js)이 그대로 입혀짐
# 좌표(mm): side = 총 오른쪽 옆면이 x 0 (x 바깥 · y 앞 · z 위, 왼쪽은 게임이 뒤집음) · muz, orb = 총열 축이 원점 (y 앞)
# 재질: a 무늬 장갑 · t 테두리 금속 · f 뼈대 · b c 스킨 색 금속 · g h 빛 · x 수정      움직임: 이름 뒤 @flap @spin @spin2 @spin3 @bob
from drg import *
KIT = {}
_xf = xf
def xf(o, m): return [xf(q, m) for q in o] if isinstance(o, (list, tuple)) else _xf(o, m)
def put(key, *os): KIT.setdefault(key, []).extend(flat(os))
def pol(r, a, lean=.3, x0=3, y0=0, z0=0): return (x0 + lean * r, y0 - r * math.cos(a * D2R), z0 + r * math.sin(a * D2R))
def feather(a, L, w=12, mat='a', r0=8, curl=16, lean=.3, x0=3, t=.16, n=6, tip=.08, o=(0, 0), blunt=.72):
    """뒤로 뻗는 깃 하나 (a 각도: 0 뒤 · 90 위)"""
    P = [pol(r0 + (L - r0) * u, a + curl * u * u, lean, x0, *o) for u in np.linspace(0, 1, n)]; return sweep(P, [(-w / 2, 0), (0, w * t), (w / 2, 0), (0, -w * t)], mat, 'feather', up=(1, 0, 0), sc=list(np.interp(np.linspace(0, 1, n), [0, .25, blunt, 1], [.34, .92, 1.0, tip])))
def blade3(pts, x0, x1, mat='a', lean=0.0, ch=1.2, at=(0, 0)):
    """옆면에 붙는 두꺼운 판 (pts = (y, z)), 바깥으로 기울임"""
    o = prism(rp(pts, .6, 2), x0, x1, mat, 'x', ch=ch)
    if lean:
        for v in o.data.vertices: v.co.x += lean * math.hypot(v.co.y - at[0], v.co.z - at[1])
    return o
def crystal(p, d, L, r, mat='x', seg=6, tw=0, tip=.62):
    d = Vector(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); p = Vector(p); R = []
    for h, k in ((0, .62), (.12, .86), (tip, 1.0)): R.append([tuple(p + d * L * h + (u * math.cos(tw + i * 2 * math.pi / seg) + v * math.sin(tw + i * 2 * math.pi / seg)) * r * k) for i in range(seg)])
    V = [q for ring in R for q in ring] + [tuple(p + d * L + (u * .12 + v * .05) * r), tuple(p)]; n = seg; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)] + [(2 * n + i, 2 * n + (i + 1) % n, 3 * n) for i in range(n)] + [((i + 1) % n, i, 3 * n + 1) for i in range(n)]
    return mesh(V, F, mat, 'crystal')
def brill(p, d, r, mat='x', seg=8):
    """브릴리언트 컷 보석"""
    d = Vector(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); p = Vector(p); ring = lambda h, k, o=0: [tuple(p + d * r * h + (u * math.cos((i + o) * 2 * math.pi / seg) + v * math.sin((i + o) * 2 * math.pi / seg)) * r * k) for i in range(seg)]
    V = ring(.42, .56) + ring(.2, .9, .5) + ring(0, 1.0) + ring(-.35, .62, .5) + [tuple(p - d * r * .95)]; n = seg; F = [tuple(range(n))]
    for a, b, s in ((0, 1, 0), (1, 2, 1), (2, 3, 0)):
        for i in range(n): F += [(a * n + i, a * n + (i + 1) % n, b * n + (i + s) % n), (a * n + (i + 1) % n, b * n + (i + s) % n, b * n + (i + s + 1) % n)] if s == 0 else [(a * n + i, b * n + i, b * n + (i + 1) % n), (a * n + i, a * n + (i + 1) % n, b * n + (i + 1) % n)]
    F += [(3 * n + i, 3 * n + (i + 1) % n, 4 * n) for i in range(n)]; return mesh(V, F, mat, 'gem')
def star(p, d, r0, r1, n, t, mat):
    P = [((r0 if i % 2 == 0 else r1) * math.sin(i * math.pi / n), (r0 if i % 2 == 0 else r1) * math.cos(i * math.pi / n)) for i in range(2 * n)]; N = 2 * n; V = [(0, *q) for q in P] + [(t, 0, 0), (-t, 0, 0)]; o = mesh(V, [(i, (i + 1) % N, N) for i in range(N)] + [((i + 1) % N, i, N + 1) for i in range(N)], mat, 'star'); q = Vector((1, 0, 0)).rotation_difference(Vector(d).normalized()); return xf(o, Matrix.Translation(p) @ q.to_matrix().to_4x4())
def hub(r=9, t=5, mat='t', core='g', seg=28, z=0, y=0): return [lathe([(-2.5, r * .8), (-2.5, r), (t * .5, r), (t, r * .82), (t, r * .62), (t * .55, r * .56)], mat, (y, z), 'x', seg), lathe([(t * .5, r * .56), (t * .9, r * .4), (t * 1.02, .02)], core, (y, z), 'x', seg, caps=False)]
def ringy(y0, y1, r0, r1, mat, seg=40, a0=0): return lathe([(y0, r0), (y0, r1 - .8), (y0 + .8, r1), (y1 - .8, r1), (y1, r1 - .8), (y1, r0)], mat, (0, 0), 'y', seg, a0=a0, closed=True) if False else tubeh(y0, y1, r1, r0, mat, (0, 0), 'y', seg, .8)
def arc(R, a0, a1, w, t, mat, y=0, n=None, tilt=None):
    n = n or max(4, int(abs(a1 - a0) / 9)); o = loft([[(R * math.cos(a * D2R) + dr * math.cos(a * D2R), y + dy, R * math.sin(a * D2R) + dr * math.sin(a * D2R)) for dr, dy in ((0, -w / 2), (t, -w / 2), (t, w / 2), (0, w / 2))] for a in np.linspace(a0, a1, n + 1)], mat, 'arc'); return xf(o, tilt) if tilt else o
def around(n, f, a0=0): return [xf(o, Matrix.Rotation(-(a0 + 360 * i / n) * D2R, 4, 'Y')) for i in range(n) for o in flat([f(i)])]
def tilt(ax, d, ay=None, d2=0): m = Matrix.Rotation(d * D2R, 4, ax); return m @ Matrix.Rotation(d2 * D2R, 4, ay) if ay else m
def flat(L):
    for q in L:
        if isinstance(q, (list, tuple)): yield from flat(q)
        elif q is not None: yield q
def batwing(memb='a', bone='f', tipm='t', lean=.34, k=1.0, A=((66, 58), (44, 82), (20, 94), (-4, 84)), z0=0):
    w = Vector(pol(30 * k, 58, lean, 3, 0, z0)); o = [sweep(catmull([(3, 0, z0), tuple(Vector(pol(17 * k, 40, lean, 4, 0, z0))), tuple(w)], 4), circ(0, 0, 1, 7), bone, 'arm', sc=[4.2 * k] * 9 if False else list(np.linspace(4.4, 2.8, len(catmull([(0, 0, 0), (1, 0, 0), (2, 0, 0)], 4)))))]; T = [Vector(pol(L * k, a, lean, 3, 0, z0)) for a, L in A]; root = Vector((3, 6, z0 - 6))
    for i, t in enumerate(T):
        mid = (w + t) / 2 + Vector((1.5, 0, 5 * k)); P = catmull([tuple(w), tuple(mid), tuple(t)], 5); o.append(sweep(P, circ(0, 0, 1, 6), bone, 'finger', sc=list(np.linspace(2.3, 1.1, len(P))))); d = (t - mid).normalized(); o.append(tooth(tuple(t - d * 2), tuple(d), 1.6, 13 * k, (0, 0, 3), tipm, 6))
    o.append(tooth(tuple(w), (0, .5, 1), 2.4, 15 * k, (0, -3, 0), tipm, 6)); E = [list(T)[i] for i in range(len(T))] + [Vector(pol(34 * k, -16, lean, 3, 0, z0))]
    for i in range(len(E) - 1):
        a, b = E[i], E[i + 1]; n = 6; edge = [a.lerp(b, u) + (w - a.lerp(b, u)) * .30 * math.sin(math.pi * u) for u in np.linspace(0, 1, n)]; base = [w.lerp(Vector((3, -3, z0 - 3)), .0 if i < len(E) - 2 else u) for u in np.linspace(0, 1, n)]; V = [tuple(p + Vector((s_, 0, 0))) for s_ in (.5, -.5) for p in base + edge]; N = 2 * n; F = [(j, j + 1, n + j + 1, n + j) for j in range(n - 1)] + [(N + j + 1, N + j, N + n + j, N + n + j + 1) for j in range(n - 1)] + [(n + j, n + j + 1, N + n + j + 1, N + n + j) for j in range(n - 1)]; o.append(weld(mesh(V, F, memb, 'memb')) if False else mesh(V, F, memb, 'memb'))
    return o
def capsule(y0, y1, z, x, r, mat, seg=18): return lathe([(y0, .02), (y0 + r * .3, r * .7), (y0 + r, r), (y1 - r, r), (y1 - r * .3, r * .7), (y1, .02)], mat, (x, z), 'y', seg)

def phoenix():
    k = ('phoenix', 'side', 'flap')
    for i, (a, L) in enumerate(((60, 58), (49, 70), (38, 82), (27, 92), (16, 98), (5, 96), (-6, 86), (-16, 70))): put(k, feather(a - 12, L, 14.5, 'a', curl=20, lean=.36 - .012 * i), feather(a - 12, L * .97, 4.6, 'g', r0=L * .5, curl=20, lean=.36 - .012 * i, x0=4.6))
    for i, (a, L) in enumerate(((62, 34), (46, 42), (30, 48), (13, 48), (-4, 42), (-18, 32))): put(k, feather(a - 10, L, 13, 't', curl=16, lean=.34, x0=5.8))
    put((k[0], 'side', 'base'), hub(9.5, 9)), put(k, ball((3, 0, 0), 6.2, 'f', 16)); put(k, sweep(catmull([(5, 2, 0), pol(20, 78, .36, 5), pol(38, 74, .36, 5), pol(52, 62, .36, 5)], 5), circ(0, 0, 1, 7), 't', 'lead', sc=list(np.linspace(4.2, 1.0, 16))))
    m = ('phoenix', 'muz', ''); put(m, ringy(-16, -6, 10.5, 15.5, 't')); put(m, around(9, lambda i: sweep([(0, -10, 13), (0, -18, 19), (0, -30, 23.5 + (i % 2) * 3), (0, -46 - (i % 2) * 8, 24 + (i % 2) * 5)], [(-5.5, 0), (0, 1.3), (5.5, 0), (0, -1.3)], 'a' if i % 2 else 't', 'flame', up=(0, 0, 1), sc=[.7, 1.0, .75, .06])))
def aqua(name='aqua', col='a'):
    k = (name, 'side', 'flap'); L = [([(4, -9), (8, 4), (-58, 30), (-86, 34), (-60, 17), (-16, 0)], 3, 7.4, 'a'), ([(4, -11), (6, -4), (-20, -1), (-72, 13), (-92, 12), (-62, 1), (-14, -11)], 5, 10.4, 'a' if name == 'aqua' else 'b'), ([(2, -14), (4, -9), (-16, -13), (-60, -7), (-74, -10), (-50, -18), (-10, -20)], 3, 7.4, 'f')]
    for q, x0, x1, m in L: put(k, blade3(q, x0, x1, m, .26))
    for q in ([(-22, 14), (-56, 27), (-57, 25), (-22, 12)], [(-24, -3.4), (-68, 9.4), (-68, 7.6), (-24, -5.4)]): put(k, blade3(q, 6.8 if q[0][1] > 0 else 9.8, 8.0 if q[0][1] > 0 else 11.2, 'g', .26, ch=.1))
    put((name, 'side', 'base'), prism(rp([(-14, -9), (-14, 7), (6, 10), (12, 2), (10, -10), (0, -14)], 2, 3), -2, 5, 'f', 'x', ch=1.4)); put(k, ball((4, 0, 0), 7, 't', 16)); put(k, blade3([(-6, 8), (-2, 8), (-26, 44), (-29, 46)], 5, 7.6, 't', .2, .6))
    m = (name, 'muz', ''); put(m, tubeh(-20, -4, 16.5, 10.5, 'a', (0, 0), 'y', 8, 1.6), ringy(-13.5, -11, 15.8, 17.6, 'g', 8), ringy(-24, -19, 10.5, 14, 'f', 8))
    for q in (1, -1): put(m, prism(rp([(q * 2, 15), (q * 4, 20), (q * 20, 33), (q * 37, 44), (q * 27, 31), (q * 11, 17)], .3, 2), -14, -10.6, 't', 'y', ch=.9), prism(rp([(q * 15, -4), (q * 24, -9), (q * 27, -17), (q * 14, -10)], .3, 2), -16, -8, 'b', 'y', ch=.8))
    if name == 'aqua': put((name, 'orb', 'spin'), around(3, lambda i: [arc(27, 0, 86, 2.2, 1.6, 'g'), crystal((26 * math.cos(1.62), 0, 26 * math.sin(1.62) + 0), (-.9, 0, .15), 10, 2.4, 'x')]))
def crimson(): aqua('crimson')
def dragon():
    k = ('dragon', 'side', 'flap'); put(k, batwing('a', 'f', 't')); put((k[0], 'side', 'base'), hub(7, 6, 't')), put(k, ball((3, 0, 0), 6.2, 'f', 16))
    m = ('dragon', 'muz', ''); B = hatch(); S_ = Matrix.Translation((0, -26, 21)) @ Matrix.Scale(.92, 4); mp = {'A': 'a', 'S': 'a', 'B': 'f', 'R': 'b', 'W': 'b', 'H': 'c', 'K': 'f'}
    for n, L in B.P.items():
        for o in L: o = xf(o, S_); [o.data.materials.__setitem__(i, M(mp.get(q.name, 'f'))) for i, q in enumerate(o.data.materials)]; put(m, o)
    for n, o, nm, mat in B.G: o = xf(o, S_); o.data.materials.clear(); o.data.materials.append(M('h' if 'eye' in mat else 'g')); put(m, o)
    put(m, ringy(-46, -36, 10.5, 15, 'f'), ringy(-43, -39, 15, 16.6, 't')); put(m, sweep(catmull([(0, -58, 12), (0, -50, 15.5), (0, -42, 18.5), (0, -33, 21)], 4), circ(0, 0, 1, 8), 'a', 'neck', sc=list(np.linspace(4, 10.5, 13))))
    put(m, around(6, lambda i: tooth((0, -37, 13), (0, 1, .25), 2.6, 20, (0, 0, -5), 'c', 6), 30))
def halloween():
    k = ('halloween', 'side', 'flap'); put(k, batwing('a', 'f', 'h', .34, 1.0)); p = pumpkin((7, 2, 0), 10); put(('halloween', 'side', 'base'), p)
    put(('halloween', 'orb', 'spin'), around(3, lambda i: pumpkin((27, 0, 0), 6.2)))
    m = ('halloween', 'muz', ''); put(m, ringy(-14, -6, 10.5, 15, 'f')); put(m, around(6, lambda i: tooth((0, -10, 14), (0, -.55, 1), 3.2, 20, (0, -9, 0), 'b', 6)))
def pumpkin(p, r):
    o = []; n = 24; V = []; H = np.linspace(-1, 1, 9)
    for h in H:
        for i in range(n): a = i * 2 * math.pi / n; q = r * math.sqrt(max(0, 1 - (h * .97) ** 2)) ** .9 * (1 - .11 * abs(math.cos(a * 4)) ** 6); V.append((p[0] + q * math.cos(a), p[1] + q * math.sin(a), p[2] + h * r * .84))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(H) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple(range((len(H) - 1) * n, len(H) * n))]; b = mesh(V, F, 'b', 'pump'); o.append(b); x = p[0] + r * .6
    for s in (1, -1): o.append(prism([(p[1] + s * r * .16, p[2] + r * .05), (p[1] + s * r * .56, p[2] + r * .08), (p[1] + s * r * .34, p[2] + r * .44)], x, p[0] + r * 1.03 - r * .06, 'h', 'x'))
    zz = [(-.62, .02), (-.42, -.1), (-.3, -.02), (-.12, -.14), (0, -.05), (.12, -.14), (.3, -.02), (.42, -.1), (.62, .02), (.42, -.34), (.26, -.26), (.1, -.42), (-.06, -.32), (-.22, -.42), (-.42, -.3)]; o.append(prism([(p[1] + a * r, p[2] + (b_ - .08) * r) for a, b_ in zz], x - r * .1, p[0] + r * .92, 'h', 'x')); o.append(rod((p[0], p[1], p[2] + r * .7), (p[0] - r * .1, p[1] - r * .15, p[2] + r * 1.15), r * .13, 'f', 8)); return o
def gold():
    k = ('gold', 'side', 'flap'); P = catmull([(4, 10, -10), pol(24, 8, .24, 5), pol(56, 14, .24, 5), pol(84, 27, .24, 5)], 6); put(k, sweep(P, circ(0, 0, 1, 6), 't', 'stem', sc=list(np.linspace(2.6, .8, len(P)))))
    for i in range(8):
        q = Vector(P[2 + i * 2]) if 2 + i * 2 < len(P) else Vector(P[-1]); s = 1 - i * .055
        for d in ((-.75, .9), (-.95, -.55)): e = q + Vector((6, d[0] * 26 * s, d[1] * 26 * s)); m_ = (q + e) / 2 + Vector((3, 0, 2)); put(k, sweep([tuple(q), tuple(m_), tuple(e)], [(-5, 0), (0, 1.1), (5, 0), (0, -1.1)], 't' if i % 2 else 'a', 'leaf', up=(1, 0, 0), sc=[.35, 1.05 * s, .05]))
    put((k[0], 'side', 'base'), hub(9, 7, 't', 'x')), put(k, ball((3, 0, 0), 6.2, 'f', 16)); m = ('gold', 'muz', ''); put(m, ringy(-24, -8, 10.5, 15, 'a'), ringy(-23, -20, 14.6, 17, 't'), ringy(-12, -9, 14.6, 17, 't'))
    put(m, around(8, lambda i: [prism(rp([(-5.6, 0), (5.6, 0), (3.4, 8), (0, 21), (-3.4, 8)], .4, 2), 15, 17.4, 't', 'z', ch=.6) if False else xf(prism(rp([(-5.4, 0), (5.4, 0), (3.2, 7), (0, 20), (-3.2, 7)], .4, 2), 15.2, 17.6, 't', 'z', ch=.6), Matrix.Translation((0, -10, 0))), ball((0, 11, 16.4), 2.1, 't', 10), brill((0, -16, 15.2), (0, 0, 1), 3.4, 'x')]))
def platinum():
    k = ('platinum', 'side', 'flap')
    for i, (a, L, w) in enumerate(((38, 74, 15), (17, 96, 17), (-5, 82, 14))): put(k, feather(a - 8, L, w, 'a', curl=10, lean=.26, x0=4 + i, blunt=.45, tip=.03, n=7), feather(a - 8, L * .82, 2.6, 'g', r0=20, curl=8.5, lean=.26, x0=7 + i, blunt=.6))
    put((k[0], 'side', 'base'), hub(9, 8, 't')), put(k, ball((3, 0, 0), 6.2, 'f', 16)); put(('platinum', 'orb', 'spin'), [arc(26, a, a + 84, 3.6, 1.8, 't') for a in (0, 120, 240)], [arc(28.2, a + 8, a + 76, 1.2, .8, 'g') for a in (0, 120, 240)])
    put(('platinum', 'orb', 'spin2'), [arc(21, a, a + 50, 2, 1.4, 'b', y=-14) for a in (0, 90, 180, 270)]); m = ('platinum', 'muz', ''); put(m, ringy(-10, -3, 10.5, 14.5, 'a', 6), ringy(-7.4, -5.6, 14, 15.4, 'g', 6))
def diamond():
    k = ('diamond', 'side', 'base'); put(k, brill((6, 0, 0), (1, 0, 0), 14)); put(k, tubeh(-1, 7, 16.4, 13.6, 't', (0, 0), 'x', 32, .8)); put(k, [rod((4, 15 * math.cos(a), 15 * math.sin(a)), (11, 11 * math.cos(a), 11 * math.sin(a)), 1.4, 't', 8) for a in np.arange(6) * math.pi / 3 + .3]); k = ('diamond', 'side', 'flap')
    for i, (a, r, s) in enumerate(((22, 30, 8), (-6, 31, 7.4), (47, 29, 6), (13, 47, 6.4), (32, 46, 5), (-6, 50, 5), (20, 62, 4.4), (5, 66, 3.6), (14, 78, 3))): p = pol(r, a, .16, 4); put(k, brill(p, (1, -.25, .2), s), xf(tubeh(-1.6, 1.0, s * 1.14, s * .92, 't', (0, 0), 'x', 20, .3), Matrix.Translation(p)))
    put(('diamond', 'orb', 'spin'), around(4, lambda i: brill((26, 0, 0), (1, 0, 0), 5.4))); m = ('diamond', 'muz', ''); put(m, ringy(-14, -5, 10.5, 15, 't')); put(m, around(8, lambda i: crystal((0, -9, 14), (0, .72 if i % 2 else .5, 1), 20 if i % 2 == 0 else 13, 4.2, 'x')))
def ice():
    k = ('ice', 'side', '')
    for a, L, r, t in ((4, 88, 8.4, .2), (24, 74, 7.4, .3), (45, 54, 6.6, .4), (-14, 58, 6.4, .34), (13, 52, 6.0, .62), (62, 36, 5.2, .5), (-32, 34, 5.0, .5), (34, 40, 4.6, .8), (100, 24, 4.4, .6)): p = Vector((1, 0, 0)); put(k, crystal(tuple(p), pol(1, a, 0, t), L, r, 'x', 6, a))
    put(('ice', 'muz', ''), ringy(-16, -8, 10.5, 14, 'a'), around(9, lambda i: crystal((0, -12, 12), (0, -.55 + .3 * (i % 3), 1), 15 + 8 * (i % 3), 3.6 + .5 * (i % 2), 'x'))); put(('ice', 'orb', 'spin'), around(5, lambda i: xf(crystal((25 + 3 * (i % 2), -6 + 4 * (i % 3), -6), (.2, .3, 1), 13, 2.9, 'x'), Matrix.Identity(4))))
def rock(p, r, sd, mat='f'):
    rng = np.random.default_rng(sd); V, F = ico2(); V = V * (1 + rng.uniform(-.24, .2, (len(V), 1))) * r * np.array([1, 1.15, .85]) + np.array(p); return mesh(V, F, mat, 'rock')
def ico2():
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, radius=1); V = np.array([v.co[:] for v in b.verts]); F = [tuple(v.index for v in f.verts) for f in b.faces]; b.free(); return V, F
def lava():
    k = ('lava', 'side', '')
    for i, (a, L, r) in enumerate(((3, 84, 10), (25, 72, 9), (47, 52, 8), (-17, 58, 8))): P = [pol(q * L, a + 14 * q * q, .26, 3) for q in (0, .3, .62, 1)]; put(k, sweep(P, [(1, .1), (.45, .8), (-.55, .85), (-1, 0), (-.4, -.9), (.6, -.7)], 'a', 'spike', up=(1, 0, 0), sc=[r, r * .94, r * .56, .4])); put(k, sweep([(p[0] + r * .62 * q, p[1], p[2]) for p, q in zip(P, (1.25, 1.18, .8, .1))], [(-1, -.8), (0, 1), (1, -.8)], 'g', 'vein', up=(1, 0, 0), sc=[1.6, 2.0, 1.3, .3]))
    put(('lava', 'side', 'base'), rock((2, 2, 0), 12, 3, 'a')); put(('lava', 'orb', 'spin'), around(4, lambda i: [rock((27, 0, 0), 5.2 + (i % 2), 10 + i, 'f'), rock((27, 0, 0), 4.6 + (i % 2), 30 + i, 'g')])); put(('lava', 'muz', ''), ringy(-16, -6, 10.5, 15, 'f', 9), around(6, lambda i: sweep([(0, -12, 14), (0, -2, 20), (0, 12, 19)], [(-3.4, -2), (3.4, -2), (0, 3)], 'a', 'claw', up=(0, 0, 1), sc=[1.2, 1, .1])))
def obsidian():
    k = ('obsidian', 'side', 'flap')
    for i, (a, L, w) in enumerate(((56, 60, 15), (36, 82, 17), (14, 98, 18), (-8, 84, 15), (-28, 54, 12))): put(k, feather(a - 6, L, w, 'x', curl=9, lean=.3, x0=3 + i * .6, blunt=.36, tip=.03, t=.2), feather(a - 6, L * .94, 2.4, 'g', r0=12, curl=9, lean=.3, x0=6.2 + i * .6, blunt=.5))
    put((k[0], 'side', 'base'), hub(8, 8, 'f')), put(k, ball((3, 0, 0), 6.2, 'f', 16)); put(('obsidian', 'orb', 'spin'), around(6, lambda i: crystal((26 + 2 * (i % 2), -10 + 3 * (i % 3), 0), (.1, 1, .25), 20 - 4 * (i % 3), 3.2, 'x', 4))); put(('obsidian', 'muz', ''), ringy(-14, -6, 10.5, 14.5, 'f', 6), around(6, lambda i: crystal((0, -10, 12), (0, -.8 + .35 * (i % 2), 1), 26 - 7 * (i % 2), 4, 'x', 4)))
def damascus():
    k = ('damascus', 'side', '')
    for i, (a, L) in enumerate(((26, 96), (10, 104), (-6, 92))): put(k, feather(a - 4, L, 9.5, 'a', r0=22, curl=8, lean=.14, x0=5 + 2 * i, blunt=.8, tip=.12, t=.12, n=8)); d = Vector(pol(1, a - 4, .14, 0)); p0, p1, p2 = Vector(pol(-14, a - 4, .14, 5 + 2 * i)), Vector(pol(18, a - 4, .14, 5 + 2 * i)), Vector(pol(22, a - 4, .14, 5 + 2 * i)); put(k, rod(tuple(p0), tuple(p1), 3.2, 'c', 10, .6), rod(tuple(p1), tuple(p2), 7, 't', 18, .6), rod(tuple(p0 - (p1 - p0).normalized() * 3), tuple(p0), 3.7, 't', 10, .6))
    m = ('damascus', 'muz', ''); o = tubeh(-10, -6.6, 24, 10.5, 't', (0, 0), 'y', 48, .9); cut(o, *around(4, lambda i: prism(circ(0, 17.4, 3.6, 18), -20, 0, 'f', 'y'), 45), *around(4, lambda i: prism(rp([(-2, 15), (2, 15), (3.4, 20.4), (-3.4, 20.4)], .8, 3), -20, 0, 'f', 'y'))); put(m, o, ringy(-22, -10, 10.5, 14, 'c'))
    for q in (1, -1): P = catmull([(q * 3, -11, 21), (q * 15, -12, 31), (q * 25, -13, 42), (q * 25, -14, 56)], 6); put(m, sweep(P, [(-3.4, 0), (0, 1.2), (3.4, 0), (0, -1.2)], 't', 'maedate', up=(0, 1, 0), sc=list(np.interp(np.linspace(0, 1, len(P)), [0, .4, 1], [1.2, 1.25, .08]))))
    put(m, star((0, -8.6, 24), (0, 1, 0), 7, 3.4, 8, 2.4, 'c')); put(('damascus', 'muz', 'bob'), rod((9, -14, -12), (11, -14, -40), .9, 'c', 6), ball((11, -14, -42), 3, 't', 12), lathe([(-66, 4.2), (-58, 3.9), (-48, 3.2), (-44, 1.4)], 'c', (11, -14), 'z', 14))
def atomic():
    k = ('atomic', 'side', ''); put(k, capsule(-60, 6, 4, 12, 8.4, 'x'), capsule(-56, 2, 4, 12, 5.2, 'g')); [put(k, lathe([(y, 6), (y + .4, 9.8), (y + 7, 9.8), (y + 7.4, 6)], m, (12, 4), 'y', 24)) for y, m in ((-64, 'f'), (-32, 't'), (1, 'f'))]; put(k, box(0, 8, -58, -48, -2, 10, 'f', ch=1.4), box(0, 8, -6, 4, -2, 10, 'f', ch=1.4), cable([(12, -64, 4), (14, -78, 2), (8, -84, -10), (1, -80, -22)], 1.8, 'f', 8, 5), cable([(12, 8, 4), (15, 20, 2), (10, 28, -8), (1, 30, -14)], 1.8, 'g', 8, 5))
    put(k, blade3([(-60, 14), (-6, 14), (-14, 22), (-66, 30)], 8, 11, 'a', 0, .8)); T = [(None, 0), ('X', 62), ('X', -62)]
    for i, (n, d) in enumerate((('spin', 0), ('spin2', 64), ('spin3', -64))): R = 27; put(('atomic', 'orb', n), xf(tubeh(-.8, .8, R + .9, R - .9, 't', (0, 0), 'y', 56, .2), tilt('X', d)), xf(ball((R, 0, 0), 3.6, 'g', 14), tilt('X', d)), xf(ball((-R, 0, 0), 2.4, 'g', 12), tilt('X', d)))
    put(('atomic', 'muz', ''), ringy(-14, -4, 10.5, 15, 'a', 6), ringy(-10.4, -7.8, 14.6, 16, 'g', 6))
def orion():
    k = ('orion', 'side', 'bob'); put(k, star((9, -14, 4), (1, 0, 0), 27, 5.4, 4, 5.4, 'c'), xf(star((0, 0, 0), (1, 0, 0), 16, 4.4, 4, 5, 'b'), Matrix.Translation((8.4, -14, 4)) @ Matrix.Rotation(45 * D2R, 4, 'X')), ball((14, -14, 4), 3.8, 'h', 14), tubeh(6.4, 8.8, 21.4, 19.6, 'c', (-14, 4), 'x', 48, .4), tubeh(6.8, 8.4, 25.6, 24.8, 'g', (-14, 4), 'x', 48, .2))
    for a, r, s in ((8, 48, 2.6), (20, 60, 2.0), (2, 70, 2.4), (14, 84, 1.8), (28, 78, 1.5)): put(k, star(pol(r, a, .05, 8, -8, 4), (1, 0, 0), s * 2.6, s * .8, 4, s * .8, 'h'))
    put(('orion', 'side', ''), box(-1, 6, -24, -4, -4, 12, 'f', ch=1.6)); [put(('orion', 'orb', n), xf(tubeh(-1.5, 1.5, R + 1.1, R - 1.1, 'c', (0, 0), 'y', 56, .3), tilt('X', d)), xf(star((R, 0, 0), (0, 1, 0), 6, 2, 4, 1.8, 'h'), tilt('X', d)), xf(ball((-R, 0, 0), 2.8, 'b', 14), tilt('X', d))) for n, R, d in (('spin', 28, 24), ('spin2', 23, -58))]
    put(('orion', 'muz', ''), ringy(-12, -4, 10.5, 14.6, 'c'), around(8, lambda i: star((0, -8, 17), (0, 1, 0), 5.4 if i % 2 == 0 else 3, 1.4, 4, 1.4, 'c')))
def galaxy():
    k = ('galaxy', 'side', 'bob'); put(k, ball((12, -10, 4), 12, 'a', 24), xf(tubeh(-.6, .6, 23, 15.4, 'g', (0, 0), 'z', 56, .1), Matrix.Translation((12, -10, 4)) @ tilt('X', 24, 'Y', 28)), xf(tubeh(-.7, .7, 27.4, 24.6, 'h', (0, 0), 'z', 56, .1), Matrix.Translation((12, -10, 4)) @ tilt('X', 24, 'Y', 28)), ball((13, -48, 16), 5, 'b', 16), ball((10, -68, 6), 3.4, 'c', 14), star((9, -56, -6), (1, 0, 0), 7, 1.9, 4, 1.6, 'h'), star((9, -84, 14), (1, 0, 0), 5, 1.4, 4, 1.2, 'h'))
    put(('galaxy', 'side', ''), prism(rp([(-24, -6), (-24, 14), (4, 14), (8, 4), (4, -6)], 3, 3), -1, 3.4, 't', 'x', ch=1)); put(('galaxy', 'orb', 'spin'), [ball((27, 0, 0), 4.6, 'b', 16), xf(tubeh(-.4, .4, 9, 6, 'h', (0, 0), 'z', 32, .1), Matrix.Translation((27, 0, 0)) @ tilt('X', 30)), ball((-22, -4, 12), 3, 'c', 14), star((4, 4, -26), (0, 1, 0), 7, 1.8, 4, 1.5, 'h')], arc(27, 24, 150, .9, .9, 'g'), arc(24.6, 175, 260, .9, .9, 'g')); put(('galaxy', 'muz', ''), ringy(-12, -4, 10.5, 14.4, 't'), ringy(-9, -7, 14, 15.4, 'g'))
def aurora():
    k = ('aurora', 'side', 'flap')
    for i, (a, L) in enumerate(((58, 56), (42, 74), (26, 88), (10, 94), (-6, 84), (-22, 62))): put(k, feather(a - 8, L, 12, 'x', curl=18, lean=.3, x0=3 + i * .4, blunt=.62, t=.1), feather(a - 8, L * .98, 3, 'g' if i % 2 else 'h', r0=16, curl=18, lean=.3, x0=5 + i * .4))
    put((k[0], 'side', 'base'), hub(8, 8, 't')), put(k, ball((3, 0, 0), 6.2, 'f', 16))
    for n, m, a0 in (('spin', 'g', 0), ('spin2', 'h', 180)): P = [(25 * math.cos(a0 * D2R + u * 7.4), -20 + 34 * u, 25 * math.sin(a0 * D2R + u * 7.4)) for u in np.linspace(0, 1, 34)]; put(('aurora', 'orb', n), sweep(P, [(-3, -.35), (3, -.35), (3, .35), (-3, .35)], m, 'veil', up=(0, 1, 0), sc=list(np.sin(np.linspace(.06, math.pi - .06, 34)))))
    put(('aurora', 'muz', ''), ringy(-12, -4, 10.5, 14.4, 't'), around(6, lambda i: crystal((0, -8, 13), (0, .5, 1), 14, 3, 'x', 4)))
def darkmatter():
    k = ('darkmatter', 'side', 'bob')
    for i, (a, L) in enumerate(((52, 64), (28, 88), (6, 98), (-16, 78), (-38, 48))): P = catmull([pol(4, a, .3, 3), pol(L * .4, a + 12, .34, 4), pol(L * .72, a - 6, .34, 4), pol(L, a + 14, .3, 4)], 5); put(k, sweep(P, circ(0, 0, 1, 7), 'f', 'tend', sc=list(np.interp(np.linspace(0, 1, len(P)), [0, .3, 1], [6.4, 5.2, .3])))); put(k, sweep([(p[0] + 5.0 * (1 - j / len(P)), p[1], p[2]) for j, p in enumerate(P)], [(-1, -.5), (0, .8), (1, -.5)], 'g', 'vein', up=(1, 0, 0), sc=list(np.linspace(1.7, .2, len(P)))))
    put(('darkmatter', 'side', 'base'), ball((9, 0, 0), 10.5, 'f', 24), xf(tubeh(-.5, .5, 21, 12.4, 'g', (0, 0), 'z', 56, .1), Matrix.Translation((9, 0, 0)) @ tilt('X', 18, 'Y', 62)), xf(tubeh(-.8, .8, 14.6, 11.8, 'h', (0, 0), 'z', 48, .1), Matrix.Translation((9, 0, 0)) @ tilt('X', 18, 'Y', 62)))
    [put(('darkmatter', 'orb', n), [arc(R, a, a + w, 2.4, 1.6, m, y=y) for a in s]) for n, R, s, w, m, y in (('spin', 27, (0, 180), 120, 'g', 0), ('spin2', 23, (40, 160, 280), 60, 'h', -10), ('spin3', 29, (90, 270), 50, 'f', 8))]; put(('darkmatter', 'orb', 'spin3'), around(5, lambda i: crystal((25, 6, 0), (.1, 1, .2), 12, 2.6, 'x', 4))); put(('darkmatter', 'muz', ''), ringy(-13, -4, 10.5, 14.6, 'f'), around(5, lambda i: tooth((0, -8, 13), (0, .8, .7), 3, 24, (0, 0, -12), 'f', 6)))
def neon():
    k = ('neon', 'side', ''); put(k, blade3([(6, -10), (10, 0), (-10, 12), (-70, 34), (-84, 34), (-50, 12), (-20, -10)], 2, 6, 'a', .2), blade3([(-8, 6), (-66, 28), (-67, 26), (-8, 3.6)], 5.6, 7.2, 'g', .2, .1), blade3([(-4, -4), (-44, 9), (-45, 7), (-4, -6.4)], 5.6, 7.2, 'h', .2, .1), blade3([(-72, 34), (-76, 34), (-96, 58), (-98, 58)], 3, 5, 'g', .2, .1)); put((k[0], 'side', 'base'), hub(6, 9, 'f')), put(k, ball((3, 0, 0), 6.2, 'f', 16))
    put(('neon', 'orb', 'spin'), [arc(26, a, a + w, 2, 1, 'g') for a, w in ((0, 100), (112, 24), (150, 130), (296, 40))]); put(('neon', 'orb', 'spin2'), [arc(22, a, a + w, 1.6, .9, 'h', y=-9) for a, w in ((0, 60), (72, 12), (120, 150), (300, 40))]); put(('neon', 'muz', ''), ringy(-12, -4, 10.5, 14, 'f', 8), ringy(-9, -7, 13.6, 15, 'g', 8))
def carbon():
    k = ('carbon', 'side', ''); put(k, blade3([(12, -10), (12, -4), (-20, 6), (-78, 22), (-92, 22), (-84, 12), (-30, -8)], 6, 9.4, 'a', .1), blade3([(8, 4), (4, 9), (-30, 20), (-70, 36), (-82, 36), (-74, 27), (-30, 9)], 6, 9.4, 'a', .1), blade3([(-78, 10), (-70, 44), (-92, 44), (-98, 10)], 15, 18, 'b' if False else 'c', 0, .8)); put(k, box(-1, 8, -4, 8, -8, 8, 'f', ch=1.4), box(-1, 9, -44, -34, -4, 14, 'f', ch=1.4)); put(('carbon', 'muz', ''), ringy(-18, -4, 10.5, 14.4, 'f'), ringy(-12, -9, 14, 15.6, 'c'))
def tiger():
    k = ('tiger', 'side', '')
    for i, (a, L) in enumerate(((34, 66), (14, 84), (-6, 74))): P = catmull([pol(0, a, .2, 5), pol(L * .5, a - 4, .32, 6), pol(L, a + 18, .16, 6)], 5); put(k, sweep(P, [(-1, 0), (0, .8), (1, 0), (0, -.8)], 'c', 'claw', up=(1, 0, 0), sc=list(np.interp(np.linspace(0, 1, len(P)), [0, .3, 1], [6.4, 6.4, .2]))), lathe([(-3, 7.6), (3, 7.6), (4, 6)], 't', (0, 0), 'x', 16) if False else ball((5, -2 - i, 9 - 9 * i), 7.6, 'a', 16))
    put(('tiger', 'muz', ''), ringy(-18, -6, 10.5, 15, 'a'), ringy(-8, -5, 14, 16, 't'), around(4, lambda i: tooth((0, -8, 14), (0, 1, .3), 3.4, 26, (0, 0, -10), 'c', 7), 45))
def blossom(p, d, r):
    o = []; q = Vector((1, 0, 0)).rotation_difference(Vector(d).normalized()).to_matrix().to_4x4(); T = Matrix.Translation(p) @ q
    for i in range(5):
        a = i * 72 * D2R; c, s = math.cos(a), math.sin(a); f = lambda u, w, h: (h, r * (u * c - w * s), r * (u * s + w * c)); V = [f(.08, 0, .2 * r), f(.5, .36, .28 * r), f(.92, .26, .5 * r), f(.8, 0, .4 * r), f(.92, -.26, .5 * r), f(.5, -.36, .28 * r), f(.5, 0, .12 * r)]; o.append(xf(mesh(V + [(x - .06 * r, y, z) for x, y, z in V], [(0, 1, 6), (1, 2, 3, 6), (6, 3, 4, 5), (0, 6, 5)] + [(13, 8, 7), (13, 10, 9, 8), (12, 11, 10, 13), (12, 13, 7)] + [(j, j + 7, (j + 1) % 6 + 7, (j + 1) % 6) for j in range(6)], 'c' if i % 2 else 'b', 'petal'), T))
    o.append(xf(ball((.3 * r, 0, 0), .2 * r, 't', 10), T)); return o
def sakura():
    k = ('sakura', 'side', ''); P = catmull([(3, 22, -12), (5, 0, -4), (9, -30, 8), (13, -62, 14), (16, -88, 30)], 6); put(k, sweep(P, circ(0, 0, 1, 7), 'f', 'branch', sc=list(np.linspace(3.2, 1.0, len(P))))); Q = catmull([(9, -30, 8), (14, -44, 24), (17, -58, 36)], 5); put(k, sweep(Q, circ(0, 0, 1, 6), 'f', 'twig', sc=list(np.linspace(1.9, .8, len(Q)))))
    for p, r in (((9, 4, -1), 11), ((13, -26, 14), 12.5), ((12, -20, -4), 8), ((16, -52, 17), 11), ((19, -58, 38), 9.5), ((17, -40, 24), 7.5), ((18, -76, 24), 9), ((18, -92, 33), 7), ((14, -64, 6), 7)): put(k, blossom(p, (1, -.15 + .3 * math.sin(p[1]), .25 * math.cos(p[1])), r))
    put(('sakura', 'orb', 'spin'), around(7, lambda i: xf(blossom((0, 0, 0), (.4, 1, .3 * i), 4.6), Matrix.Translation((24 + 4 * (i % 2), -12 + 5 * (i % 4), 0))) if i % 3 == 0 else sweep([(24 + 3 * (i % 2), -10 + 6 * (i % 4), -4), (26 + 3 * (i % 2), -9 + 6 * (i % 4), 0), (24 + 3 * (i % 2), -8 + 6 * (i % 4), 4)], [(-2.6, 0), (0, .4), (2.6, 0), (0, -.4)], 'g', 'petal', up=(1, 0, 0), sc=[.2, 1, .3]))); put(('sakura', 'muz', ''), ringy(-14, -6, 10.5, 14, 't'), around(5, lambda i: blossom((0, -9, 15), (0, .35, 1), 6)))
ALL = [carbon, tiger, sakura, ice, neon, lava, gold, galaxy, aurora, halloween, platinum, damascus, obsidian, diamond, atomic, orion, darkmatter, crimson, dragon, phoenix, aqua]
if __name__ == '__main__':
    reset(); palette(); only = sys.argv[2:]
    for f in ALL:
        if not only or f.__name__ in only: f()
    out = {}; sc = bpy.context.scene; keep = []
    for (sk, slot, an), L in KIT.items():
        by = {}
        for o in L: by.setdefault(o.data.materials[o.data.polygons[0].material_index].name if len(o.data.materials) else 'f', []).append(o)
        for m, S_ in by.items():
            if m == 'g' or m == 'h': pass
            j = join(S_, f'{sk}|{slot}|{an}|{m}') if len(S_) > 1 else S_[0]; j.name = f'{sk}|{slot}|{an}|{m}'; j.data.materials.clear(); j.data.materials.append(M(m))
            for p in j.data.polygons: p.material_index = 0; p.use_smooth = m not in ('x',)
            sm = bpy.context.view_layer; j.data.set_sharp_from_angle(angle=(32 if m != 'x' else 1) * D2R)
            n = sum(len(p.vertices) - 2 for p in j.data.polygons); out[sk] = out.get(sk, 0) + n; keep.append(j)
    print('삼각형', sum(out.values()), out)
    for o in list(bpy.data.objects):
        if o not in keep: bpy.data.objects.remove(o)
    bpy.ops.export_scene.gltf(filepath=sys.argv[1] + '/kits_raw.glb', export_format='GLB', export_yup=False, export_apply=True, export_animations=False, export_texcoords=False, export_materials='EXPORT')
    bpy.ops.wm.save_as_mainfile(filepath=sys.argv[1] + '/kits.blend')
