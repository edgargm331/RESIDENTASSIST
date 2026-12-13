# -*- coding: utf-8 -*-
"""Oftalmo Assist v1.20 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 95 pruebas del autodiagnóstico pasan de index.html a apps/oftalmo/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_oftalmo_v1.20.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("oftalmo", "Oftalmo", "1.19", "1.20", 94, '<span class="spec-pill">v1.19</span>', '<span class="spec-pill">v1.20</span>',
    '"Ojo rojo", "94 pruebas"]', '"Ojo rojo", "95 pruebas"]', extra=[("[\"Versión 1.19 y contador", "[\"Versión 1.20 y contador", 1), ("APP_META.version === \"1.19\" && APP_META.id === \"oftalmo-assist\"", "APP_META.version === \"1.20\" && APP_META.id === \"oftalmo-assist\"", 1), ("indexOf(\"v1.19\")", "indexOf(\"v1.20\")", 2)],
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("oftalmo"))
separar("oftalmo")
