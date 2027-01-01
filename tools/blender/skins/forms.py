# 스킨 전용 총: 스킨마다 총 전체의 모양이 다름. 여기에는 총 18종의 자리표(손·조준선·탄창·총구가 닿아야 하는 곳)와 공용 조형, 내보내기가 있고, 모양은 themes_*.py 에 있음
# python3 forms.py <출력 폴더> <스킨>_<총> …    → <출력>/<스킨>_<총>.raw.glb (forms.mjs 가 압축해서 게임에 넣음)
# 텍스처 없이 꼭짓점 색에 R 그늘 · G 모서리 · B 재질 번호 · A 조각마다 다른 값을 담고, 게임의 스킨 셰이더(skinfx.js)가 재질을 그림
import os, sys, pickle, struct, importlib
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from drg import *
import kit, kits as K
from kits import crystal, brill, star, rock, pumpkin, blossom, capsule
MID = {'a': 0, 'f': 1, 't': 2, 'b': 3, 'c': 4, 'g': 5, 'h': 6, 'r': 7, 'x': 8, 's': 9, 'k': 10, 'w': 11, 'l': 12}  # 무늬 장갑 · 뼈대 · 테두리 · 색 둘 · 빛 둘 · 고무 · 수정 · 강철 · 어두운 속 · 상아 · 렌즈
BASEM = {'cer': 'a', 'cer2': 'a', 'steel': 's', 'dark': 'k', 'grip': 'r', 'rub': 'r', 'acc': 't', 'brass': 't', 'copper': 't', 'glass': 'l', 'x': 'g'}

class Slot:
    def __init__(s, **k): s.__dict__.update(k)
    def __getattr__(s, n):
        if n.startswith('__'): raise AttributeError(n)
        return None
# rc 몸통 · fg 앞덮개 (y0, y1, 아래 z, 위 z, 반폭) · hand 왼손이 쥐는 가운데 y · bar 총열 (y0, y1, 반지름) · muz 총구 (y0, y1, 반지름, 역할) · stk 개머리판 (뒤 y, 앞 y, 아래 z, 위 z, 반폭, 목 z)
# rail 윗면 z · iron 가늠자 선 (뒤 y, 앞 y, z) · holo 조준창 (y, z, 반폭, 반높이) · scope (y0, y1, z, R) · opt 파츠 조준경 자리 y · port 탄피 구멍 · well 탄창집 (y0, y1, z)
GUNS = {
  'titan': Slot(kind='long', w=13, Z=62.6, rc=(-78, 193, 29, 92, 19.4), fg=(196, 436, 35, 92, 19.6), hand=282, bar=(438, 533, 8.2), muz=(533.6, 594, 12.4, 'muz'), stk=(-262, -78.6, -29, 90, 15.4, 40), rail=96, iron=(-44, 404, 122), opt=35, port=(10, 72, 59, 78), well=(98, 178, -1.6)),
  'nightfall': Slot(kind='long', w=12, Z=62, rc=(-78, 190, 28, 93, 19), fg=(194, 402, 30, 93, 19), hand=252, bar=(401, 441, 8.6), muz=(441, 606, 17.4, 'sup'), stk=(-250, -78, -8, 90, 14.8, 44), rail=97, holo=(4, 119, 16, 12.5), opt=-5, port=(10, 74, 55, 70), well=(104, 184, .4)),
  'hail': Slot(kind='long', w=10, Z=74.2, rc=(-28, 237, 33, 109, 20.8), fg=(241, 492, 42, 109, 21), hand=342, bar=(494, 557, 8), muz=(557.2, 607, 11.4, 'muz'), stk=(-326, -28.6, -30, 105, 16, 46), rail=112, iron=(14, 470, 147), high=True, opt=81, port=(78, 146, 68, 94), well=(82, 166, 9)),
  'sentinel': Slot(kind='long', w=11, Z=62, rc=(-78, 190, 27, 93, 19.5), fg=(194, 438, 32, 91, 18.8), hand=262, bar=(439, 602, 8.4), muz=(602.4, 650, 11.6, 'muz'), stk=(-275, -78.6, -28, 85, 15, 40), rail=97, scope=(-46, 146, 120, 20, (12, 78)), opt=50, port=(10, 74, 60, 78), well=(100, 176, -.5)),
  'falcon': Slot(kind='long', w=14, Z=62, rc=(-78, 172, 27, 93, 19.4), fg=(176, 438, 34, 88, 17), hand=282, bar=(439, 668, 7.4), muz=(668.3, 700, 10.2, 'muz'), stk=(-275, -78.6, -31, 85, 14.6, 42), rail=96, scope=(-50, 152, 120, 19.6, (8, 76)), opt=51, bolt=True, well=(100, 170, -.5)),
  'rail': Slot(kind='long', w=15, Z=64, big=1.2, rc=(-78, 194, 27, 94, 20.8), fg=(198, 498, 32, 94, 21), hand=302, bar=(500, 790, 11.6), muz=(790.4, 867, 19, 'muz'), stk=(-281, -78.6, -34, 86, 16.4, 40), rail=97, scope=(-60, 176, 132, 25, (10, 96)), opt=58, bolt=True, well=(94, 176, -3), bipod=(456, 636, 30, 11)),
  'storm': Slot(kind='long', w=16, Z=64, big=1.15, rc=(-88, 198, 28, 80, 22.8), cover=(-33, 197, 81, 107.6, 22.2), fg=(202, 488, 33, 90, 19.4), vg=(365, -40, 35, 13, 28), bar=(490, 590, 9.4), muz=(590.3, 636, 13, 'muz'), stk=(-267, -88.6, -25, 96, 17, 42), rail=111, iron=(2, 462, 122), opt=67, port=(60, 150, 59, 74), bipod=(456, 652, 26, 12), belt=(103, 205, -88, 29, 26)),
  'blitz': Slot(kind='long', w=17, Z=65.9, big=1.25, rc=(-98, 240, 29, 106, 26.6), fg=(243, 505, 41, 91, 25), vg=(386, -46, 38, 14, 30), bar=(503, 622, 11.4), muz=(622.4, 664, 17, 'muz'), stk=(-277, -98.6, -21, 101, 19, 42), rail=110, holo=(-7, 129, 17, 13), opt=-15, port=(40, 140, 64, 84), handle=(92, 230, 104, 126), drum=(142, -42, 69, 31)),
  'tempest': Slot(kind='long', w=9, Z=62, rc=(-78, 192, 28, 95, 20.2), fg=(196, 384, 34, 94, 20.2), vg=(285, -38, 36, 12.4, 26), muz=(380, 420, 14.4, 'muz'), stk=(-240, -78.6, -33, 91, 16, 40), rail=98, holo=(12, 117, 16.4, 12.5), opt=5, port=(28, 100, 61, 80), drum=(134, -28, 56, 22)),
  'hammer': Slot(kind='long', w=8, Z=69.8, rc=(-30, 145, 28, 86, 18.2), pump=(206, 378, 24.6, 63, 20.2), tube=(143, 524, 9.6, 43), bar=(143, 574, 10.4), stk=(-251, -30.6, -44, 82, 15, 38), rail=90, iron=(2, 548, 118), opt=43, port=(28, 98, 58, 76)),
  'wasp': Slot(kind='long', w=6, Z=58.1, small=.86, rc=(-68, 207, 30, 90, 17), vg=(136, -54, 32, 12.6, 27), bar=(204, 256, 7.2), muz=(256.2, 284, 9.8, 'muz'), stk=(-199, -66, 5, 84, 13.6, 44), rail=93, iron=(-34, 142, 106.5), opt=46, port=(24, 74, 62, 77), gripmag=138),
  'mist': Slot(kind='long', w=7, Z=60.1, small=.92, rc=(-78, 140, 28.4, 91, 17.2), muz=(147, 336, 21.4, 'sup'), stk=(-247, -76, -4, 88, 14.4, 40), rail=94, holo=(32, 113, 15.4, 12), opt=25, well=(98, 152, 8), port=(62, 106, 52, 74)),
  'hx9': Slot(kind='pistol', w=1, Z=63, sl=(-36, 177, 48, 78.2, 12.5), fr=177, sights=(-20, 160, 83.4), muz=None, gripmag=99),
  'swarm': Slot(kind='pistol', w=3, Z=63, sl=(-36, 196, 48, 78.2, 12.5), fr=196, sights=(-20, 182, 83.4), muz=(197.6, 235, 12.6, 'muz'), gripmag=152),
  'whisper': Slot(kind='pistol', w=4, Z=62, sl=(-36, 162, 47.6, 76.2, 11.7), fr=155, sights=(-20, 148, 81.5), muz=(157, 317, 15.2, 'sup'), gripmag=99),
  'punk': Slot(kind='punk', w=2, Z=59.1, X0=8.6),
  'highnoon': Slot(kind='revolver', w=5, Z=60, bar=(94, 236, 8.5)),
  'razor': Slot(kind='knife', w=0),
}
for k_, s_ in GUNS.items(): s_.id = k_; s_.k = s_.big or s_.small or (.72 if s_.kind in ('pistol', 'punk', 'revolver') else 1.0)

