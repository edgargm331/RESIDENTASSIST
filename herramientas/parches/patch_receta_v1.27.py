# Parche reproducible para Recetario v1.27:
# Fase 4 del Expediente Clínico cifrado:
# - Resultados de laboratorio e imagen cifrados en ra_v1_receta_resultados (LAB-000001) + #modal-resultado + Resumen PDF
# - Inbox de notas desde especialidades en sessionStorage (ra_v1_receta_nota_inbox / #importar-nota) con whitelist estricta y TTL 10 min
# - 5 autopruebas nuevas (120–124, total 124 pruebas) y sw.js (receta-assist-v1.27)

from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

RECETA_HTML = Path(ROOT) / "apps" / "receta" / "index.html"
RECETA_SW = Path(ROOT) / "apps" / "receta" / "sw.js"

CSS_V127 = """    .exp-ev.is-consent { border-left-color: var(--gold-2); }
    .exp-ev.is-resultado { border-left-color: var(--ok-ink); }
    .lab-row-in { display: grid; grid-template-columns: minmax(0,1.2fr) minmax(0,0.8fr) minmax(0,0.7fr) minmax(0,0.9fr); gap: 6px; align-items: end; }
    .lab-item-row { display: flex; justify-content: space-between; align-items: center; gap: 8px; padding: 6px 10px; border: 1px solid var(--line); border-radius: 10px; background: var(--inset); font-size: 12.5px; }
    @media (max-width: 520px) { .lab-row-in { grid-template-columns: repeat(2, minmax(0, 1fr)); } }"""

HTML_MODAL_RESULTADO = """        <button type="button" class="btn btn-secondary" id="btn-ci-cancel">Cerrar</button>
      </div>
    </div>
  </div>

  <!-- MODAL v1.27: RESULTADO DE LABORATORIO / IMAGENOLOGÍA (EXPEDIENTE FASE 4) -->
  <div class="modal-backdrop" id="modal-resultado">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="res-title">
      <div class="modal-head">
        <h3 id="res-title">Registrar resultado de estudio</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="res-folio-badge">LAB-000001</span><button type="button" class="icon-round" id="btn-res-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div class="grid-3">
        <div><label class="mini-label" for="res-px">Paciente *</label><select id="res-px"></select></div>
        <div>
          <label class="mini-label" for="res-cat">Categoría</label>
          <select id="res-cat">
            <option value="laboratorio">Laboratorio</option>
            <option value="imagen">Imagenología</option>
            <option value="gabinete">Gabinete / Otro</option>
          </select>
        </div>
        <div><label class="mini-label" for="res-fecha">Fecha de toma</label><input type="date" id="res-fecha" /></div>
      </div>
      <div><label class="mini-label" for="res-estudio">Nombre del estudio *</label><input type="text" id="res-estudio" placeholder="Ej. Biometría hemática, QS-6, Tele de tórax..." /></div>
      <div class="grid-2" style="align-items:end">
        <div><label class="mini-label" for="res-diag">Diagnóstico / Indicación (busca CIE-10)</label><input type="text" id="res-diag" placeholder="Diagnóstico o motivo" /></div>
        <div><label class="mini-label" for="res-cie10">CIE-10 (opcional)</label><input type="text" id="res-cie10" placeholder="Ej. E11.9" /></div>
      </div>
      <div style="border-top:1px solid var(--line);padding-top:10px">
        <span class="mini-label">Parámetros o mediciones</span>
        <div class="lab-row-in">
          <div><label class="mini-label" for="res-param">Parámetro</label><input type="text" id="res-param" placeholder="Ej. HbA1c" /></div>
          <div><label class="mini-label" for="res-valor">Resultado</label><input type="text" id="res-valor" placeholder="Ej. 7.8" /></div>
          <div><label class="mini-label" for="res-unidad">Unidad</label><input type="text" id="res-unidad" placeholder="%" /></div>
          <div><label class="mini-label" for="res-ref">Referencia</label><input type="text" id="res-ref" placeholder="< 5.7 %" /></div>
        </div>
        <div class="btn-row" style="margin-top:8px;align-items:center">
          <label class="check-pill" style="margin:0"><input type="checkbox" id="res-bandera" /> Fuera de rango</label>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-res-add-row"><svg class="ic"><use href="#i-plus"/></svg> Agregar parámetro</button>
        </div>
        <div id="res-rows-list" style="display:flex;flex-direction:column;gap:6px;margin-top:8px"></div>
      </div>
      <div><label class="mini-label" for="res-interp">Interpretación clínica / Hallazgos</label><textarea id="res-interp" placeholder="Síntesis de hallazgos relevantes o reporte radiológico..."></textarea></div>
      <div><label class="mini-label" for="res-obs">Observaciones / Seguimiento</label><textarea id="res-obs" placeholder="Repetición de estudio, correlación clínica..."></textarea></div>
      <div class="alert warn">Se guarda cifrado en este dispositivo (<code>ra_v1_receta_resultados</code>) y genera PDF anexable al expediente.</div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-res-emit"><svg class="ic"><use href="#i-pdf"/></svg> Guardar cifrado y PDF</button>
        <button type="button" class="btn btn-secondary" id="btn-res-cancel">Cerrar</button>
      </div>
    </div>
  </div>"""

