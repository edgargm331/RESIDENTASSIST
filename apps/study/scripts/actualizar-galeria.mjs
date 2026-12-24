// Ejecutar desde la raíz con node apps/study/scripts/actualizar-galeria.mjs [--check].
import { createHash } from 'node:crypto';
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';

const study = fileURLToPath(new URL('../', import.meta.url));
const swPath = join(study, 'sw.js');
const sw = readFileSync(swPath, 'utf8').replace(/\r\n/g, '\n');
const dir = join(study, 'galeria');
const files = readdirSync(dir, { withFileTypes: true }).filter(d => d.isFile()).map(d => d.name).sort();
const coreFiles = [];
const imgDigests = {};
const vidDigests = {};
let txtDigests = '';
for (const name of files) {
  if (!/^[a-z0-9-]+\.(json|mp4|vtt|svg|png|jpg)$/.test(name)) throw Error('Recurso inesperado ' + name);
  if (name.endsWith('-portada.jpg')) continue; // portada de videoclase: se guarda al verla, igual que el video
  const rel = './galeria/' + name;
  if (name.endsWith('.mp4')) {
    vidDigests[rel] = createHash('sha256').update(readFileSync(join(dir, name))).digest('hex');
  } else {
    coreFiles.push(name);
    if (/\.(png|jpg)$/.test(name)) {
      imgDigests[rel] = createHash('sha256').update(readFileSync(join(dir, name))).digest('hex');
    } else if (!/^[a-z]+\.json$/.test(name)) {
      txtDigests += createHash('sha256').update(readFileSync(join(dir, name))).digest('hex').slice(0, 12);
    }
  }
}
const begin = sw.indexOf('  "./galeria/');
const end = sw.indexOf('  "./contenido/modulos.json"');
const hashes = /const HUELLAS_MULTIMEDIA = \{[^;]*\};/;
const vidHashes = /const HUELLAS_VIDEO = \{[^;]*\};/;
const txtHashes = /const HUELLAS_TEXTO = "[0-9a-f]*";/;
if (begin < 0 || end <= begin || !hashes.test(sw) || !vidHashes.test(sw) || !txtHashes.test(sw)) throw Error('Formato de sw.js no reconocido');
const next = (sw.slice(0, begin) + coreFiles.map(name => '  "./galeria/' + name + '",\n').join('') + sw.slice(end))
  .replace(txtHashes, 'const HUELLAS_TEXTO = "' + txtDigests + '";')
  .replace(hashes, 'const HUELLAS_MULTIMEDIA = ' + JSON.stringify(imgDigests, null, 2) + ';')
  .replace(vidHashes, 'const HUELLAS_VIDEO = ' + JSON.stringify(vidDigests, null, 2) + ';');
if (process.argv.includes('--check')) {
  if (sw !== next) throw Error('Regenera los recursos de galería y sus huellas');
} else if (sw !== next) writeFileSync(swPath, next);
console.log(coreFiles.length + ' recursos precacheados de galería, ' + Object.keys(imgDigests).length + ' imágenes y ' + Object.keys(vidDigests).length + ' videos con SHA-256.');
