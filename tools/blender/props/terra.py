# 먼 땅 묶음 (1 = 1m, x 오른쪽 · y 앞 · z 위): 풀 언덕 hillA/B · 바위산 mtnA/B · 모래 언덕 duneA/B · 탁상 바위산 mesaA/B
# 높이 그림을 만들어 빗물로 깎고(골짜기), 위에서 내려다본 그림 한 장에 색·결을 담음. python3 props/terra.py <out> [seed 이름들]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bpy, json, math, time, numpy as np, cv2; from numba import njit; from PIL import Image
out = sys.argv[1]; S = 2048; C = 682; M = 342; os.makedirs(out, exist_ok=True); t0 = time.time()
def lin(h): c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)
def st(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def vn(n, f, seed): # 값 잡음 (부드럽게 이어짐)
    r = np.random.default_rng(seed); k = int(math.ceil(f)) + 3; g = r.normal(0, 1, (k, k)).astype(np.float32); y = np.linspace(1, 1 + f, n, dtype=np.float32); X, Y = np.meshgrid(y, y); return cv2.remap(g, X, Y, cv2.INTER_CUBIC)
def fbm(n, f, seed, o=5, g=.5): return sum(vn(n, f * 2 ** i, seed * 31 + i) * g ** i for i in range(o))
def ridge(n, f, seed, o=5, g=.5): # 뾰족한 능선
    s, w = 0, 1.
    for i in range(o): v = (1 - np.abs(vn(n, f * 2 ** i, seed * 17 + i)) * .9) ** 2; s = s + v * w * g ** i; w = np.clip(v * 1.4, 0, 1)
    return s
@njit(fastmath=True, cache=True)
def erode(H, drops, seed, ero=.35, dep=.28, life=46): # 물방울이 흘러내리며 깎고 쌓음
    np.random.seed(seed); n = H.shape[0]; F = np.zeros((n, n), np.float32)
    for _ in range(drops):
        x = np.random.random() * (n - 5) + 2; y = np.random.random() * (n - 5) + 2; dx = dy = 0.; v = 1.; w = 1.; s = 0.
        for k in range(life):
            i, j = int(x), int(y); u, q = x - i, y - j; a, b, c, d = H[j, i], H[j, i + 1], H[j + 1, i], H[j + 1, i + 1]; gx = (b - a) * (1 - q) + (d - c) * q; gy = (c - a) * (1 - u) + (d - b) * u; h = (a * (1 - u) + b * u) * (1 - q) + (c * (1 - u) + d * u) * q
            dx = dx * .06 - gx * .94; dy = dy * .06 - gy * .94; L = math.hypot(dx, dy)
            if L < 1e-7: break
            dx /= L; dy /= L; x += dx; y += dy
            if x < 2 or y < 2 or x > n - 4 or y > n - 4: break
            i2, j2 = int(x), int(y); u2, q2 = x - i2, y - j2; h2 = (H[j2, i2] * (1 - u2) + H[j2, i2 + 1] * u2) * (1 - q2) + (H[j2 + 1, i2] * (1 - u2) + H[j2 + 1, i2 + 1] * u2) * q2; dh = h2 - h; cap = max(-dh, .012) * v * w * 5; F[j, i] += w
            if s > cap or dh > 0:
                m = min(dh, s) if dh > 0 else (s - cap) * dep; s -= m; H[j, i] += m * (1 - u) * (1 - q); H[j, i + 1] += m * u * (1 - q); H[j + 1, i] += m * (1 - u) * q; H[j + 1, i + 1] += m * u * q
            else:
                m = min((cap - s) * ero, -dh); s += m; tw = 0.
                for jj in range(-2, 3):
                    for ii in range(-2, 3): tw += max(0., 2.4 - math.hypot(ii - u, jj - q))
                for jj in range(-2, 3):
                    for ii in range(-2, 3): H[j + jj, i + ii] -= m * max(0., 2.4 - math.hypot(ii - u, jj - q)) / tw
            v = math.sqrt(max(0., v * v - dh * 4)); w *= .98
    return F
def mask(n, seed, a=.55, b=.97, amp=.10): # 가장자리로 갈수록 0
    y, x = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1; r = np.hypot(x, y) + fbm(n, 2.6, seed, 3) * amp; return 1 - st(a, b, r), x, y, np.arctan2(y, x)
def up(a, n=C): return cv2.resize(a.astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)
def mix(a, b, t): return a + (b - a) * t[..., None]
def slope(H, d): gy, gx = np.gradient(H, d); return np.hypot(gx, gy), gx, gy
def hill(seed, R, h, wood=0): # 풀로 덮인 언덕: 골짜기, 군데군데 바위
    m, x, y, th = mask(M, seed, .05, .96, .13); H = m ** 1.25 * (1 + .16 * fbm(M, 2.2, seed + 1, 4)) + m * .10 * ridge(M, 3.2, seed + 2, 4); H = H / H.max() * h / (2 * R / M); F = erode(H := H.astype(np.float32), 26000, seed, .24); H = cv2.GaussianBlur(H, (0, 0), 1.1) * (2 * R / M); d = 2 * R / C; F = up(np.log1p(cv2.GaussianBlur(F, (0, 0), .8))); Hs = up(H); rock = st(.55, 1.15, up(fbm(M, 5, seed + 5, 4))) * st(.28, .75, Hs / h)
    D = fbm(C, 26, seed + 7, 5, .55) * .16 + rock * ridge(C, 22, seed + 8, 4) * .75; H1 = Hs + D * np.clip(Hs, 0, 1); s, *_ = slope(cv2.GaussianBlur(H1, (0, 0), 1.2), d); a = fbm(C, 6, seed + 9, 5); b = fbm(C, 40, seed + 10, 4)
    g = mix(lin('#7a9f4e'), lin('#5d8840'), st(-.8, .9, a)); g = mix(g, lin('#a3a75f'), st(.5, 1.6, fbm(C, 9, seed + 11, 4)) * .6); g = mix(g, lin('#43692f'), st(2.2, 4.4, F) * .55); g = mix(g, lin('#7d6b4b'), st(.62, .95, s) * .5); rk = mix(lin('#9b968a'), lin('#75716a'), st(-.8, .8, b)); k = np.clip(rock * 1.25 * st(.2, .6, s) + st(1.35, 1.9, s), 0, 1); col = mix(g, rk, k) * (1 + .12 * b)[..., None]; return H1, H, col, .95 - .06 * k
def mtn(seed, R, h): # 바위산: 아래는 숲, 위는 눈
    m, x, y, th = mask(M, seed, .10, .98, .12); H = m ** .9 * (.40 + .62 * ridge(M, 2.8, seed + 1, 6, .5)) + m ** 1.8 * .35; H = H / H.max() * h / (2 * R / M); F = erode(H := H.astype(np.float32), 90000, seed, .34, .25, 60); H = H * (2 * R / M); d = 2 * R / C; F = up(np.log1p(cv2.GaussianBlur(F, (0, 0), .8))); Hs = up(H); z = Hs / h; b = fbm(C, 34, seed + 4, 5, .6); D = ridge(C, 26, seed + 3, 5, .55) * 1.5 * st(.2, .5, z) + b * .25; H1 = Hs + D * np.clip(Hs * .3, 0, 1); s, gx, gy = slope(cv2.GaussianBlur(H1, (0, 0), 1.), d); a = fbm(C, 7, seed + 6, 5)
    rk = mix(lin('#8d8a86'), lin('#5f5d5c'), st(-.9, .9, b + .5 * np.sin(H1 * .55 + a))); rk = mix(rk, lin('#a59d8f'), st(2.5, 4.6, F) * .6); wd = mix(lin('#4d6b3d'), lin('#3b5732'), st(-.7, .7, fbm(C, 60, seed + 8, 2))); gr = mix(lin('#7c8f50'), lin('#94935a'), st(-.6, .9, a)); q = z + a * .045; col = mix(wd, gr, st(.26, .36, q)); col = mix(col, rk, np.clip(st(.62, .95, s) * st(.12, .3, q) + st(.40, .55, q), 0, 1)); sn = st(.50, .64, q + b * .03) * (1 - .8 * st(1.5, 2.5, s)) + st(.36, .5, q) * st(3., 4.6, F) * .6; col = mix(col, lin('#eef3f8'), np.clip(sn, 0, 1)); return H1, H, col * (1 + .08 * b)[..., None], .92 - .3 * np.clip(sn, 0, 1)
def dune(seed, R, h): # 바람에 쓸린 모래 언덕: 한쪽은 완만하고 한쪽은 가파름
    def f(p, k=.70): p = p % 1; q = np.where(p < k, p / k, (1 - p) / (1 - k)); return np.where(p < k, q ** 1.35, q ** .92)
    def Hf(n):
        m, x, y, th = mask(n, seed, .20, .96, .06); w = fbm(n, 1.7, seed + 1, 2, .4); w2 = fbm(n, 2.6, seed + 2, 2, .4); p = x * 1.02 + .20 * y + .17 * w + .62; A = f(p); B = f(p * 2.6 + .3 + .20 * w2 + y * .5); return m ** 1.2 * h * (.16 + .84 * A * (1 + .14 * w2) + .13 * B), m, x, y, w
    H, *_ = Hf(M); H = cv2.GaussianBlur(H.astype(np.float32), (0, 0), .7); d = 2 * R / C; H1, m, x, y, w = Hf(C); H1 = cv2.GaussianBlur(H1.astype(np.float32), (0, 0), 1.); s, gx, gy = slope(H1, d); lee = st(.42, .62, s) * (gx < 0); r = np.sin((x * R + 3.2 * w + .55 * vn(C, 14, seed + 5)) * 2 * np.pi / 2.3); D = (r * .05 + vn(C, 60, seed + 6) * .02) * (1 - lee * .85) * st(0, .06, m); H1 = H1 + D
    a = fbm(C, 5, seed + 7, 5); col = mix(lin('#dcbc88'), lin('#cda771'), st(-.9, .9, a)); col = mix(col, lin('#edd3a4'), st(.55, 1., H1 / h) * .7); col = mix(col, lin('#c1996a'), lee * .45); return H1, H, col * (1 + .022 * r + .03 * vn(C, 120, seed + 8))[..., None], np.full_like(H1, .96)
def mesa(seed, R, h, tops): # 층층이 깎인 탁상 바위산
    y, x = np.mgrid[0:M, 0:M] / (M - 1) * 2 - 1; w = fbm(M, 3.4, seed, 5, .55) * .055 + ridge(M, 6, seed + 1, 3) * .022; H = np.zeros((M, M))
    for cx, cy, rx, ry, a, z in tops: X, Y = (x - cx) * math.cos(a) + (y - cy) * math.sin(a), -(x - cx) * math.sin(a) + (y - cy) * math.cos(a); r = np.hypot(X / rx, Y / ry) + w * 3.2; k = 1 - r; H = np.maximum(H, z * (.40 * st(-1.25, .0, k) ** 1.5 + .30 * st(-.06, .10, k) + .05 * st(.10, .22, k) + .20 * st(.22, .32, k) + .05 * st(.32, .9, k)))
    H = H * (1 - st(.80, .97, np.hypot(x, y))) * h / (2 * R / M); F = erode(H := H.astype(np.float32), 9000, seed, .16, .3, 30); H = H * (2 * R / M); d = 2 * R / C; Hs = up(H); b = fbm(C, 30, seed + 3, 5, .6); s0, *_ = slope(Hs, d); D = ridge(C, 30, seed + 4, 4, .55) * .8 * st(.5, 1.4, s0) + b * .10; H1 = Hs + D * np.clip(Hs * .2, 0, 1); s, *_ = slope(cv2.GaussianBlur(H1, (0, 0), 1.), d); a = fbm(C, 6, seed + 6, 4)
    L = [lin(c) for c in ('#b56a42', '#c98052', '#a3583a', '#d79a6a', '#b87048', '#e0b184', '#a86040')]; q = (H1 + a * .5) / h * 15; i = np.floor(q).astype(int) % 7; f = st(.72, 1, q % 1); A = np.array(L); rk = A[i] * (1 - f[..., None]) + A[(i + 1) % 7] * f[..., None]; sand = mix(lin('#d6b27e'), lin('#c69862'), st(-.8, .8, a)); k = st(.50, .85, s); col = mix(sand, rk, k); col = mix(col, lin('#d2a26d'), st(.80, .92, H1 / h) * (1 - k) * .8); return H1, H, col * (1 + .10 * b)[..., None], np.full_like(H1, .95)
T = {'hillA': (70, lambda: hill(3, 70, 24)), 'hillB': (70, lambda: hill(8, 70, 20)), 'mtnA': (130, lambda: mtn(5, 130, 84)), 'mtnB': (130, lambda: mtn(12, 130, 66)), 'duneA': (60, lambda: dune(2, 60, 16)), 'duneB': (60, lambda: dune(7, 60, 13)), 'mesaA': (90, lambda: mesa(4, 90, 52, [(-.06, .02, .40, .30, .3, 1.), (.46, -.30, .13, .11, 0, .82)])), 'mesaB': (90, lambda: mesa(9, 90, 44, [(.10, .06, .27, .24, .8, 1.), (-.34, -.12, .22, .17, .2, .74), (-.52, .30, .07, .07, 0, .66)]))}
TREES = {}; fbm_ = lambda x, y: math.sin(x * 2.1 + 1.7 * math.sin(y * 1.3)) + .6 * math.sin(y * 2.7 + x)
COL = np.zeros((S, S, 3), np.float32); NRM = np.zeros((S, S, 3), np.float32); NRM[..., 2] = 1; ORM = np.ones((S, S, 3), np.float32); ORM[..., 2] = 0; bpy.ops.wm.read_factory_settings(use_empty=True); sun = np.array([-.55, .45, .62]); sun /= np.linalg.norm(sun); view = []; mt = bpy.data.materials.new('k_body'); at = {}
for k, (n, (R, f)) in enumerate(T.items()):
    H1, H, col, ro = f(); d = 2 * R / C; ox, oy = (k % 3) * (C + 1), (k // 3) * (C + 1); Hl = up(H); gy, gx = np.gradient(H1 - Hl, d); s, sx, sy = slope(Hl, d); c = 1 / (1 + s * s); N = np.dstack([-gx * c, -gy * c, np.ones_like(gx)]); N /= np.linalg.norm(N, axis=2, keepdims=True)
    ao = 1.; [ao := ao * (1 - np.clip((cv2.GaussianBlur(H1.astype(np.float32), (0, 0), q) - H1) / (q * d) * 1.5, 0, .5)) for q in (2, 6, 18)]; col = col * (.55 + .45 * ao)[..., None]
    COL[oy:oy + C, ox:ox + C] = col[::-1]; NRM[oy:oy + C, ox:ox + C] = N[::-1]; ORM[oy:oy + C, ox:ox + C, 0] = ao[::-1]; ORM[oy:oy + C, ox:ox + C, 1] = np.clip(ro, .3, 1)[::-1] # 그림 위쪽 = +y
    g = 171; q = np.linspace(0, M - 1, g); X, Y = np.meshgrid(q, q); Z = cv2.remap(cv2.GaussianBlur(H.astype(np.float32), (0, 0), .8), X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR); P = np.stack([(X / (M - 1) * 2 - 1) * R, (Y / (M - 1) * 2 - 1) * R, Z - .7], -1).reshape(-1, 3); idx = np.arange(g * g).reshape(g, g); Fc = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); Fc = Fc[(P[Fc][:, :, 2].max(1) > -.45)]
    us, inv = np.unique(Fc, return_inverse=True); P = P[us]; Fc = inv.reshape(-1, 4); me = bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in P], [], [tuple(map(int, v)) for v in Fc]); uv = me.uv_layers.new(name='u'); li = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', li); U = np.stack([(ox + .5 + (P[:, 0] / R * .5 + .5) * (C - 1)) / S, 1 - (oy + .5 + (1 - (P[:, 1] / R * .5 + .5)) * (C - 1)) / S], -1); uv.data.foreach_set('uv', U[li].ravel()); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.materials.append(mt); me.update(); at[n] = [k * 400, 0]; o = bpy.data.objects.new(f'{n}|p|b', me); o.location = (k * 400, 0, 0); bpy.context.scene.collection.objects.link(o)
    if n.startswith('hill'): # 나무를 심을 자리 (게임에서 전나무를 세움)
        r = np.random.default_rng(k + 5); L = []; sm = slope(Hl, d)[0]
        while len(L) < 42:
            i, j = r.integers(60, C - 60, 2); x, y = (i / (C - 1) * 2 - 1) * R, (j / (C - 1) * 2 - 1) * R
            if Hl[j, i] > 1.5 and sm[j, i] < .62 and fbm_(x * .03 + k * 9, y * .03) > -.15 and all(math.hypot(x - a, y - b) > 3.4 for a, b, _ in L): L.append((round(float(x), 1), round(float(y), 1), round(float(Hl[j, i]) - .9, 1)))
        TREES[n] = [[x, z, -y] for x, y, z in L]
    s1, a1, b1 = slope(H1, d); nn = np.dstack([-a1, -b1, np.ones_like(a1)]); nn /= np.linalg.norm(nn, axis=2, keepdims=True); view.append((srgb(col * (.28 * ao[..., None] + 1.0 * np.clip(nn @ sun, 0, 1)[..., None] * 1.1)) * 255).astype(np.uint8)[::-1]); print(n, f'높이 {H1.max():.0f}m 가파름 {np.percentile(s1, 95):.2f} {time.time() - t0:.0f}s', flush=True)
