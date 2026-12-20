// Límites de Cloudflare para publicar residentassist.app: 25 MiB por archivo y 20,000 archivos.
// Correr: node --test pruebas/limites-publicacion.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const L = require("../herramientas/limites_publicacion.cjs");

const ROOT = path.resolve(__dirname, "..");

test("ningún archivo del repo pasa de 25 MiB y no hay más de 20,000 archivos", () => {
  const r = L.revisar(L.listaLocal(ROOT));
  console.log(L.reporte(r));
  assert.deepEqual(r.grandes.map((f) => f.ruta), [], "Estos archivos harían fallar la publicación en Cloudflare");
  assert.equal(r.demasiados, false, "Demasiados archivos para un despliegue de Cloudflare");
});

test("revisar() separa lo que falla de lo que solo está cerca del tope", () => {
  const r = L.revisar([
    { ruta: "a.mp4", bytes: L.MAX_BYTES + 1 },
    { ruta: "b.mp4", bytes: Math.round(L.MAX_BYTES * 0.9) },
    { ruta: "c.html", bytes: 1000 }
  ]);
  assert.deepEqual(r.grandes.map((f) => f.ruta), ["a.mp4"]);
  assert.deepEqual(r.cerca.map((f) => f.ruta), ["b.mp4"]);
  assert.equal(r.mayor.ruta, "a.mp4");
  const muchos = L.revisar(Array.from({ length: L.MAX_FILES + 1 }, (_, i) => ({ ruta: `f${i}`, bytes: 1 })));
  assert.equal(muchos.demasiados, true);
});

test("listaDeArbol() lee el árbol de la API de GitHub y rechaza uno truncado", () => {
  const lista = L.listaDeArbol({ truncated: false, tree: [
    { path: "apps", type: "tree" },
    { path: "apps/x.mp4", type: "blob", size: 123 }
  ] });
  assert.deepEqual(lista, [{ ruta: "apps/x.mp4", bytes: 123 }]);
  assert.throws(() => L.listaDeArbol({ truncated: true, tree: [] }), /truncado/);
});
