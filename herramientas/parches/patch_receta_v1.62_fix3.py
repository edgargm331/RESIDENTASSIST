# -*- coding: utf-8 -*-
"""Recetario v1.62 · fix3 (misma versión, mismo cambio; re-revisión del arquitecto): si el médico toca otro botón de PDF o
vuelve a tocar «Emitir» mientras se prepara jsPDF, se repite el aviso «Preparando el PDF…» en lugar de no mostrar nada.

Uso:  python herramientas/parches/patch_receta_v1.62_fix3.py   (después de patch_receta_v1.62.py, _fix1.py y _fix2.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep("        if (pdfEsperando) return false;\n",
      "        if (pdfEsperando) { showToast(\"Preparando el PDF…\"); return false; }\n", 1)
d.save()
