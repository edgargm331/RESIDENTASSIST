# -*- coding: utf-8 -*-
"""Urg Assist v1.19 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026: notas con diagnóstico y tratamiento de otra
patología). Plantilla C (ES5):
  1. IMPRESIÓN DIAGNÓSTICA ya no cae escondida a la ficha (`px.dx`): sale lo que se ve en el campo
     o «En estudio». La ficha sigue precargando el campo a la vista.
  2. Al cambiar de paciente activo se limpian los campos de la nota, el diagnóstico de la receta y
     la receta (que venía del protocolo del paciente anterior); la nota anterior queda solo en
     memoria con «Recuperar nota anterior».
  3. Recuadro visible con paciente activo y alergias antes de «Generar NOM-004».
Sin claves nuevas, sin cambiar dosis ni criterios.

Uso:  python herramientas/parches/patch_urg_v1.19.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e

CSS = '''    /* ---------- v1.19 · Nota segura: lo que viene de la ficha se ve antes de entrar ---------- */
    .nota-origen { margin: 10px 0 4px; padding: 11px 13px; border-radius: 14px; border: 1px dashed var(--gold-line); background: var(--gold-soft); font-size: 13px; color: var(--text-2); display: grid; gap: 7px; }
    .nota-origen strong { color: var(--text); }
    .nota-origen .nota-origen-sub { color: var(--muted); font-size: 12.5px; }
    .nota-origen .btn { justify-self: start; }
'''

JS = '''  /* v1.19 · Nota segura: al cambiar de paciente se limpia la nota (recuperable en memoria). */
  var raNotaUltimoPx = null, raNotaUltimoIni = "", raNotaPrev = null;
  var RA_NOTA_CAMPOS = ["note-chief", "note-vitals", "note-hpi", "note-exam", "note-results", "note-dx", "note-plan", "note-prog", "note-final-text", "rx-dx", "rx-indications"];
  function raNotaOrigenRender() {
    var box = $("nota-origen");
    if (!box) return;
    var p = getActivePatient();
    var out = ["<div><strong>Paciente activo:</strong> " + esc(p.initials || "Px") + " · <strong>Alergias:</strong> " + esc(p.allergies || "sin capturar") + "</div>",
      '<div class="nota-origen-sub">Diagnóstico y plan: solo lo que está escrito en los campos de arriba.</div>'];
    if (raNotaPrev) out.push('<button type="button" class="btn btn-secondary btn-sm" id="btn-nota-recuperar">Recuperar nota anterior (' + esc(raNotaPrev.px) + ")</button>");
    box.innerHTML = out.join("");
  }
  function raNotaReset() {
    var snap = {}, lleno = false;
    RA_NOTA_CAMPOS.forEach(function (id) { var el = $(id); if (el) { snap[id] = el.value; if (String(el.value || "").trim()) lleno = true; } });
    raNotaPrev = lleno ? { px: raNotaUltimoIni || "anterior", campos: snap, rx: state.rxItems } : null;
    RA_NOTA_CAMPOS.forEach(function (id) { var el = $(id); if (!el) return; if (el.tagName === "SELECT") el.selectedIndex = 0; else el.value = ""; });
    state.rxItems = [];
    saveDraft();
    updatePiiIndicator();
  }
  document.addEventListener("click", function (e) {
    if (!e.target.closest || !e.target.closest("#btn-nota-recuperar") || !raNotaPrev) return;
    Object.keys(raNotaPrev.campos).forEach(function (id) { var el = $(id); if (el) el.value = raNotaPrev.campos[id]; });
    state.rxItems = raNotaPrev.rx || [];
    raNotaPrev = null;
    renderRx();
    updatePiiIndicator();
    raNotaOrigenRender();
    showToast("Nota anterior recuperada. Revisa que sea del paciente correcto.");
  });

  function syncPatientToUI() {
    var p = getActivePatient();
    if (raNotaUltimoPx != null && raNotaUltimoPx !== p.id) raNotaReset();
    raNotaUltimoPx = p.id; raNotaUltimoIni = p.initials || "Px";'''

TEST = '''    })(), "");

    check("83. v1.19 Nota segura: el diagnóstico no cae a la ficha y cambiar de paciente limpia la nota y permite recuperar", (function () {
      var ids = RA_NOTA_CAMPOS, prev = ids.map(function (i) { return $(i) ? $(i).value : ""; });
      var sP = state.patients, sA = state.activePxId, sPrev = raNotaPrev, sRx = state.rxItems, sDraft = localStorage.getItem(KEYS.draft);
      var sinDx = false, limpio = false;
      try {
        state.patients = [Object.assign(defaultPatient(), { id: "ra-t-a", initials: "A.A.", dx: "Dx de prueba ficha" }), Object.assign(defaultPatient(), { id: "ra-t-b", initials: "B.B.", dx: "" })];
        state.activePxId = "ra-t-a"; raNotaUltimoPx = "ra-t-a"; raNotaUltimoIni = "A.A.";
        $("note-dx").value = ""; $("note-hpi").value = "Dolor de prueba.";
        sinDx = !/Dx de prueba ficha/.test(buildNom004Note());
        state.activePxId = "ra-t-b"; syncPatientToUI();
        limpio = $("note-hpi").value === "" && $("note-dx").value === "" && state.rxItems.length === 0 && !!raNotaPrev && raNotaPrev.px === "A.A." && !!$("btn-nota-recuperar");
      } finally {
        state.patients = sP; state.activePxId = sA; raNotaUltimoPx = sA;
        syncPatientToUI();
        ids.forEach(function (i, k) { if ($(i)) $(i).value = prev[k]; });
        state.rxItems = sRx; raNotaPrev = sPrev;
        if (sDraft === null) localStorage.removeItem(KEYS.draft); else localStorage.setItem(KEYS.draft, sDraft);
        renderRx(); updatePiiIndicator(); raNotaOrigenRender();
      }
      return sinDx && limpio;
    })(), "");

    var passed = results.filter'''

if want("apps/urg/index.html"):
    d = Doc("apps/urg/index.html")
    bump(d, [
        ("<strong>Urg Assist v1.18 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.19 · Motor determinístico offline</strong>", 1),
        ("<strong>Urg Assist v1.18</strong> · Resident Assist", "<strong>Urg Assist v1.19</strong> · Resident Assist", 1),
        ('<span class="ver-chip">Urg v1.18</span>', '<span class="ver-chip">Urg v1.19</span>', 1),
        ("Autodiagnóstico Clínico Determinístico (82 pruebas)", "Autodiagnóstico Clínico Determinístico (83 pruebas)", 1),
    ])
    d.rep("  </style>\n", CSS + "  </style>\n")
    d.rep('''            <div id="pii-alert-box"></div>''', '''            <div id="pii-alert-box"></div>
            <div class="nota-origen no-print" id="nota-origen" aria-live="polite"></div>''')
    d.rep('''  function syncPatientToUI() {
    var p = getActivePatient();''', JS)
    d.rep('''    raHcRefresh();
  }

  function populateFichaModal() {''', '''    raHcRefresh();
    raNotaOrigenRender();
  }

  function populateFichaModal() {''')
    d.rep('''($("note-dx").value || px.dx || "En estudio").trim(),''', '''($("note-dx").value || "En estudio").trim(),''')
    d.rep('''    var rawDx = val("note-dx") || (px && px.dx ? String(px.dx).trim() : "");''', '''    var rawDx = val("note-dx");''')
    d.rep('''    })(), "");

    var passed = results.filter''', TEST)
    # Fin de guardia: sin copia para recuperar y sin volver a crear el borrador purgado
    d.rep('''      syncPatientToUI();
      renderLabs();
      renderHistory();
      showToast("Turno purgado conforme a LFPDPPP.");''', '''      syncPatientToUI();
      raNotaPrev = null; raNotaOrigenRender();
      localStorage.removeItem(KEYS.draft);
      renderLabs();
      renderHistory();
      showToast("Turno purgado conforme a LFPDPPP.");''')
    d.save()

hub_and_e2e("urg", "Urg", "1.18", "1.19", '"ACLS · Tox", "82 pruebas"]', '"ACLS · Tox", "83 pruebas"]')
