#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.4: agenda de citas cifrada dentro de la bóveda.
Clave nueva ra_v1_receta_agenda (AES-GCM, misma DEK y AAD por sección que recetas/estudios), máximo 1000 citas.
Tarjeta «Agenda de hoy» en Inicio, hoja de Agenda (día y semana), hoja de acciones, formulario con aviso de empalme,
botón «Citas» por paciente y comprobante de cita en PDF (sin nota privada). Pruebas: 49 -> 57.
Uso: patch_receta_v1.4.py <repo residentassist>
Todo se aplica en memoria; solo se escribe si todos los rep pasan.
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
docs = []


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel
        docs.append(self)

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:100]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


a = Doc("apps/receta/index.html")
rep = a.rep

# ---------------------------------------------------------------- versión y contadores
rep("/* Recetario v1.3.1 · Tema Base44", "/* Recetario v1.4 · Tema Base44")
rep('<h1>Recetario <span class="spec-pill">v1.3.1</span></h1>', '<h1>Recetario <span class="spec-pill">v1.4</span></h1>')
rep("<h3>Autodiagnóstico determinístico (49 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (57 pruebas)</h3>")
rep("Ejecutar pruebas (49)</button>", "Ejecutar pruebas (57)</button>")
rep('const VERSION = "1.3.1";', 'const VERSION = "1.4.0";')
rep("/* --------------------------------------------------- 49 Pruebas determinísticas */", "/* --------------------------------------------------- 57 Pruebas determinísticas */")

# ---------------------------------------------------------------- icono y CSS mínimo
rep('<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>',
    '<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>\n'
    '    <symbol id="i-cal" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></symbol>')
rep("    .list-item.active { border-color: var(--gold-line); background: var(--gold-soft); }\n",
    "    .list-item.active { border-color: var(--gold-line); background: var(--gold-soft); }\n"
    "    .list-item.tap { cursor: pointer; }\n")

rep('input[type="text"], input[type="password"], input[type="number"], input[type="date"], input[type="tel"], select, textarea {',
    'input[type="text"], input[type="password"], input[type="number"], input[type="date"], input[type="time"], input[type="tel"], select, textarea {')

# ---------------------------------------------------------------- Inicio: tarjeta «Agenda de hoy»
rep("""        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-pdf"/></svg> Documentos clínicos</h3>""",
"""        <div class="card" id="agenda-card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-cal"/></svg> Agenda de hoy</h3>
            <span class="badge gold" id="agenda-hoy-badge">Sin citas</span>
          </div>
          <p class="muted" id="agenda-hoy-fecha"></p>
          <div id="agenda-hoy-alert"></div>
          <div id="agenda-hoy-list" style="display:flex;flex-direction:column;gap:8px"></div>
          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-ag-new"><svg class="ic"><use href="#i-plus"/></svg> Nueva cita</button>
            <button type="button" class="btn btn-secondary" id="btn-ag-open"><svg class="ic"><use href="#i-cal"/></svg> Ver agenda</button>
          </div>
        </div>

        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-pdf"/></svg> Documentos clínicos</h3>""")

# ---------------------------------------------------------------- hojas modales (antes de la confirmación, para que ésta quede encima)
rep("  <!-- MODAL CONFIRMACIÓN (cero alert/confirm nativo) -->",
"""  <!-- MODAL AGENDA (v1.4): día y semana -->
  <div class="modal-backdrop" id="modal-agenda">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ag-title">
      <div class="modal-head">
        <h3 id="ag-title">Agenda</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="ag-count-badge">0 / 1000</span><button type="button" class="icon-round" id="btn-ag-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div class="pill-wrap" id="ag-view" role="group" aria-label="Vista de la agenda">
        <button type="button" class="pill active" data-view="dia">Día</button>
        <button type="button" class="pill" data-view="semana">Semana</button>
      </div>
      <div style="display:flex;align-items:center;gap:8px">
        <button type="button" class="icon-round" id="btn-ag-prev" aria-label="Anterior"><svg class="ic"><use href="#i-back"/></svg></button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-ag-today" style="flex:1">Hoy</button>
        <button type="button" class="icon-round" id="btn-ag-next" aria-label="Siguiente"><svg class="ic" style="transform:rotate(180deg)"><use href="#i-back"/></svg></button>
      </div>
      <strong id="ag-label" style="text-align:center"></strong>
      <div id="ag-alert"></div>
      <div id="ag-list" style="display:flex;flex-direction:column;gap:8px"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ag-new2"><svg class="ic"><use href="#i-plus"/></svg> Nueva cita</button>
        <button type="button" class="btn btn-secondary" id="btn-ag-cerrar">Cerrar</button>
      </div>
    </div>
  </div>

  <!-- MODAL ACCIONES DE LA CITA (v1.4) -->
  <div class="modal-backdrop" id="modal-cita-acc">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ca-title">
      <div class="modal-head">
        <h3 id="ca-title">Cita</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge" id="ca-estado">Programada</span><button type="button" class="icon-round" id="btn-ca-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div class="card-2" id="ca-info" style="display:flex;flex-direction:column;gap:4px"></div>
      <span class="mini-label">Cambiar estado</span>
      <div class="btn-row" id="ca-states"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ca-receta"><svg class="ic"><use href="#i-rx"/></svg> Abrir receta</button>
        <button type="button" class="btn btn-secondary" id="btn-ca-edit">Editar</button>
      </div>
      <div class="btn-duo">
        <button type="button" class="btn btn-secondary" id="btn-ca-pdf"><svg class="ic"><use href="#i-pdf"/></svg> Comprobante PDF</button>
        <button type="button" class="btn btn-danger" id="btn-ca-del"><svg class="ic"><use href="#i-trash"/></svg> Eliminar</button>
      </div>
      <button type="button" class="btn btn-secondary" id="btn-ca-cerrar">Cerrar</button>
    </div>
  </div>

  <!-- MODAL FORMULARIO DE CITA (v1.4) -->
  <div class="modal-backdrop" id="modal-cita">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ct-title">
      <div class="modal-head">
        <h3 id="ct-title">Nueva cita</h3>
        <button type="button" class="icon-round" id="btn-ct-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div><label class="mini-label" for="ct-px">Paciente *</label><select id="ct-px"></select></div>
      <div class="hidden" id="ct-free-wrap"><label class="mini-label" for="ct-free">Nombre del paciente (no está en la bóveda) *</label><input type="text" id="ct-free" maxlength="80" placeholder="Nombre y apellidos" /></div>
      <div class="grid-2">
        <div><label class="mini-label" for="ct-fecha">Fecha *</label><input type="date" id="ct-fecha" /></div>
        <div><label class="mini-label" for="ct-hora">Hora *</label><input type="time" id="ct-hora" step="300" /></div>
      </div>
      <div class="grid-2">
        <div><label class="mini-label" for="ct-dur">Duración</label><select id="ct-dur"></select></div>
        <div><label class="mini-label" for="ct-tipo">Tipo</label><select id="ct-tipo"></select></div>
      </div>
      <div><label class="mini-label" for="ct-motivo">Motivo</label><input type="text" id="ct-motivo" maxlength="120" placeholder="Ej. Control de presión arterial" /></div>
      <div class="hidden" id="ct-estado-wrap"><label class="mini-label" for="ct-estado">Estado</label><select id="ct-estado"></select></div>
      <div><label class="mini-label" for="ct-nota">Nota privada (nunca se imprime)</label><textarea id="ct-nota" maxlength="500" placeholder="Solo para ti, queda cifrada"></textarea></div>
      <div id="ct-overlap"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ct-save">Guardar cita</button>
        <button type="button" class="btn btn-secondary" id="btn-ct-cancel">Cerrar</button>
      </div>
    </div>
  </div>

  <!-- MODAL CONFIRMACIÓN (cero alert/confirm nativo) -->""")

