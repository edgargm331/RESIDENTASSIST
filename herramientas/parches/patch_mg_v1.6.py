# MG Assist v1.6 «Crónicos · Diabetes tipo 2» (contenido clínico aprobado por escrito por el médico, 4 dic 2026).
# Sección «Crónicos» en Inicio con calculadora DM2 (metas ADA 2026, metformina por TFG, segundo fármaco en texto,
# insulina basal: inicio, titulación y sobrebasalización), protocolo "dm2" en Recetas, insulina glargina/NPH en MG_DRUGS
# (campo d.ui), regla genérica d.tfgTope en validateReceta, buscador y 8 pruebas nuevas. 65 -> 73 pruebas.
import io
R = r"C:\Users\52445\residentassist"
base = R + r"\apps\mg"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
HC = "\r\n" in H; SC = "\r\n" in S
H = H.replace("\r\n", "\n"); S = S.replace("\r\n", "\n")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)

# ---- versión y contador ----
H = rep(H, 'MG Assist v1.5.10 · Tema "Base44"', 'MG Assist v1.6 · Tema "Base44"', 1)
H = rep(H, 'MG · v1.5.10', 'MG · v1.6', 1)
H = rep(H, '<strong>MG Assist v1.5.10</strong>', '<strong>MG Assist v1.6</strong>', 1)
H = rep(H, 'Ajustes · MG Assist v1.5.10', 'Ajustes · MG Assist v1.6', 1)
H = rep(H, 'version: "1.5.10", prefix: "ra_v1_"', 'version: "1.6", prefix: "ra_v1_"', 1)
H = rep(H, 'Autodiagnóstico determinístico (65 pruebas)', 'Autodiagnóstico determinístico (73 pruebas)', 1)
H = rep(H, 'Ejecutar pruebas (65)', 'Ejecutar pruebas (73)', 1)
H = rep(H, '// 65 Pruebas Determinísticas Reales', '// 73 Pruebas Determinísticas Reales', 1)
H = rep(H, '& 65 PRUEBAS', '& 73 PRUEBAS', 1)
S = rep(S, 'Service Worker Offline-First para MG Assist v1.5.10', 'Service Worker Offline-First para MG Assist v1.6', 1)
S = rep(S, 'const CACHE_NAME = "mg-assist-v1.5.10";', 'const CACHE_NAME = "mg-assist-v1.6";', 1)

# ---- HTML: sección Crónicos (rejilla #cron-subnav) ----
H = rep(H, '''            <span class="tile-title">PA · PAM · RCV</span><span class="tile-sub">Estadio HTA y metas</span>
          </button>
        </div>
''', '''            <span class="tile-title">PA · PAM · RCV</span><span class="tile-sub">Estadio HTA y metas</span>
          </button>
        </div>

        <div class="section-hdr no-print" style="margin-top:20px">
          <h2>Crónicos (1)</h2>
        </div>
        <div class="tile-grid no-print" id="cron-subnav">
          <button type="button" class="tile" data-calc="dm2" data-mod="calc-dm2">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-droplets"/></svg></span><span class="tile-val" id="tile-dm2-val">--</span></div>
            <span class="tile-title">Diabetes tipo 2</span><span class="tile-sub">Metas · metformina · insulina basal</span>
          </button>
        </div>
''', 1)

