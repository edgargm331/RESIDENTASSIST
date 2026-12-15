# -*- coding: utf-8 -*-
"""MG Assist v1.21 · Bloque 4 del Pulido Final (fila 124): flujo guiado del paciente activo (piloto).

Un solo cambio, el flujo guiado de la consulta:
  · Con un paciente activo, arriba del contenido aparece «1 Ficha → 2 Escalas / HC → 3 Nota → 4 Receta y cierre» con el
    botón «Siguiente paso: … →»; en el último paso, el cierre es «Guardar consulta en Expediente» (v1.20).
    Sin paciente activo no se ve nada nuevo: las 5 pestañas quedan libres como siempre.
    Paso actual: Inicio y Urgencias = Escalas / HC (ahí están las escalas); Notas = Nota; Recetas = Receta y cierre.
    1 Ficha abre la ficha; 2 Escalas / HC abre la Historia Clínica NOM-004; 3 y 4 cambian de pestaña.
  · La píldora «Historia Clínica» de Notas ya no hace una nota libre duplicada: abre la Historia Clínica NOM-004 del
    paciente activo (sin paciente, abre la ficha primero).
La barra es un núcleo nuevo compartido (core/ra-pasos-1.0.js + .css, RAPasos 1.0) para llevarla a las demás especialidades.
Sin claves nuevas; no guarda nada; sin cambios clínicos. +1 prueba (157), núcleo en la caché de MG, tarjeta del Hub,
caché mg-assist-v1.21, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_mg_v1.21.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/mg/index.html")
d.rep("MG Assist v1.20", "MG Assist v1.21", 3)
d.rep('<span class="spec-pill">MG · v1.20</span>', '<span class="spec-pill">MG · v1.21</span>', 1)
d.rep("Autodiagnóstico determinístico (156 pruebas)", "Autodiagnóstico determinístico (157 pruebas)", 1)
d.rep("Ejecutar pruebas (156", "Ejecutar pruebas (157", 1)
d.rep('const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.20", prefix: "ra_v1_" };',
      'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.21", prefix: "ra_v1_" };', 1)

d.rep('  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n', '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-pasos-1.0.css" />\n', 1)
d.rep('  <script src="../../core/ra-sheet-1.0.js"></script>\n', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-pasos-1.0.js"></script>\n', 1)

# Píldora «Historia Clínica» -> HC NOM-004 (sin data-ntipo: ya no es un tipo de nota libre)
d.rep('          <button type="button" class="pill" data-ntipo="Historia Clínica">Historia Clínica</button>\n',
      '          <button type="button" class="pill" id="btn-nota-hc" title="Abre la Historia Clínica NOM-004 del paciente activo">Historia Clínica NOM-004</button>\n', 1)
d.rep('      document.querySelectorAll("#nota-type-pills .pill").forEach((p) => p.addEventListener("click", () => {',
      '      document.querySelectorAll("#nota-type-pills .pill[data-ntipo]").forEach((p) => p.addEventListener("click", () => {', 1)
d.rep('''        $("nota-ref-extra").style.display = activeNotaTipo === "Referencia" ? "grid" : "none";
      }));
''', '''        $("nota-ref-extra").style.display = activeNotaTipo === "Referencia" ? "grid" : "none";
      }));
      /* v1.21 · Bloque 4: la píldora «Historia Clínica» abre la HC NOM-004 del paciente activo (sin nota libre duplicada). */
      $("btn-nota-hc").addEventListener("click", () => {
        const f = getActiveFicha();
        if (f) { hcAbrir(f.id); return; }
        openFichaModal();
        showToast("Primero la ficha del paciente; después «Historia clínica» abre la NOM-004.");
      });
''', 1)

# Refrescar la barra al cambiar de pestaña y de paciente
d.rep('''        if (btn) btn.classList.add("active");
        window.scrollTo({ top: 0, behavior: "smooth" });
      }''', '''        if (btn) btn.classList.add("active");
        window.scrollTo({ top: 0, behavior: "smooth" });
        if (raPasos) raPasos.refresh(); /* v1.21 · barra guiada */
      }''', 1)
d.rep('''        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en turno" : "Sin pacientes capturados";
      }''', '''        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en turno" : "Sin pacientes capturados";
        if (raPasos) raPasos.refresh(); /* v1.21 · barra guiada */
      }''', 1)
d.rep('''      function switchTab(tabId) {''', '''      /* v1.21 · Bloque 4: barra guiada del paciente activo (RAPasos 1.0). var: switchTab y updatePxIndicators corren antes de montarla. */
      var raPasos = null;
      function raPasosMontar() {
        if (!window.RAPasos || raPasos) return;
        const host = document.querySelector("main .tab-panel");
        if (!host) return;
        raPasos = window.RAPasos.mount({
          host,
          pasos: [
            { id: "ficha", etiqueta: "Ficha", ir: () => openFichaModal() },
            { id: "hc", etiqueta: "Escalas / HC", ir: () => { const f = getActiveFicha(); if (f) hcAbrir(f.id); else switchTab("tab-calc"); } },
            { id: "nota", etiqueta: "Nota", ir: () => switchTab("tab-notas") },
            { id: "receta", etiqueta: "Receta y cierre", ir: () => switchTab("tab-rx") }
          ],
          paciente: () => { const f = getActiveFicha(); return f ? initialsOf(f.nombre) + (f.edad ? " · " + f.edad + " a" : "") : ""; },
          actual: () => {
            const a = document.querySelector(".tab-panel.active"), id = a ? a.id : "";
            return id === "tab-notas" ? "nota" : id === "tab-rx" ? "receta" : (id === "tab-calc" || id === "tab-urg") ? "hc" : "";
          },
          cierre: { etiqueta: "Guardar consulta en Expediente", ir: () => raGuardarConsultaCompleta() }
        });
      }
      function switchTab(tabId) {''', 1)
d.rep('''      raAtenderHash(); /* v1.20 · «Atender en MG» desde el Expediente del Recetario */''', '''      raPasosMontar(); /* v1.21 · barra guiada del paciente activo */
      raAtenderHash(); /* v1.20 · «Atender en MG» desde el Expediente del Recetario */''', 1)
d.rep('          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },', '''          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },
          get "raPasos"() { return raPasos; },
          get "switchTab"() { return switchTab; },''', 1)
d.save()

s = Doc("apps/mg/selftest.js")
m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
assert m, "mg: no encontré el final del arreglo de pruebas"
s.txt = s.txt[:m.start()] + '''}],
          ["v1.21 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas/HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos) return false;
            const pill = $("btn-nota-hc");
            if (!pill || pill.dataset.ntipo || !/NOM-004/.test(pill.textContent)) return false;
            const svF = fichas, svA = activeFichaId;
            const panelActivo = document.querySelector(".tab-panel.active"), idActivo = panelActivo ? panelActivo.id : "tab-calc";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, nota = false, receta = false;
            try {
              fichas = []; activeFichaId = null; raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              fichas = [{ id: "px_pasos", nombre: "Juan Prueba", edad: 34 }]; activeFichaId = "px_pasos";
              switchTab("tab-calc");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "JP · 34 a" &&
                /Escalas \\/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              switchTab("tab-notas");
              nota = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              receta = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && nota && receta;
          }]
''' + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
s.save()

w = Doc("apps/mg/sw.js")
w.rep("MG Assist v1.20", "MG Assist v1.21", 1)
w.rep('const CACHE_NAME = "mg-assist-v1.20";', 'const CACHE_NAME = "mg-assist-v1.21";', 1)
w.rep('"../../core/ra-sheet-1.0.js", ', '"../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", ', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "mg",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.20"', 'version: "v1.21"', 1).replace('"156 pruebas"', '"157 pruebas"', 1)
assert nb != blk and 'v1.21' in nb and '157 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'mg-assist-v1.20'") >= 1
e.txt = e.txt.replace("'mg-assist-v1.20'", "'mg-assist-v1.21'")
e.rep("RAStudyLink 1.0, plantillas.js y catalogo.js', ['/core/ra-core-1.2.js',",
      "RAStudyLink 1.0, la barra guiada (ra-pasos-1.0 .js y .css), plantillas.js y catalogo.js', ['/core/ra-core-1.2.js', '/core/ra-pasos-1.0.js', '/core/ra-pasos-1.0.css',", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.20 | 156 |", "| mg | MG Assist | v1.21 | 157 |", 1)
c.rep("«Guardar consulta completa en Expediente»], cita FDA/UE rosuvastatina TFG < 30)",
      "«Guardar consulta completa en Expediente»] + flujo guiado del paciente activo [`core/ra-pasos-1.0.js` RAPasos 1.0: Ficha → Escalas/HC → Nota → Receta y cierre con «Siguiente paso»; la píldora «Historia Clínica» de Notas abre la HC NOM-004; piloto del Bloque 4], cita FDA/UE rosuvastatina TFG < 30)", 1)
c.rep("calendario/recordatorios (`core/ra-ritmo-1.0.js`),",
      "calendario/recordatorios (`core/ra-ritmo-1.0.js`), barra guiada del paciente activo (`core/ra-pasos-1.0.js` + `.css`, RAPasos 1.0; piloto en MG, Bloque 4),", 1)
c.save()
