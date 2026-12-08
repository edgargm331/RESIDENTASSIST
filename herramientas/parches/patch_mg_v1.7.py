# Parche reproducible MG Assist v1.7: módulo Salud mental y adicciones (PHQ-9, GAD-7, C-SSRS + NOM-025, AUDIT-C, Fagerström + 5A).
# Decisión: docs/PROPUESTA-MG-v1.7-SALUD-MENTAL.md (tamizaje determinístico + intervención breve + referencia; fármacos siguen POR PRECISAR).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "apps", "mg", "index.html")


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:90]!r}"
    return src.replace(old, new)


with io.open(PATH, encoding="utf-8", newline="") as f:
    raw = f.read()

nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")

# 1. Subir versión visible y APP_META v1.6.15 -> v1.7
s = rep(s, 'MG Assist v1.6.15 · Tema "Base44"', 'MG Assist v1.7 · Tema "Base44"', 1)
s = rep(s, '<h1>MG Assist <span class="spec-pill">MG · v1.6.15</span></h1>', '<h1>MG Assist <span class="spec-pill">MG · v1.7</span></h1>', 1)
s = rep(s, '<strong>MG Assist v1.6.15</strong>', '<strong>MG Assist v1.7</strong>', 1)
s = rep(s, 'version: "1.6.15"', 'version: "1.7"', 1)

# 2. Agregar bloque #sm-subnav después de #cron-subnav
SM_SUBNAV = """          <button type="button" class="tile" data-calc="htaseg" data-mod="calc-htaseg">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-htaseg-val">--</span></div>
            <span class="tile-title">Hipertensión</span><span class="tile-sub">Tomas en casa · meta · siguiente paso</span>
          </button>
        </div>

        <div class="section-hdr no-print" style="margin-top:20px">
          <h2>Salud mental y adicciones (5)</h2>
        </div>
        <div class="tile-grid no-print" id="sm-subnav">
          <button type="button" class="tile" data-calc="phq9" data-mod="calc-phq9">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-heart"/></svg></span><span class="tile-val" id="tile-phq9-val">--</span></div>
            <span class="tile-title">PHQ-9</span><span class="tile-sub">Depresión · candado ítem 9</span>
          </button>
          <button type="button" class="tile" data-calc="gad7" data-mod="calc-gad7">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-gad7-val">--</span></div>
            <span class="tile-title">GAD-7</span><span class="tile-sub">Ansiedad generalizada</span>
          </button>
          <button type="button" class="tile" data-calc="cssrs" data-mod="calc-cssrs">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-shield"/></svg></span><span class="tile-val" id="tile-cssrs-val">--</span></div>
            <span class="tile-title">C-SSRS</span><span class="tile-sub">Riesgo suicida · NOM-025</span>
          </button>
          <button type="button" class="tile" data-calc="auditc" data-mod="calc-auditc">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-droplets"/></svg></span><span class="tile-val" id="tile-auditc-val">--</span></div>
            <span class="tile-title">AUDIT-C</span><span class="tile-sub">Consumo de alcohol</span>
          </button>
          <button type="button" class="tile" data-calc="ftnd" data-mod="calc-ftnd">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-alert"/></svg></span><span class="tile-val" id="tile-ftnd-val">--</span></div>
            <span class="tile-title">Fagerström + 5A</span><span class="tile-sub">Dependencia a nicotina</span>
          </button>
        </div>"""

s = rep(
    s,
    """          <button type="button" class="tile" data-calc="htaseg" data-mod="calc-htaseg">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-htaseg-val">--</span></div>
            <span class="tile-title">Hipertensión</span><span class="tile-sub">Tomas en casa · meta · siguiente paso</span>
          </button>
        </div>""",
    SM_SUBNAV,
    1,
)

# 3. Insertar los 5 paneles de Salud mental después de #calc-htaseg
def opts_0_3():
    return '<option value="">Sin responder</option><option value="0">0 · Ningún día</option><option value="1">1 · Varios días</option><option value="2">2 · Más de la mitad de los días</option><option value="3">3 · Casi todos los días</option>'

PHQ9_QUESTIONS = [
    ("phq9-q1", "1. Poco interés o placer en hacer cosas"),
    ("phq9-q2", "2. Se ha sentido decaído(a), deprimido(a) o sin esperanza"),
    ("phq9-q3", "3. Dificultad para dormir, mantenerse dormido o dormir demasiado"),
    ("phq9-q4", "4. Cansancio o poca energía"),
    ("phq9-q5", "5. Falta de apetito o comer en exceso"),
    ("phq9-q6", "6. Sentirse mal consigo mismo(a) o sentir que es un fracaso"),
    ("phq9-q7", "7. Dificultad para concentrarse (leer o ver televisión)"),
    ("phq9-q8", "8. Moverse/hablar tan lento o estar tan inquieto que otros lo notan"),
    ("phq9-q9", "9. Pensamientos de que estaría mejor muerto(a) o de lastimarse"),
]
GAD7_QUESTIONS = [
    ("gad7-q1", "1. Se ha sentido nervioso(a), ansioso(a) o con los nervios de punta"),
    ("gad7-q2", "2. No ha podido dejar de preocuparse o controlar la preocupación"),
    ("gad7-q3", "3. Se ha preocupado demasiado por diferentes cosas"),
    ("gad7-q4", "4. Dificultad para relajarse"),
    ("gad7-q5", "5. Tan inquieto(a) que le es difícil permanecer sentado(a)"),
    ("gad7-q6", "6. Se ha molestado o irritado fácilmente"),
    ("gad7-q7", "7. Ha sentido miedo, como si algo terrible fuera a suceder"),
]
CSSRS_QUESTIONS = [
    ("cssrs-q1", "1. Deseo de estar muerto(a) o de dormir y no despertar (ideación pasiva)"),
    ("cssrs-q2", "2. Pensamientos reales de quitarse la vida (ideación activa)"),
    ("cssrs-q3", "3. Ha pensado en el método o cómo hacerlo"),
    ("cssrs-q4", "4. Ha tenido alguna intención de llevarlo a cabo"),
    ("cssrs-q5", "5. Plan específico elaborado con intención de llevarlo a cabo"),
    ("cssrs-q6", "6. ¿Alguna vez ha hecho algo o se ha preparado para terminar con su vida? (conducta/intento)"),
]

