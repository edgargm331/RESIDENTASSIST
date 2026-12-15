// Pruebas unitarias de core/ra-copiloto-1.0.js (Copiloto clínico sin identificadores; Plan Consultorio paso 5, docs/PLAN-COPILOTO.md)
// Correr: node --test pruebas/ra-copiloto-1.0.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-copiloto-1.0.js"), "utf8");
const CORE = fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8");

function load(withCore = true) {
  const ctx = { console, JSON, Math, Date, Promise, Array, Object, String, RegExp };
  ctx.globalThis = ctx;
  ctx.window = ctx;
  vm.createContext(ctx);
  if (withCore) vm.runInContext(CORE, ctx);
  vm.runInContext(SRC, ctx);
  return { C: ctx.RACopiloto, RACore: ctx.RACore };
}
const code = SRC.replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "").replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g, '""');

test("01. ES5 puro, sin URLs, sin diálogos nativos, sin innerHTML ni almacenamiento", () => {
  assert.doesNotMatch(code, /=>/);
  assert.doesNotMatch(code, /\b(let|const|class)\b/);
  assert.doesNotMatch(code, /`/);
  assert.doesNotMatch(SRC, /https?:\/\//);
  assert.doesNotMatch(code, /\b(alert|confirm|prompt)\s*\(/);
  assert.doesNotMatch(code, /innerHTML|insertAdjacentHTML|document\.write/);
  assert.doesNotMatch(code, /localStorage|sessionStorage|indexedDB/);
});

test("02. autodiagnóstico del núcleo pasa 6/6 con RACore 1.2", () => {
  const { C, RACore } = load();
  assert.strictEqual(C.version, "1.0.0");
  const r = C.selfTest(RACore);
  assert.strictEqual(r.length, 6);
  r.forEach((t) => assert.ok(t.pass, t.name));
});

test("03. sin RACore no hay limpieza y no se arma ningún cuerpo", () => {
  const { C } = load(false);
  assert.throws(() => C.prepare("pregunta"), /RACore 1\.2/);
  assert.throws(() => C.buildRequest("pregunta"), /RACore 1\.2/);
  assert.strictEqual(C.selfTest()[0].pass, false);
});

test("04. limpieza: nombre etiquetado, CURP, teléfono, correo y expediente no viajan; vacío y largo se bloquean", () => {
  const { C } = load();
  const r = C.prepare("Paciente: José Pérez López, CURP XEXX010101HNEXXXA4, tel 449 000 0000, correo a@ejemplo.invalid, Exp. A-12345. ¿Tratamiento de faringoamigdalitis estreptocócica?");
  assert.strictEqual(r.ok, true);
  assert.doesNotMatch(r.text, /José|Pérez|XEXX010101|449 000 0000|a@ejemplo|A-12345/);
  assert.ok(r.redactions.length >= 4, "cuenta lo que ocultó");
  assert.strictEqual(C.prepare("   ").ok, false);
  assert.strictEqual(C.prepare("x".repeat(C.MAX_CHARS + 1)).ok, false);
});

test("05. buildRequest: solo texto limpio, cuatro campos y nada de imagen o audio", () => {
  const { C } = load();
  assert.throws(() => C.buildRequest("CURP XEXX010101HNEXXXA4"), /limpieza/);
  const b = C.buildRequest("¿Interacción de warfarina con trimetoprim-sulfametoxazol?");
  assert.deepStrictEqual(Object.keys(b).sort(), ["prompt", "specialty", "systemInstruction", "task"]);
  assert.strictEqual(b.task, "copiloto");
  assert.strictEqual(b.specialty, "mg");
  assert.match(b.prompt, /sin datos identificables/);
  assert.doesNotMatch(JSON.stringify(b), /inlineData|audioBase64|imageBase64/);
  assert.strictEqual(C.buildRequest("¿Dosis de paracetamol?", { specialty: "pediatria" }).specialty, "pediatria");
});

test("06. instrucción: guías con año, POR PRECISAR, dosis máxima con ajuste y cierre fijo", () => {
  const { C } = load();
  const s = C.systemInstruction();
  assert.match(s, /cítalas con nombre y año/);
  assert.match(s, /POR PRECISAR/);
  assert.match(s, /dosis máxima y el ajuste renal o pediátrico/);
  assert.match(s, /aprobados en las apps de Resident Assist mandan/);
  assert.ok(s.endsWith("«" + C.CIERRE + "»"));
});

test("07. respuesta del puente: text, candidates, recorte y vacía", () => {
  const { C } = load();
  assert.strictEqual(C.parseResponse({ ok: true, text: "Viñeta 1" }).text, "Viñeta 1");
  assert.strictEqual(C.parseResponse({ candidates: [{ content: { parts: [{ text: "A" }, { text: "B" }] } }] }).text, "AB");
  assert.strictEqual(C.parseResponse("texto directo").text, "texto directo");
  assert.strictEqual(C.parseResponse({ text: "  " }).ok, false);
  assert.strictEqual(C.parseResponse(null).ok, false);
  assert.ok(C.parseResponse({ text: "x".repeat(9000) }).text.length <= 8001);
});
