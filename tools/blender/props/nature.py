# 나무·덤불·풀: 잎가지를 실제 모양으로 빽빽하게 만들어 그림(색·투명·법선·그늘)으로 굽고, 그 카드를 가지에 붙여 나무를 세움
# python3 props/nature.py <out> [atlas] → p_nature_{col,orm,nrm}.png, p_nature_raw.json, p_nature.blend. 그다음 node nature.mjs <out> <assets>
# 단위 m, y 위. 꼭짓점 색 pm = (그늘, 줄기 흔들림, 잎 팔랑임, 인스턴스 색 입힘)
import sys, os, json, math, time; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, cv2
from numba import njit
from PIL import Image
OUT = sys.argv[1]; S = 2048; SS = 3; R = np.random.default_rng(7)
T = {'leafA': (0, 0, 680, 680), 'leafB': (684, 0, 1364, 680), 'bush': (1368, 0, 2048, 680), 'firA': (0, 684, 512, 1708), 'firB': (516, 684, 1028, 1708), 'palm': (1032, 684, 1452, 2048),
     'barkA': (1456, 684, 1748, 2048), 'barkB': (1752, 684, 2048, 2048), 'ring': (0, 1712, 512, 2048), 'grass': (516, 1712, 1028, 2048)} # x0, y0, x1, y1 (위가 0)
COL = np.zeros((S, S, 4), np.float32); ORM = np.zeros((S, S, 3), np.float32); NRM = np.zeros((S, S, 3), np.float32); ORM[..., 0] = 1; ORM[..., 1] = .8; NRM[..., 2] = 1

@njit(fastmath=True, cache=True)
def rast(V, A, F, Z, O): # V: (x px, y px, 높이), A: 꼭짓점 값, 높은 것이 위
    H, W = Z.shape; k = A.shape[1]
    for f in range(F.shape[0]):
        a, b, c = F[f, 0], F[f, 1], F[f, 2]; ax, ay, bx, by, cx, cy = V[a, 0], V[a, 1], V[b, 0], V[b, 1], V[c, 0], V[c, 1]; d = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        if abs(d) < 1e-9: continue
        x0, x1, y0, y1 = max(0, int(min(ax, bx, cx))), min(W - 1, int(max(ax, bx, cx)) + 1), max(0, int(min(ay, by, cy))), min(H - 1, int(max(ay, by, cy)) + 1)
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                px, py = x + .5, y + .5; w1 = ((px - ax) * (cy - ay) - (cx - ax) * (py - ay)) / d; w2 = ((bx - ax) * (py - ay) - (px - ax) * (by - ay)) / d; w0 = 1 - w1 - w2
                if w0 < 0 or w1 < 0 or w2 < 0: continue
                z = w0 * V[a, 2] + w1 * V[b, 2] + w2 * V[c, 2]
                if z > Z[y, x]:
                    Z[y, x] = z
                    for i in range(k): O[y, x, i] = w0 * A[a, i] + w1 * A[b, i] + w2 * A[c, i]

class Geo: # 여러 조각을 모으는 통. 값 = 법선 3, u, v, 번호, 종류
    def __init__(s): s.V, s.A, s.F, s.n, s.id = [], [], [], 0, 0
    def add(s, V, N, UV, F, kind=0, new=True):
        if new: s.id += 1
        m = len(V); s.V.append(V); s.A.append(np.concatenate([N, UV, np.full((m, 1), s.id), np.full((m, 1), kind)], 1)); s.F.append(F + s.n); s.n += m
    def out(s): return np.concatenate(s.V), np.concatenate(s.A), np.concatenate(s.F)
def rotm(ax, a): ax = np.asarray(ax, float); ax = ax / np.linalg.norm(ax); c, s_ = math.cos(a), math.sin(a); x, y, z = ax; return np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s_, x * z * (1 - c) + y * s_], [y * x * (1 - c) + z * s_, c + y * y * (1 - c), y * z * (1 - c) - x * s_], [z * x * (1 - c) - y * s_, z * y * (1 - c) + x * s_, c + z * z * (1 - c)]])
def grid_f(r, c): i = np.arange((r - 1) * (c - 1)); a = i // (c - 1) * c + i % (c - 1); return np.concatenate([np.stack([a, a + 1, a + c], 1), np.stack([a + 1, a + c + 1, a + c], 1)])
def norms(P): du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); n = np.cross(du, dv); return n / (np.linalg.norm(n, axis=2, keepdims=True) + 1e-9)
def leaf(g, at, ang, L, W, tilt=0, roll=0, fold=.25, curl=.3, shape=None, r=9, c=7, kind=0): # at = 잎자루 자리, ang = 화면에서 향하는 각(0 = 위)
    t = np.linspace(0, 1, r)[:, None]; u = np.linspace(-1, 1, c)[None]; w = (shape or (lambda t: np.sin(np.pi * np.clip(t, 0, 1) ** .72) ** .85 * (1 - .25 * t)))(t) * W / 2
    P = np.stack([u * w, np.broadcast_to(t * L, (r, c)) * 1., np.abs(u) * w * fold - curl * L * (t - .35) ** 2 * np.ones_like(u)], 2); M = rotm((0, 0, 1), -ang) @ rotm((1, 0, 0), tilt) @ rotm((0, 1, 0), roll)
    P = P @ M.T; N = norms(P); N[N[..., 2] < 0] *= -1; g.add((P + at).reshape(-1, 3), N.reshape(-1, 3), np.stack([np.broadcast_to(u, (r, c)), np.broadcast_to(t, (r, c))], 2).reshape(-1, 2), grid_f(r, c), kind)
