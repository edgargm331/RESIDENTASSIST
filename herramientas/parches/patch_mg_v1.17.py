# -*- coding: utf-8 -*-
"""MG Assist v1.17 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 153 pruebas del autodiagnóstico pasan de index.html a apps/mg/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos.

Uso:  python herramientas/parches/patch_mg_v1.17.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("mg", "MG", "1.16", "1.17", 152, '<span class="spec-pill">MG · v1.16</span>', '<span class="spec-pill">MG · v1.17</span>',
    '"CIE-10 offline", "152 pruebas"]', '"CIE-10 offline", "153 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("mg"))
separar("mg")
