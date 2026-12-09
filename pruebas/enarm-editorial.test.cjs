// Pruebas editoriales y de integridad de revisión clínica para ENARM v1.12 y Study Fase 1-B.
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

test("ENARM v1.12: esquema válido, 547 casos / 1,708 reactivos (118 inglés), 1,146 perlas, F/M/D 506/903/299 y sin sesgo A/B/C/D", () => {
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
  assert.strictEqual(nCasos, 547);
  assert.strictEqual(nReactivos, 1708);
  assert.strictEqual(nIngles, 118);
  assert.strictEqual(nPerlas, 1146);

  const dif = S.distribucionDificultad(bancosCasos);
  assert.strictEqual(dif.facil, 506);
  assert.strictEqual(dif.media, 903);
  assert.strictEqual(dif.dificil, 299);

  const sesgo = S.sesgoCorrectas(bancosCasos);
  assert.strictEqual(sesgo.sesgo, false);
  assert.deepStrictEqual(sesgo.conteo, [441, 459, 424, 384]);
});

test("ENARM v1.12: calidad editorial (sin muletillas de IA, Markdown **, marcadores rotos, dominios prohibidos ni PII fuerte)", () => {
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
  assert.match(enarmLeeme, /\b547\b/, "LEEME.md debe reportar 547 casos");
  assert.match(enarmLeeme, /\b1708\b/, "LEEME.md debe reportar 1708 reactivos");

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
