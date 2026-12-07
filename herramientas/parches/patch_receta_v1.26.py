# Parche reproducible para Recetario v1.26:
# Fase 3 del Expediente Clínico cifrado:
# - Gráficas SVG 100 % offline de evolución de signos vitales (TA, IMC, glucosa) en #modal-expediente
# - Cartas de Consentimiento Informado (NOM-004 §10.1) cifradas en ra_v1_receta_consent (CI-000001)
# - Resumen Clínico consolidado imprimible en PDF por paciente (RES-YYYY-MM-DD)
# - 5 autopruebas nuevas (115–119, total 119 pruebas), actualización de sw.js (receta-assist-v1.26),
#   Hub index.html, e2e_ra.cjs, CLAUDE.md y README.md.

from pathlib import Path

ROOT = Path(r"C:\Users\52445\residentassist")


def replace_exact(src: str, old: str, new: str, label: str) -> str:
    n = src.count(old)
    if n != 1:
        raise RuntimeError(f"Reemplazo [{label}] esperaba 1 coincidencia y halló {n}")
    return src.replace(old, new, 1)


def patch_sw() -> None:
    p = ROOT / "apps" / "receta" / "sw.js"
    s = p.read_text(encoding="utf-8")
    s = replace_exact(
        s,
        "// sw.js — Service Worker Offline-First para Recetario v1.25 (residentassist.app/apps/receta/)",
        "// sw.js — Service Worker Offline-First para Recetario v1.26 (residentassist.app/apps/receta/)",
        "sw header",
    )
    s = replace_exact(
        s,
        'const CACHE_NAME = "receta-assist-v1.25";',
        'const CACHE_NAME = "receta-assist-v1.26";',
        "sw cache name",
    )
    p.write_text(s, encoding="utf-8")


CSS_V126 = r"""    .grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; }
    .exp-ev.is-consent { border-left-color: var(--gold-2); }
    .vitals-box {
      background: var(--inset); border: 1px solid var(--line); border-radius: 12px;
      padding: 8px 10px; display: flex; flex-direction: column; gap: 6px;
    }
    .vitals-svg { width: 100%; height: auto; display: block; overflow: visible; }
    .vitals-meta { font-size: 12px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 8px; }
    @media (max-width: 480px) {
      .grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .hc-sist-row { grid-template-columns: 1fr; gap: 4px; }
    }
  </style>"""

HTML_MODAL_CONSENT = r"""      <button type="button" class="btn btn-secondary" id="btn-hc-cancel">Cerrar</button>
    </div>
  </div>

  <!-- MODAL v1.26: CARTA DE CONSENTIMIENTO INFORMADO NOM-004-SSA3-2012 §10.1 -->
  <div class="modal-backdrop" id="modal-consent">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ci-title">
      <div class="modal-head">
        <h3 id="ci-title">Consentimiento informado NOM-004</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="ci-folio-badge">CI-000001</span><button type="button" class="icon-round" id="btn-ci-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div class="grid-2">
        <div><label class="mini-label" for="ci-px">Paciente *</label><select id="ci-px"></select></div>
        <div>
          <label class="mini-label" for="ci-tpl">Plantilla de acto clínico</label>
          <select id="ci-tpl">
            <option value="general">Atención médica en consulta externa</option>
            <option value="proc_menor">Procedimiento menor / sutura / retiro</option>
            <option value="infiltracion">Infiltración articular / bloqueo local</option>
            <option value="biopsia">Toma de biopsia / citología / Papanicolaou</option>
            <option value="libre">Personalizado (en blanco)</option>
          </select>
        </div>
      </div>
      <div><label class="mini-label" for="ci-lugar">Lugar de emisión</label><input type="text" id="ci-lugar" placeholder="Consultorio médico, Ciudad / Municipio" /></div>
      <div class="grid-2" style="align-items:end">
        <div><label class="mini-label" for="ci-diag">Diagnóstico clínico * (busca CIE-10)</label><input type="text" id="ci-diag" placeholder="Diagnóstico o indicación" /></div>
        <div><label class="mini-label" for="ci-cie10">CIE-10 (opcional)</label><input type="text" id="ci-cie10" placeholder="Ej. S51.9" /></div>
      </div>
      <div><label class="mini-label" for="ci-proc">Procedimiento o acto médico autorizado * (NOM-004 10.1.1.4)</label><textarea id="ci-proc" placeholder="Descripción clara en lenguaje comprensible para el paciente..."></textarea></div>
      <div><label class="mini-label" for="ci-benef">Beneficios esperados (NOM-004 10.1.1.5)</label><textarea id="ci-benef" placeholder="Alivio sintomático, certeza diagnóstica, curación..."></textarea></div>
      <div><label class="mini-label" for="ci-riesgos">Riesgos y molestias esperables * (NOM-004 10.1.1.6)</label><textarea id="ci-riesgos" placeholder="Dolor local, equimosis, sangrado mínimo, infección, reacción alérgica..."></textarea></div>
      <div><label class="mini-label" for="ci-alt">Alternativas disponibles</label><textarea id="ci-alt" placeholder="Manejo conservador, seguimiento clínico, referencia a segundo nivel..."></textarea></div>
      <div><label class="mini-label" for="ci-rep">Paciente o representante legal que autoriza</label><input type="text" id="ci-rep" placeholder="Por el mismo paciente o nombre de tutor/familiar" /></div>
      <div class="grid-2">
        <div><label class="mini-label" for="ci-test1">Testigo 1 (nombre)</label><input type="text" id="ci-test1" placeholder="Nombre completo del testigo 1" /></div>
        <div><label class="mini-label" for="ci-test2">Testigo 2 (nombre)</label><input type="text" id="ci-test2" placeholder="Nombre completo del testigo 2" /></div>
      </div>
      <div><label class="mini-label" for="ci-obs">Observaciones / negativa / aclaraciones</label><textarea id="ci-obs" placeholder="Aclaraciones adicionales, rechazo parcial o revocación si aplica..."></textarea></div>
      <div class="alert warn">NOM-004-SSA3-2012 §10.1 · Incluye espacios para firma autógrafa de paciente/representante, dos testigos y médico; el texto emitido queda cifrado (<code>ra_v1_receta_consent</code>).</div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ci-emit"><svg class="ic"><use href="#i-pdf"/></svg> Emitir cifrado y PDF</button>
        <button type="button" class="btn btn-secondary" id="btn-ci-cancel">Cerrar</button>
      </div>
    </div>
  </div>"""

