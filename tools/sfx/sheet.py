# 소리 여러 개를 mp3 한 장에: 맨 앞 0.05초에 자리표('딱')를 넣고, 자리·길이·크기를 돌려줌 (읽는 쪽: public/audio.js 의 clipFile)
import subprocess, numpy as np
from synth import *
def onset(x): e = np.convolve((hp(x, 200) ** 2).sum(1), np.ones(N(.006)), 'same'); r = e[N(.02):] / (np.convolve(e, np.ones(N(.05)) / N(.05), 'same')[:-N(.02)] + e.max() * .02); return float(np.argmax(r * (e[N(.02):] > e.max() * .25)) + N(.02)) / SR # 쇠가 '철컥' 닿는 순간
def sheet(path, L, ch=2, rate='128k', top=1.6, cap=.97, extra=None): # L: [(이름, 소리, 크기 목표 dB)]. 파일에는 크게 담고, 틀 때 크기값으로 되돌림
    X = [np.zeros((N(.12), 2))]; X[0][N(.05)] = .9; at = .12; R = {}; rep = []
    for k, x, db in L:
        x = x if x.ndim == 2 else np.stack([x, x], 1)
        if ch == 1: x = np.repeat(x.mean(1, keepdims=True), 2, 1)
        x = hp(x, 32); g = 10 ** ((db - loud(x)) / 20); pk = np.abs(x).max() * g; x = limit(x * g if pk <= top else x * top * g / pk, cap); q = np.abs(x).max(); gain = max(q, .02) / .97
        R[k] = [round(at, 4), round(len(x) / SR, 4), round(float(gain), 4)] + (extra(k, x) if extra else []); X += [x / gain, np.zeros((N(.06), 2))]; at += len(x) / SR + N(.06) / SR; rep.append((path.split('/')[-1], k, len(x) / SR, loud(x), q, db))
    Y = np.concatenate(X); Y = Y[:, :1] if ch == 1 else Y
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'libmp3lame', '-b:a', rate, *(['-joint_stereo', '1'] if ch == 2 else []), '-map_metadata', '-1', f'{path}.mp3'], input=Y.astype(np.float32).tobytes(), check=True); return R, rep
def unsheet(path, clips): # 구운 mp3 한 장을 다시 낱개 소리로 (크기값까지 되돌림)
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{path}.mp3', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float); t0 = int(np.argmax(np.abs(x[:N(.12), 0]))) - N(.05)
    return {k: x[t0 + int(c[0] * SR):t0 + int((c[0] + c[1]) * SR)] * c[2] for k, c in clips.items()}
