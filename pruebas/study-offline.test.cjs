// Instalación de Study por partes: lo indispensable primero, las lecciones después, y la edición anterior hasta terminar.
const { test } = require('node:test');
const { strict: assert } = require('node:assert');
const vm = require('node:vm');
const { webcrypto, createHash } = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const root = path.join(__dirname, '..', 'apps/study');
const sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
const BASE = 'https://sitio.test/apps/study/';
const abs = r => new URL(typeof r === 'string' ? r : r.url, BASE).href;
const sha = s => createHash('sha256').update(s).digest('hex');

test('El manifiesto de Study coincide con la galería y sus medios', () => {
  execFileSync(process.execPath, [path.join(root, 'scripts/actualizar-galeria.mjs'), '--check']);
});

/** Un navegador mínimo: publica `sitio` (ruta → texto) y trae una edición anterior guardada. */
function navegador(sitio, anterior, alterar) {
  const pedidos = [], cachés = new Map(), oyentes = {}, red = { hay: true, falla: null, lento: 0 };
  const abrir = k => {
    if (!cachés.has(k)) cachés.set(k, new Map());
    const m = cachés.get(k);
    return {
      m,
      put: async (r, res) => { m.set(abs(r), await res.text()); },
      match: async r => { const u = abs(r); return m.has(u) ? new Response(m.get(u)) : undefined; },
      keys: async () => [...m.keys()].map(url => ({ url })),
      addAll: async rutas => { for (const r of rutas) { const res = await pedir(r); if (res.status !== 200) throw Error('falta ' + r); m.set(abs(r), await res.text()); } }
    };
  };
  const pedir = async r => {
    const ruta = './' + abs(r).slice(BASE.length); pedidos.push(ruta);
    if (red.lento) await new Promise(f => setTimeout(f, red.lento));
    if (!red.hay) throw new TypeError('Failed to fetch');
    if (red.falla && red.falla.test(ruta)) return new Response('dañado');
    return ruta in sitio ? new Response(sitio[ruta]) : new Response('no', { status: 404 });
  };
  for (const [r, t] of Object.entries(anterior)) abrir('study-v0').m.set(abs(r), t);
  abrir('otro-modulo');
  const self = { addEventListener: (k, f) => { oyentes[k] = f; }, clients: { claim: async () => {} }, skipWaiting: () => {} };
  const caches = {
    keys: async () => [...cachés.keys()], open: async k => abrir(k), delete: async k => cachés.delete(k),
    match: async (r, o) => (cachés.has(o.cacheName) ? abrir(o.cacheName).match(r) : undefined)
  };
  const esencial = Object.keys(sitio).filter(r => !r.startsWith('./galeria/') || /^\.\/galeria\/[a-z]+\.json$/.test(r));
  const lecciones = Object.keys(sitio).filter(r => !esencial.includes(r));
  const imagen = r => /\.(png|jpg)$/.test(r);
  const fijar = `
    CORE_ASSETS.length = 0; CORE_ASSETS.push(...rutas);
    for (const k of Object.keys(HUELLAS_MULTIMEDIA)) delete HUELLAS_MULTIMEDIA[k]; Object.assign(HUELLAS_MULTIMEDIA, imagenes);`;
  const codigo = sw.replace(/const HUELLAS_TEXTO = "[0-9a-f]*";/, () => 'const HUELLAS_TEXTO = "' + lecciones.filter(r => !imagen(r)).map(r => sha(sitio[r]).slice(0, 12)).join('') + '";');
  assert.notEqual(codigo, sw, 'sw.js debe traer HUELLAS_TEXTO');
  vm.runInNewContext(codigo + fijar, {
    self, caches, fetch: pedir, Response, URL, Map, Set, crypto: webcrypto, location: new URL(BASE), setTimeout, console,
    rutas: [...esencial, ...lecciones], imagenes: Object.fromEntries(lecciones.filter(imagen).map(r => [r, sha(sitio[r])]))
  });
  const lanzar = async (tipo, datos = {}) => { let p; oyentes[tipo]({ waitUntil: q => { p = q; }, respondWith: q => { p = q; }, ...datos }); return p; };
  return {
    red, pedidos, cachés, nombre: sw.match(/const CACHE_NAME = "([^"]+)"/)[1],
    instalar: () => lanzar('install'), activar: () => lanzar('activate'),
    completar: async (ms = 15000) => { let r; await lanzar('message', { data: { tipo: 'COMPLETAR', ms }, ports: [{ postMessage: x => { r = x; } }] }); return { ...r }; },
    abrir: async ruta => (await lanzar('fetch', { request: { method: 'GET', url: abs(ruta), headers: new Map(), mode: 'cors' } })).text()
  };
}
const SITIO = {
  './': 'app nueva', './index.html': 'app nueva', './galeria/tyo.json': 'indice', './contenido/modulos.json': 'banco',
  './galeria/tema-uno.json': 'igual', './galeria/dos.vtt': 'nuevo', './galeria/tres.png': 'imagen', './galeria/cuatro.jpg': 'foto nueva', './galeria/cinco.svg': 'dibujo'
};
const ANTES = { './': 'app vieja', './galeria/tema-uno.json': 'igual', './galeria/dos.vtt': 'viejo', './galeria/tres.png': 'imagen', './galeria/cuatro.jpg': 'foto vieja' };