def twig(g, P, r0, r1, kind=9, seg=7): # 가는 가지 (반원통)
    P = np.asarray(P, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; s = np.stack([d[:, 1], -d[:, 0], np.zeros(len(P))], 1); s /= np.linalg.norm(s, axis=1, keepdims=True) + 1e-9; a = np.linspace(0, np.pi, seg); rr = np.linspace(r0, r1, len(P))[:, None, None]
    n = np.cos(a)[None, :, None] * s[:, None] + np.sin(a)[None, :, None] * np.array([0, 0, 1.]); g.add((P[:, None] + n * rr).reshape(-1, 3), n.reshape(-1, 3), np.stack(np.meshgrid(np.linspace(-1, 1, seg), np.linspace(0, 1, len(P))), 2).reshape(-1, 2), grid_f(len(P), seg), kind)
def lin(h): c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def fill(rgb, a): # 투명한 곳에도 둘레 색을 번지게 (작게 줄여 볼 때 가장자리가 하얘지지 않게)
    out = rgb * a[..., None]; acc = a.copy(); res = np.where(a[..., None] > .5, rgb, 0); done = (a > .5).astype(np.float32)
    for s in (2, 4, 8, 16, 40, 120, 400):
        b = cv2.GaussianBlur(out, (0, 0), s); w = cv2.GaussianBlur(acc, (0, 0), s); est = b / np.maximum(w, 1e-6)[..., None]; k = np.clip((w > 1e-4).astype(np.float32) - done, 0, 1)[..., None]; res = res * (1 - k) + est * k; done = np.maximum(done, k[..., 0])
    return res
def bake(tile, g, span, pal, ao=(.5, .06), veins=9, rough=.62, base=.5): # span: 카드 폭 m → 타일 폭. 원점 = 타일 아래 가운데
    x0, y0, x1, y1 = T[tile]; W, H = (x1 - x0) * SS, (y1 - y0) * SS; V, A, F = g.out(); V = V.copy(); k = W / span; V[:, 0] = V[:, 0] * k + W / 2; V[:, 1] = H - V[:, 1] * k; Z = np.full((H, W), -9., np.float64); O = np.zeros((H, W, 7), np.float32); rast(V, A.astype(np.float64), F.astype(np.int64), Z, O)
    hit = Z > -8; u, v, idn, kind = O[..., 3], O[..., 4], np.rint(O[..., 5]).astype(int), np.rint(O[..., 6]).astype(int); n = int(A[:, 5].max()) + 1
    q = R.random((n, 4)); P = np.stack([lin(c) for c in pal['leaf']]); i = (q[:, 0] * len(P)).astype(int); j = (q[:, 1] * len(P)).astype(int); lc = P[i] * (1 - q[:, 2:3] * .5) + P[j] * q[:, 2:3] * .5; lc *= (.82 + .36 * q[:, 3:4]); C = lc[idn]
    au = np.abs(u); rib = np.exp(-(u / .07) ** 2) * (1 - .6 * v); C = C * (1 + .55 * rib[..., None]) + np.array([.02, .03, .004]) * rib[..., None]; vn = np.abs(((v * veins - au * 1.9) % 1) - .5) * 2; C *= (.9 + .12 * vn ** .6)[..., None]; C *= (.86 + .22 * v + .1 * au ** 3)[..., None]
    if 'tip' in pal: k_ = np.clip((v - .55) / .45, 0, 1)[..., None] * .55; C = C * (1 - k_) + lin(pal['tip']) * k_
    tw = kind == 9; C[tw] = lin(pal['twig']) * (.75 + .4 * (1 - au[tw]))[..., None]
    zf = np.where(hit, Z, Z[hit].min() if hit.any() else 0).astype(np.float32); s = ao[1] * k; occ = np.zeros_like(zf) # 둘레보다 낮으면 그늘
    for m in (.35, 1, 2.4): bl = cv2.GaussianBlur(zf, (0, 0), max(1, s * m)); occ += np.clip((bl - zf) / (ao[1] * 1.2), 0, 1) / 3
    sh = 1 - ao[0] * np.clip(occ * 1.7, 0, 1); zl, zh = np.percentile(zf[hit], [4, 96]); sh *= base + (1 - base) * np.clip((zf - zl) / (zh - zl + 1e-6), 0, 1) ** .8
    a = cv2.resize(hit.astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); dn = lambda X: cv2.resize((X * hit[..., None]).astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) / np.maximum(a, 1e-3)[..., None]
    nn = O[..., :3].copy(); nn[..., 1] *= 1; COL[y0:y1, x0:x1, :3] = fill(dn(C.astype(np.float32) * (.55 + .45 * sh)[..., None]), a); COL[y0:y1, x0:x1, 3] = a; m = fill(dn(nn), a); m /= np.linalg.norm(m, axis=2, keepdims=True) + 1e-6; NRM[y0:y1, x0:x1] = m
    o = np.stack([sh, np.where(tw, .85, rough + .1 * (1 - vn)), np.zeros_like(sh)], 2).astype(np.float32); ORM[y0:y1, x0:x1] = fill(dn(o), a); print(f'{tile} 덮인 비율 {a.mean():.2f}', flush=True)
def noise(h, w, fy, fx, seed, oct=4, wrap=True): # 가로로 이어지는 잡음
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); amp = 1
    for i in range(oct):
        ny, nx = max(2, int(fy * 2 ** i)), max(2, int(fx * 2 ** i)); g = r.random((ny + 3, nx)).astype(np.float32) * 2 - 1; g = np.concatenate([g, g[:, :3]], 1); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); o += amp * cv2.remap(g, xx / w * nx + .5 * 0, yy / h * ny, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); amp *= .5
    return o
