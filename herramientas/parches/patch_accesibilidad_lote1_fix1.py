# -*- coding: utf-8 -*-
"""Lote de accesibilidad 1 · fix1 (misma versión Anest v1.30, mismo cambio): la prueba 99 recorre todas las calculadoras y
encontró 2 etiquetas de TIVA que ya tenían id propio (su texto cambia con la dirección del cálculo) y por eso no entraron
al patrón de patch_accesibilidad_lote1.py: «Peso de cálculo (kg)» → ct-peso y «Dosis objetivo» → ct-val. Con estas, 93.

Uso:  python herramientas/parches/patch_accesibilidad_lote1_fix1.py   (después de patch_accesibilidad_lote1.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/anest/index.html")
d.rep('<label id="ct-peso-lbl">Peso de cálculo (kg)</label><input id="ct-peso"', '<label id="ct-peso-lbl" for="ct-peso">Peso de cálculo (kg)</label><input id="ct-peso"', 1)
d.rep('<label id="ct-val-lbl">Dosis objetivo (mcg/kg/min)</label><input id="ct-val"', '<label id="ct-val-lbl" for="ct-val">Dosis objetivo (mcg/kg/min)</label><input id="ct-val"', 1)
c = Doc("CLAUDE.md")
c.rep("ficha, ajustes y calculadoras con sus 91 etiquetas enlazadas para lector de pantalla", "ficha, ajustes y calculadoras con sus 93 etiquetas enlazadas para lector de pantalla", 1)
d.save()
c.save()
