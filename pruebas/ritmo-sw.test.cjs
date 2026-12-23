// Ritmo son varios archivos: esta prueba vigila que nunca se mezclen versiones ni falte uno sin internet.
// 1) index.html, sw.js y RITMO_CFG dicen la misma versión, y la instalación baja todo lo que la página pide.
// 2) El service worker, con caché y red simuladas: no guarda páginas sueltas, no cambia lo propio dentro de una caché y, sin red,
//    abre el juego completo que instaló.
// Correr: node --test pruebas/ritmo-sw.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const APP = path.resolve(__dirname, "..", "apps", "ritmo");
const lee = (f) => fs.readFileSync(path.join(APP, f), "utf8");
const BASE = "https://residentassist.app/apps/ritmo/";

function cargarSw({ red, enCache = {} }) {
  const oyentes = {}, guardado = new Map(Object.entries(enCache).map(([k, v]) => [new URL(k, BASE).href, v])), pedidos = [];
  const url = (r) => new URL(typeof r === "string" ? r : r.url, BASE).href;
  const cache = {
    match: async (r) => guardado.get(url(r)),
    put: async (r, v) => { guardado.set(url(r), v); },
    addAll: async (rs) => { for (const r of rs) guardado.set(url(r), await red(url(r))); }
  };
  const ctx = {
    self: { addEventListener: (t, fn) => { oyentes[t] = fn; }, skipWaiting() {}, clients: { claim() {} } },
    caches: { open: async () => cache, keys: async () => [], delete: async () => true },
    location: new URL(BASE), URL, AbortController, setTimeout, clearTimeout, Promise, console,
    Request: class { constructor(u, o) { this.url = new URL(u, BASE).href; Object.assign(this, o); } },
    Response: { error: () => ({ error: true }) },
    fetch: async (r) => { pedidos.push(url(r)); return red(url(r)); },
    clients: {}
  };
  vm.createContext(ctx);
  vm.runInContext(lee("sw.js"), ctx);
  const pedir = async (u, mode) => {
    const espera = [];
    let res;
    oyentes.fetch({ request: { url: new URL(u, BASE).href, method: "GET", mode: mode || "no-cors" }, respondWith: (p) => { res = p; }, waitUntil: (p) => espera.push(p) });
    const r = await res;
    await Promise.all(espera);
    return r;
  };
  const instalar = async () => { let p; oyentes.install({ waitUntil: (x) => { p = x; } }); await p; };
  return { pedir, instalar, guardado, pedidos };
}
const resp = (cuerpo) => ({ ok: true, type: "basic", cuerpo, clone() { return this; } });

test("la versión es una sola y la instalación baja todo lo que pide la página", () => {
  const v = lee("app.js").match(/RITMO_CFG = \{ version: '([\d.]+)', cacheName: 'ritmo-v([\d.]+)' \}/);
  assert.equal(v[1], v[2]);
  const sw = lee("sw.js"), html = lee("index.html");
  assert.match(sw, new RegExp(`const CACHE = 'ritmo-v${v[1].replace(".", "\\.")}';`));
  assert.match(sw, new RegExp(`const V = '\\?v=${v[1].replace(".", "\\.")}';`));
  const lista = vm.runInNewContext(`const V='?v=${v[1]}';` + sw.match(/const ASSETS = \[[^\]]*\];/)[0] + "ASSETS");
  const pide = [...html.matchAll(/<(?:script|link)[^>]+(?:src|href)="([^"#]+)"/g)].map((m) => m[1]);
  assert.ok(pide.length >= 9, pide.join());
  for (const a of pide) assert.ok(lista.includes(a), `falta en sw.js: ${a}`);
  for (const a of pide.filter((x) => /^[\w-]+\.(?:js|css)(?:\?|$)/.test(x))) assert.ok(a.endsWith(`?v=${v[1]}`), `sin versión: ${a}`);
  assert.ok(lista.includes(`selftest.js?v=${v[1]}`));
  for (const a of lista) assert.ok(fs.existsSync(path.join(APP, a.split("?")[0])), `no existe: ${a}`);
});

test("lo propio sale de la caché sin refrescarse; lo compartido se refresca detrás", async () => {
  const sw = cargarSw({ red: async (u) => resp("red " + u) });
  await sw.instalar();
  const antes = sw.guardado.get(BASE + "app.js?v=2.0");
  sw.pedidos.length = 0;
  assert.equal(await sw.pedir("app.js?v=2.0"), antes);
  assert.deepEqual(sw.pedidos, [], "ni siquiera pregunta: el servidor ya podría traer la versión siguiente");
  await sw.pedir("../../core/ra-ritmo-1.0.js?v=1.0.1");
  assert.equal(sw.pedidos.length, 1);
});

test("una versión nueva a medio bajar no rompe Ritmo sin internet", async () => {
  let hayRed = true;
  const sw = cargarSw({ red: async (u) => { if (!hayRed) throw new Error("sin red"); return resp("v2.0 " + u); } });
  await sw.instalar();
  const nueva = await sw.pedir("./", "navigate"); // llega la página nueva y se corta la red
  assert.ok(nueva.cuerpo);
  await sw.pedir("app.js?v=9.9");
  assert.ok(!sw.guardado.has(BASE + "app.js?v=9.9"), "no guarda piezas de otra versión");
  hayRed = false;
  assert.equal(await sw.pedir("./#guardias", "navigate"), sw.guardado.get(BASE));
  assert.ok(await sw.pedir("vistas.js?v=2.0"));
});
