# -*- coding: utf-8 -*-
"""Recetario v1.68 · Tu página principal simplificada (pedido del médico, 24–25 dic 2026: «IMPLEMENTALO» + simplificar para usuarios nuevos sin perder funcionalidad ni calidad).

Un solo registro (médico general, residente o estudiante), el Expediente a la mano y la app de tu especialidad abierta ahí mismo, que se
cambia cuando quieras. La lógica y los estilos van en dos archivos nuevos, principal.js y principal.css; aquí solo se conectan:
- <head>: no se asoma la vista clásica mientras arranca; y si esta página se abre DENTRO de la página principal (una especialidad que
  «regresa al Recetario»), avisa y se detiene en vez de cargarse otra vez.
- CSP: frame-src 'self' para poder abrir las otras apps adentro (solo del mismo sitio).
- renderAll(), el bloqueo, «Atender» y la nota completa avisan a la página principal; ella recibe las funciones una sola vez en iniciar().
- Nueva sección cifrada «consulta» (ra_v1_receta_consulta): lo que se está escribiendo no se pierde al bloquearse.
- Un paciente ficticio lleva practica: true en su ficha (no depende del perfil de quien entra): sus notas y su PDF lo dicen y no piden cédula.
- «Volver a <app>» y «Pasar a consulta» de la agenda abren la app o la consulta aquí mismo, sin salir de la página.
- Botón «Copiar código» en #modal-recovery para guardar el código de 24 caracteres sin transcribirlo a mano.
- Claves nuevas compartidas: ra_v1_principal, ra_v1_perfil_rol, ra_v1_principal_esp y ra_v1_principal_guia. Ninguna se borró ni cambió de nombre.
Con ra_v1_principal = "0" queda la vista clásica de siempre. Sin cambios clínicos: mismas alertas, dosis, 222 plantillas, validaciones y documentos.

Uso:  python herramientas/parches/patch_receta_v1.68.py
"""
import os, sys, hashlib, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA, NUEVA, N0, N1 = "1.67", "1.68", 175, 183

d = Doc("apps/receta/index.html")
d.rep("v%s</span></h1>" % VIEJA, "v%s</span></h1>" % NUEVA, 1)
d.rep("Autodiagnóstico determinístico (%d pruebas)" % N0, "Autodiagnóstico determinístico (%d pruebas)" % N1, 1)
d.rep("Ejecutar pruebas (%d)</button>" % N0, "Ejecutar pruebas (%d)</button>" % N1, 1)
d.rep("?v=" + VIEJA, "?v=" + NUEVA, 3)
d.rep("frame-src 'none'", "frame-src 'self'", 1)

# 1) Cabeza: aviso a la página principal y arranque sin parpadeo
d.rep('''  <script>
    (function () {
      try {
        var t = localStorage.getItem("ra_v1_theme");
''', '''  <script>
    /* v1.68 · Dentro de la página principal, una app que «regresa al Recetario» solo avisa: no se abre otro Recetario adentro */
    (function () {
      try {
        if (window.parent !== window && window.parent.RAPrincipal && window.parent.RAPrincipal.recibe(location.hash, window)) { window.stop(); return; }
      } catch (_) {}
      try {
        var a = localStorage.getItem("ra_v1_principal");
        if (a === "1" || (a !== "0" && !localStorage.getItem("ra_v1_receta_boveda"))) document.documentElement.dataset.pr = "espera";
      } catch (_) {}
    })();
    (function () {
      try {
        var t = localStorage.getItem("ra_v1_theme");
''', 1)
d.rep('  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n', '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n  <link rel="stylesheet" href="./principal.css?v=%s" />\n' % NUEVA, 1)
d.rep('  <script src="./plantillas.js?v=%s"></script>\n' % NUEVA, '  <script src="./plantillas.js?v=%s"></script>\n  <script src="./principal.js?v=%s"></script>\n' % (NUEVA, NUEVA), 1)

# 1b) Botón «Copiar código» en #modal-recovery para nuevos usuarios
d.rep('''        <div class="code-box" id="rec-code-display"></div>
        <div><label class="mini-label" for="rec-confirm-4">''', '''        <div class="code-box" id="rec-code-display"></div>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-rec-copy">Copiar código</button>
        <div><label class="mini-label" for="rec-confirm-4">''', 1)