FASE4_PURE_JS = r"""      /* --------------------------------------------------- v1.27 · Fase 4: Resultados cifrados (LAB-000001) e Inbox de notas */
      const RES_CATEGORIAS = { laboratorio: "Laboratorio", imagen: "Imagenología", gabinete: "Gabinete / Otro" };

      function formatFolioLab(n) {
        return "LAB-" + String(Math.max(1, Number(n) || 1)).padStart(6, "0");
      }

      function validateResultado(input, medico) {
        const missing = [];
        const m = medico || {}, i = input || {};
        if (!m.nombre) missing.push("Nombre del médico (Perfil)");
        if (!m.cedula) missing.push("Cédula profesional (Perfil)");
        if (!i.pacienteNombre) missing.push("Paciente");
        if (!i.estudio) missing.push("Nombre del estudio");
        if ((!Array.isArray(i.valores) || !i.valores.length) && !i.interpretacion) {
          missing.push("Al menos un parámetro o interpretación");
        }
        return missing;
      }

      function buildResultadoRecord(opts) {
        const o = opts || {};
        const fn = Math.max(1, Number(o.folioNum) || 1);
        const now = o.now instanceof Date ? o.now : new Date();
        const nowIso = now.toISOString();
        const hora = String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
        const cat = Object.prototype.hasOwnProperty.call(RES_CATEGORIAS, o.categoria) ? o.categoria : "laboratorio";
        const vals = Array.isArray(o.valores) ? o.valores.slice(0, 40).map((x) => ({
          parametro: String((x && x.parametro) || "").trim().slice(0, 80),
          valor: String((x && x.valor) || "").trim().slice(0, 60),
          unidad: String((x && x.unidad) || "").trim().slice(0, 30),
          ref: String((x && x.ref) || "").trim().slice(0, 60),
          bandera: !!(x && x.bandera)
        })).filter((x) => x.parametro && x.valor) : [];
        const hayAlterado = !!o.hayAlterado || vals.some((x) => x.bandera);
        return {
          formato: "ra-resultado",
          version: "1.0.0",
          folio: formatFolioLab(fn),
          fecha: nowIso.slice(0, 10),
          hora,
          creada: nowIso,
          estado: "emitida",
          categoria: cat,
          fechaToma: /^\d{4}-\d{2}-\d{2}$/.test(String(o.fechaToma || "")) ? o.fechaToma : nowIso.slice(0, 10),
          estudio: String(o.estudio || "").trim().slice(0, 140),
          diagnostico: String(o.diagnostico || "").trim().slice(0, 200),
          cie10: String(o.cie10 || "").trim().slice(0, 20),
          medico: Object.assign({}, o.medico || {}),
          paciente: docPacienteCopy(o.px),
          valores: vals,
          hayAlterado,
          interpretacion: String(o.interpretacion || "").trim().slice(0, 2000),
          observaciones: String(o.observaciones || "").trim().slice(0, 600)
        };
      }

      function buildResultadoPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const ctx = pdfDocBegin(rec, "REPORTE DE RESULTADOS DE ESTUDIO", membreteId, imgs);
        pdfPatientBlock(ctx);
        const catLbl = RES_CATEGORIAS[rec.categoria] || "Estudio";
        pdfField(ctx, "Estudio realizado", `${rec.estudio} (${catLbl}) · Toma: ${rec.fechaToma || rec.fecha}`);
        if (rec.diagnostico) pdfField(ctx, "Diagnóstico / Indicación", rec.diagnostico + (rec.cie10 ? " (" + rec.cie10 + ")" : ""));
        if (Array.isArray(rec.valores) && rec.valores.length) {
          const lines = rec.valores.map((x) =>
            (x.bandera ? "[ALTERADO] " : "") + x.parametro + ": " + x.valor +
            (x.unidad ? " " + x.unidad : "") + (x.ref ? " (Ref.: " + x.ref + ")" : "")
          ).join("\n");
          pdfField(ctx, "Parámetros registrados", lines);
        }
        if (rec.interpretacion) pdfField(ctx, "Interpretación clínica / Hallazgos", rec.interpretacion);
        if (rec.observaciones) pdfField(ctx, "Observaciones", rec.observaciones);
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · Registro de resultados diagnósticos");
      }

      function validateNotaBorrador(input, nowMs) {
        const now = Number.isFinite(nowMs) ? nowMs : Date.now();
        const fail = (motivo, extra) => Object.assign({ ok: false, motivo }, extra || {});
        try {
          let obj = input;
          if (typeof input === "string") {
            if (input.length > INBOX_MAX_BYTES) return fail("El borrador pesa más de 32 KB.");
            obj = JSON.parse(input);
          } else if (obj && typeof obj === "object" && JSON.stringify(obj).length > INBOX_MAX_BYTES) {
            return fail("El borrador pesa más de 32 KB.");
          }
          if (!obj || typeof obj !== "object" || Array.isArray(obj)) return fail("Formato no reconocido.");
          if (obj.formato !== "ra-nota-borrador") return fail("Formato de nota no reconocido.");
          if (typeof obj.version !== "string" || !/^1\.\d{1,3}\.\d{1,3}$/.test(obj.version)) return fail("Versión no compatible.");
          if (typeof obj.id !== "string" || !/^nb_[A-Za-z0-9]{4,32}$/.test(obj.id)) return fail("Identificador de nota no válido.");
          const creado = Date.parse(obj.creado), expira = Date.parse(obj.expira);
          if (!Number.isFinite(creado) || !Number.isFinite(expira)) return fail("Fechas de la nota no válidas.");
          if (expira <= now) return fail("La nota pendiente caducó (dura 10 minutos).", { caducado: true });
          if (expira - now > INBOX_TTL_MS + 60000) return fail("Vigencia no válida.");
          const txt = (s, max) => (typeof s === "string" ? s.replace(/[\u0000-\u001F\u007F-\u009F]/g, " ").trim().slice(0, max) : "");
          const txtML = (s, max) => (typeof s === "string" ? s.replace(/\r\n?/g, "\n").replace(/[\u0000-\u0009\u000B-\u001F\u007F-\u009F]/g, " ").trim().slice(0, max) : "");
          const num = (v, max) => (typeof v === "number" && Number.isFinite(v) && v > 0 && v <= max ? v : null);
          const og = obj.origen && typeof obj.origen === "object" ? obj.origen : {};
          if (typeof og.app !== "string" || !Object.prototype.hasOwnProperty.call(BORR_APPS, og.app)) return fail("App de origen no reconocida.");
          const P = obj.paciente && typeof obj.paciente === "object" ? obj.paciente : {};
          const N = obj.nota && typeof obj.nota === "object" ? obj.nota : {};
          const sg = N.signos && typeof N.signos === "object" ? N.signos : {};
          const nota = {
            tipo: ["Consulta externa", "Evolución", "Urgencias", "Procedimiento"].includes(N.tipo) ? N.tipo : "Consulta externa",
            motivo: txt(N.motivo, 300),
            subjetivo: txtML(N.subjetivo, 3000),
            exploracion: txtML(N.exploracion, 2500),
            diagnostico: txt(N.diagnostico, 300),
            cie10: txt(N.cie10, 20),
            plan: txtML(N.plan, 3000),
            pronostico: txt(N.pronostico, 300),
            signos: {
              ta: txt(sg.ta, 20), fc: txt(sg.fc, 20), fr: txt(sg.fr, 20),
              temp: txt(sg.temp, 20), sat: txt(sg.sat, 20), glu: txt(sg.glu, 20),
              peso: txt(sg.peso, 20), talla: txt(sg.talla, 20)
            }
          };
          if (!nota.diagnostico && !nota.subjetivo && !nota.plan) return fail("La nota viene vacía.");
          return {
            ok: true,
            b: {
              formato: "ra-nota-borrador",
              version: obj.version,
              id: obj.id,
              creado: new Date(creado).toISOString(),
              expira: new Date(expira).toISOString(),
              origen: { app: og.app, nombre: txt(og.nombre, 80), version: txt(og.version, 20) },
              paciente: {
                nombre: txt(P.nombre, 120),
                edad: num(P.edad, 120),
                sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "",
                pesoKg: num(P.pesoKg, 500),
                tallaCm: num(P.tallaCm, 300)
              },
              nota
            }
          };
        } catch (e) {
          return fail(e && e.message ? e.message : "Borrador de nota no válido.");
        }
      }"""

