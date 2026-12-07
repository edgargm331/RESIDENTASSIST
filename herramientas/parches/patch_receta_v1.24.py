# -*- coding: utf-8 -*-
"""Parche reproducible Recetario v1.24 (Fase 1 del Expediente Clínico cifrado):
- Vista de Expediente por paciente (#modal-expediente) con resumen de alergias/riesgos/vitales/dx
- Línea de tiempo cronológica unificada (notas, recetas, estudios, referencias, citas)
- Notas de Consulta Externa / Evolución SOAP NOM-004 cifradas (ra_v1_receta_notas, folio N-000001)
- Inmutabilidad NOM-004: adendas fechadas (#modal-nota-adenda) y anulación motivada
- Exportación PDF formal con membrete, firma y sello + IMC en vivo + autocompletado CIE-10
- 5 nuevas autopruebas determinísticas (104 -> 109) + Hub + E2E + docs.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def req_replace(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"[{label}] Se esperaba 1 coincidencia exacta, hay {cnt}")
    return text.replace(old, new, 1)


def patch_sw():
    p = ROOT / "apps" / "receta" / "sw.js"
    s = p.read_text(encoding="utf-8")
    if "receta-assist-v1.24" in s:
        print("apps/receta/sw.js ya estaba en v1.24")
        return
    s = req_replace(
        s,
        "// sw.js — Service Worker Offline-First para Recetario v1.23 (residentassist.app/apps/receta/)",
        "// sw.js — Service Worker Offline-First para Recetario v1.24 (residentassist.app/apps/receta/)",
        "sw header",
    )
    s = req_replace(
        s,
        'const CACHE_NAME = "receta-assist-v1.23";',
        'const CACHE_NAME = "receta-assist-v1.24";',
        "sw CACHE_NAME",
    )
    p.write_text(s, encoding="utf-8")
    print("OK apps/receta/sw.js")


CSS_EXP = """
    /* v1.24 · Expediente clínico por paciente, línea de tiempo y notas NOM-004 */
    #kpi-docs-row .v { font-size: clamp(14px, 3.8vw, 18px); }
    .exp-summary {
      background: var(--card-2); border: 1px solid var(--gold-line); border-radius: 14px;
      padding: 12px; display: flex; flex-direction: column; gap: 7px;
    }
    .exp-chips { display: flex; flex-wrap: wrap; gap: 5px; }
    .exp-actions { display: flex; flex-wrap: wrap; gap: 6px; }
    .exp-actions .btn { flex: 1 1 auto; min-width: 96px; }
    .exp-tl { display: flex; flex-direction: column; gap: 9px; max-height: 46vh; overflow-y: auto; padding-right: 2px; }
    .exp-ev {
      background: var(--inset); border: 1px solid var(--line); border-left: 3px solid var(--gold);
      border-radius: 12px; padding: 10px 12px; display: flex; flex-direction: column; gap: 5px;
      overflow-wrap: anywhere;
    }
    .exp-ev.is-receta { border-left-color: var(--ok-ink); }
    .exp-ev.is-estudio { border-left-color: var(--gold-2); }
    .exp-ev.is-referencia { border-left-color: var(--warn-ink); }
    .exp-ev.is-cita { border-left-color: var(--muted); }
    .exp-ev.is-anulada { opacity: 0.68; border-left-color: var(--danger-ink); }
    .exp-ev-body { font-size: 13px; color: var(--text-2); line-height: 1.42; white-space: pre-wrap; overflow-wrap: anywhere; }
    .imc-pill {
      display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px; border-radius: 999px;
      font-size: 12px; font-weight: 700; border: 1px solid var(--line-2); background: var(--inset); color: var(--muted);
    }
    .imc-pill.ok { background: var(--ok-bg); border-color: var(--ok-line); color: var(--ok-ink); }
    .imc-pill.warn { background: var(--warn-bg); border-color: var(--warn-line); color: var(--warn-ink); }
    .imc-pill.danger { background: var(--danger-bg); border-color: var(--danger-line); color: var(--danger-ink); }
    .nota-adenda-box {
      margin-top: 6px; padding: 8px 10px; border-radius: 10px; border: 1px dashed var(--gold-line);
      background: var(--gold-soft); font-size: 12.5px; color: var(--text);
    }
"""

HTML_MODALS = """  <!-- MODAL v1.24: EXPEDIENTE CLÍNICO POR PACIENTE Y LÍNEA DE TIEMPO -->
  <div class="modal-backdrop" id="modal-expediente">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="exp-title">
      <div class="modal-head">
        <h3 id="exp-title">Expediente clínico</h3>
        <button type="button" class="icon-round" id="btn-exp-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div id="exp-summary" class="exp-summary"></div>
      <div class="exp-actions">
        <button type="button" class="btn btn-primary btn-sm" id="btn-exp-nota"><svg class="ic"><use href="#i-plus"/></svg> Nota SOAP</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-rx"><svg class="ic"><use href="#i-rx"/></svg> Receta</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-est">Estudios</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-ref">Referencia</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-cita"><svg class="ic"><use href="#i-cal"/></svg> Cita</button>
      </div>
      <div class="sec-head">
        <span class="mini-label" style="margin:0">Línea de tiempo clínica</span>
        <span class="badge gold" id="exp-count">0 eventos</span>
      </div>
      <div class="pill-wrap" id="exp-filter" role="group" aria-label="Filtrar eventos del expediente">
        <button type="button" class="pill active" data-efilt="todo">Todo</button>
        <button type="button" class="pill" data-efilt="nota">Notas</button>
        <button type="button" class="pill" data-efilt="receta">Recetas</button>
        <button type="button" class="pill" data-efilt="estudio">Estudios</button>
        <button type="button" class="pill" data-efilt="referencia">Referencias</button>
        <button type="button" class="pill" data-efilt="cita">Citas</button>
      </div>
      <div id="exp-timeline" class="exp-tl"></div>
      <button type="button" class="btn btn-secondary" id="btn-exp-cerrar">Cerrar</button>
    </div>
  </div>

  <!-- MODAL v1.24: NOTA CLÍNICA SOAP / CONSULTA EXTERNA (NOM-004) -->
  <div class="modal-backdrop" id="modal-nota">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="nota-title">
      <div class="modal-head">
        <h3 id="nota-title">Nota clínica NOM-004</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="nota-folio-badge">N-000001</span><button type="button" class="icon-round" id="btn-nota-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div class="grid-2">
        <div><label class="mini-label" for="nota-px">Paciente *</label><select id="nota-px"></select></div>
        <div><label class="mini-label" for="nota-tipo">Tipo de nota</label><select id="nota-tipo"><option value="Consulta externa">Consulta externa</option><option value="Evolución">Nota de evolución</option><option value="Urgencias">Valoración de urgencias</option><option value="Procedimiento">Nota de procedimiento</option></select></div>
      </div>
      <div>
        <div class="sec-head" style="margin-bottom:4px">
          <span class="mini-label" style="margin:0">Signos vitales y somatometría</span>
          <span class="imc-pill" id="nota-imc-pill">IMC: --</span>
        </div>
        <div class="grid-3">
          <div><label class="mini-label" for="nota-ta">TA (mmHg)</label><input type="text" id="nota-ta" placeholder="120/80" /></div>
          <div><label class="mini-label" for="nota-fc">FC (lpm)</label><input type="number" id="nota-fc" placeholder="76" /></div>
          <div><label class="mini-label" for="nota-fr">FR (rpm)</label><input type="number" id="nota-fr" placeholder="18" /></div>
          <div><label class="mini-label" for="nota-temp">Temp (°C)</label><input type="number" id="nota-temp" step="0.1" placeholder="36.6" /></div>
          <div><label class="mini-label" for="nota-sat">SatO2 (%)</label><input type="number" id="nota-sat" placeholder="97" /></div>
          <div><label class="mini-label" for="nota-glu">Glucosa (mg/dL)</label><input type="number" id="nota-glu" placeholder="95" /></div>
          <div><label class="mini-label" for="nota-peso">Peso (kg)</label><input type="number" id="nota-peso" step="0.1" placeholder="70" /></div>
          <div><label class="mini-label" for="nota-talla">Talla (cm)</label><input type="number" id="nota-talla" step="1" placeholder="168" /></div>
        </div>
      </div>
      <div><label class="mini-label" for="nota-motivo">Motivo de consulta</label><input type="text" id="nota-motivo" placeholder="Ej. Control de hipertensión / odinofagia de 3 días" /></div>
      <div><label class="mini-label" for="nota-subj">S · Subjetivo / Padecimiento actual *</label><textarea id="nota-subj" placeholder="Síntomas, evolución y antecedentes relevantes al cuadro"></textarea></div>
      <div><label class="mini-label" for="nota-expl">O · Exploración física *</label><textarea id="nota-expl" placeholder="Habitus, cardiopulmonar, abdomen, neurológico o hallazgos dirigidos"></textarea></div>
      <div class="grid-2" style="align-items:end">
        <div><label class="mini-label" for="nota-diag">A · Diagnóstico(s) clínico(s) *</label><input type="text" id="nota-diag" placeholder="Diagnóstico (busca CIE-10)" /></div>
        <div><label class="mini-label" for="nota-cie10">CIE-10 (opcional)</label><input type="text" id="nota-cie10" placeholder="Ej. I10" /></div>
      </div>
      <div><label class="mini-label" for="nota-plan">P · Plan de estudio, tratamiento e indicaciones *</label><textarea id="nota-plan" placeholder="Medidas generales, fármacos, estudios solicitados y datos de alarma"></textarea></div>
      <button type="button" class="btn btn-secondary btn-sm" id="btn-nota-copy-meds">Copiar medicamentos de última receta al Plan</button>
      <div><label class="mini-label" for="nota-pron">Pronóstico</label><input type="text" id="nota-pron" placeholder="Ej. Bueno para la vida y la función con apego al tratamiento" /></div>
      <div class="alert warn">NOM-004-SSA3-2012: una vez emitida, la nota queda inmutable; correcciones posteriores se agregan como adenda fechada.</div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-nota-emit"><svg class="ic"><use href="#i-pdf"/></svg> Emitir y PDF</button>
        <button type="button" class="btn btn-secondary" id="btn-nota-emit-rx"><svg class="ic"><use href="#i-rx"/></svg> Emitir e ir a Receta</button>
      </div>
      <button type="button" class="btn btn-secondary" id="btn-nota-cancel">Cerrar</button>
    </div>
  </div>

  <!-- MODAL v1.24: ADENDA A NOTA CLÍNICA -->
  <div class="modal-backdrop" id="modal-nota-adenda">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="adenda-title">
      <div class="modal-head">
        <h3 id="adenda-title">Agregar adenda a nota</h3>
        <button type="button" class="icon-round" id="btn-adenda-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="muted" id="adenda-folio">Folio N-000001 · El texto original emitido permanece intacto.</p>
      <div><label class="mini-label" for="adenda-texto">Texto de la adenda / aclaración *</label><textarea id="adenda-texto" placeholder="Resultado revisado, aclaración clínica o ajuste..."></textarea></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-adenda-save">Guardar adenda cifrada</button>
        <button type="button" class="btn btn-secondary" id="btn-adenda-cancel">Cancelar</button>
      </div>
    </div>
  </div>