# ── 조형 ─────────────────────────────────────────────
def oc(n=8, a=22.5): return [(math.cos((a + 360 * i / n) * D2R), math.sin((a + 360 * i / n) * D2R)) for i in range(n)]
def sup(e=2.8, n=14): f = lambda v: math.copysign(abs(v) ** (2 / e), v); return [(f(math.cos(2 * math.pi * (i + .5) / n)), f(math.sin(2 * math.pi * (i + .5) / n))) for i in range(n)]
DIA = [(0, -1), (1, 0), (0, 1), (-1, 0)]; HEX = [(.55, -1), (1, 0), (.55, 1), (-.55, 1), (-1, 0), (-.55, -1)]; OCT = [(.62, -1), (1, -.6), (1, .6), (.62, 1), (-.62, 1), (-1, .6), (-1, -.6), (-.62, -1)]
EDGE = [(0, -1), (.42, -.42), (1, .30), (1, .82), (.55, 1), (-.55, 1), (-1, .82), (-1, .30), (-.42, -.42)]   # 아래가 날
EDGE2 = [(0, -1), (1, -.30), (1, .30), (0, 1), (-1, .30), (-1, -.30)]                                       # 양날
RIDGE = [(.9, -1), (1, -.7), (1, .1), (.30, 1), (-.30, 1), (-1, .1), (-1, -.7), (-.9, -1)]
_pal = lambda v, n: list(v) if hasattr(v, '__len__') else [v] * n
def limb(P, W, H, mat='a', prof=None, k=5, side=(1, 0, 0), sm=True, name='limb', cap=True, tw=0):
    """굽은 몸: 점 P 를 지나며 옆 반폭 W · 위아래 반높이 H 가 점마다 바뀜. prof 단면 (옆, 위). tw 끝까지 비트는 각도"""
    n = len(P); W, H = _pal(W, n), _pal(H, n); prof = prof or sup(); t0 = np.arange(n); Q = [np.array(q, float) for q in (catmull(P, k) if sm else P)]; T = np.linspace(0, n - 1, len(Q)); fw = PchipInterpolator(t0, W)(T) if n > 2 else np.interp(T, t0, W); fh = PchipInterpolator(t0, H)(T) if n > 2 else np.interp(T, t0, H); R = []; S0 = Vector(side)
    for i, q in enumerate(Q):
        t = Vector(Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]).normalized(); s = S0 - t * S0.dot(t)
        if s.length < 1e-3: s = t.orthogonal()
        s.normalize(); v = s.cross(t); a = tw * D2R * i / (len(Q) - 1); c, d = math.cos(a), math.sin(a); R.append([tuple(Vector(q) + s * (x * c - z * d) * max(fw[i], .02) + v * (x * d + z * c) * max(fh[i], .02)) for x, z in prof])
    return loft(R, mat, name, caps=cap)
