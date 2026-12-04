#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase 6b: lleva RACore 1.1 (perfil ra-estricto + vista previa «Esto es lo que va a la IA» + falla cerrada)
a Psiq (v1.5, 48), Urg (v1.4, 55), Geri (v1.4, 48) y Anest (v1.5, 54).
Actualiza sw.js, Hub (index.html), docs y pruebas/e2e_ra.cjs.
Uso: patch_fase6b_racore11.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:100]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


MODAL_CSS_STD = """    .modal-backdrop.open { display: flex; }
    .ai-prev-text { white-space: pre-wrap; word-break: break-word; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; background: var(--tint-1); border: 1px solid var(--line-2); border-radius: 14px; padding: 12px; max-height: 38vh; overflow-y: auto; margin: 0; color: var(--text); }
    .ai-mark { background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--gold-text); border-radius: 6px; padding: 0 3px; font-weight: 700; }
    .ai-prev-list { margin: 6px 0 0; padding-left: 18px; font-size: 13px; color: var(--text-2); }"""

MODAL_HTML_STD = """  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA (anonimizado estricto RACore 1.1; cero alert/confirm nativo) -->
  <div class="modal-backdrop" id="modal-ai-preview">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ai-preview-title">
      <div class="modal-grab"></div>
      <div class="modal-head"><h3 id="ai-preview-title"><svg class="ic gold"><use href="#i-shield"/></svg> Esto es lo que va a la IA</h3><button type="button" class="icon-round" id="btn-close-ai-preview" aria-label="Cancelar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <div id="ai-preview-body"></div>
      <div class="btn-duo" style="margin-top:14px">
        <button type="button" class="btn btn-secondary" id="btn-ai-preview-cancel">Cancelar</button>
        <button type="button" class="btn btn-primary" id="btn-ai-preview-send">Enviar</button>
      </div>
    </div>
  </div>"""


def make_helpers_std(esc_fn, known_fn_body, var_kw="const"):
    return f"""    /* Anonimizado estricto (RACore 1.1, perfil ra-estricto). TODO texto que sale a la IA pasa por aiGuard. */
    function aiKnown() {{
      {known_fn_body}
    }}
    function aiPrepare(partes) {{
      if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") return null;
      try {{ return RAC.pii.prepareForAi(partes, {{ profile: "ra-estricto", known: aiKnown() }}); }}
      catch (_) {{ return {{ ok: false, blocked: true, text: [], redactions: [], blockReasons: ["error"], warnings: [] }}; }}
    }}
    {var_kw} AI_BLOQUEO_MSG = "Quedó un dato que identifica al paciente: corrige el texto.";
    function aiGuard(args) {{
      {var_kw} out = Object.assign({{}}, args || {{}});
      {var_kw} strs = [], sets = [];
      function take(v, set) {{ if (typeof v === "string") {{ strs.push(v); sets.push(set); }} }}
      take(out.prompt, function (v) {{ out.prompt = v; }});
      take(out.note, function (v) {{ out.note = v; }});
      take(out.context, function (v) {{ out.context = v; }});
      if (typeof out.systemInstruction === "string") {{
        take(out.systemInstruction, function (v) {{ out.systemInstruction = v; }});
      }} else if (out.systemInstruction && Array.isArray(out.systemInstruction.parts)) {{
        out.systemInstruction = Object.assign({{}}, out.systemInstruction, {{
          parts: out.systemInstruction.parts.map(function (p) {{ return Object.assign({{}}, p); }})
        }});
        out.systemInstruction.parts.forEach(function (p) {{ take(p.text, function (v) {{ p.text = v; }}); }});
      }}
      if (Array.isArray(out.contents)) {{
        out.contents = out.contents.map(function (c) {{
          return Object.assign({{}}, c, {{ parts: Array.isArray(c && c.parts) ? c.parts.map(function (p) {{ return Object.assign({{}}, p); }}) : (c && c.parts) }});
        }});
        out.contents.forEach(function (c) {{
          if (Array.isArray(c.parts)) c.parts.forEach(function (p) {{ take(p.text, function (v) {{ p.text = v; }}); }});
        }});
      }}
      {var_kw} r = aiPrepare(strs);
      if (!r) raNeedCore();
      if (!r.ok || r.blocked) {{ showToast(AI_BLOQUEO_MSG); throw new Error(AI_BLOQUEO_MSG); }}
      sets.forEach(function (s, i) {{ s(r.text[i]); }});
      return out;
    }}
    function aiMarcar(txt) {{
      return {esc_fn}(txt).replace(/\\[[A-ZÁÉÍÓÚÜÑ_]+\\]/g, '<mark class="ai-mark">$&</mark>').replace(/(^|[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ])((?:[A-ZÁÉÍÓÚÜÑ]\\.){{2,}})/g, '$1<mark class="ai-mark">$2</mark>');
    }}
    function aiPreview(r) {{
      return new Promise(function (resolve) {{
        {var_kw} m = $("modal-ai-preview"), body = $("ai-preview-body"), send = $("btn-ai-preview-send"), cancel = $("btn-ai-preview-cancel"), x = $("btn-close-ai-preview");
        {var_kw} bloq = !r || r.blocked || !r.ok;
        var h = "";
        if (bloq) {{
          {var_kw} why = ((r && r.blockReasons) || []).map(function (s) {{ return {esc_fn}(s); }}).join(", ");
          h += '<div class="alert danger"><strong>' + {esc_fn}(AI_BLOQUEO_MSG) + "</strong>" + (why ? "<br>Motivo: " + why + "." : "") + " No se envió nada.</div>";
        }} else {{
          h += '<p class="cfg-help">Revisa el texto exacto, ya redactado. Los datos marcados se cambiaron antes de salir.</p>';
          h += '<div class="mini-label">Texto que se enviará</div><pre class="ai-prev-text" id="ai-preview-text">' + aiMarcar((r.text || []).join("\\n\\n")) + "</pre>";
          {var_kw} reds = (r.redactions || []).filter(function (z) {{ return z && z.count > 0; }});
          h += '<div class="mini-label">Redacciones (' + reds.length + ")</div>";
          h += reds.length ? '<ul class="ai-prev-list">' + reds.map(function (z) {{ return "<li>" + {esc_fn}(z.tipo) + " → " + {esc_fn}(z.marca) + " × " + {esc_fn}(z.count) + "</li>"; }}).join("") + "</ul>" : '<p class="cfg-help">Ninguna: el texto no tenía datos que identifiquen al paciente.</p>';
          {var_kw} ws = r.warnings || [];
          if (ws.length) h += '<div class="mini-label">Avisos</div><div class="alert warn">Revisa por si es un dato personal que no se pudo confirmar:<ul class="ai-prev-list">' + ws.map(function (w) {{ return "<li>" + {esc_fn}(w.tipo) + (w.muestra ? ": «" + {esc_fn}(w.muestra) + "»" : "") + "</li>"; }}).join("") + "</ul></div>";
        }}
        body.innerHTML = h;
        send.style.display = bloq ? "none" : "";
        cancel.textContent = bloq ? "Entendido" : "Cancelar";
        m.classList.add("open");
        function done(v) {{ m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; resolve(v); }}
        send.onclick = function () {{ done(true); }};
        cancel.onclick = function () {{ done(false); }};
        x.onclick = function () {{ done(false); }};
      }});
    }}"""


# ============================================================ 1. PSIQ v1.4 -> v1.5 (44 -> 48)
ps = Doc("apps/psiq/index.html")
ps.rep("Psiq Assist v1.4 · Extensiones mínimas compatibles Base44",
       "Psiq Assist v1.5 · Extensiones mínimas compatibles Base44")
