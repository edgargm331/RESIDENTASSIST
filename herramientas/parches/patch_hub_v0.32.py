# -*- coding: utf-8 -*-
"""Hub v0.32 · Bloque 2 (fila 124): hojas modales cómodas en iPhone (core/ra-sheet-1.0.js) y portadas compactas.

Un solo cambio: el Hub carga RASheet 1.0, su sw.js lo guarda sin conexión y sube a v0.32. Sin claves nuevas.
Uso:  python herramientas/parches/patch_hub_v0.32.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("index.html")
d.rep('<span class="ver-pill">v0.31</span>', '<span class="ver-pill">v0.32</span>', 1)
d.rep('font-size:13px;color:var(--gold-text)">v0.31</span>', 'font-size:13px;color:var(--gold-text)">v0.32</span>', 1)
d.rep('  <script src="./core/ra-plans-1.0.js"></script>', '  <script src="./core/ra-sheet-1.0.js"></script>\n  <script src="./core/ra-plans-1.0.js"></script>', 1)
d.save()

w = Doc("sw.js")
w.rep('const CACHE_NAME = "resident-assist-hub-v0.31";', 'const CACHE_NAME = "resident-assist-hub-v0.32";', 1)
w.rep('"./core/ra-ds-1.0.css",', '"./core/ra-ds-1.0.css", "./core/ra-sheet-1.0.js",', 1)
w.save()

e = Doc("pruebas/e2e_ra.cjs")
e.txt = e.txt.replace("resident-assist-hub-v0.31", "resident-assist-hub-v0.32").replace("Hub v0.31", "Hub v0.32").replace("v0\\.31", "v0\\.32")
e.save()

h = Doc("pruebas/e2e_hub_v029.cjs")
h.txt = h.txt.replace("Hub v0.31", "Hub v0.32").replace("'v0.31'", "'v0.32'")
ancla = "    ok('Inicio cabe en ~1 pantalla"
h.rep(ancla, "    ok('Hub v0.32 carga RASheet 1.0 (teclado iOS y deslizar para cerrar) y sincroniza --ra-vvh', await p.evaluate(() => !!window.RASheet && window.RASheet.version === '1.0.0' && document.documentElement.style.getPropertyValue('--ra-vvh') !== ''));\n" + ancla, 1)
h.save()

i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
i.txt = i.txt.replace("Hub v0.31", "Hub v0.32").replace("/ v0.31 sin", "/ v0.32 sin")
i.save()

r = Doc("README.md")
r.txt = r.txt.replace("— v0.31", "— v0.32", 1).replace("Hub v0.31 («Guardia primero»", "Hub v0.32 («Guardia primero»", 1)
r.save()

c = Doc("CLAUDE.md")
c.rep("- **Hub v0.31 (raíz `main`):**", "- **Hub v0.32 (raíz `main`):**", 1)
c.save()
