import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/anest/index.html -> v1.19
p = ROOT / "apps" / "anest" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(
    txt,
    '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />',
    '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
    1,
    "anest scribe css link",
)
txt = rep(
    txt,
    '<title>Anest Assist v1.18 — Guardia de Anestesiología (México)</title>',
    '<title>Anest Assist v1.19 — Guardia de Anestesiología (México)</title>',
    1,
    "anest title",
)
txt = rep(txt, "/* Anest Assist v1.18 · Tema", "/* Anest Assist v1.19 · Tema", 1, "anest css comment")
txt = rep(
    txt,
    '<div class="brand-title">Anest Assist <span class="badge accent">v1.18</span></div>',
    '<div class="brand-title">Anest Assist <span class="badge accent">v1.19</span></div>',
    1,
    "anest brand badge",
)
txt = rep(txt, "Autodiagnóstico (78 pruebas).", "Autodiagnóstico (84 pruebas).", 1, "anest hero tests")
txt = rep(
    txt,
    '<button class="chip-btn" data-gview="tests">Pruebas (78)</button>',
    '<button class="chip-btn" data-gview="tests">Pruebas (84)</button>',
    1,
    "anest chip tests",
)
txt = rep(
    txt,
    "Anest Assist v1.18 · Anestesiología (México) · Caché <code>anest-assist-v1.18</code>",
    "Anest Assist v1.19 · Anestesiología (México) · Caché <code>anest-assist-v1.19</code>",
    1,
    "anest foot-note",
)
txt = rep(
    txt,
    '<script src="../../core/ra-scribe-1.0.js"></script>',
    '<script src="../../core/ra-scribe-1.1.js"></script>',
    1,
    "anest scribe js src",
)
txt = rep(txt, 'version: "1.18",', 'version: "1.19",', 1, "anest ANEST_CFG.version")
txt = rep(txt, 'cacheName: "anest-assist-v1.18",', 'cacheName: "anest-assist-v1.19",', 1, "anest ANEST_CFG.cacheName")

