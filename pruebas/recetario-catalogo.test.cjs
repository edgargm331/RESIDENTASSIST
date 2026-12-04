/* Pruebas de integridad clinica y regulatoria del catalogo del Recetario (Fase 0).
   Correr: node --test pruebas/recetario-catalogo.test.cjs */
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const CAT_DIR = path.join(ROOT, "docs", "recetario-catalogo");

const CHAPTERS = [
  "01-dolor-infecciones.md",
  "02-cardio-metabolico-hema.md",
  "03-gastro-respiratorio-alergia.md",
  "04-neuro-psiq-uro-gineco.md",
  "05-derma-oftalmo-orl-otros.md"
];

const VALID_FRAC = new Set(["I", "II", "III", "IV", "V"]);
const VALID_AB = new Set(["Sí", "No"]);
const VALID_EP = new Set(["compatible", "precaución", "evitar", "POR PRECISAR"]);
const VALID_AL = new Set([
  "—",
  "betalactamico_penicilina", "betalactamico_cefalosporina", "betalactamico_carbapenem", "betalactamico_monobactam",
  "sulfonamida", "aine", "salicilato", "pirazolona", "opioide", "macrolido", "fluoroquinolona", "tetraciclina",
  "aminoglucosido", "lincosamida", "nitroimidazol", "nitrofurano", "glicopeptido", "oxazolidinona", "azol",
  "anestesico_amida", "anestesico_ester", "ieca", "araii", "benzodiacepina", "estatina",
  "anticonvulsivante_aromatico", "corticoide", "yodo", "paracetamol", "heparina", "tiazida",
  "diuretico_asa", "antimicotico_polieno", "retinoides", "colchicina"
]);

const MUST_38 = [
  "paracetamol", "ibuprofeno", "naproxeno", "celecoxib", "meloxicam", "ketorolaco", "diclofenaco", "diclofenaco_topico",
  "metamizol", "tramadol", "tramadol_paracetamol", "buprenorfina", "morfina", "clonazepam", "diazepam",
  "amoxicilina", "amoxiclav", "cefalexina", "dicloxacilina", "azitromicina", "clindamicina", "doxiciclina",
  "nitrofurantoina", "fosfomicina", "tmpsmx", "ciprofloxacino", "vso", "omeprazol", "ondansetron",
  "losartan", "amlodipino", "metformina", "metocarbamol", "pregabalina", "salbutamol",
  "enoxaparina", "rivaroxaban", "apixaban"
];

function parseCatalog() {
  const counts = {};
  const all = [];
  for (const file of CHAPTERS) {
    const src = fs.readFileSync(path.join(CAT_DIR, file), "utf8");
    let count = 0;
    src.split(/\r?\n/).forEach((line, idx) => {
      if (!line.startsWith("|")) return;
      if (line.startsWith("| id ") || line.startsWith("|---")) return;
      const cols = line.replace(/^\|/, "").replace(/\|$/, "").split("|").map((x) => x.trim());
      assert.equal(cols.length, 12, `${file}:${idx + 1} debe tener 12 columnas`);
      count++;
      const [id, nombre, pres, vias, frac, ab, alergia, tope, renal, emb, lac, notas] = cols;
      all.push({ file, line: idx + 1, id, nombre, pres, vias, frac, ab, alergia, tope, renal, emb, lac, notas });
    });
    counts[file] = count;
  }
  return { counts, all };
}

const { counts, all } = parseCatalog();
const byId = new Map(all.map((r) => [r.id, r]));

test("catalogo: 5 capitulos con >= 70 genericos cada uno y 390-420 unicos en total", () => {
  for (const file of CHAPTERS) {
    assert.ok(counts[file] >= 70, `${file} tiene ${counts[file]} (<70)`);
  }
  assert.ok(all.length >= 390 && all.length <= 420, `total=${all.length} fuera de [390, 420]`);
  const ids = new Set();
  const names = new Set();
  for (const r of all) {
    assert.match(r.id, /^[a-z0-9_]+$/, `id invalido: ${r.id}`);
    assert.ok(!ids.has(r.id), `id duplicado: ${r.id}`);
    ids.add(r.id);
    const nk = r.nombre.toLowerCase();
    assert.ok(!names.has(nk), `nombre generico duplicado: ${r.nombre}`);
    names.add(nk);
  }
});

test("catalogo: incluye los 38 genericos base de MG, TyO y Anest", () => {
  for (const reqId of MUST_38) {
    assert.ok(byId.has(reqId), `falta generico requerido: ${reqId}`);
  }
});

test("catalogo: fracciones, antibioticos, embarazo, lactancia y clases de alergia en vocabulario valido", () => {
  for (const r of all) {
    assert.ok(VALID_FRAC.has(r.frac), `${r.id}: fraccion invalida "${r.frac}"`);
    assert.ok(VALID_AB.has(r.ab), `${r.id}: antibiotico invalido "${r.ab}"`);
    assert.ok(VALID_EP.has(r.emb), `${r.id}: embarazo invalido "${r.emb}"`);
    assert.ok(VALID_EP.has(r.lac), `${r.id}: lactancia invalida "${r.lac}"`);
    const cls = r.alergia.split(",").map((x) => x.trim()).filter(Boolean);
    assert.ok(cls.length > 0, `${r.id}: clase de alergia vacia`);
    for (const c of cls) {
      assert.ok(VALID_AL.has(c), `${r.id}: clase de alergia desconocida "${c}"`);
    }
  }
});

