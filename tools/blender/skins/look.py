# 스킨 전용 총 빠른 미리보기: python3 look.py <출력.jpg> <열> <raw.glb[:L|R|q|ql|fp|T]> …   (게임 셰이더 없이 색만 흉내)
import sys, os, re, json, struct, math
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
import numpy as np
from PIL import Image, ImageDraw
from numba import njit
@njit(cache=True)
def ras(P, N, C, W, H, zb, im):
    for k in range(P.shape[0]):
        a, b, c = P[k, 0], P[k, 1], P[k, 2]
        if a[2] <= 0 or b[2] <= 0 or c[2] <= 0: continue
        x0 = max(0, int(min(a[0], b[0], c[0]))); x1 = min(W - 1, int(max(a[0], b[0], c[0])) + 1); y0 = max(0, int(min(a[1], b[1], c[1]))); y1 = min(H - 1, int(max(a[1], b[1], c[1])) + 1); d = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        if abs(d) < 1e-9: continue
        ia, ib, ic = 1 / a[2], 1 / b[2], 1 / c[2]
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                u = ((x + .5 - a[0]) * (c[1] - a[1]) - (y + .5 - a[1]) * (c[0] - a[0])) / d; v = ((b[0] - a[0]) * (y + .5 - a[1]) - (b[1] - a[1]) * (x + .5 - a[0])) / d
                if u < -1e-5 or v < -1e-5 or u + v > 1 + 1e-5: continue
                iz = ia + u * (ib - ia) + v * (ic - ia)
                if iz > zb[y, x]:
                    zb[y, x] = iz; w = 1 - u - v
                    for q in range(3): im[y, x, q] = N[k, 0, q] * w + N[k, 1, q] * u + N[k, 2, q] * v
                    for q in range(4): im[y, x, 3 + q] = C[k, 0, q] * w + C[k, 1, q] * u + C[k, 2, q] * v
def lin(h): c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); return np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../public/skinfx.js')).read(); PAL = {m[0]: [lin(x) for x in re.findall(r"'(#[0-9a-f]{6})'", m[1])] + [float(re.findall(r'[\d.]+', m[1].split("'")[-1])[0])] for m in re.findall(r"^  (\w+): D\(\d+, (.*?)\),", src, re.M)}
def load(f):
    d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20 + n]); B = d[28 + n:]; T = {5126: np.float32, 5121: np.uint8, 5125: np.uint32}; W = {'VEC3': 3, 'VEC4': 4, 'SCALAR': 1}; O = []
    A = lambda i: (lambda a, v: np.frombuffer(B, T[a['componentType']], a['count'] * W[a['type']], v['byteOffset']).reshape(a['count'], -1))(J['accessors'][i], J['bufferViews'][J['accessors'][i]['bufferView']])
    for nd in J['nodes']:
        p = J['meshes'][nd['mesh']]['primitives'][0]; i = A(p['indices']).ravel(); O.append((A(p['attributes']['POSITION'])[i].reshape(-1, 3, 3) * 1000., A(p['attributes']['NORMAL'])[i].reshape(-1, 3, 3), A(p['attributes']['COLOR_0'])[i].reshape(-1, 3, 4) / 255., nd['extras']))
    return O, J['scenes'][0]['extras']
