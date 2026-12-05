# MG Assist v1.6.1 «Crónicos · Dislipidemia» (contenido clínico aprobado por escrito por el médico, 4 dic 2026: «Sí, apruebo lípidos»).
# Riesgo ASCVD a 10 años (PCE 2013), indicación de estatina (ACC/AHA 2018), metas de LDL (ESC/EAS 2019), atorvastatina/rosuvastatina/ezetimiba
# en MG_DRUGS (campo pm = presentaciones por tableta), protocolo "lipidos" en Recetas, buscador y 6 pruebas nuevas. 74 -> 80 pruebas.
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

H = load(r"\apps\mg\index.html"); S = load(r"\apps\mg\sw.js"); HUB = load(r"\index.html"); PLAN = load(r"\docs\Resident-Assist-plan.md")

# ---- versión y contador ----
H = rep(H, 'MG Assist v1.6 · Tema "Base44"', 'MG Assist v1.6.1 · Tema "Base44"', 1)
H = rep(H, 'MG · v1.6<', 'MG · v1.6.1<', 1)
H = rep(H, '<strong>MG Assist v1.6</strong>', '<strong>MG Assist v1.6.1</strong>', 1)
H = rep(H, 'Ajustes · MG Assist v1.6<', 'Ajustes · MG Assist v1.6.1<', 1)
H = rep(H, 'version: "1.6", prefix: "ra_v1_"', 'version: "1.6.1", prefix: "ra_v1_"', 1)
H = rep(H, 'Autodiagnóstico determinístico (74 pruebas)', 'Autodiagnóstico determinístico (80 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (74)', 'Ejecutar pruebas (80)', 1)
H = rep(H, '& 74 PRUEBAS', '& 80 PRUEBAS', 1)
H = rep(H, '// 74 Pruebas Determinísticas Reales', '// 80 Pruebas Determinísticas Reales', 1)
S = rep(S, 'Service Worker Offline-First para MG Assist v1.6 ', 'Service Worker Offline-First para MG Assist v1.6.1 ', 1)
S = rep(S, 'const CACHE_NAME = "mg-assist-v1.6";', 'const CACHE_NAME = "mg-assist-v1.6.1";', 1)

# ---- Hub: palabras clave (versión y contador los hace bump_docs.py) ----
HUB = rep(HUB, '"diabetes", "dm2", "metformina", "insulina basal"]', '"diabetes", "dm2", "metformina", "insulina basal", "colesterol", "estatina", "lipidos", "ascvd"]', 1)

# ---- HTML: tile en Crónicos ----
H = rep(H, '<h2>Crónicos (1)</h2>', '<h2>Crónicos (2)</h2>', 1)
H = rep(H, '''<span class="tile-title">Diabetes tipo 2</span><span class="tile-sub">Metas · metformina · insulina basal</span>
          </button>
''', '''<span class="tile-title">Diabetes tipo 2</span><span class="tile-sub">Metas · metformina · insulina basal</span>
          </button>
          <button type="button" class="tile" data-calc="lipidos" data-mod="calc-lipidos">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-heart"/></svg></span><span class="tile-val" id="tile-lipidos-val">--</span></div>
            <span class="tile-title">Lípidos</span><span class="tile-sub">Riesgo ASCVD · estatina · meta de LDL</span>
          </button>
''', 1)

# ---- HTML: panel #calc-lipidos ----
H = rep(H, '''Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
''', '''Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>

        <!-- 10. CRÓNICOS · DISLIPIDEMIA (v1.6.1) -->
        <div id="calc-lipidos" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-heart"/></svg>Lípidos y riesgo cardiovascular</h3><span class="badge" id="lip-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Sexo<span class="select-wrap"><select id="lip-sexo"><option value="">Elegir...</option><option value="M">Hombre</option><option value="F">Mujer</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
                <label class="field">Raza para la PCE<span class="select-wrap"><select id="lip-raza"><option value="otra">Blanca u otra</option><option value="afro">Afroamericana</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
                <label class="field">Edad (años)<input type="number" id="lip-edad" inputmode="numeric" min="18" max="110" placeholder="55" /></label>
                <label class="field">TAS (mmHg)<input type="number" id="lip-tas" inputmode="numeric" min="60" max="260" placeholder="120" /></label>
                <label class="field">Colesterol total (mg/dL)<input type="number" id="lip-ct" inputmode="numeric" min="50" max="600" placeholder="213" /></label>
                <label class="field">HDL (mg/dL)<input type="number" id="lip-hdl" inputmode="numeric" min="10" max="150" placeholder="50" /></label>
                <label class="field">LDL actual (mg/dL)<input type="number" id="lip-ldl" inputmode="numeric" min="10" max="600" placeholder="130" /></label>
                <label class="field">TFG (mL/min/1.73 m²)<input type="number" id="lip-tfg" inputmode="decimal" min="1" max="200" placeholder="opcional" /></label>
              </div>
              <div class="mini-label" style="margin-top:12px">Factores de riesgo</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-trat" /> Tratamiento antihipertensivo</label>
                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-dm" /> Diabetes</label>
                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-fuma" /> Fuma actualmente</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="lip-in" id="lip-ecv" /> ECV aterosclerótica clínica</label>
                <label class="check-pill"><input type="checkbox" class="lip-in" id="lip-mult" /> Múltiples factores de riesgo de ECV</label>
              </div>
              <label class="field" style="margin-top:10px">Categoría de riesgo ESC/EAS 2019 (meta de LDL)<span class="select-wrap"><select id="lip-esc"><option value="">Elegir...</option><option value="muy_alto">Muy alto (LDL &lt; 55 mg/dL)</option><option value="alto">Alto (LDL &lt; 70 mg/dL)</option><option value="moderado">Moderado (LDL &lt; 100 mg/dL)</option><option value="bajo">Bajo (LDL &lt; 116 mg/dL)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <div class="ref-text" style="margin-top:6px">Muy alto = ECV clínica, DM con daño a órgano o ERC con TFG &lt; 30. Alto = LDL ≥ 190, DM sin daño a órgano o ERC con TFG 30–59.</div>
            </div>
            <div id="lip-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-lip-rx"><svg class="ic"><use href="#i-pill"/></svg>Llevar a Recetas</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-lip-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>
            <div class="ref-text">ACC/AHA 2018 Colesterol (Grundy et al.); ecuaciones de cohortes agrupadas ACC/AHA 2013; ESC/EAS 2019 Dislipidemias (metas de LDL); NOM-037-SSA2-2012 (dislipidemias). Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
''', 1)

