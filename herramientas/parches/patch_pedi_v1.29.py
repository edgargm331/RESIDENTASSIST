# -*- coding: utf-8 -*-
"""Pedi Assist v1.29 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_pedi_v1.29.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("pedi", "Pedi", "1.28", "1.29", 90, '<span class="pill-pre">PEDI · </span>v1.28</span>', '<span class="pill-pre">PEDI · </span>v1.29</span>',
    '"Crup / Asma", "90 pruebas"]', '"Crup / Asma", "91 pruebas"]',
    extra=aplicar("1.29", app_id="pedi", campos_extra=["nv-peso", "nv-talla", "nv-pc", "rn-apg", "rn-prof", "rn-sdg", "rn-tam", "ref-envia", "ref-recibe"], plan_linea=None, con_edadsexo=False,
    rx_titulo="formatRxItem(i, getRxCtx()).title", rx_linea='(function () { const fx = formatRxItem(i, getRxCtx()); return fx.title + " — " + fx.line; })()',
    plan_inbox='        const plan = rxState.items.length ? rxState.items.map((i) => { const fx = formatRxItem(i, getRxCtx()); return fx.title + " — " + fx.line; }).join("; ") : "";'),
    css=CSS_NOTA, test=test_nota('PEDI_MEDS', item='{ key: Object.keys(PEDI_MEDS)[0], dias: 5, nota: "" }'))
