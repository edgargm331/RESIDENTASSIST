# -*- coding: utf-8 -*-
"""Escribe en el repo todos los archivos de la marca (SVG aquí; los PNG los hace rasterizar.cjs con Chrome).
  python herramientas/marca/exportar.py [--trabajo <carpeta para los SVG de paso>]
Salidas: icon.svg y apps/<id>/icon.svg · img/marca/*.svg · img/tyo.svg · <trabajo>/lista.json para rasterizar.cjs
"""
import io, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import iconos, logos

RAIZ = os.environ.get("RA_ROOT") or os.path.dirname(os.path.dirname(AQUI))
TRAB = sys.argv[sys.argv.index("--trabajo") + 1] if "--trabajo" in sys.argv else os.path.join(RAIZ, "..", "ra-marca-trabajo")
VIVA_MASK = 256.0   # Android recorta en círculo: el dibujo cabe dentro del 80 % central


def w(rel, s, base=RAIZ):
    f = os.path.join(base, rel); os.makedirs(os.path.dirname(f), exist_ok=True)
    io.open(f, "w", encoding="utf-8", newline="\n").write(s)


def ficha(app, rx, viva=iconos.VIVA):
    t, a = iconos.dibujo(app, viva); f = iconos.FAMILIAS[iconos.APPS[app][1]]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            '<rect width="512" height="512"%s fill="url(#f)"/><path fill="%s" d="%s"/><path fill="%s" d="%s"/></svg>\n') % (f["fondo"][0], f["fondo"][1], (' rx="%g"' % rx) if rx else "", f["trazo"], t, f["acento"], a)


lista = []
def png(nombre, svg, salida, lado):
    w(nombre + ".svg", svg, TRAB); lista.append(dict(svg=nombre + ".svg", png=salida, lado=lado))


# Hub
w("icon.svg", logos.icono())
png("hub-redondo", logos.icono(), "icon-192.png", 192); png("hub-redondo", logos.icono(), "icon-512.png", 512)
png("hub-lleno", logos.icono(rx=0), "icon-180.png", 180)
png("hub-mask", logos.icono(rx=0, escala=0.84), "icon-maskable-192.png", 192); png("hub-mask", logos.icono(rx=0, escala=0.84), "icon-maskable-512.png", 512)
for n in (16, 32, 48):
    png("hub-chico", logos.icono(optica="chica"), "favicon-%d.png" % n, n)
# 21 apps
for app in iconos.APPS:
    red = ficha(app, 112)
    w("apps/%s/icon.svg" % app, red)
    d = "apps/%s/" % app
    png(app + "-redondo", red, d + "icon-192.png", 192); png(app + "-redondo", red, d + "icon-512.png", 512)
    png(app + "-lleno", ficha(app, 0), d + "icon-180.png", 180)
    m = ficha(app, 0, VIVA_MASK)
    png(app + "-mask", m, d + "icon-maskable-192.png", 192); png(app + "-mask", m, d + "icon-maskable-512.png", 512)
w("img/tyo.svg", ficha("tyo", 112))
# logotipos
for v in ("oscuro", "claro", "blanco", "negro"):
    w("img/marca/simbolo-%s.svg" % v, logos.simbolo(v))
    w("img/marca/logo-%s.svg" % v, logos.horizontal(v))
    w("img/marca/logo-apilado-%s.svg" % v, logos.apilado(v))
for v in ("oscuro", "claro"):
    w("img/marca/logo-lema-%s.svg" % v, logos.horizontal(v, True))
io.open(os.path.join(TRAB, "lista.json"), "w", encoding="utf-8").write(json.dumps(lista, indent=0))
print(len(lista), "PNG por hacer ·", TRAB)