# ---------------------------------------------------------------- estado y bóveda
rep("      let stateRefs = { nextFolio: 1, items: [] }; // v1.3 · ra_v1_receta_referencias (cifrada)\n",
    "      let stateRefs = { nextFolio: 1, items: [] }; // v1.3 · ra_v1_receta_referencias (cifrada)\n"
    "      let stateAgenda = { items: [] }; // v1.4 · ra_v1_receta_agenda (cifrada)\n")
rep('return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias")];',
    'return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias"), RK("agenda")];')
rep("let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef;",
    "let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg;")
rep('          encRef = await encryptSection("referencias", { nextFolio: 1, items: [] }, dek, vId);\n',
    '          encRef = await encryptSection("referencias", { nextFolio: 1, items: [] }, dek, vId);\n'
    '          encAg = await encryptSection("agenda", { items: [] }, dek, vId);\n')
rep('          safeSet(RK("referencias"), encRef);\n',
    '          safeSet(RK("referencias"), encRef);\n          safeSet(RK("agenda"), encAg);\n')
rep("        stateEstudios = { nextFolio: 1, items: [] };\n        stateRefs = { nextFolio: 1, items: [] };\n        activePxId = null;\n        touchActivity();",
    "        stateEstudios = { nextFolio: 1, items: [] };\n        stateRefs = { nextFolio: 1, items: [] };\n        stateAgenda = { items: [] };\n        activePxId = null;\n        touchActivity();")
rep('        const refs = await decryptSection("referencias", localStorage.getItem(RK("referencias")), dek, meta.vaultId, { nextFolio: 1, items: [] });\n',
    '        const refs = await decryptSection("referencias", localStorage.getItem(RK("referencias")), dek, meta.vaultId, { nextFolio: 1, items: [] });\n'
    '        const ag = await decryptSection("agenda", localStorage.getItem(RK("agenda")), dek, meta.vaultId, { items: [] });\n')
rep("        stateRefs = normalizeDocState(refs);\n",
    "        stateRefs = normalizeDocState(refs);\n        stateAgenda = normalizeAgenda(ag);\n")
rep("        stateEstudios = { nextFolio: 1, items: [] };\n        stateRefs = { nextFolio: 1, items: [] };\n        estDraft = [];\n"
    '        ["modal-estudios", "modal-referencia"].forEach(',
    "        stateEstudios = { nextFolio: 1, items: [] };\n        stateRefs = { nextFolio: 1, items: [] };\n        stateAgenda = { items: [] };\n        agSel = null; ctEditId = null;\n        estDraft = [];\n"
    '        ["modal-estudios", "modal-referencia", "modal-agenda", "modal-cita-acc", "modal-cita"].forEach(')

# renderAll refresca la agenda
rep("        renderHistorial();\n      }\n\n      $(\"btn-hdr-px\")",
    "        renderHistorial();\n        renderAgenda();\n      }\n\n      $(\"btn-hdr-px\")")

# lista de pacientes: botón «Citas»
rep("""              <button type="button" class="btn btn-secondary btn-sm js-px-ref">Referencia</button>
""", """              <button type="button" class="btn btn-secondary btn-sm js-px-ref">Referencia</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-cita"><svg class="ic"><use href="#i-cal"/></svg> Citas</button>
""")
rep("""          el.querySelector(".js-px-ref").onclick = () => { activePxId = p.id; openReferencia(null); };
""", """          el.querySelector(".js-px-ref").onclick = () => { activePxId = p.id; openReferencia(null); };
          el.querySelector(".js-px-cita").onclick = () => { activePxId = p.id; openCitaForm(null, p.id); };
""")

