# e2e: ENARM v1.5 y USMLE v1.3 (versión de escritorio): cachés nuevas con ra-ds-1.0.css y autodiagnósticos 64 y 67.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ra_flow import ROOT, rd, wr, rep
P = os.path.join(ROOT, "pruebas", "e2e_ra.cjs")
s = rd(P)
s = rep(s, "ok('ENARM: autodiagnóstico 63/63 + integridad', enSelf === '64/64'", "ok('ENARM: autodiagnóstico 64/64 + integridad', enSelf === '65/65'")
s = rep(s, "ok('USMLE: autodiagnóstico 66/66 + integridad', usSelf === '67/67'", "ok('USMLE: autodiagnóstico 67/67 + integridad', usSelf === '68/68'")
s = rep(s, "caches.open('enarm-v1.4')", "caches.open('enarm-v1.5')")
s = rep(s, "ok('ENARM: caché enarm-v1.4 con index, esquema, núcleo, ra-ritmo y bancos', ['/apps/enarm/', '/apps/enarm/enarm-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js',",
           "ok('ENARM: caché enarm-v1.5 con index, esquema, núcleo, ra-ritmo, ra-ds (escritorio) y bancos', ['/apps/enarm/', '/apps/enarm/enarm-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-ds-1.0.css',")
s = rep(s, "caches.open('usmle-v1.2')", "caches.open('usmle-v1.3')")
s = rep(s, "ok('USMLE: caché usmle-v1.2 con index, esquema, núcleo, ra-ritmo y bancos', ['/apps/usmle/', '/apps/usmle/usmle-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js',",
           "ok('USMLE: caché usmle-v1.3 con index, esquema, núcleo, ra-ritmo, ra-ds (escritorio) y bancos', ['/apps/usmle/', '/apps/usmle/usmle-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-ds-1.0.css',")
wr(P, s); print("ok e2e")
