# 살아 있는 몸을 조각하는 공용 도구: 척추 곡선에 감은 비늘 몸 · 근육 · 접힌 다리와 발톱 · 핏줄 선 날개막. 조각한 뒤 구워서 게임에 넣는 스킨이 함께 씀
# 좌표는 총과 같음 (x 오른쪽 · y 총구 쪽 · z 위, mm)
from drg import *

class Spine:
    """꼬리 끝 → 머리 쪽으로 가는 척추. st = [(y, z, 옆 반폭, 위 높이, 아래 깊이)] 또는 앞에 x 를 더한 여섯 값"""
    def __init__(s, st, n=10):
        st = [q if len(q) == 6 else (0, *q) for q in st]; P = np.array(catmull([q[:3] for q in st], n), float); K = np.linspace(0, len(st) - 1, len(P)); d = np.linalg.norm(np.diff(P, axis=0), axis=1); keep = np.r_[True, d > 1e-4]; P, K = P[keep], K[keep]
        s.s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s.T = float(s.s[-1]); s.f = CubicSpline(s.s, P); s.df = s.f.derivative(); A = np.array([q[3:] for q in st], float); g = PchipInterpolator(np.arange(len(st)), A, axis=0); s.g = PchipInterpolator(s.s, g(K), axis=0); s.Y = P[:, 1]
    def size(s, t): return s.g(min(max(t, 0), s.T))
    def C(s, t):
        """(자리, 오른쪽, 위)"""
        q = min(max(t, 0), s.T); d = Vector(s.df(q)).normalized(); p = Vector(s.f(q)) + d * (t - q); u = Vector((1, 0, 0)).cross(d); u.normalize(); return p, d.cross(u).normalized(), u
    def at(s, y):
        """몸통(꼬리 뺀 앞부분)에서 y 자리의 길이"""
        i = int(np.argmin(s.Y)); return float(np.interp(y, s.Y[i:], s.s[i:]))
    def sec(s, n=14, half=0, k=1.0, e=2.25, belly=.86):
        """단면 함수: 둥근 등 · 납작한 배"""
        A = [(i + half) / n * 2 * math.pi - math.pi / 2 for i in range(n)]
        def f(t):
            w, u, d = s.size(t); o = []
            for a in A: c, q = math.cos(a), math.sin(a); x = math.copysign(abs(c) ** (2 / e), c); z = math.copysign(abs(q) ** (2 / e), q); o.append((x * w * k * (1 if q > 0 else 1 - (1 - belly) * abs(z) ** 2), z * (u if q > 0 else d) * k))
            return o
        return f
    def warp(s, o): return warp(o, s.C)
    def core(s, t0, t1, k=.88, n=14, step=14, mat='B'):
        f = s.sec(n, 0, k); return s.warp(loft([[(a, t, b) for a, b in f(t)] for t in np.linspace(t0, t1, max(3, int((t1 - t0) / step)))], mat, 'core'))
def scalering(sec_, y0, y1, d0, d1, tip, t, keel=.8, mat='A', rim='R', keep=None, sharp=.85, U=(0, .22, .5, .78), closed=True):
    """비늘 고리: 비늘마다 가운데 능선이 서고 끝이 뒤로 뾰족"""
    nn = len(U)
    def rg(y, d, k, kl):
        P = inset(ccw(sec_(y)), -d); N = len(P); R = []
        for i in range(N):
            a, b = np.array(P[i]), np.array(P[(i + 1) % N]); e = b - a; w = np.linalg.norm(e); nr = np.array([e[1], -e[0]]) / (w + 1e-9); kp = keep(i) if keep else 1; f = min(1.15, w / 9) * kp
            for u in U: h = 1 - abs(2 * u - 1); q = a + e * u + nr * (kl * w * .085 * h ** 1.3 * (.35 + .65 * kp) + w * .035 * math.sin(math.pi * u)); R.append((q[0], y - k * tip * f * h ** sharp, q[1]))
        return R
    L = [rg(y1, d0 - .8, 0, 0), rg(y1 - .8, d0, 0, .3), rg(y0 + (y1 - y0) * .45, d0 + (d1 - d0) * .45, .5, keel), rg(y0 + 1.1, d1, .93, keel), rg(y0, d1 - .9, 1, keel * .8), rg(y0 + .8, d1 - t, .95, 0), rg(y1 - 1.0, d0 - t, 0, 0)][0 if closed else 1:7 if closed else 6]
    n = len(L[0]); m = len(L); V = [v for r in L for v in r]; F = [(k * n + i, k * n + (i + 1) % n, ((k + 1) % m) * n + (i + 1) % n, ((k + 1) % m) * n + i) for k in range(m if closed else m - 1) for i in range(n)]
    o = mesh(V, F, mat, 'scalering'); return fmat(o, [k * n + i for k in ((4,) if closed else (3,)) for i in range(n)], rim) if rim else o
