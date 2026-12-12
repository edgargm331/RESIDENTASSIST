# -*- coding: utf-8 -*-
"""Oftalmo Assist v1.17 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_oftalmo_v1.17.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("oftalmo", "Oftalmo", "1.16", "1.17", 91, '<span class="spec-pill">v1.16</span>', '<span class="spec-pill">v1.17</span>',
    '"Ojo rojo", "91 pruebas"]', '"Ojo rojo", "92 pruebas"]',
    extra=[("[\"Versión 1.16 y contador", "[\"Versión 1.17 y contador", 1), ("APP_META.version === \"1.16\" && APP_META.id === \"oftalmo-assist\"", "APP_META.version === \"1.17\" && APP_META.id === \"oftalmo-assist\"", 1), ("indexOf(\"v1.16\")", "indexOf(\"v1.17\")", 2)])