def slab(pts, hw, mat='a', ch=1.6, r=1.2, x=0, holes=()):
    """옆에서 본 외곽선 (y, z) → 가운데 두꺼운 판. holes: 뚫을 외곽선들"""
    o = prism(rp(pts, r, 3), x - hw, x + hw, mat, 'x', ch=ch)
    if holes: cut(o, *[prism(rp(h, r, 3), x - hw - 5, x + hw + 5, mat, 'x') for h in holes])
    return o
def pair(pts, x0, x1, mat='a', ch=1.6, r=1.2, ch0=0, holes=()):
    """옆면 양쪽에 붙는 판 (x0 안쪽 · x1 바깥)"""
    o = prism(rp(pts, r, 3), x0, x1, mat, 'x', ch=ch, ch0=ch0)
    if holes: cut(o, *[prism(rp(h, r, 3), x0 - 5, x1 + 5, mat, 'x') for h in holes])
    return [o, xf(dup(o), MIR)]
def mir(*os): return [q for o in flat(os) for q in (o, xf(dup(o), MIR))]
def facets(st, seed=1, n=9, j=.13, mat='x', cap=.5):
    """깎인 돌·얼음 덩어리. st = [(y, x, z, 반폭, 반높이)]"""
    rng = np.random.default_rng(abs(int(seed))); R = []; a0 = np.sort((np.arange(n) + rng.uniform(-.22, .22, n)) * 2 * math.pi / n)
    S_ = list(st); S_ = [(S_[0][0] - cap, *S_[0][1:3], S_[0][3] * .55, S_[0][4] * .55)] + S_ + [(S_[-1][0] + cap, *S_[-1][1:3], S_[-1][3] * .55, S_[-1][4] * .55)] if cap else S_
    for i, (y, x, z, w, h) in enumerate(S_): r = 1 + rng.uniform(-j, j * .6, n); a = a0 + rng.uniform(-.10, .10, n); f = lambda v: math.copysign(abs(v) ** .8, v); R.append([(x + w * r[q] * f(math.cos(a[q])), y + (0 if i in (0, len(S_) - 1) else rng.uniform(-3, 3)), z + h * r[q] * f(math.sin(a[q]))) for q in range(n)])
    o = loft(R, mat, 'facets'); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=b.faces, quad_method='SHORT_EDGE'); b.to_mesh(o.data); b.free(); o.data.update(); return o
def shard(p, d, L, r, mat='x', n=6, tw=0, tip=.6, fl=1.0): o = crystal((0, 0, 0), (0, 0, 1), L, r, mat, n, tw, tip); d = Vector(d).normalized(); return xf(o, Matrix.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((1, fl, 1, 1)))
def volute(c, r0, r1, turns, w, x0, x1, mat='t', a0=0, dirn=1, seg=18, tail=()):
    """소용돌이 장식: 옆면 (y, z) 평면. 바깥 r0 에서 안 r1 까지. tail 이어지는 점들 (y, z)"""
    n = int(turns * seg); P = [(c[0] + (r0 + (r1 - r0) * i / n) * math.cos(a0 * D2R + dirn * 2 * math.pi * i / seg), c[1] + (r0 + (r1 - r0) * i / n) * math.sin(a0 * D2R + dirn * 2 * math.pi * i / seg)) for i in range(n + 1)]
    if tail: P = [tuple(q) for q in catmull([(0, *q) for q in tail] + [(0, *P[0])], 6)[:-1]]; P = [(q[1], q[2]) for q in P] + [(c[0] + (r0 + (r1 - r0) * i / n) * math.cos(a0 * D2R + dirn * 2 * math.pi * i / seg), c[1] + (r0 + (r1 - r0) * i / n) * math.sin(a0 * D2R + dirn * 2 * math.pi * i / seg)) for i in range(n + 1)]
    m = len(P); s = np.interp(np.linspace(0, 1, m), [0, .15, .7, 1], [.45, 1, .8, .55]); o = sweep([((x0 + x1) / 2, *q) for q in P], [(-1, 0), (-.55, .9), (.55, .9), (1, 0), (.55, -.9), (-.55, -.9)], mat, 'volute', up=(1, 0, 0), sc=list(s * w / 2)); xf(o, Matrix.Translation(((x0 + x1) / 2, 0, 0)) @ Matrix.Diagonal((abs(x1 - x0) / w, 1, 1, 1)) @ Matrix.Translation((-(x0 + x1) / 2, 0, 0))); return [o, ball(((x0 + x1) / 2, *P[-1]), w * .75, mat, 12)]
def twist(y0, y1, z, r, n=6, turns=1.0, dep=.22, mat='s', x=0, rf=None, st=None, seg=4):
    """비틀린 골이 있는 관 (꽈배기 총열). rf(u) 굵기 배율"""
    st = st or max(8, int(abs(y1 - y0) / 6)); R = []
    for i in range(st + 1):
        u = i / st; k = r * (rf(u) if rf else 1); R.append([(x + k * (1 - dep * (.5 - .5 * math.cos(2 * math.pi * j / seg))) * math.cos(a), y0 + (y1 - y0) * u, z + k * (1 - dep * (.5 - .5 * math.cos(2 * math.pi * j / seg))) * math.sin(a)) for q in range(n) for j in range(seg) for a in [2 * math.pi * (q + j / seg) / n + turns * 2 * math.pi * u]])
    return loft(R, mat, 'twist')
