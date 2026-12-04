#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Psiq Assist v1.6: clasificacion regulatoria de controlados (LGS art. 226). Sin cambios de dosis.
Uso: patch_psiq_v1.6.py <repo residentassist>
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


d = Doc("apps/psiq/index.html")
rep = d.rep

# Version y contadores
rep('Psiq Assist v1.5 · Extensiones mínimas compatibles Base44', 'Psiq Assist v1.6 · Extensiones mínimas compatibles Base44')
rep('<span class="ver-chip">PSIQ · v1.5</span>', '<span class="ver-chip">PSIQ · v1.6</span>')
rep('Psiq Assist v1.5 · Resident Assist Ecosystem', 'Psiq Assist v1.6 · Resident Assist Ecosystem')
rep('<h4>4. Suite de 48 Pruebas Determinísticas</h4>', '<h4>4. Suite de 49 Pruebas Determinísticas</h4>')
rep('Ejecutar 48 pruebas determinísticas', 'Ejecutar 49 pruebas determinísticas')
rep('// 14. SUITE DE 48 PRUEBAS DETERMINÍSTICAS OFFLINE', '// 14. SUITE DE 49 PRUEBAS DETERMINÍSTICAS OFFLINE')
rep('          version: "1.5",', '          version: "1.6",')

# Clasificacion (art. 226 LGS)
for n in ("clonazepam", "lorazepam", "alprazolam"):
    pass
rep('unit: "tabletas", group: "II/III", controlled: true', 'unit: "tabletas", group: "II", controlled: true', 3)
rep('unit: "tabletas", group: "III", controlled: true, tags: ["hipnotico", "cns", "preg_warn"] }',
    'unit: "tabletas", group: "II", controlled: true, legalNote: "POR PRECISAR: zolpidem no figura en las listas del art. 245 LGS consultadas; se maneja como Grupo II.", tags: ["hipnotico", "cns", "preg_warn"] }')
rep('unit: "tabletas", group: "II", controlled: true, tags: ["estimulante"] }',
    'unit: "tabletas", group: "I", controlled: true, tags: ["estimulante"] }')

# Textos regulatorios
rep('Art. 29–30 RIS · Grupo II y III', 'Art. 29–30 RIS · Grupos I y II')
rep('Recetas Individuales Controlados (Grupo II / III)', 'Recetas Individuales Controlados (Grupo I / II)')
rep('// 2. NÚMERO A LETRA EN ESPAÑOL (CONTROLADOS GRUPO II / III RIS)', '// 2. NÚMERO A LETRA EN ESPAÑOL (CONTROLADOS GRUPO I / II RIS)')
rep('["39. Controlado Grupo II/III formatea', '["39. Controlado Grupo I/II formatea')

# Funciones puras + uso
rep('    function formatRxHeader(doc, isControlled, ctrlGroup) {',
'''    /* v1.6: texto regulatorio por grupo (LGS art. 226). I = recetario especial COFEPRIS; II = receta retenida. */
    function rxCtrlLabel(group) { return group === "I" ? "RECETARIO ESPECIAL COFEPRIS" : "RECETA INDIVIDUAL"; }
    function rxLegalLine(group) {
      if (group === "I") return "Grupo I (estupefaciente, LGS art. 234): requiere Recetario Especial COFEPRIS con código de barras.";
      return "Vigencia legal: 30 días naturales; máx. 2 presentaciones (LGS arts. 226, 245-III y 251). Receta retenida en farmacia.";
    }
    function formatRxHeader(doc, isControlled, ctrlGroup) {''')
rep('" · RECETA INDIVIDUAL</span>" : "";', '" · " + rxCtrlLabel(it.group) + "</span>" : "";')
rep('        controlled: Boolean(cat.controlled),\n        tags: cat.tags || []', '        controlled: Boolean(cat.controlled),\n        legalNote: cat.legalNote || "",\n        tags: cat.tags || []')
rep('"Vigencia legal: 30 días naturales (Art. 226 LGS / RIS). Receta retenida en farmacia.\\n\\n" +',
    'rxLegalLine(it.group) + (it.legalNote ? "\\n" + it.legalNote : "") + "\\n\\n" +')

# Prueba 49
rep('''        }]
      ];

      let passed = 0;''', '''        }],
        ["49. v1.6: clasificación LGS art. 226 — benzodiacepinas y zolpidem Grupo II (zolpidem POR PRECISAR), metilfenidato Grupo I con recetario especial", () => {
          const g = (id) => RX_CATALOG.find((x) => x.id === id);
          return ["clonazepam", "lorazepam", "alprazolam", "zolpidem"].every((id) => g(id).group === "II") &&
            g("metilfenidato").group === "I" && /POR PRECISAR/.test(g("zolpidem").legalNote) &&
            /Recetario Especial COFEPRIS/.test(rxLegalLine("I")) && /máx\\. 2 presentaciones/.test(rxLegalLine("II")) &&
            rxCtrlLabel("I") === "RECETARIO ESPECIAL COFEPRIS" && rxCtrlLabel("II") === "RECETA INDIVIDUAL";
        }]
      ];

      let passed = 0;''')
d.save()

s = Doc("apps/psiq/sw.js")
s.rep("Psiq Assist v1.5 (residentassist.app", "Psiq Assist v1.6 (residentassist.app")
s.rep('const CACHE_NAME = "psiq-assist-v1.5";', 'const CACHE_NAME = "psiq-assist-v1.6";')
s.save()
print("psiq v1.6 aplicado")
