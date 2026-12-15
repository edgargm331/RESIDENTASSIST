# -*- coding: utf-8 -*-
"""Geri Assist v1.26 · viaje redondo con el Expediente (fase C 3/3, parte 2; docs/PLAN-VIAJE-REDONDO.md).

Un solo cambio, adaptado a Geri (plantilla D), que guarda solo iniciales por paciente:
  - #atender: lee sessionStorage["ra_v1_receta_atender"] (ra-atender 1.0.0, destino "geri", 10 min, se borra al leerlo).
    El Recetario manda iniciales; si llegara un nombre, se convierte en iniciales. La ficha se busca SOLO por pacienteId.
    Si es nueva, toma edad, sexo, peso, TFG, alergias y diagnóstico del Expediente; lo que no venga queda con los valores del
    formulario de Geri (edad 78, peso 62, CFS 4) y el aviso pide revisarlos. Se activa como al elegirla en la lista (nota
    segura) y guarda rxPacienteId; editar la ficha lo conserva.
  - Nota y receta al Recetario llevan paciente.pacienteId.
  - «Guardar consulta completa en Expediente» en Notas: nota y, si hay receta armada, la receta (marcada).
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba (85), tarjeta del Hub, caché geri-assist-v1.26, e2e y
CLAUDE.md.

Uso:  python herramientas/parches/patch_geri_v1.26.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/geri/index.html")
d.rep("Geri Assist v1.25", "Geri Assist v1.26", 2)
d.rep('<span class="pill-pre">GERI · </span>v1.25</span>', '<span class="pill-pre">GERI · </span>v1.26</span>', 1)
d.rep("Autodiagnóstico Clínico Determinístico (84 pruebas)", "Autodiagnóstico Clínico Determinístico (85 pruebas)", 1)
d.rep("Ejecutar 84 pruebas determinísticas", "Ejecutar 85 pruebas determinísticas", 1)

d.rep('''            <button type="button" class="btn btn-ghost-gold btn-block btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar al Expediente (Recetario)</button>''',
      '''            <button type="button" class="btn btn-primary btn-block btn-sm" id="btn-consulta-expediente"><svg class="ic"><use href="#i-shield"/></svg> Guardar consulta completa en Expediente</button>
            <button type="button" class="btn btn-ghost-gold btn-block btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar al Expediente (Recetario)</button>''', 1)

# La ficha editada conserva rxPacienteId
d.rep('''          parkinson: $("px-in-parkinson").checked
        };
        const idx = state.pxList.findIndex((p) => p.id === rec.id);''', '''          parkinson: $("px-in-parkinson").checked
        };
        const prevRec = state.pxList.find((p) => p.id === rec.id);
        if (prevRec && prevRec.rxPacienteId) rec.rxPacienteId = prevRec.rxPacienteId; /* v1.26: viaje redondo */
        const idx = state.pxList.findIndex((p) => p.id === rec.id);''', 1)

# pacienteId en receta y nota
d.rep('''      const now = Date.now();
      return {
        formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', '''      const now = Date.now();
      const borr = {
        formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', 1)
d.rep('''        alertasOrigen: safety.alerts.map((a) => (a.lvl === "danger" ? "⛔ " : "") + a.msg)
      };
    }''', '''        alertasOrigen: safety.alerts.map((a) => (a.lvl === "danger" ? "⛔ " : "") + a.msg)
      };
      if (fiOk && fi.rxPacienteId) borr.paciente.pacienteId = String(fi.rxPacienteId); /* v1.26: el mismo paciente del Expediente */
      return borr;
    }''', 1)
n0 = d.txt.index("    function raBuildNotaInboxPayload() {")
i0 = d.txt.index("      return {\n        formato: \"ra-nota-borrador\",", n0)
d.txt = d.txt[:i0] + "      const nb = {\n        formato: \"ra-nota-borrador\"," + d.txt[i0 + len("      return {\n        formato: \"ra-nota-borrador\","):]
i1 = d.txt.index("\n      };\n    }\n", n0)
d.txt = d.txt[:i1] + "\n      };\n      if (fi && fi.rxPacienteId) nb.paciente.pacienteId = String(fi.rxPacienteId); /* v1.26: el mismo paciente del Expediente */\n      return nb;\n    }\n" + d.txt[i1 + len("\n      };\n    }\n"):]

d.rep('''    function raSendNotaToExpediente() {''', '''    /* v1.26 · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md). Geri guarda solo
       iniciales: el nombre no se guarda aquí y la ficha se busca solo por pacienteId (las iniciales se repiten). */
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
      if (o.destino !== "geri") return fail("Estos datos eran para otra especialidad.");
      const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
      if (!Number.isFinite(creado) || !Number.isFinite(expira) || expira <= now || expira - now > RA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en Geri».");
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
      return { ok: true, p: { pacienteId: pid, ini, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "", pesoKg: pos(P.pesoKg, 250), tfg: pos(P.tfg, 160),
        alergias: txt(A.texto, 300) || clases.map((c) => RA_ALERGIA_TXT[c] || c).join(", "), dx: dx[0] || "" } };
    }
    /* Pura: la ficha que se usará (la misma solo si coincide el pacienteId; si no, una nueva con los datos del Expediente). */
    function raFichaDesdeAtender(p, lista, ahoraMs) {
      const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
      const L = Array.isArray(lista) ? lista : [];
      const prev = L.find((f) => f && f.rxPacienteId === p.pacienteId) || null;
      const f = prev ? Object.assign({}, prev) : { id: "px_" + now, ts: now, ini: p.ini, cama: "", edad: p.edad || 78, sexo: p.sexo || "F", peso: p.pesoKg || 62,
        tfg: p.tfg || null, cuidador: "", cfs: 4, alergias: p.alergias || "", dx: p.dx || "", parkinson: false };
      f.rxPacienteId = p.pacienteId;
      f.ts = now;
      return { ficha: f, nueva: !prev, faltan: !prev && (!p.edad || !p.pesoKg) };
    }
    function raAtenderDesdeExpediente() {
      let raw = null;
      try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (_) {}
      if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en Geri»."); return false; }
      const v = raLeerAtender(raw, Date.now());
      if (!v.ok) { showToast(v.motivo); return false; }
      const r = raFichaDesdeAtender(v.p, state.pxList, Date.now());
      raScribePurge();
      const idx = state.pxList.findIndex((x) => x.id === r.ficha.id);
      if (idx >= 0) state.pxList[idx] = r.ficha; else state.pxList.unshift(r.ficha);
      state.pxActiveId = r.ficha.id;
      lsSet(KEYS.PX_LIST, state.pxList);
      localStorage.setItem(KEYS.PX_ACTIVE, r.ficha.id);
      renderPxModal();
      syncActivePxToUI();
      showToast((r.nueva ? "Ficha creada desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.ficha.ini + (r.faltan ? ". Revisa edad y peso: no venían del Expediente." : "."));
      return true;
    }
    function raAtenderHash() {
      if (location.hash !== "#atender") return;
      try { history.replaceState(null, "", location.pathname + location.search); } catch (_) {}
      raAtenderDesdeExpediente();
    }
    /* v1.26 · Consulta completa: nota y, si hay receta armada, receta (marcada; se puede desmarcar) en un solo viaje. */
    function raGuardarConsultaCompleta() {
      const nota = raBuildNotaInboxPayload();
      if (!nota) { showToast("Escribe la nota (evolución, diagnóstico o plan) antes de guardar la consulta."); return; }
      const receta = raBuildBorrador();
      const P = nota.paciente, li = (k, w) => "<li><strong>" + escHtml(k) + ":</strong> " + escHtml(w) + "</li>";
      let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';
      h += '<ul class="ai-prev-list">' + li("Paciente (iniciales)", P.nombre || "(lo eliges en el Recetario)") + (P.pacienteId ? li("Expediente", "el mismo paciente que abriste desde el Recetario") : "") +
        li("Nota", nota.nota.tipo + " · " + (nota.nota.diagnostico || "sin diagnóstico")) + (receta ? "" : li("Receta", "sin receta")) + "</ul>";
      if (receta) h += '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-rx" checked /> <span>Incluir la receta: ' +
        escHtml(receta.items.map((i) => i.gen).join(", ")) + "</span></label>";
      $("receta-envio-body").innerHTML = h;
      const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio"), ttl = $("receta-envio-title");
      const prevTtl = ttl ? ttl.innerHTML : "", prevSend = send ? send.textContent : "";
      if (ttl) ttl.innerHTML = '<svg class="ic gold"><use href="#i-shield"/></svg> Guardar consulta en el Expediente';
      if (send) send.textContent = "Enviar al Expediente";
      const done = () => {
        m.classList.remove("open");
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
      m.classList.add("open");
    }
    function raSendNotaToExpediente() {''', 1)

d.rep('''      renderRx();
      syncActivePxToUI();

      // Registro Service Worker Offline-First''', '''      renderRx();
      syncActivePxToUI();
      if ($("btn-consulta-expediente")) $("btn-consulta-expediente").addEventListener("click", raGuardarConsultaCompleta); /* v1.26 */
      raAtenderHash(); /* v1.26 · «Atender en Geri» desde el Expediente del Recetario */
      window.addEventListener("hashchange", raAtenderHash);

      // Registro Service Worker Offline-First''', 1)

d.rep('          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },', '''          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },
          get "raLeerAtender"() { return raLeerAtender; },
          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },
          get "raIniciales"() { return raIniciales; },''', 1)
d.save()

s = Doc("apps/geri/selftest.js")
m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
assert m, "geri: no encontré el final del arreglo de pruebas"
s.txt = s.txt[:m.start()] + '''}],
          ["v1.26 Viaje redondo: «Atender en Geri» crea la ficha solo con iniciales, la busca por pacienteId y la nota regresa con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "geri",
              paciente: { pacienteId: "px_vr3", nombre: "M.G.R.", edad: 82, sexo: "F", pesoKg: 58, tfg: 45, alergias: { clases: ["aine"], texto: "" } }, contexto: { diagnosticos: ["Síndrome de caídas"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const conNombre = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { nombre: "María García Ruiz" }) })), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            if (!ok.ok || !conNombre.ok || otra.ok) return false;
            const r = raFichaDesdeAtender(ok.p, [], now), nueva = r.ficha;
            const mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", ini: "M.G.R.", edad: 70 }], now);
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", ini: "M.G.R.", edad: 83, rxPacienteId: "px_vr3" }], now);
            const sinPeso = raFichaDesdeAtender(raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: { pacienteId: "px_vr4", nombre: "J.P." } })), now).p, [], now);
            const svL = state.pxList, svA = state.pxActiveId;
            let nota = null;
            try { state.pxList = [nueva]; state.pxActiveId = nueva.id; const dx = $("n-dx"), pdx = dx ? dx.value : ""; if (dx) dx.value = "Síndrome de caídas"; nota = raBuildNotaInboxPayload(); if (dx) dx.value = pdx; }
            finally { state.pxList = svL; state.pxActiveId = svA; }
            return nueva.ini === "M.G.R." && nueva.edad === 82 && nueva.sexo === "F" && nueva.peso === 58 && nueva.tfg === 45 && nueva.alergias === "AINE" && nueva.dx === "Síndrome de caídas" &&
              nueva.rxPacienteId === "px_vr3" && !r.faltan && conNombre.p.ini === "M.G.R." && JSON.stringify(nueva).indexOf("García") < 0 && mismasIni.nueva === true &&
              misma.nueva === false && misma.ficha.edad === 83 && sinPeso.faltan === true && sinPeso.ficha.peso === 62 && !!nota && nota.paciente.pacienteId === "px_vr3" &&
              !!document.getElementById("btn-consulta-expediente");
          }]
''' + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
s.save()

w = Doc("apps/geri/sw.js")
w.rep('const CACHE_NAME = "geri-assist-v1.25";', 'const CACHE_NAME = "geri-assist-v1.26";', 1)
w.txt = w.txt.replace("Geri Assist v1.25", "Geri Assist v1.26")
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "geri",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.25"', 'version: "v1.26"', 1).replace('"84 pruebas"', '"85 pruebas"', 1)
assert nb != blk and 'v1.26' in nb and '85 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'geri-assist-v1.25'") >= 1
e.txt = e.txt.replace("'geri-assist-v1.25'", "'geri-assist-v1.26'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| geri | Geri Assist | v1.25 | 84 |", "| geri | Geri Assist | v1.26 | 85 |", 1)
c.rep("SW drain + nota a Expediente + «Estudiar este tema» `RAStudyLink 1.0`) |\n| orl |",
      "SW drain + nota a Expediente + viaje redondo con el Recetario [`#atender` solo con iniciales, busca por `pacienteId`; consulta completa] + «Estudiar este tema» `RAStudyLink 1.0`) |\n| orl |", 1)
c.save()
