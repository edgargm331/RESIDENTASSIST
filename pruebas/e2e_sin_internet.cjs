// Sin internet, de verdad: abre el Hub y cada app una vez con red, espera a que queden guardados, corta internet y los vuelve a abrir.
// 1) Cada una: queda guardada, abre sin red por su carpeta, no le falta ningún archivo propio y no hay errores de JavaScript.
//    Y quien llega de la portada por primera vez no ve que se recargue sola ni que anuncie una versión nueva que no existe; cuando sí la hay, la anuncia.
// 2) Hub: además, ningún ícono roto y abre también la dirección que termina en index.html.
// 3) Recetario: todo sin red desde cero → crear la cuenta, importar un borrador, sugerencias CIE-10, emitir la receta con su PDF,
//    volver a entrar con el PIN y pasar el autodiagnóstico completo.
// 4) Recetario, con red lenta (0.4 s por archivo): se publica otra versión → la página nueva trae SU catálogo, sale la barra, «Actualizar»
//    pregunta si hay una receta sin emitir, deja solo la versión nueva y sin internet abre esa, completa. (Solo con el servidor propio.)
// Trae su propio servidor, que redirige /x/index.html a /x/ igual que Cloudflare: con uno que no redirige, la falla del Recetario
// (v1.0 a v1.63 nunca se guardó en el sitio publicado) no se veía. Cortar internet = apagar ese servidor: así tampoco le llega al
// service worker (setOffline de Playwright, en WebKit, solo alcanza a la página). Cada prueba confirma que de verdad no hay red.
// Uso:  node pruebas/e2e_sin_internet.cjs                (todas menos Study, que baja cientos de archivos)
//       node pruebas/e2e_sin_internet.cjs receta hub     (solo esas)
//       BASE=https://residentassist.app node pruebas/e2e_sin_internet.cjs     (lo publicado; con Chromium)
// JUNTAS=<n> páginas a la vez (3); TOPE_S=<segundos> para quedar guardada (40); RA_BROWSER=webkit = motor de Safari.
const http = require('http'), fs = require('fs'), path = require('path');
const { launch, motor } = require('./_pw.cjs');
const RAIZ = path.resolve(__dirname, '..');
const JUNTAS = Number(process.env.JUNTAS || 3), TOPE = Number(process.env.TOPE_S || 40) * 1000, X = motor === 'webkit' ? 6 : 1, PIN = '482913';
const PUBLICADO = (process.env.BASE || '').replace(/\/$/, '');
const APPS = fs.readdirSync(path.join(RAIZ, 'apps')).filter((a) => a !== 'study' && fs.existsSync(path.join(RAIZ, 'apps', a, 'sw.js'))).sort();
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };
const TIPOS = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.txt': 'text/plain' };
const VREC = (/receta-assist-v([\d.]+)/.exec(fs.readFileSync(path.join(RAIZ, 'apps/receta/sw.js'), 'utf8')) || [])[1];

