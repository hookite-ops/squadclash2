# SQUAD CLASH 2 — 미래 무기 부품 (전자기 가속총): 가속 코일 · 축전기 · 반응로 창 · 갈라진 총구 · 에너지 셀 탄창 · 잔탄 화면
from comps import *
import comps
# ── 속 기계 ───────────────────────────────────────────
def wind(y0, y1, r, z, x=0, mat='coil', pitch=2.3, amp=.42, seg=40, ax='y', key=None):
    """감은 선 (고해상도에만): 코일 겉에 촘촘한 줄"""
    n = max(3, int(round((y1 - y0) / pitch))); p = (y1 - y0) / n; pr = []
    for i in range(n): a = y0 + i * p; pr += [(a + p * .04, r + OFF - amp), (a + p * .22, r + OFF - amp * .12), (a + p * .5, r + OFF), (a + p * .78, r + OFF - amp * .12), (a + p * .96, r + OFF - amp)]
    o = lathe(pr, mat, (x, z), ax, seg, caps=False); return addf(o, *(key or Part.cur))
def accel(y0, y1, z, r=9.0, n=8, gap=3.4, mat='coil', seg=20, x=0, tube='steel', glowm='glow_acc', name='core', flange='black', ax='y', wound=True):
    """전자기 가속기: 가운데 관에 감은 코일 n 개, 사이마다 빛 고리"""
    p = (y1 - y0) / n; o = [lathe([(y0 - 1, r * .60), (y1 + 1, r * .60)], tube, (x, z), ax, 14)]
    for i in range(n):
        a = y0 + i * p + gap / 2; b = a + p - gap
        o.append(lathe([(a, r * .72), (a + .01, r + .5), (a + 1.1, r + .5), (a + 1.2, r), (b - 1.2, r), (b - 1.1, r + .5), (b - .01, r + .5), (b, r * .72)], mat, (x, z), ax, seg))
        if wound: wind(a + 1.4, b - 1.4, r, z, x, mat, ax=ax)
        if flange:
            for q0, q1 in ((a - .02, a + 1.05), (b - 1.05, b + .02)): addf(lathe([(q0, r + .1), (q0 + .1, r + .5 + OFF), (q1 - .1, r + .5 + OFF), (q1, r + .1)], flange, (x, z), ax, 40, caps=False), *Part.cur)
        if glowm and i < n - 1: glow(lathe([(b + gap * .22, r * .74), (b + gap * .3, r * .80), (b + gap * .7, r * .80), (b + gap * .78, r * .74)], 'x', (x, z), ax, 18, caps=False), name, glowm)
    return o
def capac(p, d, r=5, L=18, mat='gm2', band='acc', glowm='glow_acc', name='core', seg=18):
    """축전기 통: p 바닥, d 방향"""
    m = Matrix.Translation(p) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4()
    o = [xf(lathe([(0, r * .8), (.8, r), (L * .30, r), (L * .32, r * .93), (L * .42, r * .93), (L * .44, r), (L - .9, r), (L, r * .82)], mat, (0, 0), 'z', seg), m)]
    if glowm: glow(xf(lathe([(L * .33, r * .94), (L * .335, r * .97), (L * .405, r * .97), (L * .41, r * .94)], 'x', (0, 0), 'z', seg, caps=False), m), name, glowm)
    return o
def reactor(body, side, y, z, x, R=11, mat='gm2', glowm='glow_acc', name='core', fins=10, depth=7, lensm=True):
    """둥근 반응로 창: 몸통 body 에 자리를 파고 고리·날개·빛나는 심. side -1 왼쪽, x 겉면 위치(양수)"""
    s = side; T = lambda o: xf(o, Matrix.Diagonal((s, 1, 1, 1))) if s < 0 else o
    if body: cut(body, T(lathe([(x - depth, R), (x + 8, R)], 'gm', (y, z), 'x', 36)))
    o = [T(lathe([(x - depth - 1, R + 1.2), (x - .6, R + 1.2), (x + .9, R + .6), (x + .9, R - .9), (x - .4, R - 1.7), (x - depth + .6, R - 1.9), (x - depth + .5, 0.02)], mat, (y, z), 'x', 36, caps=False))]
    weld(o[0]); o.append(T(lathe([(x - depth, R * .36), (x - 2.2, R * .36), (x - 1.2, R * .26)], 'steel', (y, z), 'x', 20)))
    for i in range(fins):
        f = prism([(R * .40, -.55), (R * .40, .55), (R - 1.4, 1.5), (R - 1.4, .3)], x - depth, x - 3.0, 'steel', 'x', ch=.25); f = rot(f, 'X', 360 / fins * i); o.append(T(move(f, 0, y, z)))
    glow(T(lathe([(x - depth + .7, R * .38), (x - depth + .9, R * .42), (x - depth + .9, R * .80), (x - depth + .7, R * .84)], 'x', (y, z), 'x', 30, caps=False)), name, glowm); glow(T(lathe([(x - 1.15, .02), (x - 1.1, R * .16), (x - 1.3, R * .2)], 'x', (y, z), 'x', 16, caps=False)), name, glowm)
    if lensm: g = T(lathe([(x + .1, R - .9), (x + .8, R * .7), (x + 1.2, R * .35), (x + 1.3, .02)], 'x', (y, z), 'x', 30, caps=False)); glow(g, 'lens_core', 'glass')
    return o
def fins(y0, y1, n, prof, t=1.6, mat='gm2', ch=.35):
    """냉각핀 줄: prof (x,z) 단면 판 n 장"""
    p = (y1 - y0) / n; return [prism(prof, y0 + p * (i + .5) - t / 2, y0 + p * (i + .5) + t / 2, mat, 'y', ch=ch) for i in range(n)]
# ── 총구 ──────────────────────────────────────────────
def jaws(y0, y1, z, w=9, h=15, gap=6.5, mat='gm', inner='steel', back=10, tip=7, glowm='glow_acc', name='core', side=False, r=8.6, seg=6):
    """위아래(또는 좌우)로 갈라진 레일 총구. 안쪽 면에 빛나는 레일"""
    o = [lathe([(y0 - 2, r * .9), (y0 - .5, r + 2.4), (y0 + back, r + 2.4), (y0 + back + 2, r + .4)], mat, (0, z), 'y', 28)]; g = []
    P = [(y0 + back * .3, gap / 2 + 1.0), (y1 - 2, gap / 2), (y1, gap / 2 + 1.2), (y1 - tip * .4, h * .62), (y1 - tip * 2.2, h), (y0 + back, h), (y0 + back * .3, h * .82)]
    for q in (-1, 1):
        a = prism(rp([(y, z + q * v) for y, v in P], 1.6, 3), -w, w, mat, 'x', ch=2.4); b = prism([(y0 + back + 2, z + q * (gap / 2 + 2.2)), (y1 - 4, z + q * (gap / 2 + 1.4)), (y1 - 4, z + q * (gap / 2 - .9)), (y0 + back + 2, z + q * (gap / 2 - .9))], -w * .42, w * .42, inner, 'x', ch=.5)
        e = prism([(y0 + back + 4, z + q * (gap / 2 - .85)), (y1 - 7, z + q * (gap / 2 - .85)), (y1 - 7, z + q * (gap / 2 - 1.15)), (y0 + back + 4, z + q * (gap / 2 - 1.15))], -w * .2, w * .2, 'x', 'x')
        if side: a, b, e = [rot(k, 'Y', 90, (0, 0, z)) for k in (a, b, e)]
        o += [a, b]; g.append(e)
    for e in g: glow(e, name, glowm)
    glow(lathe([(y0 + back + 1.2, r * .5), (y0 + back + 2.1, r * .5), (y0 + back + 2.1, .02)], 'x', (0, z), 'y', 20, caps=False), name, glowm); return o
