# 게임 소품 묶음: 설치 폭탄 bomb(+불빛 bombL) · 수류탄 frag/smoke/flash (가운데 원점) · 방탄 조끼 vestA/vestB · 구급 상자 med · 신호등 sig(+켜진 등 sigl) · 탄피 casR/casS (10배로 만들어 게임에서 0.1배)
from base import *
from town import lx, blk
paint('olv', 'pt', '#55643f', '#4c5a38', r=.5, wear=('#9aa392', .5, .4, .5)); paint('nvy', 'ptc', '#31578c', '#2b4d7e'); paint('nvd', 'ptc', '#1d3557', '#182d4b'); paint('orj', 'pt', '#e8752a', '#df6c22'); paint('grc', 'pt', '#1fa968', '#1b9b5f'); paint('slv', 'pt', '#aab2ba', '#a2aab2', r=.34, m=.6); paint('webk', 'rub', '#23262b', '#1d2024', micro='weave', r=.85)
SPEC['ptd'] = {**SPEC['pt'], 'col': '#aeb3ba', 'c2': '#a7acb3', 'r': .42}
def rc(cx, cz, w, h, r=1, n=2): return rect(cx - w / 2, cz - h / 2, cx + w / 2, cz + h / 2, r, n)
def tiltS(a): c, s = math.cos(a * D2R), math.sin(a * D2R); return Side(((0, s, c), (-1, 0, 0), (0, -c, s))) # 앞으로 a 도 기운 윗면 (앞에 선 사람이 읽는 방향)
# ── 폭탄 ──
def bomb(): # 36 x 24 x 16cm + 불빛 기둥 자리 (9, 0). 앞 +y
    B = prism(rp([(-11.6, 1.6), (-10, 0), (10, 0), (11.6, 1.6), (11.6, 7.4), (9.4, 9.8), (-9.4, 9.8), (-11.6, 7.4)], .6, 2), -16.6, 16.6, 'cerk', 'x', ch=.4); cut(B, blk(-14.8, 1.8, -8.4, 8.4, 6.2, 20, 'dark', 1.4, 0)); add(B)
    for s in (1, -1): # 끝 보호대와 손잡이
        E = prism(rp([(-12, 2), (-10.2, -.2), (10.2, -.2), (12, 2), (12, 8), (9.8, 10.6), (-9.8, 10.6), (-12, 8)], .8, 3), *sorted((s * 15.4, s * 17.8)), 'rub', 'x', ch=.6); cut(E, prism(rect(-5.4, 2.4, 5.4, 7.4, 1.6, 3), *sorted((s * 16.6, s * 20)), 'dark', 'x')); add(E); add(rod((s * 17.4, -5.6, 5), (s * 17.4, 5.6, 5), .55, 'steel', 8, 0))
        for y in (-8.6, 8.6): fscrew(Side('R' if s > 0 else 'L'), y, 7.6, .8, 'hex')
    for y in (-4.3, 4.3): # 에너지 통 둘
        add(lathe([(-14.4, 0), (-14.4, 2.6), (-13.8, 3.2), (-11.6, 3.2), (-11.3, 2.7), (-11.3, 2.5), (-1.5, 2.5), (-1.5, 2.7), (-1.2, 3.2), (.8, 3.2), (1.4, 2.6), (1.4, 0)], 'steel', (y, 9.6), 'x', 24)); add(lathe([(-11.25, 2.52), (-11.2, 2.62), (-1.6, 2.62), (-1.55, 2.52)], 'glk', (y, 9.6), 'x', 24, caps=False))
        for x in (-10.1, -8.4, -4.2, -2.5): glow(lathe([(x - .5, 2.6), (x - .45, 2.78), (x + .45, 2.78), (x + .5, 2.6)], 'x', (y, 9.6), 'x', 24, caps=False), 'cell', 'glow_amber')
    add(prism(rp([(-8.4, 9.2), (-8.4, 11.6), (-6.6, 13.1), (6.6, 13.1), (8.4, 11.6), (8.4, 9.2)], .5, 2), -7.3, -5.3, 'gm', 'x', ch=.25)); fscrew('T', 0, -6.3, .6, 'hex') # 통을 눌러 잡는 띠
    add(prism(rp([(9.9, 8.6), (9.9, 11), (2.6, 15.2), (-9.8, 15.2), (-9.8, 8.6)], .7, 3), 3, 15.2, 'cer', 'x', ch=.5)) # 조작부
    S = tiltS(30); v0 = Vector((0, 6.2, 13.1)).dot(S.v); fplate(S, rc(-9.1, v0 + 1.35, 10, 2.7, .4), .25, .2, 'glk'); lit(S, '00:45', -9.1, v0 + 1.35, 1.7, 'glow_red', 'ShareTechMono', lift=.55); [fplate(S, rc(-9.1 + (i - 2.5) * 1.62, v0 - 1.05 - j * 1.35, 1.25, 1, .2), .3, .16, 'orj' if (i, j) == (5, 1) else 'polyg') for i in range(6) for j in range(2)]
    add(lx([(14.6, 3.4), (15.8, 3.4), (16.3, 2.9), (17.5, 2.9), (17.9, 2.5), (17.9, 0)], 'gm', (9, 0), 24)); [add(rod((9 + 2.95 * math.cos(q), 2.95 * math.sin(q), 15), (9 + 2.95 * math.cos(q), 2.95 * math.sin(q), 18.6), .28, 'steel', 6, .1)) for q in (.785, 2.356, 3.927, 5.498)]
    for y in (-4.3, 4.3): add(cable([(1.2, y, 9.6), (2.4, y, 9.9), (2.9, y * .92, 11), (3.4, y * .9, 11.6)], .45, 'rub', 8, 5))
    add(cable([(-13.4, -9, 9.4), (-9, -9.9, 10.4), (-1, -9.9, 10.6), (3.3, -9, 11.2)], .34, 'copper', 6, 6)); F = Side('F'); hazard(F, 1.6, 14.4, 2.6, 6.4, 7, 1.6); ftext(F, 'HX-9 CHARGE', -7.2, 4.4, 1.5, 'inkw', 'Orbitron'); K = Side('K'); fvent(K, -9, 4.4, 9, 4.4, 1.1); fgroove(K, rc(0, 4.4, 24, 4.6, .8), .24, .16, closed=True)