def bark(tile, c0, c1, c2, seed, wide=8, tall=5, deep=1., moss=None): # 세로로 갈라진 나무껍질
    x0, y0, x1, y1 = T[tile]; w, h = x1 - x0, y1 - y0; wx = noise(h, w, 9, 3, seed, 4) * .35; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); A = np.zeros((h, w), np.float32)
    n = noise(h, w, tall * 4, wide * 2, seed + 1, 4); ph = (xx / w + wx * .16) * wide; ridge = np.abs(((ph + n * .22) % 1) - .5) * 2; br = noise(h, w, tall * 9, wide, seed + 2, 3); hgt = np.clip(1 - ridge ** 2.2, 0, 1) * .8 + .25 * n; crack = np.clip((np.abs(br) - .06) / .16, 0, 1); hgt = hgt * (.55 + .45 * crack); hgt = cv2.GaussianBlur(hgt, (0, 0), .8); hgt = (hgt - hgt.min()) / (np.ptp(hgt) + 1e-6)
    f = noise(h, w, 60, 40, seed + 3, 3) * .12; t = np.clip(hgt + f, 0, 1)[..., None]; C = lin(c0) * (1 - t) + lin(c1) * t; t2 = np.clip((noise(h, w, 6, 3, seed + 4, 3) + .1) * 1.2, 0, 1)[..., None] * t; C = C * (1 - t2 * .5) + lin(c2) * t2 * .5
    if moss: k = np.clip((np.mgrid[0:h, 0:w][0] / h - .72) / .28, 0, 1)[..., None] * np.clip(noise(h, w, 12, 6, seed + 5, 4) * 1.4 + .35, 0, 1)[..., None]; C = C * (1 - k * .75) + lin(moss) * k * .75
    gx = (np.roll(hgt, -1, 1) - np.roll(hgt, 1, 1)) * 5 * deep; gy = np.gradient(hgt, axis=0) * 10 * deep; N = np.stack([-gx, gy, np.ones_like(gx)], 2); N /= np.linalg.norm(N, axis=2, keepdims=True); ao = np.clip(.35 + .75 * hgt, 0, 1)
    COL[y0:y1, x0:x1, :3] = C * (.7 + .3 * ao[..., None]); COL[y0:y1, x0:x1, 3] = 1; NRM[y0:y1, x0:x1] = N; ORM[y0:y1, x0:x1] = np.stack([ao, np.full_like(ao, .9), np.zeros_like(ao)], 2)

