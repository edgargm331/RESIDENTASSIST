# -*- coding: utf-8 -*-
"""GyO Assist v1.26 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 89 pruebas del autodiagnóstico pasan de index.html a apps/gyo/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_gyo_v1.26.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("gyo", "GyO", "1.25", "1.26", 88, '<span class="spec-pill">GyO · v1.25</span>', '<span class="spec-pill">GyO · v1.26</span>',
    '"Candado 3T", "88 pruebas"]', '"Candado 3T", "89 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("gyo"))
separar("gyo")
