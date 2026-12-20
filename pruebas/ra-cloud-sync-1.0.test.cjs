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
const CLINIC_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-clinic-1.0.js"), "utf8");
const CLOUD_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-cloud-1.0.js"), "utf8");
const SYNC_SRC = fs.readFileSync(path.join(ROOT, "core", "ra-sync-1.0.js"), "utf8");
const CLOUD_REPO = path.resolve(ROOT, "..", "residentassist-cloud");
// En GitHub Actions el repo privado de la nube solo está si existe el secreto CLOUD_REPO_TOKEN; sin él, las pruebas 3 y 4 se saltan.
const SIN_NUBE = fs.existsSync(CLOUD_REPO) ? false : "sin el repo hermano residentassist-cloud (privado)";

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
  vm.runInContext(CLINIC_SRC, ctx);
  vm.runInContext(CLOUD_SRC, ctx);
  vm.runInContext(SYNC_SRC, ctx);
  return { RAE2EE: win.RAE2EE, RAClinic: win.RAClinic, RACloud: win.RACloud, RASync: win.RASync, ls };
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

test("3. integración real E2EE multi-dispositivo (2 dispositivos, código 24 chars, conflicto 409 resuelto y R2 opaco)", { skip: SIN_NUBE }, async () => {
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

test("4. integración Fase 3: Clínica E2EE (titular/asociado/recepción), ARCO y CFDI 4.0 contra residentassist-cloud", { skip: SIN_NUBE }, async () => {
  const { default: worker } = await import(pathToFileURL(path.join(CLOUD_REPO, "src", "index.js")).href);
  const { createCloudEnv } = await import(pathToFileURL(path.join(CLOUD_REPO, "test", "mock_env.js")).href);
  const { env, sentOtps } = createCloudEnv({ RP_ID: "residentassist.app", VAULT_R2: undefined });

  const makeActor = async (email) => {
    const dev = loadAll();
    const cli = dev.RACloud.createClient({
      baseUrl: "https://cloud.residentassist.app",
      deviceId: "dev_" + email.split("@")[0],
      fetch: makeWorkerFetch(worker, env)
    });
    await cli.registerStart(email);
    await cli.registerVerify(email, sentOtps[sentOtps.length - 1].code);
    const bun = await dev.RAE2EE.createKeyBundle("FraseFase3Seguro!", { iter: 100000 });
    await cli.uploadKeyBundle(bun.bundle);
    const kp = await dev.RAClinic.generateIdentityKeyPair();
    const wPriv = await dev.RAClinic.wrapPrivateKeyWithDek(bun.dek, kp.privJwk);
    await cli.publishPublicKey({ pubJwk: kp.pubJwk, wrappedPriv: wPriv, keyId: "kid_" + email.split("@")[0] });
    return { dev, cli, bun, kp };
  };

  const tit = await makeActor("tit.f3@residentassist.app");
  const asoc = await makeActor("asoc.f3@residentassist.app");
  const rec = await makeActor("rec.f3@residentassist.app");

  const cKey = await tit.dev.RAClinic.createClinicKey("cln_temp", 1);
  // Real id se crea en servidor; probamos con ownerKeyWrap vía rotate o creando sin slug
  cKey.zero();
  const created = await tit.cli.createClinic({ name: "Consultorio F3" });
  const clinicId = created.clinic.id;
  const cKeyReal = await tit.dev.RAClinic.createClinicKey(clinicId, 1);

  const asocPub = await tit.cli.fetchPublicKey("asoc.f3@residentassist.app");
  const wrapTit = await cKeyReal.wrapForMember(tit.kp.privJwk, tit.kp.pubJwk, tit.kp.pubJwk, "titular");
  const wrapAsoc = await cKeyReal.wrapForMember(tit.kp.privJwk, tit.kp.pubJwk, asocPub.pubJwk, "asociado");

  await tit.cli.addClinicMember(clinicId, { email: "tit.f3@residentassist.app", role: "titular", keyWrap: wrapTit });
  await tit.cli.addClinicMember(clinicId, { email: "asoc.f3@residentassist.app", role: "asociado", keyWrap: wrapAsoc });
  await tit.cli.addClinicMember(clinicId, { email: "rec.f3@residentassist.app", role: "recepcion" });

  // Recepción bloqueada al pedir keyWrap o sync
  await assert.rejects(() => rec.cli.getClinicKeyWrap(clinicId), (e) => e.status === 403);
  await assert.rejects(() => rec.cli.listClinicChanges(clinicId, "expediente_receta", 0), (e) => e.status === 403);

  // Titular cifra expediente en clínica, asociado descifra
  const sealed = await tit.dev.RAClinic.sealClinicRecord(cKeyReal.dek, { collection: "expediente_receta", id: "px_cln_1", rev: 1, deviceId: "dev_tit" }, { nota: "Expediente compartido E2EE" });
  cKeyReal.zero();
  await tit.cli.putClinicRecord(clinicId, "expediente_receta", "px_cln_1", sealed, 0);

  const asocWrap = await asoc.cli.getClinicKeyWrap(clinicId);
  const asocDek = await asoc.dev.RAClinic.unwrapClinicDek(asocWrap.wrap, asoc.kp.privJwk, clinicId);
  const listAsoc = await asoc.cli.listClinicChanges(clinicId, "expediente_receta", 0);
  const opened = await asoc.dev.RAClinic.openClinicRecord(asocDek, listAsoc.items[0]);
  assert.equal(opened.payload.nota, "Expediente compartido E2EE");

  // ARCO + CFDI cliente bloquea PII local antes de red
  await assert.rejects(() => tit.cli.createArcoRequest({ requestType: "acceso", diagnostico: "Diabetes" }), /LFPDPPP/);
  const arcoExp = await tit.cli.getArcoExport();
  assert.equal(arcoExp.zeroKnowledgeVerified, true);

  await tit.cli.saveCfdiProfile({ rfc: "GAME850101ABC", razonSocial: "Dr. F3", regimenFiscal: "612", codigoPostal: "38800", usoCfdi: "D01" });
  await assert.rejects(() => tit.cli.previewCfdi({ subtotalMxn: 500, cie10: "I10" }), /LFPDPPP/);
  const cfdiPrev = await tit.cli.previewCfdi({ subtotalMxn: 500, receptorRfc: "XAXX010101000" });
  assert.equal(cfdiPrev.cfdiPreview.concepto.objetoImp, "01");
  await assert.rejects(() => tit.cli.timbrarCfdi({}), (e) => e.status === 503);

  // Fase 4 NOM-151: bloqueo cliente si intentan enviar datos clínicos; anclaje por hashes y 503 PSC fail-closed
  await assert.rejects(() => tit.cli.anchorNom151({ docId: "n1", docType: "nota", docHash: "a".repeat(64), nota: "Texto clinico" }), /LFPDPPP/);
  const anchored = await tit.cli.anchorNom151({ docId: "nota-f4-1", docType: "nota", docHash: "a".repeat(64), prevHash: "0".repeat(64), chainHash: "b".repeat(64) });
  assert.equal(anchored.ok, true);
  assert.match(anchored.anchor.folio, /^NOM151-/);
  const anchorsList = await tit.cli.listNom151Anchors("nota-f4-1");
  assert.equal(anchorsList.anchors.length, 1);
  assert.equal(anchorsList.pscEnabled, false);
  await assert.rejects(() => tit.cli.stampNom151({ docId: "nota-f4-1", docHash: "b".repeat(64) }), (e) => e.status === 503);
});

test("5. normalizeBaseUrl restringe a lista blanca oficial salvo localhost", () => {
  const { RACloud } = loadAll();
  assert.equal(
    RACloud.normalizeBaseUrl("https://residentassist-cloud.edgargm331.workers.dev/"),
    "https://residentassist-cloud.edgargm331.workers.dev"
  );
  assert.equal(
    RACloud.normalizeBaseUrl("https://cloud.residentassist.app"),
    "https://cloud.residentassist.app"
  );
  assert.equal(
    RACloud.normalizeBaseUrl("http://localhost:8789/"),
    "http://localhost:8789"
  );
  assert.equal(
    RACloud.normalizeBaseUrl("http://127.0.0.1:8789"),
    "http://127.0.0.1:8789"
  );

  for (const bad of [
    "https://evil.example",
    "https://residentassist.app.evil.com",
    "https://user@residentassist.app",
    "https://residentassist-cloud.edgargm331.workers.dev/otra-ruta",
    "http://cloud.residentassist.app",
    "javascript:alert(1)"
  ]) {
    assert.throws(() => RACloud.normalizeBaseUrl(bad), /no autorizada|HTTPS|invalida/i, "debio rechazar: " + bad);
  }
});

test("6. sendTelemetryEvent bloquea datos clinicos en cliente sin lanzar llamadas de red", async () => {
  let netCalls = 0;
  const ctx = loadAll((url) => {
    netCalls++;
    return new Response(JSON.stringify({ ok: true }), { status: 200 });
  });
  const cli = ctx.RACloud.createClient({ baseUrl: "http://localhost:8789" });
  cli.setSession("tok_sintetico", { id: "usr_1", email: "u@residentassist.app" });
  await assert.rejects(
    () => cli.sendTelemetryEvent("app_open", "enarm", { diagnostico: "DM2" }),
    /LFPDPPP|clinicos/i
  );
  assert.equal(netCalls, 0);
});

test("7. listBookings junta todas las páginas de la nube v1.4.0 y sigue funcionando con una nube anterior", async () => {
  const calls = [];
  let pages = {
    "": { ok: true, bookings: [{ id: "bk_1" }, { id: "bk_2" }], hasMore: true, nextCursor: "c1" },
    c1: { ok: true, bookings: [{ id: "bk_3" }], hasMore: false, nextCursor: null }
  };
  const fetchImpl = async (url) => {
    calls.push(String(url));
    const m = String(url).match(/[?&]cursor=([^&]+)/);
    const key = m ? decodeURIComponent(m[1]) : "";
    return new Response(JSON.stringify(pages[key]), { status: 200 });
  };
  const ctx = loadAll({ fetchImpl });
  const cli = ctx.RACloud.createClient({ baseUrl: "http://localhost:8789" });
  cli.setSession("tok_sintetico", { id: "usr_1", email: "u@residentassist.app" });
  const r = await cli.listBookings();
  assert.deepEqual(JSON.parse(JSON.stringify(r.bookings.map((b) => b.id))), ["bk_1", "bk_2", "bk_3"]);
  assert.equal(r.hasMore, false);
  assert.equal(calls.length, 2);
  assert.ok(calls[1].includes("cursor=c1"));

  // Nube anterior a v1.4.0: sin hasMore ni nextCursor, una sola llamada.
  calls.length = 0;
  pages = { "": { ok: true, bookings: [{ id: "bk_viejo" }] } };
  const r2 = await cli.listBookings();
  assert.deepEqual(JSON.parse(JSON.stringify(r2.bookings.map((b) => b.id))), ["bk_viejo"]);
  assert.equal(calls.length, 1);
});
