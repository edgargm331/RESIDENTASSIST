// Prueba E2E Fase 4: Hub v0.24 (#modal-fase4), RAG aprobado + calculadoras deterministicas,
// HL7 FHIR R4 (Bundle/document), inmutabilidad NOM-151 offline + anclaje por hashes en nube y responsivo 0 px.
// Uso: BASE=http://localhost:8111 CLOUD=http://localhost:8789 node pruebas/e2e_fase4.cjs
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

  try {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await ctx.newPage();
    page.on('pageerror', (e) => errs.push('hub: ' + e.message));

    let cloudHits = 0;
    page.on('request', (q) => { if (q.url().startsWith(CLOUD)) cloudHits++; });

    await page.goto(BASE + '/', { waitUntil: 'networkidle' });
    const lsBefore = await page.evaluate(() => Object.keys(localStorage).length);

    // 1. Verificar 0 red al servidor nube y 0 escrituras localStorage al abrir #modal-fase4 y usar RAG + Calculadoras
    await irA(page, 'mas');
    await page.click('#btn-open-fase4');
    await page.waitForSelector('#modal-fase4.open', { timeout: 4000 });
    await page.fill('#f4-rag-q', 'crisis asmatica pediatrica');
    await page.click('#btn-f4-rag-search');
    await page.waitForFunction(() => /coincidencia\(s\) aprobada\(s\)/i.test((document.getElementById('f4-rag-status') || {}).textContent || ''), null, { timeout: 8000 });
    const ragOkTxt = await page.textContent('#f4-rag-results');

    // Abstencion limpia fuera de corpus
    await page.fill('#f4-rag-q', 'protocolo galactico inexistente');
    await page.click('#btn-f4-rag-search');
    await page.waitForFunction(() => /Abstenci/i.test((document.getElementById('f4-rag-status') || {}).textContent || ''), null, { timeout: 4000 });

    // Calculadora CAD potasio bloqueado + Paracetamol pediatrico 45 kg -> 3375 mg/dia
    await page.selectOption('#f4-calc-sel', 'cad_potasio_gate');
    await page.fill('[data-f4-cfield="kMeqL"]', '3.1');
    await page.click('#btn-f4-calc-run');
    const cadSt = await page.textContent('#f4-calc-status');
    const cadPrompt = await page.textContent('#f4-prompt-out');

    await page.selectOption('#f4-calc-sel', 'paracetamol_ped');
    await page.fill('[data-f4-cfield="pesoKg"]', '45');
    await page.fill('[data-f4-cfield="edadAnios"]', '14');
    await page.click('#btn-f4-calc-run');
    const paraSt = await page.textContent('#f4-calc-status');

    ok(
      'Tab 1 RAG + Calculadoras: citas aprobadas, abstencion limpia, bloqueo CAD K<3.5 y tope Paracetamol 3375 mg',
      /Crisis asmática pediátrica/i.test(ragOkTxt) && /2026-12-09/.test(ragOkTxt) && /BLOQUEO DE INSULINA/.test(cadSt) && /ESTADO DE ABSTENCION/.test(cadPrompt) && /3375 mg\/dia/.test(paraSt),
      JSON.stringify({ cadSt: cadSt.slice(0, 70), paraSt: paraSt.slice(0, 70) })
    );

    // Verificar 0 px desbordamiento en Tab 1
    const ovTab1 = await page.evaluate(() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth));

    // 2. Tab 2: HL7 FHIR R4 Bundle/document
    await page.click('#modal-fase4 [data-f4-tab="fhir"]');
    await page.click('#btn-f4-fhir-gen');
    const fhirSt = await page.textContent('#f4-fhir-status');
    const fhirJsonTxt = await page.textContent('#f4-fhir-out');
    const fhirParsed = JSON.parse(fhirJsonTxt || '{}');
    const ovTab2 = await page.evaluate(() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth));
    ok(
      'Tab 2 HL7 FHIR R4: genera Bundle/document valido con CIE-10 y panel TA LOINC 85354-9 (no certificacion DGIS)',
      /ok=true/.test(fhirSt) && fhirParsed.resourceType === 'Bundle' && fhirParsed.type === 'document' && fhirJsonTxt.includes('85354-9') && fhirJsonTxt.includes('J45.9'),
      fhirSt.slice(0, 100)
    );

    // 3. Tab 3: Inmutabilidad NOM-151 offline (sello SHA-256 + adenda + deteccion de alteracion)
    await page.click('#modal-fase4 [data-f4-tab="nom151"]');
    await page.click('#btn-f4-n151-seal');
    await page.waitForFunction(() => /Sello SHA-256 raíz creado/.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 4000 });
    await page.fill('#f4-n151-addendum', 'Adenda E2E: control favorable.');
    await page.click('#btn-f4-n151-add');
    await page.waitForFunction(() => /Adenda #1 anexada/.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 4000 });
    await page.click('#btn-f4-n151-verify');
    await page.waitForFunction(() => /Cadena NOM-151 íntegra/.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 4000 });

    // Si alguien altera el texto raiz, verificar detecta manipulacion
    const origText = await page.inputValue('#f4-n151-text');
    await page.fill('#f4-n151-text', 'Texto alterado ilegalmente');
    await page.click('#btn-f4-n151-verify');
    await page.waitForFunction(() => /Falla de integridad/.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 4000 });
    await page.fill('#f4-n151-text', origText);
    await page.click('#btn-f4-n151-verify');
    await page.waitForFunction(() => /Cadena NOM-151 íntegra/.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 4000 });
    const ovTab3 = await page.evaluate(() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth));

    const lsAfterOffline = await page.evaluate(() => Object.keys(localStorage).length);
    ok(
      'Modo offline Hub Fase 4: 0 red nube, 0 escrituras localStorage, 0 px overflow en 390x844',
      cloudHits === 0 && lsBefore === lsAfterOffline && ovTab1 === 0 && ovTab2 === 0 && ovTab3 === 0,
      JSON.stringify({ cloudHits, lsBefore, lsAfterOffline, ovTab1, ovTab2, ovTab3 })
    );
    await page.click('#btn-close-fase4');

    // 4. Conectar a residentassist-cloud local y anclar solo hashes en /v1/nom151/anchor + 503 en /v1/nom151/stamp
    const email = 'fase4.nom151@residentassist.app';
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
    await page.click('#btn-close-cloud');

    await irA(page, 'mas');
    await page.click('#btn-open-fase4');
    await page.click('#modal-fase4 [data-f4-tab="nom151"]');
    await page.click('#btn-f4-n151-anchor');
    await page.waitForFunction(() => /Hash anclado en nube.*NOM151-/.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 6000 });
    const anchorSt = await page.textContent('#f4-n151-status');
    const anchorOut = await page.textContent('#f4-n151-out');
    await page.click('#btn-f4-n151-stamp');
    await page.waitForFunction(() => /PSC_MODE|no habilitado|503/i.test((document.getElementById('f4-n151-status') || {}).textContent || ''), null, { timeout: 6000 });
    const stampSt = await page.textContent('#f4-n151-status');

    ok(
      'Nube NOM-151: ancla hashes con folio NOM151- (pscCertified=false) y /v1/nom151/stamp falla cerrado 503',
      /NOM151-/.test(anchorSt) && /"pscCertified": false/.test(anchorOut) && /PSC_MODE|no habilitado/i.test(stampSt),
      JSON.stringify({ anchorSt: anchorSt.slice(0, 80), stampSt: stampSt.slice(0, 80) })
    );

    ok('Sin errores de JavaScript en pruebas Fase 4', errs.length === 0, errs.join(' | '));
    await ctx.close();
  } finally {
    await b.close();
  }

  console.log(`\nRESUMEN E2E FASE 4: ${pass}/${pass + fail} OK${fail ? ` (${fail} fallas)` : ''}`);
  process.exit(fail ? 1 : 0);
})();
