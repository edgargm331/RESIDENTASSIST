# -*- coding: utf-8 -*-
"""Oftalmo Assist v1.19 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_oftalmo_v1.19.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, PLAN_UNA_STD, test_nota, aplicar  # noqa: F401

run("oftalmo", "Oftalmo", "1.18", "1.19", 93, '<span class="spec-pill">v1.18</span>', '<span class="spec-pill">v1.19</span>',
    '"Ojo rojo", "93 pruebas"]', '"Ojo rojo", "94 pruebas"]',
    extra=aplicar("1.19", app_id="oftalmo", rx_titulo='(OFT_DRUGS[i.key] ? OFT_DRUGS[i.key].gen : "")', rx_linea='(OFT_DRUGS[i.key] ? OFT_DRUGS[i.key].gen + " — " + OFT_DRUGS[i.key].pres + ": " + OFT_DRUGS[i.key].dosis : "")',
    plan_linea='"PLAN / INDICACIONES: " + (rxState.items.length ? rxState.items.map((i) => OFT_DRUGS[i.key] ? OFT_DRUGS[i.key].gen + " — " + OFT_DRUGS[i.key].dosis : "").filter(Boolean).join(" | ") : "[NO REFERIDO]"),',
    plan_inbox='        const plan = rxState.items.length && typeof OFT_DRUGS === "object" ? rxState.items.map((i) => { const d = OFT_DRUGS[i.key]; return d ? (d.gen + " — " + d.pres + ": " + d.dosis) : ""; }).filter(Boolean).join("; ") : "";', extra_reps=[("[\"Versión 1.18 y contador", "[\"Versión 1.19 y contador", 1), ("APP_META.version === \"1.18\" && APP_META.id === \"oftalmo-assist\"", "APP_META.version === \"1.19\" && APP_META.id === \"oftalmo-assist\"", 1), ("indexOf(\"v1.18\")", "indexOf(\"v1.19\")", 2)]),
    css=CSS_NOTA, test=test_nota('OFT_DRUGS'))
