#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pedi Assist v1.7: correccion regulatoria, tramadol pasa de Grupo III a Grupo II.
Fundamento: LGS art. 245 fr. III (reforma DOF 15 ene 2026, vigente para venta desde 14 jul 2026) + art. 251
(receta con cedula, se surte una sola vez y la retiene la farmacia) = Grupo II del art. 226.
Pruebas 53 -> 54. Sin cambios de dosis, topes, claves de localStorage ni contrato con el puente.
Uso: patch_pedi_v1.7.py <repo residentassist>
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


d = Doc("apps/pedi/index.html")
OV, NV, OC, NC = "1.6", "1.7", "53", "54"
d.rep(f'Pedi Assist v{OV} · Tema', f'Pedi Assist v{NV} · Tema')
d.rep(f'{"PEDI"} · v{OV}</span>', f'{"PEDI"} · v{NV}</span>')
d.rep(f'<strong>Pedi Assist v{OV}</strong>', f'<strong>Pedi Assist v{NV}</strong>')
d.rep(f'Ajustes · Pedi Assist v{OV}</h3>', f'Ajustes · Pedi Assist v{NV}</h3>')
d.rep(f'version: "{OV}", prefix', f'version: "{NV}", prefix')
d.rep(f'({OC} pruebas)', f'({NC} pruebas)')
d.rep(f'Ejecutar pruebas ({OC})', f'Ejecutar pruebas ({NC})')
d.rep(f'& {OC} PRUEBAS', f'& {NC} PRUEBAS')
d.rep(f'// {OC} Pruebas Determin', f'// {NC} Pruebas Determin')
d.rep('controlado: "Grupo III"', 'controlado: "Grupo II"')
d.rep('          ["Tramadol BLOQUEADO en <12 años",', '          ["Tramadol es Grupo II (LGS art. 245-III/251)", () => PEDI_MEDS.tramadol.controlado === "Grupo II"],\n          ["Tramadol BLOQUEADO en <12 años",')
d.save()

s = Doc("apps/pedi/sw.js")
s.rep(f'Pedi Assist v{OV} (Núcleo', f'Pedi Assist v{NV} (Núcleo')
s.rep(f'CACHE_NAME = "pedi-assist-v{OV}"', f'CACHE_NAME = "pedi-assist-v{NV}"')
s.save()
print("OK pedi", NV)