def edgeglow(sec_, y0, d, tip, w=2.0, gap=.2, keep=None, sharp=.85, U=(0, .22, .5, .78)):
    """비늘 끝선 바로 아래로 새어 나오는 불씨 띠"""
    P = inset(ccw(sec_(y0)), -d); N = len(P); A, B = [], []
    for i in range(N):
        a, b = np.array(P[i]), np.array(P[(i + 1) % N]); e = b - a; l = np.linalg.norm(e); f = min(1.15, l / 9) * (keep(i) if keep else 1)
        for u in U: h = 1 - abs(2 * u - 1); q = a + e * u; y = y0 - tip * f * h ** sharp; A.append((q[0], y + 2.4, q[1])); B.append((q[0], y - gap - w * (keep(i) if keep else 1), q[1]))
    n = len(A); return mesh(A + B, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], 'x', 'edge')
def scalebody(S, t0, t1, n=14, step=lambda r: 6 + r * .44, lift=lambda r: .35 + r * .055, tip=lambda r: 3 + r * .34, mat='A', rim='R', nn=2, belly=62, bone='root', cat='body', lit=None, cuts=()):
    """비늘 몸: 어긋나게 겹친 비늘 고리 + 배 쪽은 넓은 배판 + 고리 몇 개 사이엔 불씨. seam = 빛날 자리(0..1)"""
    T = [t0]
    while T[-1] < t1 - 4: w, u, d = S.size(T[-1]); T.append(min(t1, T[-1] + step((w + u) / 2)))
    m = len(T) - 1
    for i in range(m):
        a, b = T[i], T[i + 1]; w, u, d = S.size(a); r = (w + u) / 2; h = .5 * (i % 2); N = n if r > 9 else min(n, max(8, n - 4)); f = S.sec(N, h); L = lift(r)
        ang = [((j + h + .5) / N * 360) % 360 for j in range(N)]; kp = lambda j, ang=ang: 0.12 if min(ang[j], 360 - ang[j]) < belly else 1.0                         # 0° = 배 한가운데
        near = [q for q in cuts if abs(S.C(a)[0].y - q[0]) < q[1] + 12 and S.C(a)[0].z > 30 + (S.C(a)[0].y < -100) * 99]; Uq = (0, .22, .5, .78) if r > 16 else (0, .5)
        c = scalering(f, a, b + step(r) * .42, -.5 - r * .02, L, tip(r), 1.1 + r * .05, .9, mat, rim if r > 5 else None, kp, U=Uq, closed=bool(near)); c = S.warp(c)
        for q in near: cut(c, *q[2]())
        add(c, bone=bone, cat=cat)
        if r > 7 and belly: # 배판: 앞이 뒤를 덮는 넓은 판
            A = [math.radians(-90 + q) for q in np.linspace(-belly * .92, belly * .92, 9)]; e = 2.25; V = []
            def ring_(t, k_, dz, A=A):
                w, u, d = S.size(t); o = []
                for q in A: x = math.copysign(abs(math.cos(q)) ** (2 / e), math.cos(q)); z = math.copysign(abs(math.sin(q)) ** (2 / e), math.sin(q)); o.append((x * (w * (1 - .14 * abs(z) ** 2) + dz) * k_, z * (d + dz) * k_))
                return o
            g = b - a; Rn = [(b + g * .25, 1, .2), (a + g * .5, 1, 1.0 + L), (a + 1.0, 1, 1.5 + L * 1.15), (a, 1, .9 + L), (a + .8, 1, -.6), (b + g * .2, 1, -1.4)]; n9 = 9
            for t, k_, dz in Rn: V += [(x, t - (2.6 + r * .10) * math.cos((j / 8 - .5) * math.pi) * (1 if t < a + g * .3 else 0), z) for j, (x, z) in enumerate(ring_(t, k_, dz))]
            k = len(Rn); F = [(p * n9 + j, p * n9 + j + 1, ((p + 1) % k) * n9 + j + 1, ((p + 1) % k) * n9 + j) for p in range(k) for j in range(n9 - 1)] + [tuple(p * n9 for p in range(k))[::-1], tuple(p * n9 + 8 for p in range(k))]
            o = S.warp(mesh(V, F, 'V', 'belly')); [cut(o, *q[2]()) for q in near]; add(o, bone=bone, cat=cat)
        nd = lit(i, m, S.C(a)[0].y, a) if lit and i else None
        if nd is not None: glow(S.warp(edgeglow(f, a, L * .42, tip(r), 1.0 + r * .055, keep=kp, U=Uq)), 'ember', 'glow_acc', bone, f'{cat}@seam{nd}')
    return T
