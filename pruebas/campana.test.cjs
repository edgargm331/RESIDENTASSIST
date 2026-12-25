/* Páginas de la campaña 2027: /las5/ (y sus áreas), /sin-senal/ y /r1/.  node --test pruebas/campana.test.cjs */
"use strict";
const test = require("node:test"), assert = require("node:assert/strict"), fs = require("fs"), path = require("path");
const RAIZ = path.join(__dirname, ".."), lee = (f) => fs.readFileSync(path.join(RAIZ, f), "utf8"), hay = (f) => fs.existsSync(path.join(RAIZ, f));
const AREAS = { "las5/": "", "las5/pediatria/": "pedi", "las5/cirugia/": "cx", "las5/gine/": "gyo", "las5/ingles/": "en" }, PAGINAS = [...Object.keys(AREAS), "sin-senal/", "r1/"];
const texto = (h) => h.replace(/<(script|style)[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, " ").replace(/&shy;/g, "").replace(/\s+/g, " ");
function medida(f) { const b = fs.readFileSync(path.join(RAIZ, f)); if (b[0] === 0x89) return [b.readUInt32BE(16), b.readUInt32BE(20)]; for (let i = 2; i < b.length; ) { const m = b[i + 1], n = b.readUInt16BE(i + 2); if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; i += 2 + n; } }

test("cada dirección tiene su vista previa para WhatsApp: título, texto e imagen de 1200 × 630 que pesa menos de 300 KB", () => {
  for (const p of PAGINAS) {
    const h = lee(p + "index.html"); assert.match(h, /<html lang="es-MX">/, p); assert.match(h, /<meta property="og:title" content="[^"]{12,70}"/, p); assert.match(h, /<meta property="og:description" content="[^"]{40,170}"/, p); assert.match(h, new RegExp('og:url" content="https://residentassist.app/' + p + '"'), p);
    const img = /og:image" content="https:\/\/residentassist\.app\/([^"]+)"/.exec(h)[1]; assert.ok(hay(img), img); assert.deepEqual(medida(img), [1200, 630], img); assert.ok(fs.statSync(path.join(RAIZ, img)).size < 300 * 1024, img);
  }
});

test("seguridad: la misma política cerrada que las demás páginas y nada de otros sitios", () => {
  for (const p of PAGINAS) { const h = lee(p + "index.html"); assert.match(h, /Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'/, p); assert.match(h, /object-src 'none'/, p); assert.doesNotMatch(h, /\b(alert|confirm|prompt)\(["'`]/, p); for (const m of h.matchAll(/(?:src|href)="(https?:[^"]+)"/g)) assert.match(m[1], /^https:\/\/(residentassist\.app|wa\.me)\//, p + " " + m[1]); }
  assert.doesNotMatch(lee("core/ra-campana-1.0.css"), /https?:/);
});

test("ningún archivo roto: todo lo que piden las páginas y sus sw.js existe", () => {
  for (const p of PAGINAS) for (const m of lee(p + "index.html").matchAll(/(?:src|href)="([^"#?:]+)(?:[?#][^"]*)?"/g)) { const f = path.posix.join(p, m[1]); assert.ok(hay(f.endsWith("/") ? f + "index.html" : f) || f === "./" || f === ".", p + " → " + m[1]); }
  const sw = lee("sin-senal/sw.js"), lista = [...(/const EXTRA = \[([^\]]+)\]/.exec(sw)[1]).matchAll(/"([^"]+)"/g)].map((m) => m[1]); assert.ok(lista.length > 15); for (const f of lista) assert.ok(hay(path.posix.join("sin-senal", f)), f);
  assert.match(sw, /const CACHE_NAME = "sin-senal-v[\d.]+"/); assert.match(sw, /startsWith\("sin-senal-"\)/, "solo limpia lo suyo");
  const m = JSON.parse(lee("sin-senal/manifest.json")); assert.equal(m.start_url, "/sin-senal/"); assert.equal(m.scope, "/", "para que las apps abran sin salir del ícono"); for (const i of m.icons) assert.ok(hay(path.posix.join("sin-senal", i.src)), i.src);
});

test("las direcciones cortas llevan a un área que sí existe en Las 5 de hoy, con y sin JavaScript", () => {
  const d = lee("diagnostico/index.html"), validas = /\^\(([a-z|]+)\)\$/.exec(d)[1].split("|");
  for (const [p, a] of Object.entries(AREAS)) { const h = lee(p + "index.html"), n = "../".repeat(p.split("/").length - 1), dest = n + "diagnostico/" + (a ? "?area=" + a : ""); if (a) assert.ok(validas.includes(a), a); assert.ok(h.includes('http-equiv="refresh" content="1; url=' + dest + '"'), p); assert.ok(h.includes('id="ir" href="' + dest + '"'), p); assert.match(h, /location\.replace/); assert.match(h, /noindex, follow/); assert.match(h, /canonical" href="https:\/\/residentassist\.app\/diagnostico\/"/); }
});

test("solo se ofrecen apps que existen, y quince especialidades para R1", () => {
  const s = lee("sin-senal/index.html"), ids = [...s.matchAll(/type="checkbox" value="([a-z]+)"/g)].map((m) => m[1]); assert.equal(new Set(ids).size, ids.length); assert.ok(ids.length >= 15); for (const i of ids) assert.ok(hay("apps/" + i + "/sw.js"), i);
  assert.equal((s.match(/type="checkbox" value="[a-z]+" checked/g) || []).length, 4); assert.match(s, /Preparar 4 apps/);
  assert.equal(new Set([...lee("r1/index.html").split("La noche, hora por hora")[0].matchAll(/href="\.\.\/apps\/([a-z]+)\/"/g)].map((m) => m[1])).size, 15);
});

test("lo que dicen: gratis, sin prometer de más ni hablar de anuncios o precios", () => {
  for (const p of PAGINAS) { const t = texto(lee(p + "index.html")); assert.doesNotMatch(t, /sin anuncios|sin publicidad|\$\s?\d|garantiz|aprobar[áa]s|oficial de la|avalad/i, p); assert.doesNotMatch(t, /\boffline\b|\bservice worker\b|\bPWA\b|\bcach[ée]\b/i, p + ": sin jerga"); }
  for (const p of ["sin-senal/", "r1/"]) assert.match(texto(lee(p + "index.html")), /herramienta de apoyo\. No sustituye tu criterio/);
});

test("Las 5 de hoy no enseña notas internas: ni filas de decisiones, ni versiones, ni nombres de nuestras apps", () => {
  const bancos = [...lee("diagnostico/index.html").matchAll(/apps\/enarm\/data\/([a-z-]+\.json)"/g)].map((m) => m[1]); assert.equal(new Set(bancos).size, 5);
  const interna = /\bfilas? \d|DECISIONES-MEDICO|\b(MG|MI|Cx|GyO|Pedi|Psiq|Urg|Geri|ORL|Oftalmo|Radio|Derma|UCI|Anest|TyO|ENARM|Resident) Assist\b|\bPOR PRECISAR\b/;
  for (const f of bancos) for (const c of JSON.parse(lee("apps/enarm/data/" + f)).casos_seriados) for (const x of [c.vineta, c.gpc_ref, c.nom_ref, ...c.reactivos.flatMap((r) => [r.pregunta, ...r.opciones, r.explicacion, ...(r.descarte_distractores || [])])]) assert.doesNotMatch(x || "", interna, c.id);
});