V = np.zeros((C * 2, C * 4, 3), np.uint8); [V.__setitem__((slice((i // 4) * C, (i // 4 + 1) * C), slice((i % 4) * C, (i % 4 + 1) * C)), v) for i, v in enumerate(view)]; Image.fromarray(V).resize((1600, 800), Image.LANCZOS).save(f'{out}/p_terra.jpg', quality=90)
Image.fromarray((srgb(COL) * 255 + .5).astype(np.uint8)).save(f'{out}/p_terra_col.png'); Image.fromarray(((NRM * .5 + .5) * 255 + .5).clip(0, 255).astype(np.uint8)).save(f'{out}/p_terra_nrm.png'); Image.fromarray((ORM * 255 + .5).clip(0, 255).astype(np.uint8)).resize((1024, 1024), Image.BOX).save(f'{out}/p_terra_orm.png')
json.dump({'at': at, 'unit': 1, 'acc': '#38bdf8', 'err': {'*': 2.2}, 'trees': TREES}, open(f'{out}/p_terra.json', 'w')); bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=f'{out}/p_terra.blend'); [setattr(o, 'location', (0, 0, 0)) or o.data.transform(__import__('mathutils').Matrix.Translation((*at[o.name.split('|')[0]], 0))) for o in bpy.context.scene.objects]; bpy.context.view_layer.update(); bpy.ops.export_scene.gltf(filepath=f'{out}/p_terra_mesh.glb', export_format='GLB', export_yup=False, export_apply=True); print(f'끝 {time.time() - t0:.0f}s')
