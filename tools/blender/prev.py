# 굽기 전 빠른 미리보기 (재질 색 + 간단한 조명, 소프트웨어 렌더)
import numpy as np, math
from numba import njit, prange
from kit import *
from bake import SPEC, lin
import kit
@njit(cache=True)
def _ras(P, N, C, S, W, H, zb, img):
    for k in range(P.shape[0]):
        a, b, c = P[k, 0], P[k, 1], P[k, 2]
        if a[2] <= 0 or b[2] <= 0 or c[2] <= 0: continue
        x0 = max(0, int(min(a[0], b[0], c[0]))); x1 = min(W - 1, int(max(a[0], b[0], c[0])) + 1); y0 = max(0, int(min(a[1], b[1], c[1]))); y1 = min(H - 1, int(max(a[1], b[1], c[1])) + 1)
        d = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        if abs(d) < 1e-9: continue
        ia, ib, ic = 1 / a[2], 1 / b[2], 1 / c[2]
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                u = ((x + .5 - a[0]) * (c[1] - a[1]) - (y + .5 - a[1]) * (c[0] - a[0])) / d; v = ((b[0] - a[0]) * (y + .5 - a[1]) - (b[1] - a[1]) * (x + .5 - a[0])) / d
                if u < -1e-5 or v < -1e-5 or u + v > 1 + 1e-5: continue
                iz = ia + u * (ib - ia) + v * (ic - ia)
                if iz > zb[y, x]:
                    zb[y, x] = iz
                    for q in range(3): img[y, x, q] = C[k, q]
                    for q in range(3): img[y, x, 3 + q] = (N[k, 0, q] * (1 - u - v) + N[k, 1, q] * u + N[k, 2, q] * v)
                    img[y, x, 6] = S[k, 0]; img[y, x, 7] = S[k, 1]; img[y, x, 8] = S[k, 2]
def gather(bones=None):
    T, NN, C, S = [], [], [], []
    def put(o, mats=None):
        me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles)
        if not n: return
        v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); i = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('vertices', i); m = np.empty(n, np.int32); me.loop_triangles.foreach_get('material_index', m)
        t = v[i].reshape(-1, 3, 3); nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9
        names = [x.name.split('.')[0] for x in me.materials] or ['poly']
        if mats: names = [mats] * len(names)
        cols, sp = [], []
        for q in names:
            s = SPEC.get(q); 
            if s: cols.append(lin(s['col'])[:3]); sp.append((s['r'], s['m'], 0))
            else: cols.append((.2, 1, .75)); sp.append((.5, 0, 1))
        T.append(t); NN.append(np.repeat(nn[:, None], 3, 1)); C.append(np.array(cols)[m]); S.append(np.array(sp)[m])
    for D in (GROUPS, FLOATS):
        for (b, c), L in D.items():
            if (bones and b not in bones) or (not bones and b == 'shell'): continue
            for o in L: put(o)
    for b, c, n, o, m in GLOWS:
        if (bones and b not in bones) or (not bones and b == 'shell'): continue
        put(o, 'lens' if 'lens' in n else m)
    return np.concatenate(T).astype(np.float64), np.concatenate(NN).astype(np.float64), np.concatenate(C).astype(np.float64), np.concatenate(S).astype(np.float64)
GC = [.15, .9, .6]  # 미리보기에서 빛나는 부품 색
def shade(img, zb, bg=(.125, .145, .17)):
    c = img[..., :3]; n = img[..., 3:6]; r = img[..., 6:7]; m = img[..., 7:8]; e = img[..., 8:9]; hit = (zb > 0)[..., None]
    def L(d): d = np.array(d) / np.linalg.norm(d); return (n @ d)[..., None]
    dif = .42 + .34 * L((0, 0, 1)) + .75 * np.maximum(0, L((-.55, -.35, 1))) + .16 * np.maximum(0, L((.8, -.6, .3)))
    spec = np.maximum(0, L((-.35, -.75, .75))) ** (2 / (r ** 2 + .03)) * (.5 - r * .4) + np.maximum(0, L((.2, -.9, .25))) ** 6 * .12
    o = c * dif * (1 - m * .45) + spec * (c * m + (1 - m) * .16) * 2 + m * c * .35 * (.5 + .5 * L((0, -.3, 1))) + e * np.array(GC)
    o = np.where(hit, o, np.array(bg)); o = np.clip(o, 0, 1); return np.where(o <= .0031308, o * 12.92, 1.055 * o ** (1 / 2.4) - .055)
