# -*- coding: utf-8 -*-
"""ENARM Assist v1.16 · Autodiagnóstico en archivo aparte (apps/enarm/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runSelfTest sale de index.html a selftest.js (precaché atómico del sw.js), que se carga
solo al pulsar «Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios de contenido.

Uso:  python herramientas/parches/patch_enarm_v1.16.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _separar import examen

examen("enarm", "ENARM Assist", "1.15", "1.16", 75,
       ancla='        await t("75. Sin diálogos nativos',
       num="75", renum=("75. Sin", "76. Sin"),
       pills=[("<span id=\"about-ver\">v1.15</span>", "<span id=\"about-ver\">v1.16</span>", 1), ("ENARM Assist v1.15 · Offline", "ENARM Assist v1.16 · Offline", 1)],
       hub_tags=('"Plan · Simulacros · SRS", "75 pruebas"]', '"Plan · Simulacros · SRS", "76 pruebas"]'),
       e2e_pairs=[("enarm-v1.15", "enarm-v1.16", 2), ("enSelf === '76/76'", "enSelf === '77/77'", 1)])