ps.rep('<h1>Psiq Assist <span class="ver-chip">PSIQ · v1.4</span></h1>',
       '<h1>Psiq Assist <span class="ver-chip">PSIQ · v1.5</span></h1>')
ps.rep('<div class="foot-name">Psiq Assist v1.4 · Resident Assist Ecosystem</div>',
       '<div class="foot-name">Psiq Assist v1.5 · Resident Assist Ecosystem</div>')
ps.rep("<h4>4. Suite de 44 Pruebas Determinísticas</h4>",
       "<h4>4. Suite de 48 Pruebas Determinísticas</h4>")
ps.rep("Ejecutar 44 pruebas determinísticas",
       "Ejecutar 48 pruebas determinísticas")
ps.rep("// 14. SUITE DE 44 PRUEBAS DETERMINÍSTICAS OFFLINE",
       "// 14. SUITE DE 48 PRUEBAS DETERMINÍSTICAS OFFLINE")
ps.rep('      version: "1.4",\n', '      version: "1.5",\n')
ps.rep('<script src="../../core/ra-core-1.0.js"></script>',
       '<script src="../../core/ra-core-1.1.js"></script>')
ps.rep("    .modal-backdrop.open { display: flex; }", MODAL_CSS_STD)
ps.rep("  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->",
       MODAL_HTML_STD + "\n\n  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->")

PSIQ_HELPERS = make_helpers_std(
    "escapeHtml",
    'return { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };'
)

ps.rep("""    // Puente IA Cloudflare Worker (Pulir Nota + Vision IA)
    async function callAiBridge(payload) {
      if (!RAC) raNeedCore();""",
       PSIQ_HELPERS + """

    // Puente IA Cloudflare Worker (Pulir Nota + Vision IA)
    async function callAiBridge(payload) {
      if (!RAC) raNeedCore();
      payload = aiGuard(payload); /* v1.5: único punto de salida (ra-estricto); si bloquea, lanza y no hay fetch */""")

ps.rep("""    async function polishNoteWithAI() {
      const draft = $("nota-output").value.trim() || $("nota-raw").value.trim();
      if (!draft) {
        showToast("Primero redacta o arma la nota antes de pulir con IA.");
        return;
      }
      const pii = detectPII(draft);
      if (pii.length) {
        showToast("Retira PII (" + pii.join(", ") + ") antes de enviar a IA.");
        return;
      }
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const btn = $("btn-nota-ai");
      btn.disabled = true;
      showToast("Puliendo redacción clínica con IA...");
      try {
        const polished = await callAiBridge({
          specialty: "psiquiatria",
          task: "polish_note",
          systemInstruction: {
            parts: [{ text: "Pule la siguiente nota psiquiátrica NOM-004-SSA3-2012 en español de México. PROHIBIDO inventar hallazgos del Examen Mental, modificar dosis o eliminar marcadores [NO REFERIDO]." }]
          },
          contents: [{ role: "user", parts: [{ text: draft }] }],
          generationConfig: { temperature: 0.15, maxOutputTokens: 2048 }
        });""",
       """    async function polishNoteWithAI() {
      const draft = $("nota-output").value.trim() || $("nota-raw").value.trim();
      if (!draft) {
        showToast("Primero redacta o arma la nota antes de pulir con IA.");
        return;
      }
      if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") { showToast(RA_CORE_MSG); return; }
      const prep = aiPrepare([draft]); /* v1.5: ra-estricto + vista previa obligatoria */
      if (!prep) { showToast(RA_CORE_MSG); return; }
      if (!(await aiPreview(prep))) return;
      const safeDraft = prep.text[0];
      const btn = $("btn-nota-ai");
      btn.disabled = true;
      showToast("Puliendo redacción clínica con IA...");
      try {
        const polished = await callAiBridge({
          specialty: "psiquiatria",
          task: "polish_note",
          systemInstruction: {
            parts: [{ text: "Pule la siguiente nota psiquiátrica NOM-004-SSA3-2012 en español de México. PROHIBIDO inventar hallazgos del Examen Mental, modificar dosis o eliminar marcadores [NO REFERIDO]." }]
          },
          contents: [{ role: "user", parts: [{ text: safeDraft }] }],
          generationConfig: { temperature: 0.15, maxOutputTokens: 2048 }
        });""")

PSIQ_TESTS = r'''        ["45. v1.5: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt y contents)", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. PHQ-9 12/27";
            callAiBridge({ task: "polish_note", prompt: t }).catch(() => {});
            callAiBridge({ task: "polish_note", contents: [{ role: "user", parts: [{ text: t }] }], systemInstruction: { parts: [{ text: "Nota de " + t }] } }).catch(() => {});
            const todo = bodies.join("|").toLowerCase();
            return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) &&
              bodies[0].indexOf("PHQ-9 12/27") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["46. v1.5: bloqueo — residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {
          const realFetch = window.fetch, bodies = [], bloq = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            ["Familiar al 55 00 00 00 00, QTc 440 ms", "12345678901234"].forEach((t) => {
              const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
              callAiBridge({ prompt: t }).catch(() => {});
            });
            const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
            aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
            const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
            $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
            return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["47. v1.5: negativo clínico — «PHQ-9 12/27, QTc 430 ms, Litio 0.8 mEq/L, Madre: DM2» llega intacto y la vista previa escapa el HTML", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "PHQ-9 12/27, QTc 430 ms, Litio 0.8 mEq/L, Madre: DM2";
            const r = aiPrepare([t]);
            callAiBridge({ prompt: t }).catch(() => {});
            const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
            aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
            const html = $("ai-preview-body").innerHTML, escOk = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
            $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
            return !!r && r.ok && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && escOk;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["48. v1.5: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
          const sv = RAC, realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            RAC = null;
            const a = aiPrepare(["PHQ-9 10/27"]); callAiBridge({ prompt: "PHQ-9 10/27" }).catch(() => {});
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect } };
            const b = aiPrepare(["PHQ-9 10/27"]); callAiBridge({ prompt: "PHQ-9 10/27" }).catch(() => {});
            const toastB = $("toast").textContent;
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
            const c = aiPrepare(["PHQ-9 10/27"]); callAiBridge({ prompt: "PHQ-9 10/27" }).catch(() => {});
            return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
              Array.from(document.scripts).some((s) => /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""));
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }]'''

ps.rep("""            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }]
      ];""",
       """            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
""" + PSIQ_TESTS + """
      ];""")
ps.save()

ps_sw = Doc("apps/psiq/sw.js")
ps_sw.rep("Psiq Assist v1.4", "Psiq Assist v1.5")
ps_sw.rep('const CACHE_NAME = "psiq-assist-v1.4";', 'const CACHE_NAME = "psiq-assist-v1.5";')
ps_sw.rep('"../../core/ra-core-1.0.js"', '"../../core/ra-core-1.1.js"')
ps_sw.save()


# ============================================================ 2. URG v1.3 -> v1.4 (51 -> 55)
ug = Doc("apps/urg/index.html")
ug.rep("/* ---------- Urg Assist v1.3 — Extensiones Base44 ---------- */",
       "/* ---------- Urg Assist v1.4 — Extensiones Base44 ---------- */")
ug.rep("<strong>Urg Assist v1.3 · Motor determinístico offline</strong>",
       "<strong>Urg Assist v1.4 · Motor determinístico offline</strong>")
ug.rep("<strong>Urg Assist v1.3</strong> · Resident Assist",
       "<strong>Urg Assist v1.4</strong> · Resident Assist")
ug.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.3</span></h3>',
       '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.4</span></h3>')
ug.rep("<!-- Suite de 51 pruebas determinísticas -->",
       "<!-- Suite de 55 pruebas determinísticas -->")
