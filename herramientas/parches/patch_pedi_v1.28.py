# -*- coding: utf-8 -*-
"""Pedi Assist v1.28 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.27): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_pedi_v1.28.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("pedi", "Pedi", "1.27", "1.28", 89, '<span class="pill-pre">PEDI · </span>v1.27</span>', '<span class="pill-pre">PEDI · </span>v1.28</span>',
    '"Crup / Asma", "89 pruebas"]', '"Crup / Asma", "90 pruebas"]')
