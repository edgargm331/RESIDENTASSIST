# -*- coding: utf-8 -*-
"""Lote de accesibilidad 1 · fix2 (mismas versiones, revisión del arquitecto):
  · La primera línea de cada sw.js nombra la versión nueva (el lote buscaba «X Assist Assist vN» y no la cambió; el
    CACHE_NAME sí estaba bien). TyO decía «(v64)» desde hace muchas versiones.
  · Psiq: el encabezado visible «4. Suite de 79 Pruebas Determinísticas» dice 84, como su botón (venía desactualizado).

Uso:  python herramientas/parches/patch_accesibilidad_lote1_fix2.py   (después de patch_accesibilidad_lote1.py y _fix1.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

SW = {"mg": ("MG", "1.22", "1.23"), "gyo": ("GyO", "1.31", "1.32"), "mi": ("MI", "1.31", "1.32"), "pedi": ("Pedi", "1.35", "1.36"),
      "cx": ("Cx", "1.31", "1.32"), "orl": ("ORL", "1.26", "1.27"), "oftalmo": ("Oftalmo", "1.25", "1.26"), "radio": ("Radio", "1.21", "1.22"),
      "derma": ("Derma", "1.18", "1.19"), "uci": ("UCI", "1.19", "1.20"), "psiq": ("Psiq", "1.27", "1.28"), "geri": ("Geri", "1.28", "1.29"),
      "urg": ("Urg", "1.26", "1.27"), "anest": ("Anest", "1.29", "1.30")}
docs = []
for app, (nombre, old, new) in SW.items():
    w = Doc("apps/%s/sw.js" % app)
    w.rep("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new), 1)
    docs.append(w)
t = Doc("apps/tyo/sw.js")
t.rep("para TyO Assist (v64)", "para TyO Assist (v82)", 1)
docs.append(t)
p = Doc("apps/psiq/index.html")
p.rep("<h4>4. Suite de 79 Pruebas Determinísticas</h4>", "<h4>4. Suite de 84 Pruebas Determinísticas</h4>", 1)
docs.append(p)
for d in docs:
    d.save()
