// Audita Content-Security-Policy y connect-src cerrado en las 21 apps y 5 paginas raiz (26 HTML).
// Correr: node --test pruebas/csp-apps.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const ROOT = path.resolve(__dirname, "..");

const APPS_NO_NET = ["enarm", "study", "usmle", "mir", "ritmo"];
const APPS_CLINICAL = [
  "mg", "cx", "gyo", "mi", "pedi", "psiq", "urg", "anest",
  "geri", "orl", "oftalmo", "radio", "derma", "uci", "tyo"
];

function readCsp(relPath) {
  const html = fs.readFileSync(path.join(ROOT, relPath), "utf8");
  const m = html.match(/<meta\s+http-equiv="Content-Security-Policy"\s+content="([^"]+)"/i);
  assert.ok(m, `Falta meta Content-Security-Policy en ${relPath}`);
  return m[1];
}

function getDirective(csp, name) {
  const m = csp.match(new RegExp(`(?:^|;)\\s*${name}\\s+([^;]+)`, "i"));
  assert.ok(m, `Falta directiva ${name} en CSP: ${csp}`);
  return m[1].trim();
}

test("las 26 paginas (21 apps + Hub/Inicio/Acceso/Citas/Diagnostico) tienen CSP sin connect-src https: abierto", () => {
  const roots = [
    "index.html",
    "inicio/index.html",
    "acceso/index.html",
    "citas/index.html",
    "diagnostico/index.html"
  ];
  const appDirs = fs.readdirSync(path.join(ROOT, "apps")).filter((d) =>
    fs.existsSync(path.join(ROOT, "apps", d, "index.html"))
  );
  assert.equal(appDirs.length, 21);

  const allPages = roots.concat(appDirs.map((d) => `apps/${d}/index.html`));
  assert.equal(allPages.length, 26);

  for (const rel of allPages) {
    const csp = readCsp(rel);
    const conn = getDirective(csp, "connect-src");
    assert.ok(!/(?:^|\s)https:(?:\s|$)/.test(conn), `${rel} conserva connect-src https: abierto (${conn})`);
    assert.equal(getDirective(csp, "object-src"), "'none'", `${rel} debe tener object-src 'none'`);
    // El Recetario es la página principal: abre las otras apps adentro, y solo las de este mismo sitio (v1.68)
    const marcos = rel === "apps/receta/index.html" ? "'self'" : "'none'";
    assert.equal(getDirective(csp, "frame-src"), marcos, `${rel} debe tener frame-src ${marcos}`);
  }
});

test("apps educativas/locales, Inicio y Diagnostico usan connect-src 'self' estricto", () => {
  for (const app of APPS_NO_NET) {
    const conn = getDirective(readCsp(`apps/${app}/index.html`), "connect-src");
    assert.equal(conn, "'self'", `apps/${app}/index.html debe restringir connect-src a 'self'`);
  }
  for (const rel of ["inicio/index.html", "diagnostico/index.html"]) {
    const conn = getDirective(readCsp(rel), "connect-src");
    assert.equal(conn, "'self'", `${rel} debe restringir connect-src a 'self'`);
  }
});

test("Recetario, Acceso, Citas y las 15 apps clinicas permiten solo origenes oficiales declarados", () => {
  for (const rel of ["apps/receta/index.html", "acceso/index.html", "citas/index.html"]) {
    const conn = getDirective(readCsp(rel), "connect-src");
    assert.ok(conn.includes("https://residentassist-cloud.edgargm331.workers.dev"), `${rel} debe incluir nube oficial`);
    assert.ok(!conn.includes("generativelanguage.googleapis.com"), `${rel} no debe llamar a Gemini directo`);
  }
  for (const app of APPS_CLINICAL) {
    const conn = getDirective(readCsp(`apps/${app}/index.html`), "connect-src");
    assert.ok(conn.includes("https://residentassist-cloud.edgargm331.workers.dev"), `${app} debe incluir nube oficial`);
    assert.ok(conn.includes("https://*.workers.dev"), `${app} debe permitir puente Workers propio`);
  }
});