def ringhead(y0, y1, z, r=9, R=13, n=3, mat='gm', inner='steel', glowm='glow_acc', name='core', a0=90, seg=32):
    """고리 총구: 가는 다리 n 개가 앞 고리를 띄워 받치고 가운데 빛"""
    L = y1 - y0; o = [lathe([(y0 - 2, r * .9), (y0, r + 1.6), (y0 + L * .22, R * .92), (y0 + L * .3, R * .92), (y0 + L * .3, r * .55)], mat, (0, z), 'y', seg)]
    o.append(tubeh(y0 + L * .62, y1, R, R * .62, mat, (0, z), 'y', seg, 1.1))
    for i in range(n):
        a = (a0 + 360 / n * i) * D2R; f = prism([(y0 + L * .1, R * .55), (y0 + L * .24, R * .98), (y0 + L * .9, R * 1.04), (y0 + L * .84, R * .7), (y0 + L * .3, R * .66)], -R * .2, R * .2, mat, 'x', ch=.6); o.append(move(rot(f, 'Y', math.degrees(math.pi / 2 - a)), 0, 0, z))
    glow(lathe([(y0 + L * .305, R * .5), (y0 + L * .36, R * .48), (y0 + L * .36, .02)], 'x', (0, z), 'y', 20, caps=False), name, glowm); glow(tubeh(y0 + L * .66, y0 + L * .74, R * .64, R * .56, 'x', (0, z), 'y', 24, .1), name, glowm); return o
# ── 탄창(에너지 셀) ────────────────────────────────────
def cellmag(m, top=0, bot=None, mat='gm', shell='cer', win=(24, 88), ww=6.4, segs=6, lip=True, base=True, sides=True, glowm='glow_acc', nose=True, plate=(16, 100), pin=True):
    """에너지 셀 탄창: 흑연 틀 + 흰 옆판 + 충전량 빛 칸. 위에는 무탄피 탄심과 접점"""
    bot = m.L if bot is None else bot; o = [m.seg(top, bot - 6, mat=mat, ch=1.0, r=3.2)]
    if lip: cut(o[0], m.seg(top - 6, top + 9, dh=-2.4, dd=-2.6, mat='dark', ch=0, n=1))
    if sides: s = m.seg(plate[0], plate[1], dh=1.1, dd=-4.6, mat=shell, ch=1.0, r=2.0); o.append(s)
    if base: o.append(m.seg(bot - 9, bot, dh=1.5, dd=2.2, mat='gm2', ch=2.0, n=1, r=3.4))
    if win: # 빛 칸: 양옆을 파고 칸칸이 빛
        t0, t1 = win; p = (t1 - t0) / segs
        W = [m.poly(rect(t0 + .4, -ww / 2, t1 - .4, ww / 2, 1.8, 3), 6)]; xs = m.hw + 1.1 if sides else m.hw
        for q in o[:2]: cut(q, [prism(w, sx * (xs - 2.4), sx * (xs + 3), 'dark', 'x') for w in W for sx in (-1, 1)])
        for i in range(segs):
            P = m.poly(rect(t0 + p * i + 1.2, -ww / 2 + 1.0, t0 + p * (i + 1) - .6, ww / 2 - 1.0, .5, 1), 9)
            for sx in (-1, 1): a, b = sorted((sx * (xs - 2.45), sx * (xs - 1.5))); glow(prism(P, a, b, 'x', 'x', ch=.2 if sx > 0 else 0, ch0=.2 if sx < 0 else 0), 'cell', glowm)
    return o
def slug(p, d, r=4.2, L=26, mat='steel', tip='copper', glowm='glow_acc', name='cell', seg=14):
    """무탄피 탄: 금속 탄심 + 빛나는 추진 고리"""
    m = Matrix.Translation(p) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4(); o = [xf(lathe([(0, r * .8), (.6, r), (L * .5, r), (L * .52, r * .8), (L * .60, r * .8), (L * .62, r * .92), (L * .74, r * .8), (L * .9, r * .4), (L, r * .1)], mat, (0, 0), 'z', seg), m)]
    if glowm: glow(xf(lathe([(L * .525, r * .82), (L * .53, r * .9), (L * .59, r * .9), (L * .595, r * .82)], 'x', (0, 0), 'z', seg, caps=False), m), name, glowm)
    return o
# ── 겉 디테일 ──────────────────────────────────────────
def fhex(side, u0, u1, v0, v1, R=2.4, gap=.8, mat='dark', d=.45, keep=None, ch=.35):
    """벌집 무늬 파인 자리"""
    s = sd(side); dx = (R * 2) * math.cos(math.pi / 6) + gap; dy = R * 1.5 + gap * .87; j = 0; v = v0 + R
    while v <= v1 - R + .01:
        u = u0 + R + (dx / 2 if j % 2 else 0)
        while u <= u1 - R + .01:
            if keep is None or keep(u, v): fplate(s, [(u + (R) * math.cos(math.pi / 6 + math.pi / 3 * i), v + (R) * math.sin(math.pi / 6 + math.pi / 3 * i)) for i in range(6)], -d, ch, mat, step=9)
            u += dx
        v += dy; j += 1
def grip_detail(key=None, panel='grip', line=True, z0=-66, top=5):
    """미래 손잡이: 벌집 미끄럼막이 + 빛줄기"""
    F, B = gfront, gback
    for sd_ in ('L', 'R'):
        s = Side(sd_, key); zz = [z0 + 9, z0 + 20, -30, -15, top]; P = rp([(F(z) - 6.5, z) for z in zz] + [(B(z) + 7.5, z) for z in zz[::-1]], 3.5, 3); fgroove(s, P, .8, .4, closed=True, step=5)
        fhex(s, -10, 40, z0 + 12, top - 2, 2.1, .9, 'seam', .3, keep=lambda u, v: B(v) + 11 < u < F(v) - 10)
def rear_fins(y, zr, zs, mat='black', gap=7.4, w=2.4, L=20, glowm='glow_trit', cat='ironr', base=9.6, bone=None):
    """뒤 가늠자: 양옆 얇은 지느러미 두 장 (끝에 빛점). 사이로 앞 빛점을 맞춤"""
    b = prism([(-base - 1.6, zr - 4.6), (-base - 1.6, zr + .8), (-base + .8, zr + 2.8), (base - .8, zr + 2.8), (base + 1.6, zr + .8), (base + 1.6, zr - 4.6), (base - .8, zr - 6), (base - .8, zr - 1), (-base + .8, zr - 1), (-base + .8, zr - 6)], y - L * .55, y + L * .45, mat, 'y', ch=1.0); o = [b]
    for q in (-1, 1):
        f = prism(rp([(y - 8, zr + 1), (y - 5.4, zs + 1.2), (y - 3.4, zs + 3.4), (y + .4, zs + 3.4), (y + 7.4, zr + 1)], 1.0, 2), q * gap - w / 2, q * gap + w / 2, mat, 'x', ch=.6); o.append(f)
        glow(prism(rect(-.62, -2.1, .62, 1.3, .4, 2), 0, .35, 'x', 'y'), 'trit_r', glowm, cat=cat, bone=bone); GLOWS[-1][3].data.transform(Matrix.Translation((q * gap, y - 5.9, zs)) @ Matrix.Rotation(math.pi, 4, 'Z')); GLOWS[-1][3].data.update()
    return o
def front_fin(y, zr, zs, mat='black', L=22, post=1.3, base=9.6, wing=True, glowm='glow_trit', cat='irons', bone=None, dot=1.25):
    """앞 가늠쇠: 뒤로 기운 칼날 하나 + 끝 빛점"""
    o = [prism([(-base - 1.6, zr - 4.6), (-base - 1.6, zr + .8), (-base + .8, zr + 2.8), (base - .8, zr + 2.8), (base + 1.6, zr + .8), (base + 1.6, zr - 4.6), (base - .8, zr - 6), (base - .8, zr - 1), (-base + .8, zr - 1), (-base + .8, zr - 6)], y - L * .5, y + L * .5, mat, 'y', ch=1.0)]
    o.append(prism(rp([(y - 3.0, zs - 2.2), (y - 2.6, zs + 1.5), (y + .8, zs + 1.5), (y + 10, zr + 1), (y - 9, zr + 1)], .7, 2), -post, post, mat, 'x', ch=.35))
    if wing: o += [prism([(q * a, c) for a, c in [(5.6, zr + 1), (8.4, zr + 1), (9.2, zs - 9), (8.0, zs - 6), (6.4, zs - 9)]], y - 4, y + 4, mat, 'y', ch=.6) for q in (-1, 1)]
    trit((0, y - 2.75, zs), dot, 'front_trit', cat=cat, bone=bone, mat=glowm); return o
