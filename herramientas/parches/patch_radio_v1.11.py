import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/radio/index.html -> v1.11
p = ROOT / "apps" / "radio" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(txt, "Radio Assist v1.10 · Tema", "Radio Assist v1.11 · Tema", 1, "radio css comment")
txt = rep(txt, '<h1>Radio Assist <span class="spec-pill"><span class="pill-pre">RAD · </span>v1.10</span></h1>', '<h1>Radio Assist <span class="spec-pill"><span class="pill-pre">RAD · </span>v1.11</span></h1>', 1, "radio header pill")
txt = rep(txt, "<strong>Radio Assist v1.10</strong>", "<strong>Radio Assist v1.11</strong>", 1, "radio footer")
txt = rep(txt, '<h3 id="cfg-title">Ajustes · Radio Assist v1.10</h3>', '<h3 id="cfg-title">Ajustes · Radio Assist v1.11</h3>', 1, "radio settings title")
txt = rep(txt, 'const APP_META = { id: "radio-assist", name: "Radio Assist", specialty: "radiologia", version: "1.10", prefix: "ra_v1_" };', 'const APP_META = { id: "radio-assist", name: "Radio Assist", specialty: "radiologia", version: "1.11", prefix: "ra_v1_" };', 1, "radio APP_META")

txt = rep(txt, '<h4 id="cfg-selftest-title">Autodiagnóstico determinístico (64 pruebas)</h4>', '<h4 id="cfg-selftest-title">Autodiagnóstico determinístico (68 pruebas)</h4>', 1, "radio selftest h4")
txt = rep(txt, "Ejecutar pruebas (64)", "Ejecutar pruebas (68)", 1, "radio selftest btn label")
txt = rep(txt, "// 62 Pruebas Determinísticas Reales", "// 68 Pruebas Determinísticas Reales", 1, "radio selftest comment")

txt = rep(txt, '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css">', '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css">', 1, "radio scribe css link")
txt = rep(txt, '<script src="../../core/ra-scribe-1.0.js"></script>', '<script src="../../core/ra-scribe-1.1.js"></script>', 1, "radio scribe js src")

txt = rep(
    txt,
    '      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {',
    '      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction, signal }) {',
    1,
    "radio callAiBridge signature",
)

txt = rep(
    txt,
    """          const resp = await fetch(url, {
            method: "POST",
            headers,
            body: JSON.stringify(bridgeBody({ task, prompt, contents, systemInstruction }))
          });""",
    """          const fOpts = {
            method: "POST",
            headers,
            body: JSON.stringify(bridgeBody({ task, prompt, contents, systemInstruction }))
          };
          if (signal) fOpts.signal = signal;
          const resp = await fetch(url, fOpts);""",
    1,
    "radio callAiBridge proxy fetch signal",
)

txt = rep(
    txt,
    """        const resp = await fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
          body: JSON.stringify({
            systemInstruction: systemInstruction ? { parts: [{ text: systemInstruction }] } : undefined,
            contents: contents || [{ role: "user", parts: [{ text: prompt }] }],
            generationConfig: { temperature: 0.1 }
          })
        });""",
    """        const dOpts = {
          method: "POST",
          headers: { "Content-Type": "application/json", "x-goog-api-key": apiKey },
          body: JSON.stringify({
            systemInstruction: systemInstruction ? { parts: [{ text: systemInstruction }] } : undefined,
            contents: contents || [{ role: "user", parts: [{ text: prompt }] }],
            generationConfig: { temperature: 0.1 }
          })
        };
        if (signal) dOpts.signal = signal;
        const resp = await fetch(endpoint, dOpts);""",
    1,
    "radio callAiBridge direct fetch signal",
)

