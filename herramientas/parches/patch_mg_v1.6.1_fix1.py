# MG Assist v1.6.1 (fix1): migración de «Dislipidemia» a ACC/AHA 2026 con PREVENT (decisión escrita del médico, 4 dic 2026: «Migrar a ACC/AHA 2026»).
# Fuente única: docs/PROPUESTA-MG-v1.6.1-ACC2026.md. Misma versión (v1.6.1). 80 -> 85 pruebas.
# PREVENT-ASCVD a 10 años (modelo base) reemplaza a la PCE; indicación y metas 2026; ajuste renal conservador (tfgTope con varios cortes);
# aviso de diálisis; citas; limpieza (lipRiesgo, nombre de prueba, etiqueta e2e).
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
def region(s, a, b, new):
    assert s.count(a) == 1, "inicio %r x%d" % (a[:60], s.count(a)); assert s.count(b) == 1, "fin %r x%d" % (b[:60], s.count(b))
    i, j = s.index(a), s.index(b); assert i < j
    return s[:i] + new + s[j:]

H = load(r"\apps\mg\index.html"); HUB = load(r"\index.html"); PLAN = load(r"\docs\Resident-Assist-plan.md")
CL = load(r"\CLAUDE.md"); RM = load(r"\README.md"); E2E = load(r"\pruebas\e2e_ra.cjs"); PROP = load(r"\docs\PROPUESTA-MG-v1.6.1-ACC2026.md")
N_OLD, N_NEW = "80", "85"

# ---------------- contador de pruebas (misma versión) ----------------
H = rep(H, 'Autodiagnóstico determinístico (80 pruebas)', 'Autodiagnóstico determinístico (85 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (80)', 'Ejecutar pruebas (85)', 1)
H = rep(H, '& 80 PRUEBAS', '& 85 PRUEBAS', 1)
H = rep(H, '// 80 Pruebas Determinísticas Reales', '// 85 Pruebas Determinísticas Reales', 1)
HUB = rep(HUB, '"Anonimizado estricto IA", "80 pruebas"]', '"Anonimizado estricto IA", "85 pruebas"]', 1)
CL = rep(CL, '| mg | MG Assist | v1.6.1 | 80 |', '| mg | MG Assist | v1.6.1 | 85 |', 1)
RM = rep(RM, 'MG Assist v1.6.1  (80 pruebas)', 'MG Assist v1.6.1  (85 pruebas)', 1)
PLAN = rep(PLAN, 'v1.6.1 (80 pruebas, DM2 y Lípidos en «Crónicos»', 'v1.6.1 (85 pruebas, DM2 y Lípidos ACC/AHA 2026 con PREVENT en «Crónicos»', 1)
PLAN = rep(PLAN, 'MG v1.6.1, 80 pruebas).', 'MG v1.6.1, 80 pruebas); migrada a ACC/AHA 2026 con PREVENT el 5 dic 2026 (misma versión, 85 pruebas).', 1)
PLAN = rep(PLAN, 'MG 80/80 (v1.6.1', 'MG 85/85 (v1.6.1', 1)

# ---------------- e2e: etiqueta ----------------
E2E = rep(E2E, "ok('MG: la caché mg-assist-v1.5.5 contiene /core/ra-core-1.1.js'", "ok('MG: la caché de MG contiene /core/ra-core-1.1.js'", 1)

# ---------------- nota en la propuesta ----------------
PROP = rep(PROP, "# Propuesta MG v1.6.1: dislipidemia con ACC/AHA 2026 + PREVENT\n\n",
  "# Propuesta MG v1.6.1: dislipidemia con ACC/AHA 2026 + PREVENT\n\n**Aprobada (migración) por el médico el 4 dic 2026; dosis por intensidad aprobadas; decisión renal conservadora por defecto pendiente de confirmar.**\n\n", 1)

# ---------------- HTML del panel ----------------
H = rep(H, '                <label class="field">Raza para la PCE<span class="select-wrap"><select id="lip-raza"><option value="otra">Blanca u otra</option><option value="afro">Afroamericana</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>\n', '', 1)
H = rep(H, '<label class="field">TFG (mL/min/1.73 m²)<input type="number" id="lip-tfg" inputmode="decimal" min="1" max="200" placeholder="opcional" /></label>\n              </div>\n',
  '<label class="field">TFG (mL/min/1.73 m²)<input type="number" id="lip-tfg" inputmode="decimal" min="1" max="200" placeholder="CKD-EPI 2021" /></label>\n'
  '                <label class="field">Calcio coronario (CAC), si se hizo<span class="select-wrap"><select id="lip-cac"><option value="">Sin CAC</option><option value="0">0</option><option value="1-99">1–99</option><option value="100-999">100–999</option><option value="1000">≥ 1000</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>\n'
  '              </div>\n'
  '              <button type="button" class="btn btn-secondary btn-sm" id="btn-lip-tfg" style="margin-top:10px"><svg class="ic"><use href="#i-refresh"/></svg>Usar TFG de Función Renal</button>\n', 1)
H = rep(H, '                <label class="check-pill danger-pill"><input type="checkbox" class="lip-in" id="lip-ecv" /> ECV aterosclerótica clínica</label>\n                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-mult" /> Múltiples factores de riesgo de ECV</label>\n',
  '                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-est" /> Toma estatina</label>\n'
  '                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-dial" /> En diálisis</label>\n'
  '                <label class="check-pill danger-pill"><input type="checkbox" class="lip-in" id="lip-ecv" /> ECV aterosclerótica clínica</label>\n'
  '                <label class="check-pill danger-pill"><input type="checkbox" class="lip-in" id="lip-muy" /> ECV de muy alto riesgo</label>\n'
  '                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-dmpot" /> DM con potenciadores: DM ≥ 10 años, albuminuria ≥ 30 mg/g, TFG &lt; 60, retinopatía, neuropatía, ITB &lt; 0.9</label>\n', 1)