# ---------------------------------------------------------------- bloque de la agenda (antes de la guarda del autodiagnóstico)
rep("      /* --------------------------------------------------- Guarda del autodiagnóstico (v1.3.1) */\n",
r"""      /* --------------------------------------------------- v1.4 · Agenda de citas */
      /* Cifrada en ra_v1_receta_agenda con la misma DEK y el mismo AAD por sección que recetas y estudios. */
      const MAX_CITAS = 1000;
      const CITA_DURS = [15, 20, 30, 45, 60];
      const CITA_TIPOS = [["primera", "Primera vez"], ["subsecuente", "Subsecuente"], ["control", "Control"], ["procedimiento", "Procedimiento"]];
      const CITA_ESTADOS = [["programada", "Programada"], ["atendida", "Atendida"], ["no_acudio", "No acudió"], ["cancelada", "Cancelada"]];
      const CITA_ACCION = { programada: "Volver a programada", atendida: "Marcar atendida", no_acudio: "No acudió", cancelada: "Cancelar cita" };
      const DIAS_LARGO = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
      const MESES_LARGO = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
      const MESES_CORTO = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];

      function pad2(n) { return String(n).padStart(2, "0"); }
      function isFechaOk(f) {
        if (!/^\d{4}-\d{2}-\d{2}$/.test(String(f || ""))) return false;
        const d = new Date(f + "T00:00:00Z");
        return !isNaN(d.getTime()) && d.toISOString().slice(0, 10) === f;
      }
      function isHoraOk(h) { return /^([01]\d|2[0-3]):[0-5]\d$/.test(String(h || "")); }
      function fechaLocalStr(d) { const x = d || new Date(); return x.getFullYear() + "-" + pad2(x.getMonth() + 1) + "-" + pad2(x.getDate()); }
      function addDaysStr(f, n) { const d = new Date(f + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
      function diaSemana(f) { return new Date(f + "T00:00:00Z").getUTCDay(); }
      // Semana de lunes a domingo que contiene la fecha.
      function semanaDe(f) {
        const lunes = addDaysStr(f, -((diaSemana(f) + 6) % 7));
        return [0, 1, 2, 3, 4, 5, 6].map((i) => addDaysStr(lunes, i));
      }
      function fechaLarga(f) {
        if (!isFechaOk(f)) return String(f || "");
        const p = f.split("-").map(Number);
        return DIAS_LARGO[diaSemana(f)] + " " + p[2] + " de " + MESES_LARGO[p[1] - 1] + " de " + p[0];
      }
      function fechaDM(f) { if (!isFechaOk(f)) return String(f || ""); const p = f.split("-").map(Number); return p[2] + " " + MESES_CORTO[p[1] - 1]; }
      function fechaCorta(f) { if (!isFechaOk(f)) return String(f || ""); return DIAS_LARGO[diaSemana(f)].slice(0, 3) + " " + fechaDM(f); }
      function horaMin(h) { const p = String(h || "").split(":"); return Number(p[0]) * 60 + Number(p[1]); }
      function minToHora(m) { const x = ((Math.round(m) % 1440) + 1440) % 1440; return pad2(Math.floor(x / 60)) + ":" + pad2(x % 60); }
      const tipoLabel = (v) => (CITA_TIPOS.find((x) => x[0] === v) || [v, v])[1];
      const estadoLabel = (v) => (CITA_ESTADOS.find((x) => x[0] === v) || [v, v])[1];
      const estadoClase = (v) => (v === "atendida" ? "ok" : v === "programada" ? "gold" : v === "no_acudio" ? "warn" : "danger");

      function normalizeAgenda(x) {
        const items = x && typeof x === "object" && Array.isArray(x.items) ? x.items : [];
        return { items: items.filter((c) => c && typeof c === "object" && c.id).map(normalizeCita) };
      }
      function normalizeCita(raw) {
        const r = raw && typeof raw === "object" ? raw : {};
        const dur = Number(r.duracion);
        return {
          formato: "ra-cita",
          version: "1.0.0",
          id: typeof r.id === "string" && r.id ? r.id : "c_" + Date.now().toString(36) + "_" + randomId(4),
          pacienteId: r.pacienteId ? String(r.pacienteId) : null,
          pacienteNombre: String(r.pacienteNombre || "").trim().slice(0, 80),
          fecha: String(r.fecha || "").trim(),
          hora: String(r.hora || "").trim(),
          duracion: CITA_DURS.includes(dur) ? dur : 30,
          motivo: String(r.motivo || "").trim().slice(0, 120),
          tipo: CITA_TIPOS.some((x) => x[0] === r.tipo) ? r.tipo : "primera",
          estado: CITA_ESTADOS.some((x) => x[0] === r.estado) ? r.estado : "programada",
          nota: String(r.nota || "").trim().slice(0, 500),
          creada: typeof r.creada === "string" && r.creada ? r.creada : new Date().toISOString()
        };
      }
      function validateCita(c) {
        const falta = [];
        if (!c.pacienteId && !c.pacienteNombre) falta.push("paciente (de la bóveda o nombre libre)");
        if (!isFechaOk(c.fecha)) falta.push("fecha válida");
        if (!isHoraOk(c.hora)) falta.push("hora válida");
        return falta;
      }
      function nombreCita(c, pxList) {
        const p = c.pacienteId ? (pxList || []).find((x) => x.id === c.pacienteId) : null;
        return p ? (p.nombres + " " + p.apellidos).trim() : (c.pacienteNombre || "Paciente sin nombre");
      }
      const citaActiva = (c) => c.estado === "programada" || c.estado === "atendida";
      const citaFin = (c) => horaMin(c.hora) + c.duracion;
      function cmpCita(x, y) {
        return (x.hora < y.hora ? -1 : x.hora > y.hora ? 1 : 0) || (String(x.creada) < String(y.creada) ? -1 : String(x.creada) > String(y.creada) ? 1 : 0) || (x.id < y.id ? -1 : x.id > y.id ? 1 : 0);
      }
      // Citas de un día, ordenadas por hora.
      function citasDelDia(items, f) { return items.filter((c) => c.fecha === f).sort(cmpCita); }
      // Citas activas del mismo día que se encienman con la dada (las canceladas y las que no acudieron no estorban).
      function citasTraslape(items, c) {
        if (!citaActiva(c)) return [];
        return items.filter((o) => o.id !== c.id && o.fecha === c.fecha && citaActiva(o) && horaMin(c.hora) < citaFin(o) && horaMin(o.hora) < citaFin(c));
      }
      function nextAgendaState(state, cita) {
        const items = state.items.slice();
        const i = items.findIndex((x) => x.id === cita.id);
        if (i >= 0) items[i] = cita;
        else {
          if (items.length >= MAX_CITAS) throw new Error("La agenda llegó al límite de " + MAX_CITAS + " citas. Elimina citas antiguas para agregar más.");
          items.push(cita);
        }
        return { items };
      }
      async function saveCita(raw) {
        const c = normalizeCita(raw);
        const falta = validateCita(c);
        if (falta.length) throw new Error("Falta: " + falta.join(", "));
        const next = nextAgendaState(stateAgenda, c);
        await persistSection("agenda", next); // si hay QuotaExceededError lanza y no se cambia nada
        stateAgenda = next;
        return c;
      }
      async function setCitaEstado(id, estado) {
        if (!CITA_ESTADOS.some((x) => x[0] === estado)) throw new Error("Estado de cita no válido.");
        const c = stateAgenda.items.find((x) => x.id === id);
        if (!c) throw new Error("Cita no encontrada.");
        return saveCita(Object.assign({}, c, { estado }));
      }
      async function deleteCita(id) {
        const next = { items: stateAgenda.items.filter((x) => x.id !== id) };
        await persistSection("agenda", next);
        stateAgenda = next;
      }

      /* Comprobante de cita: sin nota privada. */
      function comprobanteCitaTexto(c, nombre) {
        return "Cita programada para " + nombre + " el " + fechaLarga(c.fecha) + " a las " + c.hora + (c.motivo ? ", " + c.motivo : "") + ".";
      }
      function buildCitaPdfDoc(c, nombre, medico, sigDataUrl, membreteId, imgs) {
        const rec = { folio: "C-" + String(c.id).replace(/[^A-Za-z0-9]/g, "").slice(-4).toUpperCase(), fecha: fechaLocalStr(), medico: Object.assign({}, medico) };
        const ctx = pdfDocBegin(rec, "COMPROBANTE DE CITA", membreteId, imgs);
        const { doc, L, R } = ctx;
        pdfField(ctx, "Paciente", nombre);
        pdfField(ctx, "Fecha y hora", fechaLarga(c.fecha) + ", " + c.hora + " h (duración " + c.duracion + " min)");
        pdfField(ctx, "Tipo de consulta", tipoLabel(c.tipo));
        if (c.motivo) pdfField(ctx, "Motivo", c.motivo);
        ctx.y += 10;
        const lines = pdfLines(doc, comprobanteCitaTexto(c, nombre), R - L - 8);
        pdfEnsure(ctx, lines.length * 17 + 8);
        doc.setFont("times", "bold"); doc.setFontSize(13); doc.setTextColor(...ctx.accent);
        doc.text(lines, L + 8, ctx.y);
        ctx.y += lines.length * 17 + 8;
        return pdfDocFinish(ctx, sigDataUrl, "Comprobante de cita");
      }

      /* UI de la agenda */
      let agView = "dia", agDate = fechaLocalStr(), agSel = null, ctEditId = null;
      const horaFinTxt = (c) => minToHora(citaFin(c));
      const agOpen = () => $("modal-agenda").classList.contains("open");

      (function buildAgendaSelects() {
        $("ct-dur").innerHTML = CITA_DURS.map((d) => `<option value="${d}">${d} min</option>`).join("");
        $("ct-tipo").innerHTML = CITA_TIPOS.map((x) => `<option value="${x[0]}">${x[1]}</option>`).join("");
        $("ct-estado").innerHTML = CITA_ESTADOS.map((x) => `<option value="${x[0]}">${x[1]}</option>`).join("");
      })();

      function citaRowEl(c, items) {
        const el = document.createElement("div");
        el.className = "list-item tap";
        el.tabIndex = 0;
        el.setAttribute("role", "button");
        if (c.estado === "cancelada") el.style.opacity = "0.7";
        const ov = citasTraslape(items, c).length > 0;
        el.innerHTML = `<div class="sec-head"><strong class="tabular">${esc(c.hora)} – ${esc(horaFinTxt(c))}</strong><span class="badge ${estadoClase(c.estado)}">${esc(estadoLabel(c.estado))}</span></div>
          <div>${esc(nombreCita(c, statePacientes))}</div>
          <div class="muted">${esc(tipoLabel(c.tipo))}${c.motivo ? " · " + esc(c.motivo) : ""}</div>${ov ? '<div><span class="badge warn">Se empalma con otra cita</span></div>' : ""}`;
        const go = () => openCitaAcc(c.id);
        el.addEventListener("click", go);
        el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
        return el;
      }
      function avisoTraslapeHtml(lista, items) {
        const n = lista.filter((c) => citasTraslape(items, c).length > 0).length;
        return n ? `<div class="alert warn">Aviso: ${n} ${n === 1 ? "cita se empalma" : "citas se empalman"} con otra. Puedes conservarlas o reprogramarlas.</div>` : "";
      }

      function renderAgenda() {
        if (!vaultDek) return;
        const hoy = fechaLocalStr();
        const dia = citasDelDia(stateAgenda.items, hoy);
        $("agenda-hoy-fecha").textContent = "Hoy, " + fechaLarga(hoy);
        $("agenda-hoy-badge").textContent = dia.length ? dia.length + (dia.length === 1 ? " cita" : " citas") : "Sin citas";
        $("agenda-hoy-alert").innerHTML = avisoTraslapeHtml(dia, stateAgenda.items);
        const host = $("agenda-hoy-list");
        host.innerHTML = dia.length ? "" : '<p class="muted">No hay citas para hoy.</p>';
        dia.forEach((c) => host.appendChild(citaRowEl(c, stateAgenda.items)));
        renderAgendaModal();
      }

      function renderAgendaModal() {
        if (!vaultDek) return;
        const hoy = fechaLocalStr();
        document.querySelectorAll("#ag-view .pill").forEach((b) => b.classList.toggle("active", b.dataset.view === agView));
        $("ag-count-badge").textContent = stateAgenda.items.length + " / " + MAX_CITAS;
        const host = $("ag-list");
        host.innerHTML = "";
        let visibles = [];
        if (agView === "dia") {
          $("ag-label").textContent = fechaLarga(agDate) + (agDate === hoy ? " · hoy" : "");
          visibles = citasDelDia(stateAgenda.items, agDate);
          if (!visibles.length) host.innerHTML = '<p class="muted">Sin citas este día.</p>';
          visibles.forEach((c) => host.appendChild(citaRowEl(c, stateAgenda.items)));
        } else {
          const sem = semanaDe(agDate);
          $("ag-label").textContent = "Semana del " + fechaDM(sem[0]) + " al " + fechaDM(sem[6]) + " de " + sem[6].slice(0, 4);
          sem.forEach((f) => {
            const lista = citasDelDia(stateAgenda.items, f);
            if (!lista.length) return;
            visibles = visibles.concat(lista);
            const h = document.createElement("span");
            h.className = "mini-label";
            h.style.marginTop = "4px";
            h.textContent = fechaCorta(f) + (f === hoy ? " · hoy" : "") + " (" + lista.length + ")";
            host.appendChild(h);
            lista.forEach((c) => host.appendChild(citaRowEl(c, stateAgenda.items)));
          });
          if (!visibles.length) host.innerHTML = '<p class="muted">Sin citas esta semana.</p>';
        }
        $("ag-alert").innerHTML = avisoTraslapeHtml(visibles, stateAgenda.items);
      }

      function openAgenda() {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); setTab("inicio"); return; }
        agDate = fechaLocalStr();
        renderAgendaModal();
        $("modal-agenda").classList.add("open");
      }
      $("btn-ag-open").addEventListener("click", openAgenda);
      $("btn-ag-close").addEventListener("click", () => $("modal-agenda").classList.remove("open"));
      $("btn-ag-cerrar").addEventListener("click", () => $("modal-agenda").classList.remove("open"));
      $("btn-ag-new").addEventListener("click", () => openCitaForm(null));
      $("btn-ag-new2").addEventListener("click", () => openCitaForm(null));
      document.querySelectorAll("#ag-view .pill").forEach((b) => b.addEventListener("click", () => { agView = b.dataset.view; renderAgendaModal(); }));
      $("btn-ag-prev").addEventListener("click", () => { agDate = addDaysStr(agDate, agView === "dia" ? -1 : -7); renderAgendaModal(); });
      $("btn-ag-next").addEventListener("click", () => { agDate = addDaysStr(agDate, agView === "dia" ? 1 : 7); renderAgendaModal(); });
      $("btn-ag-today").addEventListener("click", () => { agDate = fechaLocalStr(); renderAgendaModal(); });

      /* Hoja de acciones */
      function openCitaAcc(id) {
        const c = stateAgenda.items.find((x) => x.id === id);
        if (!c) return;
        agSel = id;
        const nombre = nombreCita(c, statePacientes);
        $("ca-title").textContent = nombre;
        $("ca-estado").textContent = estadoLabel(c.estado);
        $("ca-estado").className = "badge " + estadoClase(c.estado);
        $("ca-info").innerHTML = `<div><strong>${esc(fechaLarga(c.fecha))}</strong></div>
          <div class="tabular">${esc(c.hora)} – ${esc(horaFinTxt(c))} (${c.duracion} min) · ${esc(tipoLabel(c.tipo))}</div>
          ${c.motivo ? `<div>${esc(c.motivo)}</div>` : ""}
          ${c.nota ? `<div class="muted">Nota privada: ${esc(c.nota)}</div>` : ""}
          ${c.pacienteId && statePacientes.some((p) => p.id === c.pacienteId) ? "" : '<div class="muted">Paciente fuera de la bóveda (nombre libre).</div>'}`;
        const host = $("ca-states");
        host.innerHTML = "";
        CITA_ESTADOS.filter((x) => x[0] !== c.estado).forEach(([v]) => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "btn btn-secondary btn-sm"; b.style.flex = "1 1 40%";
          b.textContent = CITA_ACCION[v];
          b.onclick = async () => {
            try {
              await setCitaEstado(id, v);
              $("modal-cita-acc").classList.remove("open");
              renderAll();
              showToast("Cita: " + estadoLabel(v).toLowerCase() + ".");
            } catch (e) { showToast(e.message || "No se pudo cambiar el estado."); }
          };
          host.appendChild(b);
        });
        $("modal-cita-acc").classList.add("open");
      }
      const citaSel = () => stateAgenda.items.find((x) => x.id === agSel) || null;
      $("btn-ca-close").addEventListener("click", () => $("modal-cita-acc").classList.remove("open"));
      $("btn-ca-cerrar").addEventListener("click", () => $("modal-cita-acc").classList.remove("open"));
      $("btn-ca-receta").addEventListener("click", () => {
        const c = citaSel();
        if (!c) return;
        const px = c.pacienteId ? statePacientes.find((p) => p.id === c.pacienteId) : null;
        if (!px) { showToast("Esta cita no está ligada a un paciente de la bóveda. Regístralo en Pacientes."); return; }
        activePxId = px.id;
        $("modal-cita-acc").classList.remove("open");
        $("modal-agenda").classList.remove("open");
        renderAll();
        setTab("receta");
      });
      $("btn-ca-edit").addEventListener("click", () => {
        const c = citaSel();
        if (!c) return;
        $("modal-cita-acc").classList.remove("open");
        openCitaForm(c);
      });
      $("btn-ca-pdf").addEventListener("click", () => {
        const c = citaSel();
        if (!c) return;
        if (c.estado !== "programada") { showToast("El comprobante es solo para citas programadas."); return; }
        const m = readMedico();
        if (!m.nombre) { showToast("Falta tu nombre en la pestaña Perfil."); return; }
        try {
          const doc = buildCitaPdfDoc(c, nombreCita(c, statePacientes), m, stateFirma, readMembrete(), stateImgs);
          doc.save("cita-" + c.fecha + "-" + c.hora.replace(":", "") + ".pdf");
          showToast("Comprobante de cita generado.");
        } catch (e) { showToast(e.message || "No se pudo generar el comprobante."); }
      });
      $("btn-ca-del").addEventListener("click", async () => {
        const c = citaSel();
        if (!c) return;
        const ok = await appConfirm("Eliminar cita", "¿Borrar la cita de " + nombreCita(c, statePacientes) + " del " + fechaLarga(c.fecha) + "? No se puede deshacer.");
        if (!ok) return;
        try {
          await deleteCita(c.id);
          $("modal-cita-acc").classList.remove("open");
          renderAll();
          showToast("Cita eliminada.");
        } catch (e) { showToast(e.message || "No se pudo eliminar la cita."); }
      });

      /* Formulario */
      function ctDefaultHora(f) {
        if (f !== fechaLocalStr()) return "09:00";
        const n = new Date();
        let m = Math.ceil((n.getHours() * 60 + n.getMinutes() + 1) / 30) * 30;
        if (m >= 1440) m = 1410;
        return minToHora(m);
      }
      function openCitaForm(c, pxId) {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); setTab("inicio"); return; }
        ctEditId = c ? c.id : null;
        const sel = $("ct-px");
        fillPxSelect(sel, c && c.pacienteId ? c.pacienteId : (pxId || activePxId));
        const libre = document.createElement("option");
        libre.value = "__libre__"; libre.textContent = "Otro paciente (nombre libre)";
        sel.appendChild(libre);
        const enBoveda = c ? !!(c.pacienteId && statePacientes.some((p) => p.id === c.pacienteId)) : statePacientes.length > 0;
        if (!enBoveda) sel.value = "__libre__";
        $("ct-free").value = c && !enBoveda ? c.pacienteNombre : "";
        const f = c ? c.fecha : (agOpen() ? agDate : fechaLocalStr());
        $("ct-fecha").value = f;
        $("ct-hora").value = c ? c.hora : ctDefaultHora(f);
        $("ct-dur").value = String(c ? c.duracion : 30);
        $("ct-tipo").value = c ? c.tipo : "primera";
        $("ct-motivo").value = c ? c.motivo : "";
        $("ct-nota").value = c ? c.nota : "";
        $("ct-estado").value = c ? c.estado : "programada";
        $("ct-estado-wrap").classList.toggle("hidden", !c);
        $("ct-title").textContent = c ? "Editar cita" : "Nueva cita";
        ctUpdateUi();
        $("modal-cita").classList.add("open");
      }
      function ctReadForm() {
        const v = $("ct-px").value;
        const px = v && v !== "__libre__" ? statePacientes.find((p) => p.id === v) : null;
        const prev = ctEditId ? stateAgenda.items.find((x) => x.id === ctEditId) : null;
        return {
          id: ctEditId || undefined,
          creada: prev ? prev.creada : undefined,
          pacienteId: px ? px.id : null,
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : $("ct-free").value,
          fecha: $("ct-fecha").value, hora: $("ct-hora").value, duracion: $("ct-dur").value,
          tipo: $("ct-tipo").value, motivo: $("ct-motivo").value, nota: $("ct-nota").value,
          estado: ctEditId ? $("ct-estado").value : "programada"
        };
      }
      function ctUpdateUi() {
        const libre = !$("ct-px").value || $("ct-px").value === "__libre__";
        $("ct-free-wrap").classList.toggle("hidden", !libre);
        const c = normalizeCita(ctReadForm());
        const ov = isFechaOk(c.fecha) && isHoraOk(c.hora) ? citasTraslape(stateAgenda.items, c) : [];
        $("ct-overlap").innerHTML = ov.length
          ? `<div class="alert warn">Aviso: se empalma con ${ov.map((o) => esc(o.hora + " " + nombreCita(o, statePacientes))).join("; ")}. Puedes guardarla de todos modos.</div>`
          : "";
      }
      ["ct-px", "ct-fecha", "ct-hora", "ct-dur", "ct-estado"].forEach((id) => { $(id).addEventListener("change", ctUpdateUi); $(id).addEventListener("input", ctUpdateUi); });
      $("btn-ct-close").addEventListener("click", () => $("modal-cita").classList.remove("open"));
      $("btn-ct-cancel").addEventListener("click", () => $("modal-cita").classList.remove("open"));
      $("btn-ct-save").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
        try {
          const c = normalizeCita(ctReadForm());
          const falta = validateCita(c);
          if (falta.length) { showToast("Falta: " + falta.join(", ")); return; }
          const empalma = citasTraslape(stateAgenda.items, c).length > 0;
          await saveCita(c);
          $("modal-cita").classList.remove("open");
          agDate = c.fecha;
          renderAll();
          showToast(empalma ? "Cita guardada. Aviso: se empalma con otra cita." : "Cita guardada (cifrada).");
        } catch (e) { showToast(e.message || "No se pudo guardar la cita."); }
      });

      /* --------------------------------------------------- Guarda del autodiagnóstico (v1.3.1) */
""")

