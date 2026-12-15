# -*- coding: utf-8 -*-
"""Recetario v1.51 · viaje redondo, fase C 3/3 parte 1 (docs/PLAN-VIAJE-REDONDO.md): «Atender en …» también UCI y Radio.

Un solo cambio: UCI v1.17 y Radio v1.19 ya entienden #atender (patch_viaje_redondo_c.py); el selector del Expediente las
ofrece (10 especialidades). La preferida también reconoce Medicina Crítica / Terapia Intensiva y Radiología / Imagen en el
Perfil. En esas dos apps la vuelta es su «Enviar al Expediente» (nota o informe) con el mismo pacienteId.
Sin claves nuevas. +1 prueba (159), tarjeta del Hub, caché receta-assist-v1.51, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.51.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.50</span></h1>', '<h1>Recetario <span class="spec-pill">v1.51</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (158 pruebas)", "Autodiagnóstico determinístico (159 pruebas)", 1)
d.rep('      const ATENDER_APPS = { mg: "MG", gyo: "GyO", mi: "MI", pedi: "Pedi", cx: "Cx", orl: "ORL", derma: "Derma", oftalmo: "Oftalmo" }; /* v1.49–v1.50: fase C */',
      '      const ATENDER_APPS = { mg: "MG", gyo: "GyO", mi: "MI", pedi: "Pedi", cx: "Cx", orl: "ORL", derma: "Derma", oftalmo: "Oftalmo", uci: "UCI", radio: "Radio" }; /* v1.49–v1.51: fase C */', 1)
d.rep('''        if (/cirug/.test(esp)) return "cx";
        return "mg";''', '''        if (/cirug/.test(esp)) return "cx";
        if (/intensiv|critic/.test(esp)) return "uci"; /* v1.51 */
        if (/radiolog|imagen/.test(esp)) return "radio";
        return "mg";''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''          return ok && Object.keys(ATENDER_APPS).length === 8 && prefs.join(",") === "gyo,pedi,mi,cx,mg";''',
      '''          return ok && Object.keys(ATENDER_APPS).length >= 8 && prefs.join(",") === "gyo,pedi,mi,cx,mg";''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("159. v1.51 «Atender en …» también UCI y Radio (10 especialidades); la preferida reconoce Medicina Crítica y Radiología", () => {
          const px = normalizePaciente({ id: "px_vr4", nombres: "Jorge", apellidos: "Prueba", edad: 60, sexo: "M" });
          const ok = ["uci", "radio"].every((k) => { const b = buildAtenderPayload(px, k); return !!b && b.destino === k; });
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          const prefs = [];
          try {
            localStorage.removeItem(kH);
            ["Medicina del Enfermo en Estado Crítico", "Terapia Intensiva", "Imagenología Diagnóstica y Terapéutica", "Radiología"].forEach((e) => { localStorage.setItem(kE, e); prefs.push(atenderAppPreferida()); });
          } finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return ok && Object.keys(ATENDER_APPS).length === 10 && prefs.join(",") === "uci,uci,radio,radio";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.50", "Recetario v1.51", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.50";', 'const CACHE_NAME = "receta-assist-v1.51";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.50"', 'version: "v1.51"', 1).replace('"158 pruebas"', '"159 pruebas"', 1)
assert nb != blk and 'v1.51' in nb and '159 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.50'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.50'", "'receta-assist-v1.51'")
e.rep("Recetario v1.50: 65 plantillas", "Recetario v1.51: 65 plantillas", 1)
e.rep("y 158/158 pruebas (Consultorio Lite", "y 159/159 pruebas (Consultorio Lite", 1)
e.rep("/158\\/158 pruebas aprobadas/", "/159\\/159 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.50 | 158 |", "| receta | Recetario | v1.51 | 159 |", 1)
c.rep("viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma y Oftalmo [«Atender en …» con selector por", "viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI y Radio [«Atender en …» con selector por", 1)
c.save()