H = rep(H, 'Categoría de riesgo ESC/EAS 2019 (meta de LDL)<span', 'Referencia secundaria: categoría ESC/EAS 2019 (meta de LDL)<span', 1)
H = rep(H, 'o ERC con TFG 30–59.</div>', 'o ERC con TFG 30–59. ESC/EAS 2025 mantiene metas; SCORE2. Muy alto riesgo ACC/AHA 2026 = ≥ 2 eventos mayores, o 1 evento mayor y múltiples condiciones de alto riesgo.</div>', 1)
H = rep(H, '<div class="ref-text">ACC/AHA 2018 Colesterol (Grundy et al.); ecuaciones de cohortes agrupadas ACC/AHA 2013; ESC/EAS 2019 Dislipidemias (metas de LDL); NOM-037-SSA2-2012 (dislipidemias). Sin IA: todo se calcula en el teléfono.</div>',
  '<div class="ref-text">ACC/AHA 2026 Dislipidemia (Circulation, DOI 10.1161/CIR.0000000000001423); PREVENT (Khan SS, Circulation 2024;149:430); ESC/EAS 2019 y actualización 2025; KDIGO 2013 Lípidos en ERC; GPC IMSS-233-22 (metas POR PRECISAR); NOM-037-SSA2-2012. Sin IA: todo se calcula en el teléfono.</div>', 1)
# protocolo de Recetas: casilla de diálisis
H = rep(H, '<div class="checks"><label class="check-pill"><input type="checkbox" id="rx-lip-eze" /> Incluir ezetimiba 10 mg (la indico yo)</label></div>',
  '<div class="checks"><label class="check-pill"><input type="checkbox" id="rx-lip-eze" /> Incluir ezetimiba 10 mg (la indico yo)</label><label class="check-pill"><input type="checkbox" id="rx-lip-dial" /> En diálisis</label></div>', 1)
H = rep(H, '          lipEze: $("rx-lip-eze").checked\n', '          lipEze: $("rx-lip-eze").checked,\n          lipDial: $("rx-lip-dial").checked\n', 1)

# ---------------- buscador ----------------
H = rep(H, 'Lípidos · riesgo ASCVD (PCE) y metas de LDL (ESC/EAS)', 'Lípidos · riesgo ASCVD (PREVENT) y metas de LDL (ACC/AHA 2026)', 1)
H = rep(H, 'Estatinas · indicación e intensidad (ACC/AHA 2018)', 'Estatinas · indicación e intensidad (ACC/AHA 2026)', 1)

