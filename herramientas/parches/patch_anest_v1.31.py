# -*- coding: utf-8 -*-
"""Anest v1.31 · «Pruebas» desde Guardia ya no traba la página.

Falla vieja (también en v1.29 y v1.30): la prueba del flujo guiado (Bloque 4) termina con switchTab(tabPrev). Si el
autodiagnóstico se abrió en Guardia → Pruebas, volver a «tab-guardia» llamaba renderGuardia(), que con la vista «tests»
lanzaba OTRA corrida, que volvía a hacer lo mismo… sin fin, hasta que la página se caía («Target crashed» en Playwright).
Un solo cambio: runDeterministicTests() corre una sola vez a la vez; si ya hay una corrida, devuelve esa misma promesa.
Sin claves nuevas ni cambios clínicos. +1 prueba (100), caché anest-assist-v1.31, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_anest_v1.31.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/anest/index.html")
for a, b, k in [("Anest Assist v1.30", "Anest Assist v1.31", 4),
                ('<span class="badge accent">v1.30</span>', '<span class="badge accent">v1.31</span>', 1),
                ("anest-assist-v1.30", "anest-assist-v1.31", 2),
                ('version: "1.30",', 'version: "1.31",', 1),
                ("Autodiagnóstico (99 pru", "Autodiagnóstico (100 pru", 1),
                ("Pruebas (99)</button>", "Pruebas (100)</button>", 1)]:
    d.rep(a, b, k)
d.rep('''      function runDeterministicTests() {
        const yo = this, args = arguments;
        return raCargarPruebas().then(() => window.RA_SELFTEST["anest"](raPruebasAmbito()).apply(yo, args));
      }
''', '''      /* v1.31 · Una sola corrida a la vez: una prueba que regresa a Guardia con «Pruebas» abierta volvía a lanzar el
         autodiagnóstico sin fin y la página se trababa. Si ya hay una corrida en curso, se devuelve esa misma. */
      let pruebasEnCurso = null;
      function runDeterministicTests() {
        if (pruebasEnCurso) return pruebasEnCurso;
        const yo = this, args = arguments;
        pruebasEnCurso = raCargarPruebas().then(() => window.RA_SELFTEST["anest"](raPruebasAmbito()).apply(yo, args));
        const fin = () => { pruebasEnCurso = null; };
        pruebasEnCurso.then(fin, fin);
        return pruebasEnCurso;
      }
''', 1)
d.rep('''          get "ANEST_CFG"() { return ANEST_CFG; },
''', '''          get "ANEST_CFG"() { return ANEST_CFG; },
          get "pruebasEnCurso"() { return pruebasEnCurso; },
          get "runDeterministicTests"() { return runDeterministicTests; },
''', 1)
d.save()

s = Doc("apps/anest/selftest.js")
s.rep("t(\"01. CACHE_NAME === 'anest-assist-v1.30'\", ANEST_CFG.cacheName === \"anest-assist-v1.30\");",
      "t(\"01. CACHE_NAME === 'anest-assist-v1.31'\", ANEST_CFG.cacheName === \"anest-assist-v1.31\");", 1)
s.rep('ANEST_CFG.version === "1.30"', 'ANEST_CFG.version === "1.31"', 1)
s.rep("    return res;\n  };\n  }\n};", '''    t("100. v1.31 Una sola corrida a la vez: volver a Guardia con «Pruebas» abierta ya no relanza el autodiagnóstico sin fin (trababa la página)", (function () {
      /* Sin volver a llamarla aquí: si faltara el candado, eso mismo provocaría la cadena sin fin que se corrige. */
      const src = String(runDeterministicTests);
      return pruebasEnCurso !== null && typeof pruebasEnCurso.then === "function" && src.indexOf("if (pruebasEnCurso) return pruebasEnCurso;") !== -1;
    })());
''' + "    return res;\n  };\n  }\n};", 1)
s.save()

w = Doc("apps/anest/sw.js")
w.rep('const CACHE_NAME = "anest-assist-v1.30";', 'const CACHE_NAME = "anest-assist-v1.31";', 1)
w.rep("Anest Assist v1.30", "Anest Assist v1.31", 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "anest",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.30"', 'version: "v1.31"', 1).replace('"99 pruebas"', '"100 pruebas"', 1)
assert nb != blk and "v1.31" in nb and "100 pruebas" in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'anest-assist-v1.30'") >= 1
e.txt = e.txt.replace("'anest-assist-v1.30'", "'anest-assist-v1.31'")
e.save()

c = Doc("CLAUDE.md")
fila = re.search(r"^\| anest \| Anest Assist \| v1\.30 \| 99 \|.*\) \|$", c.txt, re.M)
assert fila
linea = fila.group(0)
nueva = linea.replace("| v1.30 | 99 |", "| v1.31 | 100 |", 1)
nueva = nueva[:-len(") |")] + " + «Pruebas» desde Guardia sin trabarse: una sola corrida a la vez [v1.31]) |"
c.txt = c.txt.replace(linea, nueva, 1)
c.save()
print("    anest 1.30 -> 1.31 · 99 -> 100")
