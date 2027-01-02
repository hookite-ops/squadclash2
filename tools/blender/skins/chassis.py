# 스킨 총의 뼈대: 총 17종의 작동부(노리쇠·약실·방아쇠·조준경·총열 자리)는 기본 총 그대로, 겉모양은 소재(Theme)마다 새로 설계
# Theme 를 이어받아 단면(sect) · 몸통 무늬(rec) · 앞덮개(fore) · 총구(muz) · 개머리판(stock) · 탄창(mag) … 을 바꿈. 안 바꾼 부품은 기본 총과 같은 모양을 스킨 재질로
# python3 skins/<세트>.py <총> <출력 폴더> [close|fast|full]
from prem import *
import kit

class Gun:
    def __init__(s, key, **k): s.key = key; s.__dict__.update(k)
    def __getattr__(s, n):
        if n.startswith('__'): raise AttributeError(n)
        return None
AR = [(-78, 57), (-78, 37, 4), (-60, 29, 8), (-14, 29, 4), (0, 25), (60, 25), (92, 28), (104, 32), (182, 32), (190, 40), (190, 57)]
WELL = [(100, 42), (102, 4, 4), (108, -.5, 3), (150, 2, 4), (160, 10, 5), (172, 32, 6), (176, 42)]
# rc 몸통 (뒤, 앞, 아래, 위, 반폭) · split 위·아래 몸통이 나뉘는 선 · port 탄피 구멍 · lo 아래 몸통 · well 탄창집 · fg 앞덮개 · bar 총열 · muz 총구 · stk 개머리판 (뒤, 앞, 아래, 위, 반폭, 목) · rail 윗레일 · iron 가늠쇠 (뒤, 앞, 높이) · las 레이저 자리
GUNS = {
  'titan': Gun('titan', Z=62.6, rc=(-78, 193, 29, 92, 19.4), split=[(-79, 54), (-62, 58), (46, 58), (58, 51), (194, 51)], port=(10, 72, 59.5, 77.5, 5, 3), lo=[(-78, 59), (-78, 38, 5), (-62, 30, 9), (-24, 29, 6), (-14, 24, 5), (45, 19, 2), (57, 19, 2), (60, 28.5, 3), (92, 28.5, 2), (188, 33, 4), (193, 40), (193, 57)], lhw=15.6, well=[(98, 42), (100, 3, 4), (106, -1.6, 3), (150, 5, 4), (160, 14, 5), (174, 31, 6), (178, 42)], whw=16.6, wcut=(110.5, 151, 12.6), fg=(196, 436, 35, 92, 19.6), bar=(438, 533, 8.2), muz=(533.6, 594, 12.4), stk=(-262, -78.6, -29, 90, 15.4, 40), rail=(-58, 428, 96, 87, 8.6), iron=(-44, 404, 122), mag=Mag(130.5, 13, 13, 20, 118, 35, 11.2), scr=(-18, 84), las=(400, 64), lev=(-2, 38, 15.4)),
  'nightfall': Gun('nightfall', Z=62, rc=(-78, 190, 28, 93, 19.2), split=[(-79, 47), (-60, 50), (191, 50)], port=(10, 74, 55, 69, 5, 3), lo=[(-78, 52), (-78, 37, 4), (-60, 29, 8), (-14, 28.6, 4), (0, 25), (60, 25), (92, 28), (104, 31), (182, 31), (190, 38), (190, 52)], lhw=16.2, well=[(104, 42), (106, 5, 4), (112, .4, 3), (154, 6, 4), (165, 15, 5), (180, 33, 8), (184, 42)], whw=16.4, wcut=(112, 154, 12.4), fg=(194, 402, 30, 93, 19), bar=(401, 441, 8.6), muz=(441, 606, 17.4, 'sup'), stk=(-250, -78, -8, 90, 14.8, 44), rail=(-56, 384, 97, 86, 8.6), holo=(-32, 97, 119, 16, 25, 52, 4), mag=Mag(135, 14, 13, 18, 116, 35, 11.0), scr=(-22, 84), las=(372, 61), lev=(-2, 38, 16.0)),
  'hail': Gun('hail', Z=74.2, rc=(-28, 237, 27, 109, 20.8), split=[(-29, 62), (-14, 64), (238, 64)], port=(78, 146, 68, 94, 11, 4), lo=[(-28, 66), (-28, 46, 5), (-16, 34, 8), (0, 27), (60, 27), (70, 33), (226, 33, 5), (237, 42), (237, 66)], lhw=17.6, well=[(82, 44), (84, 14, 4), (91, 9, 3), (142, 18, 4), (154, 28, 5), (166, 40), (166, 46)], whw=17.8, wcut=(95, 139, 12), fg=(241, 492, 42, 109, 21), bar=(494, 557, 8.0), muz=(557.2, 607, 11.4), stk=(-326, -28.6, -30, 105, 16, 46), rail=(-14, 232, 112, 102, 8.8), iron=(14, 470, 147), mag=Mag(117, 30, 10, 14, 158, 38, 10.6, 10), scr=(44, 102), las=(342, 80), lev=None, hip=(130, -170, 235)),
  'sentinel': Gun('sentinel', Z=62, rc=(-78, 190, 27, 93, 19.5), split=[(-79, 52), (-60, 56), (191, 56)], port=(10, 74, 60, 78, 5, 3), lo=AR, lhw=16, well=WELL, whw=16.8, wcut=(106, 149, 12.6), fg=(194, 438, 32, 91, 18.8), bar=(439, 602, 8.4), muz=(602.4, 650, 11.6), stk=(-275, -78.6, -28, 85, 15, 40), rail=(-58, 186, 97, 87, 8.6), scope=(-46, 146, 120, 20, 97, (12, 78)), cheek=(-244, -118), mag=Mag(127, 12, 4, 4, 110, 37, 11.2), scr=(-26, 84), las=(382, 62), lev=(-2, 38, 15.8)),
  'falcon': Gun('falcon', Z=62, rc=(-78, 172, 27, 93, 19.4), split=[(-79, 52), (-60, 56), (173, 56)], lo=[*AR[:8], (164, 32), (172, 40), (172, 57)], lhw=16, well=[(100, 42), (102, 4, 4), (108, -.5, 3), (148, 2, 4), (157, 10, 5), (166, 32, 5), (168, 42)], whw=16.8, wcut=(106, 149, 12.6), fg=(176, 438, 34, 88, 17), bar=(439, 668, 7.4), muz=(668.3, 700, 10.2), stk=(-275, -78.6, -31, 85, 14.6, 42), rail=(-58, 168, 96, 87, 8.6), scope=(-50, 152, 120, 19.6, 96, (8, 76)), cheek=(-244, -124), mag=Mag(127, 12, 4, 4, 92, 37, 11.2), scr=(-26, 84), las=(402, 58), lev=(-2, 38, 15.8)),
  'rail': Gun('rail', Z=64, rc=(-78, 194, 27, 94, 20.9), split=[(-79, 52), (-60, 55), (195, 55)], lo=[(-78, 56), (-78, 37, 4), (-60, 29, 8), (-14, 29, 4), (0, 25), (60, 25), (88, 27), (100, 31), (186, 31), (194, 39), (194, 56)], lhw=17.4, well=[(94, 42), (96, 2, 4), (101, -3, 3), (152, -1, 4), (162, 8, 5), (172, 31, 6), (176, 42)], whw=18.4, wcut=(100, 151, 14.2), fg=(198, 498, 32, 94, 21), bar=(500, 790, 11.6), muz=(790.4, 867, 19), stk=(-281, -78.6, -34, 86, 16.4, 40), rail=(-60, 490, 97, 88, 9.0), scope=(-60, 176, 132, 25, 97, (10, 96)), cheek=(-250, -118), bipod=(456, 636, 30, 11), mag=Mag(125, 14, 2, 2, 106, 46, 12.8), scr=(-26, 85), las=(422, 64.6), lev=(-2, 38, 17.2), hip=(130, -170, 225)),
  'storm': Gun('storm', Z=64, rc=(-88, 198, 28, 107.6, 23.0), split=[(-89, 54), (-66, 57), (199, 57)], port=(60, 150, 60, 74, 8, 4), lo=[(-88, 57.4), (-88, 40, 6), (-68, 30, 9), (-14, 29, 4), (0, 25), (60, 25), (92, 28), (100, 33), (188, 33, 5), (198, 42), (198, 57.4)], lhw=21.4, fg=(202, 488, 33, 90, 19.4), bar=(490, 590, 9.4), muz=(590.3, 636, 13), stk=(-267, -88.6, -25, 96, 17, 42), rail=(-14, 184, 111, 100, 8.8), iron=(2, 462, 122), vg=(365, -40, 35, 13, 28), bipod=(456, 652, 26, 12), scr=(34, 98), las=(420, 64), lev=(-2, 38, 21.2), hip=(140, -180, 225)),
  'blitz': Gun('blitz', Z=65.9, rc=(-98, 240, 29, 106, 26.8), split=[(-99, 55), (-76, 59), (241, 59)], port=(40, 140, 64, 84, 8, 4), lo=[(-98, 60), (-98, 41, 6), (-78, 31, 10), (-16, 29.6, 4), (0, 25), (60, 25), (92, 28), (104, 34), (230, 34, 6), (240, 44), (240, 60)], lhw=23.4, fg=(243, 502, 40.9, 90.9, 25), bar=(503, 622, 11.4), muz=(622.4, 664, 17), stk=(-277, -98.6, -21, 101, 19, 42), rail=(-70, 78, 110, 100, 9.4), holo=(-44, 110, 129, 17, 26, 54, -7), vg=(386, -46, 38, 14, 30), handle=(92, 230, 104, 126), drum=(142, -42, 69, 31), scr=(18, 97), las=(499, 65.9), lev=(-2, 38, 23.2), hip=(140, -180, 235)),
  'tempest': Gun('tempest', Z=62, rc=(-78, 192, 28, 95, 20.3), split=[(-79, 52), (-60, 56), (193, 56)], port=(28, 100, 61, 80, 6, 4), lo=[(-78, 57), (-78, 38, 5), (-60, 30, 9), (-16, 30, 4), (0, 25), (60, 25), (96, 27), (104, 31), (186, 31, 4), (192, 38), (192, 57)], lhw=17, fg=(196, 384, 34, 94, 20.2), muz=(380, 420, 14.4), stk=(-240, -78.6, -33, 91, 16, 40), rail=(-58, 378, 98, 88, 8.8), holo=(-24, 98, 117, 16.4, 25, 52, 12), vg=(285, -38, 36, 12.4, 26), drum=(134, -28, 56, 22), scr=(66, 86.5), las=(351, 65), lev=(-2, 38, 16.8)),
  'hammer': Gun('hammer', Z=69.8, rc=(-30, 145, 26, 86, 18.3), split=[(-31, 46), (146, 46)], port=(28, 98, 58, 76, 6, 6), lo=[(-30, 48), (-30, 40, 5), (-20, 31, 7), (0, 26), (60, 26), (104, 28), (140, 28, 5), (145, 34), (145, 48)], lhw=16.6, pump=(206, 378), tube=(143, 524, 9.6, 43), bar=(143, 574, 10.4), stk=(-251, -30.6, -44, 82, 15, 38), rail=(-16, 136, 90, 80, 8.2), iron=(2, 548, 118), scr=(34, 79.6), las=(440, 43)),
  'wasp': Gun('wasp', Z=58.1, rc=(-68, 207, 30, 90.4, 17.2), split=[(-69, 50), (-54, 54), (208, 54)], port=(24, 74, 62, 77, 6, 3), lo=[(-66, 55), (-66, 40, 5), (-50, 31, 10), (-14, 30, 4), (0, 26), (60, 26), (104, 28.5), (112, 30.5), (172, 30.5, 8), (200, 42, 6), (205, 49, 2), (205, 55)], lhw=15.6, bar=(204, 256, 7.2), muz=(256.2, 284, 9.8), stk=(-199, -66, 5, 84, 13.6, 44), rail=(-52, 156, 93, 84, 8.2), iron=(-34, 142, 106.5), vg=(136, -54, 32, 12.6, 27), mag=Mag(21.5, 30, -10.6, -10.6, 138, 29, 9.6, 12), scr=(-8, 83.4), las=(182, 46), lev=(-20, 42, 15.2)),
  'mist': Gun('mist', Z=60.1, rc=(-78, 140, 28.4, 91, 17.4), split=[(-79, 46), (-60, 48), (141, 48)], port=(62, 106, 52, 74, 8, 3), lo=[(-78, 50), (-78, 38, 5), (-56, 29, 10), (-14, 28.4, 4), (0, 25), (60, 25), (98, 27), (134, 29, 4), (140, 36), (140, 50)], lhw=15.6, well=[(98, 40), (99, 12, 4), (105, 8, 3), (138, 8, 3), (144, 14, 5), (152, 36, 6), (152, 44)], whw=15.6, wcut=(105, 137, 12.4), muz=(147, 336, 21.4, 'sup'), stk=(-247, -76, -4, 88, 14.4, 40), rail=(-54, 128, 94, 84, 8.6), holo=(-4, 94, 113, 15.4, 24, 50, 32), mag=Mag(121, 16, -4.6, -4.6, 122, 28, 11.0, 10), scr=(-30, 82), las=(112, 80), lev=(-2, 38, 15.4)),
  'hx9': Gun('hx9', Z=63, sl=(-36, 177, 48, 78.2, 12.5), fr=177, sights=(-20, 160, 78, 83.4), mag=Mag(21.5, 30, -10.6, -10.6, 99, 29, 9.6), hip=PHIP),
  'swarm': Gun('swarm', Z=63, sl=(-36, 196, 48, 78.2, 12.5), fr=196, sights=(-20, 182, 78, 83.4), muz=(197.6, 235, 12.6), mag=Mag(21.5, 30, -10.6, -10.6, 152, 29, 9.6, 12), hip=PHIP),
  'whisper': Gun('whisper', Z=62, sl=(-36, 162, 47.6, 76.2, 11.7), fr=155, sights=(-20, 148, 76, 81.5), muz=(157, 317, 15.2, 'sup'), mag=Mag(21.5, 30, -10.6, -10.6, 99, 29, 9.6), hip=PHIP),
  'punk': Gun('punk', Z=59.1, X0=8.6, hip=PHIP), 'highnoon': Gun('highnoon', Z=60, hip=PHIP), 'razor': Gun('razor', hip=(105, -122, 270)),
}
def body(key=('root', 'body')): return kit.surf(key)
def probe(y, z, side=-1, key=('root', 'body')):
    """몸 표면의 점과 바깥 방향 (옆에서 쏜 광선)"""
    h = body(key).ray_cast(Vector((side * 90, y, z)), Vector((-side, 0, 0))); return (h[0], h[1]) if h and h[0] else (None, None)
