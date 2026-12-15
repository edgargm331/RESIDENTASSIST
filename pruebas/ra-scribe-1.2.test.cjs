// Pruebas unitarias de core/ra-scribe-1.2.js (Escriba clínico único: Dictado del médico + Escucha de consulta; DECISIONES-MEDICO fila 124, Bloque 3)
// Correr: node --test pruebas/ra-scribe-1.2.test.cjs
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "core", "ra-scribe-1.2.js"), "utf8");
const CORE = fs.readFileSync(path.join(ROOT, "core", "ra-core-1.2.js"), "utf8");
const CSS = fs.readFileSync(path.join(ROOT, "core", "ra-scribe-1.2.css"), "utf8");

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

test("02. autodiagnóstico del núcleo 1.2 pasa 20/20", () => {
  const { RAScribe, RACore } = load();
  assert.strictEqual(RAScribe.version, "1.2.0");
  const r = RAScribe.selfTest(RACore);
  assert.strictEqual(r.length, 20);
  r.forEach((t) => assert.ok(t.pass, t.name));
});

test("03. permisos por modo: Psiq solo dicta (escucha apagada salvo allowPsiq) y consentimiento Pedi con madre/padre/tutor", () => {
  const { RAScribe } = load();
  assert.strictEqual(RAScribe.dictadoAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }), true);
  assert.strictEqual(RAScribe.escuchaAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }), false);
  assert.strictEqual(RAScribe.escuchaAllowedFor("psiq", { audio: { enabled: true, allowPsiq: true } }), true);
  assert.strictEqual(RAScribe.dictadoAllowedFor("mg", { audio: { enabled: true } }), true);
  assert.strictEqual(RAScribe.escuchaAllowedFor("mg", { audio: { enabled: true } }), true);
  assert.strictEqual(RAScribe.dictadoAllowedFor("mg", { audio: false }), false);
  assert.strictEqual(RAScribe.dictadoAllowedFor("mg", {}), false);
  assert.strictEqual(RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }), false, "audioAllowedFor conserva la semántica 1.1");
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
  findBtn(/Escuchar consulta/).click();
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
  const insBtns = dom.findAll(dom.doc.body, (n) => n.tagName === "BUTTON" && /Insertar|Agregar al final/.test(n.textContent) && !/completa/.test(n.textContent));
  assert.strictEqual(insBtns.length, 2);
  insBtns[0].click(); // subjetivo -> true
  insBtns[1].click(); // nv-fc -> false
  assert.strictEqual(insBtns[0].disabled, true);
  assert.strictEqual(insBtns[0].textContent, "✓ Insertado");
  assert.strictEqual(insBtns[1].disabled, false);
  assert.notStrictEqual(insBtns[1].textContent, "✓ Insertado");

  ctrl.purge();
});

test("05. AbortController se aborta al hacer purge() y núcleo 1.2 coincide con sha256 fijado", async () => {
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
  const pins = fs.readFileSync(path.join(__dirname, "ra-scribe-1.2.sha256"), "utf8").trim().split(/\r?\n/).map((l) => l.trim().split(/\s+/));
  assert.strictEqual(pins.length, 2);
  pins.forEach(([h, f]) => assert.strictEqual(crypto.createHash("sha256").update(fs.readFileSync(path.join(ROOT, f), "utf8").replace(/\r\n/g, "\n"), "utf8").digest("hex"), h, f + " no coincide con sha256"));
});


