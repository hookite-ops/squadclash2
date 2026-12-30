# 맵 소품 공용 도구. 1 = 1cm, x 오른쪽 · y 앞 · z 위, 바닥 가운데가 원점. 재질 이름이 pt 로 시작하면 게임에서 인스턴스마다 색을 입힘
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ops import *
import kit, json
SPEC['pt'] = dict(col='#c9cdd3', c2='#c2c6cd', r=.3, m=0, wear=('#8b9097', .4, .3, .35), micro='satin', grime=('#77797d', .5), rub=1.02)     # 도장면 (색은 게임에서)
SPEC['ptm'] = {**SPEC['pt'], 'r': .52}
SPEC['glk'] = dict(col='#0a0e13', c2='#0a0d12', r=.06, m=0, wear=None, micro='none', grime=None, rub=1)                                      # 검은 유리
SPEC['tyre'] = dict(col='#121315', c2='#101113', r=.86, m=0, wear=('#26282b', .8, 0, .3), micro='rubber', grime=('#1f1d1a', .4), rub=1.3)
SPEC['con'] = dict(col='#8f9294', c2='#85888a', r=.82, m=0, wear=('#b3b5b5', .8, 0, .6), micro='poly', grime=('#4c4d4c', .7), rub=1.08)      # 매끈한 콘크리트
SPEC['galv'] = dict(col='#8d949b', c2='#838a92', r=.42, m=.75, wear=('#c2c8ce', .3, 1, .5), micro='brush', grime=('#3a3d40', .6), rub=1.1)   # 아연 도금
SPEC['plas'] = dict(col='#e9dec8', c2='#e0d3b8', r=.92, m=0, wear=('#f6efe0', .9, 0, .4), micro='stipple', grime=('#9c8560', .6), rub=1.05)
SPEC['wdn'] = {**SPEC['wood'], 'col': '#8d6142', 'c2': '#6f472c', 'r': .62, 'wear': ('#b58d68', .6, 0, .45), 'grime': ('#33200f', .6)}
SPEC['sol'] = dict(col='#13264a', c2='#0e1c38', r=.14, m=.15, wear=None, micro='none', grime=('#0a1224', .4), rub=1)
SPEC['ptp'] = {**SPEC['plas'], 'col': '#dcdcd8', 'c2': '#d2d2cd', 'wear': ('#f0f0ec', .9, 0, .4), 'grime': ('#8f8c84', .5)}               # 색 입히는 회벽
SPEC['ptc'] = dict(col='#d8d8d4', c2='#cfcfca', r=.88, m=0, wear=('#f2f2ee', .9, 0, .2), micro='weave', grime=('#8c8a84', .5), rub=1.04)  # 색 입히는 천
SPEC['clw'] = {**SPEC['ptc'], 'col': '#efece2', 'c2': '#e6e2d6'}                                                                          # 흰 천
SPEC['straw'] = dict(col='#e0bd6c', c2='#c79c49', r=.95, m=0, wear=None, micro='straw', grime=('#5c4420', .7), rub=1.05)
SPEC['bark'] = dict(col='#7a5a40', c2='#5e4431', r=.94, m=0, wear=None, micro='bark', grime=('#241811', .7), rub=1.12)
SPEC['cutw'] = {**SPEC['wood'], 'col': '#d3a974', 'c2': '#bb8c56', 'r': .8, 'wear': None}                                                  # 나무 자른 면
SPEC['stn'] = dict(col='#b9b2a5', c2='#a39b8d', r=.9, m=0, wear=('#d6d0c4', .9, 0, .5), micro='rock', grime=('#57503f', .7), rub=1.08)
SPEC['ptr'] = {**SPEC['stn'], 'col': '#c4c3bf', 'c2': '#b1b0ab', 'wear': ('#dedcd8', .9, 0, .5), 'grime': ('#5b5952', .7)}                # 색 입히는 돌
def half(P, k=3, sharp=()): # 오른쪽 반 조절점 (아래 → 위) 을 부드럽게 이어 좌우 대칭 고리로. 뾰족하게 둘 점 번호는 sharp
    P = [tuple(map(float, p)) for p in P]; out = []; cuts = [0] + sorted(sharp) + [len(P) - 1]
    for a, b in zip(cuts[:-1], cuts[1:]):
        s = catmull([(x, 0, z) for x, z in P[a:b + 1]], k) if b - a > 1 else [(P[a][0] + (P[b][0] - P[a][0]) * t, 0, P[a][1] + (P[b][1] - P[a][1]) * t) for t in np.linspace(0, 1, k + 1)]
        out += [(q[0], q[2]) for q in s][0 if not out else 1:]
    L = [(-x, z) for x, z in out[::-1]]; return out + (L[1:] if abs(out[-1][0]) < 1e-6 else L)
