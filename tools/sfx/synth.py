# 소리 만드는 연장통 (numpy): 떨림 · 잡음 · 움직이는 거르개 · 두드린 재질 · 뜯은 줄 · 울림 · 포화
import numpy as np
from numba import njit
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; PI2 = 2 * np.pi
def N(d): return max(8, int(SR * d))
def T(d): return np.arange(N(d)) / SR
def cv(d, *P): t = T(d); return np.interp(t, [p[0] * d for p in P], [p[1] for p in P]) # 0~1 시각의 꺾은선
def xp(d, a, b, c=1.0): u = np.linspace(0, 1, N(d)) ** c; return a * (b / a) ** u             # a → b 로 미끄러짐
def ad(d, a=.001, tau=.05, hold=0): t = T(d); return np.minimum(1, t / max(a, 1e-5)) * np.exp(-np.clip(t - a - hold, 0, None) / tau)
def bell(d, p=.4, w=.25): t = np.linspace(0, 1, N(d)); return np.exp(-((t - p) / w) ** 2) * np.minimum(1, (1 - t) / .08) * np.minimum(1, t / .03)
@njit(cache=True)
def _svf(x, f, q, mode):
    a1 = a2 = 0.0; y = np.zeros(len(x))
    for i in range(len(x)):
        g = np.tan(np.pi * min(f[i], 20000.0) / 44100.0); k = 1.0 / q[i]; h = 1.0 / (1.0 + g * (g + k)); v3 = x[i] - a2; v1 = h * (a1 + g * v3); v2 = a2 + g * v1; a1 = 2 * v1 - a1; a2 = 2 * v2 - a2
        y[i] = v2 if mode == 0 else (k * v1 if mode == 1 else x[i] - k * v1 - v2)
    return y
def svf(x, f, q=.7, mode='lp'): n = len(x); return _svf(x.astype(np.float64), np.broadcast_to(np.asarray(f, float), n).copy(), np.broadcast_to(np.asarray(q, float), n).copy(), {'lp': 0, 'bp': 1, 'hp': 2}[mode])
def lp(x, f, n=2): return sosfilt(butter(n, min(f, 21000) / (SR / 2), 'low', output='sos'), x, axis=0)
def hp(x, f, n=2): return sosfilt(butter(n, f / (SR / 2), 'high', output='sos'), x, axis=0)
def bp(x, a, b, n=2): return sosfilt(butter(n, [a / (SR / 2), min(b, 21000) / (SR / 2)], 'band', output='sos'), x, axis=0)
def shelf(x, f, lo=1.0, hi=1.0): l = lp(x, f, 1); return l * lo + (x - l) * hi # 낮은 쪽 · 높은 쪽 세기를 따로
def sat(x, k=2.0): return np.tanh(x * k) / np.tanh(k)
def nrm(x, a=1.0): return x * (a / (np.abs(x).max() + 1e-9))
class Kit:
    def __init__(s, seed): s.r = np.random.default_rng(seed)
    def nz(s, d): return s.r.standard_normal(N(d)) * .33
    def wob(s, d, rate, amt): n = max(4, int(d * rate) + 3); return 1 + amt * np.interp(T(d) * rate, np.arange(n), s.r.uniform(-1, 1, n)) # 느린 흔들림
    def osc(s, f, kind='sin', h=0, pw=.5): # 겹침 잡음이 없게 배음을 더해서 만듦
        ph = np.cumsum(np.asarray(f, float)) / SR
        if kind == 'sin': return np.sin(PI2 * ph)
        fm = np.max(f); K = min(h or 60, max(1, int(17000 / max(fm, 20)))); y = np.zeros(len(ph))
        for k in range(1, K + 1):
            if kind == 'sq' and k % 2 == 0: continue
            a = (1 / k if kind in ('saw', 'sq') else (1 / k ** 2 if k % 2 else 0)); y += a * np.sin(PI2 * k * ph)
        return y * .6
    def sweep(s, d, f0, f1, q=1.2, c=1.0, mode='bp', e=None): y = svf(s.nz(d), xp(d, f0, f1, c), q, mode); return y * (e if e is not None else 1)
    def modal(s, d, fs, taus, amps=None, det=.006, strike=.0006): # 두드린 재질: 높이마다 따로 잦아드는 울림
        t = T(d); y = np.zeros(len(t)); taus = np.broadcast_to(taus, len(fs)); amps = [1 / (i + 1) ** .6 for i in range(len(fs))] if amps is None else amps
        for f, ta, a in zip(fs, taus, amps):
            if f < 19000: y += a * np.sin(PI2 * f * (1 + s.r.uniform(-det, det)) * t + s.r.uniform(0, 1.2)) * np.exp(-t / ta)
        return y * np.minimum(1, t / strike)
    def click(s, d=.004, f=3000): return hp(s.nz(d + .01), f) [:N(d)] * np.exp(-T(d) / (d / 4))
    def tick(s, d, l, f): x = s.click(l, f); return np.pad(x, (0, max(0, N(d) - len(x))))[:N(d)]                     # 길이 d 안의 맨 앞에서만 '틱'
    def pluck(s, d, f, damp=.996, bright=.5): # 뜯은 줄
        n = max(2, int(SR / f)); b = s.r.uniform(-1, 1, n); b = b * bright + np.convolve(b, np.ones(6) / 6, 'same') * (1 - bright); return _ks(b, N(d), damp)
    def fm(s, d, f, ratio, idx, tau): t = T(d); return np.sin(PI2 * f * t + idx * np.exp(-t / (tau * .5)) * np.sin(PI2 * f * ratio * t)) * np.exp(-t / tau) * np.minimum(1, t / .0008)
    def grains(s, d, n, make, spread=1.0, first=0.0): # 알갱이 여러 개를 흩뿌림 (앞쪽에 몰림)
        y = np.zeros(N(d))
        for i in range(n): u = first + (d - first) * s.r.uniform(0, 1) ** (1 + spread); g = make(i, u / d); k = int(u * SR); m = min(len(g), len(y) - k); y[k:k + m] += g[:m] if m > 0 else 0
        return y
    def voice(s, d, f, form, breath=.15): # 울림 봉우리를 지난 떨림: form = [(Hz, 폭, 세기)]
        x = s.osc(f, 'saw', 40) + s.nz(d)[:len(np.atleast_1d(f))] * breath; return sum(a * svf(x, fo, fo / bw, 'bp') for fo, bw, a in form)
    def wide(s, x, w=.35, ms=9): # 한 줄 → 좌우로 퍼진 두 줄 (가운데는 그대로)
        n = N(ms / 1000); ir = s.r.standard_normal(n) * np.exp(-np.arange(n) / (n / 4)); ir /= np.sqrt((ir ** 2).sum()); d = fftconvolve(hp(x, 300), ir)[:len(x)]; return np.stack([x + w * d, x - w * d], 1)
    def room(s, x, tau=.25, mix=.25, damp=5000, pre=.008, lo=180): # 울림: 가까운 벽 몇 번 + 점점 먹먹해지며 퍼지는 꼬리
        if x.ndim == 1: x = np.stack([x, x], 1)
        d = min(3.0, tau * 5); n = N(d); t = np.arange(n) / SR; ir = s.r.standard_normal((n, 2)) * np.exp(-t / tau)[:, None] * np.minimum(1, t / .01)[:, None]; k = lp(ir, damp); m = lp(ir, damp * .35); u = np.clip(t / (tau * 2), 0, 1)[:, None]; ir = hp(k * (1 - u) + m * u * 1.4, lo); ir /= np.sqrt((ir ** 2).sum(0)).mean()
        for _ in range(5): i = int(s.r.uniform(.004, .045) * SR); ir[i, s.r.integers(2)] += s.r.uniform(.15, .4)
        p = N(pre); y = np.zeros((len(x) + n + p, 2)); y[:len(x)] += x
        for c in (0, 1): w = fftconvolve(x[:, c], ir[:, c]); y[p:p + len(w), c] += mix * w
        return y
    def echo(s, x, L, damp=3000): # L: [(늦는 시간, 세기, 좌우 -1~1)]
        if x.ndim == 1: x = np.stack([x, x], 1)
        y = np.zeros((len(x) + N(max(q[0] for q in L)), 2)); y[:len(x)] += x; w = lp(x, damp)
        for t, a, p in L: k = int(t * SR); y[k:k + len(x), 0] += w[:, 0] * a * (1 - max(0, p)); y[k:k + len(x), 1] += w[:, 1] * a * (1 + min(0, p))
        return y
