#!/usr/bin/env node
// Driver de Resident Assist: sirve el repo en un servidor estático propio (Node, sin Python)
// y maneja el Hub o cualquier app con Playwright (Chromium headless, 390x844 como iPhone).
//
// Uso (desde la raíz del repo):
//   node .claude/skills/run-residentassist/driver.cjs <comando> [args] [--theme dark|light] [--port 8131]
//
// Comandos:
//   shot <id|hub> [--tab tab-urg] [--out ruta.png]   captura de la app (o del Hub)
//   selftest <id...>                                  corre el autodiagnóstico y reporta N/M + errores JS
//   eval <id|hub> "<expresión JS>"                    evalúa en la página y muestra el resultado JSON
//   flow-hc                                           MG: crea ficha ficticia, abre la historia clínica, captura
//   flow-calc                                         MG: llena Función renal (datos ficticios), lee CG/CKD-EPI, captura
//   serve                                             solo deja el servidor arriba (Ctrl-C para salir)
//
// Capturas: .claude/skills/run-residentassist/shots/ (ignoradas por git).
const http = require("http");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "../../..");
const SHOTS = path.join(__dirname, "shots");
const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf("--" + name); if (i < 0) return def; const v = args[i + 1]; args.splice(i, 2); return v; };
const PORT = Number(opt("port", "8131"));
const THEME = opt("theme", "dark");
const TAB = opt("tab", "");
const OUT = opt("out", "");
const [cmd, ...rest] = args;

const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".cjs": "text/javascript",
  ".json": "application/json", ".webmanifest": "application/manifest+json", ".svg": "image/svg+xml", ".png": "image/png",
  ".jpg": "image/jpeg", ".css": "text/css", ".ico": "image/x-icon", ".woff2": "font/woff2", ".txt": "text/plain" };

function serve() {
  return new Promise((resolve, reject) => {
    const srv = http.createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
      let f = path.join(ROOT, p);
      if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
      if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
      if (!fs.existsSync(f)) { res.writeHead(404); return res.end("404"); }
      res.writeHead(200, { "Content-Type": TYPES[path.extname(f).toLowerCase()] || "application/octet-stream", "Cache-Control": "no-store" });
      fs.createReadStream(f).pipe(res);
    });
    srv.on("error", reject);
    srv.listen(PORT, "127.0.0.1", () => resolve(srv));
  });
}

function loadPlaywright() {
  try { return require("playwright"); } catch (_) {}
  const cands = [process.env.RA_TOOLS && path.join(process.env.RA_TOOLS, "node_modules/playwright"),
    path.join(require("os").homedir(), "ra-tools/node_modules/playwright")].filter(Boolean);
  for (const c of cands) { try { return require(c); } catch (_) {} }
  console.error("No encuentro Playwright. Instálalo: npm i --prefix ~/ra-tools playwright && npx --prefix ~/ra-tools playwright install chromium");
  process.exit(2);
}

const url = (id) => `http://127.0.0.1:${PORT}/` + (id === "hub" ? "" : `apps/${id}/`);

async function openPage(browser, id) {
  // serviceWorkers:'block' para que una versión vieja en caché no tape los cambios locales.
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: "block" });
  const page = await ctx.newPage();
  const errs = [];
  page.on("pageerror", (e) => errs.push(e.message));
  page.on("dialog", (d) => { errs.push("diálogo nativo: " + d.message()); d.dismiss(); });
  await page.goto(url(id));
  await page.evaluate((t) => { try { localStorage.setItem("ra_v1_theme", t); localStorage.setItem("anest_theme", t); } catch (_) {} }, THEME);
  await page.reload();
  await page.waitForTimeout(700);
  return { ctx, page, errs };
}

async function snap(page, name) {
  fs.mkdirSync(SHOTS, { recursive: true });
  const f = OUT ? path.resolve(OUT) : path.join(SHOTS, name + ".png");
  await page.screenshot({ path: f });
  console.log("captura: " + path.relative(ROOT, f));
}

async function selftest(page) {
  return page.evaluate(async () => {
    if (typeof window.ANEST_SELF_TEST === "function") { const x = window.ANEST_SELF_TEST(); return x.filter((t) => t.pass).length + "/" + x.length; }
    const btn = document.getElementById("btn-run-selftest") || document.getElementById("btn-run-tests") || document.querySelector('[id*="selftest"][id^="btn"]');
    if (!btn) return "sin botón de pruebas";
    btn.click();
    // Las apps con cifrado (Recetario, PBKDF2 600k) tardan más: espera hasta 15 s a que aparezca N/M.
    let t = "";
    for (let i = 0; i < 30; i++) {
      await new Promise((r) => setTimeout(r, 500));
      const s = document.getElementById("selftest-summary");
      const o = s && s.textContent.trim() ? s : document.getElementById("selftest-output") || document.querySelector('[id*="selftest"][id*="out"], [id*="selftest-result"]');
      t = o ? o.textContent.replace(/\s+/g, " ") : "";
      if (i >= 3 && /\d+\s*\/\s*\d+/.test(t)) break;
    }
    return (t.match(/\d+\s*\/\s*\d+/) || [t.slice(0, 80) || "sin salida"])[0].replace(/\s/g, "");
  });
}