# ---- HTML: tile y extras en Recetas ----
H = rep(H, '''<span class="tile-sub">Metformina por TFG · basal opcional</span></button>
''', '''<span class="tile-sub">Metformina por TFG · basal opcional</span></button>
          <button type="button" class="tile" data-proto="lipidos"><span class="tile-title">Dislipidemia · Estatina</span><span class="tile-sub">Atorvastatina / rosuvastatina · ezetimiba opcional</span></button>
''', 1)
H = rep(H, '''<option value="nph">NPH (frasco)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
          </div>
          <div id="rx-alerts"></div>''', '''<option value="nph">NPH (frasco)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
          </div>
          <div id="rx-extra-lipidos" class="hidden">
            <div class="grid-2">
              <label class="field">Intensidad<span class="select-wrap"><select id="rx-lip-int"><option value="">Sin estatina</option><option value="moderada">Moderada</option><option value="alta">Alta</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">Estatina<span class="select-wrap"><select id="rx-lip-est"><option value="atorvastatina">Atorvastatina</option><option value="rosuvastatina">Rosuvastatina</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div class="checks"><label class="check-pill"><input type="checkbox" id="rx-lip-eze" /> Incluir ezetimiba 10 mg (la indico yo)</label></div>
          </div>
          <div id="rx-alerts"></div>''', 1)

# ---- JS: MG_DRUGS (claves = ids de apps/receta/catalogo.js) ----
H = rep(H, '''max: 2550, minTfg: 30, tfgTope: { tfg: 45, max: 1000 } },
''', '''max: 2550, minTfg: 30, tfgTope: { tfg: 45, max: 1000 } },
        atorvastatina: { gen: "Atorvastatina", pres: "tabletas de 20 mg", mg: 20, pm: [20, 40], uni: "tableta", via: "oral", max: 80, pregAvoid: true, crono: true },
        rosuvastatina: { gen: "Rosuvastatina", pres: "tabletas de 10 mg", mg: 10, pm: [5, 10, 20], uni: "tableta", via: "oral", max: 40, tfgTope: { tfg: 30, max: 10 }, pregAvoid: true, crono: true },
        ezetimiba: { gen: "Ezetimiba", pres: "tabletas de 10 mg", mg: 10, uni: "tableta", via: "oral", max: 10, pregAvoid: true, crono: true },
''', 1)

# ---- JS: presentación por tableta (item.mgTab) en formatRxItem y raBuildBorrador ----
H = rep(H, '''      function formatRxItem(item) {
        const d = MG_DRUGS[item.key];''', '''      // v1.6.1: fármacos con varias presentaciones por tableta (d.pm); item.mgTab elige una de ellas
      function rxMgTab(item, d) { return d.pm && d.pm.indexOf(Number(item.mgTab)) >= 0 ? Number(item.mgTab) : d.mg; }
      function rxPresTxt(item, d) { const m = rxMgTab(item, d); return m !== d.mg ? "tabletas de " + m + " mg" : d.pres; }
      function formatRxItem(item) {
        const d = MG_DRUGS[item.key];''', 1)
H = rep(H, '''        const dosisMg = d.mg ? " (" + (d.mg * cant) + " mg)" : "";''', '''        const mgT = rxMgTab(item, d);
        const dosisMg = mgT ? " (" + (mgT * cant) + " mg)" : "";''', 1)
H = rep(H, '''        return { title: d.gen.toUpperCase() + " — " + d.pres, line, total, controlado: d.controlado || "", gen: d.gen, dailyMg: d.mg ? d.mg * cant * tpd : 0 };''',
 '''        return { title: d.gen.toUpperCase() + " — " + rxPresTxt(item, d), line, total, controlado: d.controlado || "", gen: d.gen, dailyMg: mgT ? mgT * cant * tpd : 0 };''', 1)
