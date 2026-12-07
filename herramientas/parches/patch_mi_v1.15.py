# MI Assist v1.14 -> v1.15: DECISIONES-MEDICO filas 69 (criterios de MI) y 72 (citas con guia y ano), 6 dic 2026.
# TEP: clases ESC 2019 (bajo / intermedio-bajo / intermedio-alto / alto). Hiperkalemia: gluconato de calcio 10 % 30 mL IV (UK Kidney Association 2023).
# FA: CHA2DS2-VA sin el sexo (ESC 2024). NaCl 3 %: solo con sintomas moderados o graves (ESE 2014). Infarto: transfundir con Hb < 10 g/dL (MINT 2023).
# Cada protocolo lleva guia y ano. Sin claves nuevas de localStorage. 65 -> 67 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "mi", "index.html")
W = os.path.join(ROOT, "apps", "mi", "sw.js")
s = rd(H)


def R(s, a, b, n=1):
    return rep(s, eol(s, a), eol(s, b), n)


s = bump(s, [
    ('MI Assist v1.14 · Tema "Base44"', 'MI Assist v1.15 · Tema "Base44"'),
    ("<strong>MI Assist v1.14</strong>", "<strong>MI Assist v1.15</strong>"),
    ("Ajustes · MI Assist v1.14", "Ajustes · MI Assist v1.15"),
    ('<span class="spec-pill">MI · v1.14</span>', '<span class="spec-pill">MI · v1.15</span>'),
    ('version: "1.14", prefix: "ra_v1_"', 'version: "1.15", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (65 pruebas)", "Autodiagnóstico determinístico (67 pruebas)"),
    ("Ejecutar pruebas (65)", "Ejecutar pruebas (67)"),
    ("& 65 PRUEBAS", "& 67 PRUEBAS"),
    ("// 65 Pruebas Determinísticas", "// 67 Pruebas Determinísticas"),
])

# =========== FA: CHA2DS2-VA (ESC 2024), sin el sexo ===========
s = R(s, "<!-- 7. FA: CHA2DS2-VASc & HAS-BLED -->", "<!-- 7. FA: CHA2DS2-VA & HAS-BLED -->")
s = R(s, "Fibrilación Auricular: CHA₂DS₂-VASc &amp; HAS-BLED", "Fibrilación Auricular: CHA₂DS₂-VA &amp; HAS-BLED")
s = R(s, "CHA₂DS₂-VASc (Riesgo tromboembólico)", "CHA₂DS₂-VA (Riesgo tromboembólico · sin el sexo, ESC 2024)")
s = R(s,
 '\n              <label class="check-pill"><input type="checkbox" class="fa-c" data-pts="1" id="fa-fem" value="Mujer" /> Sexo femenino (+1)</label>',
 "")
s = R(s,
 "ESC 2024 / AHA-ACC 2023 FA: CHA₂DS₂-VASc &ge;2 H / &ge;3 M indica anticoagulación oral (DOAC preferido salvo válvula mecánica/estenosis mitral).",
 "ESC 2024 FA: CHA₂DS₂-VA (sin el sexo) &ge;2 indica anticoagulación oral; 1 punto: considerarla (DOAC preferido salvo válvula mecánica/estenosis mitral).")
s = R(s, "// 7. FA: CHA2DS2-VASc & HAS-BLED", "// 7. FA: CHA2DS2-VA & HAS-BLED")
s = R(s,
 '      function calcFa() {',
 '''      /* v1.15 (fila 69): CHA₂DS₂-VA (ESC 2024), sin el sexo: ≥2 indicada, 1 considerar, 0 ninguna (pura). */
      function faIndicacion(ch) { return ch >= 2 ? "indicada" : ch === 1 ? "considerar" : "ninguna"; }
      function calcFa() {''')
s = R(s,
 '''        const isF = $("fa-fem").checked;
        const ind = (!isF && ch >= 2) || (isF && ch >= 3);
        const mod = (!isF && ch === 1) || (isF && ch === 2);''',
 '''        const ind = faIndicacion(ch) === "indicada";
        const mod = faIndicacion(ch) === "considerar";''')
s = R(s, '"<strong>CHA₂DS₂-VASc: " + ch', '"<strong>CHA₂DS₂-VA: " + ch')
s = R(s, '"Fibrilación auricular: CHA₂DS₂-VASc " + ch', '"Fibrilación auricular: CHA₂DS₂-VA " + ch')
s = R(s, 'lbl: "FA: CHA₂DS₂-VASc & HAS-BLED"', 'lbl: "FA: CHA₂DS₂-VA & HAS-BLED"')

# =========== TEP: clases ESC 2019 ===========
s = R(s,
 '<label class="check-pill"><input type="checkbox" class="tep-hi" id="tep-vd" /> Dilatación VD (Eco/AngioTC) + Troponina elevada (Intermedio-alto)</label>',
 '''<label class="check-pill"><input type="checkbox" class="tep-hi" id="tep-vd" /> Disfunción / dilatación de VD (Eco o AngioTC)</label>
              <label class="check-pill"><input type="checkbox" class="tep-hi" id="tep-trop" /> Troponina elevada</label>''')
s = R(s,
 "ESC 2019 Pulmonary Embolism Guidelines (sPESI 0 = bajo riesgo; Intermedio-alto = monitorización + HBPM/HNF; Alto riesgo = reperfusión/Alteplasa 100 mg en 2 h).",
 "ESC 2019 Pulmonary Embolism Guidelines. Clases: bajo = sPESI 0 sin VD ni troponina; intermedio-bajo = sPESI &ge;1, o VD / troponina aislados; intermedio-alto = sPESI &ge;1 con VD y troponina (monitorización + HBPM/HNF); alto = inestabilidad hemodinámica (reperfusión/Alteplasa 100 mg en 2 h).")
s = R(s,
 '      function calcTep() {',
 '''      /* v1.15 (fila 69): clases de riesgo de TEP, ESC 2019 (pura). */
      const TEP_ETIQ = { "alto": "ALTO RIESGO", "intermedio-alto": "Intermedio-alto", "intermedio-bajo": "Intermedio-bajo", "bajo": "Bajo riesgo" };
      function tepClase(sp, choque, vd, trop) {
        if (choque) return "alto";
        if (sp >= 1 && vd && trop) return "intermedio-alto";
        if (sp >= 1 || vd || trop) return "intermedio-bajo";
        return "bajo";
      }
      function calcTep() {''')
s = R(s,
 'const ch = $("tep-choque").checked, vd = $("tep-vd").checked;',
 'const ch = $("tep-choque").checked, vd = $("tep-vd").checked, trop = $("tep-trop").checked;')
s = R(s,
 '        const cls = ch ? "danger" : (sp >= 1 || vd) ? "warn" : "ok";\n        const cat = ch ? "ALTO RIESGO" : (sp >= 1 && vd) ? "Intermedio-Alto" : sp >= 1 ? "Intermedio" : "Bajo Riesgo";',
 '        const cl = tepClase(sp, ch, vd, trop);\n        const cls = cl === "alto" ? "danger" : cl === "bajo" ? "ok" : "warn";\n        const cat = TEP_ETIQ[cl];')
s = R(s, '"<strong>TEP — " + cat + " (sPESI " + sp + ")</strong><br>"', '"<strong>TEP — " + cat + " (sPESI " + sp + " · ESC 2019)</strong><br>"')
s = R(s, ': (sp >= 1 && vd) ? "Monitorización estrecha', ': cl === "intermedio-alto" ? "Monitorización estrecha')
s = R(s, '(rescate trombolítico si deterioro hemodinámico)." : sp >= 1 ? "Hospitalización', '(rescate trombolítico si deterioro hemodinámico)." : cl === "intermedio-bajo" ? "Hospitalización')
s = R(s, 'calcSummaries.tep = "TEP: " + cat + " (sPESI " + sp + ")."', 'calcSummaries.tep = "TEP: " + cat + " (sPESI " + sp + ", ESC 2019)."')

# =========== Hiperkalemia: gluconato de calcio 10 % 30 mL (UKKA 2023) ===========
s = R(s,
 "<strong>Gluconato de calcio 10 % 1 g (10 mL) IV en 3–5 min</strong> (estabiliza membrana)",
 "<strong>Gluconato de calcio 10 % 30 mL IV</strong> (UK Kidney Association 2023; velocidad POR PRECISAR; estabiliza membrana)")
s = R(s,
 "PROTOCOLO: HIPERKALEMIA AGUDA (K⁺ >5.5–6.0 O CAMBIOS ECG)",
 "PROTOCOLO: HIPERKALEMIA AGUDA (K⁺ >5.5–6.0 O CAMBIOS ECG · UK Kidney Association 2023)")
s = R(s,
 "Gluconato de calcio 10 % 1 g (10 mL) IV en 3–5 min (repetir en 5 min si persiste).",
 "Gluconato de calcio 10 % 30 mL IV (UK Kidney Association 2023; velocidad de infusión POR PRECISAR); repetir en 5 min si persisten los cambios en el ECG.")

# =========== NaCl 3 %: solo con síntomas moderados o graves (ESE 2014) ===========
s = R(s,
 '            <div class="metric-row metric-row-3">\n              <div class="metric-box"><div class="metric-label">Na⁺ Corregido</div>',
 '''            <div class="inset" style="margin-top:10px">
              <label class="field">Síntomas de la hiponatremia (ESE 2014)<span class="select-wrap"><select class="na-in" id="na-sint"><option value="0" selected>Sin síntomas / leves</option><option value="1">Moderados (náusea sin vómito, confusión, cefalea)</option><option value="2">Graves (vómito, somnolencia, convulsión, coma)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div class="metric-row metric-row-3">
              <div class="metric-box"><div class="metric-label">Na⁺ Corregido</div>''')
s = R(s,
 '''if (r.na < 125) lines.push("• <strong>Hiponatremia sintomática grave (convulsiones/coma):</strong> bolo de 100–150 mL de NaCl 3 % en 20 min (elevar 4–6 mEq/L agudo) y controlar Na⁺ cada 4–6 h.");''',
 '''const rec3 = naCl3Rec(r.na, parseInt($("na-sint").value, 10)); if (rec3) lines.push(rec3);''')
s = R(s,
 '      function calcElec() {',
 '''      /* v1.15 (fila 69): NaCl 3 % solo con síntomas moderados o graves (ESE 2014): grave 150 mL en 20 min, repetible; moderado 150 mL una vez (pura). */
      function naCl3Rec(na, sint) {
        if (!Number.isFinite(na) || na >= 135) return "";
        if (sint === 2) return "• <strong>Hiponatremia con síntomas graves (ESE 2014):</strong> NaCl 3 % 150 mL IV en 20 min, repetible según respuesta clínica; controlar Na⁺ tras cada bolo.";
        if (sint === 1) return "• <strong>Hiponatremia con síntomas moderados (ESE 2014):</strong> NaCl 3 % 150 mL IV, una sola vez; controlar Na⁺ después.";
        return na < 125 ? "• NaCl 3 % no está indicada sin síntomas moderados o graves (ESE 2014): tratar la causa y vigilar." : "";
      }
      /* v1.15 (fila 69): umbral de Hb para transfundir; en infarto 10 g/dL (MINT 2023), si no 7 g/dL (pura). */
      function umbralTransfHb(ctx) { return ctx === "sca" ? 10 : 7; }
      function calcElec() {''')

# =========== SCA: transfundir con Hb < 10 g/dL en infarto (MINT 2023) ===========
s = R(s, "SCA / Cardiopatía isq. (&lt;8 g/dL)", "Infarto / SCA (&lt;10 g/dL · MINT 2023)")
s = R(s, 'const umbral = ctx === "sca" ? 8 : 7;', "const umbral = umbralTransfHb(ctx);")
s = R(s, 'por debajo del umbral AABB (&lt;" + umbral', 'por debajo del umbral " + (ctx === "sca" ? "MINT 2023" : "AABB") + " (&lt;" + umbral')
s = R(s, 'Por encima del umbral transfusional restrictivo (&ge;" + umbral', 'Por encima del umbral transfusional (&ge;" + umbral')
s = R(s,
 "AABB 2023 Red Blood Cell Transfusion Guidelines.",
 "AABB 2023 Red Blood Cell Transfusion Guidelines; infarto de miocardio con anemia: transfundir con Hb &lt;10 g/dL (MINT 2023).")
s = R(s,
 "fibrinólisis si traslado &gt;120 min).</div>",
 "fibrinólisis si traslado &gt;120 min). Transfusión en infarto: Hb &lt;10 g/dL (MINT 2023).</div>")

# =========== Fila 72: cada protocolo lleva guía y año ===========
s = R(s, "(NAC PISO / NIH-NAV)", "(NAC PISO / NIH-NAV · ATS/IDSA 2019 · IDSA/ATS 2016)")
s = R(s, "PROTOCOLO: IVU COMPLICADA / PIELONEFRITIS / UROSEPSIS", "PROTOCOLO: IVU COMPLICADA / PIELONEFRITIS / UROSEPSIS (IDSA 2025)")
s = R(s, "(DESCOMPENSACIÓN Y GDMT)", "(DESCOMPENSACIÓN Y GDMT · ESC 2021 · AHA/ACC/HFSA 2022)")
s = R(s, "PROTOCOLO: CIRROSIS DESCOMPENSADA (PBE / ENCEFALOPATÍA / ASCITIS)", "PROTOCOLO: CIRROSIS DESCOMPENSADA (PBE / ENCEFALOPATÍA / ASCITIS · AASLD 2021 · AASLD/EASL 2014)")
s = R(s, "(DM2 / HAS / RCV)", "(DM2 / HAS / RCV · ADA 2025 · KDIGO 2013)")

# =========== pruebas nuevas ===========
t1 = ('          ["v1.15 Fila 69: TEP en 4 clases ESC 2019 (VD aislado con sPESI 0 = intermedio-bajo; sPESI ≥1 con VD y troponina = intermedio-alto; choque = alto); CHA₂DS₂-VA sin sexo (2 indica, 1 considera, 0 no) y ya no existe la casilla de sexo; infarto transfunde con Hb <10 (MINT 2023)", () => '
      'tepClase(0, false, false, false) === "bajo" && tepClase(0, false, true, false) === "intermedio-bajo" && tepClase(1, false, false, true) === "intermedio-bajo" && tepClase(0, false, true, true) === "intermedio-bajo" '
      '&& tepClase(1, false, true, true) === "intermedio-alto" && tepClase(3, true, false, false) === "alto" '
      '&& faIndicacion(2) === "indicada" && faIndicacion(1) === "considerar" && faIndicacion(0) === "ninguna" && !$("fa-fem") '
      '&& umbralTransfHb("sca") === 10 && umbralTransfHb("est") === 7],\n')
t2 = ('          ["v1.15 Fila 69 y 72: NaCl 3 % solo con síntomas (grave 150 mL en 20 min repetible, moderado 150 mL una vez, sin síntomas no); hiperkalemia con gluconato de calcio 10 % 30 mL (UKKA 2023); los 8 protocolos citan guía y año", () => { '
      'const g = naCl3Rec(120, 2), m = naCl3Rec(120, 1), n0 = naCl3Rec(120, 0); '
      'const hk = buildProtocolData("hiperk", {}).guide; '
      'return g.indexOf("150 mL") > -1 && g.indexOf("20 min") > -1 && g.indexOf("repetible") > -1 && m.indexOf("150 mL") > -1 && m.indexOf("una sola vez") > -1 && n0.indexOf("no está indicada") > -1 && naCl3Rec(130, 0) === "" && naCl3Rec(140, 2) === "" '
      '&& hk.indexOf("30 mL") > -1 && hk.indexOf("(10 mL)") === -1 && hk.indexOf("UK Kidney Association 2023") > -1 '
      '&& ["cad", "hiperk", "nac", "ivu", "ic", "epoc", "cirrosis", "alta"].every((p) => /^PROTOCOLO: [^\\n]*\\([^()\\n]*\\d{4}[^()\\n]*\\)/.test(buildProtocolData(p, {}).guide)); }],\n')
a = eol(s, "        const tests = [\n")
s = rep(s, a, a + eol(s, t1 + t2))
wr(H, s)

w = rd(W)
w = rep(w, "MI Assist v1.14 (Núcleo", "MI Assist v1.15 (Núcleo")
w = rep(w, 'const CACHE_NAME = "mi-assist-v1.14";', 'const CACHE_NAME = "mi-assist-v1.15";')
wr(W, w)
print("ok mi v1.15 (67 pruebas)")
