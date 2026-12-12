# -*- coding: utf-8 -*-
"""ORL Assist v1.19 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.18): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_orl_v1.19.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("orl", "ORL", "1.18", "1.19", 95, '<span class="spec-pill">ORL · v1.18</span>', '<span class="spec-pill">ORL · v1.19</span>',
    '"Bell · House-Brackmann", "95 pruebas"]', '"Bell · House-Brackmann", "96 pruebas"]')
