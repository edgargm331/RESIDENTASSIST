#!/usr/bin/env node
// Límites de publicación de residentassist.app (Cloudflare sirve el sitio directo desde este repo):
//   máx. 25 MiB por archivo y 20,000 archivos por despliegue en el plan gratuito.
// Un archivo más grande hace que la publicación falle y main deja de llegar a residentassist.app.
//   node herramientas/limites_publicacion.cjs                  -> archivos del repo + nuevos sin ignorar (aviso temprano)
//   node herramientas/limites_publicacion.cjs --arbol t.json   -> árbol de la API de GitHub (CI, sin bajar los videos)
"use strict";
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");

const MAX_BYTES = 25 * 1024 * 1024;
const MAX_FILES = 20000;
const AVISO = 0.8;

function revisar(lista) {
  const grandes = lista.filter((f) => f.bytes > MAX_BYTES).sort((a, b) => b.bytes - a.bytes);
  const cerca = lista.filter((f) => f.bytes > MAX_BYTES * AVISO && f.bytes <= MAX_BYTES).sort((a, b) => b.bytes - a.bytes);
  const mayor = lista.reduce((m, f) => (f.bytes > m.bytes ? f : m), { ruta: "", bytes: 0 });
  return {
    archivos: lista.length,
    mayor,
    grandes,
    cerca,
    demasiados: lista.length > MAX_FILES,
    cercaDelTopeDeArchivos: lista.length > MAX_FILES * AVISO
  };
}

function listaLocal(root) {
  const rutas = execFileSync("git", ["ls-files", "-z", "-co", "--exclude-standard"], { cwd: root, maxBuffer: 64 * 1024 * 1024 })
    .toString("utf8").split("\0").filter(Boolean);
  const vistos = new Set();
  const out = [];
  for (const ruta of rutas) {
    if (vistos.has(ruta)) continue;
    vistos.add(ruta);
    try {
      const st = fs.statSync(path.join(root, ruta));
      if (st.isFile()) out.push({ ruta, bytes: st.size });
    } catch (_) {
      // Borrado en la copia de trabajo o fuera del checkout parcial de CI: lo revisa el modo --arbol.
    }
  }
  return out;
}

function listaDeArbol(json) {
  if (!json || !Array.isArray(json.tree)) throw new Error("Árbol de GitHub inválido.");
  if (json.truncated) throw new Error("El árbol de GitHub vino truncado; hay que revisar a mano.");
  return json.tree.filter((e) => e.type === "blob").map((e) => ({ ruta: e.path, bytes: Number(e.size) || 0 }));
}

const mib = (b) => `${(b / 1024 / 1024).toFixed(1)} MiB`;

function reporte(r) {
  const lineas = [`Archivos: ${r.archivos.toLocaleString("es-MX")} de ${MAX_FILES.toLocaleString("es-MX")} · mayor: ${mib(r.mayor.bytes)} (${r.mayor.ruta}) de ${mib(MAX_BYTES)}`];
  for (const f of r.cerca) lineas.push(`AVISO  cerca del tope: ${mib(f.bytes)}  ${f.ruta}`);
  if (r.cercaDelTopeDeArchivos && !r.demasiados) lineas.push("AVISO  más del 80 % del tope de archivos.");
  for (const f of r.grandes) lineas.push(`FALLA  pasa de ${mib(MAX_BYTES)}: ${mib(f.bytes)}  ${f.ruta}`);
  if (r.demasiados) lineas.push(`FALLA  más de ${MAX_FILES.toLocaleString("es-MX")} archivos.`);
  return lineas.join("\n");
}

module.exports = { MAX_BYTES, MAX_FILES, revisar, listaLocal, listaDeArbol, reporte };

if (require.main === module) {
  const i = process.argv.indexOf("--arbol");
  const lista = i > 0
    ? listaDeArbol(JSON.parse(fs.readFileSync(process.argv[i + 1], "utf8")))
    : listaLocal(path.resolve(__dirname, ".."));
  const r = revisar(lista);
  console.log(reporte(r));
  process.exit(r.grandes.length || r.demasiados ? 1 : 0);
}
