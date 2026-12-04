/* Logica VIEJA de respaldos cifrados de cada plantilla (commit 4f497a8). Las funciones se extraen del index.html
   original; lo que vive dentro de un manejador de eventos se reimplementa fiel, citando la linea de origen.
   Lo usan pruebas/ra-core.test.cjs y pruebas/fixtures/generar.cjs. */
"use strict";
const V = require("./ra-core-viejo.cjs");

const enc = (s) => new TextEncoder().encode(s);
const rnd = (n) => globalThis.crypto.getRandomValues(new Uint8Array(n));

/* ---- Plantilla A: mg 4310-4347 (deriveAesKey extraida; sobre y b64/unb64 reimplementados) ---- */
const ctxA = V.load("var RA_BK_ITER = 600000; var RA_BK_ITER_LEGACY = 120000;\n" + V.extractFn(V.src("mg"), "deriveAesKey"));
const A = {
  /* iter: iteraciones; opts.omitIter: sobre de la v1.0 sin campo iter (se cifro con 120,000) */
  async encrypt(payload, pass, iter, opts) {
    opts = opts || {};
    const salt = rnd(16), iv = rnd(12);
    const key = await ctxA.deriveAesKey(pass, salt, iter);
    const ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, enc(JSON.stringify(payload)));
    const b64 = (arr) => btoa(String.fromCharCode(...new Uint8Array(arr))); /* mg:4328 */
    const env = { app: "resident-assist-backup", v: 2, iter, salt: b64(salt), iv: b64(iv), ct: b64(ct) };
    if (opts.omitIter) delete env.iter;
    return JSON.parse(JSON.stringify(env, null, 2));
  },
  async decrypt(parsed, pass) {
    const unb64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0)); /* mg:4339 */
    const key = await ctxA.deriveAesKey(pass, unb64(parsed.salt), Number(parsed.iter) || 120000);
    const pt = await crypto.subtle.decrypt({ name: "AES-GCM", iv: unb64(parsed.iv) }, key, unb64(parsed.ct));
    return JSON.parse(new TextDecoder().decode(pt));
  }
};

/* ---- Psiq: 5094-5099 (bufToB64), 5100-5110 (b64ToBuf), deriveBackupKey; sobre 5136-5147; lectura 5184-5195 ---- */
const sp = V.src("psiq");
const ctxP = V.load("var RA_BK_ITER = 600000; var RA_BK_ITER_LEGACY = 120000;\n" + ["bufToB64", "b64ToBuf", "deriveBackupKey"].map((n) => V.extractFn(sp, n)).join("\n"));
const PSIQ = {
  async encrypt(plain, pass, iter, opts) {
    opts = opts || {};
    const salt = rnd(16), iv = rnd(12);
    const key = await ctxP.deriveBackupKey(pass, salt, iter);
    const cipher = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, enc(JSON.stringify(plain)));
    const envelope = { format: "resident-assist-backup-v1", kdf: "PBKDF2-SHA256", iterations: iter, cipher: "AES-GCM-256", salt: ctxP.bufToB64(salt), iv: ctxP.bufToB64(iv), data: ctxP.bufToB64(cipher) };
    if (opts.omitIter) delete envelope.iterations;
    return JSON.parse(JSON.stringify(envelope, null, 2));
  },
  async decrypt(env, pass) {
    if (!env || env.format !== "resident-assist-backup-v1" || !env.salt || !env.iv || !env.data) throw new Error("Archivo de respaldo inválido.");
    const key = await ctxP.deriveBackupKey(pass, ctxP.b64ToBuf(env.salt), Number(env.iterations) || 120000);
    const buf = await crypto.subtle.decrypt({ name: "AES-GCM", iv: ctxP.b64ToBuf(env.iv) }, key, ctxP.b64ToBuf(env.data));
    return JSON.parse(new TextDecoder().decode(buf));
  }
};

