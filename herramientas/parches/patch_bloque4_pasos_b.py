# -*- coding: utf-8 -*-
"""Bloque 4 del Pulido Final (fila 124): flujo guiado del paciente activo en Psiq (B), Geri (D), Urg (C, ES5) y Anest (E).
Mismo cambio que MG v1.21 y patch_bloque4_pasos_a.py, con el núcleo RAPasos 1.0 y SOLO iniciales en el rótulo:

  · Psiq v1.26: Ficha → Escalas / HC → Nota → Receta y cierre («Guardar consulta en Expediente»); la píldora
    «Historia Clínica» de Notas abre la HC NOM-004 (RAHCUi, con su candado de riesgo suicida) en lugar de una nota libre.
  · Geri v1.27: Ficha → VGI / HC → Nota → Receta y cierre («Guardar consulta en Expediente»).
  · Urg v1.25 (ES5): Ficha → Escalas / HC → Nota → Receta y cierre. En Urg siempre hay una ficha de trabajo («P.A.»):
    la barra aparece cuando la ficha activa ya tiene diagnóstico o viene del Expediente; si no, las pestañas quedan libres.
  · Anest v1.28: Ficha → Escalas / HC → Nota → Receta y cierre («Enviar nota al Expediente»); con la ficha DEMO no se ve.
Sin claves nuevas; no guarda nada; sin cambios clínicos. +1 prueba por app, caché, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_bloque4_pasos_b.py            (las cuatro)
      RA_ONLY_APP=psiq python herramientas/parches/patch_bloque4_pasos_b.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

SOLO = os.environ.get("RA_ONLY_APP")

PILL_PSIQ = '''      /* v1.26 · Bloque 4: la píldora «Historia Clínica» abre la HC NOM-004 del paciente activo (sin nota libre duplicada). */
      $("btn-nota-hc").addEventListener("click", () => {
        if (getActiveFicha()) { raPasosHc(); return; }
        populateFichaForm(); renderFichasUI(); openModal("modal-ficha");
        showToast("Primero la ficha del paciente (solo iniciales); después se abre su Historia Clínica NOM-004.");
      });
'''

APPS = {
    "psiq": {
        "nombre": "Psiq", "old": "1.25", "new": "1.26", "n_old": 81, "n_new": 82,
        "bump": [("Psiq Assist v1.25", "Psiq Assist v1.26", 2),
                 ('<span class="pill-pre">PSIQ · </span>v1.25</span>', '<span class="pill-pre">PSIQ · </span>v1.26</span>', 1),
                 ("Ejecutar 81 pruebas determinísticas", "Ejecutar 82 pruebas determinísticas", 1)],
        "montaje_antes": "    function switchTab(tabId) {",
        "montaje": '''    /* v1.26 · Bloque 4: barra guiada del paciente activo (RAPasos 1.0), solo con iniciales. var: switchTab y renderFichasUI corren antes de montarla. */
    var raPasos = null;
    function raPasosHc() { if (raHc && typeof raHc.open === "function") raHc.open(); else switchTab("notas"); }
    function raPasosMontar() {
      if (!window.RAPasos || raPasos) return;
      const host = document.querySelector("main .tab-panel");
      if (!host) return;
      const mapa = { escalas: "hc", urg: "hc", notas: "nota", rx: "receta" };
      raPasos = window.RAPasos.mount({
        host,
        pasos: [
          { id: "ficha", etiqueta: "Ficha", ir: () => { populateFichaForm(); renderFichasUI(); openModal("modal-ficha"); } },
          { id: "hc", etiqueta: "Escalas / HC", ir: () => raPasosHc() },
          { id: "nota", etiqueta: "Nota", ir: () => switchTab("notas") },
          { id: "receta", etiqueta: "Receta y cierre", ir: () => switchTab("rx") }
        ],
        paciente: () => { const f = getActiveFicha(); return f ? (f.ini || "Px") + (f.edad ? " · " + f.edad + " a" : "") : ""; },
        actual: () => { const a = document.querySelector(".tab-panel.active"); return (a && mapa[a.id.replace(/^tab-/, "")]) || ""; },
        cierre: { etiqueta: "Guardar consulta en Expediente", ir: () => raGuardarConsultaCompleta() }
      });
    }
''',
        "hooks": [('      window.scrollTo({ top: 0, behavior: "smooth" });\n    }\n\n    function selectScale(key, doScroll) {',
                   '      window.scrollTo({ top: 0, behavior: "smooth" });\n      if (raPasos) raPasos.refresh(); /* v1.26 · barra guiada */\n    }\n\n    function selectScale(key, doScroll) {'),
                  ('      btnPx.setAttribute("aria-label", active ? "Paciente activo: " + pxChipText(active) + ". Abrir fichas" : "Sin paciente activo. Abrir fichas");\n',
                   '      btnPx.setAttribute("aria-label", active ? "Paciente activo: " + pxChipText(active) + ". Abrir fichas" : "Sin paciente activo. Abrir fichas");\n      if (raPasos) raPasos.refresh(); /* v1.26 · barra guiada */\n'),
                  ('          <button type="button" class="pill" data-ntype="historia">Historia Clínica</button>\n',
                   '          <button type="button" class="pill" id="btn-nota-hc" title="Abre la Historia Clínica NOM-004 del paciente activo">Historia Clínica NOM-004</button>\n'),
                  ('      document.querySelectorAll("#nota-type-pills .pill").forEach((pill) => {\n        pill.addEventListener("click", () => {\n          state.activeNoteType = pill.dataset.ntype;',
                   '      document.querySelectorAll("#nota-type-pills .pill[data-ntype]").forEach((pill) => {\n        pill.addEventListener("click", () => {\n          state.activeNoteType = pill.dataset.ntype;'),
                  ('          $("nota-type-badge").textContent = pill.textContent;\n        });\n      });\n',
                   '          $("nota-type-badge").textContent = pill.textContent;\n        });\n      });\n' + PILL_PSIQ)],
        "arranque": "      raAtenderHash(); /* v1.25 · «Atender en Psiq» desde el Expediente del Recetario */",
        "arranque_nuevo": "      raPasosMontar(); /* v1.26 · barra guiada del paciente activo */\n",
        "prueba_tipo": "arreglo",
        "prueba": '''          ["v1.26 Bloque 4: barra guiada del paciente activo, solo iniciales (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
            const pill = $("btn-nota-hc");
            if (!pill || pill.dataset.ntype || !/NOM-004/.test(pill.textContent)) return false;
            const prevFichas = LS.getRaw(STORAGE_KEYS.fichas, ""), prevAct = LS.getRaw(STORAGE_KEYS.activeFicha, ""), svOpen = raHc.open;
            const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id.replace(/^tab-/, "") : "escalas";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
            try {
              raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 y la píldora llegan a la HC NOM-004 */
              localStorage.removeItem(STORAGE_KEYS.fichas); LS.setRaw(STORAGE_KEYS.activeFicha, "");
              raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              LS.set(STORAGE_KEYS.fichas, [{ id: "px_pasos", ts: Date.now(), ini: "J.P.", edad: "34", sexo: "M", cama: "", alergias: "", dx: "", pend: "" }]);
              LS.setRaw(STORAGE_KEYS.activeFicha, "px_pasos");
              switchTab("escalas");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 34 a" &&
                /Escalas \\/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              pill.click();
              switchTab("notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("rx");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally {
              raHc.open = svOpen;
              if (prevFichas) LS.setRaw(STORAGE_KEYS.fichas, prevFichas); else localStorage.removeItem(STORAGE_KEYS.fichas);
              LS.setRaw(STORAGE_KEYS.activeFicha, prevAct);
              switchTab(tabPrev);
            }
            return sinPx && inicio && medio && fin && abrioHc === 2;
          }]
''',
        "claude": "flujo guiado del paciente activo [`RAPasos 1.0`, solo iniciales: Ficha → Escalas / HC → Nota → Receta y cierre; la píldora «Historia Clínica» abre la HC NOM-004]",
    },
    "geri": {
        "nombre": "Geri", "old": "1.26", "new": "1.27", "n_old": 85, "n_new": 86,
        "bump": [("Geri Assist v1.26", "Geri Assist v1.27", 2),
                 ('<span class="pill-pre">GERI · </span>v1.26</span>', '<span class="pill-pre">GERI · </span>v1.27</span>', 1),
                 ("Autodiagnóstico Clínico Determinístico (85 pruebas)", "Autodiagnóstico Clínico Determinístico (86 pruebas)", 1),
                 ("Ejecutar 85 pruebas determinísticas", "Ejecutar 86 pruebas determinísticas", 1)],
        "montaje_antes": "    function switchTab(tabName) {",
        "montaje": '''    /* v1.27 · Bloque 4: barra guiada del paciente activo (RAPasos 1.0), solo con iniciales. var: switchTab y syncActivePxToUI corren antes de montarla. */
    var raPasos = null;
    function raPasosHc() { if (raHc && typeof raHc.open === "function") raHc.open(); else switchTab("notas"); }
    function raPasosMontar() {
      if (!window.RAPasos || raPasos) return;
      const host = document.querySelector("main .tab-panel");
      if (!host) return;
      const mapa = { vgi: "hc", agudos: "hc", notas: "nota", recetas: "receta" };
      raPasos = window.RAPasos.mount({
        host,
        pasos: [
          { id: "ficha", etiqueta: "Ficha", ir: () => { renderPxModal(); openModal("modal-px"); } },
          { id: "hc", etiqueta: "VGI / HC", ir: () => raPasosHc() },
          { id: "nota", etiqueta: "Nota", ir: () => switchTab("notas") },
          { id: "receta", etiqueta: "Receta y cierre", ir: () => switchTab("recetas") }
        ],
        paciente: () => { const px = getActivePx(); return px ? (px.ini || "Px") + (px.edad ? " · " + px.edad + " a" : "") : ""; },
        actual: () => { const a = document.querySelector(".tab-panel.active"); return (a && mapa[a.id.replace(/^tab-/, "")]) || ""; },
        cierre: { etiqueta: "Guardar consulta en Expediente", ir: () => raGuardarConsultaCompleta() }
      });
    }
''',
        "hooks": [('      window.scrollTo({ top: 0, behavior: "instant" });\n    }\n\n    function openCalcPanel(group, panelId) {',
                   '      window.scrollTo({ top: 0, behavior: "instant" });\n      if (raPasos) raPasos.refresh(); /* v1.27 · barra guiada */\n    }\n\n    function openCalcPanel(group, panelId) {'),
                  ('    function syncActivePxToUI() {\n      const px = getActivePx();\n',
                   '    function syncActivePxToUI() {\n      const px = getActivePx();\n      if (raPasos) raPasos.refresh(); /* v1.27 · barra guiada */\n')],
        "arranque": "      raAtenderHash(); /* v1.26 · «Atender en Geri» desde el Expediente del Recetario */",
        "arranque_nuevo": "      raPasosMontar(); /* v1.27 · barra guiada del paciente activo */\n",
        "prueba_tipo": "arreglo",
        "prueba": '''          ["v1.27 Bloque 4: barra guiada del paciente activo, solo iniciales (oculta sin paciente; Ficha → VGI / HC → Nota → Receta y cierre)", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
            const svL = state.pxList, svA = state.pxActiveId, svOpen = raHc.open;
            const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id.replace(/^tab-/, "") : "vgi";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
            try {
              raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
              state.pxList = []; state.pxActiveId = ""; raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              state.pxList = [{ id: "px_pasos", ini: "J.P.", edad: 78 }]; state.pxActiveId = "px_pasos";
              switchTab("vgi");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 78 a" &&
                /VGI \\/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              switchTab("notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("recetas");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; state.pxList = svL; state.pxActiveId = svA; switchTab(tabPrev); }
            return sinPx && inicio && medio && fin && abrioHc === 1;
          }]
''',
        "claude": "flujo guiado del paciente activo [`RAPasos 1.0`, solo iniciales: Ficha → VGI / HC → Nota → Receta y cierre]",
    },
    "urg": {
        "nombre": "Urg", "old": "1.24", "new": "1.25", "n_old": 88, "n_new": 89,
        "bump": [("Urg Assist v1.24", "Urg Assist v1.25", 2),
                 ('<span class="ver-chip">Urg v1.24</span>', '<span class="ver-chip">Urg v1.25</span>', 1),
                 ("Autodiagnóstico Clínico Determinístico (88 pruebas)", "Autodiagnóstico Clínico Determinístico (89 pruebas)", 1)],
        "montaje_antes": "  function switchTab(tabId) {",
        "montaje": '''  /* v1.25 · Bloque 4: barra guiada del paciente activo (RAPasos 1.0), solo con iniciales. En Urg siempre hay una ficha de trabajo
     («P.A.»): la barra aparece cuando la ficha activa ya tiene diagnóstico o viene del Expediente; si no, las pestañas quedan libres. */
  var raPasos = null;
  function raPasosHc() { if (raHc && typeof raHc.open === "function") raHc.open(); else switchTab("tab-notas"); }
  function raPasosMontar() {
    if (!window.RAPasos || raPasos) return;
    var host = document.querySelector("main .tab-panel");
    if (!host) return;
    var mapa = { "tab-motor": "hc", "tab-choque": "hc", "tab-notas": "nota", "tab-rx": "receta" };
    raPasos = window.RAPasos.mount({
      host: host,
      pasos: [
        { id: "ficha", etiqueta: "Ficha", ir: function () { populateFichaModal(); openModal("modal-ficha"); } },
        { id: "hc", etiqueta: "Escalas / HC", ir: function () { raPasosHc(); } },
        { id: "nota", etiqueta: "Nota", ir: function () { switchTab("tab-notas"); } },
        { id: "receta", etiqueta: "Receta y cierre", ir: function () { switchTab("tab-rx"); } }
      ],
      paciente: function () { var p = getActivePatient(); return p && (p.dx || p.rxPacienteId) ? (p.initials || "Px") + (p.age ? " · " + p.age + " a" : "") : ""; },
      actual: function () { var a = document.querySelector(".tab-panel.active"); return (a && mapa[a.id]) || ""; },
      cierre: { etiqueta: "Guardar consulta en Expediente", ir: function () { raGuardarConsultaCompleta(); } }
    });
  }
''',
        "hooks": [('    window.scrollTo({ top: 0, behavior: "instant" });\n  }\n\n  function switchMotorSub(panelId) {',
                   '    window.scrollTo({ top: 0, behavior: "instant" });\n    if (raPasos) raPasos.refresh(); /* v1.25 · barra guiada */\n  }\n\n  function switchMotorSub(panelId) {'),
                  ('    $("btn-open-ficha").classList.add("has-ficha");\n',
                   '    $("btn-open-ficha").classList.add("has-ficha");\n    if (raPasos) raPasos.refresh(); /* v1.25 · barra guiada */\n')],
        "arranque": "    raAtenderHash(); /* v1.24 · «Atender en Urg» desde el Expediente del Recetario */",
        "arranque_nuevo": "    raPasosMontar(); /* v1.25 · barra guiada del paciente activo */\n",
        "prueba_tipo": "check",
        "prueba": '''    check("89. v1.25 Bloque 4: barra guiada del paciente activo, solo iniciales (sin diagnóstico no se ve; Ficha → Escalas / HC → Nota → Receta y cierre)", (function () {
      if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every(function (x) { return x.ok; }) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
      var svP = state.patients, svA = state.activePxId, svOpen = raHc.open;
      var panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id : "tab-motor";
      var on = function () { var b = raPasos.el.querySelector(".rap-on"); return b ? b.textContent : ""; };
      var sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
      try {
        raHc.open = function () { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
        state.patients = [{ id: "px_pasos0", initials: "P.A.", bed: "Urg 1", age: 45, dx: "" }]; state.activePxId = "px_pasos0";
        raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
        state.patients = [{ id: "px_pasos", initials: "J.P.", bed: "Urg 2", age: 34, dx: "Dolor torácico" }]; state.activePxId = "px_pasos";
        switchTab("tab-motor");
        inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 34 a" &&
          /Escalas \\/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
        raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
        switchTab("tab-notas");
        medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
        switchTab("tab-rx");
        var c = raPasos.el.querySelector(".rap-cierre");
        fin = /Receta y cierre/.test(on()) && !!c && /Guardar consulta en Expediente/.test(c.textContent);
      } finally { raHc.open = svOpen; state.patients = svP; state.activePxId = svA; switchTab(tabPrev); }
      return sinPx && inicio && medio && fin && abrioHc === 1;
    })(), "");

''',
        "claude": "flujo guiado del paciente activo [`RAPasos 1.0`, solo iniciales: Ficha → Escalas / HC → Nota → Receta y cierre; aparece cuando la ficha de trabajo tiene diagnóstico o viene del Expediente]",
    },
    "anest": {
        "nombre": "Anest", "old": "1.27", "new": "1.28", "n_old": 96, "n_new": 97,
        "bump": [("Anest Assist v1.27", "Anest Assist v1.28", 4),
                 ('<span class="badge accent">v1.27</span>', '<span class="badge accent">v1.28</span>', 1),
                 ("anest-assist-v1.27", "anest-assist-v1.28", 2),
                 ('version: "1.27",', 'version: "1.28",', 1),
                 ("Autodiagnóstico (96 pru", "Autodiagnóstico (97 pru", 1),
                 ("Pruebas (96)</button>", "Pruebas (97)</button>", 1)],
        "montaje_antes": "  function switchTab(tabId) {",
        "montaje": '''  /* v1.28 · Bloque 4: barra guiada del paciente activo (RAPasos 1.0), solo con iniciales; con la ficha DEMO no se ve.
     var: switchTab y updatePatientStrip corren antes de montarla. */
  var raPasos = null;
  function raPasosHc() { if (raHc && typeof raHc.open === "function") raHc.open(); else switchTab("tab-notas"); }
  function raPasosMontar() {
    if (!window.RAPasos || raPasos) return;
    const host = document.querySelector("main .tab-panel");
    if (!host) return;
    const mapa = { "tab-motor": "hc", "tab-crisis": "hc", "tab-notas": "nota", "tab-rx": "receta" };
    raPasos = window.RAPasos.mount({
      host,
      pasos: [
        { id: "ficha", etiqueta: "Ficha", ir: () => { renderFichaModal(); loadActiveFichaToForm(); openModal("modal-ficha"); } },
        { id: "hc", etiqueta: "Escalas / HC", ir: () => raPasosHc() },
        { id: "nota", etiqueta: "Nota", ir: () => switchTab("tab-notas") },
        { id: "receta", etiqueta: "Receta y cierre", ir: () => switchTab("tab-rx") }
      ],
      paciente: () => { const p = getActivePatient(); return p && !p.isDemo ? (p.ini || "Px") + (p.edad ? " · " + p.edad + " a" : "") : ""; },
      actual: () => { const a = document.querySelector(".tab-panel.active"); return (a && mapa[a.id]) || ""; },
      cierre: { etiqueta: "Enviar nota al Expediente", ir: () => raSendNotaToExpediente() }
    });
  }
''',
        "hooks": [('    window.scrollTo({ top: 0, behavior: "instant" });\n  }\n\n  function initApp() {',
                   '    window.scrollTo({ top: 0, behavior: "instant" });\n    if (raPasos) raPasos.refresh(); /* v1.28 · barra guiada */\n  }\n\n  function initApp() {'),
                  ('    raNotaPxCambio();\n    raHcRefresh();\n  }\n',
                   '    raNotaPxCambio();\n    raHcRefresh();\n    if (raPasos) raPasos.refresh(); /* v1.28 · barra guiada */\n  }\n'),
                  ('    main { position: relative; z-index: 5; padding: 12px var(--gutter) 20px; }\n',
                   '    main { position: relative; z-index: 5; padding: 12px var(--gutter) 20px; }\n    main > .rap-bar { margin: 0 0 12px; } /* v1.28 · la barra guiada ya va dentro del margen de main */\n')],
        "arranque": "    raAtenderHash(); /* v1.27 · «Atender en Anest» desde el Expediente del Recetario */",
        "arranque_nuevo": "    raPasosMontar(); /* v1.28 · barra guiada del paciente activo */\n",
        "prueba_tipo": "t",
        "prueba": '''    t("97. v1.28 Bloque 4: barra guiada del paciente activo, solo iniciales (oculta sin paciente o con la ficha DEMO; Ficha → Escalas / HC → Nota → Receta y cierre)", (function () {
      if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
      const prevF = lsGet("fichas_v1", null), prevA = lsGet("ficha_active_id", null), svOpen = raHc.open;
      const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id : "tab-motor";
      const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
      let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
      try {
        raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
        lsSet("fichas_v1", "[]"); lsSet("ficha_active_id", "");
        raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
        lsSet("fichas_v1", JSON.stringify([{ id: "px_pasos", ini: "J.P.", sala: "Qx 2", edad: 34, sexo: "M", peso: 70, talla: 170, cr: 0.9, asa: "II", cx: "Prueba", alergias: "", emb: false, anticoag: false }]));
        lsSet("ficha_active_id", "px_pasos");
        switchTab("tab-motor");
        inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 34 a" &&
          /Escalas \\/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
        raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
        switchTab("tab-notas");
        medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
        switchTab("tab-rx");
        fin = /Receta y cierre/.test(on()) && /Enviar nota al Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
      } finally {
        raHc.open = svOpen;
        if (prevF === null) localStorage.removeItem(ANEST_CFG.prefix + "fichas_v1"); else lsSet("fichas_v1", prevF);
        if (prevA === null) localStorage.removeItem(ANEST_CFG.prefix + "ficha_active_id"); else lsSet("ficha_active_id", prevA);
        switchTab(tabPrev);
      }
      return sinPx && inicio && medio && fin && abrioHc === 1;
    })());
''',
        "claude": "flujo guiado del paciente activo [`RAPasos 1.0`, solo iniciales: Ficha → Escalas / HC → Nota → Receta y cierre con «Enviar nota al Expediente»; con la ficha DEMO no se ve]",
    },
}


def parchar(app):
    c = APPS[app]
    old, new, n_old, n_new, nombre = c["old"], c["new"], c["n_old"], c["n_new"], c["nombre"]

    d = Doc("apps/%s/index.html" % app)
    for a, b, k in c["bump"]:
        d.rep(a, b, k)
    d.rep('  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n', '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-pasos-1.0.css" />\n', 1)
    d.rep('  <script src="../../core/ra-sheet-1.0.js"></script>\n', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-pasos-1.0.js"></script>\n', 1)
    for a, b in c["hooks"]:
        d.rep(a, b, 1)
    d.rep(c["montaje_antes"], c["montaje"] + c["montaje_antes"], 1)
    d.rep(c["arranque"], c["arranque_nuevo"] + c["arranque"], 1)
    t, k = re.subn(r'\n(\s*)get "raFichaDesdeAtender"\(\) \{ return raFichaDesdeAtender; \},',
                   lambda mm: mm.group(0) + "\n" + mm.group(1) + 'get "raPasos"() { return raPasos; },\n' + mm.group(1) + 'get "switchTab"() { return switchTab; },', d.txt)
    assert k == 1, (app, "puente", k)
    d.txt = t
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if c["prueba_tipo"] == "arreglo":
        m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
        assert m, app + ": no encontré el final del arreglo de pruebas"
        s.txt = s.txt[:m.start()] + "}],\n" + c["prueba"] + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    elif c["prueba_tipo"] == "check":
        s.rep("    var passed = results.filter(", c["prueba"] + "    var passed = results.filter(", 1)
    else:
        s.rep('t("01. CACHE_NAME === \'anest-assist-v1.27\'", ANEST_CFG.cacheName === "anest-assist-v1.27");',
              't("01. CACHE_NAME === \'anest-assist-v1.28\'", ANEST_CFG.cacheName === "anest-assist-v1.28");', 1)
        s.rep('ANEST_CFG.version === "1.27"', 'ANEST_CFG.version === "1.28"', 1)
        s.rep("    return res;\n  };\n  }\n};", c["prueba"] + "    return res;\n  };\n  }\n};", 1)
    s.save()

    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
    w.txt = w.txt.replace("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new))
    w.rep('"../../core/ra-sheet-1.0.js", ', '"../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", ', 1)
    w.save()

    h = Doc("index.html")
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new, 1)
    assert nb != blk and ("v" + new) in nb and ("%d pruebas" % n_new) in nb, app
    h.txt = h.txt[:i] + nb + h.txt[j:]
    h.save()

    e = Doc("pruebas/e2e_ra.cjs")
    a, b = "'%s-assist-v%s'" % (app, old), "'%s-assist-v%s'" % (app, new)
    assert e.txt.count(a) >= 1, a
    e.txt = e.txt.replace(a, b)
    e.save()

    cl = Doc("CLAUDE.md")
    fila = re.search(r"^\| %s \| %s Assist \| v%s \| %d \|.*\) \|$" % (re.escape(app), re.escape(nombre), re.escape(old), n_old), cl.txt, re.M)
    assert fila, app + ": fila de CLAUDE.md"
    linea = fila.group(0)
    nueva = linea.replace("| v%s | %d |" % (old, n_old), "| v%s | %d |" % (new, n_new), 1)
    nueva = nueva[:-len(") |")] + " + " + c["claude"] + ") |"
    cl.txt = cl.txt.replace(linea, nueva, 1)
    cl.save()
    print("   ", app, old, "->", new, "·", n_old, "->", n_new)


for app in APPS:
    if not SOLO or SOLO == app:
        parchar(app)
