# -*- coding: utf-8 -*-
"""Radio Assist v1.16 · Autodiagnóstico en archivo aparte (app más ligera al abrir).

Un solo cambio: las 77 pruebas del autodiagnóstico pasan de index.html a apps/radio/selftest.js, que se
carga solo al pulsar «Ejecutar pruebas» (y queda guardado sin conexión por el sw.js). Las pruebas no
cambian; index.html conserva un puente con las variables internas que usan. Sin cambios clínicos,
de diseño ni de datos. Ver herramientas/parches/_separar.py.

Uso:  python herramientas/parches/patch_radio_v1.16.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _separar import separar, test_sep

run("radio", "Radio", "1.15", "1.16", 76, '<span class="pill-pre">RAD · </span>v1.15</span>', '<span class="pill-pre">RAD · </span>v1.16</span>',
    '"Contraste · Premedicación", "76 pruebas"]', '"Contraste · Premedicación", "77 pruebas"]', hero_id="hero-banner-rads",
    css="    /* v%(new)s · autodiagnóstico en ./selftest.js (se carga al pulsar «Ejecutar pruebas») */\n", test=test_sep("radio"))
separar("radio")
