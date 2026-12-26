// El Hub y cada app deben quedar guardados para abrir sin internet TAL COMO los sirve Cloudflare.
// Cloudflare contesta /x/index.html con una redirección a /x/, y el navegador rechaza una página redirigida que venga de la caché.
// El Recetario exigía ese archivo para instalarse y por eso nunca abrió sin internet en residentassist.app (v1.0 a v1.63); con el
// servidor local no se notaba, porque ese no redirige. Aquí se corre cada sw.js con red y caché simuladas:
//   1) la instalación termina;  2) sin red abre la app;  3) sin red está todo lo que la página pide al abrir y lo que carga después;
//   4) en las que ya lo resuelven, también abre la dirección que termina en index.html, con red y sin ella.
// Study va aparte (study-offline.test.cjs): sus medios no se bajan en GitHub.
// Correr: node --test pruebas/sw-sin-internet.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { createHash } = require("node:crypto");
const RAIZ = path.resolve(__dirname, "..");
const ORIGEN = "https://residentassist.app";
const TIPOS = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".png": "image/png", ".webp": "image/webp" };
const APPS = fs.readdirSync(path.join(RAIZ, "apps")).filter((a) => a !== "study" && fs.existsSync(path.join(RAIZ, "apps", a, "sw.js"))).sort();
const LUGARES = [{ id: "hub", carpeta: "/" }, ...APPS.map((id) => ({ id, carpeta: `/apps/${id}/` }))];
// Con la app ya guardada, su dirección terminada en index.html no abre: su sw.js todavía cae en "./index.html" (en Cloudflare, redirigido).
// Nadie enlaza ahí ni la usa un ícono instalado. Al subir de versión una de estas apps se corrige y se quita de la lista.
const PENDIENTES_INDEX = new Set(["cx", "derma", "enarm", "gyo", "mg", "mi", "mir", "oftalmo", "orl", "pedi", "radio", "uci", "usmle"]);

class Resp {
  constructor(cuerpo = "", o = {}) {
    this.cuerpo = Buffer.isBuffer(cuerpo) ? cuerpo : Buffer.from(cuerpo instanceof ArrayBuffer ? new Uint8Array(cuerpo) : String(cuerpo));
    this.status = o.status === undefined ? 200 : o.status; this.statusText = o.statusText || ""; this.type = o.type || "default"; this.redirected = !!o.redirected; this.url = o.url || "";
    const h = o.headers || {}, pares = typeof h.pares === "object" ? h.pares : Object.fromEntries(Object.entries(h).map(([k, v]) => [k.toLowerCase(), v]));
    this.headers = { pares, get: (k) => (pares[k.toLowerCase()] === undefined ? null : pares[k.toLowerCase()]) };
  }
  get ok() { return this.status >= 200 && this.status < 300; }
  clone() { return new Resp(this.cuerpo, { ...this, headers: this.headers }); }
  async arrayBuffer() { return this.cuerpo.buffer.slice(this.cuerpo.byteOffset, this.cuerpo.byteOffset + this.cuerpo.byteLength); }
  async text() { return this.cuerpo.toString("utf8"); }
  static error() { return new Resp("", { status: 0, type: "error" }); }
}

/** Un navegador mínimo con el sw.js de esa carpeta; `red.hay = false` corta internet, `red.publicado` marca lo que sirve el servidor y
 *  `red.falla` (expresión) es lo que contesta con error 503. */
