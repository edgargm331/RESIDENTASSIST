// Pruebas unitarias de core/ra-hc-ui-1.0.js (Historia Clínica NOM-004 extensible por especialidad).
// Correr: node --test pruebas/ra-hc-ui.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const path = require("path");
const vm = require("node:vm");

const HC_PATH = path.resolve(__dirname, "..", "core", "ra-hc-1.0.js");
const UI_PATH = path.resolve(__dirname, "..", "core", "ra-hc-ui-1.0.js");
const hcSrc = fs.readFileSync(HC_PATH, "utf8");
const uiSrc = fs.readFileSync(UI_PATH, "utf8");

function makeStorage() {
  const m = new Map();
  let writes = 0;
  return {
    getItem(k) { return m.has(k) ? m.get(k) : null; },
    setItem(k, v) { writes++; m.set(k, String(v)); },
    removeItem(k) { m.delete(k); },
    _keys() { return Array.from(m.keys()); },
    _writes() { return writes; }
  };
}

function loadIsolated() {
  const ls = makeStorage();
  const win = { localStorage: ls };
  const ctx = vm.createContext({ window: win, localStorage: ls, Date, Number, String, Boolean, Math, Object, Array, JSON, isFinite, isNaN });
  vm.runInContext(hcSrc, ctx);
  win.RAHC = vm.runInContext("RAHC", ctx);
  vm.runInContext(uiSrc, ctx);
  return { RAHC: win.RAHC, RAHCUi: win.RAHCUi, ls };
}