def bombL(): glow(lx([(0, 2.35), (1.6, 2.35), (2.6, 1.9), (3.1, 1.1), (3.25, 0)], 'x', (0, 0), 20), 'lamp', 'glow_red')
# ── 수류탄: 가운데 = 원점, 위 +z ──
def fuze(z, r, m='gm2'): add(lx([(z - .7, r), (z + .7, r), (z + 1, r * .86), (z + 2, r * .86), (z + 2.3, r * .7), (z + 3.1, r * .7), (z + 3.4, r * .52), (z + 3.4, 0)], m, (0, 0), 22))
def lever(P, w=1.6): add(sweep(P, rect(-w / 2, -.24, w / 2, .24, 0, 1), 'steel', 'lev', up=(1, 0, 0)))
def pin(z): add(rod((-2.8, 0, z), (1.9, 0, z), .22, 'galv', 8, .05)); add(torus((3.1, 0, z - 1), 1.35, .18, 'galv', 'y', 22, 6))
def frag():
    Z = [(-7.2, 2.4), (-6.7, 3.5), (-5.4, 5), (-3.2, 6.1), (-.8, 6.45), (1.6, 6.1), (3.6, 5.1), (4.9, 3.8), (5.5, 2.9)]; B = lx([(-7.2, 0), *Z, (5.5, 0)], 'olv', (0, 0), 50)
    cut(B, [torus((0, 0, z), r + .1, .42, 'dark', 'z', 50, 6) for z, r in ((-3.4, 6.02), (-.8, 6.45), (1.8, 6.03))]); cut(B, [sweep([(math.cos(q * 36 * D2R) * (r + .1), math.sin(q * 36 * D2R) * (r + .1), z) for z, r in ((-6.9, 3.1), *Z[1:7], (4.5, 4.3))], circ(0, 0, .4, 6), 'dark', up=(0, 0, 1)) for q in range(10)]); add(bevel(B, .13, 1, 35))
    add(lx([(-7.9, 0), (-7.9, 2.2), (-7.5, 2.6), (-7, 2.6)], 'gm', (0, 0), 24)); add(lx([(5.2, 3.1), (5.7, 3.1), (5.8, 2.9), (6.4, 2.9)], 'gm', (0, 0), 24, caps=False)); glow(lx([(5.72, 2.9), (5.75, 3.28), (6.2, 3.28), (6.25, 2.9)], 'x', (0, 0), 28, caps=False), 'ring', 'glow_amber'); fuze(6.8, 2.7); lever([(0, -1, 10.3), (0, 1.8, 10.4), (0, 3.6, 9.6), (0, 5.3, 7.2), (0, 6.9, 3), (0, 7.4, -.6), (0, 7.1, -3)]); pin(8.7)