# ---------------- JS de la calculadora ----------------
JS = r'''      /* =======================================================
         v1.6.1 · CRÓNICOS · DISLIPIDEMIA (ACC/AHA 2026 con PREVENT)
         Migrada el 5 dic 2026 por decisión escrita del médico (4 dic 2026: «Migrar a ACC/AHA 2026»). Fuente única: docs/PROPUESTA-MG-v1.6.1-ACC2026.md.
         Blumenthal RS et al., 2026 ACC/AHA Guideline on the Management of Dyslipidemia (Circulation 2026;153; DOI 10.1161/CIR.0000000000001423);
         Khan SS et al., AHA PREVENT (Circulation 2024;149:430); ESC/EAS 2019 y actualización 2025; KDIGO 2013 Lípidos en ERC; NOM-037-SSA2-2012.
         Funciones puras; no se manda nada a la IA.
      ======================================================= */
      let lipState = null;
      // PREVENT-ASCVD a 10 años, modelo base (Khan 2024; la fe de erratas del 14 oct 2026 no cambia el modelo base).
      // Términos: A = (edad-55)/10; NH = (CT-HDL)*0.02586-3.5; H = (HDL*0.02586-1.3)/0.3; SL = (min(TAS,110)-110)/20; SH = (max(TAS,110)-130)/20;
      // EL = (min(TFG,60)-60)/-15; EH = (max(TFG,60)-90)/-15; AH = antihipertensivo; EST = estatina; TAB = fumador actual.
      const PREVENT_COEF = {
        F: { k: -3.819975, A: 0.719883, NH: 0.1176967, H: -0.151185, SL: -0.0835358, SH: 0.3592852, DM: 0.8348585, TAB: 0.4831078, EL: 0.4864619, EH: 0.0397779, AH: 0.2265309, EST: -0.0592374,
          AHxSH: -0.0395762, ESTxNH: 0.0844423, AxNH: -0.0567839, AxH: 0.0325692, AxSH: -0.1035985, AxDM: -0.2417542, AxTAB: -0.0791142, AxEL: -0.1671492 },
        M: { k: -3.500655, A: 0.7099847, NH: 0.1658663, H: -0.1144285, SL: -0.2837212, SH: 0.3239977, DM: 0.7189597, TAB: 0.3956973, EL: 0.3690075, EH: 0.0203619, AH: 0.2036522, EST: -0.0865581,
          AHxSH: -0.0322916, ESTxNH: 0.114563, AxNH: -0.0300005, AxH: 0.0232747, AxSH: -0.0927024, AxDM: -0.2018525, AxTAB: -0.0970527, AxEL: -0.1217081 }
      };
      const PREVENT_AVISO = "PREVENT se derivó en población de EUA; validación en población mexicana POR PRECISAR.";
      // Riesgo a 10 años en % (sin redondear); null fuera de 30–79 años o con datos faltantes
      function computePrevent(sexo, edad, ct, hdl, tas, tfg, trat, dm, fuma, est) {
        const c = PREVENT_COEF[sexo]; if (!c) return null;
        if (![edad, ct, hdl, tas, tfg].every((v) => Number.isFinite(v) && v > 0)) return null;
        if (edad < 30 || edad > 79) return null;
        const A = (edad - 55) / 10, NH = (ct - hdl) * 0.02586 - 3.5, Hd = (hdl * 0.02586 - 1.3) / 0.3;
        const SL = (Math.min(tas, 110) - 110) / 20, SH = (Math.max(tas, 110) - 130) / 20;
        const EL = (Math.min(tfg, 60) - 60) / -15, EH = (Math.max(tfg, 60) - 90) / -15;
        const ah = trat ? 1 : 0, d = dm ? 1 : 0, tb = fuma ? 1 : 0, es = est ? 1 : 0;
        const x = c.k + c.A * A + c.NH * NH + c.H * Hd + c.SL * SL + c.SH * SH + c.DM * d + c.TAB * tb + c.EL * EL + c.EH * EH + c.AH * ah + c.EST * es +
          c.AHxSH * ah * SH + c.ESTxNH * es * NH + c.AxNH * A * NH + c.AxH * A * Hd + c.AxSH * A * SH + c.AxDM * A * d + c.AxTAB * A * tb + c.AxEL * A * EL;
        return 100 * Math.exp(x) / (1 + Math.exp(x));
      }
      // Cortes ACC/AHA 2026 (Tabla 12): < 3 bajo, 3–< 5 limítrofe, 5–< 10 intermedio, ≥ 10 alto
      function preventCategoria(p) {
        const r = Math.round(p * 10) / 10;
        return r < 3 ? "bajo" : r < 5 ? "limítrofe" : r < 10 ? "intermedio" : "alto";
      }
      // Avisos de rango (no recortan el valor): rangos validados de PREVENT
      function lipAvisosRango(o) {
        const out = [], f = Number.isFinite;
        if (f(o.ct) && (o.ct < 130 || o.ct > 320)) out.push("Colesterol total " + o.ct + " mg/dL fuera de 130–320: el cálculo se hace con el valor capturado, pero está fuera del rango validado.");
        if (f(o.hdl) && (o.hdl < 20 || o.hdl > 100)) out.push("HDL " + o.hdl + " mg/dL fuera de 20–100: el cálculo se hace con el valor capturado, pero está fuera del rango validado.");
        if (f(o.tas) && (o.tas < 90 || o.tas > 180)) out.push("TAS " + o.tas + " mmHg fuera de 90–180: el cálculo se hace con el valor capturado, pero está fuera del rango validado.");
        if (f(o.tfg) && (o.tfg < 15 || o.tfg > 140)) out.push("TFG " + o.tfg + " mL/min/1.73 m² fuera de 15–140: el cálculo se hace con el valor capturado, pero está fuera del rango validado.");
        return out;
      }
      const LIP_DIALISIS = "No iniciar estatina en diálisis (KDIGO 2013); si ya la toma, continuar.";
      const LIP_KDIGO30 = "ACC/AHA 2026 pide alta intensidad en ERC G3+ con ECV; KDIGO 2013 sugiere atorvastatina 20 mg: decisión del médico (POR PRECISAR).";
      const LIP_POT = "Potenciadores de riesgo (considerarlos en el riesgo limítrofe, 2a): antecedente familiar de ASCVD prematura; ascendencia de mayor riesgo (sudasiática, filipina); Lp(a) ≥ 125 nmol/L (50 mg/dL); enfermedades inflamatorias crónicas; menopausia antes de los 45 años o complicaciones del embarazo; con PCRas ≥ 2 mg/L en 2 ocasiones, la alta intensidad es útil (2a). Lista completa de la Tabla 13: POR PRECISAR.";
      const LIP_CAC = "CAC = 0 puede diferir la estatina y repetir el CAC en 3–7 años, excepto con LDL ≥ 190, DM y edad &gt; 40, tabaquismo actual o antecedente familiar fuerte (2a). CAC &gt; 0: iniciar, sobre todo con CAC ≥ 100.";
      // Indicación de estatina (ACC/AHA 2026). o = { ecv, ldl, dm, dmPot, tfg, edad, riesgo (%) }
      function lipIndicacion(o) {
        const edad = Number(o.edad), ldl = Number(o.ldl), tfg = o.tfg === undefined || o.tfg === null ? NaN : Number(o.tfg);
        const riesgo = o.riesgo === null || o.riesgo === undefined ? NaN : Number(o.riesgo);
        const r4075 = Number.isFinite(edad) && edad >= 40 && edad <= 75;
        const erc = Number.isFinite(tfg) && tfg < 60;
        const R = (nivel, txt) => ({ nivel, txt });
        if (o.ecv) {
          if (Number.isFinite(edad) && edad > 75) return R("individualizar", "ECV aterosclerótica clínica en mayor de 75 años: estatina de intensidad moderada o alta, individualizar.");
          return R("alta", "ECV aterosclerótica clínica: estatina de alta intensidad (reducción del LDL ≥ 50 %).");
        }
        if (Number.isFinite(ldl) && ldl >= 190) return R("alta", "LDL ≥ 190 mg/dL: estatina a la dosis máxima tolerada, sin calcular el riesgo (descartar causas secundarias).");
        if (!Number.isFinite(edad)) return R("falta", "Captura la edad para valorar la indicación.");
        if ((o.dm || erc) && r4075) {
          if (o.dm && o.dmPot) return R("alta", "Diabetes de 40–75 años con potenciadores: estatina de alta intensidad (2a), sin calcular el riesgo.");
          if (o.dm) return R("moderada", "Diabetes de 40–75 años: al menos intensidad moderada, sin calcular el riesgo (alta si hay potenciadores de la diabetes).");
          return R("moderada", "ERC G3 o mayor (TFG &lt; 60) de 40–75 años: estatina de intensidad moderada, o moderada + ezetimiba, sin calcular el riesgo.");
        }
        if (edad > 75) return R("individualizar", "Mayor de 75 años en prevención primaria: moderada puede ser razonable si la esperanza de vida es ≥ 2.5 años (2b); decidir según funcionalidad y fragilidad.");
        if (edad < 30) return R("individualizar", "Menor de 30 años: PREVENT no aplica; individualizar (POR PRECISAR).");
        if (Number.isFinite(ldl) && ldl < 70) return R("individualizar", "LDL &lt; 70 mg/dL: fuera del rango 70–189 de la recomendación; individualizar (POR PRECISAR).");
        if (!Number.isFinite(riesgo)) return R("falta", "Captura sexo, CT, HDL, TAS y TFG para calcular el riesgo a 10 años (PREVENT), o marca ECV o diabetes.");
        const nota = Number.isFinite(ldl) ? "" : " (confirma que el LDL esté entre 70 y 189 mg/dL)";
        if (riesgo >= 10) return R("alta", "Prevención primaria con riesgo alto (≥ 10 %): estatina de alta intensidad (reducción del LDL ≥ 50 %)" + nota + ".");
        if (riesgo >= 5) return R("moderada", "Prevención primaria con riesgo intermedio (5–&lt; 10 %): al menos intensidad moderada; en la parte alta del rango, alta intensidad" + nota + ".");
        if (riesgo >= 3) return R("considerar", "Riesgo limítrofe (3–&lt; 5 %): si se decide tratar (decisión compartida), intensidad moderada; por defecto, sin estatina" + nota + ".");
        if (Number.isFinite(ldl) && ldl >= 160) return R("considerar", "Riesgo bajo (&lt; 3 %) con LDL 160–189 mg/dL: la estatina de intensidad moderada es razonable (2a); decisión compartida.");
        return R("estilo", "Riesgo bajo (&lt; 3 %): estilo de vida.");
      }
      const LIP_DOSIS = {
        alta: "Alta intensidad: atorvastatina 40–80 mg o rosuvastatina 20–40 mg c/24 h.",
        moderada: "Intensidad moderada: atorvastatina 10–20 mg o rosuvastatina 5–10 mg c/24 h."
      };
      // Metas ACC/AHA 2026 calculadas por categoría; no-HDL = LDL + 30. o = { ecv, muyAlto, ldl, dm, dmPot, edad, cat, cac }
      function lipMeta2026(o) {
        const ldl = Number(o.ldl), ok = Number.isFinite(ldl) && ldl > 0, edad = Number(o.edad);
        const dm4075 = !!o.dm && Number.isFinite(edad) && edad >= 40 && edad <= 75;
        let meta = null, grupo = "";
        const set = (m, g) => { if (meta === null || m < meta) { meta = m; grupo = g; } };
        if (o.ecv) {
          if (o.muyAlto) set(55, "ECV de muy alto riesgo");
          else if (ok && ldl >= 190) set(55, "ECV con LDL ≥ 190");
          else set(70, "ECV sin muy alto riesgo");
        } else {
          if (o.cat === "alto") set(70, "riesgo alto");
          else if (o.cat === "limítrofe" || o.cat === "intermedio") set(100, "riesgo " + o.cat);
          if (dm4075) set(o.dmPot ? 70 : 100, o.dmPot ? "DM de 40–75 años con potenciadores" : "DM de 40–75 años");
          if (ok && ldl >= 190) set(100, "LDL ≥ 190");
        }
        if (o.cac === "1000") set(55, "CAC ≥ 1000");
        else if (o.cac === "100-999") set(70, "CAC 100–999");
        else if (o.cac === "1-99") set(100, "CAC 1–99");
        if (meta === null) return null;
        return { meta, noHdl: meta + 30, grupo, ldl: ok ? ldl : null, redMinPct: meta <= 70 ? 50 : null,
          enMeta: ok ? ldl < meta : null, redPct: ok ? (ldl < meta ? 0 : Math.round((ldl - meta) / ldl * 1000) / 10) : null,
          ezetimiba: ok ? ldl >= meta : false };
      }
      // Metas ESC/EAS 2019 (referencia secundaria; la actualización 2025 las mantiene) por categoría de riesgo que elige el médico
      const ESC_LDL = { muy_alto: { meta: 55, lbl: "muy alto riesgo" }, alto: { meta: 70, lbl: "alto riesgo" }, moderado: { meta: 100, lbl: "riesgo moderado" }, bajo: { meta: 116, lbl: "riesgo bajo" } };
      function lipMetaEsc(cat, ldl) {
        const c = ESC_LDL[cat]; if (!c) return null;
        const ok = Number.isFinite(ldl) && ldl > 0;
        return { cat, lbl: c.lbl, meta: c.meta, redMinPct: cat === "muy_alto" ? 50 : null, ldl: ok ? ldl : null,
          enMeta: ok ? ldl < c.meta : null, redPct: ok ? (ldl < c.meta ? 0 : Math.round((ldl - c.meta) / ldl * 1000) / 10) : null };
      }
      // Texto para la nota: solo números, sin identificadores
      function lipResumen(o) {
        const f = (v) => Number.isFinite(v);
        const datos = [f(o.edad) ? "edad " + o.edad + " a" : "", f(o.ct) ? "CT " + o.ct : "", f(o.hdl) ? "HDL " + o.hdl : "", f(o.ldl) ? "LDL " + o.ldl : "", f(o.tas) ? "TAS " + o.tas : "",
          f(o.riesgo) ? "riesgo ASCVD a 10 años " + o.riesgo + " %" : "", f(o.meta) ? "meta de LDL &lt; " + o.meta : ""].filter(Boolean).join(", ");
        return "Lípidos (ACC/AHA 2026; PREVENT): " + (datos || "sin datos") + ".";
      }

      function calcLip() {
        const g = (id) => parseFloat($(id).value);
        const sexo = $("lip-sexo").value, edad = g("lip-edad"), tas = g("lip-tas"), ct = g("lip-ct"), hdl = g("lip-hdl"), ldl = g("lip-ldl"), tfg = g("lip-tfg");
        const trat = $("lip-trat").checked, dm = $("lip-dm").checked, fuma = $("lip-fuma").checked, estat = $("lip-est").checked, dial = $("lip-dial").checked;
        const muy = $("lip-muy").checked, ecv = $("lip-ecv").checked || muy, dmPot = $("lip-dmpot").checked, esc = $("lip-esc").value, cac = $("lip-cac").value;
        const any = [edad, tas, ct, hdl, ldl, tfg].some(Number.isFinite) || !!sexo || !!esc || !!cac || document.querySelectorAll(".lip-in:checked").length > 0;
        if (!any) {
          $("lip-res").innerHTML = ""; $("lip-badge").textContent = "--"; $("lip-badge").className = "badge"; $("tile-lipidos-val").textContent = "--"; $("tile-lipidos-val").className = "tile-val";
          lipState = null; delete calcSummaries.lipidos; return;
        }
        const parts = [];
        const add = (cls, tit, body) => parts.push({ cls, tit, body });

        let riesgo = null, cat = null;
        const T = "Riesgo ASCVD a 10 años (PREVENT)";
        if (ecv) add("warn", T, "No aplica con ECV aterosclerótica clínica: se trata sin calcular el riesgo.");
        else if (Number.isFinite(ldl) && ldl >= 190) add("warn", T, "No aplica con LDL ≥ 190 mg/dL: se trata sin calcular el riesgo.");
        else if (Number.isFinite(edad) && (edad < 30 || edad > 79)) add("warn", T, "Fuera del rango validado (30–79 años): no se calcula.");
        else {
          const pv = computePrevent(sexo, edad, ct, hdl, tas, tfg, trat, dm, fuma, estat);
          riesgo = pv === null ? null : Math.round(pv * 10) / 10;
          if (riesgo === null) add("warn", T, "Captura sexo, edad, CT, HDL, TAS y TFG para calcular el riesgo (PREVENT-ASCVD, AHA 2024).");
          else {
            cat = preventCategoria(riesgo);
            add(cat === "alto" ? "danger" : cat === "bajo" ? "ok" : "warn", T,
              "<strong>" + riesgo.toFixed(1) + " %</strong> (" + cat + ": &lt; 3 % bajo, 3–&lt; 5 % limítrofe, 5–&lt; 10 % intermedio, ≥ 10 % alto). Modelo base, ASCVD a 10 años. " + PREVENT_AVISO);
          }
          lipAvisosRango({ ct, hdl, tas, tfg }).forEach((t) => add("warn", "Aviso de rango", t));
        }

        const ind = lipIndicacion({ ecv, ldl, dm, dmPot, tfg, edad, riesgo });
        let ibody = ind.txt;
        if (ind.nivel === "alta" || ind.nivel === "moderada" || ind.nivel === "considerar") {
          ibody += " " + LIP_DOSIS[ind.nivel === "alta" ? "alta" : "moderada"];
          if (Number.isFinite(tfg) && tfg < 60) ibody += " Rosuvastatina con TFG &lt; 60: máximo 20 mg/día; con TFG &lt; 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica y KDIGO 2013; POR PRECISAR cotejo)." + (ind.nivel === "alta" ? " Con intensidad alta, sugiere atorvastatina." : "");
          ibody += " Ezetimiba 10 mg c/24 h si no se alcanza la meta con la estatina a la dosis máxima tolerada. Contraindicaciones: embarazo/lactancia y hepatopatía activa. Vigilancia: perfil lipídico a las 4–12 semanas del inicio o del ajuste (ACC/AHA 2018; POR PRECISAR en la guía 2026); CK solo si hay síntomas musculares.";
        }
        if (cat === "intermedio" || cat === "limítrofe") ibody += " " + LIP_CAC;
        if (cat === "limítrofe") ibody += " " + LIP_POT;
        add(ind.nivel === "estilo" ? "ok" : "warn", "Indicación de estatina (ACC/AHA 2026)", ibody);
        if (Number.isFinite(tfg) && tfg < 30 && (ind.nivel === "alta" || ind.nivel === "moderada")) add("warn", "TFG &lt; 30", LIP_KDIGO30);
        if (dial) add("warn", "Diálisis", LIP_DIALISIS);

        const m26 = lipMeta2026({ ecv, muyAlto: muy, ldl, dm, dmPot, edad, cat, cac });
        let meta = null;
        if (m26) {
          meta = m26.meta;
          const rtxt = m26.ldl === null ? "Captura el LDL actual para comparar." : m26.enMeta ? "LDL actual " + m26.ldl + " mg/dL: en meta." :
            "LDL actual " + m26.ldl + " mg/dL: falta bajar " + m26.redPct + " % para llegar a &lt; " + m26.meta + " mg/dL. Si no se alcanza con la estatina a la dosis máxima tolerada, considerar ezetimiba 10 mg.";
          add(m26.enMeta === false ? "warn" : "ok", "Meta de LDL (ACC/AHA 2026, " + m26.grupo + ")", "LDL &lt; " + m26.meta + " mg/dL y no-HDL &lt; " + m26.noHdl + " mg/dL; " + (m26.redMinPct ? "reducción ≥ 50 % del basal" : "reducción 30–49 %") + ". " + rtxt);
        } else add("ok", "Meta de LDL (ACC/AHA 2026)", "Se calcula con la categoría de riesgo (limítrofe o mayor), DM de 40–75 años, ECV o CAC.");

        const me = lipMetaEsc(esc, ldl);
        if (me) {
          if (meta === null) meta = me.meta;
          const rtxt = me.ldl === null ? "Captura el LDL actual para comparar." : me.enMeta ? "LDL actual " + me.ldl + " mg/dL: en meta." :
            "LDL actual " + me.ldl + " mg/dL: falta bajar " + me.redPct + " % para llegar a &lt; " + me.meta + " mg/dL.";
          add("ok", "Referencia secundaria: meta ESC/EAS 2019 (" + me.lbl + ")", "&lt; " + me.meta + " mg/dL" + (me.redMinPct ? " y reducción ≥ " + me.redMinPct + " % del basal" : "") + ". " + rtxt + " ESC/EAS 2025 mantiene metas; SCORE2.");
        }

        $("lip-res").innerHTML = parts.map((p) => '<div class="alert ' + p.cls + '"><strong>' + p.tit + ":</strong> " + p.body + "</div>").join("");
        const worst = parts.some((p) => p.cls === "danger") ? "danger" : parts.some((p) => p.cls === "warn") ? "warn" : "ok";
        $("lip-badge").textContent = riesgo !== null ? riesgo.toFixed(1) + " %" : "Lípidos"; $("lip-badge").className = "badge " + worst;
        $("tile-lipidos-val").textContent = riesgo !== null ? riesgo.toFixed(1) + " %" : Number.isFinite(ldl) ? "LDL " + ldl : "Lípidos";
        $("tile-lipidos-val").className = "tile-val" + (worst === "danger" ? " lvl-danger" : worst === "warn" ? " lvl-warn" : "");
        lipState = { nivel: ind.nivel, riesgo, ldl, tfg, edad, dial };
        calcSummaries.lipidos = lipResumen({ edad, ct, hdl, ldl, tas, riesgo, meta }).replace(/&lt;/g, "<");
      }
      document.querySelectorAll("#calc-lipidos input, #calc-lipidos select").forEach((e) => { e.addEventListener("input", calcLip); e.addEventListener("change", calcLip); });
      $("btn-lip-tfg").addEventListener("click", () => {
        if (!renalState.valid || renalState.pediatric || !Number.isFinite(renalState.egfr)) { showToast("Captura primero la Función Renal de un adulto."); return; }
        $("lip-tfg").value = Math.round(renalState.egfr);
        if (!$("lip-edad").value) $("lip-edad").value = Math.round(renalState.age);
        calcLip(); showToast("TFG (CKD-EPI 2021) traída de Función Renal.");
      });
      $("btn-lip-note").addEventListener("click", () => {
        if (!calcSummaries.lipidos) { showToast("Captura datos en la calculadora de lípidos."); return; }
        appendToNota(calcSummaries.lipidos);
      });
      $("btn-lip-rx").addEventListener("click", () => {
        const edad = parseFloat($("lip-edad").value), tfg = parseFloat($("lip-tfg").value);
        if (Number.isFinite(edad)) $("rx-edad").value = Math.round(edad);
        if (Number.isFinite(tfg)) $("rx-tfg").value = Math.round(tfg);
        const niv = lipState && (lipState.nivel === "alta" || lipState.nivel === "moderada") ? lipState.nivel : "";
        $("rx-lip-int").value = niv; $("rx-lip-est").value = "atorvastatina"; $("rx-lip-eze").checked = false; $("rx-lip-dial").checked = $("lip-dial").checked;
        selectProtocol("lipidos"); switchTab("tab-rx");
        showToast(niv ? "Estatina de intensidad " + niv + " (atorvastatina por defecto). Marca la ezetimiba solo si la indicas." : "El cálculo no indica intensidad alta o moderada: revisa antes de recetar.");
      });

'''
H = region(H, "      /* =======================================================\n         v1.6.1 · CRÓNICOS · DISLIPIDEMIA\n",
           "      /* =======================================================\n         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS\n", JS)