def clump(tile, n, L, W, pal, seed, stems=5, spread=1.0, shape=None, extra=40, veins=8, rough=.58): # 잎 뭉치: 아래 가운데에서 뻗어 둥근 윤곽을 채움 (폭 1)
    global R; R = np.random.default_rng(seed); g = Geo()
    def row(P, a, n, k=1., q0=.12):
        for k_ in range(n):
            q = q0 + (1 - q0) * (k_ + R.random() * .6) / n; j = min(7.99, q * 8); p = P[int(j)] * (1 - j % 1) + P[int(j) + 1] * (j % 1); s = 1 if k_ % 2 else -1; leaf(g, p + np.array([0, 0, R.uniform(-.04, .08)]), a + s * R.uniform(.5, 1.1) * (1.15 - .7 * q), L * k * R.uniform(.78, 1.12) * (1 - .12 * q), W * k * R.uniform(.85, 1.1), R.uniform(-.5, .35), R.uniform(-.5, .5), fold=R.uniform(.12, .4), curl=R.uniform(.1, .5), shape=shape)
        leaf(g, P[-1] + np.array([0, 0, .04]), a + R.normal(0, .2), L * k, W * k, R.uniform(-.3, .2), 0, shape=shape)
    for i in range(stems):
        a = (i / (stems - 1) - .5) * 2 * spread + R.normal(0, .05); ln = .84 * math.cos(a) ** .8 * R.uniform(.93, 1.04); t = np.linspace(0, 1, 9)[:, None]; b = a * (1 + .18 * t); P = np.concatenate([np.sin(b) * t * ln, .02 + np.cos(b) * t * ln, .10 * np.sin(t * 2.4) + (i % 2) * .03], 1); twig(g, P, .008, .003); row(P, a, n)
        for q, sg in ((3, 1), (5, -1)): c = a + sg * R.uniform(.45, .7); l2 = ln * .34; Q = P[q] + np.concatenate([np.sin(c) * t * l2, np.cos(c) * t * l2, .02 * t], 1); twig(g, Q, .004, .002); row(Q, c, max(3, n // 3), .92, .3)
    for k in range(extra): # 사이를 메우는 낮은 잎
        r_, th = .43 * math.sqrt(R.random()), R.random() * 6.283; x, y = r_ * math.sin(th), .47 + r_ * math.cos(th); leaf(g, np.array([x, y, -.06 + R.uniform(-.03, .03)]), math.atan2(x, y) + R.normal(0, .6), L * R.uniform(.8, 1.1), W, R.uniform(-.4, .4), R.uniform(-.5, .5), shape=shape)
    bake(tile, g, 1.06, pal, veins=veins, rough=rough)
def fir(tile, pal, seed, L=1.9, W=.95, n=12): # 전나무 가지: 가운데 줄기에서 성글게 갈라진 잔가지마다 바늘잎
    global R; R = np.random.default_rng(seed); g = Geo(); twig(g, [(.03 * math.sin(t * 4), t * L * .95, .05 * math.sin(t * 3)) for t in np.linspace(0, 1, 12)], .018, .004); nd = lambda t: (1 - t ** 3) * np.minimum(1, t * 8 + .4)
    def needles(P, ln, w0, dens=.0105):
        P = np.asarray(P); m = max(6, int(np.linalg.norm(np.diff(P, axis=0), axis=1).sum() / dens))
        for i in range(m):
            q = i / (m - 1) * (len(P) - 1); a = min(len(P) - 2, int(q)); p = P[a] + (P[a + 1] - P[a]) * (q - a); d = P[a + 1] - P[a]; an = math.atan2(d[0], d[1]); k = 1 - .35 * (i / m) ** 2
            for s in (-1, 1): leaf(g, p + np.array([0, 0, .006]), an + s * R.uniform(.55, 1.0) * (1 - .6 * (i / m) ** 3), ln * k * R.uniform(.75, 1.15), w0, R.uniform(-.35, .5), 0, fold=.5, curl=.1, shape=nd, r=4, c=3)
            if i % 2 == 0: leaf(g, p + np.array([0, 0, .016]), an + R.normal(0, .25), ln * k * .75, w0, R.uniform(.2, .7), 0, fold=.5, curl=.1, shape=nd, r=4, c=3)
    def spray(b, an, l, z, dep): # 잔가지 하나 + 그 옆가지
        q = np.linspace(0, 1, 6); cv = R.uniform(-.25, .25); P = [(b[0] + math.sin(an + cv * x) * l * x, b[1] + math.cos(an + cv * x) * l * x, z + .03 * x - .07 * x * x) for x in q]; twig(g, P, .006 if dep else .004, .002); needles(P, .078 if dep else .066, .0112)
        if dep and l > .16:
            for x, sg in ((.34, 1), (.40, -1), (.64, 1), (.70, -1)): i = int(x * 5); f = x * 5 - i; c = [P[i][k] * (1 - f) + P[i + 1][k] * f for k in range(3)]; spray(c, an + sg * R.uniform(.6, .85), l * (.46 - .28 * x) * R.uniform(.8, 1.15), z + .01, 0)
    for i in range(n):
        t = .05 + .87 * i / (n - 1); ln = W * .52 * (1 - t) ** .60 + .07; ln *= min(1, .50 + t * 3.0)
        for s in (-1, 1): y = (t + (s > 0) * .035 + R.uniform(-.012, .012)) * L * .95; spray((.03 * math.sin(t * 4), y, 0), s * (1.08 - .42 * t) + R.normal(0, .07), ln * R.uniform(.74, 1.08), .05 * math.sin(t * 3), 1)
    needles([(.03 * math.sin(y * 4), y * L * .95, .05 * math.sin(y * 3) + .01) for y in np.linspace(.05, 1, 14)], .08, .0112); bake(tile, g, W * 1.04, pal, ao=(.6, .03), veins=2, rough=.66, base=.55)
def palmleaf(tile, pal, seed): # 야자 잎: 굵은 잎줄기 + 길고 늘어진 작은잎
    global R; R = np.random.default_rng(seed); g = Geo(); L, W = 3.2, 3.2 * 420 / 1364; twig(g, [(0, t * L * .97, .06 * math.sin(t * 3)) for t in np.linspace(0, 1, 16)], .030, .006); n = 46
    for i in range(n):
        t = .07 + .92 * i / (n - 1); y = t * L * .955; ln = W * .49 * math.sin(math.pi * min(1, .13 + t * .82)) ** .6 * 1.22
        for s in (-1, 1): a = s * (1.12 - .72 * t ** 1.6) + R.normal(0, .035); leaf(g, np.array([s * .012, y + s * .01, .05 + R.uniform(-.02, .02)]), a, ln * R.uniform(.93, 1.05), .062 * (1.05 - .45 * t), R.uniform(-.12, .1), s * .35, fold=.6, curl=.12, shape=lambda t: np.sin(np.pi * np.clip(t * .97 + .03, 0, 1) ** .55) ** .8, r=8, c=5)
    leaf(g, np.array([0, L * .94, .05]), 0, .2, .04, fold=.5, shape=lambda t: 1 - t); bake(tile, g, W, pal, ao=(.5, .05), veins=1, rough=.5, base=.62)
def blades(tile, pal, seed): # 풀잎 포기
    global R; R = np.random.default_rng(seed); g = Geo(); W = .9; H = W * 336 / 512
    for i in range(74):
        x = R.normal(0, .15) * W; a = x / W * 1.7 + R.normal(0, .22); L = R.uniform(.5, .98) * H / max(.8, math.cos(a)); leaf(g, np.array([x * .75, -.01, R.uniform(-.05, .05)]), a, L * .97, R.uniform(.014, .024), R.uniform(-.2, .2), R.uniform(-.6, .6), fold=.5, curl=.25, shape=lambda t: (1 - t) ** .6 * np.minimum(1, .5 + t * 2), r=9, c=3)
    bake(tile, g, W, pal, ao=(.45, .03), veins=1, rough=.6, base=.5)
def rings(tile): # 야자 줄기: 잎이 떨어진 자국 고리
    x0, y0, x1, y1 = T[tile]; w, h = x1 - x0, y1 - y0; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); n = noise(h, w, 8, 6, 31, 4); k = 4; q = (yy / h * k + n * .06 + .05 * np.sin(xx / w * 6.283 * 3)) % 1; hgt = np.clip(1 - q, 0, 1) ** 1.4 * .8 + .2 * np.clip(noise(h, w, 10, 60, 33, 3) + .4, 0, 1); hgt = cv2.GaussianBlur(hgt, (0, 0), 1); t = np.clip(hgt, 0, 1)[..., None]; C = lin('#5a442f') * (1 - t) + lin('#b39a78') * t; C *= (.9 + .2 * noise(h, w, 30, 60, 35, 2))[..., None]
    gx = (np.roll(hgt, -1, 1) - np.roll(hgt, 1, 1)) * 4; gy = (np.roll(hgt, -1, 0) - np.roll(hgt, 1, 0)) * 4; N = np.stack([-gx, gy, np.ones_like(gx)], 2); N /= np.linalg.norm(N, axis=2, keepdims=True); ao = np.clip(.4 + .7 * hgt, 0, 1); COL[y0:y1, x0:x1, :3] = C; COL[y0:y1, x0:x1, 3] = 1; NRM[y0:y1, x0:x1] = N; ORM[y0:y1, x0:x1] = np.stack([ao, np.full_like(ao, .88), np.zeros_like(ao)], 2)
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)
def bleed():
    for k, (x0, y0, x1, y1) in T.items():
        if k in ('barkA', 'barkB', 'ring'): continue
        for A, w0 in ((COL, 3), (NRM, 3)):
            c = A[y0:y1, x0:x1, :3].copy(); a = (COL[y0:y1, x0:x1, 3] > .55).astype(np.float32); acc = c * a[..., None]; out = c.copy(); ok = a > 0
            for sg in (1, 2, 4, 8, 16, 32, 64, 128):
                b, d = cv2.GaussianBlur(acc, (0, 0), sg), cv2.GaussianBlur(a, (0, 0), sg); m = ~ok & (d > .02); out[m] = b[m] / d[m][:, None]; ok |= m
            out[~ok] = acc.reshape(-1, 3).sum(0) / max(1, a.sum()); A[y0:y1, x0:x1, :3] = out
        a = COL[y0:y1, x0:x1, 3] > .5; print(k, '평균 색', (COL[y0:y1, x0:x1, :3][a].mean(0)).round(3))
