# Pedi Assist v1.18 fix1: la alerta de hipoglucemia indica con que peso y edad (de Recetas) calculo. Sin cambio de contador (69).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, add_test

H = os.path.join(ROOT, "apps", "pedi", "index.html")
s = rd(H)

a = "      function hipoD10Texto(peso, ageMonths) {\n"
fn = '''      function hipoD10Nota(peso, ageMonths) {
        const p = Number.isFinite(peso) && peso > 0 ? (Math.round(peso * 10) / 10) + " kg" : "sin peso";
        const e = Number.isFinite(ageMonths) && ageMonths >= 0 ? (Math.round(ageMonths * 10) / 10) + " meses" : "sin edad";
        return " (calculado con " + p + " y " + e + " de Recetas; verifique)";
      }
'''
s = rep(s, eol(s, a), eol(s, fn + a))
s = rep(s, 'bolo IV inmediato: " + hipoD10Texto(parseFloat($("rx-peso").value), ageToMonths($("rx-edad").value, $("rx-euni").value)));',
        'bolo IV inmediato: " + (function () { const pp = parseFloat($("rx-peso").value), am = ageToMonths($("rx-edad").value, $("rx-euni").value); return hipoD10Texto(pp, am) + hipoD10Nota(pp, am); })());')
s = rep(s, '&& hipoD10Texto(NaN, 6).indexOf(" mL)") < 0;',
        '&& hipoD10Texto(NaN, 6).indexOf(" mL)") < 0 && hipoD10Nota(12, 24) === " (calculado con 12 kg y 24 meses de Recetas; verifique)" && hipoD10Nota(NaN, NaN).indexOf("sin peso y sin edad") >= 0;')
wr(H, s)
print("ok")
