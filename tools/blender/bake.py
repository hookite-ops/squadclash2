# SQUAD CLASH 2 — Blender 재질(노드) · 펼치기 · 굽기 · 내보내기
# 재질은 모두 Blender 노드: 3D 좌표 노이즈 + 굽은 음영(AO)·모서리(EDGE) 지도로 마모·때·거칠기를 만든다. 게임에는 구운 텍스처 3장(색·음영/거칠기/금속·노멀)만 나간다.
from kit import *
import kit

UTIL = {'img': None}
GRAIN = {'k': 1.0, 'bevel': 0.75, 'edge': 1.2, 'ao': 24.0}  # 물체 크기에 따른 무늬 크기·모서리 둥글기 (mm)

def lin(h):
    if not isinstance(h, str): return tuple(h) if len(h) == 4 else (*h, 1)
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1.0,)

class NT:
    """노드 짧게 쓰기"""
    def __init__(s, m):
        m.use_nodes = True; s.m = m; s.t = m.node_tree; s.t.nodes.clear(); s.x = 0
    def n(s, ty, **p):
        o = s.t.nodes.new(ty); s.x += 30; o.location = (s.x, 0)
        for k, v in p.items(): setattr(o, k, v)
        return o
    def set(s, sock, v):
        if v is None: return
        if hasattr(v, 'is_output') or isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        else:
            try: sock.default_value = v
            except Exception: sock.default_value = tuple(v)[:len(sock.default_value)]
    def ma(s, op, a, b=None, c=None, clamp=False):
        o = s.n('ShaderNodeMath', operation=op, use_clamp=clamp); s.set(o.inputs[0], a); s.set(o.inputs[1], b)
        if c is not None: s.set(o.inputs[2], c)
        return o.outputs[0]
    def add(s, a, b): return s.ma('ADD', a, b)
    def sub(s, a, b): return s.ma('SUBTRACT', a, b)
    def mul(s, a, b): return s.ma('MULTIPLY', a, b)
    def mx(s, a, b): return s.ma('MAXIMUM', a, b)
    def mn(s, a, b): return s.ma('MINIMUM', a, b)
    def step(s, x, a, b, y0=0.0, y1=1.0, smooth=True):
        o = s.n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'); s.set(o.inputs[0], x); o.inputs[1].default_value = a; o.inputs[2].default_value = b; o.inputs[3].default_value = y0; o.inputs[4].default_value = y1; return o.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        o = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode); s.set(o.inputs[0], f); s.set(o.inputs[6], a); s.set(o.inputs[7], b); return o.outputs[2]
    def mixf(s, f, a, b):
        o = s.n('ShaderNodeMix', data_type='FLOAT'); s.set(o.inputs[0], f); s.set(o.inputs[2], a); s.set(o.inputs[3], b); return o.outputs[0]
    def scalec(s, c, k): # 색 × 값
        o = s.n('ShaderNodeVectorMath', operation='SCALE'); s.set(o.inputs[0], c); s.set(o.inputs[3], k); return o.outputs[0]
    def vec(s, v, m): o = s.n('ShaderNodeVectorMath', operation='MULTIPLY'); s.set(o.inputs[0], v); o.inputs[1].default_value = m; return o.outputs[0]
    def rotv(s, v, e): o = s.n('ShaderNodeVectorRotate', rotation_type='EULER_XYZ'); s.set(o.inputs[0], v); o.inputs[4].default_value = [a * D2R for a in e]; return o.outputs[0]
    def noise(s, v, sc, det=3, ro=.55, dist=0): o = s.n('ShaderNodeTexNoise'); s.set(o.inputs['Vector'], v); o.inputs['Scale'].default_value = sc; o.inputs['Detail'].default_value = det; o.inputs['Roughness'].default_value = ro; o.inputs['Distortion'].default_value = dist; return o.outputs[0]
    def vor(s, v, sc, feat='F1', out='Distance', rnd=1.0): o = s.n('ShaderNodeTexVoronoi', feature=feat); s.set(o.inputs['Vector'], v); o.inputs['Scale'].default_value = sc; o.inputs['Randomness'].default_value = rnd; return o.outputs[out]
    def sep(s, v): o = s.n('ShaderNodeSeparateXYZ'); s.set(o.inputs[0], v); return o.outputs