RES_UI_JS = r"""      /* --------------------------------------------------- v1.27 · UI Resultados de laboratorio / imagen e Inbox de notas */
      function renderResultadoRows() {
        const box = $("res-rows-list");
        if (!box) return;
        if (!resDraftRows.length) {
          box.innerHTML = '<p class="muted" style="margin:0;font-size:12px">Opcional: agrega parámetros numéricos (glucosa, HbA1c, creatinina...) o escribe solo el reporte en Interpretación.</p>';
          return;
        }
        box.innerHTML = resDraftRows.map((r, i) =>
          `<div class="lab-item-row"><span><strong>${esc(r.parametro)}:</strong> ${esc(r.valor)}${r.unidad ? " " + esc(r.unidad) : ""}${r.ref ? " (Ref. " + esc(r.ref) + ")" : ""}${r.bandera ? ' <span class="badge warn">Alterado</span>' : ""}</span>` +
          `<button type="button" class="icon-round" data-res-del="${i}" aria-label="Quitar parámetro"><svg class="ic"><use href="#i-x"/></svg></button></div>`
        ).join("");
        box.querySelectorAll("[data-res-del]").forEach((b) => {
          b.onclick = () => { resDraftRows.splice(Number(b.dataset.resDel), 1); renderResultadoRows(); };
        });
      }

      function openResultado(dupRec, preferPxId) {
        if (!docUiReady()) return;
        const pid = dupRec && dupRec.paciente ? dupRec.paciente.id : (preferPxId || activePxId);
        fillPxSelect($("res-px"), pid);
        const today = new Date().toISOString().slice(0, 10);
        $("res-cat").value = dupRec && dupRec.categoria ? dupRec.categoria : "laboratorio";
        $("res-fecha").value = dupRec && dupRec.fechaToma ? dupRec.fechaToma : today;
        $("res-estudio").value = dupRec ? dupRec.estudio || "" : "";
        $("res-diag").value = dupRec ? dupRec.diagnostico || "" : "";
        $("res-cie10").value = dupRec ? dupRec.cie10 || "" : "";
        $("res-interp").value = dupRec ? dupRec.interpretacion || "" : "";
        $("res-obs").value = dupRec ? dupRec.observaciones || "" : "";
        resDraftRows = dupRec && Array.isArray(dupRec.valores) ? dupRec.valores.map((x) => Object.assign({}, x)) : [];
        ["res-param", "res-valor", "res-unidad", "res-ref"].forEach((id) => { $(id).value = ""; });
        $("res-bandera").checked = false;
        renderResultadoRows();
        $("res-folio-badge").textContent = formatFolioLab(stateResultados.nextFolio);
        $("modal-resultado").classList.add("open");
      }

      if ($("btn-exp-res")) $("btn-exp-res").addEventListener("click", () => openResultado(null, expPxId));
      $("btn-res-close").addEventListener("click", () => $("modal-resultado").classList.remove("open"));
      $("btn-res-cancel").addEventListener("click", () => $("modal-resultado").classList.remove("open"));
      $("btn-res-add-row").addEventListener("click", () => {
        const param = $("res-param").value.trim(), val = $("res-valor").value.trim();
        if (!param || !val) { showToast("Escribe parámetro y resultado."); return; }
        resDraftRows.push({
          parametro: param,
          valor: val,
          unidad: $("res-unidad").value.trim(),
          ref: $("res-ref").value.trim(),
          bandera: $("res-bandera").checked
        });
        ["res-param", "res-valor", "res-unidad", "res-ref"].forEach((id) => { $(id).value = ""; });
        $("res-bandera").checked = false;
        renderResultadoRows();
        $("res-param").focus();
      });

      $("btn-res-emit").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        const px = statePacientes.find((p) => p.id === $("res-px").value);
        const m = readMedico();
        const pExtra = $("res-param").value.trim(), vExtra = $("res-valor").value.trim();
        const vals = resDraftRows.slice();
        if (pExtra && vExtra) vals.push({ parametro: pExtra, valor: vExtra, unidad: $("res-unidad").value.trim(), ref: $("res-ref").value.trim(), bandera: $("res-bandera").checked });
        const interp = $("res-interp").value.trim();
        const missing = validateResultado({
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "",
          estudio: $("res-estudio").value.trim(),
          valores: vals,
          interpretacion: interp
        }, m);
        if (missing.length) { showToast("Falta: " + missing.join(", ")); return; }
        const rec = buildResultadoRecord({
          folioNum: stateResultados.nextFolio,
          px,
          medico: m,
          categoria: $("res-cat").value,
          fechaToma: $("res-fecha").value,
          estudio: $("res-estudio").value.trim(),
          diagnostico: $("res-diag").value.trim(),
          cie10: $("res-cie10").value.trim(),
          valores: vals,
          interpretacion: interp,
          observaciones: $("res-obs").value.trim()
        });
        try {
          const pdf = buildResultadoPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
          await saveAndEmitDoc("resultados", rec);
          pdf.save(rec.folio + ".pdf");
          activePxId = px.id;
          $("modal-resultado").classList.remove("open");
          renderAll();
          showToast(`Resultado ${rec.folio} guardado cifrado.`);
        } catch (e) {
          showToast(e.message || "Error al guardar el resultado.");
        }
      });"""

