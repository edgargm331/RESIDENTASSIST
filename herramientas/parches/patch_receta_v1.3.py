#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.3: solicitud de estudios (E-000001) y hoja de referencia (REF-000001, NOM-004 7.3).
Claves nuevas cifradas: ra_v1_receta_estudios y ra_v1_receta_referencias (misma DEK y AAD que recetas).
Pruebas: 41 -> 48. Uso: patch_receta_v1.3.py <repo residentassist>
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

# ------------------------------------------------------------------ versión y textos
rep("/* Recetario v1.2 · Tema Base44", "/* Recetario v1.3 · Tema Base44")
rep('<h1>Recetario <span class="spec-pill">v1.2</span></h1>', '<h1>Recetario <span class="spec-pill">v1.3</span></h1>')
rep("<h3>Autodiagnóstico determinístico (41 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (48 pruebas)</h3>")
rep("Ejecutar pruebas (41)</button>", "Ejecutar pruebas (48)</button>")
rep('const VERSION = "1.2.0";', 'const VERSION = "1.3.0";')
rep("/* --------------------------------------------------- 34 Pruebas determinísticas */",
    "/* --------------------------------------------------- 48 Pruebas determinísticas */")

# ------------------------------------------------------------------ constantes y estado
rep("      const BG_MS = 60 * 1000;\n", r'''      const BG_MS = 60 * 1000;

      /* v1.3 · Catálogo de estudios: solo nombres, sin indicaciones ni criterios clínicos. */
      const ESTUDIOS_CATALOGO = [
        {
          grupo: "Laboratorio",
          items: [
            { id: "bh", nombre: "Biometría hemática" },
            { id: "qs3", nombre: "Química sanguínea de 3 elementos" },
            { id: "qs6", nombre: "Química sanguínea de 6 elementos" },
            { id: "es", nombre: "Electrolitos séricos" },
            { id: "pfh", nombre: "Pruebas de función hepática" },
            { id: "lip", nombre: "Perfil de lípidos" },
            { id: "hba1c", nombre: "Hemoglobina glucosilada (HbA1c)" },
            { id: "ego", nombre: "Examen general de orina" },
            { id: "uroc", nombre: "Urocultivo" },
            { id: "tsh", nombre: "TSH" },
            { id: "t4l", nombre: "T4 libre" },
            { id: "pcr", nombre: "Proteína C reactiva (PCR)" },
            { id: "vsg", nombre: "Velocidad de sedimentación globular (VSG)" },
            { id: "tp", nombre: "Tiempo de protrombina / INR (TP/INR)" },
            { id: "ttpa", nombre: "Tiempo de tromboplastina parcial activada (TTPa)" },
            { id: "hcg", nombre: "Prueba de embarazo en sangre (hCG-β)" },
            { id: "gruporh", nombre: "Grupo sanguíneo y Rh" },
            { id: "vih", nombre: "VIH (prueba rápida)" },
            { id: "vdrl", nombre: "VDRL" },
            { id: "pa", nombre: "Antígeno prostático" }
          ]
        },
        {
          grupo: "Gabinete",
          items: [
            { id: "rxtorax", nombre: "Radiografía de tórax PA" },
            { id: "rxabd", nombre: "Radiografía de abdomen" },
            { id: "usgabd", nombre: "USG abdominal" },
            { id: "usgpel", nombre: "USG pélvico" },
            { id: "usgobs", nombre: "USG obstétrico" },
            { id: "ecg", nombre: "Electrocardiograma de 12 derivaciones" },
            { id: "taccraneo", nombre: "TAC de cráneo simple" },
            { id: "mastografia", nombre: "Mastografía" }
          ]
        }
      ];
      const ESTUDIOS_FLAT = ESTUDIOS_CATALOGO.reduce((acc, g) => acc.concat(g.items.map((i) => Object.assign({ grupo: g.grupo }, i))), []);
      const PDF_BOTTOM = 640;
''')

rep("      let stateRecetas = { nextFolio: 1, items: [] };\n",
    '''      let stateRecetas = { nextFolio: 1, items: [] };
      let stateEstudios = { nextFolio: 1, items: [] }; // v1.3 · ra_v1_receta_estudios (cifrada)
      let stateRefs = { nextFolio: 1, items: [] }; // v1.3 · ra_v1_receta_referencias (cifrada)
      let estDraft = [];
      let histKind = "recetas";
''')

# ------------------------------------------------------------------ bóveda: crear / abrir / bloquear
rep('const snap = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")].map((k) => [k, localStorage.getItem(k)]);\n        try {',
    'const snap = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);\n        try {')
# resto de apariciones (pruebas 25, 28, 36, 39)
rep('[RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")]', 'vaultKeyList()', 5)

rep("      function aadFor(section, vId) {",
    '''      function vaultKeyList() {
        return [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs"), RK("estudios"), RK("referencias")];
      }

      function aadFor(section, vId) {''')

rep("let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs;", "let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef;")
rep('''          encImgs = await encryptSection("imgs", { logo: null, sello: null, marca: null }, dek, vId);
''', '''          encImgs = await encryptSection("imgs", { logo: null, sello: null, marca: null }, dek, vId);
          encEst = await encryptSection("estudios", { nextFolio: 1, items: [] }, dek, vId);
          encRef = await encryptSection("referencias", { nextFolio: 1, items: [] }, dek, vId);
''')
rep('''          safeSet(RK("imgs"), encImgs);
''', '''          safeSet(RK("imgs"), encImgs);
          safeSet(RK("estudios"), encEst);
          safeSet(RK("referencias"), encRef);
''')
rep('''        activePxId = null;
        touchActivity();
        renderAll();
        return formatRecCode(recRaw);''', '''        stateEstudios = { nextFolio: 1, items: [] };
        stateRefs = { nextFolio: 1, items: [] };
        activePxId = null;
        touchActivity();
        renderAll();
        return formatRecCode(recRaw);''')

rep('''        const imgs = await decryptSection("imgs", localStorage.getItem(RK("imgs")), dek, meta.vaultId, { logo: null, sello: null, marca: null });
''', '''        const imgs = await decryptSection("imgs", localStorage.getItem(RK("imgs")), dek, meta.vaultId, { logo: null, sello: null, marca: null });
        const est = await decryptSection("estudios", localStorage.getItem(RK("estudios")), dek, meta.vaultId, { nextFolio: 1, items: [] });
        const refs = await decryptSection("referencias", localStorage.getItem(RK("referencias")), dek, meta.vaultId, { nextFolio: 1, items: [] });
''')
rep('''        stateFirma = typeof sig === "string" ? sig : null;
''', '''        stateEstudios = normalizeDocState(est);
        stateRefs = normalizeDocState(refs);
        stateFirma = typeof sig === "string" ? sig : null;
''')

rep('''        stateRecetas = { nextFolio: 1, items: [] };
        stateFirma = null;
        stateImgs = { logo: null, sello: null, marca: null };
        activePxId = null;
        rxDraftItems = [];
''', '''        stateRecetas = { nextFolio: 1, items: [] };
        stateEstudios = { nextFolio: 1, items: [] };
        stateRefs = { nextFolio: 1, items: [] };
        estDraft = [];
        ["modal-estudios", "modal-referencia"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });
        stateFirma = null;
        stateImgs = { logo: null, sello: null, marca: null };
        activePxId = null;
        rxDraftItems = [];
''')

