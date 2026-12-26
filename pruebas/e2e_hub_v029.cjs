// Prueba E2E Hub v0.29 «Guardia primero»: vistas con barra inferior en 390 px y Hub clásico en computadora.
// Hub v0.33: modo Consultorio elegible (Plan Consultorio pasos 1 y 2). Hub v0.34: alta en 3 pantallas. Hub v0.35: Copiloto clínico.
// Hub v0.45: primero pregunta quién eres (página principal, e2e_principal.cjs); la bienvenida en 30 s sale después de «Ahora no».
// Uso: BASE=http://localhost:8111 node pruebas/e2e_hub_v029.cjs
const { launch } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111';
const PUENTE = process.env.PUENTE || 'http://localhost:8788', TOKEN = 'token-ra-prueba-0123456789'; // Hub v0.35: Copiloto con el puente local
let pass = 0, fail = 0;
const ok = (name, cond, extra) => { if (cond) pass++; else fail++; console.log((cond ? '✅ ' : '❌ ') + name + (extra ? '  — ' + extra : '')); };

(async () => {
  const b = await launch();
  const errs = [];
  try {
    // ---------- iPhone 390 × 844, tema oscuro ----------
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const p = await ctx.newPage();
    p.on('pageerror', (e) => errs.push('390: ' + e.message));
    await p.goto(BASE + '/', { waitUntil: 'networkidle' });
    const boot = await p.evaluate(() => ({
      ver: document.querySelector('.ver-pill').textContent.trim(),
      tabs: document.body.classList.contains('ra-tabs'),
      view: document.body.dataset.raView,
      tabCount: document.querySelectorAll('#ra-tabbar .ra-tab').length,
      h: document.documentElement.scrollHeight,
      quick: document.querySelectorAll('#quick-strip [data-quick]').length,
      greet: document.getElementById('ra-greet-h').textContent,
      planMini: document.getElementById('ra-plan-mini-name').textContent,
      barInMas: !!document.querySelector('#ra-mas-slot #plan-session-bar'),
      launches: document.querySelectorAll('#spec-grid [data-launch]').length,
      ls: Object.keys(localStorage).filter((k) => !/^(ra_v1_theme|tyo_theme_v2|tyo_dark)$/.test(k)).length
    }));
    ok('Hub v0.45 en 390 px arranca en Inicio con barra de 5 pestañas', boot.ver === 'v0.45' && boot.tabs && boot.view === 'inicio' && boot.tabCount === 5, JSON.stringify(boot));
    ok('Hub v0.37: el buscador #global-search tiene nombre para lector de pantalla', await p.evaluate(() => { const g = document.getElementById('global-search'); return !!g && g.getAttribute('aria-label') === 'Buscar especialidad, escala o diagnóstico CIE-10'; }));
    ok('Hub v0.38: los buscadores de CIE-10, CIE-9-MC, CNIS y evidencia tienen nombre para lector de pantalla', await p.evaluate((esperado) => Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute('aria-label') === esperado[id]; }), {"cie10-search": "Buscar diagnóstico CIE-10 por nombre, código o sigla", "dgis-cie9-q": "Buscar procedimiento CIE-9-MC por nombre o código", "dgis-cnis-q": "Buscar medicamento del CNIS por principio activo o clave", "f4-rag-q": "Buscar evidencia en los temas aprobados de Study"}));
    ok('Hub v0.38 carga RASheet 1.0 (teclado iOS y deslizar para cerrar) y sincroniza --ra-vvh', await p.evaluate(() => !!window.RASheet && window.RASheet.version === '1.0.0' && document.documentElement.style.getPropertyValue('--ra-vvh') !== ''));
    ok('Inicio cabe en ~1 pantalla (≤ 1.3 × 844 px) con 8 accesos en «Tus apps»', boot.h <= 1100 && boot.quick === 8, 'h=' + boot.h + ', quick=' + boot.quick);
    ok('Saludo y línea de plan sincronizada con #hub-plan-pill', /^Buen(os|as) /.test(boot.greet) && boot.planMini === 'Gratis Offline', boot.greet + ' | ' + boot.planMini);
    ok('Barra de sesión vive en «Más» en móvil y siguen las 21 apps; arranque sin claves nuevas (solo las de tema de siempre)', boot.barInMas && boot.launches === 21 && boot.ls === 0, 'ls=' + boot.ls);

    const vis = (sel) => p.evaluate((s) => { const e = document.querySelector(s); return !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden'; }, sel);
    const views = { inicio: ['.hero', '#sec-ritmo-hoy'], apps: ['#sec-especialidades'], estudio: ['#sec-estudio'], mas: ['#sec-mas', '#sec-nucleo', '#sec-plan-workspace', '.site-foot'] };
    const hiddenIn = { inicio: '#sec-especialidades', apps: '.hero', estudio: '#sec-nucleo', mas: '#sec-ritmo-hoy' };
    for (const v of Object.keys(views)) {
      await p.click('.ra-tab[data-ra-tab="' + v + '"]');
      const shown = []; for (const s of views[v]) shown.push(await vis(s));
      const hid = !(await vis(hiddenIn[v]));
      const active = await p.evaluate((vv) => document.querySelector('.ra-tab.active').dataset.raTab === vv && document.body.dataset.raView === vv, v);
      ok('Vista «' + v + '» muestra solo sus secciones y marca su pestaña', shown.every(Boolean) && hid && active, JSON.stringify({ shown, hid, active }));
    }

    // Funciones reubicadas: todas abren su hoja de siempre
    await p.click('#btn-cie10'); await p.waitForSelector('#modal-cie10.open', { timeout: 4000 });
    ok('Pestaña CIE-10 (#btn-cie10) abre la biblioteca', true);
    await p.click('#btn-close-cie10');
    const sheets = [['#btn-open-profile', '#modal-settings', '#btn-close-settings'], ['#btn-open-cloud', '#modal-cloud', '#btn-close-cloud'], ['#btn-open-dgis', '#modal-dgis', '#btn-close-dgis'], ['#btn-open-fase4', '#modal-fase4', '#btn-close-fase4'], ['#foot-open-legal', '#modal-legal', '#btn-close-legal']];
    for (const [btn, modal, close] of sheets) {
      await p.click('.ra-tab[data-ra-tab="mas"]');
      let opened = false;
      try { await p.click(btn, { timeout: 4000 }); await p.waitForSelector(modal + '.open', { timeout: 4000 }); opened = true; } catch (_) {}
      ok('«Más» → ' + btn + ' abre ' + modal, opened);
      if (opened) await p.click(close);
    }
    await p.click('.ra-tab[data-ra-tab="mas"]');
    await p.click('#plan-preview-pills [data-plan-preview="enarm"]');
    ok('«Más» conserva la comparación por plan (#plan-preview-pills)', await p.evaluate(() => document.querySelector('#plan-preview-pills .active').dataset.planPreview === 'enarm'));

    // Apps: filtros, enfoque y fijar
    await p.click('.ra-tab[data-ra-tab="apps"]');
    await p.click('#wedge-focus-bar [data-wedge-pick="wedge_enarm"]');
    const enarmN = await p.evaluate(() => document.querySelectorAll('#spec-grid [data-launch]').length);
    await p.click('#filter-pills [data-filter="all"]');
    await p.click('#spec-grid [data-pin="mg"]');
    const favs = await p.evaluate(() => JSON.parse(localStorage.getItem('ra_v1_fav_specs') || '[]'));
    ok('«Apps» filtra por enfoque (3) y fija con la estrella (ra_v1_fav_specs)', enarmN === 3 && favs.includes('mg'), 'enarm=' + enarmN + ', favs=' + favs);
    await p.click('#spec-grid [data-pin="mg"]');

    // «Ver planes» e «Editar» llevan a su vista
    await p.click('.ra-tab[data-ra-tab="inicio"]');
    await p.click('#ra-plan-mini');
    const v1 = await p.evaluate(() => document.body.dataset.raView);
    await p.click('.ra-tab[data-ra-tab="inicio"]');
    await p.click('.ra-quick-edit');
    const v2 = await p.evaluate(() => document.body.dataset.raView);
    ok('«Ver planes» abre Más y «Editar» abre Apps', v1 === 'mas' && v2 === 'apps', v1 + '/' + v2);

    // Ancla vieja #sec-especialidades sigue funcionando (enlaces desde otras páginas)
    await p.goto(BASE + '/#sec-especialidades', { waitUntil: 'networkidle' });
    ok('Enlace /#sec-especialidades abre la vista Apps', await p.evaluate(() => document.body.dataset.raView === 'apps'));

    // Desbordamiento 0 px en las 4 vistas, oscuro y claro
    const over = [];
    for (const theme of ['dark', 'light']) {
      await p.evaluate((t) => { if (document.body.classList.contains('dark') !== (t === 'dark')) document.getElementById('btn-theme').click(); }, theme);
      for (const v of Object.keys(views)) {
        await p.click('.ra-tab[data-ra-tab="' + v + '"]');
        const o = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
        if (o > 0) over.push(theme + '/' + v + '=' + o);
      }
    }
    ok('0 px de desbordamiento horizontal en 390 px (4 vistas × oscuro/claro)', over.length === 0, over.join(', '));
    await ctx.close();

    // ---------- Hub v0.33 · Plan Consultorio (pasos 1 y 2): modo elegible ----------
    const ctxC = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const c = await ctxC.newPage();
    c.on('pageerror', (e) => errs.push('consultorio: ' + e.message));
    await c.goto(BASE + '/', { waitUntil: 'networkidle' });
    const c0 = await c.evaluate(() => ({ modo: localStorage.getItem('ra_v1_hub_modo'), consVis: getComputedStyle(document.getElementById('ra-tabbar-cons')).display, guardVis: getComputedStyle(document.getElementById('ra-tabbar')).display }));
    ok('Hub v0.33 arranca en modo Guardia sin escribir ra_v1_hub_modo y oculta la barra del consultorio', c0.modo === null && c0.consVis === 'none' && c0.guardVis === 'flex', JSON.stringify(c0));
    await c.click('.ra-tab[data-ra-tab="mas"]');
    await c.click('#hub-modo-pills [data-hub-modo="consultorio"]');
    const c1 = await c.evaluate(() => ({
      modo: localStorage.getItem('ra_v1_hub_modo'), cls: document.body.classList.contains('ra-modo-consultorio'), view: document.body.dataset.raView,
      consVis: getComputedStyle(document.getElementById('ra-tabbar-cons')).display, guardVis: getComputedStyle(document.getElementById('ra-tabbar')).display,
      btns: Array.from(document.querySelectorAll('#ra-tabbar-cons .ra-tab')).map((x) => (x.textContent || '').trim() || x.getAttribute('aria-label')),
      dias: document.querySelectorAll('#cons-days .cons-day').length, hoy: !!document.querySelector('#cons-days .cons-day.hoy'),
      agendaVis: document.getElementById('sec-agenda').getClientRects().length > 0
    }));
    ok('Modo Consultorio: barra Agenda · Pacientes · (+) · Guardia · Más, abre en Agenda con la semana y guarda ra_v1_hub_modo', c1.modo === 'consultorio' && c1.cls && c1.view === 'agenda' && c1.consVis === 'flex' && c1.guardVis === 'none' && JSON.stringify(c1.btns) === JSON.stringify(['Agenda', 'Pacientes', '¿Qué quieres hacer?', 'Guardia', 'Más']) && c1.dias === 7 && c1.hoy && c1.agendaVis, JSON.stringify(c1));
    await c.click('#btn-accion-plus');
    await c.waitForSelector('#modal-accion.open', { timeout: 4000 });
    const hoja = await c.evaluate(() => Array.from(document.querySelectorAll('#modal-accion [data-accion]')).map((a) => [a.dataset.accion, a.getAttribute('href')]));
    const permitidas = ['estudios', 'receta', 'cita', 'nota', 'informe', 'paciente', 'caja'];
    ok('(+) abre «¿Qué quieres hacer?» con 9 opciones que abren funciones existentes (Recetario #accion=, Escriba #dictar, Copiloto, Caja)', hoja.length === 9 && hoja.every(([acc, href]) => acc === 'copiloto' ? href === null : (acc === 'dictar' ? /^\.\/apps\/[a-z]+\/#dictar$/.test(href) : (permitidas.includes(acc) && href === './apps/receta/#accion=' + acc))), JSON.stringify(hoja));
    await c.selectOption('#accion-escriba-app', 'pedi');
    const escApp = await c.evaluate(() => ({ href: document.getElementById('accion-dictar').getAttribute('href'), key: localStorage.getItem('ra_v1_hub_escriba_app') }));
    ok('«Grabar consulta» abre el Escriba de la especialidad elegida (ra_v1_hub_escriba_app)', escApp.href === './apps/pedi/#dictar' && escApp.key === 'pedi', JSON.stringify(escApp));
    await c.click('#btn-close-accion');
    await c.click('#ra-tabbar-cons .ra-tab[data-ra-tab-cons="pacientes"]');
    const pac = await c.evaluate(() => ({ view: document.body.dataset.raView, vis: document.getElementById('sec-pacientes').getClientRects().length > 0, links: Array.from(document.querySelectorAll('#sec-pacientes a')).every((a) => /^\.\/apps\/receta\/#accion=[a-z]+$/.test(a.getAttribute('href'))) }));
    await c.click('#ra-tabbar-cons .ra-tab[data-ra-tab-cons="apps"]');
    const gua = await c.evaluate(() => ({ grid: document.getElementById('sec-especialidades').getClientRects().length > 0, cie: !!document.querySelector('#ra-cie-slot #btn-cie10') && document.getElementById('btn-cie10').getClientRects().length > 0 }));
    await c.click('#btn-cie10'); await c.waitForSelector('#modal-cie10.open', { timeout: 4000 }); await c.click('#btn-close-cie10');
    ok('Pacientes abre el Recetario cifrado y Guardia muestra las 21 apps con CIE-10 a la mano', pac.view === 'pacientes' && pac.vis && pac.links && gua.grid && gua.cie, JSON.stringify({ pac, gua }));
    const overC = [];
    for (const theme of ['dark', 'light']) {
      await c.evaluate((t) => { if (document.body.classList.contains('dark') !== (t === 'dark')) document.getElementById('btn-theme').click(); }, theme);
      for (const v of ['agenda', 'pacientes', 'apps', 'mas']) {
        await c.click('#ra-tabbar-cons .ra-tab[data-ra-tab-cons="' + v + '"]');
        const o = await c.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
        if (o > 0) overC.push(theme + '/' + v + '=' + o);
      }
    }
    ok('Modo Consultorio sin desbordamiento horizontal en 390 px (4 vistas × oscuro/claro)', overC.length === 0, overC.join(', '));
    await c.reload({ waitUntil: 'networkidle' });
    const recarga = await c.evaluate(() => ({ cls: document.body.classList.contains('ra-modo-consultorio'), view: document.body.dataset.raView }));
    await c.click('#ra-tabbar-cons .ra-tab[data-ra-tab-cons="mas"]');
    await c.click('#hub-modo-pills [data-hub-modo="guardia"]');
    const back = await c.evaluate(() => ({ modo: localStorage.getItem('ra_v1_hub_modo'), view: document.body.dataset.raView, guardVis: getComputedStyle(document.getElementById('ra-tabbar')).display, cieInTab: !!document.querySelector('#ra-tabbar #btn-cie10') }));
    ok('El modo se recuerda al recargar y volver a Guardia restaura Inicio y la barra de 5 pestañas con CIE-10', recarga.cls && recarga.view === 'agenda' && back.modo === 'guardia' && back.view === 'inicio' && back.guardVis === 'flex' && back.cieInTab, JSON.stringify({ recarga, back }));
    await ctxC.close();

    // ---------- Hub v0.35 · Copiloto clínico sin identificadores (Plan Consultorio paso 5) ----------
    const ctxP = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const cp = await ctxP.newPage();
    cp.on('pageerror', (e) => errs.push('copiloto: ' + e.message));
    const salidas = [];
    cp.on('request', (r) => { if (r.method() === 'POST') salidas.push(r.postData() || ''); });
    await cp.goto(BASE + '/', { waitUntil: 'networkidle' });
    const ls0 = await cp.evaluate(() => Object.keys(localStorage).sort().join(','));
    const arranque = await cp.evaluate(() => ({ core: !!window.RACore, cop: !!window.RACopiloto }));
    const preguntaConDatos = 'Paciente: José Pérez López, CURP XEXX010101HNEXXXA4, tel 449 000 0000. ¿Tratamiento de faringoamigdalitis estreptocócica?';
    await cp.click('.ra-tab[data-ra-tab="mas"]');
    await cp.click('#btn-open-copiloto');
    await cp.waitForSelector('#modal-copiloto.open', { timeout: 4000 });
    await cp.waitForFunction(() => !!window.RACopiloto && !!window.RACore, null, { timeout: 8000 });
    await cp.fill('#cop-q', preguntaConDatos);
    await cp.click('#btn-cop-revisar');
    const rev = await cp.evaluate(() => ({ vis: document.getElementById('cop-step-rev').getClientRects().length > 0, pre: document.getElementById('cop-pre').textContent, red: document.getElementById('cop-redact').textContent }));
    ok('Copiloto: carga bajo demanda, limpia en el teléfono y muestra «Esto es exactamente lo que va a la IA» antes de enviar', !arranque.core && !arranque.cop && rev.vis && !/José|Pérez|XEXX010101|449 000 0000/.test(rev.pre) && /Se ocultaron \d+ dato/.test(rev.red) && salidas.length === 0, JSON.stringify({ arranque, rev, salidas: salidas.length }));
    await cp.click('#btn-cop-enviar');
    await cp.waitForSelector('#modal-settings.open', { timeout: 4000 });
    ok('Copiloto sin puente configurado: no envía nada y abre Ajustes', salidas.length === 0);
    await cp.click('#btn-close-settings');
    await cp.evaluate(([u, t]) => { localStorage.setItem('ra_v1_proxy_url', u); localStorage.setItem('ra_v1_proxy_token', t); }, [PUENTE, TOKEN]);
    await cp.click('#btn-open-copiloto');
    await cp.waitForSelector('#modal-copiloto.open', { timeout: 4000 });
    await cp.fill('#cop-q', preguntaConDatos);
    await cp.click('#btn-cop-revisar');
    await cp.click('#btn-cop-enviar');
    await cp.waitForFunction(() => !document.getElementById('cop-step-res').classList.contains('hidden'), null, { timeout: 15000 }).catch(() => {});
    const resp = await cp.evaluate(() => ({ txt: document.getElementById('cop-res').textContent, aviso: (document.querySelector('#cop-step-res .cop-aviso') || {}).textContent || '', vis: !document.getElementById('cop-step-res').classList.contains('hidden') }));
    const enviado = salidas.join('\n');
    const ls1 = await cp.evaluate(() => Object.keys(localStorage).filter((k) => !/^ra_v1_proxy_(url|token)$/.test(k)).sort().join(','));
    ok('Copiloto responde por el puente como borrador y lo que salió no lleva nombre, CURP ni teléfono; no guarda nada', resp.vis && /\S/.test(resp.txt) && /Borrador de IA/.test(resp.aviso) && /"task":"copiloto"/.test(enviado) && !/José|Pérez|XEXX010101|449 000 0000/.test(enviado) && ls1 === ls0, JSON.stringify({ resp: { vis: resp.vis, txt: resp.txt.slice(0, 60) }, ls0, ls1 }));
    await cp.click('#btn-close-copiloto');
    const limpio = await cp.evaluate(() => ({ q: document.getElementById('cop-q').value, res: document.getElementById('cop-res').textContent }));
    ok('Al cerrar el Copiloto se borra la pregunta y la respuesta de la pantalla', limpio.q === '' && limpio.res === '', JSON.stringify(limpio));
    await ctxP.close();

    // Bienvenida en 30 s: franja compacta visible sin perfil (0 claves nuevas), guarda nombre/cédula/esp favorita y «Saltar» oculta sin ruido
    const ctxW = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pW = await ctxW.newPage();
    await pW.goto(BASE + '/', { waitUntil: 'networkidle' });
    const casa = await pW.evaluate(() => ({ modo: document.getElementById('hub-casa').dataset.modo, barra: document.getElementById('hub-welcome-bar').classList.contains('hidden'), claves: Object.keys(localStorage).filter((k) => !/^(ra_v1_theme|tyo_theme_v2|tyo_dark)$/.test(k)).length }));
    ok('Hub v0.45: primero pregunta quién eres; una sola invitación a la vez y sin claves nuevas', casa.modo === 'registro' && casa.barra && casa.claves === 0, JSON.stringify(casa));
    await pW.click('.casa-registro [data-casa-no]');
    const wCold = await pW.evaluate(() => ({
      barVisible: !document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      modalClosed: !document.getElementById('modal-welcome').classList.contains('open'),
      lsCount: Object.keys(localStorage).filter((k) => !/^(ra_v1_theme|tyo_theme_v2|tyo_dark|ra_v1_hub_casa_skip)$/.test(k)).length
    }));
    await pW.click('#btn-welcome-open');
    await pW.waitForSelector('#modal-welcome.open', { timeout: 4000 });
    const paso1 = await pW.evaluate(() => ({ panes: document.querySelectorAll('#modal-welcome [data-w-pane]').length, visible: Array.from(document.querySelectorAll('#modal-welcome [data-w-pane]')).filter((x) => x.getClientRects().length > 0).map((x) => x.dataset.wPane), lbl: document.getElementById('w-step-lbl').textContent }));
    await pW.click('#btn-welcome-next');
    const sinNombre = await pW.evaluate(() => document.getElementById('w-step-lbl').textContent);
    await pW.fill('#w-med-nombre', 'Dra. Sofía Márquez');
    await pW.click('#btn-welcome-next');
    const chips = await pW.evaluate(() => document.querySelectorAll('#w-esp-chips [data-w-esp]').length);
    await pW.click('#w-esp-chips [data-w-esp="pedi"]');
    await pW.click('#btn-welcome-next');
    await pW.fill('#w-med-cedula', '8765432');
    await pW.fill('#w-med-tel', '4451234567');
    await pW.fill('#w-med-unidad', 'Hospital General Uriangato');
    const vista = await pW.evaluate(() => document.querySelector('.w-prev-card').innerText);
    ok('Alta en 3 pantallas cortas: nombre y modo, especialidad en 17 botones, cédula/teléfono/unidad con «Así te verán tus pacientes»', paso1.panes === 3 && JSON.stringify(paso1.visible) === '["1"]' && paso1.lbl === 'Paso 1 de 3' && sinNombre === 'Paso 1 de 3' && chips === 17 && /Dra\. Sofía Márquez/.test(vista) && /Pediatría/.test(vista) && /8765432/.test(vista) && /4451234567/.test(vista), JSON.stringify({ paso1, sinNombre, chips, vista }));
    await pW.click('#btn-welcome-save');
    await pW.waitForFunction(() => !document.getElementById('modal-welcome').classList.contains('open'), null, { timeout: 4000 });
    const wSaved = await pW.evaluate(() => ({
      barHidden: document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      nom: localStorage.getItem('ra_v1_med_nombre'),
      tyoNom: localStorage.getItem('tyo_medico'),
      esp: localStorage.getItem('ra_v1_med_especialidad'),
      fav0: (JSON.parse(localStorage.getItem('ra_v1_fav_specs') || '[]'))[0],
      tel: localStorage.getItem('ra_v1_med_tel'), modo: localStorage.getItem('ra_v1_hub_modo'),
      quick0: (document.querySelector('#quick-strip [data-quick]') || {}).dataset && document.querySelector('#quick-strip [data-quick]').dataset.quick,
      greet: (document.getElementById('ra-greet-h') || {}).textContent || ''
    }));
    await ctxW.close();
    ok('Bienvenida en 30 s guarda perfil, fija especialidad favorita #1 y actualiza saludo', wCold.barVisible && wCold.modalClosed && wCold.lsCount === 0 && wSaved.barHidden && wSaved.nom === 'Dra. Sofía Márquez' && wSaved.tyoNom === 'Dra. Sofía Márquez' && /Pediatr/.test(wSaved.esp || '') && wSaved.fav0 === 'pedi' && wSaved.quick0 === 'pedi' && wSaved.greet.includes('Dra. Sofía Márquez'), JSON.stringify({ wCold, wSaved }));

    // Hub v0.34 · elegir «Consultorio» en la bienvenida cambia la barra y abre Agenda
    const ctxM = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pM = await ctxM.newPage();
    pM.on('pageerror', (e) => errs.push('bienvenida-consultorio: ' + e.message));
    await pM.goto(BASE + '/', { waitUntil: 'networkidle' });
    await pM.click('.casa-registro [data-casa-no]'); await pM.click('#btn-welcome-open');
    await pM.waitForSelector('#modal-welcome.open', { timeout: 4000 });
    await pM.fill('#w-med-nombre', 'Dr. Consultorio Prueba');
    await pM.click('#w-modo-chips [data-w-modo="consultorio"]');
    await pM.click('#btn-welcome-next'); await pM.click('#btn-welcome-next');
    await pM.click('#btn-welcome-save');
    await pM.waitForFunction(() => !document.getElementById('modal-welcome').classList.contains('open'), null, { timeout: 4000 });
    const wCons = await pM.evaluate(() => ({ modo: localStorage.getItem('ra_v1_hub_modo'), cls: document.body.classList.contains('ra-modo-consultorio'), view: document.body.dataset.raView, bar: getComputedStyle(document.getElementById('ra-tabbar-cons')).display }));
    ok('Elegir «Consultorio» en la bienvenida activa la barra Agenda · Pacientes · (+) y abre Agenda', wCons.modo === 'consultorio' && wCons.cls && wCons.view === 'agenda' && wCons.bar === 'flex', JSON.stringify(wCons));
    await ctxM.close();

    const ctxS = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pSkip = await ctxS.newPage();
    await pSkip.goto(BASE + '/', { waitUntil: 'networkidle' });
    await pSkip.click('.casa-registro [data-casa-no]'); await pSkip.click('#btn-welcome-skip');
    const wSkip = await pSkip.evaluate(() => ({
      barHidden: document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      skipKey: localStorage.getItem('ra_v1_hub_welcome_skip')
    }));
    await ctxS.close();
    ok('Botón «Saltar» oculta la franja de bienvenida y guarda ra_v1_hub_welcome_skip=1', wSkip.barHidden && wSkip.skipKey === '1', JSON.stringify(wSkip));

    // ---------- Computadora 1280 × 800: Hub clásico ----------
    const ctxD = await b.newContext({ viewport: { width: 1280, height: 800 }, serviceWorkers: 'block' });
    const d = await ctxD.newPage();
    d.on('pageerror', (e) => errs.push('1280: ' + e.message));
    await d.goto(BASE + '/', { waitUntil: 'networkidle' });
    const desk = await d.evaluate(() => {
      const shown = (s) => { const e = document.querySelector(s); return !!e && e.getClientRects().length > 0; };
      return {
        tabs: document.body.classList.contains('ra-tabs'), tabbar: shown('#ra-tabbar'),
        secs: ['.hero', '#sec-ritmo-hoy', '#sec-plan-workspace', '#sec-especialidades', '#sec-nucleo', '.site-foot', '.header-nav'].every(shown),
        barInHero: !!document.querySelector('.hero #plan-session-bar'), estudio: shown('#sec-estudio'), mas: shown('#sec-mas')
      };
    });
    ok('En 1280 px se conserva el Hub clásico (sin barra inferior, todas las secciones, sesión en portada)', !desk.tabs && !desk.tabbar && desk.secs && desk.barInHero && !desk.estudio && !desk.mas, JSON.stringify(desk));
    const cieHdr = await d.evaluate(() => { const c = document.getElementById('btn-cie10'); return !!c.closest('.header-actions') && c.getClientRects().length > 0; });
    await d.click('#btn-cie10'); await d.waitForSelector('#modal-cie10.open', { timeout: 4000 });
    ok('En 1280 px #btn-cie10 vuelve al encabezado y abre la biblioteca', cieHdr);
    await d.click('#btn-close-cie10');
    await d.evaluate(() => localStorage.setItem('ra_v1_hub_modo', 'consultorio'));
    await d.reload({ waitUntil: 'networkidle' });
    const deskC = await d.evaluate(() => { const shown = (s) => { const e = document.querySelector(s); return !!e && e.getClientRects().length > 0; }; return { agenda: shown('#sec-agenda'), pac: shown('#sec-pacientes'), modo: shown('#sec-modo'), tabbar: shown('#ra-tabbar-cons') }; });
    await d.click('#btn-accion-desk'); await d.waitForSelector('#modal-accion.open', { timeout: 4000 });
    ok('En 1280 px el modo Consultorio agrega Agenda, Pacientes y «¿Qué quieres hacer?» sin barra inferior', deskC.agenda && deskC.pac && deskC.modo && !deskC.tabbar, JSON.stringify(deskC));
    await d.click('#btn-close-accion');
    await ctxD.close();
  } catch (e) {
    fail++; console.log('❌ Excepción: ' + (e && e.stack || e));
  }
  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' | '));
  await b.close();
  console.log('\nResumen: ' + pass + ' bien · ' + fail + ' con falla');
  process.exit(fail ? 1 : 0);
})();
