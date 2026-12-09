// Pruebas unitarias determinísticas de core/ra-e2ee-1.0.js (Hito 2.1 Fase 2)
// Correr: node --test pruebas/ra-e2ee-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const CORE_PATH = path.resolve(__dirname, "..", "core", "ra-e2ee-1.0.js");
const src = fs.readFileSync(CORE_PATH, "utf8");

function createMockStorage() {
  const store = new Map();
  let writes = 0;
  return {
    get length() { return store.size; },
    key(i) { return Array.from(store.keys())[i] || null; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    removeItem(k) { store.delete(k); },
    _writes() { return writes; },
    _keys() { return Array.from(store.keys()); }
  };
}

function loadIsolated() {
  const ls = createMockStorage();
  const win = {
    crypto: globalThis.crypto,
    TextEncoder,
    TextDecoder,
    btoa,
    atob,
    localStorage: ls
  };
  const ctx = vm.createContext({
    window: win,
    globalThis: win,
    crypto: globalThis.crypto,
    TextEncoder,
    TextDecoder,
    btoa,
    atob,
    localStorage: ls,
    Uint8Array,
    Array,
    Object,
    String,
    Number,
    Math,
    Date,
    Promise,
    JSON,
    isFinite
  });
  vm.runInContext(src, ctx);
  return { api: win.RAE2EE, ls };
}

test("1. sintaxis ES5 estricta, cero red/URLs, cero diálogos, cero innerHTML ni escritura en localStorage al cargar", () => {
  const clean = src.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML/.test(src), "cero red, dialogos o HTML directo");
  const { api, ls } = loadIsolated();
  assert.equal(api.version, "1.0.0");
  assert.equal(ls._writes(), 0);
  assert.equal(ls._keys().length, 0);
});

test("2. selfTest síncrono (6/6) y selfTestAsync (5/5) pasan al 100 %", async () => {
  const { api } = loadIsolated();
  const J = (x) => JSON.parse(JSON.stringify(x));
  const syncRes = api.selfTest();
  assert.equal(syncRes.length, 6);
  assert.deepEqual(J(syncRes.filter((x) => !x.pass)), []);

  const asyncRes = await api.selfTestAsync();
  assert.equal(asyncRes.length, 5);
  assert.deepEqual(J(asyncRes.filter((x) => !x.pass)), []);
});

test("3. flujo completo DEK/KEK: frase maestra, código de 24 caracteres, PRF Passkey y rotación sin re-cifrar", async () => {
  const { api } = loadIsolated();
  const created = await api.createKeyBundle("MiFraseSegura#2026", { iter: 100000 });
  assert.equal(created.bundle.v, 1);
  assert.equal(created.recoveryRaw.length, 24);
  assert.match(created.recoveryCode, /^[A-Z0-9]{4}(-[A-Z0-9]{4}){5}$/);

  const payload = { id: "nota_1", texto: "Paciente demo con fractura de radio distal" };
  const env = await api.sealRecord(created.dek, { collection: "expediente_receta", id: "nota_1", rev: 1, deviceId: "tel_1" }, payload);
  assert.equal(env.collection, "expediente_receta");
  assert.match(env.hashCt, /^[a-f0-9]{64}$/);
  assert.ok(!env.ct.includes("fractura"));

  // Desbloqueo con frase incorrecta falla cerrado
  await assert.rejects(() => api.unlockWithPassphrase(created.bundle, "FraseEquivocada99"));

  // Desbloqueo con PRF de Passkey
  const fakePrf = globalThis.crypto.getRandomValues(new Uint8Array(32));
  const withPrf = await api.wrapWithPrf(created.bundle, "pass", "MiFraseSegura#2026", fakePrf);
  const dekPrf = await api.unlockWithPrf(withPrf, fakePrf);
  const openedPrf = await api.openRecord(dekPrf, env);
  assert.deepEqual(openedPrf.payload, payload);

  // Rotar frase usando el código de recuperación sin re-cifrar registros
  const rotated = await api.rotatePassphrase(withPrf, "rec", created.recoveryCode, "NuevaFraseLarga#2027", { iter: 100000 });
  assert.equal(rotated.bundle.keyVersion, 2);
  await assert.rejects(() => api.unlockWithPassphrase(rotated.bundle, "MiFraseSegura#2026"));
  const dekNew = await api.unlockWithPassphrase(rotated.bundle, "NuevaFraseLarga#2027");
  const openedNew = await api.openRecord(dekNew, env);
  assert.deepEqual(openedNew.payload, payload);
});

test("4. manipulación de AAD / vaultId / rev falla cerrado antes de aceptar datos", async () => {
  const { api } = loadIsolated();
  const a = await api.createKeyBundle("BovedaUno2026!", { iter: 100000 });
  const b = await api.createKeyBundle("BovedaDos2026!", { iter: 100000 });
  const env = await api.sealRecord(a.dek, { collection: "hc", id: "hc_1", rev: 1, deviceId: "d1" }, { dx: "E11.9" });

  await assert.rejects(() => api.openRecord(b.dek, env));
  const modCol = Object.assign({}, env, { collection: "fichas" });
  await assert.rejects(() => api.openRecord(a.dek, modCol));
  const modAad = Object.assign({}, env, { aad: "ra-e2ee:otra:hc:hc_1:v1" });
  await assert.rejects(() => api.openRecord(a.dek, modAad));
});

test("5. política anti-fuga de secretos y resolución de conflictos determinística sin pérdida", () => {
  const { api } = loadIsolated();
  const forbidden = ["ra_v1_proxy_token", "ra_v1_apikey", "ra_v1_scribe_audio", "ra_v1_cloud_url", "tyo_proxy_token", "ra_v1_sync_cursor", "otra_clave"];
  for (const k of forbidden) assert.equal(api.isForbiddenSyncKey(k), true, k);
  const allowed = ["ra_v1_mg_fichas", "ra_v1_receta_pacientes", "ra_v1_study_srs", "tyo_fichas_v2", "anest_hc"];
  for (const k of allowed) assert.equal(api.isForbiddenSyncKey(k), false, k);

  const localRec = { updatedAtMs: 2000, data: { nota: "local mas nueva" } };
  const remoteRec = { updatedAtMs: 1000, data: { nota: "remota previa" } };
  const merged = api.mergeRecord(localRec, remoteRec);
  assert.equal(merged.data.nota, "local mas nueva");
  assert.equal(merged._conflicts.length, 1);
  assert.equal(merged._conflicts[0].data.nota, "remota previa");
});
