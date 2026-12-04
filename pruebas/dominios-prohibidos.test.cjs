// Ningún archivo publicado de las apps enlaza a dominios prohibidos.
// cenetec-difusion.com dejó de ser del CENETEC (en 2026 sirve un sitio de casinos; auditoría del 4 dic 2026).
// Correr: node --test pruebas/dominios-prohibidos.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const PROHIBIDOS = [/cenetec-difusion\.com/i];
const EXT = new Set([".html", ".js", ".json", ".webmanifest", ".svg"]);

function walk(dir, out) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out);
    else if (EXT.has(path.extname(e.name).toLowerCase())) out.push(p);
  }
  return out;
}

test("apps, núcleo y Hub sin dominios prohibidos", () => {
  const files = walk(path.join(ROOT, "apps"), walk(path.join(ROOT, "core"), []));
  for (const f of ["index.html", "sw.js", "404.html", "manifest.json"]) {
    if (fs.existsSync(path.join(ROOT, f))) files.push(path.join(ROOT, f));
  }
  assert.ok(files.length > 20, "se revisaron pocos archivos: " + files.length);
  const malos = [];
  for (const f of files) {
    const s = fs.readFileSync(f, "utf8");
    for (const re of PROHIBIDOS) if (re.test(s)) malos.push(path.relative(ROOT, f) + " → " + re);
  }
  assert.deepStrictEqual(malos, []);
});