FASE3_PURE_JS = r"""      /* --------------------------------------------------- v1.26 · Fase 3: Gráficas vitales, Consentimiento NOM-004 y Resumen PDF */
      function formatFolioCi(n) {
        return "CI-" + String(Math.max(1, Number(n) || 1)).padStart(6, "0");
      }

      const CONSENT_TEMPLATES = {
        general: {
          proc: "Valoración médica integral en consulta externa, exploración física dirigida y seguimiento terapéutico ambulatorio.",
          benef: "Establecer diagnóstico clínico presuntivo o definitivo, ajustar tratamiento oportuno y vigilar evolución.",
          riesgos: "Molestias leves transitorias durante la exploración física o posible falta de respuesta al manejo inicial que requiera ajuste o revaloración.",
          alt: "Rechazar valoración o solicitar segunda opinión médica en otra unidad de atención."
        },
        proc_menor: {
          proc: "Procedimiento menor de consultorio bajo asepsia/antisepsia y anestesia local (curación avanzada, sutura de herida o retiro de cuerpo extraño/puntos).",
          benef: "Afrontamiento adecuado de bordes, control de sangrado, menor riesgo de infección y mejor cicatrización.",
          riesgos: "Dolor pasajero al infiltrar anestésico local, sangrado leve, hematoma, dehiscencia, infección de sitio o cicatriz hipertrófica/queloide.",
          alt: "Curaciones seriadas sin cierre primario o referencia a servicio de urgencias."
        },
        infiltracion: {
          proc: "Infiltración local / intraarticular guiada por referencias anatómicas bajo técnica estéril con anestésico local y/o antiinflamatorio indicado.",
          benef: "Disminución localizada de dolor e inflamación con mejoría funcional.",
          riesgos: "Dolor transitorio posterior a la punción, equimosis, reacción vasovagal, atrofia subcutánea o infección articular poco frecuente.",
          alt: "Analgesia oral/tópica, rehabilitación física o valoración por especialidad."
        },
        biopsia: {
          proc: "Toma de muestra para estudio citológico (Papanicolaou) o biopsia incisional/excisional superficial bajo anestesia local.",
          benef: "Confirmación histopatológica o citológica para normar conducta clínica definitiva.",
          riesgos: "Sangrado leve localizado, molestia pélvica o cutánea pasajera, infección local o necesidad de repetir la toma si la muestra resulta insuficiente.",
          alt: "Vigilancia clínica estrecha o envío directo a unidad hospitalaria."
        },
        libre: { proc: "", benef: "", riesgos: "", alt: "" }
      };

      function validateConsentNom004(input, medico) {
        const missing = [];
        const m = medico || {}, i = input || {};
        if (!m.nombre) missing.push("Nombre del médico (Perfil)");
        if (!m.cedula) missing.push("Cédula profesional (Perfil)");
        if (!i.pacienteNombre) missing.push("Paciente");
        if (!i.diagnostico) missing.push("Diagnóstico clínico");
        if (!i.procedimiento) missing.push("Procedimiento o acto autorizado");
        if (!i.riesgos) missing.push("Riesgos y molestias esperables");
        return missing;
      }

      function buildConsentRecord(opts) {
        const o = opts || {};
        const fn = Math.max(1, Number(o.folioNum) || 1);
        const now = o.now instanceof Date ? o.now : new Date();
        const nowIso = now.toISOString();
        const hora = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
        return {
          formato: "ra-consent",
          version: "1.0.0",
          folio: formatFolioCi(fn),
          fecha: nowIso.slice(0, 10),
          hora,
          creada: nowIso,
          estado: "emitida",
          plantilla: String(o.plantilla || "libre"),
          lugar: String(o.lugar || "").trim(),
          medico: Object.assign({}, o.medico || {}),
          paciente: docPacienteCopy(o.px),
          diagnostico: String(o.diagnostico || "").trim(),
          cie10: String(o.cie10 || "").trim(),
          procedimiento: String(o.procedimiento || "").trim(),
          beneficios: String(o.beneficios || "").trim(),
          riesgos: String(o.riesgos || "").trim(),
          alternativas: String(o.alternativas || "").trim(),
          representante: String(o.representante || "").trim(),
          testigo1: String(o.testigo1 || "").trim(),
          testigo2: String(o.testigo2 || "").trim(),
          observaciones: String(o.observaciones || "").trim()
        };
      }

      function buildConsentPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const ctx = pdfDocBegin(rec, "CARTA DE CONSENTIMIENTO INFORMADO", membreteId, imgs);
        const { doc, L, R } = ctx;
        pdfPatientBlock(ctx);
        if (rec.lugar) pdfField(ctx, "Lugar y fecha de otorgamiento", rec.lugar + " · " + rec.fecha + (rec.hora ? " " + rec.hora + " h" : ""));
        pdfField(ctx, "Diagnóstico clínico", rec.diagnostico + (rec.cie10 ? " (" + rec.cie10 + ")" : ""));
        pdfField(ctx, "Acto o procedimiento médico autorizado", rec.procedimiento);
        if (rec.beneficios) pdfField(ctx, "Beneficios esperados", rec.beneficios);
        pdfField(ctx, "Riesgos y molestias esperables", rec.riesgos);
        if (rec.alternativas) pdfField(ctx, "Alternativas disponibles", rec.alternativas);
        if (rec.observaciones) pdfField(ctx, "Observaciones / aclaraciones", rec.observaciones);
        const decl = "Manifiesto que se me explicó de forma clara, comprensible y oportuna la naturaleza del procedimiento, sus beneficios, riesgos y alternativas, conservando el derecho de revocar este consentimiento en cualquier momento (NOM-004-SSA3-2012 §10.1).";
        pdfField(ctx, "Declaración de voluntad informada", decl);
        pdfEnsure(ctx, 118);
        const midX = (L + R) / 2, colW = (R - L - 24) / 2, rx = L + colW + 24;
        const y1 = ctx.y + 26;
        doc.setDrawColor(130, 130, 130); doc.setLineWidth(0.7);
        doc.line(L, y1, L + colW, y1);
        doc.line(rx, y1, R, y1);
        doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(45, 45, 45);
        doc.text(pdfSafe("Paciente / Rep.: " + (rec.representante || rec.paciente.nombreCompleto)), L, y1 + 11);
        doc.text(pdfSafe("Testigo 1: " + (rec.testigo1 || "Nombre y firma")), rx, y1 + 11);
        const y2 = y1 + 42;
        doc.line(L, y2, L + colW, y2);
        doc.text(pdfSafe("Testigo 2: " + (rec.testigo2 || "Nombre y firma")), L, y2 + 11);
        doc.text(pdfSafe("Nombre y firma de enterado"), rx, y2 + 11);
        ctx.y = y2 + 24;
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 §10.1 · Consentimiento informado");
      }

      function parseTaPair(taStr, taS, taD) {
        if (Number.isFinite(Number(taS)) && Number.isFinite(Number(taD)) && Number(taS) > 0 && Number(taD) > 0) {
          return { taS: Number(taS), taD: Number(taD) };
        }
        const m = String(taStr || "").trim().match(/^(\d{2,3})\s*\/\s*(\d{2,3})$/);
        return m ? { taS: Number(m[1]), taD: Number(m[2]) } : null;
      }

      function extractVitalSeries(pxId, src) {
        if (!pxId) return [];
        const d = src || { notas: stateNotas.items, hc: stateHc.items };
        const pts = [];
        (d.notas || []).forEach((n) => {
          if (!n || n.estado === "anulada" || !n.paciente || n.paciente.id !== pxId || !n.signos) return;
          const sg = n.signos;
          const ta = parseTaPair(sg.ta, null, null);
          const peso = sg.peso !== "" && sg.peso != null ? Number(sg.peso) : null;
          const talla = sg.talla !== "" && sg.talla != null ? Number(sg.talla) : null;
          const imcObj = (sg.imc !== "" && sg.imc != null && Number.isFinite(Number(sg.imc)))
            ? Number(sg.imc)
            : (peso && talla ? (calcImcNota(peso, talla) || {}).imc || null : null);
          const glu = sg.glu !== "" && sg.glu != null && Number.isFinite(Number(sg.glu)) ? Number(sg.glu) : null;
          if (!ta && !imcObj && !peso && glu == null) return;
          pts.push({
            fuente: n.folio || "Nota",
            fecha: n.fecha || "",
            ts: evTsFrom(n, n.fecha, n.hora),
            taS: ta ? ta.taS : null,
            taD: ta ? ta.taD : null,
            peso: Number.isFinite(peso) && peso > 0 ? peso : null,
            imc: Number.isFinite(imcObj) && imcObj > 0 ? Math.round(imcObj * 10) / 10 : null,
            glu
          });
        });
        const hcDoc = d.hc && typeof d.hc === "object" ? d.hc[pxId] : null;
        if (hcDoc && hcDoc.exploracion && hcDoc.exploracion.signos) {
          const hs = hcDoc.exploracion.signos;
          const hIso = String(hcDoc.actualizada || hcDoc.creada || "");
          const ta = parseTaPair(hcDoc.extensiones && hcDoc.extensiones.taTexto, hs.taS, hs.taD);
          const peso = hs.peso_kg != null && Number(hs.peso_kg) > 0 ? Number(hs.peso_kg) : null;
          const imc = hs.imc != null && Number(hs.imc) > 0
            ? Number(hs.imc)
            : (peso && hs.talla_cm && window.RAHC ? window.RAHC.calcIMC(peso, hs.talla_cm) : null);
          const glu = hs.glucosa_mgdl != null && Number.isFinite(Number(hs.glucosa_mgdl)) ? Number(hs.glucosa_mgdl) : null;
          if (ta || imc || peso || glu != null) {
            pts.push({
              fuente: hcDoc.folio || "HC",
              fecha: hIso.slice(0, 10),
              ts: evTsFrom({ creada: hIso }, hIso.slice(0, 10), hIso.slice(11, 16)),
              taS: ta ? ta.taS : null,
              taD: ta ? ta.taD : null,
              peso,
              imc: imc ? Math.round(imc * 10) / 10 : null,
              glu
            });
          }
        }
        pts.sort((a, b) => a.ts - b.ts);
        return pts;
      }

      function renderVitalChartSvg(metric, series) {
        const list = Array.isArray(series) ? series : [];
        let pts = [];
        let title = "", unit = "", refVal = null, refLbl = "";
        if (metric === "imc") {
          pts = list.filter((p) => p.imc != null || p.peso != null).map((p) => ({
            fecha: p.fecha, fuente: p.fuente, v1: p.imc != null ? p.imc : p.peso, isPesoOnly: p.imc == null
          }));
          title = pts.some((p) => p.isPesoOnly) && !pts.some((p) => !p.isPesoOnly) ? "Peso" : "IMC";
          unit = pts.some((p) => !p.isPesoOnly) ? "kg/m²" : "kg";
          if (unit === "kg/m²") { refVal = 25; refLbl = "25"; }
        } else if (metric === "glu") {
          pts = list.filter((p) => p.glu != null).map((p) => ({ fecha: p.fecha, fuente: p.fuente, v1: p.glu }));
          title = "Glucosa capilar/sérica"; unit = "mg/dL"; refVal = 126; refLbl = "126";
        } else {
          pts = list.filter((p) => p.taS != null).map((p) => ({ fecha: p.fecha, fuente: p.fuente, v1: p.taS, v2: p.taD }));
          title = "Tensión arterial (PAS / PAD)"; unit = "mmHg"; refVal = 140; refLbl = "140";
        }
        if (!pts.length) {
          return { html: `<p class="muted" style="margin:2px 0">Sin registros suficientes de ${esc(title)} para graficar.</p>`, count: 0, meta: "" };
        }
        const W = 320, H = 128, L = 34, R = 308, T = 14, B = 104;
        const vals = [];
        pts.forEach((p) => { vals.push(p.v1); if (p.v2 != null) vals.push(p.v2); });
        if (refVal != null) vals.push(refVal);
        let mn = Math.min(...vals), mx = Math.max(...vals);
        if (mx - mn < 10) { mn = Math.max(0, mn - 6); mx += 6; }
        else { mn = Math.max(0, Math.floor(mn - (mx - mn) * 0.14)); mx = Math.ceil(mx + (mx - mn) * 0.12); }
        const spanY = Math.max(1, mx - mn);
        const yOf = (v) => (B - ((v - mn) / spanY) * (B - T)).toFixed(1);
        const xOf = (i) => (pts.length === 1 ? ((L + R) / 2) : (L + (i / (pts.length - 1)) * (R - L))).toFixed(1);

        let linesSvg = `<line x1="${L}" y1="${T}" x2="${L}" y2="${B}" stroke="var(--line)" stroke-width="1"/>` +
          `<line x1="${L}" y1="${B}" x2="${R}" y2="${B}" stroke="var(--line)" stroke-width="1"/>`;
        if (refVal != null) {
          const ry = yOf(refVal);
          linesSvg += `<line x1="${L}" y1="${ry}" x2="${R}" y2="${ry}" stroke="var(--danger-ink)" stroke-width="1" stroke-dasharray="3 3" opacity="0.65"/>` +
            `<text x="${L - 4}" y="${Number(ry) + 3}" text-anchor="end" font-size="9" fill="var(--danger-ink)">${refLbl}</text>`;
        }
        linesSvg += `<text x="${L - 4}" y="${T + 5}" text-anchor="end" font-size="9" fill="var(--muted)">${mx}</text>` +
          `<text x="${L - 4}" y="${B}" text-anchor="end" font-size="9" fill="var(--muted)">${mn}</text>`;

        const p1 = pts.map((p, i) => `${xOf(i)},${yOf(p.v1)}`).join(" ");
        if (pts.length > 1) linesSvg += `<polyline fill="none" stroke="var(--gold)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" points="${p1}"/>`;
        if (metric === "ta" && pts.some((p) => p.v2 != null)) {
          const p2 = pts.filter((p) => p.v2 != null).map((p) => {
            const idx = pts.indexOf(p);
            return `${xOf(idx)},${yOf(p.v2)}`;
          }).join(" ");
          if (pts.filter((p) => p.v2 != null).length > 1) {
            linesSvg += `<polyline fill="none" stroke="var(--ok-ink)" stroke-width="2" stroke-dasharray="4 2" stroke-linecap="round" points="${p2}"/>`;
          }
        }
        pts.forEach((p, i) => {
          const cx = xOf(i), cy = yOf(p.v1);
          linesSvg += `<circle cx="${cx}" cy="${cy}" r="3.5" fill="var(--gold)"/>`;
          if (p.v2 != null) linesSvg += `<circle cx="${cx}" cy="${yOf(p.v2)}" r="3" fill="var(--ok-ink)"/>`;
        });
        const firstF = (pts[0].fecha || "").slice(5), lastF = (pts[pts.length - 1].fecha || "").slice(5);
        linesSvg += `<text x="${L}" y="${H - 6}" font-size="9" fill="var(--muted)">${esc(firstF || pts[0].fuente)}</text>`;
        if (pts.length > 1) linesSvg += `<text x="${R}" y="${H - 6}" text-anchor="end" font-size="9" fill="var(--muted)">${esc(lastF || pts[pts.length - 1].fuente)}</text>`;

        const last = pts[pts.length - 1];
        const ultTxt = last.v2 != null ? `${last.v1}/${last.v2} ${unit}` : `${last.v1} ${unit}`;
        const svgHtml = `<div class="vitals-box"><svg class="vitals-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(title)}">${linesSvg}</svg></div>`;
        return { html: svgHtml, count: pts.length, meta: `${title}: último ${ultTxt} · ${pts.length} registro(s)` };
      }

      function buildResumenClinicoPdfDoc(px, data, sigDataUrl, membreteId, imgs) {
        if (!px) throw new Error("Paciente requerido.");
        const d = data || {
          hc: hcForPatient(px.id),
          notas: stateNotas.items,
          recetas: stateRecetas.items,
          estudios: stateEstudios.items,
          refs: stateRefs.items,
          consents: stateConsent.items
        };
        const today = new Date().toISOString().slice(0, 10);
        const pseudoRec = { folio: "RES-" + today.replace(/-/g, ""), fecha: today, medico: readMedico(), paciente: docPacienteCopy(px) };
        const ctx = pdfDocBegin(pseudoRec, "RESUMEN CLÍNICO DEL EXPEDIENTE", membreteId, imgs);
        pdfPatientBlock(ctx);

        const cond = [
          px.tfg !== null && px.tfg !== undefined && px.tfg !== "" ? "TFG estimada: " + px.tfg + " mL/min" : "",
          px.hepatopatia ? "Hepatopatía crónica" : "",
          px.embarazo ? "Embarazo" : "",
          px.lactancia ? "Lactancia" : ""
        ].filter(Boolean);
        if (cond.length) pdfField(ctx, "Condiciones clínicas especiales", cond.join("  ·  "));

        const hc = d.hc;
        if (hc) {
          const st = hcCompletionStats(hc);
          const dxHc = (Array.isArray(hc.diagnosticos) ? hc.diagnosticos : []).map((x) => x.texto + (x.cie10 && x.cie10.codigo ? " (" + x.cie10.codigo + ")" : "")).filter(Boolean).join("; ");
          const resHc = [
            "Folio " + (hc.folio || "HC-000001") + " (" + st.respondidas + "/" + st.total + " secciones)",
            hc.ahf && hc.ahf.texto ? "AHF: " + hc.ahf.texto : "",
            hc.apnp && hc.apnp.tabaquismo && hc.apnp.tabaquismo.it ? "IT: " + hc.apnp.tabaquismo.it + " pq-año" : "",
            hc.padecimientoActual && hc.padecimientoActual.texto ? "Padecimiento: " + hc.padecimientoActual.texto : "",
            dxHc ? "Dx HC: " + dxHc : ""
          ].filter(Boolean).join("\n");
          pdfField(ctx, "Síntesis de Historia clínica (NOM-004)", resHc);
        }

        const series = extractVitalSeries(px.id, { notas: d.notas, hc: hc ? { [px.id]: hc } : {} });
        if (series.length) {
          const vitLines = series.slice(-5).reverse().map((s) => [
            s.fecha || s.fuente,
            s.taS != null ? "TA " + s.taS + "/" + (s.taD != null ? s.taD : "--") + " mmHg" : "",
            s.peso != null ? "Peso " + s.peso + " kg" : "",
            s.imc != null ? "IMC " + s.imc : "",
            s.glu != null ? "Glucosa " + s.glu + " mg/dL" : ""
          ].filter(Boolean).join(" · "));
          pdfField(ctx, "Últimos registros de signos vitales y somatometría", vitLines.join("\n"));
        }

        const notasPx = (d.notas || []).filter((n) => n && n.paciente && n.paciente.id === px.id && n.estado !== "anulada").slice(0, 5);
        if (notasPx.length) {
          const nTxt = notasPx.map((n) => `${n.folio} (${n.fecha}) · ${n.tipo}: ${n.diagnostico}${n.cie10 ? " (" + n.cie10 + ")" : ""} — ${n.plan || n.subjetivo || ""}`).join("\n");
          pdfField(ctx, "Notas clínicas recientes", nTxt);
        }

        const rxPx = (d.recetas || []).filter((r) => r && r.paciente && r.paciente.id === px.id && r.estado !== "anulada").slice(0, 3);
        if (rxPx.length) {
          const rTxt = rxPx.map((r) => `${r.folio} (${r.fecha}) · ${r.diagnostico}: ${(r.items || []).map((i) => i.gen + " " + i.dosis + " c/" + i.freqH + "h").join("; ")}`).join("\n");
          pdfField(ctx, "Tratamientos prescritos recientes", rTxt);
        }

        const estPx = (d.estudios || []).filter((e) => e && e.paciente && e.paciente.id === px.id).length;
        const refPx = (d.refs || []).filter((r) => r && r.paciente && r.paciente.id === px.id).length;
        const ciPx = (d.consents || []).filter((c) => c && c.paciente && c.paciente.id === px.id).length;
        if (estPx || refPx || ciPx) {
          pdfField(ctx, "Otros documentos archivados en expediente", `Solicitudes de estudios: ${estPx}  ·  Hojas de referencia: ${refPx}  ·  Consentimientos informados: ${ciPx}`);
        }
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · Resumen clínico del expediente");
      }

"""