ug.rep("<h4>Autodiagnóstico Clínico Determinístico (51 pruebas)</h4>",
       "<h4>Autodiagnóstico Clínico Determinístico (55 pruebas)</h4>")
ug.rep('var APP_VERSION = "1.3.0";', 'var APP_VERSION = "1.4.0";')
ug.rep("* 11. SUITE DE 51 PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)",
       "* 11. SUITE DE 55 PRUEBAS DETERMINÍSTICAS (AJUSTES → AUTODIAGNÓSTICO)")
ug.rep('<script src="../../core/ra-core-1.0.js"></script>',
       '<script src="../../core/ra-core-1.1.js"></script>')
ug.rep("    .modal-backdrop.open { display: flex; }", MODAL_CSS_STD)
ug.rep("  <!-- MODAL 4B: VISION IA — PRIVACIDAD Y RECORTE ANTES DE ENVIAR (CERO alert/confirm NATIVO) -->",
       MODAL_HTML_STD + "\n\n  <!-- MODAL 4B: VISION IA — PRIVACIDAD Y RECORTE ANTES DE ENVIAR (CERO alert/confirm NATIVO) -->")

URG_HELPERS = make_helpers_std(
    "esc",
    'return { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };',
    var_kw="var"
)

ug.rep("""  async function callAiBridge(payload) {
    if (!RAC) raNeedCore();
    var cfg = getAiConfig();
    var url = String(cfg.url || "").trim();
    if (!url) {
      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");
    }
    var headers = RAC.bridge.headers(cfg.token, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" });
    var reqBody = Object.assign({ specialty: "urgencias", model: cfg.model || "gemini-2.5-flash" }, payload);""",
       URG_HELPERS + """

  async function callAiBridge(payload) {
    if (!RAC) raNeedCore();
    var cfg = getAiConfig();
    var url = String(cfg.url || "").trim();
    if (!url) {
      throw new Error("Configura la URL de tu Puente Cloudflare Worker en Ajustes → Puente IA.");
    }
    var headers = RAC.bridge.headers(cfg.token, { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" });
    var reqBody = Object.assign({ specialty: "urgencias", model: cfg.model || "gemini-2.5-flash" }, payload);
    reqBody = aiGuard(reqBody); /* v1.4: único punto de salida (ra-estricto); no toca imageBase64 */""")

ug.rep("""    $("btn-note-ai").addEventListener("click", async function () {
      var current = $("note-final-text").value.trim() || buildNom004Note();
      var clean = scrubPiiPure(current);
      if (clean !== current) {
        $("note-final-text").value = clean;
        updatePiiIndicator();
        showToast("Se anonimizó PII automáticamente antes de enviar a IA.");
      }
      var btn = $("btn-note-ai");""",
       """    $("btn-note-ai").addEventListener("click", async function () {
      var current = $("note-final-text").value.trim() || buildNom004Note();
      if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") { showToast(RA_CORE_MSG); return; }
      var prep = aiPrepare([current]); /* v1.4: ra-estricto + vista previa obligatoria */
      if (!prep) { showToast(RA_CORE_MSG); return; }
      if (!(await aiPreview(prep))) return;
      var clean = prep.text[0];
      if (clean !== current) {
        $("note-final-text").value = clean;
        updatePiiIndicator();
        showToast("Se anonimizó PII automáticamente antes de enviar a IA.");
      }
      var btn = $("btn-note-ai");""")

ug.rep("""    $("btn-sbar-ai").addEventListener("click", async function () {
      var raw = scrubPiiPure($("sbar-output").value || buildSbarText());
      var btn = $("btn-sbar-ai");""",
       """    $("btn-sbar-ai").addEventListener("click", async function () {
      var sbarSrc = $("sbar-output").value || buildSbarText();
      if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") { showToast(RA_CORE_MSG); return; }
      var prep = aiPrepare([sbarSrc]); /* v1.4: ra-estricto + vista previa obligatoria */
      if (!prep) { showToast(RA_CORE_MSG); return; }
      if (!(await aiPreview(prep))) return;
      var raw = prep.text[0];
      var btn = $("btn-sbar-ai");""")

URG_TESTS = r'''    /* 52: v1.4 · centinela */
    var rf52 = window.fetch, b52 = [], ok52 = false;
    var bu52 = localStorage.getItem("ra_v1_proxy_url"), bt52 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b52.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      var t52 = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TA 120/80";
      callAiBridge({ action: "polish", note: t52 }).catch(function () {});
      callAiBridge({ action: "vision", context: t52, imageBase64: "QUJDREVGRw==", mimeType: "image/jpeg" }).catch(function () {});
      var todo52 = b52.join("|").toLowerCase();
      ok52 = b52.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every(function (s) { return todo52.indexOf(s) === -1; }) &&
        b52[0].indexOf("TA 120/80") !== -1 && b52[0].indexOf("[CURP]") !== -1 && b52[0].indexOf("[TEL]") !== -1 && b52[0].indexOf("Z.C.P.") !== -1 &&
        b52[1].indexOf("QUJDREVGRw==") !== -1;
    } finally {
      window.fetch = rf52;
      if (bu52 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu52);
      if (bt52 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt52);
    }
    check("52. v1.4: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (y imageBase64 queda intacto)", ok52, ok52 ? "centinela OK" : "fuga en fetch");

    /* 53: v1.4 · bloqueo */
    var rf53 = window.fetch, b53 = [], bl53 = [], sinEnv53 = false;
    var bu53 = localStorage.getItem("ra_v1_proxy_url"), bt53 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b53.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      ["Familiar al 55 00 00 00 00, TA 120/80", "12345678901234"].forEach(function (t) {
        var r = aiPrepare([t]); bl53.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
        callAiBridge({ action: "polish", note: t }).catch(function () {});
      });
      var m53 = $("modal-ai-preview"), had53 = m53.classList.contains("open");
      aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
      sinEnv53 = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
      $("btn-ai-preview-cancel").click(); m53.classList.toggle("open", had53); $("btn-ai-preview-send").style.display = "";
    } finally {
      window.fetch = rf53;
      if (bu53 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu53);
      if (bt53 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt53);
    }
    check("53. v1.4: bloqueo — residuo fuerte no envía nada y la vista previa no tiene botón Enviar", b53.length === 0 && bl53.every(Boolean) && sinEnv53, sinEnv53 ? "bloqueo OK" : "falló bloqueo");

    /* 54: v1.4 · negativo clínico + escape HTML */
    var rf54 = window.fetch, b54 = [], ok54 = false;
    var bu54 = localStorage.getItem("ra_v1_proxy_url"), bt54 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b54.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      var t54 = "TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar";
      var r54 = aiPrepare([t54]);
      callAiBridge({ action: "polish", note: t54 }).catch(function () {});
      var m54 = $("modal-ai-preview"), had54 = m54.classList.contains("open");
      aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
      var h54 = $("ai-preview-body").innerHTML;
      var esc54 = h54.indexOf("<img") === -1 && h54.indexOf("&lt;img") !== -1 && h54.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
      $("btn-ai-preview-cancel").click(); m54.classList.toggle("open", had54);
      ok54 = !!r54 && r54.ok && r54.text[0] === t54 && r54.redactions.length === 0 && b54.length === 1 && b54[0].indexOf(t54) !== -1 && esc54;
    } finally {
      window.fetch = rf54;
      if (bu54 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu54);
      if (bt54 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt54);
    }
    check("54. v1.4: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2» llega intacto y la vista previa escapa el HTML", ok54, ok54 ? "negativo + escape OK" : "falló negativo/escape");

    /* 55: v1.4 · falla cerrada sin prepareForAi */
    var sv55 = RAC, rf55 = window.fetch, b55 = [], ok55 = false;
    var bu55 = localStorage.getItem("ra_v1_proxy_url"), bt55 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b55.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      RAC = null;
      var a55 = aiPrepare(["TA 120/80"]); callAiBridge({ action: "polish", note: "TA 120/80" }).catch(function () {});
      RAC = { keys: sv55.keys, rol: sv55.rol, crypto: sv55.crypto, bridge: sv55.bridge, pii: { detect: sv55.pii.detect, scrub: sv55.pii.scrub } };
      var p55 = aiPrepare(["TA 120/80"]); callAiBridge({ action: "polish", note: "TA 120/80" }).catch(function () {});
      var toast55 = $("toast").textContent;
      RAC = { keys: sv55.keys, rol: sv55.rol, crypto: sv55.crypto, bridge: sv55.bridge, pii: { prepareForAi: function () { throw new Error("falla"); } } };
      var c55 = aiPrepare(["TA 120/80"]); callAiBridge({ action: "polish", note: "TA 120/80" }).catch(function () {});
      ok55 = a55 === null && p55 === null && toast55 === RA_CORE_MSG && !!c55 && c55.blocked === true && c55.ok === false && b55.length === 0 &&
        Array.from(document.scripts).some(function (s) { return /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""); });
    } finally {
      RAC = sv55; window.fetch = rf55;
      if (bu55 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu55);
      if (bt55 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt55);
    }
    check("55. v1.4: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", ok55, ok55 ? "falla cerrada OK" : "falló cierre sin prepareForAi");'''

