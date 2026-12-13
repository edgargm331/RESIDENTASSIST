# -*- coding: utf-8 -*-
"""Geri Assist v1.22 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026: notas con diagnóstico y tratamiento de otra
patología). Plantilla D:
  1. Al cambiar de paciente activo se limpian dictado, signos, 4 esferas VGI, exploración,
     diagnóstico, plan, nota y la receta (cuyos fármacos salen en la nota de «Conciliación»);
     la nota anterior queda solo en memoria con «Recuperar nota anterior».
  2. El borrador al Expediente ya no toma el diagnóstico escondido de la ficha.
  3. Recuadro visible con paciente activo, alergias y, si hay receta, qué fármacos listaría la
     nota de «Conciliación».
Sin claves nuevas, sin cambiar dosis ni criterios.

Uso:  python herramientas/parches/patch_geri_v1.22.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e

CSS = '''    /* ---------- v1.22 · Nota segura: lo que viene de la ficha o de la receta se ve antes de entrar ---------- */
    .nota-origen { margin: 12px 0 2px; padding: 11px 13px; border-radius: 14px; border: 1px dashed var(--gold-line); background: var(--gold-soft); font-size: 13px; color: var(--text-2); display: grid; gap: 7px; }
    .nota-origen strong { color: var(--text); }
    .nota-origen .nota-origen-sub { color: var(--muted); font-size: 12.5px; }
    .nota-origen .btn { justify-self: start; }
'''

JS = '''    /* v1.22 · Nota segura: al cambiar de paciente se limpia la nota y la receta (recuperable solo en memoria). */
    var raNotaUltimoPx = null, raNotaUltimoIni = "", raNotaPrev = null;
    var RA_NOTA_CAMPOS = ["nota-input", "n-ta", "n-fc", "n-fr", "n-temp", "n-spo2", "n-glu", "n-ef", "n-dx", "n-plan", "vgi-esf-clinica", "vgi-esf-funcional", "vgi-esf-mental", "vgi-esf-social", "nota-output"];
    function raNotaOrigenRender() {
      const box = $("nota-origen");
      if (!box) return;
      const px = getActivePx();
      const out = [px
        ? "<div><strong>Paciente activo:</strong> " + escHtml(px.ini || "Px") + " · <strong>Alergias:</strong> " + escHtml(px.alergias || "sin capturar") + "</div>"
        : "<div><strong>Sin paciente activo.</strong> La nota usa solo lo que escribas aquí.</div>"];
      const rx = state.rxItems.map((i) => (DRUG_CATALOG[i.key] ? DRUG_CATALOG[i.key].name : "")).filter(Boolean);
      out.push('<div class="nota-origen-sub">' + (rx.length
        ? "La nota de «Conciliación» listará la receta actual: " + escHtml(rx.join(", ")) + "."
        : "Diagnóstico y plan: solo lo que está escrito en los campos.") + "</div>");
      if (raNotaPrev) out.push('<button type="button" class="btn btn-ghost-gold" id="btn-nota-recuperar">Recuperar nota anterior (' + escHtml(raNotaPrev.px) + ")</button>");
      box.innerHTML = out.join("");
    }
    function raNotaReset(guardar) {
      const snap = {};
      let lleno = false;
      RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) { snap[id] = el.value; if (String(el.value || "").trim()) lleno = true; } });
      raNotaPrev = guardar !== false && (lleno || state.rxItems.length) ? { px: raNotaUltimoIni || "anterior", campos: snap, rx: state.rxItems } : null;
      RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) el.value = ""; });
      state.rxItems = [];
      renderRx();
      /* ACB/Beers, Barthel y laboratorios del paciente anterior no pasan al nuevo; los resultados de escalas
         (que «Importar VGI» y la nota de Conciliación usan) quedan vacíos hasta capturarlas de nuevo. */
      ["btn-acb-reset", "btn-barthel-reset", "btn-lab-clear"].forEach((id) => { const b = $(id); if (b) b.click(); });
      state.lastScores = {};
    }
    /* Fin de guardia: se limpia sin dejar copia para recuperar (LFPDPPP). */
    function raNotaPurgar() { raNotaReset(false); raNotaOrigenRender(); }
    document.addEventListener("click", (e) => {
      if (!e.target.closest || !e.target.closest("#btn-nota-recuperar") || !raNotaPrev) return;
      Object.keys(raNotaPrev.campos).forEach((id) => { const el = $(id); if (el) el.value = raNotaPrev.campos[id]; });
      state.rxItems = raNotaPrev.rx || [];
      raNotaPrev = null;
      renderRx();
      raNotaOrigenRender();
      showToast("Nota anterior recuperada. Revisa que sea del paciente correcto.");
    });

    function syncActivePxToUI() {
      const px = getActivePx();
      const raAid = px ? px.id : "";
      if (raNotaUltimoPx != null && raNotaUltimoPx !== raAid) raNotaReset();
      raNotaUltimoPx = raAid; raNotaUltimoIni = px ? (px.ini || "Px") : "";
      raNotaOrigenRender();'''

TEST = '''          return rule && entero && !!$("btn-hero-nota") && document.querySelectorAll("#tab-vgi .quick-3 .q3").length === 3;
        }],
        ["81. v1.22 Nota segura: cambiar de paciente limpia diagnóstico, plan, receta y escalas ACB/Barthel (recuperable), Fin de guardia no deja copia y el Expediente no toma el dx de la ficha", () => {
          const ctl = Array.from(document.querySelectorAll("input, select, textarea")), ctlPrev = ctl.map((el) => [el.value, el.checked]);
          const sScores = state.lastScores;
          const sL = state.pxList, sA = state.pxActiveId, sRx = state.rxItems, sU = raNotaUltimoPx, sI = raNotaUltimoIni, sPrev = raNotaPrev;
          try {
            const base = { edad: 80, sexo: "F", peso: 60, cfs: 4, tfg: 60, cama: "" };
            state.pxList = [Object.assign({}, base, { id: "ra-t-a", ini: "A.A.", dx: "Dx de prueba ficha" }), Object.assign({}, base, { id: "ra-t-b", ini: "B.B.", dx: "" })];
            state.pxActiveId = "ra-t-a"; raNotaUltimoPx = "ra-t-a"; raNotaUltimoIni = "A.A.";
            $("n-dx").value = ""; $("nota-input").value = "Caída de prueba.";
            state.rxItems = [{ key: Object.keys(DRUG_CATALOG)[0] }];
            const b = raBuildNotaInboxPayload();
            const sinDx = !!b && b.nota.diagnostico === "";
            state.pxActiveId = "ra-t-b"; syncActivePxToUI();
            const limpio = $("nota-input").value === "" && $("n-dx").value === "" && state.rxItems.length === 0 && !state.lastScores.acb && !!raNotaPrev && raNotaPrev.px === "A.A." && raNotaPrev.rx.length === 1 && !!$("btn-nota-recuperar");
            raNotaPurgar();
            return sinDx && limpio && raNotaPrev === null;
          } finally {
            state.pxList = sL; state.pxActiveId = sA; state.rxItems = sRx; raNotaUltimoPx = null;
            syncActivePxToUI();
            ctl.forEach((el, k) => { const [v, c] = ctlPrev[k]; if (el.value !== v || el.checked !== c) { el.value = v; el.checked = c; el.dispatchEvent(new Event("change", { bubbles: true })); el.dispatchEvent(new Event("input", { bubbles: true })); } });
            state.lastScores = sScores;
            renderRx();
            raNotaUltimoPx = sU; raNotaUltimoIni = sI; raNotaPrev = sPrev; raNotaOrigenRender();
          }
        }]
      ];'''

if want("apps/geri/index.html"):
    d = Doc("apps/geri/index.html")
    bump(d, [
        ("Geri Assist v1.21 · Arquitectura Base44", "Geri Assist v1.22 · Arquitectura Base44", 1),
        ('<span class="pill-pre">GERI · </span>v1.21</span>', '<span class="pill-pre">GERI · </span>v1.22</span>', 1),
        ("Geri Assist v1.21 · Resident Assist (residentassist.app)", "Geri Assist v1.22 · Resident Assist (residentassist.app)", 1),
        ("Autodiagnóstico Clínico Determinístico (80 pruebas)", "Autodiagnóstico Clínico Determinístico (81 pruebas)", 1),
        ("Ejecutar 80 pruebas determinísticas", "Ejecutar 81 pruebas determinísticas", 1),
    ])
    d.rep("  </style>\n", CSS + "  </style>\n")
    d.rep('''          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-nota-gen">''', '''          <div class="nota-origen no-print" id="nota-origen" aria-live="polite"></div>

          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-nota-gen">''')
    d.rep('''    function syncActivePxToUI() {
      const px = getActivePx();''', JS)
    d.rep('''    function renderRx() {
      const px = getRxProfile();''', '''    function renderRx() {
      if (typeof raNotaOrigenRender === "function") raNotaOrigenRender();
      const px = getRxProfile();''')
    d.rep('''      const rawDx = v("n-dx") || (fi && fi.dx ? String(fi.dx).trim() : "");''', '''      const rawDx = v("n-dx");''')
    d.rep('''          return rule && entero && !!$("btn-hero-nota") && document.querySelectorAll("#tab-vgi .quick-3 .q3").length === 3;
        }]
      ];''', TEST)
    d.rep('''          raScribePurge();
          state.pxList = [];
          state.pxActiveId = null;''', '''          raScribePurge(); raNotaPurgar();
          state.pxList = [];
          state.pxActiveId = null;''')
    d.save()

hub_and_e2e("geri", "Geri", "1.21", "1.22", '"Beers / STOPP", "80 pruebas"]', '"Beers / STOPP", "81 pruebas"]')
