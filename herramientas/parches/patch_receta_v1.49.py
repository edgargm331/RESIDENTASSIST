# -*- coding: utf-8 -*-
"""Recetario v1.49 · viaje redondo, fase C (docs/PLAN-VIAJE-REDONDO.md): «Atender en …» también ORL, Derma y Oftalmo.

Un solo cambio: ORL v1.24, Derma v1.16 y Oftalmo v1.23 ya entienden #atender (patch_viaje_redondo_a.py), así que el
Expediente ofrece elegir dónde atender: un selector junto al botón («Atender en ORL»). Por defecto, la especialidad donde
«Grabar consulta» abre el Escriba (ra_v1_hub_escriba_app) si está en la lista; si no, la del Perfil (otorrino, dermato u
oftalmo) y, si no, MG. La elección no se guarda (sin claves nuevas). Mismo contrato ra-atender 1.0.0.
+1 prueba (157), tarjeta del Hub, caché receta-assist-v1.49, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.49.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.48</span></h1>', '<h1>Recetario <span class="spec-pill">v1.49</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (156 pruebas)", "Autodiagnóstico determinístico (157 pruebas)", 1)

d.rep('''        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-atender">Atender en MG</button>
''', '''        <button type="button" class="btn btn-secondary btn-sm" id="btn-exp-atender">Atender en MG</button>
        <select id="exp-atender-app" class="exp-atender-app" aria-label="Especialidad donde atender a este paciente"></select>
''', 1)
d.rep("    /* v1.47 · Código QR del enlace de citas */\n", '''    /* v1.49 · selector de especialidad para «Atender en …» */
    .exp-atender-app { width: auto; min-height: 34px; padding: 4px 28px 4px 10px; font-size: 12.5px; border-radius: 9px; }
    /* v1.47 · Código QR del enlace de citas */
''', 1)

d.rep('      const ATENDER_APPS = { mg: "MG" };', '''      const ATENDER_APPS = { mg: "MG", orl: "ORL", derma: "Derma", oftalmo: "Oftalmo" }; /* v1.49: fase C */
      /* v1.49 · por defecto: donde «Grabar consulta» abre el Escriba (Hub), si no la especialidad del Perfil, si no MG */
      function atenderAppPreferida() {
        let pref = "";
        try { pref = String(localStorage.getItem("ra_v1_hub_escriba_app") || ""); } catch (_) {}
        if (Object.prototype.hasOwnProperty.call(ATENDER_APPS, pref)) return pref;
        const esp = String((readMedico() || {}).especialidad || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase();
        if (/otorrino/.test(esp)) return "orl";
        if (/dermat/.test(esp)) return "derma";
        if (/oftalm/.test(esp)) return "oftalmo";
        return "mg";
      }
      function renderAtenderUi() {
        const sel = $("exp-atender-app"), btn = $("btn-exp-atender");
        if (!sel || !btn) return;
        if (!sel.options.length) {
          Object.keys(ATENDER_APPS).forEach((k) => { const o = document.createElement("option"); o.value = k; o.textContent = ATENDER_APPS[k]; sel.appendChild(o); });
          sel.value = atenderAppPreferida();
        }
        btn.textContent = "Atender en " + (ATENDER_APPS[sel.value] || "MG");
      }''', 1)
d.rep('''        const b = buildAtenderPayload(px, "mg");
        if (!b) { showToast("Abre primero el expediente de un paciente."); return; }
        try { sessionStorage.setItem(ATENDER_KEY, JSON.stringify(b)); }
        catch (_) { showToast("Este navegador no permite pasar el paciente a la especialidad."); return; }
        window.location.assign("../mg/#atender");
      });''', '''        const destino = $("exp-atender-app") && $("exp-atender-app").value ? $("exp-atender-app").value : "mg"; /* v1.49 */
        const b = buildAtenderPayload(px, destino);
        if (!b) { showToast("Abre primero el expediente de un paciente."); return; }
        try { sessionStorage.setItem(ATENDER_KEY, JSON.stringify(b)); }
        catch (_) { showToast("Este navegador no permite pasar el paciente a la especialidad."); return; }
        window.location.assign("../" + destino + "/#atender");
      });
      $("exp-atender-app").addEventListener("change", renderAtenderUi);''', 1)
d.rep('''        $("modal-expediente").classList.add("open");
        renderExpediente(); /* v1.37 · la ficha se pinta al abrir (antes salía vacía hasta el siguiente renderAll) */''', '''        $("modal-expediente").classList.add("open");
        renderExpediente(); /* v1.37 · la ficha se pinta al abrir (antes salía vacía hasta el siguiente renderAll) */
        renderAtenderUi(); /* v1.49 */''', 1)
d.rep('          get "buildAtenderPayload"() { return buildAtenderPayload; },', '''          get "buildAtenderPayload"() { return buildAtenderPayload; },
          get "ATENDER_APPS"() { return ATENDER_APPS; },
          get "atenderAppPreferida"() { return atenderAppPreferida; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("157. v1.49 «Atender en …» también ORL, Derma y Oftalmo: selector en el Expediente y preferida desde el Hub o el Perfil", () => {
          const px = normalizePaciente({ id: "px_vr2", nombres: "Luis", apellidos: "Prueba", edad: 50, sexo: "M" });
          const destinos = ["mg", "orl", "derma", "oftalmo"].map((k) => { const b = buildAtenderPayload(px, k); return b ? b.destino : ""; }).join(",");
          const k = "ra_v1_hub_escriba_app", prev = localStorage.getItem(k);
          let pref = "", prefNo = "";
          try {
            localStorage.setItem(k, "derma"); pref = atenderAppPreferida();
            localStorage.setItem(k, "psiq"); prefNo = atenderAppPreferida();
          } finally { if (prev === null) localStorage.removeItem(k); else localStorage.setItem(k, prev); }
          return Object.keys(ATENDER_APPS).join(",") === "mg,orl,derma,oftalmo" && destinos === "mg,orl,derma,oftalmo" && buildAtenderPayload(px, "psiq") === null &&
            pref === "derma" && Object.prototype.hasOwnProperty.call(ATENDER_APPS, prefNo) && !!document.getElementById("exp-atender-app");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.48", "Recetario v1.49", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.48";', 'const CACHE_NAME = "receta-assist-v1.49";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.48"', 'version: "v1.49"', 1).replace('"156 pruebas"', '"157 pruebas"', 1)
assert nb != blk and 'v1.49' in nb and '157 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.48'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.48'", "'receta-assist-v1.49'")
e.rep("Recetario v1.48: 65 plantillas", "Recetario v1.49: 65 plantillas", 1)
e.rep("y 156/156 pruebas (Consultorio Lite", "y 157/157 pruebas (Consultorio Lite", 1)
e.rep("/156\\/156 pruebas aprobadas/", "/157\\/157 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.48 | 156 |", "| receta | Recetario | v1.49 | 157 |", 1)
c.rep("viaje redondo con MG [«Atender en MG» por", "viaje redondo con MG, ORL, Derma y Oftalmo [«Atender en …» con selector por", 1)
c.save()
