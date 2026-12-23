// Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 de la especialidad al Expediente.
// 1) Por especialidad: Recetario → «Atender en <app>» → HC en la app → «Guardar consulta completa» (o «Enviar nota / informe»)
//    con la casilla de la HC → Recetario: nota → «Historia clínica desde especialidad» → HC-000001 guardada para el mismo paciente.
//    En Psiq, Urg, Geri y Anest el borrador no lleva nombre (solo iniciales).
// 2) Recetario: «Editar HC» conserva lo que el formulario no muestra (v1.58), «Ninguna» en alergias = negadas (v1.59) y el
//    apartado de la especialidad sale en el Expediente, en el PDF y de solo lectura en «Historia clínica» (v1.60–v1.61).
// Uso: node pruebas/e2e_fase_d.cjs [apps…]   (sin apps: las 14 con HC; OUT=<carpeta> guarda capturas a 390 px)
const fs = require('node:fs');
const { launch } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111';
const OUT = process.env.OUT;
const TODAS = ['mg', 'orl', 'derma', 'oftalmo', 'gyo', 'mi', 'pedi', 'cx', 'uci', 'radio', 'psiq', 'urg', 'geri', 'anest'];
const SOLO_NOTA = { uci: 1, radio: 1, anest: 1 };
const INICIALES = { psiq: 1, urg: 1, geri: 1, anest: 1 };
const HC_KEY = { psiq: 'ra_v1_psiq_hc', urg: 'ra_v1_urg_hc', geri: 'ra_v1_geri_hc', anest: 'anest_hc' };
const ACTIVA = { psiq: 'ra_v1_psiq_active_ficha', geri: 'ra_v1_geri_px_active', urg: 'ra_v1_urg_active_patient', anest: 'anest_ficha_active_id' };
const PIN = '482913';
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };

const toast = (p) => p.evaluate(() => (document.querySelector('.toast, #toast') || {}).textContent || '');
async function desbloquear(p) {
  await p.waitForSelector('#v-unlock-pin', { state: 'visible', timeout: 10000 });
  await p.fill('#v-unlock-pin', PIN);
  await p.click('#btn-unlock-pin');
  await p.waitForFunction(() => { const c = document.getElementById('vault-unlock-card'); return c && c.classList.contains('hidden'); }, null, { timeout: 15000 });
}
// Recetario nuevo con perfil del médico, bóveda con PIN y la paciente «Ana Ruiz Prueba» (40 a, F)
async function recetarioConPaciente(p) {
  await p.goto(BASE + '/apps/receta/');
  await p.evaluate(() => { localStorage.setItem('ra_v1_med_nombre', 'Dr. Prueba'); localStorage.setItem('ra_v1_med_cedula', '1234567'); localStorage.setItem('ra_v1_med_domicilio', 'Centro'); });
  await p.reload(); await p.waitForTimeout(400);
  await p.fill('#v-create-pin', PIN); await p.fill('#v-create-pin2', PIN);
  await p.click('#btn-vault-create');
  await p.waitForSelector('#modal-recovery.open', { timeout: 8000 });
  const code = await p.textContent('#rec-code-display');
  await p.fill('#rec-confirm-4', (code || '').replace(/[^A-Z0-9]/gi, '').slice(-4));
  await p.click('#btn-rec-ack'); await p.waitForTimeout(300);
  await p.click('#btn-go-pacientes');
  await p.fill('#px-nombres', 'Ana'); await p.fill('#px-apellidos', 'Ruiz Prueba'); await p.fill('#px-edad', '40'); await p.selectOption('#px-sexo', 'F');
  await p.click('#btn-px-save'); await p.waitForTimeout(500);
}
async function nuevoContexto(b, conPuente) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', acceptDownloads: true });
  // El autodiagnóstico del Recetario se cambia por uno que solo entrega su puente de pruebas (leer la HC ya descifrada)
  if (conPuente) await ctx.route('**/apps/receta/selftest.js*', (r) => r.fulfill({ contentType: 'application/javascript', body: 'window.RA_SELFTEST = window.RA_SELFTEST || {}; window.RA_SELFTEST.receta = function (a) { window.__amb = a; return async function () { return []; }; };' }));
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', (e) => errs.push(p.url().split('/apps/')[1] + ': ' + e.message));
  p.on('dialog', (d) => { errs.push('diálogo nativo: ' + d.message()); d.dismiss(); });
  return { ctx, p, errs };
}
async function hcGuardada(p) {
  await p.evaluate(() => document.getElementById('btn-run-selftest').click());
  await p.waitForFunction(() => !!window.__amb, null, { timeout: 8000 });
  return p.evaluate(() => { const items = window.__amb.stateHc.items, k = Object.keys(items)[0]; return k ? JSON.parse(JSON.stringify(items[k])) : null; });
}
// Deja en el Recetario una HC pendiente como la manda RAHCEnvio y la guarda con «Guardar en el Expediente».
// `cambios`: { apartado: { campo: valor } } se mezcla sobre la HC nueva (sin eval: la CSP de las apps lo prohíbe).
async function importarHc(p, app, nombreApp, cambios) {
  if (!(await p.evaluate(() => !!window.RAHC))) await p.addScriptTag({ url: BASE + '/core/ra-hc-1.0.js' });
  await p.evaluate(([app, nombreApp, cambios]) => {
    const now = Date.now();
    const d = RAHC.nuevo({ app, fichaId: 'f1', nombre: 'Ana Ruiz Prueba', edad: 40, sexo: 'F' });
    Object.keys(cambios).forEach((k) => { d[k] = Object.assign(d[k] && typeof d[k] === 'object' ? d[k] : {}, cambios[k]); });
    sessionStorage.setItem('ra_v1_receta_hc_inbox', JSON.stringify({ formato: 'ra-hc-borrador', version: '1.0.0', id: 'hcb_e2efased', creado: new Date(now).toISOString(), expira: new Date(now + 9 * 60000).toISOString(),
      origen: { app, nombre: nombreApp, version: '1.0' }, paciente: { pacienteId: '', nombre: 'Ana Ruiz Prueba', iniciales: 'ARP', edad: 40, sexo: 'F' }, hc: d }));
  }, [app, nombreApp, cambios]);
  await p.reload();
  await desbloquear(p);
  await p.waitForTimeout(800);
  await p.click('#btn-hc-inbox-revisar');
  await p.waitForSelector('#modal-hc-import.open', { timeout: 5000 });
  await p.click('#btn-imp-hc-apply');
  await p.waitForTimeout(800);
  return toast(p);
}
async function abrirExpediente(p) {
  if (!(await p.locator('.js-px-exp').first().isVisible().catch(() => false))) await p.click('#btn-go-pacientes');
  await p.locator('.js-px-exp').first().click();
  await p.waitForSelector('#modal-expediente.open');
  await p.waitForTimeout(400);
}

async function prepararNota(p, app) {
  await p.evaluate((app) => {
    const set = (id, v) => { const el = document.getElementById(id); if (el) { el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); } };
    if (app === 'radio') { set('radio-informe-input', 'TC de senos paranasales.\nIMPRESIÓN DIAGNÓSTICA: Sinusitis maxilar derecha.'); return; }
    if (app === 'psiq') { set('n04-dx', 'Diagnóstico de prueba (F41.1)'); set('nota-raw', 'Motivo de prueba de 2 días.'); set('n04-plan', 'Vigilancia.'); return; }
    if (app === 'geri') { set('n-dx', 'Diagnóstico de prueba (R26.8)'); set('nota-input', 'Motivo de prueba de 2 días.'); set('n-ef', 'Exploración sin alteraciones.'); set('n-plan', 'Vigilancia.'); return; }
    if (app === 'urg') { set('note-dx', 'Diagnóstico de prueba (R07.4)'); set('note-hpi', 'Motivo de prueba de 2 días.'); set('note-exam', 'Exploración sin alteraciones.'); set('note-plan', 'Vigilancia.'); return; }
    if (app === 'anest') { set('nota-editor', 'Valoración preanestésica de prueba. ASA II.'); return; }
    set('nota-dx', 'Diagnóstico de prueba (J02.9)'); set('nota-input', 'Motivo de prueba de 2 días.');
  }, app);
}

