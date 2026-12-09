// Dosis cruzadas: todas las apps dicen lo mismo que docs/DOSIS-CANONICAS.md (plan maestro, Fase 1).
// Lee el código publicado como texto (sin ejecutarlo) y falla si una app se aparta del valor canónico.
// Correr: node --test pruebas/dosis-cruzadas.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const leer = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
const linea = (src, re, nombre) => { const m = src.match(re); assert.ok(m, "no se encontró: " + nombre); return m; };

const PEDI = leer("apps/pedi/index.html");
const ORL = leer("apps/orl/index.html");
const MG = leer("apps/mg/index.html");
const TYO = leer("apps/tyo/index.html");
const RECETA = leer("apps/receta/index.html");
const CAT = (() => { const s = leer("apps/receta/catalogo.js"); return JSON.parse(s.slice(s.indexOf("["), s.indexOf("];") + 1)); })();
const cat = (id) => { const c = CAT.find((x) => x.id === id); assert.ok(c, "catálogo sin " + id); return c; };
// Igual que parseTopeMg() del Recetario: el primer «N g/día» o «N mg/día».
const topeMg = (t) => { const s = String(t).replace(/,/g, ""); let m = s.match(/(\d+(?:\.\d+)?)\s*g\/d[ií]a/i); if (m) return Number(m[1]) * 1000; m = s.match(/(\d+(?:\.\d+)?)\s*mg\/d[ií]a/i); return m ? Number(m[1]) : null; };

test("Amoxicilina en OMA pediátrica: 2,000 mg por toma y 4,000 mg/día (fila 25)", () => {
  const p = linea(PEDI, /amoxi_500_oma:\s*\{[^}]*maxDoseMg:\s*(\d+),\s*maxDayMg:\s*(\d+)/, "Pedi amoxi_500_oma");
  assert.deepStrictEqual([+p[1], +p[2]], [2000, 4000], "Pedi");
  const o = linea(ORL, /const dose = pediDose\(c\.peso, 45, (\d+)\);\s*\n[^\n]*Amoxicilina 80–90 mg\/kg\/día/, "ORL OMA");
  assert.strictEqual(+o[1], 2000, "ORL tope por toma");
  assert.match(linea(ORL, /amoxicilina_susp:\s*\{[^}]*maxTxt:\s*"([^"]*)"/, "ORL amoxicilina_susp")[1], /2,000 mg por toma y 4,000 mg\/día/, "ORL texto");
  // Recetario: el adulto conserva 3 g/día; en < 18 años el tope de alerta sube a 4 g/día (la fila 25 es pediátrica).
  assert.strictEqual(topeMg(cat("amoxicilina").tope), 3000, "Recetario tope adulto");
  assert.match(cat("amoxicilina").tope, /2 g por toma y 4 g\/día/, "Recetario texto OMA");
  assert.match(RECETA, /cat\.id === "amoxicilina" && edad !== null && edad < 18\) \? 4000 :/, "Recetario tope pediátrico");
});

