/* Pruebas del nucleo compartido RACore 1.1.0 (core/ra-core-1.1.js) = 1.0.0 + pii.prepareForAi ("ra-estricto").
   Correr:  node --test pruebas/ra-core-1.1.test.cjs     (Node 18+ con globalThis.crypto)
   La API de la 1.0 se compara contra core/ra-core-1.0.js (inmutable) con los mismos fixtures de pruebas/ra-core.test.cjs.
   Datos SOLO ficticios: correos @ejemplo.invalid, telefonos 4490000000 / 5500000000, CURP con XXX. */
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const nodeCrypto = require("crypto");
const V = require("./ra-core-viejo.cjs");

const PATH10 = path.join(V.ROOT, "core", "ra-core-1.0.js");
const PATH11 = path.join(V.ROOT, "core", "ra-core-1.1.js");
const SRC11 = fs.readFileSync(PATH11, "utf8");
const TEST10_SRC = fs.readFileSync(path.join(__dirname, "ra-core.test.cjs"), "utf8");
/* sha256 fijado: el archivo publicado es inmutable. Una version nueva es un archivo nuevo, nunca se edita este. */
const CORE11_SHA256 = "9961839e571c6c8c4eb653cf4cdade7f12dad9e5aac98f29989b91101fcd866b";

const J = (x) => JSON.stringify(x);
const eq = (a, b, msg) => assert.equal(J(a), J(b), msg);

let touched = [];
function loadCore(file, src, opts) {
  const sb = { crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, console, Promise, Uint8Array };
  sb.window = sb;
  ["localStorage", "sessionStorage", "document"].forEach((n) => {
    Object.defineProperty(sb, n, { get() { touched.push(n); throw new Error("el nucleo no debe tocar " + n); }, configurable: true });
  });
  const ctx = vm.createContext(sb);
  if (opts && opts.sinNormalize) vm.runInContext("delete String.prototype.normalize;", ctx);
  vm.runInContext(src, ctx, { filename: file });
  return ctx;
}
const ctx10 = loadCore("ra-core-1.0.js", fs.readFileSync(PATH10, "utf8"));
const ctx11 = loadCore("ra-core-1.1.js", SRC11);
const R10 = ctx10.window.RACore;
const R11 = ctx11.window.RACore;
const ctxSin = loadCore("ra-core-1.1.js", SRC11, { sinNormalize: true });
const R11sin = ctxSin.window.RACore;

/* ---- fixtures reutilizados de pruebas/ra-core.test.cjs (se leen del propio archivo, sin copiarlos) ---- */
function getConst(name) {
  const at = TEST10_SRC.indexOf("const " + name + " =");
  assert.ok(at >= 0, "no esta " + name + " en ra-core.test.cjs");
  let i = TEST10_SRC.indexOf("[", at), depth = 0, q = null;
  const start = i;
  for (; i < TEST10_SRC.length; i++) {
    const c = TEST10_SRC[i];
    if (q) { if (c === "\\") { i++; continue; } if (c === q) q = null; continue; }
    if (c === '"' || c === "'") { q = c; continue; }
    if (c === "[") depth++;
    if (c === "]") { depth--; if (depth === 0) break; }
  }
  return vm.runInNewContext("(" + TEST10_SRC.slice(start, i + 1) + ")");
}
const FOLIOS = getConst("FOLIOS"), STRIP_TEXTS = getConst("STRIP_TEXTS"), DETECT_TEXTS = getConst("DETECT_TEXTS");
const BRIDGE_CASES = getConst("BRIDGE_CASES"), ROL_CASES = getConst("ROL_CASES"), KEY_CASES = getConst("KEY_CASES"), APP_IDS = getConst("APP_IDS");