def scute(y0, y1, hw, z0, zs, zp, up=3.4, mat='A', rim='R'):
    """등비늘 한 장: 앞은 방패처럼 넓고 뒤(꼬리 쪽)는 뾰족하게 들려 다음 장을 덮음. 가운데 등줄기 + 아래로 비치는 붉은 테"""
    L = y1 - y0; U = [(0, .06, 1), (.10, .34, .95), (.24, .66, .8), (.42, .93, .55), (.62, 1, .3), (1, .96, 0)]; o = []
    for k, (g, dz, m) in enumerate(((1.0, 0, mat), (1.13, -1.1, rim))):
        if not m: continue
        R = []
        for u, w, h in U:
            y, w = y0 + u * L - (1.6 if k and u < .5 else 0), hw * w * g; a, c = zs + h * up + dz, zp + h * up + dz; R.append([(-w, y, z0 + (h * up if u < .5 else 0)), (w, y, z0 + (h * up if u < .5 else 0)), (w, y, a), (w * .34, y, a + (c - a) * .62), (0, y, c), (-w * .34, y, a + (c - a) * .62), (-w, y, a)])
        o.append(loft(R, m, 'scute'))
    return o
def scalelimb(P, r, n=8, bone='root', cat='body', mat='A', t0=0, t1=None, stretch=1.0):
    """팔다리: 관절 점과 굵기를 따라 비늘을 두름. 돌려줌 척추"""
    S = Spine([(*p, q, q, q) for p, q in zip(P, r)], 6); add(S.core(0, S.T, .9, 8, 10, 'S'), bone=bone, cat=cat); scalebody(S, t0, S.T if t1 is None else t1, n, step=lambda r: (7.0 + r * .46) * stretch, lift=lambda r: .5 + r * .07, tip=lambda r: 3 + r * .42, mat=mat, belly=0, bone=bone, cat=cat); return S
def ridge(S, ts, hs, w=2.3, mats='KR', lean=.9, bone='root', cat='body'):
    """등지느러미 줄: 뒤로 휜 가시 (가운데 두껍고 끝이 날카로움)"""
    for i, (t, h) in enumerate(zip(ts, hs)):
        u = S.size(t)[1]; L = h * 1.05; P = catmull([(0, t + L * .62, u - 2.5), (0, t + L * .30, u + h * .30), (0, t - L * .10, u + h * .72), (0, t - L * lean, u + h)], 4); Q = catmull([(0, t - L * lean, u + h), (0, t - L * .46, u + h * .46), (0, t - L * .30, u + h * .12), (0, t - L * .34, u - 2.5)], 4)
        add(S.warp(blade([(p[1], p[2]) for p in P + Q[1:]], w * (.6 + h / 26), mats[i % len(mats)], k=.10)), bone=bone, cat=cat)
