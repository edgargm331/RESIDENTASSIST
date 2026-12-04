#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.3 (ajuste visual): alinea los campos cuando una etiqueta de las hojas de estudios y referencia
se parte en dos renglones (align-items:end). Idempotente."""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps/receta/index.html"
t = open(p, encoding="utf-8", newline="").read()
crlf = "\r\n" in t
t = t.replace("\r\n", "\n")
for fid in ("ref-diag", "est-diag"):
    old = '      <div class="grid-2">\n        <div><label class="mini-label" for="' + fid + '">'
    new = '      <div class="grid-2" style="align-items:end">\n        <div><label class="mini-label" for="' + fid + '">'
    if t.count(new) == 1:
        continue
    assert t.count(old) == 1, fid
    t = t.replace(old, new)
open(p, "w", encoding="utf-8", newline="").write(t.replace("\n", "\r\n") if crlf else t)
print("ok")
