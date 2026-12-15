# -*- coding: utf-8 -*-
"""Recetario v1.58 · Editar la Historia clínica sin perder lo que el formulario no muestra.

Problema (lo hizo alcanzable la fase D): la HC que llega de una especialidad trae más de lo que muestra el formulario del
Recetario (extensión de la especialidad —exploración ORL, datos obstétricos, perinatales…—, listas con varios renglones
estructurados, estados por aparato y sistema, apartados de identificación como informante o escolaridad y
`extra.integradoDesde`). «Editar HC» + Guardar armaba el documento SOLO con el formulario y todo eso se borraba sin aviso.

Un solo cambio: al abrir la HC se guarda lo que el formulario produciría sin tocar nada (`hcFormBase`); al guardar,
`hcMezclarEdicion(original, base, editado)` toma del formulario solo lo que el médico cambió y conserva lo demás tal cual.
La identidad (nombre, iniciales, edad, sexo, folio y fecha) la sigue poniendo el Expediente al guardar, como antes.
Sin claves nuevas; sin cambios clínicos. +1 prueba (166), caché receta-assist-v1.58, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.58.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.57</span></h1>', '<h1>Recetario <span class="spec-pill">v1.58</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (165 pruebas)", "Autodiagnóstico determinístico (166 pruebas)", 1)

d.rep("      function readHcForm() {\n", '''      /* v1.58 · Editar la HC sin perder lo que el formulario no muestra. Al abrirla se guarda lo que el formulario produciría
         sin cambios (hcFormBase); al guardar, del formulario solo se toma lo que el médico cambió. Lo demás se conserva tal cual:
         extensión de la especialidad, listas con varios renglones, estados por aparato y sistema, identificación ampliada y
         extra.integradoDesde. La identidad (nombre, iniciales, edad, sexo, folio y fecha) la pone el Expediente al guardar. */
      let hcFormBase = null;
      function hcMezclarEdicion(prev, base, edit) {
        if (!prev || !base || !edit) return edit;
        const copia = (x) => (x === undefined ? undefined : JSON.parse(JSON.stringify(x)));
        const esObj = (x) => !!x && typeof x === "object" && !Array.isArray(x);
        const igual = (a, b) => JSON.stringify(a) === JSON.stringify(b);
        const mezclar = (p, b, e) => {
          if (igual(b, e)) return p === undefined ? copia(e) : copia(p);
          if (esObj(p) && esObj(b) && esObj(e)) {
            const out = copia(p);
            Object.keys(e).forEach((k) => { const v = mezclar(p[k], b[k], e[k]); if (v === undefined) delete out[k]; else out[k] = v; });
            return out;
          }
          return copia(e);
        };
        const out = mezclar(prev, base, edit);
        if (esObj(out.identificacion)) ["nombre", "iniciales", "edad", "sexo", "folio", "fecha"].forEach((k) => { delete out.identificacion[k]; });
        return out;
      }
      function readHcForm() {
''', 1)

d.rep("        refreshHcImcPill();\n        refreshHcItPill();\n        refreshHcBadges();\n      }\n",
      "        refreshHcImcPill();\n        refreshHcItPill();\n        refreshHcBadges();\n"
      "        hcFormBase = existing && px ? { pxId: px.id, doc: readHcForm() } : null; /* v1.58 · lo que el formulario produce sin cambios */\n      }\n", 1)

d.rep("        const payload = readHcForm();\n        try {\n          const saved = await saveHcRecord(px, payload);\n",
      "        const payload = readHcForm();\n"
      "        const prevHc = hcForPatient(px.id);\n"
      "        const docIn = prevHc && hcFormBase && hcFormBase.pxId === px.id ? hcMezclarEdicion(prevHc, hcFormBase.doc, payload) : payload; /* v1.58 */\n"
      "        try {\n          const saved = await saveHcRecord(px, docIn);\n          hcFormBase = null;\n", 1)

d.rep('          get "hcForPatient"() { return hcForPatient; },\n', '''          get "hcForPatient"() { return hcForPatient; },
          get "hcMezclarEdicion"() { return hcMezclarEdicion; },
          get "loadHcFormFromPatient"() { return loadHcFormFromPatient; },
          get "readHcForm"() { return readHcForm; },
          get "hcFormBase"() { return hcFormBase; }, set "hcFormBase"(v) { hcFormBase = v; },
''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("166. v1.58 Editar la Historia clínica conserva lo que el formulario no muestra (extensión de la especialidad, listas, estados por sistema, origen) y guarda lo que el médico cambió", () => {
          const prev = RAHC.nuevo({ app: "orl", fichaId: "px_v158", nombre: "Ana Ruiz", edad: 40, sexo: "F" });
          prev.ahf.estado = "positivo"; prev.ahf.texto = "Madre con DM2";
          prev.app.estado = "positivo";
          prev.app.cronicos = [{ texto: "DM2", cie10: { codigo: "E11", texto: "DM2" }, desde: "2019", tratamiento: "Metformina" }, { texto: "HTA", cie10: { codigo: "I10", texto: "HTA" }, desde: "2020", tratamiento: "" }];
          prev.sistemas.respiratorio = { estado: "negado", texto: "" };
          prev.identificacion.informante = "La paciente";
          prev.extensiones.orl = { otoscopia: "Membranas timpánicas íntegras" };
          prev.extra = { integradoDesde: { app: "orl", version: "1.26", fecha: "2026-12-15T10:00:00", modo: "nueva" } };
          prev.folio = "HC-000009";
          const svP = statePacientes, svH = stateHc;
          let sinCambios = null, conCambio = null, base = null;
          try {
            statePacientes = [{ id: "px_v158", nombres: "Ana", apellidos: "Ruiz", edad: 40, sexo: "F" }];
            stateHc = Object.assign({}, svH, { items: { px_v158: JSON.parse(JSON.stringify(prev)) } });
            loadHcFormFromPatient("px_v158");
            base = hcFormBase;
            sinCambios = hcMezclarEdicion(hcForPatient("px_v158"), base.doc, readHcForm());
            $("hc-ahf-txt").value = "Madre con DM2 y abuelo con EVC";
            conCambio = hcMezclarEdicion(hcForPatient("px_v158"), base.doc, readHcForm());
          } finally { statePacientes = svP; stateHc = svH; hcFormBase = null; }
          const conserva = (o) => !!o && o.extensiones.orl.otoscopia === "Membranas timpánicas íntegras" && o.app.cronicos.length === 2 && o.app.cronicos[0].tratamiento === "Metformina" &&
            o.sistemas.respiratorio.estado === "negado" && o.identificacion.informante === "La paciente" && o.extra.integradoDesde.app === "orl" && !("nombre" in o.identificacion) && !("folio" in o.identificacion);
          return !!base && base.pxId === "px_v158" && conserva(sinCambios) && sinCambios.ahf.texto === "Madre con DM2" && conserva(conCambio) &&
            conCambio.ahf.texto === "Madre con DM2 y abuelo con EVC" && hcMezclarEdicion(null, {}, { a: 1 }).a === 1 && prev.ahf.texto === "Madre con DM2";
        });
        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.57", "Recetario v1.58", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.57";', 'const CACHE_NAME = "receta-assist-v1.58";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.57"', 'version: "v1.58"', 1).replace('"165 pruebas"', '"166 pruebas"', 1)
assert nb != blk and 'v1.58' in nb and '166 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.57'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.57'", "'receta-assist-v1.58'")
e.rep("Recetario v1.57: 65 plantillas", "Recetario v1.58: 65 plantillas", 1)
e.rep("y 165/165 pruebas (Consultorio Lite", "y 166/166 pruebas (Consultorio Lite", 1)
e.rep("/165\\/165 pruebas aprobadas/", "/166\\/166 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.57 | 165 |", "| receta | Recetario | v1.58 | 166 |", 1)
c.rep("nueva, «Completar solo lo que falta» o «Reemplazar»; fase D]",
      "nueva, «Completar solo lo que falta» o «Reemplazar»; fase D; «Editar HC» conserva lo que el formulario no muestra, v1.58]", 1)
c.save()
