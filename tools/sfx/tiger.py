# 맹호(기계 호랑이 타이탄)의 소리 다섯 가지를 만듦 → public/sounds/skin_tiger_{maul,snarl,chuff,purr,swat}.wav
# python3 tools/sfx/tiger.py [출력 폴더]
# 목소리 = 거친 성대 떨림(고르지 않은 맥 + 숨소리) × 시간에 따라 움직이는 입 모양(울림 봉우리). 모두 계산으로 만든 소리
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, stft, istft
SR = 32000; rng = np.random.default_rng(23); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/sounds')
T = lambda d: np.arange(int(SR * d)) / SR; NZ = lambda t: rng.standard_normal(len(t))
def bp(x, lo, hi, n=2): return sosfilt(butter(n, [lo / (SR / 2), min(hi, SR * .48) / (SR / 2)], 'band', output='sos'), x)
def curve(t, P): return np.interp(t, [p[0] for p in P], [p[1] for p in P])
def smooth(x, ms): k = max(1, int(SR * ms / 1000)); w = np.hanning(k + 2)[1:-1]; return np.convolve(np.pad(x, (k, k), 'edge'), w / w.sum(), 'same')[k:-k]
def wob(t, ms, a): q = smooth(NZ(t), ms); return 1 + a * q / (np.abs(q).max() + 1e-9)
def room(x, d=.9, mix=.3, lo=120, hi=2600):
    t = T(d); ir = bp(NZ(t), lo, hi) * np.exp(-t * 6 / d) * np.minimum(1, t / .012); ir /= np.sqrt((ir ** 2).sum()); w = fftconvolve(x, ir); y = np.zeros(len(w)); y[:len(x)] += x; return y + mix * w
def folds(t, f, rough=.5, sub=.4): # 성대: 맥마다 세기가 다르고, 두 번에 한 번 세지는 거친 떨림
    ph = np.cumsum(f) / SR; n = np.floor(ph).astype(int); u = ph - n; A = 1 + rough * rng.uniform(-1, 1, n.max() + 2); A *= 1 + sub * (np.arange(len(A)) % 2 * 2 - 1); p = np.exp(-u * 7) - .35 * np.exp(-((u - .55) / .16) ** 2); return A[n] * p, np.exp(-u * 4) * A[n]
def mouth(x, t, F, tilt=0.0): # F: [(가운데 Hz 곡선, 폭 Hz, 세기)] 시간에 따라 움직이는 울림
    f, tt, Z = stft(x, SR, nperseg=1024, noverlap=768); H = np.full(Z.shape, .02)
    for P, bw, g in F: c = np.interp(tt, [p[0] for p in P], [p[1] for p in P]); H += g / (1 + ((f[:, None] - c[None]) / bw) ** 2)
    H *= (1 + f[:, None] / 300) ** -tilt; return istft(Z * H, SR, nperseg=1024, noverlap=768)[1][:len(x)]
def save(n, x, rms):
    x = x - x.mean(); x = sosfilt(butter(2, 38 / (SR / 2), 'high', output='sos'), x); x = x / np.abs(x).max()
    for _ in range(6): x = np.tanh(x * rms / np.sqrt((x ** 2).mean())); x /= np.abs(x).max()
    f = int(SR * .03); x[-f:] *= np.linspace(1, 0, f); x[:64] *= np.linspace(0, 1, 64); wavfile.write(f'{OUT}/skin_tiger_{n}.wav', SR, (x * 29000).astype(np.int16)); print(n, round(len(x) / SR, 2), 's')
