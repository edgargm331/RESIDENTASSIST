import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/geri/index.html -> v1.18
p = ROOT / "apps" / "geri" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(
    txt,
    '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />',
    '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
    1,
    "geri scribe css link",
)
txt = rep(
    txt,
    "Geri Assist v1.17 · Arquitectura Base44 (Resident Assist)",
    "Geri Assist v1.18 · Arquitectura Base44 (Resident Assist)",
    1,
    "geri css comment",
)
txt = rep(
    txt,
    '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.17</span></h1>',
    '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.18</span></h1>',
    1,
    "geri header pill",
)
txt = rep(
    txt,
    '<p class="foot-name">Geri Assist v1.17 · Resident Assist (residentassist.app)</p>',
    '<p class="foot-name">Geri Assist v1.18 · Resident Assist (residentassist.app)</p>',
    1,
    "geri footer",
)
txt = rep(
    txt,
    "<h4>Autodiagnóstico Clínico Determinístico (67 pruebas)</h4>",
    "<h4>Autodiagnóstico Clínico Determinístico (73 pruebas)</h4>",
    1,
    "geri selftest h4",
)
txt = rep(
    txt,
    "Ejecutar 65 pruebas determinísticas",
    "Ejecutar 73 pruebas determinísticas",
    1,
    "geri selftest btn",
)
txt = rep(
    txt,
    '<script src="../../core/ra-scribe-1.0.js"></script>',
    '<script src="../../core/ra-scribe-1.1.js"></script>',
    1,
    "geri scribe js src",
)
txt = rep(txt, 'const RA_APP_VERSION = "1.17";', 'const RA_APP_VERSION = "1.18";', 1, "geri RA_APP_VERSION")

txt = rep(
    txt,
    "    async function callWorkerAI(payload) {\n"
    "      if (!RAC) raNeedCore();\n"
    "      payload = aiGuard(payload); /* v1.4: único punto de salida (ra-estricto); no toca imageBase64 */\n"
    "      const cfg = raAiGet();\n"
    "      const url = RAC.bridge.normalizeUrl(cfg.url);\n"
    '      const token = String(cfg.token || "").trim();\n'
    "      if (!url || !token) {\n"
    '        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");\n'
    "      }\n"
    '      const resp = await fetch(url + "/api/ai", {\n'
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" }),\n'
    '        body: JSON.stringify(Object.assign({ specialty: "geriatria" }, payload))\n'
    "      });",
    "    async function callWorkerAI(payload, opts) {\n"
    "      if (!RAC) raNeedCore();\n"
    "      payload = aiGuard(payload); /* v1.4: único punto de salida (ra-estricto); no toca imageBase64 */\n"
    "      const cfg = raAiGet();\n"
    "      const url = RAC.bridge.normalizeUrl(cfg.url);\n"
    '      const token = String(cfg.token || "").trim();\n'
    "      if (!url || !token) {\n"
    '        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");\n'
    "      }\n"
    "      const fOpts = {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" }),\n'
    '        body: JSON.stringify(Object.assign({ specialty: "geriatria" }, payload))\n'
    "      };\n"
    "      if (opts && opts.signal) fOpts.signal = opts.signal;\n"
    '      const resp = await fetch(url + "/api/ai", fOpts);',
    1,
    "geri callWorkerAI signal",
)