def scr_at(y, z, w=26, h=9.8, key=('root', 'body'), bone=None):
    """잔탄 화면을 왼쪽 위 비스듬한 면에"""
    a, _ = probe(y, z - h * .42, -1, key); b, _ = probe(y, z + h * .42, -1, key)
    if a is None or b is None: return
    d = np.array([b.x - a.x, b.z - a.z]); d /= np.linalg.norm(d); n = (-d[1], 0, d[0]); best = min((probe(y + e, z + f, -1, key)[0] for e in (-w * .46, 0, w * .46) for f in (-3, 0, 3) if probe(y + e, z + f, -1, key)[0]), key=lambda p: (p.x * n[0] + p.z * n[2]) * -1); c = Vector(((a.x + b.x) / 2, y, (a.z + b.z) / 2)); k = (best.x - c.x) * n[0] + (best.z - c.z) * n[2]; c += Vector(n) * max(0, k); add(*screen(tuple(c), n, (0, -1, 0), w, h))
def split_by(o, line, top=130, bot=-60, matlow='W', gap=.6):
    """옆 선(왼→오)을 따라 위·아래 두 조각으로"""
    L = [(p[0], p[1]) for p in line]; lo = dup(o); trim(o, L + [(L[-1][0], top), (L[0][0], top)], r=0); trim(lo, [(a, b - gap) for a, b in L] + [(L[-1][0], bot), (L[0][0], bot)], r=0); setmat(lo, matlow); return o, lo
def thru(o, polys, mat='K', x0=5, sides=(-1, 1)):
    """옆면을 무늬 모양으로 끝까지 뚫음"""
    return cut(o, [prism(p, *sorted((q * x0, q * 60)), mat, 'x') for p in polys for q in sides]) if polys else o
def round_(z, polys, x0=6, x1=34, angs=(0,), mat='dark'):
    """총열 둘레 여러 각도에서 무늬를 뚫는 자르개. polys 는 (y, 옆 거리)"""
    return [xf(prism(p, x0, x1, mat, 'x'), Matrix.Translation((0, 0, z)) @ Matrix.Rotation(-a * D2R, 4, 'Y')) for a in angs for p in polys]
def gl(poly, x, d=.5, sides=(-1, 1), name='core', lift=0): [glow(prism(poly, *sorted((q * (x + lift - d), q * (x + lift))), 'x', 'x'), name, 'glow_acc') for q in sides]
def nrm(g): # 개머리판 안에서의 자리: u 0 앞 → 1 뒤, v 0 아래 → 1 위
    yb, yf, z0, z1 = g.stk[:4]; return lambda u, v, *r: (yf + (yb - yf) * u, z0 + (z1 - z0) * v, *r)
def jewel(c, n, r, h=None, seg=8, mat='gem'):
    """깎은 보석: 윗면 · 비스듬한 면"""
    o = lathe([(-r * .5, .05), (0, r), (r * .14, r), ((h or r * .5), r * .58), ((h or r * .5) + .01, .02)], mat, (0, 0), 'z', seg, caps=False); return xf(o, Matrix.Translation(c) @ Vector(n).to_track_quat('Z', 'Y').to_matrix().to_4x4())

def blade(sp, ed, th=2.6, bev=9, mat='cerk', emat='steel', k=6, spch=1.2, tip=.3):
    """칼날: 등(sp)과 날(ed) 곡선 (같은 수의 점, 뿌리 → 끝). 몸은 납작하고 날 쪽 bev 만큼만 얇게 갈려 나감"""
    f = lambda P: np.array([q[:2] for q in catmull([(a, b, 0) for a, b in P], k)], float); S_, E_ = f(sp), f(ed); R, Q = [], []; n = len(S_)
    for i, (a, b) in enumerate(zip(S_, E_)):
        L = max(1e-3, float(np.linalg.norm(a - b))); w = min(.62, bev / L); m = b + (a - b) * w; t = th * min(1, .25 + L / 16) if i > n * .6 else th; c = a + (b - a) * min(.3, spch / L)
        R.append([(x, y, z) for x, (y, z) in ((-t * .5, a), (t * .5, a), (t, c), (t, m), (-t, m), (-t, c))]); Q.append([(x, y, z) for x, (y, z) in ((-t, m), (t, m), (.22, b), (-.22, b))])
    return loft(R, mat, 'blade'), loft(Q, emat, 'edge')
class Xf:
    """안에서 만든 부품을 모두 한꺼번에 옮김·키움 (머리 하나를 여러 총에)"""
    def __init__(s, y=0, z=0, k=1, x=0, kx=None, ky=None, kz=None, tilt=0): s.M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(tilt * D2R, 4, 'X') @ Matrix.Diagonal((kx or k, ky or k, kz or k, 1))
    def __enter__(s): s.n = {k: len(v) for k, v in GROUPS.items()}; s.g = len(kit.GLOWS); s.f = {k: len(v) for k, v in kit.FLOATS.items()} if isinstance(kit.FLOATS, dict) else len(kit.FLOATS); return s
    def __exit__(s, *a): [xf(o, s.M) for k, v in GROUPS.items() for o in v[s.n.get(k, 0):]]; [xf(q[3], s.M) for q in kit.GLOWS[s.g:]]; [xf(o, s.M) for k, v in kit.FLOATS.items() for o in v[s.f.get(k, 0):]]
def rings(s, st):
    """자리표 → y 에서의 단면 인자"""
    Y = [q[0] for q in st]; f = PchipInterpolator(Y, np.array([list(q[1]) for q in st], float)); return lambda y: tuple(f(min(max(y, Y[0]), Y[-1])))