def muscle(c, r, rot_=(0, 0, 0), mat='S', seg=22):
    """근육 덩어리 (타원체): c 가운데, r 반지름 셋, rot_ 도"""
    M_ = Matrix.Translation(c) @ Matrix.Rotation(rot_[2] * D2R, 4, 'Z') @ Matrix.Rotation(rot_[1] * D2R, 4, 'Y') @ Matrix.Rotation(rot_[0] * D2R, 4, 'X') @ Matrix.Diagonal((*r, 1)); return xf(ball((0, 0, 0), 1, mat, seg), M_)
def plates(c, r, rot_=(0, 0, 0), rows=5, mat='A', rim='R', w=.62, side=1, a0=-68, a1=62, lift=1.2, span=150):
    """근육 위에 겹친 큰 비늘판: 앞에서 뒤로 줄줄이. 타원체 좌표 (위도 a, 경도 b)"""
    M_ = Matrix.Translation(c) @ Matrix.Rotation(rot_[2] * D2R, 4, 'Z') @ Matrix.Rotation(rot_[1] * D2R, 4, 'Y') @ Matrix.Rotation(rot_[0] * D2R, 4, 'X'); R = Vector(r); o = []
    def P(a, b, h): v = Vector((math.cos(a) * math.cos(b), math.sin(a), math.cos(a) * math.sin(b))); q = Vector((v.x * R.x, v.y * R.y, v.z * R.z)); n = Vector((v.x / R.x, v.y / R.y, v.z / R.z)).normalized(); return M_ @ (q + n * h)
    A = np.linspace(a1, a0, rows + 1)
    for i in range(rows):
        lat = math.radians(A[i]); da = math.radians(A[i] - A[i + 1]); m = max(2, int(round(span / 34 * math.cos(math.radians((A[i] + A[i + 1]) / 2))))); db = math.radians(span) / m
        for j in range(m):
            b = -math.radians(span) / 2 + db * (j + .5 + (.5 if i % 2 else 0)); 
            if b > math.radians(span) / 2 + .05: continue
            b = b if side > 0 else math.pi - b; Q = [(.10, -.50), (-.55, -.50), (-1.18, -.24), (-1.42, 0), (-1.18, .24), (-.55, .50), (.10, .50)]; n = len(Q); V = []
            for k_, h0, h1 in ((1, .1, lift), (.80, .5, lift + .7), (1, -1.6, -1.2)):
                for u, v in Q: u2, v2 = (u + .45) * k_ - .45, v * k_; V.append(tuple(P(lat + u2 * da, b + v2 * db * 1.06, h0 + (h1 - h0) * min(1, max(0, -u2 / 1.2)))))
            F = [(p, (p + 1) % n, n + (p + 1) % n, n + p) for p in range(n)] + [tuple(range(n, 2 * n))] + [(2 * n + p, 2 * n + (p + 1) % n, (p + 1) % n, p) for p in range(n)] + [tuple(range(2 * n, 3 * n))[::-1]]; q = mesh(V, F, mat, 'plate'); 
            if rim: fmat(q, [2 * n + (1 if True else 0) + p for p in range(n) if 1 <= p <= 4][0:0] or [p for p in range(n) if p in (2, 3)], rim)
            o.append(q)
    return o