/** Un sitio propio por prueba. `otra.version` = el Recetario que se publica después; `otra.sw` = la app que publica otra versión; `otra.espera` = red lenta (ms por archivo). */
async function comoCloudflare() {
  const otra = { version: '', espera: 0, sw: '' }, enchufes = new Set();
  const srv = http.createServer(async (q, r) => {
    const p = decodeURIComponent(new URL(q.url, 'http://x').pathname);
    if (otra.espera) await new Promise((x) => setTimeout(x, otra.espera));
    if (p.endsWith('/index.html')) { r.writeHead(307, { Location: p.slice(0, -10) }); return r.end(); }
    let f = path.join(RAIZ, p); if (!f.startsWith(RAIZ)) { r.writeHead(403); return r.end(); }
    if (fs.existsSync(f) && fs.statSync(f).isDirectory()) { if (!p.endsWith('/')) { r.writeHead(307, { Location: p + '/' }); return r.end(); } f = path.join(f, 'index.html'); }
    if (!fs.existsSync(f)) { r.writeHead(404, { 'Content-Type': 'text/html' }); return r.end('404'); }
    r.writeHead(200, { 'Content-Type': TIPOS[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'public, max-age=0, must-revalidate' });
    if (otra.version && /^\/apps\/receta\/(?:sw\.js)?$/.test(p)) return r.end(fs.readFileSync(f, 'utf8').split(VREC).join(otra.version));
    if (otra.version && p === '/apps/receta/catalogo.js') return r.end(fs.readFileSync(f, 'utf8') + '\nwindow.CATALOGO_DE = "' + otra.version + '";');
    if (otra.sw && p === '/apps/' + otra.sw + '/sw.js') return r.end(fs.readFileSync(f, 'utf8') + '\n// otra versión');
    fs.createReadStream(f).pipe(r);
  });
  srv.on('connection', (s) => { enchufes.add(s); s.on('close', () => enchufes.delete(s)); });
  const abrir = (puerto) => new Promise((listo, mal) => { srv.once('error', mal); srv.listen(puerto, '127.0.0.1', listo); });
  await abrir(0); const { port } = srv.address();
  const cortar = () => new Promise((listo) => { srv.close(listo); enchufes.forEach((s) => s.destroy()); });
  return { base: 'http://localhost:' + port, otra, cortar, volver: () => abrir(port) };
}

const BORRADOR = () => {
  const ahora = Date.now();
  return JSON.stringify({ formato: 'ra-receta-borrador', version: '1.0.0', id: 'b_V164TEST01', creado: new Date(ahora).toISOString(), expira: new Date(ahora + 600000).toISOString(), origen: { app: 'mg', nombre: 'MG Assist', version: '1.5.6', protocolo: 'faringo' }, paciente: { nombre: 'Rosa Prueba Sin Red', edad: 41, edadMeses: null, sexo: 'F', pesoKg: 68, tallaCm: 160, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: '' } }, diagnostico: { texto: 'Faringitis ficticia', cie10: 'J02.9' }, signos: { ta: '', fc: '', temp: '' }, items: [{ origenKey: 'amoxicilina', catId: 'amoxicilina', gen: 'Amoxicilina', pres: 'cápsulas de 500 mg', via: 'oral', dosis: '1 cápsula (500 mg)', mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: 'cápsulas', ind: '', sig: '1 cápsula cada 12 h por 10 días', grupoOrigen: '' }], indicaciones: 'Reposo ficticio', alertas: [] });
};