ug.rep("""    check("51. v1.3: modo seguro sin núcleo — bombas e infusiones siguen; IA, rol y respaldo fallan cerrado y no mandan nada",
      ok51, ok51 ? "modo seguro cerrado OK" : "falló guardia sin núcleo");

    var passed = results.filter(function (r) { return r.pass; }).length;""",
       """    check("51. v1.3: modo seguro sin núcleo — bombas e infusiones siguen; IA, rol y respaldo fallan cerrado y no mandan nada",
      ok51, ok51 ? "modo seguro cerrado OK" : "falló guardia sin núcleo");

""" + URG_TESTS + """

    var passed = results.filter(function (r) { return r.pass; }).length;""")
ug.save()

ug_sw = Doc("apps/urg/sw.js")
ug_sw.rep("Urg Assist v1.3", "Urg Assist v1.4")
ug_sw.rep('const CACHE_NAME = "urg-assist-v1.3";', 'const CACHE_NAME = "urg-assist-v1.4";')
ug_sw.rep('"../../core/ra-core-1.0.js"', '"../../core/ra-core-1.1.js"')
ug_sw.save()


# ============================================================ 3. GERI v1.3 -> v1.4 (44 -> 48)
ge = Doc("apps/geri/index.html")
ge.rep("Geri Assist v1.3 · Arquitectura Base44 (Resident Assist)",
       "Geri Assist v1.4 · Arquitectura Base44 (Resident Assist)")
ge.rep('<h1>Geri Assist <span class="ver-chip">GERI · v1.3</span></h1>',
       '<h1>Geri Assist <span class="ver-chip">GERI · v1.4</span></h1>')
ge.rep('<p class="foot-name">Geri Assist v1.3 · Resident Assist (residentassist.app)</p>',
       '<p class="foot-name">Geri Assist v1.4 · Resident Assist (residentassist.app)</p>')
ge.rep("<h4>Autodiagnóstico Clínico Determinístico (44 pruebas)</h4>",
       "<h4>Autodiagnóstico Clínico Determinístico (48 pruebas)</h4>")
ge.rep("Ejecutar 44 pruebas determinísticas",
       "Ejecutar 48 pruebas determinísticas")
ge.rep('      version: "1.3",\n', '      version: "1.4",\n')
ge.rep("// 14. SUITE DE 44 PRUEBAS DETERMINÍSTICAS OFFLINE",
       "// 14. SUITE DE 48 PRUEBAS DETERMINÍSTICAS OFFLINE")
ge.rep('<script src="../../core/ra-core-1.0.js"></script>',
       '<script src="../../core/ra-core-1.1.js"></script>')
ge.rep("    .modal-backdrop.open { display: flex; }", MODAL_CSS_STD)
ge.rep("  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->",
       MODAL_HTML_STD + "\n\n  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->")

GERI_HELPERS = make_helpers_std(
    "escHtml",
    'return { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };'
)

ge.rep("""    async function callWorkerAI(payload) {
      if (!RAC) raNeedCore();
      const cfg = raAiGet();
      const url = RAC.bridge.normalizeUrl(cfg.url);
      const token = String(cfg.token || "").trim();
      if (!url || !token) {
        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");
      }
      const resp = await fetch(url + "/api/ai", {
        method: "POST",
        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" }),
        body: JSON.stringify(Object.assign({ specialty: "geriatria" }, payload))
      });""",
       GERI_HELPERS + """

    async function callWorkerAI(payload) {
      if (!RAC) raNeedCore();
      payload = aiGuard(payload); /* v1.4: único punto de salida (ra-estricto); no toca imageBase64 */
      const cfg = raAiGet();
      const url = RAC.bridge.normalizeUrl(cfg.url);
      const token = String(cfg.token || "").trim();
      if (!url || !token) {
        throw new Error("Configura primero la URL del Worker y el Token en Ajustes.");
      }
      const resp = await fetch(url + "/api/ai", {
        method: "POST",
        headers: RAC.bridge.headers(token, { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" }),
        body: JSON.stringify(Object.assign({ specialty: "geriatria" }, payload))
      });""")

ge.rep("""    async function polishNotaWithAI() {
      const current = ($("nota-output").value || "").trim() || ($("nota-input").value || "").trim();
      if (!current) {
        showToast("Primero genera o redacta la nota antes de pulir con IA.");
        return;
      }
      const pii = GERI.detectPII(current);
      if (pii.length) {
        showToast("Elimina PII detectada (" + pii.join(", ") + ") antes de enviar a IA.");
        return;
      }
      if (!RAC) { showToast(RA_CORE_MSG); return; }
      const btn = $("btn-nota-ai");
      btn.disabled = true;
      showToast("Puliendo nota con IA geriátrica...");
      try {
        const res = await callWorkerAI({
          task: "polish_note",
          prompt: "Pule esta nota de Geriatría conforme a NOM-004-SSA3-2012 manteniendo exactamente las cifras y etiquetas [NO REFERIDO]:\\n\\n" + current
        });""",
       """    async function polishNotaWithAI() {
      const current = ($("nota-output").value || "").trim() || ($("nota-input").value || "").trim();
      if (!current) {
        showToast("Primero genera o redacta la nota antes de pulir con IA.");
        return;
      }
      if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") { showToast(RA_CORE_MSG); return; }
      const prep = aiPrepare([current]); /* v1.4: ra-estricto + vista previa obligatoria */
      if (!prep) { showToast(RA_CORE_MSG); return; }
      if (!(await aiPreview(prep))) return;
      const safeNota = prep.text[0];
      const btn = $("btn-nota-ai");
      btn.disabled = true;
      showToast("Puliendo nota con IA geriátrica...");
      try {
        const res = await callWorkerAI({
          task: "polish_note",
          prompt: "Pule esta nota de Geriatría conforme a NOM-004-SSA3-2012 manteniendo exactamente las cifras y etiquetas [NO REFERIDO]:\\n\\n" + safeNota
        });""")