def smoke():
    B = lx([(-8, 0), (-8, 4.2), (-7.5, 4.7), (-6.9, 4.7), (-6.6, 4.5), (5.4, 4.5), (5.7, 4.7), (6.4, 4.7), (6.9, 4.2), (6.9, 0)], 'cer', (0, 0), 40); cut(B, [lx([(5, .62), (9, .62)], 'dark', (3.25 * math.cos((q * 60 + 30) * D2R), 3.25 * math.sin((q * 60 + 30) * D2R)), 12) for q in range(6)]); add(bevel(B, .14, 1, 35))
    add(lx([(.6, 4.45), (.65, 4.64), (3.15, 4.64), (3.2, 4.45)], 'grc', (0, 0), 40, caps=False)); glow(lx([(3.7, 4.45), (3.75, 4.66), (4.25, 4.66), (4.3, 4.45)], 'x', (0, 0), 40, caps=False), 'ring', 'glow_trit'); [add(lx([(z, 4.45), (z + .1, 4.62), (z + .6, 4.62), (z + .7, 4.45)], 'gm', (0, 0), 40, caps=False)) for z in (-5.7, -4.3)]
    fuze(7.4, 2.3); lever([(0, -1, 10.9), (0, 1.8, 11), (0, 3.6, 10.3), (0, 5.1, 8.6), (0, 5.6, 5), (0, 5.6, -2.6), (0, 5.3, -4.4)]); pin(9.3); [ftext(Side(q), 'SMOKE', 0, -1.6, 1.2, 'ink', 'Orbitron') for q in 'RL']
def flash(): # 구멍 뚫린 몸통 안쪽이 빛남
    B = lx([(-7.4, 0), (-7.4, 3.6), (-6.9, 4.1), (6.1, 4.1), (6.6, 3.6), (6.6, 0)], 'slv', (0, 0), 48); C_ = []
    for i, z in enumerate((-3.5, 0, 3.5)): C_ += [rot(lathe([(2.4, .98), (6, .98)], 'dark', (0, z), 'y', 14), 'Z', q * 60 + 30 * (i % 2), (0, 0, 0)) for q in range(6)]
    cut(B, lx([(-5.2, 3.2), (5.2, 3.2)], 'dark', (0, 0), 24)); cut(B, C_); add(bevel(B, .15, 1, 35)); glow(lx([(-5, 2.4), (5, 2.4)], 'x', (0, 0), 20, caps=False), 'core', 'glow_white')
    for z in (-8, 6.2): add(prism(circ(0, 0, 4.8, 6, .5236), z, z + 1.5, 'gm2', 'z', ch=.35))
    fuze(7.7, 2.4); lever([(0, -1, 11.2), (0, 1.8, 11.3), (0, 3.4, 10.6), (0, 5, 8.6), (0, 5.4, 5), (0, 5.4, -2.6), (0, 5.1, -4.4)]); pin(9.6)
