# -*- coding: utf-8 -*-
"""Urg Assist v1.18 · Inicio minimalista en teléfono (mismo criterio que MG v1.14 / Hub v0.29).

Un solo cambio: en < 860 px se compactan atajos, tarjetas de ficha/registros (sin marca de agua)
y la tarjeta de estado offline. Plantilla C (ES5). Sin ids, claves ni contenido clínico borrados.
Computadora sin cambios.

Uso:  python herramientas/parches/patch_urg_v1.18.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, want, css_panel, bump, hub_and_e2e

if want("apps/urg/index.html"):
    d = Doc("apps/urg/index.html")
    bump(d, [
        ("<strong>Urg Assist v1.17 · Motor determinístico offline</strong>", "<strong>Urg Assist v1.18 · Motor determinístico offline</strong>", 1),
        ("<strong>Urg Assist v1.17</strong> · Resident Assist", "<strong>Urg Assist v1.18</strong> · Resident Assist", 1),
        ('<span class="ver-chip">Urg v1.17</span>', '<span class="ver-chip">Urg v1.18</span>', 1),
        ("Autodiagnóstico Clínico Determinístico (81 pruebas)", "Autodiagnóstico Clínico Determinístico (82 pruebas)", 1),
    ])
    # La etiqueta de la ficha lleva TFG y alergias: nunca se recorta.
    extra = "      #tab-motor #kpi-px-sub { display: block; -webkit-line-clamp: unset; overflow: visible; }\n"
    d.rep("  </style>\n", css_panel("#tab-motor", "1.18", extra) + "  </style>\n")
    d.rep('''    })(), "");

    var passed = results.filter''', '''    })(), "");

    check("82. v1.18 Inicio minimalista: compactación < 860 px activa (sin marca de agua), alergias y TFG de la ficha nunca recortadas", (function () {
      var rule = false;
      for (var i = 0; i < document.styleSheets.length; i++) {
        var rs = null;
        try { rs = document.styleSheets[i].cssRules; } catch (e) { rs = null; }
        if (!rs) continue;
        for (var j = 0; j < rs.length; j++) {
          if (rs[j].media && /859\\.98/.test(rs[j].media.mediaText) && /#tab-motor \\.kpi-watermark/.test(rs[j].cssText)) rule = true;
        }
      }
      var sub = $("kpi-px-sub"), prev = sub ? sub.textContent : "", entero = false;
      if (sub) {
        sub.textContent = "P.A. · 70 kg · TFG 90 · Alergias: Penicilina, sulfas, AINE, metamizol, látex y yodo";
        entero = sub.scrollHeight <= sub.clientHeight + 1;
        sub.textContent = prev;
      }
      return rule && entero && !!$("kpi-go-px") && !!$("kpi-go-hist") && !!$("offline-status-card");
    })(), "");

    var passed = results.filter''')
    d.save()

hub_and_e2e("urg", "Urg", "1.17", "1.18", '"ACLS · Tox", "81 pruebas"]', '"ACLS · Tox", "82 pruebas"]')
