# Pedi Assist v1.16 -> v1.17: DECISIONES-MEDICO fila 67 completa (parte Pedi) + fila 72 (citas con guía y año). 6 dic 2026, «aprobado todo, adelante».
#  - Prednisolona: tope diario por edad (GINA 2025): <2 a 20 mg, 2–5 a 30 mg, 6–11 a 40 mg, >=12 a 50 mg. Metilprednisolona 1–2 mg/kg/día máx. 60 mg/día. Ipratropio 250 mcg c/20 min x 3.
#  - Metronidazol separado: giardiasis 15 mg/kg/día c/8 h máx. 250 mg/dosis x 5–7 d; amibiasis 35–50 mg/kg/día c/8 h máx. 750 mg/dosis x 7–10 d (la app calcula con 35).
#  - IVU < 3 meses: receta oral bloqueada, «hospitalizar». Faringitis: azitromicina 12 mg/kg/día x 5 d máx. 500 mg y antibiótico solo con prueba positiva (casilla nueva).
#  - Fármaco «Personalizado»: pide intervalo y muestra «sin tope verificado». Ictericia < 24 h: bilirrubina urgente y fototerapia según umbral (AAP 2022). Hoja PALS: D10 5 mL/kg (0.5 g/kg; PALS 2020).
#  - Fila 72: guía y año en cada protocolo, diarrea GPC SSA-156-08 y Plan B 50–100 mL/kg (fila 44), Wood-Downes sin atribuir a la AAP, GINA 2025, claves no confirmadas -> POR PRECISAR.
# Sin claves nuevas de localStorage ni cambios de estética. 65 -> 67 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump, add_test

H = os.path.join(ROOT, "apps", "pedi", "index.html"); W = os.path.join(ROOT, "apps", "pedi", "sw.js")
s = rd(H)
NL = "\r\n" if "\r\n" in s else "\n"

# ---------- versión y contador ----------
s = bump(s, [
    ('Pedi Assist v1.16 · Tema "Base44"', 'Pedi Assist v1.17 · Tema "Base44"'),
    ('<span class="pill-pre">PEDI · </span>v1.16</span>', '<span class="pill-pre">PEDI · </span>v1.17</span>'),
    ("<strong>Pedi Assist v1.16</strong>", "<strong>Pedi Assist v1.17</strong>"),
    ("Ajustes · Pedi Assist v1.16", "Ajustes · Pedi Assist v1.17"),
    ('version: "1.16", prefix: "ra_v1_"', 'version: "1.17", prefix: "ra_v1_"'),
    ("Autodiagnóstico determinístico (65 pruebas)", "Autodiagnóstico determinístico (67 pruebas)"),
    ("Ejecutar pruebas (65)", "Ejecutar pruebas (67)"),
    ("& 65 PRUEBAS", "& 67 PRUEBAS"),
    ("// 65 Pruebas Determinísticas", "// 67 Pruebas Determinísticas"),
])

# ---------- catálogo: prednisolona, metronidazol separado, azitromicina para faringitis ----------
s = rep(s, 'mgKgDay: 1, freq: 24, concMg: 15, concMl: 5, maxDoseMg: 40, maxDayMg: 60, note: "por la mañana 3–5 días" },',
        'mgKgDay: 1, freq: 24, concMg: 15, concMl: 5, maxDoseMg: 50, maxDayMg: 50, note: "por la mañana 3–5 días (tope por edad GINA 2025)" },')
old_metro = ('        metronidazol: { name: "Metronidazol susp. 250 mg/5 mL (30 mg/kg/día)", gen: "Metronidazol", pres: "suspensión 250 mg/5 mL", mgKgDay: 30, freq: 8, concMg: 250, concMl: 5, maxDoseMg: 500, maxDayMg: 1500, note: "giardiasis / amibiasis" },')
new_metro = ('        metronidazol_giardia: { name: "Metronidazol susp. 250 mg/5 mL · giardiasis (15 mg/kg/día)", gen: "Metronidazol", pres: "suspensión 250 mg/5 mL", mgKgDay: 15, freq: 8, concMg: 250, concMl: 5, maxDoseMg: 250, maxDayMg: 750, diasDef: 5, note: "giardiasis · 5–7 días" },' + NL +
             '        metronidazol_ameba: { name: "Metronidazol susp. 250 mg/5 mL · amibiasis (35–50 mg/kg/día)", gen: "Metronidazol", pres: "suspensión 250 mg/5 mL", mgKgDay: 35, freq: 8, concMg: 250, concMl: 5, maxDoseMg: 750, maxDayMg: 2250, diasDef: 7, note: "amibiasis · 7–10 días (la app calcula 35 mg/kg/día; el rango llega a 50)" },')
