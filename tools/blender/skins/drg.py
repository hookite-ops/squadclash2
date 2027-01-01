# 흑룡 스킨 다섯 자루가 함께 쓰는 용 부품: 머리 · 턱 · 뿔 · 이빨 · 비늘 목 · 날개 · 발톱
# 좌표는 총과 같음 (x 오른쪽 · y 총구 쪽 · z 위, mm). 움직이는 부품은 역할 뒤에 @이름 을 붙여 따로 담음 (muz@head, muz@jaw …)
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guns')]
from tech import *
import kit, tech
from ops import paint, rot4, MIR
from scipy.interpolate import PchipInterpolator, CubicSpline
ACC = '#ff3a1c'

def palette():
    """검은 옻칠 장갑 · 짙은 티타늄 뼈대 · 핏빛 금속 · 상아 뿔"""
    paint('A', 'cerk', '#101013', '#0c0c0f', r=.17, m=.3, wear=('#6d666c', .28, .7, .4), grime=('#050506', .4), rub=1.25)
    paint('B', 'gm', '#2e2d33', '#27262c', r=.34, m=.9, wear=('#85828a', .26, 1, .5), grime=('#0c0b0e', .6))
    paint('R', 'gm', '#8a0f15', '#6d0a10', r=.27, m=.85, wear=('#e0745c', .24, 1, .4), grime=('#1c0204', .6))
    paint('H', 'cer', '#e2d5bd', '#c7b391', r=.33, m=0, wear=('#f4ecdb', .3, 0, .4), grime=('#5a3d28', .6), rub=1.1)
    paint('K', 'cerk', '#2b2422', '#1b1615', r=.36, m=.15, wear=('#8b7a68', .34, .2, .5), grime=('#0a0807', .6), rub=1.2)
    paint('W', 'rub', '#5c0b10', '#3b060b', r=.42, m=.2, wear=('#a3262a', .36, .2, .4), grime=('#160203', .5))
    paint('S', 'cerk', '#1c1b20', '#141318', r=.3, m=.5, wear=('#6d6a72', .28, .8, .5), grime=('#050506', .5), rub=1.2)
    # 총 부품을 그대로 불러 써도 같은 색이 되게
    for a, b in (('cer', 'A'), ('cer2', 'S'), ('cerk', 'A'), ('gm', 'S'), ('gm2', 'B'), ('acc', 'R'), ('brass', 'R')): SPEC[a] = dict(SPEC[b])
    SPEC['ink'].update(col='#6e6a70', c2='#6e6a70', under='#101013'); SPEC['steel'].update(col='#4c4b51', c2='#424147'); SPEC['black'].update(col='#141417', c2='#111114')

# ── 매끈하게 흐르는 몸 (모서리 선은 앞뒤로 이어짐) ─────────────────────
def flow(st, mat='A', ny=26, d=0, y0=None, y1=None, name='flow'):
    """st = [(y, [(x, z) 아래 가운데 → 위 가운데])]: 오른쪽 반만 적음"""
    st = sorted(st, key=lambda s: s[0]); Y = np.array([s[0] for s in st], float); f = PchipInterpolator(Y, np.array([s[1] for s in st], float), axis=0); R = []
    for y in np.linspace(Y[0] if y0 is None else y0, Y[-1] if y1 is None else y1, ny):
        h = f(y); P = ccw([(a, b) for a, b in h] + [(-a, b) for a, b in h[-2:0:-1]]); P = inset(P, -d) if d else P; R.append([(a, y, b) for a, b in P])
    return loft(R, mat, name)
def pcut(o, pts, lo, hi, ax, mat, bv=1.0, r=2.0, minus=(), ang=28):
    """몸 o 에서 외곽선만큼 도려낸 장갑판"""
    q = isect(dup(o), prism(rp(pts, r, 3) if r else pts, lo, hi, mat, ax)); [cut(q, c) for c in minus]; setmat(q, mat); return bevel(q, bv, 1, ang) if bv else q
def sympl(o, pts, lo, hi, ax, mat, bv=1.0, r=2.0, minus=None, ang=28):
    q = pcut(o, pts, lo, hi, ax, mat, bv, r, minus() if minus else (), ang); return [q, xf(dup(q), MIR)]

# ── 뿔 · 이빨 · 발톱 · 지느러미 ────────────────────────────────────
def horn(pts, r0, tip=.62, ridges=8, n=5, mat='K', tipm='H', seg=10, flat=.86, r1=.05, glowk='ember', up=(0, 0, 1), ring=True, p=1.0):
    """마디진 뿔: 밑동은 짙은 뿔, 끝은 상아. 돌려줌 (조각들, 빛 고리 또는 None)"""
    P = catmull(pts, n); L = np.r_[0, np.cumsum([np.linalg.norm(np.array(b) - np.array(a)) for a, b in zip(P, P[1:])])]; T = L / L[-1]; F = PchipInterpolator(T, np.array(P)); R = lambda t: r0 * (r1 + (1 - r1) * (1 - t) ** p); o = []
    ts, sc = [], []
    for i in range(ridges): a, b = tip * i / ridges, tip * (i + 1) / ridges; k = b - a; ts += [a + k * .04, a + k * .30, a + k * .62, a + k * .96]; sc += [.90, 1.05, 1.05, .90]
    prof = [(math.cos(2 * math.pi * i / seg), math.sin(2 * math.pi * i / seg) * flat) for i in range(seg)]
    o.append(sweep([F(t) for t in ts], prof, mat, 'horn', up=up, sc=[R(t) * s for t, s in zip(ts, sc)]))
    tt = np.r_[tip - .005, tip + .02, np.linspace(tip + .06, .985, 6), 1.0]; o.append(sweep([F(t) for t in tt], prof, tipm, 'horntip', up=up, sc=[R(tip) * .84, R(tip) * .96] + [R(t) for t in tt[2:-1]] + [R(1) * .3])); g = None
    if ring: g = sweep([F(tip - .012), F(tip + .012)], prof, 'x', 'hring', up=up, sc=[R(tip) * 1.02] * 2, caps=False)
    return o, g
def tooth(p, d, r, L, bend=(0, 0, 0), mat='H', seg=6):
    """이빨: p 뿌리, d 방향, bend 끝이 휘는 쪽"""
    d = Vector(d).normalized(); b = Vector(bend); q = d.to_track_quat('Z', 'Y').to_matrix(); R = []
    for t, k in ((-.25, 1), (0, 1), (.4, .74), (.75, .38), (1, .05)): c = Vector(p) + d * L * t + b * max(0, t) ** 2; R.append([tuple(c + q @ Vector((r * k * math.cos(2 * math.pi * i / seg), r * k * math.sin(2 * math.pi * i / seg), 0))) for i in range(seg)])
    return loft(R, mat, 'tooth')
def blade(pts, w, mat='A', x=0, k=.12, seat=0):
    """등지느러미: 옆에서 본 외곽선(y, z)을 가운데가 두껍고 가장자리가 얇은 날로"""
    P = ccw(pts); c = np.mean(np.array(P), 0); I = [(c[0] + (a - c[0]) * .42, c[1] + (b - c[1]) * .42) for a, b in P]; n = len(P); V = []
    for q, S_, h in ((1, P, k), (1, I, 1), (-1, P, k), (-1, I, 1)): V += [(x + q * w * h, a, b) for a, b in S_]
    F = [tuple(range(n, 2 * n)), tuple(range(3 * n, 4 * n))[::-1]]
    for i in range(n): j = (i + 1) % n; F += [(i, j, n + j, n + i), (2 * n + j, 2 * n + i, 3 * n + i, 3 * n + j), (j, i, 2 * n + i, 2 * n + j)]
    return mesh(V, F, mat, 'blade')

# ── 비늘 목: 겹쳐진 고리판 ───────────────────────────────────────
def fmat(o, idx, mat):
    """면 번호 idx 만 다른 재질로"""
    o.data.materials.append(M(mat)); k = len(o.data.materials) - 1; P = o.data.polygons
    for i in idx: P[i].material_index = k
    return o
def collar(sec_, y0, y1, d0=-1.4, d1=1.6, tip=6.0, t=2.4, mat='A', rim='R', nn=4, sharp=1.0, keep=None):
    """고리판 하나: 앞(y1)은 좁고 뒤(y0)는 벌어지며, 면마다 비늘 끝이 뒤로 뾰족. sec_(y) → 단면. keep(i, y) 로 면마다 끝 길이 조절"""
    def rg(y, d, k):  # k: 비늘 끝을 얼마나
        P = inset(ccw(sec_(y)), -d); N = len(P); R = []
        for i in range(N):
            a, b = np.array(P[i]), np.array(P[(i + 1) % N]); w = np.linalg.norm(b - a); f = min(1, w / 14) * (keep(i) if keep else 1)
            for j in range(nn): u = j / nn; q = a + (b - a) * u; R.append((q[0], y - k * tip * f * (1 - abs(2 * u - 1)) ** sharp, q[1]))
        return R
    L = [rg(y1, d0 - .8, 0), rg(y1 - .8, d0, 0), rg(y0 + (y1 - y0) * .45, d0 + (d1 - d0) * .45, .5), rg(y0 + 1.1, d1, .93), rg(y0, d1 - .9, 1), rg(y0 + .8, d1 - t, .95), rg(y1 - 1.0, d0 - t, 0)]
    n = len(L[0]); m = len(L); V = [v for r in L for v in r]; F = [(k * n + i, k * n + (i + 1) % n, ((k + 1) % m) * n + (i + 1) % n, ((k + 1) % m) * n + i) for k in range(m) for i in range(n)]
    o = mesh(V, F, mat, 'collar'); return fmat(o, [k * n + i for k in (3, 4) for i in range(n)], rim) if rim else o
