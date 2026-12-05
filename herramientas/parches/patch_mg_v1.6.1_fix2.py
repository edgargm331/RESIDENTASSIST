# MG Assist v1.6.1 (fix2): correcciones de la auditoría clínica a la dislipidemia ACC/AHA 2026. Misma versión (v1.6.1). 85 -> 88 pruebas.
# 1 PREVENT no calcula fuera de rango; 2 notas POR PRECISAR (> 75 años, HFHe); 3 metas (ERC con ECV, LDL >= 190 con factores, CAC >= p75);
# 4 renal conservador (rosuvastatina, atorvastatina, diálisis, citas); 5 Tabla 17 POR PRECISAR.
import io
R = r"C:\Users\52445\residentassist"
def load(p):
    with io.open(R + p, encoding="utf-8", newline="") as f: s = f.read()
    assert "\r\n" not in s, p
    return s
def save(p, s):
    with io.open(R + p, "w", encoding="utf-8", newline="") as f: f.write(s)
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:90]); return s.replace(old, new)

H = load(r"\apps\mg\index.html"); HUB = load(r"\index.html"); PLAN = load(r"\docs\Resident-Assist-plan.md")
CL = load(r"\CLAUDE.md"); RM = load(r"\README.md"); PROP = load(r"\docs\PROPUESTA-MG-v1.6.1-ACC2026.md")

# ---------------- contador 85 -> 88 ----------------
H = rep(H, 'Autodiagnóstico determinístico (85 pruebas)', 'Autodiagnóstico determinístico (88 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (85)', 'Ejecutar pruebas (88)', 1)
H = rep(H, '& 85 PRUEBAS', '& 88 PRUEBAS', 1)
H = rep(H, '// 85 Pruebas Determinísticas Reales', '// 88 Pruebas Determinísticas Reales', 1)
HUB = rep(HUB, '"Anonimizado estricto IA", "85 pruebas"]', '"Anonimizado estricto IA", "88 pruebas"]', 1)
CL = rep(CL, '| mg | MG Assist | v1.6.1 | 85 |', '| mg | MG Assist | v1.6.1 | 88 |', 1)
RM = rep(RM, 'MG Assist v1.6.1  (85 pruebas)', 'MG Assist v1.6.1  (88 pruebas)', 1)
PLAN = rep(PLAN, 'v1.6.1 (85 pruebas, DM2', 'v1.6.1 (88 pruebas, DM2', 1)
PLAN = rep(PLAN, 'MG 85/85', 'MG 88/88', 1)

# ---------------- 5. potenciadores DM ----------------
H = rep(H, 'retinopatía, neuropatía, ITB &lt; 0.9</label>', 'retinopatía, neuropatía, ITB &lt; 0.9 (Tabla 17: POR PRECISAR)</label>', 1)

# ---------------- 3. opciones de CAC ----------------
H = rep(H, '<option value="1-99">1–99</option>', '<option value="1-99">1–99 y &lt; p75</option><option value="1-99-p75">1–99 y ≥ p75</option>', 1)

# ---------------- 1. PREVENT fuera de rango ----------------
H = rep(H, '''        if (edad < 30 || edad > 79) return null;
        const A = (edad - 55) / 10,''', '''        if (edad < 30 || edad > 79) return null;
        if (preventFueraDeRango(ct, hdl, tas, tfg)) return null;
        const A = (edad - 55) / 10,''', 1)
