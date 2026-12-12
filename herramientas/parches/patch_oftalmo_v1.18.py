# -*- coding: utf-8 -*-
"""Oftalmo Assist v1.18 · La etiqueta de la ficha del Inicio nunca se recorta.

Un solo cambio (corrige v1.17): en < 860 px la línea de la ficha del paciente en el Inicio
(#kpi-px-sub: edad, diagnóstico o folio; en GyO también G-P-C-A y Rh) se muestra completa,
sin el recorte a 2 renglones del Inicio minimalista. Hallazgo de la revisión de Urg/Geri.

Uso:  python herramientas/parches/patch_oftalmo_v1.18.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run_ficha

run_ficha("oftalmo", "Oftalmo", "1.17", "1.18", 92, '<span class="spec-pill">v1.17</span>', '<span class="spec-pill">v1.18</span>',
    '"Ojo rojo", "92 pruebas"]', '"Ojo rojo", "93 pruebas"]',
    extra=[("[\"Versión 1.17 y contador", "[\"Versión 1.18 y contador", 1), ("APP_META.version === \"1.17\" && APP_META.id === \"oftalmo-assist\"", "APP_META.version === \"1.18\" && APP_META.id === \"oftalmo-assist\"", 1), ("indexOf(\"v1.17\")", "indexOf(\"v1.18\")", 2)])
