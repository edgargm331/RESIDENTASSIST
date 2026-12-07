# e2e: MIR v1.1 (pantalla enfocada centrada en escritorio): caché mir-v1.1 con ra-ds y autodiagnóstico 71.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ra_flow import ROOT, rd, wr, rep
P = os.path.join(ROOT, "pruebas", "e2e_ra.cjs")
s = rd(P)
s = rep(s, "// MIR Assist v1.0: tarjeta en Hub, autodiagnóstico 70/70, caché mir-v1.0", "// MIR Assist v1.1: tarjeta en Hub, autodiagnóstico 71/71, caché mir-v1.1")
s = rep(s, "ok('MIR: autodiagnóstico 70/70 + integridad', mirSelf === '71/71'", "ok('MIR: autodiagnóstico 71/71 + integridad', mirSelf === '72/72'")
s = rep(s, "caches.open('mir-v1.0')", "caches.open('mir-v1.1')")
s = rep(s, "ok('MIR: caché mir-v1.0 con index, esquema, núcleo y bancos', ['/apps/mir/', '/apps/mir/mir-schema-1.0.js', '/core/ra-core-1.1.js',",
           "ok('MIR: caché mir-v1.1 con index, esquema, núcleo, ra-ds (escritorio) y bancos', ['/apps/mir/', '/apps/mir/mir-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ds-1.0.css',")
wr(P, s); print("ok e2e mir")
