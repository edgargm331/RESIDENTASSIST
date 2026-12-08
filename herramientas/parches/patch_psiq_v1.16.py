import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/psiq/index.html -> v1.16 (Escriba 1.1 con audio APAGADO por defecto, fila 89)
p = ROOT / "apps" / "psiq" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(
    txt,
    '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />',
    '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
    1,
    "psiq scribe css link",
)
txt = rep(
    txt,
    "Psiq Assist v1.15 · Extensiones mínimas compatibles Base44",
    "Psiq Assist v1.16 · Extensiones mínimas compatibles Base44",
    1,
    "psiq css comment",
)
txt = rep(
    txt,
    '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.15</span></h1>',
    '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.16</span></h1>',
    1,
    "psiq header pill",
)
txt = rep(
    txt,
    '<div class="foot-name">Psiq Assist v1.15 · Resident Assist Ecosystem</div>',
    '<div class="foot-name">Psiq Assist v1.16 · Resident Assist Ecosystem</div>',
    1,
    "psiq footer",
)
txt = rep(
    txt,
    "<h4>4. Suite de 60 Pruebas Determinísticas</h4>",
    "<h4>4. Suite de 68 Pruebas Determinísticas</h4>",
    1,
    "psiq selftest h4",
)
txt = rep(
    txt,
    "Ejecutar 62 pruebas determinísticas",
    "Ejecutar 68 pruebas determinísticas",
    1,
    "psiq selftest btn",
)
txt = rep(
    txt,
    '<script src="../../core/ra-scribe-1.0.js"></script>',
    '<script src="../../core/ra-scribe-1.1.js"></script>',
    1,
    "psiq scribe js src",
)
txt = rep(txt, 'const RA_PSIQ_VERSION = "1.15";', 'const RA_PSIQ_VERSION = "1.16";', 1, "psiq RA_PSIQ_VERSION")

txt = rep(
    txt,
    "    async function callAiBridge(payload) {\n"
    "      if (!RAC) raNeedCore();\n"
    "      payload = aiGuard(payload); /* v1.5: único punto de salida (ra-estricto); si bloquea, lanza y no hay fetch */\n"
    "      const bridge = raBridgeGet();\n"
    '      const url = String(bridge.url || "").trim();\n'
    '      const token = String(bridge.token || "").trim();\n'
    "      if (!url || token.length < 16) {\n"
    '        throw new Error("Configura URL y token (mín. 16 caracteres) en Ajustes → Puente IA.");\n'
    "      }\n"
    "      const resp = await fetch(url, {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" }),\n'
    "        body: JSON.stringify(payload)\n"
    "      });",
    "    async function callAiBridge(payload, opts) {\n"
    "      if (!RAC) raNeedCore();\n"
    "      payload = aiGuard(payload); /* v1.5: único punto de salida (ra-estricto); si bloquea, lanza y no hay fetch */\n"
    "      const bridge = raBridgeGet();\n"
    '      const url = String(bridge.url || "").trim();\n'
    '      const token = String(bridge.token || "").trim();\n'
    "      if (!url || token.length < 16) {\n"
    '        throw new Error("Configura URL y token (mín. 16 caracteres) en Ajustes → Puente IA.");\n'
    "      }\n"
    "      const fOpts = {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" }),\n'
    "        body: JSON.stringify(payload)\n"
    "      };\n"
    "      if (opts && opts.signal) fOpts.signal = opts.signal;\n"
    "      const resp = await fetch(url, fOpts);",
    1,
    "psiq callAiBridge signal",
)