s = rep(s, old_metro, new_metro)
s = rep(s, '        azitromicina: { name: "Azitromicina susp. 200 mg/5 mL (10 mg/kg/día)"',
        '        azitromicina_faringo: { name: "Azitromicina susp. 200 mg/5 mL · faringitis (12 mg/kg/día × 5 días)", gen: "Azitromicina", pres: "suspensión 200 mg/5 mL", mgKgDay: 12, freq: 24, concMg: 200, concMl: 5, maxDoseMg: 500, maxDayMg: 500, diasDef: 5, note: "1 vez al día por 5 días" },' + NL +
        '        azitromicina: { name: "Azitromicina susp. 200 mg/5 mL (10 mg/kg/día)"')
s = rep(s, 'RA_CAT_DIRECTO = ["ibuprofeno", "azitromicina", "cefalexina", "cefixima", "clindamicina", "metronidazol", "prednisolona"',
        'RA_CAT_DIRECTO = ["ibuprofeno", "azitromicina", "cefalexina", "cefixima", "clindamicina", "prednisolona"')
s = rep(s, 'rxState.items.push({ key: k, dias: 5, nota: "" });', 'rxState.items.push({ key: k, dias: PEDI_MEDS[k].diasDef || 5, nota: "" });')

# ---------- computePediDose: tope por edad de prednisolona y Personalizado con intervalo ----------
s = rep(s, eol(s, "      const calcSummaries = {};\n"), eol(s,
    "      /* Pura (v1.17, fila 67): tope diario de prednisolona por edad, GINA 2025: <2 a 20 mg, 2–5 a 30 mg, 6–11 a 40 mg, >=12 a 50 mg */\n"
    "      function prednisolonaTopeGina(ageMonths) { return ageMonths < 24 ? 20 : ageMonths < 72 ? 30 : ageMonths < 144 ? 40 : 50; }\n"
    "      /* Pura (v1.17, fila 67): IVU en menores de 3 meses no lleva receta oral: se hospitaliza */\n"
    "      function ivuOralBloqueada(ageMonths) { return Number.isFinite(ageMonths) && ageMonths < 3; }\n"
    "      const calcSummaries = {};\n"))
s = rep(s, "          freq = 8; concMg = customCfg.concMg || 1; concMl = customCfg.concMl || 1;\n".replace("\n", NL),
        ("          freq = Number(customCfg.freq) > 0 ? Number(customCfg.freq) : 0; concMg = customCfg.concMg || 1; concMl = customCfg.concMl || 1;\n"
         "          if (!(freq > 0)) return { needsFreq: true, m, warns: [\"⚠️ Captura el intervalo (cada cuántas horas) para calcular la dosis diaria. Sin tope verificado.\"] };\n").replace("\n", NL))
s = rep(s, "          maxDay = m.maxDayMg || Infinity;\n".replace("\n", NL),
        ("          maxDay = m.maxDayMg || Infinity;\n"
         "          if (medKey === \"prednisolona\" && Number.isFinite(ageMonths)) { maxDose = maxDay = prednisolonaTopeGina(ageMonths); }\n").replace("\n", NL))
s = rep(s, '        if (capped) warns.push("⚠️ Tope máximo adulto aplicado (" + Math.round(doseMg) + " mg/toma).");',
        '        if (capped) warns.push(medKey === "prednisolona" ? "⚠️ Tope por edad (GINA 2025) aplicado: " + Math.round(doseMg) + " mg/día." : "⚠️ Tope máximo adulto aplicado (" + Math.round(doseMg) + " mg/toma).");' + NL +
        '        if (medKey === "prednisolona" && !Number.isFinite(ageMonths)) warns.push("⚠️ Captura la edad: el tope diario de prednisolona depende de ella (GINA 2025: <2 a 20 mg, 2–5 a 30 mg, 6–11 a 40 mg, ≥12 a 50 mg).");' + NL +
        '        if (m.custom) warns.push("⚠️ Sin tope verificado: este fármaco no tiene máximo por dosis ni por día en la app; confirma en la fuente antes de recetar.");')

