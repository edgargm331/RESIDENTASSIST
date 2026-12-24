// Videoclases de Study tal como las sirve Cloudflare: siempre 200 y el archivo completo, aunque se pida un tramo (Range), y con red lenta.
// Con un servidor normal la falla no se ve: hasta la v1.37 el iPhone no arrancaba el video en el primer intento y los capítulos regresaban a 0:00.
// 1) Primera visita, con la app todavía sin instalar: el video arranca y salta de capítulo.
// 2) Clase nueva con la app instalada: salta a un capítulo que aún no baja, y el video se baja una sola vez.
// 3) Sin internet: la clase guardada se reproduce y salta.
// 4) Si un navegador rechaza el video, la clase espera a quedar guardada y arranca sola.
// En Windows, el reproductor de WebKit no pasa por el service worker (en iPhone sí): ahí se comprueban los tramos con fetch.
// Uso: node pruebas/e2e_study_video.cjs   ·   RA_BROWSER=webkit = motor de Safari   ·   MBPS=2 (megabytes por segundo del servidor)
const http = require('http'), fs = require('fs'), path = require('path');
const { launch, motor } = require('./_pw.cjs');
const RAIZ = path.resolve(__dirname, '..'), VEL = Number(process.env.MBPS || 2) * 1048576;
const TIPOS = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2', '.vtt': 'text/vtt; charset=utf-8', '.mp4': 'video/mp4' };
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };
const bajadas = {}, enchufes = new Set();
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, 'http://x').pathname); if (p.endsWith('/')) p += 'index.html';
  const f = path.join(RAIZ, p); if (!f.startsWith(RAIZ) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  const n = fs.statSync(f).size, mp4 = f.endsWith('.mp4'); // sin Accept-Ranges ni Content-Range, como Workers Static Assets
  r.writeHead(200, { 'Content-Type': TIPOS[path.extname(f)] || 'application/octet-stream', 'Content-Length': n, 'Cache-Control': 'public, max-age=0, must-revalidate' });
  if (!mp4) return fs.createReadStream(f).pipe(r);
  bajadas[path.basename(p)] = (bajadas[path.basename(p)] || 0) + 1;
  const b = fs.readFileSync(f); let i = 0; const t = setInterval(() => { if (r.destroyed) return clearInterval(t); r.write(b.subarray(i, i += VEL / 20)); if (i >= n) { clearInterval(t); r.end(); } }, 50);
});
srv.on('connection', (s) => { enchufes.add(s); s.on('close', () => enchufes.delete(s)); });
const abrirClase = async (pg) => { await pg.waitForSelector('.video-main', { timeout: 60000 }); if (!(await pg.isVisible('#atlas-video'))) await pg.click('.video-main summary'); };
/** Pulsa el capítulo i y espera a que la imagen avance desde ahí. */
const capitulo = (pg, i, tope = 30000) => pg.evaluate(async ([i, tope]) => {
  const v = document.getElementById('atlas-video'), b = document.querySelectorAll('.video-main [data-cap-t]')[i], s = Number(b.dataset.capT), t0 = performance.now(); v.muted = true; b.click();
  while (performance.now() - t0 < tope) { await new Promise((f) => setTimeout(f, 150)); if (!v.seeking && !v.paused && v.currentTime > s + 0.4 && v.currentTime < s + 12) return { s, t: +v.currentTime.toFixed(1), espera: +((performance.now() - t0) / 1000).toFixed(1) }; }
  return { s, t: +v.currentTime.toFixed(1), espera: -1, error: v.error && v.error.message, listo: v.readyState, salta: v.seekable.length ? v.seekable.end(0) : 0 };
}, [i, tope]);
(async () => {
  await new Promise((f) => srv.listen(0, '127.0.0.1', f)); const base = 'http://127.0.0.1:' + srv.address().port + '/apps/study/';
  const b = await launch(), ctx = await b.newContext({ viewport: { width: 390, height: 844 } }), pg = await ctx.newPage(), errores = []; pg.on('pageerror', (e) => errores.push(e.message));
  await pg.goto(base + '#mod=tyo&tema=trauma-compartimental'); await abrirClase(pg);
  const puede = await pg.evaluate(() => document.createElement('video').canPlayType('video/mp4; codecs="avc1.640028, mp4a.40.2"'));
  if (puede) {
    const r = await pg.evaluate(async () => { const v = document.getElementById('atlas-video'); v.muted = true; v.play().catch(() => {}); const t0 = performance.now(); while (performance.now() - t0 < 40000) { await new Promise((f) => setTimeout(f, 200)); if (v.currentTime > 1) return +((performance.now() - t0) / 1000).toFixed(1); } return -1; });
    ok('Primera visita: el video arranca', r > 0, r + ' s'); const c = await capitulo(pg, 2); ok('Primera visita: el capítulo salta', c.espera >= 0, JSON.stringify(c));
  }
  await pg.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 120000 });
  if (puede) {
    const otro = await b.newContext({ viewport: { width: 390, height: 844 } }), p2 = await otro.newPage(); await p2.goto(base + '#mod=tyo&tema=trauma-expuestas'); await abrirClase(p2);
    const c = await capitulo(p2, 3, 40000); ok('Primera visita: tocar un capítulo sin haber reproducido también salta', c.espera >= 0, JSON.stringify(c)); await otro.close();
  }
  const tramo = (slug, rango) => pg.evaluate(async ([slug, rango]) => { const t0 = performance.now(), r = await fetch('./galeria/' + slug + '.mp4', { headers: { Range: rango } }), n = (await r.arrayBuffer()).byteLength; return { estado: r.status, n, rango: r.headers.get('Content-Range'), ms: Math.round(performance.now() - t0) }; }, [slug, rango]);
  const s1 = await tramo('r2-dep-menisco-lca', 'bytes=0-1'); ok('El tramo que pide el iPhone llega antes que el video completo', s1.estado === 206 && s1.n === 2 && /^bytes 0-1\/\d+$/.test(s1.rango) && s1.ms < 3000, JSON.stringify(s1));
  await pg.goto(base + '#mod=tyo&tema=r2-ped2-pevac'); await pg.reload(); await abrirClase(pg);
  const pasa = puede && !(motor === 'webkit' && process.platform === 'win32');
  if (pasa) {
    const c = await capitulo(pg, 6); ok('Clase nueva: salta a un capítulo que todavía no baja', c.espera >= 0, JSON.stringify(c));
    const a = await capitulo(pg, 1); ok('Clase nueva: regresa a un capítulo anterior', a.espera >= 0 && a.espera < 6, JSON.stringify(a));
  } else await tramo('r2-ped2-pevac', 'bytes=0-');
  const quedo = await pg.evaluate(async () => { const c = await caches.open('study-videos-v1'); for (let i = 0; i < 240; i++) { if (await c.match('./galeria/r2-ped2-pevac.mp4')) return true; await new Promise((f) => setTimeout(f, 250)); } return false; });
  ok('El video se bajó una sola vez y quedó guardado', quedo && (!pasa || bajadas['r2-ped2-pevac.mp4'] === 1), JSON.stringify(bajadas));
  if (pasa) {
    const r = await pg.evaluate(async () => { const v = document.getElementById('atlas-video'); v.currentTime = 300; await new Promise((f) => setTimeout(f, 600)); let cargas = 0; v.addEventListener('emptied', () => { cargas++; }); v.dispatchEvent(new Event('error')); await new Promise((f) => setTimeout(f, 3500)); return { cargas, t: +v.currentTime.toFixed(1), anda: !v.paused }; });
    ok('Si el video falla, se vuelve a pedir una vez y sigue donde iba', r.cargas === 1 && r.anda && r.t > 299 && r.t < 310, JSON.stringify(r));
  }
  srv.close(); for (const s of enchufes) s.destroy(); // sin internet
  const s2 = await tramo('r2-ped2-pevac', 'bytes=5000000-5000999'); ok('Sin internet: entrega tramos de la clase guardada', s2.estado === 206 && s2.n === 1000, JSON.stringify(s2));
  if (pasa) { const c = await capitulo(pg, 4); ok('Sin internet: la clase guardada salta de capítulo', c.espera >= 0, JSON.stringify(c)); }
  ok('Sin errores de JavaScript', !errores.length, errores.join(' | '));
  console.log(motor + (pasa ? '' : ' (la reproducción con la app instalada se revisa con Chromium; aquí, los tramos)') + ' · ' + pass + '/' + (pass + fail)); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.error('FALLÓ', e.message.slice(0, 500)); process.exit(1); });