d.rep('''      $("btn-rec-ack").addEventListener("click", recTryClose);''', '''      $("btn-rec-ack").addEventListener("click", recTryClose);
      $("btn-rec-copy").addEventListener("click", async () => {
        const cod = ($("rec-code-display").textContent || "").trim();
        if (!cod) return;
        try { await navigator.clipboard.writeText(cod); showToast("Código copiado. Guárdalo en un lugar seguro."); }
        catch (_) { showToast("Anótalo en papel o en un lugar seguro."); }
      });''', 1)

# 2) Bóveda: la sección «consulta»
d.rep('RK("resultados"), RK("caja")];', 'RK("resultados"), RK("caja"), RK("consulta")];', 1)
d.rep('''        vaultDek = dek;
        vaultId = vId;
        statePacientes = [];
''', '''        try { localStorage.removeItem(RK("consulta")); } catch (_) {} /* v1.68 · lo que otra cuenta dejó a medias no se abre con la llave nueva */
        vaultDek = dek;
        vaultId = vId;
        statePacientes = [];
''', 1)

# 2b) Expediente de práctica: la marca va en el paciente, no en el perfil de quien entra
d.rep('''          avisoPrivacidadFecha: r.avisoPrivacidadFecha || "",
          creado: r.creado || new Date().toISOString(),
''', '''          avisoPrivacidadFecha: r.avisoPrivacidadFecha || "",
          ...(r.practica ? { practica: true } : {}), /* v1.68 · caso ficticio para practicar */
          creado: r.creado || new Date().toISOString(),
''', 1)
d.rep('''          avisoPrivacidadFecha: $("px-aviso-ok").checked ? fechaLocalStr() : ""
        });
        const nextList = statePacientes.some((p) => p.id === rec.id)
''', '''          avisoPrivacidadFecha: $("px-aviso-ok").checked ? fechaLocalStr() : "",
          practica: pxPractica($("px-id").value) /* v1.68 */
        });
        const nextList = statePacientes.some((p) => p.id === rec.id)
''', 1)
d.rep('''      function docPacienteCopy(px) {
''', '''      /* v1.68 · ¿Es un caso de práctica? Lo que ya existe conserva su marca; lo nuevo la lleva solo en el perfil de estudiante */
      function pxPractica(id) {
        const px = id ? statePacientes.find((p) => p.id === id) : null;
        return px ? !!px.practica : !!(window.RAPrincipal && window.RAPrincipal.estudiante());
      }
      const sinCedula = (faltan, practica) => (practica ? faltan.filter((x) => !/^Cédula/.test(x)) : faltan);
      function pdfPractica(ctx) {
        const { doc, L } = ctx;
        pdfEnsure(ctx, 24);
        doc.setFont("helvetica", "bold"); doc.setFontSize(11); doc.setTextColor(170, 30, 30);
        doc.text(pdfSafe("CASO DE PRÁCTICA. PACIENTE FICTICIO, SIN VALIDEZ CLÍNICA"), L, ctx.y);
        ctx.y += 18;
      }
      function docPacienteCopy(px) {
''', 1)
d.rep('''        const missing = validateNota({
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "",
          subjetivo: v("nota-subj"), exploracion: v("nota-expl"),
          diagnostico: v("nota-diag"), plan: v("nota-plan")
        }, m);
''', '''        const practica = !!(px && px.practica); /* v1.68 */
        const missing = sinCedula(validateNota({
          pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "",
          subjetivo: v("nota-subj"), exploracion: v("nota-expl"),
          diagnostico: v("nota-diag"), plan: v("nota-plan")
        }, m), practica);
''', 1)
d.rep('''          diagnostico: v("nota-diag"), cie10: v("nota-cie10"), plan: v("nota-plan"), pronostico: v("nota-pron")
        });
        try {
''', '''          diagnostico: v("nota-diag"), cie10: v("nota-cie10"), plan: v("nota-plan"), pronostico: v("nota-pron")
        });
        if (practica) rec.practica = true;
        try {
''', 1)
d.rep('''        const ctx = pdfDocBegin(pseudoRec, "HISTORIA CLÍNICA NOM-004-SSA3-2012", membreteId, imgs);
        pdfPatientBlock(ctx);
''', '''        const ctx = pdfDocBegin(pseudoRec, "HISTORIA CLÍNICA NOM-004-SSA3-2012", membreteId, imgs);
        pdfPatientBlock(ctx);
        if (px && px.practica) pdfPractica(ctx); /* v1.68 */
''', 1)
d.rep('''            folio: n.folio, titulo: (n.tipo || "Nota clínica") + ''', '''            folio: n.folio, titulo: (n.practica ? "Práctica · " : "") + (n.tipo || "Nota clínica") + ''', 1)