# ── 재질 표 ─────────────────────────────────────────────
# col 색 · c2 큰 얼룩 색 · r 거칠기 · m 금속 · wear 모서리에 드러나는 (색, 거칠기, 금속, 양) · micro 표면 질감 · grime 틈새 때
CLEAN = 0.32  # 0 새것 · 1 낡음
SPEC = {
    'cer':   dict(col='#c0c4cb', c2='#b9bec6', r=.36, m=0, wear=('#8b9097', .4, .3, .5), micro='satin', grime=('#6d6f73', .5), rub=1.02),   # 흰 세라믹
    'cer2':  dict(col='#878d97', c2='#81878f', r=.38, m=0, wear=('#6b7078', .4, .3, .5), micro='satin', grime=('#55575c', .5), rub=1.04),   # 회색 세라믹
    'cerk':  dict(col='#202328', c2='#1d2024', r=.33, m=0, wear=('#6b727b', .3, .4, .45), micro='satin', grime=('#0c0d0f', .5), rub=1.25),   # 검은 세라믹
    'gm':    dict(col='#2c3036', c2='#292c32', r=.40, m=.55, wear=('#8d949c', .3, 1, .6), micro='bead', grime=('#141518', .6), rub=1.22),   # 흑연 뼈대
    'gm2':   dict(col='#434850', c2='#3f444c', r=.37, m=.62, wear=('#a7adb4', .28, 1, .55), micro='bead', grime=('#1b1c20', .6), rub=1.16),  # 밝은 흑연
    'steel': dict(col='#6a6e75', c2='#61656c', r=.28, m=1, wear=('#c9cdd2', .2, 1, .5), micro='brush', grime=('#232326', .6), rub=1.16),
    'black': dict(col='#191b1f', c2='#16181b', r=.36, m=.4, wear=('#646a72', .3, 1, .55), micro='bead', grime=('#0b0b0d', .5), rub=1.35),
    'chrome':dict(col='#c3c8ce', c2='#b8bdc4', r=.16, m=1, wear=('#e4e7ea', .14, 1, .3), micro='brush', grime=('#3a3a3d', .6), rub=1.06),
    'poly':  dict(col='#22252a', c2='#1f2226', r=.56, m=0, wear=('#43474d', .42, 0, .4), micro='poly', grime=('#101113', .4), rub=1.28),
    'polyg': dict(col='#4d525b', c2='#494e57', r=.52, m=0, wear=('#747b84', .42, 0, .4), micro='poly', grime=('#232428', .45), rub=1.14),
    'grip':  dict(col='#1c1e22', c2='#191b1e', r=.68, m=0, wear=('#363a3f', .5, 0, .35), micro='stipple', grime=('#0e0e10', .4), rub=1.25),
    'rub':   dict(col='#161719', c2='#141517', r=.82, m=0, wear=('#2a2c2f', .7, 0, .4), micro='rubber', grime=('#1b1b1c', .25), rub=1.25),
    'brass': dict(col='#c9a154', c2='#bd9447', r=.25, m=1, wear=('#f0d58d', .18, 1, .4), micro='brush', grime=('#4a3718', .7), rub=1.12),
    'copper':dict(col='#b06a42', c2='#a05f3a', r=.28, m=1, wear=('#e7a67a', .2, 1, .4), micro='brush', grime=('#3a2114', .7), rub=1.12),
    'coil':  dict(col='#6e4a34', c2='#573a2a', r=.30, m=1, wear=('#b98a68', .22, 1, .35), micro='brush', grime=('#1d120c', .7), rub=1.1),   # 초전도 감은 선
    'burnt': dict(col='#565563', c2='#6b5f58', r=.28, m=1, wear=('#b8b4b6', .22, 1, .4), micro='heat', grime=('#1f1b1f', .6), rub=1.12),
    'acc':   dict(col='#34d399', c2='#2cbd88', r=.34, m=0, wear=('#6b7078', .4, .3, .4), micro='satin', grime=('#2e3b36', .4), rub=1.05),
    'carb':  dict(col='#1a1c20', c2='#141518', r=.24, m=.1, wear=('#5a5f66', .35, 0, .3), micro='carbon', grime=('#0c0c0e', .3), rub=1.2),
    'wood':  dict(col='#6a4028', c2='#47291a', r=.36, m=0, wear=('#8f6040', .4, 0, .35), micro='wood', grime=('#1f130b', .5), rub=1.12),
    'knurl': dict(col='#34383f', c2='#2f333a', r=.38, m=.7, wear=('#9aa1a9', .3, 1, .6), micro='knurl', grime=('#141417', .7), rub=1.2),
    'dark':  dict(col='#0b0c0e', c2='#0a0b0c', r=.7, m=.1, wear=None, micro='none', grime=('#050506', .3), rub=1),
    'seam':  dict(col='#141519', c2='#121316', r=.6, m=.15, wear=None, micro='none', grime=('#08080a', .5), rub=1),
    'ink':   dict(col='#3d4148', c2='#3d4148', r=.42, m=0, wear=None, micro='ink', grime=None, rub=1, under='#d3d7dc'),
    'inkw':  dict(col='#b4bac2', c2='#b4bac2', r=.45, m=0, wear=None, micro='ink', grime=None, rub=1, under='#30343a'),
    'inka':  dict(col='#34d399', c2='#34d399', r=.42, m=0, wear=None, micro='ink', grime=None, rub=1, under='#4a4f56'),
    'inkr':  dict(col='#c8453c', c2='#c8453c', r=.42, m=0, wear=None, micro='ink', grime=None, rub=1, under='#4a4f56'),
    'inky':  dict(col='#d8a62c', c2='#d8a62c', r=.42, m=0, wear=None, micro='ink', grime=None, rub=1, under='#2c2f34'),
}
# 깃털(plume.py): 깃대를 따라가는 좌표를 굽기 직전 고해상도 메시에 심음
HOOK = {'pre': [], 'hi': []}
def accent(hexc):
    """총마다 다른 빛 색: 강조 도장·글자"""
    c = np.array([int(hexc[i:i + 2], 16) for i in (1, 3, 5)]) / 255; g = c.mean(); d = np.clip(g + (c - g) * .92, 0, 1) * .86
    h = '#' + ''.join('%02x' % int(round(x * 255)) for x in d); h2 = '#' + ''.join('%02x' % int(round(x * 255 * .88)) for x in d)
    SPEC['acc'].update(col=h, c2=h2); SPEC['inka'].update(col=h, c2=h); INFO['acc'] = hexc