def shot(f, view, w, h, ss=2):
    O, info = load(f); sk = info['skin']; pal = PAL.get(sk, PAL['desert']); a, b, c, fr, t, g, hh, gi = pal[:8]; O = [q for q in O if q[3]['bone'] != 'shell']; T, N, C = [np.concatenate([q[i] for q in O]).astype(np.float64) for i in range(3)]; V = T.reshape(-1, 3); mn, mx = V.min(0), V.max(0); ctr = (mn + mx) / 2; sz = mx - mn; W, H = w * ss, h * ss
    if view == 'G': cam = np.array([700., 26, 170]); ctr = np.array([0., 26, -6]); d = 0; up = (0, 0, 1); ortho = 215 * w / h  # 손잡이 둘레 확대
    elif view in 'LRTB' or view == 'LL':
        d = {'L': (-1, 0, 0), 'R': (1, 0, 0), 'T': (0, 0, 1), 'B': (0, 0, -1)}[view[0]]; up = (0, 0, 1) if view in 'LR' else (1, 0, 0); cam = ctr + np.array(d) * 900.; hv = sz[2] if view in 'LR' else sz[0]; ortho = max(sz[1] * 1.03, hv * 1.06 * w / h)
    elif view == 'fp': p = (130, 170, 220) if sz[1] > 380 else (88, 122, 255); cam = np.array([-p[0], -p[2], p[1]], float); ctr = cam + np.array([math.sin(4 * math.pi / 180), math.cos(4 * math.pi / 180), -math.sin(1.5 * math.pi / 180)]) * 100; ortho = None; fov = 54; up = (0, 0, 1)
    else: d = np.array({'q': (.75, .6, .3), 'ql': (-.72, -.5, .4), 'qf': (-.6, .72, .25)}[view]); d /= np.linalg.norm(d); fov = 24; cam = ctr + d * np.linalg.norm(sz) * .5 / math.tan(fov / 2 * math.pi / 180) * .84 * max(.5, min(1, 1.5 * h / w)); ortho = None; up = (0, 0, 1)
    fw = np.array(ctr, float) - cam; fw /= np.linalg.norm(fw); r = np.cross(fw, up); r /= np.linalg.norm(r); u = np.cross(r, fw); q = T - cam; X, Y, Z = q @ r, q @ u, q @ fw
    if ortho: s = W / ortho; P = np.stack([W / 2 + X * s, H / 2 - Y * s, np.maximum(Z, 1)], -1)
    else: s = H / 2 / math.tan(fov * math.pi / 360); zz = np.maximum(Z, 1e-3); P = np.stack([W / 2 + X / zz * s, H / 2 - Y / zz * s, np.where(Z > 8, Z, -1)], -1)
    zb = np.zeros((H, W)); im = np.zeros((H, W, 7)); ras(P, N, C, W, H, zb, im); hit = zb > 0; n = im[..., :3]; n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9; ao, ed, id_, rn = [im[..., 3 + k] for k in range(4)]; mid = np.clip((id_ * 255 / 16).astype(int), 0, 12)
    mix = lambda p, q, k: p + (q - p) * k; col = np.array([mix(a, b, .25), fr * 1.6 + .004, t, b, c, g * .5, hh * .5, fr * .5 + .006, mix(mix(a, g, .4), np.ones(3), .25), np.array([.32, .33, .35]), np.array([.004] * 3), np.array([.78, .68, .5]), np.array([.01, .03, .07])]); met = np.array([.3, .75, .95, .45, .6, 0, 0, 0, .5, .95, 0, 0, .3]); rg = np.array([.34, .4, .22, .3, .28, .5, .5, .8, .08, .25, .9, .4, .06]); K = col[mid]; m = met[mid][..., None]; ro = rg[mid][..., None]
    e = (ed * np.isin(mid, (0, 1, 3, 4, 12)))[..., None] * .8; K = mix(K, t, e); m = mix(m, .9, e); L = lambda d: (n @ (np.array(d) / np.linalg.norm(d)))[..., None]; ao = (ao ** 1.3)[..., None]
    dif = .30 + .34 * L((0, 0, 1)) + .85 * np.maximum(0, L((-.55, -.35, 1))) + .28 * np.maximum(0, L((.8, .5, .3))); sp = np.maximum(0, L((-.35, -.75, .75))) ** (2 / (ro ** 2 + .03)) * (.6 - ro * .4) + np.maximum(0, L((.4, .5, .55))) ** 14 * .4 + np.maximum(0, L((-.8, .2, .2))) ** 8 * .2
    o = (K * dif * (1 - m * .4) + sp * (K * m + (1 - m) * .2) * 2.2 + m * K * .5 * (.5 + .5 * L((0, -.3, 1)))) * (.25 + .75 * ao) + (np.where((mid == 5)[..., None], g * 1.5, 0) + np.where((mid == 6)[..., None], hh * 1.5, 0)) * (.6 + .4 * ao); o = np.where(hit[..., None], o, np.array([.055, .065, .08])); o = np.clip(o, 0, 1); o = np.where(o <= .0031308, o * 12.92, 1.055 * o ** (1 / 2.4) - .055); return o.reshape(h, ss, w, ss, 3).mean((1, 3))
if __name__ == '__main__':
    out, cols = sys.argv[1], int(sys.argv[2]); L = sys.argv[3:]; w, h = (int(q) for q in os.environ.get('CELL', '760x340').split('x')); rows = (len(L) + cols - 1) // cols; S = Image.new('RGB', (w * cols, h * rows))
    for i, q in enumerate(L):
        f, _, v = q.partition(':'); im = Image.fromarray((shot(f, v or 'L', w, h) * 255).astype(np.uint8)); ImageDraw.Draw(im).text((6, 4), os.path.basename(f).split('.')[0] + ' ' + v, fill=(200, 210, 220)); S.paste(im, ((i % cols) * w, (i // cols) * h))
    S.save(out, quality=88)