def shingles(s, f, ys, mat='A', lift=1.9, over=5, edge='V', amp=10, zr=(20, 110), back=False, k=3, base=.2, bev=.5, z2=None, mats=None):
    """기왓장처럼 겹친 판. f: y→단면, ys: 판이 시작하는 자리들. 들린 끝의 모양 edge: V 뾰족 · U 둥근 · S 비늘 여럿 · / 빗금. back=True 면 들린 끝이 뒤쪽"""
    O = []; z0, z1 = zr
    for i, (a, b) in enumerate(zip(ys, ys[1:])):
        if back: a, b = b, a
        d = 1 if b > a else -1; e_ = b + d * over; Y = np.linspace(a, e_ + d * amp, 5); R = [(y, s.sect(f(y), -(base + lift * abs(y - a) / abs(e_ - a)))) for y in Y]; o = hull(R if d > 0 else R[::-1], mats[i % len(mats)] if mats else mat, 0); T = np.linspace(0, 1, 6 * k + 1 if edge == 'S' else 13)
        g = {'V': lambda u: 1 - abs(2 * u - 1), 'U': lambda u: math.sqrt(max(0, 1 - (2 * u - 1) ** 2)), 'S': lambda u: abs(math.sin(u * k * math.pi)) ** .8, '/': lambda u: u, '\\': lambda u: 1 - u, '|': lambda u: 0, 'A': lambda u: abs(2 * u - 1), 'W': lambda u: abs(((u * k + .5) % 1) * 2 - 1)}[edge]
        P = [(a - d * .01, z0)] + [(e_ + d * amp * g(u), z0 + (z1 - z0) * u) for u in T] + [(a - d * .01, z1)]; trim(o, ccw(P), r=0); add(bevel(o, bev, 1, 30)); O.append(o)
    return O
def segtail(P, R, n, mat='A', lift=.16, gap='K', e=2.6, sq=(1, 1), mats=None, over=.25):
    """마디가 겹친 꼬리·팔 (앞 마디가 뒤 마디를 덮음)"""
    Q = np.array([np.array(q, float) for q in catmull(P, 10)]); T = np.linspace(0, 1, len(Q)); rr = PchipInterpolator(np.linspace(0, 1, len(R)), R); pt = lambda t: [float(np.interp(t, T, Q[:, i])) for i in range(3)]; add(horn([pt(t) for t in np.linspace(0, 1, 14)], [float(rr(t)) * .86 for t in np.linspace(0, 1, 14)], gap, k=2, e=e, sq=sq)); O = []
    for i in range(n): a, b = i / n, min(1, (i + 1 + over) / n); O.append(horn([pt(a), pt((a + b) / 2), pt(b)], [float(rr(a)) * .97, float(rr((a + b) / 2)) * (1 + lift / 2), float(rr(b)) * (1 + lift)], mats[i % len(mats)] if mats else mat, k=3, e=e, sq=sq))
    add(*O); return O
def spines(P, mat='I', w=2.4, lean=8):
    """등줄기 가시: (y, 밑 z, 높이, 밑 길이)"""
    for y, z, h, L in P: add(prism(rp([(y, z), (y + L, z), (y + L * .5 - lean * .3, z + h * .6, L * .5), (y - lean, z + h), (y + L * .02, z + h * .42, L * .3)], .3, 3), -w, w, mat, 'x', ch=min(1.1, w * .45)))
def plate(Z, ang, prof, mat, t=1.6, n=9, x=0, tip=0, bow=0):
    """총열 둘레를 따라 휜 판. prof = [(y, 반지름, 반각°) …], tip 끝을 가운데로 뾰족하게, bow 가장자리를 뒤로"""
    R = []
    for i, (y, r, w) in enumerate(prof): T = np.linspace(-1, 1, n); u = i / (len(prof) - 1); A = [(ang + w * v) * D2R for v in T]; dy = [(tip * (1 - abs(v)) if i == len(prof) - 1 else 0) - bow * v * v * u for v in T]; R.append([(x + r * math.cos(a), y + d, Z + r * math.sin(a)) for a, d in zip(A, dy)] + [(x + (r + t) * math.cos(a), y + d, Z + (r + t) * math.sin(a)) for a, d in zip(A[::-1], dy[::-1])])
    return loft(R, mat, 'plate')
