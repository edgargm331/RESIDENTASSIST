# -*- coding: utf-8 -*-
"""Recetario v1.43 · fecha local en recetas y documentos (corrige un error que ya existía).

Un solo cambio: la fecha de los documentos salía de toISOString() (hora UTC). En el centro de México (UTC-6), después
de las 18:00 la receta, la solicitud de estudios, la referencia, la nota SOAP, la adenda, el consentimiento, el
resultado, el resumen clínico, el aviso de privacidad y «Revisé mi cédula hoy» quedaban con la fecha del día
siguiente. Ahora usan fechaLocalStr() (ya existía y la usan la Agenda y la Caja). «creada» sigue siendo el instante
ISO (no cambia). Las sumas de días sobre fechas (medicamentos activos, addDaysStr) siguen igual porque operan sobre
fechas sin hora. Sin claves nuevas; sin cambios de dosis ni de datos clínicos.
+1 prueba (151), tarjeta del Hub, caché receta-assist-v1.43, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.43.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.42</span></h1>', '<h1>Recetario <span class="spec-pill">v1.43</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (150 pruebas)", "Autodiagnóstico determinístico (151 pruebas)", 1)

# Registros: receta, estudios, referencia, nota SOAP, consentimiento y resultado (mismo instante que «creada»).
d.rep("          fecha: nowIso.slice(0, 10),\n", "          fecha: fechaLocalStr(new Date(nowIso)), /* v1.43: fecha del día en México, no UTC */\n", 6)
d.rep('fechaToma: /^\\d{4}-\\d{2}-\\d{2}$/.test(String(o.fechaToma || "")) ? o.fechaToma : nowIso.slice(0, 10),',
      'fechaToma: /^\\d{4}-\\d{2}-\\d{2}$/.test(String(o.fechaToma || "")) ? o.fechaToma : fechaLocalStr(now),', 1)
# Adenda de la nota (la hora ya era local).
d.rep('''        const fecha = now.toISOString().slice(0, 10);
        const hora = String(now.getHours())''', '''        const fecha = fechaLocalStr(now);
        const hora = String(now.getHours())''', 1)
# Resumen clínico, validación RIS al emitir, Historia clínica y formulario de resultados.
d.rep('''        const today = new Date().toISOString().slice(0, 10);
        const pseudoRec = { folio: "RES-"''', '''        const today = fechaLocalStr();
        const pseudoRec = { folio: "RES-"''', 1)
d.rep('''        const today = new Date().toISOString().slice(0, 10);
        const missing = validateRisArt29(''', '''        const today = fechaLocalStr();
        const missing = validateRisArt29(''', 1)
d.rep('todayStr = new Date().toISOString().slice(0, 10);', 'todayStr = fechaLocalStr();', 1)
d.rep('''        const today = new Date().toISOString().slice(0, 10);
        $("res-cat").value''', '''        const today = fechaLocalStr();
        $("res-cat").value''', 1)
# Aviso de privacidad del paciente.
d.rep('"Aceptado hoy (" + new Date().toISOString().slice(0, 10) + ")"', '"Aceptado hoy (" + fechaLocalStr() + ")"', 1)
d.rep('"Aceptado el " + new Date().toISOString().slice(0, 10);', '"Aceptado el " + fechaLocalStr();', 1)
d.rep('avisoPrivacidadFecha: $("px-aviso-ok").checked ? new Date().toISOString().slice(0, 10) : ""',
      'avisoPrivacidadFecha: $("px-aviso-ok").checked ? fechaLocalStr() : ""', 1)
# Medicamentos activos: «hoy» local (la suma de días sigue sobre fechas sin hora).
d.rep('String(hoyIso || new Date().toISOString().slice(0, 10))', 'String(hoyIso || fechaLocalStr())', 1)
d.rep('medsActivosPx(px.id, new Date().toISOString().slice(0, 10))', 'medsActivosPx(px.id, fechaLocalStr())', 1)
# «Revisé mi cédula hoy» y nombres de archivo.
d.rep('''        const d = new Date().toISOString().slice(0, 10);
        writePrefs({ sepRevisadaEl: d });''', '''        const d = fechaLocalStr();
        writePrefs({ sepRevisadaEl: d });''', 1)
d.rep('"-" + new Date().toISOString().slice(0, 10) + ".pdf");', '"-" + fechaLocalStr() + ".pdf");', 1)
d.rep('"recetario-respaldo-" + new Date().toISOString().slice(0, 10) + ".json";', '"recetario-respaldo-" + fechaLocalStr() + ".json";', 1)

d.rep('          get "pdfFormato"() { return pdfFormato; },', '''          get "pdfFormato"() { return pdfFormato; },
          get "fechaLocalStr"() { return fechaLocalStr; },''', 1)

restantes = d.txt.count("toISOString().slice(0, 10)")
assert restantes == 3, "quedan %d usos de toISOString().slice(0, 10); se esperaban 3 (fechas sin hora)" % restantes
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("151. v1.43 Fecha local: receta, estudios, referencia, nota, consentimiento y resultado llevan la fecha del día en México (no UTC)", () => {
          const hoy = fechaLocalStr();
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const med = { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" };
          const rx = buildRecetaRecord({ folioNum: 11, px, medico: med, diagnostico: "Cefalea",
            items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false }] });
          const est = buildEstudioRecord({ folioNum: 11, px, medico: med, diagnostico: "Cefalea", estudios: [{ nombre: "Biometría hemática" }] });
          const ref = buildReferenciaRecord({ folioNum: 11, px, medico: med, envia: "A", recibe: "B", motivo: "M", resumen: "R", diagnostico: "D", terapeutica: "Ninguna" });
          const nota = buildNotaRecord({ folioNum: 11, px, medico: med, subjetivo: "S", exploracion: "E", diagnostico: "D" });
          // Cerca de la medianoche local (23:59 y 00:01): con UTC la fecha cambiaba de día al oeste o al este de Greenwich.
          const noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
          const ci = buildConsentRecord({ folioNum: 1, px, medico: med, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado", now: noche });
          const ci2 = buildConsentRecord({ folioNum: 2, px, medico: med, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado", now: madrugada });
          const rs = buildResultadoRecord({ folioNum: 1, px, medico: med, categoria: "laboratorio", valores: [{ parametro: "Hb", valor: "13" }], now: noche });
          const src = document.documentElement.innerHTML;
          return rx.fecha === hoy && est.fecha === hoy && ref.fecha === hoy && nota.fecha === hoy &&
            ci.fecha === "2026-12-14" && ci2.fecha === "2026-12-14" && rs.fecha === "2026-12-14" && rs.fechaToma === "2026-12-14" &&
            fechaLocalStr(noche) === "2026-12-14" && !src.includes("nowIso.slice(0, 10)");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.42", "Recetario v1.43", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.42";', 'const CACHE_NAME = "receta-assist-v1.43";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.42"', 'version: "v1.43"', 1).replace('"150 pruebas"', '"151 pruebas"', 1)
assert nb != blk and 'v1.43' in nb and '151 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.42'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.42'", "'receta-assist-v1.43'")
e.rep("Recetario v1.42: 65 plantillas", "Recetario v1.43: 65 plantillas", 1)
e.rep("y 150/150 pruebas (Consultorio Lite", "y 151/151 pruebas (Consultorio Lite", 1)
e.rep("/150\\/150 pruebas aprobadas/", "/151\\/151 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.42 | 150 |", "| receta | Recetario | v1.43 | 151 |", 1)
c.rep("encabezado sin recortes y hojas de continuación] +", "encabezado sin recortes y hojas de continuación] + fecha local de México en recetas y documentos (no UTC) +", 1)
c.save()
