// Pruebas editoriales y de integridad de revisión clínica para ENARM v1.11 y Study Fase 1-B.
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

test("ENARM v1.11: esquema válido, 94 casos / 280 reactivos (32 inglés), 66 perlas, F/M/D 84/140/56 y sin sesgo A/B/C/D", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  assert.deepStrictEqual(S.validarIndice(ix), []);

  const bancosCasos = [];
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
      nPerlas += j.perlas.length;
    }
  }

  assert.deepStrictEqual(S.validarConjunto(bancosCasos), []);
  assert.strictEqual(nCasos, 94);
  assert.strictEqual(nReactivos, 280);
  assert.strictEqual(nIngles, 32);
  assert.strictEqual(nPerlas, 66);

  const dif = S.distribucionDificultad(bancosCasos);
  assert.strictEqual(dif.facil, 84);
  assert.strictEqual(dif.media, 140);
  assert.strictEqual(dif.dificil, 56);

  const sesgo = S.sesgoCorrectas(bancosCasos);
  assert.strictEqual(sesgo.sesgo, false);
  assert.deepStrictEqual(sesgo.conteo, [70, 70, 70, 70]);
});

test("ENARM v1.11: calidad editorial (sin muletillas de IA, marcadores rotos, dominios prohibidos ni PII fuerte)", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  const checks = [
    { nombre: "muletilla IA", re: /\b(es importante destacar|cabe mencionar|en resumen|en conclusi[oó]n|vale la pena señalar)\b/i },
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

test("Hojas de revisión clínica Fase 1-B presentes y sincronizadas (ENARM + Study TyO y 4 troncales)", () => {
  const ix = loadJson(path.join(DATA_DIR, "manifest-index.json"));
  const enarmRevDir = path.join(ROOT, "docs", "revision-enarm");
  const enarmLeemePath = path.join(enarmRevDir, "LEEME.md");
  assert.ok(fs.existsSync(enarmLeemePath), "falta docs/revision-enarm/LEEME.md");

  const enarmLeeme = fs.readFileSync(enarmLeemePath, "utf8");
  assert.match(enarmLeeme, /\b94\b/, "LEEME.md debe reportar 94 casos");
  assert.match(enarmLeeme, /\b280\b/, "LEEME.md debe reportar 280 reactivos");

  for (const b of ix.bancos) {
    const slug = b.archivo.replace(/\.json$/, "");
    const mdPath = path.join(enarmRevDir, `${slug}.md`);
    assert.ok(fs.existsSync(mdPath), `falta docs/revision-enarm/${slug}.md`);
    assert.match(enarmLeeme, new RegExp(`${slug}\\.md`), `LEEME.md debe enlazar ${slug}.md`);
  }

  for (const mod of ["tyo", "mi", "cx", "gyo", "pedi"]) {
    const modLeeme = path.join(ROOT, "docs", `revision-study-${mod}`, "LEEME.md");
    assert.ok(fs.existsSync(modLeeme), `falta docs/revision-study-${mod}/LEEME.md`);
  }
});
