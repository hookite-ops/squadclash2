# 통째로 다른 무기: 몸통·앞덮개·총열·개머리판이라는 총의 칸을 쓰지 않음. 세트마다 전혀 다른 물건(용 · 상어 · 하프 · 전차 …) 하나가 총 노릇을 함
# 남기는 것은 손이 닿는 자리(손잡이·왼손·방아쇠), 조준선, 총구 끝 자리뿐. 모양은 whole_*.py 의 form(c) 하나로 그리고, 긴 총·권총마다 Ctx 가 길이와 크기를 맞춤
from themes import *
import themes_a, themes_b, themes_c, themes_d
from kits import xf
A_ = [-262, -60, 0, 100, 230, 282, 340, 594]   # 그림을 그리는 기준 자리: 꼬리 · 손 뒤 · 방아쇠 · 탄창 · 왼손 앞뒤 · 총구
class Ctx:
    def __init__(c, s, g):
        c.s, c.g, c.Z = s, g, g.Z; c.long = g.kind == 'long'; c.e = e = (g.muz or g.sl or g.bar or (0, 250))[1]
        if g.id == 'hammer': c.e = e = 574
        if c.long:
            c.h = h = g.hand or (g.vg and g.vg[0]) or (g.pump and (g.pump[0] + g.pump[1]) / 2 - 3) or 125; d = min(52, (h - 60) * .6); c.k = 1.12 if g.big else .84 if g.small else 1.0
            c.B = [g.stk[0], -60, 0, min(100, h - d - 14), h - d, h, h + 58, e]
        else: c.k = .56; c.B = [-100, -44, -12, 62, 100, 110, 122, e + 5]
        c.free = [q for q in ((g.hand and (g.hand - 50, g.hand + 56)),) if q]
    def y(c, v): return c.B[0] + (v - A_[0]) * c.k if v < A_[0] else c.B[-1] + (v - A_[-1]) * c.k if v > A_[-1] else float(np.interp(v, A_, c.B))
    def z(c, v): return c.Z + (v - 62) * c.k
    def P(c, L): return [(q[0] * c.k, c.y(q[1]), c.z(q[2])) if len(q) == 3 else (c.y(q[0]), c.z(q[1])) for q in L]   # 기준 그림 → 이 총 (y 는 구간마다, x·z 는 크기만)
    def at(c, y, z, L): Y, Z = c.y(y), c.z(z); return [(q[0] * c.k, Y + q[1] * c.k, Z + q[2] * c.k) if len(q) == 3 else (Y + q[0] * c.k, Z + q[1] * c.k) for q in L]                      # 한 점 둘레의 찌그러지지 않는 그림
    def w(c, L): return [v * c.k for v in L]
    def add(c, role, *os):
        g = c.g
        for o in flat(os):
            if o is None: continue
            a, b = bbox(o); m = (a + b) / 2
            if c.long: key = {'muz': ('root', g.muz[3] if g.muz else 'muz'), 'barrel': ('root', 'barrel'), 'stock': ('root', 'stock')}.get(role, ('root', 'body'))
            elif g.kind == 'pistol': key = ('root' if g.muz and g.muz[3] == 'sup' else 'slide', g.muz[3] if g.muz else 'muz') if role == 'muz' else ('slide' if m[2] > 52 and role != 'stock' else 'root', 'body')
            elif g.kind == 'punk': key = ('barrels' if m[1] > 80 and role != 'stock' else 'root', role if role in ('muz', 'stock') else 'body')
            else: key = ('root', role if role in ('muz', 'stock') else 'body')
            add(o, bone=key[0], cat=key[1])
    def top(c, y, w=14): # 그 자리의 등 높이
        z = hitmax((0, y, 60), Vector((0, 0, 1)), Vector((0, 1, 0)), Vector((1, 0, 0)), w, 5, [k for k in GROUPS if k[0] in ('root', 'slide', 'barrels', 'cover') and k[1] in ('body', 'barrel', 'muz', 'sup', 'stock')]); return 60 + z if z > -90 else c.Z