# pruebas existentes: no perder en memoria los estados nuevos al restaurar
rep("svRx = stateRecetas, svSig", "svRx = stateRecetas, svEst = stateEstudios, svRef = stateRefs, svSig", 4)
rep("stateRecetas = svRx; stateFirma = svSig", "stateRecetas = svRx; stateEstudios = svEst; stateRefs = svRef; stateFirma = svSig", 4)

# ------------------------------------------------------------------ lógica pura, PDF
rep("      /* --------------------------------------------------- UI Renders y Handlers */\n", r'''      /* --------------------------------------------------- v1.3 · Solicitud de estudios y hoja de referencia */
      function formatFolioE(n) { return "E-" + String(Math.max(1, Number(n) || 1)).padStart(6, "0"); }
      function formatFolioRef(n) { return "REF-" + String(Math.max(1, Number(n) || 1)).padStart(6, "0"); }
      function folioNum(folio) { return parseInt(String(folio || "").replace(/\D/g, ""), 10) || 0; }
      function normalizeDocState(x) {
        return x && typeof x === "object"
          ? { nextFolio: Number(x.nextFolio) || 1, items: Array.isArray(x.items) ? x.items : [] }
          : { nextFolio: 1, items: [] };
      }
      // Nuevo estado tras emitir (máx. 300 por tipo, el más reciente primero). Pura: no toca el almacenamiento.
      function nextDocState(state, rec) {
        const next = Math.max(Number(state.nextFolio) || 1, folioNum(rec.folio) + 1);
        return { nextFolio: next, items: [rec].concat(state.items).slice(0, MAX_RECETAS) };
      }

      function docPacienteCopy(px) {
        return {
          id: px.id,
          nombres: px.nombres,
          apellidos: px.apellidos,
          nombreCompleto: (px.nombres + " " + px.apellidos).trim(),
          edad: px.edad || "",
          sexo: px.sexo || "",
          peso: px.peso || "",
          alergias: [
            (px.alergiasClases || []).map((c) => (ALLERGY_CLASSES.find((x) => x[0] === c) || [c, c])[1]).join(", "),
            px.alergiasTexto || ""
          ].filter(Boolean).join("; ") || "Negadas"
        };
      }

      function defaultEstablecimientoEnvia(med) {
        return [med && med.unidad, med && med.domicilio].map((s) => String(s || "").trim()).filter(Boolean).join(", ");
      }

      function medsTextFromReceta(rec) {
        // Solo texto genérico + dosis ya emitida; nada de notaMedico ni datos del paciente.
        return (rec && Array.isArray(rec.items) ? rec.items : []).map((it) =>
          `- ${it.gen} ${it.dosis}, vía ${it.via}, cada ${it.freqH} h por ${it.dias} día(s)`
        ).join("\n");
      }
      function lastRecetaDe(pxId) {
        return stateRecetas.items.find((r) => r.paciente && r.paciente.id === pxId && r.estado !== "anulada") || null;
      }

      function buildEstudioRecord({ folioNum: fn, px, medico, diagnostico, cie10, datosClinicos, urgencia, ayuno, estudios }) {
        const nowIso = new Date().toISOString();
        return {
          formato: "ra-estudios",
          version: "1.0.0",
          folio: formatFolioE(fn),
          fecha: nowIso.slice(0, 10),
          creada: nowIso,
          estado: "emitida",
          medico: Object.assign({}, medico),
          paciente: docPacienteCopy(px),
          diagnostico: String(diagnostico || "").trim(),
          cie10: String(cie10 || "").trim(),
          datosClinicos: String(datosClinicos || "").trim(),
          urgencia: urgencia === "urgente" ? "urgente" : "ordinaria",
          ayuno: ayuno === "si" || ayuno === true ? "si" : "no",
          estudios: (estudios || []).map((e) => ({
            id: e.id || null,
            nombre: String(e.nombre || "").trim(),
            grupo: e.grupo || "",
            nota: String(e.nota || "").trim().slice(0, 120)
          }))
        };
      }

      function validateEstudio(input, medico) {
        const missing = [];
        if (!medico.nombre) missing.push("Nombre del médico (Perfil)");
        if (!medico.cedula) missing.push("Cédula profesional (Perfil)");
        if (!input.pacienteNombre) missing.push("Paciente");
        if (!input.diagnostico) missing.push("Diagnóstico o impresión diagnóstica");
        if (!input.estudios || !input.estudios.length) missing.push("Al menos un estudio");
        return missing;
      }

      function buildReferenciaRecord({ folioNum: fn, px, medico, envia, recibe, servicio, motivo, resumen, diagnostico, cie10, terapeutica, signos, estadoPaciente, urgencia }) {
        const nowIso = new Date().toISOString();
        const sg = signos || {};
        return {
          formato: "ra-referencia",
          version: "1.0.0",
          folio: formatFolioRef(fn),
          fecha: nowIso.slice(0, 10),
          creada: nowIso,
          estado: "emitida",
          medico: Object.assign({}, medico),
          paciente: docPacienteCopy(px),
          establecimientoEnvia: String(envia || "").trim(), // NOM-004 7.3
          establecimientoReceptor: String(recibe || "").trim(), // NOM-004 7.3
          servicio: String(servicio || "").trim(),
          motivo: String(motivo || "").trim(), // NOM-004 7.3 (motivo de envío)
          resumen: String(resumen || "").trim(), // NOM-004 7.3 (resumen clínico)
          diagnostico: String(diagnostico || "").trim(), // NOM-004 7.3 (impresión diagnóstica)
          cie10: String(cie10 || "").trim(),
          terapeutica: String(terapeutica || "").trim(), // NOM-004 7.3 (terapéutica empleada)
          signos: { ta: String(sg.ta || "").trim(), fc: String(sg.fc || "").trim(), fr: String(sg.fr || "").trim(), temp: String(sg.temp || "").trim(), sat: String(sg.sat || "").trim() },
          estadoPaciente: String(estadoPaciente || "").trim(),
          urgencia: urgencia === "urgente" ? "urgente" : "ordinaria"
        };
      }

      // NOM-004 7.3: establecimiento que envía y receptor, resumen clínico (motivo de envío, impresión diagnóstica, terapéutica empleada).
      function validateReferenciaNom004(input, medico) {
        const missing = [];
        const m = medico || {};
        const i = input || {};
        if (!m.nombre) missing.push("Nombre del médico (Perfil)");
        if (!m.cedula) missing.push("Cédula profesional (Perfil)");
        if (!i.pacienteNombre) missing.push("Paciente");
        if (!i.envia) missing.push("Establecimiento que envía (NOM-004 7.3)");
        if (!i.recibe) missing.push("Establecimiento receptor (NOM-004 7.3)");
        if (!i.motivo) missing.push("Motivo de envío (NOM-004 7.3)");
        if (!i.resumen) missing.push("Resumen clínico (NOM-004 7.3)");
        if (!i.diagnostico) missing.push("Impresión diagnóstica (NOM-004 7.3)");
        if (!i.terapeutica) missing.push("Terapéutica empleada: escribe «Ninguna» si no hubo (NOM-004 7.3)");
        return missing;
      }

      async function saveAndEmitDoc(section, rec) {
        const cur = section === "estudios" ? stateEstudios : stateRefs;
        const next = nextDocState(cur, rec);
        await persistSection(section, next); // si hay QuotaExceededError lanza y no se cambia nada
        if (section === "estudios") stateEstudios = next; else stateRefs = next;
      }

      /* PDF v1.3: mismo membrete, logo, marca de agua, sello y firma estampada que la receta (jsPDF local). */
      function pdfLines(doc, text, width) {
        const out = [];
        String(text == null ? "" : text).split(/\r?\n/).forEach((par) => {
          const t = pdfSafe(par);
          if (!t) { out.push(""); return; }
          doc.splitTextToSize(t, width).forEach((l) => out.push(l));
        });
        return out;
      }

      function pdfPageHead(ctx) {
        const { doc, accent, vis, W, H, L, R, rec } = ctx;
        const med = rec.medico;
        if (vis.marca) {
          try {
            const mb = fitBox(dataUrlAspect(vis.marca), 280, 280);
            doc.addImage(vis.marca, pdfImgFmt(vis.marca), (W - mb.w) / 2, (H - mb.h) / 2 + 20, mb.w, mb.h);
          } catch (_) {}
        }
        let textX = L;
        if (vis.logo) {
          try {
            const lb = fitBox(dataUrlAspect(vis.logo), 52, 52);
            doc.addImage(vis.logo, pdfImgFmt(vis.logo), L, 36 + (52 - lb.h) / 2, lb.w, lb.h);
            textX = L + Math.ceil(lb.w) + 12;
          } catch (_) {}
        }
        doc.setTextColor(...accent);
        doc.setFont("helvetica", "bold"); doc.setFontSize(15);
        doc.text(pdfSafe(doc.splitTextToSize(med.nombre || "", R - textX)[0] || ""), textX, 50);
        doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(60, 60, 60);
        const l2 = [med.tituloProf, med.especialidad, med.cedula ? "Céd. Prof. " + med.cedula : "", med.cedulaEsp ? "Céd. Esp. " + med.cedulaEsp : "", med.titulo].filter(Boolean).join(" · ");
        if (l2) doc.text(pdfSafe(doc.splitTextToSize(l2, R - textX)[0]), textX, 66);
        const l3 = [med.unidad, med.domicilio, med.tel ? "Tel. " + med.tel : ""].filter(Boolean).join(" · ");
        if (l3) doc.text(pdfSafe(doc.splitTextToSize(l3, R - textX)[0]), textX, 80);
        if (med.sepRevisadaEl) {
          doc.setFontSize(8); doc.setTextColor(100, 100, 100);
          doc.text(pdfSafe("Cédula consultada en SEP el " + med.sepRevisadaEl), textX, 92);
        }
        doc.setDrawColor(...accent); doc.setLineWidth(1.8); doc.line(L, 100, R, 100);
        doc.setFont("helvetica", "bold"); doc.setFontSize(10.5); doc.setTextColor(...accent);
        doc.text(pdfSafe(ctx.title), L, 118);
        doc.text(pdfSafe("Folio: " + rec.folio + "   Fecha: " + rec.fecha), R, 118, { align: "right" });
        ctx.y = 140;
      }

      function pdfDocBegin(rec, title, membreteId, imgs) {
        const jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) throw new Error("jsPDF no disponible offline.");
        const doc = new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });
        doc.setProperties({ title: title + " " + rec.folio, creator: "Resident Assist Recetario v" + VERSION });
        const ctx = {
          doc, rec, title, W: 612, H: 792, L: 44, R: 568, y: 0,
          accent: (MEMBRETES[membreteId] || MEMBRETES.marino).rgb,
          vis: imgs && typeof imgs === "object" ? imgs : {}
        };
        pdfPageHead(ctx);
        return ctx;
      }

      function pdfEnsure(ctx, need) {
        if (ctx.y + need > PDF_BOTTOM) {
          ctx.doc.addPage("letter", "portrait");
          pdfPageHead(ctx);
        }
      }

      function pdfPatientBlock(ctx) {
        const { doc, L, R } = ctx;
        const p = ctx.rec.paciente;
        doc.setTextColor(25, 25, 25); doc.setFont("helvetica", "normal"); doc.setFontSize(10);
        doc.text(pdfSafe("Paciente: " + p.nombreCompleto), L, ctx.y);
        const bio = [p.edad ? p.edad + " años" : "", p.sexo, p.peso ? p.peso + " kg" : ""].filter(Boolean).join(" · ");
        if (bio) doc.text(pdfSafe(bio), R, ctx.y, { align: "right" });
        ctx.y += 16;
        const al = pdfLines(doc, "Alergias: " + p.alergias, R - L);
        doc.text(al, L, ctx.y);
        ctx.y += al.length * 12 + 2;
        doc.setDrawColor(190, 190, 190); doc.setLineWidth(0.7); doc.line(L, ctx.y, R, ctx.y);
        ctx.y += 18;
      }

      function pdfField(ctx, label, text) {
        const { doc, L, R } = ctx;
        const lines = pdfLines(doc, String(text || "").trim() || "-", R - L - 8);
        pdfEnsure(ctx, 14 + Math.min(lines.length, 3) * 12);
        doc.setFont("helvetica", "bold"); doc.setFontSize(9.5); doc.setTextColor(...ctx.accent);
        doc.text(pdfSafe(label), L, ctx.y);
        ctx.y += 13;
        doc.setFont("helvetica", "normal"); doc.setFontSize(10); doc.setTextColor(25, 25, 25);
        lines.forEach((l) => { pdfEnsure(ctx, 12); doc.text(l, L + 8, ctx.y); ctx.y += 12; });
        ctx.y += 6;
      }

      function pdfDocFinish(ctx, sigDataUrl, footerText) {
        const { doc, W, L, R, accent, vis } = ctx;
        if (ctx.y > PDF_BOTTOM) { doc.addPage("letter", "portrait"); pdfPageHead(ctx); }
        const sigY = 700;
        // Estudios y referencia no son receta de controlados: la firma estampada sí se permite.
        if (sigDataUrl) {
          try { doc.addImage(sigDataUrl, "PNG", W / 2 - 70, sigY - 54, 140, 48); } catch (_) {}
        }
        if (vis.sello) {
          try {
            const sb = fitBox(dataUrlAspect(vis.sello), 84, 58);
            doc.addImage(vis.sello, pdfImgFmt(vis.sello), R - sb.w, sigY - sb.h + 4, sb.w, sb.h);
          } catch (_) {}
        }
        doc.setDrawColor(...accent); doc.setLineWidth(0.9);
        doc.line(W / 2 - 95, sigY, W / 2 + 95, sigY);
        doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...accent);
        doc.text(pdfSafe(sigDataUrl ? "Firma del Médico" : "Firma autógrafa del Médico"), W / 2, sigY + 14, { align: "center" });
        const n = doc.getNumberOfPages();
        for (let i = 1; i <= n; i++) {
          doc.setPage(i);
          doc.setFont("helvetica", "normal"); doc.setFontSize(8); doc.setTextColor(110, 110, 110);
          doc.text(pdfSafe(`Página ${i} de ${n} · ${footerText}`), R, 756, { align: "right" });
        }
        return doc;
      }

      function buildEstudiosPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const ctx = pdfDocBegin(rec, "SOLICITUD DE ESTUDIOS", membreteId, imgs);
        const { doc, L, R } = ctx;
        pdfPatientBlock(ctx);
        pdfField(ctx, "Diagnóstico / impresión diagnóstica", rec.diagnostico + (rec.cie10 ? " (" + rec.cie10 + ")" : ""));
        if (rec.datosClinicos) pdfField(ctx, "Datos clínicos relevantes", rec.datosClinicos);
        pdfEnsure(ctx, 20);
        doc.setFont("helvetica", "bold"); doc.setFontSize(10);
        if (rec.urgencia === "urgente") doc.setTextColor(150, 35, 35); else doc.setTextColor(25, 25, 25);
        doc.text(pdfSafe("Prioridad: " + (rec.urgencia === "urgente" ? "URGENTE" : "ORDINARIA") + "     Ayuno: " + (rec.ayuno === "si" ? "SÍ" : "NO")), L, ctx.y);
        ctx.y += 22;
        pdfEnsure(ctx, 30);
        doc.setFont("times", "bold"); doc.setFontSize(14); doc.setTextColor(...ctx.accent);
        doc.text("Estudios solicitados", L, ctx.y);
        ctx.y += 18;
        doc.setTextColor(20, 20, 20);
        rec.estudios.forEach((e, i) => {
          const lines = pdfLines(doc, `${i + 1}. ${e.nombre}${e.nota ? " - " + e.nota : ""}`, R - L - 12);
          pdfEnsure(ctx, lines.length * 12 + 4);
          doc.setFont("helvetica", "normal"); doc.setFontSize(10.5);
          doc.text(lines, L + 8, ctx.y);
          ctx.y += lines.length * 12 + 4;
        });
        return pdfDocFinish(ctx, sigDataUrl, "Solicitud de estudios");
      }

      function buildReferenciaPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const ctx = pdfDocBegin(rec, "HOJA DE REFERENCIA", membreteId, imgs);
        const { doc, L, R } = ctx;
        pdfPatientBlock(ctx);
        // NOM-004 7.3
        pdfField(ctx, "Establecimiento que envía", rec.establecimientoEnvia);
        pdfField(ctx, "Establecimiento receptor", rec.establecimientoReceptor + (rec.servicio ? "  ·  Servicio: " + rec.servicio : ""));
        pdfEnsure(ctx, 20);
        doc.setFont("helvetica", "bold"); doc.setFontSize(10);
        if (rec.urgencia === "urgente") doc.setTextColor(150, 35, 35); else doc.setTextColor(25, 25, 25);
        doc.text(pdfSafe("Urgencia: " + (rec.urgencia === "urgente" ? "URGENTE" : "ORDINARIA")), L, ctx.y);
        ctx.y += 20;
        pdfField(ctx, "Motivo de envío", rec.motivo);
        pdfField(ctx, "Resumen clínico", rec.resumen);
        pdfField(ctx, "Impresión diagnóstica", rec.diagnostico + (rec.cie10 ? " (" + rec.cie10 + ")" : ""));
        const s = rec.signos || {};
        const sg = [s.ta ? "TA " + s.ta + " mmHg" : "", s.fc ? "FC " + s.fc + " lpm" : "", s.fr ? "FR " + s.fr + " rpm" : "", s.temp ? "Temp " + s.temp + " °C" : "", s.sat ? "SatO2 " + s.sat + " %" : ""].filter(Boolean).join("  ·  ");
        const estado = [rec.estadoPaciente, sg].filter(Boolean).join("\n");
        pdfField(ctx, "Estado del paciente al envío / signos vitales", estado);
        pdfField(ctx, "Terapéutica empleada", rec.terapeutica);
        // Contrarreferencia (espacio en blanco para la unidad receptora)
        pdfEnsure(ctx, 112);
        doc.setDrawColor(...ctx.accent); doc.setLineWidth(0.8);
        doc.setFont("helvetica", "bold"); doc.setFontSize(9.5); doc.setTextColor(...ctx.accent);
        doc.text(pdfSafe("Contrarreferencia — a llenar por la unidad receptora"), L, ctx.y);
        ctx.y += 6;
        doc.setFont("helvetica", "normal"); doc.setFontSize(8.5); doc.setTextColor(90, 90, 90);
        ["Establecimiento y servicio que responde:", "Diagnóstico definitivo y resumen de la atención:", "Tratamiento e indicaciones de seguimiento:", "Fecha, nombre y firma de quien contrarrefiere:"].forEach((lbl) => {
          ctx.y += 22;
          doc.text(pdfSafe(lbl), L, ctx.y - 4);
          doc.setDrawColor(150, 150, 150); doc.setLineWidth(0.5);
          doc.line(L + 215, ctx.y, R, ctx.y);
        });
        ctx.y += 14;
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · 7.3 nota de referencia");
      }

      /* --------------------------------------------------- UI Renders y Handlers */
''')

