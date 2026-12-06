/* Pruebas del nucleo compartido RACore 1.2.0 (core/ra-core-1.2.js) = 1.1.0 + numero de cama oculto en pii.prepareForAi.
   Correr:  node --test pruebas/ra-core-1.2.test.cjs
   Estrategia: (1) el codigo de la 1.2 es el de la 1.1 mas SOLO los bloques documentados (comparacion de texto exacta);
   (2) la 1.1 queda intacta; (3) corpus de cama positivo y negativo; (4) en textos sin "cama" la 1.2 da lo mismo que la 1.1.
   Datos SOLO ficticios. */
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const crypto = require("crypto");

const ROOT = path.join(__dirname, "..");
const SRC11 = fs.readFileSync(path.join(ROOT, "core", "ra-core-1.1.js"), "utf8");
const SRC12 = fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8");
const sha = (s) => crypto.createHash("sha256").update(s, "utf8").digest("hex");
/* sha256 fijados: los archivos publicados son inmutables. */
const CORE11_SHA256 = "9961839e571c6c8c4eb653cf4cdade7f12dad9e5aac98f29989b91101fcd866b";
const CORE12_SHA256 = fs.existsSync(path.join(__dirname, "ra-core-1.2.sha256")) ? fs.readFileSync(path.join(__dirname, "ra-core-1.2.sha256"), "utf8").trim() : null;

let touched = [];
function load(src) {
  const sb = { crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, console, Promise, Uint8Array };
  sb.window = sb;
  ["localStorage", "sessionStorage", "document"].forEach((n) => {
    Object.defineProperty(sb, n, { get() { touched.push(n); throw new Error("el nucleo no debe tocar " + n); }, configurable: true });
  });
  vm.runInContext(src, vm.createContext(sb));
  return sb.RACore;
}
const R11 = load(SRC11), R12 = load(SRC12);
const J = (x) => JSON.parse(JSON.stringify(x));

test("1.1 intacta (sha256) y 1.2 con su sha256 fijado", () => {
  assert.equal(sha(SRC11), CORE11_SHA256);
  assert.ok(CORE12_SHA256, "falta pruebas/ra-core-1.2.sha256");
  assert.equal(sha(SRC12), CORE12_SHA256);
});

test("la 1.2 es la 1.1 mas solo los bloques documentados", () => {
  const ini12 = SRC12.indexOf("    /* 1.2.0: numero de cama"), fin12 = SRC12.indexOf("    s = s.replace(rx(PRE_A + \"(\" + FN_LABEL", ini12);
  assert.ok(ini12 > 0 && fin12 > ini12);
  let s = SRC12.slice(0, ini12) + SRC12.slice(fin12);
  const t67 = s.indexOf(',\n      ["67. prepareForAi 1.2'), tfin = s.indexOf("\n    ]);\n  }\n  function selfTestAsync", t67);
  assert.ok(t67 > 0 && tfin > t67);
  s = s.slice(0, t67) + s.slice(tfin);
  const h0 = s.indexOf("\n   1.2.0 (6 dic 2026"), h1 = s.indexOf("   Todo lo demas es identico a la 1.1.0. */", h0);
  assert.ok(h0 > 0 && h1 > h0);
  s = s.slice(0, h0) + " */" + s.slice(h1 + "   Todo lo demas es identico a la 1.1.0. */".length);
  s = s.replace('/* Resident Assist - nucleo compartido RACore 1.2.0 (= 1.1.0 + numero de cama oculto en pii.prepareForAi)',
    '/* Resident Assist - nucleo compartido RACore 1.1.0 (= 1.0.0 + pii.prepareForAi, perfil "ra-estricto")')
    .replace('var VERSION = "1.2.0";', 'var VERSION = "1.1.0";').split('"01. Version 1.2.0 y RA_CORE_VERSION"').join('"01. Version 1.1.0 y RA_CORE_VERSION"')
    .split('VERSION === "1.2.0" && (!root || root.RA_CORE_VERSION === undefined || root.RA_CORE_VERSION === "1.2.0")')
    .join('VERSION === "1.1.0" && (!root || root.RA_CORE_VERSION === undefined || root.RA_CORE_VERSION === "1.1.0")');
  assert.equal(s, SRC11);
});

