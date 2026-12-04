/* Pruebas del nucleo compartido RACore 1.0.0 (core/ra-core-1.0.js).
   Correr:  node --test pruebas/ra-core.test.cjs     (Node 18+ con globalThis.crypto)
   Compara el nucleo contra el codigo VIEJO de las apps, extraido de `git show 4f497a8:apps/<id>/index.html`. */
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const nodeCrypto = require("crypto");
const V = require("./ra-core-viejo.cjs");
const OLD = require("./ra-core-viejo-respaldos.cjs");

const CORE_PATH = path.join(V.ROOT, "core", "ra-core-1.0.js");
const CORE_SRC = fs.readFileSync(CORE_PATH, "utf8");
/* sha256 fijado: el archivo publicado es inmutable. Una version nueva es un archivo nuevo, nunca se edita este. */
const CORE_SHA256 = "de3cab751ea128a1e4731b8d751d2fbc359571f226606b561dfc9c3275224bfa";

const J = (x) => JSON.stringify(x);
const eq = (a, b, msg) => assert.equal(J(a), J(b), msg);

/* ---------- carga del nucleo en un contexto con window/crypto/TextEncoder/btoa/atob ---------- */
let touched = [];
function loadCore() {
  const sb = { crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, console, Promise, Uint8Array };
  sb.window = sb;
  ["localStorage", "sessionStorage", "document"].forEach((n) => {
    Object.defineProperty(sb, n, { get() { touched.push(n); throw new Error("el nucleo no debe tocar " + n); }, configurable: true });
  });
  const ctx = vm.createContext(sb);
  vm.runInContext(CORE_SRC, ctx, { filename: "ra-core-1.0.js" });
  return ctx;
}
const ctxCore = loadCore();
const RAC = ctxCore.window.RACore;