H = rep(H, 'gen: d.gen, pres: d.pres, via: d.via,', 'gen: d.gen, pres: rxPresTxt(it, d), via: d.via,', 1)
H = rep(H, '''cant + " " + uni + (d.mg ? " (" + (d.mg * cant) + " mg)" : ""),''', '''cant + " " + uni + (rxMgTab(it, d) ? " (" + (rxMgTab(it, d) * cant) + " mg)" : ""),''', 1)
H = rep(H, 'mgToma: d.mg ? fin0(d.mg * cant) : 0,', 'mgToma: rxMgTab(it, d) ? fin0(rxMgTab(it, d) * cant) : 0,', 1)
H = rep(H, '''rxState.items.push(MG_DRUGS[k].ui ? { key: k, cant: 10, freq: 24, dias: 30, nota: "" } : { key: k, cant: 1, freq: 8, dias: 5, nota: "" });''',
 '''rxState.items.push(MG_DRUGS[k].ui ? { key: k, cant: 10, freq: 24, dias: 30, nota: "" } : MG_DRUGS[k].crono ? { key: k, cant: 1, freq: 24, dias: 30, nota: "" } : { key: k, cant: 1, freq: 8, dias: 5, nota: "" });''', 1)

# ---- JS: contexto y visibilidad de Recetas ----
H = rep(H, '''          dm2Tipo: $("rx-dm2-tipo").value
        };''', '''          dm2Tipo: $("rx-dm2-tipo").value,
          lipInt: $("rx-lip-int").value,
          lipEst: $("rx-lip-est").value,
          lipEze: $("rx-lip-eze").checked
        };''', 1)
H = rep(H, '''        $("rx-extra-dm2").classList.toggle("hidden", activeProto !== "dm2");
''', '''        $("rx-extra-dm2").classList.toggle("hidden", activeProto !== "dm2");
        $("rx-extra-lipidos").classList.toggle("hidden", activeProto !== "lipidos");
''', 1)
H = rep(H, '"rx-dm2-yatoma", "rx-dm2-ins", "rx-dm2-ui", "rx-dm2-tipo"].forEach', '"rx-dm2-yatoma", "rx-dm2-ins", "rx-dm2-ui", "rx-dm2-tipo", "rx-lip-int", "rx-lip-est", "rx-lip-eze"].forEach', 1)

# ---- JS: protocolo "lipidos" ----
H = rep(H, '''        // lumbalgia
        if (c.redflags > 0) {''', r'''        if (proto === "lipidos") {
          const items = [];
          let niv = c.lipInt === "alta" || c.lipInt === "moderada" ? c.lipInt : null;
          if (!niv && Number.isFinite(c.lipRiesgo)) niv = c.lipRiesgo >= 20 ? "alta" : c.lipRiesgo >= 7.5 ? "moderada" : null;
          let est = c.lipEst === "rosuvastatina" ? "rosuvastatina" : "atorvastatina";
          const renal = est === "rosuvastatina" && Number.isFinite(c.tfg) && c.tfg < 30;
          let guide = "PROTOCOLO: DISLIPIDEMIA (ACC/AHA 2018 · ESC/EAS 2019 · NOM-037-SSA2-2012)\n";
          if (niv) {
            if (renal && niv === "alta") { est = "atorvastatina"; guide += "• TFG < 30: la rosuvastatina tiene máximo 10 mg/día (ficha técnica; POR PRECISAR cotejo); con intensidad alta se usa atorvastatina, que no requiere ajuste renal.\n"; }
            const rosuRenal = est === "rosuvastatina" && renal;
            const mg = est === "atorvastatina" ? (niv === "alta" ? 40 : 20) : rosuRenal ? 5 : (niv === "alta" ? 20 : 10);
            items.push({ key: est, cant: 1, freq: 24, dias: 30, nota: "a la misma hora todos los días", mgTab: mg });
            guide += "• Estatina de intensidad " + niv + ": " + MG_DRUGS[est].gen.toLowerCase() + " " + mg + " mg c/24 h por 30 días (" + (niv === "alta" ? "alta: atorvastatina 40–80 mg o rosuvastatina 20–40 mg" : "moderada: atorvastatina 10–20 mg o rosuvastatina 5–10 mg") + ").\n";
            if (rosuRenal) guide += "• TFG < 30: rosuvastatina iniciar 5 mg, máximo 10 mg/día (ficha técnica; POR PRECISAR cotejo).\n";
          } else guide += "• Sin estatina en este protocolo: elige la intensidad o calcula la indicación en Crónicos · Lípidos.\n";
          if (c.lipEze) {
            items.push({ key: "ezetimiba", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 10 });
            guide += "• Ezetimiba 10 mg c/24 h: si no se alcanza la meta con la estatina a la dosis máxima tolerada (ACC/AHA 2018).\n";
          } else guide += "• Ezetimiba: no incluida (solo si el médico la marca).\n";
          guide += "• Contraindicaciones: embarazo/lactancia y hepatopatía activa.\n• Vigilancia: perfil lipídico a las 4–12 semanas del inicio o del ajuste (ACC/AHA 2018); CK solo si hay síntomas musculares.\n";
          return { title: "Dislipidemia · Estatina", diag: "Dislipidemia", guide, items, indic: "Tomar la estatina todos los días a la misma hora.\nCuidar la alimentación, hacer ejercicio y no fumar.\nNo tomarla en embarazo o lactancia.\nAvisar si hay dolor o debilidad muscular sin causa.\nPerfil de lípidos de control a las 4–12 semanas.\nAcudir a Urgencias si hay dolor de pecho, falta de aire o debilidad súbita de un lado del cuerpo." };
        }
        // lumbalgia
        if (c.redflags > 0) {''', 1)

