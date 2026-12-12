# -*- coding: utf-8 -*-
"""MG Assist v1.15 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.14): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_mg_v1.15.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("mg", "MG", "1.14", "1.15", 150, '<span class="spec-pill">MG · v1.14</span>', '<span class="spec-pill">MG · v1.15</span>',
    '"CIE-10 offline", "150 pruebas"]', '"CIE-10 offline", "151 pruebas"]')