/* ===================================================================== a) ES5 */
function stripCommentsAndStrings(code) {
  let out = "", i = 0, prev = "";
  const regexAfter = "(,=:[!&|?{};+-*%<>~^";
  while (i < code.length) {
    const c = code[i], n = code[i + 1];
    if (c === "/" && n === "/") { while (i < code.length && code[i] !== "\n") i++; continue; }
    if (c === "/" && n === "*") { const e = code.indexOf("*/", i + 2); i = e < 0 ? code.length : e + 2; continue; }
    if (c === '"' || c === "'") {
      const q = c; i++;
      while (i < code.length && code[i] !== q) { if (code[i] === "\\") i++; i++; }
      i++; out += '""'; prev = '"'; continue;
    }
    if (c === "`") { out += "`"; i++; continue; } /* se deja para que la regla de plantillas lo atrape */
    if (c === "/") {
      const lastWord = /(?:return|typeof|case)\s*$/.test(out);
      if (!prev || regexAfter.indexOf(prev) !== -1 || lastWord) { /* literal de expresion regular */
        i++; let cls = false;
        while (i < code.length) {
          const d = code[i];
          if (d === "\\") { i += 2; continue; }
          if (d === "[") cls = true; else if (d === "]") cls = false;
          else if (d === "/" && !cls) break;
          i++;
        }
        i++;
        while (/[a-z]/i.test(code[i] || "")) i++;
        out += "/R/"; prev = "/"; continue;
      }
    }
    out += c;
    if (!/\s/.test(c)) prev = c;
    i++;
  }
  return out;
}
test("a) sintaxis ES5: sin =>, let, const, class, plantillas, async/await, spread, desestructuracion ni APIs ES6 de cadenas/arreglos", () => {
  new vm.Script(CORE_SRC); /* debe parsear */
  const code = stripCommentsAndStrings(CORE_SRC);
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
  assert.ok(/^\s*\(function \(root\) \{\s*"use strict";/m.test(CORE_SRC), "IIFE estricta");
  assert.ok(!/[^\x00-\x7F]/.test(CORE_SRC), "archivo solo ASCII (acentos como \\u00XX)");
});

/* ===================================================================== b) sin localStorage */
test("b) cargar el nucleo no toca localStorage, sessionStorage ni document", () => {
  eq(touched, []);
  assert.equal(ctxCore.window.RA_CORE_VERSION, "1.0.0");
  assert.equal(RAC.version, "1.0.0");
  ["keys", "crypto", "backup", "bridge", "rol", "pii"].forEach((k) => assert.ok(RAC[k], "falta " + k));
  eq(Object.keys(RAC.backup.formats), ["a-v2", "psiq-v1", "urg-v1", "geri-v1", "anest-v1"]);
  eq(RAC.pii.profiles, ["mg", "a4", "oftalmo", "orl-legacy", "psiq", "urg", "geri", "anest"]);
  /* tambien carga como modulo de Node */
  const M = require(CORE_PATH);
  assert.equal(M.version, "1.0.0");
});

/* ===================================================================== c) sha256 */
test("c) sha256 fijado de core/ra-core-1.0.js (archivo inmutable)", () => {
  const sha = nodeCrypto.createHash("sha256").update(fs.readFileSync(CORE_PATH)).digest("hex");
  assert.equal(sha, CORE_SHA256, "core/ra-core-1.0.js cambio: es inmutable; una version nueva es un archivo nuevo");
});

/* ===================================================================== d) equivalencia */
const A_APPS = ["mg", "cx", "gyo", "mi", "pedi", "orl", "oftalmo", "radio"];
function preludeA(id) {
  const s = V.src(id);
  return [/^\s*const APP_META = .*$/m, /^\s*const K = .*$/m, /^\s*const APP_KEY = .*$/m, /^\s*const KA = .*$/m, /^\s*const RA_SHARED = .*$/m, /^\s*const RA_LEGACY_OWN = .*$/m]
    .map((re) => V.grab(s, re).replace(/^const /, "var ")).join("\n") + (/const BRIDGE_SPECIALTY = .*/.test(s) ? "\n" + V.grab(s, /^\s*const BRIDGE_SPECIALTY = .*$/m).replace(/^const /, "var ") : "");
}
function oldA(id, extraNames) {
  const s = V.src(id);
  const names = ["raIsShared", "raIsOwn", "raBackupTarget", "raBridgeText", "raRolRead", "raRolMerge", "raMigrateLegacy", "normalizeUrl"].concat(extraNames || []);
  const ctx = V.load(preludeA(id) + "\n" + names.map((n) => V.extractFn(s, n)).join("\n"));
  const o = vm.runInContext("({APP_META: APP_META, APP_KEY: APP_KEY, KA: KA, RA_LEGACY_OWN: RA_LEGACY_OWN})", ctx);
  return { ctx, meta: o.APP_META, appKey: o.APP_KEY, KA: o.KA, legacy: o.RA_LEGACY_OWN };
}

const KEY_CASES = [
  "ra_v1_theme", "ra_v1_conn_mode", "ra_v1_proxy_url", "ra_v1_proxy_token", "ra_v1_apikey", "ra_v1_model", "ra_v1_rol", "ra_v1_hist_ttl",
  "ra_v1_med_nombre", "ra_v1_med_titulo_prof", "ra_v1_med_cedula", "ra_v1_med_", "ra_v1_med", "ra_v1_medico",
  "ra_v1_mg_fichas", "ra_v1_cx_fichas", "ra_v1_gyo_history", "ra_v1_mi_x", "ra_v1_pedi_x", "ra_v1_orl_x", "ra_v1_oftalmo_x", "ra_v1_radio_x", "ra_v1_psiq_fichas", "ra_v1_mgx_fichas", "ra_v1_mg",
  "ra_v1_fichas", "ra_v1_active_ficha", "ra_v1_history", "ra_v1_modules", "ra_v1_zz_history", "ra_v1_zz_fichas", "ra_v1_", "ra_v1", "theme", "tyo_x", "anest_x", "",
  null, undefined, 5, {}, [], true
];
const APP_IDS = ["mg-assist", "cx-assist", "gyo-assist", "mi-assist", "pedi-assist", "orl-assist", "oftalmo-assist", "radio-assist", "otra-assist", undefined, null, ""];

A_APPS.forEach((id) => {
  test("d) plantilla A (" + id + "): raIsShared, raIsOwn, raBackupTarget, raMigrateLegacy iguales al viejo", () => {
    const o = oldA(id);
    const bo = { appKey: o.appKey, appId: o.meta.id, legacyOwn: o.legacy };
    KEY_CASES.forEach((k) => {
      assert.equal(RAC.keys.isShared(k), o.ctx.raIsShared(k), "isShared " + String(k));
      assert.equal(RAC.keys.isOwn(k, o.appKey), o.ctx.raIsOwn(k), "isOwn " + String(k));
      APP_IDS.forEach((app) => assert.equal(RAC.keys.backupTarget(k, app, bo), o.ctx.raBackupTarget(k, app), "backupTarget " + String(k) + " " + String(app)));
    });
    /* migrateLegacy: mismos datos iniciales, mismo resultado final en el almacen */
    const pairs = o.legacy.map((n) => [o.meta.prefix + n, o.KA(n)]);
    const scenarios = [
      {}, { [pairs[0] ? pairs[0][0] : "x"]: "v1" },
      pairs.reduce((a, p, i) => { a[p[0]] = "viejo" + i; return a; }, {}),
      pairs.reduce((a, p, i) => { a[p[0]] = "viejo" + i; if (i % 2) a[p[1]] = "nuevo" + i; return a; }, {}),
      { ra_v1_theme: "dark", ra_v1_other: "z" }
    ];
    ["/", "/apps/" + id + "/", "/algo/apps/x", "", "/index.html"].forEach((pathname) => {
      scenarios.forEach((init) => {
        Object.keys(o.ctx.__store).forEach((k) => delete o.ctx.__store[k]);
        Object.keys(init).forEach((k) => { o.ctx.__store[k] = init[k]; });
        o.ctx.location.pathname = pathname;
        o.ctx.raMigrateLegacy();
        const st = { d: Object.assign({}, init), getItem(k) { return k in this.d ? this.d[k] : null; }, setItem(k, v) { this.d[k] = String(v); }, removeItem(k) { delete this.d[k]; } };
        RAC.keys.migrateLegacy(pairs, pathname, st);
        eq(Object.assign({}, o.ctx.__store), st.d, "migrateLegacy " + pathname + " " + J(init));
      });
    });
  });
  test("d) plantilla A (" + id + "): raBridgeText, raRolRead, raRolMerge y normalizeUrl iguales al viejo", () => {
    const o = oldA(id);
    BRIDGE_CASES.forEach((d) => assert.equal(RAC.bridge.text(d), o.ctx.raBridgeText(d), "text " + J(d)));
    ROL_CASES.forEach((r) => {
      const old = o.ctx.raRolRead(r), nw = RAC.rol.read(r);
      assert.equal(nw.cada, old.cada, "cada " + J(r));
      assert.equal(nw.inicio, old.inicio, "inicio " + J(r));
      const cur = { nombre: old.nombre, cada: old.cada, inicio: old.inicio, horario: old.horario };
      [null, undefined, {}, { cada: 9, x: 1, pattern: 8, anchor: "q" }, [], "txt"].forEach((prev) => eq(RAC.rol.merge(prev, cur), o.ctx.raRolMerge(prev, cur), "merge " + J(prev)));
    });
    ["", "  https://x.dev/// ", "https://x.dev/api/", null, undefined, 5, "a//b/"].forEach((u) => assert.equal(RAC.bridge.normalizeUrl(u), o.ctx.normalizeUrl(u)));
  });
});

const BRIDGE_CASES = [
  { text: "hola" }, { text: "" }, { text: 5 }, { text: "t", candidates: [{ content: { parts: [{ text: "c" }] } }] },
  { candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }, { text: "c" }] } }] },
  { candidates: [{ content: { parts: [{ text: "a" }, {}, null, { text: 7 }, { text: "z" }] } }] },
  { candidates: [{ content: { parts: [] } }] }, { candidates: [{ content: {} }] }, { candidates: [{}] }, { candidates: [] }, { candidates: "x" },
  { candidates: [{ content: { parts: "x" } }] }, { ok: true, text: "R", specialty: "mg" }, { ok: true, text: "", specialty: "mg", candidates: [{ content: { parts: [{ text: "Q" }] } }] },
  {}, null, undefined, "str", 5, [], { error: "x" }, { text: null, candidates: null }
];
const ROL_CASES = [
  { cada: 3, inicio: "2026-01-01" }, { pattern: 5, anchor: "2026-02-02" }, { freq: 6, start: "2026-03-03" }, { cada: "7" }, { cada: 0, pattern: 2 }, {}, null, undefined, "str", 5, [],
  { cada: "abc" }, { inicio: "2026-03-03", anchor: "zzz", start: "q" }, { cada: 2, pattern: 9, freq: 11, inicio: "a", anchor: "b", start: "c" }, { pattern: 3, cada: 8, anchor: "A", inicio: "I" },
  { nombre: "N", horario: "H", cada: 4 }, { anchor: "solo-anchor" }, { start: "solo-start" }, { freq: 3 }, { cada: -2, inicio: "x" }, { cada: 1.5 }
];

