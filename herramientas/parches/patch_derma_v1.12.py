# -*- coding: utf-8 -*-
"""Derma Assist v1.12 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_derma_v1.12.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("derma", "Derma", "1.11", "1.12", 98, '<span class="spec-pill">v1.11</span>', '<span class="spec-pill">v1.12</span>',
    '"FTU · PASI", "Historia clínica NOM-004", "98 pruebas"]', '"FTU · PASI", "Historia clínica NOM-004", "99 pruebas"]',
    extra=aplicar("1.12", app_id="derma", plan_inbox=PLAN_UNA_STD),
    css=CSS_NOTA, test=test_nota('DERMA_DRUGS'))