async function casoEspecialidad(b, app) {
  const { ctx, p, errs } = await nuevoContexto(b, false);
  const r = {};
  try {
    await recetarioConPaciente(p);
    await p.locator('.js-px-exp').first().click();
    await p.waitForSelector('#modal-expediente.open');
    if (await p.isVisible('#exp-atender-app')) await p.selectOption('#exp-atender-app', app);
    await Promise.all([p.waitForURL(new RegExp('/apps/' + app + '/'), { timeout: 10000 }), p.click('#btn-exp-atender')]);
    await p.waitForTimeout(1500);
    // HC NOM-004 de la ficha activa, guardada como la deja la app ({ [id de la ficha]: doc })
    if (!(await p.evaluate(() => !!window.RAHC))) await p.addScriptTag({ url: BASE + '/core/ra-hc-1.0.js' });
    r.ficha = await p.evaluate(([app, hcKey, actKey]) => {
      const id = (localStorage.getItem(actKey) || '').replace(/^"|"$/g, '');
      if (!id) return '';
      const d = RAHC.nuevo({ app, appVersion: 'e2e', fichaId: id, nombre: 'AR', edad: 40, sexo: 'F', caducaMs: Date.now() + 864e5 });
      d.ahf.estado = 'positivo'; d.ahf.texto = 'Madre con diabetes tipo 2.';
      d.app.estado = 'positivo'; d.app.texto = 'Hipertensión arterial desde 2020.';
      d.estadoSecciones.padecimientoActual = 'positivo'; d.padecimientoActual.texto = 'Motivo de prueba de 2 días.';
      let m = {}; try { m = JSON.parse(localStorage.getItem(hcKey) || '{}') || {}; } catch (_) { m = {}; }
      m[id] = d; localStorage.setItem(hcKey, JSON.stringify(m));
      return id;
    }, [app, HC_KEY[app] || ('ra_v1_' + app + '_hc'), ACTIVA[app] || ('ra_v1_' + app + '_active_ficha')]);
    await prepararNota(p, app);
    await p.evaluate((sel) => document.querySelector(sel).click(), SOLO_NOTA[app] ? '#btn-nota-expediente' : '#btn-consulta-expediente');
    const notaSola = app === 'uci' || app === 'radio';
    await p.waitForSelector(notaSola ? '#modal-nota-envio.open' : '#modal-receta-envio.open', { timeout: 5000 });
    r.casilla = await p.evaluate(() => { const c = document.getElementById('cc-incluir-hc'); return c ? { marcada: c.checked, texto: c.parentElement.textContent.replace(/\s+/g, ' ').trim().slice(0, 60) } : null; });
    r.ancho = await p.evaluate(() => document.documentElement.scrollWidth);
    if (OUT) await p.screenshot({ path: OUT + '/fase-d-' + app + '-envio.png' });
    await Promise.all([p.waitForURL(/\/apps\/receta\//, { timeout: 10000 }), p.click(notaSola ? '#btn-nota-envio-send' : '#btn-receta-envio-send')]);
    r.borrador = await p.evaluate(() => {
      const h = JSON.parse(sessionStorage.getItem('ra_v1_receta_hc_inbox') || 'null');
      return h ? { app: h.origen.app, pid: !!h.paciente.pacienteId, nombre: h.paciente.nombre, idNombre: h.hc.identificacion.nombre, nota: !!sessionStorage.getItem('ra_v1_receta_nota_inbox') } : null;
    });
    await desbloquear(p);
    await p.waitForSelector('#modal-nota-import.open', { timeout: 10000 });
    await p.click('#btn-imp-nota-apply');
    await p.waitForSelector('#modal-nota.open', { timeout: 5000 });
    for (const [sel, val] of [['#nota-subj', 'Motivo de prueba de 2 días.'], ['#nota-expl', 'Exploración sin alteraciones.'], ['#nota-diag', 'Diagnóstico de prueba'], ['#nota-plan', 'Vigilancia.']]) {
      if (!(await p.inputValue(sel))) await p.fill(sel, val);
    }
    await p.click('#btn-nota-emit');
    await p.waitForSelector('#modal-hc-import.open', { timeout: 10000 });
    r.aviso = await p.evaluate(() => document.getElementById('imp-hc-match').textContent.trim().slice(0, 70));
    await p.click('#btn-imp-hc-apply');
    await p.waitForTimeout(800);
    r.guardada = await toast(p);
  } catch (e) { r.error = e.message.split('\n')[0]; }
  await ctx.close();
  const B = r.borrador || {};
  ok(app + ': la HC NOM-004 viaja con ' + (SOLO_NOTA[app] ? 'la nota' : 'la consulta completa') + (INICIALES[app] ? ' (solo iniciales)' : '') + ' y el Recetario la guarda para el mismo paciente',
    !r.error && !!r.ficha && !!r.casilla && r.casilla.marcada === true && r.ancho <= 390 && B.app === app && B.pid && B.nota &&
    (INICIALES[app] ? B.nombre === '' && B.idNombre === '' : B.nombre === 'Ana Ruiz Prueba') &&
    /Es el mismo paciente del Expediente/.test(r.aviso || '') && /HC-000001 guardada desde/.test(r.guardada || '') && errs.length === 0,
    r.error || (errs.length ? errs.join(' ; ') : (r.casilla ? r.casilla.texto : 'sin casilla')));
}

async function casoEditar(b) {
  const { ctx, p, errs } = await nuevoContexto(b, true);
  let hc = null, importada = '', guardada = '', err = '';
  try {
    await recetarioConPaciente(p);
    importada = await importarHc(p, 'orl', 'ORL Assist', {
      ahf: { estado: 'positivo', texto: 'Madre con DM2' },
      app: { estado: 'positivo', cronicos: [{ texto: 'DM2', cie10: { codigo: 'E11', texto: 'DM2' }, desde: '2019', tratamiento: 'Metformina' }, { texto: 'HTA', cie10: { codigo: 'I10', texto: 'HTA' }, desde: '2020', tratamiento: 'Losartán' }] },
      sistemas: { respiratorio: { estado: 'negado', texto: '' } },
      identificacion: { informante: 'La paciente' },
      extensiones: { orl: { otoscopia: 'Membranas timpánicas íntegras' } }
    });
    await abrirExpediente(p);
    await p.click('#btn-exp-hc');
    await p.waitForSelector('#modal-hc.open', { timeout: 5000 });
    await p.evaluate(() => { const el = document.getElementById('hc-ahf-txt'); el.value = 'Madre con DM2 y abuelo con EVC'; el.dispatchEvent(new Event('input', { bubbles: true })); });
    await p.click('#btn-hc-save-only');
    await p.waitForTimeout(900);
    guardada = await toast(p);
    hc = await hcGuardada(p);
  } catch (e) { err = e.message.split('\n')[0]; }
  await ctx.close();
  const h = hc || { app: { cronicos: [] }, sistemas: {}, identificacion: {}, extensiones: {}, ahf: {} };
  ok('Recetario v1.58: «Editar HC» guarda el cambio y conserva extensión ORL, crónicos con tratamiento, sistema «negado», informante y origen',
    !err && /HC-000001 guardada desde ORL Assist/.test(importada) && /HC-000001 guardada cifrada/.test(guardada) && h.ahf.texto === 'Madre con DM2 y abuelo con EVC' &&
    h.app.cronicos.length === 2 && h.app.cronicos[1].tratamiento === 'Losartán' && (h.sistemas.respiratorio || {}).estado === 'negado' &&
    h.identificacion.informante === 'La paciente' && (h.extensiones.orl || {}).otoscopia === 'Membranas timpánicas íntegras' &&
    !!(h.extra && h.extra.integradoDesde && h.extra.integradoDesde.app === 'orl') && h.identificacion.nombre === 'Ana Ruiz Prueba' && errs.length === 0,
    err || errs.join(' ; '));
}

async function casoAlergias(b) {
  const { ctx, p, errs } = await nuevoContexto(b, true);
  let campo = '', hc = null, err = '';
  try {
    await recetarioConPaciente(p);
    await abrirExpediente(p);
    await p.click('#btn-exp-hc');
    await p.waitForSelector('#modal-hc.open', { timeout: 5000 });
    campo = await p.inputValue('#hc-app-aler');
    await p.evaluate(() => { const el = document.getElementById('hc-ahf-txt'); el.value = 'Madre con DM2'; el.dispatchEvent(new Event('input', { bubbles: true })); });
    await p.click('#btn-hc-save-only');
    await p.waitForTimeout(900);
    hc = await hcGuardada(p);
  } catch (e) { err = e.message.split('\n')[0]; }
  await ctx.close();
  const al = hc && hc.app && hc.app.alergias ? hc.app.alergias : {};
  ok('Recetario v1.59: HC nueva sin alergias registradas → «Ninguna» se guarda como alergias negadas, sin agente',
    !err && campo === 'Ninguna' && al.estado === 'negadas' && Array.isArray(al.items) && al.items.length === 0 && errs.length === 0, err || JSON.stringify(al));
}

async function casoApartado(b) {
  const { ctx, p, errs } = await nuevoContexto(b, false);
  let importada = '', linea = '', pdf = {}, esp = {}, err = '';
  try {
    await recetarioConPaciente(p);
    importada = await importarHc(p, 'pedi', 'Pedi Assist', {
      estadoSecciones: { padecimientoActual: 'positivo' },
      padecimientoActual: { texto: 'Tos de 3 días' },
      extensiones: { pedi: { sdg_nac: '39', via_nac: 'Parto', peso_nac: '3100', vacunas: 'Esquema completo para la edad' } }
    });
    await abrirExpediente(p);
    linea = await p.evaluate(() => { const el = Array.from(document.querySelectorAll('#modal-expediente [data-ev-act]')).map((a) => a.parentElement).find((x) => /HC-000001/.test(x.textContent)); return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; });
    const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 10000 }), p.locator('#modal-expediente button', { hasText: /^PDF$/ }).first().click()]);
    const bytes = fs.readFileSync(await dl.path()).toString('latin1');
    pdf = { peso: /Peso al nacer/.test(bytes), sdg: /SDG al nacimiento/.test(bytes), titulo: /perinatales/.test(bytes) };
    await p.click('#btn-exp-hc');
    await p.waitForSelector('#modal-hc.open', { timeout: 5000 });
    esp = await p.evaluate(() => { const d = document.getElementById('hc-sec-esp'); d.open = true; d.scrollIntoView({ block: 'center' }); return { visible: !d.hidden, pill: !document.getElementById('hc-jump-esp').hidden, badge: document.getElementById('hc-b-esp').textContent, txt: document.getElementById('hc-esp-body').textContent.replace(/\s+/g, ' ').trim(), ancho: document.documentElement.scrollWidth }; });
    if (OUT) await p.screenshot({ path: OUT + '/fase-d-receta-especialidad.png' });
  } catch (e) { err = e.message.split('\n')[0]; }
  await ctx.close();
  ok('Recetario v1.60: el apartado de Pedi sale en el PDF y el Expediente dice «Desde Pedi Assist — Con el apartado de Pedi Assist»',
    !err && /HC-000001 guardada desde Pedi Assist/.test(importada) && /Desde Pedi Assist/.test(linea) && /Con el apartado de Pedi Assist/.test(linea) && pdf.peso && pdf.sdg && pdf.titulo,
    err || linea.slice(0, 140));
  ok('Recetario v1.61: «Historia clínica» muestra «13. De la especialidad (solo lectura)» a 390 px sin desborde y sin errores de JS',
    !err && esp.visible && esp.pill && esp.badge === 'Pedi Assist' && /Peso al nacer \(g\): 3100/.test(esp.txt || '') && esp.ancho <= 390 && errs.length === 0, err || errs.join(' ; '));
}