# ------------------------------------------------------------------ renderAll
rep("          $(\"hist-count-badge\").textContent = `${stateRecetas.items.length} / ${MAX_RECETAS}`;\n",
    '''          updateHistBadge();
          $("kpi-folio-e").textContent = formatFolioE(stateEstudios.nextFolio);
          $("kpi-folio-ref").textContent = formatFolioRef(stateRefs.nextFolio);
''')
rep('''          renderPxList();
        } else {
          renderImgsUi();
          renderRxPatientBanner(actPx);
          renderRxItems();
          renderHistorial();
        }
''', '''          renderPxList();
        } else {
          renderImgsUi();
        }
        // v1.3: se refrescan siempre (antes solo con la bóveda bloqueada, y el Historial no se actualizaba al abrir).
        renderRxPatientBanner(actPx);
        renderRxItems();
        renderHistorial();
''')

# ------------------------------------------------------------------ Historial: filtro por tipo
rep('<h2><svg class="ic gold"><use href="#i-hist"/></svg> Historial de recetas</h2>',
    '<h2><svg class="ic gold"><use href="#i-hist"/></svg> Historial de documentos</h2>')
rep('''          <p class="muted">Una receta emitida no se modifica: solo puedes generar su PDF, duplicarla o anularla.</p>
''', '''          <div class="pill-wrap" id="hist-kind" role="group" aria-label="Tipo de documento">
            <button type="button" class="pill active" data-kind="recetas">Recetas</button>
            <button type="button" class="pill" data-kind="estudios">Estudios</button>
            <button type="button" class="pill" data-kind="referencias">Referencias</button>
          </div>
          <p class="muted" id="hist-hint">Una receta emitida no se modifica: solo puedes generar su PDF, duplicarla o anularla.</p>
''')
rep('''      function renderHistorial() {
        const q = $("hist-search").value.trim().toLowerCase();''', '''      function renderHistorial() {
        updateHistBadge();
        if (histKind !== "recetas") { renderHistorialDocs(); return; }
        const q = $("hist-search").value.trim().toLowerCase();''')

