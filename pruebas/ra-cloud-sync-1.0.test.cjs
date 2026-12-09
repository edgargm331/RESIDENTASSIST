// Pruebas unitarias e integración cliente-nube de core/ra-cloud-1.0.js + core/ra-sync-1.0.js (Hitos 2.1–2.4)
// Correr: node --test pruebas/ra-cloud-sync-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { pathToFileURL } = require("node:url");

const ROOT = path.resolve(__dirname, "..");
const E2EE_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-e2ee-1.0.js"), "utf8");
const CLOUD_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-cloud-1.0.js"), "utf8");
const SYNC_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-sync-1.0.js"), "utf8");
const CLOUD_REPO = path.resolve(ROOT, "..", "residentassist-cloud");

function loadAll({ fetchImpl } = {}) {
  const store = new Map();
  let writes = 0;
  const ls = {
    get length() { return store.size; },
    key(i) { return Array.from(store.keys())[i] || null; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    removeItem(k) { store.delete(k); },
    _writes: () => writes,
    _map: store
  };
  const win = {
    crypto: globalThis.crypto,
    TextEncoder,
    TextDecoder,
    btoa,
    atob,
    AbortController: globalThis.AbortController,
    localStorage: ls,
    fetch: fetchImpl
  };
  const ctx = vm.createContext({
    window: win,
    globalThis: win,
    crypto: globalThis.crypto,
    TextEncoder,
    TextDecoder,
    btoa,
    atob,
    AbortController: globalThis.AbortController,
    localStorage: ls,
    fetch: fetchImpl,
    Uint8Array,
    Array,
    Object,
    String,
    Number,
    Math,
    Date,
    Promise,
    JSON,
    RegExp,
    Error,
    encodeURIComponent,
    setTimeout,
    clearTimeout,
    isFinite
  });
  vm.runInContext(E2EE_SRC, ctx);
  vm.runInContext(CLOUD_SRC, ctx);
  vm.runInContext(SYNC_SRC, ctx);
  return { RAE2EE: win.RAE2EE, RACloud: win.RACloud, RASync: win.RASync, ls };
}

function makeWorkerFetch(workerMod, env) {
  let cookieJar = "";
  return async (url, init = {}) => {
    const headers = new Headers(init.headers || {});
    if (cookieJar && !headers.has("Cookie")) headers.set("Cookie", cookieJar);
    const req = new Request(url, { method: init.method || "GET", headers, body: init.body });
    const res = await workerMod.fetch(req, env);
    const sc = res.headers.get("Set-Cookie");
    if (sc) {
      const m = sc.match(/ra_refresh=([^;]+)/);
      if (m) cookieJar = m[1] ? `ra_refresh=${m[1]}` : "";
    }
    return res;
  };
}

test("1. sintaxis ES5 estricta en ra-cloud-1.0.js y ra-sync-1.0.js, cero URLs fijas ni escritura en localStorage al cargar", () => {
  for (const [name, src] of [["ra-cloud-1.0.js", CLOUD_SRC], ["ra-sync-1.0.js", SYNC_SRC]]) {
    const clean = src.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
    assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean), `${name} debe ser ES5 estricto`);
    assert.ok(!/https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML/.test(src), `${name} sin URLs fijas, diálogos o HTML`);
  }
  const { RACloud, RASync, ls } = loadAll();
  const J = (x) => JSON.parse(JSON.stringify(x));
  assert.equal(RACloud.version, "1.0.0");
  assert.equal(RASync.version, "1.0.0");
  assert.equal(ls._writes(), 0);
  assert.deepEqual(J(RACloud.selfTest().filter((x) => !x.pass)), []);
  assert.deepEqual(J(RASync.selfTest().filter((x) => !x.pass)), []);
});

test("2. candado LFPDPPP de RACloud.createPublicBooking bloquea datos clínicos antes de tocar la red", async () => {
  let networkHit = false;
  const { RACloud } = loadAll({
    fetchImpl: async () => { networkHit = true; return new Response("{}", { status: 200 }); }
  });
  const cli = RACloud.createClient({ baseUrl: "https://cloud.residentassist.app" });
  await assert.rejects(
    () => cli.createPublicBooking("dr-demo", { fecha: "2026-12-14", hora: "10:00", patientLabel: "Ana", contactChannel: "ics", consentAccepted: true, diagnostico: "IVU" }),
    /LFPDPPP/
  );
  await assert.rejects(
    () => cli.createPublicBooking("dr-demo", { fecha: "2026-12-14", hora: "10:00", patientLabel: "Ana", contactChannel: "ics", consentAccepted: false }),
    /consentimiento/
  );
  assert.equal(networkHit, false);
});

