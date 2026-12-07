# TyO Assist v69 -> v70: boton grande «Clasificación de fracturas · 24 escalas» en Inicio.
# Uso: python patch_tyo_v70.py <ruta index.html|sw.js> [...]  (acepta varias rutas)
import sys, os, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol

BTN = '''        <!-- v70: acceso directo grande al atlas de clasificación de fracturas -->
        <div class="no-print" style="margin:0 0 12px" data-mod="calc-clasif">
          <button type="button" class="btn btn-primary btn-xl btn-block" id="btn-home-clasif" aria-label="Abrir clasificación de fracturas, 24 escalas"><svg class="ic"><use href="#i-bone"/></svg> Clasificación de fracturas · 24 escalas</button>
        </div>

'''
HANDLER = '''        // v70: botón grande de Inicio -> atlas de Clasificación de fracturas (igual que el atajo)
        if ($("btn-home-clasif")) {
          $("btn-home-clasif").addEventListener("click", () => {
            switchCalcPanel("clasif");
            switchTab("tab-calc");
            clfRender();
            quickGoTo($("calc-clasif"));
          });
        }

'''
TEST = '''        // 88. v70: botón grande de Inicio abre el atlas de Clasificación de fracturas
        let ok88 = false, det88 = "";
        try {
          const b88 = $("btn-home-clasif");
          if (b88 && b88.closest("#tab-calc") && b88.tagName === "BUTTON" && b88.getAttribute("aria-label")) {
            switchCalcPanel("renal");
            b88.click();
            const panel88 = $("calc-clasif");
            const vis88 = !!panel88 && panel88.classList.contains("active") && $("tab-calc").classList.contains("active");
            ok88 = vis88;
            det88 = "botón en Inicio · atlas visible " + vis88;
          } else {
            det88 = "Falta el botón #btn-home-clasif en Inicio";
          }
        } catch (e) { det88 = "Error: " + e.message; }
        addTest("88. v70: botón grande de Inicio abre la Clasificación de fracturas", ok88, det88);

'''

def patch_html(s):
    s = rep(s, "TyO Assist v69 · Tema", "TyO Assist v70 · Tema")
    s = rep(s, 'id="foot-version">v69 Intuitiva', 'id="foot-version">v70 Intuitiva')
    s = rep(s, '<span class="ver-chip">v69</span>', '<span class="ver-chip">v70</span>')
    s = rep(s, "CONFIGURACIÓN CENTRAL (v69 ·", "CONFIGURACIÓN CENTRAL (v70 ·")
    s = rep(s, 'versionLabel: "v69 Intuitiva"', 'versionLabel: "v70 Intuitiva"')
    s = rep(s, "Autodiagnóstico determinístico (87 pruebas)", "Autodiagnóstico determinístico (88 pruebas)")
    s = rep(s, "Ejecutar pruebas (87)", "Ejecutar pruebas (88)")
    a = eol(s, "        <!-- Tarjetas resumen -->\n")
    s = rep(s, a, eol(s, BTN) + a)
    a = eol(s, '        // 3. Botón "Traer Edad/Peso/TFG de Función Renal" dentro de Recetas\n')
    s = rep(s, a, eol(s, HANDLER) + a)
    a = eol(s, "        const passed = tests.filter((t) => t.ok).length;\n")
    s = rep(s, a, eol(s, TEST) + a)
    return s

def patch_sw(s):
    return rep(s, 'const CACHE_NAME = "tyo-assist-v69";', 'const CACHE_NAME = "tyo-assist-v70";')

for p in sys.argv[1:]:
    s = rd(p)
    s = patch_sw(s) if p.replace("\\", "/").endswith("sw.js") else patch_html(s)
    wr(p, s)
    print("ok", p)
