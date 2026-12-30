# SQUAD CLASH 2 — 총에 공통으로 쓰는 부품 (단위 mm, 무기 좌표)
from bake import *
import bake, kit
from prev import preview

def prail(y0, y1, zt, hw=10.6, mat='black', zb=None, pitch=10.0, slot=5.0, nums=0, off=None):
    """피카티니 레일. zt 윗면, zb 바닥(몸에 묻히는 높이)"""
    zb = zt - 8 if zb is None else zb; r = [prism([(-hw + .4, zt - 3), (-hw, zt - 3.4), (-hw + 2.6, zt - 5.9), (-hw + 2.6, zb), (hw - 2.6, zb), (hw - 2.6, zt - 5.9), (hw, zt - 3.4), (hw - .4, zt - 3)], y0, y1, mat, 'y', ch=.6)]
    n = int((y1 - y0 - 1.0) // pitch); o = (y1 - y0 - (n * pitch - slot)) / 2 if off is None else off
    for i in range(n):
        a = y0 + o + i * pitch; r.append(prism([(-hw + 2.8, zt), (-hw, zt - 2.8), (-hw, zt - 3.25), (hw, zt - 3.25), (hw, zt - 2.8), (hw - 2.8, zt)], a, a + pitch - slot, mat, 'y', ch=.38))
        if nums and i % 2 == 0: NUMS.append((f'{nums}{i // 2 + 1}', a + (pitch - slot) / 2, zt))
    return r
NUMS = []
def flushnums(key=None):
    for t, y, z in NUMS: ftext(Side(((0, 0, 1), (1, 0, 0), (0, 1, 0)), key, flat=z), t, 0, y, 2.1, 'inkw', 'SairaCondensed')
    NUMS.clear()

def oct_(hw, zb, zt, tx=None, tz=None, bx=None, bz=None):
    """팔각 단면 (x,z). tx/tz 위 모서리 깎임 폭·높이, bx/bz 아래"""
    tx = hw * .4 if tx is None else tx; tz = tx if tz is None else tz; bx = 0 if bx is None else bx; bz = bx if bz is None else bz; p = []
    p += [(-hw, zb + bz), (-hw + bx, zb)] if bx else [(-hw, zb)]
    p += [(hw - bx, zb), (hw, zb + bz)] if bx else [(hw, zb)]
    p += [(hw, zt - tz), (hw - tx, zt)] if tx else [(hw, zt)]
    p += [(-hw + tx, zt), (-hw, zt - tz)] if tx else [(-hw, zt)]
    return ccw(p)

# ── 손잡이 ────────────────────────────────────────────
def gfront(z): return 41.2 + .235 * z
def gback(z): return (-10.9 + .093 * z) if z <= 4 else np.interp(z, [4, 8, 16, 24, 32], [-10.5, -9.1, -3.5, 2.6, 8])
def pgrip(z0=-66, z1=30, mat='poly', hw=14.8, waves=1.1, cap='black', panel='grip', strap=True, back=None, front=None, rf=8, rb=9, frame=True, n=5, capz=5):
    """사람 손에 맞춘 권총 손잡이: 앞은 손가락 홈, 뒤는 손바닥 볼록. 옛 손잡이와 같은 자리 (손이 그대로 닿음)"""
    B = back or gback; F = front or gfront; zs = [z0 + capz, z0 + capz + 2, -52, -46, -40, -34, -28, -22, -16, -10, -4, 2, 8, 14, 20, 26, z1]; zs = [z for z in zs if z0 + capz <= z <= z1]; R = []
    for z in zs:
        t = (z + 60) / 90; w = hw * (1 - .05 * math.cos(t * math.pi * 2)) - .3; f = F(z) - (waves * (.5 + .5 * math.cos((z + 14) / 21 * 2 * math.pi)) if -58 < z < 12 else 0); b = B(z) + .8 * math.sin(max(0, min(1, (z + 60) / 60)) * math.pi) * -.6
        R.append([(x, y, z) for x, y in rp([(-w + .4, b, rb), (w - .4, b, rb), (w - 1.2, f, rf), (-w + 1.2, f, rf)], 0, n)])
    g = loft(R, mat, 'grip')
    r = [g]
    if cap:
        zc = z0 + capz; P = [(x, y) for x, y, _ in R[0]]; P2 = inset(ccw(P), -.9); q = prism(P2, z0, zc + .4, cap, 'z', ch=.7, ch0=1.6); r.append(q)
    return r
def pgrip_detail(z0=-66, panel='grip', key=None, top=6, medal=None, back=None, front=None, screw=True, strap=True, inset_=(6.5, 7.5), frame=True):
    B = back or gback; F = front or gfront
    for sd_ in ('L', 'R'):
        s = Side(sd_, key); zz = [z0 + 9, z0 + 20, -30, -15, top]; P = [(F(z) - inset_[0], z) for z in zz] + [(B(z) + inset_[1], z) for z in zz[::-1]]; P = rp(P[:1] + P[1:], 3.5, 3)
        if frame: fgroove(s, P, .9, .4, closed=True, step=5)
        fplate(s, inset(ccw(P), 1.3), .32, .4, panel, step=4)
        if medal: o, _, _ = fring(s, (F(-28) + B(-28)) / 2, -28, [(5.2, .15), (5.0, .42), (4.4, .42), (4.2, .3)], 'gm2', 24); addf(o, *s.key); ftext(s, medal, (F(-28) + B(-28)) / 2, -28, 4.2, 'inkw', 'Orbitron')
    if strap:
        a = math.atan(.235); s = Side(((0, math.cos(a), -math.sin(a)), (1, 0, 0), (0, math.sin(a), math.cos(a))), key); fplate(s, rect(-8.5, z0 + 22, 8.5, 6, 3, 3), .28, .4, panel, step=3)
        s = Side(((0, -1, 0), (1, 0, 0), (0, 0, 1)), key); fplate(s, rect(-8.5, z0 + 13, 8.5, 4, 3, 3), .28, .4, panel, step=3)

def trig(mat='brass', shoe=True, z=0, w=3.0):
    """방아쇠 (뼈 trigger)"""
    P = [(58.4, 30.5), (58.6, 24), (59.4, 18.5), (61.8, 14.2), (65.2, 13.6), (65.9, 14.8), (64.0, 18), (63.1, 22), (63.9, 26.5), (66.2, 31.5), (62, 33)]
    with Part('trigger'):
        add(prism([(a, b + z) for a, b in P], -w, w, mat, 'x', ch=.8))
        s = Side(((0, .96, -.28), (1, 0, 0), (0, .28, .96)))
        for q in range(4): pass
def tguard(y0=43, y1=99, zb=2.0, zt=30, t=4.6, hw=6.0, mat='gm', front=9, r=5):
    """방아쇠울: 앞 기둥과 바닥"""
    o = rp([(y0, zb + t + 3), (y0 + 2, zb), (y1 - front, zb, r), (y1, zb + front, r), (y1, zt), (y1 - t - 1, zt), (y1 - t - 1, zb + front + t * .3, r * .6), (y1 - front - t * .3, zb + t, r * .6), (y0 + 4, zb + t), (y0 + 1, zb + t + 5)], 0, 3)
    return prism(o, -hw, hw, mat, 'x', ch=1.2)

# ── 탄창 ─────────────────────────────────────────────
class Mag:
    """굽은 상자 탄창: 위 가운데 (yc, zt) 에서 a0→a1 도로 휘며 길이 L 만큼 내려감. d 앞뒤 깊이, hw 반폭"""
    def __init__(s, yc, zt, a0, a1, L, d, hw, n=9):
        s.d, s.hw, s.L, s.n = d, hw, L, n; s.a0, s.a1 = a0 * D2R, a1 * D2R; N = 200; s.t = np.linspace(0, L, N + 1); a = s.a0 + (s.a1 - s.a0) * s.t / L; s.a = a
        s.y = yc + np.concatenate([[0], np.cumsum((np.sin(a[1:]) + np.sin(a[:-1])) / 2 * L / N)]); s.z = zt - np.concatenate([[0], np.cumsum((np.cos(a[1:]) + np.cos(a[:-1])) / 2 * L / N)])
    def p(s, t, n=0):
        """길이 t, 앞(+)뒤(-) n → (y, z)"""
        a = np.interp(t, s.t, s.a); return (float(np.interp(t, s.t, s.y) + math.cos(a) * n), float(np.interp(t, s.t, s.z) + math.sin(a) * n))
    def seg(s, t0, t1, dh=0, dd=0, mat='poly', ch=.8, r=2.2, n=None, hw=None, df=None, db=None):
        hw = (s.hw if hw is None else hw) + dh; f = s.d / 2 + (dd if df is None else df); b = -s.d / 2 - (dd if db is None else db); n = n or max(1, int(round((t1 - t0) / s.L * s.n))); R = []
        ts = [(t0, ch), (t0 + ch, 0)] + [(t0 + ch + (t1 - t0 - 2 * ch) * i / n, 0) for i in range(1, n)] + [(t1 - ch, 0), (t1, ch)] if ch else [(t0 + (t1 - t0) * i / n, 0) for i in range(n + 1)]
        for t, c in ts: R.append([(x, *s.p(t, q)) for x, q in rp([(-hw + c, b + c), (hw - c, b + c), (hw - c, f - c), (-hw + c, f - c)], r, 2)])
        return loft(R, mat, 'mag')
    def poly(s, pts, m=5):
        """(t, n) 평면 도형 → (y, z)"""
        return [s.p(*q) for q in _dens(pts, m)]
from kit import _dens
def cart(p, d, r=5.2, L=46, tip='copper', case='brass', seg=16):
    """탄약 한 발: p 바닥 가운데, d 방향"""
    pr = [(0, r * .86), (.6, r), (1.6, r), (1.7, r * .84), (2.8, r * .84), (3.4, r), (L * .56, r * .97), (L * .66, r * .62), (L * .74, r * .6), (L * .7401, r * .55)]; tp = [(L * .7, r * .55), (L * .84, r * .46), (L * .95, r * .22), (L, r * .06)]
    a = lathe(pr, case, (0, 0), 'z', seg); b = lathe(tp, tip, (0, 0), 'z', seg); m = Matrix.Translation(p) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4(); return [xf(a, m), xf(b, m)]
def shotshell(p, d, r=9.2, L=62, mat='acc', seg=20):
    a = lathe([(0, r * 1.0), (.8, r * 1.1), (2.4, r * 1.1), (2.6, r), (15, r), (15.4, r * .985)], 'brass', (0, 0), 'z', seg); b = lathe([(15, r * .97), (L - 3, r * .97), (L - .8, r * .86), (L, r * .6), (L - 1.4, r * .5)], mat, (0, 0), 'z', seg); m = Matrix.Translation(p) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4(); return [xf(a, m), xf(b, m)]

# ── 총열·총구 ─────────────────────────────────────────
def fluted(y0, y1, r, z, n=6, dep=1.6, w=.34, mat='steel', a0=0, seg=6, end=4):
    """세로 홈 총열"""
    def ring(y, k):
        P = []
        for i in range(n):
            c = a0 + 2 * math.pi * i / n; h = math.pi / n
            for a, q in ((-h, 0), (-h * w * 1.9, 0), (-h * w * 1.2, k), (h * w * 1.2, k), (h * w * 1.9, 0)): P.append(((r - q * dep) * math.sin(c + a), y, z + (r - q * dep) * math.cos(c + a)))
        return P
    return loft([ring(y0, 0), ring(y0 + end * .4, 0), ring(y0 + end, 1), ring(y1 - end, 1), ring(y1 - end * .4, 0), ring(y1, 0)], mat, 'fluted')
def crown(y, r, ri, z, mat='steel', x=0):
    """총구 끝 + 어두운 구멍"""
    return []
def bore(o, y1, r, z, depth=26, x=0):
    """총구 구멍 파기 (안은 어둡게)"""
    return cut(o, lathe([(y1 - depth, r), (y1 - 1.2, r), (y1 + .2, r + 1.3), (y1 + 4, r + 1.3)], 'dark', (x, z), 'y', 20))

# ── 조준기 ────────────────────────────────────────────
def irons_rear(y, zr, zs, mat='black', w=11.5, bone=None, r=4.0, L=22, style=0):
    """뒤 가늠자: 접이식 구멍 가늠자. zr 레일 윗면, zs 조준선 높이"""
    o = [prism([(-w, zr - 4.4), (-w, zr + 1.2), (-w + 2.2, zr + 3.4), (w - 2.2, zr + 3.4), (w, zr + 1.2), (w, zr - 4.4), (w - 2.4, zr - 6), (w - 2.4, zr - 2), (-w + 2.4, zr - 2), (-w + 2.4, zr - 6)], y - L * .62, y + L * .38, mat, 'y', ch=.8)]
    ring = prism(rp([(-7.6, zr + 2), (-7.6, zs + 1.5, 6.4), (-7.6, zs + 7.6, 6.4), (7.6, zs + 7.6, 6.4), (7.6, zs + 1.5, 6.4), (7.6, zr + 2)], 0, 5), y - 2.2, y + 2.2, mat, 'y', ch=.7)
    cut(ring, lathe([(y - 6, r + 2.6), (y - 2.2, r + 1.2), (y - .6, r), (y + 1.2, r), (y + 6, r + 2.2)], 'dark', (0, zs), 'y', 28)); 
    if zs - zr > 14: cut(ring, box(-3.6, 3.6, y - 9, y + 9, zr + 5, zs - r - 4.4, 'dark', r=1))
    o += [ring] + [prism(rp([(y - 6, zr + 1), (y - 3.4, zs - 4), (y + 3.4, zs - 4), (y + 6, zr + 1)], 1, 2), sx * 8.0 - 1.3, sx * 8.0 + 1.3, mat, 'x', ch=.4) for sx in (-1, 1)]
    o += [lathe([(-w - 3.4, 3.2), (-w - 3, 3.8), (-w - .4, 3.8), (-w, 3.4), (w, 3.4), (w + .4, 4.6), (w + 4.2, 4.6), (w + 4.8, 4.0)], 'knurl', (y + 0, zr + 4.6), 'x', 18)]
    return o
def irons_front(y, zr, zs, mat='black', w=11.5, L=22, post=1.15):
    """앞 가늠쇠: 보호 귀 + 가는 기둥 (끝 가운데가 조준점)"""
    o = [prism([(-w, zr - 4.4), (-w, zr + 1.2), (-w + 2.2, zr + 3.4), (w - 2.2, zr + 3.4), (w, zr + 1.2), (w, zr - 4.4), (w - 2.4, zr - 6), (w - 2.4, zr - 2), (-w + 2.4, zr - 2), (-w + 2.4, zr - 6)], y - L * .5, y + L * .5, mat, 'y', ch=.8)]
    for sx in (-1, 1): o.append(prism([(sx * a, b) for a, b in ([(4.6, zr + 2), (8.4, zr + 2), (8.8, zs - 2), (7.4, zs + 3.6), (5.8, zs + 5.2), (5.2, zs + 3.6), (6.3, zs - 1), (5.8, zs - 5)])], y - 4.2, y + 4.2, mat, 'y', ch=.7))
    o += [prism([(-post * 1.7, zr + 2), (-post, zs - 6), (-post, zs + .9), (post, zs + .9), (post, zs - 6), (post * 1.7, zr + 2)], y - 1.3, y + 1.3, 'steel', 'y', ch=.25), lathe([(zr + 2, 3.6), (zr + 5.6, 3.6), (zr + 6.4, 2.8)], 'steel', (0, y), 'z', 12)]
    return o
def trit(p, r=.9, name='trit', d=(0, -1, 0), mat='glow_trit', **k):
    o = lathe([(0, r), (.25, r), (.6, r * .55)], 'x', (0, 0), 'z', 10); return glow(xf(o, Matrix.Translation(p) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4()), name, mat, **k)

def scope(y0, y1, z, rt=15, ro=23, re=21, mat='black', rings=(), zr=96, acc='acc', turret=None, seg=40, sun=0, hb=None, mount='gm'):
    """저격 조준경: 대물부(y1)·접안부(y0)·조절 손잡이·고정 고리. rings = 고리 y 자리"""
    L = y1 - y0; ym = y0 + L * .5; turret = ym if turret is None else turret
    p = [(y0, re - 1.6), (y0 + 1.2, re), (y0 + 13, re), (y0 + 13.6, re - .9), (y0 + 15.4, re - .9), (y0 + 16, re), (y0 + 24, re), (y0 + 25, re - 1), (y0 + 40, re * .86), (y0 + 52, rt + .8), (y0 + 53, rt), (y1 - 62, rt), (y1 - 60, rt + .6), (y1 - 34, ro - 1.6), (y1 - 28, ro - .8), (y1 - 27, ro), (y1 - 4, ro), (y1 - 3.4, ro - .8), (y1 - 1.8, ro - .8), (y1 - 1.2, ro), (y1, ro - 1.2)]
    t = lathe(p, mat, (0, z), 'y', seg); cut(t, lathe([(y1 - 14, ro - 6), (y1 - 13.9, ro - 3.4), (y1 + 3, ro - 2.4)], 'dark', (0, z), 'y', seg), lathe([(y0 - 3, re - 2.6), (y0 + 8.9, re - 4.0), (y0 + 9, re - 7)], 'dark', (0, z), 'y', seg)); r = [t]
    r.append(lathe([(turret - 17, rt - .2), (turret - 14, rt + 3.4), (turret + 14, rt + 3.4), (turret + 17, rt - .2)], mat, (0, z), 'y', 8, a0=math.pi / 8))
    for ax, at, w0 in (('z', (0, turret), z + rt + 1), ('x', (turret, z), rt + 1)): # 위·오른쪽 조절 손잡이
        r.append(lathe([(w0, 10), (w0 + 3, 10), (w0 + 3.4, 9), (w0 + 4.6, 9)], mat, at, ax, 24)); r.append(lathe([(w0 + 4.4, 9.4), (w0 + 5, 10.2), (w0 + 13, 10.2), (w0 + 14, 9.2)], 'knurl', at, ax, 28)); r.append(lathe([(w0 + 13.8, 7.6), (w0 + 14.8, 7.2)], acc, at, ax, 20))
    r.append(lathe([(-rt - 11, 8.4), (-rt - 10.2, 9.2), (-rt - 1, 9.2)], mat, (turret, z), 'x', 24)) # 왼쪽 초점 손잡이
    for y in rings: r += scope_ring(y, z, rt, zr, mount)
    return r
def scope_ring(y, z, rt, zr, mat='gm', w=9, L=18):
    """갈라진 고리 + 레일 집게 + 볼트"""
    o = []; R = rt + 3.6; a = prism(rp([(-R - 3.4, z - 3), (-R - 3.4, z + 3), (-R, z + 4), (-R * .72, z + R * .72), (0 - 5, z + R + .2), (5, z + R + .2), (R * .72, z + R * .72), (R, z + 4), (R + 3.4, z + 3), (R + 3.4, z - 3), (R * .82, z - R * .75), (w + 1, zr + 5), (w + 3, zr + 1), (w + 3, zr - 4.6), (w, zr - 6.4), (w, zr - 1), (-w, zr - 1), (-w, zr - 6.4), (-w - 3, zr - 4.6), (-w - 3, zr + 1), (-w - 1, zr + 5), (-R * .82, z - R * .75)], 1.0, 2), y - L / 2, y + L / 2, mat, 'y', ch=1.0)
    o.append(a); o.append(rod((-w - 6, y, zr - 3), (w + 6.4, y, zr - 3), 3.1, 'steel', 6)); return o
def reddot(y, zr, zs, mat='black', acc='acc', w=15, L=46, r=10.5, tube=True):
    """도트 조준경: y 뒤끝, 앞으로 L. zs 렌즈 가운데"""
    R = r + 3.2; o = []
    t = tubeh(y, y + L, R, r + .4, mat, (0, zs), 'y', 32, 1.0); o.append(t)
    o += [tubeh(y + 2.5, y + 8, R + .9, R - .5, mat, (0, zs), 'y', 32, .5), tubeh(y + L - 8, y + L - 2.5, R + .9, R - .5, mat, (0, zs), 'y', 32, .5)]
    o.append(prism(rp([(-9, zs - R * .72), (-8, zr + 7), (-w + 1.4, zr + 4), (-w + 1.4, zr - 4.6), (-w + 4.4, zr - 6.2), (-w + 4.4, zr - .6), (w - 4.4, zr - .6), (w - 4.4, zr - 6.2), (w - 1.4, zr - 4.6), (w - 1.4, zr + 4), (8, zr + 7), (9, zs - R * .72)], .8, 2), y + 7, y + L - 7, mat, 'y', ch=1.2))
    o.append(rod((R - 1, y + L * .5, zs), (R + 6, y + L * .5, zs), 6.6, 'knurl', 20, .7)); o.append(rod((R + 5.6, y + L * .5, zs), (R + 6.8, y + L * .5, zs), 4.6, acc, 16, .3))
    o.append(rod((0, y + L * .45, zs + R - 1), (0, y + L * .45, zs + R + 3.4), 5.0, mat, 16, .6)); o.append(rod((-w - 1.2, y + L * .5, zr - 2.6), (w + 1.2, y + L * .5, zr - 2.6), 2.8, 'steel', 6, .4))
    return o
def lens(y, z, r, name='lens', mat='glass', n=28, dome=.8, sgn=1, **k):
    o = lathe([(0, r), (dome * .5, r * .72), (dome * .85, r * .38), (dome, .01)], 'x', (0, 0), 'z', n, caps=False); return glow(xf(o, Matrix.Translation((0, y, z)) @ Vector((0, sgn, 0)).to_track_quat('Z', 'Y').to_matrix().to_4x4()), name, mat, **k)
def disc(y, z, r, name='lens', mat='glass', n=28, x=0, **k):
    o = mesh([(x + r * math.cos(2 * math.pi * i / n), y, z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], [tuple(range(n))], 'x'); return glow(o, name, mat, **k)

# ── 작은 부속 ──────────────────────────────────────────
def lever(side, y, z, x, r=4.6, L=15, ang=0, mat='black', h=3.2, name=None):
    """조정간·노리쇠 멈치 같은 납작한 손잡이. side -1 왼쪽"""
    a = ang * D2R; c = lathe([(0, r + .2), (h * .7, r), (h, r - .7)], mat, (y, z), 'x', 18); P = stadium(y, z, y + math.cos(a) * L, z + math.sin(a) * L, r * .46, 4); b = prism(P, h * .25, h * 1.15, mat, 'x', ch=.5); o = [c, b]
    return [xf(q, Matrix.Translation((side * x, 0, 0)) @ Matrix.Diagonal((side, 1, 1, 1))) for q in o]
def qd(side, y, z, key=None, r=5.2, mat='steel'):
    """멜빵 고리 구멍"""
    s = Side('L' if side < 0 else 'R', key); o, _, _ = fring(s, y, z, [(r + 1.6, 0), (r + 1.5, .32), (r + .2, .34), (r, .05), (r - .2, -.42), (r * .5, -.44)], mat, 24); addf(o, *s.key)
def stripes(side, y0, y1, z0, z1, n, mat='inky', sl=None):
    """경고 빗금"""
    s = sd(side); p = (y1 - y0) / n; sl = (z1 - z0) if sl is None else sl
    for i in range(n): a = y0 + i * p; fflat(s, [(a, z0), (a + p * .5, z0), (a + p * .5 + sl, z1), (a + sl, z1)], mat, -.3)
def buttpad(P, y0, hw, mat='rub', n=9, z0=0, z1=0):
    pass

# ── 매끈한 껍질 ─────────────────────────────────────────
def sec(hw, zb, zt, tw=.55, tc=12, bw=1.0, bc=0, r=2.0, draft=0, n=3, x=0):
    """몸통 단면 (x,z): 옆면 → 위 깎임(tc 높이, 윗면 반폭 = hw*tw) → 윗면. bc 아래 깎임. 꼭짓점 수가 늘 같아 앞뒤로 이어 붙일 수 있음"""
    b = max(bc, .02); tc = max(tc, .02); tw = min(tw, .998); bw = min(bw, .998); P = [(-hw * bw, zb), (hw * bw, zb), (hw, zb + b), (hw - draft, zt - tc), (hw * tw, zt), (-hw * tw, zt), (-hw + draft, zt - tc), (-hw, zb + b)]
    return [(a + x, c) for a, c in rp([(a, c, r if (bc or i not in (0, 1, 2, 7)) else .001) for i, (a, c) in enumerate(P)], 0, n)]
def hull(st, mat='cer', cap=1.2, name='hull'):
    """단면 여러 개를 y 를 따라 이음. st = [(y, 단면)]. cap = 양 끝 모서리 깎기"""
    R = []; 
    if cap: R.append([(a, st[0][0], b) for a, b in inset(ccw(st[0][1]), cap)]); st = [(st[0][0] + cap, st[0][1])] + list(st[1:-1]) + [(st[-1][0] - cap, st[-1][1])]
    for y, p in st: R.append([(a, y, b) for a, b in ccw(p)])
    if cap: R.append([(a, st[-1][0] + cap, b) for a, b in inset(ccw(st[-1][1]), cap)])
    return loft(R, mat, name)
def trim(o, side_poly, w=60, r=1.2, mat=None):
    """옆 외곽선(y,z)으로 오려 냄"""
    m = mat or o.data.materials[0].name.split('.')[0]; return isect(o, prism(rp(side_poly, r, 3) if r else side_poly, -w, w, m, 'x'))
def hollow(o, st, mat='dark', cap=0):
    return cut(o, hull(st, mat, cap))
def crail(y0, y1, zt, mat='gm', zb=None, hw=9.6, pitch=12.0, slot=3.6, dep=1.7, ends=True):
    """깔끔한 윗레일: 낮은 비둘기꼬리 + 얕은 홈"""
    zb = zt - 7 if zb is None else zb; p = lambda t: [(-hw + 2.2, t), (-hw, t - 2.2), (-hw, t - 3.0), (-hw + 2.2, t - 5.2), (-hw + 2.2, zb), (hw - 2.2, zb), (hw - 2.2, t - 5.2), (hw, t - 3.0), (hw, t - 2.2), (hw - 2.2, t)]
    o = prism(p(zt), y0, y1, mat, 'y', ch=(1.0, 2.0)); n = int((y1 - y0 - 8) // pitch); a = (y0 + y1) / 2 - (n - 1) * pitch / 2
    cut(o, [prism([(a + i * pitch - slot / 2, zt - dep), (a + i * pitch + slot / 2, zt - dep), (a + i * pitch + slot / 2 + dep, zt + 1), (a + i * pitch - slot / 2 - dep, zt + 1)][::1], -20, 20, mat, 'x') for i in range(n)]); return o
def slot3(side, y0, y1, z0, z1, sl=5, r=2.6, x0=6, x1=40, mat='dark'):
    """옆면을 뚫는 긴 창 (side -1 왼쪽)"""
    a, b = sorted((side * x0, side * x1)); return prism(para(y0, y1, z0, z1, sl, r, 4), a, b, mat, 'x')
def rear_u(y, zr, zs, mat='black', w=9.6, bw=2.3, h=5.4, L=20, trits=False, cat='ironr', bone=None):
    """낮고 날렵한 뒤 가늠자: 얇은 틀 + U 홈"""
    b = prism([(-w - 1.6, zr - 4.6), (-w - 1.6, zr + 1), (-w + 1, zr + 3), (w - 1, zr + 3), (w + 1.6, zr + 1), (w + 1.6, zr - 4.6), (w - .8, zr - 6), (w - .8, zr - 1), (-w + .8, zr - 1), (-w + .8, zr - 6)], y - L * .55, y + L * .45, mat, 'y', ch=1.0)
    t = prism(rp([(-7.4, zr + 1), (-8.4, zs + 2.4, 1.6), (-7.0, zs + 5.2, 1.4), (7.0, zs + 5.2, 1.4), (8.4, zs + 2.4, 1.6), (7.4, zr + 1)], 0, 3), y - 2.6, y + 2.6, mat, 'y', ch=.8); cut(t, prism(rp([(-bw - .5, zs + 9), (-bw, zs - h * .5, bw), (bw, zs - h * .5, bw), (bw + .5, zs + 9)], 0, 5), y - 8, y + 8, 'dark', 'y'))
    if zs - zr > 14: cut(t, box(-4.6, 4.6, y - 8, y + 8, zr + 4.5, zs - h - 1.4, 'dark', r=1.2, ax='y'))
    r = [b, t] + [prism(rp([(y - 7.5, zr + 1), (y - 3.4, zs - 3), (y + 3.4, zs - 3), (y + 6, zr + 1)], 1.2, 2), s * 7.6 - 1.2, s * 7.6 + 1.2, mat, 'x', ch=.4) for s in (-1, 1)]
    if trits: [trit((s * (bw + 3.0), y - 2.6, zs - 1.2), .85, 'trit_r', cat=cat, bone=bone) for s in (-1, 1)]
    return r
def front_u(y, zr, zs, mat='black', w=9.6, L=20, post=1.1):
    """날렵한 앞 가늠쇠: 뒤로 기운 지느러미 + 야광 끝"""
    b = prism([(-w - 1.6, zr - 4.6), (-w - 1.6, zr + 1), (-w + 1, zr + 3), (w - 1, zr + 3), (w + 1.6, zr + 1), (w + 1.6, zr - 4.6), (w - .8, zr - 6), (w - .8, zr - 1), (-w + .8, zr - 1), (-w + .8, zr - 6)], y - L * .5, y + L * .5, mat, 'y', ch=1.0)
    fin = prism(rp([(y - 2.2, zs + .9), (y + 1.2, zs + .9), (y + 9, zr + 1), (y - 8, zr + 1)], .8, 2), -post, post, mat, 'x', ch=.3)
    r = [b, fin] + [prism([(s * a, c) for a, c in [(5.0, zr + 1), (8.2, zr + 1), (8.2, zs - 3), (6.9, zs + 1.6), (6.0, zs + 1.6), (6.4, zs - 4)]], y - 5, y + 3, mat, 'y', ch=.6) for s in (-1, 1)]; return r
def main(id, acc, views=('hip', 'L', 'q', 'ql', 'T', 'R'), **k):
    """python3 guns/<id>.py <출력 폴더> [fast|full] : 미리보기만 / 빠른 굽기 / 완성 굽기"""
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'; mode = sys.argv[2] if len(sys.argv) > 2 else ''
    os.makedirs(out, exist_ok=True)
    if mode != 'full': preview(f'{out}/{id}_p.jpg', views)
    print(id, '조각', sum(len(v) for v in GROUPS.values()), '면', sum(len(o.data.polygons) for v in GROUPS.values() for o in v))
    if mode: process(id, out, 1024 if mode == 'fast' else k.pop('size', 2048), acc, fast=mode == 'fast', info={q: INFO[q] for q in ('screen', 'mount', 'fit') if q in INFO}, **k)