# ------------------------------------------------------------------ Pacientes: accesos directos
rep('''              <button type="button" class="btn btn-secondary btn-sm js-px-edit">Editar</button>
''', '''              <button type="button" class="btn btn-secondary btn-sm js-px-edit">Editar</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-est">Estudios</button>
              <button type="button" class="btn btn-secondary btn-sm js-px-ref">Referencia</button>
''')
rep('''          el.querySelector(".js-px-del").onclick = async () => {''', '''          el.querySelector(".js-px-est").onclick = () => { activePxId = p.id; openEstudios(null); };
          el.querySelector(".js-px-ref").onclick = () => { activePxId = p.id; openReferencia(null); };
          el.querySelector(".js-px-del").onclick = async () => {''')

# ------------------------------------------------------------------ HTML: Inicio, modales
rep('''        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-shield"/></svg> Seguridad y respaldo</h3>''', '''        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-pdf"/></svg> Documentos clínicos</h3>
            <span class="badge gold">Cifrados</span>
          </div>
          <p class="muted">Solicitud de estudios y hoja de referencia (NOM-004 7.3) con tu membrete, firma y sello. Folios propios, separados de las recetas.</p>
          <div class="kpi-row" style="grid-template-columns:repeat(2,1fr)">
            <div class="kpi"><div class="v tabular" id="kpi-folio-e">E-000001</div><div class="l">Siguiente solicitud</div></div>
            <div class="kpi"><div class="v tabular" id="kpi-folio-ref">REF-000001</div><div class="l">Siguiente referencia</div></div>
          </div>
          <div class="btn-duo">
            <button type="button" class="btn btn-secondary" id="btn-go-estudios"><svg class="ic"><use href="#i-pdf"/></svg> Solicitud de estudios</button>
            <button type="button" class="btn btn-secondary" id="btn-go-ref"><svg class="ic"><use href="#i-pdf"/></svg> Hoja de referencia</button>
          </div>
        </div>

        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-shield"/></svg> Seguridad y respaldo</h3>''')

