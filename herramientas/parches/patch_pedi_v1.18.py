# Pedi Assist v1.17 -> v1.18: DECISIONES-MEDICO fila 75. Alerta de hipoglucemia (labs) con D10 segun edad:
# <1 mes 2 mL/kg (neonatal; cita POR PRECISAR); >=1 mes 5 mL/kg (0.5 g/kg; PALS 2020); sin edad, ambas lineas. 68 -> 69 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump, add_test

H = os.path.join(ROOT, "apps", "pedi", "index.html"); W = os.path.join(ROOT, "apps", "pedi", "sw.js")
s = rd(H)

s = bump(s, [
    ('Pedi Assist v1.17 · Tema "Base44"', 'Pedi Assist v1.18 · Tema "Base44"'),
    ('<span class="pill-pre">PEDI · </span>v1.17</span>', '<span class="pill-pre">PEDI · </span>v1.18</span>'),
    ("<strong>Pedi Assist v1.17</strong>", "<strong>Pedi Assist v1.18</strong>"),
    ("Ajustes · Pedi Assist v1.17", "Ajustes · Pedi Assist v1.18"),
    ('version: "1.17", prefix: "ra_v1_"', 'version: "1.18", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (68 pruebas)", "Autodiagnóstico determinístico (69 pruebas)"),
    ("Ejecutar pruebas (68)", "Ejecutar pruebas (69)"),
    ("& 68 PRUEBAS", "& 69 PRUEBAS"),
    ("// 68 Pruebas Determinísticas", "// 69 Pruebas Determinísticas"),
])

# función pura
anchor = "      function ivuOralBloqueada(ageMonths) { return Number.isFinite(ageMonths) && ageMonths < 3; }\n"
fn = '''      /* Pura (v1.18, fila 75): D10 en hipoglucemia segun edad. <1 mes 2 mL/kg (cita POR PRECISAR); >=1 mes 5 mL/kg (0.5 g/kg; PALS 2020); sin edad, ambas lineas */
      function hipoD10Texto(peso, ageMonths) {
        const ok = Number.isFinite(peso) && peso > 0;
        const ml = (k) => ok ? " = " + Math.round(peso * k * 10) / 10 + " mL" : "";
        const neo = "D10 2 mL/kg" + ml(2) + " (neonatal; cita POR PRECISAR)";
        const lac = "D10 5 mL/kg" + ml(5) + " (0.5 g/kg; PALS 2020)";
        if (!Number.isFinite(ageMonths) || ageMonths < 0) return "Capture la edad. Menor de 1 mes: " + neo + ". Desde 1 mes: " + lac + ".";
        return ageMonths < 1 ? neo : lac;
      }
'''
s = rep(s, eol(s, anchor), eol(s, anchor + fn))

old = 'bolo Dextrosa 10 % 2–5 mL/kg IV inmediato.");'
new = 'bolo IV inmediato: " + hipoD10Texto(parseFloat($("rx-peso").value), ageToMonths($("rx-edad").value, $("rx-euni").value)));'
s = rep(s, old, new)

t = '''          ["v1.18 Fila 75: D10 en hipoglucemia segun edad (recién nacido 3 kg = 6 mL; 2 años 12 kg = 60 mL; sin edad muestra ambas líneas)", () => {
            const rn = hipoD10Texto(3, ageToMonths(10, "d")), n2 = hipoD10Texto(12, ageToMonths(2, "a")), sin = hipoD10Texto(12, NaN);
            return rn.indexOf("D10 2 mL/kg = 6 mL") >= 0 && rn.indexOf("POR PRECISAR") >= 0 && rn.indexOf("5 mL/kg") < 0 && n2.indexOf("D10 5 mL/kg = 60 mL") >= 0 && n2.indexOf("PALS 2020") >= 0 && n2.indexOf("2 mL/kg") < 0 && sin.indexOf("Capture la edad") >= 0 && sin.indexOf("2 mL/kg") >= 0 && sin.indexOf("5 mL/kg") >= 0 && hipoD10Texto(NaN, 6).indexOf(" mL)") < 0;
          }],
'''
s = add_test(s, "        const tests = [\n", t)
wr(H, s)

w = rd(W)
w = rep(w, "Pedi Assist v1.17 (Núcleo", "Pedi Assist v1.18 (Núcleo")
w = rep(w, 'const CACHE_NAME = "pedi-assist-v1.17";', 'const CACHE_NAME = "pedi-assist-v1.18";')
wr(W, w)
print("ok")
