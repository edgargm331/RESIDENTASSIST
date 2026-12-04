#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.1: logo, sello y marca de agua cifrados en bóveda (ra_v1_receta_imgs, <= 60 KB c/u)
y renderizados en PDF (jsPDF) e impresión HTML, manteniendo Decisión 1 intacta.
Actualiza sw.js, Hub (index.html), docs y pruebas/e2e_ra.cjs.
Pruebas: 34 -> 39.
Uso: patch_receta_v1.1.py <repo residentassist>
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:100]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


d = Doc("apps/receta/index.html")
rep = d.rep

# 1. Versión y contador de pruebas (34 -> 39)
rep("/* Recetario v1.0 · Tema Base44 (Resident Assist, 100 % offline, sin IA) */",
    "/* Recetario v1.1 · Tema Base44 (Resident Assist, 100 % offline, sin IA) */")
rep('<h1>Recetario <span class="spec-pill">v1.0</span></h1>',
    '<h1>Recetario <span class="spec-pill">v1.1</span></h1>')
rep("<h3>Autodiagnóstico determinístico (34 pruebas)</h3>",
    "<h3>Autodiagnóstico determinístico (39 pruebas)</h3>")
rep('Ejecutar pruebas (34)</button>', 'Ejecutar pruebas (39)</button>')
rep('const VERSION = "1.0.0";', 'const VERSION = "1.1.0";')
rep("const MAX_SIG_BYTES = 40 * 1024;",
    "const MAX_SIG_BYTES = 40 * 1024;\n      const MAX_IMG_BYTES = 60 * 1024;")

# 2. CSS de identidad visual (logo, sello, marca de agua)
rep("""    .print-sheet { display: none; }""", """    .img-slot {
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      padding: 10px 12px; border-radius: 14px; background: var(--inset); border: 1px solid var(--line);
    }
    .img-row { display: flex; align-items: center; gap: 10px; min-width: 0; }
    .img-thumb {
      width: 52px; height: 42px; border-radius: 9px; object-fit: contain;
      background: #ffffff; border: 1px solid var(--line-2); flex: none; padding: 2px;
    }
    .img-file-lbl { position: relative; overflow: hidden; cursor: pointer; }
    .img-file-lbl input[type="file"] { position: absolute; inset: 0; opacity: 0; cursor: pointer; }
    .print-sheet { display: none; }""")

# 3. Tarjeta de identidad visual en #tab-perfil (logo, sello, marca de agua)
rep("""      <div class="card">
        <div class="sec-head">
          <h3>Autodiagnóstico determinístico (39 pruebas)</h3>""",
    """      <div class="card">
        <div class="sec-head">
          <h3>Identidad visual del PDF (cifrada en bóveda · máx. 60 KB c/u)</h3>
          <span class="badge">Logo · Sello · Marca</span>
        </div>
        <p class="muted">Se guardan cifrados en tu dispositivo (nunca en claro ni bajo <code>med_</code>). La marca de agua va al fondo; el sello va junto a la firma.</p>
        <div class="img-slot">
          <div class="img-row">
            <img id="img-logo-prev" class="img-thumb hidden" alt="Logo del consultorio" />
            <div><strong>Logo del encabezado</strong><br /><span class="badge" id="img-logo-badge">Sin imagen</span></div>
          </div>
          <div class="btn-row">
            <label class="btn btn-secondary btn-sm img-file-lbl">Subir logo<input type="file" id="img-logo-file" accept="image/png,image/jpeg,image/webp,image/svg+xml" /></label>
            <button type="button" class="btn btn-danger btn-sm hidden" id="btn-img-logo-del">Quitar</button>
          </div>
        </div>
        <div class="img-slot">
          <div class="img-row">
            <img id="img-sello-prev" class="img-thumb hidden" alt="Sello médico" />
            <div><strong>Sello profesional</strong><br /><span class="badge" id="img-sello-badge">Sin imagen</span></div>
          </div>
          <div class="btn-row">
            <label class="btn btn-secondary btn-sm img-file-lbl">Subir sello<input type="file" id="img-sello-file" accept="image/png,image/jpeg,image/webp,image/svg+xml" /></label>
            <button type="button" class="btn btn-danger btn-sm hidden" id="btn-img-sello-del">Quitar</button>
          </div>
        </div>
        <div class="img-slot">
          <div class="img-row">
            <img id="img-marca-prev" class="img-thumb hidden" alt="Marca de agua" />
            <div><strong>Marca de agua (fondo tenue)</strong><br /><span class="badge" id="img-marca-badge">Sin imagen</span></div>
          </div>
          <div class="btn-row">
            <label class="btn btn-secondary btn-sm img-file-lbl">Subir marca<input type="file" id="img-marca-file" accept="image/png,image/jpeg,image/webp,image/svg+xml" /></label>
            <button type="button" class="btn btn-danger btn-sm hidden" id="btn-img-marca-del">Quitar</button>
          </div>
        </div>
      </div>

      <div class="card">
        <div class="sec-head">
          <h3>Autodiagnóstico determinístico (39 pruebas)</h3>""")

# 4. Estado en RAM y cifrado/descifrado de ra_v1_receta_imgs
rep("let stateFirma = null; // dataUrl <= 40 KB solo en RAM mientras está desbloqueada",
    "let stateFirma = null; // dataUrl <= 40 KB solo en RAM mientras está desbloqueada\n      let stateImgs = { logo: null, sello: null, marca: null }; // <= 60 KB c/u solo en RAM")