txt = rep(
    txt,
    """      function raScribeWrite(id, texto, modo) {
        const t = String(texto == null ? "" : texto).trim();
        if (!t) return;
        const m = /^radio-informe-input#(.+)$/.exec(String(id));
        const box = $(m ? "radio-informe-input" : id);
        if (!box) { showToast("No se encontró el campo."); return; }
        if (m) {
          const prev = box.value.replace(/\\s+$/, "");
          box.value = (prev ? prev + "\\n\\n" : "") + m[1] + ": " + t;
          box.dispatchEvent(new Event("input", { bubbles: true }));
          return;
        }
        const prev = String(box.value || "").trim();
        if (modo !== "reemplazar" && prev) { showToast("Ya tiene valor; usa «Reemplazar» para cambiarlo."); return; }
        box.value = t;
        box.dispatchEvent(new Event("input", { bubbles: true }));
      }""",
    """      function raScribeWrite(id, texto, modo) {
        const t = String(texto == null ? "" : texto).trim();
        if (!t) return false;
        const m = /^radio-informe-input#(.+)$/.exec(String(id));
        const box = $(m ? "radio-informe-input" : id);
        if (!box) { showToast("No se encontró el campo."); return false; }
        if (m) {
          const prev = box.value.replace(/\\s+$/, "");
          box.value = (prev ? prev + "\\n\\n" : "") + m[1] + ": " + t;
          box.dispatchEvent(new Event("input", { bubbles: true }));
          return true;
        }
        const prev = String(box.value || "").trim();
        if (modo !== "reemplazar" && prev) { showToast("Ya tiene valor; usa «Reemplazar» para cambiarlo."); return false; }
        box.value = t;
        box.dispatchEvent(new Event("input", { bubbles: true }));
        return true;
      }""",
    1,
    "radio raScribeWrite boolean return",
)

txt = rep(
    txt,
    """      function raScribeSend(body) {
        const call = callAiBridge({ task: body.task, prompt: body.prompt, systemInstruction: body.systemInstruction });
        let tm;
        const lim = new Promise((_, rej) => { tm = setTimeout(() => rej(new Error("la IA tardó más de 45 s")), 45000); });
        return Promise.race([call, lim]).finally(() => clearTimeout(tm));
      }""",
    """      async function raScribeTranscribe(req, extra) {
        if (!RAC) raNeedCore();
        const mode = localStorage.getItem(K("conn_mode")) || "proxy";
        if (mode !== "proxy") throw new Error("La transcripción de audio requiere Puente Cloudflare (Whisper); nunca envía audio directo a Gemini.");
        const url = normalizeUrl(localStorage.getItem(K("proxy_url")));
        if (!url) throw new Error("Configura la URL de tu Puente Cloudflare en Ajustes.");
        const token = (localStorage.getItem(K("proxy_token")) || "").trim();
        const headers = { "Content-Type": "application/json" };
        if (token) headers["X-TyO-Token"] = token;
        const fOpts = {
          method: "POST",
          headers,
          body: JSON.stringify({
            specialty: "radiologia",
            task: "transcribir",
            audioBase64: req.audioBase64,
            mimeType: req.mimeType,
            chunkIndex: req.chunkIndex,
            chunkTotal: req.chunkTotal
          })
        };
        if (extra && extra.signal) fOpts.signal = extra.signal;
        const resp = await fetch(url, fOpts);
        const data = await resp.json().catch(() => ({}));
        if (!resp.ok || data.ok === false || data.error) throw new Error(data.error || "HTTP " + resp.status);
        return { text: String(data.text || ""), model: String(data.model || data.provider || "") };
      }
      function raScribeSend(body, extra) {
        const call = callAiBridge({ task: body.task, prompt: body.prompt, systemInstruction: body.systemInstruction, signal: extra && extra.signal });
        let tm;
        const lim = new Promise((_, rej) => { tm = setTimeout(() => rej(new Error("la IA tardó más de 45 s")), 45000); });
        return Promise.race([call, lim]).finally(() => clearTimeout(tm));
      }""",
    1,
    "radio raScribeTranscribe + raScribeSend signal",
)

txt = rep(
    txt,
    "            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend",
    "            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend,\n            audio: { enabled: true }, transcribe: raScribeTranscribe",
    1,
    "radio RAScribe.mount audio opt-in",
)

txt = rep(
    txt,
    """          ["v1.8 Escriba: RAScribe 1.0 cargado, botón montado en #calc-informe y autodiagnóstico 12/12 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.0.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 12 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],""",
    """          ["v1.11 Escriba 1.1: RAScribe 1.1 cargado, botón montado en #calc-informe y autodiagnóstico 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 18 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],""",
    1,
    "radio selftest RAScribe 1.1 version + 18/18",
)

