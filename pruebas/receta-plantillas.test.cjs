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

test("plantillas: 15 especialidades, 194 de adulto + 28 pediátricas = 222 con IDs únicos", () => {
  const { esps, adulto, ped } = loadRecetaData();
  assert.strictEqual(esps.length, 15);
  assert.strictEqual(adulto.length, 194);
  assert.strictEqual(ped.length, 28);
  const todas = adulto.concat(ped);
  assert.strictEqual(todas.length, 222);
  const espIds = new Set(esps.map((e) => e.id));
  const tplIds = new Set(todas.map((t) => t.id));
  assert.strictEqual(tplIds.size, 222);
  for (const nueva of ["urg", "gastro", "neuro", "uro"]) {
    assert.ok(espIds.has(nueva), "falta especialidad nueva: " + nueva);
  }
  todas.forEach((t) => {
    assert.ok(espIds.has(t.esp), "especialidad inválida en " + t.id + ": " + t.esp);
  });
  esps.forEach((e) => {
    const n = todas.filter((t) => t.esp === e.id).length;
    assert.ok(n >= 10, "especialidad con pocas plantillas (" + e.id + "): " + n);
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

test("plantillas: sin sobredosis diarias, sin AINE sistémico duplicado, sin doble anticoagulante ni nitrato+PDE5", () => {
  const { cat, adulto, ped } = loadRecetaData();
  const map = new Map(cat.map((m) => [m.id, m]));
  const parseTope = (t) => {
    if (!t) return null;
    const s = String(t).replace(/,/g, "");
    let m = s.match(/(\d+(?:\.\d+)?)\s*g\/d[ií]a/i);
    if (m) return Number(m[1]) * 1000;
    m = s.match(/(\d+(?:\.\d+)?)\s*mg\/d[ií]a/i);
    return m ? Number(m[1]) : null;
  };
  const NIT = new Set(["isosorbida_dinitrato", "isosorbida_mononitrato"]);
  const PDE = new Set(["sildenafil", "tadalafil"]);
  const AC = new Set(["enoxaparina", "heparina", "rivaroxaban", "apixaban", "dabigatran", "acenocumarol", "warfarina"]);
  const checkSet = (id, items) => {
    let ainesSys = 0, paraDia = 0;
    const nit = [], pde = [], ac = [];
    items.forEach((it) => {
      const c = map.get(it.catId);
      const isSys = /\b(oral|im|iv|rectal|sublingual|sc)\b/i.test(c.vias);
      if ((c.al || []).includes("aine") && isSys) ainesSys++;
      if (NIT.has(c.id)) nit.push(c.id);
      if (PDE.has(c.id)) pde.push(c.id);
      if (AC.has(c.id) && !ac.includes(c.id)) ac.push(c.id);
      const mgDia = Number(it.mgToma) > 0 ? Number(it.mgToma) * (24 / Number(it.freqH)) : 0;
      if (c.id === "paracetamol") paraDia += mgDia;
      const tope = c.id === "amoxiclav" ? 3000 : parseTope(c.tope);
      if (tope && mgDia > tope && c.id !== "paracetamol") {
        assert.fail(id + " rebasa tope diario de " + c.id + ": " + mgDia + " > " + tope);
      }
      const cant = Number(it.cant) > 0 ? Math.round(Number(it.cant)) : Math.ceil((Number(it.uni) || 1) * (24 / it.freqH) * it.dias - 1e-9);
      assert.ok(cant >= 1 && cant <= 999, id + " cant fuera de rango: " + cant);
    });
    assert.ok(ainesSys <= 1, id + " duplica AINE sistémico");
    assert.ok(paraDia <= 4000, id + " rebasa 4 g/día paracetamol: " + paraDia);
    assert.ok(!(nit.length && pde.length), id + " combina nitrato + PDE5");
    assert.ok(ac.length <= 1, id + " combina doble anticoagulante");
  };
  adulto.forEach((t) => {
    checkSet(t.id, t.items);
    if (t.opc && t.opc.length) checkSet(t.id + "+opc", t.items.concat(t.opc));
  });
  ped.forEach((t) => {
    assert.ok(!t.minAgeMonths || t.minAgeMonths <= 36, t.id + " minAgeMonths > 36");
  });
});