# ── 방탄 조끼: 46 x 20 x 63cm, 앞 +y ──
VF = [(18, 6), (20.5, 9), (21, 34), (17.5, 42), (14.6, 50), (14, 57), (15, 64), (7.6, 65.5), (6.6, 58), (3.4, 53.4), (0, 52.4)]; VK = VF[:6] + [(15, 64), (7.6, 65.5), (6, 62.5), (3, 61), (0, 60.6)]
def bend(o, s=1): # 앞뒤 판을 몸 둘레로 휨
    for v in o.data.vertices: x = v.co.x; v.co.y -= s * (.0105 * x * x) + s * .0009 * max(0, v.co.z - 46) ** 2
    o.data.update(); return o
def wrap(o, s=1): # 세로로 잘게 나눈 다음 휨
    b = bmesh.new(); b.from_mesh(o.data)
    for x in np.arange(-18, 19, 4.5): bmesh.ops.bisect_plane(b, geom=[*b.verts, *b.edges, *b.faces], plane_co=(x, 0, 0), plane_no=(1, 0, 0))
    b.to_mesh(o.data); b.free(); return bend(o, s)
def vpan(P, y0, y1, m, ch=.7, r=1.6, s=1): # 앞(s=1)·뒤(-1) 판
    Q = rp([*[(x, z) for x, z in P], *[(-x, z) for x, z in P[::-1] if x > 1e-6]], r, 3); return wrap(prism(Q, *sorted((s * y0, s * y1)), m, 'y', ch=ch if s > 0 else 0, ch0=0 if s > 0 else ch), s)
