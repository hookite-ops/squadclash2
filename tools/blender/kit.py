# SQUAD CLASH 2 — Blender 모델링 도구 (bpy 5.x, 화면 없이 실행)
# 단위: 1 = 1mm. 무기 좌표: x 오른쪽 · y 총구 쪽 · z 위 (게임의 'root' 뼈와 같음)
# 흐름: 형태(실제 메시) + 얹는 디테일(홈·나사·각인: 고해상도에만 있는 얇은 메시) → 펼치기 → 굽기(bake.py) → GLB
import bpy, bmesh, math, os, sys, json, time
import numpy as np
from mathutils import Vector, Matrix, Quaternion, Euler
from mathutils.bvhtree import BVHTree

D2R = math.pi / 180

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.unit_settings.system = 'NONE'
    GROUPS.clear(); FLOATS.clear(); GLOWS.clear(); MATS.clear(); INFO.clear()
    return s

GROUPS = {}   # (뼈, 역할) → 게임용 메시 조각들
FLOATS = {}   # (뼈, 역할) → 고해상도에만 있는 얹는 디테일
GLOWS = []    # (뼈, 역할, 이름, 객체, 재질) 텍스처에 굽지 않는 발광·유리
MATS = {}
INFO = {}

# ── 기본 ─────────────────────────────────────────────
def M(name):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); MATS[name] = m
    return m

def obj(name, me):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o

def mesh(verts, faces, mat='poly', name='m', smooth=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(int(i) for i in f) for f in faces]); me.validate(); me.update()
    o = obj(name, me); me.materials.append(M(mat)); fixnormals(o)
    return o

def face(o, n):
    """낱장 면(화면의 선·유리)을 모두 n 쪽을 보게 맞춤 — 떨어진 낱장은 법선 자동 계산이 제멋대로 뒤집음"""
    b = bmesh.new(); b.from_mesh(o.data); b.normal_update(); n = Vector(n); F = [f for f in b.faces if f.normal.dot(n) < 0]
    if F: bmesh.ops.reverse_faces(b, faces=F)
    b.to_mesh(o.data); b.free(); o.data.update(); return o
def fixnormals(o):
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.data.update()

def evalmesh(o):
    dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg)
    return bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=True, depsgraph=dg)

def apply(o):
    if not o.modifiers: return o
    me = evalmesh(o); old = o.data; o.modifiers.clear(); o.data = me
    if old.users == 0: bpy.data.meshes.remove(old)
    return o

def rm(*os):
    for o in os:
        me = o.data; bpy.data.objects.remove(o)
        if me and me.users == 0: bpy.data.meshes.remove(me)

def dup(o, name=None):
    n = o.copy(); n.data = o.data.copy(); bpy.context.scene.collection.objects.link(n)
    if name: n.name = name
    return n

def join(objs, name='joined'):
    objs = [o for o in objs if o is not None]
    if not objs: return None
    vs, fs, ms, sm = [], [], [], []; mats = []; off = 0
    for o in objs:
        me = o.data; mw = o.matrix_world
        n = len(me.vertices); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        mt = np.array(mw); co = co @ mt[:3, :3].T + mt[:3, 3]
        vs.append(co); flip = np.linalg.det(mt[:3, :3]) < 0
        lut = []
        for s in me.materials:
            if s not in mats: mats.append(s)
            lut.append(mats.index(s))
        if not lut: lut = [0]
        for p in me.polygons:
            v = [i + off for i in p.vertices]; fs.append(v[::-1] if flip else v); ms.append(lut[min(p.material_index, len(lut) - 1)]); sm.append(p.use_smooth)
        off += n
    me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate(vs).tolist(), [], fs)
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', ms); me.polygons.foreach_set('use_smooth', sm); me.update()
    for o in objs: rm(o)
    return obj(name, me)

def xf(o, m):
    o.data.transform(m)
    if m.determinant() < 0: o.data.flip_normals()
    o.data.update(); return o
def move(o, x=0, y=0, z=0): return xf(o, Matrix.Translation((x, y, z)))
def rot(o, axis, deg, at=(0, 0, 0)):
    a = Vector(at); return xf(o, Matrix.Translation(a) @ Matrix.Rotation(deg * D2R, 4, axis if isinstance(axis, str) else Vector(axis)) @ Matrix.Translation(-a))
def scale(o, sx, sy, sz, at=(0, 0, 0)):
    a = Vector(at); return xf(o, Matrix.Translation(a) @ Matrix.Diagonal((sx, sy, sz, 1)) @ Matrix.Translation(-a))
