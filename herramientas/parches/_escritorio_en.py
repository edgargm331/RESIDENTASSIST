# Versión de escritorio para ENARM y USMLE: enlaza core/ra-ds-1.0.css (barra lateral >= 1080 px, igual que Study
# y las apps clínicas), lo precachea con sus fuentes y centra la pantalla enfocada (RA_FLOW) cuando la barra se oculta.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ra_flow import ROOT, rd, wr, rep

DS_CSS = """    @media (min-width: 1080px) {
      body.ra-foco:has(.bottom-nav) { padding-left: 0 !important; }
      body.ra-foco .tab-panel.active { max-width: 860px; margin-left: auto; margin-right: auto; }
      .ra-dock { max-width: 860px; margin-left: auto; margin-right: auto; }
    }
"""


def aplicar(app, cfg, vo, vn, po, pn, nombre, ya_enlazado=False):
    # ya_enlazado: la app ya trae ra-ds-1.0.css y su precaché (MIR v1.0); solo falta centrar la pantalla enfocada.
    P = os.path.join(ROOT, "apps", app, "index.html"); s = rd(P)
    # 1. Hoja compartida de escritorio y ajuste de la pantalla enfocada
    s = rep(s, "    body.ra-foco main { padding-bottom: calc(28px + env(safe-area-inset-bottom)); }\n",
            "    body.ra-foco main { padding-bottom: calc(28px + env(safe-area-inset-bottom)); }\n" + DS_CSS)
    if not ya_enlazado:
        s = rep(s, "</head>", '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n</head>')
    # 2. Versión, caché y contador
    s = rep(s, 'id="ver-pill">v%s</span>' % vo, 'id="ver-pill">v%s</span>' % vn)
    s = rep(s, 'id="about-ver">v%s</span>' % vo, 'id="about-ver">v%s</span>' % vn)
    s = rep(s, "%s Assist v%s · Offline" % (nombre, vo), "%s Assist v%s · Offline" % (nombre, vn))
    s = rep(s, 'version: "%s", cacheName: "%s-v%s"' % (vo, app, vo), 'version: "%s", cacheName: "%s-v%s"' % (vn, app, vn))
    s = rep(s, "tests: %d," % po, "tests: %d," % pn)
    s = rep(s, "Autodiagnóstico (%d pruebas)" % po, "Autodiagnóstico (%d pruebas)" % pn)
    s = rep(s, "Ejecutar pruebas (%d)" % po, "Ejecutar pruebas (%d)" % pn)
    # 3. Prueba nueva antes de la del contador (que sigue siendo la última)
    viejo = 'await t("%d. Sin diálogos nativos' % po
    nueva = ('await t("%d. Escritorio: hoja compartida ra-ds-1.0.css y pantalla enfocada centrada sin barra lateral", () => {\n'
             '          const link = document.querySelector(\'link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]\');\n'
             '          const css = Array.from(document.querySelectorAll("style")).map((x) => x.textContent).join("\\n");\n'
             '          return !!link && /body\\.ra-foco:has\\(\\.bottom-nav\\) \\{ padding-left: 0 !important; \\}/.test(css);\n'
             '        });\n'
             '        await t("%d. Sin diálogos nativos') % (po, pn)
    s = rep(s, viejo, nueva)
    wr(P, s)
    W = os.path.join(ROOT, "apps", app, "sw.js"); w = rd(W)
    w = rep(w, 'const CACHE_NAME = "%s-v%s";' % (app, vo), 'const CACHE_NAME = "%s-v%s";' % (app, vn))
    if not ya_enlazado:
        w = rep(w, '  "../../core/ra-ritmo-1.0.js",\n',
            '  "../../core/ra-ritmo-1.0.js",\n  "../../core/ra-ds-1.0.css",\n  "../../fonts/crimson-pro.woff2",\n  "../../fonts/commissioner.woff2",\n')
    wr(W, w)
    print("ok", app, vn, pn)
