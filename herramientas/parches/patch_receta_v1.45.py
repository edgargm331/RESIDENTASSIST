# -*- coding: utf-8 -*-
"""Recetario v1.45 · Bloque 5 del Pulido Final (fila 124): estudios, referencia y nota también en Media carta, y
encabezado sin recortes en todos los PDF.

Un solo cambio, la segunda mitad de «PDF Carta / Media carta» (la receta ya lo tenía desde v1.42):
  - Solicitud de estudios, hoja de referencia y nota clínica salen en Media carta horizontal cuando así se eligió en
    Perfil. «2 por hoja» (original y copia) sigue siendo solo para recetas: con esa opción estos documentos van en Carta.
    Consentimiento, historia clínica, resultados, resumen clínico y comprobante de cita siguen en Carta.
  - El encabezado de los 8 documentos que usan el armado común (pdfPageHead) ya no recorta: cédulas, institución del
    título y domicilio bajan de línea (antes se cortaban en la primera línea). Mismo código que la receta (rxPdfMedico).
  - Campos y bloque del paciente toman letra y renglón del tamaño de hoja; el ancho del texto se calcula con la letra
    con la que se imprime (antes usaba la letra del campo anterior).
En Carta, con encabezado de una línea, las posiciones son las mismas de antes. Sin claves nuevas; sin cambios clínicos.
+1 prueba (153) y la 44 fija «carta» para contar hojas. Tarjeta del Hub, caché receta-assist-v1.45, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.45.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.44</span></h1>', '<h1>Recetario <span class="spec-pill">v1.45</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (152 pruebas)", "Autodiagnóstico determinístico (153 pruebas)", 1)

d.rep('<label class="mini-label" for="p-pdf-formato">Tamaño de la receta</label>',
      '<label class="mini-label" for="p-pdf-formato">Tamaño del papel (receta, estudios, referencia y nota)</label>', 1)
d.rep('<p class="muted" style="margin:4px 0 0;font-size:12px">En «2 por hoja», la copia sale sin firma ni sello y dice «no válida para surtir».</p>',
      '<p class="muted" style="margin:4px 0 0;font-size:12px">Media carta también aplica a estudios, referencia y nota clínica. «2 por hoja» es solo para recetas: la copia sale sin firma ni sello y dice «no válida para surtir».</p>', 1)

# Medidas de campos y bloque del paciente por tamaño de hoja.
d.rep("            footY: 380, footSize: 7, marca: 180, marcaDy: 10\n",
      "            footY: 380, footSize: 7, marca: 180, marcaDy: 10,\n            pbAfterRule: 13, fldLblSize: 8.5, fldLblAfter: 11, fldSize: 9, fldLh: 10.5, fldAfter: 4\n", 1)
d.rep("          footY: 756, footSize: 8, marca: 280, marcaDy: 20\n",
      "          footY: 756, footSize: 8, marca: 280, marcaDy: 20,\n          pbAfterRule: 18, fldLblSize: 9.5, fldLblAfter: 13, fldSize: 10, fldLh: 12, fldAfter: 6\n", 1)

# ---------------------------------------------------------------- rxPdfHead -> rxPdfMedico + rxPdfTitulo + paciente
ini = "      // Encabezado de cada hoja del grupo: médico (sin recortes), título con folio y fecha, paciente y «Rx».\n"
fin = '        titulo.forEach((ln, i) => { if (i) y += S.titleSize + 2; txt(ln, y, S.titleSize, "bold", accent); });\n'
assert d.txt.count(ini) == 1 and d.txt.count(fin) == 1, "marcadores de rxPdfHead"
i = d.txt.index(ini)
j = d.txt.index(fin) + len(fin)
viejo = d.txt[i:j]
for marca in ("function rxPdfHead(doc, rec, gr, S, vis, accent) {", "const rule1 = Math.max(S.ruleMin, last + S.ruleGap, logoBottom ? logoBottom + 6 : 0);",
              'const folioTxt = pdfSafe("Folio: " + rec.folio + "   Fecha: " + rec.fecha);'):
    assert marca in viejo, "no se encontró en rxPdfHead: " + marca
d.txt = d.txt[:i] + '''      // v1.45: encabezado del médico sin recortes (RIS art. 29), común a la receta y a los demás PDF del Recetario.
      function rxPdfMedico(doc, rec, S, vis, accent) {
        const ops = [], m = rec.medico || {}, L = S.L, R = S.R;
        const txt = (s, y, size, style, color, x) => ops.push({ t: "text", s, y, size, style, color, x: x == null ? L : x });
        const wrap = (s, width, style, size) => { doc.setFont("helvetica", style); doc.setFontSize(size); return doc.splitTextToSize(pdfSafe(s), width); };
        let textX = L, logoBottom = 0;
        if (rxImgOk(doc, vis.logo)) {
          const lb = fitBox(dataUrlAspect(vis.logo), S.logoMax, S.logoMax);
          ops.push({ t: "img", data: vis.logo, fmt: pdfImgFmt(vis.logo), x: L, y: S.logoTop + (S.logoMax - lb.h) / 2, w: lb.w, h: lb.h });
          textX = L + Math.ceil(lb.w) + 12;
          logoBottom = S.logoTop + S.logoMax;
        }
        let y = S.nameY;
        wrap(m.nombre || "", R - textX, "bold", S.nameSize).slice(0, 2).forEach((ln, i) => { if (i) y += S.nameSize + 2; txt(ln, y, S.nameSize, "bold", accent, textX); });
        let last = y;
        const l2 = [m.tituloProf, m.especialidad, m.cedula ? "Céd. Prof. " + m.cedula : "", m.cedulaEsp ? "Céd. Esp. " + m.cedulaEsp : "", m.titulo].filter(Boolean).join(" · ");
        const l3 = [m.unidad, m.domicilio, m.tel ? "Tel. " + m.tel : ""].filter(Boolean).join(" · ");
        y += S.infoGap;
        if (l2) { wrap(l2, R - textX, "normal", S.infoSize).slice(0, S.infoMax).forEach((ln, i) => { if (i) y += S.infoLh; txt(ln, y, S.infoSize, "normal", [60, 60, 60], textX); }); last = y; }
        y += S.l3Gap;
        if (l3) { wrap(l3, R - textX, "normal", S.infoSize).slice(0, S.infoMax).forEach((ln, i) => { if (i) y += S.infoLh; txt(ln, y, S.infoSize, "normal", [60, 60, 60], textX); }); last = y; }
        if (m.sepRevisadaEl) { y += S.sepGap; txt(pdfSafe("Cédula consultada en SEP el " + m.sepRevisadaEl), y, S.sepSize, "normal", [100, 100, 100], textX); last = y; }
        const rule1 = Math.max(S.ruleMin, last + S.ruleGap, logoBottom ? logoBottom + 6 : 0);
        ops.push({ t: "line", color: accent, w: S.ruleW, x1: L, y1: rule1, x2: R, y2: rule1 });
        return { ops, rule1 };
      }
      // Título con folio y fecha a la derecha; el título baja de línea si no cabe junto al folio.
      function rxPdfTitulo(doc, rec, titulo, S, accent, y0) {
        const ops = [];
        doc.setFont("helvetica", "bold"); doc.setFontSize(S.titleSize);
        const folioTxt = pdfSafe("Folio: " + rec.folio + "   Fecha: " + rec.fecha);
        const lineas = doc.splitTextToSize(pdfSafe(titulo), Math.max(140, S.R - S.L - doc.getTextWidth(folioTxt) - 14));
        let y = y0;
        ops.push({ t: "text", s: folioTxt, y, size: S.titleSize, style: "bold", color: accent, x: S.R, align: "right" });
        lineas.forEach((ln, i) => { if (i) y += S.titleSize + 2; ops.push({ t: "text", s: ln, y, size: S.titleSize, style: "bold", color: accent, x: S.L }); });
        return { ops, y };
      }
      // Encabezado de cada hoja del grupo: médico (sin recortes), título con folio y fecha, paciente y «Rx».
      function rxPdfHead(doc, rec, gr, S, vis, accent) {
        const med = rxPdfMedico(doc, rec, S, vis, accent);
        const tit = rxPdfTitulo(doc, rec, gr.title, S, accent, med.rule1 + S.titleGap);
        const ops = med.ops.concat(tit.ops), p = rec.paciente || {}, L = S.L, R = S.R;
        const txt = (s, y, size, style, color, x, align) => ops.push({ t: "text", s, y, size, style, color, x: x == null ? L : x, align });
        const wrap = (s, width, style, size) => { doc.setFont("helvetica", style); doc.setFontSize(size); return doc.splitTextToSize(pdfSafe(s), width); };
        let y = tit.y;
''' + d.txt[j:]

# ---------------------------------------------------------------- armado común de los demás PDF
ini = "      function pdfPageHead(ctx) {\n"
fin = "      function buildEstudiosPdfDoc(rec, sigDataUrl, membreteId, imgs) {\n"
assert d.txt.count(ini) == 1 and d.txt.count(fin) == 1, "marcadores del armado común"
i = d.txt.index(ini)
j = d.txt.index(fin)
viejo = d.txt[i:j]
for marca in ('doc.text(pdfSafe(doc.splitTextToSize(l2, R - textX)[0]), textX, 66);', 'const doc = new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });',
              "if (ctx.y + need > PDF_BOTTOM) {", "const sigY = 700;", "R, 756, { align: \"right\" });"):
    assert marca in viejo, "no se encontró en el armado común: " + marca
d.txt = d.txt[:i] + '''      function pdfPageHead(ctx) {
        const { doc, accent, vis, rec, S } = ctx;
        const ops = [];
        if (rxImgOk(doc, vis.marca)) {
          const mb = fitBox(dataUrlAspect(vis.marca), S.marca, S.marca);
          ops.push({ t: "img", data: vis.marca, fmt: pdfImgFmt(vis.marca), x: (S.W - mb.w) / 2, y: (S.H - mb.h) / 2 + S.marcaDy, w: mb.w, h: mb.h });
        }
        /* v1.45: el mismo encabezado sin recortes que la receta (cédulas, institución del título y domicilio bajan de línea). */
        const med = rxPdfMedico(doc, rec, S, vis, accent);
        const tit = rxPdfTitulo(doc, rec, ctx.title, S, accent, med.rule1 + S.titleGap);
        rxPdfDibujar(doc, ops.concat(med.ops, tit.ops), 0);
        ctx.y = tit.y + S.pxGap;
        // En hojas de continuación se repite el nombre del paciente (NOM-004: cada hoja identifica al paciente).
        const px = rec.paciente;
        if (doc.getNumberOfPages() > 1 && px && px.nombreCompleto) {
          doc.setFont("helvetica", "italic"); doc.setFontSize(S.fldSize); doc.setTextColor(90, 90, 90);
          doc.text(pdfSafe("Paciente: " + px.nombreCompleto + " (continuación)"), S.L, ctx.y);
          ctx.y += S.pxLh;
        }
      }

      /* v1.45 · Bloque 5: estudios, referencia y nota también salen en Media carta horizontal si así se eligió en Perfil.
         «2 por hoja» (original y copia) es solo para recetas: con esa opción estos documentos van en Carta. */
      function pdfFormatoDocs(formato) {
        const f = RX_PDF_FORMATOS.includes(formato) ? formato : pdfFormato();
        return f === "media" ? "media" : "carta";
      }

      function pdfDocBegin(rec, title, membreteId, imgs, formato) {
        const jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) throw new Error("jsPDF no disponible offline.");
        const fmt = formato === "media" ? "media" : "carta";
        const S = rxPdfSpec(fmt);
        const doc = fmt === "media"
          ? new jsPDF({ unit: "pt", format: [612, 396], orientation: "landscape" })
          : new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });
        doc.setProperties({ title: title + " " + rec.folio, creator: "Resident Assist Recetario v" + VERSION });
        const ctx = {
          doc, rec, title, fmt, S, W: S.W, H: S.H, L: S.L, R: S.R, y: 0, bottom: S.bodyBottom || PDF_BOTTOM,
          accent: (MEMBRETES[membreteId] || MEMBRETES.marino).rgb,
          vis: imgs && typeof imgs === "object" ? imgs : {}
        };
        pdfPageHead(ctx);
        return ctx;
      }

      function pdfNuevaHoja(ctx) {
        if (ctx.fmt === "media") ctx.doc.addPage([612, 396], "landscape"); else ctx.doc.addPage("letter", "portrait");
        pdfPageHead(ctx);
      }

      function pdfEnsure(ctx, need) {
        if (ctx.y + need > ctx.bottom) pdfNuevaHoja(ctx);
      }

      function pdfPatientBlock(ctx) {
        const { doc, L, R, S } = ctx;
        const p = ctx.rec.paciente;
        doc.setTextColor(25, 25, 25); doc.setFont("helvetica", "normal"); doc.setFontSize(S.pxSize);
        const bio = pdfSafe([p.edad ? p.edad + " años" : "", p.sexo, p.peso ? p.peso + " kg" : ""].filter(Boolean).join(" · "));
        const bioW = bio ? doc.getTextWidth(bio) + 14 : 0;
        if (bio) doc.text(bio, R, ctx.y, { align: "right" });
        doc.splitTextToSize(pdfSafe("Paciente: " + p.nombreCompleto), R - L - bioW).slice(0, S.pxMax).forEach((ln, i) => { if (i) ctx.y += S.pxWrapLh; doc.text(ln, L, ctx.y); });
        ctx.y += S.pxLh;
        pdfLines(doc, "Alergias: " + p.alergias, R - L).forEach((ln, i) => { if (i) ctx.y += S.pxWrapLh; doc.text(ln, L, ctx.y); });
        ctx.y += S.pxWrapLh + 2;
        doc.setDrawColor(190, 190, 190); doc.setLineWidth(0.7); doc.line(L, ctx.y, R, ctx.y);
        ctx.y += S.pbAfterRule;
      }

      function pdfField(ctx, label, text) {
        const { doc, L, R, S } = ctx;
        doc.setFont("helvetica", "normal"); doc.setFontSize(S.fldSize);
        const lines = pdfLines(doc, String(text || "").trim() || "-", R - L - 8);
        pdfEnsure(ctx, S.fldLblAfter + 1 + Math.min(lines.length, 3) * S.fldLh);
        doc.setFont("helvetica", "bold"); doc.setFontSize(S.fldLblSize); doc.setTextColor(...ctx.accent);
        doc.text(pdfSafe(label), L, ctx.y);
        ctx.y += S.fldLblAfter;
        doc.setFont("helvetica", "normal"); doc.setFontSize(S.fldSize); doc.setTextColor(25, 25, 25);
        lines.forEach((l) => { pdfEnsure(ctx, S.fldLh); doc.text(l, L + 8, ctx.y); ctx.y += S.fldLh; });
        ctx.y += S.fldAfter;
      }

      function pdfDocFinish(ctx, sigDataUrl, footerText) {
        const { doc, W, R, accent, vis, S } = ctx;
        if (ctx.y > ctx.bottom) pdfNuevaHoja(ctx);
        const sigY = S.sigY;
        // Estudios y referencia no son receta de controlados: la firma estampada sí se permite.
        if (sigDataUrl) {
          try { doc.addImage(sigDataUrl, "PNG", W / 2 - S.sigW / 2, sigY - S.sigH - 6, S.sigW, S.sigH); } catch (_) {}
        }
        if (vis.sello) {
          try {
            const sb = fitBox(dataUrlAspect(vis.sello), S.selloW, S.selloH);
            doc.addImage(vis.sello, pdfImgFmt(vis.sello), R - sb.w, sigY - sb.h + 4, sb.w, sb.h);
          } catch (_) {}
        }
        doc.setDrawColor(...accent); doc.setLineWidth(0.9);
        doc.line(W / 2 - S.sigHalf, sigY, W / 2 + S.sigHalf, sigY);
        doc.setFont("helvetica", "normal"); doc.setFontSize(S.sigLblSize); doc.setTextColor(...accent);
        doc.text(pdfSafe(sigDataUrl ? "Firma del Médico" : "Firma autógrafa del Médico"), W / 2, sigY + S.sigLblGap, { align: "center" });
        const n = doc.getNumberOfPages();
        for (let i = 1; i <= n; i++) {
          doc.setPage(i);
          doc.setFont("helvetica", "normal"); doc.setFontSize(S.footSize); doc.setTextColor(110, 110, 110);
          doc.text(pdfSafe(`Página ${i} de ${n} · ${footerText}`), R, S.footY, { align: "right" });
        }
        return doc;
      }

''' + d.txt[j:]

d.rep('''      function buildEstudiosPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const ctx = pdfDocBegin(rec, "SOLICITUD DE ESTUDIOS", membreteId, imgs);''', '''      function buildEstudiosPdfDoc(rec, sigDataUrl, membreteId, imgs, formato) {
        const ctx = pdfDocBegin(rec, "SOLICITUD DE ESTUDIOS", membreteId, imgs, pdfFormatoDocs(formato));''', 1)
d.rep('''      function buildReferenciaPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const ctx = pdfDocBegin(rec, "HOJA DE REFERENCIA", membreteId, imgs);''', '''      function buildReferenciaPdfDoc(rec, sigDataUrl, membreteId, imgs, formato) {
        const ctx = pdfDocBegin(rec, "HOJA DE REFERENCIA", membreteId, imgs, pdfFormatoDocs(formato));''', 1)
d.rep('''      function buildNotaPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const title = "NOTA DE " + String(rec.tipo || "CONSULTA EXTERNA").toUpperCase();
        const ctx = pdfDocBegin(rec, title, membreteId, imgs);''', '''      function buildNotaPdfDoc(rec, sigDataUrl, membreteId, imgs, formato) {
        const title = "NOTA DE " + String(rec.tipo || "CONSULTA EXTERNA").toUpperCase();
        const ctx = pdfDocBegin(rec, title, membreteId, imgs, pdfFormatoDocs(formato));''', 1)
d.rep("""        pdfEnsure(ctx, 20);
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
        });""", """        const md = ctx.fmt === "media"; /* v1.45: más compacto en Media carta; en Carta, mismas medidas */
        pdfEnsure(ctx, 20);
        doc.setFont("helvetica", "bold"); doc.setFontSize(md ? 9.5 : 10);
        if (rec.urgencia === "urgente") doc.setTextColor(150, 35, 35); else doc.setTextColor(25, 25, 25);
        doc.text(pdfSafe("Prioridad: " + (rec.urgencia === "urgente" ? "URGENTE" : "ORDINARIA") + "     Ayuno: " + (rec.ayuno === "si" ? "SÍ" : "NO")), L, ctx.y);
        ctx.y += md ? 15 : 22;
        pdfEnsure(ctx, md ? 24 : 30);
        doc.setFont("times", "bold"); doc.setFontSize(md ? 12 : 14); doc.setTextColor(...ctx.accent);
        doc.text("Estudios solicitados", L, ctx.y);
        ctx.y += md ? 14 : 18;
        const lh = md ? 10.5 : 12, gap = md ? 2 : 4, talla = md ? 9.5 : 10.5;
        rec.estudios.forEach((e, i) => {
          doc.setFont("helvetica", "normal"); doc.setFontSize(talla);
          const lines = pdfLines(doc, `${i + 1}. ${e.nombre}${e.nota ? " - " + e.nota : ""}`, R - L - 12);
          pdfEnsure(ctx, lines.length * lh + gap);
          doc.setFont("helvetica", "normal"); doc.setFontSize(talla); doc.setTextColor(20, 20, 20);
          lines.forEach((ln, k) => doc.text(ln, L + 8, ctx.y + k * lh));
          ctx.y += lines.length * lh + gap;
        });""", 1)
d.rep("""        doc.text(pdfSafe("Urgencia: " + (rec.urgencia === "urgente" ? "URGENTE" : "ORDINARIA")), L, ctx.y);
        ctx.y += 20;""", """        doc.text(pdfSafe("Urgencia: " + (rec.urgencia === "urgente" ? "URGENTE" : "ORDINARIA")), L, ctx.y);
        const md = ctx.fmt === "media"; /* v1.45: más compacto en Media carta; en Carta, mismas medidas */
        ctx.y += md ? 14 : 20;""", 1)
d.rep("""        pdfEnsure(ctx, 112);""", """        pdfEnsure(ctx, md ? 86 : 112);""", 1)
d.rep("""          ctx.y += 22;
          doc.text(pdfSafe(lbl), L, ctx.y - 4);""", """          ctx.y += md ? 16 : 22;
          doc.text(pdfSafe(lbl), L, ctx.y - 4);""", 1)
assert "PDF_BOTTOM" in d.txt
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''          const d1 = buildEstudiosPdfDoc(e, sig, "marino", imgsDoc), d2 = buildReferenciaPdfDoc(r, sig, "verde", imgsDoc);''',
      '''          const d1 = buildEstudiosPdfDoc(e, sig, "marino", imgsDoc, "carta"), d2 = buildReferenciaPdfDoc(r, sig, "verde", imgsDoc, "carta");''', 1)
s.rep('''nota: "nota de prueba" })) }), null, "dorado", null);''', '''nota: "nota de prueba" })) }), null, "dorado", null, "carta");''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("153. v1.45 Estudios, referencia y nota en Media carta (en Carta con «2 por hoja»); encabezado sin recortes en todos los PDF", () => {
          const med = { nombre: "Dr. Uno", tituloProf: "Médico Cirujano", especialidad: "Medicina Familiar", cedula: "12345678", cedulaEsp: "87654321",
            titulo: "Universidad Autonoma de Prueba con un Nombre Muy Largo para Forzar Otra Linea FINAL_INSTITUCION", domicilio: "Calle 1", unidad: "Consultorio" };
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const est = buildEstudioRecord({ folioNum: 21, px, medico: med, diagnostico: "Cefalea", estudios: [{ nombre: "Biometría hemática" }] });
          const ref = buildReferenciaRecord({ folioNum: 21, px, medico: med, envia: "A", recibe: "B", motivo: "M", resumen: "R", diagnostico: "D", terapeutica: "Ninguna" });
          const nota = buildNotaRecord({ folioNum: 21, px, medico: med, subjetivo: "S", exploracion: "E", diagnostico: "D" });
          const alto = (x) => Math.round(x.internal.pageSize.getHeight());
          const raw = (x) => x.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          const eM = buildEstudiosPdfDoc(est, null, "marino", null, "media"), rM = buildReferenciaPdfDoc(ref, null, "marino", null, "media"), nM = buildNotaPdfDoc(nota, null, "marino", null, "media");
          const eD = buildEstudiosPdfDoc(est, null, "marino", null, "dos"), eC = buildEstudiosPdfDoc(est, null, "marino", null, "carta");
          const ci = buildConsentPdfDoc(buildConsentRecord({ folioNum: 21, px, medico: med, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado" }), null, "marino", null);
          return alto(eM) === 396 && alto(rM) === 396 && alto(nM) === 396 && alto(eD) === 792 && alto(eC) === 792 && alto(ci) === 792 &&
            [eM, rM, nM, eC, ci].every((x) => /FINAL_INSTITUCION/.test(raw(x))) && /Contrarreferencia/.test(raw(rM)) && /SOLICITUD DE ESTUDIOS/.test(raw(eM));
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.44", "Recetario v1.45", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.44";', 'const CACHE_NAME = "receta-assist-v1.45";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.44"', 'version: "v1.45"', 1).replace('"152 pruebas"', '"153 pruebas"', 1)
assert nb != blk and 'v1.45' in nb and '153 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.44'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.44'", "'receta-assist-v1.45'")
e.rep("Recetario v1.44: 65 plantillas", "Recetario v1.45: 65 plantillas", 1)
e.rep("y 152/152 pruebas (Consultorio Lite", "y 153/153 pruebas (Consultorio Lite", 1)
e.rep("/152\\/152 pruebas aprobadas/", "/153\\/153 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.44 | 152 |", "| receta | Recetario | v1.45 | 153 |", 1)
c.rep("tamaño de la receta en Perfil [Carta, Media carta horizontal o 2 por hoja con copia sin firma; `ra_v1_receta_pdf_formato`; encabezado sin recortes y hojas de continuación] +",
      "tamaño del papel en Perfil [receta en Carta, Media carta horizontal o 2 por hoja con copia sin firma; estudios, referencia y nota también en Media carta; `ra_v1_receta_pdf_formato`; encabezado sin recortes en todos los PDF y hojas de continuación] +", 1)
c.save()