rep("""        let wrapPass, wrapRec, dek, encPx, encRx, encSig;
        try {
          wrapPass = await wrapDekWithSecret(rawDek, pass, vId, iter);
          wrapRec = await wrapDekWithSecret(rawDek, recRaw, vId, iter);
          dek = await importNonExtractableDek(rawDek);
          encPx = await encryptSection("pacientes", [], dek, vId);
          encRx = await encryptSection("recetas", { nextFolio: 1, items: [] }, dek, vId);
          encSig = await encryptSection("firma", null, dek, vId);
        } finally {
          rawDek.fill(0);
        }
        const meta = { v: 1, vaultId: vId, iter, wrapPass, wrapRec };
        const snap = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma")].map((k) => [k, localStorage.getItem(k)]);
        try {
          safeSet(RK("boveda"), JSON.stringify(meta));
          safeSet(RK("pacientes"), encPx);
          safeSet(RK("recetas"), encRx);
          safeSet(RK("firma"), encSig);
        } catch (err) {
          snap.forEach(([k, v]) => { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (_) {} });
          throw err;
        }
        vaultDek = dek;
        vaultId = vId;
        statePacientes = [];
        stateRecetas = { nextFolio: 1, items: [] };
        stateFirma = null;""",
    """        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs;
        try {
          wrapPass = await wrapDekWithSecret(rawDek, pass, vId, iter);
          wrapRec = await wrapDekWithSecret(rawDek, recRaw, vId, iter);
          dek = await importNonExtractableDek(rawDek);
          encPx = await encryptSection("pacientes", [], dek, vId);
          encRx = await encryptSection("recetas", { nextFolio: 1, items: [] }, dek, vId);
          encSig = await encryptSection("firma", null, dek, vId);
          encImgs = await encryptSection("imgs", { logo: null, sello: null, marca: null }, dek, vId);
        } finally {
          rawDek.fill(0);
        }
        const meta = { v: 1, vaultId: vId, iter, wrapPass, wrapRec };
        const snap = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")].map((k) => [k, localStorage.getItem(k)]);
        try {
          safeSet(RK("boveda"), JSON.stringify(meta));
          safeSet(RK("pacientes"), encPx);
          safeSet(RK("recetas"), encRx);
          safeSet(RK("firma"), encSig);
          safeSet(RK("imgs"), encImgs);
        } catch (err) {
          snap.forEach(([k, v]) => { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (_) {} });
          throw err;
        }
        vaultDek = dek;
        vaultId = vId;
        statePacientes = [];
        stateRecetas = { nextFolio: 1, items: [] };
        stateFirma = null;
        stateImgs = { logo: null, sello: null, marca: null };""")

rep("""        const px = await decryptSection("pacientes", localStorage.getItem(RK("pacientes")), dek, meta.vaultId, []);
        const rx = await decryptSection("recetas", localStorage.getItem(RK("recetas")), dek, meta.vaultId, { nextFolio: 1, items: [] });
        const sig = await decryptSection("firma", localStorage.getItem(RK("firma")), dek, meta.vaultId, null);
        vaultDek = dek;
        vaultId = meta.vaultId;
        statePacientes = Array.isArray(px) ? px : [];
        stateRecetas = rx && typeof rx === "object" ? { nextFolio: Number(rx.nextFolio) || 1, items: Array.isArray(rx.items) ? rx.items : [] } : { nextFolio: 1, items: [] };
        stateFirma = typeof sig === "string" ? sig : null;""",
    """        const px = await decryptSection("pacientes", localStorage.getItem(RK("pacientes")), dek, meta.vaultId, []);
        const rx = await decryptSection("recetas", localStorage.getItem(RK("recetas")), dek, meta.vaultId, { nextFolio: 1, items: [] });
        const sig = await decryptSection("firma", localStorage.getItem(RK("firma")), dek, meta.vaultId, null);
        const imgs = await decryptSection("imgs", localStorage.getItem(RK("imgs")), dek, meta.vaultId, { logo: null, sello: null, marca: null });
        vaultDek = dek;
        vaultId = meta.vaultId;
        statePacientes = Array.isArray(px) ? px : [];
        stateRecetas = rx && typeof rx === "object" ? { nextFolio: Number(rx.nextFolio) || 1, items: Array.isArray(rx.items) ? rx.items : [] } : { nextFolio: 1, items: [] };
        stateFirma = typeof sig === "string" ? sig : null;
        stateImgs = {
          logo: imgs && typeof imgs.logo === "string" ? imgs.logo : null,
          sello: imgs && typeof imgs.sello === "string" ? imgs.sello : null,
          marca: imgs && typeof imgs.marca === "string" ? imgs.marca : null
        };""")

rep("""        stateFirma = null;
        activePxId = null;""",
    """        stateFirma = null;
        stateImgs = { logo: null, sello: null, marca: null };
        activePxId = null;""")

