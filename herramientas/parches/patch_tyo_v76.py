# -*- coding: utf-8 -*-
"""TyO Assist v76 · Autodiagnóstico en archivo aparte (apps/tyo/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runStep7SelfTest (pruebas addTest()) sale de index.html a selftest.js, que se carga
solo al pulsar «Ejecutar pruebas». Las pruebas no se reescriben. Claves tyo_* intactas, sin cambios clínicos.

Uso:  python herramientas/parches/patch_tyo_v76.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump
from _separar import separar

if want("apps/tyo/index.html"):
    d = Doc("apps/tyo/index.html")
    bump(d, [
        ('<span id="foot-version">v75 Intuitiva</span>', '<span id="foot-version">v76 Intuitiva</span>', 1),
        ('<span class="ver-chip">v75</span>', '<span class="ver-chip">v76</span>', 1),
        ("Autodiagnóstico determinístico (103 pruebas)", "Autodiagnóstico determinístico (104 pruebas)", 1),
        ("Ejecutar pruebas (103)</button>", "Ejecutar pruebas (104)</button>", 1),
        ('      version: "75",\n      versionLabel: "v75 Intuitiva",', '      version: "76",\n      versionLabel: "v76 Intuitiva",', 1),
    ])
    d.rep('''
        const passed = tests.filter((t) => t.ok).length;
        const allOk = passed === tests.length;''', '''        addTest("104. v76 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html",
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST.tyo === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('addTest("103. v75 Study Link') >= 0), "");

        const passed = tests.filter((t) => t.ok).length;
        const allOk = passed === tests.length;''')
    d.save()

if want("apps/tyo/sw.js"):
    d = Doc("apps/tyo/sw.js")
    d.rep('const CACHE_NAME = "tyo-assist-v75";', 'const CACHE_NAME = "tyo-assist-v76";')
    d.save()

if want("index.html"):
    d = Doc("index.html")
    d.rep('''          appName: "TyO Assist",
          version: "v75",''', '''          appName: "TyO Assist",
          version: "v76",''')
    d.rep('"Compartimental", "103 pruebas"]', '"Compartimental", "104 pruebas"]')
    d.save()

if want("pruebas/e2e_ra.cjs"):
    d = Doc("pruebas/e2e_ra.cjs")
    d.rep("tyo-assist-v75", "tyo-assist-v76", 3)
    d.save()

separar("tyo", "runStep7SelfTest")
