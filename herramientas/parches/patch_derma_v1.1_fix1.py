#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def load(p):
    b = p.read_bytes().decode("utf-8")
    assert b.count("\r\n") == b.count("\n"), "se esperaba CRLF puro"
    return b.replace("\r\n", "\n")
def save(p, s):
    p.write_bytes(s.replace("\n", "\r\n").encode("utf-8"))
"""Derma v1.1 fix1: dermatitis moderada sin edad -> potencia baja (sin default de 30 anos)."""
p = root / "apps" / "derma" / "index.html"
h = load(p)
def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"derma fix1: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)
rep('''        if (pot === 2 && Number.isFinite(edad) && edad < 2) { pot = 1;''', '''        if (pot === 2 && !Number.isFinite(edad)) { pot = 1; notas.push("Gravedad moderada sin edad capturada: se propone potencia baja; capture la edad para considerar mometasona (GPC IMSS-706-14 (2014); criterio del médico, 5 dic 2026)."); }
        else if (pot === 2 && Number.isFinite(edad) && edad < 2) { pot = 1;''')
rep("const dec = ctDecide(zona, sev, edadA), farm", "const dec = ctDecide(zona, sev, edad), farm")
rep('''ftuNota(8) === "" && ftuNota(30) === "";
          }],''', '''ftuNota(8) === "" && ftuNota(30) === "" &&
              ctDecide("tronco_ext", "moderada", NaN).pot === 1 && ctDecide("tronco_ext", "moderada", NaN).notas.some((x) => x.indexOf("capture la edad para considerar mometasona") !== -1) &&
              buildProtocolData("ctop", { edad: NaN, peso: 20, tfg: 90, ct: { zona: "tronco_ext", sev: "moderada", regs: ["tronco_ant"] } }).items[0].key === "hidrocortisona_topica";
          }],''')
save(p, h)
print("derma fix1 OK")
