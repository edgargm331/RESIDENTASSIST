import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/urg/index.html -> v1.15 (ES5 estricto en adaptador/selftests)
p = ROOT / "apps" / "urg" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(
    txt,
    '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />',
    '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
    1,
    "urg scribe css link",
)
txt = rep(
    txt,
    "<strong>Urg Assist v1.14 · Motor determinístico offline</strong>",
    "<strong>Urg Assist v1.15 · Motor determinístico offline</strong>",
    1,
    "urg offline banner",
)
txt = rep(
    txt,
    "<strong>Urg Assist v1.14</strong> · Resident Assist",
    "<strong>Urg Assist v1.15</strong> · Resident Assist",
    1,
    "urg footer",
)
txt = rep(
    txt,
    '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.14</span></h3>',
    '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.15</span></h3>',
    1,
    "urg settings title",
)
txt = rep(
    txt,
    "<h4>Autodiagnóstico Clínico Determinístico (69 pruebas)</h4>",
    "<h4>Autodiagnóstico Clínico Determinístico (75 pruebas)</h4>",
    1,
    "urg selftest h4",
)
txt = rep(
    txt,
    '<script src="../../core/ra-scribe-1.0.js"></script>',
    '<script src="../../core/ra-scribe-1.1.js"></script>',
    1,
    "urg scribe js src",
)

txt = rep(
    txt,
    "  async function callAiBridge(payload) {\n"
    "    if (!RAC) raNeedCore();\n"
    "    var cfg = getAiConfig();\n"
    '    var url = String(cfg.url || "").trim();\n'
    "    if (!url) {\n"
    '      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");\n'
    "    }\n"
    '    var headers = RAC.bridge.headers(cfg.token, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" });\n'
    '    var reqBody = Object.assign({ specialty: "urgencias", model: cfg.model || "gemini-2.5-flash" }, payload);\n'
    "    reqBody = aiGuard(reqBody); /* v1.4: único punto de salida (ra-estricto); no toca imageBase64 */\n"
    '    var resp = await fetch(url, { method: "POST", headers: headers, body: JSON.stringify(reqBody) });',
    "  async function callAiBridge(payload, opts) {\n"
    "    if (!RAC) raNeedCore();\n"
    "    var cfg = getAiConfig();\n"
    '    var url = String(cfg.url || "").trim();\n'
    "    if (!url) {\n"
    '      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");\n'
    "    }\n"
    '    var headers = RAC.bridge.headers(cfg.token, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" });\n'
    '    var reqBody = Object.assign({ specialty: "urgencias", model: cfg.model || "gemini-2.5-flash" }, payload);\n'
    "    reqBody = aiGuard(reqBody); /* v1.4: único punto de salida (ra-estricto); no toca imageBase64 */\n"
    '    var fOpts = { method: "POST", headers: headers, body: JSON.stringify(reqBody) };\n'
    "    if (opts && opts.signal) fOpts.signal = opts.signal;\n"
    "    var resp = await fetch(url, fOpts);",
    1,
    "urg callAiBridge signal",
)

