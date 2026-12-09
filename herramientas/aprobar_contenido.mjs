#!/usr/bin/env node
/**
 * Herramienta determinística para registrar transiciones clínicas de estado
 * (borrador | en_revision | aprobado) en Resident Study, ENARM, USMLE y MIR.
 *
 * Seguridad y gobernanza (docs/GUIA-REVISORES.md, docs/DECISIONES-MEDICO.md):
 * - Modo seguro por defecto (dry-run): NO escribe archivos sin --apply.
 * - Exige --estado, --fila y (para "aprobado") --autor y --fecha AAAA-MM-DD válida.
 * - Bloquea pasar a "aprobado" si existen marcas "POR PRECISAR", salvo --permitir-por-precisar explícito.
 * - Solo "study" admite estado "en_revision"; en bancos de preguntas solo borrador|aprobado.
 *
 * Uso:
 *   node herramientas/aprobar_contenido.mjs --estado aprobado --autor "Dr. Edgar Leonardo Garduño Martínez" --fecha 2026-12-08 --fila 106 --study tyo/fractura-cadera [--apply] [--regenerar]
 *
 * Node 18+, ESM puro, cero dependencias externas.
 */
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { pathToFileURL } from "node:url";

const VALID_STATES = new Set(["borrador", "en_revision", "aprobado"]);
const SLUG_RE = /^[a-z0-9-]+$/;
const JSON_FILE_RE = /^[a-z0-9._-]+\.json$/i;
const DATE_RE = /^(\d{4})-(\d{2})-(\d{2})$/;
const FILA_RE = /^\d+[a-z]?$/i;

function isRealIsoDate(str) {
  if (typeof str !== "string") return false;
  const m = DATE_RE.exec(str.trim());
  if (!m) return false;
  const y = Number(m[1]);
  const mo = Number(m[2]);
  const d = Number(m[3]);
  if (y < 2000 || y > 2100 || mo < 1 || mo > 12 || d < 1 || d > 31) return false;
  const dt = new Date(Date.UTC(y, mo - 1, d));
  return dt.getUTCFullYear() === y && dt.getUTCMonth() === mo - 1 && dt.getUTCDate() === d;
}

function detectIndent(rawText) {
  const m = rawText.match(/\r?\n([ \t]+)"/);
  if (!m) return 2;
  const ws = m[1];
  return ws === "\t" ? "\t" : ws.length;
}

function detectEol(rawText) {
  return rawText.includes("\r\n") ? "\r\n" : "\n";
}

function readJsonStrict(filePath) {
  const raw = fs.readFileSync(filePath, "utf8");
  return { raw, data: JSON.parse(raw) };
}

/**
 * Cuenta recursivamente las apariciones de "POR PRECISAR" (sin distinguir mayúsculas)
 * dentro de todos los campos de texto de un objeto/arreglo JSON.
 */
export function countPorPrecisar(node) {
  if (typeof node === "string") {
    const matches = node.match(/POR PRECISAR/gi);
    return matches ? matches.length : 0;
  }
  if (Array.isArray(node)) {
    let total = 0;
    for (const item of node) total += countPorPrecisar(item);
    return total;
  }
  if (node && typeof node === "object") {
    let total = 0;
    for (const val of Object.values(node)) total += countPorPrecisar(val);
    return total;
  }
  return 0;
}

/**
 * Parsea argumentos de línea de comandos para aprobar_contenido.mjs.
 */
export function parseCliArgs(argv) {
  const opts = {
    estado: null,
    autor: null,
    fecha: null,
    fila: null,
    apply: false,
    regenerar: false,
    permitirPorPrecisar: false,
    root: null,
    targets: []
  };

  function takeValue(i, flag) {
    const val = argv[i + 1];
    if (val === undefined || val.startsWith("--")) {
      throw new Error(`Falta valor para ${flag}`);
    }
    return val;
  }

  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--estado") {
      opts.estado = takeValue(i, a);
      i++;
    } else if (a === "--autor") {
      opts.autor = takeValue(i, a);
      i++;
    } else if (a === "--fecha") {
      opts.fecha = takeValue(i, a);
      i++;
    } else if (a === "--fila") {
      opts.fila = takeValue(i, a);
      i++;
    } else if (a === "--root") {
      opts.root = takeValue(i, a);
      i++;
    } else if (a === "--study") {
      opts.targets.push({ kind: "study", value: takeValue(i, a) });
      i++;
    } else if (a === "--enarm") {
      opts.targets.push({ kind: "enarm", value: takeValue(i, a) });
      i++;
    } else if (a === "--usmle") {
      opts.targets.push({ kind: "usmle", value: takeValue(i, a) });
      i++;
    } else if (a === "--mir") {
      opts.targets.push({ kind: "mir", value: takeValue(i, a) });
      i++;
    } else if (a === "--apply") {
      opts.apply = true;
    } else if (a === "--regenerar") {
      opts.regenerar = true;
    } else if (a === "--permitir-por-precisar") {
      opts.permitirPorPrecisar = true;
    } else {
      throw new Error(`Opción desconocida: ${a}`);
    }
  }
  return opts;
}

