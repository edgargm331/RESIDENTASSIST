// Ejecutar con node --test pruebas/usmle-step2.test.cjs
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");
const vm = require("node:vm");
const app = path.resolve(__dirname, "../apps/usmle");
const ix = require(path.join(app, "data/manifest-index.json"));
const bancos = ix.bancos.filter(b => b.tipo === "casos").map(b => require(path.join(app, "data", b.archivo)));
const nuevos = bancos.filter(b => b.modulo.startsWith("ck"));
const casos = bancos.flatMap(b => b.casos).filter(c => c.step === "2ck");
const porDisciplina = { med: 158, peds: 60, obgyn: 41, psych: 32, surg: 25 };
const normalizar = s => s.normalize("NFKC").trim().replace(/\s+/g, " ").toLowerCase();

test("Step 2 CK tiene 175 casos distintos y 316 preguntas distribuidas en cinco disciplinas", () => {
  assert.equal(nuevos.length, 7);
  assert.equal(casos.length, 175);
  assert.equal(new Set(casos.map(c => normalizar(c.vineta))).size, casos.length);
  const cuentas = {};
  for (const c of casos) cuentas[c.disciplina] = (cuentas[c.disciplina] || 0) + c.reactivos.length;
  assert.deepEqual(cuentas, porDisciplina);
  const claves = [0, 0, 0, 0], enunciados = new Set();
  for (const banco of nuevos) {
    const hoja = fs.readFileSync(path.resolve(app, "../../docs/revision-usmle", banco.modulo + ".md"), "utf8");
    for (const c of banco.casos) {
      assert.equal(c.step, "2ck");
      assert.equal(c.reactivos.length, 2);
      assert.ok(c.fuentes.length && c.fuentes.every(f => new URL(f).protocol === "https:" && hoja.includes(f)), c.id);
      for (const r of c.reactivos) {
        assert.equal(r.opciones.length, 4, r.id);
        assert.equal(new Set(r.descarte_distractores.map(normalizar)).size, 3, r.id);
        assert.ok(hoja.includes(r.id) && r.explicacion.length > 30, r.id);
        claves[r.correcta]++;
        enunciados.add(normalizar(r.pregunta));
      }
    }
  }
  assert.equal(enunciados.size, 276);
  assert.deepEqual(claves, [69, 69, 69, 69]);
});

// Ejecuta las funciones que usa la aplicación, sin una segunda implementación del reparto.
const html = fs.readFileSync(path.join(app, "index.html"), "utf8");
function fragmento(inicio, fin) {
  const a = html.indexOf(inicio), b = html.indexOf(fin, a);
  assert.ok(a >= 0 && b > a, inicio);
  return html.slice(a, b);
}
const motor = vm.runInNewContext([
  fragmento("const USMLE_CFG =", "\n"),
  fragmento("function mulberry32(", "\n"),
  fragmento("function barajar(", "\n"),
  fragmento("function indexar(", "async function getJSON"),
  fragmento("function itemsDeCasos(", "\n"),
  fragmento("function esEtica(", "/* ================= Calificación de simulacro"),
  "({ indexar, armarSimulacro, mulberry32, limitesBloques, MODOS, esEtica })"
].join("\n"));
const datos = motor.indexar(bancos);

for (const [modo, n, bloques] of [["completo", 316, 16], ["medio", 160, 8], ["bloque", 20, 1], ["etica", 20, 1], ["urg", 20, 1]]) {
  test("Simulacro " + modo + " sin repetir, truncar o separar casos en 100 órdenes", () => {
    const primeros = new Set();
    for (let seed = 1; seed <= 100; seed++) {
      const items = motor.armarSimulacro(datos, modo, undefined, motor.mulberry32(seed));
      assert.equal(items.length, n);
      assert.equal(new Set(items.map(x => x.rid)).size, n);
      primeros.add(items[0].rid);
      const cortes = motor.limitesBloques(items, motor.MODOS[modo].bloques, 20);
      assert.equal(cortes.length, bloques + 1);
      for (let i = 0; i < bloques; i++) {
        const tam = cortes[i + 1] - cortes[i];
        assert.equal(tam, modo === "completo" && i >= 12 ? 19 : 20);
        for (let j = cortes[i]; j < cortes[i + 1];) {
          const c = datos.caso[items[j].c];
          assert.equal(c.step, "2ck");
          if (modo === "etica") assert.ok(motor.esEtica(c));
          if (modo === "urg") assert.ok(c.etiquetas.includes("emergency"));
          for (const r of c.reactivos) {
            assert.ok(j < cortes[i + 1], r.id);
            assert.equal(items[j++].rid, r.id);
          }
        }
      }
    }
    assert.ok(primeros.size > 1);
  });
}
