# -*- coding: utf-8 -*-
"""Hub v0.30 · Fila 123, pasos 1 y 2 en las páginas públicas (Hub, Inicio, Acceso y Mini-diagnóstico).

Un solo cambio: las páginas públicas dejan de decir «1,708 reactivos ENARM aprobados» (el médico solo revisó
el banco base: 280 reactivos + 66 perlas, fila 113) y dejan de ofrecer el Pase Temporada $899 hasta la
opinión del abogado. Sin cambios de datos, dosis, claves ni ids.

Se aplica encima de los cambios de fila 123 que ya estaban en el árbol de trabajo (tarjeta ENARM del Hub,
hero/pilar de Inicio, botón Temporada oculto, Acceso sin interval=season); este parche completa lo que faltaba.
Uso:  python herramientas/parches/patch_hub_v0.30.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want

if want("index.html"):
    d = Doc("index.html")
    d.rep('<span class="ver-pill">v0.29</span></h1>', '<span class="ver-pill">v0.30</span></h1>', 1)
    d.rep('color:var(--gold-text)">v0.29</span></div>', 'color:var(--gold-text)">v0.30</span></div>', 1)
    d.save()

if want("sw.js"):
    d = Doc("sw.js")
    d.rep('const CACHE_NAME = "resident-assist-hub-v0.29";', 'const CACHE_NAME = "resident-assist-hub-v0.30";', 1)
    d.save()

if want("inicio/index.html"):
    d = Doc("inicio/index.html")
    d.rep('<span class="ver-pill">v0.28</span>', '<span class="ver-pill">v0.29</span>', 1)
    d.rep("Resident Assist · v0.28 · Hecho en México", "Resident Assist · v0.29 · Hecho en México", 1)
    d.rep('<div class="proof-item"><b>1,708</b><span>Reactivos ENARM aprobados</span></div>',
          '<div class="proof-item"><b>280</b><span>Reactivos ENARM aprobados (banco base)</span></div>', 1)
    d.rep('<span class="mini-tag">1,708 reactivos aprobados</span><span class="mini-tag">1,146 perlas SM-2</span>',
          '<span class="mini-tag">280 reactivos aprobados</span><span class="mini-tag">Vol. 1–5 en revisión</span>', 1)
    d.save()

if want("diagnostico/index.html"):
    d = Doc("diagnostico/index.html")
    d.rep("Resident Assist · Banco aprobado ENARM (1,708 reactivos en ENARM Assist) · Sin envío de red externo",
          "Resident Assist · Banco base aprobado ENARM (280 reactivos en ENARM Assist) · Sin envío de red externo", 1)
    d.rep('<a href="../acceso/?modo=registro&amp;plan=enarm&amp;interval=season">Pase Temporada ($899)</a>',
          '<a href="../acceso/?modo=registro">Crear cuenta gratis</a>', 1)
    d.rep('<a class="btn btn-primary" id="cta-diag-season" href="../acceso/?modo=registro&plan=enarm&interval=season">Guardar progreso y activar Pase Temporada ($899 único) <svg',
          '<a class="btn btn-primary" id="cta-diag-season" href="../acceso/?modo=registro">Guardar mi progreso con cuenta gratis <svg', 1)
    d.save()