APPLY_NOTA_JS = r"""      function clearNotaInbox() { try { sessionStorage.removeItem(NOTA_INBOX_KEY); } catch (_) {} }
      function readNotaInbox() {
        let raw = null;
        try { raw = sessionStorage.getItem(NOTA_INBOX_KEY); } catch (_) { return { ok: false, vacio: true }; }
        if (!raw) return { ok: false, vacio: true };
        const v = validateNotaBorrador(raw, Date.now());
        if (!v.ok) { clearNotaInbox(); return { ok: false, motivo: v.motivo, caducado: !!v.caducado }; }
        return { ok: true, b: v.b };
      }
      function applyNotaBorrador(nb) {
        if (!nb || !vaultDek) return false;
        if (!statePacientes.length) { showToast("Crea primero al paciente en Pacientes para guardar su nota."); return false; }
        const nom = String((nb.paciente && nb.paciente.nombre) || "").trim().toLowerCase();
        const match = nom ? statePacientes.find((p) => (p.nombres + " " + p.apellidos).trim().toLowerCase() === nom) : null;
        const pxId = match ? match.id : (activePxId && statePacientes.some((p) => p.id === activePxId) ? activePxId : statePacientes[0].id);
        activePxId = pxId;
        clearNotaInbox();
        const n = nb.nota || {};
        openNota({
          paciente: { id: pxId },
          tipo: n.tipo || "Consulta externa",
          signos: n.signos || {},
          motivo: n.motivo || "",
          subjetivo: n.subjetivo || "",
          exploracion: n.exploracion || "",
          diagnostico: n.diagnostico || "",
          cie10: n.cie10 || "",
          plan: n.plan || "",
          pronostico: n.pronostico || ""
        }, pxId);
        renderInboxUi();
        showToast("Nota clínica importada desde " + (BORR_APPS[nb.origen.app] || "app origen") + ". Revisa y emite.");
        return true;
      }"""

