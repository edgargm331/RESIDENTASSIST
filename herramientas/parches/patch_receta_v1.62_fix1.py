# -*- coding: utf-8 -*-
"""Recetario v1.62 · fix1 (revisión del arquitecto, antes de publicar; misma versión, mismo cambio).

1. La lista CIE-10 pasa a CORE_ASSETS del sw.js: ya no se pide al abrir la app, así que si su descarga opcional fallaba al
   instalar, sin conexión no habría sugerencias. En CORE la instalación es atómica: o queda guardada o se reintenta.
2. Los 7 flujos que emiten y guardan (receta, estudios, referencia, nota, HC, resultado y consentimiento) esperan a jsPDF
   con `listoParaPdf()` al empezar, antes de tomar el folio: si jsPDF ya está (lo normal) siguen igual que antes; si no,
   avisan «Preparando el PDF…», un segundo toque mientras tanto no hace nada (no duplica folios), la espera tiene tope de
   20 s y nunca se queda trabada (el candado solo cubre la carga, no la confirmación de alertas, que en iPhone se puede
   cerrar deslizando sin responder). Los botones de PDF (`conPdf`) usan la misma espera.
3. Si el archivo llega pero no define jsPDF o RACIE10, se borra la promesa guardada para que el siguiente intento lo pida.
La prueba 170 verifica además que `listoParaPdf()` sigue sin esperar cuando jsPDF ya está. CLAUDE.md: 21 puntos (14 + 7).

Uso:  python herramientas/parches/patch_receta_v1.62_fix1.py   (después de patch_receta_v1.62.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

w = Doc("apps/receta/sw.js")
w.rep('''  "../../core/ra-core-1.1.js",
  "../../core/ra-hc-1.0.js",''', '''  "../../core/ra-core-1.1.js",
  "../../core/ra-cie10-1.0.js",
  "../../core/ra-hc-1.0.js",''', 1)
w.rep('"../../core/ra-ritmo-1.0.js", "../../core/ra-cie10-1.0.js", "../../core/ra-cloud-1.0.js"',
      '"../../core/ra-ritmo-1.0.js", "../../core/ra-cloud-1.0.js"', 1)

d = Doc("apps/receta/index.html")
# 3) jsPDF que llega sin definirse: el siguiente intento lo vuelve a pedir.
d.rep('''        return cargarScriptRx(JSPDF_SRC).then(() => {
          if (!jsPdfListo()) throw new Error(PDF_SIN_HERRAMIENTA);
          envolverEntregaPdf();''', '''        return cargarScriptRx(JSPDF_SRC).then(() => {
          if (!jsPdfListo()) { delete RX_CARGAS[JSPDF_SRC]; throw new Error(PDF_SIN_HERRAMIENTA); }
          envolverEntregaPdf();''', 1)
# 2) Una sola espera para todo lo que hace un PDF: aviso, sin doble toque, con tope y sin lanzar.
d.rep('''      /* Botones de PDF: si jsPDF ya está (lo normal: se precarga al entrar con el PIN), el PDF sale en el mismo toque, igual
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
''', '''      /* Si jsPDF ya está (lo normal: se precarga al entrar con el PIN) sigue de inmediato. Si no, avisa «Preparando el PDF…»
         y lo espera con tope de 20 s; un segundo toque mientras tanto no hace nada (los flujos que guardan la llaman antes de
         tomar el folio, así no se duplica). Nunca lanza: si no se pudo, avisa y devuelve false. */
      let pdfEsperando = false;
      async function listoParaPdf() {
        if (jsPdfListo()) { envolverEntregaPdf(); return true; }
        if (pdfEsperando) return false;
        pdfEsperando = true;
        showToast("Preparando el PDF…");
        let reloj = null;
        const tope = new Promise((_, no) => { reloj = setTimeout(() => no(new Error(PDF_SIN_HERRAMIENTA)), 20000); });
        try {
          await Promise.race([cargarJsPdf(), tope]);
          return true;
        } catch (e) {
          showToast((e && e.message) || PDF_SIN_HERRAMIENTA);
          return false;
        } finally { clearTimeout(reloj); pdfEsperando = false; }
      }
      /* Botones de PDF: si jsPDF ya está, el PDF sale en el mismo toque, igual que antes, y la hoja «Compartir» del teléfono
         abre sin esperar; si todavía no, espera con listoParaPdf() y luego sigue. */
      function conPdf(hacer, alFallar) {
        const fallo = (e) => {
          const msj = (e && e.message) || (typeof alFallar === "string" ? alFallar : "No se pudo generar el PDF.");
          if (typeof alFallar === "function") alFallar(msj); else showToast(msj);
        };
        const correr = () => { try { hacer(); } catch (e) { fallo(e); } };
        if (jsPdfListo()) { envolverEntregaPdf(); correr(); return; }
        listoParaPdf().then((ok) => { if (ok) correr(); });
      }
''', 1)
# La espera va al principio de cada flujo (antes de tomar el folio), ya no dentro del try.
d.rep("            await cargarJsPdf(); /* v1.62 */\n", "", 1)  # primero la de 12 espacios: contiene a la de 10
d.rep("          await cargarJsPdf(); /* v1.62 */\n", "", 5)
d.rep("          if (emitPdf) await cargarJsPdf(); /* v1.62 · antes de guardar */\n", "", 1)
d.rep('''      async function handleEmit(usePrintFallback) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
''', '''      async function handleEmit(usePrintFallback) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        if (!usePrintFallback && !(await listoParaPdf())) return; /* v1.62 · jsPDF antes de tomar el folio */
''', 1)
for cab in ['      $("btn-est-emit").addEventListener("click", async () => {\n',
            '      $("btn-ref-emit").addEventListener("click", async () => {\n',
            '      async function handleEmitNota(goReceta) {\n',
            '      $("btn-res-emit").addEventListener("click", async () => {\n',
            '      $("btn-ci-emit").addEventListener("click", async () => {\n']:
    d.rep(cab + '        if (!vaultDek) { showToast("Inicia sesión primero."); return; }\n',
          cab + '        if (!vaultDek) { showToast("Inicia sesión primero."); return; }\n'
                '        if (!(await listoParaPdf())) return; /* v1.62 · jsPDF antes de tomar el folio */\n', 1)
d.rep('''      async function handleSaveHc(emitPdf) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
''', '''      async function handleSaveHc(emitPdf) {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        if (emitPdf && !(await listoParaPdf())) return; /* v1.62 · antes de guardar */
''', 1)
# 3) CIE-10 que llega sin definirse: el siguiente intento lo vuelve a pedir.
d.rep('''          if (!enlazarCie10()) throw new Error("No se pudo cargar la lista CIE-10.");''',
      '''          if (!enlazarCie10()) { delete RX_CARGAS[CIE10_SRC]; throw new Error("No se pudo cargar la lista CIE-10."); }''', 1)
d.rep('''          get "jsPdfListo"() { return jsPdfListo; },
''', '''          get "jsPdfListo"() { return jsPdfListo; },
          get "listoParaPdf"() { return listoParaPdf; },
''', 1)

s = Doc("apps/receta/selftest.js")
s.rep('''          let mismoToque = false;
          conPdf(() => { mismoToque = true; });''', '''          let mismoToque = false;
          conPdf(() => { mismoToque = true; });
          const sinEspera = (await listoParaPdf()) === true;''', 1)
s.rep("            mismoToque && enganchados && window.RACIE10.count() >= 13000;",
      "            mismoToque && sinEspera && enganchados && window.RACIE10.count() >= 13000;", 1)

c = Doc("CLAUDE.md")
c.rep("`cargarJsPdf()` en segundo plano al entrar con el PIN y `conPdf()` en los 22 puntos que hacen un PDF; v1.62]",
      "`cargarJsPdf()` en segundo plano al entrar con el PIN; los 14 botones de PDF pasan por `conPdf()` y los 7 flujos que emiten y guardan por `listoParaPdf()` antes de tomar el folio; CIE-10 en `CORE_ASSETS`; v1.62]", 1)

# Se guarda al final: si algún reemplazo no cuadra, no queda nada a medias.
for doc in (w, d, s, c):
    doc.save()
