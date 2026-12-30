# 바위 묶음: 섬 바위 rockA/B/C (반지름 1m, 높이 .75배) · 큰 바위 boul · 벽 밑 잔돌 peb · 말뚝 바위 slab
from base import *
SPEC['rk'] = dict(col='#a9a294', c2='#8f897c', r=.92, m=0, wear=('#cfc8b9', .9, 0, .55), micro='rock', grime=('#4c4638', .8), rub=1.1); SPEC['ptrk'] = {**SPEC['rk'], 'col': '#bdbab2', 'c2': '#a5a29a', 'wear': ('#dedbd3', .9, 0, .55), 'grime': ('#55524a', .8)}
SPEC['mos'] = dict(col='#6d8a3f', c2='#55732f', r=.98, m=0, wear=('#93ad5a', .98, 0, .3), micro='rubber', grime=('#2f401b', .7), rub=1.1)
import bmesh
def ico(n): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=1); V = np.array([v.co[:] for v in bm.verts]); F = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); return V, F
def nz(V, f, seed): # 값이 이어지는 3차원 잡음
    from mathutils import noise as mn; o = Vector((seed * 13.7, seed * 5.3, seed * 9.1)); return np.array([mn.noise(Vector(v) * f + o) for v in V])
def rock(seed, sc=(102, 102, 100), at=(0, 0, 0), sub=5, cuts=16, flat=.80, rough=1., mat='ptrk', sink=.42, moss=False):
    """둥근 덩어리를 여러 평면으로 깎아(깨진 면) 잔 굴곡을 얹음"""
    r = np.random.default_rng(seed); V, F = ico(sub); V = V * (1 + .13 * nz(V, 1.3, seed))[:, None]
    for i in range(cuts): # 깨진 면
        n = r.normal(0, 1, 3); n[2] *= .8; n /= np.linalg.norm(n); d = r.uniform(flat - .10, flat + .12); h = V @ n; k = h > d; V[k] -= np.outer((h[k] - d) * .93, n)
    N = V / np.linalg.norm(V, axis=1, keepdims=True); V = V + N * (.030 * nz(V, 3.1, seed + 1) + .016 * nz(V, 7., seed + 2) + .008 * nz(V, 15., seed + 3))[:, None] * rough; lay = nz(V, 1.1, seed + 5) * .5 + V[:, 2]; V[:, :2] *= (1 + .010 * np.sin(lay * 13) * rough)[:, None]
    V = V * np.array(sc); z = V[:, 2].min(); V[:, 2] -= z + (V[:, 2].max() - z) * sink; o = mesh([tuple(v + np.array(at)) for v in V], F, mat, 'rock')
    for p in o.data.polygons: p.use_smooth = True
    return o
def one(seed, **k):
    def f(): add(rock(seed, **k))
    return f
def boul(): add(rock(41, (106, 100, 112), sub=5, cuts=22, flat=.80)); add(rock(42, (46, 40, 42), (80, 52, 0), 4)); add(rock(43, (34, 38, 32), (-82, 48, 0), 4)); add(rock(44, (28, 30, 28), (38, -90, 0), 4))
def peb(): r = np.random.default_rng(3); [add(rock(60 + i, tuple(np.array([13, 11, 11]) * r.uniform(.55, 1.5)), (r.uniform(-38, 38), r.uniform(-34, 34), 0), 3, 10, mat='ptrk')) for i in range(7)]
def slab(): add(rock(71, (100, 74, 128), sub=5, cuts=24, flat=.72, sink=.36)); add(rock(72, (54, 46, 66), (74, -34, 0), 4, 16)); add(rock(73, (42, 38, 38), (-70, 46, 0), 4))
if __name__ == '__main__': run('stone', {'rockA': one(11), 'rockB': one(23, sc=(116, 92, 92), cuts=20), 'rockC': one(37, sc=(96, 106, 108), cuts=12, flat=.86), 'boul': boul, 'slab': slab, 'peb': peb}, size=2048, orm=1024, dens={'peb': 1.6})
