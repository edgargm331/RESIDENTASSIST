const test = require("node:test");
const assert = require("node:assert/strict");
const { spawnSync } = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

let buildCorpusPromise;
async function builder() {
  if (!buildCorpusPromise) buildCorpusPromise = import("../herramientas/rag/build-study-corpus.mjs");
  return buildCorpusPromise;
}

function fixture(t, mutateTopic) {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "ra-rag-corpus-"));
  t.after(() => fs.rmSync(root, { recursive: true, force: true }));
  fs.mkdirSync(path.join(root, "mi"), { recursive: true });
  fs.writeFileSync(path.join(root, "modulos.json"), JSON.stringify({ esquema: 1, modulos: [
    { id: "mi", nombre: "Medicina Interna", estado: "live" },
    { id: "tyo", nombre: "Traumatología", estado: "pronto" }
  ] }));
  fs.writeFileSync(path.join(root, "mi", "temario.json"), JSON.stringify({ esquema: 1, id: "mi", unidades: [
    { id: "u1", titulo: "Respiratorio", temas: ["asma", "tema-borrador"] }
  ] }));
  const approved = {
    esquema: 1, slug: "asma", titulo: "Asma aguda", anio: "R1", minutos: 20,
    estado: "aprobado", aprobado: "2026-12-09",
    guias: [{ nombre: "GPC de asma, ejemplo", anio: 2024 }],
    resumen: {
      intro: "Resumen aprobado de ejemplo.",
      secciones: [{ titulo: "Evaluación", puntos: ["Valorar gravedad.", "Buscar datos de alarma."] }],
      tabla_rapida: { titulo: "Tratamiento", columnas: ["Escenario", "Acción"], filas: [["Leve", "Tratamiento A"]] },
      perlas: ["Perla aprobada."], banderas_rojas: ["Dato de alarma aprobado."]
    },
    novedades: [{ anio: 2025, texto: "Actualización de ejemplo." }],
    tarjetas: [], preguntas: [], caso: null
  };
  const draft = {
    esquema: 1, slug: "tema-borrador", titulo: "No indexar borrador", estado: "borrador", aprobado: null,
    guias: [], resumen: { intro: "Borrador no debe salir." }
  };
  if (mutateTopic) mutateTopic(approved, draft);
  fs.writeFileSync(path.join(root, "mi", "asma.json"), JSON.stringify(approved, null, 2));
  fs.writeFileSync(path.join(root, "mi", "tema-borrador.json"), JSON.stringify(draft, null, 2));
  return root;
}

test("RAG corpus: incluye solo temas aprobados y conserva citas, punteros y hashes", async (t) => {
  const root = fixture(t);
  const { buildCorpus } = await builder();
  const corpus = buildCorpus(root);
  assert.equal(corpus.corpusVersion, "resident-study-approved-v1");
  assert.equal(corpus.documentCount, 1);
  assert.equal(corpus.excludedUnapproved, 1);
  assert.equal(corpus.documents[0].id, "study:mi:asma");
  assert.equal(corpus.documents[0].approvedOn, "2026-12-09");
  assert.equal(corpus.documents[0].guides[0].name, "GPC de asma, ejemplo");
  assert.equal(corpus.chunks.length, 6);
  assert.ok(corpus.chunks.some((chunk) => chunk.sourcePointer === "/resumen/secciones/0" && chunk.text.includes("Buscar datos de alarma.")));
  assert.ok(corpus.chunks.some((chunk) => chunk.text.includes("Leve | Tratamiento A")));
  assert.ok(corpus.chunks.some((chunk) => /Resident Study · Medicina Interna: Asma aguda — Evaluación \(aprobado 2026-12-09\)/.test(chunk.citation)));
  assert.ok(corpus.chunks.every((chunk) => chunk.sourcePath === "mi/asma.json" && /^[a-f0-9]{64}$/.test(chunk.textSha256)));
  assert.ok(/^[a-f0-9]{64}$/.test(corpus.documents[0].sourceSha256));
  assert.ok(/^[a-f0-9]{64}$/.test(corpus.corpusSha256));
  assert.doesNotMatch(JSON.stringify(corpus), /No indexar borrador|Borrador no debe salir/);
});

test("RAG corpus: la construcción es determinista sin timestamps ni llamadas externas", async (t) => {
  const root = fixture(t);
  const { buildCorpus } = await builder();
  assert.equal(JSON.stringify(buildCorpus(root)), JSON.stringify(buildCorpus(root)));
  const source = fs.readFileSync(path.resolve(__dirname, "..", "herramientas", "rag", "build-study-corpus.mjs"), "utf8");
  assert.doesNotMatch(source, /\bfetch\s*\(|XMLHttpRequest|Date\.now\s*\(/);
});

test("RAG corpus: falla cerrado ante POR PRECISAR, PII y fecha inválida de aprobación", async (t) => {
  const { buildCorpus } = await builder();
  const unresolvedRoot = fixture(t, (topic) => { topic.resumen.secciones[0].puntos[0] = "Dosis POR PRECISAR."; });
  assert.throws(() => buildCorpus(unresolvedRoot), /POR PRECISAR/);

  const piiRoot = fixture(t, (topic) => { topic.resumen.intro = "CURP ABCD000000HDFABC01"; });
  assert.throws(() => buildCorpus(piiRoot), /identificable/);

  const badDateRoot = fixture(t, (topic) => { topic.aprobado = "2026-02-30"; });
  assert.throws(() => buildCorpus(badDateRoot), /fecha válida/);
});

test("RAG corpus: rechaza temarios rotos y estados editoriales desconocidos", async (t) => {
  const { buildCorpus } = await builder();
  const badStateRoot = fixture(t, (topic) => { topic.estado = "publicado"; });
  assert.throws(() => buildCorpus(badStateRoot), /estado editorial inválido/);

  const missingRoot = fixture(t);
  fs.rmSync(path.join(missingRoot, "mi", "asma.json"));
  assert.throws(() => buildCorpus(missingRoot), /No se pudo leer/);
});

test("RAG corpus: CLI requiere destino explícito fuera de las fuentes Study", (t) => {
  const root = fixture(t);
  const script = path.resolve(__dirname, "..", "herramientas", "rag", "build-study-corpus.mjs");
  const result = spawnSync(process.execPath, [script, "--root", root, "--out", path.join(root, "corpus.json")], { encoding: "utf8" });
  assert.equal(result.status, 1);
  assert.match(result.stderr, /fuera de apps\/study\/contenido/);
  assert.equal(fs.existsSync(path.join(root, "corpus.json")), false);
});

test("RAG corpus: artefacto versionado coincide con los 120 temas aprobados actuales", async () => {
  const { buildCorpus } = await builder();
  const repository = path.resolve(__dirname, "..");
  const generated = JSON.parse(fs.readFileSync(path.join(repository, "herramientas", "rag", "corpus-study-approved-v1.json"), "utf8"));
  const current = buildCorpus(path.join(repository, "apps", "study", "contenido"));
  assert.deepEqual(generated, current);
  assert.equal(generated.documentCount, 120);
  assert.equal(generated.excludedUnapproved, 0);
});