function montar(extra) {
  const dom = fakeDom();
  const host = dom.doc.createElement("div");
  const store = {};
  const calls = { transcribe: [], send: [], writes: [], toasts: [] };
  const env = {
    navigator: { onLine: true, mediaDevices: { getUserMedia: () => Promise.resolve({ getTracks: () => [{ stop() {} }] }) } },
    MediaRecorder: Object.assign(function () {
      return {
        state: "inactive", mimeType: "audio/webm",
        start() { this.state = "recording"; if (this.ondataavailable) this.ondataavailable({ data: { size: 16, type: "audio/webm", arrayBuffer: () => Promise.resolve(Uint8Array.from([1, 2, 3, 4]).buffer) } }); },
        stop() { this.state = "inactive"; if (this.onstop) this.onstop(); }
      };
    }, { isTypeSupported: (m) => m === "audio/webm;codecs=opus" })
  };
  const { RAScribe } = load(true, env);
  const o = Object.assign({
    appId: "mg", document: dom.doc, adapter: AD, button: host,
    known: () => ({ nombre: "Juan", apellidos: ["Pérez López"], folio: ["EXP-9911"] }),
    fieldMap: { "nom.subjetivo": "nota-input#Subjetivo", "nom.plan_manejo": "nota-input#Plan", "sv.fc": "nv-fc", "sv.ta": "nv-ta" },
    readField: () => "",
    writeField: (id, val, modo) => { calls.writes.push({ id, val, modo }); return true; },
    toast: (m) => calls.toasts.push(m),
    audio: { enabled: true }, audioStore: store,
    transcribe: (req) => { calls.transcribe.push(req); return Promise.resolve({ text: o.dictado, model: "@cf/openai/whisper-large-v3-turbo" }); },
    send: (req) => { calls.send.push(req); return Promise.resolve(JSON.stringify({ schema_version: "1.0", campos_nom004: { subjetivo: "Tos de 2 días", signos_vitales: { fc: "80" } } })); }
  }, extra || {});
  const ctrl = RAScribe.mount(o);
  const findBtn = (rx) => dom.findAll(dom.doc.body, (n) => n.tagName === "BUTTON" && rx.test(n.textContent))[0];
  return { dom, ctrl, calls, store, findBtn, RAScribe };
}

test("06. Dictado del médico: sin consentimiento, sin audio al redactor y pasa directo a la nota si no hay datos personales", async () => {
  const m = montar({ dictado: "Paciente con tos de dos días y FC 80" });
  m.ctrl.open();
  assert.ok(m.findBtn(/Dictado del médico/) && m.findBtn(/Escuchar consulta/));
  m.findBtn(/Dictado del médico/).click();
  await new Promise((r) => setTimeout(r, 40));
  assert.doesNotMatch(m.dom.doc.body.textContent, /Consentimiento previo/, "el dictado del médico no pide consentimiento del paciente");
  assert.ok(m.findBtn(/Detener y redactar/));
  m.findBtn(/Detener y redactar/).click();
  await new Promise((r) => setTimeout(r, 200));
  assert.strictEqual(m.calls.transcribe.length, 1);
  assert.strictEqual(m.calls.send.length, 1, "pasa directo a redactar sin pantalla intermedia");
  assert.doesNotMatch(JSON.stringify(m.calls.send[0]), /audio|audioBase64|inlineData|Consentimiento verbal/i);
  assert.strictEqual(Object.keys(m.store).length, 0, "el audio temporal se borra");
  assert.match(m.dom.doc.body.textContent, /Insertar nota completa/);
  m.findBtn(/Insertar nota completa/).click();
  assert.deepStrictEqual(m.calls.writes.map((w) => w.id + ":" + w.modo), ["nota-input#Subjetivo:insertar", "nv-fc:insertar"]);
  assert.match(m.dom.doc.body.textContent, /Sin dato en el dictado: .*Plan de manejo/);
  assert.doesNotMatch(m.dom.doc.body.textContent, /\[No referido — verificar\]/, "los campos sin dato no llenan la pantalla de «No referido»");
  m.ctrl.purge();
});

test("07. Dictado del médico con datos personales detectados se detiene en Revisar", async () => {
  const m = montar({ dictado: "Juan Pérez López con tos, teléfono 4491234567" });
  m.ctrl.open();
  m.findBtn(/Dictado del médico/).click();
  await new Promise((r) => setTimeout(r, 40));
  m.findBtn(/Detener y redactar/).click();
  await new Promise((r) => setTimeout(r, 200));
  assert.strictEqual(m.calls.send.length, 0, "con datos personales no se envía solo");
  assert.match(m.dom.doc.body.textContent, /Esto es exactamente lo que se enviará a la IA/);
  assert.doesNotMatch(m.dom.doc.body.textContent, /Juan Pérez López|4491234567/);
  m.ctrl.purge();
});

