# 부착물 19종 → out/parts_{col,orm,nrm}.png + parts_mesh.glb. 좌표: x 오른쪽 · y 앞 · z 위 (mm), 원점 = 장착점
# python3 parts.py <출력 폴더> [fast|full]
from tech import *
import bake, prev
ACC = '#34d399'; OFF = {}
def P(pid): return Part('p_' + pid, 'body')
B = lambda pid: dict(bone='p_' + pid, cat='body')
def ring8(y0, y1, w0, h0, w1, h1, zc, mat, wall=2.0, ch=.7, k=.6):
    """앞뒤가 뚫린 육각 관 (테 두께 wall). (w0,h0) 뒤 → (w1,h1) 앞"""
    H = lambda w, h, r: hexp(w, h, zc, k, r, 3); o = loft([[(a, y, c) for a, c in H(w, h, 3.0)] for y, w, h in ((y0, w0 - ch, h0 - ch * 2), (y0 + ch, w0, h0), (y1 - ch, w1, h1), (y1, w1 - ch, h1 - ch * 2))], mat, 'hex')
    cut(o, loft([[(a, y, c) for a, c in H(w - wall * 1.16, h - wall * 2, 2.2)] for y, w, h in ((y0 - 2, w0, h0), (y1 + 2, w1, h1))], 'dark', 'hexi')); return o
def hexpane(y, w, h, zc, pid, name='lens', k=.6, r=2.0, edge=True, d=-.35):
    G = hexp(w, h, zc, k, r); g = mesh([(a, y, c) for a, c in G], [tuple(range(len(G)))], 'x'); glow(g, name, 'glass', **B(pid))
    if edge: E = ccw(G); I = inset(E, .7); n = len(E); glow(mesh([(a, y + d, c) for a, c in E] + [(a, y + d, c) for a, c in I], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'x'), 'glow', 'glow_acc', **B(pid))
def clamp_base(y0, y1, hw=10.4, h=6, mat='gm'):
    """레일을 무는 받침 + 옆 죔쇠"""
    ym = (y0 + y1) / 2; return [hull([(y0, sec(hw * .9, -4, h - 1, .82, 2.4, r=1)), (y0 + 3, sec(hw, -4, h, .8, 3, r=1.2)), (y1 - 3, sec(hw, -4, h, .8, 3, r=1.2)), (y1, sec(hw * .9, -4, h - 1, .82, 2.4, r=1))], mat, 0), prism(rp([(ym - 7, -3.4), (ym + 7, -3.4), (ym + 7, 3.4), (ym - 7, 3.4)], 1.4, 3), hw - 1, hw + 3.4, 'gm2', 'x', ch=1.0), rod((hw + 3, ym, 0), (hw + 4.6, ym, 0), 2.6, 'steel', 6, .4)]
