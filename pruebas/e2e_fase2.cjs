// Prueba E2E Fase 2: Resident ID, Bóveda E2EE multi-dispositivo, R2 opaco, Consultorio Lite (/citas/ + .ics -> Recetario v1.31), Stripe MX y responsivo 0 px.
// Uso: BASE=http://localhost:8111 CLOUD=http://localhost:8789 node pruebas/e2e_fase2.cjs
const { launch } = require('./_pw.cjs');

const BASE = process.env.BASE || 'http://localhost:8111';
const irA = async (pg, v) => { const t = pg.locator('.ra-tab[data-ra-tab="' + v + '"]'); if (await t.isVisible().catch(() => false)) await t.click(); }; // Hub v0.29: pestañas en < 860 px
const CLOUD = process.env.CLOUD || 'http://localhost:8789';

let pass = 0;
let fail = 0;
const ok = (name, cond, detail) => {
  if (cond) pass++;
  else fail++;
  console.log((cond ? '✅ ' : '❌ ') + name + (detail ? '  — ' + detail : ''));
};

async function getLatestOtp(email) {
  const r = await fetch(CLOUD + '/__dev/last-otp?email=' + encodeURIComponent(email));
  const d = await r.json();
  return d && d.latest ? d.latest.code : '';
}

(async () => {
  const b = await launch();
  const errs = [];
  const email = 'e2e.fase2@residentassist.app';
  const passMaster = 'FraseClinicaE2E#2026';

  try {
    // 1. Dispositivo A: cero red y cero localStorage en Hub offline antes de configurar nube
    const ctxA = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const hubA = await ctxA.newPage();
    hubA.on('pageerror', (e) => errs.push('hubA: ' + e.message));
    let cloudCallsOnBoot = 0;
    hubA.on('request', (q) => { if (q.url().startsWith(CLOUD)) cloudCallsOnBoot++; });
    await hubA.goto(BASE + '/', { waitUntil: 'networkidle' });
    const lsBootKeys = await hubA.evaluate(() => Object.keys(localStorage));
    const hasCloudKeysOnBoot = lsBootKeys.some((k) => /cloud|sync|e2ee/i.test(k));
    ok('Hub v0.22 inicia offline con 0 llamadas a la nube y 0 claves cloud/sync en localStorage', cloudCallsOnBoot === 0 && !hasCloudKeysOnBoot, `cloud=${cloudCallsOnBoot}, keys=${lsBootKeys.join(',')}`);

    // Abrir modal nube y registrar Resident ID en Dispositivo A
    await irA(hubA, 'mas');
    await hubA.click('#btn-open-cloud');
    await hubA.waitForSelector('#modal-cloud.open', { timeout: 4000 });
    await hubA.fill('#cl-srv-url', CLOUD);
    await hubA.click('#btn-cl-save-url');
    await hubA.click('#btn-cl-test-url');
    await hubA.waitForFunction(() => /Servidor activo/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });

    await hubA.fill('#cl-auth-email', email);
    await hubA.click('#btn-cl-reg-otp');
    await hubA.waitForFunction(() => /Código OTP enviado/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });
    const otp1 = await getLatestOtp(email);
    await hubA.fill('#cl-auth-otp', otp1);
    await hubA.click('#btn-cl-verify');
    await hubA.waitForFunction(() => /Sesión conectada/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });

    const tokenLeaked = await hubA.evaluate(() => Object.keys(localStorage).some((k) => /accessToken|refresh/i.test(k)));
    ok('Resident ID conecta en RAM sin guardar accessToken ni refreshToken en localStorage', !tokenLeaked);

    // Datos clínicos y perfil sintéticos en Dispositivo A antes de cifrar y subir
    await hubA.evaluate(() => {
      localStorage.setItem('ra_v1_med_nombre', 'Dr. Demo Fase2');
      localStorage.setItem('ra_v1_mg_fichas', JSON.stringify([{ id: 1, nombre: 'PII SECRETA EN E2EE', dx: 'S42.0' }]));
    });

    await hubA.click('#modal-cloud [data-cl-tab="vault"]');
    await hubA.fill('#cl-vault-pass', passMaster);
    await hubA.click('#btn-cl-vault-create');
    await hubA.waitForFunction(() => !document.getElementById('cl-vault-rec-box').classList.contains('hidden'), null, { timeout: 25000 });
    const recBoxTxt = await hubA.textContent('#cl-vault-rec-box');
    const recMatch = recBoxTxt.match(/[A-Z0-9]{4}(?:-[A-Z0-9]{4}){5}/);
    const recoveryCode = recMatch ? recMatch[0] : '';
    ok('Bóveda E2EE creada y código de recuperación de 24 caracteres mostrado', recoveryCode.length === 29, recoveryCode);

    await hubA.click('#btn-cl-sync-now');
    await hubA.waitForFunction(() => /Sincronización E2EE lista: subidos [1-9]/.test((document.getElementById('cl-sync-status') || {}).textContent || ''), null, { timeout: 15000 });

    // 2. Inspección R2 Zero-Knowledge
    const r2Dump = await (await fetch(CLOUD + '/__dev/r2-dump')).json();
    const r2Text = JSON.stringify(r2Dump);
    ok('R2 almacena blobs cifrados opacos y cero texto claro (nombre/diagnóstico)', r2Dump.count >= 2 && !/Dr\. Demo Fase2|PII SECRETA EN E2EE|S42\.0/.test(r2Text), `count=${r2Dump.count}`);

    // 3. Dispositivo B: contexto limpio recupera bóveda usando el código de 24 caracteres y sincroniza
    const ctxB = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const hubB = await ctxB.newPage();
    hubB.on('pageerror', (e) => errs.push('hubB: ' + e.message));
    await hubB.goto(BASE + '/', { waitUntil: 'networkidle' });
    await irA(hubB, 'mas');
    await hubB.click('#btn-open-cloud');
    await hubB.waitForSelector('#modal-cloud.open', { timeout: 4000 });
    await hubB.fill('#cl-srv-url', CLOUD);
    await hubB.click('#btn-cl-save-url');
    await hubB.fill('#cl-auth-email', email);
    await hubB.click('#btn-cl-login-otp');
    await hubB.waitForFunction(() => /Código OTP enviado/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });
    const otp2 = await getLatestOtp(email);
    await hubB.fill('#cl-auth-otp', otp2);
    await hubB.click('#btn-cl-verify');
    await hubB.waitForFunction(() => /Sesión conectada/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });

    await hubB.click('#modal-cloud [data-cl-tab="vault"]');
    await hubB.fill('#cl-vault-rec-in', recoveryCode);
    await hubB.click('#btn-cl-vault-rec-unlock');
    await hubB.waitForFunction(() => /Bóveda recuperada/.test((document.getElementById('cl-sync-status') || {}).textContent || ''), null, { timeout: 25000 });
    await hubB.click('#btn-cl-sync-now');
    await hubB.waitForFunction(() => /Sincronización E2EE lista:.*descargados [1-9]/.test((document.getElementById('cl-sync-status') || {}).textContent || ''), null, { timeout: 15000 });

    const bRestored = await hubB.evaluate(() => ({
      med: localStorage.getItem('ra_v1_med_nombre'),
      fichas: localStorage.getItem('ra_v1_mg_fichas')
    }));
    ok('Dispositivo B recupera con código de 24 caracteres y descifra perfil + fichas', bRestored.med === 'Dr. Demo Fase2' && /PII SECRETA EN E2EE/.test(bRestored.fichas || ''), JSON.stringify(bRestored));

    // 4. Consultorio Lite: Recetario v1.31 publica agenda -> /citas/ reserva con consentimiento + .ics -> Recetario importa cifrado
    const recPage = await ctxA.newPage();
    recPage.on('pageerror', (e) => errs.push('receta: ' + e.message));
    await recPage.goto(BASE + '/apps/receta/', { waitUntil: 'networkidle' });
    await recPage.fill('#v-create-pin', '482913');
    await recPage.fill('#v-create-pin2', '482913');
    await recPage.click('#btn-vault-create');
    await recPage.waitForSelector('#modal-recovery.open', { timeout: 12000 });
    const recLocalCode = await recPage.textContent('#rec-code-display');
    await recPage.fill('#rec-confirm-4', (recLocalCode || '').replace(/[^A-Z0-9]/gi, '').slice(-4));
    await recPage.click('#btn-rec-ack');
    await recPage.waitForTimeout(300);

    await recPage.click('#btn-ag-open');
    await recPage.waitForSelector('#modal-agenda.open', { timeout: 4000 });
    await recPage.click('#ag-view [data-view="online"]');
    await recPage.fill('#cl-rec-url', CLOUD);
    await recPage.fill('#cl-rec-email', email);
    await recPage.click('#btn-cl-rec-otp');
    await recPage.waitForFunction(() => /Código enviado|OTP enviado/.test((document.getElementById('cl-rec-status') || {}).textContent || ''), null, { timeout: 8000 });
    const otpRec = await getLatestOtp(email);
    await recPage.fill('#cl-rec-code', otpRec);
    await recPage.click('#btn-cl-rec-login');
    await recPage.waitForFunction(() => /Conectado a Consultorio Lite/.test((document.getElementById('cl-rec-status') || {}).textContent || ''), null, { timeout: 8000 });

    await recPage.fill('#cl-rec-slug', 'dr-garduno-e2e');
    await recPage.fill('#cl-rec-nombre', 'Dr. Edgar Garduño');
    await recPage.fill('#cl-rec-ubic', 'Moroleón, Guanajuato');
    await recPage.click('#btn-cl-rec-save-prof');
    await recPage.waitForFunction(() => /Enlace público activo/.test((document.getElementById('cl-rec-status') || {}).textContent || ''), null, { timeout: 8000 });

    // Página pública /citas/ en contexto aislado
    const ctxPub = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const citasPage = await ctxPub.newPage();
    citasPage.on('pageerror', (e) => errs.push('citas: ' + e.message));
    await citasPage.goto(BASE + '/citas/?doc=dr-garduno-e2e&api=' + encodeURIComponent(CLOUD), { waitUntil: 'networkidle' });
    await citasPage.waitForSelector('#citas-slots .slot-btn:not(:disabled)', { timeout: 6000 });
    const chosenDate = await citasPage.inputValue('#citas-date');
    await citasPage.locator('#citas-slots .slot-btn:not(:disabled)').first().click();
    await citasPage.fill('#citas-nombre', 'Ana López E2E');
    await citasPage.click('#btn-citas-submit');
    await citasPage.waitForFunction(() => /consentimiento/i.test((document.getElementById('citas-alert') || {}).textContent || ''), null, { timeout: 4000 });
    ok('Página pública /citas/ bloquea reserva sin consentimiento LFPDPPP marcado', true);

    await citasPage.check('#citas-consent');
    await citasPage.click('#btn-citas-submit');
    await citasPage.waitForSelector('#sec-booking-done:not(.hidden)', { timeout: 6000 });
    const doneTxt = await citasPage.textContent('#done-summary');
    const citaRef = (doneTxt.match(/CITA-[A-Z0-9]+/) || [''])[0];
    const [dlIcs] = await Promise.all([citasPage.waitForEvent('download', { timeout: 6000 }).catch(() => null), citasPage.click('#btn-citas-ics')]);
    let icsTxt = '';
    if (dlIcs) {
      const fs = require('node:fs');
      const p = await dlIcs.path();
      if (p) icsTxt = fs.readFileSync(p, 'utf8');
    }
    ok('/citas/ registra reserva con referencia opaca y descarga .ics RFC 5545 sin PII clínica', /^CITA-/.test(citaRef) && icsTxt.includes('BEGIN:VCALENDAR') && icsTxt.includes('BEGIN:VALARM') && !icsTxt.includes('Ana López'), `ref=${citaRef}, ics=${icsTxt.length}`);

    // Recetario importa reserva a agenda cifrada local
    await recPage.click('#btn-cl-rec-refresh');
    await recPage.waitForSelector('#cl-rec-bookings [data-cl-import]', { timeout: 6000 });
    await recPage.locator('#cl-rec-bookings [data-cl-import]').first().click();
    await recPage.waitForFunction(() => /guardada en tu agenda cifrada/.test((document.getElementById('cl-rec-status') || {}).textContent || ''), null, { timeout: 8000 });
    const recAgendaRaw = await recPage.evaluate(() => localStorage.getItem('ra_v1_receta_agenda') || '');
    ok('Recetario v1.31 importa cita a su agenda cifrada sin texto claro en localStorage', recAgendaRaw.length > 40 && !/Ana López/i.test(recAgendaRaw) && !recAgendaRaw.includes(citaRef), `len=${recAgendaRaw.length}`);
    void chosenDate;

    // 5. Stripe MX fail-closed + Webhook firmado activa plan consultorio en Hub
    await hubA.click('#modal-cloud [data-cl-tab="plans"]');
    await hubA.click('#cl-plans-grid [data-cl-buy="consultorio"]');
    await hubA.waitForFunction(() => /no habilitados|503/i.test((document.getElementById('cl-plan-msg') || {}).textContent || ''), null, { timeout: 6000 });
    const userIdA = await hubA.evaluate(() => window.RA_CLOUD.client.getUser().id);
    const whBody = JSON.stringify({
      id: 'evt_e2e_consultorio_1',
      type: 'checkout.session.completed',
      data: { object: { client_reference_id: userIdA, customer: 'cus_e2e', subscription: 'sub_e2e', expires_at: 1900000000, metadata: { userId: userIdA, planId: 'consultorio' } } }
    });
    const signRes = await (await fetch(CLOUD + '/__dev/sign-stripe-webhook', { method: 'POST', body: whBody })).json();
    const whPost = await fetch(CLOUD + '/v1/billing/webhook', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Stripe-Signature': signRes.header }, body: whBody });
    await hubA.click('#btn-cl-load-plans');
    await hubA.waitForFunction(() => /Plan:\s*consultorio/.test((document.getElementById('cl-plan-badge') || {}).textContent || ''), null, { timeout: 8000 });
    const planBadge = await hubA.textContent('#cl-plan-badge');
    ok('Stripe MX Webhook firmado activa Plan consultorio en Hub v0.22 (y checkout bloquea 503 sin claves)', whPost.status === 200 && planBadge.trim() === 'Plan: consultorio', planBadge);

    // 6. Auditoría responsiva 390x844 y 1440x900 (oscuro y claro) en pantallas nuevas Fase 2
    let respOk = true;
    for (const vp of [{ w: 390, h: 844 }, { w: 1440, h: 900 }]) {
      for (const theme of ['dark', 'light']) {
        const cResp = await b.newContext({ viewport: { width: vp.w, height: vp.h }, serviceWorkers: 'block' });
        await cResp.addInitScript((t) => localStorage.setItem('ra_v1_theme', t), theme);
        const pH = await cResp.newPage();
        pH.on('pageerror', (e) => errs.push('respHub: ' + e.message));
        await pH.goto(BASE + '/', { waitUntil: 'networkidle' });
        await irA(pH, 'mas');
        await pH.click('#btn-open-cloud');
        await pH.waitForSelector('#modal-cloud.open', { timeout: 4000 });
        for (const tab of ['auth', 'vault', 'plans']) {
          await pH.click(`#modal-cloud [data-cl-tab="${tab}"]`);
          await pH.waitForTimeout(80);
          const ov = await pH.evaluate(() => {
            const d = document.querySelector('#modal-cloud .modal');
            return document.documentElement.scrollWidth > document.documentElement.clientWidth || (d && d.scrollWidth > d.clientWidth);
          });
          if (ov) respOk = false;
        }
        const pC = await cResp.newPage();
        pC.on('pageerror', (e) => errs.push('respCitas: ' + e.message));
        await pC.goto(BASE + '/citas/?doc=dr-garduno-e2e&api=' + encodeURIComponent(CLOUD), { waitUntil: 'networkidle' });
        const ovC = await pC.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth);
        if (ovC) respOk = false;
        const pR = await cResp.newPage();
        pR.on('pageerror', (e) => errs.push('respReceta: ' + e.message));
        await pR.goto(BASE + '/apps/receta/', { waitUntil: 'networkidle' });
        await pR.fill('#v-create-pin', '482913');
        await pR.fill('#v-create-pin2', '482913');
        await pR.click('#btn-vault-create');
        await pR.waitForSelector('#modal-recovery.open', { timeout: 12000 });
        const rCode = await pR.textContent('#rec-code-display');
        await pR.fill('#rec-confirm-4', (rCode || '').replace(/[^A-Z0-9]/gi, '').slice(-4));
        await pR.click('#btn-rec-ack');
        await pR.click('#btn-ag-open');
        await pR.waitForSelector('#modal-agenda.open', { timeout: 4000 });
        await pR.click('#ag-view [data-view="online"]');
        await pR.waitForTimeout(80);
        const ovR = await pR.evaluate(() => {
          const d = document.querySelector('#modal-agenda .modal');
          return document.documentElement.scrollWidth > document.documentElement.clientWidth || (d && d.scrollWidth > d.clientWidth);
        });
        if (ovR) respOk = false;
        await cResp.close();
      }
    }
    ok('Pantallas Fase 2 (#modal-cloud, /citas/ y Recetario Consultorio Lite) sin desbordamiento en 390×844 y 1440×900 oscuro/claro', respOk);
    ok('Cero errores de JavaScript en toda la prueba E2E Fase 2', errs.length === 0, errs.join(' ; '));

    await ctxPub.close();
    await ctxB.close();
    await ctxA.close();
  } finally {
    await b.close();
  }

  console.log(`\nResumen E2E Fase 2: ${pass} bien · ${fail} con falla`);
  process.exit(fail ? 1 : 0);
})();