txt = rep(
    txt,
    '        ["69. v1.17 Escriba E3: raScribeWrite(\'n-ta\', ..., \'insertar\') protege TA previa y \'reemplazar\' la actualiza", () => {\n'
    '          const el = $("n-ta"), prev = el.value;\n'
    "          try {\n"
    '            el.value = "132/78";\n'
    '            raScribeWrite("n-ta", "110/70", "insertar");\n'
    '            const kept = el.value === "132/78";\n'
    '            raScribeWrite("n-ta", "110/70", "reemplazar");\n'
    '            const repOk = el.value === "110/70";\n'
    "            return kept && repOk;\n"
    "          } finally {\n"
    "            el.value = prev;\n"
    "          }\n"
    "        }]\n"
    "      ];",
    '        ["69. v1.17 Escriba E3: raScribeWrite(\'n-ta\', ..., \'insertar\') protege TA previa y \'reemplazar\' la actualiza", () => {\n'
    '          const el = $("n-ta"), prev = el.value;\n'
    "          try {\n"
    '            el.value = "132/78";\n'
    '            raScribeWrite("n-ta", "110/70", "insertar");\n'
    '            const kept = el.value === "132/78";\n'
    '            raScribeWrite("n-ta", "110/70", "reemplazar");\n'
    '            const repOk = el.value === "110/70";\n'
    "            return kept && repOk;\n"
    "          } finally {\n"
    "            el.value = prev;\n"
    "          }\n"
    "        }],\n"
    '        ["70. v1.18 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", () => {\n'
    '          if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribeCtrl) return false;\n'
    "          const r = RAScribe.selfTest(RAC);\n"
    "          if (r.length !== 18 || !r.every((x) => x.pass)) return false;\n"
    "          try {\n"
    "            raScribeCtrl.open();\n"
    '            const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));\n'
    '            const noRec0 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    "            if (bAudio) bAudio.click();\n"
    '            const box = document.querySelector(".ras-consent-box");\n'
    '            const hasConsent = !!box && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");\n'
    '            const noRec1 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    '            const bCan = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => x.textContent === "Cancelar");\n'
    "            if (bCan) bCan.click();\n"
    "            return !!bAudio && noRec0 && hasConsent && noRec1;\n"
    "          } finally { raScribeCtrl.close(); }\n"
    "        }],\n"
    '        ["71. v1.18 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {\n'
    '          const okW = RAScribe.validateTranscribeResponse({ text: "Barthel 80/100", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '          const badG = RAScribe.validateTranscribeResponse({ text: "Barthel 80/100", model: "gemini-2.5-flash" }).ok === false;\n'
    '          const badE = RAScribe.validateTranscribeResponse({ text: "Barthel 80/100", model: "" }).ok === false;\n'
    '          const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "geriatria", 0, 1);\n'
    '          return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "geriatria";\n'
    "        }],\n"
    '        ["72. v1.18 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al reemplazar", () => {\n'
    '          const el = $("n-ta"), prev = el.value;\n'
    "          try {\n"
    '            el.value = "132/78";\n'
    '            const refused = raScribeWrite("n-ta", "110/70", "insertar") === false && el.value === "132/78";\n'
    '            const accepted = raScribeWrite("n-ta", "110/70", "reemplazar") === true && el.value === "110/70";\n'
    '            const emptyRef = raScribeWrite("n-ta", "", "reemplazar") === false;\n'
    "            return refused && accepted && emptyRef;\n"
    "          } finally { el.value = prev; }\n"
    "        }],\n"
    '        ["73. v1.18 Escriba 1.1: buildRequest sin audio/inlineData, callWorkerAI pasa AbortController.signal y purge limpia sin localStorage audio", () => {\n'
    '          const br = RAScribe.buildRequest("Consentimiento verbal: sí. Barthel 80", { adapter: GERI_SCRIBE_ADAPTER, core: RAC });\n'
    "          const brJson = JSON.stringify(br);\n"
    "          const ac = new AbortController();\n"
    "          const realFetch = window.fetch;\n"
    '          const sUrl = localStorage.getItem("ra_v1_proxy_url"), sTok = localStorage.getItem("ra_v1_proxy_token");\n'
    "          let gotSig = null;\n"
    "          try {\n"
    '            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");\n'
    '            localStorage.setItem("ra_v1_proxy_token", "tok-prueba-1234567890");\n'
    '            window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '            callWorkerAI({ prompt: "Barthel 80" }, { signal: ac.signal }).catch(() => {});\n'
    "          } finally {\n"
    "            window.fetch = realFetch;\n"
    '            if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);\n'
    '            if (sTok === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", sTok);\n'
    "          }\n"
    "          raScribePurge();\n"
    '          const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);\n'
    '          return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;\n'
    "        }]\n"
    "      ];",
    1,
    "geri selftests 70-73",
)

txt = rep(txt, "// 14B. ESCRIBA CLINICO v1.0 (Fase E3)", "// 14B. ESCRIBA CLINICO v1.1 (audio con consentimiento)", 1, "geri 14B comment")