txt = rep(
    txt,
    "  async function callBridgeAI({ systemText, userParts, maxTokens = 2048 }) {\n"
    '    if (!RAC) raNeedCore();\n'
    "    ({ systemText, userParts } = aiGuard({ systemText, userParts })); /* v1.5: único punto de salida (ra-estricto); conserva inlineData */\n"
    '    const url = RAC.bridge.normalizeUrl(lsGet("proxy_url", ""));\n'
    '    const token = lsGet("proxy_token", "").trim();\n'
    '    if (!url || !token) throw new Error("Configura URL HTTPS y Token del puente en ⚙ Ajustes.");\n'
    '    if (!/^https:\\/\\/|^http:\\/\\/(localhost|127\\.0\\.0\\.1)/i.test(url)) throw new Error("La URL del puente debe ser HTTPS.");\n\n'
    "    const payload = {\n"
    "      specialty: ANEST_CFG.specialty,\n"
    "      systemInstruction: { parts: [{ text: systemText }] },\n"
    '      contents: [{ role: "user", parts: userParts }],\n'
    "      generationConfig: { maxOutputTokens: maxTokens, temperature: 0.2 }\n"
    "    };\n"
    "    const ctrl = new AbortController();\n"
    "    const tOut = setTimeout(() => ctrl.abort(), 45000);\n"
    "    try {\n"
    "      const resp = await fetch(url, {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-TyO-Token"] }),\n'
    "        body: JSON.stringify(payload),\n"
    "        signal: ctrl.signal\n"
    "      });\n"
    "      const data = await resp.json().catch(() => ({}));\n"
    "      if (!resp.ok) throw new Error(data.error || `Error puente HTTP ${resp.status}`);\n"
    '      const text = RAC.bridge.text(data, { order: "candidates", parts: "first", textFallback: false });\n'
    '      if (!text) throw new Error("Respuesta vacía del puente IA.");\n'
    "      return text;\n"
    "    } finally { clearTimeout(tOut); }\n"
    "  }",
    "  async function callBridgeAI({ systemText, userParts, maxTokens = 2048, signal }) {\n"
    '    if (!RAC) raNeedCore();\n'
    "    ({ systemText, userParts } = aiGuard({ systemText, userParts })); /* v1.5: único punto de salida (ra-estricto); conserva inlineData */\n"
    '    const url = RAC.bridge.normalizeUrl(lsGet("proxy_url", ""));\n'
    '    const token = lsGet("proxy_token", "").trim();\n'
    '    if (!url || !token) throw new Error("Configura URL HTTPS y Token del puente en ⚙ Ajustes.");\n'
    '    if (!/^https:\\/\\/|^http:\\/\\/(localhost|127\\.0\\.0\\.1)/i.test(url)) throw new Error("La URL del puente debe ser HTTPS.");\n\n'
    "    const payload = {\n"
    "      specialty: ANEST_CFG.specialty,\n"
    "      systemInstruction: { parts: [{ text: systemText }] },\n"
    '      contents: [{ role: "user", parts: userParts }],\n'
    "      generationConfig: { maxOutputTokens: maxTokens, temperature: 0.2 }\n"
    "    };\n"
    "    const ctrl = new AbortController();\n"
    "    const onExtAbort = () => ctrl.abort();\n"
    "    if (signal) {\n"
    "      if (signal.aborted) ctrl.abort();\n"
    '      else signal.addEventListener("abort", onExtAbort, { once: true });\n'
    "    }\n"
    "    const tOut = setTimeout(() => ctrl.abort(), 45000);\n"
    "    try {\n"
    "      const resp = await fetch(url, {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-TyO-Token"] }),\n'
    "        body: JSON.stringify(payload),\n"
    "        signal: ctrl.signal\n"
    "      });\n"
    "      const data = await resp.json().catch(() => ({}));\n"
    "      if (!resp.ok) throw new Error(data.error || `Error puente HTTP ${resp.status}`);\n"
    '      const text = RAC.bridge.text(data, { order: "candidates", parts: "first", textFallback: false });\n'
    '      if (!text) throw new Error("Respuesta vacía del puente IA.");\n'
    "      return text;\n"
    '    } finally { clearTimeout(tOut); if (signal) signal.removeEventListener("abort", onExtAbort); }\n'
    "  }",
    1,
    "anest callBridgeAI signal",
)

txt = rep(txt, "ROL · 78 PRUEBAS", "ROL · 84 PRUEBAS", 1, "anest tab5 comment")
txt = rep(txt, "PRODID:-//Anest Assist v1.18//ES-MX//EN", "PRODID:-//Anest Assist v1.19//ES-MX//EN", 1, "anest ics PRODID")
txt = rep(
    txt,
    "BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (78 PRUEBAS)",
    "BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (84 PRUEBAS)",
    1,
    "anest selftest comment",
)
txt = rep(
    txt,
    't("01. CACHE_NAME === \'anest-assist-v1.18\'", ANEST_CFG.cacheName === "anest-assist-v1.18");',
    't("01. CACHE_NAME === \'anest-assist-v1.19\'", ANEST_CFG.cacheName === "anest-assist-v1.19");',
    1,
    "anest test 01",
)
txt = rep(
    txt,
    'ANEST_CFG.version === "1.18");',
    'ANEST_CFG.version === "1.19");',
    1,
    "anest test 46 version",
)