/* ===================================================================== a) ES5 */
const stripFnSrc = TEST10_SRC.slice(TEST10_SRC.indexOf("function stripCommentsAndStrings"), TEST10_SRC.indexOf("test(\"a) sintaxis ES5"));
const stripCommentsAndStrings = vm.runInNewContext("(" + stripFnSrc.trim().replace(/;\s*$/, "") + ")");
test("a) sintaxis ES5: sin =>, let, const, class, plantillas, async/await, spread, lookbehind, flags u/s ni \\p{}", () => {
  new vm.Script(SRC11);
  const code = stripCommentsAndStrings(SRC11);
  assert.ok(/function/.test(code) && code.length > 5000, "el limpiador no debe vaciar el codigo");
  const banned = [
    [/=>/, "flecha =>"], [/\blet\b/, "let"], [/\bconst\b/, "const"], [/\bclass\b/, "class"], [/`/, "plantilla `"],
    [/\basync\b/, "async"], [/\bawait\b/, "await"], [/\.\.\./, "spread/rest ..."], [/\b(?:var|for)\s*\(?\s*[\[{]/, "desestructuracion"],
    [/\bfor\s*\([^;)]*\bof\b/, "for..of"], [/\bObject\.(?:assign|entries|values)\b/, "Object.assign/entries/values"],
    [/\.(?:includes|startsWith|endsWith|padStart|padEnd|repeat|find|findIndex)\s*\(/, "metodo ES6+"], [/\bArray\.from\b/, "Array.from"],
    [/\bNumber\.isFinite\b/, "Number.isFinite"], [/\?\./, "encadenado opcional"], [/\?\?/, "??"], [/\*\*/, "**"],
    [/\bfunction\s*\*|\byield\b/, "generador"], [/\bnew\s+(?:Map|Set|WeakMap|Symbol)\b/, "Map/Set"]
  ];
  banned.forEach(([re, name]) => assert.ok(!re.test(code), "sintaxis no ES5: " + name));
  assert.ok(/^\s*\(function \(root\) \{\s*"use strict";/m.test(SRC11), "IIFE estricta");
  assert.ok(!/[^\x00-\x7F]/.test(SRC11), "archivo solo ASCII (acentos como \\u00XX)");
  /* las expresiones regulares se arman como cadenas: se revisa su contenido y los flags */
  assert.ok(!/\(\?<[=!]/.test(SRC11), "sin lookbehind");
  assert.ok(!/\\p\{|\\P\{/.test(SRC11), "sin \\p{}");
  const flags = [];
  SRC11.replace(/\brx\((?:[^;]*?),\s*"([a-z]*)"\)/g, (m, f) => { flags.push(f); return m; });
  assert.ok(flags.length > 10, "se encontraron los flags de rx()");
  flags.forEach((f) => assert.ok(/^[gim]*$/.test(f), "flag no ES5: " + f));
  assert.ok(!/\/[gimy]*[su][gimsuy]*[,;)\s]/.test(code.replace(/\/R\//g, "")), "sin literales con flag u/s");
});

/* ===================================================================== b) sin localStorage */
test("b) cargar el nucleo 1.1 no toca localStorage, sessionStorage ni document y expone la version 1.1.0", () => {
  eq(touched, []);
  assert.equal(ctx11.window.RA_CORE_VERSION, "1.1.0");
  assert.equal(R11.version, "1.1.0");
  assert.equal(ctx10.window.RA_CORE_VERSION, "1.0.0");
  assert.equal(typeof R11.pii.prepareForAi, "function");
  assert.equal(R10.pii.prepareForAi, undefined);
  eq(Object.keys(R11).sort(), Object.keys(R10).sort(), "mismas secciones de nivel superior");
  ["keys", "crypto", "backup", "bridge", "rol"].forEach((k) => eq(Object.keys(R11[k]), Object.keys(R10[k]), "mismas funciones en " + k));
  eq(Object.keys(R11.pii), Object.keys(R10.pii).concat(["prepareForAi"]));
  const M = require(PATH11);
  assert.equal(M.version, "1.1.0");
});

/* ===================================================================== c) sha256 */
test("c) el nucleo 1.0 sigue intacto y la 1.1 tiene el sha256 fijado", () => {
  const sha10 = nodeCrypto.createHash("sha256").update(fs.readFileSync(PATH10)).digest("hex");
  assert.equal(sha10, "de3cab751ea128a1e4731b8d751d2fbc359571f226606b561dfc9c3275224bfa", "core/ra-core-1.0.js es inmutable");
  const sha = nodeCrypto.createHash("sha256").update(fs.readFileSync(PATH11)).digest("hex");
  assert.equal(sha, CORE11_SHA256, "core/ra-core-1.1.js cambio: es inmutable; una version nueva es un archivo nuevo");
});

/* ===================================================================== d) API 1.0 identica */
test("d) keys: 1.1 igual a 1.0", () => {
  eq(R11.keys.SHARED, R10.keys.SHARED);
  assert.equal(R11.keys.PREFIX, R10.keys.PREFIX);
  const bo = { appKey: "mg", appId: "mg-assist", legacyOwn: ["fichas", "active_ficha", "history", "modules"] };
  KEY_CASES.forEach((k) => {
    assert.equal(R11.keys.isShared(k), R10.keys.isShared(k));
    assert.equal(R11.keys.isOwn(k, "mg"), R10.keys.isOwn(k, "mg"));
    assert.equal(R11.keys.isSecret(k), R10.keys.isSecret(k));
    APP_IDS.forEach((a) => assert.equal(R11.keys.backupTarget(k, a, bo), R10.keys.backupTarget(k, a, bo)));
  });
  const mk = () => ({ d: { ra_v1_fichas: "x", ra_v1_theme: "dark" }, getItem(k) { return k in this.d ? this.d[k] : null; }, setItem(k, v) { this.d[k] = String(v); }, removeItem(k) { delete this.d[k]; } });
  ["/", "/apps/mg/", ""].forEach((p) => { const a = mk(), b = mk(); R11.keys.migrateLegacy([["ra_v1_fichas", "ra_v1_mg_fichas"]], p, a); R10.keys.migrateLegacy([["ra_v1_fichas", "ra_v1_mg_fichas"]], p, b); eq(a.d, b.d); });
});

test("d) bridge y rol: 1.1 igual a 1.0", () => {
  BRIDGE_CASES.forEach((d) => {
    assert.equal(R11.bridge.text(d), R10.bridge.text(d));
    [{ order: "candidates", parts: "first" }, { order: "candidates" }, { parts: "first" }, { order: "candidates", parts: "first", textFallback: false }].forEach((o) => assert.equal(R11.bridge.text(d, o), R10.bridge.text(d, o)));
  });
  ["tk", "", null].forEach((t) => [{}, { bearer: true }, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "mg", specialtyHeader: "X-RA-Specialty" }].forEach((o) => eq(R11.bridge.headers(t, o), R10.bridge.headers(t, o))));
  ["", "  https://x.dev/// ", null, undefined, 5].forEach((u) => assert.equal(R11.bridge.normalizeUrl(u), R10.bridge.normalizeUrl(u)));
  ["mg", "orl", "psiq"].forEach((sp) => eq(R11.bridge.body(sp, { prompt: "p", contents: [1], systemInstruction: "s" }), R10.bridge.body(sp, { prompt: "p", contents: [1], systemInstruction: "s" })));
  assert.throws(() => R11.bridge.body(""));
  ROL_CASES.forEach((r) => {
    ["a", "psiq", "urg", "geri"].forEach((order) => [{}, { requireInicio: true }, { def: 7, today: "T" }].forEach((o) => {
      const o2 = Object.assign({ order }, o);
      eq(R11.rol.read(r, o2), R10.rol.read(r, o2), "rol " + order + " " + J(r));
    }));
    [null, {}, { cada: 9, x: 1 }].forEach((prev) => eq(R11.rol.merge(prev, { cada: 3, inicio: "i" }), R10.rol.merge(prev, { cada: 3, inicio: "i" })));
  });
});

test("d) pii 1.0 (stripForAi, detect, scrub, redact, profiles): 1.1 igual a 1.0 con los mismos fixtures", () => {
  eq(R11.pii.profiles, R10.pii.profiles);
  STRIP_TEXTS.forEach((t) => FOLIOS.forEach((f) => ["mg", "oftalmo", "orl-legacy"].forEach((p) => assert.equal(R11.pii.stripForAi(t, f, { profile: p }), R10.pii.stripForAi(t, f, { profile: p }), p + " " + J(t) + " " + J(f)))));
  STRIP_TEXTS.forEach((t) => assert.equal(R11.pii.stripForAi(t), R10.pii.stripForAi(t)));
  DETECT_TEXTS.forEach((t) => {
    R10.pii.profiles.forEach((p) => eq(R11.pii.detect(t, p), R10.pii.detect(t, p), "detect " + p + " " + J(t)));
    ["urg", "anest"].forEach((p) => assert.equal(R11.pii.scrub(t, p), R10.pii.scrub(t, p), "scrub " + p + " " + J(t)));
    eq(R11.pii.redact(t), R10.pii.redact(t));
  });
  assert.throws(() => R11.pii.detect("x", "nada"));
  assert.throws(() => R11.pii.scrub("x", "mg"), /solo detecta/);
});

const FIX = path.join(V.ROOT, "pruebas", "fixtures");
const MAN = JSON.parse(fs.readFileSync(path.join(FIX, "manifest.json"), "utf8"));
const FMT_OF = { a: "a-v2", psiq: "psiq-v1", urg: "urg-v1", geri: "geri-v1", anest: "anest-v1" };
test("d) respaldos: la 1.1 descifra los fixtures de la 1.0 y produce el mismo sobre con sal e iv fijos", async () => {
  eq(Object.keys(R11.backup.formats), Object.keys(R10.backup.formats));
  for (const name of Object.keys(MAN.files)) {
    const meta = MAN.files[name];
    const env = JSON.parse(fs.readFileSync(path.join(FIX, name + ".json"), "utf8"));
    eq(await R11.backup.open(FMT_OF[meta.format], env, MAN.password), MAN.payloads[meta.format], name);
    await assert.rejects(R11.backup.open(FMT_OF[meta.format], env, "otra-clave-mala"));
  }
  const salt = new Uint8Array(16).map((_, i) => i + 1), iv = new Uint8Array(12).map((_, i) => i + 40);
  for (const fk of Object.keys(FMT_OF)) {
    const meta = { version: "1.3", createdAt: "2026-12-03T00:00:00.000Z", ts: "2026-12-03T00:00:00.000Z" };
    const a = await R11.backup.seal(FMT_OF[fk], MAN.payloads[fk], MAN.password, meta, { iter: 1000, salt, iv });
    const b = await R10.backup.seal(FMT_OF[fk], MAN.payloads[fk], MAN.password, meta, { iter: 1000, salt, iv });
    eq(a, b, "sobre " + fk);
  }
  const big = new Uint8Array(70000).map((_, i) => (i * 7) & 255);
  assert.equal(R11.crypto.b64(big), R10.crypto.b64(big));
});

test("d) selfTest 1.0 incluido en el de la 1.1 (solo cambia el caso 01) y todo en verde", async () => {
  const s10 = R10.selfTest(), s11 = R11.selfTest();
  eq(s11.slice(1, 32).map((x) => x.name), s10.slice(1).map((x) => x.name));
  assert.equal(s11[0].name, "01. Version 1.1.0 y RA_CORE_VERSION");
  assert.ok(s11.length - s10.length >= 15, "al menos 15 casos nuevos: " + (s11.length - s10.length));
  eq(s11.filter((x) => !x.pass).map((x) => x.name), []);
  const a = await R11.selfTestAsync();
  eq(a.filter((x) => !x.pass).map((x) => x.name), []);
  eq(a.map((x) => x.name), (await R10.selfTestAsync()).map((x) => x.name));
  eq(touched, [], "el autodiagnostico tampoco toca localStorage");
});

/* ===================================================================== e) prepareForAi */
const P = (t, o) => R11.pii.prepareForAi(t, o);
const SURVIVE = (label, texto, prohibidos) => {
  const r = P(texto);
  assert.equal(r.blocked, false, label + " no debe bloquear: " + J(r.blockReasons));
  prohibidos.forEach((p) => assert.ok(r.text.indexOf(p) === -1, label + ": sobrevive " + J(p) + " en " + J(r.text)));
  /* y una segunda pasada ya no encuentra nada que redactar */
  const r2 = P(r.text);
  assert.equal(r2.text, r.text, label + ": no idempotente");
  assert.equal(r2.redactions.length, 0, label + ": segunda pasada redacta");
  return r;
};

test("e) corpus positivo: nombres con particulas, u dieresis, guion y mayusculas pasan a iniciales", () => {
  const casos = [
    ["Paciente: Juan Pérez López", "Paciente: J.P.L.", ["Juan", "Pérez", "López"]],
    ["Paciente: José de la Cruz García", "Paciente: J.C.G.", ["José", "Cruz", "García"]],
    ["Nombre: María de los Ángeles Ramírez", "Nombre: M.Á.R.", ["María", "Ramírez"]],
    ["Paciente: Ana María Müller Peña", "Paciente: A.M.M.P.", ["Müller", "Peña"]],
    ["Paciente: Luis Gómez-Pérez", "Paciente: L.G.P.", ["Gómez", "Pérez"]],
    ["PACIENTE: JUAN PÉREZ LÓPEZ", "PACIENTE: J.P.L.", ["JUAN", "PÉREZ"]],
    ["Pte. María del Carmen Ruiz y Sosa", "Pte. M.C.R.S.", ["Carmen", "Sosa"]],
    ["Sr. Pedro Ramírez Gómez refiere dolor", "Sr. P.R.G. refiere dolor", ["Pedro", "Ramírez"]],
    ["Sra. Rosa Ibarra", "Sra. R.I.", ["Rosa", "Ibarra"]],
    ["Srita. Lucía Núñez Ortiz", "Srita. L.N.O.", ["Lucía", "Núñez"]],
    ["C. Pedro Lopez Ruiz", "C. P.L.R.", ["Pedro", "Lopez"]],
    ["Familiar: Rosa Ibarra Núñez (madre)", "Familiar: R.I.N. (madre)", ["Rosa", "Ibarra"]],
    ["madre Katia Lemus, tutor: Omar Chávez", "madre K.L., tutor: O.C.", ["Katia", "Omar", "Chávez"]],
    ["Responsable: Dr. Juan Pérez", "Responsable: Dr. J.P.", ["Juan", "Pérez"]],
    ["esposo: Raul Soto, hija: Elena Soto", "esposo: R.S., hija: E.S.", ["Raul", "Elena"]]
  ];
  casos.forEach(([t, esperado, prohibidos]) => {
    const r = SURVIVE(t, t, prohibidos);
    assert.equal(r.text, esperado, t);
    assert.ok(r.redactions.some((x) => x.tipo === "nombre"), t);
  });
});

test("e) corpus positivo: telefonos MX en todos los formatos", () => {
  [
    ["449.000.0000", "449.000.0000"], ["+52 1 449 000 0000", "449 000"], ["044 55 0000 0000", "0000 0000"], ["(449) 000-0000", "000-0000"],
    ["tel 449 00 000 00", "000 00"], ["4490000000", "4490000000"], ["5500000000", "5500000000"], ["+52 55 0000 0000", "0000 0000"],
    ["045 449 000 0000", "000 0000"], ["cel: 449-000-0000", "000-0000"], ["Whatsapp 55 0000 0000", "0000 0000"], ["Teléfono: 000 0000", "000 0000"],
    ["52 1 4490000000", "4490000000"], ["+5214490000000", "4490000000"], ["tel. 00000000", "00000000"]
  ].forEach(([t, prohibido]) => {
    const r = SURVIVE(t, "Contacto " + t + " fin", [prohibido]);
    assert.ok(r.text.indexOf("[TEL]") !== -1, t + " -> " + r.text);
  });
});

test("e) corpus positivo: fecha de nacimiento (todas las etiquetas y formatos) y fechas de atencion intactas", () => {
  [
    "fecha de nacimiento: 12/03/1980", "Fecha de Nacimiento 12-03-80", "f. nac.: 12.03.1980", "fnac 1980-03-12", "FN 12/03/80", "F.N. 12/03/1980",
    "nac. 12/03/1980", "nacido el 12 de marzo de 1980", "nacida el 12-03-1980", "DOB 1980-03-12", "FDN: 12/03/1980", "FN 12-MAR-80", "Fecha de nacimiento: 12 de marzo del 1980",
    "nacimiento: 5/6/80", "FN: 1980/03/12"
  ].forEach((t) => {
    const r = SURVIVE(t, "Paciente masculino. " + t + ". Ingreso 03/12/2026", ["1980", "12/03", "12-03", "12.03", "MAR-80", "5/6/80", "12 de marzo", "1980/03"]);
    assert.ok(r.text.indexOf("[FNAC]") !== -1, t + " -> " + r.text);
    assert.ok(r.text.indexOf("03/12/2026") !== -1, "la fecha de atencion no se toca: " + r.text);
  });
});

test("e) corpus positivo: expediente, RFC, NSS, CURP, INE, correo y domicilio", () => {
  const f = (t, esperado, prohibidos) => { const r = SURVIVE(t, t, prohibidos); assert.equal(r.text, esperado, t); };
  f("Exp. A-12345", "Exp. [EXP]", ["12345"]);
  f("Expediente No. 12345", "Expediente No. [EXP]", ["12345"]);
  f("exp 4567-8", "exp [EXP]", ["4567"]);
  f("Folio: ABCD-12345, registro 998877, póliza 55AB77, afiliación núm. 3456789, cama-exp 123AB", "Folio: [EXP], registro [EXP], póliza [EXP], afiliación núm. [EXP], cama-exp [EXP]", ["12345", "998877", "55AB77", "3456789", "123AB"]);
  f("RFC XEXX010101AB1", "RFC [RFC]", ["XEXX010101"]);
  f("RFC xexx010101", "RFC [RFC]", ["xexx010101"]);
  f("RFC ÑEXX010101AB1 y X&XX010101AB1", "RFC [RFC] y [RFC]", ["010101"]);
  f("NSS 00-00-00-0000-0", "NSS [NSS]", ["0000-0"]);
  f("NSS 00 00 00 0000 0 y 00.00.00.0000.0 y 00000000000", "NSS [NSS] y [NSS] y [NSS]", ["0000 0", "0000.0"]);
  f("CURP xexx010101hnexxxa4", "CURP [CURP]", ["xexx010101"]);
  f("CURP XEXX010101HNEXXXA4 y XEXX 010101 M NEXXX A4", "CURP [CURP] y [CURP]", ["010101"]);
  f("INE XEXXXX00000000H000", "INE [INE]", ["00000000"]);
  f("juan@ejemplo.invalid y maria arroba ejemplo.invalid", "[CORREO] y [CORREO]", ["@ejemplo", "arroba"]);
  f("Domicilio: Calle Reforma 12, Col. Centro, C.P. 38980", "[DOMICILIO]", ["Reforma", "Centro", "38980"]);
  f("Vive en Av. Juárez 5, Fracc. Las Flores. Dx: HTA", "Vive en [DOMICILIO]. Dx: HTA", ["Juárez", "Flores"]);
  f("Blvd. Morelos 100 int. 4, C.P. 38980; FC 83", "[DOMICILIO]; FC 83", ["Morelos", "38980"]);
  f("Calz. Independencia 7,, TA 120/80", "[DOMICILIO],, TA 120/80", ["Independencia"]);
  f("Priv. Hidalgo 2\nCda. Sur 3\nFC 83", "[DOMICILIO]\n[DOMICILIO]\nFC 83", ["Hidalgo", "Sur 3"]);
  f("CP 38980", "[DOMICILIO]", ["38980"]);
});

test("e) corpus positivo: Elabora, Ced. y Unidad se eliminan siempre", () => {
  const r = P("Nota\nElabora: Dr. X\n  elabora: otro\nCéd. 1234567\nCed. 55\nCédula Prof. 66\nUnidad / Servicio: Urgencias\nUnidad Médica: HGZ 5\nUNIDAD: x\nTA 120/80");
  assert.equal(r.text, "Nota\nTA 120/80");
  assert.equal(r.ok, true);
  assert.equal(P("Elabora: x").text, "");
});

test("e) corpus negativo: nada de lo clinico se toca", () => {
  const casos = ["TA 120/80", "FC 83", "FR 18", "Glasgow 15", "Murphy +", "Leu 12.5", "Hb 13.2", "J18.9", "500 mg c/8 h", "03/12/2026", "Mallampati II", "SpO2 94%", "Cr 1.2 mg/dL", "K 4.5", "Plt 250 000"];
  casos.forEach((t) => { const r = P(t); assert.equal(r.text, t, t); assert.equal(r.redactions.length, 0, t); assert.equal(r.warnings.length, 0, t); assert.equal(r.ok, true); });
  const todo = casos.join("\n"), r = P(todo);
  assert.equal(r.text, todo);
  assert.equal(P(casos.join(", ")).text, casos.join(", "));
  [
    "Fecha de atención 03/12/2026 14:30", "Ingreso 03/12/2026, alta 05-12-2026, estudios 2026-12-03", "Colonia de bacterias; calle de la ciudad; Reg. normal; Exp física normal",
    "Paciente Masculino de 40 años, Estable. Paciente Femenina con HTA", "madre con diabetes; padre finado; hijo sano", "Tel 120 80; cel 3 veces",
    "Cama 12 exp física. Registro de signos TA 120/80", "Hospital General de México, Unidad de Cuidados Intensivos", "Glucosa 110 120 130 140 150 mg/dL",
    "Exploración: Kernig negativo, Babinski ausente, Cormack Lehane I, Child Pugh B, Guillain Barré, Apgar 8/9, Silverman 1", "Ketorolaco 30 mg IV c/8 h por 3 días, paracetamol 1 g VO c/6 h"
  ].forEach((t) => { const r = P(t); assert.equal(r.text, t, t); assert.equal(r.warnings.length, 0, t + " " + J(r.warnings)); });
});

test("e) valores conocidos: sin distinguir mayusculas ni acentos; nombre completo y cada apellido a iniciales", () => {
  const known = { nombre: "Juan", apellidos: ["Pérez", "López"], folio: ["ABX-9001", "7"], telefono: ["449 000 0000"], curp: "XEXX010101HNEXXXA4", fnac: "1980-03-12", extra: ["Cuernavaca"] };
  let r = P("JUAN PEREZ LOPEZ ingresa. Pérez, LOPEZ; Juan. Folio ABX-9001 abx-9001. 4490000000. xexx010101hnexxxa4. 12/03/1980. 12 de marzo de 1980. vive en CUERNAVACA", { known });
  assert.equal(r.ok, true, J(r));
  ["JUAN", "PEREZ", "LOPEZ", "ABX-9001", "abx-9001", "4490000000", "xexx", "1980", "12/03", "CUERNAVACA"].forEach((p) => assert.ok(r.text.toUpperCase().indexOf(p.toUpperCase()) === -1, p + " sobrevive: " + r.text));
  assert.ok(r.text.indexOf("J.P.L.") !== -1);
  r = P("Pacientes: PÉREZ y lópez; Juanita aparte; juanes", { known });
  assert.ok(r.text.indexOf("Juanita") !== -1 && r.text.indexOf("juanes") !== -1, "no corta palabras completas: " + r.text);
  /* A2: PÉREZ (empieza con mayuscula) se cambia; "lópez" en minuscula y sola solo avisa */
  assert.ok(r.text.indexOf("PÉREZ") === -1 && r.text.indexOf("lópez") !== -1, r.text);
  assert.ok(r.warnings.some((w) => w.tipo === "posible nombre conocido" && w.muestra === "lópez"), J(r.warnings));
  r = P("Mario Juárez y Jose Luis", { known: { nombre: "José Luis", apellidos: ["Juárez"] } });
  assert.equal(r.text, "Mario J.L.J. y J.L.J.", J(r));
  const k2 = { nombre: "Ángel", apellidos: "Muñoz", telefono: "5500000000", folio: "12345" };
  r = P("ANGEL MUÑOZ, MUNOZ y Muñoz tel (55) 0000-0000 exp 12345", { known: k2 });
  assert.ok(!/ANGEL|MU.OZ|0000|12345/i.test(r.text), r.text);
});

test("e) folio corto no rompe FC 83 (solo dentro de segmentos etiquetados)", () => {
  const known = { folio: ["83", "5"] };
  let r = P("FC 83 lpm, TA 120/80, FR 18. Folio 83. exp: 83\nIdentificación: Hombre | 83 | 40 a", { known });
  assert.equal(r.text, "FC 83 lpm, TA 120/80, FR 18. Folio [EXP]. exp: [EXP]\nIdentificación: Hombre | [EXP] | 40 a");
  r = P("FC 83 y 833; cama 83; K 5.1; expediente no. 83", { known });
  assert.equal(r.text, "FC 83 y 833; cama 83; K 5.1; expediente no. [EXP]");
});

test("e) falla cerrada: excepcion, perfil desconocido y entradas invalidas", () => {
  const k = {}; Object.defineProperty(k, "nombre", { get() { throw new Error("boom"); } });
  let r = P("texto", { known: k });
  assert.deepEqual(J(r), J({ ok: false, text: "", redactions: [], blocked: true, blockReasons: ["error"], warnings: [] }));
  r = P(["a", "b"], { known: k });
  assert.equal(r.blocked, true); assert.equal(r.ok, false); eq(r.text, []); eq(r.blockReasons, ["error"]);
  r = P("x", { profile: "mg" });
  assert.equal(r.blocked, true); assert.equal(r.text, ""); eq(r.blockReasons, ["perfil"]);
  assert.equal(P("x", { profile: "ra-estricto" }).ok, true);
  /* null y numero se aceptan; objeto y funcion no */
  assert.equal(P([{}]).blocked, true);
  assert.equal(P(["a", () => 1]).blocked, true);
  assert.equal(P({ a: 1 }).blocked, true);
  assert.equal(P(null).ok, true); assert.equal(P(undefined).text, ""); assert.equal(P(5).text, "5");
  assert.equal(P("").text, "");
  eq(P(["x", null, 7]).text, ["x", "", "7"]);
  /* error de verdad dentro del nucleo: texto con un toString roto no puede colarse como cadena */
  const bad = { toString() { throw new Error("x"); } };
  assert.equal(P([bad]).blocked, true);
});

test("e) bloquea si queda algo fuerte tras redactar y devuelve el texto vacio con la misma forma", () => {
  let r = P("ok 12345678901234 fin");
  assert.equal(r.blocked, true); assert.equal(r.ok, false); assert.equal(r.text, ""); eq(r.blockReasons, ["numero largo"]);
  r = P(["limpio", "tarjeta 4111111111111111"]);
  assert.equal(r.blocked, true); eq(r.text, ["", ""]);
  r = P(["limpio", "TA 120/80"]);
  assert.equal(r.blocked, false); eq(r.text, ["limpio", "TA 120/80"]);
  assert.ok(P("12345678901234", { known: {} }).blockReasons.length === 1);
});

test("e) avisos que no bloquean: nombre propio sin etiqueta (lista blanca) y edad >= 90", () => {
  let r = P("Valoro a Juan Pérez, Mallampati II, Glasgow 15, Child Pugh B, Guillain Barré, Murphy +. Ana María López");
  assert.equal(r.ok, true);
  eq(r.warnings.map((w) => w.muestra), ["Juan Pérez", "Ana María López"]);
  r = P("Mujer de 95 años, edad 102, Hombre de 89 años, FC 90 a 100");
  eq(r.warnings.map((w) => w.muestra), ["95 años", "edad 102"]);
  assert.equal(r.warnings[0].sugerencia, "≥90 años");
  assert.equal(r.text.indexOf("95 años") !== -1, true, "solo avisa, no cambia el texto");
  [["Glasgow Coma", 0], ["Child Pugh", 0], ["Guillain Barré", 0], ["Juan García", 1]].forEach(([t, n]) => assert.equal(P(t).warnings.length, n, t));
});

test("e) forma del resultado, arreglos, conteos y aislamiento entre llamadas", () => {
  const r = P(["tel 4490000000 y 5500000000", "a@ejemplo.invalid", "Paciente: Ana López"]);
  assert.equal(r.ok, true); assert.equal(r.blocked, false); eq(r.blockReasons, []);
  eq(r.text, ["tel [TEL] y [TEL]", "[CORREO]", "Paciente: A.L."]);
  eq(r.redactions, [{ tipo: "telefono", marca: "[TEL]", count: 2 }, { tipo: "correo", marca: "[CORREO]", count: 1 }, { tipo: "nombre", marca: "iniciales", count: 1 }]);
  eq(Object.keys(r), ["ok", "text", "redactions", "blocked", "blockReasons", "warnings"]);
  assert.ok(Array.isArray(P(["a"]).text) && typeof P("a").text === "string");
  const a = P("a@ejemplo.invalid"), b = P("a@ejemplo.invalid");
  eq(a, b);
  a.redactions.push(1); eq(P("a@ejemplo.invalid").redactions.length, 1);
  /* el input no se modifica */
  const inp = ["x@ejemplo.invalid"]; P(inp); eq(inp, ["x@ejemplo.invalid"]);
});

test("e) sin String.prototype.normalize el anonimizado sigue funcionando (plegado por caracter)", () => {
  assert.equal(vm.runInContext("typeof String.prototype.normalize", ctxSin), "undefined");
  const known = { nombre: "José", apellidos: ["Pérez"] };
  const t = "JOSE PEREZ, josé pérez. Paciente: Ana López. RFC xexx010101";
  eq(R11sin.pii.prepareForAi(t, { known }), R11.pii.prepareForAi(t, { known }));
  assert.equal(R11sin.pii.prepareForAi(t, { known }).text, "J.P.. Paciente: A.L.. RFC [RFC]");
  /* texto con e + acento combinado: con normalize se compone; sin normalize se quitan las marcas */
  assert.equal(R11.pii.prepareForAi("Paciente: José Perez").text, "Paciente: J.P.");
  assert.equal(R11sin.pii.prepareForAi("Paciente: José Perez").text, "Paciente: J.P.");
});

/* ===================================================================== f) correcciones de la auditoria (A1-A11, M1-M3, B1) */
const NEG = (t, o) => { const r = P(t, o); assert.equal(r.blocked, false, t + " no debe bloquear: " + J(r.blockReasons)); assert.equal(r.text, t, "se cambio un texto limpio: " + J(r.text)); return r; };
const POSF = (t, esperado, prohibidos, o) => { const r = P(t, o); assert.equal(r.blocked, false, t + " bloqueo: " + J(r.blockReasons)); assert.equal(r.text, esperado, t); (prohibidos || []).forEach((x) => assert.ok(r.text.indexOf(x) === -1, t + ": sobrevive " + J(x))); const r2 = P(r.text, o); assert.equal(r2.text, r.text, t + ": no idempotente"); assert.equal(r2.redactions.length, 0, t + ": segunda pasada redacta"); return r; };
const BLOCKS = (t, razon) => { const r = P(t); assert.equal(r.blocked, true, t + " debia bloquear: " + J(r.text)); assert.equal(r.ok, false); assert.equal(r.text, ""); if (razon) assert.ok(r.blockReasons.indexOf(razon) !== -1, J(r.blockReasons)); };
const SIGLAS = ["DM", "DM2", "HAS", "HTA", "IAM", "EVC", "VIH", "EPOC", "ERC", "IRC", "Rh", "Ca", "Cáncer", "VDRL", "TB", "LES", "AR", "ICC", "FA", "TEP", "TVP", "SAOS", "VO", "IV", "IM", "SC"];

test("f) A1: siglas clinicas, palabras seguidas de digito y notas en MAYUSCULAS no son nombre", () => {
  ["Madre: DM2, HAS", "Madre: Ca de mama", "Madre: Rh negativo", "Padre: IAM", "PACIENTE HEMODINAMICAMENTE ESTABLE",
    "PACIENTE POSTOPERADO DE COLECISTECTOMIA LAPAROSCOPICA POR COLECISTITIS", "PACIENTE TOLERA VO"].forEach((t) => NEG(t));
  SIGLAS.forEach((s) => { NEG("Padre: " + s + ", Madre: " + s + " y " + s); NEG("Paciente: " + s); NEG("Familiar: " + s + " " + s); });
  ["PACIENTE: HEMODINAMICAMENTE ESTABLE", "PACIENTE: POSTOPERADO", "Paciente: Tolera VO", "PACIENTE: CONSCIENTE ORIENTADO", "PACIENTE: MASCULINO", "PACIENTE: FEMENINO"].forEach((t) => NEG(t));
  NEG("Paciente: DM2"); NEG("Paciente:\nTA 120/80"); NEG("Paciente:\nSignos vitales estables");
  /* con etiqueta familiar o con solo espacio se exigen 2 palabras de nombre */
  NEG("Madre: Ana"); NEG("Pte. Juan refiere dolor"); NEG("Sra. Rosa refiere");
  POSF("Madre: Ana López Ruiz", "Madre: A.L.R.", ["Ana", "López", "Ruiz"]);
  POSF("PACIENTE: JUAN PEREZ LOPEZ", "PACIENTE: J.P.L.", ["JUAN", "PEREZ", "LOPEZ"]);
  POSF("Paciente: Juan", "Paciente: J.", ["Juan"]);
  POSF("Sr. JUAN PÉREZ LÓPEZ refiere", "Sr. J.P.L. refiere", ["JUAN"]);
  POSF("Paciente: Juan Calle Pérez, TA 120/80", "Paciente: J.C.P., TA 120/80", ["Calle"]);
});

test("f) A2: valores conocidos: nombre completo y pares siempre; palabra sola solo con mayuscula y si no es comun", () => {
  const k1 = { nombre: ["Eva", "Ana", "Iris", "Julio", "Dolores"], apellidos: ["Campos", "Cortés", "Delgado", "Blanco"] };
  ["campos pulmonares", "cortes axiales", "intestino delgado", "órgano blanco", "dolores abdominales", "EVA 8/10", "ANA positivos", "iris", "FUM 10 de julio", "Campos pulmonares limpios", "escala ASA II, ADA 2026"].forEach((t) => {
    const r = NEG(t, { known: k1 });
    assert.equal(r.redactions.length, 0, t);
  });
  const rw = P("campos pulmonares", { known: k1 });
  assert.ok(rw.warnings.some((w) => w.tipo === "posible nombre conocido" && w.muestra === "campos"), J(rw.warnings));
  /* positivos */
  const k2 = { nombre: "Julio", apellidos: ["Pérez", "Campos"] };
  POSF("Julio Pérez", "J.P.C.", ["Julio", "Pérez"], { known: k2 });
  POSF("JULIO PEREZ y julio perez", "J.P.C. y J.P.C.", ["PEREZ", "perez"], { known: k2 });
  POSF("Perez Julio", "J.P.C.", ["Perez", "Julio"], { known: k2 });
  POSF("la Sra. Campos refiere", "la Sra. J.P.C. refiere", ["Campos"], { known: k2 });
  POSF("Dra. Campos y Pérez", "Dra. J.P.C. y J.P.C.", ["Campos", "Pérez"], { known: k2 });
  POSF("campos pulmonares, la Sra. Campos", "campos pulmonares, la Sra. J.P.C.", ["Sra. Campos"], { known: k2 });
  const k3 = { nombre: "María del Carmen", apellidos: ["León", "Ruiz"] };
  POSF("Maria del Carmen Leon Ruiz; LEON; ruiz", "M.C.L.R.; M.C.L.R.; ruiz", ["Carmen", "LEON"], { known: k3 });
  assert.ok(P("Paciente León", { known: k3 }).text.indexOf("León") === -1, "León es apellido real: no esta en la lista de palabras comunes");
  assert.ok(P("Rosa Ibarra", { known: { nombre: "Ana", apellidos: "Ibarra" } }).text.indexOf("Ibarra") === -1);
});

test("f) M1: folio conocido corto o numerico solo tras etiqueta (o segmento de Identificacion)", () => {
  const known = { folio: ["1000"] };
  NEG("Hartmann 1000 mL", { known });
  NEG("Hartmann 1000 mL y FC 1000", { known });
  POSF("Exp. 1000", "Exp. [EXP]", ["1000"], { known });
  POSF("Folio de ingreso: 1000; Hartmann 1000 mL", "Folio de ingreso: [EXP]; Hartmann 1000 mL", [], { known });
  POSF("Identificación: Hombre | 1000 | 40 a", "Identificación: Hombre | [EXP] | 40 a", [], { known });
  POSF("Folio ABX-9001 y abx-9001", "Folio [EXP] y [EXP]", ["9001"], { known: { folio: "ABX-9001" } });
  NEG("Solicito 12345678 mL", { known: { folio: "12345678" } });
  POSF("Expediente No. 12345678", "Expediente No. [EXP]", ["12345678"], { known: { folio: "12345678" } });
});

test("f) A3: col., colonia, av., fracc., priv., cda., calz. solo abren domicilio con mayuscula no clinica o con contexto", () => {
  ["Rx col. lumbar: listesis L4-L5, sin fractura", "Col. total 240 mg/dL, TG 300", "colonia 100 000 UFC/mL E. coli", "Colonia 100 000 UFC/mL", "Col. LDL 130 mg/dL, HDL 40",
    "Rx col. cervical sin lesiones; col. dorsal normal", "Col. Cervical con espasmo", "Col. Lumbar sin desviaciones", "Col. Torácica y Col. Vertebral normales", "colonia de bacterias; calle de la ciudad"].forEach((t) => NEG(t));
  POSF("Col. Centro", "[DOMICILIO]", ["Centro"]);
  POSF("Av. Juárez 5", "[DOMICILIO]", ["Juárez"]);
  POSF("Fracc. Las Flores", "[DOMICILIO]", ["Flores"]);
  POSF("Colonia Centro, Uriangato", "[DOMICILIO]", ["Centro", "Uriangato"]);
  POSF("Calle Reforma 12, col. centro, C.P. 38980", "[DOMICILIO]", ["centro", "38980"]);
  POSF("Domicilio: Calle Reforma 12, col. centro. Dx: HTA", "[DOMICILIO]. Dx: HTA", ["centro"]);
  POSF("Priv. Hidalgo 2\nCda. Sur 3\nCalz. Independencia 7\nFC 83", "[DOMICILIO]\n[DOMICILIO]\n[DOMICILIO]\nFC 83", ["Hidalgo", "Sur 3", "Independencia"]);
  /* apellido Calle: no borra lo que sigue */
  POSF("Paciente: Juan Calle Pérez, TA 120/80", "Paciente: J.C.P., TA 120/80", ["Calle"]);
  POSF("Nombre: Ana Calle Ruiz. FC 83, TA 120/80", "Nombre: A.C.R.. FC 83, TA 120/80", ["Calle"]);
});

test("f) A4: CURP y RFC (13 y 10) con guiones, puntos o espacios entre bloques; CURP conocida", () => {
  POSF("CURP XEXX-010101-HNEXXX-A4", "CURP [CURP]", ["010101"]);
  POSF("CURP XEXX 010101 H NEXXX A4 y XEXX.010101.HNEXXX.A4", "CURP [CURP] y [CURP]", ["010101"]);
  POSF("RFC XEXX-010101-XX1", "RFC [RFC]", ["010101"]);
  POSF("RFC XEXX 010101 XX1", "RFC [RFC]", ["010101"]);
  POSF("RFC XEXX-010101", "RFC [RFC]", ["010101"]);
  POSF("R.F.C.: XEXX.010101.XX1; RFC XEX-010101-XX1", "R.F.C.: [RFC]; RFC [RFC]", ["010101"]);
  POSF("CURP: xexx-010101-hnexxx-a4", "CURP: [CURP]", ["010101"]);
  POSF("la CURP es XEXX-010101-HNEXXX-A4.", "la CURP es [CURP].", ["010101"], { known: { curp: "XEXX010101HNEXXXA4" } });
  POSF("dato X E X X 0 1 0 1 0 1 H N E X X X A 4", "dato [CURP]", ["010101"], { known: { curp: "XEXX010101HNEXXXA4" } });
  NEG("RFC y CURP solicitados; TA 120/80 FC 83");
  NEG("Cama 010101 ocupada; folio fiscal pendiente");
});

test("f) A5: telefono con etiqueta y hasta 3 palabras; sin etiqueta 3-3-2-2 y 2-2-2-2-2 bloquean", () => {
  POSF("Avisar a su hija al 449 000 00 00", "Avisar a su hija al [TEL]", ["449", "00 00"]);
  POSF("Teléfono de contacto: 449 000 00 00", "Teléfono de contacto: [TEL]", ["449"]);
  POSF("Tel. casa 456 00 00", "Tel. casa [TEL]", ["456"]);
  POSF("Tel de la abuela 456 00 00", "Tel de la abuela [TEL]", ["456"]);
  POSF("Cel 4490000000 y whats 449 00 000 00 y contacto: 000-0000", "Cel [TEL] y whats [TEL] y contacto: [TEL]", ["4490000000", "000-0000"]);
  POSF("Avisar al 449 000 0000", "Avisar al [TEL]", ["449"]);
  BLOCKS("55 00 00 00 00", "telefono");
  BLOCKS("Paciente estable. 449 000 00 00. Alta mañana", "telefono");
  BLOCKS("449-000-00-00");
  BLOCKS("33.00.00.00.00");
  NEG("Glucometrías 110 120 90 85");
  NEG("Glucometrías 110 120 90 85 y 98 87 76 65 54; TA 120/80 130/85 110/70");
  NEG("Tel 120 80; cel 3 veces; al 100 200 300 mg");
  NEG("Fecha 03-12-26-14-30 y 12 05 26 10 30");
});

test("f) R1-R3: Px es pronostico; \"al\" de telefono; padecimientos tras etiqueta familiar", () => {
  ["Px: Reservado a evolución", "PX: BUENO PARA LA VIDA", "Pronóstico: Bueno para la función", "Px malo, favorable; Px ligado a evolución; Px regular"].forEach((t) => NEG(t));
  ["Glucometrías al ingreso 180 220 250 140", "Hb al ingreso 9.8 10.2 11.5 12.0", "al egreso 120 130 140 150", "al turno 90 100 110 120", "Llamar al 9.8 10.2 11.5 12.0"].forEach((t) => NEG(t));
  POSF("Avisar a su hija al 449 000 00 00", "Avisar a su hija al [TEL]", ["449"]);
  POSF("Llamar a la familia al 449 000 0000", "Llamar a la familia al [TEL]", ["449"]);
  POSF("Comunicarse al 55 0000 0000", "Comunicarse al [TEL]", ["0000"]);
  ["Madre: Artritis Reumatoide", "PADRE: INSUFICIENCIA RENAL CRONICA", "Padre: Cardiopatía Isquémica", "Madre: Finada por Cáncer", "Padre: Lupus", "Madre: Niega", "Padre: Hipotiroidismo Primario", "MADRE: DEPRESION", "Madre: Sana", "Padre: Vivo"].forEach((t) => NEG(t));
  POSF("Madre: Ana López Ruiz", "Madre: A.L.R.", ["Ana", "López"]);
});

test("f) A6: espacios Unicode, guiones raros y digitos de ancho completo se normalizan antes de detectar", () => {
  POSF("Tel 449\u00A0000\u00A00000", "Tel [TEL]", ["449"]);
  POSF("CURP XEXX010101\u00A0HNEXXXA4", "CURP [CURP]", ["010101"]);
  POSF("CURP XEXX010101HNEXXX\u2009A4", "CURP [CURP]", ["010101"]);
  POSF("Tel 449\u2000000\u2002 0000", "Tel [TEL]", ["449"]);
  POSF("Tel 449\u202F000\u205F0000\u3000fin", "Tel [TEL] fin", ["449"]);
  POSF("Tel 449\u200B000\u200B0000", "Tel [TEL]", ["449"]);
  POSF("RFC XEXX\u2010010101\u2013XX1", "RFC [RFC]", ["010101"]);
  POSF("CURP XEXX\u2012010101\u2014HNEXXX\u2015A4", "CURP [CURP]", ["010101"]);
  POSF("NSS 00\u221200\u221200\u22120000\u22120", "NSS [NSS]", ["0000"]);
  POSF("tel \uFF14\uFF14\uFF19\uFF10\uFF10\uFF10\uFF10\uFF10\uFF10\uFF10", "tel [TEL]", ["\uFF14"]);
  POSF("Exp. \uFF11\uFF12\uFF13\uFF14\uFF15", "Exp. [EXP]", ["\uFF11"]);
  /* sin NFKC: una ligadura o simbolo compatible no se toca */
  assert.equal(P("Hb 13 \u2154 g/dL").text, "Hb 13 \u2154 g/dL");
  assert.ok(!/NFKC/.test(SRC11.replace(/\/\*[\s\S]*?\*\//g, "")), "no se usa NFKC");
});

test("f) A7: Elaboro:/ELABORO: con acento, ningun \\b tras letra acentuada en la seccion estricta", () => {
  assert.equal(P("Elaboró: Dr. Prueba\nTA 120/80").text, "TA 120/80");
  assert.equal(P("ELABORÓ: DR. PRUEBA\nFC 83\n  elaboró: x").text, "FC 83");
  assert.equal(P("Elabora: Dr. Prueba").text, "");
  NEG("Elaboración de la nota por el médico"); NEG("Elaboraron el plan");
  const ini = SRC11.indexOf("pii.prepareForAi (ra-estricto)"), fin = SRC11.indexOf("autodiagnostico */");
  assert.ok(ini > 0 && fin > ini);
  const sec = SRC11.slice(ini, fin);
  assert.ok(sec.indexOf("\\b") === -1, "queda un \\b en la seccion estricta (no funciona tras una letra con acento)");
});

test("f) A8: abreviaturas Ma. Fco. Gpe. y similares dentro del nombre", () => {
  POSF("Paciente: Ma. Guadalupe López Ruiz", "Paciente: M.G.L.R.", ["Guadalupe", "López", "Ruiz", "Ma."]);
  POSF("Paciente: Fco. Javier Díaz", "Paciente: F.J.D.", ["Javier", "Díaz", "Fco"]);
  POSF("Sra. Ma. del Carmen Ruiz", "Sra. M.C.R.", ["Carmen", "Ruiz"]);
  POSF("Paciente: Gpe. Torres", "Paciente: G.T.", ["Gpe", "Torres"]);
  POSF("Fco. Javier Díaz ingresa por dolor", "F.J.D. ingresa por dolor", ["Javier", "Díaz"]);
  POSF("Gpe. Torres refiere cefalea", "G.T. refiere cefalea", ["Torres"]);
  POSF("Nombre: Alej. Pérez Gómez", "Nombre: A.P.G.", ["Pérez"]);
  POSF("Paciente: J. Pérez, TA 120/80", "Paciente: J.P., TA 120/80", ["Pérez"]);
  NEG("Dx. HTA. Ingresa estable");
});

test("f) A9: expediente, folio, afiliacion y NSS con palabras intermedias o grupos de digitos", () => {
  POSF("Expediente clínico: 12345", "Expediente clínico: [EXP]", ["12345"]);
  POSF("Folio de ingreso: 123456", "Folio de ingreso: [EXP]", ["123456"]);
  POSF("No. de registro hospitalario: 778899", "No. de registro hospitalario: [EXP]", ["778899"]);
  POSF("Exp. HGZ 12345", "Exp. HGZ [EXP]", ["12345"]);
  POSF("Folio de atención IMSS 5566778", "Folio de atención IMSS [EXP]", ["5566778"]);
  POSF("Expediente de registro SINBA: 998877", "Expediente de registro SINBA: [EXP]", ["998877"]);
  POSF("NSS 12345 678901", "NSS [NSS]", ["12345", "678901"]);
  POSF("No. de seguro social 123 456 789 01 y NSS: 00000000000", "No. de seguro social [NSS] y NSS: [NSS]", ["789"]);
  POSF("No. de afiliación: 1234 5678 901", "No. de afiliación: [EXP]", ["1234", "5678", "901"]);
  POSF("Afiliación 1234 5678 901 y póliza 123 456 789", "Afiliación [EXP] y póliza [EXP]", ["1234", "456"]);
  NEG("Registro de signos TA 120/80");
  NEG("Registro de signos vitales: TA 120/80 FC 83");
  NEG("Registro TA 120/80, folio fiscal pendiente, Exp física normal");
  NEG("Registro FC 83 FR 18");
  /* bloqueo residual: 11 o mas digitos con separadores simples */
  BLOCKS("clave 12345 678901 sin etiqueta", "numero largo");
  BLOCKS("clave 1234-5678-901", "numero largo");
  NEG("Glucosa 110 120 130 140 150 mg/dL; Plt 250 000");
  NEG("Leu 12.5 13.2 14.1 11.0 10.4 9.8");
});

test("f) A10: fechas de nacimiento con mzo, de, punto alrededor de la abreviatura", () => {
  POSF("FN: 12/MZO/1980", "FN: [FNAC]", ["1980", "MZO"]);
  POSF("F. nac.: 12 de dic. de 1980", "F. nac.: [FNAC]", ["1980", "dic"]);
  POSF("Fecha de nacimiento 12 de sept. 1980", "Fecha de nacimiento [FNAC]", ["1980", "sept"]);
  POSF("FN 12-mzo-80 y nac. 3 de ene. del 1975", "FN [FNAC] y nac. [FNAC]", ["1980", "1975"]);
  POSF("Fecha de nacimiento: 12 de septiembre de 1980", "Fecha de nacimiento: [FNAC]", ["1980"]);
  NEG("FUM 10 de julio; ingreso 3 de dic. de 2026; alta 12/MZO/2026");
  const known = { fnac: "1980-03-12" };
  POSF("nació el 12 de mzo. de 1980 y 12/03/1980", "nació el [FNAC] y [FNAC]", ["1980"], { known });
});

test("f) A11: Direccion: / dir. abren domicilio", () => {
  POSF("Dirección: Hidalgo 12, Centro, Uriangato", "[DOMICILIO]", ["Hidalgo", "Uriangato"]);
  POSF("Direccion: Hidalgo 12\nTA 120/80", "[DOMICILIO]\nTA 120/80", ["Hidalgo"]);
  POSF("dir.: Morelos 5, col. Centro; FC 83", "[DOMICILIO]; FC 83", ["Morelos"]);
  NEG("Dirección médica del hospital; dirección de la nota");
});

test("f) M2: Céd: / Céd. Prof. a mitad de linea; Unidad solo con dos puntos", () => {
  POSF("Dr. Prueba, Céd. Prof. 1234567. TA 120/80", "Dr. Prueba, . TA 120/80", ["1234567"]);
  POSF("Nota, Céd: 1234567 FC 83", "Nota, FC 83", ["1234567"]);
  POSF("Atendió Cédula profesional 12345678 y firma", "Atendió y firma", ["12345678"]);
  assert.equal(P("Céd: 1234567\nTA 120/80").text, "TA 120/80");
  assert.equal(P("Cédula profesional 7654321\nTA 120/80").text, "TA 120/80");
  assert.equal(P("Unidad: HGZ 5\nUNIDAD DE CUIDADOS: x\nTA 120/80").text, "TA 120/80");
  NEG("Unidad 2 de CE transfundida sin reacciones");
  NEG("Unidades transfundidas: 2 CE");
  NEG("Unidad 2 de CE transfundida sin reacciones\nTA 120/80");
});

test("f) M3: etiquetas de paciente Px, Pcte, Pac., Derechohabiente, Usuario/a, RN hijo/a de, Nombre(s), Nombre y apellidos, salto de linea, Pte.Juan", () => {
  POSF("Pcte Ana Ruiz López", "Pcte A.R.L.", ["Ana", "Ruiz"]);
  POSF("Pac. Luis Soto", "Pac. L.S.", ["Luis", "Soto"]);
  POSF("Derechohabiente Luis Soto Ruiz", "Derechohabiente L.S.R.", ["Luis", "Soto"]);
  POSF("Usuario Pedro Gómez; Usuaria Rosa Gómez Ruiz", "Usuario P.G.; Usuaria R.G.R.", ["Pedro", "Rosa"]);
  POSF("RN hijo de María López", "RN hijo de M.L.", ["María", "López"]);
  POSF("RN hija de Ana Ruiz Soto", "RN hija de A.R.S.", ["Ruiz", "Soto"]);
  POSF("Nombre(s): Juan\nApellidos: Pérez", "Nombre(s): J.\nApellidos: Pérez", ["Juan"]);
  POSF("Nombre y apellidos: Juan Pérez López", "Nombre y apellidos: J.P.L.", ["Juan", "Pérez"]);
  POSF("Paciente:\nJuan Pérez\nTA 120/80", "Paciente:\nJ.P.\nTA 120/80", ["Juan", "Pérez"]);
  POSF("Pte.Juan Pérez López", "Pte.J.P.L.", ["Juan", "Pérez"]);
  POSF("Pacte.Juan", "Pacte.Juan", []);
  NEG("Px: Reservado a evolución; Pac. con fiebre; Usuario de silla de ruedas; Derechohabiente del IMSS; Pte. estable");
});

test("f) B1: los datos de prueba son evidentemente ficticios", () => {
  const todo = SRC11 + fs.readFileSync(__filename, "utf8");
  [["Edgar", " X"], ["GAXM", "800101"], ["ABCD", "800101"], ["a@b", ".mx"], ["449", "1234567"], ["ABCDEF", "12345678"]].map((x) => x.join("")).forEach((x) => assert.ok(todo.indexOf(x) === -1, "dato de prueba no ficticio: " + x));
  assert.ok(/Dr\. Prueba/.test(SRC11));
  /* ningun correo del codigo ni de la prueba sale de ejemplo.invalid */
  const correos = (todo.match(/[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}/g) || []).filter((c) => !/@ejemplo\.invalid$/.test(c));
  eq(correos, []);
});

test("f) corpus negativo general: todos los negativos de la auditoria juntos en una nota realista quedan intactos", () => {
  const nota = [
    "NOTA DE EVOLUCION",
    "PACIENTE HEMODINAMICAMENTE ESTABLE, POSTOPERADO DE COLECISTECTOMIA LAPAROSCOPICA POR COLECISTITIS. PACIENTE TOLERA VO",
    "Antecedentes heredofamiliares: Madre: DM2, HAS. Madre: Ca de mama. Madre: Rh negativo. Padre: IAM.",
    "Rx col. lumbar: listesis L4-L5, sin fractura. Col. total 240 mg/dL, TG 300. Urocultivo: colonia 100 000 UFC/mL E. coli.",
    "Glucometrías 110 120 90 85. Registro de signos TA 120/80 FC 83 FR 18.",
    "Unidad 2 de CE transfundida sin reacciones. Hartmann 1000 mL para 8 h.",
    "Torax: campos pulmonares limpios. TAC: cortes axiales sin lesion. Abdomen: intestino delgado sin dilatacion. Ojo: iris normal. Ginecologia: FUM 10 de julio.",
    "Dolor: dolores abdominales, EVA 8/10. Inmunologia: ANA positivos. Escala ASA II. Tumor de organo blanco.",
    "Px: Reservado a evolución. PX: BUENO PARA LA VIDA. Pronóstico: Bueno para la función.",
    "Glucometrías al ingreso 180 220 250 140. Hb al ingreso 9.8 10.2 11.5 12.0. Al egreso 120 130 140 150; al turno 90 100 110 120.",
    "Madre: Artritis Reumatoide. PADRE: INSUFICIENCIA RENAL CRONICA. Padre: Cardiopatía Isquémica. Madre: Finada por Cáncer.",
    "Ingreso 03/12/2026, alta 05-12-2026. Ketorolaco 30 mg IV c/8 h por 3 días, paracetamol 1 g VO c/6 h. Mallampati II, Glasgow 15."
  ].join("\n");
  const r = P(nota);
  assert.equal(r.blocked, false, J(r.blockReasons));
  assert.equal(r.text, nota);
  assert.equal(r.redactions.length, 0, J(r.redactions));
  /* y con una ficha cuyos valores son palabras comunes: sigue intacto (solo avisos) */
  const rk = P(nota, { known: { nombre: ["Eva", "Ana", "Iris", "Julio", "Dolores"], apellidos: ["Campos", "Cortés", "Delgado", "Blanco"] } });
  assert.equal(rk.blocked, false);
  assert.equal(rk.text, nota);
  assert.ok(rk.warnings.some((w) => w.tipo === "posible nombre conocido"));
});

test("e) corpus mixto realista: un caso clinico completo sale sin identificadores", () => {
  const nota = [
    "Elabora: Dr. Prueba | Céd. 1234567", "Unidad / Servicio: Urgencias",
    "Paciente: María de los Ángeles Gómez-Ruiz, FN 12-MAR-80, curp xexx010101mnexxxa4, NSS 00-00-00-0000-0, RFC XEXX010101AB1.",
    "Exp. A-12345, tel 449 00 000 00, correo maria@ejemplo.invalid. Domicilio: Calle Hidalgo 5, Col. Centro, C.P. 38980",
    "Familiar: Pedro Gómez Soto, cel (449) 000-0000.",
    "TA 120/80 FC 83 FR 18 T 36.8 SpO2 94% Glasgow 15 Murphy + Leu 12.5 Hb 13.2 J18.9 Ketorolaco 30 mg c/8 h. Ingreso 03/12/2026."
  ].join("\n");
  const r = P(nota);
  assert.equal(r.ok, true, J(r));
  ["Elabora", "1234567", "Urgencias", "María", "Gómez", "12-MAR", "xexx", "0000-0", "XEXX", "12345", "000 00", "@ejemplo", "Hidalgo", "38980", "Pedro", "Soto", "000-0000"].forEach((p) => assert.ok(r.text.indexOf(p) === -1, p + " sobrevive:\n" + r.text));
  ["TA 120/80", "FC 83", "FR 18", "SpO2 94%", "Glasgow 15", "Murphy +", "Leu 12.5", "Hb 13.2", "J18.9", "30 mg c/8 h", "03/12/2026"].forEach((p) => assert.ok(r.text.indexOf(p) !== -1, p + " se perdio:\n" + r.text));
  const r2 = P(r.text);
  assert.equal(r2.text, r.text);
});