test("carga sin tocar almacenamiento ni DOM; version 1.2.0; ES5 (sin flechas, let ni const en el codigo nuevo)", () => {
  assert.deepEqual(touched, []);
  assert.equal(R12.version, "1.2.0");
  const nuevo = SRC12.slice(SRC12.indexOf("    /* 1.2.0: numero de cama"), SRC12.indexOf("    s = s.replace(rx(PRE_A + \"(\" + FN_LABEL", SRC12.indexOf("    /* 1.2.0: numero de cama")));
  assert.ok(!/=>|\blet\b|\bconst\b|`/.test(nuevo));
});

test("autodiagnostico del nucleo 1.2: 69/69", () => {
  const r = R12.selfTest();
  assert.equal(r.length, 69);
  assert.deepEqual(J(r.filter((x) => !x.pass).map((x) => x.name)), []);
});

test("cama: positivos", () => {
  const casos = [
    ["Cama 12", "Cama [CAMA]"], ["cama: 5", "cama: [CAMA]"], ["Cama No. 12-B", "Cama No. [CAMA]"], ["cama #3", "cama #[CAMA]"],
    ["CAMA 7A", "CAMA [CAMA]"], ["Cama núm. 204", "Cama núm. [CAMA]"], ["Identificación: Mujer 30 a | Cama 8 | Dx: IVU", "Identificación: Mujer 30 a | Cama [CAMA] | Dx: IVU"],
    ["Paciente en cama 3 de UCI", "Paciente en cama [CAMA] de UCI"], ["Cama-15", "Cama-[CAMA]"],
  ];
  for (const [a, b] of casos) {
    const r = R12.pii.prepareForAi(a);
    assert.equal(r.ok, true, a); assert.equal(r.text, b, a);
    assert.ok(r.redactions.some((x) => x.tipo === "cama"), a);
  }
});

test("cama: negativos (tiempo, angulo, porcentaje, decimales y cama exp)", () => {
  const igual = ["Reposo en cama 24 horas", "Cabecera de cama 30°", "Cabecera de cama 30 grados", "Cama 24h", "cama 2 días", "Reposo en cama 48 hrs",
    "Cama 1.5 m", "cama 10 %", "Encamado, reposo relativo", "camas disponibles 4", "Reposo en cama 3 semanas", "cama 15 min"];
  for (const t of igual) {
    const r = R12.pii.prepareForAi(t);
    assert.equal(r.text, t, t);
    assert.ok(!r.redactions.some((x) => x.tipo === "cama"), t);
  }
  assert.equal(R12.pii.prepareForAi("cama exp 123456").text, "cama exp [EXP]");
});

test("sin la palabra cama, la 1.2 da exactamente lo mismo que la 1.1 (corpus del autodiagnostico y notas)", () => {
  const lits = new Set();
  const re = /prepareForAi\("((?:[^"\\]|\\.)*)"/g;
  let m;
  while ((m = re.exec(SRC11))) lits.add(JSON.parse('"' + m[1] + '"'));
  ["Paciente: Juan Pérez López, Exp. 123456, Tel 4490000000, CURP XEXX010101HNEXXXA4",
   "Masculino de 45 años, TA 120/80, FC 83, FR 18, Temp 36.5. Glasgow 15. Dx: neumonía adquirida en la comunidad.",
   "Domicilio: Calle Hidalgo 12, Col. Centro, Uriangato. Avisar a su hija al 449 000 00 00.",
   "FN: 12/03/1980. Elabora: Dr. Prueba\nCéd. 1234567\nPlan: ceftriaxona 1 g IV c/24 h"].forEach((t) => lits.add(t));
  let n = 0;
  for (const t of lits) {
    if (/cama/i.test(t)) continue;
    n++;
    assert.deepEqual(JSON.parse(JSON.stringify(R12.pii.prepareForAi(t))), JSON.parse(JSON.stringify(R11.pii.prepareForAi(t))), t);
    const k = { known: { nombre: ["Juan Pérez"], folio: ["123456"] } };
    assert.deepEqual(JSON.parse(JSON.stringify(R12.pii.prepareForAi(t, k))), JSON.parse(JSON.stringify(R11.pii.prepareForAi(t, k))), t);
  }
  assert.ok(n >= 30, "corpus demasiado chico: " + n);
});

test("lo demas de la API es lo mismo objeto por objeto (stripForAi, detect, bridge, rol, keys)", () => {
  const t = "Elabora: Dr. X\nCama 12 Folio 98765 FC 83\nIdentificación: Hombre | 98765 | 40 a";
  assert.equal(R12.pii.stripForAi(t, "98765"), R11.pii.stripForAi(t, "98765"));
  assert.deepEqual(J(R12.pii.detect("CURP XEXX010101HNEXXXA4 Tel 4490000000", "mg")), J(R11.pii.detect("CURP XEXX010101HNEXXXA4 Tel 4490000000", "mg")));
  assert.deepEqual(Object.keys(R12).sort(), Object.keys(R11).sort());
  assert.deepEqual(Object.keys(R12.pii).sort(), Object.keys(R11.pii).sort());
});
