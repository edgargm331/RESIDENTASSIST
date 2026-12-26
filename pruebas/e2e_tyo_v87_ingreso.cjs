// TyO v87 · «Nuevo ingreso» de punta a punta, como lo usa el médico en el teléfono (390 px, táctil): botón (+) abajo a la
// derecha → hoja con la historia clínica del paciente nuevo → «Guardar ingreso» → paciente en la lista de la guardia y la HC
// NOM-004 6.1 armada en Notas. También: el paciente que ya estaba conserva su nota, la nota sin paciente se pregunta en la hoja
// (sin diálogos nativos), lo fuera de rango no se guarda, en computadora el botón va en la esquina y nada sale a internet.
// Uso: node pruebas/e2e_tyo_v87_ingreso.cjs   (BASE=http://localhost:8111; RA_BROWSER=webkit; OUT=<carpeta> para capturas)
const fs = require('node:fs');
const path = require('node:path');
const { launch, motor } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111';
const OUT = process.env.OUT ? path.resolve(process.env.OUT) : null;
if (OUT) fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (c || d === undefined ? '' : ' · ' + d)); };

async function telefono(b, datos, o = {}) {
  const movil = !o.ancho;
  const ctx = await b.newContext({ viewport: { width: o.ancho || 390, height: o.alto || 844 }, hasTouch: movil, isMobile: movil && motor !== 'firefox',
    locale: 'es-MX', timezoneId: 'America/Mexico_City', serviceWorkers: 'block' });
  const fuera = [];
  await ctx.route('**/*', (r) => { const u = r.request().url(); if (u.startsWith(BASE + '/')) return r.continue(); fuera.push(u); return r.abort(); });
  await ctx.addInitScript(([d, tema]) => {
    if (sessionStorage.getItem('__e2e')) return;
    sessionStorage.setItem('__e2e', '1');
    localStorage.setItem('tyo_theme_v2', tema); localStorage.setItem('ra_v1_theme', tema);
    Object.entries(d || {}).forEach(([k, v]) => localStorage.setItem(k, typeof v === 'string' ? v : JSON.stringify(v)));
  }, [datos || {}, o.tema || 'dark']);
  const p = await ctx.newPage();
  p.setDefaultTimeout(15000);
  const errs = [];
  p.on('pageerror', (e) => errs.push(e.message));
  p.on('dialog', (dl) => { errs.push('diálogo nativo: ' + dl.message()); dl.dismiss(); });
  await p.goto(BASE + '/apps/tyo/', { timeout: 30000 });
  await p.waitForSelector('#btn-fab-ingreso', { state: 'visible' });
  await p.waitForTimeout(400);
  return { ctx, p, errs, fuera };
}
const ls = (p, k) => p.evaluate((x) => JSON.parse(localStorage.getItem(x) || 'null'), k);
const val = (p, id) => p.evaluate((x) => (document.getElementById(x) || { value: '' }).value, id);
const foto = async (p, nombre, opts) => { if (OUT) await p.screenshot(Object.assign({ path: path.join(OUT, nombre) }, opts || {})); };
const chip = (p, campo, texto) => p.locator(`#modal-ingreso [data-ni-chips="${campo}"] .ni-chip`, { hasText: texto }).first().click();