rep('  <div class="print-sheet" id="print-sheet"></div>\n', r'''  <!-- MODAL SOLICITUD DE ESTUDIOS (v1.3) -->
  <div class="modal-backdrop" id="modal-estudios">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="est-title">
      <div class="modal-head">
        <h3 id="est-title">Solicitud de estudios</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="est-folio-badge">E-000001</span><button type="button" class="icon-round" id="btn-est-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div><label class="mini-label" for="est-px">Paciente *</label><select id="est-px"></select></div>
      <div class="grid-2">
        <div><label class="mini-label" for="est-diag">Diagnóstico / impresión *</label><input type="text" id="est-diag" placeholder="Ej. Diabetes mellitus tipo 2" /></div>
        <div><label class="mini-label" for="est-cie10">CIE-10 (opcional)</label><input type="text" id="est-cie10" placeholder="Ej. E11.9" /></div>
      </div>
      <div><label class="mini-label" for="est-datos">Datos clínicos relevantes</label><textarea id="est-datos" placeholder="Texto libre"></textarea></div>
      <div class="grid-2">
        <div><label class="mini-label" for="est-urg">Urgencia</label><select id="est-urg"><option value="ordinaria">Ordinaria</option><option value="urgente">Urgente</option></select></div>
        <div><label class="mini-label" for="est-ayuno">Ayuno</label><select id="est-ayuno"><option value="no">No</option><option value="si">Sí</option></select></div>
      </div>
      <div id="est-catalog" style="display:flex;flex-direction:column;gap:10px"></div>
      <div class="grid-2" style="grid-template-columns:minmax(0,1fr) auto">
        <input type="text" id="est-free" placeholder="Otro estudio (texto libre)" />
        <button type="button" class="btn btn-secondary btn-sm" id="btn-est-free-add"><svg class="ic"><use href="#i-plus"/></svg> Agregar</button>
      </div>
      <div class="sec-head"><h3>Estudios solicitados</h3><span class="badge" id="est-count">0</span></div>
      <div id="est-selected" style="display:flex;flex-direction:column;gap:8px"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-est-emit"><svg class="ic"><use href="#i-pdf"/></svg> Emitir y generar PDF</button>
        <button type="button" class="btn btn-secondary" id="btn-est-cancel">Cerrar</button>
      </div>
    </div>
  </div>

  <!-- MODAL HOJA DE REFERENCIA (v1.3 · NOM-004 7.3) -->
  <div class="modal-backdrop" id="modal-referencia">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="ref-title">
      <div class="modal-head">
        <h3 id="ref-title">Hoja de referencia</h3>
        <div style="display:flex;align-items:center;gap:8px"><span class="badge gold tabular" id="ref-folio-badge">REF-000001</span><button type="button" class="icon-round" id="btn-ref-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      </div>
      <div><label class="mini-label" for="ref-px">Paciente *</label><select id="ref-px"></select></div>
      <div><label class="mini-label" for="ref-envia">Establecimiento que envía * (NOM-004 7.3)</label><input type="text" id="ref-envia" placeholder="Unidad y domicilio" /></div>
      <div class="grid-2">
        <div><label class="mini-label" for="ref-recibe">Establecimiento receptor *</label><input type="text" id="ref-recibe" placeholder="Hospital o unidad receptora" /></div>
        <div><label class="mini-label" for="ref-servicio">Servicio al que se refiere</label><input type="text" id="ref-servicio" placeholder="Ej. Cirugía general" /></div>
      </div>
      <div class="grid-2">
        <div><label class="mini-label" for="ref-urg">Urgencia</label><select id="ref-urg"><option value="ordinaria">Ordinaria</option><option value="urgente">Urgente</option></select></div>
        <div><label class="mini-label" for="ref-motivo">Motivo de envío *</label><input type="text" id="ref-motivo" placeholder="Ej. Valoración quirúrgica" /></div>
      </div>
      <div><label class="mini-label" for="ref-resumen">Resumen clínico *</label><textarea id="ref-resumen" placeholder="Padecimiento actual, hallazgos y evolución"></textarea></div>
      <div class="grid-2">
        <div><label class="mini-label" for="ref-diag">Impresión diagnóstica *</label><input type="text" id="ref-diag" placeholder="Diagnóstico" /></div>
        <div><label class="mini-label" for="ref-cie10">CIE-10 (opcional)</label><input type="text" id="ref-cie10" placeholder="Ej. K35.8" /></div>
      </div>
      <div><label class="mini-label" for="ref-terap">Terapéutica empleada *</label><textarea id="ref-terap" placeholder="Tratamiento dado. Escribe «Ninguna» si no hubo."></textarea></div>
      <button type="button" class="btn btn-secondary btn-sm" id="btn-ref-copy-meds">Copiar medicamentos de la última receta de este paciente</button>
      <div><label class="mini-label" for="ref-estado">Estado del paciente al envío</label><input type="text" id="ref-estado" placeholder="Ej. Estable, consciente, orientado" /></div>
      <div class="grid-3">
        <div><label class="mini-label" for="ref-ta">TA (mmHg)</label><input type="text" id="ref-ta" placeholder="120/80" /></div>
        <div><label class="mini-label" for="ref-fc">FC (lpm)</label><input type="number" id="ref-fc" placeholder="76" /></div>
        <div><label class="mini-label" for="ref-fr">FR (rpm)</label><input type="number" id="ref-fr" placeholder="18" /></div>
        <div><label class="mini-label" for="ref-temp">Temp (°C)</label><input type="number" id="ref-temp" step="0.1" placeholder="36.6" /></div>
        <div><label class="mini-label" for="ref-sat">SatO2 (%)</label><input type="number" id="ref-sat" placeholder="96" /></div>
      </div>
      <div class="alert warn">El PDF deja un espacio de contrarreferencia para que la unidad receptora lo llene.</div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ref-emit"><svg class="ic"><use href="#i-pdf"/></svg> Emitir y generar PDF</button>
        <button type="button" class="btn btn-secondary" id="btn-ref-cancel">Cerrar</button>
      </div>
    </div>
  </div>

  <div class="print-sheet" id="print-sheet"></div>
''')