test("d) rol: Psiq, Urg y Geri iguales al viejo (orden de lectura propio de cada app)", () => {
  const today = "2026-12-03";
  const sp = V.src("psiq"), su = V.src("urg"), sg = V.src("geri");
  const cp = V.load(["raRolPsiq", "raRolMergePsiq"].map((n) => V.extractFn(sp, n)).join("\n"));
  const RA_LEG_URG = V.extractConstBlock(su, /var RA_LEGACY = \[/, /\];/);
  const cu = V.load(RA_LEG_URG + "\n" + ["raRolUrg", "raRolMergeUrg", "raMigrateLegacy"].map((n) => V.extractFn(su, n)).join("\n"));
  const cg = V.load(["raRolGeri", "raRolMergeGeri"].map((n) => V.extractFn(sg, n)).join("\n"));
  ROL_CASES.forEach((r) => {
    /* Psiq: pattern antes que cada, por defecto 3 y hoy. raRolPsiq usa new Date() para "hoy": se compara con la fecha real */
    const realToday = new Date().toISOString().slice(0, 10);
    const op = cp.raRolPsiq(r), np = RAC.rol.read(r, { order: "psiq", def: 3, today: realToday });
    assert.equal(np.cada, op.pattern, "psiq pattern " + J(r)); assert.equal(np.inicio, op.anchor, "psiq anchor " + J(r));
    /* Urg */
    const ou = cu.raRolUrg(r, today), nu = RAC.rol.read(r, { order: "urg", today });
    assert.equal(nu.cada, ou.pattern, "urg " + J(r)); assert.equal(nu.inicio, ou.anchor, "urg " + J(r));
    const ou2 = cu.raRolUrg(r), nu2 = RAC.rol.read(r, { order: "urg" });
    assert.equal(nu2.cada, ou2.pattern); assert.equal(nu2.inicio, ou2.anchor);
    /* Geri: null sin inicio */
    const og = cg.raRolGeri(r), ng = RAC.rol.read(r, { order: "geri", requireInicio: true });
    if (og === null) assert.equal(ng, null, "geri null " + J(r));
    else { assert.equal(ng.cada, og.freq, "geri freq " + J(r)); assert.equal(ng.inicio, og.start, "geri start " + J(r)); }
    /* merge (mismo orden de claves) */
    [null, undefined, {}, { cada: 9, pattern: 8, x: 1 }, [], "t"].forEach((prev) => {
      const curP = { pattern: 3, anchor: "2026-01-01", turno: "G" };
      eq(RAC.rol.merge(prev, curP, { aliases: [["cada", "pattern"], ["inicio", "anchor"]] }), cp.raRolMergePsiq(prev, curP), "psiq merge");
      const curU = { pattern: 5, anchor: "2026-05-05", notes: "n" };
      eq(RAC.rol.merge(prev, curU, { aliases: [["cada", "pattern"], ["inicio", "anchor"]] }), cu.raRolMergeUrg(prev, curU), "urg merge");
      const curG = { start: "2026-06-06", freq: 6, sede: "s", hora: "07:00" };
      eq(RAC.rol.merge(prev, curG, { aliases: [["cada", "freq"], ["inicio", "start"], ["pattern", "freq"], ["anchor", "start"]] }), cg.raRolMergeGeri(prev, curG), "geri merge");
    });
  });
  /* Urg: la migracion con transformacion del rol es la del codigo viejo */
  const pairs = vm.runInContext("RA_LEGACY", cu);
  const rolTransform = (oldK, newK, v) => {
    if (newK === "ra_v1_rol") {
      try {
        const r = JSON.parse(v);
        const rd = RAC.rol.read(r, { order: "urg" });
        v = JSON.stringify(RAC.rol.merge(r, { pattern: rd.cada, anchor: rd.inicio, notes: (r && typeof r === "object" ? r : {}).notes || "" }, { aliases: [["cada", "pattern"], ["inicio", "anchor"]] }));
      } catch (e) {}
    }
    return v;
  };
  const initial = [
    { ra_v1_rol_guardias: J({ freq: 6, start: "2026-02-02", notes: "x" }) },
    { ra_v1_rol_guardias: "no es json" },
    { ra_v1_rol_guardias: J({ cada: 3 }), ra_v1_patients: "[1]", ra_v1_doctor_profile: "{}" },
    { ra_v1_rol_guardias: J({ cada: 3 }), ra_v1_rol: "ya existe" }
  ];
  initial.forEach((init) => {
    ["/", "/apps/urg/"].forEach((pathname) => {
      Object.keys(cu.__store).forEach((k) => delete cu.__store[k]);
      Object.assign(cu.__store, init);
      cu.location.pathname = pathname;
      cu.raMigrateLegacy();
      const st = { d: Object.assign({}, init), getItem(k) { return k in this.d ? this.d[k] : null; }, setItem(k, v) { this.d[k] = String(v); }, removeItem(k) { delete this.d[k]; } };
      RAC.keys.migrateLegacy(pairs, pathname, st, { transform: rolTransform });
      eq(Object.assign({}, cu.__store), st.d, "urg migrate " + pathname + " " + J(init));
    });
  });
  /* Geri: migracion simple */
  const gpairs = vm.runInContext("RA_LEGACY", V.load(V.extractConstBlock(sg, /const RA_LEGACY = \[/, /\];/).replace(/^const /, "var ")));
  const cg2 = V.load(V.extractConstBlock(sg, /const RA_LEGACY = \[/, /\];/).replace(/^const /, "var ") + "\n" + V.extractFn(sg, "raMigrateLegacy"));
  [{ ra_v1_doc_profile: "d", ra_v1_hist: "h" }, { ra_v1_doc_profile: "d", ra_v1_geri_doc: "n" }, {}].forEach((init) => {
    ["/", "/apps/geri/"].forEach((pathname) => {
      Object.keys(cg2.__store).forEach((k) => delete cg2.__store[k]);
      Object.assign(cg2.__store, init); cg2.location.pathname = pathname; cg2.raMigrateLegacy();
      const st = { d: Object.assign({}, init), getItem(k) { return k in this.d ? this.d[k] : null; }, setItem(k, v) { this.d[k] = String(v); }, removeItem(k) { delete this.d[k]; } };
      RAC.keys.migrateLegacy(gpairs, pathname, st);
      eq(Object.assign({}, cg2.__store), st.d, "geri migrate");
    });
  });
});

