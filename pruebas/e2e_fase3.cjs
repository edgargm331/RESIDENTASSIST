// Prueba E2E Fase 3: Clínica multiusuario E2EE (Titular/Asociado/Recepción), ARCO/NOM-024, CFDI 4.0, DGIS offline y responsivo 0 px.
// Uso: BASE=http://localhost:8111 CLOUD=http://localhost:8789 node pruebas/e2e_fase3.cjs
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

async function loginHubAccount(page, email, passMaster) {
  await page.goto(BASE + '/', { waitUntil: 'networkidle' });
  await irA(page, 'mas');
  await page.click('#btn-open-cloud');
  await page.waitForSelector('#modal-cloud.open', { timeout: 4000 });
  await page.fill('#cl-srv-url', CLOUD);
  await page.click('#btn-cl-save-url');
  await page.fill('#cl-auth-email', email);
  await page.click('#btn-cl-reg-otp');
  await page.waitForFunction(() => /Código OTP enviado/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });
  const otp = await getLatestOtp(email);
  await page.fill('#cl-auth-otp', otp);
  await page.click('#btn-cl-verify');
  await page.waitForFunction(() => /Sesión conectada/.test((document.getElementById('cl-auth-status') || {}).textContent || ''), null, { timeout: 8000 });

  await page.click('#modal-cloud [data-cl-tab="vault"]');
  await page.fill('#cl-vault-pass', passMaster);
  await page.click('#btn-cl-vault-create');
  await page.waitForFunction(() => !document.getElementById('cl-vault-rec-box').classList.contains('hidden'), null, { timeout: 25000 });
}

