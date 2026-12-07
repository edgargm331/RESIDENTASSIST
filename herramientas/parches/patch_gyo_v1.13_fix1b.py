# GyO v1.13 fix1b: limpia la prueba (precedencia) y capitaliza el aviso base.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rep, rd, wr, ROOT
P = os.path.join(ROOT, "apps", "gyo", "index.html")
s = rd(P)
s = rep(s, 'const base = "impregnación sin cambio. Con', 'const base = "Impregnación sin cambio. Con', 1)
s = rep(s, '&& mgRenalAviso(1.5, NaN, false).html.includes("impregnación sin cambio") && !mgRenalAviso(0.8, 50, false).html.includes("o suspender") && mgRenalAviso(0.8, 50, false).html.includes("Impregnación sin cambio") || mgRenalAviso(0.8, 50, false).html.includes("impregnación sin cambio")],',
        '&& mgRenalAviso(1.5, NaN, false).html.includes("impregnación sin cambio") && mgRenalAviso(0.8, 50, false).html.includes("Impregnación sin cambio") && !mgRenalAviso(0.8, 50, false).html.includes("o suspender;")],', 1)
wr(P, s)
print("ok")