txt = rep(
    txt,
    '    t("80. v1.18 Escriba E3: raScribeWrite(\'sv:ta\', ..., \'insertar\') protege TA previa y \'reemplazar\' actualiza", (function () {\n'
    '      const ed = $("nota-editor"), prev = ed.value;\n'
    "      try {\n"
    '        ed.value = "TA 118/74, FC 72";\n'
    '        raScribeWrite("sv:ta", "100/60", "insertar");\n'
    '        const kept = ed.value.includes("118/74") && !ed.value.includes("100/60");\n'
    '        raScribeWrite("sv:ta", "100/60", "reemplazar");\n'
    '        const repOk = ed.value.includes("100/60") && !ed.value.includes("118/74");\n'
    "        return kept && repOk;\n"
    "      } finally { ed.value = prev; }\n"
    "    })());\n"
    "    return res;",
    '    t("80. v1.18 Escriba E3: raScribeWrite(\'sv:ta\', ..., \'insertar\') protege TA previa y \'reemplazar\' actualiza", (function () {\n'
    '      const ed = $("nota-editor"), prev = ed.value;\n'
    "      try {\n"
    '        ed.value = "TA 118/74, FC 72";\n'
    '        raScribeWrite("sv:ta", "100/60", "insertar");\n'
    '        const kept = ed.value.includes("118/74") && !ed.value.includes("100/60");\n'
    '        raScribeWrite("sv:ta", "100/60", "reemplazar");\n'
    '        const repOk = ed.value.includes("100/60") && !ed.value.includes("118/74");\n'
    "        return kept && repOk;\n"
    "      } finally { ed.value = prev; }\n"
    "    })());\n"
    '    t("81. v1.19 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", (function () {\n'
    '      if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribeCtrl) return false;\n'
    "      const r = RAScribe.selfTest(RAC);\n"
    "      if (r.length !== 18 || !r.every((x) => x.pass)) return false;\n"
    "      try {\n"
    "        raScribeCtrl.open();\n"
    '        const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));\n'
    '        const noRec0 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    "        if (bAudio) bAudio.click();\n"
    '        const box = document.querySelector(".ras-consent-box");\n'
    '        const hasConsent = !!box && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");\n'
    '        const noRec1 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    '        const bCan = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => x.textContent === "Cancelar");\n'
    "        if (bCan) bCan.click();\n"
    "        return !!bAudio && noRec0 && hasConsent && noRec1;\n"
    "      } finally { raScribeCtrl.close(); }\n"
    "    })());\n"
    '    t("82. v1.19 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", (function () {\n'
    '      const okW = RAScribe.validateTranscribeResponse({ text: "vía aérea difícil", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '      const badG = RAScribe.validateTranscribeResponse({ text: "vía aérea difícil", model: "gemini-2.5-flash" }).ok === false;\n'
    '      const badE = RAScribe.validateTranscribeResponse({ text: "vía aérea difícil", model: "" }).ok === false;\n'
    '      const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "anest", 0, 1);\n'
    '      return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "anest";\n'
    "    })());\n"
    '    t("83. v1.19 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir TA y true al reemplazar", (function () {\n'
    '      const ed = $("nota-editor"), prev = ed.value;\n'
    "      try {\n"
    '        ed.value = "TA 124/78";\n'
    '        const refused = raScribeWrite("sv:ta", "100/60", "insertar") === false && ed.value.includes("124/78");\n'
    '        const accepted = raScribeWrite("sv:ta", "100/60", "reemplazar") === true && ed.value.includes("100/60");\n'
    '        const emptyRef = raScribeWrite("sv:ta", "", "reemplazar") === false;\n'
    "        return refused && accepted && emptyRef;\n"
    "      } finally { ed.value = prev; }\n"
    "    })());\n"
    '    t("84. v1.19 Escriba 1.1: buildRequest sin audio/inlineData, callBridgeAI propaga AbortController.signal y purge limpia sin localStorage audio", (function () {\n'
    '      const br = RAScribe.buildRequest("Consentimiento verbal: sí. ASA II", { adapter: ANEST_SCRIBE_ADAPTER, core: RAC });\n'
    "      const brJson = JSON.stringify(br);\n"
    "      const ac = new AbortController();\n"
    "      const realFetch = window.fetch;\n"
    '      const sUrl = localStorage.getItem("ra_v1_proxy_url"), sTok = localStorage.getItem("ra_v1_proxy_token"), sMode = localStorage.getItem("ra_v1_conn_mode");\n'
    '      const oUrl = localStorage.getItem(ANEST_CFG.prefix + "proxy_url"), oTok = localStorage.getItem(ANEST_CFG.prefix + "proxy_token");\n'
    "      let gotSig = null;\n"
    "      try {\n"
    '        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");\n'
    '        localStorage.setItem("ra_v1_proxy_token", "tok-prueba-1234567890");\n'
    '        window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '        callBridgeAI({ systemText: "Anestesia", userParts: [{ text: "ASA II" }], signal: ac.signal }).catch(() => {});\n'
    "        ac.abort();\n"
    "      } finally {\n"
    "        window.fetch = realFetch;\n"
    '        if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);\n'
    '        if (sTok === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", sTok);\n'
    '        if (sMode === null) localStorage.removeItem("ra_v1_conn_mode"); else localStorage.setItem("ra_v1_conn_mode", sMode);\n'
    '        if (oUrl === null) localStorage.removeItem(ANEST_CFG.prefix + "proxy_url"); else localStorage.setItem(ANEST_CFG.prefix + "proxy_url", oUrl);\n'
    '        if (oTok === null) localStorage.removeItem(ANEST_CFG.prefix + "proxy_token"); else localStorage.setItem(ANEST_CFG.prefix + "proxy_token", oTok);\n'
    "      }\n"
    "      raScribePurge();\n"
    '      const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);\n'
    '      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && !!gotSig && gotSig.aborted === true && noAudioLs;\n'
    "    })());\n"
    "    return res;",
    1,
    "anest selftests 81-84",
)