test("catalogo: cero dosis sugeridas en presentaciones, topes y notas", () => {
  const DOSE_RE = /(?:\bc\/\s*\d+\s*h|\bcada\s+\d+\s*(?:h|hora|día|dias|semana|mes)|por\s+\d+\s*d[ií]as|tomar\s+\d+|aplicar\s+\d+|dosis\s+[uú]nica)/i;
  for (const r of all) {
    [r.nombre, r.pres, r.vias, r.tope, r.renal, r.notas].forEach((cell) => {
      assert.ok(!DOSE_RE.test(cell), `${r.id}: posible dosis sugerida detectada -> "${cell}"`);
    });
  }
});

test("catalogo: invariantes clinicas y regulatorias mexicanas", () => {
  const SYS_RE = /\b(oral|im|iv|rectal|sublingual|sc)\b/i;

  // Grupo I bloqueado en app
  for (const id of ["morfina", "fentanilo", "oxicodona", "hidromorfona", "metadona", "tapentadol", "codeina"]) {
    const r = byId.get(id);
    assert.ok(r, `falta grupo I ${id}`);
    assert.equal(r.frac, "I", `${id} debe ser fraccion I`);
    assert.match(r.notas, /Bloqueado en app|Recetario Especial COFEPRIS/i, `${id} debe marcar bloqueo COFEPRIS`);
  }

  // Estupefacientes del art. 234 LGS (Grupo I): metilfenidato y buprenorfina
  for (const id of ["metilfenidato", "buprenorfina"]) {
    assert.equal(byId.get(id).frac, "I", `${id} debe ser Grupo I (art. 234)`);
    assert.match(byId.get(id).notas, /Art\. 234/i, `${id} debe citar art. 234`);
  }

  // Controlados Grupo II (art. 245 fr. III + art. 251) y Grupo III (art. 245 fr. IV + art. 252)
  for (const id of ["diazepam", "clonazepam", "alprazolam", "lorazepam", "bromazepam", "clobazam", "midazolam", "triazolam", "zolpidem", "tramadol", "tramadol_paracetamol"]) {
    assert.equal(byId.get(id).frac, "II", `${id} debe ser Grupo II`);
  }
  assert.equal(byId.get("fenobarbital").frac, "III");
  assert.match(byId.get("fenobarbital").notas, /art\. 252/i);
  assert.match(byId.get("zolpidem").notas, /POR PRECISAR/);
  assert.match(byId.get("tapentadol").notas, /POR PRECISAR/);
  assert.match(byId.get("tramadol").notas, /300 mg\/d/i);
  assert.match(byId.get("tramadol_paracetamol").notas, /contiene paracetamol/i);

  // Paracetamol
  const para = byId.get("paracetamol");
  assert.match(para.tope, /4\s*g\/día/i);
  assert.match(para.notas, /hepatopatía.*2\s*g\/d/i);

  // AINEs sistemicos, IECA, ARA-II, fluoroquinolonas, tetraciclinas, estatinas, retinoides, metformina y nitrofurantoina
  for (const r of all) {
    const cls = new Set(r.alergia.split(",").map((x) => x.trim()));
    const isSys = SYS_RE.test(r.vias);
    if (cls.has("aine") && isSys) {
      assert.match(r.renal, /TFG\s*<\s*60/i, `${r.id}: AINE sistemico debe alertar TFG < 60`);
      assert.equal(r.emb, "evitar", `${r.id}: AINE sistemico debe ser evitar en embarazo`);
      assert.match(r.notas, /duplicidad AINE/i, `${r.id}: AINE sistemico debe mencionar duplicidad AINE`);
    }
    for (const c of ["ieca", "araii", "fluoroquinolona", "tetraciclina", "estatina"]) {
      if (cls.has(c) && isSys) {
        assert.equal(r.emb, "evitar", `${r.id} (${c}) debe ser evitar en embarazo`);
      }
    }
    if (cls.has("retinoides")) {
      assert.equal(r.emb, "evitar", `${r.id} retinoide debe ser evitar en embarazo`);
    }
    if (cls.has("betalactamico_penicilina") || cls.has("betalactamico_cefalosporina") || cls.has("betalactamico_carbapenem")) {
      assert.equal(r.ab, "Sí", `${r.id} betalactamico debe marcar Antibiótico = Sí`);
    }
  }
  assert.match(byId.get("metformina").renal, /TFG\s*<\s*30/i);
  assert.match(byId.get("nitrofurantoina").renal, /TFG\s*<\s*30/i);
});

test("catalogo: README refleja exactamente los conteos reales por capitulo y total", () => {
  const readme = fs.readFileSync(path.join(CAT_DIR, "README.md"), "utf8");
  for (const file of CHAPTERS) {
    const re = new RegExp("`" + file.replace(/\./g, "\\.") + "`\\s*\\|\\s*" + counts[file] + "\\s*\\|");
    assert.match(readme, re, `README no coincide con conteo de ${file} (${counts[file]})`);
  }
  const totRe = new RegExp("\\*\\*Total\\*\\*\\s*\\|\\s*\\*\\*5 capítulos\\*\\*\\s*\\|\\s*\\*\\*" + all.length + "\\*\\*");
  assert.match(readme, totRe, `README no coincide con total (${all.length})`);
});
