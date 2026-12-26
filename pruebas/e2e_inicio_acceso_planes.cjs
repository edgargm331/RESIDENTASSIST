// Prueba E2E Inicio (/inicio/), Acceso (/acceso/), Diagnostico (/diagnostico/) y Panel por Plan (Hub v0.28)
// Uso: BASE=http://localhost:8111 CLOUD=http://localhost:8789 node pruebas/e2e_inicio_acceso_planes.cjs
"use strict";
const { launch } = require("./_pw.cjs");

const BASE = process.env.BASE || "http://localhost:8111";
const irA = async (pg, v) => { const t = pg.locator('.ra-tab[data-ra-tab="' + v + '"]'); if (await t.isVisible().catch(() => false)) await t.click(); }; // Hub v0.29: pestañas en < 860 px
const CLOUD = process.env.CLOUD || "http://localhost:8789";

let pass = 0;
let fail = 0;
const ok = (name, cond, detail) => {
  if (cond) pass++;
  else fail++;
  console.log((cond ? "✅ " : "❌ ") + name + (detail ? "  — " + detail : ""));
};

async function getLatestOtp(email) {
  const r = await fetch(CLOUD + "/__dev/last-otp?email=" + encodeURIComponent(email));
  const d = await r.json();
  return d && d.latest ? d.latest.code : "";
}

async function sendStripeWebhook(event) {
  const rawBody = JSON.stringify(event);
  const signRes = await (await fetch(CLOUD + "/__dev/sign-stripe-webhook", { method: "POST", body: rawBody })).json();
  return fetch(CLOUD + "/v1/billing/webhook", {
    method: "POST",
    headers: { "Content-Type": "application/json", "Stripe-Signature": signRes.header },
    body: rawBody
  });
}

