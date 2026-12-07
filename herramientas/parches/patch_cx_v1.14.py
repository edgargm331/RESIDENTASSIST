# Cx Assist v1.13 -> v1.14: topes y ajustes renales aprobados (DECISIONES-MEDICO filas 64 y 65, 6 dic 2026).
# Tramadol: máx. 400 mg/día; > 75 años 300 mg/día; TFG < 30: c/12 h y máx. 200 mg/día. Ketorolaco >= 65 años: 15 mg/dosis, máx. 60 mg/día, máx. 5 días.
# Amoxicilina-clavulanato 875/125 no con TFG < 30; cefalexina, ciprofloxacino y piperacilina-tazobactam ajustados por TFG.
# Solo candados/avisos de la receta y textos de protocolo. Sin claves nuevas de localStorage. 57 -> 60 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol

H = os.path.join(ROOT, "apps", "cx", "index.html"); W = os.path.join(ROOT, "apps", "cx", "sw.js")
s = rd(H)

# 1) validateReceta: candados y avisos fijos
a = '          if (d.pregAvoid && ctx.embarazo) warns.push("⛔ EMBARAZO: evitar " + d.gen + " en embarazo/lactancia.");\n'
nuevo = a + '''          // v1.14 (filas 64 y 65): topes por edad y ajustes por TFG; si falta edad o TFG, aviso fijo visible
          const edadOk = Number.isFinite(ctx.edad), tfgOk = Number.isFinite(ctx.tfg), fr = Number(it.freq || 8);
          if (it.key === "tramadol") {
            if (edadOk && ctx.edad > 75 && fx.dailyMg > 300) warns.push("⛔ Tramadol en > 75 años: máximo 300 mg/día (Beers 2023).");
            if (tfgOk && ctx.tfg < 30) {
              if (fr < 12) warns.push("⛔ Tramadol con TFG < 30 mL/min: indicar cada 12 h.");
              if (fx.dailyMg > 200) warns.push("⛔ Tramadol con TFG < 30 mL/min: máximo 200 mg/día.");
            }
            if (!edadOk || !tfgOk) warns.push("⚠️ Tramadol: captura edad y TFG. Máximo 400 mg/día; > 75 años 300 mg/día; TFG < 30: cada 12 h y máximo 200 mg/día.");
          }
          if (it.key === "ketorolaco") {
            if (edadOk && ctx.edad >= 65) {
              if (d.mg * Number(it.cant || 1) > 15) warns.push("⛔ Ketorolaco en ≥ 65 años: 15 mg por dosis.");
              if (fx.dailyMg > 60) warns.push("⛔ Ketorolaco en ≥ 65 años: máximo 60 mg/día.");
            }
            if (!edadOk) warns.push("⚠️ Ketorolaco: captura la edad. En ≥ 65 años: 15 mg por dosis, máximo 60 mg/día y máximo 5 días.");
          }
          if (it.key === "amoxiclav") {
            if (tfgOk && ctx.tfg < 30) warns.push("⛔ Amoxicilina-clavulanato 875/125 no se usa con TFG < 30 mL/min: usar 500/125 mg cada 12 h (TFG < 10: cada 24 h).");
            if (!tfgOk) warns.push("⚠️ Amoxicilina-clavulanato: captura la TFG. Con TFG < 30 no usar 875/125 (500/125 cada 12 h; < 10: cada 24 h).");
          }
          if (it.key === "cefalexina") {
            if (tfgOk && ctx.tfg >= 10 && ctx.tfg <= 50 && fr < 8) warns.push("⛔ Cefalexina con TFG 10–50 mL/min: cada 8–12 h.");
            if (tfgOk && ctx.tfg < 10 && fr < 12) warns.push("⛔ Cefalexina con TFG < 10 mL/min: cada 12–24 h.");
            if (!tfgOk) warns.push("⚠️ Cefalexina: captura la TFG. TFG 10–50: cada 8–12 h; < 10: cada 12–24 h.");
          }
          if (it.key === "ciprofloxacino") {
            if (tfgOk && ctx.tfg >= 30 && ctx.tfg <= 50 && fr < 12) warns.push("⛔ Ciprofloxacino con TFG 30–50 mL/min: cada 12 h.");
            if (tfgOk && ctx.tfg < 30 && fr < 18) warns.push("⛔ Ciprofloxacino con TFG < 30 mL/min: cada 18–24 h.");
            if (!tfgOk) warns.push("⚠️ Ciprofloxacino: captura la TFG. TFG 30–50: cada 12 h; < 30: cada 18–24 h.");
          }
'''
s = rep(s, a, eol(s, nuevo), 1)

