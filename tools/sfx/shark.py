# 기계 상어(아쿠아 메카 스톰)의 소리 다섯 가지를 만듦 → public/sounds/skin_aqua_{rumble,clamp,sonar,servo,splash}.wav
# python3 tools/sfx/shark.py [출력 폴더]
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
SR = 32000; rng = np.random.default_rng(11); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/sounds')
T = lambda d: np.arange(int(SR * d)) / SR; NZ = lambda t: rng.standard_normal(len(t))
def bp(x, lo, hi, n=2): return sosfilt(butter(n, [lo / (SR / 2), min(hi, SR * .48) / (SR / 2)], 'band', output='sos'), x)
def curve(t, P): return np.interp(t, [p[0] for p in P], [p[1] for p in P])
def smooth(x, ms): k = max(1, int(SR * ms / 1000)); w = np.hanning(k + 2)[1:-1]; return np.convolve(np.pad(x, (k, k), 'edge'), w / w.sum(), 'same')[k:-k]
def room(x, d=.9, mix=.3, lo=120, hi=2600): # 물속처럼 높은 소리가 먹먹한 울림
    t = T(d); ir = bp(NZ(t), lo, hi) * np.exp(-t * 6 / d) * np.minimum(1, t / .01); ir /= np.sqrt((ir ** 2).sum()); w = fftconvolve(x, ir); y = np.zeros(len(w)); y[:len(x)] += x; return y + mix * w
def bubbles(t, n, lo, hi, a): # 거품: 짧게 올라가는 맑은 음들
    y = np.zeros(len(t))
    for _ in range(n):
        s = rng.uniform(0, t[-1] * .85); f = rng.uniform(lo, hi); d = rng.uniform(.02, .07); q = np.clip(t - s, 0, None); y += (t > s) * np.sin(2 * np.pi * (f * q + f * 2.2 * q ** 2 / d * .25)) * np.exp(-q / d * 3) * np.minimum(1, q / .003) * rng.uniform(.3, 1)
    return y * a
def save(n, x, rms):
    x = x - x.mean(); x = x / np.abs(x).max()
    for _ in range(6): x = np.tanh(x * rms / np.sqrt((x ** 2).mean())); x /= np.abs(x).max()
    f = int(SR * .014); x[-f:] *= np.linspace(1, 0, f); wavfile.write(f'{OUT}/skin_aqua_{n}.wav', SR, (x * 29000).astype(np.int16)); print(n, round(len(x) / SR, 2), 's')
# 으르렁: 낮은 엔진 같은 울음 + 금속 떨림 + 거품
t = T(1.25); f = smooth(curve(t, [(0, 52), (.18, 88), (.5, 78), (.9, 60), (1.25, 44)]), 30) * (1 + .03 * smooth(NZ(t), 14) * 6); ph = 2 * np.pi * np.cumsum(f) / SR; e = curve(t, [(0, 0), (.1, .9), (.4, 1), (.85, .6), (1.25, 0)])
y = sum(a * np.sin(k * ph + .8 * np.sin(ph * .5)) for k, a in ((1, 1), (2, .8), (3, .62), (4, .4), (6, .3), (9, .2), (13, .12))); y = np.tanh(1.9 * y * (1 + .7 * np.sin(2 * np.pi * np.cumsum(curve(t, [(0, 24), (.4, 31), (1.25, 19)])) / SR))); g = bp(NZ(t), 200, 1500) * (.5 + .5 * np.sin(ph * .5)) ** 2
save('rumble', room(y * e + g * e * 1.1 + bubbles(t, 22, 260, 900, .22) * e, .9, .34), .30)
# 강철 턱: 콱 — 낮은 충격 + 이빨이 맞물리는 쇳소리 둘
t = T(.42); q = np.clip(t - .018, 0, None); th = np.sin(2 * np.pi * np.cumsum(curve(t, [(0, 190), (.05, 74), (.42, 46)])) / SR) * np.exp(-t * 15) * 1.5; c = bp(NZ(t), 700, 5200) * (np.exp(-t * 130) + .7 * np.exp(-q * 110) * (q > 0)) * 1.7; r = sum(a * np.sin(2 * np.pi * fr * t) * np.exp(-t * d) for fr, a, d in ((412, .5, 26), (967, .42, 22), (1713, .36, 19), (2836, .25, 24), (4170, .12, 34)))
save('clamp', room(th + c + r * .8, .5, .2), .20)
# 음파: 맑은 '핑' 이 물속으로 퍼져 나감
t = T(1.3); y = (np.sin(2 * np.pi * 1180 * t) + .35 * np.sin(2 * np.pi * 2362 * t) + .5 * np.sin(2 * np.pi * 1174 * t)) * np.exp(-t * 7.5) * np.minimum(1, t / .004); q = np.clip(t - .34, 0, None); y += .28 * np.sin(2 * np.pi * 1150 * t) * np.exp(-q * 7) * (q > 0) * np.minimum(1, q / .03); save('sonar', room(y, 1.4, .5, 600, 2400), .13)
# 등지느러미: 위이잉 + 착착착 세 번 물림
t = T(.5); f = curve(t, [(0, 240), (.1, 620), (.26, 760), (.3, 300), (.5, 200)]); ph = 2 * np.pi * np.cumsum(f) / SR; y = (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(5.02 * ph)) * curve(t, [(0, 0), (.03, .5), (.24, .5), (.3, 0), (.5, 0)]) * .5
for s, a in ((.05, .5), (.15, .65), (.26, 1.1)): q = np.clip(t - s, 0, None); y += (t > s) * a * (bp(NZ(t), 1200, 6500) * np.exp(-q * 170) * 1.5 + sum(b * np.sin(2 * np.pi * fr * q) * np.exp(-q * d) for fr, b, d in ((620, .5, 50), (1490, .4, 42), (3050, .25, 38))))
save('servo', room(y, .35, .14), .15)
# 물보라: 몸이 물을 가르고 솟는 소리
t = T(.95); w = bp(NZ(t), 260, 2600) * curve(t, [(0, 0), (.05, 1), (.16, .8), (.45, .25), (.95, 0)]); h = bp(NZ(t), 2200, 9000) * curve(t, [(0, 0), (.07, .8), (.3, .22), (.95, 0)]) * (.6 + .4 * smooth(np.abs(NZ(t)), 8)); th = np.sin(2 * np.pi * np.cumsum(curve(t, [(0, 130), (.2, 62), (.95, 50)])) / SR) * np.exp(-t * 9)
save('splash', room(w * 1.5 + h * .6 + th * .9 + bubbles(t, 30, 420, 1700, .2) * curve(t, [(0, 0), (.12, 1), (.95, .2)]), .6, .2, 300, 5000), .24)
