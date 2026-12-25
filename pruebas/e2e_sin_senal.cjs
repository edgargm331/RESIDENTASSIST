// /sin-senal/ de punta a punta, con un servidor propio que se apaga para cortar internet de verdad.
// 1) Se eligen dos apps, se preparan, se apaga el servidor y las dos abren; la página también, y enseña el lanzador.
// 2) Si una app no baja, se dice y se puede reintentar; no se marca «Lista».
// 3) iPhone en Safari: primero pide el ícono. Desde el ícono: deja preparar. Dentro de Instagram: pide abrir en el navegador.
// 4) /las5/<área>/?de=cartel llega a Las 5 de hoy con su área y sin pedir registro.   Y 5) /r1/ enseña las quince especialidades.
// Uso: node pruebas/e2e_sin_senal.cjs        RA_BROWSER=webkit = motor de Safari
const http = require('http'), fs = require('fs'), path = require('path'); const { launch, motor } = require('./_pw.cjs');
const RAIZ = path.resolve(__dirname, '..'), TIPOS = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.ico': 'image/x-icon' };
let bien = 0, mal = 0; const ok = (n, c, d) => { if (c) bien++; else mal++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };
async function sitio() {
  const o = { rompe: '' }, enchufes = new Set(), srv = http.createServer((q, r) => {
    const p = decodeURIComponent(new URL(q.url, 'http://x').pathname); if (o.rompe && p.startsWith(o.rompe)) { r.writeHead(503); return r.end(); } if (p.endsWith('/index.html')) { r.writeHead(307, { Location: p.slice(0, -10) }); return r.end(); }
    let f = path.join(RAIZ, p); if (!f.startsWith(RAIZ)) { r.writeHead(403); return r.end(); } if (fs.existsSync(f) && fs.statSync(f).isDirectory()) { if (!p.endsWith('/')) { r.writeHead(307, { Location: p + '/' }); return r.end(); } f = path.join(f, 'index.html'); }
    if (!fs.existsSync(f)) { r.writeHead(404); return r.end('404'); } r.writeHead(200, { 'Content-Type': TIPOS[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-cache' }); fs.createReadStream(f).pipe(r); });
  srv.on('connection', (s) => { enchufes.add(s); s.on('close', () => enchufes.delete(s)); }); await new Promise((x) => srv.listen(0, '127.0.0.1', x)); o.url = 'http://localhost:' + srv.address().port; o.apaga = () => new Promise((x) => { enchufes.forEach((s) => s.destroy()); srv.close(() => x()); }); return o;
}
const movil = { viewport: { width: 390, height: 844 }, isMobile: motor !== 'firefox', hasTouch: true, locale: 'es-MX' };
const IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1', ANDROID = 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36';
(async () => {
  const b = await launch(), errores = []; const abre = async (ctx) => { const p = await ctx.newPage(); p.on('pageerror', (e) => errores.push(e.message)); return p; };
  { // 1
    const s = await sitio(), c = await b.newContext({ ...movil, userAgent: ANDROID }), p = await abre(c); await p.goto(s.url + '/sin-senal/?de=cartel'); await p.waitForTimeout(500);
    ok('propone cuatro apps', (await p.textContent('#btn-preparar')) === 'Preparar 4 apps'); await p.uncheck('input[value=mg]'); await p.uncheck('input[value=urg]'); ok('cuenta las elegidas', (await p.textContent('#btn-preparar')) === 'Preparar 2 apps');
    await p.click('#btn-preparar'); await p.waitForSelector('#lanzador a >> nth=1', { timeout: 60000 }); ok('las dos quedan «Lista» y salen en el lanzador', (await p.$$eval('.estado.lista', (e) => e.length)) === 2, await p.$$eval('#lanzador a', (e) => e.map((x) => x.textContent).join(', ')));
    await p.waitForTimeout(2500); await s.apaga(); ok('ya no hay internet', await fetch(s.url).then(() => false, () => true));
    for (const [id, n] of [['pedi', 'Pedi'], ['gyo', 'GyO']]) { const q = await abre(c); await q.goto(s.url + '/apps/' + id + '/', { timeout: 30000 }).catch((e) => errores.push(e.message)); await q.waitForTimeout(900); ok('sin internet abre ' + n + ' Assist, completa', (await q.title()).includes(n) && (await q.evaluate(() => document.body.innerText.length)) > 400); await q.close(); }
    const r = await abre(c); await r.goto(s.url + '/sin-senal/', { timeout: 30000 }).catch((e) => errores.push(e.message)); await r.waitForTimeout(3600); ok('sin internet la propia página abre y enseña las dos apps', (await r.$$eval('#lanzador a', (e) => e.length)) === 2 && (await r.evaluate(() => document.querySelector('.escena img').naturalWidth)) > 0); await c.close();
  }
  { // 2
    const s = await sitio(), c = await b.newContext({ ...movil, userAgent: ANDROID }), p = await abre(c); await p.goto(s.url + '/sin-senal/'); await p.waitForTimeout(400); s.rompe = '/apps/urg/'; for (const i of ['mg', 'gyo']) await p.uncheck('input[value=' + i + ']');
    await p.click('#btn-preparar'); await p.waitForSelector('#avance.mal', { timeout: 60000 }); ok('si una app no baja lo dice, y la otra sí queda', /Una app no quedó guardada/.test(await p.textContent('#avance')) && (await p.$$eval('#lanzador a', (e) => e.length)) === 1, await p.textContent('#avance'));
    s.rompe = ''; await p.waitForTimeout(2900); ok('deja reintentar solo la que faltó', (await p.textContent('#btn-preparar')) === 'Preparar 1 app'); await p.click('#btn-preparar'); await p.waitForSelector('#lanzador a >> nth=1', { timeout: 60000 }); ok('al reintentar queda lista', (await p.$$eval('.estado.lista', (e) => e.length)) === 2); await c.close(); await s.apaga();
  }
  { // 3
    const s = await sitio(); const ve = (p, id) => p.evaluate((i) => !document.getElementById(i).hidden, id);
    let c = await b.newContext({ ...movil, userAgent: IPHONE }), p = await abre(c); await p.goto(s.url + '/sin-senal/'); await p.waitForTimeout(700); ok('iPhone en Safari: primero el ícono de inicio, sin botón de preparar', (await ve(p, 's-iphone')) && !(await ve(p, 's-apps'))); await p.click('#btn-seguir'); ok('y si prefiere seguir, lo advierte', (await ve(p, 's-apps')) && /una semana/.test(await p.textContent('#avance'))); await c.close();
    c = await b.newContext({ ...movil, userAgent: IPHONE }); await c.addInitScript(() => Object.defineProperty(navigator, 'standalone', { get: () => true })); p = await abre(c); await p.goto(s.url + '/sin-senal/'); await p.waitForTimeout(700); ok('desde el ícono del iPhone: directo a preparar', !(await ve(p, 's-iphone')) && (await ve(p, 's-apps'))); await c.close();
    c = await b.newContext({ ...movil, userAgent: IPHONE + ' Instagram 334.0.0.42.95' }); p = await abre(c); await p.goto(s.url + '/sin-senal/'); await p.waitForTimeout(500); ok('dentro de Instagram: pide abrirla en Safari', (await ve(p, 's-interno')) && !(await ve(p, 's-apps')) && /Safari/.test(await p.textContent('#s-interno h2'))); await c.close();
    // 4 y 5
    c = await b.newContext({ ...movil, userAgent: ANDROID }); p = await abre(c); for (const [ruta, area, n] of [['pediatria', 'pedi', 'Pediatría'], ['gine', 'gyo', 'Ginecología']]) { await p.goto(s.url + '/las5/' + ruta + '/?de=cartel'); await p.waitForURL(/diagnostico/); await p.waitForSelector('.opt', { timeout: 20000 }); const u = new URL(p.url()); ok('/las5/' + ruta + '/ llega a Las 5 de ' + n, u.searchParams.get('area') === area && u.searchParams.get('de') === 'cartel' && (await p.getAttribute('[data-diag-area].active', 'data-diag-area')) === area); }
    await p.goto(s.url + '/las5/'); await p.waitForURL(/diagnostico/); ok('/las5/ llega a la mezcla de áreas', !new URL(p.url()).searchParams.has('area'));
    await p.goto(s.url + '/r1/'); await p.waitForTimeout(400); ok('/r1/ enseña las 15 especialidades y nada se sale a lo ancho', (await p.$$eval('.lanzador a', (e) => e.length)) === 15 && !(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth))); await c.close(); await s.apaga();
  }
  ok('sin errores de JavaScript', !errores.length, errores.slice(0, 3).join(' | ')); await b.close(); console.log(`\n${motor}: ${bien} bien · ${mal} mal`); process.exitCode = mal ? 1 : 0;
})();
