# -*- coding: utf-8 -*-
"""Urg Assist v1.24 · viaje redondo con el Expediente (fase C 3/3, parte 2; docs/PLAN-VIAJE-REDONDO.md). ES5.

Un solo cambio, adaptado a Urg (plantilla C), que guarda solo iniciales por paciente:
  - #atender: lee sessionStorage["ra_v1_receta_atender"] (ra-atender 1.0.0, destino "urg", 10 min, se borra al leerlo).
    El Recetario manda iniciales; si llegara un nombre, se convierte en iniciales. La ficha se busca SOLO por pacienteId.
    Si es nueva, parte de la ficha por defecto de Urg y toma edad, sexo, peso, TFG, alergias y diagnóstico del Expediente
    (sin alergias capturadas queda «Sin capturar en el Expediente», no «Negadas»). Con embarazo de trimestre desconocido
    queda en 1er trimestre y un pendiente «Confirmar trimestre de embarazo»; sin peso, un pendiente «Verificar peso». Se activa
    como al elegirla en la lista.
  - Nota y receta al Recetario llevan paciente.pacienteId (el Recetario elige al paciente completo con solo iniciales).
  - «Guardar consulta completa en Expediente» en Notas: nota y, si hay receta armada, la receta (marcada).
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba (88), tarjeta del Hub, caché urg-assist-v1.24, e2e y
CLAUDE.md.

Uso:  python herramientas/parches/patch_urg_v1.24.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/urg/index.html")
d.rep("Urg Assist v1.23", "Urg Assist v1.24", 2)
d.rep('<span class="ver-chip">Urg v1.23</span>', '<span class="ver-chip">Urg v1.24</span>', 1)
d.rep("Autodiagnóstico Clínico Determinístico (87 pruebas)", "Autodiagnóstico Clínico Determinístico (88 pruebas)", 1)

d.rep('''              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg> Enviar al Expediente (Recetario)</button>''',
      '''              <button type="button" class="btn btn-primary btn-sm" id="btn-consulta-expediente"><svg class="ic"><use href="#i-file"/></svg> Guardar consulta completa en Expediente</button>
              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg> Enviar al Expediente (Recetario)</button>''', 1)

# pacienteId en receta y nota
d.rep('''    return {
      formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', '''    var borr = {
      formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', 1)
d.rep('''      items: outItems, indicaciones: String(indic || ""),
      alertasOrigen: alerts
    };
  }''', '''      items: outItems, indicaciones: String(indic || ""),
      alertasOrigen: alerts
    };
    if (px && px.rxPacienteId) borr.paciente.pacienteId = String(px.rxPacienteId); /* v1.24: el mismo paciente del Expediente */
    return borr;
  }''', 1)
d.rep('''    return {
      formato: "ra-nota-borrador",''', '''    var nb = {
      formato: "ra-nota-borrador",''', 1)
d.rep('''        signos: raParseUrgSignos(val("note-vitals"))
      }
    };
  }''', '''        signos: raParseUrgSignos(val("note-vitals"))
      }
    };
    if (px && px.rxPacienteId) nb.paciente.pacienteId = String(px.rxPacienteId); /* v1.24: el mismo paciente del Expediente */
    return nb;
  }''', 1)

d.rep('''  function raSendNotaToExpediente() {''', '''  /* v1.24 · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md). Urg guarda solo iniciales:
     el nombre no se guarda aquí y la ficha se busca solo por pacienteId (las iniciales se repiten). */
  var RA_ATENDER_KEY = "ra_v1_receta_atender";
  var RA_ALERGIA_TXT = { betalactamico_penicilina: "Penicilinas", betalactamico_cefalosporina: "Cefalosporinas", sulfonamida: "Sulfonamidas", aine: "AINE",
    salicilato: "Salicilatos", pirazolona: "Metamizol (pirazolonas)", opioide: "Opioides", macrolido: "Macrólidos", fluoroquinolona: "Fluoroquinolonas", tetraciclina: "Tetraciclinas" };
  function raIniciales(nombre) {
    var t = String(nombre || "").trim(), junto = t.replace(/\\s+/g, "");
    if (/^([A-Za-zÁÉÍÓÚÑáéíóúñ]\\.){1,6}$/.test(junto)) return junto.toUpperCase();
    var partes = t.split(/\\s+/), out = "";
    for (var i = 0; i < partes.length && i < 5; i++) if (partes[i]) out += partes[i].charAt(0).toUpperCase() + ".";
    return out;
  }
  function raLeerAtender(raw, nowMs) {
    var now = isFinite(nowMs) ? nowMs : Date.now();
    function fail(motivo) { return { ok: false, motivo: motivo }; }
    var o = null;
    try { o = typeof raw === "string" ? (raw.length > 8192 ? null : JSON.parse(raw)) : raw; } catch (e) { o = null; }
    if (!o || typeof o !== "object" || Object.prototype.toString.call(o) === "[object Array]" || o.formato !== "ra-atender") return fail("Los datos del Expediente no se reconocen.");
    if (typeof o.version !== "string" || !/^1\\.\\d{1,3}\\.\\d{1,3}$/.test(o.version)) return fail("Versión de datos del Expediente no compatible.");
    if (o.destino !== "urg") return fail("Estos datos eran para otra especialidad.");
    var creado = Date.parse(o.creado), expira = Date.parse(o.expira);
    if (!isFinite(creado) || !isFinite(expira) || expira <= now || expira - now > RA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en Urg».");
    var P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
    function txt(s, max) { return typeof s === "string" ? s.replace(/[\\u0000-\\u001F\\u007F-\\u009F]/g, " ").replace(/^\\s+|\\s+$/g, "").slice(0, max) : ""; }
    function pos(v, max) { return typeof v === "number" && isFinite(v) && v > 0 && v <= max ? v : null; }
    var pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
    var ini = raIniciales(txt(P.nombre, 120));
    if (!pid || !ini) return fail("Faltan datos del paciente.");
    var A = P.alergias && typeof P.alergias === "object" ? P.alergias : {};
    var clases = [], lista = Object.prototype.toString.call(A.clases) === "[object Array]" ? A.clases : [];
    for (var i = 0; i < lista.length && clases.length < 12; i++) if (typeof lista[i] === "string" && /^[a-z_]{2,40}$/.test(lista[i])) clases.push(lista[i]);
    var algTxt = txt(A.texto, 300);
    if (!algTxt && clases.length) { var nom = []; for (var j = 0; j < clases.length; j++) nom.push(RA_ALERGIA_TXT[clases[j]] || clases[j]); algTxt = nom.join(", "); }
    var C = o.contexto && typeof o.contexto === "object" ? o.contexto : {};
    var dx = Object.prototype.toString.call(C.diagnosticos) === "[object Array]" && C.diagnosticos.length ? txt(C.diagnosticos[0], 120) : "";
    return { ok: true, p: { pacienteId: pid, ini: ini, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "", pesoKg: pos(P.pesoKg, 250), tfg: pos(P.tfg, 160),
      alergias: algTxt, embarazo: P.embarazo === true, lactancia: P.lactancia === true, dx: dx } };
  }
  /* Pura: la ficha que se usará (la misma solo si coincide el pacienteId; si no, una nueva con los datos del Expediente). */
  function raFichaDesdeAtender(p, lista, ahoraMs) {
    var now = isFinite(ahoraMs) ? ahoraMs : Date.now();
    var L = Object.prototype.toString.call(lista) === "[object Array]" ? lista : [], prev = null, f = {}, k;
    for (var i = 0; i < L.length; i++) if (L[i] && L[i].rxPacienteId === p.pacienteId) { prev = L[i]; break; }
    if (prev) {
      for (k in prev) if (Object.prototype.hasOwnProperty.call(prev, k)) f[k] = prev[k];
    } else {
      f = defaultPatient();
      f.id = "px_" + now; f.initials = p.ini; f.bed = ""; f.dx = p.dx || "";
      f.allergies = p.alergias || "Sin capturar en el Expediente";
      if (p.edad) f.age = p.edad;
      if (p.sexo) f.sex = p.sexo;
      if (p.pesoKg) f.weight = p.pesoKg;
      if (p.tfg) f.egfr = p.tfg;
      if (p.embarazo) { f.preg = "t1"; f.pending = "Confirmar trimestre de embarazo (llegó del Expediente sin trimestre)."; }
      else if (p.lactancia) f.preg = "lact";
      if (!p.pesoKg) f.pending = (f.pending ? f.pending + " " : "") + "Verificar peso: no venía del Expediente (quedó el de la ficha por defecto).";
    }
    f.rxPacienteId = p.pacienteId;
    f.updatedAt = new Date(now).toISOString();
    return { ficha: f, nueva: !prev };
  }
  function raAtenderDesdeExpediente() {
    var raw = null;
    try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (e) {}
    if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en Urg»."); return false; }
    var v = raLeerAtender(raw, Date.now());
    if (!v.ok) { showToast(v.motivo); return false; }
    var r = raFichaDesdeAtender(v.p, state.patients, Date.now());
    raScribePurge();
    var idx = -1;
    for (var i = 0; i < state.patients.length; i++) if (state.patients[i].id === r.ficha.id) idx = i;
    if (idx >= 0) state.patients[idx] = r.ficha; else state.patients.push(r.ficha);
    state.activePxId = r.ficha.id;
    lsSet(KEYS.patients, state.patients);
    localStorage.setItem(KEYS.activePx, state.activePxId);
    populateFichaModal();
    syncPatientToUI();
    showToast((r.nueva ? "Ficha creada desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.ficha.initials + (r.nueva && (v.p.embarazo || !v.p.pesoKg) ? ". Revisa sus pendientes en la ficha." : "."));
    return true;
  }
  function raAtenderHash() {
    if (window.location.hash !== "#atender") return;
    try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (e) {}
    raAtenderDesdeExpediente();
  }
  /* v1.24 · Consulta completa: nota y, si hay receta armada, receta (marcada; se puede desmarcar) en un solo viaje. */
  function raGuardarConsultaCompleta() {
    var nota = raBuildNotaInboxPayload();
    if (!nota) { showToast("Escribe la nota (evolución, diagnóstico o plan) antes de guardar la consulta."); return; }
    var receta = raBuildBorrador();
    var P = nota.paciente;
    function li(k, w) { return "<li><strong>" + esc(k) + ":</strong> " + esc(w) + "</li>"; }
    var h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';
    h += '<ul class="ai-prev-list">' + li("Paciente (iniciales)", P.nombre || "(lo eliges en el Recetario)") + (P.pacienteId ? li("Expediente", "el mismo paciente que abriste desde el Recetario") : "") +
      li("Nota", nota.nota.tipo + " · " + (nota.nota.diagnostico || "sin diagnóstico")) + (receta ? "" : li("Receta", "sin receta")) + "</ul>";
    if (receta) {
      var gens = [];
      for (var i = 0; i < receta.items.length; i++) gens.push(receta.items[i].gen);
      h += '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-rx" checked /> <span>Incluir la receta: ' + esc(gens.join(", ")) + "</span></label>";
    }
    $("receta-envio-body").innerHTML = h;
    var m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
    var prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
    if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Guardar consulta en el Expediente';
    if (send) send.textContent = "Enviar al Expediente";
    function done() {
      m.classList.remove("open");
      if (ttl && prevTtl) ttl.innerHTML = prevTtl;
      if (send && prevSend) send.textContent = prevSend;
      send.onclick = null; cancel.onclick = null; x.onclick = null;
    }
    send.onclick = function () {
      try {
        sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(nota));
        if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));
      } catch (e) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
      done();
      location.href = "../receta/#importar-nota";
    };
    cancel.onclick = done; x.onclick = done;
    m.classList.add("open");
  }
  function raSendNotaToExpediente() {''', 1)

d.rep('''    /* Respetar hash de shortcuts PWA (#tab-motor, #tab-choque, #tab-notas) */
    if (window.location.hash) {''', '''    if ($("btn-consulta-expediente")) $("btn-consulta-expediente").addEventListener("click", raGuardarConsultaCompleta); /* v1.24 */
    raAtenderHash(); /* v1.24 · «Atender en Urg» desde el Expediente del Recetario */
    window.addEventListener("hashchange", raAtenderHash);

    /* Respetar hash de shortcuts PWA (#tab-motor, #tab-choque, #tab-notas) */
    if (window.location.hash) {''', 1)

d.rep('          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },', '''          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },
          get "raLeerAtender"() { return raLeerAtender; },
          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },
          get "raIniciales"() { return raIniciales; },''', 1)
d.save()

s = Doc("apps/urg/selftest.js")
s.rep("    var passed = results.filter(", '''    check("88. v1.24 Viaje redondo: «Atender en Urg» crea la ficha solo con iniciales, la busca por pacienteId y la nota regresa con él", (function () {
      var now = Date.now();
      function payload(cambios) {
        var b = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "urg",
          paciente: { pacienteId: "px_vr6", nombre: "A.R.P.", edad: 40, sexo: "F", pesoKg: 62, tfg: 85, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: true },
          contexto: { diagnosticos: ["Dolor abdominal agudo"] } };
        for (var k in cambios) b[k] = cambios[k];
        return JSON.stringify(b);
      }
      var ok = raLeerAtender(payload({}), now), otra = raLeerAtender(payload({ destino: "mg" }), now);
      var conNombre = raLeerAtender(payload({ paciente: { pacienteId: "px_vr6", nombre: "Ana Ruiz Prueba" } }), now);
      if (!ok.ok || otra.ok || !conNombre.ok) return false;
      var nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
      var mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", initials: "A.R.P.", age: 70 }], now);
      var misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", initials: "A.R.P.", age: 41, rxPacienteId: "px_vr6" }], now);
      var sinAlg = raFichaDesdeAtender(raLeerAtender(payload({ paciente: { pacienteId: "px_vr8", nombre: "B.C.", edad: 30 } }), now).p, [], now).ficha;
      return nueva.initials === "A.R.P." && nueva.age === 40 && nueva.sex === "F" && nueva.weight === 62 && nueva.egfr === 85 && nueva.allergies === "Penicilinas" &&
        nueva.preg === "t1" && /trimestre/.test(nueva.pending) && nueva.dx === "Dolor abdominal agudo" && nueva.rxPacienteId === "px_vr6" &&
        conNombre.p.ini === "A.R.P." && JSON.stringify(nueva).indexOf("Ruiz") < 0 && mismasIni.nueva === true && misma.nueva === false && misma.ficha.age === 41 &&
        sinAlg.allergies === "Sin capturar en el Expediente" && /Verificar peso/.test(sinAlg.pending) && !/Verificar peso/.test(nueva.pending) && raIniciales("Ana Ruiz Prueba") === "A.R.P." && !!document.getElementById("btn-consulta-expediente");
    })(), "");

    var passed = results.filter(''', 1)
s.save()

w = Doc("apps/urg/sw.js")
w.rep("Urg Assist v1.23", "Urg Assist v1.24", 1)
w.rep('const CACHE_NAME = "urg-assist-v1.23";', 'const CACHE_NAME = "urg-assist-v1.24";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "urg",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.23"', 'version: "v1.24"', 1).replace('"87 pruebas"', '"88 pruebas"', 1)
assert nb != blk and 'v1.24' in nb and '88 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'urg-assist-v1.23'") >= 1
e.txt = e.txt.replace("'urg-assist-v1.23'", "'urg-assist-v1.24'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| urg | Urg Assist | v1.23 | 87 |", "| urg | Urg Assist | v1.24 | 88 |", 1)
c.rep("SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |\n| geri |",
      "SW drain + nota a Expediente + viaje redondo con el Recetario [`#atender` solo con iniciales, busca por `pacienteId`; consulta completa] + «Estudiar este tema» `RAStudyLink 1.0`) |\n| geri |", 1)
c.save()