NEW_TESTS_120_124 = r"""        /* v1.27 · Fase 4 Expediente: Resultados cifrados (LAB-000001) e Inbox de notas */
        t("120. v1.27: validateResultado y buildResultadoRecord generan folio LAB-000001 válido", () => {
          const mOk = { nombre: "Dr. Uno", cedula: "1234567" };
          const miss = validateResultado({ pacienteNombre: "Ana", estudio: "", valores: [], interpretacion: "" }, mOk);
          const ok0 = validateResultado({ pacienteNombre: "Ana", estudio: "QS-6", valores: [{ parametro: "Glucosa", valor: "148", bandera: true }], interpretacion: "" }, mOk);
          const rec = buildResultadoRecord({ folioNum: 1, px: { id: "p1", nombres: "Ana", apellidos: "Gil" }, medico: mOk, categoria: "laboratorio", estudio: "QS-6", valores: [{ parametro: "Glucosa", valor: "148", unidad: "mg/dL", ref: "70-99", bandera: true }] });
          return miss.length >= 2 && ok0.length === 0 && rec.folio === "LAB-000001" && rec.formato === "ra-resultado" && rec.hayAlterado === true;
        });

        await ta("121. v1.27: resultado cifrado en ra_v1_receta_resultados sin texto claro y PDF válido", () => scratch("clave-lab-121-segura", async () => {
          await createVault("clave-lab-121-segura");
          const px = normalizePaciente({ id: "px_lab1", nombres: "Sofía", apellidos: "Mora", edad: 52, sexo: "F" });
          const m = { nombre: "Dra. Luna", cedula: "5544332", especialidad: "Medicina General" };
          const rec = buildResultadoRecord({
            folioNum: 1, px, medico: m, categoria: "laboratorio", fechaToma: "2026-12-07",
            estudio: "Perfil tiroideo SECRET_LAB_121", diagnostico: "Hipotiroidismo", cie10: "E03.9",
            valores: [{ parametro: "TSH", valor: "9.4", unidad: "mUI/L", ref: "0.4-4.0", bandera: true }],
            interpretacion: "Elevación aislada de TSH", observaciones: "Repetir en 6 semanas"
          });
          await saveAndEmitDoc("resultados", rec);
          const rawLs = localStorage.getItem(RK("resultados")) || "";
          const pdf = buildResultadoPdfDoc(rec, null, "marino", {});
          stateResultados = { nextFolio: 1, items: [] };
          await unlockVault("clave-lab-121-segura", false);
          return !!pdf && pdf.output("arraybuffer").byteLength > 1500 &&
            rawLs.length > 40 && !/SECRET_LAB_121|E03\.9|Hipotiroidismo|9\.4/i.test(rawLs) &&
            stateResultados.items.length === 1 && stateResultados.items[0].folio === "LAB-000001";
        }));

        t("122. v1.27: buildPatientTimeline y buildResumenClinicoPdfDoc integran resultados (LAB-000001)", () => {
          if (!window.jspdf) return false;
          const px = normalizePaciente({ id: "px_res4", nombres: "Diego", apellidos: "Soto", edad: 44, sexo: "M" });
          const lab = buildResultadoRecord({
            folioNum: 1, px, medico: { nombre: "Dr. Test", cedula: "123456" }, categoria: "imagen",
            estudio: "Radiografía de tórax PA", diagnostico: "Control", valores: [], interpretacion: "Campos pulmonares limpios"
          });
          const src = { hc: {}, notas: [], recetas: [], estudios: [], refs: [], agenda: [], consents: [], resultados: [lab] };
          const tlAll = buildPatientTimeline("px_res4", "todo", src);
          const tlLab = buildPatientTimeline("px_res4", "resultado", src);
          const pdf = buildResumenClinicoPdfDoc(px, { hc: null, notas: [], recetas: [], estudios: [], refs: [], consents: [], resultados: [lab] }, null, "marino", {});
          return tlAll.length === 1 && tlLab.length === 1 && tlLab[0].folio === "LAB-000001" &&
            !!pdf && pdf.output("arraybuffer").byteLength > 1500;
        });

        t("123. v1.27: validateNotaBorrador valida whitelist/TTL y rechaza origen o campos inválidos", () => {
          const now = Date.parse("2026-12-07T18:00:00Z");
          const okIn = {
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Test1234",
            creado: "2026-12-07T18:00:00Z", expira: "2026-12-07T18:09:00Z",
            origen: { app: "mg", nombre: "MG Assist", version: "1.6.14" },
            paciente: { nombre: "Ana López", edad: 30, sexo: "F" },
            nota: { tipo: "Consulta externa", subjetivo: "Cefalea frontal", diagnostico: "Migraña", cie10: "G43", plan: "Paracetamol", extraProhibido: "X" }
          };
          const vOk = validateNotaBorrador(okIn, now);
          const vExp = validateNotaBorrador(okIn, now + 15 * 60 * 1000);
          const vApp = validateNotaBorrador(Object.assign({}, okIn, { origen: { app: "desconocida" } }), now);
          const vVac = validateNotaBorrador(Object.assign({}, okIn, { nota: { tipo: "Consulta externa" } }), now);
          return vOk.ok && !("extraProhibido" in vOk.b.nota) && vOk.b.nota.cie10 === "G43" &&
            !vExp.ok && vExp.caducado && !vApp.ok && !vVac.ok;
        });

        await ta("124. v1.27: respaldo cifrado a-v2 conserva ra_v1_receta_resultados y borrador de nota se borra al bloquear", () => scratch("clave-lab-124-segura", async () => {
          await createVault("clave-lab-124-segura");
          const px = normalizePaciente({ id: "px_bklab", nombres: "Lucía", apellidos: "Cruz", edad: 33, sexo: "F" });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          const lab = buildResultadoRecord({ folioNum: 1, px, medico: { nombre: "Dr. X", cedula: "7654321" }, estudio: "EGO", valores: [{ parametro: "Leucocitos", valor: "0-2", ref: "0-5" }] });
          await saveAndEmitDoc("resultados", lab);
          sessionStorage.setItem(NOTA_INBOX_KEY, JSON.stringify({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Lock1234",
            creado: new Date().toISOString(), expira: new Date(Date.now() + 300000).toISOString(),
            origen: { app: "mg", nombre: "MG Assist", version: "1.6.14" },
            paciente: { nombre: "Lucía Cruz" },
            nota: { diagnostico: "Control sano" }
          }));
          const hadBeforeLock = sessionStorage.getItem(NOTA_INBOX_KEY) !== null;
          const env = await exportRecetaBackup("respaldo-lab-124");
          lockVault("test");
          const goneAfterLock = sessionStorage.getItem(NOTA_INBOX_KEY) === null;
          localStorage.removeItem(RK("resultados"));
          stateResultados = { nextFolio: 1, items: [] };
          await importRecetaBackup(env, "respaldo-lab-124");
          await unlockVault("clave-lab-124-segura", false);
          return hadBeforeLock && goneAfterLock && $("res-diag").dataset.cie10Attached === "1" && !!$("modal-resultado") &&
            stateResultados.items.length === 1 && stateResultados.items[0].folio === "LAB-000001";
        }));

"""

sw_raw = rd(RECETA_SW)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "// sw.js — Service Worker Offline-First para Recetario v1.26 (residentassist.app/apps/receta/)", "// sw.js — Service Worker Offline-First para Recetario v1.27 (residentassist.app/apps/receta/)")
sw = rep(sw, 'const CACHE_NAME = "receta-assist-v1.26";', 'const CACHE_NAME = "receta-assist-v1.27";')
wr(RECETA_SW, eol(sw_raw, sw))

h_raw = rd(RECETA_HTML)
h = h_raw.replace("\r\n", "\n")

h = rep(h, "Recetario v1.26", "Recetario v1.27", h.count("Recetario v1.26"))
h = rep(h, '<span class="spec-pill">v1.26</span>', '<span class="spec-pill">v1.27</span>')
h = rep(h, 'const VERSION = "1.26";', 'const VERSION = "1.27";')
h = rep(h, "Autodiagnóstico determinístico (119 pruebas)", "Autodiagnóstico determinístico (124 pruebas)")
h = rep(h, "Ejecutar pruebas (119)", "Ejecutar pruebas (124)")
h = rep(h, '    .exp-ev.is-consent { border-left-color: var(--gold-2); }\n', CSS_V127 + "\n")

# Boton + Resultado y filtro resultado en #modal-expediente
h = rep(
    h,
    '        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-est">Estudios</button>\n',
    '        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-est">Estudios</button>\n'
    '        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-res">+ Resultado</button>\n',
)
h = rep(
    h,
    '        <button type="button" class="pill" data-efilt="estudio">Estudios</button>\n',
    '        <button type="button" class="pill" data-efilt="estudio">Estudios</button>\n'
    '        <button type="button" class="pill" data-efilt="resultado">Resultados</button>\n',
)