def ring_glow(sec_, y, w, d, name='ember', node=None, bone='root', cat='body', mat='glow_acc', cutter=None):
    """고리판 사이 불씨 이음"""
    f = lambda y_, q: [(a, y_, b) for a, b in inset(ccw(sec_(y_)), -q)]; o = loft([f(y - w / 2, d - .6), f(y - w / 2 + .3, d), f(y + w / 2 - .3, d), f(y + w / 2, d - .6)], 'x', 'seam', caps=bool(cutter)); cutter and cut(o, *cutter())
    return glow(o, name, mat, bone, cat + ('@' + node if node else ''))

# ── 얹는 비늘 (고해상도에만) ──────────────────────────────────────
def scales(side, u0, u1, v0, v1, w=7, L=8.5, ang=180, keep=None, mat='S', h=.42, tipk=.42, lift=None):
    """겹쳐진 비늘 밭 (고해상도에만). ang: 비늘 끝이 가리키는 쪽 (180 = u 의 -쪽, -90 = 아래). keep(u, v) 참인 자리만"""
    s = sd(side); ca, sa = math.cos(ang * D2R), math.sin(ang * D2R); hor = abs(ca) > .7; pu, pv = (L * .62, w * 1.02) if hor else (w * 1.02, L * .62); nu, nv = int((u1 - u0) / pu), int((v1 - v0) / pv); V, F = [], []
    P = [(-L * .42, -w * .40), (-L * .20, -w * .5), (L * tipk * .4, -w * .5), (L * .5, 0), (L * tipk * .4, w * .5), (-L * .20, w * .5), (-L * .42, w * .40)]; n = len(P)
    for i in range(nu + 1):
        for j in range(nv + 1):
            u = u0 + i * pu + (0 if hor else (j % 2) * pu / 2); v = v0 + j * pv + ((i % 2) * pv / 2 if hor else 0)
            if u > u1 or v > v1 or (keep and not keep(u, v)): continue
            m = len(V); hk = h * (.8 + .4 * ((i * 7 + j * 13) % 5) / 4)
            for q, hh in ((1.0, -kit.OFF * .92), (.84, None)):
                for a, b in P: a, b = a * q, b * q; V.append(s.P(u + a * ca - b * sa, v + a * sa + b * ca, hh if hh is not None else -.22 + hk * (a / L + .42)))
            V.append(s.P(u + L * .02 * ca, v + L * .02 * sa, -.06 + hk * .5)); F += [(m + k, m + (k + 1) % n, m + n + (k + 1) % n, m + n + k) for k in range(n)] + [(m + n + k, m + n + (k + 1) % n, m + 2 * n) for k in range(n)]
    if not V: return
    me = bpy.data.meshes.new('scales'); me.from_pydata([tuple(v) for v in V], [], F); me.materials.append(M(mat)); me.update(); o = kit.obj('scales', me)
    T = 2 * n; nf = len(F) // T; fl = [1 if me.polygons[k * T + n].normal.dot(s.n) < 0 else 0 for k in range(nf)]
    if sum(fl) > nf / 2: me.flip_normals(); me.update()
    return addf(o, *s.key)
def inpoly(poly):
    """다각형 안인지 (비늘 밭의 keep 으로)"""
    P = [tuple(p[:2]) for p in poly]
    def f(u, v):
        c = False; j = len(P) - 1
        for i in range(len(P)):
            if (P[i][1] > v) != (P[j][1] > v) and u < (P[j][0] - P[i][0]) * (v - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]: c = not c
            j = i
        return c
    return f

# ── 용 머리 ────────────────────────────────────────────────────
class Beast:
    """머리·턱 조각 모음. 목 관절을 기준으로 만들고 place() 로 총에 앉힘"""
    def __init__(s): s.P = {}; s.G = []
    def add(s, node, *os): s.P.setdefault(node, []).extend(flat(os)); return s
    def glow(s, node, o, name='ember', mat='glow_acc'): s.G.append((node, o, name, mat)); return s
    def place(s, M, bone='root', cat='muz', Mj=None):
        """머리에 붙는 것은 역할@head, 턱은 역할@jaw …"""
        for n, L in s.P.items():
            for o in L: (addf if o.get('over') else add)(xf(o, Mj if Mj and n == 'jaw' else M), bone=bone, cat=f'{cat}@{n}')  # over: 고해상도에만 얹는 것
        for n, o, name, mat in s.G: glow(xf(o, Mj if Mj and n == 'jaw' else M), name, mat, bone, f'{cat}@{n}')
def two(o): return [o, xf(dup(o), MIR)]
def ribbon(path, prof, sc, mat, n=5, name='ribbon', up=(0, 0, 1)):
    """길을 따라가는 각진 띠 (눈두덩·턱선)"""
    P = catmull(path, n); L = len(path); t = np.linspace(0, L - 1, len(P)); return sweep(P, prof, mat, name, up=up, sc=[float(np.interp(q, range(L), sc)) for q in t])
def frill(roots, tips, r=2.4, scal=.34, t=.55, mat='W', bone_='K', tipm='H', ridges=4, mid=None):
    """부챗살 볏: 가시 사이에 얇은 막. 막 끝은 안쪽으로 둥글게 파임"""
    o = []; N = 7
    for i, (a, b) in enumerate(zip(roots, tips)):
        a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2 + np.array(mid[i] if mid else (0, 0, 0)); o += horn([a, m, b], r, .66, ridges, 3, bone_, tipm, 7, .9, ring=False)[0]
    for (a, b), (c, d) in zip(zip(roots, tips), zip(roots[1:], tips[1:])):
        a, b, c, d = [np.array(q, float) for q in (a, b, c, d)]; b2, d2 = a + (b - a) * .80, c + (d - c) * .80; nrm = np.cross(b - a, d - c); nrm = nrm / np.linalg.norm(nrm); ro = [a + (c - a) * k / N for k in range(N + 1)]; e = (b2 + d2) / 2; inn = (a + c) / 2
        tp = [b2 + (d2 - b2) * k / N + (inn - e) * scal * math.sin(math.pi * k / N) for k in range(N + 1)]; V = [tuple(p + nrm * q) for q in (t, -t) for p in ro + tp]; M_ = 2 * (N + 1); F = []
        for k in range(N): F += [(k, k + 1, N + 1 + k + 1, N + 1 + k), (M_ + k + 1, M_ + k, M_ + N + 1 + k, M_ + N + 1 + k + 1), (k + 1, k, M_ + k, M_ + k + 1), (N + 1 + k, N + 1 + k + 1, M_ + N + 1 + k + 1, M_ + N + 1 + k)]
        F += [(0, N + 1, M_ + N + 1, M_), (N, M_ + N, M_ + 2 * N + 1, 2 * N + 1)]; o.append(mesh(V, F, mat, 'web'))
    return o
def fangs(B, node, st, up, bend=-1.3, lean=.11):
    """이빨 줄: st = [(y, 길이, 굵기)], up 참이면 위로. 자리는 rail(y) → (x, z)"""
    rail, rows = st
    for y, L, r in rows:
        x, z = rail(y)
        for k in (1, -1): B.add(node, tooth((k * x, y, z), (k * lean, -.11, 1 if up else -1), r, L, (0, bend, 0)))
rail_ = lambda Y, X, Z: (lambda y: (float(np.interp(y, Y, X)), float(np.interp(y, Y, Z))))

