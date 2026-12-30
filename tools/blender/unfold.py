# 종이접기 전개: 평평한 면과 모서리 깎임을 한 조각으로 펼침 (늘어남 0). 둥근 면은 xatlas 에 맡김
import numpy as np, heapq, math
from numba import njit

@njit(cache=True)
def _ov(a, b):  # 줄인 삼각형 둘이 겹치나 (분리축)
    for q in range(2):
        s, t = (a, b) if q == 0 else (b, a)
        for i in range(3):
            j = (i + 1) % 3; nx = s[j, 1] - s[i, 1]; ny = s[i, 0] - s[j, 0]; m0 = 1e18; M0 = -1e18; m1 = 1e18; M1 = -1e18
            for k in range(3):
                d = s[k, 0] * nx + s[k, 1] * ny; m0 = min(m0, d); M0 = max(M0, d); e = t[k, 0] * nx + t[k, 1] * ny; m1 = min(m1, e); M1 = max(M1, e)
            if M0 <= m1 or M1 <= m0: return False
    return True
@njit(cache=True)
def _run(V, F, Ea, Eg, Ang, Len, Area, order, use, maxang, maxext, fill):
    n = len(F); UV = np.zeros((n, 3, 2)); isl = -np.ones(n, np.int64); ni = 0; sh = np.zeros((n, 3, 2)); bb = np.zeros((n, 4)); mem = np.zeros(n, np.int64)
    for s in order:
        if isl[s] >= 0 or not use[s]: continue
        j0 = 0  # 가장 긴 변을 가로로
        for k in range(1, 3):
            if Len[s, k] > Len[s, j0]: j0 = k
        j1, j2 = (j0 + 1) % 3, (j0 + 2) % 3; a, b, c = V[F[s, j0]], V[F[s, j1]], V[F[s, j2]]; ab = b - a; L = math.sqrt((ab * ab).sum())
        if L < 1e-9: L = 1e-9
        ux = ab / L; ac = c - a; x = (ac * ux).sum(); y = math.sqrt(max(0.0, (ac * ac).sum() - x * x)); sa = Area[s] * .5
        UV[s, j1, 0] = L; UV[s, j2, 0] = x; UV[s, j2, 1] = y; isl[s] = ni; cnt = 0
        ext = np.array([0.0, 0.0, 0.0, 0.0]); heap = [(0.0, -1, -1)]; heap.pop()
        def_ = s; mem[cnt] = s; cnt += 1
        for k in range(3): sh[s, k] = UV[s, k] * .998 + (UV[s, 0] + UV[s, 1] + UV[s, 2]) / 3 * .002
        bb[s, 0] = min(UV[s, 0, 0], UV[s, 1, 0], UV[s, 2, 0]); bb[s, 1] = max(UV[s, 0, 0], UV[s, 1, 0], UV[s, 2, 0]); bb[s, 2] = min(UV[s, 0, 1], UV[s, 1, 1], UV[s, 2, 1]); bb[s, 3] = max(UV[s, 0, 1], UV[s, 1, 1], UV[s, 2, 1])
        ext[0], ext[1], ext[2], ext[3] = bb[s, 0], bb[s, 1], bb[s, 2], bb[s, 3]
        for e in range(3):
            if Eg[s, e] >= 0 and Ang[s, e] <= maxang: heapq.heappush(heap, (Ang[s, e] / 90 - .35 * min(1.0, Len[s, e] / 25), s, e))
        while len(heap):
            _, f, e = heapq.heappop(heap); g = Eg[f, e]
            if isl[g] >= 0 or not use[g]: continue
            ge = Ea[f, e]; p = UV[f, e]; q = UV[f, (e + 1) % 3]; o = UV[f, (e + 2) % 3]  # 맞닿은 변 p-q, g 에서는 q-p
            i0, i1, i2 = ge, (ge + 1) % 3, (ge + 2) % 3; A, B, C = V[F[g, i0]], V[F[g, i1]], V[F[g, i2]]  # A=q, B=p
            d = p - q; L = math.sqrt((d * d).sum())
            if L < 1e-9: continue
            ux = d / L; uy = np.array([-ux[1], ux[0]]); 
            if ((o - q) * uy).sum() > 0: uy = -uy
            AB = B - A; l3 = math.sqrt((AB * AB).sum()); AC = C - A; x = (AC * AB).sum() / l3; y = math.sqrt(max(0.0, (AC * AC).sum() - x * x)); r = q + ux * x + uy * y
            T = np.zeros((3, 2)); T[i0] = q; T[i1] = p; T[i2] = r; ce = (T[0] + T[1] + T[2]) / 3; S = T * .998 + ce * .002
            x0 = min(T[0, 0], T[1, 0], T[2, 0]); x1 = max(T[0, 0], T[1, 0], T[2, 0]); y0 = min(T[0, 1], T[1, 1], T[2, 1]); y1 = max(T[0, 1], T[1, 1], T[2, 1])
            ew = max(ext[1], x1) - min(ext[0], x0); eh = max(ext[3], y1) - min(ext[2], y0)
            if ew > maxext or eh > maxext: continue
            old = (ext[1] - ext[0]) * (ext[3] - ext[2])
            if ew * eh > old * 1.0005 and ew * eh > 60 and (sa + Area[g] * .5) < fill * ew * eh and Ang[f, e] > 1.0: continue  # 가지처럼 뻗는 조각은 떼어 냄
            bad = False
            for m in range(cnt):
                h = mem[m]
                if h == f or bb[h, 0] >= x1 or bb[h, 1] <= x0 or bb[h, 2] >= y1 or bb[h, 3] <= y0: continue
                if _ov(S, sh[h]): bad = True; break
            if bad: continue
            UV[g] = T; sh[g] = S; bb[g, 0], bb[g, 1], bb[g, 2], bb[g, 3] = x0, x1, y0, y1; isl[g] = ni; mem[cnt] = g; cnt += 1; sa += Area[g] * .5
            ext[0] = min(ext[0], x0); ext[1] = max(ext[1], x1); ext[2] = min(ext[2], y0); ext[3] = max(ext[3], y1)
            for k in range(3):
                if Eg[g, k] >= 0 and isl[Eg[g, k]] < 0 and Ang[g, k] <= maxang: heapq.heappush(heap, (Ang[g, k] / 90 - .35 * min(1.0, Len[g, k] / 25), g, k))
        ni += 1
    return UV, isl, ni

