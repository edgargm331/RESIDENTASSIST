#!/usr/bin/env node
// Revisión de librerías de terceros incluidas en el repo (declaradas en herramientas/dependencias.json).
//   node herramientas/auditar_dependencias.mjs             -> sin red: copias presentes, idénticas y con la versión declarada
//   node herramientas/auditar_dependencias.mjs --en-linea  -> además: última versión publicada (npm) y avisos de
//                                                              seguridad que afectan la versión incluida (GitHub Advisory Database)
// Sale con código 1 si una copia no coincide o si hay un aviso de seguridad vigente para la versión incluida.
// En GitHub Actions usa GITHUB_TOKEN (opcional) para no topar con el límite de consultas.
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const inventario = JSON.parse(readFileSync(path.join(ROOT, "herramientas", "dependencias.json"), "utf8"));
const enLinea = process.argv.includes("--en-linea");
const problemas = [];
const avisos = [];

for (const lib of inventario.librerias) {
  for (const rel of lib.archivos) {
    let buf;
    try {
      buf = readFileSync(path.join(ROOT, rel));
    } catch {
      problemas.push(`${lib.nombre}: falta ${rel}`);
      continue;
    }
    // Se compara el archivo tal como se publica (LF); en Windows la copia de trabajo puede traer CRLF.
    const publicado = Buffer.from(buf.toString("latin1").replace(/\r\n/g, "\n"), "latin1");
    const sha = createHash("sha256").update(publicado).digest("hex");
    if (sha !== lib.sha256) problemas.push(`${lib.nombre}: ${rel} no coincide con la copia declarada (sha256 ${sha.slice(0, 12)}…)`);
    const cabecera = buf.subarray(0, 4096).toString("utf8");
    if (!cabecera.includes(`Version ${lib.version}`) && !buf.toString("utf8").includes(`version="${lib.version}"`)) {
      problemas.push(`${lib.nombre}: ${rel} no declara la versión ${lib.version}`);
    }
  }
}

async function getJson(url, headers = {}) {
  const res = await fetch(url, { headers: { "User-Agent": "residentassist-auditoria", ...headers } });
  if (!res.ok) throw new Error(`${url} respondió HTTP ${res.status}`);
  return res.json();
}

if (enLinea) {
  const token = process.env.GITHUB_TOKEN || process.env.GH_TOKEN || "";
  for (const lib of inventario.librerias.filter((l) => l.ecosistema === "npm")) {
    try {
      const ultima = await getJson(`https://registry.npmjs.org/${encodeURIComponent(lib.nombre)}/latest`);
      if (ultima.version && ultima.version !== lib.version) {
        avisos.push(`${lib.nombre}: hay versión nueva ${ultima.version} (incluida: ${lib.version}). Revisar notas de cambios antes de actualizar.`);
      }
    } catch (e) {
      avisos.push(`${lib.nombre}: no se pudo consultar npm (${e.message}).`);
    }
    try {
      const q = new URLSearchParams({ ecosystem: "npm", affects: `${lib.nombre}@${lib.version}`, per_page: "100" });
      const lista = await getJson(`https://api.github.com/advisories?${q}`, {
        Accept: "application/vnd.github+json",
        ...(token ? { Authorization: `Bearer ${token}` } : {})
      });
      for (const a of lista.filter((x) => !x.withdrawn_at)) {
        problemas.push(`${lib.nombre}@${lib.version}: aviso ${a.ghsa_id}${a.cve_id ? ` (${a.cve_id})` : ""} gravedad ${a.severity}: ${a.summary}`);
      }
    } catch (e) {
      problemas.push(`${lib.nombre}: no se pudo consultar la base de avisos de GitHub (${e.message}).`);
    }
  }
}

for (const lib of inventario.librerias) {
  console.log(`• ${lib.nombre} ${lib.version} (${lib.licencia}) en ${lib.archivos.length} archivo(s)`);
}
for (const f of inventario.fuentes || []) console.log(`• Fuente ${f.nombre} (${f.licencia})`);
for (const a of avisos) console.log(`AVISO  ${a}`);
if (problemas.length) {
  for (const p of problemas) console.error(`FALLA  ${p}`);
  process.exit(1);
}
console.log(enLinea ? "✓ Sin avisos de seguridad para las versiones incluidas." : "✓ Copias presentes, idénticas y declaradas (sin red).");
