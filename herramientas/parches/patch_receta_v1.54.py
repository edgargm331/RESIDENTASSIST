# -*- coding: utf-8 -*-
"""Recetario v1.54 · viaje redondo, fase C 3/3 parte 2 (docs/PLAN-VIAJE-REDONDO.md): «Atender en Geri», solo con iniciales.

Un solo cambio: Geri v1.26 ya entiende #atender y, como Psiq y Urg, guarda solo iniciales; a Geri también se le mandan solo
las iniciales. La preferida reconoce Geriatría en el Perfil. Sin claves nuevas.
+1 prueba (162), tarjeta del Hub, caché receta-assist-v1.54, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.54.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.53</span></h1>', '<h1>Recetario <span class="spec-pill">v1.54</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (161 pruebas)", "Autodiagnóstico determinístico (162 pruebas)", 1)
d.rep('psiq: "Psiq", urg: "Urg" }; /* v1.49–v1.53: fase C */', 'psiq: "Psiq", urg: "Urg", geri: "Geri" }; /* v1.49–v1.54: fase C */', 1)
d.rep('''            /* v1.52–v1.53: Psiq y Urg guardan solo iniciales; a ellas se les mandan solo las iniciales */
            nombre: destino === "psiq" || destino === "urg"''', '''            /* v1.52–v1.54: Psiq, Urg y Geri guardan solo iniciales; a ellas se les mandan solo las iniciales */
            nombre: destino === "psiq" || destino === "urg" || destino === "geri"''', 1)
d.rep('''        if (/urgenc/.test(esp)) return "urg"; /* v1.53 */''', '''        if (/urgenc/.test(esp)) return "urg"; /* v1.53 */
        if (/geriatr/.test(esp)) return "geri"; /* v1.54 */''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''!/José|López/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length === 12 && pref === "urg";''',
      '''!/José|López/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length >= 12 && pref === "urg";''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("162. v1.54 «Atender en Geri» manda solo iniciales (Geri no guarda nombres); la preferida reconoce Geriatría", () => {
          const px = normalizePaciente({ id: "px_vr10", nombres: "María", apellidos: "García Ruiz", edad: 82, sexo: "F" });
          const b = buildAtenderPayload(px, "geri");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Geriatría"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "geri" && b.paciente.nombre === "M.G.R." && !/María|García/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length === 13 && pref === "geri";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.53", "Recetario v1.54", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.53";', 'const CACHE_NAME = "receta-assist-v1.54";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.53"', 'version: "v1.54"', 1).replace('"161 pruebas"', '"162 pruebas"', 1)
assert nb != blk and 'v1.54' in nb and '162 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.53'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.53'", "'receta-assist-v1.54'")
e.rep("Recetario v1.53: 65 plantillas", "Recetario v1.54: 65 plantillas", 1)
e.rep("y 161/161 pruebas (Consultorio Lite", "y 162/162 pruebas (Consultorio Lite", 1)
e.rep("/161\\/161 pruebas aprobadas/", "/162\\/162 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.53 | 161 |", "| receta | Recetario | v1.54 | 162 |", 1)
c.rep("viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio, Psiq y Urg [a Psiq y Urg solo iniciales;",
      "viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio, Psiq, Urg y Geri [a Psiq, Urg y Geri solo iniciales;", 1)
c.save()