def ring(y0, y1, z, r0, r1, mat='t', seg=36, x=0, ch=.8): return tubeh(y0, y1, r1, r0, mat, (x, z), 'y', seg, min(ch, abs(y1 - y0) * .3, (r1 - r0) * .4))
def cyl(y0, y1, z, r, mat='f', seg=28, x=0, ch=1.0, r1=None): r1 = r if r1 is None else r1; return lathe([(y0, r - ch), (y0 + ch, r), (y1 - ch, r1), (y1, r1 - ch)], mat, (x, z), 'y', seg)
def around(n, f, z, a0=0, x=0):
    """총열 둘레로 n 개: f(i) 는 z 위쪽(0, y, r)에 놓인 조각"""
    return [xf(o, Matrix.Translation((x, 0, z)) @ Matrix.Rotation((a0 + 360 * i / n) * D2R, 4, 'Y')) for i in range(n) for o in flat([f(i)])]
def frame2(P, t, y0, y1, mat='t', ch=.6):
    """테두리만 있는 창틀: 안쪽 외곽선 P (x, z), 두께 t"""
    P = ccw(P); O = inset(P, -t); n = len(P); f = lambda q, y: [(a, y, b) for a, b in q]; L = [f(inset(O, ch), y0), f(O, y0 + ch), f(O, y1 - ch), f(inset(O, ch), y1), f(inset(P, -ch * .4), y1), f(P, y1 - ch * .4), f(P, y0 + ch * .4), f(inset(P, -ch * .4), y0)]
    V = [v for r in L for v in r]; m = len(L); return mesh(V, [(k * n + i, k * n + (i + 1) % n, ((k + 1) % m) * n + (i + 1) % n, ((k + 1) % m) * n + i) for k in range(m) for i in range(n)], mat, 'frame')
def at2(P, x=0, z=0, s=1): return [(a * s + x, b * s + z) for a, b in P]
def lineL(pts, x, w=1.6, mat='g', h=.7, r=0, sides=(-1, 1)):
    """옆면 위로 흐르는 가는 빛줄기 (꺾은선)"""
    P = rp2(pts, r) if r else pts; P = _dn(P, 14); return [xf(q, Matrix.Diagonal((s, 1, 1, 1))) if s < 0 else q for s in sides for q in [sweep([(x, *p) for p in P], [(-w / 2, -h), (-w / 2 * .6, h), (w / 2 * .6, h), (w / 2, -h)], mat, 'line', up=(1, 0, 0))]]
_dn = lambda P, step: kit._dens(P, step, False)
def bolts(pts, x, r=2.2, mat='s', h=1.2, seg=6): return [q for y, z in pts for q in mir(lathe([(x - 1, r), (x + h * .6, r), (x + h, r * .7)], mat, (y, z), 'x', seg))]
def lensd(y, z, r, d=-1, mat='l', x=0): return lathe([(y - 2 * d * -1 if False else y + d * -.01, r), (y + d * r * .10, r * .7), (y + d * r * .15, .02)][::(1 if d > 0 else -1)], mat, (x, z), 'y', 32)
def chainl(P, r=2.6, t=.8, mat='t', step=None):
    """사슬: 길 P 를 따라 고리"""
    Q = [np.array(q, float) for q in catmull(P, 8)]; L = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(Q, Q[1:])])]; s = step or r * 2.7; n = max(1, int(L[-1] / s)); o = []
    for i in range(n):
        l = (i + .5) * L[-1] / n; p = [np.interp(l, L, [q[k] for q in Q]) for k in range(3)]; p2 = [np.interp(min(L[-1], l + 1), L, [q[k] for q in Q]) for k in range(3)]; d = Vector(np.array(p2) - np.array(p)); d = d.normalized() if d.length > 1e-6 else Vector((0, 1, 0)); T_ = xf(torus((0, 0, 0), r, t, mat, 'x', 12, 5), Matrix.Diagonal((1, 1, 1.5, 1))); o.append(xf(T_, Matrix.Translation(p) @ d.to_track_quat('Z', 'X').to_matrix().to_4x4() @ Matrix.Rotation(math.pi / 2 * (i % 2), 4, 'Z')))
    return o

# ── 원래 총에서 그대로 쓰는 움직이는 부품 (노리쇠·방아쇠·약실 …) ────────────────────────
MOVERS = ('bolt', 'trigger', 'magrel', 'charging', 'dust', 'selector', 'lamp1', 'lamp2', 'lamp3', 'hammer', 'lever', 'case', 'cyl')
def movers(id, out):
    f = f'{out}/mv_{id}.pkl'
    if not os.path.exists(f):
        m = importlib.import_module(id); reset(); accent(m.ACC); m.model(); D = []
        for (b, c), L in GROUPS.items():
            if b in MOVERS: D += [(b, c, [v.co[:] for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons], [BASEM.get(o.data.materials[p.material_index].name.split('.')[0], 'f') for p in o.data.polygons]) for o in L]
        for b, c, n, o, mt in GLOWS:
            if b in MOVERS: D.append((b, c, [v.co[:] for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons], ['g'] * len(o.data.polygons)))
        pickle.dump({'parts': D, 'mag': getattr(m, 'MAG', None) and (lambda q: (q.d, q.hw, q.L))(m.MAG)}, open(f'{f}.{os.getpid()}', 'wb')); os.replace(f'{f}.{os.getpid()}', f)
    return pickle.load(open(f, 'rb'))['parts']
