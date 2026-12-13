# -*- coding: utf-8 -*-
"""Cx Assist v1.25 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_cx_v1.25.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("cx", "Cx", "1.24", "1.25", 81, '<span class="spec-pill">CX · v1.24</span>', '<span class="spec-pill">CX · v1.25</span>',
    'Postqx 8.8", "Historia clínica NOM-004", "81 pruebas"]', 'Postqx 8.8", "Historia clínica NOM-004", "82 pruebas"]',
    extra=aplicar("1.25", app_id="cx", checks=".pre-chk", campos_extra=["evo-dpo", "evo-dren", "nv-diu", "pre-fecha", "pre-plan", "pre-riesgo", "pre-tipo", "post-conteo", "post-dren", "post-eq", "post-incid", "post-pato", "post-plan", "post-real", "post-sang", "ref-envia", "ref-recibe"], plan_linea=None, plan_inbox=PLAN_UNA_STD),
    css=CSS_NOTA, test=test_nota('CX_DRUGS'))