GERI_TESTS = r'''        ["45. v1.4: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (y imageBase64 queda intacto)", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. Barthel 60/100";
            callWorkerAI({ task: "polish_note", prompt: t }).catch(() => {});
            callWorkerAI({ task: "vision", prompt: t, imageBase64: "QUJDREVGRw==", imageMimeType: "image/jpeg" }).catch(() => {});
            const todo = bodies.join("|").toLowerCase();
            return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) &&
              bodies[0].indexOf("Barthel 60/100") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1 &&
              bodies[1].indexOf("QUJDREVGRw==") !== -1;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["46. v1.4: bloqueo — residuo fuerte no envía nada y la vista previa no tiene botón Enviar", () => {
          const realFetch = window.fetch, bodies = [], bloq = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            ["Familiar al 55 00 00 00 00, Barthel 60/100", "12345678901234"].forEach((t) => {
              const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
              callWorkerAI({ task: "polish_note", prompt: t }).catch(() => {});
            });
            const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
            aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
            const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
            $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
            return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["47. v1.4: negativo clínico — «Barthel 60/100, TFG 42 mL/min, CAM negativo, Madre: DM2» llega intacto y la vista previa escapa el HTML", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "Barthel 60/100, TFG 42 mL/min, CAM negativo, Madre: DM2";
            const r = aiPrepare([t]);
            callWorkerAI({ task: "polish_note", prompt: t }).catch(() => {});
            const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
            aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
            const html = $("ai-preview-body").innerHTML, escOk = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
            $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
            return !!r && r.ok && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && escOk;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["48. v1.4: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
          const sv = RAC, realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            RAC = null;
            const a = aiPrepare(["Barthel 60/100"]); callWorkerAI({ prompt: "Barthel 60/100" }).catch(() => {});
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect } };
            const b = aiPrepare(["Barthel 60/100"]); callWorkerAI({ prompt: "Barthel 60/100" }).catch(() => {});
            const toastB = $("toast").textContent;
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
            const c = aiPrepare(["Barthel 60/100"]); callWorkerAI({ prompt: "Barthel 60/100" }).catch(() => {});
            return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
              Array.from(document.scripts).some((s) => /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""));
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt);
          }
        }]'''
# oops fix typo bt -> bkT in GERI_TESTS
GERI_TESTS = GERI_TESTS.replace("bkT === null) localStorage.removeItem(\"ra_v1_proxy_token\"); else localStorage.setItem(\"ra_v1_proxy_token\", bt);",
                                'bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);')

ge.rep("""            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }]
      ];""",
       """            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
""" + GERI_TESTS + """
      ];""")
ge.save()

ge_sw = Doc("apps/geri/sw.js")
ge_sw.rep("Geri Assist v1.3", "Geri Assist v1.4")
ge_sw.rep('const CACHE_NAME = "geri-assist-v1.3";', 'const CACHE_NAME = "geri-assist-v1.4";')
ge_sw.rep('"../../core/ra-core-1.0.js"', '"../../core/ra-core-1.1.js"')
ge_sw.save()


# ============================================================ 4. ANEST v1.4 -> v1.5 (50 -> 54)
an = Doc("apps/anest/index.html")
an.rep("<title>Anest Assist v1.4 — Guardia de Anestesiología (México)</title>",
       "<title>Anest Assist v1.5 — Guardia de Anestesiología (México)</title>")
an.rep('/* Anest Assist v1.4 · Tema "Base44"', '/* Anest Assist v1.5 · Tema "Base44"')
an.rep('<div class="brand-title">Anest Assist <span class="badge accent">v1.4</span></div>',
       '<div class="brand-title">Anest Assist <span class="badge accent">v1.5</span></div>')
an.rep("Autodiagnóstico (50 pruebas).", "Autodiagnóstico (54 pruebas).")
an.rep('<button class="chip-btn" data-gview="tests">Pruebas (50)</button>',
       '<button class="chip-btn" data-gview="tests">Pruebas (54)</button>')
an.rep("Anest Assist v1.4 · Anestesiología (México) · Caché <code>anest-assist-v1.4</code>",
       "Anest Assist v1.5 · Anestesiología (México) · Caché <code>anest-assist-v1.5</code>")
an.rep('version: "1.4",\n', 'version: "1.5",\n')
an.rep('cacheName: "anest-assist-v1.4",\n', 'cacheName: "anest-assist-v1.5",\n')
an.rep("PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · 50 PRUEBAS",
       "PESTAÑA 5: LABS/GASO · VISION IA · SBAR · HISTORIAL · ROL · 54 PRUEBAS")
an.rep("PRODID:-//Anest Assist v1.4//ES-MX//EN", "PRODID:-//Anest Assist v1.5//ES-MX//EN")
an.rep("BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (50 PRUEBAS)",
       "BATERÍA DE AUTODIAGNÓSTICO DETERMINÍSTICO (54 PRUEBAS)")
an.rep('''t("01. CACHE_NAME === 'anest-assist-v1.4'", ANEST_CFG.cacheName === "anest-assist-v1.4");''',
       '''t("01. CACHE_NAME === 'anest-assist-v1.5'", ANEST_CFG.cacheName === "anest-assist-v1.5");''')
an.rep('ANEST_CFG.version === "1.4"', 'ANEST_CFG.version === "1.5"')
an.rep('<script src="../../core/ra-core-1.0.js"></script>',
       '<script src="../../core/ra-core-1.1.js"></script>')

MODAL_CSS_ANEST = """    .modal-bg.open { display: flex; }
    .ai-prev-text { white-space: pre-wrap; word-break: break-word; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; background: var(--tint-1); border: 1px solid var(--line-2); border-radius: 12px; padding: 12px; max-height: 38vh; overflow-y: auto; margin: 6px 0 0; color: var(--text); }
    .ai-mark { background: var(--gold-soft); border: 1px solid var(--gold-line); color: var(--accent); border-radius: 6px; padding: 0 3px; font-weight: 700; }
    .ai-prev-list { margin: 6px 0 0; padding-left: 18px; font-size: 13px; color: var(--text-2); }
    .ai-prev-lbl { margin-top: 10px; font-size: 12px; font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 0.03em; }"""

MODAL_HTML_ANEST = """  <!-- MODAL VISTA PREVIA ANTES DE ENVIAR A LA IA (anonimizado estricto RACore 1.1; cero alert/confirm nativo) -->
  <div class="modal-bg" id="modal-ai-preview" role="dialog" aria-modal="true" aria-labelledby="ai-preview-title">
    <div class="modal">
      <div class="modal-hd">
        <h2 id="ai-preview-title" style="font-size:17px">Esto es lo que va a la IA</h2>
        <button class="btn sm" id="btn-close-ai-preview" type="button">Cancelar</button>
      </div>
      <div id="ai-preview-body"></div>
      <div class="btn-row" style="margin-top:14px">
        <button class="btn" id="btn-ai-preview-cancel" type="button">Cancelar</button>
        <button class="btn primary" id="btn-ai-preview-send" type="button">Enviar</button>
      </div>
    </div>
  </div>"""

an.rep("    .modal-bg.open { display: flex; }", MODAL_CSS_ANEST)
an.rep("  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->",
       MODAL_HTML_ANEST + "\n\n  <!-- Vision IA: recorte y privacidad antes de analizar (cero alert/confirm nativo) -->")