txt = rep(
    txt,
    '        const tests = [\n          ["v1.10 Expediente:',
    '        const tests = [\n'
    '          ["v1.11 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {\n'
    '            if (!window.RAScribe) return false;\n'
    '            const okPsiq = RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }) === false;\n'
    '            const okPedi = /madre|padre|tutor/i.test(RAScribe.consentText("pedi").prompt);\n'
    '            raScribe.open();\n'
    '            const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));\n'
    '            const noRecBefore = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    '            if (bAudio) bAudio.click();\n'
    '            const hasConsent = document.querySelector(".ras-consent-box") && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");\n'
    '            const noRecInConsent = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));\n'
    '            raScribe.close();\n'
    '            return okPsiq && okPedi && !!bAudio && noRecBefore && !!hasConsent && noRecInConsent;\n'
    '          }],\n'
    '          ["v1.11 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {\n'
    '            const okW = RAScribe.validateTranscribeResponse({ text: "sin consolidacion basal", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '            const badG = RAScribe.validateTranscribeResponse({ text: "sin consolidacion basal", model: "gemini-2.5-flash" }).ok === false;\n'
    '            const badE = RAScribe.validateTranscribeResponse({ text: "sin consolidacion basal", model: "" }).ok === false;\n'
    '            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "radiologia", 0, 1);\n'
    '            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "radiologia";\n'
    '          }],\n'
    '          ["v1.11 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir #radio-informe-input y true al escribir", () => {\n'
    '            const box = $("radio-informe-input"), prev = box.value;\n'
    '            try {\n'
    '              box.value = "Previo";\n'
    '              const refused = raScribeWrite("radio-informe-input", "Nuevo", "insertar") === false && box.value === "Previo";\n'
    '              const accepted = raScribeWrite("radio-informe-input", "Nuevo", "reemplazar") === true && box.value === "Nuevo";\n'
    '              const appended = raScribeWrite("radio-informe-input#Hallazgos", "Normal", "insertar") === true && box.value.indexOf("Hallazgos: Normal") !== -1;\n'
    '              const bad = raScribeWrite("radio-informe-input", "", "reemplazar") === false;\n'
    '              return refused && accepted && appended && bad;\n'
    '            } finally { box.value = prev; }\n'
    '          }],\n'
    '          ["v1.11 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {\n'
    '            const br = RAScribe.buildRequest("Consentimiento verbal: sí. Rx sin consolidación", { adapter: "radio", core: RAC });\n'
    '            const brJson = JSON.stringify(br);\n'
    '            const ac = new AbortController();\n'
    '            const realFetch = window.fetch, pu = localStorage.getItem(K("proxy_url")), cm = localStorage.getItem(K("conn_mode"));\n'
    '            let gotSig = null;\n'
    '            try {\n'
    '              localStorage.setItem(K("conn_mode"), "proxy");\n'
    '              localStorage.setItem(K("proxy_url"), "https://puente.invalid/ai");\n'
    '              window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '              callAiBridge({ prompt: "Rx normal", signal: ac.signal }).catch(() => {});\n'
    '            } finally {\n'
    '              window.fetch = realFetch;\n'
    '              if (pu === null) localStorage.removeItem(K("proxy_url")); else localStorage.setItem(K("proxy_url"), pu);\n'
    '              if (cm === null) localStorage.removeItem(K("conn_mode")); else localStorage.setItem(K("conn_mode"), cm);\n'
    '            }\n'
    '            raScribe.purge();\n'
    '            const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);\n'
    '            return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;\n'
    '          }],\n'
    '          ["v1.10 Expediente:',
    1,
    "radio selftests 65-68",
)

wr(str(p), eol(raw, txt))

# 2) apps/radio/sw.js -> v1.11 + ra-scribe-1.1
sw_p = ROOT / "apps" / "radio" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Radio Assist v1.10", "Radio Assist v1.11", 1, "radio sw comment")
sw = rep(sw, 'const CACHE_NAME = "radio-assist-v1.10";', 'const CACHE_NAME = "radio-assist-v1.11";', 1, "radio sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "radio sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "radio sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: radio v1.11 patched")
