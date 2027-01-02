# 스킨 총도 기본 총과 같은 공정으로: 같은 부품 도구(tech.py) + 나사·홈·새김 마무리 + 텍스처 굽기(bake.py)
# 원칙: 형태는 총 그대로 읽히게, 총의 각 부품(덮개 구멍 · 총구 · 가늠쇠 · 개머리판 …)을 호랑이·상어 같은 소재로 새로 설계. 겉에 갖다 붙이지 않음
import sys, os; sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), os.path.join(os.path.dirname(os.path.abspath(__file__)), '../guns')]
from tech import *
import bake
from scipy.interpolate import PchipInterpolator
def paint(name, base, col, c2=None, **kw): SPEC[name] = {**SPEC[base], 'col': col, 'c2': c2 or col, **kw}
def taper(P, W, k=7):
    """가운데선 P(점 셋 이상) 를 따라 폭 W 가 변하는 무늬 외곽선. 끝 폭이 0 이면 뾰족함"""
    P = np.array(P, float); n = len(P); t = np.arange(n); T = np.linspace(0, n - 1, (n - 1) * k + 1); C = np.stack([PchipInterpolator(t, P[:, i])(T) for i in (0, 1)], 1) if n > 2 else np.stack([np.interp(T, t, P[:, i]) for i in (0, 1)], 1); w = (PchipInterpolator(t, W)(T) if n > 2 else np.interp(T, t, W)) / 2
    d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; m = np.stack([-d[:, 1], d[:, 0]], 1); a, b = C + m * w[:, None], C - m * w[:, None]
    L = [tuple(q) for q in a]; R = [tuple(q) for q in b[::-1]]; o = L + R; out = [o[0]]
    for q in o[1:]:
        if math.dist(q, out[-1]) > .12: out.append(q)
    return ccw(out if math.dist(out[0], out[-1]) > .12 else out[:-1])
def horn(P, R, mat, k=6, n=14, sq=(1, 1), side=(1, 0, 0), e=2.0):
    """휘며 가늘어지는 뿔·이빨·발톱. sq = (옆, 앞뒤) 납작한 정도"""
    Q = [np.array(q, float) for q in catmull(P, k)]; T = np.linspace(0, len(P) - 1, len(Q)); rr = PchipInterpolator(np.arange(len(P)), R)(T) if len(P) > 2 else np.interp(T, np.arange(len(P)), R); S0 = Vector(side); G = []; f = lambda v: math.copysign(abs(v) ** (2 / e), v)
    for i, q in enumerate(Q):
        t = Vector(Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]).normalized(); s = (S0 - t * S0.dot(t)).normalized(); v = s.cross(t); r = max(rr[i], .08); G.append([tuple(Vector(q) + s * f(math.cos(a)) * r * sq[0] + v * f(math.sin(a)) * r * sq[1]) for a in (2 * math.pi * (j + .5) / n for j in range(n))])
    return loft(G, mat, 'horn')
def gouge(o, polys, inner, mat='K', sides=(-1, 1), lo=0):
    """몸 o 의 옆면을 무늬 모양으로 inner 까지 파냄 (곡면을 따라 깊이가 고름)"""
    C = []
    for p in polys:
        for q in sides:
            c = prism(p, *sorted((q * lo, q * 60)), mat, 'x'); cut(c, dup(inner)); C.append(c)
            for sl in c.material_slots: # 안쪽 자리표(빛 재질)가 바닥 면에 남지 않게
                if sl.material and sl.material.name.split('.')[0] == 'x': sl.material = M(mat)
    return cut(o, C)
def shell2(st, d, **k): return [(y, sec(p[0] - d, p[1], p[2] - d * .9, p[3], p[4], *p[5:], r=1.6)) for y, p in st]
def hsec(st, mat='A', cap=0, d=0):
    """자리마다 (y, (반폭, 아래 z, 위 z, 윗면 비율, 깎임 높이[, 아래 비율, 아래 깎임])) 를 이은 몸. d 만큼 안쪽"""
    return hull([(y, sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=2.2 if not d else 1.6)) for y, p in st], mat, cap)
def smooth(st, step=10):
    """자리표를 매끄럽게 촘촘히"""
    Y = [q[0] for q in st]; A = np.array([list(q[1]) for q in st], float); f = PchipInterpolator(Y, A); YY = []
    for a, b in zip(Y, Y[1:]): YY += list(np.linspace(a, b, max(1, int(math.ceil((b - a) / step))) + 1)[:-1])
    return [(y, tuple(f(y))) for y in YY + [Y[-1]]]
def text(s, t, u, v, h, mat='ink', f='BlackHanSansK', **k): return ftext(s, t, u, v, h, mat, f, **k)
def go(key, acc, views=('hip', 'L', 'q', 'ql', 'T', 'R'), size=2048, **k):
    """python3 skins/<스킨_총>.py <출력 폴더> [fast|full]"""
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; mode = sys.argv[2] if len(sys.argv) > 2 else ''; os.makedirs(out, exist_ok=True)
    if mode != 'full': preview(f'{out}/{key}_p.jpg', views if mode != 'close' else k.pop('close', views), *((1000, 560) if mode == 'close' else ()))
    k.pop('close', None)
    print(key, '조각', sum(len(v) for v in GROUPS.values()), '면', sum(len(o.data.polygons) for v in GROUPS.values() for o in v))
    if mode in ('fast', 'full'): process(key, out, 1024 if mode == 'fast' else size, acc, fast=mode == 'fast', blend=False, info={q: INFO[q] for q in ('screen', 'mount', 'fit') if q in INFO}, **k)