def screen(c, n, u, w, h, bone=None, lift=.5, bezel=True, body=None):
    """잔탄 화면: c 가운데, n 바깥 방향, u 글자가 흐르는 방향. 게임이 남은 탄 수를 그려 넣음 (assemble.mjs 가 판을 만듦)"""
    c, n, u = Vector(c), Vector(n).normalized(), Vector(u).normalized(); v = n.cross(u).normalized(); u = v.cross(n).normalized(); R = Matrix((u, v, n)).transposed().to_4x4(); T = Matrix.Translation(c) @ R; o = []
    if bezel: o.append(xf(prism(rp([(-w / 2 - 2.2, -h / 2 - 1.6), (w / 2 + 2.2, -h / 2 - 1.6), (w / 2 + 2.2, h / 2 + 1.6), (-w / 2 - 2.2, h / 2 + 1.6)], 1.8, 3), -4, lift, 'black', 'z', ch=.7, ch0=0), T))
    INFO['screen'] = {'c': [round(q, 3) for q in (c + n * (lift + .12))], 'u': [round(q, 5) for q in u], 'v': [round(q, 5) for q in v], 'w': w, 'h': h, 'bone': bone or Part.cur[0]}
    return o
def facet(hw, zt, tw, tc, k=.5):
    """hull 단면의 깎인 윗면(왼쪽): 가운데 점과 바깥 방향 → (x, z), (nx, nz)"""
    a = np.array([-hw, zt - tc]); b = np.array([-hw * tw, zt]); d = b - a; n = np.array([-d[1], d[0]]); n = n / np.linalg.norm(n); p = a + d * k; return tuple(p), tuple(n)
def spine(y0, y1, z, hw=8, h=3, mat='gm2', ch=.8):
    return prism(rect(-hw, z - h, hw, z), y0, y1, mat, 'y', ch=ch)
def strut(p0, p1, w=4, h=7, mat='gm', ch=1.2):
    """기울어진 네모 막대 (yz 면)"""
    a, b = np.array(p0, float), np.array(p1, float); d = (b - a) / np.linalg.norm(b - a); n = np.array([-d[1], d[0]]) * h / 2; return prism([tuple(a - n), tuple(b - n), tuple(b + n), tuple(a + n)], -w, w, mat, 'x', ch=ch)

def rear_hump(y0, y1, zr, zs, mat='black', ys=None, gap=7.4, w=2.4, glowm='glow_trit', cat='ironr', bone=None, hw=11):
    """몸통에서 솟은 뒤 가늠자: 낮은 언덕 + 지느러미 두 장. 가운데는 시야 홈"""
    ys = y0 + (y1 - y0) * .42 if ys is None else ys; h = min(6.5, (zs - zr) * .3)
    b = hull([(y0, sec(hw * .8, zr - 4, zr + h * .45, .7, 2.6, r=.8)), (y0 + (ys - y0) * .7, sec(hw, zr - 4, zr + h, .72, 3.6, r=.8)), (ys + 6, sec(hw, zr - 4, zr + h, .72, 3.6, r=.8)), (y1, sec(hw * .8, zr - 4, zr + 1.2, .7, 1.8, r=.6))], mat, .7)
    cut(b, prism([(-4.4, zr + 40), (-4.4, zr + h - 2.6), (-3.0, zr + h - 4), (3.0, zr + h - 4), (4.4, zr + h - 2.6), (4.4, zr + 40)], y0 - 5, y1 + 5, mat, 'y')); o = [b]
    for q in (-1, 1):
        f = prism(rp([(ys - 9, zr + h - 2), (ys - 5.0, zs + 1.0), (ys - 3.0, zs + 3.2), (ys + 1.2, zs + 3.2), (ys + 10, zr + h - 2)], 1.0, 2), q * gap - w / 2, q * gap + w / 2, mat, 'x', ch=.6); o.append(f)
        t = -5.6; g = prism(rect(-.62, -2.1, .62, 1.3, .4, 2), 0, .35, 'x', 'y'); xf(g, Matrix.Translation((q * gap, ys + t + .1, zs)) @ Matrix.Rotation(math.pi, 4, 'Z')); glow(g, 'trit_r', glowm, cat=cat, bone=bone)
    INFO.setdefault('mount', {}); INFO['_rear'] = (ys + t, zs); return o
def front_shark(y0, y1, zr, zs, mat='black', ys=None, w=1.5, bw=5.5, glowm='glow_trit', cat='irons', bone=None, dot=1.3, hole=True, slope=.0):
    """몸통에서 솟은 앞 가늠쇠: 상어 지느러미 + 끝 빛점. zr 은 앞뒤 바닥 높이"""
    ys = y0 + (y1 - y0) * .62 if ys is None else ys; R = []
    P = [(y0, zr - 3), (y1, zr - 3), (y1, zr + .5), (ys + 3.2, zs + 1.0), (ys + 1.2, zs + 1.9), (ys - 2.4, zs + 1.9), (ys - 3.0, zs + .6), (ys - 3.6, zs - 2.4), (y0, zr + .5)]
    f = prism(rp([(a, b, .8 if b > zr + 5 else 0) for a, b in P], 0, 2), -bw, bw, mat, 'x'); # 위로 갈수록 얇아지게 다듬음
    k = [(-bw, zr - 4), (bw, zr - 4), (bw, zr + 1.5), (w + .6, zr + (zs - zr) * .42), (w, zs + 3), (-w, zs + 3), (-w - .6, zr + (zs - zr) * .42), (-bw, zr + 1.5)]; isect(f, prism(k, y0 - 2, y1 + 2, mat, 'y')); bevel(f, .35, 1, 40)
    if hole and zs - zr > 14: z = zr + (zs - zr) * .36; cut(f, prism(rp([(ys - (zs - zr) * .55, zr + 4), (ys + 5.5, zr + 4), (ys + 2.0, zs - 7), (ys - 2.4, zs - 7)], 1.6, 3), -20, 20, mat, 'x'))
    trit((0, ys - 3.25, zs), dot, 'front_trit', cat=cat, bone=bone, mat=glowm); INFO['_front'] = (ys - 3.3, zs); return [f]
def setsight(e=.075, **k):
    r, f = INFO['_rear'], INFO['_front']; INFO.setdefault('mount', {})['sight'] = {'r': [round(r[0] / 1e3, 5), round(r[1] / 1e3, 5)], 'f': [round(f[0] / 1e3, 5), round(f[1] / 1e3, 5)], 'e': e}; INFO.setdefault('fit', {})['sight'] = [0, round(f[0] / 1e3, 5), round(f[1] / 1e3, 5)]
