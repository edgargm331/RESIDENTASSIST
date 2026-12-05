# MG Assist v1.6 fix1: correcciones de la auditoría clínica a DM2 (la versión sigue siendo v1.6). 73 -> 74 pruebas.
import io
R = r"C:\Users\52445\residentassist"
def load(p):
    with io.open(R + p, encoding="utf-8", newline="") as f: s = f.read()
    assert "\r\n" not in s, p
    return s
def save(p, s):
    with io.open(R + p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:80]); return s.replace(old, new)

H = load(r"\apps\mg\index.html")

# ---- contador 73 -> 74 ----
H = rep(H, 'Autodiagnóstico determinístico (73 pruebas)', 'Autodiagnóstico determinístico (74 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (73)', 'Ejecutar pruebas (74)', 1)
H = rep(H, '& 73 PRUEBAS', '& 74 PRUEBAS', 1)
H = rep(H, '// 73 Pruebas Determinísticas Reales', '// 74 Pruebas Determinísticas Reales', 1)

# ---- A: casilla «Ya toma metformina» ----
H = rep(H, '''<div class="checks"><label class="check-pill"><input type="checkbox" id="rx-dm2-ins" /> Incluir insulina basal (la indico yo)</label></div>''',
 '''<div class="checks"><label class="check-pill"><input type="checkbox" id="rx-dm2-yatoma" /> Ya toma metformina</label><label class="check-pill"><input type="checkbox" id="rx-dm2-ins" /> Incluir insulina basal (la indico yo)</label></div>''', 1)
H = rep(H, '''          dm2Ins: $("rx-dm2-ins").checked,
''', '''          dm2YaToma: $("rx-dm2-yatoma").checked,
          dm2Ins: $("rx-dm2-ins").checked,
''', 1)
H = rep(H, '"rx-piel-pur", "rx-dm2-ins",', '"rx-piel-pur", "rx-dm2-yatoma", "rx-dm2-ins",', 1)
H = rep(H, '''        $("rx-dm2-ins").checked = false;
        $("rx-dm2-ui").value''', '''        $("rx-dm2-ins").checked = false; $("rx-dm2-yatoma").checked = false;
        $("rx-dm2-ui").value''', 1)

# protocolo dm2: metformina (A, B)
H = rep(H, '''          if (mt.estado !== "suspender") {
            items.push(it("metformina", 1, 24, 30, mt.estado === "reducida" ? "con la cena; máximo 1 tableta al día por TFG 30–44" : "con la cena; tras 1–2 semanas, si tolera, c/12 h (máximo 850 mg c/8 h)"));
            guide += "• Titulación (tableta de 850 mg): 850 mg con la cena 1–2 semanas, luego c/12 h, máximo 850 mg c/8 h (2,550 mg/día). Con TFG 30–44 queda 1 tableta al día.\\n";
          }
''', '''          const conMet = mt.estado === "habitual" || (mt.estado === "reducida" && !!c.dm2YaToma);
          if (conMet) {
            items.push(it("metformina", 1, 24, 30, mt.estado === "reducida" ? "con la cena; solo si ya la tomaba (no iniciar con TFG 30–44); máximo 1 tableta al día" : "con la cena; tras 1–2 semanas, si tolera, c/12 h (máximo 850 mg c/8 h)"));
            guide += "• Titulación (tableta de 850 mg): 850 mg con la cena 1–2 semanas, luego c/12 h, máximo 850 mg c/8 h (2,550 mg/día). Con TFG 30–44 queda 1 tableta al día.\\n";
          } else if (mt.estado === "reducida") guide += "• Metformina NO incluida: con TFG 30–44 no se inicia. Marca «Ya toma metformina» solo si ya la tomaba.\\n";
''', 1)
H = rep(H, '''          if (!Number.isFinite(c.tfg)) guide += "• TFG no capturada: captúrala antes de entregar la receta.\\n";''',
 '''          if (!Number.isFinite(c.tfg)) guide += "• ⚠️ Capture la TFG para indicar metformina.\\n";''', 1)

