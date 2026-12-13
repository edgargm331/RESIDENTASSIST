# -*- coding: utf-8 -*-
"""Geri Assist v1.23 · Autodiagnóstico en archivo aparte (apps/geri/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
el arreglo de pruebas sale de index.html a selftest.js, que se carga solo al pulsar
«Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios clínicos.

Uso:  python herramientas/parches/patch_geri_v1.23.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e
from _separar import TEST_SEP, separar

TEST = '''            raNotaUltimoPx = sU; raNotaUltimoIni = sI; raNotaPrev = sPrev; raNotaOrigenRender();
          }
        ''' + (TEST_SEP % {"new": "1.23"}).replace("@ID@", "geri").replace("        ];\n        let ok = 0; const fails = [];", "      ];")

if want("apps/geri/index.html"):
    d = Doc("apps/geri/index.html")
    bump(d, [
        ("Geri Assist v1.22 · Arquitectura Base44", "Geri Assist v1.23 · Arquitectura Base44", 1),
        ('<span class="pill-pre">GERI · </span>v1.22</span>', '<span class="pill-pre">GERI · </span>v1.23</span>', 1),
        ("Geri Assist v1.22 · Resident Assist (residentassist.app)", "Geri Assist v1.23 · Resident Assist (residentassist.app)", 1),
        ("Autodiagnóstico Clínico Determinístico (81 pruebas)", "Autodiagnóstico Clínico Determinístico (82 pruebas)", 1),
        ("Ejecutar 81 pruebas determinísticas", "Ejecutar 82 pruebas determinísticas", 1),
    ])
    d.rep('''            raNotaUltimoPx = sU; raNotaUltimoIni = sI; raNotaPrev = sPrev; raNotaOrigenRender();
          }
        }]
      ];''', TEST)
    d.save()

hub_and_e2e("geri", "Geri", "1.22", "1.23", '"Beers / STOPP", "81 pruebas"]', '"Beers / STOPP", "82 pruebas"]')
separar("geri")
