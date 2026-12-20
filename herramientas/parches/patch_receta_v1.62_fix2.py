# -*- coding: utf-8 -*-
"""Recetario v1.62 · fix2 (misma versión, mismo cambio): al llegar la lista CIE-10, las sugerencias solo se abren si el médico
escribió algo mientras cargaba. Así, tocar un campo que ya trae texto se comporta igual que en v1.61 (no abre el menú; abre
al escribir). La prueba enfocada (pruebas/e2e_receta_v162.cjs) verifica ambos casos.

Uso:  python herramientas/parches/patch_receta_v1.62_fix2.py   (después de patch_receta_v1.62.py y _fix1.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('''      /* v1.62 · CIE-10 bajo demanda: la lista (960 KB) se carga la primera vez que tocas un campo de diagnóstico o de código,
         se engancha a los 7 formularios y, si ya escribiste algo, muestra las sugerencias en cuanto llega. */''',
      '''      /* v1.62 · CIE-10 bajo demanda: la lista (960 KB) se carga la primera vez que tocas un campo de diagnóstico o de código,
         se engancha a los 7 formularios y, si escribiste algo mientras llegaba, muestra las sugerencias en cuanto llega. */''', 1)
d.rep('''      const CIE10_IDS = new Set([].concat(...CIE10_CAMPOS));
''', '''      const CIE10_IDS = new Set([].concat(...CIE10_CAMPOS));
      let cie10AlTocar = null; /* campo y texto que tenía cuando pidió la lista */
''', 1)
d.rep('''          const a = document.activeElement;
          if (a && CIE10_IDS.has(a.id) && a.value) a.dispatchEvent(new Event("input")); /* sugerencias de lo ya escrito */''',
      '''          const a = document.activeElement, t = cie10AlTocar;
          if (a && CIE10_IDS.has(a.id) && a.value && !(t && t.el === a && t.valor === a.value)) a.dispatchEvent(new Event("input")); /* lo que escribió mientras llegaba */''', 1)
d.rep('''        if (e.target && CIE10_IDS.has(e.target.id) && !window.RACIE10) cargarCie10().catch(() => {});''',
      '''        if (e.target && CIE10_IDS.has(e.target.id) && !window.RACIE10) {
          cie10AlTocar = { el: e.target, valor: e.target.value };
          cargarCie10().catch(() => {});
        }''', 1)
d.save()