H = rep(H, '''      // Riesgo a 10 años en % (sin redondear); null fuera de 30–79 años o con datos faltantes
''', '''      // Rangos validados de PREVENT (CT 130–320, HDL 20–100, TAS 90–180, TFG 15–140): fuera de ellos no se calcula
      const PREVENT_RANGO_MOTIVO = "fuera del rango validado de PREVENT";
      function preventFueraDeRango(ct, hdl, tas, tfg) {
        return (ct < 130 || ct > 320 || hdl < 20 || hdl > 100 || tas < 90 || tas > 180 || tfg < 15 || tfg > 140) ? PREVENT_RANGO_MOTIVO : "";
      }
      // Riesgo a 10 años en % (sin redondear); null fuera de 30–79 años, con datos faltantes o fuera de los rangos validados
''', 1)
H = rep(H, ': el cálculo se hace con el valor capturado, pero está fuera del rango validado."', ': ' + 'fuera del rango validado de PREVENT, no se calcula el riesgo."', 4)
H = rep(H, 'if (riesgo === null) add("warn", T, "Captura sexo, edad, CT, HDL, TAS y TFG para calcular el riesgo (PREVENT-ASCVD, AHA 2024).");',
        'if (riesgo === null) add("warn", T, lipAvisosRango({ ct, hdl, tas, tfg }).length ? "Datos " + PREVENT_RANGO_MOTIVO + ": no se calcula el riesgo." : "Captura sexo, edad, CT, HDL, TAS y TFG para calcular el riesgo (PREVENT-ASCVD, AHA 2024).");', 1)

# ---------------- 2. textos POR PRECISAR ----------------
H = rep(H, 'estatina de intensidad moderada o alta, individualizar.");', 'estatina de intensidad moderada o alta, individualizar (POR PRECISAR en la guía 2026).");', 1)
H = rep(H, 'const LIP_DIALISIS = "No iniciar estatina en diálisis (KDIGO 2013); si ya la toma, continuar.";',
        '''const LIP_DIALISIS = "No iniciar estatina en diálisis (KDIGO 2013); si ya la toma, continuar y agregarla a mano.";
      const LIP_HFHE = "Hipercolesterolemia familiar heterocigota (HFHe): sospecharla con LDL ≥ 190 y antecedente familiar; su conducta específica es POR PRECISAR.";''', 1)
H = rep(H, 'else if (Number.isFinite(ldl) && ldl >= 190) add("warn", T, "No aplica con LDL ≥ 190 mg/dL: se trata sin calcular el riesgo.");',
        'else if (Number.isFinite(ldl) && ldl >= 190) add("warn", T, "No aplica con LDL ≥ 190 mg/dL: se trata sin calcular el riesgo. " + LIP_HFHE);', 1)

# ---------------- 3. metas ----------------
H = rep(H, '// Metas ACC/AHA 2026 calculadas por categoría; no-HDL = LDL + 30. o = { ecv, muyAlto, ldl, dm, dmPot, edad, cat, cac }',
        '// Metas ACC/AHA 2026 calculadas por categoría; no-HDL = LDL + 30. o = { ecv, muyAlto, ldl, dm, dmPot, edad, cat, cac, tfg, fuma }', 1)
H = rep(H, '''          else if (ok && ldl >= 190) set(55, "ECV con LDL ≥ 190");
          else set(70, "ECV sin muy alto riesgo");''', '''          else if (ok && ldl >= 190) set(55, "ECV con LDL ≥ 190");
          else if (Number.isFinite(Number(o.tfg)) && o.tfg !== null && o.tfg !== "" && Number(o.tfg) < 60) set(55, "ECV con ERC G3 o mayor (TFG &lt; 60)");
          else set(70, "ECV sin muy alto riesgo");''', 1)
H = rep(H, '''          if (ok && ldl >= 190) set(100, "LDL ≥ 190");
        }''', '''          if (ok && ldl >= 190) {
            if (o.dm || o.fuma || (o.cac && o.cac !== "0")) set(70, "LDL ≥ 190 con DM, tabaquismo o CAC &gt; 0");
            else set(100, "LDL ≥ 190");
          }
        }''', 1)
H = rep(H, '''        else if (o.cac === "1-99") set(100, "CAC 1–99");''', '''        else if (o.cac === "1-99-p75") set(70, "CAC 1–99 y ≥ p75");
        else if (o.cac === "1-99") set(100, "CAC 1–99 y &lt; p75");''', 1)
