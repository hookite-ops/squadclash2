// 게임이 쓰는 기본 총소리·장전 소리를 파일로 꺼냄 (세트 소리의 무게와 크기를 여기에 맞춤) — node tools/sfx/base.mjs <폴더>
import fs from 'node:fs'; import * as SB from '../../public/sfxbank.js'; import { WEAPONS, SKINS, skinGuns } from '../../public/shared.js';
const out = process.argv[2], SR = 44100, L = SB.bakeList(), n = {}, files = {}; SB.setRate(SR);
for (const j of L) { if (!['shot', 'sup', 'reload', 'tick'].includes(j.where) && j.key !== 'swish') continue; const k = `${j.where}_${j.key}`, i = (n[k] = (n[k] || 0) + 1) - 1, c = SB.runJob(j, SR), a = new Float32Array(c[0].length * 2); for (let q = 0; q < c[0].length; q++) { a[q * 2] = c[0][q]; a[q * 2 + 1] = (c[1] || c[0])[q]; } fs.writeFileSync(`${out}/${k}_${i}.f32`, Buffer.from(a.buffer)); files[k] = i + 1; }
const cat = (W) => W.snd || (W.pellets > 1 ? 'sg' : SB.GUN[W.cat] ? W.cat : 'ar');
fs.writeFileSync(`${out}/info.json`, JSON.stringify({ files, guns: Object.fromEntries(WEAPONS.map((w) => [w.vm2, { cat: cat(w), quiet: !!w.quiet, interval: w.interval, melee: !!w.melee }])), sets: Object.fromEntries(SKINS.map((k, i) => [k.id, i ? skinGuns(i).map((w) => WEAPONS[w].vm2) : []]).filter((q) => q[1].length)) }));
