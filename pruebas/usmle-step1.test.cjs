// Ejecutar con node --test pruebas/usmle-step1.test.cjs
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");
const app = path.resolve(__dirname, "../apps/usmle");
const schema = require(path.join(app, "usmle-schema-1.0.js"));
const ix = require(path.join(app, "data/manifest-index.json"));
const bancos = ix.bancos.filter(b => b.tipo === "casos").map(b => require(path.join(app, "data", b.archivo)));
const casos = bancos.flatMap(b => b.casos);
const step1 = casos.filter(c => c.step === "1");
const nuevos = bancos.filter(b => b.modulo.startsWith("step") && b.modulo !== "stepone");
const normalizar = s => s.normalize("NFKC").trim().replace(/\s+/g, " ").toLowerCase();

test("Step 1 cubre 18 sistemas sin duplicar viñetas y conserva los bancos originales de Step 2 CK", () => {
  assert.deepEqual(schema.validarIndice(ix), []);
  for (const b of bancos) assert.deepEqual(schema.validarBanco(b), []);
  assert.deepEqual(schema.validarConjunto(bancos), []);
  assert.equal(step1.length, 296);
  assert.equal(step1.flatMap(c => c.reactivos).length, 560);
  assert.equal(new Set(step1.map(c => normalizar(c.vineta))).size, step1.length);
  assert.deepEqual(new Set(step1.map(c => c.sistema)), new Set(schema.SISTEMAS));
  const ck = bancos.filter(b => ["med", "peds", "obgyn", "psych", "surg"].includes(b.modulo)).flatMap(b => b.casos);
  assert.ok(ck.every(c => c.step === "2ck"));
  assert.equal(ck.length, 37);
  assert.equal(ck.flatMap(c => c.reactivos).length, 40);
});

test("Cada banco nuevo tiene 20 casos, 40 preguntas con descartes, claves equilibradas y referencias en la hoja de revisión", () => {
  assert.equal(nuevos.length, 13);
  const preguntas = new Set();
  for (const b of nuevos) {
    const hoja = fs.readFileSync(path.resolve(app, "../../docs/revision-usmle", b.modulo + ".md"), "utf8");
    assert.equal(b.casos.length, 20);
    assert.deepEqual(schema.sesgoCorrectas([b]).conteo.slice(0, 4), [10, 10, 10, 10]);
    for (const c of b.casos) {
      assert.equal(c.step, "1");
      assert.equal(c.reactivos.length, 2);
      assert.ok(c.fuentes.length);
      for (const url of c.fuentes) {
        assert.equal(new URL(url).protocol, "https:");
        assert.ok(hoja.includes("](" + url + ")"), c.id);
      }
      for (const r of c.reactivos) {
        const pregunta = normalizar(r.pregunta);
        assert.ok(!preguntas.has(pregunta), r.id);
        preguntas.add(pregunta);
        assert.equal(new Set(r.opciones.map(normalizar)).size, 4, r.id);
        assert.equal(new Set(r.descarte_distractores.map(normalizar)).size, 3, r.id);
        assert.ok(hoja.includes(r.id), r.id);
      }
    }
  }
  assert.equal(preguntas.size, 520);
});

test("Los simulacros de Step 1 contienen dos conjuntos disjuntos de 280 preguntas", () => {
  const a = step1.filter(c => !c.formulario);
  const b = step1.filter(c => c.formulario === "B");
  assert.equal(a.length, 156);
  assert.equal(b.length, 140);
  for (const casos of [a, b]) {
    assert.equal(casos.flatMap(c => c.reactivos).length, 280);
    assert.deepEqual(new Set(casos.map(c => c.sistema)), new Set(schema.SISTEMAS));
  }
  const ids = new Set(a.flatMap(c => c.reactivos.map(r => r.id)));
  for (const c of b) {
    assert.equal(c.reactivos.length, 2);
    for (const r of c.reactivos) assert.ok(!ids.has(r.id), r.id);
  }
});