def adjacency(V, F):
    n = len(F); E = np.stack([F, np.roll(F, -1, 1)], -1).reshape(-1, 2); k = np.sort(E, 1); key = k[:, 0].astype(np.int64) * (len(V) + 1) + k[:, 1]; o = np.argsort(key, kind='stable'); ks = key[o]
    Eg = -np.ones(n * 3, np.int64); Ea = np.zeros(n * 3, np.int64); st = np.flatnonzero(np.r_[True, ks[1:] != ks[:-1]]); cnt = np.diff(np.r_[st, len(ks)]); two = st[cnt == 2]; a, b = o[two], o[two + 1]
    ok = E[a, 0] == E[b, 1]; a, b = a[ok], b[ok]; Eg[a] = b // 3; Ea[a] = b % 3; Eg[b] = a // 3; Ea[b] = a % 3; return Eg.reshape(n, 3), Ea.reshape(n, 3)
def unfold(V, F, maxang=62, maxext=1e9, curved=2.0, fill=.5):
    """→ (UV [n,3,2] mm, 조각 번호 [n] (-1 = 둥근 면이라 안 펼침), 조각 수)"""
    V = V.astype(np.float64); t = V[F]; N = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); A = np.linalg.norm(N, axis=1); N /= A[:, None] + 1e-12; Eg, Ea = adjacency(V, F)
    c = np.where(Eg >= 0, (N[:, None] * N[np.maximum(Eg, 0)]).sum(-1), -1); ang = np.degrees(np.arccos(np.clip(c, -1, 1))); L = np.linalg.norm(t - np.roll(t, -1, 1), axis=2)
    # 둥근 꼭짓점: 둘레 각의 합이 360° 에서 벗어나고 주변이 부드러움
    e1 = np.roll(t, -1, 1) - t; e2 = np.roll(t, 1, 1) - t; ca = (e1 * e2).sum(-1) / (np.linalg.norm(e1, axis=2) * np.linalg.norm(e2, axis=2) + 1e-12); an = np.degrees(np.arccos(np.clip(ca, -1, 1))); S = np.zeros(len(V)); np.add.at(S, F.ravel(), an.ravel()); mx = np.zeros(len(V)); np.maximum.at(mx, F.ravel(), np.maximum(ang, np.roll(ang, 1, 1)).ravel())
    cv = (np.abs(S - 360) > curved) & (mx < 28); use = cv[F].sum(1) < 2
    UV, isl, ni = _run(V, F.astype(np.int64), Ea, Eg, ang, L, A, np.argsort(-A), use, float(maxang), float(maxext), float(fill)); return UV, isl, ni