test('La instalación solo exige lo indispensable y conserva la edición anterior', async () => {
  const n = navegador(SITIO, ANTES);
  await n.instalar();
  assert.deepEqual(n.pedidos.sort(), ['./', './contenido/modulos.json', './galeria/tyo.json', './index.html']);
  await n.activar();
  assert(n.cachés.has('study-v0'), 'la edición anterior sigue hasta completar');
  n.red.hay = false;
  assert.equal(await n.abrir('./galeria/dos.vtt'), 'viejo', 'sin internet, lo que falta sale de la edición anterior');
  assert.equal(await n.abrir('./'), 'app nueva');
});

test('Las lecciones se completan después: reutiliza las que no cambiaron, baja las demás y borra la edición anterior', async () => {
  const n = navegador(SITIO, ANTES);
  await n.instalar(); await n.activar(); n.pedidos.length = 0;
  const r = await n.completar();
  assert.deepEqual(r, { guardadas: 5, total: 5, nuevas: 5, listo: true });
  assert.deepEqual(n.pedidos.sort(), ['./galeria/cinco.svg', './galeria/cuatro.jpg', './galeria/dos.vtt']);
  assert(!n.cachés.has('study-v0') && n.cachés.has('otro-modulo'), 'solo se borra la edición anterior de Study');
  n.red.hay = false;
  for (const [ruta, texto] of Object.entries(SITIO)) assert.equal(await n.abrir(ruta), texto, ruta);
  assert.deepEqual(await n.completar(), { guardadas: 5, total: 5, nuevas: 0, listo: true });
});

test('Con red lenta avanza por partes y retoma donde se quedó', async () => {
  const sitio = { ...SITIO };
  for (let i = 0; i < 30; i++) sitio['./galeria/tema-' + i + '.vtt'] = 'texto ' + i;
  const n = navegador(sitio, {});
  await n.instalar(); await n.activar();
  n.red.lento = 30;
  const a = await n.completar(70);
  assert(a.nuevas > 0 && a.guardadas < a.total && !a.listo, JSON.stringify(a));
  n.red.lento = 0;
  const b = await n.completar();
  assert(b.listo && b.nuevas === b.total - a.guardadas, JSON.stringify(b));
});

test('Una lección dañada no se guarda, no detiene a las demás y la edición anterior se conserva hasta repararla', async () => {
  const n = navegador(SITIO, ANTES);
  await n.instalar(); await n.activar();
  n.red.falla = /dos\.vtt$/;
  const r = await n.completar();
  assert.equal(r.guardadas, 4); assert.equal(r.listo, false);
  assert(n.cachés.has('study-v0') && !n.cachés.get(n.nombre).has(abs('./galeria/dos.vtt')));
  n.red.falla = null;
  assert.equal((await n.completar()).listo, true);
  assert(!n.cachés.has('study-v0'));
});

test('Si falla lo indispensable, la versión nueva no entra y la anterior queda intacta', async () => {
  const n = navegador(SITIO, ANTES);
  n.red.hay = false;
  await assert.rejects(n.instalar());
  assert(n.cachés.has('study-v0') && !n.cachés.has(n.nombre));
});
