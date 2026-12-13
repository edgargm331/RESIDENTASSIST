# -*- coding: utf-8 -*-
"""Recetario v1.34 · Autodiagnóstico en archivo aparte (apps/receta/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runSelfTestsCore (pruebas t()) sale de index.html a selftest.js, que se carga solo al
pulsar «Ejecutar pruebas». selfTestGuard sigue protegiendo los datos del médico igual que antes.
Las pruebas no se reescriben. Sin claves nuevas ni cambios clínicos.

Uso:  python herramientas/parches/patch_receta_v1.34.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump
from _separar import separar

if want("apps/receta/index.html"):
    d = Doc("apps/receta/index.html")
    bump(d, [
        ("/* Recetario v1.33 · Exportación local FHIR R4", "/* Recetario v1.34 · Exportación local FHIR R4", 1),
        ('<h1>Recetario <span class="spec-pill">v1.33</span></h1>', '<h1>Recetario <span class="spec-pill">v1.34</span></h1>', 1),
        ("Autodiagnóstico determinístico (138 pruebas)", "Autodiagnóstico determinístico (139 pruebas)", 1),
    ])
    d.rep('''          return next.items.length === 2 && next.items[1].citaRef === "CITA-99887766" && next.items[1].estado === "programada";
        });
''', '''          return next.items.length === 2 && next.items[1].citaRef === "CITA-99887766" && next.items[1].estado === "programada";
        });
        t("139. v1.34 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST.receta === "function" &&
          ![...document.scripts].some((s) => !s.src && s.textContent.indexOf('t("138. v1.31') >= 0));
''')
    d.save()

if want("apps/receta/sw.js"):
    d = Doc("apps/receta/sw.js")
    d.rep("Recetario v1.33 (residentassist.app", "Recetario v1.34 (residentassist.app")
    d.rep('const CACHE_NAME = "receta-assist-v1.33";', 'const CACHE_NAME = "receta-assist-v1.34";')
    d.save()

if want("index.html"):
    d = Doc("index.html")
    d.rep('''          appName: "Recetario",
          version: "v1.33",''', '''          appName: "Recetario",
          version: "v1.34",''')
    d.rep('"CIE-10 offline", "138 pruebas"]', '"CIE-10 offline", "139 pruebas"]')
    d.save()

if want("pruebas/e2e_ra.cjs"):
    d = Doc("pruebas/e2e_ra.cjs")
    d.rep("'receta-assist-v1.33'", "'receta-assist-v1.34'")
    d.rep("Recetario: caché receta-assist-v1.33 incluye", "Recetario: caché receta-assist-v1.34 incluye")
    d.rep("y 138/138 pruebas (Consultorio Lite/R1/PDE5/dosis canónicas)', recFase4Ui && tplDermaN.n === 7 && tplTyoN.n === 7 && /138\\/138 pruebas aprobadas/",
          "y 139/139 pruebas (Consultorio Lite/R1/PDE5/dosis canónicas)', recFase4Ui && tplDermaN.n === 7 && tplTyoN.n === 7 && /139\\/139 pruebas aprobadas/")
    d.save()

separar("receta", "runSelfTestsCore")
