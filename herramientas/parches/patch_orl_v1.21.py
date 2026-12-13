# -*- coding: utf-8 -*-
"""ORL Assist v1.21 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 98 pruebas del autodiagnóstico pasan de index.html a apps/orl/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_orl_v1.21.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("orl", "ORL", "1.20", "1.21", 97, '<span class="spec-pill">ORL · v1.20</span>', '<span class="spec-pill">ORL · v1.21</span>',
    '"Bell · House-Brackmann", "97 pruebas"]', '"Bell · House-Brackmann", "98 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("orl"))
separar("orl")