(async () => {
  if (!cmd) { console.log(fs.readFileSync(__filename, "utf8").split("\n").slice(1, 17).join("\n")); process.exit(2); }
  const srv = await serve();
  if (cmd === "serve") { console.log("Sirviendo " + ROOT + " en " + url("hub") + " (Ctrl-C para salir)"); return; }
  const pw = loadPlaywright();
  const browser = await pw.chromium.launch({ args: ["--no-sandbox"] });
  let code = 0;
  try {
    if (cmd === "shot") {
      const id = rest[0] || "hub";
      const { ctx, page, errs } = await openPage(browser, id);
      if (TAB) { await page.click(`[data-tab="${TAB}"]`); await page.waitForTimeout(400); }
      await snap(page, `${id}-${THEME}${TAB ? "-" + TAB : ""}`);
      console.log("título: " + (await page.title()) + " · errores JS: " + (errs.join(" ; ") || "ninguno"));
      if (errs.length) code = 1;
      await ctx.close();
    } else if (cmd === "selftest") {
      for (const id of rest) {
        const { ctx, page, errs } = await openPage(browser, id);
        const r = await selftest(page);
        const [a, n] = r.split("/").map(Number);
        if (!(a && a === n) || errs.length) code = 1;
        console.log(`${id} [${THEME}] ${r} · errores JS: ${errs.join(" ; ") || "ninguno"}`);
        await ctx.close();
      }
    } else if (cmd === "eval") {
      const { ctx, page, errs } = await openPage(browser, rest[0]);
      const v = await page.evaluate((src) => { const r = (0, eval)(src); return r instanceof Promise ? r : r; }, rest[1]);
      console.log(JSON.stringify(v, null, 2));
      if (errs.length) console.log("errores JS: " + errs.join(" ; "));
      await ctx.close();
    } else if (cmd === "flow-study") {
      // Study: Inicio → Temario → tema (resumen, tarjeta con respuesta, pregunta respondida, caso) → Repaso → Práctica
      const { ctx, page, errs } = await openPage(browser, "study");
      await page.waitForTimeout(600);
      const s = async (n) => snap(page, "study-" + THEME + "-" + n);
      await s("1-inicio");
      await page.click('[data-tab="temario"]'); await page.waitForTimeout(300); await s("2-temario");
      await page.click('#temario-list .topic[data-slug="fracturas-expuestas"]'); await page.waitForTimeout(300); await s("3-resumen");
      await page.click('#tema-seg [data-modo="tarjetas"]'); await page.click('[data-card="ver"]'); await page.waitForTimeout(200); await s("4-tarjeta");
      await page.click('[data-q="4"]');
      await page.click('#tema-seg [data-modo="preguntas"]'); await page.click('[data-op="0"]'); await page.waitForTimeout(200); await s("5-pregunta");
      await page.click('#tema-seg [data-modo="caso"]'); await page.click('[data-cop="0"]'); await page.waitForTimeout(200); await s("6-caso");
      await page.click('[data-tab="repaso"]'); await page.waitForTimeout(300); await s("7-repaso");
      await page.click('[data-tab="practica"]'); await page.waitForTimeout(300); await s("8-practica");
      await page.click('[data-tab="inicio"]'); await page.waitForTimeout(300); await s("9-inicio-con-avance");
      const keys = await page.evaluate(() => Object.keys(localStorage).sort());
      console.log("claves: " + keys.join(", ") + " · errores JS: " + (errs.join(" ; ") || "ninguno"));
      if (errs.length) code = 1;
      await ctx.close();
    } else if (cmd === "flow-hc") {
      const { ctx, page, errs } = await openPage(browser, "mg");
      await page.click("#btn-new-patient");
      await page.fill("#ficha-nombre", "Paciente Ficticio Prueba");
      await page.fill("#ficha-edad", "40");
      await page.selectOption("#ficha-sexo", "F");
      await page.click("#btn-ficha-hc");
      await page.waitForSelector("#modal-hc.open", { timeout: 5000 });
      await page.waitForTimeout(400);
      const n = await page.locator("#hc-form details, #hc-form .hc-sec, #hc-form section").count();
      console.log("hoja de historia clínica abierta · secciones visibles: " + n);
      await snap(page, `mg-hc-${THEME}`);
      console.log("errores JS: " + (errs.join(" ; ") || "ninguno"));
      if (errs.length) code = 1;
      await ctx.close();
    } else if (cmd === "flow-calc") {
      const { ctx, page, errs } = await openPage(browser, "mg");
      // Función renal (panel abierto por defecto en Inicio). Datos ficticios.
      await page.click('[data-calc="renal"]');
      await page.fill("#ren-edad", "60"); await page.fill("#ren-peso", "70");
      await page.fill("#ren-talla", "170"); await page.fill("#ren-cr", "1.2");
      await page.selectOption("#ren-sexo", { index: 1 });
      await page.waitForTimeout(300);
      const out = await page.evaluate(() => ({ cg: document.getElementById("ren-cg-val").textContent,
        ckd: document.getElementById("ren-ckd-val").textContent, kdigo: document.getElementById("ren-kdigo-stage").textContent,
        tile: document.getElementById("tile-ren-val").textContent }));
      console.log("función renal · " + JSON.stringify(out));
      if (out.cg === "--") code = 1;
      await page.locator("#ren-cg-val").scrollIntoViewIfNeeded();
      await snap(page, `mg-renal-${THEME}`);
      console.log("errores JS: " + (errs.join(" ; ") || "ninguno"));
      if (errs.length) code = 1;
      await ctx.close();
    } else { console.error("Comando desconocido: " + cmd); code = 2; }
  } finally { await browser.close(); srv.close(); }
  process.exit(code);
})().catch((e) => { console.error(e && e.stack || e); process.exit(1); });