MODAL_CONSENT_JS = r"""      /* --------------------------------------------------- v1.26 · UI Consentimiento Informado y Resumen Clínico */
      function applyConsentTemplate(tplId) {
        const tpl = CONSENT_TEMPLATES[tplId] || CONSENT_TEMPLATES.libre;
        $("ci-proc").value = tpl.proc || "";
        $("ci-benef").value = tpl.benef || "";
        $("ci-riesgos").value = tpl.riesgos || "";
        $("ci-alt").value = tpl.alt || "";
      }

      function openConsent(dupRec, preferPxId) {
        if (!docUiReady()) return;
        const pid = dupRec && dupRec.paciente ? dupRec.paciente.id : (preferPxId || expPxId || activePxId);
        fillPxSelect($("ci-px"), pid);
        const m = readMedico();
        const g = (id, val) => { $(id).value = val == null ? "" : String(val); };
        g("ci-lugar", dupRec && dupRec.lugar ? dupRec.lugar : [m.unidad, m.domicilio].filter(Boolean).join(", "));
        if (dupRec) {
          $("ci-tpl").value = dupRec.plantilla || "libre";
          g("ci-diag", dupRec.diagnostico || "");
          g("ci-cie10", dupRec.cie10 || "");
          g("ci-proc", dupRec.procedimiento || "");
          g("ci-benef", dupRec.beneficios || "");
          g("ci-riesgos", dupRec.riesgos || "");
          g("ci-alt", dupRec.alternativas || "");
          g("ci-rep", dupRec.representante || "");
          g("ci-test1", dupRec.testigo1 || "");
          g("ci-test2", dupRec.testigo2 || "");
          g("ci-obs", dupRec.observaciones || "");
        } else {
          $("ci-tpl").value = "general";
          applyConsentTemplate("general");
          const px = statePacientes.find((p) => p.id === $("ci-px").value);
          const lastEv = px ? buildPatientTimeline(px.id, "nota")[0] : null;
          g("ci-diag", lastEv && lastEv.raw ? lastEv.raw.diagnostico : "");
          g("ci-cie10", lastEv && lastEv.raw ? lastEv.raw.cie10 : "");
          g("ci-rep", ""); g("ci-test1", ""); g("ci-test2", ""); g("ci-obs", "");
        }
        $("ci-folio-badge").textContent = formatFolioCi(stateConsent.nextFolio);
        $("modal-consent").classList.add("open");
      }

      if ($("btn-go-consent")) $("btn-go-consent").addEventListener("click", () => openConsent(null, null));
      if ($("btn-exp-consent")) $("btn-exp-consent").addEventListener("click", () => openConsent(null, expPxId));
      $("btn-ci-close").addEventListener("click", () => $("modal-consent").classList.remove("open"));
      $("btn-ci-cancel").addEventListener("click", () => $("modal-consent").classList.remove("open"));
      $("ci-tpl").addEventListener("change", () => applyConsentTemplate($("ci-tpl").value));

      $("btn-ci-emit").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        const px = statePacientes.find((p) => p.id === $("ci-px").value);
        const m = readMedico();
        const v = (id) => $(id).value.trim();
        const missing = validateConsentNom004({
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "",
          diagnostico: v("ci-diag"),
          procedimiento: v("ci-proc"),
          riesgos: v("ci-riesgos")
        }, m);
        if (missing.length) { showToast("Falta: " + missing.join(", ")); return; }
        const rec = buildConsentRecord({
          folioNum: stateConsent.nextFolio, px, medico: m, plantilla: $("ci-tpl").value,
          lugar: v("ci-lugar"), diagnostico: v("ci-diag"), cie10: v("ci-cie10"),
          procedimiento: v("ci-proc"), beneficios: v("ci-benef"), riesgos: v("ci-riesgos"),
          alternativas: v("ci-alt"), representante: v("ci-rep"),
          testigo1: v("ci-test1"), testigo2: v("ci-test2"), observaciones: v("ci-obs")
        });
        try {
          const pdf = buildConsentPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
          await saveAndEmitDoc("consent", rec);
          pdf.save(rec.folio + ".pdf");
          activePxId = px.id;
          $("modal-consent").classList.remove("open");
          renderAll();
          showToast(`Consentimiento ${rec.folio} emitido y cifrado.`);
        } catch (e) {
          showToast(e.message || "Error al emitir consentimiento.");
        }
      });

      document.querySelectorAll("#exp-chart-metric [data-metric]").forEach((b) => {
        b.addEventListener("click", () => { expChartMetric = b.dataset.metric || "ta"; renderExpediente(); });
      });
      if ($("btn-exp-resumen")) $("btn-exp-resumen").addEventListener("click", () => {
        const px = statePacientes.find((p) => p.id === expPxId);
        if (!px) return;
        try {
          const pdf = buildResumenClinicoPdfDoc(px, null, stateFirma, readMembrete(), stateImgs);
          pdf.save("RES-" + (px.identificacion && px.identificacion.iniciales ? px.identificacion.iniciales : "PX") + "-" + new Date().toISOString().slice(0, 10) + ".pdf");
          showToast("Resumen clínico PDF descargado.");
        } catch (e) {
          showToast(e.message || "No se pudo generar el resumen.");
        }
      });"""

