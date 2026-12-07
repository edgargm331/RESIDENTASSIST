# Cx v1.15 fix1: cita del tramadol > 75 años.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, ROOT
H = os.path.join(ROOT, "apps", "cx", "index.html")
s = rd(H)
s = rep(s, "máximo 300 mg/día (Beers 2023).", "máximo 300 mg/día (ficha técnica; Beers 2023).")
wr(H, s); print("ok cx")