def sel_rows(items):
    out = []
    for fid, lbl in items:
        out.append(f'<label class="field">{lbl}<span class="select-wrap"><select class="sm-in" id="{fid}">{opts_0_3()}</select><svg class="ic"><use href="#i-chevron"/></svg></span></label>')
    return "\n              ".join(out)

CSSRS_ROWS = "\n              ".join(
    f'<label class="field">{lbl}<span class="select-wrap"><select class="sm-in" id="{fid}"><option value="">No evaluado</option><option value="no">No</option><option value="si">Sí</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>'
    for fid, lbl in CSSRS_QUESTIONS
)

SM_PANELS = f"""            <div class="ref-text" id="htaseg-ref">AHA/ACC 2025 (Jones DW, Hypertension 2025;82:e212, Tablas 1, 7, 13 y 14); ESC 2024; GPC IMSS-076-21; NOM-030-SSA2-2009. Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>

        <!-- 12. SALUD MENTAL · PHQ-9 (v1.7) -->
        <div id="calc-phq9" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-heart"/></svg>PHQ-9 · Tamizaje de depresión</h3><span class="badge" id="phq9-badge">--</span></div>
            <div class="inset">
              <div class="mini-label">Últimas 2 semanas · frecuencia de síntomas (0–3)</div>
              {sel_rows(PHQ9_QUESTIONS)}
            </div>
            <div id="phq9-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-phq9-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-phq9-clear">Limpiar</button>
            </div>
            <div class="ref-text">Kroenke K, J Gen Intern Med 2001;16:606-613 · GPC CENETEC depresión en primer nivel (clave y año POR PRECISAR) · Farmacoterapia antidepresiva (ISRS, topes, ajuste y embarazo) diferida a versión posterior (POR PRECISAR). Línea de la Vida: 800 911 2000.</div>
          </div>
        </div>

        <!-- 13. SALUD MENTAL · GAD-7 (v1.7) -->
        <div id="calc-gad7" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>GAD-7 · Tamizaje de ansiedad</h3><span class="badge" id="gad7-badge">--</span></div>
            <div class="inset">
              <div class="mini-label">Últimas 2 semanas · frecuencia de síntomas (0–3)</div>
              {sel_rows(GAD7_QUESTIONS)}
            </div>
            <div id="gad7-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-gad7-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-gad7-clear">Limpiar</button>
            </div>
            <div class="ref-text">Spitzer RL, Arch Intern Med 2006;166:1092-1097 · GPC CENETEC trastorno de ansiedad generalizada (clave y año POR PRECISAR). Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>

        <!-- 14. SALUD MENTAL · C-SSRS + NOM-025 (v1.7) -->
        <div id="calc-cssrs" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-shield"/></svg>C-SSRS · Riesgo suicida (NOM-025)</h3><span class="badge" id="cssrs-badge">--</span></div>
            <div class="inset">
              <div class="mini-label">Evaluación estructurada (candado anti-minimización: cada ítem sin responder queda [No evaluado])</div>
              {CSSRS_ROWS}
              <label class="field">Si el ítem 6 es «Sí»: ¿ocurrió en los últimos 3 meses?<span class="select-wrap"><select class="sm-in" id="cssrs-reciente"><option value="">No aplica / No precisado</option><option value="si">Sí (≤ 3 meses)</option><option value="no">No (&gt; 3 meses)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div id="cssrs-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-cssrs-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-cssrs-clear">Limpiar</button>
            </div>
            <div class="ref-text">Posner K, Am J Psychiatry 2011;168:1266-1277 (C-SSRS Screener) · NOM-025-SSA2-2014. Recurso nacional gratuito 24 h: Línea de la Vida 800 911 2000.</div>
          </div>
        </div>

        <!-- 15. ADICCIONES · AUDIT-C (v1.7) -->
        <div id="calc-auditc" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-droplets"/></svg>AUDIT-C · Consumo de alcohol</h3><span class="badge" id="auditc-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Sexo<span class="select-wrap"><select class="sm-in" id="auditc-sexo"><option value="">Elegir...</option><option value="M">Masculino (≥ 4)</option><option value="F">Femenino (≥ 3)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
                <div style="display:flex;align-items:flex-end"><label class="check-pill danger-pill" style="width:100%"><input type="checkbox" class="sm-in" id="auditc-emb" /> Embarazo (abstinencia total)</label></div>
              </div>
              <label class="field" style="margin-top:10px">1. ¿Con qué frecuencia consume bebidas alcohólicas?<span class="select-wrap"><select class="sm-in" id="auditc-q1"><option value="">Sin responder</option><option value="0">0 · Nunca</option><option value="1">1 · 1 vez al mes o menos</option><option value="2">2 · 2 a 4 veces al mes</option><option value="3">3 · 2 a 3 veces por semana</option><option value="4">4 · 4 o más veces por semana</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">2. ¿Cuántas bebidas estándar toma en un día típico de consumo?<span class="select-wrap"><select class="sm-in" id="auditc-q2"><option value="">Sin responder</option><option value="0">0 · 1 o 2</option><option value="1">1 · 3 o 4</option><option value="2">2 · 5 o 6</option><option value="3">3 · 7 a 9</option><option value="4">4 · 10 o más</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">3. ¿Con qué frecuencia toma 6 o más bebidas en una sola ocasión?<span class="select-wrap"><select class="sm-in" id="auditc-q3"><option value="">Sin responder</option><option value="0">0 · Nunca</option><option value="1">1 · Menos de 1 vez al mes</option><option value="2">2 · Mensualmente</option><option value="3">3 · Semanalmente</option><option value="4">4 · A diario o casi a diario</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div id="auditc-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-auditc-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-auditc-clear">Limpiar</button>
            </div>
            <div class="ref-text">Bush K, Arch Intern Med 1998;158:1789-1795 · OMS AUDIT 2.ª ed. · GPC CENETEC consumo perjudicial de alcohol (clave y año POR PRECISAR; doble corte ≥ 5 según protocolo local POR PRECISAR).</div>
          </div>
        </div>

        <!-- 16. ADICCIONES · FAGERSTRÖM + 5A (v1.7) -->
        <div id="calc-ftnd" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-alert"/></svg>Fagerström (FTND) + Consejería 5A</h3><span class="badge" id="ftnd-badge">--</span></div>
            <div class="inset">
              <label class="field">1. ¿Cuánto tiempo pasa tras despertar hasta el primer cigarro?<span class="select-wrap"><select class="sm-in" id="ftnd-q1"><option value="">Sin responder</option><option value="3">3 · ≤ 5 minutos</option><option value="2">2 · 6 a 30 minutos</option><option value="1">1 · 31 a 60 minutos</option><option value="0">0 · &gt; 60 minutos</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">2. ¿Le resulta difícil no fumar en lugares prohibidos?<span class="select-wrap"><select class="sm-in" id="ftnd-q2"><option value="">Sin responder</option><option value="0">0 · No</option><option value="1">1 · Sí</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">3. ¿Qué cigarro le costaría más dejar?<span class="select-wrap"><select class="sm-in" id="ftnd-q3"><option value="">Sin responder</option><option value="1">1 · El primero de la mañana</option><option value="0">0 · Cualquier otro</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">4. ¿Cuántos cigarros fuma al día?<span class="select-wrap"><select class="sm-in" id="ftnd-q4"><option value="">Sin responder</option><option value="0">0 · ≤ 10</option><option value="1">1 · 11 a 20</option><option value="2">2 · 21 a 30</option><option value="3">3 · ≥ 31</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">5. ¿Fuma con más frecuencia en las primeras horas tras despertar?<span class="select-wrap"><select class="sm-in" id="ftnd-q5"><option value="">Sin responder</option><option value="0">0 · No</option><option value="1">1 · Sí</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
              <label class="field">6. ¿Fuma aunque esté tan enfermo(a) que pase el día en cama?<span class="select-wrap"><select class="sm-in" id="ftnd-q6"><option value="">Sin responder</option><option value="0">0 · No</option><option value="1">1 · Sí</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div id="ftnd-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-ftnd-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-ftnd-clear">Limpiar</button>
            </div>
            <div class="ref-text">Heatherton TF, Br J Addict 1991;86:1119-1127 · GPC CENETEC prevención, diagnóstico y tratamiento del consumo de tabaco (clave y año POR PRECISAR).</div>
          </div>
        </div>
      </div>"""

