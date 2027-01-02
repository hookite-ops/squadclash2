// SQUAD CLASH 2 — 맵 소품: Blender 로 만든 모델(assets/props/<묶음>.glb)을 불러와 같은 것끼리 한 번에 그린다 (인스턴스)
// 묶음 하나 = 텍스처 한 벌. 노드 이름 = 소품 이름, 이름 끝에 @lo 가 붙은 것은 멀리·낮은 화질용. 꼭짓점 색: rgb = 스스로 빛나는 색, a = 인스턴스 색을 입힐 곳 (불빛에도 입힘: 창문·간판)
import * as THREE from './engine/three.module.js';
import { GLTFLoader } from './engine/addons/loaders/GLTFLoader.js';
import { sturdy } from './retry.js';
import { MeshoptDecoder } from './engine/addons/libs/meshopt_decoder.module.js';

const SETS = new Map(), P = new THREE.Vector3();
function unpack(src, M) { // 압축(정수) 자리값을 실수로 풂
  const a = src.attributes, n = a.position.count, g = new THREE.BufferGeometry(), pos = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { P.fromBufferAttribute(a.position, i).applyMatrix4(M); pos[i * 3] = P.x; pos[i * 3 + 1] = P.y; pos[i * 3 + 2] = P.z; }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', a.normal); g.setAttribute('uv', a.uv); if (a.color) g.setAttribute('pm', a.color); g.setIndex(src.index); g.computeBoundingSphere(); g.computeBoundingBox();
  return g;
}
export function loadSet(id) {
  if (SETS.has(id)) return SETS.get(id);
  const ld = sturdy(new GLTFLoader()); ld.setMeshoptDecoder(MeshoptDecoder);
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
      .replace('#include <color_vertex>', '#include <color_vertex>\n\tvPm = pm.rgb;\n\t#ifdef USE_INSTANCING_COLOR\n\t\tvPm *= mix( vec3( 1.0 ), instanceColor.rgb, pm.a );\n\t\tvColor.rgb = mix( vec3( 1.0 ), vColor.rgb, pm.a );\n\t#endif');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vPm;\nuniform float uGlow;')
      .replace('#include <map_fragment>', '#include <map_fragment>\n\tdiffuseColor.rgb *= 1.0 - step( 0.004, max( vPm.r, max( vPm.g, vPm.b ) ) );')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n\ttotalEmissiveRadiance += vPm * uGlow;');
  };
  m.customProgramCacheKey = () => 'prop';
  return m;
}
function patchLeaf(m, U) { // 나무·풀. 꼭짓점 색 = (그늘, 줄기 흔들림, 잎 팔랑임, 인스턴스 색). 잎은 뒷면도 같은 쪽 법선으로 둥글게, 해를 등지면 빛이 비쳐 밝아짐
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uWind = U.wind;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 pm;\nvarying vec2 vLf;\nuniform float uWind;')
      .replace('#include <color_vertex>', '#include <color_vertex>\n\tvLf = pm.ra;\n\t#ifdef USE_INSTANCING_COLOR\n\t\tvColor.rgb = mix( vec3( 1.0 ), vColor.rgb, pm.a );\n\t#endif')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
	#ifdef USE_INSTANCING
	{
		float ph = instanceMatrix[ 3 ].x * 0.35 + instanceMatrix[ 3 ].z * 0.27, sw = sin( uWind * 1.7 + ph ) + 0.5 * sin( uWind * 2.9 + ph * 1.7 );
		transformed.xz += vec2( 0.25, 0.15 ) * sw * pm.g;
		transformed += objectNormal * sin( uWind * 4.3 + ph + position.x * 2.1 + position.z * 1.7 ) * pm.b * 0.03;
	}
	#endif`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vLf;')
      .replace('#include <map_fragment>', '#include <map_fragment>\n\t{ vec2 q = vMapUv * 2048.0, a = dFdx( q ), b = dFdy( q ); diffuseColor.a *= 1.0 + 0.25 * clamp( 0.5 * log2( max( dot( a, a ), dot( b, b ) ) ), 0.0, 5.0 ); }\n\tdiffuseColor.rgb *= vLf.x;')
      .replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0', '1.0'))
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n\t#if NUM_DIR_LIGHTS > 0\n\t\treflectedLight.directDiffuse += diffuseColor.rgb * directionalLights[ 0 ].color * vLf.y * ( 0.05 + 0.30 * pow( saturate( - dot( normalize( vViewPosition ), directionalLights[ 0 ].direction ) ), 3.0 ) );\n\t#endif');
  };
  m.customProgramCacheKey = () => 'leaf';
  return m;
}
const half = new Map(); // 텍스처 절반 크기 사본 (화질 '중간')
export function shrink(t, k) { // k 배로 줄인 텍스처 (같은 것은 한 번만 만듦)
  if (!t || k >= 1) return t;
  const key = t.uuid + k; if (half.has(key)) return half.get(key);
  const im = t.image, cv = document.createElement('canvas'); cv.width = Math.max(1, im.width * k); cv.height = Math.max(1, im.height * k); cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height);
  const n = t.clone(); n.source = new THREE.TextureSource(cv); n.needsUpdate = true; half.set(key, n); return n;
}