# 5. PDF e impresión con logo, sello y marca de agua
rep("""      function buildRecetaPdfDoc(rec, sigDataUrl, membreteId) {
        const jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) throw new Error("jsPDF no disponible offline.");
        const accent = (MEMBRETES[membreteId] || MEMBRETES.marino).rgb;
        const doc = new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });
        doc.setProperties({ title: "Receta " + rec.folio, creator: "Resident Assist Recetario v" + VERSION });

        const groups = classifyRecetaSheets(rec);
        groups.forEach((gr, gi) => {
          if (gi > 0) doc.addPage("letter", "portrait");
          const W = 612, H = 792, L = 44, R = 568;
          // Encabezado médico
          doc.setTextColor(...accent);
          doc.setFont("helvetica", "bold"); doc.setFontSize(15);
          doc.text(pdfSafe(rec.medico.nombre), L, 50);
          doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(60, 60, 60);
          const l2 = [rec.medico.tituloProf, rec.medico.especialidad, rec.medico.cedula ? "Céd. Prof. " + rec.medico.cedula : "", rec.medico.cedulaEsp ? "Céd. Esp. " + rec.medico.cedulaEsp : "", rec.medico.titulo].filter(Boolean).join(" · ");
          if (l2) doc.text(pdfSafe(doc.splitTextToSize(l2, R - L)[0]), L, 66);
          const l3 = [rec.medico.unidad, rec.medico.domicilio, rec.medico.tel ? "Tel. " + rec.medico.tel : ""].filter(Boolean).join(" · ");
          if (l3) doc.text(pdfSafe(doc.splitTextToSize(l3, R - L)[0]), L, 80);
          if (rec.medico.sepRevisadaEl) {
            doc.setFontSize(8); doc.setTextColor(100, 100, 100);
            doc.text(pdfSafe("Cédula consultada en SEP el " + rec.medico.sepRevisadaEl), L, 92);
          }""",
    """      function pdfImgFmt(dataUrl) {
        return /^data:image\\/png/i.test(String(dataUrl || "")) ? "PNG" : "JPEG";
      }
      function dataUrlAspect(dataUrl) {
        try {
          const m = /^data:image\\/(png|jpe?g);base64,([A-Za-z0-9+/=]+)$/i.exec(String(dataUrl || ""));
          if (!m) return 1;
          const bin = atob(m[2].slice(0, 8192));
          if (m[1].toLowerCase() === "png" && bin.length >= 24) {
            const w = ((bin.charCodeAt(16) << 24) | (bin.charCodeAt(17) << 16) | (bin.charCodeAt(18) << 8) | bin.charCodeAt(19)) >>> 0;
            const h = ((bin.charCodeAt(20) << 24) | (bin.charCodeAt(21) << 16) | (bin.charCodeAt(22) << 8) | bin.charCodeAt(23)) >>> 0;
            if (w > 0 && h > 0) return w / h;
          } else {
            let i = 2;
            while (i + 9 < bin.length) {
              if (bin.charCodeAt(i) !== 0xff) { i++; continue; }
              const mk = bin.charCodeAt(i + 1);
              if (mk >= 0xc0 && mk <= 0xc3) {
                const h = (bin.charCodeAt(i + 5) << 8) | bin.charCodeAt(i + 6);
                const w = (bin.charCodeAt(i + 7) << 8) | bin.charCodeAt(i + 8);
                if (w > 0 && h > 0) return w / h;
                break;
              }
              if (mk === 0xd8 || mk === 0xd9 || (mk >= 0xd0 && mk <= 0xd7)) { i += 2; continue; }
              const segLen = (bin.charCodeAt(i + 2) << 8) | bin.charCodeAt(i + 3);
              if (segLen < 2) break;
              i += 2 + segLen;
            }
          }
        } catch (_) {}
        return 1;
      }
      function fitBox(aspect, maxW, maxH) {
        const a = aspect > 0 ? aspect : 1;
        let w = maxW, h = maxW / a;
        if (h > maxH) { h = maxH; w = maxH * a; }
        return { w, h };
      }

      function buildRecetaPdfDoc(rec, sigDataUrl, membreteId, imgs) {
        const jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) throw new Error("jsPDF no disponible offline.");
        const accent = (MEMBRETES[membreteId] || MEMBRETES.marino).rgb;
        const vis = imgs && typeof imgs === "object" ? imgs : {};
        const doc = new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });
        doc.setProperties({ title: "Receta " + rec.folio, creator: "Resident Assist Recetario v" + VERSION });

        const groups = classifyRecetaSheets(rec);
        groups.forEach((gr, gi) => {
          if (gi > 0) doc.addPage("letter", "portrait");
          const W = 612, H = 792, L = 44, R = 568;
          // Marca de agua al fondo (pre-atenuada al 14 % al optimizar)
          if (vis.marca) {
            try {
              const mb = fitBox(dataUrlAspect(vis.marca), 280, 280);
              doc.addImage(vis.marca, pdfImgFmt(vis.marca), (W - mb.w) / 2, (H - mb.h) / 2 + 20, mb.w, mb.h);
            } catch (_) {}
          }
          // Logo en encabezado
          let textX = L;
          if (vis.logo) {
            try {
              const lb = fitBox(dataUrlAspect(vis.logo), 52, 52);
              doc.addImage(vis.logo, pdfImgFmt(vis.logo), L, 36 + (52 - lb.h) / 2, lb.w, lb.h);
              textX = L + Math.ceil(lb.w) + 12;
            } catch (_) {}
          }
          // Encabezado médico
          doc.setTextColor(...accent);
          doc.setFont("helvetica", "bold"); doc.setFontSize(15);
          doc.text(pdfSafe(doc.splitTextToSize(rec.medico.nombre, R - textX)[0]), textX, 50);
          doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(60, 60, 60);
          const l2 = [rec.medico.tituloProf, rec.medico.especialidad, rec.medico.cedula ? "Céd. Prof. " + rec.medico.cedula : "", rec.medico.cedulaEsp ? "Céd. Esp. " + rec.medico.cedulaEsp : "", rec.medico.titulo].filter(Boolean).join(" · ");
          if (l2) doc.text(pdfSafe(doc.splitTextToSize(l2, R - textX)[0]), textX, 66);
          const l3 = [rec.medico.unidad, rec.medico.domicilio, rec.medico.tel ? "Tel. " + rec.medico.tel : ""].filter(Boolean).join(" · ");
          if (l3) doc.text(pdfSafe(doc.splitTextToSize(l3, R - textX)[0]), textX, 80);
          if (rec.medico.sepRevisadaEl) {
            doc.setFontSize(8); doc.setTextColor(100, 100, 100);
            doc.text(pdfSafe("Cédula consultada en SEP el " + rec.medico.sepRevisadaEl), textX, 92);
          }""")