txt = rep(
    txt,
    '    check("71. v1.14 Escriba E3: raScribeWrite con \'insertar\' protege #note-vitals TA y #note-prog previos", (function () {\n'
    '      var svEl = $("note-vitals"), prEl = $("note-prog");\n'
    "      var pSv = svEl.value, pPr = prEl.value;\n"
    "      try {\n"
    '        svEl.value = "TA 130/80";\n'
    '        raScribeWrite("sv:ta", "100/60", "insertar");\n'
    '        var keptSv = svEl.value.indexOf("130/80") !== -1 && svEl.value.indexOf("100/60") === -1;\n'
    '        prEl.value = "Grave para la vida y la función";\n'
    '        raScribeWrite("note-prog", "bueno", "insertar");\n'
    '        var keptPr = prEl.value.indexOf("Grave") !== -1;\n'
    '        raScribeWrite("note-prog", "bueno", "reemplazar");\n'
    '        var repPr = prEl.value.indexOf("Bueno") !== -1;\n'
    "        return keptSv && keptPr && repPr;\n"
    "      } finally {\n"
    "        svEl.value = pSv; prEl.value = pPr;\n"
    "      }\n"
    '    })(), "");',
    '    check("71. v1.14 Escriba E3: raScribeWrite con \'insertar\' protege #note-vitals TA y #note-prog previos", (function () {\n'
    '      var svEl = $("note-vitals"), prEl = $("note-prog");\n'
    "      var pSv = svEl.value, pPr = prEl.value;\n"
    "      try {\n"
    '        svEl.value = "TA 130/80";\n'
    '        raScribeWrite("sv:ta", "100/60", "insertar");\n'
    '        var keptSv = svEl.value.indexOf("130/80") !== -1 && svEl.value.indexOf("100/60") === -1;\n'
    '        prEl.value = "Grave para la vida y la función";\n'
    '        raScribeWrite("note-prog", "bueno", "insertar");\n'
    '        var keptPr = prEl.value.indexOf("Grave") !== -1;\n'
    '        raScribeWrite("note-prog", "bueno", "reemplazar");\n'
    '        var repPr = prEl.value.indexOf("Bueno") !== -1;\n'
    "        return keptSv && keptPr && repPr;\n"
    "      } finally {\n"
    "        svEl.value = pSv; prEl.value = pPr;\n"
    "      }\n"
    '    })(), "");\n\n'
    '    check("72. v1.15 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", (function () {\n'
    '      if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribeCtrl) return false;\n'
    "      var r = RAScribe.selfTest(RAC), i;\n"
    "      if (!r || r.length !== 18) return false;\n"
    "      for (i = 0; i < r.length; i++) { if (!r[i].pass) return false; }\n"
    "      try {\n"
    "        raScribeCtrl.open();\n"
    '        var btns = document.querySelectorAll(".ras-bg.open button");\n'
    "        var bAudio = null, noRec0 = true, hasConsent = false, noRec1 = true, bCan = null;\n"
    "        for (i = 0; i < btns.length; i++) {\n"
    '          var t = btns[i].textContent || "";\n'
    '          if (/Escuchar/.test(t)) bAudio = btns[i];\n'
    '          if (/Detener y transcribir/.test(t)) noRec0 = false;\n'
    "        }\n"
    "        if (bAudio) bAudio.click();\n"
    '        var box = document.querySelector(".ras-consent-box");\n'
    '        var bgOpen = document.querySelector(".ras-bg.open");\n'
    '        hasConsent = !!box && !!bgOpen && /Consentimiento previo/.test(bgOpen.textContent || "");\n'
    '        var btns2 = document.querySelectorAll(".ras-bg.open button");\n'
    "        for (i = 0; i < btns2.length; i++) {\n"
    '          var t2 = btns2[i].textContent || "";\n'
    '          if (/Detener y transcribir/.test(t2)) noRec1 = false;\n'
    '          if (t2 === "Cancelar") bCan = btns2[i];\n'
    "        }\n"
    "        if (bCan) bCan.click();\n"
    "        return !!bAudio && noRec0 && hasConsent && noRec1;\n"
    "      } finally { raScribeCtrl.close(); }\n"
    '    })(), "");\n\n'
    '    check("73. v1.15 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", (function () {\n'
    '      var okW = RAScribe.validateTranscribeResponse({ text: "NEWS2 5", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '      var badG = RAScribe.validateTranscribeResponse({ text: "NEWS2 5", model: "gemini-2.5-flash" }).ok === false;\n'
    '      var badE = RAScribe.validateTranscribeResponse({ text: "NEWS2 5", model: "" }).ok === false;\n'
    '      var tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "urgencias", 0, 1);\n'
    '      return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "urgencias";\n'
    '    })(), "");\n\n'
    '    check("74. v1.15 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales/pronóstico y true al reemplazar", (function () {\n'
    '      var svEl = $("note-vitals"), prEl = $("note-prog");\n'
    "      var pSv = svEl.value, pPr = prEl.value;\n"
    "      try {\n"
    '        svEl.value = "TA 130/80";\n'
    '        var refSv = raScribeWrite("sv:ta", "100/60", "insertar") === false && svEl.value.indexOf("130/80") !== -1;\n'
    '        var accSv = raScribeWrite("sv:ta", "100/60", "reemplazar") === true && svEl.value.indexOf("100/60") !== -1;\n'
    '        prEl.value = "Grave para la vida y la función";\n'
    '        var refPr = raScribeWrite("note-prog", "bueno", "insertar") === false && prEl.value.indexOf("Grave") !== -1;\n'
    '        var accPr = raScribeWrite("note-prog", "bueno", "reemplazar") === true && prEl.value.indexOf("Bueno") !== -1;\n'
    '        var emptyRef = raScribeWrite("sv:ta", "", "reemplazar") === false;\n'
    "        return refSv && accSv && refPr && accPr && emptyRef;\n"
    "      } finally { svEl.value = pSv; prEl.value = pPr; }\n"
    '    })(), "");\n\n'
    '    check("75. v1.15 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", (function () {\n'
    '      var br = RAScribe.buildRequest("Consentimiento verbal: sí. NEWS2 3", { adapter: URG_SCRIBE_ADAPTER, core: RAC });\n'
    "      var brJson = JSON.stringify(br);\n"
    "      var ac = new AbortController();\n"
    "      var realFetch = window.fetch;\n"
    '      var sUrl = localStorage.getItem("ra_v1_proxy_url");\n'
    "      var gotSig = null;\n"
    "      try {\n"
    '        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");\n'
    '        window.fetch = function (_u, o) { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '        callAiBridge({ prompt: "NEWS2 3" }, { signal: ac.signal }).catch(function () {});\n'
    "      } finally {\n"
    "        window.fetch = realFetch;\n"
    '        if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);\n'
    "      }\n"
    "      raScribePurge();\n"
    "      var ks = Object.keys(localStorage), i, noAudioLs = true;\n"
    '      for (i = 0; i < ks.length; i++) { if (ks[i].indexOf("scribe_audio") >= 0) noAudioLs = false; }\n'
    '      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;\n'
    '    })(), "");',
    1,
    "urg selftests 72-75",
)

