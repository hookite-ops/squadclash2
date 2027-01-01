# 깃털을 한 장씩 조각하는 도구: 깃대가 선 깃털 판 · 몸에 겹겹이 입히는 깃 · 날개 (첫째·둘째 날개깃 + 덮깃 세 겹) · 긴 꽁지깃
# 결(깃가지)은 모양이 아니라 재질(bake.py 'barb')이 그림 → 깃털마다 깃대 좌표를 점에 심어 두고, 굽기 직전에 합쳐진 메시로 옮김
from beast import *
from forms import sup
import bake
def fcol(name, col, root, edge, quill, r=.34, m=.28, grime='#1a0405', pitch=1.9, wear=None): SPEC[name] = dict(col=col, c2=root, c3=edge, cq=quill, r=r, m=m, wear=wear, micro='barb', grime=(grime, .65), rub=1.08, pitch=pitch)
# ── 깃털 모양: u 0 뿌리 → 1 끝 에서의 반폭 (0..1) ──
def _tip(u, a, p=2.2, q=.5): x = max(0., (u - a) / (1 - a)); return max(.05, 1 - x ** p) ** q
PROF = {
    'body': lambda u: min(1, .62 + 1.2 * u) * _tip(u, .42, 2.3),
    'flight': lambda u: min(1, .42 + 4.2 * u) * (1 - .12 * u) * _tip(u, .66, 2.0, .62),
    'hackle': lambda u: min(1, .55 + 1.5 * u) * _tip(u, .28, 1.35, .95),
    'eye': lambda u: (.34 + .16 * math.sin(u * 2.2)) * (1 - sm(u, .66, .80)) + sm(u, .62, .84) * _tip(u, .84, 2.0, .6),
    'flame': lambda u: min(1, .5 + 1.9 * u) * (1 - .55 * sm(u, .35, .62)) * _tip(u, .55, 1.2, 1.0) * 1.15,
}
def sm(x, a, b): x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def plume(F, L, W, prof='body', mat='F1', nu=4, nv=4, t=.6, quill=.45, asym=0, out=(0, 0, 1), rnd=0., slits=(), u0=0, sheet=False, name='plume'):
    """깃털 한 장. F(u, q) = 깃대 길이 비율 u, 옆으로 q mm 인 자리. asym: 오른쪽 깃이 넓은 정도. slits: [(u, ±1)] 갈라진 자리"""
    f = PROF[prof] if isinstance(prof, str) else prof; U = list(np.linspace(u0, 1, nu + 1)); Vv = np.linspace(-1, 1, nv + 1)
    for a, _ in slits: U += [a - .035, a, a + .012]
    U = sorted(set(U)); G, D1, D2 = [], [], []
    for u in U:
        w = W * f(u); r, a1, a2 = [], [], []
        for v in Vv:
            c = 1.0
            for a, sd_ in slits:
                if abs(u - a) < 1e-9 and sd_ * v > .55: c = .52
            q = v * w * c * (1 + asym * (1 if v > 0 else -1)); r.append(tuple(F(u, q))); a1.append((u * L, q, 0)); a2.append((u, abs(v) * c, rnd))
        G.append(r); D1.append(a1); D2.append(a2)
    G = np.array(G, float); n_, m_ = G.shape[:2]; N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9
    if float(N[n_ // 2, m_ // 2] @ np.array(out, float)) < 0: N = -N
    k = np.maximum(0, 1 - np.abs(Vv)) ** 1.6; lift = np.array([quill * (1 - .75 * u) for u in U])[:, None] * k[None]; top = G + N * lift[..., None]; I = lambda i, j: i * m_ + j
    if sheet: o = mesh(top.reshape(-1, 3), [(I(i, j), I(i, j + 1), I(i + 1, j + 1), I(i + 1, j)) for i in range(n_ - 1) for j in range(m_ - 1)], mat, name); return o
    # 가장자리가 날카로운 렌즈꼴: 위아래 면이 테두리 점을 같이 씀 → 얇은 옆면이 없어 그림 조각이 깃털마다 둘뿐
    J = {}; B = []; BI = []
    for i in range(1, n_ - 1):
        for j in range(1, m_ - 1): J[i, j] = n_ * m_ + len(B); B.append(G[i, j] - N[i, j] * t * k[j] ** .5); BI.append(I(i, j))
    lo = lambda i, j: J.get((i, j), I(i, j)); V = np.concatenate([top.reshape(-1, 3), np.array(B).reshape(-1, 3)]); Fc = [f_ for i in range(n_ - 1) for j in range(m_ - 1) for f_ in ((I(i, j), I(i, j + 1), I(i + 1, j + 1), I(i + 1, j)), (lo(i, j), lo(i + 1, j), lo(i + 1, j + 1), lo(i, j + 1)))]; Fc = [f_ for n__, f_ in enumerate(Fc) if n__ % 2 == 0 or any(q >= n_ * m_ for q in f_)]; ix = np.r_[np.arange(n_ * m_), np.array(BI, int)]
    o = mesh(V, Fc, mat, name); me = o.data
    for nm, D in (('brb', D1), ('brb2', D2)): D = np.array(D, np.float32).reshape(-1, 3); me.attributes.new(nm, 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', D[ix].ravel())
    o['solo'] = 1; return o
# ── 굽기 직전: 깃털 좌표를 합쳐진 메시의 모서리마다 옮겨 심음 ──
REG = {}
def _pre():
    V, T, A, B = [], [], [], []; off = 0
    for L in [*GROUPS.values(), *FLOATS.values()]:
        for o in L:
            me = o.data
            if 'brb' not in me.attributes: continue
            n = len(me.vertices); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); V.append(co.reshape(-1, 3))
            for nm, S_ in (('brb', A), ('brb2', B)): d = np.empty(n * 3, np.float32); me.attributes[nm].data.foreach_get('vector', d); S_.append(d.reshape(-1, 3))
            me.calc_loop_triangles(); i = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', i); T.append(i.reshape(-1, 3) + off); off += n
    REG.clear()
    if V: V, T = np.concatenate(V).astype(float), np.concatenate(T); REG.update(V=V, T=T, A=np.concatenate(A), B=np.concatenate(B), bvh=BVHTree.FromPolygons(V.tolist(), T.tolist()))
def _hi(h):
    if not REG: return
    me = h.data; feather = {i for i, m in enumerate(me.materials) if SPEC.get(m.name.split('.')[0], {}).get('micro') == 'barb'}
    if not feather: return
    V, T, A, B, bv = [REG[k] for k in ('V', 'T', 'A', 'B', 'bvh')]; X = np.zeros((len(me.loops), 3), np.float32); Y = np.zeros_like(X)
    for p in me.polygons:
        if p.material_index not in feather: continue
        h_ = bv.find_nearest(p.center)
        if h_[2] is None: continue
        t = T[h_[2]]; a, b, c = V[t]; e0, e1 = b - a, c - a; d00, d01, d11 = e0 @ e0, e0 @ e1, e1 @ e1; dn = d00 * d11 - d01 * d01
        for li in p.loop_indices:
            q = np.array(me.vertices[me.loops[li].vertex_index].co) - a
            if abs(dn) < 1e-9: w = (1, 0, 0)
            else: d20, d21 = q @ e0, q @ e1; v, w_ = (d11 * d20 - d01 * d21) / dn, (d00 * d21 - d01 * d20) / dn; w = (1 - v - w_, v, w_)
            X[li] = w[0] * A[t[0]] + w[1] * A[t[1]] + w[2] * A[t[2]]; Y[li] = np.clip(w[0] * B[t[0]] + w[1] * B[t[1]] + w[2] * B[t[2]], 0, 1)
    for nm, D in (('brb', X), ('brb2', Y)): me.attributes.new(nm, 'FLOAT_VECTOR', 'CORNER').data.foreach_set('vector', D.ravel())
bake.HOOK['pre'][:] = [_pre]; bake.HOOK['hi'][:] = [_hi]
# ── 몸에 입히는 깃 ──
def skinpt(S, t, a, h, e=2.25, belly=.90):
    """척추 몸의 겉 자리: a 는 각도 (0 오른쪽 · 90° 위), h 는 겉에서 띄운 높이"""
    w, u, d = S.size(t); c, q = math.cos(a), math.sin(a); x = math.copysign(abs(c) ** (2 / e), c); z = math.copysign(abs(q) ** (2 / e), q); w_ = w * (1 if q > 0 else 1 - (1 - belly) * z * z); p, r, up = S.C(t); l = math.hypot(c, q); return p + r * (x * w_ + c * h) + up * (z * (u if q > 0 else d) + q * h)
def utip(f, v):
    """반폭이 |v| 로 줄어드는 자리 (깃 끝의 둥근 테두리)"""
    a, b = .30, 1.0
    for _ in range(18): m = (a + b) / 2; a, b = (m, b) if f(m) > abs(v) else (a, m)
    return a
def coat(S, t1, t0, size, mat, prof='body', lift=(.25, 1.7), cover=1.25, over=.46, bone='root', cat='body', skip=None, lit=None, seed=3, ang=None, nu=5, nv=4, t=.6, quill=.45, jit=1.0, glowk='ember', vs=(-.52, 0, .52)):
    """척추 몸에 깃을 겹겹이: 앞(t1)에서 뒤(t0)로 누움. size(t) → (길이, 반폭), mat(t, a, 난수) → 재질. lit(i, t) → 불빛 이음 번호 (그 줄 깃 끝 아래로 불씨가 샘)
    게임 메시는 줄마다 물결 끝 고리 하나 · 깃털 낱장은 고해상도에만 두고(FLOATS) 그 위에 구움"""
    R = np.random.RandomState(seed); T = [t0]; n_ = 0; f = PROF[prof] if isinstance(prof, str) else prof
    while T[-1] < t1: T.append(T[-1] + size(T[-1])[0] * over)
    for i, tt in enumerate(T):
        L, W = size(tt); w, u, d = S.size(tt); C = math.pi * (w + (u + d) / 2); N = max(5, int(round(C / (W * 2 / cover)))); nd = lit(i, tt) if lit else None; K = [None] * N
        for j in range(N):
            a = 2 * math.pi * (j + .5 * (i % 2)) / N + R.uniform(-.05, .05) * jit; L_, W_ = L * (1 + R.uniform(-.10, .12) * jit), W * (1 + R.uniform(-.07, .07) * jit); rn = R.rand(); da = R.uniform(-.06, .06) * jit; b = tt + R.uniform(-.06, .06) * L * jit; l1 = lift[1] * (1 + R.uniform(-.25, .25) * jit); m_ = mat(tt, a, R.rand()); lg = R.rand() < .75
            if ang and not ang(a, tt): continue
            ts = b - L_ * .6; p0 = skinpt(S, ts, a, 1)
            if skip and (skip(p0) or skip(skinpt(S, b, a, 1)) or skip(skinpt(S, b - L_, a, 1))): continue
            o_ = (p0 - S.C(ts)[0]); rr = max(4, o_.length)
            def F(u, q, dh=0, k=1.0, a=a, b=b, L_=L_, da=da, rr=rr, l1=l1): uu = u * k; return skinpt(S, b - L_ * uu, a + da * uu + q / rr, lift[0] + (l1 - lift[0]) * uu ** 1.15 + dh)
            addf(plume(lambda u, q: F(u, q, .12 * (j % 2)), L_, W_, prof, m_, nu, nv, t, quill, out=o_, rnd=rn), bone=bone, cat=cat); n_ += 1; K[j] = (F, W_, a, rr, m_, l1)
            if nd is not None and lg: glow(plume(lambda u, q: F(u, q, -.15 - t * .5, 1 + 1.5 / L_), L_, W_ + 1.0, prof, 'x', 3, 2, 0, 0, out=o_, u0=.5, sheet=True), glowk, 'glow_acc', bone, f'{cat}@{nd}')
        # 고리: 깃마다 세로 세 줄 + 이웃과 만나는 골 한 줄
        cols, mats_ = [], []
        def col(F, W_, v, l1): ut = utip(f, v) if v else .995; e = quill * .6 * (1 - abs(v)) ** 1.6; q = v * W_; return [F(.10, q * .9, -.2), F(.5 * min(1, ut / .8), q, e * .6 - .14), F(ut, q, e * .25 - .14), F(ut, q * .98, -(lift[0] + (l1 - lift[0]) * ut ** 1.15) + .1)]
        for j in range(N):
            if K[j] is None: cols.append(None); mats_.append(None); continue
            F, W_, a, rr, m_, l1 = K[j]; B = K[(j + 1) % N]; A_ = K[j - 1]
            if A_ is None: cols.append(col(F, W_, -.95, l1)); mats_.append(m_)
            for v in vs: cols.append(col(F, W_, v, l1)); mats_.append(m_)
            if B is None: cols.append(col(F, W_, .95, l1)); mats_.append(m_); continue
            g = min(.97, max(.3, ((B[2] - a) % (2 * math.pi)) * (rr + B[3]) / 4 / ((W_ + B[1]) / 2))); cols.append([(p + q) / 2 for p, q in zip(col(F, W_, g, l1), col(B[0], B[1], -g, B[5]))]); mats_.append(m_)
        V, Fc, Mi, ix = [], [], [], {}; nm = sorted({m for m in mats_ if m})
        for c, q in enumerate(cols):
            if q is not None: ix[c] = len(V); V += q
        for c in range(len(cols)):
            e = (c + 1) % len(cols)
            if cols[c] is None or cols[e] is None: continue
            for r in range(3): Fc.append((ix[c] + r, ix[e] + r, ix[e] + r + 1, ix[c] + r + 1)); Mi.append(nm.index(mats_[c]))
        if not Fc: continue
        q = [Vector(V[k]) for k in Fc[1]]; nn = (q[1] - q[0]).cross(q[2] - q[0])
        if nn.dot(q[0] - S.C(tt - L * .4)[0]) < 0: Fc = [k[::-1] for k in Fc]
        me = bpy.data.meshes.new('tier'); me.from_pydata([tuple(v) for v in V], [], Fc); [me.materials.append(M(m)) for m in nm]; me.polygons.foreach_set('material_index', Mi); me.update(); o = obj('tier', me); o['solo'] = 1; add(o, bone=bone, cat=cat)
    return n_
def path(pts, N, n=8):
    """자유 깃대: 점 줄과 법선(처음, 끝 또는 여럿) → F(u, q), 길이"""
    P = np.array(catmull(pts, n), float); k = np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-5]; P = P[k]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; f = CubicSpline(s / s[-1], P); df = f.derivative(); N = np.array(N, float).reshape(-1, 3); gn = lambda u: np.array([np.interp(u, np.linspace(0, 1, len(N)), N[:, i]) for i in range(3)]) if len(N) > 1 else N[0]
    def fr(u): d = df(u); d = d / np.linalg.norm(d); n_ = gn(u); n_ = n_ - d * (n_ @ d); n_ = n_ / np.linalg.norm(n_); return f(u), d, n_, np.cross(d, n_)
    return fr, float(s[-1])
def quillf(pts, N, W, prof='flight', mat='F1', nu=9, nv=4, cup=.16, asym=.22, t=.7, quill=.8, off=0, rnd=0, slits=(), side=1):
    """깃대를 따라 휘는 자유로운 깃털 (날개깃·꽁지깃·볏)"""
    fr, L = path(pts, N)
    def F(u, q): p, d, n, s = fr(u); return p + s * q * side + n * (off - cup * q * q / max(W, 1e-6))
    return plume(F, L, W, prof, mat, nu, nv, t, quill, asym, out=fr(.5)[2], rnd=rnd, slits=slits)
def quillglow(pts, N, r=.9, a=.02, b=.72, h=1.0, n=7, mat='x'):
    """불씨가 흐르는 깃대 (빛)"""
    fr, L = path(pts, N); U = np.linspace(a, b, n); P = [tuple(fr(u)[0] + fr(u)[2] * h) for u in U]; return sweep(P, [(-1, -.5), (1, -.5), (.55, .55), (-.55, .55)], mat, 'quill', sc=list(np.interp(np.linspace(0, 1, n), [0, .15, 1], [.5 * r, r, .15 * r])), up=tuple(fr(.4)[2]))