rep("""          doc.setDrawColor(...accent); doc.setLineWidth(0.9);
          doc.line(W / 2 - 95, sigY, W / 2 + 95, sigY);
          doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...accent);
          const firmaLbl = gr.stampAllowed && sigDataUrl ? "Firma del Médico" : "Firma autógrafa del Médico";
          doc.text(pdfSafe(firmaLbl), W / 2, sigY + 14, { align: "center" });
          doc.setFontSize(8); doc.setTextColor(110, 110, 110);
          doc.text(pdfSafe(`Página ${gi + 1} de ${groups.length} · Art. 29–30 RIS`), R, 756, { align: "right" });
        });
        return doc;
      }

      function buildPrintHtml(rec, sigDataUrl) {
        return classifyRecetaSheets(rec).map((gr, gi) => {
          const sigHtml = (gr.stampAllowed && sigDataUrl)
            ? `<img src="${esc(sigDataUrl)}" alt="Firma" style="max-height:58px;display:block;margin:0 auto 4px;" /><div>Firma del Médico</div>`
            : `<div style="height:44px"></div><div>Firma autógrafa del Médico</div>`;
          return `<div class="${gi > 0 ? "print-page-break" : ""}">
            <h3>${esc(gr.title)} · Folio ${esc(rec.folio)} · ${esc(rec.fecha)}</h3>
            <p><strong>Médico:</strong> ${esc(rec.medico.nombre)} · Céd. Prof. ${esc(rec.medico.cedula)} · ${esc(rec.medico.domicilio)}</p>
            <p><strong>Paciente:</strong> ${esc(rec.paciente.nombreCompleto)} · Alergias: ${esc(rec.paciente.alergias)} · <strong>Dx:</strong> ${esc(rec.diagnostico)}</p><hr/>
            ${gr.items.map((it, idx) => `<p><strong>${idx + 1}. ${esc(it.gen)}</strong> (${esc(it.pres)})<br/>${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · <strong>Surtir: ${esc(it.cant)} (${esc(it.cantLetra)})</strong></p>`).join("")}
            ${gr.hasAb ? `<p><strong>La farmacia retiene esta receta de antibiótico.</strong></p>` : ""}
            ${rec.indicaciones && gr.tipo === "ordinaria" ? `<p><strong>Indicaciones:</strong> ${esc(rec.indicaciones)}</p>` : ""}
            <div style="margin-top:42px;text-align:center;border-top:1px solid #222;width:240px;margin-left:auto;margin-right:auto;padding-top:4px">${sigHtml}</div>
          </div>`;
        }).join("");
      }""",
    """          if (vis.sello) {
            try {
              const sb = fitBox(dataUrlAspect(vis.sello), 84, 58);
              doc.addImage(vis.sello, pdfImgFmt(vis.sello), R - sb.w, sigY - sb.h + 4, sb.w, sb.h);
            } catch (_) {}
          }
          doc.setDrawColor(...accent); doc.setLineWidth(0.9);
          doc.line(W / 2 - 95, sigY, W / 2 + 95, sigY);
          doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setTextColor(...accent);
          const firmaLbl = gr.stampAllowed && sigDataUrl ? "Firma del Médico" : "Firma autógrafa del Médico";
          doc.text(pdfSafe(firmaLbl), W / 2, sigY + 14, { align: "center" });
          doc.setFontSize(8); doc.setTextColor(110, 110, 110);
          doc.text(pdfSafe(`Página ${gi + 1} de ${groups.length} · Art. 29–30 RIS`), R, 756, { align: "right" });
        });
        return doc;
      }

      function buildPrintHtml(rec, sigDataUrl, imgs) {
        const vis = imgs && typeof imgs === "object" ? imgs : {};
        return classifyRecetaSheets(rec).map((gr, gi) => {
          const marcaHtml = vis.marca ? `<img src="${esc(vis.marca)}" alt="" style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:280px;max-width:60%;z-index:0;pointer-events:none;" />` : "";
          const logoHtml = vis.logo ? `<img src="${esc(vis.logo)}" alt="Logo" style="max-height:56px;max-width:72px;object-fit:contain;" />` : "";
          const selloHtml = vis.sello ? `<img src="${esc(vis.sello)}" alt="Sello" style="max-height:64px;max-width:92px;object-fit:contain;margin-left:20px;" />` : "";
          const sigHtml = (gr.stampAllowed && sigDataUrl)
            ? `<img src="${esc(sigDataUrl)}" alt="Firma" style="max-height:58px;display:block;margin:0 auto 4px;" /><div>Firma del Médico</div>`
            : `<div style="height:44px"></div><div>Firma autógrafa del Médico</div>`;
          return `<div class="${gi > 0 ? "print-page-break" : ""}" style="position:relative;">
            ${marcaHtml}
            <div style="position:relative;z-index:1;">
              <div style="display:flex;align-items:center;gap:12px;">
                ${logoHtml}
                <div>
                  <h3 style="margin:0 0 4px;">${esc(gr.title)} · Folio ${esc(rec.folio)} · ${esc(rec.fecha)}</h3>
                  <p style="margin:0;"><strong>Médico:</strong> ${esc(rec.medico.nombre)} · Céd. Prof. ${esc(rec.medico.cedula)} · ${esc(rec.medico.domicilio)}</p>
                </div>
              </div>
              <p><strong>Paciente:</strong> ${esc(rec.paciente.nombreCompleto)} · Alergias: ${esc(rec.paciente.alergias)} · <strong>Dx:</strong> ${esc(rec.diagnostico)}</p><hr/>
              ${gr.items.map((it, idx) => `<p><strong>${idx + 1}. ${esc(it.gen)}</strong> (${esc(it.pres)})<br/>${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · <strong>Surtir: ${esc(it.cant)} (${esc(it.cantLetra)})</strong></p>`).join("")}
              ${gr.hasAb ? `<p><strong>La farmacia retiene esta receta de antibiótico.</strong></p>` : ""}
              ${rec.indicaciones && gr.tipo === "ordinaria" ? `<p><strong>Indicaciones:</strong> ${esc(rec.indicaciones)}</p>` : ""}
              <div style="margin-top:42px;display:flex;align-items:flex-end;justify-content:center;">
                <div style="text-align:center;border-top:1px solid #222;width:240px;padding-top:4px">${sigHtml}</div>
                ${selloHtml}
              </div>
            </div>
          </div>`;
        }).join("");
      }""")

