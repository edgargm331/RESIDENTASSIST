# -*- coding: utf-8 -*-
"""Parche MG Assist v1.10 — Materno-infantil de primer nivel (NOM-007 y NOM-031 / CENSIA)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MG_HTML = ROOT / "apps" / "mg" / "index.html"
MG_SW = ROOT / "apps" / "mg" / "sw.js"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise RuntimeError(f"Esperaba {count} ocurrencia(s) de:\n{old[:140]}\nEncontré {n}")
    return src.replace(old, new, count)


def main() -> None:
    raw_html = MG_HTML.read_text(encoding="utf-8")
    nl = "\r\n" if "\r\n" in raw_html else "\n"
    s = raw_html.replace("\r\n", "\n")

    s = rep(
        s,
        '       MG Assist v1.9 · Tema "Base44" (Núcleo Resident Assist)',
        '       MG Assist v1.10 · Tema "Base44" (Núcleo Resident Assist)',
    )
    s = rep(
        s,
        '<h1>MG Assist <span class="spec-pill">MG · v1.9</span></h1>',
        '<h1>MG Assist <span class="spec-pill">MG · v1.10</span></h1>',
    )
    s = rep(
        s,
        '<strong>MG Assist v1.9</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>',
        '<strong>MG Assist v1.10</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>',
    )
    s = rep(
        s,
        '<div class="modal-head"><h3 id="cfg-title">Ajustes · MG Assist v1.9</h3><button type="button" class="icon-round" id="btn-close-settings" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>',
        '<div class="modal-head"><h3 id="cfg-title">Ajustes · MG Assist v1.10</h3><button type="button" class="icon-round" id="btn-close-settings" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>',
    )
    s = rep(
        s,
        '        <h4>Autodiagnóstico determinístico (134 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (134)</button>',
        '        <h4>Autodiagnóstico determinístico (139 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (139)</button>',
    )
    s = rep(
        s,
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.9", prefix: "ra_v1_" };',
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.10", prefix: "ra_v1_" };',
    )

    # 1) Subnav #matinf-subnav
    s = rep(
        s,
        '''          <button type="button" class="tile" data-calc="planfam" data-mod="calc-planfam">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-heart"/></svg></span><span class="tile-val" id="tile-planfam-val">--</span></div>
            <span class="tile-title">Planificación familiar</span><span class="tile-sub">Criterios OMS MEC · NOM-005</span>
          </button>
        </div>

        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->''',
        '''          <button type="button" class="tile" data-calc="planfam" data-mod="calc-planfam">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-heart"/></svg></span><span class="tile-val" id="tile-planfam-val">--</span></div>
            <span class="tile-title">Planificación familiar</span><span class="tile-sub">Criterios OMS MEC · NOM-005</span>
          </button>
        </div>

        <div class="section-hdr no-print" style="margin-top:20px">
          <h2>Materno-infantil de primer nivel (2)</h2>
        </div>
        <div class="tile-grid no-print" id="matinf-subnav">
          <button type="button" class="tile" data-calc="prenatal" data-mod="calc-prenatal">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-heart"/></svg></span><span class="tile-val" id="tile-prenatal-val">--</span></div>
            <span class="tile-title">Control prenatal</span><span class="tile-sub">NOM-007 · AAS · Rh · alarmas</span>
          </button>
          <button type="button" class="tile" data-calc="ninosano" data-mod="calc-ninosano">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-user"/></svg></span><span class="tile-val" id="tile-ninosano-val">--</span></div>
            <span class="tile-title">Niño sano</span><span class="tile-sub">NOM-031 · CENSIA · hitos</span>
          </button>
        </div>

        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->''',
    )

    # 2) Paneles HTML #calc-prenatal y #calc-ninosano
    s = rep(
        s,
        '''            <div class="ref-text">OMS Medical Eligibility Criteria (MEC, 5.ª ed. 2015) · NOM-005-SSA2-1993 de planificación familiar. Presentaciones y abasto del Compendio Nacional: POR PRECISAR en Recetario.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =========================================================
         TAB 2: URGENCIAS & PRIMER CONTACTO (8 ESCALAS)''',
        '''            <div class="ref-text">OMS Medical Eligibility Criteria (MEC, 5.ª ed. 2015) · NOM-005-SSA2-1993 de planificación familiar. Presentaciones y abasto del Compendio Nacional: POR PRECISAR en Recetario.</div>
          </div>
        </div>

        <!-- 20. MATERNO-INFANTIL · CONTROL PRENATAL (v1.10) -->
        <div id="calc-prenatal" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-heart"/></svg>Control prenatal (NOM-007-SSA2-2016)</h3><span class="badge" id="prenatal-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Semanas de gestación (SDG)<input type="number" class="matinf-in" id="pn-sdg" inputmode="decimal" min="1" max="42" step="0.5" placeholder="14" /></label>
                <label class="field">FUM (opcional · calcula SDG/FPP)<input type="date" class="matinf-in" id="pn-fum" /></label>
                <label class="field">TAS actual (mmHg)<input type="number" class="matinf-in" id="pn-tas" inputmode="numeric" min="60" max="260" placeholder="115" /></label>
                <label class="field">TAD actual (mmHg)<input type="number" class="matinf-in" id="pn-tad" inputmode="numeric" min="30" max="160" placeholder="75" /></label>
                <label class="field">Consultas prenatales previas<input type="number" class="matinf-in" id="pn-consultas" inputmode="numeric" min="0" max="20" placeholder="2" /></label>
                <label class="field">FCF (lpm · ≥ 12 SDG, opcional)<input type="number" class="matinf-in" id="pn-fcf" inputmode="numeric" min="40" max="240" placeholder="144" /></label>
              </div>
              <label class="field" style="margin-top:10px">Tamizaje glucémico / CTOG 24–28 SDG
                <span class="select-wrap"><select class="matinf-in" id="pn-tamiz-glc"><option value="">Sin dato / no aplica aún</option><option value="pendiente">Pendiente programar (24–28 SDG)</option><option value="normal">Normal</option><option value="alterado">Alterado (glucosa ayuno ≥ 92 o CTOG alterada)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
              </label>
              <div class="mini-label" style="margin-top:10px">Factores de riesgo y datos de alarma obstétrica</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="matinf-in" id="pn-aas-riesgo" /> Alto riesgo de preeclampsia (candidata a AAS)</label>
                <label class="check-pill"><input type="checkbox" class="matinf-in" id="pn-rh-neg" /> Factor Rh negativo</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="pn-coombs-pos" /> Coombs indirecto positivo (sensibilizada)</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="pn-alarma-ht" /> Cefalea intensa, fosfenos, acúfenos o epigastralgia</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="pn-alarma-sangrado" /> Sangrado transvaginal o salida de líquido</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="pn-alarma-mov" /> Disminución de movimientos fetales o fiebre</label>
              </div>
            </div>
            <div id="prenatal-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-prenatal-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-prenatal-clear">Limpiar</button>
            </div>
            <div class="ref-text">NOM-007-SSA2-2016 (mínimo 5 consultas, metas por trimestre) · ACOG / USPSTF preeclampsia (AAS 150 mg/noche 12–36 SDG) · CENSIA vacunación gestacional (Tdpa 20–36 SDG, influenza, COVID-19).</div>
          </div>
        </div>

        <!-- 21. MATERNO-INFANTIL · NIÑO SANO (v1.10) -->
        <div id="calc-ninosano" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-user"/></svg>Niño sano (NOM-031 · CENSIA MX)</h3><span class="badge" id="ninosano-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Edad en meses (0 = RN, 0–60)<input type="number" class="matinf-in" id="ns-edad-m" inputmode="numeric" min="0" max="215" step="1" placeholder="6" /></label>
                <label class="field">Alimentación actual
                  <span class="select-wrap"><select class="matinf-in" id="ns-alim"><option value="">Elegir...</option><option value="lme">Lactancia materna exclusiva (LME)</option><option value="mixta">Lactancia mixta / fórmula</option><option value="complementaria">Alimentación complementaria + leche</option><option value="familiar">Dieta familiar (≥ 12 meses)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
                </label>
                <label class="field">Peso (kg · opcional)<input type="number" class="matinf-in" id="ns-peso" inputmode="decimal" min="1.5" max="90" step="0.1" placeholder="7.5" /></label>
                <label class="field">Talla / longitud (cm · opcional)<input type="number" class="matinf-in" id="ns-talla" inputmode="decimal" min="35" max="185" step="0.5" placeholder="67" /></label>
              </div>
              <div class="mini-label" style="margin-top:10px">Tamizaje, seguridad y datos de alarma</div>
              <div class="checks">
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="ns-miel" /> Consume miel de abeja</label>
                <label class="check-pill"><input type="checkbox" class="matinf-in" id="ns-bcg-ok" /> BCG y Hepatitis B aplicadas al nacer</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="ns-retraso-hito" /> Ausencia o regresión de hitos esperados</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="matinf-in" id="ns-alarma-ped" /> Rechazo a vía oral, letargo, dificultad respiratoria o fiebre en &lt; 3 m</label>
              </div>
            </div>
            <div id="ninosano-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-ninosano-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-ninosano-clear">Limpiar</button>
            </div>
            <div class="ref-text">NOM-031-SSA2-1999 (atención a la salud del niño) · Esquema Nacional de Vacunación CENSIA México (verificar Cartilla Nacional de Salud y cohorte SRP 18 m vs 6 años) · NOM-043-SSA2-2012 (alimentación).</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =========================================================
         TAB 2: URGENCIAS & PRIMER CONTACTO (8 ESCALAS)''',
    )

    # 3) Listener del subnav
    s = rep(
        s,
        'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
        'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #matinf-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    )

    # 4) Lógica pura y UI de Materno-infantil tras calcPlanFam()
    s = rep(
        s,
        '''      $("btn-planfam-clear").addEventListener("click", () => {
        ["pf-emb", "pf-lac-6s", "pf-lac-6m", "pf-tab-35", "pf-hta-160", "pf-migrana-aura", "pf-etv", "pf-ca-mama", "pf-hepato", "pf-epi"].forEach((id) => { $(id).checked = false; });
        calcPlanFam();
      });
      calcPlanFam();''',
        '''      $("btn-planfam-clear").addEventListener("click", () => {
        ["pf-emb", "pf-lac-6s", "pf-lac-6m", "pf-tab-35", "pf-hta-160", "pf-migrana-aura", "pf-etv", "pf-ca-mama", "pf-hepato", "pf-epi"].forEach((id) => { $(id).checked = false; });
        calcPlanFam();
      });
      calcPlanFam();

      /* =======================================================
         MATERNO-INFANTIL DE PRIMER NIVEL (v1.10)
         Control prenatal (NOM-007) y Niño sano (NOM-031 / CENSIA)
      ======================================================= */
      function evalPrenatal(input) {
        const d = input || {};
        let sdg = Number(d.sdg);
        let fppStr = "";
        if (d.fum && /^\\d{4}-\\d{2}-\\d{2}$/.test(String(d.fum))) {
          const [y, m, day] = String(d.fum).split("-").map(Number);
          const fumDate = new Date(Date.UTC(y, m - 1, day));
          if (!Number.isNaN(fumDate.getTime())) {
            const fppDate = new Date(fumDate.getTime() + 280 * 86400000);
            fppStr = fppDate.toISOString().slice(0, 10);
            if (!(sdg >= 1 && sdg <= 42)) {
              const refNow = d.today instanceof Date ? d.today : new Date();
              const todayUtc = Date.UTC(refNow.getFullYear(), refNow.getMonth(), refNow.getDate());
              const calcSdg = Math.round(((todayUtc - fumDate.getTime()) / (7 * 86400000)) * 10) / 10;
              if (calcSdg >= 1 && calcSdg <= 43) sdg = calcSdg;
            }
          }
        }
        if (!(sdg >= 1 && sdg <= 43)) {
          return { completo: false, nivel: "warn", etiqueta: "--", fppStr, alarmas: [], conducta: [], estudios: [] };
        }
        const trimestre = sdg < 14 ? 1 : sdg <= 27 ? 2 : 3;
        const tas = d.tas === "" || d.tas == null ? null : Number(d.tas);
        const tad = d.tad === "" || d.tad == null ? null : Number(d.tad);
        const fcf = d.fcf === "" || d.fcf == null ? null : Number(d.fcf);
        const consultas = d.consultas === "" || d.consultas == null ? null : Number(d.consultas);
        const alarmas = [];
        const conducta = [];
        const estudios = [];

        if ((tas !== null && tas >= 160) || (tad !== null && tad >= 110)) {
          alarmas.push("⛔ CRISIS HIPERTENSIVA EN EL EMBARAZO (TA ≥ 160/110 mmHg): sospecha de preeclampsia con datos de severidad / eclampsia. Referencia INMEDIATA a Urgencias obstétricas de 2.º nivel (sulfato de magnesio y antihipertensivo; en MG oral aprobado para HTA gestacional: labetalol o nifedipino de liberación prolongada según disponibilidad).");
        } else if ((tas !== null && tas >= 140) || (tad !== null && tad >= 90)) {
          alarmas.push("⚠️ Hipertensión en el embarazo (TA ≥ 140/90 mmHg): descartar preeclampsia (proteinuria en 24 h / índice P/C, BH, PFH, DHL, creatinina), valoración obstétrica pronta; evitar IECA, ARA-II y atenolol.");
        }
        if (d.alarmaHt) alarmas.push("⛔ DATOS DE ALARMA DE PREECLAMPSIA / ECLAMPSIA (cefalea persistente, fosfenos, acúfenos o epigastralgia): tomar TA inmediata y referir a Urgencias obstétricas.");
        if (d.alarmaSangrado) alarmas.push("⛔ SANGRADO TRANSVAGINAL O SALIDA DE LÍQUIDO: descartar aborto, placenta previa, DPPNI o RPM. Referencia URGENTE a 2.º nivel; NO realizar tacto vaginal si se sospecha placenta previa.");
        if (d.alarmaMov) alarmas.push("⛔ DISMINUCIÓN DE MOVIMIENTOS FETALES O FIEBRE EN GESTANTE: evaluación inmediata de bienestar fetal y descarte de corioamnionitis/sepsis; envío URGENTE.");
        if (fcf !== null && sdg >= 12 && (fcf < 110 || fcf > 160)) {
          alarmas.push("⛔ FCF fuera de rango normal (110–160 lpm · registrada " + fcf + " lpm): valoración obstétrica INMEDIATA.");
        }
        if (d.coombsPos) {
          alarmas.push("⛔ COOMBS INDIRECTO POSITIVO (aloinmunización materna): requiere control por Medicina Materno-Fetal / 2.º nivel; NO administrar inmunoglobulina anti-D tras sensibilización confirmada.");
        }

        if (d.aasRiesgo) {
          if (sdg >= 12 && sdg <= 36) {
            conducta.push("✓ Alto riesgo de preeclampsia: iniciar o mantener Ácido acetilsalicílico (AAS) 150 mg VO cada 24 h por la noche (ventana 12–16 SDG hasta las 36 SDG).");
          } else if (sdg < 12) {
            conducta.push("Alto riesgo de preeclampsia: programar inicio de Ácido acetilsalicílico (AAS) 150 mg VO por la noche al cumplir 12 SDG (ventana 12–16 SDG hasta las 36 SDG).");
          } else {
            conducta.push("Gestación > 36 SDG con alto riesgo previo: suspender AAS profiláctico si lo recibía, salvo indicación expresa del especialista.");
          }
        }
        if (d.rhNeg && !d.coombsPos) {
          conducta.push("Factor Rh negativo (Coombs no sensibilizado): solicitar/vigilar Coombs indirecto y aplicar inmunoglobulina anti-D 300 mcg IM a las 28–32 SDG y dentro de las primeras 72 h posparto si RN Rh+ (y ante evento sensibilizante).");
        }
        if (consultas !== null) {
          const esperadas = sdg < 14 ? 1 : sdg < 24 ? 2 : sdg < 29 ? 3 : sdg < 35 ? 4 : 5;
          if (consultas < esperadas) {
            conducta.push("Rezago respecto a meta mínima NOM-007 (5 consultas en bajo riesgo): reforzar adherencia y citar según calendario (≤ 12, 22–24, 27–29, 33–35 y 38–40 SDG).");
          } else {
            conducta.push("Seguimiento acorde con mínimo NOM-007-SSA2-2016 (≥ 5 consultas en bajo riesgo; ideal 8 consultas con signos de alarma en cada visita).");
          }
        }

        if (trimestre === 1) {
          estudios.push("1.er trimestre (≤ 13.6 SDG): BH, grupo y Rh (Coombs indirecto si Rh−), glucosa ayuno, Cr, EGO + urocultivo, VDRL/RPR, VIH rápido, USG 11–13.6 SDG.");
          conducta.push("Suplementación: ácido fólico 0.4 mg/día (4–5 mg/día si antecedente de defecto de tubo neural). Valorar hierro elemental según Hb.");
        } else if (trimestre === 2) {
          estudios.push("2.º trimestre (14–27.6 SDG): USG estructural 18–22 SDG; vigilancia de bacteriuria asintomática y biometría hemática.");
          conducta.push("Suplementación con hierro elemental + ácido fólico; refuerzo de signos de alarma obstétrica.");
        } else {
          estudios.push("3.er trimestre (≥ 28 SDG): BH de control, EGO/urocultivo, tamizaje de SGB vaginal/rectal a las 35–37 SDG si disponible, plan de parto y anticoncepción posparto.");
          conducta.push("Evitar AINEs en 3.er trimestre por riesgo de cierre prematuro del conducto arterioso y oligohidramnios.");
        }

        if (sdg >= 24 && sdg <= 28 && (!d.tamizGlc || d.tamizGlc === "pendiente")) {
          estudios.push("⚠️ Ventana de tamizaje para Diabetes Mellitus Gestacional (24–28 SDG): realizar CTOG 75 g (2 h) si aún no cuenta con resultado.");
        }
        if (d.tamizGlc === "alterado") {
          conducta.push("⚠️ Tamizaje glucémico alterado (ayuno ≥ 92, 1 h ≥ 180 o 2 h ≥ 153 mg/dL): confirmar diagnóstico de DMG, plan nutricional, automonitoreo glucémico y valoración obstétrica.");
        }
        if (sdg >= 20) {
          conducta.push("Vacunación gestacional CENSIA: aplicar Tdpa (20–36 SDG, ideal 27–36 SDG), Influenza estacional y COVID-19. Contraindicadas vacunas vivas (SRP, varicela).");
        } else {
          conducta.push("Vacunación gestacional CENSIA: aplicar Influenza estacional y COVID-19; programar Tdpa a partir de las 20 SDG. Contraindicadas vacunas vivas.");
        }

        const hayCritica = alarmas.some((x) => x.startsWith("⛔"));
        const hayWarn = alarmas.length > 0 || d.tamizGlc === "alterado" || (sdg >= 24 && sdg <= 28 && d.tamizGlc === "pendiente");
        const nivel = hayCritica ? "danger" : hayWarn ? "warn" : "ok";
        const etiqueta = hayCritica ? "⛔ Urgencia obstétrica" : trimestre + ".º trim · " + sdg + " SDG";
        return { completo: true, sdg, trimestre, fppStr, nivel, etiqueta, urgent: hayCritica, alarmas, conducta, estudios };
      }

      function calcPrenatal() {
        const r = evalPrenatal({
          sdg: $("pn-sdg").value,
          fum: $("pn-fum").value,
          tas: $("pn-tas").value,
          tad: $("pn-tad").value,
          consultas: $("pn-consultas").value,
          fcf: $("pn-fcf").value,
          tamizGlc: $("pn-tamiz-glc").value,
          aasRiesgo: $("pn-aas-riesgo").checked,
          rhNeg: $("pn-rh-neg").checked,
          coombsPos: $("pn-coombs-pos").checked,
          alarmaHt: $("pn-alarma-ht").checked,
          alarmaSangrado: $("pn-alarma-sangrado").checked,
          alarmaMov: $("pn-alarma-mov").checked
        });
        if (!r.completo) {
          $("prenatal-badge").textContent = "--";
          $("prenatal-badge").className = "badge";
          $("tile-prenatal-val").textContent = "--";
          $("tile-prenatal-val").className = "tile-val";
          $("prenatal-res").innerHTML = '<div class="alert warn">Captura las semanas de gestación (o FUM) para generar conducta prenatal NOM-007.</div>';
          calcSummaries.prenatal = "";
          return;
        }
        $("prenatal-badge").textContent = r.etiqueta;
        $("prenatal-badge").className = "badge " + r.nivel;
        $("tile-prenatal-val").textContent = r.urgent ? "⛔ Alarma" : r.sdg + " SDG";
        $("tile-prenatal-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const blocks = [];
        if (r.fppStr) blocks.push('<div class="alert ok"><strong>Edad gestacional:</strong> ' + r.sdg + ' SDG (' + r.trimestre + '.º trimestre) · <strong>FPP estimada:</strong> ' + escapeHtml(r.fppStr) + "</div>");
        r.alarmas.forEach((a) => {
          blocks.push('<div class="alert ' + (a.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(a) + "</div>");
        });
        blocks.push('<div class="alert ok"><strong>Conducta prenatal NOM-007:</strong><ul style="margin:6px 0 0 18px">' +
          r.estudios.concat(r.conducta).map((x) => "<li>" + escapeHtml(x) + "</li>").join("") + "</ul></div>");
        $("prenatal-res").innerHTML = blocks.join("");
        calcSummaries.prenatal = "Control prenatal NOM-007 (" + r.sdg + " SDG, " + r.trimestre + ".º trim" + (r.fppStr ? ", FPP " + r.fppStr : "") + "): " +
          r.alarmas.concat(r.estudios, r.conducta).join(" | ");
      }

      function evalNinoSano(input) {
        const d = input || {};
        const rawM = d.meses;
        if (rawM === "" || rawM === null || rawM === undefined || Number.isNaN(Number(rawM))) {
          return { completo: false, nivel: "warn", etiqueta: "--", alarmas: [], vacunas: [], alimentacion: "", frecuencia: "", hitos: "", imcPed: null };
        }
        const meses = Number(rawM);
        if (meses < 0 || meses > 215) {
          return { completo: false, nivel: "warn", etiqueta: "--", alarmas: [], vacunas: [], alimentacion: "", frecuencia: "", hitos: "", imcPed: null };
        }
        const pesoKg = d.pesoKg === "" || d.pesoKg == null ? null : Number(d.pesoKg);
        const tallaCm = d.tallaCm === "" || d.tallaCm == null ? null : Number(d.tallaCm);
        const imcPed = pesoKg > 0 && tallaCm > 0 ? Math.round((pesoKg / Math.pow(tallaCm / 100, 2)) * 10) / 10 : null;
        const alarmas = [];
        if (d.miel && meses < 12) {
          alarmas.push("⛔ CONTRAINDICACIÓN ABSOLUTA DE MIEL EN < 12 MESES: riesgo de botulismo infantil (Clostridium botulinum). Suspender de inmediato y vigilar estreñimiento, hipotonía o succión débil.");
        }
        if (d.alarmaPed) {
          alarmas.push("⛔ DATOS DE ALARMA PEDIÁTRICA (rechazo a vía oral, letargo, dificultad respiratoria o fiebre en < 3 meses): referir de forma INMEDIATA a Urgencias pediátricas.");
        }
        if (meses < 6 && d.alim === "complementaria") {
          alarmas.push("⚠️ Inicio precoz de alimentación complementaria (< 6 meses): reorientar hacia LME (o sucedáneo indicado) por inmadurez gastrointestinal y renal.");
        }
        if (d.retrasoHito) {
          alarmas.push("⚠️ Alerta en neurodesarrollo: aplicar prueba EDI completa por grupo de edad y referir a estimulación temprana / Pediatría.");
        }

        let frecuencia = "";
        if (meses === 0) frecuencia = "Recién nacido (NOM-031): al menos 2 consultas en los primeros 28 días (7 y 28 días), más tamiz metabólico (3.º–5.º día), auditivo, cardiaco crítico y reflejo rojo.";
        else if (meses < 12) frecuencia = "Lactante menor (NOM-031): control periódico (2, 4, 6, 8, 10 y 12 meses o mensual en < 4 meses) con somatometría en gráficas OMS.";
        else if (meses < 60) frecuencia = "De 1 a 4 años (NOM-031): control cada 6 meses con vigilancia nutricional, desarrollo (EDI) y Cartilla Nacional de Salud.";
        else frecuencia = "≥ 5 años (NOM-031): al menos 1 consulta anual con peso, talla, IMC para la edad, agudeza visual y salud bucal.";

        let alimentacion = "";
        if (meses < 6) alimentacion = "Lactancia materna exclusiva (LME) a libre demanda; evitar agua, tés, jugos y miel antes de los 6 meses (prohibida la miel antes de los 12 meses).";
        else if (meses < 12) alimentacion = "Lactancia materna continuada + alimentación complementaria iniciada a los 6 meses (alimentos ricos en hierro, zinc y vitamina A, sin sal ni azúcar añadida; prohibida la miel hasta ≥ 12 meses).";
        else alimentacion = "Dieta familiar balanceada (NOM-043) con 3 comidas y 2 colaciones, agua simple y lactancia materna opcional hasta los 2 años o más; evitar bebidas azucaradas.";

        const vacunas = [];
        if (!d.bcgOk && meses < 60) vacunas.push("Verificar o aplicar BCG (dosis única si < 5 años y sin antecedente) y revisar Hepatitis B neonatal.");
        if (meses === 0) vacunas.push("Al nacer (CENSIA): BCG + Hepatitis B (idealmente en los primeros 7 días de vida).");
        else if (meses < 2) vacunas.push("Próximas a los 2 meses: Hexavalente acelular 1.ª, Rotavirus 1.ª (ventana < 15 semanas) y Neumocócica conjugada 1.ª.");
        else if (meses < 4) vacunas.push("Esquema 2 meses (CENSIA): Hexavalente 1.ª, Rotavirus 1.ª (no iniciar ≥ 15 semanas) y Neumocócica conjugada 1.ª.");
        else if (meses < 6) vacunas.push("Esquema 4 meses (CENSIA): Hexavalente 2.ª y Rotavirus 2.ª (verificar edad máxima límite según esquema/vacuna en unidad).");
        else if (meses < 12) vacunas.push("Esquema 6 meses (CENSIA): Hexavalente 3.ª e Influenza estacional (a partir de los 6 meses; 2 dosis separadas por 4 semanas si es primera vacunación); valorar Neumococo según cartilla/cohorte.");
        else if (meses < 18) vacunas.push("Esquema 12 meses (CENSIA): SRP 1.ª dosis y refuerzo de Neumocócica conjugada; Influenza anual en temporada.");
        else if (meses < 48) vacunas.push("Esquema 18 meses (CENSIA): Hexavalente 4.ª dosis (refuerzo) y SRP 2.ª dosis (para cohorte aplicable; confirmar en Cartilla Nacional). Influenza anual < 5 años.");
        else if (meses < 72) vacunas.push("Esquema 4 años (CENSIA): DPT refuerzo (4 años); Influenza anual en < 5 años; revisar si falta SRP 2.ª dosis a los 6 años en cohorte previa.");
        else vacunas.push("Escolar / adolescente: confirmar esquema completo (SRP 2.ª si pendiente en cohorte previa), Influenza anual si factor de riesgo, VPH en cohorte escolar CENSIA.");

        let hitos = "";
        if (meses < 2) hitos = "0–1 m: fija brevemente la mirada, responde a sonidos, tono flexor simétrico.";
        else if (meses < 4) hitos = "2–3 m: sonrisa social, sostén cefálico 45–90° en prono, seguimiento visual 180°.";
        else if (meses < 6) hitos = "4–5 m: sostén cefálico firme, rueda en cama, balbucea y toma objetos.";
        else if (meses < 9) hitos = "6–8 m: sedestación sin apoyo, transfiere objetos de una mano a otra, balbuceo silábico.";
        else if (meses < 12) hitos = "9–11 m: gateo o desplazamiento, pinza fina, 1–2 palabras con intención, entiende 'no'.";
        else if (meses < 18) hitos = "12–17 m: deambulación independiente, 3–6 palabras, señala lo que desea, obedece órdenes simples.";
        else if (meses < 24) hitos = "18–23 m: sube escaleras con apoyo, 10–25 palabras, juego simbólico inicial.";
        else if (meses < 36) hitos = "24–35 m: frases de 2 palabras, corre, patea pelota y apila torres.";
        else if (meses < 60) hitos = "36–59 m: oraciones de 3+ palabras, salta en un pie (4 años), control diurno de esfínteres.";
        else hitos = "≥ 5 años: lectoescritura/socialización escolar y agudeza visual/auditiva periódica.";

        const hayCritica = alarmas.some((x) => x.startsWith("⛔"));
        const nivel = hayCritica ? "danger" : alarmas.length ? "warn" : "ok";
        const etiqueta = hayCritica ? "⛔ Alarma pediátrica" : meses + " m · " + (meses < 12 ? "Lactante" : meses < 60 ? "Preescolar" : "Escolar");
        return { completo: true, meses, frecuencia, alimentacion, vacunas, hitos, alarmas, imcPed, nivel, etiqueta };
      }

      function calcNinoSano() {
        const r = evalNinoSano({
          meses: $("ns-edad-m").value,
          alim: $("ns-alim").value,
          pesoKg: $("ns-peso").value,
          tallaCm: $("ns-talla").value,
          miel: $("ns-miel").checked,
          bcgOk: $("ns-bcg-ok").checked,
          retrasoHito: $("ns-retraso-hito").checked,
          alarmaPed: $("ns-alarma-ped").checked
        });
        if (!r.completo) {
          $("ninosano-badge").textContent = "--";
          $("ninosano-badge").className = "badge";
          $("tile-ninosano-val").textContent = "--";
          $("tile-ninosano-val").className = "tile-val";
          $("ninosano-res").innerHTML = '<div class="alert warn">Captura la edad en meses (0–215) para consultar NOM-031, CENSIA e hitos del desarrollo.</div>';
          calcSummaries.ninosano = "";
          return;
        }
        $("ninosano-badge").textContent = r.etiqueta;
        $("ninosano-badge").className = "badge " + r.nivel;
        $("tile-ninosano-val").textContent = r.nivel === "danger" ? "⛔ Alarma" : r.meses + " m";
        $("tile-ninosano-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const blocks = [];
        r.alarmas.forEach((a) => {
          blocks.push('<div class="alert ' + (a.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(a) + "</div>");
        });
        const items = [
          "Control NOM-031: " + r.frecuencia,
          "Alimentación: " + r.alimentacion,
          "Vacunación CENSIA: " + r.vacunas.join(" "),
          "Neurodesarrollo: " + r.hitos
        ];
        if (r.imcPed !== null) {
          items.push("IMC calculado: " + r.imcPed + " kg/m² (percentilar con gráficas OMS P/E, T/E, P/T o IMC/edad según sexo).");
        }
        blocks.push('<div class="alert ok"><strong>Consulta de Niño sano (' + r.meses + ' meses):</strong><ul style="margin:6px 0 0 18px">' +
          items.map((x) => "<li>" + escapeHtml(x) + "</li>").join("") + "</ul></div>");
        $("ninosano-res").innerHTML = blocks.join("");
        calcSummaries.ninosano = "Niño sano (" + r.meses + " meses): " + r.alarmas.concat(items).join(" | ");
      }

      document.querySelectorAll("#calc-prenatal .matinf-in").forEach((e) => { e.addEventListener("input", calcPrenatal); e.addEventListener("change", calcPrenatal); });
      document.querySelectorAll("#calc-ninosano .matinf-in").forEach((e) => { e.addEventListener("input", calcNinoSano); e.addEventListener("change", calcNinoSano); });

      [["btn-prenatal-note", "prenatal", "Captura semanas de gestación o FUM en Control prenatal."],
       ["btn-ninosano-note", "ninosano", "Captura la edad en meses en Niño sano."]
      ].forEach(([btnId, key, emptyMsg]) => {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast(emptyMsg); return; }
          appendToNota(calcSummaries[key]);
        });
      });

      $("btn-prenatal-clear").addEventListener("click", () => {
        ["pn-sdg", "pn-fum", "pn-tas", "pn-tad", "pn-consultas", "pn-fcf", "pn-tamiz-glc"].forEach((id) => { $(id).value = ""; });
        ["pn-aas-riesgo", "pn-rh-neg", "pn-coombs-pos", "pn-alarma-ht", "pn-alarma-sangrado", "pn-alarma-mov"].forEach((id) => { $(id).checked = false; });
        calcPrenatal();
      });
      $("btn-ninosano-clear").addEventListener("click", () => {
        ["ns-edad-m", "ns-alim", "ns-peso", "ns-talla"].forEach((id) => { $(id).value = ""; });
        ["ns-miel", "ns-bcg-ok", "ns-retraso-hito", "ns-alarma-ped"].forEach((id) => { $(id).checked = false; });
        calcNinoSano();
      });
      calcPrenatal();
      calcNinoSano();''',
    )

    # 5) JUMP_ITEMS
    s = rep(
        s,
        '''        { lbl: "Planificación familiar · Criterios OMS MEC / NOM-005", tag: "Prevención", fn: () => { switchTab("tab-calc"); switchCalcPanel("planfam"); } },
        { lbl: "NEWS2 (Deterioro Clínico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("news2"); } },''',
        '''        { lbl: "Planificación familiar · Criterios OMS MEC / NOM-005", tag: "Prevención", fn: () => { switchTab("tab-calc"); switchCalcPanel("planfam"); } },
        { lbl: "Control prenatal · NOM-007, AAS preeclampsia, Rh y CTOG", tag: "Materno-infantil", fn: () => { switchTab("tab-calc"); switchCalcPanel("prenatal"); } },
        { lbl: "Niño sano · NOM-031, vacunación CENSIA e hitos del desarrollo", tag: "Materno-infantil", fn: () => { switchTab("tab-calc"); switchCalcPanel("ninosano"); } },
        { lbl: "NEWS2 (Deterioro Clínico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("news2"); } },''',
    )

    # 6) 5 pruebas determinísticas en runSelfTest (134 -> 139)
    s = rep(
        s,
        '''              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=mg&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }]
        ];''',
        '''              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=mg&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.10 Materno-infantil: subnav #matinf-subnav con 2 tarjetas (Control prenatal y Niño sano) y entradas en JUMP_ITEMS", () => {
            const b = [...document.querySelectorAll("#matinf-subnav button")].map((x) => x.dataset.calc);
            return b.length === 2 && b[0] === "prenatal" && b[1] === "ninosano" && !!$("calc-prenatal") && !!$("calc-ninosano") && JUMP_ITEMS.some((x) => /Control prenatal/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Niño sano/.test(x.lbl));
          }],
          ["v1.10 Control prenatal NOM-007: AAS 150 mg/noche 12–36 SDG, Rh negativo anti-D 28–32 SDG y ventana CTOG 24–28 SDG", () => {
            const r = evalPrenatal({ sdg: 25, tas: 115, tad: 72, rhNeg: true, coombsPos: false, aasRiesgo: true, tamizGlc: "pendiente" });
            const txt = r.conducta.concat(r.estudios).join(" ");
            return r.completo && r.trimestre === 2 && /150 mg/.test(txt) && /anti-D/.test(txt) && /CTOG 75 g/.test(txt);
          }],
          ["v1.10 Control prenatal candados: TA ≥ 160/110 activa urgencia obstétrica y Coombs positivo bloquea anti-D", () => {
            const r = evalPrenatal({ sdg: 32, tas: 164, tad: 112, rhNeg: true, coombsPos: true, alarmaHt: true });
            const txt = r.alarmas.join(" ");
            return r.urgent && r.nivel === "danger" && /160\\/110/.test(txt) && /NO administrar inmunoglobulina anti-D/.test(txt);
          }],
          ["v1.10 Niño sano NOM-031 / CENSIA: lactante 2 meses recibe Hexavalente + Rotavirus (< 15 sem) + Neumococo y < 6 m exige LME", () => {
            const r = evalNinoSano({ meses: 2, alim: "lme", bcgOk: true });
            const v = r.vacunas.join(" ");
            return r.completo && r.nivel === "ok" && /Hexavalente/.test(v) && /Rotavirus/.test(v) && /15 semanas/.test(v) && /LME/.test(r.alimentacion);
          }],
          ["v1.10 Niño sano candado botulismo: miel en lactante < 12 meses activa alerta roja inmediata", () => {
            const r = evalNinoSano({ meses: 8, miel: true, alim: "complementaria" });
            return r.completo && r.nivel === "danger" && r.alarmas.some((a) => /botulismo infantil/.test(a));
          }]
        ];''',
    )

    MG_HTML.write_text(s.replace("\n", nl), encoding="utf-8")

    # Service Worker sw.js
    raw_sw = MG_SW.read_text(encoding="utf-8")
    nl_sw = "\r\n" if "\r\n" in raw_sw else "\n"
    sw = raw_sw.replace("\r\n", "\n")
    sw = rep(sw, "// sw.js — Service Worker Offline-First para MG Assist v1.9", "// sw.js — Service Worker Offline-First para MG Assist v1.10")
    sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.9";', 'const CACHE_NAME = "mg-assist-v1.10";')
    MG_SW.write_text(sw.replace("\n", nl_sw), encoding="utf-8")
    print("✓ Patch MG Assist v1.10 aplicado (index.html + sw.js).")


if __name__ == "__main__":
    main()
