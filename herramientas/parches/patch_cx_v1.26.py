# -*- coding: utf-8 -*-
"""Cx Assist v1.26 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 83 pruebas del autodiagnóstico pasan de index.html a apps/cx/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_cx_v1.26.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("cx", "Cx", "1.25", "1.26", 82, '<span class="spec-pill">CX · v1.25</span>', '<span class="spec-pill">CX · v1.26</span>',
    'Postqx 8.8", "Historia clínica NOM-004", "82 pruebas"]', 'Postqx 8.8", "Historia clínica NOM-004", "83 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("cx"))
separar("cx")