H = rep(H, 'const m26 = lipMeta2026({ ecv, muyAlto: muy, ldl, dm, dmPot, edad, cat, cac });', 'const m26 = lipMeta2026({ ecv, muyAlto: muy, ldl, dm, dmPot, edad, cat, cac, tfg, fuma });', 1)

# ---------------- 4. renal ----------------
# indicación en diálisis (calculadora)
H = rep(H, '''          return R("moderada", "ERC G3 o mayor (TFG &lt; 60) de 40–75 años: estatina de intensidad moderada, o moderada + ezetimiba, sin calcular el riesgo.");''',
        '''          if (o.dial) return R("dialisis", LIP_DIALISIS);
          return R("moderada", "ERC G3 o mayor (TFG &lt; 60) de 40–75 años: estatina de intensidad moderada, o moderada + ezetimiba, sin calcular el riesgo.");''', 1)
H = rep(H, 'const ind = lipIndicacion({ ecv, ldl, dm, dmPot, tfg, edad, riesgo });', 'const ind = lipIndicacion({ ecv, ldl, dm, dmPot, tfg, edad, riesgo, dial });', 1)
# citas
H = rep(H, 'Rosuvastatina con TFG &lt; 60: máximo 20 mg/día; con TFG &lt; 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica y KDIGO 2013; POR PRECISAR cotejo).',
        'Rosuvastatina con TFG &lt; 60: máximo 20 mg/día (ficha técnica UE); KDIGO 2013 sugiere máximo 10 mg; con TFG &lt; 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica UE; POR PRECISAR cotejo).', 1)
H = rep(H, '• TFG < 60: rosuvastatina máximo 20 mg/día; con TFG < 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica y KDIGO 2013; POR PRECISAR cotejo).\\n',
        '• TFG < 60: rosuvastatina máximo 20 mg/día (ficha técnica UE); KDIGO 2013 sugiere máximo 10 mg; con TFG < 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica UE; POR PRECISAR cotejo).\\n', 1)
# catálogo
H = rep(H, 'via: "oral", max: 80, pregAvoid: true, crono: true },',
        'via: "oral", max: 80, tfgAviso: { tfg: 30, max: 20, txt: "KDIGO 2013 sugiere 20 mg en ERC G3a–G5; ACC/AHA 2026 pide alta intensidad con ECV: decisión del médico" }, pregAvoid: true, crono: true },', 1)
H = rep(H, 'tfgTope: [{ tfg: 30, max: 10 }, { tfg: 60, max: 20 }], pregAvoid: true, crono: true },',
        'tfgTope: [{ tfg: 30, max: 10, src: "ficha técnica UE" }, { tfg: 60, max: 20, src: "ficha técnica UE" }], tfgAviso: { tfg: 60, max: 10, txt: "KDIGO 2013 sugiere máximo 10 mg con TFG < 60" }, pregAvoid: true, crono: true },', 1)
# validación
H = rep(H, '''          if (d.tfgTope && Number.isFinite(ctx.tfg)) {
            const tt = [].concat(d.tfgTope).sort((a, b) => a.tfg - b.tfg).find((x) => ctx.tfg < x.tfg && fx.dailyMg > x.max);
            if (tt) warns.push("⛔ " + d.gen + " con TFG < " + tt.tfg + ": máximo " + tt.max.toLocaleString("en-US") + " mg/día");
          }''', '''          let tope = false;
          if (d.tfgTope && Number.isFinite(ctx.tfg)) {
            const tt = [].concat(d.tfgTope).sort((a, b) => a.tfg - b.tfg).find((x) => ctx.tfg < x.tfg && fx.dailyMg > x.max);
            if (tt) { tope = true; warns.push("⛔ " + d.gen + " con TFG < " + tt.tfg + ": máximo " + tt.max.toLocaleString("en-US") + " mg/día" + (tt.src ? " (" + tt.src + ")" : "")); }
          }
          if (d.tfgAviso && !tope && Number.isFinite(ctx.tfg) && ctx.tfg < d.tfgAviso.tfg && fx.dailyMg > d.tfgAviso.max) warns.push("⚠️ " + d.gen + ": " + d.tfgAviso.txt + ".");''', 1)