def model():
    # ── 총구 장치 ──
    with P('sup'): add(supcan(1, 152, 0, 17.2, bands=(.17, .91), n=8)); add(lathe([(-7, 9.4), (-6, 11), (0, 12.6), (1.4, 14)], 'gm2', (0, 0), seg=36)); add(lathe([(3.4, 17.4), (4.4, 17.9), (18, 17.9), (19, 17.4)], 'knurl', (0, 0), seg=56))
    with P('sup_p'): add(supcan(1, 112, 0, 13.2, bands=(.17, .90), n=6)); add(lathe([(-5, 7.6), (-4, 8.8), (0, 10), (1.4, 11)], 'gm2', (0, 0), seg=32)); add(lathe([(3, 13.2), (3.8, 13.6), (13, 13.6), (13.8, 13.2)], 'knurl', (0, 0), seg=44))
    with P('comp'):
        o = hull([(-1, sec(10.4, -10.4, 10.4, .5, 5, .5, 5, 1.6)), (2, sec(12.6, -12.4, 12.4, .5, 6.4, .5, 6.4, 1.6)), (54, sec(12.6, -12.4, 12.4, .5, 6.4, .5, 6.4, 1.6)), (58, sec(11, -11, 11, .5, 5.4, .5, 5.4, 1.6))], 'gm', 0); cut(o, lathe([(14, 5.2), (55, 5.2), (59, 7.6)], 'dark', (0, 0), 'y', 28), *[prism(rect(-6.4, 20 + 11.4 * i, 6.4, 27 + 11.4 * i, 2.4), 2, 30, 'dark', 'z') for i in range(3)], *[prism(rp([(8, 1.4), (44, 1.4), (50, 5.6), (50, 8.2), (8, 8.2)], 1, 2), *sorted((q * 11.9, q * 20)), 'dark', 'x') for q in (-1, 1)]); add(o); add(lathe([(-5, 9.6), (-4.2, 10.8), (0, 10.8), (.4, 10)], 'gm2', (0, 0), seg=34))
        for q in (-1, 1): add(prism(rp([(9, 2.4), (43.6, 2.4), (48.8, 6), (48.8, 7.4), (9, 7.4)], .8, 2), *sorted((q * 11, q * 12.5)), 'cer', 'x')); glow(prism(rect(8, -1.0, 40, .4, .6), *sorted((q * 12.45, q * 12.8)), 'x', 'x'), 'glow', 'glow_acc', **B('comp'))
        glow(lathe([(14.1, 5.15), (14.2, .02)], 'x', (0, 0), 'y', 24, caps=False), 'core', 'glow_acc', **B('comp'))
    with P('brake'):
        add(boxbrake(0, 64, 0, 5.4, 14.2, 13.6, 3, slant=5, k=.54)); add(lathe([(-5, 9.6), (-4.2, 11), (.6, 11), (1, 10)], 'gm2', (0, 0), seg=34)); add(prism([(-6.4, 12.4), (-7.6, 14.4), (-5.8, 16.2), (5.8, 16.2), (7.6, 14.4), (6.4, 12.4)], 8, 56, 'cer', 'y', ch=1.4))
    with P('comp_p'):
        o = hull([(-2, sl(11.4, 14.8)), (0, sl(12, 16)), (26, sl(12, 16)), (30, sl(10.6, 13.6, zb=-8.6))], 'gm', 0); cut(o, lathe([(3, 6.4), (27, 6.4), (31, 7.8)], 'dark', (0, 0), 'y', 28), prism(rect(-6, 4.6, 6, 12, 2.2), 3, 30, 'dark', 'z'), prism(rect(-6, 15.6, 6, 23, 2.2), 3, 30, 'dark', 'z')); add(o)
        for q in (-1, 1): glow(prism(rect(2, 1.8, 24, 3.2, .6), *sorted((q * 11.95, q * 12.3)), 'x', 'x'), 'glow', 'glow_acc', **B('comp_p'))
    with P('brake_p'):
        o = hull([(-2, sl(11.8, 13)), (0, sl(12.5, 14)), (28, sl(12.5, 14)), (32, sl(11, 12, zb=-8.6))], 'gm', 0); cut(o, lathe([(3, 6.4), (29, 6.4), (33, 7.8)], 'dark', (0, 0), 'y', 28), *[prism(para(5.4 + 11.4 * i, 13 + 11.4 * i, -5, 7.6, 3, 1.8), -30, 30, 'dark', 'x') for i in range(2)]); add(o); add(prism([(-5.4, 12.6), (-6.2, 14), (-4.8, 15.4), (4.8, 15.4), (6.2, 14), (5.4, 12.6)], 2, 27, 'cer', 'y', ch=1.0)); glow(lathe([(3.1, 6.35), (3.2, .02)], 'x', (0, 0), 'y', 24, caps=False), 'core', 'glow_acc', **B('brake_p'))
    # ── 총열 (연장관·고리) ──
    with P('bar_ext'): add(fluted(0, 100, 10, 0, 6, mat='steel', end=9))
    with P('bar_ring'): add(lathe([(0, 9.6), (0, 11.6), (.8, 12.5), (3.0, 12.5), (3.4, 11.7), (5.4, 11.7), (5.8, 12.5), (7.6, 12.5), (8.4, 11.6), (8.4, 9.6)], 'gm', (0, 0), seg=44)); glow(lathe([(3.45, 11.75), (3.7, 12.15), (5.1, 12.15), (5.35, 11.75)], 'x', (0, 0), 'y', 44, caps=False), 'glow', 'glow_acc', **B('bar_ring'))
    # ── 조준경 ── 도트: 육각 관 속에 뜬 유리 / 홀로: 양팔 사이 큰 유리 / 3배: 전자 조준경
    with P('dot'):
        z = 22.5; add(clamp_base(-21, 21)); add(ring8(-17, 17, 15.2, 27, 15.2, 27, z, 'black', 2.2)); c = ring8(-9, 13, 16.4, 28.8, 16.4, 28.8, z, 'cer', 2.4, ch=1.4); cut(c, prism(rect(-30, 0, 30, z - 4), -30, 30, 'cer', 'y')); add(c); add(prism(rp([(-14, 4), (14, 4), (10, 11.5), (-10, 11.5)], 1.4, 3), -7.6, 7.6, 'gm', 'x', ch=1.4)); hexpane(12, 12.6, 22.4, z, 'dot', edge=False); hexpane(-13, 12.7, 22.6, z, 'dot', 'lens_r', d=-.2)
        for q in (-1, 1): glow(prism(rect(-6, z - .7, 9, z + .7, .6), *sorted((q * 16.35, q * 16.75)), 'x', 'x'), 'glow', 'glow_acc', **B('dot'))
        glow(prism(rect(-2.4, 7.2, 2.4, 8.8, .7), -14.3, -13.9, 'x', 'y'), 'glow', 'glow_acc', **B('dot'))
    with P('dot_p'):
        add(hull([(-12, sec(10.6, -1, 4.6, .8, 2, r=1)), (-10, sec(12, -1, 6, .8, 2.6, r=1)), (10, sec(12, -1, 6, .8, 2.6, r=1)), (12, sec(10.6, -1, 4.6, .8, 2, r=1))], 'black', 0)); z = 12.4; add(ring8(3.6, 8.4, 10.6, 15.4, 10.6, 15.4, z, 'black', 1.4, .5, k=.66)); add(prism(rp([(-9, 5), (-5.6, 8.4, 1.4), (-1, 8.4, 1), (3, 5)], .4, 2), -4.4, 4.4, 'cer', 'x', ch=1.0)); hexpane(6, 9.2, 13, z, 'dot_p', k=.66, r=1.4)
        glow(prism(rect(-2, 6.0, 2, 7.2, .5), -8.0, -7.7, 'x', 'y'), 'glow', 'glow_acc', **B('dot_p')); [glow(prism(rect(-6, 1.6, 6, 2.8, .5), *sorted((q * 11.95, q * 12.3)), 'x', 'x'), 'glow', 'glow_acc', **B('dot_p')) for q in (-1, 1)]
    with P('holo'): add(holosight(-27, 0, 23.4, w=17, h=27, L=51, ly=17, bone='p_holo', cat='body')); add(prism(rp([(-7, -3.4), (7, -3.4), (7, 3.4), (-7, 3.4)], 1.4, 3), 12.6, 17, 'gm2', 'x', ch=1.0), rod((16.6, 0, 0), (18.2, 0, 0), 2.6, 'steel', 6, .4))
    with P('x3'): add(digiscope(-62, 54, 31, 17.4, 0, legs=(-26, 24), bone='p_x3', cat='body')); add(rod((15, -4, 31), (21.4, -4, 31), 6.4, 'knurl', 24, .8), rod((21, -4, 31), (21.8, -4, 31), 4.6, 'gm2', 24, .4))
    # ── 개머리판 ──
    with P('lstk'):
        L = [(-172, -86), (-172, 8)]; add(prism(rp([(-14, -6), (2, -10), (2, 18), (-14, 14)], 2, 3), -11.4, 11.4, 'gm2', 'x', ch=1.8)); a = hull([(-172, sec(9.8, -7, 14, .7, 4, .7, 4, 2)), (-12, sec(10.6, -7, 14, .7, 4, .7, 4, 2))], 'cer', 0); cut(a, *[prism(para(-150 + 27 * i, -132 + 27 * i, .2, 6.4, 4, 1.6), -30, 30, 'dark', 'x') for i in range(5)]); add(a)
        add(prism(rp([(-10, -8), (-20, -8), (-163, -78, 6), (-172, -78), (-172, -86, 2), (-158, -86, 8), (-10, -17)], 0, 4), -6.4, 6.4, 'steel', 'x', ch=1.6)); add(prism(rp([(-172, -88), (-164, -88), (-164, 12), (-172, 16)], 2, 3), -10.4, 10.4, 'gm', 'x', ch=1.6)); add(prism(rp([(-183, -78, 8), (-183, 10, 8), (-176, 19, 4), (-171, 19), (-171, -89), (-177, -89, 4)], 0, 5), -12.6, 12.6, 'rub', 'x', ch=3.4))
        for q in (-1, 1): glow(prism(rect(-150, 9.2, -34, 10.6, .6), *sorted((q * 10.3, q * 10.75)), 'x', 'x'), 'glow', 'glow_acc', **B('lstk'))
    with P('hstk'):
        add(buttstock(-6, -196, 24, -20, -94, 17.0, drop=6, hk=(.20, .46), wall=20, band=20)); add(prism(rp([(-12, -18), (2, -14), (2, 20), (-12, 23)], 2, 3), -15.4, 15.4, 'gm2', 'x', ch=1.8)); c = hull([(-168, sec(12.4, 12, 32, .6, 8, .7, 4, 2)), (-162, sec(14.2, 11, 35.6, .6, 9, .7, 4, 2)), (-62, sec(14.2, 12, 35.6, .6, 9, .7, 4, 2)), (-52, sec(12.4, 13, 31, .6, 8, .7, 4, 2))], 'gm2', 0); add(c); [add(rod((-17.6, y, 11), (17.6, y, 11), 3.0, 'steel', 6, .5)) for y in (-144, -80)]
        for q in (-1, 1): add(prism(rp([(-172, -84), (-154, -84, 4), (-132, -66, 8), (-132, -58, 4), (-172, -58)], 3, 4), *sorted((q * 14, q * 18.6)), 'gm2', 'x', ch0=(2 if q < 0 else 0), ch=(2 if q > 0 else 0))); glow(prism(rect(-166, -64, -140, -62.4, .7), *sorted((q * 18.5, q * 18.9)), 'x', 'x'), 'glow', 'glow_acc', **B('hstk'))
    # ── 손잡이 ──
    with P('vgrip'): add(clamp_base(-18, 18, 11.6, 1.5)); add(vgrip(0, -86, -3, hw=13, d=30, n=9))
    with P('agrip'):
        add(clamp_base(-30, 30, 11.4, 1.5)); g = prism(rp([(-36, -2), (30, -2), (29, -9, 4), (4, -20, 26), (-20, -35, 9), (-31, -36, 7), (-37, -26, 7)], 0, 6), -12.0, 12.0, 'grip', 'x', ch=4.2); add(g); glow(prism(rect(-28, -7.4, 18, -6.0, .6), -12.3, -11.95, 'x', 'x'), 'glow', 'glow_acc', **B('agrip')); glow(prism(rect(-28, -7.4, 18, -6.0, .6), 11.95, 12.3, 'x', 'x'), 'glow', 'glow_acc', **B('agrip'))
    # ── 빠른 탄창 고리 ──
    with P('fast'):
        add(prism(rp([(-20, -5), (20, -5), (20, 0), (-20, 0)], 1.8, 3), -13, 13, 'gm', 'x', ch=1.6)); l = prism(rp([(-14, -4), (14, -4), (10, -24, 5), (-10, -24, 5)], 0, 5), -4.2, 4.2, 'gm2', 'x', ch=1.6); cut(l, prism(rp([(-8.6, -6.6), (8.6, -6.6), (5.8, -18.6, 3), (-5.8, -18.6, 3)], 1.4, 4), -20, 20, 'gm2', 'x')); add(l)
        for q in (-1, 1): glow(prism(rect(-9, -22.0, 9, -20.6, .6), *sorted((q * 4.15, q * 4.5)), 'x', 'x'), 'glow', 'glow_acc', **B('fast'))
    # ── 레이저 ──
    with P('las'):
        b = hull([(-23, oct_x(12, 1, 10, 9)), (-20, oct_x(12, 1, 12, 10.6)), (20, oct_x(12, 1, 12, 10.6)), (24.5, oct_x(12, 1, 10, 9))], 'gm', 0); cut(b, lathe([(18, 5.4), (25, 5.8)], 'dark', (15, 3), 'y', 26), lathe([(20, 2.4), (25, 2.6)], 'dark', (7, -4.4), 'y', 18)); add(b); add(prism(rp([(-9, 9.4), (-14, 9.4), (-10, 13, 1), (14, 13, 1), (18, 9.4)], .5, 2), 6, 18, 'cer', 'x', ch=1.4)); glow(lathe([(19, 5.3), (19.1, .02)], 'x', (15, 3), 'y', 26, caps=False), 'lens', 'glass', **B('las')); glow(prism(rect(-16, 2.4, 6, 3.8, .6), 23.9, 24.3, 'x', 'x'), 'glow', 'glow_acc', **B('las')); add(prism(rp([(-12, -5), (12, -5), (12, 5), (-12, 5)], 1.5, 3), -3, 3, 'gm2', 'x', ch=.8))
    with P('las_p'):
        b = prism(rp([(-24, -3), (-24, -15, 5), (-18, -19, 3), (13, -19, 3), (19, -14, 3), (19, 0), (-20, 0)], 1.4, 4), -11.6, 11.6, 'gm', 'x', ch=2.6); cut(b, lathe([(12, 5.0), (20, 5.4)], 'dark', (0, -11), 'y', 24)); add(b); add(clamp_base(-14, 12, 9.6, 1.0)[0]); glow(lathe([(13, 4.9), (13.1, .02)], 'x', (0, -11), 'y', 24, caps=False), 'lens', 'glass', **B('las_p')); [glow(prism(rect(-16, -9.4, 6, -8.0, .6), *sorted((q * 11.55, q * 11.95)), 'x', 'x'), 'glow', 'glow_acc', **B('las_p')) for q in (-1, 1)]
