// Prueba de instalación con una edición anterior y recuperación de medios dañados.
const { test } = require('node:test');
const { strict: assert } = require('node:assert');
const vm = require('node:vm');
const { webcrypto, createHash } = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const root = path.join(__dirname, '..', 'apps/study');
const sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');

test('El manifiesto de Study coincide con la galería y sus medios', () => {
  execFileSync(process.execPath, [path.join(root, 'scripts/actualizar-galeria.mjs'), '--check']);
});

async function install(corrupt) {
  const requests = [], deleted = [], writes = new Map(), listeners = {};
  let essential;
  const previous = { './galeria/uno.mp4': 'uno', './galeria/dos.mp4': 'anterior' };
  const current = { './galeria/uno.mp4': 'uno', './galeria/dos.mp4': 'dos', './galeria/tres.png': 'tres', './galeria/cuatro.jpg': 'cuatro' };
  const hashes = Object.fromEntries(Object.entries(current).map(([k, s]) => [k, createHash('sha256').update(s).digest('hex')]));
  const context = {
    crypto: webcrypto,
    self: { addEventListener: (key, cb) => { listeners[key] = cb; } },
    caches: {
      keys: async () => ['study-v0', 'otro-modulo'],
      open: async () => ({
        addAll: async items => { essential = Array.from(items); },
        put: async (key, res) => { writes.set(key, await res.text()); }
      }),
      match: async (key, opts) => {
        assert.equal(opts.cacheName, 'study-v0');
        if (key in previous) return new Response(previous[key]);
      },
      delete: async key => { deleted.push(key); }
    },
    fetch: async key => {
      requests.push(key);
      return new Response(corrupt && key.endsWith('dos.mp4') ? 'dañado' : current[key]);
    }
  };
  vm.runInNewContext(sw + '\nCORE_ASSETS.length=0; CORE_ASSETS.push("./index.html",...Object.keys(fixture)); Object.keys(HUELLAS_MULTIMEDIA).forEach(k=>delete HUELLAS_MULTIMEDIA[k]);Object.assign(HUELLAS_MULTIMEDIA,fixture);', { ...context, fixture: hashes });
  let ready;
  listeners.install({waitUntil: p => { ready = p; }});
  if (corrupt) {
    await assert.rejects(ready, /Multimedia incompleta/);
    assert.equal(deleted.length, 1);
    assert.notEqual(deleted[0], 'study-v0');
    assert.notEqual(deleted[0], 'otro-modulo');
  } else {
    await ready;
    assert.deepEqual(deleted, []);
    assert.deepEqual(Object.fromEntries(writes), current);
    assert.deepEqual(essential, ['./index.html']);
    assert.deepEqual(requests.sort(), ['./galeria/cuatro.jpg', './galeria/dos.mp4', './galeria/tres.png']);
  }
}
test('Estudio reutiliza los bytes verificados y descarga solo medios nuevos o modificados', () => install(false));
test('Un video corrupto aborta la instalación y se conserva la edición anterior', () => install(true));
