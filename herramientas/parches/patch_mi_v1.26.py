# -*- coding: utf-8 -*-
"""MI Assist v1.26 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 90 pruebas del autodiagnóstico pasan de index.html a apps/mi/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_mi_v1.26.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("mi", "MI", "1.25", "1.26", 89, '<span class="spec-pill">MI · v1.25</span>', '<span class="spec-pill">MI · v1.26</span>',
    '"CAD / Insulina", "Historia clínica NOM-004", "89 pruebas"]', '"CAD / Insulina", "Historia clínica NOM-004", "90 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("mi"))
separar("mi")
