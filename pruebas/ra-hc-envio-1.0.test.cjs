// Pruebas unitarias de core/ra-hc-envio-1.0.js (RAHCEnvio 1.0 · fase D del viaje redondo).
// Cruza el emisor con el receptor real: el borrador que arma RAHCEnvio lo acepta validateHcBorrador del Recetario
// (extraído de apps/receta/index.html) y los apartados se cuentan igual que hcApartadosLlenos.
// Correr: node --test pruebas/ra-hc-envio-1.0.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const path = require("path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const hcSrc = fs.readFileSync(path.join(ROOT, "core", "ra-hc-1.0.js"), "utf8");
const envSrc = fs.readFileSync(path.join(ROOT, "core", "ra-hc-envio-1.0.js"), "utf8");
const recSrc = fs.readFileSync(path.join(ROOT, "apps", "receta", "index.html"), "utf8");

function tramo(src, desde, hasta) {
  const i = src.indexOf(desde);
  const j = src.indexOf(hasta, i);
  assert.ok(i > 0 && j > i, "no encontré " + desde);
  return src.slice(i, j);
}

function makeStorage() {
  const m = new Map();
  return {
    getItem(k) { return m.has(k) ? m.get(k) : null; },
    setItem(k, v) { m.set(k, String(v)); },
    removeItem(k) { m.delete(k); },
    _keys() { return Array.from(m.keys()); }
  };
}

function cargar() {
  const ls = makeStorage(), ss = makeStorage();
  const win = { localStorage: ls, sessionStorage: ss };
  const ctx = vm.createContext({ window: win, localStorage: ls, sessionStorage: ss, Date, Number, String, Boolean, Math, Object, Array, JSON, isFinite, isNaN, Uint8Array });
  vm.runInContext(hcSrc, ctx);
  win.RAHC = vm.runInContext("RAHC", ctx);
  vm.runInContext(envSrc.replace("(typeof window !== \"undefined\" ? window : this)", "(window)"), ctx);
  // Receptor real del Recetario v1.57
  vm.runInContext(
    "const HC_INBOX_MAX_BYTES = 64 * 1024; const INBOX_TTL_MS = 10 * 60 * 1000;" +
    "const HC_APPS = { orl: 'ORL Assist', psiq: 'Psiq Assist', urg: 'Urg Assist', geri: 'Geri Assist', anest: 'Anest Assist', uci: 'UCI Assist', radio: 'Radio Assist' };" +
    tramo(recSrc, "      function validateHcBorrador(raw, nowMs) {", "      function readHcInbox() {") +
    tramo(recSrc, "      function hcApartadosLlenos(doc) {", "      const HC_ID_CAMPOS") +
    "window.validateHcBorrador = validateHcBorrador; window.hcApartadosLlenos = hcApartadosLlenos;",
    ctx
  );
  return { win, ls, ss, RAHC: win.RAHC, E: win.RAHCEnvio };
}

