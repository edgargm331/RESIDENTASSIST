// node herramientas/marca/pantallas.cjs <base> <carpeta PNG>   Capturas reales de la app para la portada y la campaña.
// Hora fija de guardia (22:40), sin número de versión ni fecha, para que no envejezcan. Necesita playwright (NODE_PATH) y CHROME_PATH.
"use strict";
const path = require("path"), fs = require("fs"); const { chromium } = require("playwright");
const [base, dir] = process.argv.slice(2);
const OCULTAR = ".ver-pill,.spec-pill,.ver-chip,.foot-ver,#ra-greet-date,.ra-dot-ok,.brand-title .badge,.toast{visibility:hidden!important}#ra-greet-date,.ra-dot-ok{display:none!important}";
const TOMAS = [
  { id: "hub", ruta: "/" },
  { id: "mg", ruta: "/apps/mg/" },
  { id: "urg", ruta: "/apps/urg/" },
  { id: "study", ruta: "/apps/study/" },
  { id: "ritmo", ruta: "/apps/ritmo/", datos: { ra_v1_rol: JSON.stringify({ cada: 4, inicio: "2027-01-11", nombre: "Guardia A" }) } },
  { id: "reto", ruta: "/diagnostico/?area=pedi" },
];
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
  for (const tema of ["dark", "light"]) for (const t of TOMAS) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, colorScheme: tema, serviceWorkers: "block", locale: "es-MX", timezoneId: "America/Mexico_City" });
    await ctx.addInitScript(([tema, datos]) => { try { localStorage.setItem("ra_v1_theme", tema); localStorage.setItem("ra_v1_hub_welcome_skip", "1"); for (const k in datos) localStorage.setItem(k, datos[k]); } catch (_) {} }, [tema, t.datos || {}]);
    const p = await ctx.newPage(); await p.clock.install({ time: new Date("2027-01-13T22:40:00-06:00") });
    await p.goto(base + t.ruta, { waitUntil: "load" }); await p.clock.runFor(1500); await p.evaluate(() => document.fonts.ready);
    await p.addStyleTag({ content: OCULTAR + "*{animation:none!important;transition:none!important;caret-color:transparent!important}" });
    await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(dir, t.id + (tema === "dark" ? "-oscuro" : "-claro") + ".png") });
    await ctx.close();
  }
  await b.close(); console.log(TOMAS.length * 2 + " capturas");
})();
