// Recetario v1.62 · Arranque rápido: la entrada ya no espera la lista CIE-10 (960 KB) ni jsPDF (411 KB).
// 1) Al abrir: ninguna de las dos se pide y la pantalla «Crear tu cuenta» ya se ve.
// 2) Al crear la cuenta: jsPDF se precarga en segundo plano y queda envuelto para la hoja «Compartir».
// 3) Al tocar un diagnóstico ya escrito, la lista CIE-10 llega sin abrir el menú (como antes); al escribir un código, sugiere.
// 4) jsPDF lento: «Emitir» avisa «Preparando el PDF…» y un segundo toque no hace nada → 1 receta, 1 folio, 1 PDF.
// 5) jsPDF sin red ni caché: «Emitir» avisa que no se pudo y no guarda nada; con red otra vez emite R-000002.
// Uso: python -m http.server 8111 (en la raíz) y node pruebas/e2e_receta_v162.cjs   (BASE=… opcional; RA_BROWSER=webkit = motor de Safari)
const { launch, motor } = require('./_pw.cjs');
const X = motor === 'webkit' ? 6 : 1; // en WebKit el cifrado (PBKDF2 600,000) es mucho más lento
const BASE = process.env.BASE || 'http://localhost:8111';
const PIN = '482913';
let pass = 0, fail = 0;
const ok = (n, c, d) => { if (c) pass++; else fail++; console.log((c ? '✅ ' : '❌ ') + n + (d ? '  — ' + d : '')); };
const BORRADOR = () => {
  const ahora = Date.now();
  return JSON.stringify({ formato: 'ra-receta-borrador', version: '1.0.0', id: 'b_V162TEST01', creado: new Date(ahora).toISOString(), expira: new Date(ahora + 600000).toISOString(), origen: { app: 'mg', nombre: 'MG Assist', version: '1.5.6', protocolo: 'faringo' }, paciente: { nombre: 'Rosa Prueba Carga', edad: 41, edadMeses: null, sexo: 'F', pesoKg: 68, tallaCm: 160, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: '' } }, diagnostico: { texto: 'Faringitis ficticia', cie10: 'J02.9' }, signos: { ta: '', fc: '', temp: '' }, items: [{ origenKey: 'amoxicilina', catId: 'amoxicilina', gen: 'Amoxicilina', pres: 'cápsulas de 500 mg', via: 'oral', dosis: '1 cápsula (500 mg)', mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: 'cápsulas', ind: '', sig: '1 cápsula cada 12 h por 10 días', grupoOrigen: '' }], indicaciones: 'Reposo ficticio', alertasOrigen: [] });
};