def putmovers(id, out, skip=()):
    for b, c, V, F, m in movers(id, out):
        if b in skip: continue
        o = mesh(V, F, m[0], 'mv'); s = sorted(set(m)); o.data.materials.clear(); [o.data.materials.append(M(q)) for q in s]; o.data.polygons.foreach_set('material_index', [s.index(q) for q in m]); add(o, bone=b, cat=c)

# ── 안전 여백: 손·조준선·파츠 자리를 침범한 살을 깎아 냄 ─────────────────────────────
def bbox(o): c = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3); return c.min(0), c.max(0)
def shave(o, c, a, b, bx=None):
    """o 에서 c 를 깎되 결과를 검사: 깎는 상자가 도리어 붙어 버리면(면이 뒤집힌 덩어리·겹친 덩어리) 방법을 바꿔 다시"""
    m0 = o.data.materials[0].name; c.data.materials.clear(); c.data.materials.append(M(m0)); keep = o.data.copy(); cm = c.data.copy()
    def bad():
        if not len(o.data.vertices): return True
        p, q = bbox(o)
        if (p < a - .3).any() or (q > b + .3).any(): return True
        if bx is None: return False
        me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); t = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3)[t.reshape(-1, 3)].mean(1); return bool(((v > bx[0] + .4) & (v < bx[1] - .4)).all(1).any())
    for k, (sv, fl) in enumerate((('MANIFOLD', 1), ('MANIFOLD', 0), ('EXACT', 1), ('EXACT', 0), ('FLOAT', 1))):
        me = keep.copy()
        if fl: b_ = bmesh.new(); b_.from_mesh(me); outward(b_); b_.to_mesh(me); b_.free()
        o.data = me; d = bpy.data.objects.new('cut', cm.copy()); bpy.context.scene.collection.objects.link(d); d.matrix_world = c.matrix_world.copy()
        if k: d.location.z += .013 * k; d.location.y += .011 * k
        boolean(o, [d], solver=sv)
        if not bad(): rm(c); return
    print('  ! 깎기 실패', m0, a.round(), b.round()); o.data = keep; rm(c)
def carve(lo, hi, keys=None, skip=(), mk=None, no=()):
    """상자(lo~hi)에 걸친 조각을 깎음"""
    lo, hi = np.array(lo, float), np.array(hi, float); n = 0
    for key in list(GROUPS):
        if (keys and key not in keys) or key[1].split('@')[0] in skip or key[0] in no: continue
        L = GROUPS[key]; new = []
        for o in L:
            a, b = bbox(o)
            if (b <= lo + .05).any() or (a >= hi - .05).any(): new.append(o); continue
            if not mk and (a >= lo - .05).all() and (b <= hi + .05).all(): rm(o); n += 1; continue
            c = mk() if mk else box(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], 'k'); shave(o, c, a, b, None if mk else (lo, hi)); new.append(o); n += 1
        GROUPS[key] = new
    return n
BODY = [('root', 'body')]
def safe(g):
    sk = ('irons', 'ironr', 'optic', 'stock')
    if g.kind == 'long':
        r = g.rail
        if g.iron: y0, y1, z = g.iron; carve((-7.5, y0 - 90, z - 7.6), (7.5, y1 + 8, z + 60), skip=('irons', 'ironr', 'muz', 'sup')); g.high or carve((-26, y0 - 60, z - 12), (26, y0 + 130, z + 60), skip=('irons', 'ironr', 'muz', 'sup'))
        if g.holo: y, z, w, h = g.holo; carve((-w - 9, y - 140, z - h - 1.5), (w + 9, y + 190, z + 60), skip=('optic',)); carve((-w, y + 100, z - h - 1.5), (w, 900, z + 60), skip=('optic',))
        if g.scope: carve((-30, g.scope[0] - 60, r + 1), (30, g.scope[1] + 30, g.scope[2] + 80), skip=('optic', 'barrel', 'muz'))
        carve((-14, g.opt - 42, r + .2), (14, g.opt + 46, r + 70), skip=sk)                                   # 파츠 조준경 자리
        if g.hand: # 왼손이 감싸는 곳
            y0, y1, zb, zt, hw = g.fg; a, b = g.hand - 50, g.hand + 56; carve((-70, a, -70), (70, b, zb - .1), keys=BODY); [carve(*q, keys=BODY) for q in (((hw + .6, a, zb - 3), (70, b, 74)), ((-70, a, zb - 3), (-hw - .6, b, 74)))]
        if g.vg: y, z0, z1, hw, d = g.vg; carve((-60, y - 26, z0 - 20), (60, y + 28, z1 - 1), keys=BODY)
        if g.port: y0, y1, z0, z1 = g.port; carve((13.5 if g.w != 16 else 16, y0, z0), (60, y1, z1), keys=BODY); carve((2, y0, z0), (60, y1, z1), keys=BODY)
        if g.bolt: carve((-2, -74, 59.5), (60, 92, 88), keys=BODY); carve((9, -60, 20), (60, -22, 88), keys=BODY) # 수동 노리쇠가 오가는 길
        if g.muz is None: pass
        carve((-60, g.stk[1] - 40 if g.stk[1] > -60 else -70, -80), (60, 42, 26.5), keys=[('root', 'body')], mk=lambda: box(-60, 60, -52, 1.5, -40, 26.5, 'k'))  # 오른손 뒤
    if g.kind == 'pistol':
        y0, y1, z = g.sights; carve((-7.5, y0 - 60, z - 5.4), (7.5, 400, z + 60), skip=('irons', 'ironr')); carve((-16, y0 - 30, z - 5), (16, y0 + 40, z + 60), skip=('irons', 'ironr')); carve((-13, -36, 78.4 if g.id != 'whisper' else 76.4), (13, 30, 150), skip=('irons', 'ironr')); carve((3, 30, 60.5), (60, 84, 78.6), keys=[('slide', 'body')])

