# -*- coding: utf-8 -*-
"""Recetario v1.40 · Bloque 5 del Pulido Final (fila 124): Expediente a pantalla completa.

Un solo cambio: el expediente del paciente deja la hoja chica y ocupa toda la pantalla en el teléfono (y una ventana
amplia de hasta 1,040 px en computadora): encabezado fijo con el nombre y «Cerrar», la línea de tiempo completa sin el
tope de 46 % de alto, y el botón principal dice «Nueva consulta» (abre la misma nota SOAP NOM-004). Solo estilos y un
texto; sin cambios de datos, claves ni contenido clínico.
+1 prueba (147), tarjeta del Hub, caché receta-assist-v1.40, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.40.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.39</span></h1>', '<h1>Recetario <span class="spec-pill">v1.40</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (146 pruebas)", "Autodiagnóstico determinístico (147 pruebas)", 1)
d.rep('''id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nota SOAP</button>''',
      '''id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nueva consulta</button>''', 1)

d.rep('''    .exp-tl { display: flex; flex-direction: column; gap: 9px; max-height: 46vh; overflow-y: auto; padding-right: 2px; }''',
      '''    .exp-tl { display: flex; flex-direction: column; gap: 9px; max-height: 46vh; overflow-y: auto; padding-right: 2px; }
    /* v1.40 · Bloque 5: Expediente a pantalla completa (vista amplia para leer en consulta) */
    #modal-expediente.modal-backdrop { padding: 0; align-items: stretch; }
    #modal-expediente .modal {
      max-width: none; width: 100%; height: 100dvh; max-height: none; border-radius: 0; border: 0;
      padding: 0 16px calc(16px + env(safe-area-inset-bottom));
    }
    #modal-expediente .modal-head {
      position: sticky; top: 0; z-index: 3; background: var(--modal-bg); margin: 0 -16px;
      padding: calc(12px + env(safe-area-inset-top)) 16px 10px; border-bottom: 1px solid var(--line);
    }
    #modal-expediente .exp-tl { max-height: none; overflow: visible; }
    @media (min-width: 960px) {
      #modal-expediente.modal-backdrop { padding: 24px; align-items: center; }
      #modal-expediente .modal { max-width: 1040px; height: calc(100dvh - 48px); border-radius: 22px; border: 1px solid var(--line-2); padding: 0 26px 24px; }
      #modal-expediente .modal-head { margin: 0 -26px; padding: 18px 26px 12px; }
    }''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", '''        t("147. v1.40 Expediente a pantalla completa: hoja de 100 % de alto, encabezado fijo y línea de tiempo sin tope; botón «Nueva consulta»", () => {
          const reglas = [];
          [...document.styleSheets].forEach((sh) => { try { [...sh.cssRules].forEach((r) => reglas.push(r.cssText)); } catch (_) {} });
          const css = reglas.join("\\n");
          return /#modal-expediente \\.modal \\{[^}]*height: 100dvh/.test(css) && /#modal-expediente \\.modal-head \\{[^}]*position: sticky/.test(css) &&
            /#modal-expediente \\.exp-tl \\{[^}]*max-height: none/.test(css) && /Nueva consulta/.test(($("btn-exp-nota") || {}).textContent || "");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.39", "Recetario v1.40", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.39";', 'const CACHE_NAME = "receta-assist-v1.40";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.39"', 'version: "v1.40"', 1).replace('"146 pruebas"', '"147 pruebas"', 1)
assert nb != blk and 'v1.40' in nb and '147 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.39'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.39'", "'receta-assist-v1.40'")
e.rep("Recetario v1.39: 65 plantillas", "Recetario v1.40: 65 plantillas", 1)
e.rep("y 146/146 pruebas (Consultorio Lite", "y 147/147 pruebas (Consultorio Lite", 1)
e.rep("/146\\/146 pruebas aprobadas/", "/147\\/147 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.39 | 146 |", "| receta | Recetario | v1.40 | 147 |", 1)
c.rep("en computadora se descarga] +", "en computadora se descarga] + Expediente a pantalla completa [encabezado fijo, línea de tiempo sin tope, «Nueva consulta»] +", 1)
c.save()
