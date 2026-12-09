// Pruebas unitarias de core/ra-nom151-1.0.js (Fase 4: sello SHA-256, cadena append-only y firma ECDSA P-256)
// Correr: node --test pruebas/ra-nom151-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-nom151-1.0.js"), "utf8");

function loadNom151() {
  const store = new Map();
  let writes = 0;
  const ls = {
    get length() { return store.size; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    _writes: () => writes
  };
  const win = { crypto: globalThis.crypto, TextEncoder, btoa, atob, localStorage: ls };
  const ctx = vm.createContext({
    window: win, globalThis: win, crypto: globalThis.crypto, TextEncoder,
    btoa, atob, localStorage: ls, Uint8Array, Array, Object, String, Number, Math, Date, Promise, JSON, RegExp, Error, isFinite
  });
  vm.runInContext(SRC, ctx);
  return { RANom151: win.RANom151, ls };
}

test("1. sintaxis ES5 estricta, cero red/URLs/dialogos ni escrituras al cargar", () => {
  const clean = SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML|localStorage/.test(SRC), "sin red, URLs, dialogos ni localStorage");
  const { RANom151, ls } = loadNom151();
  const J = (x) => JSON.parse(JSON.stringify(x));
  assert.equal(RANom151.version, "1.0.0");
  assert.equal(ls._writes(), 0);
  assert.deepEqual(J(RANom151.selfTest().filter((x) => !x.pass)), []);
});

test("2. selfTestAsync (4/4): sello SHA-256, adenda no destructiva, deteccion de alteracion y firma ECDSA", async () => {
  const { RANom151 } = loadNom151();
  const J = (x) => JSON.parse(JSON.stringify(x));
  const res = await RANom151.selfTestAsync();
  assert.equal(res.length, 4);
  assert.deepEqual(J(res.filter((x) => !x.pass)), []);
});

test("3. cadena inmutable: canonicalizacion independiente de orden de llaves, rechazo de documento alterado y payload libre de PII", async () => {
  const { RANom151 } = loadNom151();
  const docA = { id: "nota-1", tipo: "evolucion", diagnostico: "Fractura de radio distal", pesoKg: 70 };
  const docB = { pesoKg: 70, diagnostico: "Fractura de radio distal", tipo: "evolucion", id: "nota-1" };
  const snapOrig = JSON.stringify(docA);

  const hA = await RANom151.hashDocument(docA);
  const hB = await RANom151.hashDocument(docB);
  assert.equal(hA.docHash, hB.docHash, "mismo contenido con distinto orden de llaves debe producir igual SHA-256");

  const rootSeal = await RANom151.createImmutableSeal(docA, { docId: "nota-1", docType: "nota", issuedAt: "2026-12-09T10:00:00.000Z" });
  const add1 = await RANom151.appendAddendum(docA, [rootSeal], "Control radiografico satisfactorio.", { autor: "Dr. Garduno", issuedAt: "2026-12-09T11:00:00.000Z" });
  const add2 = await RANom151.appendAddendum(docA, add1.chain, "Egreso con cita en 7 dias.", { autor: "Dr. Garduno", issuedAt: "2026-12-09T12:00:00.000Z" });

  assert.equal(JSON.stringify(docA), snapOrig, "appendAddendum nunca muta el documento original");
  assert.equal(add2.chain.length, 3);
  assert.equal(add2.chain[1].prevHash, add2.chain[0].chainHash);
  assert.equal(add2.chain[2].prevHash, add2.chain[1].chainHash);

  const ok = await RANom151.verifyChain(docA, add2.chain, [add1.addendumPayload, add2.addendumPayload]);
  assert.equal(ok.ok, true);

  // Si se altera una adenda sin actualizar el hash, verifyChain falla cerrado
  const fakeAdd1 = JSON.parse(JSON.stringify(add1.addendumPayload));
  fakeAdd1.texto = "Texto alterado";
  const badAdd = await RANom151.verifyChain(docA, add2.chain, [fakeAdd1, add2.addendumPayload]);
  assert.equal(badAdd.ok, false);
  assert.ok(badAdd.errors.some((e) => /Adenda 1 fue alterada/.test(e)));

  const anchor = RANom151.buildAnchorPayload(add2.entry);
  assert.deepEqual(Object.keys(anchor).sort(), ["chainHash", "docHash", "docId", "docType", "prevHash"]);
});
