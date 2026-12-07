# GyO Assist v1.13 -> v1.14: DECISIONES-MEDICO fila 64 (tramadol: máx. 400 mg/día, > 75 años 300, TFG < 30 c/12 h máx. 200;
# aviso en lactancia FDA 2017; ketorolaco >= 65 años 15 mg/dosis, máx. 60 mg/día, 5 días) y fila 65 (gentamicina: aviso por TFG y niveles).
# 58 -> 61 pruebas. Claves nuevas de localStorage: ninguna.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT
H = os.path.join(ROOT, "apps", "gyo", "index.html"); W = os.path.join(ROOT, "apps", "gyo", "sw.js")
s = rd(H); CR = "\r\n" in s; s = s.replace("\r\n", "\n")

# edad de la ficha activa en el contexto de receta
s = rep(s, '          tfg: parseFloat($("rx-tfg").value),\n          rh: $("rx-rh").value,',
        '          tfg: parseFloat($("rx-tfg").value),\n          edad: getActiveFicha() ? parseFloat(getActiveFicha().edad) : NaN,\n          rh: $("rx-rh").value,')

# aviso de gentamicina (constante) antes del catálogo
s = rep(s, "      const GYO_DRUGS = {\n",
 '      const GENTA_AVISO = "Gentamicina: ajustar intervalo por TFG y niveles; evitar si TFG < 30 salvo indicación vital.";\n      const GYO_DRUGS = {\n')
s = rep(s, '+ resolución del embarazo.";', '+ resolución del embarazo.\\n• " + GENTA_AVISO;')
s = rep(s, 'independientemente de SDG.";', 'independientemente de SDG. <em>" + GENTA_AVISO + "</em>";')
s = rep(s, 'cristaloides 30 mL/kg si hipotensión/lactato &ge;4 y vigilancia fetal."', 'cristaloides 30 mL/kg si hipotensión/lactato &ge;4 y vigilancia fetal. <em>" + GENTA_AVISO + "</em>"')
s = rep(s, '"• Alergia a betalactámicos: Clindamicina 900 mg IV + Gentamicina 5 mg/kg IV dosis única.\\n"',
        '"• Alergia a betalactámicos: Clindamicina 900 mg IV + Gentamicina 5 mg/kg IV dosis única (" + GENTA_AVISO + ").\\n"')
# tramadol en lactancia (guía de puerperio)
s = rep(s, "(evitar codeína/tramadol rutinarios en lactancia).", "(evitar codeína/tramadol rutinarios en lactancia).\\n• FDA 2017: evitar tramadol en lactancia (metabolizadores ultrarrápidos).")

# función pura de límites de tramadol + validación
s = rep(s, "      function validateReceta(items, ctx) {\n", '''      // Tramadol (fila 64, Beers 2023): máx. 400 mg/día; > 75 años 300; TFG < 30: c/12 h, máx. 200 mg/día. Función pura.
      function tramadolLimite(edad, tfg) {
        if (Number.isFinite(tfg) && tfg < 30) return { max: 200, txt: "TFG < 30 mL/min: cada 12 h, máx. 200 mg/día" };
        if (Number.isFinite(edad) && edad > 75) return { max: 300, txt: "> 75 años: máx. 300 mg/día" };
        return { max: 400, txt: "máx. 400 mg/día" };
      }

      function validateReceta(items, ctx) {
''')
s = rep(s, '          if (d.bl && ctx.alergiaBL) warns.push(',
'''          if (it.key === "tramadol") {
            const lim = tramadolLimite(ctx.edad, ctx.tfg);
            if (lim.max < 400) { warns.push("⚠️ Tramadol (" + lim.txt + ")."); if (fx.dailyMg > lim.max && fx.dailyMg <= d.max) warns.push("⛔ Dosis diaria de Tramadol (" + fx.dailyMg + " mg/d) excede el máximo para esta paciente (" + lim.max + " mg/d)."); }
            if (ctx.estado === "lact") warns.push("⚠️ FDA 2017: evitar tramadol en lactancia (metabolizadores ultrarrápidos).");
          }
          if (it.key === "ketorolaco" && Number.isFinite(ctx.edad) && ctx.edad >= 65) warns.push("⚠️ Ketorolaco en ≥ 65 años: 15 mg por dosis, máx. 60 mg/día, máx. 5 días (ficha técnica).");
          if (d.bl && ctx.alergiaBL) warns.push(''')