# ---------- conversor: intervalo del Personalizado ----------
s = rep(s, '<div id="dos-custom-box" class="grid-3 hidden" style="margin-top:10px">', '<div id="dos-custom-box" class="grid-2 hidden" style="margin-top:10px">')
s = rep(s, '<label class="field">en (mL)<input type="number" class="dos-in" id="dos-c-ml" step="0.5" value="5" /></label>',
        '<label class="field">en (mL)<input type="number" class="dos-in" id="dos-c-ml" step="0.5" value="5" /></label>' + NL +
        '                <label class="field">Cada (horas)<input type="number" class="dos-in" id="dos-c-int" step="1" min="1" max="48" placeholder="Intervalo" /></label>')
s = rep(s, 'concMl: parseFloat($("dos-c-ml").value) });', 'concMl: parseFloat($("dos-c-ml").value), freq: parseFloat($("dos-c-int").value) });')
s = rep(s, 'if (!r || r.textOnly) { $("dos-ml").textContent = "--";', 'if (!r || r.textOnly || r.needsFreq) { $("dos-ml").textContent = "--";')
s = rep(s, '$("dos-dia").textContent = "--"; $("dos-res").innerHTML = ""; return; }',
        '$("dos-dia").textContent = "--"; $("dos-res").className = r && r.needsFreq ? "alert warn" : "alert"; $("dos-res").innerHTML = r && r.needsFreq ? escapeHtml(r.warns[0]) : ""; return; }')
s = rep(s, '$("dos-tope").textContent = r.capped ? "Tope aplicado" : (r.m.concMg + " mg/" + r.m.concMl + " mL");',
        '$("dos-tope").textContent = r.capped ? "Tope aplicado" : r.m.custom ? "sin tope verificado" : (r.m.concMg + " mg/" + r.m.concMl + " mL");')
s = rep(s, 'if (!r) return { title: "", line: "", total: "", warns: [] };', 'if (!r || r.needsFreq) return { title: "", line: "", total: "", warns: [] };')

# ---------- PALS: D10 5 mL/kg ----------
s = rep(s, "const dext10 = Math.round(peso * 2.5); // 2–5 mL/kg D10%", "const dext10 = Math.round(peso * 5); // 5 mL/kg D10% (0.5 g/kg; PALS 2020), fila 67")
s = rep(s, '["Hipoglucemia Dextrosa 10 %", r.dext10 + " mL IV (2–5 mL/kg)"]', '["Hipoglucemia Dextrosa 10 %", r.dext10 + " mL IV (5 mL/kg = 0.5 g/kg · PALS 2020)"]')

# ---------- asma: metilprednisolona, ipratropio, prednisolona por edad ----------
s = rep(s, "<strong>Bromuro de Ipratropio</strong> + Metilprednisolona 1–2 mg/kg IV +",
        "<strong>Bromuro de Ipratropio</strong> 250 mcg c/20 min × 3 + Metilprednisolona 1–2 mg/kg/día IV (máx. 60 mg/día) +")
s = rep(s, "<strong>Prednisolona 1–2 mg/kg VO</strong> (máx 40–60 mg) + Ipratropio si poca respuesta.",
        "<strong>Prednisolona 1–2 mg/kg/día VO</strong> (tope diario por edad, GINA 2025: &lt;2 a 20 mg, 2–5 a 30 mg, 6–11 a 40 mg, &ge;12 a 50 mg) + Ipratropio 250 mcg c/20 min × 3 si poca respuesta.")
s = rep(s, r'• Corticoide oral: Prednisolona 1–2 mg/kg/día (máx 40–60 mg) × 3–5 días.\n• Grave: añadir Ipratropio + O₂ + MgSO₄ 50 mg/kg IV (máx 2 g).";',
        r'• Corticoide oral: Prednisolona 1–2 mg/kg/día × 3–5 días; tope diario por edad (GINA 2025): <2 a 20 mg, 2–5 a 30 mg, 6–11 a 40 mg, ≥12 a 50 mg.\n• Ipratropio 250 mcg c/20 min × 3 dosis (con el salbutamol, en crisis moderada-grave).\n• Grave: añadir O₂ + Metilprednisolona IV 1–2 mg/kg/día (máx. 60 mg/día) + MgSO₄ 50 mg/kg IV (máx 2 g).\nGuía: GINA 2025.";')

