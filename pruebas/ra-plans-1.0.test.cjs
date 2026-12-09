// Pruebas unitarias de core/ra-plans-1.0.js (matriz de planes MXN y capacidades por plan)
// Correr: node --test pruebas/ra-plans-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { pathToFileURL } = require("node:url");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-plans-1.0.js"), "utf8");
const CLOUD_BILLING = path.resolve(ROOT, "..", "residentassist-cloud", "src", "billing.js");

function loadPlans() {
  const store = new Map();
  let writes = 0;
  const ls = {
    get length() { return store.size; },
    getItem(k) { return store.has(k) ? store.get(k) : null; },
    setItem(k, v) { writes++; store.set(k, String(v)); },
    _writes: () => writes
  };
  const win = { localStorage: ls };
  const ctx = vm.createContext({
    window: win,
    globalThis: win,
    localStorage: ls,
    Array,
    Object,
    String,
    Number,
    Math,
    JSON,
    RegExp,
    Error
  });
  vm.runInContext(SRC, ctx);
  return { RAPlans: win.RAPlans, ls };
}

test("1. sintaxis ES5 estricta, cero red/URLs/dialogos ni escrituras al cargar", () => {
  const clean = SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
  assert.ok(!/=>|\blet\b|\bconst\b|\bclass\b|`|\basync\b|\bawait\b|\.\.\./.test(clean), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML|localStorage/.test(SRC), "sin red, URLs, dialogos ni localStorage");
  const { RAPlans, ls } = loadPlans();
  const J = (x) => JSON.parse(JSON.stringify(x));
  assert.equal(RAPlans.version, "1.0.0");
  assert.equal(ls._writes(), 0);
  const st = J(RAPlans.selfTest());
  assert.equal(st.ok, true, "selfTest fallo: " + st.failed.join(", "));
});

test("2. resolucion fail-closed de estados inactivos y planes desconocidos", () => {
  const { RAPlans } = loadPlans();
  assert.equal(RAPlans.resolveEffectivePlan("free"), "free");
  assert.equal(RAPlans.resolveEffectivePlan("enarm"), "enarm");
  assert.equal(RAPlans.resolveEffectivePlan("residente"), "residente");
  assert.equal(RAPlans.resolveEffectivePlan("consultorio"), "consultorio");
  assert.equal(RAPlans.resolveEffectivePlan("desconocido"), "free");
  assert.equal(RAPlans.resolveEffectivePlan(null), "free");

  assert.equal(RAPlans.resolveEffectivePlan("consultorio", "active"), "consultorio");
  assert.equal(RAPlans.resolveEffectivePlan("residente", "trialing"), "residente");
  assert.equal(RAPlans.resolveEffectivePlan("consultorio", "past_due"), "free");
  assert.equal(RAPlans.resolveEffectivePlan("residente", "canceled"), "free");
  assert.equal(RAPlans.resolveEffectivePlan("enarm", "incomplete"), "free");

  assert.equal(RAPlans.canUse("consultorio", "consultorio_lite", "past_due"), false);
  assert.equal(RAPlans.canUse("consultorio", "apps_offline", "past_due"), true);
});

test("3. matriz exacta de capacidades, precios y recomendaciones por plan", () => {
  const { RAPlans } = loadPlans();
  const countUnlocked = (planId, status) => RAPlans.getCapabilities(planId, status).filter((c) => c.unlocked).length;
  assert.equal(countUnlocked("free"), 2);
  assert.equal(countUnlocked("enarm"), 3);
  assert.equal(countUnlocked("residente"), 4);
  assert.equal(countUnlocked("consultorio"), 6);

  assert.equal(RAPlans.canUse("free", "apps_offline"), true);
  assert.equal(RAPlans.canUse("free", "rag_fhir_local"), true);
  assert.equal(RAPlans.canUse("free", "sync_study"), false);
  assert.equal(RAPlans.canUse("enarm", "sync_study"), true);
  assert.equal(RAPlans.canUse("enarm", "sync_clinical"), false);
  assert.equal(RAPlans.canUse("residente", "sync_clinical"), true);
  assert.equal(RAPlans.canUse("residente", "consultorio_lite"), false);
  assert.equal(RAPlans.canUse("consultorio", "consultorio_lite"), true);
  assert.equal(RAPlans.canUse("consultorio", "clinica_cfdi_arco"), true);

  assert.equal(RAPlans.formatPrice("free", "month"), "$0 MXN");
  assert.equal(RAPlans.formatPrice("enarm", "month"), "$199 MXN/mes");
  assert.equal(RAPlans.formatPrice("enarm", "year"), "$1,790 MXN/año");
  assert.equal(RAPlans.formatPrice("residente", "month"), "$299 MXN/mes");
  assert.equal(RAPlans.formatPrice("residente", "year"), "$2,690 MXN/año");
  assert.equal(RAPlans.formatPrice("consultorio", "month"), "$499 MXN/mes");
  assert.equal(RAPlans.formatPrice("consultorio", "year"), "$4,490 MXN/año");
  assert.equal(RAPlans.formatPrice("enarm", "season"), "$899 MXN (6 meses · pago único)");
  assert.equal(RAPlans.formatPrice("free", "season"), "$0 MXN");

  assert.ok(RAPlans.getRecommendedAppIds("enarm").includes("enarm"));
  assert.ok(RAPlans.getRecommendedAppIds("consultorio").includes("receta"));
  assert.equal(RAPlans.getAppSyncTier("study"), "enarm");
  assert.equal(RAPlans.getAppSyncTier("mir"), "enarm");
  assert.equal(RAPlans.getAppSyncTier("receta"), "consultorio");
  assert.equal(RAPlans.getAppSyncTier("tyo"), "residente");
});

test("4. alineacion exacta con residentassist-cloud/src/billing.js (si existe en disco)", async () => {
  if (!fs.existsSync(CLOUD_BILLING)) return;
  const mod = await import(pathToFileURL(CLOUD_BILLING).href);
  const { RAPlans } = loadPlans();
  const localPlans = RAPlans.listPlans();
  assert.equal(localPlans.length, mod.PLANS.length);
  for (let i = 0; i < mod.PLANS.length; i++) {
    const bp = mod.PLANS[i];
    const lp = localPlans.find((x) => x.id === bp.id);
    assert.ok(lp, "falta plan " + bp.id);
    assert.equal(lp.name, bp.name);
    assert.equal(lp.monthlyMxn, bp.monthlyMxn);
    assert.equal(lp.annualMxn, bp.annualMxn);
    if (bp.seasonMxn) assert.equal(lp.seasonMxn, bp.seasonMxn);
    assert.deepEqual(JSON.parse(JSON.stringify(lp.entitlements)), bp.entitlements);
  }
});