test("3. integración real E2EE multi-dispositivo (2 dispositivos, código 24 chars, conflicto 409 resuelto y R2 opaco)", async () => {
  assert.ok(fs.existsSync(CLOUD_REPO), "Falta repositorio hermano residentassist-cloud");
  const { default: worker } = await import(pathToFileURL(path.join(CLOUD_REPO, "src", "index.js")).href);
  const { createCloudEnv } = await import(pathToFileURL(path.join(CLOUD_REPO, "test", "mock_env.js")).href);
  const { env, sentOtps } = createCloudEnv({ RP_ID: "residentassist.app" });

  // Dispositivo A
  const devA = loadAll();
  const clientA = devA.RACloud.createClient({
    baseUrl: "https://cloud.residentassist.app",
    deviceId: "iphone_A",
    fetch: makeWorkerFetch(worker, env)
  });
  await clientA.registerStart("doc.e2ee@residentassist.app");
  await clientA.registerVerify("doc.e2ee@residentassist.app", sentOtps[0].code);
  assert.equal(devA.ls._writes(), 0, "tokens nunca van a localStorage");

  const bundleRes = await devA.RAE2EE.createKeyBundle("FraseClinicaMuySegura!1", { iter: 100000 });
  await clientA.uploadKeyBundle(bundleRes.bundle);

  const syncA = devA.RASync.createEngine({ e2ee: devA.RAE2EE, store: devA.RASync.createMemoryStore() });
  const notaSecreta = "PACIENTE CONFIDENCIAL JUAN PEREZ DX FRACTURA MESETA TIBIAL";
  await syncA.enqueue(
    "expediente_receta",
    "exp_1",
    { updatedAtMs: 1000, entries: { ra_v1_receta_notas: notaSecreta, ra_v1_receta_pacientes: "PacienteA" } },
    bundleRes.dek,
    { deviceId: "iphone_A", updatedAtMs: 1000 }
  );
  const resPushA = await syncA.syncNow(clientA, bundleRes.dek, { collections: ["expediente_receta"] });
  assert.equal(resPushA.pushed, 1);

  // Confirmar que R2 guarda únicamente blobs opacos sin texto clínico claro
  const listedR2 = await env.VAULT_R2.list();
  assert.equal(listedR2.objects.length, 1);
  const r2Raw = await (await env.VAULT_R2.get(listedR2.objects[0].key)).text();
  assert.ok(!r2Raw.includes("JUAN PEREZ") && !r2Raw.includes("MESETA TIBIAL"));

  // Dispositivo B recupera usando el código de 24 caracteres sin conocer la frase
  const devB = loadAll();
  const clientB = devB.RACloud.createClient({
    baseUrl: "https://cloud.residentassist.app",
    deviceId: "ipad_B",
    fetch: makeWorkerFetch(worker, env)
  });
  await clientB.loginStart("doc.e2ee@residentassist.app");
  await clientB.loginVerify("doc.e2ee@residentassist.app", sentOtps[sentOtps.length - 1].code);
  const remoteBundleRes = await clientB.fetchKeyBundle();
  const dekB = await devB.RAE2EE.unlockWithRecoveryCode(remoteBundleRes.bundle, bundleRes.recoveryCode);
  const syncB = devB.RASync.createEngine({ e2ee: devB.RAE2EE, store: devB.RASync.createMemoryStore() });

  const appliedB = {};
  const pullB = await syncB.syncNow(clientB, dekB, {
    collections: ["expediente_receta"],
    onRemoteRecord: (opened) => {
      devB.RASync.applySnapshotsToStorage(devB.ls, opened.payload.entries, devB.RAE2EE);
      appliedB[opened.id] = opened.payload;
    }
  });
  assert.equal(pullB.pulled, 1);
  assert.equal(devB.ls.getItem("ra_v1_receta_notas"), notaSecreta);

  // Simular conflicto concurrente: B y A editan offline desde rev-1 antes de sincronizar
  await syncB.enqueue(
    "expediente_receta",
    "exp_1",
    { updatedAtMs: 2000, entries: { ra_v1_receta_notas: notaSecreta, ra_v1_receta_estudios: "EstudioB" } },
    dekB,
    { deviceId: "ipad_B", updatedAtMs: 2000, expectedRev: 1 }
  );
  await syncB.syncNow(clientB, dekB, { collections: ["expediente_receta"] });

  // Dispositivo A cree que sigue en rev 1 y sube nota nueva más reciente -> 409 automático -> fusiona EstudioB + NotaA
  await syncA.enqueue(
    "expediente_receta",
    "exp_1",
    { updatedAtMs: 3000, entries: { ra_v1_receta_notas: "NOTA ACTUALIZADA POR A", ra_v1_receta_pacientes: "PacienteA" } },
    bundleRes.dek,
    { deviceId: "iphone_A", updatedAtMs: 3000, expectedRev: 1 }
  );
  const resConflict = await syncA.syncNow(clientA, bundleRes.dek, { collections: ["expediente_receta"] });
  assert.equal(resConflict.pushed, 1);
  assert.equal(resConflict.conflictsResolved, 1);

  const finalCheck = await clientB.getRecord("expediente_receta", "exp_1");
  const finalOpened = await devB.RAE2EE.openRecord(dekB, finalCheck.envelope);
  assert.equal(finalOpened.rev, 3);
  assert.equal(finalOpened.payload.entries.ra_v1_receta_notas, "NOTA ACTUALIZADA POR A");
  assert.equal(finalOpened.payload.entries.ra_v1_receta_estudios, "EstudioB");
});
