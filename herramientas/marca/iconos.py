# -*- coding: utf-8 -*-
"""Familia de íconos de Resident Assist (Hub + 21 apps).

Reglas (docs/MARCA.md):
  · Lienzo de 512, zona viva de ~300. Un solo grosor (S). Extremos y esquinas redondos.
  · Trazo en un color y UNA sola pieza de acento: el oro señala lo que importa.
  · El acento pasa por delante y siempre deja el mismo aire (G) al cruzar el trazo, igual que la serpiente y la vara del símbolo.
  · Fondo por familia: guardia = tinta · estudio = papel · consultorio = oro.
Los cortes son geometría real (skia-pathops), así que cada ícono son dos contornos: trazo y acento.
"""
import math
import pathops
from pathops import Path, PathOp, LineCap, LineJoin
from fontTools.svgLib.path import parse_path

S = 34      # grosor
G = 13      # aire
E = 8.0     # se calcula 8 veces más grande para que las curvas queden finas

_ESC = [1.0]  # escala del dibujo alrededor del centro; el grosor y el aire NO se escalan

FAMILIAS = {
    "guardia": dict(fondo=("#1A1917", "#0C0C0D"), trazo="#F3EFE6", acento="#D6A540"),
    "estudio": dict(fondo=("#FBF8F1", "#EFE8DA"), trazo="#171614", acento="#B8862D"),
    "consultorio": dict(fondo=("#E2B658", "#CE9A34"), trazo="#171306", acento="#FFFCF5"),
}


class _P:
    """Pluma que dibuja un atributo d de SVG en un pathops.Path escalado."""
    def __init__(self): self.p = Path(); self._pen = self.p.getPen(allow_open_paths=True)
    def _e(self, q): return ((256 + (q[0] - 256) * _ESC[0]) * E, (256 + (q[1] - 256) * _ESC[0]) * E)
    def moveTo(self, a): self._pen.moveTo(self._e(a))
    def lineTo(self, a): self._pen.lineTo(self._e(a))
    def curveTo(self, *a): self._pen.curveTo(*[self._e(q) for q in a])
    def qCurveTo(self, *a): self._pen.qCurveTo(*[self._e(q) for q in a])
    def closePath(self): self._pen.closePath()
    def endPath(self): self._pen.endPath()


def _ruta(d):
    pl = _P(); parse_path(d, pl); return pl.p


def _limpia(p):
    p.convertConicsToQuads(0.25); p.simplify(fix_winding=True); return p


def linea(d, w=S, tapa="r"):
    p = _ruta(d)
    p.stroke(w * E, LineCap.ROUND_CAP if tapa == "r" else LineCap.BUTT_CAP, LineJoin.ROUND_JOIN, 4)
    return _limpia(p)


def lleno(d, redondeo=0):
    """Superficie; `redondeo` suaviza las esquinas (radio) sumando un trazo redondo."""
    p = _limpia(_ruta(d))
    if redondeo:
        q = _ruta(d); q.stroke(redondeo * 2 * E, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN, 4); _limpia(q)
        p = pathops.op(p, q, PathOp.UNION)
    return p


def disco(cx, cy, r):
    return lleno("M%g %gA%g %g 0 1 1 %g %gA%g %g 0 1 1 %g %gZ" % (cx - r, cy, r, r, cx + r, cy, r, r, cx - r, cy))


def une(*ps):
    ps = [p for p in ps if p is not None]
    r = ps[0]
    for p in ps[1:]:
        r = pathops.op(r, p, PathOp.UNION)
    return r


def resta(a, b): return pathops.op(a, b, PathOp.DIFFERENCE)
def corta(a, b): return pathops.op(a, b, PathOp.INTERSECTION)


def halo(p, g=G):
    q = Path(p); q.stroke(g * 2 * E, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN, 4); _limpia(q)
    return pathops.op(p, q, PathOp.UNION)


def gira(d_puntos, ang, cx=256, cy=256):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in d_puntos]


