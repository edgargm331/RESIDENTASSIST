# -*- coding: utf-8 -*-
"""ORL Assist v1.20 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_orl_v1.20.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("orl", "ORL", "1.19", "1.20", 96, '<span class="spec-pill">ORL · v1.19</span>', '<span class="spec-pill">ORL · v1.20</span>',
    '"Bell · House-Brackmann", "96 pruebas"]', '"Bell · House-Brackmann", "97 pruebas"]',
    extra=aplicar("1.20", app_id="orl", plan_inbox=PLAN_UNA_STD),
    css=CSS_NOTA, test=test_nota('ORL_DRUGS'))