# ---------- ictericia < 24 h ----------
s = rep(s, "solicitar Bilirrubina total/directa, grupo/Rh, Coombs directo, BH/reticulocitos e iniciar <strong>fototerapia intensiva</strong> inmediata.",
        "solicitar <strong>bilirrubina sérica o transcutánea urgente</strong> y <strong>fototerapia según umbral (AAP 2022)</strong>; además bilirrubina total/directa, grupo/Rh, Coombs directo y BH/reticulocitos.")

# ---------- fila 72: textos con guía y año ----------
s = rep(s, "OMS / GPC IMSS-156-08 Diarrea Aguda en Pediatría: Plan A (VSO tras cada evacuación), Plan B (VSO 75–100 mL/kg en 4 h),",
        "OMS / GPC SSA-156-08 Diarrea Aguda en Pediatría (actualización GPC-SS-156-24: POR PRECISAR): Plan A (VSO tras cada evacuación), Plan B (VSO 50–100 mL/kg en 4 h, NOM-031-SSA2-1999),")
s = rep(s, 'Vida Suero Oral 75–100 mL/kg en 4 horas = <strong>" + Math.round(p * 75) + " a " + Math.round(p * 100) + " mL</strong> en tomas fraccionadas c/20–30 min (" + Math.round((p * 75) / 8) + " mL cada 30 min).',
        'Vida Suero Oral 50–100 mL/kg en 4 horas = <strong>" + Math.round(p * 50) + " a " + Math.round(p * 100) + " mL</strong> en tomas fraccionadas c/20–30 min (" + Math.round((p * 50) / 8) + " mL cada 30 min).')
s = rep(s, "AAP Bronchiolitis Guidelines (1–3 leve, 4–7 moderada, &ge;8 grave): soporte",
        "Escala Wood-Downes-Ferrés (0–3 leve, 4–7 moderada, &ge;8 grave; escala clínica, no es una escala de la AAP). Manejo según AAP 2014 (Bronquiolitis): soporte")
s = rep(s, "Smith et al., Arch Pediatr Adolesc Med 2002; GINA 2024:", "Smith et al. 2002 (Pulmonary Score); GINA 2025:")
s = rep(s, "Harriet Lane Handbook &amp; GPC Pediatría México.", "Harriet Lane Handbook (edición: POR PRECISAR) &amp; GPC Pediatría México (clave: POR PRECISAR).")

# ---------- protocolos: guía y año, faringitis, IVU, diarrea ----------
s = rep(s, r"\n• Primera línea: Amoxicilina 50 mg/kg/día VO c/12h × 10 días (alergia BL: Azitromicina 10–12 mg/kg/día × 5 d o Clindamicina).",
        r"\n• Antibiótico solo con prueba rápida o cultivo positivo para S. pyogenes.\n• Primera línea: Amoxicilina 50 mg/kg/día VO c/12h × 10 días (alergia BL: Azitromicina 12 mg/kg/día × 5 d, máx. 500 mg, o Clindamicina).")
s = rep(s, r'(canIbu ? " ± Ibuprofeno 10 mg/kg/dosis c/8h." : " (⛔ sin Ibuprofeno en <6 meses).");',
        r'(canIbu ? " ± Ibuprofeno 10 mg/kg/dosis c/8h." : " (⛔ sin Ibuprofeno en <6 meses).") + "\nGuía: IDSA 2012 (faringitis por estreptococo del grupo A). GPC mexicana: POR PRECISAR.";')
s = rep(s, 'const abx = c.alergiaBL ? "azitromicina" : "amoxi_250";' + NL + '          const items = [it(abx, c.alergiaBL ? 5 : 10), it(paraKey, 5)];',
        'const abx = c.alergiaBL ? "azitromicina_faringo" : "amoxi_250";' + NL +
        '          const items = c.strepPos ? [it(abx, c.alergiaBL ? 5 : 10), it(paraKey, 5)] : [it(paraKey, 5)];')
