// node --test pruebas/mir-bancos.test.cjs
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");
const vm = require("node:vm");
const app = path.resolve(__dirname, "../apps/mir");
const SCH = require(path.join(app, "mir-schema-1.0.js"));
const indice = require(path.join(app, "data/manifest-index.json"));
const bancos = indice.bancos.filter(b => b.tipo === "casos").map(b => require(path.join(app, "data", b.archivo)));
const originales = bancos.filter(b => SCH.AREAS.includes(b.modulo));
const nuevos = bancos.filter(b => !originales.includes(b));
const normalizar = s => s.normalize("NFKC").trim().replace(/\s+/g, " ").toLowerCase();

test("Los seis bancos originales y los veintitrés adicionales tienen casos distintos y cubren las 30 asignaturas", () => {
  assert.deepEqual(SCH.validarIndice(indice), []);
  assert.deepEqual(SCH.validarConjunto(bancos), []);
  assert.equal(originales.length, 6);
  assert.equal(originales.flatMap(b => b.casos).flatMap(c => c.reactivos).length, 31);
  assert.equal(nuevos.length, 23);
  const casos = bancos.flatMap(b => b.casos);
  assert.equal(casos.length, 420);
  assert.equal(new Set(casos.map(c => normalizar(c.vineta))).size, casos.length);
  assert.deepEqual(new Set(casos.map(c => c.asignatura)), new Set(SCH.ASIGNATURAS));
  assert.equal(casos.flatMap(c => c.reactivos).length, 421);
});

test("Cada caso nuevo tiene una pregunta propia, cuatro opciones, descartes y fuentes en su hoja de revisión", () => {
  const enunciados = new Set();
  for (const b of nuevos) {
    assert.deepEqual(SCH.validarBanco(b), []);
    const hoja = fs.readFileSync(path.resolve(app, "../../docs/revision-mir", b.modulo + ".md"), "utf8");
    for (const c of b.casos) {
      assert.equal(c.reactivos.length, 1);
      const r = c.reactivos[0];
      assert.ok(c.fuentes.length && c.fuentes.every(url => new URL(url).protocol === "https:" && hoja.includes(url)), c.id);
      assert.ok(hoja.includes(r.id) && r.explicacion.length > 30, r.id);
      assert.equal(r.opciones.length, 4);
      assert.equal(new Set(r.descarte_distractores.map(normalizar)).size, 3, r.id);
      enunciados.add(normalizar(r.pregunta));
    }
  }
  assert.equal(enunciados.size, 390);
  const claves = SCH.sesgoCorrectas(nuevos).conteo;
  assert.equal(Math.max(...claves) - Math.min(...claves), 1);
});

// Usa el motor de la aplicación para probar los sorteos reales sin replicar su lógica.
const html = fs.readFileSync(path.join(app, "index.html"), "utf8");
function parte(inicio, fin = "\n") {
  const a = html.indexOf(inicio), b = html.indexOf(fin, a);
  assert.ok(a !== -1 && b > a, inicio);
  return html.slice(a, b);
}
const motor = vm.runInNewContext([
  parte("function mulberry32("), parte("function barajar("), parte("function pct("),
  parte("const RESERVA_DESDE"), parte("const BUCKETS"), parte("function bucketDe("),
  parte("function indexar(", "async function getJSON"),
  parte("function filtrarCasos(", "function guardarSim("),
  "({ indexar, armarSimulacro, filtrarCasos, mulberry32, calificar, nuevoSim, MODOS })"
].join("\n"), { SCH });
const D = motor.indexar(bancos);