# ---- HTML: panel #calc-dm2 (después del panel HTA) ----
H = rep(H, '''GPC IMSS-076-08 Hipertensión Arterial Sistémica.</div>
          </div>
        </div>
      </div>
    </section>
''', '''GPC IMSS-076-08 Hipertensión Arterial Sistémica.</div>
          </div>
        </div>

        <!-- 9. CRÓNICOS · DIABETES TIPO 2 (v1.6) -->
        <div id="calc-dm2" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-droplets"/></svg>Diabetes tipo 2</h3><span class="badge" id="dm2-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Edad (años)<input type="number" id="dm2-edad" inputmode="numeric" min="18" max="110" placeholder="58" /></label>
                <label class="field">Peso (kg)<input type="number" id="dm2-peso" inputmode="decimal" min="30" max="250" step="0.5" placeholder="80" /></label>
                <label class="field">TFG (mL/min/1.73 m²)<input type="number" id="dm2-tfg" inputmode="decimal" min="1" max="200" placeholder="70" /></label>
                <label class="field">HbA1c (%)<input type="number" id="dm2-a1c" inputmode="decimal" min="3" max="20" step="0.1" placeholder="8.5" /></label>
                <label class="field">Glucosa de ayuno (mg/dL)<input type="number" id="dm2-ayuno" inputmode="numeric" min="20" max="900" placeholder="160" /></label>
                <label class="field">Glucosa al azar (mg/dL)<input type="number" id="dm2-azar" inputmode="numeric" min="20" max="900" placeholder="opcional" /></label>
              </div>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-dm2-tfg" style="margin-top:10px"><svg class="ic"><use href="#i-refresh"/></svg>Usar TFG de Función Renal</button>
              <label class="field hidden" id="dm2-estrato-wrap" style="margin-top:10px">Estrato del adulto mayor (ADA 2026)<span class="select-wrap"><select id="dm2-estrato"><option value="">Elegir...</option><option value="sano">Sano</option><option value="complejo">Complejo / intermedio</option><option value="muy_complejo">Muy complejo / mala salud</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <div class="mini-label" style="margin-top:12px">Comorbilidad (elige segundo fármaco)</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="dm2-in" id="dm2-ecv" /> ECV aterosclerótica o riesgo alto</label>
                <label class="check-pill"><input type="checkbox" class="dm2-in" id="dm2-ic" /> Insuficiencia cardiaca</label>
                <label class="check-pill"><input type="checkbox" class="dm2-in" id="dm2-icobes" /> IC con FEp y obesidad sintomática</label>
                <label class="check-pill"><input type="checkbox" class="dm2-in" id="dm2-erc" /> ERC (albuminuria o TFG 20–60)</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="dm2-in" id="dm2-cata" /> Catabolismo (pérdida de peso o síntomas)</label>
              </div>
              <div class="mini-label" style="margin-top:12px">Insulina basal en uso (opcional)</div>
              <div class="grid-3">
                <label class="field">Dosis (U/día)<input type="number" id="dm2-basal" inputmode="numeric" min="1" max="400" placeholder="20" /></label>
                <label class="field">Glucosa al acostarse<input type="number" id="dm2-gac" inputmode="numeric" min="20" max="900" placeholder="190" /></label>
                <label class="field">Glucosa en la mañana<input type="number" id="dm2-gman" inputmode="numeric" min="20" max="900" placeholder="120" /></label>
              </div>
              <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" class="dm2-in" id="dm2-hipo" /> Hipoglucemia sin causa clara</label></div>
            </div>
            <div id="dm2-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-dm2-rx"><svg class="ic"><use href="#i-pill"/></svg>Llevar a Recetas</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-dm2-note"><svg class="ic"><use href="#i-clip"/></svg>Copiar a Nota</button>
            </div>
            <div class="ref-text">ADA Standards of Care in Diabetes 2026 (revisar al publicarse la 2027: POR PRECISAR); KDIGO 2022 Diabetes en ERC; GPC IMSS-718-18; NOM-015-SSA2-2010. Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
      </div>
    </section>
''', 1)

# ---- HTML: protocolo dm2 en Recetas ----
H = rep(H, '''<span class="tile-sub">Alta + Banderas Rojas</span></button>
''', '''<span class="tile-sub">Alta + Banderas Rojas</span></button>
          <button type="button" class="tile" data-proto="dm2"><span class="tile-title">DM2 · Crónico</span><span class="tile-sub">Metformina por TFG · basal opcional</span></button>
''', 1)
H = rep(H, '''          <div id="rx-extra-piel" class="hidden">
            <div class="checks"><label class="check-pill"><input type="checkbox" id="rx-piel-pur" /> Lesión purulenta / sospecha SARM</label></div>
          </div>
''', '''          <div id="rx-extra-piel" class="hidden">
            <div class="checks"><label class="check-pill"><input type="checkbox" id="rx-piel-pur" /> Lesión purulenta / sospecha SARM</label></div>
          </div>
          <div id="rx-extra-dm2" class="hidden">
            <div class="checks"><label class="check-pill"><input type="checkbox" id="rx-dm2-ins" /> Incluir insulina basal (la indico yo)</label></div>
            <div class="grid-2">
              <label class="field">Dosis basal (UI/día)<input type="number" id="rx-dm2-ui" inputmode="numeric" min="1" max="400" placeholder="10" /></label>
              <label class="field">Insulina<span class="select-wrap"><select id="rx-dm2-tipo"><option value="glargina">Glargina (pluma)</option><option value="nph">NPH (frasco)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
          </div>
''', 1)

# ---- JS: clic de la rejilla Crónicos ----
H = rep(H, 'document.querySelectorAll("#calc-subnav button, #urg-subnav button")', 'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #urg-subnav button")', 1)