# ---------------------------------------------------------------- guarda y bóveda temporal conocen la agenda
rep("ref: stateRefs,\n          estDraft: estDraft,", "ref: stateRefs, ag: stateAgenda,\n          estDraft: estDraft,")
rep("stateEstudios = s.est; stateRefs = s.ref;\n", "stateEstudios = s.est; stateRefs = s.ref; stateAgenda = s.ag;\n")
rep("est: stateEstudios, ref: stateRefs, sig: stateFirma, imgs: stateImgs, act: activePxId };",
    "est: stateEstudios, ref: stateRefs, ag: stateAgenda, sig: stateFirma, imgs: stateImgs, act: activePxId };")
rep("stateEstudios = sv.est; stateRefs = sv.ref; stateFirma = sv.sig;", "stateEstudios = sv.est; stateRefs = sv.ref; stateAgenda = sv.ag; stateFirma = sv.sig;")

# ---------------------------------------------------------------- pruebas 50-57
rep("        const passCount = res.filter((x) => x.pass).length;",
r"""        /* v1.4 · Agenda */
        const mkCita = (extra) => normalizeCita(Object.assign({ id: "c_x", pacienteNombre: "PacienteSecreto", fecha: "2026-12-07", hora: "10:00", duracion: 30, motivo: "Control", tipo: "control", nota: "NOTA_PRIVADA_X", creada: "2026-12-01T00:00:00.000Z" }, extra || {}));

        await ta("50. Agenda cifrada: nombre libre, motivo y nota privada no aparecen en claro y sobreviven a cerrar/abrir", () => scratch("frase-agenda-10", async () => {
          await saveCita({ pacienteNombre: "PacienteAgendaSecreto", fecha: "2026-12-07", hora: "10:00", duracion: 30, motivo: "MOTIVO_CENTINELA_CITA", tipo: "control", nota: "NOTA_CENTINELA_CITA" });
          const raw = Object.keys(localStorage).filter((k) => k.startsWith(R_PREFIX)).map((k) => localStorage.getItem(k) || "").join("|");
          const claro = ["PacienteAgendaSecreto", "MOTIVO_CENTINELA_CITA", "NOTA_CENTINELA_CITA", "2026-12-07"].every((s) => !raw.includes(s));
          lockVault("test-agenda");
          const vacia = stateAgenda.items.length === 0;
          await unlockVault("frase-agenda-10", false);
          return claro && !!localStorage.getItem(RK("agenda")) && vacia && stateAgenda.items.length === 1 && stateAgenda.items[0].motivo === "MOTIVO_CENTINELA_CITA" && stateAgenda.items[0].nota === "NOTA_CENTINELA_CITA";
        }));

        t("51. Citas del día ordenadas por hora y filtradas por fecha", () => {
          const it = [mkCita({ id: "a", hora: "11:30" }), mkCita({ id: "b", hora: "09:00" }), mkCita({ id: "c", fecha: "2026-12-08", hora: "08:00" }), mkCita({ id: "d", hora: "09:00", creada: "2026-12-02T00:00:00.000Z" })];
          return citasDelDia(it, "2026-12-07").map((x) => x.id).join() === "b,d,a" && citasDelDia(it, "2026-12-08").map((x) => x.id).join() === "c" && citasDelDia(it, "2026-12-09").length === 0 && it[0].id === "a";
        });

        t("52. Traslape: avisa si se encima, no si solo se tocan, ni con canceladas ni de otro día", () => {
          const A = mkCita({ id: "A", hora: "10:00", duracion: 30 }), B = mkCita({ id: "B", hora: "10:15", duracion: 30 }), C = mkCita({ id: "C", hora: "10:45", duracion: 15 });
          const D = mkCita({ id: "D", hora: "10:00", estado: "cancelada" }), E = mkCita({ id: "E", hora: "10:00", fecha: "2026-12-08" }), F = mkCita({ id: "F", hora: "10:30", duracion: 15 });
          const todas = [A, B, C, D, E, F];
          return citasTraslape(todas, A).map((x) => x.id).join() === "B" && citasTraslape(todas, F).map((x) => x.id).join() === "B" && citasTraslape(todas, C).length === 0 && citasTraslape(todas, B).map((x) => x.id).join() === "A,F" &&
            citasTraslape(todas, D).length === 0 && citasTraslape(todas, E).length === 0 && citasTraslape([A, mkCita({ id: "G", hora: "10:30" })], A).length === 0;
        });

        await ta("53. Cambio de estado (atendida, no acudió, cancelada, programada) se guarda cifrado y rechaza estados inválidos", () => scratch("frase-estado-10", async () => {
          const c = await saveCita({ pacienteNombre: "Paciente Estado", fecha: "2026-12-07", hora: "12:00" });
          const seq = [];
          for (const e of ["atendida", "no_acudio", "cancelada", "programada"]) { await setCitaEstado(c.id, e); seq.push(stateAgenda.items[0].estado); }
          let rechazo = false;
          try { await setCitaEstado(c.id, "inventado"); } catch (_) { rechazo = true; }
          await setCitaEstado(c.id, "atendida");
          lockVault("test-estado");
          await unlockVault("frase-estado-10", false);
          return seq.join() === "atendida,no_acudio,cancelada,programada" && rechazo && stateAgenda.items.length === 1 && stateAgenda.items[0].estado === "atendida" &&
            normalizeCita({ estado: "x" }).estado === "programada" && CITA_ESTADOS.length === 4;
        }));

        await ta("54. Respaldo a-v2 incluye ra_v1_receta_agenda y la restaura", () => scratch("frase-bk-agenda-10", async () => {
          await saveCita({ pacienteNombre: "Paciente Respaldo", fecha: "2026-12-07", hora: "08:30", motivo: "MOTIVO_BK" });
          const env = await exportRecetaBackup("clave-bk-agenda-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-agenda-8");
          const ks = Object.keys(opened.data);
          const tiene = ks.includes(RK("agenda")) && ks.every((k) => k.startsWith(R_PREFIX)) && !JSON.stringify(opened.data[RK("agenda")]).includes("MOTIVO_BK");
          localStorage.removeItem(RK("agenda"));
          await importRecetaBackup(env, "clave-bk-agenda-8");
          await unlockVault("frase-bk-agenda-10", false);
          return tiene && stateAgenda.items.length === 1 && stateAgenda.items[0].motivo === "MOTIVO_BK" && !RAC.keys.isSecret(RK("agenda")) && vaultKeyList().includes(RK("agenda"));
        }));

        t("55. Comprobante de cita en PDF: frase exacta, membrete y sin nota privada ni alergias", () => {
          const c = mkCita({ motivo: "Control de diabetes", nota: "NOTA_PRIVADA_X" });
          const nombre = "PacienteSecreto ApellidoDocs";
          const doc = buildCitaPdfDoc(c, nombre, mkMed, null, "carbon", imgsDoc);
          const o = doc.output();
          return comprobanteCitaTexto(c, nombre) === "Cita programada para PacienteSecreto ApellidoDocs el lunes 7 de diciembre de 2026 a las 10:00, Control de diabetes." &&
            comprobanteCitaTexto(mkCita({ motivo: "" }), "A B") === "Cita programada para A B el lunes 7 de diciembre de 2026 a las 10:00." &&
            /^%PDF/.test(o) && doc.getNumberOfPages() === 1 && o.includes("COMPROBANTE DE CITA") && o.includes("Cita programada para") && o.includes("PacienteSecreto") && o.includes("Control de diabetes") &&
            o.includes("Dr. Docs") && !o.includes("NOTA_PRIVADA_X") && !o.includes("Alergias");
        });

        await ta("56. Límite de 1000 citas y QuotaExceededError: no cambia ni la memoria ni la clave", () => scratch("frase-limite-ag-10", async () => {
          const mil = { items: Array.from({ length: MAX_CITAS }, (_, i) => mkCita({ id: "c" + i })) };
          let lleno = false;
          try { nextAgendaState(mil, mkCita({ id: "nueva" })); } catch (_) { lleno = true; }
          const edita = nextAgendaState(mil, mkCita({ id: "c5", motivo: "editada" }));
          await saveCita({ pacienteNombre: "Paciente Cuota", fecha: "2026-12-07", hora: "09:00" });
          const antes = stateAgenda, raw = localStorage.getItem(RK("agenda"));
          const orig = Storage.prototype.setItem;
          let cuota = false;
          try {
            Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
            try { await saveCita({ pacienteNombre: "Otra", fecha: "2026-12-07", hora: "09:30" }); } catch (_) { cuota = true; }
          } finally { Storage.prototype.setItem = orig; }
          return MAX_CITAS === 1000 && lleno && edita.items.length === 1000 && edita.items[5].motivo === "editada" && cuota && stateAgenda === antes && localStorage.getItem(RK("agenda")) === raw && stateAgenda.items.length === 1;
        }));

        t("57. Fechas y validación: semana lunes a domingo, fechas inexistentes, normalización de la cita", () => {
          const sem = semanaDe("2026-12-06"), sem2 = semanaDe("2026-12-07");
          const vacia = validateCita(normalizeCita({}));
          const n = normalizeCita({ pacienteNombre: "  X  ", fecha: "2026-12-07", hora: "10:00", duracion: 99, tipo: "otro", motivo: "m".repeat(300) });
          return addDaysStr("2026-12-31", 1) === "2027-01-01" && sem[0] === "2026-11-30" && sem[6] === "2026-12-06" && sem2[0] === "2026-12-07" && sem2[6] === "2026-12-13" &&
            !isFechaOk("2026-02-30") && isFechaOk("2028-02-29") && !isHoraOk("24:00") && isHoraOk("23:59") && fechaLarga("2026-12-07") === "lunes 7 de diciembre de 2026" &&
            minToHora(horaMin("23:45") + 60) === "00:45" && vacia.length === 3 && n.duracion === 30 && n.tipo === "primera" && n.motivo.length === 120 && n.pacienteNombre === "X" &&
            validateCita(n).length === 0 && nombreCita({ pacienteId: "p1", pacienteNombre: "Copia" }, [{ id: "p1", nombres: "Ana", apellidos: "Ruiz" }]) === "Ana Ruiz" && nombreCita({ pacienteId: "borrado", pacienteNombre: "Copia" }, []) === "Copia";
        });

        const passCount = res.filter((x) => x.pass).length;""")

