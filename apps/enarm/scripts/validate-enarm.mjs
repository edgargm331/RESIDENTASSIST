#!/usr/bin/env node
/**
 * ENARM Assist — Validador del esquema enarm-schema v1.1 y del Service Worker
 * Uso:
 *   node apps/enarm/scripts/validate-enarm.mjs [carpeta-data] [--check-sw] [--strict]
 * Node 18+, cero dependencias. Usa las mismas reglas que la app (enarm-schema-1.1.js).
 * --strict convierte los avisos (sesgo de respuesta correcta, banco en borrador) en errores.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const APP = path.resolve(__dirname, "..");
const require = createRequire(import.meta.url);
const S = require(path.join(APP, "enarm-schema-1.1.js"));

const args = process.argv.slice(2);
const strict = args.includes("--strict");
const checkSw = args.includes("--check-sw");
const dataDir = path.resolve(args.find((a) => !a.startsWith("--")) || path.join(APP, "data"));

const errors = [];
const warnings = [];
const leer = (f) => {
  try { return JSON.parse(fs.readFileSync(f, "utf8")); }
  catch (e) { errors.push(`${path.basename(f)}: JSON inválido (${e.message})`); return null; }
};

const ixPath = path.join(dataDir, "manifest-index.json");
const ix = leer(ixPath);
const bancos = [];
const perlasFiles = [];
let nCasos = 0, nReactivos = 0, nPerlas = 0, nEn = 0;
if (ix) {
  S.validarIndice(ix).forEach((e) => errors.push(`manifest-index.json: ${e}`));
  for (const b of ix.bancos || []) {
    const f = path.join(dataDir, b.archivo);
    if (!fs.existsSync(f)) { errors.push(`${b.archivo}: no existe`); continue; }
    const j = leer(f);
    if (!j) continue;
    const errs = b.tipo === "perlas" ? S.validarPerlas(j) : S.validarBanco(j);
    errs.forEach((e) => errors.push(`${b.archivo}: ${e}`));
    if (j.estado === "borrador") warnings.push(`${b.archivo}: en borrador (pendiente de aprobación del autor)`);
    if (b.tipo === "casos") {
      bancos.push(j);
      for (const c of j.casos_seriados || []) { nCasos++; nReactivos += (c.reactivos || []).length; if (c.idioma === "en") nEn += (c.reactivos || []).length; }
    } else {
      perlasFiles.push(j);
      nPerlas += (j.perlas || []).length;
    }
  }
  // Archivos JSON en la carpeta que no están en el índice
  const enIndice = new Set((ix.bancos || []).map((b) => b.archivo));
  for (const f of fs.readdirSync(dataDir)) if (f.endsWith(".json") && f !== "manifest-index.json" && !enIndice.has(f)) warnings.push(`${f}: no está en manifest-index.json (la app no lo carga)`);
}
S.validarConjunto(bancos).forEach((e) => errors.push(e));
if (typeof S.validarConjuntoPerlas === "function") S.validarConjuntoPerlas(perlasFiles).forEach((e) => errors.push(e));
const sg = S.sesgoCorrectas(bancos);
if (sg.sesgo) warnings.push(`Sesgo de respuesta correcta A/B/C/D = ${sg.conteo.join("/")}`);

if (checkSw) {
  const sw = fs.readFileSync(path.join(APP, "sw.js"), "utf8");
  const cache = (sw.match(/CACHE_NAME\s*=\s*"([^"]+)"/) || [])[1];
  if (!/^enarm-v\d+\.\d+/.test(cache || "")) errors.push(`sw.js: CACHE_NAME debe empezar con enarm-v (es ${cache})`);
  if (!/startsWith\("enarm-"\)/.test(sw)) errors.push("sw.js: la limpieza debe borrar solo cachés enarm-");
  const precache = [...sw.matchAll(/"\.\/data\/([a-z0-9-]+\.json)"/g)].map((m) => m[1]);
  const esperados = ["manifest-index.json", ...((ix && ix.bancos) || []).map((b) => b.archivo)];
  for (const f of esperados) if (!precache.includes(f)) errors.push(`sw.js: falta precachear ./data/${f}`);
  for (const a of ["./index.html", "./manifest.json", "./icon.svg", "./enarm-schema-1.1.js", "../../core/ra-core-1.1.js"]) if (!sw.includes(`"${a}"`)) errors.push(`sw.js: falta precachear ${a}`);
  const html = fs.readFileSync(path.join(APP, "index.html"), "utf8");
  const ver = (html.match(/cacheName:\s*"([^"]+)"/) || [])[1];
  if (ver !== cache) errors.push(`index.html cacheName (${ver}) no coincide con sw.js (${cache})`);
  if (/\b(alert|confirm|prompt)\s*\(/.test(html.replace(/\/\*[\s\S]*?\*\//g, ""))) errors.push("index.html usa alert/confirm/prompt nativos");
}

const dif = S.distribucionDificultad(bancos);
console.log(`ENARM Assist · esquema ${S.VERSION}`);
console.log(`Casos: ${nCasos} · reactivos: ${nReactivos} (inglés: ${nEn}) · dificultad F/M/D: ${dif.facil}/${dif.media}/${dif.dificil} · perlas: ${nPerlas} · correctas A/B/C/D: ${sg.conteo.join("/")}`);
warnings.forEach((w) => console.log("AVISO  " + w));
errors.forEach((e) => console.log("ERROR  " + e));
const fallas = errors.length + (strict ? warnings.length : 0);
console.log(fallas ? `✗ ${errors.length} errores, ${warnings.length} avisos` : `✓ Esquema válido (${warnings.length} avisos)`);
process.exit(fallas ? 1 : 0);
