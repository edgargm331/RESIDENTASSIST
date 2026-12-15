# -*- coding: utf-8 -*-
"""Hub v0.35 · Plan Consultorio, paso 5 (docs/PLAN-CONSULTORIO.md, docs/PLAN-COPILOTO.md): Copiloto clínico sin identificadores.

Un solo cambio: hoja «Copiloto clínico» (#modal-copiloto) para preguntas clínicas generales.
  - Entradas: «Preguntar al Copiloto» en la hoja (+) (grupo Consultar) y botón en «Más».
  - Flujo: pregunta → limpieza local (RACore 1.2 pii.prepareForAi, la del Escriba) → «Esto es exactamente lo que va a
    la IA» (obligatorio) → respuesta marcada «Borrador de IA · verifica antes de usarlo», con Copiar y Nueva pregunta.
  - core/ra-core-1.2.js y core/ra-copiloto-1.0.js se cargan solo al abrir el Copiloto; el sw.js los guarda sin conexión.
  - Puente de siempre (ra_v1_proxy_url / ra_v1_proxy_token, X-RA-Token) con {specialty:"mg", task:"copiloto", prompt,
    systemInstruction}; sin cambios al Worker. AbortController de 45 s. Nada se guarda: ni claves nuevas ni historial.

Uso:  python herramientas/parches/patch_hub_v0.35.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("index.html")
d.rep('<span class="ver-pill">v0.34</span>', '<span class="ver-pill">v0.35</span>', 1)
d.rep('font-size:13px;color:var(--gold-text)">v0.34</span>', 'font-size:13px;color:var(--gold-text)">v0.35</span>', 1)

# ------------------------------------------------------------------ estilos
CSS = '''
    /* =======================================================
       Hub v0.35 · Plan Consultorio paso 5: Copiloto clínico sin identificadores
    ======================================================= */
    button.cons-row { width: 100%; background: none; border: 0; border-bottom: 1px solid var(--line); font: inherit; text-align: left; cursor: pointer; }
    button.cons-row:last-child { border-bottom: 0; }
    .cop-pre { margin: 0; padding: 10px 12px; white-space: pre-wrap; overflow-wrap: anywhere; font: 400 13.5px/1.5 var(--font); border-radius: 12px; border: 1px solid var(--line); background: var(--inset, var(--card)); color: var(--text); max-height: 40vh; overflow-y: auto; }
    .cop-aviso { padding: 8px 12px; border-radius: 12px; border: 1px solid var(--gold-line); background: var(--gold-soft); color: var(--gold-text); font-size: 12.5px; font-weight: 650; }
    .cop-step { display: flex; flex-direction: column; gap: 10px; }
'''
d.rep("\n  </style>\n</head>", CSS + "  </style>\n</head>", 1)

# ------------------------------------------------------------------ hoja del Copiloto
HOJA = '''  <!-- HOJA COPILOTO CLÍNICO (Hub v0.35 · Plan Consultorio paso 5 · docs/PLAN-COPILOTO.md) -->
  <div class="modal-backdrop" id="modal-copiloto">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="cop-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <h3 id="cop-title">Copiloto clínico</h3>
        <button type="button" class="hbtn hbtn-round" id="btn-close-copiloto" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Preguntas clínicas generales. No escribas nombre, CURP, teléfono ni otros datos del paciente: el texto se limpia en tu teléfono y lo ves antes de enviarlo. Nada se guarda.</p>
      <div class="cop-step" id="cop-step-preg">
        <label class="field">Tu pregunta<textarea id="cop-q" rows="5" maxlength="2000" placeholder="Ej. Criterios de referencia de pielonefritis en el embarazo"></textarea></label>
        <div class="btn-row"><button type="button" class="btn btn-primary btn-sm" id="btn-cop-revisar">Revisar antes de enviar</button></div>
      </div>
      <div class="cop-step hidden" id="cop-step-rev">
        <span class="w-q">Esto es exactamente lo que va a la IA</span>
        <pre class="cop-pre" id="cop-pre"></pre>
        <p class="cfg-help" id="cop-redact"></p>
        <div class="btn-row"><button type="button" class="btn btn-secondary btn-sm" id="btn-cop-editar">Editar</button><button type="button" class="btn btn-primary btn-sm" id="btn-cop-enviar">Enviar a la IA</button></div>
      </div>
      <div class="cop-step hidden" id="cop-step-env"><p class="cfg-help">Consultando… (hasta 45 segundos)</p></div>
      <div class="cop-step hidden" id="cop-step-res">
        <div class="cop-aviso">Borrador de IA · verifica antes de usarlo</div>
        <div class="cop-pre" id="cop-res"></div>
        <div class="btn-row"><button type="button" class="btn btn-secondary btn-sm" id="btn-cop-copiar">Copiar</button><button type="button" class="btn btn-primary btn-sm" id="btn-cop-nueva">Nueva pregunta</button></div>
      </div>
    </div>
  </div>

  <!-- HOJA «¿QUÉ QUIERES HACER?» (Hub v0.33 · Plan Consultorio paso 2) -->'''
d.rep("  <!-- HOJA «¿QUÉ QUIERES HACER?» (Hub v0.33 · Plan Consultorio paso 2) -->", HOJA, 1)

# grupo «Consultar» en la hoja (+)
d.rep('''      <div class="cons-grupo"><span class="cons-grupo-lbl">Pacientes</span>''', '''      <div class="cons-grupo"><span class="cons-grupo-lbl">Consultar</span>
        <div class="cons-list">
          <button type="button" class="cons-row" id="accion-copiloto" data-accion="copiloto"><span class="cons-ico"><svg class="ic"><use href="#i-sparkles"/></svg></span><span class="cons-txt"><b>Preguntar al Copiloto</b><small>Dudas clínicas con guías citadas, sin datos del paciente</small></span><svg class="ic"><use href="#i-chevron"/></svg></button>
        </div>
      </div>
      <div class="cons-grupo"><span class="cons-grupo-lbl">Pacientes</span>''', 1)

# botón en «Más» (herramientas)
d.rep('''            <button type="button" class="btn btn-secondary" id="btn-open-backup">''', '''            <button type="button" class="btn btn-secondary" id="btn-open-copiloto"><svg class="ic gold"><use href="#i-sparkles"/></svg>Copiloto clínico (IA)</button>
            <button type="button" class="btn btn-secondary" id="btn-open-backup">''', 1)

# ------------------------------------------------------------------ lógica (script principal)
d.rep('''      $("btn-test-proxy").addEventListener("click", async () => {''', '''      /* ---------- Hub v0.35 · Copiloto clínico sin identificadores (core/ra-copiloto-1.0.js + RACore 1.2 bajo demanda) ---------- */
      let copClean = null, copCtrl = null;
      function copScript(src) {
        return new Promise((ok, no) => {
          const s = document.createElement("script");
          s.src = src;
          s.onload = () => ok();
          s.onerror = () => no(new Error("No se pudo cargar el Copiloto. Revisa tu conexión y vuelve a intentar."));
          document.head.appendChild(s);
        });
      }
      function copListo() { return !!(window.RACore && window.RACore.pii && typeof window.RACore.pii.prepareForAi === "function" && window.RACopiloto); }
      let copCarga = null;
      function copCargar() {
        if (copListo()) return Promise.resolve();
        if (!copCarga) {
          copCarga = (window.RACore && window.RACore.pii ? Promise.resolve() : copScript("./core/ra-core-1.2.js"))
            .then(() => (window.RACopiloto ? null : copScript("./core/ra-copiloto-1.0.js")))
            .catch((e) => { copCarga = null; throw e; });
        }
        return copCarga;
      }
      function copPaso(p) { ["preg", "rev", "env", "res"].forEach((x) => { if ($("cop-step-" + x)) $("cop-step-" + x).classList.toggle("hidden", x !== p); }); }
      function copAbrir() {
        const m = $("modal-copiloto");
        if (!m) return;
        if ($("modal-accion")) $("modal-accion").classList.remove("open");
        m.classList.add("open");
        copPaso("preg");
        copCargar().catch((e) => showToast(e.message));
        setTimeout(() => { try { $("cop-q").focus(); } catch {} }, 80);
      }
      function copCerrar() {
        if (copCtrl) { try { copCtrl.abort(); } catch {} copCtrl = null; }
        copClean = null;
        if ($("cop-q")) $("cop-q").value = "";
        if ($("cop-pre")) $("cop-pre").textContent = "";
        if ($("cop-res")) $("cop-res").textContent = "";
        if ($("modal-copiloto")) $("modal-copiloto").classList.remove("open");
      }
      if ($("btn-open-copiloto")) $("btn-open-copiloto").addEventListener("click", copAbrir);
      if ($("accion-copiloto")) $("accion-copiloto").addEventListener("click", copAbrir);
      if ($("btn-close-copiloto")) $("btn-close-copiloto").addEventListener("click", copCerrar);
      if ($("modal-copiloto")) $("modal-copiloto").addEventListener("click", (e) => { if (e.target === $("modal-copiloto")) copCerrar(); });
      if ($("btn-cop-revisar")) $("btn-cop-revisar").addEventListener("click", () => {
        copCargar().then(() => {
          let r;
          try { r = window.RACopiloto.prepare($("cop-q").value, { core: window.RACore }); } catch (e) { r = { ok: false, blockReasons: [e.message] }; }
          if (!r.ok) { showToast("No se envía: " + (r.blockReasons || []).join(", ")); return; }
          copClean = r;
          $("cop-pre").textContent = r.text;
          $("cop-redact").textContent = r.redactions && r.redactions.length ? "Se ocultaron " + r.redactions.length + " dato(s) del paciente." : "No se encontraron datos del paciente.";
          copPaso("rev");
        }, (e) => showToast(e.message));
      });
      if ($("btn-cop-editar")) $("btn-cop-editar").addEventListener("click", () => copPaso("preg"));
      if ($("btn-cop-nueva")) $("btn-cop-nueva").addEventListener("click", () => { copClean = null; $("cop-q").value = ""; $("cop-res").textContent = ""; copPaso("preg"); });
      if ($("btn-cop-copiar")) $("btn-cop-copiar").addEventListener("click", () => {
        const t = $("cop-res").textContent || "";
        try { Promise.resolve(navigator.clipboard.writeText(t)).then(() => showToast("Respuesta copiada."), () => showToast("No se pudo copiar.")); } catch { showToast("No se pudo copiar."); }
      });
      if ($("btn-cop-enviar")) $("btn-cop-enviar").addEventListener("click", async () => {
        if (!copClean || !copListo()) { copPaso("preg"); return; }
        const url = (localStorage.getItem(K("proxy_url")) || "").trim().replace(/\\/+$/, "");
        if (!url) { showToast("Configura el puente de IA en Ajustes para usar el Copiloto."); copCerrar(); openSettings(); return; }
        let req;
        try { req = window.RACopiloto.buildRequest(copClean.text, { core: window.RACore, specialty: "mg" }); } catch (e) { showToast(e.message); copPaso("preg"); return; }
        const tok = (localStorage.getItem(K("proxy_token")) || "").trim();
        const headers = { "Content-Type": "application/json" };
        if (tok) headers["X-RA-Token"] = tok;
        copCtrl = new AbortController();
        const tm = setTimeout(() => { try { copCtrl.abort(); } catch {} }, window.RACopiloto.TIMEOUT_MS);
        copPaso("env");
        try {
          const r = await fetch(url, { method: "POST", headers, body: JSON.stringify(req), signal: copCtrl.signal });
          const data = await r.json().catch(() => ({}));
          if (!r.ok || data.ok === false || data.error) throw new Error(data.error || "HTTP " + r.status);
          const p = window.RACopiloto.parseResponse(data);
          if (!p.ok) throw new Error(p.error);
          $("cop-res").textContent = p.text;
          copPaso("res");
        } catch (e) {
          copPaso("rev");
          showToast(e && e.name === "AbortError" ? "La IA tardó más de 45 s. Intenta de nuevo." : "No se pudo consultar: " + ((e && e.message) || "error"));
        } finally {
          clearTimeout(tm);
          copCtrl = null;
        }
      });

      $("btn-test-proxy").addEventListener("click", async () => {''', 1)
d.save()

w = Doc("sw.js")
w.rep('const CACHE_NAME = "resident-assist-hub-v0.34";', 'const CACHE_NAME = "resident-assist-hub-v0.35";', 1)
w.rep('"./core/ra-sheet-1.0.js",', '"./core/ra-sheet-1.0.js", "./core/ra-core-1.2.js", "./core/ra-copiloto-1.0.js",', 1)
w.save()

e = Doc("pruebas/e2e_ra.cjs")
e.txt = e.txt.replace("resident-assist-hub-v0.34", "resident-assist-hub-v0.35").replace("Hub v0.34", "Hub v0.35").replace("v0\\.34", "v0\\.35").replace("caché v0.34", "caché v0.35")
e.save()
h = Doc("pruebas/e2e_hub_v029.cjs")
h.txt = h.txt.replace("Hub v0.34 en 390 px", "Hub v0.35 en 390 px").replace("Hub v0.34 carga RASheet", "Hub v0.35 carga RASheet").replace("'v0.34'", "'v0.35'")
h.save()
i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
i.txt = i.txt.replace("Hub v0.34", "Hub v0.35").replace("/ v0.34 sin", "/ v0.35 sin")
i.save()
r = Doc("README.md")
r.txt = r.txt.replace("— v0.34", "— v0.35", 1).replace("Hub v0.34 («Guardia primero»", "Hub v0.35 («Guardia primero»", 1)
r.save()
c = Doc("CLAUDE.md")
c.rep("- **Hub v0.34 (raíz `main`):**", "- **Hub v0.35 (raíz `main`):**", 1)
c.rep("Plan Consultorio paso 4],", "Plan Consultorio paso 4] + Copiloto clínico sin identificadores `#modal-copiloto` [`core/ra-copiloto-1.0.js` + RACore 1.2 bajo demanda, vista previa obligatoria, nada se guarda; Plan Consultorio paso 5, `docs/PLAN-COPILOTO.md`],", 1)
c.save()
