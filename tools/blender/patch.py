# 구운 무기의 장착점·조준선·크기를 게임 표(guns.js 의 FIT, attach.js 의 MOUNT)에 적어 넣음
# python3 patch.py <구운 폴더> id...
import sys, json, re, os, numpy as np, struct
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/'); out = sys.argv[1]
def table(f, name):
    s = open(P + f).read(); m = re.search(r'export const ' + name + r' = (\{.*?\});\n', s); return s, m, json.loads(m.group(1))
def bounds(p):
    b = open(p, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); mn, mx = [], []
    for nd in j['nodes']:
        if 'mesh' in nd and nd['name'].split('|')[0] in ('root', 'mag', 'slide', 'bolt', 'pump', 'barrels', 'cyl', 'bipod', 'cover', 'hammer', 'lever', 'magrel', 'charging', 'dust'):
            for q in j['meshes'][nd['mesh']]['primitives']: a = j['accessors'][q['attributes']['POSITION']]; mn.append(a['min']); mx.append(a['max'])
    return [round(v / 1000, 4) for v in np.min(mn, 0)], [round(v / 1000, 4) for v in np.max(mx, 0)]
s1, m1, F = table('guns.js', 'FIT'); s2, m2, MT = table('attach.js', 'MOUNT')
for id in sys.argv[2:]:
    I = json.load(open(f'{out}/{id}.json')); F[id]['min'], F[id]['max'] = bounds(f'{out}/{id}_mesh.glb')
    for k, v in I.get('mount', {}).items():
        if v is None: MT[id].pop(k, None)
        else: MT[id][k] = {**MT[id][k], **v} if isinstance(v, dict) and isinstance(MT[id].get(k), dict) and k != 'sight' else v
    if I.get('acc') and id in MT: MT[id]['acc'] = I['acc']
    F[id].update(I.get('fit', {})); 
    if 'muzzle' not in I.get('fit', {}) and id in MT: F[id]['muzzle'] = [0, MT[id]['muz']['end'], MT[id]['muz']['z']]
J = lambda o: json.dumps(o, separators=(',', ':'))
open(P + 'guns.js', 'w').write(s1[:m1.start(1)] + J(F) + s1[m1.end(1):]); open(P + 'attach.js', 'w').write(s2[:m2.start(1)] + J(MT) + s2[m2.end(1):]); print('표 갱신', *sys.argv[2:])