def shrinkp(P, d): Q = inset([*[(x, z) for x, z in P], *[(-x, z) for x, z in P[::-1] if x > 1e-6]], d); return [q for q in Q if q[0] >= -1e-6]
def vest(heavy):
    base, pl = ('nvd', 'cer2') if heavy else ('nvy', 'webk'); add(vpan(VF, 5.4, 8.6, base)); add(vpan(VK, 5.4, 8.4, base, s=-1)); [add(vpan([(x * .93, z + (.8 if z < 20 else -.6)) for x, z in P], 3.8, 5.8, 'webk', s=s)) for P, s in ((VF, 1), (VK, -1))]
    for s in (1, -1): # 어깨끈과 옆띠
        add(sweep(catmull([(s * 11, 4.4, 62), (s * 11, 3.4, 65.6), (s * 11, 0, 67.4), (s * 11, -3.4, 66), (s * 11, -4.6, 62)], 5), rect(-1.1, -3.5, 1.1, 3.5, .6, 2), base, up=(s, 0, 0))); add(sweep(catmull([(s * 11, 5.6, 60.6), (s * 11, 4.6, 66.4), (s * 11, 0, 68.7), (s * 11, -4.6, 66.8), (s * 11, -5.8, 60.6)], 5), rect(-.4, -1.9, .4, 1.9, .2, 2), 'webk', up=(s, 0, 0)))
        for z0, z1 in ((9, 19), (22, 32)): add(sweep(catmull([(s * 17.6, 4.4, (z0 + z1) / 2), (s * 20.6, 3, (z0 + z1) / 2), (s * 21.8, 0, (z0 + z1) / 2), (s * 20.6, -3, (z0 + z1) / 2), (s * 17.6, -4.4, (z0 + z1) / 2)], 5), rect(-.7, -(z1 - z0) / 2, .7, (z1 - z0) / 2, .4, 2), base)); [add(blk(*sorted((s * 21.6, s * 23)), -1.8, 1.8, (z0 + z1) / 2 - 1.6, (z0 + z1) / 2 + 1.6, 'poly', .5, .3))]
    F, K = Side('F'), Side('K')
    if heavy: # 겹판 갑옷
        for s in (1, -1): add(wrap(prism(rp([(s * .7, 38), (s * 16.4, 38), (s * 14.2, 47), (s * 9, 51.4), (s * 4, 50.4), (s * .7, 49.4)][::s], 1.2, 3), 8, 11, 'cer', 'y', ch=.8)))
        for i, (z0, z1, w) in enumerate(((28.4, 36.8, 16.6), (18.8, 27.2, 16), (9.2, 17.6, 15))): o = prism(rp([(-w, z0 + 2), (-w + 2, z0), (w - 2, z0), (w, z0 + 2), (w + .6, z1), (-w - .6, z1)], .9, 2), 8, 10.6 - i * .3, 'cer' if i % 2 else 'cer2', 'y', ch=.7); add(wrap(o))
        for s in (1, -1): add(xf(prism(rp([(-5.4, -4.4), (5.4, -4.4), (6.2, 0), (4.4, 4.6), (-4.4, 4.6), (-6.2, 0)], 1.2, 3), 0, 1.8, 'cer2', 'z', ch=.7), Matrix.Translation((s * 14, 0, 66.6)) @ rot4('y', s * 26)))
        add(sweep([(8.8 * math.sin(a), -6.6 * math.cos(a) - .4, 66.6 - 5.6 * ((1 - math.cos(a)) / 2) ** 1.4) for a in np.linspace(-2.45, 2.45, 19)], rect(-.6, -2.3, .6, 2.3, .4, 2), 'cer2')) # 목 가리개
        F = Side('F'); glow(wrap(prism(rp([(-.45, 39), (.45, 39), (.45, 48.6), (-.45, 48.6)], .2, 2), 8.8, 9.6, 'x', 'y')), 'core', 'glow_acc'); [glowline(F, [(s * 5, 40), (s * 12.6, 40), (s * 11.4, 44.6)], .5, 'ln', d=.3) for s in (1, -1)]; fserr(F, -9, 9, 11.4, 15.6, 9, d=.3); [fscrew(F, s * x, z, .7, 'hex') for s in (1, -1) for x, z in ((14.4, 34.6), (13.6, 25), (12.4, 11.6))]
        add(vpan(shrinkp([(18, 14), (18.6, 34), (15, 44), (13, 54), (0, 55)], 0), 7.8, 9.8, 'cer2', s=-1)); K = Side('K'); fgroove(K, [(-13, 20), (13, 20)], .5, .3); fgroove(K, [(-14, 34), (14, 34)], .5, .3); ftext(K, 'SQUAD', 0, 44, 4, 'inkw', 'Orbitron')
    else: # 천 조끼: 가운데 판 + 주머니 셋 + 벨트 줄
        add(wrap(prism(rp([(-11, 34), (11, 34), (12.6, 37), (10.4, 47), (6.4, 50.4), (-6.4, 50.4), (-10.4, 47), (-12.6, 37)], 1.4, 3), 8.2, 9.8, 'nvd', 'y', ch=.6)))
        for x in (-10.4, 0, 10.4): add(wrap(prism(rect(x - 4.7, 9.4, x + 4.7, 24.6, 1, 3), 8, 12.4, 'nvd', 'y', ch=.9))); add(wrap(prism(rp([(x - 5, 20.4), (x + 5, 20.4), (x + 5, 25.6), (x - 5, 25.6)], .9, 3), 8.4, 13.2, 'nvy', 'y', ch=.6))); add(bend(blk(x - .9, x + .9, 12.6, 13.7, 20.6, 23.6, 'poly', .3, .2)))
        F = Side('F'); [fflat(F, rect(-13.4, z, 13.4, z + 1.7, .2, 2), 'webk', .1, step=2.4) for z in (27.4, 30.6)]; fflat(F, rect(-6, 38.6, 6, 42.8, .5, 2), 'cer2', .15); ftext(F, 'SQUAD', 0, 40.7, 2, 'ink', 'Orbitron'); glowline(F, [(-6, 45.6), (6, 45.6)], .6, 'ln', d=.3)
        K = Side('K'); [fflat(K, rect(-13.4, z, 13.4, z + 1.7, .2, 2), 'webk', .1, step=2.4) for z in (12, 18, 24, 30)]; add(blk(-5, 5, -10.2, -8, 54.4, 56.4, 'webk', .5, .3))