test("Paracetamol pediátrico: 15 mg/kg por toma, máx. 1,000 mg por toma (fila 26)", () => {
  for (const k of ["paracetamol_gotas", "paracetamol_jar"]) {
    const m = linea(PEDI, new RegExp(k + ":\\s*\\{[^}]*mgKgDose:\\s*(\\d+)[^}]*maxDoseMg:\\s*(\\d+),\\s*maxDayMg:\\s*(\\d+)"), "Pedi " + k);
    assert.deepStrictEqual([+m[1], +m[2], +m[3]], [15, 1000, 4000], "Pedi " + k);
  }
  const o = linea(ORL, /function paraPedMl\(peso\) \{ const mg = pediDose\(peso, (\d+), (\d+)\)/, "ORL paraPedMl");
  assert.deepStrictEqual([+o[1], +o[2]], [15, 1000], "ORL paraPedMl");
  assert.match(linea(ORL, /paracetamol_ped:\s*\{[^}]*maxTxt:\s*"([^"]*)"/, "ORL paracetamol_ped")[1], /máx\. 1,000 mg\); máx\. 75 mg\/kg\/día/, "ORL texto");
});

test("Metocarbamol: tope 6,000 mg/día y aviso de Beers en ≥ 65 años en MG y Recetario (filas 9b, 28 y 114)", () => {
  const m = linea(MG, /metocarbamol:\s*\{[^}]*max:\s*(\d+)[^}]*\}/, "MG metocarbamol");
  assert.strictEqual(+m[1], 6000, "MG max");
  assert.match(m[0], /beers:\s*"/, "MG campo beers");
  assert.match(MG, /d\.beers && Number\.isFinite\(ctx\.edad\) && ctx\.edad >= 65\) warns\.push\("⚠️ BEERS/, "MG aviso (⚠️, no ⛔)");
  assert.strictEqual(topeMg(cat("metocarbamol").tope), 6000, "Recetario tope de alerta sin POR PRECISAR");
  assert.doesNotMatch(cat("metocarbamol").tope, /POR PRECISAR/, "catálogo metocarbamol sin POR PRECISAR en tope");
  assert.match(RECETA, /cat\.id === "metocarbamol" && edad !== null && edad >= 65[\s\S]{0,140}BEERS \(Metocarbamol\)/, "Recetario aviso Beers en >= 65 años (#10)");
  // TyO conserva su esquema propio (fila 27): 1 tableta c/8 h PRN × 3 días en lumbalgia y cervicalgia.
  assert.strictEqual((TYO.match(/rxItem\("metocarbamol", 0, 1, 8, 3, true/g) || []).length, 2, "TyO fila 27");
});

test("Estatinas en ERC: atorvastatina 20 mg con TFG < 30; rosuvastatina 10 mg con TFG < 60 y cita FDA/UE en TFG < 30 (filas 17, 29 y 114)", () => {
  const a = linea(MG, /atorvastatina:\s*\{[^\n]*tfgTope:\s*\{\s*tfg:\s*(\d+),\s*max:\s*(\d+)/, "MG atorvastatina");
  assert.deepStrictEqual([+a[1], +a[2]], [30, 20], "MG atorvastatina");
  const r = linea(MG, /rosuvastatina:\s*\{[^\n]*\{\s*tfg:\s*30,\s*max:\s*(\d+),\s*src:\s*"([^"]*)"[^\n]*\{\s*tfg:\s*60,\s*max:\s*(\d+)/, "MG rosuvastatina");
  assert.deepStrictEqual([+r[1], +r[3]], [10, 10], "MG rosuvastatina");
  assert.match(r[2], /FDA EE\. UU\./, "MG cita FDA EE. UU.");
  assert.match(r[2], /UE/, "MG menciona ficha europea UE");
  assert.match(cat("atorvastatina").ren, /20 mg\/día con TFG < 30 mL\/min/, "catálogo atorvastatina");
  assert.match(cat("rosuvastatina").ren, /10 mg\/día con TFG < 60 mL\/min/, "catálogo rosuvastatina");
  assert.match(cat("rosuvastatina").ren, /FDA EE\. UU\./, "catálogo rosuvastatina FDA EE. UU.");
  assert.match(cat("rosuvastatina").ren, /UE/, "catálogo rosuvastatina ficha UE");
  assert.match(RECETA, /⛔ RENAL \(Atorvastatina\)/, "Recetario alerta atorvastatina");
  assert.match(RECETA, /⛔ RENAL \(Rosuvastatina\)/, "Recetario alerta rosuvastatina");
});

test("Tramadol: Grupo II en las apps que lo recetan (filas 6 y 30)", () => {
  const tyo = TYO.match(/tramadol\w*:\s*\{[^}]*controlado:\s*"([^"]+)"/g) || [];
  assert.strictEqual(tyo.length, 2, "TyO tramadol y tramadol con paracetamol");
  tyo.forEach((t) => assert.match(t, /controlado:\s*"Grupo II"/, "TyO: " + t.slice(0, 40)));
  for (const id of ["mg", "cx", "gyo", "mi", "pedi", "geri"]) {
    const m = leer("apps/" + id + "/index.html").match(/tramadol:\s*\{[^}]*(?:controlado|ctrl):\s*"([^"]+)"/);
    assert.ok(m, id + ": sin entrada de tramadol");
    assert.strictEqual(m[1], "Grupo II", id);
  }
  assert.match(leer("apps/anest/index.html"), /id: "tramadol",[^}]*grupo: "II"/, "anest");
  assert.strictEqual(cat("tramadol").frac, "II", "catálogo del Recetario");
});

test("Urg: tramadol en Grupo II (fila 31, Urg v1.8)", () => {
  const u = leer("apps/urg/index.html");
  assert.match(u, /\{ name: "Tramadol 50 mg cápsulas", group: "II",/, "Urg tramadol");
  assert.doesNotMatch(u, /name: "Tramadol[^"]*",\s*group:\s*"III"/, "Urg sin tramadol en III");
  assert.match(u, /Dolor Agudo Severo \(Controlado Grupo II\)/, "Urg título del protocolo");
});

test("Adrenalina IM en anafilaxia: 0.01 mg/kg, tope 0.3 mg < 12 años y 0.5 mg ≥ 12 años (fila 14)", () => {
  const urg = leer("apps/urg/index.html");
  assert.match(urg, /capMg = hasAge \? \(Number\(age\) < 12 \? 0\.3 : 0\.5\) : \(w < 30 \? 0\.3 : 0\.5\)/, "Urg");
  assert.match(PEDI, /const tope = Number\.isFinite\(edadAnios\) && edadAnios >= 0 \? \(edadAnios < 12 \? 0\.3 : 0\.5\) : \(peso < 30 \? 0\.3 : 0\.5\);/, "Pedi");
  assert.match(PEDI, /Math\.min\(tope, Math\.round\(\(peso \* 0\.01 \+ Number\.EPSILON\) \* 100\) \/ 100\)/, "Pedi 0.01 mg/kg con el redondeo de Urg");
  assert.match(urg, /function round\(v, d\) \{[^}]*Number\.EPSILON/, "Urg redondea con EPSILON");
  assert.match(PEDI, /Anafilaxia · Adrenalina IM 1:1,000 \(1 mg\/mL\) — NO IV/, "Pedi rótulo distinto de RCP 1:10,000");
});

test("HTA en el embarazo: labetalol máx. 2,400 mg/día y nifedipino LP máx. 120 mg/día; MG precarga labetalol 100 mg c/12 h (filas 33 y 34)", () => {
  const l = linea(MG, /labetalol:\s*\{[^}]*mg:\s*(\d+)[^}]*max:\s*(\d+)/, "MG labetalol");
  assert.deepStrictEqual([+l[1], +l[2]], [100, 2400], "MG labetalol");
  const n = linea(MG, /nifedipino_lp:\s*\{[^}]*mg:\s*(\d+)[^}]*max:\s*(\d+)[^}]*\}/, "MG nifedipino_lp");
  assert.deepStrictEqual([+n[1], +n[2]], [30, 120], "MG nifedipino LP");
  assert.doesNotMatch(n[0], /media:\s*true/, "nifedipino LP no se parte");
  assert.match(MG, /c\.embarazo \? \[it\("labetalol", 1, 12, 30,/, "MG precarga labetalol c/12 h");
  assert.doesNotMatch(MG, /it\("amlodipino"[^)]*obst/, "MG sin amlodipino en embarazo");
});

test("Prednisona en arteritis de células gigantes: 1 mg/kg/día, máx. 60 mg/día (fila 35)", () => {
  const o = leer("apps/oftalmo/index.html");
  assert.match(o, /function prednisonaMg\(peso\) \{ peso = Number\(peso\); return peso > 0 \? Math\.min\(Math\.round\(peso\), 60\) : NaN; \}/, "Oftalmo 1 mg/kg con tope 60");
  const p = linea(o, /prednisona:\s*\{[^}]*max:\s*"([^"]*)",\s*maxMg:\s*(\d+)/, "Oftalmo prednisona");
  assert.strictEqual(+p[2], 60, "maxMg");
  assert.doesNotMatch(p[1], /POR PRECISAR/, "tope aprobado");
});

