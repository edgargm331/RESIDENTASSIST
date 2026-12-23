# -*- coding: utf-8 -*-
"""Logotipos de Resident Assist: símbolo, nombre y conjuntos (horizontal, apilado y con lema).
  python logos.py <carpeta>   escribe los SVG
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from simbolo import trazos, caja
from letras import texto, altura

TINTA, PAPEL, MARFIL, ORO, ORO_PAPEL = "#141312", "#F6F3EE", "#F3EFE6", "#D6A540", "#B07E22"
PESO, TRACK, PALABRA = 600, -0.016, 0.21
LEMA = "Tu compañero de estudio y guardia"

# versión: (vara, serpiente, nombre, lema)
VERSIONES = {
    "oscuro": (MARFIL, ORO, MARFIL, "#B9B2A6"),      # sobre fondos oscuros
    "claro": (TINTA, ORO_PAPEL, TINTA, "#6B6459"),   # sobre fondos claros
    "blanco": ("#FFFFFF",) * 4,                      # un color
    "negro": ("#000000",) * 4,
}


def _svg(w, h, cuerpo, titulo):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g" role="img" aria-label="%s">%s</svg>\n' % (round(w, 2), round(h, 2), titulo, cuerpo))


def _p(d, c): return '<path fill="%s" d="%s"/>' % (c, d)


def simbolo(v="oscuro", optica="normal", aire=0.0):
    a, g, _, _ = VERSIONES[v]
    x0, y0, x1, y1 = caja(optica); m = aire * (y1 - y0)
    d1, d2 = trazos(optica, 1, m - x0, m - y0)
    return _svg(x1 - x0 + 2 * m, y1 - y0 + 2 * m, _p(d1, a) + _p(d2, g), "Resident Assist")


def horizontal(v="oscuro", lema=False, cuerpo=100.0, rel=1.9):
    a, g, n, l = VERSIONES[v]
    H = altura("crimson", PESO, cuerpo)
    x0, y0, x1, y1 = caja("normal"); k = rel * H / (y1 - y0)
    alto = (y1 - y0) * k
    w = texto("Resident Assist", "crimson", PESO, cuerpo, 0, 0, TRACK, PALABRA)
    xt = (x1 - x0) * k + 0.29 * cuerpo - w["x0"]
    base = alto / 2 + H / 2 - (0.165 * cuerpo if lema else 0)
    w = texto("Resident Assist", "crimson", PESO, cuerpo, xt, base, TRACK, PALABRA)
    d1, d2 = trazos("normal", k, -x0 * k, -y0 * k)
    c = _p(d1, a) + _p(d2, g) + _p(w["d"], n); ancho = w["x1"]; alto_t = alto
    if lema:
        t = texto(LEMA, "commissioner", 500, cuerpo * 0.262, w["x0"], base + 0.42 * cuerpo, 0.006)
        t = texto(LEMA, "commissioner", 500, cuerpo * 0.262, w["x0"] + (w["x0"] - t["x0"]), base + 0.42 * cuerpo, 0.006)
        c += _p(t["d"], l); alto_t = max(alto, t["y1"])
    return _svg(ancho, alto_t, c, "Resident Assist" + (" · " + LEMA if lema else ""))


def apilado(v="oscuro", cuerpo=100.0, rel=2.7):
    a, g, n, _ = VERSIONES[v]
    H = altura("crimson", PESO, cuerpo)
    x0, y0, x1, y1 = caja("normal"); k = rel * H / (y1 - y0)
    w = texto("Resident Assist", "crimson", PESO, cuerpo, 0, 0, TRACK, PALABRA)
    ancho = w["x1"] - w["x0"]
    base = (y1 - y0) * k + 0.42 * cuerpo + H
    w = texto("Resident Assist", "crimson", PESO, cuerpo, -w["x0"], base, TRACK, PALABRA)
    d1, d2 = trazos("normal", k, (ancho - (x1 - x0) * k) / 2 - x0 * k + 0.02 * cuerpo, -y0 * k)
    return _svg(ancho, w["y1"], _p(d1, a) + _p(d2, g) + _p(w["d"], n), "Resident Assist")


def nombre(v="oscuro", cuerpo=100.0):
    n = VERSIONES[v][2]
    w = texto("Resident Assist", "crimson", PESO, cuerpo, 0, 0, TRACK, PALABRA)
    w = texto("Resident Assist", "crimson", PESO, cuerpo, -w["x0"], -w["y0"], TRACK, PALABRA)
    return _svg(w["x1"], w["y1"], _p(w["d"], n), "Resident Assist")


def icono(rx=112, escala=1.0, optica="normal", fondo=("#1A1917", "#0C0C0D"), idp="f"):
    """Ficha del Hub: el símbolo sobre tinta. rx=0 para iPhone y Android (ellos recortan)."""
    x0, y0, x1, y1 = caja(optica)
    k = escala * (1.0 if optica == "normal" else 1.0)
    dx, dy = 256 - (x0 + x1) / 2 * k - 2, 256 - (y0 + y1) / 2 * k   # -2: compensación óptica del lazo
    d1, d2 = trazos(optica, k, dx, dy)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            '<rect width="512" height="512"%s fill="url(#%s)"/>%s%s</svg>\n') % (idp, fondo[0], fondo[1], (' rx="%g"' % rx) if rx else "", idp, _p(d1, MARFIL), _p(d2, ORO))


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    def w(n, s): open(os.path.join(out, n), "w", encoding="utf-8", newline="\n").write(s)
    for v in VERSIONES:
        w("simbolo-%s.svg" % v, simbolo(v)); w("horizontal-%s.svg" % v, horizontal(v)); w("apilado-%s.svg" % v, apilado(v)); w("nombre-%s.svg" % v, nombre(v))
        w("horizontal-lema-%s.svg" % v, horizontal(v, True))
    w("icono.svg", icono()); w("icono-chico.svg", icono(optica="chica"))
    print(len(os.listdir(out)), "logos en", out)