# 포효: 낮게 차올라 '우어아앙' 하고 터졌다가 그르렁 꺼짐
t = T(1.3); f = smooth(curve(t, [(0, 58), (.1, 92), (.24, 148), (.5, 136), (.8, 98), (1.05, 66), (1.3, 46)]), 24) * wob(t, 9, .11) * wob(t, 40, .05); e = curve(t, [(0, 0), (.06, .5), (.17, 1), (.55, .95), (.85, .5), (1.1, .22), (1.3, 0)])
v, g = folds(t, f, .55, .34); am = 1 - .45 * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(curve(t, [(0, 30), (.3, 38), (.9, 27), (1.3, 20)]) * wob(t, 60, .15)) / SR)); src = np.tanh(2.2 * v) * am + bp(NZ(t), 180, 7000) * (g * .5 + .16) * curve(t, [(0, .4), (.2, .8), (.6, .9), (1.3, .5)])
y = mouth(src, t, [([(0, 260), (.18, 560), (.55, 620), (.9, 420), (1.3, 280)], 95, 1.0), ([(0, 720), (.2, 1080), (.55, 1180), (1.0, 820), (1.3, 700)], 150, .8), ([(0, 2100), (.3, 2500), (1.3, 2000)], 300, .34), ([(0, 3600), (1.3, 3300)], 600, .16), ([(0, 110), (1.3, 90)], 70, .9)], .12)
sub = np.sin(2 * np.pi * np.cumsum(f * .5) / SR) * .22; save('maul', room(np.tanh(1.6 * y / np.abs(y).max() * 2) * e + sub * e, 1.1, .34), .31)
# 이를 드러냄: 짧고 날카로운 '크르앗' + 쉿 하는 숨
t = T(.62); f = smooth(curve(t, [(0, 74), (.12, 118), (.3, 104), (.62, 62)]), 14) * wob(t, 7, .16); e = curve(t, [(0, 0), (.05, .8), (.16, 1), (.36, .6), (.62, 0)]); v, g = folds(t, f, .7, .45)
src = np.tanh(2.6 * v) * (1 - .6 * (.5 + .5 * np.sin(2 * np.pi * 33 * t * wob(t, 50, .2)))) + bp(NZ(t), 500, 9000) * (g * .8 + .1); y = mouth(src, t, [([(0, 420), (.15, 700), (.62, 380)], 110, .9), ([(0, 1300), (.15, 1650), (.62, 1200)], 190, .9), ([(0, 2900), (.62, 2600)], 420, .55), ([(0, 130), (.62, 100)], 70, .5)])
save('snarl', room(np.tanh(3 * y / np.abs(y).max()) * e, .6, .2), .22)
# 콧김(프루스텐): 입술을 떨며 '프르르' 하는 반가운 소리 — 짧은 바람 다섯 번
t = T(.52); y = np.zeros(len(t))
for i, s in enumerate((.01, .062, .116, .176, .244)): q = np.clip(t - s, 0, None); a = (.75, 1, .9, .62, .36)[i]; y += a * (t > s) * np.minimum(1, q / .005) * (bp(NZ(t), 160, 1500) * np.exp(-q * 52) + .35 * bp(NZ(t), 1500, 5200) * np.exp(-q * 80) + .5 * np.sin(2 * np.pi * 88 * q) * np.exp(-q * 44))
save('chuff', room(y, .4, .16), .17)
# 그르렁: 들숨과 날숨으로 높이가 바뀌는 낮은 떨림
t = T(1.15); f = curve(t, [(0, 24), (.5, 27), (.58, 21.5), (1.15, 23)]) * wob(t, 50, .05); ph = np.cumsum(f) / SR; n = np.floor(ph).astype(int); u = ph - n; A = 1 + .35 * rng.uniform(-1, 1, n.max() + 2); k = A[n] * np.minimum(1, u / .05) * np.exp(-u * 5.2); y = bp(NZ(t), 90, 620) * k * 1.3 + np.sin(2 * np.pi * 74 * t) * k * .7 + bp(NZ(t), 700, 2600) * k * .22
save('purr', y * curve(t, [(0, 0), (.12, 1), (.46, .9), (.54, .5), (.64, .95), (.95, .75), (1.15, 0)]), .17)
# 앞발·이빨: 휙 하는 바람 뒤에 콱 물리는 소리
t = T(.4); q = np.clip(t - .07, 0, None); on = t > .07; w = bp(NZ(t), 500, 3600) * curve(t, [(0, 0), (.05, .55), (.08, .2), (.4, 0)]); th = on * np.sin(2 * np.pi * np.cumsum(curve(t, [(0, 200), (.07, 200), (.12, 78), (.4, 50)])) / SR) * np.exp(-q * 17) * 1.4; c = on * bp(NZ(t), 800, 6000) * np.exp(-q * 120) * 1.5; r = on * sum(a * np.sin(2 * np.pi * fr * q) * np.exp(-q * d) for fr, a, d in ((530, .42, 34), (1240, .34, 30), (2310, .28, 28), (3720, .14, 40)))
save('swat', room(w + th + c + r * .8, .4, .18), .20)
