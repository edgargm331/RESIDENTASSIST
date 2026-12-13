# -*- coding: utf-8 -*-
"""Pedi Assist v1.30 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 92 pruebas del autodiagnóstico pasan de index.html a apps/pedi/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_pedi_v1.30.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("pedi", "Pedi", "1.29", "1.30", 91, '<span class="pill-pre">PEDI · </span>v1.29</span>', '<span class="pill-pre">PEDI · </span>v1.30</span>',
    '"Crup / Asma", "91 pruebas"]', '"Crup / Asma", "92 pruebas"]',
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("pedi"))
separar("pedi")