def render(cam, look, fov, w, h, up=(0, 0, 1), ss=2, G=None, ortho=None):
    T, N, C, S = G; W, H = w * ss, h * ss; cam = np.array(cam, float); f = np.array(look, float) - cam; f /= np.linalg.norm(f); r = np.cross(f, up); r /= np.linalg.norm(r); u = np.cross(r, f)
    d = T - cam; X, Y, Z = d @ r, d @ u, d @ f
    if ortho: s = W / ortho; P = np.stack([W / 2 + X * s, H / 2 - Y * s, 1e4 / (1e4 + Z) * 0 + 1 / (1 + np.maximum(Z, 0) * 1e-3)], -1); P[..., 2] = 1 + np.maximum(Z, 0) * 1e-3
    else: s = H / 2 / math.tan(fov * math.pi / 360); zz = np.maximum(Z, 1e-3); P = np.stack([W / 2 + X / zz * s, H / 2 - Y / zz * s, np.where(Z > 8, Z, -1)], -1)
    zb = np.zeros((H, W)); im = np.zeros((H, W, 9)); _ras(P, N, C, S, W, H, zb, im)
    o = shade(im, zb); return o.reshape(h, ss, w, ss, 3).mean((1, 3))
def preview(path, views=('hip', 'L', 'q', 'ql'), w=900, h=506, bones=None, extra=()):
    """hip 게임 허리 시점 · L/R/T 옆·위 · q 오른쪽 앞 3/4 · ql 왼쪽 뒤 3/4"""
    from PIL import Image
    G = gather(bones); V = G[0].reshape(-1, 3); mn, mx = V.min(0), V.max(0); ctr = (mn + mx) / 2; sz = mx - mn; ims = []
    for v in list(views) + list(extra):
        if v == 'hip': # 소총 허리 자세: 총 뼈가 카메라에서 (130,-140,-250), 1.5°·4°·-3°
            p = INFO.get('hip', (130, -170, 220)); c = np.array([-p[0], -p[2], -p[1]], float); a = -4 * D2R; R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
            f = np.array([math.sin(4 * D2R), math.cos(4 * D2R), -math.sin(1.5 * D2R)]); im = render(c, c + f * 100, 54, w, h, G=G)
        elif v in ('L', 'R', 'T', 'B'): d = {'L': (-1, 0, 0), 'R': (1, 0, 0), 'T': (0, 0, 1), 'B': (0, 0, -1)}[v]; im = render(ctr + np.array(d) * 900, ctr, 20, w, h, up=(0, 0, 1) if v in 'LR' else (-1, 0, 0) if v == 'T' else (1, 0, 0), G=G, ortho=sz[1] * 1.04 if sz[1] / w > (sz[2] if v in 'LR' else sz[0]) / h else (sz[2] if v in 'LR' else sz[0]) * 1.06 * w / h)
        else:
            if isinstance(v, str): d = {'q': (.75, .55, .35), 'ql': (-.62, -.62, .42), 'qf': (-.6, .72, .3), 'back': (-.25, -1, .3)}[v]; at = ctr; R_ = np.linalg.norm(sz) * .5
            else: d, at, R_ = v
            d = np.array(d, float); d /= np.linalg.norm(d); dist = R_ / math.tan(13 * D2R); im = render(np.array(at) + d * dist * (1.0 if not isinstance(v, str) else .8), at, 26, w, h, G=G)
        ims.append(im)
    cols = 2 if len(ims) > 1 else 1; rows = (len(ims) + cols - 1) // cols; S = np.zeros((rows * h, cols * w, 3)) + .1
    for i, im in enumerate(ims): S[(i // cols) * h:(i // cols + 1) * h, (i % cols) * w:(i % cols + 1) * w] = im
    Image.fromarray((S * 255).astype(np.uint8)).save(path, quality=88)
