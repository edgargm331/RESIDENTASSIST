// Pruebas unitarias de core/ra-study-link-1.0.js (conector «Estudiar este tema» -> Resident Study).
// Correr: node --test pruebas/ra-study-link.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const SL_PATH = path.resolve(__dirname, "..", "core", "ra-study-link-1.0.js");
const CONTENT_DIR = path.resolve(__dirname, "..", "apps", "study", "contenido");
const slSrc = fs.readFileSync(SL_PATH, "utf8");

function makeStorage() {
  const m = new Map();
  let writes = 0;
  let reads = 0;
  return {
    getItem(k) { reads++; return m.has(k) ? m.get(k) : null; },
    setItem(k, v) { writes++; m.set(k, String(v)); },
    removeItem(k) { m.delete(k); },
    _writes() { return writes; },
    _reads() { return reads; }
  };
}

function loadIsolated() {
  const ls = makeStorage();
  const win = { localStorage: ls };
  const ctx = vm.createContext({ window: win, localStorage: ls, RegExp, Object, Array, String, Number, Boolean, Math });
  vm.runInContext(slSrc, ctx);
  return { RAStudyLink: win.RAStudyLink, ls };
}

test("1. ES5 puro, sin red/URLs externas, sin diálogos nativos ni HTML inseguro", () => {
  const sinStrings = slSrc
    .replace(/\/\*[\s\S]*?\*\//g, "")
    .replace(/^\s*\/\/.*$/gm, "")
    .replace(/(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')/g, '""');
  assert.ok(!/=>|\b(let|const|class)\s|`|\basync\b|\bawait\b|\.\.\.[a-zA-Z_$]/.test(sinStrings), "debe ser ES5 estricto");
  assert.ok(!/\bfetch\b|XMLHttpRequest|https?:\/\/|alert\s*\(|confirm\s*\(|prompt\s*\(|innerHTML/.test(sinStrings), "sin red, diálogos nativos ni innerHTML");
});

test("2. carga aislada expone version 1.0.0 sin leer ni escribir localStorage", () => {
  const { RAStudyLink, ls } = loadIsolated();
  assert.ok(RAStudyLink && RAStudyLink.version === "1.0.0");
  assert.strictEqual(ls._writes(), 0);
  assert.strictEqual(ls._reads(), 0);
});

test("3. integridad 100 %: los 15 módulos y 120 slugs coinciden con apps/study/contenido/", () => {
  const { RAStudyLink } = loadIsolated();
  const mods = JSON.parse(fs.readFileSync(path.join(CONTENT_DIR, "modulos.json"), "utf8")).modulos;
  const catMods = Object.keys(RAStudyLink.CATALOG);
  assert.strictEqual(catMods.length, mods.length);
  let total = 0;
  for (const m of mods) {
    const tm = JSON.parse(fs.readFileSync(path.join(CONTENT_DIR, m.id, "temario.json"), "utf8"));
    const diskSlugs = tm.unidades.flatMap((u) => u.temas);
    const catTopics = RAStudyLink.getTopics(m.id);
    assert.strictEqual(catTopics.length, diskSlugs.length, "conteo distinto en " + m.id);
    for (let i = 0; i < diskSlugs.length; i++) {
      assert.strictEqual(catTopics[i].slug, diskSlugs[i], "slug distinto en " + m.id);
      assert.ok(fs.existsSync(path.join(CONTENT_DIR, m.id, catTopics[i].slug + ".json")));
      const href = RAStudyLink.buildHref(m.id, catTopics[i].slug);
      assert.strictEqual(href, "../study/#mod=" + m.id + "&tema=" + catTopics[i].slug);
      total++;
    }
  }
  assert.strictEqual(total, 120);
});

test("4. buildHref rechaza XSS/__proto__/módulo cruzado, matchContext acierta y selfTest 8/8", () => {
  const { RAStudyLink } = loadIsolated();
  assert.strictEqual(RAStudyLink.buildHref("constructor", "fractura-cadera"), "");
  assert.strictEqual(RAStudyLink.buildHref("tyo", "__proto__"), "../study/#mod=tyo");
  assert.strictEqual(RAStudyLink.buildHref("tyo", "cetoacidosis-diabetica"), "../study/#mod=tyo");
  assert.strictEqual(RAStudyLink.matchContext("tyo", "Síndrome compartimental de pierna").slug, "sindrome-compartimental");
  assert.strictEqual(RAStudyLink.matchContext("mi", "Cetoacidosis diabética").slug, "cetoacidosis-diabetica");
  assert.strictEqual(RAStudyLink.matchContext("mg", "Control hipertensión arterial").slug, "hipertension-arterial-primer-contacto");
  assert.strictEqual(RAStudyLink.matchContext("cx", "Apendicitis aguda Alvarado").slug, "apendicitis-aguda");
  const st = RAStudyLink.selfTest();
  assert.strictEqual(st.length, 8);
  assert.ok(st.every((x) => x.pass === true), JSON.stringify(st));
});