def atlas():
    G1 = dict(leaf=['#4f8f34', '#5f9f3c', '#3f7f33', '#74ad48'], twig='#5c4530'); G2 = dict(leaf=['#4a8a3a', '#5b9a42', '#3c7636', '#86b552'], twig='#5c4530'); G3 = dict(leaf=['#558f3c', '#6aa548', '#46803a', '#7fb458'], twig='#5a4632')
    F1 = dict(leaf=['#38693a', '#447a40', '#2d5834', '#558a48'], twig='#6b4c33', tip='#7fae5c'); P1 = dict(leaf=['#4f9038', '#5c9d40', '#447f35'], twig='#8a8a4a'); W1 = dict(leaf=['#6fa03f', '#86b34c', '#5b8d38', '#9dbf5e'], twig='#6b7a3a', tip='#b9cf74')
    ov = lambda t: np.sin(np.pi * np.clip(t, 0, 1) ** .68) ** .72 * (1 - .18 * t); only = os.environ.get('TILES'); J = {'leafA': lambda: clump('leafA', 11, .165, .10, G1, 3, 5, shape=ov, extra=70), 'leafB': lambda: clump('leafB', 12, .145, .085, G2, 11, 6, shape=ov, extra=90), 'bush': lambda: clump('bush', 14, .115, .085, G3, 21, 7, 1.1, shape=lambda t: np.sin(np.pi * np.clip(t, 0, 1) ** .8) ** .6, extra=130),
        'firA': lambda: fir('firA', F1, 5), 'firB': lambda: fir('firB', F1, 9, n=11), 'palm': lambda: palmleaf('palm', P1, 13), 'grass': lambda: blades('grass', W1, 17), 'barkA': lambda: bark('barkA', '#2c2119', '#83694f', '#a08a6c', 41, 7, 5, 1, '#5b7a35'), 'barkB': lambda: bark('barkB', '#2a1c14', '#7a5238', '#a3795a', 53, 9, 9, 1.1), 'ring': lambda: rings('ring')}
    if only: # 일부만 다시 그림 (나머지는 지난번 그림에서)
        c = np.asarray(Image.open(f'{OUT}/p_nature_col.png')).astype(np.float32) / 255; COL[..., 3] = c[..., 3]; COL[..., :3] = np.where(c[..., :3] <= .04045, c[..., :3] / 12.92, ((c[..., :3] + .055) / 1.055) ** 2.4); ORM[:] = np.asarray(Image.open(f'{OUT}/p_nature_orm.png')) / 255; NRM[:] = np.asarray(Image.open(f'{OUT}/p_nature_nrm.png')) / 127.5 - 1
    [f() for k, f in J.items() if not only or k in only.split(',')]
    bleed()
    Image.fromarray((np.dstack([srgb(COL[..., :3]), np.maximum(COL[..., 3], 1.01 / 255)]) * 255 + .5).clip(0, 255).astype(np.uint8)).save(f'{OUT}/p_nature_col.png'); Image.fromarray((ORM * 255 + .5).clip(0, 255).astype(np.uint8)).save(f'{OUT}/p_nature_orm.png'); Image.fromarray(((NRM * .5 + .5) * 255 + .5).clip(0, 255).astype(np.uint8)).save(f'{OUT}/p_nature_nrm.png')

# ── 카드를 붙여 나무 세우기 (m, y 위) ──
class Mesh:
    def __init__(s): s.p, s.n, s.t, s.c, s.i, s.k = [], [], [], [], [], 0
    def add(s, P, N, UV, PM, F): m = len(P); s.p.append(np.asarray(P, float).reshape(-1, 3)); s.n.append(np.asarray(N, float).reshape(-1, 3)); s.t.append(np.asarray(UV, float).reshape(-1, 2)); s.c.append(np.asarray(PM, float).reshape(-1, 4)); s.i.append(np.asarray(F) + s.k); s.k += len(s.p[-1])
    def out(s): N = np.concatenate(s.n); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; return dict(pos=np.concatenate(s.p).round(4).ravel().tolist(), nor=N.round(3).ravel().tolist(), uv=np.concatenate(s.t).round(5).ravel().tolist(), pm=np.concatenate(s.c).clip(0, 1).round(3).ravel().tolist(), idx=np.concatenate(s.i).ravel().astype(int).tolist())