txt = rep(
    txt,
    '        ["64. v1.15 Escriba E3: raScribeWrite(\'sv:ta\', ..., \'insertar\') protege vitales previos; \'reemplazar\' actualiza", () => {\n'
    '          const box = $("n04-sv"), prev = box.value;\n'
    "          try {\n"
    '            box.value = "TA 125/80";\n'
    '            raScribeWrite("sv:ta", "110/70", "insertar");\n'
    '            const kept = box.value.includes("125/80") && !box.value.includes("110/70");\n'
    '            raScribeWrite("sv:ta", "110/70", "reemplazar");\n'
    '            const replaced = box.value.includes("110/70") && !box.value.includes("125/80");\n'
    "            return kept && replaced;\n"
    "          } finally {\n"
    "            box.value = prev;\n"
    "          }\n"
    "        }]\n"
    "      ];",
    '        ["64. v1.15 Escriba E3: raScribeWrite(\'sv:ta\', ..., \'insertar\') protege vitales previos; \'reemplazar\' actualiza", () => {\n'
    '          const box = $("n04-sv"), prev = box.value;\n'
    "          try {\n"
    '            box.value = "TA 125/80";\n'
    '            raScribeWrite("sv:ta", "110/70", "insertar");\n'
    '            const kept = box.value.includes("125/80") && !box.value.includes("110/70");\n'
    '            raScribeWrite("sv:ta", "110/70", "reemplazar");\n'
    '            const replaced = box.value.includes("110/70") && !box.value.includes("125/80");\n'
    "            return kept && replaced;\n"
    "          } finally {\n"
    "            box.value = prev;\n"
    "          }\n"
    "        }],\n"
    '        ["65. v1.16 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18 y candado Psiq con audio APAGADO por defecto (fila 89)", () => {\n'
    '          if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribeCtrl) return false;\n'
    "          const r = RAScribe.selfTest(RAC);\n"
    "          if (r.length !== 18 || !r.every((x) => x.pass)) return false;\n"
    '          if (RAScribe.audioAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }) !== false) return false;\n'
    '          if (RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }) !== false) return false;\n'
    "          try {\n"
    "            raScribeCtrl.open();\n"
    '            const btns = Array.from(document.querySelectorAll(".ras-bg.open button"));\n'
    '            const noEscuchar = !btns.some((x) => /Escuchar/.test(x.textContent || ""));\n'
    '            const noGrabar = !btns.some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    "            return noEscuchar && noGrabar;\n"
    "          } finally { raScribeCtrl.close(); }\n"
    "        }],\n"
    '        ["66. v1.16 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {\n'
    '          const okW = RAScribe.validateTranscribeResponse({ text: "afecto eutímico", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '          const badG = RAScribe.validateTranscribeResponse({ text: "afecto eutímico", model: "gemini-2.5-flash" }).ok === false;\n'
    '          const badE = RAScribe.validateTranscribeResponse({ text: "afecto eutímico", model: "" }).ok === false;\n'
    '          const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "psiquiatria", 0, 1);\n'
    '          return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "psiquiatria";\n'
    "        }],\n"
    '        ["67. v1.16 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {\n'
    '          const box = $("n04-sv"), prev = box.value;\n'
    "          try {\n"
    '            box.value = "TA 125/80";\n'
    '            const refused = raScribeWrite("sv:ta", "110/70", "insertar") === false && box.value.includes("125/80");\n'
    '            const accepted = raScribeWrite("sv:ta", "110/70", "reemplazar") === true && box.value.includes("110/70");\n'
    '            const emptyRef = raScribeWrite("sv:ta", "", "reemplazar") === false;\n'
    "            return refused && accepted && emptyRef;\n"
    "          } finally { box.value = prev; }\n"
    "        }],\n"
    '        ["68. v1.16 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {\n'
    '          const br = RAScribe.buildRequest("Consentimiento verbal: sí. Orientado en 3 esferas", { adapter: PSIQ_SCRIBE_ADAPTER, core: RAC });\n'
    "          const brJson = JSON.stringify(br);\n"
    "          const ac = new AbortController();\n"
    "          const realFetch = window.fetch;\n"
    '          const sUrl = localStorage.getItem("ra_v1_proxy_url"), sTok = localStorage.getItem("ra_v1_proxy_token");\n'
    "          let gotSig = null;\n"
    "          try {\n"
    '            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");\n'
    '            localStorage.setItem("ra_v1_proxy_token", "tok-prueba-1234567890");\n'
    '            window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '            callAiBridge({ prompt: "EM tranquilo" }, { signal: ac.signal }).catch(() => {});\n'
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
    "psiq selftests 65-68",
)

txt = rep(
    txt,
    "    // 14B. ESCRIBA CLINICO v1.0 CON CANDADO DE RIESGO SUICIDA (Fase E3)",
    "    // 14B. ESCRIBA CLINICO v1.1 CON CANDADO DE RIESGO SUICIDA (audio apagado por defecto, fila 89)",
    1,
    "psiq 14B comment",
)