# Modal resultado
h = rep(
    h,
    '        <button type="button" class="btn btn-secondary" id="btn-ci-cancel">Cerrar</button>\n'
    '      </div>\n'
    '    </div>\n'
    '  </div>',
    HTML_MODAL_RESULTADO,
)

# Constantes, estado, vaultKeyList, openWithRawDek, lockVault, saveAndEmitDoc
h = rep(
    h,
    '      const INBOX_KEY = "ra_v1_receta_inbox";\n',
    '      const INBOX_KEY = "ra_v1_receta_inbox";\n'
    '      const NOTA_INBOX_KEY = "ra_v1_receta_nota_inbox";\n',
)
h = rep(
    h,
    '      let stateConsent = { nextFolio: 1, items: [] }; // v1.26 · ra_v1_receta_consent (cifrada)\n',
    '      let stateConsent = { nextFolio: 1, items: [] }; // v1.26 · ra_v1_receta_consent (cifrada)\n'
    '      let stateResultados = { nextFolio: 1, items: [] }; // v1.27 · ra_v1_receta_resultados (cifrada)\n',
)
h = rep(
    h,
    '      let estDraft = [];\n',
    '      let estDraft = [];\n      let resDraftRows = [];\n',
)
h = rep(
    h,
    '      let importHashPending = false;\n',
    '      let importHashPending = false;\n      let notaHashPending = false;\n',
)
h = rep(
    h,
    'return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas"), RK("hc"), RK("consent")];',
    'return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda"), RK("plantillas"), RK("notas"), RK("hc"), RK("consent"), RK("resultados")];',
)
h = rep(
    h,
    '        const consentRaw = await decryptSection("consent", localStorage.getItem(RK("consent")), dek, meta.vaultId, { nextFolio: 1, items: [] });\n',
    '        const consentRaw = await decryptSection("consent", localStorage.getItem(RK("consent")), dek, meta.vaultId, { nextFolio: 1, items: [] });\n'
    '        const resRaw = await decryptSection("resultados", localStorage.getItem(RK("resultados")), dek, meta.vaultId, { nextFolio: 1, items: [] });\n',
)
h = rep(
    h,
    '        stateConsent = normalizeDocState(consentRaw);\n',
    '        stateConsent = normalizeDocState(consentRaw);\n'
    '        stateResultados = normalizeDocState(resRaw);\n',
)
h = rep(
    h,
    '        stateNotas = { nextFolio: 1, items: [] }; stateHc = { nextFolio: 1, items: {} }; stateConsent = { nextFolio: 1, items: [] }; expPxId = null; expFilter = "todo"; expChartMetric = "ta"; adendaFolio = null;\n',
    '        stateNotas = { nextFolio: 1, items: [] }; stateHc = { nextFolio: 1, items: {} }; stateConsent = { nextFolio: 1, items: [] }; stateResultados = { nextFolio: 1, items: [] }; expPxId = null; expFilter = "todo"; expChartMetric = "ta"; adendaFolio = null;\n',
)
h = rep(
    h,
    '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda", "modal-hc", "modal-consent"].forEach',
    '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita", "modal-expediente", "modal-nota", "modal-nota-adenda", "modal-hc", "modal-consent", "modal-resultado"].forEach',
)
h = rep(
    h,
    '        rxDraftItems = [];\n        clearInbox();\n',
    '        rxDraftItems = [];\n        clearInbox();\n        clearNotaInbox();\n',
)
h = rep(
    h,
    '        const cur = section === "estudios" ? stateEstudios : (section === "notas" ? stateNotas : (section === "consent" ? stateConsent : stateRefs));\n'
    '        const next = nextDocState(cur, rec);\n'
    '        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada\n'
    '        if (section === "estudios") stateEstudios = next; else if (section === "notas") stateNotas = next; else if (section === "consent") stateConsent = next; else stateRefs = next;',
    '        const cur = section === "estudios" ? stateEstudios : (section === "notas" ? stateNotas : (section === "consent" ? stateConsent : (section === "resultados" ? stateResultados : stateRefs)));\n'
    '        const next = nextDocState(cur, rec);\n'
    '        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada\n'
    '        if (section === "estudios") stateEstudios = next; else if (section === "notas") stateNotas = next; else if (section === "consent") stateConsent = next; else if (section === "resultados") stateResultados = next; else stateRefs = next;',
)