(async () => {
  const b = await launch();
  const errs = [];

  try {
    // 1. Landing /inicio/: 0 llamadas nube, 0 escrituras localStorage, 4 planes MXN y toggle Mensual/Anual
    const ctx1 = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const pInit = await ctx1.newPage();
    pInit.on("pageerror", (e) => errs.push("inicio: " + e.message));
    let cloudInit = 0;
    pInit.on("request", (q) => { if (q.url().startsWith(CLOUD)) cloudInit++; });
    await pInit.goto(BASE + "/inicio/", { waitUntil: "networkidle" });
    await pInit.evaluate(() => document.fonts.ready);

    const lsInit = await pInit.evaluate(() => Object.keys(localStorage));
    const cardsInit = await pInit.evaluate(() => ({
      count: document.querySelectorAll("[data-landing-plan]").length,
      txtMonth: (document.getElementById("landing-plans-grid") || {}).textContent || "",
      ctaReg: (document.getElementById("cta-hero-register") || {}).getAttribute("href"),
      ctaLog: (document.getElementById("cta-hero-login") || {}).getAttribute("href"),
      ctaDiag: (document.getElementById("cta-hero-diag") || {}).getAttribute("href"),
      ctaOff: document.getElementById("cta-hero-offline")
    }));
    await pInit.click("#btn-bill-year");
    const txtYear = await pInit.textContent("#landing-plans-grid");
    ok(
      "/inicio/ carga offline (0 red, 0 localStorage), muestra 4 planes MXN, alterna Mensual/Anual y sin botón de entrar sin cuenta",
      cloudInit === 0 && lsInit.length === 0 && cardsInit.count === 4 &&
        /\$199 MXN\/mes/.test(cardsInit.txtMonth) && /\$4,490 MXN\/año/.test(txtYear) &&
        cardsInit.ctaReg === "../acceso/?modo=registro" && cardsInit.ctaLog === "../acceso/?modo=login" &&
        cardsInit.ctaDiag === "../diagnostico/" && !cardsInit.ctaOff,
      `cards=${cardsInit.count}, ls=${lsInit.length}`
    );

    // 2. Acceso /acceso/: 0 red y 0 localStorage al abrir, ofrece Google/Apple/Microsoft + PIN, sin botón offline bypass
    const pAccOff = await ctx1.newPage();
    pAccOff.on("pageerror", (e) => errs.push("accesoOff: " + e.message));
    let cloudAccBoot = 0;
    pAccOff.on("request", (q) => { if (q.url().startsWith(CLOUD)) cloudAccBoot++; });
    await pAccOff.goto(BASE + "/acceso/", { waitUntil: "networkidle" });
    const lsAccBoot = await pAccOff.evaluate(() => Object.keys(localStorage));
    const accUi = await pAccOff.evaluate(() => ({
      oauth: [...document.querySelectorAll("[data-oauth]")].map((b) => b.getAttribute("data-oauth")),
      pinLink: (document.getElementById("btn-auth-pin-account") || {}).getAttribute("href"),
      offlineBypass: !!document.getElementById("btn-auth-offline")
    }));
    ok(
      "/acceso/ carga sin red ni localStorage, ofrece Google, Apple, Microsoft y cuenta con PIN, sin bypass sin cuenta",
      cloudAccBoot === 0 && lsAccBoot.length === 0 &&
        accUi.oauth.join(",") === "google,apple,microsoft" &&
        accUi.pinLink === "../apps/receta/#registro" && !accUi.offlineBypass,
      JSON.stringify(accUi)
    );

    // 2B. Hub v0.46 autenticado (vista clásica de _pw.cjs): capacidades y vista previa sin bypass
    await pAccOff.goto(BASE + "/", { waitUntil: "networkidle" });
    const offStats = await pAccOff.evaluate(() => ({
      pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
      unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length,
      locked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="locked"]').length,
      lsCloud: Object.keys(localStorage).filter((k) => /cloud|sync|e2ee|token/i.test(k)),
      launches: document.querySelectorAll("[data-launch]").length
    }));
    // Comprobar candado y vista previa sin bypass
    await irA(pAccOff, 'mas');
    await pAccOff.click('#plan-preview-pills [data-plan-preview="consultorio"]');
    await pAccOff.click('#plan-capabilities-grid [data-cap-id="sync_study"]');
    const lockMsg = await pAccOff.textContent("#plan-upgrade-msg");
    const unlockedAfterPreview = await pAccOff.evaluate(() => document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length);
    await irA(pAccOff, 'apps');
    await pAccOff.click('#filter-pills [data-filter="myplan"]');
    const recCount = await pAccOff.evaluate(() => document.querySelectorAll("#spec-grid [data-launch]").length);
    await pAccOff.click('#filter-pills [data-filter="all"]');
    ok(
      "Hub v0.46 autenticado (2/6 desbloqueadas, vista previa no omite candado, filtro Para mi plan funciona)",
      offStats.unlocked === 2 && offStats.locked === 4 &&
        offStats.lsCloud.length === 0 && offStats.launches === 21 && unlockedAfterPreview === 2 &&
        /ENARM Pro/.test(lockMsg) && recCount === 6,
      `off=${JSON.stringify(offStats)}, recCount=${recCount}`
    );
    await ctx1.close();

    // 3. Flujo completo: /inicio/ -> /acceso/?modo=registro&plan=residente&api=CLOUD -> registro OTP -> rehidratacion por cookie HttpOnly en /
    const ctx2 = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
    const page = await ctx2.newPage();
    page.on("pageerror", (e) => errs.push("flow: " + e.message));
    const RUN_ID = Date.now().toString(36);
    const email = `planes.e2e.${RUN_ID}@residentassist.app`;

    await page.goto(BASE + "/acceso/?modo=registro&plan=residente&api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
    const regPre = await page.evaluate(() => ({
      regVisible: !document.getElementById("panel-register").classList.contains("hidden"),
      preview: (document.getElementById("auth-plan-preview") || {}).textContent || ""
    }));
    await page.fill("#reg-email", email);
    await page.fill("#reg-med-nombre", "Dr. Planes E2E");
    await page.check("#reg-consent");
    await page.click("#btn-reg-otp");
    await page.waitForFunction(() => /Código (OTP )?de registro enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });
    const otp1 = await getLatestOtp(email);
    await page.fill("#reg-otp", otp1);
    await Promise.all([
      page.waitForURL((u) => u.pathname === "/"),
      page.click("#btn-reg-verify")
    ]);
    await page.waitForFunction((mail) => ((document.getElementById("hub-session-lbl") || {}).textContent || "").includes(mail), email, { timeout: 10000 });
    // El aviso «Elegiste Plan Residente» llega después de consultar la nube (entitlements): se espera, no se adivina.
    await page.waitForFunction(() => /Plan Residente/.test((document.getElementById("plan-upgrade-msg") || {}).textContent || ""), null, { timeout: 10000 }).catch(() => {});

    const postAuth = await page.evaluate(() => {
      const lsKeys = Object.keys(localStorage);
      const ssKeys = Object.keys(sessionStorage);
      const allVals = lsKeys.map((k) => localStorage.getItem(k) || "").concat(ssKeys.map((k) => sessionStorage.getItem(k) || "")).join(" ");
      return {
        pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
        lbl: (document.getElementById("hub-session-lbl") || {}).textContent || "",
        upMsg: (document.getElementById("plan-upgrade-msg") || {}).textContent || "",
        unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length,
        locked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="locked"]').length,
        tokenLeaked: /accessToken|refreshToken|eyJ[A-Za-z0-9_-]{12,}/i.test(lsKeys.concat(ssKeys).join(" ") + " " + allVals),
        medName: localStorage.getItem("ra_v1_med_nombre") || "",
        userId: (window.RA_CLOUD && window.RA_CLOUD.client && window.RA_CLOUD.client.getUser() || {}).id || ""
      };
    });
    ok(
      "Registro en /acceso/ rehidrata sesion por cookie HttpOnly en /, cero tokens en storage y fail-closed a free hasta pagar",
      regPre.regVisible && /Plan Residente/.test(regPre.preview) &&
        !postAuth.tokenLeaked && postAuth.medName === "Dr. Planes E2E" &&
        postAuth.unlocked === 2 && postAuth.locked === 4 &&
        /Plan Residente/.test(postAuth.upMsg) && !!postAuth.userId,
      JSON.stringify(postAuth)
    );

    // 4. Transiciones en vivo por Webhook Stripe firmado: enarm (3/6) -> residente (4/6) -> consultorio (6/6) -> past_due (2/6 fail-closed)
    //    Desde la nube v1.5.0 el plan solo se activa con el pago confirmado: los avisos llevan mode y payment_status como los de Stripe.
    await sendStripeWebhook({
      id: `evt_plan_enarm_${RUN_ID}`,
      type: "checkout.session.completed",
      data: { object: { client_reference_id: postAuth.userId, mode: "subscription", payment_status: "paid", customer: `cus_${RUN_ID}`, subscription: `sub_${RUN_ID}`, metadata: { userId: postAuth.userId, planId: "enarm" } } }
    });
    await page.reload({ waitUntil: "networkidle" });
    await page.waitForFunction(() => /ENARM Pro/.test((document.getElementById("hub-plan-pill") || {}).textContent || ""), null, { timeout: 10000 });
    const stEnarm = await page.evaluate(() => ({
      pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
      unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length,
      syncStudy: document.querySelector('#plan-capabilities-grid [data-cap-id="sync_study"]').getAttribute("data-cap-state"),
      syncClin: document.querySelector('#plan-capabilities-grid [data-cap-id="sync_clinical"]').getAttribute("data-cap-state")
    }));
    ok(
      "Plan ENARM Pro tras recarga rehidrata 3/6 capacidades (sync_study desbloqueado, sync_clinical bloqueado)",
      stEnarm.unlocked === 3 && stEnarm.syncStudy === "unlocked" && stEnarm.syncClin === "locked",
      JSON.stringify(stEnarm)
    );

    await sendStripeWebhook({
      id: `evt_plan_residente_${RUN_ID}`,
      type: "checkout.session.completed",
      data: { object: { client_reference_id: postAuth.userId, mode: "subscription", payment_status: "paid", customer: `cus_${RUN_ID}`, subscription: `sub_${RUN_ID}`, metadata: { userId: postAuth.userId, planId: "residente" } } }
    });
    await irA(page, 'mas');
    await page.click("#btn-hub-plans");
    await page.waitForSelector("#modal-cloud.open", { timeout: 4000 });
    await page.click("#btn-cl-load-plans");
    await page.waitForFunction(() => /Plan:\s*residente/.test((document.getElementById("cl-plan-badge") || {}).textContent || ""), null, { timeout: 8000 });
    await page.click("#btn-close-cloud");
    const stRes = await page.evaluate(() => ({
      pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
      unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length,
      syncClin: document.querySelector('#plan-capabilities-grid [data-cap-id="sync_clinical"]').getAttribute("data-cap-state"),
      consLite: document.querySelector('#plan-capabilities-grid [data-cap-id="consultorio_lite"]').getAttribute("data-cap-state")
    }));
    ok(
      "Plan Residente desbloquea 4/6 capacidades en vivo (sync_clinical activo, consultorio_lite bloqueado)",
      stRes.unlocked === 4 && stRes.syncClin === "unlocked" && stRes.consLite === "locked",
      JSON.stringify(stRes)
    );

    await sendStripeWebhook({
      id: `evt_plan_consultorio_${RUN_ID}`,
      type: "checkout.session.completed",
      data: { object: { client_reference_id: postAuth.userId, mode: "subscription", payment_status: "paid", customer: `cus_${RUN_ID}`, subscription: `sub_${RUN_ID}`, metadata: { userId: postAuth.userId, planId: "consultorio" } } }
    });
    await irA(page, 'mas');
    await page.click("#btn-hub-plans");
    await page.waitForSelector("#modal-cloud.open", { timeout: 4000 });
    await page.click("#btn-cl-load-plans");
    await page.waitForFunction(() => /Plan:\s*consultorio/.test((document.getElementById("cl-plan-badge") || {}).textContent || ""), null, { timeout: 8000 });
    await page.click("#btn-close-cloud");
    const stCons = await page.evaluate(() => ({
      pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
      unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length
    }));
    ok(
      "Plan Consultorio Lite desbloquea 6/6 capacidades completas en vivo",
      stCons.unlocked === 6 && /Consultorio Lite/.test(stCons.pill),
      JSON.stringify(stCons)
    );

    await sendStripeWebhook({
      id: `evt_plan_pastdue_${RUN_ID}`,
      type: "invoice.payment_failed",
      data: { object: { customer: `cus_${RUN_ID}` } }
    });
    await page.reload({ waitUntil: "networkidle" });
    await page.waitForFunction((mail) => ((document.getElementById("hub-session-lbl") || {}).textContent || "").includes(mail), email, { timeout: 10000 });
    const stPastDue = await page.evaluate(() => ({
      pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
      unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length
    }));
    ok(
      "Estado past_due falla cerrado a Gratis Offline (2/6 capacidades) manteniendo sesion Resident ID",
      stPastDue.unlocked === 2 && /past_due/.test(stPastDue.pill),
      JSON.stringify(stPastDue)
    );

    // 5. Cierre de sesion desde Hub limpia hint, cuenta activa y vuelve a la puerta de acceso obligatoria
    await irA(page, 'mas');
    await page.click("#btn-hub-logout");
    await page.waitForFunction(() => document.documentElement.dataset.sinCuenta === "1", null, { timeout: 6000 });
    const loggedOutState = await page.evaluate(() => ({
      hint: sessionStorage.getItem("ra_v1_auth_hint"),
      cuenta: localStorage.getItem("ra_v1_cuenta_activa"),
      sinCuenta: document.documentElement.dataset.sinCuenta
    }));
    ok("Cerrar sesion desde barra del Hub limpia hint/cuenta y vuelve a la puerta de acceso obligatoria",
      loggedOutState.hint === null && loggedOutState.cuenta === null && loggedOutState.sinCuenta === "1", JSON.stringify(loggedOutState));

    // 5B. Iniciar sesion con cuenta existente en /acceso/?modo=login -> OTP -> rehidratacion HttpOnly en /
    await page.goto(BASE + "/acceso/?modo=login&api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
    await page.fill("#login-email", email);
    await page.click("#btn-login-otp");
    await page.waitForFunction(() => /Código (OTP )?de entrada enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });
    const otpLogin = await getLatestOtp(email);
    await page.fill("#login-otp", otpLogin);
    await Promise.all([
      page.waitForURL((u) => u.pathname === "/"),
      page.click("#btn-login-verify")
    ]);
    await page.waitForFunction((mail) => ((document.getElementById("hub-session-lbl") || {}).textContent || "").includes(mail), email, { timeout: 10000 });
    const loginRehyd = await page.evaluate(() => {
      const lsKeys = Object.keys(localStorage);
      const ssKeys = Object.keys(sessionStorage);
      const allVals = lsKeys.map((k) => localStorage.getItem(k) || "").concat(ssKeys.map((k) => sessionStorage.getItem(k) || "")).join(" ");
      return {
        lbl: (document.getElementById("hub-session-lbl") || {}).textContent || "",
        tokenLeaked: /accessToken|refreshToken|eyJ[A-Za-z0-9_-]{12,}/i.test(lsKeys.concat(ssKeys).join(" ") + " " + allVals)
      };
    });
    ok("Iniciar sesion en /acceso/?modo=login rehidrata sesion por cookie HttpOnly en / sin tokens en storage", loginRehyd.lbl.includes(email) && !loginRehyd.tokenLeaked, JSON.stringify(loginRehyd));

    // Telemetria opt-in en nube desde Hub v0.28 con sesion activa en ctx2
    await page.click("#btn-settings");
    await page.waitForSelector("#piloto-cloud-optin", { timeout: 4000 });
    await page.click("#piloto-cloud-optin");
    await page.click("#btn-close-settings");
    await irA(page, 'apps');
    await page.click('#wedge-focus-bar [data-wedge-pick="wedge_enarm"]');
    await page.waitForTimeout(350);
    await page.click("#btn-settings");
    await page.click("#btn-piloto-cloud-summary");
    await page.waitForFunction(() => {
      const box = document.getElementById("piloto-cloud-box");
      return box && box.style.display !== "none" && /myEventsCount/.test(box.textContent || "");
    }, null, { timeout: 6000 });
    const telSumTxt = await page.textContent("#piloto-cloud-box");
    const telSum = JSON.parse(telSumTxt);
    ok(
      "Telemetria opt-in sin PII envia evento al habilitar casilla y consulta /v1/telemetry/summary (pilotBoard=null)",
      telSum && telSum.ok === true && telSum.myEventsCount >= 1 && telSum.pilotBoard === null,
      telSumTxt.slice(0, 180)
    );
    await page.click("#btn-close-settings");
    await ctx2.close();

    // 5B. Hub v0.28: CIE-10 lazy-loaded y barra de enfoque 1 clic (#wedge-focus-bar)
    const ctx3 = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
    const pHub = await ctx3.newPage();
    pHub.on("pageerror", (e) => errs.push("hubV026: " + e.message));
    await pHub.goto(BASE + "/", { waitUntil: "networkidle" });
    const coldLazy = await pHub.evaluate(() => ({
      hasCieBoot: typeof window.RACIE10 !== "undefined",
      hasWedgeBar: !!document.getElementById("wedge-focus-bar"),
      cardsAll: document.querySelectorAll("#spec-grid [data-launch]").length
    }));
    await irA(pHub, 'apps');
    await pHub.click('#wedge-focus-bar [data-wedge-pick="wedge_enarm"]');
    const nEnarmWedge = await pHub.evaluate(() => document.querySelectorAll("#spec-grid [data-launch]").length);
    await pHub.click('#wedge-focus-bar [data-wedge-pick="wedge_guardia"]');
    const nGuardiaWedge = await pHub.evaluate(() => document.querySelectorAll("#spec-grid [data-launch]").length);
    await pHub.click('#wedge-focus-bar [data-wedge-pick="all"]');
    const nAllWedge = await pHub.evaluate(() => document.querySelectorAll("#spec-grid [data-launch]").length);
    await pHub.click("#btn-cie10");
    await pHub.waitForSelector("#modal-cie10.open", { timeout: 5000 });
    await pHub.waitForFunction(() => !!window.RACIE10 && document.querySelectorAll("#cie10-chapter option").length > 1, null, { timeout: 6000 });
    await pHub.fill("#cie10-search", "DM2");
    await pHub.waitForTimeout(200);
    const cieLazyTxt = await pHub.textContent("#cie10-results");
    await pHub.click("#btn-close-cie10");
    ok(
      "Hub v0.45 carga sin parsear RACIE10, aplica filtros #wedge-focus-bar (3/9/21) y carga CIE-10 bajo demanda",
      !coldLazy.hasCieBoot && coldLazy.hasWedgeBar && coldLazy.cardsAll === 21 &&
        nEnarmWedge === 3 && nGuardiaWedge === 9 && nAllWedge === 21 && /E11\.9/.test(cieLazyTxt),
      JSON.stringify({ coldLazy, nEnarmWedge, nGuardiaWedge, nAllWedge })
    );

    // 5C. Citas publicas (/citas/): rechaza API no autorizada sin DOM XSS y 0 localStorage al abrir en frio
    const ctxCitas = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
    const pCitasCold = await ctxCitas.newPage();
    pCitasCold.on("pageerror", (e) => errs.push("citasCold: " + e.message));
    await pCitasCold.goto(BASE + "/citas/", { waitUntil: "networkidle" });
    const citasColdLs = await pCitasCold.evaluate(() => Object.keys(localStorage).length);
    const pCitasEvil = await ctxCitas.newPage();
    pCitasEvil.on("pageerror", (e) => errs.push("citasEvil: " + e.message));
    await pCitasEvil.goto(BASE + "/citas/?doc=demo&api=https://evil.example/%3Cimg%20src=x%20onerror=1%3E", { waitUntil: "networkidle" });
    const citasEvilCheck = await pCitasEvil.evaluate(() => ({
      alertTxt: (document.getElementById("citas-alert") || {}).textContent || "",
      injectedDom: document.querySelectorAll("#citas-alert img, #citas-alert script, #citas-slots img").length,
      evilSlots: document.querySelectorAll("#citas-slots [data-hora]").length
    }));
    await ctxCitas.close();
    ok(
      "/citas/ bloquea URL de backend no permitida sin inyectar HTML y mantiene 0 localStorage al abrir",
      citasColdLs === 0 && /no permitido|inv[aá]lida/i.test(citasEvilCheck.alertTxt) && citasEvilCheck.injectedDom === 0 && citasEvilCheck.evilSlots === 0,
      `ls=${citasColdLs}, evil=${JSON.stringify(citasEvilCheck)}`
    );

    // 5D. ENARM Assist v1.26, banco aprobado y volúmenes 6–11 en revisión
    const pEn = await ctx3.newPage();
    pEn.on("pageerror", (e) => errs.push("ENARM: " + e.message));
    await pEn.goto(BASE + "/apps/enarm/", { waitUntil: "networkidle" });
    await pEn.waitForSelector("#hoy-body .alert.ok", { timeout: 6000 });
    const enHoyTxt = await pEn.textContent("#hoy-body .alert.ok");
    const enBetaToggle = await pEn.isChecked("#en-beta-toggle");
    await pEn.click('.nav-btn[data-tab="casos"]');
    await pEn.waitForSelector('#f-vol [data-fv="todos"].on', { timeout: 4000 });
    const enPracticarTxt = await pEn.textContent("#casos-body [data-practicar]");
    ok(
      "ENARM v1.26 mantiene 547 casos aprobados y ofrece 312 adicionales en Casos",
      !enBetaToggle &&
        /547 casos, 1708 reactivos y 1146 perlas/.test(enHoyTxt) && /859 casos.*2364 reactivos/.test(enPracticarTxt),
      `betaToggle=${enBetaToggle}, hoy=${enHoyTxt}, btn=${enPracticarTxt}`
    );
    await ctx3.close();

    // 5E. Embudo organico /diagnostico/: 0 red externa, 0 localStorage al abrir, 5 preguntas aprobadas y diagnostico
    const ctxDiag = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
    const pDiag = await ctxDiag.newPage();
    pDiag.on("pageerror", (e) => errs.push("diagnostico: " + e.message));
    let cloudDiagHits = 0;
    pDiag.on("request", (q) => { if (q.url().startsWith(CLOUD)) cloudDiagHits++; });
    await pDiag.goto(BASE + "/diagnostico/", { waitUntil: "networkidle" });
    await pDiag.waitForSelector('[data-diag-opt="0"]', { timeout: 6000 });
    const diagColdLs = await pDiag.evaluate(() => Object.keys(localStorage).length);
    for (let step = 0; step < 5; step++) {
      await pDiag.click('[data-diag-opt="0"]');
      await pDiag.waitForSelector("#btn-diag-next", { timeout: 4000 });
      await pDiag.click("#btn-diag-next");
    }
    await pDiag.waitForSelector("#diag-result:not(.hidden)", { timeout: 5000 });
    const diagResInfo = await pDiag.evaluate(() => ({
      breakdownCount: document.querySelectorAll("#diag-breakdown .area-card").length,
      seasonHref: (document.getElementById("cta-diag-season") || {}).getAttribute("href") || "",
      sin899: !/899|Temporada/.test(document.body.textContent),
      studyHref: (document.getElementById("cta-diag-study") || {}).getAttribute("href") || ""
    }));
    ok(
      "/diagnostico/ carga 0 red nube y 0 localStorage, completa 5 preguntas aprobadas, invita a cuenta gratis (sin Pase Temporada, fila 123) y enlaza a Study",
      cloudDiagHits === 0 && diagColdLs === 0 && diagResInfo.breakdownCount >= 1 &&
        diagResInfo.seasonHref === "../acceso/?modo=registro" && diagResInfo.sin899 &&
        diagResInfo.studyHref.startsWith("../apps/"),
      JSON.stringify({ cloudDiagHits, diagColdLs, diagResInfo })
    );

    // 5F. /inicio/ sin Pase Temporada visible (fila 123) + Anest lazy jsPDF
    const pInitSeason = await ctxDiag.newPage();
    pInitSeason.on("pageerror", (e) => errs.push("initSeason: " + e.message));
    await pInitSeason.goto(BASE + "/inicio/", { waitUntil: "networkidle" });
    const seasonOculto = await pInitSeason.evaluate(() => { const b = document.getElementById("btn-bill-season"); return !!b && b.hidden && b.offsetParent === null; });
    const enarmCardInfo = await pInitSeason.evaluate(() => {
      const card = document.querySelector('#landing-plans-grid [data-landing-plan="enarm"]');
      const cta = card && card.querySelector("[data-plan-cta]");
      return {
        txt: (card && card.textContent) || "",
        href: (cta && cta.getAttribute("href")) || ""
      };
    });
    const pAn = await ctxDiag.newPage();
    pAn.on("pageerror", (e) => errs.push("anestV122: " + e.message));
    await pAn.goto(BASE + "/apps/anest/", { waitUntil: "networkidle" });
    const anBootNoPdf = await pAn.evaluate(() => typeof window.jspdf === "undefined");
    await pAn.click('.nav-btn[data-tab="tab-guardia"]');
    await pAn.click('#guardia-subnav [data-gview="tests"]');
    await pAn.waitForSelector("#guardia-stage .card-title", { timeout: 30000 }); // el autodiagnóstico completo tarda más de 5 s
    const anTestsTitle = await pAn.textContent("#guardia-stage .card-title");
    await ctxDiag.close();
    ok(
      "/inicio/ oculta el Pase Temporada $899 (fila 123), las tarjetas no enlazan interval=season y Anest difiere jsPDF y aprueba todo su autodiagnóstico",
      seasonOculto && !/899/.test(enarmCardInfo.txt) && !/interval=season/.test(enarmCardInfo.href) &&
        anBootNoPdf && ((m) => !!m && m[1] === m[2] && Number(m[2]) > 0)(/\((\d+)\/(\d+)\)/.exec(anTestsTitle)),
      JSON.stringify({ seasonOculto, enarmCardInfo: enarmCardInfo.href, anBootNoPdf, anTestsTitle })
    );

    // 5G. Hub v0.28: boveda local IndexedDB AES-GCM (RAVaultIDB 1.0) migra SM-2 sin filtrar secretos ni tokens y purga limpio
    const ctxIdb = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
    const pIdb = await ctxIdb.newPage();
    pIdb.on("pageerror", (e) => errs.push("hubVaultIdb: " + e.message));
    await pIdb.goto(BASE + "/", { waitUntil: "networkidle" });
    await pIdb.waitForSelector("#btn-open-cloud", { timeout: 6000 });
    const coldCheck = await pIdb.evaluate(async () => {
      const dbs = typeof indexedDB.databases === "function" ? await indexedDB.databases() : [];
      return {
        ver: window.RAVaultIDB && window.RAVaultIDB.version,
        hasIdbOnBoot: dbs.some((d) => d && d.name === "ra_v1_vault_idb"),
        lsVaultLeak: Object.keys(localStorage).filter((k) => /cloud|sync|e2ee|token|vault_idb/i.test(k)).length
      };
    });
    await pIdb.evaluate(() => {
      localStorage.setItem("ra_v1_enarm_sm2_e2e", JSON.stringify({ step: 2, secreto: "CLI_SM2_CIFRADO" }));
      localStorage.setItem("ra_cloud_token_e2e", "TOKEN_PROHIBIDO_NO_MIGRAR");
    });
    await irA(pIdb, 'mas');
    await pIdb.click("#btn-open-cloud");
    await pIdb.click('#modal-cloud [data-cl-tab="vault"]');
    await pIdb.fill("#cl-vault-pass", "clave-idb-e2e-2026");
    await pIdb.click("#btn-cl-idb-migrate");
    await pIdb.waitForFunction(
      () => /migrados/.test((document.getElementById("cl-idb-status") || {}).textContent || ""),
      { timeout: 8000 }
    );
    const migrateTxt = await pIdb.textContent("#cl-idb-status");
    const idbRaw = await pIdb.evaluate(() => new Promise((resolve) => {
      const req = indexedDB.open("ra_v1_vault_idb", 1);
      req.onsuccess = () => {
        const db = req.result;
        const tx = db.transaction("records", "readonly");
        const st = tx.objectStore("records");
        const getAll = st.getAll();
        getAll.onsuccess = () => {
          const rows = getAll.result || [];
          const jsonStr = JSON.stringify(rows);
          db.close();
          resolve({
            count: rows.length,
            hasCtIvAad: rows.every((r) => typeof r.ct === "string" && typeof r.iv === "string" && typeof r.aad === "string"),
            leaksPlain: /CLI_SM2_CIFRADO|TOKEN_PROHIBIDO_NO_MIGR/.test(jsonStr)
          });
        };
      };
      req.onerror = () => resolve({ count: 0, hasCtIvAad: false, leaksPlain: true });
    }));
    await pIdb.click("#btn-cl-idb-clear");
    await pIdb.waitForFunction(
      () => /purgada \(0 registros\)/.test((document.getElementById("cl-idb-status") || {}).textContent || ""),
      { timeout: 6000 }
    );
    const clearTxt = await pIdb.textContent("#cl-idb-status");
    await ctxIdb.close();
    ok(
      "Hub v0.45 RAVaultIDB 1.0 cifra en IndexedDB (AES-GCM + AAD, excluye tokens, 0 escrituras en arranque y purga limpia)",
      coldCheck.ver === "1.0.0" &&
        !coldCheck.hasIdbOnBoot &&
        coldCheck.lsVaultLeak === 0 &&
        /1 registro\(s\) migrados.*total en bóveda local:\s*1/.test(migrateTxt) &&
        idbRaw.count === 1 &&
        idbRaw.hasCtIvAad &&
        !idbRaw.leaksPlain &&
        /purgada \(0 registros\)/.test(clearTxt),
      JSON.stringify({ coldCheck, migrateTxt, idbRaw, clearTxt })
    );

    // 6. Auditoria responsiva 390x844 y 1440x900 (oscuro y claro) en /inicio/, /acceso/, /diagnostico/ y /
    let respOk = true;
    const respDetails = [];
    for (const urlPath of ["/inicio/", "/acceso/", "/diagnostico/", "/"]) {
      for (const vp of [{ w: 390, h: 844 }, { w: 1440, h: 900 }]) {
        for (const theme of ["dark", "light"]) {
          const c = await b.newContext({ viewport: { width: vp.w, height: vp.h }, serviceWorkers: "block" });
          await c.addInitScript((t) => localStorage.setItem("ra_v1_theme", t), theme);
          const pg = await c.newPage();
          pg.on("pageerror", (e) => errs.push(`resp(${urlPath}): ${e.message}`));
          await pg.goto(BASE + urlPath, { waitUntil: "networkidle" });
          await pg.evaluate(() => document.fonts.ready);
          const chk = await pg.evaluate(() => {
            const doc = document.documentElement;
            const fonts = Array.from(document.fonts).filter((f) => f.status === "loaded").map((f) => f.family);
            return {
              ov: Math.max(0, doc.scrollWidth - doc.clientWidth),
              hasFonts: fonts.some((f) => /Crimson Pro/i.test(f)) && fonts.some((f) => /Commissioner/i.test(f))
            };
          });
          if (chk.ov > 0 || !chk.hasFonts) {
            respOk = false;
            respDetails.push(`${urlPath}[${vp.w}x${vp.h}/${theme}]:ov=${chk.ov},fonts=${chk.hasFonts}`);
          }
          await c.close();
        }
      }
    }
    ok("/inicio/, /acceso/, /diagnostico/ y / v0.45 sin desbordamiento (0 px) y fuentes cargadas en 390x844 y 1440x900 oscuro/claro", respOk, respDetails.join(" ; "));

    // 7. Bloque 1: /inicio/ y /acceso/ en español médico claro (0 jerga técnica) + aviso amable si 503
    const ctxJerga = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
    const pJ1 = await ctxJerga.newPage();
    pJ1.on("pageerror", (e) => errs.push("jergaInicio: " + e.message));
    await pJ1.goto(BASE + "/inicio/", { waitUntil: "networkidle" });
    const txtInicio = await pJ1.evaluate(() => document.body.innerText);
    const pJ2 = await ctxJerga.newPage();
    pJ2.on("pageerror", (e) => errs.push("jergaAcceso: " + e.message));
    await pJ2.route("**/v1/auth/register/start", (r) => r.fulfill({ status: 503, contentType: "application/json", body: JSON.stringify({ ok: false, error: "EMAIL_MODE disabled (503)" }) }));
    await pJ2.goto(BASE + "/acceso/?modo=registro", { waitUntil: "networkidle" });
    const txtAcceso = await pJ2.evaluate(() => document.body.innerText);
    await pJ2.fill("#reg-email", "colega.piloto@ejemplo.mx");
    await pJ2.click("#btn-reg-otp");
    await pJ2.waitForFunction(() => /pausa temporal/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 5000 });
    const status503 = await pJ2.textContent("#auth-status");
    await ctxJerga.close();
    const jargonRe = /\bOTP\b|\bTOTP\b|\bPasskey\b|zero-knowledge|\bE2EE\b|almacenamiento local|\bAES-GCM\b|\bRAG\b|\bPII\b/i;
    ok(
      "/inicio/ y /acceso/ usan lenguaje médico claro (0 jerga técnica) y muestran aviso amable sin exponer 503 cuando el correo está en pausa",
      !jargonRe.test(txtInicio) && !jargonRe.test(txtAcceso) && /1,708/.test(txtInicio) &&
        /pausa temporal/.test(status503) && !/503|EMAIL_MODE/i.test(status503),
      `status503=${status503}`
    );

    ok("Cero errores de JavaScript en E2E Inicio/Acceso/Planes", errs.length === 0, errs.join(" ; "));
  } finally {
    await b.close();
  }

  console.log(`\nResumen E2E Inicio/Acceso/Planes: ${pass} bien · ${fail} con falla`);
  process.exit(fail ? 1 : 0);
})();