# ---- JS: funciones puras, calculadora DM2 y botones ----
H = rep(H, '''        showToast("Datos renales aplicados a Recetas.");
      });
''', r'''        showToast("Datos renales aplicados a Recetas.");
      });

      /* =======================================================
         v1.6 · CRÓNICOS · DIABETES TIPO 2
         Contenido aprobado por escrito por el médico (4 dic 2026): ADA Standards of Care 2026, KDIGO 2022 Diabetes en ERC,
         GPC IMSS-718-18 y NOM-015-SSA2-2010. Funciones puras; no se manda nada a la IA.
      ======================================================= */
      const dm2State = { ui: 0 };
      // Metformina por TFG (CKD-EPI 2021), tableta de 850 mg
      function computeMetforminaTfg(tfg) {
        if (!Number.isFinite(tfg) || tfg <= 0) return { estado: "sin_tfg", maxTabs: null, maxMg: null, txt: "Captura la TFG para decidir la metformina." };
        if (tfg >= 45) return { estado: "habitual", maxTabs: 3, maxMg: 2550, txt: "TFG ≥ 45: dosis habitual." };
        if (tfg >= 30) return { estado: "reducida", maxTabs: 1, maxMg: 1000, txt: "TFG 30–44: no iniciar; si ya la toma, máximo 1,000 mg/día (KDIGO 2022). Con tabletas de 850 mg queda 1 tableta al día." };
        return { estado: "suspender", maxTabs: 0, maxMg: 0, txt: "TFG < 30: suspender la metformina." };
      }
      // Metas ADA 2026 (NOM-015-SSA2-2010 también fija metas: cotejo POR PRECISAR)
      function dm2Meta(edad, estrato) {
        if (Number.isFinite(edad) && edad >= 65) {
          const base = { ayuno: null, pp: null, pendiente: false, nota: "Glucosas de ayuno y posprandial: individualizar (POR PRECISAR)." };
          if (estrato === "sano") return Object.assign(base, { grupo: "adulto mayor sano", a1cTxt: "< 7.0–7.5 %", a1cMax: 7.5 });
          if (estrato === "complejo") return Object.assign(base, { grupo: "adulto mayor complejo / intermedio", a1cTxt: "< 8.0 %", a1cMax: 8.0 });
          if (estrato === "muy_complejo") return Object.assign(base, { grupo: "adulto mayor muy complejo / mala salud", a1cTxt: "sin meta de HbA1c (evitar hipoglucemia e hiperglucemia sintomática)", a1cMax: null });
          return Object.assign(base, { grupo: "adulto mayor", a1cTxt: "elige el estrato del adulto mayor", a1cMax: null, pendiente: true });
        }
        return { grupo: "adulto", a1cTxt: "< 7 %", a1cMax: 7, ayuno: "80–130 mg/dL", pp: "< 180 mg/dL (1–2 h después de comer)", pendiente: false, nota: "" };
      }
      // Segundo fármaco: independiente de la HbA1c (solo texto, sin dosis)
      function dm2SegundoFarmaco(f, tfg) {
        const out = [];
        const erc = !!f.erc || (Number.isFinite(tfg) && tfg >= 20 && tfg <= 60);
        if (f.ecv) out.push("ECV aterosclerótica o riesgo alto: arGLP-1 o iSGLT2 con beneficio demostrado (ADA 2026).");
        if (f.ic) out.push("Insuficiencia cardiaca (FEr y FEp): iSGLT2 (ADA 2026).");
        if (f.icFepObes) out.push("IC con FEp y obesidad sintomática: arGLP-1 o GIP/GLP-1 (ADA 2026).");
        if (erc) out.push("ERC (TFG 20–60 y/o albuminuria): iSGLT2 o arGLP-1 (ADA 2026); secuencia iSGLT2 y luego arGLP-1 según KDIGO 2022.");
        if (!out.length) out.push("Sin ECV, IC ni ERC marcadas: el segundo fármaco se individualiza (POR PRECISAR).");
        out.push("La GPC IMSS-718-18 tiene un orden más antiguo (permite sulfonilurea).");
        return out;
      }
      // Insulina basal: indicación, inicio, titulación y sobrebasalización
      function insulinaBasalIndicada(a1c, gluc, cata) {
        const razones = [];
        if (Number.isFinite(a1c) && a1c > 10) razones.push("HbA1c > 10 %");
        if (Number.isFinite(gluc) && gluc >= 300) razones.push("glucosa ≥ 300 mg/dL");
        if (cata) razones.push("síntomas catabólicos");
        return { indicada: razones.length > 0, razones };
      }
      function computeBasalInicio(peso) {
        const ok = Number.isFinite(peso) && peso > 0;
        return { fija: 10, uKgMin: ok ? Math.round(0.1 * peso) : null, uKgMax: ok ? Math.round(0.2 * peso) : null };
      }
      function titularBasal(dosis, ayuno, hipo) {
        if (!(dosis > 0)) return null;
        if (hipo) {
          const lo = Math.round(dosis * 0.8), hi = Math.round(dosis * 0.9);
          return { accion: "bajar", delta: null, nuevaMin: lo, nuevaMax: hi, txt: "Hipoglucemia sin causa clara: bajar 10–20 % la basal, de " + dosis + " a " + lo + "–" + hi + " U/día (POR PRECISAR)." };
        }
        if (!Number.isFinite(ayuno)) return null;
        if (ayuno > 130) return { accion: "subir", delta: 2, nuevaMin: dosis + 2, nuevaMax: dosis + 2, txt: "Ayuno " + ayuno + " mg/dL (> 130): subir +2 U (a " + (dosis + 2) + " U/día); repetir cada 3 días hasta ayuno 80–130 (POR PRECISAR: cotejo con figura ADA)." };
        if (ayuno >= 80) return { accion: "mantener", delta: 0, nuevaMin: dosis, nuevaMax: dosis, txt: "Ayuno " + ayuno + " mg/dL dentro de 80–130: mantener " + dosis + " U/día." };
        return { accion: "mantener", delta: 0, nuevaMin: dosis, nuevaMax: dosis, txt: "Ayuno " + ayuno + " mg/dL (< 80): no subir; buscar hipoglucemia y su causa (POR PRECISAR)." };
      }
      function sobrebasal(dosis, peso, gAcostarse, gManana) {
        const razones = [];
        const dif = Number.isFinite(gAcostarse) && Number.isFinite(gManana) ? gAcostarse - gManana : null;
        const ukg = dosis > 0 && peso > 0 ? dosis / peso : null;
        if (dif !== null && dif >= 50) razones.push("diferencia acostarse–mañana " + dif + " mg/dL (≥ 50, ADA 2026)");
        if (ukg !== null && ukg > 0.5) razones.push("dosis " + ukg.toFixed(2) + " U/kg/día (> 0.5)");
        return { alerta: razones.length > 0, razones, dif, ukg };
      }

      function calcDm2() {
        const g = (id) => parseFloat($(id).value);
        const edad = g("dm2-edad"), peso = g("dm2-peso"), tfg = g("dm2-tfg"), a1c = g("dm2-a1c"), ayuno = g("dm2-ayuno"), azar = g("dm2-azar"), basal = g("dm2-basal"), gac = g("dm2-gac"), gman = g("dm2-gman");
        const elder = Number.isFinite(edad) && edad >= 65;
        $("dm2-estrato-wrap").classList.toggle("hidden", !elder);
        const hipo = $("dm2-hipo").checked, cata = $("dm2-cata").checked;
        const any = [edad, peso, tfg, a1c, ayuno, azar, basal, gac, gman].some(Number.isFinite) || document.querySelectorAll(".dm2-in:checked").length > 0;
        if (!any) {
          $("dm2-res").innerHTML = ""; $("dm2-badge").textContent = "--"; $("dm2-badge").className = "badge"; $("tile-dm2-val").textContent = "--"; delete calcSummaries.dm2; return;
        }
        const parts = [];
        const add = (cls, tit, body, sum) => parts.push({ cls, tit, body, sum: sum === undefined ? tit + ": " + body.replace(/<[^>]+>/g, "") : sum });

        const m = dm2Meta(edad, $("dm2-estrato").value);
        const sobreMeta = Number.isFinite(a1c) && m.a1cMax !== null && a1c > m.a1cMax;
        add(m.pendiente || sobreMeta ? "warn" : "ok", "Meta (ADA 2026, " + m.grupo + ")",
          "HbA1c " + m.a1cTxt + (m.ayuno ? " · ayuno " + m.ayuno + " · posprandial " + m.pp : "") + (m.nota ? ". " + m.nota : "") + (sobreMeta ? " HbA1c actual " + a1c + " % por arriba de la meta." : "") + " La NOM-015-SSA2-2010 también fija metas (cotejo POR PRECISAR).");

        const mt = computeMetforminaTfg(tfg);
        let mbody = mt.txt;
        if (mt.estado === "habitual" || mt.estado === "sin_tfg") mbody += " Titulación con tableta de 850 mg: 850 mg con la cena 1–2 semanas, luego c/12 h, máximo 850 mg c/8 h (2,550 mg/día; tope de ficha técnica, cotejo con GPC POR PRECISAR).";
        if (mt.estado !== "suspender") mbody += " TFG cada 3–6 meses si es < 60 (KDIGO 2022). Suspender ante contraste yodado, sepsis, hipoxia o deshidratación. Evitar en insuficiencia hepática y alcoholismo. Vitamina B12 periódica en uso prolongado.";
        add(mt.estado === "habitual" ? "ok" : mt.estado === "suspender" ? "danger" : "warn", "Metformina por TFG", mbody);

        const seg = dm2SegundoFarmaco({ ecv: $("dm2-ecv").checked, ic: $("dm2-ic").checked, icFepObes: $("dm2-icobes").checked, erc: $("dm2-erc").checked }, tfg);
        add("ok", "Segundo fármaco (independiente de la HbA1c)", seg.join(" "));

        const gl = [ayuno, azar].filter(Number.isFinite);
        const ind = insulinaBasalIndicada(a1c, gl.length ? Math.max.apply(null, gl) : NaN, cata);
        const ini = computeBasalInicio(peso);
        if (ind.indicada) {
          add(cata ? "danger" : "warn", "Insulina basal indicada",
            "Por: " + ind.razones.join(", ") + ". Descartar CAD/EHH y DM1/LADA antes. " +
            (cata ? "Con pérdida de peso o síntomas: insulina sin demora." : "Sin catabolismo, un arGLP-1 puede ir antes que la insulina.") +
            " Inicio: 10 U/día o 0.1–0.2 U/kg/día" + (ini.uKgMin !== null ? " (con " + peso + " kg: " + ini.uKgMin + "–" + ini.uKgMax + " U/día)" : "") +
            "; NPH al acostarse o glargina a la misma hora todos los días.");
        } else if (Number.isFinite(a1c) || gl.length) {
          add("ok", "Insulina basal", "Sin criterio de inicio (HbA1c > 10 %, glucosa ≥ 300 mg/dL o síntomas catabólicos).");
        }
        if (basal > 0) {
          const t = titularBasal(basal, ayuno, hipo);
          if (t) add(t.accion === "bajar" ? "danger" : t.accion === "subir" ? "warn" : "ok", "Titulación de la basal", t.txt);
          else add("warn", "Titulación de la basal", "Captura la glucosa de ayuno para titular.");
        } else if (ind.indicada) {
          add("warn", "Titulación de la basal", "+2 U cada 3 días hasta ayuno 80–130 mg/dL (POR PRECISAR: cotejo con figura ADA). Con hipoglucemia sin causa clara, bajar 10–20 % (POR PRECISAR).");
        }
        const sb = sobrebasal(basal, peso, gac, gman);
        if (sb.alerta) add("danger", "Sobrebasalización (señal de alerta, POR PRECISAR)", sb.razones.join("; ") + ". Intensificar el tratamiento; no seguir subiendo la basal.");

        $("dm2-res").innerHTML = parts.map((p) => '<div class="alert ' + p.cls + '"><strong>' + p.tit + ":</strong> " + p.body + "</div>").join("");
        const worst = parts.some((p) => p.cls === "danger") ? "danger" : parts.some((p) => p.cls === "warn") ? "warn" : "ok";
        $("dm2-badge").textContent = Number.isFinite(a1c) ? "HbA1c " + a1c : "DM2"; $("dm2-badge").className = "badge " + worst;
        $("tile-dm2-val").textContent = Number.isFinite(a1c) ? "A1c " + a1c : "DM2";
        $("tile-dm2-val").className = "tile-val" + (worst === "danger" ? " lvl-danger" : worst === "warn" ? " lvl-warn" : "");
        const datos = [Number.isFinite(edad) ? "edad " + edad + " a" : "", Number.isFinite(peso) ? peso + " kg" : "", Number.isFinite(tfg) ? "TFG " + tfg : "", Number.isFinite(a1c) ? "HbA1c " + a1c + " %" : "", Number.isFinite(ayuno) ? "glucosa de ayuno " + ayuno + " mg/dL" : ""].filter(Boolean).join(", ");
        calcSummaries.dm2 = "Diabetes tipo 2 (ADA 2026; KDIGO 2022): " + (datos ? datos + ". " : "") + parts.map((p) => p.sum).join(" ");
      }
      document.querySelectorAll("#calc-dm2 input, #calc-dm2 select").forEach((e) => { e.addEventListener("input", calcDm2); e.addEventListener("change", calcDm2); });
      $("btn-dm2-tfg").addEventListener("click", () => {
        if (!renalState.valid || renalState.pediatric || !Number.isFinite(renalState.egfr)) { showToast("Captura primero la Función Renal de un adulto."); return; }
        $("dm2-tfg").value = Math.round(renalState.egfr);
        if (!$("dm2-edad").value) $("dm2-edad").value = Math.round(renalState.age);
        if (!$("dm2-peso").value && renalState.weight) $("dm2-peso").value = renalState.weight;
        calcDm2(); showToast("TFG (CKD-EPI 2021) traída de Función Renal.");
      });
      $("btn-dm2-note").addEventListener("click", () => {
        if (!calcSummaries.dm2) { showToast("Captura datos en la calculadora de diabetes."); return; }
        appendToNota(calcSummaries.dm2);
      });
      $("btn-dm2-rx").addEventListener("click", () => {
        const edad = parseFloat($("dm2-edad").value), peso = parseFloat($("dm2-peso").value), tfg = parseFloat($("dm2-tfg").value), basal = parseFloat($("dm2-basal").value);
        if (Number.isFinite(edad)) $("rx-edad").value = Math.round(edad);
        if (Number.isFinite(peso)) $("rx-peso").value = peso;
        if (Number.isFinite(tfg)) $("rx-tfg").value = Math.round(tfg);
        $("rx-dm2-ins").checked = false;
        $("rx-dm2-ui").value = basal > 0 ? Math.round(basal) : 10;
        selectProtocol("dm2"); switchTab("tab-rx");
        showToast("Metformina según TFG. Marca la insulina basal solo si la indicas.");
      });
''', 1)