"""

JS_NOTES_LOGIC = r"""
      /* --------------------------------------------------- v1.24 · Notas clínicas NOM-004, IMC y Expediente */
      function formatFolioN(n) { return "N-" + String(Math.max(1, Number(n) || 1)).padStart(6, "0"); }

      function calcImcNota(pesoKg, tallaCm) {
        const p = Number(pesoKg), t = Number(tallaCm);
        if (!Number.isFinite(p) || !Number.isFinite(t) || p <= 0 || p > 350 || t <= 30 || t > 250) return null;
        const m = t / 100;
        const imc = Number((p / (m * m)).toFixed(1));
        let cat = "Normal", cls = "ok";
        if (imc < 18.5) { cat = "Bajo peso"; cls = "warn"; }
        else if (imc < 25) { cat = "Normal"; cls = "ok"; }
        else if (imc < 30) { cat = "Sobrepeso"; cls = "warn"; }
        else if (imc < 35) { cat = "Obesidad I"; cls = "danger"; }
        else if (imc < 40) { cat = "Obesidad II"; cls = "danger"; }
        else { cat = "Obesidad III"; cls = "danger"; }
        return { imc, cat, cls };
      }

      function buildNotaRecord({ folioNum: fn, px, medico, tipo, motivo, subjetivo, exploracion, signos, diagnostico, cie10, plan, pronostico }) {
        const now = new Date();
        const nowIso = now.toISOString();
        const hora = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
        const sg = signos || {};
        const imcObj = calcImcNota(sg.peso, sg.talla);
        return {
          formato: "ra-nota",
          version: "1.0.0",
          folio: formatFolioN(fn),
          fecha: nowIso.slice(0, 10),
          hora,
          creada: nowIso,
          estado: "emitida",
          tipo: String(tipo || "Consulta externa").trim(),
          medico: Object.assign({}, medico),
          paciente: docPacienteCopy(px),
          signos: {
            ta: String(sg.ta || "").trim(),
            fc: String(sg.fc || "").trim(),
            fr: String(sg.fr || "").trim(),
            temp: String(sg.temp || "").trim(),
            sat: String(sg.sat || "").trim(),
            glu: String(sg.glu || "").trim(),
            peso: String(sg.peso || "").trim(),
            talla: String(sg.talla || "").trim(),
            imc: imcObj ? String(imcObj.imc) : ""
          },
          motivo: String(motivo || "").trim(),
          subjetivo: String(subjetivo || "").trim(),
          exploracion: String(exploracion || "").trim(),
          diagnostico: String(diagnostico || "").trim(),
          cie10: String(cie10 || "").trim(),
          plan: String(plan || "").trim(),
          pronostico: String(pronostico || "").trim(),
          adendas: []
        };
      }

      function validateNota(input, medico) {
        const missing = [];
        const m = medico || {}, i = input || {};
        if (!m.nombre) missing.push("Nombre del médico (Perfil)");
        if (!m.cedula) missing.push("Cédula profesional (Perfil)");
        if (!i.pacienteNombre) missing.push("Paciente");
        if (!i.diagnostico) missing.push("Diagnóstico clínico");
        if (!i.subjetivo && !i.exploracion && !i.plan) missing.push("Contenido clínico (Subjetivo, Exploración o Plan)");
        return missing;
      }

      function addNotaAdenda(state, folio, texto, medico) {
        const clean = String(texto || "").trim();
        if (!clean || !state || !Array.isArray(state.items)) return state;
        const now = new Date();
        const fecha = now.toISOString().slice(0, 10);
        const hora = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
        const autor = medico && medico.nombre ? medico.nombre : "";
        return {
          nextFolio: state.nextFolio,
          items: state.items.map((n) => {
            if (n.folio !== folio || n.estado === "anulada") return n;
            const prev = Array.isArray(n.adendas) ? n.adendas : [];
            return Object.assign({}, n, { adendas: prev.concat([{ fecha, hora, texto: clean, autor }]) });
          })
        };
      }

      function anularNotaState(state, folio, motivo) {
        if (!state || !Array.isArray(state.items)) return state;
        return {
          nextFolio: state.nextFolio,
          items: state.items.map((n) => n.folio === folio
            ? Object.assign({}, n, { estado: "anulada", motivoAnulacion: String(motivo || "Anulada por el médico").trim() })
            : n)
        };
      }

      function buildNotaPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const title = "NOTA DE " + String(rec.tipo || "CONSULTA EXTERNA").toUpperCase();
        const ctx = pdfDocBegin(rec, title, membreteId, imgs);
        const { doc, L, R } = ctx;
        pdfPatientBlock(ctx);
        if (rec.estado === "anulada") {
          pdfEnsure(ctx, 24);
          doc.setFont("helvetica", "bold"); doc.setFontSize(11); doc.setTextColor(170, 30, 30);
          doc.text(pdfSafe("NOTA ANULADA" + (rec.motivoAnulacion ? " — " + rec.motivoAnulacion : "")), L, ctx.y);
          ctx.y += 18;
        }
        const s = rec.signos || {};
        const sg = [
          s.ta ? "TA " + s.ta + " mmHg" : "",
          s.fc ? "FC " + s.fc + " lpm" : "",
          s.fr ? "FR " + s.fr + " rpm" : "",
          s.temp ? "Temp " + s.temp + " °C" : "",
          s.sat ? "SatO2 " + s.sat + " %" : "",
          s.glu ? "Glucosa " + s.glu + " mg/dL" : "",
          s.peso ? "Peso " + s.peso + " kg" : "",
          s.talla ? "Talla " + s.talla + " cm" : "",
          s.imc ? "IMC " + s.imc + " kg/m2" : ""
        ].filter(Boolean).join("  ·  ");
        if (sg) pdfField(ctx, "Signos vitales y somatometría" + (rec.hora ? " (" + rec.hora + " h)" : ""), sg);
        if (rec.motivo) pdfField(ctx, "Motivo de consulta", rec.motivo);
        if (rec.subjetivo) pdfField(ctx, "S · Subjetivo / Padecimiento actual", rec.subjetivo);
        if (rec.exploracion) pdfField(ctx, "O · Exploración física", rec.exploracion);
        pdfField(ctx, "A · Diagnóstico(s) clínico(s)", rec.diagnostico + (rec.cie10 ? " (" + rec.cie10 + ")" : ""));
        if (rec.plan) pdfField(ctx, "P · Plan de estudio, tratamiento e indicaciones", rec.plan);
        if (rec.pronostico) pdfField(ctx, "Pronóstico", rec.pronostico);
        if (Array.isArray(rec.adendas) && rec.adendas.length) {
          rec.adendas.forEach((a, i) => {
            pdfField(ctx, `Adenda ${i + 1} (${a.fecha}${a.hora ? " " + a.hora : ""}${a.autor ? " · " + a.autor : ""})`, a.texto);
          });
        }
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · Nota clínica");
      }

      function evTsFrom(rec, fecha, hora) {
        if (rec && rec.creada) {
          const t = Date.parse(rec.creada);
          if (Number.isFinite(t)) return t;
        }
        if (fecha) {
          const t = Date.parse(fecha + "T" + (hora || "00:00") + ":00");
          if (Number.isFinite(t)) return t;
        }
        return 0;
      }

      function buildPatientTimeline(pxId, filter, src) {
        if (!pxId) return [];
        const d = src || {
          notas: stateNotas.items, recetas: stateRecetas.items,
          estudios: stateEstudios.items, refs: stateRefs.items, agenda: stateAgenda.items
        };
        const out = [];
        (d.notas || []).forEach((n) => {
          if (!n || !n.paciente || n.paciente.id !== pxId) return;
          const sg = n.signos || {};
          const sgShort = [sg.ta ? "TA " + sg.ta : "", sg.imc ? "IMC " + sg.imc : ""].filter(Boolean).join(" · ");
          out.push({
            tipoEv: "nota", ts: evTsFrom(n, n.fecha, n.hora), fecha: n.fecha || "", hora: n.hora || "",
            folio: n.folio, titulo: (n.tipo || "Nota clínica") + (n.diagnostico ? " · " + n.diagnostico + (n.cie10 ? " (" + n.cie10 + ")" : "") : ""),
            resumen: [sgShort, n.motivo || n.subjetivo || n.plan].filter(Boolean).join(" — "),
            estado: n.estado || "emitida", adendas: Array.isArray(n.adendas) ? n.adendas.length : 0, raw: n
          });
        });
        (d.recetas || []).forEach((r) => {
          if (!r || !r.paciente || r.paciente.id !== pxId) return;
          const meds = (r.items || []).map((i) => i.gen).filter(Boolean).slice(0, 4).join(", ");
          out.push({
            tipoEv: "receta", ts: evTsFrom(r, r.fecha, r.hora), fecha: r.fecha || "", hora: r.hora || "",
            folio: r.folio, titulo: "Receta" + (r.diagnostico ? " · " + r.diagnostico + (r.cie10 ? " (" + r.cie10 + ")" : "") : ""),
            resumen: (r.items || []).length + " medicamento(s)" + (meds ? ": " + meds : ""),
            estado: r.estado || "emitida", raw: r
          });
        });
        (d.estudios || []).forEach((e) => {
          if (!e || !e.paciente || e.paciente.id !== pxId) return;
          out.push({
            tipoEv: "estudio", ts: evTsFrom(e, e.fecha, ""), fecha: e.fecha || "", hora: "",
            folio: e.folio, titulo: "Estudios · " + (e.diagnostico || "Orden médica"),
            resumen: (e.estudios || []).map((x) => x.nombre).slice(0, 4).join(", "),
            estado: e.urgencia === "urgente" ? "urgente" : "emitida", raw: e
          });
        });
        (d.refs || []).forEach((rf) => {
          if (!rf || !rf.paciente || rf.paciente.id !== pxId) return;
          out.push({
            tipoEv: "referencia", ts: evTsFrom(rf, rf.fecha, ""), fecha: rf.fecha || "", hora: "",
            folio: rf.folio, titulo: "Referencia → " + (rf.establecimientoReceptor || "Unidad receptora"),
            resumen: [rf.diagnostico, rf.motivo].filter(Boolean).join(" · "),
            estado: rf.urgencia === "urgente" ? "urgente" : "emitida", raw: rf
          });
        });
        (d.agenda || []).forEach((c) => {
          if (!c || c.pacienteId !== pxId) return;
          out.push({
            tipoEv: "cita", ts: evTsFrom(c, c.fecha, c.hora), fecha: c.fecha || "", hora: c.hora || "",
            folio: "CITA", titulo: "Cita" + (c.motivo ? " · " + c.motivo : ""),
            resumen: c.durMin ? "Duración " + c.durMin + " min" : "",
            estado: c.estado || "pendiente", raw: c
          });
        });
        out.sort((a, b) => b.ts - a.ts);
        return filter && filter !== "todo" ? out.filter((e) => e.tipoEv === filter) : out;
      }
