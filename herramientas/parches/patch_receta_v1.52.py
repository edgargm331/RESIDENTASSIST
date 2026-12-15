# -*- coding: utf-8 -*-
"""Recetario v1.52 · viaje redondo, fase C 3/3 parte 2 (docs/PLAN-VIAJE-REDONDO.md): «Atender en Psiq», solo con iniciales.

Un solo cambio: Psiq v1.25 ya entiende #atender. Como Psiq guarda solo iniciales por diseño, para «Atender en Psiq» el
Recetario manda las iniciales (A.R.P.) en lugar del nombre; el resto del contrato ra-atender 1.0.0 es igual y el regreso
se identifica por pacienteId. La preferida reconoce Psiquiatría en el Perfil; la prueba 157 ya no usa Psiq como app sin soporte. Sin claves nuevas.
+1 prueba (160), tarjeta del Hub, caché receta-assist-v1.52, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.52.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.51</span></h1>', '<h1>Recetario <span class="spec-pill">v1.52</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (159 pruebas)", "Autodiagnóstico determinístico (160 pruebas)", 1)
d.rep('oftalmo: "Oftalmo", uci: "UCI", radio: "Radio" }; /* v1.49–v1.51: fase C */',
      'oftalmo: "Oftalmo", uci: "UCI", radio: "Radio", psiq: "Psiq" }; /* v1.49–v1.52: fase C */', 1)
d.rep('''            pacienteId: String(px.id),
            nombre: ((px.nombres || "") + " " + (px.apellidos || "")).trim().slice(0, 120),''', '''            pacienteId: String(px.id),
            /* v1.52: Psiq guarda solo iniciales; a Psiq se le mandan solo las iniciales */
            nombre: destino === "psiq"
              ? ((px.nombres || "") + " " + (px.apellidos || "")).trim().split(/\\s+/).filter(Boolean).slice(0, 5).map((w) => w.charAt(0).toUpperCase() + ".").join("")
              : ((px.nombres || "") + " " + (px.apellidos || "")).trim().slice(0, 120),''', 1)
d.rep('''        if (/radiolog|imagen/.test(esp)) return "radio";
        return "mg";''', '''        if (/radiolog|imagen/.test(esp)) return "radio";
        if (/psiquiatr/.test(esp)) return "psiq"; /* v1.52 */
        return "mg";''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep('destinos === "mg,orl,derma,oftalmo" && buildAtenderPayload(px, "psiq") === null &&', 'destinos === "mg,orl,derma,oftalmo" && buildAtenderPayload(px, "zz") === null &&', 1)
s.rep('''          return ok && Object.keys(ATENDER_APPS).length === 10 && prefs.join(",") === "uci,uci,radio,radio";''',
      '''          return ok && Object.keys(ATENDER_APPS).length >= 10 && prefs.join(",") === "uci,uci,radio,radio";''', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("160. v1.52 «Atender en Psiq» manda solo iniciales (Psiq no guarda nombres) y el regreso se identifica por pacienteId", () => {
          const px = normalizePaciente({ id: "px_vr5", nombres: "Ana María", apellidos: "Ruiz Prueba", edad: 35, sexo: "F" });
          const b = buildAtenderPayload(px, "psiq"), mg = buildAtenderPayload(px, "mg");
          const txt = JSON.stringify(b);
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Psiquiatría"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "psiq" && b.paciente.nombre === "A.M.R.P." && b.paciente.pacienteId === "px_vr5" && !/Ana|María|Ruiz|Prueba/.test(txt) &&
            mg.paciente.nombre === "Ana María Ruiz Prueba" && Object.keys(ATENDER_APPS).length === 11 && pref === "psiq";
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.51", "Recetario v1.52", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.51";', 'const CACHE_NAME = "receta-assist-v1.52";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.51"', 'version: "v1.52"', 1).replace('"159 pruebas"', '"160 pruebas"', 1)
assert nb != blk and 'v1.52' in nb and '160 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.51'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.51'", "'receta-assist-v1.52'")
e.rep("Recetario v1.51: 65 plantillas", "Recetario v1.52: 65 plantillas", 1)
e.rep("y 159/159 pruebas (Consultorio Lite", "y 160/160 pruebas (Consultorio Lite", 1)
e.rep("/159\\/159 pruebas aprobadas/", "/160\\/160 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.51 | 159 |", "| receta | Recetario | v1.52 | 160 |", 1)
c.rep("viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI y Radio [«Atender en …» con selector por",
      "viaje redondo con MG, GyO, MI, Pedi, Cx, ORL, Derma, Oftalmo, UCI, Radio y Psiq [a Psiq solo iniciales; «Atender en …» con selector por", 1)
c.save()
