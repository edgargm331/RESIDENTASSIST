# -*- coding: utf-8 -*-
"""Psiq Assist v1.21 · Autodiagnóstico en archivo aparte (apps/psiq/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
el arreglo de pruebas sale de index.html a selftest.js, que se carga solo al pulsar
«Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios clínicos.

Uso:  python herramientas/parches/patch_psiq_v1.21.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e
from _separar import TEST_SEP, separar

TEST = '''            raNotaEnPruebas = true;
          }
        ''' + (TEST_SEP % {"new": "1.21"}).replace("@ID@", "psiq").replace("        ];\n        let ok = 0; const fails = [];", "      ];")

if want("apps/psiq/index.html"):
    d = Doc("apps/psiq/index.html")
    bump(d, [
        ("Psiq Assist v1.20 · Extensiones mínimas", "Psiq Assist v1.21 · Extensiones mínimas", 1),
        ('<span class="pill-pre">PSIQ · </span>v1.20</span>', '<span class="pill-pre">PSIQ · </span>v1.21</span>', 1),
        ("Psiq Assist v1.20 · Resident Assist Ecosystem", "Psiq Assist v1.21 · Resident Assist Ecosystem", 1),
        ("Suite de 76 Pruebas Determinísticas", "Suite de 77 Pruebas Determinísticas", 1),
        ("Ejecutar 76 pruebas determinísticas", "Ejecutar 77 pruebas determinísticas", 1),
    ])
    d.rep('''            raNotaEnPruebas = true;
          }
        }]
      ];''', TEST)
    d.save()

hub_and_e2e("psiq", "Psiq", "1.20", "1.21", '"CIWA-Ar · COWS", "76 pruebas"]', '"CIWA-Ar · COWS", "77 pruebas"]')
separar("psiq")