# ── 그늘 · 모서리 · 내보내기 ───────────────────────────────────────
_HEM = None
def hemi(n=22):
    global _HEM
    if _HEM is None: i = np.arange(n) + .5; r = np.sqrt(i / n); a = math.pi * (1 + 5 ** .5) * i; _HEM = np.stack([r * np.cos(a), r * np.sin(a), np.sqrt(1 - r * r)], 1)
    return _HEM
ANGLE = {'x': 1, 'a': 30, 'l': 60, 'r': 50}
def outward(b):
    """닫힌 덩어리마다 면이 바깥을 보게"""
    seen = set(); b.faces.ensure_lookup_table()
    for f0 in b.faces:
        if f0.index in seen: continue
        st, L, ok, v = [f0], [], True, 0.0; seen.add(f0.index)
        while st:
            f = st.pop(); L.append(f); P = [q.co for q in f.verts]
            for i in range(1, len(P) - 1): v += P[0].dot(P[i].cross(P[i + 1]))
            for e in f.edges:
                if len(e.link_faces) != 2: ok = False
                for g in e.link_faces:
                    if g.index not in seen: seen.add(g.index); st.append(g)
        if ok and v < 0: bmesh.ops.reverse_faces(b, faces=L)
def tris(o, key, seed):
    """객체 → 삼각형 꼭짓점 (자리, 법선, 색). 모서리 깎은 좁은 면을 '모서리' 로 표시"""
    me = o.data; mats = [m.name.split('.')[0] for m in me.materials] or ['a']; b = bmesh.new(); b.from_mesh(me); outward(b); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], quad_method='BEAUTY', ngon_method='BEAUTY'); b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    main_ = mats[me.polygons[0].material_index] if len(me.polygons) else 'a'; me.set_sharp_from_angle(angle=ANGLE.get(main_, 34) * D2R); me.update()
    b = bmesh.new(); b.from_mesh(me); b.normal_update(); b.faces.ensure_lookup_table(); E = np.zeros(len(b.faces), np.float32)
    for f in b.faces: # 좁고 볼록하게 꺾인 면
        L = [e.calc_length() for e in f.edges]; w = 2 * f.calc_area() / (max(L) + 1e-6) * (.5 if len(L) == 4 else 1)
        if w > 2.3 or max(L) < w * 1.6: continue
        i = int(np.argmax(L)); e = f.edges[i]; c = max((x.calc_face_angle_signed(0) for x in f.edges if len(x.link_faces) == 2 and x.calc_length() > max(L) * .7), default=0)
        if c > 12 * D2R: E[f.index] = min(1, max(0, (2.5 - w) / 1.0))
    b.free(); me.calc_loop_triangles(); n = len(me.loop_triangles)
    if not n: return None
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vi = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('vertices', vi); li = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('loops', li); pi = np.empty(n, np.int32); me.loop_triangles.foreach_get('polygon_index', pi); mi = np.empty(n, np.int32); me.loop_triangles.foreach_get('material_index', mi)
    cn = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get('vector', cn); cn = cn.reshape(-1, 3); ids = np.array([MID.get(m, 1) for m in mats])[np.minimum(mi, len(mats) - 1)]
    P = co[vi].reshape(-1, 3, 3); N = cn[li].reshape(-1, 3, 3); a = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1); ok = a > 2e-3; return P[ok], N[ok], np.stack([E[pi][ok], ids[ok], np.full(ok.sum(), seed)], 1)
def split(P, N, A, L=26.0):
    """긴 모서리를 나눔 (그늘이 넓은 면에도 담기게). 모서리 길이만 보고 정하므로 이웃한 두 삼각형이 늘 같은 점에서 나뉘어 틈이 안 생김"""
    L *= max(1, (len(P) / 7000) ** .5)
    for _ in range(7):
        d = np.round(np.linalg.norm(P - np.roll(P, -1, 1), axis=2), 3); M = d > L; c = M.sum(1)
        if not c.any(): break
        m = (P + np.roll(P, -1, 1)) / 2; n = N + np.roll(N, -1, 1); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; T = [(P[c == 0], N[c == 0], A[c == 0])]
        for k in (1, 2, 3):
            q = c == k
            if not q.any(): continue
            p_, n_, m_, h_, a_, M_ = P[q], N[q], m[q], n[q], A[q], M[q]; s = M_.argmax(1) if k == 1 else ((~M_).argmax(1) + 1) % 3 if k == 2 else np.zeros(len(p_), int); I = np.arange(len(p_)); v = [(p_[I, (s + i) % 3], n_[I, (s + i) % 3]) for i in range(3)]; w = [(m_[I, (s + i) % 3], h_[I, (s + i) % 3]) for i in range(3)]
            for t in {1: ((v[0], w[0], v[2]), (w[0], v[1], v[2])), 2: ((w[0], v[1], w[1]), (v[0], w[0], w[1]), (v[0], w[1], v[2])), 3: ((v[0], w[0], w[2]), (w[0], v[1], w[1]), (w[2], w[1], v[2]), (w[0], w[1], w[2]))}[k]: T.append((np.stack([x[0] for x in t], 1), np.stack([x[1] for x in t], 1), a_))
        P, N, A = (np.concatenate(x) for x in zip(*T))
    return P, N, A
