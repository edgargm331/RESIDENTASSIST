# -*- coding: utf-8 -*-
"""TyO Assist v80 · Bloque 4 del Pulido Final (fila 124): flujo guiado del paciente activo (núcleo RAPasos 1.0).

Mismo cambio que MG v1.21 y las demás especialidades:
  · Con un paciente activo en la lista de la guardia, arriba del contenido: «1 Ficha → 2 Escalas → 3 Nota → 4 Receta y cierre»
    con «Siguiente paso: … →»; en el último paso, «Enviar nota al Expediente» (raSendNotaToExpediente, v79).
    Sin paciente no se ve nada: las 5 pestañas quedan libres para consulta rápida.
  · TyO no tiene la HC NOM-004 de RAHCUi: el paso 2 lleva a las escalas (Inicio) y la píldora «Historia clínica» de Notas
    se queda como está.
Sin claves nuevas; no guarda nada; sin cambios clínicos. +1 prueba (110), caché tyo-assist-v80, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_tyo_v80.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/tyo/index.html")
d.rep('<span id="foot-version">v79 Intuitiva</span>', '<span id="foot-version">v80 Intuitiva</span>', 1)
d.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">v79</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v80</span></h3>', 1)
d.rep('      version: "79",\n      versionLabel: "v79 Intuitiva",', '      version: "80",\n      versionLabel: "v80 Intuitiva",', 1)
d.rep("Autodiagnóstico determinístico (109 pruebas)", "Autodiagnóstico determinístico (110 pruebas)", 1)
d.rep("Ejecutar pruebas (109)", "Ejecutar pruebas (110)", 1)

d.rep('  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n', '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-pasos-1.0.css" />\n', 1)
d.rep('  <script src="../../core/ra-sheet-1.0.js"></script>\n', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-pasos-1.0.js"></script>\n', 1)

d.rep('''        syncThumbDockVisibility(tabId);
        window.scrollTo({ top: 0, behavior: "smooth" });
      }''', '''        syncThumbDockVisibility(tabId);
        window.scrollTo({ top: 0, behavior: "smooth" });
        if (raPasos) raPasos.refresh(); /* v80 · barra guiada */
      }''', 1)
d.rep('''        try { renderReceta(); } catch (_) {}
      }

      function renderFichaList() {''', '''        try { renderReceta(); } catch (_) {}
        if (raPasos) raPasos.refresh(); /* v80 · barra guiada */
      }

      function renderFichaList() {''', 1)
d.rep('''      function switchTab(tabId) {''', '''      /* v80 · Bloque 4: barra guiada del paciente activo (RAPasos 1.0). TyO no tiene la HC NOM-004 de RAHCUi: el paso 2 son las
         escalas de Inicio. var: switchTab y updateFichaChip corren antes de montarla (initPasosV80). */
      var raPasos = null;
      function raPasosEtiqueta() {
        const rec = loadFicha();
        if (!rec || !fichaHasData(rec.data)) return "";
        const f = rec.data;
        const edad = f.edad !== "" && Number.isFinite(f.edad) ? f.edad + (f.edadUnidad === "m" ? " m" : " a") : "";
        return [fichaInitials(f.nombre) || "Px", edad].filter(Boolean).join(" · ");
      }
      function initPasosV80() {
        if (!window.RAPasos || raPasos) return;
        const host = document.querySelector("main .tab-panel");
        if (!host) return;
        const mapa = { "tab-calc": "escalas", "tab-urg": "escalas", "tab-notas": "nota", "tab-rx": "receta" };
        raPasos = window.RAPasos.mount({
          host,
          pasos: [
            { id: "ficha", etiqueta: "Ficha", ir: () => openFichaModal() },
            { id: "escalas", etiqueta: "Escalas", ir: () => switchTab("tab-calc") },
            { id: "nota", etiqueta: "Nota", ir: () => switchTab("tab-notas") },
            { id: "receta", etiqueta: "Receta y cierre", ir: () => switchTab("tab-rx") }
          ],
          paciente: raPasosEtiqueta,
          actual: () => { const a = document.querySelector(".tab-panel.active"); return (a && mapa[a.id]) || ""; },
          cierre: { etiqueta: "Enviar nota al Expediente", ir: () => raSendNotaToExpediente() }
        });
      }
      function switchTab(tabId) {''', 1)
d.rep('''        ["Viaje redondo v79", initAtenderV79],
''', '''        ["Viaje redondo v79", initAtenderV79],
        ["Barra guiada v80", initPasosV80],
''', 1)
d.rep('          get "initAtenderV79"() { return initAtenderV79; },', '''          get "initAtenderV79"() { return initAtenderV79; },
          get "raPasos"() { return raPasos; },''', 1)
d.save()

s = Doc("apps/tyo/selftest.js")
T = r'''
        addTest("110. v80 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas → Nota → Receta y cierre con «Enviar nota al Expediente»)",
          (() => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos) return false;
            const prev = localStorage.getItem(FICHA_STORE_KEY);
            const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id : "tab-calc";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false;
            try {
              localStorage.removeItem(FICHA_STORE_KEY);
              raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              saveFichaStore({ activeId: "p_pasos", items: [{ id: "p_pasos", savedAt: Date.now(), ttlHours: 24, data: { nombre: "Juan Prueba", edad: 34, edadUnidad: "a", sexo: "M" } }] });
              switchTab("tab-calc");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "JP · 34 a" &&
                /Escalas/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              switchTab("tab-notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              fin = /Receta y cierre/.test(on()) && /Enviar nota al Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally {
              if (prev === null) localStorage.removeItem(FICHA_STORE_KEY); else localStorage.setItem(FICHA_STORE_KEY, prev);
              switchTab(tabPrev);
            }
            return sinPx && inicio && medio && fin;
          })(), "");'''
i = s.txt.index('addTest("109. v79')
j = s.txt.index('"");', i) + len('"");')
s.txt = s.txt[:j] + T + s.txt[j:]
s.save()

w = Doc("apps/tyo/sw.js")
w.rep('const CACHE_NAME = "tyo-assist-v79";', 'const CACHE_NAME = "tyo-assist-v80";', 1)
w.rep('"../../core/ra-sheet-1.0.js", ', '"../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", ', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "TyO Assist",')
j = h.txt.index('\n        {\n          id:', i) if h.txt.find('\n        {\n          id:', i) != -1 else h.txt.index('\n      ];', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v79"', 'version: "v80"', 1).replace('"109 pruebas"', '"110 pruebas"', 1)
assert nb != blk and 'v80' in nb and '110 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'tyo-assist-v79'") >= 1
e.txt = e.txt.replace("'tyo-assist-v79'", "'tyo-assist-v80'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| tyo | TyO Assist | v79 | 109 |", "| tyo | TyO Assist | v80 | 110 |", 1)
c.rep("+ «Estudiar este tema» `RAStudyLink 1.0`) |\n\n**Fuera de este repo:**",
      "+ «Estudiar este tema» `RAStudyLink 1.0` + flujo guiado del paciente activo [`RAPasos 1.0`: Ficha → Escalas → Nota → Receta y cierre con «Enviar nota al Expediente»]) |\n\n**Fuera de este repo:**", 1)
c.save()
