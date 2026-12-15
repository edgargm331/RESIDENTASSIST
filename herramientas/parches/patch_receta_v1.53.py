# -*- coding: utf-8 -*-
"""Recetario v1.53 · viaje redondo, fase C 3/3 parte 2 (docs/PLAN-VIAJE-REDONDO.md): «Atender en Urg», solo con iniciales.

Un solo cambio: Urg v1.24 ya entiende #atender y, como Psiq, guarda solo iniciales; a Urg también se le mandan solo
las iniciales. La preferida reconoce Urgencias en el Perfil. Sin claves nuevas.
+1 prueba (161), tarjeta del Hub, caché receta-assist-v1.53, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.53.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.52</span></h1>', '<h1>Recetario <span class="spec-pill">v1.53</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (160 pruebas)", "Autodiagnóstico determinístico (161 pruebas)", 1)
d.rep('uci: "UCI", radio: "Radio", psiq: "Psiq" }; /* v1.49–v1.52: fase C */', 'uci: "UCI", radio: "Radio", psiq: "Psiq", urg: "Urg" }; /* v1.49–v1.53: fase C */', 1)
d.rep('''            /* v1.52: Psiq guarda solo iniciales; a Psiq se le mandan solo las iniciales */
            nombre: destino === "psiq"''', '''            /* v1.52–v1.53: Psiq y Urg guardan solo iniciales; a ellas se les mandan solo las iniciales */
            nombre: destino === "psiq" || destino === "urg"''', 1)
d.rep('''        if (/psiquiatr/.test(esp)) return "psiq"; /* v1.52 */''', '''        if (/psiquiatr/.test(esp)) return "psiq"; /* v1.52 */
        if (/urgenc/.test(esp)) return "urg"; /* v1.53 */''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('''mg.paciente.nombre === "Ana María Ruiz Prueba" && Object.keys(ATENDER_APPS).length === 11 && pref === "psiq";''',
      '''mg.paciente.nombre === "Ana María Ruiz Prueba" && Object.keys(ATENDER_APPS).length >= 11 && pref === "psiq";''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("161. v1.53 «Atender en Urg» manda solo iniciales (Urg no guarda nombres); la preferida reconoce Urgencias", () => {
          const px = normalizePaciente({ id: "px_vr9", nombres: "José", apellidos: "López Prueba", edad: 50, sexo: "M" });
          const b = buildAtenderPayload(px, "urg");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Medicina de Urgencias"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "urg" && b.paciente.nombre === "J.L.P." && !/José|López/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length === 12 && pref === "urg";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.52", "Recetario v1.53", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.52";', 'const CACHE_NAME = "receta-assist-v1.53";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.52"', 'version: "v1.53"', 1).replace('"160 pruebas"', '"161 pruebas"', 1)
assert nb != blk and 'v1.53' in nb and '161 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.52'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.52'", "'receta-assist-v1.53'")
e.rep("Recetario v1.52: 65 plantillas", "Recetario v1.53: 65 plantillas", 1)
e.rep("y 160/160 pruebas (Consultorio Lite", "y 161/161 pruebas (Consultorio Lite", 1)
e.rep("/160\\/160 pruebas aprobadas/", "/161\\/161 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.52 | 160 |", "| receta | Recetario | v1.53 | 161 |", 1)
c.rep("viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio y Psiq [a Psiq solo iniciales;",
      "viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio, Psiq y Urg [a Psiq y Urg solo iniciales;", 1)
c.save()
