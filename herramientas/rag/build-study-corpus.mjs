#!/usr/bin/env node
/**
 * Construye un corpus versionado y trazable para una futura ingesta RAG.
 * Solo incluye resumen clínico de temas Study aprobados y referenciados por módulos live.
 * No genera embeddings, no llama servicios externos y no procesa notas de pacientes.
 *
 * Uso:
 *   node herramientas/rag/build-study-corpus.mjs --out <ruta.json>
 */
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";

const TOOL_VERSION = "1.0.0";
const CORPUS_VERSION = "resident-study-approved-v1";
const MODULE_ID = /^[a-z0-9-]+$/;
const SLUG = /^[a-z0-9-]+$/;
const PII_PATTERNS = [
  /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/i,
  /\b\d{2}-\d{2}-\d{2}-\d{4}-\d\b/,
  /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/,
  /\b(?:CURP|NSS|RFC|expediente n[uú]m)\b/i
];
const FORBIDDEN_DOMAIN = /cenetec-difusion\.com/i;
const UNRESOLVED = /\bPOR PRECISAR\b/i;

function sha256(value) {
  return crypto.createHash("sha256").update(value, "utf8").digest("hex");
}

function readJson(filePath) {
  let raw;
  try { raw = fs.readFileSync(filePath, "utf8"); }
  catch (error) { throw new Error(`No se pudo leer ${filePath}: ${error.message}`); }
  try { return { raw, value: JSON.parse(raw) }; }
  catch (error) { throw new Error(`JSON inválido en ${filePath}: ${error.message}`); }
}

function assertNoUnsafeText(value, filePath, pointer) {
  if (typeof value === "string") {
    if (UNRESOLVED.test(value)) throw new Error(`${filePath}${pointer}: contiene POR PRECISAR.`);
    if (FORBIDDEN_DOMAIN.test(value)) throw new Error(`${filePath}${pointer}: contiene dominio prohibido.`);
    if (PII_PATTERNS.some((pattern) => pattern.test(value))) throw new Error(`${filePath}${pointer}: posible dato identificable.`);
    return;
  }
  if (Array.isArray(value)) {
    value.forEach((item, index) => assertNoUnsafeText(item, filePath, `${pointer}[${index}]`));
    return;
  }
  if (value && typeof value === "object") {
    Object.keys(value).forEach((key) => assertNoUnsafeText(value[key], filePath, `${pointer}.${key}`));
  }
}

function validDate(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const date = new Date(`${value}T00:00:00.000Z`);
  return !Number.isNaN(date.getTime()) && date.toISOString().slice(0, 10) === value;
}