ANEST_HELPERS = r"""  /* v1.5 · Anonimizado estricto (RACore 1.1, perfil ra-estricto). TODO texto que sale a la IA pasa por aiGuard. */
  function aiKnown() {
    return { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
  }
  function aiPrepare(partes) {
    if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") return null;
    try { return RAC.pii.prepareForAi(partes, { profile: "ra-estricto", known: aiKnown() }); }
    catch (_) { return { ok: false, blocked: true, text: [], redactions: [], blockReasons: ["error"], warnings: [] }; }
  }
  const AI_BLOQUEO_MSG = "Quedó un dato que identifica al paciente: corrige el texto.";
  function aiGuard({ systemText, userParts }) {
    const outParts = Array.isArray(userParts) ? userParts.map((p) => Object.assign({}, p)) : [];
    const strs = [], sets = [];
    if (typeof systemText === "string") { strs.push(systemText); sets.push((v) => { systemText = v; }); }
    outParts.forEach((p) => { if (p && typeof p.text === "string") { strs.push(p.text); sets.push((v) => { p.text = v; }); } });
    const r = aiPrepare(strs);
    if (!r) raNeedCore();
    if (!r.ok || r.blocked) { showToast(AI_BLOQUEO_MSG); throw new Error(AI_BLOQUEO_MSG); }
    sets.forEach((s, i) => s(r.text[i]));
    return { systemText, userParts: outParts };
  }
  function aiMarcar(txt) {
    return esc(txt).replace(/\[[A-ZÁÉÍÓÚÜÑ_]+\]/g, '<mark class="ai-mark">$&</mark>').replace(/(^|[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ])((?:[A-ZÁÉÍÓÚÜÑ]\.){2,})/g, '$1<mark class="ai-mark">$2</mark>');
  }
  function aiPreview(r) {
    return new Promise((resolve) => {
      const m = $("modal-ai-preview"), body = $("ai-preview-body"), send = $("btn-ai-preview-send"), cancel = $("btn-ai-preview-cancel"), x = $("btn-close-ai-preview");
      const bloq = !r || r.blocked || !r.ok;
      let h = "";
      if (bloq) {
        const why = ((r && r.blockReasons) || []).map((s) => esc(s)).join(", ");
        h += '<div class="res-box danger" style="margin-top:0"><strong>' + esc(AI_BLOQUEO_MSG) + "</strong>" + (why ? "<br>Motivo: " + why + "." : "") + " No se envió nada.</div>";
      } else {
        h += '<p style="font-size:13px;color:var(--muted);margin:0 0 8px">Revisa el texto exacto, ya redactado. Los datos marcados se cambiaron antes de salir.</p>';
        h += '<div class="ai-prev-lbl">Texto que se enviará</div><pre class="ai-prev-text" id="ai-preview-text">' + aiMarcar((r.text || []).join("\n\n")) + "</pre>";
        const reds = (r.redactions || []).filter((z) => z && z.count > 0);
        h += '<div class="ai-prev-lbl">Redacciones (' + reds.length + ")</div>";
        h += reds.length ? '<ul class="ai-prev-list">' + reds.map((z) => "<li>" + esc(z.tipo) + " → " + esc(z.marca) + " × " + esc(z.count) + "</li>").join("") + "</ul>" : '<p style="font-size:13px;color:var(--muted);margin:4px 0 0">Ninguna: el texto no tenía datos que identifiquen al paciente.</p>';
        const ws = r.warnings || [];
        if (ws.length) h += '<div class="ai-prev-lbl">Avisos</div><div class="res-box warn" style="margin-top:6px;font-size:13px">Revisa por si es un dato personal que no se pudo confirmar:<ul class="ai-prev-list">' + ws.map((w) => "<li>" + esc(w.tipo) + (w.muestra ? ": «" + esc(w.muestra) + "»" : "") + "</li>").join("") + "</ul></div>";
      }
      body.innerHTML = h;
      send.style.display = bloq ? "none" : "";
      cancel.textContent = bloq ? "Entendido" : "Cancelar";
      m.classList.add("open");
      const done = (v) => { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; resolve(v); };
      send.onclick = () => done(true); cancel.onclick = () => done(false); x.onclick = () => done(false);
    });
  }"""

an.rep("""  // Llamada unificada al Puente Cloudflare (worker specialty: "anest")
  async function callBridgeAI({ systemText, userParts, maxTokens = 2048 }) {
    if (!RAC) raNeedCore();""",
       ANEST_HELPERS + """

  // Llamada unificada al Puente Cloudflare (worker specialty: "anest")
  async function callBridgeAI({ systemText, userParts, maxTokens = 2048 }) {
    if (!RAC) raNeedCore();
    ({ systemText, userParts } = aiGuard({ systemText, userParts })); /* v1.5: único punto de salida (ra-estricto); conserva inlineData */""")

an.rep("""  let pendingAiText = "";
  async function polishNoteWithAI() {
    const raw = $("nota-editor").value.trim();
    if (!raw) { showToast("Escribe o carga una nota primero"); return; }
    const pii = detectAndRedactPII(raw);
    const cleaned = normalizeAnestJargon(pii.sanitized);
    if (!RAC) { showToast(RA_CORE_MSG); return; }
    showToast("Enviando versión anonimizada al puente IA (specialty: anest)...");
    try {
      const out = await callBridgeAI({
        systemText: "Eres médico especialista en Anestesiología en México (NOM-004-SSA3-2012 y NOM-006-SSA3-2011). Mejora redacción clínica, claridad y estructura sin inventar dosis, cifras, signos vitales ni hallazgos. Conserva exactamente todos los números del texto original.",
        userParts: [{ text: cleaned }]
      });
      const numsBefore = extractNumbers(cleaned).join(",");
      const numsAfter = extractNumbers(out).join(",");
      pendingAiText = out;
      $("ai-diff-before").textContent = cleaned;
      $("ai-diff-after").textContent = out;
      $("ai-diff-warn").innerHTML = (pii.hasPII ? `Se anonimizaron ${pii.findings.length} posibles PII antes de enviar. ` : `Sin PII detectada. `) +
        (numsBefore !== numsAfter ? `<strong>ATENCIÓN AUDITOR DE CIFRAS:</strong> Cambió alguna cifra numérica; revisa dosis y signos vitales antes de aceptar.` : `Auditor de cifras: todos los valores numéricos coinciden.`);
      openModal("modal-ai-diff");
    } catch (e) {
      showToast(e.message || "Error al conectar con IA");
    }
  }""",
       """  let pendingAiText = "";
  async function polishNoteWithAI() {
    const raw = $("nota-editor").value.trim();
    if (!raw) { showToast("Escribe o carga una nota primero"); return; }
    if (!RAC || !RAC.pii || typeof RAC.pii.prepareForAi !== "function") { showToast(RA_CORE_MSG); return; }
    const preJargon = normalizeAnestJargon(raw);
    const prep = aiPrepare([preJargon]); /* v1.5: ra-estricto + vista previa obligatoria */
    if (!prep) { showToast(RA_CORE_MSG); return; }
    if (!(await aiPreview(prep))) return;
    const cleaned = prep.text[0];
    const redCount = (prep.redactions || []).reduce((acc, z) => acc + (z ? z.count || 0 : 0), 0);
    showToast("Enviando versión anonimizada al puente IA (specialty: anest)...");
    try {
      const out = await callBridgeAI({
        systemText: "Eres médico especialista en Anestesiología en México (NOM-004-SSA3-2012 y NOM-006-SSA3-2011). Mejora redacción clínica, claridad y estructura sin inventar dosis, cifras, signos vitales ni hallazgos. Conserva exactamente todos los números del texto original.",
        userParts: [{ text: cleaned }]
      });
      const numsBefore = extractNumbers(cleaned).join(",");
      const numsAfter = extractNumbers(out).join(",");
      pendingAiText = out;
      $("ai-diff-before").textContent = cleaned;
      $("ai-diff-after").textContent = out;
      $("ai-diff-warn").innerHTML = (redCount ? `Se anonimizaron ${redCount} datos PII antes de enviar. ` : `Sin PII detectada. `) +
        (numsBefore !== numsAfter ? `<strong>ATENCIÓN AUDITOR DE CIFRAS:</strong> Cambió alguna cifra numérica; revisa dosis y signos vitales antes de aceptar.` : `Auditor de cifras: todos los valores numéricos coinciden.`);
      openModal("modal-ai-diff");
    } catch (e) {
      showToast(e.message || "Error al conectar con IA");
    }
  }""")

