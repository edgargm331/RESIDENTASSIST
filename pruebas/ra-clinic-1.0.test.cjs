// Pruebas unitarias determinísticas de core/ra-clinic-1.0.js (Fase 3: Clínica multiusuario E2EE ECDH P-256)
// Correr: node --test pruebas/ra-clinic-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const E2EE_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-e2ee-1.0.js"), "utf8");
const CLINIC_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-clinic-1.0.js"), "utf8");

function loadClinic() {
  const store = new Map();
  let writes = 0;
  const ls = {
    get length() { return store.size; },
    key(i) { return Array.from(store.keys())[i] || null; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    removeItem(k) { store.delete(k); },
    _writes: () => writes
  };
  const win = { crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, localStorage: ls };
  const ctx = vm.createContext({
    window: win, globalThis: win, crypto: globalThis.crypto, TextEncoder, TextDecoder,
    btoa, atob, localStorage: ls, Uint8Array, Array, Object, String, Number, Math, Date, Promise, JSON, isFinite
  });
  vm.runInContext(E2EE_SRC, ctx);
  vm.runInContext(CLINIC_SRC, ctx);
  return { RAE2EE: win.RAE2EE, RAClinic: win.RAClinic, ls };
}

test("1. sintaxis ES5 estricta, cero red/URLs, cero diálogos ni escritura localStorage", () => {
  const clean = CLINIC_SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean));
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML/.test(CLINIC_SRC));
  const { RAClinic, ls } = loadClinic();
  const J = (x) => JSON.parse(JSON.stringify(x));
  assert.equal(RAClinic.version, "1.0.0");
  assert.equal(ls._writes(), 0);
  assert.deepEqual(J(RAClinic.selfTest().filter((x) => !x.pass)), []);
});

test("2. selfTestAsync (3/3): titular envuelve DEK por ECDH P-256 para asociado y bloquea recepción", async () => {
  const { RAClinic } = loadClinic();
  const J = (x) => JSON.parse(JSON.stringify(x));
  const res = await RAClinic.selfTestAsync();
  assert.equal(res.length, 3);
  assert.deepEqual(J(res.filter((x) => !x.pass)), []);
});

test("3. llave privada ECDH protegida por DEK personal, re-envoltura y aislamiento tras rotación", async () => {
  const { RAE2EE, RAClinic } = loadClinic();
  const bTit = await RAE2EE.createKeyBundle("FraseTitular2026!", { iter: 100000 });
  const kpTit = await RAClinic.generateIdentityKeyPair();
  const kpAsoc = await RAClinic.generateIdentityKeyPair();
  const kpRec = await RAClinic.generateIdentityKeyPair();

  const wPriv = await RAClinic.wrapPrivateKeyWithDek(bTit.dek, kpTit.privJwk);
  const unwrappedPriv = await RAClinic.unwrapPrivateKeyWithDek(bTit.dek, wPriv);
  assert.equal(unwrappedPriv.d, kpTit.privJwk.d);

  const cKey1 = await RAClinic.createClinicKey("cln_1", 1);
  const wrapOwner1 = await cKey1.wrapForMember(unwrappedPriv, kpTit.pubJwk, kpTit.pubJwk, "titular");
  cKey1.zero();

  const wrapAsoc = await RAClinic.rewrapClinicKeyForMember(wrapOwner1, unwrappedPriv, kpTit.pubJwk, kpAsoc.pubJwk, "cln_1", "asociado");
  const asocDek = await RAClinic.unwrapClinicDek(wrapAsoc, kpAsoc.privJwk, "cln_1");
  const env = await RAClinic.sealClinicRecord(asocDek, { collection: "expediente_receta", id: "e1", rev: 1, deviceId: "d1" }, { nota: "Evolución clínica E2EE" });

  // Recepción jamás puede envolver llave ni con rewrap
  await assert.rejects(() => RAClinic.rewrapClinicKeyForMember(wrapOwner1, unwrappedPriv, kpTit.pubJwk, kpRec.pubJwk, "cln_1", "recepcion"), /recepcion/);

  // Rotación v2: nuevo DEK no descifra sobres viejos ni la llave v1 descifra sobres v2
  const cKey2 = await RAClinic.createClinicKey("cln_1", 2);
  const envV2 = await RAClinic.sealClinicRecord(cKey2.dek, { collection: "expediente_receta", id: "e2", rev: 1, deviceId: "d1" }, { nota: "Solo v2" });
  cKey2.zero();
  await assert.rejects(() => RAClinic.openClinicRecord(asocDek, envV2));
  const openedV1 = await RAClinic.openClinicRecord(asocDek, env);
  assert.equal(openedV1.payload.nota, "Evolución clínica E2EE");
});
