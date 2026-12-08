// Pruebas unitarias de core/ra-scribe-1.1.js (Escriba clínico 1.1 con audio, fase 1-C; DECISIONES-MEDICO fila 89)
// Correr: node --test pruebas/ra-scribe-1.1.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-scribe-1.1.js"), "utf8");
const CORE = fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8");
const CSS = fs.readFileSync(path.join(ROOT, "core", "ra-scribe-1.1.css"), "utf8");

function mem() {
  const d = {};
  return { getItem: (k) => (k in d ? d[k] : null), setItem: (k, v) => { d[k] = String(v); }, removeItem: (k) => { delete d[k]; }, _d: d };
}
function load(withCore = true, extra = {}) {
  const ctx = Object.assign({
    console, JSON, Math, Date, Promise, Uint8Array, Array,
    setTimeout, clearTimeout, setInterval, clearInterval,
    btoa: (s) => Buffer.from(s, "binary").toString("base64"),
    AbortController: globalThis.AbortController
  }, extra);
  ctx.globalThis = ctx;
  ctx.window = ctx;
  vm.createContext(ctx);
  if (withCore) vm.runInContext(CORE, ctx);
  vm.runInContext(SRC, ctx);
  return { RAScribe: ctx.RAScribe, RACore: ctx.RACore, ctx };
}
function fakeDom() {
  function mkEl(tag) {
    const kids = [];
    const el = {
      tagName: tag.toUpperCase(), className: "", type: "", value: "", rows: 0, disabled: false, selected: false,
      style: {}, _text: "", _attrs: {},
      classList: {
        _set: new Set(),
        add(c) { String(c).split(/\s+/).filter(Boolean).forEach((x) => this._set.add(x)); },
        remove(c) { String(c).split(/\s+/).filter(Boolean).forEach((x) => this._set.delete(x)); },
        contains(c) { return this._set.has(c); }
      },
      setAttribute(k, v) { this._attrs[k] = String(v); },
      getAttribute(k) { return this._attrs[k] || null; },
      click() { if (typeof this.onclick === "function") this.onclick(); },
      appendChild(c) { c.parentNode = el; kids.push(c); return c; },
      removeChild(c) { const i = kids.indexOf(c); if (i >= 0) kids.splice(i, 1); c.parentNode = null; },
      get children() { return kids; },
      get textContent() { return this._text + kids.map((k) => k.textContent).join(""); },
      set textContent(v) { this._text = String(v == null ? "" : v); kids.length = 0; }
    };
    return el;
  }
  const doc = {
    body: mkEl("body"),
    createElement: (t) => mkEl(t)
  };
  return { doc, findAll: function walk(n, pred, out = []) { if (pred(n)) out.push(n); (n.children || []).forEach((c) => walk(c, pred, out)); return out; } };
}
const AD = { specialty: "mg", label: "MG", campos: [{ key: "lateralidad", label: "Lateralidad" }], notas: ["evolucion", "primera_vez"] };
const code = SRC.replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "").replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g, '""');

