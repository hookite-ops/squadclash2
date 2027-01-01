# 깔끔한 스킨 총의 바탕: 상징을 갖다 붙이지 않고 총의 단면 · 몸선 · 갈라진 틈 · 총구 · 개머리판 모양으로 세트의 성격을 나타냄
# 규칙: 큰 면 몇 개 · 색 세 가지 이하 · 빛나는 곳 하나. 검은 뼈대 위에 겉 장갑이 얹히고, 그 사이 틈이 무늬가 됨
from themes import *
from grips import yc, body as gbody
ORDER = (1, 1)
def poly3(P, r):
    """모서리마다 점 셋으로 둥글린 닫힌 도형 (점 수가 늘 같음)"""
    out = []; N = len(P)
    for i in range(N):
        a, b, c = (np.array(P[k % N][:2], float) for k in (i - 1, i, i + 1)); u, v = a - b, c - b; lu, lv = np.linalg.norm(u) + 1e-9, np.linalg.norm(v) + 1e-9; t = min(P[i][2] if len(P[i]) > 2 else r, lu * .45, lv * .45); p, q = b + u / lu * t, b + v / lv * t; m = (p + q) / 2 * .5 + b * .5; out += [tuple(p), tuple(m), tuple(q)]
    return out
def half(prof): return list(prof) + [(-x, *k) for x, *k in prof[::-1]]
def thick(P, w, cap=0):
    """꺾은선 → 폭 w 의 띠 모양"""
    P = [np.array(p, float) for p in P]; L, R = [], []
    if cap: P[0] = P[0] + (P[0] - P[1]) / np.linalg.norm(P[0] - P[1]) * cap; P[-1] = P[-1] + (P[-1] - P[-2]) / np.linalg.norm(P[-1] - P[-2]) * cap
    for i, p in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; n = []
        for q in ((p - a) if i else None, (b - p) if i < len(P) - 1 else None):
            if q is not None: q = q / (np.linalg.norm(q) + 1e-9); n.append(np.array([-q[1], q[0]]))
        m = sum(n); m = m / np.linalg.norm(m); k = w / 2 / max(.4, m @ n[0]); k = k[i] if hasattr(k, '__len__') else k; L.append(tuple(p + m * k)); R.append(tuple(p - m * k))
    return L + R[::-1]
