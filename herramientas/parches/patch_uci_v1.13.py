# -*- coding: utf-8 -*-
"""UCI Assist v1.13 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_uci_v1.13.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("uci", "UCI", "1.12", "1.13", 98, '<span class="spec-pill">UCI · v1.12</span>', '<span class="spec-pill">UCI · v1.13</span>',
    '"Infusiones", "Historia clínica NOM-004", "98 pruebas"]', '"Infusiones", "Historia clínica NOM-004", "99 pruebas"]',
    extra=aplicar("1.13", ficha_ids=["ren-edad", "ap-edad", "ren-peso", "inf-peso", "sp-peso", "nu-peso", "na-peso", "ren-talla", "vt-talla", "nu-talla", "ren-cr"], campos_extra=["nota-plan"], con_rx=False),
    css=CSS_NOTA, test=test_nota())