def sl(hw, zt, tc=6, tw=.62, zb=-10): return sec(hw, zb, zt, tw, tc, r=1.6)
def oct_x(cx, cz, hw, hh, k=.62): return [(cx + a, cz + c) for a, c in rp([(-hw, -hh * k), (-hw * k, -hh), (hw * k, -hh), (hw, -hh * k), (hw, hh * k), (hw * k, hh), (-hw * k, hh), (-hw, hh * k)], 1.2, 2)]
def detail():
    for sd_ in ('L', 'R'):
        s = lambda pid: Side(sd_, ('p_' + pid, 'body')); q = s('sup'); ftext(q, 'PHASE  DAMPER', 84, 0, 4.2, 'inkw', 'ChakraPetch', sp=1.3); ftext(s('sup_p'), 'PHASE', 60, 0, 3.6, 'inkw', 'ChakraPetch', sp=1.4)
        q = s('hstk'); fscrew(q, -176, 6, 1.8, 'hex', 'gm'); fgroove(q, [(-176, -6), (-110, 8), (-24, 11)], .9, .45, r=5); q = s('vgrip'); [fgroove(q, [(-9, z), (9, z + 3)], 1.6, .5) for z in (-68, -56, -44, -32, -20)]; q = s('agrip'); [fgroove(q, [(-26 + 9 * i, -31 + 5.4 * i), (-20 + 9 * i, -13 + 1.2 * i)], 1.6, .5) for i in range(4)]
        q = s('las'); fscrew(q, -17, -5, 1.4, 'hex', 'gm2') if sd_ == 'R' else None; q = s('las_p'); fscrew(q, -17, -5, 1.4, 'hex', 'gm2'); fscrew(q, 13, -4, 1.4, 'hex', 'gm2'); q = s('fast'); fgroove(q, [(-15, -2.5), (15, -2.5)], .8, .4)
