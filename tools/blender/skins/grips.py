"""스킨 전용 손잡이: 손이 닿는 굵기는 그대로 두고 (comps.gfront·gback 안쪽) 겉모양을 테마마다 다르게"""
import math, numpy as np
from forms import *
from comps import gfront, gback
def yc(z): return (gfront(z) + gback(z)) / 2, (gfront(z) - gback(z)) / 2
def body(mat, hw, z0, z1, sc=(1, 1), prof=None, sm=True, n=7, k=3, name='grip'):
    """손잡이 심: sc 위에서 아래로 굵기 배율"""
    Z = np.linspace(z1, z0, n); S = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(sc)), sc); return limb([(0, yc(z)[0], z) for z in Z], [hw * q for q in S], [yc(z)[1] * q for z, q in zip(Z, S)], mat, prof or sup(2.7, 22), k if sm else 1, sm=sm, name=name)
def spine(mat, hw, z0, z1, w=.42, d=3.4, front=False): # 등(또는 앞)을 따라 내려오는 띠
    Z = np.linspace(z1 - 2, z0 + 3, 7); s = -1 if not front else 1; return limb([(0, yc(z)[0] + s * (yc(z)[1] - d * .42), z) for z in Z], [hw * w] * 7, [d] * 7, mat, sup(3.4, 12), 2)
def outline(z0, z1, a, b): return [(yc(z1)[0] + (yc(z1)[1]) * a, z1), (yc(z1)[0] + yc(z1)[1] * b, z1), (yc(z0)[0] + yc(z0)[1] * b, z0), (yc(z0)[0] + yc(z0)[1] * a, z0)]
def panel(z0, z1, a, b, x, h, mat, r=3, ch=.8): return pair(outline(z0, z1, a, b), x - 3, x + h, mat, ch, r)
def sculpt(m, hw, z0, z1, core='a', inl='c', trim='t', gem=None):
    """흐르는 곡면 + 등줄 + 안쪽 판 + 테두리"""
    x = hw - .5; o = [body(core, hw, z0, z1, (.98, 1, .93, .98, .94, 1)), spine(trim, hw, z0, z1), spine(trim, hw, z0, z1, .3, 2.4, True)] + panel(z0 + 10, 4, -.60, .52, x, .5, trim, 5) + panel(z0 + 12.4, 1.6, -.50, .42, x, 1.1, inl, 4)
    if gem: y = yc(-22)[0]; o += mir(lathe([(x - 2, 7), (x + 1.4, 7), (x + 2, 6), (x + 2, 1)], trim, (y, -22), 'x', 20), lathe([(x, 5), (x + 2.4, 4.6), (x + 3.4, 2.4)], gem, (y, -22), 'x', 14))
    return o
def facet(m, hw, z0, z1, mat='a', n=8, j=.12, trim=None, seed=5, k=6):
    """깎아낸 결정·돌: 큰 면 몇 개로만"""
    rng = np.random.default_rng(seed); Z = np.linspace(z1, z0, k); R = []; a0 = [(i + rng.uniform(-.2, .2)) * 2 * math.pi / n for i in range(n)]
    f = lambda v: math.copysign(abs(v) ** .72, v)
    for i, z in enumerate(Z): y, d = yc(z); R.append([(hw * (1 - rng.uniform(0, j)) * f(math.cos(a)), y + d * (1 - rng.uniform(0, j)) * f(math.sin(a)), z + (rng.uniform(-3.4, 3.4) if 0 < i < k - 1 else 0)) for a in a0])
    o = [loft(R, mat, 'grip')]
    if trim: o += [limb([(0, yc(z)[0], z + 2), (0, yc(z)[0], z - 2.4)], [hw + .5] * 2, [yc(z)[1] + .6] * 2, trim, OCT, 1, sm=False) for z in (z1 - 5, z0 + 4)]
    return o
def plate(m, hw, z0, z1, core='r', a='a', b='f', trim='t', seam=None, n=3):
    """고무 심 위에 갑옷판을 층층이"""
    o = [body(core, hw * .95, z0, z1, (.97, .97)), spine(a, hw, z0, z1, .62, 3.8)]; H = (z1 - 4 - z0 - 5) / n
    for i in range(n):
        t = z1 - 4 - H * i; q = t - H + 2.2; y1, d1 = yc(t); y0, d0 = yc(q); P = [(y1 - d1 * .74, t), (y1 + d1 * .60, t - 2.6), (y0 + d0 * .70, q + 5), (y0 + d0 * .52, q), (y0 - d0 * .74, q + 2.8)]; o += pair(P, hw - 4, hw + .5 - i * .1, (a, b, a)[i % 3], 1.5, 1.2, 0)
        if seam: o += pair([(y0 - d0 * .66, q + 1.4), (y0 + d0 * .5, q - 1.4), (y0 + d0 * .5, q - .2), (y0 - d0 * .66, q + 2.6)], hw - 4, hw - .1, seam, .3, .3)
    o += [limb([(0, yc(z0 + 5)[0], z0 + 6.4), (0, yc(z0 + 5)[0], z0 + 2)], [hw + .4] * 2, [yc(z0 + 5)[1] + .5] * 2, trim, sup(3, 22), 1, sm=False)]; return o