def _n(v):
    s = ("%.1f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def a_svg(p, k=1.0, dx=0.0, dy=0.0):
    out = []
    f = lambda q: _n(q[0] / E * k + dx) + " " + _n(q[1] / E * k + dy)
    for v, pts in p.segments:
        if v == "moveTo": out.append("M" + f(pts[0]))
        elif v == "lineTo": out.append("L" + f(pts[0]))
        elif v == "curveTo": out.append("C" + " ".join(f(q) for q in pts))
        elif v == "qCurveTo":
            pts = list(pts)
            for i in range(len(pts) - 1):
                c = pts[i]
                fin = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
                out.append("Q" + f(c) + " " + f(fin))
        elif v == "closePath": out.append("Z")
    return "".join(out)


def cajap(*ps):
    bs = [p.bounds for p in ps]
    return tuple(c / E for c in (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)))


# ---------------------------------------------------------------- los 21 dibujos: devuelven (trazo, acento)
def mg():      # estetoscopio; la membrana es el acento
    t = une(linea("M168 112H146V190A68 68 0 0 0 282 190V112H260"), linea("M214 258V314A72 72 0 0 0 358 314V304"))
    return t, disco(358, 238, 38)

def gyo():     # útero con sus trompas; los ovarios son el acento y la cavidad es el corte
    cuerpo = lleno("M188 154H324C322 224 279 262 279 326V386H233V326C233 262 190 224 188 154Z", 17)
    cavidad = une(linea("M212 190H300", 13), linea("M256 190V350", 13))
    trompas = une(linea("M188 154C146 154 114 182 114 236"), linea("M324 154C366 154 398 182 398 236"))
    return resta(une(cuerpo, trompas), cavidad), une(disco(114, 304, 36), disco(398, 304, 36))

def mi():      # pulmones; la tráquea es el acento
    izq = linea("M214 214C166 214 116 288 110 362C107 398 136 406 166 394C198 381 214 368 214 334Z")
    der = linea("M298 214C346 214 396 288 402 362C405 398 376 406 346 394C314 381 298 368 298 334Z")
    return une(izq, der), linea("M256 116V262")

def pedi():    # osito
    cara = linea("M144 276A112 112 0 1 1 368 276A112 112 0 1 1 144 276Z")
    fuera = halo(disco(256, 276, 129))
    orejas = resta(une(linea("M118 164A40 40 0 1 1 198 164A40 40 0 1 1 118 164Z"), linea("M314 164A40 40 0 1 1 394 164A40 40 0 1 1 314 164Z")), fuera)
    ojos = une(disco(212, 262, 16), disco(300, 262, 16))
    return une(cara, orejas, ojos), lleno("M226 312C226 296 240 290 256 290C272 290 286 296 286 312C286 328 270 340 256 340C242 340 226 328 226 312Z")

def cx():      # bisturí; la hoja es el acento
    L = lambda x, y: "%g %g" % gira([(x, y)], -45)[0]
    mango = linea("M%sL%s" % (L(-196, 0), L(-30, 0)), 44)
    hoja = lleno("M%sL%sC%s %s %sL%sC%s %s %sZ" % (L(10, -20), L(212, -20), L(204, 6), L(176, 32), L(132, 32), L(72, 32), L(48, 32), L(40, 20), L(10, 20)), 5)
    hoja = resta(hoja, linea("M%sL%s" % (L(42, 3), L(92, 3)), 13))
    return mango, hoja

def psiq():    # psi; el asta pasa por delante
    asta = linea("M256 108V404")
    return resta(linea("M130 134V206A126 126 0 0 0 382 206V134"), halo(asta)), asta

def urg():     # torreta; la luz es el acento
    t = une(linea("M150 330V254A106 106 0 0 1 362 254V330"), linea("M118 390H394"))
    return t, une(linea("M256 92V72"), linea("M130 132L114 116"), linea("M382 132L398 116"), disco(256, 272, 36))

