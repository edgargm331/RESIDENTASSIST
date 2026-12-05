#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def load(p):
    return p.read_bytes().decode("utf-8")  # se conserva el fin de linea original
def save(p, s):
    p.write_bytes(s.encode("utf-8"))
"""Recetario v1.18 fix1: mometasona_topica (unguento, potencia alta) aclara su relacion con mometasona; lactancia precaucion."""
import subprocess
p = root / "docs" / "recetario-catalogo" / "05-derma-oftalmo-orl-otros.md"
h = load(p)
def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"receta fix1: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)
rep("| Sin ajuste | precaución | compatible | Potencia alta; limitar duración |", "| Sin ajuste | precaución | precaución | Potencia alta; limitar duración. Para crema 0.1 % (potencia media) use `mometasona`; esta ficha aplica al ungüento 0.1 % (potencia alta): POR PRECISAR |")
save(p, h)
subprocess.check_call([sys.executable, str(root / "herramientas" / "receta" / "generar_catalogo.py")])
print("receta fix1 OK")