def mirx(o): return xf(dup(o), Matrix.Diagonal((-1, 1, 1, 1)))
def both(o): return [o, mirx(o)]
def setmat(o, mat): o.data.materials.clear(); o.data.materials.append(M(mat)); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons)); return o

# ── 2D 외곽선 ─────────────────────────────────────────
def rp(pts, r=0, n=4):
    """모서리를 둥글린 다각형. 점 = (a, b) 또는 (a, b, 반지름)"""
    P = [(p[0], p[1], p[2] if len(p) > 2 else r) for p in pts]; out = []; N = len(P)
    for i in range(N):
        a, b, c = np.array(P[i - 1][:2], float), np.array(P[i][:2], float), np.array(P[(i + 1) % N][:2], float); R = P[i][2]
        if R <= 0: out.append(tuple(b)); continue
        u, v = a - b, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); u, v = u / lu, v / lv
        ang = math.acos(np.clip(u @ v, -1, 1)); 
        if ang > math.pi - 0.02: out.append(tuple(b)); continue
        t = min(R / math.tan(ang / 2), lu * 0.48, lv * 0.48); R2 = t * math.tan(ang / 2)
        p0, p1 = b + u * t, b + v * t; bis = (u + v) / np.linalg.norm(u + v); ctr = b + bis * (R2 / math.sin(ang / 2))
        a0 = math.atan2(*(p0 - ctr)[::-1]); a1 = math.atan2(*(p1 - ctr)[::-1]); d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        k = max(1, int(round(n * abs(d) / (math.pi / 2)))) if n > 1 else 1
        for j in range(k + 1): q = a0 + d * j / k; out.append((ctr[0] + R2 * math.cos(q), ctr[1] + R2 * math.sin(q)))
    return out
def area2(p): p = np.array(p); x, y = p[:, 0], p[:, 1]; return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
def ccw(p): return list(p) if area2(p) > 0 else list(p)[::-1]
def inset(pts, d):
    """꼭짓점 수를 지키며 안쪽으로 d 만큼 (반시계 방향 다각형)"""
    P = np.array(pts, float); N = len(P); out = []
    for i in range(N):
        a, b, c = P[i - 1], P[i], P[(i + 1) % N]; e0 = b - a; e1 = c - b; l0, l1 = np.linalg.norm(e0), np.linalg.norm(e1)
        if l0 < 1e-9 or l1 < 1e-9: out.append(tuple(b)); continue
        e0, e1 = e0 / l0, e1 / l1; n0, n1 = np.array([-e0[1], e0[0]]), np.array([-e1[1], e1[0]]); m = n0 + n1; L = np.linalg.norm(m)
        if L < 1e-6: out.append(tuple(b + n0 * d)); continue
        m /= L; k = d / max(0.35, m @ n0); out.append(tuple(b + m * k))
    return out