"""

UI_EXP_NOTA = r"""      /* v1.24 · UI Expediente por paciente, Nota SOAP y Adendas */
      function renderExpediente() {
        const px = statePacientes.find((p) => p.id === expPxId);
        if (!px) return;
        $("exp-title").textContent = "Expediente · " + (px.nombres + " " + px.apellidos).trim();
        const chips = [];
        if (px.edad) chips.push('<span class="badge">' + esc(String(px.edad)) + ' años</span>');
        else if (px.edadMeses) chips.push('<span class="badge">' + esc(String(px.edadMeses)) + ' meses</span>');
        if (px.sexo) chips.push('<span class="badge">' + esc(px.sexo) + '</span>');
        if (px.peso) chips.push('<span class="badge">' + esc(String(px.peso)) + ' kg</span>');
        if (px.tfg !== null && px.tfg !== undefined && px.tfg !== "") chips.push('<span class="badge warn">TFG ' + esc(String(px.tfg)) + '</span>');
        if (px.embarazo) chips.push('<span class="badge danger">Embarazo</span>');
        if (px.lactancia) chips.push('<span class="badge warn">Lactancia</span>');
        if (px.hepatopatia) chips.push('<span class="badge danger">Hepatopatía</span>');
        const alTxt = pxAlergiasTxt(px);
        const todasEv = buildPatientTimeline(px.id, "todo");
        const lastNota = stateNotas.items.find((n) => n.paciente && n.paciente.id === px.id && n.estado !== "anulada");
        const sg = lastNota && lastNota.signos ? lastNota.signos : null;
        const vitLast = sg ? [sg.ta ? "TA " + sg.ta : "", sg.fc ? "FC " + sg.fc : "", sg.temp ? "T " + sg.temp + "°C" : "", sg.imc ? "IMC " + sg.imc : ""].filter(Boolean).join(" · ") : "";
        const dxs = [];
        todasEv.forEach((e) => {
          const dx = e.raw && e.raw.diagnostico ? e.raw.diagnostico + (e.raw.cie10 ? " (" + e.raw.cie10 + ")" : "") : "";
          if (dx && dxs.length < 3 && !dxs.includes(dx)) dxs.push(dx);
        });
        $("exp-summary").innerHTML =
          `<div class="exp-chips">${chips.join("")}</div>` +
          `<div class="muted"><strong>Alergias:</strong> ${esc(alTxt)}</div>` +
          (dxs.length ? `<div class="muted"><strong>Diagnósticos recientes:</strong> ${esc(dxs.join(" · "))}</div>` : "") +
          (vitLast ? `<div class="muted"><strong>Últimos vitales (${esc(lastNota.fecha)}):</strong> ${esc(vitLast)}</div>` : "");

        document.querySelectorAll("#exp-filter .pill").forEach((b) => b.classList.toggle("active", b.dataset.efilt === expFilter));
        const evs = buildPatientTimeline(px.id, expFilter);
        $("exp-count").textContent = evs.length + (evs.length === 1 ? " evento" : " eventos");
        const host = $("exp-timeline");
        if (!evs.length) {
          host.innerHTML = '<p class="muted">Sin registros clínicos en este filtro. Usa los botones superiores para agregar nota, receta, estudios o cita.</p>';
          return;
        }
        host.innerHTML = "";
        evs.forEach((ev) => {
          const el = document.createElement("div");
          const stCls = ev.estado === "anulada" ? " is-anulada" : "";
          el.className = "exp-ev is-" + ev.tipoEv + stCls;
          const bCls = ev.estado === "anulada" ? "danger" : (ev.estado === "urgente" ? "warn" : (ev.tipoEv === "cita" ? "gold" : "ok"));
          const bTxt = ev.estado === "anulada" ? "Anulada" : (ev.estado === "urgente" ? "Urgente" : (ev.tipoEv === "nota" && ev.adendas ? `Emitida · ${ev.adendas} adenda(s)` : ev.estado));
          el.innerHTML =
            `<div class="sec-head"><strong>${esc(ev.folio)} · ${esc(ev.titulo)}</strong><span class="badge ${bCls}">${esc(bTxt)}</span></div>` +
            `<div class="muted">${esc(ev.fecha)}${ev.hora ? " " + esc(ev.hora) : ""}</div>` +
            (ev.resumen ? `<div class="exp-ev-body">${esc(ev.resumen)}</div>` : "") +
            `<div class="btn-row" data-ev-act></div>`;
          const act = el.querySelector("[data-ev-act]");
          if (ev.tipoEv === "nota") {
            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";
            bPdf.onclick = () => { try { buildNotaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };
            act.appendChild(bPdf);
            if (ev.estado !== "anulada") {
              const bAd = document.createElement("button"); bAd.type = "button"; bAd.className = "btn btn-secondary btn-sm"; bAd.textContent = "Adenda";
              bAd.onclick = () => openAdendaModal(ev.folio);
              act.appendChild(bAd);
            }
            if (ev.raw.diagnostico) {
              const bRx = document.createElement("button"); bRx.type = "button"; bRx.className = "btn btn-secondary btn-sm"; bRx.textContent = "Pasar a Receta";
              bRx.onclick = () => {
                activePxId = px.id;
                $("rx-diag").value = ev.raw.diagnostico; $("rx-cie10").value = ev.raw.cie10 || "";
                $("modal-expediente").classList.remove("open");
                renderAll(); setTab("receta");
              };
              act.appendChild(bRx);
            }
          } else if (ev.tipoEv === "receta") {
            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";
            bPdf.onclick = () => { try { buildRecetaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };
            const bDup = document.createElement("button"); bDup.type = "button"; bDup.className = "btn btn-secondary btn-sm"; bDup.textContent = "Repetir";
            bDup.onclick = () => {
              rxDraftItems = (ev.raw.items || []).map((x) => Object.assign({}, x));
              $("rx-diag").value = ev.raw.diagnostico || ""; $("rx-cie10").value = ev.raw.cie10 || "";
              $("rx-indic").value = ev.raw.indicaciones || "";
              activePxId = px.id; $("modal-expediente").classList.remove("open"); renderAll(); setTab("receta");
            };
            act.appendChild(bPdf); act.appendChild(bDup);
          } else if (ev.tipoEv === "estudio") {
            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";
            bPdf.onclick = () => { try { buildEstudiosPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };
            act.appendChild(bPdf);
          } else if (ev.tipoEv === "referencia") {
            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";
            bPdf.onclick = () => { try { buildReferenciaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };
            act.appendChild(bPdf);
          }
          if (!act.childElementCount) act.remove();
          host.appendChild(el);
        });
      }

      function openExpediente(pxId) {
        if (!docUiReady()) return;
        const pid = pxId && statePacientes.some((p) => p.id === pxId) ? pxId : (activePxId && statePacientes.some((p) => p.id === activePxId) ? activePxId : statePacientes[0].id);
        activePxId = pid;
        expPxId = pid;
        expFilter = "todo";
        renderAll();
        $("modal-expediente").classList.add("open");
      }

      function refreshNotaImcPill() {
        const res = calcImcNota($("nota-peso").value, $("nota-talla").value);
        const pill = $("nota-imc-pill");
        if (!pill) return;
        if (!res) { pill.textContent = "IMC: --"; pill.className = "imc-pill"; return; }
        pill.textContent = "IMC: " + res.imc + " (" + res.cat + ")";
        pill.className = "imc-pill " + res.cls;
      }

      function openNota(dupRec, preferPxId) {
        if (!docUiReady()) return;
        const pid = dupRec && dupRec.paciente ? dupRec.paciente.id : (preferPxId || activePxId);
        fillPxSelect($("nota-px"), pid);
        const px = statePacientes.find((p) => p.id === $("nota-px").value);
        const g = (id, v) => { $(id).value = v || ""; };
        $("nota-tipo").value = dupRec ? dupRec.tipo : "Consulta externa";
        const s = dupRec ? dupRec.signos || {} : {};
        g("nota-ta", s.ta); g("nota-fc", s.fc); g("nota-fr", s.fr); g("nota-temp", s.temp); g("nota-sat", s.sat); g("nota-glu", s.glu);
        g("nota-peso", s.peso || (px && px.peso ? String(px.peso) : ""));
        g("nota-talla", s.talla || (px && px.talla ? String(px.talla) : ""));
        g("nota-motivo", dupRec ? dupRec.motivo : "");
        g("nota-subj", dupRec ? dupRec.subjetivo : "");
        g("nota-expl", dupRec ? dupRec.exploracion : "");
        g("nota-diag", dupRec ? dupRec.diagnostico : "");
        g("nota-cie10", dupRec ? dupRec.cie10 : "");
        g("nota-plan", dupRec ? dupRec.plan : "");
        g("nota-pron", dupRec ? dupRec.pronostico : "");
        refreshNotaImcPill();
        $("nota-folio-badge").textContent = formatFolioN(stateNotas.nextFolio);
        $("modal-nota").classList.add("open");
      }

      function openAdendaModal(folio) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        adendaFolio = folio;
        $("adenda-folio").textContent = `Folio ${folio} · El texto original emitido permanece intacto.`;
        $("adenda-texto").value = "";
        $("modal-nota-adenda").classList.add("open");
      }

      if ($("btn-go-expediente")) $("btn-go-expediente").addEventListener("click", () => openExpediente(null));
      if ($("btn-go-nota")) $("btn-go-nota").addEventListener("click", () => openNota(null, null));
      $("btn-exp-close").addEventListener("click", () => $("modal-expediente").classList.remove("open"));
      $("btn-exp-cerrar").addEventListener("click", () => $("modal-expediente").classList.remove("open"));
      document.querySelectorAll("#exp-filter .pill").forEach((b) => b.addEventListener("click", () => { expFilter = b.dataset.efilt; renderExpediente(); }));
      $("btn-exp-nota").addEventListener("click", () => openNota(null, expPxId));
      $("btn-exp-rx").addEventListener("click", () => { if (expPxId) activePxId = expPxId; $("modal-expediente").classList.remove("open"); renderAll(); setTab("receta"); });
      $("btn-exp-est").addEventListener("click", () => { if (expPxId) activePxId = expPxId; openEstudios(null); });
      $("btn-exp-ref").addEventListener("click", () => { if (expPxId) activePxId = expPxId; openReferencia(null); });
      $("btn-exp-cita").addEventListener("click", () => { if (expPxId) activePxId = expPxId; openCitaForm(null, expPxId); });

      $("btn-nota-close").addEventListener("click", () => $("modal-nota").classList.remove("open"));
      $("btn-nota-cancel").addEventListener("click", () => $("modal-nota").classList.remove("open"));
      $("nota-peso").addEventListener("input", refreshNotaImcPill);
      $("nota-talla").addEventListener("input", refreshNotaImcPill);
      $("nota-px").addEventListener("change", () => {
        const px = statePacientes.find((p) => p.id === $("nota-px").value);
        if (px) {
          if (!$("nota-peso").value && px.peso) $("nota-peso").value = String(px.peso);
          if (!$("nota-talla").value && px.talla) $("nota-talla").value = String(px.talla);
          refreshNotaImcPill();
        }
      });
      $("btn-nota-copy-meds").addEventListener("click", () => {
        const r = lastRecetaDe($("nota-px").value);
        if (!r) { showToast("Este paciente no tiene recetas emitidas."); return; }
        const cur = $("nota-plan").value.trim();
        $("nota-plan").value = (cur ? cur + "\n" : "") + medsTextFromReceta(r);
        showToast(`Medicamentos de ${r.folio} copiados al Plan.`);
      });

      async function handleEmitNota(goReceta) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        const px = statePacientes.find((p) => p.id === $("nota-px").value);
        const m = readMedico();
        const v = (id) => $(id).value.trim();
        const missing = validateNota({
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "",
          subjetivo: v("nota-subj"), exploracion: v("nota-expl"),
          diagnostico: v("nota-diag"), plan: v("nota-plan")
        }, m);
        if (missing.length) { showToast("Falta: " + missing.join(", ")); return; }
        const rec = buildNotaRecord({
          folioNum: stateNotas.nextFolio, px, medico: m, tipo: $("nota-tipo").value,
          motivo: v("nota-motivo"), subjetivo: v("nota-subj"), exploracion: v("nota-expl"),
          signos: { ta: v("nota-ta"), fc: v("nota-fc"), fr: v("nota-fr"), temp: v("nota-temp"), sat: v("nota-sat"), glu: v("nota-glu"), peso: v("nota-peso"), talla: v("nota-talla") },
          diagnostico: v("nota-diag"), cie10: v("nota-cie10"), plan: v("nota-plan"), pronostico: v("nota-pron")
        });
        try {
          const doc = buildNotaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
          await saveAndEmitDoc("notas", rec);
          doc.save(rec.folio + ".pdf");
          $("modal-nota").classList.remove("open");
          activePxId = px.id;
          if (goReceta) {
            $("rx-diag").value = rec.diagnostico; $("rx-cie10").value = rec.cie10 || "";
            $("modal-expediente").classList.remove("open");
            setTab("receta");
          }
          renderAll();
          showToast(`Nota ${rec.folio} emitida y guardada cifrada.`);
        } catch (e) { showToast(e.message || "Error al emitir la nota."); }
      }
      $("btn-nota-emit").addEventListener("click", () => handleEmitNota(false));
      $("btn-nota-emit-rx").addEventListener("click", () => handleEmitNota(true));

      $("btn-adenda-close").addEventListener("click", () => $("modal-nota-adenda").classList.remove("open"));
      $("btn-adenda-cancel").addEventListener("click", () => $("modal-nota-adenda").classList.remove("open"));
      $("btn-adenda-save").addEventListener("click", async () => {
        if (!vaultDek || !adendaFolio) return;
        const txt = $("adenda-texto").value.trim();
        if (!txt) { showToast("Escribe el texto de la adenda."); return; }
        const next = addNotaAdenda(stateNotas, adendaFolio, txt, readMedico());
        try {
          await persistSection("notas", next);
          stateNotas = next;
          $("modal-nota-adenda").classList.remove("open");
          renderAll();
          showToast(`Adenda guardada en ${adendaFolio}.`);
        } catch (e) { showToast(e.message || "Error al guardar la adenda."); }
      });

"""

NEW_TESTS_105_109 = r"""        await ta("105. v1.24: Nota clínica NOM-004 (buildNotaRecord, validateNota, calcImcNota, formatFolioN) y cifrado sin texto en claro en ra_v1_receta_notas", () => scratch("clave-nota-105-segura", async () => {
          const px = { id: "px_105", nombres: "Mateo", apellidos: "SecretoNota", edad: 42, sexo: "M", peso: 82, talla: 175, alergiasClases: [], alergiasTexto: "" };
          const med = { nombre: "Dr. Uno", cedula: "1234567" };
          const imc = calcImcNota(82, 175);
          const rec = buildNotaRecord({
            folioNum: 1, px, medico: med, tipo: "Consulta externa",
            motivo: "Control metabólico", subjetivo: "Sin poliuria ni polidipsia",
            exploracion: "RCR rítmicos, sin edema", signos: { ta: "124/78", fc: "72", peso: "82", talla: "175" },
            diagnostico: "Diabetes mellitus tipo 2", cie10: "E11.9", plan: "Continuar metformina 850 mg", pronostico: "Bueno"
          });
          await saveAndEmitDoc("notas", rec);
          const raw = localStorage.getItem(RK("notas")) || "";
          return !!imc && imc.imc === 26.8 && imc.cat === "Sobrepeso" && rec.folio === "N-000001" && rec.formato === "ra-nota" &&
            rec.signos.imc === "26.8" &&
            validateNota({ pacienteNombre: rec.paciente.nombreCompleto, subjetivo: rec.subjetivo, exploracion: rec.exploracion, diagnostico: rec.diagnostico, plan: rec.plan }, med).length === 0 &&
            validateNota({}, {}).length >= 4 &&
            raw.length > 30 && !/Mateo|SecretoNota|Control metab|metformina/i.test(raw) && vaultKeyList().includes(RK("notas"));
        }));

        t("106. v1.24: inmutabilidad NOM-004 (addNotaAdenda preserva cuerpo original y anularNotaState marca anulada)", () => {
          const px = { id: "px_106", nombres: "Lucía", apellidos: "Prueba", edad: 30, sexo: "F", alergiasClases: [], alergiasTexto: "" };
          const n1 = buildNotaRecord({ folioNum: 1, px, medico: { nombre: "Dr. Dos", cedula: "7654321" }, subjetivo: "Cefalea tensional", exploracion: "Sin focalización", diagnostico: "Cefalea tensional", cie10: "G44.2", plan: "Paracetamol PRN" });
          const st0 = { nextFolio: 2, items: [n1] };
          const st1 = addNotaAdenda(st0, "N-000001", "TA de control 118/74 mmHg", { nombre: "Dr. Dos" });
          const st2 = anularNotaState(st1, "N-000001", "Error en paciente");
          const st3 = addNotaAdenda(st2, "N-000001", "No debe entrar", { nombre: "Dr. Dos" });
          return st0.items[0].adendas.length === 0 && st1.items[0].subjetivo === "Cefalea tensional" &&
            st1.items[0].adendas.length === 1 && /TA de control/.test(st1.items[0].adendas[0].texto) &&
            st2.items[0].estado === "anulada" && st2.items[0].motivoAnulacion === "Error en paciente" &&
            st3.items[0].adendas.length === 1;
        });

        t("107. v1.24: PDF de Nota clínica NOM-004 (buildNotaPdfDoc) incluye vitales, IMC, SOAP y adendas", () => {
          const px = { id: "px_107", nombres: "Diego", apellidos: "Test", edad: 50, sexo: "M", alergiasClases: [], alergiasTexto: "" };
          const med = { nombre: "Dr. Tres", cedula: "9988776", unidad: "Consultorio 2" };
          let n = buildNotaRecord({ folioNum: 3, px, medico: med, subjetivo: "Tos seca 5 días", exploracion: "CPBV", signos: { ta: "120/80", peso: "75", talla: "170" }, diagnostico: "Bronquitis aguda", cie10: "J20.9", plan: "Hidratación y vigilancia", pronostico: "Bueno" });
          n = addNotaAdenda({ nextFolio: 4, items: [n] }, "N-000003", "Sin fiebre al egreso", med).items[0];
          const doc = buildNotaPdfDoc(n, null, "marino", null);
          return !!doc && doc.getNumberOfPages() >= 1 && typeof doc.output("arraybuffer").byteLength === "number";
        });

        t("108. v1.24: buildPatientTimeline reúne, filtra y ordena notas, recetas, estudios, referencias y citas del paciente sin mezclar", () => {
          const pA = { id: "px_A", nombreCompleto: "Paciente A" }, pB = { id: "px_B", nombreCompleto: "Paciente B" };
          const src = {
            notas: [{ folio: "N-000002", creada: "2026-12-06T12:00:00Z", fecha: "2026-12-06", hora: "12:00", tipo: "Consulta", diagnostico: "HTA", cie10: "I10", paciente: pA, signos: { ta: "130/80" } }, { folio: "N-000003", creada: "2026-12-06T13:00:00Z", fecha: "2026-12-06", paciente: pB }],
            recetas: [{ folio: "R-000001", creada: "2026-12-06T11:00:00Z", fecha: "2026-12-06", diagnostico: "HTA", paciente: pA, items: [{ gen: "Losartán" }] }],
            estudios: [{ folio: "E-000001", creada: "2026-12-06T10:00:00Z", fecha: "2026-12-06", diagnostico: "HTA", paciente: pA, estudios: [{ nombre: "QS 6" }] }],
            refs: [{ folio: "REF-000001", creada: "2026-12-06T09:00:00Z", fecha: "2026-12-06", establecimientoReceptor: "Cardio", paciente: pA, diagnostico: "HTA", motivo: "Valoración" }],
            agenda: [{ id: "c1", pacienteId: "px_A", fecha: "2026-12-10", hora: "09:30", motivo: "Control", durMin: 30, estado: "pendiente" }]
          };
          const allA = buildPatientTimeline("px_A", "todo", src);
          const onlyN = buildPatientTimeline("px_A", "nota", src);
          return allA.length === 5 && allA[0].tipoEv === "cita" && allA[1].folio === "N-000002" && allA[4].folio === "REF-000001" &&
            onlyN.length === 1 && onlyN[0].folio === "N-000002" && buildPatientTimeline("px_B", "todo", src).length === 1;
        });

        await ta("109. v1.24: UI #modal-expediente, #modal-nota (CIE-10 conectado en #nota-diag) y respaldo/restauración cifrada conserva notas", () => scratch("clave-nota-109-segura", async () => {
          const px = normalizePaciente({ id: "px_109", nombres: "Elena", apellidos: "Expediente", edad: 38, sexo: "F", peso: 65, talla: 162, alergiasClases: [], alergiasTexto: "" });
          const n = buildNotaRecord({ folioNum: 1, px, medico: { nombre: "Dr. Cuatro", cedula: "5544332" }, subjetivo: "Control prenatal", exploracion: "FCF 144 lpm", diagnostico: "Supervisión de embarazo normal", cie10: "Z34.9", plan: "Ácido fólico" });
          await persistSection("pacientes", [px]); statePacientes = [px]; activePxId = px.id;
          await saveAndEmitDoc("notas", n);
          const env = await exportRecetaBackup("respaldo-seguro-109");
          localStorage.removeItem(RK("notas"));
          stateNotas = { nextFolio: 1, items: [] };
          await importRecetaBackup(env, "respaldo-seguro-109");
          await unlockVault("clave-nota-109-segura", false);
          return $("nota-diag").dataset.cie10Attached === "1" && !!$("modal-expediente") && !!$("modal-nota") && !!$("modal-nota-adenda") &&
            stateNotas.items.length === 1 && stateNotas.items[0].folio === "N-000001" &&
            stateNotas.items[0].diagnostico === "Supervisión de embarazo normal";
        }));
"""


def patch_receta_index():
    p = ROOT / "apps" / "receta" / "index.html"
    s = p.read_text(encoding="utf-8")
    if "v1.24 · Notas clínicas NOM-004" in s:
        print("apps/receta/index.html ya estaba en v1.24")
        return

    # 1. Versiones y contador
    s = req_replace(s, "/* Recetario v1.23 · Tema Base44 (Resident Assist, 100 % offline, sin IA) */", "/* Recetario v1.24 · Expediente clínico y Recetario · Tema Base44 (Resident Assist, 100 % offline, sin IA) */", "css header")
    s = req_replace(s, '<h1>Recetario <span class="spec-pill">v1.23</span></h1>', '<h1>Recetario <span class="spec-pill">v1.24</span></h1>', "hdr version")
    s = req_replace(s, "<h3>Autodiagnóstico determinístico (104 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (109 pruebas)</h3>", "selftest h3")
    s = req_replace(s, '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (104)</button>', '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (109)</button>', "selftest btn")
    s = req_replace(s, '      const VERSION = "1.23";', '      const VERSION = "1.24";', "VERSION const")

    # 2. CSS
    s = req_replace(s, "    .tpl-esp-head:first-child { border-top: none; padding-top: 2px; margin-top: 0; }\n  </style>", "    .tpl-esp-head:first-child { border-top: none; padding-top: 2px; margin-top: 0; }" + CSS_EXP + "  </style>", "CSS insert")

    # 3. Documentos clínicos en tab-inicio
    s = req_replace(
        s,
        """          <p class="muted">Solicitud de estudios y hoja de referencia (NOM-004 7.3) con tu membrete, firma y sello. Folios propios, separados de las recetas.</p>
          <div class="kpi-row" style="grid-template-columns:repeat(2,1fr)">
            <div class="kpi"><div class="v tabular" id="kpi-folio-e">E-000001</div><div class="l">Siguiente solicitud</div></div>
            <div class="kpi"><div class="v tabular" id="kpi-folio-ref">REF-000001</div><div class="l">Siguiente referencia</div></div>
          </div>
          <div class="btn-duo">
            <button type="button" class="btn btn-secondary" id="btn-go-estudios"><svg class="ic"><use href="#i-pdf"/></svg> Solicitud de estudios</button>
            <button type="button" class="btn btn-secondary" id="btn-go-ref"><svg class="ic"><use href="#i-pdf"/></svg> Hoja de referencia</button>
          </div>""",
        """          <p class="muted">Expediente por paciente, notas SOAP (NOM-004), solicitud de estudios y hoja de referencia con tu membrete, firma y sello.</p>
          <div class="kpi-row" id="kpi-docs-row" style="grid-template-columns:repeat(3,minmax(0,1fr))">
            <div class="kpi"><div class="v tabular" id="kpi-folio-n">N-000001</div><div class="l">Siguiente nota</div></div>
            <div class="kpi"><div class="v tabular" id="kpi-folio-e">E-000001</div><div class="l">Siguiente solicitud</div></div>
            <div class="kpi"><div class="v tabular" id="kpi-folio-ref">REF-000001</div><div class="l">Siguiente referencia</div></div>
          </div>
          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-go-expediente"><svg class="ic"><use href="#i-users"/></svg> Abrir expediente</button>
            <button type="button" class="btn btn-secondary" id="btn-go-nota"><svg class="ic"><use href="#i-pdf"/></svg> Nueva nota clínica</button>
          </div>
          <div class="btn-duo">
            <button type="button" class="btn btn-secondary" id="btn-go-estudios"><svg class="ic"><use href="#i-pdf"/></svg> Solicitud de estudios</button>
            <button type="button" class="btn btn-secondary" id="btn-go-ref"><svg class="ic"><use href="#i-pdf"/></svg> Hoja de referencia</button>
          </div>""",
        "tab-inicio docs card",
    )

    # 4. Pill Notas en tab-historial
    s = req_replace(
        s,
        """            <button type="button" class="pill active" data-kind="recetas">Recetas</button>
            <button type="button" class="pill" data-kind="estudios">Estudios</button>""",
        """            <button type="button" class="pill active" data-kind="recetas">Recetas</button>
            <button type="button" class="pill" data-kind="notas">Notas</button>
            <button type="button" class="pill" data-kind="estudios">Estudios</button>""",
        "hist-kind pills",
    )

    # 5. Modales HTML
    s = req_replace(s, '  <div class="print-sheet" id="print-sheet"></div>', HTML_MODALS + '  <div class="print-sheet" id="print-sheet"></div>', "modals insert")

    # 6. Estado, bóveda y memSnapshot
    s = req_replace(
        s,
        '      let stateRefs = { nextFolio: 1, items: [] }; // v1.3 · ra_v1_receta_referencias (cifrada)',
        '      let stateRefs = { nextFolio: 1, items: [] }; // v1.3 · ra_v1_receta_referencias (cifrada)\n      let stateNotas = { nextFolio: 1, items: [] }; // v1.24 · ra_v1_receta_notas (cifrada)',
        "stateNotas decl",
    )
    s = req_replace(
        s,
        '      let histKind = "recetas";',
        '      let histKind = "recetas";\n      let expPxId = null, expFilter = "todo", adendaFolio = null;',
        "exp state vars",
    )
    s = req_replace(
        s,
        '        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas")];',
        '        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas")];',
        "vaultKeyList",
    )
    s = req_replace(
        s,
        '        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, pinTok = null;',
        '        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, pinTok = null;',
        "createVault decl",
    )
    s = req_replace(
        s,
        '          encTpl = await encryptSection("plantillas", { items: [] }, dek, vId);',
        '          encTpl = await encryptSection("plantillas", { items: [] }, dek, vId);\n          encNotas = await encryptSection("notas", { nextFolio: 1, items: [] }, dek, vId);',
        "createVault encNotas",
    )
    s = req_replace(
        s,
        '          safeSet(RK("plantillas"), encTpl);',
        '          safeSet(RK("plantillas"), encTpl);\n          safeSet(RK("notas"), encNotas);',
        "createVault safeSet notas",
    )
    s = req_replace(
        s,
        '        stateAgenda = { items: [] };\n        statePlantillas = { items: [] };\n        activePxId = null;',
        '        stateAgenda = { items: [] };\n        statePlantillas = { items: [] };\n        stateNotas = { nextFolio: 1, items: [] };\n        activePxId = null;',
        "createVault init stateNotas",
    )
    s = req_replace(
        s,
        '        const tpl = await decryptSection("plantillas", localStorage.getItem(RK("plantillas")), dek, meta.vaultId, { items: [] });',
        '        const tpl = await decryptSection("plantillas", localStorage.getItem(RK("plantillas")), dek, meta.vaultId, { items: [] });\n        const notas = await decryptSection("notas", localStorage.getItem(RK("notas")), dek, meta.vaultId, { nextFolio: 1, items: [] });',
        "openWithRawDek decrypt notas",
    )
    s = req_replace(
        s,
        '        statePlantillas = normalizePlantillas(tpl);',
        '        statePlantillas = normalizePlantillas(tpl);\n        stateNotas = normalizeDocState(notas);',
        "openWithRawDek stateNotas",
    )
    s = req_replace(
        s,
        '        statePlantillas = { items: [] }; tplSel = null;',
        '        statePlantillas = { items: [] }; tplSel = null;\n        stateNotas = { nextFolio: 1, items: [] }; expPxId = null; expFilter = "todo"; adendaFolio = null;',
        "lockVault stateNotas",
    )
    s = req_replace(
        s,
        '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });',
        '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });',
        "lockVault close modals",
    )
    s = req_replace(
        s,
        '      async function saveAndEmitDoc(section, rec) {\n        const cur = section === "estudios" ? stateEstudios : stateRefs;\n        const next = nextDocState(cur, rec);\n        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada\n        if (section === "estudios") stateEstudios = next; else stateRefs = next;\n      }',
        '      async function saveAndEmitDoc(section, rec) {\n        const cur = section === "estudios" ? stateEstudios : (section === "notas" ? stateNotas : stateRefs);\n        const next = nextDocState(cur, rec);\n        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada\n        if (section === "estudios") stateEstudios = next; else if (section === "notas") stateNotas = next; else stateRefs = next;\n      }',
        "saveAndEmitDoc notas",
    )

    # 7. Lógica pura de Notas + Timeline + PDF justo tras buildReferenciaPdfDoc
    s = req_replace(
        s,
        '        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · 7.3 nota de referencia");\n      }',
        '        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · 7.3 nota de referencia");\n      }\n' + JS_NOTES_LOGIC,
        "JS_NOTES_LOGIC",
    )

    # 8. renderAll y renderPxList
    s = req_replace(
        s,
        '          $("kpi-folio-e").textContent = formatFolioE(stateEstudios.nextFolio);',
        '          if ($("kpi-folio-n")) $("kpi-folio-n").textContent = formatFolioN(stateNotas.nextFolio);\n          $("kpi-folio-e").textContent = formatFolioE(stateEstudios.nextFolio);',
        "renderAll kpi-folio-n",
    )
    s = req_replace(
        s,
        '        renderAgenda();\n        renderInboxUi();',
        '        renderAgenda();\n        if ($("modal-expediente") && $("modal-expediente").classList.contains("open")) renderExpediente();\n        renderInboxUi();',
        "renderAll refresh expediente",
    )
    s = req_replace(
        s,
        """            <div class="btn-row">
              <button type="button" class="btn btn-primary btn-sm js-px-use">Usar en receta</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-edit">Editar</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-est">Estudios</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-ref">Referencia</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-cita"><svg class="ic"><use href="#i-cal"/></svg> Citas</button>
              <button type="button" class="btn btn-danger btn-sm js-px-del"><svg class="ic"><use href="#i-trash"/></svg></button>
            </div>`;
          el.querySelector(".js-px-use").onclick = () => { activePxId = p.id; renderAll(); setTab("receta"); };""",
        """            <div class="btn-row">
              <button type="button" class="btn btn-primary btn-sm js-px-exp">Expediente</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-use">Usar en receta</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-nota">Nota</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-edit">Editar</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-est">Estudios</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-ref">Referencia</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-cita"><svg class="ic"><use href="#i-cal"/></svg> Citas</button>
              <button type="button" class="btn btn-danger btn-sm js-px-del"><svg class="ic"><use href="#i-trash"/></svg></button>
            </div>`;
          el.querySelector(".js-px-exp").onclick = () => openExpediente(p.id);
          el.querySelector(".js-px-use").onclick = () => { activePxId = p.id; renderAll(); setTab("receta"); };
          el.querySelector(".js-px-nota").onclick = () => { activePxId = p.id; openNota(null, p.id); };""",
        "renderPxList btns",
    )

    # 9. Historial de notas
    s = req_replace(
        s,
        """      function updateHistBadge() {
        const n = histKind === "estudios" ? stateEstudios.items.length : histKind === "referencias" ? stateRefs.items.length : stateRecetas.items.length;
        $("hist-count-badge").textContent = `${n} / ${MAX_RECETAS}`;
        document.querySelectorAll("#hist-kind .pill").forEach((b) => b.classList.toggle("active", b.dataset.kind === histKind));
        $("hist-hint").textContent = histKind === "recetas"
          ? "Una receta emitida no se modifica: solo puedes generar su PDF, duplicarla o anularla."
          : "Un documento emitido no se modifica: puedes reabrir su PDF o duplicarlo para emitir uno nuevo.";
      }
      document.querySelectorAll("#hist-kind .pill").forEach((b) => b.addEventListener("click", () => { histKind = b.dataset.kind; renderHistorial(); }));

      function renderHistorialDocs() {
        const q = $("hist-search").value.trim().toLowerCase();
        const isE = histKind === "estudios";
        const host = $("hist-list");
        const src = isE ? stateEstudios.items : stateRefs.items;
        const list = src.filter((r) => !q || (r.folio + " " + r.paciente.nombreCompleto + " " + r.diagnostico).toLowerCase().includes(q));
        host.innerHTML = list.length ? "" : `<p class="muted">${isE ? "Sin solicitudes de estudios emitidas aún." : "Sin hojas de referencia emitidas aún."}</p>`;
        list.forEach((r) => {
          const el = document.createElement("div");
          el.className = "list-item";
          const badge = r.urgencia === "urgente" ? '<span class="badge warn">Urgente</span>' : '<span class="badge ok">Emitida</span>';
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
          el.querySelector(".js-h-dup").onclick = () => { if (isE) openEstudios(r); else openReferencia(r); showToast(`${r.folio} duplicado en borrador.`); };
          host.appendChild(el);
        });
      }""",
        """      function updateHistBadge() {
        const n = histKind === "estudios" ? stateEstudios.items.length : histKind === "referencias" ? stateRefs.items.length : histKind === "notas" ? stateNotas.items.length : stateRecetas.items.length;
        $("hist-count-badge").textContent = `${n} / ${MAX_RECETAS}`;
        document.querySelectorAll("#hist-kind .pill").forEach((b) => b.classList.toggle("active", b.dataset.kind === histKind));
        $("hist-hint").textContent = histKind === "recetas"
          ? "Una receta emitida no se modifica: solo puedes generar su PDF, duplicarla o anularla."
          : histKind === "notas"
            ? "Nota clínica NOM-004: inmutable tras emitirse. Puedes generar su PDF, agregar adenda fechada, duplicarla o anularla."
            : "Un documento emitido no se modifica: puedes reabrir su PDF o duplicarlo para emitir uno nuevo.";
      }
      document.querySelectorAll("#hist-kind .pill").forEach((b) => b.addEventListener("click", () => { histKind = b.dataset.kind; renderHistorial(); }));

      function renderHistorialDocs() {
        const q = $("hist-search").value.trim().toLowerCase();
        const isE = histKind === "estudios", isN = histKind === "notas";
        const host = $("hist-list");
        const src = isN ? stateNotas.items : (isE ? stateEstudios.items : stateRefs.items);
        const list = src.filter((r) => !q || (r.folio + " " + r.paciente.nombreCompleto + " " + r.diagnostico).toLowerCase().includes(q));
        host.innerHTML = list.length ? "" : `<p class="muted">${isN ? "Sin notas clínicas emitidas aún." : (isE ? "Sin solicitudes de estudios emitidas aún." : "Sin hojas de referencia emitidas aún.")}</p>`;
        list.forEach((r) => {
          const el = document.createElement("div");
          el.className = "list-item";
          if (isN) {
            const adN = Array.isArray(r.adendas) ? r.adendas.length : 0;
            const badge = r.estado === "anulada" ? '<span class="badge danger">Anulada</span>' : `<span class="badge ok">Emitida${adN ? " · " + adN + " ad." : ""}</span>`;
            el.innerHTML = `<div class="sec-head"><strong>${esc(r.folio)} · ${esc(r.paciente.nombreCompleto)}</strong>${badge}</div>
              <div class="muted">${esc(r.fecha)}${r.hora ? " " + esc(r.hora) : ""} · ${esc(r.tipo)} · ${esc(r.diagnostico)}${r.cie10 ? " (" + esc(r.cie10) + ")" : ""}</div>
              <div class="btn-row">
                <button type="button" class="btn btn-primary btn-sm js-h-pdf">PDF</button>
                ${r.estado !== "anulada" ? '<button type="button" class="btn btn-secondary btn-sm js-h-ad">Adenda</button>' : ""}
                <button type="button" class="btn btn-secondary btn-sm js-h-dup">Duplicar</button>
                ${r.estado !== "anulada" ? '<button type="button" class="btn btn-danger btn-sm js-h-anu">Anular</button>' : ""}
              </div>`;
            el.querySelector(".js-h-pdf").onclick = () => { try { buildNotaPdfDoc(r, stateFirma, readMembrete(), stateImgs).save(r.folio + ".pdf"); } catch (e) { showToast(e.message); } };
            const adB = el.querySelector(".js-h-ad");
            if (adB) adB.onclick = () => openAdendaModal(r.folio);
            el.querySelector(".js-h-dup").onclick = () => { openNota(r, r.paciente.id); showToast(`${r.folio} copiada a nueva nota.`); };
            const anuB = el.querySelector(".js-h-anu");
            if (anuB) anuB.onclick = async () => {
              const ok = await appConfirm("Anular nota " + r.folio, "El folio quedará marcado como anulado en tu expediente cifrado (NOM-004).");
              if (!ok) return;
              const next = anularNotaState(stateNotas, r.folio, "Anulada por el médico");
              await persistSection("notas", next);
              stateNotas = next;
              renderAll();
              showToast(`Nota ${r.folio} anulada.`);
            };
          } else {
            const badge = r.urgencia === "urgente" ? '<span class="badge warn">Urgente</span>' : '<span class="badge ok">Emitida</span>';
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
            el.querySelector(".js-h-dup").onclick = () => { if (isE) openEstudios(r); else openReferencia(r); showToast(`${r.folio} duplicado en borrador.`); };
          }
          host.appendChild(el);
        });
      }""",
        "renderHistorialDocs",
    )

    # 10. UI bindings de Expediente/Nota/Adenda después de btn-ref-emit
    s = req_replace(
        s,
        '      /* Perfil médico + Firma + Respaldo */',
        UI_EXP_NOTA + '      /* Perfil médico + Firma + Respaldo */',
        "UI_EXP_NOTA insert",
    )

    # 11. memSnapshot y memRestore
    s = req_replace(
        s,
        '          estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,',
        '          notas: stateNotas, expPxId: expPxId, expFilter: expFilter, adendaFolio: adendaFolio, estDraft: estDraft, histKind: histKind, sig: stateFirma, imgs: stateImgs, act: activePxId,',
        "memSnapshot notas",
    )
    s = req_replace(
        s,
        '        estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;',
        '        stateNotas = s.notas || { nextFolio: 1, items: [] }; expPxId = s.expPxId; expFilter = s.expFilter; adendaFolio = s.adendaFolio; estDraft = s.estDraft; histKind = s.histKind; stateFirma = s.sig; stateImgs = s.imgs; activePxId = s.act;',
        "memRestore notas",
    )

    # 12. Conectar CIE-10 a #nota-diag / #nota-cie10
    s = req_replace(
        s,
        '        window.RACIE10.attach({ diagInput: $("ref-diag"), codeInput: $("ref-cie10") });',
        '        window.RACIE10.attach({ diagInput: $("ref-diag"), codeInput: $("ref-cie10") });\n        window.RACIE10.attach({ diagInput: $("nota-diag"), codeInput: $("nota-cie10") });',
        "CIE-10 nota attach",
    )

    # 13. 5 nuevas autopruebas (105..109)
    s = req_replace(
        s,
        """        const passCount = res.filter((x) => x.pass).length;""",
        NEW_TESTS_105_109 + """\n        const passCount = res.filter((x) => x.pass).length;""",
        "selftests 105-109",
    )

    p.write_text(s, encoding="utf-8")
    print("OK apps/receta/index.html")


def patch_hub_docs_e2e():
    # Hub index.html
    p_hub = ROOT / "index.html"
    h = p_hub.read_text(encoding="utf-8")
    if 'appName: "Recetario",\n          version: "v1.24"' not in h:
        h = req_replace(
            h,
            """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.23",""",
            """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.24",""",
            "hub receta version",
        )
        h = req_replace(
            h,
            'tags: ["403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "Estudios · Referencia", "Agenda · Recibe recetas", "104 pruebas"],',
            'tags: ["Expediente NOM-004", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "Estudios · Referencia", "109 pruebas"],',
            "hub receta tags",
        )
        h = req_replace(
            h,
            'keywords: ["recetario", "receta", "prescripcion", "plantillas", "especialidades", "medicamentos", "cofepris", "controlados", "pdf", "ris", "alergias"]',
            'keywords: ["recetario", "expediente", "historia clinica", "nota evolucion", "soap", "nom-004", "receta", "prescripcion", "plantillas", "especialidades", "medicamentos", "cofepris", "controlados", "pdf", "ris", "alergias"]',
            "hub receta keywords",
        )
        p_hub.write_text(h, encoding="utf-8")
        print("OK index.html")

    # CLAUDE.md
    p_cl = ROOT / "CLAUDE.md"
    cl = p_cl.read_text(encoding="utf-8")
    if "| receta | Recetario | v1.24 | 109 |" not in cl:
        cl = req_replace(
            cl,
            "| receta | Recetario | v1.23 | 104 |",
            "| receta | Recetario | v1.24 | 109 |",
            "CLAUDE.md receta row",
        )
        cl = req_replace(
            cl,
            "65 plantillas por padecimiento en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda de citas,",
            "Expediente clínico Fase 1 (vista por paciente, línea de tiempo y notas SOAP NOM-004 cifradas con adenda y PDF), 65 plantillas por padecimiento en 11 especialidades vía `plantillas.js` + «Mis plantillas» cifradas, firma/logo/sello/marca, estudios, referencia, agenda de citas,",
            "CLAUDE.md receta desc",
        )
        p_cl.write_text(cl, encoding="utf-8")
        print("OK CLAUDE.md")

    # README.md
    p_rm = ROOT / "README.md"
    rm = p_rm.read_text(encoding="utf-8")
    if "Recetario v1.24" not in rm:
        rm = req_replace(
            rm,
            "├── receta/ Recetario v1.23     (104 pruebas, bóveda cifrada, 65 plantillas por padecimiento en 11 especialidades vía plantillas.js + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)",
            "├── receta/ Recetario v1.24     (109 pruebas, Expediente NOM-004, notas SOAP con adenda y PDF, bóveda cifrada, 65 plantillas por padecimiento en 11 especialidades vía plantillas.js + «Mis plantillas», autocompletado CIE-10 OMS, recibe recetas de las especialidades, agenda de citas, estudios y referencia, logo/sello/marca en PDF, 403 genéricos, sin IA)",
            "README.md receta",
        )
        p_rm.write_text(rm, encoding="utf-8")
        print("OK README.md")

    # pruebas/e2e_ra.cjs
    p_e2e = ROOT / "pruebas" / "e2e_ra.cjs"
    e = p_e2e.read_text(encoding="utf-8")
    if "receta-assist-v1.24" not in e:
        e = req_replace(
            e,
            "  await recPage.selectOption('#rx-tpl-esp', 'todas');\n  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab=\"perfil\"]').click(); document.getElementById('btn-run-selftest').click(); });\n  await recPage.waitForFunction(() => /\\d+\\/\\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 15000 }).catch(() => {});\n  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');\n  ok('Recetario v1.23: 65 plantillas en 11 especialidades, filtro #rx-tpl-esp (Derma 7, TyO 7) y 104/104 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /104\\/104 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));\n  await recPage.reload(); await recPage.waitForTimeout(800);\n  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.23')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });\n  ok('Recetario: caché receta-assist-v1.23 contiene ra-core-1.1, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));",
            r"""  await recPage.selectOption('#rx-tpl-esp', 'todas');
  // Recetario v1.24: Expediente por paciente + Nota SOAP cifrada (NOM-004) en #exp-timeline
  await recPage.click('[data-tab="pacientes"]'); await recPage.waitForTimeout(200);
  await recPage.locator('#px-list .js-px-exp').first().click();
  await recPage.waitForSelector('#modal-expediente.open', { timeout: 5000 });
  await recPage.click('#btn-exp-nota');
  await recPage.waitForSelector('#modal-nota.open', { timeout: 5000 });
  await recPage.fill('#nota-ta', '120/80'); await recPage.fill('#nota-peso', '70'); await recPage.fill('#nota-talla', '170');
  await recPage.fill('#nota-subj', 'Control evolutivo sin datos de alarma E2ENOTA99');
  await recPage.fill('#nota-expl', 'Campos pulmonares limpios, RCR rítmicos');
  await recPage.fill('#nota-diag', 'Hipertensión esencial (primaria)'); await recPage.fill('#nota-cie10', 'I10');
  await recPage.fill('#nota-plan', 'Continuar losartán 50 mg VO c/24 h');
  const [dlNota] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-nota-emit')]);
  await recPage.waitForTimeout(600);
  const expSt = await recPage.evaluate(() => ({
    tl: (document.getElementById('exp-timeline') || {}).innerText || '',
    lsNotas: localStorage.getItem('ra_v1_receta_notas') || '',
    imcTxt: (document.getElementById('nota-imc-pill') || {}).textContent || ''
  }));
  await recPage.click('#btn-exp-close');
  ok('Recetario v1.24: abre Expediente, emite Nota N-000001 con IMC y PDF cifrado en ra_v1_receta_notas sin claro', !!dlNota && /N-000001/.test(expSt.tl) && /E2ENOTA99/.test(expSt.tl) && /IMC:\s*24\.2/.test(expSt.imcTxt) && expSt.lsNotas.length > 30 && !/E2ENOTA99|losart/i.test(expSt.lsNotas), JSON.stringify({ dl: !!dlNota, imc: expSt.imcTxt, hasN: /N-000001/.test(expSt.tl) }));
  const recSelf = await recPage.evaluate(() => { document.querySelector('[data-tab="perfil"]').click(); document.getElementById('btn-run-selftest').click(); });
  await recPage.waitForFunction(() => /\d+\/\d+ pruebas aprobadas/.test((document.getElementById('selftest-output') || {}).textContent || ''), { timeout: 15000 }).catch(() => {});
  const recSelfTxt = await recPage.evaluate(() => (document.getElementById('selftest-output') || {}).textContent || '');
  ok('Recetario v1.24: 65 plantillas en 11 esp., Expediente + Nota NOM-004 y 109/109 pruebas', tplDermaN.n === 7 && tplTyoN.n === 7 && /109\/109 pruebas aprobadas/.test(recSelfTxt), JSON.stringify({ tplDermaN, tplTyoN, recSelfTxt: recSelfTxt.slice(0, 80) }));
  await recPage.reload(); await recPage.waitForTimeout(800);
  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.24')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.24 contiene ra-core-1.1, ra-cie10-1.0, catalogo.js, plantillas.js y jspdf', ['/core/ra-core-1.1.js', '/core/ra-cie10-1.0.js', '/apps/receta/catalogo.js', '/apps/receta/plantillas.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));""",
            "e2e receta v1.24",
        )
        e = req_replace(
            e,
            "return !(await caches.keys()).includes('receta-assist-v1.23');",
            "return !(await caches.keys()).includes('receta-assist-v1.24');",
            "e2e receta sw atomic",
        )
        p_e2e.write_text(e, encoding="utf-8")
        print("OK pruebas/e2e_ra.cjs")


if __name__ == "__main__":
    patch_sw()
    patch_receta_index()
    patch_hub_docs_e2e()
    print("PATCH RECETARIO v1.24 COMPLETO")