# ── 여러 세트가 같이 쓰는 조형 ──────────────────────────────────────
def path(P, n=60):
    """점들을 지나는 곡선: 길이 비율 t → (자리, 방향)"""
    Q = np.array(catmull(P, 10), float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; T = L / L[-1]
    def f(t): p = np.array([np.interp(t, T, Q[:, i]) for i in range(3)]); a, b = [np.array([np.interp(np.clip(t + s, 0, 1), T, Q[:, i]) for i in range(3)]) for s in (-.012, .012)]; return p, (b - a) / (np.linalg.norm(b - a) + 1e-9)
    f.L = L[-1]; return f
def basis(d): d = Vector(d); s = Vector((1, 0, 0)); s = (s - d * s.dot(d)).normalized(); return s, s.cross(d)   # 옆, 등쪽
def armor(P, W, H, n, mat='a', rim='t', fl=.16, e=2.3, mats=None, a=0, b=1):
    """굽은 몸을 따라 앞으로 벌어진 마디판이 겹침 (P 는 앞 → 뒤)"""
    f = path(P); U = np.linspace(0, 1, len(W)); w, h = PchipInterpolator(U, W), PchipInterpolator(U, H); o = []; pr = sup(e, 20)
    for i in range(n):
        t0, t1 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; q = [tuple(f(t)[0]) for t in (min(1, t1 + (t1 - t0) * .25), (t0 + t1) / 2, t0)]; ww = [float(w(min(1, t1))) * (1 - fl), float(w((t0 + t1) / 2)) * (1 - fl * .4), float(w(t0))]; hh = [float(h(min(1, t1))) * (1 - fl), float(h((t0 + t1) / 2)) * (1 - fl * .4), float(h(t0))]
        o.append(limb(q, ww, hh, (mats[i % len(mats)] if mats else mat), pr, 2)); r = path([tuple(v) for v in q[::-1]])
        if rim: o.append(limb([tuple(r(0)[0]), tuple(r(.1)[0])], [ww[2] * 1.02, ww[2] * .99], [hh[2] * 1.02, hh[2] * .99], rim, pr, 1, sm=False))
    return o
def around_path(P, W, H, T, A, f_, jit=0):
    """굽은 몸 둘레에 f_(뿌리, 뒤쪽, 바깥쪽, t, a) 조각을 심음. T 자리(0~1), A 각도(도, 90 = 등)"""
    f = path(P); U = np.linspace(0, 1, len(W)); w, h = PchipInterpolator(U, W), PchipInterpolator(U, H); o = []
    for i, t in enumerate(T):
        p, d = f(t); s, v = basis(d); 
        if v.z < 0 and abs(v.z) > .3: s, v = -s, -v
        for j, a in enumerate(A): r = a * D2R; out = s * math.cos(r) * float(w(t)) + v * math.sin(r) * float(h(t)); o += flat([f_(Vector(p) + out * .9, Vector(d), out.normalized(), t, a)])
    return o
def web(B, mat='c', t=1.3, sc=.24, m=4):
    """뼈 B[i] (같은 수의 점) 사이를 잇는 막. 가장자리는 안으로 휨"""
    B = [np.array(catmull(b, 4), float) for b in B]; n = len(B[0]); G = []
    for j in range(len(B) - 1):
        for q in range(m + (j == len(B) - 2)):
            u = q / m; v = np.linspace(0, 1 - sc * math.sin(math.pi * u), n); a, b = [np.stack([np.interp(v, np.linspace(0, 1, n), X[:, i]) for i in range(3)], 1) for X in (B[j], B[j + 1])]; G.append(a + (b - a) * u)
    G = np.array(G); m_ = len(G); N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-6; N[:, 0] = N[:, 1]; V = np.concatenate([(G + N * t / 2).reshape(-1, 3), (G - N * t / 2).reshape(-1, 3)]); k = m_ * n; I = lambda i, j: i * n + j; F = []
    for i in range(m_ - 1):
        for j in range(n - 1): F += [(I(i, j), I(i + 1, j), I(i + 1, j + 1), I(i, j + 1)), (k + I(i, j + 1), k + I(i + 1, j + 1), k + I(i + 1, j), k + I(i, j))]
        for j in (0, n - 1): F.append((I(i, j), k + I(i, j), k + I(i + 1, j), I(i + 1, j)) if j == 0 else (I(i + 1, j), k + I(i + 1, j), k + I(i, j), I(i, j)))
    for j in range(n - 1): F += [(I(0, j + 1), k + I(0, j + 1), k + I(0, j), I(0, j)), (I(m_ - 1, j), k + I(m_ - 1, j), k + I(m_ - 1, j + 1), I(m_ - 1, j + 1))]
    return mesh([tuple(v) for v in V], F, mat, 'web')
def batwings(c, root, wrist, tips, r=4.2, memb='c', bone='t', sc=.26, claw=True):
    """어깨 → 손목 → 손가락 끝들 (기준 그림 좌표, 한쪽만 주면 양쪽)"""
    R, W, T = c.P([root])[0], c.P([wrist])[0], c.P(tips); k = c.k; o = [vine([R, tuple((np.array(R) + np.array(W)) / 2 + np.array([3, 0, 7]) * k), W], [r * 1.5 * k, r * 1.05 * k, r * 1.1 * k], None, bone, 9, 5)]; B = []
    for q in T: m = (np.array(W) + np.array(q)) / 2 + np.array([4, 0, 7]) * k; B.append([W, tuple(m), q]); o.append(vine([W, tuple(m), q], [r * .9 * k, r * .55 * k, .7], None, bone, 7, 5))
    B.append([W, tuple((np.array(W) + np.array(R)) / 2 + np.array([1, 0, -5]) * k), tuple(np.array(R) + np.array([0, -14, -16]) * k)]); o.append(web(B, memb, 1.4, sc))
    if claw: o.append(tooth(W, (.1, .7, .6), r * .9 * k, 20 * k, (0, 0, 0), 'w', 7))
    return mir(*o)
def leg(c, P, r, toes=3, L=20, mat='a', claw='w', d=(0, 1, -.35), sp=.5):
    """다리: P 어깨 → 발, 끝에 발톱 (양쪽)"""
    Q = c.P(P); k = c.k; n = len(Q); R = [r * k * q for q in np.interp(np.linspace(0, 1, n), [0, .35, .7, 1], [1.25, 1, .62, .8])]; o = [vine(Q, R, None, mat, 12, 5), ball(Q[-1], R[-1] * 1.35, mat, 12, (1.1, 1.25, .85))]; p = Vector(Q[-1])
    for i in range(toes): a = (i - (toes - 1) / 2) * sp; v = Vector((math.sin(a) + d[0], d[1] * math.cos(a), d[2])).normalized(); q = p + v * R[-1] * 1.9; o += [vine([tuple(p), tuple(p + v * R[-1] * 1.1 + Vector((0, 0, R[-1] * .5))), tuple(q)], [R[-1] * .62, R[-1] * .6, R[-1] * .5], None, mat, 8, 3), tooth(tuple(q), tuple(v + Vector((0, 0, -.5))), R[-1] * .42, L * k, (0, 0, -L * .3 * k), claw, 7)]
    return mir(*o)
def wheel(y, z, r, x0, x1, tyre='r', rim='t', hubm='c', spokes=5):
    """바퀴 하나 (x0 안쪽 → x1 바깥)"""
    s = 1 if x1 > x0 else -1; w = abs(x1 - x0); X = lambda u: x0 + (x1 - x0) * u; L = [(X(.0), r * .62), (X(.0), r * .88), (X(.14), r), (X(.86), r), (X(1), r * .88), (X(1), r * .62), (X(.86), r * .58), (X(.14), r * .58)]
    o = [lathe(L + [L[0]], tyre, (y, z), 'x', 40, caps=False), lathe([(X(.92), r * .64), (X(.98), r * .62), (X(.98), r * .54), (X(.90), r * .53)], rim, (y, z), 'x', 40, caps=False), lathe([(X(.3), r * .6), (X(.34), .05)], 'k', (y, z), 'x', 24, caps=False), lathe([(X(.3), r * .16), (X(.96), r * .15), (X(1.0), r * .10), (X(1.0), .05)], hubm, (y, z), 'x', 18, caps=False)]
    for i in range(spokes): a = 2 * math.pi * i / spokes + .3; v = Vector((0, math.cos(a), math.sin(a))); o.append(limb([tuple(Vector((X(.84), y, z)) + v * r * .10), tuple(Vector((X(.88), y, z)) + v * r * .57)], [w * .09, w * .07], [r * .085, r * .12], rim, OCT, 1, tuple((1, 0, 0)), sm=False))
    return o
def loop(c, y, z, ry, rz, r, mat='t', x=0, a0=0, a1=360, n=40): # 옆에서 본 타원 고리
    Y, Z = c.y(y), c.z(z); A = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + (a1 - a0 < 360))]; return sweep([(x * c.k, Y + ry * c.k * math.cos(a), Z + rz * c.k * math.sin(a)) for a in A], circ(0, 0, r * c.k, 10), mat, 'loop', up=(1, 0, 0), closed=a1 - a0 >= 360)