def build(name, floater=False):
    """재질 하나의 노드 짜기 → 색·ORM·노멀 소켓을 기억"""
    sp = SPEC[name]; m = bpy.data.materials.new(name + ('~f' if floater else '~b')); t = NT(m); k = GRAIN['k']
    geo = t.n('ShaderNodeNewGeometry'); P = geo.outputs['Position']
    if k != 1: P = t.vec(P, (k, k, k))
    if floater:
        a = t.n('ShaderNodeAmbientOcclusion', samples=6, only_local=True); a.inputs['Distance'].default_value = 1.6 / k; cav = a.outputs['AO']
        e = t.n('ShaderNodeAmbientOcclusion', samples=6, only_local=True, inside=True); e.inputs['Distance'].default_value = .45 / k; edge = t.sub(1.0, e.outputs['AO'])
    else:
        im = t.n('ShaderNodeTexImage', image=UTIL['img'], interpolation='Linear'); uv = t.n('ShaderNodeUVMap', uv_map='UVMap'); t.set(im.inputs[0], uv.outputs[0]); ch = t.n('ShaderNodeSeparateColor'); t.set(ch.inputs[0], im.outputs[0]); cav, edge = ch.outputs[0], ch.outputs[1]
    n1 = t.noise(P, .014, 4, .6); n2 = t.noise(P, .13, 5, .62); n3 = t.noise(P, 1.7, 2, .5)
    A, B = lin(sp['col']), lin(sp['c2']); mic = sp['micro']
    col = t.mix(t.step(n1, .38, .62), A, B)
    rough = t.add(sp['r'], t.mul(t.sub(n2, .5), .09)); metal = sp['m']
    # 손때·문지름: 넓은 모서리는 옅게 밝아짐
    if sp['rub'] != 1: col = t.mix(t.mul(t.step(edge, .02, .5), t.step(n2, .3, .6)), col, t.scalec(col, sp['rub']))
    if sp.get('grad'): z0, z1, gc_ = sp['grad']; col = t.mix(t.step(t.add(t.sep(P)[2], t.mul(t.sub(n2, .5), 14)), z0, z1), col, lin(gc_))   # 아래에서 위로 갈수록 짙어지는 등
    if sp.get('caus'):  # 물결무늬: 수면에서 내려온 빛줄기 같은 그물 무늬 (등 쪽만)
        wv = t.n('ShaderNodeVectorMath', operation='ADD'); nv = t.n('ShaderNodeTexNoise'); t.set(nv.inputs['Vector'], P); nv.inputs['Scale'].default_value = .035; sv_ = t.n('ShaderNodeVectorMath', operation='SCALE'); t.set(sv_.inputs[0], nv.outputs['Color']); sv_.inputs['Scale'].default_value = 26; t.set(wv.inputs[0], P); t.set(wv.inputs[1], sv_.outputs[0])
        ce = t.vor(wv.outputs[0], .047, 'DISTANCE_TO_EDGE'); col = t.scalec(col, t.add(1, t.mul(t.step(ce, .13, .0), sp['caus'] * 3.2)))
    if sp.get('ramp'):  # 길이(1)·높이(2)를 따라 여러 색으로 물듦: (축, [(자리, 색) …], 번짐)
        ax_, stops, sw = sp['ramp']; u = t.add(t.sep(P)[ax_], t.mul(t.sub(t.noise(P, .022, 3, .55), .5), sw)); col = lin(stops[0][1])
        for (u0, _), (u1, c_) in zip(stops, stops[1:]): col = t.mix(t.step(u, u0, u1), col, lin(c_))
    bump = None; bd = .04; tilt = None
    if mic == 'damask': # 다마스커스 강: 겹쳐 접은 쇠의 물결무늬
        h_ = t.add(t.mul(t.noise(t.vec(P, (1, .42, 1)), .052, 3, .5, 1.1), 15), t.mul(t.sep(P)[2], .11)); w = t.step(t.ma('SINE', t.mul(h_, 6.283)), -.25, .45); col = t.mix(w, B, A); rough = t.add(rough, t.mul(w, -.10)); bump = w; bd = .03
    elif mic == 'stars': # 밤하늘: 성운 + 별
        nb = t.step(t.add(t.noise(P, .017, 5, .6, 1.2), t.mul(t.sub(n1, .5), .3)), .40, .68); col = t.mix(nb, col if sp.get('ramp') else A, B); col = t.mix(t.step(t.noise(P, .026, 4, .6, .8), .56, .74), col, lin(sp['c3']))
        for sc_, r_, k_ in ((.10, .085, 1.0), (.24, .12, .75)):
            q = t.step(t.vor(P, sc_, 'F1'), r_, r_ * .35); col = t.mix(t.mul(q, k_), col, lin('#ffffff'))
        bump = n3; bd = .01
    elif mic == 'crust': # 식은 용암 껍질: 갈라진 금 사이로 붉은 속
        dv = t.n('ShaderNodeVectorMath', operation='ADD'); nv = t.n('ShaderNodeTexNoise'); t.set(nv.inputs['Vector'], P); nv.inputs['Scale'].default_value = .09; sv_ = t.n('ShaderNodeVectorMath', operation='SCALE'); t.set(sv_.inputs[0], nv.outputs['Color']); sv_.inputs['Scale'].default_value = 9; t.set(dv.inputs[0], P); t.set(dv.inputs[1], sv_.outputs[0])
        ce = t.vor(dv.outputs[0], .060, 'DISTANCE_TO_EDGE'); w = t.step(ce, .016, .05); g = t.noise(P, .22, 6, .66); col = t.scalec(t.mix(t.step(g, .38, .64), A, B), t.add(.72, t.mul(g, .56))); col = t.mix(w, lin(sp['c3']), col); rough = t.add(rough, t.mul(t.sub(g, .5), .3)); bump = t.add(t.mul(w, .9), t.mul(g, .55)); bd = .42
    elif mic == 'frost': # 얼음: 큼직하게 깎인 결정 면 몇 개 (금 없이 면마다 밝기와 기울기만 조금 다름) + 모서리에만 서리
        cv = t.vor(t.vec(t.rotv(P, (34, 14, 0)), (1, .5, 1)), .030, 'F1', 'Color'); f_ = t.sep(cv)[0]; col = t.scalec(t.mix(t.step(f_, .1, .9, smooth=False), B, A), t.add(.94, t.mul(f_, .15))); fr = t.step(t.add(edge, t.mul(t.sub(n2, .5), .25)), .16, .66); col = t.mix(t.mul(fr, .6), col, lin('#f2fbff')); rough = t.add(rough, t.mul(fr, .22)); tilt = (cv, .22)
    elif mic == 'gem': # 보석: 깎은 면마다 밝기와 기울기가 다르고 모서리가 하얗게 빛남
        cv = t.vor(t.rotv(P, (28, 12, 0)), .046, 'F1', 'Color'); f_ = t.sep(cv)[0]; col = t.scalec(t.mix(t.step(f_, .05, .95, smooth=False), B, A), t.add(.90, t.mul(f_, .2))); fr = t.step(edge, .10, .5); col = t.mix(t.mul(fr, .75), col, lin('#ffffff')); tilt = (cv, .2)
    elif mic == 'glass': # 흑요석: 깨진 면의 동심 물결
        cv = t.vor(P, .028, 'F1'); w = t.ma('SINE', t.mul(cv, 95)); col = t.mix(t.step(t.noise(P, .02, 3, .5), .46, .66), A, B); col = t.scalec(col, t.add(1, t.mul(w, .10))); bump = w; bd = .035
    elif mic == 'peel': # 호박 껍질: 얕은 땀구멍
        v = t.vor(P, .55, 'F1'); col = t.scalec(t.mix(t.step(n2, .36, .66), A, B), t.add(.92, t.mul(n3, .12))); bump = t.step(v, .05, .4); bd = .07
    elif mic == 'satin':
        col = t.scalec(col, t.add(.975, t.mul(n3, .05)))
        sm = t.step(t.noise(P, .035, 6, .7, .6), .52, .7); rough = t.add(rough, t.mul(sm, .05))      # 문지른 자국
        bump = t.noise(P, .9, 2, .5); bd = .018
    elif mic == 'bead': bump = t.noise(P, 3.1, 2, .6); bd = .022; col = t.scalec(col, t.add(.93, t.mul(n3, .14)))
    elif mic == 'brush':
        q = t.vec(P, (1, .035, 1)); b = t.noise(q, 3.4, 3, .6); bump = b; bd = .016; col = t.scalec(col, t.add(.88, t.mul(b, .24))); rough = t.add(rough, t.mul(t.sub(b, .5), .16))
    elif mic == 'poly': v = t.vor(P, 1.25, 'SMOOTH_F1'); bump = t.add(t.mul(v, .8), t.mul(t.noise(P, 4, 2), .35)); bd = .05; col = t.scalec(col, t.add(.92, t.mul(n3, .16)))
    elif mic == 'stipple': # 손잡이 돌기: 비스듬한 격자
        q = t.rotv(P, (45, 0, 0)); v = t.vor(q, .72, 'F1', rnd=0); bump = t.step(v, .34, .12); bd = .30; col = t.scalec(col, t.add(.72, t.mul(bump, .5))); rough = t.add(rough, t.mul(bump, -.08))
    elif mic == 'rubber': bump = t.noise(P, 2.2, 3, .65); bd = .05; col = t.scalec(col, t.add(.9, t.mul(n3, .2)))
    elif mic == 'carbon': # 탄소 섬유 짜임
        o = t.sep(P); s_ = 1 / 2.4; a_ = t.ma('SINE', t.mul(t.add(o[1], o[2]), math.pi * s_)); b_ = t.ma('SINE', t.mul(t.sub(o[1], o[2]), math.pi * s_)); w = t.step(t.mul(a_, b_), -.35, .35); bump = w; bd = .05; col = t.mix(w, t.scalec(A, .62), t.scalec(A, 1.75)); rough = t.add(rough, t.mul(w, .1))
    elif mic == 'weave': # 천: 올과 잔 구김
        o = t.sep(P); a_ = t.ma('SINE', t.mul(t.add(o[0], o[1]), 9.0)); b_ = t.ma('SINE', t.mul(o[2], 9.0)); w = t.add(.5, t.mul(t.mul(a_, b_), .5)); bump = t.add(t.mul(w, .35), t.mul(t.noise(P, .16, 3, .55), 1.6)); bd = .12; col = t.scalec(col, t.add(.78, t.mul(t.noise(P, .09, 4, .6), .44)))
    elif mic == 'wood':
        q = t.vec(P, (1, .10, .55)); g = t.noise(q, .55, 6, .68, 1.6); r2 = t.n('ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z', wave_profile='SAW'); t.set(r2.inputs['Vector'], t.vec(P, (.35, .05, 1))); r2.inputs['Scale'].default_value = .11; r2.inputs['Distortion'].default_value = 7; r2.inputs['Detail'].default_value = 3; r2.inputs['Detail Scale'].default_value = .6
        col = t.mix(t.step(t.add(t.mul(g, .75), t.mul(r2.outputs[1], .35)), .3, .75), t.scalec(A, 1.35), B); col = t.scalec(col, t.add(.85, t.mul(n3, .3))); bump = g; bd = .05
    elif mic == 'knurl': # 널링: 축 둘레로 감긴 마름모
        o = t.sep(P); a_ = t.ma('PINGPONG', t.mul(t.add(o[1], t.add(o[2], o[0])), .62), .5); b_ = t.ma('PINGPONG', t.mul(t.sub(o[1], t.add(o[2], o[0])), .62), .5); bump = t.mn(a_, b_); bd = .5; col = t.scalec(col, t.add(.6, t.mul(bump, 1.2)))
    elif mic == 'heat':
        o = t.sep(P); col = t.mix(t.step(t.noise(P, .03, 3), .35, .65), lin('#5a4a68'), lin('#7a5b3d')); b = t.noise(t.vec(P, (1, .05, 1)), 3, 3); bump = b; bd = .015
    elif mic == 'straw': # 짚: 한쪽으로 누운 가는 줄기
        w_ = t.noise(P, .05, 3, .6); g = t.noise(t.vec(P, (.05, 1, 1)), 2.6, 4, .7); g2 = t.noise(t.vec(t.rotv(P, (12, 24, 0)), (.07, 1, 1)), 1.7, 3, .65); h_ = t.mx(g, t.mul(g2, .96)); col = t.scalec(t.mix(t.step(g2, .35, .65), A, B), t.add(.42, t.mul(t.mul(h_, t.add(.8, t.mul(w_, .4))), 1.05))); bump = h_; bd = .5
    elif mic == 'bark': # 나무껍질: 세로로 갈라진 골
        q = t.vec(P, (1, 1, .13)); v = t.vor(t.vec(q, (1, 1, 1)), .34, 'F1'); g = t.noise(q, .8, 5, .65); h_ = t.add(t.mul(t.step(v, .05, .6), .6), t.mul(g, .5)); col = t.scalec(t.mix(t.step(g, .35, .65), A, B), t.add(.5, t.mul(h_, .75))); bump = h_; bd = .7
    elif mic == 'rock': # 돌: 크고 작은 결 + 이끼 낀 듯한 얼룩
        g = t.noise(P, .10, 7, .66); g2 = t.noise(P, .55, 5, .7); h_ = t.add(t.mul(g, .7), t.mul(g2, .4)); col = t.scalec(t.mix(t.step(t.noise(P, .035, 4), .4, .62), A, B), t.add(.62, t.mul(h_, .7))); bump = h_; bd = .55
    elif mic == 'barb': # 깃털: 깃대 · 비스듬한 깃가지 결 · 군데군데 갈라진 틈 · 뿌리는 짙고 끝단은 밝은 색 (plume.py 가 심은 좌표: 깃대 길이 · 옆 거리 | 0..1 길이 · 0..1 옆 · 난수)
        o = t.sep(t.n('ShaderNodeAttribute', attribute_name='brb').outputs['Vector']); w_ = t.sep(t.n('ShaderNodeAttribute', attribute_name='brb2').outputs['Vector']); av = t.ma('ABSOLUTE', o[1]); pit = sp.get('pitch', 1.9)
        ph = t.ma('DIVIDE', t.add(t.sub(o[0], t.mul(av, 1.1)), t.mul(t.sub(t.noise(P, .30, 2), .5), 2.2)), pit); b = t.mul(t.ma('PINGPONG', ph, .5), 2); cv = t.n('ShaderNodeCombineXYZ'); t.set(cv.inputs[0], t.mul(ph, .30)); t.set(cv.inputs[1], t.add(t.mul(w_[2], 61), t.mul(t.ma('SIGN', o[1]), 9))); cl = t.noise(cv.outputs[0], 1.0, 3, .65)
        q = t.step(t.ma('DIVIDE', av, t.sub(1.25, t.mul(w_[0], .85))), .95, .45); sl = t.mul(t.step(cl, .60, .66), t.step(w_[1], .45, .85)); e = t.mx(t.step(w_[1], .58, 1.0), t.step(w_[0], .74, .98)); e = t.mul(e, t.step(t.add(cl, t.mul(e, .45)), .42, .72))
        col = t.mix(t.step(t.add(w_[0], t.mul(t.sub(cl, .5), .35)), .05, .72), B, A); col = t.mix(e, col, lin(sp['c3'])); col = t.scalec(col, t.add(t.add(.70, t.mul(w_[2], .22)), t.add(t.mul(b, .20), t.mul(t.sub(cl, .5), .5)))); col = t.mix(t.mul(sl, .6), col, lin(sp['grime'][0])); col = t.mix(t.mul(q, .85), col, lin(sp['cq']))
        bump = t.add(t.add(t.mul(b, .30), t.mul(cl, .55)), t.sub(t.mul(q, .9), t.mul(sl, .5))); bd = .55; rough = t.add(rough, t.add(t.mul(t.sub(.5, b), .12), t.mul(sl, .15)))
    elif mic == 'ink':
        w = t.mx(t.step(t.noise(P, .5, 5, .7), .58, .66), t.step(t.noise(t.rotv(t.vec(P, (1, .12, 1)), (35, 0, 0)), 1.1, 3), .66, .72)); col = t.mix(t.mul(w, .8 * CLEAN), A, lin(sp['under']))
    # 잔 긁힘
    if mic in ('satin', 'bead', 'poly', 'steel'):
        s1 = t.step(t.noise(t.rotv(t.vec(P, (.8, .06, .8)), (28, 0, 0)), 1.5, 2, .5), .70, .735); s2 = t.step(t.noise(t.vec(t.rotv(P, (-41, 9, 0)), (.8, .05, .8)), 1.2, 2, .5), .705, .74)
        sc = t.mul(t.mul(t.mx(s1, s2), t.step(t.noise(P, .03, 2), .5, .6)), CLEAN); col = t.mix(t.mul(sc, .35), col, t.scalec(col, 1.5 if sum(A[:3]) < .9 else .72)); rough = t.add(rough, t.mul(sc, .1))
    # 모서리 벗겨짐
    if sp['wear']:
        wc, wr, wm, amt = sp['wear']; thr = 1.05 - amt * .55
        w = t.step(t.add(t.mul(edge, 1.25), t.mul(t.sub(t.noise(P, .33, 6, .72), .5), 1.15)), thr - .06, thr + .1); w = t.mul(t.mul(w, t.step(edge, .12, .3)), min(1, CLEAN * 1.6))
        chip = t.mul(t.step(t.noise(P, .085, 6, .75), .735, .75), t.step(t.noise(P, .02, 2), .5, .6)); w = t.mx(w, t.mul(chip, amt)) if CLEAN > .6 else w  # 군데군데 이 빠짐
        col = t.mix(w, col, lin(wc)); rough = t.mixf(w, rough, wr); metal = t.mixf(w, metal, wm)
        if bump is not None: bump = t.sub(bump, t.mul(w, 1.2))
    # 틈새 때 + 음영을 색에도 조금 (스킨을 입혀도 입체감이 남도록)
    if sp['grime']:
        gc, ga = sp['grime']; g = t.mul(t.step(cav, .82, .25), t.add(.55, t.mul(n2, .8))); col = t.mix(t.mul(g, ga * (.45 + .55 * CLEAN)), col, lin(gc)); rough = t.add(rough, t.mul(g, .12)); 
    col = t.scalec(col, t.step(cav, 0, 1, .42, 1, smooth=False))
    rough = t.ma('MINIMUM', t.ma('MAXIMUM', rough, .06), 1)
    orm = t.n('ShaderNodeCombineColor'); t.set(orm.inputs[0], t.step(cav, .0, .95, .12, 1, smooth=False)); t.set(orm.inputs[1], rough); t.set(orm.inputs[2], metal)
    bv = t.n('ShaderNodeBevel', samples=4); bv.inputs[0].default_value = (GRAIN['bevel'] if not floater else .16) / k; nrm = bv.outputs[0]
    if tilt:    # 면마다 다른 기울기: 깎은 얼음처럼 빛을 따로 받음
        a_, q_, n_ = (t.n('ShaderNodeVectorMath', operation=o) for o in ('SUBTRACT', 'MULTIPLY_ADD', 'NORMALIZE')); t.set(a_.inputs[0], tilt[0]); a_.inputs[1].default_value = (.5, .5, .5); t.set(q_.inputs[0], a_.outputs[0]); q_.inputs[1].default_value = (tilt[1],) * 3; t.set(q_.inputs[2], nrm); t.set(n_.inputs[0], q_.outputs[0]); nrm = n_.outputs[0]
    if bump is not None:
        b = t.n('ShaderNodeBump'); b.inputs['Strength'].default_value = 1.0; b.inputs['Distance'].default_value = bd / k * GRAIN.get('bump', 1); t.set(b.inputs['Height'], bump); t.set(b.inputs['Normal'], nrm); nrm = b.outputs[0]
    out = t.n('ShaderNodeOutputMaterial'); em = t.n('ShaderNodeEmission'); bs = t.n('ShaderNodeBsdfDiffuse'); t.set(bs.inputs['Normal'], nrm)
    au = t.n('ShaderNodeCombineColor'); t.set(au.inputs[0], cav); t.set(au.inputs[1], edge); au.inputs[2].default_value = 1.0
    vw = t.n('ShaderNodeBsdfPrincipled'); t.set(vw.inputs['Base Color'], col); t.set(vw.inputs['Roughness'], rough); t.set(vw.inputs['Metallic'], metal); t.set(vw.inputs['Normal'], nrm)  # 보기용
    im = None
    return dict(m=m, t=t, col=col, orm=orm.outputs[0], util=au.outputs[0], em=em, bs=bs, view=vw, out=out)