txt = rep(
    txt,
    "   * ESCRIBA CLINICO v1.0 (Fase E3, ES5 puro)",
    "   * ESCRIBA CLINICO v1.1 (audio con consentimiento, ES5 puro en adaptador)",
    1,
    "urg escribe comment",
)

txt = rep(
    txt,
    "  function raScribeWrite(id, texto, modo) {\n"
    "    if (!id) return;\n"
    '    var val = String(texto || "").trim();\n'
    "    if (!val) return;\n"
    '    if (id.indexOf("sv:") === 0) {\n'
    "      var k = id.slice(3);\n"
    '      var box = $("note-vitals");\n'
    "      if (!box) return;\n"
    '      var cur = String(box.value || "").trim();\n'
    "      var re = urgSvRegex(k);\n"
    "      var exists = re.test(cur);\n"
    '      if (exists && modo !== "reemplazar") return;\n'
    '      var entry = (URG_SV_LABELS[k] || k) + " " + val;\n'
    '      if (exists && modo === "reemplazar") {\n'
    "        box.value = cur.replace(re, function (full) {\n"
    "          var lead = full.charAt(0);\n"
    '          return (lead === "," || lead === ";" || lead === " ") ? (lead + entry) : entry;\n'
    "        });\n"
    "      } else if (!exists) {\n"
    '        box.value = cur ? (cur + ", " + entry) : entry;\n'
    "      }\n"
    "      saveDraft();\n"
    "      return;\n"
    "    }\n"
    "    var el = $(id);\n"
    "    if (!el) return;\n"
    '    if (id === "note-prog") {\n'
    '      if (modo !== "reemplazar" && el.value && el.value !== "Reservado a evolución") return;\n'
    "      var low = val.toLowerCase();\n"
    '      if (low.indexOf("bueno") !== -1) el.value = "Bueno para la vida y la función";\n'
    '      else if (low.indexOf("delicado") !== -1) el.value = "Delicado para la vida, reservado para la función";\n'
    '      else if (low.indexOf("grave") !== -1) el.value = "Grave para la vida y la función";\n'
    '      else el.value = "Reservado a evolución";\n'
    "      saveDraft();\n"
    "      return;\n"
    "    }\n"
    '    var prev = String(el.value || "").trim();\n'
    '    if (modo === "reemplazar" || !prev) {\n'
    "      el.value = val;\n"
    "    } else {\n"
    '      el.value = prev + "\\n" + val;\n'
    "    }\n"
    "    saveDraft();\n"
    "  }",
    "  function raScribeWrite(id, texto, modo) {\n"
    "    if (!id) return false;\n"
    '    var val = String(texto || "").trim();\n'
    "    if (!val) return false;\n"
    '    if (id.indexOf("sv:") === 0) {\n'
    "      var k = id.slice(3);\n"
    '      var box = $("note-vitals");\n'
    "      if (!box) return false;\n"
    '      var cur = String(box.value || "").trim();\n'
    "      var re = urgSvRegex(k);\n"
    "      var exists = re.test(cur);\n"
    '      if (exists && modo !== "reemplazar") return false;\n'
    '      var entry = (URG_SV_LABELS[k] || k) + " " + val;\n'
    '      if (exists && modo === "reemplazar") {\n'
    "        box.value = cur.replace(re, function (full) {\n"
    "          var lead = full.charAt(0);\n"
    '          return (lead === "," || lead === ";" || lead === " ") ? (lead + entry) : entry;\n'
    "        });\n"
    "        saveDraft();\n"
    "        return true;\n"
    "      } else if (!exists) {\n"
    '        box.value = cur ? (cur + ", " + entry) : entry;\n'
    "        saveDraft();\n"
    "        return true;\n"
    "      }\n"
    "      return false;\n"
    "    }\n"
    "    var el = $(id);\n"
    "    if (!el) return false;\n"
    '    if (id === "note-prog") {\n'
    '      if (modo !== "reemplazar" && el.value && el.value !== "Reservado a evolución") return false;\n'
    "      var low = val.toLowerCase();\n"
    '      if (low.indexOf("bueno") !== -1) el.value = "Bueno para la vida y la función";\n'
    '      else if (low.indexOf("delicado") !== -1) el.value = "Delicado para la vida, reservado para la función";\n'
    '      else if (low.indexOf("grave") !== -1) el.value = "Grave para la vida y la función";\n'
    '      else el.value = "Reservado a evolución";\n'
    "      saveDraft();\n"
    "      return true;\n"
    "    }\n"
    '    var prev = String(el.value || "").trim();\n'
    '    if (modo === "reemplazar" || !prev) {\n'
    "      el.value = val;\n"
    "    } else {\n"
    '      el.value = prev + "\\n" + val;\n'
    "    }\n"
    "    saveDraft();\n"
    "    return true;\n"
    "  }",
    1,
    "urg raScribeWrite boolean",
)