def rect(a0, b0, a1, b1, r=0, n=4): return rp([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], r, n)
def circ(ca, cb, r, n=24, a0=0): return [(ca + r * math.cos(a0 + 2 * math.pi * i / n), cb + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]
def stadium(a0, b0, a1, b1, r, n=8):
    """두 점 사이 둥근 막대"""
    d = np.array([a1 - a0, b1 - b0], float); L = np.linalg.norm(d); t = math.atan2(d[1], d[0]) if L > 0 else 0; o = []
    for i in range(n + 1): q = t - math.pi / 2 + math.pi * i / n; o.append((a1 + r * math.cos(q), b1 + r * math.sin(q)))
    for i in range(n + 1): q = t + math.pi / 2 + math.pi * i / n; o.append((a0 + r * math.cos(q), b0 + r * math.sin(q)))
    return o
def para(a0, a1, b0, b1, sl, r=0, n=3): return rp([(a0, b0), (a1, b0), (a1 + sl, b1), (a0 + sl, b1)], r, n)  # 기울어진 네모

# ── 3D 조각 ───────────────────────────────────────────
AX = {'x': lambda u, v, w: (w, u, v), 'y': lambda u, v, w: (u, w, v), 'z': lambda u, v, w: (u, v, w)}  # 돌출 축마다 (평면 u, v, 높이 w) → xyz
def prism(pts, w0, w1, mat='poly', ax='x', ch=0, ch0=None, name='prism', caps=True):
    """평면 도형을 축 방향으로 돌출. ch = 양 끝 면 모서리 깎기 (평면 안쪽으로). ax x: (y,z) · y: (x,z) · z: (x,y)"""
    P = ccw(pts); f = AX[ax]; c0 = ch if ch0 is None else ch0; rings = []
    def ring(p, w): rings.append([f(a, b, w) for a, b in p])
    ch_ = (ch, ch) if not isinstance(ch, tuple) else ch; c0_ = (c0, c0) if not isinstance(c0, tuple) else c0  # (면 안쪽으로, 축 방향으로)
    if c0_[0]: ring(inset(P, c0_[0]), w0); ring(P, w0 + c0_[1])
    else: ring(P, w0)
    if ch_[0]: ring(P, w1 - ch_[1]); ring(inset(P, ch_[0]), w1)
    else: ring(P, w1)
    return loft(rings, mat, name=name, caps=caps)
def loft(rings, mat='poly', name='loft', caps=True, closed=True):
    n = len(rings[0]); vs = [v for r in rings for v in r]; fs = []
    for k in range(len(rings) - 1):
        for i in range(n if closed else n - 1): j = (i + 1) % n; fs.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
    if caps: fs.append(tuple(range(n))[::-1]); fs.append(tuple((len(rings) - 1) * n + i for i in range(n)))
    return mesh(vs, fs, mat, name)
def box(x0, x1, y0, y1, z0, z1, mat='poly', ch=0, r=0, ax='x', name='box'):
    if ax == 'x': return prism(rect(y0, z0, y1, z1, r), x0, x1, mat, 'x', ch, name=name)
    if ax == 'y': return prism(rect(x0, z0, x1, z1, r), y0, y1, mat, 'y', ch, name=name)
    return prism(rect(x0, y0, x1, y1, r), z0, z1, mat, 'z', ch, name=name)
def lathe(prof, mat='steel', at=(0, 0), ax='y', seg=32, name='lathe', a0=0, caps=True):
    """회전체. prof = [(축 방향, 반지름)...], at = 축의 나머지 두 좌표 (ax y: (x,z) · x: (y,z) · z: (x,y))"""
    f = AX[ax]; rings = []
    for w, r in prof:
        r = max(r, 1e-3); rings.append([f(at[0] + r * math.cos(a0 + 2 * math.pi * i / seg), at[1] + r * math.sin(a0 + 2 * math.pi * i / seg), w) for i in range(seg)])
    return loft(rings, mat, name=name, caps=caps)
def tubeh(y0, y1, ro, ri, mat='steel', at=(0, 0), ax='y', seg=32, ch=0.4, name='tube'):
    """속이 빈 관 (양 끝 뚫림)"""
    p = [(y0 + ch, ro), (y1 - ch, ro), (y1, ro - ch), (y1, ri + ch * .5), (y1 - ch * .5, ri), (y0 + ch * .5, ri), (y0, ri + ch * .5), (y0, ro - ch)]
    f = AX[ax]; n = len(p); vs = []; fs = []
    for w, r in p: vs += [f(at[0] + r * math.cos(2 * math.pi * i / seg), at[1] + r * math.sin(2 * math.pi * i / seg), w) for i in range(seg)]
    for k in range(n):
        k2 = (k + 1) % n
        for i in range(seg): j = (i + 1) % seg; fs.append((k * seg + i, k * seg + j, k2 * seg + j, k2 * seg + i))
    return mesh(vs, fs, mat, name)
def rod(p0, p1, r, mat='steel', seg=16, ch=0.3, r1=None, name='rod'):
    a, b = Vector(p0), Vector(p1); L = (b - a).length; r1 = r if r1 is None else r1
    o = lathe([(0, r - ch), (ch, r), (L - ch, r1), (L, r1 - ch)] if ch else [(0, r), (L, r1)], mat, (0, 0), 'z', seg, name)
    return xf(o, Matrix.Translation(a) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
def ball(c, r, mat='steel', seg=16, sc=(1, 1, 1), name='ball'):
    pr = [(-r * math.cos(math.pi * i / (seg // 2)), r * math.sin(math.pi * i / (seg // 2))) for i in range(seg // 2 + 1)]
    o = lathe(pr, mat, (0, 0), 'z', seg, name, caps=True); weld(o, 2e-2 * r); return xf(o, Matrix.Translation(c) @ Matrix.Diagonal((*sc, 1)))
def torus(c, R, r, mat='steel', ax='y', seg=32, rs=8, name='torus'):
    f = AX[ax]; vs, fs = [], []; ca = {'x': (c[1], c[2], c[0]), 'y': (c[0], c[2], c[1]), 'z': (c[0], c[1], c[2])}[ax]
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(rs): b = 2 * math.pi * j / rs; q = R + r * math.cos(b); vs.append(f(ca[0] + q * math.cos(a), ca[1] + q * math.sin(a), ca[2] + r * math.sin(b)))
    for i in range(seg):
        for j in range(rs): i2, j2 = (i + 1) % seg, (j + 1) % rs; fs.append((i * rs + j, i2 * rs + j, i2 * rs + j2, i * rs + j2))
    return mesh(vs, fs, mat, name)
def catmull(pts, n=6):
    P = [np.array(p, float) for p in pts]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(P) - 2):
        for k in range(n): t = k / n; a, b, c, d = P[i - 1:i + 3]; o.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(P[-2]); return o
def sweep(path, prof, mat='rub', name='sweep', up=(0, 0, 1), closed=False, caps=True, sc=None):
    """단면 prof [(a,b)] 를 경로를 따라 훑음"""
    P = [Vector(p) for p in path]; n = len(P); rings = []; u0 = Vector(up)
    for i, p in enumerate(P):
        t = ((P[(i + 1) % n] - P[i - 1]) if closed else (P[min(i + 1, n - 1)] - P[max(i - 1, 0)])).normalized(); s = t.cross(u0)
        if s.length < 1e-4: s = t.cross(Vector((1, 0, 0)))
        s.normalize(); v = s.cross(t).normalized(); k = sc[i] if sc else 1
        rings.append([tuple(p + s * a * k + v * b * k) for a, b in prof])
    if closed: rings.append(rings[0]); o = loft(rings, mat, name, caps=False); weld(o, 1e-4); return o
    return loft(rings, mat, name, caps=caps)
def cable(pts, r, mat='rub', seg=8, n=6, name='cable'): return sweep(catmull(pts, n), circ(0, 0, r, seg), mat, name)
def weld(o, d=1e-3):
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=d); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); o.data.update(); return o

# ── 자르기·합치기·모서리 ───────────────────────────────
def boolean(o, others, op='DIFFERENCE', solver='MANIFOLD'):
    if not isinstance(others, (list, tuple)): others = [others]
    for c in others:
        m = o.modifiers.new('b', 'BOOLEAN'); m.operation = op; m.object = c; m.solver = solver
        m.material_mode = 'TRANSFER'
        me = evalmesh(o); ok = len(me.polygons) > 0
        if not ok and solver == 'MANIFOLD': m.solver = 'EXACT'; bpy.data.meshes.remove(me); me = evalmesh(o); ok = len(me.polygons) > 0
        if not ok: print('  ! 불리언 결과가 비었음', o.name, c.name); bpy.data.meshes.remove(me); o.modifiers.clear(); continue
        old = o.data; o.modifiers.clear(); o.data = me
        if old.users == 0: bpy.data.meshes.remove(old)
    rm(*others); clean(o); return o
def cut(o, *cs): return boolean(o, [c for x in cs for c in (x if isinstance(x, (list, tuple)) else [x])])
def isect(o, *cs): return boolean(o, list(cs), 'INTERSECT')
def union(o, *cs): return boolean(o, list(cs), 'UNION')
def bad_ngons(me, ex=0):
    """테두리가 꼬여 엉뚱하게 채워지는 다각형 찾기: 삼각형 넓이 합 ≠ 테두리로 잰 넓이 → [(법선, 평면 거리, 작은 끝, 큰 끝)]"""
    me.calc_loop_triangles(); n = len(me.polygons)
    if not n: return []
    k = len(me.loop_triangles); lt = np.empty(k, np.int32); me.loop_triangles.foreach_get('polygon_index', lt); ar = np.empty(k, np.float32); me.loop_triangles.foreach_get('area', ar); T = np.bincount(lt, ar, n); out = []
    for f in me.polygons:
        if len(f.vertices) < 5: continue
        P = np.array([me.vertices[i].co[:] for i in f.vertices]); c = P - P.mean(0); N = np.cross(c, np.roll(c, -1, 0)).sum(0) / 2; A = np.linalg.norm(N)
        if abs(T[f.index] - A) > max(2e-3 * A, 4e-3): N = N / (A + 1e-12); out.append((N, float((P @ N).mean()), P.min(0), P.max(0)))
    return out
def clean(o, ang=0.6):
    """이어진 평면을 한 면으로. 꼬인 면이 생기면 그 자리만 합치지 않고 다시"""
    # 합친 큰 면에 dissolve_degenerate 를 쓰면 면이 접혀 구멍이 나므로 쓰지 않음 (맹호 옆구리)
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=4e-3); m0 = bpy.data.meshes.new('c0'); b.to_mesh(m0); b.free(); keep = set(); E = None
    for it in range(5):
        b = bmesh.new(); b.from_mesh(m0); b.edges.ensure_lookup_table(); ed = [e for e in b.edges if e.index not in keep] if keep else b.edges; vs = [v for v in b.verts if not any(e.index in keep for e in v.link_edges)] if keep else b.verts
        bmesh.ops.dissolve_limit(b, angle_limit=ang * D2R, verts=vs, edges=ed, delimit={'MATERIAL'}); b.to_mesh(o.data); b.free(); o.data.update(); bad = bad_ngons(o.data)
        if not bad: break
        if E is None:
            V = np.empty(len(m0.vertices) * 3, np.float32); m0.vertices.foreach_get('co', V); V = V.reshape(-1, 3); E = np.empty(len(m0.edges) * 2, np.int32); m0.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
        n0 = len(keep)
        for N, d, lo, hi in bad:
            ok = (np.abs(V @ N - d) < .06 + .05 * it) & (V > lo - .05).all(1) & (V < hi + .05).all(1); keep.update(np.nonzero(ok[E[:, 0]] & ok[E[:, 1]])[0].tolist())
        if len(keep) == n0: break
    bpy.data.meshes.remove(m0); return o
def bevel(o, w=0.6, seg=1, ang=28, prof=0.6, vg=None):
    m = o.modifiers.new('bv', 'BEVEL'); m.width = w; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = ang * D2R; m.profile = prof; m.use_clamp_overlap = True; m.miter_outer = 'MITER_ARC' if seg > 1 else 'MITER_SHARP'; m.harden_normals = False
    return apply(o)
def subsurf(o, n=2, crease=None):
    if crease is not None:
        b = bmesh.new(); b.from_mesh(o.data); lay = b.edges.layers.float.get('crease_edge') or b.edges.layers.float.new('crease_edge')
        for e in b.edges: e[lay] = 1.0 if len(e.link_faces) == 2 and e.calc_face_angle(0) > crease * D2R else 0
        b.to_mesh(o.data); b.free()
    m = o.modifiers.new('ss', 'SUBSURF'); m.levels = n; m.render_levels = n; return apply(o)

# ── 담기: 뼈와 역할마다 모음 ─────────────────────────────
class Part:
    """with Part('mag'): add(...)   ·  add(o, bone='slide', cat='irons')"""
    cur = ('root', 'body')
    def __init__(s, bone='root', cat='body'): s.k = (bone, cat)
    def __enter__(s): s.old = Part.cur; Part.cur = s.k; return s
    def __exit__(s, *a): Part.cur = s.old
def flat(os):
    for o in os:
        if isinstance(o, (list, tuple)): yield from flat(o)
        elif o is not None: yield o
def add(*os, bone=None, cat=None, bv=None, seg=1):
    k = (bone or Part.cur[0], cat or Part.cur[1]); L = GROUPS.setdefault(k, [])
    r = []
    for o in flat(os):
        if bv: bevel(o, bv, seg)
        r.append(o)
        if o not in L: L.append(o)  # 같은 조각을 두 번 넣으면 합칠 때 깨짐
    return r[0] if len(r) == 1 else r
def addf(o, bone=None, cat=None): FLOATS.setdefault((bone or Part.cur[0], cat or Part.cur[1]), []).append(o); return o
def glow(o, name='glow', mat='glow_acc', bone=None, cat=None): GLOWS.append((bone or Part.cur[0], cat or Part.cur[1], name, o, mat)); return o

# ── 얹는 디테일 (표면에 씌움) ─────────────────────────────
SIDES = {  # 바깥 방향, 평면 u, v 축
    'L': ((-1, 0, 0), (0, 1, 0), (0, 0, 1)), 'R': ((1, 0, 0), (0, 1, 0), (0, 0, 1)), 'T': ((0, 0, 1), (0, 1, 0), (1, 0, 0)), 'B': ((0, 0, -1), (0, 1, 0), (1, 0, 0)),
    'F': ((0, 1, 0), (1, 0, 0), (0, 0, 1)), 'K': ((0, -1, 0), (1, 0, 0), (0, 0, 1)) }
OFF = 0.5  # 표면 위로 띄우는 높이
FAR = 400  # 씌울 표면을 찾기 시작하는 거리 (큰 물체는 키움)
_bvh = {}
def surf(key):
    """지금까지 담은 조각들의 표면 (씌울 때 씀)"""
    n = len(GROUPS.get(key, ())); c = _bvh.get(key)
    if c and c[0] == n and c[1] is GROUPS: return c[2]
    V, F = [], []; off = 0
    for o in GROUPS.get(key, ()):
        me = o.data; V += [v.co[:] for v in me.vertices]; F += [[i + off for i in p.vertices] for p in me.polygons]; off += len(me.vertices)
    t = BVHTree.FromPolygons(V, F, epsilon=0.0); _bvh[key] = (n, GROUPS, t); return t
class Side:
    """표면 한쪽. s = 'L'·'R'·'T'·'B'·'F'·'K' 또는 (바깥, u축, v축). o = 기준점 (u, v 가 0 인 자리)"""
    def __init__(s, side, key=None, at=None, flat=None, miss=None, o=(0, 0, 0)):
        n, u, v = SIDES[side] if isinstance(side, str) else side; s.n, s.u, s.v = Vector(n).normalized(), Vector(u).normalized(), Vector(v).normalized(); s.o = Vector(o); s.key = key or Part.cur; s.flat = flat; s.name = side if isinstance(side, str) else 'X'
        s.t = surf(s.key) if flat is None else None; s.last = 0.0
    def h(s, a, b):
        if s.flat is not None: return s.flat
        o = s.o + s.u * a + s.v * b + s.n * FAR; r = s.t.ray_cast(o, -s.n)
        if r[0] is None: return s.last
        s.last = (r[0] - s.o).dot(s.n); return s.last
    def P(s, a, b, h=0): return s.o + s.u * a + s.v * b + s.n * (s.h(a, b) + OFF + h)
def sd(side, **k): return side if isinstance(side, Side) else Side(side, **k)
def _dens(poly, step, closed=True):
    o = []; n = len(poly)
    for i in range(n if closed else n - 1):
        a, b = np.array(poly[i], float), np.array(poly[(i + 1) % n], float); k = max(1, int(math.ceil(np.linalg.norm(b - a) / step)))
        for j in range(k): o.append(tuple(a + (b - a) * j / k))
    if not closed: o.append(tuple(poly[-1]))
    return o
def fgroove(side, pts, w=0.8, d=0.42, r=0, closed=False, mat='seam', step=4, wall=0.3):
    """판금 이음 홈: 폭 w, 깊이 d"""
    s = sd(side); P = rp(pts, r, 3) if r and closed else (rp2(pts, r) if r else list(pts)); P = _dens(P, step, closed); n = len(P); rings = []
    for i in range(n):
        a = np.array(P[i - 1] if closed or i else P[0], float); b = np.array(P[i], float); c = np.array(P[(i + 1) % n] if closed or i < n - 1 else P[-1], float)
        t0 = b - a; t1 = c - b; l0, l1 = np.linalg.norm(t0), np.linalg.norm(t1); t0 = t0 / l0 if l0 > 1e-9 else t1 / l1; t1 = t1 / l1 if l1 > 1e-9 else t0
        m = t0 + t1; m /= max(1e-9, np.linalg.norm(m)); nn = np.array([-m[1], m[0]]); k = 1 / max(0.45, abs(nn @ np.array([-t0[1], t0[0]])))
        h = [(-w / 2 - 0.05, 0), (-w / 2, 0), (-w / 2 + w * wall, -d), (w / 2 - w * wall, -d), (w / 2, 0), (w / 2 + 0.05, 0)]
        rings.append([tuple(s.P(*(b + nn * q * k), hh)) for q, hh in h])
    if closed: rings.append(rings[0])
    o = loft(rings, mat, 'groove', caps=False, closed=False); _out(o, s); return addf(o, *s.key)
def rp2(pts, r, n=4):
    """열린 꺾은선의 모서리 둥글리기"""
    if len(pts) < 3: return list(pts)
    q = rp([pts[0]] + list(pts[1:-1]) + [pts[-1]], 0); out = [tuple(pts[0][:2])]
    for i in range(1, len(pts) - 1):
        t = rp([pts[i - 1][:2], (*pts[i][:2], r), pts[i + 1][:2]], 0, n); out += t[1:-1]
    out.append(tuple(pts[-1][:2])); return out
def _out(o, s):
    """면이 바깥(s.n)을 보게"""
    me = o.data; a = sum((p.normal.dot(s.n) * p.area) for p in me.polygons)
    if a < 0: me.flip_normals(); me.update()
def _face2d(poly, holes=()):
    """2D 다각형(구멍 가능) → 삼각형"""
    from mathutils.geometry import tessellate_polygon
    L = [[Vector((p[0], p[1], 0)) for p in poly]] + [[Vector((p[0], p[1], 0)) for p in h] for h in holes]
    return [v for r in L for v in r], tessellate_polygon(L)
def fplate(side, poly, h=0.35, ch=0.35, mat='cer', step=6, r=0):
    """살짝 올라온 판 (h>0) 또는 파인 자리 (h<0)"""
    s = sd(side); P = ccw(rp(poly, r, 3) if r else poly); P = _dens(P, step); I = inset(P, ch); H0 = 0; H1 = h
    if h > 0: H0, H1 = -OFF * 0.9, h - OFF * 0.45  # 판: 가장자리가 표면까지 내려옴
    vs = [s.P(*p, H0) for p in P] + [s.P(*p, H1) for p in I]; n = len(P); fs = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    V, T = _face2d(I); fs += [tuple(n + i for i in t) for t in T]
    o = mesh(vs, fs, mat, 'plate'); _out(o, s); return addf(o, *s.key)
def fflat(side, poly, mat='acc', h=-0.32, step=8, holes=()):
    """색만 다른 납작한 도형 (스텐실·줄무늬)"""
    s = sd(side); P = _dens(poly, step); H = [_dens(q, step) for q in holes]; V, T = _face2d(P, H)
    o = mesh([s.P(v.x, v.y, h) for v in V], T, mat, 'flat'); _out(o, s); return addf(o, *s.key)
def fring(side, u, v, prof, mat='steel', seg=20, a0=0, close=True):
    """평면 위 회전 단면 prof = [(반지름, 높이)...] (나사·리벳·구멍)"""
    s = sd(side); hs = s.h(u, v); base = s.o + s.u * u + s.v * v + s.n * (hs + OFF); vs, fs = [], []
    for r, h in prof:
        for i in range(seg): a = a0 + 2 * math.pi * i / seg; vs.append(base + s.u * (r * math.cos(a)) + s.v * (r * math.sin(a)) + s.n * h)
    for k in range(len(prof) - 1):
        for i in range(seg): j = (i + 1) % seg; fs.append((k * seg + i, k * seg + j, (k + 1) * seg + j, (k + 1) * seg + i))
    if close: fs.append(tuple((len(prof) - 1) * seg + i for i in range(seg)))
    o = mesh(vs, fs, mat, 'ring'); _out(o, s); return o, s, base
def fscrew(side, u, v, r=2.2, kind='hex', mat='steel', seat=True):
    """나사 머리: hex 육각 렌치 · torx · slot 일자 · pin 핀 · rivet 리벳"""
    s = sd(side)
    if seat: o, _, _ = fring(s, u, v, [(r * 1.35, 0), (r * 1.12, -0.4), (r * 1.0, -0.4)], 'seam', 20, close=False); addf(o, *s.key)
    if kind == 'rivet': o, _, _ = fring(s, u, v, [(r, -0.4), (r * .92, -0.12), (r * .7, 0.05), (r * .35, 0.14)], mat, 18); return addf(o, *s.key)
    if kind == 'pin': o, _, _ = fring(s, u, v, [(r, -0.4), (r * .98, -0.1), (r * .84, 0.05), (r * .4, 0.05), (r * .3, -0.12)], mat, 18); return addf(o, *s.key)
    q = r * 0.52; rim, _, base = fring(s, u, v, [(r, -0.4), (r * .97, -0.02), (r * .84, 0.1), (r * .66, 0.1)], mat, 24, close=False); addf(rim, *s.key)
    # 소켓: 육각·별·일자 모양을 판 가운데에 파냄
    a0 = (u * 13.7 + v * 7.3) % 1.0
    if kind == 'hex': sh = [(q * math.cos(a0 + math.pi * i / 3), q * math.sin(a0 + math.pi * i / 3)) for i in range(6)]
    elif kind == 'torx': sh = [((q * (1.12 if i % 2 == 0 else 0.74)) * math.cos(a0 + math.pi * i / 6), (q * (1.12 if i % 2 == 0 else 0.74)) * math.sin(a0 + math.pi * i / 6)) for i in range(12)]
    else: c, t = math.cos(a0), math.sin(a0); w = r * .13; L = r * .62; sh = [(c * L - t * w, t * L + c * w), (-c * L - t * w, -t * L + c * w), (-c * L + t * w, -t * L - c * w), (c * L + t * w, t * L - c * w)]
    ring = [(r * .66 * math.cos(2 * math.pi * i / 24), r * .66 * math.sin(2 * math.pi * i / 24)) for i in range(24)]
    V, T = _face2d(ring, [ccw(sh)[::-1]]); vs = [base + s.u * p.x + s.v * p.y + s.n * 0.1 for p in V]; o = mesh(vs, T, mat, 'head'); _out(o, s); addf(o, *s.key)
    sh = ccw(sh); n = len(sh); si = inset(sh, r * .05); vs = [base + s.u * a + s.v * b + s.n * 0.1 for a, b in sh] + [base + s.u * a + s.v * b - s.n * 0.38 for a, b in si]
    o = mesh(vs, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(n + i for i in range(n))], 'dark', 'sock'); _out(o, s); return addf(o, *s.key)
def fvent(side, u0, v0, u1, v1, r, mat='dark', d=0.45, n=8):
    """긴 구멍처럼 보이는 파인 자리"""
    return fplate(side, stadium(u0, v0, u1, v1, r, n), -d, min(r * .35, .5), mat, step=5)
def fserr(side, u0, u1, v0, v1, n, sl=0, w=None, d=0.42, mat='same', step=6):
    """손으로 당기는 톱니 홈"""
    p = (u1 - u0) / n; w = w or p * .55
    for i in range(n): a = u0 + p * (i + .5); fgroove(side, [(a, v0), (a + sl, v1)], w, d, mat='seam' if mat == 'same' else mat, step=step, wall=.34)
FONTS = {}
def font(name):
    if name not in FONTS or FONTS[name] is None:
        FONTS[name] = bpy.data.fonts.load(name)
    try: FONTS[name].name
    except ReferenceError: FONTS[name] = bpy.data.fonts.load(name)
    return FONTS[name]
FDIR = os.environ.get('SC2_FONTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts'))
def ftext(side, txt, u, v, h, mat='ink', fnt='ChakraPetch', align='CENTER', ang=0, sp=1.0, raise_=0, wsc=1.0):
    """글자. h = 대문자 높이(mm). raise_ > 0 이면 도드라지게"""
    s = sd(side); c = bpy.data.curves.new('t', 'FONT'); c.body = txt; c.font = font(f'{FDIR}/{fnt}.ttf'); c.size = h / 0.7; c.align_x = align; c.align_y = 'CENTER'; c.space_character = sp; c.resolution_u = 3
    if raise_: c.extrude = raise_ / 2; c.bevel_depth = min(0.12, h * .03); c.bevel_resolution = 0
    o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); bpy.data.curves.remove(c)
    if h > 3.5 and not raise_:   # 큰 글자는 잘게 나눠 굽은 면을 따라 휘게 함 (안 그러면 가운데가 면 속에 묻힘)
        b = bmesh.new(); b.from_mesh(me)
        for ax, st in ((1, 1.2), (0, 3.0)):
            A = [v.co[ax] for v in b.verts]
            for q in np.arange(min(A) + st, max(A), st): bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=[q if i == ax else 0 for i in range(3)], plane_no=[float(i == ax) for i in range(3)], dist=1e-4)
        b.to_mesh(me); b.free()
    fl = -1 if s.name in ('L', 'F') else 1; ca, sa = math.cos(ang * D2R), math.sin(ang * D2R)
    for p in me.vertices:
        x, y, z = p.co; x *= wsc; a, b = x * ca - y * sa, x * sa + y * ca; q = s.P(u + a * fl, v + b, -0.3 + (z + raise_ / 2 if raise_ else 0)); p.co = q
    me.materials.clear(); me.materials.append(M(mat)); me.update(); o = obj('text', me); _out(o, s) if not raise_ else fixnormals(o); return addf(o, *s.key)
def glowline(side, pts, w=1.1, name='glow', mat='glow_acc', lift=0.12, chan=True, r=0, step=5, d=0.4):
    """발광선: 홈을 파고 그 안에 얇은 빛 띠"""
    s = sd(side); P = rp2(pts, r) if r else list(pts)
    if chan: fgroove(s, P, w * 2.0, d, mat='dark', step=step, wall=.22)
    Q = _dens(P, step, False); rings = []
    for i, p in enumerate(Q):
        a, b = np.array(Q[max(0, i - 1)]), np.array(Q[min(len(Q) - 1, i + 1)]); t = b - a; t /= np.linalg.norm(t); nn = np.array([-t[1], t[0]]); c = np.array(p); row = []
        for q, hh in ((-w / 2, 0), (-w / 2 + .15, lift), (w / 2 - .15, lift), (w / 2, 0)): row.append(tuple(s.P(*(c + nn * q), hh - OFF)))
        rings.append(row)
    o = loft(rings, 'x', 'glow', caps=False, closed=False); _out(o, s); return glow(o, name, mat, *s.key)