(async () => {
  const b = await launch();
  setTimeout(() => { console.log('\nSE PASÓ DE 4 MINUTOS: algo se quedó esperando.'); process.exit(1); }, 240000).unref();
  try {
    // 1) Teléfono sin pacientes: el ingreso completo
    {
      const { ctx, p, errs, fuera } = await telefono(b);
      const r = await p.evaluate(() => {
        const f = document.getElementById('btn-fab-ingreso').getBoundingClientRect(), n = document.querySelector('.bottom-nav').getBoundingClientRect();
        return { derecha: innerWidth - f.right, abajo: f.bottom, navTop: n.top, w: f.width, h: f.height };
      });
      ok('el (+) está abajo a la derecha, arriba de la barra y de buen tamaño para el pulgar', r.derecha >= 8 && r.derecha <= 24 && r.abajo <= r.navTop - 4 && r.w >= 56 && r.h >= 56, JSON.stringify(r));
      ok('abrir TyO no crea pacientes', (await ls(p, 'tyo_fichas_v2')) === null);
      await foto(p, 'v87-1-inicio-boton.png');
      await p.tap('#btn-fab-ingreso');
      await p.waitForSelector('#modal-ingreso.open .modal', { state: 'visible' });
      ok('un toque abre la hoja «Nuevo ingreso»', (await p.textContent('#ingreso-title')) === 'Nuevo ingreso');
      await foto(p, 'v87-2-hoja-arriba.png');
      await p.tap('#btn-ingreso-guardar');
      ok('vacía no se guarda y dice qué falta', /nombre o la cama/.test(await p.textContent('#ni-status')) && (await ls(p, 'tyo_fichas_v2')) === null);

      await p.fill('#ni-nombre', 'Juan Pérez López');
      ok('al empezar a corregir, el aviso se quita', ((await p.textContent('#ni-status')) || '').trim() === '');
      await p.fill('#ni-edad', '45');
      await p.selectOption('#ni-sexo', 'M');
      await p.fill('#ni-folio', 'Cama 12');
      await p.fill('#ni-servicio', 'Urgencias');
      await p.fill('#ni-ocupacion', 'Albañil');
      await p.selectOption('#ni-mano', 'Diestro');
      await p.selectOption('#ni-informante', 'Directo');
      await p.fill('#ni-motivo', 'Trauma en pierna derecha');
      await chip(p, 'ni-pa', 'Caída de altura');
      ok('las frases extra del padecimiento están escondidas hasta «+ N más»', await p.locator('#modal-ingreso [data-ni-chips="ni-pa"] .ni-chip', { hasText: 'Dolor e impotencia' }).isHidden());
      await p.tap('#modal-ingreso [data-ni-chips="ni-pa"] .hc-more-toggle');
      await chip(p, 'ni-pa', 'Dolor e impotencia');
      await p.selectOption('#ni-alergia-estado', 'niega');
      await p.locator('#ni-comorb label', { hasText: 'DM2' }).click();
      await p.fill('#ni-meds', 'Metformina 850 mg cada 12 horas');
      await chip(p, 'ni-quirurgicos', 'Negados');
      await p.selectOption('#ni-tabaco', 'Negado');
      await p.selectOption('#ni-tetanos', { index: 1 });
      ok('las píldoras marcan lo que ya entró', (await p.getAttribute('#modal-ingreso [data-ni-chips="ni-quirurgicos"] .ni-chip', 'aria-pressed')) === 'true' && (await val(p, 'ni-quirurgicos')) === 'Negados');
      ok('«Embarazo» solo aparece en mujeres', await p.locator('#ni-embarazo-field').isHidden());
      await p.check('#ni-neg');
      await p.fill('#ni-ta', '130/85');
      await p.fill('#ni-fc', '92');
      await p.fill('#ni-fr', '18');
      await p.fill('#ni-temp', '36.7');
      await p.fill('#ni-spo2', '97');
      await p.fill('#ni-eva', '8');
      await p.fill('#ni-peso', '80');
      await p.fill('#ni-talla', '172');
      await p.fill('#ni-mental', 'Alerta, orientado, Glasgow 15/15');
      await chip(p, 'ni-miembros', 'NVD íntegro');
      await chip(p, 'ni-miembros', 'Sin SCA');
      await p.check('#ni-ef-normal');
      await p.fill('#ni-estudios', 'Radiografía AP y lateral de pierna derecha: trazo transverso en diáfisis tibial');
      await p.fill('#ni-dx', 'Fractura de diáfisis tibial derecha');
      await p.fill('#ni-plan', 'Inmovilización con férula posterior y analgesia');
      await chip(p, 'ni-pron', 'Bueno para la vida');
      await p.evaluate(() => { const m = document.querySelector('#modal-ingreso .modal'); m.scrollTop = m.scrollHeight; });
      await p.waitForTimeout(200);
      const pie = await p.evaluate(() => { const f = document.querySelector('#modal-ingreso .modal-foot').getBoundingClientRect(), g = document.getElementById('btn-ingreso-guardar').getBoundingClientRect(); return { pie: f.bottom <= innerHeight + 1, boton: g.top >= 0 && g.bottom <= innerHeight }; });
      ok('«Guardar ingreso» queda a la vista al final de la hoja', pie.pie && pie.boton, JSON.stringify(pie));
      await foto(p, 'v87-3-hoja-abajo.png');
      await p.tap('#btn-ingreso-guardar');
      await p.waitForSelector('#modal-ingreso.open', { state: 'detached' }).catch(() => {});
      await p.waitForTimeout(700);

      const st = await ls(p, 'tyo_fichas_v2');
      const px = st && st.items && st.items[0];
      ok('queda un paciente activo en la lista de la guardia, con su ficha', !!px && st.items.length === 1 && st.activeId === px.id && px.data.nombre === 'Juan Pérez López' &&
        px.data.folio === 'Cama 12' && px.data.edad === 45 && px.data.sexo === 'M' && px.data.alergiaEstado === 'niega' && px.data.comorb.join() === 'DM2' &&
        px.data.peso === 80 && px.data.dx === 'Fractura de diáfisis tibial derecha' && px.ttlHours === 24, JSON.stringify(st));
      ok('la hoja se cierra y se limpia', !(await p.evaluate(() => document.getElementById('modal-ingreso').classList.contains('open'))) && (await val(p, 'ni-nombre')) === '');
      const ui = await p.evaluate(() => ({ tab: (document.querySelector('.tab-panel.active') || {}).id, tipo: document.getElementById('nota-tipo').value,
        guia: !document.getElementById('hc-guide').classList.contains('hidden'), chip: document.getElementById('px-chip-label').textContent.trim(),
        pasos: !!document.querySelector('.rap-px') && document.querySelector('.rap-px').textContent }));
      ok('termina en Notas, con la Historia clínica y su guía', ui.tab === 'tab-notas' && ui.tipo === 'Historia clínica' && ui.guia, JSON.stringify(ui));
      ok('el chip del paciente y la barra guiada ya lo muestran', /JP/.test(ui.chip) && /JP/.test(String(ui.pasos)), JSON.stringify(ui));
      const hc = await p.evaluate(() => Object.fromEntries(['hc-ocupacion', 'hc-mano', 'hc-informante', 'hc-cronicos', 'hc-meds', 'hc-quirurgicos', 'hc-traumaticos', 'hc-ahf', 'hc-tabaco', 'hc-alcohol', 'hc-ipas',
        'hc-cabeza', 'hc-abdomen', 'hc-miembros', 'hc-estudios', 'hc-dx', 'hc-pron', 'hc-trat', 'nv-ta', 'nv-eva', 'ing-motivo', 'ing-mental', 'ing-dx', 'ing-pron', 'nota-input', 'nota-folio'].map((id) => [id, document.getElementById(id).value])));
      ok('la historia clínica de Notas quedó llena con la hoja', hc['hc-ocupacion'] === 'Albañil' && hc['hc-mano'] === 'Diestro' && hc['hc-informante'] === 'Directo' &&
        hc['hc-cronicos'] === 'Diabetes mellitus tipo 2' && hc['hc-meds'] === 'Metformina 850 mg cada 12 horas' && hc['hc-quirurgicos'] === 'Negados' &&
        hc['hc-dx'] === 'Fractura de diáfisis tibial derecha' && hc['hc-pron'] === 'Bueno para la vida' && hc['hc-trat'] === 'Inmovilización con férula posterior y analgesia' &&
        hc['nv-ta'] === '130/85' && hc['nv-eva'] === '8' && hc['nota-folio'] === 'Cama 12' && /caída de altura/i.test(hc['nota-input']) && /impotencia funcional/.test(hc['nota-input']) &&
        /Neurovascular distal íntegro/.test(hc['hc-miembros']) && /síndrome compartimental/.test(hc['hc-miembros']), JSON.stringify(hc));
      ok('«negado» y «sin alteraciones» solo llenaron lo vacío', hc['hc-ahf'] === 'Interrogados y negados' && hc['hc-tabaco'] === 'Negado' && hc['hc-alcohol'] === 'Negado' &&
        hc['hc-traumaticos'] === 'Negados' && /interrogados y negados/.test(hc['hc-ipas']) && /^Normocéfalo/.test(hc['hc-cabeza']) && /^Blando, depresible/.test(hc['hc-abdomen']), JSON.stringify(hc));
      ok('también la nota de ingreso tiene motivo, estado de alerta, diagnóstico y pronóstico', hc['ing-motivo'] === 'Trauma en pierna derecha' && hc['ing-mental'] === 'Alerta, orientado, Glasgow 15/15' &&
        hc['ing-dx'] === 'Fractura de diáfisis tibial derecha' && hc['ing-pron'] === 'Bueno para la vida', JSON.stringify(hc));
      const out = await val(p, 'nota-output');
      if (process.env.VER_HC) console.log('\n----- HISTORIA CLÍNICA ARMADA -----\n' + out + '\n-----------------------------------\n');
      ok('la historia clínica NOM-004 quedó armada para copiar', /HISTORIA CL[IÍ]NICA/i.test(out) && /Juan Pérez López/.test(out) && /Albañil/.test(out) && /Diabetes mellitus tipo 2/.test(out) &&
        /130\/85/.test(out) && /Fractura de diáfisis tibial derecha/.test(out), out.slice(0, 400));
      const draft = await ls(p, 'tyo_nota_draft_v1');
      ok('el borrador de la nota quedó guardado como Historia clínica', !!draft && draft.tipo === 'Historia clínica' && draft.fields['hc-ocupacion'] === 'Albañil');
      ok('avisa que quedó guardado', /Ingreso guardado \(JP\)/.test(await p.textContent('#toast').catch(() => '')) || /Ingreso guardado \(JP\)/.test(await p.evaluate(() => (document.querySelector('.toast') || {}).textContent || '')));
      await p.evaluate(() => window.scrollTo(0, 0));
      await foto(p, 'v87-4-notas-resultado.png');
      ok('ninguna clave nueva: solo las de siempre', (await p.evaluate(() => Object.keys(localStorage).filter((k) => /ingreso|^ni_|_ni_/.test(k)))).length === 0);
      ok('sin errores de JavaScript ni diálogos nativos', errs.length === 0, errs.join(' ; '));
      ok('nada salió a internet', fuera.length === 0, fuera.join(' , '));
      await ctx.close();
    }

    // 2) Con un paciente activo y su nota a medias: el ingreso nuevo no se la come
    {
      const ahora = Date.now();
      const { ctx, p, errs } = await telefono(b, {
        tyo_fichas_v2: { v: 2, activeId: 'pana', items: [{ id: 'pana', savedAt: ahora, ttlHours: 24, data: { nombre: 'Ana Previa', edad: 70, edadUnidad: 'a', sexo: 'F' } }] },
        tyo_nota_draft_v1: { tipo: 'Evolución', savedAt: ahora, fields: { 'nota-input': 'Nota de Ana en progreso' }, preCares: [] }
      });
      ok('la nota de Ana está en pantalla al abrir', (await val(p, 'nota-input')) === 'Nota de Ana en progreso');
      await p.tap('#btn-fab-ingreso');
      await p.fill('#ni-nombre', 'Luis Nuevo');
      await p.fill('#ni-folio', 'Cama 3');
      await p.tap('#btn-ingreso-guardar');
      await p.waitForTimeout(700);
      const st = await ls(p, 'tyo_fichas_v2');
      const ana = st.items.find((x) => x.id === 'pana'), luis = st.items.find((x) => x.id !== 'pana');
      ok('quedan los dos en la lista y el nuevo es el activo', st.items.length === 2 && !!luis && st.activeId === luis.id && luis.data.nombre === 'Luis Nuevo', JSON.stringify(st.items.map((x) => x.data.nombre)));
      ok('la nota de Ana se guardó con ella, no con Luis', !!ana.snap && ana.snap.draft && ana.snap.draft.fields['nota-input'] === 'Nota de Ana en progreso' && !/Nota de Ana/.test(await val(p, 'nota-input')));
      await p.tap('#btn-new-patient');
      await p.locator('.ficha-row[data-ficha-id="pana"]').click();
      await p.waitForTimeout(500);
      ok('al volver a Ana regresa su nota de evolución', (await val(p, 'nota-input')) === 'Nota de Ana en progreso' && (await val(p, 'nota-tipo')) === 'Evolución');
      ok('sin errores ni diálogos nativos', errs.length === 0, errs.join(' ; '));
      await ctx.close();
    }

    // 3) Nota en pantalla sin paciente: la hoja pregunta (sin confirm nativo)
    for (const opcion of ['conservar', 'borrar']) {
      const { ctx, p, errs } = await telefono(b);
      await p.tap('.nav-btn[data-tab="tab-notas"]');
      await p.fill('#nota-input', 'Nota huérfana de prueba');
      await p.waitForTimeout(500);
      await p.tap('#btn-fab-ingreso');
      await p.fill('#ni-nombre', 'Pedro Sin Ficha');
      await p.tap('#btn-ingreso-guardar');
      await p.waitForTimeout(300);
      ok(`[${opcion}] antes de guardar pregunta si la nota es de este paciente`, await p.locator('#ni-pantalla').isVisible() && (await ls(p, 'tyo_fichas_v2')) === null);
      await p.tap(opcion === 'conservar' ? '#btn-ni-conservar' : '#btn-ni-borrar');
      await p.waitForTimeout(700);
      const st = await ls(p, 'tyo_fichas_v2');
      const nota = await val(p, 'nota-input');
      ok(`[${opcion}] guarda al paciente y ${opcion === 'conservar' ? 'conserva' : 'borra'} la nota`, !!st && st.items.length === 1 && st.items[0].data.nombre === 'Pedro Sin Ficha' &&
        (opcion === 'conservar' ? nota === 'Nota huérfana de prueba' : !/huérfana/.test(nota)), nota);
      ok(`[${opcion}] sin errores ni diálogos nativos`, errs.length === 0, errs.join(' ; '));
      await ctx.close();
    }

    // 4) Datos fuera de rango y alergia sin detalle: no se guarda
    {
      const { ctx, p, errs } = await telefono(b, {}, { tema: 'light' });
      await p.tap('#btn-fab-ingreso');
      await p.fill('#ni-nombre', 'Prueba Rango');
      await p.fill('#ni-edad', '150');
      await p.selectOption('#ni-alergia-estado', 'si');
      ok('«¿A qué?» aparece al marcar alergia', await p.locator('#ni-alergias').isVisible());
      await p.tap('#btn-ingreso-guardar');
      const s = await p.textContent('#ni-status');
      ok('dice qué corregir y no guarda', /Edad: entre 0 y 120/.test(s) && /Alergias/.test(s) && (await ls(p, 'tyo_fichas_v2')) === null && await p.locator('#modal-ingreso.open').count() === 1, s);
      await foto(p, 'v87-5-hoja-claro-error.png');
      await p.tap('#btn-close-ingreso');
      await p.tap('#btn-fab-ingreso');
      ok('al cerrar y volver a abrir, lo escrito sigue ahí', (await val(p, 'ni-nombre')) === 'Prueba Rango');
      await p.tap('#btn-ni-limpiar');
      ok('«Limpiar hoja» la deja en blanco', (await val(p, 'ni-nombre')) === '' && (await val(p, 'ni-ttl')) === '24' && await p.locator('#ni-alergia-detalle').isHidden());
      ok('sin errores ni diálogos nativos', errs.length === 0, errs.join(' ; '));
      await ctx.close();
    }

    // 4b) Primera visita de verdad (se instala para usarse sin internet): no se recarga a media captura, ni directo ni viniendo de la portada,
    //     cuyo service worker ya controla la página
    for (const via of ['directo', 'desde la portada']) {
      const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: motor !== 'firefox', serviceWorkers: 'allow' }), p = await ctx.newPage(); let cargas = 0;
      if (via !== 'directo') { await p.goto(BASE + '/'); await p.waitForFunction(() => navigator.serviceWorker.controller !== null, null, { timeout: 45000 }); }
      p.on('load', () => { cargas++; }); await p.goto(BASE + '/apps/tyo/'); await p.waitForSelector('#btn-fab-ingreso', { state: 'visible' }); await p.tap('#btn-fab-ingreso'); await p.fill('#ni-nombre', 'Rosa Primera Vez'); await p.fill('#ni-pa', 'Caída hace una hora.');
      const lista = await p.waitForFunction(() => /\/apps\/tyo\/sw\.js$/.test((navigator.serviceWorker.controller || {}).scriptURL || ''), null, { timeout: 45000 }).then(() => true, () => false); await p.waitForTimeout(1500);
      const barra = await p.locator('#pwa-update-bar').isVisible();
      ok(`la primera vez (${via}), al quedar guardada sin internet, no se recarga, no borra lo escrito ni anuncia otra versión`, lista && cargas === 1 && !barra && (await val(p, 'ni-nombre')) === 'Rosa Primera Vez' && (await val(p, 'ni-pa')) === 'Caída hace una hora.', JSON.stringify({ lista, cargas, barra }));
      await ctx.close();
    }

    // 5) Computadora: el (+) en la esquina, fuera de la barra lateral; Esc cierra la hoja
    {
      const { ctx, p, errs } = await telefono(b, {}, { ancho: 1440, alto: 900 });
      const r = await p.evaluate(() => { const f = document.getElementById('btn-fab-ingreso').getBoundingClientRect(), n = document.querySelector('.bottom-nav').getBoundingClientRect(); return { derecha: innerWidth - f.right, abajo: innerHeight - f.bottom, navRight: n.right, left: f.left }; });
      ok('en computadora el (+) va en la esquina de abajo a la derecha', r.derecha >= 20 && r.derecha <= 44 && r.abajo >= 20 && r.abajo <= 44 && r.left > r.navRight, JSON.stringify(r));
      await p.click('#btn-fab-ingreso');
      await p.waitForSelector('#modal-ingreso.open .modal', { state: 'visible' });
      await foto(p, 'v87-6-computadora.png');
      await p.keyboard.press('Escape');
      await p.waitForTimeout(200);
      ok('Esc cierra la hoja', (await p.locator('#modal-ingreso.open').count()) === 0);
      ok('sin errores ni diálogos nativos', errs.length === 0, errs.join(' ; '));
      await ctx.close();
    }
  } finally {
    await b.close();
  }
  console.log(`\nTyO v87 · Nuevo ingreso (${motor}): ${pass} bien · ${fail} con falla`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