def skin(st, mat, k=3, sharp=(), my=0, name='skin'): # st = [(y, 오른쪽 반 조절점)] 를 앞뒤로 이음. my = 역 사이를 부드럽게 나눌 수
    Y = np.array([s[0] for s in st], float); A = np.array([s[1] for s in st], float)
    if my:
        t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.concatenate([Y[:, None], A.reshape(len(Y), -1)], 1), axis=0), axis=1) ** .5)]); f = PchipInterpolator(t, np.concatenate([Y[:, None], A.reshape(len(Y), -1)], 1)); q = np.unique(np.concatenate([np.linspace(a, b, my + 1) for a, b in zip(t[:-1], t[1:])])); V = f(q); Y, A = V[:, 0], V[:, 1:].reshape(len(q), *A.shape[1:])
    return loft([[(x, y, z) for x, z in half(p, k, sharp)] for y, p in zip(Y, A)], mat, name)
def Rx(o, a, at): return rot(o, 'X', a, at)
def wheel(x, y, r=33, w=22, hub='gm', ring=True, seg=28, spokes=7, side=1): # 공기저항을 줄인 덮개 바퀴. 바깥면 = x + side*w/2
    T = lathe([(-w / 2, r * .62), (-w / 2, r * .93), (-w * .36, r), (w * .36, r), (w / 2, r * .93), (w / 2, r * .7), (w * .42, r * .66)], 'tyre', (0, r), 'x', seg); D = lathe([(w * .30, r * .67), (w * .44, r * .64), (w * .47, r * .5), (w * .5, r * .2), (w * .44, r * .14), (w * .44, .5)], hub, (0, r), 'x', seg)
    cut(D, [Rx(prism(rp([(-r * .05, r + r * .24), (r * .05, r + r * .24), (r * .13, r + r * .56), (-r * .13, r + r * .56)], 1.2, 2), w * .3, w * .8, 'dark', 'x'), 360 / spokes * i, (0, 0, r)) for i in range(spokes)]); B = None
    os_ = [T, D, B]
    if ring: g = lathe([(w * .455, r * .635), (w * .475, r * .62), (w * .475, r * .6), (w * .455, r * .585)], 'x', (0, r), 'x', seg, caps=False)
    M4 = Matrix.Translation((x, y, 0)) @ (Matrix.Identity(4) if side > 0 else rot4('z', 180)); [add(xf(o, M4)) for o in os_ if o]
    if ring: glow(xf(g, M4), 'rim', 'glow_white')
def grow(sx, sy, sz=1, at=(0, 0, 0)): # 지금 소품에 쌓인 것 모두 늘리기 (얹는 디테일을 붙이기 전에)
    T = Matrix.Translation(at) @ Matrix.Diagonal((sx, sy, sz, 1)) @ Matrix.Translation(-Vector(at)); [xf(o, T) for o in GROUPS[Part.cur]]; [xf(g[3], T) for g in GLOWS if g[0] == Part.cur[0]]
_fvent, _fgroove = fvent, fgroove # 소품에서는 파인 바닥이 표면 아래로 숨지 않게 깊이를 띄운 높이 안으로 (넘으면 테두리만 보임)
def fvent(side, u0, v0, u1, v1, r, mat='dark', d=.45, n=8): return _fvent(side, u0, v0, u1, v1, r, mat, min(d, kit.OFF * .9), n)
def fgroove(side, pts, w=.8, d=.42, *a, **k): return _fgroove(side, pts, w, min(d, kit.OFF * .9), *a, **k)
def lit(side, txt, u, v, h, mat='glow_amber', fnt='Orbitron', lift=.8, **kw): # 빛나는 글자
    o = ftext(side, txt, u, v, h, 'x', fnt, **kw); [L.remove(o) for L in FLOATS.values() if o in L]; n = Vector(sd(side).n) if hasattr(sd(side), 'n') else Vector(SIDES[side][0]); xf(o, Matrix.Translation(n * lift)); return glow(o, 'txt', mat)
