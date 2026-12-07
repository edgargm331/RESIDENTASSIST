# GyO v1.15 fix1 (sin subir versión): correcciones de revisión. Filas 68 (AINE sin SDG), tramadol sin edad/TFG,
# labetalol -> hidralazina, citas. 65 -> 67 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, ROOT
P = os.path.join(ROOT, "apps", "gyo", "index.html")
s = rd(P)
R = lambda a, b, n=1: rep(s, eol(s, a), eol(s, b), n)

# 4) Citas
s = R('app: "ACOG PB 234 (2021); GPC IMSS-063-08 (clave y año POR PRECISAR).",',
      'app: "ACOG PB 171 (2016, reafirmado 2022), manejo del trabajo de parto pretérmino; ACOG PB 234 (2021), predicción y prevención; GPC IMSS-063-08 (clave y año POR PRECISAR).",')
s = R('hpp: "OMS (2012, actualización 2023); FIGO (2022); WOMAN Trial (2017).",',
      'hpp: "OMS/FIGO/ICM, guía consolidada de HPP (2025); FIGO (2022); WOMAN Trial (2017).",')
s = R("// Tramadol (fila 64, Beers 2023)", "// Tramadol (fila 64, ficha técnica; Beers 2023)")

# 3) Labetalol
s = R("máx. acumulado 300 mg; ACOG CO 767, 2019; meta 140–150/90–100)",
      "máx. acumulado 300 mg; si no responde tras 80 mg, pasar a hidralazina; ACOG CO 767, 2019; meta 140–150/90–100)")
s = R("c/10 min; máx. acumulado 300 mg (ACOG CO 767, 2019).",
      "c/10 min; máx. acumulado 300 mg; si no responde tras 80 mg, pasar a hidralazina (ACOG CO 767, 2019).")

# 1) AINE con embarazo y SDG vacía
s = R('const sdg = Number.isFinite(ctx.sdg) ? ctx.sdg : 0;\n        items.forEach((it) => {\n          const d = GYO_DRUGS[it.key]; if (!d) return;',
      'const sdgOk = Number.isFinite(ctx.sdg);\n        const sdg = sdgOk ? ctx.sdg : 0;\n        items.forEach((it) => {\n          const d = GYO_DRUGS[it.key]; if (!d) return;')
s = R('          if (d.avoidTerm && isEmb && sdg >= 37)',
      '          if (d.aine && isEmb && !sdgOk) warns.push("⚠️ Capture SDG: AINE con aviso desde la semana 20 y contraindicado después de la 30 (FDA 2020).");\n          if (d.avoidTerm && isEmb && sdg >= 37)')

# 2) Tramadol
s = R('''            if (lim.max < 400) { warns.push("⚠️ Tramadol (" + lim.txt + ")."); if (fx.dailyMg > lim.max && fx.dailyMg <= d.max) warns.push("⛔ Dosis diaria de Tramadol (" + fx.dailyMg + " mg/d) excede el máximo para esta paciente (" + lim.max + " mg/d)."); }''',
      '''            if (lim.max < 400) { warns.push("⚠️ Tramadol (" + lim.txt + "; ficha técnica; Beers 2023)."); if (fx.dailyMg > lim.max && fx.dailyMg <= d.max) warns.push("⛔ Dosis diaria de Tramadol (" + fx.dailyMg + " mg/d) excede el máximo para esta paciente (" + lim.max + " mg/d) (ficha técnica; Beers 2023)."); }
            if (Number.isFinite(ctx.tfg) && ctx.tfg < 30 && Number(it.freq || 8) < 12) warns.push("⛔ Tramadol con TFG < 30 mL/min: indicar cada 12 h (ficha técnica; Beers 2023).");
            if (!Number.isFinite(ctx.edad) || !Number.isFinite(ctx.tfg)) warns.push("⚠️ Capture edad y TFG: > 75 años máx. 300 mg/día; TFG < 30 c/12 h máx. 200 mg/día.");''')

# pruebas
T1 = '''          ["v1.15 AINE con embarazo y SDG vacía: aviso fijo de captura; con SDG o sin embarazo no aparece", () => { const v = (c) => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], c).some((x) => x.includes("Capture SDG")); return v({ estado: "emb" }) && !v({ estado: "emb", sdg: 24 }) && !v({ estado: "no" }); }],
          ["v1.15 Tramadol: sin edad o TFG aviso fijo; TFG < 30 con frecuencia < 12 h bloquea ⛔; labetalol → hidralazina tras 80 mg", () => { const v = (it, c) => validateReceta([it], c); const fijo = (w) => w.some((x) => x.includes("Capture edad y TFG")); return fijo(v({ key: "tramadol", cant: 1, freq: 8, dias: 3 }, { estado: "no" })) && !fijo(v({ key: "tramadol", cant: 1, freq: 12, dias: 3 }, { estado: "no", edad: 40, tfg: 90 })) && v({ key: "tramadol", cant: 1, freq: 8, dias: 3 }, { estado: "no", edad: 40, tfg: 20 }).some((x) => x.startsWith("⛔") && x.includes("cada 12 h")) && buildProtocolData("pree", { estado: "emb", sdg: 34, tfg: 100 }).guide.includes("tras 80 mg, pasar a hidralazina"); }],
'''
s = R('          ["v1.14 Tramadol: límite 400 mg/día;', T1 + '          ["v1.14 Tramadol: límite 400 mg/día;')
s = R("(65 pruebas)", "(67 pruebas)")
s = R("Ejecutar pruebas (65)", "Ejecutar pruebas (67)")
s = R("& 65 PRUEBAS", "& 67 PRUEBAS")
s = R("// 65 Pruebas Determinísticas", "// 67 Pruebas Determinísticas")
wr(P, s)
print("ok")
