# -*- coding: utf-8 -*-
"""Anest Assist v1.23 · Autodiagnóstico en archivo aparte (apps/anest/selftest.js).

Un solo cambio (meta del médico, 12 dic 2026: código más ligero sin perder funciones):
la función runDeterministicTests (pruebas t()) sale de index.html a selftest.js, que se carga solo
al abrir «Pruebas». window.ANEST_SELF_TEST ahora devuelve una promesa con el mismo arreglo.
Las pruebas no se reescriben. Sin claves nuevas ni cambios clínicos.

Uso:  python herramientas/parches/patch_anest_v1.23.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, bump, hub_and_e2e
from _separar import separar

if want("apps/anest/index.html"):
    d = Doc("apps/anest/index.html")
    bump(d, [
        ("<title>Anest Assist v1.22 — Guardia", "<title>Anest Assist v1.23 — Guardia", 1),
        ("/* Anest Assist v1.22 · Tema", "/* Anest Assist v1.23 · Tema", 1),
        ('<div class="brand-title">Anest Assist <span class="badge accent">v1.22</span></div>', '<div class="brand-title">Anest Assist <span class="badge accent">v1.23</span></div>', 1),
        ("Autodiagnóstico (91 pruebas)", "Autodiagnóstico (92 pruebas)", 1),
        ('<button class="chip-btn" data-gview="tests">Pruebas (91)</button>', '<button class="chip-btn" data-gview="tests">Pruebas (92)</button>', 1),
        ("Anest Assist v1.22 · Anestesiología (México) · Caché <code>anest-assist-v1.22</code>", "Anest Assist v1.23 · Anestesiología (México) · Caché <code>anest-assist-v1.23</code>", 1),
        ('    version: "1.22",', '    version: "1.23",', 1),
        ('    cacheName: "anest-assist-v1.22",', '    cacheName: "anest-assist-v1.23",', 1),
        ("PRODID:-//Anest Assist v1.22//ES-MX//EN", "PRODID:-//Anest Assist v1.23//ES-MX//EN", 1),
        ('''    t("01. CACHE_NAME === 'anest-assist-v1.22'", ANEST_CFG.cacheName === "anest-assist-v1.22");''', '''    t("01. CACHE_NAME === 'anest-assist-v1.23'", ANEST_CFG.cacheName === "anest-assist-v1.23");''', 1),
        ('ANEST_CFG.version === "1.22"', 'ANEST_CFG.version === "1.23"', 1),
    ])
    d.rep('''    t("91. v1.22 Rendimiento móvil: jsPDF diferido bajo demanda (ensureJsPdfLoaded) sin bloquear arranque", typeof ensureJsPdfLoaded === "function");
    return res;''', '''    t("91. v1.22 Rendimiento móvil: jsPDF diferido bajo demanda (ensureJsPdfLoaded) sin bloquear arranque", typeof ensureJsPdfLoaded === "function");
    t("92. v1.23 Autodiagnóstico en archivo aparte: selftest.js se carga solo al abrir «Pruebas» y las pruebas ya no viven en index.html",
      !!window.RA_SELFTEST && typeof window.RA_SELFTEST.anest === "function" &&
      ![...document.scripts].some((s) => !s.src && s.textContent.indexOf('t("91. v1.22') >= 0));
    return res;''')
    d.rep('''    } else if (activeGView === "tests") {
      const results = runDeterministicTests();
      const passed = results.filter((r) => r.pass).length;''', '''    } else if (activeGView === "tests") {
      st.innerHTML = `<div class="card"><div class="card-sub">Cargando autodiagnóstico…</div></div>`;
      runDeterministicTests().then((results) => {
      if (activeGView !== "tests") return;
      const passed = results.filter((r) => r.pass).length;''')
    d.rep('''        </tbody></table></div></div>`;
    }
  }''', '''        </tbody></table></div></div>`;
      }).catch((e) => { if (activeGView === "tests") st.innerHTML = `<div class="card"><div class="card-sub">${esc(e.message)}</div></div>`; });
    }
  }''')
    d.save()

hub_and_e2e("anest", "Anest", "1.22", "1.23", '"Anestésicos locales", "91 pruebas"]', '"Anestésicos locales", "92 pruebas"]')
separar("anest", "runDeterministicTests")