s = rep(
    s,
    """            <div class="ref-text" id="htaseg-ref">AHA/ACC 2025 (Jones DW, Hypertension 2025;82:e212, Tablas 1, 7, 13 y 14); ESC 2024; GPC IMSS-076-21; NOM-030-SSA2-2009. Sin IA: todo se calcula en el teléfono.</div>
          </div>
        </div>
      </div>""",
    SM_PANELS,
    1,
)

# 4. Incluir #sm-subnav en listeners de tiles de calculadoras
s = rep(
    s,
    'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    1,
)

# 5. Agregar motor puro + render + handlers de Salud mental justo después de #btn-hs-rx
SM_JS = r"""      /* =======================================================
         SALUD MENTAL Y ADICCIONES (v1.7: 5 INSTRUMENTOS OFFLINE)
      ======================================================= */
      function smIntOrNull(val) {
        if (val === "" || val === null || val === undefined) return null;
        const n = Number(val);
        return Number.isFinite(n) ? n : null;
      }

      function evalPhq9(answers) {
        if (!Array.isArray(answers) || answers.length !== 9) return { completo: false, respondidas: 0 };
        const clean = answers.map(smIntOrNull);
        const respondidas = clean.filter((x) => x !== null).length;
        const item9 = clean[8] !== null ? clean[8] : 0;
        const alertaSuicida = item9 > 0;
        if (respondidas < 9) {
          return { completo: false, respondidas, item9, alertaSuicida };
        }
        const total = clean.reduce((a, b) => a + b, 0);
        let severidad = "Mínimo";
        let nivel = "ok";
        if (total >= 20) { severidad = "Grave"; nivel = "danger"; }
        else if (total >= 15) { severidad = "Moderadamente grave"; nivel = "danger"; }
        else if (total >= 10) { severidad = "Moderado"; nivel = "warn"; }
        else if (total >= 5) { severidad = "Leve"; nivel = "ok"; }
        const tamizajePositivo = total >= 10;
        return { completo: true, respondidas: 9, total, severidad, nivel, tamizajePositivo, item9, alertaSuicida };
      }

      function evalGad7(answers) {
        if (!Array.isArray(answers) || answers.length !== 7) return { completo: false, respondidas: 0 };
        const clean = answers.map(smIntOrNull);
        const respondidas = clean.filter((x) => x !== null).length;
        if (respondidas < 7) return { completo: false, respondidas };
        const total = clean.reduce((a, b) => a + b, 0);
        let severidad = "Mínimo";
        let nivel = "ok";
        if (total >= 15) { severidad = "Grave"; nivel = "danger"; }
        else if (total >= 10) { severidad = "Moderado"; nivel = "warn"; }
        else if (total >= 5) { severidad = "Leve"; nivel = "ok"; }
        return { completo: true, respondidas: 7, total, severidad, nivel, tamizajePositivo: total >= 10 };
      }

      function evalCssrs(answers, reciente) {
        const LABELS = [
          "1. Deseo de estar muerto(a)",
          "2. Pensamientos de quitarse la vida",
          "3. Método pensado",
          "4. Intención activa",
          "5. Plan específico e intención",
          "6. Conducta o intento suicida"
        ];
        const norm = (Array.isArray(answers) ? answers : []).slice(0, 6).map((v) => v === "si" ? "si" : (v === "no" ? "no" : null));
        while (norm.length < 6) norm.push(null);
        const respondidas = norm.filter((v) => v !== null).length;
        const itemsTxt = norm.map((v, idx) => LABELS[idx] + ": " + (v === "si" ? "Sí" : v === "no" ? "No" : "[No evaluado]"));
        const recienteNorm = reciente === "si" ? "si" : (reciente === "no" ? "no" : null);
        const completo = respondidas === 6 && (norm[5] !== "si" || recienteNorm !== null);

        let riesgo = "Sin datos";
        let nivel = "warn";
        let conducta = "Evaluar los 6 ítems para estratificación completa.";

        if (norm[4] === "si" || norm[3] === "si" || (norm[5] === "si" && recienteNorm === "si")) {
          riesgo = "Alto (URGENCIA)";
          nivel = "danger";
          conducta = "⛔ CANDADO ROJO: no dejar solo al paciente, retiro inmediato de medios letales, referencia urgente a Urgencias / Psiquiatría y registro en nota NOM-004.";
        } else if (norm[2] === "si" || (norm[5] === "si" && recienteNorm === "no") || (norm[5] === "si" && recienteNorm === null)) {
          riesgo = norm[5] === "si" && recienteNorm === null ? "Moderado a alto (precisar temporalidad)" : "Moderado";
          nivel = "warn";
          conducta = "Valoración prioritaria en salud mental, involucrar red de apoyo (con consentimiento) y elaborar plan de seguridad por escrito.";
        } else if (norm[0] === "si" || norm[1] === "si") {
          riesgo = "Bajo";
          nivel = "warn";
          conducta = "Seguimiento estrecho, activar red de apoyo, plan de seguridad y valoración programada en salud mental.";
        } else if (completo) {
          riesgo = "Negativo en tamizaje";
          nivel = "ok";
          conducta = "Los 6 ítems fueron negativos en la entrevista actual; revalorar ante cambios clínicos o factores de riesgo.";
        } else if (respondidas > 0) {
          riesgo = "Evaluación incompleta";
          nivel = "warn";
          conducta = "Evaluación incompleta: NO descarta riesgo suicida. Completar reactivos marcados [No evaluado].";
        }
        return { respondidas, completo, riesgo, nivel, conducta, itemsTxt, reciente: recienteNorm };
      }

      function evalAuditC(qVals, sexo, embarazo) {
        const clean = (Array.isArray(qVals) ? qVals : []).slice(0, 3).map(smIntOrNull);
        const respondidas = clean.filter((x) => x !== null).length;
        if (respondidas < 3) return { completo: false, respondidas, embarazo: !!embarazo };
        const total = clean[0] + clean[1] + clean[2];
        const corte = sexo === "F" ? 3 : (sexo === "M" ? 4 : null);
        const positivo = corte !== null ? total >= corte : total >= 3;
        const alertaEmbarazo = !!embarazo && total > 0;
        let riesgo = positivo ? "Tamizaje positivo" : "Bajo riesgo";
        let nivel = positivo ? "warn" : "ok";
        if (alertaEmbarazo) {
          riesgo = "Abstinencia obligatoria en embarazo";
          nivel = "danger";
        }
        const conducta = alertaEmbarazo
          ? "⛔ EMBARAZO: cualquier consumo de alcohol requiere consejo inmediato de abstinencia total y seguimiento estrecho; considerar derivación a UNEME-CAPA."
          : (positivo
            ? "Intervención breve estructurada (consejería 5–15 min) y explorar criterios de dependencia / derivación a UNEME-CAPA o clínica de adicciones."
            : (corte === null ? "Seleccione sexo (M ≥ 4 / F ≥ 3) para aplicar el umbral específico; refiera intervención breve si hay factores de riesgo." : "Reforzar límites de bajo riesgo y seguimiento preventivo."));
        return { completo: true, respondidas: 3, total, sexo: sexo || "", corte, positivo, alertaEmbarazo, riesgo, nivel, conducta };
      }

      function evalFagerstrom(qVals) {
        const clean = (Array.isArray(qVals) ? qVals : []).slice(0, 6).map(smIntOrNull);
        const respondidas = clean.filter((x) => x !== null).length;
        if (respondidas < 6) return { completo: false, respondidas };
        const total = clean.reduce((a, b) => a + b, 0);
        let categoria = "Muy baja";
        let nivel = "ok";
        if (total >= 8) { categoria = "Muy alta"; nivel = "danger"; }
        else if (total >= 6) { categoria = "Alta"; nivel = "danger"; }
        else if (total === 5) { categoria = "Media"; nivel = "warn"; }
        else if (total >= 3) { categoria = "Baja"; nivel = "ok"; }
        return {
          completo: true,
          respondidas: 6,
          total,
          categoria,
          nivel,
          consejeria5A: "Consejería 5A: Averiguar consumo, Aconsejar cesación clara, Apreciar disposición al cambio, Ayudar con plan conductual y derivación a clínica de tabaquismo, Acordar seguimiento.",
          farmacoNota: "Farmacoterapia de cesación (TRN, bupropión, vareniclina, citisiniclina): dosis, ajuste y disponibilidad en Compendio Nacional quedan POR PRECISAR antes de prescribir."
        };
      }

      function calcPhq9() {
        const vals = [1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => $("phq9-q" + i).value);
        const r = evalPhq9(vals);
        const out = [];
        if (r.alertaSuicida) {
          out.push('<div class="alert danger"><strong>⛔ ALERTA ÍTEM 9 &gt; 0 (RIESGO SUICIDA):</strong> realizar tamizaje C-SSRS inmediato. Línea de la Vida 24 h: <strong>800 911 2000</strong>.<div style="margin-top:8px"><button type="button" class="btn btn-danger btn-sm" id="btn-phq9-cssrs">Abrir tamizaje C-SSRS ahora</button></div></div>');
        }
        if (!r.completo) {
          $("phq9-badge").textContent = r.respondidas + "/9";
          $("phq9-badge").className = "badge" + (r.alertaSuicida ? " danger" : "");
          $("tile-phq9-val").textContent = r.alertaSuicida ? "⛔ Ítem 9" : (r.respondidas ? r.respondidas + "/9" : "--");
          $("tile-phq9-val").className = "tile-val" + (r.alertaSuicida ? " lvl-danger" : "");
          if (r.respondidas > 0) out.push('<div class="alert warn">Responde los 9 reactivos para obtener el puntaje PHQ-9 (' + r.respondidas + '/9).</div>');
          $("phq9-res").innerHTML = out.join("");
          calcSummaries.phq9 = r.alertaSuicida ? "PHQ-9 incompleto (" + r.respondidas + "/9), ítem 9 positivo (" + r.item9 + "): requiere evaluación inmediata de riesgo suicida (C-SSRS) y seguimiento (Línea de la Vida 800 911 2000)." : "";
          return;
        }
        $("phq9-badge").textContent = r.total + "/27 · " + r.severidad;
        $("phq9-badge").className = "badge " + (r.alertaSuicida ? "danger" : r.nivel);
        $("tile-phq9-val").textContent = String(r.total) + " pts";
        $("tile-phq9-val").className = "tile-val" + (r.alertaSuicida || r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const cond = r.tamizajePositivo
          ? "Tamizaje positivo (≥ 10): valorar trastorno depresivo, descartar bipolaridad/causas orgánicas, ofrecer psicoeducación y valorar referencia o seguimiento en salud mental (esquemas ISRS POR PRECISAR)."
          : "Por debajo del corte clínico (≥ 10): seguimiento clínico y medidas conductuales según contexto.";
        out.push('<div class="alert ' + (r.alertaSuicida ? "danger" : r.nivel) + '"><strong>PHQ-9: ' + r.total + '/27 — Depresión ' + escapeHtml(r.severidad.toLowerCase()) + '</strong><br/>' + escapeHtml(cond) + "</div>");
        $("phq9-res").innerHTML = out.join("");
        calcSummaries.phq9 = "Tamizaje PHQ-9: " + r.total + "/27 (" + r.severidad + "). Ítem 9 = " + r.item9 + (r.alertaSuicida ? " [ALERTA riesgo suicida -> C-SSRS]" : "") + ". " + cond;
      }

      function calcGad7() {
        const vals = [1, 2, 3, 4, 5, 6, 7].map((i) => $("gad7-q" + i).value);
        const r = evalGad7(vals);
        if (!r.completo) {
          $("gad7-badge").textContent = r.respondidas ? r.respondidas + "/7" : "--";
          $("gad7-badge").className = "badge";
          $("tile-gad7-val").textContent = r.respondidas ? r.respondidas + "/7" : "--";
          $("tile-gad7-val").className = "tile-val";
          $("gad7-res").innerHTML = r.respondidas ? '<div class="alert warn">Responde los 7 reactivos para calcular GAD-7 (' + r.respondidas + '/7).</div>' : "";
          calcSummaries.gad7 = "";
          return;
        }
        $("gad7-badge").textContent = r.total + "/21 · " + r.severidad;
        $("gad7-badge").className = "badge " + r.nivel;
        $("tile-gad7-val").textContent = String(r.total) + " pts";
        $("tile-gad7-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const cond = r.tamizajePositivo
          ? "Tamizaje positivo (≥ 10): confirmar criterios clínicos, descartar causas médicas/sustancias, intervención psicológica breve y valorar referencia a Psiquiatría."
          : "Por debajo del corte (≥ 10): medidas de higiene del sueño, manejo de estrés y seguimiento.";
        $("gad7-res").innerHTML = '<div class="alert ' + r.nivel + '"><strong>GAD-7: ' + r.total + '/21 — Ansiedad ' + escapeHtml(r.severidad.toLowerCase()) + '</strong><br/>' + escapeHtml(cond) + "</div>";
        calcSummaries.gad7 = "Tamizaje GAD-7: " + r.total + "/21 (" + r.severidad + "). " + cond;
      }

      function calcCssrs() {
        const vals = [1, 2, 3, 4, 5, 6].map((i) => $("cssrs-q" + i).value);
        const r = evalCssrs(vals, $("cssrs-reciente").value);
        $("cssrs-badge").textContent = r.respondidas ? r.riesgo : "--";
        $("cssrs-badge").className = "badge" + (r.respondidas ? " " + r.nivel : "");
        $("tile-cssrs-val").textContent = r.respondidas ? (/Alto/.test(r.riesgo) ? "⛔ Alto" : /Moderado/.test(r.riesgo) ? "Moderado" : /Bajo/.test(r.riesgo) ? "Bajo" : (r.completo ? "Neg." : r.respondidas + "/6")) : "--";
        $("tile-cssrs-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.respondidas && r.nivel === "warn" ? " lvl-warn" : "");
        if (!r.respondidas) {
          $("cssrs-res").innerHTML = '<div class="alert warn"><strong>Recurso 24 h:</strong> Línea de la Vida <strong>800 911 2000</strong>. Seleccione cada reactivo evaluado en entrevista.</div>';
          calcSummaries.cssrs = "";
          return;
        }
        $("cssrs-res").innerHTML = '<div class="alert ' + r.nivel + '"><strong>C-SSRS · ' + escapeHtml(r.riesgo) + ' (' + r.respondidas + '/6 evaluados)</strong><br/>' +
          escapeHtml(r.conducta) + '<div style="margin-top:6px;font-size:12px">Línea de la Vida 24 h (México): <strong>800 911 2000</strong>.</div></div>';
        calcSummaries.cssrs = "Tamizaje de riesgo suicida C-SSRS (NOM-025-SSA2-2014) — " + r.riesgo + " (" + r.respondidas + "/6 evaluados):\n" +
          r.itemsTxt.join(" | ") +
          (vals[5] === "si" ? " | Temporalidad intento: " + (r.reciente === "si" ? "≤ 3 meses" : r.reciente === "no" ? "> 3 meses" : "[No evaluado]") : "") +
          "\nConducta: " + r.conducta + " Línea de la Vida 800 911 2000.";
      }

      function calcAuditC() {
        const r = evalAuditC(
          [$("auditc-q1").value, $("auditc-q2").value, $("auditc-q3").value],
          $("auditc-sexo").value,
          $("auditc-emb").checked
        );
        if (!r.completo) {
          $("auditc-badge").textContent = r.respondidas ? r.respondidas + "/3" : "--";
          $("auditc-badge").className = "badge";
          $("tile-auditc-val").textContent = r.respondidas ? r.respondidas + "/3" : "--";
          $("tile-auditc-val").className = "tile-val";
          $("auditc-res").innerHTML = r.respondidas ? '<div class="alert warn">Responde las 3 preguntas para calcular AUDIT-C (' + r.respondidas + '/3).</div>' : "";
          calcSummaries.auditc = "";
          return;
        }
        $("auditc-badge").textContent = r.total + "/12 · " + r.riesgo;
        $("auditc-badge").className = "badge " + r.nivel;
        $("tile-auditc-val").textContent = String(r.total) + " pts";
        $("tile-auditc-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        $("auditc-res").innerHTML = '<div class="alert ' + r.nivel + '"><strong>AUDIT-C: ' + r.total + '/12 — ' + escapeHtml(r.riesgo) + '</strong><br/>' + escapeHtml(r.conducta) + "</div>";
        calcSummaries.auditc = "Tamizaje AUDIT-C: " + r.total + "/12 (" + r.riesgo + (r.sexo ? ", sexo " + r.sexo : "") + "). " + r.conducta;
      }

      function calcFtnd() {
        const r = evalFagerstrom([1, 2, 3, 4, 5, 6].map((i) => $("ftnd-q" + i).value));
        if (!r.completo) {
          $("ftnd-badge").textContent = r.respondidas ? r.respondidas + "/6" : "--";
          $("ftnd-badge").className = "badge";
          $("tile-ftnd-val").textContent = r.respondidas ? r.respondidas + "/6" : "--";
          $("tile-ftnd-val").className = "tile-val";
          $("ftnd-res").innerHTML = r.respondidas ? '<div class="alert warn">Responde los 6 reactivos para calcular Fagerström (' + r.respondidas + '/6).</div>' : "";
          calcSummaries.ftnd = "";
          return;
        }
        $("ftnd-badge").textContent = r.total + "/10 · " + r.categoria;
        $("ftnd-badge").className = "badge " + r.nivel;
        $("tile-ftnd-val").textContent = String(r.total) + " pts";
        $("tile-ftnd-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        $("ftnd-res").innerHTML = '<div class="alert ' + r.nivel + '"><strong>Fagerström: ' + r.total + '/10 — Dependencia ' + escapeHtml(r.categoria.toLowerCase()) + '</strong><br/>' +
          escapeHtml(r.consejeria5A) + '</div><div class="alert warn">' + escapeHtml(r.farmacoNota) + "</div>";
        calcSummaries.ftnd = "Dependencia nicotínica Fagerström: " + r.total + "/10 (" + r.categoria + "). " + r.consejeria5A;
      }

      document.querySelectorAll("#calc-phq9 .sm-in").forEach((e) => { e.addEventListener("change", calcPhq9); });
      document.querySelectorAll("#calc-gad7 .sm-in").forEach((e) => { e.addEventListener("change", calcGad7); });
      document.querySelectorAll("#calc-cssrs .sm-in").forEach((e) => { e.addEventListener("change", calcCssrs); });
      document.querySelectorAll("#calc-auditc .sm-in").forEach((e) => { e.addEventListener("change", calcAuditC); });
      document.querySelectorAll("#calc-ftnd .sm-in").forEach((e) => { e.addEventListener("change", calcFtnd); });

      $("phq9-res").addEventListener("click", (e) => {
        if (e.target && e.target.closest("#btn-phq9-cssrs")) {
          switchCalcPanel("cssrs");
          const p = $("calc-cssrs");
          if (p) p.scrollIntoView({ behavior: "smooth" });
        }
      });

      [["btn-phq9-note", "phq9", "Responde los 9 reactivos del PHQ-9 (o marca ítem 9)."],
       ["btn-gad7-note", "gad7", "Responde los 7 reactivos del GAD-7."],
       ["btn-cssrs-note", "cssrs", "Evalúa al menos un reactivo en C-SSRS."],
       ["btn-auditc-note", "auditc", "Responde las 3 preguntas de AUDIT-C."],
       ["btn-ftnd-note", "ftnd", "Responde los 6 reactivos de Fagerström."]
      ].forEach(([btnId, key, emptyMsg]) => {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast(emptyMsg); return; }
          appendToNota(calcSummaries[key]);
        });
      });

      $("btn-phq9-clear").addEventListener("click", () => { [1,2,3,4,5,6,7,8,9].forEach((i) => { $("phq9-q" + i).value = ""; }); calcPhq9(); });
      $("btn-gad7-clear").addEventListener("click", () => { [1,2,3,4,5,6,7].forEach((i) => { $("gad7-q" + i).value = ""; }); calcGad7(); });
      $("btn-cssrs-clear").addEventListener("click", () => { [1,2,3,4,5,6].forEach((i) => { $("cssrs-q" + i).value = ""; }); $("cssrs-reciente").value = ""; calcCssrs(); });
      $("btn-auditc-clear").addEventListener("click", () => { $("auditc-sexo").value = ""; $("auditc-emb").checked = false; [1,2,3].forEach((i) => { $("auditc-q" + i).value = ""; }); calcAuditC(); });
      $("btn-ftnd-clear").addEventListener("click", () => { [1,2,3,4,5,6].forEach((i) => { $("ftnd-q" + i).value = ""; }); calcFtnd(); });"""

