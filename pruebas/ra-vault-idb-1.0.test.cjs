// Pruebas unitarias de core/ra-vault-idb-1.0.js (Boveda granular IndexedDB AES-GCM + WebAuthn PRF)
// Correr: node --test pruebas/ra-vault-idb-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const CORE_PATH = path.resolve(__dirname, "..", "core", "ra-vault-idb-1.0.js");
const src = fs.readFileSync(CORE_PATH, "utf8");

function createMockStorage(initial = {}) {
  const store = new Map(Object.entries(initial));
  let writes = 0;
  return {
    get length() { return store.size; },
    key(i) { return Array.from(store.keys())[i] || null; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    removeItem(k) { store.delete(k); },
    _writes() { return writes; }
  };
}

function loadIsolated(initialLs = {}) {
  const ls = createMockStorage(initialLs);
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
    ArrayBuffer,
    Array,
    Object,
    String,
    Number,
    Math,
    Date,
    Promise,
    JSON,
    RegExp,
    Error
  });
  vm.runInContext(src, ctx);
  return { api: win.RAVaultIDB, ls };
}

test("1. sintaxis ES5 estricta, cero red/URLs/dialogos ni escrituras en localStorage al cargar", () => {
  const clean = src.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML/.test(src), "cero red, URLs o dialogos");
  const { api, ls } = loadIsolated();
  assert.equal(api.version, "1.0.0");
  assert.equal(ls._writes(), 0);
});

test("2. boveda granular put/get/list/delete sin PII en claro y rechazo ante manipulacion", async () => {
  const { api } = loadIsolated();
  const rawDek = globalThis.crypto.getRandomValues(new Uint8Array(32));
  const dek = await api.importDekKey(rawDek, "v_test_idb");
  const mem = api.createMemoryAdapter();
  const vault = api.createVault({ storage: mem });

  const secretNote = { paciente: "Juan Perez Gomez", dx: "Diabetes tipo 2", tas: 138 };
  const sealed = await vault.putRecord("clinico_local", "nota_1", secretNote, dek);
  assert.ok(sealed.ct && !JSON.stringify(sealed).includes("Juan Perez") && !JSON.stringify(sealed).includes("Diabetes"));

  const rawStored = await mem.getRecord("clinico_local::nota_1");
  assert.ok(rawStored && !JSON.stringify(rawStored).includes("Juan Perez"));

  const opened = await vault.getRecord("clinico_local", "nota_1", dek);
  assert.deepEqual(opened.payload, secretNote);

  const list = await vault.listRecords("clinico_local", dek);
  assert.equal(list.length, 1);
  assert.equal(list[0].id, "nota_1");

  // Manipular AAD o ct debe fallar al abrir
  const badRec = JSON.parse(JSON.stringify(rawStored));
  badRec.id = "nota_2";
  await assert.rejects(() => api.openRecord(dek, badRec), /AAD|decrypt/i);

  const stats = await vault.getStats();
  assert.equal(stats.totalRecords, 1);
  assert.equal(stats.collections.clinico_local, 1);

  await vault.deleteRecord("clinico_local", "nota_1");
  const gone = await vault.getRecord("clinico_local", "nota_1", dek);
  assert.equal(gone, null);
});

test("3. migrateFromLocalStorage cifra estudio SM-2 y clinica omitiendo tokens/apikey", async () => {
  const { api, ls } = loadIsolated({
    "ra_v1_enarm_resp": '{"enarm_mi_c001_r1":{"ok":true}}',
    "ra_v1_study_srs": '{"tyo/fractura-cadera":{"rep":2}}',
    "ra_v1_med_nombre": "Dr. Prueba",
    "ra_v1_receta_boveda": '{"ct":"abc"}',
    "ra_v1_proxy_token": "secreto-no-migrar",
    "ra_v1_apikey": "AIza-no-migrar"
  });
  const dek = await api.importDekKey(globalThis.crypto.getRandomValues(new Uint8Array(32)), "v_mig");
  const vault = api.createVault({ storage: api.createMemoryAdapter() });

  const res = await vault.migrateFromLocalStorage(ls, dek, "v_mig");
  assert.equal(res.migrated, 4);
  assert.equal(res.collections.study_sm2, 2);
  assert.equal(res.collections.perfil_compartido, 1);
  assert.equal(res.collections.clinico_local, 1);

  const studyItems = await vault.listRecords("study_sm2", dek);
  assert.equal(studyItems.length, 2);
  assert.equal(await vault.getRecord("perfil_compartido", "ra_v1_proxy_token", dek), null);

  await vault.clearVault();
  const afterClear = await vault.getStats();
  assert.equal(afterClear.totalRecords, 0);
});

test("4. wrapDekWithPrfSecret / unwrapDekWithPrfSecret (HKDF-SHA256) y selfTestAsync", async () => {
  const { api } = loadIsolated();
  const dekRaw = globalThis.crypto.getRandomValues(new Uint8Array(32));
  const prfA = globalThis.crypto.getRandomValues(new Uint8Array(32));
  const prfB = globalThis.crypto.getRandomValues(new Uint8Array(32));

  const wrapped = await api.wrapDekWithPrfSecret(dekRaw, prfA, { credentialId: "cred_prf_1" });
  assert.equal(wrapped.alg, "HKDF-SHA256+AES-256-GCM");

  const unwrapped = await api.unwrapDekWithPrfSecret(wrapped, prfA);
  assert.deepEqual(Array.from(unwrapped), Array.from(dekRaw));

  await assert.rejects(() => api.unwrapDekWithPrfSecret(wrapped, prfB));

  const st = await api.selfTestAsync();
  assert.equal(st.ok, true);
  assert.equal(st.version, "1.0.0");
});
