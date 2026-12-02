#!/usr/bin/env python3
"""Psiq Assist v1.2: «Institución / Universidad» se comparte como institución del título (ra_v1_med_titulo),
no como unidad. Se aplica sobre la v1.1 (apps/psiq)."""
import pathlib, sys
d = pathlib.Path(sys.argv[1]); h = (d / "index.html").read_text(encoding="utf-8")
def rep(old, new, count=1):
    global h
    c = h.count(old); assert c == count, f"psiq: {count} vs {c}: {old[:80]!r}"; h = h.replace(old, new)
rep('["inst", "med_unidad"]', '["inst", "med_titulo"]')
rep('{ med_nombre: "Dra. Nueva", med_cedula: "1234567", med_unidad: "" }', '{ med_nombre: "Dra. Nueva", med_cedula: "1234567", med_titulo: "" }')
rep('Psiq Assist v1.1', 'Psiq Assist v1.2', 2)
rep('PSIQ · v1.1', 'PSIQ · v1.2')
rep('          version: "1.1",\n          exportedAt', '          version: "1.2",\n          exportedAt')
(d / "index.html").write_text(h, encoding="utf-8")
s = (d / "sw.js").read_text(encoding="utf-8")
assert s.count('"psiq-assist-v1.1"') == 1 and s.count("v1.1") == 2, s.count("v1.1")
s = s.replace("v1.1", "v1.2"); (d / "sw.js").write_text(s, encoding="utf-8")
print("psiq: v1.2 ok")
