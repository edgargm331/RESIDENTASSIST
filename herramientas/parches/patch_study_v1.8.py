# -*- coding: utf-8 -*-
"""Resident Study v1.8 · Autodiagnóstico en archivo aparte (apps/study/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runSelfTest sale de index.html a selftest.js (precaché atómico del sw.js), que se carga
solo al pulsar «Ejecutar pruebas». Las pruebas no se reescriben. Sin claves nuevas ni cambios de contenido.

Uso:  python herramientas/parches/patch_study_v1.8.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _separar import examen

examen("study", "Resident Study", "1.7", "1.8", 64,
       ancla='        await t("38. Contador de pruebas',
       num="65", renum=None,
       pills=[("id=\"ver-pill\">v1.7</span>", "id=\"ver-pill\">v1.8</span>", 1), ("<span id=\"about-ver\">v1.7</span>", "<span id=\"about-ver\">v1.8</span>", 1), ("Resident Study v1.7 · Offline", "Resident Study v1.8 · Offline", 1)],
       hub_tags=('"Audio offline · Plan · Ritmo", "64 pruebas"]', '"Audio offline · Plan · Ritmo", "65 pruebas"]'),
       e2e_pairs=[("study-v1.7", "study-v1.8", 2), ("stV10.res === '65/65'", "stV10.res === '66/66'", 1), ("stCache.length === 147", "stCache.length === 148", 1)])