def geri():    # árbol: años y raíz; el tronco es el acento
    copa = linea("M132 220A124 124 0 1 1 380 220A124 124 0 1 1 132 220Z")
    tronco = une(linea("M256 190V412"), linea("M256 304L196 244"), linea("M256 262L306 212"))
    return resta(copa, halo(tronco)), tronco

def orl():     # oreja; el conducto auditivo es el acento
    t = une(linea("M152 226C152 150 200 104 266 104C334 104 376 152 376 212C376 264 340 286 322 316C304 346 306 406 246 406C204 406 182 376 182 342"),
            linea("M218 226C218 194 238 172 268 172C296 172 312 194 308 220"))
    return t, disco(254, 284, 34)

def oftalmo():  # ojo; el iris es el acento
    t = linea("M92 256C136 178 194 146 256 146C318 146 376 178 420 256C376 334 318 366 256 366C194 366 136 334 92 256Z")
    return t, resta(disco(256, 256, 58), disco(256, 256, 21))

def radio():   # placa de tórax; la columna es el acento
    marco = linea("M164 108H348A56 56 0 0 1 404 164V348A56 56 0 0 1 348 404H164A56 56 0 0 1 108 348V164A56 56 0 0 1 164 108Z")
    cost = une(*[linea("M%g %gC%g %g %g %g %g %g" % (256 + s * 42, y, 256 + s * 70, y - 3, 256 + s * 90, y + 4, 256 + s * 98, y + 22), 22) for y in (190, 246, 302) for s in (-1, 1)])
    return une(marco, cost), linea("M256 182V334", 32)

def derma():   # epidermis que se hunde en el folículo; el pelo es el acento
    piel = linea("M100 216H176C200 216 208 230 208 252V316A48 48 0 0 0 304 316V252C304 230 312 216 336 216H412")
    base = linea("M100 404H412")
    pelo = une(linea("M300 96C268 134 256 178 256 244V306", 30), disco(256, 312, 21))
    return une(piel, base), pelo

def uci():     # trazo del monitor; el punto que avanza es el acento
    return linea("M96 268H170L212 142L276 384L318 268H326"), disco(394, 268, 38)

def anest():   # jeringa; la dosis es el acento
    t = une(linea("M196 96H316"), linea("M256 96V150"), linea("M200 158H312V318A26 26 0 0 1 286 344H226A26 26 0 0 1 200 318Z"), linea("M256 350V412", 26))
    return t, linea("M256 232V296", 52)

def tyo():     # hueso con placa: osteosíntesis
    u = lambda x, y: gira([(x, y)], 45)[0]
    q = lambda x, y: "%g %g" % u(x, y)
    hueso = linea("M%sL%s" % (q(-128, 0), q(128, 0)), 84, "b")
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = u(sx * 146, sy * 45); hueso = une(hueso, disco(c[0], c[1], 52))
    entera = linea("M%sL%s" % (q(-62, 0), q(62, 0)), 32)
    placa = resta(entera, une(*[disco(*u(x, 0), 7.5) for x in (-54, 0, 54)]))
    return resta(hueso, halo(entera)), placa

def receta():  # Rx
    r = une(linea("M158 396V116H246A72 72 0 0 1 246 260H158"), linea("M226 260L370 404"))
    x = linea("M374 284L258 404")
    return resta(r, halo(x)), x

def ritmo():   # reloj con el rol: un cuarto es la guardia
    def arco(a0, a1, r=128):
        p = lambda a: (256 + r * math.cos(math.radians(a)), 256 + r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1) = p(a0), p(a1)
        return "M%g %gA%g %g 0 0 1 %g %g" % (x0, y0, r, r, x1, y1)
    t = une(*[linea(arco(a + 12.5, a + 77.5), 42) for a in (0, 90, 180)], linea("M256 192V256L298 282"))
    return t, linea(arco(-77.5, -12.5), 42)

def study():   # libro abierto; el separador es el acento
    libro = linea("M256 172C222 146 172 134 108 138V360C172 356 222 368 256 394C290 368 340 356 404 360V138C340 134 290 146 256 172Z")
    lomo = linea("M256 172V394")
    return resta(libro, halo(lomo)), lomo

