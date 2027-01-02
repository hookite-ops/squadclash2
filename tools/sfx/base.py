# 기본 소리를 구워 public/sounds/base/ 에 넣음: <총>.mp3 (가까운 발사 세 가지) · world.mp3 (먼 총소리·발소리·탄착·폭발·스침) · self.mp3 (장전·꺼내기·소음기·칼·명중) + index.json
# node tools/sfx/base.mjs <폴더> (크기를 맞출 예전 소리) && python3 tools/sfx/base.py <폴더> <총 녹음 폴더> <그 밖의 녹음 폴더> [이름 …] [-v]
import sys, os, json, zlib, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synth import *
from sheet import sheet
import guns, foley
CAT = dict(hx9='side', swarm='side', highnoon='mag', wasp='smg', hail='ar', titan='ar', sentinel='dmr', storm='mg', blitz='mg', punk='sg', hammer='sg', tempest='sg', falcon='sr', rail='hsr', whisper='side', mist='smg', nightfall='ar')
K0 = dict(step={0: 2.4, 1: 1.45, 2: 1.6, 5: 1.75, 6: 1.8}, imp={0: .65, 1: .35, 2: .23, 3: .3, 4: .3, 5: .45}, boom=1.3, whiz=1.75, swish=.25, hit=.24, head=.24 * .69) # 예전 소리를 틀던 세기
DB = dict(tick=-30, out=-25, rack=-22.5, pull=-25, shut=-23, shell=-25, **{'in': -24})
def old(D, k): # 예전 소리의 크기 (여러 벌 평균)
    L = []; i = 0
    while os.path.exists(f'{D}/{k}_{i}.f32'): L.append(loud(np.fromfile(f'{D}/{k}_{i}.f32', np.float32).reshape(-1, 2).astype(float))); i += 1
    return float(np.mean(L))
def dB(a): return 20 * np.log10(a)
def make(a):
    D, lib, fo, out, name = a; guns.use(lib); foley.use(fo); K = Kit(zlib.crc32(name.encode())); O = lambda k: old(D, k); AR = O('shot_ar'); L = []
    B = lambda *f: {n: foley.bolts(n, K) for n in f}
    if name in guns.P: bo = B(guns.ACT[name][0]) if name in guns.ACT else None; L = [(f's{v}', guns.shot(name, v, K, bo), O('shot_' + CAT[name]) + .6) for v in range(3)]; return name, *sheet(f'{out}/{name}', L, 2, '160k', 2.6)
    if name in CAT: bo = B('pistol', 'rifle'); bo = dict(slide=bo['pistol'], bolt=bo['rifle']); L = [(f's{v}', guns.supp(name, v, K, bo), O('sup_' + dict(side='side', smg='smg', ar='ar')[CAT[name]]) + 1) for v in range(3)]; return name, *sheet(f'{out}/{name}', L, 2, '160k', 2.6)
    if name == 'world':
        L = [(f'far_{g}', guns.far(g, 1, K), O('far_' + CAT[g])) for g in guns.P] + [(f'boom{v}', foley.boom(v, K), O('top_boom') + dB(K0['boom'])) for v in (0, 1)]
        L += [(f'step{s}_{v}', foley.step(s, v, K), O(f'step_{s}') + dB(K0['step'][s])) for s in K0['step'] for v in range(5)] + [(f'imp{s}_{v}', foley.impact(s, v, K), O(f'imp_{s}') + dB(K0['imp'][s])) for s in K0['imp'] for v in range(4)]
        L += [(f'whiz{v}', foley.whiz(v, K), O('top_whiz') + dB(K0['whiz'])) for v in range(4)]
    else:
        L = [(f'{f}_{k}{v}', foley.mech(f, k, v, K), DB[k]) for f in foley.FAMS for k in foley.KINDS for v in range(2 if k in ('out', 'in', 'shell') else 1)] + [(f'{f}_equip', foley.equip(f, K), AR - 11) for f in (*foley.FAMS, 'knife')]
        bo = B('pistol', 'rifle'); bo = dict(slide=bo['pistol'], bolt=bo['rifle']); L += [(f'sup_{s}{v}', guns.supp(s, v, K, bo), O('sup_' + s) + 1) for s in ('side', 'smg', 'ar', 'sr') for v in (0, 1)]
        L += [(f'swish{v}', foley.swish(v, K), O('top_swish') + dB(K0['swish']) + 2) for v in range(4)] + [(f'slash{v}', foley.slash(v, K), AR - 10) for v in (0, 1)] + [(k, foley.mark(k, K), O('tick_' + k) + dB(K0[k])) for k in ('hit', 'head')] + [(k, foley.mark(k, K), -20.5) for k in ('kill', 'multi')]
    return name, *sheet(f'{out}/{name}', L, 1, '96k', 2.6, 1.9, lambda k, x: [.21 if 'knife' in k else .32] if 'equip' in k else [])
if __name__ == '__main__':
    from multiprocessing import Pool
    D, lib, fo = sys.argv[1:4]; want = [a for a in sys.argv[4:] if a[0] != '-'] or ['world', 'self', *CAT]; out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/sounds/base'); os.makedirs(out, exist_ok=True); idx = out + '/index.json'; J = json.load(open(idx)) if os.path.exists(idx) else {}
    with Pool(3) as P:
        for name, R, rep in P.imap_unordered(make, [(D, lib, fo, out, n) for n in want]):
            J[name] = R
            for r in rep: print(f'{r[0]:10s} {r[1]:14s} {r[2]:.2f}s 크기 {r[3]:6.1f} (목표 {r[5]:6.1f}) 꼭대기 {r[4]:.2f}') if '-v' in sys.argv or abs(r[3] - r[5]) > 1.5 else None
    json.dump(J, open(idx, 'w'), separators=(',', ':'), sort_keys=True)