SW = .25 # 흔들림 1 = .25m
def sway(y, k=1.): return np.maximum(0, np.asarray(y) - .8) ** 1.6 * .011 * k / SW
def uvr(tile, u, v): x0, y0, x1, y1 = T[tile]; e = 1.5; return np.stack([(x0 + e + (x1 - x0 - 2 * e) * u) / S, (y1 - e - (y1 - y0 - 2 * e) * v) / S], -1) # u 왼→오, v 아래→위
def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-9)
def card(m, base, up, side, w, h, tile, ctr=None, k=.7, shade=1., fold=0., bend=0., seg=(1, 1), sw=1., flut=1., mir=False, v0=0., sq=1.): # 밑변 가운데 = base. ctr = 덩어리 가운데 (둥글게 보이는 법선). bend = 끝이 처지는 정도
    up, side = unit(up), unit(side); nz = unit(np.cross(side, up)); r, c = seg; v = np.linspace(0, 1, r + 1)[:, None]; u = np.linspace(0, 1, 2 * c + 1 if fold else c + 1)[None]; U, V = np.broadcast_arrays(u, v); x = (U - .5) * w
    P = np.asarray(base, float) + x[..., None] * side + (V * h)[..., None] * up - (np.abs(U - .5) * 2 * fold * w * .5)[..., None] * nz - (bend * h * V ** 2)[..., None] * nz * 0 - np.array([0, 1., 0]) * (bend * h * V ** 2)[..., None]
    N = np.broadcast_to(nz, P.shape).copy()
    if ctr is not None: d = P - np.asarray(ctr, float); d /= np.linalg.norm(d, axis=2, keepdims=True) + 1e-6; s_ = np.sign((d * nz).sum(2, keepdims=True)); N = d * k + N * np.where(s_ == 0, 1, s_) * (1 - k)
    uu = 1 - U if mir else U; F = grid_f(r + 1, U.shape[1])[:, ::-1]; m.add(P, N, uvr(tile, uu, v0 + (1 - v0) * V), np.stack([np.broadcast_to(shade, U.shape), sway(P[..., 1], sw), V * flut, np.ones_like(U)], -1), F)
def tube(m, P, rad, seg, tile, v=(0, 1), sw=1., shade=(1, 1), flare=0., tint=0.): # 줄기·가지
    P = np.asarray(P, float); n = len(P); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); a = unit(np.cross(d[0], [0, 0, 1] if abs(d[0][2]) < .9 else [1, 0, 0])); A = []; [A.append(unit((A[-1] if A else a) - d[i] * np.dot(A[-1] if A else a, d[i]))) for i in range(n)]; A = np.array(A); B = np.cross(d, A); th = np.linspace(0, 2 * np.pi, seg + 1)
    rad = np.asarray(rad, float)[:, None] * (1 + flare * np.exp(-(P[:, 1:2] - P[0, 1]) / .22) * (.75 + .35 * np.cos(th * 5 + .6))[None]); D = np.cos(th)[None, :, None] * A[:, None] + np.sin(th)[None, :, None] * B[:, None]; Q = P[:, None] + D * rad[..., None]; U, V = np.meshgrid(th / (2 * np.pi), np.linspace(v[0], v[1], n)); sh = np.broadcast_to(np.linspace(shade[0], shade[1], n)[:, None], U.shape); F = grid_f(n, seg + 1)
    m.add(Q, D, uvr(tile, U, V), np.stack([sh, sway(Q[..., 1], sw), np.zeros_like(U), np.full_like(U, tint)], -1), F if np.dot(np.cross(D[0, 0] * 0 + (Q[0, 1] - Q[0, 0]), Q[1, 0] - Q[0, 0]), D[0, 0]) > 0 else F[:, ::-1])
def fib(n, r): i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** .5) * i; return np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], 1)
def curve(a, b, n, up=.2, r=None): a, b = np.asarray(a, float), np.asarray(b, float); t = np.linspace(0, 1, n)[:, None]; return a + (b - a) * t + np.array([0, 1., 0]) * np.sin(np.pi * t) * up * np.linalg.norm(b - a) * .5
def broad(lobes, seed, lod, tile=('leafA', 'leafB'), h=3.3, r0=.30): # 활엽수
    R = np.random.default_rng(seed); m = Mesh(); L = np.array(lobes, float); C = L[:, [1, 2, 3]]; C0 = (C * L[:, :1] ** 2).sum(0) / (L[:, 0] ** 2).sum(); top = C[:, 1].max() + 1.; low = C[:, 1].min() - 1.3; K = [(1, .92, 9, 7), (2.6, 1.5, 6, 4), (7.5, 2.5, 4, 3)][lod]
    bx, bz = C0[0] * .35, C0[2] * .35; tr = [(0, -.25, 0), (.0, .35, 0), (bx * .15, 1.1, bz * .2), (bx * .5 + .04, 2.1, bz * .5 - .03), (bx, h, bz)]; tr = tr if lod < 2 else [tr[0], tr[2], tr[4]]; rr = [r0 * 1.12, r0, r0 * .84, r0 * .72, r0 * .55]; rr = rr if lod < 2 else [rr[0], rr[2], rr[4]]; tube(m, tr, rr, K[2], 'barkA', (0, .9), flare=.55 if lod < 2 else .2, shade=(.95, .6))
    if lod < 2:
        for r, x, y, z, _ in L[:6 if lod else 9]: tube(m, curve((bx * .8, h * .80 + R.uniform(-.25, .15), bz * .8), (x * .8, y - .1, z * .8), 4 if lod == 0 else 3, .10), np.linspace(r0 * .42, r0 * .12, 4 if lod == 0 else 3), 5 if lod == 0 else 3, 'barkA', (.2, .55), shade=(.62, .4))
    for li, (r, x, y, z, sy) in enumerate(L):
        n = max(2, int(round(15.5 * r * r / K[0]))); c = np.array([x, y, z]); D = fib(n, r); D = D @ rotm((0, 1, 0), R.random() * 6.28).T
        for d in D:
            d = unit(d + R.normal(0, .16, 3)); p = c + d * np.array([r, r * sy, r]) * .80
            if lod < 2 and any(np.linalg.norm((p - C[q]) / np.array([1, L[q, 4], 1])) < L[q, 0] * .62 for q in range(len(L)) if q != li): continue
            if p[1] < low + .15: continue
            sz = K[1] * R.uniform(1.05, 1.4) * (.75 + .25 * r); face = R.random() < (.55 if lod < 2 else .75); t = np.cross(d, unit(R.normal(0, 1, 3))); t = unit(t)
            if face: up = unit(np.cross(d, t) * .92 + d * R.uniform(-.1, .45) + np.array([0, .25, 0])); side = unit(np.cross(up, d)) # 바깥을 보는 카드
            else: up = unit(d * .95 + t * .3 + np.array([0, .12, 0])); side = unit(np.cross(up, unit(R.normal(0, 1, 3)))) # 바깥으로 뻗은 카드
            hgt = np.clip((p[1] - low) / (top - low), 0, 1); out = np.clip(np.linalg.norm((p - C0) * [1, 1.1, 1]) / 2.6, 0, 1); sh = (.42 + .40 * hgt ** .9 + .30 * out ** 1.5) * R.uniform(.92, 1.06); card(m, p - up * sz * (.48 if face else .55), up, side, sz, sz, tile[(li + int(R.random() < .3)) % 2], ctr=c * .45 + C0 * .55, k=.82, shade=sh, fold=.30 if lod == 0 else 0, seg=(1, 1), mir=R.random() < .5)
    return m.out()