def wire(L, what):
    for d in L:
        t = d['t']; sf = d['out'].inputs['Surface']
        for l in list(sf.links): t.t.links.remove(l)
        if what == 'normal': t.t.links.new(d['bs'].outputs[0], sf)
        elif what == 'view': t.t.links.new(d['view'].outputs[0], sf)
        else:
            e = d['em'].inputs['Color']
            for l in list(e.links): t.t.links.remove(l)
            t.set(e, d[what]); t.t.links.new(d['em'].outputs[0], sf)

# ── 게임용 메시 정리 ─────────────────────────────────────
def sphere_dirs(n):
    i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** .5) * i; return [Vector(v) for v in np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)]
def drop_hidden(o, reach=60.0, n=26, eps=.03):
    """다른 조각에 완전히 파묻힌 면 지우기 (텍스처·삼각형 아낌). 휜 사각형도 있으니 실제 삼각형 위의 점으로 잼"""
    me = o.data; bt = BVHTree.FromPolygons([v.co[:] for v in me.vertices], [p.vertices[:] for p in me.polygons]); D = sphere_dirs(n); me.calc_loop_triangles(); T = {}; kill = []
    for t in me.loop_triangles: T.setdefault(t.polygon_index, []).append(t)
    def seen(q, nr, me_):
        for d in D:
            if d.dot(nr) < .08: continue
            h = bt.ray_cast(q + nr * eps, d, reach)
            if h[0] is not None and h[2] == me_ and h[3] < 1.0: h = bt.ray_cast(h[0] + d * .02, d, reach)  # 자기 면에 스친 것은 셈하지 않음
            if h[0] is None: return True
        return False
    for i, L in T.items():
        nr = me.polygons[i].normal; vis = False
        if len(L) > 14: L = sorted(L, key=lambda t: -t.area)[:14]
        for t in L:
            a, b, c = (me.vertices[k].co for k in t.vertices); m = (a + b + c) / 3
            if seen(m, nr, i) or any(seen(m.lerp(v, .85), nr, i) for v in (a, b, c)): vis = True; break
        if not vis: kill.append(i)
    if kill:
        b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in kill], context='FACES'); b.to_mesh(me); b.free(); me.update()
    return len(kill)