# 어른 용 (타이탄). 앞 +y, 총열 가운데 z = -3.4. 점 순서: 입천장 가운데 · 입천장 끝 · 입술 아래 · 입술 위 · 뺨 · 광대 · 눈두덩 · 윗면 끝 · 윗면 가운데
ELDER = [(-8, [(0, -21), (8, -21), (13, -19), (16, -14), (18, -5), (18.5, 3), (16.5, 12), (8, 18.5), (0, 20)]),
  (12, [(0, -19), (9, -19), (15, -17.5), (18.5, -12), (21, -4), (22, 4), (19.5, 15), (9, 23), (0, 25)]),
  (32, [(0, -12), (9.5, -12), (15.5, -10.5), (18.5, -7), (21.5, 0), (22, 7), (20, 18.6), (9.5, 25.4), (0, 27.5)]),
  (50, [(0, -3), (9, -3), (13.5, -4), (16.5, -2.5), (18.2, 2.5), (17.0, 8), (17.4, 18.0), (8.5, 23.2), (0, 25)]),
  (66, [(0, 0), (8.5, 0), (12.5, -2.6), (15, -1), (16, 4), (14.8, 9), (12.6, 14.6), (6.6, 18.0), (0, 19.2)]),
  (84, [(0, 1), (8, 1), (11.2, -1.8), (13.2, 0), (13.6, 4), (12.4, 8.4), (9.8, 12.4), (4.8, 14.8), (0, 15.6)]),
  (100, [(0, .5), (7.5, .5), (10.6, -2), (12.4, -.2), (12.8, 3.8), (12.0, 8), (9.6, 12), (4.8, 14.4), (0, 14.4)]),
  (112, [(0, 0), (7, 0), (10.6, -2.8), (12.6, -1), (13.4, 3.4), (12.9, 8.6), (10.6, 13.8), (5.8, 16.4), (0, 14.2)]),
  (121, [(0, -.8), (6.4, -.8), (9.8, -4.4), (11.6, -2.6), (12.4, 1.8), (11.8, 7.6), (9.8, 13), (5.6, 15.6), (0, 12.6)]),
  (129, [(0, -1.8), (4.6, -1.8), (6.8, -5.4), (8.2, -3.8), (8.8, 0), (8.2, 5), (6.8, 9.6), (4, 11.8), (0, 9.4)]),
  (134, [(0, -2.4), (2.4, -2.4), (3.4, -5), (4.4, -4), (4.8, -1.4), (4.4, 2), (3.6, 5.2), (2.2, 6.8), (0, 5.4)])]
ELDER_J = [(20, [(0, -24), (8, -23), (14, -20), (17, -14), (16, -10), (10, -10), (0, -10)]), (34, [(0, -24), (8, -23), (15, -19.5), (17.6, -13), (15.8, -9), (11.5, -9.8), (0, -9.8)]),
  (54, [(0, -21.6), (7, -20.6), (13.6, -17), (15.6, -10), (13.6, -6.2), (10, -9.8), (0, -9.8)]), (78, [(0, -18.4), (6, -17.6), (11.7, -14.4), (13.3, -8.2), (11.4, -4.6), (8.4, -9.6), (0, -9.6)]),
  (102, [(0, -17.2), (5.2, -16.4), (10.6, -13.4), (12.2, -7.8), (10.4, -4.8), (7.4, -9.6), (0, -9.6)]), (118, [(0, -16.6), (4.6, -16), (9.2, -13.2), (10.6, -8.2), (9.2, -5.8), (6, -9.4), (0, -9.4)]), (128, [(0, -13.4), (2.4, -13), (5, -11.4), (6, -8.6), (5.2, -6.8), (3, -9), (0, -9)])]
ELDER_H = ((11.5, 24, 19), (15.0, 7, 28.4), (19.6, -18, 33.0), (24.8, -44, 32.0), (28.0, -72, 36.4))
def elder(bore=8.2, zb=-3.4, ny=36, horns=ELDER_H, fr_=1.0, seg=10, ridges=9):
    """성룡: 긴 주둥이, 치켜 올라간 눈두덩, 뒤로 뻗은 큰 뿔, 뺨의 부챗살 볏"""
    B = Beast(); f = lambda d=0, m='A': flow(ELDER, m, ny, d); hole = lambda r=0: lathe([(26, bore + r), (112, bore + r), (138, bore + r + 1.4)], 'dark', (0, zb), 'y', 24)
    eye = [(67.5, 9.2), (60, 14.4), (51, 17.4), (43.5, 17.4), (45, 12.6), (52, 9.0), (60, 7.8)]; pr = lambda P, m='dark', a=6: prism(P, a, 60, m, 'x'); nos = rp([(116.5, 9.4), (121.5, 12.2), (127.6, 8.4), (123, 6.2)], 1.2, 2)
    core = f(-1.0, 'B'); cut(core, hole(), *two(pr(inset(ccw(eye), -.5)))); B.add('head', core); big, mid = f(1.0), f(.45)
    # 이마 방패 · 콧등 판 · 핏빛 등줄기 · 뺨 판 · 입술 판 · 코 덮개
    B.add('head', pcut(big, [(-13, -6), (-15.5, 18), (-16.4, 38), (-13.4, 55), (-6, 70), (0, 76.5), (6, 70), (13.4, 55), (16.4, 38), (15.5, 18), (13, -6)], 8, 60, 'z', 'A', .9, 2))
    B.add('head', *[pcut(mid, [(k * a, y) for a, y in ((2.6, 77.6), (5.6, 73.6), (11.2, 64), (11.2, 92), (10.2, 106.5), (2.6, 110))], 5, 60, 'z', 'S', .6, 1.0) for k in (1, -1)])
    B.add('head', blade([(8, 24.6), (8, 27.6), (30, 29.6), (50, 27.4), (72, 20.0), (92, 16.8), (110, 16.4), (113, 12.6), (92, 13.4), (72, 16), (50, 22)], 2.2, 'R', k=.5))
    B.add('head', *sympl(big, [(-9, -8), (-9, 6), (8, 10.5), (28, 9.6), (40, 6.4), (47, 4.6), (58, 5.0), (53, -1.6), (40, -4.4), (28, -9), (10, -13)], 4, 60, 'x', 'A', .9, 1.5))
    B.add('head', *sympl(f(.6), [(54, 1.2), (61, 5.6), (78, 6.8), (98, 6.4), (113, 5.6), (113, -4.6), (96, -2.8), (70, -3.8), (56, -5.2)], 4, 60, 'x', 'A', .8, 1, minus=lambda: [hole(.2)]))
    cap_ = f(.7); cap_ = pcut(cap_, [(108.6, 30), (112.5, 16.4), (109.5, 8), (114.6, 4.6), (114.6, -8), (140, -8), (140, 30)], -40, 40, 'x', 'A', .8, 1, minus=[hole(.2), *two(pr(nos, 'dark', 4))]); B.add('head', cap_)
    # 눈두덩: 앞은 낮고 뒤로 치켜 올라가 뿔처럼 끝남
    br = ribbon([(9.4, 70.5, 13.0), (14.6, 60, 17.2), (18.4, 49, 20.4), (20.6, 38, 22.4), (22.6, 24, 25.4), (24.0, 13, 29.4)], [(-3.4, -1.5), (2.6, -2.7), (4.0, -1.5), (3.0, .5), (.2, 2.3), (-3.2, 1.5)], [.45, .95, 1.12, 1.05, .72, .10], 'A'); B.add('head', *two(br))
    for q, P, m in ((-.75, inset(ccw(eye), .3), 'glow_eye'),):
        e = isect(flow(ELDER, 'x', ny, q), pr(P, 'x', 7)); cut(e, prism([(54.6, 4), (56.6, 4), (56.2, 11), (55.4, 20), (54.2, 20), (53.8, 11)], 5, 60, 'x', 'x')); [B.glow('head', o, 'eye', m) for o in two(e)]
    n_ = isect(flow(ELDER, 'x', ny, -.9), pr(inset(ccw(nos), .5), 'x', 4)); [B.glow('head', o) for o in two(n_)]
    # 턱
    jf = lambda d=0, m='A': flow(ELDER_J, m, int(ny * .72), d); jc = jf(-.7, 'B'); cut(jc, hole()); B.add('jaw', jc)
    B.add('jaw', *sympl(jf(.6), [(24, -26), (24, -13), (34, -9.4), (50, -6.0), (70, -3.4), (112, -3.6), (131, -5), (131, -13), (116, -14.6), (104, -14.2), (84, -16.6), (60, -20.4), (44, -26)], 4.5, 60, 'x', 'A', .8, 1, minus=lambda: [hole(.2)]))
    for y, z, L in ((56, -21.4, 9), (78, -18.6, 9), (100, -17.0, 10), (119, -16.2, 13)): B.add('jaw', blade([(y - 8, z + 4.6), (y + 8, z + 4.6), (y + 3, z - .8), (y - 8 - L * .6, z - L * .60), (y - 6.5, z + .6)], 2.2, 'K'))
    fangs(B, 'head', (rail_([66, 84, 102, 116, 127], [11.6, 10.5, 9.9, 9.8, 7.6], [-1.6, -.9, -1.2, -2.6, -4.6]), [(66, 3.8, 1.3), (74, 4.8, 1.4), (82, 5.4, 1.45), (90, 4.6, 1.35), (98, 5.0, 1.4), (106, 5.8, 1.5), (114.5, 8.6, 1.95), (122.4, 9.8, 2.1)]), False)
    fangs(B, 'jaw', (rail_([54, 78, 102, 118], [12.4, 10.2, 9.2, 8.0], [-7.4, -6.0, -6.2, -7.2]), [(62, 3.4, 1.2), (70, 4.4, 1.3), (78, 5.0, 1.35), (86, 4.4, 1.3), (94, 4.8, 1.3), (102, 5.4, 1.4), (110, 6.8, 1.6), (118.2, 8.6, 1.9)]), True, -1.1, .13)
    # 큰 뿔 · 뺨 볏 · 이마에서 이어지는 등지느러미
    for k in (1, -1): o, g = horn([(k * x, y, z) for x, y, z in horns], 6.6, .60, ridges, seg=seg); B.add('head', *o); B.glow('head', g)
    fa, fb = [(17.6, 12, 9), (19.0, 6, 0), (17.6, 4, -9.4), (13.6, 6, -17)], [(31, -30, 14.5), (36.5, -26, -2), (31.5, -20, -18.5), (21, -13, -28.5)]; fr = frill(fa, [tuple(p + (q - p) * fr_ for p, q in zip(a, b)) for a, b in zip(fa, fb)], 2.5, mid=[(2.4, 3, .6), (3.2, 3, 0), (2.6, 2.6, -.8), (1.6, 2, -1.4)]); B.add('head', *[q for o in fr for q in two(o)])
    for y, z, h, l in ((34, 26.6, 7, 14), (18, 25.6, 10, 18), (0, 22.4, 11, 18)): B.add('head', blade([(y + l * .5, z - 2.4), (y - l * .1, z + h * .42), (y - l * .9, z + h), (y - l * .55, z + h * .1), (y - l * .5, z - 2.4)], 2.0, 'A'))
    # 목구멍 불빛
    B.glow('head', lathe([(40, bore - 1.2), (40.2, .02)], 'x', (0, zb), 'y', 24, caps=False)); B.glow('head', prism([(-1.6, 56), (1.6, 56), (1.0, 116), (-1.0, 116)], zb + bore - .35, zb + bore - .05, 'x', 'z')); B.glow('jaw', prism([(-2.0, 56), (2.0, 56), (1.2, 112), (-1.2, 112)], zb - bore + .05, zb - bore + .35, 'x', 'z'))
    return B

