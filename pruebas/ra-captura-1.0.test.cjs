// Pruebas unitarias de core/ra-captura-1.0.js (RACaptura 1.0 · captura rápida en 15 especialidades).
// Correr: node --test pruebas/ra-captura-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-captura-1.0.js"), "utf8");
const ESP = ["mg", "gyo", "mi", "pedi", "cx", "orl", "oftalmo", "radio", "derma", "uci", "psiq", "geri", "urg", "tyo", "anest"];

function cargar() {
  const win = {};
  const ctx = vm.createContext({ window: win, Date, Number, String, Boolean, Math, Object, Array, RegExp, JSON, parseFloat, parseInt, isFinite, isNaN });
  vm.runInContext(SRC, ctx, { filename: "ra-captura-1.0.js" });
  return win.RACaptura;
}

const C = cargar();
const HOY = "2026-12-26T12:00:00";

test("01. core/ra-captura-1.0.js es ES5 puro, sin red ni diálogos nativos y declara las 15 especialidades", () => {
  const sinTexto = SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')/g, '""');
  assert.doesNotMatch(sinTexto, /=>|\blet\s|\bconst\s|`|\bclass\s/);
  assert.doesNotMatch(sinTexto, /fetch\(|XMLHttpRequest|\balert\(|\bconfirm\(|\bprompt\(|https?:/);
  assert.equal(C.version, "1.0.0");
  ESP.forEach((app) => {
    assert.ok(C.APPS[app], "falta configuración para " + app);
    const html = fs.readFileSync(path.join(ROOT, "apps", app, "index.html"), "utf8");
    const sw = fs.readFileSync(path.join(ROOT, "apps", app, "sw.js"), "utf8");
    assert.ok(html.includes('core/ra-captura-1.0.js" data-ra-app="' + app + '"'), app + " no carga ra-captura-1.0.js");
    assert.ok(sw.includes("core/ra-captura-1.0.js"), app + "/sw.js no precachea ra-captura-1.0.js");
  });
});

test("02. leer() extrae ficha completa (texto libre, dictado con palabras, iniciales y unidades)", () => {
  const r1 = C.leer("Rosa Pérez López 61 F 58 kg cama 4 alergia penicilina fractura de cadera derecha");
  assert.equal(r1.nombre, "Rosa Pérez López");
  assert.equal(r1.edad, 61);
  assert.equal(r1.unidad, "a");
  assert.equal(r1.sexo, "F");
  assert.equal(r1.peso, 58);
  assert.equal(r1.cama, "Cama 4");
  assert.equal(r1.alergias, "Penicilina");
  assert.equal(r1.betalactamico, true);
  assert.equal(r1.dx, "fractura de cadera derecha");

  const r2 = C.leer("paciente femenino de sesenta y un años de nombre Rosa Pérez peso cincuenta y ocho kilos cama cuatro alérgica a la penicilina diagnóstico fractura de cadera");
  assert.equal(r2.nombre, "Rosa Pérez");
  assert.equal(r2.edad, 61);
  assert.equal(r2.sexo, "F");
  assert.equal(r2.peso, 58);
  assert.equal(r2.cama, "Cama 4");
  assert.equal(r2.alergias, "Penicilina");
  assert.equal(r2.dx, "fractura de cadera");

  const r3 = C.leer("Masc 70 a, 1.70 m, 85 kg, cr 1.4, exp 12345, cama 204-B, dx neumonía");
  assert.equal(r3.sexo, "M");
  assert.equal(r3.edad, 70);
  assert.equal(r3.talla, 170);
  assert.equal(r3.peso, 85);
  assert.equal(r3.cr, 1.4);
  assert.equal(r3.expediente, "12345");
  assert.equal(r3.cama, "Cama 204-B");
  assert.equal(r3.dx, "neumonía");

  const r4 = C.leer("R.P.L. 61F cama 3");
  assert.equal(r4.nombre, "R.P.L.");
  assert.equal(r4.edad, 61);
  assert.equal(r4.sexo, "F");
  assert.equal(r4.cama, "Cama 3");

  const r5 = C.leer("Pedro Paloma Eufemia 30 M apendicitis");
  assert.equal(r5.nombre, "Pedro Paloma Eufemia");
  assert.equal(r5.edad, 30);
  assert.equal(r5.sexo, "M");
  assert.equal(r5.dx, "apendicitis");
});

test("03. Seguridad clínica en alergias: negación no se vuelve alergia ni diagnóstico; desconocido avisa", () => {
  const neg1 = C.leer("Ana 40 F no es alérgica a medicamentos");
  assert.equal(neg1.alergias, "Negadas");
  assert.equal(neg1.betalactamico, false);

  const neg2 = C.leer("Ana 40 F niega ser alérgica a la penicilina");
  assert.equal(neg2.alergias, "Negadas");
  assert.equal(neg2.betalactamico, false);

  const neg3 = C.leer("Ana 40 F niega alergias y enfermedades crónicas");
  assert.equal(neg3.alergias, "Negadas");
  assert.equal(neg3.dx, "");

  const desc = C.leer("Ana 40 F desconoce alergias");
  assert.equal(desc.alergias, "");
  assert.ok(desc.resto.some((x) => /desconocen/i.test(x)));

  const sinFiebre = C.leer("Ana 40 F sin fiebre, alergia a sulfas");
  assert.equal(sinFiebre.alergias, "Sulfas");

  const rinitis = C.leer("Ana 40 F rinitis alérgica");
  assert.equal(rinitis.alergias, "");
  assert.match(rinitis.dx, /rinitis alérgica/i);

  const sinAgente = C.leer("Ana 40 F es alérgica");
  assert.equal(sinAgente.alergias, "");
  assert.ok(sinAgente.resto.some((x) => /¿a qué\?/.test(x)));

  const anaf = C.leer("Ana 40 F alérgica a penicilina (anafilaxia) y látex, asma");
  assert.equal(anaf.alergias, "Penicilina (anafilaxia), Látex");
  assert.equal(anaf.betalactamico, true);
  assert.equal(anaf.dx, "asma");
});

test("04. Seguridad clínica en pesos, edades, signos y valores fuera de rango: nunca adivina", () => {
  const bajo = C.leer("Ana 40 F bajó 5 kg, pesa 58 kg");
  assert.equal(bajo.peso, 58);

  const imc = C.leer("Ana 40 F IMC 32 kg/m2");
  assert.equal(imc.peso, null);

  const enox = C.leer("Ana 40 F enoxaparina 1 mg/kg");
  assert.equal(enox.peso, null);

  const para = C.leer("Ana 40 F paracetamol 500 g");
  assert.equal(para.peso, null);

  const coma = C.leer("Ana 40 F 58,5 kg");
  assert.equal(coma.peso, 58.5);

  const cron = C.leer("DM2 10 años, HTA 5 años, 61 años, Rosa");
  assert.equal(cron.edad, 61);

  const cx = C.leer("Rosa cirugía hace 3 años, 61 años");
  assert.equal(cx.edad, 61);

  const fuma = C.leer("fuma 10 cigarros al día por 20 años, 61 años");
  assert.equal(fuma.edad, 61);

  const sv = C.leer("TA 120/80 FC 88 Rosa 61 F T 36.5");
  assert.equal(sv.nombre, "Rosa");
  assert.equal(sv.edad, 61);
  assert.equal(sv.peso, null);
  assert.ok(sv.resto.length >= 3);

  const topeEdad = C.leer("Rosa 200 años");
  assert.equal(topeEdad.edad, null);

  const topePeso = C.leer("Rosa 61 años 600 kg");
  assert.equal(topePeso.peso, null);

  const suelto = C.leer("Rosa Pérez 61 58");
  assert.equal(suelto.edad, 61);
  assert.equal(suelto.peso, null);
  assert.ok(suelto.resto.includes("58"));

  const fnac = C.leer("Rosa nac 12/03/1965 F", { hoy: HOY });
  assert.equal(fnac.fnac, "1965-03-12");
  assert.equal(fnac.edad, 61);
  assert.equal(fnac.unidad, "a");
});

test("05. Pediatría y GyO: unidades de edad, gramos neonatales, SDG y G-P-C-A", () => {
  const rn = C.leer("RN de Martínez 3 días 3200 g", { pedi: true });
  assert.equal(rn.nombre, "RN de Martínez");
  assert.equal(rn.edad, 3);
  assert.equal(rn.unidad, "d");
  assert.equal(rn.peso, 3.2);

  const amb = C.leer("Leo 5", { pedi: true });
  assert.equal(amb.nombre, "Leo");
  assert.equal(amb.edad, null);
  assert.ok(amb.resto.includes("5"));

  const m5 = C.leer("Ana 5 M 18 kg", { pedi: true });
  assert.equal(m5.sexo, "M");
  assert.equal(m5.edad, null);
  assert.equal(m5.peso, 18);

  const sof = C.leer("Sofía 18 m 11 kg F crup", { pedi: true });
  assert.equal(sof.edad, 18);
  assert.equal(sof.unidad, "m");
  assert.equal(sof.peso, 11);
  assert.equal(sof.sexo, "F");
  assert.equal(sof.dx, "crup");

  const gyo1 = C.leer("Eva 31 38 semanas G3 P1 C1 A0 preeclampsia", { gyo: true });
  assert.equal(gyo1.nombre, "Eva");
  assert.equal(gyo1.edad, 31);
  assert.equal(gyo1.sdg, "38");
  assert.equal(gyo1.g, 3);
  assert.equal(gyo1.p, 1);
  assert.equal(gyo1.c, 1);
  assert.equal(gyo1.a, 0);
  assert.equal(gyo1.dx, "preeclampsia");

  const gyo2 = C.leer("Luz 19 años 12+3 sdg amenaza de aborto", { gyo: true });
  assert.equal(gyo2.sdg, "12.3");
});

test("06. iniciales(), separaNombre(), resumen() y aCampos() por especialidad", () => {
  assert.equal(C.iniciales("Rosa del Carmen Pérez López"), "R.C.P.L.");
  assert.equal(C.iniciales("R.P.L."), "R.P.L.");
  assert.deepEqual(Object.assign({}, C.separaNombre("Rosa del Carmen Pérez López")), { nombres: "Rosa del Carmen", apellidos: "Pérez López" });
  assert.deepEqual(Object.assign({}, C.separaNombre("María José Hernández")), { nombres: "María José", apellidos: "Hernández" });

  const r = C.leer("Rosa Pérez 61 F 58 kg ASA III cama 4 alergia penicilina reducción de cadera");
  const res = C.resumen(r);
  assert.ok(res.includes("Rosa Pérez") && res.includes("61 años") && res.includes("58 kg") && res.includes("ASA III"));

  const mAnest = C.aCampos(C.APPS.anest, r, () => true);
  assert.equal(mAnest["f-ini"], "R.P.");
  assert.equal(mAnest["f-edad"], "61");
  assert.equal(mAnest["f-peso"], "58");
  assert.equal(mAnest["f-asa"], "III");
  assert.equal(mAnest["f-alergias"], "Penicilina");

  const rGeri = C.leer("María García 82 F 54 kg TFG 48 cama 3 niega alergias caídas");
  const mGeri = C.aCampos(C.APPS.geri, rGeri, () => true);
  assert.equal(mGeri["px-in-ini"], "M.G.");
  assert.equal(mGeri["px-in-edad"], "82");
  assert.equal(mGeri["px-in-peso"], "54");
  assert.equal(mGeri["px-in-tfg"], "48");
  assert.equal(mGeri["px-in-alergias"], "Negadas");
});
