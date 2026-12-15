# -*- coding: utf-8 -*-
"""Escriba 1.2 · Bloque 3 (fila 124): un solo micrófono en Notas con dos modos.

Genera core/ra-scribe-1.2.js y core/ra-scribe-1.2.css a partir de 1.1 (que queda intacto, igual que 1.0).
Cambios:
  1. «Dictado del médico» (rápido): graba solo la voz del médico, sin pantalla de consentimiento del paciente.
     Whisper -> limpieza local; si no se ocultó ni se avisó ningún dato personal, pasa directo a redactar
     (sin pantalla intermedia). Si la limpieza ocultó o avisó algo, se detiene en «Revisar» como antes.
  2. «Escucha de consulta»: igual que 1.1 (consentimiento verbal obligatorio con sello de hora; madre, padre o
     tutor en Pediatría). En Psiquiatría solo se habilita con audio.allowPsiq === true.
  3. Resultado: botón «Insertar nota completa» (agrega al final, nunca reemplaza) y los campos sin dato se
     resumen en una línea en vez de una tarjeta «[No referido — verificar]» por campo.
  4. Redacción: la instrucción pide estilo de nota clínica mexicana, natural y concisa.
  5. opts.dictadoListo (opcional): si devuelve true, el Escriba pone la clase `ras-un-mic` en <html> y las apps
     pueden ocultar su micrófono viejo (#rec-card) con core/ra-scribe-1.2.css.
La API de mount() es compatible con 1.1: cada app solo cambia el archivo que carga.

Uso:  python herramientas/parches/patch_scribe_1.2.py
"""
import io
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def leer(rel):
    with io.open(os.path.join(ROOT, rel), "r", encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def escribir(rel, txt):
    with io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="") as f:
        f.write(txt)
    print("ok", rel)


t = leer("core/ra-scribe-1.1.js")


def rep(old, new, veces=1):
    global t
    n = t.count(old)
    if n != veces:
        sys.exit("se esperaban %d coincidencias y hay %d:\n%s" % (veces, n, old[:200]))
    t = t.replace(old, new)


# ---------------------------------------------------------------- cabecera y versión
rep("/* ra-scribe-1.1.js — Escriba clínico con audio (núcleo compartido · offline · ES5 puro)",
    "/* ra-scribe-1.2.js — Escriba clínico único para Notas: «Dictado del médico» y «Escucha de consulta» (núcleo compartido · offline · ES5 puro)\n"
    "   1.2 (fila 124, Bloque 3): Dictado del médico sin consentimiento del paciente y con paso directo a redactar si la limpieza local no\n"
    "   encontró datos personales; Escucha de consulta conserva el consentimiento verbal con sello de hora; botón «Insertar nota completa».", 1)
rep('var VERSION = "1.1.0";', 'var VERSION = "1.2.0";', 1)

# ---------------------------------------------------------------- permisos de audio por modo
rep('''  function pickAudioMime(MR) {''', '''  /* 1.2: «Dictado del médico» (solo la voz del médico, sin paciente hablando). Se habilita con audio activo, también en Psiq. */
  function dictadoAllowedFor(appId, opts) {
    var a = opts && opts.audio;
    if (!a) return false;
    if (a === true) return true;
    return a.enabled === true && a.dictado !== false;
  }
  /* 1.2: «Escucha de consulta» (graba al paciente: pide consentimiento verbal). Psiq solo con allowPsiq explícito. */
  function escuchaAllowedFor(appId, opts) {
    var a = opts && opts.audio;
    if (!a) return false;
    if (str(appId) === "psiq") return a === true || Boolean(a.enabled === true && a.allowPsiq === true);
    if (a === true) return true;
    return a.enabled === true && a.escucha !== false;
  }
  /* 1.2: el dictado del médico pasa directo a redactar solo si la limpieza no ocultó ni avisó ningún dato personal. */
  function needsReview(r) {
    if (!r || r.ok !== true) return true;
    return Boolean((r.redactions && r.redactions.length) || (r.warnings && r.warnings.length));
  }
  function pickAudioMime(MR) {''', 1)

