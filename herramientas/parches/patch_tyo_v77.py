# -*- coding: utf-8 -*-
"""TyO Assist v77 · Bloque 2b (fila 124): 5 pestañas abajo, Inicio minimalista y hojas cómodas en iPhone.

Un solo cambio:
  - Barra inferior de 5 pestañas (Inicio · Urgencias · Recetas · Notas · Más). Estudios, Historial y Rol de
    guardias se abren desde «Más» (#tab-mas) y conservan sus ids, módulos y datos; cada una tiene su «‹ Más».
    «Más» queda marcada mientras estás en cualquiera de las tres. Si apagas esos módulos, «Más» se oculta.
  - Inicio minimalista en teléfono (< 860 px), igual que MG v1.14: tarjetas y accesos más bajos sin texto de relleno.
  - Carga core/ra-sheet-1.0.js (teclado de iOS, barra fija y deslizar para cerrar hojas).
  - +3 pruebas (105, 106 y 107), tarjeta del Hub, caché tyo-assist-v77 y fila de CLAUDE.md.
La nota segura de TyO (limpiar al cambiar de paciente) queda para la siguiente versión.

Uso:  python herramientas/parches/patch_tyo_v77.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, css_panel

d = Doc("apps/tyo/index.html")
d.rep('<span id="foot-version">v76 Intuitiva</span>', '<span id="foot-version">v77 Intuitiva</span>', 1)
d.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">v76</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v77</span></h3>', 1)
d.rep('      version: "76",\n      versionLabel: "v76 Intuitiva",', '      version: "77",\n      versionLabel: "v77 Intuitiva",', 1)
d.rep("Autodiagnóstico determinístico (104 pruebas)", "Autodiagnóstico determinístico (107 pruebas)", 1)
d.rep("Ejecutar pruebas (104)", "Ejecutar pruebas (107)", 1)
d.rep('  <script src="../../core/ra-study-link-1.0.js"></script>', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>', 1)

# 1) Barra inferior: tres botones -> «Más»
patron = re.compile(r'(      <button type="button" class="nav-btn" data-tab="tab-estudios"[^\n]*\n)(      <button type="button" class="nav-btn" data-tab="tab-hist"[^\n]*\n)(      <button type="button" class="nav-btn" data-tab="tab-rol"[^\n]*\n)')
m = patron.search(d.txt)
if not m or len(patron.findall(d.txt)) != 1:
    sys.exit("no encontré los tres botones Estudios/Historial/Rol de la barra inferior")
MAS_BTN = '      <button type="button" class="nav-btn" data-tab="tab-mas" data-mod-any="tab-estudios tab-hist tab-rol"><span class="ico"><svg class="ic"><use href="#i-grid"/></svg></span><span>Más</span></button>\n'
d.txt = d.txt[:m.start()] + MAS_BTN + d.txt[m.end():]

# 2) Panel «Más» (acceso a Estudios, Historial y Rol) antes de la pestaña Estudios
ANCLA = '''    <!-- =========================================================
         TAB 4: ESTUDIOS (LABS OFFLINE · VISION IA)
    ========================================================== -->
    <section id="tab-estudios" class="tab-panel">
'''
PANEL_MAS = '''    <!-- =========================================================
         TAB MÁS (v77): Estudios, Historial y Rol de guardias
    ========================================================== -->
    <section id="tab-mas" class="tab-panel" aria-label="Más: Estudios, Historial y Rol de guardias">
      <div class="band band-alt">
        <div class="section-hdr no-print"><h2>Más</h2></div>
        <div class="tile-list no-print" id="mas-lista">
          <button type="button" class="tile" data-more-go="tab-estudios" data-mod="tab-estudios">
            <span class="tile-ico"><svg class="ic"><use href="#i-scan"/></svg></span>
            <span class="tile-body"><span class="tile-title">Estudios</span><span class="tile-sub">Laboratorios críticos y Vision IA</span></span>
          </button>
          <button type="button" class="tile" data-more-go="tab-hist" data-mod="tab-hist">
            <span class="tile-ico"><svg class="ic"><use href="#i-clock"/></svg></span>
            <span class="tile-body"><span class="tile-title">Historial</span><span class="tile-sub">Notas y recetas guardadas · Fin de guardia</span></span>
          </button>
          <button type="button" class="tile" data-more-go="tab-rol" data-mod="tab-rol">
            <span class="tile-ico"><svg class="ic"><use href="#i-calendar"/></svg></span>
            <span class="tile-body"><span class="tile-title">Rol de guardias</span><span class="tile-sub">Guardias, vacaciones y cambios</span></span>
          </button>
        </div>
      </div>
    </section>

'''
d.rep(ANCLA, PANEL_MAS + ANCLA, 1)

# 3) Botón «‹ Más» al inicio de cada una de las tres pestañas
VOLVER = '      <div class="more-back no-print"><button type="button" class="btn btn-ghost-gold btn-sm" data-more-go="tab-mas">‹ Más</button></div>\n'
for tid in ("tab-estudios", "tab-hist"):
    d.rep('    <section id="%s" class="tab-panel">\n' % tid, '    <section id="%s" class="tab-panel">\n' % tid + VOLVER, 1)
d.rep('    <section id="tab-rol" class="tab-panel" data-mod="tab-rol">\n', '    <section id="tab-rol" class="tab-panel" data-mod="tab-rol">\n' + VOLVER, 1)

# 4) Navegación: «Más» queda marcada en las tres pestañas y los accesos abren la pestaña
d.rep('''        const btn = document.querySelector('.nav-btn[data-tab="' + tabId + '"]');
        if (btn) btn.classList.add("active");
        syncThumbDockVisibility(tabId);''', '''        const navId = (tabId === "tab-estudios" || tabId === "tab-hist" || tabId === "tab-rol") ? "tab-mas" : tabId; /* v77: «Más» agrupa estas tres */
        const btn = document.querySelector('.nav-btn[data-tab="' + navId + '"]');
        if (btn) btn.classList.add("active");
        syncThumbDockVisibility(tabId);''', 1)
d.rep('''      document.querySelectorAll("#calc-subnav button").forEach((btn) => {''', '''      document.addEventListener("click", (e) => {
        const go = e.target.closest && e.target.closest("[data-more-go]");
        if (go) switchTab(go.dataset.moreGo);
      });

      document.querySelectorAll("#calc-subnav button").forEach((btn) => {''', 1)

# 5) CSS: «‹ Más» + Inicio minimalista en teléfono
d.rep("  </style>\n", "    /* ---------- v77 · Pestaña Más ---------- */\n    .more-back { padding: 10px 16px 0; }\n" + css_panel("#tab-calc", "77").replace("      .quick-chip { height: 36px; padding: 0 12px; font-size: 12.5px; }\n", "") + "  </style>\n"  # TyO: los atajos de guardia conservan 40 px (prueba 58), 1)
d.save()

# ---------------- autodiagnóstico
s = Doc("apps/tyo/selftest.js")
s.rep('''const histNavHidden = document.querySelector('.nav-btn[data-tab="tab-hist"]').classList.contains("mod-off");''',
      '''const histNavHidden = document.querySelector('[data-more-go="tab-hist"]').classList.contains("mod-off");''', 1)
s.rep('''document.querySelector('.nav-btn[data-tab="tab-rol"]') &&''', '''document.querySelector('[data-more-go="tab-rol"]') &&''', 1)
TESTS = r'''
        addTest("105. v77 Barra inferior de 5 pestañas: Estudios, Historial y Rol viven en «Más» y «Más» queda activa en las tres",
          (() => {
            const prev = document.querySelector(".tab-panel.active"), prevId = prev ? prev.id : "tab-calc";
            const cinco = document.querySelectorAll(".bottom-nav .nav-btn").length === 5 && !!document.querySelector('.nav-btn[data-tab="tab-mas"]') && !document.querySelector('.nav-btn[data-tab="tab-hist"]');
            const accesos = ["tab-estudios", "tab-hist", "tab-rol"].every((id) => !!document.querySelector('#mas-lista [data-more-go="' + id + '"]') && !!document.querySelector("#" + id + ' [data-more-go="tab-mas"]'));
            let activa = true;
            ["tab-estudios", "tab-hist", "tab-rol"].forEach((id) => { switchTab(id); activa = activa && $(id).classList.contains("active") && document.querySelector('.nav-btn[data-tab="tab-mas"]').classList.contains("active"); });
            switchTab(prevId);
            return cinco && accesos && activa;
          })(), "");
        addTest("106. v77 Inicio minimalista: compactación < 860 px activa conservando nota, ficha y 3 accesos rápidos",
          (() => {
            const regla = [...document.styleSheets].some((sh) => { try { return [...sh.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return regla && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          })(), "");
        addTest("107. v77 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage",
          (() => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          })(), "");
'''
# la prueba 104 es la última: se agregan después de su cierre (antes del bloque que escribe el resultado)
i = s.txt.index('addTest("104. v76')
j = s.txt.index('"");', i) + len('"");')
s.txt = s.txt[:j] + "\n" + TESTS.rstrip("\n") + s.txt[j:]
s.save()

w = Doc("apps/tyo/sw.js")
w.rep('const CACHE_NAME = "tyo-assist-v76";', 'const CACHE_NAME = "tyo-assist-v77";', 1)
w.rep('"../../core/ra-ds-1.0.css",', '"../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js",', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "TyO Assist",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v76"', 'version: "v77"', 1).replace('"104 pruebas"', '"107 pruebas"', 1)
assert nb != blk and 'v77' in nb and '107 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'tyo-assist-v76'") >= 1
e.txt = e.txt.replace("'tyo-assist-v76'", "'tyo-assist-v77'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| tyo | TyO Assist | v76 | 104 |", "| tyo | TyO Assist | v77 | 107 |", 1)
c.rep("TyO (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + `apps/tyo/`,", "TyO (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + 5 pestañas abajo [Estudios, Historial y Rol dentro de «Más»] + Inicio minimalista en teléfono + `apps/tyo/`,", 1)
c.save()
