# -*- coding: utf-8 -*-
"""USMLE Assist v1.6 · Autodiagnóstico en archivo aparte (apps/usmle/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runSelfTest sale de index.html a selftest.js (precaché atómico del sw.js), que se carga
solo al pulsar «Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios de contenido.

Uso:  python herramientas/parches/patch_usmle_v1.6.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _separar import examen

examen("usmle", "USMLE Assist", "1.5", "1.6", 73,
       ancla='        await t("73. Sin diálogos nativos',
       num="73", renum=("73. Sin", "74. Sin"),
       pills=[("id=\"ver-pill\">v1.5</span>", "id=\"ver-pill\">v1.6</span>", 1), ("<span id=\"about-ver\">v1.5</span>", "<span id=\"about-ver\">v1.6</span>", 1), ("USMLE Assist v1.5 · Offline", "USMLE Assist v1.6 · Offline", 1)],
       hub_tags=('"Bloques 30 min · SRS", "73 pruebas"]', '"Bloques 30 min · SRS", "74 pruebas"]'),
       e2e_pairs=[("usmle-v1.5", "usmle-v1.6", 2), ("usSelf === '74/74'", "usSelf === '75/75'", 1)])
