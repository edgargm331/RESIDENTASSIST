import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/tyo/index.html -> v74 (conserva intacto el contrato callGemini / puente v31)
p = ROOT / "apps" / "tyo" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(
    txt,
    '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />',
    '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
    1,
    "tyo scribe css link",
)
txt = rep(
    txt,
    '<div class="foot-name">TyO Assist · <span id="foot-version">v73 Intuitiva</span> · Guardia Traumatología y Ortopedia</div>',
    '<div class="foot-name">TyO Assist · <span id="foot-version">v74 Intuitiva</span> · Guardia Traumatología y Ortopedia</div>',
    1,
    "tyo footer",
)
txt = rep(
    txt,
    '<h3 id="cfg-title">Ajustes <span class="ver-chip">v73</span></h3>',
    '<h3 id="cfg-title">Ajustes <span class="ver-chip">v74</span></h3>',
    1,
    "tyo settings title",
)
txt = rep(
    txt,
    "<h4>Autodiagnóstico determinístico (94 pruebas)</h4>",
    "<h4>Autodiagnóstico determinístico (100 pruebas)</h4>",
    1,
    "tyo selftest h4",
)
txt = rep(
    txt,
    '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (94)</button>',
    '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (100)</button>',
    1,
    "tyo selftest btn",
)
txt = rep(
    txt,
    '<script src="../../core/ra-scribe-1.0.js"></script>',
    '<script src="../../core/ra-scribe-1.1.js"></script>',
    1,
    "tyo scribe js src",
)
txt = rep(txt, '      version: "73",\n      versionLabel: "v73 Intuitiva",', '      version: "74",\n      versionLabel: "v74 Intuitiva",', 1, "tyo TYO_CONFIG")

txt = rep(
    txt,
    "        const gemDirect = /^https:\\/\\/generativelanguage\\.googleapis\\.com\\//.test(reqSpec.url);\n"
    "        const controller = new AbortController();\n"
    "        const timer = setTimeout(() => controller.abort(), gemDirect ? gemSpeedDefs().timeoutMs : 45000);\n"
    "        try {\n"
    "          const resp = await fetch(reqSpec.url, {\n"
    '            method: "POST",\n'
    "            headers: reqSpec.headers,\n"
    "            body: JSON.stringify(gemDirect ? gemDirectBody(reqSpec.body, model, !!opts._noThink, !!opts.deep) : reqSpec.body),\n"
    "            signal: controller.signal\n"
    "          });\n"
    "          if (!resp.ok) {\n"
    "            const errTxt = await resp.text();\n"
    "            if (/^https:\\/\\/generativelanguage\\.googleapis\\.com\\//.test(reqSpec.url)) throw gemDirectError(resp.status, errTxt, model);\n"
    '            throw new Error("Error API (" + resp.status + "): " + errTxt.slice(0, 160));\n'
    "          }\n"
    "          const data = await resp.json();\n"
    "          const candidate = data && data.candidates && data.candidates[0];\n"
    "          const text = candidate && candidate.content && candidate.content.parts && candidate.content.parts[0] && candidate.content.parts[0].text;\n"
    "          if (!text) {\n"
    '            const reason = candidate && candidate.finishReason ? " (" + candidate.finishReason + ")" : "";\n'
    '            throw new Error("Respuesta vacía del modelo" + reason + ".");\n'
    "          }\n"
    "          return text;\n"
    "        } catch (e) {\n"
    '          if (e && e.name === "AbortError") {\n'
    '            throw new Error(gemDirect ? gemTimeoutText() : "Tiempo de espera agotado (45 s). Revisa tu señal/Wi-Fi e intenta nuevamente.");\n'
    "          }\n"
    "          throw e;\n"
    "        } finally {\n"
    "          clearTimeout(timer);\n"
    "        }",
    "        const gemDirect = /^https:\\/\\/generativelanguage\\.googleapis\\.com\\//.test(reqSpec.url);\n"
    "        const controller = new AbortController();\n"
    "        const onExtAbort = () => controller.abort();\n"
    "        if (opts.signal) {\n"
    "          if (opts.signal.aborted) controller.abort();\n"
    '          else opts.signal.addEventListener("abort", onExtAbort, { once: true });\n'
    "        }\n"
    "        const timer = setTimeout(() => controller.abort(), gemDirect ? gemSpeedDefs().timeoutMs : 45000);\n"
    "        try {\n"
    "          const resp = await fetch(reqSpec.url, {\n"
    '            method: "POST",\n'
    "            headers: reqSpec.headers,\n"
    "            body: JSON.stringify(gemDirect ? gemDirectBody(reqSpec.body, model, !!opts._noThink, !!opts.deep) : reqSpec.body),\n"
    "            signal: controller.signal\n"
    "          });\n"
    "          if (!resp.ok) {\n"
    "            const errTxt = await resp.text();\n"
    "            if (/^https:\\/\\/generativelanguage\\.googleapis\\.com\\//.test(reqSpec.url)) throw gemDirectError(resp.status, errTxt, model);\n"
    '            throw new Error("Error API (" + resp.status + "): " + errTxt.slice(0, 160));\n'
    "          }\n"
    "          const data = await resp.json();\n"
    "          const candidate = data && data.candidates && data.candidates[0];\n"
    "          const text = candidate && candidate.content && candidate.content.parts && candidate.content.parts[0] && candidate.content.parts[0].text;\n"
    "          if (!text) {\n"
    '            const reason = candidate && candidate.finishReason ? " (" + candidate.finishReason + ")" : "";\n'
    '            throw new Error("Respuesta vacía del modelo" + reason + ".");\n'
    "          }\n"
    "          return text;\n"
    "        } catch (e) {\n"
    '          if (e && e.name === "AbortError") {\n'
    '            throw new Error(gemDirect ? gemTimeoutText() : "Tiempo de espera agotado (45 s). Revisa tu señal/Wi-Fi e intenta nuevamente.");\n'
    "          }\n"
    "          throw e;\n"
    "        } finally {\n"
    "          clearTimeout(timer);\n"
    '          if (opts.signal) opts.signal.removeEventListener("abort", onExtAbort);\n'
    "        }",
    1,
    "tyo callGeminiOnce signal forwarding",
)

