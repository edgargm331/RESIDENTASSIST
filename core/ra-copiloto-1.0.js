/* ra-copiloto-1.0.js — Copiloto clínico sin identificadores (núcleo compartido · offline · ES5 puro)
   Plan Consultorio, paso 5 (docs/PLAN-CONSULTORIO.md) y plan del arquitecto (docs/PLAN-COPILOTO.md).
   - Solo preguntas clínicas generales: nada que identifique al paciente viaja a la IA. La limpieza es la de
     RACore 1.2 pii.prepareForAi (perfil estricto aprobado por el médico el 3 dic 2026), igual que el Escriba.
   - buildRequest rechaza cualquier texto que no haya pasado la limpieza. El cuerpo lleva solo specialty, task,
     prompt y systemInstruction: nunca imágenes, audio ni inlineData.
   - Este núcleo no guarda nada (ni localStorage ni IndexedDB) y no pinta HTML: la app muestra todo con textContent.
   Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var MAX_CHARS = 2000;
  var MAX_RESP = 8000;
  var TIMEOUT_MS = 45000;
  var CIERRE = "Verifica con tu juicio clínico y los protocolos de tu unidad.";

  function str(v) { return typeof v === "string" ? v : (v === null || v === undefined ? "" : String(v)); }

  function getCore(core) {
    var c = core || root.RACore;
    if (!c || !c.pii || typeof c.pii.prepareForAi !== "function") throw new Error("Falta RACore 1.2 (limpieza de datos del paciente).");
    return c;
  }

  function systemInstruction() {
    return [
      "Eres el Copiloto clínico de Resident Assist para médicos en México. Respondes preguntas clínicas generales; no conoces al paciente y no debes pedir sus datos.",
      "REGLAS DURAS:",
      "1. Basa la respuesta en guías vigentes y cítalas con nombre y año (GPC de CENETEC o IMSS, NOM, OMS o sociedades internacionales).",
      "2. Si no tienes certeza o no hay guía, escribe «POR PRECISAR» y di qué dato falta.",
      "3. Si mencionas un medicamento con dosis, incluye la dosis máxima y el ajuste renal o pediátrico cuando aplique; si no tienes certeza, no des la dosis.",
      "4. Las dosis y criterios aprobados en las apps de Resident Assist mandan sobre tu respuesta.",
      "5. Responde breve, en viñetas (máximo 12 renglones), en español de México y sin jerga innecesaria.",
      "6. Nunca escribas ni pidas nombres, CURP, NSS, RFC, teléfonos, correos, domicilios, expedientes ni fechas de nacimiento. Respeta las marcas como [NOMBRE] o [CURP] tal cual.",
      "7. Termina siempre con: «" + CIERRE + "»"
    ].join("\n");
  }

  function prepare(text, opts) {
    opts = opts || {};
    var c = getCore(opts.core);
    var s = str(text).trim();
    if (!s) return { ok: false, text: "", redactions: [], blocked: true, blockReasons: ["vacío"], warnings: [] };
    if (s.length > MAX_CHARS) return { ok: false, text: "", redactions: [], blocked: true, blockReasons: ["largo (máx. " + MAX_CHARS + " caracteres)"], warnings: [] };
    var r = c.pii.prepareForAi(s, { known: opts.known });
    if (!r || r.ok !== true || r.blocked || typeof r.text !== "string") {
      return { ok: false, text: "", redactions: (r && r.redactions) || [], blocked: true, blockReasons: (r && r.blockReasons && r.blockReasons.length) ? r.blockReasons : ["limpieza"], warnings: (r && r.warnings) || [] };
    }
    return { ok: true, text: r.text, redactions: r.redactions || [], blocked: false, blockReasons: [], warnings: r.warnings || [] };
  }

  function isClean(text, opts) {
    var r = prepare(text, opts);
    return r.ok === true && r.text === str(text).trim();
  }

  function buildRequest(cleanText, o) {
    o = o || {};
    var c = getCore(o.core);
    if (!isClean(cleanText, { core: c, known: o.known })) throw new Error("El texto no pasó la limpieza de datos del paciente; no se envía.");
    return {
      specialty: str(o.specialty).trim() || "mg",
      task: "copiloto",
      prompt: "Pregunta clínica del médico (sin datos identificables):\n" + str(cleanText).trim(),
      systemInstruction: systemInstruction()
    };
  }

  function parseResponse(data) {
    var t = "";
    if (data && typeof data === "object") {
      if (typeof data.text === "string" && data.text.trim()) t = data.text;
      else if (Array.isArray(data.candidates) && data.candidates[0] && data.candidates[0].content && Array.isArray(data.candidates[0].content.parts)) {
        t = data.candidates[0].content.parts.map(function (p) { return p && typeof p.text === "string" ? p.text : ""; }).join("");
      }
    } else if (typeof data === "string") {
      t = data;
    }
    t = str(t).trim();
    if (!t) return { ok: false, text: "", error: "La IA no respondió. Intenta de nuevo." };
    if (t.length > MAX_RESP) t = t.slice(0, MAX_RESP) + "…";
    return { ok: true, text: t, error: "" };
  }

  function selfTest(core) {
    var c;
    try { c = getCore(core); } catch (_) { return [{ name: "C0. RACore 1.2 disponible", pass: false }]; }
    var T = [
      ["C1. versión 1.0.0", function () { return VERSION === "1.0.0"; }],
      ["C2. limpia CURP y teléfono antes de enviar", function () { var r = prepare("Paciente CURP XEXX010101HNEXXXA4 tel 4490000000, ¿manejo de faringitis?", { core: c }); return r.ok && r.text.indexOf("XEXX") < 0 && r.text.indexOf("4490000000") < 0; }],
      ["C3. buildRequest rechaza texto sin limpiar", function () { try { buildRequest("CURP XEXX010101HNEXXXA4", { core: c }); return false; } catch (_) { return true; } }],
      ["C4. cuerpo solo con specialty, task, prompt y systemInstruction", function () { var b = buildRequest("¿Criterios de referencia de pielonefritis en embarazo?", { core: c }); var k = Object.keys(b).sort().join(","); return k === "prompt,specialty,systemInstruction,task" && b.task === "copiloto" && b.specialty === "mg" && !/inlineData|audio|image/i.test(JSON.stringify(b)); }],
      ["C5. instrucción con guías citadas, POR PRECISAR, dosis máxima y cierre", function () { var s = systemInstruction(); return /POR PRECISAR/.test(s) && /dosis máxima/.test(s) && s.indexOf(CIERRE) >= 0 && /no debes pedir sus datos/.test(s); }],
      ["C6. respuesta: text, candidates o vacía", function () { return parseResponse({ text: "Hola" }).text === "Hola" && parseResponse({ candidates: [{ content: { parts: [{ text: "A" }, { text: "B" }] } }] }).text === "AB" && parseResponse({}).ok === false; }]
    ];
    return T.map(function (t) { var pass = false; try { pass = t[1]() === true; } catch (_) { pass = false; } return { name: t[0], pass: pass }; });
  }

  var RACopiloto = {
    version: VERSION, MAX_CHARS: MAX_CHARS, TIMEOUT_MS: TIMEOUT_MS, CIERRE: CIERRE,
    systemInstruction: systemInstruction, prepare: prepare, isClean: isClean,
    buildRequest: buildRequest, parseResponse: parseResponse, selfTest: selfTest
  };
  if (root) root.RACopiloto = RACopiloto;
  if (typeof module !== "undefined" && module.exports) module.exports = RACopiloto;
})(typeof window !== "undefined" ? window : (typeof globalThis !== "undefined" ? globalThis : this));