function resolveTarget(rootDir, target) {
  if (!target || typeof target.value !== "string" || !target.kind) {
    throw new Error("Objetivo inválido.");
  }

  if (target.kind === "study") {
    const cleaned = target.value.trim().replace(/\\/g, "/").replace(/\.json$/i, "");
    const parts = cleaned.split("/");
    if (parts.length !== 2 || !SLUG_RE.test(parts[0]) || !SLUG_RE.test(parts[1])) {
      throw new Error(`Objetivo --study inválido ("${target.value}"); use formato <modulo>/<slug>.`);
    }
    const [modulo, slug] = parts;
    const filePath = path.join(rootDir, "apps", "study", "contenido", modulo, `${slug}.json`);
    if (!fs.existsSync(filePath)) {
      throw new Error(`No existe tema de Study: apps/study/contenido/${modulo}/${slug}.json`);
    }
    return {
      kind: "study",
      modulo,
      slug,
      label: `study:${modulo}/${slug}`,
      filePath
    };
  }

  if (target.kind === "enarm" || target.kind === "usmle" || target.kind === "mir") {
    const archivo = target.value.trim();
    if (!JSON_FILE_RE.test(archivo) || archivo.includes("/") || archivo.includes("\\")) {
      throw new Error(`Objetivo --${target.kind} inválido ("${target.value}"); indique el nombre de archivo .json.`);
    }
    const dataDir = path.join(rootDir, "apps", target.kind, "data");
    const indexPath = path.join(dataDir, "manifest-index.json");
    if (!fs.existsSync(indexPath)) {
      throw new Error(`No existe manifest-index.json en apps/${target.kind}/data/`);
    }
    const { data: ix } = readJsonStrict(indexPath);
    const bancos = Array.isArray(ix && ix.bancos) ? ix.bancos : [];
    const listed = bancos.some((b) => b && b.archivo === archivo);
    if (!listed) {
      throw new Error(`"${archivo}" no está registrado en apps/${target.kind}/data/manifest-index.json`);
    }
    const filePath = path.join(dataDir, archivo);
    if (!fs.existsSync(filePath)) {
      throw new Error(`No existe el banco: apps/${target.kind}/data/${archivo}`);
    }
    return {
      kind: target.kind,
      modulo: target.kind,
      slug: archivo,
      label: `${target.kind}:${archivo}`,
      filePath
    };
  }

  throw new Error(`Tipo de objetivo desconocido: ${target.kind}`);
}

/**
 * Valida parámetros, carga archivos objetivo y construye el plan de transiciones sin escribir en disco.
 */
export function planTransitions(rawOpts) {
  const opts = rawOpts || {};
  const rootDir = path.resolve(opts.root || process.cwd());
  const estado = opts.estado;

  if (!VALID_STATES.has(estado)) {
    throw new Error(`--estado inválido ("${String(estado || "")}"); use borrador | en_revision | aprobado.`);
  }
  if (!opts.fila || !FILA_RE.test(String(opts.fila).trim())) {
    throw new Error(`--fila obligatoria (número de fila en docs/DECISIONES-MEDICO.md, ej. 106).`);
  }
  const fila = String(opts.fila).trim();

  let autor = typeof opts.autor === "string" ? opts.autor.trim() : "";
  let fecha = typeof opts.fecha === "string" ? opts.fecha.trim() : "";

  if (estado === "aprobado") {
    if (!autor) {
      throw new Error("--autor obligatorio cuando --estado aprobado.");
    }
    if (!isRealIsoDate(fecha)) {
      throw new Error(`--fecha obligatoria en formato AAAA-MM-DD válido cuando --estado aprobado (recibido "${fecha}").`);
    }
  } else if (fecha && !isRealIsoDate(fecha)) {
    throw new Error(`--fecha inválida ("${fecha}"); use AAAA-MM-DD.`);
  }

  const rawTargets = Array.isArray(opts.targets) ? opts.targets : [];
  if (rawTargets.length === 0) {
    throw new Error("Debe especificar al menos un objetivo (--study, --enarm, --usmle o --mir).");
  }

  const seenPaths = new Set();
  const items = [];

  for (const t of rawTargets) {
    const resolved = resolveTarget(rootDir, t);
    if (seenPaths.has(resolved.filePath)) continue;
    seenPaths.add(resolved.filePath);

    if (estado === "en_revision" && resolved.kind !== "study") {
      throw new Error(`El estado "en_revision" solo es válido para Study (${resolved.label} solo admite borrador|aprobado).`);
    }

    const { raw, data } = readJsonStrict(resolved.filePath);
    if (!data || typeof data !== "object" || Array.isArray(data)) {
      throw new Error(`El archivo ${resolved.label} no contiene un objeto JSON válido.`);
    }

    const porPrecisar = countPorPrecisar(data);
    if (estado === "aprobado" && porPrecisar > 0 && !opts.permitirPorPrecisar) {
      throw new Error(
        `Bloqueado: ${resolved.label} tiene ${porPrecisar} marca(s) "POR PRECISAR". ` +
        `Resuélvalas antes o pase --permitir-por-precisar bajo decisión expresa del médico.`
      );
    }

    const indent = detectIndent(raw);
    const eol = detectEol(raw);
    const hasTrailingNewline = raw.endsWith("\n");

    const updated = { ...data };
    updated.estado = estado;
    updated.aprobado = estado === "aprobado" ? fecha : null;

    let serialized = JSON.stringify(updated, null, indent);
    if (eol === "\r\n") {
      serialized = serialized.replace(/\n/g, "\r\n");
    }
    if (hasTrailingNewline) {
      serialized += eol;
    }

    items.push({
      kind: resolved.kind,
      modulo: resolved.modulo,
      slug: resolved.slug,
      label: resolved.label,
      filePath: resolved.filePath,
      estadoAnterior: data.estado ?? null,
      aprobadoAnterior: data.aprobado ?? null,
      estadoNuevo: updated.estado,
      aprobadoNuevo: updated.aprobado,
      porPrecisar,
      changed: data.estado !== updated.estado || data.aprobado !== updated.aprobado,
      serialized
    });
  }

  return {
    rootDir,
    dryRun: !opts.apply,
    regenerar: Boolean(opts.regenerar),
    estado,
    autor: autor || null,
    fecha: estado === "aprobado" ? fecha : null,
    fila,
    items
  };
}