s = rep(s, 'return { title: "Faringoamigdalitis Bacteriana (GAS)", diag: "Faringoamigdalitis aguda bacteriana", guide: g, items, indic:',
        'return { title: "Faringoamigdalitis Bacteriana (GAS)", diag: "Faringoamigdalitis aguda bacteriana", guide: g, items, aviso: c.strepPos ? "" : "⛔ Antibiótico NO incluido: la faringoamigdalitis solo lleva antibiótico con prueba rápida o cultivo positivo para S. pyogenes. Marca la casilla cuando sea positiva.", indic:')
s = rep(s, r'\n• Analgesia obligatoria desde la primera consulta.";', r'\n• Analgesia obligatoria desde la primera consulta.\nGuía: AAP 2013 (otitis media aguda). GPC mexicana: POR PRECISAR.";')
s = rep(s, r'\n• Reevaluación obligatoria a las 48 horas.";', r'\n• Reevaluación obligatoria a las 48 horas.\nGuía: IDSA/PIDS 2011 (neumonía adquirida en la comunidad pediátrica). GPC mexicana: POR PRECISAR.";')
s = rep(s, r"• Pilar: Vida Suero Oral (Plan A/B OMS) + alimentación habitual temprana.", r"• Pilar: Vida Suero Oral (Plan A/B OMS; Plan B: 50–100 mL/kg en 4 h) + alimentación habitual temprana.")
s = rep(s, r'NO antibióticos de rutina ni antidiarreicos (loperamida contraindicada).";',
        r'NO antibióticos de rutina ni antidiarreicos (loperamida contraindicada).\nGuía: GPC SSA-156-08 (diarrea aguda en pediatría; actualización: POR PRECISAR) y OMS. NOM-031-SSA2-1999.";')
s = rep(s, r'observación mínima 3–4 horas.";', r'observación mínima 3–4 horas.\nGuía: POR PRECISAR (guía y año del manejo del crup). Escala de Westley.";')
s = rep(s, 'const abx = (Number.isFinite(ageM) && ageM < 6) ? "cefalexina" : "cefixima";' + NL + '          const items = [it(abx, 7), it(paraKey, 5)];',
        'const abx = (Number.isFinite(ageM) && ageM < 6) ? "cefalexina" : "cefixima";' + NL +
        '          const bloqueaOral = ivuOralBloqueada(ageM);' + NL +
        '          const items = bloqueaOral ? [] : [it(abx, 7), it(paraKey, 5)];')
s = rep(s, r'const g = "PROTOCOLO: IVU PEDIÁTRICA (" + p + " kg)\n• Tomar EGO',
        r'const g = "PROTOCOLO: IVU PEDIÁTRICA (" + p + " kg)" + (bloqueaOral ? "\n⛔ MENOR DE 3 MESES: receta oral BLOQUEADA. Hospitalizar para valoración y antibiótico IV." : "") + "\n• Tomar EGO')
s = rep(s, r"• Oral (>2–3 meses, sin sepsis, tolera VO)", r"• Oral (≥3 meses, sin sepsis, tolera VO)")
s = rep(s, r'• Menores de 2–3 meses o aspecto tóxico: hospitalización + antibiótico IV.";',
        r'• Menores de 3 meses o aspecto tóxico: hospitalizar + antibiótico IV (sin receta oral).\nGuía: AAP 2011 (IVU febril de 2 a 24 meses; reafirmada 2016). GPC mexicana: POR PRECISAR.";')
s = rep(s, 'return { title: "IVU Pediátrica", diag: "Infección de vías urinarias pediátrica", guide: g, items, indic:',
        'return { title: "IVU Pediátrica", diag: "Infección de vías urinarias pediátrica", guide: g, items, bloqueo: bloqueaOral ? "⛔ Menor de 3 meses: receta oral BLOQUEADA. Hospitalizar." : "", indic:')
s = rep(s, r'Clindamicina 30 mg/kg/día c/8h).";', r'Clindamicina 30 mg/kg/día c/8h).\nGuía: IDSA 2014 (infecciones de piel y tejidos blandos). GPC mexicana: POR PRECISAR.";')

