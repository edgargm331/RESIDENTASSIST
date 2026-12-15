# -*- coding: utf-8 -*-
"""Recetario v1.35 · Bloque 2b (fila 124): Inicio minimalista en teléfono + hojas cómodas en iPhone.

Un solo cambio:
  - Inicio compacto en < 860 px: tarjetas del panel más bajas, sin el texto de relleno de «Documentos clínicos»
    y teclas más cómodas. Con sesión abierta, el panel cabe mejor en una pantalla. Sin tocar ids, claves ni datos.
  - Carga core/ra-sheet-1.0.js (teclado de iOS, barra fija y deslizar para cerrar hojas).
  - +2 pruebas (140 y 141), tarjeta del Hub, caché receta-assist-v1.35 y fila de CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.35.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.34</span></h1>', '<h1>Recetario <span class="spec-pill">v1.35</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (139 pruebas)", "Autodiagnóstico determinístico (141 pruebas)", 1)
d.rep('  <script src="../../core/ra-core-1.1.js"></script>', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-core-1.1.js"></script>', 1)
CSS = '''    /* ---------- v1.35 · Inicio minimalista en teléfono (< 860 px) ---------- */
    @media (max-width: 859.98px) {
      #vault-open-dash { gap: 10px; }
      #vault-open-dash .card { padding: 12px 14px; }
      #vault-open-dash .sec-head { margin-bottom: 6px; }
      #vault-open-dash .card:has(#kpi-docs-row) > p.muted { display: none; }
      #vault-open-dash .kpi { padding: 9px 11px; }
      #vault-open-dash .kpi .v { font-size: clamp(17px, 5vw, 22px); }
      #vault-open-dash .kpi .l { font-size: 11px; margin-top: 1px; }
      #vault-open-dash .btn-duo .btn { min-height: 42px; font-size: 13.5px; }
    }
'''
d.rep("  </style>\n", CSS + "  </style>\n", 1)
d.save()

s = Doc("apps/receta/selftest.js")
TESTS = '''        t("140. v1.35 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
          const R = window.RASheet;
          if (!R || R.version !== "1.0.0") return false;
          const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
          return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
        });

        t("141. v1.35 Inicio minimalista: compactación < 860 px activa en el panel con sesión abierta (sin relleno en Documentos clínicos)", () => {
          const regla = [...document.styleSheets].some((sh) => { try { return [...sh.cssRules].some((r) => r.media && /859\\.98/.test(r.media.mediaText) && /#vault-open-dash \\.card:has\\(#kpi-docs-row\\)/.test(r.cssText)); } catch (_) { return false; } });
          return regla && !!document.getElementById("kpi-docs-row") && !!document.getElementById("btn-go-receta") && !!document.getElementById("agenda-card");
        });

        const passCount = res.filter((x) => x.pass).length;'''
s.rep("        const passCount = res.filter((x) => x.pass).length;", TESTS, 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.34", "Recetario v1.35", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.34";', 'const CACHE_NAME = "receta-assist-v1.35";', 1)
w.rep('"../../core/ra-ds-1.0.css",', '"../../core/ra-ds-1.0.css", "../../core/ra-sheet-1.0.js",', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.34"', 'version: "v1.35"', 1).replace('"139 pruebas"', '"141 pruebas"', 1)
assert nb != blk and 'v1.35' in nb and '141 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.34'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.34'", "'receta-assist-v1.35'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.34 | 139 |", "| receta | Recetario | v1.35 | 141 |", 1)
c.rep("Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + `ra_v1_receta_*` cifrada,", "Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + Inicio minimalista en teléfono + `ra_v1_receta_*` cifrada,", 1)
c.save()