# 3) Avisos a la página principal
d.rep('''      function lockVault(reason) {
''', '''      function lockVault(reason) {
        if (window.RAPrincipal) window.RAPrincipal.antesDeBloquear(reason); /* v1.68 · guarda cifrado lo que estabas escribiendo */
''', 1)
d.rep('''        if (vaultDek) renderCajaCard(); /* v1.38 · Caja de hoy */
        renderInboxUi();
''', '''        if (vaultDek) renderCajaCard(); /* v1.38 · Caja de hoy */
        renderInboxUi();
        if (window.RAPrincipal) window.RAPrincipal.pinta(); /* v1.68 */
''', 1)
d.rep('''        btn.textContent = "Atender en " + (ATENDER_APPS[sel.value] || "MG");
''', '''        btn.textContent = window.RAPrincipal && window.RAPrincipal.activa() ? (window.RAPrincipal.estudiante() ? "Practicar" : "Atender") : "Atender en " + (ATENDER_APPS[sel.value] || "MG");
''', 1)
d.rep('''        $("modal-agenda").classList.remove("open");
        renderAll();
        openNota(null, px.id);
''', '''        $("modal-agenda").classList.remove("open");
        renderAll();
        if (!(window.RAPrincipal && window.RAPrincipal.activa() && window.RAPrincipal.atender(px.id))) openNota(null, px.id); /* v1.68 */
''', 1)
# «Volver a <app>»: dentro de la página principal la app se abre aquí mismo
d.rep('''      function volverUrl(id) {''', '''      /* v1.68 · con la página principal, «Volver a MG» la abre aquí mismo; sin ella, como siempre */
      function volverA(app) {
        const url = volverUrl(app);
        if (!url) return;
        if (window.RAPrincipal && window.RAPrincipal.abrir(app)) { volverCtx = null; notaVolverCtx = null; renderInboxUi(); return; }
        window.location.assign(url);
      }
      function volverUrl(id) {''', 1)
d.rep('''() => { const url = volverUrl(volverCtx && volverCtx.app); if (url) window.location.assign(url); };''', '''() => volverA(volverCtx && volverCtx.app);''', 1)
d.rep('''() => { const url = volverUrl(notaVolverCtx && notaVolverCtx.app); if (url) window.location.assign(url); };''', '''() => volverA(notaVolverCtx && notaVolverCtx.app);''', 2)
d.rep('''        const px = statePacientes.find((p) => p.id === expPxId) || null;
        const destino = ''', '''        if (window.RAPrincipal && window.RAPrincipal.activa()) { window.RAPrincipal.atender(expPxId); return; } /* v1.68 · sin salir de la página */
        const px = statePacientes.find((p) => p.id === expPxId) || null;
        const destino = ''', 1)