NEW_TESTS_115_119 = r"""        /* v1.26 · Fase 3 Expediente: Gráficas vitales, Consentimiento NOM-004 y Resumen PDF */
        t("115. v1.26: extractVitalSeries ordena cronológicamente y renderVitalChartSvg genera SVG válido", () => {
          const src = {
            notas: [
              { folio: "N-000002", fecha: "2026-04-10", hora: "11:00", creada: "2026-04-10T11:00:00Z", estado: "emitida", paciente: { id: "px_v" }, signos: { ta: "124/78", peso: "70", talla: "170", imc: "24.2", glu: "102" } },
              { folio: "N-000001", fecha: "2026-04-01", hora: "09:00", creada: "2026-04-01T09:00:00Z", estado: "emitida", paciente: { id: "px_v" }, signos: { ta: "138/88", peso: "72", talla: "170", glu: "118" } },
              { folio: "N-000003", fecha: "2026-04-15", hora: "09:00", creada: "2026-04-15T09:00:00Z", estado: "anulada", paciente: { id: "px_v" }, signos: { ta: "190/110" } }
            ],
            hc: {}
          };
          const s = extractVitalSeries("px_v", src);
          const cTa = renderVitalChartSvg("ta", s);
          const cImc = renderVitalChartSvg("imc", s);
          const cGlu = renderVitalChartSvg("glu", s);
          return s.length === 2 && s[0].taS === 138 && s[1].taS === 124 &&
            cTa.count === 2 && /<svg[\s\S]*<polyline/.test(cTa.html) &&
            cImc.count === 2 && /<svg/.test(cImc.html) &&
            cGlu.count === 2 && /<svg/.test(cGlu.html);
        });

        t("116. v1.26: CONSENT_TEMPLATES (5) y validateConsentNom004 exigen campos obligatorios NOM-004 §10.1", () => {
          const mOk = { nombre: "Dr. Uno", cedula: "1234567" };
          const miss = validateConsentNom004({ pacienteNombre: "Ana", diagnostico: "", procedimiento: "", riesgos: "" }, mOk);
          const ok0 = validateConsentNom004({ pacienteNombre: "Ana", diagnostico: "Dx", procedimiento: "Proc", riesgos: "Riesgo" }, mOk);
          const rec = buildConsentRecord({ folioNum: 1, px: { id: "p1", nombres: "Ana", apellidos: "Gil" }, medico: mOk, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado" });
          return Object.keys(CONSENT_TEMPLATES).length === 5 && miss.length === 3 && ok0.length === 0 &&
            rec.folio === "CI-000001" && rec.formato === "ra-consent";
        });

        await ta("117. v1.26: guarda Consentimiento cifrado en ra_v1_receta_consent y buildConsentPdfDoc válido", () => scratch("clave-ci-117-segura", async () => {
          await createVault("clave-ci-117-segura");
          const px = normalizePaciente({ id: "px_ci1", nombres: "Mateo", apellidos: "Vega", edad: 35, sexo: "M", peso: 75 });
          const m = { nombre: "Dra. Solís", cedula: "9988776", especialidad: "Medicina General", tituloProf: "Médica Cirujana", titulo: "UNAM", unidad: "Consultorio", domicilio: "Centro", tel: "4451112233" };
          const rec = buildConsentRecord({
            folioNum: 1, px, medico: m, plantilla: "proc_menor", lugar: "Uriangato, Gto.",
            diagnostico: "Herida superficial", cie10: "S51.9",
            procedimiento: "Sutura simple SECRET_CI_117", riesgos: "Dolor local, infección",
            beneficios: "Cierre oportuno", alternativas: "Curación abierta",
            representante: "Mateo Vega", testigo1: "Luis Vega", testigo2: "Rosa Pérez"
          });
          await saveAndEmitDoc("consent", rec);
          const rawLs = localStorage.getItem(RK("consent")) || "";
          const pdf = buildConsentPdfDoc(rec, null, "marino", {});
          stateConsent = { nextFolio: 1, items: [] };
          await unlockVault("clave-ci-117-segura", false);
          return !!pdf && pdf.output("arraybuffer").byteLength > 1500 &&
            rawLs.length > 40 && !/SECRET_CI_117|S51\.9|Herida/i.test(rawLs) &&
            stateConsent.items.length === 1 && stateConsent.items[0].folio === "CI-000001";
        }));

        t("118. v1.26: buildResumenClinicoPdfDoc y buildPatientTimeline integran Consentimiento e HC", () => {
          if (!window.jspdf || !window.RAHC) return false;
          const px = normalizePaciente({ id: "px_res", nombres: "Carmen", apellidos: "Luna", edad: 48, sexo: "F", peso: 68, talla: 162, alergiasTxt: "AINEs" });
          const hc = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_res", nombre: "Carmen Luna", iniciales: "CL", edad: 48, sexo: "F", folio: "HC-000001" });
          const ci = buildConsentRecord({ folioNum: 1, px, medico: { nombre: "Dr. Test", cedula: "123456" }, diagnostico: "Artrosis", cie10: "M17", procedimiento: "Infiltración", riesgos: "Dolor" });
          const src = {
            hc: { px_res: hc },
            notas: [{ folio: "N-000001", fecha: "2026-04-02", hora: "10:00", creada: "2026-04-02T10:00:00Z", paciente: { id: "px_res" }, tipo: "Consulta", diagnostico: "Artrosis", cie10: "M17", plan: "Reposo", signos: { ta: "120/80", peso: "68", talla: "162", imc: "25.9" }, estado: "emitida" }],
            recetas: [{ folio: "R-000001", fecha: "2026-04-02", hora: "10:05", creada: "2026-04-02T10:05:00Z", paciente: { id: "px_res" }, diagnostico: "Artrosis", items: [{ gen: "Paracetamol", dosis: "500 mg", freqH: 8 }], estado: "emitida" }],
            estudios: [], refs: [], agenda: [], consents: [ci]
          };
          const tlAll = buildPatientTimeline("px_res", "todo", src);
          const tlCi = buildPatientTimeline("px_res", "consent", src);
          const pdf = buildResumenClinicoPdfDoc(px, { hc, notas: src.notas, recetas: src.recetas, estudios: [], refs: [], consents: [ci] }, null, "marino", {});
          return tlAll.length === 4 && tlCi.length === 1 && tlCi[0].folio === "CI-000001" &&
            !!pdf && pdf.output("arraybuffer").byteLength > 1500;
        });

        await ta("119. v1.26: respaldo cifrado a-v2 conserva ra_v1_receta_consent y UI CIE-10 / gráficas conectados", () => scratch("clave-ci-119-segura", async () => {
          await createVault("clave-ci-119-segura");
          const px = normalizePaciente({ id: "px_bkci", nombres: "Pablo", apellidos: "Ruiz", edad: 41, sexo: "M" });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          const rec = buildConsentRecord({ folioNum: 1, px, medico: { nombre: "Dr. X", cedula: "7654321" }, diagnostico: "Control crónico", cie10: "I10", procedimiento: "Atención general", riesgos: "Ninguno adicional" });
          await saveAndEmitDoc("consent", rec);
          const env = await exportRecetaBackup("respaldo-ci-119");
          localStorage.removeItem(RK("consent"));
          stateConsent = { nextFolio: 1, items: [] };
          await importRecetaBackup(env, "respaldo-ci-119");
          await unlockVault("clave-ci-119-segura", false);
          return $("ci-diag").dataset.cie10Attached === "1" && !!$("modal-consent") &&
            !!$("exp-vitals-acc") && !!$("btn-exp-resumen") &&
            stateConsent.items.length === 1 && stateConsent.items[0].folio === "CI-000001";
        }));"""


