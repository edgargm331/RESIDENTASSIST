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

/** El sitio publicado ignora Range: siempre 200 y el video completo, aquí en trozos y con pausas. */
function conVideo({ espacio = true, huella = null, cortar = 0, largo = true } = {}) {
  const N = 600000, video = Buffer.alloc(N, 0).map((_, i) => (i * 31 + (i >> 8) * 7) & 255), oyentes = {}, guardados = new Map(), salud = { pedidos: 0, enviado: 0 }, esperas = [];
  const fetchSitio = async (url, op) => {
    salud.pedidos++; assert.equal(op && op.headers, undefined, 'al sitio se le pide el video completo');
    let pos = 0;
    return new Response(new ReadableStream({ async pull(c) {
      await new Promise(f => setTimeout(f, 6));
      if (cortar && pos >= cortar) return c.error(new Error('se cortó la red'));
      if (pos >= N) return c.close();
      c.enqueue(new Uint8Array(video.subarray(pos, pos += 25000))); salud.enviado = Math.min(pos, N);
    } }), { headers: { 'Content-Type': 'video/mp4', ...(largo ? { 'Content-Length': String(N) } : {}) } });
  };
  const cache = { match: async u => (guardados.has(abs(u)) ? new Response(guardados.get(abs(u))) : undefined), delete: async u => guardados.delete(abs(u)), keys: async () => [],
    put: async (u, res) => { if (!espacio) throw new DOMException('sin espacio', 'QuotaExceededError'); guardados.set(abs(u), Buffer.from(await res.arrayBuffer())); } };
  const self = { addEventListener: (k, f) => { oyentes[k] = f; }, clients: { claim: async () => {} }, skipWaiting: () => {} };
  vm.runInNewContext(sw + '\nHUELLAS_VIDEO["./galeria/clase.mp4"] = ' + JSON.stringify(huella || sha(video)) + ';', {
    self, caches: { open: async () => cache, match: async () => undefined, keys: async () => [], delete: async () => true }, fetch: fetchSitio,
    Response, ReadableStream, Blob, URL, Map, Set, Uint8Array, crypto: webcrypto, location: new URL(BASE), setTimeout, console });
  const pedir = range => { let r; oyentes.fetch({ request: { method: 'GET', url: abs('./galeria/clase.mp4'), headers: new Headers(range ? { Range: range } : {}) }, respondWith: p => { r = p; }, waitUntil: p => esperas.push(p) }); return r; };
  const datos = async res => Buffer.from(await res.arrayBuffer());
  return { N, video, guardados, salud, pedir, datos, terminar: () => Promise.all(esperas) };
}

test('Un video sin guardar se entrega por tramos aunque el sitio mande todo: iPhone, reproducción y salto de capítulo', async () => {
  const n = conVideo();
  const sonda = await n.pedir('bytes=0-1'); // lo primero que pide Safari
  assert.equal(sonda.status, 206); assert.equal(sonda.headers.get('Content-Range'), 'bytes 0-1/' + n.N); assert.equal(sonda.headers.get('Accept-Ranges'), 'bytes');
  assert.deepEqual(await n.datos(sonda), n.video.subarray(0, 2));
  assert(n.salud.enviado < n.N / 2, 'contesta sin esperar al video completo');
  const todo = n.pedir('bytes=0-'), salto = await n.pedir('bytes=430000-430099'), final = await n.pedir('bytes=-50');
  assert.equal(salto.headers.get('Content-Length'), '100');
  assert.deepEqual(await n.datos(salto), n.video.subarray(430000, 430100));
  assert.deepEqual(await n.datos(final), n.video.subarray(n.N - 50));
  assert.deepEqual(await n.datos(await todo), n.video);
  assert.equal((await n.pedir('bytes=900000-')).status, 416);
  await n.terminar();
  assert.equal(n.salud.pedidos, 1, 'se baja una sola vez'); assert.deepEqual(n.guardados.get(abs('./galeria/clase.mp4')), n.video);
  const guardado = await n.pedir('bytes=10-19');
  assert.equal(guardado.status, 206); assert.deepEqual(await n.datos(guardado), n.video.subarray(10, 20)); assert.equal(n.salud.pedidos, 1);
});

test('Sin espacio en el teléfono el video se ve igual y no se vuelve a bajar en cada salto', async () => {
  const n = conVideo({ espacio: false });
  assert.deepEqual(await n.datos(await n.pedir('bytes=0-')), n.video); await n.terminar();
  assert.deepEqual(await n.datos(await n.pedir('bytes=500000-500009')), n.video.subarray(500000, 500010));
  assert.equal(n.salud.pedidos, 1); assert.equal(n.guardados.size, 0);
});

test('Un video dañado o cortado no se guarda, y el siguiente intento lo baja de nuevo', async () => {
  const roto = conVideo({ huella: '0'.repeat(64) });
  await roto.datos(await roto.pedir('bytes=0-')); await roto.terminar();
  assert.equal(roto.guardados.size, 0);
  await assert.rejects(roto.pedir(), /incompleto/); // sin tramo se entrega solo si su huella coincide
  const corte = conVideo({ cortar: 200000 });
  assert.deepEqual(await corte.datos(await corte.pedir('bytes=1000-1999')), corte.video.subarray(1000, 2000));
  await assert.rejects(async () => corte.datos(await corte.pedir('bytes=300000-')));
  await corte.terminar(); await corte.datos(await corte.pedir('bytes=0-99')); assert.equal(corte.salud.pedidos, 2);
});

test('Si el sitio no dice cuánto mide el video, espera a terminarlo y entrega el tramo correcto', async () => {
  const n = conVideo({ largo: false }), r = await n.pedir('bytes=0-1');
  assert.equal(r.headers.get('Content-Range'), 'bytes 0-1/' + n.N); assert.deepEqual(await n.datos(r), n.video.subarray(0, 2)); await n.terminar();
});