# ---- JS: bloque de la calculadora de lípidos (antes de RECETAS) ----
BLOQUE = r'''      /* =======================================================
         v1.6.1 · CRÓNICOS · DISLIPIDEMIA
         Contenido aprobado por escrito por el médico (4 dic 2026): ACC/AHA 2018 Colesterol (Grundy et al.), ecuaciones de cohortes
         agrupadas ACC/AHA 2013 (Goff et al.), ESC/EAS 2019 Dislipidemias y NOM-037-SSA2-2012. Funciones puras; no se manda nada a la IA.
      ======================================================= */
      let lipState = null;
      // Coeficientes de las ecuaciones de cohortes agrupadas (PCE): Goff DC Jr et al., 2013 ACC/AHA Guideline on the Assessment of
      // Cardiovascular Risk, Circulation 2014;129(25 Suppl 2):S49-S73, tabla de coeficientes. Clave = sexo (F/M) + raza (b = blanca u otra, a = afroamericana).
      // la = ln edad, la2 = (ln edad)², lt = ln CT, lalt = ln edad × ln CT, lh = ln HDL, lalh = ln edad × ln HDL, ltr/laltr = ln TAS tratada (y × ln edad),
      // lun/lalun = ln TAS sin tratar (y × ln edad), sm = fumador, lasm = ln edad × fumador, dm = diabetes, mean = media, s0 = supervivencia basal a 10 años.
      const PCE_COEF = {
        Fb: { la: -29.799, la2: 4.884, lt: 13.540, lalt: -3.114, lh: -13.578, lalh: 3.149, ltr: 2.019, laltr: 0, lun: 1.957, lalun: 0, sm: 7.574, lasm: -1.665, dm: 0.661, mean: -29.18, s0: 0.9665 },
        Fa: { la: 17.114, la2: 0, lt: 0.940, lalt: 0, lh: -18.920, lalh: 4.475, ltr: 29.291, laltr: -6.432, lun: 27.820, lalun: -6.087, sm: 0.691, lasm: 0, dm: 0.874, mean: 86.61, s0: 0.9533 },
        Mb: { la: 12.344, la2: 0, lt: 11.853, lalt: -2.664, lh: -7.990, lalh: 1.769, ltr: 1.797, laltr: 0, lun: 1.764, lalun: 0, sm: 7.837, lasm: -1.795, dm: 0.658, mean: 61.18, s0: 0.9144 },
        Ma: { la: 2.469, la2: 0, lt: 0.302, lalt: 0, lh: -0.307, lalh: 0, ltr: 1.916, laltr: 0, lun: 1.809, lalun: 0, sm: 0.549, lasm: 0, dm: 0.645, mean: 19.54, s0: 0.8954 }
      };
      const PCE_AVISO = "La PCE se derivó en población de EUA; puede sobrestimar o subestimar el riesgo en población mexicana.";
      // Riesgo a 10 años en % (sin redondear); null fuera de 40–79 años o con datos faltantes
      function computePCE(sexo, raza, edad, ct, hdl, tas, trat, dm, fuma) {
        if (sexo !== "F" && sexo !== "M") return null;
        if (![edad, ct, hdl, tas].every((v) => Number.isFinite(v) && v > 0)) return null;
        if (edad < 40 || edad > 79) return null;
        const c = PCE_COEF[sexo + (raza === "afro" ? "a" : "b")];
        const la = Math.log(edad), lt = Math.log(ct), lh = Math.log(hdl), ls = Math.log(tas);
        const x = c.la * la + c.la2 * la * la + c.lt * lt + c.lalt * la * lt + c.lh * lh + c.lalh * la * lh +
          (trat ? c.ltr * ls + c.laltr * la * ls : c.lun * ls + c.lalun * la * ls) + (fuma ? c.sm + c.lasm * la : 0) + (dm ? c.dm : 0);
        return 100 * (1 - Math.pow(c.s0, Math.exp(x - c.mean)));
      }
      function pceCategoria(p) {
        const r = Math.round(p * 10) / 10;
        return r < 5 ? "bajo" : r < 7.5 ? "limítrofe" : r < 20 ? "intermedio" : "alto";
      }
      // Indicación de estatina (ACC/AHA 2018). o = { ecv, ldl, dm, edad, riesgo (%), mult }
      function lipIndicacion(o) {
        const edad = Number(o.edad), ldl = Number(o.ldl);
        const riesgo = o.riesgo === null || o.riesgo === undefined ? NaN : Number(o.riesgo);
        const rango = Number.isFinite(edad) && edad >= 40 && edad <= 75;
        const R = (nivel, txt) => ({ nivel, txt });
        if (o.ecv) return R("alta", "ECV aterosclerótica clínica: estatina de alta intensidad.");
        if (Number.isFinite(ldl) && ldl >= 190) return R("alta", "LDL ≥ 190 mg/dL: estatina de alta intensidad sin calcular el riesgo.");
        if (!Number.isFinite(edad)) return R("falta", "Captura la edad para valorar la indicación.");
        if (o.dm) {
          if (!rango) return R("individualizar", "Diabetes fuera de 40–75 años: individualizar (POR PRECISAR).");
          if (o.mult || (Number.isFinite(riesgo) && riesgo >= 20)) return R("alta", "Diabetes de 40–75 años con múltiples factores de riesgo o riesgo ≥ 20 %: estatina de alta intensidad.");
          return R("moderada", "Diabetes de 40–75 años: al menos intensidad moderada (alta si hay múltiples factores de riesgo o riesgo ≥ 20 %).");
        }
        if (!rango) return R("individualizar", "Prevención primaria fuera de 40–75 años: individualizar (POR PRECISAR).");
        if (Number.isFinite(ldl) && ldl < 70) return R("individualizar", "LDL &lt; 70 mg/dL: fuera del rango 70–189 de la recomendación; individualizar (POR PRECISAR).");
        if (!Number.isFinite(riesgo)) return R("falta", "Captura sexo, CT, HDL y TAS para calcular el riesgo a 10 años, o marca ECV o diabetes.");
        const nota = Number.isFinite(ldl) ? "" : " (confirma que el LDL esté entre 70 y 189 mg/dL)";
        if (riesgo >= 20) return R("alta", "Prevención primaria con riesgo ≥ 20 %: estatina de alta intensidad" + nota + ".");
        if (riesgo >= 7.5) return R("moderada", "Prevención primaria con riesgo 7.5–19.9 %: estatina de intensidad moderada; los potenciadores de riesgo favorecen iniciar" + nota + ".");
        if (riesgo >= 5) return R("considerar", "Riesgo limítrofe 5–7.4 %: considerar intensidad moderada si hay potenciadores de riesgo (decisión compartida)" + nota + ".");
        return R("estilo", "Riesgo &lt; 5 %: estilo de vida.");
      }
      const LIP_DOSIS = {
        alta: "Alta intensidad: atorvastatina 40–80 mg o rosuvastatina 20–40 mg c/24 h.",
        moderada: "Intensidad moderada: atorvastatina 10–20 mg o rosuvastatina 5–10 mg c/24 h."
      };
      // Metas de LDL (ESC/EAS 2019) por categoría de riesgo que elige el médico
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
        return "Lípidos (ACC/AHA 2018; ESC/EAS 2019): " + (datos || "sin datos") + ".";
      }

      function calcLip() {
        const g = (id) => parseFloat($(id).value);
        const sexo = $("lip-sexo").value, raza = $("lip-raza").value, edad = g("lip-edad"), tas = g("lip-tas"), ct = g("lip-ct"), hdl = g("lip-hdl"), ldl = g("lip-ldl"), tfg = g("lip-tfg");
        const trat = $("lip-trat").checked, dm = $("lip-dm").checked, fuma = $("lip-fuma").checked, ecv = $("lip-ecv").checked, mult = $("lip-mult").checked, esc = $("lip-esc").value;
        const any = [edad, tas, ct, hdl, ldl, tfg].some(Number.isFinite) || !!sexo || !!esc || document.querySelectorAll(".lip-in:checked").length > 0;
        if (!any) {
          $("lip-res").innerHTML = ""; $("lip-badge").textContent = "--"; $("lip-badge").className = "badge"; $("tile-lipidos-val").textContent = "--"; $("tile-lipidos-val").className = "tile-val";
          lipState = null; delete calcSummaries.lipidos; return;
        }
        const parts = [];
        const add = (cls, tit, body) => parts.push({ cls, tit, body });

        const pce = computePCE(sexo, raza, edad, ct, hdl, tas, trat, dm, fuma);
        const riesgo = pce === null ? null : Math.round(pce * 10) / 10;
        if (Number.isFinite(edad) && (edad < 40 || edad > 79)) add("warn", "Riesgo ASCVD a 10 años", "PCE válida 40–79 años.");
        else if (riesgo === null) { if (!ecv) add("warn", "Riesgo ASCVD a 10 años", "Captura sexo, edad, CT, HDL y TAS para calcular el riesgo (PCE 2013)."); }
        else {
          const cat = pceCategoria(riesgo);
          add(cat === "alto" ? "danger" : cat === "bajo" ? "ok" : "warn", "Riesgo ASCVD a 10 años",
            "<strong>" + riesgo.toFixed(1) + " %</strong> (" + cat + ": &lt; 5 % bajo, 5–7.4 % limítrofe, 7.5–19.9 % intermedio, ≥ 20 % alto). Ecuaciones de cohortes agrupadas ACC/AHA 2013, " + (raza === "afro" ? "afroamericana" : "blanca u otra") + ". " + PCE_AVISO);
        }

        const ind = lipIndicacion({ ecv, ldl, dm, edad, riesgo, mult });
        let ibody = ind.txt;
        if (ind.nivel === "alta" || ind.nivel === "moderada" || ind.nivel === "considerar") {
          ibody += " " + LIP_DOSIS[ind.nivel === "alta" ? "alta" : "moderada"];
          if (Number.isFinite(tfg) && tfg < 30) ibody += " Rosuvastatina con TFG &lt; 30: iniciar 5 mg, máximo 10 mg/día (ficha técnica; POR PRECISAR cotejo)." + (ind.nivel === "alta" ? " Con intensidad alta, sugiere atorvastatina, que no requiere ajuste renal." : "");
          ibody += " Ezetimiba 10 mg c/24 h si no se alcanza la meta con la estatina a la dosis máxima tolerada. Contraindicaciones: embarazo/lactancia y hepatopatía activa. Vigilancia: perfil lipídico a las 4–12 semanas del inicio o del ajuste (ACC/AHA 2018); CK solo si hay síntomas musculares.";
        }
        add(ind.nivel === "estilo" ? "ok" : "warn", "Indicación de estatina (ACC/AHA 2018)", ibody);

        const me = lipMetaEsc(esc, ldl);
        let meta = null;
        if (me) {
          meta = me.meta;
          const rtxt = me.ldl === null ? "Captura el LDL actual para comparar." : me.enMeta ? "LDL actual " + me.ldl + " mg/dL: en meta." :
            "LDL actual " + me.ldl + " mg/dL: falta bajar " + me.redPct + " % para llegar a &lt; " + me.meta + " mg/dL.";
          add(me.enMeta === false ? "warn" : "ok", "Meta de LDL (ESC/EAS 2019, " + me.lbl + ")", "&lt; " + me.meta + " mg/dL" + (me.redMinPct ? " y reducción ≥ " + me.redMinPct + " % del basal" : "") + ". " + rtxt);
        } else add("ok", "Meta de LDL (ESC/EAS 2019)", "Elige la categoría de riesgo ESC para ver la meta.");

        $("lip-res").innerHTML = parts.map((p) => '<div class="alert ' + p.cls + '"><strong>' + p.tit + ":</strong> " + p.body + "</div>").join("");
        const worst = parts.some((p) => p.cls === "danger") ? "danger" : parts.some((p) => p.cls === "warn") ? "warn" : "ok";
        $("lip-badge").textContent = riesgo !== null ? riesgo.toFixed(1) + " %" : "Lípidos"; $("lip-badge").className = "badge " + worst;
        $("tile-lipidos-val").textContent = riesgo !== null ? riesgo.toFixed(1) + " %" : Number.isFinite(ldl) ? "LDL " + ldl : "Lípidos";
        $("tile-lipidos-val").className = "tile-val" + (worst === "danger" ? " lvl-danger" : worst === "warn" ? " lvl-warn" : "");
        lipState = { nivel: ind.nivel, riesgo, ldl, tfg, edad };
        calcSummaries.lipidos = lipResumen({ edad, ct, hdl, ldl, tas, riesgo, meta }).replace(/&lt;/g, "<");
      }
      document.querySelectorAll("#calc-lipidos input, #calc-lipidos select").forEach((e) => { e.addEventListener("input", calcLip); e.addEventListener("change", calcLip); });
      $("btn-lip-note").addEventListener("click", () => {
        if (!calcSummaries.lipidos) { showToast("Captura datos en la calculadora de lípidos."); return; }
        appendToNota(calcSummaries.lipidos);
      });
      $("btn-lip-rx").addEventListener("click", () => {
        const edad = parseFloat($("lip-edad").value), tfg = parseFloat($("lip-tfg").value);
        if (Number.isFinite(edad)) $("rx-edad").value = Math.round(edad);
        if (Number.isFinite(tfg)) $("rx-tfg").value = Math.round(tfg);
        const niv = lipState && (lipState.nivel === "alta" || lipState.nivel === "moderada") ? lipState.nivel : "";
        $("rx-lip-int").value = niv; $("rx-lip-est").value = "atorvastatina"; $("rx-lip-eze").checked = false;
        selectProtocol("lipidos"); switchTab("tab-rx");
        showToast(niv ? "Estatina de intensidad " + niv + " (atorvastatina por defecto). Marca la ezetimiba solo si la indicas." : "El cálculo no indica intensidad alta o moderada: revisa antes de recetar.");
      });

      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS
'''
H = rep(H, '''      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS
''', BLOQUE, 1)

