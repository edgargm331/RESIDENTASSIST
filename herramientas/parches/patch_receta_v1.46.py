# -*- coding: utf-8 -*-
"""Recetario v1.46 · Bloque 5 del Pulido Final (fila 124): «Próxima cita» en la receta.

Un solo cambio: al emitir la receta se busca en la agenda cifrada la siguiente cita programada del paciente (desde
este momento; no cuenta canceladas, atendidas ni las de otros pacientes) y se guarda en la receta como
proximaCita {fecha, hora}. El PDF (y la impresión de respaldo) de la receta ordinaria la imprime al final:
«Próxima cita: lunes 21 de diciembre de 2026, 17:30 h». Las recetas de controlados no la llevan. Como queda guardada
en la receta, el PDF vuelve a salir igual aunque después cambie la agenda; las recetas viejas no cambian.
En la pestaña Receta, el aviso del paciente dice «Próxima cita: … (saldrá en la receta)».
Sin claves nuevas (va dentro de la receta cifrada); sin cambios clínicos.
+1 prueba (154), tarjeta del Hub, caché receta-assist-v1.46, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.46.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.45</span></h1>', '<h1>Recetario <span class="spec-pill">v1.46</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (153 pruebas)", "Autodiagnóstico determinístico (154 pruebas)", 1)

# Funciones puras (junto al armado de la receta).
d.rep('''      // Cuerpo en bloques que no se parten (cada medicamento completo; indicaciones con al menos 2 renglones).
''', '''      /* v1.46 · Bloque 5: «Próxima cita» en la receta. Al emitir se toma de la agenda cifrada la siguiente cita programada
         del paciente (desde ahora) y se guarda en la receta, para que el PDF vuelva a salir igual después. */
      function proximaCitaPx(pxId, ahora) {
        if (!pxId) return null;
        const now = ahora instanceof Date ? ahora : new Date();
        const hoy = fechaLocalStr(now), minAhora = now.getHours() * 60 + now.getMinutes();
        const prox = ((stateAgenda && stateAgenda.items) || [])
          .filter((c) => c && c.pacienteId === pxId && c.estado === "programada" && isFechaOk(c.fecha) && /^\\d{2}:\\d{2}$/.test(String(c.hora || "")) &&
            (c.fecha > hoy || (c.fecha === hoy && horaMin(c.hora) > minAhora)))
          .sort((a, b) => (a.fecha + " " + a.hora < b.fecha + " " + b.hora ? -1 : 1))[0];
        return prox ? { fecha: prox.fecha, hora: prox.hora } : null;
      }
      function proximaCitaTexto(pc) {
        return pc && isFechaOk(pc.fecha) ? "Próxima cita: " + fechaLarga(pc.fecha) + (pc.hora ? ", " + pc.hora + " h" : "") : "";
      }
      // Cuerpo en bloques que no se parten (cada medicamento completo; indicaciones con al menos 2 renglones).
''', 1)

d.rep('''          blocks.push({ lines: b, keep: Math.min(3, b.length), contLabel: Object.assign({}, b[0], { s: "Indicaciones generales y signos de alarma (continuación):" }) });
        }
        return blocks;
      }''', '''          blocks.push({ lines: b, keep: Math.min(3, b.length), contLabel: Object.assign({}, b[0], { s: "Indicaciones generales y signos de alarma (continuación):" }) });
        }
        const pcTxt = gr.tipo === "ordinaria" ? proximaCitaTexto(rec.proximaCita) : ""; /* v1.46 */
        if (pcTxt) {
          const pl = lines(pcTxt, R - L, "bold", S.indLblSize + 0.5);
          blocks.push({ lines: [{ s: "", x: L, size: S.indSize, h: 6 }].concat(pl.map((s, i) => ({ s, x: L, size: S.indLblSize + 0.5, style: "bold", color: [25, 25, 25], h: i === pl.length - 1 ? S.indLblAfter : S.indLh }))), keep: pl.length + 1 });
        }
        return blocks;
      }''', 1)

d.rep('''              ${rec.indicaciones && gr.tipo === "ordinaria" ? `<p><strong>Indicaciones:</strong> ${esc(rec.indicaciones)}</p>` : ""}''',
      '''              ${rec.indicaciones && gr.tipo === "ordinaria" ? `<p><strong>Indicaciones:</strong> ${esc(rec.indicaciones)}</p>` : ""}
              ${gr.tipo === "ordinaria" && proximaCitaTexto(rec.proximaCita) ? `<p><strong>${esc(proximaCitaTexto(rec.proximaCita))}</strong></p>` : ""}''', 1)

d.rep('''          origen: rxImportCtx ? { app: rxImportCtx.app, borradorId: rxImportCtx.borradorId } : null
        });
        try {
          if (usePrintFallback) {''', '''          origen: rxImportCtx ? { app: rxImportCtx.app, borradorId: rxImportCtx.borradorId } : null
        });
        const proxCita = proximaCitaPx(px.id); /* v1.46: se guarda en la receta y sale en el PDF */
        if (proxCita) rec.proximaCita = proxCita;
        try {
          if (usePrintFallback) {''', 1)

d.rep('''        b.className = "alert ok";
        b.textContent = `Paciente: ${px.nombres} ${px.apellidos}${px.edad ? " · " + px.edad + " años" : ""}${flags.length ? " · " + flags.join(", ") : ""}`;''',
      '''        let pcTxt = "";
        try { const pc = proximaCitaPx(px.id); if (pc) pcTxt = " · Próxima cita: " + fechaCorta(pc.fecha) + " " + pc.hora + " h (saldrá en la receta)"; } catch (_) {} /* v1.46 */
        b.className = "alert ok";
        b.textContent = `Paciente: ${px.nombres} ${px.apellidos}${px.edad ? " · " + px.edad + " años" : ""}${flags.length ? " · " + flags.join(", ") : ""}${pcTxt}`;''', 1)

d.rep('          get "clPerfilCitas"() { return clPerfilCitas; },', '''          get "clPerfilCitas"() { return clPerfilCitas; },
          get "proximaCitaPx"() { return proximaCitaPx; },
          get "proximaCitaTexto"() { return proximaCitaTexto; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("154. v1.46 «Próxima cita» en la receta: la siguiente cita programada del paciente sale en la receta ordinaria y no en la de controlados", () => {
          const sv = stateAgenda;
          try {
            const ahora = new Date(2026, 11, 14, 12, 0);
            stateAgenda = { items: [
              normalizeCita({ id: "c1", pacienteId: "pxN", fecha: "2026-12-14", hora: "09:00", estado: "programada" }),
              normalizeCita({ id: "c2", pacienteId: "pxN", fecha: "2026-12-30", hora: "10:00", estado: "programada" }),
              normalizeCita({ id: "c3", pacienteId: "pxN", fecha: "2026-12-21", hora: "17:30", estado: "programada" }),
              normalizeCita({ id: "c4", pacienteId: "pxN", fecha: "2026-12-16", hora: "08:00", estado: "cancelada" }),
              normalizeCita({ id: "c5", pacienteId: "otro", fecha: "2026-12-15", hora: "08:00", estado: "programada" })
            ] };
            const pc = proximaCitaPx("pxN", ahora);
            const nada = proximaCitaPx("sinCitas", ahora);
            const px = normalizePaciente({ id: "pxN", nombres: "Ana", apellidos: "Prueba" });
            const med = { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" };
            const raw = (x) => x.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
            const ord = buildRecetaRecord({ folioNum: 41, px, medico: med, diagnostico: "Cefalea", items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false }] });
            ord.proximaCita = pc;
            const ctl = buildRecetaRecord({ folioNum: 42, px, medico: med, diagnostico: "Dolor", items: [{ catId: "tramadol", gen: "Tramadol", pres: "50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "II", ab: false }] });
            ctl.proximaCita = pc;
            const rOrd = raw(buildRecetaPdfDoc(ord, null, "marino", null, "carta")), rCtl = raw(buildRecetaPdfDoc(ctl, null, "marino", null, "media"));
            return !!pc && pc.fecha === "2026-12-21" && pc.hora === "17:30" && nada === null &&
              proximaCitaTexto(pc) === "Próxima cita: lunes 21 de diciembre de 2026, 17:30 h" && proximaCitaTexto(null) === "" &&
              /Pr.xima cita: lunes 21 de diciembre de 2026, 17:30 h/.test(rOrd) && !/xima cita/.test(rCtl) &&
              buildPrintHtml(ord, null).includes("Próxima cita: lunes 21 de diciembre de 2026, 17:30 h");
          } finally { stateAgenda = sv; }
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.45", "Recetario v1.46", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.45";', 'const CACHE_NAME = "receta-assist-v1.46";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.45"', 'version: "v1.46"', 1).replace('"153 pruebas"', '"154 pruebas"', 1)
assert nb != blk and 'v1.46' in nb and '154 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.45'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.45'", "'receta-assist-v1.46'")
e.rep("Recetario v1.45: 65 plantillas", "Recetario v1.46: 65 plantillas", 1)
e.rep("y 153/153 pruebas (Consultorio Lite", "y 154/154 pruebas (Consultorio Lite", 1)
e.rep("/153\\/153 pruebas aprobadas/", "/154\\/154 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.45 | 153 |", "| receta | Recetario | v1.46 | 154 |", 1)
c.rep("configurador de citas en línea [días, horario, duración y pausa del enlace `/citas/`; especialidad del Perfil] +",
      "configurador de citas en línea [días, horario, duración y pausa del enlace `/citas/`; especialidad del Perfil] + «Próxima cita» en la receta ordinaria [`proximaCita` guardada al emitir] +", 1)
c.save()