def vestA(): vest(False)
def vestB(): vest(True)
def med(): # 42 x 30 x 26cm. 앞 +y
    B = blk(-20, 20, -14, 14, .8, 22.6, 'cer', 3.4, 1.4, 4); cut(B, *[prism(rect(-12.6, 5.6, 12.6, 14.4, 1.6, 3), a, b, 'cer', 'y') for a, b in ((13.2, 16),)]); add(B); add(blk(-20.6, 20.6, -14.6, 14.6, 15.2, 17, 'gm', 3.6, .4, 4))
    for sx in (1, -1):
        for sy in (1, -1): add(blk(*sorted((sx * 15.4, sx * 21)), *sorted((sy * 9.6, sy * 15)), 0, 6, 'rub', 2.6, .8, 3)); add(blk(*sorted((sx * 15.6, sx * 20.8)), *sorted((sy * 9.8, sy * 14.8)), 18.4, 23, 'rub', 2.6, .8, 3))
        add(blk(*sorted((sx * 7, sx * 11.6)), 13.4, 16, 12.8, 19.6, 'gm2', .6, .4)); add(blk(*sorted((sx * 7.8, sx * 10.8)), 15.4, 16.8, 13.6, 16.4, 'grc', .4, .3))
    add(blk(-8.6, -5.6, -1.6, 1.6, 21.6, 24, 'gm', .6, .4)); add(blk(5.6, 8.6, -1.6, 1.6, 21.6, 24, 'gm', .6, .4)); add(sweep([(-7.1, 0, 23), (-7.1, 0, 25.4), (-6, 0, 26.4), (6, 0, 26.4), (7.1, 0, 25.4), (7.1, 0, 23)], circ(0, 0, .85, 10), 'rub', up=(0, 1, 0)))
    c = [(-1.7, -5), (1.7, -5), (1.7, -1.7), (5, -1.7), (5, 1.7), (1.7, 1.7), (1.7, 5), (-1.7, 5), (-1.7, 1.7), (-5, 1.7), (-5, -1.7), (-1.7, -1.7)]
    for sx in (1, -1): add(prism([(x * .62 + sx * 14, y * .62) for x, y in c], 22.3, 23.1, 'grc', 'z', ch=.2)) # 뚜껑 위 십자
    add(prism([(x * .78, z * .78 + 9.8) for x, z in c], 12.9, 14, 'grc', 'y', ch=.2)); glow(prism([(x * .5, z * .5 + 9.8) for x, z in c], 13.8, 14.25, 'x', 'y'), 'cross', 'glow_trit'); F = Side('F'); ftext(F, 'MEDIC', 8.8, 8.4, 1.7, 'ink', 'Orbitron'); ftext(F, 'KIT 04', -8.8, 8.4, 1.7, 'ink', 'Orbitron'); [fgroove(Side(s), [(-9, z), (9, z)], .5, .3) for s in 'RL' for z in (6, 8, 10)]