# ---------------- MG_DRUGS y validación renal con varios cortes ----------------
H = rep(H, 'max: 40, tfgTope: { tfg: 30, max: 10 }, pregAvoid: true, crono: true }', 'max: 40, tfgTope: [{ tfg: 30, max: 10 }, { tfg: 60, max: 20 }], pregAvoid: true, crono: true }', 1)
H = rep(H, '          if (d.tfgTope && Number.isFinite(ctx.tfg) && ctx.tfg < d.tfgTope.tfg && fx.dailyMg > d.tfgTope.max) warns.push("⛔ " + d.gen + " con TFG < " + d.tfgTope.tfg + ": máximo " + d.tfgTope.max.toLocaleString("en-US") + " mg/día");\n',
  '          if (d.tfgTope && Number.isFinite(ctx.tfg)) {\n'
  '            const tt = [].concat(d.tfgTope).sort((a, b) => a.tfg - b.tfg).find((x) => ctx.tfg < x.tfg && fx.dailyMg > x.max);\n'
  '            if (tt) warns.push("⛔ " + d.gen + " con TFG < " + tt.tfg + ": máximo " + tt.max.toLocaleString("en-US") + " mg/día");\n'
  '          }\n', 1)

# ---------------- protocolo «lipidos» ----------------
H = rep(H, '          if (!niv && Number.isFinite(c.lipRiesgo)) niv = c.lipRiesgo >= 20 ? "alta" : c.lipRiesgo >= 7.5 ? "moderada" : null;\n', '', 1)
H = rep(H, '          const renal = est === "rosuvastatina" && Number.isFinite(c.tfg) && c.tfg < 30;\n          let guide = "PROTOCOLO: DISLIPIDEMIA (ACC/AHA 2018 · ESC/EAS 2019 · NOM-037-SSA2-2012)\\n";\n          if (niv) {\n            if (renal && niv === "alta") { est = "atorvastatina"; guide += "• TFG < 30: la rosuvastatina tiene máximo 10 mg/día (ficha técnica; POR PRECISAR cotejo); con intensidad alta se usa atorvastatina, que no requiere ajuste renal.\\n"; }\n            const rosuRenal = est === "rosuvastatina" && renal;\n            const mg = est === "atorvastatina" ? (niv === "alta" ? 40 : 20) : rosuRenal ? 5 : (niv === "alta" ? 20 : 10);\n',
  '          const t30 = Number.isFinite(c.tfg) && c.tfg < 30, t60 = Number.isFinite(c.tfg) && c.tfg < 60;\n          let guide = "PROTOCOLO: DISLIPIDEMIA (ACC/AHA 2026 · PREVENT · ESC/EAS 2019 · KDIGO 2013 · NOM-037-SSA2-2012)\\n";\n          if (niv) {\n            const kdigo = t30 && niv === "alta";\n            if (kdigo) { est = "atorvastatina"; guide += "• TFG < 30: " + LIP_KDIGO30 + "\\n"; }\n            const rosuRenal = est === "rosuvastatina" && t30;\n            const mg = est === "atorvastatina" ? (kdigo ? 20 : niv === "alta" ? 40 : 20) : rosuRenal ? 5 : (niv === "alta" ? 20 : 10);\n', 1)
