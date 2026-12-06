# Pedi v1.10 -> v1.11: adrenalina IM en anafilaxia dentro de la hoja PALS.
# Dosis aprobada por el médico (DECISIONES-MEDICO fila 14, 5 dic 2026; WAO 2020), copiada de Urg calcAnaPure:
# 0.01 mg/kg IM de 1 mg/mL, tope 0.3 mg en < 12 años y 0.5 mg en >= 12 años; sin edad: < 30 kg tope 0.3 mg.
# Adyuvantes y líquidos: sin dosis en Pedi (POR PRECISAR).
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "pedi", "index.html"); W = os.path.join(ROOT, "apps", "pedi", "sw.js")
s = rd(H)
# 1. Función pura
s = rep(s, "      function calcPals() {\n",
  "      // v1.11 · Anafilaxia: adrenalina IM 1 mg/mL (1:1,000) 0.01 mg/kg; tope 0.3 mg en niño (WAO 2020); corte de 12 años y regla sin edad (< 30 kg): DECISIONES-MEDICO fila 14, igual que Urg calcAnaPure (mismo redondeo).\n"
  "      function computeAnaIm(peso, edadAnios) {\n"
  "        if (!Number.isFinite(peso) || peso <= 0) return null;\n"
  "        const tope = Number.isFinite(edadAnios) && edadAnios >= 0 ? (edadAnios < 12 ? 0.3 : 0.5) : (peso < 30 ? 0.3 : 0.5);\n"
  "        const mg = Math.min(tope, Math.round((peso * 0.01 + Number.EPSILON) * 100) / 100);\n"
  "        return { mg, ml: mg, tope, topado: mg === tope && peso * 0.01 > tope };\n"
  "      }\n"
  "      function calcPals() {\n")
# 2. Fila en la hoja PALS
s = rep(s, '          ["Adrenalina RCP (1:10,000)", r.epiMg.toFixed(2) + " mg (" + r.epiMl + " mL IV/IO)"],\n',
  '          ["Adrenalina RCP (1:10,000)", r.epiMg.toFixed(2) + " mg (" + r.epiMl + " mL IV/IO)"],\n'
  '          ["Anafilaxia · Adrenalina IM 1:1,000 (1 mg/mL) — NO IV", ana.mg.toFixed(2) + " mg = " + ana.ml.toFixed(2) + " mL IM" + (ana.topado ? " (tope)" : "") + " · muslo anterolateral · repetir c/5–15 min"],\n')
s = rep(s, '        const r = computePals(parseFloat($("pal-peso").value), parseFloat($("pal-edad").value));\n        if (!r) return;\n',
  '        const r = computePals(parseFloat($("pal-peso").value), parseFloat($("pal-edad").value));\n        if (!r) return;\n'
  '        const ana = computeAnaIm(r.peso, parseFloat($("pal-edad").value));\n')
s = rep(s, ' mL 1:10,000) | Desfib " + r.desf1',
  ' mL 1:10,000) | Anafilaxia: adrenalina IM 1:1,000 (1 mg/mL) " + ana.mg.toFixed(2) + " mg = " + ana.ml.toFixed(2) + " mL, muslo anterolateral | Desfib " + r.desf1')
s = rep(s, "Adrenalina RCP = 0.01 mg/kg (0.1 mL/kg 1:10,000, máx 1 mg).</div>",
  "Adrenalina RCP = 0.01 mg/kg (0.1 mL/kg 1:10,000, máx 1 mg). Anafilaxia: adrenalina IM 1:1,000 (1 mg/mL) 0.01 mg/kg en cara anterolateral del muslo, máx. 0.3 mg en &lt; 12 años y 0.5 mg desde 12 años (WAO 2020, tope del niño 0.3 mg; corte de 12 años por criterio del médico); repetir c/5–15 min si no mejora. Líquidos y adyuvantes en anafilaxia: dosis POR PRECISAR en Pedi (el bolo de 20 mL/kg de esta hoja es el de PALS general; antihistamínicos y esteroides nunca sustituyen a la adrenalina).</div>")
s = rep(s, '<span class="tile-title">PALS / RCP</span><span class="tile-sub">Fármacos · Joules · TET</span>',
  '<span class="tile-title">PALS / RCP</span><span class="tile-sub">Fármacos · Joules · TET · Anafilaxia</span>')
# 3. Buscador
s = rep(s, '        { lbl: "PALS / RCP Pediátrica y Tubo TET", tag: "PALS", fn: () => { switchTab("tab-urg"); switchCalcPanel("pals"); } },\n',
  '        { lbl: "PALS / RCP Pediátrica y Tubo TET", tag: "PALS", fn: () => { switchTab("tab-urg"); switchCalcPanel("pals"); } },\n'
  '        { lbl: "Anafilaxia · Adrenalina IM (1 mg/mL)", tag: "Urg", fn: () => { switchTab("tab-urg"); switchCalcPanel("pals"); } },\n')
# 4. Versión y contador
for a, b in [("Pedi Assist v1.10 · Tema", "Pedi Assist v1.11 · Tema"), ("PEDI · v1.10</span>", "PEDI · v1.11</span>"),
             ("<strong>Pedi Assist v1.10</strong>", "<strong>Pedi Assist v1.11</strong>"), ("Ajustes · Pedi Assist v1.10", "Ajustes · Pedi Assist v1.11"),
             ('version: "1.10", prefix', 'version: "1.11", prefix'),
             ("Autodiagnóstico determinístico (58 pruebas)", "Autodiagnóstico determinístico (59 pruebas)"),
             ("Ejecutar pruebas (58)", "Ejecutar pruebas (59)"), ("// 58 Pruebas Determinísticas Pediátricas", "// 59 Pruebas Determinísticas Pediátricas")]:
    s = rep(s, a, b)
# 5. Prueba
s = rep(s, '          ["PALS Adrenalina respeta tope 1.0 mg en 120 kg", () => computePals(120, 16).epiMg === 1.0],\n',
  '          ["PALS Adrenalina respeta tope 1.0 mg en 120 kg", () => computePals(120, 16).epiMg === 1.0],\n'
  '          ["v1.11 Anafilaxia adrenalina IM 1 mg/mL: 14 kg/3 a = 0.14 mg; 14.5 kg = 0.15 (redondeo de Urg); 40 kg/10 a = 0.3 (tope); 40 kg/14 a = 0.4; 60 kg/15 a = 0.5; 20 kg sin edad = 0.2 (WAO 2020, igual que Urg)", () => computeAnaIm(14, 3).mg === 0.14 && computeAnaIm(40, 10).mg === 0.3 && computeAnaIm(40, 10).topado && computeAnaIm(40, 14).mg === 0.4 && computeAnaIm(60, 15).mg === 0.5 && computeAnaIm(20, NaN).mg === 0.2 && computeAnaIm(35, NaN).mg === 0.35 && computeAnaIm(14.5, 3).mg === 0.15 && computeAnaIm(0, 5) === null],\n')
wr(H, s)
w = rd(W)
w = rep(w, "Pedi Assist v1.10 (Núcleo", "Pedi Assist v1.11 (Núcleo")
w = rep(w, 'const CACHE_NAME = "pedi-assist-v1.10";', 'const CACHE_NAME = "pedi-assist-v1.11";')
wr(W, w)
print("ok pedi v1.11")