def finish(o, ang=32):
    """삼각형으로 · 날카로운 모서리 · 넓은 면 기준 노멀"""
    o.data.validate()
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4], quad_method='BEAUTY', ngon_method='BEAUTY'); bmesh.ops.dissolve_degenerate(b, dist=2e-3, edges=b.edges[:]); b.to_mesh(o.data); b.free()
    me = o.data; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=ang * D2R); me.update()
    m = o.modifiers.new('wn', 'WEIGHTED_NORMAL'); m.keep_sharp = True; m.weight = 60; m.mode = 'FACE_AREA_WITH_ANGLE'
    t = o.modifiers.new('tri', 'TRIANGULATE'); t.keep_custom_normals = True
    apply(o); o.data.validate(); o.data.update(); return o
IMP = {'L': 1.0, 'T': 1.0, 'K': 1.0, 'R': .82, 'B': .66, 'F': .7}
def islands_scale(o, fn=None):
    b = bmesh.new(); b.from_mesh(o.data); uv = b.loops.layers.uv.active; b.faces.ensure_lookup_table(); par = list(range(len(b.faces)))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for e in b.edges:
        if len(e.link_loops) != 2: continue
        l0, l1 = e.link_loops; a0, a1 = l0[uv].uv, l0.link_loop_next[uv].uv; b0, b1 = l1.link_loop_next[uv].uv, l1[uv].uv
        if (a0 - b0).length_squared < 2e-7 and (a1 - b1).length_squared < 2e-7: par[f(l0.face.index)] = f(l1.face.index)
    G = {}
    for fc in b.faces: G.setdefault(f(fc.index), []).append(fc)
    for F in G.values():
        n = Vector((0, 0, 0)); a = 0; c = Vector((0, 0, 0))
        for fc in F: q = fc.calc_area(); n += fc.normal * q; c += fc.calc_center_median() * q; a += q
        n.normalize(); w = max(0, -n.x) * IMP['L'] + max(0, n.x) * IMP['R'] + max(0, n.z) * IMP['T'] + max(0, -n.z) * IMP['B'] + max(0, -n.y) * IMP['K'] + max(0, n.y) * IMP['F']; w /= max(1e-6, abs(n.x) + abs(n.y) + abs(n.z))
        if fn: w *= fn(c / max(a, 1e-9), n)
        ctr = Vector((0, 0)); m = 0
        for fc in F:
            for l in fc.loops: ctr += l[uv].uv; m += 1
        ctr /= m
        for fc in F:
            for l in fc.loops: l[uv].uv = ctr + (l[uv].uv - ctr) * w
    b.to_mesh(o.data); b.free(); return len(G)
