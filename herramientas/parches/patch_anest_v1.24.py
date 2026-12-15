# -*- coding: utf-8 -*-
"""Anest Assist v1.24 · Bloque 2b (fila 124): Nota segura al cambiar de paciente + hojas cómodas en iPhone.

Un solo cambio:
  - Nota segura: al elegir, crear o borrar la ficha activa, la nota (#nota-editor) se limpia para que no
    arrastre datos del paciente anterior; queda en memoria (solo esta sesión) con el botón
    «Recuperar nota anterior». Un recuadro #nota-origen muestra paciente activo (iniciales) y alergias.
    Fin de guardia limpia la nota sin dejar copia (LFPDPPP). Pasar de «sin paciente» al primer paciente no
    borra lo que ya escribiste. Sin claves nuevas de localStorage; sin cambios clínicos.
  - Carga core/ra-sheet-1.0.js (teclado de iOS, barra fija y deslizar para cerrar) y compacta la portada en teléfono.
  - +1 prueba (93), tarjeta del Hub, caché anest-assist-v1.24 y fila de CLAUDE.md.

Uso:  python herramientas/parches/patch_anest_v1.24.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

OLD, NEW = "1.23", "1.24"

d = Doc("apps/anest/index.html")
d.rep("Anest Assist v1.23", "Anest Assist v1.24", 4)
d.rep('<span class="badge accent">v1.23</span>', '<span class="badge accent">v1.24</span>', 1)
d.rep("anest-assist-v1.23", "anest-assist-v1.24", 2)
d.rep('version: "1.23",', 'version: "1.24",', 1)
d.rep("Autodiagnóstico (92 pru", "Autodiagnóstico (93 pru", 1)
d.rep("Pruebas (92)</button>", "Pruebas (93)</button>", 1)
d.rep('  <script src="../../core/ra-study-link-1.0.js"></script>', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>', 1)

CSS = '''    /* ---------- v1.24 · Nota segura y portada compacta en teléfono ---------- */
    .nota-origen { margin: 0 0 12px; padding: 11px 13px; border-radius: 14px; border: 1px dashed var(--gold-line, rgba(214, 165, 64, 0.42)); background: var(--gold-soft, rgba(214, 165, 64, 0.10)); font-size: 13px; color: var(--text-2, var(--text)); display: grid; gap: 7px; }
    .nota-origen strong { color: var(--text); }
    .nota-origen .btn { justify-self: start; }
    @media (max-width: 859.98px) {
      .hero { padding: 10px 14px; margin-bottom: 8px; }
      .hero p { display: none; }
    }
'''
d.rep("    .subnav { display: flex; gap: 6px;", CSS + "    .subnav { display: flex; gap: 6px;", 1)

d.rep('''      <div class="card">
        <div class="grid-2">
          <div class="field">
            <label for="nota-tipo">Tipo de nota (8 formatos)</label>''', '''      <div class="card">
        <div id="nota-origen" class="nota-origen no-print" role="status" aria-live="polite"></div>
        <div class="grid-2">
          <div class="field">
            <label for="nota-tipo">Tipo de nota (8 formatos)</label>''', 1)

JS = '''  /* v1.24 · Nota segura: al cambiar de paciente la nota se limpia; la anterior queda solo en memoria (esta sesión) para «Recuperar». */
  var raNotaUltimoPx = "", raNotaUltimoIni = "", raNotaPrev = null; /* var: updatePatientStrip puede correr antes de esta línea */
  function raNotaOrigenRender() {
    var box = $("nota-origen"); if (!box) return;
    var px = getActivePatient();
    var out = [px.isDemo
      ? "<div><strong>Sin paciente activo.</strong> La nota usa solo lo que escribas aquí.</div>"
      : "<div><strong>Paciente activo:</strong> " + esc(px.ini) + " · <strong>Alergias:</strong> " + esc(px.alergias || "sin capturar") + "</div>"];
    if (raNotaPrev) out.push('<button type="button" class="btn sm" id="btn-nota-recuperar">Recuperar nota anterior (' + esc(raNotaPrev.px) + ")</button>");
    box.innerHTML = out.join("");
  }
  function raNotaReset(guardar) {
    var ed = $("nota-editor"), txt = ed ? ed.value : "", tipo = $("nota-tipo");
    raNotaPrev = guardar !== false && txt.trim() ? { px: raNotaUltimoIni || "anterior", texto: txt, tipo: tipo ? tipo.value : "" } : null;
    if (ed) ed.value = "";
    var pii = $("nota-pii-box"); if (pii) { pii.className = "res-box hidden"; pii.textContent = ""; }
  }
  /* Fin de guardia: se limpia sin dejar copia para recuperar (LFPDPPP). */
  function raNotaPurgar() { raNotaReset(false); raNotaOrigenRender(); }
  function raNotaPxCambio() {
    var px = getActivePatient(), id = px.isDemo ? "" : px.id;
    if (raNotaUltimoPx && raNotaUltimoPx !== id) raNotaReset(); /* de «sin paciente» al primero no se borra nada */
    raNotaUltimoPx = id; raNotaUltimoIni = px.isDemo ? "" : px.ini;
    raNotaOrigenRender();
  }
  document.addEventListener("click", function (e) {
    if (!e.target.closest || !e.target.closest("#btn-nota-recuperar") || !raNotaPrev) return;
    var ed = $("nota-editor"), tipo = $("nota-tipo");
    if (ed) ed.value = raNotaPrev.texto;
    if (tipo && raNotaPrev.tipo) tipo.value = raNotaPrev.tipo;
    raNotaPrev = null; raNotaOrigenRender();
    showToast("Nota anterior recuperada. Revisa que sea del paciente correcto.");
  });

  function updatePatientStrip() {'''
d.rep("  function updatePatientStrip() {", JS, 1)
d.rep('''    $("px-pill-count").textContent = `${list.length} ficha${list.length===1?"":"s"}`;
    raHcRefresh();''', '''    $("px-pill-count").textContent = `${list.length} ficha${list.length===1?"":"s"}`;
    raNotaPxCambio();
    raHcRefresh();''', 1)
d.rep('''  function finDeGuardiaPurge() {
    raScribePurge();''', '''  function finDeGuardiaPurge() {
    raScribePurge(); raNotaPurgar();''', 1)
d.rep('          get "lsSet"() { return lsSet; },', '''          get "lsSet"() { return lsSet; },
          get "raNotaPrev"() { return raNotaPrev; }, set "raNotaPrev"(v) { raNotaPrev = v; },
          get "raNotaPurgar"() { return raNotaPurgar; },
          get "updatePatientStrip"() { return updatePatientStrip; },''', 1)
d.save()

s = Doc("apps/anest/selftest.js")
s.rep('t("01. CACHE_NAME === \'anest-assist-v1.23\'", ANEST_CFG.cacheName === "anest-assist-v1.23");',
      't("01. CACHE_NAME === \'anest-assist-v1.24\'", ANEST_CFG.cacheName === "anest-assist-v1.24");', 1)
s.rep('ANEST_CFG.version === "1.23");', 'ANEST_CFG.version === "1.24");', 1)
TEST = '''    t("93. v1.24 Nota segura: al cambiar de paciente la nota se limpia y se puede recuperar; Fin de guardia no deja copia; de «sin paciente» al primero no se borra nada",
      (() => {
        const sF = lsGet("fichas_v1", "[]"), sA = lsGet("ficha_active_id", ""), ed = $("nota-editor"), prevTxt = ed.value, sPrev = raNotaPrev;
        try {
          const base = { sala: "Qx", edad: 40, sexo: "M", peso: 70, talla: 170, cr: 0.9, asa: "II", cx: "Prueba", alergias: "" };
          lsSet("fichas_v1", JSON.stringify([Object.assign({ id: "ns_a", ini: "AA" }, base), Object.assign({ id: "ns_b", ini: "BB" }, base)]));
          lsSet("ficha_active_id", "ns_a"); updatePatientStrip();
          ed.value = "Nota del paciente A";
          lsSet("ficha_active_id", "ns_b"); updatePatientStrip();
          const limpio = ed.value === "" && !!raNotaPrev && raNotaPrev.px === "AA" && !!$("btn-nota-recuperar");
          $("btn-nota-recuperar").click();
          const recuperada = ed.value === "Nota del paciente A" && raNotaPrev === null && !$("btn-nota-recuperar");
          lsSet("ficha_active_id", "ns_a"); updatePatientStrip();
          raNotaPurgar();
          const purga = raNotaPrev === null && ed.value === "" && !!$("nota-origen");
          return limpio && recuperada && purga;
        } finally {
          ed.value = ""; lsSet("fichas_v1", sF); lsSet("ficha_active_id", sA); updatePatientStrip();
          ed.value = prevTxt; raNotaPrev = sPrev; updatePatientStrip();
        }
      })());
    return res;
  };
  }
};'''
s.rep("    return res;\n  };\n  }\n};", TEST, 1)
s.save()

w = Doc("apps/anest/sw.js")
w.rep("Anest Assist v1.23", "Anest Assist v1.24", 1)
w.rep('const CACHE_NAME = "anest-assist-v1.23";', 'const CACHE_NAME = "anest-assist-v1.24";', 1)
w.rep('"../../core/ra-ds-1.0.css",', '"../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js",', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Anest Assist",')
blk_end = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:blk_end]
nb = blk.replace('version: "v1.23"', 'version: "v1.24"', 1).replace('"92 pruebas"', '"93 pruebas"', 1)
assert nb != blk and 'v1.24' in nb and '93 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[blk_end:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
k = e.txt.count("'anest-assist-v1.23'")
assert k >= 1
e.txt = e.txt.replace("'anest-assist-v1.23'", "'anest-assist-v1.24'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| anest | Anest Assist | v1.23 | 92 |", "| anest | Anest Assist | v1.24 | 93 |", 1)
c.rep("HC NOM-004 `RAHCUi 1.0` en `anest_hc` + Escriba 1.1 audio", "nota segura: al cambiar de paciente la nota se limpia y se puede recuperar + HC NOM-004 `RAHCUi 1.0` en `anest_hc` + Escriba 1.1 audio", 1)
c.save()