H = rep(H, '(" + (niv === "alta" ? "alta: atorvastatina 40–80 mg o rosuvastatina 20–40 mg" : "moderada: atorvastatina 10–20 mg o rosuvastatina 5–10 mg") + ").\\n";\n            if (rosuRenal) guide += "• TFG < 30: rosuvastatina iniciar 5 mg, máximo 10 mg/día (ficha técnica; POR PRECISAR cotejo).\\n";\n',
  '(" + (kdigo ? "TFG < 30: tope de KDIGO 2013" : niv === "alta" ? "alta: atorvastatina 40–80 mg o rosuvastatina 20–40 mg" : "moderada: atorvastatina 10–20 mg o rosuvastatina 5–10 mg") + ").\\n";\n            if (est === "rosuvastatina" && t60) guide += "• TFG < 60: rosuvastatina máximo 20 mg/día; con TFG < 30, iniciar 5 mg y máximo 10 mg/día (ficha técnica y KDIGO 2013; POR PRECISAR cotejo).\\n";\n', 1)
H = rep(H, 'a la dosis máxima tolerada (ACC/AHA 2018).\\n";', 'a la dosis máxima tolerada (ACC/AHA 2026).\\n";', 1)
H = rep(H, '          guide += "• Contraindicaciones: embarazo/lactancia y hepatopatía activa.\\n• Vigilancia: perfil lipídico a las 4–12 semanas del inicio o del ajuste (ACC/AHA 2018); CK solo si hay síntomas musculares.\\n";\n',
  '          if (c.lipDial) guide += "• " + LIP_DIALISIS + "\\n";\n          guide += "• Contraindicaciones: embarazo/lactancia y hepatopatía activa.\\n• Vigilancia: perfil lipídico a las 4–12 semanas del inicio o del ajuste (ACC/AHA 2018; POR PRECISAR en la guía 2026); CK solo si hay síntomas musculares.\\n";\n', 1)