def conifer(seed, lod, H=6.75, R0=2.15): # 침엽수: 층층이 뻗은 가지. 가지 하나 = 가운데가 접힌 띠
    R = np.random.default_rng(seed); m = Mesh(); tube(m, [(0, -.25, 0), (0, .3, 0), (.02, 2.4, .01), (0, H * .93, 0)] if lod < 2 else [(0, -.2, 0), (0, H * .5, 0)], [.27, .23, .16, .02] if lod < 2 else [.25, .13], [8, 5, 3][lod], 'barkB', (0, 1), flare=.45 if lod < 2 else 0, shade=(.95, .45))
    lv = [13, 9, 5][lod]; y = .95; a0 = R.random() * 6.28
    for i in range(lv):
        t = i / (lv - 1); y = .95 + (H - 1.75) * t ** .93; r = (R0 * (1 - t) ** .86 + .42) * R.uniform(.93, 1.06); nb = [int(round(7 - 3 * t)), int(round(5.4 - 2 * t)), 4 if t < .9 else 3][lod]; a0 += 2.4 * .5
        for k in range(nb):
            a = a0 + k * 2 * np.pi / nb + R.normal(0, .12); el = -.18 + .95 * t ** 1.7 + R.normal(0, .06); d = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)]); side = np.array([-math.sin(a), 0, math.cos(a)]); L = r * R.uniform(.80, 1.14) / math.cos(el) ** .5; w = L * [.60, .82, 1.35][lod] * (1 + .25 * t); up2 = np.cross(side, d); side = unit(side + up2 * (((i + k) % 2) * 2 - 1) * R.uniform(.12, .55))
            seg = (3, 1) if lod == 0 else (2, 1) if lod == 1 else (1, 1); P0 = np.array([0, y + R.uniform(-.17, .17) * (1 - .6 * t), 0]) + d * .05; sh0 = (.62 + .35 * t) * R.uniform(.92, 1.06); q = len(m.p); card(m, P0, d, side, w, L, 'firA' if (i + k) % 2 else 'firB', ctr=(0, y - 1.5 - .4 * (1 - t), 0), k=.62, shade=sh0, fold=.34 if lod == 0 else 0, bend=.16 * (1 - t) + .02, seg=seg, mir=k % 2 == 0)
            V = m.c[q][:, 2]; m.c[q][:, 0] = np.clip(sh0 * (.52 + .55 * V), 0, 1) # 줄기 쪽이 어두움
            if lod == 0 and t < .8: q = len(m.p); card(m, P0 + d * L * .16, d, unit(np.cross(side, d) + side * R.normal(0, .3)), w * .55, L * .80, 'firB' if (i + k) % 2 else 'firA', ctr=(0, y - 1.5 - .4 * (1 - t), 0), k=.75, shade=sh0, bend=.16 * (1 - t) + .02, seg=(2, 1), mir=k % 2 == 1); V = m.c[q][:, 2]; m.c[q][:, 0] = np.clip(sh0 * (.56 + .42 * V), 0, 1)
    if lod < 2:
        for a in (0, 1.57): card(m, (0, H - 1.05, 0), (0, 1, 0), (math.cos(a), 0, math.sin(a)), .62, 1.25, 'firA', ctr=(0, H - 1.9, 0), k=.6, shade=1.)
    else:
        for a in (0, 1.57): card(m, (0, H - 2.4, 0), (0, 1, 0), (math.cos(a), 0, math.sin(a)), 1.5, 2.6, 'firA', ctr=(0, H - 3, 0), k=.6, shade=.95)
    n = [9, 6, 5][lod]; th = np.linspace(0, 2 * np.pi, n + 1); y0, y1 = 1.05, H * .8; P = []; N = []; U = [] # 안쪽을 메우는 어두운 고깔 (하늘이 비치지 않게)
    for yy, rr in ((y0, R0 * .40), (y1, .06)): P += [(math.cos(a) * rr, yy, math.sin(a) * rr) for a in th]; N += [(math.cos(a), .3, math.sin(a)) for a in th]; U += [uvr('firA', .5 + .05 * math.cos(a * 2), .38 + .1 * (yy > 2)) for a in th]
    m.add(P, N, U, np.tile([.30, 0, 0, 1], (len(P), 1)) * np.array([1, 1, 1, 1]), grid_f(2, n + 1)[:, ::-1]); return m.out()