const NOTA = { formato: "ra-nota-borrador", origen: { app: "orl", nombre: "ORL Assist", version: "1.26" }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vr01" } };

function hcConDatos(RAHC, extra) {
  const d = RAHC.nuevo({ app: "orl", fichaId: "px_a", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 3600000, medico: { nombre: "Dr. Prueba", cedula: "1234567" } });
  d.ahf.estado = "positivo"; d.ahf.texto = "Madre con DM2";
  d.estadoSecciones.padecimientoActual = "positivo"; d.padecimientoActual.texto = "Odinofagia de 2 días";
  d.sistemas.respiratorio = { estado: "negado", texto: "" };
  if (extra) extra(d);
  return d;
}

test("1. ES5 puro, sin red, sin diálogos nativos y sin tocar almacenamiento al cargarse", () => {
  const sinTexto = envSrc.replace(/\/\*[\s\S]*?\*\//g, "").replace(/(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')/g, '""');
  assert.doesNotMatch(sinTexto, /=>|\blet\s|\bconst\s|`|\bclass\s/);
  assert.doesNotMatch(sinTexto, /fetch\(|XMLHttpRequest|\balert\(|\bconfirm\(|\bprompt\(|https?:/);
  const { ls, ss, E } = cargar();
  assert.equal(E.version, "1.0.0");
  assert.equal(E.KEY, "ra_v1_receta_hc_inbox");
  assert.deepEqual(ls._keys(), []);
  assert.deepEqual(ss._keys(), []);
});

test("2. El autodiagnóstico del módulo pasa completo y deja el almacenamiento como estaba", () => {
  const { ls, ss, E } = cargar();
  ss.setItem("ra_v1_receta_hc_inbox", "PENDIENTE-REAL");
  const r = E.selfTest();
  assert.ok(r.length >= 8, "pocas pruebas: " + r.length);
  assert.deepEqual(r.filter((x) => !x.ok).map((x) => x.name), []);
  assert.equal(ss.getItem("ra_v1_receta_hc_inbox"), "PENDIENTE-REAL");
  assert.deepEqual(ls._keys(), []);
});

test("3. El borrador lo acepta el Recetario real (validateHcBorrador) con el mismo paciente y origen", () => {
  const { win, ls, RAHC, E } = cargar();
  ls.setItem("ra_v1_orl_hc", JSON.stringify({ px_a: hcConDatos(RAHC) }));
  const b = E.borrador(NOTA, { hcKey: "ra_v1_orl_hc", fichaId: "px_a" });
  assert.ok(b);
  const v = win.validateHcBorrador(JSON.stringify(b), Date.now());
  assert.equal(v.ok, true, v.motivo);
  assert.equal(v.b.origen.app, "orl");
  assert.equal(v.b.paciente.pacienteId, "px_vr01");
  assert.equal(v.b.paciente.nombre, "Ana Ruiz Prueba");
  assert.equal(v.b.hc.ahf.texto, "Madre con DM2");
  assert.equal(v.b.hc.identificacion.extendida, null);
});

test("4. Cuenta los apartados igual que el Recetario (hcApartadosLlenos)", () => {
  const { win, RAHC, E } = cargar();
  const casos = [
    RAHC.nuevo({ app: "orl", sexo: "F" }),
    RAHC.nuevo({ app: "orl", sexo: "M" }),
    hcConDatos(RAHC),
    hcConDatos(RAHC, (d) => { d.estadoSecciones.plan = "positivo"; d.estadoSecciones.pronostico = "no aplica"; d.app.estado = "negado"; })
  ];
  casos.forEach((d) => assert.equal(E.apartados(d), win.hcApartadosLlenos(d).length));
  assert.equal(E.apartados(casos[2]), 3);
  assert.match(E.casilla({ hc: casos[2] }), /3 de 11 apartados/);
});

test("5. Solo iniciales (Psiq, Urg, Geri, Anest): sin nombre en el paciente ni en la HC; el Recetario la acepta", () => {
  const { win, ls, RAHC, E } = cargar();
  const d = RAHC.nuevo({ app: "psiq", fichaId: "f1", nombre: "J.P.", sexo: "M", edad: 30, caducaMs: Date.now() + 3600000 });
  d.estadoSecciones.padecimientoActual = "positivo"; d.padecimientoActual.texto = "Insomnio de 3 semanas";
  ls.setItem("ra_v1_psiq_hc", JSON.stringify({ f1: d }));
  const nota = { origen: { app: "psiq", nombre: "Psiq Assist", version: "1.27" }, paciente: { nombre: "J.P.", edad: 30, sexo: "M", pacienteId: "px_q1" } };
  const b = E.borrador(nota, { hcKey: "ra_v1_psiq_hc", fichaId: "f1", soloIniciales: true });
  assert.ok(b);
  assert.equal(b.paciente.nombre, "");
  assert.equal(b.paciente.iniciales, "J.P.");
  assert.equal(b.hc.identificacion.nombre, "");
  assert.equal(b.hc.identificacion.iniciales, "J.P.");
  assert.doesNotMatch(JSON.stringify(b), /"nombre":"J\.P\."/);
  const v = win.validateHcBorrador(JSON.stringify(b), Date.now());
  assert.equal(v.ok, true, v.motivo);
  assert.equal(v.b.paciente.pacienteId, "px_q1");
});

test("6. Sin ficha, con la cubeta «sin paciente», HC caducada, nota sin origen o > 64 KB: no se manda nada", () => {
  const { ls, RAHC, E } = cargar();
  const viva = hcConDatos(RAHC);
  const vencida = RAHC.nuevo({ app: "orl", nombre: "X", caducaMs: Date.now() - 1000 });
  const enorme = hcConDatos(RAHC, (d) => { d.padecimientoActual.texto = "x".repeat(70000); });
  ls.setItem("k", JSON.stringify({ px_a: viva, px_v: vencida, px_g: enorme, __default__: viva }));
  assert.equal(E.borrador(NOTA, { hcKey: "k", fichaId: "" }), null);
  assert.equal(E.borrador(NOTA, { hcKey: "k", fichaId: null }), null);
  assert.equal(E.borrador(NOTA, { hcKey: "k", fichaId: "px_v" }), null);
  assert.equal(E.borrador(NOTA, { hcKey: "k", fichaId: "px_g" }), null);
  assert.equal(E.borrador(NOTA, { hcKey: "k", fichaId: "px_nadie" }), null);
  assert.equal(E.borrador({ paciente: NOTA.paciente }, { hcKey: "k", fichaId: "px_a" }), null);
  assert.ok(E.borrador(NOTA, { hcKey: "k", fichaId: "px_a" }));
  ls.setItem("k", "{roto");
  assert.equal(E.borrador(NOTA, { hcKey: "k", fichaId: "px_a" }), null);
});

test("7. guardar: con la casilla la deja; sin ella la quita; si el almacenamiento falla no lanza", () => {
  const { win, ls, ss, RAHC, E } = cargar();
  ls.setItem("k", JSON.stringify({ px_a: hcConDatos(RAHC) }));
  const b = E.borrador(NOTA, { hcKey: "k", fichaId: "px_a" });
  assert.equal(E.guardar(b, true), true);
  assert.equal(JSON.parse(ss.getItem("ra_v1_receta_hc_inbox")).id, b.id);
  assert.equal(E.guardar(b, false), false);
  assert.equal(ss.getItem("ra_v1_receta_hc_inbox"), null);
  ss.setItem("ra_v1_receta_hc_inbox", "VIEJA");
  assert.equal(E.guardar(null, true), false);
  assert.equal(ss.getItem("ra_v1_receta_hc_inbox"), null);
  win.sessionStorage = { setItem() { throw new Error("cuota"); }, removeItem() { throw new Error("bloqueado"); }, getItem() { return null; } };
  assert.doesNotThrow(() => E.guardar(b, true));
  assert.equal(E.guardar(b, true), false);
});
