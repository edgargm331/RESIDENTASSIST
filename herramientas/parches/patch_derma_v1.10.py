# -*- coding: utf-8 -*-
"""Derma Assist v1.10 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner de nota y
accesos rápidos (sin texto de relleno) y el subtítulo de cada escala queda en una línea.
Sin ids, claves ni contenido clínico borrados. Computadora sin cambios.

Uso:  python herramientas/parches/patch_derma_v1.10.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run

run("derma", "Derma", "1.9", "1.10", 96, '<span class="spec-pill">v1.9</span>', '<span class="spec-pill">v1.10</span>',
    '"FTU · PASI", "Historia clínica NOM-004", "96 pruebas"]', '"FTU · PASI", "Historia clínica NOM-004", "97 pruebas"]')