test("1. ES5 puro, sin red/URLs externas, sin diálogos nativos ni HTML inseguro", () => {
  const sinStrings = uiSrc
    .replace(/\/\*[\s\S]*?\*\//g, "")
    .replace(/^\s*\/\/.*$/gm, "")
    .replace(/(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')/g, '""');
  assert.ok(!/=>|\b(let|const|class)\s|`|\basync\b|\bawait\b|\.\.\.[a-zA-Z_$]/.test(sinStrings), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(/.test(sinStrings), "sin red ni diálogos nativos");
});

test("2. cargar ra-hc-ui-1.0.js en contexto aislado no escribe en localStorage y expone version 1.0.0", () => {
  const { RAHCUi, ls } = loadIsolated();
  assert.ok(RAHCUi && RAHCUi.version === "1.0.0");
  assert.strictEqual(ls._writes(), 0);
  assert.strictEqual(ls._keys().length, 0);
});

test("3. los 5 perfiles (gyo, pedi, orl, oftalmo, radio) validan NOM-004 y sincronizan doc.ago / inmunizaciones", () => {
  const { RAHC, RAHCUi } = loadIsolated();
  for (const id of ["gyo", "pedi", "orl", "oftalmo", "radio"]) {
    assert.ok(RAHCUi.getProfile(id), "falta perfil " + id);
  }
  const gyo = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "gyo", sexo: "F" }), "gyo", { fum: "2026-10-15", g: "1", p: "0", sdg_fpp: "20 SDG" }, RAHC);
  const vGyo = JSON.parse(JSON.stringify(RAHC.validar(gyo)));
  assert.deepStrictEqual(vGyo, { ok: true, errores: [] });
  assert.strictEqual(gyo.ago.g, 1);
  assert.strictEqual(gyo.ago.fum, "2026-10-15");
  assert.strictEqual(gyo.identificacion.extendida, null);
  assert.strictEqual(gyo.firma.metodo, "ninguna");

  const pedi = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "pedi" }), "pedi", { apgar: "9/9", vacunas: "Al corriente CENSIA" }, RAHC);
  const vPedi = JSON.parse(JSON.stringify(RAHC.validar(pedi)));
  assert.deepStrictEqual(vPedi, { ok: true, errores: [] });
  assert.strictEqual(pedi.apnp.inmunizaciones, "Al corriente CENSIA");
});

test("4. buildTexto incluye sección de especialidad y buildPrintHtml escapa <script>", () => {
  const { RAHC, RAHCUi } = loadIsolated();
  const doc = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "oftalmo" }), "oftalmo", { av: "OD 20/20", notas: "<script>alert('xss')</script>Sin daño" }, RAHC);
  const txt = RAHCUi.buildTexto(doc, { nombre: "Dra. Sol" }, "oftalmo", RAHC);
  assert.match(txt, /SECCIÓN CLÍNICA/);
  assert.match(txt, /OD 20\/20/);
  const html = RAHCUi.buildPrintHtml(doc, { nombre: "Dra. Sol" }, "oftalmo", RAHC);
  assert.ok(!/<script>/i.test(html));
  assert.ok(html.includes("&lt;script&gt;"));
});

test("5. saveRecord/readStore/deleteRecord usan ra_v1_<app>_hc y selfTest interno pasa 10/10", () => {
  const { RAHC, RAHCUi, ls } = loadIsolated();
  const res = RAHCUi.selfTest(RAHC);
  assert.strictEqual(res.length, 10);
  assert.ok(res.every((x) => x.pass === true), JSON.stringify(res));
  assert.strictEqual(ls.getItem("ra_v1_selftest_hc"), null);
  const doc = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "radio" }), "radio", { modalidad: "RM cerebro" }, RAHC);
  RAHCUi.saveRecord("ra_v1_radio_hc", "px_1", doc, RAHC);
  const st = RAHCUi.readStore("ra_v1_radio_hc", RAHC);
  assert.strictEqual(st.px_1.extensiones.radio.modalidad, "RM cerebro");
  RAHCUi.deleteRecord("ra_v1_radio_hc", "px_1", RAHC);
  assert.deepStrictEqual(JSON.parse(JSON.stringify(RAHCUi.readStore("ra_v1_radio_hc", RAHC))), {});
});

test("6. perfiles Tanda 2 (psiq, geri, anest, urg) validan NOM-004, candado Psiq y claves propias", () => {
  const { RAHC, RAHCUi } = loadIsolated();
  for (const id of ["psiq", "geri", "anest", "urg"]) {
    assert.ok(RAHCUi.getProfile(id), "falta perfil " + id);
  }
  const psiq = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "psiq" }), "psiq", { afecto: "Eutímico", cognicion: "Orientado en 3 esferas", riesgo_suicida: "" }, RAHC);
  assert.strictEqual(RAHC.validar(psiq).ok, true);
  assert.strictEqual(psiq.extensiones.psiq.riesgo_suicida, undefined);
  assert.match(psiq.exploracion.neurologico, /Eutímico/);
  const psiqTxt = RAHCUi.buildTexto(psiq, { nombre: "Dra. Psiq" }, "psiq", RAHC);
  assert.match(psiqTxt, /SECCIÓN CLÍNICA/);
  assert.ok(!/riesgo suicida/i.test(psiqTxt), "candado Psiq: no debe inventar tamizaje vacío");

  const geri = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "geri" }), "geri", { cognitiva: "4AT 0", funcional: "Barthel 90" }, RAHC);
  assert.strictEqual(RAHC.validar(geri).ok, true);
  assert.match(geri.exploracion.neurologico, /4AT 0/);

  const anest = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "anest" }), "anest", { asa: "ASA II", via_aerea: "Mallampati I" }, RAHC);
  assert.strictEqual(RAHC.validar(anest).ok, true);
  assert.match(anest.exploracion.cabeza, /Mallampati I/);
  RAHCUi.saveRecord("anest_hc", "px_a1", anest, RAHC);
  assert.strictEqual(RAHCUi.readStore("anest_hc", RAHC).px_a1.extensiones.anest.asa, "ASA II");

  const urg = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "urg" }), "urg", { triage: "Amarillo", deficit_d: "Glasgow 15", notas: "<script>alert(1)</script>Dolor" }, RAHC);
  assert.strictEqual(RAHC.validar(urg).ok, true);
  assert.match(urg.exploracion.neurologico, /Glasgow 15/);
  const htmlUrg = RAHCUi.buildPrintHtml(urg, { nombre: "Dr. Urg" }, "urg", RAHC);
  assert.ok(!/<script>/i.test(htmlUrg) && htmlUrg.includes("&lt;script&gt;"));
});

test("7. perfiles Tanda 3 (mi, cx, derma, uci) validan NOM-004, sincronizan exploracion/app y escapan HTML", () => {
  const { RAHC, RAHCUi } = loadIsolated();
  for (const id of ["mi", "cx", "derma", "uci"]) {
    assert.ok(RAHCUi.getProfile(id), "falta perfil " + id);
  }
  const mi = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "mi" }), "mi", { comorbilidades: "DM2 e HTA", cardiopulmonar: "Sin estertores" }, RAHC);
  assert.strictEqual(RAHC.validar(mi).ok, true);
  assert.strictEqual(mi.identificacion.extendida, null);
  assert.strictEqual(mi.firma.metodo, "ninguna");
  assert.match(mi.app.texto, /Comorbilidades MI: DM2/);
  assert.match(mi.exploracion.torax, /Cardiopulmonar MI: Sin estertores/);
  assert.match(RAHCUi.buildTexto(mi, { nombre: "Dra. MI" }, "mi", RAHC), /SECCIÓN CLÍNICA/);

  const cx = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "cx" }), "cx", { abdomen_agudo: "Rebote positivo en FID", asa_riesgo: "ASA II" }, RAHC);
  assert.strictEqual(RAHC.validar(cx).ok, true);
  assert.match(cx.exploracion.abdomen, /Abdomen Cx: Rebote positivo/);

  const derma = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "derma" }), "derma", { topografia: "Cara y tronco", morfologia: "Pápulas y pústulas" }, RAHC);
  assert.strictEqual(RAHC.validar(derma).ok, true);
  assert.match(derma.exploracion.piel, /Topografía: Cara y tronco/);
  assert.match(derma.exploracion.piel, /Morfología: Pápulas y pústulas/);

  const uci = RAHCUi.applySpecToDoc(RAHC.nuevo({ app: "uci" }), "uci", { via_aerea_vm: "AC/VC Vt 400 mL", neuro_sedacion: "RASS -2", notas: "<script>xss</script>Choque" }, RAHC);
  assert.strictEqual(RAHC.validar(uci).ok, true);
  assert.match(uci.exploracion.torax, /VM \/ vía aérea: AC\/VC/);
  assert.match(uci.exploracion.neurologico, /Sedación \/ delirium: RASS -2/);
  const htmlUci = RAHCUi.buildPrintHtml(uci, { nombre: "Dr. UCI" }, "uci", RAHC);
  assert.ok(!/<script>/i.test(htmlUci) && htmlUci.includes("&lt;script&gt;"));
});