# ── 다섯 자루가 함께 쓰는 총 부품 ─────────────────────────────────
def octo(hw, zb, zt, tw=.56, tc=13, bw=.56, bc=13): return [(-hw * bw, zb), (hw * bw, zb), (hw, zb + bc), (hw, zt - tc), (hw * tw, zt), (-hw * tw, zt), (-hw, zt - tc), (-hw, zb + bc)]
def neck(sec_, Y, d0, d1, tip, bone='root', cat='body', seam0=0, order=1, mat='A', fin=None, over=5.0, ringw=2.0, seams=True, glowd=1.0, cutter=None):
    """비늘 목: Y = 고리판 경계 (뒤 → 앞). d0·d1·tip 은 숫자나 y 함수. 경계마다 불씨 이음 seam0, seam1 …"""
    F = lambda q: q if callable(q) else (lambda y: q); d0, d1, tip = F(d0), F(d1), F(tip); n = len(Y) - 1
    for i in range(n):
        a, b = Y[i], Y[i + 1]; c = collar(sec_, a, b + (over if i < n - 1 else 0), d0(a), d1(a), tip(a), 2.4 + max(0, -d0(a)) * .3, mat); cutter and cut(c, *cutter()); add(c, bone=bone, cat=cat)
        if fin: h = fin(a); zt = max(q[1] for q in sec_(a)); h and add(blade([(b - 1, zt + d0(b) - 1.5), (a + (b - a) * .45, zt + d1(a) + h * .30), (a - 5, zt + d1(a) + h), (a + 1.5, zt + d1(a) + h * .12), (a + 3, zt + d0(a) - 1.5)], 2.1, 'K'), bone=bone, cat=cat)
        if seams and i: ring_glow(sec_, a - ringw * .55 - .3, ringw, d0(a) + glowd, node=f'seam{seam0 + (n - 1 - i) * order if order > 0 else seam0 + i - 1}', bone=bone, cat=cat, cutter=cutter)
def almond(w, h, h2, zc, n=15):
    """눈 모양 외곽선 (x, z): 위로 h, 아래로 h2 볼록"""
    f = lambda x, k: math.sqrt(max(0, ((w * w + k * k) / (2 * k)) ** 2 - x * x)) - ((w * w + k * k) / (2 * k) - k); X = np.linspace(-w, w, n); return [(x, zc - f(x, h2)) for x in X] + [(x, zc + f(x, h)) for x in X[-2:0:-1]]
def eyesight(y, zr, zc, w=19.5, h=12.8, L=11, cat='ironr', bone='root', foot=(-27, 20), lens=True, horns=True):
    """용의 눈 가늠창: 눈 모양 틀 + 눈두덩 장갑 + 작은 뿔. 가운데 세로 눈동자는 게임이 조준점으로 그림. foot=None 받침 없이 (따로 만듦)"""
    with Part(bone, cat):
        O, I = almond(w + 4.2, h + 2.8, h + 2.6, zc, 19), almond(w, h, h, zc, 19); fr = prism(O, y - L * .5, y + L * .5, 'S', 'y', ch=1.3); cut(fr, prism(I, y - 40, y + 40, 'dark', 'y')); add(fr)
        # 위 눈두덩: 앞뒤로 튀어나온 검은 장갑
        T = almond(w + 6.8, h + 5.8, h + 3, zc + .2, 19)[18:]; T = [p for p in T if p[1] > zc + 1.5]; U = [(a, b) for a, b in almond(w + 4.4, h + 1.9, h, zc, 19)[18:] if b > zc + 1.0]; add(prism(T + U[::-1], y - L * .5 - 4.0, y + L * .5 + 1.6, 'A', 'y', ch=(1.1)))
        for k in (1, -1):
            if horns: add(*horn([(k * a, y + b, zc + c) for a, b, c in ((w * .78, 1, h * .86), (w * 1.04, -3, h * 1.26), (w * 1.20, -12, h * 1.56), (w * 1.25, -20, h * 1.80))], 2.9, .56, 5, 4, glowk=None, ring=False)[0])
            add(prism(rp([(k * (w + 4.4), zc + 2.0), (k * (w + 8.6), zc + 5.0), (k * (w + 3.2), zc - 3.4), (k * (w + 1.8), zc - 1.4)], .5, 2), y - L * .5 - 1.4, y + L * .5 + .4, 'R', 'y', ch=.6))
        if foot: zb = zc - h - 1.6; a0, a1 = foot; ped = prism(rp([(a0, zr - 5), (a0, zr + 2.2, 1), (a0 + 7, zr + 4.6, 2), (y - 7, zb, 3), (y + 6.5, zb, 3), (a1 - 5, zr + 4.6, 2), (a1, zr + 2.2, 1), (a1, zr - 5)], .4, 3), -7.2, 7.2, 'A', 'x', ch=1.8); add(ped); add(prism(rp([(a0 + 3, zr - 6), (a1 - 3, zr - 6), (a1 - 3, zr + 2.4), (a0 + 3, zr + 2.4)], 1.2, 2), -11.6, 11.6, 'S', 'x', ch=1.6))
        E0, E1 = almond(w + 1.9, h + 1.35, h + 1.35, zc, 19), almond(w + .7, h + .55, h + .55, zc, 19); n = len(E0); yb = y - L * .5 - .22; q = mesh([(a, yb, b) for a, b in E0] + [(a, yb, b) for a, b in E1], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'x'); glow(face(q, (0, -1, 0)), 'ember', 'glow_acc', bone, cat + '@eye')
        if lens: g = almond(w + .3, h + .3, h + .3, zc, 19); glow(face(mesh([(a, y + 1.5, b) for a, b in g], [tuple(range(len(g)))], 'x'), (0, -1, 0)), 'lens', 'glass')
def heart(bodies, y, z, x, R=12, side=(-1, 1), cat='body', bone='root', fins_=8):
    """심장 반응로: 핏빛 고리 속에서 뛰는 불. 발톱 넷이 움켜쥠"""
    for k in side:
        with Part(bone, cat + '@heart'): r = reactor(bodies[0] if bodies else None, k, y, z, x, R, 'R', name='ember', fins=fins_, depth=6, lensm=False)
        for b in bodies[1:]: cut(b, xf(lathe([(x - 6, R), (x + 8, R)], 'B', (y, z), 'x', 36), MIR if k < 0 else Matrix.Identity(4)))
        add(r, bone=bone, cat=cat)
        for i in range(4):
            c = prism(rp([(R * .52, 0), (R * .80, 2.0), (R + 2.6, 3.0), (R + 4.2, 0), (R + 2.6, -3.0), (R * .80, -2.0)], .5, 2), x - .4, x + 2.4, 'K', 'x', ch=.9); c = move(rot(c, 'X', 45 + 90 * i), 0, y, z); add(c if k > 0 else xf(c, MIR), bone=bone, cat=cat)
