# -*- coding: utf-8 -*-
"""Recetario v1.59 · En la Historia clínica, «Ninguna» en alergias se guarda como alergias negadas.

Problema: en una HC nueva, si el paciente no tiene alergias registradas, el formulario llena el campo con «Ninguna» (el mismo
texto que imprime la receta) y `readHcForm` solo reconocía «negad…» como negativo: se guardaba alergia «positivo» con el
agente «Ninguna». Un solo cambio: además de «Negad…» (como antes), una frase negativa COMPLETA —«Ninguna», «Ninguna conocida»,
«Niega alergias», «Sin alergias conocidas», «No conocidas», «No refiere»— se guarda como alergias «negadas» sin agente. Si la
frase trae algo más («Ninguna a penicilina, sí a sulfas») se guarda completa como alergia positiva: nunca se pierde texto.
Las HC ya guardadas no se tocan. Sin claves nuevas. +1 prueba (167), caché receta-assist-v1.59, Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.59.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.58</span></h1>', '<h1>Recetario <span class="spec-pill">v1.59</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (166 pruebas)", "Autodiagnóstico determinístico (167 pruebas)", 1)
d.rep('''            alergias: { estado: aler && !/^negad/i.test(aler) ? "positivo" : (aler ? "negadas" : "no interrogado"), items: aler && !/^negad/i.test(aler) ? [{ agente: aler, reaccion: "", gravedad: "" }] : [] },''',
      '''            alergias: { estado: aler && !hcAlergiaNegada(aler) ? "positivo" : (aler ? "negadas" : "no interrogado"), items: aler && !hcAlergiaNegada(aler) ? [{ agente: aler, reaccion: "", gravedad: "" }] : [] },''', 1)
d.rep("      let hcFormBase = null;\n", '''      let hcFormBase = null;
      /* v1.59 · Alergias negadas, sin agente: lo que ya empezaba con «Negad…» (como antes) o una frase negativa completa:
         «Ninguna» (lo que pone el formulario si el paciente no tiene alergias registradas), «Ninguna conocida», «Niega
         alergias», «Sin alergias conocidas», «No conocidas», «No refiere». Si la frase trae algo más («Ninguna a penicilina,
         sí a sulfas»), se guarda completa como alergia positiva: nunca se pierde texto. */
      function hcAlergiaNegada(txt) {
        const s = String(txt || "").trim();
        return /^negad/i.test(s) || /^(ningun[ao]s?|niega(\\s+alergias?)?|sin\\s+alergias?|no\\s+conocidas?|no\\s+refiere)(\\s+(conocidas?|a\\s+medicamentos))?\\s*\\.?$/i.test(s);
      }
''', 1)
d.rep('          get "hcMezclarEdicion"() { return hcMezclarEdicion; },\n', '          get "hcMezclarEdicion"() { return hcMezclarEdicion; },\n          get "hcAlergiaNegada"() { return hcAlergiaNegada; },\n', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("167. v1.59 Historia clínica: «Ninguna» en alergias (lo que pone el formulario sin alergias registradas) se guarda como negadas, no como alergia «Ninguna»", () => {
          const svP = statePacientes, svH = stateHc;
          let ninguna = null, peni = null, niega = null, vacio = null;
          try {
            statePacientes = [{ id: "px_v159", nombres: "Luis", apellidos: "Prueba", edad: 50, sexo: "M" }];
            stateHc = Object.assign({}, svH, { items: {} });
            loadHcFormFromPatient("px_v159");
            const campo = $("hc-app-aler"), prefill = campo.value;
            ninguna = Object.assign({ prefill }, readHcForm().app.alergias);
            campo.value = "Penicilina (urticaria)"; peni = readHcForm().app.alergias;
            campo.value = "Niega alergias"; niega = readHcForm().app.alergias;
            campo.value = ""; vacio = readHcForm().app.alergias;
          } finally { statePacientes = svP; stateHc = svH; hcFormBase = null; }
          return ninguna.prefill === "Ninguna" && ninguna.estado === "negadas" && ninguna.items.length === 0 &&
            peni.estado === "positivo" && peni.items[0].agente === "Penicilina (urticaria)" && niega.estado === "negadas" && niega.items.length === 0 &&
            vacio.estado === "no interrogado" && hcAlergiaNegada("Sin alergias conocidas") && hcAlergiaNegada("NINGUNA") && hcAlergiaNegada("Ninguna conocida") && hcAlergiaNegada("Negadas") &&
            !hcAlergiaNegada("Ninguna a penicilina, sí a sulfas") && !hcAlergiaNegada("Sulfas") && !hcAlergiaNegada("AINE");
        });
        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.58", "Recetario v1.59", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.58";', 'const CACHE_NAME = "receta-assist-v1.59";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.58"', 'version: "v1.59"', 1).replace('"166 pruebas"', '"167 pruebas"', 1)
assert nb != blk and 'v1.59' in nb and '167 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.58'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.58'", "'receta-assist-v1.59'")
e.rep("Recetario v1.58: 65 plantillas", "Recetario v1.59: 65 plantillas", 1)
e.rep("y 166/166 pruebas (Consultorio Lite", "y 167/167 pruebas (Consultorio Lite", 1)
e.rep("/166\\/166 pruebas aprobadas/", "/167\\/167 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.58 | 166 |", "| receta | Recetario | v1.59 | 167 |", 1)
c.rep("«Editar HC» conserva lo que el formulario no muestra, v1.58]",
      "«Editar HC» conserva lo que el formulario no muestra, v1.58; «Ninguna» en alergias = negadas, v1.59]", 1)
c.save()
