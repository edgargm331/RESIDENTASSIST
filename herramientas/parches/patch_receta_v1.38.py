# -*- coding: utf-8 -*-
"""Recetario v1.38 · Plan Consultorio, paso 6, fase 1 (docs/PLAN-CONSULTORIO.md): Caja del consultorio.

Un solo cambio: Caja cifrada con la bóveda del Recetario (clave nueva ra_v1_receta_caja, AES-GCM con AAD de sección,
igual que las demás). Autorizada por el médico («tienen todo autorizado», 14 dic 2026).
  - Registrar cobro: monto (MXN), forma de pago (efectivo, tarjeta o transferencia), concepto, detalle corto y paciente
    opcional (se guardan sus iniciales). Sin diagnósticos.
  - Total del día por forma de pago (tarjeta «Caja de hoy» en Inicio y hoja #modal-caja con selector de día).
  - Precio de consulta guardado: se propone al elegir «Consulta».
  - Anular (con confirmación propia, sin borrar: queda en el registro como anulado).
  - Exportar el mes en CSV solo con iniciales.
  - Acceso directo #accion=caja (lista cerrada de 13).
Fuera de alcance: facturación CFDI 4.0 (requiere proveedor PAC y revisión legal) y cobros en línea.
+2 pruebas (144 y 145), tarjeta del Hub, caché receta-assist-v1.38, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_receta_v1.38.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("apps/receta/index.html")
d.rep('<h1>Recetario <span class="spec-pill">v1.37</span></h1>', '<h1>Recetario <span class="spec-pill">v1.38</span></h1>', 1)
d.rep("Autodiagnóstico determinístico (143 pruebas)", "Autodiagnóstico determinístico (145 pruebas)", 1)

# ------------------------------------------------------------------ tarjeta en Inicio
d.rep('''        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-pdf"/></svg> Documentos clínicos</h3>''', '''        <div class="card" id="caja-card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-hist"/></svg> Caja de hoy</h3>
            <span class="badge gold tabular" id="caja-hoy-badge">$0.00</span>
          </div>
          <p class="muted" id="caja-hoy-sub">Sin cobros registrados hoy.</p>
          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-caja-cobro"><svg class="ic"><use href="#i-plus"/></svg> Registrar cobro</button>
            <button type="button" class="btn btn-secondary" id="btn-caja-open"><svg class="ic"><use href="#i-hist"/></svg> Ver caja</button>
          </div>
        </div>

        <div class="card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-pdf"/></svg> Documentos clínicos</h3>''', 1)

# ------------------------------------------------------------------ hoja de la Caja
d.rep('''  <!-- MODAL v1.24: NOTA CLÍNICA SOAP / CONSULTA EXTERNA (NOM-004) -->''', '''  <!-- MODAL v1.38: CAJA DEL CONSULTORIO (Plan Consultorio paso 6, fase 1: cobros cifrados, sin facturación) -->
  <div class="modal-backdrop" id="modal-caja">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="caja-title">
      <div class="modal-head">
        <h3 id="caja-title">Caja del consultorio</h3>
        <button type="button" class="icon-round" id="btn-caja-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="muted">Cobros cifrados con tu PIN, solo en este teléfono. No es una factura: la facturación CFDI 4.0 llegará cuando conectes tu proveedor (PAC) y lo revise el abogado.</p>
      <div class="grid-2">
        <div><label class="mini-label" for="caja-fecha">Día</label><input type="date" id="caja-fecha" /></div>
        <div><label class="mini-label" for="btn-caja-hoy">&nbsp;</label><button type="button" class="btn btn-secondary" id="btn-caja-hoy" style="width:100%">Hoy</button></div>
      </div>
      <div class="kpi-row" id="caja-kpis"></div>
      <details class="hc-acc" id="caja-form-acc">
        <summary><span>Registrar cobro</span><span class="badge gold" id="caja-precio-badge"></span></summary>
        <div class="hc-acc-body" style="display:flex;flex-direction:column;gap:10px">
          <div class="grid-2">
            <div><label class="mini-label" for="caja-concepto">Concepto</label><select id="caja-concepto"><option>Consulta</option><option>Consulta subsecuente</option><option>Procedimiento</option><option>Certificado médico</option><option>Otro</option></select></div>
            <div><label class="mini-label" for="caja-monto">Monto (MXN)</label><input type="number" id="caja-monto" inputmode="decimal" min="0" step="0.01" placeholder="0.00" /></div>
          </div>
          <div class="grid-2">
            <div><label class="mini-label" for="caja-metodo">Forma de pago</label><select id="caja-metodo"><option value="efectivo">Efectivo</option><option value="tarjeta">Tarjeta</option><option value="transferencia">Transferencia</option></select></div>
            <div><label class="mini-label" for="caja-px">Paciente (opcional)</label><select id="caja-px"></select></div>
          </div>
          <input type="text" id="caja-nota" maxlength="80" placeholder="Detalle (opcional, sin diagnósticos)" />
          <button type="button" class="btn btn-primary" id="btn-caja-guardar">Guardar cobro</button>
        </div>
      </details>
      <div class="sec-head"><span class="mini-label" style="margin:0">Movimientos del día</span><span class="badge" id="caja-count">0</span></div>
      <div id="caja-list" style="display:flex;flex-direction:column;gap:8px"></div>
      <details class="hc-acc" id="caja-ajustes-acc">
        <summary><span>Precio de consulta y exportar</span></summary>
        <div class="hc-acc-body" style="display:flex;flex-direction:column;gap:10px">
          <div class="grid-2">
            <div><label class="mini-label" for="caja-precio">Precio de consulta (MXN)</label><input type="number" id="caja-precio" inputmode="decimal" min="0" step="1" placeholder="Ej. 500" /></div>
            <div><label class="mini-label" for="btn-caja-precio">&nbsp;</label><button type="button" class="btn btn-secondary" id="btn-caja-precio" style="width:100%">Guardar precio</button></div>
          </div>
          <button type="button" class="btn btn-secondary" id="btn-caja-csv">Exportar el mes (CSV, solo iniciales)</button>
        </div>
      </details>
      <button type="button" class="btn btn-secondary" id="btn-caja-cerrar">Cerrar</button>
    </div>
  </div>

  <!-- MODAL v1.24: NOTA CLÍNICA SOAP / CONSULTA EXTERNA (NOM-004) -->''', 1)

# ------------------------------------------------------------------ estado y bóveda
d.rep('''      let stateResultados = { nextFolio: 1, items: [] }; // v1.27 · ra_v1_receta_resultados (cifrada)''',
      '''      let stateResultados = { nextFolio: 1, items: [] }; // v1.27 · ra_v1_receta_resultados (cifrada)
      let stateCaja = { ajustes: { precioConsulta: 0 }, items: [] }; // v1.38 · ra_v1_receta_caja (cifrada)''', 1)
d.rep('''RK("consent"), RK("resultados")];''', '''RK("consent"), RK("resultados"), RK("caja")];''', 1)
d.rep('''        const resRaw = await decryptSection("resultados", localStorage.getItem(RK("resultados")), dek, meta.vaultId, { nextFolio: 1, items: [] });''',
      '''        const resRaw = await decryptSection("resultados", localStorage.getItem(RK("resultados")), dek, meta.vaultId, { nextFolio: 1, items: [] });
        const cajaRaw = await decryptSection("caja", localStorage.getItem(RK("caja")), dek, meta.vaultId, { ajustes: { precioConsulta: 0 }, items: [] });''', 1)
d.rep('''        stateResultados = normalizeDocState(resRaw);''', '''        stateResultados = normalizeDocState(resRaw);
        stateCaja = normalizeCaja(cajaRaw);''', 1)
d.rep('''stateResultados = { nextFolio: 1, items: [] }; expPxId = null;''', '''stateResultados = { nextFolio: 1, items: [] }; stateCaja = { ajustes: { precioConsulta: 0 }, items: [] }; expPxId = null;''', 1)
d.rep('''resultados: stateResultados, expPxId: expPxId,''', '''resultados: stateResultados, caja: stateCaja, expPxId: expPxId,''', 1)
d.rep('''stateResultados = normalizeDocState(s.resultados);''', '''stateResultados = normalizeDocState(s.resultados); stateCaja = normalizeCaja(s.caja);''', 1)

# ------------------------------------------------------------------ acción directa
d.rep('''        hc: "Historia clínica", consentimiento: "Consentimiento informado"
      };''', '''        hc: "Historia clínica", consentimiento: "Consentimiento informado", caja: "Caja del consultorio"
      };''', 1)
d.rep('''          case "consentimiento": openConsent(null, null); break;''', '''          case "consentimiento": openConsent(null, null); break;
          case "caja": openCaja(); break;''', 1)

# la acción directa espera a que se anote el código de recuperación (alta de cuenta desde un acceso directo)
d.rep('''          if (unlocked) { const a = accionHashPending; accionHashPending = ""; setTimeout(() => runAccionHash(a), 0); }''', '''          if (unlocked && !$("modal-recovery").classList.contains("open")) {
            const a = accionHashPending; accionHashPending = "";
            /* v1.38 · si al correr ya se abrió el código de recuperación (alta de cuenta), la acción espera a que se anote */
            setTimeout(() => { if ($("modal-recovery").classList.contains("open")) { accionHashPending = a; return; } runAccionHash(a); }, 0);
          }''', 1)
d.rep('''          $("rec-confirm-4").value = "";
        }
        $("modal-recovery").classList.remove("open");
      }''', '''          $("rec-confirm-4").value = "";
        }
        $("modal-recovery").classList.remove("open");
        if (accionHashPending) renderInboxUi(); /* v1.38 · la acción directa (#accion=) corre al terminar el alta */
      }''', 1)

d.rep('''    /* v1.37 · Plan Consultorio paso 3: ficha del paciente con alergias y medicamentos activos arriba */''', '''    /* v1.38 · la confirmación propia (#modal-confirm) siempre queda encima de la hoja que la abrió (p. ej. «Anular cobro») */
    #modal-confirm.modal-backdrop { z-index: 95; }
    /* v1.37 · Plan Consultorio paso 3: ficha del paciente con alergias y medicamentos activos arriba */''', 1)

# cuenta nueva: resultados y caja también arrancan vacíos (una sección de otra bóveda no se descifra con la llave nueva)
d.rep('''        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, encHc, encConsent, pinTok = null;''', '''        let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, encNotas, encHc, encConsent, encRes, encCaja, pinTok = null;''', 1)
d.rep('''          encConsent = await encryptSection("consent", { nextFolio: 1, items: [] }, dek, vId);''', '''          encConsent = await encryptSection("consent", { nextFolio: 1, items: [] }, dek, vId);
          /* v1.38 · cuenta nueva = secciones nuevas: resultados y caja también arrancan vacíos (una sección de una bóveda anterior no se descifra con la llave nueva) */
          encRes = await encryptSection("resultados", { nextFolio: 1, items: [] }, dek, vId);
          encCaja = await encryptSection("caja", { ajustes: { precioConsulta: 0 }, items: [] }, dek, vId);''', 1)
d.rep('''          safeSet(RK("consent"), encConsent);''', '''          safeSet(RK("consent"), encConsent);
          safeSet(RK("resultados"), encRes);
          safeSet(RK("caja"), encCaja);''', 1)

# ------------------------------------------------------------------ funciones
d.rep('''      /* v1.37 · Medicamentos activos''', '''      /* v1.38 · Plan Consultorio paso 6 (fase 1): Caja del consultorio cifrada en ra_v1_receta_caja.
         No es facturación (CFDI 4.0 requiere proveedor PAC y revisión legal). Los cobros se anulan, nunca se borran. */
      const CAJA_METODOS = { efectivo: "Efectivo", tarjeta: "Tarjeta", transferencia: "Transferencia" };
      let cajaFecha = "";
      function cajaHoy() {
        const d = new Date();
        return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
      }
      function cajaRed(n) { return Math.round(Number(n) * 100) / 100; }
      function normalizeCaja(raw) {
        const r = raw && typeof raw === "object" ? raw : {};
        const aj = r.ajustes && typeof r.ajustes === "object" ? r.ajustes : {};
        const items = (Array.isArray(r.items) ? r.items : [])
          .filter((x) => x && typeof x === "object" && Number(x.monto) > 0 && /^\\d{4}-\\d{2}-\\d{2}$/.test(String(x.fecha || "")))
          .slice(0, 5000)
          .map((x) => ({
            id: String(x.id || ""), fecha: String(x.fecha), hora: String(x.hora || "").slice(0, 5), monto: cajaRed(x.monto),
            metodo: Object.prototype.hasOwnProperty.call(CAJA_METODOS, x.metodo) ? x.metodo : "efectivo",
            concepto: String(x.concepto || "Consulta").slice(0, 60), nota: String(x.nota || "").slice(0, 80),
            pacienteId: String(x.pacienteId || ""), pacienteIni: String(x.pacienteIni || "").slice(0, 12),
            estado: x.estado === "anulado" ? "anulado" : "registrado", motivo: String(x.motivo || "").slice(0, 120)
          }));
        return { ajustes: { precioConsulta: Math.max(0, cajaRed(Number(aj.precioConsulta) || 0)) }, items };
      }
      function cajaResumen(items, fecha) {
        const out = { total: 0, n: 0, anulados: 0, porMetodo: { efectivo: 0, tarjeta: 0, transferencia: 0 } };
        (items || []).forEach((x) => {
          if (!x || x.fecha !== fecha) return;
          if (x.estado === "anulado") { out.anulados++; return; }
          out.n++;
          out.total = cajaRed(out.total + Number(x.monto));
          if (Object.prototype.hasOwnProperty.call(out.porMetodo, x.metodo)) out.porMetodo[x.metodo] = cajaRed(out.porMetodo[x.metodo] + Number(x.monto));
        });
        return out;
      }
      function cajaCsv(items, mes) {
        const q = (v) => '"' + String(v === null || v === undefined ? "" : v).replace(/"/g, '""') + '"';
        const rows = [["fecha", "hora", "concepto", "forma_de_pago", "monto_mxn", "paciente_iniciales", "estado"].join(",")];
        (items || []).filter((x) => x && String(x.fecha).slice(0, 7) === mes)
          .sort((a, b) => (a.fecha + a.hora).localeCompare(b.fecha + b.hora))
          .forEach((x) => rows.push([q(x.fecha), q(x.hora), q(x.concepto), q(CAJA_METODOS[x.metodo] || x.metodo), q(Number(x.monto).toFixed(2)), q(x.pacienteIni || ""), q(x.estado)].join(",")));
        return rows.join("\\n");
      }
      function fmtMxn(n) { return "$" + Number(n || 0).toLocaleString("es-MX", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
      function pxIniciales(px) {
        if (!px) return "";
        const ini = px.identificacion && px.identificacion.iniciales;
        if (ini) return String(ini).slice(0, 12);
        return ((px.nombres || "") + " " + (px.apellidos || "")).trim().split(/\\s+/).filter(Boolean).map((w) => w.charAt(0).toUpperCase() + ".").join("").slice(0, 12);
      }
      function renderCajaCard() {
        if (!$("caja-card")) return;
        const r = cajaResumen(stateCaja.items, cajaHoy());
        $("caja-hoy-badge").textContent = fmtMxn(r.total);
        $("caja-hoy-sub").textContent = r.n
          ? r.n + (r.n === 1 ? " cobro" : " cobros") + " hoy · Efectivo " + fmtMxn(r.porMetodo.efectivo) + " · Tarjeta " + fmtMxn(r.porMetodo.tarjeta) + " · Transferencia " + fmtMxn(r.porMetodo.transferencia)
          : "Sin cobros registrados hoy.";
      }
      function renderCaja() {
        const f = /^\\d{4}-\\d{2}-\\d{2}$/.test(cajaFecha) ? cajaFecha : cajaHoy();
        $("caja-fecha").value = f;
        const r = cajaResumen(stateCaja.items, f);
        $("caja-kpis").innerHTML =
          `<div class="kpi"><div class="v tabular">${esc(fmtMxn(r.total))}</div><div class="l">Total del día</div></div>` +
          `<div class="kpi"><div class="v tabular">${r.n}</div><div class="l">Cobros${r.anulados ? " · " + r.anulados + " anulado(s)" : ""}</div></div>` +
          `<div class="kpi"><div class="v tabular">${esc(fmtMxn(r.porMetodo.efectivo))}</div><div class="l">Efectivo · Tarjeta ${esc(fmtMxn(r.porMetodo.tarjeta))} · Transf. ${esc(fmtMxn(r.porMetodo.transferencia))}</div></div>`;
        $("caja-precio-badge").textContent = stateCaja.ajustes.precioConsulta ? "Consulta " + fmtMxn(stateCaja.ajustes.precioConsulta) : "";
        $("caja-precio").value = stateCaja.ajustes.precioConsulta ? String(stateCaja.ajustes.precioConsulta) : "";
        const sel = $("caja-px"), prevPx = sel.value;
        sel.innerHTML = "";
        const o0 = document.createElement("option"); o0.value = ""; o0.textContent = "Sin paciente"; sel.appendChild(o0);
        statePacientes.forEach((p) => { const o = document.createElement("option"); o.value = p.id; o.textContent = (p.nombres + " " + p.apellidos).trim(); sel.appendChild(o); });
        sel.value = statePacientes.some((p) => p.id === prevPx) ? prevPx : "";
        const delDia = stateCaja.items.filter((x) => x.fecha === f).sort((a, b) => b.hora.localeCompare(a.hora));
        $("caja-count").textContent = String(delDia.length);
        const host = $("caja-list");
        host.innerHTML = "";
        if (!delDia.length) { host.innerHTML = '<p class="muted">Sin movimientos este día.</p>'; return; }
        delDia.forEach((x) => {
          const el = document.createElement("div");
          el.className = "list-item";
          const anulado = x.estado === "anulado";
          el.innerHTML =
            `<div class="sec-head"><strong>${esc(x.hora || "--:--")} · ${esc(x.concepto)}</strong><span class="badge ${anulado ? "danger" : "ok"}">${anulado ? "Anulado" : esc(fmtMxn(x.monto))}</span></div>` +
            `<div class="muted">${esc(CAJA_METODOS[x.metodo] || x.metodo)}${anulado ? " · " + esc(fmtMxn(x.monto)) : ""}${x.pacienteIni ? " · " + esc(x.pacienteIni) : ""}${x.nota ? " · " + esc(x.nota) : ""}${anulado && x.motivo ? " · " + esc(x.motivo) : ""}</div>` +
            (anulado ? "" : `<div class="btn-row"><button type="button" class="btn btn-secondary btn-sm" data-caja-anular="${esc(x.id)}">Anular</button></div>`);
          host.appendChild(el);
        });
      }
      function openCaja() {
        if (!vaultDek) { showToast("Inicia sesión primero."); setTab("inicio"); return; }
        cajaFecha = cajaHoy();
        renderCaja();
        const c = $("caja-concepto").value;
        if (stateCaja.ajustes.precioConsulta && !$("caja-monto").value && /^Consulta/.test(c)) $("caja-monto").value = String(stateCaja.ajustes.precioConsulta);
        $("caja-form-acc").open = true;
        $("modal-caja").classList.add("open");
      }
      async function guardarCobro() {
        if (!vaultDek) { showToast("Inicia sesión primero."); return; }
        const monto = cajaRed($("caja-monto").value);
        if (!(monto > 0) || monto > 1000000) { showToast("Escribe un monto válido."); try { $("caja-monto").focus(); } catch (_) {} return; }
        const px = statePacientes.find((p) => p.id === $("caja-px").value) || null;
        const ahora = new Date();
        const f = /^\\d{4}-\\d{2}-\\d{2}$/.test($("caja-fecha").value) ? $("caja-fecha").value : cajaHoy();
        const item = {
          id: "cj_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), fecha: f,
          hora: String(ahora.getHours()).padStart(2, "0") + ":" + String(ahora.getMinutes()).padStart(2, "0"),
          monto, metodo: $("caja-metodo").value, concepto: $("caja-concepto").value, nota: $("caja-nota").value.trim().slice(0, 80),
          pacienteId: px ? px.id : "", pacienteIni: px ? pxIniciales(px) : "", estado: "registrado", motivo: ""
        };
        const next = normalizeCaja({ ajustes: stateCaja.ajustes, items: [item].concat(stateCaja.items) });
        try { await persistSection("caja", next); } catch (e) { showToast(e && e.message ? e.message : "No se pudo guardar el cobro."); return; }
        stateCaja = next;
        $("caja-monto").value = ""; $("caja-nota").value = "";
        renderCaja(); renderCajaCard();
        showToast("Cobro guardado: " + fmtMxn(monto) + ".");
      }
      async function anularCobro(id) {
        const it = stateCaja.items.find((x) => x.id === id && x.estado !== "anulado");
        if (!it) return;
        const ok = await appConfirm("Anular cobro", "El cobro de " + fmtMxn(it.monto) + " queda en el registro como anulado (no se borra). ¿Continuar?");
        if (!ok) return;
        const next = normalizeCaja({ ajustes: stateCaja.ajustes, items: stateCaja.items.map((x) => (x.id === id ? Object.assign({}, x, { estado: "anulado", motivo: "Anulado " + cajaHoy() }) : x)) });
        try { await persistSection("caja", next); } catch (e) { showToast(e && e.message ? e.message : "No se pudo anular."); return; }
        stateCaja = next;
        renderCaja(); renderCajaCard();
        showToast("Cobro anulado.");
      }
      async function guardarPrecioConsulta() {
        const v = cajaRed($("caja-precio").value || 0);
        if (!(v >= 0) || v > 1000000) { showToast("Escribe un precio válido."); return; }
        const next = normalizeCaja({ ajustes: { precioConsulta: v }, items: stateCaja.items });
        try { await persistSection("caja", next); } catch (e) { showToast(e && e.message ? e.message : "No se pudo guardar el precio."); return; }
        stateCaja = next;
        renderCaja();
        showToast(v ? "Precio de consulta: " + fmtMxn(v) + "." : "Precio de consulta borrado.");
      }
      function exportarCajaCsv() {
        const f = /^\\d{4}-\\d{2}-\\d{2}$/.test($("caja-fecha").value) ? $("caja-fecha").value : cajaHoy();
        const mes = f.slice(0, 7);
        const csv = cajaCsv(stateCaja.items, mes);
        const blob = new Blob(["\\ufeff" + csv], { type: "text/csv;charset=utf-8" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url; a.download = "caja-" + mes + ".csv";
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
        showToast("Caja de " + mes + " exportada (solo iniciales).");
      }

      /* v1.37 · Medicamentos activos''', 1)

# refresco de la tarjeta con cada renderAll
d.rep('''        if ($("modal-expediente") && $("modal-expediente").classList.contains("open")) renderExpediente();''',
      '''        if ($("modal-expediente") && $("modal-expediente").classList.contains("open")) renderExpediente();
        if (vaultDek) renderCajaCard(); /* v1.38 · Caja de hoy */''', 1)

# eventos
d.rep('''      $("btn-ag-open").addEventListener("click", openAgenda);''', '''      $("btn-ag-open").addEventListener("click", openAgenda);
      /* v1.38 · Caja del consultorio */
      $("btn-caja-cobro").addEventListener("click", openCaja);
      $("btn-caja-open").addEventListener("click", () => { openCaja(); $("caja-form-acc").open = false; });
      $("btn-caja-close").addEventListener("click", () => $("modal-caja").classList.remove("open"));
      $("btn-caja-cerrar").addEventListener("click", () => $("modal-caja").classList.remove("open"));
      $("btn-caja-guardar").addEventListener("click", guardarCobro);
      $("btn-caja-precio").addEventListener("click", guardarPrecioConsulta);
      $("btn-caja-csv").addEventListener("click", exportarCajaCsv);
      $("btn-caja-hoy").addEventListener("click", () => { cajaFecha = cajaHoy(); renderCaja(); });
      $("caja-fecha").addEventListener("change", () => { cajaFecha = $("caja-fecha").value; renderCaja(); });
      $("caja-concepto").addEventListener("change", () => {
        if (stateCaja.ajustes.precioConsulta && /^Consulta/.test($("caja-concepto").value) && !$("caja-monto").value) $("caja-monto").value = String(stateCaja.ajustes.precioConsulta);
      });
      $("caja-list").addEventListener("click", (e) => {
        const b = e.target.closest && e.target.closest("[data-caja-anular]");
        if (b) anularCobro(b.dataset.cajaAnular);
      });''', 1)

d.rep('          get "medsActivosPx"() { return medsActivosPx; },', '''          get "medsActivosPx"() { return medsActivosPx; },
          get "stateCaja"() { return stateCaja; }, set "stateCaja"(v) { stateCaja = v; },
          get "normalizeCaja"() { return normalizeCaja; },
          get "cajaResumen"() { return cajaResumen; },
          get "cajaCsv"() { return cajaCsv; },
          get "openCaja"() { return openCaja; },''', 1)
d.save()

# ------------------------------------------------------------------ autodiagnóstico
s = Doc("apps/receta/selftest.js")
s.rep('(lista cerrada de 12, sin datos en la URL)', '(lista cerrada de 13, sin datos en la URL)', 1)
s.rep('const lista = ids.length === 12 && ["receta", "estudios", "cita", "agenda", "nota", "informe", "referencia", "paciente", "pacientes", "expediente", "hc", "consentimiento"]',
      'const lista = ids.length === 13 && ["receta", "estudios", "cita", "agenda", "nota", "informe", "referencia", "paciente", "pacientes", "expediente", "hc", "consentimiento", "caja"]', 1)
s.rep("        const passCount = res.filter((x) => x.pass).length;", '''        t("144. v1.38 Caja: total del día por forma de pago sin contar anulados; CSV del mes solo con iniciales; datos inválidos fuera", () => {
          const items = [
            { id: "a", fecha: "2026-12-14", hora: "10:00", monto: 500, metodo: "efectivo", concepto: "Consulta", pacienteIni: "J.P.", estado: "registrado" },
            { id: "b", fecha: "2026-12-14", hora: "11:00", monto: 800.5, metodo: "tarjeta", concepto: "Procedimiento", pacienteIni: "", estado: "registrado" },
            { id: "c", fecha: "2026-12-14", hora: "12:00", monto: 300, metodo: "transferencia", concepto: "Consulta", estado: "anulado" },
            { id: "d", fecha: "2026-12-13", hora: "09:00", monto: 999, metodo: "efectivo", concepto: "Consulta", estado: "registrado" }
          ];
          const r = cajaResumen(items, "2026-12-14");
          const csv = cajaCsv(items, "2026-12");
          const norm = normalizeCaja({ ajustes: { precioConsulta: "650" }, items: items.concat([{ fecha: "mal", monto: 5 }, { fecha: "2026-12-14", monto: -3 }]) });
          return r.total === 1300.5 && r.n === 2 && r.porMetodo.efectivo === 500 && r.porMetodo.tarjeta === 800.5 && r.porMetodo.transferencia === 0 && r.anulados === 1 &&
            csv.split("\\n").length === 5 && /J\\.P\\./.test(csv) && /anulado/.test(csv) && /"800\\.50"/.test(csv) &&
            norm.ajustes.precioConsulta === 650 && norm.items.length === 4;
        });

        t("145. v1.38 Caja cifrada en la bóveda: ra_v1_receta_caja en la lista de claves, acción #accion=caja y hoja #modal-caja", () =>
          vaultKeyList().includes(RK("caja")) && parseAccionHash("#accion=caja") === "caja" && RX_ACCIONES.caja === "Caja del consultorio" &&
          !!document.getElementById("modal-caja") && !!document.getElementById("caja-card") && typeof openCaja === "function");

        const passCount = res.filter((x) => x.pass).length;''', 1)
s.save()

w = Doc("apps/receta/sw.js")
w.rep("Recetario v1.37", "Recetario v1.38", 1)
w.rep('const CACHE_NAME = "receta-assist-v1.37";', 'const CACHE_NAME = "receta-assist-v1.38";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('appName: "Recetario",')
j = h.txt.index('\n        {\n          id:', i)
blk = h.txt[i:j]
nb = blk.replace('version: "v1.37"', 'version: "v1.38"', 1).replace('"143 pruebas"', '"145 pruebas"', 1)
assert nb != blk and 'v1.38' in nb and '145 pruebas' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
assert e.txt.count("'receta-assist-v1.37'") >= 1
e.txt = e.txt.replace("'receta-assist-v1.37'", "'receta-assist-v1.38'")
e.rep("Recetario v1.37: 65 plantillas", "Recetario v1.38: 65 plantillas", 1)
e.rep("y 143/143 pruebas (Consultorio Lite", "y 145/145 pruebas (Consultorio Lite", 1)
e.rep("/143\\/143 pruebas aprobadas/", "/145\\/145 pruebas aprobadas/", 1)
e.save()

c = Doc("CLAUDE.md")
c.rep("| receta | Recetario | v1.37 | 143 |", "| receta | Recetario | v1.38 | 145 |", 1)
c.rep("ficha del paciente con alergias y medicamentos activos arriba [`medsActivosPx`: recetas emitidas vigentes por duración] +",
      "ficha del paciente con alergias y medicamentos activos arriba [`medsActivosPx`: recetas emitidas vigentes por duración] + Caja del consultorio cifrada en `ra_v1_receta_caja` [cobros del día por forma de pago, precio de consulta, anular sin borrar, CSV del mes solo con iniciales; sin CFDI] +", 1)
c.save()