def patch_receta_html() -> None:
    p = ROOT / "apps" / "receta" / "index.html"
    s = p.read_text(encoding="utf-8")

    # 1. Version & count headers
    s = replace_exact(
        s,
        "/* Recetario v1.25 · Expediente clínico, HC NOM-004 y Recetario · Tema Base44 (Resident Assist, 100 % offline, sin IA) */",
        "/* Recetario v1.26 · Expediente clínico completo, Gráficas vitales, Consentimiento NOM-004 y Recetario · Tema Base44 (Resident Assist, 100 % offline, sin IA) */",
        "css banner",
    )
    s = replace_exact(s, '<h1>Recetario <span class="spec-pill">v1.25</span></h1>', '<h1>Recetario <span class="spec-pill">v1.26</span></h1>', "h1 version")
    s = replace_exact(s, "<h3>Autodiagnóstico determinístico (114 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (119 pruebas)</h3>", "selftest h3")
    s = replace_exact(s, '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (114)</button>', '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (119)</button>', "selftest btn")
    s = replace_exact(s, '      const VERSION = "1.25";', '      const VERSION = "1.26";', "const VERSION")

    # 2. CSS
    s = replace_exact(
        s,
        """    .grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; }
    @media (max-width: 480px) {
      .grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .hc-sist-row { grid-template-columns: 1fr; gap: 4px; }
    }
  </style>""",
        CSS_V126,
        "css v1.26",
    )

    # 3. HTML: tab-inicio, tab-historial, #modal-expediente, #modal-consent
    s = replace_exact(
        s,
        '          <button type="button" class="btn btn-secondary" id="btn-go-hc"><svg class="ic"><use href="#i-pdf"/></svg> Historia clínica (NOM-004)</button>',
        '          <div class="btn-duo">\n            <button type="button" class="btn btn-secondary" id="btn-go-hc"><svg class="ic"><use href="#i-pdf"/></svg> Historia clínica (NOM-004)</button>\n            <button type="button" class="btn btn-secondary" id="btn-go-consent"><svg class="ic"><use href="#i-pdf"/></svg> Consentimiento informado</button>\n          </div>',
        "inicio btn-go-consent",
    )
    s = replace_exact(
        s,
        '            <button type="button" class="pill" data-kind="hc">Hist. clínica</button>',
        '            <button type="button" class="pill" data-kind="hc">Hist. clínica</button>\n            <button type="button" class="pill" data-kind="consent">Consentimientos</button>',
        "hist kind consent",
    )
    s = replace_exact(
        s,
        '        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-cita"><svg class="ic"><use href="#i-cal"/></svg> Cita</button>\n      </div>\n      <div class="sec-head">',
        """        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-consent">Consentimiento</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-cita"><svg class="ic"><use href="#i-cal"/></svg> Cita</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-resumen"><svg class="ic"><use href="#i-pdf"/></svg> Resumen PDF</button>
      </div>
      <details class="hc-acc" id="exp-vitals-acc">
        <summary><span>Evolución de signos vitales</span><span class="badge" id="exp-vitals-badge">0 registros</span></summary>
        <div class="hc-acc-body">
          <div class="pill-wrap" id="exp-chart-metric" role="group" aria-label="Métrica de evolución">
            <button type="button" class="pill active" data-metric="ta">TA (mmHg)</button>
            <button type="button" class="pill" data-metric="imc">IMC / Peso</button>
            <button type="button" class="pill" data-metric="glu">Glucosa</button>
          </div>
          <div id="exp-chart-host"></div>
          <div id="exp-chart-meta" class="vitals-meta"></div>
        </div>
      </details>
      <div class="sec-head">""",
        "exp modal vitals + consent + resumen",
    )
    s = replace_exact(
        s,
        '        <button type="button" class="pill" data-efilt="cita">Citas</button>',
        '        <button type="button" class="pill" data-efilt="consent">Consent.</button>\n        <button type="button" class="pill" data-efilt="cita">Citas</button>',
        "exp filter consent",
    )
    s = replace_exact(
        s,
        '      <button type="button" class="btn btn-secondary" id="btn-hc-cancel">Cerrar</button>\n    </div>\n  </div>',
        HTML_MODAL_CONSENT,
        "insert modal-consent",
    )

    # 4. State & Vault lifecycle
    s = replace_exact(
        s,
        '      let stateHc = { nextFolio: 1, items: {} }; // v1.25 · ra_v1_receta_hc (cifrada, NOM-004)',
        '      let stateHc = { nextFolio: 1, items: {} }; // v1.25 · ra_v1_receta_hc (cifrada, NOM-004)\n      let stateConsent = { nextFolio: 1, items: [] }; // v1.26 · ra_v1_receta_consent (cifrada)',
        "stateConsent var",
    )
    s = replace_exact(
        s,
        '      let expPxId = null, expFilter = "todo", adendaFolio = null;',
        '      let expPxId = null, expFilter = "todo", expChartMetric = "ta", adendaFolio = null;',
        "expChartMetric var",
    )
    s = replace_exact(
        s,
        '        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas"), RK("hc")];',
        '        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas"), RK("hc"), RK("consent")];',
        "vaultKeyList consent",
    )
    s = replace_exact(
        s,
        '        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, encHc, pinTok = null;',
        '        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, encHc, encConsent, pinTok = null;',
        "createVault decl consent",
    )
    s = replace_exact(
        s,
        '          encHc = await encryptSection("hc", { nextFolio: 1, items: {} }, dek, vId);',
        '          encHc = await encryptSection("hc", { nextFolio: 1, items: {} }, dek, vId);\n          encConsent = await encryptSection("consent", { nextFolio: 1, items: [] }, dek, vId);',
        "createVault encConsent",
    )
    s = replace_exact(
        s,
        '          safeSet(RK("hc"), encHc);',
        '          safeSet(RK("hc"), encHc);\n          safeSet(RK("consent"), encConsent);',
        "createVault safeSet consent",
    )
    s = replace_exact(
        s,
        '        stateNotas = { nextFolio: 1, items: [] };\n        stateHc = { nextFolio: 1, items: {} };',
        '        stateNotas = { nextFolio: 1, items: [] };\n        stateHc = { nextFolio: 1, items: {} };\n        stateConsent = { nextFolio: 1, items: [] };',
        "createVault stateConsent",
    )
    s = replace_exact(
        s,
        '        const hcRaw = await decryptSection("hc", localStorage.getItem(RK("hc")), dek, meta.vaultId, { nextFolio: 1, items: {} });',
        '        const hcRaw = await decryptSection("hc", localStorage.getItem(RK("hc")), dek, meta.vaultId, { nextFolio: 1, items: {} });\n        const consentRaw = await decryptSection("consent", localStorage.getItem(RK("consent")), dek, meta.vaultId, { nextFolio: 1, items: [] });',
        "openWithRawDek decrypt consent",
    )
    s = replace_exact(
        s,
        '        stateHc = normalizeHcState(hcRaw);',
        '        stateHc = normalizeHcState(hcRaw);\n        stateConsent = normalizeDocState(consentRaw);',
        "openWithRawDek stateConsent",
    )
    s = replace_exact(
        s,
        '        stateNotas = { nextFolio: 1, items: [] }; stateHc = { nextFolio: 1, items: {} }; expPxId = null; expFilter = "todo"; adendaFolio = null;',
        '        stateNotas = { nextFolio: 1, items: [] }; stateHc = { nextFolio: 1, items: {} }; stateConsent = { nextFolio: 1, items: [] }; expPxId = null; expFilter = "todo"; expChartMetric = "ta"; adendaFolio = null;',
        "lockVault reset stateConsent",
    )
    s = replace_exact(
        s,
        '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda", "modal-hc"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });',
        '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda", "modal-hc", "modal-consent"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });',
        "lockVault close modal-consent",
    )
    s = replace_exact(
        s,
        """      async function saveAndEmitDoc(section, rec) {
        const cur = section === "estudios" ? stateEstudios : (section === "notas" ? stateNotas : stateRefs);
        const next = nextDocState(cur, rec);
        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada
        if (section === "estudios") stateEstudios = next; else if (section === "notas") stateNotas = next; else stateRefs = next;
      }""",
        """      async function saveAndEmitDoc(section, rec) {
        const cur = section === "estudios" ? stateEstudios : (section === "notas" ? stateNotas : (section === "consent" ? stateConsent : stateRefs));
        const next = nextDocState(cur, rec);
        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada
        if (section === "estudios") stateEstudios = next; else if (section === "notas") stateNotas = next; else if (section === "consent") stateConsent = next; else stateRefs = next;
      }""",
        "saveAndEmitDoc consent",
    )

    # 5. Pure JS + Timeline + Historial + Expediente + Modal JS
    s = replace_exact(
        s,
        '      function evTsFrom(rec, fecha, hora) {',
        FASE3_PURE_JS + '      function evTsFrom(rec, fecha, hora) {',
        "insert FASE3_PURE_JS",
    )
    s = replace_exact(
        s,
        '        const d = src || {\n          hc: stateHc.items, notas: stateNotas.items, recetas: stateRecetas.items,\n          estudios: stateEstudios.items, refs: stateRefs.items, agenda: stateAgenda.items\n        };',
        '        const d = src || {\n          hc: stateHc.items, notas: stateNotas.items, recetas: stateRecetas.items,\n          estudios: stateEstudios.items, refs: stateRefs.items, agenda: stateAgenda.items,\n          consents: stateConsent.items\n        };',
        "buildPatientTimeline src consents",
    )
    s = replace_exact(
        s,
        '        (d.agenda || []).forEach((c) => {',
        """        (d.consents || []).forEach((ci) => {
          if (!ci || !ci.paciente || ci.paciente.id !== pxId) return;
          out.push({
            tipoEv: "consent", ts: evTsFrom(ci, ci.fecha, ci.hora), fecha: ci.fecha || "", hora: ci.hora || "",
            folio: ci.folio, titulo: "Consentimiento · " + (ci.procedimiento ? ci.procedimiento.slice(0, 72) : "Acto médico"),
            resumen: [ci.diagnostico ? ci.diagnostico + (ci.cie10 ? " (" + ci.cie10 + ")" : "") : "", ci.representante ? "Autoriza: " + ci.representante : ""].filter(Boolean).join(" · "),
            estado: ci.estado || "emitida", raw: ci
          });
        });
        (d.agenda || []).forEach((c) => {""",
        "buildPatientTimeline consent items",
    )
    s = replace_exact(
        s,
        '        const n = histKind === "estudios" ? stateEstudios.items.length : histKind === "referencias" ? stateRefs.items.length : histKind === "notas" ? stateNotas.items.length : histKind === "hc" ? Object.keys(stateHc.items || {}).length : stateRecetas.items.length;',
        '        const n = histKind === "estudios" ? stateEstudios.items.length : histKind === "referencias" ? stateRefs.items.length : histKind === "notas" ? stateNotas.items.length : histKind === "hc" ? Object.keys(stateHc.items || {}).length : histKind === "consent" ? stateConsent.items.length : stateRecetas.items.length;',
        "updateHistBadge consent",
    )
    s = replace_exact(
        s,
        '            : histKind === "hc"\n              ? "Historia clínica NOM-004 por paciente (13 secciones cifradas): ábrela para actualizarla o exporta su PDF completo."',
        '            : histKind === "hc"\n              ? "Historia clínica NOM-004 por paciente (13 secciones cifradas): ábrela para actualizarla o exporta su PDF completo."\n              : histKind === "consent"\n                ? "Cartas de consentimiento informado NOM-004 §10.1: puedes reabrir su PDF o duplicar para un nuevo procedimiento."',
        "updateHistBadge hint consent",
    )
    s = replace_exact(
        s,
        '        const isH = histKind === "hc", isE = histKind === "estudios", isN = histKind === "notas";',
        '        const isH = histKind === "hc", isCi = histKind === "consent", isE = histKind === "estudios", isN = histKind === "notas";',
        "renderHistorialDocs flag isCi",
    )
    s = replace_exact(
        s,
        '        const src = isN ? stateNotas.items : (isE ? stateEstudios.items : stateRefs.items);\n        const list = src.filter((r) => !q || (r.folio + " " + r.paciente.nombreCompleto + " " + r.diagnostico).toLowerCase().includes(q));\n        host.innerHTML = list.length ? "" : `<p class="muted">${isN ? "Sin notas clínicas emitidas aún." : (isE ? "Sin solicitudes de estudios emitidas aún." : "Sin hojas de referencia emitidas aún.")}</p>`;',
        '        const src = isN ? stateNotas.items : (isCi ? stateConsent.items : (isE ? stateEstudios.items : stateRefs.items));\n        const list = src.filter((r) => !q || (r.folio + " " + r.paciente.nombreCompleto + " " + r.diagnostico).toLowerCase().includes(q));\n        host.innerHTML = list.length ? "" : `<p class="muted">${isN ? "Sin notas clínicas emitidas aún." : (isCi ? "Sin consentimientos informados emitidos aún." : (isE ? "Sin solicitudes de estudios emitidas aún." : "Sin hojas de referencia emitidas aún."))}</p>`;',
        "renderHistorialDocs src consent",
    )
    s = replace_exact(
        s,
        """            const badge = r.urgencia === "urgente" ? '<span class="badge warn">Urgente</span>' : '<span class="badge ok">Emitida</span>';
            const det = isE ? `${r.estudios.length} estudio(s)` : `Hacia: ${r.establecimientoReceptor}`;
            el.innerHTML = `<div class="sec-head"><strong>${esc(r.folio)} · ${esc(r.paciente.nombreCompleto)}</strong>${badge}</div>
              <div class="muted">${esc(r.fecha)} · ${esc(r.diagnostico)} · ${esc(det)}</div>
              <div class="btn-row">
                <button type="button" class="btn btn-primary btn-sm js-h-pdf">PDF</button>
                <button type="button" class="btn btn-secondary btn-sm js-h-dup">Duplicar</button>
              </div>`;
            el.querySelector(".js-h-pdf").onclick = () => {
              try {
                const d = isE ? buildEstudiosPdfDoc(r, stateFirma, readMembrete(), stateImgs) : buildReferenciaPdfDoc(r, stateFirma, readMembrete(), stateImgs);
                d.save(r.folio + ".pdf");
              } catch (e) { showToast(e.message); }
            };
            el.querySelector(".js-h-dup").onclick = () => { if (isE) openEstudios(r); else openReferencia(r); showToast(`${r.folio} duplicado en borrador.`); };""",
        """            const badge = isCi ? '<span class="badge ok">Emitido</span>' : (r.urgencia === "urgente" ? '<span class="badge warn">Urgente</span>' : '<span class="badge ok">Emitida</span>');
            const det = isCi ? (r.procedimiento || "").slice(0, 70) : (isE ? `${r.estudios.length} estudio(s)` : `Hacia: ${r.establecimientoReceptor}`);
            el.innerHTML = `<div class="sec-head"><strong>${esc(r.folio)} · ${esc(r.paciente.nombreCompleto)}</strong>${badge}</div>
              <div class="muted">${esc(r.fecha)} · ${esc(r.diagnostico)} · ${esc(det)}</div>
              <div class="btn-row">
                <button type="button" class="btn btn-primary btn-sm js-h-pdf">PDF</button>
                <button type="button" class="btn btn-secondary btn-sm js-h-dup">Duplicar</button>
              </div>`;
            el.querySelector(".js-h-pdf").onclick = () => {
              try {
                const d = isCi ? buildConsentPdfDoc(r, stateFirma, readMembrete(), stateImgs) : (isE ? buildEstudiosPdfDoc(r, stateFirma, readMembrete(), stateImgs) : buildReferenciaPdfDoc(r, stateFirma, readMembrete(), stateImgs));
                d.save(r.folio + ".pdf");
              } catch (e) { showToast(e.message); }
            };
            el.querySelector(".js-h-dup").onclick = () => { if (isCi) openConsent(r, r.paciente.id); else if (isE) openEstudios(r); else openReferencia(r); showToast(`${r.folio} duplicado en borrador.`); };""",
        "renderHistorialDocs item consent",
    )

    s = replace_exact(
        s,
        '        document.querySelectorAll("#exp-filter .pill").forEach((b) => b.classList.toggle("active", b.dataset.efilt === expFilter));',
        """        const vSeries = extractVitalSeries(px.id);
        const vChart = renderVitalChartSvg(expChartMetric, vSeries);
        if ($("exp-vitals-badge")) $("exp-vitals-badge").textContent = vSeries.length + (vSeries.length === 1 ? " registro" : " registros");
        if ($("exp-vitals-acc")) $("exp-vitals-acc").open = vSeries.length > 0;
        document.querySelectorAll("#exp-chart-metric .pill").forEach((b) => b.classList.toggle("active", b.dataset.metric === expChartMetric));
        if ($("exp-chart-host")) $("exp-chart-host").innerHTML = vChart.html;
        if ($("exp-chart-meta")) $("exp-chart-meta").textContent = vChart.meta;
        document.querySelectorAll("#exp-filter .pill").forEach((b) => b.classList.toggle("active", b.dataset.efilt === expFilter));""",
        "renderExpediente vitals chart",
    )
    s = replace_exact(
        s,
        '          } else if (ev.tipoEv === "referencia") {',
        """          } else if (ev.tipoEv === "consent") {
            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";
            bPdf.onclick = () => { try { buildConsentPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };
            const bDup = document.createElement("button"); bDup.type = "button"; bDup.className = "btn btn-secondary btn-sm"; bDup.textContent = "Duplicar";
            bDup.onclick = () => openConsent(ev.raw, px.id);
            act.appendChild(bPdf); act.appendChild(bDup);
          } else if (ev.tipoEv === "referencia") {""",
        "renderExpediente consent actions",
    )
    s = replace_exact(
        s,
        '      $("btn-hc-save-only").addEventListener("click", () => handleSaveHc(false));',
        '      $("btn-hc-save-only").addEventListener("click", () => handleSaveHc(false));\n\n' + MODAL_CONSENT_JS,
        "insert MODAL_CONSENT_JS",
    )

    # 6. memSnapshot / memRestore
    s = replace_exact(
        s,
        '          notas: stateNotas, hc: stateHc, expPxId: expPxId, expFilter: expFilter, adendaFolio: adendaFolio, estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,',
        '          notas: stateNotas, hc: stateHc, consent: stateConsent, expPxId: expPxId, expFilter: expFilter, expChartMetric: expChartMetric, adendaFolio: adendaFolio, estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,',
        "memSnapshot consent",
    )
    s = replace_exact(
        s,
        '        stateNotas = s.notas || { nextFolio: 1, items: [] }; stateHc = normalizeHcState(s.hc); expPxId = s.expPxId; expFilter = s.expFilter; adendaFolio = s.adendaFolio; estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;',
        '        stateNotas = s.notas || { nextFolio: 1, items: [] }; stateHc = normalizeHcState(s.hc); stateConsent = normalizeDocState(s.consent); expPxId = s.expPxId; expFilter = s.expFilter; expChartMetric = s.expChartMetric || "ta"; adendaFolio = s.adendaFolio; estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;',
        "memRestore consent",
    )

    # 7. Self tests 115-119 & CIE-10 attach
    s = replace_exact(
        s,
        '        const passCount = res.filter((x) => x.pass).length;',
        NEW_TESTS_115_119 + '\n\n        const passCount = res.filter((x) => x.pass).length;',
        "insert tests 115-119",
    )
    s = replace_exact(
        s,
        '        window.RACIE10.attach({ diagInput: $("hc-dx-input"), codeInput: $("hc-dx-cie10") });',
        '        window.RACIE10.attach({ diagInput: $("hc-dx-input"), codeInput: $("hc-dx-cie10") });\n        window.RACIE10.attach({ diagInput: $("ci-diag"), codeInput: $("ci-cie10") });',
        "RACIE10 attach ci-diag",
    )

    p.write_text(s, encoding="utf-8")


