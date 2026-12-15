# -*- coding: utf-8 -*-
"""Recetario v1.39 · Bloque 5 del Pulido Final (fila 124): «Compartir PDF» nativo en el teléfono.

Un solo cambio: en teléfono o tableta (pantalla táctil), los 20 PDF del Recetario (receta, nota, HC, estudios,
referencia, consentimiento, resultados, resumen, cita…) abren la hoja «Compartir» del sistema (WhatsApp, AirPrint,
Archivos) en lugar de solo descargarse. Si el teléfono no la tiene, si el médico eligió «Descargar siempre» en Perfil
o si falla, se descarga como siempre; en computadora siempre se descarga. Un solo punto: el constructor de jsPDF se
envuelve con una subclase que cambia el save de cada documento (jsPDF 4.2.1 define save en cada instancia).
Preferencia en clave nueva ra_v1_receta_pdf_entrega (sin datos de pacientes, como ra_v1_receta_membrete).
+1 prueba (146), tarjeta del Hub, caché receta-assist-v1.39, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.39.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.38</span></h1>', '<h1>Recetario <span class="spec-pill">v1.39</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (145 pruebas)", "Autodiagnóstico determinístico (146 pruebas)", 1)

d.rep('''            <option value="carbon">Carbón neutro (#1f242b)</option>
          </select>
        </div>''', '''            <option value="carbon">Carbón neutro (#1f242b)</option>
          </select>
        </div>
        <div>
          <label class="mini-label" for="p-pdf-entrega">Al generar un PDF en el teléfono</label>
          <select id="p-pdf-entrega">
            <option value="compartir">Abrir «Compartir» (WhatsApp, AirPrint, Archivos)</option>
            <option value="descargar">Descargar siempre</option>
          </select>
        </div>''', 1)

d.rep('''        $("p-membrete").value = readMembrete();''', '''        $("p-membrete").value = readMembrete();
        $("p-pdf-entrega").value = pdfEntrega(); /* v1.39 */''', 1)
d.rep('''          safeSet(RK("membrete"), $("p-membrete").value);''', '''          safeSet(RK("membrete"), $("p-membrete").value);
          safeSet(RK("pdf_entrega"), $("p-pdf-entrega").value === "descargar" ? "descargar" : "compartir"); /* v1.39 */''', 1)

d.rep('''      function readMembrete() {''', '''      /* v1.39 · Bloque 5: en teléfono o tableta, los PDF abren la hoja «Compartir» del sistema (WhatsApp, AirPrint, Archivos)
         salvo que el médico elija «Descargar siempre». Sin hoja de compartir, en computadora o si falla, se descarga como siempre.
         Un solo punto para los 20 documentos: jsPDF 4.2.1 define save en cada documento, así que se envuelve su constructor. */
      function pdfEntrega() {
        try { return localStorage.getItem(RK("pdf_entrega")) === "descargar" ? "descargar" : "compartir"; } catch (_) { return "compartir"; }
      }
      function puedeCompartirPdf(file) {
        try {
          const tactil = !!(window.matchMedia && window.matchMedia("(pointer: coarse)").matches);
          return tactil && typeof navigator.share === "function" && typeof navigator.canShare === "function" && navigator.canShare({ files: [file] });
        } catch (_) { return false; }
      }
      (function envolverEntregaPdf() {
        const ns = window.jspdf;
        if (!ns || typeof ns.jsPDF !== "function" || ns.jsPDF.__raCompartir) return;
        const Orig = ns.jsPDF;
        class JsPdfCompartir extends Orig {
          constructor(...args) {
            super(...args);
            const guardar = this.save;
            if (typeof guardar !== "function") return;
            this.save = function (nombre, opciones) {
              const name = String(nombre || "documento.pdf");
              if (pdfEntrega() === "compartir" && typeof File === "function") {
                try {
                  const file = new File([this.output("blob")], name, { type: "application/pdf" });
                  if (puedeCompartirPdf(file)) {
                    const yo = this;
                    navigator.share({ files: [file], title: name.replace(/\\.pdf$/i, "") }).catch((e) => {
                      if (!e || e.name !== "AbortError") guardar.call(yo, name, opciones); /* si el teléfono no deja compartir, se descarga */
                    });
                    return this;
                  }
                } catch (_) {}
              }
              return guardar.call(this, name, opciones);
            };
          }
        }
        JsPdfCompartir.__raCompartir = true;
        ns.jsPDF = JsPdfCompartir;
      })();

      function readMembrete() {''', 1)

d.rep('          get "medsActivosPx"() { return medsActivosPx; },', '''          get "medsActivosPx"() { return medsActivosPx; },
          get "pdfEntrega"() { return pdfEntrega; },
          get "puedeCompartirPdf"() { return puedeCompartirPdf; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", '''        t("146. v1.39 Compartir PDF: jsPDF envuelto una sola vez, el documento sigue sirviendo, preferencia «Descargar siempre» y en computadora no se usa la hoja", () => {
          const J = window.jspdf && window.jspdf.jsPDF;
          if (!J || J.__raCompartir !== true) return false;
          const doc = new J({ unit: "pt", format: "letter", orientation: "portrait" });
          doc.text("Prueba", 40, 40);
          const blob = doc.output("blob");
          const k = RK("pdf_entrega"), prev = localStorage.getItem(k);
          try {
            localStorage.removeItem(k);
            const porDefecto = pdfEntrega() === "compartir";
            localStorage.setItem(k, "descargar");
            const descargar = pdfEntrega() === "descargar";
            localStorage.setItem(k, "otra cosa");
            const raro = pdfEntrega() === "compartir";
            const enEscritorio = window.matchMedia && window.matchMedia("(pointer: coarse)").matches ? true : puedeCompartirPdf(new File([blob], "x.pdf", { type: "application/pdf" })) === false;
            return typeof doc.save === "function" && blob && blob.size > 200 && porDefecto && descargar && raro && enEscritorio && !!document.getElementById("p-pdf-entrega");
          } finally { if (prev === null) localStorage.removeItem(k); else localStorage.setItem(k, prev); }
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.38", "Recetario v1.39", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.38";', 'const CACHE_NAME = "receta-assist-v1.39";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.38"', 'version: "v1.39"', 1).replace('"145 pruebas"', '"146 pruebas"', 1)
assert nb != blk and 'v1.39' in nb and '146 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.38'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.38'", "'receta-assist-v1.39'")
e.rep("Recetario v1.38: 65 plantillas", "Recetario v1.39: 65 plantillas", 1)
e.rep("y 145/145 pruebas (Consultorio Lite", "y 146/146 pruebas (Consultorio Lite", 1)
e.rep("/145\\/145 pruebas aprobadas/", "/146\\/146 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.38 | 145 |", "| receta | Recetario | v1.39 | 146 |", 1)
c.rep("CSV del mes solo con iniciales; sin CFDI] +", "CSV del mes solo con iniciales; sin CFDI] + PDF con la hoja «Compartir» del teléfono [WhatsApp, AirPrint, Archivos; preferencia `ra_v1_receta_pdf_entrega`, en computadora se descarga] +", 1)
c.save()
