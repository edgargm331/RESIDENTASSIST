# -*- coding: utf-8 -*-
"""Marca 2.1 · Las dos letras de la marca con los símbolos clínicos que de verdad se usan.

    python herramientas/marca/fuentes.py <carpeta con Commissioner-full.ttf y CrimsonPro-full.ttf>

Google Fonts solo entrega el recorte «latin»: le faltan ≥ ≤ → ₂ ⁺ Δ β ≈ ✓ y las cifras tabulares, y el teléfono los pintaba
con otra letra («≥» sale más de 1,200 veces en las apps). Aquí se recorta la fuente original completa con esos símbolos.
Los originales (OFL, sin nombre reservado) están en github.com/google/fonts: ofl/commissioner y ofl/crimsonpro.
⁺ y ⁻ no existen en ninguna de las dos: se arman con su propio + y −. ✓ y ✗ se dibujan con el grosor de la letra.
"""
import os, sys
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.varLib import instancer
from fontTools import subset

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CLINICOS = "≥≤≈≠±×÷−∞√∑→←↑↓↔µμΔΣΩαβγδεκλπσφω½¼¾⅓⅔%‰′″°ºª" + "₀₁₂₃₄₅₆₇₈₉" + "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻" + "✓✗●■▶"
FUENTES = [("Commissioner-full.ttf", "commissioner.woff2", {"slnt": 0, "FLAR": 0, "VOLM": 0}), ("CrimsonPro-full.ttf", "crimson-pro.woff2", {})]
FUNCIONES = ["kern", "mark", "mkmk", "ccmp", "locl", "liga", "calt", "rvrn", "tnum", "pnum", "lnum", "case", "frac", "numr", "dnom", "sups", "subs", "sinf", "ordn"]


def agrega(f, nombre, uni, glifo, ancho):
    f.setGlyphOrder(f.getGlyphOrder() + [nombre]); f["glyf"].glyphs[nombre] = glifo; f["glyf"].glyphOrder = f.getGlyphOrder()
    glifo.recalcBounds(f["glyf"]); f["hmtx"][nombre] = (int(ancho), int(getattr(glifo, "xMin", 0) or 0)); f["gvar"].variations[nombre] = []
    if "HVAR" in f and f["HVAR"].table.AdvWidthMap: f["HVAR"].table.AdvWidthMap.mapping[nombre] = 0xFFFFFFFF
    for t in f["cmap"].tables:
        if t.isUnicode(): t.cmap[uni] = nombre


def elevado(f, base, nombre, uni, k=0.62):
    """Signo chico y arriba, a la altura de los superíndices de la propia fuente (⁰)."""
    g, gs = f["glyf"], f.getBestCmap(); cero = g[gs[0x2070]]; b = g[gs[base]]
    c = GlyphComponent(); c.glyphName = gs[base]; c.flags = 0x4 | 0x2 | 0x200; c.transform = [[k, 0], [0, k]]
    c.x = round(f["head"].unitsPerEm * 0.012); c.y = round((cero.yMin + cero.yMax) / 2 - k * (b.yMin + b.yMax) / 2)
    n = Glyph(); n.numberOfContours = -1; n.components = [c]
    agrega(f, nombre, uni, n, k * f["hmtx"][gs[base]][0] + 2 * c.x)


def trazo(puntos, w, pluma):
    """Polilínea gruesa con extremos rectos, como contorno."""
    import math
    izq, der = [], []
    for i, (x, y) in enumerate(puntos):
        a = puntos[max(0, i - 1)]; b = puntos[min(len(puntos) - 1, i + 1)]
        if 0 < i < len(puntos) - 1:
            u1 = math.atan2(y - a[1], x - a[0]); u2 = math.atan2(b[1] - y, b[0] - x); m = (u1 + u2) / 2; r = w / 2 / max(.35, math.cos((u2 - u1) / 2))
        else: m = math.atan2(b[1] - a[1], b[0] - a[0]); r = w / 2
        izq.append((x - r * math.sin(m), y + r * math.cos(m))); der.append((x + r * math.sin(m), y - r * math.cos(m)))
    c = [(round(x), round(y)) for x, y in izq + der[::-1]]; pluma.moveTo(c[0]); [pluma.lineTo(p) for p in c[1:]]; pluma.closePath()


def hacer(origen, destino, fijos, carpeta):
    f = TTFont(os.path.join(carpeta, origen)); viejo = TTFont(os.path.join(RAIZ, "fonts", destino)) if os.path.exists(os.path.join(RAIZ, "fonts", destino)) else None
    if fijos: f = instancer.instantiateVariableFont(f, fijos, inplace=False, updateFontNames=False)
    U = f["head"].unitsPerEm; cm = f.getBestCmap()
    v = f["gvar"].variations; f["gvar"].variations = {g: list(v[g]) if g in v else [] for g in f.getGlyphOrder()}  # al fijar ejes se pierden los que no varían
    if 0x207A not in cm: elevado(f, 0x2B, "plussuperior", 0x207A)
    if 0x207B not in cm: elevado(f, 0x2212, "minussuperior", 0x207B)
    for uni, nombre, lineas in ((0x2713, "palomita", [[(.09, .33), (.27, .13), (.63, .62)]]), (0x2717, "tache", [[(.12, .12), (.56, .58)], [(.56, .12), (.12, .58)]])):
        if uni in cm: continue
        p = TTGlyphPen(None); [trazo([(x * U, y * U) for x, y in l], .092 * U, p) for l in lineas]; agrega(f, nombre, uni, p.glyph(), .72 * U if uni == 0x2713 else .68 * U)
    o = subset.Options(); o.layout_features = FUNCIONES; o.flavor = "woff2"; o.hinting = False; o.notdef_outline = True; o.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14, 16, 17, 25]; o.drop_tables += ["DSIG"]
    s = subset.Subsetter(o); base = set(viejo.getBestCmap()) if viejo else set(range(32, 256)); s.populate(unicodes=base | {ord(c) for c in CLINICOS}); s.subset(f)
    if viejo:  # mismas medidas de renglón que antes: nada se mueve en las pantallas
        for t, cs in (("hhea", ("ascent", "descent", "lineGap")), ("OS/2", ("sTypoAscender", "sTypoDescender", "sTypoLineGap", "usWinAscent", "usWinDescent"))):
            for c in cs: setattr(f[t], c, round(getattr(viejo[t], c) * U / viejo["head"].unitsPerEm))
    f.flavor = "woff2"; f.save(os.path.join(RAIZ, "fonts", destino))
    return os.path.getsize(os.path.join(RAIZ, "fonts", destino)), len(f.getBestCmap()), [c for c in CLINICOS if ord(c) not in f.getBestCmap()]


if __name__ == "__main__":
    for o, d, fijos in FUENTES:
        kb, n, faltan = hacer(o, d, fijos, sys.argv[1]); print(d, kb // 1024, "KB", n, "caracteres", "· sin versión propia:", "".join(faltan) or "ninguno")
