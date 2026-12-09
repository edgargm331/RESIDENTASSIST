# -*- coding: utf-8 -*-
"""Parche MG Assist v1.11 — Documentos clínicos de primer nivel (Certificado, Constancia, Propuesta de incapacidad, Hoja de referencia NOM-004 §9)."""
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
        '       MG Assist v1.10 · Tema "Base44" (Núcleo Resident Assist)',
        '       MG Assist v1.11 · Tema "Base44" (Núcleo Resident Assist)',
    )
    s = rep(
        s,
        '<h1>MG Assist <span class="spec-pill">MG · v1.10</span></h1>',
        '<h1>MG Assist <span class="spec-pill">MG · v1.11</span></h1>',
    )
    s = rep(
        s,
        '<strong>MG Assist v1.10</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>',
        '<strong>MG Assist v1.11</strong> · Base Resident Assist · 100 % offline · LFPDPPP &amp; NOM-004<br/>',
    )
    s = rep(
        s,
        '<div class="modal-head"><h3 id="cfg-title">Ajustes · MG Assist v1.10</h3><button type="button" class="icon-round" id="btn-close-settings" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>',
        '<div class="modal-head"><h3 id="cfg-title">Ajustes · MG Assist v1.11</h3><button type="button" class="icon-round" id="btn-close-settings" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>',
    )
    s = rep(
        s,
        '        <h4>Autodiagnóstico determinístico (139 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (139)</button>',
        '        <h4>Autodiagnóstico determinístico (143 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (143)</button>',
    )
    s = rep(
        s,
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.10", prefix: "ra_v1_" };',
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.11", prefix: "ra_v1_" };',
    )

    # 1) Subnav #docs-subnav
    s = rep(
        s,
        '''          <button type="button" class="tile" data-calc="ninosano" data-mod="calc-ninosano">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-user"/></svg></span><span class="tile-val" id="tile-ninosano-val">--</span></div>
            <span class="tile-title">Niño sano</span><span class="tile-sub">NOM-031 · CENSIA · hitos</span>
          </button>
        </div>

        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->''',
        '''          <button type="button" class="tile" data-calc="ninosano" data-mod="calc-ninosano">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-user"/></svg></span><span class="tile-val" id="tile-ninosano-val">--</span></div>
            <span class="tile-title">Niño sano</span><span class="tile-sub">NOM-031 · CENSIA · hitos</span>
          </button>
        </div>

        <div class="section-hdr no-print" style="margin-top:20px">
          <h2>Documentos clínicos de primer nivel (1)</h2>
        </div>
        <div class="tile-grid no-print" id="docs-subnav">
          <button type="button" class="tile" data-calc="docclin" data-mod="calc-docclin">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-file"/></svg></span><span class="tile-val" id="tile-docclin-val">--</span></div>
            <span class="tile-title">Documentos clínicos</span><span class="tile-sub">Certificado · Constancia · Incapacidad · Referencia</span>
          </button>
        </div>

        <!-- 1. FUNCIÓN RENAL (ADULTO + SCHWARTZ PEDIÁTRICO) -->''',
    )

    # 2) Panel HTML #calc-docclin
    s = rep(
        s,
        '''            <div class="ref-text">NOM-031-SSA2-1999 (atención a la salud del niño) · Esquema Nacional de Vacunación CENSIA México (verificar Cartilla Nacional de Salud y cohorte SRP 18 m vs 6 años) · NOM-043-SSA2-2012 (alimentación).</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =========================================================
         TAB 2: URGENCIAS & PRIMER CONTACTO (8 ESCALAS)''',
        '''            <div class="ref-text">NOM-031-SSA2-1999 (atención a la salud del niño) · Esquema Nacional de Vacunación CENSIA México (verificar Cartilla Nacional de Salud y cohorte SRP 18 m vs 6 años) · NOM-043-SSA2-2012 (alimentación).</div>
          </div>
        </div>

        <!-- 22. DOCUMENTOS CLÍNICOS DE PRIMER NIVEL (v1.11) -->
        <div id="calc-docclin" class="calc-panel">
          <div class="card">
            <div class="card-head"><h3><svg class="ic gold"><use href="#i-file"/></svg>Documentos clínicos (NOM-004-SSA3-2012)</h3><span class="badge" id="docclin-badge">--</span></div>
            <div class="inset">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px">
                <span class="cfg-help" style="margin:0">Usa los datos del Médico de Ajustes y la Ficha activa si lo deseas.</span>
                <button type="button" class="btn btn-secondary btn-sm" id="btn-doc-fill-px"><svg class="ic gold"><use href="#i-user"/></svg>Cargar Ficha activa</button>
              </div>
              <label class="field">Tipo de documento
                <span class="select-wrap"><select class="dc-in" id="dc-tipo"><option value="certificado">Certificado médico (salud / aptitud)</option><option value="constancia">Constancia médica de atención / asistencia</option><option value="incapacidad">Propuesta / apoyo médico de incapacidad temporal</option><option value="referencia">Hoja de referencia y contrarreferencia (NOM-004 §9)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
              </label>
              <div class="grid-2" style="margin-top:10px">
                <label class="field">Nombre del paciente<input type="text" class="dc-in" id="dc-px-nombre" placeholder="Nombre completo" /></label>
                <label class="field">Edad (años)<input type="number" class="dc-in" id="dc-px-edad" inputmode="numeric" min="0" max="120" placeholder="32" /></label>
                <label class="field">Sexo<span class="select-wrap"><select class="dc-in" id="dc-px-sexo"><option value="">Sin especificar</option><option value="F">Femenino</option><option value="M">Masculino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
                <label class="field">Diagnóstico / CIE-10<input type="text" class="dc-in" id="dc-diag" placeholder="Clínicamente sano / diagnóstico CIE-10" /></label>
              </div>

              <div id="dc-sec-certificado" class="dc-sec" style="margin-top:12px">
                <div class="grid-2">
                  <label class="field">Propósito del certificado
                    <span class="select-wrap"><select class="dc-in" id="dc-cert-objeto"><option value="general">Estado de salud general</option><option value="escolar">Escolar / actividad física</option><option value="laboral">Aptitud laboral</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
                  </label>
                  <label class="field">Dictamen de aptitud
                    <span class="select-wrap"><select class="dc-in" id="dc-cert-apto"><option value="sano">Clínicamente sano / apto</option><option value="apto_obs">Apto con observaciones</option><option value="no_apto">No apto / requiere valoración adicional</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
                  </label>
                </div>
                <label class="field" style="margin-top:10px">Exploración física y signos vitales (obligatorio para certificar)<textarea class="dc-in" id="dc-cert-ef" placeholder="Ej. TA 118/76 mmHg, FC 72 lpm, FR 16 rpm, Temp 36.5 °C, SpO2 98 %. Consciente, orientado, cardiopulmonar sin agregados..."></textarea></label>
                <div class="checks">
                  <label class="check-pill danger-pill"><input type="checkbox" class="dc-in" id="dc-cert-explorada" /> Confirmo interrogatorio y exploración física presencial en esta fecha</label>
                </div>
              </div>

              <div id="dc-sec-constancia" class="dc-sec hidden" style="margin-top:12px">
                <div class="grid-2">
                  <label class="field">Horario de atención<input type="text" class="dc-in" id="dc-const-horario" placeholder="09:00 a 09:40 h" /></label>
                  <label class="field">Reposo o cuidados indicados (opcional)<input type="text" class="dc-in" id="dc-const-reposo" placeholder="Reposo relativo / evitar esfuerzos 48 h" /></label>
                </div>
                <label class="field" style="margin-top:10px">Observaciones para la constancia<textarea class="dc-in" id="dc-const-obs" placeholder="Acudió a valoración médica de primer contacto..."></textarea></label>
              </div>

              <div id="dc-sec-incapacidad" class="dc-sec hidden" style="margin-top:12px">
                <div class="grid-2">
                  <label class="field">Días sugeridos (1–90)<input type="number" class="dc-in" id="dc-inc-dias" inputmode="numeric" min="1" max="90" placeholder="3" /></label>
                  <label class="field">Fecha de inicio<input type="date" class="dc-in" id="dc-inc-inicio" /></label>
                </div>
                <label class="field" style="margin-top:10px">Ramo / motivo sugerido
                  <span class="select-wrap"><select class="dc-in" id="dc-inc-tipo"><option value="Enfermedad general">Enfermedad general</option><option value="Probable riesgo de trabajo (a calificar por institución)">Probable riesgo de trabajo (a calificar por institución)</option><option value="Maternidad">Maternidad</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
                </label>
                <label class="field" style="margin-top:10px">Justificación clínica y limitación funcional<textarea class="dc-in" id="dc-inc-justif" placeholder="Limitación funcional temporal por..."></textarea></label>
              </div>

              <div id="dc-sec-referencia" class="dc-sec hidden" style="margin-top:12px">
                <div class="grid-2">
                  <label class="field">Unidad que envía (NOM-004 §9.1)<input type="text" class="dc-in" id="dc-ref-envia" placeholder="Consultorio de 1.er nivel / CS" /></label>
                  <label class="field">Unidad receptora y servicio (§9.2)<input type="text" class="dc-in" id="dc-ref-recibe" placeholder="Hospital General · Urgencias / Especialidad" /></label>
                </div>
                <label class="field" style="margin-top:10px">Prioridad de envío
                  <span class="select-wrap"><select class="dc-in" id="dc-ref-urgencia"><option value="Urgente (inmediata)">Urgente (atención inmediata)</option><option value="Prioritaria">Prioritaria (≤ 48 h)</option><option value="Ordinaria">Ordinaria / consulta externa</option></select><svg class="ic"><use href="#i-chevron"/></svg></span>
                </label>
                <label class="field" style="margin-top:10px">Motivo de envío y cuadro clínico (§9.5)<textarea class="dc-in" id="dc-ref-motivo" placeholder="Motivo de referencia, evolución y signos vitales relevantes..."></textarea></label>
                <label class="field" style="margin-top:10px">Estudios y terapéutica aplicada + impresión diagnóstica<textarea class="dc-in" id="dc-ref-hallazgos" placeholder="Signos vitales, estudios realizados, manejo inicial aplicado e impresión diagnóstica..."></textarea></label>
              </div>
            </div>
            <div id="docclin-res"></div>
            <pre class="inset hidden" id="docclin-preview" style="white-space:pre-wrap;overflow-wrap:anywhere;font-family:inherit;font-size:13px;line-height:1.48;margin-top:12px"></pre>
            <div class="btn-duo">
              <button type="button" class="btn btn-primary btn-lg" id="btn-doc-print"><svg class="ic"><use href="#i-printer"/></svg>Imprimir / PDF</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-doc-note"><svg class="ic"><use href="#i-clip"/></svg>Enviar a Nota</button>
            </div>
            <div class="btn-row">
              <button type="button" class="btn btn-secondary btn-sm" id="btn-doc-copy"><svg class="ic"><use href="#i-copy"/></svg>Copiar documento</button>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-doc-save"><svg class="ic gold"><use href="#i-save"/></svg>Guardar en historial</button>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-doc-clear">Limpiar</button>
            </div>
            <div class="ref-text">NOM-004-SSA3-2012 §9 (Hoja de referencia/contrarreferencia) · LGS Art. 388 (certificados médicos solo tras exploración presencial) · Cláusula IMSS/ISSSTE: la incapacidad oficial es facultad exclusiva de la institución de seguridad social.</div>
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
        'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #matinf-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
        'document.querySelectorAll("#calc-subnav button, #cron-subnav button, #sm-subnav button, #prev-subnav button, #matinf-subnav button, #docs-subnav button, #urg-subnav button").forEach((b) => b.addEventListener("click", () => switchCalcPanel(b.dataset.calc)));',
    )

    # 4) Lógica pura buildDocClinico + UI tras calcNinoSano()
    s = rep(
        s,
        '''      calcPrenatal();
      calcNinoSano();

      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS''',
        '''      calcPrenatal();
      calcNinoSano();

      /* =======================================================
         DOCUMENTOS CLÍNICOS DE PRIMER NIVEL (v1.11)
         Certificado · Constancia · Propuesta incapacidad · Referencia NOM-004 §9
      ======================================================= */
      function buildDocClinico(input, medOverride) {
        const d = input || {};
        const tipo = d.tipo || "certificado";
        const m = medOverride || readMedico();
        const fecha = d.fecha || formatFechaMx();
        const paciente = String(d.paciente || "").trim();
        const edad = String(d.edad || "").trim();
        const sexo = d.sexo === "F" ? "Femenino" : d.sexo === "M" ? "Masculino" : String(d.sexo || "").trim();
        const diag = String(d.diag || "").trim();
        const medNombre = m.nombre || "[NOMBRE DEL MÉDICO]";
        const medCedula = m.cedula || "[CÉDULA PROFESIONAL]";
        const medUnidad = m.unidad || m.domicilio || "[UNIDAD / CONSULTORIO]";
        const errores = [];

        if (!paciente) errores.push("Captura el nombre completo del paciente.");

        const encabMed = [
          medNombre + (m.tituloProf ? " · " + m.tituloProf : ""),
          "Céd. Prof. " + medCedula + (m.titulo ? " · " + m.titulo : ""),
          [m.unidad, m.domicilio, m.tel ? "Tel. " + m.tel : ""].filter(Boolean).join(" · ") || "[DOMICILIO DE LA UNIDAD]",
          "Fecha: " + fecha,
          "--------------------------------------------",
          "Paciente: " + (paciente || "[PACIENTE]") + (edad ? " · Edad: " + edad + " años" : "") + (sexo ? " · Sexo: " + sexo : ""),
          "Diagnóstico: " + (diag || "[POR DEFINIR]"),
          "--------------------------------------------"
        ];

        let titulo = "Documento clínico";
        let badgeTxt = "--";
        let lines = [];

        if (tipo === "certificado") {
          titulo = "CERTIFICADO MÉDICO";
          badgeTxt = "Certificado";
          const ef = String(d.exploracion || "").trim();
          if (!d.exploracionConfirmada || !ef) {
            errores.unshift("⛔ CANDADO LEGAL (Art. 388 LGS / NOM-004): No emitir certificado médico sin haber realizado exploración física y signos vitales presenciales.");
          }
          const objetoMap = {
            general: "evaluación médica general",
            escolar: "fines escolares y actividad física",
            laboral: "aptitud laboral"
          };
          const aptoMap = {
            sano: "CLÍNICAMENTE SANO Y APTO",
            apto_obs: "APTO CON OBSERVACIONES CLÍNICAS",
            no_apto: "NO APTO EN ESTE MOMENTO (requiere valoración adicional)"
          };
          lines = [
            titulo,
            ...encabMed,
            "A QUIEN CORRESPONDA:",
            "El suscrito Médico Cirujano hace constar que el día " + fecha + " realizó interrogatorio y exploración física presencial a " + (paciente || "[PACIENTE]") +
              " para " + (objetoMap[d.objeto] || "evaluación médica general") + ".",
            "",
            "HALLAZGOS DE EXPLORACIÓN FÍSICA Y SIGNOS VITALES:",
            ef || "[PENDIENTE EXPLORACIÓN FÍSICA]",
            "",
            "DICTAMEN: " + (aptoMap[d.apto] || "CLÍNICAMENTE SANO Y APTO") + (diag ? " (" + diag + ")." : "."),
            "",
            "Extiendo el presente certificado médico a petición de la persona interesada para los fines que a ella convengan.",
            "",
            "Atentamente,",
            medNombre + " — Céd. Prof. " + medCedula
          ];
        } else if (tipo === "constancia") {
          titulo = "CONSTANCIA MÉDICA DE ATENCIÓN";
          badgeTxt = "Constancia";
          const horario = String(d.horario || "").trim() || "horario de consulta";
          const reposo = String(d.reposo || "").trim();
          const obs = String(d.observaciones || "").trim();
          lines = [
            titulo,
            ...encabMed,
            "A QUIEN CORRESPONDA:",
            "Por medio de la presente se hace constar que el C. " + (paciente || "[PACIENTE]") +
              " acudió a consulta médica de primer contacto el día " + fecha + " (" + horario + ").",
            diag ? "Impresión diagnóstica: " + diag + "." : "",
            obs ? "Resumen clínico: " + obs : "",
            reposo ? "Indicaciones / reposo sugerido: " + reposo + "." : "",
            "",
            "Se expide esta constancia a solicitud de la persona interesada para los fines administrativos o escolares correspondientes.",
            "",
            "Atentamente,",
            medNombre + " — Céd. Prof. " + medCedula
          ].filter((x, i, a) => !(x === "" && a[i - 1] === ""));
        } else if (tipo === "incapacidad") {
          titulo = "PROPUESTA / APOYO MÉDICO DE INCAPACIDAD TEMPORAL";
          badgeTxt = "Propuesta incap.";
          const dias = Number(d.dias || 0);
          const inicio = String(d.inicio || "").trim() || "[FECHA DE INICIO]";
          const ramo = String(d.ramo || "Enfermedad general").trim();
          const justif = String(d.justificacion || "").trim();
          if (!(dias >= 1 && dias <= 90)) errores.push("Captura el número de días sugeridos (1–90).");
          if (!justif) errores.push("Captura la justificación clínica y limitación funcional.");
          lines = [
            titulo,
            ...encabMed,
            "Ramo sugerido: " + ramo,
            "Días de reposo sugeridos: " + (dias > 0 ? dias + (dias === 1 ? " día" : " días") : "[POR DEFINIR]") + " a partir del " + inicio + ".",
            "Justificación clínica y limitación funcional:",
            justif || "[DESCRIBIR LIMITACIÓN FUNCIONAL]",
            "",
            "AVISO LEGAL: Este documento es una propuesta / resumen clínico de apoyo médico particular o de primer contacto. NO sustituye el Certificado de Incapacidad Temporal para el Trabajo oficial expedido en formato institucional autorizado por el IMSS, ISSSTE o institución de seguridad social correspondiente.",
            "",
            "Atentamente,",
            medNombre + " — Céd. Prof. " + medCedula
          ];
        } else {
          titulo = "HOJA DE REFERENCIA Y CONTRARREFERENCIA (NOM-004-SSA3-2012 §9)";
          badgeTxt = "Referencia §9";
          const unidadEnvia = String(d.unidadEnvia || "").trim() || medUnidad;
          const unidadRecibe = String(d.unidadRecibe || "").trim();
          const urgencia = String(d.urgencia || "Ordinaria").trim();
          const motivo = String(d.motivo || "").trim();
          const hallazgos = String(d.hallazgos || "").trim();
          if (!unidadRecibe) errores.push("Captura el establecimiento receptor y servicio al que se envía (§9.2).");
          if (!motivo) errores.push("Captura el motivo de envío y cuadro clínico (§9.5).");
          lines = [
            titulo,
            "1. Establecimiento que envía: " + unidadEnvia,
            "2. Establecimiento receptor y servicio: " + (unidadRecibe || "[UNIDAD RECEPTORA]"),
            "3. Fecha y prioridad de envío: " + fecha + " · Prioridad: " + urgencia,
            "4. Identificación del paciente: " + (paciente || "[PACIENTE]") + (edad ? " · " + edad + " años" : "") + (sexo ? " · " + sexo : ""),
            "5. Resumen clínico:",
            "   - Motivo de envío y padecimiento actual: " + (motivo || "[MOTIVO DE ENVÍO]"),
            "   - Signos vitales, exploración, estudios y terapéutica aplicada: " + (hallazgos || "[SIN DATO CAPTURADO]"),
            "   - Impresión diagnóstica: " + (diag || String(d.impresionDx || "").trim() || "[IMPRESIÓN DIAGNÓSTICA]"),
            "6. Médico que refiere: " + medNombre + " · Céd. Prof. " + medCedula,
            "",
            "ESPACIO PARA CONTRARREFERENCIA (2.º / 3.er nivel): Diagnóstico definitivo, terapéutica, pronóstico y seguimiento en primer nivel.",
            "Firma autógrafa del médico que refiere: ___________________________"
          ];
        }

        const bloqueado = errores.length > 0;
        return {
          tipo,
          titulo,
          badgeTxt,
          paciente,
          bloqueado,
          urgenteBlock: errores.some((e) => e.startsWith("⛔")),
          errores,
          texto: lines.join("\\n")
        };
      }

      let lastDocCli = null;
      function toggleDocSections(tipo) {
        ["certificado", "constancia", "incapacidad", "referencia"].forEach((k) => {
          $("dc-sec-" + k).classList.toggle("hidden", k !== tipo);
        });
      }

      function calcDocClinico() {
        const tipo = $("dc-tipo").value;
        toggleDocSections(tipo);
        const res = buildDocClinico({
          tipo,
          paciente: $("dc-px-nombre").value,
          edad: $("dc-px-edad").value,
          sexo: $("dc-px-sexo").value,
          diag: $("dc-diag").value,
          objeto: $("dc-cert-objeto").value,
          apto: $("dc-cert-apto").value,
          exploracion: $("dc-cert-ef").value,
          exploracionConfirmada: $("dc-cert-explorada").checked,
          horario: $("dc-const-horario").value,
          reposo: $("dc-const-reposo").value,
          observaciones: $("dc-const-obs").value,
          dias: $("dc-inc-dias").value,
          inicio: $("dc-inc-inicio").value,
          ramo: $("dc-inc-tipo").value,
          justificacion: $("dc-inc-justif").value,
          unidadEnvia: $("dc-ref-envia").value,
          unidadRecibe: $("dc-ref-recibe").value,
          urgencia: $("dc-ref-urgencia").value,
          motivo: $("dc-ref-motivo").value,
          hallazgos: $("dc-ref-hallazgos").value
        });
        lastDocCli = res;
        $("docclin-badge").textContent = res.bloqueado ? (res.urgenteBlock ? "⛔ Bloqueado" : "Incompleto") : res.badgeTxt + " listo";
        $("docclin-badge").className = "badge " + (res.bloqueado ? (res.urgenteBlock ? "danger" : "warn") : "ok");
        $("tile-docclin-val").textContent = res.bloqueado ? (res.urgenteBlock ? "⛔ Candado" : "Borrador") : res.badgeTxt;
        $("tile-docclin-val").className = "tile-val" + (res.bloqueado ? (res.urgenteBlock ? " lvl-danger" : " lvl-warn") : "");

        if (res.bloqueado) {
          $("docclin-res").innerHTML = res.errores.map((e) =>
            '<div class="alert ' + (e.startsWith("⛔") ? "danger" : "warn") + '">' + escapeHtml(e) + "</div>"
          ).join("");
          $("docclin-preview").classList.add("hidden");
          calcSummaries.docclin = "";
        } else {
          $("docclin-res").innerHTML = '<div class="alert ok">✓ ' + escapeHtml(res.titulo) + " listo para imprimir, copiar, guardar en historial o enviar a Nota clínica.</div>";
          $("docclin-preview").textContent = res.texto;
          $("docclin-preview").classList.remove("hidden");
          calcSummaries.docclin = res.texto;
        }
      }

      document.querySelectorAll("#calc-docclin .dc-in").forEach((e) => {
        e.addEventListener("input", calcDocClinico);
        e.addEventListener("change", calcDocClinico);
      });

      $("btn-doc-fill-px").addEventListener("click", () => {
        const f = getActiveFicha();
        if (!f) { showToast("No hay ficha activa; captura los datos manualmente."); return; }
        if (f.nombre) $("dc-px-nombre").value = f.nombre;
        if (f.edad) $("dc-px-edad").value = f.edad;
        if (f.sexo) $("dc-px-sexo").value = f.sexo;
        if (f.dx) $("dc-diag").value = f.dx;
        const m = readMedico();
        if (m.unidad && !$("dc-ref-envia").value.trim()) $("dc-ref-envia").value = m.unidad;
        calcDocClinico();
        showToast("Datos de ficha activa cargados.");
      });

      function requireDocReady() {
        calcDocClinico();
        if (!lastDocCli || lastDocCli.bloqueado) {
          showToast(lastDocCli && lastDocCli.errores[0] ? lastDocCli.errores[0] : "Completa los campos obligatorios del documento.");
          return null;
        }
        return lastDocCli;
      }

      $("btn-doc-print").addEventListener("click", () => {
        const doc = requireDocReady();
        if (doc) printFormattedDocument(doc.titulo, doc.texto, false);
      });
      $("btn-doc-copy").addEventListener("click", () => {
        const doc = requireDocReady();
        if (doc) copyText(doc.texto);
      });
      $("btn-doc-save").addEventListener("click", () => {
        const doc = requireDocReady();
        if (doc) saveToHistory(doc.badgeTxt + " · " + (doc.paciente || "Documento"), doc.texto);
      });
      $("btn-doc-note").addEventListener("click", () => {
        const doc = requireDocReady();
        if (doc) appendToNota(doc.texto);
      });
      $("btn-doc-clear").addEventListener("click", () => {
        ["dc-px-nombre", "dc-px-edad", "dc-px-sexo", "dc-diag", "dc-cert-ef", "dc-const-horario", "dc-const-reposo", "dc-const-obs", "dc-inc-dias", "dc-inc-inicio", "dc-inc-justif", "dc-ref-envia", "dc-ref-recibe", "dc-ref-motivo", "dc-ref-hallazgos"].forEach((id) => { $(id).value = ""; });
        $("dc-cert-explorada").checked = false;
        calcDocClinico();
      });
      calcDocClinico();

      /* =======================================================
         RECETAS, PROTOCOLOS MG & ART. 29-30 RIS''',
    )

    # 5) JUMP_ITEMS
    s = rep(
        s,
        '''        { lbl: "Niño sano · NOM-031, vacunación CENSIA e hitos del desarrollo", tag: "Materno-infantil", fn: () => { switchTab("tab-calc"); switchCalcPanel("ninosano"); } },
        { lbl: "NEWS2 (Deterioro Clínico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("news2"); } },''',
        '''        { lbl: "Niño sano · NOM-031, vacunación CENSIA e hitos del desarrollo", tag: "Materno-infantil", fn: () => { switchTab("tab-calc"); switchCalcPanel("ninosano"); } },
        { lbl: "Documentos clínicos · Certificado, constancia, incapacidad y referencia NOM-004", tag: "Documentos", fn: () => { switchTab("tab-calc"); switchCalcPanel("docclin"); } },
        { lbl: "NEWS2 (Deterioro Clínico)", tag: "Urgencias", fn: () => { switchTab("tab-urg"); switchCalcPanel("news2"); } },''',
    )

    # 6) RACIE10 en #dc-diag
    s = rep(
        s,
        '        window.RACIE10.attach({ diagInput: $("rx-receta-diag"), mode: "single" });',
        '        window.RACIE10.attach({ diagInput: $("rx-receta-diag"), mode: "single" });\n        window.RACIE10.attach({ diagInput: $("dc-diag"), mode: "single" });',
    )

    # 7) 4 pruebas determinísticas en runSelfTest (139 -> 143)
    s = rep(
        s,
        '''          ["v1.10 Niño sano candado botulismo: miel en lactante < 12 meses activa alerta roja inmediata", () => {
            const r = evalNinoSano({ meses: 8, miel: true, alim: "complementaria" });
            return r.completo && r.nivel === "danger" && r.alarmas.some((a) => /botulismo infantil/.test(a));
          }]
        ];''',
        '''          ["v1.10 Niño sano candado botulismo: miel en lactante < 12 meses activa alerta roja inmediata", () => {
            const r = evalNinoSano({ meses: 8, miel: true, alim: "complementaria" });
            return r.completo && r.nivel === "danger" && r.alarmas.some((a) => /botulismo infantil/.test(a));
          }],
          ["v1.11 Documentos clínicos: subnav #docs-subnav, panel #calc-docclin y entrada en JUMP_ITEMS", () => {
            const b = [...document.querySelectorAll("#docs-subnav button")].map((x) => x.dataset.calc);
            return b.length === 1 && b[0] === "docclin" && !!$("calc-docclin") && !!$("btn-doc-print") && JUMP_ITEMS.some((x) => /Documentos clínicos/.test(x.lbl));
          }],
          ["v1.11 Certificado médico candado legal: bloquea si falta exploración física confirmada y emite tras confirmar", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567", unidad: "CS Centro" };
            const bloq = buildDocClinico({ tipo: "certificado", paciente: "Juan Pérez", diag: "Sano" }, med);
            const ok = buildDocClinico({ tipo: "certificado", paciente: "Juan Pérez", diag: "Sano", exploracion: "TA 118/76 mmHg, FC 72 lpm", exploracionConfirmada: true }, med);
            return bloq.bloqueado && bloq.urgenteBlock && !ok.bloqueado && /CERTIFICADO MÉDICO/.test(ok.texto) && /1234567/.test(ok.texto);
          }],
          ["v1.11 Propuesta de incapacidad: incluye cláusula legal IMSS/ISSSTE explícita", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567" };
            const r = buildDocClinico({ tipo: "incapacidad", paciente: "Ana López", diag: "Lumbalgia aguda (M54.5)", dias: 3, inicio: "2026-12-08", justificacion: "Dolor mecánico agudo" }, med);
            return !r.bloqueado && /NO sustituye/.test(r.texto) && /IMSS, ISSSTE/.test(r.texto) && /3 días/.test(r.texto);
          }],
          ["v1.11 Hoja de referencia NOM-004 §9: incluye unidad envía, receptora, resumen clínico y contrarreferencia", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567", unidad: "CS 1" };
            const r = buildDocClinico({ tipo: "referencia", paciente: "Carlos Ruiz", diag: "Angina inestable", unidadEnvia: "CS 1", unidadRecibe: "Hospital General · Urgencias", motivo: "Dolor torácico típico", hallazgos: "TA 150/90 mmHg" }, med);
            return !r.bloqueado && /Establecimiento que envía: CS 1/.test(r.texto) && /Establecimiento receptor y servicio: Hospital General/.test(r.texto) && /CONTRARREFERENCIA/.test(r.texto);
          }]
        ];''',
    )

    MG_HTML.write_text(s.replace("\n", nl), encoding="utf-8")

    raw_sw = MG_SW.read_text(encoding="utf-8")
    nl_sw = "\r\n" if "\r\n" in raw_sw else "\n"
    sw = raw_sw.replace("\r\n", "\n")
    sw = rep(sw, "// sw.js — Service Worker Offline-First para MG Assist v1.10", "// sw.js — Service Worker Offline-First para MG Assist v1.11")
    sw = rep(sw, 'const CACHE_NAME = "mg-assist-v1.10";', 'const CACHE_NAME = "mg-assist-v1.11";')
    MG_SW.write_text(sw.replace("\n", nl_sw), encoding="utf-8")
    print("✓ Patch MG Assist v1.11 aplicado (index.html + sw.js).")


if __name__ == "__main__":
    main()
