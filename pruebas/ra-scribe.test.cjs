// Pruebas unitarias de core/ra-scribe-1.0.js (Escriba clínico, fase E1; DECISIONES-MEDICO filas 77–79)
// Correr: node --test pruebas/ra-scribe.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-scribe-1.0.js"), "utf8");
const CORE = fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8");
const CSS = fs.readFileSync(path.join(ROOT, "core", "ra-scribe-1.0.css"), "utf8");

function mem() {
  const d = {};
  return { getItem: (k) => (k in d ? d[k] : null), setItem: (k, v) => { d[k] = String(v); }, removeItem: (k) => { delete d[k]; }, _d: d };
}
function load(withCore = true) {
  const ctx = { console, JSON, Math, Date, Promise };
  ctx.globalThis = ctx;
  vm.createContext(ctx);
  if (withCore) vm.runInContext(CORE, ctx);
  vm.runInContext(SRC, ctx);
  return ctx.RAScribe;
}
const AD = { specialty: "mg", label: "MG", campos: [{ key: "lateralidad", label: "Lateralidad" }], notas: ["evolucion", "primera_vez"] };
const code = SRC.replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "").replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g, '""');

test("01. ES5 puro, sin URLs, sin diálogos nativos ni innerHTML", () => {
  assert.doesNotMatch(code, /=>/);
  assert.doesNotMatch(code, /\b(let|const|class)\b/);
  assert.doesNotMatch(code, /`/);
  assert.doesNotMatch(SRC, /https?:\/\//);
  assert.doesNotMatch(code, /\b(alert|confirm|prompt)\s*\(/);
  assert.doesNotMatch(code, /innerHTML|insertAdjacentHTML|document\.write/);
});

test("02. sin audio ni grabación (fila 77) y sin localStorage (fila 79)", () => {
  assert.doesNotMatch(code, /MediaRecorder|getUserMedia|AudioContext|indexedDB/i);
  assert.doesNotMatch(code, /localStorage/);
  assert.doesNotMatch(CSS, /url\(|@import/);
});

test("03. autodiagnóstico del núcleo 12/12", () => {
  const r = load().selfTest();
  assert.strictEqual(r.length, 12);
  r.forEach((t) => assert.ok(t.pass, t.name));
});

test("04. sin RACore no arma nada", () => {
  const S = load(false);
  assert.throws(() => S.prepare("FC 80"), /RACore/);
  assert.strictEqual(S.selfTest()[0].pass, false);
});

test("05. nombre conocido sale como iniciales y sigue limpio al volver a revisarlo", () => {
  const S = load();
  const known = { nombre: "Juan", apellidos: ["Pérez López"] };
  const r = S.prepare("Juan Pérez López, 45 años, FC 80, Tel 449 000 0000", { known });
  assert.ok(r.ok);
  assert.doesNotMatch(r.text, /Juan|Pérez|449/);
  assert.ok(S.isClean(r.text, { known }));
  const b = S.buildRequest(r.text, { adapter: S.register("mg", AD), modo: "pase", known });
  assert.doesNotMatch(JSON.stringify(b), /Juan|Pérez|4490000000/);
});

test("06. cuerpo del puente: specialty, task scribe, instrucción y nada de audio/imagen", () => {
  const S = load();
  const b = S.buildRequest("Refiere dolor, FC 80", { adapter: S.register("mg", AD), modo: "consulta", tipoNota: "primera_vez" });
  assert.strictEqual(b.specialty, "mg");
  assert.strictEqual(b.task, "scribe");
  assert.match(b.prompt, /FC 80/);
  assert.match(b.systemInstruction, /\[No referido — verificar\]/);
  assert.match(b.systemInstruction, /primera_vez/);
  assert.ok(!("audio" in b) && !("imageBase64" in b) && !("contents" in b && b.contents));
  assert.throws(() => S.buildRequest("FC 80", { adapter: null }), /adaptador/);
  assert.throws(() => S.buildRequest("", { adapter: "mg" }));
  assert.throws(() => S.systemInstruction("otro", null), /Modo/);
});

test("07. respuesta con texto y bloque ```json se lee; campos de especialidad solo los del adaptador", () => {
  const S = load();
  const ad = S.register("mg", AD);
  const txt = "Aquí está:\n```json\n{\"schema_version\":\"1.0\",\"modo\":\"pase\",\"campos_nom004\":{\"subjetivo\":\"dolor\"},\"campos_especialidad\":{\"lateralidad\":\"DER\",\"intruso\":\"x\"}}\n```";
  const p = S.parseResponse(txt, { adapter: ad });
  assert.ok(p.ok);
  assert.strictEqual(p.data.campos_especialidad.lateralidad, "DER");
  assert.ok(!("intruso" in p.data.campos_especialidad));
  assert.strictEqual(p.data.modo, "pase");
});

test("08. «no referido» en cualquier forma se normaliza", () => {
  const S = load();
  const p = S.parseResponse("{\"campos_nom004\":{\"subjetivo\":\"No referido\",\"objetivo\":\"[no referido en audio — verificar]\",\"pronostico\":\"  \"}}");
  ["subjetivo", "objetivo", "pronostico"].forEach((k) => assert.strictEqual(p.data.campos_nom004[k], S.NO_REF));
});

test("09. candado de cifras: vitales inventados se quitan; dosis nuevas se avisan", () => {
  const S = load();
  const src = "TA 110/70, FC 92, temp 38.5, se inicia paracetamol 1 g";
  const j = { campos_nom004: { signos_vitales: { ta: "110/70", fc: "92", temp: "38,5", spo2: "98%", peso_kg: "72" }, plan_manejo: "paracetamol 1 g c/8 h y ondansetrón 8 mg" } };
  const p = S.parseResponse(JSON.stringify(j), { source: src });
  const sv = p.data.campos_nom004.signos_vitales;
  assert.strictEqual(sv.ta, "110/70");
  assert.strictEqual(sv.fc, "92");
  assert.strictEqual(sv.temp, "38,5");
  assert.strictEqual(sv.spo2, S.NO_REF);
  assert.strictEqual(sv.peso_kg, S.NO_REF);
  assert.ok(p.data.campos_faltantes.includes("SpO₂"));
  assert.ok(p.data.alertas_verificacion.some((a) => a.includes("8 mg")));
  assert.ok(!p.data.alertas_verificacion.some((a) => a.includes("«1 g»")));
});

test("10. textos largos se recortan y los pendientes se limitan a 30", () => {
  const S = load();
  const j = { campos_nom004: { subjetivo: "a".repeat(9000) }, pendientes_guardia: Array.from({ length: 50 }, (_, i) => ({ texto: "p" + i, prioridad: "baja", categoria: "tramite" })) };
  const p = S.parseResponse(JSON.stringify(j));
  assert.strictEqual(p.data.campos_nom004.subjetivo.length, 4000);
  assert.strictEqual(p.data.pendientes_guardia.length, 30);
  assert.strictEqual(S.prepare("x".repeat(12001)).ok, false);
});

test("11. plan de inserción no toca nada y respeta lo ya escrito", () => {
  const S = load();
  const p = S.parseResponse("{\"campos_nom004\":{\"subjetivo\":\"dolor\",\"signos_vitales\":{\"fc\":\"80\"}}}", { source: "FC 80" });
  const pl = S.plan(p.data, { "nom.subjetivo": "s", "sv.fc": "fc", "sv.ta": "ta" }, { s: "nota previa", fc: "" });
  const by = Object.fromEntries(pl.map((x) => [x.origen, x]));
  assert.strictEqual(by["nom.subjetivo"].accion, "confirmar");
  assert.strictEqual(by["nom.subjetivo"].actual, "nota previa");
  assert.strictEqual(by["sv.fc"].accion, "insertar");
  assert.strictEqual(by["sv.ta"].accion, "sin_dato");
  assert.strictEqual(pl.length, 3);
});

test("12. cola sin red: sessionStorage, clave con prefijo, solo texto limpio, se borra", () => {
  const S = load();
  const st = mem();
  assert.strictEqual(S.queue.save("mg", { text: "tel 4490000000" }, { storage: st }), false);
  assert.strictEqual(S.queue.save("mg", { text: "FC 80", modo: "pase" }, { storage: st }), true);
  assert.strictEqual(Object.keys(st._d).join(), "ra_v1_mg_scribe_pend");
  assert.strictEqual(S.queue.load("mg", { storage: st }).text, "FC 80");
  S.queue.clear("mg", { storage: st });
  assert.strictEqual(S.queue.load("mg", { storage: st }), null);
  assert.throws(() => S.pendKey("../x"), /appId/);
});

test("13. pendientes para Entrega de guardia", () => {
  const S = load();
  const p = S.parseResponse("{\"pendientes_guardia\":[{\"texto\":\"Rx de tórax\",\"prioridad\":\"alta\",\"categoria\":\"estudio\"},{\"texto\":\"Avisar a familiar\",\"prioridad\":\"baja\"}]}");
  assert.strictEqual(JSON.stringify(S.handoffLines(p.data)), JSON.stringify(["[ALTA] estudio: Rx de tórax", "[BAJA] Avisar a familiar"]));
});

test("14. núcleo publicado inmutable: sha256 fijado de .js y .css", () => {
  const crypto = require("node:crypto");
  const pins = fs.readFileSync(path.join(__dirname, "ra-scribe-1.0.sha256"), "utf8").trim().split(/\r?\n/).map((l) => l.trim().split(/\s+/));
  assert.strictEqual(pins.length, 2);
  pins.forEach(([h, f]) => assert.strictEqual(crypto.createHash("sha256").update(fs.readFileSync(path.join(ROOT, f), "utf8").replace(/\r\n/g, "\n"), "utf8").digest("hex"), h, f + " cambió: crea ra-scribe-1.1 en lugar de editar la 1.0"));
});