(async () => {
  const b = await launch();
  const errs = [];
  const tEmail = 'titular.f3@residentassist.app';
  const aEmail = 'asociado.f3@residentassist.app';
  const rEmail = 'recepcion.f3@residentassist.app';

  try {
    const ctxT = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const ctxA = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const ctxR = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });

    const pgT = await ctxT.newPage();
    const pgA = await ctxA.newPage();
    const pgR = await ctxR.newPage();
    for (const [tag, p] of [['tit', pgT], ['asoc', pgA], ['rec', pgR]]) {
      p.on('pageerror', (e) => errs.push(`${tag}: ${e.message}`));
    }

    // 1. DGIS Offline 0 llamadas de red y 0 escrituras en localStorage
    let dgisNet = 0;
    pgT.on('request', (q) => { if (q.url().startsWith(CLOUD)) dgisNet++; });
    await pgT.goto(BASE + '/', { waitUntil: 'networkidle' });
    const ls0 = await pgT.evaluate(() => Object.keys(localStorage).length);
    await irA(pgT, 'mas');
    await pgT.click('#btn-open-dgis');
    await pgT.waitForSelector('#modal-dgis.open', { timeout: 4000 });
    await pgT.fill('#dgis-cie9-q', '47.01');
    const c9Hit = await pgT.textContent('#dgis-cie9-results');
    await pgT.click('#modal-dgis [data-dgis-tab="clues"]');
    await pgT.fill('#dgis-clues-in', 'GTSSA001234');
    const clHit = await pgT.textContent('#dgis-clues-out');
    await pgT.click('#modal-dgis [data-dgis-tab="cnis"]');
    await pgT.fill('#dgis-cnis-q', 'paracetamol');
    const cnHit = await pgT.textContent('#dgis-cnis-results');
    await pgT.click('#btn-close-dgis');
    const ls1 = await pgT.evaluate(() => Object.keys(localStorage).length);
    ok('Catálogos DGIS (#modal-dgis) 100 % offline con 0 red y 0 escrituras en localStorage', dgisNet === 0 && ls0 === ls1 && /47\.01/.test(c9Hit) && /Guanajuato/.test(clHit) && /010\.000\.0104\.00/.test(cnHit));

    // 2. Registrar Titular, Asociado y Recepción
    await loginHubAccount(pgT, tEmail, 'TitularClave#2026');
    await loginHubAccount(pgA, aEmail, 'AsociadoClave#2026');
    await loginHubAccount(pgR, rEmail, 'RecepcionClave#2026');

    // Asociado publica su llave pública ECDH (crea clínica temporal o usa botón) y Recepción NO publica llave clínica
    await pgA.evaluate(async () => {
      const cli = window.RA_CLOUD.client;
      const kp = await window.RAClinic.generateIdentityKeyPair();
      window._asocKp = kp;
      // wrappedPriv dummy cifrado en cliente
      await cli.publishPublicKey({ pubJwk: kp.pubJwk, wrappedPriv: { iv: 'ivA', ct: 'ctA' } });
    });

    // Titular crea clínica E2EE, invita a Asociado y a Recepción
    await pgT.click('#modal-cloud [data-cl-tab="fase3"]');
    await pgT.fill('#cl-clinic-name', 'Clínica E2E F3');
    await pgT.click('#btn-cl-clinic-create');
    await pgT.waitForFunction(() => /Clínica E2EE creada/.test((document.getElementById('cl-clinic-status') || {}).textContent || ''), null, { timeout: 10000 });
    const clinicId = await pgT.inputValue('#cl-clinic-select');

    await pgT.fill('#cl-member-email', aEmail);
    await pgT.selectOption('#cl-member-role', 'asociado');
    await pgT.click('#btn-cl-member-add');
    await pgT.waitForFunction(() => /Integrante agregado: asociado\.f3/.test((document.getElementById('cl-clinic-status') || {}).textContent || ''), null, { timeout: 8000 });

    await pgT.fill('#cl-member-email', rEmail);
    await pgT.selectOption('#cl-member-role', 'recepcion');
    await pgT.click('#btn-cl-member-add');
    await pgT.waitForFunction(() => /Integrante agregado: recepcion\.f3/.test((document.getElementById('cl-clinic-status') || {}).textContent || ''), null, { timeout: 8000 });

    // Asociado descifra la llave clínica compartida; Recepción falla 403 en llave clínica y en sync
    const clinicCryptoResult = await Promise.all([
      pgA.evaluate(async (cid) => {
        const kw = await window.RA_CLOUD.client.getClinicKeyWrap(cid);
        const dek = await window.RAClinic.unwrapClinicDek(kw.wrap, window._asocKp.privJwk, cid);
        return { ok: !!(dek && dek.vaultId === 'clinic_' + cid + '_v1') };
      }, clinicId),
      pgR.evaluate(async (cid) => {
        let keyStatus = 0;
        let syncStatus = 0;
        let bkStatus = 0;
        try { await window.RA_CLOUD.client.getClinicKeyWrap(cid); } catch (e) { keyStatus = e.status; }
        try { await window.RA_CLOUD.client.listClinicChanges(cid, 'expediente_receta', 0); } catch (e) { syncStatus = e.status; }
        const bks = await window.RA_CLOUD.client.listClinicBookings(cid);
        bkStatus = bks && bks.ok ? 200 : 0;
        return { keyStatus, syncStatus, bkStatus };
      }, clinicId)
    ]);
    ok('Clínica E2EE: Asociado descifra DEK compartida; Recepción recibe 403 en llave/sync y 200 en bookings', clinicCryptoResult[0].ok && clinicCryptoResult[1].keyStatus === 403 && clinicCryptoResult[1].syncStatus === 403 && clinicCryptoResult[1].bkStatus === 200, JSON.stringify(clinicCryptoResult));

    // 3. Bitácora NOM-024 + Export ARCO + Folio ARCO + CFDI 4.0 fail-closed
    await pgT.click('#btn-cl-audit-load');
    await pgT.waitForFunction(() => !document.getElementById('cl-audit-list').classList.contains('hidden'), null, { timeout: 8000 });
    await pgT.fill('#cl-arco-notes', 'Solicitud de acceso operativa sin clínica');
    await pgT.click('#btn-cl-arco-req');
    await pgT.waitForFunction(() => /Folio:\s*ARCO-/.test((document.getElementById('cl-arco-status') || {}).textContent || ''), null, { timeout: 8000 });
    const arcoTxt = await pgT.textContent('#cl-arco-status');

    await pgT.fill('#cl-cfdi-rfc', 'GAME850101ABC');
    await pgT.fill('#cl-cfdi-razon', 'Dr. Edgar Garduño');
    await pgT.fill('#cl-cfdi-cp', '38800');
    await pgT.click('#btn-cl-cfdi-save');
    await pgT.waitForFunction(() => /Perfil fiscal CFDI 4\.0 guardado/.test((document.getElementById('cl-cfdi-out') || {}).textContent || ''), null, { timeout: 8000 });
    await pgT.click('#btn-cl-cfdi-preview');
    await pgT.waitForFunction(() => /exentos de IVA/i.test((document.getElementById('cl-cfdi-out') || {}).textContent || ''), null, { timeout: 8000 });
    const cfdiPrevTxt = await pgT.textContent('#cl-cfdi-out');
    await pgT.click('#btn-cl-cfdi-timbrar');
    await pgT.waitForFunction(() => /no habilitado/i.test((document.getElementById('cl-cfdi-out') || {}).textContent || ''), null, { timeout: 8000 });
    const cfdiTimTxt = await pgT.textContent('#cl-cfdi-out');
    ok('ARCO/NOM-024 y CFDI 4.0: bitácora cargada, folio ARCO generado, exento IVA Art. 15-XIV y PAC 503', /ARCO-\d{8}-/.test(arcoTxt) && /exentos de IVA/i.test(cfdiPrevTxt) && /PAC_API_KEY|no habilitado/i.test(cfdiTimTxt));

    // 4. Cancelación irreversible ARCO elimina cuenta en la nube
    await pgR.click('#modal-cloud [data-cl-tab="fase3"]');
    await pgR.fill('#cl-arco-cancel-in', 'ELIMINAR-MI-CUENTA');
    await pgR.click('#btn-cl-arco-cancel');
    await pgR.waitForFunction(() => /Cuenta eliminada en la nube/.test((document.getElementById('cl-arco-status') || {}).textContent || ''), null, { timeout: 8000 });
    const afterDelStatus = await pgR.evaluate(async () => {
      try { await window.RA_CLOUD.client.getMe(); return 200; } catch (e) { return e.status || 401; }
    });
    ok('Cancelación ARCO destruye la cuenta y revoca sesión en D1', afterDelStatus !== 200, `status=${afterDelStatus}`);

    // 5. Responsivo 390x844 y 1440x900 (oscuro y claro) sin desbordamiento en Tab 4 y #modal-dgis
    let respOk = true;
    for (const vp of [{ w: 390, h: 844 }, { w: 1440, h: 900 }]) {
      for (const theme of ['dark', 'light']) {
        const c = await b.newContext({ viewport: { width: vp.w, height: vp.h }, serviceWorkers: 'block' });
        await c.addInitScript((t) => localStorage.setItem('ra_v1_theme', t), theme);
        const p = await c.newPage();
        p.on('pageerror', (e) => errs.push('respF3: ' + e.message));
        await p.goto(BASE + '/', { waitUntil: 'networkidle' });
        const ovRoot = await p.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth);
        if (ovRoot) respOk = false;
        await irA(p, 'mas');
        await p.click('#btn-open-cloud');
        await p.waitForSelector('#modal-cloud.open', { timeout: 4000 });
        for (const tab of ['auth', 'vault', 'plans', 'fase3']) {
          await p.click(`#modal-cloud [data-cl-tab="${tab}"]`);
          await p.waitForTimeout(60);
          const ovM = await p.evaluate(() => {
            const d = document.querySelector('#modal-cloud .modal');
            return document.documentElement.scrollWidth > document.documentElement.clientWidth || (d && d.scrollWidth > d.clientWidth);
          });
          if (ovM) respOk = false;
        }
        await p.click('#btn-close-cloud');
        await irA(p, 'mas');
        await p.click('#btn-open-dgis');
        await p.waitForSelector('#modal-dgis.open', { timeout: 4000 });
        for (const dt of ['cie9', 'clues', 'cnis']) {
          await p.click(`#modal-dgis [data-dgis-tab="${dt}"]`);
          await p.waitForTimeout(60);
          const ovD = await p.evaluate(() => {
            const d = document.querySelector('#modal-dgis .modal');
            return document.documentElement.scrollWidth > document.documentElement.clientWidth || (d && d.scrollWidth > d.clientWidth);
          });
          if (ovD) respOk = false;
        }
        await c.close();
      }
    }
    ok('Responsivo 390×844 y 1440×900 (oscuro/claro) con 0 px overflow en Hub v0.23, Tab 4 y #modal-dgis', respOk);
    ok('Cero errores de JavaScript en toda la prueba E2E Fase 3', errs.length === 0, errs.join(' ; '));

    await ctxR.close();
    await ctxA.close();
    await ctxT.close();
  } finally {
    await b.close();
  }

  console.log(`\nResumen E2E Fase 3: ${pass} bien · ${fail} con falla`);
  process.exit(fail ? 1 : 0);
})();