# ------------------------------------------------------------------ JS de la UI nueva
rep("      /* Perfil médico + Firma + Respaldo */\n", r'''      /* v1.3 · Solicitud de estudios y hoja de referencia: hojas modales */
      function updateHistBadge() {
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
      }

      function fillPxSelect(sel, preferId) {
        sel.innerHTML = "";
        statePacientes.forEach((p) => {
          const o = document.createElement("option");
          o.value = p.id; o.textContent = (p.nombres + " " + p.apellidos).trim();
          sel.appendChild(o);
        });
        sel.value = statePacientes.some((p) => p.id === preferId) ? preferId : (statePacientes[0] ? statePacientes[0].id : "");
      }
      function docUiReady() {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); setTab("inicio"); return false; }
        if (!statePacientes.length) { showToast("Registra un paciente en la pestaña Pacientes primero."); setTab("pacientes"); return false; }
        return true;
      }

      /* Estudios */
      (function buildEstCatalogUi() {
        const host = $("est-catalog");
        ESTUDIOS_CATALOGO.forEach((g) => {
          const wrap = document.createElement("div");
          const lab = document.createElement("span");
          lab.className = "mini-label"; lab.textContent = g.grupo;
          const pw = document.createElement("div");
          pw.className = "pill-wrap";
          g.items.forEach((it) => {
            const b = document.createElement("button");
            b.type = "button"; b.className = "pill"; b.dataset.est = it.id; b.textContent = it.nombre;
            b.addEventListener("click", () => {
              const i = estDraft.findIndex((e) => e.id === it.id);
              if (i >= 0) estDraft.splice(i, 1); else estDraft.push({ id: it.id, nombre: it.nombre, grupo: g.grupo, nota: "" });
              renderEstSelected();
            });
            pw.appendChild(b);
          });
          wrap.appendChild(lab); wrap.appendChild(pw); host.appendChild(wrap);
        });
      })();

      function renderEstSelected() {
        document.querySelectorAll("#est-catalog .pill").forEach((b) => b.classList.toggle("active", estDraft.some((e) => e.id === b.dataset.est)));
        $("est-count").textContent = String(estDraft.length);
        const host = $("est-selected");
        host.innerHTML = estDraft.length ? "" : '<p class="muted">Elige estudios del catálogo o agrega uno libre.</p>';
        estDraft.forEach((e, idx) => {
          const el = document.createElement("div");
          el.className = "list-item";
          el.innerHTML = `<div class="sec-head"><strong>${idx + 1}. ${esc(e.nombre)}</strong><button type="button" class="btn btn-danger btn-sm js-del" aria-label="Quitar"><svg class="ic"><use href="#i-trash"/></svg></button></div>
            <input type="text" maxlength="120" placeholder="Nota corta (opcional)" value="${esc(e.nota || "")}" />`;
          el.querySelector("input").addEventListener("input", (ev) => { e.nota = ev.target.value; });
          el.querySelector(".js-del").onclick = () => { estDraft.splice(idx, 1); renderEstSelected(); };
          host.appendChild(el);
        });
      }

      function openEstudios(rec) {
        if (!docUiReady()) return;
        fillPxSelect($("est-px"), rec ? rec.paciente.id : activePxId);
        $("est-diag").value = rec ? rec.diagnostico : "";
        $("est-cie10").value = rec ? rec.cie10 : "";
        $("est-datos").value = rec ? rec.datosClinicos : "";
        $("est-urg").value = rec ? rec.urgencia : "ordinaria";
        $("est-ayuno").value = rec ? rec.ayuno : "no";
        $("est-free").value = "";
        estDraft = rec ? rec.estudios.map((e) => Object.assign({}, e)) : [];
        $("est-folio-badge").textContent = formatFolioE(stateEstudios.nextFolio);
        renderEstSelected();
        $("modal-estudios").classList.add("open");
      }
      $("btn-go-estudios").addEventListener("click", () => openEstudios(null));
      $("btn-est-close").addEventListener("click", () => $("modal-estudios").classList.remove("open"));
      $("btn-est-cancel").addEventListener("click", () => $("modal-estudios").classList.remove("open"));
      $("btn-est-free-add").addEventListener("click", () => {
        const nombre = $("est-free").value.trim();
        if (!nombre) { showToast("Escribe el nombre del estudio."); return; }
        estDraft.push({ id: null, nombre, grupo: "Otro", nota: "" });
        $("est-free").value = "";
        renderEstSelected();
      });
      $("btn-est-emit").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
        const px = statePacientes.find((p) => p.id === $("est-px").value);
        const m = readMedico();
        const missing = validateEstudio({ pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "", diagnostico: $("est-diag").value.trim(), estudios: estDraft }, m);
        if (missing.length) { showToast("Falta: " + missing.join(", ")); return; }
        const rec = buildEstudioRecord({
          folioNum: stateEstudios.nextFolio, px, medico: m,
          diagnostico: $("est-diag").value, cie10: $("est-cie10").value, datosClinicos: $("est-datos").value,
          urgencia: $("est-urg").value, ayuno: $("est-ayuno").value, estudios: estDraft
        });
        try {
          const doc = buildEstudiosPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
          await saveAndEmitDoc("estudios", rec);
          doc.save(rec.folio + ".pdf");
          estDraft = [];
          $("modal-estudios").classList.remove("open");
          renderAll();
          showToast(`Solicitud ${rec.folio} emitida y guardada cifrada.`);
        } catch (e) { showToast(e.message || "Error al emitir la solicitud."); }
      });

      /* Referencia */
      function openReferencia(rec) {
        if (!docUiReady()) return;
        fillPxSelect($("ref-px"), rec ? rec.paciente.id : activePxId);
        const g = (id, v) => { $(id).value = v || ""; };
        g("ref-envia", rec ? rec.establecimientoEnvia : defaultEstablecimientoEnvia(readMedico()));
        g("ref-recibe", rec ? rec.establecimientoReceptor : "");
        g("ref-servicio", rec ? rec.servicio : "");
        $("ref-urg").value = rec ? rec.urgencia : "ordinaria";
        g("ref-motivo", rec ? rec.motivo : "");
        g("ref-resumen", rec ? rec.resumen : "");
        g("ref-diag", rec ? rec.diagnostico : "");
        g("ref-cie10", rec ? rec.cie10 : "");
        g("ref-terap", rec ? rec.terapeutica : "");
        g("ref-estado", rec ? rec.estadoPaciente : "");
        const s = rec ? rec.signos : {};
        g("ref-ta", s.ta); g("ref-fc", s.fc); g("ref-fr", s.fr); g("ref-temp", s.temp); g("ref-sat", s.sat);
        $("ref-folio-badge").textContent = formatFolioRef(stateRefs.nextFolio);
        $("modal-referencia").classList.add("open");
      }
      $("btn-go-ref").addEventListener("click", () => openReferencia(null));
      $("btn-ref-close").addEventListener("click", () => $("modal-referencia").classList.remove("open"));
      $("btn-ref-cancel").addEventListener("click", () => $("modal-referencia").classList.remove("open"));
      $("btn-ref-copy-meds").addEventListener("click", () => {
        const r = lastRecetaDe($("ref-px").value);
        if (!r) { showToast("Este paciente no tiene recetas emitidas."); return; }
        const cur = $("ref-terap").value.trim();
        $("ref-terap").value = (cur ? cur + "\n" : "") + medsTextFromReceta(r);
        showToast(`Medicamentos de ${r.folio} copiados.`);
      });
      $("btn-ref-emit").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
        const px = statePacientes.find((p) => p.id === $("ref-px").value);
        const m = readMedico();
        const v = (id) => $(id).value.trim();
        const missing = validateReferenciaNom004({
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "",
          envia: v("ref-envia"), recibe: v("ref-recibe"), motivo: v("ref-motivo"), resumen: v("ref-resumen"),
          diagnostico: v("ref-diag"), terapeutica: v("ref-terap")
        }, m);
        if (missing.length) { showToast("Falta: " + missing.join(", ")); return; }
        const rec = buildReferenciaRecord({
          folioNum: stateRefs.nextFolio, px, medico: m,
          envia: v("ref-envia"), recibe: v("ref-recibe"), servicio: v("ref-servicio"), motivo: v("ref-motivo"), resumen: v("ref-resumen"),
          diagnostico: v("ref-diag"), cie10: v("ref-cie10"), terapeutica: v("ref-terap"), estadoPaciente: v("ref-estado"),
          signos: { ta: v("ref-ta"), fc: v("ref-fc"), fr: v("ref-fr"), temp: v("ref-temp"), sat: v("ref-sat") },
          urgencia: $("ref-urg").value
        });
        try {
          const doc = buildReferenciaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
          await saveAndEmitDoc("referencias", rec);
          doc.save(rec.folio + ".pdf");
          $("modal-referencia").classList.remove("open");
          renderAll();
          showToast(`Referencia ${rec.folio} emitida y guardada cifrada.`);
        } catch (e) { showToast(e.message || "Error al emitir la referencia."); }
      });

      /* Perfil médico + Firma + Respaldo */
''')