txt = rep(
    txt,
    '        addTest("96. v73 Escriba E3: raScribeWrite(\'nv-ta\', ..., \'insertar\') protege TA previa", ok96, det96);\n\n'
    "        const passed = tests.filter((t) => t.ok).length;",
    '        addTest("96. v73 Escriba E3: raScribeWrite(\'nv-ta\', ..., \'insertar\') protege TA previa", ok96, det96);\n\n'
    '        let ok97 = false, det97 = "";\n'
    "        try {\n"
    '          const core = window.RACore;\n'
    '          const rCore = window.RAScribe && core ? RAScribe.selfTest(core) : [];\n'
    '          const coreOk = rCore.length === 18 && rCore.every((x) => x.pass);\n'
    "          raScribeCtrl.open();\n"
    '          const bAudio97 = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));\n'
    '          const noRec0 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    "          if (bAudio97) bAudio97.click();\n"
    '          const box97 = document.querySelector(".ras-consent-box");\n'
    '          const hasConsent = !!box97 && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");\n'
    '          const noRec1 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    '          const bCan97 = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => x.textContent === "Cancelar");\n'
    "          if (bCan97) bCan97.click();\n"
    '          ok97 = !!(window.RAScribe && RAScribe.version === "1.1.0" && raScribeCtrl && coreOk && bAudio97 && noRec0 && hasConsent && noRec1);\n'
    '          det97 = "ver=" + (window.RAScribe && RAScribe.version) + " core=" + rCore.length + " consent=" + hasConsent;\n'
    '        } catch (e) { det97 = "Error: " + e.message; }\n'
    "        finally { try { raScribeCtrl.close(); } catch (_) {} }\n"
    '        addTest("97. v74 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", ok97, det97);\n\n'
    "        const okW98 = RAScribe.validateTranscribeResponse({ text: \"fractura distal de radio\", model: \"@cf/openai/whisper-large-v3-turbo\" }).ok === true;\n"
    "        const badG98 = RAScribe.validateTranscribeResponse({ text: \"fractura distal de radio\", model: \"gemini-2.5-flash\" }).ok === false;\n"
    "        const badE98 = RAScribe.validateTranscribeResponse({ text: \"fractura distal de radio\", model: \"\" }).ok === false;\n"
    '        const tr98 = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "tyo", 0, 1);\n'
    '        addTest("98. v74 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", okW98 && badG98 && badE98 && tr98.task === "transcribir" && tr98.specialty === "tyo", "task=" + tr98.task);\n\n'
    '        const pTa99 = $("nv-ta").value;\n'
    '        let ok99 = false, det99 = "";\n'
    "        try {\n"
    '          $("nv-ta").value = "128/78";\n'
    '          const ref99 = raScribeWrite("nv-ta", "100/60", "insertar") === false && $("nv-ta").value === "128/78";\n'
    '          const acc99 = raScribeWrite("nv-ta", "100/60", "reemplazar") === true && $("nv-ta").value === "100/60";\n'
    '          const empty99 = raScribeWrite("nv-ta", "", "reemplazar") === false;\n'
    "          ok99 = ref99 && acc99 && empty99;\n"
    '          det99 = "ref=" + ref99 + " acc=" + acc99 + " empty=" + empty99;\n'
    '        } catch (e) { det99 = "Error: " + e.message; }\n'
    '        finally { $("nv-ta").value = pTa99; }\n'
    '        addTest("99. v74 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al reemplazar", ok99, det99);\n\n'
    '        const br100 = RAScribe.buildRequest("Consentimiento verbal: sí. Fx radio distal", { adapter: TYO_SCRIBE_ADAPTER, core: window.RACore });\n'
    "        const brJson100 = JSON.stringify(br100);\n"
    "        const ac100 = new AbortController();\n"
    "        const realFetch100 = window.fetch;\n"
    '        const pMode = localStorage.getItem("tyo_conn_mode"), pRaMode = localStorage.getItem("ra_v1_conn_mode");\n'
    '        const pUrl = localStorage.getItem("tyo_proxy_url"), pTok = localStorage.getItem("tyo_proxy_token");\n'
    "        let gotSig100 = null;\n"
    "        try {\n"
    '          localStorage.setItem("tyo_conn_mode", "proxy");\n'
    '          localStorage.setItem("ra_v1_conn_mode", "proxy");\n'
    '          localStorage.setItem("tyo_proxy_url", "https://puente.invalid/ai");\n'
    '          localStorage.setItem("tyo_proxy_token", "tok-prueba-1234567890");\n'
    '          window.fetch = (_u, o) => { gotSig100 = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '          callGemini([{ text: "Fx radio distal" }], { signal: ac100.signal }).catch(() => {});\n'
    "          ac100.abort();\n"
    "        } finally {\n"
    "          window.fetch = realFetch100;\n"
    '          if (pMode === null) localStorage.removeItem("tyo_conn_mode"); else localStorage.setItem("tyo_conn_mode", pMode);\n'
    '          if (pRaMode === null) localStorage.removeItem("ra_v1_conn_mode"); else localStorage.setItem("ra_v1_conn_mode", pRaMode);\n'
    '          if (pUrl === null) localStorage.removeItem("tyo_proxy_url"); else localStorage.setItem("tyo_proxy_url", pUrl);\n'
    '          if (pTok === null) localStorage.removeItem("tyo_proxy_token"); else localStorage.setItem("tyo_proxy_token", pTok);\n'
    "        }\n"
    "        raScribePurge();\n"
    '        const noAudioLs100 = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);\n'
    '        addTest("100. v74 Escriba 1.1: buildRequest sin audio/inlineData, callGemini propaga AbortController.signal y purge limpia sin localStorage audio", br100.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson100) && !!gotSig100 && gotSig100.aborted === true && noAudioLs100, "sigAborted=" + Boolean(gotSig100 && gotSig100.aborted));\n\n'
    "        const passed = tests.filter((t) => t.ok).length;",
    1,
    "tyo selftests 97-100",
)