def spread():
    """굽는 동안 서로 그림자를 드리우지 않게 멀리 떼어 놓음 (조립할 때 되돌림)"""
    ids = sorted({b for b, c in GROUPS})
    for i, b in enumerate(ids): OFF[b] = (120.0 * (i % 5) - 240, 420.0 * (i // 5) - 600, 0.0)
    for D in (GROUPS, FLOATS):
        for (b, c), L in D.items(): [move(o, *OFF[b]) for o in L]
    for b, c, n, o, m in GLOWS: move(o, *OFF[b])
if __name__ == '__main__':
    reset(); accent(ACC); model(); detail(); out = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else ''
    from PIL import Image, ImageDraw
    ids = ['sup', 'sup_p', 'comp', 'brake', 'comp_p', 'brake_p', 'bar_ext', 'bar_ring', 'dot', 'dot_p', 'holo', 'x3', 'lstk', 'hstk', 'vgrip', 'agrip', 'fast', 'las', 'las_p']; S = Image.new('RGB', (1920, 4 * 330))
    if mode != 'full':
        for i, p in enumerate(ids):
            G = prev.gather(['p_' + p]); T = G[0].reshape(-1, 3); a, b = T.min(0), T.max(0); c = (a + b) / 2; r = np.linalg.norm(b - a) / 2; back = p in ('dot', 'dot_p', 'holo', 'x3'); d = np.array((-.62, -.72, .42) if back else (-.80, .42, .40)); d /= np.linalg.norm(d); im = prev.render(tuple(c + d * r * 6.2), tuple(c), 21, 384, 330, ss=2, G=G); S.paste(im if isinstance(im, Image.Image) else Image.fromarray(np.uint8(np.clip(im, 0, 1) * 255)), (i % 5 * 384, i // 5 * 330)); ImageDraw.Draw(S).text((i % 5 * 384 + 6, i // 5 * 330 + 4), f'{p}  {np.round(a, 1).tolist()} {np.round(b, 1).tolist()}', fill=(255, 255, 0))
        S.save(f'{out}/parts_p.jpg', quality=88)
    if mode: spread(); bake.process('parts', out, 1024 if mode == 'fast' else 2048, ACC, fast=mode == 'fast', info={'off': OFF})