H = rep(H, 'No tomarla en embarazo o lactancia.\\nAvisar si hay dolor', 'No tomarla en embarazo o lactancia.\\nSi puede embarazarse, usar método anticonceptivo.\\nAvisar si hay dolor', 1)

# ---------------- pruebas ----------------
T_A = r'''          ["v1.6.1 Lípidos: PREVENT-ASCVD 10 años (casos del documento ±0.1: 9.195 / 10.194 / 2.102 / 10.594 con estatina; extras 14.205 / 5.568 / 16.273), fuera de 30–79 años no calcula y la PCE ya no existe", () => {
            const P = computePrevent, near = (v, x) => v !== null && Math.abs(v - x) <= 0.1;
            return near(P("F", 50, 200, 45, 160, 90, true, true, false, false), 9.195) && near(P("M", 50, 200, 45, 160, 90, true, true, false, false), 10.194) &&
              near(P("F", 45, 200, 60, 120, 95, false, true, false, false), 2.102) && near(P("M", 75, 240, 90, 130, 105, true, false, false, true), 10.594) &&
              near(P("M", 66, 188, 52, 148, 67, false, true, true, true), 14.205) && near(P("M", 60, 210, 45, 140, 80, false, false, false, false), 5.568) &&
              near(P("F", 70, 220, 50, 150, 45, true, false, true, false), 16.273) &&
              P("F", 29, 200, 45, 120, 90, false, false, false, false) === null && P("F", 80, 200, 45, 120, 90, false, false, false, false) === null &&
              P("", 50, 200, 45, 120, 90, false, false, false, false) === null && P("F", 50, 200, 45, 120, NaN, false, false, false, false) === null &&
              typeof computePCE === "undefined" && !$("lip-raza") && !!$("lip-tfg") && !!$("btn-lip-tfg") && !!$("lip-est") && /población de EUA/.test(PREVENT_AVISO) && /POR PRECISAR/.test(PREVENT_AVISO);
          }],
          ["v1.6.1 Lípidos: cortes PREVENT 2026 (< 3 bajo, 3–< 5 limítrofe, 5–< 10 intermedio, ≥ 10 alto)", () => {
            const c = preventCategoria;
            return c(2.9) === "bajo" && c(3) === "limítrofe" && c(4.9) === "limítrofe" && c(5) === "intermedio" && c(9.9) === "intermedio" && c(10) === "alto" && c(25) === "alto";
          }],
          ["v1.6.1 Lípidos: indicación ACC/AHA 2026 (ECV alta y > 75 a individualizar; LDL 190 máxima tolerada; DM/ERC 40–75 ≥ moderada; PREVENT 10 % alta, 7 % moderada, 4 % limítrofe sin estatina por defecto, 2 % estilo; > 75 a 2.5 años)", () => {
            const n = (o) => lipIndicacion(o).nivel, t = (o) => lipIndicacion(o).txt;
            return n({ ecv: true, ldl: 100, edad: 60 }) === "alta" && n({ ecv: true, ldl: 100, edad: 80 }) === "individualizar" && /moderada o alta, individualizar/.test(t({ ecv: true, edad: 80 })) &&
              n({ ldl: 190, edad: 50 }) === "alta" && /máxima tolerada/.test(t({ ldl: 190, edad: 50 })) &&
              n({ dm: true, edad: 50, ldl: 120 }) === "moderada" && n({ dm: true, dmPot: true, edad: 50, ldl: 120 }) === "alta" && n({ edad: 60, ldl: 120, tfg: 50 }) === "moderada" &&
              n({ edad: 55, ldl: 130, riesgo: 12 }) === "alta" && n({ edad: 55, ldl: 130, riesgo: 7 }) === "moderada" && n({ edad: 55, ldl: 130, riesgo: 4 }) === "considerar" && /por defecto, sin estatina/.test(t({ edad: 55, ldl: 130, riesgo: 4 })) &&
              n({ edad: 55, ldl: 130, riesgo: 2 }) === "estilo" && n({ edad: 55, ldl: 130 }) === "falta" && n({ edad: 55, ldl: 60, riesgo: 10 }) === "individualizar" &&
              n({ edad: 80, ldl: 130 }) === "individualizar" && /esperanza de vida es ≥ 2\.5 años \(2b\)/.test(t({ edad: 80, ldl: 130 })) && n({ dm: true, edad: 35, ldl: 130, riesgo: 4 }) === "considerar";
          }],
          ["v1.6.1 Lípidos: metas ACC/AHA 2026 por categoría (limítrofe/intermedio/DM 40–75 < 100; alto/CAC 100–999/ECV < 70; muy alto/CAC ≥ 1000 < 55), no-HDL = LDL + 30 y ezetimiba si no llega", () => {
            const m = lipMeta2026;
            const a = m({ cat: "limítrofe", ldl: 120 }), b = m({ cat: "intermedio", ldl: 90 }), c = m({ cat: "alto", ldl: 100 }), d = m({ dm: true, edad: 60, ldl: 110 });
            return a.meta === 100 && a.noHdl === 130 && a.enMeta === false && a.redPct === 16.7 && a.ezetimiba === true && a.redMinPct === null && b.meta === 100 && b.enMeta === true && b.ezetimiba === false &&
              c.meta === 70 && c.noHdl === 100 && c.redMinPct === 50 && d.meta === 100 && m({ dm: true, dmPot: true, edad: 60 }).meta === 70 &&
              m({ ecv: true, ldl: 90 }).meta === 70 && m({ ecv: true, muyAlto: true, ldl: 90 }).meta === 55 && m({ ecv: true, muyAlto: true }).noHdl === 85 &&
              m({ cat: "intermedio", cac: "1000" }).meta === 55 && m({ cat: "intermedio", cac: "100-999" }).meta === 70 && m({ cat: "bajo" }) === null && m({}) === null;
          }],
'''
H = region(H, '          ["v1.6.1 Lípidos: PCE 2013', '          ["v1.6.1 Lípidos: metas de LDL ESC/EAS 2019', T_A)
H = rep(H, '["v1.6.1 Lípidos: metas de LDL ESC/EAS 2019 (55 / 70 / 100 / 116) con % de reducción', '["v1.6.1 Lípidos: referencia ESC/EAS 2019 (55 / 70 / 100 / 116) con % de reducción', 1)

