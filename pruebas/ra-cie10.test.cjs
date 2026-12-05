// Pruebas unitarias e integridad de core/ra-cie10-1.0.js (ES5 puro, sin red, 22 capítulos OMS).
// Correr: node --test pruebas/ra-cie10.test.cjs
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const FILE = path.resolve(__dirname, "..", "core", "ra-cie10-1.0.js");
const SRC = fs.readFileSync(FILE, "utf8");

function stripCommentsAndStrings(src) {
  let out = "";
  let i = 0;
  const n = src.length;
  while (i < n) {
    const ch = src[i];
    if (ch === "/" && src[i + 1] === "/") {
      while (i < n && src[i] !== "\n") i++;
      continue;
    }
    if (ch === "/" && src[i + 1] === "*") {
      i += 2;
      while (i < n && !(src[i] === "*" && src[i + 1] === "/")) i++;
      i += 2;
      continue;
    }
    if (ch === '"' || ch === "'") {
      const q = ch;
      out += " ";
      i++;
      while (i < n && src[i] !== q) {
        if (src[i] === "\\") i += 2;
        else i++;
      }
      i++;
      continue;
    }
    out += ch;
    i++;
  }
  return out;
}

test("1. sintaxis ES5 pura, IIFE estricta y sin URLs ni dominios externos", () => {
  new vm.Script(SRC);
  const code = stripCommentsAndStrings(SRC);
  assert.ok(/function/.test(code) && code.length > 2000, "el limpiador no debe vaciar el código");
  const banned = [
    [/=>/, "flecha =>"],
    [/\blet\b/, "let"],
    [/\bconst\b/, "const"],
    [/\bclass\b/, "class"],
    [/`/, "plantilla `"],
    [/\basync\b/, "async"],
    [/\bawait\b/, "await"],
    [/\.\.\./, "spread/rest ..."],
    [/\b(?:var|for)\s*\(?\s*[\[{]/, "desestructuración"],
    [/\bfor\s*\([^;)]*\bof\b/, "for..of"],
    [/\bObject\.(?:assign|entries|values)\b/, "Object.assign/entries/values"],
    [/\.(?:includes|startsWith|endsWith|padStart|padEnd|repeat|find|findIndex)\s*\(/, "método ES6+"],
    [/\bArray\.from\b/, "Array.from"],
    [/\?\./, "encadenado opcional"],
    [/\?\?/, "??"],
    [/\bnew\s+(?:Map|Set|WeakMap|Symbol)\b/, "Map/Set"]
  ];
  banned.forEach(([re, name]) => assert.ok(!re.test(code), "sintaxis no ES5: " + name));
  assert.ok(/^\(function \(root\) \{\s*"use strict";/m.test(SRC), "IIFE estricta");
  assert.ok(!/https?:\/\//i.test(SRC), "sin URLs externas en el catálogo offline");
  assert.ok(!/fetch\(|XMLHttpRequest|WebSocket/.test(code), "sin llamadas de red");
});

test("2. cargar ra-cie10-1.0.js en contexto aislado no toca localStorage ni document", () => {
  const touched = [];
  const win = {};
  const ctx = vm.createContext({
    window: win,
    globalThis: win,
    localStorage: new Proxy({}, { get() { touched.push("localStorage"); }, set() { touched.push("localStorage"); return true; } }),
    sessionStorage: new Proxy({}, { get() { touched.push("sessionStorage"); }, set() { touched.push("sessionStorage"); return true; } }),
    document: new Proxy({}, { get() { touched.push("document"); } })
  });
  ctx.window = ctx;
  ctx.globalThis = ctx;
  vm.runInContext(SRC, ctx);
  assert.deepStrictEqual(touched, []);
  assert.equal(ctx.RACIE10.version, "1.0.0");
  const mod = require(FILE);
  assert.equal(mod.version, "1.0.0");
});

const CIE = require(FILE);

test("3. integridad del catálogo: >= 13,000 códigos, 22 capítulos, formato válido y sin corruptos", () => {
  const total = CIE.count();
  assert.ok(total >= 13000, "se esperaban >= 13000 códigos, hay " + total);
  assert.equal(CIE.chapters.length, 22, "deben existir exactamente 22 capítulos OMS");
  const seen = new Set();
  const lines = SRC.match(/var RAW = "([\s\S]*?)";/)[1].split("\\n");
  assert.equal(lines.length, total);
  for (const row of lines) {
    const parts = row.split("\\t");
    assert.equal(parts.length, 2, "fila malformada: " + row);
    const [code, desc] = parts;
    assert.match(code, /^[A-Z]\d{2}(?:\.[0-9A-Z])?$/, "código inválido: " + code);
    assert.ok(!seen.has(code), "código duplicado: " + code);
    seen.add(code);
    assert.ok(desc.length >= 2 && !desc.includes("\uFFFD"), "descripción corrupta en " + code);
  }
});

test("4. consultas exactas, sin punto, acentos, abreviaturas, multi-palabra y filtro por capítulo", () => {
  const e119 = CIE.get("e119");
  assert.ok(e119 && e119.c === "E11.9" && e119.chapter && e119.chapter.id === "IV");

  assert.equal(CIE.search("HTA", { limit: 3 })[0].c, "I10");
  assert.ok(CIE.search("DM2", { limit: 5 }).some((x) => x.c === "E11.9"));
  assert.ok(CIE.search("diabetes tipo 2", { limit: 5 }).some((x) => x.c === "E11.9"));
  assert.equal(CIE.search("IVU", { limit: 3 })[0].c, "N39.0");
  assert.equal(CIE.search("EPOC", { limit: 3 })[0].c, "J44.9");
  assert.ok(CIE.search("faringoamigdalitis", { limit: 5 }).some((x) => /^J03/.test(x.c)));
  assert.ok(CIE.search("apendicitis", { limit: 5 }).some((x) => x.c === "K35.8"));
  assert.equal(CIE.search("COVID", { limit: 3 })[0].c, "U07.1");
  assert.equal(CIE.search("E119", { limit: 3 })[0].c, "E11.9");

  const fx = CIE.search("fx femur", { limit: 8 });
  assert.ok(fx.length > 0 && fx.some((x) => /^S72/.test(x.c) && /f[eé]mur/i.test(x.d)));

  assert.ok(CIE.search("hipertension", { limit: 5 }).some((x) => x.c === "I10"));
  assert.ok(CIE.search("neumonia", { limit: 5 }).some((x) => /^J18/.test(x.c)));
  assert.ok(CIE.search("migrana", { limit: 5 }).some((x) => /^G43/.test(x.c)));

  const chapX = CIE.search("neumonia", { limit: 10, chapter: "X" });
  assert.ok(chapX.length > 0 && chapX.every((x) => x.chapter && x.chapter.id === "X"));

  const onlyChapXXII = CIE.search("", { limit: 5, chapter: "XXII" });
  assert.ok(onlyChapXXII.length > 0 && onlyChapXXII.every((x) => x.chapter && x.chapter.id === "XXII"));
});

test("5. respaldo de normText sin String.prototype.normalize sigue plegando acentos", () => {
  const orig = String.prototype.normalize;
  try {
    String.prototype.normalize = undefined;
    const ctx = vm.createContext({ window: {}, globalThis: {} });
    vm.runInContext(SRC, ctx);
    const hits = ctx.window.RACIE10.search("neumonía", { limit: 5 });
    assert.ok(hits.some((x) => /^J18/.test(x.c)));
    const h2 = ctx.window.RACIE10.search("migraña", { limit: 5 });
    assert.ok(h2.some((x) => /^G43/.test(x.c)));
  } finally {
    String.prototype.normalize = orig;
  }
});