txt = rep(
    txt,
    "  function raScribeWrite(id, texto, modo) {\n"
    "    if (!id) return;\n"
    '    const val = String(texto || "").trim();\n'
    "    if (!val) return;\n"
    '    if (id.startsWith("sv:")) {\n'
    "      const k = id.slice(3);\n"
    '      const ed = $("nota-editor");\n'
    "      if (!ed) return;\n"
    '      const cur = String(ed.value || "").trim();\n'
    "      const re = anestSvRegex(k);\n"
    '      if (re.test(cur) && modo !== "reemplazar") return;\n'
    '      const entry = (ANEST_SV_LABELS[k] || k) + " " + val;\n'
    '      if (re.test(cur) && modo === "reemplazar") {\n'
    "        ed.value = cur.replace(re, (full) => {\n"
    "          const lead = full.charAt(0);\n"
    '          return (lead === "," || lead === ";" || lead === " " || lead === "\\n") ? (lead + entry) : entry;\n'
    "        });\n"
    "      } else if (!re.test(cur)) {\n"
    '        ed.value = cur ? (cur + "\\nSIGNOS VITALES: " + entry) : ("SIGNOS VITALES: " + entry);\n'
    "      }\n"
    "      return;\n"
    "    }\n"
    "    const el = $(id);\n"
    "    if (!el) return;\n"
    '    const prev = String(el.value || "").trim();\n'
    '    if (modo === "reemplazar" || !prev) {\n'
    "      el.value = val;\n"
    "    } else if (!prev.includes(val)) {\n"
    '      el.value = prev + "\\n" + val;\n'
    "    }\n"
    "  }",
    "  function raScribeWrite(id, texto, modo) {\n"
    "    if (!id) return false;\n"
    '    const val = String(texto || "").trim();\n'
    "    if (!val) return false;\n"
    '    if (id.startsWith("sv:")) {\n'
    "      const k = id.slice(3);\n"
    '      const ed = $("nota-editor");\n'
    "      if (!ed) return false;\n"
    '      const cur = String(ed.value || "").trim();\n'
    "      const re = anestSvRegex(k);\n"
    '      if (re.test(cur) && modo !== "reemplazar") return false;\n'
    '      const entry = (ANEST_SV_LABELS[k] || k) + " " + val;\n'
    '      if (re.test(cur) && modo === "reemplazar") {\n'
    "        ed.value = cur.replace(re, (full) => {\n"
    "          const lead = full.charAt(0);\n"
    '          return (lead === "," || lead === ";" || lead === " " || lead === "\\n") ? (lead + entry) : entry;\n'
    "        });\n"
    "        return true;\n"
    "      } else if (!re.test(cur)) {\n"
    '        ed.value = cur ? (cur + "\\nSIGNOS VITALES: " + entry) : ("SIGNOS VITALES: " + entry);\n'
    "        return true;\n"
    "      }\n"
    "      return false;\n"
    "    }\n"
    "    const el = $(id);\n"
    "    if (!el) return false;\n"
    '    const prev = String(el.value || "").trim();\n'
    '    if (modo === "reemplazar" || !prev) {\n'
    "      el.value = val;\n"
    "      return true;\n"
    "    } else if (!prev.includes(val)) {\n"
    '      el.value = prev + "\\n" + val;\n'
    "      return true;\n"
    "    }\n"
    "    return false;\n"
    "  }",
    1,
    "anest raScribeWrite boolean",
)