for (const [modo, n] of [["completo", 210], ["medio", 105], ["mini", 50], ["prev", 50]]) {
  test(modo + " alcanza su tamaño sin repetir, partir o truncar casos en 100 sorteos", () => {
    const primeros = new Set();
    for (let seed = 1; seed <= 100; seed++) {
      const items = motor.armarSimulacro(D, modo, undefined, motor.mulberry32(seed));
      assert.equal(items.length, n);
      assert.equal(new Set(items.map(i => i.rid)).size, n);
      primeros.add(items[0].rid);
      for (let i = 0; i < n;) {
        const c = D.caso[items[i].c];
        if (modo === "prev") assert.equal(c.area, "prev");
        for (const r of c.reactivos) assert.equal(items[i++].rid, r.id);
      }
      if (modo === "completo") {
        assert.notEqual(items[199].c, items[200].c);
        const areas = {};
        for (const it of items.slice(0, 200)) {
          const a = D.caso[it.c].area;
          areas[a] = (areas[a] || 0) + 1;
        }
        assert.deepEqual(areas, { med: 90, cx: 30, pedi: 20, gyo: 20, psiq: 10, prev: 30 });
      }
    }
    assert.ok(primeros.size > 1);
  });
}

test("Los modelos A y B se reproducen sin cruces, con casos completos y reservas independientes", () => {
  const vistos = new Set(), preguntas = new Set();
  const modelo = (d, nombre, seed) => motor.armarSimulacro(d, "completo", 210, motor.mulberry32(seed), nombre);
  for (const nombre of ["A", "B"]) {
    const items = modelo(D, nombre, 1);
    assert.equal(items.length, 210);
    assert.deepEqual(items, modelo(D, nombre, 10));
    assert.equal(modelo(motor.indexar(originales), nombre, 5).length, 0);
    assert.equal(modelo({ ...D, errores: ["archivo ausente"] }, nombre, 2).length, 0);
    for (const bloque of [items.slice(0, 200), items.slice(200)]) {
      const areas = {};
      for (let i = 0; i < bloque.length;) {
        const caso = D.caso[bloque[i].c];
        assert.ok(!vistos.has(caso.id), caso.id);
        vistos.add(caso.id);
        for (const r of caso.reactivos) {
          assert.equal(bloque[i++].rid, r.id);
          preguntas.add(r.id);
          areas[caso.area] = (areas[caso.area] || 0) + 1;
        }
      }
      assert.deepEqual(areas, bloque.length === 200
        ? { med: 90, cx: 30, pedi: 20, gyo: 20, psiq: 10, prev: 30 }
        : { med: 5, cx: 2, pedi: 1, gyo: 1, prev: 1 });
    }
  }
  assert.equal(preguntas.size, 420);
});

test("El examen de 270 minutos mantiene los blancos y puntúa la reserva aparte", () => {
  const items = motor.armarSimulacro(D, "completo", 210, motor.mulberry32(73));
  const sim = motor.nuevoSim("completo", items, motor.MODOS.completo.min);
  assert.equal(sim.durMs, 270 * 60000);
  items.forEach(({ rid }, i) => {
    if (i !== 199) sim.resp[i] = (D.rx[rid].r.correcta + (i < 198 ? 0 : 1)) % 4;
  });
  const nota = motor.calificar(sim, D);
  assert.deepEqual([nota.total, nota.correctas, nota.errores, nota.blanco, nota.puntos], [200, 198, 1, 1, 593]);
  assert.deepEqual([nota.reserva.n, nota.reserva.errores, nota.reserva.puntos], [10, 10, -10]);
});

test("Filtrar por asignatura respeta área y urgencias aunque falten bancos", () => {
  const urgentes = motor.filtrarCasos(D, { asignatura: "cardiologia", area: "med", urg: true }, {});
  assert.ok(urgentes.length && urgentes.every(c => c.asignatura === "cardiologia" && c.etiquetas.includes("urgencias")));
  assert.equal(motor.filtrarCasos(D, { asignatura: "cardiologia", area: "pedi" }, {}).length, 0);
  const parcial = motor.indexar(originales);
  const items = motor.armarSimulacro(parcial, "completo", 210, motor.mulberry32(1));
  assert.equal(new Set(items.map(i => i.rid)).size, 31);
  assert.equal(items.length, 31);
});
