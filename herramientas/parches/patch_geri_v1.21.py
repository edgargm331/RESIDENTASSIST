# -*- coding: utf-8 -*-
"""Geri Assist v1.21 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner «Nota VGI rápida
por voz» (sin texto de relleno) y accesos rápidos. Plantilla D. Corrige además el texto del
botón de pruebas, que seguía diciendo 76. Sin ids, claves ni contenido clínico borrados.
Computadora sin cambios.

Uso:  python herramientas/parches/patch_geri_v1.21.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, css_panel, bump, hub_and_e2e

if want("apps/geri/index.html"):
    d = Doc("apps/geri/index.html")
    bump(d, [
        ("Geri Assist v1.20 · Arquitectura Base44", "Geri Assist v1.21 · Arquitectura Base44", 1),
        ('<span class="pill-pre">GERI · </span>v1.20</span>', '<span class="pill-pre">GERI · </span>v1.21</span>', 1),
        ("Geri Assist v1.20 · Resident Assist (residentassist.app)", "Geri Assist v1.21 · Resident Assist (residentassist.app)", 1),
        ("Autodiagnóstico Clínico Determinístico (79 pruebas)", "Autodiagnóstico Clínico Determinístico (80 pruebas)", 1),
        ("Ejecutar 76 pruebas determinísticas", "Ejecutar 80 pruebas determinísticas", 1),
    ])
    # La etiqueta de la ficha lleva TFG, CFS y la bandera PARKINSON/LEWY: nunca se recorta.
    extra = "      #tab-vgi #kpi-px-lbl { display: block; -webkit-line-clamp: unset; overflow: visible; }\n"
    d.rep("  </style>\n", css_panel("#tab-vgi", "1.21", extra) + "  </style>\n")
    d.rep('''          } finally { raStudyLink.close(); }
        }]
      ];''', '''          } finally { raStudyLink.close(); }
        }],
        ["80. v1.21 Inicio minimalista: compactación < 860 px activa, bandera PARKINSON/LEWY y TFG de la ficha nunca recortadas", () => {
          const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\\.98/.test(r.media.mediaText) && /#tab-vgi \\.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
          const lbl = $("kpi-px-lbl"), prev = lbl ? lbl.textContent : "";
          let entero = false;
          if (lbl) { lbl.textContent = "TFG sin capturar · CFS sin capturar · PARKINSON/LEWY"; entero = lbl.scrollHeight <= lbl.clientHeight + 1; lbl.textContent = prev; }
          return rule && entero && !!$("btn-hero-nota") && document.querySelectorAll("#tab-vgi .quick-3 .q3").length === 3;
        }]
      ];''')
    d.save()

hub_and_e2e("geri", "Geri", "1.20", "1.21", '"Beers / STOPP", "79 pruebas"]', '"Beers / STOPP", "80 pruebas"]')