def decim(o, k): m = o.modifiers.new('d', 'DECIMATE'); m.ratio = k; return o
VW = [((.62, .74, .34), 1), ((-.66, -.7, .4), 1)]
def pv(path, names=None, W=640, H=520, cols=4, views=VW, fov=26): # 소품마다 앞·뒤 비스듬히 두 장씩 이어 붙인 미리보기
    from prev import gather, render; from PIL import Image, ImageDraw
    ims = []
    for b in names or sorted({k[0] for k in GROUPS}, key=[k[0] for k in GROUPS].index):
        G = gather([b]); T = G[0].reshape(-1, 3); lo, hi = T.min(0), T.max(0); c = (lo + hi) / 2; n = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for k, L in GROUPS.items() if k[0] == b for o in L)
        for d, z in views:
            d = np.array(d, float); d /= np.linalg.norm(d); f = -d; r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); q = T - c; t = math.tan(fov / 2 * D2R); a = W / H; dep = q @ d; R = max((np.abs(q @ r) / (t * a) + dep).max(), (np.abs(q @ u) / t + dep).max()) * 1.06 / z
            im = Image.fromarray((np.clip(render(c + d * R, c, fov, W, H, G=G), 0, 1) * 255).astype(np.uint8)); ImageDraw.Draw(im).text((8, 6), f'{b}  {hi[0]-lo[0]:.0f}x{hi[1]-lo[1]:.0f}x{hi[2]-lo[2]:.0f}  z{lo[2]:.0f}  tri {n}', fill=(255, 255, 255)); ims.append(im)
    rows = -(-len(ims) // cols); S = Image.new('RGB', (W * min(cols, len(ims)), H * rows)); [S.paste(im, (W * (i % cols), H * (i // cols))) for i, im in enumerate(ims)]; S.save(path, quality=88)
def run(id, PR, acc='#38bdf8', size=2048, orm=1024, grain=None, fn=None, dens=None, unit=.01, glows=None, ex=None): # PR = {소품 이름: 함수}. python3 props/<묶음>.py <out> [fast|full]
    t0 = time.time(); reset(); accent(acc); kit.OFF = .5; kit.FAR = 3000; out = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else ''; only = os.environ.get('ONLY'); names = [n for n in PR if not only or n in only.split(',')]
    for n in names:
        with Part(n, 'p'): PR[n]()
    print(id, f'{time.time() - t0:.1f}s', flush=True)
    if not mode: return pv(f'{out}/p_{id}.jpg', names, cols=int(os.environ.get('COLS', 4)))
    at = AT
    for i, n in enumerate(names): # 서로 그늘지지 않게 멀찍이 떼어 놓고 구움 (바닥판을 깔아 아래쪽이 자연스럽게 어두워짐)
        at[n] = [(i % 6) * 3000, (i // 6) * 3000]; T = Matrix.Translation((*at[n], 0)); [xf(o, T) for G in (GROUPS, FLOATS) for k, L in G.items() if k[0] == n for o in L]; [xf(g[3], T) for g in GLOWS if g[0] == n]
        if n not in NOFLOOR: mesh([(at[n][0] + x * 900, at[n][1] + y * 900, -1.5) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], 'dark', 'floor')
    GRAIN.update({'k': .55, 'bevel': .8, 'edge': 1.6, 'ao': 34, **(grain or {})})
    def dn(c, n, nm): b = nm.split('|')[0]; f = (dens or {}).get(b, 1); return f * (fn(b, c - Vector((*at[b], 0)), n) if fn else 1) * (.35 if c.z < 3 and n.z < -.7 and b not in NOFLOOR else 1)
    process_kinds('p_' + id, out, size, lambda m: 'paint' if m.startswith('pt') else 'body', acc, fast=mode == 'fast', ext=1.4, fn=dn, orm=orm, info={'at': at, 'unit': unit, 'glow': glows or {}, **(ex or {})})
NOFLOOR = set() # 땅에 놓이지 않는 소품
JOINT = {}      # 이어 붙이는 소품: {이름: [(축, 자리)]} — 맞닿는 면은 안 보이므로 버림
def _low(**kw):
    low = _low0(**kw)
    for k, o in low.items():
        J = JOINT.get(k[0])
        if not J: continue
        m = o.data; n = len(m.polygons); C = np.empty(n * 3); N = np.empty(n * 3); m.polygons.foreach_get('center', C); m.polygons.foreach_get('normal', N); C = C.reshape(-1, 3) - (*AT.get(k[0], (0, 0)), 0); N = N.reshape(-1, 3); d = np.zeros(n, bool)
        for a, v in J: d |= (np.abs(C[:, a] - v) < .06) & (np.abs(N[:, a]) > .99)
        b = bmesh.new(); b.from_mesh(m); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in np.nonzero(d)[0]], context='FACES'); b.to_mesh(m); b.free()
    return low
import bake, bmesh; _low0 = bake.low_objects; bake.low_objects = _low; AT = {}
