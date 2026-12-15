# -*- coding: utf-8 -*-
"""Recetario v1.50 · viaje redondo, fase C 2/3 (docs/PLAN-VIAJE-REDONDO.md): «Atender en …» también GyO, MI, Pedi y Cx.

Un solo cambio: GyO v1.29, MI v1.29, Pedi v1.33 y Cx v1.29 ya entienden #atender (patch_viaje_redondo_b.py), así que el
selector del Expediente las ofrece. La preferida por defecto también reconoce Ginecología/Obstetricia, Pediatría, Medicina
Interna y Cirugía en la especialidad del Perfil. La prueba 157 deja de exigir un orden fijo de la lista.
Sin claves nuevas. +1 prueba (158), tarjeta del Hub, caché receta-assist-v1.50, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.50.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.49</span></h1>', '<h1>Recetario <span class="spec-pill">v1.50</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (157 pruebas)", "Autodiagnóstico determinístico (158 pruebas)", 1)
d.rep('      const ATENDER_APPS = { mg: "MG", orl: "ORL", derma: "Derma", oftalmo: "Oftalmo" }; /* v1.49: fase C */',
      '      const ATENDER_APPS = { mg: "MG", gyo: "GyO", mi: "MI", pedi: "Pedi", cx: "Cx", orl: "ORL", derma: "Derma", oftalmo: "Oftalmo" }; /* v1.49–v1.50: fase C */', 1)
d.rep('''        if (/oftalm/.test(esp)) return "oftalmo";
        return "mg";''', '''        if (/oftalm/.test(esp)) return "oftalmo";
        if (/gineco|obstet/.test(esp)) return "gyo"; /* v1.50 */
        if (/pediatr/.test(esp)) return "pedi";
        if (/interna/.test(esp)) return "mi";
        if (/cirug/.test(esp)) return "cx";
        return "mg";''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''          return Object.keys(ATENDER_APPS).join(",") === "mg,orl,derma,oftalmo" && destinos === "mg,orl,derma,oftalmo" && buildAtenderPayload(px, "psiq") === null &&''',
      '''          return ["mg", "orl", "derma", "oftalmo"].every((x) => Object.prototype.hasOwnProperty.call(ATENDER_APPS, x)) && destinos === "mg,orl,derma,oftalmo" && buildAtenderPayload(px, "psiq") === null &&''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("158. v1.50 «Atender en …» también GyO, MI, Pedi y Cx; la preferida reconoce su especialidad en el Perfil", () => {
          const px = normalizePaciente({ id: "px_vr3", nombres: "Rosa", apellidos: "Prueba", edad: 30, sexo: "F" });
          const ocho = ["mg", "gyo", "mi", "pedi", "cx", "orl", "derma", "oftalmo"];
          const ok = ocho.every((k) => { const b = buildAtenderPayload(px, k); return !!b && b.destino === k; });
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          const prefs = [];
          try {
            localStorage.removeItem(kH);
            ["Ginecología y Obstetricia", "Pediatría", "Medicina Interna", "Cirugía General", "Medicina Familiar"].forEach((e) => { localStorage.setItem(kE, e); prefs.push(atenderAppPreferida()); });
          } finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return ok && Object.keys(ATENDER_APPS).length === 8 && prefs.join(",") === "gyo,pedi,mi,cx,mg";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.49", "Recetario v1.50", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.49";', 'const CACHE_NAME = "receta-assist-v1.50";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.49"', 'version: "v1.50"', 1).replace('"157 pruebas"', '"158 pruebas"', 1)
assert nb != blk and 'v1.50' in nb and '158 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.49'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.49'", "'receta-assist-v1.50'")
e.rep("Recetario v1.49: 65 plantillas", "Recetario v1.50: 65 plantillas", 1)
e.rep("y 157/157 pruebas (Consultorio Lite", "y 158/158 pruebas (Consultorio Lite", 1)
e.rep("/157\\/157 pruebas aprobadas/", "/158\\/158 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.49 | 157 |", "| receta | Recetario | v1.50 | 158 |", 1)
c.rep("viaje redondo con MG, ORL, Derma y Oftalmo [«Atender en …» con selector por", "viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma y Oftalmo [«Atender en …» con selector por", 1)
c.save()
