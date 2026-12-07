# GyO v1.13 fix1: aviso renal MgSO4 (fila 52 DECISIONES-MEDICO) y cuadro #pree-mg dentro de la tarjeta, junto al resultado.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rep, rd, wr, eol, ROOT
P = os.path.join(ROOT, "apps", "gyo", "index.html")
s = rd(P)

# mover el cuadro
s = rep(s, eol(s, '            <div id="pree-mg" class="alert warn"></div>\n'), "", 1)
s = rep(s, eol(s, '            <div id="pree-res" class="alert"></div>\n'),
        eol(s, '            <div id="pree-res" class="alert"></div>\n            <div id="pree-mg" class="alert warn"></div>\n'), 1)

# texto (HTML)
s = rep(s, 'const base = "con creatinina &gt; 1.1 mg/dL o diuresis &lt; 30 mL/h: mantenimiento 1 g/h o suspender; vigilar reflejo patelar, FR &ge; 12 y Mg sérico si se cuenta con él (ACOG PB 222, 2020). Impregnación sin cambio.";',
        'const base = "impregnación sin cambio. Con creatinina &gt; 1.1 mg/dL o diuresis &lt; 30 mL/h: no subir a 2 g/h (dejar 1 g/h); suspender si no hay reflejo patelar o FR &lt; 12; Mg sérico si se cuenta con él (ACOG PB 222, 2020).";', 1)
s = rep(s, '":</strong> mantenimiento 1 g/h o suspender; vigilar reflejo patelar, FR &ge; 12 y Mg sérico si se cuenta con él (ACOG PB 222, 2020)." };',
        '":</strong> impregnación sin cambio; no subir a 2 g/h (dejar 1 g/h); suspender si no hay reflejo patelar o FR &lt; 12; Mg sérico si se cuenta con él (ACOG PB 222, 2020)." };', 1)
# texto (nota copiada)
s = rep(s, "  - Ajuste renal: con creatinina > 1.1 mg/dL o diuresis < 30 mL/h: mantenimiento 1 g/h o suspender; vigilar reflejo patelar, FR ≥ 12 y Mg sérico si se cuenta con él (ACOG PB 222, 2020).",
        "  - Ajuste renal: impregnación sin cambio. Con creatinina > 1.1 mg/dL o diuresis < 30 mL/h: no subir a 2 g/h (dejar 1 g/h); suspender si no hay reflejo patelar o FR < 12; Mg sérico si se cuenta con él (ACOG PB 222, 2020).", 1)
# prueba
s = rep(s, 'mgRenalAviso(1.5, NaN, false).html.includes("1 g/h o suspender")],',
        'mgRenalAviso(1.5, NaN, false).html.includes("no subir a 2 g/h (dejar 1 g/h)") && mgRenalAviso(1.5, NaN, false).html.includes("impregnación sin cambio") && !mgRenalAviso(0.8, 50, false).html.includes("o suspender") && mgRenalAviso(0.8, 50, false).html.includes("Impregnación sin cambio") || mgRenalAviso(0.8, 50, false).html.includes("impregnación sin cambio")],', 1)
wr(P, s)
print("ok")
