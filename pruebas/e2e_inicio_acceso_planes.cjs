// Prueba E2E Inicio (/inicio/), Acceso (/acceso/) y Panel por Plan (Hub v0.25)
// Uso: BASE=http://localhost:8111 CLOUD=http://localhost:8789 node pruebas/e2e_inicio_acceso_planes.cjs
"use strict";
const { launch } = require("./_pw.cjs");

const BASE = process.env.BASE || "http://localhost:8111";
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
      ctaOff: (document.getElementById("cta-hero-offline") || {}).getAttribute("href")
    }));
    await pInit.click("#btn-bill-year");
    const txtYear = await pInit.textContent("#landing-plans-grid");
    ok(
      "/inicio/ carga offline (0 red, 0 localStorage), muestra 4 planes MXN y alterna Mensual/Anual",
      cloudInit === 0 && lsInit.length === 0 && cardsInit.count === 4 &&
        /\$199 MXN\/mes/.test(cardsInit.txtMonth) && /\$4,490 MXN\/año/.test(txtYear) &&
        cardsInit.ctaReg === "../acceso/?modo=registro" && cardsInit.ctaLog === "../acceso/?modo=login" && cardsInit.ctaOff === "../",
      `cards=${cardsInit.count}, ls=${lsInit.length}`
    );

    // 2. Acceso /acceso/: 0 red y 0 localStorage al abrir, entrada offline sin cuenta -> Hub free
    const pAccOff = await ctx1.newPage();
    pAccOff.on("pageerror", (e) => errs.push("accesoOff: " + e.message));
    let cloudAccBoot = 0;
    pAccOff.on("request", (q) => { if (q.url().startsWith(CLOUD)) cloudAccBoot++; });
    await pAccOff.goto(BASE + "/acceso/", { waitUntil: "networkidle" });
    const lsAccBoot = await pAccOff.evaluate(() => Object.keys(localStorage));
    await Promise.all([
      pAccOff.waitForURL(BASE + "/"),
      pAccOff.click("#btn-auth-offline")
    ]);
    await pAccOff.waitForLoadState("networkidle");
    const offStats = await pAccOff.evaluate(() => ({
      pill: (document.getElementById("hub-plan-pill") || {}).textContent || "",
      unlocked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length,
      locked: document.querySelectorAll('#plan-capabilities-grid [data-cap-state="locked"]').length,
      lsCloud: Object.keys(localStorage).filter((k) => /cloud|sync|e2ee|token/i.test(k)),
      launches: document.querySelectorAll("[data-launch]").length
    }));
    // Comprobar candado y vista previa sin bypass
    await pAccOff.click('#plan-preview-pills [data-plan-preview="consultorio"]');
    await pAccOff.click('#plan-capabilities-grid [data-cap-id="sync_study"]');
    const lockMsg = await pAccOff.textContent("#plan-upgrade-msg");
    const unlockedAfterPreview = await pAccOff.evaluate(() => document.querySelectorAll('#plan-capabilities-grid [data-cap-state="unlocked"]').length);
    await pAccOff.click('#filter-pills [data-filter="myplan"]');
    const recCount = await pAccOff.evaluate(() => document.querySelectorAll("#spec-grid [data-launch]").length);
    await pAccOff.click('#filter-pills [data-filter="all"]');
    ok(
      "/acceso/ offline entra a Hub v0.26 (2/6 desbloqueadas, vista previa no omite candado, filtro Para mi plan funciona)",
      cloudAccBoot === 0 && lsAccBoot.length === 0 && offStats.unlocked === 2 && offStats.locked === 4 &&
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
    await page.waitForFunction(() => /Código OTP de registro enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });
    const otp1 = await getLatestOtp(email);
    await page.fill("#reg-otp", otp1);
    await Promise.all([
      page.waitForURL((u) => u.pathname === "/"),
      page.click("#btn-reg-verify")
    ]);
    await page.waitForFunction((mail) => ((document.getElementById("hub-session-lbl") || {}).textContent || "").includes(mail), email, { timeout: 10000 });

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
    await sendStripeWebhook({
      id: `evt_plan_enarm_${RUN_ID}`,
      type: "checkout.session.completed",
      data: { object: { client_reference_id: postAuth.userId, customer: `cus_${RUN_ID}`, subscription: `sub_${RUN_ID}`, metadata: { userId: postAuth.userId, planId: "enarm" } } }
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
      data: { object: { client_reference_id: postAuth.userId, customer: `cus_${RUN_ID}`, subscription: `sub_${RUN_ID}`, metadata: { userId: postAuth.userId, planId: "residente" } } }
    });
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
      data: { object: { client_reference_id: postAuth.userId, customer: `cus_${RUN_ID}`, subscription: `sub_${RUN_ID}`, metadata: { userId: postAuth.userId, planId: "consultorio" } } }
    });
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

    // 5. Cierre de sesion desde Hub limpia hint e interfaz
    await page.click("#btn-hub-logout");
    await page.waitForFunction(() => /Modo offline local/.test((document.getElementById("hub-session-lbl") || {}).textContent || ""), null, { timeout: 6000 });
    const loggedOutHint = await page.evaluate(() => sessionStorage.getItem("ra_v1_auth_hint"));
    ok("Cerrar sesion desde barra del Hub limpia ra_v1_auth_hint y vuelve a Modo offline local", loggedOutHint === null);

    // 5B. Iniciar sesion con cuenta existente en /acceso/?modo=login -> OTP -> rehidratacion HttpOnly en /
    await page.goto(BASE + "/acceso/?modo=login&api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
    await page.fill("#login-email", email);
    await page.click("#btn-login-otp");
    await page.waitForFunction(() => /Código OTP de entrada enviado/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 8000 });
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
    await ctx2.close();

    // 5B. Hub v0.26: CIE-10 lazy-loaded y barra de enfoque 1 clic (#wedge-focus-bar)
    const ctx3 = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
    const pHub = await ctx3.newPage();
    pHub.on("pageerror", (e) => errs.push("hubV026: " + e.message));
    await pHub.goto(BASE + "/", { waitUntil: "networkidle" });
    const coldLazy = await pHub.evaluate(() => ({
      hasCieBoot: typeof window.RACIE10 !== "undefined",
      hasWedgeBar: !!document.getElementById("wedge-focus-bar"),
      cardsAll: document.querySelectorAll("#spec-grid [data-launch]").length
    }));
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
      "Hub v0.26 carga sin parsear RACIE10, aplica filtros #wedge-focus-bar (3/9/21) y carga CIE-10 bajo demanda",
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

    // 5D. ENARM Assist v1.14: arranca en base aprobada (94 casos / 280 reactivos), toggle Beta desmarcado y Vol. 1-5 marcados Borrador Beta
    const pEn = await ctx3.newPage();
    pEn.on("pageerror", (e) => errs.push("enarmV114: " + e.message));
    await pEn.goto(BASE + "/apps/enarm/", { waitUntil: "networkidle" });
    await pEn.waitForSelector("#en-beta-toggle", { timeout: 6000 });
    const enBetaDefault = await pEn.evaluate(() => !document.getElementById("en-beta-toggle").checked);
    await pEn.click('.nav-btn[data-tab="casos"]');
    await pEn.waitForSelector('#f-vol [data-fv="base"].on', { timeout: 4000 });
    const enBaseTxt = await pEn.textContent("#casos-body [data-practicar]");
    await pEn.click('#f-vol [data-fv="vol1"]');
    await pEn.waitForSelector('#f-vol [data-fv="vol1"].on', { timeout: 4000 });
    const enVol1Txt = await pEn.textContent("#casos-body");
    ok(
      "ENARM v1.14 separa base aprobada por defecto (94 casos / 280 reactivos, Beta opt-in) y marca Vol. 1-5 como Borrador Beta",
      enBetaDefault && /94 casos\s*·\s*280 reactivos/.test(enBaseTxt) && /Borrador Beta/.test(enVol1Txt),
      `betaDefault=${enBetaDefault}, baseBtn=${enBaseTxt}`
    );
    await ctx3.close();

    // 6. Auditoria responsiva 390x844 y 1440x900 (oscuro y claro) en /inicio/, /acceso/ y /
    let respOk = true;
    const respDetails = [];
    for (const urlPath of ["/inicio/", "/acceso/", "/"]) {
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
    ok("/inicio/, /acceso/ y / v0.26 sin desbordamiento (0 px) y fuentes cargadas en 390x844 y 1440x900 oscuro/claro", respOk, respDetails.join(" ; "));
    ok("Cero errores de JavaScript en E2E Inicio/Acceso/Planes", errs.length === 0, errs.join(" ; "));
  } finally {
    await b.close();
  }

  console.log(`\nResumen E2E Inicio/Acceso/Planes: ${pass} bien · ${fail} con falla`);
  process.exit(fail ? 1 : 0);
})();