# Insertar funciones puras Fase 4 y enlazarlas en Resumen PDF y Timeline
h = rep(
    h,
    '      function buildResumenClinicoPdfDoc(px, data, sigDataUrl, membreteId, imgs) {\n',
    FASE4_PURE_JS + "\n\n      function buildResumenClinicoPdfDoc(px, data, sigDataUrl, membreteId, imgs) {\n",
)
h = rep(
    h,
    '          refs: stateRefs.items,\n          consents: stateConsent.items\n        };',
    '          refs: stateRefs.items,\n          consents: stateConsent.items,\n          resultados: stateResultados.items\n        };',
)
h = rep(
    h,
    '        const ciPx = (d.consents || []).filter((c) => c && c.paciente && c.paciente.id === px.id).length;\n'
    '        if (estPx || refPx || ciPx) {\n'
    '          pdfField(ctx, "Otros documentos archivados en expediente", `Solicitudes de estudios: ${estPx}  ·  Hojas de referencia: ${refPx}  ·  Consentimientos informados: ${ciPx}`);\n'
    '        }',
    '        const resPx = (d.resultados || []).filter((r) => r && r.paciente && r.paciente.id === px.id).slice(0, 5);\n'
    '        if (resPx.length) {\n'
    '          const lTxt = resPx.map((r) => `${r.folio} (${r.fechaToma || r.fecha}) · ${r.estudio}: ${r.valores && r.valores.length ? r.valores.map((x) => x.parametro + " " + x.valor + (x.unidad ? " " + x.unidad : "")).join(", ") : (r.interpretacion || "Registrado")}`).join("\\n");\n'
    '          pdfField(ctx, "Resultados diagnósticos recientes", lTxt);\n'
    '        }\n'
    '        const ciPx = (d.consents || []).filter((c) => c && c.paciente && c.paciente.id === px.id).length;\n'
    '        if (estPx || refPx || ciPx) {\n'
    '          pdfField(ctx, "Otros documentos archivados en expediente", `Solicitudes de estudios: ${estPx}  ·  Hojas de referencia: ${refPx}  ·  Consentimientos informados: ${ciPx}`);\n'
    '        }',
)
h = rep(
    h,
    '          consents: stateConsent.items\n        };',
    '          consents: stateConsent.items,\n          resultados: stateResultados.items\n        };',
)
h = rep(
    h,
    '        (d.agenda || []).forEach((c) => {\n',
    '        (d.resultados || []).forEach((rs) => {\n'
    '          if (!rs || !rs.paciente || rs.paciente.id !== pxId) return;\n'
    '          const valsTxt = (rs.valores || []).slice(0, 3).map((x) => x.parametro + ": " + x.valor + (x.unidad ? " " + x.unidad : "")).join(" · ");\n'
    '          out.push({\n'
    '            tipoEv: "resultado", ts: evTsFrom(rs, rs.fecha, rs.hora), fecha: rs.fecha || "", hora: rs.hora || "",\n'
    '            folio: rs.folio, titulo: (RES_CATEGORIAS[rs.categoria] || "Estudio") + " · " + (rs.estudio || "Resultado"),\n'
    '            resumen: [valsTxt, rs.interpretacion].filter(Boolean).join(" — "),\n'
    '            estado: rs.hayAlterado ? "urgente" : (rs.estado || "emitida"), raw: rs\n'
    '          });\n'
    '        });\n'
    '        (d.agenda || []).forEach((c) => {\n',
)

# Badge y acciones en renderExpediente
h = rep(
    h,
    '          const bTxt = ev.estado === "anulada" ? "Anulada" : (ev.estado === "urgente" ? "Urgente" : (ev.tipoEv === "nota" && ev.adendas ? `Emitida · ${ev.adendas} adenda(s)` : ev.estado));',
    '          const bTxt = ev.estado === "anulada" ? "Anulada" : (ev.estado === "urgente" ? (ev.tipoEv === "resultado" ? "Con alteraciones" : "Urgente") : (ev.tipoEv === "nota" && ev.adendas ? `Emitida · ${ev.adendas} adenda(s)` : ev.estado));',
)
h = rep(
    h,
    '          } else if (ev.tipoEv === "referencia") {\n'
    '            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";\n'
    '            bPdf.onclick = () => { try { buildReferenciaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };\n'
    '            act.appendChild(bPdf);\n'
    '          }',
    '          } else if (ev.tipoEv === "referencia") {\n'
    '            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";\n'
    '            bPdf.onclick = () => { try { buildReferenciaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };\n'
    '            act.appendChild(bPdf);\n'
    '          } else if (ev.tipoEv === "resultado") {\n'
    '            const bPdf = document.createElement("button"); bPdf.type = "button"; bPdf.className = "btn btn-primary btn-sm"; bPdf.textContent = "PDF";\n'
    '            bPdf.onclick = () => { try { buildResultadoPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf"); } catch (e) { showToast(e.message); } };\n'
    '            const bDup = document.createElement("button"); bDup.type = "button"; bDup.className = "btn btn-secondary btn-sm"; bDup.textContent = "Nuevo similar";\n'
    '            bDup.onclick = () => openResultado(ev.raw, px.id);\n'
    '            act.appendChild(bPdf); act.appendChild(bDup);\n'
    '          }',
)

# Insertar UI de resultados e inbox de notas
h = rep(
    h,
    '      /* --------------------------------------------------- v1.26 · UI Consentimiento Informado y Resumen Clínico */',
    RES_UI_JS + "\n\n      /* --------------------------------------------------- v1.26 · UI Consentimiento Informado y Resumen Clínico */",
)
h = rep(
    h,
    '      function clearInbox() { try { sessionStorage.removeItem(INBOX_KEY); } catch (_) {} }',
    APPLY_NOTA_JS + '\n      function clearInbox() { try { sessionStorage.removeItem(INBOX_KEY); } catch (_) {} }',
)

# renderInboxUi: soporte para ra_v1_receta_nota_inbox + #importar-nota
h = rep(
    h,
    '        if (importHashPending && rd.ok && unlocked) { importHashPending = false; openImportSheet(); }\n'
    '      }',
    '        const rdn = readNotaInbox();\n'
    '        if (!rdn.ok && notaHashPending) {\n'
    '          notaHashPending = false;\n'
    '          showToast(rdn.vacio ? "No hay nota pendiente (pudo caducar a los 10 min)." : "La nota pendiente no es válida y se borró: " + rdn.motivo);\n'
    '        }\n'
    '        if (rdn.ok && !unlocked && !$("inbox-aviso-unlock").innerHTML) {\n'
    '          $("inbox-aviso-unlock").innerHTML = `<div class="alert warn"><strong>Hay una nota clínica de ${esc(BORR_APPS[rdn.b.origen.app])} esperando.</strong> Inicia sesión para revisarla e integrarla.</div>`;\n'
    '        }\n'
    '        if (rdn.ok && unlocked && open.className === "hidden") {\n'
    '          open.className = "card";\n'
    '          open.innerHTML = `<div class="sec-head"><h3><svg class="ic gold"><use href="#i-file"/></svg> Nota clínica pendiente</h3><span class="badge warn">Vence en ${minutosRestantes(rdn.b)} min</span></div>` +\n'
    '            `<p class="muted">${esc(BORR_APPS[rdn.b.origen.app])} mandó un borrador de nota para revisar y guardar en el expediente.</p>` +\n'
    '            `<div class="btn-row"><button type="button" class="btn btn-primary" id="btn-nota-inbox-revisar">Revisar en Nota SOAP</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-inbox-descartar">Descartar</button></div>`;\n'
    '          $("btn-nota-inbox-revisar").onclick = () => applyNotaBorrador(rdn.b);\n'
    '          $("btn-nota-inbox-descartar").onclick = () => { clearNotaInbox(); renderInboxUi(); showToast("Borrador de nota descartado."); };\n'
    '        }\n'
    '        if (notaHashPending && rdn.ok && unlocked) { notaHashPending = false; applyNotaBorrador(rdn.b); }\n'
    '        if (importHashPending && rd.ok && unlocked) { importHashPending = false; openImportSheet(); }\n'
    '      }',
)