def wing(name, pivot, wrist, tips, side, x=22.0, cat='body', bone='root', memb='W', r=3.0, claws=True, scal=.30, cap=True, body='A', M=None):
    """접힌 날개: 어깨 → 손목 → 뒤로 뻗은 손가락뼈들, 사이에 핏빛 막. 좌표는 (y, z), side -1 왼쪽"""
    k = side; W = np.array(wrist, float); P = np.array(pivot[1:], float); T = [np.array(t, float) for t in tips]; n = len(T); o = []; key = dict(bone=bone, cat=f'{cat}@{name}')
    prof = [(-.62, -.8), (.25, -1.0), (.8, -.45), (.8, .45), (.25, 1.0), (-.62, .8)]; X = lambda i, t: x - 1.0 * i + 1.2 * math.sin(math.pi * min(1, t))
    # 막 (손가락 뒤에 얇게 한 장씩 겹침)
    for i in range(n - 1):
        a, b = T[i], T[i + 1]; N = 8; e = [a * .985 + W * .015 + (b - a) * s_ + (W - (a + b) / 2) * scal * math.sin(math.pi * s_) * .55 for s_ in np.linspace(0, 1, N + 1)]; pl = [tuple(W)] + [tuple(q) for q in e]; o.append(prism(pl, *sorted((k * (x - 1.9 - i), k * (x - .9 - i))), memb, 'x', ch=.25))
    for i, t in enumerate(T): # 손가락뼈
        L = np.linalg.norm(t - W); d = (t - W) / L; nn = np.array([-d[1], d[0]]) * (1 if d[0] < 0 else -1); pts = [(k * (X(i, u) + (0 if u < .99 else -.4)), *(W + (t - W) * u - nn * L * .035 * math.sin(math.pi * u))) for u in (0, .12, .40, .46, .52, .75, 1.0)]
        o.append(sweep(pts, [(a * k, b) for a, b in prof], body, 'finger', up=(0, 0, 1), sc=[r * q * (1 - .08 * i) for q in (1.15, 1.1, .82, 1.12, .80, .58, .12)]))
        if claws and i < 3: o.append(tooth(tuple(np.array(pts[-1]) + np.array((0, *(-d * 6)))), (0, *d), r * .52, 13, (0, 0, -1.5), 'H', 6))
    # 어깨뼈·손목 마디
    q = [(k * (x + .4), *P), (k * (x + 2.2), *((P + W) / 2 + np.array([1.5, .6]))), (k * (x + .8), *W)]; o.append(sweep(catmull(q, 4), [(a * k, b) for a, b in prof], body, 'arm', sc=list(np.interp(np.linspace(0, 1, 9), [0, .3, .8, 1], [1.7 * r, 1.4 * r, 1.1 * r, 1.35 * r]))))
    o.append(xf(lathe([(x - 3.2, r * 1.25), (x + 2.8, r * 1.25), (x + 3.8, r * .85)], 'R', tuple(W), 'x', 14), MIR if k < 0 else Matrix.Identity(4)))
    if cap: o.append(xf(lathe([(x - 4.4, 8.6), (x + 2.0, 8.6), (x + 3.0, 7.6), (x + 3.0, 5.4), (x + 2.0, 5.0), (x + 2.0, .02)], 'B', tuple(P), 'x', 26, caps=False), MIR if k < 0 else Matrix.Identity(4))); weld(o[-1]); o.append(xf(lathe([(x + 1.6, 4.2), (x + 3.6, 3.4), (x + 3.9, 2.2)], 'R', tuple(P), 'x', 16), MIR if k < 0 else Matrix.Identity(4))); glow(xf(lathe([(x + 2.02, 4.95), (x + 2.25, 4.8), (x + 2.25, 4.35), (x + 2.02, 4.2)], 'x', tuple(P), 'x', 26, caps=False), MIR if k < 0 else Matrix.Identity(4)), 'ember', 'glow_acc', bone, f'{cat}@{name}')
    pv = Vector((k * abs(pivot[0]), pivot[1], pivot[2])); add([xf(q, M) for q in o] if M else o, **key); INFO.setdefault('pivot', {})[name] = [round(q / 1e3, 5) for q in (M @ pv if M else pv)]
def pivot(name, *p): INFO.setdefault('pivot', {})[name] = [round(q / 1e3, 5) for q in p]
def ammo(c, n, u, w, h):
    """잔탄 화면 (게임이 숫자를 그림)"""
    add(*screen(c, n, u, w, h, 'root'))

def run(id, acc=None, views=('hip', 'L', 'ql', 'q', 'T', 'R'), glow=(1, .30, .05), **k):
    """python3 skins/<id>.py <출력 폴더> [fast|full]: 미리보기만 / 빠른 굽기 / 완성 굽기"""
    import prev; prev.GC[:] = glow; out = sys.argv[1] if len(sys.argv) > 1 else 'out'; mode = sys.argv[2] if len(sys.argv) > 2 else ''; os.makedirs(out, exist_ok=True)
    if mode != 'full': preview(f'{out}/{id}_p.jpg', views, 960, 540)
    N = {}; [N.__setitem__(c, N.get(c, 0) + sum(len(p.vertices) - 2 for o in v for p in o.data.polygons)) for (b, c), v in GROUPS.items()]
    print(id, '삼각형', sum(N.values()), ' '.join(f'{a}:{b}' for a, b in N.items()), '빛', sum(len(p.vertices) - 2 for g in GLOWS for p in g[3].data.polygons))
    if mode: process(id, out, 1024 if mode == 'fast' else k.pop('size', 2048), acc or ACC, fast=mode == 'fast', info={q: INFO[q] for q in ('screen', 'pivot', 'rot') if q in INFO}, **k)

# ── 새끼 용 (스웜): 큰 눈, 짧은 주둥이, 돋기 시작한 뿔 ─────────────────────
HATCH = [(-15, [(0, -7), (3, -7), (5, -6), (6.5, -4), (7.2, 0), (7, 4), (6, 7.5), (3, 9.5), (0, 10)]), (-6, [(0, -9), (4, -9), (7, -8), (9.2, -5.5), (10.6, -1), (10.8, 4), (9.2, 9.2), (4.6, 12.4), (0, 13.2)]),
  (4, [(0, -9.4), (5, -9.4), (8.4, -9), (10.6, -6.6), (12, -2), (12.2, 3.6), (10.4, 9.8), (5.2, 13.2), (0, 14.2)]), (13, [(0, -8.6), (5, -8.6), (8, -9), (9.8, -7), (10.8, -3), (10.4, 2.4), (9.2, 8.4), (4.6, 11.2), (0, 12)]),
  (20, [(0, -8), (4.6, -8), (6.8, -8.8), (8.2, -7), (8.6, -4), (7.8, 0), (6.4, 4.4), (3.4, 6.4), (0, 7)]), (27, [(0, -7.6), (4, -7.6), (6.2, -8.8), (7.6, -7.2), (8.0, -4.2), (7.6, -.6), (6.0, 2.4), (3.4, 3.8), (0, 3.0)]),
  (32, [(0, -7.8), (3, -7.8), (4.6, -9), (5.6, -7.4), (5.8, -4.8), (5.2, -1.8), (4, .4), (2.2, 1.4), (0, .8)]), (34.4, [(0, -8), (1.4, -8), (2.2, -8.8), (3, -7.6), (3.2, -5.8), (2.8, -3.8), (2, -2.2), (1, -1.6), (0, -1.9)])]
