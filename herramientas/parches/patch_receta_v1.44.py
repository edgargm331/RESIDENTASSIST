# -*- coding: utf-8 -*-
"""Recetario v1.44 · Bloque 5 del Pulido Final (fila 124): configurador de citas en línea (Consultorio Lite, /citas/).

Un solo cambio: antes «Publicar enlace» mandaba siempre lunes a viernes de 09:00 a 18:00 como «Medicina General».
Ahora, en Agenda > En línea, el médico elige:
  - Días de consulta (Lun a Dom, pastillas).
  - Horario: abre y cierra (la duración ya existía: 15, 20, 30, 45 o 60 min).
  - «Recibir citas en línea»: desmarcado pausa el enlace sin borrarlo (active: false).
  - La especialidad visible sale del Perfil (ra_v1_med_especialidad); si está vacía, «Medicina General».
Debajo, en vivo: «Tus pacientes verán: Lun, Mar… · de 09:00 a 18:00 h · citas de 30 min (18 por día)».
Valida antes de publicar (enlace, nombre, al menos un día, cierre después de apertura y que quepa una consulta); la nube
vuelve a validar. Al conectar la cuenta se cargan los días, horario y pausa guardados. De paso, «OTP» pasa a «código».
Sin claves nuevas en el teléfono; ningún dato clínico va a la nube. +1 prueba (152), tarjeta del Hub, caché
receta-assist-v1.44, e2e (e2e_ra y e2e_fase2) y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.44.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.43</span></h1>', '<h1>Recetario <span class="spec-pill">v1.44</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (151 pruebas)", "Autodiagnóstico determinístico (152 pruebas)", 1)

d.rep("    #modal-confirm.modal-backdrop { z-index: 95; }\n", '''    #modal-confirm.modal-backdrop { z-index: 95; }
    /* v1.44 · Citas en línea: días de consulta como pastillas */
    .cl-dias { display: flex; flex-wrap: wrap; gap: 6px; }
    .cl-dia { display: inline-flex; align-items: center; gap: 6px; min-height: 36px; padding: 4px 12px; border-radius: 999px; border: 1px solid var(--line-2); background: var(--card-2); color: var(--muted); font-size: 13px; font-weight: 650; cursor: pointer; user-select: none; }
    .cl-dia input { margin: 0; accent-color: var(--gold); }
    .cl-dia:has(input:checked) { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }
''', 1)

d.rep('<label class="mini-label" for="cl-rec-code">Código OTP</label>', '<label class="mini-label" for="cl-rec-code">Código del correo</label>', 1)
d.rep('id="btn-cl-rec-otp">Enviar OTP</button>', 'id="btn-cl-rec-otp">Enviar código</button>', 1)

d.rep('''        <div class="btn-duo">
          <button type="button" class="btn btn-primary btn-sm" id="btn-cl-rec-save-prof">Publicar enlace</button>''', '''        <div>
          <span class="mini-label">Días de consulta</span>
          <div class="cl-dias" id="cl-rec-dias" role="group" aria-label="Días de consulta">
            <label class="cl-dia"><input type="checkbox" data-dia="1" checked /> Lun</label>
            <label class="cl-dia"><input type="checkbox" data-dia="2" checked /> Mar</label>
            <label class="cl-dia"><input type="checkbox" data-dia="3" checked /> Mié</label>
            <label class="cl-dia"><input type="checkbox" data-dia="4" checked /> Jue</label>
            <label class="cl-dia"><input type="checkbox" data-dia="5" checked /> Vie</label>
            <label class="cl-dia"><input type="checkbox" data-dia="6" /> Sáb</label>
            <label class="cl-dia"><input type="checkbox" data-dia="0" /> Dom</label>
          </div>
        </div>
        <div class="grid-2">
          <div><label class="mini-label" for="cl-rec-ini">Abre a las</label><input type="time" id="cl-rec-ini" value="09:00" step="900" /></div>
          <div><label class="mini-label" for="cl-rec-fin">Cierra a las</label><input type="time" id="cl-rec-fin" value="18:00" step="900" /></div>
        </div>
        <label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="cl-rec-activo" checked /> Recibir citas en línea (desmárcalo para pausar el enlace sin borrarlo)</label>
        <p class="muted" id="cl-rec-resumen" style="margin:0" aria-live="polite"></p>
        <div class="btn-duo">
          <button type="button" class="btn btn-primary btn-sm" id="btn-cl-rec-save-prof">Publicar enlace</button>''', 1)

d.rep('''      function setRecCloudMsg(msg, kind) {''', '''      /* v1.44 · Bloque 5: configurador de citas en línea. Antes se publicaba fijo de lunes a viernes de 09:00 a 18:00 como
         «Medicina General»; ahora el médico elige días, horario, duración y si recibe citas. Pura: valida y arma lo que va a
         /v1/consultorio/profile (la nube vuelve a validar). Ningún dato clínico va a la nube. */
      const CL_DIAS = [[1, "Lun"], [2, "Mar"], [3, "Mié"], [4, "Jue"], [5, "Vie"], [6, "Sáb"], [0, "Dom"]];
      function clMin(hm) {
        const m = /^([01]\\d|2[0-3]):([0-5]\\d)$/.exec(String(hm || ""));
        return m ? Number(m[1]) * 60 + Number(m[2]) : NaN;
      }
      function clPerfilCitas(f) {
        const x = f || {};
        const slug = String(x.slug || "").trim().toLowerCase();
        const dias = Array.from(new Set((Array.isArray(x.dias) ? x.dias : []).map(Number).filter((n) => Number.isInteger(n) && n >= 0 && n <= 6)))
          .sort((a, b) => ((a + 6) % 7) - ((b + 6) % 7));
        const dur = Number(x.duracion) || 30;
        const ini = String(x.inicio || "").slice(0, 5), fin = String(x.fin || "").slice(0, 5);
        const a = clMin(ini), b = clMin(fin);
        const perfil = {
          slug, displayName: String(x.nombre || "").trim().slice(0, 80),
          specialty: String(x.especialidad || "").trim().slice(0, 60) || "Medicina General",
          locationText: String(x.ubicacion || "").trim().slice(0, 140),
          slotMinutes: dur, workDays: dias, startHour: ini, endHour: fin, active: x.activo !== false
        };
        const errHorario = [];
        if (!dias.length) errHorario.push("Elige al menos un día de consulta.");
        if (![15, 20, 30, 45, 60].includes(dur)) errHorario.push("La duración debe ser de 15, 20, 30, 45 o 60 minutos.");
        if (!isFinite(a) || !isFinite(b) || a >= b) errHorario.push("La hora de cierre debe ser después de la de apertura.");
        else if (b - a < dur) errHorario.push("El horario no alcanza para una consulta de " + dur + " minutos.");
        const errores = [];
        if (!/^[a-z0-9-]{3,40}$/.test(slug)) errores.push("El enlace público lleva de 3 a 40 letras minúsculas, números o guiones (sin acentos ni espacios).");
        if (!perfil.displayName) errores.push("Escribe el nombre que verán tus pacientes.");
        errHorario.forEach((e) => errores.push(e));
        const espacios = errHorario.length ? 0 : Math.floor((b - a) / dur);
        const nombresDias = dias.map((n) => (CL_DIAS.find((z) => z[0] === n) || [n, ""])[1]).join(", ");
        const resumen = !perfil.active ? "Enlace en pausa: tus pacientes no pueden pedir cita hasta que lo vuelvas a activar."
          : errHorario.length ? errHorario[0]
          : "Tus pacientes verán: " + nombresDias + " · de " + ini + " a " + fin + " h · citas de " + dur + " min (" + espacios + " por día).";
        return { ok: errores.length === 0, errores, perfil, resumen, espacios };
      }
      function clLeerFormCitas() {
        return {
          slug: $("cl-rec-slug").value, nombre: $("cl-rec-nombre").value, ubicacion: $("cl-rec-ubic").value,
          duracion: Number($("cl-rec-dur").value) || 30,
          dias: Array.from(document.querySelectorAll("#cl-rec-dias input[data-dia]:checked")).map((i) => Number(i.getAttribute("data-dia"))),
          inicio: $("cl-rec-ini").value, fin: $("cl-rec-fin").value, activo: $("cl-rec-activo").checked,
          especialidad: readMedico().especialidad || ""
        };
      }
      function clActualizarResumen() {
        if ($("cl-rec-resumen")) $("cl-rec-resumen").textContent = clPerfilCitas(clLeerFormCitas()).resumen;
      }
      function clPintarFormCitas(p) {
        if (!p) return;
        const dias = Array.isArray(p.workDays) ? p.workDays.map(Number) : [1, 2, 3, 4, 5];
        document.querySelectorAll("#cl-rec-dias input[data-dia]").forEach((i) => { i.checked = dias.includes(Number(i.getAttribute("data-dia"))); });
        if (clMin(p.startHour) >= 0) $("cl-rec-ini").value = p.startHour;
        if (clMin(p.endHour) >= 0) $("cl-rec-fin").value = p.endHour;
        $("cl-rec-activo").checked = p.active !== false;
        clActualizarResumen();
      }
      if ($("cl-rec-dias")) {
        $("cl-rec-dias").addEventListener("change", clActualizarResumen);
        ["cl-rec-dur", "cl-rec-ini", "cl-rec-fin", "cl-rec-activo"].forEach((id) => { $(id).addEventListener("change", clActualizarResumen); $(id).addEventListener("input", clActualizarResumen); });
        clActualizarResumen();
      }
      function setRecCloudMsg(msg, kind) {''', 1)

d.rep('''            setRecCloudMsg("OTP enviado a " + $("cl-rec-email").value.trim() + ".", "ok");''',
      '''            setRecCloudMsg("Código enviado a " + $("cl-rec-email").value.trim() + ". Revisa tu correo.", "ok");''', 1)
d.rep('''              $("cl-rec-dur").value = String(pRes.profile.slotMinutes || 30);
            }''', '''              $("cl-rec-dur").value = String(pRes.profile.slotMinutes || 30);
              clPintarFormCitas(pRes.profile); /* v1.44 */
            }''', 1)
d.rep('''            const r = await cloudRecClient.saveConsultorioProfile({
              slug: $("cl-rec-slug").value.trim().toLowerCase(),
              displayName: $("cl-rec-nombre").value.trim(),
              specialty: "Medicina General",
              locationText: $("cl-rec-ubic").value.trim(),
              slotMinutes: Number($("cl-rec-dur").value) || 30,
              workDays: [1, 2, 3, 4, 5],
              startHour: "09:00",
              endHour: "18:00",
              active: true
            });
            setRecCloudMsg("Enlace público activo: ?doc=" + r.profile.slug, "ok");''', '''            const v = clPerfilCitas(clLeerFormCitas()); /* v1.44: días, horario y pausa que eligió el médico */
            if (!v.ok) { setRecCloudMsg(v.errores.join(" "), "danger"); return; }
            const r = await cloudRecClient.saveConsultorioProfile(v.perfil);
            setRecCloudMsg(r.profile && r.profile.active === false
              ? "Enlace en pausa: ?doc=" + r.profile.slug + " no recibe citas hasta que lo vuelvas a activar."
              : "Enlace público activo: ?doc=" + r.profile.slug + ". " + v.resumen, "ok");''', 1)

d.rep('          get "fechaLocalStr"() { return fechaLocalStr; },', '''          get "fechaLocalStr"() { return fechaLocalStr; },
          get "clPerfilCitas"() { return clPerfilCitas; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("152. v1.44 Citas en línea: días, horario y pausa del enlace; valida antes de publicar y resume lo que verán los pacientes", () => {
          const base = { slug: "dr-prueba", nombre: "Dr. Prueba", ubicacion: "Centro", duracion: 30, dias: [6, 1, 3, 3], inicio: "16:00", fin: "20:00", activo: true, especialidad: "" };
          const bien = clPerfilCitas(base);
          const sinDias = clPerfilCitas(Object.assign({}, base, { dias: [] }));
          const alReves = clPerfilCitas(Object.assign({}, base, { inicio: "20:00", fin: "16:00" }));
          const corto = clPerfilCitas(Object.assign({}, base, { inicio: "16:00", fin: "16:20" }));
          const mala = clPerfilCitas(Object.assign({}, base, { slug: "Dr García" }));
          const pausa = clPerfilCitas(Object.assign({}, base, { activo: false }));
          const esp = clPerfilCitas(Object.assign({}, base, { especialidad: "Pediatría" }));
          return bien.ok && bien.perfil.workDays.join(",") === "1,3,6" && bien.perfil.startHour === "16:00" && bien.perfil.endHour === "20:00" && bien.perfil.slotMinutes === 30 &&
            bien.perfil.specialty === "Medicina General" && esp.perfil.specialty === "Pediatría" && bien.perfil.active === true && bien.espacios === 8 && /Lun, Mié, Sáb/.test(bien.resumen) &&
            !sinDias.ok && !alReves.ok && !corto.ok && !mala.ok && pausa.ok && pausa.perfil.active === false && /pausa/i.test(pausa.resumen) &&
            document.querySelectorAll("#cl-rec-dias input[data-dia]").length === 7 && !!document.getElementById("cl-rec-activo") && !!document.getElementById("cl-rec-ini");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.43", "Recetario v1.44", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.43";', 'const CACHE_NAME = "receta-assist-v1.44";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.43"', 'version: "v1.44"', 1).replace('"151 pruebas"', '"152 pruebas"', 1)
assert nb != blk and 'v1.44' in nb and '152 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.43'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.43'", "'receta-assist-v1.44'")
e.rep("Recetario v1.43: 65 plantillas", "Recetario v1.44: 65 plantillas", 1)
e.rep("y 151/151 pruebas (Consultorio Lite", "y 152/152 pruebas (Consultorio Lite", 1)
e.rep("/151\\/151 pruebas aprobadas/", "/152\\/152 pruebas aprobadas/", 1)
e.save()

f2 = Doc("pruebas/e2e_fase2.cjs")
f2.rep("/OTP enviado/.test((document.getElementById('cl-rec-status') || {}).textContent || '')",
       "/Código enviado|OTP enviado/.test((document.getElementById('cl-rec-status') || {}).textContent || '')", 1)
f2.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.43 | 151 |", "| receta | Recetario | v1.44 | 152 |", 1)
c.rep("fecha local de México en recetas y documentos (no UTC) +", "fecha local de México en recetas y documentos (no UTC) + configurador de citas en línea [días, horario, duración y pausa del enlace `/citas/`; especialidad del Perfil] +", 1)
c.save()