// Paciente que ya tiene HC: «Completar solo lo que falta» (predeterminado) no pisa nada; «Reemplazar» pide confirmar en la hoja propia
async function casoCompletarReemplazar(b) {
  const { ctx, p, errs } = await nuevoContexto(b, true);
  const r = {};
  try {
    await recetarioConPaciente(p);
    r.primera = await importarHc(p, 'mg', 'MG Assist', {
      ahf: { estado: 'positivo', texto: 'Madre con DM2' },
      app: { estado: 'positivo', texto: 'HTA desde 2020' }
    });
    r.segunda = await importarHc(p, 'orl', 'ORL Assist', {
      app: { estado: 'negado', texto: 'ESTO NO DEBE PISAR LO DEL EXPEDIENTE' },
      estadoSecciones: { plan: 'positivo' },
      plan: { texto: 'Control en 7 días' }
    }).catch((e) => 'error: ' + e.message);
    const hc1 = await hcGuardada(p);
    r.completada = hc1 ? { app: hc1.app.texto, plan: hc1.plan.texto, folio: hc1.folio, modo: hc1.extra && hc1.extra.integradoDesde && hc1.extra.integradoDesde.modo } : null;
    // Tercera: reemplazar (con confirmación propia, sin diálogo nativo)
    if (!(await p.evaluate(() => !!window.RAHC))) await p.addScriptTag({ url: BASE + '/core/ra-hc-1.0.js' });
    await p.evaluate(() => {
      const now = Date.now();
      const d = RAHC.nuevo({ app: 'cx', fichaId: 'f1', nombre: 'Ana Ruiz Prueba', edad: 40, sexo: 'F' });
      d.estadoSecciones.pronostico = 'positivo'; d.pronostico.texto = 'Bueno para la vida';
      sessionStorage.setItem('ra_v1_receta_hc_inbox', JSON.stringify({ formato: 'ra-hc-borrador', version: '1.0.0', id: 'hcb_e2ereempl', creado: new Date(now).toISOString(), expira: new Date(now + 9 * 60000).toISOString(),
        origen: { app: 'cx', nombre: 'Cx Assist', version: '1.0' }, paciente: { pacienteId: '', nombre: 'Ana Ruiz Prueba', iniciales: 'ARP', edad: 40, sexo: 'F' }, hc: d }));
    });
    await p.reload();
    await desbloquear(p);
    await p.waitForTimeout(800);
    await p.click('#btn-hc-inbox-revisar');
    await p.waitForSelector('#modal-hc-import.open', { timeout: 5000 });
    r.selectorInicial = await p.evaluate(() => (document.getElementById('imp-hc-modo-sel') || {}).value || 'sin selector');
    await p.selectOption('#imp-hc-modo-sel', 'reemplazar');
    await p.click('#btn-imp-hc-apply');
    await p.waitForSelector('#modal-confirm.open', { timeout: 5000 });
    r.confirmar = (await p.textContent('#confirm-msg') || '').slice(0, 90);
    await p.click('#btn-confirm-ok');
    await p.waitForTimeout(800);
    r.reemplazada = await toast(p);
    const hc2 = await hcGuardada(p); /* la página se recargó: hay que volver a pedir el puente de pruebas */
    r.final = hc2 ? { folio: hc2.folio, pron: hc2.pronostico.texto, app: hc2.app.texto } : null;
  } catch (e) { r.error = e.message.split('\n')[0]; }
  await ctx.close();
  const c = r.completada || {};
  ok('Recetario v1.57: con HC previa, «Completar solo lo que falta» (predeterminado) llena el plan y NO pisa lo que ya había',
    !r.error && /HC-000001 guardada desde MG Assist/.test(r.primera || '') && /HC-000001 completada \(1 apartado\) desde ORL Assist/.test(r.segunda || '') &&
    c.app === 'HTA desde 2020' && c.plan === 'Control en 7 días' && c.folio === 'HC-000001' && c.modo === 'completar', r.error || JSON.stringify({ segunda: r.segunda, c }));
  ok('Recetario v1.57: «Reemplazar» pide confirmar en la hoja propia (sin diálogo nativo) y conserva el folio HC-000001',
    !r.error && r.selectorInicial === 'completar' && /Reemplazar la Historia clínica HC-000001/.test(r.confirmar || '') && /HC-000001 reemplazada desde Cx Assist/.test(r.reemplazada || '') &&
    r.final && r.final.folio === 'HC-000001' && r.final.pron === 'Bueno para la vida' && r.final.app !== 'HTA desde 2020' && errs.length === 0, r.error || (errs.join(' ; ') || JSON.stringify(r)));
}