# protocolo: diálisis no agrega estatina
H = rep(H, '''          if (niv) {
            const kdigo = t30 && niv === "alta";''', '''          if (c.lipDial) guide += "• " + LIP_DIALISIS + "\\n";
          else if (niv) {
            const kdigo = t30 && niv === "alta";''', 1)
H = rep(H, '          if (c.lipDial) guide += "• " + LIP_DIALISIS + "\\n";\n          guide += "• Contraindicaciones', '          guide += "• Contraindicaciones', 1)

# ---------------- pruebas ----------------
H = rep(H, 'computePrevent("M", 60, 340, 45, 120, 80, false, false, false, false) !== null;', 'computePrevent("M", 60, 340, 45, 120, 80, false, false, false, false) === null;', 1)
H = rep(H, 'validateReceta(c.items, { tfg: 45 }).length === 0 &&', '!validateReceta(c.items, { tfg: 45 }).some((x) => x.startsWith("⛔")) &&', 1)
NUEVAS = r'''          ["v1.6.1 Lípidos: PREVENT no calcula con CT, HDL, TAS o TFG fuera de 130–320, 20–100, 90–180 y 15–140 (sí en los límites); nota POR PRECISAR de HFHe y de ECV > 75 años", () => {
            const f = (ct, hdl, tas, tfg) => computePrevent("M", 60, ct, hdl, tas, tfg, false, false, false, false);
            return f(129, 45, 120, 80) === null && f(321, 45, 120, 80) === null && f(200, 19, 120, 80) === null && f(200, 101, 120, 80) === null && f(200, 45, 89, 80) === null &&
              f(200, 45, 181, 80) === null && f(200, 45, 120, 14) === null && f(200, 45, 120, 141) === null && f(130, 45, 120, 80) !== null && f(320, 45, 180, 140) !== null && f(200, 100, 90, 15) !== null && f(200, 20, 120, 80) !== null &&
              preventFueraDeRango(340, 45, 120, 80) === "fuera del rango validado de PREVENT" && preventFueraDeRango(200, 45, 120, 80) === "" &&
              /HFHe/.test(LIP_HFHE) && /POR PRECISAR/.test(LIP_HFHE) && /individualizar \(POR PRECISAR en la guía 2026\)/.test(lipIndicacion({ ecv: true, edad: 80 }).txt);
          }],
          ["v1.6.1 Lípidos: metas con ECV y TFG < 60 (< 55), LDL ≥ 190 con DM, tabaquismo o CAC > 0 (< 70) y sin ellos (< 100), CAC 1–99 y < p75 (< 100) o ≥ p75 (< 70)", () => {
            const m = lipMeta2026, o = (v) => { const e = document.querySelector('#lip-cac option[value="' + v + '"]'); return e ? e.textContent : ""; };
            return m({ ecv: true, ldl: 100, tfg: 59 }).meta === 55 && m({ ecv: true, ldl: 100, tfg: 60 }).meta === 70 && m({ ecv: true, ldl: 100 }).meta === 70 && m({ ecv: true, ldl: 100, tfg: NaN }).meta === 70 &&
              m({ ldl: 190, dm: true, edad: 30 }).meta === 70 && m({ ldl: 200, fuma: true }).meta === 70 && m({ ldl: 200, cac: "1-99" }).meta === 70 && m({ ldl: 200, cac: "100-999" }).meta === 70 &&
              m({ ldl: 200 }).meta === 100 && m({ ldl: 200, cac: "0" }).meta === 100 && m({ ldl: 189 }) === null &&
              m({ cat: "intermedio", cac: "1-99" }).meta === 100 && m({ cat: "intermedio", cac: "1-99-p75" }).meta === 70 && m({ cat: "intermedio", cac: "1-99-p75" }).noHdl === 100 &&
              o("1-99") === "1–99 y < p75" && o("1-99-p75") === "1–99 y ≥ p75";
          }],
          ["v1.6.1 Lípidos: renal conservador (rosuvastatina > 20 mg y TFG < 60 ⛔ ficha técnica UE; > 10 mg ⚠️ KDIGO; atorvastatina > 20 mg y TFG < 30 ⚠️) y diálisis sin estatina automática", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r40 = w("rosuvastatina", 2, 50, 20), r20 = w("rosuvastatina", 1, 50, 20), r10 = w("rosuvastatina", 1, 50, 10), r20s = w("rosuvastatina", 1, 25, 20), a40 = w("atorvastatina", 1, 25, 40), a20 = w("atorvastatina", 1, 25, 20), a40n = w("atorvastatina", 1, 60, 40);
            const base = { edad: 60, peso: 80, tfg: 10, redflags: 0, lipInt: "moderada", lipEst: "atorvastatina" };
            const d = buildProtocolData("lipidos", Object.assign({}, base, { lipDial: true })), e = buildProtocolData("lipidos", Object.assign({}, base, { lipDial: true, lipEze: true }));
            const i1 = lipIndicacion({ edad: 60, ldl: 120, tfg: 20, dial: true }), i2 = lipIndicacion({ edad: 60, ldl: 120, tfg: 20 });
            return r40.some((x) => x.startsWith("⛔") && /\(ficha técnica UE\)/.test(x)) && !r40.some((x) => x.startsWith("⚠️")) &&
              !r20.some((x) => x.startsWith("⛔")) && r20.some((x) => x.startsWith("⚠️") && /KDIGO 2013 sugiere máximo 10 mg con TFG < 60/.test(x)) && r10.length === 0 &&
              r20s.some((x) => x.startsWith("⛔")) &&
              a40.some((x) => x.startsWith("⚠️") && /KDIGO 2013 sugiere 20 mg en ERC G3a–G5; ACC\/AHA 2026 pide alta intensidad con ECV: decisión del médico/.test(x)) && !a40.some((x) => x.startsWith("⛔")) && a20.length === 0 && a40n.length === 0 &&
              d.items.length === 0 && /No iniciar estatina en diálisis \(KDIGO 2013\); si ya la toma, continuar y agregarla a mano/.test(d.guide) && !/Estatina de intensidad/.test(d.guide) &&
              e.items.length === 1 && e.items[0].key === "ezetimiba" && i2.nivel === "moderada" && i1.nivel !== "moderada" && i1.txt === LIP_DIALISIS;
          }],
'''
ANCLA = '          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos'
H = rep(H, ANCLA, NUEVAS + ANCLA, 1)

# ---------------- propuesta: pendientes del médico ----------------
PROP = rep(PROP, '5. **Ajuste renal:** según la sección 3, con la decisión del médico sobre ERC con ASCVD.',
           '''5. **Ajuste renal:** según la sección 3, con la decisión del médico sobre ERC con ASCVD.
   - **Pendiente del médico (5 dic 2026):** la regla renal quedó en su versión conservadora, por confirmar: avisos ⚠️ (KDIGO 2013) y ⛔ solo por ficha técnica UE; en diálisis no se agrega la estatina de forma automática.''', 1)

save(r"\apps\mg\index.html", H); save(r"\index.html", HUB); save(r"\docs\Resident-Assist-plan.md", PLAN)
save(r"\CLAUDE.md", CL); save(r"\README.md", RM); save(r"\docs\PROPUESTA-MG-v1.6.1-ACC2026.md", PROP)
print("ok")
