#!/usr/bin/env node
/**
 * Consolidador de métricas locales del piloto cerrado (Fase 1-E, Modo A).
 * Lee archivos JSON exportados por colegas desde Hub v0.20 (core/ra-metrics-1.0.js),
 * valida ausencia de PII y calcula retención semanal ISO hacia la salida de Fase 1.
 *
 * Uso:
 *   node herramientas/piloto/consolidar_piloto.mjs <carpeta-json> [--json] [--out <archivo.md>] [--min-usuarios 10] [--min-semanas 4]
 *
 * Node 18+, ESM puro, cero dependencias externas.
 */
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const MS_PER_DAY = 86400000;
const MS_PER_WEEK = 7 * MS_PER_DAY;
const WEEK_RE = /^(\d{4})-W(0[1-9]|[1-4]\d|5[0-3])$/;
const APP_SLUG_RE = /^[a-z0-9_-]{1,24}$/;

const FORBIDDEN_KEYS = new Set([
  "proxy_token",
  "apikey",
  "ra_v1_scribe_audio",
  "pacientes",
  "notas",
  "nombre"
]);

const PII_PATTERNS = [
  { name: "CURP", re: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/ },
  { name: "NSS", re: /\b\d{2}-\d{2}-\d{2}-\d{4}-\d\b/ },
  { name: "correo", re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/ },
  { name: "teléfono", re: /(?:\b\d{10}\b|\b\d{3}[- ]\d{3}[- ]\d{4}\b)/ }
];

function pad2(n) {
  return String(n).padStart(2, "0");
}

function toIsoWeekUtc(date) {
  const u = new Date(Date.UTC(date.getUTCFullYear(), date.getUTCMonth(), date.getUTCDate()));
  const dayNum = u.getUTCDay() || 7;
  u.setUTCDate(u.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(u.getUTCFullYear(), 0, 1));
  const weekNo = Math.ceil(((u - yearStart) / MS_PER_DAY + 1) / 7);
  return `${u.getUTCFullYear()}-W${pad2(weekNo)}`;
}

/**
 * Convierte una semana ISO (YYYY-Www) en la fecha UTC del lunes correspondiente,
 * o devuelve null si el formato o el número de semana no existe en ese año.
 */
export function mondayOfIsoWeek(weekStr) {
  if (typeof weekStr !== "string") return null;
  const m = WEEK_RE.exec(weekStr.trim());
  if (!m) return null;
  const year = Number(m[1]);
  const week = Number(m[2]);
  const jan4 = new Date(Date.UTC(year, 0, 4));
  const jan4Day = jan4.getUTCDay() || 7;
  const mondayW1Ms = jan4.getTime() - (jan4Day - 1) * MS_PER_DAY;
  const candidate = new Date(mondayW1Ms + (week - 1) * MS_PER_WEEK);
  if (toIsoWeekUtc(candidate) !== weekStr.trim()) return null;
  return candidate;
}

/**
 * Calcula la racha máxima de semanas ISO consecutivas en una lista.
 */
export function maxConsecutiveIsoWeeks(weekList) {
  if (!Array.isArray(weekList) || weekList.length === 0) return 0;
  const timestamps = new Set();
  for (const w of weekList) {
    const d = mondayOfIsoWeek(w);
    if (d) timestamps.add(d.getTime());
  }
  if (timestamps.size === 0) return 0;
  const sorted = Array.from(timestamps).sort((a, b) => a - b);
  let maxRun = 1;
  let currentRun = 1;
  for (let i = 1; i < sorted.length; i++) {
    if (sorted[i] - sorted[i - 1] === MS_PER_WEEK) {
      currentRun++;
      if (currentRun > maxRun) maxRun = currentRun;
    } else {
      currentRun = 1;
    }
  }
  return maxRun;
}

function clampNonNegInt(val, max = 999999) {
  const n = Number(val);
  if (!Number.isFinite(n) || n < 0) return 0;
  return Math.min(Math.floor(n), max);
}

function findForbiddenKeys(node, trail, found) {
  if (!node || typeof node !== "object") return;
  if (Array.isArray(node)) {
    for (let i = 0; i < node.length; i++) {
      findForbiddenKeys(node[i], `${trail}[${i}]`, found);
    }
    return;
  }
  for (const key of Object.keys(node)) {
    const lower = key.toLowerCase();
    if (FORBIDDEN_KEYS.has(lower)) {
      found.push(trail ? `${trail}.${key}` : key);
    }
    findForbiddenKeys(node[key], trail ? `${trail}.${key}` : key, found);
  }
}

/**
 * Valida un resumen JSON exportado desde Hub v0.20 (RAMetrics Modo A).
 */
