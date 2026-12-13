# -*- coding: utf-8 -*-
"""Urg Assist v1.20 · Autodiagnóstico en archivo aparte (apps/urg/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runDeterministicTests (pruebas check()) sale de index.html a selftest.js, que se carga
solo al pulsar «Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios clínicos.

Uso:  python herramientas/parches/patch_urg_v1.20.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e
from _separar import separar

TEST = '''      return sinDx && limpio;
    })(), "");

    check("84. v1.20 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", (function () {
      var enLinea = Array.prototype.some.call(document.scripts, function (s) { return !s.src && s.textContent.indexOf('check("83. v1.19') >= 0; });
      return !!window.RA_SELFTEST && typeof window.RA_SELFTEST.urg === "function" && !enLinea;
    })(), "");

    var passed = results.filter(function (r) { return r.pass; }).length;'''

if want("apps/urg/index.html"):
    d = Doc("apps/urg/index.html")
    bump(d, [
        ("<strong>Urg Assist v1.19 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.20 · Motor determinístico offline</strong>", 1),
        ("<strong>Urg Assist v1.19</strong> · Resident Assist", "<strong>Urg Assist v1.20</strong> · Resident Assist", 1),
        ('<span class="ver-chip">Urg v1.19</span>', '<span class="ver-chip">Urg v1.20</span>', 1),
        ("Autodiagnóstico Clínico Determinístico (83 pruebas)", "Autodiagnóstico Clínico Determinístico (84 pruebas)", 1),
    ])
    d.rep('''      return sinDx && limpio;
    })(), "");

    var passed = results.filter(function (r) { return r.pass; }).length;''', TEST)
    d.save()

hub_and_e2e("urg", "Urg", "1.19", "1.20", '"ACLS · Tox", "83 pruebas"]', '"ACLS · Tox", "84 pruebas"]')
separar("urg", "runDeterministicTests")
