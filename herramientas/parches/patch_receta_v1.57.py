# -*- coding: utf-8 -*-
"""Recetario v1.57 · Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 de la
especialidad llega al Expediente.

Un solo cambio: el Recetario recibe «ra-hc-borrador 1.0.0» en sessionStorage["ra_v1_receta_hc_inbox"] (10 min, ≤ 64 KB,
se borra al leer o al bloquear), lo valida con RAHC 1.0 y abre «Historia clínica desde especialidad» (#modal-hc-import):
  · Paciente por pacienteId (o por nombre en las apps que lo guardan; en las de solo iniciales se elige).
  · Sin HC en el Expediente: «Guardar en el Expediente» (folio nuevo, cifrada con saveHcRecord).
  · Con HC: «Completar solo lo que falta» (predeterminado: llena apartados en «no interrogado» y agrega la extensión de la
    especialidad sin tocar lo demás) o «Reemplazar la del Expediente» (pide confirmar en la hoja propia).
  · La identidad (nombre, edad, sexo, folio) siempre es la del Expediente; la firma es la del Perfil.
Se encadena después de la nota (y de la receta, si venía de la misma especialidad) y queda en la tarjeta de pendientes.
Sin claves nuevas en localStorage. +1 prueba (165), tarjeta del Hub, caché receta-assist-v1.57, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.57.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.56</span></h1>', '<h1>Recetario <span class="spec-pill">v1.57</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (164 pruebas)", "Autodiagnóstico determinístico (165 pruebas)", 1)

d.rep('''  <!-- MODAL IMPORTAR RECETA DE UNA ESPECIALIDAD (v1.5) -->''', '''  <!-- MODAL HISTORIA CLÍNICA DESDE UNA ESPECIALIDAD (v1.57 · fase D del viaje redondo) -->
  <div class="modal-backdrop" id="modal-hc-import">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="imp-hc-title">
      <div class="modal-head">
        <h3 id="imp-hc-title">Historia clínica desde especialidad</h3>
        <button type="button" class="icon-round" id="btn-imp-hc-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div class="alert warn" id="imp-hc-aviso"></div>
      <div class="card-2" id="imp-hc-body" style="display:flex;flex-direction:column;gap:4px"></div>
      <div id="imp-hc-match"></div>
      <div><label class="mini-label" for="imp-hc-px">Paciente de tu cuenta *</label><select id="imp-hc-px"></select></div>
      <div id="imp-hc-modo" style="display:flex;flex-direction:column;gap:8px"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-imp-hc-apply"><svg class="ic"><use href="#i-check"/></svg> Guardar en el Expediente</button>
        <button type="button" class="btn btn-secondary" id="btn-imp-hc-discard">Descartar</button>
      </div>
    </div>
  </div>

  <!-- MODAL IMPORTAR RECETA DE UNA ESPECIALIDAD (v1.5) -->''', 1)

d.rep('''      const NOTA_APPS = Object.assign({}, BORR_APPS, { uci: "UCI Assist", tyo: "TyO Assist" });
''', '''      const NOTA_APPS = Object.assign({}, BORR_APPS, { uci: "UCI Assist", tyo: "TyO Assist" });
      /* v1.57 · Fase D: la Historia clínica NOM-004 de la especialidad (sessionStorage, 10 min; TyO no tiene HC NOM-004) */
      const HC_INBOX_KEY = "ra_v1_receta_hc_inbox";
      const HC_INBOX_MAX_BYTES = 64 * 1024;
      const HC_APPS = Object.assign({}, NOTA_APPS);
      delete HC_APPS.tyo;
''', 1)
d.rep('''      let notaVolverCtx = null; // v1.28 · app a la que volver tras emitir nota
''', '''      let notaVolverCtx = null; // v1.28 · app a la que volver tras emitir nota
      let impHcBorrador = null; // v1.57 · historia clínica de la especialidad mostrada en #modal-hc-import
''', 1)
d.rep('''        clearInbox();
        clearNotaInbox();
        rxImportCtx = null; volverCtx = null; impBorrador = null; impNotaBorrador = null; notaImportCtx = null; notaVolverCtx = null; rxEditIdx = null; pendingRxPre = null;
        ["modal-importar", "modal-nota-import", "modal-free-med", "modal-tpl", "modal-tpl-save"].forEach''', '''        clearInbox();
        clearNotaInbox();
        clearHcInbox(); impHcBorrador = null; /* v1.57 */
        rxImportCtx = null; volverCtx = null; impBorrador = null; impNotaBorrador = null; notaImportCtx = null; notaVolverCtx = null; rxEditIdx = null; pendingRxPre = null;
        ["modal-importar", "modal-nota-import", "modal-hc-import", "modal-free-med", "modal-tpl", "modal-tpl-save"].forEach''', 1)

# Encadenar después de la nota y de la receta de la misma especialidad
d.rep('''          if (sigueReceta) setTimeout(openImportSheet, 0);
''', '''          if (sigueReceta) setTimeout(openImportSheet, 0);
          else if (notaVolverCtx && !goReceta) hcEncadenar(notaVolverCtx.app, px.id); /* v1.57 · fase D */
''', 1)
d.rep('''          if (rxImportCtx) { volverCtx = { app: rxImportCtx.app, nombre: rxImportCtx.appNombre }; rxImportCtx = null; }
''', '''          const hcApp = rxImportCtx ? rxImportCtx.app : ""; /* v1.57 · fase D: después de la receta, la HC de la misma especialidad */
          if (rxImportCtx) { volverCtx = { app: rxImportCtx.app, nombre: rxImportCtx.appNombre }; rxImportCtx = null; }
''', 1)
d.rep('''          showToast(`Receta ${rec.folio} emitida y guardada cifrada.`);
        } catch (e) { showToast(e.message || "Error al emitir PDF"); }''', '''          showToast(`Receta ${rec.folio} emitida y guardada cifrada.`);
          if (hcApp) hcEncadenar(hcApp, px.id);
        } catch (e) { showToast(e.message || "Error al emitir PDF"); }''', 1)

# Tarjeta de pendientes
d.rep('''        if (rdn.ok && unlocked && open.className === "hidden") {
''', '''        const rdh = readHcInbox(); /* v1.57 · fase D */
        if (rdh.ok && !unlocked && !$("inbox-aviso-unlock").innerHTML) {
          $("inbox-aviso-unlock").innerHTML = `<div class="alert warn"><strong>Hay una historia clínica de ${esc(rdh.b.origen.nombre)} esperando.</strong> Inicia sesión para revisarla y guardarla.</div>`;
        }
        if (rdn.ok && unlocked && open.className === "hidden") {
''', 1)
d.rep('''        } else if (unlocked && open.className === "hidden" && notaVolverCtx && volverUrl(notaVolverCtx.app)) {
''', '''        } else if (rdh.ok && unlocked && open.className === "hidden") {
          open.className = "card";
          open.innerHTML = `<div class="sec-head"><h3><svg class="ic gold"><use href="#i-file"/></svg> Historia clínica pendiente</h3><span class="badge warn">Vence en ${minutosRestantes(rdh.b)} min</span></div>` +
            `<p class="muted">${esc(rdh.b.origen.nombre)} mandó la Historia clínica NOM-004 del paciente para guardarla en su Expediente.</p>` +
            `<div class="btn-row"><button type="button" class="btn btn-primary" id="btn-hc-inbox-revisar">Revisar y guardar</button><button type="button" class="btn btn-secondary btn-sm" id="btn-hc-inbox-descartar">Descartar</button></div>`;
          $("btn-hc-inbox-revisar").onclick = () => openHcImportSheet(rdh.b, activePxId);
          $("btn-hc-inbox-descartar").onclick = () => { clearHcInbox(); renderInboxUi(); showToast("Historia clínica descartada."); };
        } else if (unlocked && open.className === "hidden" && notaVolverCtx && volverUrl(notaVolverCtx.app)) {
''', 1)

# Funciones y eventos
d.rep('''      function renderInboxUi() {
        const unlocked = !!vaultDek;''', '''      /* v1.57 · Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 de la especialidad llega
         como «ra-hc-borrador 1.0.0» y el médico decide si la guarda en el Expediente. Nada se guarda sin tocar el botón. */
      function clearHcInbox() { try { sessionStorage.removeItem(HC_INBOX_KEY); } catch (_) {} }
      function validateHcBorrador(raw, nowMs) {
        const now = Number.isFinite(nowMs) ? nowMs : Date.now();
        const fail = (motivo, extra) => Object.assign({ ok: false, motivo }, extra || {});
        if (typeof raw !== "string" || !raw) return fail("Vacío.");
        if (raw.length > HC_INBOX_MAX_BYTES) return fail("La historia clínica es demasiado grande.");
        let o = null;
        try { o = JSON.parse(raw); } catch (_) { return fail("No se pudo leer la historia clínica."); }
        if (!o || typeof o !== "object" || Array.isArray(o) || o.formato !== "ra-hc-borrador") return fail("Formato no reconocido.");
        if (typeof o.version !== "string" || !/^1\\.\\d{1,3}\\.\\d{1,3}$/.test(o.version)) return fail("Versión no compatible.");
        const creado = Date.parse(o.creado), expira = Date.parse(o.expira);
        if (!Number.isFinite(creado) || !Number.isFinite(expira)) return fail("Fechas inválidas.");
        if (expira <= now) return fail("Caducó (dura 10 minutos).", { caducado: true });
        if (expira - now > INBOX_TTL_MS + 60000) return fail("Caducidad fuera de rango.");
        const O = o.origen && typeof o.origen === "object" ? o.origen : {};
        if (!Object.prototype.hasOwnProperty.call(HC_APPS, O.app)) return fail("Especialidad de origen no reconocida.");
        const P = o.paciente && typeof o.paciente === "object" ? o.paciente : {};
        const txt = (s, max) => (typeof s === "string" ? s.replace(/[\\u0000-\\u001F\\u007F-\\u009F]/g, " ").trim().slice(0, max) : "");
        const pid = typeof P.pacienteId === "string" && /^[A-Za-z0-9_-]{2,64}$/.test(P.pacienteId) ? P.pacienteId : "";
        const edad = typeof P.edad === "number" && Number.isFinite(P.edad) && P.edad >= 0 && P.edad <= 130 ? P.edad : null;
        if (!window.RAHC || !o.hc || typeof o.hc !== "object" || Array.isArray(o.hc) || o.hc.formato !== "ra-hc") return fail("No trae una historia clínica RAHC.");
        let hc = null;
        try { hc = window.RAHC.normalizar(o.hc); } catch (_) { hc = null; }
        if (!hc || !hc.identificacion) return fail("La historia clínica no se pudo leer.");
        hc.identificacion.extendida = null;
        const val = window.RAHC.validar(hc);
        if (!val.ok) return fail("Historia clínica inválida: " + val.errores.slice(0, 2).join("; "));
        return { ok: true, b: { formato: "ra-hc-borrador", version: o.version, id: txt(o.id, 64), creado: o.creado, expira: o.expira,
          origen: { app: O.app, nombre: HC_APPS[O.app], version: txt(O.version, 16) },
          paciente: { pacienteId: pid, nombre: txt(P.nombre, 120), iniciales: txt(P.iniciales, 12), edad, sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "" },
          hc } };
      }
      function readHcInbox() {
        let raw = null;
        try { raw = sessionStorage.getItem(HC_INBOX_KEY); } catch (_) { return { ok: false, vacio: true }; }
        if (!raw) return { ok: false, vacio: true };
        const v = validateHcBorrador(raw, Date.now());
        if (!v.ok) { clearHcInbox(); return { ok: false, motivo: v.motivo, caducado: !!v.caducado }; }
        return { ok: true, b: v.b };
      }
      /* Apartados de la HC con algo registrado (cualquier estado distinto de «no interrogado»), sin ficha ni firma. */
      function hcApartadosLlenos(doc) {
        if (!doc || !window.RAHC) return [];
        const es = doc.estadoSecciones || {};
        const lleno = (v) => !!v && v !== "no interrogado";
        return window.RAHC.secciones.filter((s) => {
          if (s.id === "identificacion" || s.id === "firma") return false;
          if (["ahf", "apnp", "app", "ago"].includes(s.id)) return !!doc[s.id] && lleno(doc[s.id].estado);
          if (s.id === "sistemas") return window.RAHC.sistemas.some(([k]) => !!(doc.sistemas && doc.sistemas[k]) && lleno(doc.sistemas[k].estado));
          return lleno(es[s.id]);
        }).map((s) => s.id);
      }
      const HC_ID_CAMPOS = ["interrogatorio", "informante", "ocupacion", "escolaridad", "estadoCivil", "grupoEtnico", "lengua"];
      /* Pura: lo que se guardará con saveHcRecord. Sin HC previa o «reemplazar»: la de la especialidad. «completar»: la del
         Expediente y solo se llenan apartados en «no interrogado». La identidad (nombre, edad, sexo, folio) y la firma siempre
         las pone el Expediente. */
      function hcFusionar(dst, src, modo, origen, ahoraMs) {
        const copia = (x) => JSON.parse(JSON.stringify(x));
        const s = copia(src), idSrc = s.identificacion || {}, llenados = [];
        const vacio = (v) => !v || v === "no interrogado";
        let out;
        if (!dst || modo === "reemplazar") {
          out = s;
          out.identificacion = {};
          HC_ID_CAMPOS.forEach((k) => { if (idSrc[k]) out.identificacion[k] = idSrc[k]; });
          if (dst) { out.id = dst.id; out.creada = dst.creada; }
          llenados.push(...hcApartadosLlenos(src));
        } else {
          out = copia(dst);
          ["ahf", "apnp", "app", "ago"].forEach((k) => {
            if (vacio(out[k] && out[k].estado) && s[k] && !vacio(s[k].estado)) { out[k] = s[k]; llenados.push(k); }
          });
          out.estadoSecciones = out.estadoSecciones || {};
          const es = s.estadoSecciones || {};
          window.RAHC.seccionesConEstadoAparte.forEach((k) => {
            if (vacio(out.estadoSecciones[k]) && !vacio(es[k])) { out[k] = s[k]; out.estadoSecciones[k] = es[k]; llenados.push(k); }
          });
          let sis = false;
          window.RAHC.sistemas.forEach(([k]) => {
            const a = out.sistemas && out.sistemas[k], b = s.sistemas && s.sistemas[k];
            if (vacio(a && a.estado) && b && !vacio(b.estado)) { out.sistemas = out.sistemas || {}; out.sistemas[k] = b; sis = true; }
          });
          if (sis) llenados.push("sistemas");
          out.identificacion = out.identificacion || {};
          HC_ID_CAMPOS.forEach((k) => { if (!out.identificacion[k] && idSrc[k]) out.identificacion[k] = idSrc[k]; });
          out.extensiones = out.extensiones && typeof out.extensiones === "object" ? out.extensiones : {};
          Object.keys(s.extensiones || {}).forEach((k) => { if (out.extensiones[k] === undefined) out.extensiones[k] = s.extensiones[k]; });
        }
        ["firma", "origen", "folio", "pacienteId", "medico", "caduca"].forEach((k) => { delete out[k]; });
        out.extra = Object.assign({}, (dst && dst.extra) || {}, { integradoDesde: { app: origen.app, version: origen.version || "",
          fecha: window.RAHC.isoLocal(Number.isFinite(ahoraMs) ? ahoraMs : Date.now()), modo: dst ? modo : "nueva" } });
        return { docInput: out, llenados };
      }
      function renderHcImportModo() {
        const pxId = $("imp-hc-px").value;
        const prev = pxId ? hcForPatient(pxId) : null;
        $("imp-hc-modo").innerHTML = !pxId ? "" : prev
          ? `<div class="alert warn" style="margin:0">Este paciente ya tiene la Historia clínica <strong>${esc(prev.folio || "")}</strong> en el Expediente.</div>` +
            `<div><label class="mini-label" for="imp-hc-modo-sel">¿Cómo la guardo?</label><select id="imp-hc-modo-sel">` +
            `<option value="completar">Completar solo lo que falta</option>` +
            `<option value="reemplazar">Reemplazar la del Expediente</option></select></div>` +
            `<div class="muted">«Completar» no cambia lo que ya está: solo llena los apartados vacíos.</div>`
          : `<div class="alert ok" style="margin:0">Se guardará como su Historia clínica (folio nuevo, cifrada en este teléfono).</div>`;
      }
      function renderHcImportSheet(b, pxPref) {
        const llenos = hcApartadosLlenos(b.hc);
        const etq = (id) => (window.RAHC.secciones.find((s) => s.id === id) || {}).etiqueta || id;
        $("imp-hc-aviso").textContent = "Revisa el paciente antes de guardarla. Vence en " + minutosRestantes(b) + " min. Nada se guarda sin tu confirmación.";
        $("imp-hc-body").innerHTML = `<div><strong>${esc(b.origen.nombre)}</strong>${b.origen.version ? " · v" + esc(b.origen.version) : ""} · <span class="badge">${llenos.length} de 11 apartados</span></div>` +
          (llenos.length ? `<div class="muted">${llenos.map((id) => esc(etq(id))).join(" · ")}</div>` : `<div class="muted">Viene sin apartados llenos.</div>`);
        const bp = b.paciente || {};
        const nom = String(bp.nombre || "").trim().toLowerCase();
        const nomPx = (p) => (p.nombres + " " + p.apellidos).trim();
        const porId = bp.pacienteId ? statePacientes.find((p) => p.id === bp.pacienteId) || null : null;
        const porNom = !porId && nom ? statePacientes.filter((p) => nomPx(p).toLowerCase() === nom) : [];
        const pref = pxPref ? statePacientes.find((p) => p.id === pxPref) || null : null;
        const elegido = porId || (porNom.length === 1 ? porNom[0] : null) || pref;
        const sel = $("imp-hc-px");
        sel.innerHTML = "";
        const addOpt = (v, t) => { const o = document.createElement("option"); o.value = v; o.textContent = t; sel.appendChild(o); };
        addOpt("", "Elegir paciente de tu cuenta…");
        statePacientes.forEach((p) => addOpt(p.id, nomPx(p)));
        sel.value = elegido ? elegido.id : "";
        $("imp-hc-match").innerHTML = porId ? `<div class="alert ok">Es el mismo paciente del Expediente: <strong>${esc(nomPx(porId))}</strong>.</div>`
          : porNom.length === 1 ? `<div class="alert ok">Coincide por nombre con <strong>${esc(nomPx(porNom[0]))}</strong>.</div>`
          : pref ? `<div class="alert warn">Confirma que es <strong>${esc(nomPx(pref))}</strong>${bp.iniciales ? " (" + esc(bp.iniciales) + " en la especialidad)" : ""}.</div>`
          : !statePacientes.length ? `<div class="alert warn">Aún no tienes pacientes guardados. Guarda primero su nota o créalo en Pacientes.</div>`
          : `<div class="alert warn">Elige al paciente del Expediente${bp.iniciales ? " (" + esc(bp.iniciales) + " en la especialidad)" : ""}.</div>`;
        renderHcImportModo();
      }
      function openHcImportSheet(b, pxPref) {
        if (!vaultDek) { showToast("Inicia sesión para revisarla."); return false; }
        const r = b ? { ok: true, b } : readHcInbox();
        if (!r.ok) { if (!r.vacio) showToast("La historia clínica pendiente no es válida y se borró: " + r.motivo); renderInboxUi(); return false; }
        impHcBorrador = r.b;
        renderHcImportSheet(r.b, pxPref || activePxId || "");
        $("modal-hc-import").classList.add("open");
        return true;
      }
      /* Después de guardar la nota (o de emitir la receta) de una especialidad: si esa misma dejó la HC, se abre enseguida. */
      function hcEncadenar(app, pxId) {
        const r = readHcInbox();
        if (!r.ok || r.b.origen.app !== app) return false;
        if (r.b.paciente.pacienteId && pxId && r.b.paciente.pacienteId !== pxId) return false;
        setTimeout(() => openHcImportSheet(r.b, pxId), 0);
        return true;
      }
      async function applyHcBorrador(b, pxId, modo) {
        if (!b || !vaultDek) return false;
        const px = statePacientes.find((p) => p.id === pxId);
        if (!px) { showToast("Elige al paciente del Expediente."); return false; }
        const prev = hcForPatient(px.id);
        const m = prev && modo === "reemplazar" ? "reemplazar" : "completar";
        if (prev && m === "reemplazar" && !(await appConfirm("Reemplazar historia clínica", "¿Reemplazar la Historia clínica " + (prev.folio || "") + " del Expediente con la de " + b.origen.nombre + "? La anterior no se podrá recuperar."))) return false;
        const f = hcFusionar(prev, b.hc, m, b.origen, Date.now());
        const cerrar = () => { clearHcInbox(); impHcBorrador = null; $("modal-hc-import").classList.remove("open"); };
        if (prev && m === "completar" && !f.llenados.length) {
          cerrar(); renderInboxUi();
          showToast("La Historia clínica " + (prev.folio || "") + " ya tenía esos apartados: no se cambió nada.");
          return true;
        }
        try {
          const saved = await saveHcRecord(px, f.docInput);
          cerrar();
          activePxId = px.id;
          renderAll();
          showToast("Historia clínica " + saved.folio + (prev ? (m === "reemplazar" ? " reemplazada" : " completada (" + f.llenados.length + (f.llenados.length === 1 ? " apartado)" : " apartados)")) : " guardada") + " desde " + b.origen.nombre + ". Cifrada.");
          return true;
        } catch (e) { showToast(e && e.message ? e.message : "No se pudo guardar la historia clínica."); return false; }
      }
      $("imp-hc-px").addEventListener("change", renderHcImportModo);
      $("btn-imp-hc-close").addEventListener("click", () => { $("modal-hc-import").classList.remove("open"); impHcBorrador = null; renderInboxUi(); });
      $("btn-imp-hc-discard").addEventListener("click", () => {
        clearHcInbox(); impHcBorrador = null;
        $("modal-hc-import").classList.remove("open");
        renderInboxUi();
        showToast("Historia clínica descartada y borrada.");
      });
      $("btn-imp-hc-apply").addEventListener("click", () => {
        if (!impHcBorrador) return;
        const pxId = $("imp-hc-px").value;
        if (!pxId) { showToast("Elige al paciente del Expediente."); return; }
        const sel = $("imp-hc-modo-sel");
        applyHcBorrador(impHcBorrador, pxId, sel ? sel.value : "completar");
      });

      function renderInboxUi() {
        const unlocked = !!vaultDek;''', 1)

# Pruebas: estado de sessionStorage y puente
d.rep('''          notaInbox: (() => { try { return sessionStorage.getItem(NOTA_INBOX_KEY); } catch (_) { return null; } })(),
''', '''          notaInbox: (() => { try { return sessionStorage.getItem(NOTA_INBOX_KEY); } catch (_) { return null; } })(),
          hcInbox: (() => { try { return sessionStorage.getItem(HC_INBOX_KEY); } catch (_) { return null; } })(), impHc: impHcBorrador,
''', 1)
d.rep('''        try { if (s.notaInbox === null || s.notaInbox === undefined) sessionStorage.removeItem(NOTA_INBOX_KEY); else sessionStorage.setItem(NOTA_INBOX_KEY, s.notaInbox); } catch (_) {}
''', '''        try { if (s.notaInbox === null || s.notaInbox === undefined) sessionStorage.removeItem(NOTA_INBOX_KEY); else sessionStorage.setItem(NOTA_INBOX_KEY, s.notaInbox); } catch (_) {}
        try { if (s.hcInbox === null || s.hcInbox === undefined) sessionStorage.removeItem(HC_INBOX_KEY); else sessionStorage.setItem(HC_INBOX_KEY, s.hcInbox); } catch (_) {}
        impHcBorrador = s.impHc || null;
''', 1)
d.rep('''          get "NOTA_INBOX_KEY"() { return NOTA_INBOX_KEY; },''', '''          get "NOTA_INBOX_KEY"() { return NOTA_INBOX_KEY; },
          get "HC_INBOX_KEY"() { return HC_INBOX_KEY; },
          get "HC_INBOX_MAX_BYTES"() { return HC_INBOX_MAX_BYTES; },
          get "validateHcBorrador"() { return validateHcBorrador; },
          get "hcFusionar"() { return hcFusionar; },
          get "hcApartadosLlenos"() { return hcApartadosLlenos; },''', 1)
d.save()

s = Doc("apps/receta/selftest.js")
s.rep("        const passCount = res.filter((x) => x.pass).length;", r'''        t("165. v1.57 Fase D: «ra-hc-borrador» se valida (formato, caducidad, origen, tamaño) y «Completar solo lo que falta» no cambia lo que ya estaba", () => {
          const now = Date.now();
          const src = RAHC.nuevo({ app: "mg", fichaId: "f1", nombre: "Ana Ruiz", iniciales: "AR", edad: 40, sexo: "F", caducaMs: now + 864e5 });
          src.ahf.estado = "positivo"; src.ahf.texto = "Madre con DM2";
          src.app.estado = "positivo"; src.app.texto = "HTA";
          src.estadoSecciones.plan = "positivo"; src.plan.texto = "Plan de la especialidad";
          src.extensiones.mg = { nota: "extensión MG" };
          const env = (o) => JSON.stringify(Object.assign({ formato: "ra-hc-borrador", version: "1.0.0", id: "hcb_prueba01", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(),
            origen: { app: "mg", nombre: "MG Assist", version: "1.22" }, paciente: { pacienteId: "px_hc1", nombre: "Ana Ruiz", iniciales: "AR", edad: 40, sexo: "F" }, hc: src }, o || {}));
          const ok = validateHcBorrador(env(), now);
          const caduco = validateHcBorrador(env({ expira: new Date(now - 1000).toISOString() }), now);
          const tyo = validateHcBorrador(env({ origen: { app: "tyo" } }), now);
          const malo = validateHcBorrador(env({ hc: { formato: "otro" } }), now);
          const grande = validateHcBorrador("x".repeat(HC_INBOX_MAX_BYTES + 1), now);
          if (!ok.ok || caduco.ok || !caduco.caducado || tyo.ok || malo.ok || grande.ok) return false;
          const dst = RAHC.nuevo({ app: "receta", fichaId: "px_hc1", nombre: "Ana Ruiz", iniciales: "AR", edad: 40, sexo: "F", folio: "HC-000007" });
          dst.app.estado = "negado"; dst.app.texto = "Sin antecedentes (Expediente)";
          const comp = hcFusionar(dst, ok.b.hc, "completar", ok.b.origen, now);
          const reem = hcFusionar(dst, ok.b.hc, "reemplazar", ok.b.origen, now);
          const nueva = hcFusionar(null, ok.b.hc, "completar", ok.b.origen, now);
          const c = comp.docInput, r = reem.docInput, n = nueva.docInput;
          return c.app.texto === "Sin antecedentes (Expediente)" && c.ahf.texto === "Madre con DM2" && c.plan.texto === "Plan de la especialidad" && !!c.extensiones.mg &&
            comp.llenados.includes("ahf") && !comp.llenados.includes("app") && r.app.texto === "HTA" && r.id === dst.id && !r.identificacion.nombre &&
            !("firma" in r) && !("caduca" in n) && n.extra.integradoDesde.app === "mg" && n.extra.integradoDesde.modo === "nueva" &&
            hcApartadosLlenos(ok.b.hc).length === 3 && !!document.getElementById("modal-hc-import");
        });

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.56", "Recetario v1.57", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.56";', 'const CACHE_NAME = "receta-assist-v1.57";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.56"', 'version: "v1.57"', 1).replace('"164 pruebas"', '"165 pruebas"', 1)
assert nb != blk and 'v1.57' in nb and '165 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.56'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.56'", "'receta-assist-v1.57'")
e.rep("Recetario v1.56: 65 plantillas", "Recetario v1.57: 65 plantillas", 1)
e.rep("y 164/164 pruebas (Consultorio Lite", "y 165/165 pruebas (Consultorio Lite", 1)
e.rep("/164\\/164 pruebas aprobadas/", "/165\\/165 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.56 | 164 |", "| receta | Recetario | v1.57 | 165 |", 1)
c.rep("viaje redondo con las 15 especialidades [a Psiq, Urg, Geri y Anest solo iniciales;",
      "Historia clínica NOM-004 de la especialidad al Expediente [`ra-hc-borrador` en `sessionStorage[\"ra_v1_receta_hc_inbox\"]`, `#modal-hc-import`: nueva, «Completar solo lo que falta» o «Reemplazar»; fase D] + viaje redondo con las 15 especialidades [a Psiq, Urg, Geri y Anest solo iniciales;", 1)
c.save()
