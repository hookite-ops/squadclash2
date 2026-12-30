// SQUAD CLASH 2 — 맵 소품: Blender 로 만든 모델(assets/props/<묶음>.glb)을 불러와 같은 것끼리 한 번에 그린다 (인스턴스)
// 묶음 하나 = 텍스처 한 벌. 노드 이름 = 소품 이름, 이름 끝에 @lo 가 붙은 것은 멀리·낮은 화질용. 꼭짓점 색: rgb = 스스로 빛나는 색, a = 인스턴스 색을 입힐 곳
import * as THREE from './vendor/three.module.js';
import { GLTFLoader } from './vendor/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from './vendor/addons/libs/meshopt_decoder.module.js';

const SETS = new Map(), P = new THREE.Vector3();
function unpack(src, M) { // 압축(정수) 자리값을 실수로 풂
  const a = src.attributes, n = a.position.count, g = new THREE.BufferGeometry(), pos = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { P.fromBufferAttribute(a.position, i).applyMatrix4(M); pos[i * 3] = P.x; pos[i * 3 + 1] = P.y; pos[i * 3 + 2] = P.z; }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', a.normal); g.setAttribute('uv', a.uv); if (a.color) g.setAttribute('pm', a.color); g.setIndex(src.index); g.computeBoundingSphere(); g.computeBoundingBox();
  return g;
}
function loadSet(id) {
  if (SETS.has(id)) return SETS.get(id);
  const ld = new GLTFLoader(); ld.setMeshoptDecoder(MeshoptDecoder);
  const pr = ld.loadAsync(`assets/props/${id}.glb`).then((g) => {
    const S = { geo: {}, tex: null, id };
    g.scene.updateMatrixWorld(true);
    g.scene.traverse((o) => {
      if (!o.isMesh) return;
      if (!S.tex) { const m = o.material; S.tex = { map: m.map, orm: m.roughnessMap, nrm: m.normalMap }; for (const k in S.tex) if (S.tex[k]) S.tex[k].anisotropy = 4; }
      S.geo[o.name] = unpack(o.geometry, o.matrixWorld);
    });
    return S;
  }).catch((e) => { console.warn('소품을 못 불러옴', id, e); SETS.delete(id); return null; });
  SETS.set(id, pr); return pr;
}
function patch(m, U) { // 인스턴스 색은 도장면에만, 불빛은 꼭짓점 색으로
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uGlow = U.glow;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 pm;\nvarying vec3 vPm;')
      .replace('#include <color_vertex>', '#include <color_vertex>\n\tvPm = pm.rgb;\n\t#ifdef USE_INSTANCING_COLOR\n\t\tvColor.rgb = mix( vec3( 1.0 ), vColor.rgb, pm.a );\n\t#endif');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vPm;\nuniform float uGlow;')
      .replace('#include <map_fragment>', '#include <map_fragment>\n\tdiffuseColor.rgb *= 1.0 - step( 0.004, max( vPm.r, max( vPm.g, vPm.b ) ) );')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n\ttotalEmissiveRadiance += vPm * uGlow;');
  };
  m.customProgramCacheKey = () => 'prop';
  return m;
}
const half = new Map(); // 텍스처 절반 크기 사본 (화질 '중간')
function shrink(t, k) {
  if (!t || k >= 1) return t;
  const key = t.uuid + k; if (half.has(key)) return half.get(key);
  const im = t.image, cv = document.createElement('canvas'); cv.width = Math.max(1, im.width * k); cv.height = Math.max(1, im.height * k); cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height);
  const n = t.clone(); n.source = new THREE.Source(cv); n.needsUpdate = true; half.set(key, n); return n;
}