def patch_hub_and_docs() -> None:
    hub = ROOT / "index.html"
    hs = hub.read_text(encoding="utf-8")
    hs = replace_exact(
        hs,
        '          id: "receta",\n          name: "Recetario",\n          appName: "Recetario",\n          version: "v1.25",',
        '          id: "receta",\n          name: "Recetario",\n          appName: "Recetario",\n          version: "v1.26",',
        "hub version",
    )
    hs = replace_exact(
        hs,
        '          tags: ["Expediente + HC NOM-004", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "Estudios · Referencia", "114 pruebas"],',
        '          tags: ["Expediente + HC + CI NOM-004", "Gráficas vitales", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "119 pruebas"],',
        "hub tags",
    )
    hub.write_text(hs, encoding="utf-8")

    cl = ROOT / "CLAUDE.md"
    cs = cl.read_text(encoding="utf-8")
    cs = replace_exact(
        cs,
        '| receta | Recetario | v1.25 | 114 | Propia offline (`ra_v1_receta_*` cifrada, Expediente clínico Fase 1 + Fase 2: vista por paciente, línea de tiempo, notas SOAP NOM-004 con adenda e Historia clínica completa de 13 secciones `RAHC 1.0` con Índice Tabáquico, IMC y PDF multipágina en `ra_v1_receta_hc`, 65 plantillas por padecimiento en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda, CIE-10 OMS y recepción desde especialidades por `sessionStorage["ra_v1_receta_inbox"]`, RACore 1.1, RACIE10 1.0, RAHC 1.0, jsPDF; sin IA) |',
        '| receta | Recetario | v1.26 | 119 | Propia offline (`ra_v1_receta_*` cifrada, Expediente clínico Fase 1–3: vista por paciente, línea de tiempo, gráficas SVG de vitales TA/IMC/glucosa, notas SOAP NOM-004 con adenda, Historia clínica completa 13 secciones `RAHC 1.0` en `ra_v1_receta_hc`, Consentimiento informado NOM-004 §10.1 en `ra_v1_receta_consent` y Resumen clínico PDF; 65 plantillas en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda, CIE-10 OMS y recepción desde especialidades por `sessionStorage["ra_v1_receta_inbox"]`, RACore 1.1, RACIE10 1.0, RAHC 1.0, jsPDF; sin IA) |',
        "claude receta row",
    )
    cl.write_text(cs, encoding="utf-8")

    rm = ROOT / "README.md"
    rs = rm.read_text(encoding="utf-8")
    rs = replace_exact(
        rs,
        '    ├── receta/ Recetario v1.25     (114 pruebas, Expediente + Historia clínica NOM-004 de 13 secciones, notas SOAP con adenda y PDF, bóveda cifrada, 65 plantillas por padecimiento en 11 especialidades vía plantillas.js + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)',
        '    ├── receta/ Recetario v1.26     (119 pruebas, Expediente + Historia clínica NOM-004 + Consentimiento informado + gráficas SVG de vitales + Resumen clínico PDF, notas SOAP con adenda, bóveda cifrada, 65 plantillas en 11 especialidades + «Mis plantillas», CIE-10 OMS, recibe recetas de especialidades, agenda, estudios y referencia, 403 genéricos, sin IA)',
        "readme receta row",
    )
    rm.write_text(rs, encoding="utf-8")


