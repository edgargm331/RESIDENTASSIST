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
"""Urg v1.7 fix1: texto de adrenalina en mL sale de las mismas variables de dosis."""
p = root / "apps" / "urg" / "index.html"
h = load(p)
def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"urg fix1: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)
rep('(epiMinMg + "–" + epiMg + " mg (0.3–0.5 mL)")', '((epiMinMg === epiMg ? epiMg : epiMinMg + "–" + epiMg) + " mg (" + (epiMinMg === epiMg ? epiMg : epiMinMg + "–" + epiMg) + " mL)")')
rep('''      ok59 = a40a === 0.3 && a40b === 0.4 && a60 === 0.5 && a20 === 0.2;
      d59 = "40 kg/10 a " + a40a''', '''      var t55 = calcAnaPure(55, "adulto", false, false, 10).steps[0];
      var okT55 = t55.indexOf("0.3 mg (0.3 mL)") !== -1 && t55.indexOf("0.5") === -1;
      ok59 = a40a === 0.3 && a40b === 0.4 && a60 === 0.5 && a20 === 0.2 && okT55;
      d59 = "55 kg/10 a texto " + (okT55 ? "0.3 mL" : "incorrecto") + ", 40 kg/10 a " + a40a''')
rep("20 kg sin edad = 0.2)\", ok59", "20 kg sin edad = 0.2; 55 kg/10 a dice 0.3 mL y no 0.5)\", ok59")
save(p, h)
print("urg fix1 OK")
