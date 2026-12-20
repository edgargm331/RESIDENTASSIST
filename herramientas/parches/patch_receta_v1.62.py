# -*- coding: utf-8 -*-
"""Recetario v1.62 · Arranque rápido: la lista CIE-10 (960 KB) y jsPDF (411 KB) se cargan bajo demanda.

Hasta v1.61 la página esperaba esos dos archivos (scripts síncronos) antes de mostrar la pantalla de entrada: con 4G lenta la
primera visita tardaba ~15 s (rendimiento.cjs: 2,570 KB, LCP 15.1 s). Un solo cambio:
- jsPDF: `cargarJsPdf()` lo pide una vez (mismo origen; sin conexión sale de la caché del sw.js) y aplica la envoltura de
  «Compartir» de v1.39. Se precarga en segundo plano al entrar con el PIN, y los 21 puntos que hacen un PDF pasan por
  `conPdf()` (14 botones; si ya está, el PDF sale en el mismo toque, igual que antes) o `await cargarJsPdf()` en los 7
  flujos async, antes de guardar: si no se pudo preparar, no se guarda a medias (fix1 lo cambia a `listoParaPdf()`).
- CIE-10: `cargarCie10()` la pide la primera vez que se toca uno de los 14 campos de diagnóstico o código, la engancha a los
  7 formularios y, si ya se escribió algo, muestra las sugerencias en cuanto llega.
- El autodiagnóstico carga ambas antes de correr. Sin claves nuevas; sin cambios clínicos; el sw.js las sigue guardando.
+1 prueba (170; el botón decía 135), caché receta-assist-v1.62, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.62.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.61</span></h1>', '<h1>Recetario <span class="spec-pill">v1.62</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (169 pruebas)", "Autodiagnóstico determinístico (170 pruebas)", 1)
d.rep("Ejecutar pruebas (135)</button>", "Ejecutar pruebas (170)</button>", 1)

# 1) Fuera los dos scripts síncronos que frenaban la primera pantalla.
d.rep('  <script src="../../core/ra-cie10-1.0.js"></script>\n', "", 1)
d.rep('  <script src="./jspdf.umd.min.js"></script>\n',
      "  <!-- v1.62: ../../core/ra-cie10-1.0.js y ./jspdf.umd.min.js se cargan bajo demanda (cargarCie10 / cargarJsPdf) -->\n", 1)

# 2) La envoltura de «Compartir» deja de correr al cargar la página: corre cuando jsPDF llega. Cargadores y conPdf.
d.rep("      (function envolverEntregaPdf() {\n        const ns = window.jspdf;\n",
      "      function envolverEntregaPdf() {\n        const ns = window.jspdf;\n", 1)
d.rep('''        JsPdfCompartir.__raCompartir = true;
        ns.jsPDF = JsPdfCompartir;
      })();
''', '''        JsPdfCompartir.__raCompartir = true;
        ns.jsPDF = JsPdfCompartir;
      }

      /* v1.62 · Arranque rápido: jsPDF (411 KB) y la lista CIE-10 (960 KB) ya no detienen la primera pantalla.
         Se piden una sola vez y solo cuando hacen falta, del mismo origen: sin conexión salen de la caché del sw.js. */
      const RX_CARGAS = {};
      function cargarScriptRx(src) {
        if (RX_CARGAS[src]) return RX_CARGAS[src];
        RX_CARGAS[src] = new Promise((listo, falla) => {
          const s = document.createElement("script");
          s.src = src;
          s.async = true;
          s.dataset.raBajoDemanda = "1";
          s.onload = () => listo();
          s.onerror = () => {
            delete RX_CARGAS[src]; /* el siguiente intento lo vuelve a pedir */
            if (s.parentNode) s.parentNode.removeChild(s);
            falla(new Error("No se pudo cargar " + src));
          };
          document.head.appendChild(s);
        });
        return RX_CARGAS[src];
      }
      const JSPDF_SRC = "./jspdf.umd.min.js";
      const PDF_SIN_HERRAMIENTA = "No se pudo preparar el PDF. Abre el Recetario una vez con internet para guardarlo sin conexión.";
      function jsPdfListo() { return !!(window.jspdf && typeof window.jspdf.jsPDF === "function"); }
      function cargarJsPdf() {
        if (jsPdfListo()) { envolverEntregaPdf(); return Promise.resolve(); }
        return cargarScriptRx(JSPDF_SRC).then(() => {
          if (!jsPdfListo()) throw new Error(PDF_SIN_HERRAMIENTA);
          envolverEntregaPdf();
        }, () => { throw new Error(PDF_SIN_HERRAMIENTA); });
      }
      /* Botones de PDF: si jsPDF ya está (lo normal: se precarga al entrar con el PIN), el PDF sale en el mismo toque, igual
         que antes, y la hoja «Compartir» del teléfono abre sin esperar; si todavía no, primero lo carga y luego sigue. */
      function conPdf(hacer, alFallar) {
        const fallo = (e) => {
          const msj = (e && e.message) || (typeof alFallar === "string" ? alFallar : "No se pudo generar el PDF.");
          if (typeof alFallar === "function") alFallar(msj); else showToast(msj);
        };
        if (jsPdfListo()) {
          envolverEntregaPdf();
          try { hacer(); } catch (e) { fallo(e); }
          return;
        }
        cargarJsPdf().then(() => hacer()).catch(fallo);
      }
      function precargarJsPdf() {
        if (jsPdfListo() || RX_CARGAS[JSPDF_SRC]) return;
        setTimeout(() => { cargarJsPdf().catch(() => {}); }, 600);
      }
''', 1)

# 3) Al entrar (cuenta nueva o PIN/Face ID/código): jsPDF se prepara en segundo plano.
d.rep("        touchActivity();\n        renderAll();\n",
      "        touchActivity();\n        renderAll();\n        precargarJsPdf(); /* v1.62 · el PDF queda listo mientras eliges paciente */\n", 2)

# 4) Flujos async que emiten y guardan: jsPDF antes de guardar (si no se pudo preparar, no se guarda a medias).
d.rep('''          } else {
            const doc = buildRecetaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
''', '''          } else {
            await cargarJsPdf(); /* v1.62 */
            const doc = buildRecetaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);
''', 1)
for linea in [
    "          const doc = buildEstudiosPdfDoc(rec, stateFirma, readMembrete(), stateImgs);\n",
    "          const doc = buildReferenciaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);\n",
    "          const doc = buildNotaPdfDoc(rec, stateFirma, readMembrete(), stateImgs);\n",
    "          const pdf = buildResultadoPdfDoc(rec, stateFirma, readMembrete(), stateImgs);\n",
    "          const pdf = buildConsentPdfDoc(rec, stateFirma, readMembrete(), stateImgs);\n",
]:
    d.rep(linea, "          await cargarJsPdf(); /* v1.62 */\n" + linea, 1)
d.rep('''        try {
          const saved = await saveHcRecord(px, docIn);
''', '''        try {
          if (emitPdf) await cargarJsPdf(); /* v1.62 · antes de guardar */
          const saved = await saveHcRecord(px, docIn);
''', 1)

# 5) Botones de PDF de Historial y Expediente: conPdf (mismo toque si jsPDF ya está).
for expr in [
    'buildHcPdfDoc(doc, px, stateFirma, readMembrete(), stateImgs).save((doc.folio || "HC-000001") + ".pdf")',
    'buildNotaPdfDoc(r, stateFirma, readMembrete(), stateImgs).save(r.folio + ".pdf")',
    'buildHcPdfDoc(ev.raw, px, stateFirma, readMembrete(), stateImgs).save((ev.folio || "HC-000001") + ".pdf")',
    'buildNotaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf")',
    'buildRecetaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf")',
    'buildEstudiosPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf")',
    'buildConsentPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf")',
    'buildReferenciaPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf")',
    'buildResultadoPdfDoc(ev.raw, stateFirma, readMembrete(), stateImgs).save(ev.folio + ".pdf")',
]:
    d.rep("() => { try { " + expr + "; } catch (e) { showToast(e.message); } }", "() => conPdf(() => " + expr + ")", 1)
d.rep('            try { buildRecetaPdfDoc(r, stateFirma, readMembrete(), stateImgs).save(r.folio + ".pdf"); } catch (e) { showToast(e.message); }\n',
      '            conPdf(() => buildRecetaPdfDoc(r, stateFirma, readMembrete(), stateImgs).save(r.folio + ".pdf"));\n', 1)
d.rep('''            el.querySelector(".js-h-pdf").onclick = () => {
              try {
                const d = isCi ? buildConsentPdfDoc(r, stateFirma, readMembrete(), stateImgs) : (isE ? buildEstudiosPdfDoc(r, stateFirma, readMembrete(), stateImgs) : buildReferenciaPdfDoc(r, stateFirma, readMembrete(), stateImgs));
                d.save(r.folio + ".pdf");
              } catch (e) { showToast(e.message); }
            };
''', '''            el.querySelector(".js-h-pdf").onclick = () => conPdf(() => {
              const d = isCi ? buildConsentPdfDoc(r, stateFirma, readMembrete(), stateImgs) : (isE ? buildEstudiosPdfDoc(r, stateFirma, readMembrete(), stateImgs) : buildReferenciaPdfDoc(r, stateFirma, readMembrete(), stateImgs));
              d.save(r.folio + ".pdf");
            });
''', 1)

# 6) Resumen clínico, comprobante de cita y cartel QR (manejadores no async): conPdf con su mismo mensaje de error.
d.rep('''        try {
          const pdf = buildResumenClinicoPdfDoc(px, null, stateFirma, readMembrete(), stateImgs);
''', '''        conPdf(() => {
          const pdf = buildResumenClinicoPdfDoc(px, null, stateFirma, readMembrete(), stateImgs);
''', 1)
d.rep('''          showToast("Resumen clínico PDF descargado.");
        } catch (e) {
          showToast(e.message || "No se pudo generar el resumen.");
        }
''', '''          showToast("Resumen clínico PDF descargado.");
        }, "No se pudo generar el resumen.");
''', 1)
d.rep('''        try {
          const doc = buildCitaPdfDoc(c, nombreCita(c, statePacientes), m, stateFirma, readMembrete(), stateImgs);
''', '''        conPdf(() => {
          const doc = buildCitaPdfDoc(c, nombreCita(c, statePacientes), m, stateFirma, readMembrete(), stateImgs);
''', 1)
d.rep('''          showToast("Comprobante de cita generado.");
        } catch (e) { showToast(e.message || "No se pudo generar el comprobante."); }
''', '''          showToast("Comprobante de cita generado.");
        }, "No se pudo generar el comprobante.");
''', 1)
d.rep('''          try { buildCartelQrPdf(url, readMedico(), readMembrete()).save("cartel-citas-" + slug + ".pdf"); }
          catch (e) { setRecCloudMsg(e.message, "danger"); }
''', '''          conPdf(() => buildCartelQrPdf(url, readMedico(), readMembrete()).save("cartel-citas-" + slug + ".pdf"), (msj) => setRecCloudMsg(msj, "danger"));
''', 1)

# 7) El autodiagnóstico carga ambas antes de correr; las pruebas ven los nombres nuevos.
d.rep('''      async function runSelfTestsCore() {
        await raCargarPruebas();
''', '''      async function runSelfTestsCore() {
        await raCargarPruebas();
        await Promise.all([cargarJsPdf().catch(() => {}), cargarCie10().catch(() => {})]); /* v1.62 · bajo demanda: las pruebas de PDF y CIE-10 las necesitan */
''', 1)
d.rep('''          get "volverUrl"() { return volverUrl; }
        };''', '''          get "volverUrl"() { return volverUrl; },
          get "cargarJsPdf"() { return cargarJsPdf; },
          get "cargarCie10"() { return cargarCie10; },
          get "conPdf"() { return conPdf; },
          get "jsPdfListo"() { return jsPdfListo; },
          get "CIE10_CAMPOS"() { return CIE10_CAMPOS; }
        };''', 1)

# 8) CIE-10 bajo demanda: al tocar un campo de diagnóstico o de código.
d.rep('''      if (window.RACIE10 && typeof window.RACIE10.attach === "function") {
        window.RACIE10.attach({ diagInput: $("rx-diag"), codeInput: $("rx-cie10") });
        window.RACIE10.attach({ diagInput: $("est-diag"), codeInput: $("est-cie10") });
        window.RACIE10.attach({ diagInput: $("ref-diag"), codeInput: $("ref-cie10") });
        window.RACIE10.attach({ diagInput: $("nota-diag"), codeInput: $("nota-cie10") });
        window.RACIE10.attach({ diagInput: $("hc-dx-input"), codeInput: $("hc-dx-cie10") });
        window.RACIE10.attach({ diagInput: $("ci-diag"), codeInput: $("ci-cie10") });
        window.RACIE10.attach({ diagInput: $("res-diag"), codeInput: $("res-cie10") });
      }
      renderAll();
''', '''      /* v1.62 · CIE-10 bajo demanda: la lista (960 KB) se carga la primera vez que tocas un campo de diagnóstico o de código,
         se engancha a los 7 formularios y, si ya escribiste algo, muestra las sugerencias en cuanto llega. */
      const CIE10_SRC = "../../core/ra-cie10-1.0.js";
      const CIE10_CAMPOS = [["rx-diag", "rx-cie10"], ["est-diag", "est-cie10"], ["ref-diag", "ref-cie10"], ["nota-diag", "nota-cie10"], ["hc-dx-input", "hc-dx-cie10"], ["ci-diag", "ci-cie10"], ["res-diag", "res-cie10"]];
      const CIE10_IDS = new Set([].concat(...CIE10_CAMPOS));
      function enlazarCie10() {
        if (!window.RACIE10 || typeof window.RACIE10.attach !== "function") return false;
        CIE10_CAMPOS.forEach(([dx, cod]) => window.RACIE10.attach({ diagInput: $(dx), codeInput: $(cod) }));
        return true;
      }
      function cargarCie10() {
        if (enlazarCie10()) return Promise.resolve();
        return cargarScriptRx(CIE10_SRC).then(() => {
          if (!enlazarCie10()) throw new Error("No se pudo cargar la lista CIE-10.");
          const a = document.activeElement;
          if (a && CIE10_IDS.has(a.id) && a.value) a.dispatchEvent(new Event("input")); /* sugerencias de lo ya escrito */
        });
      }
      document.addEventListener("focusin", (e) => {
        if (e.target && CIE10_IDS.has(e.target.id) && !window.RACIE10) cargarCie10().catch(() => {});
      });
      renderAll();
''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        await ta("170. v1.62 Arranque rápido: CIE-10 y jsPDF no frenan la primera pantalla; se cargan una sola vez, del mismo origen, y el PDF sale en el mismo toque", async () => {
          await Promise.all([cargarJsPdf(), cargarJsPdf(), cargarCie10(), cargarCie10()]);
          const pdfS = [...document.querySelectorAll('script[src$="jspdf.umd.min.js"]')];
          const cieS = [...document.querySelectorAll('script[src$="ra-cie10-1.0.js"]')];
          const propios = [...pdfS, ...cieS].every((x) => x.dataset.raBajoDemanda === "1" && new URL(x.src).origin === location.origin);
          let mismoToque = false;
          conPdf(() => { mismoToque = true; });
          const enganchados = CIE10_CAMPOS.every(([dx, cod]) => $(dx).dataset.cie10Attached === "1" && $(cod).dataset.cie10Attached === "1");
          return pdfS.length === 1 && cieS.length === 1 && propios && jsPdfListo() && window.jspdf.jsPDF.__raCompartir === true &&
            mismoToque && enganchados && window.RACIE10.count() >= 13000;
        });
        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.61", "Recetario v1.62", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.61";', 'const CACHE_NAME = "receta-assist-v1.62";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.61"', 'version: "v1.62"', 1).replace('"169 pruebas"', '"170 pruebas"', 1)
assert nb != blk and 'v1.62' in nb and '170 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("'receta-assist-v1.61'", "'receta-assist-v1.62'", 1)
e.rep("Recetario v1.61: 65 plantillas", "Recetario v1.62: 65 plantillas", 1)
e.rep("y 169/169 pruebas (Consultorio Lite", "y 170/170 pruebas (Consultorio Lite", 1)
e.rep("/169\\/169 pruebas aprobadas/", "/170\\/170 pruebas aprobadas/", 1)
e.rep('''  try { await recPage.reload(); await recPage.waitForTimeout(600); recOff = await recPage.evaluate(() => typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + typeof window.RAHC + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length) + ' ' + Boolean(window.jspdf && window.jspdf.jsPDF)); } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos, 56 plantillas adulto y jsPDF', /^object 1\\.1\\..* object 403 56 true$/.test(recOff), recOff);
''', '''  try {
    await recPage.reload(); await recPage.waitForTimeout(600);
    recOff = await recPage.evaluate(async () => {
      const base = typeof window.RACore + ' ' + (window.RACore && window.RACore.version) + ' ' + typeof window.RAHC + ' ' + (window.RECETA_CATALOGO && window.RECETA_CATALOGO.length) + ' ' + (window.RECETA_PLANTILLAS && window.RECETA_PLANTILLAS.length);
      const sinEsperar = typeof window.jspdf === 'undefined' && typeof window.RACIE10 === 'undefined'; // v1.62: la entrada no los espera
      const carga = (src) => new Promise((listo) => { const s = document.createElement('script'); s.src = src; s.onload = () => listo(true); s.onerror = () => listo(false); document.head.appendChild(s); });
      const pdf = (await carga('./jspdf.umd.min.js')) && Boolean(window.jspdf && window.jspdf.jsPDF);
      const cie = (await carga('../../core/ra-cie10-1.0.js')) && Boolean(window.RACIE10 && window.RACIE10.count() >= 13000);
      return base + ' ' + sinEsperar + ' ' + pdf + ' ' + cie;
    });
  } catch (x) { recOff = 'error: ' + x.message; }
  await ctx.setOffline(false);
  ok('Recetario v1.62 sin red: recarga con RACore 1.1, RAHC 1.0, 403 genéricos y 56 plantillas adulto; abre sin esperar jsPDF ni CIE-10 y ambos cargan sin red desde la caché', /^object 1\\.1\\..* object 403 56 true true true$/.test(recOff), recOff);
''', 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.61 | 169 | Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» +",
      "| receta | Recetario | v1.62 | 170 | Propia offline-first (autodiagnóstico aparte en `selftest.js`, se carga al pulsar «Ejecutar pruebas» + arranque rápido: la lista CIE-10 y jsPDF se cargan bajo demanda [`cargarCie10()` al tocar un campo de diagnóstico; `cargarJsPdf()` en segundo plano al entrar con el PIN y `conPdf()` en los 22 puntos que hacen un PDF; v1.62] +", 1)
c.save()
