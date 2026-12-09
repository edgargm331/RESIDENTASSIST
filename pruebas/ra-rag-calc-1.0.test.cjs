// Pruebas unitarias de core/ra-rag-calc-1.0.js (Fase 4: 9 calculadoras deterministicas + RAG aprobado trazable)
// Correr: node --test pruebas/ra-rag-calc-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const RAG_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-rag-search-1.0.js"), "utf8");
const CALC_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-rag-calc-1.0.js"), "utf8");
const CORPUS = JSON.parse(fs.readFileSync(path.join(ROOT, "herramientas", "rag", "corpus-study-approved-v1.json"), "utf8"));

function loadRagCalc() {
  const store = new Map();
  let writes = 0;
  const ls = {
    get length() { return store.size; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    _writes: () => writes
  };
  const win = { localStorage: ls };
  const ctx = vm.createContext({
    window: win, globalThis: win, localStorage: ls, Array, Object, String, Number, Math, Date, JSON, RegExp, Error, isFinite
  });
  vm.runInContext(RAG_SRC, ctx);
  vm.runInContext(CALC_SRC, ctx);
  return { RARagSearch: win.RARagSearch, RARagCalc: win.RARagCalc, ls };
}

test("1. sintaxis ES5 estricta, cero red/URLs/dialogos ni escrituras al cargar", () => {
  const clean = CALC_SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML|localStorage/.test(CALC_SRC), "sin red, URLs, dialogos ni localStorage");
  const { RARagCalc, ls } = loadRagCalc();
  const J = (x) => JSON.parse(JSON.stringify(x));
  assert.equal(RARagCalc.version, "1.0.0");
  assert.equal(RARagCalc.listCalculators().length, 9);
  assert.equal(ls._writes(), 0);
  assert.deepEqual(J(RARagCalc.selfTest().filter((x) => !x.pass)), []);
});

test("2. calculadoras canonicas respetan topes y candados de docs/DOSIS-CANONICAS.md", () => {
  const { RARagCalc } = loadRagCalc();

  // IMC y PAM
  const imc = RARagCalc.compute("imc", { pesoKg: 70, tallaCm: 170 });
  assert.equal(imc.valor, 24.2);
  const pam = RARagCalc.compute("pam", { tas: 82, tad: 48 });
  assert.equal(pam.valor, 59);
  assert.equal(pam.critica, true);

  // Anion gap y Osmolaridad
  const ag = RARagCalc.compute("anion_gap", { na: 138, cl: 100, hco3: 14, albumina: 2.0 });
  assert.equal(ag.valor, 24);
  assert.equal(ag.corregido, 29);
  const osm = RARagCalc.compute("osmolaridad", { na: 140, glucosaMgDl: 720, bunMgDl: 28 });
  assert.equal(osm.efectiva, 320);
  assert.equal(osm.valor, 330);

  // Paracetamol pediatrico (< 18a tope min(4000, peso*75)) y adulto hepatopata
  assert.equal(RARagCalc.compute("paracetamol_ped", { pesoKg: 45, edadAnios: 14 }).topeDiaMg, 3375);
  assert.equal(RARagCalc.compute("paracetamol_ped", { pesoKg: 60, edadAnios: 16 }).topeDiaMg, 4000);
  assert.equal(RARagCalc.compute("paracetamol_ped", { pesoKg: 46, edadAnios: 30 }).topeDiaMg, 2000);

  // Amoxicilina OMA: tope 2000 mg/toma y 4000 mg/dia <18a vs 3000 mg/dia adulto
  const amPed = RARagCalc.compute("amoxi_oma_ped", { pesoKg: 50, edadAnios: 12 });
  assert.equal(amPed.porTomaMg, 2000);
  assert.equal(amPed.topeDiaMg, 4000);
  assert.equal(RARagCalc.compute("amoxi_oma_ped", { pesoKg: 70, edadAnios: 30 }).topeDiaMg, 3000);

  // Adrenalina IM: 0.01 mg/kg tope 0.3 mg (<12a) y 0.5 mg (>=12a)
  assert.equal(RARagCalc.compute("adrenalina_anafilaxia", { pesoKg: 18, edadAnios: 5 }).valorMg, 0.18);
  assert.equal(RARagCalc.compute("adrenalina_anafilaxia", { pesoKg: 45, edadAnios: 11 }).valorMg, 0.3);
  assert.equal(RARagCalc.compute("adrenalina_anafilaxia", { pesoKg: 70, edadAnios: 30 }).valorMg, 0.5);

  // Candado K+ en CAD
  assert.equal(RARagCalc.compute("cad_potasio_gate", { kMeqL: 3.1 }).allowInsulin, false);
  assert.equal(RARagCalc.compute("cad_potasio_gate", { kMeqL: 3.5 }).allowInsulin, true);
});

test("3. integracion real con RARagSearch + corpus aprobado: cita trazable, redaccion PII y abstencion fuera de corpus", () => {
  const { RARagCalc } = loadRagCalc();
  const okBundle = RARagCalc.searchAndCompute(
    CORPUS,
    "cetoacidosis diabetica potasio insulina paciente CURP ABCD010203HDFXYZ01 tel 4425062370",
    "cad_potasio_gate",
    { kMeqL: 3.1 }
  );
  assert.equal(okBundle.abstained, false);
  assert.ok(okBundle.citations.length >= 1);
  assert.ok(!/ABCD010203|4425062370/.test(okBundle.prompt), "no debe filtrarse PII en el prompt");
  assert.match(okBundle.prompt, /BLOQUEO DE INSULINA/);
  assert.match(okBundle.prompt, /2026-12-09/);

  const missBundle = RARagCalc.searchAndCompute(CORPUS, "protocolo galactico inexistente xyzzy", null, null);
  assert.equal(missBundle.abstained, true);
  assert.equal(missBundle.citations.length, 0);
  assert.match(missBundle.prompt, /ESTADO DE ABSTENCION/);
});
