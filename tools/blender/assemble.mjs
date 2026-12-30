// 구운 모델 + 원래 뼈대·동작 → 게임용 GLB
// node assemble.mjs <뼈대.glb> <구운 폴더> <id> <출력.glb> [--arms keep]
// 총 메시(root 아래)와 팔 메시를 지우고 새 메시를 같은 뼈에 붙인다. 뼈·동작·총구(flash)는 그대로.
import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import fs from 'fs'; import path from 'path';
const req = createRequire(path.join(process.env.GT || process.cwd(), 'x.js')); const imp = (n) => import(pathToFileURL(req.resolve(n)));
const { NodeIO, Node, vec3 } = await imp('@gltf-transform/core'); const { ALL_EXTENSIONS, EXTMeshoptCompression, EXTTextureWebP, KHRMaterialsEmissiveStrength, KHRMeshQuantization } = await imp('@gltf-transform/extensions');
const { prune, quantize, reorder, weld, dedup, resample } = await imp('@gltf-transform/functions'); const { MeshoptDecoder, MeshoptEncoder } = await imp('meshoptimizer'); const sharp = req('sharp');
await MeshoptDecoder.ready; await MeshoptEncoder.ready;
export const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const hex = (h) => { h = h.replace('#', ''); return [0, 2, 4].map((i) => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return c > 0.04045 ? ((c + 0.055) / 1.055) ** 2.4 : c / 12.92; }); };
// 4x4 (열 우선)
const mul = (a, b) => { const o = new Array(16).fill(0); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; };
const inv = (m) => { // 회전·이동(·균일 크기)만
  const s2 = m[0] * m[0] + m[1] * m[1] + m[2] * m[2], R = [m[0], m[4], m[8], m[1], m[5], m[9], m[2], m[6], m[10]].map((v) => v / s2); const t = [m[12], m[13], m[14]];
  return [R[0], R[1], R[2], 0, R[3], R[4], R[5], 0, R[6], R[7], R[8], 0, -(R[0] * t[0] + R[3] * t[1] + R[6] * t[2]), -(R[1] * t[0] + R[4] * t[1] + R[7] * t[2]), -(R[2] * t[0] + R[5] * t[1] + R[8] * t[2]), 1]; };
const ap = (m, p, w) => [m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12] * w, m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13] * w, m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14] * w];
const I4 = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1];

export async function tex(doc, f, name, q, size) { let i = sharp(f).removeAlpha(); if (size) i = i.resize(size, size, { kernel: 'lanczos3' });
  if (/_nrm$/.test(name)) { // 법선의 자잘한 잡음(±3)은 압축하면 네모난 얼룩이 되므로 납작하게 눌러 둠
    const { data: d, info } = await i.raw().toBuffer({ resolveWithObject: true }), k = +(process.env.NDZ || 6); for (let p = 0; p < d.length; p += 3) { let x = d[p] - 128, y = d[p + 1] - 128; const l = Math.hypot(x, y), m = l <= k ? 0 : l < k * 3 ? (l - k) * 1.5 / l : 1; x *= m; y *= m; d[p] = 128 + Math.round(x); d[p + 1] = 128 + Math.round(y); d[p + 2] = Math.round(127.5 + 127.5 * Math.sqrt(Math.max(0, 1 - (x * x + y * y) / 16129))); }
    i = sharp(d, { raw: { width: info.width, height: info.height, channels: 3 } }); }
  const b = await i.webp(q > 100 ? { quality: 60, nearLossless: true, effort: 5 } : { quality: q, effort: 5, smartSubsample: true }).toBuffer(); return doc.createTexture(name).setImage(new Uint8Array(b)).setMimeType('image/webp'); }