# Guardas de pruebas: memSnapshot, memRestore, scratch
h = rep(
    h,
    '          notas: stateNotas, hc: stateHc, consent: stateConsent, expPxId: expPxId,',
    '          notas: stateNotas, hc: stateHc, consent: stateConsent, resultados: stateResultados, expPxId: expPxId,',
)
h = rep(
    h,
    '          inbox: (() => { try { return sessionStorage.getItem(INBOX_KEY); } catch (_) { return null; } })(),',
    '          inbox: (() => { try { return sessionStorage.getItem(INBOX_KEY); } catch (_) { return null; } })(),\n'
    '          notaInbox: (() => { try { return sessionStorage.getItem(NOTA_INBOX_KEY); } catch (_) { return null; } })(),',
)
h = rep(
    h,
    '        stateNotas = s.notas || { nextFolio: 1, items: [] }; stateHc = normalizeHcState(s.hc); stateConsent = normalizeDocState(s.consent); expPxId = s.expPxId;',
    '        stateNotas = s.notas || { nextFolio: 1, items: [] }; stateHc = normalizeHcState(s.hc); stateConsent = normalizeDocState(s.consent); stateResultados = normalizeDocState(s.resultados); expPxId = s.expPxId;',
)
h = rep(
    h,
    '        try { if (s.inbox === null || s.inbox === undefined) sessionStorage.removeItem(INBOX_KEY); else sessionStorage.setItem(INBOX_KEY, s.inbox); } catch (_) {}',
    '        try { if (s.inbox === null || s.inbox === undefined) sessionStorage.removeItem(INBOX_KEY); else sessionStorage.setItem(INBOX_KEY, s.inbox); } catch (_) {}\n'
    '        try { if (s.notaInbox === null || s.notaInbox === undefined) sessionStorage.removeItem(NOTA_INBOX_KEY); else sessionStorage.setItem(NOTA_INBOX_KEY, s.notaInbox); } catch (_) {}',
)
h = rep(
    h,
    '          const sv = { dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs, ag: stateAgenda, tp: statePlantillas, sig: stateFirma, imgs: stateImgs, act: activePxId };\n',
    '          const sv = { dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs, ag: stateAgenda, tp: statePlantillas, notas: stateNotas, hc: stateHc, consent: stateConsent, resultados: stateResultados, sig: stateFirma, imgs: stateImgs, act: activePxId };\n',
    2,
)
h = rep(
    h,
    '            vaultDek = sv.dek; vaultId = sv.id; statePacientes = sv.px; stateRecetas = sv.rx; stateEstudios = sv.est; stateRefs = sv.ref; stateAgenda = sv.ag; statePlantillas = sv.tp; stateFirma = sv.sig; stateImgs = sv.imgs; activePxId = sv.act;',
    '            vaultDek = sv.dek; vaultId = sv.id; statePacientes = sv.px; stateRecetas = sv.rx; stateEstudios = sv.est; stateRefs = sv.ref; stateAgenda = sv.ag; statePlantillas = sv.tp; stateNotas = sv.notas; stateHc = sv.hc; stateConsent = sv.consent; stateResultados = sv.resultados; stateFirma = sv.sig; stateImgs = sv.imgs; activePxId = sv.act;',
    2,
)

# Hash #importar-nota y RACIE10 en #res-diag
h = rep(
    h,
    '      importHashPending = window.location.hash === "#importar";\n'
    '      if (window.location.hash) { try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {} } // el hash solo avisa: no lleva datos\n'
    '      window.addEventListener("hashchange", () => {\n'
    '        if (window.location.hash !== "#importar") return;\n'
    '        importHashPending = true;\n'
    '        try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {}\n'
    '        renderAll();\n'
    '      });',
    '      importHashPending = window.location.hash === "#importar";\n'
    '      notaHashPending = window.location.hash === "#importar-nota";\n'
    '      if (window.location.hash) { try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {} } // el hash solo avisa: no lleva datos\n'
    '      window.addEventListener("hashchange", () => {\n'
    '        if (window.location.hash === "#importar") importHashPending = true;\n'
    '        else if (window.location.hash === "#importar-nota") notaHashPending = true;\n'
    '        else return;\n'
    '        try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {}\n'
    '        renderAll();\n'
    '      });',
)
h = rep(
    h,
    '        window.RACIE10.attach({ diagInput: $("ci-diag"), codeInput: $("ci-cie10") });\n',
    '        window.RACIE10.attach({ diagInput: $("ci-diag"), codeInput: $("ci-cie10") });\n'
    '        window.RACIE10.attach({ diagInput: $("res-diag"), codeInput: $("res-cie10") });\n',
)

# 5 nuevas autopruebas 120-124
h = rep(
    h,
    '        const passCount = res.filter((x) => x.pass).length;\n',
    NEW_TESTS_120_124 + '        const passCount = res.filter((x) => x.pass).length;\n',
)

wr(RECETA_HTML, eol(h_raw, h))
print("OK Recetario v1.27 parcheado")
