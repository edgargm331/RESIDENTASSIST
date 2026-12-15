# -*- coding: utf-8 -*-
"""Recetario v1.42 · Bloque 5 del Pulido Final (fila 124): tamaño de la receta en PDF.

Un solo cambio: el médico elige en Perfil el tamaño de la receta (clave nueva ra_v1_receta_pdf_formato):
  - «carta»: Carta vertical, como siempre (valor por defecto).
  - «media»: Media carta horizontal (612 × 396 pt), el formato clásico de recetario.
  - «dos»: 2 por hoja: original arriba y copia abajo en una hoja carta, con línea para cortar. La copia no lleva firma
    ni sello y dice «COPIA - NO VÁLIDA PARA SURTIR» (la farmacia retiene antibióticos y controlados).
De paso, el armado de la receta deja de recortar texto: el encabezado (cédulas, institución del título y domicilio,
RIS art. 29), alergias, diagnóstico y «Surtir» bajan de línea en vez de cortarse o salirse de la hoja, y si la receta no
cabe en una hoja sigue en otra con el mismo encabezado, paciente, folio y firma («Continúa en la hoja siguiente»).
La regla de firma (Decisión 1) no cambia. Los demás PDF siguen en Carta. Sin cambios de dosis ni de datos clínicos.
+1 prueba (150), tarjeta del Hub, caché receta-assist-v1.42, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.42.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

NUEVO = r'''      /* v1.42 · Bloque 5: tamaño de la receta (Perfil, clave ra_v1_receta_pdf_formato).
         «carta» = Carta vertical (como siempre) · «media» = Media carta horizontal · «dos» = 2 por hoja: original arriba y
         copia abajo en una hoja carta, para cortar. La copia no lleva firma ni sello y dice «no válida para surtir»
         (la farmacia retiene antibióticos y controlados). Ya no se recorta texto: cédulas, institución del título y
         domicilio (RIS art. 29), alergias, diagnóstico y «Surtir» bajan de línea; si la receta no cabe en una hoja, sigue
         en otra con el mismo encabezado, paciente, folio y firma. La regla de firma (Decisión 1) no cambia. */
      const RX_PDF_FORMATOS = ["carta", "media", "dos"];
      function pdfFormato() {
        try { const v = localStorage.getItem(RK("pdf_formato")); return RX_PDF_FORMATOS.includes(v) ? v : "carta"; } catch (_) { return "carta"; }
      }
      function rxPdfSpec(fmt) {
        if (fmt === "media" || fmt === "dos") {
          return {
            W: 612, H: 396, L: 36, R: 576, logoTop: 18, logoMax: 40, nameY: 31, nameSize: 13,
            infoGap: 11.5, infoSize: 8.5, infoLh: 10, infoMax: 3, l3Gap: 10.5, sepGap: 9.5, sepSize: 7,
            ruleMin: 0, ruleGap: 6, ruleW: 1.4, titleGap: 14, titleSize: 9.5,
            pxGap: 15, pxSize: 9, pxLh: 11.5, pxWrapLh: 10.5, pxMax: 2, pxRuleMin: 0, pxRuleGap: 7, signosEnDx: true,
            rxGap: 16, rxSize: 16, itemsGap: 14,
            itSize: 9.5, itLh: 11, bodySize: 9, bodyLh: 10.5, itAfter: 13, abSize: 8, abAfter: 12,
            indLblSize: 8.5, indLblAfter: 11, indSize: 8.5, indLh: 10,
            bodyBottom: 300, contY: 318,
            sigY: 350, sigW: 112, sigH: 38, selloW: 64, selloH: 44, sigHalf: 80, sigLblSize: 8.5, sigLblGap: 11,
            footY: 380, footSize: 7, marca: 180, marcaDy: 10
          };
        }
        return {
          W: 612, H: 792, L: 44, R: 568, logoTop: 36, logoMax: 52, nameY: 50, nameSize: 15,
          infoGap: 16, infoSize: 9.5, infoLh: 12, infoMax: 4, l3Gap: 14, sepGap: 12, sepSize: 8,
          ruleMin: 100, ruleGap: 8, ruleW: 1.8, titleGap: 18, titleSize: 10.5,
          pxGap: 22, pxSize: 10, pxLh: 16, pxWrapLh: 12, pxMax: 3, pxRuleMin: 198, pxRuleGap: 10, signosEnDx: false,
          rxGap: 24, rxSize: 22, itemsGap: 24,
          itSize: 10.5, itLh: 13, bodySize: 10, bodyLh: 12, itAfter: 20, abSize: 9, abAfter: 16,
          indLblSize: 9.5, indLblAfter: 13, indSize: 9.5, indLh: 11,
          bodyBottom: 640, contY: 660,
          sigY: 700, sigW: 140, sigH: 48, selloW: 84, selloH: 58, sigHalf: 95, sigLblSize: 9.5, sigLblGap: 14,
          footY: 756, footSize: 8, marca: 280, marcaDy: 20
        };
      }
      function rxImgOk(doc, data) {
        if (!data) return false;
        try { if (typeof doc.getImageProperties === "function") doc.getImageProperties(data); return true; } catch (_) { return false; }
      }
      // Encabezado de cada hoja del grupo: médico (sin recortes), título con folio y fecha, paciente y «Rx».
      function rxPdfHead(doc, rec, gr, S, vis, accent) {
        const ops = [], m = rec.medico || {}, p = rec.paciente || {}, L = S.L, R = S.R;
        const txt = (s, y, size, style, color, x, align) => ops.push({ t: "text", s, y, size, style, color, x: x == null ? L : x, align });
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
        y = rule1 + S.titleGap;
        doc.setFont("helvetica", "bold"); doc.setFontSize(S.titleSize);
        const folioTxt = pdfSafe("Folio: " + rec.folio + "   Fecha: " + rec.fecha);
        const titulo = doc.splitTextToSize(pdfSafe(gr.title), Math.max(140, R - L - doc.getTextWidth(folioTxt) - 14));
        txt(folioTxt, y, S.titleSize, "bold", accent, R, "right");
        titulo.forEach((ln, i) => { if (i) y += S.titleSize + 2; txt(ln, y, S.titleSize, "bold", accent); });
        y += S.pxGap;
        const negro = [25, 25, 25];
        const campo = (s, width) => wrap(s, width, "normal", S.pxSize).slice(0, S.pxMax).forEach((ln, i) => { if (i) y += S.pxWrapLh; txt(ln, y, S.pxSize, "normal", negro); });
        const bio = pdfSafe([p.edad ? p.edad + " años" : "", p.sexo, p.peso ? p.peso + " kg" : "", p.talla ? p.talla + " cm" : ""].filter(Boolean).join(" · "));
        doc.setFont("helvetica", "normal"); doc.setFontSize(S.pxSize);
        const bioW = bio ? doc.getTextWidth(bio) + 14 : 0;
        if (bio) txt(bio, y, S.pxSize, "normal", negro, R, "right");
        campo("Paciente: " + (p.nombreCompleto || ""), R - L - bioW);
        y += S.pxLh; campo("Alergias: " + (p.alergias || ""), R - L);
        const sg = [rec.signos && rec.signos.ta ? "TA " + rec.signos.ta : "", rec.signos && rec.signos.fc ? "FC " + rec.signos.fc : "", rec.signos && rec.signos.temp ? "Temp " + rec.signos.temp + " °C" : ""].filter(Boolean).join(" | ");
        const sgTxt = sg ? pdfSafe("Signos: " + sg) : "";
        const dxTxt = pdfSafe("Diagnóstico: " + (rec.diagnostico || "") + (rec.cie10 ? " (" + rec.cie10 + ")" : ""));
        y += S.pxLh;
        doc.setFont("helvetica", "normal"); doc.setFontSize(S.pxSize);
        const sgEnDx = !!sgTxt && S.signosEnDx && doc.getTextWidth(dxTxt) + doc.getTextWidth(sgTxt) + 14 <= R - L;
        if (sgEnDx) txt(sgTxt, y, S.pxSize, "normal", negro, R, "right");
        campo(dxTxt, R - L);
        if (sgTxt && !sgEnDx) { y += S.pxLh; campo(sgTxt, R - L); }
        const rule2 = Math.max(S.pxRuleMin, y + S.pxRuleGap);
        ops.push({ t: "line", color: [190, 190, 190], w: 0.7, x1: L, y1: rule2, x2: R, y2: rule2 });
        y = rule2 + S.rxGap;
        ops.push({ t: "text", s: "Rx", y, size: S.rxSize, font: "times", style: "bold", color: accent, x: L });
        return { ops, bodyTop: y + S.itemsGap };
      }
      // Cuerpo en bloques que no se parten (cada medicamento completo; indicaciones con al menos 2 renglones).
      function rxPdfBody(doc, rec, gr, S) {
        const L = S.L, R = S.R, blocks = [], tinta = [20, 20, 20];
        const lines = (s, width, style, size) => { doc.setFont("helvetica", style); doc.setFontSize(size); return doc.splitTextToSize(pdfSafe(s), width); };
        gr.items.forEach((it, idx) => {
          const b = [];
          lines(`${idx + 1}. ${String(it.gen || "").toUpperCase()} — ${it.pres}${it.libre ? " (sin verificación de alertas)" : ""}`, R - L, "bold", S.itSize)
            .forEach((s) => b.push({ s, x: L, size: S.itSize, style: "bold", color: tinta, h: S.itLh }));
          lines(`${it.dosis} · Vía ${it.via} · cada ${it.freqH} h por ${it.dias} día(s).${it.ind ? " " + it.ind : ""}`, R - L - 12, "normal", S.bodySize)
            .forEach((s) => b.push({ s, x: L + 12, size: S.bodySize, style: "normal", color: tinta, h: S.bodyLh }));
          const surt = lines(`Surtir: ${it.cant}${it.cantUnidad ? " " + it.cantUnidad : ""} (${it.cantLetra || numeroEnLetras(it.cant)})${gr.tipo === "controlada" ? " · " + surtidoControladoTxt(gr.frac) : ""}`, R - L - 12, "bold", S.bodySize);
          surt.forEach((s, i) => b.push({ s, x: L + 12, size: S.bodySize, style: "bold", color: tinta, h: i === surt.length - 1 ? S.itAfter : S.bodyLh }));
          blocks.push({ lines: b, keep: b.length });
        });
        if (gr.hasAb) {
          const ab = lines("AVISO: La farmacia deberá retener esta receta de antibiótico al concluir el surtido.", R - L, "bold", S.abSize);
          blocks.push({ lines: ab.map((s, i) => ({ s, x: L, size: S.abSize, style: "bold", color: [150, 35, 35], h: i === ab.length - 1 ? S.abAfter : S.abSize + 2 })), keep: ab.length });
        }
        if (rec.indicaciones && gr.tipo === "ordinaria") {
          const b = [{ s: "Indicaciones generales y signos de alarma:", x: L, size: S.indLblSize, style: "bold", color: [25, 25, 25], h: S.indLblAfter }];
          doc.setFont("helvetica", "normal"); doc.setFontSize(S.indSize);
          pdfLines(doc, rec.indicaciones, R - L).forEach((s) => b.push({ s, x: L, size: S.indSize, style: "normal", color: [25, 25, 25], h: S.indLh }));
          blocks.push({ lines: b, keep: Math.min(3, b.length), contLabel: Object.assign({}, b[0], { s: "Indicaciones generales y signos de alarma (continuación):" }) });
        }
        return blocks;
      }
      function rxPdfPaginar(blocks, S, bodyTop) {
        const pages = [[]];
        let y = bodyTop;
        blocks.forEach((blk) => {
          const need = blk.lines.slice(0, blk.keep).reduce((a, l, i, arr) => a + (i < arr.length - 1 ? l.h : 0), 0);
          if (y > bodyTop && y + need > S.bodyBottom) { pages.push([]); y = bodyTop; }
          blk.lines.forEach((ln, li) => {
            if (y > S.bodyBottom) {
              pages.push([]); y = bodyTop;
              if (li > 0 && blk.contLabel) { pages[pages.length - 1].push(Object.assign({ t: "text", y }, blk.contLabel)); y += blk.contLabel.h; }
            }
            pages[pages.length - 1].push(Object.assign({ t: "text", y }, ln));
            y += ln.h;
          });
        });
        return pages;
      }
      function rxPdfDibujar(doc, ops, oy) {
        ops.forEach((o) => {
          if (o.t === "img") { try { doc.addImage(o.data, o.fmt, o.x, o.y + oy, o.w, o.h); } catch (_) {} return; }
          if (o.t === "line") { doc.setDrawColor(...o.color); doc.setLineWidth(o.w); doc.line(o.x1, o.y1 + oy, o.x2, o.y2 + oy); return; }
          if (o.s == null || o.s === "") return;
          doc.setFont(o.font || "helvetica", o.style || "normal"); doc.setFontSize(o.size); doc.setTextColor(...(o.color || [25, 25, 25]));
          if (o.align) doc.text(o.s, o.x, o.y + oy, { align: o.align }); else doc.text(o.s, o.x, o.y + oy);
        });
      }

      function buildRecetaPdfDoc(rec, sigDataUrl, membreteId, imgs, formato) {
        const jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) throw new Error("jsPDF no disponible offline.");
        const fmt = RX_PDF_FORMATOS.includes(formato) ? formato : pdfFormato();
        const S = rxPdfSpec(fmt);
        const media = fmt === "media";
        const accent = (MEMBRETES[membreteId] || MEMBRETES.marino).rgb;
        const vis = imgs && typeof imgs === "object" ? imgs : {};
        const doc = media
          ? new jsPDF({ unit: "pt", format: [612, 396], orientation: "landscape" })
          : new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });
        doc.setProperties({ title: "Receta " + rec.folio, creator: "Resident Assist Recetario v" + VERSION });

        // 1) Acomodo: cada grupo (ordinaria y cada controlado) ocupa una o más hojas con su encabezado completo.
        const hojas = [];
        classifyRecetaSheets(rec).forEach((gr) => {
          const head = rxPdfHead(doc, rec, gr, S, vis, accent);
          const pags = rxPdfPaginar(rxPdfBody(doc, rec, gr, S), S, head.bodyTop);
          pags.forEach((body, k) => hojas.push({ gr, head: head.ops, body, sigue: k < pags.length - 1 }));
        });
        const marcaOk = rxImgOk(doc, vis.marca), selloOk = rxImgOk(doc, vis.sello);
        const copias = fmt === "dos" ? [false, true] : [false];

        // 2) Dibujo: en «2 por hoja» la misma hoja va arriba (original) y abajo (copia sin firma ni sello).
        hojas.forEach((h, n) => {
          if (n > 0) { if (media) doc.addPage([612, 396], "landscape"); else doc.addPage("letter", "portrait"); }
          copias.forEach((copia, c) => {
            const ops = [];
            if (marcaOk) {
              const mb = fitBox(dataUrlAspect(vis.marca), S.marca, S.marca);
              ops.push({ t: "img", data: vis.marca, fmt: pdfImgFmt(vis.marca), x: (S.W - mb.w) / 2, y: (S.H - mb.h) / 2 + S.marcaDy, w: mb.w, h: mb.h });
            }
            // Firma (Decisión 1: estampada solo ordinarias; controlados II/III y antibióticos -> firma autógrafa)
            const estampa = !copia && h.gr.stampAllowed && !!sigDataUrl;
            const pie = [];
            if (estampa) pie.push({ t: "img", data: sigDataUrl, fmt: "PNG", x: S.W / 2 - S.sigW / 2, y: S.sigY - S.sigH - 6, w: S.sigW, h: S.sigH });
            if (!copia && selloOk) {
              const sb = fitBox(dataUrlAspect(vis.sello), S.selloW, S.selloH);
              pie.push({ t: "img", data: vis.sello, fmt: pdfImgFmt(vis.sello), x: S.R - sb.w, y: S.sigY - sb.h + 4, w: sb.w, h: sb.h });
            }
            pie.push({ t: "line", color: accent, w: 0.9, x1: S.W / 2 - S.sigHalf, y1: S.sigY, x2: S.W / 2 + S.sigHalf, y2: S.sigY });
            const firmaLbl = copia ? "Copia sin firma: la firma autógrafa va en el original" : (estampa ? "Firma del Médico" : "Firma autógrafa del Médico");
            pie.push({ t: "text", s: pdfSafe(firmaLbl), x: S.W / 2, y: S.sigY + S.sigLblGap, size: S.sigLblSize, color: accent, align: "center" });
            if (h.sigue) pie.push({ t: "text", s: "Continúa en la hoja siguiente.", x: S.L, y: S.contY, size: S.footSize + 0.5, style: "italic", color: [110, 110, 110] });
            pie.push({ t: "text", s: pdfSafe(`Página ${n + 1} de ${hojas.length} · Art. 29–30 RIS`), x: S.R, y: S.footY, size: S.footSize, color: [110, 110, 110], align: "right" });
            if (fmt === "dos") pie.push({ t: "text", s: copia ? "COPIA - NO VÁLIDA PARA SURTIR" : "ORIGINAL", x: S.L, y: S.footY, size: S.footSize, style: "bold", color: copia ? [150, 35, 35] : accent });
            rxPdfDibujar(doc, ops.concat(h.head, h.body, pie), c * S.H);
          });
          if (fmt === "dos") {
            doc.setDrawColor(150, 150, 150); doc.setLineWidth(0.5);
            for (let x = 18; x < 594; x += 9) { if (x + 5 < 270 || x > 342) doc.line(x, 396, Math.min(x + 5, 594), 396); }
            doc.setFont("helvetica", "normal"); doc.setFontSize(6.5); doc.setTextColor(130, 130, 130);
            doc.text("cortar aquí", 306, 398.5, { align: "center" });
          }
        });
        return doc;
      }

'''

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.41</span></h1>', '<h1>Recetario <span class="spec-pill">v1.42</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (149 pruebas)", "Autodiagnóstico determinístico (150 pruebas)", 1)

ini = "      function buildRecetaPdfDoc(rec, sigDataUrl, membreteId, imgs) {\n"
fin = "      function buildPrintHtml(rec, sigDataUrl, imgs) {\n"
assert d.txt.count(ini) == 1 and d.txt.count(fin) == 1, "marcadores de buildRecetaPdfDoc"
i = d.txt.index(ini)
j = d.txt.index(fin)
viejo = d.txt[i:j]
for marca in ('const W = 612, H = 792, L = 44, R = 568;', 'const sigY = 700;', 'Página ${gi + 1} de ${groups.length} · Art. 29–30 RIS', 'return doc;\n      }\n'):
    assert marca in viejo, "no se encontró en el bloque viejo: " + marca
d.txt = d.txt[:i] + NUEVO + d.txt[j:]

d.rep('''        <div>
          <label class="mini-label" for="p-pdf-entrega">Al generar un PDF en el teléfono</label>''', '''        <div>
          <label class="mini-label" for="p-pdf-formato">Tamaño de la receta</label>
          <select id="p-pdf-formato">
            <option value="carta">Carta vertical (como siempre)</option>
            <option value="media">Media carta horizontal</option>
            <option value="dos">2 por hoja: original y copia en una hoja carta</option>
          </select>
          <p class="muted" style="margin:4px 0 0;font-size:12px">En «2 por hoja», la copia sale sin firma ni sello y dice «no válida para surtir».</p>
        </div>
        <div>
          <label class="mini-label" for="p-pdf-entrega">Al generar un PDF en el teléfono</label>''', 1)

d.rep('''        $("p-pdf-entrega").value = pdfEntrega(); /* v1.39 */''', '''        $("p-pdf-entrega").value = pdfEntrega(); /* v1.39 */
        $("p-pdf-formato").value = pdfFormato(); /* v1.42 */''', 1)
d.rep('''          safeSet(RK("pdf_entrega"), $("p-pdf-entrega").value === "descargar" ? "descargar" : "compartir"); /* v1.39 */''', '''          safeSet(RK("pdf_entrega"), $("p-pdf-entrega").value === "descargar" ? "descargar" : "compartir"); /* v1.39 */
          safeSet(RK("pdf_formato"), RX_PDF_FORMATOS.includes($("p-pdf-formato").value) ? $("p-pdf-formato").value : "carta"); /* v1.42 */''', 1)

d.rep('          get "buildRecetaPdfDoc"() { return buildRecetaPdfDoc; },', '''          get "buildRecetaPdfDoc"() { return buildRecetaPdfDoc; },
          get "pdfFormato"() { return pdfFormato; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("150. v1.42 Tamaño de la receta: Carta, Media carta horizontal y 2 por hoja (copia sin firma); encabezado sin recortes", () => {
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const rec = buildRecetaRecord({
            folioNum: 9, px,
            medico: { nombre: "Dr. Uno", tituloProf: "Médico Cirujano", especialidad: "Medicina Familiar", cedula: "12345678", cedulaEsp: "87654321",
              titulo: "Universidad Autonoma de Prueba con un Nombre Muy Largo para Forzar Otra Linea FINAL_INSTITUCION", domicilio: "Calle 1", unidad: "Consultorio" },
            diagnostico: "Dolor agudo",
            items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false }]
          });
          const sig = exportSignatureDataUrl(sigCanvas);
          const carta = buildRecetaPdfDoc(rec, sig, "marino", null, "carta");
          const media = buildRecetaPdfDoc(rec, sig, "marino", null, "media");
          const dos = buildRecetaPdfDoc(rec, sig, "marino", null, "dos");
          const tam = (x) => Math.round(x.internal.pageSize.getWidth()) + "x" + Math.round(x.internal.pageSize.getHeight());
          const raw = (x) => x.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          const rd = raw(dos);
          const k = RK("pdf_formato"), prev = localStorage.getItem(k);
          let porDefecto = false, raro = false, elegido = false;
          try {
            localStorage.removeItem(k); porDefecto = pdfFormato() === "carta";
            localStorage.setItem(k, "otra"); raro = pdfFormato() === "carta";
            localStorage.setItem(k, "media"); elegido = pdfFormato() === "media" && Math.round(buildRecetaPdfDoc(rec, null, "marino").internal.pageSize.getHeight()) === 396;
          } finally { if (prev === null) localStorage.removeItem(k); else localStorage.setItem(k, prev); }
          return tam(carta) === "612x792" && tam(media) === "612x396" && tam(dos) === "612x792" &&
            carta.getNumberOfPages() === 1 && media.getNumberOfPages() === 1 && dos.getNumberOfPages() === 1 &&
            /FINAL_INSTITUCION/.test(raw(carta)) && /FINAL_INSTITUCION/.test(raw(media)) &&
            /ORIGINAL/.test(rd) && /NO V.LIDA PARA SURTIR/.test(rd) && /Copia sin firma/.test(rd) && (rd.match(/PARACETAMOL/g) || []).length === 2 &&
            (rd.match(/\sDo\b/g) || []).length === 1 && (raw(carta).match(/\sDo\b/g) || []).length === 1 &&
            porDefecto && raro && elegido && !!document.getElementById("p-pdf-formato");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.41", "Recetario v1.42", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.41";', 'const CACHE_NAME = "receta-assist-v1.42";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.41"', 'version: "v1.42"', 1).replace('"149 pruebas"', '"150 pruebas"', 1)
assert nb != blk and 'v1.42' in nb and '150 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.41'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.41'", "'receta-assist-v1.42'")
e.rep("Recetario v1.41: 65 plantillas", "Recetario v1.42: 65 plantillas", 1)
e.rep("y 149/149 pruebas (Consultorio Lite", "y 150/150 pruebas (Consultorio Lite", 1)
e.rep("/149\\/149 pruebas aprobadas/", "/150\\/150 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.41 | 149 |", "| receta | Recetario | v1.42 | 150 |", 1)
c.rep("cita con «Pasar a consulta», «Cobrar» y recordatorio por WhatsApp [solo fecha, hora y lugar] +", "cita con «Pasar a consulta», «Cobrar» y recordatorio por WhatsApp [solo fecha, hora y lugar] + tamaño de la receta en Perfil [Carta, Media carta horizontal o 2 por hoja con copia sin firma; `ra_v1_receta_pdf_formato`; encabezado sin recortes y hojas de continuación] +", 1)
c.save()