# ---------- contexto, avisos y bloqueo en la receta ----------
s = rep(s, '          penRec: $("rx-pen-rec").checked\n'.replace("\n", NL), '          penRec: $("rx-pen-rec").checked,\n          strepPos: !!($("rx-strep-pos") && $("rx-strep-pos").checked)\n'.replace("\n", NL))
s = rep(s, '<label class="check-pill"><input type="checkbox" id="rx-pen-rec" /> Uso reciente de amoxicilina (&lt;30 d)</label>',
        '<label class="check-pill"><input type="checkbox" id="rx-pen-rec" /> Uso reciente de amoxicilina (&lt;30 d)</label>' + NL +
        '              <label class="check-pill"><input type="checkbox" id="rx-strep-pos" /> Prueba rápida o cultivo positivo para S. pyogenes (faringitis)</label>')
s = rep(s, '["rx-peso", "rx-edad", "rx-euni", "rx-alergia", "rx-pen-rec"].forEach', '["rx-peso", "rx-edad", "rx-euni", "rx-alergia", "rx-pen-rec", "rx-strep-pos"].forEach')
s = rep(s, 'const rxState = { items: [], diag: "", indic: "", edited: false };', 'const rxState = { items: [], diag: "", indic: "", edited: false, bloqueo: "", aviso: "" };')
s = rep(s, "        const data = buildProtocolData(activeProto, ctx);\n".replace("\n", NL),
        "        const data = buildProtocolData(activeProto, ctx);\n        rxState.bloqueo = data.bloqueo || \"\"; rxState.aviso = data.aviso || \"\";\n".replace("\n", NL))
s = rep(s, '$("rx-receta-alerts").innerHTML = warns.map(',
        '$("rx-receta-alerts").innerHTML = [rxState.bloqueo, rxState.aviso].filter(Boolean).map((w) => \'<div class="alert danger">\' + escapeHtml(w) + "</div>").join("") + warns.map(')
s = rep(s, "        if (!st || !Array.isArray(st.items) || st.items.length === 0) return false;\n".replace("\n", NL),
        "        if (!st || !Array.isArray(st.items) || st.items.length === 0 || st.bloqueo) return false;\n".replace("\n", NL))
s = rep(s, "function raRefreshBtn() { const b = $(\"btn-receta-recetario\"); if (b) b.disabled = !raRecetarioEnabled({ items: rxState.items }, getRxCtx()); }",
        "function raRefreshBtn() { const b = $(\"btn-receta-recetario\"); if (b) b.disabled = !raRecetarioEnabled({ items: rxState.items, bloqueo: rxState.bloqueo }, getRxCtx()); }")
s = rep(s, "const st = { items: s.items || rxState.items };", "const st = { items: s.items || rxState.items, bloqueo: s.items ? \"\" : rxState.bloqueo };")

# ---------- prueba existente que fija un valor viejo (Personalizado sin intervalo) ----------
s = rep(s, '["Personalizado 10 mg/kg, 200 mg/5 mL en 20 kg = 5.0 mL", () => round1(computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5 }).ml) === 5.0],',
        '["Personalizado 10 mg/kg, 200 mg/5 mL, cada 8 h en 20 kg = 5.0 mL", () => round1(computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5, freq: 8 }).ml) === 5.0],')

# ---------- pruebas nuevas (2) ----------
t1 = ('          ["v1.17 Dosis fila 67: prednisolona con tope diario por edad (GINA 2025: 18 m 20 mg, 4 a 30 mg, 9 a 40 mg, 14 a 50 mg en 50 kg); metronidazol giardiasis 15 mg/kg/día (tope 250 mg) y amibiasis 35 mg/kg/día (tope 750 mg); '
      'Personalizado pide intervalo y avisa «sin tope verificado»; PALS D10 20 kg = 100 mL (5 mL/kg)", () => {\n'
      '            const pr = (m) => computePediDose(50, "prednisolona", m, {});\n'
      '            const g = computePediDose(60, "metronidazol_giardia", 96, {}), g2 = computePediDose(20, "metronidazol_giardia", 60, {}), a = computePediDose(80, "metronidazol_ameba", 180, {}), a2 = computePediDose(40, "metronidazol_ameba", 120, {});\n'
      '            const c0 = computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5 }), c1 = computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5, freq: 8 });\n'
      '            return prednisolonaTopeGina(23) === 20 && prednisolonaTopeGina(24) === 30 && prednisolonaTopeGina(71) === 30 && prednisolonaTopeGina(72) === 40 && prednisolonaTopeGina(143) === 40 && prednisolonaTopeGina(144) === 50 &&\n'
      '              pr(18).doseMg === 20 && pr(18).capped === true && pr(48).doseMg === 30 && pr(108).doseMg === 40 && pr(168).doseMg === 50 && !pr(168).capped && !PEDI_MEDS.metronidazol &&\n'
      '              g.doseMg === 250 && g.capped === true && g2.doseMg === 100 && g2.freq === 8 && a.doseMg === 750 && a.capped === true && Math.round(a2.doseMg) === 467 && !a2.capped &&\n'
      '              c0.needsFreq === true && c0.warns[0].indexOf("intervalo") >= 0 && c1.warns.some((w) => w.indexOf("Sin tope verificado") >= 0) && c1.freq === 8 &&\n'
      '              computePals(20, 5).dext10 === 100 && computePals(10, 2).dext10 === 50;\n'
      '          }],\n')