# ---- MG_DRUGS: insulinas y tope por TFG de la metformina ----
H = rep(H, 'metformina: { gen: "Metformina", pres: "tabletas de 850 mg", mg: 850, uni: "tableta", via: "oral", max: 2550, minTfg: 30 },',
           '''metformina: { gen: "Metformina", pres: "tabletas de 850 mg", mg: 850, uni: "tableta", via: "oral", max: 2550, minTfg: 30, tfgTope: { tfg: 45, max: 1000 } },
        insulina_glargina: { gen: "Insulina glargina", pres: "solución inyectable 100 UI/mL (U-100), pluma de 3 mL = 300 UI", mg: null, uni: "pluma", via: "subcutánea", ui: true, uiTam: 300, envMed: "de 3 mL (300 UI)" },
        insulina_nph: { gen: "Insulina NPH", pres: "suspensión inyectable 100 UI/mL (U-100), frasco de 10 mL = 1,000 UI", mg: null, uni: "frasco", via: "subcutánea", ui: true, uiTam: 1000, envMed: "de 10 mL (1,000 UI)" },''', 1)

# ---- formatRxItem: rama de insulina (solo si d.ui) ----
H = rep(H, '''        const tot = Math.ceil(cant * tpd * dias);
        const uni = cant === 1 ? d.uni : d.uni + "s";''', '''        const tot = Math.ceil(cant * tpd * dias);
        if (d.ui) {
          const totUI = Math.ceil(cant * tpd * dias), env = Math.max(1, Math.ceil(totUI / d.uiTam));
          const lineUI = "Aplicar " + cant + " UI por vía " + d.via + " cada " + item.freq + " horas" + (Number(item.freq) === 24 ? " (una vez al día)" : "") + " durante " + dias + (dias === 1 ? " día" : " días") + (item.nota ? ", " + item.nota : "") + ". Insulina U-100; desechar a los 28 días de abierta.";
          const totalUI = "Surtir: " + env + " " + (env === 1 ? d.uni : d.uni + "s") + " " + d.envMed + (env > 1 ? " c/u" : "") + " (" + totUI + " UI para " + dias + " días).";
          return { title: d.gen.toUpperCase() + " — " + d.pres, line: lineUI, total: totalUI, controlado: "", gen: d.gen, dailyMg: 0, envases: env, totUI };
        }
        const uni = cant === 1 ? d.uni : d.uni + "s";''', 1)