def scale(m, hw, z0, z1, leaf, core='c', mats='ta', rows=6, w=8.4, trim='t'):
    """겹쳐 내려오는 비늘·깃"""
    o = [body(core, hw * .96, z0, z1, (1, .97, .95, 1)), spine(trim, hw, z0, z1, .4, 3.2)]; H = (z1 - z0 - 14) / rows
    for i in range(rows):
        z = z1 - 1 - H * i; y, d = yc(z); y2, d2 = yc(z - H * 1.7); c = 3 if i % 2 == 0 else 2
        for j in range(c): u = (j - (c - 1) / 2) * .62; o += mir(leaf((hw - 2.6, y + d * u, z), (hw - 1.0, y2 + d2 * u, z - H * 1.72), w, mats[(i + j) % len(mats)], (1, 0, 0), (2.0, 0, 0), .2))
    return o
def bone(m, hw, z0, z1, mat='w', dark='k'):
    """뼈마디"""
    n = 5; H = (z1 - 2 - z0) / n; o = [body(dark, hw * .80, z0, z1)]
    for i in range(n): a = z1 - 1 - H * i; b = a - H * .94; o.append(limb([(0, yc(a)[0], a), (0, yc((a + b) / 2)[0], (a + b) / 2), (0, yc(b)[0], b)], [hw * .98, hw * .83, hw * .98], [yc(a)[1] * .99, yc(a)[1] * .84, yc(b)[1] * .99], mat, sup(2.5, 20), 4))
    return o
def twine(m, hw, z0, z1, core='f', mats='bcb', r=4.6, turns=1.35, flat=1.0):
    """심을 감고 올라가는 줄기·띠"""
    o = [body(core, hw * .84, z0, z1, (.96, .96))]
    for q, mt in enumerate(mats):
        P = []
        for t in np.linspace(0, 1, 13): z = z1 - 2 + (z0 + 3 - z1 + 2) * t; y, d = yc(z); a = 2 * math.pi * (t * turns + q / len(mats)); P.append((hw * .80 * math.cos(a), y + d * .82 * math.sin(a), z))
        o.append(limb(P, [r * .8, r, r * .9, r, r * .8][:5] and list(np.interp(np.linspace(0, 1, 13), [0, .3, .7, 1], [r * .8, r, r, r * .8])), list(np.interp(np.linspace(0, 1, 13), [0, .3, .7, 1], [r * .8, r, r, r * .8])) if flat == 1 else [r * flat] * 13, mt, sup(2.2, 9), 3))
    return o
STYLE = dict(carbon=(plate, dict(core='r', a='a', b='c', trim='t')), tiger=(sculpt, dict(core='a', inl='f', trim='t')), sakura=(twine, dict(core='c', mats='fbf', r=4.8)), ice=(facet, dict(mat='a', n=7, trim=None, seed=3)), neon=(plate, dict(core='f', a='f', b='a', trim='g', seam='g', n=4)), lava=(facet, dict(mat='a', n=8, j=.16, seed=9, k=7)),
 gold=(sculpt, dict(core='f', inl='a', trim='t', gem='x')), galaxy=(sculpt, dict(core='a', inl='f', trim='t', gem='g')), aurora=(twine, dict(core='f', mats='aba', r=6.2, turns=.8, flat=.55)), halloween=(bone, {}), platinum=(sculpt, dict(core='a', inl='f', trim='t')), obsidian=(facet, dict(mat='a', n=7, seed=12, j=.15)), diamond=(facet, dict(mat='x', n=8, j=.10, trim='t', seed=4)),
 atomic=(plate, dict(core='f', a='f', b='t', trim='t', seam='g')), orion=(sculpt, dict(core='a', inl='a', trim='t', gem='h')), darkmatter=(twine, dict(core='k', mats='aga', r=5.0, turns=1.1)), crimson=(plate, dict(core='r', a='a', b='b', trim='t')), aqua=(scale, dict(core='f', mats='ab', trim='b')), dragon=(scale, dict(core='f', mats='aab', trim='t')), phoenix=(scale, dict(core='f', mats='tab', trim='t', w=9.4)))
def make(s, g, z1, z0, hw, leaf):
    q = STYLE.get(type(s).__name__)
    if not q: return None
    f, k = q; k = dict(k)
    if f is scale: k['leaf'] = leaf
    return list(flat([f(s, hw, z0, z1, **k)]))