/* ---- puente: texto de la respuesta por app (codigo en linea de callAiBridge copiado tal cual) ---- */
test("d) bridge.text: igual al viejo en Psiq, Urg, Geri y Anest (cada uno con su orden)", () => {
  /* psiq 4590-4593 */
  const psiq = (data) => (data && data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts && data.candidates[0].content.parts[0] && data.candidates[0].content.parts[0].text) || (data && data.text) || "";
  /* urg 4915-4917 (data nunca es null: viene de resp.json().catch(() => ({}))) */
  const urg = (data) => data.text || (data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts ? data.candidates[0].content.parts.map(function (p) { return p.text || ""; }).join("") : "");
  /* geri 4592 */
  const geri = (data) => data.text || (data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts && data.candidates[0].content.parts[0] && data.candidates[0].content.parts[0].text) || "";
  /* anest 1603-1605 (sin respaldo en data.text) */
  const anest = (data) => data && data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts && data.candidates[0].content.parts[0] && data.candidates[0].content.parts[0].text;
  const stringy = BRIDGE_CASES.filter((d) => !(d && d.candidates && d.candidates[0] && d.candidates[0].content && Array.isArray(d.candidates[0].content.parts) && d.candidates[0].content.parts.some((p) => p && p.text !== undefined && typeof p.text !== "string")));
  BRIDGE_CASES.forEach((d) => {
    assert.equal(RAC.bridge.text(d, { order: "candidates", parts: "first" }), psiq(d), "psiq " + J(d));
    if (d && typeof d === "object") {
      assert.equal(RAC.bridge.text(d, { order: "text", parts: "first" }), geri(d), "geri " + J(d));
    }
    assert.equal(RAC.bridge.text(d, { order: "candidates", parts: "first", textFallback: false }), anest(d) || "", "anest " + J(d));
  });
  stringy.filter((d) => d && typeof d === "object" && !(typeof d.text !== "undefined" && typeof d.text !== "string")).forEach((d) => {
    let ov; try { ov = urg(d); } catch (e) { return; } /* el viejo lanza con partes mal formadas; el nucleo es mas tolerante */
    assert.equal(RAC.bridge.text(d), ov, "urg " + J(d));
  });
});