def palm(seed, lod, H=5.6, bend=.55): # 야자수
    R = np.random.default_rng(seed); m = Mesh(); n = [9, 6, 3][lod]; t = np.linspace(0, 1, n); P = np.stack([bend * t * t, -.2 + (H + .2) * t, .12 * np.sin(t * 3)], 1); k = [4, 4, 2][lod]
    for i in range(n - 1): tube(m, P[i:i + 2], [.25 - .10 * t[i] + (.10 if i == 0 else 0), .25 - .10 * t[i + 1]], [10, 7, 4][lod], 'ring', (0, 1), shade=(.75 + .25 * t[i], .8 + .2 * t[i + 1]))
    top = P[-1] + np.array([0, -.03, 0])
    if lod < 2: tube(m, [top + [0, -.55, 0], top + [0, -.15, 0], top + [.02, .32, 0]], [.15, .22, .05], [9, 6][lod], 'palm', (.0, .05), shade=(.55, .9), tint=1)
    fr = [(18, 0), (13, 0), (8, 0)][lod][0]
    for i in range(fr):
        a = i * 2.399 + R.normal(0, .12); u = (i + .5) / fr; el = 1.12 - 1.42 * u + R.normal(0, .06); L = (2.6 + 1.15 * math.sin(math.pi * min(1, .25 + u * .7))) * R.uniform(.94, 1.06) * (1.0 if u < .85 else .85); d = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)]); side = np.array([-math.sin(a), 0, math.cos(a)]); tw = R.normal(0, .22); side = unit(side + np.cross(side, d) * tw); q = len(m.p)
        card(m, top + d * .08, d, side, L * .31 * [1, 1.12, 1.5][lod], L, 'palm', ctr=top - np.array([0, 1.6, 0]), k=.55, shade=.62 + .4 * (1 - u), fold=[.42, .35, 0][lod], bend=.30 + .22 * u, seg=([6, 4, 2][lod], 1), mir=i % 2 == 0, sw=1.); V = m.c[q][:, 2]; m.c[q][:, 0] *= .60 + .45 * V; m.c[q][:, 1] += .35 * V ** 2
    return m.out()
def bush(seed, lod, tile='bush'): # 덤불
    R = np.random.default_rng(seed); m = Mesh(); n = [34, 14, 6][lod]; D = fib(int(n * 1.65), 1); D = [d for d in D if d[1] > -.12][:n]
    for d in D:
        d = unit(d + R.normal(0, .12, 3)); r = np.array([.92, .80, .92]) * R.uniform(.72, .95); p = np.array([0, .30, 0]) + d * r * [1, .9, 1][0]; sz = [.72, 1.05, 1.6][lod] * R.uniform(.9, 1.2); t = unit(np.cross(d, R.normal(0, 1, 3))); face = R.random() < .5
        up = unit(np.cross(d, t) * .7 + d * .5 + np.array([0, .5, 0])) if face else unit(d * .8 + np.array([0, .5, 0])); side = unit(np.cross(up, d if face else R.normal(0, 1, 3))); b = p - up * sz * .6; b[1] = max(b[1], -.12); card(m, b, up, side, sz, sz, tile, ctr=(0, -.15, 0), k=.8, shade=(.50 + .52 * np.clip(p[1] / 1.0, 0, 1)) * R.uniform(.93, 1.06), fold=.3 if lod == 0 else 0, mir=R.random() < .5, sw=0); m.c[-1][:, 1] = np.maximum(0, m.p[-1][:, 1]) * .012 / SW
    return m.out()
def fern(seed, lod): # 고사리 비슷한 낮은 풀 (침엽수 가지 그림을 작게)
    R = np.random.default_rng(seed); m = Mesh(); n = [11, 7, 4][lod]
    for i in range(n): a = i * 2.399; el = 1.0 - .55 * (i / n); d = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)]); L = R.uniform(.55, .85); card(m, (0, -.03, 0), d, (-math.sin(a), 0, math.cos(a)), L * .42, L, 'palm', ctr=(0, -.5, 0), k=.6, shade=.9, fold=.3 if lod == 0 else 0, bend=.45, seg=([3, 2, 1][lod], 1), v0=.35, sw=0)
    return m.out()
def tuft(seed): # 풀 한 포기: 휘어진 풀잎 (그림의 풀잎 하나를 늘려 씀)
    R = np.random.default_rng(seed); m = Mesh()
    for i in range(3): a = i * np.pi / 3 + R.normal(0, .1); w = R.uniform(.62, .74); card(m, (R.normal(0, .05), -.03, R.normal(0, .05)), (R.normal(0, .10), 1, R.normal(0, .10)), (math.cos(a), 0, math.sin(a)), w, w * .62, 'grass', shade=1., sw=0); N = m.n[-1]; N[:] = (0, 1, 0); m.c[-1][:, 1] = m.c[-1][:, 2] * .045 / SW; m.c[-1][:, 0] = .84 + .16 * m.c[-1][:, 2]
    return m.out()
LA = [[1.9, 0, 4.4, 0, .8], [1.4, 1.3, 3.8, .5, .78], [1.32, -1.1, 3.95, -.7, .8], [1.2, .25, 5.45, .3, .78], [1.08, -.35, 3.55, 1.15, .8], [1.0, .9, 4.9, -.9, .8], [.9, -1.2, 5.0, .6, .8]]
LB = [[1.65, .1, 4.9, 0, .9], [1.25, 1.15, 4.0, -.55, .82], [1.2, -1.15, 4.25, .45, .82], [1.1, .15, 3.6, 1.1, .8], [1.15, -.2, 6.1, -.1, .85], [.95, .85, 5.35, .6, .82], [.95, -.75, 5.4, -.8, .82], [.85, -.2, 3.5, -1.15, .8]]
def meshes():
    M = {}
    for l, tag in enumerate(('', '@lo', '@far')):
        M['broadA' + tag] = broad(LA, 3, l); M['broadB' + tag] = broad(LB, 8, l, h=3.5); M['firA' + tag] = conifer(5, l); M['firB' + tag] = conifer(12, l, 7.3, 1.95); M['palmA' + tag] = palm(4, l); M['palmB' + tag] = palm(9, l, 5.6, .9); M['bushA' + tag] = bush(6, l); M['bushB' + tag] = bush(15, l, 'leafB'); M['fern' + tag] = fern(2, l)
    M['tuft'] = tuft(5); json.dump(M, open(f'{OUT}/p_nature_raw.json', 'w')); print(' · '.join(f'{k} {len(v["idx"]) // 3}' for k, v in M.items()))
if __name__ == '__main__':
    t0 = time.time()
    if len(sys.argv) < 3 or 'atlas' in sys.argv[2]: atlas(); print(f'그림 {time.time() - t0:.1f}s', flush=True)
    if len(sys.argv) < 3 or 'mesh' in sys.argv[2]: meshes()
