# -*- coding: utf-8 -*-
"""Texto a contornos con las tipografías de la marca (Crimson Pro y Commissioner, OFL), con el interletraje de la fuente."""
import io, os
from functools import lru_cache
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FUENTES = {"crimson": "fonts/crimson-pro.woff2", "commissioner": "fonts/commissioner.woff2"}


@lru_cache(maxsize=None)
def _fuente(nombre, peso):
    t = TTFont(os.path.join(RAIZ, FUENTES[nombre]))
    ejes = {a.axisTag: a.defaultValue for a in t["fvar"].axes}
    ejes["wght"] = peso
    t = instancer.instantiateVariableFont(t, ejes)
    t.flavor = None
    b = io.BytesIO(); t.save(b)
    f = hb.Font(hb.Face(b.getvalue()))
    return t, f


def _num(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def texto(s, fuente="crimson", peso=600, cuerpo=100.0, x=0.0, y=0.0, tracking=0.0, palabra=None):
    """Contornos de `s`: devuelve dict(d, ancho, x0, y0, x1, y1). `tracking` en em; `palabra` = ancho del espacio en em."""
    t, f = _fuente(fuente, peso)
    upm = t["head"].unitsPerEm
    k = cuerpo / upm
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": False})
    gs = t.getGlyphSet(); orden = t.getGlyphOrder()
    pen = SVGPathPen(gs, ntos=_num); caja = BoundsPen(gs)
    cx = x; n = len(buf.glyph_infos)
    for i, (inf, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        g = orden[inf.codepoint]
        m = (k, 0, 0, -k, cx + pos.x_offset * k, y - pos.y_offset * k)
        gs[g].draw(TransformPen(pen, m)); gs[g].draw(TransformPen(caja, m))
        av = pos.x_advance * k
        if palabra is not None and s[inf.cluster] == " ":
            av = palabra * cuerpo
        cx += av + (tracking * cuerpo if i < n - 1 else 0)
    b = caja.bounds or (x, y, x, y)
    return dict(d=pen.getCommands(), ancho=cx - x, x0=b[0], y0=b[1], x1=b[2], y1=b[3])


def altura(fuente="crimson", peso=600, cuerpo=100.0, letra="H"):
    r = texto(letra, fuente, peso, cuerpo)
    return r["y1"] - r["y0"]
