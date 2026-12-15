# -*- coding: utf-8 -*-
"""Recetario v1.55 · viaje redondo, fase C 3/3 parte 2 (docs/PLAN-VIAJE-REDONDO.md): «Atender en Anest», solo con iniciales.

Un solo cambio: Anest v1.27 ya entiende #atender y guarda solo iniciales; a Anest también se le mandan solo las iniciales.
La preferida reconoce Anestesiología en el Perfil. Sin claves nuevas.
+1 prueba (163), tarjeta del Hub, caché receta-assist-v1.55, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.55.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.54</span></h1>', '<h1>Recetario <span class="spec-pill">v1.55</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (162 pruebas)", "Autodiagnóstico determinístico (163 pruebas)", 1)
d.rep('urg: "Urg", geri: "Geri" }; /* v1.49–v1.54: fase C */', 'urg: "Urg", geri: "Geri", anest: "Anest" }; /* v1.49–v1.55: fase C */', 1)
d.rep('''            /* v1.52–v1.54: Psiq, Urg y Geri guardan solo iniciales; a ellas se les mandan solo las iniciales */
            nombre: destino === "psiq" || destino === "urg" || destino === "geri"''', '''            /* v1.52–v1.55: Psiq, Urg, Geri y Anest guardan solo iniciales; a ellas se les mandan solo las iniciales */
            nombre: destino === "psiq" || destino === "urg" || destino === "geri" || destino === "anest"''', 1)
d.rep('''        if (/geriatr/.test(esp)) return "geri"; /* v1.54 */''', '''        if (/geriatr/.test(esp)) return "geri"; /* v1.54 */
        if (/anestesi/.test(esp)) return "anest"; /* v1.55 */''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''!/María|García/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length === 13 && pref === "geri";''',
      '''!/María|García/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length >= 13 && pref === "geri";''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("163. v1.55 «Atender en Anest» manda solo iniciales (Anest no guarda nombres); la preferida reconoce Anestesiología", () => {
          const px = normalizePaciente({ id: "px_vr12", nombres: "Laura", apellidos: "Martínez", edad: 52, sexo: "F" });
          const b = buildAtenderPayload(px, "anest");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Anestesiología"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "anest" && b.paciente.nombre === "L.M." && !/Laura|Martínez/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length === 14 && pref === "anest";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.54", "Recetario v1.55", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.54";', 'const CACHE_NAME = "receta-assist-v1.55";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.54"', 'version: "v1.55"', 1).replace('"162 pruebas"', '"163 pruebas"', 1)
assert nb != blk and 'v1.55' in nb and '163 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.54'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.54'", "'receta-assist-v1.55'")
e.rep("Recetario v1.54: 65 plantillas", "Recetario v1.55: 65 plantillas", 1)
e.rep("y 162/162 pruebas (Consultorio Lite", "y 163/163 pruebas (Consultorio Lite", 1)
e.rep("/162\\/162 pruebas aprobadas/", "/163\\/163 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.54 | 162 |", "| receta | Recetario | v1.55 | 163 |", 1)
c.rep("viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio, Psiq, Urg y Geri [a Psiq, Urg y Geri solo iniciales;",
      "viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio, Psiq, Urg, Geri y Anest [a Psiq, Urg, Geri y Anest solo iniciales;", 1)
c.save()