function navegador(carpeta) {
  const BASE = ORIGEN + carpeta, red = { hay: true, publicado: "" }, oyentes = {}, cachés = new Map();
  const abs = (r) => new URL(typeof r === "string" ? r : r.url, BASE).href;
  const sinQuery = (u) => u.split("#")[0].split("?")[0];
  const servidor = async (r) => { // como Cloudflare: /x/index.html → /x/
    if (!red.hay) throw new TypeError("Failed to fetch");
    const u = new URL(abs(r)); let p = decodeURIComponent(u.pathname), redirected = false;
    if (red.falla && red.falla.test(p)) return new Resp("error", { status: 503, type: "basic", headers: { "Content-Type": "text/html" } });
    if (p.endsWith("/index.html")) { if (r && r.mode === "navigate") return new Resp("", { status: 0, type: "opaqueredirect" }); p = p.slice(0, -10); redirected = true; }
    const f = path.join(RAIZ, p.endsWith("/") ? p + "index.html" : p);
    if (!fs.existsSync(f) || !fs.statSync(f).isFile()) return new Resp("404", { status: 404, type: "basic", headers: { "Content-Type": "text/html" } });
    return new Resp(red.publicado ? fs.readFileSync(f, "utf8") + "\n/* " + red.publicado + " */" : fs.readFileSync(f), { type: "basic", redirected, url: ORIGEN + p, headers: { "Content-Type": TIPOS[path.extname(f)] || "application/octet-stream" } });
  };
  const caché = () => {
    const m = new Map();
    const c = {
      m,
      match: async (r, o) => { const u = abs(r).split("#")[0]; if (m.has(u)) return m.get(u).clone(); if (o && o.ignoreSearch) for (const [k, v] of m) if (sinQuery(k) === sinQuery(u)) return v.clone(); return undefined; },
      put: async (r, v) => { m.set(abs(r).split("#")[0], v.clone()); },
      addAll: async (rs) => { const todas = await Promise.all(rs.map(async (r) => { const v = await servidor(r); if (!v.ok) throw new TypeError("addAll: " + abs(r) + " → " + v.status); return [r, v]; })); for (const [r, v] of todas) await c.put(r, v); },
      add: async (r) => c.addAll([r]), delete: async (r) => m.delete(abs(r)), keys: async () => [...m.keys()].map((url) => ({ url }))
    };
    return c;
  };
  const caches = {
    open: async (n) => { if (!cachés.has(n)) cachés.set(n, caché()); return cachés.get(n); }, keys: async () => [...cachés.keys()], has: async (n) => cachés.has(n), delete: async (n) => cachés.delete(n),
    match: async (r, o) => { for (const c of cachés.values()) { const v = await c.match(r, o); if (v) return v; } return undefined; }
  };
  const self = { addEventListener: (t, fn) => { oyentes[t] = fn; }, skipWaiting() { }, clients: { claim: async () => { } }, location: new URL(BASE + "sw.js"), registration: { scope: BASE } };
  const ctx = { self, caches, fetch: servidor, Response: Resp, Request: class { constructor(u, o) { Object.assign(this, { method: "GET", mode: "no-cors" }, o); this.url = abs(u); } }, URL, AbortController, setTimeout, clearTimeout, Promise, console, location: self.location, clients: self.clients };
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(RAIZ, carpeta, "sw.js"), "utf8"), ctx);
  const ciclo = async (t) => { const espera = []; if (oyentes[t]) oyentes[t]({ waitUntil: (p) => espera.push(p) }); await Promise.all(espera); };
  /** Lo que recibe la página: null si el sw.js no contesta y no hay red. */
  const pedir = async (u, mode = "no-cors") => {
    const espera = [], request = { url: abs(u), method: "GET", mode, headers: { get: () => null } }; let r;
    oyentes.fetch({ request, respondWith: (p) => { r = p; }, waitUntil: (p) => espera.push(p) });
    const v = await (r || servidor(request).catch(() => null)); await Promise.allSettled(espera);
    return v;
  };
  /** Abrir una dirección como el navegador: sigue la redirección del servidor y rechaza una página redirigida que venga de la caché. */
  const abrir = async (u) => {
    const v = await pedir(u, "navigate");
    if (v && v.type === "opaqueredirect") return abrir(abs(u).replace(/index\.html.*$/, ""));
    return v && v.status === 200 && !v.redirected && /<html/i.test(await v.text()) ? "abre" : !v ? "sin respuesta" : v.redirected ? "página redirigida" : "estado " + v.status;
  };
  return { instalar: () => ciclo("install"), activar: () => ciclo("activate"), pedir, abrir, red };
}