# 2) textos de protocolo
s = rep(s, 'const pip = tfg < 20 ? "2.25 g IV c/6h (ajustado TFG <20)" : tfg < 40 ? "2.25 g IV c/6h (ajustado TFG <40)" : "4.5 g IV c/6h";',
           'const pip = tfg < 20 ? "2.25 g IV c/8h (ajustado TFG <20)" : tfg < 40 ? "2.25 g IV c/6h (ajustado TFG 20–40)" : "4.5 g IV c/6h";', 1)
s = rep(s, "Piperacilina-tazobactam 4.5 g IV c/6h (ajustar si TFG <40)",
           "Piperacilina-tazobactam 4.5 g IV c/6h (TFG 20–40: 2.25 g c/6h; TFG <20: 2.25 g c/8h)", 2)
s = rep(s, "Amoxicilina/clavulanato 875/125 mg VO c/12h x 7–10 d (alergia BL: Clindamicina 300 mg c/8h).",
           "Amoxicilina/clavulanato 875/125 mg VO c/12h x 7–10 d (alergia BL: Clindamicina 300 mg c/8h). TFG <30: no usar 875/125; 500/125 mg c/12h (TFG <10: c/24h).", 1)
s = rep(s, "(máx. 48–72 h, 15 mg en >65 años)", "(máx. 48–72 h; ≥65 años: 15 mg/dosis, máx. 60 mg/día, máx. 5 días)", 1)
s = rep(s, "Tramadol 50 mg IV/VO c/8h PRN + ", "Tramadol 50 mg IV/VO c/8h PRN (máx. 400 mg/día; >75 años 300 mg/día; TFG <30: c/12h, máx. 200 mg/día) + ", 1)