s = rep(
    s,
    """        htaRxPlan = ev && ev.escalon.items.length ? ev.escalon.items.map((i) => ({ key: i.key, mgDia: i.mgDia })) : null;
        $("rx-hs-esq").value = htaRxPlan ? "panel" : "";
        selectProtocol("htaseg"); switchTab("tab-rx");
        showToast(htaRxPlan ? "Plan del panel cargado. Revisa dosis, TFG y K antes de recetar." : "El panel no propone fármaco: elige el esquema a mano o revisa.");
      });""",
    """        htaRxPlan = ev && ev.escalon.items.length ? ev.escalon.items.map((i) => ({ key: i.key, mgDia: i.mgDia })) : null;
        $("rx-hs-esq").value = htaRxPlan ? "panel" : "";
        selectProtocol("htaseg"); switchTab("tab-rx");
        showToast(htaRxPlan ? "Plan del panel cargado. Revisa dosis, TFG y K antes de recetar." : "El panel no propone fármaco: elige el esquema a mano o revisa.");
      });\n\n""" + SM_JS,
    1,
)

# 6. Agregar las 5 entradas en JUMP_ITEMS después de Hipertensión (seguimiento)
s = rep(
    s,
    '        { lbl: "Hipertensión (seguimiento) · etapa, meta, siguiente paso, K y TFG (AHA/ACC 2025)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("htaseg"); } },',
    """        { lbl: "Hipertensión (seguimiento) · etapa, meta, siguiente paso, K y TFG (AHA/ACC 2025)", tag: "Crónicos", fn: () => { switchTab("tab-calc"); switchCalcPanel("htaseg"); } },
        { lbl: "PHQ-9 · Tamizaje de depresión (candado ítem 9)", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("phq9"); } },
        { lbl: "GAD-7 · Tamizaje de ansiedad generalizada", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("gad7"); } },
        { lbl: "C-SSRS · Tamizaje de riesgo suicida (NOM-025)", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("cssrs"); } },
        { lbl: "AUDIT-C · Tamizaje de consumo de alcohol", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("auditc"); } },
        { lbl: "Fagerström (FTND) + Consejería 5A (tabaquismo)", tag: "Salud mental", fn: () => { switchTab("tab-calc"); switchCalcPanel("ftnd"); } },""",
    1,
)

