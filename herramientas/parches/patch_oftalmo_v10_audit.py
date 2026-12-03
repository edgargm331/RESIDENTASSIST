#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Oftalmo Assist v1.0 (correcciones de la auditoria clinica, sin subir version).

Se aplica sobre apps/oftalmo/index.html ya generado por build_oftalmo_v10.py (ese generador depende de las
lineas de MG v1.3 y ya no se puede reejecutar porque MG avanzo a v1.4). Cada cambio es rep() con conteo.
Privacidad: stripForAi, detectPii (expediente, fecha de nacimiento), entrega sin folio, texto de la ficha, aviso biometrico.
Dosis: manitol, acetazolamida, timolol, pilocarpina, ACG (esteroides), OACR, conjuntivitis, logMAR, APP_META.id.
Uso: patch_oftalmo_v10_audit.py <repo residentassist>
"""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
p = root / "apps" / "oftalmo" / "index.html"
h = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    global h
    c = h.count(old)
    assert c == count, "oftalmo audit: se esperaban %d y hay %d: %r" % (count, c, old[:100])
    h = h.replace(old, new)


def rep_line(prefix, new):
    """Reemplaza la unica linea que empieza con prefix (tras la sangria) por new."""
    global h
    ls = h.split("\n")
    idx = [i for i, l in enumerate(ls) if l.startswith(prefix)]
    assert len(idx) == 1, "oftalmo audit: %d lineas con %r" % (len(idx), prefix)
    ls[idx[0]] = new
    h = "\n".join(ls)


# ===================================================================== 14. APP_META.id
rep('id: "oftalmo", name: "Oftalmo Assist"', 'id: "oftalmo-assist", name: "Oftalmo Assist"')

# ===================================================================== 1. stripForAi + IA
rep("      function detectPii(text) {", r'''      /* Pura: lo que viaja a la IA no lleva el folio ni las lineas Elabora:, Unidad: y Céd. (nombre y cédula del médico, unidad) */
      let aiElaboraLine = "";
      function stripForAi(text, folio) {
        const folios = (Array.isArray(folio) ? folio : [folio]).map((x) => String(x == null ? "" : x).trim()).filter(Boolean);
        const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
        const AN = "A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ";
        return String(text == null ? "" : text).split("\n").filter((l) => !/^\s*(Elabora:|Unidad\b[^:\n]*:|Céd\.)/i.test(l)).map((l) => {
          if (!folios.length) return l;
          if (/^\s*Identificación:/i.test(l)) {
            /* en Identificación: se quita solo el segmento « | <folio> » (las alergias se conservan: son clínicas) */
            const partes = l.split(" | ");
            return partes.filter((seg, i) => i === 0 || folios.indexOf(seg.trim()) === -1).join(" | ");
          }
          let had = false;
          folios.forEach((fo) => {
            if (fo.length < 4) return; /* folios cortos no se borran fuera de Identificación: corromperían cifras (FC 83) */
            const re = new RegExp("(^|[^" + AN + "])" + esc(fo) + "(?![" + AN + "])", "g");
            if (re.test(l)) { had = true; l = l.replace(re, "$1"); }
          });
          if (!had) return l;
          l = l.replace(/\s*\|(?:\s*\|)+/g, " |");
          l = l.replace(/\s+\|\s*$/, "").replace(/^(\s*[^|\n]*:)\s*\|\s*/, "$1 ");
          return l.replace(/(\S)[ \t]{2,}/g, "$1 ").replace(/[ \t]+$/, "");
        }).join("\n");
      }
      function detectPii(text) {''')
rep('        if (/\\S+@\\S+\\.\\S+/.test(text)) hits.push("correo electrónico");\n',
    '        if (/\\S+@\\S+\\.\\S+/.test(text)) hits.push("correo electrónico");\n'
    '        if (/\\b(exp(ediente)?\\.?|no\\.?\\s*exp\\.?)\\s*[:#]?\\s*\\d{3,}/i.test(text)) hits.push("número de expediente");\n'
    '        if (/\\b(nac(imiento)?|f\\.?\\s*n\\.?)\\b[^\\n\\d]{0,15}\\d{1,2}\\s*[\\/.-]\\s*\\d{1,2}\\s*[\\/.-]\\s*\\d{2,4}/i.test(text)) hits.push("fecha de nacimiento");\n')

rep('        const base = $("nota-output").value.trim() || buildNom004Note();\n        const pii = detectPii(base);\n',
    '        const base = $("nota-output").value.trim() || buildNom004Note();\n'
    '        const baseAi = stripForAi(base, [$("nota-folio").value, getActiveFicha()?.folio]); /* a la IA: sin folio ni Elabora/Unidad/Céd. */\n'
    '        aiElaboraLine = (base.match(/^[ \\t]*Elabora:.*$/im) || [""])[0].trim();\n'
    '        const pii = detectPii(baseAi);\n')
rep("            prompt: base\n          });", "            prompt: baseAi\n          });")
rep('        $("nota-output").value = $("ai-diff-proposed").value;\n',
    '        {\n'
    '          let prop = $("ai-diff-proposed").value.trim();\n'
    '          if (aiElaboraLine && !/^\\s*Elabora:/im.test(prop)) prop += "\\n" + aiElaboraLine; /* la línea Elabora vuelve al final */\n'
    '          $("nota-output").value = prop;\n'
    '        }\n')

# ===================================================================== 3. entrega sin folio
rep('(f.sexo || "--") + ") " + (f.folio ? "[" + f.folio + "] " : "") + "— Dx: " + (f.dx || "Por definir") + (f.alergias ? " | Alergias: " + f.alergias : ""));',
    '(f.sexo || "--") + ") — Dx: " + (f.dx || "Por definir"));')
rep("Al copiar para WhatsApp solo se incluyen iniciales (privacidad LFPDPPP).",
    "La entrega lleva solo iniciales, edad, sexo y diagnóstico: sin folio, nombre ni alergias (privacidad LFPDPPP).")

# ===================================================================== 4. texto de la ficha
rep("Nombre y expediente nunca se envían a la IA.",
    "Al pulir con IA se quitan el folio, el nombre del médico, su cédula y la unidad; no escribas nombres ni datos de contacto en el dictado.")

# ===================================================================== 5. Vision: aviso biometrico
rep('(OCR → alertas)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>\n            </label>\n',
    '(OCR → alertas)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>\n            </label>\n'
    '            <div id="vision-bio-warn" class="alert warn"><strong>Segmento anterior:</strong> el iris y la zona periocular son datos biométricos. Recorta solo la lesión; no incluyas el rostro.</div>\n')
rep('      $("vision-pii-confirm").addEventListener("change", updateVisionRunGate);\n',
    '      $("vision-pii-confirm").addEventListener("change", updateVisionRunGate);\n'
    '      const visionBio = () => $("vision-bio-warn").classList.toggle("hidden", $("vision-mode").value !== "ant");\n'
    '      $("vision-mode").addEventListener("change", visionBio); visionBio();\n')

# ===================================================================== casillas de contraindicacion (Tratamiento y ficha)
rep('<label class="check-pill danger-pill"><input type="checkbox" id="rx-asma" /> Asma, EPOC o bloqueo AV</label>',
    '<label class="check-pill danger-pill"><input type="checkbox" id="rx-asma" /> Asma o EPOC</label>\n'
    '              <label class="check-pill danger-pill"><input type="checkbox" id="rx-brady" /> Bradicardia o bloqueo AV</label>\n'
    '              <label class="check-pill danger-pill"><input type="checkbox" id="rx-ic" /> Insuficiencia cardiaca o edema pulmonar</label>\n'
    '              <label class="check-pill danger-pill"><input type="checkbox" id="rx-deshid" /> Deshidratación o anuria</label>\n'
    '              <label class="check-pill danger-pill"><input type="checkbox" id="rx-hipok" /> Hipopotasemia</label>\n'
    '              <label class="check-pill danger-pill"><input type="checkbox" id="rx-acidosis" /> Acidosis hiperclorémica</label>')
rep('<label class="check-pill"><input type="checkbox" id="rx-hepato" /> Hepatopatía</label>',
    '<label class="check-pill"><input type="checkbox" id="rx-hepato" /> Hepatopatía (grave)</label>')
rep('asma: $("rx-asma").checked, hepato: $("rx-hepato").checked',
    'asma: $("rx-asma").checked, brady: $("rx-brady").checked, ic: $("rx-ic").checked, deshid: $("rx-deshid").checked,\n'
    '          hipok: $("rx-hipok").checked, acidosis: $("rx-acidosis").checked, hepato: $("rx-hepato").checked')
rep('"rx-embarazo", "rx-asma", "rx-hepato"].forEach',
    '"rx-embarazo", "rx-asma", "rx-brady", "rx-ic", "rx-deshid", "rx-hipok", "rx-acidosis", "rx-hepato"].forEach')
rep('<label class="check-pill danger-pill"><input type="checkbox" id="ficha-asma" /> Asma, EPOC o bloqueo AV</label>',
    '<label class="check-pill danger-pill"><input type="checkbox" id="ficha-asma" /> Asma o EPOC</label>\n'
    '          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-brady" /> Bradicardia o bloqueo AV</label>')
rep('$("ficha-asma").checked = !!f?.asma;', '$("ficha-asma").checked = !!f?.asma; $("ficha-brady").checked = !!f?.brady;')
rep('          asma: $("ficha-asma").checked,', '          asma: $("ficha-asma").checked,\n          brady: $("ficha-brady").checked,')
rep('        $("rx-asma").checked = !!f.asma;', '        $("rx-asma").checked = !!f.asma;\n        $("rx-brady").checked = !!f.brady;')

# ===================================================================== catalogo de dosis
rep_line("        moxi_oft: {",
    '        abx_topico: { gen: "Antibiótico tópico de amplio espectro (no fluoroquinolona)", pres: "solución o ungüento oftálmico", dosis: "Fármaco del Cuadro Básico POR PRECISAR; esquema según la ficha del producto (POR PRECISAR)", max: "POR PRECISAR según el fármaco elegido", maxMg: null, ped: "POR PRECISAR según el fármaco elegido", renal: "Sin ajuste (uso tópico)", rx: true },\n'
    '        moxi_oft: { gen: "Moxifloxacino 0.5 %", pres: "solución oftálmica", dosis: "1 gota en el ojo afectado c/8 h por 7 días; solo para usuarios de lentes de contacto o casos graves", max: "3 gotas/día", maxMg: null, ped: "Desde 4 meses: misma dosis; menores de 4 meses POR PRECISAR", renal: "Sin ajuste (uso tópico)", rx: true, minEdad: 0.33 },')
rep_line("        acetazolamida: {",
    '        acetazolamida: { gen: "Acetazolamida", pres: "tabletas de 250 mg / ampolleta de 500 mg", dosis: "500 mg VO o IV una vez; después 250 mg VO c/6 h. El día 1 suma hasta 1,250 mg; tope 1,000 mg/24 h desde el día 2 (POR PRECISAR, decide el médico)", max: "1,250 mg el día 1; 1,000 mg/24 h desde el día 2 (POR PRECISAR)", maxMg: 1000, ped: "20–40 mg/kg/día c/6–8 h, tope 1 g/día (POR PRECISAR)", renal: "TFG 10–50 mL/min: c/12 h; TFG < 10: evitar (POR PRECISAR). Contraindicada con alergia a sulfonamidas, hepatopatía grave, hipopotasemia o acidosis hiperclorémica", rx: false },')
rep_line("        timolol: {",
    '        timolol: { gen: "Timolol 0.5 %", pres: "solución oftálmica", dosis: "En crisis: 1 gota en el ojo afectado; medir PIO a los 30–60 min; puede repetirse una vez en 1 h; mantenimiento c/12 h", max: "2 gotas en la primera hora; en mantenimiento 2 gotas/día", maxMg: null, ped: "POR PRECISAR (en niños se usa 0.25 %)", renal: "Sin ajuste (uso tópico). Contraindicado con asma, EPOC grave, bradicardia o bloqueo AV", rx: false },')
rep_line("        pilocarpina: {",
    '        pilocarpina: { gen: "Pilocarpina 1–2 %", pres: "solución oftálmica", dosis: "1 gota c/15 min × 2 cuando la PIO sea < 40 mmHg. No usar si el mecanismo no es bloqueo pupilar (StatPearls, EyeWiki)", max: "2 gotas en la fase inicial; no usar concentraciones > 4 %", maxMg: null, ped: "POR PRECISAR", renal: "Sin ajuste (uso tópico)", rx: false },')
rep_line("        manitol: {",
    '        manitol: { gen: "Manitol 20 %", pres: "solución IV", dosis: "1–2 g/kg IV en 30–45 min (manitol 20 %: 5 mL por g); la dosis inicial de 1 g/kg es POR PRECISAR para el médico", max: "2 g/kg por dosis (10 mL/kg)", maxMg: null, ped: "POR PRECISAR", renal: "Contraindicado con insuficiencia cardiaca, edema pulmonar, anuria, deshidratación o TFG < 30 mL/min", rx: false },')
rep_line("        prednisona: {",
    '        prednisona: { gen: "Prednisona", pres: "tabletas de 5 mg o 50 mg", dosis: "1 mg/kg/día VO en dosis única matutina; duración inicial POR PRECISAR; reducción gradual según reumatología (POR PRECISAR)", max: "60 mg/día (ACR permite hasta 80; POR PRECISAR)", maxMg: 60, ped: "No aplica (la arteritis de células gigantes es de personas ≥ 50 años)", renal: "Sin ajuste; vigilar glucosa y presión arterial", rx: true },')
rep_line("        metilpred: {",
    '        metilpred: { gen: "Metilprednisolona", pres: "frasco ámpula de 500 mg o 1 g", dosis: "500–1000 mg IV c/24 h × 3 días (ACR 2021 contempla 3–5; POR PRECISAR) y después prednisona", max: "1000 mg/día", maxMg: 1000, ped: "No aplica", renal: "Sin ajuste; vigilar glucosa, presión arterial y electrólitos", rx: false },')

# ===================================================================== protocolos
rep("AAO Preferred Practice Pattern «Conjunctivitis» (2018)", "AAO Conjunctivitis PPP 2023", 5)
rep("(AAO PPP Conjunctivitis 2018, criterios de referencia)", "(AAO Conjunctivitis PPP 2023, criterios de referencia)")
rep('items: ["moxi_oft", "lagrimas"],', 'items: ["abx_topico", "moxi_oft", "lagrimas"],\n          rxItems: ["abx_topico", "lagrimas"],')
rep('"Basta un antibiótico tópico de amplio espectro; ninguno es superior a los demás.",',
    '"Ningún antibiótico tópico es superior a los demás. Primera opción: un antibiótico tópico de amplio espectro que no sea fluoroquinolona (fármaco del Cuadro Básico: POR PRECISAR).",')
rep('"Con lentes de contacto: suspéndelos y refiere (riesgo de queratitis).",',
    '"Moxifloxacino 0.5 % solo para usuarios de lentes de contacto o casos graves: suspende los lentes y refiere (riesgo de queratitis).",')
rep('indic: "Aplica las gotas completas por 7 días. Acude', 'indic: "Aplica las gotas como se indicó y completa el tratamiento. Acude')
rep('"Pilocarpina solo cuando la PIO ya bajó y el iris deje de estar isquémico (esquema POR PRECISAR).",',
    '"Pilocarpina 1–2 %, 1 gota c/15 min × 2, cuando la PIO sea < 40 mmHg y el mecanismo sea bloqueo pupilar; no usar concentraciones > 4 %.",')
rep('items: ["acetazolamida"],', 'items: [],')
rep('"Refiere de inmediato a oftalmología y a un centro con atención de EVC (ventana terapéutica corta, POR PRECISAR).",',
    '"Refiere de inmediato a un centro de EVC (trombólisis ≤ 4.5 h) y avisa a oftalmología.",')
rep('"Masaje ocular y acetazolamida: evidencia limitada; indicación a criterio del médico (POR PRECISAR).",',
    '"Masaje ocular y acetazolamida: no recomendados (AAO-HNSF/AHA-ASA 2021).",')
rep('"Pérdida visual establecida o inminente: pulsos de metilprednisolona IV. Sin pérdida visual: prednisona oral.",',
    '"Pérdida visual establecida o inminente: metilprednisolona 500–1000 mg IV c/24 h × 3 días (ACR 2021 contempla 3–5; POR PRECISAR) y después prednisona 1 mg/kg/día. Sin pérdida visual: prednisona oral.",')

# ---- guia: mL de manitol, prednisona por peso, protocolos sin fármaco, rxItems
rep('        lines.push("", "DOSIS (con máximo, ajuste pediátrico y renal):");\n',
    '        lines.push("", "DOSIS (con máximo, ajuste pediátrico y renal):");\n'
    '        if (!p.items.length) lines.push("• Sin fármaco recomendado en primer contacto: referir de inmediato.");\n')
rep('(15 mg/kg, tope 500 mg).");\n',
    '(15 mg/kg, tope 500 mg).");\n'
    '        if (pesoOk && p.items.indexOf("manitol") !== -1) {\n'
    '          const m1 = manitolMl(c.peso, 1), m2 = manitolMl(c.peso, 2);\n'
    '          lines.push("• Manitol 20 % para " + c.peso + " kg: 1 g/kg = " + m1.g + " g (" + m1.ml + " mL); 2 g/kg = " + m2.g + " g (" + m2.ml + " mL), en 30–45 min (dosis inicial POR PRECISAR).");\n'
    '        }\n'
    '        if (pesoOk && p.items.indexOf("prednisona") !== -1) lines.push("• Prednisona para " + c.peso + " kg: 1 mg/kg/día = " + prednisonaMg(c.peso) + " mg en dosis única (tope 60 mg; ACR permite hasta 80, POR PRECISAR).");\n')
rep('items: p.items.slice(), indic: p.indic };', 'items: p.items.slice(), rxItems: (p.rxItems || p.items).slice(), indic: p.indic };')
rep('rxState.items = data.items.filter((k) => OFT_DRUGS[k].rx)', 'rxState.items = data.rxItems.filter((k) => OFT_DRUGS[k].rx)')
rep("      /* Pura: advertencias de dosis por paciente",
    '      /* Puras: manitol 20 % (0.2 g/mL, 5 mL por g) y prednisona 1 mg/kg/día con tope de 60 mg */\n'
    '      function manitolMl(peso, gKg) { peso = Number(peso); gKg = Number(gKg); if (!(peso > 0) || !(gKg > 0)) return null; const g = Math.round(peso * gKg * 10) / 10; return { g, ml: Math.round(g * 5) }; }\n'
    '      function prednisonaMg(peso) { peso = Number(peso); return peso > 0 ? Math.min(Math.round(peso), 60) : NaN; }\n'
    "      /* Pura: advertencias de dosis por paciente")

# ---- advertencias
rep('          if (ctx.sulfa) w.push("⛔ ALERGIA: la acetazolamida es una sulfonamida; no usar con alergia a sulfonamidas.");\n',
    '          if (ctx.sulfa) w.push("⛔ ALERGIA: la acetazolamida es una sulfonamida; no usar con alergia a sulfonamidas.");\n'
    '          if (ctx.hepato) w.push("⛔ HEPÁTICO: acetazolamida contraindicada con hepatopatía grave.");\n'
    '          if (ctx.hipok) w.push("⛔ ELECTROLITOS: acetazolamida contraindicada con hipopotasemia.");\n'
    '          if (ctx.acidosis) w.push("⛔ ÁCIDO-BASE: acetazolamida contraindicada con acidosis hiperclorémica.");\n')
rep('if (has("timolol") && ctx.asma) w.push("⛔ TIMOLOL contraindicado con asma, EPOC grave, bradicardia o bloqueo AV.");',
    'if (has("timolol") && (ctx.asma || ctx.brady)) w.push("⛔ TIMOLOL contraindicado con asma, EPOC grave, bradicardia o bloqueo AV.");')
rep('if (has("manitol") && tfg < 30) w.push("⚠️ RENAL: manitol con TFG < 30 mL/min; vigilar balance y electrólitos (POR PRECISAR).");',
    'if (has("manitol")) {\n'
    '          if (ctx.ic) w.push("⛔ CARDIACO: manitol contraindicado con insuficiencia cardiaca o edema pulmonar.");\n'
    '          if (ctx.deshid) w.push("⛔ VOLUMEN: manitol contraindicado con deshidratación o anuria.");\n'
    '          if (tfg < 30) w.push("⛔ RENAL: manitol contraindicado con TFG < 30 mL/min.");\n'
    '        }')
rep('if (has("moxi_oft") && edad < 1) w.push("⚠️ EDAD: moxifloxacino oftálmico en menores de 1 año: POR PRECISAR.");',
    'if (has("moxi_oft") && edad < 4 / 12) w.push("⚠️ EDAD: moxifloxacino oftálmico en menores de 4 meses: POR PRECISAR.");')

# ===================================================================== 13. logMAR de PL y NPL
rep("logMAR de CD, MM, PL y NPL (1.85, 2.3, 2.7 y 2.9): Schulze-Bonsel et al., Invest Ophthalmol Vis Sci 2006; solo para análisis",
    "logMAR de CD, MM, PL y NPL (1.85, 2.3, 2.7 y 2.9): cita POR PRECISAR (se atribuía a Schulze-Bonsel et al., 2006); solo para análisis")
rep('"\\nCD, MM, PL y NPL: 1.85, 2.3, 2.7 y 2.9 logMAR"', '"\\nCD, MM, PL y NPL: 1.85, 2.3, 2.7 y 2.9 logMAR (cita POR PRECISAR)"')

# ===================================================================== pruebas
rep('APP_META.id === "oftalmo" &&', 'APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" &&')
rep('raBackupTarget("ra_v1_oftalmo_fichas", "oftalmo") === "ra_v1_oftalmo_fichas"', 'raBackupTarget("ra_v1_oftalmo_fichas", APP_META.id) === "ra_v1_oftalmo_fichas"')
rep('raBackupTarget("ra_v1_fichas", "oftalmo") === null', 'raBackupTarget("ra_v1_fichas", APP_META.id) === null')

NUEVAS = r'''          ["Privacidad IA: stripForAi quita Elabora, Unidad y Céd., el folio en Identificación (conserva alergias) y no altera «FC 83» con folio «3»", () => {
            const nota = "Unidad / Servicio: Hospital X\nIdentificación: 40a M | Exp. 001234 | Alergias: sulfas\nFC 83 lpm, PIO 14\nElabora: Dr. X · Céd. Prof. 123\nCéd. 99";
            const s = stripForAi(nota, "Exp. 001234");
            const s3 = stripForAi("Identificación: 40a M | 3 | Alergias: ninguna\nFC 83 lpm", "3");
            const s4 = stripForAi("cama EXP9876 y EXP98765", "EXP9876");
            return !/Elabora|Unidad|Céd/.test(s) && s.indexOf("001234") === -1 && /40a M \| Alergias: sulfas/.test(s) && s.indexOf("FC 83 lpm") !== -1 &&
              s3.split("\n")[0] === "Identificación: 40a M | Alergias: ninguna" && s3.indexOf("FC 83 lpm") !== -1 && s4 === "cama y EXP98765" && stripForAi("a | b", "") === "a | b";
          }],
          ["Privacidad: detectPii marca expediente y fecha de nacimiento (Nac./FN) sin falsos positivos clínicos", () => detectPii("Exp. 001234").indexOf("número de expediente") !== -1 && detectPii("No. exp 5567").indexOf("número de expediente") !== -1 && detectPii("FN 12/03/1980").indexOf("fecha de nacimiento") !== -1 && detectPii("Nac. 01/02/1990").indexOf("fecha de nacimiento") !== -1 && detectPii("Fecha: 03/12/2026").length === 0 && detectPii("AV OD 20/40, PIO 14, FC 83 lpm").length === 0],
          ["Privacidad: la entrega de guardia lleva solo iniciales, edad, sexo y Dx (sin folio, nombre ni alergias)", () => {
            const fOld = fichas, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            let entrega = "";
            try {
              fichas = [{ id: "ra-test-priv", nombre: "Juan Pérez", edad: "40", sexo: "M", folio: "EXP987654", dx: "Glaucoma agudo", alergias: "penicilina" }];
              $("btn-open-entrega").click();
              entrega = $("entrega-output").textContent;
            } finally {
              fichas = fOld; $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
            return entrega.indexOf("EXP987654") === -1 && entrega.indexOf("Juan") === -1 && entrega.indexOf("penicilina") === -1 && entrega.indexOf("JP") !== -1 && entrega.indexOf("40a, M") !== -1 && entrega.indexOf("Glaucoma agudo") !== -1;
          }],
          ["Vision IA: el aviso biométrico del segmento anterior se ve solo en ese modo", () => { const m = $("vision-mode"), w = $("vision-bio-warn"), v0 = m.value; m.value = "ant"; m.dispatchEvent(new Event("change")); const a = !w.classList.contains("hidden"); m.value = "fo"; m.dispatchEvent(new Event("change")); const b = w.classList.contains("hidden"); m.value = v0; m.dispatchEvent(new Event("change")); return a && b && w.textContent.indexOf("biométricos") !== -1; }],
          ["Manitol 20 %: 5 mL por g con el peso (70 kg: 70 g = 350 mL; 140 g = 700 mL), 30–45 min, ⛔ con IC, deshidratación o TFG < 30", () => manitolMl(70, 1).ml === 350 && manitolMl(70, 2).g === 140 && manitolMl(70, 2).ml === 700 && manitolMl(0, 1) === null && buildProtocolData("glaucoma", { peso: 70 }).guide.indexOf("350 mL") !== -1 && OFT_DRUGS.manitol.dosis.indexOf("30–45 min") !== -1 && OFT_DRUGS.manitol.dosis.indexOf("POR PRECISAR") !== -1 && validateDoses(["manitol"], { ic: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { deshid: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { tfg: 20 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { tfg: 90 }).length === 0],
          ["Acetazolamida: día 1 hasta 1,250 mg y tope 1,000 mg/24 h; ⛔ con hepatopatía grave, hipopotasemia o acidosis; pediatría 20–40 mg/kg/día", () => OFT_DRUGS.acetazolamida.dosis.indexOf("1,250 mg") !== -1 && OFT_DRUGS.acetazolamida.dosis.indexOf("1,000 mg/24 h") !== -1 && OFT_DRUGS.acetazolamida.ped.indexOf("20–40 mg/kg/día") !== -1 && ["hepato", "hipok", "acidosis"].every((k) => { const c = {}; c[k] = true; return validateDoses(["acetazolamida"], c).some((w) => w.indexOf("⛔") === 0); })],
          ["Timolol en crisis: PIO a los 30–60 min, una repetición en 1 h, mantenimiento c/12 h; ⛔ con bradicardia o bloqueo AV", () => OFT_DRUGS.timolol.dosis.indexOf("30–60 min") !== -1 && OFT_DRUGS.timolol.dosis.indexOf("una vez en 1 h") !== -1 && OFT_DRUGS.timolol.dosis.indexOf("c/12 h") !== -1 && validateDoses(["timolol"], { brady: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["timolol"], {}).length === 0],
          ["Pilocarpina 1 gota c/15 min × 2 con PIO < 40 mmHg y máx. 4 %; ACG: prednisona 1 mg/kg (tope 60, ACR hasta 80) y metilprednisolona × 3 días", () => OFT_DRUGS.pilocarpina.dosis.indexOf("c/15 min × 2") !== -1 && OFT_DRUGS.pilocarpina.dosis.indexOf("40 mmHg") !== -1 && OFT_DRUGS.pilocarpina.max.indexOf("4 %") !== -1 && prednisonaMg(70) === 60 && prednisonaMg(50) === 50 && OFT_DRUGS.prednisona.max.indexOf("80") !== -1 && OFT_DRUGS.prednisona.dosis.indexOf("reducción gradual según reumatología") !== -1 && OFT_DRUGS.metilpred.dosis.indexOf("× 3 días") !== -1],
          ["OACR: sin acetazolamida ni masaje (no recomendados) y referencia a centro de EVC (trombólisis ≤ 4.5 h)", () => { const g = buildProtocolData("oacr_dr", {}).guide; return OFT_PROTOS.oacr_dr.items.length === 0 && g.indexOf("no recomendados") !== -1 && g.indexOf("4.5 h") !== -1 && g.indexOf("Sin fármaco recomendado") !== -1; }],
          ["Conjuntivitis: cita «AAO Conjunctivitis PPP 2023»; la bacteriana no receta fluoroquinolona por defecto y moxifloxacino exige ≥ 4 meses", () => ["conj_viral", "conj_bact", "conj_alerg"].every((k) => OFT_PROTOS[k].fuente.indexOf("AAO Conjunctivitis PPP 2023") !== -1) && buildProtocolData("conj_bact", {}).rxItems.indexOf("moxi_oft") === -1 && buildProtocolData("conj_bact", {}).rxItems.indexOf("abx_topico") !== -1 && OFT_DRUGS.moxi_oft.dosis.indexOf("lentes de contacto") !== -1 && validateDoses(["moxi_oft"], { edad: 0.2 }).length === 1 && validateDoses(["moxi_oft"], { edad: 1 }).length === 0],
'''
rep('          ["Ficha → Tratamiento: Cockcroft-Gault', NUEVAS + '          ["Ficha → Tratamiento: Cockcroft-Gault')

# contador de pruebas
N = len(re.findall(r'^          \["', h[h.index("const tests = ["):], re.M))
rep("(49 pruebas)", "(%d pruebas)" % N)
rep("pruebas (49)", "pruebas (%d)" % N)
rep("& 49 PRUEBAS", "& %d PRUEBAS" % N)
rep("(49 pruebas reales)", "(%d pruebas reales)" % N)

p.write_text(h, encoding="utf-8", newline="\n")
print("oftalmo audit: aplicado · pruebas:", N)
