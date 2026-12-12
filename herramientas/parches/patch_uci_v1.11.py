# -*- coding: utf-8 -*-
"""UCI Assist v1.11 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_uci_v1.11.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("uci", "UCI", "1.10", "1.11", 96, '<span class="spec-pill">UCI · v1.10</span>', '<span class="spec-pill">UCI · v1.11</span>',
    '"Infusiones", "Historia clínica NOM-004", "96 pruebas"]', '"Infusiones", "Historia clínica NOM-004", "97 pruebas"]')