test("Oftalmo: acetazolamida (fila 42) y manitol 20 % (fila 43)", () => {
  const o = leer("apps/oftalmo/index.html");
  const a = linea(o, /acetazolamida: \{ gen: "Acetazolamida",[^\n]*/, "acetazolamida")[0];
  assert.match(a, /500 mg VO \(o IV\) una vez; después 250 mg VO c\/6 h/, "carga y mantenimiento");
  assert.match(a, /maxMg: 1000/, "tope 1,000 mg/24 h");
  assert.match(a, /máx\. 750 mg\/día/, "pediatría máx. 750 mg/día");
  assert.match(a, /TFG 10–50 mL\/min: c\/12 h; TFG < 10: evitar/, "ajuste renal");
  const m = linea(o, /manitol: \{ gen: "Manitol 20 %",[^\n]*/, "manitol")[0];
  assert.match(m, /1\.5 g\/kg IV en 30 min o más/, "adulto 1.5 g/kg");
  assert.match(m, /max: "2 g\/kg por dosis/, "tope 2 g/kg");
  assert.match(m, /ped: "1–2 g\/kg IV en 30–60 min/, "pediatría 1–2 g/kg");
  assert.doesNotMatch(m, /POR PRECISAR/, "sin POR PRECISAR");
  assert.match(o, /if \(ctx\.hic\) w\.push\("⛔ NEURO/, "bloqueo con sangrado intracraneal");
});

test("AAS en preeclampsia: 150 mg por la noche, semana 12 a 36, igual en GyO y ENARM (filas 46 y 47)", () => {
  const g = leer("apps/gyo/index.html"), e = leer("apps/enarm/data/gyo-alto-rendimiento.json");
  assert.match(g, /Ácido acetilsalicílico \(AAS\) 150 mg VO por la noche<\/strong> desde la semana 12 \(antes de la 16\) hasta la semana 36/, "GyO");
  assert.doesNotMatch(g, /AAS\) 100–150 mg/, "GyO sin 100–150");
  assert.match(e, /"Ácido acetilsalicílico 150 mg por la noche, desde la semana 12 \(antes de la 16\) hasta la 36"/, "ENARM");
});

test("CAD: la insulina se bloquea con K < 3.5 mEq/L en MI, Urg y ENARM (filas 36 y 37)", () => {
  assert.match(leer("apps/mi/index.html"), /const blockIns = Number\.isFinite\(k\) && k < 3\.5;/, "MI");
  assert.match(leer("apps/urg/index.html"), /var kLock = k < 3\.5;/, "Urg");
  const e = JSON.parse(leer("apps/enarm/data/mi-alto-rendimiento.json")), r3 = e.casos_seriados.flatMap((c) => c.reactivos).find((r) => r.id === "enarm_mi_c002_r3");
  assert.strictEqual(r3.opciones[r3.correcta], "Potasio sérico ≥ 3.5 mEq/L", "ENARM");
  for (const id of ["mi", "urg"]) assert.doesNotMatch(leer("apps/" + id + "/index.html"), /K\S* *(?:<|&lt;) *3\.3/, id + " sin candado de 3.3");
});

test("Paracetamol en Recetario (< 18 años vs adulto < 50 kg): 75 mg/kg/día hasta 4,000 mg en pediatría (fila 114, #3)", () => {
  assert.match(RECETA, /const limitePara = hepato \? 2000 : \(edad !== null && edad < 18 && peso !== null && peso > 0 \? Math\.min\(4000, Math\.round\(peso \* 75\)\) : \(peso !== null && peso < 50 \? 2000 : 4000\)\);/, "Recetario limitePara pediátrico vs adulto");
  assert.match(RECETA, /totalParacetamolDia > limitePara/, "Recetario usa limitePara en acumulado");
});

test("Amoxicilina-clavulanato en OMA pediátrica (relación 14:1): 2,000/4,000 mg en Pedi, ORL y Recetario (fila 114, #4)", () => {
  const p = linea(PEDI, /amoxiclav_oma:\s*\{[^}]*maxDoseMg:\s*(\d+),\s*maxDayMg:\s*(\d+)/, "Pedi amoxiclav_oma");
  assert.deepStrictEqual([+p[1], +p[2]], [2000, 4000], "Pedi amoxiclav_oma");
  assert.match(linea(ORL, /amoxiclav_susp:\s*\{[^}]*maxTxt:\s*"([^"]*)"/, "ORL amoxiclav_susp")[1], /relación 14:1.*2,000 mg\/toma y 4,000 mg\/día/, "ORL amoxiclav_susp");
  assert.strictEqual(topeMg(cat("amoxiclav").tope), 3000, "Recetario tope adulto amoxiclav");
  assert.match(cat("amoxiclav").tope, /4,000 mg\/día/, "Recetario catálogo OMA amoxiclav");
  assert.match(RECETA, /cat\.id === "amoxiclav" \? \(edad !== null && edad < 18 \? 4000 : 3000\)/, "Recetario tope amoxiclav < 18 vs adulto");
});

test("Amoxicilina y amoxiclav con TFG < 30 mL/min en Recetario: aviso amarillo de ajuste renal (fila 114, #5)", () => {
  assert.match(RECETA, /\(cat\.id === "amoxicilina" \|\| cat\.id === "amoxiclav"\) && tfg !== null && tfg < 30[\s\S]{0,220}⚠️ RENAL/, "Recetario aviso renal amoxicilina/amoxiclav");
});