d.rep('''          showToast(`Nota ${rec.folio} emitida y guardada cifrada.`);
''', '''          showToast(`Nota ${rec.folio} emitida y guardada cifrada.`);
          if (window.RAPrincipal) window.RAPrincipal.notaEmitida(px.id, goReceta); /* v1.68 */
''', 1)
d.rep('''        const mem = memSnapshot(), ls = lsSnapshotRa();
        try { return await fn(); }
        finally { lsRestoreRa(ls); memRestore(mem); renderAll(); }
''', '''        const mem = memSnapshot(), ls = lsSnapshotRa();
        if (window.RAPrincipal) window.RAPrincipal.pausa(true); /* v1.68 · las pruebas abren y cierran cuentas de mentira */
        try { return await fn(); }
        finally { lsRestoreRa(ls); memRestore(mem); if (window.RAPrincipal) window.RAPrincipal.pausa(false); renderAll(); }
''', 1)
d.rep('''          const code = await createVault(p1, { pin });
          pedirPersistencia();
          ["v-create-pin", "v-create-pin2", "v-create-pass", "v-create-pass2"].forEach((id) => { $(id).value = ""; });
          $("rec-code-display").textContent = code;
          $("rec-confirm-4").value = "";
          $("rec-show-mode").classList.remove("hidden");
          $("rec-use-mode").classList.add("hidden");
          $("modal-recovery").classList.add("open");
''', '''          const code = await createVault(p1, { pin });
          ["v-create-pin", "v-create-pin2", "v-create-pass", "v-create-pass2"].forEach((id) => { $(id).value = ""; });
          mostrarCodigoNuevo(code);
''', 1)
d.rep('''      $("btn-create-frase-toggle").addEventListener("click",''', '''      function mostrarCodigoNuevo(code) {
        pedirPersistencia();
        $("rec-code-display").textContent = code;
        $("rec-confirm-4").value = "";
        $("rec-show-mode").classList.remove("hidden");
        $("rec-use-mode").classList.add("hidden");
        $("modal-recovery").classList.add("open");
      }
      $("btn-create-frase-toggle").addEventListener("click",''', 1)

# 4) Un caso de práctica se dice en el PDF
d.rep('''        if (rec.estado === "anulada") {
          pdfEnsure(ctx, 24);
          doc.setFont("helvetica", "bold"); doc.setFontSize(11); doc.setTextColor(170, 30, 30);
          doc.text(pdfSafe("NOTA ANULADA"''', '''        if (rec.practica) pdfPractica(ctx); /* v1.68 · Expediente de práctica (estudiantes) */
        if (rec.estado === "anulada") {
          pdfEnsure(ctx, 24);
          doc.setFont("helvetica", "bold"); doc.setFontSize(11); doc.setTextColor(170, 30, 30);
          doc.text(pdfSafe("NOTA ANULADA"''', 1)