# ── 신호등 5.2m (팔이 +x 로 나감, 등은 앞뒤 +-y) ──
def sig(): # 네거리 건물 모서리 벽에서 나온 팔 (벽면 = x 30, 등 가운데 = (190, 508))
    add(blk(24, 36, -17, 17, 484, 532, 'gm', 3, 1.4)); add(blk(35, 40, -10, 10, 494, 522, 'cerk', 2.4, 1)); [fscrew(Side(((1, 0, 0), (0, 1, 0), (0, 0, 1)), flat=36), y, z, 1.6, 'hex') for y in (-13, 13) for z in (489, 527)]
    add(sweep([(30, 0, 508), (100, 0, 510), (212, 0, 508)], stadium(-3, 0, 3, 0, 3.6, 5), 'cerk', sc=[1.3, 1.05, .85])); add(rod((37, 0, 497), (96, 0, 508), 2.2, 'cerk', 8, 0)); add(rod((190, 0, 508), (190, 0, 572), 2.4, 'gm', 8, .6)); add(blk(180, 200, -5, 5, 564, 576, 'gm', 2.4, 1))
    def head(x, z, s): # 등 셋 (위 빨강 · 노랑 · 초록). 켜진 등은 sigl 을 따로 얹음
        add(blk(x - 17, x + 17, *sorted((s * 1, s * 15)), z - 52, z + 52, 'cerk', 5, 2.4, 4)); add(blk(x - 24, x + 24, -1.4, 1.4, z - 59, z + 59, 'gm', 7, .6, 4)) if s > 0 else None
        for dz in (32, 0, -32):
            V = lathe([(14, 13.4), (31, 13.8), (31, 13), (15, 12.4)], 'gm', (x, z + dz), 'y', 26, caps=False); L_ = lathe([(14.6, 12.4), (15.6, 11), (16.6, 7), (17, 0)], 'glk', (x, z + dz), 'y', 24); b = bmesh.new(); b.from_mesh(V.data); bmesh.ops.bisect_plane(b, geom=[*b.verts, *b.edges, *b.faces], plane_co=(0, 14.5, z + dz - 9), plane_no=(0, -.42, -1), clear_outer=True); b.to_mesh(V.data); b.free()
            for o in (V, L_):
                if s < 0: xf(o, Matrix.Diagonal((1, -1, 1, 1))); o.data.flip_normals()
                add(o)
    [head(190, 508, s) for s in (1, -1)]
def sigl(): # 켜진 등 (앞뒤 한 쌍, 색은 게임에서 입힘)
    for s in (1, -1): o = lathe([(15, 12), (16.2, 11), (17.4, 7), (17.9, 0)], 'x', (0, 0), 'y', 24); (xf(o, Matrix.Diagonal((1, -1, 1, 1))), o.data.flip_normals()) if s < 0 else None; glow(o, 'lens', 'glow_sig')
# ── 탄피 (10배) ──
def casR(): add(lx([(-17, 0), (-17, 5.6), (-16.6, 6), (-15.6, 6), (-15.2, 5), (-14.2, 5), (-13.4, 5.9), (6, 5.5), (10, 3.7), (17, 3.6), (17, 3), (15, 2.9), (15, 0)], 'brass', (0, 0), 16)); add(lx([(-17.3, 2.2), (-17, 2.3)], 'copper', (0, 0), 12))
def casS(): add(lx([(-30, 0), (-30, 11), (-29, 11.4), (-28, 11.4), (-27.6, 10.2), (-14, 10.2), (-13.8, 10), (-13.8, 9.7)], 'brass', (0, 0), 18)); add(lx([(-14, 9.9), (26, 9.9), (29, 8.6), (29, 6.6), (24, 6), (24, 0)], 'orj', (0, 0), 18))
NOFLOOR.update(('bombL', 'sigl', 'frag', 'smoke', 'flash', 'casR', 'casS'))
if __name__ == '__main__': run('gear', dict(bomb=bomb, bombL=bombL, frag=frag, smoke=smoke, flash=flash, vestA=vestA, vestB=vestB, med=med, sig=sig, sigl=sigl, casR=casR, casS=casS), acc='#38c8ff', dens=dict(bomb=2.1, frag=2.7, smoke=2.7, flash=2.7, sig=.27, sigl=.3, casR=.8, casS=.7), ex={'err': {'bombL': 0.05, 'sigl': 0.15, 'frag': 0.25, 'smoke': 0.22, 'flash': 0.25, 'bomb': 0.35, 'med': 0.5, 'vestA': 0.6, 'vestB': 0.6}})