# 7. Agregar 6 pruebas en runSelfTest (120 -> 126)
SM_TESTS = """,
          ["v1.7 Salud mental UI: #sm-subnav con 5 instrumentos, paneles activos y búsqueda rápida", () => {
            const tiles = Array.from(document.querySelectorAll("#sm-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return tiles.join(",") === "phq9,gad7,cssrs,auditc,ftnd" &&
              tiles.every((k) => !!$("calc-" + k)) &&
              JUMP_ITEMS.some((x) => /PHQ-9/.test(x.lbl)) &&
              JUMP_ITEMS.some((x) => /C-SSRS/.test(x.lbl));
          }],
          ["v1.7 Salud mental PHQ-9: vacío, cortes 0/9/10/20/27 y candado ítem 9 > 0 aunque total sea 1", () => {
            const vacio = evalPhq9(["", "", "", "", "", "", "", "", ""]);
            const min = evalPhq9([0,0,0,0,0,0,0,0,0]);
            const mod = evalPhq9([2,2,2,2,2,0,0,0,0]);
            const grv = evalPhq9([3,3,3,3,3,3,3,3,3]);
            const soloItem9 = evalPhq9([0,0,0,0,0,0,0,0,1]);
            const incItem9 = evalPhq9(["","","","","","","","",1]);
            return !vacio.completo && min.total === 0 && min.severidad === "Mínimo" &&
              mod.total === 10 && mod.tamizajePositivo === true && mod.severidad === "Moderado" &&
              grv.total === 27 && grv.severidad === "Grave" &&
              soloItem9.total === 1 && soloItem9.alertaSuicida === true &&
              !incItem9.completo && incItem9.alertaSuicida === true;
          }],
          ["v1.7 Salud mental GAD-7: vacío, límites 0/4/5/10/15/21", () => {
            const v = evalGad7(["","","","","","",""]);
            const a = evalGad7([0,0,0,0,0,0,0]);
            const b = evalGad7([1,1,1,1,0,0,0]);
            const c = evalGad7([2,2,2,2,2,0,0]);
            const d = evalGad7([3,3,3,3,3,0,0]);
            const e = evalGad7([3,3,3,3,3,3,3]);
            return !v.completo && a.severidad === "Mínimo" && b.total === 4 && b.severidad === "Mínimo" &&
              c.total === 10 && c.severidad === "Moderado" && c.tamizajePositivo &&
              d.total === 15 && d.severidad === "Grave" && e.total === 21;
          }],
          ["v1.7 Salud mental C-SSRS: bajo, moderado, alto urgente y candado anti-minimización en incompleto", () => {
            const inc = evalCssrs(["no", "no", "", "", "", ""], "");
            const bajo = evalCssrs(["si", "no", "no", "no", "no", "no"], "");
            const mod = evalCssrs(["si", "si", "si", "no", "no", "no"], "");
            const altoPlan = evalCssrs(["si", "si", "no", "no", "si", "no"], "");
            const altoRec = evalCssrs(["no", "no", "no", "no", "no", "si"], "si");
            return !inc.completo && inc.riesgo === "Evaluación incompleta" && /NO descarta riesgo suicida/.test(inc.conducta) &&
              inc.itemsTxt.some((x) => /\\[No evaluado\\]/.test(x)) && !/sin riesgo suicida/i.test(JSON.stringify(inc)) &&
              bajo.riesgo === "Bajo" && mod.riesgo === "Moderado" &&
              /Alto/.test(altoPlan.riesgo) && /CANDADO ROJO/.test(altoPlan.conducta) && /Alto/.test(altoRec.riesgo);
          }],
          ["v1.7 Salud mental AUDIT-C: umbrales M ≥ 4 y F ≥ 3, vacío y candado rojo en embarazo", () => {
            const v = evalAuditC(["", "", ""], "F", false);
            const fPos = evalAuditC([1, 1, 1], "F", false);
            const mNeg = evalAuditC([1, 1, 1], "M", false);
            const mPos = evalAuditC([2, 1, 1], "M", false);
            const emb = evalAuditC([1, 0, 0], "F", true);
            return !v.completo && fPos.total === 3 && fPos.positivo === true &&
              mNeg.total === 3 && mNeg.positivo === false && mPos.total === 4 && mPos.positivo === true &&
              emb.alertaEmbarazo === true && emb.nivel === "danger" && /abstinencia total/i.test(emb.conducta);
          }],
          ["v1.7 Salud mental Fagerström + 5A: límites 0/2/3/5/6/8/10, 5A y fármacos POR PRECISAR", () => {
            const v = evalFagerstrom(["","","","","",""]);
            const mb = evalFagerstrom([0,0,0,0,0,0]);
            const b = evalFagerstrom([1,1,1,0,0,0]);
            const m = evalFagerstrom([2,1,1,1,0,0]);
            const a = evalFagerstrom([3,1,1,1,0,0]);
            const ma = evalFagerstrom([3,1,1,3,1,1]);
            return !v.completo && mb.total === 0 && mb.categoria === "Muy baja" &&
              b.total === 3 && b.categoria === "Baja" && m.total === 5 && m.categoria === "Media" &&
              a.total === 6 && a.categoria === "Alta" && ma.total === 10 && ma.categoria === "Muy alta" &&
              /Averiguar/.test(ma.consejeria5A) && /POR PRECISAR/.test(ma.farmacoNota);
          }]
        ];"""

s = rep(
    s,
    """              /RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO \\(Grupo II\\)/.test(txtTram);
          }]
        ];""",
    """              /RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO \\(Grupo II\\)/.test(txtTram);
          }]""" + SM_TESTS,
    1,
)

out = s.replace("\n", nl)
with io.open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(out)
print("OK MG Assist v1.7 parcheada.")
