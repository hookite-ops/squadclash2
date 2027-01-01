# 스킨 세트 전용 소리를 구워 public/sounds/skins/ 에 넣음: <세트>.mp3 (장전·꺼내기·명중·처치·칼) + <세트>_<총>.mp3 (발사 세 가지) + index.json (자리와 크기)
# node tools/sfx/base.mjs <폴더> && python3 tools/sfx/build.py <폴더> [세트 …] [-v]
import sys, os, json, zlib, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
from sets import SETS, G
import sets_b # noqa: F401 (나머지 세트)
def read(D, k, i): return np.fromfile(f'{D}/{k}_{i}.f32', np.float32).reshape(-1, 2).astype(float)
DB = dict(tick=-31, out=-25.5, rack=-23.5, pull=-26, shut=-24, shell=-26, **{'in': -25}) # 장전 소리는 원래보다 조금 더 또렷하게
SUP = {'side': 'side', 'mag': 'side', 'smg': 'smg', 'sr': 'sr', 'hsr': 'sr'}
LEN = {'sr': 1.9, 'hsr': 2.2, 'sg': 1.5, 'dmr': 1.35, 'mag': 1.2}
def onset(x): e = np.convolve((hp(x, 200) ** 2).sum(1), np.ones(N(.006)), 'same'); r = e[N(.02):] / (np.convolve(e, np.ones(N(.05)) / N(.05), 'same')[:-N(.02)] + e.max() * .02); return float(np.argmax(r * (e[N(.02):] > e.max() * .25)) + N(.02)) / SR # 쇠가 '철컥' 닿는 순간
def bake(a):
    D, out, sid, guns, info = a; R0 = {}; rep = []; HIT = loud(read(D, 'tick_hit', 0)) + 20 * np.log10(.24 * 3.6); AR = loud(read(D, 'shot_ar', 0)) # 명중음 · 소총 한 발의 실제 크기
    def sheet(name, L): # L: [(이름, 소리, 크기 목표 dB)] → 맨 앞 0.05초에 자리표('딱')를 넣은 mp3 한 장
        X = [np.zeros((N(.12), 2))]; X[0][N(.05)] = .9; at = .12; R = {}
        for k, x, db in L:
            x = hp(x, 32); g = 10 ** ((db - loud(x)) / 20); pk = np.abs(x).max() * g; x = limit(x * g if pk <= 1.6 else x * 1.6 * g / pk, .97); q = np.abs(x).max(); gain = max(q, .02) / .97 # 파일에는 크게 담고, 틀 때 gain 으로 되돌림
            R[k] = [round(at, 4), round(len(x) / SR, 4), round(float(gain), 4)] + ([round(onset(x), 3)] if k == 'draw' else []); X += [x / gain, np.zeros((N(.06), 2))]; at += len(x) / SR + N(.06) / SR; rep.append((name, k, len(x) / SR, loud(x), q, db))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '128k', '-joint_stereo', '1', '-map_metadata', '-1', f'{out}/{name}.mp3'], input=np.concatenate(X).astype(np.float32).tobytes(), check=True); return R
    K = Kit(zlib.crc32(sid.encode())); s = SETS[sid](K)
    for gid in guns:
        if gid == 'razor': continue
        g = G(gid, info['guns'][gid]); k0 = f"sup_{SUP.get(g.cat, 'ar')}" if g.quiet else f'shot_{g.cat}'; L = []; ln = .55 if g.quiet else LEN.get(g.cat, .95); top = loud(read(D, k0, 0)) + .8
        for v in range(3):
            b = read(D, k0, v % info['files'][k0]); lo, hi, cap = s.base; b = lp(shelf(b, 650, lo, hi), cap); q = loud(b); y = mix(*s.shot(g))
            if g.quiet: y = lp(y, 5200) # 소음기 총: 같은 재질을 작고 먹먹하게
            y = y * 10 ** ((q + 1.5 - loud(y)) / 20) * s.lay; rt, rm, rd = s.rm; wet = cut(s.K.room(y, rt * (.6 if g.quiet else 1), rm * (.5 if g.quiet else 1), rd), ln, .25) # 덧소리를 원래 총소리보다 크게 → 세트 소리가 주인공
            m = np.tanh(mix((cut(b, ln, .2), .66), (wet, 1)) * 1.1) / 1.1; L.append((f's{v}', cut(m, ln, .2), top))
        R0[gid] = sheet(f'{sid}_{gid}', L)
    C = [(f'{k}{i}', cut(s.foley('bolt' if k == 'rack' else k), .3 if k == 'tick' else .7, .2), DB[k]) for k in ('tick', 'out', 'in', 'rack', 'pull', 'shut', 'shell') for i in range(2)]
    C += [('hit', cut(s.hit(), .3), HIT + 1), ('head', cut(s.hit(1), .45), HIT + 2), ('draw', cut(s.draw(), 1.5, .3), AR - 9), ('insp', cut(s.inspect(), 2.0, .4), AR - 12)]
    C += [('kill', cut(shelf(s.kill(), 240, .55, 1.3), 2.6, .7), AR - 4)] # 작은 스피커에서도 세트의 음이 들리게 저음을 덜어 냄
    C += [(f'sw{i}', cut(s.swing(i), .5), AR - 13) for i in range(2)] + [('cut', cut(s.slash(), .7), AR - 9)]
    R0['*'] = sheet(sid, C); return sid, R0, rep
if __name__ == '__main__':
    from multiprocessing import Pool
    D, want = sys.argv[1], [a for a in sys.argv[2:] if a[0] != '-']; I = json.load(open(f'{D}/info.json')); out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/sounds/skins'); os.makedirs(out, exist_ok=True)
    idx = os.path.join(out, 'index.json'); J = json.load(open(idx)) if os.path.exists(idx) else {}
    with Pool(3) as P:
        for sid, R, rep in P.imap_unordered(bake, [(D, out, k, I['sets'][k], I) for k in (want or [k for k in I['sets'] if k in SETS])]):
            J[sid] = R
            for r in rep: print(f'{r[0]:20s} {r[1]:6s} {r[2]:.2f}s 크기 {r[3]:6.1f} (목표 {r[5]:6.1f}) 꼭대기 {r[4]:.2f}') if '-v' in sys.argv or abs(r[3] - r[5]) > 1.5 else None
    json.dump(J, open(idx, 'w'), separators=(',', ':'), sort_keys=True)