# ---- bootstrap y buscador ----
H = rep(H, 'calcHta(); calcDm2();', 'calcHta(); calcDm2(); calcLip();', 1)
H = rep(H, '''{ switchTab("tab-calc"); switchCalcPanel("dm2"); } },
''', '''{ switchTab("tab-calc"); switchCalcPanel("dm2"); } },
        { lbl: "Lípidos · riesgo ASCVD (PCE) y metas de LDL (ESC/EAS)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("lipidos"); } },
        { lbl: "Estatinas · indicación e intensidad (ACC/AHA 2018)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("lipidos"); } },
''', 1)

# ---- pruebas: ajustar la de DM2 y agregar 6 ----
H = rep(H, 'e.length === 1 && e[0] === "dm2" && !!$("calc-dm2")', 'e.length === 2 && e[0] === "dm2" && e[1] === "lipidos" && !!$("calc-dm2")', 1)
H = rep(H, '''p.envases === 2 && p.totUI === 360 && i.uKgMin === 7 && i.uKgMax === 15 && w.length === 1 && w[0].startsWith("⚠️");
          }]
        ];''', r'''p.envases === 2 && p.totUI === 360 && i.uKgMin === 7 && i.uKgMax === 15 && w.length === 1 && w[0].startsWith("⚠️");
          }],
          ["v1.6.1 Lípidos: PCE 2013 (mujer blanca 55 a = 2.1 %, hombre = 5.3 %, afroamericana 3.0 / 6.1; ±0.1), fuera de 40–79 años da null y categorías 5 / 7.5 / 20 %", () => {
            const pc = (s, r, e, f) => computePCE(s, r, e === undefined ? 55 : e, 213, 50, 120, false, false, !!f);
            return Math.abs(pc("F", "otra") - 2.1) <= 0.1 && Math.abs(pc("M", "otra") - 5.3) <= 0.1 && Math.abs(pc("F", "afro") - 3.0) <= 0.1 && Math.abs(pc("M", "afro") - 6.1) <= 0.1 &&
              pc("F", "otra", 39) === null && pc("F", "otra", 80) === null && pc("", "otra") === null && computePCE("F", "otra", 55, NaN, 50, 120, false, false, false) === null &&
              pc("M", "otra", 55, true) > pc("M", "otra") && computePCE("M", "otra", 55, 213, 50, 120, true, false, false) > pc("M", "otra") &&
              pceCategoria(4.9) === "bajo" && pceCategoria(5) === "limítrofe" && pceCategoria(7.4) === "limítrofe" && pceCategoria(7.5) === "intermedio" && pceCategoria(19.9) === "intermedio" && pceCategoria(20) === "alto" &&
              /población mexicana/.test(PCE_AVISO);
          }],
          ["v1.6.1 Lípidos: indicación de estatina (ECV y LDL 190 = alta; DM a los 50 años ≥ moderada; riesgo 25 % alta, 10 % moderada, 6 % considerar, 3 % estilo de vida)", () => {
            const n = (o) => lipIndicacion(o).nivel;
            return n({ ecv: true, ldl: 100, edad: 60 }) === "alta" && n({ ldl: 190, edad: 50 }) === "alta" && n({ dm: true, edad: 50, ldl: 120, riesgo: 6 }) === "moderada" &&
              n({ dm: true, edad: 50, ldl: 120, riesgo: 6, mult: true }) === "alta" && n({ dm: true, edad: 50, ldl: 120, riesgo: 20 }) === "alta" &&
              n({ edad: 55, ldl: 130, riesgo: 25 }) === "alta" && n({ edad: 55, ldl: 130, riesgo: 10 }) === "moderada" && n({ edad: 55, ldl: 130, riesgo: 6 }) === "considerar" &&
              n({ edad: 55, ldl: 130, riesgo: 3 }) === "estilo" && n({ edad: 55, ldl: 60, riesgo: 10 }) === "individualizar" && n({ edad: 35, ldl: 130, riesgo: 10 }) === "individualizar" &&
              n({ edad: 55, ldl: 130 }) === "falta";
          }],
          ["v1.6.1 Lípidos: metas de LDL ESC/EAS 2019 (55 / 70 / 100 / 116) con % de reducción y texto de la nota solo con números", () => {
            const a = lipMetaEsc("muy_alto", 110), b = lipMetaEsc("alto", 140), c = lipMetaEsc("moderado", 130), d = lipMetaEsc("bajo", 100), e = lipMetaEsc("muy_alto", 50);
            const t = lipResumen({ edad: 55, ct: 213, hdl: 50, ldl: 130, tas: 120, riesgo: 5.3, meta: 70 });
            return a.meta === 55 && a.redPct === 50 && a.redMinPct === 50 && a.enMeta === false && b.meta === 70 && b.redPct === 50 && c.meta === 100 && c.redPct === 23.1 &&
              d.meta === 116 && d.enMeta === true && d.redPct === 0 && e.enMeta === true && lipMetaEsc("", 100) === null && lipMetaEsc("alto", NaN).redPct === null &&
              /edad 55 a, CT 213, HDL 50, LDL 130, TAS 120, riesgo ASCVD a 10 años 5.3 %, meta de LDL &lt; 70/.test(t) && !/paciente|nombre|CURP|NSS|expediente/i.test(t);
          }],
          ["v1.6.1 Lípidos: rosuvastatina 20 mg con TFG 25 da ⛔ por tfgTope y 10 mg no; atorvastatina 80 mg sin ⛔ y 120 mg con ⛔; ezetimiba máximo 10 mg", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r20 = w("rosuvastatina", 1, 25, 20), r10 = w("rosuvastatina", 1, 25, 10), a80 = w("atorvastatina", 2, 90, 40), a120 = w("atorvastatina", 3, 90, 40);
            return MG_DRUGS.rosuvastatina.tfgTope.tfg === 30 && MG_DRUGS.rosuvastatina.tfgTope.max === 10 && MG_DRUGS.atorvastatina.max === 80 && MG_DRUGS.rosuvastatina.max === 40 && MG_DRUGS.ezetimiba.max === 10 &&
              r20.some((x) => x.startsWith("⛔") && /TFG < 30: máximo 10 mg\/día/.test(x)) && !r10.some((x) => x.startsWith("⛔")) && w("rosuvastatina", 1, 90, 20).length === 0 &&
              a80.length === 0 && a120.some((x) => x.startsWith("⛔") && /excede el máximo/.test(x)) && w("ezetimiba", 2, 90, 10).some((x) => x.startsWith("⛔")) && w("ezetimiba", 1, 90, 10).length === 0 &&
              validateReceta([{ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "" }], { tfg: 90, embarazo: true }).some((x) => /EMBARAZO/.test(x)) &&
              formatRxItem({ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 40 }).line.indexOf("(40 mg)") > 0 && /tabletas de 40 mg/.test(formatRxItem({ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 40 }).title);
          }],
          ["v1.6.1 Lípidos: protocolo de Recetas «lipidos» (riesgo alto = atorvastatina 40 mg c/24 h por 30 días; rosuvastatina; ezetimiba solo si se marca; TFG < 30) y borrador al Recetario con catId válido", () => {
            const base = { edad: 55, peso: 80, tfg: 90, redflags: 0 };
            const a = buildProtocolData("lipidos", Object.assign({}, base, { lipInt: "alta", lipEst: "atorvastatina", lipEze: false }));
            const b = buildProtocolData("lipidos", Object.assign({}, base, { lipInt: "moderada", lipEst: "rosuvastatina", lipEze: true }));
            const r = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "alta", lipEst: "rosuvastatina" }));
            const m = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "moderada", lipEst: "rosuvastatina" }));
            const d = buildProtocolData("lipidos", Object.assign({}, base, { lipRiesgo: 25 })), z = buildProtocolData("lipidos", base);
            const bor = raBuildBorrador({ ficha: null, items: b.items, ctx: { tfg: 90, edad: 55, peso: 80, alergiaBL: false, embarazo: false, hepato: false }, proto: "lipidos", blocked: false });
            return a.items.length === 1 && a.items[0].key === "atorvastatina" && a.items[0].mgTab === 40 && a.items[0].freq === 24 && a.items[0].dias === 30 && /40 mg c\/24 h/.test(a.guide) && validateReceta(a.items, { tfg: 90 }).length === 0 &&
              b.items.length === 2 && b.items[0].key === "rosuvastatina" && b.items[0].mgTab === 10 && b.items[1].key === "ezetimiba" && a.items.every((x) => x.key !== "ezetimiba") &&
              r.items.length === 1 && r.items[0].key === "atorvastatina" && m.items[0].key === "rosuvastatina" && m.items[0].mgTab === 5 && /POR PRECISAR cotejo/.test(m.guide) &&
              d.items.length === 1 && d.items[0].key === "atorvastatina" && d.items[0].mgTab === 40 && z.items.length === 0 && /embarazo\/lactancia y hepatopatía activa/.test(a.guide) && /4–12 semanas/.test(a.guide) &&
              !!bor && bor.items[0].catId === "rosuvastatina" && bor.items[1].catId === "ezetimiba" && bor.items[0].mgToma === 10 && bor.items[0].pres === "tabletas de 10 mg" && bor.items[0].cant === 30;
          }],
          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos, tile de Recetas y accesos «Lípidos» y «Estatinas» en el buscador", () => {
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return e.indexOf("lipidos") >= 0 && !!$("calc-lipidos") && !!document.querySelector('#rx-proto-grid .tile[data-proto="lipidos"]') && !!$("rx-extra-lipidos") &&
              JUMP_ITEMS.some((x) => /Lípidos/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Estatinas/.test(x.lbl));
          }]
        ];''', 1)

# ---- documentación del plan (el contador del Hub, CLAUDE.md y README los hace bump_docs.py) ----
PLAN = rep(PLAN, 'v1.6 (74 pruebas, DM2 en «Crónicos»,', 'v1.6.1 (80 pruebas, DM2 y Lípidos en «Crónicos»,', 1)
PLAN = rep(PLAN, '''      - Siguiente, v1.6.1: dislipidemia (riesgo cardiovascular; la escala la elige el médico).
      - Siguiente, v1.6.2: seguimiento de HTA.''', '''      - ~~Dislipidemia: riesgo ASCVD (PCE 2013), indicación de estatina (ACC/AHA 2018), metas de LDL (ESC/EAS 2019) y receta de estatina.~~ hecha (4 dic 2026, MG v1.6.1, 80 pruebas).
      - **Siguiente, v1.6.2: seguimiento de HTA.**''', 1)

save(r"\apps\mg\index.html", H); save(r"\apps\mg\sw.js", S); save(r"\index.html", HUB); save(r"\docs\Resident-Assist-plan.md", PLAN)
print("ok MG v1.6.1")
