// Código de terceros incluido en el repo: todo declarado en herramientas/dependencias.json, copias idénticas y con licencia.
// Correr: node --test pruebas/dependencias.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");

const ROOT = path.resolve(__dirname, "..");
const INV = JSON.parse(fs.readFileSync(path.join(ROOT, "herramientas", "dependencias.json"), "utf8"));
const tracked = execFileSync("git", ["ls-files", "-z"], { cwd: ROOT, maxBuffer: 64 * 1024 * 1024 })
  .toString("utf8").split("\0").filter(Boolean);

test("cada librería declarada existe, coincide con su sha256 y declara su versión", () => {
  for (const lib of INV.librerias) {
    assert.ok(lib.archivos.length > 0, `${lib.nombre} sin archivos`);
    for (const rel of lib.archivos) {
      const buf = fs.readFileSync(path.join(ROOT, rel));
      // Se compara el archivo tal como se publica (LF); en Windows la copia de trabajo puede traer CRLF.
      const publicado = Buffer.from(buf.toString("latin1").replace(/\r\n/g, "\n"), "latin1");
      const sha = crypto.createHash("sha256").update(publicado).digest("hex");
      assert.equal(sha, lib.sha256, `${rel} no es la copia declarada de ${lib.nombre} ${lib.version}`);
      assert.ok(buf.toString("utf8").includes(`version="${lib.version}"`), `${rel} no declara la versión ${lib.version}`);
    }
  }
});

test("no hay código de terceros sin declarar (*.min.js, vendor/, third_party/, node_modules/)", () => {
  const declarados = new Set(INV.librerias.flatMap((l) => l.archivos));
  const sospechosos = tracked.filter((f) => /\.min\.js$/.test(f) || /(^|\/)(vendor|third_party|node_modules)\//.test(f));
  const sinDeclarar = sospechosos.filter((f) => !declarados.has(f));
  assert.deepEqual(sinDeclarar, [], "Declara estas librerías en herramientas/dependencias.json");
});

test("cada fuente tipográfica está declarada y trae su archivo de licencia", () => {
  const declaradas = new Set((INV.fuentes || []).flatMap((f) => f.archivos));
  const fuentes = tracked.filter((f) => /\.(woff2?|ttf|otf)$/i.test(f));
  assert.deepEqual(fuentes.filter((f) => !declaradas.has(f)), [], "Declara estas fuentes en herramientas/dependencias.json");
  for (const f of INV.fuentes || []) {
    assert.ok(fs.existsSync(path.join(ROOT, f.licenciaArchivo)), `falta la licencia ${f.licenciaArchivo}`);
  }
});