def leg(P, r, toes, side=1, mat='A', claw='H', tl=17, tr=3.3, spur=True, bands=3, cat='body', bone='root'):
    """접힌 다리: 굵은 허벅지 → 가는 정강이 → 발. P = 관절 점들, toes = [(방향, 휘는 쪽)]"""
    P = [np.array(q, float) for q in P]; Q = np.array(catmull([tuple(q) for q in P], 7), float); sc = PchipInterpolator(np.linspace(0, 1, len(r)), r)(np.linspace(0, 1, len(Q))); o = []
    if bands: scalelimb([tuple(q) for q in P], r, 8, mat=mat, cat=cat, bone=bone)
    else: o.append(sweep([tuple(q) for q in Q], circ(0, 0, 1, 8), mat, 'leg', sc=list(sc)))
    h = Vector(Q[-1]); d = (Vector(Q[-1]) - Vector(Q[-4])).normalized(); rf = sc[-1]
    for t, bd in toes: # 발가락: 마디 둘 + 상아 발톱
        t = Vector(t).normalized(); a = h - d * rf * .4 + t * rf * .5; m = a + t * tl * .62 + Vector(bd) * .12; e = m + (t + Vector(bd) * .05).normalized() * tl * .46; o.append(sweep(catmull([tuple(a), tuple(m), tuple(e)], 5), [(math.cos(q), math.sin(q) * .9) for q in np.linspace(0, 2 * math.pi, 7)[:-1]], mat, 'toe', sc=list(np.interp(np.linspace(0, 1, 11), [0, .35, .52, .7, 1], [tr * 1.25, tr * .95, tr * 1.2, tr * .95, tr * .9])))); o.append(tooth(tuple(e), tuple((e - m).normalized() + Vector(bd) * .04), tr * .82, tl * .95, tuple(Vector(bd) * .55), claw, 8))
    if spur: k = Vector(P[1]); b = k - (Vector(P[0]) + Vector(P[2])) / 2; b.normalize(); o.append(tooth(tuple(k + b * r[1] * .5), tuple(b + Vector((0, -.6, 0))), r[1] * .42, r[1] * 1.9, (0, -3, 0), 'K', 8))
    return o
def bonepath(P, r, mat='A', seg=9, n=6, knob=None):
    """날개뼈: 관절마다 불거짐"""
    Q = catmull(P, n); t = np.linspace(0, len(P) - 1, len(Q)); sc = np.interp(t, range(len(P)), r)
    if knob: sc = sc * np.array([1 + knob * math.exp(-((x - round(x)) / .16) ** 2) * (0 < round(x) < len(P) - 1) for x in t])
    return sweep(Q, [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, seg + 1)[:-1]], mat, 'bone', sc=list(sc))
def membrane(A, B, sag=7, scal=.22, nu=12, nv=7, th=.5, mat='W', vein='R', veins=3, out=(0, 0, 1), t0=.05):
    """뼈 A 와 B(점들) 사이의 막: 바람을 받아 불룩하고, 끝단은 안으로 파이고, 핏줄이 돋음"""
    fa, fb = [PchipInterpolator(np.linspace(0, 1, len(p)), np.array(p, float)) for p in (A, B)]; up = np.array(out, float); up /= np.linalg.norm(up); root = (np.array(A[0], float) + np.array(B[0], float)) / 2
    def P(u, v): # u 뿌리→끝, v A→B
        e = 1 - scal * math.sin(math.pi * v) * u; q = fa(u * e) * (1 - v) + fb(u * e) * v; w = math.sin(math.pi * v) * math.sin(math.pi * min(1, .15 + u * .80)); return q + up * (sag * w + .9 * math.sin(v * 17 + u * 5) * w)
    U = np.linspace(t0, 1, nu); Vv = np.linspace(0, 1, nv); G = np.array([[P(u, v) for v in Vv] for u in U]); N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; m = nu * nv; V = [tuple(q) for s_ in (.5, -.5) for q in (G + N * th * s_).reshape(-1, 3)]; I = lambda i, j: i * nv + j
    F = [f for i in range(nu - 1) for j in range(nv - 1) for f in ((I(i, j), I(i + 1, j), I(i + 1, j + 1), I(i, j + 1)), (m + I(i, j + 1), m + I(i + 1, j + 1), m + I(i + 1, j), m + I(i, j)))]; E_ = [I(i, 0) for i in range(nu)] + [I(nu - 1, j) for j in range(1, nv)] + [I(i, nv - 1) for i in range(nu - 2, -1, -1)] + [I(0, j) for j in range(nv - 2, 0, -1)]
    F += [(E_[(i + 1) % len(E_)], E_[i], m + E_[i], m + E_[(i + 1) % len(E_)]) for i in range(len(E_))]; o = [mesh(V, F, mat, 'membrane')]
    for i in range(veins):
        v0 = (i + 1) / (veins + 1); pts = []
        for u in np.linspace(.06, .93, 7): v = .5 + (v0 - .5) * min(1, u * 1.5) + .035 * math.sin(u * 9 + i * 2); pts.append(tuple(P(u, v)))
        o.append(sweep(pts, [(math.cos(a) * 1.0, math.sin(a) * 1.0) for a in np.linspace(0, 2 * math.pi, 5)[:-1]], vein, 'vein', sc=list(np.linspace(1.15, .3, 7))))
        for q, sg in ((.34, 1), (.58, -1)): v = .5 + (v0 - .5) * min(1, q * 1.5) + .035 * math.sin(q * 9 + i * 2); o.append(sweep([tuple(P(q + d_, v + sg * d_ * .62)) for d_ in (0, .06, .13, .2)], [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 5)[:-1]], vein, 'vein', sc=[.75, .6, .45, .2]))
    return o