# ---- validateReceta: regla genérica d.tfgTope ----
H = rep(H, '''          if (d.minTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.minTfg) warns.push("⛔ RENAL: " + d.gen + " contraindicado con TFG < " + d.minTfg + " mL/min.");
''', '''          if (d.minTfg && Number.isFinite(ctx.tfg) && ctx.tfg < d.minTfg) warns.push("⛔ RENAL: " + d.gen + " contraindicado con TFG < " + d.minTfg + " mL/min.");
          if (d.tfgTope && Number.isFinite(ctx.tfg) && ctx.tfg < d.tfgTope.tfg && fx.dailyMg > d.tfgTope.max) warns.push("⛔ " + d.gen + " con TFG < " + d.tfgTope.tfg + ": máximo " + d.tfgTope.max.toLocaleString("en-US") + " mg/día");
''', 1)

# ---- Recetas: contexto, protocolo dm2, listeners ----
H = rep(H, '''          pielPur: $("rx-piel-pur").checked
        };''', '''          pielPur: $("rx-piel-pur").checked,
          dm2Ins: $("rx-dm2-ins").checked,
          dm2Ui: parseFloat($("rx-dm2-ui").value),
          dm2Tipo: $("rx-dm2-tipo").value
        };''', 1)
H = rep(H, '''        // lumbalgia
        if (c.redflags > 0) {''', '''        if (proto === "dm2") {
          const items = [];
          const mt = computeMetforminaTfg(c.tfg);
          let guide = "PROTOCOLO: DIABETES MELLITUS TIPO 2 (ADA 2026 · KDIGO 2022 · GPC IMSS-718-18)\\n";
          guide += "• Metformina por TFG: " + mt.txt + "\\n";
          if (mt.estado !== "suspender") {
            items.push(it("metformina", 1, 24, 30, mt.estado === "reducida" ? "con la cena; máximo 1 tableta al día por TFG 30–44" : "con la cena; tras 1–2 semanas, si tolera, c/12 h (máximo 850 mg c/8 h)"));
            guide += "• Titulación (tableta de 850 mg): 850 mg con la cena 1–2 semanas, luego c/12 h, máximo 850 mg c/8 h (2,550 mg/día). Con TFG 30–44 queda 1 tableta al día.\\n";
          }
          const ui = Number(c.dm2Ui);
          const conIns = !!c.dm2Ins && Number.isFinite(ui) && ui > 0;
          if (conIns) {
            const nph = c.dm2Tipo === "nph";
            items.push(it(nph ? "insulina_nph" : "insulina_glargina", ui, 24, 30, nph ? "al acostarse" : "a la misma hora todos los días"));
            guide += "• Insulina basal " + (nph ? "NPH al acostarse" : "glargina a la misma hora diario") + ": " + ui + " UI/día SC. Titular con la glucosa de ayuno (+2 U cada 3 días hasta 80–130 mg/dL; POR PRECISAR). Hipoglucemia sin causa clara: bajar 10–20 % (POR PRECISAR).\\n";
          } else guide += "• Insulina basal: no incluida (solo si está indicada y el médico la marca).\\n";
          if (!Number.isFinite(c.tfg)) guide += "• TFG no capturada: captúrala antes de entregar la receta.\\n";
          return { title: "DM2 · Metformina e insulina basal", diag: "Diabetes mellitus tipo 2", guide, items, indic: "Medir la glucosa capilar en ayuno y llevar la bitácora a cada cita.\\nTomar la metformina con alimentos. Suspenderla y avisar si hay vómito, diarrea intensa, deshidratación o estudio con contraste yodado." + (conIns ? "\\nSurtir jeringas de insulina U-100 (frasco) o agujas para pluma, y tiras reactivas para glucosa. Desechar la insulina a los 28 días de abierta." : "") + "\\nAcudir a Urgencias si: sed intensa con vómito, confusión, respiración rápida, o síntomas de hipoglucemia que no ceden (sudor frío, temblor)." };
        }
        // lumbalgia
        if (c.redflags > 0) {''', 1)