txt = rep(
    txt,
    "  function raScribeSend(body) {\n"
    "    return Promise.race([\n"
    "      callAiBridge(body).then(function (res) {\n"
    '        return res && res.text ? res.text : "";\n'
    "      }),\n"
    "      new Promise(function (_, rej) {\n"
    '        setTimeout(function () { rej(new Error("Tiempo de espera agotado (45 s).")); }, 45000);\n'
    "      })\n"
    "    ]);\n"
    "  }",
    "  async function raScribeTranscribe(req, extra) {\n"
    "    if (!RAC) raNeedCore();\n"
    "    var cfg = getAiConfig();\n"
    '    var url = String(cfg.url || "").trim();\n'
    "    if (!url) {\n"
    '      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");\n'
    "    }\n"
    '    var headers = RAC.bridge.headers(cfg.token, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" });\n'
    "    var fOpts = {\n"
    '      method: "POST",\n'
    "      headers: headers,\n"
    "      body: JSON.stringify({\n"
    '        specialty: "urgencias",\n'
    '        task: "transcribir",\n'
    "        audioBase64: req.audioBase64,\n"
    "        mimeType: req.mimeType,\n"
    "        chunkIndex: req.chunkIndex,\n"
    "        chunkTotal: req.chunkTotal\n"
    "      })\n"
    "    };\n"
    "    if (extra && extra.signal) fOpts.signal = extra.signal;\n"
    "    var resp = await fetch(url, fOpts);\n"
    "    var data = await resp.json().catch(function () { return {}; });\n"
    '    if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || ("Error HTTP " + resp.status));\n'
    '    return { text: String(data.text || ""), model: String(data.model || data.provider || "") };\n'
    "  }\n"
    "  function raScribeSend(body, extra) {\n"
    "    return Promise.race([\n"
    "      callAiBridge(body, { signal: extra && extra.signal }).then(function (res) {\n"
    '        return res && res.text ? res.text : "";\n'
    "      }),\n"
    "      new Promise(function (_, rej) {\n"
    '        setTimeout(function () { rej(new Error("Tiempo de espera agotado (45 s).")); }, 45000);\n'
    "      })\n"
    "    ]);\n"
    "  }",
    1,
    "urg raScribeTranscribe + raScribeSend signal",
)

txt = rep(
    txt,
    "        readField: raScribeRead,\n"
    "        writeField: raScribeWrite,\n"
    "        addPendientes: raScribeAddPend,\n"
    "        send: raScribeSend",
    "        readField: raScribeRead,\n"
    "        writeField: raScribeWrite,\n"
    "        addPendientes: raScribeAddPend,\n"
    "        audio: { enabled: true },\n"
    "        transcribe: raScribeTranscribe,\n"
    "        send: raScribeSend",
    1,
    "urg RAScribe.mount audio",
)

wr(str(p), eol(raw, txt))

# 2) apps/urg/sw.js -> v1.15 + ra-scribe-1.1
sw_p = ROOT / "apps" / "urg" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Urg Assist v1.14", "Urg Assist v1.15", 1, "urg sw comment")
sw = rep(sw, 'const CACHE_NAME = "urg-assist-v1.14";', 'const CACHE_NAME = "urg-assist-v1.15";', 1, "urg sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "urg sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "urg sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: urg v1.15 patched")