def batwing(k, S0, E0, W0, tips, r=5.2, body='A', memb='W', name='wing_l', flank=(), out=None, cat='body', claws=True, sag=7):
    """펼친 박쥐 날개: 어깨 S0 → 팔꿈치 E0 → 손목 W0 → 손가락 끝들. k = 옆 (1 오른쪽)"""
    m = lambda p: (p[0] * k, p[1], p[2]); S0, E0, W0 = m(S0), m(E0), m(W0); T = [[m(q) for q in t] for t in tips]; key = dict(bone='root', cat=f'{cat}@{name}'); o = []; out = out or (k * .55, .1, .8)
    mid = lambda a, b, u, dz=0: tuple(np.array(a) * (1 - u) + np.array(b) * u + np.array([0, 0, dz])); scalelimb([S0, mid(S0, E0, .5, 2.5), E0, mid(E0, W0, .5, 2), W0], [r * 1.75, r * 1.9, r * 1.2, r * 1.35, r * .95], 8, mat=body, **key)
    F = [[W0] + t for t in T]; D = [float(np.sum(np.linalg.norm(np.diff(np.array(f), axis=0), axis=1))) for f in F]
    for i, f in enumerate(F): o.append(bonepath(f, list(np.interp(np.linspace(0, 1, len(f)), [0, .5, 1], [r * .92, r * .60, r * .16])), 'K', 8, 6, .42)); d = Vector(np.array(f[-1]) - np.array(f[-2])).normalized(); o.append(tooth(tuple(Vector(f[-1]) - d * 5), tuple(d), r * .36, 15, (0, 0, -2), 'H', 6))
    for a, b in zip(F, F[1:]): o += membrane(a, b, sag, out=out, mat=memb)
    if flank: o += membrane(F[-1], [E0 if False else W0] + [m(q) for q in flank], sag * .6, .14, mat=memb, out=out, veins=2)
    if claws: d = Vector((k * .5, .75, .55)); o += [tooth(W0, tuple(d), r * .75, 25, (0, -9, -3), 'H', 10), ball(W0, r * 1.32, 'R', 14)]
    add(o, **key); INFO.setdefault('pivot', {})[name] = [round(q / 1e3, 5) for q in S0]
def fin(y, z, h, w=2.6, mat='R', lean=.8, base=.62):
    """등지느러미 하나 (곧은 자리)"""
    P = catmull([(0, y + h * base, z), (0, y + h * .28, z + h * .34), (0, y - h * .12, z + h * .74), (0, y - h * lean, z + h)], 4); Q = catmull([(0, y - h * lean, z + h), (0, y - h * .42, z + h * .46), (0, y - h * .28, z + h * .12), (0, y - h * .34, z)], 4); return blade([(p[1], p[2]) for p in P + Q[1:]], w, mat, k=.10)
