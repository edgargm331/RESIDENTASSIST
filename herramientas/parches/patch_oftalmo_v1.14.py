import pathlib
from _rx_pv import rd, wr, eol

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/oftalmo/index.html -> v1.14
p = ROOT / "apps" / "oftalmo" / "index.html"
raw = rd(str(p))
txt = raw.replace("\r\n", "\n")

txt = rep(txt, "Oftalmo Assist v1.13 · Tema", "Oftalmo Assist v1.14 · Tema", 1, "oftalmo css comment")
txt = rep(txt, '<h1>Oftalmo Assist <span class="spec-pill">v1.13</span></h1>', '<h1>Oftalmo Assist <span class="spec-pill">v1.14</span></h1>', 1, "oftalmo header pill")
txt = rep(txt, "<strong>Oftalmo Assist v1.13</strong>", "<strong>Oftalmo Assist v1.14</strong>", 1, "oftalmo footer")
txt = rep(txt, '<h3 id="cfg-title">Ajustes · Oftalmo Assist v1.13</h3>', '<h3 id="cfg-title">Ajustes · Oftalmo Assist v1.14</h3>', 1, "oftalmo settings title")
txt = rep(txt, 'const APP_META = { id: "oftalmo-assist", name: "Oftalmo Assist", specialty: "oftalmologia", version: "1.13", prefix: "ra_v1_" };', 'const APP_META = { id: "oftalmo-assist", name: "Oftalmo Assist", specialty: "oftalmologia", version: "1.14", prefix: "ra_v1_" };', 1, "oftalmo APP_META")

txt = rep(txt, '<h4 id="selftest-title">Autodiagnóstico determinístico (81 pruebas)</h4>', '<h4 id="selftest-title">Autodiagnóstico determinístico (85 pruebas)</h4>', 1, "oftalmo selftest h4")
txt = rep(txt, "Ejecutar pruebas (81)", "Ejecutar pruebas (85)", 1, "oftalmo selftest btn label")
txt = rep(
    txt,
    '["Versión 1.13 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.13" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.13") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.13") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],',
    '["Versión 1.14 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.14" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.14") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.14") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],',
    1,
    "oftalmo version coherence test",
)

txt = rep(txt, '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css">', '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css">', 1, "oftalmo scribe css link")
txt = rep(txt, '<script src="../../core/ra-scribe-1.0.js"></script>', '<script src="../../core/ra-scribe-1.1.js"></script>', 1, "oftalmo scribe js src")

txt = rep(
    txt,
    '      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {',
    '      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction, signal }) {',
    1,
    "oftalmo callAiBridge signature",
)

txt = rep(
    txt,
    """          const resp = await fetch(url, {
            method: "POST",
            headers,
            body: JSON.stringify(buildBridgeBody({ task, prompt, contents, systemInstruction }))
          });""",
    """          const fOpts = {
            method: "POST",
            headers,
            body: JSON.stringify(buildBridgeBody({ task, prompt, contents, systemInstruction }))
          };
          if (signal) fOpts.signal = signal;
          const resp = await fetch(url, fOpts);""",
    1,
    "oftalmo callAiBridge proxy fetch signal",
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
    "oftalmo callAiBridge direct fetch signal",
)

