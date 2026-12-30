# 스킨 모양의 바탕: 총 종류마다 어떤 부품을 어디에 만드는지. 스킨마다 다른 모양은 themes_*.py 에서 이 함수들을 갈아 끼움
from forms import *
import grips
import forms
def leaf(p, q, w, mat='t', up=(1, 0, 0), bend=(0, 0, 0), t=.34, sc=(.4, .95, 1, .66, .06)):
    """잎·깃·털 한 장: p 뿌리 → q 끝, bend 가운데가 휘는 쪽"""
    p, q = Vector(p), Vector(q); m = (p + q) / 2 + Vector(bend); return sweep([tuple(p), tuple(p.lerp(m, .6)), tuple(m), tuple(m.lerp(q, .55)), tuple(q)], [(-1, 0), (-.5, t * .47), (0, t), (.5, t * .47), (1, 0), (0, -t * .6)], mat, 'leaf', up=up, sc=[w * k for k in sc])
def vine(P, r0, r1=None, mat='f', seg=8, n=6, prof=None):
    """굵기가 변하는 줄기"""
    Q = catmull(P, n); R = r0 if hasattr(r0, '__len__') else [r0, r1 if r1 is not None else r0]; return sweep(Q, prof or circ(0, 0, 1, seg), mat, 'vine', sc=list(np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(R)), R)))
def outl(role, y0, y1, zb, zt):
    """총이 돌아가려면 꼭 필요한 옆 윤곽 (손·탄창·약실 자리)"""
    return {'frame': [(y0, zt), (y0, zb + 14, 4), (-14, zb + 6, 8), (2, zb, 4), (y1 - 18, zb, 4), (y1, zb + 8, 5), (y1, zt)], 'back': [(y0, 38, 5), (y0 + 1, 50, 6), (-6, 56, 10), (24, 62, 14), (50, 76, 10), (y1, 79), (y1, zb, 4), (-10, zb, 8)],
            'rframe': [(y0, 38, 5), (y0, 54, 6), (-20, 68, 8), (-6, 80, 4), (4, zt - 1, 3), (y1, zt), (y1, zb), (0, zb), (-18, zb, 8)], 'well': [(y0, zt), (y0 + 1, zb + 2, 4), (y1 - 10, zb, 4), (y1, zb + 20, 8), (y1, zt)]}.get(role, [(y0, zb), (y0, zt), (y1, zt), (y1, zb)])
def oval(zc, w, h, e=2.6, n=24, x=0): return [(x + a * w, zc + b * h) for a, b in sup(e, n)]
def foil(y, z, c, t, ang=0, n=9):
    """날개 단면 (앞이 +y)"""
    U = np.linspace(0, 1, n); f = lambda u: 2.6 * t * (math.sqrt(u) * .6 - .25 * u - .35 * u * u); P = [(-c * u, f(u)) for u in U] + [(-c * u, -f(u) * .5) for u in U[-2:0:-1]]; k, q = math.cos(ang * D2R), math.sin(ang * D2R); return [(y + a * k - b * q, z + a * q + b * k) for a, b in P]
