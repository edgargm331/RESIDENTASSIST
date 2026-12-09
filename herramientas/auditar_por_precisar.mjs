#!/usr/bin/env node
/**
 * Auditoría de solo lectura de todas las marcas "POR PRECISAR" pendientes
 * en apps clínicas (15), Recetario, Resident Study (15 módulos / 120 temas)
 * y bancos de preguntas (ENARM, USMLE, MIR).
 *
 * Salida por defecto: docs/INDICE-POR-PRECISAR.md
 * Uso:
 *   node herramientas/auditar_por_precisar.mjs [--write] [--stdout] [--out <ruta.md>] [--root <dir>]
 *
 * Node 18+, ESM puro, cero dependencias externas.
 */
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const APPS_ASISTENCIALES = [
  "mg",
  "tyo",
  "mi",
  "cx",
  "gyo",
  "pedi",
  "orl",
  "oftalmo",
  "radio",
  "derma",
  "uci",
  "psiq",
  "urg",
  "geri",
  "anest",
  "receta"
];

const STUDY_PRIORITY = ["tyo", "mi", "cx", "gyo", "pedi"];
const BANK_APPS = ["enarm", "usmle", "mir"];
const PP_RE = /POR PRECISAR/gi;

function localIsoDate() {
  const now = new Date();
  const y = String(now.getFullYear());
  const m = String(now.getMonth() + 1).padStart(2, "0");
  const d = String(now.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

function countInString(str) {
  const m = String(str || "").match(PP_RE);
  return m ? m.length : 0;
}

function countInJsonNode(node) {
  if (typeof node === "string") return countInString(node);
  if (Array.isArray(node)) {
    let total = 0;
    for (const item of node) total += countInJsonNode(item);
    return total;
  }
  if (node && typeof node === "object") {
    let total = 0;
    for (const val of Object.values(node)) total += countInJsonNode(val);
    return total;
  }
  return 0;
}

function cleanExcerpt(line) {
  const withoutTags = String(line || "")
    .replace(/<[^>]+>/g, " ")
    .replace(/[\r\n\t]+/g, " ")
    .replace(/\s{2,}/g, " ")
    .replace(/\|/g, "/")
    .replace(/`/g, "'")
    .trim();
  if (withoutTags.length <= 140) return withoutTags;
  return `${withoutTags.slice(0, 137)}...`;
}

function scanAssistApps(rootDir) {
  const results = [];
  for (const appId of APPS_ASISTENCIALES) {
    const appDir = path.join(rootDir, "apps", appId);
    if (!fs.existsSync(appDir)) continue;
    const files = fs.readdirSync(appDir, { withFileTypes: true })
      .filter((d) => {
        if (!d.isFile()) return false;
        const name = d.name;
        if (!(name.endsWith(".html") || name.endsWith(".js"))) return false;
        if (name === "sw.js" || name === "jspdf.umd.min.js" || /-schema-/.test(name)) return false;
        return true;
      })
      .map((d) => d.name)
      .sort((a, b) => a.localeCompare(b));

    let totalMarcas = 0;
    let totalLineas = 0;
    const muestras = [];
    const seenMuestras = new Set();

    for (const fname of files) {
      const fpath = path.join(appDir, fname);
      const text = fs.readFileSync(fpath, "utf8");
      const lines = text.split(/\r?\n/);
      for (let idx = 0; idx < lines.length; idx++) {
        const line = lines[idx];
        const cnt = countInString(line);
        if (cnt > 0) {
          totalMarcas += cnt;
          totalLineas++;
          const excerpt = cleanExcerpt(line);
          if (excerpt && !seenMuestras.has(excerpt) && muestras.length < 5) {
            seenMuestras.add(excerpt);
            muestras.push({
              archivo: `apps/${appId}/${fname}`,
              linea: idx + 1,
              extracto: excerpt
            });
          }
        }
      }
    }

    results.push({
      appId,
      archivos: files.map((f) => `apps/${appId}/${f}`),
      totalMarcas,
      totalLineas,
      muestras
    });
  }
  return results;
}

function scanStudyModules(rootDir) {
  const baseDir = path.join(rootDir, "apps", "study", "contenido");
  if (!fs.existsSync(baseDir)) return { modulos: [], temasEnRevision: [], totalTemas: 0, totalMarcas: 0 };

  const dirs = fs.readdirSync(baseDir, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name)
    .sort((a, b) => {
      const ia = STUDY_PRIORITY.indexOf(a);
      const ib = STUDY_PRIORITY.indexOf(b);
      if (ia >= 0 && ib >= 0) return ia - ib;
      if (ia >= 0) return -1;
      if (ib >= 0) return 1;
      return a.localeCompare(b);
    });

  const modulos = [];
  const temasEnRevision = [];
  let totalTemas = 0;
  let totalMarcas = 0;

  for (const mod of dirs) {
    const modDir = path.join(baseDir, mod);
    const temarioPath = path.join(modDir, "temario.json");
    let slugs = [];
    if (fs.existsSync(temarioPath)) {
      const temario = JSON.parse(fs.readFileSync(temarioPath, "utf8"));
      for (const u of temario.unidades || []) {
        for (const s of u.temas || []) slugs.push(s);
      }
    } else {
      slugs = fs.readdirSync(modDir)
        .filter((f) => f.endsWith(".json") && f !== "temario.json")
        .map((f) => f.replace(/\.json$/, ""))
        .sort();
    }

    let temasEnRev = 0;
    let temasConPp = 0;
    let modMarcas = 0;

    for (const slug of slugs) {
      const topicPath = path.join(modDir, `${slug}.json`);
      if (!fs.existsSync(topicPath)) continue;
      const t = JSON.parse(fs.readFileSync(topicPath, "utf8"));
      const cnt = countInJsonNode(t);
      totalTemas++;
      modMarcas += cnt;
      totalMarcas += cnt;
      if (cnt > 0) temasConPp++;
      if (t.estado === "en_revision") {
        temasEnRev++;
        temasEnRevision.push({
          modulo: mod,
          slug,
          titulo: t.titulo || slug,
          anio: t.anio || "—",
          estado: t.estado,
          marcas: cnt,
          enlace: `revision-study-${mod}/${slug}.md`
        });
      }
    }

    modulos.push({
      modulo: mod,
      temasTotales: slugs.length,
      temasEnRevision: temasEnRev,
      temasConPorPrecisar: temasConPp,
      totalMarcas: modMarcas,
      enlaceRevision: `revision-study-${mod}/LEEME.md`
    });
  }

  return {
    modulos,
    temasEnRevision,
    totalTemas,
    totalMarcas
  };
}

function scanQuestionBanks(rootDir) {
  const bancosPorApp = [];
  let totalBancos = 0;
  let totalMarcas = 0;

  for (const app of BANK_APPS) {
    const dataDir = path.join(rootDir, "apps", app, "data");
    const indexPath = path.join(dataDir, "manifest-index.json");
    if (!fs.existsSync(indexPath)) continue;
    const ix = JSON.parse(fs.readFileSync(indexPath, "utf8"));
    const items = [];
    let appMarcas = 0;

    for (const b of ix.bancos || []) {
      const fpath = path.join(dataDir, b.archivo);
      if (!fs.existsSync(fpath)) continue;
      const data = JSON.parse(fs.readFileSync(fpath, "utf8"));
      const cnt = countInJsonNode(data);
      totalBancos++;
      appMarcas += cnt;
      totalMarcas += cnt;
      items.push({
        archivo: b.archivo,
        slug: b.archivo.replace(/\.json$/, ""),
        tipo: b.tipo || "casos",
        estado: data.estado || "borrador",
        marcas: cnt,
        enlace: `revision-${app}/${b.archivo.replace(/\.json$/, "")}.md`
      });
    }

    bancosPorApp.push({
      app,
      totalBancos: items.length,
      totalMarcas: appMarcas,
      enlaceRevision: `revision-${app}/LEEME.md`,
      bancos: items
    });
  }

  return {
    apps: bancosPorApp,
    totalBancos,
    totalMarcas
  };
}

/**
 * Ejecuta la auditoría completa en modo solo lectura sobre rootDir.
 */
export function auditPorPrecisar(rootDir = process.cwd()) {
  const absRoot = path.resolve(rootDir);
  const fecha = localIsoDate();
  const apps = scanAssistApps(absRoot);
  const study = scanStudyModules(absRoot);
  const bancos = scanQuestionBanks(absRoot);

  const totalAppsMarcas = apps.reduce((acc, a) => acc + a.totalMarcas, 0);
  const totalGlobal = totalAppsMarcas + study.totalMarcas + bancos.totalMarcas;

  return {
    fecha,
    totalGlobal,
    apps,
    totalAppsMarcas,
    study,
    bancos
  };
}

/**
 * Renderiza el reporte Markdown docs/INDICE-POR-PRECISAR.md.
 */
export function renderIndiceMarkdown(report) {
  const L = [
    "# Índice consolidado de marcas `POR PRECISAR`",
    "",
    `> Generado con \`node herramientas/auditar_por_precisar.mjs\` el ${report.fecha}. No editar a mano.`,
    "> Propósito: ofrecer al Dr. Garduño un tablero único de todos los pendientes clínicos y de citas antes de aprobar módulos (`docs/DECISIONES-MEDICO.md`).",
    "",
    "## Resumen global",
    "",
    "| Área | Elementos auditados | Total marcas `POR PRECISAR` | Hoja / tablero |",
    "|---|---:|---:|---|",
    `| Apps asistenciales + Recetario | ${report.apps.length} apps | ${report.totalAppsMarcas} | [DOSIS-CANONICAS.md](DOSIS-CANONICAS.md) |`,
    `| Resident Study | ${report.study.modulos.length} módulos (${report.study.totalTemas} temas) | ${report.study.totalMarcas} | [TABLERO-CONTENIDO.md](TABLERO-CONTENIDO.md) |`,
    `| Bancos de preguntas (ENARM / USMLE / MIR) | ${report.bancos.totalBancos} archivos | ${report.bancos.totalMarcas} | [revision-enarm/LEEME.md](revision-enarm/LEEME.md) |`,
    `| **Total plataforma** | — | **${report.totalGlobal}** | — |`,
    "",
    "## 1. Temas de Resident Study en revisión clínica",
    ""
  ];

  if (report.study.temasEnRevision.length) {
    L.push("| # | Módulo | Tema | Año | Estado | Marcas `POR PRECISAR` | Hoja de revisión |", "|---:|---|---|---|---|---:|---|");
    report.study.temasEnRevision.forEach((t, idx) => {
      L.push(`| ${idx + 1} | ${t.modulo} | ${t.titulo} | ${t.anio} | ${t.estado} | ${t.marcas} | [${t.slug}.md](${t.enlace}) |`);
    });
  } else {
    L.push("No hay temas en estado `en_revision`. El siguiente bloque sugerido es Medicina Interna, seguido de Cirugía, Gineco-Obstetricia y Pediatría; véase `docs/ROADMAP.md` Fase 1-B.");
  }

  L.push(
    "",
    "## 2. Resident Study por especialidad (15 módulos / 120 temas)",
    "",
    "| Módulo | Temas | En revisión | Temas con `POR PRECISAR` | Total marcas | Hoja de revisión |",
    "|---|---:|---:|---:|---:|---|"
  );

  for (const m of report.study.modulos) {
    L.push(`| ${m.modulo} | ${m.temasTotales} | ${m.temasEnRevision} | ${m.temasConPorPrecisar} | ${m.totalMarcas} | [${m.enlaceRevision}](${m.enlaceRevision}) |`);
  }

  L.push(
    "",
    "## 3. Bancos de preguntas (ENARM, USMLE, MIR)",
    "",
    "| App | Archivo | Tipo | Estado | Marcas `POR PRECISAR` | Hoja de revisión |",
    "|---|---|---|---|---:|---|"
  );

  for (const appGroup of report.bancos.apps) {
    for (const b of appGroup.bancos) {
      L.push(`| ${appGroup.app} | \`${b.archivo}\` | ${b.tipo} | ${b.estado} | ${b.marcas} | [${b.slug}.md](${b.enlace}) |`);
    }
  }

  L.push(
    "",
    "## 4. Apps asistenciales (15) y Recetario (conteo por app)",
    "",
    "| App | Líneas detectadas | Total marcas `POR PRECISAR` | Muestras representativas |",
    "|---|---:|---:|---|"
  );

  const sortedApps = [...report.apps].sort((a, b) => b.totalMarcas - a.totalMarcas || a.appId.localeCompare(b.appId));
  for (const a of sortedApps) {
    const sampleTxt = a.muestras.length > 0
      ? `L${a.muestras[0].linea}: ${a.muestras[0].extracto}`
      : "—";
    L.push(`| ${a.appId} | ${a.totalLineas} | ${a.totalMarcas} | ${sampleTxt} |`);
  }

  L.push(
    "",
    "### Extractos de muestra en apps asistenciales",
    ""
  );
  for (const a of sortedApps) {
    if (a.muestras.length === 0) continue;
    L.push(`- **${a.appId} (${a.totalMarcas}):**`);
    for (const m of a.muestras) {
      L.push(`  - \`${m.archivo}:${m.linea}\`: ${m.extracto}`);
    }
  }

  return L.join("\n") + "\n";
}

function parseCli(argv) {
  const opts = {
    stdout: false,
    out: null,
    root: null
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--stdout") opts.stdout = true;
    else if (a === "--write") opts.stdout = false;
    else if (a === "--out") opts.out = argv[++i] || null;
    else if (a === "--root") opts.root = argv[++i] || null;
  }
  return opts;
}

function main() {
  const opts = parseCli(process.argv.slice(2));
  const rootDir = path.resolve(opts.root || process.cwd());
  const report = auditPorPrecisar(rootDir);
  const md = renderIndiceMarkdown(report);

  if (opts.stdout) {
    process.stdout.write(md);
    return;
  }

  const outPath = path.resolve(rootDir, opts.out || path.join("docs", "INDICE-POR-PRECISAR.md"));
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, md, "utf8");
  console.log(
    `ok ${outPath} · total=${report.totalGlobal} (apps=${report.totalAppsMarcas}, study=${report.study.totalMarcas}, bancos=${report.bancos.totalMarcas})`
  );
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main();
}
