# -*- coding: utf-8 -*-
"""Hub v0.34 · Plan Consultorio, paso 4 (docs/PLAN-CONSULTORIO.md): alta del médico en pantallas cortas.

Un solo cambio: la bienvenida (#modal-welcome) pasa de un formulario a 3 pantallas cortas:
  1. ¿Cómo te llamas? + ¿Cómo usarás Resident Assist? (Guardia | Consultorio → ra_v1_hub_modo).
  2. Tu especialidad en botones (los mismos 17 de siempre; el <select id="w-med-esp"> sigue como respaldo).
  3. Cédula, teléfono o WhatsApp (opcional) y hospital o consultorio, con la vista «Así te verán tus pacientes»
     y «Después, cuando quieras» (segunda cédula y domicilio en Ajustes, firma y sello en el Recetario, horarios y
     citas en línea).
Usa las claves de siempre (ra_v1_med_nombre, med_cedula, med_unidad, med_tel, med_especialidad, fav_specs y sus
espejos tyo_*) más ra_v1_hub_modo (Hub v0.33). Nada se escribe hasta tocar «Guardar y empezar» o «Saltar por ahora».

Uso:  python herramientas/parches/patch_hub_v0.34.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("index.html")
d.rep('<span class="ver-pill">v0.33</span>', '<span class="ver-pill">v0.34</span>', 1)
d.rep('font-size:13px;color:var(--gold-text)">v0.33</span>', 'font-size:13px;color:var(--gold-text)">v0.34</span>', 1)

# ------------------------------------------------------------------ marcado de la bienvenida
ini = d.txt.index('        <h3 id="welcome-title">Tu perfil para guardia (30 s)</h3>')
fin = d.txt.index('  <!-- MODAL AJUSTES GLOBALES COMPARTIDOS -->')
viejo = d.txt[ini:fin]
for pieza in ('id="w-med-nombre"', 'id="w-med-cedula"', '<select id="w-med-esp">', 'id="w-med-unidad"', 'id="btn-welcome-save"', 'id="btn-welcome-modal-skip"', 'id="btn-close-welcome"'):
    if viejo.count(pieza) != 1:
        sys.exit("bienvenida: falta o se repite %s" % pieza)
m = re.search(r'<select id="w-med-esp">\n([\s\S]*?)\n\s*</select>', viejo)
opciones = m.group(1)
if opciones.count("<option") != 17:
    sys.exit("se esperaban 17 especialidades y hay %d" % opciones.count("<option"))

nuevo = '''        <h3 id="welcome-title">Tu perfil en 30 segundos</h3>
        <button type="button" class="hbtn hbtn-round" id="btn-close-welcome" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div class="w-steps" aria-hidden="true"><span class="w-dot active" data-w-dot="1"></span><span class="w-dot" data-w-dot="2"></span><span class="w-dot" data-w-dot="3"></span><span class="w-step-lbl" id="w-step-lbl">Paso 1 de 3</span></div>
      <p class="cfg-help">Se guarda solo en tu teléfono para llenar tus notas y recetas. Lo cambias cuando quieras.</p>
      <div class="modal-section" style="border-top:0;margin-top:0;padding-top:4px">
        <div class="w-pane" data-w-pane="1">
          <label class="field">¿Cómo te llamas?<input type="text" id="w-med-nombre" placeholder="Dr(a). Nombre y Apellidos" autocomplete="name" /></label>
          <span class="w-q">¿Cómo usarás Resident Assist?</span>
          <div class="w-chips" id="w-modo-chips" role="radiogroup" aria-label="Modo de inicio">
            <button type="button" class="w-chip active" data-w-modo="guardia" role="radio" aria-checked="true"><b>Guardia</b><small>Mis apps y calculadoras primero</small></button>
            <button type="button" class="w-chip" data-w-modo="consultorio" role="radio" aria-checked="false"><b>Consultorio</b><small>Agenda, pacientes y botón (+)</small></button>
          </div>
        </div>
        <div class="w-pane hidden" data-w-pane="2">
          <span class="w-q">Tu especialidad</span>
          <div class="w-chips w-chips-esp" id="w-esp-chips" role="radiogroup" aria-label="Especialidad"></div>
          <select id="w-med-esp" class="w-esp-select" aria-label="Especialidad favorita" tabindex="-1">
''' + opciones + '''
          </select>
        </div>
        <div class="w-pane hidden" data-w-pane="3">
          <div class="grid-2">
            <label class="field">Cédula profesional<input type="text" id="w-med-cedula" inputmode="numeric" placeholder="12345678" /></label>
            <label class="field">Teléfono (opcional)<input type="tel" id="w-med-tel" inputmode="tel" placeholder="WhatsApp o fijo" /></label>
          </div>
          <label class="field">Hospital o consultorio (opcional)<input type="text" id="w-med-unidad" placeholder="Hospital o consultorio" /></label>
          <div class="w-preview" aria-live="polite">
            <span class="w-q">Así te verán tus pacientes</span>
            <div class="w-prev-card"><b id="w-prev-nom">Dr(a). Tu nombre</b><span id="w-prev-esp"></span><span id="w-prev-ced">Céd. Prof. —</span><span id="w-prev-uni"></span></div>
          </div>
          <details class="w-despues">
            <summary>Después, cuando quieras</summary>
            <div class="w-despues-list">
              <button type="button" class="btn btn-secondary btn-sm" id="btn-welcome-perfil">Segunda cédula, título y domicilio</button>
              <a class="btn btn-secondary btn-sm" href="./apps/receta/">Firma, sello y logo (Recetario)</a>
              <a class="btn btn-secondary btn-sm" href="./citas/">Horarios y citas en línea</a>
            </div>
          </details>
        </div>
        <div class="btn-row w-nav">
          <button type="button" class="btn btn-secondary btn-sm hidden" id="btn-welcome-back">Atrás</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-welcome-next">Siguiente</button>
          <button type="button" class="btn btn-primary btn-sm hidden" id="btn-welcome-save">Guardar y empezar</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-welcome-modal-skip">Saltar por ahora</button>
        </div>
      </div>
    </div>
  </div>

'''
d.txt = d.txt[:ini] + nuevo + d.txt[fin:]

# ------------------------------------------------------------------ estilos
CSS = '''
    /* =======================================================
       Hub v0.34 · Plan Consultorio paso 4: alta del médico en pantallas cortas
    ======================================================= */
    .w-steps { display: flex; align-items: center; gap: 6px; margin: 0 0 6px; }
    .w-dot { width: 22px; height: 5px; border-radius: 3px; background: var(--line-2, var(--line)); }
    .w-dot.active { background: var(--gold); }
    .w-step-lbl { margin-left: auto; font-family: var(--mono); font-size: 10.5px; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }
    .w-pane { display: flex; flex-direction: column; gap: 12px; }
    .w-q { font-size: 13.5px; font-weight: 650; color: var(--text); }
    .w-chips { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
    .w-chips-esp { max-height: 46vh; overflow-y: auto; padding: 2px; }
    .w-chip { display: flex; flex-direction: column; align-items: flex-start; justify-content: center; gap: 2px; min-height: 48px; padding: 10px 12px; border-radius: 14px; border: 1px solid var(--line); background: var(--card); color: var(--text); font: inherit; font-size: 13.5px; text-align: left; cursor: pointer; }
    .w-chip small { font-size: 11.5px; color: var(--muted); }
    .w-chip.active { border-color: var(--gold-line); background: var(--gold-soft); color: var(--gold-text); }
    .w-esp-select { position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }
    .w-preview { display: flex; flex-direction: column; gap: 6px; }
    .w-prev-card { display: flex; flex-direction: column; gap: 2px; padding: 12px 14px; border-radius: 14px; border: 1px dashed var(--gold-line); background: var(--gold-soft); font-size: 12.5px; color: var(--text-2); overflow-wrap: anywhere; }
    .w-prev-card b { font-family: var(--font-display); font-size: 16px; color: var(--text); }
    .w-despues summary { cursor: pointer; font-size: 13px; font-weight: 650; color: var(--gold-text); }
    .w-despues-list { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px; }
    .w-nav { margin-top: 14px; }
'''
d.rep("\n  </style>\n</head>", CSS + "  </style>\n</head>", 1)

# ------------------------------------------------------------------ lógica (script principal)
d.rep('''      function openWelcomeModal() {
        const m = $("modal-welcome");
        if (!m) return;''', '''      /* Hub v0.34 · Plan Consultorio paso 4: alta en 3 pantallas cortas (mismas claves de perfil) */
      let wStep = 1;
      function wGo(n) {
        wStep = Math.max(1, Math.min(3, n));
        document.querySelectorAll("#modal-welcome [data-w-pane]").forEach((p) => p.classList.toggle("hidden", Number(p.dataset.wPane) !== wStep));
        document.querySelectorAll("#modal-welcome [data-w-dot]").forEach((x) => x.classList.toggle("active", Number(x.dataset.wDot) <= wStep));
        if ($("w-step-lbl")) $("w-step-lbl").textContent = "Paso " + wStep + " de 3";
        if ($("btn-welcome-back")) $("btn-welcome-back").classList.toggle("hidden", wStep === 1);
        if ($("btn-welcome-next")) $("btn-welcome-next").classList.toggle("hidden", wStep === 3);
        if ($("btn-welcome-save")) $("btn-welcome-save").classList.toggle("hidden", wStep !== 3);
        if (wStep === 3) wPreview();
      }
      function wRenderEspChips() {
        const box = $("w-esp-chips"), sel = $("w-med-esp");
        if (!box || !sel) return;
        box.textContent = "";
        Array.from(sel.options).forEach((o) => {
          const b = document.createElement("button");
          const on = o.value === sel.value;
          b.type = "button";
          b.className = "w-chip" + (on ? " active" : "");
          b.dataset.wEsp = o.value;
          b.setAttribute("role", "radio");
          b.setAttribute("aria-checked", on ? "true" : "false");
          b.textContent = o.textContent.trim();
          box.appendChild(b);
        });
      }
      function wModo() {
        const a = document.querySelector("#w-modo-chips .w-chip.active");
        return a && a.dataset.wModo === "consultorio" ? "consultorio" : "guardia";
      }
      function wSetModo(m) {
        document.querySelectorAll("#w-modo-chips [data-w-modo]").forEach((c) => {
          const on = c.dataset.wModo === m;
          c.classList.toggle("active", on);
          c.setAttribute("aria-checked", on ? "true" : "false");
        });
      }
      function wPreview() {
        const sel = $("w-med-esp");
        const v = (id) => ($(id) && $(id).value ? $(id).value.trim() : "");
        if ($("w-prev-nom")) $("w-prev-nom").textContent = v("w-med-nombre") || "Dr(a). Tu nombre";
        if ($("w-prev-esp")) $("w-prev-esp").textContent = sel && sel.selectedIndex >= 0 ? sel.options[sel.selectedIndex].textContent.trim() : "";
        if ($("w-prev-ced")) $("w-prev-ced").textContent = "Céd. Prof. " + (v("w-med-cedula") || "—");
        if ($("w-prev-uni")) $("w-prev-uni").textContent = [v("w-med-unidad"), v("w-med-tel") ? "Tel. " + v("w-med-tel") : ""].filter(Boolean).join(" · ");
      }
      if ($("modal-welcome")) {
        $("modal-welcome").addEventListener("click", (e) => {
          const esp = e.target.closest && e.target.closest("[data-w-esp]");
          if (esp) { $("w-med-esp").value = esp.dataset.wEsp; wRenderEspChips(); wPreview(); return; }
          const md = e.target.closest && e.target.closest("[data-w-modo]");
          if (md) wSetModo(md.dataset.wModo === "consultorio" ? "consultorio" : "guardia");
        });
        ["w-med-nombre", "w-med-cedula", "w-med-unidad", "w-med-tel"].forEach((id) => { if ($(id)) $(id).addEventListener("input", wPreview); });
      }
      if ($("btn-welcome-next")) $("btn-welcome-next").addEventListener("click", () => {
        if (wStep === 1 && !(($("w-med-nombre") && $("w-med-nombre").value) || "").trim()) {
          showToast("Escribe tu nombre o toca «Saltar por ahora».");
          try { $("w-med-nombre").focus(); } catch {}
          return;
        }
        wGo(wStep + 1);
      });
      if ($("btn-welcome-back")) $("btn-welcome-back").addEventListener("click", () => wGo(wStep - 1));
      if ($("btn-welcome-perfil")) $("btn-welcome-perfil").addEventListener("click", () => { $("modal-welcome").classList.remove("open"); openSettings(); });

      function openWelcomeModal() {
        const m = $("modal-welcome");
        if (!m) return;''', 1)

d.rep('''          sel.value = hit || "mg";
        }
        m.classList.add("open");''', '''          sel.value = hit || "mg";
        }
        if ($("w-med-tel")) $("w-med-tel").value = localStorage.getItem(K("med_tel")) || localStorage.getItem("tyo_telefono") || "";
        wSetModo(localStorage.getItem(K("hub_modo")) === "consultorio" ? "consultorio" : "guardia");
        wRenderEspChips();
        wGo(1);
        m.classList.add("open");''', 1)

d.rep('''          if (!nom) {
            showToast("Escribe tu nombre o toca «Saltar e ir directo a guardia».");
            try { $("w-med-nombre").focus(); } catch {}
            return;
          }''', '''          if (!nom) {
            wGo(1);
            showToast("Escribe tu nombre o toca «Saltar por ahora».");
            try { $("w-med-nombre").focus(); } catch {}
            return;
          }''', 1)

d.rep('''          if (uni) { safeSetItem(K("med_unidad"), uni); safeSetItem("tyo_unidad", uni); }''', '''          if (uni) { safeSetItem(K("med_unidad"), uni); safeSetItem("tyo_unidad", uni); }
          const tel = ($("w-med-tel") && $("w-med-tel").value.trim()) || "";
          if (tel) { safeSetItem(K("med_tel"), tel); safeSetItem("tyo_telefono", tel); }
          const modo = wModo();
          safeSetItem(K("hub_modo"), modo);
          if (typeof window.raHubSetModo === "function") window.raHubSetModo(modo);''', 1)

d.rep('''          showToast("Listo. Tu perfil y especialidad quedaron configurados.");''', '''          showToast(modo === "consultorio" ? "Listo. Modo Consultorio: agenda, pacientes y el botón (+) abajo." : "Listo. Tu perfil y especialidad quedaron configurados.");''', 1)

# el IIFE de vistas expone el cambio de modo para la bienvenida
d.rep('''      window.raHubGreet = greet;
      applyMode();''', '''      window.raHubSetModo = function (m) { /* Hub v0.34: la bienvenida elige el modo */
        try { localStorage.setItem(MODO_KEY, m === "consultorio" ? "consultorio" : "guardia"); } catch (_) {}
        applyHubModo(true);
      };
      window.raHubGreet = greet;
      applyMode();''', 1)
d.save()

w = Doc("sw.js")
w.rep('const CACHE_NAME = "resident-assist-hub-v0.33";', 'const CACHE_NAME = "resident-assist-hub-v0.34";', 1)
w.save()

e = Doc("pruebas/e2e_ra.cjs")
e.txt = e.txt.replace("resident-assist-hub-v0.33", "resident-assist-hub-v0.34").replace("Hub v0.33", "Hub v0.34").replace("v0\\.33", "v0\\.34").replace("caché v0.33", "caché v0.34")
e.save()
h = Doc("pruebas/e2e_hub_v029.cjs")
h.txt = h.txt.replace("Hub v0.33 en 390 px", "Hub v0.34 en 390 px").replace("Hub v0.33 carga RASheet", "Hub v0.34 carga RASheet").replace("'v0.33'", "'v0.34'")
h.save()
i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
i.txt = i.txt.replace("Hub v0.33", "Hub v0.34").replace("/ v0.33 sin", "/ v0.34 sin")
i.save()
r = Doc("README.md")
r.txt = r.txt.replace("— v0.33", "— v0.34", 1).replace("Hub v0.33 («Guardia primero»", "Hub v0.34 («Guardia primero»", 1)
r.save()
c = Doc("CLAUDE.md")
c.rep("- **Hub v0.33 (raíz `main`):**", "- **Hub v0.34 (raíz `main`):**", 1)
c.rep("+ bienvenida médica en 30 s `#hub-welcome-bar`/`#modal-welcome`,", "+ bienvenida médica en 30 s `#hub-welcome-bar`/`#modal-welcome` en 3 pantallas cortas [nombre y modo · especialidad en botones · cédula, teléfono y unidad con «Así te verán tus pacientes»; Plan Consultorio paso 4],", 1)
c.save()