// Privacidad: con una HC pendiente, «Cerrar sesión» la borra de sessionStorage (no se queda esperando con la bóveda cerrada)
async function casoBloquear(b) {
  const { ctx, p, errs } = await nuevoContexto(b, false);
  const r = {};
  try {
    await recetarioConPaciente(p);
    if (!(await p.evaluate(() => !!window.RAHC))) await p.addScriptTag({ url: BASE + '/core/ra-hc-1.0.js' });
    await p.evaluate(() => {
      const now = Date.now();
      const d = RAHC.nuevo({ app: 'gyo', fichaId: 'f1', nombre: 'Ana Ruiz Prueba', edad: 40, sexo: 'F' });
      d.ahf.estado = 'positivo'; d.ahf.texto = 'Madre con DM2';
      sessionStorage.setItem('ra_v1_receta_hc_inbox', JSON.stringify({ formato: 'ra-hc-borrador', version: '1.0.0', id: 'hcb_e2ebloqueo', creado: new Date(now).toISOString(), expira: new Date(now + 9 * 60000).toISOString(),
        origen: { app: 'gyo', nombre: 'GyO Assist', version: '1.0' }, paciente: { pacienteId: '', nombre: 'Ana Ruiz Prueba', iniciales: 'ARP', edad: 40, sexo: 'F' }, hc: d }));
    });
    await p.reload();
    await desbloquear(p);
    await p.waitForTimeout(800);
    r.tarjeta = await p.isVisible('#btn-hc-inbox-revisar');
    await p.click('#btn-lock-now');
    await p.waitForTimeout(600);
    r.inbox = await p.evaluate(() => sessionStorage.getItem('ra_v1_receta_hc_inbox'));
    r.aviso = await p.evaluate(() => /historia clínica de/i.test((document.getElementById('inbox-aviso-unlock') || {}).textContent || ''));
  } catch (e) { r.error = e.message.split('\n')[0]; }
  await ctx.close();
  ok('Recetario v1.57: con una HC pendiente, «Cerrar sesión» la borra (sessionStorage vacío y sin aviso de HC esperando)',
    !r.error && r.tarjeta === true && r.inbox === null && r.aviso === false && errs.length === 0, r.error || (errs.join(' ; ') || JSON.stringify(r)));
}