def pill(y0, y1, z0, z1, n=9): r = (z1 - z0) / 2; return stadium(y0 + r, z0 + r, y1 - r, z0 + r, r, n)   # 옆으로 누운 알약 외곽선
def moon(c, y, z, R, off, r2, w, mat='a', a0=0, k=.14):
    """초승달: 큰 원 R 에서 off 만큼 옮긴 원 r2 를 뺀 모양 (각 a0 쪽이 두꺼운 등)"""
    d = off; x = (d * d + R * R - r2 * r2) / (2 * d); h = math.sqrt(max(R * R - x * x, 1)); A = math.atan2(h, x); B = math.atan2(h, x - d); out = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(A, 2 * math.pi - A, 26)]; inn = [(d + r2 * math.cos(t), r2 * math.sin(t)) for t in np.linspace(2 * math.pi - B, B, 24)[1:-1]]; q = a0 * D2R + math.pi; m = [(a * math.cos(q) - b * math.sin(q), a * math.sin(q) + b * math.cos(q)) for a, b in out + inn]; P = c.at(y, z, m)
    n0, n1 = len(out), len(inn); O = P[:n0]; I = [P[-1 - round(i * (n1 - 1) / (n0 - 1))] for i in range(n0)] if n1 else O; I[0] = O[0]; I[-1] = O[-1]; V, F = [], []; W = w * c.k   # 등이 두껍고 안쪽이 날
    for i in range(n0): a, b = np.array(O[i]), np.array(I[i]); mm = a * .55 + b * .45; e = math.sin(math.pi * i / (n0 - 1)) ** .5; V += [(-W * k * e, *a), (W * k * e, *a), (W * e + .05, *mm), (.05, *(b + 1e-3)), (-W * e - .05, *mm)]
    for i in range(n0 - 1):
        for j in range(5): F.append((i * 5 + j, i * 5 + (j + 1) % 5, (i + 1) * 5 + (j + 1) % 5, (i + 1) * 5 + j))
    F += [tuple(range(5))[::-1], tuple((n0 - 1) * 5 + j for j in range(5))]; return mesh(V, F, mat, 'moon')

