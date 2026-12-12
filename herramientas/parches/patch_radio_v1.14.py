# -*- coding: utf-8 -*-
"""Radio Assist v1.14 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_radio_v1.14.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("radio", "Radio", "1.13", "1.14", 74, '<span class="pill-pre">RAD · </span>v1.13</span>', '<span class="pill-pre">RAD · </span>v1.14</span>',
    '"Contraste · Premedicación", "74 pruebas"]', '"Contraste · Premedicación", "75 pruebas"]',
    hero_id="hero-banner-rads")
