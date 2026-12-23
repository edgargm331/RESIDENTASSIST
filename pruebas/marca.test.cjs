/* Marca 2.0 (docs/MARCA.md): que los logos, íconos y colores sigan siendo un solo sistema.  node --test pruebas/marca.test.cjs */
"use strict";
const test = require("node:test"), assert = require("node:assert/strict"), fs = require("fs"), path = require("path");
const RAIZ = path.join(__dirname, ".."), lee = (f) => fs.readFileSync(path.join(RAIZ, f), "utf8"), hay = (f) => fs.existsSync(path.join(RAIZ, f));
const FAMILIA = {
  guardia: ["mg", "gyo", "mi", "pedi", "cx", "tyo", "urg", "anest", "uci", "psiq", "geri", "orl", "oftalmo", "radio", "derma"],
  estudio: ["study", "enarm", "usmle", "mir"], consultorio: ["receta", "ritmo"],
};
const COLORES = { guardia: ["#1A1917", "#0C0C0D", "#F3EFE6", "#D6A540"], estudio: ["#FBF8F1", "#EFE8DA", "#171614", "#B8862D"], consultorio: ["#E2B658", "#CE9A34", "#171306", "#FFFCF5"] };
const APPS = Object.values(FAMILIA).flat();
const PUBLICAS = ["index.html", "inicio/index.html", "diagnostico/index.html", "acceso/index.html", "citas/index.html"];
const medida = (f) => { const b = fs.readFileSync(path.join(RAIZ, f)); assert.equal(b.toString("latin1", 1, 4), "PNG", f); return [b.readUInt32BE(16), b.readUInt32BE(20), b[25]]; };

test("cada app tiene su ícono en SVG y en PNG del tamaño correcto (iPhone 180, Android 192 y 512, y su versión maskable)", () => {
  assert.equal(APPS.length, 21); assert.equal(fs.readdirSync(path.join(RAIZ, "apps")).filter((d) => hay("apps/" + d + "/index.html")).length, 21);
  for (const d of ["", ...APPS.map((a) => "apps/" + a + "/")]) {
    assert.ok(hay(d + "icon.svg"), d);
    for (const [f, n] of [["icon-180", 180], ["icon-192", 192], ["icon-512", 512], ["icon-maskable-192", 192], ["icon-maskable-512", 512]]) assert.deepEqual(medida(d + f + ".png").slice(0, 2), [n, n], d + f);
    // iPhone y Android recortan ellos: sin transparencia (tipo de color 2 = RGB) o quedan esquinas negras
    for (const f of ["icon-180", "icon-maskable-512"]) assert.equal(medida(d + f + ".png")[2], 2, d + f + " no debe llevar transparencia");
  }
  assert.ok(hay("favicon.ico"));
});

