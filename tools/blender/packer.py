# UV 조각 채우기: 모양 그대로(구멍 포함) 아래·왼쪽부터 빈틈에 끼워 넣음. 4방향 회전.
import numpy as np, math
from numba import njit, prange

@njit(cache=True)
def _mask(T, h, w, pad):
    m = np.zeros((h, w), np.uint8)
    for k in range(len(T)):
        a, b, c = T[k, 0], T[k, 1], T[k, 2]; d = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); sg = 1.0 if d >= 0 else -1.0
        x0 = max(0, int(min(a[0], b[0], c[0]) - pad)); x1 = min(w - 1, int(max(a[0], b[0], c[0]) + pad)); y0 = max(0, int(min(a[1], b[1], c[1]) - pad)); y1 = min(h - 1, int(max(a[1], b[1], c[1]) + pad))
        ex = np.zeros((3, 3)); P = (a, b, c)
        for e in range(3):
            p, q = P[e], P[(e + 1) % 3]; dx, dy = q[0] - p[0], q[1] - p[1]; L = math.sqrt(dx * dx + dy * dy) + 1e-9; ex[e, 0] = -dy / L * sg; ex[e, 1] = dx / L * sg; ex[e, 2] = -(ex[e, 0] * p[0] + ex[e, 1] * p[1])
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if m[y, x]: continue
                cx, cy = x + .5, y + .5; ok = True
                for e in range(3):
                    if ex[e, 0] * cx + ex[e, 1] * cy + ex[e, 2] < -pad: ok = False; break
                if ok: m[y, x] = 1
    return m
@njit(cache=True)
def _runs(m):
    h, w = m.shape; R = np.zeros((h * w // 2 + h + 1, 3), np.int32); n = 0
    for y in range(h):
        x = 0
        while x < w:
            if m[y, x]:
                s = x
                while x < w and m[y, x]: x += 1
                R[n, 0] = y; R[n, 1] = s; R[n, 2] = x - s; n += 1
            else: x += 1
    return R[:n].copy()
@njit(cache=True)
def _find(nocc, nfree, R, W, H, h, w, ymax):
    """가장 아래(작은 y)·왼쪽 빈자리"""
    n = len(R)
    for y in range(0, min(H - h, ymax) + 1):
        x = 0
        while x <= W - w:
            hit = False
            for k in range(n):
                yy = y + R[k, 0]; s = x + R[k, 1]; c = nocc[yy, s]
                if c < s + R[k, 2]: f = nfree[yy, c]; x = max(x + 1, f - R[k, 1]); hit = True; break
            if not hit: return y, x
    return -1, -1
@njit(cache=True)
def _put(occ, nocc, nfree, m, y, x, W):
    h, w = m.shape
    for r in range(h):
        yy = y + r
        for q in range(w):
            if m[r, q]: occ[yy, x + q] = 1
        a = W; b = W
        for q in range(W - 1, -1, -1):
            if occ[yy, q]: a = q
            else: b = q
            nocc[yy, q] = a; nfree[yy, q] = b
def layout(I, scale, W, pad):
    """I: [(삼각형 [n,3,2], 폭, 높이)] 큰 것부터. → (높이, [(회전, x, y)])"""
    H = W * 3; occ = np.zeros((H, W), np.uint8); nocc = np.full((H, W), W, np.int32); nfree = np.tile(np.arange(W, dtype=np.int32), (H, 1)); out = []; top = 0
    for T, bw, bh in I:
        best = None
        for r in range(4 if max(bw, bh) * scale > 6 else 2):
            t = T * scale
            if r == 1: t = np.stack([bh * scale - t[..., 1], t[..., 0]], -1)
            elif r == 2: t = np.stack([bw * scale - t[..., 0], bh * scale - t[..., 1]], -1)
            elif r == 3: t = np.stack([t[..., 1], bw * scale - t[..., 0]], -1)
            w_, h_ = (bw, bh) if r % 2 == 0 else (bh, bw); w = int(math.ceil(w_ * scale + 2 * pad)); h = int(math.ceil(h_ * scale + 2 * pad))
            if w > W: continue
            m = _mask(t + pad, h, w, pad); R = _runs(m); o = np.argsort(-R[:, 2], kind='stable'); R = R[o]
            y, x = _find(nocc, nfree, R, W, H, h, w, H if best is None else best[0] - h)
            if y >= 0 and (best is None or y + h < best[0] or (y + h == best[0] and x < best[2])): best = (y + h, y, x, r, m)
        if best is None: return 1e9, None
        _put(occ, nocc, nfree, best[4], best[1], best[2], W); top = max(top, best[0]); out.append((best[3], best[2] + pad, best[1] + pad))
    return top, out
def pack(tris, size, px=4, W=512, tries=5):
    """tris: 조각마다 [n,3,2]. → 조각마다 새 [n,3,2] (0~1), 채운 비율"""
    I = []; 
    for t in tris: mn = t.reshape(-1, 2).min(0); mx = t.reshape(-1, 2).max(0); I.append((t - mn, mx[0] - mn[0], mx[1] - mn[1]))
    od = sorted(range(len(I)), key=lambda i: -(max(I[i][1], I[i][2]) + .5 * min(I[i][1], I[i][2]))); J = [I[i] for i in od]
    A = sum(float(np.abs((t[:, 1, 0] - t[:, 0, 0]) * (t[:, 2, 1] - t[:, 0, 1]) - (t[:, 1, 1] - t[:, 0, 1]) * (t[:, 2, 0] - t[:, 0, 0])).sum()) / 2 for t in tris); mxs = max(max(a[1], a[2]) for a in I); pad = px / 2 * W / size
    s = min(W * math.sqrt(.60 / A), (W - 2 * pad - 1) / mxs); lo, hi, res = 0, None, None
    for k in range(tries):
        H, o = layout(J, s, W, pad)
        if H <= W: lo, res = s, (s, o); 
        else: hi = s
        if hi is None: s2 = s * min(1.12, math.sqrt(W / H) * 1.005)
        else: s2 = s * math.sqrt(W / H) if H > W else (lo + hi) / 2
        if res and hi and (lo + hi) / 2 / lo < 1.006: break
        if hi is not None and lo > 0: s2 = min(max(s2, lo * 1.003), hi * .997) if lo < hi else (lo + hi) / 2
        s = min(s2, (W - 2 * pad - 1) / mxs)
    while res is None:
        s *= .94; H, o = layout(J, s, W, pad)
        if H <= W: res = (s, o)
    s, o = res; out = [None] * len(I)
    for i, (r, x, y) in zip(od, o):
        T, bw, bh = I[i]; t = T * s
        if r == 1: t = np.stack([bh * s - t[..., 1], t[..., 0]], -1)
        elif r == 2: t = np.stack([bw * s - t[..., 0], bh * s - t[..., 1]], -1)
        elif r == 3: t = np.stack([t[..., 1], bw * s - t[..., 0]], -1)
        out[i] = (t + np.array([x, y])) / W
    return out, A * s * s / W / W, s * size / W