export function validatePilotReport(raw, rawText) {
  const errors = [];
  const textToScan = typeof rawText === "string"
    ? rawText
    : (() => {
        try {
          return JSON.stringify(raw ?? {});
        } catch {
          return "";
        }
      })();

  for (const p of PII_PATTERNS) {
    if (p.re.test(textToScan)) {
      errors.push(`Posible dato identificable detectado (${p.name})`);
    }
  }

  if (!raw || typeof raw !== "object" || Array.isArray(raw)) {
    errors.push("El archivo raíz debe ser un objeto JSON.");
    return { ok: false, errors, normalized: null };
  }

  if (raw.formato !== "ra-piloto-resumen") {
    errors.push(`formato inválido (${String(raw.formato || "")}; esperado "ra-piloto-resumen")`);
  }

  if (!raw.semanas || typeof raw.semanas !== "object" || Array.isArray(raw.semanas)) {
    errors.push("Falta el objeto semanas.");
  }

  const badKeys = [];
  findForbiddenKeys(raw, "", badKeys);
  if (badKeys.length > 0) {
    errors.push(`Claves prohibidas presentes: ${badKeys.join(", ")}`);
  }

  if (errors.length > 0) {
    return { ok: false, errors, normalized: null };
  }

  const semanas = {};
  const activeWeeks = [];
  for (const wk of Object.keys(raw.semanas).sort()) {
    if (!mondayOfIsoWeek(wk)) continue;
    const entry = raw.semanas[wk];
    if (!entry || typeof entry !== "object") continue;
    const dias = clampNonNegInt(entry.dias_distintos, 7);
    const acciones = clampNonNegInt(entry.acciones);
    const activo = dias >= 2 || acciones >= 3;
    semanas[wk] = { dias_distintos: dias, acciones, activo };
    if (activo) activeWeeks.push(wk);
  }

  const apps = {};
  if (raw.apps && typeof raw.apps === "object" && !Array.isArray(raw.apps)) {
    for (const appId of Object.keys(raw.apps).sort()) {
      if (!APP_SLUG_RE.test(appId)) continue;
      const cnt = clampNonNegInt(raw.apps[appId]);
      if (cnt > 0) apps[appId] = cnt;
    }
  }

  const scribeSrc = raw.scribe && typeof raw.scribe === "object" ? raw.scribe : {};
  const scribe = {
    texto: clampNonNegInt(scribeSrc.texto),
    audio_whisper: clampNonNegInt(scribeSrc.audio_whisper),
    insertado: clampNonNegInt(scribeSrc.insertado)
  };

  const recetaSrc = raw.receta && typeof raw.receta === "object" ? raw.receta : {};
  const receta = {
    emitidas: clampNonNegInt(recetaSrc.emitidas),
    notas_importadas: clampNonNegInt(recetaSrc.notas_importadas)
  };

  const estudioSrc = raw.estudio && typeof raw.estudio === "object" ? raw.estudio : {};
  const estudio = {
    temas_vistos: clampNonNegInt(estudioSrc.temas_vistos),
    reactivos: clampNonNegInt(estudioSrc.reactivos),
    simulacros: clampNonNegInt(estudioSrc.simulacros)
  };

  const fbByWeek = new Map();
  if (Array.isArray(raw.feedback)) {
    for (const item of raw.feedback) {
      if (!item || typeof item !== "object") continue;
      const sem = String(item.semana || "");
      if (!mondayOfIsoWeek(sem)) continue;
      fbByWeek.set(sem, {
        semana: sem,
        tiempo_min: clampNonNegInt(item.tiempo_min, 600),
        notas_sin_error: clampNonNegInt(item.notas_sin_error, 999),
        bugs: clampNonNegInt(item.bugs, 99)
      });
    }
  }
  const feedback = Array.from(fbByWeek.values()).sort((a, b) => a.semana.localeCompare(b.semana));

  return {
    ok: true,
    errors: [],
    normalized: {
      generado: typeof raw.generado === "string" ? raw.generado : null,
      semanas,
      activeWeeks,
      maxStreak: maxConsecutiveIsoWeeks(activeWeeks),
      apps,
      scribe,
      receta,
      estudio,
      feedback
    }
  };
}

/**
 * Consolida todos los archivos *.json de una carpeta de entregas del piloto.
 */
