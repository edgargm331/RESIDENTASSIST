#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Geri Assist v1.5: clasificacion regulatoria de controlados (LGS art. 226). Sin cambios de dosis.
Uso: patch_geri_v1.5.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:90]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


d = Doc("apps/geri/index.html")
rep = d.rep

rep('Geri Assist v1.4 · Arquitectura Base44 (Resident Assist)', 'Geri Assist v1.5 · Arquitectura Base44 (Resident Assist)')
rep('<span class="ver-chip">GERI · v1.4</span>', '<span class="ver-chip">GERI · v1.5</span>')
rep('Geri Assist v1.4 · Resident Assist (residentassist.app)', 'Geri Assist v1.5 · Resident Assist (residentassist.app)')
rep('Autodiagnóstico Clínico Determinístico (48 pruebas)', 'Autodiagnóstico Clínico Determinístico (49 pruebas)')
rep('Ejecutar 48 pruebas determinísticas', 'Ejecutar 49 pruebas determinísticas')
rep('// 14. SUITE DE 48 PRUEBAS DETERMINÍSTICAS OFFLINE', '// 14. SUITE DE 49 PRUEBAS DETERMINÍSTICAS OFFLINE')
rep('        version: "1.4",', '        version: "1.5",')

# Clasificacion (art. 226 LGS; tramadol reforma DOF 15 ene 2026; benzodiacepinas art. 245-III)
rep('ctrl: "Grupo III", tfgCaution: 30', 'ctrl: "Grupo II", tfgCaution: 30')
rep('pres: "Tabletas 0.5 mg (Fracción II/III)"', 'pres: "Tabletas 0.5 mg (Fracción III)"')
rep('acb: 0, ctrl: "Grupo II/III", beers:', 'acb: 0, ctrl: "Grupo II", beers:')
rep('receta individual para controlados Grupo II/III.</p>', 'receta individual para controlados Grupo II.</p>')
rep('Controlados Grupo II/III (Cantidad en número y letra)', 'Controlados Grupo II (Cantidad en número y letra)')

rep('''        }]
      ];

      let passed = 0;''', '''        }],
        ["49. v1.5: clasificación LGS art. 226 — tramadol y clonazepam Grupo II (ya no II/III ni III)", () => {
          const tr = DRUG_CATALOG.tramadol, cl = DRUG_CATALOG.clonazepam;
          return tr.ctrl === "Grupo II" && cl.ctrl === "Grupo II" && !/II\/III/.test(cl.pres) && !/II\/III/.test(cl.ctrl) &&
            Object.keys(DRUG_CATALOG).every((k) => !DRUG_CATALOG[k].ctrl || DRUG_CATALOG[k].ctrl === "Grupo II");
        }]
      ];

      let passed = 0;''')
d.save()

s = Doc("apps/geri/sw.js")
s.rep("Geri Assist v1.4 (apps/geri/)", "Geri Assist v1.5 (apps/geri/)")
s.rep('const CACHE_NAME = "geri-assist-v1.4";', 'const CACHE_NAME = "geri-assist-v1.5";')
s.save()
print("geri v1.5 aplicado")