# C: indicaciones
H = rep(H, '''indic: "Medir la glucosa capilar en ayuno y llevar la bitácora a cada cita.\\nTomar la metformina con alimentos. Suspenderla y avisar si hay vómito, diarrea intensa, deshidratación o estudio con contraste yodado." + (conIns ? "\\nSurtir jeringas de insulina U-100 (frasco) o agujas para pluma, y tiras reactivas para glucosa. Desechar la insulina a los 28 días de abierta." : "") + "\\nAcudir''',
 '''indic: "Medir la glucosa capilar en ayuno y llevar la bitácora a cada cita." + (items.some((x) => x.key === "metformina") ? "\\nTomar la metformina con alimentos. Suspenderla y avisar si hay vómito, diarrea intensa, deshidratación o estudio con contraste yodado." : "") + (conIns ? "\\nSurtir jeringas de insulina U-100 (frasco) o agujas para pluma, y tiras reactivas para glucosa. Desechar la insulina a los 28 días de abierta.\\nSi la glucosa es < 70 mg/dL o hay síntomas de hipoglucemia: tomar 15 g de azúcar (p. ej., 3 cucharaditas o 150 mL de jugo), volver a medir a los 15 min y repetir si sigue < 70; después comer (ADA 2026, Secc. 6)." : "") + "\\nAcudir''', 1)

# D: titularBasal
H = rep(H, '''        if (ayuno >= 80) return { accion: "mantener", delta: 0, nuevaMin: dosis, nuevaMax: dosis, txt: "Ayuno " + ayuno + " mg/dL dentro de 80–130: mantener " + dosis + " U/día." };
        return { accion: "mantener", delta: 0, nuevaMin: dosis, nuevaMax: dosis, txt: "Ayuno " + ayuno + " mg/dL (< 80): no subir; buscar hipoglucemia y su causa (POR PRECISAR)." };''',
 '''        if (ayuno >= 80) return { accion: "mantener", delta: 0, nuevaMin: dosis, nuevaMax: dosis, txt: "Ayuno " + ayuno + " mg/dL dentro de 80–130: mantener " + dosis + " U/día." };
        if (ayuno >= 70) return { accion: "mantener", delta: 0, nuevaMin: dosis, nuevaMax: dosis, txt: "Ayuno " + ayuno + " mg/dL (70–79): no subir; vigilar (POR PRECISAR)." };
        const lo2 = Math.round(dosis * 0.8), hi2 = Math.round(dosis * 0.9);
        return { accion: "bajar", delta: null, nuevaMin: lo2, nuevaMax: hi2, txt: "Ayuno " + ayuno + " mg/dL (< 70): ayuno < 70 = hipoglucemia nivel 1, ADA 2026; bajar 10–20 % la basal, de " + dosis + " a " + lo2 + "–" + hi2 + " U/día (POR PRECISAR)." };''', 1)

# E: cantidad de insulina
H = rep(H, '''          const totUI = Math.ceil(cant * tpd * dias), env = Math.max(1, Math.ceil(totUI / d.uiTam));''',
 '''          const pluma = d.uni === "pluma";
          const totUI = Math.ceil((cant + (pluma ? 2 : 0)) * tpd * dias), env = Math.max(1, Math.ceil(totUI / d.uiTam), Math.ceil(dias / 28));''', 1)
H = rep(H, '''Insulina U-100; desechar a los 28 días de abierta.";''',
 '''Insulina U-100; desechar a los 28 días de abierta o según el instructivo; sin abrir, en refrigerador 2–8 °C, no congelar (vida útil abierta por ficha técnica: POR PRECISAR).";''', 1)
H = rep(H, '''" (" + totUI + " UI para " + dias + " días).";''', '''" (" + totUI + " UI para " + dias + " días" + (pluma ? ", con 2 UI de cebado por aplicación" : "") + ").";''', 1)

# F: NOM-015
H = rep(H, '// Metas ADA 2026 (NOM-015-SSA2-2010 también fija metas: cotejo POR PRECISAR)', '// Metas ADA 2026 (la NOM-015-SSA2-2010 fija metas distintas; se muestran aparte)', 1)
H = rep(H, ''' La NOM-015-SSA2-2010 también fija metas (cotejo POR PRECISAR).");''',
 ''' NOM-015-SSA2-2010 (DOF 23/11/2010), Apéndice: ayuno 70–130, posprandial 2 h &lt; 140, HbA1c &lt; 7 % (ADA 2026 usa ayuno 80–130 y posprandial &lt; 180).");''', 1)

# G: ERC
H = rep(H, '''        const erc = !!f.erc || (Number.isFinite(tfg) && tfg >= 20 && tfg <= 60);''',
 '''        const ercAuto = Number.isFinite(tfg) && tfg >= 20 && tfg < 60;
        const erc = !!f.erc || ercAuto;''', 1)