# 6. Actualizar renderAll, handleEmit y renderHistorial
rep("""          $("sig-status-badge").textContent = stateFirma ? "Firma cifrada guardada" : "Sin firma";
          $("sig-status-badge").className = "badge " + (stateFirma ? "ok" : "");
          renderPxList();""",
    """          $("sig-status-badge").textContent = stateFirma ? "Firma cifrada guardada" : "Sin firma";
          $("sig-status-badge").className = "badge " + (stateFirma ? "ok" : "");
          renderImgsUi();
          renderPxList();
        } else {
          renderImgsUi();""")

rep("""            $("print-sheet").innerHTML = buildPrintHtml(rec, stateFirma);
            renderAll();
            window.print();
          } else {
            const doc = buildRecetaPdfDoc(rec, stateFirma, readMembrete());""",
    """            $("print-sheet").innerHTML = buildPrintHtml(rec, stateFirma, stateImgs);
            renderAll();
            window.print();
          } else {
            const doc = buildRecetaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);""")

rep("""            try { buildRecetaPdfDoc(r, stateFirma, readMembrete()).save(r.folio + ".pdf"); } catch (e) { showToast(e.message); }""",
    """            try { buildRecetaPdfDoc(r, stateFirma, readMembrete(), stateImgs).save(r.folio + ".pdf"); } catch (e) { showToast(e.message); }""")

# 7. Optimizador de imágenes + UI handlers (después de btn-sig-save)
rep("""      $("btn-sig-save").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
        if (!hasStroke) { showToast("Dibuja tu firma primero."); return; }
        try {
          const url = exportSignatureDataUrl(sigCanvas);
          await persistSection("firma", url);
          stateFirma = url;
          renderAll();
          showToast("Firma guardada cifrada (<= 40 KB).");
        } catch (e) { showToast(e.message); }
      });""",
    """      $("btn-sig-save").addEventListener("click", async () => {
        if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
        if (!hasStroke) { showToast("Dibuja tu firma primero."); return; }
        try {
          const url = exportSignatureDataUrl(sigCanvas);
          await persistSection("firma", url);
          stateFirma = url;
          renderAll();
          showToast("Firma guardada cifrada (<= 40 KB).");
        } catch (e) { showToast(e.message); }
      });

      /* Identidad visual del PDF: logo, sello y marca de agua (<= 60 KB c/u, sin EXIF, cifrados en bóveda) */
      function renderImgsUi() {
        const unlocked = !!vaultDek;
        ["logo", "sello", "marca"].forEach((k) => {
          const dataUrl = unlocked && stateImgs[k] ? stateImgs[k] : "";
          const badge = $("img-" + k + "-badge"), prev = $("img-" + k + "-prev"), del = $("btn-img-" + k + "-del");
          if (badge) {
            badge.textContent = dataUrl ? "Cifrada (" + Math.round(dataUrl.length / 1024) + " KB)" : "Sin imagen";
            badge.className = "badge " + (dataUrl ? "ok" : "");
          }
          if (prev) {
            if (dataUrl) { prev.src = dataUrl; prev.classList.remove("hidden"); }
            else { prev.removeAttribute("src"); prev.classList.add("hidden"); }
          }
          if (del) del.classList.toggle("hidden", !dataUrl);
        });
      }

      function optimizeRecetaCanvas(srcCanvas, kind) {
        const sw = Math.max(1, Number(srcCanvas && srcCanvas.width) || 1);
        const sh = Math.max(1, Number(srcCanvas && srcCanvas.height) || 1);
        const maxSide = kind === "marca" ? 560 : 420;
        const c = document.createElement("canvas");
        const ctx = c.getContext("2d");
        try {
          for (const scale of [1, 0.75, 0.55, 0.4]) {
            const fit = Math.min(1, maxSide / Math.max(sw, sh)) * scale;
            c.width = Math.max(1, Math.round(sw * fit));
            c.height = Math.max(1, Math.round(sh * fit));
            if (kind === "marca") {
              ctx.fillStyle = "#ffffff";
              ctx.fillRect(0, 0, c.width, c.height);
              ctx.save();
              ctx.globalAlpha = 0.14;
              ctx.drawImage(srcCanvas, 0, 0, c.width, c.height);
              ctx.restore();
              for (const q of [0.75, 0.6, 0.45]) {
                const out = c.toDataURL("image/jpeg", q);
                if (out.length <= MAX_IMG_BYTES) return out;
              }
            } else {
              ctx.clearRect(0, 0, c.width, c.height);
              ctx.drawImage(srcCanvas, 0, 0, c.width, c.height);
              const png = c.toDataURL("image/png");
              if (png.length <= MAX_IMG_BYTES) return png;
              ctx.fillStyle = "#ffffff";
              ctx.fillRect(0, 0, c.width, c.height);
              ctx.drawImage(srcCanvas, 0, 0, c.width, c.height);
              for (const q of [0.82, 0.68, 0.52]) {
                const jpg = c.toDataURL("image/jpeg", q);
                if (jpg.length <= MAX_IMG_BYTES) return jpg;
              }
            }
          }
          throw new Error("La imagen rebasa 60 KB incluso optimizada.");
        } finally {
          c.width = 0; c.height = 0;
        }
      }

      function loadImageFileToCanvas(file) {
        return new Promise((resolve, reject) => {
          const reader = new FileReader();
          reader.onerror = () => reject(new Error("No se pudo leer el archivo."));
          reader.onload = (ev) => {
            const img = new Image();
            img.onerror = () => reject(new Error("Formato de imagen inválido."));
            img.onload = () => {
              const c = document.createElement("canvas");
              c.width = Math.max(1, img.naturalWidth || img.width || 1);
              c.height = Math.max(1, img.naturalHeight || img.height || 1);
              c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
              resolve(c);
            };
            img.src = ev.target.result;
          };
          reader.readAsDataURL(file);
        });
      }

      ["logo", "sello", "marca"].forEach((kind) => {
        $("img-" + kind + "-file").addEventListener("change", async (e) => {
          const file = e.target.files && e.target.files[0];
          e.target.value = "";
          if (!file) return;
          if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
          try {
            const c = await loadImageFileToCanvas(file);
            let url;
            try { url = optimizeRecetaCanvas(c, kind); } finally { c.width = 0; c.height = 0; }
            const next = Object.assign({}, stateImgs, { [kind]: url });
            await persistSection("imgs", next);
            stateImgs = next;
            renderAll();
            showToast((kind === "marca" ? "Marca de agua" : kind === "logo" ? "Logo" : "Sello") + " guardado cifrado (<= 60 KB).");
          } catch (err) { showToast(err.message || "No se pudo procesar la imagen."); }
        });
        $("btn-img-" + kind + "-del").addEventListener("click", async () => {
          if (!vaultDek) { showToast("Abre tu bóveda primero."); return; }
          const next = Object.assign({}, stateImgs, { [kind]: null });
          await persistSection("imgs", next);
          stateImgs = next;
          renderAll();
          showToast("Imagen retirada de la bóveda.");
        });
      });""")