def sel(objs, act=None):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o is not None: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = act or objs[-1]
def pack(objs, size, px=5):
    """조각들을 한 장에 빽빽하게"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; import packer
    L = []; own = []
    for k, o in enumerate(objs):
        me = o.data; n = len(me.loops); uv = np.empty(n * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); vi = np.empty(n, np.int32); me.loops.foreach_get('vertex_index', vi)
        key = np.concatenate([vi[:, None].astype(np.int64), np.round(uv.astype(np.float64) * 5e3).astype(np.int64)], 1); _, inv = np.unique(key, axis=0, return_inverse=True); f = inv.reshape(-1, 3); m = f.max() + 1
        g = coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(m, m)); _, lab = connected_components(g, directed=False); c = lab[f[:, 0]]; t = uv.reshape(-1, 3, 2).astype(np.float64); od = np.argsort(c, kind='stable'); st = np.flatnonzero(np.r_[True, np.diff(c[od]) != 0]); 
        for q in np.split(od, st[1:]): L.append(t[q]); own.append((k, q))
    out, fill, dens = packer.pack(L, size, px); R = [np.zeros((len(o.data.loops) // 3, 3, 2), np.float32) for o in objs]
    for (k, q), t in zip(own, out): R[k][q] = t
    for o, r in zip(objs, R): o.data.uv_layers.active.data.foreach_set('uv', r.ravel())
    INFO['dens'] = dens * .01; return fill
def charts(o, cost=4.0, maxang=62, maxext=420):
    """평평한 곳은 종이접기 전개, 둥근 곳은 xatlas"""
    import xatlas; from unfold import unfold
    me = o.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); i = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', i); F = i.reshape(-1, 3)
    UV, isl, ni = unfold(v, F, maxang, maxext); rest = np.flatnonzero(isl < 0)
    if len(rest):
        f = F[rest]; u, inv = np.unique(f, return_inverse=True); a = xatlas.Atlas(); a.add_mesh(v[u], inv.reshape(-1, 3).astype(np.uint32)); c = xatlas.ChartOptions(); c.max_cost = cost; c.normal_seam_weight = 2.0; c.max_iterations = 2; p = xatlas.PackOptions(); p.padding = 2; p.texels_per_unit = 1.0; p.create_image = False; p.rotate_charts_to_axis = False; a.generate(c, p)
        vm, idx, uv = a[0]; q = (uv[idx.reshape(-1)] * np.array([a.width, a.height], np.float32)).reshape(-1, 3, 2); UV[rest] = q + np.array([5e4, 0])
    # 납작하게 찌그러진 삼각형의 엉뚱한 좌표 하나가 전체 배율을 망치지 않게: 실제 길이보다 크게 펴진 것은 한 점으로
    e3 = np.linalg.norm(v[F] - np.roll(v[F], 1, 1), axis=2).max(1); e2 = np.linalg.norm(UV - np.roll(UV, 1, 1), axis=2).max(1); bad = ~(e2 <= e3 * 2.5 + .5); 
    if bad.any(): UV[bad] = UV[bad][:, :1]; print(f'  찌그러진 삼각형 {int(bad.sum())}개 접음')
    # 조각끼리 겹치지 않게 떼어 놓음 (이음 판정이 좌표로 되므로)
    UV[isl >= 0] += np.stack([(isl[isl >= 0] % 97) * 1000.0, (isl[isl >= 0] // 97) * 1000.0 + 5000], -1)[:, None]; return UV.reshape(-1, 2).astype(np.float32)
def unwrap(objs, size, ang=62, px=5, fn=None, shape='CONCAVE'):  # fn(중심, 법선[, 객체 이름]) → 텍스처 밀도 배율
    t0 = time.time()
    for o in objs:
        if 'UVMap' not in o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    for o in objs: o.data.uv_layers.active.data.foreach_set('uv', (charts(o) * .01).astype(np.float32).ravel())  # 1mm = .01
    n = sum(islands_scale(o, (lambda c, m, o=o: fn(c, m, o.name)) if fn else None) for o in objs)
    t1 = time.time(); pack(objs, size, px)
    ua = 0
    for o in objs:
        me = o.data; uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 3, 2) if len(me.loops) == 3 * len(me.polygons) else None
        if uv is not None: ua += np.abs(np.cross(np.pad(uv[:, 1] - uv[:, 0], ((0, 0), (0, 1))), np.pad(uv[:, 2] - uv[:, 0], ((0, 0), (0, 1))))[:, 2]).sum() / 2
    print(f'  펼치기 {n}조각 채움 {ua * 100:.0f}% {INFO.get("dens", 0):.2f}px/mm {t1 - t0:.1f}+{time.time() - t1:.1f}s')

# ── 굽기 ─────────────────────────────────────────────────
def cyc(spp):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_adaptive_sampling = False; s.cycles.use_denoising = False; s.render.threads_mode = 'AUTO'; s.cycles.max_bounces = 0; s.cycles.sample_clamp_direct = 0; s.render.use_persistent_data = False
def newimg(name, size, data=True, fl=True, col=(0, 0, 0, 0)):
    im = bpy.data.images.new(name, size, size, alpha=True, float_buffer=fl); im.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; im.generated_color = col; return im
def px(im): a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)
def setpx(im, a): im.pixels.foreach_set(a.astype(np.float32).ravel()); im.update()
def target(low, im):
    for o in low:
        for s in o.material_slots:
            nt = s.material.node_tree; n = nt.nodes.get('BAKE') or nt.nodes.new('ShaderNodeTexImage'); n.name = 'BAKE'; n.image = im; nt.nodes.active = n
            for x in nt.nodes: x.select = x == n
def bake(kind, low, high=None, spp=4, ext=.75, dist=1.6, margin=0, clear=True, space='TANGENT'):
    """high 가 있으면 짝지어(selected→active) 한 짝씩, 없으면 스스로"""
    cyc(spp); r = bpy.context.scene.render.bake; r.margin = margin; r.use_clear = False
    kw = dict(type=kind, margin=margin, use_clear=clear)
    if kind == 'NORMAL': kw.update(normal_space=space)
    if high is None: sel(low); bpy.ops.object.bake(**kw); return
    first = clear
    for l, hs in zip(low, high):
        if not hs: continue
        sel(hs + [l], l); kw['use_clear'] = first; first = False
        bpy.ops.object.bake(use_selected_to_active=True, cage_extrusion=ext, max_ray_distance=dist, **kw)

# ── 전체 과정 ─────────────────────────────────────────────
def util_mat(dist, edge):
    m = bpy.data.materials.new('util'); t = NT(m)
    a = t.n('ShaderNodeAmbientOcclusion', samples=8, only_local=True); a.inputs['Distance'].default_value = dist
    b = t.n('ShaderNodeAmbientOcclusion', samples=8, only_local=True); b.inputs['Distance'].default_value = dist * .2
    e = t.n('ShaderNodeAmbientOcclusion', samples=8, only_local=True, inside=True); e.inputs['Distance'].default_value = edge
    c = t.n('ShaderNodeCombineColor'); t.set(c.inputs[0], t.mn(a.outputs['AO'], t.add(t.mul(b.outputs['AO'], .6), .4))); t.set(c.inputs[1], t.sub(1.0, e.outputs['AO'])); c.inputs[2].default_value = 1
    em = t.n('ShaderNodeEmission'); t.set(em.inputs[0], c.outputs[0]); o = t.n('ShaderNodeOutputMaterial'); t.set(o.inputs[0], em.outputs[0]); return m
def dilate(a, mask, it=None):
    from scipy import ndimage as nd
    if mask.all(): return a
    i = nd.distance_transform_edt(~mask, return_distances=False, return_indices=True); return a[i[0], i[1]]
def blur_in(a, mask, s):
    from scipy import ndimage as nd
    w = nd.gaussian_filter(mask.astype(np.float32), s); o = np.empty_like(a)
    for k in range(a.shape[2]): o[..., k] = nd.gaussian_filter(a[..., k] * mask, s) / np.maximum(w, 1e-5)
    return np.where(mask[..., None], o, a)
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)

def solid(o):
    if o.get('solo'): return False  # 깃털처럼 얇게 겹친 낱장: 서로 잘라 내지 않고 그대로 겹침 (조각이 잘게 부서지지 않음)
    b = bmesh.new(); b.from_mesh(o.data); r = len(b.faces) > 3 and all(len(e.link_faces) == 2 for e in b.edges)
    if r and b.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(b, faces=b.faces[:]); b.to_mesh(o.data)  # 뒤집힌 조각은 바로 세움 (안 그러면 숨은 면으로 지워짐)
    b.free(); return r
def unite(objs, name):
    """겹친 조각들을 겉껍질 하나로 (안에 묻힌 면이 없어져 텍스처와 삼각형을 아낌)"""
    S = [o for o in objs if solid(o)]; R = [o for o in objs if o not in S]
    if len(S) > 1:
        col = bpy.data.collections.new('u'); a = S[0]
        for o in S[1:]: col.objects.link(o)
        n = sum(len(o.data.polygons) for o in S); m = a.modifiers.new('u', 'BOOLEAN'); m.operation = 'UNION'; m.operand_type = 'COLLECTION'; m.collection = col; m.solver = 'MANIFOLD'; m.material_mode = 'TRANSFER'; me = evalmesh(a)
        if len(me.polygons) > n * .25:
            old = a.data; a.modifiers.clear(); a.data = me; rm(*S[1:]); clean(a, .3); S = [a]
            if old.users == 0: bpy.data.meshes.remove(old)
        else: a.modifiers.clear(); print('  ! 합치기 실패 → 그냥 묶음', name, len(me.polygons), n)
        bpy.data.collections.remove(col)
    if R: print('  · 닫히지 않은 조각', name, [(o.name, len(o.data.polygons)) for o in R][:6])
    return join(S + R, name)
def low_objects(hide=True, ang=40, verbose=True):
    """GROUPS → 뼈·역할마다 정리된 게임 메시 하나씩"""
    L = {}; t0 = time.time(); tot = 0; [f() for f in HOOK['pre']]
    for k, os_ in GROUPS.items():
        o = unite(os_, f'{k[0]}|{k[1]}'); n0 = len(o.data.polygons)
        h = drop_hidden(o) if hide else 0
        finish(o, ang); L[k] = o; tot += len(o.data.polygons)
        if verbose: print(f'  {k[0]:9s}{k[1]:8s} 삼각형 {len(o.data.polygons):6d}  숨은 면 -{h}/{n0}')
    print(f'  합계 {tot} 삼각형 {time.time() - t0:.1f}s'); return L

def bakeset(low, size, spp=(6, 14), floats=None, ext=.8, name='tex', px_=4, uv=True, ang=62, fn=None, usize=None):
    """low {키: 객체} → (색, ORM, 노멀) 배열. floats {키: [객체]}"""
    floats = FLOATS if floats is None else floats; t0 = time.time(); keys = list(low); objs = [low[k] for k in keys]
    if uv: unwrap(objs, size, ang, px_, fn)
    # 1) 음영·모서리 지도 (자기 자신)
    us = usize or size // 2; UTIL['img'] = newimg('util', us, col=(1, 0, 0, 0)); um = util_mat(GRAIN['ao'], GRAIN['edge']); keep = {}
    for o in objs:
        keep[o] = [s.material for s in o.material_slots]
        for s in o.material_slots: s.material = um
    target(objs, UTIL['img']); bake('EMIT', objs, spp=12); a = px(UTIL['img']); m = a[..., 3] > .5; a = blur_in(a, m, .8); a = dilate(a, m); a[..., 3] = 1; setpx(UTIL['img'], a)
    for o in objs:
        for s, mt in zip(o.material_slots, keep[o]): s.material = mt
    t1 = time.time()
    # 2) 고해상도: 같은 형태 + 얹는 디테일, 노드 재질
    B = {}; F = {}; high = []
    def nm(x): return x.name.split('.')[0]
    for k, o in zip(keys, objs):
        h = dup(o, 'hi'); [f(h) for f in HOOK['hi']]
        for s in h.material_slots:
            n = nm(s.material); B[n] = B.get(n) or build(n); s.material = B[n]['m']
        hs = [h]
        fl = [f for f in floats.get(k, [])]
        if fl:
            f = join(fl, 'fl'); [q(f) for q in HOOK['hi']]; f.data.polygons.foreach_set('use_smooth', [False] * len(f.data.polygons))
            for i, mt in enumerate(list(f.data.materials)): n = nm(mt); F[n] = F.get(n) or build(n, True); f.data.materials[i] = F[n]['m']
            hs.append(f)
        high.append(hs)
    floats.clear()
    # 3) 굽기
    tm = bpy.data.materials.new('target'); tm.use_nodes = True
    for o in objs: o.data.materials.clear(); o.data.materials.append(tm); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
    out = {}; allm = list(B.values()) + list(F.values())
    for what, kind, s in (('col', 'EMIT', spp[0]), ('orm', 'EMIT', spp[0]), ('normal', 'NORMAL', spp[1])):
        wire(allm, what); im = newimg(what, size); target(objs, im); bake(kind, objs, high, spp=s, ext=ext, dist=ext * 2.2); out[what] = px(im); bpy.data.images.remove(im)
    m = out['col'][..., 3] > .5; print(f'  굽기 준비 {t1 - t0:.1f}s 굽기 {time.time() - t1:.1f}s 채움 {m.mean() * 100:.0f}%')
    wire(allm, 'view'); return out, m, high
def save_tex(out, m, path, name='', q=90, orm=None):
    from PIL import Image
    c = dilate(out['col'], m)[..., :3]; o = dilate(out['orm'], m)[..., :3]; n = dilate(out['normal'], m)[..., :3]
    v = n * 2 - 1; bad = np.linalg.norm(v, axis=2) < .3; v[bad] = (0, 0, 1); v /= np.linalg.norm(v, axis=2, keepdims=True); n = v * .5 + .5
    sv = lambda a, f, s=None: (lambda i: (i.resize((s, s), Image.LANCZOS) if s else i).save(f))(Image.fromarray((np.clip(a, 0, 1)[::-1] * 255 + .5).astype(np.uint8)))
    S = c.shape[0]; sv(srgb(c), f'{path}_col.png'); sv(o, f'{path}_orm.png', orm or S // 2); sv(n, f'{path}_nrm.png')
def export_low(low, path, extra=(), mats='PLACEHOLDER'):
    """메시만 담은 GLB (Z 위 그대로, mm). 이름 = 뼈|역할"""
    objs = list(low.values()) + list(extra); sel(objs)
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_yup=False, export_apply=False, export_animations=False, export_materials=mats, export_normals=True, export_texcoords=True, export_tangents=False, export_skins=False, export_morph=False, export_extras=False, export_cameras=False, export_lights=False)

def glow_objects():
    """발광·유리: 재질마다 작은 메시. 이름 = 뼈|역할|이름|재질"""
    G = {}
    for b, c, n, o, m in GLOWS: G.setdefault((b, c, n, m), []).append(o)
    r = []
    for (b, c, n, m), L in G.items():
        o = join(L, f'{b}|{c}|{n}|{m}'); finish(o, 40)
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
        r.append(o)
    return r

def process(id, out, size=2048, acc='#38bdf8', fast=False, blend=True, info=None, fn=None):
    """무기 하나: GROUPS·FLOATS·GLOWS → out/id_{col,orm,nrm}.png + id_mesh.glb + id.json (+ id.blend)"""
    os.makedirs(out, exist_ok=True); accent(acc); low = low_objects(); gl = glow_objects(); s = 1024 if fast else size
    tex, m, high = bakeset(low, s, spp=(3, 6) if fast else (6, 16), px_=3 if fast else 5, fn=fn); save_tex(tex, m, f'{out}/{id}'); export_low(low, f'{out}/{id}_mesh.glb', gl)
    json.dump({'acc': acc, 'tris': {'|'.join(k): len(o.data.polygons) for k, o in low.items()}, **(info or {})}, open(f'{out}/{id}.json', 'w'))
    if blend:
        for o in low.values(): o.hide_render = True; o.hide_set(True)
        bpy.ops.wm.save_as_mainfile(filepath=f'{out}/{id}.blend', compress=True)
    return low, high

def process_kinds(id, out, size, kind, acc='#38bdf8', fast=False, blend=True, info=None, fn=None, ext=.8, spp=None, orm=None, hide=True):
    """무기가 아닌 모델: 텍스처 한 장을 같이 쓰되 재질 종류(kind(재질 이름) → 이름)마다 메시를 나눠 내보냄"""
    os.makedirs(out, exist_ok=True); accent(acc); low = low_objects(hide=hide); gl = glow_objects(); s = size // 2 if fast else size; KD = {}
    for k, o in low.items():
        nm = [kind(m.material.name.split('.')[0]) for m in o.material_slots]; mi = np.empty(len(o.data.polygons), np.int32); o.data.polygons.foreach_get('material_index', mi); KD[k] = (sorted(set(nm)), nm, mi)
    tex, m, high = bakeset(low, s, spp=spp or ((3, 6) if fast else (6, 16)), px_=3 if fast else 5, fn=fn, ext=ext); save_tex(tex, m, f'{out}/{id}', orm=orm)
    for k, o in low.items():
        ks, nm, mi = KD[k]; o.data.materials.clear(); [o.data.materials.append(M('k_' + q)) for q in ks]; lut = np.array([ks.index(q) for q in nm]); o.data.polygons.foreach_set('material_index', lut[mi].astype(np.int32)); o.data.update()
    export_low(low, f'{out}/{id}_mesh.glb', gl, 'EXPORT'); json.dump({'acc': acc, 'tris': {'|'.join(k): len(o.data.polygons) for k, o in low.items()}, **(info or {})}, open(f'{out}/{id}.json', 'w'))
    if blend:
        for o in low.values(): o.hide_render = True; o.hide_set(True)
        bpy.ops.wm.save_as_mainfile(filepath=f'{out}/{id}.blend', compress=True)
    return low, high