# 5) Lo que la página principal puede hacer (se le entrega una vez; nada queda en window)
d.rep('''      importHashPending = window.location.hash === "#importar";
''', '''      /* v1.68 · Página principal (principal.js). Usa estas funciones, las mismas del resto del Recetario */
      const prUltimos = (n) => {
        const t = new Map(), dx = new Map();
        [stateNotas, stateRecetas, stateEstudios, stateRefs, stateResultados].forEach((st) => (st.items || []).forEach((r) => {
          const id = r.paciente && r.paciente.id, iso = String(r.creada || r.emitida || r.fecha || "");
          if (!id || r.estado === "anulada" || (t.has(id) && iso <= t.get(id))) return;
          t.set(id, iso); if (r.diagnostico) dx.set(id, r.diagnostico);
        }));
        return statePacientes.map((p, i) => ({ p, i, u: t.get(p.id) || "", dx: dx.get(p.id) || "" })).sort((a, b) => (a.u < b.u ? 1 : a.u > b.u ? -1 : a.i - b.i)).slice(0, n);
      };
      const prBase = {
        esc, toast: showToast, confirmar: appConfirm, setTab, renderAll, actividad: touchActivity, atenderKey: ATENDER_KEY,
        abierta: () => !!vaultDek, hayCuenta: () => !!localStorage.getItem(RK("boveda")), bloquear: () => { lockVault("Sesión cerrada"); showToast("Sesión cerrada."); },
        hayPendiente: () => !!(accionHashPending || importHashPending || notaHashPending || readInbox().ok || readNotaInbox().ok),
        medico: readMedico, pinError: pinFormatoError, appPreferida: atenderAppPreferida, tema: () => $("btn-theme").click(),
        guardarMedico: (m) => { if (m.nombre) safeSet(MK("med_nombre"), m.nombre); if (m.cedula) safeSet(MK("med_cedula"), m.cedula); loadMedicoUi(); renderAll(); },
        crearCuenta: async (pin) => { mostrarCodigoNuevo(await createVault("", { pin })); },
        recuperar: async (txt, pass) => { await importRecetaBackup(JSON.parse(txt), pass); lockVault("Cuenta recuperada"); },
        sinPin: () => !$("pin-promo-card").classList.contains("hidden"), crearPin: () => $("btn-promo-pin").click(),
        pacientes: () => statePacientes, activo: () => activePxId, fijarActivo: (id) => { activePxId = id; }, expediente: () => expPxId, recientes: prUltimos, edadMeses: (p) => pedEdadMeses(p), alergias: ALLERGY_CLASSES, alergiasTxt: pxAlergiasTxt,
        abrirExpediente: (id) => openExpediente(id), cerrarExpediente: () => $("modal-expediente").classList.remove("open"),
        editarPaciente: (id) => { const p = statePacientes.find((x) => x.id === id); if (p) fillPxForm(p); },
        guardarPaciente: async (raw) => {
          const em = raw.fechaNac ? pedEdadMeses({ fechaNac: raw.fechaNac }) : null;
          const rec = normalizePaciente(Object.assign({}, raw, em !== null && !raw.edad ? { edad: em >= 12 ? Math.floor(em / 12) : "", edadMeses: em < 12 ? em : "" } : {}));
          const nueva = [rec].concat(statePacientes);
          await persistSection("pacientes", nueva);
          statePacientes = nueva; activePxId = rec.id; renderAll();
          return rec;
        },
        sembrar: async (lista) => { const nueva = lista.map((x) => normalizePaciente(x)).concat(statePacientes); await persistSection("pacientes", nueva); statePacientes = nueva; },
        guardarNota: async (n) => {
          const px = statePacientes.find((p) => p.id === n.pxId), m = readMedico(), practica = !!(px && px.practica);
          const faltan = sinCedula(validateNota({ pacienteNombre: px ? (px.nombres + " " + px.apellidos).trim() : "", subjetivo: n.nota, exploracion: n.exploracion, diagnostico: n.dx, plan: n.plan }, m), practica);
          if (faltan.length) return { ok: false, faltan };
          const rec = buildNotaRecord({ folioNum: stateNotas.nextFolio, px, medico: m, tipo: n.tipo, motivo: n.motivo, subjetivo: n.nota, exploracion: n.exploracion, signos: n.signos, diagnostico: n.dx, cie10: n.cie10, plan: n.plan, pronostico: n.pronostico });
          if (practica) rec.practica = true;
          await saveAndEmitDoc("notas", rec);
          activePxId = px.id; renderAll();
          return { ok: true, folio: rec.folio };
        },
        notaCompleta: (n, id) => openNota(Object.assign({ paciente: { id } }, n, { tipo: n.tipo || "Consulta externa" }), id),
        guardarBorradores: (x) => persistSection("consulta", x), leerBorradores: () => decryptSection("consulta", localStorage.getItem(RK("consulta")), vaultDek, vaultId, {}),
        payload: buildAtenderPayload,
        leerNota: () => { const r = readNotaInbox(); return r.ok ? r.b : null; }, notaRecibida: () => { clearNotaInbox(); renderInboxUi(); },
        importar: (h) => { if (/^#accion=/.test(h)) { accionHashPending = parseAccionHash(h); renderInboxUi(); } else if (/nota/.test(h)) openNotaImportSheet(); else openImportSheet(); },
        /* Consulta completa: después de la nota, la receta o la Historia clínica que mandó la misma especialidad */
        siguePendiente: (app, id) => {
          if (!app) return false;
          const r = readInbox();
          if (r.ok && r.b.origen.app === app && (!r.b.paciente.pacienteId || r.b.paciente.pacienteId === id)) { notaVolverCtx = { app }; setTimeout(openImportSheet, 0); return true; }
          return hcEncadenar(app, id);
        },
        receta: (dx, cie) => { $("rx-diag").value = dx || ""; $("rx-cie10").value = cie || ""; renderAll(); },
        medicamentos: (t, n) => CATALOG.filter((m) => foldGen(m.gen).indexOf(foldGen(t)) >= 0).map((m) => m.gen).filter((x, i, a) => a.indexOf(x) === i).slice(0, n),
        buscarMedicamento: (t) => { $("rx-cat-q").value = t; $("rx-cat-q").dispatchEvent(new Event("input", { bubbles: true })); },
        cie10: (dx, cod) => { cargarCie10().then(() => { window.RACIE10.attach({ diagInput: dx, codeInput: cod }); if (dx.value && document.activeElement === dx) dx.dispatchEvent(new Event("input", { bubbles: true })); }).catch(() => {}); },
        citasHoy: () => citasDelDia(stateAgenda.items, fechaLocalStr()).filter((c) => c.estado !== "cancelada"), nombreCita: (c) => nombreCita(c, statePacientes), abrirCita: openCitaAcc, abrirAgenda: openAgenda, abrirCaja: openCaja,
        hoy: () => fechaLocalStr(), sumaDias: addDaysStr, fechaCorta
      };
      if (window.RAPrincipal) { window.RAPrincipal.registro(window.location.hash); window.RAPrincipal.iniciar(prBase); }

      importHashPending = window.location.hash === "#importar";
''', 1)