# 8. Preservar ra_v1_receta_imgs en pruebas 25 y 28 + agregar pruebas 35-39
rep("""          const snapKeys = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma")].map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svSig = stateFirma, svAct = activePxId;""",
    """          const snapKeys = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")].map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;""", count=2)

rep("""            const rawJoined = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma")].map((k) => localStorage.getItem(k) || "").join("|");""",
    """            const rawJoined = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")].map((k) => localStorage.getItem(k) || "").join("|");""")

rep("""            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateFirma = svSig; activePxId = svAct;
          }
        });""",
    """            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });""", count=2)

TESTS_V11 = r'''        t("35. Optimizador de imagen (logo, sello y marca de agua) entrega data URL <= 60 KB", () => {
          const c = document.createElement("canvas"); c.width = 640; c.height = 360;
          const x = c.getContext("2d"); x.fillStyle = "#122b4a"; x.fillRect(0, 0, 640, 360);
          x.fillStyle = "#d6a540"; x.fillRect(40, 40, 120, 120);
          const lg = optimizeRecetaCanvas(c, "logo"), sl = optimizeRecetaCanvas(c, "sello"), mc = optimizeRecetaCanvas(c, "marca");
          return /^data:image\/(png|jpeg);base64,/.test(lg) && lg.length <= MAX_IMG_BYTES &&
            /^data:image\/(png|jpeg);base64,/.test(sl) && sl.length <= MAX_IMG_BYTES &&
            /^data:image\/jpeg;base64,/.test(mc) && mc.length <= MAX_IMG_BYTES;
        });

        await ta("36. Imágenes (logo/sello/marca) se guardan cifradas en ra_v1_receta_imgs y nunca en claro en localStorage", async () => {
          const snapKeys = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")].map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;
          try {
            await createVault("frase-imgs-segura-10", { iter: 1000 });
            const c = document.createElement("canvas"); c.width = 160; c.height = 100;
            const x = c.getContext("2d"); x.fillStyle = "#145338"; x.fillRect(0, 0, 160, 100);
            const lg = optimizeRecetaCanvas(c, "logo"), sl = optimizeRecetaCanvas(c, "sello"), mc = optimizeRecetaCanvas(c, "marca");
            await persistSection("imgs", { logo: lg, sello: sl, marca: mc });
            stateImgs = { logo: lg, sello: sl, marca: mc };
            const rawAll = Object.keys(localStorage).map((k) => k + "=" + (localStorage.getItem(k) || "")).join("\n");
            lockVault("test-imgs");
            await unlockVault("frase-imgs-segura-10", false);
            return stateImgs.logo === lg && stateImgs.sello === sl && stateImgs.marca === mc &&
              !rawAll.includes("data:image") && !Object.keys(localStorage).some((k) => k.startsWith("ra_v1_med_") && (localStorage.getItem(k) || "").includes("base64"));
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });

        t("37. Bloqueo limpia stateImgs en RAM y oculta miniaturas", () => {
          const svDek = vaultDek, svImgs = stateImgs;
          try {
            stateImgs = { logo: "data:image/png;base64,AA==", sello: "data:image/png;base64,AA==", marca: "data:image/jpeg;base64,AA==" };
            lockVault("test-imgs-lock");
            return stateImgs.logo === null && stateImgs.sello === null && stateImgs.marca === null &&
              $("img-logo-prev").classList.contains("hidden") && !$("img-logo-prev").hasAttribute("src");
          } finally { vaultDek = svDek; stateImgs = svImgs; }
        });

        t("38. PDF con logo, sello y marca de agua genera páginas válidas y conserva Decisión 1 en controlados/antibióticos", () => {
          const c = document.createElement("canvas"); c.width = 180; c.height = 90;
          c.getContext("2d").fillRect(0, 0, 180, 90);
          const imgs = { logo: optimizeRecetaCanvas(c, "logo"), sello: optimizeRecetaCanvas(c, "sello"), marca: optimizeRecetaCanvas(c, "marca") };
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const rec = buildRecetaRecord({
            folioNum: 7, px,
            medico: { nombre: "Dr. Uno", cedula: "123456", domicilio: "Calle 1" },
            diagnostico: "Dolor agudo",
            items: [
              { catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false },
              { catId: "tramadol", gen: "Tramadol", pres: "50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "III", ab: false }
            ]
          });
          const doc = buildRecetaPdfDoc(rec, exportSignatureDataUrl(sigCanvas), "marino", imgs);
          const out = doc.output();
          const pr = buildPrintHtml(rec, exportSignatureDataUrl(sigCanvas), imgs);
          return doc.getNumberOfPages() === 2 && out.includes("Firma del M") && out.includes("Firma aut") &&
            pr.includes('alt="Logo"') && pr.includes('alt="Sello"') && /position:absolute/.test(pr);
        });

        await ta("39. Respaldo a-v2 incluye ra_v1_receta_imgs y lo restaura sin pérdida", async () => {
          const snapKeys = [RK("boveda"), RK("pacientes"), RK("recetas"), RK("firma"), RK("imgs")].map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;
          try {
            await createVault("frase-bk-imgs-10", { iter: 1000 });
            const c = document.createElement("canvas"); c.width = 120; c.height = 80;
            const lg = optimizeRecetaCanvas(c, "logo");
            await persistSection("imgs", { logo: lg, sello: null, marca: null });
            const env = await exportRecetaBackup("clave-bk-8");
            localStorage.removeItem(RK("imgs"));
            await importRecetaBackup(env, "clave-bk-8");
            await unlockVault("frase-bk-imgs-10", false);
            return !!localStorage.getItem(RK("imgs")) && stateImgs.logo === lg;
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });'''

