# MI Assist v1.12 -> v1.13: hallazgos A4, A5 y A6 de docs/AUDITORIA-FASE4.md.
# DECISIONES-MEDICO filas 53 (nitrofurantoina), 54 (metformina TFG 30-44) y 55 (criterios CAD/EHH), 6 dic 2026.
# Sin cambios de claves de localStorage ni de estetica. 58 -> 61 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "mi", "index.html")
W = os.path.join(ROOT, "apps", "mi", "sw.js")
s = rd(H)


def R(s, a, b):
    return rep(s, eol(s, a), eol(s, b))


# --- versión visible y contadores ---
s = bump(s, [
    ('MI Assist v1.12 · Tema "Base44"', 'MI Assist v1.13 · Tema "Base44"'),
    ("<strong>MI Assist v1.12</strong>", "<strong>MI Assist v1.13</strong>"),
    ("Ajustes · MI Assist v1.12", "Ajustes · MI Assist v1.13"),
    ('<span class="spec-pill">MI · v1.12</span>', '<span class="spec-pill">MI · v1.13</span>'),
    ('version: "1.12", prefix: "ra_v1_"', 'version: "1.13", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (58 pruebas)", "Autodiagnóstico determinístico (61 pruebas)"),
    ("Ejecutar pruebas (58)", "Ejecutar pruebas (61)"),
    ("& 58 PRUEBAS", "& 61 PRUEBAS"),
    ("// 58 Pruebas Determinísticas", "// 61 Pruebas Determinísticas"),
])

# --- A6: criterios CAD / EHH (consenso ADA/EASD/JBDS/AACE/DTS 2024; la app calcula osmolalidad EFECTIVA -> corte > 300) ---
s = R(s,
 "if (glu >= 600 && osmEf !== null && osmEf >= 320 && (!Number.isFinite(ph) || ph >= 7.3) && (!Number.isFinite(hco3) || hco3 >= 15)) {",
 "if (glu >= 600 && osmEf !== null && osmEf > 300 && !cet && (!Number.isFinite(ph) || ph >= 7.30) && (!Number.isFinite(hco3) || hco3 >= 15)) {")
s = R(s,
 "} else if (cet && Number.isFinite(ph) && ph < 7.30 && Number.isFinite(hco3) && hco3 < 18) {",
 "} else if (glu >= 200 && cet && ((Number.isFinite(ph) && ph < 7.30) || (Number.isFinite(hco3) && hco3 < 18))) {")
s = R(s,
 "Cetonas positivas (séricas &ge;3 mmol/L o cetonuria)",
 "Cetonas positivas (BHB &ge;3.0 mmol/L o cetonuria &ge;2+)")
s = R(s,
 "ADA/EASD/JBDS Consensus 2024: K⁺ &lt;3.5",
 "Consenso ADA/EASD/JBDS/AACE/DTS 2024. CAD: glucosa &ge;200 mg/dL (o DM conocida) + BHB &ge;3.0 mmol/L o cetonuria &ge;2+ + pH &lt;7.30 y/o HCO₃ &lt;18. EHH: glucosa &ge;600 + osmolalidad efectiva (2×Na + glucosa/18) &gt;300 + BHB &lt;3.0 + pH &ge;7.30 y HCO₃ &ge;15. K⁺ &lt;3.5")
s = R(s,
 "CETOACIDOSIS DIABÉTICA (CAD) / EHH (ADA 2024)\\n",
 "CETOACIDOSIS DIABÉTICA (CAD) / EHH (Consenso ADA/EASD/JBDS/AACE/DTS 2024)\\n")

# --- A4: nitrofurantoína fuera de pielonefritis / IVU complicada (IDSA 2025) ---
s = R(s,
 "• Desescalar a vía oral con antibiograma; duración 7–10 días.\";\n          return { title: \"IVU Complicada / Pielonefritis\", diag: \"Infección de vías urinarias complicada\", guide: g, items: tfg >= 30 ? [it(\"nitrofurantoina\", 1, 12, 5, \"solo si cistitis baja no complicada\")] : [], indic: \"\" };",
 "• Desescalar a vía oral con antibiograma; duración 7–10 días.\\n• Nitrofurantoína NO se usa en pielonefritis ni IVU complicada (no alcanza niveles en el riñón; IDSA 2025): solo en cistitis no complicada.\";\n          return { title: \"IVU Complicada / Pielonefritis\", diag: \"Infección de vías urinarias complicada\", guide: g, items: [], indic: \"\" };")

# --- A5: metformina con TFG 30-44 (FDA 2016, KDIGO 2022) ---
s = R(s,
 'mg: 850, uni: "tableta", via: "oral", max: 2550, minTfg: 30 },',
 'mg: 850, uni: "tableta", via: "oral", max: 2550, minTfg: 30, maxTfg30a44: 1000 },')
s = R(s,
 '        if (tfg >= 30) items.push(it("metformina", 1, 12, 30, "con alimentos"));',
 '        if (tfg >= 45) items.push(it("metformina", 1, 12, 30, "con alimentos"));\n'
 '        else if (tfg >= 30) items.push(it("metformina", 1, 24, 30, "con alimentos; solo si ya la tomaba (máx. 1,000 mg/día con TFG 30–44; no iniciar)"));')
s = R(s,
 '          if (d.avoidK && ctx.hiperK) warns.push(',
 '          if (d.maxTfg30a44 && Number.isFinite(ctx.tfg) && ctx.tfg >= d.minTfg && ctx.tfg < 45) {\n'
 '            warns.push("⚠️ TFG 30–44: " + d.gen + " máximo " + d.maxTfg30a44.toLocaleString("en-US") + " mg/día; no iniciar con TFG 30–44 (FDA 2016, KDIGO 2022).");\n'
 '            if (fx.dailyMg > d.maxTfg30a44) warns.push("⛔ Dosis diaria de " + d.gen + " (" + fx.dailyMg + " mg/d) excede el máximo con TFG 30–44 (" + d.maxTfg30a44.toLocaleString("en-US") + " mg/d).");\n'
 '          }\n'
 '          if (d.avoidK && ctx.hiperK) warns.push(')
s = R(s,
 "Valida automáticamente Metformina y Nitrofurantoína en TFG &lt;30,",
 "Valida automáticamente Metformina (contraindicada &lt;30; máx. 1,000 mg/día con TFG 30–44) y Nitrofurantoína en TFG &lt;30,")

# --- pruebas ---
s = R(s,
 '["EHH con Glu 720, Osm >320 y pH 7.36", () => computeCad(720, 7.36, 20, 4.2, 150, 70, false, true).dx.includes("EHH")],',
 '["v1.13 EHH (consenso 2024): Glu ≥600, Osm efectiva >300 (301 sí, 300 no), BHB <3.0, pH ≥7.30 y HCO₃ ≥15; con cetonas o pH 7.25 ya no es EHH", () => computeCad(720, 7.36, 20, 4.2, 150, 70, false, true).dx.includes("EHH") && computeCad(600, 7.36, 20, 4.2, 133.4, 70, false, false).dx.includes("EHH") && !computeCad(600, 7.36, 20, 4.2, 133.3, 70, false, false).dx.includes("EHH") && !computeCad(720, 7.36, 20, 4.2, 150, 70, true, false).dx.includes("EHH") && !computeCad(720, 7.25, 20, 4.2, 150, 70, false, false).dx.includes("EHH")],\n'
 '          ["v1.13 CAD por «y/o» (consenso 2024; fila 55): pH 7.25 con HCO₃ 20 y BHB ≥3.0 es CAD; HCO₃ 16 con pH 7.35 también; glucosa 210 cuenta (≥200); glucosa 150 no", () => computeCad(420, 7.25, 20, 4.2, 132, 70, true, false).dx.includes("CAD") && computeCad(420, 7.35, 16, 4.2, 132, 70, true, false).dx.includes("CAD") && computeCad(210, 7.20, 12, 4.2, 132, 70, true, false).dx.includes("CAD") && !computeCad(150, 7.20, 12, 4.2, 132, 70, true, false).dx.includes("CAD") && !computeCad(420, 7.35, 20, 4.2, 132, 70, true, false).dx.includes("CAD")],\n'
 '          ["v1.13 Metformina con TFG 30–44 (fila 54; FDA 2016, KDIGO 2022): 1,700 mg/día excede el tope de 1,000, 850 mg/día solo avisa «no iniciar», TFG 50 sin aviso y TFG 25 sigue contraindicada", () => { const m = (c, f, t) => validateReceta([{ key: "metformina", cant: c, freq: f, dias: 30 }], { tfg: t }); return m(1, 12, 40).some((w) => w.includes("excede el máximo con TFG 30–44")) && !m(1, 24, 40).some((w) => w.includes("excede")) && m(1, 24, 40).some((w) => w.includes("no iniciar")) && !m(1, 12, 50).some((w) => w.includes("TFG 30–44")) && m(1, 12, 25).some((w) => w.includes("RENAL")); }],\n'
 '          ["v1.13 Nitrofurantoína fuera de pielonefritis / IVU complicada (fila 53; IDSA 2025): el protocolo no la receta con ningún TFG y avisa que solo va en cistitis no complicada; Alta crónicos con TFG 40 da metformina 1 vez al día", () => [75, 40, 25].every((t) => buildProtocolData("ivu", { tfg: t }).items.length === 0) && buildProtocolData("ivu", { tfg: 75 }).guide.includes("cistitis no complicada") && (() => { const mt = buildProtocolData("alta", { tfg: 40 }).items.find((i) => i.key === "metformina"); return !!mt && mt.freq === 24; })()],')
wr(H, s)

w = rd(W)
w = rep(w, "MI Assist v1.12 (Núcleo", "MI Assist v1.13 (Núcleo")
w = rep(w, 'const CACHE_NAME = "mi-assist-v1.12";', 'const CACHE_NAME = "mi-assist-v1.13";')
wr(W, w)
print("ok mi v1.13 (61 pruebas)")