# ---------------------------------------------------------------- redacción natural
rep('''      "6. Responde SOLO con un objeto JSON válido, sin texto antes ni después, con esta forma:",''',
    '''      "6. Redacta en español médico de México, natural y conciso, como lo escribiría el médico en su nota (frases cortas, sin muletillas ni relleno). Si un dato no se dictó, no lo rellenes con frases genéricas.",
      "7. Responde SOLO con un objeto JSON válido, sin texto antes ni después, con esta forma:",''', 1)

# ---------------------------------------------------------------- mount: modos y estado
rep("    var allowAudio = audioAllowedFor(opts.appId, opts);\n",
    "    var allowDictado = dictadoAllowedFor(opts.appId, opts);\n"
    "    var allowEscucha = escuchaAllowedFor(opts.appId, opts);\n"
    "    var allowAudio = allowDictado || allowEscucha;\n", 1)
rep("consentTs: 0 }", "consentTs: 0, dictado: false }", 3)

# marcar <html> cuando el Escriba ya cubre el dictado (las apps ocultan su micrófono viejo)
rep("    function close() { dropConf(); releaseAudioHw(); bg.classList.remove(\"open\"); }\n",
    "    function refreshMic() {\n"
    "      var listo = false;\n"
    "      try { listo = allowDictado && typeof opts.transcribe === \"function\" && (typeof opts.dictadoListo !== \"function\" || opts.dictadoListo() === true); } catch (_) { listo = false; }\n"
    "      if (doc.documentElement && doc.documentElement.classList) doc.documentElement.classList[listo ? \"add\" : \"remove\"](\"ras-un-mic\");\n"
    "      return listo;\n"
    "    }\n"
    "    function close() { dropConf(); releaseAudioHw(); bg.classList.remove(\"open\"); }\n", 1)
rep("    function open() {\n      audioStore.purgeExpired(Date.now(), audioOpt).catch(function () {});\n      bg.classList.add(\"open\");",
    "    function open() {\n      audioStore.purgeExpired(Date.now(), audioOpt).catch(function () {});\n      refreshMic();\n      bg.classList.add(\"open\");", 1)

# audio temporal pendiente: respeta quién dictó (sin sello falso de consentimiento)
rep("tNow.onclick = function () { state.consentTs = chunks[0].consentTs || Date.now(); transcribeStoredChunks(chunks); };",
    "tNow.onclick = function () { state.consentTs = chunks[0].consentTs || 0; state.dictado = !chunks[0].consentTs; transcribeStoredChunks(chunks); };", 1)

# ---------------------------------------------------------------- pantalla inicial: dos botones
rep('''      if (allowAudio) {
        var ar = el(doc, "div", "ras-row");
        var abtn = btn(doc, "🎙️ Escuchar consulta / pase", "ras-audio-btn");
        abtn.onclick = function () { state.modo = sel.value; state.step = "consentimiento"; render(); };
        ar.appendChild(abtn);
        body.appendChild(ar);
      }''', '''      if (allowAudio) {
        var ar = el(doc, "div", "ras-row ras-mic-row");
        if (allowDictado) {
          var dbtn = btn(doc, "🎙️ Dictado del médico", "ras-audio-btn primary");
          dbtn.setAttribute("aria-label", "Dictado del médico: grabar solo tu voz");
          dbtn.onclick = function () { state.modo = sel.value; state.dictado = true; state.consentTs = 0; startRecording(); };
          ar.appendChild(dbtn);
        }
        if (allowEscucha) {
          var abtn = btn(doc, "🎙️ Escuchar consulta", "ras-audio-btn");
          abtn.setAttribute("aria-label", "Escucha de consulta: graba al paciente con su consentimiento");
          abtn.onclick = function () { state.modo = sel.value; state.dictado = false; state.step = "consentimiento"; render(); };
          ar.appendChild(abtn);
        }
        body.appendChild(ar);
        body.appendChild(el(doc, "p", "ras-note", allowEscucha
          ? "Dictado del médico: dictas tú solo, sin paciente hablando. Escucha de consulta: graba la consulta y pide consentimiento verbal."
          : "Dictado del médico: dictas tú solo, sin paciente hablando. En esta especialidad la escucha de consulta está apagada."));
      }''', 1)