t2 = ('          ["v1.17 Protocolos fila 67 y 72: IVU <3 meses sin receta oral y con «hospitalizar»; faringitis sin prueba positiva no lleva antibiótico y con prueba positiva y alergia BL usa azitromicina 12 mg/kg (tope 500 mg); '
      'cada protocolo cita guía y año o POR PRECISAR; ictericia <24 h pide bilirrubina urgente y fototerapia según umbral (AAP 2022)", () => {\n'
      '            const ivu2 = buildProtocolData("ivu", { peso: 4, ageMonths: 2, alergiaBL: false }), ivu4 = buildProtocolData("ivu", { peso: 6, ageMonths: 4, alergiaBL: false });\n'
      '            const f0 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: true, strepPos: false }), f1 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: true, strepPos: true });\n'
      '            const f2 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: false, strepPos: true }), z = computePediDose(20, "azitromicina_faringo", 72, {}), z2 = computePediDose(50, "azitromicina_faringo", 144, {});\n'
      '            const protos = ["faringo", "oma", "nac", "gepi", "crup", "asma", "ivu", "piel"];\n'
      '            const citas = protos.every((p) => { const gd = buildProtocolData(p, { peso: 12, ageMonths: 36, alergiaBL: false, penRec: false, strepPos: true }).guide; return /\\nGuía: /.test(gd) && /(\\d{4}|POR PRECISAR)/.test(gd.split("\\nGuía: ")[1]); });\n'
      '            const hrsEl = $("ict-hrs"), antes = hrsEl.value; hrsEl.value = "12"; calcIcter(); const ict = $("ict-res").textContent; hrsEl.value = antes; calcIcter();\n'
      '            return ivu2.items.length === 0 && /Hospitalizar/.test(ivu2.bloqueo) && /BLOQUEADA/.test(ivu2.guide) && ivu4.items.length === 2 && !ivu4.bloqueo && ivuOralBloqueada(2.9) === true && ivuOralBloqueada(3) === false &&\n'
      '              raRecetarioEnabled({ items: [{ key: "paracetamol_jar", dias: 3 }], bloqueo: ivu2.bloqueo }, { peso: 4, ageMonths: 2 }) === false &&\n'
      '              f0.items.every((i) => i.key !== "azitromicina_faringo" && i.key !== "amoxi_250") && /prueba rápida o cultivo positivo/.test(f0.aviso) && f1.items[0].key === "azitromicina_faringo" && f1.items[0].dias === 5 && f2.items[0].key === "amoxi_250" && !f1.aviso &&\n'
      '              Math.round(z.doseMg) === 240 && z2.doseMg === 500 && z2.capped === true && citas && buildProtocolData("asma", { peso: 12, ageMonths: 36 }).guide.indexOf("GINA 2025") >= 0 &&\n'
      '              ict.indexOf("bilirrubina sérica o transcutánea urgente") >= 0 && ict.indexOf("fototerapia según umbral (AAP 2022)") >= 0 && ict.indexOf("fototerapia intensiva") < 0;\n'
      '          }],\n')
s = add_test(s, "        const tests = [\n", t1 + t2)
wr(H, s)

w = rd(W)
w = rep(w, "Pedi Assist v1.16 (Núcleo", "Pedi Assist v1.17 (Núcleo")
w = rep(w, 'const CACHE_NAME = "pedi-assist-v1.16";', 'const CACHE_NAME = "pedi-assist-v1.17";')
wr(W, w)
print("ok pedi v1.17 (67 pruebas)")