txt = rep(
    txt,
    "ESCRIBA CLÍNICO v1.0 (Fase E3 · Contrato puente TyO v31)",
    "ESCRIBA CLÍNICO v1.1 (audio con consentimiento · Contrato puente TyO v31)",
    1,
    "tyo escribe comment",
)

txt = rep(
    txt,
    "      function raScribeWrite(id, texto, modo) {\n"
    "        const el = $(id);\n"
    "        if (!el) return;\n"
    '        const val = String(texto || "").trim();\n'
    "        if (!val) return;\n"
    '        const prev = String(el.value || "").trim();\n'
    "        if (TYO_SV_FIELDS.has(id)) {\n"
    '          if (prev && modo !== "reemplazar") return;\n'
    '          el.value = id === "nv-ta" ? val : (val.match(/-?\\d+(?:\\.\\d+)?/) ? val.match(/-?\\d+(?:\\.\\d+)?/)[0] : val);\n'
    "          return;\n"
    "        }\n"
    '        if (modo === "reemplazar" || !prev) {\n'
    "          el.value = val;\n"
    "        } else if (!prev.includes(val)) {\n"
    '          el.value = prev + "\\n" + val;\n'
    "        }\n"
    '        if (id === "nota-input") {\n'
    "          try { updateNotaInputMeta(); } catch (_) {}\n"
    "        }\n"
    "      }",
    "      function raScribeWrite(id, texto, modo) {\n"
    "        const el = $(id);\n"
    "        if (!el) return false;\n"
    '        const val = String(texto || "").trim();\n'
    "        if (!val) return false;\n"
    '        const prev = String(el.value || "").trim();\n'
    "        if (TYO_SV_FIELDS.has(id)) {\n"
    '          if (prev && modo !== "reemplazar") return false;\n'
    '          el.value = id === "nv-ta" ? val : (val.match(/-?\\d+(?:\\.\\d+)?/) ? val.match(/-?\\d+(?:\\.\\d+)?/)[0] : val);\n'
    "          return true;\n"
    "        }\n"
    '        if (modo === "reemplazar" || !prev) {\n'
    "          el.value = val;\n"
    '          if (id === "nota-input") {\n'
    "            try { updateNotaInputMeta(); } catch (_) {}\n"
    "          }\n"
    "          return true;\n"
    "        } else if (!prev.includes(val)) {\n"
    '          el.value = prev + "\\n" + val;\n'
    '          if (id === "nota-input") {\n'
    "            try { updateNotaInputMeta(); } catch (_) {}\n"
    "          }\n"
    "          return true;\n"
    "        }\n"
    "        return false;\n"
    "      }",
    1,
    "tyo raScribeWrite boolean",
)

