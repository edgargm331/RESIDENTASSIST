#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.4 (ajuste visual): el campo de hora (input type=time) usa el mismo estilo Base44 que los demás.
Idempotente; ya viene incluido en patch_receta_v1.4.py cuando se aplica desde cero."""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps/receta/index.html"
t = open(p, encoding="utf-8", newline="").read()
crlf = "\r\n" in t
t = t.replace("\r\n", "\n")
new = 'input[type="date"], input[type="time"], input[type="tel"], select, textarea {'
old = 'input[type="date"], input[type="tel"], select, textarea {'
if t.count(new) != 1:
    assert t.count(old) == 1
    t = t.replace(old, new)
open(p, "w", encoding="utf-8", newline="").write(t.replace("\n", "\r\n") if crlf else t)
print("ok")