export function consolidatePilotDir(dirPath, opts = {}) {
  const minUsuarios = Number.isInteger(opts.minUsuarios) && opts.minUsuarios > 0 ? opts.minUsuarios : 10;
  const minSemanasConsecutivas = Number.isInteger(opts.minSemanasConsecutivas) && opts.minSemanasConsecutivas > 0
    ? opts.minSemanasConsecutivas
    : 4;

  const absDir = path.resolve(dirPath);
  const files = fs.readdirSync(absDir, { withFileTypes: true })
    .filter((d) => d.isFile() && d.name.toLowerCase().endsWith(".json") && !d.name.startsWith("."))
    .map((d) => d.name)
    .sort((a, b) => a.localeCompare(b));

  const appsTotals = {};
  const scribeTotals = { texto: 0, audio_whisper: 0, insertado: 0 };
  const recetaTotals = { emitidas: 0, notas_importadas: 0 };
  const estudioTotals = { temas_vistos: 0, reactivos: 0, simulacros: 0 };
  const feedbackTotals = {
    tiempo_min_total: 0,
    notas_sin_error_total: 0,
    incidentes_reportados_total: 0,
    semanas_con_feedback: 0
  };

  const participantes = [];
  const rechazados = [];

  for (const name of files) {
    const filePath = path.join(absDir, name);
    let rawText = "";
    let parsed = null;
    try {
      rawText = fs.readFileSync(filePath, "utf8");
      parsed = JSON.parse(rawText);
    } catch (err) {
      rechazados.push({
        indice: rechazados.length + 1,
        errors: [`JSON inválido o ilegible: ${err.message}`]
      });
      continue;
    }

    const res = validatePilotReport(parsed, rawText);
    if (!res.ok) {
      rechazados.push({
        indice: rechazados.length + 1,
        errors: res.errors
      });
      continue;
    }

    const n = res.normalized;
    const alias = `P${pad2(participantes.length + 1)}`;
    const cumpleMeta = n.maxStreak >= minSemanasConsecutivas;

    let incidentesPart = 0;
    let tiempoPart = 0;
    let notasOkPart = 0;
    for (const fb of n.feedback) {
      feedbackTotals.tiempo_min_total += fb.tiempo_min;
      feedbackTotals.notas_sin_error_total += fb.notas_sin_error;
      feedbackTotals.incidentes_reportados_total += fb.bugs;
      feedbackTotals.semanas_con_feedback++;
      incidentesPart += fb.bugs;
      tiempoPart += fb.tiempo_min;
      notasOkPart += fb.notas_sin_error;
    }

    for (const [appId, cnt] of Object.entries(n.apps)) {
      appsTotals[appId] = (appsTotals[appId] || 0) + cnt;
    }
    scribeTotals.texto += n.scribe.texto;
    scribeTotals.audio_whisper += n.scribe.audio_whisper;
    scribeTotals.insertado += n.scribe.insertado;

    recetaTotals.emitidas += n.receta.emitidas;
    recetaTotals.notas_importadas += n.receta.notas_importadas;

    estudioTotals.temas_vistos += n.estudio.temas_vistos;
    estudioTotals.reactivos += n.estudio.reactivos;
    estudioTotals.simulacros += n.estudio.simulacros;

    participantes.push({
      alias,
      semanas_registradas: Object.keys(n.semanas).length,
      semanas_activas: n.activeWeeks.length,
      racha_semanas_activas: n.maxStreak,
      cumple_meta: cumpleMeta,
      tiempo_min: tiempoPart,
      notas_sin_error: notasOkPart,
      incidentes: incidentesPart
    });
  }

  const usuariosMeta = participantes.filter((p) => p.cumple_meta).length;

  return {
    criterio: {
      min_usuarios: minUsuarios,
      min_semanas_consecutivas: minSemanasConsecutivas,
      regla_semana_activa: "dias_distintos >= 2 || acciones >= 3"
    },
    archivos_totales: files.length,
    participantes_validos: participantes.length,
    participantes_rechazados: rechazados.length,
    usuarios_meta_4_semanas: usuariosMeta,
    cumple_retencion: usuariosMeta >= minUsuarios,
    apps: Object.fromEntries(Object.entries(appsTotals).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))),
    scribe: scribeTotals,
    receta: recetaTotals,
    estudio: estudioTotals,
    feedback: feedbackTotals,
    participantes,
    rechazados
  };
}

/**
 * Formatea el resumen consolidado del piloto en Markdown auditable y anónimo (sin nombres de archivo).
 */