H = rep(H, '''secuencia iSGLT2 y luego arGLP-1 según KDIGO 2022.");''',
 '''secuencia iSGLT2 y luego arGLP-1 según KDIGO 2022." + (!f.erc && ercAuto ? " TFG 20–59: si es sostenida ≥ 3 meses (KDIGO)." : ""));
        if (Number.isFinite(tfg) && tfg > 0 && tfg < 20) out.push("TFG < 20: no iniciar iSGLT2 con TFG < 20; valorar arGLP-1 (KDIGO 2022, POR PRECISAR).");''', 1)

# H: floor
H = rep(H, 'uKgMin: ok ? Math.round(0.1 * peso) : null, uKgMax: ok ? Math.round(0.2 * peso) : null', 'uKgMin: ok ? Math.floor(0.1 * peso) : null, uKgMax: ok ? Math.floor(0.2 * peso) : null', 1)

# I: validateReceta insulina
H = rep(H, '''          if (d.tfgTope && Number.isFinite(ctx.tfg)''', '''          if (d.ui && ((it.key === "insulina_glargina" && Number(it.freq) !== 24) || (it.key === "insulina_nph" && Number(it.freq) < 12))) warns.push("⚠️ " + d.gen + ": frecuencia atípica para insulina basal (glargina c/24 h; NPH no más frecuente que c/12 h).");
          if (d.tfgTope && Number.isFinite(ctx.tfg)''', 1)

# J: dm2Meta con &lt; y sin regex
H = rep(H, 'a1cTxt: "< 7.0–7.5 %"', 'a1cTxt: "&lt; 7.0–7.5 %"', 1)
H = rep(H, 'a1cTxt: "< 8.0 %"', 'a1cTxt: "&lt; 8.0 %"', 1)
H = rep(H, 'a1cTxt: "< 7 %", a1cMax: 7, ayuno: "80–130 mg/dL", pp: "< 180 mg/dL (1–2 h después de comer)"', 'a1cTxt: "&lt; 7 %", a1cMax: 7, ayuno: "80–130 mg/dL", pp: "&lt; 180 mg/dL (1–2 h después de comer)"', 1)
H = rep(H, 'sum: sum === undefined ? tit + ": " + body.replace(/<[^>]+>/g, "") : sum', 'sum: sum === undefined ? tit + ": " + body.replace(/&lt;/g, "<") : sum', 1)

# ---- pruebas existentes ajustadas ----
H = rep(H, 'a.a1cTxt === "< 7 %" && a.ayuno === "80–130 mg/dL" && /< 180/.test(a.pp) && s.a1cTxt === "< 7.0–7.5 %" && c.a1cTxt === "< 8.0 %"',
 'a.a1cTxt === "&lt; 7 %" && a.ayuno === "80–130 mg/dL" && /&lt; 180/.test(a.pp) && s.a1cTxt === "&lt; 7.0–7.5 %" && c.a1cTxt === "&lt; 8.0 %"', 1)
H = rep(H, 'Object.assign({}, base, { tfg: 40 })), d = buildProtocolData', 'Object.assign({}, base, { tfg: 40, dm2YaToma: true })), d = buildProtocolData', 1)
H = rep(H, '/Surtir: 1 pluma de 3 mL \\(300 UI\\)/.test(g.total)', '/Surtir: 2 plumas de 3 mL \\(300 UI\\) c\\/u \\(360 UI/.test(g.total)', 1)
H = rep(H, 'g2.envases === 4 && n.envases === 2', 'g2.envases === 5 && n.envases === 2', 1)
H = rep(H, 'b.items[0].cant === 1 && b.items[0].unidad === "frasco"', 'b.items[0].cant === 2 && b.items[0].unidad === "frasco"', 1)
H = rep(H, 'a.uKgMin === 8 && a.uKgMax === 16 && b.uKgMin === null', 'a.uKgMin === 8 && a.uKgMax === 16 && b.uKgMin === null && computeBasalInicio(75).uKgMin === 7 && computeBasalInicio(75).uKgMax === 15', 1)