def lens2(a, b, w, bow=0, n=9, sh=.5, pw=.8):
    """두 끝이 뾰족한 휜 칼자국: a → b, 가장 넓은 폭 w, 휨 bow. sh 가장 넓은 자리"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.array([-d[1], d[0]]) / np.linalg.norm(d); U = np.linspace(0, 1, n); f = lambda u: math.sin(math.pi * (u ** (math.log(.5) / math.log(sh)))) ** pw; c = [a + d * u + t * bow * math.sin(math.pi * u) for u in U]; return [tuple(c[i] + t * w / 2 * f(U[i])) for i in range(n)] + [tuple(c[i] - t * w / 2 * f(U[i])) for i in range(n - 2, 0, -1)]
def sheet(G, t, mat='a', bv=.5, name='sheet'):
    """점 격자(앞뒤 × 옆)를 두께 t 의 판으로. 뒷면은 법선 반대쪽"""
    G = np.array(G, float); m, n = G.shape[:2]; N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; t = np.broadcast_to(np.array(t, float).reshape(-1, 1, 1) if np.ndim(t) == 1 else t, (m, n, 1)); V = [tuple(v) for v in G.reshape(-1, 3)] + [tuple(v) for v in (G - N * t).reshape(-1, 3)]; k = m * n; I = lambda i, j: i * n + j; F = []
    for i in range(m - 1):
        for j in range(n - 1): F += [(I(i, j), I(i + 1, j), I(i + 1, j + 1), I(i, j + 1)), (k + I(i, j + 1), k + I(i + 1, j + 1), k + I(i + 1, j), k + I(i, j))]
        F += [(I(i, 0), k + I(i, 0), k + I(i + 1, 0), I(i + 1, 0)), (I(i + 1, n - 1), k + I(i + 1, n - 1), k + I(i, n - 1), I(i, n - 1))]
    for j in range(n - 1): F += [(I(0, j + 1), k + I(0, j + 1), k + I(0, j), I(0, j)), (I(m - 1, j), k + I(m - 1, j), k + I(m - 1, j + 1), I(m - 1, j + 1))]
    o = mesh(V, F, mat, name); return bevel(o, bv, 1, 50) if bv else o
def glowp(pts, x0, x1, mat='g', ch=.3): return pair(pts, x0, x1, mat, ch, 0)
WIDE = -95, 95
class Bx:
    """부품이 차지하는 상자. p(u, v): u 0 뒤 → 1 앞 · v 0 아래 → 1 위"""
    def __init__(s, y0, y1, zb, zt, hw): s.y0, s.y1, s.zb, s.zt, s.hw = y0, y1, zb, zt, hw; s.L, s.H = y1 - y0, zt - zb
    def p(s, u, v, *r): return (s.y0 + s.L * u, s.zb + s.H * v, *r)
    def P(s, *q): return [s.p(*k) for k in q]
    def rows(s, *R): return [(s.y0 + s.L * r[0], s.zb + s.H * r[1], s.zb + s.H * r[2], s.hw * r[3], *r[4:]) for r in R]
class Sx(Bx):
    """개머리판 상자. u 0 몸통 쪽 → 1 어깨 쪽"""
    def __init__(s, g): y0, y1, zb, zt, hw, zn = g.stk; super().__init__(y1, y0, zb, zt, hw); s.vn = (zn - zb) / (zt - zb)
def ringcut(c, r, w, x0=None, mat='k'): # 옆면에 동그란 홈
    return [tubeh(-95, 95, r + w / 2, r - w / 2, mat, c, 'x', 64, 0)] if x0 is None else [tubeh(a, b, r + w / 2, r - w / 2, mat, c, 'x', 64, 0) for a, b in ((x0, 90), (-90, -x0))]
def wave(y0, y1, f, n=18): return [(y, f(y)) for y in np.linspace(y0, y1, n)]
class Arm(Theme):
    # 단면 (아래 가운데 → 위 가운데, 오른쪽 반): (폭 0..1, 높이 0..1[, 둥글기])
    prof = [(.50, 0), (1, .22), (1, .62), (.56, 1)]
    rnd = 2.2; bv = 1.1; gap = 1.9; back = -2.6; gripm = 'r'; railm = 'f'; palmm = 'f'; shellg = 'a'
    def fl(s, rows, mat='a', d=0, prof=None, step=16, rnd=None, name='flow'):
        """몸선: rows = [(y, 아래 z, 위 z, 반폭[, 단면])] 를 매끄럽게 이음"""
        P0 = prof or s.prof; rows = sorted(rows, key=lambda r: r[0]); Y = [r[0] for r in rows]; A = np.array([[r[1] + d, r[2] - d, r[3] - d, *np.array([(q[0], q[1]) for q in (r[4] if len(r) > 4 else P0)], float).ravel()] for r in rows], float); f = PchipInterpolator(Y, A, axis=0) if len(Y) > 2 else (lambda y: A[0] + (A[1] - A[0]) * (y - Y[0]) / (Y[1] - Y[0])); YY = []
        for a, b in zip(Y, Y[1:]): YY += list(np.linspace(a, b, max(1, int(math.ceil((b - a) / step))) + 1)[:-1])
        R = []; rr = [q[2] if len(q) > 2 else (s.rnd if rnd is None else rnd) for q in P0]
        for y in YY + [Y[-1]]: v = f(y); zb, zt, w = v[:3]; q = v[3:].reshape(-1, 2); R.append([(x, y, z) for x, z in poly3(ccw([(a * w, zb + b * (zt - zb), r) for (a, b), r in zip(q, rr)] + [(-a * w, zb + b * (zt - zb), r) for (a, b), r in zip(q[::-1], rr[::-1])]), 1)])
        return loft(R, mat, name)
    def pan(s, H, out, mat='a', bv=None, holes=(), r=2.0, ax='x', keep=True):
        """몸 H 에서 옆 외곽선만큼 도려낸 장갑판 (좌우 한 덩어리)"""
        o = pcut(H, out, *WIDE, ax, mat, s.bv if bv is None else bv, r, [prism(rp(h, r, 3), *WIDE, mat, ax) for h in holes]); keep or rm(H); return o
    def seams(s, H, lines, w=None, mat=None, bv=None, cut_=()):
        """몸 H 를 꺾은선 틈으로 가름"""
        cut(H, *[prism(thick(l, w or s.gap, 2), *WIDE, 'k', 'x') for l in lines], *cut_); return bevel(H, s.bv if bv is None else bv, 1, 26) if bv != 0 else H
    def gash(s, shapes, x0, mat='k'): # 옆면을 파낸 자국 (양쪽)
        return [prism(rp(p, 0, 3) if any(len(k) > 2 for k in p) else p, *q, mat, 'x') for p in shapes for q in ((x0, 90), (-90, -x0))]
    SEC = dict(sl=[(1, 0), (1, .58), (.62, 1)], bx=[(.74, 0), (1, .12), (1, .86), (.78, 1)], cn=[(.02, 0), (.72, .145), (1, .5), (.72, .855), (.02, 1)])
    ROWS = dict(rc=[(0, .20, .93, .86), (.12, .07, 1, .98), (.6, 0, 1, 1), (1, .04, 1, 1)], fg=[(0, 0, 1, 1), (.66, .05, .97, .97), (1, .26, .80, .70)], cv=[(0, 0, .92, .92), (.10, 0, 1, 1), (.90, 0, 1, 1), (1, .1, .9, .9)], tw=[(0, 0, 1, 1), (.78, .02, 1, 1), (1, .14, .92, .9)], sh=[(0, 0, 1, 1), (.6, .08, 1, 1), (1, .30, 1, .86)], cn=[(0, 0, 1, 1), (1, 0, 1, 1)],
        sl=[(0, 0, .95, .96), (.1, 0, 1, 1), (.84, 0, 1, 1), (1, .06, .88, .9)], pm=[(0, 0, 1, .96), (.5, 0, 1, 1), (1, 0, 1, .96)], bx=[(0, .05, 1, .94), (.5, 0, 1, 1), (1, .05, 1, .94)], bk=[(0, 0, 1, 1), (1, 0, 1, 1)], rf=[(0, 0, 1, 1), (1, 0, 1, 1)])
    def rows(s, g, part, B): return B.rows(*s.ROWS[part])
    def sect(s, part): return s.SEC.get(part, s.prof)
    def H(s, rows, part, mat='a', d=0, **k): return s.fl(rows, mat, d, s.sect(part), **k)
    def core(s, rows, part, d=3.0, mat='f'): r = sorted(rows, key=lambda q: q[0]); r[0] = (r[0][0] + 1.4, *r[0][1:]); r[-1] = (r[-1][0] - 1.4, *r[-1][1:]); return s.H(r, part, mat, d)
    def slice(s, g, B, rows, part, us, ds, sl=0, gap=2.2, mats='a', bv=None, v0=-.4, v1=1.4): # 몸을 앞뒤로 토막 내고 토막마다 두께를 달리함 (ds < 0 두꺼움)
        o = []; E = [-.2, *us, 1.2]
        for i, d in enumerate(ds): a, b = B.y0 + B.L * E[i] + (gap / 2 if i else 0), B.y0 + B.L * E[i + 1] - (gap / 2 if i < len(ds) - 1 else 0); k = sl * B.H / 2; o.append(s.pan(s.H(rows, part, mats[i % len(mats)], d), [(a - k, B.zb + B.H * v0), (a + k, B.zb + B.H * v1), (b + k, B.zb + B.H * v1), (b - k, B.zb + B.H * v0)], mats[i % len(mats)], bv, r=0, keep=False))
        return o
    def inlay(s, rows, part, poly, mat='g', d=2.2, r=0): return s.pan(s.H(rows, part, mat, d), poly, mat, 0, r=r, keep=False)   # 틈 안쪽에 박힌 면 (빛줄기)
    def fac(s, rows, pa, pb=None, mat='a', d=0, name='fac'): # 큰 면으로 깎은 몸: 자리마다 단면 pa · pb 를 번갈아 이어 마름모 면을 만듦
        R = []
        for i, r in enumerate(sorted(rows, key=lambda q: q[0])): y, zb, zt, w = r[:4]; q = r[4] if len(r) > 4 else (pb or pa) if i % 2 else pa; h = [(a * (w - d), zb + d + b * (zt - zb - 2 * d)) for a, b in q]; R.append([(x, y, z) for x, z in ccw(h + [(-x, z) for x, z in h[::-1]])])
        o = loft(R, mat, name); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) == 4], quad_method='SHORT_EDGE'); b.to_mesh(o.data); b.free(); o.data.update(); return o
    flat_ = 34  # 이 각도보다 꺾이면 모서리로 봄
    def build(s, g, out): forms.ANGLE['a'] = forms.ANGLE['b'] = forms.ANGLE['x'] = s.flat_; Theme.build(s, g, out)
    def handle(s, g): return []
    def brake(s, y0, y1, z, w, h, n=3, x=0, mat='a', sl=8, prof=None): # 각진 제퇴기: 비스듬한 옆 구멍 n 개
        H = s.fl([(y0, z - h * .8, z + h * .8, w * .8), (y0 + 7, z - h, z + h, w), (y1 - 1, z - h, z + h, w * .96)], mat, prof=prof or [(.62, 0), (1, .2), (1, .8), (.62, 1)], rnd=1.6); L = y1 - y0 - 12; cut(H, *[slab([(y0 + 10 + L * i / n, z - h * .56), (y0 + 10 + L * i / n + sl, z + h * .56), (y0 + 10 + L * (i + .58) / n + sl, z + h * .56), (y0 + 10 + L * (i + .58) / n, z - h * .56)], 40, 'k', 0, 1) for i in range(n)]); bevel(H, .9, 1, 26); x and xf(H, Matrix.Translation((x, 0, 0))); return [H]
    def dress(s, g, part, B, R): return [s.core(R, part), bevel(s.H(R, part), s.bv, 1, 26)]   # 세트마다: 겉 장갑을 어떻게 가르고 겹칠지
    def shell(s, g, part, *b): B = Bx(*b); return list(flat(s.dress(g, part, B, s.rows(g, part, B))))
    def clip(s, L, out): # 윤곽 밖은 잘라 냄
        o = []
        for q in flat(L): m = q.data.materials[0].name.split('.')[0]; k = isect(q, prism(rp(out, 2, 3), *WIDE, m, 'x')); len(k.data.polygons) and o.append(k)
        return o
    def receiver(s, g): return s.shell(g, 'rc', *g.rc)
    def fore(s, g): return s.shell(g, 'fg', *g.fg)
    def shroud(s, g, y0, y1, zb, zt, hw, z): return s.shell(g, 'sh', y0, y1, zb, zt, hw)
    def slide(s, g): return s.shell(g, 'sl', *g.sl)
    def beltbox(s, g, *b): return s.shell(g, 'bx', *b)
    def body(s, g, role, y0, y1, zb, zt, hw):
        k = dict(cover='cv', back='bk', twin='tw', pump='pm', rframe='rf').get(role); q = s.shell(g, k, y0, y1, zb, zt, hw) if k else [s.fl([(y0, zb, zt, hw), (y1, zb, zt, hw)], 'f')]; O = outl(role, y0, y1, zb, zt); return s.clip(q[:1], inset(ccw(rp(O, 2, 3)), 1.5)) + s.clip(q[1:], O) if k in ('bk', 'rf') else q # 속 뼈대는 겉보다 조금 안쪽 (같은 면이 겹쳐 얼룩지지 않게)
    def tip(s, g, y0, y1, z, b, x=0): return [cyl(y0 - 2, y1 - 1, z, 11 * b, 'f', 32, x)]     # 총구
    def muzzle(s, g, y0, y1, r, z, sup_=False, x=0):
        if sup_: return [cyl(y0 - 3, y1 - 1, z, r * .80, 'f', 36, x)] + s.shell(g, 'cn', y0 - (0 if g.kind == 'pistol' else 4), y1 - 3, z - r, z + r, r)
        return list(flat([s.tip(g, y0, y1, z, 1.2 if g.big else .9 if g.small else 1, x)]))
    def crest(s, g):
        if g.id == 'hammer':
            add(s.shell(g, 'fg', 147, 522, 57, 88.6, 17.2))
            with Part('root', 'muz'): add(s.tip(g, 528, 576, g.Z, 1))
    def topz(s, y): # 그 자리 몸통 윗면 높이
        z = -99
        for k, L in GROUPS.items():
            if k[0] == 'root' and k[1] in ('body', 'barrel'):
                for o in L:
                    b = BVHTree.FromPolygons([v.co[:] for v in o.data.vertices], [p.vertices[:] for p in o.data.polygons]); h = b.ray_cast(Vector((.3, y, 300)), Vector((0, 0, -1)))[0]; z = max(z, h.z) if h else z
        return z
    def sight_f(s, y, zr, zs, k=1.0): return Theme.sight_f(s, y, min(zr, s.topz(y) + .4), zs, k)
    def bipod(s, g):
        y0, y1, z = g.bipod[:3]
        with Part('root', 'body'): add(slab([(y0 - 4, z - 1), (y0 + 2, g.Z), (y0 + 20, g.Z), (y0 + 34, z + 5), (y0 + 34, z - 1)], 7.5, 'f', 1.6, 3))
        return Theme.bipod(s, g)
    def stk(s, g, out, mat='a', holes=(), w=(1, 1, 1), bv=1.3, r=6, prof=None, d=0): # 옆 윤곽으로 깎은 개머리판 조각
        S = Sx(g); H = s.fl([(S.y0 + S.L * u, S.zb - 6, S.zt + 2, S.hw * k) for u, k in zip(np.linspace(0, 1, len(w)), w)][::-1] + ([] if True else []), mat, d, prof or [(.62, 0), (1, .14), (1, .86), (.62, 1)]); return s.pan(H, [S.p(*q) for q in out], mat, bv, [[S.p(*q) for q in h] for h in holes], r, keep=False)
    def pad(s, g, u, v0, v1, mat='r', w=.8, t=5): S = Sx(g); a, b = S.p(u, v0), S.p(u, v1); m = S.p(u + .008, (v0 + v1) / 2); return limb([(0, *b), (0, *m), (0, *a)], [S.hw * w] * 3, [t * .9, t, t * .9], mat, sup(3, 16), 4)
    # ── 공통 부품: 얌전하게 ──
    def rail(s, y0, y1, z): return slab([(y0, z - 9), (y0 + 9, z - .9, 3), (y0 + 14, z, 2), (y1 - 14, z, 2), (y1 - 9, z - .9, 3), (y1, z - 9)], 8.6, s.railm, 1.5, 0)
    def palmdeco(s, g, a, b, zb, hw): return []
    def palm(s, g): y0, y1, zb, zt, hw = g.fg; a, b = g.hand - 47, g.hand + 53; return [limb([(0, a, zb + 16), (0, a + 8, zb + 15.6), (0, b - 8, zb + 15.6), (0, b, zb + 16)], [hw * .9, hw, hw, hw * .9], [14, 15.6, 15.6, 14], s.palmm, sup(3.0, 26), 1, sm=False)]
    def grip(s, g, z1=31, tail=True, z0=-66, **k): # 검은 고무 심 + 등을 감싸는 겉옷 한 장
        hw = k.get('hw', 14.8); Z = np.linspace(z1, z0, 9); o = [gbody('r', hw - .7, z0, z1, (1, 1, .96, 1, 1), None, True, 9, 2)]; H = gbody(s.shellg, hw, z0 + .5, z1, (1, 1, .97, 1, 1.01), None, True, 9, 2)
        o.append(s.pan(H, s.gripcut(z0, z1), s.shellg, .9, r=3, keep=False)); return o + ([slab([(-26, 31), (-22, 20), (-8, 16), (4, 26), (4, 34)], 12.5, 'f', 3, 4)] if tail else [])
    def gripcut(s, z0, z1): E = lambda z, u: (yc(z)[0] + yc(z)[1] * u, z); return [E(z1 + 2, -1.4), E(z1 + 2, .2), E(4, -.05), E(-26, -.12), E(z0 + 16, .10), E(z0 + 7, 1.3), E(z0 - 2, 1.3), E(z0 - 2, -1.4)]
    def pommel(s, g, z): return slab([(-15.4, z + .5), (26, z + .5), (23.6, z - 7.5), (-13, z - 7.5)], 14.6, 'f', 2.4)
    def guardo(s): return [(40, 34), (41, 12, 6), (50, .4, 6), (93, -1.2, 7), (103.4, 8, 6), (103.4, 34)]
    def vgrip(s, g):
        y, z0, z1, hw, d = g.vg; f = lambda z: (z - z0) / (z1 - z0); Z = np.linspace(z0, z1 + 4, 7); return [limb([(0, y + 5 * (1 - f(z)), z) for z in Z], [hw * q for q in (.90, .98, .97, .94, .97, 1, 1.05)], [d / 2 * q for q in (.90, .98, .97, .94, .97, 1, 1.08)], 'r', sup(2.9, 24), 2), limb([(0, y + 5.4, z0 - 2), (0, y + 5.2, z0 + 7)], [hw * .99] * 2, [d / 2 * .99] * 2, s.shellg, sup(2.9, 24), 1, sm=False)]
    def holo(s, y, z, w, h, zr):
        P = s.shp(0, z, w, h); zb = z - h; return [frame2(P, 2.6, y - 6, y + 6, 'a', 1.0), slab([(y - 30, zr - 3), (y - 27, zr + 4, 3), (y - 14, zb - .5, 3), (y + 10, zb - .5, 3), (y + 20, zr - 3)], 8.6, 'f', 1.8, 1.0)]
    def scope(s, g, y0, y1, z, R, posts, zr):
        L = y1 - y0; A = s.ospr; o = [lathe([(y0, R * .78), (y0 + 2, R * .92), (y0 + 20, R * .92), (y0 + L * .22, R * .64), (y0 + L * .60, R * .64), (y0 + L * .74, R), (y1 - 3, R), (y1, R * .93), (y1 - .4, R * .84), (y1 - 12, R * .76)], 'a', (0, z), 'y', A, a0=180 / A if A < 20 else 0), ring(y0 + 8, y0 + 11, z, R * .88, R * .94, 'f', max(A, 24) if A >= 20 else A), lensd(y1 - 11, z, R * .76, 1), lensd(y0 - .1, z, R * .70, -1)]
        a, b = posts; o.append(slab([(a - 15, zr - 1.5), (a - 9, z - R * .66 + 2, 3), (b + 9, z - R * .66 + 2, 3), (b + 15, zr - 1.5)], 6.4, 'f', 1.4, .8, holes=[[(a + 7, zr + 3.4), (a + 9, z - R * .66 - 3.4, 2), (b - 9, z - R * .66 - 3.4, 2), (b - 7, zr + 3.4)]])); o.append(ring((a + b) / 2 - 11, (a + b) / 2 + 11, z, R * .5, R * .74, 'f', A if A < 20 else 36)); return o
    ospr = 40   # 조준경 통의 각 수
    def barrel(s, g, y0, y1, r, z, x=0): return cyl(y0, y1, z, r, 's', 32, x)
    def magbody(s, g, m, t0, t1): return [m.seg(t0, t1, .8, 1.0, s.shellg, 1.4)]
    def well(s, g, m): y0, y1, zb = g.well; return slab([(y0 + 2, 44), (y0 + 5, zb + 5, 4), (y1 - 6, zb + 5, 4), (y1 - 1, 44)], 16.0, 'f', 2.2, 0)
    def tube(s, g, a, b, r, z): return cyl(a, b, z, r, 's', 30)
    def drum(s, g, yc_, zc, R, hw): # 얌전한 원판: 바깥 테 · 홈 · 낮은 가운데
        return [lathe([(-hw + 3, R * .97), (hw - 3, R * .97)], 'f', (yc_, zc), 'x', 60)] + mir(tubeh(hw - 9, hw, R, R * .70, s.shellg, (yc_, zc), 'x', 60, 1.6), lathe([(hw - 6, R * .655), (hw - 2.6, R * .655), (hw - 1.4, R * .62), (hw - 1.4, .05)], s.shellg, (yc_, zc), 'x', 56)) + [tubeh(-hw + 8, hw - 8, R, R * .9, s.shellg, (yc_, zc), 'x', 60, .6)]
    def frame(s, g): return slab([(-37, 47), (-36, 36, 6), (-12, 30, 6), (4, 28, 4), (g.fr - 12, 29, 5), (g.fr, 37, 5), (g.fr, 47)], 12.6, 'f', 2.4, 0)
    def after(s, g): pass
