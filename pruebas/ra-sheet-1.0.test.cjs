// Pruebas unitarias de core/ra-sheet-1.0.js (Bloque 2: ergonomía iPhone en hojas modales).
// Correr: node --test pruebas/ra-sheet-1.0.test.cjs
"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-sheet-1.0.js"), "utf8");
const RASheet = require(path.join(ROOT, "core", "ra-sheet-1.0.js"));

test("01. core/ra-sheet-1.0.js es ES5 estricto y cero localStorage", () => {
  assert.equal(RASheet.version, "1.0.0");
  assert.ok(!/\blocalStorage\b/.test(SRC), "no debe mencionar ni tocar localStorage");
  assert.ok(!/=>|\blet\b|\bconst\b|`/.test(SRC), "debe ser ES5 estricto (var y function)");
  const sb = { window: null, Math, Number, isFinite, Date, setTimeout, clearTimeout };
  sb.window = sb;
  Object.defineProperty(sb, "localStorage", {
    get() { throw new Error("no debe acceder a localStorage"); }
  });
  vm.runInContext(SRC, vm.createContext(sb), { filename: "ra-sheet-1.0.js" });
  assert.equal(sb.RASheet.version, "1.0.0");
});

test("02. computeViewport calcula --ra-vvh, --ra-kb-inset y kbOpen con teclado iOS", () => {
  const closed = RASheet.computeViewport(844, 844, 0);
  assert.deepEqual(closed, { vvh: 844, kbInset: 0, kbOpen: false });

  const open = RASheet.computeViewport(844, 510, 0);
  assert.deepEqual(open, { vvh: 510, kbInset: 334, kbOpen: true });

  const scrolled = RASheet.computeViewport(844, 510, 20);
  assert.deepEqual(scrolled, { vvh: 510, kbInset: 314, kbOpen: true });

  const micro = RASheet.computeViewport(844, 790, 0);
  assert.equal(micro.kbInset, 54);
  assert.equal(micro.kbOpen, false);
});

test("03. shouldDismiss respeta umbrales de arrastre lento vs deslizamiento rápido", () => {
  assert.equal(RASheet.shouldDismiss(0, 100), false);
  assert.equal(RASheet.shouldDismiss(30, 300), false);
  assert.equal(RASheet.shouldDismiss(68, 400), false);
  assert.equal(RASheet.shouldDismiss(72, 500), true);
  assert.equal(RASheet.shouldDismiss(45, 150), true);
  assert.equal(RASheet.shouldDismiss(-50, 100), false);
});

test("04. bind sincroniza visualViewport en root styles y clase ra-kb-open sin errores", () => {
  const props = {};
  const classes = new Set();
  const vvHandlers = {};
  const winHandlers = {};
  const docHandlers = {};

  const mockWin = {
    innerHeight: 844,
    visualViewport: {
      height: 844,
      offsetTop: 0,
      addEventListener(ev, fn) { vvHandlers[ev] = fn; }
    },
    addEventListener(ev, fn) { winHandlers[ev] = fn; }
  };
  const mockDoc = {
    documentElement: {
      style: {
        setProperty(k, v) { props[k] = v; }
      },
      classList: {
        toggle(cls, on) { if (on) classes.add(cls); else classes.delete(cls); }
      }
    },
    addEventListener(ev, fn) { docHandlers[ev] = fn; }
  };

  assert.equal(RASheet.bind(mockDoc, mockWin), true);
  assert.equal(props["--ra-vvh"], "844px");
  assert.equal(props["--ra-kb-inset"], "0px");
  assert.equal(classes.has("ra-kb-open"), false);

  mockWin.visualViewport.height = 500;
  vvHandlers.resize();
  assert.equal(props["--ra-vvh"], "500px");
  assert.equal(props["--ra-kb-inset"], "344px");
  assert.equal(classes.has("ra-kb-open"), true);

  // Idempotente en llamadas repetidas
  assert.equal(RASheet.bind(mockDoc, mockWin), true);
});
