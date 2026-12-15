# -*- coding: utf-8 -*-
"""Psiq Assist v1.25 · viaje redondo con el Expediente (fase C 3/3, parte 2; docs/PLAN-VIAJE-REDONDO.md).

Un solo cambio, adaptado a Psiq (plantilla B), que por diseño guarda solo iniciales, nunca el nombre:
  - #atender: lee sessionStorage["ra_v1_receta_atender"] (ra-atender 1.0.0, destino "psiq", 10 min, se borra al leerlo).
    El Recetario manda solo iniciales para Psiq; si llegara un nombre, aquí se convierte en iniciales y se descarta.
    La ficha se busca SOLO por pacienteId (las iniciales se repiten entre pacientes); si no existe, se crea con iniciales,
    edad, sexo, alergias y último diagnóstico. Se activa como en la lista de fichas (la nota segura limpia la del paciente
    anterior) y guarda rxPacienteId; editarla lo conserva.
  - La nota y la receta al Recetario llevan paciente.pacienteId: el Recetario elige al paciente aunque Psiq solo mande
    iniciales.
  - «Guardar consulta completa en Expediente» en Notas: la nota y, si hay receta armada, la receta (marcada; el médico la
    puede desmarcar). El Recetario abre la receta en cuanto guarda la nota.
Sin claves nuevas en localStorage; sin cambios clínicos ni del candado suicida. +1 prueba (81), tarjeta del Hub, caché
psiq-assist-v1.25, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_psiq_v1.25.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/psiq/index.html")
d.rep("Psiq Assist v1.24", "Psiq Assist v1.25", 2)
d.rep('<span class="pill-pre">PSIQ · </span>v1.24</span>', '<span class="pill-pre">PSIQ · </span>v1.25</span>', 1)
d.rep("Ejecutar 80 pruebas determinísticas", "Ejecutar 81 pruebas determinísticas", 1)

d.rep('''            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>''',
      '''            <button type="button" class="btn btn-primary btn-sm" id="btn-consulta-expediente"><svg class="ic"><use href="#i-shield"/></svg>Guardar consulta completa en Expediente</button>
            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>''', 1)

# La ficha editada conserva rxPacienteId
d.rep('''          pend: $("ficha-pend").value.trim()
        };
        const idx = fichas.findIndex((x) => x.id === item.id);''', '''          pend: $("ficha-pend").value.trim()
        };
        if (active && active.id === item.id && active.rxPacienteId) item.rxPacienteId = active.rxPacienteId; /* v1.25: viaje redondo */
        const idx = fichas.findIndex((x) => x.id === item.id);''', 1)

# pacienteId en receta y nota
d.rep('''      const now = Date.now();
      return {
        formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', '''      const now = Date.now();
      const borr = {
        formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', 1)
d.rep('''        alertasOrigen: lockRes.alerts.map((a) => (a.level === "danger" ? "⛔ " : "") + a.text)
      };
    }''', '''        alertasOrigen: lockRes.alerts.map((a) => (a.level === "danger" ? "⛔ " : "") + a.text)
      };
      if (fi && fi.rxPacienteId) borr.paciente.pacienteId = String(fi.rxPacienteId); /* v1.25: el mismo paciente del Expediente */
      return borr;
    }''', 1)
d.rep('''      const now = Date.now();
      return {
        formato: "ra-nota-borrador",''', '''      const now = Date.now();
      const nb = {
        formato: "ra-nota-borrador",''', 1)
d.rep('''          signos: raParsePsiqSignos(v("n04-sv"))
        }
      };
    }''', '''          signos: raParsePsiqSignos(v("n04-sv"))
        }
      };
      if (fi && fi.rxPacienteId) nb.paciente.pacienteId = String(fi.rxPacienteId); /* v1.25: el mismo paciente del Expediente */
      return nb;
    }''', 1)

d.rep('''    function renderRx() {
      const flags = getRxFlags();''', '''    /* v1.25 · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md). Psiq guarda solo
       iniciales: el nombre nunca se guarda aquí y la ficha se busca solo por pacienteId (las iniciales se repiten). */
    const RA_ATENDER_KEY = "ra_v1_receta_atender";
    const RA_ALERGIA_TXT = { betalactamico_penicilina: "Penicilinas", betalactamico_cefalosporina: "Cefalosporinas", sulfonamida: "Sulfonamidas", aine: "AINE",
      salicilato: "Salicilatos", pirazolona: "Metamizol (pirazolonas)", opioide: "Opioides", macrolido: "Macrólidos", fluoroquinolona: "Fluoroquinolonas", tetraciclina: "Tetraciclinas" };
    function raIniciales(nombre) {
      const t = String(nombre || "").trim(), junto = t.replace(/\\s+/g, "");
      if (/^([A-Za-zÁÉÍÓÚÑáéíóúñ]\\.){1,6}$/.test(junto)) return junto.toUpperCase();
      return t.split(/\\s+/).filter(Boolean).slice(0, 5).map((w) => w.charAt(0).toUpperCase() + ".").join("");
    }
    function raLeerAtender(raw, nowMs) {
      const now = Number.isFinite(nowMs) ? nowMs : Date.now();
      const fail = (motivo) => ({ ok: false, motivo });
      let o = null;
      try { o = typeof raw === "string" ? (raw.length > 8192 ? null : JSON.parse(raw)) : raw; } catch (_) { o = null; }
      if (!o || typeof o !== "object" || Array.isArray(o) || o.formato !== "ra-atender") return fail("Los datos del Expediente no se reconocen.");
      if (typeof o.version !== "string" || !/^1\\.\\d{1,3}\\.\\d{1,3}$/.test(o.version)) return fail("Versión de datos del Expediente no compatible.");
      if (o.destino !== "psiq") return fail("Estos datos eran para otra especialidad.");
      const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
      if (!Number.isFinite(creado) || !Number.isFinite(expira) || expira <= now || expira - now > RA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en Psiq».");
      const P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
      const txt = (s, max) => (typeof s === "string" ? s.replace(/[\\u0000-\\u001F\\u007F-\\u009F]/g, " ").trim().slice(0, max) : "");
      const pos = (v, max) => (typeof v === "number" && Number.isFinite(v) && v > 0 && v <= max ? v : null);
      const pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
      const ini = raIniciales(txt(P.nombre, 120));
      if (!pid || !ini) return fail("Faltan datos del paciente.");
      const A = P.alergias && typeof P.alergias === "object" ? P.alergias : {};
      const clases = Array.isArray(A.clases) ? A.clases.filter((c) => typeof c === "string" && /^[a-z_]{2,40}$/.test(c)).slice(0, 12) : [];
      const C = o.contexto && typeof o.contexto === "object" ? o.contexto : {};
      const dx = Array.isArray(C.diagnosticos) ? C.diagnosticos.map((x) => txt(x, 120)).filter(Boolean) : [];
      return { ok: true, p: { pacienteId: pid, ini, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "",
        alergias: txt(A.texto, 300) || clases.map((c) => RA_ALERGIA_TXT[c] || c).join(", "), dx: dx[0] || "" } };
    }
    /* Pura: la ficha que se usará (la misma solo si coincide el pacienteId; si no, una nueva). Completa lo que falte sin borrar. */
    function raFichaDesdeAtender(p, lista, ahoraMs) {
      const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
      const L = Array.isArray(lista) ? lista : [];
      const prev = L.find((f) => f && f.rxPacienteId === p.pacienteId) || null;
      const f = prev ? Object.assign({}, prev) : { id: "px_" + now, ts: now, ini: p.ini, edad: "", sexo: "", cama: "", alergias: "", dx: "", pend: "" };
      if (!f.edad && p.edad) f.edad = String(p.edad);
      if (!f.sexo && p.sexo) f.sexo = p.sexo;
      if (!f.alergias && p.alergias) f.alergias = p.alergias;
      if (!f.dx && p.dx) f.dx = p.dx;
      f.rxPacienteId = p.pacienteId;
      f.ts = now;
      return { ficha: f, nueva: !prev };
    }
    function raAtenderDesdeExpediente() {
      let raw = null;
      try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (_) {}
      if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en Psiq»."); return false; }
      const v = raLeerAtender(raw, Date.now());
      if (!v.ok) { showToast(v.motivo); return false; }
      const fichas = getFichas();
      const r = raFichaDesdeAtender(v.p, fichas, Date.now());
      raScribePurge();
      const idx = fichas.findIndex((x) => x.id === r.ficha.id);
      if (idx >= 0) fichas[idx] = r.ficha; else fichas.unshift(r.ficha);
      LS.set(STORAGE_KEYS.fichas, fichas);
      LS.setRaw(STORAGE_KEYS.activeFicha, r.ficha.id);
      populateFichaForm();
      renderFichasUI();
      showToast((r.nueva ? "Ficha creada desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.ficha.ini + ".");
      return true;
    }
    function raAtenderHash() {
      if (location.hash !== "#atender") return;
      try { history.replaceState(null, "", location.pathname + location.search); } catch (_) {}
      raAtenderDesdeExpediente();
    }
    /* v1.25 · Consulta completa: nota y, si hay receta armada, receta (marcada; se puede desmarcar) en un solo viaje. */
    function raGuardarConsultaCompleta() {
      const nota = raBuildNotaInboxPayload();
      if (!nota) { showToast("Escribe la nota (evolución, diagnóstico o plan) antes de guardar la consulta."); return; }
      const receta = raBuildBorrador();
      const P = nota.paciente, li = (k, w) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(w) + "</li>";
      let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';
      h += '<ul class="ai-prev-list">' + li("Paciente (iniciales)", P.nombre || "(lo eliges en el Recetario)") + (P.pacienteId ? li("Expediente", "el mismo paciente que abriste desde el Recetario") : "") +
        li("Nota", nota.nota.tipo + " · " + (nota.nota.diagnostico || "sin diagnóstico")) + (receta ? "" : li("Receta", "sin receta")) + "</ul>";
      if (receta) h += '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-rx" checked /> <span>Incluir la receta: ' +
        escapeHtml(receta.items.map((i) => i.gen).join(", ")) + "</span></label>";
      $("receta-envio-body").innerHTML = h;
      const send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
      const prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
      if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Guardar consulta en el Expediente';
      if (send) send.textContent = "Enviar al Expediente";
      const done = () => {
        closeModal("modal-receta-envio");
        if (ttl && prevTtl) ttl.innerHTML = prevTtl;
        if (send && prevSend) send.textContent = prevSend;
        send.onclick = null; cancel.onclick = null; x.onclick = null;
      };
      send.onclick = () => {
        try {
          sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(nota));
          if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));
        } catch (_) { done(); showToast("Este navegador no permite preparar el envío al Recetario."); return; }
        done();
        location.href = "../receta/#importar-nota";
      };
      cancel.onclick = done; x.onclick = done;
      openModal("modal-receta-envio");
    }

    function renderRx() {
      const flags = getRxFlags();''', 1)

d.rep('''      renderRolCalendar();

      if ("serviceWorker" in navigator) {''', '''      renderRolCalendar();
      if ($("btn-consulta-expediente")) $("btn-consulta-expediente").addEventListener("click", raGuardarConsultaCompleta); /* v1.25 */
      raAtenderHash(); /* v1.25 · «Atender en Psiq» desde el Expediente del Recetario */
      window.addEventListener("hashchange", raAtenderHash);

      if ("serviceWorker" in navigator) {''', 1)

d.rep('          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },', '''          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },
          get "raLeerAtender"() { return raLeerAtender; },
          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },
          get "raIniciales"() { return raIniciales; },''', 1)
d.save()

s = Doc("apps/psiq/selftest.js")
m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
assert m, "psiq: no encontré el final del arreglo de pruebas"
s.txt = s.txt[:m.start()] + '''}],
          ["v1.25 Viaje redondo: «Atender en Psiq» crea la ficha solo con iniciales y la busca por pacienteId; la nota regresa con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "psiq",
              paciente: { pacienteId: "px_vr7", nombre: "A.R.P.", edad: 40, sexo: "F", alergias: { clases: ["betalactamico_penicilina"], texto: "" } }, contexto: { diagnosticos: ["Trastorno depresivo mayor"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const conNombre = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { nombre: "Ana Ruiz Prueba" }) })), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            if (!ok.ok || !conNombre.ok || otra.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", ini: "A.R.P.", edad: "70" }], now);
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", ini: "A.R.P.", edad: "41", rxPacienteId: "px_vr7" }], now);
            const txt = JSON.stringify(nueva) + JSON.stringify(conNombre.p);
            return nueva.ini === "A.R.P." && nueva.edad === "40" && nueva.sexo === "F" && nueva.alergias === "Penicilinas" && nueva.dx === "Trastorno depresivo mayor" && nueva.rxPacienteId === "px_vr7" &&
              conNombre.p.ini === "A.R.P." && !/Ruiz|Prueba/.test(txt) && mismasIni.nueva === true && misma.nueva === false && misma.ficha.id === "px_1" && misma.ficha.edad === "41" &&
              raIniciales("Ana Ruiz Prueba") === "A.R.P." && raIniciales("a.r.p.") === "A.R.P." && !!document.getElementById("btn-consulta-expediente");
          }]
''' + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
s.save()

w = Doc("apps/psiq/sw.js")
w.rep("Psiq Assist v1.24", "Psiq Assist v1.25", 1)
w.rep('const CACHE_NAME = "psiq-assist-v1.24";', 'const CACHE_NAME = "psiq-assist-v1.25";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "psiq",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.24"', 'version: "v1.25"', 1).replace('"80 pruebas"', '"81 pruebas"', 1)
assert nb != blk and 'v1.25' in nb and '81 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'psiq-assist-v1.24'") >= 1
e.txt = e.txt.replace("'psiq-assist-v1.24'", "'psiq-assist-v1.25'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| psiq | Psiq Assist | v1.24 | 80 |", "| psiq | Psiq Assist | v1.25 | 81 |", 1)
c.rep("SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |\n| urg |",
      "SW drain + nota a Expediente + viaje redondo con el Recetario [`#atender` solo con iniciales, busca por `pacienteId`; consulta completa] + «Estudiar este tema» `RAStudyLink 1.0`) |\n| urg |", 1)
c.save()