def smartrail(y0, y1, zt, hw=8.6, mat='gm', zb=None, dots=True, slots=True, glowm='glow_acc', drop=0):
    """매끈한 윗레일: 납작한 등뼈 + 드문드문 네모 자리. 조준경이 자석처럼 붙는 자리"""
    zb = zt - 7 if zb is None else zb; o = prism([(-hw, zt - 2.2), (-hw + 2.0, zt), (hw - 2.0, zt), (hw, zt - 2.2), (hw, zt - 3.4), (hw - 1.6, zt - 5), (hw - 1.6, zb), (-hw + 1.6, zb), (-hw + 1.6, zt - 5), (-hw, zt - 3.4)], y0, y1, mat, 'y', ch=(1.4, 3.0))
    if slots:
        n = max(1, int((y1 - y0 - 16) // 22)); a = (y0 + y1) / 2 - (n - 1) * 11; cut(o, [prism(rect(-hw - 1, a + 22 * i - 4.5, hw + 1, a + 22 * i + 4.5, 0), zt - 1.3, zt + 2, mat, 'z') for i in range(n)])
    return o
# ── 손잡이 뭉치·권총 부품 ─────────────────────────────────
PHIP = (88, -122, 255)  # 권총 허리 자세 미리보기
def tgrip(z1=31, mat='poly', cap='gm2', tail=True, hw=14.8, **k):
    o = list(pgrip(z1=z1, mat=mat, cap=cap, waves=.4, hw=hw, **k))
    if tail: o.append(prism(rp([(-26, 31), (-22, 20), (-8, 16), (4, 26), (4, 34)], 4, 4), -12.5, 12.5, mat, 'x', ch=3))
    return o
def sguard(y0=42, y1=103, zb=-1.6, zt=22, hw=5.2, mat='gm'):
    """매끈한 방아쇠울"""
    return prism(rp([(y0, zt - 2), (y0 + 3, zb + 8, 3), (y0 + 10, zb + 2.8, 4), (y1 - 9, zb, 4), (y1, zb + 8), (y1, zt), (y1 - 7.4, zt), (y1 - 7.4, zb + 7, 6), (y0 + 13, zb + 8, 6), (y0 + 8, zb + 15, 5), (y0 + 8, zt)], 0, 4), -hw, hw, mat, 'x', ch=1.4)
def pirons(yr, yf, zr, zf, zs, mat='black', bone='slide', gap=5.6, w=2.2, glowm='glow_trit', fbone=None):
    """권총 가늠자: 뒤 지느러미 둘 + 앞 지느러미 하나, 셋 다 끝에 빛점"""
    fbone = fbone or bone
    with Part(bone, 'ironr'):
        b = prism(rp([(yr - 9, zr - 1.5), (yr - 6, zr + .6), (yr - 3.4, zs + 1.3), (yr - 1.4, zs + 2.2), (yr + 2, zs + 2.2), (yr + 13, zr - 1.5)], .7, 2), -gap - w / 2, gap + w / 2, mat, 'x', ch=.9)
        cut(b, prism(rp([(-gap + w / 2, zs + 9), (-gap + w / 2, zr + 1.2), (gap - w / 2, zr + 1.2), (gap - w / 2, zs + 9)], .8, 2), yr - 20, yr + 20, mat, 'y')); add(b); y = yr - 6 + 2.6 * (zs - zr - .6) / (zs + .7 - zr) - .05
        for q in (-1, 1): trit((q * gap, y, zs), .85, 'trit_r', d=(0, -1, .5), mat=glowm, cat='ironr', bone=bone)
    with Part(fbone, 'irons'):
        add(prism(rp([(yf - 6, zf - 1.5), (yf - 3.2, zs + 1.1), (yf - 1.6, zs + 1.7), (yf + .8, zs + 1.7), (yf + 10, zf - 1.5)], .6, 2), -1.5, 1.5, mat, 'x', ch=.4)); y = yf - 6 + 2.8 * (zs - zf + 1.5) / (zs + 2.6 - zf) - .05
        trit((0, y, zs), .95, 'front_trit', d=(0, -1, .5), mat=glowm, cat='irons', bone=fbone)
def hexa(u, v, r, a0=30): return [(u + r * math.cos((a0 + 60 * i) * D2R), v + r * math.sin((a0 + 60 * i) * D2R)) for i in range(6)]
def lattice(y0, y1, z, R=15.6, n=7, hr=5.0, mat='cerk', core='gm2', wall=2.4, sides=8, rows=None, glowm='glow_acc', name='core', cap=5, x=0, stag=True, ends='gm2', cr=.62, rings=True):
    """음향 격자 소음기: 각진 통에 벌집 구멍을 뚫고 속심과 빛 고리가 비침"""
    k = 1 / math.cos(math.pi / sides); a0 = math.pi / sides; P = [(y0, (R - 1.6) * k), (y0 + 1.6, R * k), (y1 - 1.6, R * k), (y1, (R - 1.6) * k)]
    o = lathe(P, mat, (x, z), 'y', sides, a0=a0); cut(o, lathe([(y0 + cap, (R - wall) * k), (y1 - cap, (R - wall) * k)], 'dark', (x, z), 'y', sides, a0=a0)); C = []; p = (y1 - y0 - 2 * cap - 2) / n
    for f in range(sides) if rows is None else rows:
        for i in range(n - (1 if stag and f % 2 else 0)): y = y0 + cap + 1 + p * (i + .5 + (.5 if stag and f % 2 else 0)); C.append(xf(prism(hexa(y, 0, hr, 0), R * .55, R * 1.3, 'dark', 'x'), Matrix.Translation((x, 0, z)) @ Matrix.Rotation(-2 * math.pi * f / sides, 4, 'Y')))
    cut(o, C); r = [o, lathe([(y0 + 1, R * cr), (y1 - 1, R * cr)], core, (x, z), 'y', 16)]
    if ends: r += [lathe([(q0, (R - 1) * k * .86), (q0 + 1.5, (R + .5) * k), (q1 - 1.5, (R + .5) * k), (q1, (R - 1) * k * .86)], ends, (x, z), 'y', sides, a0=a0) for q0, q1 in ((y0 - .4, y0 + 7), (y1 - 7, y1 + .4))]
    if rings:
        for i in range(n): y = y0 + cap + 1 + p * (i + .5); glow(lathe([(y - 1.1, R * cr + .1), (y - 1.0, R * cr + .7), (y + 1.0, R * cr + .7), (y + 1.1, R * cr + .1)], 'x', (x, z), 'y', 18, caps=False), name, glowm)
    return r
def battery(p, d, r=7.8, L=52, body='acc', cap='brass', glowm='glow_acc', name='cell', seg=20):
    """에너지 산탄·전지: 금속 뚜껑 + 몸통 + 빛 띠"""
    m = Matrix.Translation(p) @ Vector(d).to_track_quat('Z', 'Y').to_matrix().to_4x4()
    o = [xf(lathe([(0, r * .9), (.8, r * 1.02), (2.4, r * 1.02), (2.6, r * .94), (3.6, r * .94), (3.8, r), (L * .24, r), (L * .25, r * .93)], cap, (0, 0), 'z', seg), m), xf(lathe([(L * .24, r * .9), (L * .34, r * .9), (L * .35, r * .97), (L - 3.4, r * .97), (L - .8, r * .8), (L, r * .5)], body, (0, 0), 'z', seg), m)]
    if glowm: glow(xf(lathe([(L * .255, r * .91), (L * .26, r * .96), (L * .335, r * .96), (L * .34, r * .91)], 'x', (0, 0), 'z', seg, caps=False), m), name, glowm)
    return o
def mbase(z=-66.2, h=9, hw=15.2, y0=-16, y1=26.4, mat='gm2', glowm='glow_acc', line=True):
    """손잡이 탄창 바닥: 손잡이 밑에 딱 맞는 받침 + 빛줄기"""
    if line: [glow(prism(rect(y0 + 7, z - h * .58, y1 - 8, z - h * .58 + 1.7, .8), *sorted((q * (hw - .3), q * (hw + .05))), 'x', 'x'), 'cell', glowm) for q in (-1, 1)]
    return prism(rp([(y0, z), (y1, z), (y1 - 2.6, z - h, 3), (y0 + 2.4, z - h, 3)], 0, 3), -hw, hw, mat, 'x', ch=2.4)
# ── 긴 총 부품 ──────────────────────────────────────────
S = lambda hw, zt, tc=13, tw=.54, zb=40, r=2.4: sec(hw, zb, zt, tw, tc, r=r)                       # 윗날 단면
Kl = lambda hw, zb, zt=53, bc=11, bw=.56, r=2.2: sec(hw, zb, zt, .86, 2.4, bw, bc, r)              # 용골 단면
def vgrip(y, z0, z1, mat='grip', hw=12.4, d=26, tilt=0, cap='gm2', glowm='glow_acc', n=10):
    """앞 손잡이: 가운데가 살짝 잘록한 둥근 기둥 + 바닥 뚜껑과 빛 띠"""
    R = []
    for z in np.linspace(z0 + 7.4, z1, n): t = (z - z0) / (z1 - z0); s = 1 - .07 * math.sin(t * math.pi); c = y + tilt * (z1 - z); R.append([(a, b, z) for a, b in rp([(-hw * s, c - d / 2 * s), (hw * s, c - d / 2 * s), (hw * s * .95, c + d / 2 * s), (-hw * s * .95, c + d / 2 * s)], 7, 4)])
    P = ccw([(a, b) for a, b, _ in R[0]]); o = [loft(R, mat, 'vgrip'), prism(inset(P, -.9), z0, z0 + 6, cap, 'z', ch=.8, ch0=2.0)]
    if glowm: glow(prism(inset(P, .3), z0 + 5.9, z0 + 7.5, 'x', 'z', caps=False), 'glow', glowm)
    else: o.append(prism(inset(P, .5), z0 + 5.9, z0 + 7.5, 'dark', 'z'))
    return o
def vgrip_detail(y, z0, z1, hw, n=5, d=26, key=None, tilt=0):
    for sd_ in ('L', 'R'):
        s = Side(sd_, key)
        for i in range(n): z = z0 + 16 + (z1 - z0 - 30) * i / (n - 1); c = y + tilt * (z1 - z); fgroove(s, [(c - d * .3, z), (c + d * .3, z + 3)], 1.6, .5)
def knob(y, z, x, side=-1, L=9, r=4.4, mat='gm2', stem=5):
    """옆 노리쇠 손잡이: x 는 바깥 끝(양수)"""
    o = [prism(rp([(y - 6.5, z - 4), (y + 6.5, z - 4), (y + 6.5, z + 4), (y - 6.5, z + 4)], 2.2, 3), *sorted((side * (x - L), side * x)), mat, 'x', ch=1.2), box(*sorted((side * (x - L - stem - 6), side * (x - L + 1))), y - 4, y + 4, z - 2.6, z + 2.6, mat, ch=.4)]
    return o
def recoil(y0, y1, z, r=8, n=6, tube=None, x=0, mat='coil'):
    """개머리판 속 반동 흡수 코일"""
    tube = tube or r * .75; o = [lathe([(y0, tube * .8), (y0 + 1.5, tube), (y1 - 1.5, tube), (y1, tube * .8)], 'steel', (x, z), seg=18), lathe([(y0 + 3, tube), (y0 + 4, r + .6), (y0 + 12, r + .6), (y0 + 13, tube)], 'gm2', (x, z), seg=20), lathe([(y1 - 13, tube), (y1 - 12, r + .6), (y1 - 4, r + .6), (y1 - 3, tube)], 'gm2', (x, z), seg=20)]; p = (y1 - y0 - 32) / n
    for i in range(n): a = y0 + 16 + p * i; o.append(lathe([(a, tube * .9), (a + .01, r), (a + p * .6, r), (a + p * .6 + .01, tube * .9)], mat, (x, z), seg=20)); wind(a + .4, a + p * .6 - .4, r, z, x, mat); glow(lathe([(a + p * .68, tube + .05), (a + p * .69, tube + .6), (a + p * .91, tube + .6), (a + p * .92, tube + .05)], 'x', (x, z), 'y', 16, caps=False), 'core', 'glow_acc')
    return o
def capdrum(yc, zc, R, hw, mat='gm', shell='cer', n=8, glowm='glow_acc', name='cell', hub=.34):
    """축전 원반 탄창: 양면에 부채꼴 빛 칸 + 가운데 허브"""
    P = [(-hw, R * .9), (-hw + 2.6, R * .97), (-hw * .55, R), (hw * .55, R), (hw - 2.6, R * .97), (hw, R * .9)]; o = [lathe(P, mat, (yc, zc), 'x', 56)]; G = []
    for q in (-1, 1):
        d = lathe([(q * (hw - 3), R * .86), (q * (hw + 1.6), R * .86), (q * (hw + 2.4), R * .83), (q * (hw + 2.4), .02)], shell, (yc, zc), 'x', 56, caps=False); f = lathe([(q * (hw - 3), .02), (q * (hw - 3), R * .86)], shell, (yc, zc), 'x', 56, caps=False); d = join([d, f]); weld(d); C = []
        for i in range(n):
            a = 2 * math.pi * (i + .5) / n; h = math.pi / n * .80; r0, r1 = R * .46, R * .76; w = rp([(yc + r * math.cos(a + s_ * h * k), zc + r * math.sin(a + s_ * h * k)) for r, s_, k in ((r0, -1, .84), (r1, -1, .93), (r1 * 1.035, 0, 1), (r1, 1, .93), (r0, 1, .84), (r0 * .94, 0, 1))], 2.0, 3); C.append(prism(w, *sorted((q * (hw - .6), q * (hw + 6))), 'dark', 'x')); g = prism(inset(ccw(w), 1.4), *sorted((q * (hw - .65), q * (hw + .5))), 'x', 'x'); glow(g, name, glowm)
        cut(d, C); o.append(d); o.append(lathe([(q * (hw + 1), R * hub), (q * (hw + 4.2), R * hub), (q * (hw + 5.2), R * hub - 1.2), (q * (hw + 5.2), R * hub * .62), (q * (hw + 3.6), R * hub * .54), (q * (hw + 3.6), .02)], 'gm2', (yc, zc), 'x', 32, caps=False)); fix = lathe([(q * (hw + 1), .02), (q * (hw + 1), R * hub)], 'gm2', (yc, zc), 'x', 32, caps=False); o[-1] = join([o[-1], fix]); weld(o[-1])
        glow(lathe([(q * (hw + 3.65), R * hub * .5), (q * (hw + 3.9), R * hub * .44), (q * (hw + 3.9), R * hub * .3), (q * (hw + 3.65), R * hub * .24)], 'x', (yc, zc), 'x', 26, caps=False), name, glowm)
    return o
# ── 조준경·뼈대·양각대 ──────────────────────────────────
def trusswin(y0, y1, z0, z1, n, t=5.5, r=1.8, x=60, half=True):
    """세모 뼈대 창: 위아래로 번갈아 뚫음"""
    p = (y1 - y0) / (n + (.5 if half else 0)); o = []
    for i in range(n):
        a = y0 + p * i; T = [[(a, z0), (a + p, z0), (a + p / 2, z1)]]
        if half or i < n - 1: T.append([(a + p / 2, z1), (a + p, z0), (a + 1.5 * p, z1)])
        o += [prism(rp(inset(ccw(q), t / 2), r, 3), -x, x, 'dark', 'x') for q in T]
    return o
def bipod(y0, y1, z, hw=11, r=3.6, mat='gm2', foot='rub', shell='gm'):
    """접힌 양각대: 총열 밑에 나란히 누운 두 다리"""
    o = [prism(rp([(y0 - 2, z - 6), (y0 + 22, z - 6), (y0 + 22, z + 5), (y0 - 2, z + 5)], 2, 3), -hw - 1, hw + 1, shell, 'x', ch=2)]
    for q in (-1, 1): o += [prism(rp([(q * hw - 4, z - 4), (q * hw + 4, z - 4), (q * hw + 4, z + 4), (q * hw - 4, z + 4)], 1.8, 3), y0 + 10, y0 + (y1 - y0) * .58, mat, 'y', ch=1), lathe([(y0 + (y1 - y0) * .57, r * .9), (y1 - 20, r * .9)], 'steel', (q * hw, z), 'y', 16), prism(rp([(q * hw - 4.6, z - 4.6), (q * hw + 4.6, z - 4.6), (q * hw + 4.6, z + 4.6), (q * hw - 4.6, z + 4.6)], 2, 3), y1 - 22, y1, foot, 'y', ch=1.6)]
    return o
# ── 익숙한 총 모양 부품 ──────────────────────────────────
def slots(y0, y1, z0, z1, n, gap=12, sl=4, r=2.0, x0=6, sides=(-1, 1)):
    """옆면에 나란한 긴 구멍 n개"""
    L = (y1 - y0 - gap * (n - 1)) / n; return [slot3(q, y0 + i * (L + gap), y0 + i * (L + gap) + L, z0, z1, sl, r, x0) for i in range(n) for q in sides]
def guard8(y0, y1, hw, zb, zt, mat='cer', tc=13, bc=13, tw=.56, bw=.56, end=.9, wall=3.0, rows=(), z=62, r=8.4, nose=12, n=None, low=None, lowz=None, sleeve=True):
    """팔각 앞덮개: 닫힌 껍질 + 옆 구멍 줄(rows = (z0,z1,개수,틈,기울기)). 구멍 속으로 가속 코일이 살짝 보임"""
    a = lambda k, d=0.0: sec(hw * k, zb + d, zt - d, tw, tc * k, bw, bc * k, 2.2); e = (1 - end) * .5 * (zt - zb)
    o = hull([(y0, a(.97, .7)), (y0 + 1.6, a(1)), (y1 - nose, a(1)), (y1, a(end, e))], mat, 0); inn = lambda k, d: sec(hw * k - wall, zb + d + wall, zt - d - wall, tw, tc * k - 1, bw, bc * k - 1, 1.8)
    cut(o, hull([(y0 - 4, inn(1, 0)), (y1 - nose, inn(1, 0)), (y1 + 1, inn(end, e))], 'dark', 0)); L = (y0 + 12, y1 - nose - 6)
    for w in rows: cut(o, *slots(w[5] if len(w) > 5 else L[0], w[6] if len(w) > 6 else L[1], w[0], w[1], w[2], w[3], w[4]))
    R = [o]
    if low: # 아래쪽 다른 색 바닥판
        lz = lowz or zb + bc; k = dup(o); trim(k, [(y0 - 5, zb - 5), (y1 + 5, zb - 5), (y1 + 5, lz), (y0 - 5, lz)], r=0); setmat(k, low); trim(o, [(y0 - 5, lz + .5), (y1 + 5, lz + .5), (y1 + 5, zt + 5), (y0 - 5, zt + 5)], r=0); R.append(k)
    R.append(hull([(y1 - 5, inn(end * 1.02, e * .8)), (y1 - 3, inn(end * 1.02, e * .8))], 'gm2', 0)); R += list(accel(y0 - 2, y1 - 6, z, r, n or max(3, int((y1 - y0) / 26)), 4.2, mat='gm2', seg=16)); 
    return R
def gbarrel(y0, y1, z, r, mat='steel', n=0, x=0, collar=True, step=.4, crown_=True):
    """둥근 총열: 뒤가 굵고 앞이 가늠. n = 세로 홈 수"""
    m = y0 + (y1 - y0) * step; o = []
    if n: o.append(fluted(y0, y1, r, z, n, mat=mat))
    else: o.append(lathe([(y0, r + 1.0), (m - 3, r + 1.0), (m, r), (y1 - .8, r), (y1, r - .8)], mat, (x, z), seg=34))
    if collar: o.append(lathe([(y0 - 1, r + 2), (y0 + .6, r + 3.6), (y0 + 9, r + 3.6), (y0 + 10.4, r + 2), (y0 + 10.6, r + .6)], 'gm2', (x, z), seg=36))
    return o
def birdcage(y0, y1, z, r=5, R=11, n=6, mat='gm', x=0, glowm='glow_acc', name='core'):
    """소염기: 둥근 통에 긴 홈"""
    L = y1 - y0; o = lathe([(y0, R - 1.6), (y0 + 1.2, R), (y0 + L * .26, R), (y0 + L * .28, R - 1), (y0 + L * .33, R - 1), (y0 + L * .35, R), (y1 - 1.6, R), (y1, R - 1.6)], mat, (x, z), 'y', 40); cut(o, lathe([(y0 + L * .3, r), (y1 - 5, r), (y1 + 1, r + 2.4)], 'dark', (x, z), 'y', 28)); C = []
    for i in range(n): C.append(xf(prism(stadium(y0 + L * .48, 0, y1 - L * .16, 0, R * .19, 5), R * .35, R * 1.5, 'dark', 'x'), Matrix.Translation((x, 0, z)) @ Matrix.Rotation(-(90 + 360 * i / n) * D2R, 4, 'Y')))
    cut(o, C); glow(lathe([(y0 + L * .30 + .1, r - .05), (y0 + L * .30 + .2, .02)], 'x', (x, z), 'y', 24, caps=False), name, glowm); return [o]
def boxbrake(y0, y1, z, r=5, w=12, h=11, n=2, mat='gm', slant=5, glowm='glow_acc', name='core', k=.5):
    """각진 제퇴기: 옆으로 뚫린 방 n개"""
    a = lambda s: sec(w * s, z - h * s, z + h * s, k, h * s * .55, k, h * s * .55, 1.6); o = hull([(y0, a(.8)), (y0 + 3, a(1)), (y1 - 3, a(1)), (y1, a(.86))], mat, 0); L = y1 - y0; cut(o, lathe([(y0 + L * .22, r), (y1 - 3, r), (y1 + 1, r + 1.6)], 'dark', (0, z), 'y', 28)); p = (L * .74 - 6) / n
    for i in range(n): cut(o, prism(para(y0 + L * .24 + p * i, y0 + L * .24 + p * i + p * .62, z - h * .52, z + h * .52, slant, 2), -40, 40, 'dark', 'x'))
    glow(lathe([(y0 + L * .22 + .1, r - .05), (y0 + L * .22 + .2, .02)], 'x', (0, z), 'y', 24, caps=False), name, glowm); return [o]
def supcan(y0, y1, z, R=15.4, mat='cerk', ring='gm2', glowm='glow_acc', name='core', n=8, bands=(.14, .9), flat=False, seg=48):
    """둥근 소음기: 매끈한 통 + 얕은 세로 홈 + 빛 고리 둘"""
    L = y1 - y0; g = [y0 + L * b for b in bands]; o = lathe([(y0, R - 3.4), (y0 + 2.6, R)] + [q for b in g for q in ((b - 2.4, R), (b - 2.1, R - 1.2), (b + 2.1, R - 1.2), (b + 2.4, R))] + [(y1 - 2.6, R), (y1, R - 3)], mat, (0, z), 'y', seg)
    if n: cut(o, [xf(prism(stadium(g[0] + 9, 0, g[1] - 9, 0, 1.7, 5), R - .9, R + 4, 'dark', 'x'), Matrix.Translation((0, 0, z)) @ Matrix.Rotation(-(360 * (i + .5) / n) * D2R, 4, 'Y')) for i in range(n)])
    cut(o, lathe([(y1 - 7, R * .40), (y1 - 1.5, R * .40), (y1 + 1, R * .56)], 'dark', (0, z), 'y', 28)); glow(lathe([(y1 - 6.9, R * .395), (y1 - 6.8, .02)], 'x', (0, z), 'y', 22, caps=False), name, glowm)
    for b in g: glow(lathe([(b - 1.3, R - 1.25), (b - 1.0, R - .75), (b + 1.0, R - .75), (b + 1.3, R - 1.25)], 'x', (0, z), 'y', seg, caps=False), name, glowm)
    return [o]
def buttstock(yf, yb, zt, neck, toe, hw=15.4, drop=5, mat='cer', low='gm', hole=True, pad=13, wall=17, band=16, hk=(.17, .47), padm='rub', tc=12, tw=.54):
    """보통 개머리판: 위 껍질 + 아래 등뼈 + 세모 구멍 하나 + 어깨 고무판. yf 몸통 쪽, yb 뒤 끝"""
    yp = yb + pad; L = yf - yp; zc = zt - drop; P = [(yp, toe), (yp + L * .17, toe - 1.5, 10), (yp + L * .60, neck - (neck - toe) * .36, 20), (yf - 16, neck, 14), (yf, neck)]; bot = lambda d, w=0: [(p[0], p[1] + d) + tuple(p[2:]) for p in P]
    B = hull([(yp, S(hw - .6, zc, tc, tw, zb=toe - 30)), (yf, S(hw + .6, zt, tc, tw, zb=toe - 30))], mat, 0); trim(B, rp(bot(band) + [(yf, zt + 20), (yp, zt + 20)], 0, 5), r=0)
    K = prism(rp(bot(0) + [(p[0], p[1] + band - .5) + tuple(p[2:]) for p in reversed(P)], 0, 5), -hw + .6, hw - .6, low, 'x', ch=3.0); o = [B, K]
    if hole:
        ya, yb_ = yp + L * hk[0], yp + L * hk[1]; zl = lambda y: np.interp(y, [p[0] for p in P], [p[1] for p in P]); H = rp([(ya, zc - wall), (yb_ + L * .10, zc - wall + drop * .4), (yb_, max(zl(yb_) + band + 4, zc - wall - 16)), (ya + 8, zl(ya + 8) + band + 5), (ya, zl(ya) + band + 6)], 6, 5); [cut(q, prism(H, -60, 60, mat, 'x')) for q in o]
    o.append(prism(rp([(yb, zc - 12, 12), (yb + 3, toe + 8, 9), (yp - 3, toe - 2, 2), (yp - .4, toe - 2), (yp - .4, zc + 1.2), (yp - 5, zc + 1.2, 5)], 0, 5), -hw, hw, padm, 'x', ch=4.4)); return o
def ringr(y, zr, zs, mat='black', r=6.6, w=8, L=20, t=1.8, cat='ironr', bone=None, glowm='glow_trit'):
    """뒤 가늠쇠: 레일 받침 + 비스듬한 다리 + 가는 고리"""
    o = [prism(rp([(y - L * .5, zr - 1), (y - L * .5, zr + 3, 1), (y - L * .5 + 3, zr + 5, 2), (y + L * .5 - 3, zr + 5, 2), (y + L * .5, zr - 1)], .4, 3), -w - 1.6, w + 1.6, mat, 'x', ch=1.4)]
    if zs - r - zr > 5: a = prism(rp([(y - L * .46, zr + 3), (y - 4.4, zs - r + .4), (y + 4.4, zs - r + .4), (y + L * .46, zr + 3)], .6, 2), -w * .62, w * .62, mat, 'x', ch=1.0); cut(a, prism(rp([(-w * .62 + 2, zr + 7), (-w * .62 + 2, zs - r - 2.2), (w * .62 - 2, zs - r - 2.2), (w * .62 - 2, zr + 7)], 1, 2), y - 40, y + 40, 'dark', 'y')) if zs - r - zr > 14 else None; o.append(a)
    o.append(tubeh(y - 4.2, y + 4.2, r + t, r, mat, (0, zs), 'y', 36, .6)); [trit((q * (r + t * .5), y - 4.25, zs), .8, 'trit_r', mat=glowm, cat=cat, bone=bone) for q in (-1, 1)]; return o
def ringf(y, zr, zs, mat='black', r=7.4, w=5.8, L=32, t=1.4, cat='irons', bone=None, glowm='glow_trit', post=1.0):
    """앞 가늠쇠: 세모 탑 + 가는 보호 고리 + 끝에 빛점이 있는 기둥"""
    b = zs - r - t + .6; o = [prism(rp([(y - L * .5, zr - 1), (y - L * .5, zr + 2.4, 1), (y + L * .5, zr + 2.4, 1), (y + L * .5, zr - 1)], .4, 2), -w - 1.6, w + 1.6, mat, 'x', ch=1.2)]
    if b - zr > 3: a = prism(rp([(y - L * .5, zr + 1), (y - 4.6, b), (y + 4.6, b), (y + L * .5, zr + 1)], .6, 2), -w * .6, w * .6, mat, 'x', ch=1.0); cut(a, prism(rp([(y - L * .26, zr + 5), (y - 1.8, b - 6), (y + 1.8, b - 6), (y + L * .26, zr + 5)], 1, 2), -20, 20, 'dark', 'x')) if b - zr > 15 else None; o.append(a)
    o += [tubeh(y - 4.6, y + 4.6, r + t, r, mat, (0, zs), 'y', 36, .5), prism([(-post * 1.5, b), (-post, zs + .2), (post, zs + .2), (post * 1.5, b)], y - 3.0, y + 3.0, mat, 'y', ch=.2)]; trit((0, y - 3.06, zs - .9), .95, 'front_trit', mat=glowm, cat=cat, bone=bone); return o
def port(y0, y1, z0, z1, x0=8, r=3, side=1, sl=0):
    """탄피 나가는 구멍 자르개"""
    return prism(para(y0, y1, z0, z1, sl, r) if sl else rect(y0, z0, y1, z1, r), *sorted((side * x0, side * 45)), 'dark', 'x')
# ── 미래형 조준경 ────────────────────────────────────────
def hexp(w, h, zc, k=.60, r=2.0, n=3): return rp([(-w, zc), (-w * k, zc - h / 2), (w * k, zc - h / 2), (w, zc), (w * k, zc + h / 2), (-w * k, zc + h / 2)], r, n)
def holosight(y, zr, zs, mat='black', w=16, h=25, L=50, ly=None, glowm='glow_acc', cat='optic', bone='root', shell='cer', lean=9):
    """빛 투사 조준창: 육각 유리판이 양팔 사이에 떠 있고 위쪽은 테 없이 빛나는 모서리만. y 뒤끝, zs 유리 가운데"""
    ly = y + L * .72 if ly is None else ly; T = Matrix.Translation((0, ly, zs)) @ Matrix.Rotation(lean * D2R, 4, 'X') @ Matrix.Translation((0, 0, -zs)); G = hexp(w, h, zs); zb = zs - h / 2; o = []
    b = hull([(y, sec(w * .62, zr - 4, zr + 4.4, .8, 2.2, r=1)), (y + 8, sec(w * .84, zr - 4, zr + 6.6, .74, 3, r=1.2)), (y + L - 6, sec(w * .84, zr - 4, zr + 6.6, .74, 3, r=1.2)), (y + L, sec(w * .6, zr - 4, zr + 4, .8, 2.2, r=1))], mat, 0); o.append(b)
    o.append(prism(rp([(y + 3, zr + 5), (y + 9, zr + 9.4, 2), (y + 19, zr + 9.4, 2), (y + 24, zr + 5)], .5, 2), -5.4, 5.4, shell, 'x', ch=1.4)); glow(prism(rect(-2.6, zr + 6.4, 2.6, zr + 8.2, .7), y + 5.0, y + 5.5, 'x', 'y'), 'glow', glowm, cat=cat, bone=bone)
    for q in (-1, 1): o.append(xf(prism(rp(ccw([(q * a, c) for a, c in ((w * .60 - .2, zb + .3), (w * .62 + 1.2, zb - 2.2), (w + 2.0, zs - .5), (w + 2.0, zs + 3.6), (w - .3, zs + 1.2))]), .35, 2), -3.2, 3.2, mat, 'y', ch=.5), T))
    o.append(xf(prism(rect(-w * .62 - 1.0, zb - 2.2, w * .62 + 1.0, zb + .3, .3), -3.2, 3.2, mat, 'y', ch=.5), T))
    for q in (-1, 1): a = loft([[(q * (w * .60 + s * (w * .40 - .4)) + dx, (y + L * .26 + s * (ly - y - L * .26 - 4)) + dy, zr + 4 + s * (zs - zr - 2)) for dx, dy in ((-1.7, 0), (1.7, 0), (1.7, 11 - 4 * s), (-1.7, 11 - 4 * s))] for s in (0, .55, 1.0)], shell, 'arm'); o.append(a)
    g = mesh([(a, 0, c) for a, c in G], [tuple(range(len(G)))], 'x'); xf(g, T); glow(g, 'lens', 'glass', cat=cat, bone=bone)
    E = ccw(G); I = inset(E, .75); n = len(E); m = mesh([(a, -.35, c) for a, c in E] + [(a, -.35, c) for a, c in I], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'x'); xf(m, T); glow(m, 'glow', glowm, cat=cat, bone=bone)
    glow(prism(rect(y + 27, zr + .4, y + L - 9, zr + 2.0, .7), w * .835, w * .855, 'x', 'x'), 'glow', glowm, cat=cat, bone=bone); glow(prism(rect(y + 27, zr + .4, y + L - 9, zr + 2.0, .7), -w * .855, -w * .835, 'x', 'x'), 'glow', glowm, cat=cat, bone=bone)
    return o
def digiscope(y0, y1, z, R=20, zr=96, mat='black', shell='cer', legs=(8, 74), glowm='glow_acc', bone='root', cat='optic', k=1.0):
    """전자 조준경: 육각 감지기 몸통. 뒤는 둥근 접안렌즈 대신 육각 화면(조준선이 떠 있음), 앞은 큰 눈 + 작은 감지기"""
    H = lambda s, h=1.0, r=2.2, dz=0: rp([(-R * 1.16 * s, z + dz), (-R * .66 * s, z + dz - R * .92 * s * h), (R * .66 * s, z + dz - R * .92 * s * h), (R * 1.16 * s, z + dz), (R * .66 * s, z + dz + R * .92 * s * h), (-R * .66 * s, z + dz + R * .92 * s * h)], r, 3); L = y1 - y0
    b = hull([(y0, H(.95)), (y0 + 2, H(1.0)), (y0 + 20, H(1.0)), (y0 + L * .24, H(.80)), (y0 + L * .60, H(.80)), (y0 + L * .72, H(1.0)), (y1 - 3, H(1.0)), (y1, H(.93))], mat, 0)
    cut(b, prism(H(.86, r=1.6), y0 - 5, y0 + 5.4, 'dark', 'y'), lathe([(y1 - 20, R * .60), (y1 - 19.9, R * .72), (y1 + 4, R * .84)], 'dark', (0, z), 'y', 44)); o = [b]
    # 뒤 화면: 어두운 유리 + 떠 있는 조준선
    yy = y0 + 5.0; g = mesh([(a, yy, c) for a, c in H(.855, r=1.6)], [tuple(range(len(H(.855, r=1.6))))], 'x'); glow(g, 'lens', 'glass', cat=cat, bone=bone); G = lambda q: glow(q, 'glow', glowm, cat=cat, bone=bone); yg = yy - .35; f = lambda P: face(mesh([(a, yg, c) for a, c in P], [tuple(range(len(P)))], 'x'), (0, -1, 0)); E = ccw(H(.80, r=1.4)); I = inset(E, .7); n = len(E)
    G(face(mesh([(a, yg, c) for a, c in E] + [(a, yg, c) for a, c in I], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'x'), (0, -1, 0))); u = R * .05
    for q in (-1, 1): G(f([(q * R * .16, z - .35), (q * R * .56, z - .35), (q * R * .56, z + .35), (q * R * .16, z + .35)])); G(f([(q * R * .56, z - 2.2), (q * R * .60, z - 2.2), (q * R * .60, z + 2.2), (q * R * .56, z + 2.2)]))
    G(f([(-.35, z - R * .54), (.35, z - R * .54), (.35, z - R * .16), (-.35, z - R * .16)])); [G(f([(-w_, z - R * t - .3), (w_, z - R * t - .3), (w_, z - R * t + .3), (-w_, z - R * t + .3)])) for t, w_ in ((.28, 2.0), (.41, 1.4))]; G(f([(.7 * math.cos(a), z + .7 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]))
    # 앞 눈
    disc(y1 - 18.6, z, R * .705, name='lens_f', cat=cat, bone=bone); G(tubeh(y1 - 17.6, y1 - 16.4, R * .735, R * .665, 'x', (0, z), 'y', 44, .1)); G(tubeh(y1 - 18.4, y1 - 18.0, R * .30, R * .26, 'x', (0, z), 'y', 30, .05))
    # 위 껍질·감지기, 옆 빛줄기, 냉각 홈
    t = z + R * .92; a0, a1 = y0 + 14, y1 - 8; c = prism(rp([(a0, t - 5), (a0 + 7, t + 3.4, 3), (a0 + L * .30, t - 1.4, 8), (y0 + L * .62, t - 1.4, 8), (y0 + L * .74, t + 6.4, 4), (a1 - 5, t + 6.4, 3), (a1, t - 1), (a1, t - 5)], 0, 4), -R * .50, R * .50, shell, 'x', ch=2.2); o.append(c); cut(c, lathe([(a1 - 7, 3.0), (a1 + 4, 3.4)], 'dark', (-R * .20, t + 1.4), 'y', 18), lathe([(a1 - 7, 2.0), (a1 + 4, 2.4)], 'dark', (R * .22, t + 1.4), 'y', 16)); disc(a1 - 6.6, t + 1.4, 3.0, name='lens_f', x=-R * .20, cat=cat, bone=bone); glow(lathe([(a1 - 6.7, 1.9), (a1 - 6.6, .02)], 'x', (R * .22, t + 1.4), 'y', 12, caps=False), 'glow', 'glow_red', cat=cat, bone=bone)
    for q in (-1, 1): m_ = prism(rp([(y0 + L * .26, z - 3.2), (y0 + L * .58, z - 3.2), (y0 + L * .56, z + 3.2), (y0 + L * .28, z + 3.2)], 1.2, 3), *sorted((q * R * .80, q * R * 1.05)), shell, 'x', ch0=(1.2 if q < 0 else 0), ch=(1.2 if q > 0 else 0)); o.append(m_); G(prism(rect(y0 + L * .30, z - .8, y0 + L * .54, z + .8, .7), *sorted((q * R * 1.045, q * (R * 1.05 + .3))), 'x', 'x'))
    cut(b, *[prism(para(y0 + L * .77 + 5.4 * i, y0 + L * .77 + 5.4 * i + 2.2, z - R * .62, z - R * .16, 3, .9), *sorted((q * R * .80, q * R * 1.6)), 'dark', 'x') for i in range(3) for q in (-1, 1)])
    # 받침 다리
    ya, yb = legs; zb = z - R * .80 * .92 + 1.5; p = prism(rp([(ya - 12, zr - 1), (yb + 12, zr - 1), (yb + 4, zb), (ya - 4, zb)], 1.4, 3), -6.4, 6.4, 'gm', 'x', ch=1.6); cut(p, prism(rp([(ya + 9, zr + 5), (yb - 9, zr + 5), (yb - 11, zb - 3), (ya + 11, zb - 3)], 2, 3), -30, 30, 'dark', 'x')) if zb - zr > 9 else None; o.append(p)
    for y in legs: o.append(prism(rp([(y - 10, zr - 5), (y + 10, zr - 5), (y + 10, zr + 3), (y - 10, zr + 3)], 1.6, 2), -12, 12, 'gm', 'x', ch=1.4)); o.append(rod((-13, y, zr - 1), (13, y, zr - 1), 2.8, 'steel', 6, .4))
    return o
def drum(yc, zc, R, hw, mat='gm', shell='cer', n=7, glowm='glow_acc', name='cell', arc=(35, 145), ribs=6):
    """원통 탄창: 바깥 흰 테 + 오목한 가운데판과 살 + 위쪽에 남은 양을 알리는 부채꼴 창"""
    o = [lathe([(-hw, R * .90), (-hw + 2.6, R * .975), (-hw * .5, R), (hw * .5, R), (hw - 2.6, R * .975), (hw, R * .90)], mat, (yc, zc), 'x', 64)]; o += [lathe([(x - 2.4, R - .6), (x - 2.0, R + 1.0), (x + 2.0, R + 1.0), (x + 2.4, R - .6)], 'gm2', (yc, zc), 'x', 64) for x in (-hw * .30, hw * .30)]
    for q in (-1, 1):
        X = lambda v: q * (hw + v); d = lathe([(X(-4), R * .62), (X(-4), R * .90), (X(1.6), R * .90), (X(3.0), R * .865), (X(3.0), R * .655), (X(1.8), R * .62)], shell, (yc, zc), 'x', 64, caps=False); d2 = lathe([(X(1.8), R * .62), (X(-4), R * .62)], shell, (yc, zc), 'x', 64, caps=False); d = join([d, d2]); weld(d); C = []; a0, a1 = arc[0] * D2R, arc[1] * D2R; st = (a1 - a0) / n
        for i in range(n):
            u0, u1 = a0 + st * (i + .10), a0 + st * (i + .90); w = [(yc + R * r * math.cos(a), zc + R * r * math.sin(a)) for r, aa in ((.70, np.linspace(u0, u1, 5)), (.82, np.linspace(u1, u0, 5))) for a in aa]; C.append(prism(ccw(w), *sorted((X(.9), X(9))), 'dark', 'x')); glow(prism(inset(ccw(w), .5), *sorted((X(.85), X(1.5))), 'x', 'x'), name, glowm)
        cut(d, C); o.append(d)
        p = lathe([(X(-1.0), .02), (X(-1.0), R * .64), (X(-6), R * .64), (X(-6), .02)], 'gm2', (yc, zc), 'x', 56, caps=False); o.append(p)
        for i in range(ribs): a = 2 * math.pi * (i + .5) / ribs; o.append(prism([(yc + R * r * math.cos(a) + s_ * 2.0 * -math.sin(a), zc + R * r * math.sin(a) + s_ * 2.0 * math.cos(a)) for r, s_ in ((.22, -1), (.60, -1), (.60, 1), (.22, 1))], *sorted((X(-1.6), X(.8))), mat, 'x', ch=.5))
        o.append(lathe([(X(-1.5), .02), (X(-1.5), R * .26), (X(2.6), R * .26), (X(3.6), R * .235), (X(3.6), R * .12), (X(2.8), R * .10), (X(2.8), .02)], 'gm', (yc, zc), 'x', 40, caps=False)); glow(lathe([(X(2.85), R * .098), (X(3.2), R * .085), (X(3.2), .02)], 'x', (yc, zc), 'x', 24, caps=False), name, glowm)
    return o
def bolthandle(y, z, x0, x1, ang=17, mat='gm2', knob_=1.0, back=4):
    """오른쪽 수동 노리쇠 손잡이: 비스듬히 내려간 막대 + 둥근 손잡이"""
    dz = -(x1 - x0) * math.tan(ang * D2R); p1 = (x1 - 6, y - back, z + dz); d = Vector((x1 - x0, -back, dz)).normalized()
    return [prism(rp([(y - 7, z - 6), (y + 7, z - 6), (y + 7, z + 6), (y - 7, z + 6)], 2.4, 3), x0 - 14, x0 - 1, mat, 'x', ch=1), rod((x0 - 4, y, z), p1, 3.4, mat, 16, .6, 4.0), xf(lathe([(-10, 4.4), (-8.2, 7.4), (7.4, 7.4), (9.6, 5.0)], 'knurl', (0, 0), 'z', 26), Matrix.Translation(p1) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()), xf(lathe([(9.4, 4.6), (10.2, 4.2)], 'acc', (0, 0), 'z', 20), Matrix.Translation(p1) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())]
