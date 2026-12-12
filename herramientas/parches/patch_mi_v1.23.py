# -*- coding: utf-8 -*-
"""MI Assist v1.23 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_mi_v1.23.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("mi", "MI", "1.22", "1.23", 86, '<span class="spec-pill">MI · v1.22</span>', '<span class="spec-pill">MI · v1.23</span>',
    '"CAD / Insulina", "Historia clínica NOM-004", "86 pruebas"]', '"CAD / Insulina", "Historia clínica NOM-004", "87 pruebas"]')