# ---------------------------------------------------------------- grabación
rep('var lbl = el(doc, "span", "ras-lbl", rec.paused ? "Pausado" : "Escuchando encuentro…");',
    'var lbl = el(doc, "span", "ras-lbl", rec.paused ? "Pausado" : (state.dictado ? "Dictando…" : "Escuchando encuentro…"));', 1)
rep('card.appendChild(el(doc, "p", "ras-note", "Consentimiento registrado. Mantén la pantalla encendida durante la grabación."));',
    'card.appendChild(el(doc, "p", "ras-note", state.dictado ? "Dicta con voz clara, sin nombres del paciente. Mantén la pantalla encendida." : "Consentimiento registrado. Mantén la pantalla encendida durante la grabación."));', 1)
rep('var stopBtn = btn(doc, "Detener y transcribir", "primary");',
    'var stopBtn = btn(doc, state.dictado ? "Detener y redactar" : "Detener y transcribir", "primary");', 1)

# ---------------------------------------------------------------- tras Whisper
rep('''          var line = consentStamp(state.consentTs);
          var bodyTxt = parts.join("\\n").trim();
          var combined = (line + "\\n" + (state.texto ? state.texto.trim() + "\\n" : "") + bodyTxt).trim();''',
    '''          var line = state.dictado ? "" : consentStamp(state.consentTs);
          var bodyTxt = parts.join("\\n").trim();
          var combined = ((line ? line + "\\n" : "") + (state.texto ? state.texto.trim() + "\\n" : "") + bodyTxt).trim();''', 1)
rep('''          state.clean = r; state.step = "revisar"; render();
        });
      }, function (err) {''', '''          state.clean = r;
          if (state.dictado && !needsReview(r)) { toast("Dictado limpio: redactando la nota…"); enviar(); return; }
          state.step = "revisar"; render();
        });
      }, function (err) {''', 1)

# ---------------------------------------------------------------- resultado: «Insertar nota completa» y faltantes en una línea
rep('''      plan(d, opts.fieldMap, cur).forEach(function (p) {
        var card = el(doc, "div", "ras-field");''', '''      var items = plan(d, opts.fieldMap, cur), insertBtns = [], sinDato = [];
      if (typeof opts.writeField === "function" && items.some(function (q) { return q.accion !== "sin_dato"; })) {
        var all = btn(doc, "✅ Insertar nota completa", "primary ras-all");
        all.onclick = function () {
          var n = 0;
          insertBtns.forEach(function (ib) {
            if (ib.btn.disabled) return;
            var wrote = opts.writeField(ib.p.destino, ib.p.valor, "insertar");
            if (wrote !== false) { ib.btn.disabled = true; ib.btn.textContent = "✓ Insertado"; n++; }
          });
          all.disabled = true; all.textContent = "✓ Nota insertada (" + n + " campo" + (n === 1 ? "" : "s") + ")";
          toast("Nota insertada en " + n + " campo(s). Revísala y fírmala.");
        };
        body.appendChild(all);
      }
      items.forEach(function (p) {
        if (p.accion === "sin_dato") { sinDato.push(p.etiqueta); return; }
        var card = el(doc, "div", "ras-field");''', 1)
rep('''            if (wrote !== false) { ins.disabled = true; ins.textContent = "✓ Insertado"; }
          };
          r.appendChild(ins);''', '''            if (wrote !== false) { ins.disabled = true; ins.textContent = "✓ Insertado"; }
          };
          insertBtns.push({ p: p, btn: ins });
          r.appendChild(ins);''', 1)
rep('''        body.appendChild(card);
      });
      var lines = handoffLines(d);''', '''        body.appendChild(card);
      });
      if (sinDato.length) body.appendChild(el(doc, "p", "ras-note", "Sin dato en el dictado: " + sinDato.join(", ") + "."));
      var lines = handoffLines(d);''', 1)

# ---------------------------------------------------------------- botón de lanzamiento y controlador
rep('''    var b = btn(doc, "✍️ Escriba", "ras-launch");
    b.setAttribute("aria-label", "Abrir el Escriba clínico");''', '''    var b = btn(doc, allowDictado ? "🎙️ Dictar nota" : "✍️ Escriba", "ras-launch");
    b.setAttribute("aria-label", allowDictado ? "Dictar la nota con el Escriba clínico" : "Abrir el Escriba clínico");
    refreshMic();''', 1)
