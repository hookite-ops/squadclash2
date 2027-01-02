// SQUAD CLASH 2 — 경기 중 멈춤 없애기: 처음 그리는 순간 멈추게 하는 일(셰이더 만들기 · 그림 올리기 · 그래픽 카드의 첫 그리기 준비)을 미리, 뒤에서, 조금씩 해 둔다.
import * as THREE from './engine/three.module.js';

const frame = () => new Promise((r) => { let d = 0; const f = () => { if (!d) { d = 1; r(); } }; requestAnimationFrame(f); setTimeout(f, 60); });
const limit = (p, ms) => Promise.race([p, new Promise((r) => setTimeout(r, ms))]);

const BALL = new THREE.Sphere(new THREE.Vector3(), 1);
export function createWarm(renderer, target) { // target(): 장면을 그리는 버퍼 (없으면 화면) — 버퍼에 따라 셰이더가 달라짐
  const done = new WeakMap(), texDone = new WeakSet(), pinned = new WeakSet(), used = new WeakSet(), Q = [], PAR = renderer.extensions.has('KHR_parallel_shader_compile'); let seen = 0, chain = Promise.resolve(); // PAR: 셰이더를 뒤에서 나란히 만들 수 있는 브라우저
  // 한 번 만든 셰이더는 버리지 않음: 그 재질을 쓰던 물건이 사라져도 남겨 두어 다시 만들 일이 없게
  function pin() { const P = renderer.info.programs; if (!P || P.length === seen) return; for (const q of P) if (!pinned.has(q)) { pinned.add(q); q.usedTimes++; } seen = P.length; }
  const kind = (o) => (o.isInstancedMesh ? (o.instanceColor ? 'I' : 'i') : o.isSkinnedMesh ? 's' : o.isSprite ? 'p' : o.isPoints ? 'd' : 'm') + (o.receiveShadow ? 'r' : '') + (o.geometry ? Object.keys(o.geometry.attributes).join('') : '');
  const key = (o, m, scene) => scene.id + kind(o) + (m.transparent && m.side === THREE.DoubleSide ? '' : m.version), // 양면 투명 재질은 그릴 때마다 번호가 오르므로 뺌
    isNew = (o, m, scene) => { const S = done.get(m); return !S || !S.has(key(o, m, scene)); };
  function fresh(root, scene) { // 아직 준비하지 않은 (물체, 재질) 짝
    const L = [], K = new Set();
    root.traverse((o) => { if (!o.material || !(o.isMesh || o.isSprite || o.isPoints || o.isLine)) return; for (const m of [].concat(o.material)) if (m && isNew(o, m, scene)) { const k = m.uuid + key(o, m, scene); if (!K.has(k)) { K.add(k); L.push([o, m]); } } });
    return L;
  }
  const texOf = (m) => { const a = []; for (const k in m) { const t = m[k]; if (t && t.isTexture && !t.isRenderTargetTexture && t.image && !texDone.has(t)) a.push(t); } if (m.uniforms) for (const k in m.uniforms) { const t = m.uniforms[k] && m.uniforms[k].value; if (t && t.isTexture && !t.isRenderTargetTexture && t.image && !texDone.has(t)) a.push(t); } return a; };
  function proxy(o, m) { // 점보다 작게 줄여 그리는 대역: 눈에는 안 보이지만 그래픽 카드는 첫 그리기 준비를 끝냄
    let p = null;
    if (o.isInstancedMesh) { p = new THREE.InstancedMesh(o.geometry, m, 1); p.setMatrixAt(0, new THREE.Matrix4()); if (o.instanceColor) p.setColorAt(0, new THREE.Color(1, 1, 1)); }
    else if (o.isSkinnedMesh) { p = new THREE.SkinnedMesh(o.geometry, m); p.bindMode = 'detached'; p.bind(o.skeleton, o.bindMatrix); p.boundingSphere = o.boundingSphere || BALL; } // 크기를 정해 두지 않으면 three 가 점마다 뼈를 곱해 재느라 멈칫함
    else if (o.isSprite) p = new THREE.Sprite(m); else if (o.isPoints) p = new THREE.Points(o.geometry, m); else if (o.isMesh) p = new THREE.Mesh(o.geometry, m);
    if (p) { p.receiveShadow = o.receiveShadow; p.frustumCulled = false; p.scale.setScalar(1e-6); }
    return p;
  }
  const eye = new THREE.PerspectiveCamera(), dir = new THREE.Vector3(); eye.layers.set(31); // 31번 층: 대역과 빛만 보는 카메라 → 맵을 다시 그리지 않음
  function prime(L, scene, cam) {
    const to = target();
    const g = new THREE.Group(), sh = renderer.shadowMap.needsUpdate, rt = renderer.getRenderTarget();
    for (const [o, m] of L) { const p = proxy(o, m); if (p) { p.layers.set(31); g.add(p); } }
    scene.traverse((o) => { if (o.isLight) o.layers.enable(31); });
    cam.updateMatrixWorld(); cam.matrixWorld.decompose(eye.position, eye.quaternion, eye.scale); eye.projectionMatrix.copy(cam.projectionMatrix); eye.projectionMatrixInverse.copy(cam.projectionMatrixInverse); eye.updateMatrixWorld();
    eye.getWorldDirection(dir); g.position.copy(eye.position).addScaledVector(dir, 2); scene.add(g);
    renderer.shadowMap.needsUpdate = false; renderer.setRenderTarget(to);
    try { renderer.render(scene, eye); } catch (e) { console.warn('미리 그리기', e); }
    renderer.setRenderTarget(rt); renderer.shadowMap.needsUpdate = sh; scene.remove(g); for (const p of g.children) if (p.isInstancedMesh) p.dispose();
  }
  // 직접 쓴 셰이더(하늘·물·먼지…)는 쓰는 재질이 하나도 없어지면 번호가 새로 매겨져 맵을 바꿀 때마다 다시 만들게 됨 → 같은 글을 쓰는 재질을 하나씩 남겨 둠
  const kept = new Set();
  function keep(o, m, scene, cam) {
    if (!m.isShaderMaterial || kept.has(m.fragmentShader + m.vertexShader)) return; kept.add(m.fragmentShader + m.vertexShader);
    const k = new THREE.ShaderMaterial(), q = proxy(o, k); if (!q) return; THREE.Material.prototype.copy.call(k, m);
    Object.assign(k, { vertexShader: m.vertexShader, fragmentShader: m.fragmentShader, uniforms: m.uniforms, defines: { ...m.defines }, fog: m.fog, lights: m.lights, glslVersion: m.glslVersion, extensions: { ...m.extensions } });
    renderer.compile(q, cam, scene); k.uniforms = {};
  }
  async function run(root, scene, cam, batch) { // 한 화면에 몇 개씩 만들기를 맡겨 두고(그래픽 카드가 나란히 처리), 다 되면 마무리
    const L = fresh(root, scene), P = [], A = [], T = new Set();
    for (let i = 0; i < L.length; i += batch) {
      const B = L.slice(i, i + batch).filter(([o, m]) => isNew(o, m, scene)), rt = renderer.getRenderTarget(); if (!B.length) continue;
      for (const [o, m] of B) { let S = done.get(m); if (!S) done.set(m, (S = new Set())); S.add(key(o, m, scene)); for (const t of texOf(m)) T.add(t); }
      renderer.setRenderTarget(target());
      const part = { traverse: (f) => B.forEach(([o]) => f(o)), traverseVisible() {} };
      try { if (PAR) P.push(renderer.compileAsync(part, cam, scene)); else renderer.compile(part, cam, scene); for (const [o, m] of B) keep(o, m, scene, cam); } catch (e) { console.warn('셰이더 미리 만들기', e); }
      renderer.setRenderTarget(rt); pin(); A.push(B); await frame();
    }
    for (const t of T) { if (texDone.has(t)) continue; texDone.add(t); renderer.initTexture(t); await frame(); if (t.image.width >= 1024) await frame(); }
    await limit(Promise.all(P), 4000);
    let t0 = performance.now(); for (const q of renderer.info.programs) if (!used.has(q) && q.isReady()) { used.add(q); q.getUniforms(); q.getAttributes(); if (performance.now() - t0 > 4) { await frame(); t0 = performance.now(); } }
    for (let i = 0; i < A.length; i += 2) await limit(new Promise((r) => Q.push(() => { prime(A.slice(i, i + 2).flat(), scene, cam); r(); })), 1500);
  }
  return {
    // 매 화면을 그리기 직전에 부름: 미리 그리기는 한 화면에 하나씩, 진짜 화면이 덮어 그리기 전에만 함 (그린 뒤에 하면 그 화면이 지워짐)
    tick() { const f = Q.shift(); if (f) f(); pin(); },
    // root 안의 것을 scene 에서 처음 그릴 준비. 새로 할 것이 없으면 null (기다릴 필요 없음). batch: 한 번에 몇 개씩 (경기 중에는 적게)
    // now: 경기 중에 급한 것 — 메뉴에서 줄 세워 둔 일을 기다리지 않고 바로
    add(root, scene, cam, batch = 4, now = false) {
      if (!fresh(root, scene).length) return null;
      const go = () => run(root, scene, cam, batch).catch((e) => console.warn('미리 준비', e));
      return now ? go() : (chain = chain.then(go));
    },
  };
}