# 6) Los 12 controles que faltaban con nombre para lector de pantalla (pendientes de pruebas/nombres-lector.test.cjs)
for viejo, nombre in (
    ('<input type="text" id="rx-tpl-q"', "Buscar plantilla por padecimiento, especialidad o fármaco"),
    ('<input type="text" id="rx-cat-q"', "Buscar medicamento o padecimiento en el catálogo"),
    ('<select id="rx-cat-cap"', "Capítulo del catálogo"),
    ('<input type="text" id="hist-search"', "Buscar en tus documentos por folio, paciente o diagnóstico"),
    ('<input type="text" id="est-free"', "Otro estudio"),
    ('<input type="text" id="caja-nota"', "Detalle del cobro, opcional"),
):
    d.rep(viejo, viejo + ' aria-label="%s"' % nombre, 1)
d.rep('<input type="text" maxlength="120" placeholder="Nota corta (opcional)"', '<input type="text" maxlength="120" aria-label="Nota corta de ${esc(e.nombre)}" placeholder="Nota corta (opcional)"', 1)
d.rep('<button type="button" class="btn btn-danger btn-sm js-del"><svg class="ic"><use href="#i-trash"/></svg></button>', '<button type="button" class="btn btn-danger btn-sm js-del" aria-label="Quitar ${esc(it.gen || "medicamento")}"><svg class="ic"><use href="#i-trash"/></svg></button>', 1)
d.rep('<input type="text" id="px-search" placeholder', '<input type="text" id="px-search" aria-label="Buscar paciente por nombre o apellido" placeholder', 1)
d.rep('<input type="password" id="bk-pass" placeholder', '<input type="password" id="bk-pass" aria-label="Contraseña del respaldo, de 8 caracteres o más" placeholder', 1)
d.rep('<input type="password" id="bk-pass2" placeholder', '<input type="password" id="bk-pass2" aria-label="Repite la contraseña del respaldo" placeholder', 1)
d.rep('<button type="button" class="btn btn-danger btn-sm js-px-del">', '<button type="button" class="btn btn-danger btn-sm js-px-del" aria-label="Borrar paciente">', 1)
d.rep('          get "normalizePaciente"() { return normalizePaciente; },\n', '          get "normalizePaciente"() { return normalizePaciente; },\n          get "sinCedula"() { return sinCedula; },\n          get "ALLERGY_CLASSES"() { return ALLERGY_CLASSES; },\n', 1)
d.save()

