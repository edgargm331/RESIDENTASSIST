# -*- coding: utf-8 -*-
"""MG Assist v1.22 · Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6), piloto: la Historia clínica NOM-004 al Expediente.

Un solo cambio: en «Guardar consulta completa en Expediente», si el paciente activo tiene Historia clínica guardada, aparece
«Incluir la Historia clínica NOM-004 (n de 11 apartados)» (marcada). Al enviar, la HC viaja como «ra-hc-borrador 1.0.0» en
sessionStorage["ra_v1_receta_hc_inbox"] (10 min, ≤ 64 KB) con el pacienteId del Expediente, sin caducidad ni datos extendidos.
El Recetario v1.57 la abre después de la nota (y de la receta) y el médico decide: nueva, completar o reemplazar.
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba (158), caché mg-assist-v1.22, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_mg_v1.22.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/mg/index.html")
d.rep("MG Assist v1.21", "MG Assist v1.22", 3)
d.rep('<span class="spec-pill">MG · v1.21</span>', '<span class="spec-pill">MG · v1.22</span>', 1)
d.rep("Autodiagnóstico determinístico (157 pruebas)", "Autodiagnóstico determinístico (158 pruebas)", 1)
d.rep("Ejecutar pruebas (157", "Ejecutar pruebas (158", 1)
d.rep('const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.21", prefix: "ra_v1_" };',
      'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.22", prefix: "ra_v1_" };', 1)

d.rep('''      function raGuardarConsultaCompleta() {''', '''      /* v1.22 · Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 del paciente activo viaja al
         Expediente con la consulta completa («ra-hc-borrador 1.0.0», sessionStorage, 10 min). El Recetario pregunta qué hacer. */
      const RA_HC_INBOX_KEY = "ra_v1_receta_hc_inbox";
      function raHcApartados(doc) {
        if (!doc) return 0; /* en MG, RAHC vive dentro de la app (no en window) */
        const es = doc.estadoSecciones || {}, lleno = (v) => !!v && v !== "no interrogado";
        return RAHC.secciones.filter((s) => {
          if (s.id === "identificacion" || s.id === "firma") return false;
          if (["ahf", "apnp", "app", "ago"].includes(s.id)) return !!doc[s.id] && lleno(doc[s.id].estado);
          if (s.id === "sistemas") return RAHC.sistemas.some(([k]) => !!(doc.sistemas && doc.sistemas[k]) && lleno(doc.sistemas[k].estado));
          return lleno(es[s.id]);
        }).length;
      }
      function raBuildHcBorrador() {
        const f = getActiveFicha();
        if (!f) return null;
        const raw = hcLeerMapa()[f.id];
        if (!raw || typeof raw !== "object") return null;
        let hc = null;
        try { hc = RAHC.normalizar(JSON.parse(JSON.stringify(raw))); } catch (_) { hc = null; }
        if (!hc || !hc.identificacion) return null;
        hc.identificacion.extendida = null;
        hc.caduca = null;
        const now = Date.now();
        const edad = f.edad !== "" && f.edad != null && Number.isFinite(Number(f.edad)) ? Number(f.edad) : null;
        const b = {
          formato: "ra-hc-borrador", version: "1.0.0", id: "hcb_" + now.toString(36) + Math.random().toString(36).slice(2, 8),
          creado: new Date(now).toISOString(), expira: new Date(now + RA_INBOX_TTL).toISOString(),
          origen: { app: "mg", nombre: APP_META.name, version: APP_META.version },
          paciente: { pacienteId: f.rxPacienteId ? String(f.rxPacienteId) : "", nombre: f.nombre || "", iniciales: initialsOf(f.nombre), edad, sexo: f.sexo === "F" || f.sexo === "M" ? f.sexo : "" },
          hc
        };
        return JSON.stringify(b).length <= 65536 ? b : null;
      }
      function raGuardarConsultaCompleta() {''', 1)
d.rep('''        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';''',
      '''        const hcb = raBuildHcBorrador(); /* v1.22 · fase D */
        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta' + (hcb ? " y después la Historia clínica" : "") + ' para el mismo paciente.</p>';''', 1)
d.rep('''(sugerida ? " <em>(sugerida por el protocolo; márcala solo si es la que quieres)</em>" : "") + "</span></label>";
        $("receta-envio-body").innerHTML = h;''',
      '''(sugerida ? " <em>(sugerida por el protocolo; márcala solo si es la que quieres)</em>" : "") + "</span></label>";
        if (hcb) h += '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-hc" checked /> <span>Incluir la Historia clínica NOM-004 (' +
          raHcApartados(hcb.hc) + ' de 11 apartados). En el Recetario eliges si es nueva, si completa o si reemplaza la del Expediente.</span></label>';
        $("receta-envio-body").innerHTML = h;''', 1)
d.rep('''            if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));''',
      '''            if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));
            if (hcb && $("cc-incluir-hc") && $("cc-incluir-hc").checked) sessionStorage.setItem(RA_HC_INBOX_KEY, JSON.stringify(hcb));
            else sessionStorage.removeItem(RA_HC_INBOX_KEY);''', 1)
d.rep('          get "raPasos"() { return raPasos; },', '''          get "raPasos"() { return raPasos; },
          get "raBuildHcBorrador"() { return raBuildHcBorrador; },
          get "raHcApartados"() { return raHcApartados; },
          get "hcCrear"() { return hcCrear; },''', 1)
d.save()

s = Doc("apps/mg/selftest.js")
m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
assert m, "mg: no encontré el final del arreglo de pruebas"
s.txt = s.txt[:m.start()] + '''}],
          ["v1.22 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente («ra-hc-borrador» con su pacienteId, sin caducidad ni datos extendidos)", () => {
            const svF = fichas, svA = activeFichaId, mapa0 = localStorage.getItem(HC_KEY);
            let b = null, sinHc = "x";
            try {
              fichas = [{ id: "px_hcb", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", rxPacienteId: "px_vr22", expiresAt: Date.now() + 864e5 }]; activeFichaId = "px_hcb";
              const m0 = hcLeerMapa(); delete m0.px_hcb; localStorage.setItem(HC_KEY, JSON.stringify(m0));
              sinHc = raBuildHcBorrador();
              const doc = hcCrear(fichas[0]); doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = hcLeerMapa(); m1.px_hcb = doc; localStorage.setItem(HC_KEY, JSON.stringify(m1));
              b = raBuildHcBorrador();
            } finally {
              fichas = svF; activeFichaId = svA;
              if (mapa0 === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, mapa0);
            }
            return sinHc === null && !!b && b.formato === "ra-hc-borrador" && b.version === "1.0.0" && b.origen.app === "mg" && b.paciente.pacienteId === "px_vr22" &&
              b.paciente.nombre === "Ana Ruiz Prueba" && b.hc.formato === "ra-hc" && b.hc.identificacion.extendida === null && b.hc.caduca === null && b.hc.ahf.texto === "Madre con DM2" &&
              Date.parse(b.expira) - Date.parse(b.creado) === 600000 && JSON.stringify(b).length < 65536 && raHcApartados(b.hc) >= 1;
          }]
''' + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
s.save()

w = Doc("apps/mg/sw.js")
w.rep("MG Assist v1.21", "MG Assist v1.22", 1)
w.rep('const CACHE_NAME = "mg-assist-v1.21";', 'const CACHE_NAME = "mg-assist-v1.22";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "mg",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.21"', 'version: "v1.22"', 1).replace('"157 pruebas"', '"158 pruebas"', 1)
assert nb != blk and 'v1.22' in nb and '158 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'mg-assist-v1.21'") >= 1
e.txt = e.txt.replace("'mg-assist-v1.21'", "'mg-assist-v1.22'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.21 | 157 |", "| mg | MG Assist | v1.22 | 158 |", 1)
c.rep("la píldora «Historia Clínica» de Notas abre la HC NOM-004; piloto del Bloque 4], cita FDA/UE rosuvastatina TFG < 30)",
      "la píldora «Historia Clínica» de Notas abre la HC NOM-004; piloto del Bloque 4] + la HC NOM-004 viaja al Expediente con la consulta completa [`ra-hc-borrador`, piloto de la fase D], cita FDA/UE rosuvastatina TFG < 30)", 1)
c.save()