export function formatMarkdownReport(summary) {
  const lines = [
    "# Reporte consolidado del piloto cerrado · Resident Assist (Fase 1-E)",
    "",
    `- **Participantes válidos:** ${summary.participantes_validos} (rechazados por esquema o PII: ${summary.participantes_rechazados})`,
    `- **Retención (${summary.criterio.min_semanas_consecutivas} semanas ISO activas consecutivas):** ${summary.usuarios_meta_4_semanas} / ${summary.criterio.min_usuarios} requeridos → **${summary.cumple_retencion ? "CUMPLE" : "PENDIENTE"}**`,
    `- **Regla de semana activa:** \`${summary.criterio.regla_usuario_activo || summary.criterio.regla_semana_activa}\``,
    "",
    "## Totales de uso",
    "",
    "| Bloque | Métrica | Total |",
    "|---|---|---|",
    `| Escriba | Notas por texto | ${summary.scribe.texto} |`,
    `| Escriba | Transcripciones Whisper (1.1) | ${summary.scribe.audio_whisper} |`,
    `| Escriba | Inserciones confirmadas | ${summary.scribe.insertado} |`,
    `| Recetario | Recetas emitidas | ${summary.receta.emitidas} |`,
    `| Recetario | Notas importadas | ${summary.receta.notas_importadas} |`,
    `| Estudio | Temas vistos | ${summary.estudio.temas_vistos} |`,
    `| Estudio | Reactivos resueltos | ${summary.estudio.reactivos} |`,
    `| Estudio | Simulacros | ${summary.estudio.simulacros} |`,
    "",
    "## Autopercepción semanal (feedback)",
    "",
    "| Indicador | Total |",
    "|---|---|",
    `| Semanas con feedback | ${summary.feedback.semanas_con_feedback} |`,
    `| Tiempo ahorrado estimado (min) | ${summary.feedback.tiempo_min_total} |`,
    `| Notas sin error reportadas | ${summary.feedback.notas_sin_error_total} |`,
    `| Incidentes reportados | ${summary.feedback.incidentes_reportados_total} |`,
    ""
  ];

  const appEntries = Object.entries(summary.apps);
  if (appEntries.length > 0) {
    lines.push("## Uso por módulo", "", "| Módulo | Interacciones |", "|---|---|");
    for (const [appId, cnt] of appEntries) {
      lines.push(`| ${appId} | ${cnt} |`);
    }
    lines.push("");
  }

  lines.push(
    "## Cohorte anónima",
    "",
    "| Alias | Semanas registradas | Semanas activas | Racha máx. | Meta retención | Incidentes |",
    "|---|---|---|---|---|---|"
  );
  for (const p of summary.participantes) {
    lines.push(
      `| ${p.alias} | ${p.semanas_registradas} | ${p.semanas_activas} | ${p.racha_semanas_activas} | ${p.cumple_meta ? "Sí" : "No"} | ${p.incidentes} |`
    );
  }

  if (summary.rechazados.length > 0) {
    lines.push("", "## Entregas rechazadas", "");
    for (const r of summary.rechazados) {
      lines.push(`- **Rechazado #${r.indice}:** ${r.errors.join("; ")}`);
    }
  }

  return lines.join("\n") + "\n";
}

function parseCli(argv) {
  const out = {
    dir: null,
    json: false,
    outFile: null,
    minUsuarios: 10,
    minSemanas: 4
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--json") out.json = true;
    else if (a === "--out") out.outFile = argv[++i] || null;
    else if (a === "--min-usuarios") out.minUsuarios = Number(argv[++i]);
    else if (a === "--min-semanas") out.minSemanas = Number(argv[++i]);
    else if (!a.startsWith("--") && !out.dir) out.dir = a;
  }
  return out;
}

function main() {
  const opts = parseCli(process.argv.slice(2));
  if (!opts.dir || !fs.existsSync(opts.dir) || !fs.statSync(opts.dir).isDirectory()) {
    console.error("Uso: node herramientas/piloto/consolidar_piloto.mjs <carpeta-json> [--json] [--out <archivo.md>] [--min-usuarios 10] [--min-semanas 4]");
    process.exit(1);
  }
  if (!Number.isInteger(opts.minUsuarios) || opts.minUsuarios <= 0 || !Number.isInteger(opts.minSemanas) || opts.minSemanas <= 0) {
    console.error("ERROR: --min-usuarios y --min-semanas deben ser enteros positivos.");
    process.exit(1);
  }

  const summary = consolidatePilotDir(opts.dir, {
    minUsuarios: opts.minUsuarios,
    minSemanasConsecutivas: opts.minSemanas
  });

  const rendered = opts.json ? JSON.stringify(summary, null, 2) + "\n" : formatMarkdownReport(summary);
  if (opts.outFile) {
    fs.mkdirSync(path.dirname(path.resolve(opts.outFile)), { recursive: true });
    fs.writeFileSync(opts.outFile, rendered, "utf8");
    console.log(`Reporte escrito en ${opts.outFile}`);
  } else {
    process.stdout.write(rendered);
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main();
}