/** Archivos propios que la página pide: al abrir (etiquetas) y después (nombres de .js, .css y .json escritos en su código). */
function archivosDe(carpeta) {
  const html = fs.readFileSync(path.join(RAIZ, carpeta, "index.html"), "utf8"), alAbrir = new Set(), despues = new Set();
  for (const [, u] of html.matchAll(/<(?:script|link)\b[^>]*?\s(?:src|href)="([^"#]+)"/g)) if (!/^(?:https?:|data:|\/\/)/.test(u) && path.extname(u.split("?")[0])) alAbrir.add(u);
  for (const [, , u] of html.matchAll(/(["'`])(\.{1,2}\/(?:[\w.-]+\/)*[\w.-]+\.(?:js|css|json)(?:\?v=[\w.]+)?)\1/g)) if (!alAbrir.has(u) && !/(?:^|\/)sw\.js$/.test(u)) despues.add(u);
  return { alAbrir: [...alAbrir], despues: [...despues] };
}

for (const { id, carpeta } of LUGARES) {
  test(`${id}: se instala como lo sirve Cloudflare y abre completa sin internet`, async () => {
    const n = navegador(carpeta);
    await n.instalar(); await n.activar();
    n.red.hay = false;
    assert.equal(await n.abrir("./"), "abre", "la carpeta");
    assert.equal(await n.abrir("./?x=1#algo"), "abre", "con parámetros");
    const { alAbrir, despues } = archivosDe(carpeta), faltan = [];
    assert.ok(alAbrir.length >= 3, alAbrir.join());
    for (const u of [...alAbrir, ...despues]) { const v = await n.pedir(u); if (!v || v.status !== 200) faltan.push(u); }
    assert.deepEqual(faltan, [], "la página los pide y sin internet no están");
  });
}

test("la dirección que termina en index.html abre, con internet y sin él", async () => {
  const mal = [];
  for (const { id, carpeta } of LUGARES) {
    const n = navegador(carpeta); await n.instalar(); await n.activar();
    const con = await n.abrir("./index.html"); n.red.hay = false; const sin = await n.abrir("./index.html"), bien = con === "abre" && sin === "abre";
    if (bien === PENDIENTES_INDEX.has(id)) mal.push(`${id}: ${bien ? "ya abre, quítala de PENDIENTES_INDEX" : `con red «${con}», sin red «${sin}»`}`);
  }
  assert.deepEqual(mal, []);
});

test("Hub: sin internet se ven los íconos de todas las apps que pinta", async () => {
  const n = navegador("/"); await n.instalar(); await n.activar(); n.red.hay = false;
  const íconos = [...new Set([...fs.readFileSync(path.join(RAIZ, "index.html"), "utf8").matchAll(/["'](\.\/(?:apps\/[a-z]+\/icon|img\/[a-z]+)\.svg)["']/g)].map((m) => m[1]))], faltan = [];
  assert.ok(íconos.length >= 21, íconos.join());
  for (const u of íconos) { const v = await n.pedir(u); if (!v || v.status !== 200) faltan.push(u); }
  assert.deepEqual(faltan, []);
});

test("Recetario: la página, el catálogo, las plantillas y las pruebas son siempre de la misma versión", async () => {
  const lee = (f) => fs.readFileSync(path.join(RAIZ, "apps/receta", f), "utf8"), html = lee("index.html"), sw = lee("sw.js");
  const v = html.match(/<h1>Recetario <span class="spec-pill">v([\d.]+)<\/span>/)[1];
  assert.match(sw, new RegExp(`const CACHE_NAME = "receta-assist-v${v.replace(".", "\\.")}";`));
  assert.match(sw, new RegExp(`const V = "\\?v=${v.replace(".", "\\.")}";`));
  for (const f of ["catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"]) assert.deepEqual([...new Set([...html.matchAll(new RegExp(`"\\./${f.replace(".", "\\.")}([^"]*)"`, "g"))].map((m) => m[1]))], [`?v=${v}`], f); // se nombra dos veces: al adelantarlo (preload) y al pedirlo
  // Ya instalada, se publica otra versión: ¿de cuál publicación es lo que recibe cada página?
  const n = navegador("/apps/receta/"), de = async (u) => { const r = await n.pedir(u); return r.status !== 200 ? "estado " + r.status : /NUEVA/.test(await r.text()) ? "nueva" : "instalada"; };
  await n.instalar(); await n.activar(); n.red.publicado = "NUEVA";
  assert.equal(await de("./catalogo.js?v=99.0"), "nueva", "la página nueva trae SU catálogo, no el que estaba guardado");
  assert.equal(await de(`./catalogo.js?v=${v}`), "instalada", "la página que ya estaba abierta sigue con el suyo");
  assert.equal(await de(`./catalogo.js?v=${v}`), "instalada", "y no se le cambia por detrás");
  n.red.falla = /catalogo|plantillas/;
  assert.equal(await de("./catalogo.js?v=99.0"), "instalada", "si el servidor contesta con error, el catálogo guardado antes que ninguno");
  n.red.falla = null;
  assert.equal(await de("../../core/ra-core-1.1.js"), "instalada"); assert.equal(await de("../../core/ra-core-1.1.js"), "nueva", "lo compartido se refresca detrás, como en las demás apps");
  n.red.hay = false;
  assert.equal(await n.abrir("./"), "abre");
  assert.equal(await de(`./catalogo.js?v=${v}`), "instalada", "sin internet: el juego completo que se instaló");
  assert.equal(await de("./catalogo.js?v=99.0"), "instalada", "sin internet, más vale el catálogo guardado que ninguno");
});

test("Recetario: lo que lleva ?v= no cambia sin subir la versión", () => {
  const sw = fs.readFileSync(path.join(RAIZ, "apps/receta/sw.js"), "utf8"), v = sw.match(/const V = "\?v=([\d.]+)";/)[1];
  for (const f of ["catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"]) {
    const es = createHash("sha256").update(fs.readFileSync(path.join(RAIZ, "apps/receta", f), "utf8").replace(/\r\n/g, "\n")).digest("hex").slice(0, 12);
    assert.ok(sw.includes(`${f} ${es}`), `apps/receta/${f} cambió y la versión sigue en ${v}: los teléfonos no lo volverían a pedir. Sube la versión (CACHE_NAME, V y los ?v= de index.html) y pon su huella en sw.js: ${f} ${es}`);
  }
});

test("Recetario: si las pruebas no se guardaron al instalar, se guardan la primera vez que se abren", async () => {
  const n = navegador("/apps/receta/"), v = fs.readFileSync(path.join(RAIZ, "apps/receta/sw.js"), "utf8").match(/const V = "([^"]+)";/)[1];
  n.red.falla = /selftest/; await n.instalar(); await n.activar(); n.red.falla = null;
  assert.equal((await n.pedir("./selftest.js" + v)).status, 200);
  n.red.hay = false;
  assert.equal((await n.pedir("./selftest.js" + v)).status, 200);
});
