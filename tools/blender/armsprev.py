# 팔 미리보기: 원래 뼈대의 대기 자세에 마디를 세워 놓고 봄
import sys, os, json, numpy as np, math
from prev import gather, render
from kit import GROUPS, FLOATS, GLOWS
W_ = os.environ.get('SC2_WORK', '.')
def posed(id, D):
    sys.path.insert(0, W_); from handtop import idle; from glbx import G; g = G(f'{W_}/orig/{id}.glb'); return g, idle(g)
def run(path, ids=('titan', 'hx9')):
    from PIL import Image
    rolls = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/arms_roll.json')); bones = sorted({b for b, _ in GROUPS}); GE = {b: gather([b]) for b in bones}; ims = []
    # gather 는 발광을 모두 담으므로 뼈마다 따로
    for id in ids:
        g, W = posed(id, None); T, N, C, S = [], [], [], []
        for b in bones:
            for sd in 'rl':
                nm = f'{sd}_{b}' if not b.startswith('fore') else (f'{sd}_fore' if b[-1].lower() == sd else None)
                if not nm or nm not in g.by: continue
                t, n, c, s = GE[b]; m = np.array([-1 if sd == 'l' else 1, 1, 1.]); t = t * m; n = n * m
                if sd == 'l': t = t[:, ::-1]; n = n[:, ::-1]
                a = math.radians(rolls[id].get(nm, 0)); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); Q = W[g.by[nm]]; A = Q[:3, :3] @ R
                T.append((t @ A.T) + Q[:3, 3] * 1000); N.append(n @ A.T); C.append(c); S.append(s)
        P = tuple(np.concatenate(x) for x in (T, N, C, S)); hip = {'hx9': (.088, -.092, -.285), 'titan': (.13, -.14, -.25)}[id]; o = -np.array(hip) * 1000
        # 총 뼈는 (0,-30,30) 에서 -90° → 장면 좌표가 곧 게임 카메라 좌표(위 +y, 앞 -z)에서 hip 만큼 옮긴 것
        ims.append(render(o, o + np.array([0, 0, -100.]) , 54, 960, 540, up=(0, 1, 0), G=P)); c = W[g.by['l_hand']][:3, 3] * 1000; ims.append(render(c + np.array([-60, 210, 160.]), c + np.array([0, 0, -30.]), 34, 960, 540, up=(0, 1, 0), G=P))
        c = W[g.by['r_hand']][:3, 3] * 1000; ims.append(render(c + np.array([240, 160, 60.]), c + np.array([0, -10, -20.]), 34, 960, 540, up=(0, 1, 0), G=P))
        c = W[g.by['l_fore']][:3, 3] * 1000; e = W[g.by['l_hand']][:3, 3] * 1000; m = (c + e) / 2; ims.append(render(m + np.array([-250, 420, 200.]), m, 34, 960, 540, up=(0, 1, 0), G=P))
    H = [np.concatenate(ims[i:i + 2], 1) for i in range(0, len(ims), 2)]; Image.fromarray((np.clip(np.concatenate(H, 0), 0, 1) * 255).astype(np.uint8)).save(path, quality=88)