class Whole:
    """총 칸이 없는 조립. 세트는 form(c) 로 전체를 그리고, 필요하면 clip(탄창)·hold(왼손 자리)를 바꿈"""
    core = 's'; corer = 7.5; palmm = 'a'; slim = 1.0; droop = 0
    def form(s, c): raise NotImplementedError
    def cast(s, c): n = {k: len(v) for k, v in GROUPS.items()}; s.form(c); s.tame(c, [o for k, v in GROUPS.items() for o in v[n.get(k, 0):] if k[1] in ('body', 'stock')], [o for k, v in GROUPS.items() for o in v[n.get(k, 0):] if k[1] == 'stock'])
    def tame(s, c, objs, tail): # 스킨이 화면을 더 가리지 않게: 눈 가까이에 오는 뒤쪽은 조준선 아래로 내리고 옆으로 퍼진 것은 몸에 붙임
        g = c.g; a, zs = (g.scope[0], g.scope[2]) if g.scope else (g.holo[0], g.holo[1]) if g.holo else (g.iron[0], g.iron[2]) if g.iron else {'revolver': (-1, 90.6), 'punk': (77, 83.4)}.get(g.kind) or (g.sights[0], g.sights[2]); sl = .11 if c.long else .15; gap = 5 if c.long else 4.5
        get = lambda o: (lambda v: (o.data.vertices.foreach_get('co', v), v.reshape(-1, 3))[1])(np.empty(len(o.data.vertices) * 3, np.float32)); put = lambda o, v: (o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()), o.data.update()); lim = lambda y: zs - gap - sl * np.clip(a - y, 0, 400)
        T = [get(o) for o in tail]; k = 1.0
        if T:
            V = np.concatenate(T); y1 = V[:, 1].max(); Q = V[V[:, 1] > y1 - 14]; A = np.array([0, y1, min(Q[:, 2].mean(), lim(y1) - 8)])
            if not c.long: k = .78
            while k > .56 and ((A + (V - A) * k)[:, 2] - lim((A + (V - A) * k)[:, 1])).max() > 3: k -= .04
            for o, v in zip(tail, T): k < .999 and put(o, A + (v - A) * k)
        for o in objs:
            v = get(o); y = v[:, 1]; L = lim(y); w = 9.0; z = v[:, 2]; t = L - w; z2 = np.where((z > t) & (y < a + 40), t + w * np.tanh((z - t) / w), z); x = np.abs(v[:, 0]); x0 = np.interp(y, [a - 60, a + 40, a + 140], [24, 30, 60]) * (1.1 if g.big else 1) * s.slim; x2 = np.where(x > x0, x0 + 12 * np.tanh((x - x0) / 12), x) * np.sign(v[:, 0])
            z2 = z2 - s.droop * np.clip(np.abs(x2) - 12, 0, 40) * np.clip((a + 30 - y) / 60, 0, 1) if s.droop else z2
            if (np.abs(z2 - z) > .01).any() or (np.abs(x2 - v[:, 0]) > .01).any(): put(o, np.stack([x2, y, z2], 1))
        print(f'   꼬리 {k:.2f}배' if k < .999 else '', end='')
    def hold(s, c, a, b, zb, hw): # 왼손이 감싸는 곳: 양 끝이 몸으로 스며드는 매끈한 손잡이
        zc = zb + 15.6; return [limb([(0, a - 24, zc + 5), (0, a - 4, zc + 1), (0, a + 14, zc), (0, (a + b) / 2, zc), (0, b - 14, zc), (0, b + 4, zc + 1), (0, b + 24, zc + 5)], [hw * .66, hw * .92, hw, hw * .97, hw, hw * .92, hw * .66], [10, 14.4, 15.6, 15.2, 15.6, 14.4, 10], s.palmm, sup(2.7, 24), 3)]
    def palm(s, g): y0, y1, zb, zt, hw = g.fg; return s.hold(s.c, g.hand - 46, g.hand + 50, zb, hw)
    def clip(s, c, m): return [m.seg(0, 26, 0, 0, 'f', .8)] + s.magbody(c.g, m, 22, m.L)
    def orb(s, c, m, mat='g', ringm='t', R=25, seg=22): y, z = m.p(m.L * .66); y0, z0 = m.p(14); return [m.seg(0, m.L * .5, -3, -2.4, 'f', .8, r=5), ball((0, y, z), R, mat, seg, (.72, 1, 1)), torus((0, y, z), R * .99, 1.7, ringm, 'x', 40, 6)]
    def thr(s, y, z, r, x=0, L=26): return themes_d.crimson.thr(s, y, z, r, x, L)
    def slot(s, g): return Slot(**{**g.__dict__, 'port': None})
    def sights(s, c):
        g, r = c.g, c.g.rail; o = g.opt; t = min(c.top(o - 16), c.top(o + 22), r); key = 'cover' if g.cover else 'root'
        if t < r - .5: add(slab([(o - 40, t - 5), (o - 30, r - 1.6, 4), (o - 26, r, 2), (o + 36, r, 2), (o + 42, r - 1.6, 4), (o + 54, t - 5)], 7.6, 'f', 1.6, 0), bone=key, cat='body')
        if g.iron:
            a, b, z = g.iron
            with Part(key, 'ironr'): add(s.sight_r(a, min(r, max(c.top(a), c.Z)), z)); g.high and add(s.riser(g, a, r, z))
            with Part('root', 'irons'): add(s.sight_f(b, min(z - 12, max(c.top(b), c.Z)), z))
        with Part('root', 'optic'): g.holo and add(s.holo(*g.holo, r)); g.scope and add(s.scope(g, *g.scope, r))
    def b_long(s, g, out):
        c = s.c = Ctx(s, g); putmovers(g.id, out, ('cyl', 'magrel', 'charging', 'dust', 'selector', 'lamp1', 'lamp2', 'lamp3', 'case') if not g.bolt else ('cyl', 'magrel', 'dust', 'selector', 'lamp1', 'lamp2', 'lamp3')); m = s.magof(g)
        with Part('root', 'body'):
            add(s.guard(g)); s.putgrip(g, g.gripmag); g.hand and add(s.palm(g))
            if g.vg: y, z0, z1, hw, d = g.vg; add(s.vgrip(g)); add(limb([(0, y - 40, c.Z - 8), (0, y, z1 + 3), (0, y + 40, c.Z - 8)], [hw * .8, hw * 1.05, hw * .8], [8, 9, 8], s.palmm, sup(2.6, 18), 4))
            if g.handle and s.keeph: add(s.handle(g))
        if g.pump:
            with Part('pump', 'body'): y0, y1, zb, zt, hw = g.pump; add(s.hold(c, y0 + 30, y1 - 30, zb, hw))
            with Part('root', 'body'): a, b, q, z = g.tube; add(cyl(a, min(b, c.e - 30), z, q * .8, 's', 22))
        if g.bipod:
            with Part('bipod', 'body'): add(s.bipod(g))
        with Part('root', 'barrel'): s.core and add(cyl(min(120, c.h - 40), c.e - 6, c.Z, s.corer, s.core, 20))
        s.cast(c)
        with Part('root', g.muz[3] if g.muz else 'muz'): add(s.bore(c.e, c.Z, 6.2 if not g.big else 7.4))
        if g.cover:
            with Part('cover', 'body'): y0, y1, zb, zt, hw = g.cover; add(limb([(0, y0, zb + 9), (0, y0 + 40, zb + 12), (0, y1 - 40, zb + 12), (0, y1, zb + 7)], [hw * .6, hw * .86, hw * .86, hw * .5], [8, 12, 12, 6], 'a', sup(2.7, 22), 5))
        s.sights(c)
        if g.drum:
            with Part('mag', 'body'): yc, zc, R, h = g.drum; add(s.drum(g, yc, zc, R, h)); add(slab([(yc - 14, zc + R * .6), (yc - 12, c.Z - 24), (yc + 12, c.Z - 24), (yc + 14, zc + R * .6)], h * .6, 'f', 2))
        elif g.belt:
            with Part('mag', 'body'): add(s.beltbox(g, *g.belt))
        elif m:
            if g.well:
                with Part('mag', 'body'): add(s.clip(c, m)); y, z = m.p(1, 2); add(*slug((0, y - 9, z + 2.4), (0, 1, .04), 3.8, 26))
            else: s.putmag(g, m)
        with Part('root', 'body'): s.crest(g)
    keeph = False
    def crest(s, g): pass
    def b_pistol(s, g, out):
        c = s.c = Ctx(s, g); m = s.magof(g); y0, y1, zb, zt, hw = g.sl; z = g.Z; putmovers(g.id, out, ('cyl',))
        with Part('slide', 'body'): add(slab([(y0, zb), (y0 + 3, zt - 5), (y0 + 9, zt), (84, zt, 5), (104, z + 6), (104, zb)], hw * .92, 'f', 2, 0), cyl(80, (g.muz[0] if g.muz else y1) - 1, z, 7, 's', 18)); g.id == 'whisper' or g.muz or add(s.bore(y1 + 1.8, z, 5))
        with Part('root', 'body'): add(slab([(-37, 47), (-37, 43, 4), (-14, 35, 8), (2, 29, 4), (96, 29, 4), (116, 38, 6), (118, 47)], 11.4, 'f', 3, 0)); add(s.guard(g)); s.putgrip(g, 1, 32, False)
        s.cast(c); a, b, q = g.sights
        with Part('slide', 'ironr'): add(s.psight_r(a, zt, q))
        with Part('slide', 'irons'): add(s.psight_f(b, min(zt, max(c.top(b, 6), z)), q))
        if g.muz:
            with Part('root' if g.muz[3] == 'sup' else 'slide', g.muz[3]): add(cyl(g.muz[0] - 4, g.muz[1] - 3, z, 7, 's', 18)); add(s.bore(g.muz[1], z, 5))
        s.putmag(g, m)
    def b_revolver(s, g, out):
        c = s.c = Ctx(s, g); putmovers(g.id, out, ()); z = g.Z; a, b, r = g.bar; s.cast(c); carve((-60, 15.2, 38.8), (60, 83.6, 81.4), keys=BODY)
        with Part('root', 'body'):
            F = [slab([(-30, 38, 5), (-30, 54, 6), (-20, 68, 8), (-6, 80, 4), (4, 86, 3), (98, 86.6), (98, 30), (0, 30), (-18, 30, 8)], 12.6, 'f', 3, 0)]; cut(F[0], box(-40, 40, 15.2, 83.6, 38.8, 81.4, 'f')); add(F); carve((-4.4, -60, 69), (4.4, 0, 100), keys=BODY); add(s.guard(g)); s.putgrip(g, 0, 33, False, hw=15.6)
        with Part('root', 'barrel'): add(cyl(a - 4, b - 1, z, r, 's')); add(s.bore(b, z, 6))
        with Part('root', 'ironr'): add(s.psight_r(-1, 84.6, 90.6))
        with Part('root', 'irons'): add(s.psight_f(217, max(z + 6, min(84.6, c.top(217, 6))), 90.6))
    def b_punk(s, g, out):
        c = s.c = Ctx(s, g); putmovers(g.id, out, ()); z = g.Z; X = g.X0
        with Part('barrels', 'body'):
            for q in (-1, 1): add(cyl(84, 249, z, 8.5, 's', 28, q * X)); add(s.bore(250, z, 6.6, q * X))
            add(slab([(79, 30, 3), (92, 28), (112, 40), (112, 52), (79, 52)], 6.8, 'f', 1.2))
        s.cast(c)
        with Part('root', 'body'): add(slab([(-33, 38, 5), (-32, 50, 6), (-6, 56, 10), (24, 62, 14), (50, 76, 10), (82.4, 79), (82.4, 29, 4), (-10, 29, 8)], 13.6, 'f', 3, 0)); carve((-60, -80, 55), (60, 22, 200), keys=BODY, mk=lambda: prism([(-90, 53), (-30, 55), (10, 58), (30, 65), (52, 76), (60, 80.5), (60, 200), (-90, 200)], -60, 60, 'k', 'x')); add(s.guard(g)); s.putgrip(g, 0, 32, False)
        with Part('root', 'ironr'): add(s.psight_r(77, 77.6, 83.4))
        with Part('barrels', 'irons'): add(s.psight_f(234, max(z + 7, min(77.4, c.top(234, 6))), 83.4))
for n_ in ('whole_a', 'whole_b', 'whole_c'):
    try: importlib.import_module(n_)
    except ModuleNotFoundError as e:
        if e.name != n_: raise
