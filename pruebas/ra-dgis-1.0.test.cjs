// Pruebas unitarias determinísticas de core/ra-dgis-1.0.js (Fase 3: CIE-9-MC, CLUES, CNIS offline)
// Correr: node --test pruebas/ra-dgis-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-dgis-1.0.js"), "utf8");

function loadDgis() {
  const win = {};
  const ctx = vm.createContext({ window: win, globalThis: win, Array, Object, String, Number, RegExp });
  vm.runInContext(SRC, ctx);
  return win.RADGIS;
}

test("1. sintaxis ES5 estricta, cero red/URLs, cero diálogos ni HTML", () => {
  const clean = SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean));
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML|localStorage/.test(SRC));
  const api = loadDgis();
  const J = (x) => JSON.parse(JSON.stringify(x));
  assert.equal(api.version, "1.0.0");
  assert.deepEqual(J(api.selfTest().filter((x) => !x.pass)), []);
});

test("2. catálogos DGIS CIE-9-MC, CLUES y CNIS resuelven consultas offline", () => {
  const api = loadDgis();
  const apend = api.searchCie9("apendicectomia");
  assert.ok(apend.some((x) => x.codigo === "47.01"));
  assert.equal(api.getCie9ByCode("74.1").especialidad, "gyo");

  const cOk = api.parseClues("GTSSA001234");
  assert.equal(cOk.valid, true);
  assert.equal(cOk.entidadNombre, "Guanajuato");
  assert.equal(cOk.institucionCodigo, "SSA");
  assert.equal(api.isValidClues("INVALIDA"), false);

  assert.equal(api.isValidCnisCode("010.000.0104.00"), true);
  assert.equal(api.isValidCnisCode("999.99"), false);
  const enox = api.searchCnis("enoxaparina");
  assert.ok(enox.some((x) => x.clave === "010.000.4242.00"));
});
