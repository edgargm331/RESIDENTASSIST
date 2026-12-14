const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const source = fs.readFileSync(path.resolve(__dirname, "..", "core", "ra-fhir-r4-1.0.js"), "utf8");
function load() {
  const window = {};
  vm.runInNewContext(source, { window, Math, Date, Number, String, Boolean, Object, Array, JSON, isFinite, RegExp, Error });
  return window.RAFhirR4;
}
const note = () => ({
  formato: "ra-nota", estado: "emitida", folio: "N-000042", creada: "2026-12-09T12:30:00.000Z", tipo: "Consulta externa",
  paciente: { nombres: "Ana <script>", apellidos: "Ruiz", sexo: "F", fechaNacimiento: "1980-02-03" },
  medico: { nombre: "Dra. Ejemplo", cedula: "1234567" }, motivo: "Cefalea", subjetivo: "Dolor pulsátil", exploracion: "Sin focalización",
  diagnostico: "Migraña", cie10: "G43.9", plan: "Seguimiento", pronostico: "Bueno",
  signos: { ta: "120/80", fc: "72", fr: "16", temp: "36.5", sat: "98", peso: "60", talla: "160", glu: "90" }
});

test("FHIR R4: ES5, módulo puro local sin red, DOM ni almacenamiento", () => {
  const stripped = source.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "").replace(/(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')/g, '""');
  assert.doesNotMatch(stripped, /=>|\b(let|const|class)\s|\basync\b|\bawait\b/);
  assert.doesNotMatch(source, /\bfetch\s*\(|XMLHttpRequest|localStorage|sessionStorage|document\.(?:querySelector|createElement)/);
  const api = load();
  assert.equal(api.VERSION, "1.0.1");
});

test("FHIR R4: produce documento con Composition primero y referencias incluidas", () => {
  const api = load();
  const bundle = api.buildDocument(note());
  assert.equal(bundle.resourceType, "Bundle");
  assert.equal(bundle.type, "document");
  assert.equal(bundle.entry[0].resource.resourceType, "Composition");
  assert.equal(api.validateDocument(bundle).ok, true);
  assert.ok(bundle.entry.some((e) => e.resource.resourceType === "Patient" && e.resource.birthDate === "1980-02-03"));
  assert.ok(bundle.entry.some((e) => e.resource.resourceType === "Condition" && e.resource.code.coding[0].code === "G43.9"));
  const observations = bundle.entry.filter((e) => e.resource.resourceType === "Observation");
  assert.equal(observations.length, 8);
  const bloodPressure = observations.find((o) => o.resource.code.coding[0].code === "85354-9").resource;
  assert.equal(bloodPressure.component.length, 2);
  assert.equal(bloodPressure.component[0].code.coding[0].code, "8480-6");
  assert.equal(bloodPressure.component[1].code.coding[0].code, "8462-4");
  const narrative = bundle.entry[0].resource.section.find((s) => s.text)?.text.div || "";
  assert.ok(!narrative.includes("<script>"));
});

test("FHIR R4: rejects draft, invalid date, missing clinician, and dangling references", () => {
  const api = load();
  assert.throws(() => api.buildDocument({ ...note(), estado: "borrador" }), /emitida/);
  assert.throws(() => api.buildDocument({ ...note(), creada: "ayer" }), /fecha/);
  assert.throws(() => api.buildDocument({ ...note(), medico: {} }), /profesional/);
  const bundle = api.buildDocument(note());
  bundle.entry[0].resource.author[0].reference = "urn:uuid:00000000-0000-4000-8000-000000000000";
  assert.equal(api.validateDocument(bundle).ok, false);
});

test("FHIR R4: diagnósticos sin código y signos inválidos no se inventan", () => {
  const api = load();
  const n = note(); n.cie10 = ""; n.signos.fc = "no disponible"; n.signos.ta = "120/abc";
  const bundle = api.buildDocument(n);
  assert.equal(bundle.entry.some((e) => e.resource.resourceType === "Condition"), false);
  assert.equal(bundle.entry.filter((e) => e.resource.resourceType === "Observation").length, 6);
  assert.equal(api.validateDocument(bundle).ok, true);
});

test("FHIR R4: Recetario carga el núcleo offline y ofrece exportación solo en notas emitidas", () => {
  const html = fs.readFileSync(path.resolve(__dirname, "..", "apps", "receta", "index.html"), "utf8");
  const sw = fs.readFileSync(path.resolve(__dirname, "..", "apps", "receta", "sw.js"), "utf8");
  assert.match(html, /<script src="\.\.\/\.\.\/core\/ra-fhir-r4-1\.0\.js"><\/script>/);
  assert.match(html, /js-h-fhir/);
  assert.match(html, /function downloadNotaFhir\(nota\)/);
  assert.match(html, /application\/fhir\+json/);
  assert.match(sw, /receta-assist-v1\.(3[3-9]|[4-9]\d)/);
  assert.match(sw, /\.\.\/\.\.\/core\/ra-fhir-r4-1\.0\.js/);
});