# 7) Autodiagnóstico: 8 pruebas (176–183)
s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", """        t("176. v1.68 Página principal: las 15 especialidades de «Atender» están, cada una con seis herramientas distintas", () => {
          const E = window.RAPrincipal.util.ES, ids = Object.keys(E), hoja = document.createDocumentFragment();
          return ids.slice().sort().join() === Object.keys(ATENDER_APPS).sort().join() && ids.length === 15 && ids.every((k) => /\\S Assist$/.test(E[k][1]) && E[k][2].length === 6 &&
            [0, 1].every((c) => new Set(E[k][2].map((h) => h[c])).size === 6) && E[k][2].every((h) => hoja.querySelector(h[1]) === null));
        });
        t("177. v1.68 Página principal: te saluda por tu apellido, y al volver de una app solo entra a tu nota lo que agregaste ahí", () => {
          const u = window.RAPrincipal.util;
          return u.nombreCorto("Dra. Sofía Márquez Ruiz") === "Dra. Márquez" && u.nombreCorto("Dr. Juan de la Cruz Pérez") === "Dr. de la Cruz" && u.nombreCorto("Sofía Márquez") === "Sofía" && u.nombreCorto("") === "" &&
            u.saludo(7) === "Buenos días" && u.saludo(13) === "Buenas tardes" && u.saludo(3) === "Buenas noches" &&
            u.agregado("A", "A\\nB") === "B" && u.agregado("A", "A") === "" && u.agregado("", "X") === "X" && u.agregado("A", "") === "" && u.juntar("Tos", "Dosis 5 mL") === "Tos\\nDosis 5 mL" && u.juntar("", "X") === "X";
        });
        t("178. v1.68 La app de adentro tiene al mismo paciente que la consulta: se compara por iniciales, con acentos, partículas y las dos letras de TyO", () => {
          const u = window.RAPrincipal.util.mismasIniciales;
          return u("RFL", "Rosa Ficticia Lara") && u("R.F.L.", "Rosa Ficticia Lara") && u("RF · 61a", "Rosa Ficticia Lara") && u("ÁÑ · 90k", "Ángel Ñáñez") && u("M.D.L.L.P. · Qx · Peso 74 kg", "María de la Luz Pérez") &&
            !u("MIC", "Rosa Ficticia Lara") && !u("Px", "Rosa Ficticia Lara") && !u("", "Rosa Ficticia Lara") && !u(null, "Rosa") && !u("RFL", "") && !u("RFLX", "Rosa Ficticia Lara");
        });
        t("179. v1.68 Caso de práctica: la marca vive en la ficha del paciente; su nota no pide cédula y la de un paciente real sí", () => {
          const a = normalizePaciente({ nombres: "Mateo", apellidos: "Caso", practica: true }), b = normalizePaciente({ nombres: "Eva", apellidos: "Real" });
          const falta = validateNota({ pacienteNombre: "X", subjetivo: "s", diagnostico: "d", plan: "p" }, { nombre: "Ana" });
          return a.practica === true && normalizePaciente(a).practica === true && !("practica" in b) && falta.length === 1 && /^Cédula/.test(falta[0]) && sinCedula(falta, false).length === 1 && sinCedula(falta, true).length === 0 &&
            window.RAPrincipal.util.PRACTICA.every((p) => p.practica === true && /práctica/.test(p.apellidos));
        });
        t("180. v1.68 Caso de práctica: el PDF de su nota y de su Historia clínica dice que no tiene validez clínica; el de un paciente real no", () => {
          const pdf = (practica) => {
            const px = normalizePaciente({ nombres: "Eva", apellidos: "Prueba", edad: 40, practica }), m = { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" };
            const n = buildNotaRecord({ folioNum: 9, px, medico: m, tipo: "Consulta externa", subjetivo: "s", signos: {}, diagnostico: "d", plan: "p" });
            if (px.practica) n.practica = true;
            const hc = window.RAHC.nuevo({ app: "receta", fichaId: px.id, nombre: "Eva Prueba", edad: 40, sexo: "F", folio: "HC-000067", medico: m });
            return [buildNotaPdfDoc(n, null, "marino", {}).output(), buildHcPdfDoc(hc, px, null, "marino", {}).output()].map((x) => x.includes("SIN VALIDEZ CL"));
          };
          return pdf(true).every(Boolean) && pdf(false).every((x) => !x);
        });
        await ta("181. v1.68 La consulta sin guardar queda cifrada en su propia sección y no se abre con la llave de otra cuenta", async () => {
          const llave = () => importNonExtractableDek(crypto.getRandomValues(new Uint8Array(32))), dek = await llave(), x = { px_1: { nota: "SecretoConsulta", ts: 1 } };
          const enc = await encryptSection("consulta", x, dek, "vault_C"), de = async (sec, k, v) => { try { return JSON.stringify(await decryptSection(sec, enc, k, v, {})); } catch (_) { return "no abre"; } };
          return !/SecretoConsulta/.test(enc) && (await de("consulta", dek, "vault_C")) === JSON.stringify(x) && (await de("consulta", await llave(), "vault_C")) === "no abre" && (await de("notas", dek, "vault_C")) === "no abre" &&
            vaultKeyList().includes(RK("consulta")) && !RAC.keys.isSecret(RK("consulta"));
        });
        t("182. v1.68 Página principal: el enlace de registro solo acepta los tres perfiles, los marcos son solo de este sitio y nadie más puede avisarle", () => {
          const R = window.RAPrincipal, csp = document.querySelector('meta[http-equiv="Content-Security-Policy"]').content;
          return Object.keys(R.util.ROLES).join() === "general,residente,estudiante" && R.registro("#registro=otro") === false && R.registro("#importar") === false && R.registro("") === false &&
            R.util.dondeEsta("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) Safari/604.1", 5, false) === "safari" && R.util.dondeEsta("Mozilla/5.0 (iPhone) Safari/604.1", 5, true) === "" && R.util.dondeEsta("Mozilla/5.0 (Linux; Android 15) Chrome/140 Mobile", 5, false) === "" && R.util.dondeEsta("Mozilla/5.0 (iPhone) Instagram 300.0", 5, false) === "Instagram" &&
            R.recibe("#importar-nota", window) === false && /frame-src 'self'(;|$)/.test(csp) && Object.keys(R.util.K).every((k) => R.util.K[k].indexOf("ra_v1_") === 0);
        });
        t("183. v1.68 Experiencia para usuarios nuevos: copiar código de recuperación y clave propia para cerrar la guía inicial", () => {
          const K = window.RAPrincipal.util.K;
          return !!$("btn-rec-copy") && K.guia === "ra_v1_principal_guia" && ALLERGY_CLASSES.length >= 18 && ALLERGY_CLASSES.slice(0, 4).map((a) => a[0]).join() === "betalactamico_penicilina,betalactamico_cefalosporina,sulfonamida,aine";
        });
        const passCount = res.filter((x) => x.pass).length;""", 1)
s.save()

# 8) Sin internet: los dos archivos nuevos son indispensables; los íconos de las apps, si se puede
w = Doc("apps/receta/sw.js")
w.rep("Recetario v" + VIEJA, "Recetario v" + NUEVA, 1)
w.rep('"receta-assist-v%s"' % VIEJA, '"receta-assist-v%s"' % NUEVA, 1)
w.rep('const V = "?v=%s";' % VIEJA, 'const V = "?v=%s";' % NUEVA, 1)
w.rep('  "./plantillas.js" + V,\n', '  "./plantillas.js" + V,\n  "./principal.js" + V,\n  "./principal.css" + V,\n', 1)
w.rep('const OPTIONAL_ASSETS = ["./selftest.js" + V,', """// Los íconos de las apps que se abren desde la página principal
const ICONOS = ["mg", "pedi", "gyo", "mi", "cx", "tyo", "urg", "anest", "uci", "psiq", "geri", "orl", "oftalmo", "derma", "radio", "enarm", "study", "ritmo"].map((a) => "../" + a + "/icon.svg");
const OPTIONAL_ASSETS = [...ICONOS, "./selftest.js" + V,""", 1)
w.save()


def huella(f):
    with io.open(os.path.join(ROOT, "apps/receta", f), encoding="utf-8") as a: return hashlib.sha256(a.read().encode("utf-8")).hexdigest()[:12]


w = Doc("apps/receta/sw.js")
vieja = [x for x in w.txt.split("\n") if x.startswith("// catalogo.js ")][0]
w.rep(vieja, "// " + " · ".join("%s %s" % (f, huella(f)) for f in ("catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css")), 1)
w.save()
