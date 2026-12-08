// Pruebas unitarias de core/ra-metrics-1.0.js (Fase 1-E Modo A: sin red ni datos de pacientes).
// Correr: node --test pruebas/ra-metrics.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const path = require("path");
const vm = require("node:vm");

const CORE_PATH = path.resolve(__dirname, "..", "core", "ra-metrics-1.0.js");
const src = fs.readFileSync(CORE_PATH, "utf8");

function createMockStorage() {
  const store = new Map();
  let writesOnLoadCheck = 0;
  return {
    get length() { return store.size; },
    key(i) { return Array.from(store.keys())[i] || null; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writesOnLoadCheck++; store.set(k, String(v)); },
    removeItem(k) { store.delete(k); },
    _keys() { return Array.from(store.keys()); },
    _writes() { return writesOnLoadCheck; }
  };
}

function loadIsolated() {
  const ls = createMockStorage();
  const win = { localStorage: ls };
  const ctx = vm.createContext({ window: win, localStorage: ls, Date, Number, String, Boolean, Math, Object, Array, JSON, isFinite, isNaN });
  vm.runInContext(src, ctx);
  return { api: win.RAMetrics, ls };
}

test("1. sintaxis ES5 pura, cero red, cero diálogos nativos, cero HTML directo y cero URLs externas", () => {
  const sinComentarios = src.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(sinComentarios), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML/.test(src), "no debe usar red ni diálogos ni innerHTML");
});

test("2. cargar ra-metrics-1.0.js en contexto aislado no escribe en localStorage e inicia apagado", () => {
  const { api, ls } = loadIsolated();
  assert.ok(api && api.version === "1.0.0");
  assert.strictEqual(ls._writes(), 0);
  assert.strictEqual(ls._keys().length, 0);
  assert.strictEqual(api.isEnabled(), false);
});

test("3. opt-in estricto: bloquea grabaciones mientras está apagado y las habilita con setEnabled(true)", () => {
  const { api, ls } = loadIsolated();
  assert.strictEqual(api.recordApp("mg", new Date(2026, 11, 8)), false);
  assert.strictEqual(api.recordEvent("scribe", "audio_whisper", 1, new Date(2026, 11, 8)), false);
  assert.strictEqual(api.recordFeedback({ tiempo_min: 20, notas_sin_error: 4, bugs: 0 }, new Date(2026, 11, 8)), false);
  assert.strictEqual(ls.getItem(api.KEY_DATA), null);

  api.setEnabled(true);
  assert.strictEqual(api.isEnabled(), true);
  assert.strictEqual(api.recordApp("mg", new Date(2026, 11, 8)), true);
  assert.strictEqual(api.recordEvent("scribe", "audio_whisper", 2, new Date(2026, 11, 8)), true);
  const st = api.read();
  assert.strictEqual(st.apps.mg, 1);
  assert.strictEqual(st.scribe.audio_whisper, 2);
});

test("4. isoWeek y regla de usuario activo semanal (días >= 2 o acciones >= 3)", () => {
  const { api } = loadIsolated();
  assert.strictEqual(api.isoWeek(new Date(2026, 0, 1)), "2026-W01");
  assert.strictEqual(api.isoWeek(new Date(2026, 11, 8)), "2026-W50");
  assert.strictEqual(api.isActiveWeek({ days: ["2026-12-08"], actions: 2 }), false);
  assert.strictEqual(api.isActiveWeek({ days: ["2026-12-07", "2026-12-08"], actions: 2 }), true);
  assert.strictEqual(api.isActiveWeek({ days: ["2026-12-08"], actions: 3 }), true);
});

test("5. candado anti-PII: rechaza slugs/categorías inválidas, elimina texto libre en feedback y resume días sin fechas", () => {
  const { api } = loadIsolated();
  api.setEnabled(true);
  assert.strictEqual(api.recordApp("Paciente Juan Perez", new Date(2026, 11, 8)), false);
  assert.strictEqual(api.recordEvent("clinico", "diagnostico", 1), false);
  assert.strictEqual(api.recordFeedback({ semana: "no-iso", tiempo_min: 10 }), false);
  assert.strictEqual(api.recordFeedback({
    semana: "2026-W50",
    tiempo_min: 35,
    notas_sin_error: 8,
    bugs: 0,
    comentario: "Paciente con CURP ABCD900101HDF"
  }), true);
  api.recordApp("mg", new Date(2026, 11, 8));
  api.recordApp("enarm", new Date(2026, 11, 9));
  const sum = api.buildSummary(new Date(2026, 11, 9));
  const rawJson = JSON.stringify(sum);
  assert.ok(!/Juan|CURP|ABCD|2026-12-08|comentario/.test(rawJson));
  assert.strictEqual(sum.semanas["2026-W50"].dias_distintos, 2);
  assert.strictEqual(sum.semanas["2026-W50"].activo, true);
  assert.strictEqual(sum.feedback[0].tiempo_min, 35);
});

test("6. reset limpia ra_v1_metrics_v1 y selfTest interno pasa 10/10 restaurando el estado previo", () => {
  const { api, ls } = loadIsolated();
  api.setEnabled(true);
  api.recordApp("cx", new Date(2026, 11, 8));
  const prev = ls.getItem(api.KEY_DATA);
  const stRes = api.selfTest();
  assert.strictEqual(stRes.length, 10);
  assert.ok(stRes.every((x) => x.pass === true), JSON.stringify(stRes));
  assert.strictEqual(ls.getItem(api.KEY_DATA), prev);
  assert.strictEqual(api.reset(), true);
  assert.strictEqual(ls.getItem(api.KEY_DATA), null);
});
