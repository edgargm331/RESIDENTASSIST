# -*- coding: utf-8 -*-
"""GyO Assist v1.25 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_gyo_v1.25.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("gyo", "GyO", "1.24", "1.25", 87, '<span class="spec-pill">GyO · v1.24</span>', '<span class="spec-pill">GyO · v1.25</span>',
    '"Candado 3T", "87 pruebas"]', '"Candado 3T", "88 pruebas"]',
    extra=aplicar("1.25", app_id="gyo", campos_extra=["nota-obs-res", "np-apgar", "np-conteo", "np-hora", "np-mpf", "np-rn", "np-sang", "nv-fcf", "ref-envia", "ref-recibe"], plan_linea=None, plan_inbox=PLAN_UNA_STD, con_edadsexo=False),
    css=CSS_NOTA, test=test_nota('GYO_DRUGS'))