HATCH_J = [(-3, [(0, -15.4), (4, -15), (7.4, -13), (9, -10.6), (8, -9.6), (4, -9.8), (0, -9.8)]), (8, [(0, -16), (4.4, -15.6), (8.2, -13.4), (9.6, -10.4), (8.4, -9.0), (5, -9.8), (0, -9.8)]), (20, [(0, -14.4), (3.4, -14), (6.4, -12.4), (7.6, -10), (6.6, -8.9), (4, -9.6), (0, -9.6)]), (29, [(0, -13), (2.6, -12.7), (5, -11.4), (5.8, -9.8), (5, -9), (3, -9.5), (0, -9.5)]), (33.4, [(0, -11.6), (1.2, -11.4), (2.4, -10.6), (2.8, -9.8), (2.3, -9.4), (1.4, -9.6), (0, -9.6)])]
def hatch():
    B = Beast(); f = lambda d=0, m='A': flow(HATCH, m, 24, d); pr = lambda P, m='dark', a=4: prism(P, a, 40, m, 'x'); eye = [(18.6, -.6), (16.6, 4.4), (12.4, 7.4), (7.4, 7.4), (4.4, 3.8), (4.8, -.8), (8.4, -3.4), (14, -3.4)]; big = f(.7)
    core = f(-.5, 'S'); cut(core, *two(pr(inset(ccw(rp(eye, 1.6, 3)), -.3)))); B.add('head', core)
    B.add('head', pcut(big, [(-8, -17), (-9.6, -4), (-9.4, 8), (-6.4, 15.6), (-2.6, 21), (0, 23), (2.6, 21), (6.4, 15.6), (9.4, 8), (9.6, -4), (8, -17)], 5.2, 40, 'z', 'A', .55, 1))
    B.add('head', *sympl(big, [(-17, -8), (-17, 3), (-6, 5.4), (2.6, 4.2), (3.2, -1.6), (8, -5.0), (15, -5.0), (20.4, -1.4), (25, -2.6), (25, -12), (-6, -12)], 3, 40, 'x', 'A', .5, .6))
    # 눈꺼풀 고리 · 눈 · 콧등
    ring_ = f(1.0); R_ = isect(ring_, pr(inset(ccw(rp(eye, 1.6, 3)), -1.5), 'R', 5)); cut(R_, pr(inset(ccw(rp(eye, 1.6, 3)), -.1), 'R', 3)); setmat(R_, 'R'); B.add('head', *two(R_))
    e = isect(flow(HATCH, 'x', 24, .15), pr(rp(eye, 1.6, 3), 'x', 5)); cut(e, prism(rp([(11.0, -3.2), (12.6, -1), (12.8, 2), (12.2, 5), (11.2, 7), (10.2, 5), (9.8, 2), (10, -1)], .4, 2), 4, 40, 'x', 'x')); [B.glow('head', o, 'eye', 'glow_eye') for o in two(e)]
    lid = ribbon([(6.2, 19.6, 3.4), (9.0, 14.5, 7.6), (11.0, 8, 9.6), (11.8, 1.5, 8.8), (11.6, -4, 9.8)], [(-1.6, -.9), (1.4, -1.3), (2.0, -.6), (.6, 1.3), (-1.4, .9)], [.55, 1.05, 1.1, .85, .1], 'A', 4); B.add('head', *two(lid))
    B.add('head', blade([(-13, 9), (-13, 11), (-4, 14.6), (6, 15.6), (16, 12), (24, 6.4), (29, 4.6), (30, 1.6), (22, 3), (10, 9)], 1.5, 'R', k=.5)); [B.glow('head', o) for o in two(isect(flow(HATCH, 'x', 24, .1), pr(rp([(28.6, -1.4), (30.4, .2), (31.8, -1.8), (30.4, -2.8)], .4, 2), 'x', 2)))]
    for k in (1, -1): o, g = horn([(k * 5.2, -1, 11.4), (k * 7.4, -8, 16.2), (k * 9.6, -15, 18.0), (k * 11.6, -22, 21.0)], 2.7, .50, 4, 4, seg=8); B.add('head', *o); B.glow('head', g)
    fr = frill([(9.6, -5, 4), (10.2, -7, -1.4), (8.6, -6.4, -6.4)], [(17.4, -20, 7.6), (18.6, -19.4, -2.6), (13.4, -16.6, -11.4)], 1.25, t=.3, ridges=3); B.add('head', *[q for o in fr for q in two(o)])
    for y, z, h, l in ((-3, 13.4, 3.4, 6), (-11, 11.4, 4.4, 7)): B.add('head', blade([(y + l * .5, z - 1.4), (y - l * .1, z + h * .5), (y - l * .9, z + h), (y - l * .5, z + h * .1), (y - l * .5, z - 1.4)], 1.1, 'A'))
    jc = flow(HATCH_J, 'S', 16, -.3); B.add('jaw', jc); B.add('jaw', *sympl(flow(HATCH_J, 'A', 16, .5), [(0, -18), (0, -10.4), (12, -8.4), (30, -8.6), (35, -9), (35, -11.4), (24, -12.8), (10, -16), (8, -18)], 2.2, 40, 'x', 'A', .45, .6)); B.add('jaw', tooth((0, 30, -12.2), (0, -.4, -1), 1.5, 5, (0, -2, 0), 'K'))
    fangs(B, 'head', (rail_([12, 22, 31], [8.2, 6.6, 4.2], [-8.2, -8.0, -8.4]), [(14, 1.6, .7), (18, 2.0, .75), (22.4, 2.0, .75), (28.2, 4.4, 1.1)]), False, -.5, .1); fangs(B, 'jaw', (rail_([8, 20, 29], [7.8, 6, 4.4], [-9.6, -9.4, -9.6]), [(16, 1.7, .65), (20.2, 1.9, .7), (25.2, 2.6, .85)]), True, -.4, .1)
    B.glow('head', prism([(-3.4, 0), (3.4, 0), (2.6, 24), (-2.6, 24)], -9.75, -9.45, 'x', 'z')); B.glow('jaw', prism([(-3.4, 2), (3.4, 2), (2.4, 24), (-2.4, 24)], -9.85, -9.55, 'x', 'z'))
    return B