# ------------------------------------------------------------------ pruebas nuevas (42-48)
rep("        const passCount = res.filter((x) => x.pass).length;\n", r'''        /* v1.3 · bóveda temporal: respalda y restaura claves y estado en memoria */
        const scratch = async (pass, fn) => {
          const snapKeys = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);
          const sv = { dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs, sig: stateFirma, imgs: stateImgs, act: activePxId };
          try {
            await createVault(pass, { iter: 1000 });
            return await fn();
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = sv.dek; vaultId = sv.id; statePacientes = sv.px; stateRecetas = sv.rx; stateEstudios = sv.est; stateRefs = sv.ref; stateFirma = sv.sig; stateImgs = sv.imgs; activePxId = sv.act;
          }
        };
        const mkMed = { nombre: "Dr. Docs", cedula: "777", domicilio: "Calle 9", unidad: "Unidad Prueba" };
        const mkEst = (px, fn, extra) => buildEstudioRecord(Object.assign({ folioNum: fn, px, medico: mkMed, diagnostico: "Dx estudio", cie10: "E11.9", datosClinicos: "Datos", urgencia: "urgente", ayuno: "si", estudios: [{ id: "bh", nombre: "Biometría hemática", grupo: "Laboratorio" }, { id: null, nombre: "Estudio libre", grupo: "Otro", nota: "nota" }] }, extra || {}));
        const mkRef = (px, fn, extra) => buildReferenciaRecord(Object.assign({ folioNum: fn, px, medico: mkMed, envia: "Unidad Prueba, Calle 9", recibe: "Hospital General", servicio: "Cirugía", motivo: "Valoración quirúrgica", resumen: "Resumen del caso", diagnostico: "Apendicitis", cie10: "K35.8", terapeutica: "Ninguna", signos: { ta: "120/80", fc: "80", fr: "18", temp: "36.5", sat: "96" }, estadoPaciente: "Estable", urgencia: "urgente" }, extra || {}));
        const pxDoc = normalizePaciente({ nombres: "PacienteSecreto", apellidos: "ApellidoDocs", edad: 40, sexo: "M" });
        const imgsDoc = (() => {
          const c = document.createElement("canvas"); c.width = 180; c.height = 90;
          c.getContext("2d").fillRect(0, 0, 180, 90);
          return { logo: optimizeRecetaCanvas(c, "logo"), sello: optimizeRecetaCanvas(c, "sello"), marca: optimizeRecetaCanvas(c, "marca") };
        })();

        t("42. Folios E-000001 y REF-000001 consecutivos, separados del R- y con tope de 300", () => {
          const s0 = { nextFolio: 1, items: [] };
          const r1 = { folio: formatFolioE(s0.nextFolio) };
          const s1 = nextDocState(s0, r1);
          const r2 = { folio: formatFolioE(s1.nextFolio) };
          const s2 = nextDocState(s1, r2);
          const lleno = nextDocState({ nextFolio: 300, items: new Array(300).fill({ folio: "E-000001" }) }, { folio: formatFolioE(300) });
          return r1.folio === "E-000001" && r2.folio === "E-000002" && s2.nextFolio === 3 && s2.items[0] === r2 &&
            formatFolioRef(1) === "REF-000001" && formatFolioRef(s2.nextFolio) === "REF-000003" && formatFolio(5) === "R-000005" &&
            lleno.items.length === 300 && lleno.nextFolio === 301;
        });

        await ta("43. Estudios y referencias cifrados: nombre, motivo y «SOLICITUD» no aparecen en claro y sobreviven a cerrar/abrir", () => scratch("frase-docs-segura-10", async () => {
          const est = mkEst(pxDoc, stateEstudios.nextFolio, { diagnostico: "DX_CENTINELA_ESTUDIO" });
          const ref = mkRef(pxDoc, stateRefs.nextFolio, { motivo: "MOTIVO_CENTINELA_REF" });
          await saveAndEmitDoc("estudios", est);
          await saveAndEmitDoc("referencias", ref);
          const raw = Object.keys(localStorage).filter((k) => k.startsWith(R_PREFIX)).map((k) => localStorage.getItem(k) || "").join("|");
          const claro = ["PacienteSecreto", "SOLICITUD", "HOJA DE REFERENCIA", "MOTIVO_CENTINELA_REF", "DX_CENTINELA_ESTUDIO"].every((s) => !raw.includes(s));
          lockVault("test-docs");
          await unlockVault("frase-docs-segura-10", false);
          return claro && !!localStorage.getItem(RK("estudios")) && !!localStorage.getItem(RK("referencias")) &&
            stateEstudios.items.length === 1 && stateEstudios.nextFolio === 2 && stateEstudios.items[0].diagnostico === "DX_CENTINELA_ESTUDIO" &&
            stateRefs.items.length === 1 && stateRefs.items[0].motivo === "MOTIVO_CENTINELA_REF" && stateRefs.nextFolio === 2;
        }));

        t("44. PDF de estudios y de referencia se generan con membrete, logo, sello y firma estampada permitida", () => {
          const sig = exportSignatureDataUrl(sigCanvas);
          const e = mkEst(pxDoc, 1), r = mkRef(pxDoc, 1);
          const d1 = buildEstudiosPdfDoc(e, sig, "marino", imgsDoc), d2 = buildReferenciaPdfDoc(r, sig, "verde", imgsDoc);
          const o1 = d1.output(), o2 = d2.output();
          const largo = buildEstudiosPdfDoc(mkEst(pxDoc, 2, { estudios: ESTUDIOS_FLAT.concat(ESTUDIOS_FLAT).map((x) => ({ id: x.id, nombre: x.nombre, grupo: x.grupo, nota: "nota de prueba" })) }), null, "dorado", null);
          return d1.getNumberOfPages() === 1 && d2.getNumberOfPages() >= 1 && largo.getNumberOfPages() >= 2 &&
            o1.includes("SOLICITUD DE ESTUDIOS") && o1.includes("E-000001") && o1.includes("Firma del M") && !o1.includes("Firma aut") &&
            o2.includes("HOJA DE REFERENCIA") && o2.includes("REF-000001") && o2.includes("Firma del M") && /^%PDF/.test(o1);
        });

        t("45. Referencia exige los campos NOM-004 7.3 y el PDF los imprime con espacio de contrarreferencia", () => {
          const vacia = validateReferenciaNom004({}, { nombre: "", cedula: "" });
          const piden = ["Establecimiento que envía", "Establecimiento receptor", "Motivo de envío", "Resumen clínico", "Impresión diagnóstica", "Terapéutica empleada"];
          const completa = validateReferenciaNom004({ pacienteNombre: "A B", envia: "X", recibe: "Y", motivo: "M", resumen: "R", diagnostico: "D", terapeutica: "Ninguna" }, mkMed);
          const o = buildReferenciaPdfDoc(mkRef(pxDoc, 1), null, "carbon", null).output();
          return piden.every((p) => vacia.some((x) => x.includes(p) && x.includes("NOM-004 7.3"))) && completa.length === 0 &&
            ["Establecimiento que env", "Establecimiento receptor", "Motivo de env", "Resumen cl", "Impresi", "Terap", "NOM-004-SSA3-2012", "Contrarreferencia", "unidad receptora", "Firma aut"].every((s) => o.includes(s));
        });

        await ta("46. Respaldo a-v2 incluye ra_v1_receta_estudios y ra_v1_receta_referencias y los restaura", () => scratch("frase-bk-docs-10", async () => {
          await saveAndEmitDoc("estudios", mkEst(pxDoc, stateEstudios.nextFolio));
          await saveAndEmitDoc("referencias", mkRef(pxDoc, stateRefs.nextFolio));
          const env = await exportRecetaBackup("clave-bk-docs-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-docs-8");
          const ks = Object.keys(opened.data);
          const tiene = ks.includes(RK("estudios")) && ks.includes(RK("referencias")) && ks.every((k) => k.startsWith(R_PREFIX));
          localStorage.removeItem(RK("estudios")); localStorage.removeItem(RK("referencias"));
          await importRecetaBackup(env, "clave-bk-docs-8");
          await unlockVault("frase-bk-docs-10", false);
          return tiene && stateEstudios.items.length === 1 && stateRefs.items.length === 1 && !RAC.keys.isSecret(RK("estudios")) && !RAC.keys.isSecret(RK("referencias"));
        }));

        t("47. Catálogo de estudios (28, solo nombres) y validación de la solicitud", () => {
          const ids = ESTUDIOS_FLAT.map((x) => x.id);
          const vacia = validateEstudio({ pacienteNombre: "", diagnostico: "", estudios: [] }, { nombre: "", cedula: "" });
          const ok = validateEstudio({ pacienteNombre: "A B", diagnostico: "D", estudios: [{ nombre: "X" }] }, mkMed);
          const meds = medsTextFromReceta({ items: [{ gen: "Paracetamol", dosis: "500 mg", via: "oral", freqH: 8, dias: 3 }], notaMedico: "PRIVADA" });
          return ESTUDIOS_CATALOGO.length === 2 && ESTUDIOS_CATALOGO[0].grupo === "Laboratorio" && ESTUDIOS_CATALOGO[1].grupo === "Gabinete" &&
            ESTUDIOS_FLAT.length === 28 && new Set(ids).size === 28 && ESTUDIOS_FLAT.every((x) => x.nombre && Object.keys(x).every((k) => ["id", "nombre", "grupo"].includes(k))) &&
            vacia.length >= 4 && ok.length === 0 && /Paracetamol 500 mg, vía oral, cada 8 h por 3 día/.test(meds) && !/PRIVADA/.test(meds) &&
            defaultEstablecimientoEnvia({ unidad: "U", domicilio: "D" }) === "U, D";
        });

        await ta("48. QuotaExceededError al emitir estudios o referencias no cambia el estado ni la clave", () => scratch("frase-quota-docs-10", async () => {
          const antes = stateEstudios, antesRef = stateRefs;
          const rawE = localStorage.getItem(RK("estudios")), rawR = localStorage.getItem(RK("referencias"));
          const orig = Storage.prototype.setItem;
          let t1 = false, t2 = false;
          try {
            Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
            try { await saveAndEmitDoc("estudios", mkEst(pxDoc, 1)); } catch (_) { t1 = true; }
            try { await saveAndEmitDoc("referencias", mkRef(pxDoc, 1)); } catch (_) { t2 = true; }
          } finally { Storage.prototype.setItem = orig; }
          return t1 && t2 && stateEstudios === antes && stateRefs === antesRef && localStorage.getItem(RK("estudios")) === rawE && localStorage.getItem(RK("referencias")) === rawR;
        }));

        const passCount = res.filter((x) => x.pass).length;
''')