(async () => {
  const pedidas = process.argv.slice(2), lista = pedidas.length ? pedidas : ['hub', ...APPS], b = await launch(), t0 = Date.now();

  /** Abre con red y espera a que el service worker quede activo. */
  const guardar = async (id) => {
    const sitio = PUBLICADO ? null : await comoCloudflare(), base = PUBLICADO || sitio.base;
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, acceptDownloads: true }), p = await ctx.newPage();
    const v = { ctx, p, sitio, base, dir: base + (id === 'hub' ? '/' : '/apps/' + id + '/'), sinRed: false, cortada: false, faltan: new Set(), errs: [], listo: '' };
    p.on('requestfailed', (r) => { const u = r.url(); if (v.sinRed && u.startsWith(base) && !/cdn-cgi|\/sw\.js$|robots\.txt/.test(u)) v.faltan.add(u.replace(base, '')); });
    p.on('response', (r) => { if (v.sinRed && r.status() >= 400 && !/robots\.txt/.test(r.url())) v.faltan.add(r.status() + ' ' + r.url().replace(base, '')); });
    p.on('pageerror', (e) => { if (!/cdn-cgi/.test(e.stack || '')) v.errs.push(e.message); });
    await p.goto(v.dir, { waitUntil: 'load', timeout: 40000 });
    const ini = Date.now(); let estado = '';
    while (Date.now() - ini < TOPE && estado !== 'activo') { try { estado = await p.evaluate(async () => { if (!('serviceWorker' in navigator)) return 'sin soporte'; const r = await navigator.serviceWorker.getRegistration(); return r && r.active ? 'activo' : r ? 'instalando' : 'sin registro'; }); } catch (_) { /* la página se recargó sola al estrenar el sw */ } if (estado !== 'activo') await p.waitForTimeout(250); }
    v.listo = estado; await p.waitForTimeout(900);
    return v;
  };
  const cortar = async (v) => { await v.ctx.setOffline(true); if (v.sitio) await v.sitio.cortar(); v.faltan.clear(); v.sinRed = true; };
  const volver = async (v) => { v.sinRed = false; if (v.sitio) await v.sitio.volver(); await v.ctx.setOffline(false); };
  /** Abre una dirección y confirma que de verdad no hay red, ni para la página ni para su service worker. */
  const abrir = async (v, u) => {
    try {
      const r = await v.p.goto(u, { waitUntil: 'load', timeout: 15000 }), mide = () => v.p.evaluate(() => document.body.innerText.length);
      let letras = 0, igual = 0; // ya pintada = el texto deja de crecer (con la computadora cargada, tarda)
      for (let i = 0; i < 25 && igual < 3; i++) { await v.p.waitForTimeout(350); const n = await mide(); igual = n > 150 && n === letras ? igual + 1 : 0; letras = n; }
      const hayRed = await v.p.evaluate(() => fetch('/robots.txt?' + Date.now()).then((x) => x.ok, () => false));
      v.cortada = v.sinRed && !hayRed; return { estado: r ? r.status() : 200, letras };
    } catch (e) { return { estado: (e.message.match(/net::\w+/) || [e.message.slice(0, 60)])[0], letras: 0 }; }
  };

  const una = async (id) => {
    const v = await guardar(id); await cortar(v);
    const r = await abrir(v, v.dir), nombre = id === 'hub' ? 'Hub' : id;
    ok(`${nombre}: queda guardada y sin internet abre completa`, v.listo === 'activo' && v.cortada && r.estado === 200 && r.letras > 150 && !v.faltan.size && !v.errs.length, [v.listo, v.cortada ? 'sin red' : 'LA RED NO SE CORTÓ', r.estado, r.letras + ' letras', [...v.faltan].slice(0, 4).join(', '), v.errs.join(' ; ')].filter(Boolean).join(' · '));
    if (id === 'hub') {
      const rotos = await v.p.evaluate(async () => { document.querySelectorAll('img').forEach((i) => { i.loading = 'eager'; }); await new Promise((s) => setTimeout(s, 500)); return { total: document.images.length, rotos: [...document.images].filter((i) => i.complete && !i.naturalWidth).map((i) => i.getAttribute('src')) }; });
      ok('Hub: sin internet se ven todos los íconos', rotos.total >= 21 && !rotos.rotos.length, `${rotos.total} imágenes, ${rotos.rotos.length} rotas`);
      const ix = await abrir(v, v.base + '/index.html'); ok('Hub: sin internet también abre /index.html', v.cortada && ix.estado === 200 && ix.letras > 150, JSON.stringify(ix));
      await volver(v); const con = await abrir(v, v.base + '/index.html'); ok('Hub: con internet, /index.html lleva a la carpeta', con.estado === 200 && con.letras > 150 && v.p.url() === v.base + '/', v.p.url());
    }
    if (id === 'receta') await recetaSinRed(v);
    await v.ctx.close(); if (v.sitio) await v.sitio.cortar().catch(() => {});
  };

  /** La portada ya controla la página (su service worker cubre todo el sitio): la app no debe creer que por eso ya había otra versión suya. */
  const CALLADAS = ['anest', 'geri', 'psiq', 'ritmo'], v2 = (base, id) => base + '/apps/' + id + '/?r=2';
  const primera = async (id) => {
    const sitio = PUBLICADO ? null : await comoCloudflare(), base = PUBLICADO || sitio.base, ctx = await b.newContext({ viewport: { width: 390, height: 844 } }), p = await ctx.newPage(); let cargas = 0;
    await p.goto(base + '/', { waitUntil: 'load', timeout: 40000 }); const portada = await p.waitForFunction(() => !!navigator.serviceWorker.controller, null, { timeout: TOPE }).then(() => true, () => false);
    p.on('load', () => { cargas++; }); await p.goto(base + '/apps/' + id + '/', { waitUntil: 'load', timeout: 40000 });
    const suya = await p.waitForFunction((a) => ((navigator.serviceWorker.controller || {}).scriptURL || '').endsWith('/apps/' + a + '/sw.js'), id, { timeout: TOPE }).then(() => true, () => false); await p.waitForTimeout(1500);
    const anuncio = () => p.evaluate(() => [...document.querySelectorAll('#pwa-update-bar, #sheet')].filter((e) => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden' && /versi[oó]n/i.test(e.textContent)).map((e) => e.textContent.replace(/\s+/g, ' ').trim().slice(0, 60)).join(' | ')), aviso = await anuncio();
    ok(`${id}: la primera visita desde la portada no se recarga sola ni anuncia otra versión`, portada && suya && cargas === 1 && !aviso, [portada ? '' : 'la portada no quedó guardada', suya ? '' : 'la app no quedó guardada', cargas === 1 ? '' : cargas + ' cargas', aviso].filter(Boolean).join(' · '));
    if (sitio && suya && !CALLADAS.includes(id)) { // esas cuatro cambian de versión sin avisar
      sitio.otra.sw = id; cargas = 0; await p.goto(v2(base, id), { waitUntil: 'load', timeout: 40000 }); let dice = '';
      for (const ini = Date.now(); !dice && Date.now() - ini < TOPE;) { await p.waitForTimeout(400); dice = await anuncio().catch(() => ''); }
      ok(`${id}: cuando sí hay otra versión, la anuncia y espera a que la aceptes`, !!dice && cargas === 1, dice || 'no la anunció');
    }
    await ctx.close(); if (sitio) await sitio.cortar().catch(() => {});
  };

  const perfil = (p) => p.evaluate(() => { localStorage.setItem('ra_v1_med_nombre', 'Dr. Prueba Sin Red'); localStorage.setItem('ra_v1_med_cedula', '7654321'); localStorage.setItem('ra_v1_med_domicilio', 'Centro'); });
  const crearCuenta = async (p) => {
    await p.fill('#v-create-pin', PIN); await p.fill('#v-create-pin2', PIN); await p.click('#btn-vault-create');
    await p.waitForSelector('#modal-recovery.open', { timeout: 8000 * X }); const code = await p.textContent('#rec-code-display');
    await p.click('#btn-rec-ack'); await p.fill('#rec-confirm-4', (code || '').replace(/[^A-Z0-9]/gi, '').slice(-4)); await p.click('#btn-rec-ack');
  };
  const entrar = async (p) => { await p.waitForSelector('#v-unlock-pin', { state: 'visible', timeout: 10000 * X }); await p.fill('#v-unlock-pin', PIN); await p.click('#btn-unlock-pin'); };
  const importar = async (p) => { await p.waitForSelector('#modal-importar.open', { timeout: 10000 * X }); await p.click('#btn-imp-ok'); await p.waitForTimeout(400); await p.click('#btn-px-save'); await p.waitForTimeout(400); };

  /** De cero y sin internet: cuenta, paciente, CIE-10, receta con PDF, volver a entrar y autodiagnóstico. */
  const recetaSinRed = async (v) => {
    const { p } = v; let paso = 'crear la cuenta';
    try {
      await perfil(p); await p.evaluate((x) => sessionStorage.setItem('ra_v1_receta_inbox', x), BORRADOR());
      await p.goto(v.dir + '?de=mg#importar', { waitUntil: 'load' }); await p.waitForTimeout(500); // como llega desde una especialidad
      await crearCuenta(p);
      paso = 'importar el borrador'; await importar(p);
      paso = 'sugerencias CIE-10'; await p.click('[data-tab="receta"]'); await p.waitForTimeout(250); await p.focus('#rx-diag');
      await p.waitForFunction(() => !!window.RACIE10, null, { timeout: 8000 * X }); await p.waitForTimeout(300); await p.fill('#rx-cie10', 'J03');
      const sug = (await p.waitForSelector('.ra-cie10-menu .ra-cie10-opt', { timeout: 6000 }).then((e) => e.textContent())) || '';
      await p.keyboard.press('Escape'); await p.fill('#rx-cie10', 'J02.9'); await p.click('#rx-indic');
      paso = 'emitir con PDF'; const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 15000 * X }), p.click('#btn-rx-emit-pdf')]); await p.waitForTimeout(600);
      const kpi = await p.evaluate(() => document.getElementById('kpi-rx').textContent.trim());
      ok('Recetario sin internet: cuenta nueva, paciente, sugerencias CIE-10 y receta emitida con su PDF', /J03/.test(sug) && kpi === '1' && /R-000001.*\.pdf$/i.test(dl.suggestedFilename()), `${dl.suggestedFilename()} · CIE-10 «${sug.trim().slice(0, 40)}»`);
      paso = 'volver a entrar'; await p.reload({ waitUntil: 'load' }); await entrar(p);
      const sigue = await p.waitForFunction(() => document.getElementById('kpi-rx').textContent.trim() === '1', null, { timeout: 10000 * X }).then(() => true).catch(() => false);
      ok('Recetario sin internet: al volver a abrir y entrar con el PIN, la receta sigue ahí', sigue);
      paso = 'autodiagnóstico'; await p.evaluate(() => document.getElementById('btn-run-selftest').click());
      const st = await p.waitForFunction(() => { const m = /(\d+)\/(\d+) (?:pruebas )?aprobadas/.exec((document.getElementById('selftest-output') || {}).textContent || ''); return m ? [m[1], m[2], document.getElementById('selftest-output').textContent.slice(0, 300)] : null; }, null, { timeout: motor === 'webkit' ? 200000 : 90000 }).then((h) => h.jsonValue()); // el cifrado lo hace lento: ~20 s
      ok('Recetario sin internet: autodiagnóstico completo', st[0] === st[1] && Number(st[1]) >= 172, st[0] === st[1] ? `${st[0]}/${st[1]}` : st[2]);
    } catch (e) { ok('Recetario sin internet: ' + paso, false, e.message.split('\n')[0]); }
    ok('Recetario sin internet: nada le faltó y sin errores de JavaScript', !v.faltan.size && !v.errs.length, [...v.faltan, ...v.errs].join(' ; '));
  };

  /** Se publica otra versión y la red va lenta: la barra sale, «Actualizar» cuida la receta sin emitir y no deja la versión a medias. */
  const actualizarRecetario = async () => {
    const v = await guardar('receta'), { p, sitio } = v, W = motor === 'webkit' ? 3 : 1;
    const ver = () => p.evaluate(async () => ({ pagina: document.querySelector('h1 .spec-pill').textContent, catalogo: window.CATALOGO_DE || 'el anterior', n: (window.RECETA_CATALOGO || []).length, guardadas: (await caches.keys()).filter((k) => /^receta-/.test(k)).join(' ') }));
    await perfil(p); await p.goto(v.dir + '?r=1', { waitUntil: 'load' }); await p.waitForTimeout(400); await crearCuenta(p); await p.waitForTimeout(400);
    sitio.otra.version = '99.0'; sitio.otra.espera = 400;
    await p.evaluate((x) => sessionStorage.setItem('ra_v1_receta_inbox', x), BORRADOR());
    await p.goto(v.dir + '?r=2#importar', { waitUntil: 'load', timeout: 40000 }); const una = await ver();
    ok('Recetario, versión nueva: a la primera abre la página nueva con SU catálogo, no el guardado', una.pagina === 'v99.0' && una.catalogo === '99.0', JSON.stringify(una));
    await entrar(p); await importar(p);
    const barra = await p.waitForSelector('#pwa-update-bar:not(.hidden)', { timeout: 15000 * W }).then(() => true).catch(() => false);
    const items = () => p.evaluate(() => document.getElementById('rx-items-count').textContent.trim());
    let pregunta = '', tras = '';
    if (barra) {
      await p.click('#btn-pwa-reload'); await p.waitForSelector('#modal-confirm.open', { timeout: 4000 }).catch(() => {});
      pregunta = await p.evaluate(() => (document.querySelector('#modal-confirm.open #confirm-msg') || {}).textContent || '');
      await p.click('#btn-confirm-cancel').catch(() => {}); await p.waitForTimeout(700); tras = (await items()) + ' medicamento · ' + (await ver()).guardadas;
    }
    ok('Recetario, versión nueva: con una receta sin emitir, «Actualizar» pregunta y «Cancelar» la deja intacta', barra && /receta sin emitir/.test(pregunta) && /^1 /.test(tras), JSON.stringify({ barra, pregunta, tras }));
    if (barra) { await p.click('#btn-pwa-reload'); await p.waitForSelector('#modal-confirm.open', { timeout: 4000 }).catch(() => {}); await Promise.all([p.waitForNavigation({ waitUntil: 'load', timeout: 20000 * W }).catch(() => {}), p.click('#btn-confirm-ok')]); }
    await p.waitForTimeout(600); const dos = await ver();
    ok('Recetario, versión nueva con red lenta: al confirmar queda solo la versión nueva', barra && dos.guardadas === 'receta-assist-v99.0' && dos.pagina === 'v99.0', JSON.stringify(dos));
    await p.waitForTimeout(2500); await cortar(v);
    const r = await abrir(v, v.dir), tres = await ver().catch(() => ({}));
    ok('Recetario, versión nueva: sin internet abre esa, completa', v.cortada && r.estado === 200 && tres.pagina === 'v99.0' && tres.catalogo === '99.0' && tres.n === 403 && !v.faltan.size && !v.errs.length, JSON.stringify({ cortada: v.cortada, ...r, ...tres, faltan: [...v.faltan], errs: v.errs }));
    await v.ctx.close();
  };

  const cola = lista.map((id) => [id, () => una(id)]);
  lista.filter((id) => id !== 'hub').forEach((id) => cola.push([id + ', primera visita', () => primera(id)]));
  if (!PUBLICADO && lista.includes('receta')) cola.push(['Recetario, versión nueva', actualizarRecetario]);
  await Promise.all(Array.from({ length: Math.min(JUNTAS, cola.length) }, async () => { while (cola.length) { const [id, fn] = cola.shift(); await fn().catch((e) => ok(id + ': la prueba no terminó', false, e.message.split('\n')[0])); } }));
  await b.close();
  console.log(`\n${pass}/${pass + fail} comprobaciones sin internet en ${PUBLICADO ? PUBLICADO.replace(/^https?:\/\//, '') : 'servidor propio'} (${Math.round((Date.now() - t0) / 1000)} s, ${motor})`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