def shade_ao(P, N, bvh, dist=42):
    Pf, Nf = P.reshape(-1, 3), N.reshape(-1, 3); u, inv = np.unique(np.round(np.concatenate([Pf * 20, Nf * 12], 1)).astype(np.int32), axis=0, return_inverse=True); inv = inv.ravel(); first = np.zeros(len(u), np.int64); first[inv] = np.arange(len(inv)); H = hemi(); out = np.empty(len(u), np.float32); rc = bvh.ray_cast
    for k, i in enumerate(first):
        n = Nf[i]; t = np.array([0, 0, 1.]) if abs(n[2]) < .9 else np.array([1., 0, 0]); x = np.cross(t, n); x /= np.linalg.norm(x) + 1e-9; y = np.cross(n, x); D = H[:, :1] * x + H[:, 1:2] * y + H[:, 2:] * n; o = Vector((Pf[i] + n * .35).tolist()); s = 0.0
        for d in D.tolist():
            h = rc(o, d, dist)[3]
            if h is not None: s += 1 - h / dist * .8
        out[k] = 1 - s / len(H)
    return calm_ao(out, inv.reshape(-1, 3), Pf[first])[inv].reshape(-1, 3)
def calm_ao(a, T, V): # 그늘 얼룩 지우기: 면이 큰 자리에서 이웃은 밝은데 홀로 어두운 점은 이웃에 맞춤 (길게 이어진 홈의 그늘은 이웃도 어두우니 그대로)
    i = T[:, [0, 1, 1, 2, 2, 0]].ravel(); j = T[:, [1, 0, 2, 1, 0, 2]].ravel(); n = len(a); cnt = np.bincount(i, minlength=n); ln = np.bincount(i, np.linalg.norm(V[i] - V[j], axis=1), n) / np.maximum(cnt, 1); st = np.concatenate([[0], np.cumsum(cnt)[:-1]]); w = np.clip((ln - 2) / 4, 0, 1); ok = cnt > 0
    a = np.maximum(a, .76 * w)   # 큰 면에 걸친 짙은 점은 번져 보이므로 옅게
    for _ in range(3): o = np.lexsort((a[j], i)); q = a[j][o][np.minimum(st + (cnt - 1) * 2 // 5, len(o) - 1)]; a = np.where(ok, a + w * np.maximum(0, q - a), a).astype(np.float32)
    return a
ANIM = {}
def export(key, path, info):
    """GROUPS → GLB (압축 전)"""
    J = {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [], 'extras': info}], 'nodes': [], 'meshes': [], 'accessors': [], 'bufferViews': [], 'buffers': [], 'materials': [{'name': 'form', 'pbrMetallicRoughness': {'metallicFactor': 0, 'roughnessFactor': .4}}]}; B = bytearray(); T = {}; sd_ = 0
    for (bone, cat), L in GROUPS.items():
        G = [];
        for o in L: sd_ += 1; q = tris(o, (bone, cat), (sd_ * .618) % 1); q and G.append(q)
        if G: T[(bone, cat)] = split(*[np.concatenate(x) for x in zip(*G)])
    solo = lambda k: k[0] in ('mag', 'case', 'shell'); tree = lambda ks: (lambda V: BVHTree.FromPolygons(V.tolist(), np.arange(len(V)).reshape(-1, 3).tolist()) if len(V) else None)(np.concatenate([T[k][0].reshape(-1, 3) for k in ks]) if ks else np.zeros((0, 3))); allb = tree([k for k in T if not solo(k) and '@' not in k[1]]); tot = 0
    def acc(a, ct, ty, mm=False, tgt=34962, nm=False):
        while len(B) % 4: B.append(0)
        J['bufferViews'].append({'buffer': 0, 'byteOffset': len(B), 'byteLength': a.nbytes, 'target': tgt}); B.extend(a.tobytes()); d = {'bufferView': len(J['bufferViews']) - 1, 'componentType': ct, 'count': len(a), 'type': ty}
        if mm: d['min'] = a.min(0).tolist(); d['max'] = a.max(0).tolist()
        if nm: d['normalized'] = True
        J['accessors'].append(d); return len(J['accessors']) - 1
    for k, (P, N, A) in T.items():
        ao = shade_ao(P, N, tree([k]) if solo(k) or '@' in k[1] else allb); n = len(P); C = np.empty((n * 3, 4), np.uint8); C[:, 0] = np.clip(ao.ravel(), 0, 1) * 255; C[:, 1] = np.repeat(A[:, 0], 3) * 255; C[:, 2] = np.repeat(A[:, 1], 3) * 16 + 8; C[:, 3] = np.repeat(A[:, 2], 3) * 255
        pv = ANIM.get(k[1].split('@')[1], {}).get('pivot') if '@' in k[1] else None
        Pq = np.round(P.reshape(-1, 3) * 100) / 100; Nq = np.round(N.reshape(-1, 3) * 100) / 100; rows = np.concatenate([Pq, Nq, C], 1); u, first, inv = np.unique(rows, axis=0, return_index=True, return_inverse=True); I = inv.reshape(-1, 3); I = I[(I[:, 0] != I[:, 1]) & (I[:, 1] != I[:, 2]) & (I[:, 0] != I[:, 2])]; Nn = N.reshape(-1, 3)[first]; Nn = Nn / (np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-9)
        J['meshes'].append({'primitives': [{'attributes': {'POSITION': acc((Pq[first] * .001).astype(np.float32), 5126, 'VEC3', True), 'NORMAL': acc(Nn.astype(np.float32), 5126, 'VEC3'), 'COLOR_0': acc(C[first], 5121, 'VEC4', nm=True)}, 'indices': acc(I.astype(np.uint32).ravel(), 5125, 'SCALAR', tgt=34963), 'material': 0}]}); tot += len(I); ex = {'bone': k[0], 'cat': k[1].split('@')[0]}
        if '@' in k[1]: q = k[1].split('@')[1]; ex['node'] = q; ex.update({a: ([round(v * .001, 6) for v in b] if a == 'pivot' else b) for a, b in ANIM.get(q, {}).items()})
        J['nodes'].append({'name': '.'.join(k), 'mesh': len(J['meshes']) - 1, 'extras': ex}); J['scenes'][0]['nodes'].append(len(J['nodes']) - 1)
    J['buffers'].append({'byteLength': len(B)}); j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); B += b'\0' * (-len(B) % 4)
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(B)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(B), 0x004E4942) + bytes(B)); return tot