# ------------------------------------------------------------------ sw.js
sw = Doc("apps/receta/sw.js")
sw.rep("Recetario v1.2", "Recetario v1.3")
sw.rep('const CACHE_NAME = "receta-assist-v1.2";', 'const CACHE_NAME = "receta-assist-v1.3";')

# ------------------------------------------------------------------ Hub
hub = Doc("index.html")
hub.rep('''          appName: "Recetario",
          version: "v1.2",''', '''          appName: "Recetario",
          version: "v1.3",''')
hub.rep('tags: ["402 genéricos", "Bóveda cifrada", "Logo · Sello · PDF", "41 pruebas"]',
        'tags: ["402 genéricos", "Bóveda cifrada", "Estudios · Referencia", "Logo · Sello · PDF", "48 pruebas"]')
hub.rep("alertas RIS art. 29–30 / COFEPRIS y PDF en el dispositivo. Sin IA.",
        "alertas RIS art. 29–30 / COFEPRIS, solicitud de estudios, hoja de referencia (NOM-004) y PDF en el dispositivo. Sin IA.")

# ------------------------------------------------------------------ e2e
e = Doc("pruebas/e2e_ra.cjs")
e.rep("Recetario v1.2", "Recetario v1.3", 3)
e.rep("receta-assist-v1.2", "receta-assist-v1.3", 3)

# ------------------------------------------------------------------ Docs
cl = Doc("CLAUDE.md")
cl.rep("| receta | Recetario | v1.2 | 41 | Propia offline (`ra_v1_receta_*` cifrada, firma/logo/sello/marca, RACore 1.1, jsPDF; sin IA) |",
       "| receta | Recetario | v1.3 | 48 | Propia offline (`ra_v1_receta_*` cifrada, firma/logo/sello/marca, estudios y referencia, RACore 1.1, jsPDF; sin IA) |")
rm = Doc("README.md")
rm.rep("Recetario v1.2   (41 pruebas, bóveda cifrada, logo/sello/marca en PDF, 402 genéricos, sin IA)",
       "Recetario v1.3   (48 pruebas, bóveda cifrada, estudios y referencia, logo/sello/marca en PDF, 402 genéricos, sin IA)")
pr = Doc("docs/PLAN-RECETARIO.md")
pr.rep("- **v1.3:** estudios y referencia.\n- **v1.4:** agenda.",
       "- **v1.3:** ~~hecha~~ (4 dic 2026: solicitud de estudios `E-000001` y hoja de referencia `REF-000001` (NOM-004-SSA3-2012, 7.3) dentro de la bóveda, claves cifradas `ra_v1_receta_estudios` y `ra_v1_receta_referencias`, catálogo de 28 estudios (solo nombres), PDF con membrete/firma/sello, Historial por tipo; `receta-assist-v1.3`, 48 pruebas).\n- **v1.4:** agenda.")
pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("| Recetario | `apps/receta/` | v1.2 (41 pruebas,", "| Recetario | `apps/receta/` | v1.3 (48 pruebas, solicitud de estudios y hoja de referencia NOM-004,")
pl.rep("41 pruebas). Pendiente v1.3 (estudios y referencia), v1.4 (agenda) y afinar",
       "41 pruebas). ~~**v1.3**~~ hecha (4 dic 2026: solicitud de estudios `E-000001` y hoja de referencia `REF-000001` (NOM-004 7.3) cifradas en `ra_v1_receta_estudios` y `ra_v1_receta_referencias`, PDF con membrete, firma y sello, Historial por tipo; 48 pruebas). Pendiente v1.4 (agenda) y afinar")
pl.rep("Recetario 41/41 (v1.2)", "Recetario 48/48 (v1.3)")

for d in docs:
    d.save()
print("Recetario v1.3 aplicado (48 pruebas).")