/* ---- Urg: encryptBackupPayload / decryptBackupPayload extraidas tal cual (5183-5229) ---- */
const su = V.src("urg");
const ctxU = V.load(["nowIso", "bytesToB64", "b64ToBytes", "encryptBackupPayload", "decryptBackupPayload"].map((n) => V.extractFn(su, n)).join("\n"));
const URG = {
  async encrypt(obj, pass, iter) { return JSON.parse(JSON.stringify(await ctxU.encryptBackupPayload(obj, pass, iter))); },
  async decrypt(env, pass) { return JSON.parse(JSON.stringify(await ctxU.decryptBackupPayload(env, pass))); }
};

/* ---- Geri: deriveAesKey/bytesToB64/b64ToBytes extraidas; sobre 5101-5107; lectura 5135-5141 ---- */
const sg = V.src("geri");
const ctxG = V.load("var RA_BK_ITER = 600000; var RA_BK_ITER_LEGACY = 120000;\n" + ["bytesToB64", "b64ToBytes", "deriveAesKey"].map((n) => V.extractFn(sg, n)).join("\n"));
const GERI = {
  async encrypt(payload, pass, iter, opts) {
    opts = opts || {};
    const salt = rnd(16), iv = rnd(12);
    const key = await ctxG.deriveAesKey(pass, salt, iter);
    const cipher = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, enc(JSON.stringify(payload)));
    const bundle = { format: "ra_v1_aes_gcm_256", iterations: iter, salt: ctxG.bytesToB64(salt), iv: ctxG.bytesToB64(iv), data: ctxG.bytesToB64(new Uint8Array(cipher)) };
    if (opts.omitIter) delete bundle.iterations;
    return JSON.parse(JSON.stringify(bundle, null, 2));
  },
  async decrypt(bundle, pass) {
    if (bundle.format !== "ra_v1_aes_gcm_256") throw new Error("Formato de respaldo no reconocido.");
    const key = await ctxG.deriveAesKey(pass, ctxG.b64ToBytes(bundle.salt), Number(bundle.iterations) || 120000);
    const buf = await crypto.subtle.decrypt({ name: "AES-GCM", iv: ctxG.b64ToBytes(bundle.iv) }, key, ctxG.b64ToBytes(bundle.data));
    return JSON.parse(new TextDecoder().decode(buf));
  }
};

/* ---- Anest: validateBackupEnvelope y deriveAesKey (600,000 fijo) extraidas; toB64/fromB64 linea 2238-2239; sobre 2255 ---- */
const sa = V.src("anest");
const ctxN = V.load(
  'var ANEST_CFG = { appId: "anest-assist", version: "1.3", prefix: "anest_" };\n' +
  ["validateBackupEnvelope", "deriveAesKey"].map((n) => V.extractFn(sa, n)).join("\n")
);
const ANEST = {
  async encrypt(data, pass, iterIgnored, opts) {
    const salt = rnd(16), iv = rnd(12);
    const key = await ctxN.deriveAesKey(pass, salt);
    const toB64 = (u8) => btoa(String.fromCharCode(...u8)); /* anest:2238 */
    const aad = enc("anest-assist");
    const ctBuf = await crypto.subtle.encrypt({ name: "AES-GCM", iv, additionalData: aad }, key, enc(JSON.stringify(data)));
    const env = { app: "anest-assist", version: (opts && opts.version) || "1.3", ts: (opts && opts.ts) || "2026-12-03T00:00:00.000Z", salt: toB64(salt), iv: toB64(iv), ct: toB64(new Uint8Array(ctBuf)) };
    return JSON.parse(JSON.stringify(env, null, 2));
  },
  async decrypt(obj, pass) {
    const fromB64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0)); /* anest:2239 */
    if (!ctxN.validateBackupEnvelope(obj)) throw new Error("Archivo incompatible: no pertenece a anest-assist.");
    const key = await ctxN.deriveAesKey(pass, fromB64(obj.salt));
    const aad = enc("anest-assist");
    const buf = await crypto.subtle.decrypt({ name: "AES-GCM", iv: fromB64(obj.iv), additionalData: aad }, key, fromB64(obj.ct));
    return JSON.parse(new TextDecoder().decode(buf));
  }
};

module.exports = { A, PSIQ, URG, GERI, ANEST };
