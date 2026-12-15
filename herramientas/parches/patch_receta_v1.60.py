# -*- coding: utf-8 -*-
"""Recetario v1.60 · Lo que la Historia clínica trajo de la especialidad se ve en el PDF y en el Expediente.

Con la fase D, la HC del Expediente puede traer el apartado propio de la especialidad (`extensiones[app]` de RAHCUi:
antecedentes perinatales y vacunas en Pedi, gineco-obstétricos en GyO, exploración ORL / ocular, riesgo y examen mental en
Psiq, VGI en Geri, valoración preanestésica en Anest…). Una parte ya se copiaba a las secciones comunes, pero el resto solo
vivía en la extensión: el PDF NOM-004 del Recetario no lo imprimía y en el Expediente no se veía de dónde venía la HC.

Un solo cambio (visibilidad, sin tocar datos):
  · El PDF de la HC agrega, después de las secciones comunes, el apartado de cada especialidad con sus mismas etiquetas
    (`RAHCUi.getProfile(app)`, igual que imprime la propia especialidad). Se carga core/ra-hc-ui-1.0.js (no lee ni escribe
    almacenamiento al cargarse) y entra a la caché del Recetario.
  · En la línea de tiempo del Expediente, la HC dice «Desde <App>» si se integró de una especialidad y «Con el apartado de
    <App>» si trae su extensión.
Sin claves nuevas; sin cambios clínicos. +1 prueba (168), caché receta-assist-v1.60, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.60.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.59</span></h1>', '<h1>Recetario <span class="spec-pill">v1.60</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (167 pruebas)", "Autodiagnóstico determinístico (168 pruebas)", 1)
d.rep('  <script src="../../core/ra-hc-1.0.js"></script>\n', '  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>\n', 1)

d.rep("      function buildHcPdfDoc(", '''      /* v1.60 · Apartado propio de cada especialidad que trae la HC (extensiones[app] de RAHCUi), con las mismas etiquetas con
         las que lo imprime la especialidad. Las extensiones propias del Recetario (contacto, pa, …) no tienen perfil y se saltan. */
      function hcEspecialidadFilas(hcDoc) {
        const ext = hcDoc && hcDoc.extensiones && typeof hcDoc.extensiones === "object" ? hcDoc.extensiones : {};
        const U = window.RAHCUi;
        if (!U || typeof U.getProfile !== "function") return [];
        const out = [];
        Object.keys(ext).forEach((app) => {
          const prof = U.getProfile(app), src = ext[app];
          if (!prof || !Array.isArray(prof.campos) || !src || typeof src !== "object") return;
          const filas = [];
          prof.campos.forEach((f) => {
            const v = src[f.k], s = v === null || v === undefined ? "" : String(v).trim();
            if (s) filas.push([f.lbl, s]);
          });
          if (filas.length) out.push({ app, appNombre: NOTA_APPS[app] || app, titulo: prof.titulo, filas });
        });
        return out;
      }
      function buildHcPdfDoc(''', 1)

d.rep('        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · Historia clínica");',
      '''        hcEspecialidadFilas(hcDoc).forEach((b) => pdfField(ctx, b.titulo, b.filas.map(([l, v]) => l + ": " + v).join("\\n"))); /* v1.60 */
        return pdfDocFinish(ctx, sigDataUrl, "NOM-004-SSA3-2012 · Historia clínica");''', 1)

d.rep('''            resumen: [paMot, hImc ? "IMC " + hImc : ""].filter(Boolean).join(" — "),
            estado: "registrada", raw: hcDoc''',
      '''            resumen: [paMot, hImc ? "IMC " + hImc : "", hDesde ? "Desde " + hDesde : "", hEsp.length ? "Con el apartado de " + hEsp.join(", ") : ""].filter(Boolean).join(" — "),
            estado: "registrada", raw: hcDoc''', 1)
d.rep('''          const paMot = (hcDoc.extensiones && hcDoc.extensiones.pa && hcDoc.extensiones.pa.motivo) || (hcDoc.padecimientoActual && hcDoc.padecimientoActual.texto) || "";
          out.push({
            tipoEv: "hc",''',
      '''          const paMot = (hcDoc.extensiones && hcDoc.extensiones.pa && hcDoc.extensiones.pa.motivo) || (hcDoc.padecimientoActual && hcDoc.padecimientoActual.texto) || "";
          const hInt = hcDoc.extra && hcDoc.extra.integradoDesde; /* v1.60 · de dónde vino y qué apartado de especialidad trae */
          const hDesde = hInt && hInt.app ? NOTA_APPS[hInt.app] || hInt.app : "";
          const hEsp = hcEspecialidadFilas(hcDoc).map((b) => b.appNombre);
          out.push({
            tipoEv: "hc",''', 1)

d.rep('          get "hcAlergiaNegada"() { return hcAlergiaNegada; },\n', '          get "hcAlergiaNegada"() { return hcAlergiaNegada; },\n          get "hcEspecialidadFilas"() { return hcEspecialidadFilas; },\n', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("168. v1.60 La HC muestra el apartado de la especialidad (etiquetas de RAHCUi) en el PDF y en el Expediente («Desde Pedi Assist», «Con el apartado de …»)", () => {
          if (!window.RAHC || !window.RAHCUi || !window.jspdf) return false;
          const m = { nombre: "Dra. Elena Ruiz", tituloProf: "Médica Cirujana", cedula: "11223344", especialidad: "Pediatría", cedulaEsp: "", titulo: "UNAM", unidad: "Consultorio", domicilio: "Centro", tel: "4450000000" };
          const px = { id: "px_v160", nombres: "Leo", apellidos: "Prueba", edad: 2, sexo: "M", identificacion: { iniciales: "LP" } };
          const base = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_v160", nombre: "Leo Prueba", iniciales: "LP", edad: 2, sexo: "M", folio: "HC-000001", medico: m });
          base.estadoSecciones.padecimientoActual = "positivo"; base.padecimientoActual.texto = "Tos de 3 días";
          const conExt = JSON.parse(JSON.stringify(base));
          conExt.extensiones.pedi = { peso_nac: "3100", sdg_nac: "39", vacunas: "Esquema completo para la edad" };
          conExt.extensiones.contacto = { tel: "4450000000" };
          conExt.extra = { integradoDesde: { app: "pedi", version: "1.35", fecha: "2026-12-15T10:00:00", modo: "nueva" } };
          const filas = hcEspecialidadFilas(conExt);
          const pdfSin = buildHcPdfDoc(base, px, null, "marino", {}), pdfCon = buildHcPdfDoc(conExt, px, null, "marino", {});
          const tl = buildPatientTimeline("px_v160", "todo", { hc: { px_v160: conExt }, notas: [], recetas: [], estudios: [], refs: [], agenda: [], consents: [], resultados: [] });
          const ev = tl.find((e) => e.tipoEv === "hc");
          return filas.length === 1 && filas[0].app === "pedi" && filas[0].appNombre === "Pedi Assist" && /perinatal/i.test(filas[0].titulo) &&
            filas[0].filas.some(([l, v]) => /Peso al nacer/.test(l) && v === "3100") && hcEspecialidadFilas(base).length === 0 && hcEspecialidadFilas(null).length === 0 &&
            !!pdfCon && pdfCon.output("arraybuffer").byteLength > pdfSin.output("arraybuffer").byteLength &&
            !!ev && /Desde Pedi Assist/.test(ev.resumen) && /Con el apartado de Pedi Assist/.test(ev.resumen);
        });
        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.59", "Recetario v1.60", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.59";', 'const CACHE_NAME = "receta-assist-v1.60";', 1)
w.rep('  "../../core/ra-hc-1.0.js",\n', '  "../../core/ra-hc-1.0.js",\n  "../../core/ra-hc-ui-1.0.js",\n', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.59"', 'version: "v1.60"', 1).replace('"167 pruebas"', '"168 pruebas"', 1)
assert nb != blk and 'v1.60' in nb and '168 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.59'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.59'", "'receta-assist-v1.60'")
e.rep("Recetario v1.59: 65 plantillas", "Recetario v1.60: 65 plantillas", 1)
e.rep("y 167/167 pruebas (Consultorio Lite", "y 168/168 pruebas (Consultorio Lite", 1)
e.rep("/167\\/167 pruebas aprobadas/", "/168\\/168 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.59 | 167 |", "| receta | Recetario | v1.60 | 168 |", 1)
c.rep("«Ninguna» en alergias = negadas, v1.59]",
      "«Ninguna» en alergias = negadas, v1.59; el apartado de la especialidad sale en el PDF y en el Expediente con las etiquetas de `RAHCUi`, v1.60]", 1)
c.save()
