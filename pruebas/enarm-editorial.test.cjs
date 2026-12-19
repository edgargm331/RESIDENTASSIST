// Pruebas editoriales y de integridad de revisión clínica para ENARM v1.21 y Study Fase 1-B.
// Correr: node --test pruebas/enarm-editorial.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const ENARM_DIR = path.join(ROOT, "apps", "enarm");
const DATA_DIR = path.join(ENARM_DIR, "data");
const S = require(path.join(ENARM_DIR, "enarm-schema-1.1.js"));

function loadJson(filePath) {
  return JSON.parse(fs.readFileSync(filePath, "utf8"));
}

function collectStrings(node, trail, out) {
  if (typeof node === "string") {
    out.push({ path: trail, text: node });
    return;
  }
  if (Array.isArray(node)) {
    node.forEach((item, idx) => collectStrings(item, `${trail}[${idx}]`, out));
    return;
  }
  if (node && typeof node === "object") {
    for (const [key, val] of Object.entries(node)) {
      collectStrings(val, trail ? `${trail}.${key}` : key, out);
    }
  }
}

test("ENARM v1.21: esquema válido, 779 casos / 2,204 reactivos (222 inglés), 1,146 perlas, F/M/D 605/1254/345 y sin sesgo A/B/C/D", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  assert.deepStrictEqual(S.validarIndice(ix), []);

  const bancosCasos = [];
  const bancosPerlas = [];
  let nCasos = 0;
  let nReactivos = 0;
  let nIngles = 0;
  let nPerlas = 0;

  for (const b of ix.bancos) {
    const j = loadJson(path.join(DATA_DIR, b.archivo));
    const errs = b.tipo === "perlas" ? S.validarPerlas(j) : S.validarBanco(j);
    assert.deepStrictEqual(errs, [], `${b.archivo} debe validar sin errores`);
    if (b.tipo === "casos") {
      bancosCasos.push(j);
      for (const c of j.casos_seriados) {
        nCasos++;
        nReactivos += c.reactivos.length;
        if (c.idioma === "en") nIngles += c.reactivos.length;
      }
    } else {
      bancosPerlas.push(j);
      nPerlas += j.perlas.length;
    }
  }

  assert.deepStrictEqual(S.validarConjunto(bancosCasos), []);
  assert.deepStrictEqual(S.validarConjuntoPerlas(bancosPerlas), []);
  assert.strictEqual(nCasos, 779);
  assert.strictEqual(nReactivos, 2204);
  assert.strictEqual(nIngles, 222);
  assert.strictEqual(nPerlas, 1146);

  const dif = S.distribucionDificultad(bancosCasos);
  assert.strictEqual(dif.facil, 605);
  assert.strictEqual(dif.media, 1254);
  assert.strictEqual(dif.dificil, 345);

  const sesgo = S.sesgoCorrectas(bancosCasos);
  assert.strictEqual(sesgo.sesgo, false);
  assert.deepStrictEqual(sesgo.conteo, [565, 583, 548, 508]);
});

test("Volumen 6 aporta casos originales en las cuatro troncales con fuentes y claves equilibradas", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  const bancos = ix.bancos.filter(b => b.tipo === "casos").map(b => loadJson(path.join(DATA_DIR, b.archivo)));
  const v6 = bancos.find(b => b.modulo === "volseis");
  const anteriores = bancos.filter(b => b !== v6).flatMap(b => b.casos_seriados);
  const normalizar = s => s.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  const vinetas = new Set(anteriores.map(c => normalizar(c.vineta)));
  const preguntas = new Set();
  for (const t of ["mi", "pedi", "gyo", "cx"]) {
    const casos = v6.casos_seriados.filter(c => c.troncal === t);
    assert.strictEqual(casos.length, 8);
    assert.strictEqual(casos.filter(c => c.idioma === "en").length, 2);
  }
  assert.deepStrictEqual(S.sesgoCorrectas([v6]).conteo, [24, 24, 24, 24]);
  for (const c of v6.casos_seriados) {
    const vineta = normalizar(c.vineta);
    assert.ok(!vinetas.has(vineta), c.id);
    vinetas.add(vineta);
    assert.ok(c.fuentes.length && c.fuentes.every(url => new URL(url).protocol === "https:"), c.id);
    assert.strictEqual(c.reactivos.length, 3);
    for (const r of c.reactivos) {
      const pregunta = normalizar(r.pregunta);
      assert.ok(!preguntas.has(pregunta), r.id);
      preguntas.add(pregunta);
      assert.strictEqual(new Set(r.descarte_distractores).size, 3, r.id);
    }
  }
});

