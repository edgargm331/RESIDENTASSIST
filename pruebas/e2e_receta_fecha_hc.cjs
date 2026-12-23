// Recetario v1.63 · Una Historia clínica guardada de noche lleva la fecha de ese día, no la del día siguiente.
// Reloj y zona horaria simulados: 22 dic 2026, 19:30 en la Ciudad de México (en UTC ya es 23 dic, 01:30).
// Revisa los cuatro lugares: Expediente (línea de tiempo), gráfica de signos, Historial y el PDF que se descarga.
// Uso: node pruebas/e2e_receta_fecha_hc.cjs   (BASE=http://localhost:8111 por defecto)
const fs = require('node:fs');
const { launch } = require('./_pw.cjs');
const BASE = process.env.BASE || 'http://localhost:8111';
const PIN = '482913', HOY = '2026-12-22', MANANA = '2026-12-23';
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };

(async () => {
  const b = await launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', acceptDownloads: true, timezoneId: 'America/Mexico_City', locale: 'es-MX' });
  await ctx.route('**/*', (r) => (r.request().url().startsWith(BASE + '/') ? r.continue() : r.abort())); // sin salir a internet
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', (e) => errs.push(e.message));
  p.on('dialog', (d) => { errs.push('diálogo nativo: ' + d.message()); d.dismiss(); });
  await p.clock.install({ time: new Date('2026-12-22T19:30:00-06:00') });
  await p.goto(BASE + '/apps/receta/');
  await p.evaluate(() => { localStorage.setItem('ra_v1_med_nombre', 'Dr. Prueba'); localStorage.setItem('ra_v1_med_cedula', '1234567'); localStorage.setItem('ra_v1_med_domicilio', 'Centro'); });
  await p.reload();
  await p.waitForSelector('#v-create-pin', { state: 'visible' });
  await p.fill('#v-create-pin', PIN); await p.fill('#v-create-pin2', PIN);
  await p.click('#btn-vault-create');
  await p.waitForSelector('#modal-recovery.open', { timeout: 15000 });
  await p.fill('#rec-confirm-4', ((await p.textContent('#rec-code-display')) || '').replace(/[^A-Z0-9]/gi, '').slice(-4));
  await p.click('#btn-rec-ack');
  await p.waitForSelector('#modal-recovery:not(.open)', { state: 'attached' });
  await p.click('#btn-go-pacientes');
  await p.fill('#px-nombres', 'Ana'); await p.fill('#px-apellidos', 'Ruiz Prueba'); await p.fill('#px-edad', '40'); await p.selectOption('#px-sexo', 'F');
  await p.click('#btn-px-save');
  await p.locator('.js-px-exp').first().click();
  await p.waitForSelector('#modal-expediente.open');

  // Historia clínica con peso y talla, guardada con PDF
  await p.click('#btn-exp-hc');
  await p.waitForSelector('#modal-hc.open');
  await p.fill('#hc-pa-motivo', 'Control de prueba');
  await p.fill('#hc-ex-ta', '128/82'); await p.fill('#hc-ex-peso', '70'); await p.fill('#hc-ex-talla', '170');
  const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 20000 }), p.click('#btn-hc-save')]);
  await p.waitForSelector('#modal-hc:not(.open)', { state: 'attached' });
  const pdf = fs.readFileSync(await dl.path(), 'latin1');
  const fechasPdf = [...new Set(pdf.match(/Fecha: \d{4}-\d{2}-\d{2}/g) || [])];
  ok('El PDF de la Historia clínica dice la fecha de hoy', fechasPdf.length === 1 && fechasPdf[0] === 'Fecha: ' + HOY && !pdf.includes(MANANA), JSON.stringify(fechasPdf));

  const exp = await p.evaluate(() => ({ tl: document.getElementById('exp-timeline').innerText, graf: ((document.querySelector('#exp-chart-host svg') || {}).textContent || '').replace(/\s+/g, ' ').trim() }));
  ok('El Expediente muestra la fecha y la hora de hoy', exp.tl.includes(HOY + ' 19:30') && !exp.tl.includes(MANANA), exp.tl.replace(/\s+/g, ' ').slice(0, 90));
  ok('La gráfica de signos pone la presión en el día de hoy', /12-22|22\/12|22 dic/i.test(exp.graf) && !/12-23|23\/12|23 dic/i.test(exp.graf), exp.graf.slice(0, 120));

  await p.click('#btn-exp-close');
  await p.click('[data-tab="historial"]');
  await p.click('#hist-kind [data-kind="hc"]');
  const hist = await p.evaluate(() => document.getElementById('hist-list').innerText);
  ok('El Historial de Historias clínicas muestra la fecha de hoy', hist.includes(HOY) && !hist.includes(MANANA), hist.replace(/\s+/g, ' ').slice(0, 90));
  ok('Sin errores de JavaScript ni diálogos nativos', errs.length === 0, errs.join(' ; '));
  await b.close();
  console.log(`\n${pass}/${pass + fail} verificaciones de la fecha de la Historia clínica`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