def enarm():   # hoja de examen; la palomita es el acento
    hoja = linea("M170 104H342A40 40 0 0 1 382 144V368A40 40 0 0 1 342 408H170A40 40 0 0 1 130 368V144A40 40 0 0 1 170 104Z")
    r = une(linea("M200 180H312", 28), linea("M200 238H252", 28))
    ok = linea("M238 294L290 346L418 212", 40)
    return resta(une(hoja, r), halo(ok)), ok

def usmle():   # los Steps
    return linea("M104 398V322H204V246H304V170H404V398Z"), disco(352, 98, 34)

def mir():     # diana: apuntar bien, porque el error resta
    return une(linea("M124 256A132 132 0 1 1 388 256A132 132 0 1 1 124 256Z"), linea("M190 256A66 66 0 1 1 322 256A66 66 0 1 1 190 256Z", 28)), disco(256, 256, 30)


APPS = {  # id: (dibujo, familia, nombre)
    "mg": (mg, "guardia", "MG Assist"), "gyo": (gyo, "guardia", "GyO Assist"), "mi": (mi, "guardia", "MI Assist"),
    "pedi": (pedi, "guardia", "Pedi Assist"), "cx": (cx, "guardia", "Cx Assist"), "tyo": (tyo, "guardia", "TyO Assist"),
    "urg": (urg, "guardia", "Urg Assist"), "anest": (anest, "guardia", "Anest Assist"), "uci": (uci, "guardia", "UCI Assist"),
    "psiq": (psiq, "guardia", "Psiq Assist"), "geri": (geri, "guardia", "Geri Assist"), "orl": (orl, "guardia", "ORL Assist"),
    "oftalmo": (oftalmo, "guardia", "Oftalmo Assist"), "radio": (radio, "guardia", "Radio Assist"), "derma": (derma, "guardia", "Derma Assist"),
    "study": (study, "estudio", "Resident Study"), "enarm": (enarm, "estudio", "ENARM Assist"), "usmle": (usmle, "estudio", "USMLE Assist"),
    "mir": (mir, "estudio", "MIR Assist"), "receta": (receta, "consultorio", "Recetario"), "ritmo": (ritmo, "consultorio", "Ritmo"),
}
VIVA = 300.0  # lado mayor del dibujo dentro del lienzo


def piezas(app, viva=VIVA):
    """Dibuja a la escala justa para que el lado mayor mida `viva` sin cambiar el grosor ni el aire."""
    esc = 1.0
    for _ in range(6):
        _ESC[0] = esc
        t, a = APPS[app][0]()
        x0, y0, x1, y1 = cajap(t, a)
        lado = max(x1 - x0, y1 - y0)
        if abs(lado - viva) < 0.3: break
        esc *= (viva - S) / (lado - S)
    _ESC[0] = 1.0
    return t, a, (x0, y0, x1, y1)


def dibujo(app, viva=VIVA):
    """(d del trazo, d del acento) centrados en el lienzo."""
    t, a, (x0, y0, x1, y1) = piezas(app, viva)
    dx, dy = 256 - (x0 + x1) / 2, 256 - (y0 + y1) / 2
    return a_svg(t, 1, dx, dy), a_svg(a, 1, dx, dy)


def svg_app(app, rx=112, idp="f"):
    t, a = dibujo(app); f = FAMILIAS[APPS[app][1]]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            '<rect width="512" height="512"%s fill="url(#%s)"/><path fill="%s" d="%s"/><path fill="%s" d="%s"/></svg>\n') % (idp, f["fondo"][0], f["fondo"][1], (' rx="%g"' % rx) if rx else "", idp, f["trazo"], t, f["acento"], a)


if __name__ == "__main__":
    import sys, os
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for a in APPS:
        s = svg_app(a); open(os.path.join(out, a + ".svg"), "w", encoding="utf-8", newline="\n").write(s)
        print(a, len(s), end=" · ")
    print()