T_B = r'''          ["v1.6.1 Lípidos: rosuvastatina 40 mg con TFG 50 da ⛔ (tope 20) y 20 mg no; con TFG 25 el tope es 10; atorvastatina 80 mg sin ⛔ y 120 mg con ⛔; ezetimiba máximo 10 mg", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r40 = w("rosuvastatina", 2, 50, 20), r20 = w("rosuvastatina", 1, 50, 20), s20 = w("rosuvastatina", 1, 25, 20), s10 = w("rosuvastatina", 1, 25, 10), a80 = w("atorvastatina", 2, 90, 40), a120 = w("atorvastatina", 3, 90, 40);
            const tt = MG_DRUGS.rosuvastatina.tfgTope;
            return Array.isArray(tt) && tt.length === 2 && tt[0].tfg === 30 && tt[0].max === 10 && tt[1].tfg === 60 && tt[1].max === 20 && MG_DRUGS.metformina.tfgTope.tfg === 45 &&
              MG_DRUGS.atorvastatina.max === 80 && MG_DRUGS.rosuvastatina.max === 40 && MG_DRUGS.ezetimiba.max === 10 &&
              r40.some((x) => x.startsWith("⛔") && /TFG < 60: máximo 20 mg\/día/.test(x)) && !r20.some((x) => x.startsWith("⛔")) &&
              s20.some((x) => x.startsWith("⛔") && /TFG < 30: máximo 10 mg\/día/.test(x)) && !s10.some((x) => x.startsWith("⛔")) && w("rosuvastatina", 2, 90, 20).length === 0 &&
              a80.length === 0 && a120.some((x) => x.startsWith("⛔") && /excede el máximo/.test(x)) && w("ezetimiba", 2, 90, 10).some((x) => x.startsWith("⛔")) && w("ezetimiba", 1, 90, 10).length === 0 &&
              validateReceta([{ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "" }], { tfg: 90, embarazo: true }).some((x) => /EMBARAZO/.test(x)) &&
              formatRxItem({ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 40 }).line.indexOf("(40 mg)") > 0 && /tabletas de 40 mg/.test(formatRxItem({ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 40 }).title);
          }],
'''
H = region(H, '          ["v1.6.1 Lípidos: rosuvastatina 20 mg con TFG 25', '          ["v1.6.1 Lípidos: protocolo de Recetas', T_B)
H = rep(H, 'TFG < 30) y borrador al Recetario con catId válido", () => {', 'TFG < 30) y borrador al Recetario (catId = clave MG; en el Recetario entra como medicamento libre)", () => {', 1)
H = rep(H, 'const d = buildProtocolData("lipidos", Object.assign({}, base, { lipRiesgo: 25 })), z = buildProtocolData("lipidos", base);', 'const z = buildProtocolData("lipidos", base);', 1)
H = rep(H, 'd.items.length === 1 && d.items[0].key === "atorvastatina" && d.items[0].mgTab === 40 && z.items.length === 0', 'z.items.length === 0', 1)