txt = rep(
    txt,
    """      function raScribeWrite(id, texto, modo) {
        const t = String(texto == null ? "" : texto).trim();
        if (!t) return;
        const m = /^nota-input#(.+)$/.exec(String(id));
        if (m) {
          const box = $("nota-input"), prev = box.value.replace(/\\s+$/, "");
          box.value = (prev ? prev + "\\n\\n" : "") + m[1] + ": " + t;
          box.dispatchEvent(new Event("input", { bubbles: true }));
          return;
        }
        const e = $(id);
        if (!e) { showToast("No se encontró el campo."); return; }
        const NOM = { "nv-ta": "TA", "nv-fc": "FC", "nv-fr": "FR", "nv-temp": "Temp", "nv-spo2": "SpO₂" }, nom = NOM[id] || id;
        const previo = String(e.value || "").trim(), agregar = modo !== "reemplazar" && !!previo;
        let v = t;
        if (id === "nv-ta") {
          const mt = /(\\d{2,3})\\s*\\/\\s*(\\d{2,3})/.exec(t);
          if (!mt) { showToast("TA no válida; no se escribió."); return; }
          v = mt[1] + "/" + mt[2];
        } else if (e.type === "number") {
          const n = parseFloat(t.replace(",", "."));
          if (!isFinite(n)) { showToast("Cifra no válida en " + nom + "; no se escribió."); return; }
          v = String(n);
        }
        if (agregar) {
          if (id === "nota-pron") v = previo + "; " + t;
          else { showToast(nom + " ya tiene valor; usa «Reemplazar» para cambiarlo."); return; }
        }
        e.value = v;
        e.dispatchEvent(new Event("input", { bubbles: true }));
        e.dispatchEvent(new Event("change", { bubbles: true }));
      }""",
    """      function raScribeWrite(id, texto, modo) {
        const t = String(texto == null ? "" : texto).trim();
        if (!t) return false;
        const m = /^nota-input#(.+)$/.exec(String(id));
        if (m) {
          const box = $("nota-input"), prev = box.value.replace(/\\s+$/, "");
          box.value = (prev ? prev + "\\n\\n" : "") + m[1] + ": " + t;
          box.dispatchEvent(new Event("input", { bubbles: true }));
          return true;
        }
        const e = $(id);
        if (!e) { showToast("No se encontró el campo."); return false; }
        const NOM = { "nv-ta": "TA", "nv-fc": "FC", "nv-fr": "FR", "nv-temp": "Temp", "nv-spo2": "SpO₂" }, nom = NOM[id] || id;
        const previo = String(e.value || "").trim(), agregar = modo !== "reemplazar" && !!previo;
        let v = t;
        if (id === "nv-ta") {
          const mt = /(\\d{2,3})\\s*\\/\\s*(\\d{2,3})/.exec(t);
          if (!mt) { showToast("TA no válida; no se escribió."); return false; }
          v = mt[1] + "/" + mt[2];
        } else if (e.type === "number") {
          const n = parseFloat(t.replace(",", "."));
          if (!isFinite(n)) { showToast("Cifra no válida en " + nom + "; no se escribió."); return false; }
          v = String(n);
        }
        if (agregar) {
          if (id === "nota-pron") v = previo + "; " + t;
          else { showToast(nom + " ya tiene valor; usa «Reemplazar» para cambiarlo."); return false; }
        }
        e.value = v;
        e.dispatchEvent(new Event("input", { bubbles: true }));
        e.dispatchEvent(new Event("change", { bubbles: true }));
        return true;
      }""",
    1,
    "oftalmo raScribeWrite boolean return",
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
        const headers = bridgeHeaders(token);
        const fOpts = {
          method: "POST",
          headers,
          body: JSON.stringify({
            specialty: "oftalmologia",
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
    "oftalmo raScribeTranscribe + raScribeSend signal",
)

txt = rep(
    txt,
    "            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend",
    "            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend,\n            audio: { enabled: true }, transcribe: raScribeTranscribe",
    1,
    "oftalmo RAScribe.mount audio opt-in",
)

txt = rep(
    txt,
    """          ["v1.11 Escriba: RAScribe 1.0 cargado, botón montado en la Nota y autodiagnóstico del núcleo 12/12 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.0.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 12 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],""",
    """          ["v1.14 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 18 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],""",
    1,
    "oftalmo selftest RAScribe 1.1 version + 18/18",
)

txt = rep(
    txt,
    '        const tests = [\n          ["v1.13 Expediente:',
    '        const tests = [\n'
    '          ["v1.14 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {\n'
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
    '          ["v1.14 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {\n'
    '            const okW = RAScribe.validateTranscribeResponse({ text: "ojo rojo agudo", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '            const badG = RAScribe.validateTranscribeResponse({ text: "ojo rojo agudo", model: "gemini-2.5-flash" }).ok === false;\n'
    '            const badE = RAScribe.validateTranscribeResponse({ text: "ojo rojo agudo", model: "" }).ok === false;\n'
    '            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "oftalmologia", 0, 1);\n'
    '            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "oftalmologia";\n'
    '          }],\n'
    '          ["v1.14 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {\n'
    '            const fc = $("nv-fc"), pFc = fc.value;\n'
    '            try {\n'
    '              fc.value = "88";\n'
    '              const refused = raScribeWrite("nv-fc", "72", "insertar") === false && fc.value === "88";\n'
    '              const accepted = raScribeWrite("nv-fc", "72", "reemplazar") === true && fc.value === "72";\n'
    '              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;\n'
    '              return refused && accepted && bad;\n'
    '            } finally { fc.value = pFc; }\n'
    '          }],\n'
    '          ["v1.14 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {\n'
    '            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "oftalmo", core: RAC });\n'
    '            const brJson = JSON.stringify(br);\n'
    '            const ac = new AbortController();\n'
    '            const realFetch = window.fetch, pu = localStorage.getItem(K("proxy_url")), cm = localStorage.getItem(K("conn_mode"));\n'
    '            let gotSig = null;\n'
    '            try {\n'
    '              localStorage.setItem(K("conn_mode"), "proxy");\n'
    '              localStorage.setItem(K("proxy_url"), "https://puente.invalid/ai");\n'
    '              window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };\n'
    '              callAiBridge({ prompt: "FC 80", signal: ac.signal }).catch(() => {});\n'
    '            } finally {\n'
    '              window.fetch = realFetch;\n'
    '              if (pu === null) localStorage.removeItem(K("proxy_url")); else localStorage.setItem(K("proxy_url"), pu);\n'
    '              if (cm === null) localStorage.removeItem(K("conn_mode")); else localStorage.setItem(K("conn_mode"), cm);\n'
    '            }\n'
    '            raScribe.purge();\n'
    '            const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);\n'
    '            return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;\n'
    '          }],\n'
    '          ["v1.13 Expediente:',
    1,
    "oftalmo selftests 82-85",
)

wr(str(p), eol(raw, txt))

# 2) apps/oftalmo/sw.js -> v1.14 + ra-scribe-1.1
sw_p = ROOT / "apps" / "oftalmo" / "sw.js"
sw_raw = rd(str(sw_p))
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Oftalmo Assist v1.13", "Oftalmo Assist v1.14", 1, "oftalmo sw comment")
sw = rep(sw, 'const CACHE_NAME = "oftalmo-assist-v1.13";', 'const CACHE_NAME = "oftalmo-assist-v1.14";', 1, "oftalmo sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "oftalmo sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "oftalmo sw scribe css")
wr(str(sw_p), eol(sw_raw, sw))

print("OK: oftalmo v1.14 patched")