function pointerPart(value) {
  return String(value).replace(/~/g, "~0").replace(/\//g, "~1");
}

function text(value, label) {
  if (typeof value !== "string" || !value.trim()) throw new Error(`${label}: se requiere texto no vacío.`);
  return value;
}

function topicChunks(moduleId, moduleName, topic, sourcePath) {
  const chunks = [];
  const documentId = `study:${moduleId}:${topic.slug}`;
  const guides = topic.guias.map((guide, index) => {
    if (!guide || typeof guide.nombre !== "string" || !guide.nombre.trim()) throw new Error(`${sourcePath} guias[${index}]: falta nombre de fuente.`);
    if (!((Number.isInteger(guide.anio) && guide.anio >= 1900 && guide.anio <= 2100) || guide.anio === "POR PRECISAR")) {
      throw new Error(`${sourcePath} guias[${index}]: año inválido.`);
    }
    return { name: guide.nombre, year: guide.anio };
  });
  const add = (pointer, section, parts) => {
    const body = parts.filter((part) => typeof part === "string" && part.trim()).join("\n");
    if (!body) return;
    const jsonPointer = pointer.split("/").map(pointerPart).join("/");
    chunks.push({
      id: `${documentId}#${jsonPointer}`,
      documentId,
      section,
      citation: `Resident Study · ${moduleName}: ${topic.titulo} — ${section} (aprobado ${topic.aprobado})`,
      sourcePath,
      sourcePointer: `/${jsonPointer}`,
      text: body,
      textSha256: sha256(body)
    });
  };

  add("resumen/intro", "Introducción", [text(topic.resumen?.intro, `${sourcePath} resumen.intro`)]);
  topic.resumen.secciones.forEach((section, index) => {
    const title = text(section?.titulo, `${sourcePath} resumen.secciones[${index}].titulo`);
    if (!Array.isArray(section.puntos) || !section.puntos.length) throw new Error(`${sourcePath} resumen.secciones[${index}].puntos está vacío.`);
    add(`resumen/secciones/${index}`, title, [title, ...section.puntos.map((point, pointIndex) => text(point, `${sourcePath} sección ${index} punto ${pointIndex}`))]);
  });

  const table = topic.resumen.tabla_rapida;
  if (table) {
    const title = text(table.titulo, `${sourcePath} resumen.tabla_rapida.titulo`);
    if (!Array.isArray(table.columnas) || !Array.isArray(table.filas)) throw new Error(`${sourcePath} resumen.tabla_rapida requiere columnas y filas.`);
    const lines = [title, table.columnas.map((column, index) => text(column, `${sourcePath} columna ${index}`)).join(" | ")];
    table.filas.forEach((row, rowIndex) => {
      if (!Array.isArray(row) || row.length !== table.columnas.length) throw new Error(`${sourcePath} resumen.tabla_rapida.filas[${rowIndex}] no coincide con columnas.`);
      lines.push(row.map((cell, cellIndex) => text(cell, `${sourcePath} fila ${rowIndex} celda ${cellIndex}`)).join(" | "));
    });
    add("resumen/tabla_rapida", title, lines);
  }

  if (topic.resumen.perlas?.length) {
    add("resumen/perlas", "Perlas clínicas", ["Perlas clínicas", ...topic.resumen.perlas.map((item, index) => text(item, `${sourcePath} resumen.perlas[${index}]`))]);
  }
  if (topic.resumen.banderas_rojas?.length) {
    add("resumen/banderas_rojas", "Banderas rojas", ["Banderas rojas", ...topic.resumen.banderas_rojas.map((item, index) => text(item, `${sourcePath} resumen.banderas_rojas[${index}]`))]);
  }
  if (topic.novedades?.length) {
    topic.novedades.forEach((item, index) => {
      add(`novedades/${index}`, `Novedades ${item.anio}`, [`Novedades ${item.anio}`, text(item.texto, `${sourcePath} novedades[${index}].texto`)]);
    });
  }
  return { documentId, guides, chunks };
}

export function buildCorpus(rootDirectory) {
  const root = path.resolve(rootDirectory);
  const modulesPath = path.join(root, "modulos.json");
  const modulesFile = readJson(modulesPath);
  if (!Array.isArray(modulesFile.value?.modulos)) throw new Error("modulos.json requiere el arreglo modulos.");

  const activeModules = modulesFile.value.modulos.filter((module) => module?.estado === "live");
  if (!activeModules.length) throw new Error("No hay módulos Study live para construir el corpus.");
  const seenModules = new Set();
  const documents = [];
  const chunks = [];
  let excludedUnapproved = 0;

  for (const module of activeModules) {
    if (!MODULE_ID.test(module.id || "") || seenModules.has(module.id)) throw new Error(`id de módulo inválido o duplicado: ${module.id}`);
    seenModules.add(module.id);
    const moduleDirectory = path.join(root, module.id);
    const syllabusPath = path.join(moduleDirectory, "temario.json");
    const syllabus = readJson(syllabusPath).value;
    if (syllabus?.id !== module.id || !Array.isArray(syllabus.unidades)) throw new Error(`${syllabusPath}: id o unidades inválidas.`);

    const slugs = [];
    const seenSlugs = new Set();
    for (const unit of syllabus.unidades) {
      if (!Array.isArray(unit?.temas)) throw new Error(`${syllabusPath}: cada unidad debe declarar temas.`);
      for (const slug of unit.temas) {
        if (!SLUG.test(slug || "") || seenSlugs.has(slug)) throw new Error(`${syllabusPath}: slug inválido o repetido: ${slug}`);
        seenSlugs.add(slug);
        slugs.push(slug);
      }
    }

    for (const slug of slugs) {
      const filePath = path.join(moduleDirectory, `${slug}.json`);
      const relativePath = path.relative(root, filePath).split(path.sep).join("/");
      const source = readJson(filePath);
      const topic = source.value;
      if (topic?.slug !== slug) throw new Error(`${relativePath}: slug no coincide con el temario.`);
      if (!["aprobado", "borrador", "en_revision"].includes(topic.estado)) throw new Error(`${relativePath}: estado editorial inválido.`);
      if (topic.estado !== "aprobado") {
        excludedUnapproved++;
        continue;
      }
      if (!validDate(topic.aprobado)) throw new Error(`${relativePath}: un tema aprobado requiere fecha válida en aprobado.`);
      if (!Array.isArray(topic.guias) || topic.guias.length === 0) throw new Error(`${relativePath}: un tema aprobado requiere fuentes en guias.`);
      if (!topic.resumen || typeof topic.resumen !== "object" || !Array.isArray(topic.resumen.secciones) || topic.resumen.secciones.length === 0) {
        throw new Error(`${relativePath}: resumen clínico incompleto.`);
      }
      assertNoUnsafeText(topic, relativePath, "");

      const sourceHash = sha256(source.raw);
      const moduleName = text(module.nombre, `modulos.json módulo ${module.id}.nombre`);
      const rendered = topicChunks(module.id, moduleName, topic, relativePath);
      if (!rendered.chunks.length) throw new Error(`${relativePath}: no produjo fragmentos para el corpus.`);
      documents.push({
        id: rendered.documentId,
        module: module.id,
        moduleName,
        slug,
        title: text(topic.titulo, `${relativePath} titulo`),
        approvedOn: topic.aprobado,
        sourcePath: relativePath,
        sourceSha256: sourceHash,
        guides: rendered.guides
      });
      chunks.push(...rendered.chunks);
    }
  }

  const compareId = (a, b) => a.id < b.id ? -1 : (a.id > b.id ? 1 : 0);
  documents.sort(compareId);
  chunks.sort(compareId);
  const payload = {
    schema: 1,
    corpusVersion: CORPUS_VERSION,
    builderVersion: TOOL_VERSION,
    documentCount: documents.length,
    chunkCount: chunks.length,
    excludedUnapproved,
    documents,
    chunks
  };
  if (!documents.length || !chunks.length) throw new Error("El corpus quedó vacío; se cancela la ingesta.");
  const corpusSha256 = sha256(JSON.stringify(payload));
  return { ...payload, corpusSha256 };
}

function parseArgs(argv) {
  const options = { root: path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../apps/study/contenido"), out: null };
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--root" && argv[i + 1]) options.root = path.resolve(argv[++i]);
    else if (argv[i] === "--out" && argv[i + 1]) options.out = path.resolve(argv[++i]);
    else throw new Error(`Argumento desconocido o incompleto: ${argv[i]}`);
  }
  if (!options.out) throw new Error("Indica --out <ruta.json>; no se sobrescribe ni publica ningún destino implícito.");
  return options;
}

function runCli() {
  try {
    const options = parseArgs(process.argv.slice(2));
    const relativeOutput = path.relative(options.root, options.out);
    if (relativeOutput === "" || (relativeOutput !== ".." && !relativeOutput.startsWith(`..${path.sep}`) && !path.isAbsolute(relativeOutput))) {
      throw new Error("La salida debe quedar fuera de apps/study/contenido para no alterar las fuentes aprobadas.");
    }
    if (!options.out.toLowerCase().endsWith(".json")) throw new Error("La ruta --out debe terminar en .json.");
    const corpus = buildCorpus(options.root);
    fs.mkdirSync(path.dirname(options.out), { recursive: true });
    const temporary = `${options.out}.tmp-${process.pid}`;
    fs.writeFileSync(temporary, `${JSON.stringify(corpus, null, 2)}\n`, { encoding: "utf8", flag: "wx" });
    fs.renameSync(temporary, options.out);
    console.log(`Corpus ${corpus.corpusVersion}: ${corpus.documentCount} documentos, ${corpus.chunkCount} fragmentos.`);
    console.log(`Temas no aprobados excluidos: ${corpus.excludedUnapproved}. SHA-256: ${corpus.corpusSha256}`);
    console.log(`Salida local: ${options.out}`);
  } catch (error) {
    console.error(`ERROR: ${error.message}`);
    process.exitCode = 1;
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) runCli();