@njit(cache=True)
def _ks(b, n, damp):
    y = np.zeros(n); m = len(b); last = 0.0
    for i in range(n): v = b[i % m]; y[i] = v; w = b[(i + 1) % m]; b[i % m] = damp * (.5 * v + .5 * w)
    return y
def mix(*L): # (소리, 세기[, 늦는 시간]) 들을 겹침. 한 줄과 두 줄을 섞어도 됨
    L = [(q[0], q[1], q[2] if len(q) > 2 else 0) for q in L if q is not None and q[1]]; n = max(len(x) + int(t * SR) for x, _, t in L); y = np.zeros((n, 2))
    for x, a, t in L: k = int(t * SR); y[k:k + len(x)] += (x if x.ndim == 2 else np.stack([x, x], 1)) * a
    return y
def cut(x, d, f=.05): x = x[:N(d)].copy(); k = min(len(x), N(f)); w = np.linspace(1, 0, k) ** 1.5; x[-k:] *= w[:, None] if x.ndim == 2 else w; return x
_K = [butter(2, 90 / (SR / 2), 'high', output='sos')]
def loud(x, win=.12): # 귀에 들리는 크기: 낮은 소리는 덜, 높은 소리는 조금 더 세고 가장 큰 120ms 를 잼
    y = sosfilt(_K[0], x, axis=0); y = y + .58 * hp(y, 1700, 1); p = (y ** 2).sum(1) if y.ndim == 2 else 2 * y ** 2; n = N(win); p = np.concatenate([p, np.zeros(n)]); c = np.cumsum(p); return 10 * np.log10(((c[n:] - c[:-n]).max() / n) / 2 + 1e-12)
def limit(x, top=.97): # 튀는 꼭대기만 부드럽게 누름
    a = np.abs(x).max(1); n = N(.0015); g = np.minimum(1, top / np.maximum(a, 1e-9)); from scipy.ndimage import minimum_filter1d, uniform_filter1d; g = uniform_filter1d(minimum_filter1d(g, n * 2 + 1), n); return np.clip(x * g[:, None], -top, top)
