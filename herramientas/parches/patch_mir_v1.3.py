# -*- coding: utf-8 -*-
"""MIR Assist v1.3 · Autodiagnóstico en archivo aparte (apps/mir/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runSelfTest sale de index.html a selftest.js (precaché atómico del sw.js), que se carga
solo al pulsar «Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios de contenido.

Uso:  python herramientas/parches/patch_mir_v1.3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _separar import examen

examen("mir", "MIR Assist", "1.2", "1.3", 71,
       ancla='        await t("71. Sin diálogos nativos',
       num="71", renum=("71. Sin", "72. Sin"),
       pills=[("id=\"ver-pill\">v1.2</span>", "id=\"ver-pill\">v1.3</span>", 1), ("<span id=\"about-ver\">v1.2</span>", "<span id=\"about-ver\">v1.3</span>", 1), ("MIR Assist v1.2 · Offline", "MIR Assist v1.3 · Offline", 1)],
       hub_tags=('"Simulacros · SRS", "71 pruebas"]', '"Simulacros · SRS", "72 pruebas"]'),
       e2e_pairs=[("mir-v1.2", "mir-v1.3", 3), ("mirSelf === '72/72'", "mirSelf === '73/73'", 1)])