test("Volúmenes 7–10 con 200 viñetas distintas, adaptaciones trazables y 400 reactivos", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  const nuevos = ["vol7-enarm.json", "vol8-enarm.json", "vol9-enarm.json", "vol10-enarm.json"];
  const normalizar = s => s.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  const previos = ix.bancos.filter(b => b.tipo === "casos" && !nuevos.includes(b.archivo));
  const vinetas = new Set(previos.flatMap(b => loadJson(path.join(DATA_DIR, b.archivo)).casos_seriados.map(c => normalizar(c.vineta))));
  const preguntas = new Set(), origenes = new Set();
  for (const [i, archivo] of nuevos.entries()) {
    const banco = loadJson(path.join(DATA_DIR, archivo));
    assert.ok(ix.bancos.some(b => b.tipo === "casos" && b.archivo === archivo && b.modulo === banco.modulo));
    assert.strictEqual(banco.casos_seriados.length, 50);
    assert.strictEqual(banco.casos_seriados.filter(c => c.idioma === "en").length, 10);
    assert.deepStrictEqual(S.sesgoCorrectas([banco]).conteo, [25, 25, 25, 25]);
    for (const c of banco.casos_seriados) {
      assert.strictEqual(c.troncal, ["mi", "pedi", "gyo", "cx"][i]);
      const vineta = normalizar(c.vineta);
      assert.ok(!vinetas.has(vineta), c.id);
      vinetas.add(vineta);
      assert.ok(c.fuentes.length && c.fuentes.every(url => new URL(url).protocol === "https:"), c.id);
      if (c.idioma === "es") {
        const { ruta, pregunta } = c.origen;
        assert.match(ruta, /^apps\/study\/contenido\/[a-z]+\/[\w-]+\.json$/);
        assert.ok(loadJson(path.join(ROOT, ruta)).preguntas.some(p => p.id === pregunta), c.id);
        assert.ok(!origenes.has(ruta + "#" + pregunta), c.id);
        origenes.add(ruta + "#" + pregunta);
      }
      assert.strictEqual(c.reactivos.length, 2);
      for (const r of c.reactivos) {
        const pregunta = normalizar(r.pregunta);
        assert.ok(!preguntas.has(pregunta), r.id);
        preguntas.add(pregunta);
        assert.strictEqual(new Set(r.opciones.map(normalizar)).size, 4, r.id);
        assert.strictEqual(new Set(r.descarte_distractores).size, 3, r.id);
      }
    }
  }
  assert.strictEqual(origenes.size, 160);
  assert.strictEqual(preguntas.size, 400);
});

test("ENARM v1.21: calidad editorial (sin muletillas de IA, Markdown **, marcadores rotos, dominios prohibidos ni PII fuerte)", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  const checks = [
    { nombre: "muletilla IA", re: /\b(es importante destacar|cabe mencionar|en resumen|en conclusi[oó]n|vale la pena señalar)\b/i },
    { nombre: "negrita Markdown", re: /\*\*[^*]+\*\*/ },
    { nombre: "marcador roto", re: /\b(ERROR CLAVE|FIXME|TBD)\b/i },
    { nombre: "dominio prohibido", re: /cenetec-difusion\.com/i },
    { nombre: "CURP", re: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/ },
    { nombre: "RFC", re: /\b[A-ZÑ&]{3,4}\d{6}[A-Z0-9]{3}\b/ },
    { nombre: "correo", re: /[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/i },
    { nombre: "teléfono 10 dígitos", re: /\b\d{10}\b/ },
  ];

  const hallazgos = [];
  for (const b of ix.bancos) {
    const j = loadJson(path.join(DATA_DIR, b.archivo));
    const textos = [];
    collectStrings(j, b.archivo, textos);
    for (const item of textos) {
      for (const ck of checks) {
        if (ck.re.test(item.text)) {
          hallazgos.push(`${ck.nombre} en ${item.path}`);
        }
      }
    }
  }
  assert.deepStrictEqual(hallazgos, []);
});

test("Hojas de revisión clínica Fase 1-B presentes y sincronizadas (ENARM, USMLE, MIR y 15/15 Study)", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  const enarmRevDir = path.join(ROOT, "docs", "revision-enarm");
  const enarmLeemePath = path.join(enarmRevDir, "LEEME.md");
  assert.ok(fs.existsSync(enarmLeemePath), "falta docs/revision-enarm/LEEME.md");

  const enarmLeeme = fs.readFileSync(enarmLeemePath, "utf8");
  assert.match(enarmLeeme, /\b779\b/, "LEEME.md debe reportar 779 casos");
  assert.match(enarmLeeme, /\b2204\b/, "LEEME.md debe reportar 2204 reactivos");

  for (const b of ix.bancos) {
    const slug = b.archivo.replace(/\.json$/, "");
    const mdPath = path.join(enarmRevDir, `${slug}.md`);
    assert.ok(fs.existsSync(mdPath), `falta docs/revision-enarm/${slug}.md`);
    assert.match(enarmLeeme, new RegExp(`${slug}\\.md`), `LEEME.md debe enlazar ${slug}.md`);
  }

  for (const mod of ["tyo", "mi", "cx", "gyo", "pedi", "anest", "mg", "urg", "derma", "geri", "oftalmo", "orl", "psiq", "radio", "uci"]) {
    const modLeeme = path.join(ROOT, "docs", `revision-study-${mod}`, "LEEME.md");
    assert.ok(fs.existsSync(modLeeme), `falta docs/revision-study-${mod}/LEEME.md`);
  }

  for (const bankApp of ["usmle", "mir"]) {
    const bIx = loadJson(path.join(ROOT, "apps", bankApp, "data", "manifest-index.json"));
    const revDir = path.join(ROOT, "docs", `revision-${bankApp}`);
    const leemePath = path.join(revDir, "LEEME.md");
    assert.ok(fs.existsSync(leemePath), `falta docs/revision-${bankApp}/LEEME.md`);
    const leeme = fs.readFileSync(leemePath, "utf8");
    for (const b of bIx.bancos) {
      const slug = b.archivo.replace(/\.json$/, "");
      assert.ok(fs.existsSync(path.join(revDir, `${slug}.md`)), `falta docs/revision-${bankApp}/${slug}.md`);
      assert.match(leeme, new RegExp(`${slug}\\.md`), `${bankApp}/LEEME.md debe enlazar ${slug}.md`);
    }
  }
});
