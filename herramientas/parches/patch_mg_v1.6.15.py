import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def rep(text, old, new, expected, label):
    n = text.count(old)
    if n != expected:
        raise RuntimeError(f"[{label}] expected {expected} occurrences, found {n}")
    return text.replace(old, new)


# 1) apps/mg/index.html -> v1.6.15
p = ROOT / "apps" / "mg" / "index.html"
txt = p.read_text(encoding="utf-8")

txt = rep(txt, "MG Assist v1.6.14 · Tema", "MG Assist v1.6.15 · Tema", 1, "mg css comment")
txt = rep(txt, '<h1>MG Assist <span class="spec-pill">MG · v1.6.14</span></h1>', '<h1>MG Assist <span class="spec-pill">MG · v1.6.15</span></h1>', 1, "mg header pill")
txt = rep(txt, "<strong>MG Assist v1.6.14</strong>", "<strong>MG Assist v1.6.15</strong>", 1, "mg footer")
txt = rep(txt, '<h3 id="cfg-title">Ajustes · MG Assist v1.6.14</h3>', '<h3 id="cfg-title">Ajustes · MG Assist v1.6.15</h3>', 1, "mg settings title")
txt = rep(txt, 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.6.14", prefix: "ra_v1_" };', 'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.6.15", prefix: "ra_v1_" };', 1, "mg APP_META")

txt = rep(txt, 'Ejecutar pruebas (116)', 'Ejecutar pruebas (120)', 1, "mg selftest btn label")
txt = rep(txt, "// 116 Pruebas Determinísticas Reales", "// 120 Pruebas Determinísticas Reales", 1, "mg selftest comment")

txt = rep(txt, '<link rel="stylesheet" href="../../core/ra-scribe-1.0.css">', '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css">', 1, "mg scribe css link")
txt = rep(txt, '<script src="../../core/ra-scribe-1.0.js"></script>', '<script src="../../core/ra-scribe-1.1.js"></script>', 1, "mg scribe js src")

txt = rep(
    txt,
    '      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction }) {',
    '      async function callAiBridge({ task = "texto", prompt, contents, systemInstruction, signal }) {',
    1,
    "mg callAiBridge signature",
)

txt = rep(
    txt,
    """          const resp = await fetch(url, {
            method: "POST",
            headers,
            body: JSON.stringify({ specialty: "mg", task, prompt, contents, systemInstruction })
          });""",
    """          const fOpts = {
            method: "POST",
            headers,
            body: JSON.stringify({ specialty: "mg", task, prompt, contents, systemInstruction })
          };
          if (signal) fOpts.signal = signal;
          const resp = await fetch(url, fOpts);""",
    1,
    "mg callAiBridge proxy fetch signal",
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
    "mg callAiBridge direct fetch signal",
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
        if (agregar) { /* «Agregar al final» nunca pisa un valor: texto se concatena; cifras no se escriben */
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
        if (agregar) { /* «Agregar al final» nunca pisa un valor: texto se concatena; cifras no se escriben */
          if (id === "nota-pron") v = previo + "; " + t;
          else { showToast(nom + " ya tiene valor; usa «Reemplazar» para cambiarlo."); return false; }
        }
        e.value = v;
        e.dispatchEvent(new Event("input", { bubbles: true }));
        e.dispatchEvent(new Event("change", { bubbles: true }));
        return true;
      }""",
    1,
    "mg raScribeWrite boolean return",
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
            specialty: "mg",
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
    "mg raScribeTranscribe + raScribeSend signal",
)

txt = rep(
    txt,
    "            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend",
    "            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend,\n            audio: { enabled: true }, transcribe: raScribeTranscribe",
    1,
    "mg RAScribe.mount audio opt-in",
)

txt = rep(
    txt,
    """          ["v1.6.13 Escriba: RAScribe 1.0 cargado, botón montado en la Nota y autodiagnóstico del núcleo 12/12 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.0.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 12 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],""",
    """          ["v1.6.15 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.1.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 18 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],""",
    1,
    "mg selftest RAScribe 1.1 version + 18/18",
)

txt = rep(
    txt,
    '        const tests = [\n          ["v1.6.14 Expediente:',
    '        const tests = [\n'
    '          ["v1.6.15 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {\n'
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
    '          ["v1.6.15 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {\n'
    '            const okW = RAScribe.validateTranscribeResponse({ text: "paciente con tos", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;\n'
    '            const badG = RAScribe.validateTranscribeResponse({ text: "paciente con tos", model: "gemini-2.5-flash" }).ok === false;\n'
    '            const badE = RAScribe.validateTranscribeResponse({ text: "paciente con tos", model: "" }).ok === false;\n'
    '            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "mg", 0, 1);\n'
    '            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "mg";\n'
    '          }],\n'
    '          ["v1.6.15 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {\n'
    '            const fc = $("nv-fc"), pFc = fc.value;\n'
    '            try {\n'
    '              fc.value = "88";\n'
    '              const refused = raScribeWrite("nv-fc", "72", "insertar") === false && fc.value === "88";\n'
    '              const accepted = raScribeWrite("nv-fc", "72", "reemplazar") === true && fc.value === "72";\n'
    '              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;\n'
    '              return refused && accepted && bad;\n'
    '            } finally { fc.value = pFc; }\n'
    '          }],\n'
    '          ["v1.6.15 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {\n'
    '            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "mg", core: RAC });\n'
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
    '            return br.task === "scribe" && !/audio|inlineData/i.test(brJson) && gotSig === ac.signal && noAudioLs;\n'
    '          }],\n'
    '          ["v1.6.14 Expediente:',
    1,
    "mg selftests 117-120",
)

p.write_text(txt, encoding="utf-8")

# 2) apps/mg/sw.js -> v1.6.15 + ra-scribe-1.1
sw_p = ROOT / "apps" / "mg" / "sw.js"
sw = sw_p.read_text(encoding="utf-8")
sw = rep(sw, "MG Assist v1.6.14", "MG Assist v1.6.15", 1, "mg sw comment")
sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.6.14";', 'const CACHE_NAME = "mg-assist-v1.6.15";', 1, "mg sw CACHE_NAME")
sw = rep(sw, "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.1.js", 1, "mg sw scribe js")
sw = rep(sw, "../../core/ra-scribe-1.0.css", "../../core/ra-scribe-1.1.css", 1, "mg sw scribe css")
sw_p.write_text(sw, encoding="utf-8")

print("OK: mg v1.6.15 patched")