def limb(pts, r, toes, L=6, mat='A', cat='body', bone='root', tr=None, spike=True):
    """다리 하나: 마디진 장갑 + 발톱. toes = [(발톱 뿌리 옮김, 방향, 휘는 쪽)]"""
    P = catmull(pts, 4); n = len(P); sc = np.interp(np.linspace(0, 1, n), [0, .25, .48, .6, .85, 1], [1.25, 1.1, .85, .95, .62, .86]) * r; o = [sweep(P, [(1, 0), (.55, .85), (-.55, .85), (-1, 0), (-.55, -.85), (.55, -.85)], mat, 'limb', sc=list(sc))]; e = np.array(pts[len(pts) // 2]); h = np.array(pts[-1])
    if spike: b, c = np.array(pts[0], float), np.array(pts[-1], float); d = e - (b + c) / 2; d = d / np.linalg.norm(d); o.append(tooth(tuple(e + d * r * .4), tuple(d), r * .5, r * 2.0, (0, -r * .6, 0), 'K'))
    for off_, d, bd in toes: o.append(tooth(tuple(h + np.array(off_)), d, tr or r * .42, L, bd, 'H'))
    add(o, bone=bone, cat=cat)

# ── 뿔난 용 (템페스트): 넓은 머리, 황소 뿔. 총열 덮개를 통째로 물고 있음 ─────────────
TUSK = [(-10, [(0, -24), (18, -24), (25, -22), (28, -14), (29, -2), (28, 10), (23, 24), (12, 31), (0, 32)]), (10, [(0, -25), (19, -25), (27, -23), (31, -14), (32.5, -2), (31.5, 11), (26, 27), (13, 35), (0, 36.5)]),
  (28, [(0, -23), (19, -23), (27.5, -21), (31.5, -12), (33, 0), (31.5, 12), (26.5, 28), (13.5, 35.5), (0, 37)]), (46, [(0, -21.5), (19, -21.5), (26.8, -20.5), (30, -12), (30.4, -1), (28, 9), (24.8, 23), (12.5, 32), (0, 34)]),
  (60, [(0, -21), (19, -21), (26, -20.5), (28.6, -13), (28.4, -3), (26.4, 7), (22.5, 18), (11.5, 28), (0, 30.5)]), (74, [(0, -21.5), (19, -21.5), (26, -21.5), (28.4, -13.5), (28, -3), (26, 7), (22, 18.5), (11, 27.5), (0, 29)]),
  (86, [(0, -23), (19, -23), (26.2, -23.4), (28.8, -15), (28.8, -4), (27, 7.6), (22.8, 20), (11.6, 29), (0, 28)]), (94, [(0, -24), (18.8, -24), (25.2, -25), (27.6, -17), (27.6, -6), (25.8, 6), (21.6, 18), (11.4, 27), (0, 26)]),
  (101, [(0, -23.4), (18.4, -23.4), (22.8, -24), (24.4, -17), (24.2, -7), (22.8, 4), (18.8, 15), (10.4, 24.2), (0, 23.8)])]
TUSK_J = [(4, [(0, -47), (16, -46), (25.4, -40), (30, -31), (29, -24.8), (19, -24.8), (0, -24.8)]), (26, [(0, -48), (16, -47), (26, -40), (30, -30), (29, -23.8), (19, -23.8), (0, -23.8)]), (50, [(0, -47.4), (16, -46.4), (25, -39.8), (28, -30.4), (27, -22.8), (19, -23.4), (0, -23.4)]),
  (74, [(0, -46.8), (15.5, -45.8), (24.2, -39.2), (27, -31), (26, -23.8), (19, -24), (0, -24)]), (90, [(0, -46.4), (14.5, -45.4), (23, -39.4), (25.8, -32.4), (24.8, -26), (18.8, -26), (0, -26)]), (98, [(0, -44), (11, -43.4), (19.4, -38.4), (22.8, -33), (22, -27.6), (17, -27.6), (0, -27.6)])]
def tusker():
    B = Beast(); f = lambda d=0, m='A': flow(TUSK, m, 30, d); pr = lambda P, m='dark', a=6: prism(P, a, 60, m, 'x')
    ch = lambda r=0: prism(octo(20.7 + r, -39.2 - r, 22.7 + r, .56, 13.4, .56, 13), -60, 150, 'dark', 'y'); eye = [(61, 1.6), (54.5, 7.6), (46.5, 11.6), (37.5, 13.6), (35.4, 10.2), (40, 5.0), (47, 1.8), (54, .2)]; nos = rp([(88.4, 13), (94.6, 15.4), (99, 10.6), (93.6, 8.0)], 1.2, 2)
    core = f(-1.1, 'B'); cut(core, ch(), *two(pr(inset(ccw(eye), -.6)))); B.add('head', core); big, mid = f(1.0), f(.5)
    # 이마 방패 · 콧등 · 뺨 · 입술 · 코 덮개
    B.add('head', pcut(big, [(-15, -14), (-19, 8), (-21, 28), (-18.5, 44), (-9, 58), (0, 63), (9, 58), (18.5, 44), (21, 28), (19, 8), (15, -14)], 14, 60, 'z', 'A', 1.0, 2, minus=[ch(.3)]))
    B.add('head', *[pcut(mid, [(k * a, y) for a, y in ((2.8, 64), (8.0, 60.6), (17.4, 48), (16.4, 70), (14.6, 84), (2.8, 87))], 10, 60, 'z', 'S', .7, 1, minus=[ch(.3)]) for k in (1, -1)]); B.add('head', blade([(-12, 31), (-12, 35), (12, 39.6), (30, 39.8), (48, 36), (66, 31.6), (82, 30.8), (82, 27.4), (60, 28.6), (30, 33)], 2.6, 'R', k=.5))
    B.add('head', *sympl(big, [(-12, -20), (-12, 8), (8, 13), (26, 13.4), (31, 8.6), (37.6, 2.2), (47, -1.6), (57.5, -2.6), (54, -11), (40, -14.6), (18, -20)], 14, 60, 'x', 'A', 1.0, 1.6, minus=lambda: [ch(.3)])); B.add('head', *sympl(f(.7), [(56.6, -.8), (64, 2.0), (76, 3.4), (87, 3.8), (87, -26), (60, -24), (24, -25), (24, -21.6), (42, -16.4), (56.6, -13)], 14, 60, 'x', 'S', .8, 1, minus=lambda: [ch(.3)]))
    B.add('head', pcut(f(1.0), [(83, 34), (86.6, 22), (83.8, 8), (88.8, 2.6), (88.8, -30), (112, -30), (112, 34)], -50, 50, 'x', 'A', .9, 1, minus=[ch(.3), *two(pr(nos, 'dark', 4))])); n_ = isect(flow(TUSK, 'x', 30, -.7), pr(inset(ccw(nos), .5), 'x', 4)); [B.glow('head', o) for o in two(n_)]
    e = isect(flow(TUSK, 'x', 30, -.55), pr(inset(ccw(eye), .3), 'x', 8)); cut(e, prism([(46.4, -4), (48.6, -4), (48.2, 5), (47.2, 16), (45.8, 16), (45.6, 5)], 5, 60, 'x', 'x')); [B.glow('head', o, 'eye', 'glow_eye') for o in two(e)]
    br = ribbon([(13.0, 67, 24.0), (22.4, 58, 18.0), (28.6, 48, 16.6), (31.8, 36, 18.2), (34.4, 22, 23.0), (37.0, 6, 29.0)], [(-4.2, -1.9), (2.8, -3.4), (4.8, -1.9), (3.8, .8), (.2, 2.9), (-4, 1.9)], [.40, .95, 1.15, 1.10, .8, .12], 'A'); B.add('head', *two(br))
    # 황소 뿔 (조준선 아래에 머묾) · 코뿔 · 뺨 가시
    for k in (1, -1):
        o, g = horn([(k * x, y, z) for x, y, z in ((21, 7, 22), (36, -3, 29), (51, 0, 33.5), (61.5, 16, 34.5), (62.5, 38, 34), (56, 60, 37))], 10.4, .60, 10, 5, seg=12, flat=.9); B.add('head', *o); B.glow('head', g)
        for y, x, z, L in ((2, 31.5, -8, 24), (-3, 30.5, -17, 19)): B.add('head', tooth((k * x, y, z), (k * .62, -.78, -.06), 3.6, L, (k * -3, -3, 0), 'K', 8))
    B.add('head', tooth((0, 86, 27), (0, .10, 1), 4.6, 12, (0, 4.5, 0), 'K', 10))
    for y, z, h, l in ((26, 37, 5, 12), (10, 36, 6.5, 15), (-6, 32.6, 7.5, 16)): B.add('head', blade([(y + l * .5, z - 2.4), (y - l * .1, z + h * .42), (y - l * .9, z + h), (y - l * .55, z + h * .1), (y - l * .5, z - 2.4)], 2.4, 'A'))
    # 턱: 옆 난간 둘 + 앞쪽 받침 (원통 탄창 위로 열리게 뒤는 비움)
    jf = lambda d=0, m='A': flow(TUSK_J, m, 24, d); bk = lambda: box(-22.6, 22.6, -20, 53, -70, -10, 'dark'); jc = jf(-.8, 'B'); cut(jc, ch(), bk()); B.add('jaw', jc); jp = pcut(jf(.6), [(2, -50), (2, -27), (24, -25.4), (50, -25), (74, -26), (99, -29.6), (99, -50)], -60, 60, 'x', 'A', .9, 1, minus=[ch(.3), bk()]); B.add('jaw', jp)
    for k in (1, -1): B.add('head', xf(lathe([(27, 8.6), (32.4, 8.6), (33.6, 7.4), (33.6, 5.0), (32.4, 4.6), (32.4, .02)], 'R', (6, -20), 'x', 26, caps=False), MIR if k < 0 else Matrix.Identity(4))); weld(B.P['head'][-1])
    for y, z, L in ((64, -46.6, 8), (80, -46.4, 9), (94, -44.4, 12)): B.add('jaw', blade([(y - 7, z + 4), (y + 7, z + 4), (y + 3, z - .8), (y - 6 - L * .5, z - L * .6), (y - 5.5, z + .6)], 2.6, 'K'))
    fangs(B, 'head', (rail_([30, 60, 86, 97], [27.8, 26.9, 27.0, 23.2], [-19.6, -18.8, -21, -21.6]), [(32, 5, 1.6), (40, 6.6, 1.8), (48, 5.6, 1.7), (56, 6.8, 1.8), (64, 7.6, 1.9), (72, 6.6, 1.8), (80, 9, 2.1), (89, 15, 2.8), (97, 9, 2.0)]), False, -1.6, .02)
    fangs(B, 'jaw', (rail_([26, 50, 74, 90], [24.4, 23.8, 23.4, 22.0], [-25, -24, -25, -27]), [(36, 5, 1.5), (44, 6, 1.6), (52, 5.4, 1.5), (60, 6.4, 1.6), (68, 6.8, 1.7), (76, 7.4, 1.8), (84.5, 11, 2.3)]), True, -1.2, .05)
    for k in (1, -1):
        a, b = sorted((k * 20.75, k * 21.1)); B.glow('head', prism([(24, -19), (90, -21), (90, -14), (24, -13)], a, b, 'x', 'x')); B.glow('jaw', prism([(56, -36), (88, -36), (88, -29), (56, -27)], a, b, 'x', 'x'))
    return B

# ── 동양 용 (레일): 긴 몸이 총열을 감고 올라감. 사슴뿔 · 수염 · 갈기 ───────────────
def curve(pts, axis=lambda p: Vector((0, p[1], 0)), n=8):
    """길이로 매개화한 곡선. 돌려줌 (C(s) → 자리·옆·바깥, 전체 길이). 바깥 = 축에서 멀어지는 쪽"""
    P = np.array(catmull(pts, n), float); keep = np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-4]; P = P[keep]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; f = CubicSpline(s, P); df = f.derivative()
    def C(t):
        t_ = min(max(t, 0), s[-1]); d = Vector(df(t_)).normalized(); p = Vector(f(t_)) + d * (t - t_); q = Vector(f(t_)); o = q - Vector(axis(q)); o = o - d * o.dot(d); o.normalize(); return p, d.cross(o).normalized(), o
    return C, float(s[-1])
def warp(o, C):
    """(x 옆, y 길이, z 바깥) 으로 만든 곧은 조각을 곡선에 감음"""
    for v in o.data.vertices: p, a, b = C(v.co.y); v.co = p + a * v.co.x + b * v.co.z
    o.data.update(); return o
LONG = [(-12, [(0, -7), (3.5, -7), (5.5, -6), (7, -4), (8, 0), (7.5, 4), (6, 7.5), (3, 9.5), (0, 10)]), (-3, [(0, -6), (4, -6), (7, -5.5), (9, -3.5), (10.5, 0), (10, 4.5), (8, 9), (4, 11.5), (0, 12)]), (6, [(0, -4), (4.5, -4), (8, -4.2), (10, -2.5), (11.2, 1), (10.6, 5), (8.8, 10), (4.4, 12.5), (0, 13)]),
  (14, [(0, -3), (4.2, -3), (7.2, -3.6), (8.8, -2), (9.4, 1), (8.6, 4), (7.8, 9), (4, 11), (0, 11.6)]), (22, [(0, -2.6), (4, -2.6), (6.2, -3.6), (7.4, -2), (7.8, .6), (7, 3.2), (5.8, 6), (3, 7.4), (0, 7.8)]), (32, [(0, -2.6), (3.8, -2.6), (6, -3.8), (7.2, -2.2), (7.6, .4), (7, 3), (5.6, 5.4), (2.8, 6.4), (0, 6.4)]),
  (40, [(0, -3), (4, -3), (6.6, -4.4), (8, -2.6), (8.6, .4), (8.2, 3.6), (6.8, 6.8), (3.6, 8.2), (0, 7)]), (46, [(0, -3.4), (3.6, -3.4), (5.6, -5), (6.8, -3.2), (7.2, -.4), (6.8, 2.8), (5.4, 5.6), (3, 6.6), (0, 5.4)]), (49.5, [(0, -3.6), (1.6, -3.6), (2.6, -4.6), (3.4, -3.4), (3.8, -1.6), (3.4, .6), (2.6, 2.4), (1.4, 3), (0, 2.4)])]
LONG_J = [(2, [(0, -11.5), (3.5, -11.2), (6.5, -9.6), (8.4, -7), (7.8, -5), (4.5, -5), (0, -5)]), (14, [(0, -11), (3.4, -10.6), (6.4, -9), (7.8, -6), (6.8, -4), (4, -5), (0, -5)]), (28, [(0, -9.8), (2.8, -9.4), (5.4, -8), (6.6, -5.6), (5.6, -3.8), (3.4, -4.8), (0, -4.8)]),
  (40, [(0, -9.6), (2.6, -9.2), (5, -7.8), (6, -5.8), (5.2, -4.4), (3.2, -5), (0, -5)]), (46, [(0, -8.2), (1.4, -8), (2.6, -7), (3.2, -5.8), (2.6, -5), (1.6, -5.2), (0, -5.2)])]
def longd():
    B = Beast(); f = lambda d=0, m='A': flow(LONG, m, 26, d); pr = lambda P, m='dark', a=2.5: prism(P, a, 40, m, 'x'); eye = [(19.2, 3.0), (16.4, 6.2), (12.4, 7.8), (8.6, 7.6), (8.2, 5.4), (11.4, 3.2), (15.4, 2.4)]; nos = rp([(42.2, 3.4), (45, 5), (47.4, 2.8), (45, 1.4)], .5, 2)
    core = f(-.5, 'B'); cut(core, *two(pr(inset(ccw(eye), -.3)))); B.add('head', core); big = f(.6)
    B.add('head', pcut(big, [(-7, -14), (-8, 2), (-7, 14), (-3, 21), (0, 23.4), (3, 21), (7, 14), (8, 2), (7, -14)], 3, 40, 'z', 'A', .5, 1)); B.add('head', *[pcut(f(.3), [(k * a, y) for a, y in ((1.3, 24), (3.4, 21.8), (6.2, 17), (5.6, 30), (5.0, 37), (1.3, 38.6))], 2, 40, 'z', 'S', .35, .5) for k in (1, -1)])
    B.add('head', *sympl(big, [(-14, -8), (-14, 5), (-2, 6.8), (6.4, 5.0), (9.4, 2.0), (15, .8), (18, 1.2), (15, -2.2), (4, -5), (-6, -8)], 2.5, 40, 'x', 'A', .45, .6)); B.add('head', *sympl(f(.4), [(16.4, .4), (20.6, 2.6), (30, 2.8), (39, 2.6), (39, -5.4), (26, -4.4), (17.6, -4.4)], 2, 40, 'x', 'A', .4, .4))
    B.add('head', pcut(f(.6), [(38, 12), (40.4, 6), (38.6, 2.6), (41, 1.2), (41, -6), (54, -6), (54, 12)], -20, 20, 'x', 'S', .4, .5, minus=[*two(pr(nos, 'dark', 2))])); n_ = isect(flow(LONG, 'x', 26, -.3), pr(inset(ccw(nos), .15), 'x', 2)); [B.glow('head', o) for o in two(n_)]
    e = isect(flow(LONG, 'x', 26, -.15), pr(inset(ccw(eye), .12), 'x', 3)); cut(e, prism([(12.7, -2), (13.7, -2), (13.5, 4), (13.1, 10), (12.4, 10), (12.3, 4)], 2, 40, 'x', 'x')); [B.glow('head', o, 'eye', 'glow_eye') for o in two(e)]
    for k in (1, -1): B.add('head', ribbon([(k * x, y, z) for x, y, z in ((8.4, 40.4, 3.6), (8.0, 43.6, 6.0), (6.4, 46.8, 6.0), (4.6, 49.0, 3.4))], [(-1.0, -.6), (1.0, -.6), (.9, .5), (-.9, .5)], [.4, 1.1, 1.0, .3], 'R', 4))
    # 불꽃 눈썹 · 콧등 핏줄 · 갈기
    B.add('head', *two(ribbon([(4.4, 21.5, 7.8), (7.6, 17, 8.8), (9.8, 11, 9.8), (11.2, 4, 12.0), (12.6, -4, 15.6), (13.4, -10, 19.6)], [(-1.6, -.8), (1.3, -1.3), (1.9, -.6), (1.4, .4), (0, 1.2), (-1.6, .8)], [.5, .95, 1.05, .95, .7, .1], 'R', 4))); B.add('head', blade([(-10, 9.6), (-10, 11.6), (0, 13.8), (10, 13.6), (20, 9.2), (30, 7.4), (38, 7.8), (38, 6), (24, 6.2), (8, 11)], 1.2, 'R', k=.5))
    rnd = [(ring, i) for ring in range(2) for i in range(9 - ring)]
    for ring, i in rnd:
        n = 9 - ring; a = (-62 + 304 * i / (n - 1)) * D2R; ca, sa = math.cos(a), math.sin(a); r = 8.0 - ring * 1.2; L = (17 - ring * 3) * (1.18 if sa > .4 else .92); B.add('head', tooth((ca * r, -7 - ring * 6, sa * r + 1.5), (ca * .62, -1, sa * .62), 2.0, L, (-ca * 4.5, -1.5, -sa * 4.5), 'W' if (i + ring) % 3 else 'R', 5))
    # 사슴뿔: 뒤로 눕고 가지 둘
    for k in (1, -1):
        o, g = horn([(k * x, y, z) for x, y, z in ((4.6, 1, 11), (6.6, -9, 16.4), (9.4, -21, 19.6), (11.0, -34, 20.8), (9.6, -46, 23.4))], 2.2, .64, 7, 4, seg=8, p=.8); B.add('head', *o); B.glow('head', g)
        for a, b, c, L in (((6.3, -7.4, 15.6), (.62, .62, .74), (0, 4, 1), 10), ((9.6, -22, 19.6), (.80, .28, .72), (0, 4, 0), 12), ((10.6, -32, 20.6), (.85, -.35, .5), (0, -2, 2), 9)): B.add('head', tooth((k * a[0], a[1], a[2]), (k * b[0], b[1], b[2]), 1.35, L, c, 'H', 6))
        # 긴 수염
        w = catmull([(k * x, y, z) for x, y, z in ((7.2, 41, .4), (11.6, 45.4, 1.6), (16.4, 41, 4.4), (18.4, 29, 6.4), (18.6, 14, 4.6), (21.2, 0, 6.6), (25.4, -12, 11.4))], 4); B.add('head', sweep(w, circ(0, 0, 1, 5), 'R', 'whisker', sc=list(np.linspace(.95, .16, len(w)))))
    jc = flow(LONG_J, 'B', 18, -.3); B.add('jaw', jc); B.add('jaw', *sympl(flow(LONG_J, 'A', 18, .35), [(1, -13), (1, -5.6), (14, -3.4), (28, -3.2), (47.5, -4.6), (47.5, -8.4), (40, -9.0), (22, -10.4), (12, -12)], 1.6, 40, 'x', 'A', .4, .5))
    for i, (x, y, L) in enumerate(((0, 40, 15), (2.4, 35, 12), (-2.4, 35, 12), (3.6, 28, 9), (-3.6, 28, 9))): B.add('jaw', tooth((x, y, -8.0), (x * .06, -.62, -1), 1.5, L, (0, -5, 0), 'W' if i else 'R', 5))
    fangs(B, 'head', (rail_([14, 24, 36, 46], [6.9, 6.0, 6.2, 4.8], [-3.2, -3.2, -3.6, -4.2]), [(18, 1.6, .55), (22, 2.0, .6), (26, 1.8, .6), (30, 2.0, .6), (34, 2.4, .65), (40.6, 5.6, 1.05), (45.6, 3.0, .75)]), False, -.7, .1); fangs(B, 'jaw', (rail_([10, 28, 44], [6.4, 5.4, 3.6], [-4.6, -4.4, -5.2]), [(20, 1.8, .55), (25, 2.0, .6), (30, 2.0, .6), (37.4, 4.6, .95), (42.6, 2.4, .65)]), True, -.5, .1)
    B.glow('head', prism([(-3.4, 6), (3.4, 6), (2.8, 40), (-2.8, 40)], -4.3, -3.4, 'x', 'z')); B.glow('jaw', prism([(-3.4, 6), (3.4, 6), (2.4, 38), (-2.4, 38)], -5.2, -4.75, 'x', 'z'))
    return B
