# -*- coding: utf-8 -*-
"""Símbolo de Resident Assist: la «R de Esculapio».

La vara es el asta de la R. La serpiente dibuja el ojal, cruza por DELANTE de la vara, da la vuelta, regresa por DETRÁS
y termina en la pierna. Es la vara de Esculapio y es la inicial de la marca.

Construcción: solo círculos y rectas en un lienzo de 512, un solo grosor (w) y un solo aire (g) en todos los cruces.
Los contornos llevan los cortes de verdad (sin máscaras): funciona en un color, sobre foto, en sello, bordado o grabado.
"""
import math

# «normal»: 40 px o más. «chica»: 16–32 px (trazo más grueso y cortes más abiertos para que no se cierren).
MEDIDAS = {
    "normal": dict(x=195, w=44, g=13, arriba=96, abajo=416, top=137, r=56, bx=268, lx=140, xs=212, R=104, fi=50, py=402),
    "chica": dict(x=186, w=58, g=20, arriba=84, abajo=428, top=122, r=58, bx=262, lx=128, xs=206, R=104, fi=50, py=399),
}


def _n(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class _D:
    """Acumula el atributo d aplicando escala y traslado."""
    def __init__(self, k=1.0, dx=0.0, dy=0.0):
        self.k, self.dx, self.dy, self.o = k, dx, dy, []

    def p(self, x, y):
        return _n(x * self.k + self.dx) + " " + _n(y * self.k + self.dy)

    def M(self, x, y): self.o.append("M" + self.p(x, y)); return self
    def L(self, x, y): self.o.append("L" + self.p(x, y)); return self
    def A(self, r, largo, giro, x, y):
        r = _n(r * self.k); self.o.append("A%s %s 0 %d %d %s" % (r, r, largo, giro, self.p(x, y))); return self
    def Z(self): self.o.append("Z"); return self
    def __str__(self): return "".join(self.o)


def trazos(optica="normal", k=1.0, dx=0.0, dy=0.0):
    """(d de la vara, d de la serpiente) en el lienzo de 512 (o escalado con k, dx, dy)."""
    m = MEDIDAS[optica]
    x, w, g, top, r, bx = m["x"], m["w"], m["g"], m["top"], m["r"], m["bx"]
    h = w / 2.0
    cint = top + 2 * r                    # eje de la cintura
    rl = (w + g) / 2.0                    # radio del lazo: deja exactamente «g» de aire entre la cintura y el regreso
    regreso = cint + w + g                # eje del regreso, por detrás de la vara
    izq, der = x - h - g, x + h + g       # orillas del corte vertical alrededor de la vara
    cxl, cyl = m["lx"] + rl, cint + rl    # centro del lazo
    vara = _D(k, dx, dy)
    vara.M(x - h, cint - h - g).L(x - h, m["arriba"] + h).A(h, 0, 1, x + h, m["arriba"] + h).L(x + h, cint - h - g).Z()
    vara.M(x - h, cint + h + g).L(x - h, m["abajo"] - h).A(h, 0, 0, x + h, m["abajo"] - h).L(x + h, cint + h + g).Z()
    # serpiente, tramo de arriba: ojal + cintura + lazo
    Rl = rl + h
    yh = cyl + math.sqrt(Rl * Rl - (izq - cxl) ** 2)
    s = _D(k, dx, dy)
    s.M(der, top - h).L(bx, top - h).A(r + h, 0, 1, bx, cint + h).L(izq, cint + h).L(izq, yh)
    s.A(Rl, 1 if izq > cxl else 0, 1, cxl, cint - h).L(bx, cint - h).A(r - h, 0, 0, bx, top + h).L(der, top + h).Z()
    # serpiente, tramo de abajo: la pierna (arco + recta, tangentes)
    R, fi, xs = m["R"], math.radians(m["fi"]), m["xs"]
    cy = regreso + R
    ex, ey = xs + R * math.sin(fi), cy - R * math.cos(fi)
    largo = (m["py"] - ey) / math.sin(fi)
    t, n = (math.cos(fi), math.sin(fi)), (math.sin(fi), -math.cos(fi))
    fx, fy = ex + t[0] * largo, ey + t[1] * largo
    yt = cy - math.sqrt((R + h) ** 2 - (der - xs) ** 2)
    yb = cy - math.sqrt((R - h) ** 2 - (der - xs) ** 2)
    s.M(der, yt).A(R + h, 0, 1, ex + n[0] * h, ey + n[1] * h).L(fx + n[0] * h, fy + n[1] * h)
    s.A(h, 0, 1, fx - n[0] * h, fy - n[1] * h).L(ex - n[0] * h, ey - n[1] * h).A(R - h, 0, 0, der, yb).Z()
    return str(vara), str(s)


def caja(optica="normal"):
    """Caja del símbolo en 512: (x0, y0, x1, y1)."""
    m = MEDIDAS[optica]
    h = m["w"] / 2.0
    cint = m["top"] + 2 * m["r"]; regreso = cint + m["w"] + m["g"]
    fi = math.radians(m["fi"]); R = m["R"]
    ex, ey = m["xs"] + R * math.sin(fi), regreso + R - R * math.cos(fi)
    fx = ex + math.cos(fi) * (m["py"] - ey) / math.sin(fi)
    return m["lx"] - h, m["arriba"], max(m["bx"] + m["r"] + h, fx + h), max(m["abajo"], m["py"] + h)


if __name__ == "__main__":
    for o in MEDIDAS:
        v, s = trazos(o)
        x0, y0, x1, y1 = caja(o)
        print(o, "caja", [round(c, 1) for c in (x0, y0, x1, y1)], "centro", round((x0 + x1) / 2, 1), round((y0 + y1) / 2, 1), "·", len(v), "+", len(s), "caracteres")