txt = rep(
    txt,
    "    function raScribeWrite(id, texto, modo) {\n"
    "      if (!id) return;\n"
    '      const val = String(texto || "").trim();\n'
    "      if (!val) return;\n"
    '      if (id.startsWith("sv:")) {\n'
    "        const k = id.slice(3);\n"
    '        const box = $("n04-sv");\n'
    "        if (!box) return;\n"
    '        const cur = String(box.value || "").trim();\n'
    "        const re = psiqSvRegex(k);\n"
    "        const exists = re.test(cur);\n"
    '        if (exists && modo !== "reemplazar") return;\n'
    '        const entry = (PSIQ_SV_LABELS[k] || k) + " " + val;\n'
    '        if (exists && modo === "reemplazar") {\n'
    "          box.value = cur.replace(re, (full) => {\n"
    "            const lead = full.charAt(0);\n"
    '            return (lead === "," || lead === ";" || lead === " ") ? (lead + entry) : entry;\n'
    "          });\n"
    "        } else if (!exists) {\n"
    '          box.value = cur ? (cur + ", " + entry) : entry;\n'
    "        }\n"
    "        return;\n"
    "      }\n"
    "      const el = $(id);\n"
    "      if (!el) return;\n"
    '      const prev = String(el.value || "").trim();\n'
    '      if (modo === "reemplazar" || !prev) {\n'
    "        el.value = val;\n"
    "      } else {\n"
    '        el.value = prev + "\\n" + val;\n'
    "      }\n"
    '      if (id === "nota-raw") updateNoteStats();\n'
    "    }",
    "    function raScribeWrite(id, texto, modo) {\n"
    "      if (!id) return false;\n"
    '      const val = String(texto || "").trim();\n'
    "      if (!val) return false;\n"
    '      if (id.startsWith("sv:")) {\n'
    "        const k = id.slice(3);\n"
    '        const box = $("n04-sv");\n'
    "        if (!box) return false;\n"
    '        const cur = String(box.value || "").trim();\n'
    "        const re = psiqSvRegex(k);\n"
    "        const exists = re.test(cur);\n"
    '        if (exists && modo !== "reemplazar") return false;\n'
    '        const entry = (PSIQ_SV_LABELS[k] || k) + " " + val;\n'
    '        if (exists && modo === "reemplazar") {\n'
    "          box.value = cur.replace(re, (full) => {\n"
    "            const lead = full.charAt(0);\n"
    '            return (lead === "," || lead === ";" || lead === " ") ? (lead + entry) : entry;\n'
    "          });\n"
    "          return true;\n"
    "        } else if (!exists) {\n"
    '          box.value = cur ? (cur + ", " + entry) : entry;\n'
    "          return true;\n"
    "        }\n"
    "        return false;\n"
    "      }\n"
    "      const el = $(id);\n"
    "      if (!el) return false;\n"
    '      const prev = String(el.value || "").trim();\n'
    '      if (modo === "reemplazar" || !prev) {\n'
    "        el.value = val;\n"
    "      } else {\n"
    '        el.value = prev + "\\n" + val;\n'
    "      }\n"
    '      if (id === "nota-raw") updateNoteStats();\n'
    "      return true;\n"
    "    }",
    1,
    "psiq raScribeWrite boolean",
)

txt = rep(
    txt,
    "    function raScribePurge() {",
    "    async function raScribeTranscribe(req, extra) {\n"
    "      if (!RAC) raNeedCore();\n"
    "      const bridge = raBridgeGet();\n"
    '      const url = String(bridge.url || "").trim();\n'
    '      const token = String(bridge.token || "").trim();\n'
    "      if (!url || token.length < 16) {\n"
    '        throw new Error("Configura URL y token (mín. 16 caracteres) en Ajustes → Puente IA.");\n'
    "      }\n"
    "      const fOpts = {\n"
    '        method: "POST",\n'
    '        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" }),\n'
    "        body: JSON.stringify({\n"
    '          specialty: "psiquiatria",\n'
    '          task: "transcribir",\n'
    "          audioBase64: req.audioBase64,\n"
    "          mimeType: req.mimeType,\n"
    "          chunkIndex: req.chunkIndex,\n"
    "          chunkTotal: req.chunkTotal\n"
    "        })\n"
    "      };\n"
    "      if (extra && extra.signal) fOpts.signal = extra.signal;\n"
    "      const resp = await fetch(url, fOpts);\n"
    "      const data = await resp.json().catch(() => ({}));\n"
    '      if (!resp.ok || (data && data.ok === false) || (data && data.error)) throw new Error((data && data.error) || ("Error HTTP " + resp.status));\n'
    '      return { text: String((data && data.text) || ""), model: String((data && (data.model || data.provider)) || "") };\n'
    "    }\n"
    "    function raScribePurge() {",
    1,
    "psiq raScribeTranscribe helper",
)

txt = rep(
    txt,
    "          readField: raScribeRead,\n"
    "          writeField: raScribeWrite,\n"
    "          addPendientes: raScribeAddPend,\n"
    '          send: (body) => Promise.race([callAiBridge(body), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    "          readField: raScribeRead,\n"
    "          writeField: raScribeWrite,\n"
    "          addPendientes: raScribeAddPend,\n"
    "          audio: { enabled: true, allowPsiq: false },\n"
    "          transcribe: raScribeTranscribe,\n"
    '          send: (body, extra) => Promise.race([callAiBridge(body, { signal: extra && extra.signal }), new Promise((_, rej) => setTimeout(() => rej(new Error("Tiempo de espera agotado (45 s).")), 45000))])',
    1,
    "psiq RAScribe.mount audio off default + signal",
)

wr(str(p), eol(raw, txt))

# 2) apps/psiq/sw.js -> v1.16 + ra-scribe-1.1
sw_p = ROOT / "apps" / "psiq" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Psiq Assist v1.15", "Psiq Assist v1.16", 1, "psiq sw comment")
sw = rep(sw, 'const CACHE_NAME = "psiq-assist-v1.15";', 'const CACHE_NAME = "psiq-assist-v1.16";', 1, "psiq sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "psiq sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "psiq sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: psiq v1.16 patched")
