# -*- coding: utf-8 -*-
"""Radio Assist v1.17 · Bloque 2b (fila 124): Nota segura del informe al cambiar de paciente + hojas cómodas en iPhone.

Un solo cambio:
  - Nota segura: al elegir, crear o borrar la ficha activa, el borrador del informe (#radio-informe-input) se limpia
    para que no arrastre hallazgos del paciente anterior; queda en memoria (solo esta sesión) con el botón
    «Recuperar informe anterior». #informe-origen muestra paciente activo (iniciales) y alergias. Fin de guardia y
    «Borrar pacientes» limpian sin dejar copia (LFPDPPP). Pasar de «sin paciente» al primero no borra lo escrito.
    Sin claves nuevas de localStorage; sin cambios clínicos.
  - Carga core/ra-sheet-1.0.js (teclado de iOS, barra fija y deslizar para cerrar).
  - +1 prueba (78), tarjeta del Hub, caché radio-assist-v1.17 y fila de CLAUDE.md.

Uso:  python herramientas/parches/patch_radio_v1.17.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/radio/index.html")
d.rep("Radio Assist v1.16", "Radio Assist v1.17", 3)
d.rep('<span class="pill-pre">RAD · </span>v1.16</span>', '<span class="pill-pre">RAD · </span>v1.17</span>', 1)
d.rep('version: "1.16", prefix:', 'version: "1.17", prefix:', 1)
d.rep("Autodiagnóstico determinístico (77 pruebas)", "Autodiagnóstico determinístico (78 pruebas)", 1)
d.rep("Ejecutar pruebas (77)", "Ejecutar pruebas (78)", 1)
d.rep('  <script src="../../core/ra-study-link-1.0.js"></script>', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>', 1)

d.rep("  </style>\n", '''    /* ---------- v1.17 · Nota segura del informe ---------- */
    .nota-origen { margin: 0 0 12px; padding: 11px 13px; border-radius: 14px; border: 1px dashed var(--gold-line, rgba(214, 165, 64, 0.42)); background: var(--gold-soft, rgba(214, 165, 64, 0.10)); font-size: 13px; color: var(--text-2, var(--text)); display: grid; gap: 7px; }
    .nota-origen strong { color: var(--text); }
    .nota-origen .btn { justify-self: start; }
  </style>
''', 1)

d.rep('''            <p class="cfg-help">Estructura el reporte con el Escriba sin enviar datos personales a la IA o edita el borrador localmente.</p>
            <textarea id="radio-informe-input"''', '''            <div id="informe-origen" class="nota-origen no-print" role="status" aria-live="polite"></div>
            <p class="cfg-help">Estructura el reporte con el Escriba sin enviar datos personales a la IA o edita el borrador localmente.</p>
            <textarea id="radio-informe-input"''', 1)

JS = '''      /* v1.17 · Nota segura: al cambiar de paciente el borrador del informe se limpia; el anterior queda solo en memoria (esta sesión) para «Recuperar». */
      var raNotaUltimoPx = "", raNotaUltimoIni = "", raNotaPrev = null; /* var: updatePxIndicators puede correr antes de esta línea */
      function raNotaOrigenRender() {
        const box = $("informe-origen"); if (!box) return;
        const f = getActiveFicha();
        const out = [f
          ? "<div><strong>Paciente activo:</strong> " + escapeHtml(initialsOf(f.nombre)) + " · <strong>Alergias:</strong> " + escapeHtml(f.alergias || "sin capturar") + "</div>"
          : "<div><strong>Sin paciente activo.</strong> El informe usa solo lo que escribas aquí.</div>"];
        if (raNotaPrev) out.push('<button type="button" class="btn btn-secondary btn-sm" id="btn-informe-recuperar">Recuperar informe anterior (' + escapeHtml(raNotaPrev.px) + ")</button>");
        box.innerHTML = out.join("");
      }
      function raNotaReset(guardar) {
        const ed = $("radio-informe-input"), txt = ed ? ed.value : "";
        raNotaPrev = guardar !== false && txt.trim() ? { px: raNotaUltimoIni || "anterior", texto: txt } : null;
        if (ed) ed.value = "";
      }
      /* Fin de guardia / borrar pacientes: se limpia sin dejar copia para recuperar (LFPDPPP). */
      function raNotaPurgar() { raNotaReset(false); raNotaOrigenRender(); }
      function raNotaPxCambio() {
        const f = getActiveFicha(), id = f ? f.id : "";
        if (raNotaUltimoPx && raNotaUltimoPx !== id) raNotaReset(); /* de «sin paciente» al primero no se borra nada */
        raNotaUltimoPx = id; raNotaUltimoIni = f ? initialsOf(f.nombre) : "";
        raNotaOrigenRender();
      }
      document.addEventListener("click", (e) => {
        if (!e.target.closest || !e.target.closest("#btn-informe-recuperar") || !raNotaPrev) return;
        const ed = $("radio-informe-input"); if (ed) ed.value = raNotaPrev.texto;
        raNotaPrev = null; raNotaOrigenRender();
        showToast("Informe anterior recuperado. Revisa que sea del paciente correcto.");
      });

      function updatePxIndicators() {'''
d.rep("      function updatePxIndicators() {", JS, 1)
d.rep('''          $("kpi-px-status").textContent = "Sin Px"; $("kpi-px-sub").textContent = "Toca para capturar ficha";
        }
        raHcRefresh();''', '''          $("kpi-px-status").textContent = "Sin Px"; $("kpi-px-sub").textContent = "Toca para capturar ficha";
        }
        raNotaPxCambio();
        raHcRefresh();''', 1)
d.rep('''$("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); activeFichaId = null; renderFichaModal(); $("ficha-nombre").focus(); });''',
      '''$("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); activeFichaId = null; raNotaPxCambio(); renderFichaModal(); $("ficha-nombre").focus(); });''', 1)
d.rep('''        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;
        saveHistoryStore(); saveFichas(); renderHistory();''', '''        raScribePurge(); raNotaPurgar(); historyItems = []; fichas = []; activeFichaId = null;
        saveHistoryStore(); saveFichas(); renderHistory();''', 1)
d.rep('''        raScribePurge(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");''',
      '''        raScribePurge(); raNotaPurgar(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");''', 1)
d.rep('          get "updatePxIndicators"() { return updatePxIndicators; },', '''          get "raNotaPrev"() { return raNotaPrev; }, set "raNotaPrev"(v) { raNotaPrev = v; },
          get "raNotaPurgar"() { return raNotaPurgar; },
          get "updatePxIndicators"() { return updatePxIndicators; },''', 1)
d.save()

s = Doc("apps/radio/selftest.js")
TEST = '''}],
          ["v1.17 Nota segura: al cambiar de paciente el informe se limpia y se puede recuperar; Fin de guardia no deja copia; de «sin paciente» al primero no se borra nada", () => {
            const sF = fichas, sA = activeFichaId, ed = $("radio-informe-input"), prevTxt = ed.value, sPrev = raNotaPrev;
            try {
              fichas = [{ id: "ns_a", nombre: "Ana Prueba", alergias: "" }, { id: "ns_b", nombre: "Beto Prueba", alergias: "" }];
              activeFichaId = "ns_a"; updatePxIndicators();
              ed.value = "Hallazgos del paciente A";
              activeFichaId = "ns_b"; updatePxIndicators();
              const limpio = ed.value === "" && !!raNotaPrev && raNotaPrev.px === "AP" && !!$("btn-informe-recuperar");
              $("btn-informe-recuperar").click();
              const recuperado = ed.value === "Hallazgos del paciente A" && raNotaPrev === null && !$("btn-informe-recuperar");
              raNotaPurgar();
              const purga = raNotaPrev === null && ed.value === "" && !!$("informe-origen");
              return limpio && recuperado && purga;
            } finally {
              ed.value = ""; fichas = sF; activeFichaId = sA; updatePxIndicators();
              ed.value = prevTxt; raNotaPrev = sPrev; updatePxIndicators();
            }
          }]
        ];
        return tests;'''
s.rep("}]\n        ];\n        return tests;", TEST, 1)
s.save()

w = Doc("apps/radio/sw.js")
w.rep("Radio Assist v1.16", "Radio Assist v1.17", 1)
w.rep('const CACHE_NAME = "radio-assist-v1.16";', 'const CACHE_NAME = "radio-assist-v1.17";', 1)
w.rep('"../../core/ra-ds-1.0.css",', '"../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js",', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Radio Assist",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.16"', 'version: "v1.17"', 1).replace('"77 pruebas"', '"78 pruebas"', 1)
assert nb != blk and 'v1.17' in nb and '78 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'radio-assist-v1.16'") >= 1
e.txt = e.txt.replace("'radio-assist-v1.16'", "'radio-assist-v1.17'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| radio | Radio Assist | v1.16 | 77 |", "| radio | Radio Assist | v1.17 | 78 |", 1)
c.rep("HC NOM-004 `RAHCUi 1.0` solicitud estudio -> informe + Escriba 1.1 audio", "nota segura del informe: al cambiar de paciente se limpia y se puede recuperar + HC NOM-004 `RAHCUi 1.0` solicitud estudio -> informe + Escriba 1.1 audio", 1)
c.save()