ANEST_TESTS = r'''    t("51. v1.5: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (y inlineData queda intacto)", (() => {
      const realFetch = window.fetch, bodies = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        const tTxt = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. ASA II, Mallampati II";
        callBridgeAI({ systemText: "Nota de " + tTxt, userParts: [{ text: tTxt }, { inlineData: { mimeType: "image/jpeg", data: "QUJDREVGRw==" } }] }).catch(() => {});
        const todo = bodies.join("|").toLowerCase();
        return bodies.length === 1 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) &&
          bodies[0].indexOf("ASA II, Mallampati II") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1 &&
          bodies[0].indexOf("QUJDREVGRw==") !== -1;
      } finally {
        window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("52. v1.5: bloqueo — residuo fuerte no envía nada y la vista previa no tiene botón Enviar", (() => {
      const realFetch = window.fetch, bodies = [], bloq = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        ["Familiar al 55 00 00 00 00, ASA II", "12345678901234"].forEach((tx) => {
          const r = aiPrepare([tx]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
          callBridgeAI({ systemText: "s", userParts: [{ text: tx }] }).catch(() => {});
        });
        const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
        aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
        const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
        $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
        return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
      } finally {
        window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("53. v1.5: negativo clínico — «Mallampati II, Sugammadex 140 mg, TOFR 0.9, Madre: DM2» llega intacto y la vista previa escapa el HTML", (() => {
      const realFetch = window.fetch, bodies = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        const tx = "Mallampati II, Sugammadex 140 mg, TOFR 0.9, Madre: DM2";
        const r = aiPrepare([tx]);
        callBridgeAI({ systemText: "Anestesia", userParts: [{ text: tx }] }).catch(() => {});
        const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
        aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
        const html = $("ai-preview-body").innerHTML, escOk = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
        $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
        return !!r && r.ok && r.text[0] === tx && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(tx) !== -1 && escOk;
      } finally {
        window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("54. v1.5: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", (() => {
      const sv = RAC, realFetch = window.fetch, bodies = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        RAC = null;
        const a = aiPrepare(["ASA II"]); callBridgeAI({ systemText: "s", userParts: [{ text: "ASA II" }] }).catch(() => {});
        RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect, scrub: sv.pii.scrub } };
        const b = aiPrepare(["ASA II"]); callBridgeAI({ systemText: "s", userParts: [{ text: "ASA II" }] }).catch(() => {});
        const toastB = $("toast").textContent;
        RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
        const c = aiPrepare(["ASA II"]); callBridgeAI({ systemText: "s", userParts: [{ text: "ASA II" }] }).catch(() => {});
        return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
          Array.from(document.scripts).some((s) => /core\/ra-core-1\.1\.js$/.test(s.getAttribute("src") || ""));
      } finally {
        RAC = sv; window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());'''

an.rep("""    return res;
  }

  let activeGView = "labs";""",
       ANEST_TESTS + """

    return res;
  }

  let activeGView = "labs";""")
an.save()

an_sw = Doc("apps/anest/sw.js")
an_sw.rep("Anest Assist v1.4", "Anest Assist v1.5")
an_sw.rep('const CACHE_NAME = "anest-assist-v1.4";', 'const CACHE_NAME = "anest-assist-v1.5";')
an_sw.rep('"../../core/ra-core-1.0.js"', '"../../core/ra-core-1.1.js"')
an_sw.save()


# ============================================================ 5. Hub (index.html), README, CLAUDE, Docs y e2e_ra.cjs
h = Doc("index.html")
h.rep('appName: "Urg Assist",\n          version: "v1.3",', 'appName: "Urg Assist",\n          version: "v1.4",')
h.rep('"ACLS · Tox", "51 pruebas"', '"ACLS · Tox", "55 pruebas"')
h.rep('appName: "Anest Assist",\n          version: "v1.4",', 'appName: "Anest Assist",\n          version: "v1.5",')
h.rep('"Anestésicos locales", "50 pruebas"', '"Anestésicos locales", "54 pruebas"')
h.rep('appName: "Psiq Assist",\n          version: "v1.4",', 'appName: "Psiq Assist",\n          version: "v1.5",')
h.rep('"CIWA-Ar · COWS", "44 pruebas"', '"CIWA-Ar · COWS", "48 pruebas"')
h.rep('appName: "Geri Assist",\n          version: "v1.3",', 'appName: "Geri Assist",\n          version: "v1.4",')
h.rep('"Beers / STOPP", "44 pruebas"', '"Beers / STOPP", "48 pruebas"')
h.save()

rm = Doc("README.md")
rm.rep("psiq/  Psiq Assist v1.4  (44 pruebas)", "psiq/  Psiq Assist v1.5  (48 pruebas)")
rm.rep("urg/   Urg Assist v1.3   (51 pruebas)", "urg/   Urg Assist v1.4   (55 pruebas)")
rm.rep("anest/ Anest Assist v1.4 (50 pruebas, tema Base44)", "anest/ Anest Assist v1.5 (54 pruebas, tema Base44)")
rm.rep("geri/  Geri Assist v1.3  (44 pruebas)", "geri/  Geri Assist v1.4  (48 pruebas)")
rm.save()

cl = Doc("CLAUDE.md")
cl.rep("| psiq | Psiq Assist | v1.4 | 44 |", "| psiq | Psiq Assist | v1.5 | 48 |")
cl.rep("| urg | Urg Assist | v1.3 | 51 |", "| urg | Urg Assist | v1.4 | 55 |")
cl.rep("| geri | Geri Assist | v1.3 | 44 |", "| geri | Geri Assist | v1.4 | 48 |")
cl.rep("| anest | Anest Assist | v1.4 | 50 |", "| anest | Anest Assist | v1.5 | 54 |")
cl.save()

pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("v1.4 (44 pruebas, núcleo RACore 1.0: crypto/backup/bridge/rol y modo seguro)",
       "v1.5 (48 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA)")
pl.rep("v1.3 (51 pruebas, núcleo RACore 1.0: crypto/backup/bridge/rol y modo seguro), Vision IA con recorte",
       "v1.4 (55 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), Vision IA con recorte")
pl.rep("v1.4 (50 pruebas, núcleo RACore 1.0: crypto/backup/bridge y modo seguro), Vision IA con recorte; Base44 completo, SOS conservado",
       "v1.5 (54 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA), Vision IA con recorte; Base44 completo, SOS conservado")
pl.rep("v1.3 (44 pruebas, núcleo RACore 1.0: crypto/backup/bridge/rol y modo seguro)",
       "v1.4 (48 pruebas, anonimizado estricto `ra-estricto` con RACore 1.1 y vista previa IA)")
pl.rep("Psiq 44/44 (v1.4, RACore 1.0), Urg 51/51 (v1.3, RACore 1.0), Geri 44/44 (v1.3, RACore 1.0), Anest 50/50 (v1.4, RACore 1.0)",
       "Psiq 48/48 (v1.5, RACore 1.1), Urg 55/55 (v1.4, RACore 1.1), Geri 48/48 (v1.4, RACore 1.1), Anest 54/54 (v1.5, RACore 1.1)")
pl.save()

