// Prueba E2E Acceso obligatorio + Google, Apple y Microsoft (Hub, Recetario, /acceso/, 20 apps y residentassist-cloud v1.6.0)
// Desde el Hub v0.48 los botones salen solo si la nube confirma que funcionan: con ?api= se le dice a cuál preguntar.
// Uso: BASE=http://localhost:8175 CLOUD=http://localhost:8789 node pruebas/e2e_oauth_puerta.cjs
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { launch, motor } = require("./_pw.cjs");

const BASE = (process.env.BASE || "http://localhost:8175").replace(/\/$/, "");
const CLOUD = (process.env.CLOUD || "http://localhost:8789").replace(/\/$/, "");
const OUT = process.env.OUT || "";
if (OUT) fs.mkdirSync(OUT, { recursive: true });

let pass = 0;
let fail = 0;
const ok = (name, cond, detail) => {
  if (cond) pass++;
  else fail++;
  console.log((cond ? "✅ " : "❌ ") + name + (detail ? "  — " + JSON.stringify(detail) : ""));
};

const pausa = (p, ms) => p.waitForTimeout(ms);
const foto = async (p, name) => {
  if (!OUT) return;
  await p.screenshot({ path: path.join(OUT, name + ".png"), fullPage: false });
};

async function toggleOauth(flags) {
  await fetch(CLOUD + "/__dev/oauth-toggle", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(flags)
  });
}