# ── 잔탄 화면·레이저 자리 ─────────────────────────────────────────
SCR = {'pistol': dict(c=(0, -36.62, 62), u=(1, 0, 0), v=(0, 0, 1), w=17, h=9.4, bone='slide'), 'punk': dict(c=(0, 40.731, 70.459), u=(1, 0, 0), v=(0, .90088, .43406), w=19, h=10, bone='root'), 'revolver': dict(c=(0, -30.62, 46), u=(1, 0, 0), v=(0, 0, 1), w=17, h=9, bone='root')}
def hitmax(c, n, u, v, w, h, keys):
    V, F = [], []
    for k in keys:
        for o in GROUPS.get(k, ()): b = len(V); V += [q.co[:] for q in o.data.vertices]; F += [[i + b for i in p.vertices] for p in o.data.polygons]
    if not F: return 0
    t = BVHTree.FromPolygons(V, F); m = -99
    for i in np.linspace(-.5, .5, 7):
        for j in np.linspace(-.5, .5, 4):
            p = Vector(c) + u * (w * i) + v * (h * j); r = t.ray_cast(p + n * 60, -n, 90)
            if r[0] is not None: m = max(m, (r[0] - p).dot(n))
    return m
def screenpod(g, t):
    """새 몸체 위로 잔탄 화면이 보이게: 몸에서 솟은 만큼 밖으로 내고 틀을 세움"""
    if g.kind == 'knife': return None
    if g.kind == 'long':
        hw = (g.cover or g.rc)[4]; zt = (g.cover or g.rc)[3]; y = {'storm': 34, 'hail': 44, 'tempest': 66, 'wasp': -8, 'mist': -30, 'hammer': 60, 'blitz': 40}.get(g.id, -20); v = Vector((.58, 0, .8146)).normalized(); s = dict(c=(-hw * .80, y, zt - 6.5), u=(0, -1, 0), v=tuple(v), w=26 if not g.big else 28, h=9.8, bone='cover' if g.cover else 'root')
    else: s = dict(SCR[g.kind]); g.id == 'whisper' and s.update(c=(0, -36.62, 61), w=16, h=8.8)
    u, v = Vector(s['u']), Vector(s['v']).normalized(); n = u.cross(v).normalized(); ks = [k for k in GROUPS if k[0] in ('root', s['bone']) and k[1] == 'body']; m = hitmax(s['c'], n, u, v, s['w'] + 5, s['h'] + 4, ks); m = min(max(m, -16 if hasattr(t, 'form') else -4), 12); c = Vector(s['c']) + n * (m + 1.6); T_ = Matrix.Translation(c) @ Matrix((u, v, n)).transposed().to_4x4(); w, h = s['w'] / 2, s['h'] / 2
    with Part(s['bone']): add(xf(prism(rp(t.podshape(w + 2.4, h + 2.0), 1.4, 3), -9 - max(m, 0) - (9 if hasattr(t, 'form') else 0), 0, 'f', 'z', ch=.8, ch0=0), T_)); add(xf(frame2(rp(rect(-w - .1, -h - .1, w + .1, h + .1), .8, 2), 1.1, -.7, .7, 't', .3), T_ @ Matrix.Rotation(math.pi / 2, 4, 'X')))
    c = c + n * .16; return {'c': [round(q, 3) for q in c], 'u': [round(q, 5) for q in u], 'v': [round(q, 5) for q in v], 'w': s['w'], 'h': s['h'], 'bone': s['bone']}
LAS = {'wasp': (182, 46), 'mist': (112, 80), 'hammer': (440, 43), 'tempest': (351, 65), 'sentinel': (382.5, 62), 'nightfall': (372.5, 61), 'titan': (400, 64), 'falcon': (402, 58), 'rail': (422.5, 64.6), 'storm': (420, 64), 'blitz': (499, 65.9), 'hail': (342, 80)}
def lasx(g):
    if g.id not in LAS: return None
    y, z = LAS[g.id]; m = hitmax((0, y, z), Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)), 30, 12, [k for k in GROUPS if k[0] == 'root' and k[1] in ('body', 'barrel')]); return round(max(8, min(m, 40)) * .001 - .0006, 5)

THEMES = {}
def make(key, out):
    t0 = time.time(); sk, id = key.split('_', 1); g = GUNS[id]; mv = movers(id, out); reset(); ANIM.clear(); t = THEMES[sk](); t.g = g; t.build(g, out); safe(t.slot(g) if hasattr(t, "slot") else g); t.after(g); scr = screenpod(g, t); info = {'form': 1, 'skin': sk, 'gun': id}; scr and info.update(screen=scr); x = lasx(g); x and info.update(mount={'las': {'x': x}})
    n = export(key, f'{out}/{key}.raw.glb', info); print(f'{key:22s} 삼각형 {n:6d} {time.time() - t0:.1f}s', flush=True); return n
if __name__ == '__main__':
    import forms, themes, arms_a, arms_b, arms_c, arms_d; out = sys.argv[1]
    for key in sys.argv[2:]:
        try: forms.make(key, out)
        except Exception as e: import traceback; print('  !! 실패', key); traceback.print_exc()