pn = Doc("docs/PLAN-NUCLEO.md")
pn.rep("- ~~**Fase 6a (Plantilla A):**~~ hecha (4 dic 2026): MG v1.5.4, Cx v1.7, GyO v1.6, MI v1.6, Pedi v1.6, ORL v1.2, Oftalmo v1.2 y Radio v1.2 usan `RACore 1.1.0` (`ra-estricto`, vista previa «Esto es lo que va a la IA» y falla cerrada). Siguiente: **Fase 6b** en Psiq, Urg, Geri y Anest. `herramientas/hc/ra-hc-core.js` pasa a `core/ra-hc-1.0.0.js` cuando lo use una segunda app.",
       "- ~~**Fase 6a (Plantilla A):**~~ hecha (4 dic 2026): MG v1.5.4, Cx v1.7, GyO v1.6, MI v1.6, Pedi v1.6, ORL v1.2, Oftalmo v1.2 y Radio v1.2 usan `RACore 1.1.0` (`ra-estricto`, vista previa «Esto es lo que va a la IA» y falla cerrada).\n- ~~**Fase 6b:**~~ hecha (4 dic 2026): Psiq v1.5 (48), Urg v1.4 (55), Geri v1.4 (48) y Anest v1.5 (54) usan `RACore 1.1.0` (`ra-estricto`, vista previa «Esto es lo que va a la IA» y falla cerrada) — **12/12 especialidades clínicas protegidas**. `herramientas/hc/ra-hc-core.js` pasa a `core/ra-hc-1.0.0.js` cuando lo use una segunda app.")
pn.save()

e2e = Doc("pruebas/e2e_ra.cjs")
e2e.rep("""  await urg.evaluate(() => { document.getElementById('note-final-text').value = 'Paciente: Juan Perez Gomez, masculino con dolor torácico.'; document.getElementById('btn-note-ai').click(); });
  await urg.waitForTimeout(1500);
  const after = await urg.evaluate(() => document.getElementById('ai-diff-after').value);
  ok('Urg pule la nota con el puente v33 (antes fallaba: mandaba «note»)', /Nota pulida por IA \\(Urgencias/.test(after), after);""",
        """  await urg.evaluate(() => { document.getElementById('note-final-text').value = 'Paciente: Juan Perez Gomez, masculino con dolor torácico.'; document.getElementById('btn-note-ai').click(); });
  await urg.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const urgPrev = await urg.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('Urg v1.4: abre vista previa «Esto es lo que va a la IA» con iniciales (J.P.G.) antes de enviar', urgPrev.open && /J\\.P\\.G\\./.test(urgPrev.txt) && !/Juan Perez/i.test(urgPrev.txt), urgPrev.txt);
  await urg.evaluate(() => document.getElementById('btn-ai-preview-send').click());
  await urg.waitForTimeout(1500);
  const after = await urg.evaluate(() => document.getElementById('ai-diff-after').value);
  ok('Urg pule la nota con el puente v33 (antes fallaba: mandaba «note»)', /Nota pulida por IA \\(Urgencias/.test(after), after);""")

e2e.rep("""  await geri.evaluate(() => { document.getElementById('nota-output').value = 'Barthel 60/100, CAM negativo.'; document.getElementById('btn-nota-ai').click(); });
  await geri.waitForTimeout(1500);
  ok('Geri pule la nota con el prompt de Geriatría', /Nota pulida por IA \\(Geriatría/.test(await geri.inputValue('#nota-output')), await geri.inputValue('#nota-output'));""",
        """  await geri.evaluate(() => { document.getElementById('nota-output').value = 'Barthel 60/100, CAM negativo.'; document.getElementById('btn-nota-ai').click(); });
  await geri.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const geriPrev = await geri.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('Geri v1.4: abre vista previa «Esto es lo que va a la IA» antes de enviar', geriPrev.open && /Barthel 60\\/100/.test(geriPrev.txt), geriPrev.txt);
  await geri.evaluate(() => document.getElementById('btn-ai-preview-send').click());
  await geri.waitForTimeout(1500);
  ok('Geri pule la nota con el prompt de Geriatría', /Nota pulida por IA \\(Geriatría/.test(await geri.inputValue('#nota-output')), await geri.inputValue('#nota-output'));""")

e2e.rep("""  await anest.evaluate(() => { document.getElementById('nota-editor').value = 'ASA II, Mallampati II, inducción sin incidentes.'; document.getElementById('btn-nota-ai').click(); });
  await anest.waitForTimeout(1500);""",
        """  await anest.evaluate(() => { document.getElementById('nota-editor').value = 'ASA II, Mallampati II, inducción sin incidentes.'; document.getElementById('btn-nota-ai').click(); });
  await anest.waitForSelector('#modal-ai-preview.open', { timeout: 4000 }).catch(() => {});
  const anPrev = await anest.evaluate(() => ({ open: document.getElementById('modal-ai-preview').classList.contains('open'), txt: (document.getElementById('ai-preview-text') || {}).textContent || '' }));
  ok('Anest v1.5: abre vista previa «Esto es lo que va a la IA» antes de enviar', anPrev.open && /ASA II/.test(anPrev.txt), anPrev.txt);
  await anest.evaluate(() => document.getElementById('btn-ai-preview-send').click());
  await anest.waitForTimeout(1500);""")

e2e.rep("['resident-assist-hub-v0.7', 'mg-assist-v1.5.4', 'urg-assist-v1.3', 'geri-assist-v1.3', 'anest-assist-v1.4', 'tyo-assist-v65', 'ritmo-v1.0']",
        "['resident-assist-hub-v0.7', 'mg-assist-v1.5.4', 'urg-assist-v1.4', 'geri-assist-v1.4', 'anest-assist-v1.5', 'tyo-assist-v65', 'ritmo-v1.0']")

e2e.rep("""  // Fase 5: Psiq, Urg, Geri y Anest (caché de ra-core-1.0.js, offline, bloqueo /core/** y falla atómica de sw.js sin núcleo)
  const fase5 = [
    ['psiq', 'psiq-assist-v1.4', /Psiq Assist/],
    ['urg', 'urg-assist-v1.3', /Urg Assist/],
    ['geri', 'geri-assist-v1.3', /Geri Assist/],
    ['anest', 'anest-assist-v1.4', /Anest Assist/]
  ];""",
        """  // Fase 6b: Psiq, Urg, Geri y Anest (caché de ra-core-1.1.js, offline, bloqueo /core/** y falla atómica de sw.js sin núcleo)
  const fase5 = [
    ['psiq', 'psiq-assist-v1.5', /Psiq Assist/],
    ['urg', 'urg-assist-v1.4', /Urg Assist/],
    ['geri', 'geri-assist-v1.4', /Geri Assist/],
    ['anest', 'anest-assist-v1.5', /Anest Assist/]
  ];""")

e2e.rep("""    const hasCore5 = await hub.evaluate(async (cn) => {
      try { return (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname).includes('/core/ra-core-1.0.js'); } catch (_) { return false; }
    }, cache);
    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.0.js', hasCore5);""",
        """    const hasCore5 = await hub.evaluate(async (cn) => {
      try { return (await (await caches.open(cn)).keys()).map((q) => new URL(q.url).pathname).includes('/core/ra-core-1.1.js'); } catch (_) { return false; }
    }, cache);
    ok(id + ': la caché ' + cache + ' contiene /core/ra-core-1.1.js', hasCore5);""")

e2e.rep("""        const badInstalled = Boolean(reg && (reg.active || reg.waiting)) && !cacheKeys.includes('/core/ra-core-1.0.js');
        return !badInstalled && !hasCache;
      } catch (_) { return false; }
    }, cache);
    ok(id + ': sw.js falla atómicamente en install si falta /core/ra-core-1.0.js', swAtomicOk);""",
        """        const badInstalled = Boolean(reg && (reg.active || reg.waiting)) && !cacheKeys.includes('/core/ra-core-1.1.js');
        return !badInstalled && !hasCache;
      } catch (_) { return false; }
    }, cache);
    ok(id + ': sw.js falla atómicamente en install si falta /core/ra-core-1.1.js', swAtomicOk);""")
e2e.save()

print("Fase 6b (RACore 1.1) aplicada en psiq, urg, geri y anest.")