(async () => {
  const b = await launch({ principal: true });
  const errs = [];

  try {
    // 1. Visitante sin cuenta: Hub bloqueado (móvil + escritorio, oscuro + claro) y sin desbordamiento
    for (const [label, vp, theme] of [
      ["hub-390-dark", { width: 390, height: 844 }, "dark"],
      ["hub-390-light", { width: 390, height: 844 }, "light"],
      ["hub-1440-dark", { width: 1440, height: 900 }, "dark"],
      ["hub-1440-light", { width: 1440, height: 900 }, "light"]
    ]) {
      const ctx = await b.newContext({ viewport: vp, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push(label + ": " + e.message));
      await p.goto(BASE + "/?api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
      if (theme === "light") {
        await p.evaluate(() => localStorage.setItem("ra_v1_theme", "light"));
        await p.reload({ waitUntil: "networkidle" });
      }
      await pausa(p, 250);
      await foto(p, label);
      const st = await p.evaluate(() => ({
        sinCuenta: document.documentElement.dataset.sinCuenta,
        overflow: document.documentElement.scrollWidth <= window.innerWidth + 1,
        catHidden: document.getElementById("spec-grid").getClientRects().length === 0,
        oauthN: [...document.querySelectorAll("[data-hub-oauth]")].filter((e) => e.getClientRects().length).length,
        bypass: !!document.querySelector(".casa-registro [data-casa-no]")
      }));
      ok(`Puerta Hub (${label}): catálogo bloqueado, 3 botones OAuth, cero bypass y sin desbordamiento`,
        st.sinCuenta === "1" && st.overflow && st.catHidden && st.oauthN === 3 && !st.bypass, st);
      await ctx.close();
    }

    // 2. Capturas /acceso/ y /apps/receta/ sin cuenta (390 y 1440, oscuro y claro)
    for (const [label, url, vp, theme] of [
      ["acceso-390-dark", "/acceso/?api=" + encodeURIComponent(CLOUD), { width: 390, height: 844 }, "dark"],
      ["acceso-1440-dark", "/acceso/?api=" + encodeURIComponent(CLOUD), { width: 1440, height: 900 }, "dark"],
      ["acceso-1440-light", "/acceso/?api=" + encodeURIComponent(CLOUD), { width: 1440, height: 900 }, "light"],
      ["receta-reg-390-dark", "/apps/receta/?api=" + encodeURIComponent(CLOUD), { width: 390, height: 844 }, "dark"],
      ["receta-reg-1440-dark", "/apps/receta/?api=" + encodeURIComponent(CLOUD), { width: 1440, height: 900 }, "dark"],
      ["receta-reg-1440-light", "/apps/receta/?api=" + encodeURIComponent(CLOUD), { width: 1440, height: 900 }, "light"]
    ]) {
      const ctx = await b.newContext({ viewport: vp, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push(label + ": " + e.message));
      await p.goto(BASE + url, { waitUntil: "networkidle" });
      if (theme === "light") {
        await p.evaluate(() => localStorage.setItem("ra_v1_theme", "light"));
        await p.reload({ waitUntil: "networkidle" });
      }
      await pausa(p, 250);
      await foto(p, label);
      const ov = await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1);
      ok(`Sin desbordamiento horizontal en ${label}`, ov);
      await ctx.close();
    }

    // 3. Flujo real OAuth Google desde Hub -> /apps/receta/ (cookie HttpOnly, cero tokens en storage, nombre prellenado)
    {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push("oauth-google: " + e.message));
      await p.goto(BASE + "/?api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
      await p.click('[data-hub-oauth="google"]');
      await p.waitForFunction(() => /Conectado con Google/.test(document.body.innerText), null, { timeout: 15000 });
      const gSt = await p.evaluate(() => {
        const c = JSON.parse(localStorage.getItem("ra_v1_cuenta_activa") || "null");
        const all = Object.keys(localStorage).map((k) => localStorage.getItem(k)).join(" ");
        return {
          url: location.pathname + location.hash,
          cuenta: c,
          medNom: localStorage.getItem("ra_v1_med_nombre"),
          tokenLeaked: /eyJ[A-Za-z0-9_-]{12,}|refreshToken|accessToken/i.test(all)
        };
      });
      ok("Google OAuth desde Hub completa PKCE + JWKS + HttpOnly y regresa conectado al Recetario sin tokens en storage",
        gSt.url === "/apps/receta/" && gSt.cuenta && gSt.cuenta.email === "dra.google@gmail.com" &&
        gSt.cuenta.provider === "google" && gSt.medNom === "Dra. Sofía Google" && !gSt.tokenLeaked, gSt);
      await ctx.close();
    }

    // 4. Flujo real OAuth Apple (form_post POST) tras intento directo de abrir /apps/tyo/ sin cuenta -> entra directo a TyO
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push("oauth-apple: " + e.message));
      await p.goto(BASE + "/apps/tyo/", { waitUntil: "networkidle" });
      const redir = new URL(p.url());
      ok("Abrir /apps/tyo/ sin cuenta redirige a /acceso/?next=/apps/tyo/", redir.pathname === "/acceso/" && redir.searchParams.get("next") === "/apps/tyo/", p.url());
      await p.goto(BASE + "/acceso/?next=" + encodeURIComponent("/apps/tyo/") + "&api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
      await p.click("#btn-oauth-apple");
      await p.waitForURL((u) => u.pathname === "/apps/tyo/", { timeout: 15000 });
      await pausa(p, 500);
      const aSt = await p.evaluate(() => ({
        path: location.pathname,
        cuenta: JSON.parse(localStorage.getItem("ra_v1_cuenta_activa") || "null"),
        h1: (document.querySelector("h1") || {}).textContent || ""
      }));
      ok("Apple OAuth (form_post) autentica y lleva directo al destino /apps/tyo/",
        aSt.path === "/apps/tyo/" && aSt.cuenta && aSt.cuenta.provider === "apple" && /TyO/i.test(aSt.h1), aSt);
      await ctx.close();
    }

    // 5. Flujo real OAuth Microsoft desde /apps/receta/ -> regresa conectado con nombre prellenado en paso 2
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push("oauth-ms: " + e.message));
      await p.goto(BASE + "/apps/receta/?api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
      await p.click('[data-pr="oauth"][data-prov="microsoft"]');
      await p.waitForFunction(() => /Conectado con Microsoft/.test(document.body.innerText), null, { timeout: 15000 });
      await p.click('[data-r="residente"]');
      await pausa(p, 150);
      await p.click('[data-pr="reg-esp"][data-e="tyo"]');
      await pausa(p, 150);
      const nomPrefill = await p.inputValue("#pr-r-nombre");
      ok("Microsoft OAuth en Recetario prellena el nombre en paso 2 antes del PIN", nomPrefill === "Dr. Luis Microsoft", nomPrefill);
      await ctx.close();
    }

    // 6. Un proveedor sin llaves no se ofrece; y si alguien llega con su aviso, se lo explica en español (nunca JSON crudo ni pantalla rota)
    await toggleOauth({ google: false });
    {
      const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push("oauth-disabled: " + e.message));
      await p.goto(BASE + "/acceso/?api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
      await p.waitForSelector("#btn-oauth-microsoft", { state: "visible", timeout: 10000 });
      ok("El proveedor sin llaves no se ofrece; los demás sí", !(await p.isVisible("#btn-oauth-google")) && (await p.isVisible("#btn-oauth-apple")));
      await p.goto(CLOUD + "/v1/auth/oauth/google/start?return=" + encodeURIComponent("/acceso/"));
      await p.waitForFunction(() => /todavía no está activo/.test((document.getElementById("auth-status") || {}).textContent || ""), null, { timeout: 10000 });
      const msg = await p.textContent("#auth-status");
      ok("Si alguien llega con el aviso de un proveedor sin llaves, /acceso/ lo explica en español y dice qué hacer", /Google/.test(msg) && /Crear mi cuenta/.test(msg), msg);
      await ctx.close();
    }
    await toggleOauth({ google: true });

    // 7. Con la nube que está publicada hoy (1.3.0, sin proveedores y con el correo en pausa): ni un botón que no funcione, en ninguna de las tres entradas
    for (const [label, url, botones] of [["portada", "/", "[data-hub-oauth], #casa-correo"], ["/acceso/", "/acceso/", "[data-oauth], #login-email, #reg-email"], ["registro", "/apps/receta/", ".pr-oauth-btn, a[href*='acceso/?modo=login']"]]) {
      const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
      const p = await ctx.newPage();
      p.on("pageerror", (e) => errs.push("nube-hoy: " + e.message));
      await ctx.route("**/v1/health", (r) => r.fulfill({ status: 200, contentType: "application/json", headers: { "Access-Control-Allow-Origin": "*" }, body: JSON.stringify({ ok: true, version: "1.3.0", modes: { email: "disabled" } }) }));
      await p.goto(BASE + url + "?api=" + encodeURIComponent(CLOUD), { waitUntil: "networkidle" });
      await pausa(p, 400);
      const ve = await p.evaluate((s) => [...document.querySelectorAll(s)].filter((e) => e.getClientRects().length).map((e) => e.id || e.textContent.trim()), botones);
      const quedan = label === "/acceso/" ? ve.filter((x) => !/email/.test(x)) : ve; // con ?api= (solo en localhost) /acceso/ deja el correo para probarlo
      ok(`Nube de hoy, ${label}: no ofrece lo que no funciona`, quedan.length === 0, ve);
      await ctx.close();
    }

    ok("0 errores de JavaScript en todo el recorrido OAuth y puerta de cuenta", errs.length === 0, errs);
  } finally {
    await toggleOauth({ google: true, apple: true, microsoft: true }).catch(() => {});
    await b.close();
  }

  console.log(`\nPuerta de cuenta + OAuth (${motor}): ${pass} bien · ${fail} con falla`);
  process.exit(fail ? 1 : 0);
})();
