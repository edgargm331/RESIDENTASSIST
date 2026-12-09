const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const sourcePath = path.resolve(__dirname, "..", "core", "ra-rag-search-1.0.js");
const source = fs.readFileSync(sourcePath, "utf8");
function load() {
  const window = {};
  vm.runInNewContext(source, { window, Math, Number, String, Object, Array, RegExp, JSON, isFinite, Infinity });
  return window.RARagSearch;
}
const hash = "a".repeat(64);
function corpus() {
  const docs = [
    { id: "study:pedi:crisis-asmatica", module: "pedi", moduleName: "Pediatría", slug: "crisis-asmatica", title: "Crisis asmática pediátrica", approvedOn: "2026-12-09", sourceSha256: hash, guides: [{ name: "GPC ejemplo", year: 2025 }] },
    { id: "study:urg:anafilaxia", module: "urg", moduleName: "Urgencias", slug: "anafilaxia", title: "Anafilaxia en urgencias", approvedOn: "2026-12-09", sourceSha256: hash, guides: [{ name: "Guía ejemplo", year: 2024 }] }
  ];
  const chunks = [
    { id: "study:pedi:crisis-asmatica#/resumen/secciones/0", documentId: docs[0].id, section: "Manejo inicial", citation: "Resident Study · Pediatría: Crisis asmática pediátrica — Manejo inicial (aprobado 2026-12-09)", sourcePath: "pedi/crisis-asmatica.json", sourcePointer: "/resumen/secciones/0", text: "Manejo inicial\nCrisis asmática grave: valorar trabajo respiratorio y administrar tratamiento inicial según la guía aprobada.", textSha256: hash },
    { id: "study:urg:anafilaxia#/resumen/secciones/0", documentId: docs[1].id, section: "Tratamiento", citation: "Resident Study · Urgencias: Anafilaxia en urgencias — Tratamiento (aprobado 2026-12-09)", sourcePath: "urg/anafilaxia.json", sourcePointer: "/resumen/secciones/0", text: "Anafilaxia grave: adrenalina intramuscular y manejo de la vía aérea.", textSha256: hash }
  ];
  return { schema: 1, corpusVersion: "resident-study-approved-v1", documentCount: docs.length, chunkCount: chunks.length, documents: docs, chunks };
}

test("RAG search: módulo aislado, sin red y sin persistencia", () => {
  const api = load();
  assert.equal(api.VERSION, "1.0.0");
  assert.equal(api.validateCorpus(corpus()), true);
  assert.doesNotMatch(source, /\bfetch\s*\(|XMLHttpRequest|localStorage|sessionStorage/);
});

test("RAG search: recupera fragmentos relevantes y devuelve cita verificable", () => {
  const result = load().search(corpus(), "¿manejo inicial de crisis asmática grave?", { limit: 3 });
  assert.equal(result.ok, true);
  assert.equal(result.abstained, false);
  assert.equal(result.results[0].slug, "crisis-asmatica");
  assert.match(result.results[0].citation, /Pediatría: Crisis asmática pediátrica — Manejo inicial/);
  assert.equal(result.results[0].sourcePath, "pedi/crisis-asmatica.json");
  assert.equal(result.results[0].sourcePointer, "/resumen/secciones/0");
  assert.deepEqual(Array.from(result.results[0].matchedTerms), ["manejo", "inicial", "crisis", "asmatica", "grave"]);
});

test("RAG search: abstiene con una palabra, falta de evidencia o menos de dos coincidencias", () => {
  const api = load();
  assert.equal(api.search(corpus(), "asma").reason, "query-too-short");
  assert.equal(api.search(corpus(), "embolia pulmonar").reason, "insufficient-evidence");
  assert.equal(api.search(corpus(), "asma xyzzy").reason, "insufficient-evidence");
  assert.equal(api.search(corpus(), "de el y").reason, "query-too-short");
});

test("RAG search: valida estructura, fecha aprobada y referencias antes de recuperar", () => {
  const api = load();
  const invalidCount = corpus(); invalidCount.chunkCount = 999;
  const dangling = corpus(); dangling.chunks[0].documentId = "study:fake:missing";
  const badDate = corpus(); badDate.documents[0].approvedOn = "ayer";
  assert.equal(api.validateCorpus(invalidCount), false);
  assert.equal(api.search(invalidCount, "crisis asmatica").reason, "invalid-corpus");
  assert.equal(api.validateCorpus(dangling), false);
  assert.equal(api.validateCorpus(badDate), false);
});

test("RAG search: cap de resultados, desempate determinista y conserva negaciones clínicas", () => {
  const api = load();
  const sourceCorpus = corpus();
  sourceCorpus.chunks.push({ ...sourceCorpus.chunks[0], id: "study:pedi:crisis-asmatica#/resumen/perlas", sourcePointer: "/resumen/perlas", text: "No omitir valoración de crisis asmática grave.", textSha256: hash });
  sourceCorpus.chunkCount = sourceCorpus.chunks.length;
  const result = api.search(sourceCorpus, "no omitir crisis asmática grave", { limit: 100 });
  assert.equal(result.results.length, 2);
  assert.ok(result.results[0].matchedTerms.includes("no"));
  assert.equal(result.results[0].id, "study:pedi:crisis-asmatica#/resumen/perlas");
});

test("RAG search: artefacto real recupera texto clínico solo de los temas aprobados", () => {
  const artifact = JSON.parse(fs.readFileSync(path.resolve(__dirname, "..", "herramientas", "rag", "corpus-study-approved-v1.json"), "utf8"));
  const result = load().search(artifact, "crisis asmatica pediatrica", { limit: 5 });
  assert.equal(result.ok, true);
  assert.equal(result.abstained, false);
  assert.equal(result.results[0].module, "pedi");
  assert.equal(result.results[0].slug, "crisis-asmatica-pediatrica");
  assert.ok(result.results[0].citation.includes("aprobado 2026-12-09"));
});
