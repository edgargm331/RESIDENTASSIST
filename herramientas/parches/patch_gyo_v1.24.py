# -*- coding: utf-8 -*-
"""GyO Assist v1.24 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.23): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_gyo_v1.24.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("gyo", "GyO", "1.23", "1.24", 86, '<span class="spec-pill">GyO · v1.23</span>', '<span class="spec-pill">GyO · v1.24</span>',
    '"Candado 3T", "86 pruebas"]', '"Candado 3T", "87 pruebas"]')
