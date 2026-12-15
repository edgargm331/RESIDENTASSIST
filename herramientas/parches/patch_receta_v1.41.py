# -*- coding: utf-8 -*-
"""Recetario v1.41 · Bloque 5 del Pulido Final (fila 124): la cita lleva la consulta de punta a punta.

Un solo cambio: en la hoja de la cita (#modal-cita-acc) tres acciones nuevas:
  - «Pasar a consulta»: marca la cita como atendida (si estaba programada) y abre la nota SOAP NOM-004 de ese paciente.
  - «Cobrar»: abre la Caja (v1.38) con el paciente y el concepto según el tipo de cita (y el precio de consulta).
  - «Recordatorio por WhatsApp»: abre WhatsApp con el mensaje listo (no se envía solo) al teléfono del paciente;
    el texto lleva solo médico, fecha, hora y lugar: nunca motivo, nota ni diagnóstico (LFPDPPP).
Sin claves nuevas; sin cambios de datos clínicos. +2 pruebas (148 y 149), tarjeta del Hub, caché receta-assist-v1.41,
e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.41.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.40</span></h1>', '<h1>Recetario <span class="spec-pill">v1.41</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (147 pruebas)", "Autodiagnóstico determinístico (149 pruebas)", 1)

d.rep('''      <span class="mini-label">Cambiar estado</span>
      <div class="btn-row" id="ca-states"></div>''', '''      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ca-consulta"><svg class="ic"><use href="#i-plus"/></svg> Pasar a consulta</button>
        <button type="button" class="btn btn-secondary" id="btn-ca-cobrar"><svg class="ic"><use href="#i-hist"/></svg> Cobrar</button>
      </div>
      <button type="button" class="btn btn-secondary" id="btn-ca-wa">Recordatorio por WhatsApp</button>
      <p class="muted" style="margin:0;font-size:12px">El recordatorio lleva solo fecha, hora y lugar; nunca el motivo ni el diagnóstico.</p>
      <span class="mini-label">Cambiar estado</span>
      <div class="btn-row" id="ca-states"></div>''', 1)

d.rep('''      const citaSel = () => stateAgenda.items.find((x) => x.id === agSel) || null;''', '''      const citaSel = () => stateAgenda.items.find((x) => x.id === agSel) || null;

      /* v1.41 · Bloque 5: recordatorio por WhatsApp solo con datos de logística (sin motivo, nota ni diagnóstico; LFPDPPP).
         Pura: devuelve la liga wa.me con el texto listo; el médico decide si lo envía. */
      function waNumeroMx(tel) {
        let d = String(tel || "").replace(/\\D/g, "");
        if (d.length === 10) d = "52" + d;
        else if (d.length === 13 && d.indexOf("521") === 0) d = "52" + d.slice(3);
        return /^\\d{11,15}$/.test(d) ? d : "";
      }
      function waRecordatorio(c, px, medico) {
        const num = waNumeroMx(px && px.telefono);
        if (!num) return { ok: false, error: "Agrega el teléfono del paciente en Pacientes para enviarle recordatorios." };
        const m = medico || {};
        const quien = m.nombre ? (m.tituloProf ? m.tituloProf + " " : "") + m.nombre : "su médico";
        const texto = "Hola, le recordamos su cita con " + quien + " el " + fechaLarga(c.fecha) + " a las " + c.hora + " h" +
          (m.unidad ? " en " + m.unidad : "") + (m.domicilio ? " (" + m.domicilio + ")" : "") + ". Si no puede asistir, por favor avísenos por este medio.";
        return { ok: true, numero: num, texto, url: "https://wa.me/" + num + "?text=" + encodeURIComponent(texto) };
      }
      $("btn-ca-consulta").addEventListener("click", async () => {
        const c = citaSel();
        if (!c) return;
        const px = c.pacienteId ? statePacientes.find((p) => p.id === c.pacienteId) : null;
        if (!px) { showToast("Esta cita no está ligada a un paciente de tu cuenta. Regístralo en Pacientes."); return; }
        if (c.estado === "programada") { try { await setCitaEstado(c.id, "atendida"); } catch (e) { showToast(e.message || "No se pudo marcar la cita."); return; } }
        activePxId = px.id;
        $("modal-cita-acc").classList.remove("open");
        $("modal-agenda").classList.remove("open");
        renderAll();
        openNota(null, px.id);
        showToast("Consulta de " + ((px.identificacion && px.identificacion.iniciales) || px.nombres) + ": cita marcada como atendida.");
      });
      $("btn-ca-cobrar").addEventListener("click", () => {
        const c = citaSel();
        if (!c) return;
        const px = c.pacienteId ? statePacientes.find((p) => p.id === c.pacienteId) : null;
        $("modal-cita-acc").classList.remove("open");
        $("modal-agenda").classList.remove("open");
        openCaja();
        $("caja-concepto").value = c.tipo === "subsecuente" ? "Consulta subsecuente" : "Consulta";
        if (px) $("caja-px").value = px.id;
        if (stateCaja.ajustes.precioConsulta && !$("caja-monto").value) $("caja-monto").value = String(stateCaja.ajustes.precioConsulta);
      });
      $("btn-ca-wa").addEventListener("click", () => {
        const c = citaSel();
        if (!c) return;
        const px = c.pacienteId ? statePacientes.find((p) => p.id === c.pacienteId) : null;
        const r = waRecordatorio(c, px, readMedico());
        if (!r.ok) { showToast(r.error); return; }
        const w = window.open(r.url, "_blank", "noopener");
        if (!w) window.location.href = r.url;
      });''', 1)

d.rep('          get "medsActivosPx"() { return medsActivosPx; },', '''          get "medsActivosPx"() { return medsActivosPx; },
          get "waNumeroMx"() { return waNumeroMx; },
          get "waRecordatorio"() { return waRecordatorio; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", '''        t("148. v1.41 Recordatorio por WhatsApp: número de México, sin motivo, nota ni diagnóstico y sin teléfono no hay liga", () => {
          const c = { fecha: "2026-12-16", hora: "10:30", motivo: "DIAGNOSTICO_SECRETO", nota: "NOTA_PRIVADA", tipo: "primera" };
          const med = { nombre: "Edgar Prueba", tituloProf: "Dr.", unidad: "Consultorio Centro", domicilio: "" };
          const r = waRecordatorio(c, { telefono: "445 123 4567" }, med);
          const dec = r.ok ? decodeURIComponent(r.url.split("?text=")[1]) : "";
          const sinTel = waRecordatorio(c, { telefono: "" }, med);
          return r.ok && r.numero === "524451234567" && /^https:\\/\\/wa\\.me\\/524451234567\\?text=/.test(r.url) && /Dr\\. Edgar Prueba/.test(dec) && /10:30 h/.test(dec) && /Consultorio Centro/.test(dec) &&
            !/DIAGNOSTICO_SECRETO|NOTA_PRIVADA/.test(dec) && sinTel.ok === false && waNumeroMx("+52 1 445 123 4567") === "524451234567" && waNumeroMx("123") === "";
        });

        t("149. v1.41 La cita trae «Pasar a consulta», «Cobrar» y «Recordatorio por WhatsApp»", () =>
          !!document.getElementById("btn-ca-consulta") && !!document.getElementById("btn-ca-cobrar") && !!document.getElementById("btn-ca-wa"));

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.40", "Recetario v1.41", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.40";', 'const CACHE_NAME = "receta-assist-v1.41";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.40"', 'version: "v1.41"', 1).replace('"147 pruebas"', '"149 pruebas"', 1)
assert nb != blk and 'v1.41' in nb and '149 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.40'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.40'", "'receta-assist-v1.41'")
e.rep("Recetario v1.40: 65 plantillas", "Recetario v1.41: 65 plantillas", 1)
e.rep("y 147/147 pruebas (Consultorio Lite", "y 149/149 pruebas (Consultorio Lite", 1)
e.rep("/147\\/147 pruebas aprobadas/", "/149\\/149 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.40 | 147 |", "| receta | Recetario | v1.41 | 149 |", 1)
c.rep("línea de tiempo sin tope, «Nueva consulta»] +", "línea de tiempo sin tope, «Nueva consulta»] + cita con «Pasar a consulta», «Cobrar» y recordatorio por WhatsApp [solo fecha, hora y lugar] +", 1)
c.save()