# ---- prueba nueva 74 ----
H = rep(H, '''              e.length === 1 && e[0] === "dm2" && !!$("calc-dm2") && JUMP_ITEMS.some((x) => /DM2/.test(x.lbl));
          }]
        ];''', '''              e.length === 1 && e[0] === "dm2" && !!$("calc-dm2") && JUMP_ITEMS.some((x) => /DM2/.test(x.lbl));
          }],
          ["v1.6 DM2 (fix1): metformina TFG 30–44 solo con «Ya toma», sin TFG no hay metformina, ayuno < 70 baja, basal en pluma con cebado, 75 kg → 7–15 U y aviso de frecuencia de insulina", () => {
            const base = { edad: 55, peso: 75, tfg: 40, redflags: 0 };
            const sin = buildProtocolData("dm2", base), con = buildProtocolData("dm2", Object.assign({}, base, { dm2YaToma: true }));
            const nt = buildProtocolData("dm2", Object.assign({}, base, { tfg: NaN, dm2YaToma: true }));
            const t = titularBasal(20, 65, false), t2 = titularBasal(20, 75, false);
            const p = formatRxItem({ key: "insulina_glargina", cant: 10, freq: 24, dias: 30, nota: "" });
            const i = computeBasalInicio(75);
            const w = validateReceta([{ key: "insulina_glargina", cant: 10, freq: 12, dias: 30, nota: "" }], { tfg: 90 });
            return sin.items.every((x) => x.key !== "metformina") && con.items.length === 1 && con.items[0].key === "metformina" && /no iniciar/.test(con.items[0].nota) &&
              nt.items.every((x) => x.key !== "metformina") && /Capture la TFG para indicar metformina/.test(nt.guide) &&
              t.accion === "bajar" && t.nuevaMin === 16 && /hipoglucemia nivel 1/.test(t.txt) && t2.delta === 0 && /vigilar/.test(t2.txt) &&
              p.envases === 2 && p.totUI === 360 && i.uKgMin === 7 && i.uKgMax === 15 && w.length === 1 && w[0].startsWith("⚠️");
          }]
        ];''', 1)
save(r"\apps\mg\index.html", H)

# ---- Hub ----
X = load(r"\index.html")
X = rep(X, '"Anonimizado estricto IA", "73 pruebas"],', '"Anonimizado estricto IA", "74 pruebas"],', 1)
X = rep(X, '"ivu", "faringoamigdalitis", "schwartz"]', '"ivu", "faringoamigdalitis", "schwartz", "diabetes", "dm2", "metformina", "insulina basal"]', 1)
save(r"\index.html", X)

# ---- documentos ----
C = load(r"\CLAUDE.md"); C = rep(C, '| mg | MG Assist | v1.6 | 73 |', '| mg | MG Assist | v1.6 | 74 |', 1); save(r"\CLAUDE.md", C)
D = load(r"\README.md"); D = rep(D, 'MG Assist v1.6  (73 pruebas)', 'MG Assist v1.6  (74 pruebas)', 1); save(r"\README.md", D)

APR = "Aprobada por el médico el 4 dic 2026 en el chat de Claude Code (respuestas a las preguntas de decisión: metas ADA 2026, estratos ADA del adulto mayor, metformina máx. 1,000 mg/día con TFG 30–44 y no iniciar, insulina basal 10 U o 0.1–0.2 U/kg con titulación +2 U c/3 días). Ajustes de la auditoría clínica del mismo día: ver PLAN/TRASPASO."
P = load(r"\docs\PROPUESTA-MG-v1.6-CRONICOS.md")
P = rep(P, '# Propuesta clínica — MG Assist v1.6 · Crónicos (pendiente aprobación escrita del médico)', '# Propuesta clínica — MG Assist v1.6 · Crónicos (' + APR + ')', 1)
save(r"\docs\PROPUESTA-MG-v1.6-CRONICOS.md", P)

T = load(r"\docs\TRASPASO.md")
T = rep(T, 'Falta escribir «Aprobado MG v1.6».', APR, 1)
save(r"\docs\TRASPASO.md", T)

L = load(r"\docs\Resident-Assist-plan.md")
L = rep(L, 'v1.5.4 (57 pruebas, anonimizado estricto', 'v1.6 (74 pruebas, DM2 en «Crónicos», anonimizado estricto', 1)
L = rep(L, 'MG 73/73 (v1.6,', 'MG 74/74 (v1.6,', 1)
L = rep(L, '''      - DM2: metas, metformina según TFG, inicio y titulación de insulina basal.
      - Dislipidemia: riesgo cardiovascular; la escala la elige el médico.
      - Seguimiento de HTA.
''', '''      - ~~DM2: metas, metformina según TFG, inicio y titulación de insulina basal.~~ hecha (4 dic 2026, MG v1.6, 74 pruebas).
      - Siguiente, v1.6.1: dislipidemia (riesgo cardiovascular; la escala la elige el médico).
      - Siguiente, v1.6.2: seguimiento de HTA.
      - Pendiente para el médico: metas de glucosa del adulto mayor por estrato (ADA 2026 Tabla 13.1: 80–130 / 90–150 / 100–180), POR PRECISAR hasta su aprobación.
''', 1)
save(r"\docs\Resident-Assist-plan.md", L)
print("OK")
