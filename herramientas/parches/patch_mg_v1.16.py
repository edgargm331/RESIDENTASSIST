# -*- coding: utf-8 -*-
"""MG Assist v1.16 · Nota segura: nada de la ficha ni de la receta entra a la nota sin verse.

Un solo cambio (hallazgo del médico, 12 dic 2026): la nota salía con diagnóstico, plan y
tratamiento de otra patología. Ver herramientas/parches/_nota_segura.py.

Uso:  python herramientas/parches/patch_mg_v1.16.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import run
from _nota_segura import CSS_NOTA, TEST_NOTA, aplicar

run("mg", "MG", "1.15", "1.16", 151, '<span class="spec-pill">MG · v1.15</span>', '<span class="spec-pill">MG · v1.16</span>',
    '"CIE-10 offline", "151 pruebas"]', '"CIE-10 offline", "152 pruebas"]',
    extra=aplicar("1.16", app_id="mg", extra_reps=[
        # la prueba de «Borrar todos» ahora también limpia la nota: se guarda y se restaura
        ('''              const antes = Object.keys(hcLeerMapa()).length;
              borrarTodasFichasLocales();''', '''              const antes = Object.keys(hcLeerMapa()).length;
              raNs = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)).map((i) => [i, $(i).value]); raRx = { ...rxState };
              borrarTodasFichasLocales();''', 1),
        ('''            const sF = fichas, sA = activeFichaId, sOk = fichasLecturaOk, ahora = Date.now();
            try {
              fichas = [{ id: "ra-test-d1", nombre: "Prueba", expiresAt: ahora + 3600000 }];''', '''            const sF = fichas, sA = activeFichaId, sOk = fichasLecturaOk, ahora = Date.now();
            let raNs = [], raRx = null;
            try {
              fichas = [{ id: "ra-test-d1", nombre: "Prueba", expiresAt: ahora + 3600000 }];''', 1),
        ('''              renderFichaModal(); updatePxIndicators();
            }
          }],
          ["v1.5.1: con las fichas dañadas''', '''              raNs.forEach(([i, v]) => { $(i).value = v; }); if (raRx) { Object.assign(rxState, raRx); renderReceta(); }
              renderFichaModal(); updatePxIndicators();
            }
          }],
          ["v1.5.1: con las fichas dañadas''', 1),
    ]), css=CSS_NOTA, test=TEST_NOTA)
