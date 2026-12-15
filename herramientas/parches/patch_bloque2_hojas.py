# -*- coding: utf-8 -*-
"""Bloque 2 (fila 124) · Hojas modales cómodas en iPhone + portadas compactas, en las 12 apps de plantilla.

Un solo cambio por app (sube su versión menor):
  - carga core/ra-sheet-1.0.js (teclado iOS con visualViewport, foco visible y deslizar hacia abajo para cerrar);
  - el sw.js de la app guarda ese archivo sin conexión y sube su CACHE_NAME;
  - una prueba nueva en el autodiagnóstico (selftest.js) y el contador de pruebas en todos sus textos;
  - la tarjeta de la app en el Hub (versión y contador) y los nombres de caché en pruebas/e2e_ra.cjs.
La portada compacta en teléfono vive en core/ra-ds-1.0.css (no toca el contenido clínico ni las claves).

Uso:  python herramientas/parches/patch_bloque2_hojas.py            (las 12 apps)
      RA_ONLY_APP=geri python herramientas/parches/patch_bloque2_hojas.py   (una sola)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT  # noqa: E402

# id: (nombre en textos, versión actual, pruebas actuales)
APPS = {
    "mg": ("MG", "1.17", 153),
    "mi": ("MI", "1.26", 90),
    "cx": ("Cx", "1.26", 83),
    "gyo": ("GyO", "1.26", 89),
    "pedi": ("Pedi", "1.30", 92),
    "orl": ("ORL", "1.21", 98),
    "oftalmo": ("Oftalmo", "1.20", 95),
    "derma": ("Derma", "1.13", 100),
    "uci": ("UCI", "1.14", 100),
    "psiq": ("Psiq", "1.21", 77),
    "urg": ("Urg", "1.20", 84),
    "geri": ("Geri", "1.23", 82),
}
SOLO = os.environ.get("RA_ONLY_APP")

SCRIPT = '<script src="../../core/ra-sheet-1.0.js"></script>'
ANCLA_SCRIPT = '<script src="../../core/'


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def prueba_arr(new):
    return ''',
          ["v%s Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }]''' % new


def prueba_urg(new, n):
    return '''    check("%d. v%s Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", (function () {
      var R = window.RASheet;
      if (!R || R.version !== "1.0.0") return false;
      var sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
      return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
    })(), "");

''' % (n, new)


def parchar_app(app):
    nombre, old, n_old = APPS[app]
    new = siguiente(old)
    n_new = n_old + 1

    # ---------------- index.html
    d = Doc("apps/%s/index.html" % app)
    t = d.txt
    cuenta = {}

    def sub(patron, repl, clave, minimo=1):
        nonlocal t
        t, k = re.subn(patron, repl, t)
        cuenta[clave] = k
        if k < minimo:
            sys.exit("[%s] «%s»: se esperaban al menos %d y hay %d" % (app, clave, minimo, k))

    sub(r"%s Assist v%s\b" % (re.escape(nombre), re.escape(old)), "%s Assist v%s" % (nombre, new), "nombre+versión", 2)
    sub(r"(>| · )v%s<" % re.escape(old), r"\1v%s<" % new, "pastilla", 0)
    sub(r"\b%s v%s<" % (re.escape(nombre), re.escape(old)), "%s v%s<" % (nombre, new), "chip", 0)
    sub(r'version: "%s", prefix:' % re.escape(old), 'version: "%s", prefix:' % new, "APP_META", 0)
    sub(r"\b%d pruebas\b" % n_old, "%d pruebas" % n_new, "contador «N pruebas»", 0)
    sub(r"\b%d Pruebas\b" % n_old, "%d Pruebas" % n_new, "contador «N Pruebas»", 0)
    sub(r"pruebas \(%d\)" % n_old, "pruebas (%d)" % n_new, "contador «pruebas (N)»", 0)
    if cuenta["contador «N pruebas»"] + cuenta["contador «N Pruebas»"] + cuenta["contador «pruebas (N)»"] < 1:
        sys.exit("[%s] no encontré el contador de pruebas (%d)" % (app, n_old))
    # un solo <script> de la hoja, antes del primer núcleo
    if SCRIPT in t:
        sys.exit("[%s] ya carga ra-sheet" % app)
    if t.count(ANCLA_SCRIPT) < 1:
        sys.exit("[%s] sin ancla de scripts del núcleo" % app)
    i = t.index(ANCLA_SCRIPT)
    ini = t.rfind("\n", 0, i) + 1
    sangria = t[ini:i]
    t = t[:ini] + sangria + SCRIPT + "\n" + t[ini:]
    d.txt = t
    d.save()
    print("   ", app, cuenta)

    # ---------------- selftest.js
    s = Doc("apps/%s/selftest.js" % app)
    if app == "urg":
        s.rep("    var passed = results.filter(", prueba_urg(new, n_new) + "    var passed = results.filter(", 1)
    else:
        m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
        if not m:
            sys.exit("[%s] no encontré el final del arreglo de pruebas" % app)
        s.txt = s.txt[:m.start()] + "}]" + prueba_arr(new) + "\n" + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    s.save()

    # ---------------- sw.js
    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
    w.rep('"../../core/ra-ds-1.0.css"', '"../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js"', 1)
    w.txt, k = re.subn(r"%s Assist v%s\b" % (re.escape(nombre), re.escape(old)), "%s Assist v%s" % (nombre, new), w.txt)
    w.save()

    # ---------------- Hub: tarjeta de la app
    h = Doc("index.html")
    ini = h.txt.index('id: "%s",' % app)
    sig = h.txt.find('\n        {\n          id:', ini)
    bloque = h.txt[ini:sig if sig > 0 else len(h.txt)]
    nb = bloque
    nb = nb.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1)
    nb = re.sub(r'"%d pruebas"' % n_old, '"%d pruebas"' % n_new, nb, count=1)
    if nb == bloque or ('version: "v%s"' % new) not in nb:
        sys.exit("[%s] la tarjeta del Hub no cambió" % app)
    h.txt = h.txt[:ini] + nb + h.txt[ini + len(bloque):]
    h.save()

    # ---------------- e2e: nombres de caché
    e = Doc("pruebas/e2e_ra.cjs")
    viejo = "'%s-assist-v%s'" % (app, old)
    k = e.txt.count(viejo)
    if k < 1:
        sys.exit("[%s] e2e_ra.cjs no menciona %s" % (app, viejo))
    e.txt = e.txt.replace(viejo, "'%s-assist-v%s'" % (app, new))
    e.save()

    # ---------------- CLAUDE.md: fila de la tabla
    c = Doc("CLAUDE.md")
    patron = r"(\| %s \| [^|]+ \| )v%s( \| )%d( \|)" % (app, re.escape(old), n_old)
    c.txt, k = re.subn(patron, r"\1v%s\g<2>%d\3" % (new, n_new), c.txt)
    if k != 1:
        sys.exit("[%s] fila de CLAUDE.md: %d coincidencias" % (app, k))
    c.save()


for app in APPS:
    if SOLO and SOLO != app:
        continue
    print("==", app)
    parchar_app(app)
print("listo")
