const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");

function loadRecetaData() {
  const ctxCat = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROOT, "apps/receta/catalogo.js"), "utf8"), ctxCat);
  const ctxTpl = { window: {} };
  vm.runInNewContext(fs.readFileSync(path.join(ROOT, "apps/receta/plantillas.js"), "utf8"), ctxTpl);
  return {
    cat: ctxCat.window.RECETA_CATALOGO,
    esps: ctxTpl.window.RECETA_ESPECIALIDADES,
    adulto: ctxTpl.window.RECETA_PLANTILLAS,
    ped: ctxTpl.window.RECETA_PLANTILLAS_PED
  };
}

test("plantillas: 11 especialidades, 56 de adulto + 9 pediátricas = 65 con IDs únicos", () => {
  const { esps, adulto, ped } = loadRecetaData();
  assert.strictEqual(esps.length, 11);
  assert.strictEqual(adulto.length, 56);
  assert.strictEqual(ped.length, 9);
  const todas = adulto.concat(ped);
  assert.strictEqual(todas.length, 65);
  const espIds = new Set(esps.map((e) => e.id));
  const tplIds = new Set(todas.map((t) => t.id));
  assert.strictEqual(tplIds.size, 65);
  todas.forEach((t) => {
    assert.ok(espIds.has(t.esp), "especialidad inválida en " + t.id + ": " + t.esp);
  });
  esps.forEach((e) => {
    const n = todas.filter((t) => t.esp === e.id).length;
    assert.ok(n >= 3, "especialidad con pocas plantillas (" + e.id + "): " + n);
  });
});

test("plantillas: todos los fármacos y opcionales existen en catalogo.js, ninguno es Grupo I y campos RIS completos", () => {
  const { cat, adulto, ped } = loadRecetaData();
  const map = new Map(cat.map((m) => [m.id, m]));
  adulto.forEach((t) => {
    assert.ok(t.diag && t.cie10 && t.fuente && t.pob && t.indic && t.grupo && t.tags, "faltan campos RIS en " + t.id);
    assert.ok(Array.isArray(t.items) && t.items.length >= 1, "sin items en " + t.id);
    t.items.concat(t.opc || []).forEach((it) => {
      const m = map.get(it.catId);
      assert.ok(m, t.id + " referencia catId inexistente: " + it.catId);
      assert.notStrictEqual(m.frac, "I", t.id + " contiene Grupo I: " + it.catId);
      assert.ok(it.pres && it.via && it.dosis && it.freqH > 0 && it.dias > 0, "item incompleto en " + t.id);
    });
  });
  ped.forEach((t) => {
    assert.ok(t.ped === true && /^ped_/.test(t.id), "id ped inválido: " + t.id);
    assert.ok(t.diag && t.cie10 && t.fuente && t.pob && t.indic, "faltan campos RIS en " + t.id);
    t.items.forEach((it) => {
      const m = map.get(it.catId);
      assert.ok(m, t.id + " referencia catId inexistente: " + it.catId);
      assert.notStrictEqual(m.frac, "I", t.id + " contiene Grupo I: " + it.catId);
    });
  });
});

test("plantillas: dosis canónicas críticas y clonazepam solo opcional en Psiquiatría", () => {
  const { adulto } = loadRecetaData();
  const find = (id) => adulto.find((t) => t.id === id);
  assert.strictEqual(find("gyo_pree_aas").items[0].mgToma, 150);
  assert.strictEqual(find("mg_hta_emb").items[0].catId, "labetalol");
  assert.strictEqual(find("mg_hta_emb").items[0].mgToma, 100);
  assert.strictEqual(find("tyo_cervicalgia").items.find((i) => i.catId === "metocarbamol").mgToma, 500);
  assert.strictEqual(find("derma_atopia").items[0].catId, "mometasona");
  assert.ok(!find("psiq_tag").items.some((i) => i.catId === "clonazepam"));
  assert.ok(find("psiq_tag").opc.some((i) => i.catId === "clonazepam"));
});