T_C = r'''          ["v1.6.1 Lípidos: TFG 25 con intensidad alta cambia a atorvastatina 20 mg con el aviso de KDIGO 2013; TFG 45 deja rosuvastatina 20 mg sin ⛔; TFG 90 sigue en 40 mg; indicaciones con anticoncepción", () => {
            const base = { edad: 55, peso: 80, tfg: 90, redflags: 0 };
            const a = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "alta", lipEst: "atorvastatina" }));
            const b = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "alta", lipEst: "rosuvastatina" }));
            const c = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 45, lipInt: "alta", lipEst: "rosuvastatina" }));
            const d = buildProtocolData("lipidos", Object.assign({}, base, { lipInt: "alta", lipEst: "atorvastatina" }));
            return a.items[0].key === "atorvastatina" && a.items[0].mgTab === 20 && b.items[0].key === "atorvastatina" && b.items[0].mgTab === 20 && /KDIGO 2013 sugiere atorvastatina 20 mg: decisión del médico \(POR PRECISAR\)/.test(a.guide) &&
              validateReceta(a.items, { tfg: 25 }).length === 0 && c.items[0].key === "rosuvastatina" && c.items[0].mgTab === 20 && validateReceta(c.items, { tfg: 45 }).length === 0 &&
              d.items[0].mgTab === 40 && !/KDIGO 2013 sugiere/.test(d.guide) && /Si puede embarazarse, usar método anticonceptivo\./.test(d.indic);
          }],
          ["v1.6.1 Lípidos: casilla «En diálisis» (calculadora y Recetas) con el aviso «No iniciar estatina en diálisis (KDIGO 2013); si ya la toma, continuar»", () => {
            const base = { edad: 60, peso: 80, tfg: 10, redflags: 0, lipInt: "moderada", lipEst: "atorvastatina" };
            const a = buildProtocolData("lipidos", Object.assign({}, base, { lipDial: true })), b = buildProtocolData("lipidos", base);
            return /No iniciar estatina en diálisis \(KDIGO 2013\); si ya la toma, continuar/.test(a.guide) && !/en diálisis/.test(b.guide) && LIP_DIALISIS.indexOf("No iniciar estatina en diálisis (KDIGO 2013)") === 0 &&
              !!$("lip-dial") && !!$("rx-lip-dial") && getRxCtx().lipDial === false;
          }],
          ["v1.6.1 Lípidos: avisos de rango sin recortar el valor (CT fuera de 130–320, HDL de 20–100, TAS de 90–180, TFG de 15–140)", () => {
            const r = lipAvisosRango;
            return r({ ct: 129, hdl: 50, tas: 120, tfg: 90 }).length === 1 && r({ ct: 321, hdl: 50, tas: 120, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 19, tas: 120, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 101, tas: 120, tfg: 90 }).length === 1 &&
              r({ ct: 200, hdl: 50, tas: 89, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 50, tas: 181, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 50, tas: 120, tfg: 14 }).length === 1 && r({ ct: 200, hdl: 50, tas: 120, tfg: 141 }).length === 1 &&
              r({ ct: 130, hdl: 20, tas: 90, tfg: 15 }).length === 0 && r({ ct: 320, hdl: 100, tas: 180, tfg: 140 }).length === 0 && r({ ct: NaN, hdl: NaN, tas: NaN, tfg: NaN }).length === 0 &&
              /TAS 181 mmHg fuera de 90–180/.test(r({ tas: 181 })[0]) && computePrevent("M", 60, 340, 45, 120, 80, false, false, false, false) !== null;
          }],
'''
H = rep(H, '          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos', T_C + '          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos', 1)

save(r"\apps\mg\index.html", H); save(r"\index.html", HUB); save(r"\docs\Resident-Assist-plan.md", PLAN)
save(r"\CLAUDE.md", CL); save(r"\README.md", RM); save(r"\pruebas\e2e_ra.cjs", E2E); save(r"\docs\PROPUESTA-MG-v1.6.1-ACC2026.md", PROP)
print("OK")