rep("      open: open, close: close, button: b, element: bg,\n", "      open: open, close: close, button: b, element: bg, refreshMic: refreshMic,\n", 1)

# Plan Consultorio (paso 2, 14 dic 2026): «Grabar consulta» del Hub abre la app con #dictar. El hash no lleva datos:
# se borra de la barra, se muestra la pestaña donde vive el botón del Escriba y se abre el Escriba.
rep("""    var host = opts.button || opts.container;
    if (host) host.appendChild(b);
""", """    var host = opts.button || opts.container;
    if (host) host.appendChild(b);
    if (allowAudio && root.location && str(root.location.hash) === "#dictar") {
      try { if (root.history && typeof root.history.replaceState === "function") root.history.replaceState(null, "", str(root.location.pathname) + str(root.location.search)); } catch (_) {}
      setTimeout(function () {
        try {
          var panel = host && typeof host.closest === "function" ? host.closest(".tab-panel") : null;
          var nb = panel && panel.id && typeof doc.querySelector === "function" ? doc.querySelector('.nav-btn[data-tab="' + panel.id + '"]') : null;
          if (nb && typeof nb.click === "function") nb.click();
        } catch (_) {}
        open();
      }, 300);
    }
""", 1)

# ---------------------------------------------------------------- autodiagnóstico del núcleo
rep('["S1. versión 1.1.0 y marca de no referido", function () { return VERSION === "1.1.0" && NO_REF === "[No referido — verificar]"; }],',
    '["S1. versión 1.2.0 y marca de no referido", function () { return VERSION === "1.2.0" && NO_REF === "[No referido — verificar]"; }],', 1)
rep('''      ["S18. almacen temporal en memoria''', '''      ["S19. Dictado del médico y Escucha de consulta: permisos por especialidad (Psiq solo dicta; Escucha apagada salvo allowPsiq)", function () { var o = { audio: { enabled: true } }; return dictadoAllowedFor("mg", o) && escuchaAllowedFor("mg", o) && dictadoAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }) && !escuchaAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }) && escuchaAllowedFor("psiq", { audio: { enabled: true, allowPsiq: true } }) && !dictadoAllowedFor("mg", { audio: false }) && !escuchaAllowedFor("mg", { audio: { enabled: true, escucha: false } }); }],
      ["S20. paso directo solo si la limpieza no ocultó ni avisó nada", function () { return needsReview({ ok: true, redactions: [], warnings: [] }) === false && needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && needsReview({ ok: true, redactions: [], warnings: [{ tipo: "nombre" }] }) === true && needsReview({ ok: false }) === true && needsReview(null) === true; }],
      ["S18. almacen temporal en memoria''', 1)
rep("    audioAllowedFor: audioAllowedFor, pickAudioMime: pickAudioMime,",
    "    audioAllowedFor: audioAllowedFor, dictadoAllowedFor: dictadoAllowedFor, escuchaAllowedFor: escuchaAllowedFor, needsReview: needsReview, pickAudioMime: pickAudioMime,", 1)

escribir("core/ra-scribe-1.2.js", t)

# ---------------------------------------------------------------- CSS
c = leer("core/ra-scribe-1.1.css")
if c.count("/* ra-scribe-1.1.css") != 1:
    sys.exit("encabezado del CSS 1.1 no coincide")
c = c.replace("/* ra-scribe-1.1.css — Escriba clínico con audio", "/* ra-scribe-1.2.css — Escriba clínico único (Dictado del médico y Escucha de consulta)", 1)
c += '''
/* 1.2: dos botones de micrófono en la pantalla inicial y botón de inserción completa */
.ras-mic-row .ras-audio-btn { flex: 1 1 150px; }
.ras-audio-btn.primary { background: var(--gold, #d6a540); border-color: var(--gold, #d6a540); color: var(--gold-ink, #0b0b0c); }
.ras-all { width: 100%; }
/* 1.2: con el Escriba listo para dictar, el micrófono viejo de Notas se oculta (un solo micrófono) */
html.ras-un-mic #rec-card { display: none; }
'''
escribir("core/ra-scribe-1.2.css", c)
