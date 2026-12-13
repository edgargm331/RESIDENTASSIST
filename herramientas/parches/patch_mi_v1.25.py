# -*- coding: utf-8 -*-
"""MI Assist v1.25 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_mi_v1.25.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("mi", "MI", "1.24", "1.25", 88, '<span class="spec-pill">MI · v1.24</span>', '<span class="spec-pill">MI · v1.25</span>',
    '"CAD / Insulina", "Historia clínica NOM-004", "88 pruebas"]', '"CAD / Insulina", "Historia clínica NOM-004", "89 pruebas"]',
    extra=aplicar("1.25", app_id="mi", campos_extra=["nv-uresis", "nv-bal", "np-tipo", "np-inc", "ref-envia", "ref-recibe"], plan_linea=None, plan_inbox=PLAN_UNA_STD, con_edadsexo=False),
    css=CSS_NOTA, test=test_nota('MI_DRUGS'))