HOLE = [(52, 34), (51, 16, 4), (56, 7.5, 4), (89, 7.5, 5), (95, 14, 4), (95, 34)]       # 검지가 들어가는 구멍
class Theme:
    shape = [(math.cos(i * math.pi / 12), math.sin(i * math.pi / 12)) for i in range(24)]  # 가늠쇠·조준창 모양 (-1..1)
    gripm = 'r'; G = None
    # ── 스킨이 바꾸는 것 (기본값) ──
    def body(s, g, role, y0, y1, zb, zt, hw): return hull([(y0, sec(hw * .9, zb, zt - 2)), (y0 + 12, sec(hw, zb, zt)), (y1 - 12, sec(hw, zb, zt)), (y1, sec(hw * .92, zb, zt - 2))], 'a', 1)
    def receiver(s, g): y0, y1, zb, zt, hw = g.rc; return s.body(g, 'rc', *g.rc)
    def fore(s, g): return s.body(g, 'fg', *g.fg)
    def crest(s, g): pass
    def barrel(s, g, y0, y1, r, z, x=0): return cyl(y0, y1, z, r, 's', 28, x)
    def muzzle(s, g, y0, y1, r, z, sup=False, x=0): return cyl(y0, y1, z, r, 'f', 32, x)
    def stock(s, g): y0, y1, zb, zt, hw, zn = g.stk; return slab([(y1, zt), (y0, zt), (y0, zb), (y0 + 40, zb), (y1, zn)], hw, 'a', 2)
    def magbody(s, g, m, t0, t1): return m.seg(t0, t1, .6, .8, 'a', 1.2)
    def drum(s, g, yc, zc, R, hw): return lathe([(-hw, R * .9), (-hw + 4, R), (hw - 4, R), (hw, R * .9)], 'a', (yc, zc), 'x', 48)
    def pommel(s, g, z): return slab([(-16, z), (26.4, z), (24, z - 9), (-13.6, z - 9)], 15.2, 'f', 2.4)
    def guardo(s): return [(42, 34), (43, 13, 5), (51, 1, 6), (92, -1.6, 7), (103, 7, 6), (103, 34)]
    def knife(s, g): pass
    def cylinder(s, g): return None
    railm = 'f'; guardm = 'f'; palmm = 'f'; vgm = 'f'
    # ── 공통 부품 ──
    def podshape(s, w, h): return rect(-w, -h, w, h, 2.5)
    def after(s, g): pass
    def guard(s, g, hw=5.4): return slab(s.guardo(), hw, s.guardm, 1.5, 0, holes=[HOLE])
    def grip(s, g, z1=31, tail=True, z0=-66, **k):
        o = grips.make(s, g, z1, z0, k.get('hw', 14.8), leaf)
        if o: return o + ([slab([(-26, 31), (-22, 20), (-8, 16), (4, 26), (4, 34)], 12.5, 'f', 3, 4)] if tail else [])
        return list(pgrip(z0=z0, z1=z1, mat=s.gripm, cap='f', waves=.4, **k)) + ([slab([(-26, 31), (-22, 20), (-8, 16), (4, 26), (4, 34)], 12.5, 'f', 3, 4)] if tail else [])
    def rail(s, y0, y1, z): return smartrail(y0, y1, z, 9.2, s.railm, z - 9)
    def palm(s, g): # 왼손이 닿는 자리: 원래 앞덮개와 같은 굵기
        y0, y1, zb, zt, hw = g.fg; a, b = max(y0 + 2, g.hand - 48), min(y1 - 2, g.hand + 54); k = 4; o = hull([(a, sec(hw - 1.6, zb + 1.5, zb + 29, .9, 3, .55, 11)), (a + 5, sec(hw, zb, zb + 31, .9, 3, .58, 11)), (b - 5, sec(hw, zb, zb + 31, .9, 3, .58, 11)), (b, sec(hw - 1.6, zb + 1.5, zb + 29, .9, 3, .55, 11))], s.palmm, .8)
        return [o] + s.palmdeco(g, a + 8, b - 8, zb, hw)
    def palmdeco(s, g, a, b, zb, hw): n = 7; return [q for i in range(n) for q in mir(box(hw - 1, hw + .5, a + (b - a) * (i + .2) / n, a + (b - a) * (i + .72) / n, zb + 14, zb + 27, 'r', ch=.5))]
    def vgrip(s, g): y, z0, z1, hw, d = g.vg; R = [[(x, y + yy, z) for x, yy in rp([(-w, -dd / 2), (w, -dd / 2), (w, dd / 2), (-w, dd / 2)], min(w, dd / 2) * .8, 4)] for z, w, dd in ((z0 + 4, hw * .96, d * .96), (z0 + 14, hw, d), ((z0 + z1) / 2, hw * .93, d * .93), (z1 - 12, hw, d), (z1 + 6, hw + 1, d + 3))]; return [loft(R, s.gripm, 'vg')] + list(flat([s.vend(g, y, z0 + 4, hw, d)]))
    def vend(s, g, y, z, hw, d): return prism(rp([(-hw - .4, y - d / 2 - .4), (hw + .4, y - d / 2 - .4), (hw + .4, y + d / 2 + .4), (-hw - .4, y + d / 2 + .4)], hw * .7, 4), z - 7, z + 1, 'f', 'z', ch=1.4, ch0=2.4)
    def shp(s, x, z, w, h): return [(x + a * w, z + b * h) for a, b in s.shape]
    def leg(s, y, zr, zt, w, L): return prism(rp([(y - L / 2, zr - 2), (y - 4, zt), (y + 4, zt), (y + L / 2, zr - 2)], .5, 2), -w, w, 'f', 'x', ch=1.0)
    def sight_r(s, y, zr, zs, k=1.0):
        r = 6.8; o = [slab([(y - 10, zr - 2), (y - 10, zr + 2.5), (y + 10, zr + 2.5), (y + 10, zr - 2)], 9, 'f', 1.2, .8), frame2(s.shp(0, zs, r, r), 1.35, y - 3.4, y + 3.4, 't', .5)]
        if zs - r - zr > 4: a = s.leg(y, zr, zs - r - .6, 3.4, 16); zs - r - zr > 12 and cut(a, slab([(y - 3.2, zr + 4.5), (y - 1.4, zs - r - 4), (y + 1.4, zs - r - 4), (y + 3.2, zr + 4.5)], 20, 'k', 0, .4)); o.append(a)
        return o + [ball((q * (r + .7), y - 3.5, zs), .8, 'g', 8) for q in (-1, 1)]
    def sight_f(s, y, zr, zs, k=1.0):
        r = 7.8; b = zs - r; o = [slab([(y - 14, zr - 2), (y - 14, zr + 2.2), (y + 14, zr + 2.2), (y + 14, zr - 2)], 7, 'f', 1.2, .8), frame2(s.shp(0, zs, r, r), 1.5, y - 4.4, y + 4.4, 't', .5), prism([(-1.7, b), (-1.0, zs + .1), (1.0, zs + .1), (1.7, b)], y - 3, y + 3, 'f', 'y', ch=.2), ball((0, y - 3, zs - .9), 1.0, 'g', 10)]
        if b - zr > 3: o.append(s.leg(y, zr, b, 3.6, 28))
        return o
    def psight_r(s, y, zr, zs): b = slab([(y - 9, zr - 1.5), (y - 6, zr + .6), (y - 3.4, zs + 1.3), (y - 1.4, zs + 2.2), (y + 2, zs + 2.2), (y + 13, zr - 1.5)], 6.7, 'f', .9, .7); cut(b, box(-4.5, 4.5, y - 20, y + 20, zr + 1.2, zs + 9, 'f')); return [b] + [ball((q * 5.6, y - 3.1, zs), .85, 'g', 8) for q in (-1, 1)]
    def psight_f(s, y, zf, zs): return [slab([(y - 6, zf - 1.5), (y - 3.2, zs + 1.1), (y - 1.6, zs + 1.7), (y + .8, zs + 1.7), (y + 10, zf - 1.5)], 1.5, 'f', .4, .6), ball((0, y - 3.6, zs), .95, 'g', 8)]
    def holo(s, y, z, w, h, zr):
        P = s.shp(0, z, w, h); zb = z - h; o = [frame2(P, 2.4, y - 5, y + 5, 't', .8), slab([(y - 34, zr - 3), (y - 34, zr + 3, 2), (y - 26, zr + 7, 3), (y + 8, zr + 7, 3), (y + 16, zr - 3)], 10.4, 'f', 1.8, 0), slab([(y - 20, zr + 4), (y - 6, zb + 1.5), (y + 6, zb + 1.5), (y + 10, zr + 4)], 6.4, 'a', 1.4, .8)]
        return o + lineL([(y - 28, zr + 2.4), (y + 8, zr + 2.4)], 10.5, 1.3) + [ball((q * (w + 1), y - 5, z), 1.1, 'g', 8) for q in (-1, 1)]
    def scope(s, g, y0, y1, z, R, posts, zr):
        L = y1 - y0; o = [lathe([(y0, R * .8), (y0 + 3, R * .9), (y0 + 22, R * .9), (y0 + L * .24, R * .62), (y0 + L * .62, R * .62), (y0 + L * .74, R), (y1 - 4, R), (y1, R * .92), (y1, R * .8), (y1 - 12, R * .74)], 'a', (0, z), 'y', 36), lensd(y1 - 11, z, R * .74, 1), lensd(y0 - .1, z, R * .7, -1)]
        for q in posts: o += [ring(q - 7, q + 7, z, R * .6, R * .62 + 3, 't'), s.leg(q, zr, z - R * .6, 6, 26)]
        return o + s.scopedeco(g, y0, y1, z, R)
    def scopedeco(s, g, y0, y1, z, R): return []
    def handle(s, g): y0, y1, zb, zt = g.handle; return slab([(y0, zb - 6), (y0 + 12, zt, 6), (y1 - 14, zt, 6), (y1, zb - 6), (y1 - 16, zb - 6), (y1 - 24, zt - 8, 4), (y0 + 24, zt - 8, 4), (y0 + 16, zb - 6)], 6.4, 'f', 2, 0)
    def bipod(s, g): return bipod(*g.bipod[:3], g.bipod[3])
    def bore(s, y, z, r, x=0): return [lathe([(y - 10, r - 1), (y - 10, r + 1.8), (y - .6, r + 1.8), (y, r + 1.2), (y, r), (y - 9, r - 1)], 's', (x, z), 'y', 28, caps=False), lathe([(y - 8, r), (y - 8.1, .02)], 'k', (x, z), 'y', 24, caps=False)]
    # ── 조립 ──
    def putgrip(s, g, nopom, *a, **k):
        with Part('root', 'grip'): add(s.grip(g, *a, **k)); nopom or add(s.pommel(g, -66))
    def build(s, g, out): s.G = g; s.out = out; getattr(s, 'b_' + g.kind)(g, out)
    def magof(s, g):
        m = getattr(importlib.import_module(g.id), 'MAG', None)
        if m and not hasattr(m, 'p0'): # 탄창 밑으로 나온 장식까지 곧게 이어지게
            m.p0 = m.p; m.p = lambda t, n=0: m.p0(t, n) if t <= m.L else (m.p0(m.L, n)[0] + (t - m.L) * math.sin(m.a1), m.p0(m.L, n)[1] - (t - m.L) * math.cos(m.a1))
        return m
    def putmag(s, g, m):
        with Part('mag', 'body'):
            t = 24 if g.well else 100
            if g.well: add(m.seg(0, t + 2, 0, 0, 'f', .8)); add(s.magbody(g, m, t, m.L)); y, z = m.p(1, 2); add(*slug((0, y - 9, z + 2.4), (0, 1, .04), 3.8, 26))
            else: # 손잡이 안에 드는 탄창: 아래로 나온 만큼만
                add(m.seg(4, min(m.L, 101), 0, 0, 'f', .8)); m.L > 104 and add(s.magbody(g, m, 101, m.L)); add(s.pommel(g, -66.2) if m.L < 104 else [])
    def b_long(s, g, out):
        putmovers(g.id, out, ('cyl',)); m = s.magof(g); y0, y1, zb, zt, hw = g.rc; r = g.rail
        with Part('root', 'body'):
            add(s.receiver(g)); add(s.guard(g)); s.putgrip(g, g.gripmag)
            if g.cover:
                with Part('cover', 'body'): add(s.body(g, 'cover', *g.cover)); add(s.rail(g.opt - 48, g.opt + 52, r))
            else: add(s.rail(max(y0 + 6, g.opt - 50), min((g.fg or g.rc)[1] - 6, g.opt + 54), r))
            if g.well: add(s.well(g, m))
            if g.fg: add(s.fore(g)); g.hand and add(s.palm(g))
            if g.vg: add(s.vgrip(g))
            if g.tube: a, b, q, z = g.tube; add(s.tube(g, a, b, q, z))
            if g.handle: add(s.handle(g))
        if g.pump:
            with Part('pump', 'body'): add(s.pumpf(g))
        if g.bipod:
            with Part('bipod', 'body'): add(s.bipod(g))
        if g.bar:
            with Part('root', 'barrel'): add(s.barrel(g, g.bar[0] - 6, g.bar[1], g.bar[2], g.Z)); g.id == 'hammer' and add(s.bore(574, g.Z, 7.6))
        if g.muz:
            a, b, q, c = g.muz
            with Part('root', c): add(s.muzzle(g, a, b, q, g.Z, c == 'sup')); add(s.bore(b, g.Z, min(q * .55, 6.4)))
        with Part('root', 'stock'): add(s.stock(g))
        if g.iron:
            a, b, z = g.iron; zf = {'hammer': 80, 'storm': 90, 'hail': 108, 'wasp': 90}.get(g.id, (g.fg or g.rc)[3])
            with Part('cover' if g.cover else 'root', 'ironr'): add(s.sight_r(a, r, z)); g.high and add(s.riser(g, a, r, z))
            with Part('root', 'irons'): add(s.sight_f(b, zf, z))
        if g.holo:
            with Part('root', 'optic'): add(s.holo(*g.holo, r))
        if g.scope:
            with Part('root', 'optic'): add(s.scope(g, *g.scope, r))
        if g.drum:
            with Part('mag', 'body'): yc, zc, R, h = g.drum; add(s.drum(g, yc, zc, R, h)); add(slab([(yc - 17, zc + R * .6), (yc - 15, zb + 8), (yc + 15, zb + 8), (yc + 17, zc + R * .6)], h * .7, 'f', 2))
        elif g.belt:
            with Part('mag', 'body'): add(s.beltbox(g, *g.belt))
        elif m: s.putmag(g, m)
        with Part('root', 'body'): s.crest(g)
        if m and g.well: d = m.d / 2 + 1.8; a = math.tan(m.a0) * 14; yc = m.p(0)[0]; carve((-m.hw - 1.5, yc - d - max(0, -a), -60), (m.hw + 1.5, yc + d + max(0, a), 50), keys=BODY)
    def riser(s, g, y, zr, zs): return []
    def tube(s, g, a, b, r, z): return cyl(a, b, z, r, 's', 28)
    def pumpf(s, g): y0, y1, zb, zt, hw = g.pump; return s.palm(Slot(fg=(y0, y1, zb, zt, hw), hand=(y0 + y1) / 2 - 3)) + list(flat([s.body(g, 'pump', y0, y1, zb + 12, zt, hw)]))
    def beltbox(s, g, y0, y1, zb, zt, hw): return s.body(g, 'box', y0, y1, zb, zt, hw)
    def well(s, g, m): y0, y1, zb = g.well; return s.body(g, 'well', y0, y1, zb, 42, 16.4)
    def b_pistol(s, g, out):
        putmovers(g.id, out, ('cyl',)); m = s.magof(g); y0, y1, zb, zt, hw = g.sl; z = g.Z
        with Part('slide', 'body'): add(s.slide(g)); add(box(-8.6, 8.6, 32, 92, 52, zt - 2, 's', ch=1.6)); g.id == 'whisper' or add(s.bore(y1 + 1.8, z, 5))
        with Part('root', 'body'): add(s.frame(g)); add(s.guard(g)); s.putgrip(g, 1, 32, False); add(box(-9, 9, -30, y1 - 6, 45, 48.4, 'f'))
        a, b, c = g.sights
        with Part('slide', 'ironr'): add(s.psight_r(a, zt, c))
        with Part('slide', 'irons'): add(s.psight_f(b, zt, c))
        if g.muz:
            a, b, q, c = g.muz
            with Part('root' if c == 'sup' else 'slide', c): add(s.muzzle(g, a, b, q, z, c == 'sup')); add(s.bore(b, z, 5))
        else:
            with Part('slide', 'muz'): add(s.pmuz(g, y1, z))
        s.putmag(g, m)
        with Part('root', 'body'): s.crest(g)
    def slide(s, g): return s.body(g, 'slide', *g.sl)
    def frame(s, g): return s.body(g, 'frame', -37, g.fr, 29, 47, 13)
    def pmuz(s, g, y, z): return []
    def b_revolver(s, g, out):
        putmovers(g.id, out, ()); z = g.Z; a, b, r = g.bar
        with Part('root', 'body'):
            F = list(flat([s.body(g, 'rframe', -30, 98, 30, 86.6, 13.4)])); add(F); carve((-60, 15.2, 38.8), (60, 83.6, 81.4), keys=BODY); carve((-4.4, -60, 69), (4.4, 0, 100), keys=BODY); add(s.shroud(g, a + 2, b - 2, 33, 86.6, 12.8, z)); add(s.guard(g)); s.putgrip(g, 0, 33, False, hw=15.6); add(smartrail(16, 92, 88.4, 6.6, 'f', 84, slots=False)); s.crest(g)
        with Part('root', 'barrel'): add(cyl(a, b - 1, z, r, 's')); add(s.bore(b, z, 6))
        with Part('root', 'muz'): add(s.pmuz(g, b, z))
        with Part('root', 'ironr'): add(s.psight_r(-1, 84.6, 90.6))
        with Part('root', 'irons'): add(s.psight_f(217, 84.6, 90.6))
    def shroud(s, g, y0, y1, zb, zt, hw, z): return s.body(g, 'shroud', y0, y1, zb, zt, hw)
    def b_punk(s, g, out):
        putmovers(g.id, out, ()); z = g.Z; X = g.X0
        with Part('barrels', 'body'):
            for q in (-1, 1): add(cyl(84, 249, z, 8.5, 's', 28, q * X)); add(s.bore(250, z, 6.6, q * X))
            add(s.twin(g, z, X)); add(slab([(79, 30, 3), (92, 28), (92, 40), (79, 40)], 6.8, 'f', 1.2))
        with Part('barrels', 'muz'): add(s.pmuz(g, 250, z))
        with Part('root', 'body'):
            add(s.body(g, 'back', -33, 82.4, 29, 79, 15.4)); carve((-60, -80, 55), (60, 22, 200), keys=BODY, mk=lambda: prism([(-90, 53), (-30, 55), (10, 58), (30, 65), (52, 76), (60, 80.5), (60, 200), (-90, 200)], -60, 60, 'k', 'x')); add(s.guard(g)); s.putgrip(g, 0, 32, False); s.crest(g)
        with Part('root', 'ironr'): add(s.psight_r(77, 77.6, 83.4))
        with Part('barrels', 'irons'): add(s.psight_f(234, 77.4, 83.4))
    def twin(s, g, z, X): return s.body(g, 'twin', 104, 236, 32, 77.4, 20.4)
    def b_knife(s, g, out):
        with Part('root', 'body'): s.putgrip(g, 1, 30, False, hw=13.8, z0=-70); add(s.knife(g)); s.crest(g)
def register(*c):
    for q in c: forms.THEMES[q.__name__] = q
import themes_a
for n_ in ('themes_b', 'themes_c', 'themes_d'):
    try: importlib.import_module(n_)
    except ModuleNotFoundError as e:
        if e.name != n_: raise