# pruebas
a = "        const tests = [\n"
s = rep(s, a, a + '''          ["v1.14 Tramadol: límite 400 mg/día; > 75 años 300; TFG < 30 200 (c/12 h)", () => tramadolLimite(40, 90).max === 400 && tramadolLimite(80, 90).max === 300 && tramadolLimite(40, 20).max === 200 && tramadolLimite(80, 20).max === 200 && tramadolLimite(40, 20).txt.includes("cada 12 h") && validateReceta([{ key: "tramadol", cant: 2, freq: 6, dias: 3 }], { estado: "no", edad: 80 }).some((w) => w.startsWith("⛔") && w.includes("300 mg/d"))],
          ["v1.14 Tramadol en lactancia avisa (FDA 2017); ketorolaco ≥ 65 años: 15 mg/dosis, máx. 60 mg/día, 5 días", () => validateReceta([{ key: "tramadol", cant: 1, freq: 8, dias: 3 }], { estado: "lact" }).some((w) => w.includes("FDA 2017: evitar tramadol en lactancia (metabolizadores ultrarrápidos)")) && validateReceta([{ key: "ketorolaco", cant: 1, freq: 8, dias: 3 }], { estado: "no", edad: 70 }).some((w) => w.includes("15 mg por dosis, máx. 60 mg/día, máx. 5 días")) && !validateReceta([{ key: "ketorolaco", cant: 1, freq: 8, dias: 3 }], { estado: "no", edad: 40 }).some((w) => w.includes("≥ 65"))],
          ["v1.14 Gentamicina: aviso de ajuste por TFG y niveles en RPM/Corioamnionitis y profilaxis", () => GENTA_AVISO.includes("ajustar intervalo por TFG y niveles") && GENTA_AVISO.includes("evitar si TFG < 30 salvo indicación vital") && buildProtocolData("rpm", { estado: "emb" }).guide.includes(GENTA_AVISO)],
''')
s = bump(s, [
 ('GyO Assist v1.13 · Tema "Base44"', 'GyO Assist v1.14 · Tema "Base44"'), ('<span class="spec-pill">GyO · v1.13</span>', '<span class="spec-pill">GyO · v1.14</span>'),
 ("<strong>GyO Assist v1.13</strong>", "<strong>GyO Assist v1.14</strong>"), ("Ajustes · GyO Assist v1.13", "Ajustes · GyO Assist v1.14"),
 ('version: "1.13", prefix: "ra_v1_"', 'version: "1.14", prefix: "ra_v1_"'),
 ("Autodiagnóstico determinístico (58 pruebas)", "Autodiagnóstico determinístico (61 pruebas)"), ("Ejecutar pruebas (58)", "Ejecutar pruebas (61)"),
 ("// 58 Pruebas Determinísticas Obstétricas", "// 61 Pruebas Determinísticas Obstétricas"), ("& 58 PRUEBAS", "& 61 PRUEBAS")])
wr(H, s.replace("\n", "\r\n") if CR else s)
w = rd(W)
w = bump(w, [("GyO Assist v1.13 (Núcleo", "GyO Assist v1.14 (Núcleo"), ('const CACHE_NAME = "gyo-assist-v1.13";', 'const CACHE_NAME = "gyo-assist-v1.14";')])
wr(W, w)
print("ok gyo v1.14 (61 pruebas)")
