# -*- coding: utf-8 -*-
"""ENARM v1.19, USMLE v1.7 y MIR v1.4 · Bloque 2 del Pulido Final (fila 124): hojas modales cómodas en iPhone.

Un solo cambio por app (misma plantilla, derivadas de ENARM): cargan core/ra-sheet-1.0.js (teclado de iOS con
visualViewport, foco visible y deslizar hacia abajo para cerrar), su sw.js lo guarda sin conexión, +1 prueba en el
autodiagnóstico, tarjeta del Hub, cachés en pruebas/e2e_ra.cjs y filas de CLAUDE.md. Sin cambios de contenido
(bancos, perlas ni criterios). Study queda fuera: la trabaja Astra en otra sesión.

Uso:  python herramientas/parches/patch_examenes_hojas.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

# id: (nombre, versión, nueva, pruebas, nombre en CFG)
APPS = {
    "enarm": ("ENARM", "1.18", "1.19", 78, "ENARM_CFG"),
    "usmle": ("USMLE", "1.6", "1.7", 74, "USMLE_CFG"),
    "mir": ("MIR", "1.3", "1.4", 72, "MIR_CFG"),
}

for app, (nombre, old, new, n_old, cfg) in APPS.items():
    n_new = n_old + 1
    d = Doc("apps/%s/index.html" % app)
    d.rep('<script src="../../core/ra-core-1.1.js"></script>', '<script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-core-1.1.js"></script>', 1)
    d.rep('version: "%s", cacheName: "%s-v%s", prefix: "ra_v1_%s_", tests: %d,' % (old, app, old, app, n_old),
          'version: "%s", cacheName: "%s-v%s", prefix: "ra_v1_%s_", tests: %d,' % (new, app, new, app, n_new), 1)
    d.rep('<span id="about-ver">v%s</span>' % old, '<span id="about-ver">v%s</span>' % new, 1)
    d.rep('<div class="app-foot">%s Assist v%s ·' % (nombre, old), '<div class="app-foot">%s Assist v%s ·' % (nombre, new), 1)
    d.rep("Autodiagnóstico (%d pruebas)" % n_old, "Autodiagnóstico (%d pruebas)" % n_new, 1)
    d.rep("Ejecutar pruebas (%d)" % n_old, "Ejecutar pruebas (%d)" % n_new, 1)
    if app != "enarm":
        d.rep('<span class="spec-pill" id="ver-pill">v%s</span>' % old, '<span class="spec-pill" id="ver-pill">v%s</span>' % new, 1)
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    s.rep('      out.push({ name: "Integridad: el avance real no cambió"', '''        await t("%d. v%s Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
          const R = window.RASheet;
          if (!R || R.version !== "1.0.0") return false;
          const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
          return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
        });
      out.push({ name: "Integridad: el avance real no cambió"''' % (n_new, new), 1)
    # la prueba del contador debe ser la última: la nueva toma su número y el contador pasa al siguiente
    ini = s.txt.index('        await t("%d. v%s Hojas modales en iPhone' % (n_new, new))
    fin = s.txt.index('      out.push({ name: "Integridad', ini)
    blk = s.txt[ini:fin]
    s.txt = s.txt[:ini] + s.txt[fin:]
    blk = blk.replace('await t("%d. v%s Hojas' % (n_new, new), 'await t("%d. v%s Hojas' % (n_old, new), 1)
    cont = '        await t("%d. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración"' % n_old
    s.rep(cont, blk + cont.replace('"%d. Sin' % n_old, '"%d. Sin' % n_new), 1)
    if app == "enarm":
        s.rep('return /v1\\.18/.test(pie) && /547 casos/.test(pie)', 'return /v1\\.19/.test(pie) && /547 casos/.test(pie)', 1)
    s.save()

    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-v%s";' % (app, old), 'const CACHE_NAME = "%s-v%s";' % (app, new), 1)
    w.rep('  "../../core/ra-ds-1.0.css",\n', '  "../../core/ra-ds-1.0.css",\n  "../../core/ra-sheet-1.0.js",\n', 1)
    w.txt = re.sub(r"%s Assist v%s\b" % (nombre, re.escape(old)), "%s Assist v%s" % (nombre, new), w.txt)
    w.save()

    h = Doc("index.html")
    i = h.txt.index('appName: "%s Assist",' % nombre)
    j = h.txt.index('\n        {\n          id:', i) if h.txt.find('\n        {\n          id:', i) > 0 else h.txt.index("\n      ];", i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new, 1)
    assert nb != blk and ('v%s' % new) in nb and ('%d pruebas' % n_new) in nb, app
    h.txt = h.txt[:i] + nb + h.txt[j:]
    h.save()

    c = Doc("CLAUDE.md")
    c.rep("| %s | %s Assist | v%s | %d |" % (app, nombre, old, n_old), "| %s | %s Assist | v%s | %d |" % (app, nombre, new, n_new), 1)
    c.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("ok('ENARM v1.18: autodiagnóstico 78/78 + integridad", "ok('ENARM v1.19: autodiagnóstico 79/79 + integridad", 1)
e.rep("enSelf === '79/79'", "enSelf === '80/80'", 1)
e.rep("ok('MIR v1.3: autodiagnóstico 72/72 + integridad', mirSelf === '73/73'", "ok('MIR v1.4: autodiagnóstico 73/73 + integridad', mirSelf === '74/74'", 1)
e.rep("ok('USMLE v1.6: autodiagnóstico 74/74 + integridad', usSelf === '75/75'", "ok('USMLE v1.7: autodiagnóstico 75/75 + integridad', usSelf === '76/76'", 1)
e.txt = e.txt.replace("enarm-v1.18", "enarm-v1.19").replace("ENARM v1.18: caché", "ENARM v1.19: caché").replace("mir-v1.3", "mir-v1.4").replace("usmle-v1.6", "usmle-v1.7")
e.save()
