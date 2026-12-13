# -*- coding: utf-8 -*-
"""Psiq Assist v1.20 · Nota segura: nada de la ficha entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026: notas con diagnóstico y plan de otro paciente).
Plantilla B:
  1. Al cambiar de ficha activa se limpian motivo, padecimiento, examen mental (incluido riesgo
     suicida, que nunca se arrastra de otro paciente), diagnóstico, plan y nota; la nota anterior
     queda solo en memoria con «Recuperar nota anterior».
  2. El borrador al Expediente ya no toma el diagnóstico escondido de la ficha.
  3. Recuadro visible con paciente activo (iniciales), edad/sexo y alergias antes de «Armar Nota».
Sin claves nuevas, sin cambiar dosis ni criterios.

Uso:  python herramientas/parches/patch_psiq_v1.20.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e

CSS = '''    /* ---------- v1.20 · Nota segura: lo que viene de la ficha se ve antes de entrar ---------- */
    .nota-origen { margin: 12px 0 2px; padding: 11px 13px; border-radius: 14px; border: 1px dashed var(--gold-line); background: var(--gold-soft); font-size: 13px; color: var(--text-2); display: grid; gap: 7px; }
    .nota-origen strong { color: var(--text); }
    .nota-origen .nota-origen-sub { color: var(--muted); font-size: 12.5px; }
    .nota-origen .btn { justify-self: start; }
'''

JS = '''    /* v1.20 · Nota segura: al cambiar de ficha activa se limpia la nota (recuperable solo en memoria). */
    var raNotaUltimoPx = null, raNotaUltimoIni = "", raNotaPrev = null;
    var raNotaEnPruebas = false; /* el autodiagnóstico cambia fichas de prueba: no debe borrar la nota del médico */
    var RA_NOTA_CAMPOS = ["n04-sv", "n04-motivo", "nota-raw", "n04-app", "em-porte", "em-conciencia", "em-atencion", "em-lenguaje", "em-afecto", "em-pensamiento", "em-senso", "em-juicio", "em-riesgo", "n04-dx", "n04-plan", "n04-pronostico", "nota-output"];
    function raNotaOrigenRender() {
      const box = $("nota-origen");
      if (!box) return;
      const f = getActiveFicha();
      const out = [f
        ? "<div><strong>Paciente activo:</strong> " + escapeHtml(f.ini || "Px") + (f.edad ? " · " + escapeHtml(f.edad) + " años" : "") + (f.sexo ? " · " + escapeHtml(f.sexo) : "") + " · <strong>Alergias:</strong> " + escapeHtml(f.alergias || "sin capturar") + "</div>"
        : "<div><strong>Sin paciente activo.</strong> La nota usa solo lo que escribas aquí.</div>",
        '<div class="nota-origen-sub">Diagnóstico, plan y riesgo: solo lo que está escrito en los campos. Al cambiar de paciente se limpian la nota, las escalas (incluida C-SSRS) y la receta.</div>'];
      if (raNotaPrev) out.push('<button type="button" class="btn btn-ghost-gold" id="btn-nota-recuperar">Recuperar nota anterior (' + escapeHtml(raNotaPrev.px) + ")</button>");
      box.innerHTML = out.join("");
    }
    /* Escalas del paciente (C-SSRS, SAD PERSONS, PHQ-9, GAD-7, YMRS, cognitivo, QTc, EPS): se reinician al cambiar de paciente. */
    var RA_NOTA_ESCALAS = ["btn-phq9-reset", "btn-gad7-reset", "btn-ymrs-reset", "btn-suic-reset", "btn-cog-reset", "btn-qtc-reset", "btn-eps-reset"];
    function raNotaReset(guardar) {
      const snap = {};
      let lleno = state.rxItems.length > 0;
      RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) { snap[id] = el.value; if (String(el.value || "").trim()) lleno = true; } });
      raNotaPrev = guardar !== false && lleno ? { px: raNotaUltimoIni || "anterior", campos: snap, rx: state.rxItems } : null;
      RA_NOTA_CAMPOS.forEach((id) => { const el = $(id); if (el) el.value = ""; });
      state.rxItems = [];
      renderRx();
      RA_NOTA_ESCALAS.forEach((id) => { const b = $(id); if (b) b.click(); });
    }
    /* Fin de guardia: se limpia sin dejar copia para recuperar (LFPDPPP). */
    function raNotaPurgar() { raNotaReset(false); raNotaOrigenRender(); }
    document.addEventListener("click", (e) => {
      if (!e.target.closest || !e.target.closest("#btn-nota-recuperar") || !raNotaPrev) return;
      Object.keys(raNotaPrev.campos).forEach((id) => { const el = $(id); if (el) el.value = raNotaPrev.campos[id]; });
      state.rxItems = raNotaPrev.rx || [];
      renderRx();
      raNotaPrev = null;
      raNotaOrigenRender();
      showToast("Nota anterior recuperada. Revisa que sea del paciente correcto.");
    });

    function renderFichasUI() {
      const fichas = getFichas();
      const active = getActiveFicha();
      const raAid = active ? active.id : "";
      if (raNotaUltimoPx != null && raNotaUltimoPx !== raAid && !raNotaEnPruebas) raNotaReset();
      raNotaUltimoPx = raAid; raNotaUltimoIni = active ? (active.ini || "Px") : "";
      raNotaOrigenRender();'''

TEST = '''          return rule && !!$("btn-hero-nota") && document.querySelectorAll("#tab-escalas .quick-3 .q3").length === 3;
        }],
        ["76. v1.20 Nota segura: cambiar de ficha limpia diagnóstico, plan, riesgo suicida y C-SSRS (recuperable), Fin de guardia no deja copia y el Expediente no toma el dx de la ficha", () => {
          const ctl = Array.from(document.querySelectorAll("input, select, textarea")), ctlPrev = ctl.map((el) => [el.value, el.checked]);
          const sRx = state.rxItems;
          const sF = localStorage.getItem(STORAGE_KEYS.fichas), sA = localStorage.getItem(STORAGE_KEYS.activeFicha);
          const sU = raNotaUltimoPx, sI = raNotaUltimoIni, sPrev = raNotaPrev;
          raNotaEnPruebas = false;
          try {
            const now = Date.now();
            LS.set(STORAGE_KEYS.fichas, [{ id: "ra-t-a", ini: "A.A.", edad: "40", sexo: "M", dx: "Dx de prueba ficha", ts: now }, { id: "ra-t-b", ini: "B.B.", edad: "30", sexo: "F", dx: "", ts: now }]);
            LS.setRaw(STORAGE_KEYS.activeFicha, "ra-t-a"); raNotaUltimoPx = "ra-t-a"; raNotaUltimoIni = "A.A.";
            $("n04-dx").value = ""; $("nota-raw").value = "Ánimo bajo de prueba."; $("em-riesgo").value = "Riesgo de prueba"; $("cssrs-1").checked = true;
            const b = raBuildNotaInboxPayload();
            const sinDx = !!b && b.nota.diagnostico === "";
            LS.setRaw(STORAGE_KEYS.activeFicha, "ra-t-b"); renderFichasUI();
            const limpio = $("nota-raw").value === "" && $("em-riesgo").value === "" && $("n04-dx").value === "" && !$("cssrs-1").checked && !!raNotaPrev && raNotaPrev.px === "A.A." && !!$("btn-nota-recuperar");
            raNotaPurgar();
            return sinDx && limpio && raNotaPrev === null;
          } finally {
            if (sF === null) localStorage.removeItem(STORAGE_KEYS.fichas); else localStorage.setItem(STORAGE_KEYS.fichas, sF);
            if (sA === null) localStorage.removeItem(STORAGE_KEYS.activeFicha); else localStorage.setItem(STORAGE_KEYS.activeFicha, sA);
            raNotaUltimoPx = null; renderFichasUI();
            state.rxItems = sRx; renderRx();
            ctl.forEach((el, k) => { const [v, c] = ctlPrev[k]; if (el.value !== v || el.checked !== c) { el.value = v; el.checked = c; el.dispatchEvent(new Event("change", { bubbles: true })); el.dispatchEvent(new Event("input", { bubbles: true })); } });
            raNotaUltimoPx = sU; raNotaUltimoIni = sI; raNotaPrev = sPrev; raNotaOrigenRender();
            raNotaEnPruebas = true;
          }
        }]
      ];'''

if want("apps/psiq/index.html"):
    d = Doc("apps/psiq/index.html")
    bump(d, [
        ("Psiq Assist v1.19 · Extensiones mínimas", "Psiq Assist v1.20 · Extensiones mínimas", 1),
        ('<span class="pill-pre">PSIQ · </span>v1.19</span>', '<span class="pill-pre">PSIQ · </span>v1.20</span>', 1),
        ("Psiq Assist v1.19 · Resident Assist Ecosystem", "Psiq Assist v1.20 · Resident Assist Ecosystem", 1),
        ("Suite de 75 Pruebas Determinísticas", "Suite de 76 Pruebas Determinísticas", 1),
        ("Ejecutar 75 pruebas determinísticas", "Ejecutar 76 pruebas determinísticas", 1),
    ])
    d.rep("  </style>\n", CSS + "  </style>\n")
    d.rep('''          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-nota-build">''', '''          <div class="nota-origen no-print" id="nota-origen" aria-live="polite"></div>

          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-nota-build">''')
    d.rep('''    function renderFichasUI() {
      const fichas = getFichas();
      const active = getActiveFicha();''', JS)
    d.rep('''      const rawDx = v("n04-dx") || (fi ? String(fi.dx || "").trim() : "");''', '''      const rawDx = v("n04-dx");''')
    d.rep('''        if (ok) {
          raScribePurge();
          try { localStorage.removeItem(STORAGE_KEYS.hc); } catch (_) {}''', '''        if (ok) {
          raScribePurge(); raNotaPurgar();
          try { localStorage.removeItem(STORAGE_KEYS.hc); } catch (_) {}''')
    d.rep('''          return rule && !!$("btn-hero-nota") && document.querySelectorAll("#tab-escalas .quick-3 .q3").length === 3;
        }]
      ];''', TEST)
    d.rep('''    function runDeterministicTests() {
      const tests = [''', '''    function runDeterministicTests() {
      raNotaEnPruebas = true;
      const tests = [''')
    d.rep('''      showToast("Pruebas: " + passed + "/" + tests.length + " aprobadas.");
    }''', '''      raNotaEnPruebas = false;
      showToast("Pruebas: " + passed + "/" + tests.length + " aprobadas.");
    }''')
    d.save()

hub_and_e2e("psiq", "Psiq", "1.19", "1.20", '"CIWA-Ar · COWS", "75 pruebas"]', '"CIWA-Ar · COWS", "76 pruebas"]')