function runIfExists(cmd, args, cwd) {
  execFileSync(cmd, args, { cwd, stdio: "inherit" });
}

/**
 * Ejecuta el plan en disco únicamente cuando plan.dryRun === false.
 */
export function applyTransitions(plan) {
  if (!plan || !Array.isArray(plan.items)) {
    throw new Error("Plan inválido.");
  }
  if (plan.dryRun) {
    return {
      dryRun: true,
      written: [],
      regenerated: []
    };
  }

  const written = [];
  const studyMods = new Set();
  const bankApps = new Set();

  for (const item of plan.items) {
    fs.writeFileSync(item.filePath, item.serialized, "utf8");
    written.push(item.filePath);
    if (item.kind === "study") studyMods.add(item.modulo);
    else bankApps.add(item.kind);
  }

  const regenerated = [];
  if (plan.regenerar) {
    const studyRev = path.join(plan.rootDir, "herramientas", "study", "revision.cjs");
    if (fs.existsSync(studyRev)) {
      for (const mod of studyMods) {
        runIfExists(process.execPath, [studyRev, mod], plan.rootDir);
        regenerated.push(`revision-study-${mod}`);
      }
    }

    const enarmRev = path.join(plan.rootDir, "herramientas", "enarm", "revision.cjs");
    if (bankApps.has("enarm") && fs.existsSync(enarmRev)) {
      runIfExists(process.execPath, [enarmRev], plan.rootDir);
      regenerated.push("revision-enarm");
    }

    const umRev = path.join(plan.rootDir, "herramientas", "bancos", "revision_usmle_mir.cjs");
    if (fs.existsSync(umRev)) {
      for (const app of ["usmle", "mir"]) {
        if (bankApps.has(app)) {
          runIfExists(process.execPath, [umRev, app], plan.rootDir);
          regenerated.push(`revision-${app}`);
        }
      }
    }

    const tableroPy = path.join(plan.rootDir, "herramientas", "tablero_contenido.py");
    if (fs.existsSync(tableroPy)) {
      try {
        runIfExists("python", [tableroPy], plan.rootDir);
        regenerated.push("TABLERO-CONTENIDO.md");
      } catch {
        runIfExists("python3", [tableroPy], plan.rootDir);
        regenerated.push("TABLERO-CONTENIDO.md");
      }
    }
  }

  return {
    dryRun: false,
    written,
    regenerated
  };
}

function main() {
  try {
    const opts = parseCliArgs(process.argv.slice(2));
    const plan = planTransitions(opts);
    const res = applyTransitions(plan);
    const header = plan.dryRun ? "[DRY-RUN · sin cambios en disco]" : "[APLICADO]";
    console.log(`${header} Fila ${plan.fila} → estado="${plan.estado}"${plan.fecha ? ` (${plan.fecha})` : ""}${plan.autor ? ` · autor="${plan.autor}"` : ""}`);
    for (const item of plan.items) {
      console.log(
        `  - ${item.label}: ${String(item.estadoAnterior)} (${String(item.aprobadoAnterior)}) -> ${item.estadoNuevo} (${String(item.aprobadoNuevo)}) [POR PRECISAR: ${item.porPrecisar}]`
      );
    }
    if (res.regenerated.length > 0) {
      console.log(`Regenerado: ${res.regenerated.join(", ")}`);
    }
  } catch (err) {
    console.error(`ERROR: ${err.message}`);
    process.exit(1);
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main();
}