txt = rep(
    txt,
    "        readField: raScribeRead,\n"
    "        writeField: raScribeWrite,\n"
    "        addPendientes: raScribeAddPend,\n"
    '        send: (body) => Promise.race([callBridgeAI({ systemText: body.systemInstruction, userParts: [{ text: body.prompt }], maxTokens: 2048 }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    "        readField: raScribeRead,\n"
    "        writeField: raScribeWrite,\n"
    "        addPendientes: raScribeAddPend,\n"
    "        audio: { enabled: true },\n"
    "        transcribe: raScribeTranscribe,\n"
    '        send: (body, extra) => Promise.race([callBridgeAI({ systemText: body.systemInstruction, userParts: [{ text: body.prompt }], maxTokens: 2048, signal: extra && extra.signal }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "anest RAScribe.mount audio + signal",
)

txt = rep(
    txt,
    "  function raScribePurge() {",
    "  async function raScribeTranscribe(req, extra) {\n"
    "    if (!RAC) raNeedCore();\n"
    '    const url = RAC.bridge.normalizeUrl(lsGet("proxy_url", ""));\n'
    '    const token = lsGet("proxy_token", "").trim();\n'
    '    if (!url || !token) throw new Error("Configura URL HTTPS y Token del puente en ⚙ Ajustes.");\n'
    '    if (!/^https:\\/\\/|^http:\\/\\/(localhost|127\\.0\\.0\\.1)/i.test(url)) throw new Error("La URL del puente debe ser HTTPS.");\n'
    "    const fOpts = {\n"
    '      method: "POST",\n'
    '      headers: RAC.bridge.headers(token, { tokenHeaders: ["X-TyO-Token"] }),\n'
    "      body: JSON.stringify({\n"
    "        specialty: ANEST_CFG.specialty,\n"
    '        task: "transcribir",\n'
    "        audioBase64: req.audioBase64,\n"
    "        mimeType: req.mimeType,\n"
    "        chunkIndex: req.chunkIndex,\n"
    "        chunkTotal: req.chunkTotal\n"
    "      })\n"
    "    };\n"
    "    if (extra && extra.signal) fOpts.signal = extra.signal;\n"
    "    const resp = await fetch(url, fOpts);\n"
    "    const data = await resp.json().catch(() => ({}));\n"
    '    if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || `Error puente HTTP ${resp.status}`);\n'
    '    return { text: String(data.text || ""), model: String(data.model || data.provider || "") };\n'
    "  }\n"
    "  function raScribePurge() {",
    1,
    "anest raScribeTranscribe helper",
)

wr(str(p), eol(raw, txt))

# 2) apps/anest/sw.js -> v1.19 + ra-scribe-1.1
sw_p = ROOT / "apps" / "anest" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Anest Assist v1.18", "Anest Assist v1.19", 1, "anest sw comment")
sw = rep(sw, 'const CACHE_NAME = "anest-assist-v1.18";', 'const CACHE_NAME = "anest-assist-v1.19";', 1, "anest sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "anest sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "anest sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: anest v1.19 patched")