txt = rep(
    txt,
    "    function raScribeWrite(id, texto, modo) {\n"
    "      const el = $(id);\n"
    "      if (!el) return;\n"
    '      const val = String(texto || "").trim();\n'
    "      if (!val) return;\n"
    '      const prev = String(el.value || "").trim();\n'
    "      if (GERI_SV_FIELDS.has(id)) {\n"
    '        if (prev && modo !== "reemplazar") return;\n'
    "        el.value = val;\n"
    "        return;\n"
    "      }\n"
    '      if (modo === "reemplazar" || !prev) {\n'
    "        el.value = val;\n"
    "      } else {\n"
    '        el.value = prev + "\\n" + val;\n'
    "      }\n"
    '      if (id === "nota-input") updateNotaInputMeta();\n'
    "    }",
    "    function raScribeWrite(id, texto, modo) {\n"
    "      const el = $(id);\n"
    "      if (!el) return false;\n"
    '      const val = String(texto || "").trim();\n'
    "      if (!val) return false;\n"
    '      const prev = String(el.value || "").trim();\n'
    "      if (GERI_SV_FIELDS.has(id)) {\n"
    '        if (prev && modo !== "reemplazar") return false;\n'
    "        el.value = val;\n"
    "        return true;\n"
    "      }\n"
    '      if (modo === "reemplazar" || !prev) {\n'
    "        el.value = val;\n"
    "      } else {\n"
    '        el.value = prev + "\\n" + val;\n'
    "      }\n"
    '      if (id === "nota-input") updateNotaInputMeta();\n'
    "      return true;\n"
    "    }",
    1,
    "geri raScribeWrite boolean",
)

txt = rep(
    txt,
    "    function raScribePurge() {",
    "    async function raScribeTranscribe(req, extra) {\n"
    "      if (!RAC) raNeedCore();\n"
    "      const cfg = raAiGet();\n"
    "      const url = RAC.bridge.normalizeUrl(cfg.url);\n"
    '      const token = String(cfg.token || "").trim();\n'
    "      if (!url || !token) {\n"
    '        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");\n'
    "      }\n"
    "      const fOpts = {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" }),\n'
    "        body: JSON.stringify({\n"
    '          specialty: "geriatria",\n'
    '          task: "transcribir",\n'
    "          audioBase64: req.audioBase64,\n"
    "          mimeType: req.mimeType,\n"
    "          chunkIndex: req.chunkIndex,\n"
    "          chunkTotal: req.chunkTotal\n"
    "        })\n"
    "      };\n"
    "      if (extra && extra.signal) fOpts.signal = extra.signal;\n"
    '      const resp = await fetch(url + "/api/ai", fOpts);\n'
    "      const data = await resp.json().catch(() => ({}));\n"
    '      if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || ("Error HTTP " + resp.status));\n'
    '      return { text: String(data.text || ""), model: String(data.model || data.provider || "") };\n'
    "    }\n"
    "    function raScribePurge() {",
    1,
    "geri raScribeTranscribe helper",
)

txt = rep(
    txt,
    "          readField: raScribeRead,\n"
    "          writeField: raScribeWrite,\n"
    "          addPendientes: raScribeAddPend,\n"
    '          send: (body) => Promise.race([callWorkerAI(body), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    "          readField: raScribeRead,\n"
    "          writeField: raScribeWrite,\n"
    "          addPendientes: raScribeAddPend,\n"
    "          audio: { enabled: true },\n"
    "          transcribe: raScribeTranscribe,\n"
    '          send: (body, extra) => Promise.race([callWorkerAI(body, { signal: extra && extra.signal }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "geri RAScribe.mount audio + signal",
)

wr(str(p), eol(raw, txt))

# 2) apps/geri/sw.js -> v1.18 + ra-scribe-1.1
sw_p = ROOT / "apps" / "geri" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Geri Assist v1.17", "Geri Assist v1.18", 1, "geri sw comment")
sw = rep(sw, 'const CACHE_NAME = "geri-assist-v1.17";', 'const CACHE_NAME = "geri-assist-v1.18";', 1, "geri sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "geri sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "geri sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: geri v1.18 patched")
