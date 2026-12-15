# -*- coding: utf-8 -*-
"""Recetario v1.61 · En «Historia clínica» se ve, de solo lectura, el apartado que trajo la especialidad.

Desde v1.58 «Editar HC» conserva lo que el formulario no muestra y desde v1.60 el PDF lo imprime, pero al abrir la HC en el
Recetario el médico no veía ese apartado (perinatales de Pedi, examen mental de Psiq, valoración preanestésica de Anest…).
Un solo cambio: la hoja de la HC agrega al final «De la especialidad (solo lectura)» con las mismas filas que el PDF
(`hcEspecialidadFilas`, etiquetas de RAHCUi) y un aviso: se conserva al guardar y sale en el PDF; para corregirlo, se corrige en
la especialidad y se vuelve a mandar. Solo aparece si la HC trae ese apartado (también su botón «13. Especialidad» arriba).
Sin claves nuevas; sin cambios clínicos. +1 prueba (169), caché receta-assist-v1.61, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.61.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.60</span></h1>', '<h1>Recetario <span class="spec-pill">v1.61</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (168 pruebas)", "Autodiagnóstico determinístico (169 pruebas)", 1)

d.rep('''        <button type="button" class="pill" data-hcjump="hc-sec-pron">12. Pronóstico</button>
''', '''        <button type="button" class="pill" data-hcjump="hc-sec-pron">12. Pronóstico</button>
        <button type="button" class="pill" data-hcjump="hc-sec-esp" id="hc-jump-esp" hidden>13. Especialidad</button>
''', 1)
d.rep('''      <div class="alert warn">NOM-004-SSA3-2012 · Todos los campos se cifran en AES-GCM 256 dentro de tu teléfono (<code>ra_v1_receta_hc</code>).</div>''',
      '''      <details class="hc-acc" id="hc-sec-esp" hidden>
        <summary><span>13. De la especialidad (solo lectura)</span><span class="badge" id="hc-b-esp"></span></summary>
        <div class="hc-acc-body">
          <p class="muted" style="margin:0">Lo trajo la Historia clínica de la especialidad. Se conserva al guardar y sale en el PDF. Para corregirlo, corrígelo en la especialidad y vuelve a mandarla.</p>
          <div id="hc-esp-body" style="display:flex;flex-direction:column;gap:8px"></div>
        </div>
      </details>

      <div class="alert warn">NOM-004-SSA3-2012 · Todos los campos se cifran en AES-GCM 256 dentro de tu teléfono (<code>ra_v1_receta_hc</code>).</div>''', 1)

d.rep("        hcFormBase = existing && px ? { pxId: px.id, doc: readHcForm() } : null; /* v1.58 · lo que el formulario produce sin cambios */\n",
      '''        hcFormBase = existing && px ? { pxId: px.id, doc: readHcForm() } : null; /* v1.58 · lo que el formulario produce sin cambios */
        const espBloques = existing ? hcEspecialidadFilas(existing) : []; /* v1.61 · apartado de la especialidad, solo lectura */
        $("hc-sec-esp").hidden = !espBloques.length;
        $("hc-jump-esp").hidden = !espBloques.length;
        $("hc-b-esp").textContent = espBloques.map((b) => b.appNombre).join(", ");
        $("hc-esp-body").innerHTML = espBloques.map((b) => '<div class="card-2" style="display:flex;flex-direction:column;gap:4px"><strong>' + esc(b.titulo) + "</strong>" +
          b.filas.map(([l, v]) => "<div><strong>" + esc(l) + ":</strong> " + esc(v) + "</div>").join("") + "</div>").join("");
''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("169. v1.61 «Historia clínica» muestra de solo lectura el apartado que trajo la especialidad (escapado) y lo oculta si no hay", () => {
          const svP = statePacientes, svH = stateHc;
          let con = null, sin = null;
          try {
            const a = window.RAHC.nuevo({ app: "pedi", fichaId: "px_v161a", nombre: "Leo Prueba", edad: 2, sexo: "M" });
            a.extensiones.pedi = { peso_nac: "3100", via_nac: "<b>Parto</b>" };
            const b = window.RAHC.nuevo({ app: "receta", fichaId: "px_v161b", nombre: "Eva Prueba", edad: 30, sexo: "F" });
            statePacientes = [{ id: "px_v161a", nombres: "Leo", apellidos: "Prueba", edad: 2, sexo: "M" }, { id: "px_v161b", nombres: "Eva", apellidos: "Prueba", edad: 30, sexo: "F" }];
            stateHc = Object.assign({}, svH, { items: { px_v161a: a, px_v161b: b } });
            loadHcFormFromPatient("px_v161a");
            con = { oculto: $("hc-sec-esp").hidden, pill: $("hc-jump-esp").hidden, badge: $("hc-b-esp").textContent, html: $("hc-esp-body").innerHTML, txt: $("hc-esp-body").textContent };
            loadHcFormFromPatient("px_v161b");
            sin = { oculto: $("hc-sec-esp").hidden, pill: $("hc-jump-esp").hidden, vacio: $("hc-esp-body").innerHTML === "" };
          } finally { statePacientes = svP; stateHc = svH; hcFormBase = null; }
          return con.oculto === false && con.pill === false && con.badge === "Pedi Assist" && /Peso al nacer \(g\):/.test(con.txt) && /3100/.test(con.txt) &&
            con.html.indexOf("<b>Parto</b>") === -1 && con.html.indexOf("&lt;b&gt;Parto&lt;/b&gt;") !== -1 && sin.oculto === true && sin.pill === true && sin.vacio;
        });
        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.60", "Recetario v1.61", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.60";', 'const CACHE_NAME = "receta-assist-v1.61";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.60"', 'version: "v1.61"', 1).replace('"168 pruebas"', '"169 pruebas"', 1)
assert nb != blk and 'v1.61' in nb and '169 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.60'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.60'", "'receta-assist-v1.61'")
e.rep("Recetario v1.60: 65 plantillas", "Recetario v1.61: 65 plantillas", 1)
e.rep("y 168/168 pruebas (Consultorio Lite", "y 169/169 pruebas (Consultorio Lite", 1)
e.rep("/168\\/168 pruebas aprobadas/", "/169\\/169 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.60 | 168 |", "| receta | Recetario | v1.61 | 169 |", 1)
c.rep("con las etiquetas de `RAHCUi`, v1.60]",
      "con las etiquetas de `RAHCUi`, v1.60; y en «Historia clínica» de solo lectura, v1.61]", 1)
c.save()
