# -*- coding: utf-8 -*-
"""Vistas previas al compartir (1200x630): general y «Las 5».  python herramientas/marca/compartir.py <carpeta>  -> HTML para rasterizar"""
import base64, io, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); RAIZ = os.path.dirname(os.path.dirname(AQUI))
import iconos, logos
b64 = lambda b: base64.b64encode(b).decode()
svg = lambda s: "data:image/svg+xml;base64," + b64(s.encode("utf-8"))
F = "".join('@font-face{font-family:"%s";src:url(data:font/woff2;base64,%s) format("woff2");font-weight:200 900}' % (n, b64(open(os.path.join(RAIZ, "fonts", a), "rb").read())) for n, a in (("CP", "crimson-pro.woff2"), ("CO", "commissioner.woff2")))
BASE = "<!doctype html><html lang=es-MX><meta charset=utf-8><style>%s*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;position:relative;font-family:CO}h1{font-family:CP;font-weight:600}" % F
ORDEN = ["tyo", "study", "urg", "receta", "pedi", "mg", "enarm", "gyo", "cx", "ritmo", "oftalmo", "mi", "usmle", "psiq", "geri", "uci"]
general = BASE + '''body{background:linear-gradient(180deg,#171614,#0b0b0c);color:#f3efe6}.l{position:absolute;left:72px;top:64px;height:62px}h1{position:absolute;left:72px;top:212px;font-size:92px;line-height:.98;letter-spacing:-.028em}h1 b{color:#d6a540;font-weight:600}
p{position:absolute;left:74px;bottom:62px;font-size:29px;font-weight:500;color:#b9b2a6}.g{position:absolute;left:760px;top:-46px;display:grid;grid-template-columns:repeat(4,132px);gap:26px;transform:rotate(-9deg);transform-origin:0 0;margin-top:96px}.g img{width:132px;height:132px;border-radius:29px;box-shadow:0 0 0 1px rgba(255,255,255,.13)}</style>
<img class=l src="%s"><h1>Tu compañero<br>de estudio<br>y <b>guardia.</b></h1><p>residentassist.app</p><div class=g>%s</div>''' % (svg(logos.horizontal("oscuro")), "".join('<img src="%s">' % svg(iconos.svg_app(a, 112, "f" + a)) for a in ORDEN))
cinco = BASE + '''body{background:#d6a540;color:#17130a}.n{position:absolute;right:-18px;top:-196px;font:600 960px/1 CP;letter-spacing:-.04em;color:#c4922f}.l{position:absolute;left:72px;top:64px;height:56px}h1{position:absolute;left:70px;top:196px;font-size:128px;line-height:.92;letter-spacing:-.032em}p{position:absolute;left:74px;bottom:62px;font-size:32px;font-weight:600}</style>
<div class=n>5</div><img class=l src="%s"><h1>¿Hacemos<br>las 5?</h1><p>Preguntas tipo ENARM. Gratis y sin registro.</p>''' % svg(logos.horizontal("negro"))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for n, h in (("og-residentassist", general), ("og-las-5", cinco)):
    io.open(os.path.join(out, n + ".html"), "w", encoding="utf-8").write(h)
print("2 vistas previas en", out)
