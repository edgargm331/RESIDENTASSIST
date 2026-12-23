# -*- coding: utf-8 -*-
"""Recetario v1.63 · La Historia clínica usa la fecha y la hora del médico, no las de Greenwich (UTC).

La HC se guarda con su instante exacto (`actualizada` = ISO en UTC, y así se queda). Al mostrarla se cortaba ese texto
(`slice(0, 10)`), y en México, después de las 18:00, salía el día siguiente y la hora con 6 h de más. Las recetas, notas y
demás documentos ya usan `fechaLocalStr` desde v1.43; faltaba la HC. Un solo cambio:
- `fechaHoraLocal(iso)` convierte el instante guardado a la fecha y la hora locales. Si el texto trae solo la fecha
  («2026-12-22») o no se entiende, lo deja como está: no recorre el día.
- La usan los cuatro lugares que cortaban el texto: Expediente (línea de tiempo), gráfica de signos, Historial y PDF.
Corrige también las historias ya guardadas (el dato guardado siempre fue correcto). Sin claves nuevas ni cambios clínicos.
+1 prueba (171), que falla contra v1.62 en cualquier zona horaria; caché receta-assist-v1.63, Hub, e2e, pruebas/LEEME.md y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.63.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.62</span></h1>', '<h1>Recetario <span class="spec-pill">v1.63</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (170 pruebas)", "Autodiagnóstico determinístico (171 pruebas)", 1)
d.rep("Ejecutar pruebas (170)</button>", "Ejecutar pruebas (171)</button>", 1)

# 1) El convertidor, junto a fechaLocalStr.
ANCLA = 'function fechaLocalStr(d) { const x = d || new Date(); return x.getFullYear() + "-" + pad2(x.getMonth() + 1) + "-" + pad2(x.getDate()); }\n'
d.rep(ANCLA, ANCLA + '''      /* v1.63 · La Historia clínica guarda su instante exacto (ISO en UTC): aquí se pasa a la fecha y la hora de donde está el médico.
         Cortar el texto adelantaba el día después de las 18:00 en México. Un texto con solo la fecha se queda igual. */
      function fechaHoraLocal(iso) {
        const txt = String(iso || ""), x = /T/.test(txt) ? new Date(txt) : null;
        if (!x || isNaN(x.getTime())) return { fecha: txt.slice(0, 10), hora: "" };
        return { fecha: fechaLocalStr(x), hora: pad2(x.getHours()) + ":" + pad2(x.getMinutes()) };
      }
''', 1)

# 2) PDF de la Historia clínica.
d.rep('fecha: String(hcDoc.actualizada || hcDoc.creada || new Date().toISOString()).slice(0, 10),',
      'fecha: fechaHoraLocal(hcDoc.actualizada || hcDoc.creada || new Date().toISOString()).fecha, /* v1.63: fecha del día en México, no UTC */', 1)

# 3) Gráfica de signos del Expediente y del Resumen clínico.
d.rep('''              fecha: hIso.slice(0, 10),
              ts: evTsFrom({ creada: hIso }, hIso.slice(0, 10), hIso.slice(11, 16)),
''', '''              fecha: hLoc.fecha,
              ts: evTsFrom({ creada: hIso }, hLoc.fecha, hLoc.hora),
''', 1)
d.rep('''          const hIso = String(hcDoc.actualizada || hcDoc.creada || "");
          const ta = parseTaPair(''', '''          const hIso = String(hcDoc.actualizada || hcDoc.creada || ""), hLoc = fechaHoraLocal(hIso);
          const ta = parseTaPair(''', 1)

# 4) Línea de tiempo del Expediente.
d.rep('          const hF = hIso.slice(0, 10), hH = hIso.slice(11, 16);\n',
      '          const { fecha: hF, hora: hH } = fechaHoraLocal(hIso); /* v1.63 */\n', 1)

# 5) Historial › Historia clínica.
d.rep('${esc(String(doc.actualizada || doc.creada || "").slice(0, 10))} · ${esc(dx)}',
      '${esc(fechaHoraLocal(doc.actualizada || doc.creada).fecha)} · ${esc(dx)}', 1)

# 6) Puente de pruebas.
d.rep('          get "fechaLocalStr"() { return fechaLocalStr; },\n',
      '          get "fechaLocalStr"() { return fechaLocalStr; },\n          get "fechaHoraLocal"() { return fechaHoraLocal; },\n', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("171. v1.63 Historia clínica: el Expediente, la gráfica y el PDF usan la fecha y la hora del médico, no las de Greenwich (después de las 6 p. m. salía el día siguiente)", () => {
          if (!window.RAHC || !window.jspdf) return false;
          // El texto dice «2026-12-20», pero ese instante cae el 18 o el 19 en cualquier zona horaria: quien corte el texto se equivoca siempre.
          const iso = "2026-12-20T00:30:00+23:59", x = new Date(iso), dos = (n) => String(n).padStart(2, "0");
          const fecha = fechaLocalStr(x), hora = dos(x.getHours()) + ":" + dos(x.getMinutes());
          const noche = new Date(2026, 11, 22, 19, 30), loc = fechaHoraLocal(noche.toISOString());
          const px = { id: "px_v163", nombres: "Eva", apellidos: "Prueba", edad: 40, sexo: "F", identificacion: { iniciales: "EP" } };
          const hc = window.RAHC.nuevo({ app: "receta", fichaId: "px_v163", nombre: "Eva Prueba", edad: 40, sexo: "F", folio: "HC-000063", medico: { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" } });
          hc.folio = "HC-000063"; hc.creada = iso; hc.actualizada = iso;
          hc.exploracion.signos.peso_kg = 70; hc.exploracion.signos.talla_cm = 170;
          const src = { hc: { px_v163: hc }, notas: [], recetas: [], estudios: [], refs: [], agenda: [], consents: [], resultados: [] };
          const ev = buildPatientTimeline("px_v163", "todo", src).find((e) => e.tipoEv === "hc"), pt = extractVitalSeries("px_v163", src)[0];
          const pdf = buildHcPdfDoc(hc, px, null, "marino", {}).output();
          return fecha !== "2026-12-20" && loc.fecha === "2026-12-22" && loc.hora === "19:30" &&
            !!ev && ev.fecha === fecha && ev.hora === hora && ev.ts === x.getTime() && !!pt && pt.fecha === fecha && pt.ts === x.getTime() &&
            pdf.includes("Fecha: " + fecha) && !pdf.includes("Fecha: 2026-12-20") &&
            fechaHoraLocal("2026-12-22").fecha === "2026-12-22" && fechaHoraLocal("2026-12-22").hora === "" && fechaHoraLocal("").fecha === "" && fechaHoraLocal(null).fecha === "";
        });
        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.62", "Recetario v1.63", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.62";', 'const CACHE_NAME = "receta-assist-v1.63";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.62"', 'version: "v1.63"', 1).replace('"170 pruebas"', '"171 pruebas"', 1)
assert nb != blk and 'v1.63' in nb and '171 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("caches.open('receta-assist-v1.62')", "caches.open('receta-assist-v1.63')", 1)
e.rep("Recetario v1.62: 65 plantillas", "Recetario v1.63: 65 plantillas", 1)
e.rep("y 170/170 pruebas (Consultorio Lite", "y 171/171 pruebas (Consultorio Lite", 1)
e.rep("/170\\/170 pruebas aprobadas/", "/171\\/171 pruebas aprobadas/", 1)
e.save()

l = Doc("pruebas/LEEME.md")
ANCLA_L = "- `e2e_fase_d.cjs` (15 dic 2026)"
l.rep(ANCLA_L, "- `e2e_receta_fecha_hc.cjs` (22 dic 2026): con reloj simulado a las 19:30 en México guarda una Historia clínica y revisa que el Expediente, la gráfica, el Historial y el PDF digan la fecha de ese día, no la del siguiente.\n" + ANCLA_L, 1)
l.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.62 | 170 |", "| receta | Recetario | v1.63 | 171 |", 1)
c.rep("+ fecha local de México en recetas y documentos (no UTC) +", "+ fecha local de México en recetas y documentos (no UTC), también en la Historia clínica [`fechaHoraLocal`, v1.63] +", 1)
c.save()
