# 스킨 세트 전용 소리를 구워 public/sounds/skins/ 에 넣음: <세트>.mp3 (장전·꺼내기·명중·처치·칼) + <세트>_<총>.mp3 (발사 세 가지) + index.json (자리와 크기)
# 총소리는 먼저 구워 둔 기본 총소리(public/sounds/base, base.py)에 세트의 재질을 겹침. node tools/sfx/base.mjs <폴더> && python3 tools/sfx/build.py <폴더> [세트 …] [-v] [--guns (총소리만)]
import sys, os, json, zlib, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
from sheet import sheet as make, unsheet, onset
from sets import SETS, G
import sets_b # noqa: F401 (나머지 세트)
DB = dict(tick=-31, out=-25.5, rack=-23.5, pull=-26, shut=-24, shell=-26, **{'in': -25}) # 장전 소리는 원래보다 조금 더 또렷하게
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(HERE, '../../public/sounds/base'); LAY, DUCK, DT = -7.0, .9, .12 # 세트 덧소리의 크기(진짜 총소리 대비 dB) · 맨 앞에서 비켜 주는 정도 · 그 시간(초): 진짜 총소리가 먼저 '탕' 하고 세트의 울림이 뒤를 잇게
def bake(a):
    D, out, sid, guns, info, only = a; R0 = {}; rep = []; BI = json.load(open(f'{BASE}/index.json')); U = unsheet(f'{BASE}/self', BI['self']); HIT = loud(U['hit']) + 20 * np.log10(3.6); AR = loud(unsheet(f'{BASE}/titan', BI['titan'])['s0']) # 명중음 · 소총 한 발의 실제 크기
    def sheet(name, L): r, q = make(f'{out}/{name}', L, extra=lambda k, x: [round(onset(x), 3)] if k == 'draw' else []); rep.extend(q); return r
    K = Kit(zlib.crc32(sid.encode())); s = SETS[sid](K)
    for gid in guns:
        if gid == 'razor': continue
        g = G(gid, info['guns'][gid]); L = []; B = unsheet(f'{BASE}/{gid}', BI[gid]); top = loud(B['s0']) + .6
        for v in range(3):
            b = B[f's{v}']; ln = len(b) / SR; lo, hi, cap = s.base; q = loud(b); b = lp(shelf(b, 650, lo ** .6, hi ** .6), max(cap, 9000)); y = mix(*s.shot(g)) # 세트의 거르개는 약하게: 진짜 총소리의 결을 살림
            if g.quiet: y = lp(y, 5200) # 소음기 총: 같은 재질을 작고 먹먹하게
            y = y * 10 ** ((q + LAY - 3 * g.quiet - loud(y)) / 20) * s.lay; rt, rm, rd = s.rm; wet = cut(s.K.room(y, rt * (.6 if g.quiet else 1), rm * (.5 if g.quiet else .8), rd), max(ln, .55), .25); wet = wet * (1 - DUCK * np.exp(-np.arange(len(wet)) / SR / DT))[:, None]
            m = mix((b, 1), (wet, 1)); m = np.tanh(m / max(1, np.abs(m).max() * .8) * 1.15) / 1.0; L.append((f's{v}', cut(m, max(ln, .55), .2), top))
        R0[gid] = sheet(f'{sid}_{gid}', L)
    if only: return sid, R0, rep
    C = [(f'{k}{i}', cut(s.foley('bolt' if k == 'rack' else k), .3 if k == 'tick' else .7, .2), DB[k]) for k in ('tick', 'out', 'in', 'rack', 'pull', 'shut', 'shell') for i in range(2)]
    C += [('hit', cut(s.hit(), .3), HIT + 1), ('head', cut(s.hit(1), .45), HIT + 2), ('draw', cut(s.draw(), 1.5, .3), AR - 9), ('insp', cut(s.inspect(), 2.0, .4), AR - 12)]
    C += [('kill', cut(shelf(s.kill(), 240, .55, 1.3), 2.6, .7), AR - 4)] # 작은 스피커에서도 세트의 음이 들리게 저음을 덜어 냄
    C += [(f'sw{i}', cut(s.swing(i), .5), AR - 13) for i in range(2)] + [('cut', cut(s.slash(), .7), AR - 9)]
    R0['*'] = sheet(sid, C); return sid, R0, rep
if __name__ == '__main__':
    from multiprocessing import Pool
    D, want = sys.argv[1], [a for a in sys.argv[2:] if a[0] != '-']; only = '--guns' in sys.argv; I = json.load(open(f'{D}/info.json')); out = os.path.join(HERE, '../../public/sounds/skins'); os.makedirs(out, exist_ok=True)
    idx = os.path.join(out, 'index.json'); J = json.load(open(idx)) if os.path.exists(idx) else {}
    with Pool(3) as P:
        for sid, R, rep in P.imap_unordered(bake, [(D, out, k, I['sets'][k], I, only) for k in (want or [k for k in I['sets'] if k in SETS])]):
            J[sid] = {**J.get(sid, {}), **R} if only else R
            for r in rep: print(f'{r[0]:20s} {r[1]:6s} {r[2]:.2f}s 크기 {r[3]:6.1f} (목표 {r[5]:6.1f}) 꼭대기 {r[4]:.2f}') if '-v' in sys.argv or abs(r[3] - r[5]) > 1.5 else None
    json.dump(J, open(idx, 'w'), separators=(',', ':'), sort_keys=True)