export function solidMat(S, { quality: q, env, glow = 1 }) { // 묶음 하나를 따로 세울 때 쓰는 재질
  const k = q === 'high' ? 1 : 0.5, T = S.tex, map = shrink(T.map, k), orm = shrink(T.orm, k);
  return patch(q === 'low' ? new THREE.MeshLambertMaterial({ map, aoMap: orm }) : new THREE.MeshStandardMaterial({ map, aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, normalMap: shrink(T.nrm, k), envMap: env || null, envMapIntensity: 0.9 }), { glow: { value: glow } });
}
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), E = new THREE.Euler(), UP = new THREE.Vector3(0, 1, 0), C = new THREE.Color();
const AWAY = new Set(['sky', 'terra']); // 담장 밖 먼 것: 그림자 없음
const LOD = { low: [0, 0, 17], mid: [0, 13, 42], high: [0, 24, 66] }; // 화질마다 중간·멀리용 모델로 바꾸는 거리 m (반지름 1m 물체 기준)
export class PropLayer {
  // o: { group, renderer, quality: low|mid|high, env, shadows, glow, wind(시간 uniform), onReady(메시들), farK: 보이는 거리 배율 }
  constructor(o) { this.o = o; this.list = new Map(); this.meshes = []; this.mats = []; this.lods = []; this.dyns = []; this.dead = false; this.from = null; this.src = new Map(); this.c = new THREE.Vector3(1e9, 0, 0); this.z = 0; this.ready = new Promise((ok) => { this.done = ok; }); }
  // set 묶음의 name 을 (x, y, z) 에 세움. ry 회전 (또는 [rx, ry, rz], ry 부터 돌림), s 크기 [x, y, z], tint 0xRRGGBB, far 보이는 거리 (0 = 끝없이)
  put(set, name, x, y, z, ry = 0, s = 1, tint = null, far = 0) {
    const e = [x, y, z, ry, s, tint, far], k = set + '/' + name;
    if (!this.list.has(k)) this.list.set(k, { set, name, at: [] });
    this.list.get(k).at.push(e);
    if (this.from) { if (!this.src.has(set)) this.src.set(set, new Set()); this.src.get(set).add(this.from); }
  }
  dyn(set, name, n, cb) { this.dyns.push({ set, name, n, cb }); } // 자리는 부르는 쪽이 채우는 묶음 (카메라 둘레 풀밭)
  solo(set, name, x, y, z, ry = 0, s = 1) { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; g.scale.setScalar(s); this.o.group.add(g); this.dyns.push({ set, name, n: 0, cb: (m) => g.add(m) }); return g; } // 따로 움직이는 것 (풍차 날개)
  commit() {
    const sets = new Set([...[...this.list.values()].map((e) => e.set), ...this.dyns.map((d) => d.set)]); let left = sets.size;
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
    const { quality: q, env, shadows, group, farK = 1 } = this.o, low = q === 'low', leaf = S.id === 'nature', k = q === 'high' || leaf ? 1 : 0.5, T = S.tex, U = { glow: { value: this.o.glow || 1 }, wind: this.o.wind || { value: 0 } }, X = leaf ? { side: THREE.DoubleSide, alphaTest: 0.5, alphaToCoverage: !low } : {};
    const map = shrink(T.map, k), orm = shrink(T.orm, k);
    // 재질은 그리는 방식(색칠한 묶음·안 한 묶음·낱개)마다 하나씩: 하나를 같이 쓰면 엔진이 매 화면 재질을 다시 준비하느라 쓰레기가 쌓임
    const mk = () => { const q = (leaf ? patchLeaf : patch)(low ? new THREE.MeshLambertMaterial({ map, aoMap: orm, ...X }) : new THREE.MeshStandardMaterial({ map, aoMap: orm, roughnessMap: orm, metalnessMap: orm, roughness: 1, metalness: 1, normalMap: shrink(T.nrm, k), envMap: env || null, envMapIntensity: leaf ? 0.55 : this.o.envK || 0.9, ...X }), U); this.mats.push(q); return q; }, KM = {}, matOf = (k) => KM[k] || (KM[k] = mk());
    for (const e of this.list.values()) {
      if (e.set !== S.id) continue;
      const g0 = S.geo[e.name]; if (!g0) { console.warn('없는 소품', S.id, e.name); continue; }
      const g1 = S.geo[e.name + '@lo'] || g0, g2 = S.geo[e.name + '@far'] || g1, n = e.at.length, tinted = e.at.some((a) => a[5] !== null), mtx = new Float32Array(n * 16), col = tinted ? new Float32Array(n * 3) : null, xyz = new Float32Array(n * 5), sph = new THREE.Sphere(), one = new THREE.Sphere(); sph.makeEmpty();
      e.at.forEach(([x, y, z, ry, s, tint, far], i) => {
        if (typeof ry === 'number') Q.setFromAxisAngle(UP, ry); else Q.setFromEuler(E.set(ry[0], ry[1], ry[2], 'YXZ'));
        V.set(x, y, z); if (typeof s === 'number') Sc.setScalar(s); else Sc.set(s[0], s[1], s[2]); M.compose(V, Q, Sc).toArray(mtx, i * 16); if (tinted) C.setHex(tint === null ? 0xffffff : tint).toArray(col, i * 3);
        one.copy(g0.boundingSphere).applyMatrix4(M); sph.union(one); xyz[i * 5] = one.center.x; xyz[i * 5 + 1] = one.center.y; xyz[i * 5 + 2] = one.center.z; xyz[i * 5 + 3] = Math.max(0.6, Math.pow(one.radius, 0.7)); xyz[i * 5 + 4] = far ? far * farK : 1e9;
      });
      const lv = [], L = { n, mtx, col, xyz, lv, at: new Int8Array(n).fill(-2) };
      for (const g of [low ? null : g0, g1, g2]) {
        if (!g || (lv.length && lv[lv.length - 1] && lv[lv.length - 1].geometry === g)) { lv.push(g ? lv[lv.length - 1] : null); continue; }
        const im = new THREE.InstancedMesh(g, matOf(tinted ? 'c' : 'i'), n); im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); if (tinted) { im.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3); im.instanceColor.setUsage(THREE.DynamicDrawUsage); }
        im.count = 0; im.boundingSphere = sph; im.castShadow = im.receiveShadow = !!shadows && !AWAY.has(S.id); group.add(im); this.meshes.push(im); lv.push(im);
      }
      this.lods.push(L); this.sort(L);
    }
    for (const d of this.dyns) {
      if (d.set !== S.id || !S.geo[d.name]) continue; const im = d.n ? new THREE.InstancedMesh(S.geo[d.name], matOf('c'), d.n) : new THREE.Mesh(S.geo[d.name], matOf('m'));
      if (d.n) { im.setColorAt(0, C.setHex(0xffffff)); im.count = 0; im.frustumCulled = false; group.add(im); } im.castShadow = !d.n && !!shadows; im.receiveShadow = !!shadows; this.meshes.push(im); d.cb(im);
    }
    if (shadows) this.o.renderer.shadowMap.needsUpdate = true;
  }
  // 거리에 따라 어느 모델로 그릴지 나눔
  sort(L) {
    const { n, mtx, col, xyz, lv, at } = L, [, d1, d2] = LOD[this.o.quality] || LOD.high, c = this.c, z = this.z || 1, home = c.x > 1e8; let same = true;
    for (let i = 0; i < n; i++) {
      const o = i * 5, d = home ? 0 : Math.hypot(xyz[o] - c.x, xyz[o + 1] - c.y, xyz[o + 2] - c.z) * z, r = xyz[o + 3], h = at[i] === 0 ? 1.1 : 1; // 경계에서 오락가락하지 않게 조금 붙들어 둠
      const l = d > xyz[o + 4] ? -1 : home ? (lv[0] ? 0 : 1) : d < d1 * r * h && lv[0] ? 0 : d < d2 * r ? 1 : 2; if (l !== at[i]) { at[i] = l; same = false; }
    }
    if (same) return;
    const U = new Set(lv.filter(Boolean)); for (const im of U) im.count = 0;
    for (let i = 0; i < n; i++) {
      const im = at[i] < 0 ? null : lv[at[i]]; if (!im) continue; const k = im.count++, a = im.instanceMatrix.array; for (let j = 0, p = i * 16, q = k * 16; j < 16; j++) a[q + j] = mtx[p + j];
      if (col) { const b = im.instanceColor.array; b[k * 3] = col[i * 3]; b[k * 3 + 1] = col[i * 3 + 1]; b[k * 3 + 2] = col[i * 3 + 2]; }
    }
    for (const im of U) { im.visible = im.count > 0; im.instanceMatrix.clearUpdateRanges(); im.instanceMatrix.addUpdateRange(0, im.count * 16); im.instanceMatrix.needsUpdate = true; if (col) { im.instanceColor.clearUpdateRanges(); im.instanceColor.addUpdateRange(0, im.count * 3); im.instanceColor.needsUpdate = true; } }
  }
  update(cam, zoom = 1) { // zoom: 조준경으로 확대하면 멀리 있는 것도 자세히
    if (cam.distanceToSquared(this.c) < 9 && Math.abs(zoom - this.z) < 0.04) return;
    this.c.copy(cam); this.z = zoom; for (const L of this.lods) this.sort(L);
  }
  dispose() { this.dead = true; for (const im of this.meshes) { im.parent && im.parent.remove(im); im.dispose && im.dispose(); } for (const m of this.mats) m.dispose(); this.meshes = []; this.lods = []; }
}
