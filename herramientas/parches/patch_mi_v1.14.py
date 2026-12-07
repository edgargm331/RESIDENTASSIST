# MI Assist v1.13 -> v1.14: DECISIONES-MEDICO fila 65 (parte MI), 6 dic 2026.
# Atorvastatina en ERC sin dialisis (TFG < 60): tope 20 mg/dia (KDIGO 2013, igual a la fila 17 de MG) como candado/aviso en la receta.
# MgSO4 IV con TFG < 30: aviso «reducir dosis; no repetir sin Mg serico». Sin claves nuevas de localStorage. 64 -> 65 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "mi", "index.html")
W = os.path.join(ROOT, "apps", "mi", "sw.js")
s = rd(H)


def R(s, a, b, n=1):
    return rep(s, eol(s, a), eol(s, b), n)


s = bump(s, [
    ('MI Assist v1.13 · Tema "Base44"', 'MI Assist v1.14 · Tema "Base44"'),
    ("<strong>MI Assist v1.13</strong>", "<strong>MI Assist v1.14</strong>"),
    ("Ajustes · MI Assist v1.13", "Ajustes · MI Assist v1.14"),
    ('<span class="spec-pill">MI · v1.13</span>', '<span class="spec-pill">MI · v1.14</span>'),
    ('version: "1.13", prefix: "ra_v1_"', 'version: "1.14", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (64 pruebas)", "Autodiagnóstico determinístico (65 pruebas)"),
    ("Ejecutar pruebas (64)", "Ejecutar pruebas (65)"),
    ("& 64 PRUEBAS", "& 65 PRUEBAS"),
    ("// 64 Pruebas Determinísticas", "// 65 Pruebas Determinísticas"),
])

# --- Atorvastatina: tope 20 mg con TFG < 60 (KDIGO 2013) ---
s = R(s,
 'via: "oral", max: 80, teratogen: true },\n        aas:',
 'via: "oral", max: 80, teratogen: true, tfgTope: { tfg: 60, max: 20 } },\n        aas:')
s = R(s,
 '          if (d.avoidK && ctx.hiperK) warns.push("⛔ HIPERKALEMIA: " + d.gen + " eleva K⁺ sérico.");',
 '''          if (d.tfgTope && Number.isFinite(ctx.tfg) && ctx.tfg < d.tfgTope.tfg) {
            warns.push("⚠️ ERC sin diálisis (TFG <" + d.tfgTope.tfg + "): " + d.gen + " máximo " + d.tfgTope.max + " mg/día (KDIGO 2013).");
            if (fx.dailyMg > d.tfgTope.max) warns.push("⛔ Dosis diaria de " + d.gen + " (" + fx.dailyMg + " mg/d) excede el tope con ERC sin diálisis (" + d.tfgTope.max + " mg/d; KDIGO 2013).");
          }
          if (d.avoidK && ctx.hiperK) warns.push("⛔ HIPERKALEMIA: " + d.gen + " eleva K⁺ sérico.");''')
s = R(s,
 'no iniciar con TFG 30–44 (FDA 2016, KDIGO 2022)." : "");',
 'no iniciar con TFG 30–44 (FDA 2016, KDIGO 2022)." : "") + (tfg < 60 && !c.embarazo ? "\\n• Atorvastatina con TFG <60 (ERC sin diálisis): máximo 20 mg/día (KDIGO 2013); la tableta de 40 mg excede el tope, ajustar la dosis." : "");')

# --- MgSO4 IV con TFG < 30 ---
s = R(s,
 '      function calcElec() {',
 '''      /* v1.14 (fila 65): MgSO₄ IV con TFG < 30: reducir dosis y no repetir sin Mg sérico (pura; sin TFG solo recuerda la regla). */
      function mgIvAviso(tfg) {
        return Number.isFinite(tfg) && tfg < 30
          ? "⚠️ TFG <30 mL/min: reducir la dosis de MgSO₄ IV; no repetir sin Mg sérico."
          : "Con TFG <30 mL/min: reducir la dosis de MgSO₄ IV; no repetir sin Mg sérico.";
      }
      function calcElec() {''')
s = R(s, '+ reponer MgSO₄ 2 g IV.");', '+ reponer MgSO₄ 2 g IV.<br>" + mgIvAviso(parseFloat($("rx-tfg").value)));')
s = R(s, '(necesario para corregir hipoK/hipoCa).");', '(necesario para corregir hipoK/hipoCa).<br>" + mgIvAviso(parseFloat($("rx-tfg").value)));')

# --- prueba nueva ---
test = ('          ["v1.14 Fila 65 (KDIGO 2013): atorvastatina con TFG <60 tope 20 mg (40 mg bloquea, 20 mg solo avisa, TFG 75 sin aviso); MgSO₄ IV con TFG <30 avisa «no repetir sin Mg sérico»", () => { '
        'const v = (c, f) => validateReceta([{ key: "atorvastatina", cant: c, freq: 24, dias: 30 }], { tfg: f }); '
        'return v(1, 45).some((w) => w.indexOf("⛔") === 0 && w.indexOf("20 mg") > -1) && v(0.5, 45).length === 1 && v(0.5, 45)[0].indexOf("⚠️") === 0 && v(1, 75).length === 0 '
        '&& mgIvAviso(25).indexOf("⚠️") === 0 && mgIvAviso(25).indexOf("no repetir sin Mg sérico") > -1 && mgIvAviso(60).indexOf("⚠️") === -1; }],\n')
a = eol(s, "        const tests = [\n")
s = rep(s, a, a + eol(s, test))
wr(H, s)

w = rd(W)
w = rep(w, "MI Assist v1.13 (Núcleo", "MI Assist v1.14 (Núcleo")
w = rep(w, 'const CACHE_NAME = "mi-assist-v1.13";', 'const CACHE_NAME = "mi-assist-v1.14";')
wr(W, w)
print("ok mi v1.14 (65 pruebas)")