(async () => {
  const b = await launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', acceptDownloads: true });
  let modoPdf = 'normal'; // jsPDF controlado por la prueba: normal, lento (espera a que la prueba lo suelte) o caido
  const retenidos = [];
  const soltarPdf = () => retenidos.splice(0).forEach((r) => r());
  await ctx.route('**/apps/receta/jspdf.umd.min.js', async (route) => {
    if (modoPdf === 'caido') return route.abort();
    if (modoPdf === 'lento') await new Promise((r) => { retenidos.push(r); setTimeout(r, 30000); });
    return route.continue();
  });
  const p = await ctx.newPage();
  const errs = [], descargas = [];
  p.on('pageerror', (e) => errs.push(e.message));
  p.on('download', (d) => descargas.push(d.suggestedFilename()));
  const toast = () => p.evaluate(() => (document.getElementById('toast') || {}).textContent || '');
  const kpi = () => p.evaluate(() => document.getElementById('kpi-rx').textContent.trim());
  const desbloquear = async () => {
    await p.waitForSelector('#v-unlock-pin', { state: 'visible', timeout: 10000 * X });
    await p.fill('#v-unlock-pin', PIN); await p.click('#btn-unlock-pin');
  };

  // 1) Al abrir
  await p.goto(BASE + '/apps/receta/');
  await p.evaluate(() => { localStorage.setItem('ra_v1_med_nombre', 'Dr. Prueba Carga'); localStorage.setItem('ra_v1_med_cedula', '7654321'); localStorage.setItem('ra_v1_med_domicilio', 'Centro'); });
  await p.reload(); await p.waitForTimeout(700);
  const inicio = await p.evaluate(() => ({
    pdf: document.querySelectorAll('script[src*="jspdf"]').length, cie: document.querySelectorAll('script[src*="ra-cie10"]').length,
    jspdf: typeof window.jspdf, racie10: typeof window.RACIE10, cuenta: !document.getElementById('vault-create-card').classList.contains('hidden')
  }));
  ok('Al abrir: «Crear tu cuenta» se ve sin pedir jsPDF ni la lista CIE-10', inicio.pdf === 0 && inicio.cie === 0 && inicio.jspdf === 'undefined' && inicio.racie10 === 'undefined' && inicio.cuenta, JSON.stringify(inicio));

  // 2) Al crear la cuenta, jsPDF se precarga
  await p.fill('#v-create-pin', PIN); await p.fill('#v-create-pin2', PIN); await p.click('#btn-vault-create');
  await p.waitForSelector('#modal-recovery.open', { timeout: 8000 * X });
  const code = await p.textContent('#rec-code-display');
  await p.click('#btn-rec-ack');
  await p.fill('#rec-confirm-4', (code || '').replace(/[^A-Z0-9]/gi, '').slice(-4)); await p.click('#btn-rec-ack');
  const precarga = await p.waitForFunction(() => !!(window.jspdf && window.jspdf.jsPDF && window.jspdf.jsPDF.__raCompartir), null, { timeout: 8000 * X }).then(() => true).catch(() => false);
  const sinCie = await p.evaluate(() => typeof window.RACIE10 === 'undefined');
  ok('Al crear la cuenta: jsPDF se precarga en segundo plano, envuelto para «Compartir»; la lista CIE-10 todavía no', precarga && sinCie, JSON.stringify({ precarga, sinCie }));

  // 3) y 4) Borrador desde una especialidad, con jsPDF lento en esta visita
  modoPdf = 'lento';
  await p.evaluate((x) => sessionStorage.setItem('ra_v1_receta_inbox', x), BORRADOR());
  await p.goto(BASE + '/apps/receta/index.html#importar'); await p.waitForTimeout(700);
  await desbloquear();
  await p.waitForSelector('#modal-importar.open', { timeout: 8000 * X });
  await p.click('#btn-imp-ok'); await p.waitForTimeout(400);
  await p.click('#btn-px-save'); await p.waitForTimeout(400);
  await p.click('[data-tab="receta"]'); await p.waitForTimeout(250);
  await p.focus('#rx-diag'); // ya trae «Faringitis ficticia»: tocarlo pide la lista, pero no abre el menú (igual que v1.61)
  const llego = await p.waitForFunction(() => !!window.RACIE10, null, { timeout: 6000 }).then(() => true).catch(() => false);
  await p.waitForTimeout(300);
  const menuAlTocar = await p.evaluate(() => [...document.querySelectorAll('.ra-cie10-menu')].some((m) => m.style.display === 'block'));
  ok('Tocar un diagnóstico ya escrito pide la lista CIE-10 pero no abre sugerencias (como antes)', llego && !menuAlTocar, JSON.stringify({ llego, menuAlTocar }));
  await p.fill('#rx-cie10', 'J03');
  const sugerencia = await p.waitForSelector('.ra-cie10-menu .ra-cie10-opt', { timeout: 6000 }).then(async () => (await p.textContent('.ra-cie10-menu .ra-cie10-opt')) || '').catch(() => '');
  const cieScripts = await p.evaluate(() => document.querySelectorAll('script[src*="ra-cie10"]').length);
  ok('Al escribir un código CIE-10 aparecen sugerencias y la lista se pidió una sola vez', /J03/.test(sugerencia) && cieScripts === 1, JSON.stringify({ sugerencia: sugerencia.slice(0, 60), cieScripts }));
  await p.keyboard.press('Escape'); await p.fill('#rx-cie10', 'J02.9'); await p.click('#rx-indic');
  const listoAntes = await p.evaluate(() => !!window.jspdf);
  const dlAntes = descargas.length;
  await p.click('#btn-rx-emit-pdf');
  await p.waitForTimeout(150);
  const aviso = await toast();
  await p.click('#btn-rx-emit-pdf'); // segundo toque mientras se prepara
  await p.waitForTimeout(150);
  modoPdf = 'normal'; soltarPdf(); // ahora sí llega jsPDF
  await p.waitForFunction(() => document.getElementById('kpi-rx').textContent.trim() === '1', null, { timeout: 15000 * X }).catch(() => {});
  await p.waitForTimeout(1500);
  const trasLento = { listoAntes, aviso, kpi: await kpi(), pdfs: descargas.slice(dlAntes) };
  ok('jsPDF lento: «Emitir» avisa «Preparando el PDF…» y el segundo toque no duplica (1 receta, 1 PDF R-000001)',
    !listoAntes && /Preparando el PDF/.test(aviso) && trasLento.kpi === '1' && trasLento.pdfs.length === 1 && /R-000001/.test(trasLento.pdfs[0] || ''), JSON.stringify(trasLento));

  // 5) jsPDF sin red ni caché: no se guarda nada; con red otra vez, R-000002
  modoPdf = 'caido';
  await p.reload(); await p.waitForTimeout(600);
  await desbloquear(); await p.waitForSelector('#v-unlock-pin', { state: 'hidden', timeout: 10000 * X }).catch(() => {}); await p.waitForTimeout(1500); // sesión abierta; la precarga de jsPDF falla sin red
  await p.click('[data-tab="receta"]'); await p.waitForTimeout(250);
  await p.click('#btn-rx-repeat'); await p.waitForTimeout(300);
  const dlCaido = descargas.length;
  await p.click('#btn-rx-emit-pdf');
  await p.waitForFunction(() => /No se pudo preparar el PDF/.test((document.getElementById('toast') || {}).textContent || ''), null, { timeout: 8000 * X }).catch(() => {});
  const caido = { toast: await toast(), kpi: await kpi(), pdfs: descargas.length - dlCaido, items: await p.evaluate(() => document.getElementById('rx-items-count').textContent) };
  ok('jsPDF sin red ni caché: avisa que no se pudo preparar el PDF y no guarda la receta (el borrador sigue)', /No se pudo preparar el PDF/.test(caido.toast) && caido.kpi === '1' && caido.pdfs === 0 && caido.items === '1', JSON.stringify(caido));
  modoPdf = 'normal';
  const [dl2] = await Promise.all([p.waitForEvent('download', { timeout: 15000 * X }).catch(() => null), p.click('#btn-rx-emit-pdf')]);
  await p.waitForTimeout(800);
  const otraVez = { kpi: await kpi(), pdf: dl2 ? dl2.suggestedFilename() : '' };
  ok('Con red otra vez: el mismo botón emite R-000002 sin recargar', otraVez.kpi === '2' && /R-000002/.test(otraVez.pdf), JSON.stringify(otraVez));

  ok('Sin errores de JavaScript', errs.length === 0, errs.join(' ; '));
  await b.close();
  console.log(`\n${pass}/${pass + fail} verificaciones del Recetario v1.62`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