# ---------------------------------------------------------------- service worker
s = Doc("apps/receta/sw.js")
s.rep("Recetario v1.3.1 (", "Recetario v1.4 (")
s.rep('"receta-assist-v1.3.1"', '"receta-assist-v1.4"')

# ---------------------------------------------------------------- Hub
h = Doc("index.html")
h.rep('appName: "Recetario",\n          version: "v1.3.1",', 'appName: "Recetario",\n          version: "v1.4",')
h.rep('"Estudios · Referencia", "Logo · Sello · PDF", "49 pruebas"', '"Estudios · Referencia", "Agenda de citas", "Logo · Sello · PDF", "57 pruebas"')
h.rep("hoja de referencia (NOM-004) y PDF en el dispositivo", "hoja de referencia (NOM-004), agenda de citas cifrada y PDF en el dispositivo")

# ---------------------------------------------------------------- e2e
e = Doc("pruebas/e2e_ra.cjs")
e.rep("receta-assist-v1.3.1", "receta-assist-v1.4", 3)
e.rep("Recetario v1.3.1", "Recetario v1.4", 3)

# ---------------------------------------------------------------- documentos
c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.3.1 | 49 |", "| receta | Recetario | v1.4 | 57 |")
c.rep("firma/logo/sello/marca, estudios y referencia, RACore 1.1", "firma/logo/sello/marca, estudios, referencia y agenda de citas, RACore 1.1")

