# -*- coding: utf-8 -*-
"""UCI Assist v1.14 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 100 pruebas del autodiagnóstico pasan de index.html a apps/uci/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_uci_v1.14.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("uci", "UCI", "1.13", "1.14", 99, '<span class="spec-pill">UCI · v1.13</span>', '<span class="spec-pill">UCI · v1.14</span>',
    '"Infusiones", "Historia clínica NOM-004", "99 pruebas"]', '"Infusiones", "Historia clínica NOM-004", "100 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("uci"))
separar("uci")
