# -*- coding: utf-8 -*-
"""Parche MG Assist v1.12 — Protocolos ambulatorios clave (Obesidad NOM-008, Adulto mayor STEADI/Beers, Respiratorio ambulatorio)."""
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
        '       MG Assist v1.11 · Tema "Base44" (Núcleo Resident Assist)',
        '       MG Assist v1.12 · Tema "Base44" (Núcleo Resident Assist)',
    )
    s = rep(
        s,
        '<h1>MG Assist <span class="spec-pill">MG · v1.11</span></h1>',
        '<h1>MG Assist <span class="spec-pill">MG · v1.12</span></h1>',
    )
    s = rep(
        s,
        '<strong>MG Assist v1.11</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>',
        '<strong>MG Assist v1.12</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>',
    )
    s = rep(
        s,
        '<div class="modal-head"><h3 id="cfg-title">Ajustes · MG Assist v1.11</h3><button type="button" class="icon-round" id="btn-close-settings" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>',
        '<div class="modal-head"><h3 id="cfg-title">Ajustes · MG Assist v1.12</h3><button type="button" class="icon-round" id="btn-close-settings" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>',
    )
    s = rep(
        s,
        '        <h4>Autodiagnóstico determinístico (143 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (143)</button>',
        '        <h4>Autodiagnóstico determinístico (148 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (148)</button>',
    )
    s = rep(
        s,
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.11", prefix: "ra_v1_" };',
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.12", prefix: "ra_v1_" };',
    )

    # 1) Subnav #amb-subnav
    s = rep(
        s,
        r'''        <div class="tile-grid no-print" id="docs-subnav">
          <button type="button" class="tile" data-calc="docclin" data-mod="calc-docclin">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-file"/></svg></span><span class="tile-val" id="tile-docclin-val">--</span></div>
            <span class="tile-title">Documentos clínicos</span><span class="tile-sub">Certificado · Constancia · Incapacidad · Referencia</span>
          </button>
        </div>

        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->''',
        r'''        <div class="tile-grid no-print" id="docs-subnav">
          <button type="button" class="tile" data-calc="docclin" data-mod="calc-docclin">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-file"/></svg></span><span class="tile-val" id="tile-docclin-val">--</span></div>
            <span class="tile-title">Documentos clínicos</span><span class="tile-sub">Certificado · Constancia · Incapacidad · Referencia</span>
          </button>
        </div>

        <div class="section-hdr no-print" style="margin-top:20px">
          <h2>Protocolos ambulatorios clave (3)</h2>
        </div>
        <div class="tile-grid no-print" id="amb-subnav">
          <button type="button" class="tile" data-calc="obesidad" data-mod="calc-obesidad">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-activity"/></svg></span><span class="tile-val" id="tile-obesidad-val">--</span></div>
            <span class="tile-title">Obesidad y síndrome metabólico</span><span class="tile-sub">NOM-008 · cintura IDF · metas</span>
          </button>
          <button type="button" class="tile" data-calc="amcaidas" data-mod="calc-amcaidas">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-shield"/></svg></span><span class="tile-val" id="tile-amcaidas-val">--</span></div>
            <span class="tile-title">Adulto mayor</span><span class="tile-sub">Caídas STEADI · Beers 2023</span>
          </button>
          <button type="button" class="tile" data-calc="respamb" data-mod="calc-respamb">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-siren"/></svg></span><span class="tile-val" id="tile-respamb-val">--</span></div>
            <span class="tile-title">Respiratorio ambulatorio</span><span class="tile-sub">IRA · Influenza · Asma · EPOC</span>
          </button>
        </div>

        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->''',
    )

    # 2) Paneles HTML #calc-obesidad, #calc-amcaidas, #calc-respamb
    s = rep(
        s,
        r'''            <div class="ref-text">NOM-004-SSA3-2012 §9 (Hoja de referencia/contrarreferencia) · LGS Art. 388 (certificados médicos solo tras exploración presencial) · Cláusula IMSS/ISSSTE: la incapacidad oficial es facultad exclusiva de la institución de seguridad social.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =========================================================
         TAB 2: URGENCIAS & PRIMER CONTACTO (8 ESCALAS)''',
        r'''            <div class="ref-text">NOM-004-SSA3-2012 §9 (Hoja de referencia/contrarreferencia) · LGS Art. 388 (certificados médicos solo tras exploración presencial) · Cláusula IMSS/ISSSTE: la incapacidad oficial es facultad exclusiva de la institución de seguridad social.</div>
          </div>
        </div>

        <!-- 23. PROTOCOLO AMBULATORIO · OBESIDAD Y SÍNDROME METABÓLICO (v1.12) -->
        <div id="calc-obesidad" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-activity"/></svg>Obesidad y síndrome metabólico (NOM-008)</h3><span class="badge" id="obesidad-badge">--</span></div>
            <div class="inset">
              <div class="grid-2">
                <label class="field">Peso (kg)<input type="number" class="amb-in" id="ob-peso" inputmode="decimal" min="25" max="300" step="0.1" placeholder="82" /></label>
                <label class="field">Talla (cm)<input type="number" class="amb-in" id="ob-talla" inputmode="decimal" min="100" max="230" step="0.5" placeholder="165" /></label>
                <label class="field">Sexo biológico<span class="select-wrap"><select class="amb-in" id="ob-sexo"><option value="">Elegir...</option><option value="F">Femenino</option><option value="M">Masculino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
                <label class="field">Perímetro de cintura (cm · opcional)<input type="number" class="amb-in" id="ob-cintura" inputmode="decimal" min="45" max="200" step="0.5" placeholder="94" /></label>
              </div>
              <div class="mini-label" style="margin-top:10px">Comorbilidades metabólicas asociadas</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="amb-in" id="ob-hta" /> Hipertensión arterial</label>
                <label class="check-pill"><input type="checkbox" class="amb-in" id="ob-dm2" /> Prediabetes / Diabetes tipo 2</label>
                <label class="check-pill"><input type="checkbox" class="amb-in" id="ob-dislip" /> Dislipidemia (TG ≥ 150 / HDL bajo)</label>
              </div>
            </div>
            <div id="obesidad-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-obesidad-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-obesidad-clear">Limpiar</button>
            </div>
            <div class="ref-text">NOM-008-SSA3-2017 (sobrepeso y obesidad; ajuste talla baja &lt; 1.50 m mujer / &lt; 1.60 m hombre) · Cintura de riesgo IDF/ALAD/SSA (≥ 80 cm M / ≥ 90 cm H). Farmacoterapia coadyuvante y abasto sectorial: POR PRECISAR.</div>
          </div>
        </div>

        <!-- 24. PROTOCOLO AMBULATORIO · ADULTO MAYOR CAÍDAS STEADI + POLIFARMACIA BEERS (v1.12) -->
        <div id="calc-amcaidas" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-shield"/></svg>Adulto mayor: Caídas (STEADI) y Polifarmacia (Beers 2023)</h3><span class="badge" id="amcaidas-badge">--</span></div>
            <div class="inset">
              <div class="grid-3">
                <label class="field">Edad (años)<input type="number" class="amb-in" id="am-edad" inputmode="numeric" min="60" max="115" placeholder="72" /></label>
                <label class="field">Caídas último año<input type="number" class="amb-in" id="am-caidas" inputmode="numeric" min="0" max="30" placeholder="0" /></label>
                <label class="field">Fármacos sistémicos<input type="number" class="amb-in" id="am-meds-num" inputmode="numeric" min="0" max="30" placeholder="4" /></label>
              </div>
              <div class="mini-label" style="margin-top:10px">Tamizaje STEADI y alertas de medicación (Beers 2023 / interacciones)</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="amb-in" id="am-inestable" /> Inestabilidad de la marcha o al levantarse</label>
                <label class="check-pill"><input type="checkbox" class="amb-in" id="am-miedo" /> Miedo a caer / déficit visual / ortostatismo</label>
                <label class="check-pill"><input type="checkbox" class="amb-in" id="am-benzo" /> Benzodiacepina, hipnótico Z, anticolinérgico o metocarbamol</label>
                <label class="check-pill"><input type="checkbox" class="amb-in" id="am-sulfonil" /> Sulfonilurea de larga duración (glibenclamida) u opioide</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="amb-in" id="am-triple" /> Triple Whammy (IECA/ARA-II + Diurético + AINE)</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="amb-in" id="am-nitrato-pde5" /> Nitrato orgánico + inhibidor PDE5 (sildenafil/tadalafil)</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="amb-in" id="am-doble-aco" /> Doble anticoagulación o anticoagulante + doble antiagregación</label>
              </div>
            </div>
            <div id="amcaidas-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-amcaidas-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-amcaidas-clear">Limpiar</button>
            </div>
            <div class="ref-text">CDC STEADI (tamizaje anual de caídas) · AGS Beers Criteria 2023 (≥ 65 años) · Candados de prescripción: Triple Whammy, Nitrato + PDE5 y doble anticoagulación.</div>
          </div>
        </div>

        <!-- 25. PROTOCOLO AMBULATORIO · RESPIRATORIO AMBULATORIO (v1.12) -->
        <div id="calc-respamb" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-siren"/></svg>Respiratorio ambulatorio (IRA · Influenza · Asma · EPOC)</h3><span class="badge" id="respamb-badge">--</span></div>
            <div class="inset">
              <label class="field">Cuadro respiratorio ambulatorio
                <span class="select-wrap"><select class="amb-in" id="ra-cuadro"><option value="ira">IRA / Faringoamigdalitis / Bronquitis aguda</option><option value="influenza">Sospecha de Influenza / síndrome gripal</option><option value="asma">Asma (control o exacerbación leve)</option><option value="epoc">EPOC (seguimiento GOLD o exacerbación leve)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
              </label>
              <div class="grid-3" style="margin-top:10px">
                <label class="field">SpO₂ (% aire amb.)<input type="number" class="amb-in" id="ra-spo2" inputmode="numeric" min="50" max="100" placeholder="96" /></label>
                <label class="field">FR (rpm)<input type="number" class="amb-in" id="ra-fr" inputmode="numeric" min="8" max="60" placeholder="18" /></label>
                <label class="field">TAS (mmHg · opc.)<input type="number" class="amb-in" id="ra-tas" inputmode="numeric" min="50" max="260" placeholder="120" /></label>
              </div>
              <div class="mini-label" style="margin-top:10px">Contexto y datos de alarma respiratoria</div>
              <div class="checks">
                <label class="check-pill"><input type="checkbox" class="amb-in" id="ra-epoc-conocido" /> EPOC retenedor crónico (umbral SpO₂ &lt; 88 %)</label>
                <label class="check-pill"><input type="checkbox" class="amb-in" id="ra-riesgo-compl" /> Riesgo alto de complicaciones (≥ 65 a, embarazo, crónica)</label>
                <label class="check-pill danger-pill"><input type="checkbox" class="amb-in" id="ra-alarma-neuro" /> Cianosis, tiraje, confusión o imposibilidad de hablar frases</label>
              </div>
            </div>
            <div id="respamb-res"></div>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-respamb-note"><svg class="ic"><use href="#i-clip"/></svg>Agregar a Nota clínica</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-respamb-clear">Limpiar</button>
            </div>
            <div class="ref-text">Candado de referencia a Urgencias: SpO₂ &lt; 92 % (EPOC &lt; 88 %), FR ≥ 30 rpm o datos de falla respiratoria · GINA / GOLD / lineamientos Influenza: abasto sectorial exacto de fármacos POR PRECISAR.</div>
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
        'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #matinf-subnav button, #docs-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
        'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #matinf-subnav button, #docs-subnav button, #amb-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    )

    # 4) Evaluadores puros y UI tras calcDocClinico()
    s = rep(
        s,
        '''      calcDocClinico();

      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS''',
        r'''      calcDocClinico();

      /* =======================================================
         PROTOCOLOS AMBULATORIOS CLAVE (v1.12)
         Obesidad NOM-008 · Adulto mayor STEADI/Beers · Respiratorio ambulatorio
      ======================================================= */
      function evalObesidad(input) {
        const d = input || {};
        const peso = Number(d.pesoKg), talla = Number(d.tallaCm);
        if (!(peso >= 25 && talla >= 100)) {
          return { completo: false, nivel: "warn", etiqueta: "--", imc: null, metas: [], alertas: [] };
        }
        const imc = Math.round((peso / Math.pow(talla / 100, 2)) * 10) / 10;
        const sexo = d.sexo || "";
        const cintura = d.cinturaCm === "" || d.cinturaCm == null ? null : Number(d.cinturaCm);
        const estaturaBaja = (sexo === "F" && talla < 150) || (sexo === "M" && talla < 160);
        const cinturaRiesgo = cintura !== null && ((sexo === "F" && cintura >= 80) || (sexo === "M" && cintura >= 90) || (!sexo && cintura >= 90));

        let clasificacion = "Normopeso";
        let nivel = "ok";
        if (imc < 18.5) { clasificacion = "Bajo peso"; nivel = "warn"; }
        else if (estaturaBaja) {
          if (imc >= 25) { clasificacion = "Obesidad (criterio NOM-008 estatura baja ≥ 25)"; nivel = "danger"; }
          else if (imc >= 23) { clasificacion = "Sobrepeso (criterio NOM-008 estatura baja ≥ 23)"; nivel = "warn"; }
        } else {
          if (imc >= 40) { clasificacion = "Obesidad grado III"; nivel = "danger"; }
          else if (imc >= 35) { clasificacion = "Obesidad grado II"; nivel = "danger"; }
          else if (imc >= 30) { clasificacion = "Obesidad grado I"; nivel = "warn"; }
          else if (imc >= 25) { clasificacion = "Sobrepeso"; nivel = "warn"; }
        }

        const metas = [];
        const alertas = [];
        const comps = (cinturaRiesgo ? 1 : 0) + (d.hta ? 1 : 0) + (d.dm2 ? 1 : 0) + (d.dislip ? 1 : 0);
        if (cinturaRiesgo) {
          alertas.push("⚠️ Obesidad abdominal (cintura " + cintura + " cm · umbral IDF/SSA " + (sexo === "F" ? "≥ 80 cm M" : "≥ 90 cm H") + "): mayor riesgo cardiometabólico y resistencia a la insulina.");
        }
        if (comps >= 2) {
          metas.push("Tamizaje de síndrome metabólico: glucosa en ayuno/HbA1c, perfil de lípidos completo, toma seriada de TA, PFH/MASLD y cálculo de riesgo cardiovascular.");
        }
        if (imc >= 23) {
          metas.push("Meta ponderal inicial: pérdida gradual de 5–10 % en 6 meses (déficit ~500 kcal/día, alimentación saludable, ≥ 150 min/semana de ejercicio aeróbico + fuerza 2 días/sem y apoyo conductual NOM-008).");
        } else {
          metas.push("Mantener alimentación equilibrada y actividad física regular; reevaluación anual de antropometría.");
        }
        if (imc >= 30 || (estaturaBaja && imc >= 25) || (imc >= 27 && (d.hta || d.dm2 || d.dislip))) {
          metas.push("Criterio potencial de farmacoterapia coadyuvante de obesidad (orlistat / agonistas GLP-1 según perfil clínico y abasto institucional — esquema y cobertura sectorial: POR PRECISAR). Evitar anorexigénicos sin control estricto y nunca en embarazo.");
        }
        if (imc >= 40 || (imc >= 35 && (d.hta || d.dm2 || d.dislip))) {
          metas.push("Valorar envío a clínica multidisciplinaria de obesidad / cirugía bariátrica (NOM-008-SSA3-2017) si falla manejo médico estructurado.");
        }
        return { completo: true, imc, clasificacion, estaturaBaja, cinturaRiesgo, nivel, etiqueta: "IMC " + imc, metas, alertas };
      }

      function calcObesidad() {
        const r = evalObesidad({
          pesoKg: $("ob-peso").value,
          tallaCm: $("ob-talla").value,
          sexo: $("ob-sexo").value,
          cinturaCm: $("ob-cintura").value,
          hta: $("ob-hta").checked,
          dm2: $("ob-dm2").checked,
          dislip: $("ob-dislip").checked
        });
        if (!r.completo) {
          $("obesidad-badge").textContent = "--";
          $("obesidad-badge").className = "badge";
          $("tile-obesidad-val").textContent = "--";
          $("tile-obesidad-val").className = "tile-val";
          $("obesidad-res").innerHTML = '<div class="alert warn">Captura peso y talla para evaluar IMC (NOM-008), riesgo abdominal y metas.</div>';
          calcSummaries.obesidad = "";
          return;
        }
        $("obesidad-badge").textContent = r.etiqueta + " · " + r.clasificacion.split(" (")[0];
        $("obesidad-badge").className = "badge " + r.nivel;
        $("tile-obesidad-val").textContent = String(r.imc);
        $("tile-obesidad-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const blocks = ['<div class="alert ' + r.nivel + '"><strong>' + escapeHtml(r.clasificacion) + "</strong> (IMC " + r.imc + " kg/m²)</div>"];
        r.alertas.forEach((a) => blocks.push('<div class="alert warn">' + escapeHtml(a) + "</div>"));
        blocks.push('<div class="alert ok"><strong>Plan integral NOM-008:</strong><ul style="margin:6px 0 0 18px">' + r.metas.map((m) => "<li>" + escapeHtml(m) + "</li>").join("") + "</ul></div>");
        $("obesidad-res").innerHTML = blocks.join("");
        calcSummaries.obesidad = "Obesidad / Síndrome metabólico (IMC " + r.imc + ", " + r.clasificacion + "): " + r.alertas.concat(r.metas).join(" | ");
      }

      function evalAdultoMayor(input) {
        const d = input || {};
        const hasAnyCheck = !!(d.inestable || d.miedo || d.benzo || d.sulfonil || d.triple || d.nitratoPde5 || d.dobleAco);
        const edad = d.edad === "" || d.edad == null ? null : Number(d.edad);
        const caidas = d.caidas === "" || d.caidas == null ? 0 : Number(d.caidas);
        const medsNum = d.medsNum === "" || d.medsNum == null ? 0 : Number(d.medsNum);
        if (edad === null && d.caidas === "" && d.medsNum === "" && !hasAnyCheck) {
          return { completo: false, nivel: "warn", etiqueta: "--", riesgoCaidas: "--", polifarmacia: false, alertasRojas: [], acciones: [] };
        }

        const alertasRojas = [];
        const acciones = [];

        if (d.nitratoPde5) {
          alertasRojas.push("⛔ CONTRAINDICACIÓN ABSOLUTA (Nitrato + inhibidor PDE5): riesgo de hipotensión severa refractaria. Suspender combinación de inmediato.");
        }
        if (d.dobleAco) {
          alertasRojas.push("⛔ DOBLE ANTICOAGULACIÓN / ANTICOAGULANTE + DOBLE ANTIAGREGACIÓN: riesgo alto de sangrado mayor. Reconciliar esquema y valorar ajuste urgente con Cardiología/Hematología.");
        }
        if (d.triple) {
          alertasRojas.push("⛔ TRIPLE WHAMMY (IECA/ARA-II + Diurético + AINE): riesgo elevado de lesión renal aguda e hipercalemia. Suspender AINE, hidratar y solicitar creatinina + K+.");
        }

        const altoRiesgoCaidas = caidas >= 2 || (caidas >= 1 && (d.inestable || d.miedo)) || (d.inestable && d.miedo);
        const riesgoCaidas = altoRiesgoCaidas ? "Alto (STEADI positivo)" : (caidas === 1 || d.inestable || d.miedo) ? "Moderado" : "Bajo";
        if (altoRiesgoCaidas) {
          acciones.push("⚠️ Alto riesgo de caídas (STEADI): aplicar prueba Timed Up & Go (TUG ≥ 12 s), revisar ortostatismo (TA sentado vs bipedestación), agudeza visual, calzado/barras en domicilio, fuerza/equilibrio y deprescribir fármacos inductores de caídas.");
        } else if (riesgoCaidas === "Moderado") {
          acciones.push("Riesgo moderado de caídas (STEADI): evaluar marcha/equilibrio (TUG) y medidas preventivas en hogar.");
        } else {
          acciones.push("Tamizaje STEADI sin alto riesgo de caídas actual; reevaluar anualmente.");
        }

        const polifarmacia = medsNum >= 5;
        if (medsNum >= 10) {
          acciones.push("⚠️ Hiperpolifarmacia (" + medsNum + " fármacos): conciliación medicamentosa prioritaria (criterios STOPP/START) para retirar duplicidades o fármacos sin beneficio clínico vigente.");
        } else if (polifarmacia) {
          acciones.push("⚠️ Polifarmacia (" + medsNum + " fármacos ≥ 5): revisar adherencia, cascadas de prescripción y función renal en cada visita.");
        }

        if (d.benzo) {
          acciones.push("⚠️ Criterios Beers 2023 (≥ 65 años): evitar benzodiacepinas, hipnóticos Z, anticolinérgicos y relajantes musculares (ej. metocarbamol) por riesgo de sedación, delirio, caídas y fractura de cadera; iniciar retiro gradual si uso crónico.");
        }
        if (d.sulfonil) {
          acciones.push("⚠️ Criterios Beers 2023: evitar sulfonilureas de acción prolongada (glibenclamida) por hipoglucemia grave y usar opioides solo en mínimo tiempo/dosis efectiva con laxante profiláctico.");
        }

        const nivel = alertasRojas.length ? "danger" : (altoRiesgoCaidas || polifarmacia || d.benzo || d.sulfonil) ? "warn" : "ok";
        const etiqueta = alertasRojas.length ? "⛔ Interacción crítica" : "Caídas: " + (altoRiesgoCaidas ? "Alto" : riesgoCaidas);
        return { completo: true, nivel, etiqueta, riesgoCaidas, polifarmacia, alertasRojas, acciones };
      }

      function calcAdultoMayor() {
        const r = evalAdultoMayor({
          edad: $("am-edad").value,
          caidas: $("am-caidas").value,
          medsNum: $("am-meds-num").value,
          inestable: $("am-inestable").checked,
          miedo: $("am-miedo").checked,
          benzo: $("am-benzo").checked,
          sulfonil: $("am-sulfonil").checked,
          triple: $("am-triple").checked,
          nitratoPde5: $("am-nitrato-pde5").checked,
          dobleAco: $("am-doble-aco").checked
        });
        if (!r.completo) {
          $("amcaidas-badge").textContent = "--";
          $("amcaidas-badge").className = "badge";
          $("tile-amcaidas-val").textContent = "--";
          $("tile-amcaidas-val").className = "tile-val";
          $("amcaidas-res").innerHTML = '<div class="alert warn">Captura edad, número de caídas o fármacos para evaluar STEADI, polifarmacia e interacciones Beers 2023.</div>';
          calcSummaries.amcaidas = "";
          return;
        }
        $("amcaidas-badge").textContent = r.etiqueta;
        $("amcaidas-badge").className = "badge " + r.nivel;
        $("tile-amcaidas-val").textContent = r.alertasRojas.length ? "⛔ Crítica" : r.riesgoCaidas.split(" ")[0];
        $("tile-amcaidas-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const blocks = [];
        r.alertasRojas.forEach((a) => blocks.push('<div class="alert danger">' + escapeHtml(a) + "</div>"));
        blocks.push('<div class="alert ' + (r.nivel === "danger" ? "warn" : r.nivel) + '"><strong>Valoración geriátrica rápida:</strong><ul style="margin:6px 0 0 18px">' + r.acciones.map((x) => "<li>" + escapeHtml(x) + "</li>").join("") + "</ul></div>");
        $("amcaidas-res").innerHTML = blocks.join("");
        calcSummaries.amcaidas = "Adulto mayor (" + r.etiqueta + "): " + r.alertasRojas.concat(r.acciones).join(" | ");
      }

      function evalRespAmb(input) {
        const d = input || {};
        const cuadro = d.cuadro || "ira";
        const spo2 = d.spo2 === "" || d.spo2 == null ? null : Number(d.spo2);
        const fr = d.fr === "" || d.fr == null ? null : Number(d.fr);
        const tas = d.tas === "" || d.tas == null ? null : Number(d.tas);
        if (spo2 === null && fr === null && tas === null && !d.alarmaNeuro) {
          return { completo: false, nivel: "warn", etiqueta: "--", urgencia: false, alarmas: [], manejo: [] };
        }

        const umbralSpo2 = (d.epocConocido || cuadro === "epoc") && d.epocConocido ? 88 : 92;
        const alarmas = [];
        const manejo = [];

        if (spo2 !== null && spo2 < umbralSpo2) {
          alarmas.push("⛔ HIPOXEMIA (SpO₂ " + spo2 + " % < " + umbralSpo2 + " %): criterio de referencia INMEDIATA a Urgencias / 2.º nivel (oxígeno suplementario controlado).");
        }
        if (fr !== null && fr >= 30) {
          alarmas.push("⛔ TAQUIPNEA GRAVE (FR " + fr + " rpm ≥ 30 rpm): riesgo de falla respiratoria / neumonía grave (CURB-65). Enviar a Urgencias.");
        }
        if (tas !== null && tas < 90) {
          alarmas.push("⛔ HIPOTENSIÓN ARTERIAL (TAS " + tas + " mmHg < 90 mmHg): descartar sepsis o choque; envío INMEDIATO a Urgencias.");
        }
        if (d.alarmaNeuro) {
          alarmas.push("⛔ DATOS DE DIFICULTAD RESPIRATORIA GRAVE (cianosis, tiraje, confusión o incapacidad de hablar frases): envío URGENTE a 2.º nivel.");
        }

        if (cuadro === "ira") {
          manejo.push("IRA / bronquitis aguda: etiología viral predominante; manejo sintomático e hidratación. NO prescribir antibiótico de rutina en bronquitis aguda no complicada; aplicar Centor/McIsaac en faringoamigdalitis o CURB-65 si sospecha neumonía.");
        } else if (cuadro === "influenza") {
          manejo.push("Sospecha de Influenza: aislamiento respiratorio, hidratación y control térmico. En pacientes de alto riesgo o progresión clínica (idealmente ≤ 48 h del inicio) valorar antiviral inhibidor de neuraminidasa (oseltamivir; criterios exactos y abasto sectorial: POR PRECISAR).");
        } else if (cuadro === "asma") {
          manejo.push("Asma ambulatorio (GINA): evitar monoterapia con SABA aislado sin corticosteroide inhalado (ICS); preferir terapia antiinflamatoria con ICS-formoterol o ICS diario + SABA según disponibilidad (presentaciones exactas en unidad: POR PRECISAR). Verificar técnica inhalatoria y plan de acción.");
        } else {
          manejo.push("EPOC ambulatorio (GOLD): cesación tabáquica (5A), vacunación (Influenza/Neumococo/COVID/Tdpa) y broncodilatador de acción prolongada (LABA/LAMA; presentaciones exactas: POR PRECISAR). En exacerbación sin falla respiratoria valorar broncodilatador de rescate, ciclo corto de prednisona y antibiótico solo si cumple criterios de Anthonisen (abasto/esquema local: POR PRECISAR).");
        }
        if (d.riesgoCompl) {
          manejo.push("Paciente con factores de alto riesgo: vigilancia estrecha a las 24–48 h y educación explícita de datos de alarma (SpO₂ baja, disnea progresiva o fiebre persistente).");
        }

        const urgencia = alarmas.length > 0;
        const nivel = urgencia ? "danger" : d.riesgoCompl ? "warn" : "ok";
        const etiqueta = urgencia ? "⛔ Enviar a Urgencias" : "Manejo ambulatorio";
        return { completo: true, cuadro, umbralSpo2, urgencia, nivel, etiqueta, alarmas, manejo };
      }

      function calcRespAmb() {
        const r = evalRespAmb({
          cuadro: $("ra-cuadro").value,
          spo2: $("ra-spo2").value,
          fr: $("ra-fr").value,
          tas: $("ra-tas").value,
          epocConocido: $("ra-epoc-conocido").checked,
          riesgoCompl: $("ra-riesgo-compl").checked,
          alarmaNeuro: $("ra-alarma-neuro").checked
        });
        if (!r.completo) {
          $("respamb-badge").textContent = "--";
          $("respamb-badge").className = "badge";
          $("tile-respamb-val").textContent = "--";
          $("tile-respamb-val").className = "tile-val";
          $("respamb-res").innerHTML = '<div class="alert warn">Captura al menos SpO₂ o frecuencia respiratoria para evaluar candados rojos y conducta ambulatoria.</div>';
          calcSummaries.respamb = "";
          return;
        }
        $("respamb-badge").textContent = r.etiqueta;
        $("respamb-badge").className = "badge " + r.nivel;
        $("tile-respamb-val").textContent = r.urgencia ? "⛔ Urg." : ($("ra-spo2").value ? $("ra-spo2").value + "%" : "Amb.");
        $("tile-respamb-val").className = "tile-val" + (r.nivel === "danger" ? " lvl-danger" : r.nivel === "warn" ? " lvl-warn" : "");
        const blocks = [];
        r.alarmas.forEach((a) => blocks.push('<div class="alert danger">' + escapeHtml(a) + "</div>"));
        blocks.push('<div class="alert ' + (r.urgencia ? "warn" : "ok") + '"><strong>Conducta respiratoria (' + escapeHtml(r.cuadro.toUpperCase()) + '):</strong><ul style="margin:6px 0 0 18px">' + r.manejo.map((x) => "<li>" + escapeHtml(x) + "</li>").join("") + "</ul></div>");
        $("respamb-res").innerHTML = blocks.join("");
        calcSummaries.respamb = "Respiratorio ambulatorio (" + r.etiqueta + "): " + r.alarmas.concat(r.manejo).join(" | ");
      }

      document.querySelectorAll("#calc-obesidad .amb-in").forEach((e) => { e.addEventListener("input", calcObesidad); e.addEventListener("change", calcObesidad); });
      document.querySelectorAll("#calc-amcaidas .amb-in").forEach((e) => { e.addEventListener("input", calcAdultoMayor); e.addEventListener("change", calcAdultoMayor); });
      document.querySelectorAll("#calc-respamb .amb-in").forEach((e) => { e.addEventListener("input", calcRespAmb); e.addEventListener("change", calcRespAmb); });

      [["btn-obesidad-note", "obesidad", "Captura peso y talla en Obesidad."],
       ["btn-amcaidas-note", "amcaidas", "Captura datos en Adulto mayor."],
       ["btn-respamb-note", "respamb", "Captura SpO₂ o FR en Respiratorio ambulatorio."]
      ].forEach(([btnId, key, emptyMsg]) => {
        $(btnId).addEventListener("click", () => {
          if (!calcSummaries[key]) { showToast(emptyMsg); return; }
          appendToNota(calcSummaries[key]);
        });
      });

      $("btn-obesidad-clear").addEventListener("click", () => {
        ["ob-peso", "ob-talla", "ob-sexo", "ob-cintura"].forEach((id) => { $(id).value = ""; });
        ["ob-hta", "ob-dm2", "ob-dislip"].forEach((id) => { $(id).checked = false; });
        calcObesidad();
      });
      $("btn-amcaidas-clear").addEventListener("click", () => {
        ["am-edad", "am-caidas", "am-meds-num"].forEach((id) => { $(id).value = ""; });
        ["am-inestable", "am-miedo", "am-benzo", "am-sulfonil", "am-triple", "am-nitrato-pde5", "am-doble-aco"].forEach((id) => { $(id).checked = false; });
        calcAdultoMayor();
      });
      $("btn-respamb-clear").addEventListener("click", () => {
        ["ra-spo2", "ra-fr", "ra-tas"].forEach((id) => { $(id).value = ""; });
        ["ra-epoc-conocido", "ra-riesgo-compl", "ra-alarma-neuro"].forEach((id) => { $(id).checked = false; });
        calcRespAmb();
      });
      calcObesidad();
      calcAdultoMayor();
      calcRespAmb();

      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS''',
    )

    # 5) JUMP_ITEMS
    s = rep(
        s,
        r'''        { lbl: "Documentos clínicos · Certificado, constancia, incapacidad y referencia NOM-004", tag: "Documentos", fn: () => { switchTab("tab-calc"); switchCalcPanel("docclin"); } },
        { lbl: "NEWS2 (Deterioro Clínico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("news2"); } },''',
        r'''        { lbl: "Documentos clínicos · Certificado, constancia, incapacidad y referencia NOM-004", tag: "Documentos", fn: () => { switchTab("tab-calc"); switchCalcPanel("docclin"); } },
        { lbl: "Obesidad y síndrome metabólico · NOM-008, talla baja y cintura IDF", tag: "Ambulatorio", fn: () => { switchTab("tab-calc"); switchCalcPanel("obesidad"); } },
        { lbl: "Adulto mayor · Caídas STEADI, polifarmacia y Beers 2023", tag: "Ambulatorio", fn: () => { switchTab("tab-calc"); switchCalcPanel("amcaidas"); } },
        { lbl: "Respiratorio ambulatorio · IRA, Influenza, Asma y EPOC (candado SpO₂/FR)", tag: "Ambulatorio", fn: () => { switchTab("tab-calc"); switchCalcPanel("respamb"); } },
        { lbl: "NEWS2 (Deterioro Clínico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("news2"); } },''',
    )

    # 6) 5 pruebas determinísticas en runSelfTest (143 -> 148)
    s = rep(
        s,
        r'''          ["v1.11 Hoja de referencia NOM-004 §9: incluye unidad envía, receptora, resumen clínico y contrarreferencia", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567", unidad: "CS 1" };
            const r = buildDocClinico({ tipo: "referencia", paciente: "Carlos Ruiz", diag: "Angina inestable", unidadEnvia: "CS 1", unidadRecibe: "Hospital General · Urgencias", motivo: "Dolor torácico típico", hallazgos: "TA 150/90 mmHg" }, med);
            return !r.bloqueado && /Establecimiento que envía: CS 1/.test(r.texto) && /Establecimiento receptor y servicio: Hospital General/.test(r.texto) && /CONTRARREFERENCIA/.test(r.texto);
          }]
        ];''',
        r'''          ["v1.11 Hoja de referencia NOM-004 §9: incluye unidad envía, receptora, resumen clínico y contrarreferencia", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567", unidad: "CS 1" };
            const r = buildDocClinico({ tipo: "referencia", paciente: "Carlos Ruiz", diag: "Angina inestable", unidadEnvia: "CS 1", unidadRecibe: "Hospital General · Urgencias", motivo: "Dolor torácico típico", hallazgos: "TA 150/90 mmHg" }, med);
            return !r.bloqueado && /Establecimiento que envía: CS 1/.test(r.texto) && /Establecimiento receptor y servicio: Hospital General/.test(r.texto) && /CONTRARREFERENCIA/.test(r.texto);
          }],
          ["v1.12 Protocolos ambulatorios: subnav #amb-subnav con 3 tarjetas y entradas en JUMP_ITEMS", () => {
            const b = [...document.querySelectorAll("#amb-subnav button")].map((x) => x.dataset.calc);
            return b.length === 3 && b[0] === "obesidad" && b[1] === "amcaidas" && b[2] === "respamb" && !!$("calc-obesidad") && !!$("calc-amcaidas") && !!$("calc-respamb") && JUMP_ITEMS.some((x) => /Obesidad/.test(x.lbl)) && JUMP_ITEMS.some((x) => /STEADI/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Respiratorio ambulatorio/.test(x.lbl));
          }],
          ["v1.12 Obesidad NOM-008: estatura baja (< 1.50 m M) clasifica IMC 26.5 como obesidad y detecta cintura ≥ 80 cm", () => {
            const r = evalObesidad({ pesoKg: 58, tallaCm: 148, sexo: "F", cinturaCm: 84, hta: true });
            return r.completo && r.estaturaBaja && r.cinturaRiesgo && /Obesidad/.test(r.clasificacion) && /POR PRECISAR/.test(r.metas.join(" "));
          }],
          ["v1.12 Adulto mayor STEADI + Beers 2023: ≥ 2 caídas y metocarbamol/BZD activan evaluación y alerta Beers", () => {
            const r = evalAdultoMayor({ edad: 74, caidas: 2, medsNum: 6, benzo: true });
            const txt = r.acciones.join(" ");
            return r.completo && /Alto/.test(r.riesgoCaidas) && r.polifarmacia && /Beers 2023/.test(txt) && /TUG/.test(txt);
          }],
          ["v1.12 Adulto mayor interacciones críticas: nitrato+PDE5, doble anticoagulación y Triple Whammy disparan ⛔", () => {
            const r = evalAdultoMayor({ edad: 70, medsNum: 5, triple: true, nitratoPde5: true, dobleAco: true });
            const txt = r.alertasRojas.join(" ");
            return r.completo && r.nivel === "danger" && r.alertasRojas.length === 3 && /PDE5/.test(txt) && /TRIPLE WHAMMY/.test(txt) && /DOBLE ANTICOAGULACIÓN/.test(txt);
          }],
          ["v1.12 Respiratorio ambulatorio: candado SpO2 < 92 % (EPOC < 88 %) y FR ≥ 30 vs control IRA sin antibiótico de rutina", () => {
            const hip = evalRespAmb({ cuadro: "ira", spo2: 89, fr: 24 });
            const epocOk = evalRespAmb({ cuadro: "epoc", epocConocido: true, spo2: 90, fr: 20 });
            const epocMal = evalRespAmb({ cuadro: "epoc", epocConocido: true, spo2: 86, fr: 31 });
            const iraOk = evalRespAmb({ cuadro: "ira", spo2: 96, fr: 18 });
            return hip.urgencia && !epocOk.urgencia && epocMal.urgencia && !iraOk.urgencia && /NO prescribir antibiótico/.test(iraOk.manejo.join(" "));
          }]
        ];''',
    )

    MG_HTML.write_text(s.replace("\n", nl), encoding="utf-8")

    raw_sw = MG_SW.read_text(encoding="utf-8")
    nl_sw = "\r\n" if "\r\n" in raw_sw else "\n"
    sw = raw_sw.replace("\r\n", "\n")
    sw = rep(sw, "// sw.js — Service Worker Offline-First para MG Assist v1.11", "// sw.js — Service Worker Offline-First para MG Assist v1.12")
    sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.11";', 'const CACHE_NAME = "mg-assist-v1.12";')
    MG_SW.write_text(sw.replace("\n", nl_sw), encoding="utf-8")
    print("✓ Patch MG Assist v1.12 aplicado (index.html + sw.js).")


if __name__ == "__main__":
    main()
