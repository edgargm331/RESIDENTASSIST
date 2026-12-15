# -*- coding: utf-8 -*-
"""Hub v0.36 · Plan Consultorio, paso 6 (fase 1): accesos a la Caja del consultorio (Recetario v1.38 #accion=caja).

Un solo cambio: «Caja del día» en la vista Agenda del modo Consultorio y «Registrar cobro» en la hoja (+)
(grupo Administrar). Ambos abren la Caja cifrada del Recetario tras el PIN o Face ID. El Hub no ve cobros ni pacientes.

Uso:  python herramientas/parches/patch_hub_v0.36.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("index.html")
d.rep('<span class="ver-pill">v0.35</span>', '<span class="ver-pill">v0.36</span>', 1)
d.rep('font-size:13px;color:var(--gold-text)">v0.35</span>', 'font-size:13px;color:var(--gold-text)">v0.36</span>', 1)

d.rep('''    <symbol id="i-globe" viewBox="0 0 24 24">''', '''    <symbol id="i-wallet" viewBox="0 0 24 24"><path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/></symbol>
    <symbol id="i-globe" viewBox="0 0 24 24">''', 1)

# Agenda: «Caja del día»
d.rep('''        <a class="cons-row" href="./citas/"><span class="cons-ico"><svg class="ic"><use href="#i-globe"/></svg></span>''', '''        <a class="cons-row" href="./apps/receta/#accion=caja"><span class="cons-ico"><svg class="ic"><use href="#i-wallet"/></svg></span><span class="cons-txt"><b>Caja del día</b><small>Cobros cifrados con tu PIN, sin facturación</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        <a class="cons-row" href="./citas/"><span class="cons-ico"><svg class="ic"><use href="#i-globe"/></svg></span>''', 1)

# Hoja (+): grupo «Administrar»
d.rep('''      <div class="cons-grupo"><span class="cons-grupo-lbl">Pacientes</span>''', '''      <div class="cons-grupo"><span class="cons-grupo-lbl">Administrar</span>
        <div class="cons-list">
          <a class="cons-row" href="./apps/receta/#accion=caja" data-accion="caja"><span class="cons-ico"><svg class="ic"><use href="#i-wallet"/></svg></span><span class="cons-txt"><b>Registrar cobro</b><small>Caja del consultorio, total del día</small></span><svg class="ic"><use href="#i-chevron"/></svg></a>
        </div>
      </div>
      <div class="cons-grupo"><span class="cons-grupo-lbl">Pacientes</span>''', 1)
d.save()

w = Doc("sw.js")
w.rep('const CACHE_NAME = "resident-assist-hub-v0.35";', 'const CACHE_NAME = "resident-assist-hub-v0.36";', 1)
w.save()

e = Doc("pruebas/e2e_ra.cjs")
e.txt = e.txt.replace("resident-assist-hub-v0.35", "resident-assist-hub-v0.36").replace("Hub v0.35", "Hub v0.36").replace("v0\\.35", "v0\\.36").replace("caché v0.35", "caché v0.36")
e.save()
h = Doc("pruebas/e2e_hub_v029.cjs")
h.txt = h.txt.replace("Hub v0.35 en 390 px", "Hub v0.36 en 390 px").replace("Hub v0.35 carga RASheet", "Hub v0.36 carga RASheet").replace("'v0.35'", "'v0.36'")
h.rep("const permitidas = ['estudios', 'receta', 'cita', 'nota', 'informe', 'paciente'];", "const permitidas = ['estudios', 'receta', 'cita', 'nota', 'informe', 'paciente', 'caja'];", 1)
h.rep("ok('(+) abre «¿Qué quieres hacer?» con 8 opciones que abren funciones existentes (Recetario #accion=, Escriba #dictar, Copiloto)', hoja.length === 8 &&",
      "ok('(+) abre «¿Qué quieres hacer?» con 9 opciones que abren funciones existentes (Recetario #accion=, Escriba #dictar, Copiloto, Caja)', hoja.length === 9 &&", 1)
h.save()
i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
i.txt = i.txt.replace("Hub v0.35", "Hub v0.36").replace("/ v0.35 sin", "/ v0.36 sin")
i.save()
r = Doc("README.md")
r.txt = r.txt.replace("— v0.35", "— v0.36", 1).replace("Hub v0.35 («Guardia primero»", "Hub v0.36 («Guardia primero»", 1)
r.save()
c = Doc("CLAUDE.md")
c.rep("- **Hub v0.35 (raíz `main`):**", "- **Hub v0.36 (raíz `main`):**", 1)
c.rep("`docs/PLAN-COPILOTO.md`],", "`docs/PLAN-COPILOTO.md`] + accesos a la Caja del consultorio [«Caja del día» en Agenda y «Registrar cobro» en el (+) hacia Recetario `#accion=caja`; Plan Consultorio paso 6, fase 1],", 1)
c.save()
