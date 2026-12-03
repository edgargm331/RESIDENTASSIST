#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pedi Assist v1.4 (ajuste, sin subir version): stripForAi ya no corrompe cifras con folios cortos.
Antes borraba el folio en toda la nota («FC 83» con folio «3» quedaba «FC 8»). Ahora:
1) en la linea «Identificacion:» quita solo el segmento « | <folio>»;
2) fuera de esa linea borra el folio solo si tiene >= 4 caracteres y como palabra completa
   (limites no alfanumericos a ambos lados, caracteres especiales escapados).
La prueba nueva se amplia con folio «3» y «FC 83 lpm».
Uso: patch_pedi_v14_folio.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "pedi" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, f"pedi stripForAi: se esperaban {count} y hay {c}: {old[:90]!r}"
    h = h.replace(old, new)


rep(r"""        return String(text == null ? "" : text).split("\n").filter((l) => !/^\s*Elabora:/i.test(l)).map((l) => {
          let had = false;
          folios.forEach((fo) => { if (l.indexOf(fo) !== -1) { had = true; l = l.split(fo).join(""); } });
          if (!had) return l;
          l = l.replace(/\s*\|(?:\s*\|)+/g, " |");
          l = l.replace(/\s+\|\s*$/, "").replace(/^(\s*[^|\n]*:)\s*\|\s*/, "$1 ");
          return l.replace(/(\S)[ \t]{2,}/g, "$1 ").replace(/[ \t]+$/, "");
        }).join("\n");""", r"""        const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
        const AN = "A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ";
        return String(text == null ? "" : text).split("\n").filter((l) => !/^\s*Elabora:/i.test(l)).map((l) => {
          if (!folios.length) return l;
          if (/^\s*Identificación:/i.test(l)) {
            /* línea Identificación: se quita solo el segmento « | <folio> » (no se toca el resto de la línea) */
            const partes = l.split(" | ");
            return partes.filter((seg, i) => i === 0 || folios.indexOf(seg.trim()) === -1).join(" | ");
          }
          let had = false;
          folios.forEach((fo) => {
            if (fo.length < 4) return; /* folios cortos no se borran fuera de Identificación: corromperían cifras (FC 83) */
            const re = new RegExp("(^|[^" + AN + "])" + esc(fo) + "(?![" + AN + "])", "g");
            if (re.test(l)) { had = true; l = l.replace(re, "$1"); }
          });
          if (!had) return l;
          l = l.replace(/\s*\|(?:\s*\|)+/g, " |");
          l = l.replace(/\s+\|\s*$/, "").replace(/^(\s*[^|\n]*:)\s*\|\s*/, "$1 ");
          return l.replace(/(\S)[ \t]{2,}/g, "$1 ").replace(/[ \t]+$/, "");
        }).join("\n");""")

rep(r"""            return s.indexOf("001234") === -1""", r"""            const s3 = stripForAi("Identificación: 40a M | 3 | Alergias: ninguna\nFC 83 lpm, TA 120/80", "3");
            const s4 = stripForAi("cama EXP9876 y EXP98765", "EXP9876");
            return s3.split("\n")[0] === "Identificación: 40a M | Alergias: ninguna" && s3.indexOf("FC 83 lpm") !== -1 && s4 === "cama y EXP98765" && s.indexOf("001234") === -1""")

p.write_text(h, encoding="utf-8")
print("pedi: stripForAi ajustado")
