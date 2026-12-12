# -*- coding: utf-8 -*-
"""ORL Assist v1.18 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_orl_v1.18.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("orl", "ORL", "1.17", "1.18", 94, '<span class="spec-pill">ORL · v1.17</span>', '<span class="spec-pill">ORL · v1.18</span>',
    '"Bell · House-Brackmann", "94 pruebas"]', '"Bell · House-Brackmann", "95 pruebas"]')
