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
const digests = {};
for (const name of files) {
  if (!/^[a-z0-9-]+\.(json|mp4|vtt|svg|png|jpg)$/.test(name)) throw Error('Recurso inesperado ' + name);
  if (/\.(mp4|png|jpg)$/.test(name)) {
    const bytes = readFileSync(join(dir, name));
    digests['./galeria/' + name] = createHash('sha256').update(bytes).digest('hex');
  }
}
const begin = sw.indexOf('  "./galeria/');
const end = sw.indexOf('  "./contenido/modulos.json"');
const hashes = /const HUELLAS_MULTIMEDIA = \{[^;]*\};/;
if (begin < 0 || end <= begin || !hashes.test(sw)) throw Error('Formato de sw.js no reconocido');
const next = (sw.slice(0, begin) + files.map(name => '  "./galeria/' + name + '",\n').join('') + sw.slice(end))
  .replace(hashes, 'const HUELLAS_MULTIMEDIA = ' + JSON.stringify(digests, null, 2) + ';');
if (process.argv.includes('--check')) {
  if (sw !== next) throw Error('Regenera los recursos de galería y sus huellas');
} else if (sw !== next) writeFileSync(swPath, next);
console.log(files.length + ' recursos de galería, ' + Object.keys(digests).length + ' archivos multimedia con SHA-256.');