export async function matOf(doc, dir, id, name, o = {}) {
  const m = doc.createMaterial(name).setMetallicFactor(1).setRoughnessFactor(1).setDoubleSided(!!o.double), c = await tex(doc, `${dir}/${id}_col.png`, id + '_col', +process.env.QC || o.qc || 86, o.size), r = await tex(doc, `${dir}/${id}_orm.png`, id + '_orm', +process.env.QR || o.qr || 90, o.size ? o.size / 2 : 0), n = await tex(doc, `${dir}/${id}_nrm.png`, id + '_nrm', +process.env.QN || o.qn || 92, o.nsize || o.size);
  m.setBaseColorTexture(c).setMetallicRoughnessTexture(r).setOcclusionTexture(r).setNormalTexture(n); return m; }
export function fxMat(doc, kind, acc) { // 발광·유리
  const es = doc.createExtension(KHRMaterialsEmissiveStrength), m = doc.createMaterial(kind).setMetallicFactor(0).setRoughnessFactor(0.4), em = (h, k) => { m.setBaseColorFactor([0.02, 0.02, 0.02, 1]).setEmissiveFactor(hex(h)); m.setExtension('KHR_materials_emissive_strength', es.createEmissiveStrength().setEmissiveStrength(k)); };
  if (kind === 'glow_acc') em(acc, 2.0); else if (kind === 'glow_trit') em('#7dffb0', 2.4); else if (kind === 'glow_red') em('#ff4a3a', 2.4); else if (kind === 'glow_amber') em('#ffb347', 2.2); else if (kind === 'glow_white') em('#eaf6ff', 2.0);
  else if (kind === 'glass') m.setBaseColorFactor([0.02, 0.035, 0.06, 1]).setRoughnessFactor(0.06).setMetallicFactor(0.35); else m.setBaseColorFactor([0.5, 0.5, 0.5, 1]);
  return m; }
export function addMesh(doc, src, parent, M, material, name, extras) { // src: 읽어 온 메시. M: mm·무기 좌표 → 뼈 좌표(m)
  const mesh = doc.createMesh(name), buf = doc.getRoot().listBuffers()[0] || doc.createBuffer();
  for (const p of src.listPrimitives()) {
    const P = p.getAttribute('POSITION').getArray(), N = p.getAttribute('NORMAL').getArray(), T = p.getAttribute('TEXCOORD_0'), n = P.length / 3, A = new Float32Array(n * 3), B = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const a = ap(M, [P[i * 3] * 0.001, P[i * 3 + 1] * 0.001, P[i * 3 + 2] * 0.001], 1), b = ap(M, [N[i * 3], N[i * 3 + 1], N[i * 3 + 2]], 0), l = Math.hypot(...b) || 1; A.set(a, i * 3); B.set(b.map((v) => v / l), i * 3); }
    const q = doc.createPrimitive().setMaterial(material).setAttribute('POSITION', doc.createAccessor().setType('VEC3').setArray(A).setBuffer(buf)).setAttribute('NORMAL', doc.createAccessor().setType('VEC3').setArray(B).setBuffer(buf)).setIndices(doc.createAccessor().setType('SCALAR').setArray(new Uint32Array(p.getIndices().getArray())).setBuffer(buf));
    if (T && !/^glow|^glass/.test(material.getName())) q.setAttribute('TEXCOORD_0', doc.createAccessor().setType('VEC2').setArray(new Float32Array(T.getArray())).setBuffer(buf)); mesh.addPrimitive(q);
  }
  const nd = doc.createNode(name).setMesh(mesh); if (extras) nd.setExtras(extras); parent.addChild(nd); return nd; }
export async function finish(doc, out, o = {}) {
  await doc.transform(weld(), dedup(), prune({ keepLeaves: true, keepAttributes: true }), reorder({ encoder: MeshoptEncoder }), quantize({ quantizePosition: 16, quantizeNormal: 10, quantizeTexcoord: 13, quantizationVolume: o.volume || 'scene' }));
  doc.createExtension(EXTTextureWebP).setRequired(true); doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE });
  await io.write(out, doc); const s = fs.statSync(out).size; let t = 0; for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) t += p.getIndices().getCount() / 3; return { kb: Math.round(s / 1024), tris: t }; }