test("01. ES5 puro, sin URLs, sin diálogos nativos, sin innerHTML ni localStorage", () => {
  assert.doesNotMatch(code, /=>/);
  assert.doesNotMatch(code, /\b(let|const|class)\b/);
  assert.doesNotMatch(code, /`/);
  assert.doesNotMatch(SRC, /https?:\/\//);
  assert.doesNotMatch(code, /\b(alert|confirm|prompt)\s*\(/);
  assert.doesNotMatch(code, /innerHTML|insertAdjacentHTML|document\.write/);
  assert.doesNotMatch(code, /localStorage/);
  assert.doesNotMatch(CSS, /url\(|@import/);
});

test("02. autodiagnóstico del núcleo 1.1 pasa 18/18", () => {
  const { RAScribe, RACore } = load();
  assert.strictEqual(RAScribe.version, "1.1.0");
  const r = RAScribe.selfTest(RACore);
  assert.strictEqual(r.length, 18);
  r.forEach((t) => assert.ok(t.pass, t.name));
});

test("03. candado Psiq apagado por defecto y consentimiento Pedi con madre/padre/tutor", () => {
  const { RAScribe } = load();
  assert.strictEqual(RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }), false);
  assert.strictEqual(RAScribe.audioAllowedFor("psiq", { audio: { enabled: true, allowPsiq: true } }), true);
  assert.strictEqual(RAScribe.audioAllowedFor("mg", { audio: { enabled: true } }), true);
  assert.match(RAScribe.consentText("pedi").prompt, /madre.*padre.*tutor/i);
  assert.match(RAScribe.consentStamp(Date.UTC(2026, 11, 7, 15, 30)), /Consentimiento verbal.*sí \(\d{4}-\d{2}-\d{2} \d{2}:\d{2}\)/);
});

test("04. flujo sintético de audio -> Whisper -> prepareForAi -> LLM sin audio/inlineData ni Gemini directo", async () => {
  const dom = fakeDom();
  const host = dom.doc.createElement("div");
  const store = {};
  const transcribeCalls = [];
  const sendCalls = [];
  const { RAScribe } = load(true, {
    navigator: {
      onLine: true,
      mediaDevices: {
        getUserMedia: () => Promise.resolve({ getTracks: () => [{ stop() {} }] })
      }
    },
    MediaRecorder: Object.assign(function (_st, _opts) {
      return {
        state: "inactive",
        mimeType: "audio/webm",
        start() {
          this.state = "recording";
          if (this.ondataavailable) this.ondataavailable({ data: { size: 16, type: "audio/webm", arrayBuffer: () => Promise.resolve(Uint8Array.from([1, 2, 3, 4]).buffer) } });
        },
        stop() {
          this.state = "inactive";
          if (this.onstop) this.onstop();
        }
      };
    }, { isTypeSupported: (m) => m === "audio/webm;codecs=opus" })
  });

  // 1) Verifica rechazo de respuesta si transcribe devuelve Gemini
  const rejGem = RAScribe.validateTranscribeResponse({ text: "texto", model: "gemini-2.5-flash" });
  assert.strictEqual(rejGem.ok, false);

  const ctrl = RAScribe.mount({
    appId: "mg",
    document: dom.doc,
    adapter: AD,
    button: host,
    known: () => ({ nombre: "Juan", apellidos: ["Pérez López"], folio: ["EXP-9911"] }),
    fieldMap: { "nom.subjetivo": "nota-input", "sv.fc": "nv-fc" },
    readField: (id) => (id === "nv-fc" ? "90" : ""),
    writeField: (id) => (id === "nv-fc" ? false : true),
    audio: { enabled: true },
    audioStore: store,
    transcribe: (req, extra) => {
      transcribeCalls.push({ req, hasSignal: Boolean(extra && extra.signal) });
      return Promise.resolve({ text: "Juan Pérez López con FC 80 y tos", model: "@cf/openai/whisper-large-v3-turbo" });
    },
    send: (req, extra) => {
      sendCalls.push({ req, hasSignal: Boolean(extra && extra.signal) });
      return Promise.resolve(JSON.stringify({
        schema_version: "1.0",
        campos_nom004: { subjetivo: "Tos de 2 días", signos_vitales: { fc: "80" } }
      }));
    }
  });

  // Abrir -> Clic en Escuchar -> Consentimiento (no hay botón grabar antes) -> Aceptar -> Detener
  ctrl.open();
  const findBtn = (rx) => dom.findAll(dom.doc.body, (n) => n.tagName === "BUTTON" && rx.test(n.textContent))[0];
  assert.ok(!findBtn(/Detener y transcribir/), "No debe haber botón de grabar antes del consentimiento");
  findBtn(/Escuchar/).click();
  assert.ok(dom.doc.body.textContent.includes("Consentimiento previo"));
  assert.ok(!findBtn(/Detener y transcribir/), "No debe iniciar grabación sin aceptar consentimiento");
  findBtn(/Sí, acepta/).click();
  await new Promise((r) => setTimeout(r, 40));
  assert.ok(Object.keys(store).length >= 1, "Debe guardar chunk temporal en audioStore");
  findBtn(/Detener y transcribir/).click();
  await new Promise((r) => setTimeout(r, 140));

  // Audio temporal borrado tras transcribir, pasó prepareForAi (sin nombre completo)
  assert.strictEqual(Object.keys(store).length, 0, "Audio temporal debe borrarse tras transcribir");
  assert.strictEqual(transcribeCalls.length, 1);
  assert.strictEqual(transcribeCalls[0].req.task, "transcribir");
  assert.strictEqual(transcribeCalls[0].hasSignal, true);
  assert.ok(dom.doc.body.textContent.includes("Esto es exactamente lo que se enviará a la IA"));
  assert.doesNotMatch(dom.doc.body.textContent, /Juan Pérez López/);
  assert.match(dom.doc.body.textContent, /Consentimiento verbal para grabación/);

  // Enviar a IA redactora: cero audio / inlineData y signal presente
  findBtn(/Enviar a la IA/).click();
  await new Promise((r) => setTimeout(r, 40));
  assert.strictEqual(sendCalls.length, 1);
  assert.strictEqual(sendCalls[0].hasSignal, true);
  const sendJson = JSON.stringify(sendCalls[0].req);
  assert.doesNotMatch(sendJson, /audio|audioBase64|inlineData/i);

  // writeField devolviendo false NO deshabilita el botón ni dice Insertado
  const insBtns = dom.findAll(dom.doc.body, (n) => n.tagName === "BUTTON" && /Insertar|Agregar al final/.test(n.textContent));
  assert.strictEqual(insBtns.length, 2);
  insBtns[0].click(); // subjetivo -> true
  insBtns[1].click(); // nv-fc -> false
  assert.strictEqual(insBtns[0].disabled, true);
  assert.strictEqual(insBtns[0].textContent, "✓ Insertado");
  assert.strictEqual(insBtns[1].disabled, false);
  assert.notStrictEqual(insBtns[1].textContent, "✓ Insertado");

  ctrl.purge();
});

test("05. AbortController se aborta al hacer purge() y núcleo 1.1 coincide con sha256 fijado", async () => {
  const dom = fakeDom();
  const host = dom.doc.createElement("div");
  const store = { left: { id: "left", appId: "mg", ts: Date.now(), size: 10 } };
  let capturedSignal = null;
  const { RAScribe } = load(true);
  const ctrl = RAScribe.mount({
    appId: "mg",
    document: dom.doc,
    adapter: AD,
    button: host,
    known: () => ({ nombre: [] }),
    audio: { enabled: true },
    audioStore: store,
    send: (_req, extra) => { capturedSignal = extra && extra.signal; return new Promise(() => {}); }
  });
  ctrl.open();
  const ta = dom.findAll(dom.doc.body, (n) => n.tagName === "TEXTAREA")[0];
  ta.value = "FC 80 estable";
  dom.findAll(dom.doc.body, (n) => n.tagName === "BUTTON" && /Revisar/.test(n.textContent))[0].click();
  dom.findAll(dom.doc.body, (n) => n.tagName === "BUTTON" && /Enviar a la IA/.test(n.textContent))[0].click();
  await new Promise((r) => setTimeout(r, 20));
  assert.ok(capturedSignal && capturedSignal.aborted === false);
  ctrl.purge();
  await new Promise((r) => setTimeout(r, 20));
  assert.strictEqual(capturedSignal.aborted, true);
  assert.strictEqual(Object.keys(store).length, 0);

  const crypto = require("node:crypto");
  const pins = fs.readFileSync(path.join(__dirname, "ra-scribe-1.1.sha256"), "utf8").trim().split(/\r?\n/).map((l) => l.trim().split(/\s+/));
  assert.strictEqual(pins.length, 2);
  pins.forEach(([h, f]) => assert.strictEqual(crypto.createHash("sha256").update(fs.readFileSync(path.join(ROOT, f), "utf8").replace(/\r\n/g, "\n"), "utf8").digest("hex"), h, f + " no coincide con sha256"));
});