H = rep(H, '''        $("rx-extra-piel").classList.toggle("hidden", activeProto !== "piel");
''', '''        $("rx-extra-piel").classList.toggle("hidden", activeProto !== "piel");
        $("rx-extra-dm2").classList.toggle("hidden", activeProto !== "dm2");
''', 1)
H = rep(H, '''"rx-nac-comorb", "rx-piel-pur"].forEach((id) => {''', '''"rx-nac-comorb", "rx-piel-pur", "rx-dm2-ins", "rx-dm2-ui", "rx-dm2-tipo"].forEach((id) => {''', 1)
H = rep(H, '''        rxState.items.push({ key: k, cant: 1, freq: 8, dias: 5, nota: "" });''',
           '''        rxState.items.push(MG_DRUGS[k].ui ? { key: k, cant: 10, freq: 24, dias: 30, nota: "" } : { key: k, cant: 1, freq: 8, dias: 5, nota: "" });''', 1)

# ---- borrador al Recetario: insulina en frascos/plumas ----
H = rep(H, '''          const tot = Math.ceil(cant * tpd * Number(it.dias || 1));
          const uni = cant === 1 ? d.uni : d.uni + "s";''', '''          const tot = d.ui ? fx.envases : Math.ceil(cant * tpd * Number(it.dias || 1));
          const uni = cant === 1 ? d.uni : d.uni + "s";''', 1)
