/* Ayudante de pruebas del nucleo: saca las funciones VIEJAS de las apps tal como estaban en el commit 4f497a8
   (git show 4f497a8:apps/<id>/index.html), balanceando llaves, y las carga en un contexto vm aislado. */
"use strict";
const { execFileSync } = require("child_process");
const path = require("path");
const vm = require("vm");

const ROOT = path.resolve(__dirname, "..");
const COMMIT = "4f497a8";
const cache = {};

function src(id) {
  if (!cache[id]) {
    cache[id] = execFileSync("git", ["show", COMMIT + ":apps/" + id + "/index.html"], { cwd: ROOT, maxBuffer: 64 * 1024 * 1024 }).toString("utf8").replace(/\r/g, "");
  }
  return cache[id];
}

/* Del primer "{" a su "}" par, saltando cadenas y comentarios. Devuelve el indice del "}". */
function matchBrace(s, open) {
  let depth = 0, i = open, q = null;
  for (; i < s.length; i++) {
    const c = s[i], n = s[i + 1];
    if (q) {
      if (c === "\\") { i++; continue; }
      if (c === q) q = null;
      continue;
    }
    if (c === "/" && n === "/" && s[i - 1] !== ":" && s[i - 1] !== "\\") { while (i < s.length && s[i] !== "\n") i++; continue; }
    if (c === "/" && n === "*") { i = s.indexOf("*/", i + 2) + 1; continue; }
    if (c === '"' || c === "'" || c === "`") { q = c; continue; }
    if (c === "{") depth++;
    else if (c === "}") { depth--; if (depth === 0) return i; }
  }
  throw new Error("llaves sin balancear");
}

/* function NOMBRE(...) {...} (o async function). opts.method: metodo de objeto "NOMBRE(args) {...}" -> function NOMBRE(args) {...} */
function extractFn(s, name, opts) {
  opts = opts || {};
  let m;
  if (opts.method) {
    m = new RegExp("\\n(\\s+)" + name + "\\(([^)]*)\\)\\s*\\{").exec(s);
    if (!m) throw new Error("metodo no encontrado: " + name);
    const open = m.index + m[0].length - 1;
    const end = matchBrace(s, open);
    return "function " + name + "(" + m[2] + ") " + s.slice(open, end + 1);
  }
  m = new RegExp("(async\\s+)?function\\s+" + name + "\\s*\\(").exec(s);
  if (!m) throw new Error("funcion no encontrada: " + name);
  const open = s.indexOf("{", s.indexOf(")", m.index));
  const end = matchBrace(s, open);
  return s.slice(m.index, end + 1);
}

function grab(s, re) {
  const m = re.exec(s);
  if (!m) throw new Error("no encontrado: " + re);
  return m[0].replace(/^\s+/, "");
}

/* Bloque "const X = ... ;" que cierra en la primera linea que termina con ");" o "];" a partir del inicio. */
function extractConstBlock(s, startRe, endRe) {
  const m = startRe.exec(s);
  if (!m) throw new Error("bloque no encontrado: " + startRe);
  const rest = s.slice(m.index);
  const e = endRe.exec(rest);
  return rest.slice(0, e.index + e[0].length).replace(/^\s+/, "");
}

function makeSandbox(extra) {
  const store = {};
  const sb = {
    crypto: globalThis.crypto, TextEncoder, TextDecoder, btoa, atob, Promise, console, JSON, Math, Date, Object, Array, Number, String, RegExp, Error, Uint8Array,
    location: { pathname: "/" },
    localStorage: {
      getItem: (k) => (Object.prototype.hasOwnProperty.call(store, k) ? store[k] : null),
      setItem: (k, v) => { store[k] = String(v); },
      removeItem: (k) => { delete store[k]; }
    },
    __store: store
  };
  return Object.assign(sb, extra || {});
}

/* Carga codigo (preludio + funciones viejas) en un contexto; devuelve el contexto (las "function" quedan como propiedades). */
function load(code, extra) {
  const ctx = vm.createContext(makeSandbox(extra));
  vm.runInContext(code, ctx, { filename: "viejo.js" });
  return ctx;
}

module.exports = { ROOT, COMMIT, src, extractFn, extractConstBlock, grab, load, matchBrace };