# 3) pruebas nuevas
T = '''          ["v1.14 Tramadol: > 75 años bloquea > 300 mg/día; TFG < 30 exige c/12 h y máx. 200 mg/día; sin edad o TFG sale aviso fijo (fila 64)", () => { const w = (it, c) => validateReceta([it], c).filter((x) => x.startsWith("⛔")); return w({ key: "tramadol", cant: 2, freq: 6, dias: 3 }, { edad: 80, tfg: 90 }).some((x) => x.includes("300 mg/día")) && w({ key: "tramadol", cant: 2, freq: 6, dias: 3 }, { edad: 60, tfg: 90 }).length === 0 && w({ key: "tramadol", cant: 1, freq: 8, dias: 3 }, { edad: 40, tfg: 20 }).some((x) => x.includes("cada 12 h")) && w({ key: "tramadol", cant: 3, freq: 12, dias: 3 }, { edad: 40, tfg: 20 }).some((x) => x.includes("200 mg/día")) && w({ key: "tramadol", cant: 1, freq: 12, dias: 3 }, { edad: 40, tfg: 20 }).length === 0 && validateReceta([{ key: "tramadol", cant: 1, freq: 8, dias: 3 }], {}).some((x) => x.startsWith("⚠️") && x.includes("captura edad y TFG")); }],
          ["v1.14 Ketorolaco ≥ 65 años: 15 mg por dosis (2 tabletas de 10 mg se bloquean), máx. 5 días; sin edad sale aviso fijo (fila 64)", () => { const w = (it, c) => validateReceta([it], c); return w({ key: "ketorolaco", cant: 2, freq: 12, dias: 3 }, { edad: 70, tfg: 90 }).some((x) => x.startsWith("⛔") && x.includes("15 mg por dosis")) && !w({ key: "ketorolaco", cant: 1, freq: 12, dias: 3 }, { edad: 70, tfg: 90 }).some((x) => x.startsWith("⛔")) && !w({ key: "ketorolaco", cant: 2, freq: 12, dias: 3 }, { edad: 40, tfg: 90 }).some((x) => x.includes("15 mg por dosis")) && w({ key: "ketorolaco", cant: 1, freq: 12, dias: 3 }, {}).some((x) => x.includes("captura la edad")); }],
          ["v1.14 Ajuste renal (fila 65): amoxi-clav 875/125 bloqueada con TFG < 30; cefalexina, ciprofloxacino y pip-tazo (< 20: 2.25 g c/8 h; 20–40: c/6 h) por TFG", () => { const w = (it, c) => validateReceta([it], c).filter((x) => x.startsWith("⛔")); const g = (t) => buildProtocolData("iaa", { peso: 70, tfg: t, iaaGrave: true }).guide; return w({ key: "amoxiclav", cant: 1, freq: 12, dias: 5 }, { tfg: 25 }).length === 1 && w({ key: "amoxiclav", cant: 1, freq: 12, dias: 5 }, { tfg: 45 }).length === 0 && w({ key: "cefalexina", cant: 1, freq: 6, dias: 5 }, { tfg: 40 }).length === 1 && w({ key: "cefalexina", cant: 1, freq: 8, dias: 5 }, { tfg: 40 }).length === 0 && w({ key: "cefalexina", cant: 1, freq: 8, dias: 5 }, { tfg: 8 }).length === 1 && w({ key: "ciprofloxacino", cant: 1, freq: 8, dias: 5 }, { tfg: 40 }).length === 1 && w({ key: "ciprofloxacino", cant: 1, freq: 12, dias: 5 }, { tfg: 20 }).length === 1 && w({ key: "ciprofloxacino", cant: 1, freq: 24, dias: 5 }, { tfg: 20 }).length === 0 && g(15).includes("2.25 g IV c/8h") && g(30).includes("2.25 g IV c/6h") && g(80).includes("4.5 g IV c/6h"); }],
'''
a = eol(s, "        const tests = [\n")
s = rep(s, a, a + eol(s, T), 1)

# 4) versión y contador
for x, y in [("<strong>Cx Assist v1.13</strong>", "<strong>Cx Assist v1.14</strong>"), ('Cx Assist v1.13 · Tema "Base44"', 'Cx Assist v1.14 · Tema "Base44"'),
             ("Ajustes · Cx Assist v1.13", "Ajustes · Cx Assist v1.14"), ('<span class="spec-pill">CX · v1.13</span>', '<span class="spec-pill">CX · v1.14</span>'),
             ('version: "1.13", prefix: "ra_v1_"', 'version: "1.14", prefix: "ra_v1_"'),
             ("Autodiagnóstico determinístico (57 pruebas)", "Autodiagnóstico determinístico (60 pruebas)"), ("Ejecutar pruebas (57)", "Ejecutar pruebas (60)"),
             ("& 57 PRUEBAS", "& 60 PRUEBAS"), ("// 57 Pruebas Determinísticas", "// 60 Pruebas Determinísticas")]:
    s = rep(s, x, y, 1)
wr(H, s)

w = rd(W)
w = rep(w, "Cx Assist v1.13 (Núcleo", "Cx Assist v1.14 (Núcleo", 1)
w = rep(w, 'const CACHE_NAME = "cx-assist-v1.13";', 'const CACHE_NAME = "cx-assist-v1.14";', 1)
wr(W, w)
print("ok cx v1.14 (60 pruebas)")