rep("""        t("34. 38 genéricos históricos de MG/TyO/Anest presentes en el catálogo", () => ["paracetamol","tramadol","losartan","metformina","rivaroxaban","clonazepam","diazepam","diclofenaco_topico"].every((id) => CAT_MAP.has(id)));

        const passCount = res.filter((x) => x.pass).length;""",
    """        t("34. 38 genéricos históricos de MG/TyO/Anest presentes en el catálogo", () => ["paracetamol","tramadol","losartan","metformina","rivaroxaban","clonazepam","diazepam","diclofenaco_topico"].every((id) => CAT_MAP.has(id)));

""" + TESTS_V11 + """

        const passCount = res.filter((x) => x.pass).length;""")

d.save()

# 9. apps/receta/sw.js
sw = Doc("apps/receta/sw.js")
sw.rep("Recetario v1.0", "Recetario v1.1")
sw.rep('const CACHE_NAME = "receta-assist-v1.0";', 'const CACHE_NAME = "receta-assist-v1.1";')
sw.save()

# 10. Hub, README, CLAUDE, docs y e2e_ra.cjs
h = Doc("index.html")
h.rep("""          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.0",
          status: "live",
          group: "spec",
          href: "./apps/receta/",
          icon: "./apps/receta/icon.svg",
          desc: "Recetario médico offline con bóveda cifrada por frase, firma dibujada cifrada, catálogo de 402 genéricos (sin dosis sugeridas), alertas RIS art. 29–30 / COFEPRIS y PDF en el dispositivo. Sin IA.",
          tags: ["402 genéricos", "Bóveda cifrada", "RIS art. 29–30", "34 pruebas"],""",
      """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.1",
          status: "live",
          group: "spec",
          href: "./apps/receta/",
          icon: "./apps/receta/icon.svg",
          desc: "Recetario médico offline con bóveda cifrada por frase, firma, logo, sello y marca de agua cifrados, catálogo de 402 genéricos (sin dosis sugeridas), alertas RIS art. 29–30 / COFEPRIS y PDF en el dispositivo. Sin IA.",
          tags: ["402 genéricos", "Bóveda cifrada", "Logo · Sello · PDF", "39 pruebas"],""")
h.save()

rm = Doc("README.md")
rm.rep("receta/ Recetario v1.0   (34 pruebas, bóveda cifrada, 402 genéricos, PDF offline, sin IA)",
       "receta/ Recetario v1.1   (39 pruebas, bóveda cifrada, logo/sello/marca en PDF, 402 genéricos, sin IA)")
rm.save()

cl = Doc("CLAUDE.md")
cl.rep("| receta | Recetario | v1.0 | 34 | Propia offline (`ra_v1_receta_*` cifrada, RACore 1.1, jsPDF; sin IA) |",
       "| receta | Recetario | v1.1 | 39 | Propia offline (`ra_v1_receta_*` cifrada, firma/logo/sello/marca, RACore 1.1, jsPDF; sin IA) |")
cl.save()

pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("v1.0 (34 pruebas, núcleo RACore 1.1, bóveda cifrada por frase, firma cifrada, 402 genéricos y PDF local; sin IA)",
       "v1.1 (39 pruebas, núcleo RACore 1.1, bóveda cifrada por frase, firma, logo, sello y marca de agua cifrados, 402 genéricos y PDF local; sin IA)")
pl.rep("Pendiente v1.1 (logo, sello y marca de agua) y afinar los puntos `POR PRECISAR` del catálogo en consulta.",
       "~~**v1.1**~~ hecha (4 dic 2026: logo, sello y marca de agua cifrados en `ra_v1_receta_imgs` <= 60 KB c/u en PDF y copia impresa, 39 pruebas). Pendiente v1.2 (estudios y referencia) y afinar los puntos `POR PRECISAR` del catálogo en consulta.")
pl.save()

