# -*- coding: utf-8 -*-
"""UCI Assist v1.12 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.11): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_uci_v1.12.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("uci", "UCI", "1.11", "1.12", 97, '<span class="spec-pill">UCI · v1.11</span>', '<span class="spec-pill">UCI · v1.12</span>',
    '"Infusiones", "Historia clínica NOM-004", "97 pruebas"]', '"Infusiones", "Historia clínica NOM-004", "98 pruebas"]')