txt = rep(
    txt,
    "      function raScribePurge() {",
    "      async function raScribeTranscribe(req, extra) {\n"
    '        if (getSavedConnectionMode() !== "proxy") {\n'
    '          throw new Error("La transcripción de audio requiere Puente Cloudflare (Whisper); nunca envía audio directo a Gemini.");\n'
    "        }\n"
    '        const check = validateProxyUrl(localStorage.getItem("tyo_proxy_url") || "");\n'
    '        if (!check.ok) throw new Error(check.reason || "Configura la URL de tu Puente Cloudflare en Ajustes.");\n'
    '        const token = (localStorage.getItem("tyo_proxy_token") || "").trim();\n'
    '        const headers = { "Content-Type": "application/json" };\n'
    '        if (token) headers["X-TyO-Token"] = token;\n'
    "        const fOpts = {\n"
    '          method: "POST",\n'
    "          headers,\n"
    "          body: JSON.stringify({\n"
    '            specialty: "tyo",\n'
    '            task: "transcribir",\n'
    "            audioBase64: req.audioBase64,\n"
    "            mimeType: req.mimeType,\n"
    "            chunkIndex: req.chunkIndex,\n"
    "            chunkTotal: req.chunkTotal\n"
    "          })\n"
    "        };\n"
    "        if (extra && extra.signal) fOpts.signal = extra.signal;\n"
    "        const resp = await fetch(check.url, fOpts);\n"
    "        const data = await resp.json().catch(() => ({}));\n"
    '        if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || ("HTTP " + resp.status));\n'
    '        return { text: String(data.text || ""), model: String(data.model || data.provider || "") };\n'
    "      }\n"
    "      function raScribePurge() {",
    1,
    "tyo raScribeTranscribe helper",
)

txt = rep(
    txt,
    "            readField: raScribeRead,\n"
    "            writeField: raScribeWrite,\n"
    "            addPendientes: raScribeAddPend,\n"
    '            send: (body) => Promise.race([callGemini([{ text: body.prompt }], { systemInstruction: body.systemInstruction }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    "            readField: raScribeRead,\n"
    "            writeField: raScribeWrite,\n"
    "            addPendientes: raScribeAddPend,\n"
    "            audio: { enabled: true },\n"
    "            transcribe: raScribeTranscribe,\n"
    '            send: (body, extra) => Promise.race([callGemini([{ text: body.prompt }], { systemInstruction: body.systemInstruction, signal: extra && extra.signal }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "tyo RAScribe.mount audio + signal",
)

wr(str(p), eol(raw, txt))

# 2) apps/tyo/sw.js -> v74 + ra-scribe-1.1
sw_p = ROOT / "apps" / "tyo" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, 'const CACHE_NAME = "tyo-assist-v73";', 'const CACHE_NAME = "tyo-assist-v74";', 1, "tyo sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "tyo sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "tyo sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: tyo v74 patched")
