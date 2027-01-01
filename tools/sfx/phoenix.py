# 불사조 구조 스킨의 소리 네 가지를 만듦 → public/sounds/skin_phoenix_{cry,trill,flap,peck}.wav
# python3 tools/sfx/phoenix.py [출력 폴더]
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve
SR = 32000; rng = np.random.default_rng(7); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/sounds')
T = lambda d: np.arange(int(SR * d)) / SR
def bp(x, lo, hi, n=2): return sosfilt(butter(n, [lo / (SR / 2), min(hi, SR * .48) / (SR / 2)], 'band', output='sos'), x)
def curve(t, P): return np.interp(t, [p[0] for p in P], [p[1] for p in P])
def smooth(x, ms): k = max(1, int(SR * ms / 1000)); w = np.hanning(k + 2)[1:-1]; return np.convolve(np.pad(x, (k, k), 'edge'), w / w.sum(), 'same')[k:-k]
def room(x, d=.9, mix=.3, lo=300, hi=5200): # 산골짜기에 퍼지는 울림
    t = T(d); ir = bp(rng.standard_normal(len(t)), lo, hi) * np.exp(-t * 6.2 / d) * np.minimum(1, t / .012); ir /= np.sqrt((ir ** 2).sum()); w = fftconvolve(x, ir); y = np.zeros(len(w)); y[:len(x)] += x; return y + mix * w
def voice(t, f, rough=.25, sub=.0, br=.18): # 새의 울대: 목소리 두 갈래(조금 어긋난 음) + 거친 떨림 + 숨소리
    ph = 2 * np.pi * np.cumsum(f) / SR; am = 1 + rough * np.sin(2 * np.pi * np.cumsum(62 + 9 * smooth(rng.standard_normal(len(t)), 30) * 8) / SR); y = 0
    for k, a in ((1, 1.0), (2, .46), (3, .26), (4, .12), (5, .06)): y = y + a * np.sin(k * ph + .6 * np.sin(ph * .5) * sub) * (k * f < SR * .46)
    y = y + .42 * np.sin(ph * 1.313 + 1.1 * np.sin(ph)); y = np.tanh(1.5 * y * am)
    n = bp(rng.standard_normal(len(t)), 1400, 9000); return y + br * n
def save(n, x, pk=29000, rms=None):
    x = x - x.mean(); x = x / np.abs(x).max()
    if rms: # 소리 크기를 맞추면서 꼭대기는 부드럽게 눌러 줌
        for _ in range(6): x = np.tanh(x * rms / np.sqrt((x ** 2).mean())); x /= np.abs(x).max()
    f = int(SR * .012); x[-f:] *= np.linspace(1, 0, f); wavfile.write(f'{OUT}/skin_phoenix_{n}.wav', SR, (x * pk).astype(np.int16)); print(n, round(len(x) / SR, 2), 's', round(float(np.sqrt((x ** 2).mean())) * pk))
# 외침: 낮게 치고 올라 높이 걸렸다가 길게 떨어짐 (맹금류의 '끼이아—') + 밑에 깔린 불길 + 금빛 종소리
t = T(1.55); f = smooth(curve(t, [(0, 980), (.07, 1900), (.16, 2480), (.42, 2380), (.8, 1960), (1.15, 1500), (1.5, 1120)]), 26) * (1 + .011 * np.sin(2 * np.pi * 7.5 * t) * np.minimum(1, t / .3) + .006 * smooth(rng.standard_normal(len(t)), 9) * 6)
e = curve(t, [(0, 0), (.03, .8), (.12, 1), (.5, .92), (.95, .6), (1.3, .2), (1.5, 0)]); y = voice(t, f, curve(t, [(0, .5), (.2, .22), (1.5, .55)]), .5) * e + .45 * voice(t, f * .5, .5, .8, .05) * e * curve(t, [(0, 1), (.3, .35), (1.5, .6)])
fl = bp(rng.standard_normal(len(t)), 90, 900) * smooth(np.abs(rng.standard_normal(len(t))), 40) * curve(t, [(0, 0), (.12, 1), (.9, .7), (1.5, 0)]) * 1.6
bell = sum(a * np.sin(2 * np.pi * fr * t) * np.exp(-t * d) for fr, a, d in ((1318, .22, 3.2), (1975, .15, 4), (2637, .1, 5), (3951, .05, 7))); save('cry', room(y * .8 + fl * .5 + bell * .7, 1.0, .32), rms=.34)
# 지저귐: 목 안에서 굴리는 부드러운 떨림 (기분 좋을 때)
t = T(.62); f = smooth(curve(t, [(0, 900), (.1, 1250), (.3, 1420), (.5, 1180), (.6, 1000)]), 20) * (1 + .09 * np.sin(2 * np.pi * 27 * t)); e = curve(t, [(0, 0), (.06, 1), (.42, .8), (.6, 0)]) * (.45 + .55 * (.5 + .5 * np.sin(2 * np.pi * 27 * t + .6)) ** 1.5); save('trill', room(voice(t, f, .1, .2, .1) * e, .6, .22), rms=.26)
# 날갯짓: 무거운 바람 + 깃이 스치는 소리 + 불길이 확 번짐
t = T(.52); w = bp(rng.standard_normal(len(t)), 70, 420) * curve(t, [(0, 0), (.07, 1), (.16, .5), (.34, .12), (.5, 0)]) * 2.4; q = bp(rng.standard_normal(len(t)), 1500, 6500) * curve(t, [(0, 0), (.05, .7), (.12, .35), (.3, .05), (.5, 0)]) * (.6 + .4 * np.sin(2 * np.pi * 43 * t)); th = np.sin(2 * np.pi * np.cumsum(curve(t, [(0, 120), (.12, 62), (.5, 48)])) / SR) * curve(t, [(0, 0), (.02, 1), (.14, .25), (.3, 0)]); save('flap', room(w + q * .55 + th * .9, .4, .14, 120, 3000), rms=.24)
# 부리: 딱 + 짧은 쇳소리 (황금 부리)
t = T(.3); c = bp(rng.standard_normal(len(t)), 1200, 7000) * np.exp(-t * 190) * 2.2; r = sum(a * np.sin(2 * np.pi * fr * t) * np.exp(-t * d) for fr, a, d in ((740, .7, 60), (1480, .5, 42), (2890, .5, 26), (4310, .3, 20))); t2 = np.clip(t - .052, 0, None); c2 = bp(rng.standard_normal(len(t)), 900, 5000) * np.exp(-t2 * 160) * (t > .052) * .9; save('peck', room(c + r * .8 + c2, .3, .1), rms=.13)
