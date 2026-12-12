# -*- coding: utf-8 -*-
"""Derma Assist v1.11 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.10): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_derma_v1.11.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("derma", "Derma", "1.10", "1.11", 97, '<span class="spec-pill">v1.10</span>', '<span class="spec-pill">v1.11</span>',
    '"FTU · PASI", "Historia clínica NOM-004", "97 pruebas"]', '"FTU · PASI", "Historia clínica NOM-004", "98 pruebas"]')