r = Doc("README.md")
r.rep("Recetario v1.3.1   (49 pruebas, bóveda cifrada, estudios y referencia,", "Recetario v1.4     (57 pruebas, bóveda cifrada, agenda de citas, estudios y referencia,")

p = Doc("docs/PLAN-RECETARIO.md")
p.rep("- **v1.4:** agenda.\n- **Después:** recetar desde las especialidades.",
      "- **v1.4:** ~~hecha~~ (4 dic 2026: agenda de citas cifrada en `ra_v1_receta_agenda` (misma DEK y AAD por sección, máximo 1000), tarjeta «Agenda de hoy» en Inicio, hoja de Agenda por día y semana, hoja de acciones (atendida, no acudió, cancelar, abrir receta, editar, comprobante), aviso amarillo de empalme que no bloquea, botón «Citas» por paciente y comprobante de cita en PDF sin la nota privada; `receta-assist-v1.4`, 57 pruebas).\n"
      "- **Siguiente:** recetar desde las especialidades.")

d = Doc("docs/Resident-Assist-plan.md")
d.rep("v1.3.1 (49 pruebas, el autodiagnóstico ya no toca los datos reales, solicitud", "v1.4 (57 pruebas, agenda de citas cifrada con aviso de empalme y comprobante PDF, el autodiagnóstico ya no toca los datos reales, solicitud")
d.rep("Pendiente v1.4 (agenda) y afinar los puntos",
      "~~**v1.4**~~ hecha (4 dic 2026: agenda de citas cifrada en `ra_v1_receta_agenda`, «Agenda de hoy» en Inicio, vista por día y semana, aviso de empalme y comprobante de cita en PDF; 57 pruebas). Siguiente: recetar desde las especialidades. Pendiente afinar los puntos")
d.rep("Recetario 49/49 (v1.3.1)", "Recetario 57/57 (v1.4)")

for x in docs:
    x.save()
print("ok")
