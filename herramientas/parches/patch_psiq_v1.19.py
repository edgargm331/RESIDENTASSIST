# -*- coding: utf-8 -*-
"""Psiq Assist v1.19 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas resumen, banner «Nota Psiquiátrica
Rápida» (micrófono a la derecha, sin texto de relleno) y accesos rápidos. Plantilla B.
Sin ids, claves ni contenido clínico borrados; candado suicida intacto. Computadora sin cambios.

Uso:  python herramientas/parches/patch_psiq_v1.19.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, css_panel, bump, hub_and_e2e

if want("apps/psiq/index.html"):
    d = Doc("apps/psiq/index.html")
    bump(d, [
        ("Psiq Assist v1.18 · Extensiones mínimas", "Psiq Assist v1.19 · Extensiones mínimas", 1),
        ('<span class="pill-pre">PSIQ · </span>v1.18</span>', '<span class="pill-pre">PSIQ · </span>v1.19</span>', 1),
        ("Psiq Assist v1.18 · Resident Assist Ecosystem", "Psiq Assist v1.19 · Resident Assist Ecosystem", 1),
        ("Suite de 74 Pruebas Determinísticas", "Suite de 75 Pruebas Determinísticas", 1),
        ("Ejecutar 74 pruebas determinísticas", "Ejecutar 75 pruebas determinísticas", 1),
    ])
    extra = '''      #tab-escalas .hero-card { padding-right: 76px; }
      #tab-escalas .hero-mic { position: absolute; right: 14px; top: 50%; margin: 0; transform: translateY(-50%); }
'''
    d.rep("  </style>\n", css_panel("#tab-escalas", "1.19", extra) + "  </style>\n")
    d.rep('''          } finally { raStudyLink.close(); }
        }]
      ];''', '''          } finally { raStudyLink.close(); }
        }],
        ["75. v1.19 Inicio minimalista: compactación < 860 px activa conservando nota rápida, fichas y 3 accesos", () => {
          const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\\.98/.test(r.media.mediaText) && /#tab-escalas \\.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
          return rule && !!$("btn-hero-nota") && document.querySelectorAll("#tab-escalas .quick-3 .q3").length === 3;
        }]
      ];''')
    d.save()

hub_and_e2e("psiq", "Psiq", "1.18", "1.19", '"CIWA-Ar · COWS", "74 pruebas"]', '"CIWA-Ar · COWS", "75 pruebas"]')
