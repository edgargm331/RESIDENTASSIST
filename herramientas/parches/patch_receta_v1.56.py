# -*- coding: utf-8 -*-
"""Recetario v1.56 · viaje redondo completo (docs/PLAN-VIAJE-REDONDO.md): «Atender en TyO», la especialidad 15 de 15.

Un solo cambio: TyO v79 ya entiende #atender. TyO guarda el nombre completo, así que se le manda el nombre (como a MG).
La preferida reconoce Traumatología y Ortopedia en el Perfil. Sin claves nuevas.
+1 prueba (164), tarjeta del Hub, caché receta-assist-v1.56, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.56.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.55</span></h1>', '<h1>Recetario <span class="spec-pill">v1.56</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (163 pruebas)", "Autodiagnóstico determinístico (164 pruebas)", 1)
d.rep('geri: "Geri", anest: "Anest" }; /* v1.49–v1.55: fase C */', 'geri: "Geri", anest: "Anest", tyo: "TyO" }; /* v1.49–v1.56: fase C completa */', 1)
d.rep('''        if (/anestesi/.test(esp)) return "anest"; /* v1.55 */''', '''        if (/anestesi/.test(esp)) return "anest"; /* v1.55 */
        if (/traumatolog|ortoped/.test(esp)) return "tyo"; /* v1.56 */''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''!/Laura|Martínez/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length === 14 && pref === "anest";''',
      '''!/Laura|Martínez/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length >= 14 && pref === "anest";''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("164. v1.56 «Atender en TyO» (15 de 15 especialidades): TyO recibe el nombre completo; la preferida reconoce Traumatología y Ortopedia", () => {
          const px = normalizePaciente({ id: "px_vr15", nombres: "Ana", apellidos: "Ruiz Prueba", edad: 40, sexo: "F" });
          const b = buildAtenderPayload(px, "tyo");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Traumatología y Ortopedia"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "tyo" && b.paciente.nombre === "Ana Ruiz Prueba" && Object.keys(ATENDER_APPS).length === 15 && pref === "tyo";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.55", "Recetario v1.56", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.55";', 'const CACHE_NAME = "receta-assist-v1.56";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.55"', 'version: "v1.56"', 1).replace('"163 pruebas"', '"164 pruebas"', 1)
assert nb != blk and 'v1.56' in nb and '164 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.55'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.55'", "'receta-assist-v1.56'")
e.rep("Recetario v1.55: 65 plantillas", "Recetario v1.56: 65 plantillas", 1)
e.rep("y 163/163 pruebas (Consultorio Lite", "y 164/164 pruebas (Consultorio Lite", 1)
e.rep("/163\\/163 pruebas aprobadas/", "/164\\/164 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.55 | 163 |", "| receta | Recetario | v1.56 | 164 |", 1)
c.rep("viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio, Psiq, Urg, Geri y Anest [a Psiq, Urg, Geri y Anest solo iniciales;",
      "viaje redondo con las 15 especialidades [a Psiq, Urg, Geri y Anest solo iniciales;", 1)
c.save()