// Consulta completa con receta: nota → receta → (después de emitir la receta) la HC de la misma especialidad
async function casoConReceta(b) {
  const { ctx, p, errs } = await nuevoContexto(b, true);
  const r = {};
  try {
    await recetarioConPaciente(p);
    await p.evaluate(() => document.getElementById('btn-run-selftest').click());
    await p.waitForFunction(() => !!window.__amb, null, { timeout: 8000 });
    const pid = await p.evaluate(() => window.__amb.statePacientes[0].id);
    if (!(await p.evaluate(() => !!window.RAHC))) await p.addScriptTag({ url: BASE + '/core/ra-hc-1.0.js' });
    await p.evaluate((pid) => {
      const now = Date.now(), iso = (ms) => new Date(ms).toISOString(), exp = iso(now + 9 * 60000);
      const pac = { nombre: 'Ana Ruiz Prueba', edad: 40, sexo: 'F', pacienteId: pid };
      sessionStorage.setItem('ra_v1_receta_nota_inbox', JSON.stringify({ formato: 'ra-nota-borrador', version: '1.0.0', id: 'nb_e2efased1', creado: iso(now), expira: exp,
        origen: { app: 'mg', nombre: 'MG Assist', version: '1.22' }, paciente: pac,
        nota: { tipo: 'Consulta externa', motivo: '', subjetivo: 'Odinofagia de 2 días.', exploracion: 'Faringe hiperémica.', diagnostico: 'Faringitis aguda', cie10: 'J02.9', plan: 'Antibiótico y vigilancia.', signos: { ta: '120/80', fc: '80', fr: '16', temp: '37.8' } } }));
      sessionStorage.setItem('ra_v1_receta_inbox', JSON.stringify({ formato: 'ra-receta-borrador', version: '1.0.0', id: 'b_E2EFASED1', creado: iso(now), expira: exp,
        origen: { app: 'mg', nombre: 'MG Assist', version: '1.22', protocolo: 'faringo' },
        paciente: { nombre: 'Ana Ruiz Prueba', edad: 40, edadMeses: null, sexo: 'F', pesoKg: 60, tallaCm: 160, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: '' }, pacienteId: pid },
        diagnostico: { texto: 'Faringitis aguda', cie10: 'J02.9' }, signos: { ta: '', fc: '', temp: '' },
        items: [{ origenKey: 'amoxicilina', catId: 'amoxicilina', gen: 'Amoxicilina', pres: 'cápsulas de 500 mg', via: 'oral', dosis: '1 cápsula (500 mg)', mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: 'cápsulas', ind: '', sig: '1 cápsula cada 12 h por 10 días', grupoOrigen: '' }],
        indicaciones: 'Abundantes líquidos', alertasOrigen: [] }));
      const d = RAHC.nuevo({ app: 'mg', fichaId: 'f1', nombre: 'Ana Ruiz Prueba', edad: 40, sexo: 'F' });
      d.ahf.estado = 'positivo'; d.ahf.texto = 'Madre con DM2';
      sessionStorage.setItem('ra_v1_receta_hc_inbox', JSON.stringify({ formato: 'ra-hc-borrador', version: '1.0.0', id: 'hcb_e2ereceta', creado: iso(now), expira: exp,
        origen: { app: 'mg', nombre: 'MG Assist', version: '1.22' }, paciente: { pacienteId: pid, nombre: 'Ana Ruiz Prueba', iniciales: 'ARP', edad: 40, sexo: 'F' }, hc: d }));
    }, pid);
    /* como llega desde la especialidad: carga nueva del Recetario (un cambio de hash solo no recarga ni bloquea la bóveda) */
    await p.goto('about:blank');
    r.paso = 'desbloquear';
    await p.goto(BASE + '/apps/receta/#importar-nota');
    await desbloquear(p);
    r.paso = 'hoja de la nota';
    await p.waitForSelector('#modal-nota-import.open', { timeout: 10000 });
    await p.click('#btn-imp-nota-apply');
    await p.waitForSelector('#modal-nota.open', { timeout: 5000 });
    await p.click('#btn-nota-emit');
    r.paso = 'hoja de la receta';
    await p.waitForSelector('#modal-importar.open', { timeout: 10000 });
    r.hcAntesDeReceta = await p.isVisible('#modal-hc-import.open');
    await p.click('#btn-imp-ok');
    await p.waitForTimeout(600);
    if (await p.isVisible('#btn-px-save')) { await p.click('#btn-px-save'); await p.waitForTimeout(400); }
    await p.click('[data-tab="receta"]').catch(() => {});
    await p.waitForTimeout(300);
    await Promise.all([p.waitForEvent('download', { timeout: 15000 }).catch(() => null), p.click('#btn-rx-emit-pdf')]);
    r.paso = 'hoja de la HC tras la receta';
    await p.waitForSelector('#modal-hc-import.open', { timeout: 10000 });
    r.aviso = await p.evaluate(() => document.getElementById('imp-hc-match').textContent.trim().slice(0, 70));
    await p.click('#btn-imp-hc-apply');
    await p.waitForTimeout(800);
    r.guardada = await toast(p);
    r.recetas = await p.evaluate(() => (document.getElementById('kpi-rx') || {}).textContent || '');
  } catch (e) { r.error = (r.paso ? '[' + r.paso + '] ' : '') + e.message.split('\n')[0]; r.toast = await toast(p).catch(() => ''); r.ss = await p.evaluate(() => Object.keys(sessionStorage).join(',')).catch(() => ''); }
  await ctx.close();
  ok('Recetario v1.57: con receta, la HC se abre DESPUÉS de emitir la receta (nota → receta → HC) y se guarda para el mismo paciente',
    !r.error && r.hcAntesDeReceta === false && /Es el mismo paciente del Expediente/.test(r.aviso || '') && /HC-000001 guardada desde MG Assist/.test(r.guardada || '') && errs.length === 0,
    r.error ? r.error + ' · ' + JSON.stringify({ toast: r.toast, ss: r.ss }) : (errs.join(' ; ') || JSON.stringify(r)));
}

(async () => {
  if (OUT) fs.mkdirSync(OUT, { recursive: true });
  const apps = process.argv.slice(2).length ? process.argv.slice(2) : TODAS;
  const b = await launch();
  for (const app of apps) await casoEspecialidad(b, app);
  await casoConReceta(b);
  await casoCompletarReemplazar(b);
  await casoBloquear(b);
  await casoEditar(b);
  await casoAlergias(b);
  await casoApartado(b);
  await b.close();
  console.log('\nResumen: ' + pass + ' bien · ' + fail + ' con falla');
  process.exit(fail ? 1 : 0);
})();