class Theme:
    """소재 하나 = 세트 하나. 총마다 메서드를 바꿔 새 총을 설계"""
    id = 'x'; acc = '#38bdf8'; A, W, K, M1, M2, LO = 'A', 'W', 'K', 'gm', 'gm2', 'gm'; GR, GP, PAD, TRIG, ST = 'poly', 'grip', 'rub', 'acc', 'steel'; low = 'W'; d = 4.2; sights = 'K'; glowline = True; cheekm = None
    def __init__(s, key): s.key = key; s.g = GUNS[key]
    # ── 모양 말투 ──
    def pal(s): pass
    def sect(s, p, d=0): return sec(p[0] - d, p[1], p[2] - d * .92, p[3], p[4], *p[5:], r=2.2 if not d else 1.6)
    def hull(s, st, mat=None, d=0, cap=0): return hull([(y, s.sect(p, d)) for y, p in st], mat or s.A, cap)
    def rec_st(s, g): y0, y1, zb, zt, hw = g.rc; z = 40; return [(y0, (hw * .87, z, zt - 2, .56, 12)), (y0 + 32, (hw, z, zt, .54, 13)), (y1 - 5, (hw, z, zt, .54, 13)), (y1, (hw * .96, z, zt - 1.2, .54, 12))]
    def fg_st(s, g): y0, y1, zb, zt, hw = g.fg; return [(y0, (hw * .97, zb + .7, zt - .7, .56, 13, .56, 13)), (y0 + 2, (hw, zb, zt, .56, 13, .56, 13)), (y1 - 12, (hw, zb, zt, .56, 13, .56, 13)), (y1, (hw * .88, zb + 3, zt - 3, .56, 11.5, .56, 11.5))]
    def rec_pat(s, g): return []            # 몸통에 파는 무늬
    def fore_pat(s, g): return []           # 앞덮개를 뚫는 무늬
    def fore_line(s, g): y0, y1, zb, zt, hw = g.fg; return [(y0 - 9, zb + 13), (y1 + 9, zb + 13)]
    def belly(s, g): pass                   # 아래 몸통의 색 판
    # ── 긴 총 ──
    def upper(s, g):
        st = smooth(s.rec_st(g), 14); y0, y1 = st[0][0], st[-1][0]; U = s.hull(st); pats = s.rec_pat(g); inn = s.hull([(y + (1.2 if y == y0 else -1.2 if y == y1 else 0), p) for y, p in st], s.K, d=s.d) if pats else None
        sp = s.split(g); trim(U, sp + [(sp[-1][0], 125), (sp[0][0], 125)], r=0); cut(U, s.cuts(g))
        if pats: gouge(U, pats, inn, s.K); rm(inn)
        add(bevel(U, .7, 1, 30)); return U
    def split(s, g): return g.split
    def cuts(s, g):
        C = [port(*g.port[:4], *g.port[4:])] if g.port else []; k = g.key
        if k in ('titan', 'nightfall', 'sentinel'): C.append(box(-5.6, 5.6, -84, -54, 80, 99, 'dark'))
        if k == 'falcon': C += [prism(rp([(0, 62), (0, 76), (8, 85), (82, 85), (90, 76), (90, 62)], 3, 4), 4, 40, 'dark', 'x'), box(-9.6, 40, -62, 4, 60, 85.6, 'dark', r=2)]
        if k == 'rail': C += [prism(rp([(0, 61), (0, 76), (8, 86), (90, 86), (98, 76), (98, 61)], 3, 4), 4, 45, 'dark', 'x'), box(-10.8, 45, -62, 4, 60, 87, 'dark', r=2)]
        if k == 'blitz': C.append(box(-45, -14, 32, 116, 61.6, 69, 'dark', r=2.6))
        if k == 'tempest': C.append(box(-45, -10, -38, 38, 59.8, 67, 'dark', r=2.6))
        if k == 'mist': C.append(box(-40, -9, -64, 10, 52, 59, 'dark', r=2.4))
        if k == 'wasp': C.append(box(-40, -9, 100, 176, 69.6, 74.6, 'dark', r=2.2))
        if k == 'hail': C.append(box(-12, 18, -40, 6, 88.4, 101.6, 'dark', r=2))
        return C
    def lower(s, g):
        lo = prism(rp(g.lo, 0, 4), -g.lhw, g.lhw, s.LO, 'x', ch=3.1); k = g.key
        if g.port: y0, y1 = g.port[:2]; cut(lo, box(-9, 45, y0, y1, g.port[2] - 9, g.port[2] + 10, 'dark'))
        if k in ('falcon', 'rail'): cut(lo, box(-9, 45, -62, 92, 50, 70, 'dark'))
        if k == 'tempest': cut(lo, box(-13, 13, 108, 162, 0, 44, 'dark'))
        if k == 'hammer': cut(lo, prism(rect(-9.6, 66, 9.6, 136, 4), 0, 34.5, 'dark', 'z'))
        if g.well: W = prism(rp(g.well, 0, 4), -g.whw, g.whw, s.LO, 'x', ch=3.2); a, b, w = g.wcut; well = lambda: prism(rect(-w, a, w, b, 2), -10, 54, 'dark', 'z'); cut(W, well()); cut(lo, well()); add(W)
        add(lo); s.belly(g)
    def rail(s, g, y0=None, y1=None): a, b, z, zb, hw = g.rail; return smartrail(a if y0 is None else y0, b if y1 is None else y1, z, hw, s.sights, zb=zb)
    def grip(s, g): k = g.key; add(sguard(43, 104, -1.6, 32 if k in ('hail', 'mist', 'nightfall') else 28, mat=s.M1)); add(tgrip(32 if k == 'hail' else 31, s.GR, s.M2))
    def steel(s, g):
        """약실 · 노리쇠 · 탄: 기본 총 그대로"""
        k = g.key; AR_ = prism(rp([(-17.4, -78.5), (-17.4, -71.5), (-12, -67), (12, -67), (17.4, -71.5), (17.4, -78.5), (12, -80.5), (-12, -80.5)], 1.8, 3), 81.8, 88.2, s.M2, 'z', ch=1.6) if k in ('titan', 'nightfall', 'sentinel') else None; core = lambda P, x: glow(prism(P, x - .05, x + .25, 'x', 'x'), 'core', 'glow_acc')
        if AR_:
            z = (60.4, 76.4) if k == 'titan' else (56, 68) if k == 'nightfall' else (61, 77); x = 16.6 if k == 'nightfall' else 14.7
            with Part('bolt'): add(AR_, box(-4.6, 4.6, -68, -22, 82.4, 86.8, s.M2, ch=.5), box(-4 if k != 'nightfall' else 8, x, -14, 67, *z, s.ST, ch=1.6)); m = (z[0] + z[1]) / 2; core(para(20, 62, m - 1.2, m + 1.2, 1), x)
            if k == 'nightfall': add(box(-15, 15, 0, 84, 50, 74, s.M1, ch=1))
        if k in ('falcon', 'rail'):
            r = 9.0 if k == 'falcon' else 10.2; e = 112 if k == 'falcon' else 120
            with Part('bolt'): add(lathe([(-74, r - 1.7), (-72, r), (e, r), (e + 1, r - 1)], s.ST, (0, 76), seg=32)); [add(lathe([(y, r - .4), (y + .01, r + .9), (y + 3.2, r + .9), (y + 3.21, r - .4)], s.M2, (0, 76), seg=32)) for y in (e - 21, e - 12)]; add(lathe([(-79, r * .6), (-78, r * .87), (-73, r - .4)], 'acc', (0, 76), seg=26)); glow(lathe([(18, r + .05), (18.2, r + .45), (78, r + .45), (78.2, r + .05)], 'x', (0, 76), 'y', 28, caps=False), 'core', 'glow_acc'); add(bolthandle(-41, 68, 18 if k == 'falcon' else 20, 44 if k == 'falcon' else 50, 17, mat=s.M2))
            with Part('case'): add(*battery((0, 91, 60), (0, 1, 0), 6.6, 48, s.ST, 'brass') if k == 'falcon' else battery((0, 94, 60), (0, 1, 0), 8.6, 62, s.ST, 'brass'))
        if k == 'storm': add(box(-10, 20, 62, 150, 58.6, 73, s.ST, ch=1.6), prism(rp([(98, 42), (100, 28, 3), (208, 28, 3), (208, 42)], 1, 2), -20, 20, s.M2, 'x', ch=2)); K_ = (31, 63.4, 30, (-14, 6, 26, 155, 60.6, 66))
        if k == 'blitz': add(box(-12, 23.4, 42, 140, 62.6, 83, s.ST, ch=1.8), box(-20, 20, 34, 150, 58, 62.4, s.M1)); K_ = (41, 65.3, 33, (-15, 6, 36, 178, 62.6, 68.4))
        if k == 'tempest': add(box(-13, 16.8, 30, 98, 62, 79, s.ST, ch=1.6)); K_ = (26, 63.4, 26.4, (-11, 6, 18, 90, 60.4, 66.4))
        if k == 'mist': add(box(-10, 10, 58, 110, 50, 76, s.M2, ch=1.5)); glow(box(-10.3, 10.3, 64, 104, 61.6, 63.6, 'x'), 'core', 'glow_acc'); K_ = (-28, 55.4, 22.6, (-10, 6, -34, 58, 52.6, 58.4))
        if k == 'wasp': add(box(-8, 13.2, 20, 78, 62.6, 76.4, s.ST, ch=1.4)); core(para(30, 68, 68.4, 70.6, 1), 13.2); K_ = (166, 72.1, 23.4, (-9, 6, 86, 160, 69, 75))
        if k in ('storm', 'blitz', 'tempest', 'mist', 'wasp'):
            with Part('bolt'): add(knob(*K_[:3], mat=s.M2)); add(box(*K_[3], s.M2, ch=.8))
        if k == 'hammer': add(box(-12, 15.4, 32, 96, 59, 75, s.ST, ch=1.6))
        if k == 'hail':
            core_ = box(-18, 20, 70, 154, 64, 98, s.M1, ch=1); cut(core_, box(-10, 40, 76, 148, 66, 92, 'dark', r=2)); add(core_)
            with Part('charging'): add(prism(rp([(-16, -34.5), (-16, -28), (-11, -24), (15, -24), (20, -28), (20, -34.5), (15, -36.5), (-11, -36.5)], 1.6, 3), 91, 98.6, s.M2, 'z', ch=1.6)); add(box(-6, 12, -26, 92, 92, 97.6, s.M2, ch=.6))
            with Part('bolt'): add(box(-8, 13.6, 74, 152, 68.4, 90, s.ST, ch=1.6)); core(para(88, 134, 78, 80.6, 1), 13.6)
            with Part('dust'): add(prism(rp([(79, 69.4), (145, 69.4), (145, 80), (79, 80)], 1.6, 3), 19.4, 21.4, s.M1, 'x', ch=.8)); glow(prism(rect(92, 73.6, 132, 75.2, .7), 21.35, 21.65, 'x', 'x'), 'glow', 'glow_acc')
            with Part('selector'): add(*lever(-1, 14, 50, 17.4, 4.6, 14, 8, s.M2), *lever(1, 14, 50, 17.4, 4.6, 12, 8, s.M2))
        trig(s.TRIG)
        R = {'titan': (16.6, (95.6, 9, 14.6)), 'nightfall': (17.8, (98, 9, 14.6)), 'sentinel': (17, (94, 8, 14.6)), 'falcon': (17, (94, 8, 14.2)), 'rail': (18.6, (88, 6, 14.6)), 'storm': (21.8, None), 'blitz': (23.8, None), 'tempest': (17.4, (96, 8, 13)), 'hammer': (16.6, None), 'wasp': (16.4, None), 'mist': (15.4, (94, 11, 14)), 'hail': (18, None)}[k]
        with Part('magrel'):
            add(rod((-R[0], 54, 24), (R[0], 54, 24), 3.5, s.M2, 20, .9))
            if R[1]: y, z, w = R[1]; add(prism(rp([(y, 27), (y + 6.6, 27), (y + 7.6, z + 4), (y + 3.8, z), (y, z + 4)], 1.8, 3), -w, w, s.M2, 'x', ch=1.4))
    def optic(s, g):
        if g.holo:
            with Part('root', 'optic'): y, zr, zs, w, h, L, ly = g.holo; add(holosight(y, zr, zs, mat=s.sights, w=w, h=h, L=L, ly=ly, shell=s.A))
        if g.scope:
            with Part('root', 'optic'): y0, y1, z, R, zr, legs = g.scope; add(digiscope(y0, y1, z, R, zr, mat=s.sights, shell=s.A, legs=legs))
    def irons(s, g):
        if not g.iron: return
        yr, yf, z = g.iron; k = g.key; zr = {'titan': 96, 'hail': 134, 'storm': 111, 'hammer': 90, 'wasp': 93}[k]; zf = {'titan': 96, 'hail': 108, 'storm': 90, 'hammer': 80.6, 'wasp': 93}[k]
        if k == 'hail':
            with Part('root', 'ironr'): s.handle(g)
        with Part('cover' if k == 'storm' else 'root', 'ironr'): add(ringr(yr, zr, z, mat=s.sights, r=6.0 if k in ('storm', 'wasp') else 6.2 if k == 'hail' else 6.6))
        with Part('root', 'irons'): s.front(g, yf, zf, z)
    def front(s, g, y, zr, zs): k = g.key; add(ringf(y, zr, zs, mat=s.sights, w=4.6 if k == 'hammer' else 5.8, L=24 if k == 'wasp' else 36 if k == 'hail' else 32, r=6.6 if k == 'wasp' else 7.4))
    def handle(s, g):
        if g.key == 'hail': add(prism(rp([(-4, 109), (8, 125, 4), (22, 134, 6), (206, 134, 6), (226, 124, 5), (240, 109), (222, 109), (208, 119, 6), (196, 124.6, 5), (32, 124.6, 5), (20, 118, 4), (14, 109)], 0, 5), -8.6, 8.6, s.M1, 'x', ch=2.4)); add(prism([(-6.6, 130.4), (-8.0, 134.2), (-6.0, 137.0), (6.0, 137.0), (8.0, 134.2), (6.6, 130.4)], 26, 202, s.A, 'y', ch=1.0)); [glow(box(*sorted((q * 8.6, q * 8.85)), 40, 190, 128.4, 129.6, 'x'), 'glow', 'glow_acc', cat='ironr') for q in (-1, 1)]
        if g.key == 'blitz': add(prism(rp([(92, 104), (106, 118, 7), (122, 124.6, 7), (206, 124.6, 9), (222, 116, 6), (230, 104), (214, 104), (206, 112, 5), (198, 115.4, 4), (126, 115.4, 4), (118, 111, 4), (110, 104)], 0, 5), -7.4, 7.4, s.M2, 'x', ch=2.4)); add(prism(rp([(-8.4, 116.4), (-8.4, 124), (-5, 127.4), (5, 127.4), (8.4, 124), (8.4, 116.4), (5, 114.4), (-5, 114.4)], 1.4, 3), 132, 194, s.GP, 'y', ch=1.6))
    def shellfore(s, g, st, pats=(), line=None, wall=3.0, coil=True, cap=True, r=None, mat=None, low=None, back=True):
        """속이 빈 앞덮개: 무늬로 뚫린 구멍 속에 가속 코일"""
        st = smooth(st, 12); y0, y1 = st[0][0], st[-1][0]; G = s.hull(st, mat); cut(G, s.hull([(y0 - 4, st[0][1])] + st[1:-1] + [(y1 + 1, st[-1][1])], 'dark', d=wall)); thru(G, list(pats), s.K)
        if line: G, lo = split_by(G, line, matlow=low or s.low); add(bevel(lo, .5, 1, 30))
        add(bevel(G, .6, 1, 30)); zb, zt, hw = st[0][1][1], st[0][1][2], st[0][1][0]; r = r or (11 if g.key in ('rail', 'tempest') else 8.6)
        if back: add(prism(rp([(-hw * .77, zb + 10), (-hw * .77, zt - 11), (-hw * .4, zt - 4), (hw * .4, zt - 4), (hw * .77, zt - 11), (hw * .77, zb + 10), (hw * .4, zb + 3), (-hw * .4, zb + 3)], 2, 3), y0 - 7, y0 + 3, s.M2, 'y'))
        if cap: p = st[-1][1]; add(s.hull([(y1 - 5, p), (y1 - 3, p)], s.M2, d=wall + .1))
        if coil: add(accel(y0 - 2, y1 - 6, g.Z, r, max(3, int((y1 - y0) / 26)), 4.2, mat=s.M2, seg=16))
        return G
    def fore(s, g):
        if g.key == 'hammer': return s.pump(g)
        if not g.fg: return
        s.shellfore(g, s.fg_st(g), s.fore_pat(g), s.fore_line(g))
    def pump(s, g):
        for q in (-1, 1): add(box(*sorted((q * 9.4, q * 12.4)), 60, 216, 40.6, 46.4, s.ST, ch=.6))
        P = hull([(206, sec(18, 27, 60, .8, 5, .62, 9, 2.4)), (214, sec(20.2, 24.6, 63, .8, 6, .6, 11, 2.6)), (366, sec(20.2, 24.6, 63, .8, 6, .6, 11, 2.6)), (378, sec(17.4, 28, 60, .8, 5, .62, 9, 2.4))], s.A, 0); cut(P, prism(rp([(-14.8, 80), (-14.8, 54), (-11.2, 33.4), (11.2, 33.4), (14.8, 54), (14.8, 80)], 3, 3), 190, 400, 'dark', 'y')); s.pump_cut(g, P); add(P); add(lathe([(210, 10), (374, 10)], s.ST, (0, 43), seg=24))
    def pump_cut(s, g, P): cut(P, *[prism(rp([(232 + 15 * i, 20), (237 + 15 * i, 20), (241 + 15 * i, 52), (236 + 15 * i, 52)], 1.4, 2), *sorted((q * 18.6, q * 30)), s.K, 'x') for i in range(9) for q in (-1, 1)])
    def barrel(s, g):
        k = g.key
        if k == 'hammer':
            Z = g.Z; add(lathe([(143, 10.4), (560, 10.4), (561, 11.6), (573.4, 11.6), (574.2, 10.8), (574.2, 8.4), (556, 7.6)], s.ST, (0, Z), seg=40, caps=False)); glow(lathe([(557, 7.65), (557.1, .02)], 'x', (0, Z), 'y', 28, caps=False), 'core', 'glow_acc'); add(accel(150, 330, Z, 10.8, 7, 5, mat=s.M2, flange=False)); s.shroud(g); s.hamuz(g); return
        if g.bar: y0, y1, r = g.bar; add(gbarrel(y0, y1, g.Z, r, mat=s.ST)); s.band(g)
    def hamuz(s, g): pass                   # 산탄총 총구 장식
    def band(s, g): # 총열 가운데 띠
        y0, y1, r = g.bar; L = y1 - y0
        if L < 60: return
        for m in ((y0 + L * .42,) if L < 200 else (y0 + L * .22, y0 + L * .62)): add(lathe([(m - 9, r + .8), (m - 8, r + 4.4), (m + 8, r + 4.4), (m + 9, r + .8)], s.M1, (0, g.Z), seg=36)); glow(lathe([(m - 2, r + 4.42), (m - 1.7, r + 4.7), (m + 1.7, r + 4.7), (m + 2, r + 4.42)], 'x', (0, g.Z), 'y', 36, caps=False), 'core', 'glow_acc')
    def shroud(s, g): # 산탄총 방열 덮개
        Z = g.Z; k = lathe([(146, 13.6), (147, 14.8), (331, 14.8), (332, 13.6)], s.K, (0, Z), seg=48); cut(k, round_(Z, s.shroud_pat(g), angs=(28, 68, 112, 152))); cut(k, lathe([(140, 12.4), (340, 12.4)], 'dark', (0, Z), 'y', 40)); add(k)
    def shroud_pat(s, g): return [stadium(158 + 28 * i, 0, 176 + 28 * i, 0, 3.2, 6) for i in range(6)]
    def tube(s, g): # 산탄총 아래 탄창관 + 묶음 고리
        y0, y1, r, z = g.tube; add(lathe([(y0, r), (508, r), (508.4, r + 1.4), (520, r + 1.4), (521.6, r), (524, 6)], s.M1, (0, z), seg=36)); glow(lathe([(512, r + 1.42), (512.4, r + 1.7), (515.6, r + 1.7), (516, r + 1.42)], 'x', (0, z), 'y', 36, caps=False), 'core', 'glow_acc'); s.clamp(g)
    def clamp(s, g): add(prism(rp([(-7, 32), (-13, 40), (-13, 70), (-8, 82), (8, 82), (13, 70), (13, 40), (7, 32)], 3, 4), 468, 482, s.M2, 'y', ch=1.6))
    def rack(s, g): # 왼쪽 산탄 걸이
        add(prism(rp([(0, 47), (80, 47), (80, 66), (0, 66)], 3, 3), -22, -17, s.K, 'x', ch=1.2)); [add(*battery((-24.2, 9.6 + 20 * i, 40), (0, 0, 1), 8.2, 38)) for i in range(4)]; [add(prism(rp([(20 * i, 51), (20 * i + 19.2, 51), (20 * i + 19.2, 62), (20 * i, 62)], 2, 3), -28.6, -20, s.K, 'x', ch=2.4)) for i in range(4)]
    def muz(s, g):
        k = g.key; y0, y1, R = g.muz[:3]
        if k in ('mist', 'nightfall'): add(supcan(y0, y1, g.Z, R, mat=s.A, ring=s.K)); add(lathe([(y0 + 1.4, R + .2), (y0 + 2.4, R + .8), (y0 + 15, R + .8), (y0 + 16, R + .2)], 'knurl', (0, g.Z), seg=52))
        elif k in ('titan', 'sentinel', 'rail', 'blitz'): add(boxbrake(y0, y1, g.Z, 5, R, R * .94, 2, mat=s.M1))
        else: add(birdcage(y0, y1, g.Z, 5, R, 6, mat=s.M1))
    def stock(s, g):
        yb, yf, toe, zt, hw, neck = g.stk; add(buttstock(yf, yb, zt, neck, toe, hw, mat=s.A, low=s.LO, padm=s.PAD)); s.hinge(g)
    def hinge(s, g, w=None): yb, yf, toe, zt, hw, neck = g.stk; add(prism(rp([(yf - 5.4, neck + 2), (yf + .6, neck + 2), (yf + .6, zt - 2), (yf - 5.4, zt - 4)], 1, 2), -(w or hw - .8), w or hw - .8, s.M2, 'x', ch=1.4))
    def cheek(s, g):
        if not g.cheek: return
        a, b = g.cheek; hw = g.stk[4]; zt = g.stk[3]; k = (hw - 1.8) / 13.2; add(hull([(a, sec(11.6 * k, zt - 11, zt + 7, .6, 8, .7, 4, 2)), (a + 6, sec(13.2 * k, zt - 12, zt + 9.6, .6, 9, .7, 4, 2)), (b - 10, sec(13.2 * k, zt - 11, zt + 10.6, .6, 9, .7, 4, 2)), (b, sec(11.6 * k, zt - 10, zt + 7, .6, 8, .7, 4, 2))], s.cheekm or s.M2, 0))
    def solidstock(s, g, out, pats=(), lowline=None, low=None, pad=None, hwk=(1, 1.06, 1), ch=None, sides=None):
        """옆 윤곽(out: y,z[,둥글기])으로 오려 낸 입체 개머리판. 무늬를 고른 깊이로 팜"""
        yb, yf, toe, zt, hw, neck = g.stk; ys = [p[0] for p in out]; a, b = min(ys), max(ys); st = smooth(sides or [(a - .5, (hw * hwk[2], toe - 30, zt - 4, .56, 11)), ((a + b) / 2, (hw * hwk[1], toe - 30, zt + .6, .54, 13)), (b + .2, (hw * hwk[0], toe - 30, zt, .56, 12))], 14); B = s.hull(st); trim(B, rp(out, 0, 5), r=0); inn = s.hull(st, s.K, d=4)
        gouge(B, list(pats), inn, s.K) if pats else None; rm(inn)
        if lowline: B, lo = split_by(B, lowline, matlow=low or s.low); add(bevel(lo, .6, 1, 30))
        add(bevel(B, .7, 1, 30))
        if pad: add(prism(rp(pad, 0, 5), -hw + .4, hw - .4, s.PAD, 'x', ch=3.8))
        return B
    def box_(s, g): # 탄창이 상자가 아닌 총들
        pass
    def mag(s, g):
        k = g.key; m = g.mag
        if k == 'storm':
            X = prism(rp([(103, 27, 4), (205, 27, 4), (205, -80, 9), (196, -88, 6), (112, -88, 6), (103, -80, 9)], 0, 5), -26, 26, s.A, 'x', ch=4.6); s.magbox(g, X); add(X); add(prism(rp([(100.6, 13), (207.4, 13), (207.4, 29.6), (100.6, 29.6)], 3, 4), -27, 27, s.M1, 'x', ch=3)); add(prism(rp([(120, 26), (190, 26), (190, 46), (120, 46)], 2, 3), -14, 14, s.M2, 'x', ch=1.4)); [add(*slug((-10, 132 + 12 * i, 48.4), (1, 0, 0), 3.8, 24)) for i in range(4)]; return
        if g.drum:
            y, z, R, hw = g.drum; s.drum(g, y, z, R, hw)
            if k == 'blitz': add(prism(rp([(106, 34), (106, 8), (178, 8), (178, 34)], 2, 3), -16, 16, s.M1, 'x', ch=1.6)); [add(*slug((-13, 126 + 14 * i, 30), (1, 0, 0), 5.0, 30)) for i in range(3)]
            else: add(prism(rp([(106, 32), (106, 10), (162, 10), (162, 32)], 2, 3), -12, 12, s.M1, 'x', ch=1.4)); add(*battery((0, 112, 24.5), (0, 1, 0), 8.4, 46))
            return
        if m is None: return
        a, b = {'titan': (27, 106), 'nightfall': (27, 104), 'hail': (40, 146), 'sentinel': (22, 98), 'falcon': (22, 80), 'rail': (24, 94), 'wasp': (99, 127), 'mist': (14, 110), 'swarm': (98, 141)}[k]; s.magbody(g, m, a, b); s.slugs(k)
    def slugs(s, k):
        two = lambda x, y, z, dz, dy, r, L: [add(*slug((-x if i else x, y, z - i * dz), (0, 1, dy), r, L)) for i in (0, 1)]; one = lambda y, z, r, L: add(*slug((0, y, z), (0, 1, .04), r, L))
        {'titan': lambda: two(3.4, 115, 12.6, 5, .04, 4.0, 30), 'nightfall': lambda: two(3.4, 119, 13.6, 5, .04, 4.0, 30), 'hail': lambda: two(3.4, 100, 31, 5, .04, 4.0, 32), 'sentinel': lambda: two(3.4, 111, 11.6, 5, .04, 4.0, 32), 'falcon': lambda: one(109, 9, 6.0, 36), 'rail': lambda: one(104, 10, 8.0, 42), 'mist': lambda: two(3, 108, 14, 4.8, 0, 3.8, 26)}.get(k, lambda: two(3, 12, 27.5, 4.6, 0, 3.5, 23))()
    def magbox(s, g, X): pass
    def drum(s, g, y, z, R, hw): add(drum(y, z, R, hw, mat=s.M1, shell=s.A, n=9 if g.key == 'blitz' else 7, ribs=8 if g.key == 'blitz' else 6))
    def magbody(s, g, m, a, b):
        """상자 탄창: 어두운 틀 + 소재 무늬로 뚫린 옆판 속에 남은 탄 빛"""
        add(m.seg(0, m.L - 6, mat=s.K, ch=1.0, r=3.2)); cut(GROUPS[('mag', 'body')][-1], m.seg(-6, 9, dh=-2.4, dd=-2.6, mat='dark', ch=0, n=1)); add(m.seg(m.L - 9, m.L, dh=1.5, dd=2.2, mat=s.M2, ch=2.0, n=1, r=3.4)); P = m.seg(a, b, dh=1.5, dd=-1.6, mat=s.A, ch=1.2, r=2.4); pats, lit = s.mag_pat(g, m, a, b); add(P)
        if pats: thru(P, pats, s.K, x0=m.hw - .6); bevel(P, .5, 1, 30)
        for p in lit: gl(p, m.hw + .5, name='cell')
    def mag_pat(s, g, m, a, b): # 기본: 빗금 넷
        n = max(2, int((b - a) / 17)); p = (b - a - 9) / n; P = lambda t, w, k: [m.p(t, k), m.p(t + w, k), m.p(t + w + 4, -k), m.p(t + 4, -k)]; w = p * .66; return [ccw(P(a + 3.4 + p * i, w, 7)) for i in range(n)], [ccw(P(a + 3.4 + p * i + w * .16, w * .68, 5.6)) for i in range(n)]
    # ── 권총 ──
    def sl_st(s, g): y0, y1, zb, zt, hw = g.sl; tc, tw = (9, .56) if g.key == 'whisper' else (8, .62); e = {'hx9': (.91, 2.8, 19), 'whisper': (.905, 2.6, 16), 'swarm': (.944, .8, 1.4)}[g.key]; return [(y0, (hw * .93, 38, zt - 2.6, tw, tc)), (y0 + 6, (hw, 38, zt, tw, tc)), (y1 - e[2], (hw, 38, zt, tw, tc)), (y1, (hw * e[0], 38, zt - e[1], tw, tc))]
    def sl_pat(s, g): return []
    def sl_split(s, g): y0, y1, zb = g.sl[:3]; return [(y0, zb), (y1 - 9, zb), (y1, zb + 5)] if g.key != 'swarm' else [(y0, zb), (y1 + 1, zb)]
    def slide(s, g):
        k = g.key; y0, y1, zb, zt, hw = g.sl; st = smooth(s.sl_st(g), 12); U = s.hull(st); pats = s.sl_pat(g); L = s.sl_split(g); trim(U, L + [(L[-1][0], 100), (L[0][0], 100)], r=0); cut(U, box(-6.6, 30, 40, 84 if k != 'whisper' else 80, 60.5, 95, 'dark', r=2, ax='x'))
        if k != 'swarm': bore(U, y1, 7.4 if k == 'hx9' else 6.9, g.Z, 22)
        if k == 'hx9': cut(U, lathe([(160, 3.4), (180, 3.4)], 'dark', (0, 52.4), 'y', 20))
        if k != 'whisper': cut(U, box(-hw + 3.4, hw - 3.4, 92, 190 if k == 'swarm' else 152, 40, zt - 4, 'dark'))   # 속을 비워 코일이 보이게
        thru(U, pats, s.K, x0=4); add(bevel(U, .5, 1, 30)); add(box(-8.6 if k != 'whisper' else -8.2, 8.6 if k != 'whisper' else 8.2, 32, 92 if k != 'whisper' else 88, 52, zt - 2, s.ST, ch=1.6))
        if k == 'hx9': add(lathe([(150, 6.9), (178, 6.9), (178.8, 6.2), (178.8, 4.6), (170, 4.2)], s.ST, (0, 63), seg=32, caps=False)); glow(lathe([(171, 4.25), (171.1, .02)], 'x', (0, 63), 'y', 20, caps=False), 'core', 'glow_acc'); add(lathe([(150, 3.0), (176.4, 3.0), (177, 2.4)], s.M2, (0, 52.4), seg=18)); add(accel(92, 152, 63, 6.6, 4, 4, mat=s.M2))
        return U
    def frame_line(s, g): f = g.fr; return [(-37, 47), (-37.4, 43, 2), (-22, 37.5, 7), (-10, 31, 6), (4, 29), (92, 29), (101, 31, 5), (f - 1, 31, 3), (f, 36), (f, 47)]
    def frame(s, g):
        k = g.key; f = g.fr; hw = 12.6 if k == 'whisper' else 13.0; F = prism(rp(s.frame_line(g), 0, 4), -hw, hw, s.LO, 'x', ch=2.6); n = {'hx9': 4, 'swarm': 6, 'whisper': 3}[k]; y = 112 if k == 'whisper' else 116; cut(F, *[prism(rect(y + 13 * i, 20, y + 5 + 13 * i, 33.4, .8), -30, 30, 'dark', 'x') for i in range(n)], box(-20, -hw + 2.3, 104, f - 5, 35.6, 38.6, 'dark'), box(hw - 2.3, 20, 104, f - 5, 35.6, 38.6, 'dark')); add(F); add(box(-hw + 4, hw - 4, -30, f - 5, 46, 48.2, s.M2))
    def sidearm(s, g):
        k = g.key
        with Part('slide'): s.slide(g)
        if k == 'swarm':
            with Part('slide', 'barrel'): add(accel(92, 196, 63, 6.6, 7, 3.6, mat=s.M2))
            with Part('slide', 'muz'): s.comp(g)
        if k == 'whisper':
            add(lathe([(140, 6.4), (158, 6.4)], s.ST, (0, 62), seg=28))
            with Part('root', 'sup'): add(lathe([(156, 6.6), (157, 9.6), (161.5, 9.6), (164, 12)], s.M2, (0, 62), seg=32)); s.can(g)
        s.frame(g); add(sguard(43, 102, 1.0, 31, mat=s.M1)); add(tgrip(32, s.GR, s.M2, tail=False)); yr, yf, z, zs = g.sights; s.psights(g, yr, yf, z, zs); trig(s.TRIG)
        with Part('magrel'): add(rod((-15.6, 54, 24), (15.6, 54, 24), 3.4, s.M2, 20, .9))
        with Part('mag'):
            if k == 'swarm': s.mag(g)
            else: add(cellmag(g.mag, sides=False, base=False, win=(30, 84), segs=5, mat=s.K)); s.base(g); add(*[q for i in (0, 1) for q in slug((-3 if i else 3, 12, 27.5 - i * 4.6), (0, 1, 0), 3.6, 24)])
    def base(s, g): add(mbase(mat=s.M2))
    def psights(s, g, yr, yf, z, zs): pirons(yr, yf, z, z, zs, mat=s.sights)
    def comp(s, g): # 기관권총 총구 덩어리
        sl_ = lambda hw, zt, zb=47: sec(hw, zb, zt, .62, 8, r=1.8); c = hull([(197.6, sl_(11.8, 77.2, 48)), (199, sl_(12.6, 78.2)), (229, sl_(12.6, 78.2)), (235, sl_(10.8, 75.6, 49.6))], s.M1, 0); cut(c, lathe([(204, 6.6), (232, 6.6), (236, 8)], 'dark', (0, 63), 'y', 30), *slots(207, 227, 57, 69, 2, 5, 4, 1.8, 5), *[prism(rect(-6, 206.6 + 11.6 * i, 6, 213.6 + 11.6 * i, 2), 64, 95, 'dark', 'z') for i in range(2)]); add(c); glow(lathe([(204.1, 6.5), (204.2, .02)], 'x', (0, 63), 'y', 22, caps=False), 'core', 'glow_acc')
    def can(s, g): add(supcan(163.5, 317, 62, 15.2, mat=s.A, bands=(.15, .91), n=6)); add(lathe([(164.5, 15.4), (165.5, 15.9), (181, 15.9), (182, 15.4)], 'knurl', (0, 62), seg=48))
    # ── 쌍열 산탄총 ──
    def punk(s, g):
        Z, X0 = g.Z, g.X0
        with Part('barrels'):
            for q in (-1, 1): s.pbarrel(g, q)
            s.rib(g); add(prism([(-4, 44), (-4, 54), (4, 54), (4, 44)], 100, 240, s.M1, 'y')); s.hingeblock(g); s.pfore(g); add(prism(rp([(79, 30, 3), (92, 28), (92, 40), (79, 40)], 1.5, 3), -6.8, 6.8, s.M2, 'x', ch=1.2)); add(prism(rp([(206, 34), (215, 40, 3), (215, 50), (206, 50)], 0, 3), -9, 9, s.M2, 'x', ch=1.4))
        s.pbody(g)
        for q in (-1, 1): add(lathe([(q * 15, 8.6), (q * 17.0, 8.6), (q * 17.8, 7.8), (q * 17.8, 5.0), (q * 16.8, 4.4)], s.M2, (74, 38), 'x', 30)); glow(lathe([(q * 16.82, 4.3), (q * 17.0, 3.0), (q * 17.0, .02)], 'x', (74, 38), 'x', 20, caps=False), 'core', 'glow_acc')
        with Part('lever'): s.plever(g)
        add(sguard(43, 100, -.4, 31, mat=s.M1)); add(tgrip(32, s.GR, s.M2, z0=-78, capz=13, tail=False))
        with Part('root', 'ironr'):
            b = prism(rp([(69, 77.6), (71, 80), (73.4, 84.4), (76, 86), (79, 86), (82, 77.6)], .8, 2), -7, 7, s.sights, 'x', ch=.9); cut(b, box(-3.6, 3.6, 60, 90, 80.4, 95, s.sights, r=.8, ax='y')); add(b); [trit((q * 5.3, 72.5, 83.4), .8, 'trit_r', d=(0, -1, .5), cat='ironr', bone='root') for q in (-1, 1)]
        with Part('barrels', 'irons'): s.pfront(g)
        trig(s.TRIG)
        with Part('magrel'): add(*[prism(rp([(50, 20), (58, 20), (58, 28), (50, 28)], 2, 3), *sorted((q * 12, q * 15.6)), s.M2, 'x', ch=.8) for q in (-1, 1)])
        with Part('shell', 'held_base0'): [add(*battery((q * 8.2, -.4, 0), (0, 1, 0), 7.6, 53)) for q in (-1, 1)]
    def pbarrel(s, g, q): add(lathe([(84, 8.5), (240, 8.5), (240.6, 9.3), (249, 9.3), (250, 8.4), (250, 6.8), (236, 6.2)], s.ST, (q * g.X0, g.Z), seg=40, caps=False)); glow(lathe([(236.4, 6.25), (236.5, .02)], 'x', (q * g.X0, g.Z), 'y', 26, caps=False), 'core', 'glow_acc')
    def rib(s, g): R = prism([(-5.0, 64), (-5.0, 76), (-3.8, 77.4), (3.8, 77.4), (5.0, 76), (5.0, 64)], 100, 247, s.M1, 'y', ch=.6); cut(R, *[prism(p, -20, 20, 'dark', 'x') for p in s.rib_pat(g)]); add(R)
    def rib_pat(s, g): return [para(114 + 21 * i, 129 + 21 * i, 69.4, 73.6, 3, 1.4) for i in range(6)]
    def hingeblock(s, g): add(prism(rp([(-17, 40), (-17.4, 66), (-10, 78), (10, 78), (17.4, 66), (17, 40), (11, 30), (-11, 30)], 2.4, 4), 84, 106, s.A, 'y', ch=1.6))
    def pfore_st(s, g): return [(107.4, (18, 29, 62, .98, .5, .56, 12)), (110, (18.6, 28.4, 62, .98, .5, .56, 12)), (204, (18.6, 28.4, 62, .98, .5, .56, 12)), (206, (18, 29, 62, .98, .5, .56, 12))]
    def pfore(s, g):
        H = s.hull(s.pfore_st(g)); y1 = s.pfore_st(g)[-1][0]; cut(H, *[lathe([(100, 8.7), (y1 + 20, 8.7)], 'dark', (q * g.X0, g.Z), 'y', 36) for q in (-1, 1)], prism(rect(-g.X0, 56, g.X0, 80), 100, y1 + 20, 'dark', 'y')); thru(H, s.pfore_pat(g), s.K, x0=5); add(bevel(H, .6, 1, 30)); add(prism(rp([(-8, 33), (-13.4, 43), (-13.4, 50), (13.4, 50), (13.4, 43), (8, 33)], 1, 2), 110, min(203, y1 - 3), s.M2, 'y')); glow(prism(rect(-13.7, 43, 13.7, 45, .6), 118, min(196, y1 - 10), 'x', 'y'), 'core', 'glow_acc')
    def pfore_pat(s, g): return [para(120 + 15.4 * i, 130 + 15.4 * i, 38, 50, 5, 2) for i in range(5)]
    PB = [(-33, 38, 4), (-33, 50, 5), (-14, 55.8, 10), (9, 57.2, 14), (30, 64.4, 14), (52, 75, 10), (66, 79), (82.4, 79), (82.4, 32, 5), (60, 29), (-12, 29, 8), (-27, 32, 5)]
    PP = [(-24, 38, 3), (-22, 47, 5), (6, 51, 14), (30, 58.6, 14), (52, 69, 8), (62, 71, 3), (62, 40, 4), (52, 34.6, 4), (-18, 34.6, 4)]
    def pbody(s, g): add(prism(rp(s.PB, 0, 5), -15.4, 15.4, s.LO, 'x', ch=3.0)); P = prism(rp(s.PP, 0, 5), -16.8, 16.8, s.A, 'x', ch=1.4); pats = s.pbody_pat(g); thru(P, pats, s.K, x0=15.5); add(bevel(P, .5, 1, 30) if pats else P)
    def pbody_pat(s, g): return []
    def plever(s, g): add(prism(rp([(-30, 56.4, 2), (-25, 61.4, 3), (-4, 62.0), (6, 62.4, 2), (9, 59.0, 2), (4, 55), (-20, 53)], 0, 3), -5.6, 5.6, s.M2, 'x', ch=1.2)); add(lathe([(54, 5), (63.0, 5), (63.8, 4.2)], s.M2, (0, 2), 'z', 20))
    def pfront(s, g): add(prism(rp([(228, 76), (231, 84.8), (232.6, 85.6), (235, 85.6), (245, 76)], .6, 2), -1.5, 1.5, s.sights, 'x', ch=.4)); trit((0, 230.4, 83.4), .95, 'front_trit', d=(0, -1, .5), cat='irons', bone='barrels')
    # ── 리볼버 ──
    def highnoon(s, g):
        Z = 60
        with Part('cyl'): s.cylinder(g)
        F = prism(rp([(-30, 40, 5), (-30, 52, 6), (-22, 67, 8), (-8, 80, 4), (4, 85, 3), (98, 86.6), (98, 30), (4, 30), (-16, 30, 8)], 0, 4), -13.4, 13.4, s.LO, 'x', ch=2.6); cut(F, box(-40, 40, 15.2, 83.6, 38.8, 81.4, 'gm', r=2.5), box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(F); s.hnpanel(g)
        add(lathe([(-15.4, 7.6), (-17.6, 7.6), (-18.2, 6.8), (-18.2, 4.4), (-17.4, 4)], s.M2, (-6, 55), 'x', 30)); glow(lathe([(-17.42, 3.9), (-17.6, 2.6), (-17.6, .02)], 'x', (-6, 55), 'x', 20, caps=False), 'core', 'glow_acc')
        s.hnbarrel(g); add(smartrail(16, 92, 88.4, 6.6, s.sights, 84, slots=False)); pirons(-1, 217, 84.6, 84.6, 90.6, bone='root', mat=s.sights)
        with Part('hammer'): s.hnhammer(g)
        add(sguard(43, 100, 0.6, 32, mat=s.M1)); add(tgrip(33, s.GR, s.M2, hw=15.6, tail=False)); add(mbase(-65.6, 9.4, 15.8, mat=s.M2)); trig(s.TRIG)
        with Part('magrel'): add(*[prism(rp([(50, 20), (58, 20), (58, 28), (50, 28)], 2, 3), *sorted((q * 12, q * 15.4)), s.M2, 'x', ch=.8) for q in (-1, 1)])
        with Part('shell', 'sl_case0'): add(lathe([(-16, 10), (-14, 14), (-6, 14), (-4, 17), (2, 17), (3, 15)], s.M2, (0, 0), seg=30)); [add(*battery((12.4 * math.cos((60 * i + 30) * D2R), 0, 12.4 * math.sin((60 * i + 30) * D2R)), (0, 1, 0), 5.6, 40, s.ST, 'brass')) for i in range(6)]
    def cylinder(s, g, mat=None):
        Z = 60; d = lathe([(16.4, 17.0), (17.6, 18.6), (19, 19.4), (78, 19.4), (81.4, 17.0)], mat or s.ST, (0, Z), seg=72); C = s.flutes(g)
        for i in range(6): b = (60 * i + 30) * D2R; C.append(lathe([(74, 5.4), (84, 5.4)], 'dark', (12.4 * math.cos(b), Z + 12.4 * math.sin(b)), 'y', 24)); m = Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(-b, 4, 'Y'); P, L = s.cylwin(g); C.append(xf(prism(P, 17.2, 26, 'dark', 'x'), m)); glow(xf(prism(L, 17.1, 17.8, 'x', 'x'), m), 'cell', 'glow_acc')
        cut(d, C); add(d); add(lathe([(81, 7.4), (83, 6.6), (83, 3)], s.M2, (0, Z), seg=24)); [glow(lathe([(74.1, 5.2), (75.2, 3.4), (75.6, .02)], 'x', (12.4 * math.cos((60 * i + 30) * D2R), Z + 12.4 * math.sin((60 * i + 30) * D2R)), 'y', 18, caps=False), 'cell', 'glow_acc') for i in range(6)]
    def flutes(s, g): return [rod((23.2 * math.cos(a), 44, 60 + 23.2 * math.sin(a)), (23.2 * math.cos(a), 90, 60 + 23.2 * math.sin(a)), 6.6, s.ST, 24, 3) for a in (60 * i * D2R for i in range(6))]
    def cylwin(s, g): return stadium(28, 0, 41, 0, 2.2, 6), stadium(28.4, 0, 40.6, 0, 1.7, 6)
    def hnpanel(s, g): W = prism(rp([(-26.4, 39), (-26.4, 52, 6), (-19, 66, 6), (-7, 77, 4), (11.6, 79, 3), (11.6, 42, 3), (4, 36, 3), (-22, 36, 3)], 0, 3), -15.6, 15.6, s.A, 'x', ch=2.4); cut(W, box(-4.4, 4.4, -40, 0, 69, 100, 'dark')); add(W); add(prism(rp([(85, 78), (96, 78), (96, 32), (90, 32), (85, 38)], 1.5, 3), -14.6, 14.6, s.A, 'x', ch=2.0))
    def hn_st(s, g): a = lambda k, z1=86.6: (12.8 * k, 44, z1, .50, 11 * k); return [(96.4, a(1)), (220, a(1)), (234, a(.9, 85))]
    def hn_pat(s, g): return [para(110 + 22 * i, 125 + 22 * i, 78.6, 82.8, 3, 1.6) for i in range(5)]
    def hnlug(s, g): add(prism(rp([(96.4, 45.6), (96.4, 33, 4), (212, 33, 9), (234, 45.6, 2)], 0, 5), -11.6, 11.6, s.LO, 'x', ch=3.4))
    def hnbarrel(s, g):
        st = smooth(s.hn_st(g), 12); U = s.hull(st); e = st[-1][0]; trim(U, [(96, 46), (e + 1, 46), (e + 1, 98), (96, 98)], r=0); thru(U, s.hn_pat(g), s.K, x0=3); cut(U, lathe([(214, 10.2), (e + 6, 10.2)], 'dark', (0, 60), 'y', 34)); add(bevel(U, .5, 1, 30)); s.hnlug(g); s.hnmuz(g)
    def hnmuz(s, g):
        with Part('root', 'barrel'): add(lathe([(94, 8.5), (235, 8.5), (236, 7.6), (236, 6.4), (228, 5.6)], s.ST, (0, 60), seg=36, caps=False)); add(lathe([(224, 9.9), (235.4, 9.9), (236.2, 9.0), (236.2, 8.4)], s.M2, (0, 60), seg=36, caps=False)); glow(lathe([(228.4, 5.65), (228.5, .02)], 'x', (0, 60), 'y', 24, caps=False), 'core', 'glow_acc')
    def hnhammer(s, g): add(prism(rp([(-1, 70), (-6, 75, 3), (-13, 78, 5), (-22, 83, 1.5), (-20.4, 86.6, 1.5), (-8, 84.4, 6), (0, 78, 3), (1, 70)], 0, 4), -3.4, 3.4, s.M2, 'x', ch=.9))
    # ── 칼 (손잡이·동작은 그대로, 칼날·코등이·자루끝은 소재마다) ──
    GUARD = [(4, 30, 3), (8, 40, 3), (22, 43), (50, 43), (62, 39, 4), (61, 31, 3), (48, 28), (14, 27)]; POM = [(-13, -69), (25, -69), (21, -83, 5), (-6, -83, 5)]
    def knife(s, g):
        s.blade(g); s.guard(g); add(pgrip(z0=-70, z1=30, mat=s.GP, cap=s.M2, waves=.5, hw=13.8)); s.pommel(g)
    def blade(s, g): pass
    def guard(s, g): add(prism(rp(s.GUARD, 0, 4), -11, 11, s.M1, 'x', ch=3)); add(prism(rp([(17, 40), (52, 40), (50, 48, 2), (20, 48, 2)], 0, 3), -6.6, 6.6, s.M2, 'x', ch=1.6))
    def pommel(s, g): add(prism(rp(s.POM, 0, 4), -13, 13, s.M1, 'x', ch=3)); [glow(prism(rect(-4, -73.4, 17, -71.8, .7), *sorted((q * 12.95, q * 13.2)), 'x', 'x'), 'glow', 'glow_acc') for q in (-1, 1)]
    # ── 조립 ──
    def long(s, g):
        k = g.key
        if k == 'storm': s.stormbody(g)
        else: s.upper(g); s.lower(g); add(s.rail(g))
        s.steel(g); s.fore(g) if k != 'hammer' else None
        if k == 'hammer':
            with Part('pump'): s.pump(g)
            s.tube(g); s.rack(g)
        with Part('root', 'barrel'): s.barrel(g)
        if k != 'hammer' and g.muz:
            with Part('root', 'sup' if len(g.muz) > 3 else 'muz'): s.muz(g)
        s.grip(g)
        with Part('root', 'stock'): s.stock(g); s.cheek(g)
        s.optic(g); s.irons(g)
        if k == 'blitz': s.handle(g)
        if g.vg:
            with Part('root', 'fgrip'): y, z0, z1, hw, d = g.vg; add(vgrip(y, z0, z1, hw=hw, d=d, mat=s.GP, cap=s.M2))
        if g.bipod:
            with Part('bipod'): s.pod(g)
        with Part('mag'): s.mag(g)
        if k == 'hammer':
            with Part('shell', 'held_shell'): add(*battery((0, 0, 0), (0, 1, 0), 9.8, 66))
        if k == 'hail':
            for i in range(3):
                y = 182 + 11 * i
                with Part(f'lamp{i + 1}'): [add(prism(para(y - 4.6, y + 4.6, 76, 90, 3, 1.6), *sorted((q * 19.4, q * 21.9)), s.K, 'x', ch0=(.6 if q < 0 else 0), ch=(.6 if q > 0 else 0))) for q in (-1, 1)]; [glow(prism(para(y - 2.8, y + 2.8, 78, 88, 2.2, 1.0), *sorted((q * 21.85, q * 22.2)), 'x', 'x'), 'glow', 'glow_acc') for q in (-1, 1)]
    def pod(s, g): y0, y1, z, hw = g.bipod; add(bipod(y0, y1, z, hw=hw, r=3.8 if g.key == 'storm' else 3.6, mat=s.M2, shell=s.M1))
    def storm_st(s, g): return [(-88, (20, 40, 97, .54, 12)), (-66, (23.0, 40, 101, .54, 13)), (-34, (23.0, 40, 106, .54, 12)), (190, (23.0, 40, 107.6, .54, 12)), (198, (21.6, 40, 104, .54, 11))]
    def stormbody(s, g):
        """기관총 몸통: 뒷몸통 · 가운데 · 열리는 급탄 덮개"""
        st = smooth(s.storm_st(g), 14); f = lambda: s.hull(st); sp = s.split(g); z = lambda y: float(np.interp(y, [p[0] for p in sp], [p[1] for p in sp])); pats = s.rec_pat(g)
        rear = f(); trim(rear, [(-89, z(-89)), (-66, z(-66)), (-35, z(-35)), (-35, 125), (-89, 125)], r=0); add(bevel(rear, .6, 1, 30)); mid = f(); trim(mid, [(-34.4, z(-34)), (40, z(40)), (120, z(120)), (199, z(199)), (199, 80), (-34.4, 80)], r=0); cut(mid, port(*g.port), box(-45, -12, 22, 98, 60.4, 66.4, 'dark', r=2.4)); add(bevel(mid, .6, 1, 30)); s.lower(g)
        with Part('cover'):
            C = f(); trim(C, [(-33, 81), (200, 81), (200, 125), (-33, 125)], r=0)
            if pats: inn = s.hull(st, s.K, d=s.d); gouge(C, pats, inn, s.K); rm(inn)
            add(bevel(C, .6, 1, 30)); add(s.rail(g)); add(prism(rp([(-40, 84), (-33, 84), (-33, 100), (-40, 96)], 1.4, 2), -9, 9, s.M2, 'x', ch=1.6))
    def model(s):
        g = s.g; INFO['hip'] = g.hip or (130, -170, 220); k = g.key
        getattr(s, {'punk': 'punk', 'highnoon': 'highnoon', 'razor': 'knife'}.get(k, 'sidearm' if g.sl else 'long'))(g)
    # ── 마무리: 나사 · 홈 · 새김 · 화면 · 부착물 자리 ──
    SCREWS = {'titan': ((-66, 36), (90, 33.5), (-68, 78), (186, 44), (186, 80)), 'nightfall': ((-66, 36), (96, 36), (182, 40), (182, 76)), 'hail': ((-18, 48), (76, 40), (228, 46), (-20, 98), (228, 99)), 'sentinel': ((-64, 39), (94, 38), (-64, 80), (182, 42), (182, 84)), 'falcon': ((94, 38), (-66, 40), (164, 42), (164, 82)), 'rail': ((88, 38), (-66, 40), (186, 42), (186, 84)), 'storm': ((-74, 40), (90, 45), (188, 46), (-74, 84), (190, 68)), 'blitz': ((-84, 42), (96, 46), (232, 48), (-84, 86), (234, 92)), 'tempest': ((-62, 40), (92, 36), (-66, 82), (184, 42), (184, 85)), 'hammer': ((-20, 40), (112, 38), (138, 40)), 'wasp': ((-58, 77), (-52, 44), (104, 44), (184, 46)), 'mist': ((-66, 55), (124, 62), (92, 32)), 'hx9': ((4, 40.5), (94, 40)), 'swarm': ((4, 40.5), (94, 40)), 'whisper': ((4, 40.5), (94, 40)), 'punk': ((-26, 35.4), (74, 66)), 'highnoon': ((90.6, 72), (90.6, 40), (6, 33.8))}
    scrm = 'gm'
    def basics(s, g):
        k = g.key
        for sd_ in ('L', 'R'): [fscrew(Side(sd_), y, z, 1.9, 'hex', s.scrm) for y, z in s.SCREWS.get(k, ())]
        if k == 'punk': grip_detail(z0=-64, panel=s.GP)
        elif k == 'razor': grip_detail(z0=-66, panel=s.GP); [fscrew(Side(q), y, 35.4, r, 'hex', s.M2) for q in ('L', 'R') for y, r in ((30, 2.2), (53, 1.6))]
        else: grip_detail(panel=s.GP)
        if g.vg: y, z0, z1, hw, d = g.vg; vgrip_detail(y, z0, z1, hw, d=d, key=('root', 'fgrip'))
        if g.lev: y, z, x = g.lev; [add(*lever(q, y, z, x, 4.4, l, 8, s.M2)) for q, l in ((-1, 14), (1, 11))]
        if g.scr:
            if k == 'storm':
                with Part('cover'): scr_at(*g.scr, 27, 9.6, key=('cover', 'body'))
            else: scr_at(*g.scr)
        if g.sl:
            with Part('slide'): add(*screen((0, g.sl[0] - .05, 62 if k != 'whisper' else 61), (0, -1, 0), (1, 0, 0), 16.6, 9.0))
            add(*lever(-1, 74, 40.4, 12.8, 3.4, 11, 180, s.M2, h=2.4)); add(*lever(-1, 24, 43, 12.8, 2.8, 15, 180, s.M2, h=2.2))
            for sd_ in ('L', 'R'): a = Side(sd_, ('slide', 'body')); fserr(a, -29, -6, 50.5, 69 if k != 'whisper' else 67, 5, 3, 2.2, .5); glowline(Side(sd_), [(108, 42.6), (g.fr - 9, 42.6)], 1.2) if s.glowline else None
        if k == 'highnoon': add(*screen((0, -30, 46), (0, -1, 0), (1, 0, 0), 17, 9))
        if k == 'punk': n = Vector((0, -10.6, 22)).normalized(); add(*screen((0, 41, 69.9), tuple(n), (1, 0, 0), 19, 10))
        if k in ('titan', 'nightfall', 'sentinel', 'falcon', 'rail', 'hail', 'mist'): a, b = {'hail': (98, 138)}.get(k, (110, 146) if k != 'mist' else (108, 142)); z = {'hail': (22, 40), 'mist': (14, 30)}.get(k, (9, 26)); s.wellface(g, a, b, *z)
        if g.las:
            y, z = g.las; X = [probe(y + e, z + f, 1)[0] for e in (-14, 0, 14) for f in (-5, 0, 5)]; X = [p.x for p in X if p]
            if X and k != 'hammer': INFO.setdefault('mount', {}).setdefault('las', {'x': round((max(X) + .2) / 1000, 4)})
    def wellface(s, g, a, b, z0, z1): [fhex(Side(q), a, b, z0, z1, 2.0, .8, 'seam', .35, keep=lambda u, v: u < a + 20 + v) for q in ('L', 'R')]
    def detail(s, g): pass
    @classmethod
    def main(cls):
        key, out = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'out'; mode = sys.argv[3] if len(sys.argv) > 3 else ''; T = cls(key); sys.argv = [sys.argv[0], out, mode]; reset(); accent(T.acc); T.pal(); T.model(); T.basics(T.g); T.detail(T.g); g = T.g
        F = {'razor': (((-1, .05, .08), (0, 40, 82), 180), ((1, .5, .2), (0, 40, 82), 180), ((-.8, .5, .3), (0, 44, 50), 70), ((-.5, 1, .25), (0, 50, 120), 130))}.get(key)
        if not F:
            e = (g.muz or g.bar or (0, 240))[1]; m = (g.fg or g.pump or (100, e))[1]; L = bool(g.stk); F = (((-.75, .62, .22), (0, m - 10, g.Z), 66 if L else 50), ((-1, -.1, .22), (0, 60 if L else 90, 50), 120 if L else 90), ((-.35, 1, .2), (0, e - 30, g.Z), 46 if L else 34), ((-.9, -.45, .35), (0, (g.stk[0] + g.stk[1]) / 2 if L else -10, 40), 110 if L else 70))
        go(f'{cls.id}_{key}', T.acc, close=F)
