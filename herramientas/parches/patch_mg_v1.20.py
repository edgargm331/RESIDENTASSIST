# -*- coding: utf-8 -*-
"""MG Assist v1.20 · Bloque 5 del Pulido Final (fila 124): viaje redondo con el Expediente, lado de la especialidad.

Un solo cambio (se publica junto con Recetario v1.48; contrato en docs/PLAN-VIAJE-REDONDO.md):
  - Ida: al abrir ../mg/#atender desde «Atender en MG» del Expediente, MG lee sessionStorage["ra_v1_receta_atender"]
    (ra-atender 1.0.0; lo borra al leerlo; caduca a los 10 min), y crea o elige la ficha del paciente: la misma persona
    por pacienteId o por nombre. Completa lo que le falte (edad, sexo, peso, talla, alergias, betalactámicos,
    hepatopatía, embarazo/lactancia y último diagnóstico) sin borrar lo que la ficha ya tenía, guarda rxPacienteId y
    la deja activa (nota segura: limpia la nota y el Escriba del paciente anterior).
  - Vuelta: la nota y la receta que se mandan al Recetario llevan paciente.pacienteId cuando la ficha vino del
    Expediente (el Recetario elige solo al mismo paciente). La ficha conserva rxPacienteId al editarla.
  - «Guardar consulta completa en Expediente» (Notas): manda juntas la nota y la receta si el médico la marca (la que sugiere el protocolo sin tocar va desmarcada); el
    Recetario abre la nota y al guardarla abre la receta para el mismo paciente. Nada se emite solo.
Sin claves nuevas en localStorage (rxPacienteId va dentro de la ficha de 24 h); sin cambios clínicos.
+1 prueba (156), tarjeta del Hub, caché mg-assist-v1.20, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_mg_v1.20.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/mg/index.html")
d.rep("MG Assist v1.19", "MG Assist v1.20", 3)
d.rep('<span class="spec-pill">MG · v1.19</span>', '<span class="spec-pill">MG · v1.20</span>', 1)
d.rep("Autodiagnóstico determinístico (155 pruebas)", "Autodiagnóstico determinístico (156 pruebas)", 1)
d.rep("Ejecutar pruebas (155", "Ejecutar pruebas (156", 1)
d.rep('const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.19", prefix: "ra_v1_" };',
      'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.20", prefix: "ra_v1_" };', 1)

d.rep('''            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>''',
      '''            <button type="button" class="btn btn-primary btn-sm" id="btn-consulta-expediente"><svg class="ic"><use href="#i-file"/></svg>Guardar consulta completa en Expediente</button>
            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>''', 1)

# rxPacienteId se conserva al editar la ficha
d.rep('''        if (idx >= 0 && Array.isArray(fichas[idx].pendientes)) obj.pendientes = fichas[idx].pendientes; /* v1.6.13: pendientes del Escriba */''',
      '''        if (idx >= 0 && Array.isArray(fichas[idx].pendientes)) obj.pendientes = fichas[idx].pendientes; /* v1.6.13: pendientes del Escriba */
        if (idx >= 0 && fichas[idx].rxPacienteId) obj.rxPacienteId = fichas[idx].rxPacienteId; /* v1.20: viaje redondo con el Expediente */''', 1)

# pacienteId en la receta y en la nota (solo si la ficha vino del Expediente)
d.rep('''          items: items, indicaciones: String(s.indic !== undefined ? s.indic : rxState.indic || ""),
          alertasOrigen: validateReceta(st.items, ctx)
        };
      }
      function raSendToRecetario() {''', '''          items: items, indicaciones: String(s.indic !== undefined ? s.indic : rxState.indic || ""),
          alertasOrigen: validateReceta(st.items, ctx)
        };
        if (px && px.rxPacienteId) borr.paciente.pacienteId = String(px.rxPacienteId); /* v1.20: el mismo paciente del Expediente */
        return borr;
      }
      function raSendToRecetario() {''', 1)
d.rep('''        const now = Date.now();
        return {
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', '''        const now = Date.now();
        const borr = {
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_" + rnd,''', 1)
d.rep('''              peso: f && f.peso ? String(f.peso) : "", talla: f && f.talla ? String(f.talla) : ""
            }
          }
        };
      }''', '''              peso: f && f.peso ? String(f.peso) : "", talla: f && f.talla ? String(f.talla) : ""
            }
          }
        };
        if (f && f.rxPacienteId) nb.paciente.pacienteId = String(f.rxPacienteId); /* v1.20: el mismo paciente del Expediente */
        return nb;
      }''', 1)
d.rep('''        const now = Date.now(), rb = new Uint8Array(6);
        try { crypto.getRandomValues(rb); } catch (_) { rb.forEach((_, i) => { rb[i] = Math.floor(Math.random() * 256); }); }
        return {
          formato: "ra-nota-borrador",''', '''        const now = Date.now(), rb = new Uint8Array(6);
        try { crypto.getRandomValues(rb); } catch (_) { rb.forEach((_, i) => { rb[i] = Math.floor(Math.random() * 256); }); }
        const nb = {
          formato: "ra-nota-borrador",''', 1)

# Ida (#atender) y consulta completa
d.rep('''      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
''', '''      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);

      /* v1.20 · Bloque 5: viaje redondo con el Expediente del Recetario (docs/PLAN-VIAJE-REDONDO.md). «Atender en MG» deja los
         datos mínimos del paciente en sessionStorage (ra-atender 1.0.0, 10 min) y abre #atender: aquí se leen una sola vez, se
         borran y se crea o elige su ficha. La nota y la receta regresan con el mismo pacienteId. */
      const RA_ATENDER_KEY = "ra_v1_receta_atender";
      const RA_ALERGIA_TXT = { betalactamico_penicilina: "Penicilinas", betalactamico_cefalosporina: "Cefalosporinas", sulfonamida: "Sulfonamidas", aine: "AINE",
        salicilato: "Salicilatos", pirazolona: "Metamizol (pirazolonas)", opioide: "Opioides", macrolido: "Macrólidos", fluoroquinolona: "Fluoroquinolonas", tetraciclina: "Tetraciclinas" };
      function raLeerAtender(raw, nowMs) {
        const now = Number.isFinite(nowMs) ? nowMs : Date.now();
        const fail = (motivo) => ({ ok: false, motivo });
        let o = null;
        try { o = typeof raw === "string" ? (raw.length > 8192 ? null : JSON.parse(raw)) : raw; } catch (_) { o = null; }
        if (!o || typeof o !== "object" || Array.isArray(o) || o.formato !== "ra-atender") return fail("Los datos del Expediente no se reconocen.");
        if (typeof o.version !== "string" || !/^1\\.\\d{1,3}\\.\\d{1,3}$/.test(o.version)) return fail("Versión de datos del Expediente no compatible.");
        if (o.destino !== "mg") return fail("Estos datos eran para otra especialidad.");
        const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
        if (!Number.isFinite(creado) || !Number.isFinite(expira) || expira <= now || expira - now > RA_INBOX_TTL + 60000) return fail("Los datos del Expediente caducaron (duran 10 minutos). Vuelve a tocar «Atender en MG».");
        const P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
        const txt = (s, max) => (typeof s === "string" ? s.replace(/[\\u0000-\\u001F\\u007F-\\u009F]/g, " ").trim().slice(0, max) : "");
        const pos = (v, max) => (typeof v === "number" && Number.isFinite(v) && v > 0 && v <= max ? v : null);
        const pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
        const nombre = txt(P.nombre, 120);
        if (!pid || !nombre) return fail("Faltan datos del paciente.");
        const A = P.alergias && typeof P.alergias === "object" ? P.alergias : {};
        const clases = Array.isArray(A.clases) ? A.clases.filter((c) => typeof c === "string" && /^[a-z_]{2,40}$/.test(c)).slice(0, 12) : [];
        const C = o.contexto && typeof o.contexto === "object" ? o.contexto : {};
        const dx = Array.isArray(C.diagnosticos) ? C.diagnosticos.map((x) => txt(x, 120)).filter(Boolean) : [];
        return { ok: true, p: {
          pacienteId: pid, nombre, edad: pos(P.edad, 120), sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "", pesoKg: pos(P.pesoKg, 500), tallaCm: pos(P.tallaCm, 300),
          alergiasTexto: txt(A.texto, 300), clases, alergiaBL: clases.some((c) => /^betalactamico/.test(c)),
          embarazo: P.embarazo === true, lactancia: P.lactancia === true, hepatopatia: P.hepatopatia === true, dx: dx[0] || ""
        } };
      }
      /* Pura: la ficha que se usará (la misma persona por pacienteId o nombre; si no, una nueva). Lo del Expediente completa lo
         que falte y no borra lo que la ficha ya tenía. */
      function raFichaDesdeAtender(p, lista, ahoraMs) {
        const now = Number.isFinite(ahoraMs) ? ahoraMs : Date.now();
        const norm = (s) => String(s || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").toLowerCase().replace(/\\s+/g, " ").trim();
        const L = Array.isArray(lista) ? lista : [];
        const prev = L.find((f) => f && f.rxPacienteId === p.pacienteId) || L.find((f) => f && norm(f.nombre) === norm(p.nombre)) || null;
        const f = prev ? Object.assign({}, prev) : { id: "px_" + now, nombre: p.nombre, fnac: "", edad: "", sexo: "", folio: "", peso: "", talla: "", dx: "", cr: "", embarazo: "no", alergias: "", alergiaBL: false, hepato: false, gastritis: false };
        const alergias = p.alergiasTexto || p.clases.map((c) => RA_ALERGIA_TXT[c] || c).join(", ");
        if (!f.edad && p.edad) f.edad = p.edad;
        if (!f.sexo && p.sexo) f.sexo = p.sexo;
        if (!f.peso && p.pesoKg) f.peso = p.pesoKg;
        if (!f.talla && p.tallaCm) f.talla = p.tallaCm;
        if (!f.dx && p.dx) f.dx = p.dx;
        if (!f.alergias && alergias) f.alergias = alergias;
        if (p.alergiaBL) f.alergiaBL = true;
        if (p.hepatopatia) f.hepato = true;
        if ((!f.embarazo || f.embarazo === "no") && (p.embarazo || p.lactancia)) f.embarazo = p.embarazo ? "embarazo" : "lactancia";
        f.rxPacienteId = p.pacienteId;
        f.expiresAt = now + 24 * 3600000;
        return { ficha: f, nueva: !prev };
      }
      function raAtenderDesdeExpediente() {
        let raw = null;
        try { raw = sessionStorage.getItem(RA_ATENDER_KEY); sessionStorage.removeItem(RA_ATENDER_KEY); } catch (_) {}
        if (!raw) { showToast("No llegaron datos del Expediente (duran 10 minutos). Vuelve a tocar «Atender en MG»."); return false; }
        const v = raLeerAtender(raw, Date.now());
        if (!v.ok) { showToast(v.motivo); return false; }
        const r = raFichaDesdeAtender(v.p, fichas, Date.now());
        if (activeFichaId && activeFichaId !== r.ficha.id) { raScribePurge(); raNotaReset(); }
        const idx = fichas.findIndex((x) => x.id === r.ficha.id);
        if (idx >= 0) fichas[idx] = r.ficha; else fichas.unshift(r.ficha);
        activeFichaId = r.ficha.id;
        saveFichas(); syncFichaToApp(r.ficha); hcRenovar(r.ficha);
        showToast((r.nueva ? "Ficha creada desde tu Expediente: " : "Atendiendo desde tu Expediente: ") + r.ficha.nombre + ".");
        return true;
      }
      function raAtenderHash() {
        if (location.hash !== "#atender") return;
        try { history.replaceState(null, "", location.pathname + location.search); } catch (_) {}
        raAtenderDesdeExpediente();
      }
      /* v1.20 · Consulta completa: nota y (si hay una lista) receta en un solo viaje; el Recetario guarda la nota y en seguida
         abre la receta para el mismo paciente. Nada se emite solo. */
      function raGuardarConsultaCompleta() {
        const nota = raBuildNotaInboxPayload();
        if (!nota) { showToast("Escribe la nota (evolución, diagnóstico o plan) antes de guardar la consulta."); return; }
        const receta = raBuildBorrador();
        const sugerida = !!receta && !rxState.edited; /* receta del protocolo que el médico no ha tocado: va desmarcada */
        const P = nota.paciente, li = (k, v) => "<li><strong>" + escapeHtml(k) + ":</strong> " + escapeHtml(v) + "</li>";
        let h = '<p class="cfg-help">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';
        h += '<ul class="ai-prev-list">' + li("Paciente", P.nombre || "(lo eliges en el Recetario)") + (P.pacienteId ? li("Expediente", "el mismo paciente que abriste desde el Recetario") : "") +
          li("Nota", nota.nota.tipo + " · " + (nota.nota.diagnostico || "sin diagnóstico")) + (receta ? "" : li("Receta", "sin receta")) + "</ul>";
        if (receta) h += '<label style="display:flex;gap:8px;align-items:flex-start;margin-top:8px"><input type="checkbox" id="cc-incluir-rx"' + (sugerida ? "" : " checked") + ' /> <span>Incluir la receta: ' +
          escapeHtml(receta.items.map((i) => i.gen).join(", ")) + (sugerida ? " <em>(sugerida por el protocolo; márcala solo si es la que quieres)</em>" : "") + "</span></label>";
        $("receta-envio-body").innerHTML = h;
        const m = $("modal-receta-envio"), send = $("btn-receta-envio-send"), cancel = $("btn-receta-envio-cancel"), x = $("btn-close-receta-envio");
        const done = () => { m.classList.remove("open"); send.onclick = null; cancel.onclick = null; x.onclick = null; };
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
      $("btn-consulta-expediente").addEventListener("click", raGuardarConsultaCompleta);
''', 1)

d.rep('''      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
''', '''      const fInit = getActiveFicha();
      if (fInit) syncFichaToApp(fInit);
      raAtenderHash(); /* v1.20 · «Atender en MG» desde el Expediente del Recetario */
      window.addEventListener("hashchange", raAtenderHash);
''', 1)

d.rep('          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },', '''          get "raBuildNotaInboxPayload"() { return raBuildNotaInboxPayload; },
          get "raLeerAtender"() { return raLeerAtender; },
          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },''', 1)
d.save()

s = Doc("apps/mg/selftest.js")
m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
assert m, "mg: no encontré el final del arreglo de pruebas"
s.txt = s.txt[:m.start()] + '''}],
          ["v1.20 Viaje redondo: «Atender en MG» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "mg",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "pedi" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }], diag: "Faringitis", indic: "", ctx: { tfg: 90, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false }, proto: "faringo", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Faringitis aguda (J02.9)"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 &&
              nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }]
''' + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
s.save()

w = Doc("apps/mg/sw.js")
w.rep("MG Assist v1.19", "MG Assist v1.20", 1)
w.rep('const CACHE_NAME = "mg-assist-v1.19";', 'const CACHE_NAME = "mg-assist-v1.20";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "mg",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.19"', 'version: "v1.20"', 1).replace('"155 pruebas"', '"156 pruebas"', 1)
assert nb != blk and 'v1.20' in nb and '156 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'mg-assist-v1.19'") >= 1
e.txt = e.txt.replace("'mg-assist-v1.19'", "'mg-assist-v1.20'")
e.save()

c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v1.19 | 155 |", "| mg | MG Assist | v1.20 | 156 |", 1)
c.rep("piloto Escriba 1.2 con audio [Dictado del médico + Escucha de consulta] + nota a Expediente, cita FDA/UE rosuvastatina TFG < 30)",
      "piloto Escriba 1.2 con audio [Dictado del médico + Escucha de consulta] + nota a Expediente + viaje redondo con el Recetario [`#atender` lee `ra_v1_receta_atender`, `rxPacienteId` en la ficha, «Guardar consulta completa en Expediente»], cita FDA/UE rosuvastatina TFG < 30)", 1)
c.save()
