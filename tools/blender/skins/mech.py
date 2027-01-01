# 기계 생물 스킨이 함께 쓰는 부품: 곡면 장갑판 · 지느러미 날개 · 렌즈 눈 · 톱니 칼날 이빨 · 기뢰
from beast import *
def skin_(S, n=34, step=13, t0=1.0, t1=None, e=2.25, belly=.90):
    """척추 몸을 h 만큼 띄운 겉면 입체를 만드는 함수: sk(높이, 재질[, 앞뒤 범위]) — 여기서 외곽선으로 도려내 장갑판을 만듦"""
    f = S.sec(n, 0, 1.0, e, belly); T1 = S.T - 1 if t1 is None else t1
    def sk(h, m='A', a=None, b=None, hh=None):
        a = t0 if a is None else a; b = T1 if b is None else b; N = max(3, int((b - a) / step) + 1)
        return S.warp(loft([[(p, t, q) for p, q in inset(ccw(f(t)), -(hh(u) if hh else h))] for u, t in zip(np.linspace(0, 1, N), np.linspace(a, b, N))], m, 'sk'))
    return sk
def seam_line(pts, w):
    """앞뒤로 꺾인 이음선(y, z) → 폭 w 의 가는 띠 외곽선"""
    return [(y - w * .5, z) for y, z in pts] + [(y + w * .5, z) for y, z in pts[::-1]]
AF = [(0, 0), (.035, .46), (.12, .80), (.28, 1.0), (.50, .86), (.74, .50), (1, .09)]
def foil(st, mat='A', d=0, name='foil', grow=0):
    """지느러미: st = [(span z, 앞전 y, 뒷전 y, 반두께)]. 앞전은 둥글고 뒷전은 얇은 날개 단면. d: 겉에서 띄움, grow: 앞뒤로 넓힘"""
    R = []
    for s, a, b, th in st:
        a, b = a + grow, b - grow; P = [((th * q + d), a + (b - a) * u) for u, q in AF]; R.append([(x, y, s) for x, y in P] + [(-x, y, s) for x, y in P[::-1] if x > 1e-6 or True][:-1 if P[0][0] < 1e-6 else None])
    return loft(R, mat, name)
def curve_st(st, n=9):
    """지느러미 자리표를 매끈하게 나눔"""
    st = np.array(st, float); f = PchipInterpolator(st[:, 0], st[:, 1:], axis=0); return [(s, *f(s)) for s in np.linspace(st[0, 0], st[-1, 0], n)]
def toothblade(p, d, out, w, h, t=1.5, lean=0, mat='T', nick=True):
    """상어 이빨: 세모난 칼날 (앞뒤 모서리가 날, 가운데가 두꺼움). p 뿌리 가운데 · d 끝 방향 · out 바깥쪽"""
    d = Vector(d).normalized(); o = Vector(out); o = (o - d * o.dot(d)).normalized(); s = d.cross(o); p = Vector(p); R = []
    for u, k in ((-.22, 1.02), (0, 1), (.16, .86), (.42, .60), (.72, .30), (1, .03)): c = p + d * h * u + s * lean * max(0, u) ** 1.6 - o * (t * .5 * max(0, u) ** 2); R.append([tuple(c + s * a * w * .5 * k + o * b * t * max(.2, k)) for a, b in ((1, 0), (.42, .62), (0, .86), (-.42, .62), (-1, 0), (-.5, -.42), (.5, -.42))])
    return loft(R, mat, 'fang')
def lens_eye(B, c, n, r, node='head', ring='C', dark='S', up=(0, 0, 1), slit=True):
    """기계 눈: 겹고리 틀 + 타오르는 홍채 + 세로 눈동자 (양쪽)"""
    n = Vector(n).normalized(); u = Vector(up); u = (u - n * u.dot(n)).normalized(); s = u.cross(n); M_ = Matrix((s, u, n)).transposed().to_4x4(); M_.translation = Vector(c)
    L = lambda pr, m, caps=False, seg=32: xf(lathe([(z * r, q * r) for z, q in pr], m, (0, 0), 'z', seg, caps=caps), M_)
    B.add(node, *two(L([(-.7, 1.30), (-.05, 1.34), (.16, 1.24), (.22, 1.10), (.10, 1.02), (-.20, .96), (-.55, .94), (-.7, .9)], dark, True))); B.add(node, *two(L([(-.28, 1.0), (.10, .98), (.22, .90), (.16, .80), (-.05, .76), (-.28, .74)], ring, True)))
    for i in range(8): q = 2 * math.pi * (i + .5) / 8; B.add(node, *two(xf(lathe([(-.05 * r, .075 * r), (.26 * r, .075 * r), (.30 * r, .045 * r)], ring, (0, 0), 'z', 8), M_ @ Matrix.Translation((1.17 * r * math.cos(q), 1.17 * r * math.sin(q), 0)))))
    iris = L([(-.12, .77), (.02, .66), (.10, .40), (.13, .02)], 'x'); pup = prism([(0, -.60 * r), (.13 * r, -.25 * r), (.15 * r, 0), (.13 * r, .25 * r), (0, .60 * r), (-.13 * r, .25 * r), (-.15 * r, 0), (-.13 * r, -.25 * r)], -.3 * r, .165 * r, 'dark', 'z')
    [B.glow(node, o, 'eye', 'glow_eye') for o in two(iris)]
    if slit: B.add(node, *two(xf(pup, M_)))
    return M_
def boltring(M_, r, n, br=1.2, h=1.4, mat='C', a0=0):
    return [xf(lathe([(-.4, br), (h * .7, br), (h, br * .7)], mat, (0, 0), 'z', 6), M_ @ Matrix.Translation((r * math.cos(a0 + 2 * math.pi * i / n), r * math.sin(a0 + 2 * math.pi * i / n), 0))) for i in range(n)]