const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), C = new THREE.Color();
export class PropLayer {
  // o: { group, renderer, quality: low|mid|high, env, shadows, glow, onReady(메시들), cull(메시, x, z, 거리), chunk: 구역 크기 m (0 = 맵 통째로) }
  constructor(o) { this.o = o; this.list = new Map(); this.meshes = []; this.mats = []; this.dead = false; this.from = null; this.src = new Map(); this.ready = new Promise((ok) => { this.done = ok; }); }
  // set 묶음의 name 을 (x, y, z) 에 세움. ry 회전, s 크기 [x, y, z], tint 0xRRGGBB, far 보이는 거리
  put(set, name, x, y, z, ry = 0, s = 1, tint = null, far = 0) {
    const e = [x, y, z, ry, s, tint], k = set + '/' + name + (this.o.chunk ? '/' + Math.floor(x / this.o.chunk) + ',' + Math.floor(z / this.o.chunk) : '');
    if (!this.list.has(k)) this.list.set(k, { set, name, far, at: [] });
    this.list.get(k).at.push(e);
    if (this.from) { if (!this.src.has(set)) this.src.set(set, new Set()); this.src.get(set).add(this.from); }
  }
  commit() {
    const sets = new Set([...this.list.values()].map((e) => e.set)); let left = sets.size;
    for (const id of sets) loadSet(id).then((S) => {
      if (this.dead) return;
      if (S) this.build(S); else this.plain(this.src.get(id));
      if (--left === 0) this.finish();
    });
    if (!left) this.finish();
  }
  finish() { this.done(this.meshes); if (this.o.onReady) this.o.onReady(this.meshes); }
  plain(boxes) { // 모델을 못 받았을 때: 부딪히는데 안 보이는 물체가 없도록 민무늬 상자라도 세움
    if (!boxes || !boxes.size) return;
    const m = new THREE.MeshLambertMaterial({ color: 0x9aa4ae }), im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), m, boxes.size); let i = 0; Q.identity();
    for (const b of boxes) im.setMatrixAt(i++, M.compose(V.set((b.min[0] + b.max[0]) / 2, (b.min[1] + b.max[1]) / 2, (b.min[2] + b.max[2]) / 2), Q, Sc.set(b.max[0] - b.min[0], b.max[1] - b.min[1], b.max[2] - b.min[2])));
    im.castShadow = im.receiveShadow = !!this.o.shadows; im.computeBoundingSphere(); this.o.group.add(im); this.meshes.push(im); this.mats.push(m); if (this.o.shadows) this.o.renderer.shadowMap.needsUpdate = true;
  }
  build(S) {
    const { quality: q, env, shadows, group } = this.o, low = q === 'low', k = q === 'high' ? 1 : 0.5, T = S.tex, U = { glow: { value: this.o.glow || 1 } };
    const map = shrink(T.map, k), orm = shrink(T.orm, k);
    const m = patch(low ? new THREE.MeshLambertMaterial({ map, aoMap: orm }) : new THREE.MeshStandardMaterial({ map, aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, normalMap: shrink(T.nrm, k), envMap: env || null, envMapIntensity: this.o.envK || 0.9 }), U);
    this.mats.push(m);
    for (const e of this.list.values()) {
      if (e.set !== S.id) continue;
      const geo = (low && S.geo[e.name + '@lo']) || S.geo[e.name]; if (!geo) { console.warn('없는 소품', S.id, e.name); continue; }
      const im = new THREE.InstancedMesh(geo, m, e.at.length), tinted = e.at.some((a) => a[5] !== null); let cx = 0, cz = 0;
      e.at.forEach(([x, y, z, ry, s, tint], i) => { Q.setFromAxisAngle(UP, ry); V.set(x, y, z); if (typeof s === 'number') Sc.setScalar(s); else Sc.set(s[0], s[1], s[2]); im.setMatrixAt(i, M.compose(V, Q, Sc)); if (tinted) im.setColorAt(i, C.setHex(tint === null ? 0xffffff : tint)); cx += x; cz += z; });
      im.castShadow = im.receiveShadow = !!shadows; im.computeBoundingSphere(); group.add(im); this.meshes.push(im);
      if (this.o.cull) this.o.cull(im, cx / e.at.length, cz / e.at.length, e.far);
    }
    if (shadows) this.o.renderer.shadowMap.needsUpdate = true;
  }
  dispose() { this.dead = true; for (const im of this.meshes) { im.parent && im.parent.remove(im); im.dispose(); } for (const m of this.mats) m.dispose(); this.meshes = []; }
}
