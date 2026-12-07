# Anest Assist v1.15 (ajuste, misma versión): 70 -> 71 pruebas.
#  1) Fila 70 «sin tercer espacio»: la pérdida quirúrgica (2/4/6 mL/kg/h) ya no suma en la 1.ª hora; queda solo como referencia histórica.
#  2) Protocolo de analgesia: tramadol con los ajustes de la fila 64 (> 75 años máx. 300 mg/día; TFG < 30 c/12 h máx. 200 mg/día).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html")
s = rd(H)

s = rep(s, 'const primeraHora = mantH + (deficitTotal * 0.5) + perdCxH;', 'const primeraHora = mantH + (deficitTotal * 0.5); // v1.15: sin «tercer espacio»; perdCxH queda solo como referencia')
s = rep(s, '<div class="k">1ª Hora (guía clásica, solo referencia)</div><div class="v">${r.primeraHora} mL</div><div class="s">Pérdida Qx: ${r.perdCxH} mL/h</div>',
        '<div class="k">1ª Hora (mantenimiento + 50 % del déficit)</div><div class="v">${r.primeraHora} mL</div><div class="s">Pérdida Qx (referencia, no suma): ${r.perdCxH} mL/h</div>')
s = rep(s, 'Tramadol 50–100 mg IV lento c/8 h (máx. 400 mg/d) o Buprenorfina',
        'Tramadol 50–100 mg IV lento c/8 h (máx. 400 mg/d; > 75 años máx. 300 mg/día; TFG < 30: c/12 h, máx. 200 mg/día) o Buprenorfina')

a = eol(s, "    })());\n    return res;\n")
s = rep(s, a, eol(s, '''    })());
    t("71. v1.15: la 1.ª hora de líquidos no suma pérdida quirúrgica («tercer espacio») y el protocolo de analgesia lleva los ajustes de tramadol", (function () {
      const base = calcLiquidosABL({ peso: 70, horasAyuno: 6, tipoCx: "minima" }), mayor = calcLiquidosABL({ peso: 70, horasAyuno: 6, tipoCx: "mayor" });
      const pAn = ANEST_PROTOCOLS.find((p) => p.id === "p-analgesia");
      const txt = pAn.resumen(70, 66, 56).join(" ");
      return base.primeraHora === 110 + 330 && mayor.primeraHora === base.primeraHora && mayor.perdCxH > base.perdCxH &&
        /> 75 años máx\\. 300 mg\\/día/.test(txt) && /TFG < 30: c\\/12 h, máx\\. 200 mg\\/día/.test(txt);
    })());
    return res;
'''))

s = bump(s, [
    ("Autodiagnóstico (70 pruebas).</p>", "Autodiagnóstico (71 pruebas).</p>"), ('data-gview="tests">Pruebas (70)</button>', 'data-gview="tests">Pruebas (71)</button>'),
    ("· ROL · 70 PRUEBAS", "· ROL · 71 PRUEBAS"), ("DETERMINÍSTICO (70 PRUEBAS)", "DETERMINÍSTICO (71 PRUEBAS)"),
])
wr(H, s)
print("ok anest v1.15 fix1")
