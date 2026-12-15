// Prueba E2E Hub v0.29 «Guardia primero»: vistas con barra inferior en 390 px y Hub clásico en computadora.
// Uso: BASE=http://localhost:8111 node pruebas/e2e_hub_v029.cjs
const { launch } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111';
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
    ok('Hub v0.32 en 390 px arranca en Inicio con barra de 5 pestañas', boot.ver === 'v0.32' && boot.tabs && boot.view === 'inicio' && boot.tabCount === 5, JSON.stringify(boot));
    ok('Hub v0.32 carga RASheet 1.0 (teclado iOS y deslizar para cerrar) y sincroniza --ra-vvh', await p.evaluate(() => !!window.RASheet && window.RASheet.version === '1.0.0' && document.documentElement.style.getPropertyValue('--ra-vvh') !== ''));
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

    // Bienvenida en 30 s: franja compacta visible sin perfil (0 claves nuevas), guarda nombre/cédula/esp favorita y «Saltar» oculta sin ruido
    const ctxW = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pW = await ctxW.newPage();
    await pW.goto(BASE + '/', { waitUntil: 'networkidle' });
    const wCold = await pW.evaluate(() => ({
      barVisible: !document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      modalClosed: !document.getElementById('modal-welcome').classList.contains('open'),
      lsCount: Object.keys(localStorage).filter((k) => !/^(ra_v1_theme|tyo_theme_v2|tyo_dark)$/.test(k)).length
    }));
    await pW.click('#btn-welcome-open');
    await pW.waitForSelector('#modal-welcome.open', { timeout: 4000 });
    await pW.fill('#w-med-nombre', 'Dra. Sofía Márquez');
    await pW.fill('#w-med-cedula', '8765432');
    await pW.selectOption('#w-med-esp', 'pedi');
    await pW.fill('#w-med-unidad', 'Hospital General Uriangato');
    await pW.click('#btn-welcome-save');
    await pW.waitForFunction(() => !document.getElementById('modal-welcome').classList.contains('open'), null, { timeout: 4000 });
    const wSaved = await pW.evaluate(() => ({
      barHidden: document.getElementById('hub-welcome-bar').classList.contains('hidden'),
      nom: localStorage.getItem('ra_v1_med_nombre'),
      tyoNom: localStorage.getItem('tyo_medico'),
      esp: localStorage.getItem('ra_v1_med_especialidad'),
      fav0: (JSON.parse(localStorage.getItem('ra_v1_fav_specs') || '[]'))[0],
      quick0: (document.querySelector('#quick-strip [data-quick]') || {}).dataset && document.querySelector('#quick-strip [data-quick]').dataset.quick,
      greet: (document.getElementById('ra-greet-h') || {}).textContent || ''
    }));
    await ctxW.close();
    ok('Bienvenida en 30 s guarda perfil, fija especialidad favorita #1 y actualiza saludo', wCold.barVisible && wCold.modalClosed && wCold.lsCount === 0 && wSaved.barHidden && wSaved.nom === 'Dra. Sofía Márquez' && wSaved.tyoNom === 'Dra. Sofía Márquez' && /Pediatr/.test(wSaved.esp || '') && wSaved.fav0 === 'pedi' && wSaved.quick0 === 'pedi' && wSaved.greet.includes('Dra. Sofía Márquez'), JSON.stringify({ wCold, wSaved }));

    const ctxS = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const pSkip = await ctxS.newPage();
    await pSkip.goto(BASE + '/', { waitUntil: 'networkidle' });
    await pSkip.click('#btn-welcome-skip');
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
    await ctxD.close();
  } catch (e) {
    fail++; console.log('❌ Excepción: ' + (e && e.stack || e));
  }
  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' | '));
  await b.close();
  console.log('\nResumen: ' + pass + ' bien · ' + fail + ' con falla');
  process.exit(fail ? 1 : 0);
})();