test("08. Psiq: solo Dictado del médico; Escucha de consulta apagada por defecto", () => {
  const m = montar({ appId: "psiq", audio: { enabled: true, allowPsiq: false }, dictado: "x" });
  m.ctrl.open();
  assert.ok(m.findBtn(/Dictado del médico/));
  assert.ok(!m.findBtn(/Escuchar consulta/));
  assert.match(m.dom.doc.body.textContent, /escucha de consulta está apagada/);
  m.ctrl.purge();
});

test("09. clase ras-un-mic en <html> solo cuando el Dictado está listo (puente configurado)", () => {
  const cls = new Set();
  const html = { classList: { add: (c) => cls.add(c), remove: (c) => cls.delete(c), contains: (c) => cls.has(c) } };
  let listo = false;
  const dom = fakeDom(); dom.doc.documentElement = html;
  const { RAScribe } = load(true);
  const ctrl = RAScribe.mount({ appId: "mg", document: dom.doc, adapter: AD, known: () => ({}), audio: { enabled: true }, audioStore: {}, transcribe: () => Promise.resolve({}), dictadoListo: () => listo });
  assert.strictEqual(cls.has("ras-un-mic"), false);
  listo = true; assert.strictEqual(ctrl.refreshMic(), true); assert.strictEqual(cls.has("ras-un-mic"), true);
  listo = false; ctrl.refreshMic(); assert.strictEqual(cls.has("ras-un-mic"), false);
  assert.match(CSS, /html\.ras-un-mic #rec-card \{ display: none; \}/);
});

test("10. 1.0 y 1.1 siguen intactos (sha256 fijado) y la instrucción pide español médico natural", () => {
  const crypto = require("node:crypto");
  ["ra-scribe-1.0.sha256", "ra-scribe-1.1.sha256"].forEach((pinFile) => {
    fs.readFileSync(path.join(__dirname, pinFile), "utf8").trim().split(/\r?\n/).map((l) => l.trim().split(/\s+/)).forEach(([h, f]) =>
      assert.strictEqual(crypto.createHash("sha256").update(fs.readFileSync(path.join(ROOT, f), "utf8").replace(/\r\n/g, "\n"), "utf8").digest("hex"), h, f));
  });
  const { RAScribe } = load();
  const s = RAScribe.systemInstruction("pase", RAScribe.register("prueba", AD));
  assert.match(s, /español médico de México, natural y conciso/);
  assert.match(s, /No propongas fármacos/);
});

test("11. #dictar (Plan Consultorio): abre el Escriba al cargar, borra el hash y no lleva datos; sin #dictar no abre", async () => {
  const llamadas = [];
  const mk = (hash) => {
    const dom = fakeDom();
    const host = dom.doc.createElement("div");
    const { RAScribe } = load(true, {
      location: { hash, pathname: "/apps/mg/", search: "" },
      history: { replaceState: (a, b, url) => llamadas.push(url) }
    });
    const ctrl = RAScribe.mount({ appId: "mg", document: dom.doc, adapter: AD, button: host, known: () => ({}), audio: { enabled: true }, audioStore: {}, transcribe: () => Promise.resolve({}) });
    return ctrl;
  };
  const con = mk("#dictar");
  await new Promise((r) => setTimeout(r, 380));
  assert.strictEqual(con.element.classList.contains("open"), true, "con #dictar se abre el Escriba");
  assert.deepStrictEqual(llamadas, ["/apps/mg/"], "el hash se borra de la barra");
  const sin = mk("#otra-cosa");
  await new Promise((r) => setTimeout(r, 380));
  assert.strictEqual(sin.element.classList.contains("open"), false);
  con.purge(); sin.purge();
});