pr = Doc("docs/PLAN-RECETARIO.md")
pr.rep("- **v1.1:** logo, sello y marca de agua.",
       "- **v1.1:** ~~hecha~~ (4 dic 2026: logo, sello y marca de agua cifrados en `ra_v1_receta_imgs` <= 60 KB c/u, renderizados en PDF `jsPDF` y copia impresa, `receta-assist-v1.1`, 39 pruebas).")
pr.save()

e2e = Doc("pruebas/e2e_ra.cjs")
e2e.rep("""  // Recetario v1.0: abre, lee perfil compartido, bóveda cifrada sin claro, 0 llamadas al puente, caché y offline
  const callsBeforeReceta = JSON.parse(await (await fetch(PUENTE + '/__calls')).text()).length;
  const recPage = await page('/apps/receta/');
  await recPage.waitForTimeout(500);
  const recMeta = await recPage.evaluate(() => ({ title: document.title, catLen: window.RECETA_CATALOGO && window.RECETA_CATALOGO.length, nom: document.getElementById('m-nombre').value, ced: document.getElementById('m-cedula').value }));
  ok('Recetario v1.0 abre con 402 genéricos y lee perfil del Hub', /Recetario/.test(recMeta.title) && recMeta.catLen === 402 && recMeta.nom === 'Dr. Prueba Hub' && recMeta.ced === '1112223', JSON.stringify(recMeta));""",
        """  // Recetario v1.1: abre, lee perfil compartido, bóveda cifrada + firma + logo sin claro, 0 llamadas al puente, caché y offline
  const callsBeforeReceta = JSON.parse(await (await fetch(PUENTE + '/__calls')).text()).length;
  const recPage = await page('/apps/receta/');
  await recPage.waitForTimeout(500);
  const recMeta = await recPage.evaluate(() => ({ title: document.title, catLen: window.RECETA_CATALOGO && window.RECETA_CATALOGO.length, nom: document.getElementById('m-nombre').value, ced: document.getElementById('m-cedula').value }));
  ok('Recetario v1.1 abre con 402 genéricos y lee perfil del Hub', /Recetario/.test(recMeta.title) && recMeta.catLen === 402 && recMeta.nom === 'Dr. Prueba Hub' && recMeta.ced === '1112223', JSON.stringify(recMeta));""")

e2e.rep("""  await recPage.click('#btn-sig-save');
  await recPage.waitForTimeout(500);
  const recLs = await ls(recPage);
  const recKeysOk = Object.keys(recLs).filter((k) => k.startsWith('ra_v1_receta_')).length >= 4;
  const recNoClear = !Object.entries(recLs).some(([k, v]) => typeof v === 'string' && (/Juanita|SecretaPrueba/i.test(v) || (k.startsWith('ra_v1_receta_') && v.includes('data:image'))));
  ok('Recetario no guarda nombres ni data:image en claro en localStorage', recKeysOk && recNoClear);""",
        """  await recPage.click('#btn-sig-save');
  await recPage.waitForTimeout(500);
  const logoB64 = await recPage.evaluate(() => {
    const c = document.createElement('canvas'); c.width = 140; c.height = 80;
    const x = c.getContext('2d'); x.fillStyle = '#122b4a'; x.fillRect(0, 0, 140, 80);
    return c.toDataURL('image/png').split(',')[1];
  });
  await recPage.setInputFiles('#img-logo-file', { name: 'logo-prueba.png', mimeType: 'image/png', buffer: Buffer.from(logoB64, 'base64') });
  await recPage.waitForTimeout(600);
  const logoPrevShown = await recPage.evaluate(() => !document.getElementById('img-logo-prev').classList.contains('hidden') && /^data:image\\//.test(document.getElementById('img-logo-prev').src || ''));
  ok('Recetario v1.1 guarda y muestra vista previa del logo cifrado', logoPrevShown);
  const recLs = await ls(recPage);
  const recKeysOk = Object.keys(recLs).filter((k) => k.startsWith('ra_v1_receta_')).length >= 5 && 'ra_v1_receta_imgs' in recLs;
  const recNoClear = !Object.entries(recLs).some(([k, v]) => typeof v === 'string' && (/Juanita|SecretaPrueba/i.test(v) || (k.startsWith('ra_v1_receta_') && v.includes('data:image')) || (k.startsWith('ra_v1_med_') && v.includes('data:image'))));
  ok('Recetario no guarda nombres ni data:image en claro en localStorage', recKeysOk && recNoClear);""")

e2e.rep("""  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.0')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.0 contiene ra-core-1.1, catalogo.js y jspdf', ['/core/ra-core-1.1.js', '/apps/receta/catalogo.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));""",
        """  const recCacheKeys = await recPage.evaluate(async () => { try { return (await (await caches.open('receta-assist-v1.1')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
  ok('Recetario: caché receta-assist-v1.1 contiene ra-core-1.1, catalogo.js y jspdf', ['/core/ra-core-1.1.js', '/apps/receta/catalogo.js', '/apps/receta/jspdf.umd.min.js'].every((p) => recCacheKeys.includes(p)), recCacheKeys.join(', '));""")

e2e.rep("""  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).includes('receta-assist-v1.0'); } catch (_) { return false; } });
  ok('Recetario: sw.js falla atómicamente en install si falta /core/ra-core-1.1.js', recSwAtomic);""",
        """  const recSwAtomic = await pRecSw.evaluate(async () => { try { return !(await caches.keys()).includes('receta-assist-v1.1'); } catch (_) { return false; } });
  ok('Recetario: sw.js falla atómicamente en install si falta /core/ra-core-1.1.js', recSwAtomic);""")
e2e.save()

print("Recetario v1.1 aplicado (logo, sello y marca de agua cifrados, 39 pruebas).")
