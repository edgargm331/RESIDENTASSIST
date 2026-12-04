#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GyO Assist v1.7: correccion regulatoria, tramadol pasa de Grupo III a Grupo II.
Fundamento: LGS art. 245 fr. III (reforma DOF 15 ene 2026, vigente para venta desde 14 jul 2026) + art. 251
(receta con cedula, se surte una sola vez y la retiene la farmacia) = Grupo II del art. 226.
Pruebas 49 -> 50. Sin cambios de dosis, topes, claves de localStorage ni contrato con el puente.
Uso: patch_gyo_v1.7.py <repo residentassist>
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


d = Doc("apps/gyo/index.html")
OV, NV, OC, NC = "1.6", "1.7", "49", "50"
d.rep(f'GyO Assist v{OV} · Tema', f'GyO Assist v{NV} · Tema')
d.rep(f'{"GyO"} · v{OV}</span>', f'{"GyO"} · v{NV}</span>')
d.rep(f'<strong>GyO Assist v{OV}</strong>', f'<strong>GyO Assist v{NV}</strong>')
d.rep(f'Ajustes · GyO Assist v{OV}</h3>', f'Ajustes · GyO Assist v{NV}</h3>')
d.rep(f'version: "{OV}", prefix', f'version: "{NV}", prefix')
d.rep(f'({OC} pruebas)', f'({NC} pruebas)')
d.rep(f'Ejecutar pruebas ({OC})', f'Ejecutar pruebas ({NC})')
d.rep(f'& {OC} PRUEBAS', f'& {NC} PRUEBAS')
d.rep(f'// {OC} Pruebas Determin', f'// {NC} Pruebas Determin')
d.rep('controlado: "Grupo III"', 'controlado: "Grupo II"')
d.rep('["Controlado Grupo III pone cantidad en letras", () => formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).total.includes("(nueve)")],',
      '["Controlado (tramadol) usa cantidad en letra", () => formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).total.includes("(nueve)")],\n          ["Tramadol es Grupo II (LGS art. 245-III/251)", () => GYO_DRUGS.tramadol.controlado === "Grupo II" && formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).controlado === "Grupo II"],')

d.rep('"Firma autógrafa: ___________________________");\n        });', '"Firma autógrafa: ___________________________");\n          if (fx.controlado === "Grupo II") lines.push("Receta retenida por la farmacia; se surte una sola vez (LGS art. 245-III/251, DOF 15 ene 2026).");\n        });')

d.save()

s = Doc("apps/gyo/sw.js")
s.rep(f'GyO Assist v{OV} (Núcleo', f'GyO Assist v{NV} (Núcleo')
s.rep(f'CACHE_NAME = "gyo-assist-v{OV}"', f'CACHE_NAME = "gyo-assist-v{NV}"')
s.save()
print("OK gyo", NV)