test("d) bridge: body y headers iguales al viejo (orl, oftalmo, radio, Psiq, Urg, Geri, Anest)", () => {
  const sorted = (o) => J(Object.keys(o).sort().map((k) => [k, o[k]]));
  const mk = (id) => {
    const s = V.src(id);
    const names = [/function bridgeBody\(/.test(s) ? "bridgeBody" : "buildBridgeBody"].concat(/function bridgeHeaders/.test(s) ? ["bridgeHeaders"] : []);
    return V.load(preludeA(id) + "\n" + names.map((n) => V.extractFn(s, n)).join("\n"));
  };
  const inputs = [{ task: "texto", prompt: "p" }, { prompt: "p", contents: [{ role: "user" }], systemInstruction: "s" }, { task: "vision", prompt: "x", contents: [1] }, {}, { systemInstruction: { parts: [] } }];
  /* orl, oftalmo y radio */
  const orl = mk("orl"), oft = mk("oftalmo"), rad = mk("radio");
  inputs.forEach((f) => {
    eq(RAC.bridge.body("otorrinolaringologia", f), orl.buildBridgeBody(f), "orl body");
    eq(RAC.bridge.body("oftalmologia", f), oft.buildBridgeBody(f), "oftalmo body");
    eq(RAC.bridge.body("radiologia", f), rad.bridgeBody(f), "radio body");
  });
  /* diferencia conocida: orl solo pone "texto" si task es undefined; oftalmo/radio tambien con ""/null. El nucleo sigue a oftalmo/radio. */
  assert.equal(orl.buildBridgeBody({ task: "" }).task, "");
  assert.equal(RAC.bridge.body("x", { task: "" }).task, "texto");
  ["", "tk", "  tk "].forEach((t) => eq(sorted(RAC.bridge.headers(t)), sorted(oft.bridgeHeaders(t)), "oftalmo headers"));
  /* psiq 4572-4579 y geri 5080-5085: X-RA-Token + X-TyO-Token + X-RA-Specialty */
  const psiqH = (token, sp) => ({ "Content-Type": "application/json", "X-RA-Token": token, "X-TyO-Token": token, "X-RA-Specialty": sp });
  eq(sorted(RAC.bridge.headers("tok-1234567890abcdef", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" })), sorted(psiqH("tok-1234567890abcdef", "psiquiatria")));
  eq(sorted(RAC.bridge.headers("tok-1234567890abcdef", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" })), sorted(psiqH("tok-1234567890abcdef", "geriatria")));
  /* urg 4904-4909 */
  const urgH = (token) => { const headers = { "Content-Type": "application/json", "X-RA-Specialty": "urgencias" }; if (token) { headers["X-RA-Token"] = token; headers["Authorization"] = "Bearer " + token; } return headers; };
  ["", "tk"].forEach((t) => eq(sorted(RAC.bridge.headers(t, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" })), sorted(urgH(t))));
  /* anest 1594-1595 */
  eq(sorted(RAC.bridge.headers("tk", { tokenHeaders: ["X-TyO-Token"] })), sorted({ "Content-Type": "application/json", "X-TyO-Token": "tk" }));
  /* sin specialty el puente no se imita a TyO */
  [undefined, null, "", 0, 5, {}].forEach((sp) => assert.throws(() => RAC.bridge.body(sp, { prompt: "x" })));
  assert.throws(() => RAC.bridge.body());
});

/* ---- PII ---- */
const FOLIOS = ["", "123", "12345", "98765", " 98765 ", ["12345", "67890"], ["83", "12345"], null, undefined, "Ñandú1", "A-12/3", "1234", "x.y*z", 12345];
const STRIP_TEXTS = [
  "Elabora: Dr. Pérez\nIdentificación: Masculino | 12345 | alergias: ninguna\nFC 83 lpm, folio 12345.\nCama 83 12345 | otra",
  "Nota de evolución\nElabora: Dra. X | cédula 1234567\nPaciente cama 98765 estable. FC 83\n  12345  ",
  "Identificación: Mujer | 98765 | 30 años | 12345\nElabora:   algo\nelabora: minúsculas\n  Elabora: con espacios",
  "Unidad Médica: HGZ 5\nUnidad: X\nUnidad de cuidados: UCI\nCéd. 1234567\nCéd.Prof 55\nOD 20/20 folio 98765",
  "ñ12345 y 12345ñ, (12345), 12345, 12345; 123456 y a12345",
  "Línea | 12345 | | otra | 12345 |\nCampo: | 12345 | resto\nTexto   con    espacios 12345   fin   ",
  "", "sin folio ni nada", "FC 83 y 83 y 833\nIdentificación: A | 83 | B", "Identificación: solo", "x.y*z y xAyBz\nA-12/3 y 1234 y 1234.",
  "Línea1\r\nElabora: X\r\n98765\r\nIdentificación: | 98765", null, undefined, 12345, "ÁÉÍÓÚ 12345 ÜÑ áéíóúüñ12345 12345ü", "IDENTIFICACIÓN: M | 98765", "elabora:  Dr. | 98765"
];
const DETECT_TEXTS = [
  "", "texto limpio sin datos", "CURP GAXM800101HDFRRL09", "curp gaxm800101hdfrrl09", "NSS 12345678901 largo", "11111111111", "1234567890", "123456789012",
  "RFC ABCD800101AB1", "RFC ABC800101AB1 y ñam800101ab1", "tel 4491234567 y +52 449 123 4567", "tel 449-123-4567", "(449) 123 4567", "a@b.mx", "juan@correo.com.mx", "x@y", "@y.mx",
  "exp 12345", "Expediente: 99999", "No. Exp. 1234", "exp.#123", "no exp 12", "folio 12345", "Folio: 98765432",
  "Nac 01/02/1990", "Nacimiento: 1-2-90", "F.N. 01.02.1990", "fn 3/4/2001", "f n 01 / 02 / 90", "Nacimiento 12 de mayo",
  "Paciente: Juan Pérez López", "Nombre completo: María González", "NOMBRE: ANA LOPEZ", "paciente: Luis Gómez Ramírez Soto Cuatro",
  "Calle Reforma 12, Col. Centro, C.P. 38980", "av. Juárez 5", "domicilio Conocido", "Av.Juarez", "colonia x",
  "FC 83 lpm TA 120/80 SpO2 98% T 36.8", "Glucosa 110 mg/dL, Cr 1.2 el 2026-12-03", "Aldrete 10 Bromage 0 Lee Winter", "Dr. Juan Pérez López indicó Paracetamol 500 mg",
  "Valoración Preanestésica del Hospital General de México", "Mallampati II, Cormack-Lehane I, Whitacre 25G",
  "Sr: Pedro Ramírez Gómez cama exp 1234567", "C: Pedro Lopez", "nacido el 01/02/1990 f.nac: 5-6-1980", "Folio ABCD-12345 reg 123456 cama exp 1234AB",
  "CURP GAXM800101HDFRRL09 NSS 12345678901 RFC ABCD800101AB1 tel 4491234567 a@b.mx exp 12345 Nac 01/02/1990 Paciente: Ana Maria Lopez",
  "12 34 56 7890 1", "12-34-56-7890-1", "5512345678 y 5598765432", "+521234567890", "cel 52 55 1234 5678",
  null, undefined, 123, "\n\n", "áéíóú ÁÉÍÓÚ ñ Ñ"
];

test("d) PII stripForAi: mg/cx/gyo/mi/pedi (perfil mg), oftalmo y orl-legacy iguales al viejo", () => {
  ["mg", "cx", "gyo", "mi", "pedi"].forEach((id) => {
    const c = V.load(V.extractFn(V.src(id), "stripForAi"));
    STRIP_TEXTS.forEach((t) => FOLIOS.forEach((f) => assert.equal(RAC.pii.stripForAi(t, f), c.stripForAi(t, f), id + " " + J(t) + " folio " + J(f))));
    STRIP_TEXTS.forEach((t) => assert.equal(RAC.pii.stripForAi(t), c.stripForAi(t)));
  });
  const co = V.load(V.extractFn(V.src("oftalmo"), "stripForAi"));
  STRIP_TEXTS.forEach((t) => FOLIOS.forEach((f) => assert.equal(RAC.pii.stripForAi(t, f, { profile: "oftalmo" }), co.stripForAi(t, f), "oftalmo " + J(t) + " folio " + J(f))));
  const cl = V.load(V.extractFn(V.src("orl"), "stripForAi"));
  STRIP_TEXTS.forEach((t) => FOLIOS.forEach((f) => assert.equal(RAC.pii.stripForAi(t, f, { profile: "orl-legacy" }), cl.stripForAi(t, f), "orl " + J(t) + " folio " + J(f))));
  /* el filtro propio de cada app se puede pasar como dropLines */
  const t = "Elabora: X\nUnidad Y: Z\nCéd. 1\nok";
  assert.equal(RAC.pii.stripForAi(t, "", { dropLines: /^\s*Elabora:/i }), RAC.pii.stripForAi(t, ""));
  assert.notEqual(RAC.pii.stripForAi(t, "", { profile: "oftalmo" }), RAC.pii.stripForAi(t, ""));
});

test("d) PII detect: mg/orl (mg), cx/gyo/mi/pedi (a4), oftalmo, Psiq y Geri iguales al viejo", () => {
  const mgc = V.load(V.extractFn(V.src("mg"), "detectPii"));
  const orlc = V.load(V.extractFn(V.src("orl"), "detectPii"));
  const a4 = ["cx", "gyo", "mi", "pedi"].map((id) => V.load(V.extractFn(V.src(id), "detectPii")));
  const oft = V.load(V.extractFn(V.src("oftalmo"), "detectPii"));
  const psq = V.load(V.extractFn(V.src("psiq"), "detectPII"));
  const ger = V.load(V.extractFn(V.src("geri"), "detectPII", { method: true }));
  DETECT_TEXTS.forEach((t) => {
    eq(RAC.pii.detect(t, "mg"), mgc.detectPii(t), "mg " + J(t));
    eq(RAC.pii.detect(t, "orl-legacy"), orlc.detectPii(t), "orl " + J(t));
    a4.forEach((c) => eq(RAC.pii.detect(t, "a4"), c.detectPii(t), "a4 " + J(t)));
    eq(RAC.pii.detect(t, "oftalmo"), oft.detectPii(t), "oftalmo " + J(t));
    eq(RAC.pii.detect(t, "psiq"), psq.detectPII(t), "psiq " + J(t));
    eq(RAC.pii.detect(t, "geri"), ger.detectPII(t), "geri " + J(t));
  });
});

test("d) PII detect y scrub: Urg (detectPiiPure/scrubPiiPure) y Anest (detectAndRedactPII) iguales al viejo", () => {
  const su = V.src("urg"), sa = V.src("anest");
  const cu = V.load(["detectPiiPure", "scrubPiiPure"].map((n) => V.extractFn(su, n)).join("\n"));
  const wl = V.extractConstBlock(sa, /const CLINICAL_WHITELIST = new Set\(\[/, /\]\);/).replace(/^const /, "var ");
  const ca = V.load(wl + "\n" + V.extractFn(sa, "detectAndRedactPII"));
  DETECT_TEXTS.forEach((t) => {
    eq(RAC.pii.detect(t, "urg"), cu.detectPiiPure(t), "urg detect " + J(t));
    assert.equal(RAC.pii.scrub(t, "urg"), cu.scrubPiiPure(t), "urg scrub " + J(t));
    const old = ca.detectAndRedactPII(t);
    eq(RAC.pii.redact(t), old, "anest redact " + J(t));
    eq(RAC.pii.detect(t, "anest"), old.findings, "anest detect " + J(t));
    assert.equal(RAC.pii.scrub(t, "anest"), old.sanitized, "anest scrub " + J(t));
  });
  assert.throws(() => RAC.pii.detect("x", "nada"));
  assert.throws(() => RAC.pii.scrub("x", "mg"), /solo detecta/);
});

/* ===================================================================== e) respaldos */
const FIX = path.join(V.ROOT, "pruebas", "fixtures");
const MAN = JSON.parse(fs.readFileSync(path.join(FIX, "manifest.json"), "utf8"));
const FMT_OF = { a: "a-v2", psiq: "psiq-v1", urg: "urg-v1", geri: "geri-v1", anest: "anest-v1" };
const OLD_OF = { a: OLD.A, psiq: OLD.PSIQ, urg: OLD.URG, geri: OLD.GERI, anest: OLD.ANEST };

Object.keys(MAN.files).forEach((name) => {
  test("e) respaldo " + name + ": el nucleo descifra lo que cifro el codigo viejo", async () => {
    const meta = MAN.files[name];
    const env = JSON.parse(fs.readFileSync(path.join(FIX, name + ".json"), "utf8"));
    const out = await RAC.backup.open(FMT_OF[meta.format], env, MAN.password);
    eq(out, MAN.payloads[meta.format]);
    await assert.rejects(RAC.backup.open(FMT_OF[meta.format], env, "otra-clave-mala"));
    /* el codigo viejo tambien lo lee: el fixture es valido */
    eq(await OLD_OF[meta.format].decrypt(env, MAN.password), MAN.payloads[meta.format]);
  });
});

Object.keys(FMT_OF).forEach((fk) => {
  [120000, 600000].forEach((iter) => {
    if (fk === "anest" && iter === 120000) return; /* Anest es 600,000 fijo */
    test("e) respaldo " + FMT_OF[fk] + " a " + iter + ": el codigo viejo descifra lo que cifra el nucleo", async () => {
      const payload = MAN.payloads[fk];
      const env = await RAC.backup.seal(FMT_OF[fk], payload, MAN.password, { version: "1.3", createdAt: "2026-12-03T00:00:00.000Z", ts: "2026-12-03T00:00:00.000Z" }, { iter });
      const plain = JSON.parse(JSON.stringify(env));
      eq(await OLD_OF[fk].decrypt(plain, MAN.password), payload);
      eq(await RAC.backup.open(FMT_OF[fk], plain, MAN.password), payload);
      /* mismas claves del sobre y en el mismo orden que el del codigo viejo */
      const ref = JSON.parse(fs.readFileSync(path.join(FIX, Object.keys(MAN.files).find((n) => MAN.files[n].format === fk && String(MAN.files[n].iter) === String(iter) || (fk === "anest" && MAN.files[n].format === "anest")) + ".json"), "utf8"));
      eq(Object.keys(plain), Object.keys(ref), "claves del sobre " + FMT_OF[fk]);
    });
  });
});

test("e) respaldo: reglas propias de cada formato (AAD, iteraciones por defecto, formatos ajenos)", async () => {
  const urg = JSON.parse(fs.readFileSync(path.join(FIX, "urg-v1-600k.json"), "utf8"));
  /* Urg lleva AAD: sin el AAD correcto no se descifra */
  const u = RAC.backup.formats["urg-v1"].unpack(urg);
  assert.equal(u.aad, "resident-assist-urg-v1");
  await assert.rejects(RAC.crypto.decryptJson({ salt: u.salt, iv: u.iv, ct: u.ct }, MAN.password, { iter: u.iter }));
  await assert.rejects(RAC.crypto.decryptJson({ salt: u.salt, iv: u.iv, ct: u.ct }, MAN.password, { iter: u.iter, aad: "otro" }));
  eq(await RAC.crypto.decryptJson({ salt: u.salt, iv: u.iv, ct: u.ct }, MAN.password, { iter: u.iter, aad: u.aad }), MAN.payloads.urg);
  /* Anest: ignora un iter del archivo y siempre usa 600,000; sin AAD no abre */
  const an = JSON.parse(fs.readFileSync(path.join(FIX, "anest-v1-600k.json"), "utf8"));
  an.iter = 1000; an.iterations = 1000;
  eq(await RAC.backup.open("anest-v1", an, MAN.password), MAN.payloads.anest);
  const un = RAC.backup.formats["anest-v1"].unpack(an);
  assert.equal(un.iter, 600000); assert.equal(un.aad, "anest-assist");
  await assert.rejects(RAC.crypto.decryptJson({ salt: un.salt, iv: un.iv, ct: un.ct }, MAN.password, { iter: 600000 }));
  /* sobres de otra app o formato se rechazan */
  const geri = JSON.parse(fs.readFileSync(path.join(FIX, "geri-v1-120k.json"), "utf8"));
  await assert.rejects(RAC.backup.open("psiq-v1", geri, MAN.password));
  await assert.rejects(RAC.backup.open("urg-v1", geri, MAN.password));
  await assert.rejects(RAC.backup.open("anest-v1", Object.assign({}, an, { app: "otra-assist" }), MAN.password));
  await assert.rejects(RAC.backup.open("nuevo-v9", geri, MAN.password));
  /* iteraciones por defecto de cada formato */
  assert.equal(RAC.backup.formats["a-v2"].unpack({ salt: "s", iv: "i", ct: "c" }).iter, 120000);
  assert.equal(RAC.backup.formats["psiq-v1"].unpack({ format: "resident-assist-backup-v1", salt: "s", iv: "i", data: "c" }).iter, 120000);
  assert.equal(RAC.backup.formats["geri-v1"].unpack({ format: "ra_v1_aes_gcm_256", salt: "s", iv: "i", data: "c" }).iter, 120000);
  assert.equal(RAC.backup.formats["urg-v1"].unpack({ format: "ra-aes-gcm-256-v1", salt: "s", iv: "i", ciphertext: "c" }).iter, 600000);
  assert.equal(RAC.crypto.ITER, 600000); assert.equal(RAC.crypto.ITER_LEGACY, 120000);
});

test("e) cifrado con sal e iv fijos da el mismo texto cifrado que la logica vieja (mg:4310-4330)", async () => {
  const salt = new Uint8Array(16).map((_, i) => i + 1), iv = new Uint8Array(12).map((_, i) => 200 - i);
  const data = { hola: "mundo", n: [1, 2, 3] };
  const nw = await RAC.crypto.encryptJson(data, "clave-de-prueba-123", { iter: 1000, salt, iv });
  const key = await crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations: 1000, hash: "SHA-256" }, await crypto.subtle.importKey("raw", new TextEncoder().encode("clave-de-prueba-123"), "PBKDF2", false, ["deriveKey"]), { name: "AES-GCM", length: 256 }, false, ["encrypt"]);
  const ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, new TextEncoder().encode(JSON.stringify(data)));
  assert.equal(nw.ct, Buffer.from(ct).toString("base64"));
  assert.equal(nw.salt, Buffer.from(salt).toString("base64")); assert.equal(nw.iv, Buffer.from(iv).toString("base64"));
});

/* ===================================================================== f) b64 */
test("f) b64 de 300 KB identico al metodo con spread (referencia Buffer; spread directo en tamanos que no revientan)", () => {
  const big = new Uint8Array(300 * 1024);
  for (let off = 0; off < big.length; off += 65536) globalThis.crypto.getRandomValues(big.subarray(off, Math.min(off + 65536, big.length)));
  const ref = Buffer.from(big).toString("base64");
  assert.equal(RAC.crypto.b64(big), ref);
  assert.equal(RAC.crypto.b64(big.buffer), ref, "ArrayBuffer");
  eq(Array.from(RAC.crypto.unb64(ref)), Array.from(big));
  /* spread real: en 40,000 bytes el metodo viejo todavia funciona y debe dar lo mismo */
  const mid = big.slice(0, 40000);
  assert.equal(RAC.crypto.b64(mid), btoa(String.fromCharCode(...new Uint8Array(mid))));
  /* en 300 KB el metodo viejo lanza RangeError o, si el motor aguanta, da lo mismo */
  let viejo;
  try { viejo = btoa(String.fromCharCode(...new Uint8Array(big))); } catch (e) { viejo = e; }
  if (typeof viejo === "string") assert.equal(viejo, ref); else assert.ok(viejo instanceof RangeError, "falla latente del metodo viejo: RangeError");
  /* bordes de bloque */
  [0, 1, 2, 3, 0x7fff, 0x8000, 0x8001, 0x10000, 0x10001].forEach((n) => {
    const u = new Uint8Array(n).map((_, i) => (i * 31 + 7) & 255);
    assert.equal(RAC.crypto.b64(u), Buffer.from(u).toString("base64"), "n=" + n);
    eq(Array.from(RAC.crypto.unb64(RAC.crypto.b64(u))), Array.from(u));
  });
  /* vista parcial de un buffer mayor */
  const view = big.subarray(10, 5010);
  assert.equal(RAC.crypto.b64(view), Buffer.from(view).toString("base64"));
});

/* ===================================================================== g) autodiagnostico */
test("g) selfTest() y selfTestAsync() en verde, al menos 20 casos", async () => {
  const s = RAC.selfTest();
  const bad = s.filter((x) => !x.pass).map((x) => x.name);
  eq(bad, [], "selfTest con fallas: " + J(bad));
  const a = await RAC.selfTestAsync();
  const badA = a.filter((x) => !x.pass).map((x) => x.name);
  eq(badA, [], "selfTestAsync con fallas: " + J(badA));
  assert.ok(s.length + a.length >= 20, "al menos 20 casos");
  s.concat(a).forEach((x) => { assert.equal(typeof x.name, "string"); assert.equal(typeof x.pass, "boolean"); });
  eq(touched, [], "el autodiagnostico tampoco toca localStorage");
});