def patch_e2e() -> None:
    p = ROOT / "pruebas" / "e2e_ra.cjs"
    s = p.read_text(encoding="utf-8")
    old_block = r"""  await recPage.click('#btn-exp-close');
  ok('Recetario v1.24: abre Expediente, emite Nota N-000001 con IMC y PDF cifrado en ra_v1_receta_notas sin claro', !!dlNota && /N-000001/.test(expSt.tl) && /E2ENOTA99/.test(expSt.tl) && /IMC:\s*24\.2/.test(expSt.imcTxt) && expSt.lsNotas.length > 30 && !/E2ENOTA99|losart/i.test(expSt.lsNotas), JSON.stringify({ dl: !!dlNota, imc: expSt.imcTxt, hasN: /N-000001/.test(expSt.tl) }));
  ok('Recetario v1.25: Historia clínica HC-000001 con IT 10 pq-año, IMC 24.2 y PDF cifrada en ra_v1_receta_hc', !!dlHc && /HC-000001/.test(hcSt.tl) && /HC \d+\/11/.test(hcSt.sum) && /IT:\s*10/.test(hcSt.itTxt) && /IMC:\s*24\.2/.test(hcSt.imcTxt) && hcSt.lsHc.length > 40 && !/E2EHC99/i.test(hcSt.lsHc), JSON.stringify({ dl: !!dlHc, it: hcSt.itTxt, hasHc: /HC-000001/.test(hcSt.tl) }));
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\d+\/\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 45000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  ok('Recetario v1.25: 65 plantillas en 11 esp., Expediente + HC NOM-004 y 114/114 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /114\/114 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.25')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.25 contiene ra-core-1.1, ra-hc-1.0, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-hc-1.0.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + typeof window.RAHC + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos, 56 plantillas adulto y jsPDF', /^object 1\.1\..* object 403 56 true$/.test(recOff), recOff);
  const ctxRecSw = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxRecSw.route('**/core/**', (q) => q.abort());
  const pRecSw = await ctxRecSw.newPage();
  await pRecSw.goto(BASE + '/apps/receta/'); await pRecSw.waitForTimeout(1200);
  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).includes('receta-assist-v1.25'); } catch (_) { return false; } });"""

    new_block = r"""  // Recetario v1.26: Gráficas SVG de vitales, Consentimiento NOM-004 (CI-000001) y Resumen clínico PDF
  await recPage.click('#btn-exp-consent');
  await recPage.waitForSelector('#modal-consent.open', { timeout: 5000 });
  await recPage.selectOption('#ci-tpl', 'proc_menor');
  await recPage.fill('#ci-diag', 'Herida superficial de antebrazo');
  await recPage.fill('#ci-cie10', 'S51.9');
  await recPage.fill('#ci-obs', 'E2ECI99');
  const [dlCi] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-ci-emit')]);
  await recPage.waitForTimeout(450);
  const [dlRes] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-exp-resumen')]);
  await recPage.waitForTimeout(300);
  const ciSt = await recPage.evaluate(() => ({
    tl: (document.getElementById('exp-timeline') || {}).innerText || '',
    lsCi: localStorage.getItem('ra_v1_receta_consent') || '',
    svgN: document.querySelectorAll('#exp-chart-host svg').length,
    vBadge: (document.getElementById('exp-vitals-badge') || {}).textContent || ''
  }));
  await recPage.click('#btn-exp-close');
  ok('Recetario v1.24: abre Expediente, emite Nota N-000001 con IMC y PDF cifrado en ra_v1_receta_notas sin claro', !!dlNota && /N-000001/.test(expSt.tl) && /E2ENOTA99/.test(expSt.tl) && /IMC:\s*24\.2/.test(expSt.imcTxt) && expSt.lsNotas.length > 30 && !/E2ENOTA99|losart/i.test(expSt.lsNotas), JSON.stringify({ dl: !!dlNota, imc: expSt.imcTxt, hasN: /N-000001/.test(expSt.tl) }));
  ok('Recetario v1.25: Historia clínica HC-000001 con IT 10 pq-año, IMC 24.2 y PDF cifrada en ra_v1_receta_hc', !!dlHc && /HC-000001/.test(hcSt.tl) && /HC \d+\/11/.test(hcSt.sum) && /IT:\s*10/.test(hcSt.itTxt) && /IMC:\s*24\.2/.test(hcSt.imcTxt) && hcSt.lsHc.length > 40 && !/E2EHC99/i.test(hcSt.lsHc), JSON.stringify({ dl: !!dlHc, it: hcSt.itTxt, hasHc: /HC-000001/.test(hcSt.tl) }));
  ok('Recetario v1.26: Gráfica SVG vitales, Consentimiento CI-000001 cifrado y Resumen clínico PDF', !!dlCi && !!dlRes && ciSt.svgN === 1 && /CI-000001/.test(ciSt.tl) && ciSt.lsCi.length > 40 && !/E2ECI99|S51\.9/i.test(ciSt.lsCi), JSON.stringify({ dlCi: !!dlCi, dlRes: !!dlRes, svgN: ciSt.svgN, vBadge: ciSt.vBadge }));
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\d+\/\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 45000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  ok('Recetario v1.26: 65 plantillas en 11 esp., Expediente Fase 1–3 y 119/119 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /119\/119 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.26')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.26 contiene ra-core-1.1, ra-hc-1.0, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-hc-1.0.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));
  await ctx.setOffline(true);
  let recOff = 'sin datos';
  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + typeof window.RAHC + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos, 56 plantillas adulto y jsPDF', /^object 1\.1\..* object 403 56 true$/.test(recOff), recOff);
  const ctxRecSw = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctxRecSw.route('**/core/**', (q) => q.abort());
  const pRecSw = await ctxRecSw.newPage();
  await pRecSw.goto(BASE + '/apps/receta/'); await pRecSw.waitForTimeout(1200);
  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).includes('receta-assist-v1.26'); } catch (_) { return false; } });"""

    s = replace_exact(s, old_block, new_block, "e2e receta v1.26")
    p.write_text(s, encoding="utf-8")


def main() -> None:
    patch_sw()
    patch_receta_html()
    patch_hub_and_docs()
    patch_e2e()
    print("PATCH RECETA v1.26 OK")


if __name__ == "__main__":
    main()