test("el color del ícono dice para qué es la app: tinta = guardia, papel = estudio, oro = consultorio; dos trazos y un solo acento", () => {
  for (const [fam, ids] of Object.entries(FAMILIA)) for (const id of ids) {
    const s = lee("apps/" + id + "/icon.svg");
    assert.deepEqual([...s.matchAll(/#[0-9A-Fa-f]{6}/g)].map((m) => m[0]), COLORES[fam], id);
    assert.equal((s.match(/<path /g) || []).length, 2, id); assert.match(s, /rx="112"/, id);
  }
  assert.equal(lee("img/tyo.svg"), lee("apps/tyo/icon.svg"));
});

test("cada página pide el PNG para el iPhone y cada manifest lista archivos que existen", () => {
  for (const id of APPS) {
    assert.match(lee("apps/" + id + "/index.html"), /<link rel="apple-touch-icon" sizes="180x180" href="(?:\.\/)?icon-180\.png"/, id);
    const m = JSON.parse(lee("apps/" + id + "/manifest.json"));
    assert.equal(m.icons.length, 5, id); assert.ok(m.icons.every((i) => hay("apps/" + id + "/" + i.src.replace("./", ""))), id);
    assert.equal(m.icons.filter((i) => i.purpose === "maskable").length, 2, id);
  }
  for (const f of PUBLICAS) assert.match(lee(f), /<link rel="apple-touch-icon" sizes="180x180" href="\.{1,2}\/icon-180\.png"/, f);
  const hub = JSON.parse(lee("manifest.json")); assert.ok(hub.icons.length === 5 && hub.icons.every((i) => hay(i.src.replace("./", ""))));
});

test("el ícono del encabezado de cada app es el mismo que el de la pantalla de inicio", () => {
  for (const id of APPS) {
    const h = lee("apps/" + id + "/index.html"), d = [...lee("apps/" + id + "/icon.svg").matchAll(/ d="([^"]+)"/g)].map((m) => m[1]);
    if (["receta", "ritmo"].includes(id)) continue; // su encabezado lleva el botón de regreso, sin ficha
    if (["anest", "psiq"].includes(id)) { assert.match(h, /<img[^>]*src="\.\/icon\.svg"[^>]*class="brand-mark"|<img class="brand-mark" src="\.\/icon\.svg"/, id); continue; }
    for (const x of d) assert.ok(h.includes(' d="' + x + '"'), id);
  }
});

test("el símbolo es idéntico en las cinco páginas públicas, la 404 y los logotipos", () => {
  const ref = [...lee("img/marca/simbolo-oscuro.svg").matchAll(/ d="([^"]+)"/g)].map((m) => m[1]); assert.equal(ref.length, 2);
  for (const f of [...PUBLICAS, "404.html", "img/marca/simbolo-claro.svg", "img/marca/simbolo-negro.svg", "img/marca/simbolo-blanco.svg"]) for (const x of ref) assert.ok(lee(f).includes(x), f);
  for (const v of ["oscuro", "claro", "blanco", "negro"]) for (const n of ["logo-", "logo-apilado-", "simbolo-"]) assert.ok(hay("img/marca/" + n + v + ".svg"), n + v);
});

test("sin rastros de la marca anterior: vara vieja, morado de Ritmo, halos y la tercera tipografía en las páginas públicas", () => {
  for (const id of APPS) { const s = lee("apps/" + id + "/icon.svg") + lee("apps/" + id + "/manifest.json"); assert.ok(!/#27231c|#7C6FF0|#F6F5FB|#4fd4e4/i.test(s), id); }
  assert.ok(!/ragl|raau|racr/.test(lee("icon.svg")));
  for (const f of PUBLICAS.slice(1)) assert.ok(!/SF Mono|SFMono|radial-gradient/.test(lee(f)), f);
  const ds = lee("core/ra-ds-1.0.css"); assert.match(ds, /Marca 2\.0/); assert.match(ds, /body,\s*body\.dark \{\s*--gold: #d6a540;\s*--gold-2: #d6a540;/);
});

test("los planes se leen en buen español (con acentos)", () => {
  const RAPlans = require(path.join(RAIZ, "core/ra-plans-1.0.js"));
  const txt = JSON.stringify([RAPlans.listPlans(), RAPlans.getCapabilities("free")]);
  assert.ok(!/\b(modulos|clinic[oa]s?|sincronizacion|conexion|exportacion|importacion|busqueda|telefono|publica|bitacora|preparacion|activacion|solo tu puedes)\b/i.test(txt), txt.match(/\b(modulos|clinic[oa]s?|sincronizacion|conexion|exportacion|importacion|busqueda|telefono|publica|bitacora|preparacion|activacion|solo tu puedes)\b/i));
});

test("vistas previas al compartir de 1200×630 y ligeras", () => {
  for (const f of ["img/og-residentassist.png", "img/og-las-5.png"]) { assert.deepEqual(medida(f).slice(0, 2), [1200, 630], f); assert.ok(fs.statSync(path.join(RAIZ, f)).size < 300 * 1024, f); }
  assert.match(lee("diagnostico/index.html"), /og-las-5\.png/); assert.match(lee("inicio/index.html"), /og-residentassist\.png/);
});
