# -*- coding: utf-8 -*-
"""Recetario v1.47 · Bloque 5 del Pulido Final (fila 124): código QR del enlace de citas en línea.

Un solo cambio: en Agenda › En línea, «Ver código QR» muestra el código del enlace público (/citas/?doc=…) y
«Cartel con QR (PDF)» arma un cartel carta para la sala de espera o redes («Agenda tu cita en línea», nombre,
especialidad, consultorio, el código y el enlace escrito). El código lo genera core/ra-qr-1.0.js (RAQR 1.0, nuevo,
sin librerías ni red; nivel M; verificado módulo por módulo contra python-qrcode y leído con zbar). El cartel se
dibuja en vectores (se imprime nítido) y en el teléfono abre «Compartir» como los demás PDF.
De paso: el recordatorio por WhatsApp y el cartel ya no anteponen «Médico Cirujano» al nombre (solo «Dr./Dra.» si ese es el título), y «Copiar enlace» y el QR usan el mismo enlace corto: solo ?doc= (el parámetro api solo se agrega en pruebas
locales; en residentassist.app la página ya lo ignoraba). Sin claves nuevas; ningún dato de pacientes.
+1 prueba (155), RAQR en la caché opcional del Recetario, tarjeta del Hub, caché receta-assist-v1.47, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.47.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.46</span></h1>', '<h1>Recetario <span class="spec-pill">v1.47</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (154 pruebas)", "Autodiagnóstico determinístico (155 pruebas)", 1)

d.rep("    .cl-dia:has(input:checked) { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }\n",
      """    .cl-dia:has(input:checked) { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }
    /* v1.47 · Código QR del enlace de citas */
    .cl-qr { display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center; }
    .cl-qr svg { width: 200px; height: 200px; border-radius: 10px; border: 1px solid var(--line-2); background: #fff; }
    .cl-qr .cl-qr-url { font-family: var(--mono); font-size: 11.5px; word-break: break-all; color: var(--muted); }
""", 1)

d.rep('''          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-copy-link">Copiar enlace</button>
        </div>
''', '''          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-copy-link">Copiar enlace</button>
        </div>
        <div class="btn-duo">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-qr">Ver código QR</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-qr-pdf">Cartel con QR (PDF)</button>
        </div>
        <div class="cl-qr hidden" id="cl-rec-qr" aria-live="polite"></div>
''', 1)

d.rep('  <script src="../../core/ra-fhir-r4-1.0.js"></script>\n',
      '  <script src="../../core/ra-fhir-r4-1.0.js"></script>\n  <script src="../../core/ra-qr-1.0.js"></script>\n', 1)

d.rep('''      if ($("btn-cl-rec-copy-link")) {
        $("btn-cl-rec-copy-link").addEventListener("click", () => {
          const slug = ($("cl-rec-slug") && $("cl-rec-slug").value.trim().toLowerCase()) || "";
          if (!slug) { setRecCloudMsg("Captura primero el slug público.", "danger"); return; }
          const apiU = ($("cl-rec-url") && $("cl-rec-url").value.trim()) || "";
          const base = new URL("../../citas/?doc=" + encodeURIComponent(slug) + (apiU ? "&api=" + encodeURIComponent(apiU) : ""), window.location.href).href;
          if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(base).catch(() => {});
          setRecCloudMsg("Enlace: " + base, "ok");
        });
      }''', '''      /* v1.47 · Bloque 5: enlace público corto (solo ?doc=; el parámetro api solo sirve en pruebas locales, en
         residentassist.app la página lo ignora) y código QR de ese enlace con RAQR 1.0 (sin librerías ni red). */
      function clEnlacePublico(slug) {
        const s = String(slug || "").trim().toLowerCase();
        if (!/^[a-z0-9-]{3,40}$/.test(s)) return "";
        const local = location.hostname === "localhost" || location.hostname === "127.0.0.1";
        const apiU = local && $("cl-rec-url") ? $("cl-rec-url").value.trim() : "";
        return new URL("../../citas/?doc=" + encodeURIComponent(s) + (apiU ? "&api=" + encodeURIComponent(apiU) : ""), window.location.href).href;
      }
      function clSlugActual() { return ($("cl-rec-slug") && $("cl-rec-slug").value.trim().toLowerCase()) || ""; }
      // Nombre del médico como lo ven los pacientes: «Dr./Dra.» solo si el título es ese (suele ser «Médico Cirujano»).
      function nombreParaPacientes(m) {
        const x = m || {}, nom = String(x.nombre || "").trim(), tit = String(x.tituloProf || "").trim();
        if (!nom) return "";
        return /^dra?\\.?$/i.test(tit) && !/^dra?\\.?\\s/i.test(nom) ? tit + " " + nom : nom;
      }
      function buildCartelQrPdf(url, medico, membreteId) {
        const jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) throw new Error("jsPDF no disponible offline.");
        if (!window.RAQR) throw new Error("El generador de código QR no está cargado.");
        const qr = window.RAQR.encode(url);
        const m = medico || {}, accent = (MEMBRETES[membreteId] || MEMBRETES.marino).rgb;
        const doc = new jsPDF({ unit: "pt", format: "letter", orientation: "portrait" });
        doc.setProperties({ title: "Cartel de citas en línea", creator: "Resident Assist Recetario v" + VERSION });
        const W = 612, L = 64, R = 548;
        let y = 92;
        doc.setTextColor(...accent); doc.setFont("times", "bold"); doc.setFontSize(32);
        doc.text("Agenda tu cita en línea", W / 2, y, { align: "center" });
        y += 40;
        doc.setTextColor(25, 25, 25); doc.setFont("helvetica", "bold"); doc.setFontSize(18);
        const quien = nombreParaPacientes(m);
        doc.splitTextToSize(pdfSafe(quien || "Consultorio médico"), R - L).slice(0, 2).forEach((ln) => { doc.text(ln, W / 2, y, { align: "center" }); y += 22; });
        doc.setFont("helvetica", "normal"); doc.setFontSize(12.5); doc.setTextColor(70, 70, 70);
        [m.especialidad, [m.unidad, m.domicilio].filter(Boolean).join(" · "), m.tel ? "Tel. " + m.tel : ""].filter(Boolean).forEach((t) => {
          doc.splitTextToSize(pdfSafe(t), R - L).slice(0, 2).forEach((ln) => { doc.text(ln, W / 2, y, { align: "center" }); y += 16; });
        });
        y += 18;
        const lado = 300, borde = 4, mod = lado / (qr.size + borde * 2), x0 = (W - lado) / 2, y0 = y;
        doc.setFillColor(255, 255, 255); doc.rect(x0, y0, lado, lado, "F");
        doc.setFillColor(0, 0, 0);
        for (let fy = 0; fy < qr.size; fy++) {
          let fx = 0;
          while (fx < qr.size) {
            if (!qr.modules[fy][fx]) { fx++; continue; }
            let fin = fx;
            while (fin < qr.size && qr.modules[fy][fin]) fin++;
            doc.rect(x0 + (fx + borde) * mod, y0 + (fy + borde) * mod, (fin - fx) * mod + 0.15, mod + 0.15, "F");
            fx = fin;
          }
        }
        y = y0 + lado + 34;
        doc.setTextColor(...accent); doc.setFont("helvetica", "bold"); doc.setFontSize(15);
        doc.text("Escanea el código con la cámara de tu teléfono", W / 2, y, { align: "center" });
        y += 22;
        doc.setTextColor(60, 60, 60); doc.setFont("helvetica", "normal"); doc.setFontSize(11);
        doc.splitTextToSize(pdfSafe(url), R - L).slice(0, 2).forEach((ln) => { doc.text(ln, W / 2, y, { align: "center" }); y += 14; });
        doc.setFontSize(9.5); doc.setTextColor(110, 110, 110);
        doc.text(pdfSafe("Solo eliges fecha y hora; no se piden diagnósticos ni datos clínicos. Resident Assist · Consultorio Lite"), W / 2, 742, { align: "center" });
        return doc;
      }
      if ($("btn-cl-rec-copy-link")) {
        $("btn-cl-rec-copy-link").addEventListener("click", () => {
          const base = clEnlacePublico(clSlugActual());
          if (!base) { setRecCloudMsg("Escribe primero tu enlace público (3 a 40 letras minúsculas, números o guiones).", "danger"); return; }
          if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(base).catch(() => {});
          setRecCloudMsg("Enlace: " + base, "ok");
        });
      }
      if ($("btn-cl-rec-qr")) {
        $("btn-cl-rec-qr").addEventListener("click", () => {
          const url = clEnlacePublico(clSlugActual());
          const box = $("cl-rec-qr");
          if (!url) { setRecCloudMsg("Escribe primero tu enlace público (3 a 40 letras minúsculas, números o guiones).", "danger"); return; }
          if (!window.RAQR) { setRecCloudMsg("El generador de código QR no está cargado. Abre la app con internet una vez.", "danger"); return; }
          try {
            box.innerHTML = window.RAQR.toSvg(window.RAQR.encode(url), { titulo: "Código QR de tu enlace de citas" }) +
              '<div class="muted">Tus pacientes lo escanean con la cámara y abren tu agenda en línea.</div><div class="cl-qr-url">' + esc(url) + "</div>";
            box.classList.remove("hidden");
            setRecCloudMsg("", "");
          } catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }
      if ($("btn-cl-rec-qr-pdf")) {
        $("btn-cl-rec-qr-pdf").addEventListener("click", () => {
          const slug = clSlugActual(), url = clEnlacePublico(slug);
          if (!url) { setRecCloudMsg("Escribe primero tu enlace público (3 a 40 letras minúsculas, números o guiones).", "danger"); return; }
          try { buildCartelQrPdf(url, readMedico(), readMembrete()).save("cartel-citas-" + slug + ".pdf"); }
          catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }''', 1)

d.rep('        const quien = m.nombre ? (m.tituloProf ? m.tituloProf + " " : "") + m.nombre : "su médico";',
      '        const quien = nombreParaPacientes(m) || "su médico"; /* v1.47: «Médico Cirujano» no va antes del nombre */', 1)
d.rep('          get "proximaCitaTexto"() { return proximaCitaTexto; },', '''          get "proximaCitaTexto"() { return proximaCitaTexto; },
          get "nombreParaPacientes"() { return nombreParaPacientes; },
          get "clEnlacePublico"() { return clEnlacePublico; },
          get "buildCartelQrPdf"() { return buildCartelQrPdf; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("155. v1.47 Código QR del enlace de citas: RAQR 1.0 sin red, enlace corto ?doc= y cartel PDF con el código", () => {
          const Q = window.RAQR;
          if (!Q || Q.version !== "1.0.0") return false;
          const url = clEnlacePublico("dr-prueba");
          const qr = Q.encode(url);
          const cartel = buildCartelQrPdf(url, { nombre: "Edgar Prueba", tituloProf: "Dr.", especialidad: "Traumatología y Ortopedia", unidad: "Consultorio Centro" }, "marino");
          const raw = cartel.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          const nP = nombreParaPacientes;
          return Q.selfTest().every((x) => x.ok) && /\/citas\/\?doc=dr-prueba$/.test(url) && clEnlacePublico("Dr Mal") === "" &&
            nP({ nombre: "Juan Pérez", tituloProf: "Médico Cirujano" }) === "Juan Pérez" && nP({ nombre: "Juan Pérez", tituloProf: "Dr." }) === "Dr. Juan Pérez" && nP({ nombre: "Dra. Ana Gil", tituloProf: "Dra." }) === "Dra. Ana Gil" &&
            qr.size === qr.version * 4 + 17 && cartel.getNumberOfPages() === 1 && /Agenda tu cita en l.nea/.test(raw) && (raw.match(/\sf\b|\sF\b/g) || []).length > 50 &&
            !!document.getElementById("btn-cl-rec-qr") && !!document.getElementById("btn-cl-rec-qr-pdf");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.46", "Recetario v1.47", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.46";', 'const CACHE_NAME = "receta-assist-v1.47";', 1)
w.rep('"../../core/ra-cloud-1.0.js", "../../fonts/crimson-pro.woff2"', '"../../core/ra-cloud-1.0.js", "../../core/ra-qr-1.0.js", "../../fonts/crimson-pro.woff2"', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.46"', 'version: "v1.47"', 1).replace('"154 pruebas"', '"155 pruebas"', 1)
assert nb != blk and 'v1.47' in nb and '155 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.46'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.46'", "'receta-assist-v1.47'")
e.rep("Recetario v1.46: 65 plantillas", "Recetario v1.47: 65 plantillas", 1)
e.rep("y 154/154 pruebas (Consultorio Lite", "y 155/155 pruebas (Consultorio Lite", 1)
e.rep("/154\\/154 pruebas aprobadas/", "/155\\/155 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.46 | 154 |", "| receta | Recetario | v1.47 | 155 |", 1)
c.rep("«Próxima cita» en la receta ordinaria [`proximaCita` guardada al emitir] +",
      "«Próxima cita» en la receta ordinaria [`proximaCita` guardada al emitir] + código QR y cartel PDF del enlace de citas [`core/ra-qr-1.0.js` RAQR 1.0, sin librerías] +", 1)
c.rep("calendario/recordatorios (`core/ra-ritmo-1.0.js`),",
      "calendario/recordatorios (`core/ra-ritmo-1.0.js`), códigos QR sin conexión (`core/ra-qr-1.0.js`, RAQR 1.0: modo byte, nivel M, versiones 1–10; lo usa el cartel de citas del Recetario),", 1)
c.save()
