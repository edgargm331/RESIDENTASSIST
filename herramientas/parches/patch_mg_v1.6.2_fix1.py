#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def load(p):
    return p.read_bytes().decode("utf-8")  # se conserva el fin de linea original
def save(p, s):
    p.write_bytes(s.encode("utf-8"))
"""MG v1.6.2 fix1: aclara tope renal de rosuvastatina en intensidad alta."""
p = root / "apps" / "mg" / "index.html"
h = load(p)
def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"mg fix1: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)
rep('niv === "alta" ? "alta: atorvastatina 40–80 mg o rosuvastatina 20–40 mg" :', 'niv === "alta" ? (est === "rosuvastatina" && t60 && !t30 ? "intensidad alta (rosuvastatina 20–40 mg); con TFG < 60 el tope renal KDIGO 2013 la limita a 10 mg" : "alta: atorvastatina 40–80 mg o rosuvastatina 20–40 mg") :')
save(p, h)
print("mg fix1 OK")