const isMain = process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href;
if (isMain) {
  const [rig, dir, id, out] = process.argv.slice(2), keepArms = process.argv.includes('--arms');
  const doc = await io.read(rig), src = await io.read(`${dir}/${id}_mesh.glb`), info = JSON.parse(fs.readFileSync(`${dir}/${id}.json`)), by = {}, par = new Map();
  for (const n of doc.getRoot().listNodes()) { by[n.getName()] = n; for (const c of n.listChildren()) par.set(c, n); }
  for (const e of doc.getRoot().listExtensionsUsed()) if (/meshopt|quantization/i.test(e.extensionName)) e.dispose();
  const root = by.root, under = (n) => { for (let p = n; p; p = par.get(p)) if (p === root) return true; return false; };
  for (const n of doc.getRoot().listNodes()) { if (!n.getMesh() || /^flash/.test(n.getName())) continue; if (keepArms && !under(n)) continue; if (n.listChildren().length) n.setMesh(null); else n.dispose(); }
  const rel = (b) => { let m = I4; for (let p = b; p && p !== root; p = par.get(p)) m = mul(p.getMatrix(), m); return m; };
  const M = await matOf(doc, dir, id, id + '_mat'), F = {}; let cnt = 0;
  for (const n of src.getRoot().listNodes()) {
    const m = n.getMesh(); if (!m) continue; const [bone, cat, name, mat] = n.getName().replace(/\.\d+$/, '').split('|'), b = bone === 'root' ? root : by[bone]; if (!b) { console.log('  ! 뼈 없음', bone); continue; }
    const held = bone === 'shell', T = held ? I4 : inv(rel(b)), ex = cat && cat !== 'body' && !held ? { cat } : undefined, // 손에 쥔 탄(shell 뼈)은 뼈 좌표 그대로
      mm = mat ? (F[mat] = F[mat] || fxMat(doc, mat, info.acc)) : M; addMesh(doc, m, b, T, mm, held ? cat : name || `${id}_${bone}${cat !== 'body' ? '_' + cat : ''}`, ex); cnt++; }
  if (info.screen) { // 잔탄 화면: 게임이 글자를 그려 넣을 판 (UV 0~1)
    const S = info.screen, b = S.bone === 'root' ? root : by[S.bone], T = inv(rel(b)), at = (i, j) => ap(T, [0, 1, 2].map((k) => (S.c[k] + S.u[k] * S.w * i + S.v[k] * S.h * j) * 0.001), 1), n = [S.u[1] * S.v[2] - S.u[2] * S.v[1], S.u[2] * S.v[0] - S.u[0] * S.v[2], S.u[0] * S.v[1] - S.u[1] * S.v[0]], N = ap(T, n, 0), buf = doc.getRoot().listBuffers()[0];
    const es = doc.createExtension(KHRMaterialsEmissiveStrength), m = doc.createMaterial('ammo_scr').setBaseColorFactor([0.01, 0.012, 0.014, 1]).setMetallicFactor(0).setRoughnessFactor(0.25).setEmissiveFactor(hex(info.acc)).setExtension('KHR_materials_emissive_strength', es.createEmissiveStrength().setEmissiveStrength(0.55));
    const a = (t, d) => doc.createAccessor().setType(t).setArray(d).setBuffer(buf), p = doc.createPrimitive().setMaterial(m).setAttribute('POSITION', a('VEC3', new Float32Array([...at(-.5, -.5), ...at(.5, -.5), ...at(.5, .5), ...at(-.5, .5)]))).setAttribute('NORMAL', a('VEC3', new Float32Array([...N, ...N, ...N, ...N]))).setAttribute('TEXCOORD_0', a('VEC2', new Float32Array([0, 1, 1, 1, 1, 0, 0, 0]))).setIndices(a('SCALAR', new Uint32Array([0, 1, 2, 0, 2, 3])));
    b.addChild(doc.createNode('ammo_screen').setMesh(doc.createMesh('ammo_screen').addPrimitive(p)).setExtras({ w: S.w, h: S.h })); }
  const r = await finish(doc, out); console.log(id, `메시 ${cnt} · 삼각형 ${r.tris} · ${r.kb}KB`);
}
