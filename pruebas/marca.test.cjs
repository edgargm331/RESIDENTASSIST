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

/* ------------------------------------------------------------------ Marca 2.1 · una sola voz */
/** Caracteres que trae un woff2, sin librerías: descomprime y lee su tabla cmap (formatos 4 y 12). */
function letrasDe(f) {
  const b = fs.readFileSync(path.join(RAIZ, f)); assert.equal(b.toString("latin1", 0, 4), "wOF2", f);
  let p = 48; const tablas = [], n = b.readUInt16BE(12), base128 = () => { let v = 0, x; do { x = b[p++]; v = v * 128 + (x & 127); } while (x & 128); return v; };
  for (let i = 0; i < n; i++) { const fl = b[p++], id = fl & 63, ver = fl >> 6; let tag = id === 63 ? b.toString("latin1", p, (p += 4)) : id; const largo = base128(), glifos = tag === 10 || tag === 11; tablas.push([tag, (glifos ? ver === 0 : ver !== 0) ? base128() : largo]); }
  const d = require("zlib").brotliDecompressSync(b.subarray(p, p + b.readUInt32BE(20))); let o = 0; for (const [tag, l] of tablas) { if (tag === 0) break; o += l; }
  const c = d.subarray(o), sale = new Set();
  for (let i = 0; i < c.readUInt16BE(2); i++) {
    const s = c.subarray(c.readUInt32BE(4 + i * 8 + 4)), fmt = s.readUInt16BE(0);
    if (fmt === 4) { const k = s.readUInt16BE(6) / 2; for (let j = 0; j < k; j++) { const fin = s.readUInt16BE(14 + j * 2), ini = s.readUInt16BE(16 + k * 2 + j * 2); for (let u = ini; u <= fin && u < 0xffff; u++) sale.add(u); } }
    else if (fmt === 12) for (let j = 0; j < s.readUInt32BE(12); j++) for (let u = s.readUInt32BE(16 + j * 12); u <= s.readUInt32BE(20 + j * 12); u++) sale.add(u);
  }
  return sale;
}

test("Marca 2.1: la letra de la app trae los símbolos clínicos (≥ sale más de mil veces y antes lo pintaba otra letra)", () => {
  const texto = letrasDe("fonts/commissioner.woff2"), titulo = letrasDe("fonts/crimson-pro.woff2"), falta = (s, x) => [...x].filter((c) => !s.has(c.codePointAt(0))).join("");
  assert.equal(falta(texto, "≥≤≈≠±×÷−→←↑↓↔₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁺⁻αβγΔµμ½°✓✗áéíóúüñ¿¡«»–—…"), ""); assert.equal(falta(titulo, "≥≤±×₂₃₄⁺⁻Δ½°✓áéíóúüñ¿¡«»–—"), "");
  for (const f of ["commissioner", "crimson-pro"]) assert.ok(fs.statSync(path.join(RAIZ, "fonts", f + ".woff2")).size < 60 * 1024, f + " debe seguir ligera");
});

test("Marca 2.1: ni letra de máquina ni mayúsculas forzadas en la capa común, y Ritmo hereda la letra en sus botones", () => {
  const ds = lee("core/ra-ds-1.0.css"); assert.match(ds, /body:not\(\.ra-ritmo\) \{ --mono: var\(--font\); \}/); assert.match(ds, /\.mini-label[\s\S]{0,700}text-transform: none;/);
  const r = lee("apps/ritmo/styles.css"); assert.match(r, /button, input, select, textarea \{ font-family: inherit; \}/); assert.ok(!/monospace/.test(r));
});

test("Marca 2.1: textos bien escritos en las pantallas (sin «,seguras» pegado ni rótulos técnicos)", () => {
  for (const id of APPS) {
    const h = lee("apps/" + id + "/index.html");
    assert.ok(!/[,;]<br ?\/?><span class="gold-text">/.test(h), id + ": falta un espacio antes del salto (en el teléfono el salto no se ve)");
    assert.ok(!/>(?:CANDADOS JS|OFFLINE|ACCIÓN RÁPIDA|PROTOCOLO)</.test(h), id);
  }
});
