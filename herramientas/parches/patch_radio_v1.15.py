# -*- coding: utf-8 -*-
"""Radio Assist v1.15 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.14): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_radio_v1.15.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("radio", "Radio", "1.14", "1.15", 75, '<span class="pill-pre">RAD · </span>v1.14</span>', '<span class="pill-pre">RAD · </span>v1.15</span>',
    '"Contraste · Premedicación", "75 pruebas"]', '"Contraste · Premedicación", "76 pruebas"]')
