# -*- coding: utf-8 -*-
"""python herramientas/marca/compactar.py <trabajo> <raiz>  Quita el canal alfa donde no hace falta, recomprime y arma favicon.ico."""
import json, os, sys
from PIL import Image
trab, raiz = sys.argv[1:3]
total = 0
for x in json.load(open(os.path.join(trab, "lista.json"), encoding="utf-8")):
    f = os.path.join(raiz, x["png"]); im = Image.open(f)
    if im.mode == "RGBA" and im.getextrema()[3] == (255, 255):
        im = im.convert("RGB")
    im.save(f, optimize=True); total += os.path.getsize(f)
ch = [os.path.join(raiz, "favicon-%d.png" % n) for n in (16, 32, 48)]
ims = [Image.open(c).convert("RGBA") for c in ch]
ims[2].save(os.path.join(raiz, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ims[:2])
for c in ch: os.remove(c)
print("%.0f KB en PNG · favicon.ico %.1f KB" % (total / 1024, os.path.getsize(os.path.join(raiz, "favicon.ico")) / 1024))