H = rep(H, '''            dosis: cant + " " + uni + (d.mg ? " (" + (d.mg * cant) + " mg)" : ""),''',
           '''            dosis: d.ui ? cant + " UI" : cant + " " + uni + (d.mg ? " (" + (d.mg * cant) + " mg)" : ""),''', 1)

# ---- buscador ----
H = rep(H, '''        { lbl: "Presión Arterial y PAM", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("hta"); } },
''', '''        { lbl: "Presión Arterial y PAM", tag: "Consulta", fn: () => { switchTab("tab-calc"); switchCalcPanel("hta"); } },
        { lbl: "DM2 · Diabetes tipo 2 (metas, metformina, insulina basal)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("dm2"); } },
''', 1)

# ---- estado inicial ----
H = rep(H, 'calcWells(); calcHta();', 'calcWells(); calcHta(); calcDm2();', 1)

# ---- pruebas nuevas (8) ----
H = rep(H, """
        ];
        let ok = 0; const fails = [];""", r""",
          ["v1.6 DM2: metformina por TFG 45 habitual, 44 reducida (1 tableta), 30 reducida y 29 suspender", () => {
            const a = computeMetforminaTfg(45), b = computeMetforminaTfg(44), c = computeMetforminaTfg(30), d = computeMetforminaTfg(29), e = computeMetforminaTfg(NaN);
            return a.estado === "habitual" && a.maxMg === 2550 && b.estado === "reducida" && b.maxTabs === 1 && b.maxMg === 1000 &&
              c.estado === "reducida" && d.estado === "suspender" && d.maxTabs === 0 && e.estado === "sin_tfg" && /no iniciar/.test(b.txt);
          }],
          ["v1.6 DM2: tope 2,550 mg/día y regla tfgTope (TFG 40: ⛔ solo si rebasa 1,000 mg/día)", () => {
            const w = (cant, freq, tfg) => validateReceta([{ key: "metformina", cant, freq, dias: 30, nota: "" }], { tfg });
            const has = (arr, re) => arr.some((x) => re.test(x));
            return MG_DRUGS.metformina.tfgTope.tfg === 45 && MG_DRUGS.metformina.tfgTope.max === 1000 &&
              has(w(2, 24, 40), /⛔ Metformina con TFG < 45: máximo 1,000 mg\/día/) && !has(w(1, 24, 40), /máximo 1,000/) &&
              !has(w(2, 24, 50), /máximo 1,000/) && w(1, 8, 90).length === 0 && has(w(1, 6, 90), /excede el máximo \(2550/) &&
              has(w(1, 24, 29), /RENAL/) && validateReceta([{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "" }], { tfg: 40 }).length === 0;
          }],
          ["v1.6 DM2: insulina basal de inicio con 80 kg = 10 U o 8–16 U (0.1–0.2 U/kg) y sin peso no calcula", () => {
            const a = computeBasalInicio(80), b = computeBasalInicio(NaN);
            return a.fija === 10 && a.uKgMin === 8 && a.uKgMax === 16 && b.uKgMin === null && b.fija === 10 &&
              insulinaBasalIndicada(10.5, NaN, false).indicada && insulinaBasalIndicada(8, 300, false).indicada && insulinaBasalIndicada(8, 250, true).indicada &&
              !insulinaBasalIndicada(10, 299, false).indicada;
          }],
          ["v1.6 DM2: titulación de la basal (ayuno 160 → +2 U; 100 → 0; hipoglucemia → −10–20 %)", () => {
            const a = titularBasal(20, 160, false), b = titularBasal(20, 100, false), c = titularBasal(20, 100, true), d = titularBasal(20, 70, false);
            return a.delta === 2 && a.nuevaMin === 22 && b.delta === 0 && c.accion === "bajar" && c.nuevaMin === 16 && c.nuevaMax === 18 && /10–20 %/.test(c.txt) &&
              d.delta === 0 && titularBasal(0, 160, false) === null && titularBasal(20, NaN, false) === null;
          }],
          ["v1.6 DM2: sobrebasalización por 0.6 U/kg/día o diferencia acostarse–mañana ≥ 50 mg/dL", () => {
            const a = sobrebasal(48, 80, NaN, NaN), b = sobrebasal(20, 80, 200, 140), c = sobrebasal(20, 80, 190, 141), d = sobrebasal(40, 80, 150, 140);
            return a.alerta && a.razones.length === 1 && b.alerta && b.dif === 60 && !c.alerta && !d.alerta && sobrebasal(0, 0, NaN, NaN).alerta === false;
          }],
          ["v1.6 DM2: receta de insulina glargina/NPH en UI con frascos o plumas para 30 días y borrador al Recetario válido", () => {
            const g = formatRxItem({ key: "insulina_glargina", cant: 10, freq: 24, dias: 30, nota: "" });
            const g2 = formatRxItem({ key: "insulina_glargina", cant: 40, freq: 24, dias: 30, nota: "" });
            const n = formatRxItem({ key: "insulina_nph", cant: 40, freq: 24, dias: 30, nota: "al acostarse" });
            const b = raBuildBorrador({ ficha: null, items: [{ key: "insulina_nph", cant: 20, freq: 24, dias: 30, nota: "" }, { key: "insulina_glargina", cant: 10, freq: 24, dias: 30, nota: "" }], ctx: { tfg: 90, edad: 50, peso: 80, alergiaBL: false, embarazo: false, hepato: false }, proto: "dm2", blocked: false });
            return /^Aplicar 10 UI por vía subcutánea cada 24 horas/.test(g.line) && /U-100/.test(g.line) && /28 días de abierta/.test(g.line) && /Surtir: 1 pluma de 3 mL \(300 UI\)/.test(g.total) &&
              g.dailyMg === 0 && g2.envases === 4 && n.envases === 2 && /2 frascos/.test(n.total) && n.controlado === "" && !MG_DRUGS.insulina_nph.controlado &&
              !!b && b.items[0].catId === "insulina_nph" && b.items[1].catId === "insulina_glargina" && b.items.every((i) => i.cant >= 1 && i.cant <= 999 && i.mgToma === 0 && /UI/.test(i.dosis)) &&
              b.items[0].cant === 1 && b.items[0].unidad === "frasco" && b.items[1].unidad === "pluma" && validateReceta(b.items.map((i) => ({ key: i.origenKey, cant: 10, freq: 24, dias: 30, nota: "" })), { tfg: 90 }).length === 0;
          }],
          ["v1.6 DM2: metas por estratos del adulto mayor y segundo fármaco según ECV, IC y ERC", () => {
            const a = dm2Meta(50, ""), s = dm2Meta(70, "sano"), c = dm2Meta(70, "complejo"), m = dm2Meta(80, "muy_complejo"), p = dm2Meta(70, "");
            const t = dm2SegundoFarmaco({ ecv: true, ic: false, icFepObes: false, erc: false }, 90).join(" ");
            const t2 = dm2SegundoFarmaco({ ecv: false, ic: true, icFepObes: true, erc: false }, 50).join(" ");
            return a.a1cTxt === "< 7 %" && a.ayuno === "80–130 mg/dL" && /< 180/.test(a.pp) && s.a1cTxt === "< 7.0–7.5 %" && c.a1cTxt === "< 8.0 %" && c.a1cMax === 8 &&
              m.a1cMax === null && /sin meta de HbA1c/.test(m.a1cTxt) && p.pendiente === true && /arGLP-1 o iSGLT2/.test(t) && /IMSS-718-18/.test(t) && !/KDIGO/.test(t) &&
              /iSGLT2 \(ADA/.test(t2) && /GIP\/GLP-1/.test(t2) && /KDIGO 2022/.test(t2);
          }],
          ["v1.6 DM2: protocolo de Recetas «dm2» con metformina según TFG e insulina basal solo si el médico la marca", () => {
            const base = { edad: 55, peso: 80, tfg: 70, redflags: 0 };
            const a = buildProtocolData("dm2", base), b = buildProtocolData("dm2", Object.assign({}, base, { dm2Ins: true, dm2Ui: 10, dm2Tipo: "glargina" }));
            const c = buildProtocolData("dm2", Object.assign({}, base, { tfg: 40 })), d = buildProtocolData("dm2", Object.assign({}, base, { tfg: 25, dm2Ins: true, dm2Ui: 12, dm2Tipo: "nph" }));
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return a.items.length === 1 && a.items[0].key === "metformina" && a.items[0].cant === 1 && b.items.length === 2 && b.items[1].key === "insulina_glargina" && b.items[1].cant === 10 &&
              c.items[0].key === "metformina" && /1 tableta al día/.test(c.guide) && d.items.length === 1 && d.items[0].key === "insulina_nph" && /suspender/.test(d.guide) &&
              e.length === 1 && e[0] === "dm2" && !!$("calc-dm2") && JUMP_ITEMS.some((x) => /DM2/.test(x.lbl));
          }]
        ];
        let ok = 0; const fails = [];""", 1)

if HC: H = H.replace("\n", "\r\n")
if SC: S = S.replace("\n", "\r\n")
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok mg v1.6")
