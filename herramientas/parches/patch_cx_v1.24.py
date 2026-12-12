# -*- coding: utf-8 -*-
"""Cx Assist v1.24 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.23): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_cx_v1.24.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("cx", "Cx", "1.23", "1.24", 80, '<span class="spec-pill">CX · v1.23</span>', '<span class="spec-pill">CX · v1.24</span>',
    'Postqx 8.8", "Historia clínica NOM-004", "80 pruebas"]', 'Postqx 8.8", "Historia clínica NOM-004", "81 pruebas"]')
