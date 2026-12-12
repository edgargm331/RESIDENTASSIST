# -*- coding: utf-8 -*-
"""Pedi Assist v1.27 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_pedi_v1.27.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("pedi", "Pedi", "1.26", "1.27", 88, '<span class="pill-pre">PEDI · </span>v1.26</span>', '<span class="pill-pre">PEDI · </span>v1.27</span>',
    '"Crup / Asma", "88 pruebas"]', '"Crup / Asma", "89 pruebas"]')
