# -*- coding: utf-8 -*-
"""Parche Recetario v1.27 -> v1.28:
- NOTA_APPS ampliado a las 15 especialidades (agrega UCI Assist y TyO Assist a las 13 de BORR_APPS).
- Modal #modal-nota-import para seleccionar paciente existente o crear paciente nuevo con clic explicito.
- Contexto notaImportCtx / notaVolverCtx ("Volver a <App>") al emitir una nota importada.
- 3 pruebas nuevas (125..127), SW receta-assist-v1.28.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HTML = ROOT / "apps" / "receta" / "index.html"
SW = ROOT / "apps" / "receta" / "sw.js"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise RuntimeError(f"[{label}] esperaba 1 coincidencia, encontre {n}")
    return text.replace(old, new, 1)


def main() -> None:
    src = HTML.read_text(encoding="utf-8")
    sw = SW.read_text(encoding="utf-8")

    if 'const VERSION = "1.28";' in src:
        print("Recetario ya esta en v1.28")
        return

    # 1. Version strings y contador de pruebas
    src = replace_once(
        src,
        "    /* Recetario v1.27 · Expediente clínico completo",
        "    /* Recetario v1.28 · Expediente clínico completo",
        "css-banner",
    )
    src = replace_once(
        src,
        '<h1>Recetario <span class="spec-pill">v1.27</span></h1>',
        '<h1>Recetario <span class="spec-pill">v1.28</span></h1>',
        "header-pill",
    )
    src = replace_once(
        src,
        "<h3>Autodiagnóstico determinístico (124 pruebas)</h3>",
        "<h3>Autodiagnóstico determinístico (127 pruebas)</h3>",
        "selftest-h3",
    )
    src = replace_once(
        src,
        '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (124)</button>',
        '<svg class="ic gold"><use href="#i-check"/></svg> Ejecutar pruebas (127)</button>',
        "selftest-btn",
    )
    src = replace_once(src, '      const VERSION = "1.27";', '      const VERSION = "1.28";', "js-version")

    # 2. Modal HTML #modal-nota-import
    anchor_modal = """  <!-- MODAL IMPORTAR RECETA DE UNA ESPECIALIDAD (v1.5) -->"""
    modal_nota_html = r"""  <!-- MODAL IMPORTAR NOTA CLÍNICA DE UNA ESPECIALIDAD (v1.28) -->
  <div class="modal-backdrop" id="modal-nota-import">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="imp-nota-title">
      <div class="modal-head">
        <h3 id="imp-nota-title">Nota clínica desde especialidad</h3>
        <button type="button" class="icon-round" id="btn-imp-nota-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div class="alert warn" id="imp-nota-aviso"></div>
      <div class="card-2" id="imp-nota-body" style="display:flex;flex-direction:column;gap:4px"></div>
      <div id="imp-nota-match"></div>
      <div><label class="mini-label" for="imp-nota-px">Paciente de tu cuenta *</label><select id="imp-nota-px"></select></div>
      <div class="hidden" id="imp-nota-new-wrap" style="display:flex;flex-direction:column;gap:8px;padding:10px;border-radius:12px;border:1px solid var(--line)">
        <span class="mini-label">Datos para crear paciente nuevo</span>
        <div class="grid-2">
          <div><label class="mini-label" for="imp-nota-new-nom">Nombres *</label><input type="text" id="imp-nota-new-nom" maxlength="80" placeholder="Nombre(s)" /></div>
          <div><label class="mini-label" for="imp-nota-new-ape">Apellidos</label><input type="text" id="imp-nota-new-ape" maxlength="80" placeholder="Apellidos" /></div>
        </div>
        <div class="grid-2">
          <div><label class="mini-label" for="imp-nota-new-edad">Edad (años)</label><input type="number" id="imp-nota-new-edad" min="0" max="120" placeholder="Ej. 45" /></div>
          <div><label class="mini-label" for="imp-nota-new-sexo">Sexo</label><select id="imp-nota-new-sexo"><option value="">Sin especificar</option><option value="F">Femenino (F)</option><option value="M">Masculino (M)</option></select></div>
        </div>
      </div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-imp-nota-apply"><svg class="ic"><use href="#i-check"/></svg> Abrir en Nota SOAP</button>
        <button type="button" class="btn btn-secondary" id="btn-imp-nota-discard">Descartar</button>
      </div>
    </div>
  </div>

"""
    src = replace_once(src, anchor_modal, modal_nota_html + anchor_modal, "modal-nota-import-html")

    # 3. NOTA_APPS (15 especialidades)
    old_borr = '      const BORR_APPS = { mg: "MG Assist", cx: "Cx Assist", gyo: "GyO Assist", mi: "MI Assist", pedi: "Pedi Assist", orl: "ORL Assist", oftalmo: "Oftalmo Assist", radio: "Radio Assist", psiq: "Psiq Assist", urg: "Urg Assist", geri: "Geri Assist", anest: "Anest Assist", derma: "Derma Assist" };'
    new_borr = old_borr + '\n      const NOTA_APPS = Object.assign({}, BORR_APPS, { uci: "UCI Assist", tyo: "TyO Assist" });'
    src = replace_once(src, old_borr, new_borr, "nota-apps")

    # 4. Variables RAM de estado de importacion de nota
    old_vars = '      let pendingRxPre = null; // v1.5 · precarga del medicamento que se completa'
    new_vars = old_vars + '\n      let impNotaBorrador = null; // v1.28 · borrador de nota mostrado en modal\n      let notaImportCtx = null; // v1.28 · origen mientras se revisa la nota\n      let notaVolverCtx = null; // v1.28 · app a la que volver tras emitir nota'
    src = replace_once(src, old_vars, new_vars, "ram-vars")

    # 5. lockVault limpia estado y modal de nota importada
    old_lock = """        rxImportCtx = null; volverCtx = null; impBorrador = null; rxEditIdx = null; pendingRxPre = null;
        ["modal-importar", "modal-free-med", "modal-tpl", "modal-tpl-save"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });"""
    new_lock = """        rxImportCtx = null; volverCtx = null; impBorrador = null; impNotaBorrador = null; notaImportCtx = null; notaVolverCtx = null; rxEditIdx = null; pendingRxPre = null;
        ["modal-importar", "modal-nota-import", "modal-free-med", "modal-tpl", "modal-tpl-save"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });"""
    src = replace_once(src, old_lock, new_lock, "lockVault")

    # 6. validateNotaBorrador usa NOTA_APPS
    old_val_nota = '          if (typeof og.app !== "string" || !Object.prototype.hasOwnProperty.call(BORR_APPS, og.app)) return fail("App de origen no reconocida.");'
    # Solo la primera ocurrencia (en validateNotaBorrador; validateBorrador esta en ~7303)
    idx_nota_val = src.find("function validateNotaBorrador")
    idx_rx_val = src.find("function validateBorrador")
    if idx_nota_val < 0 or idx_rx_val < 0 or idx_nota_val >= idx_rx_val:
        raise RuntimeError("Orden inesperado de validateNotaBorrador / validateBorrador")
    chunk = src[idx_nota_val:idx_rx_val]
    chunk2 = replace_once(
        chunk,
        old_val_nota,
        '          if (typeof og.app !== "string" || !Object.prototype.hasOwnProperty.call(NOTA_APPS, og.app)) return fail("App de origen no reconocida.");',
        "validateNotaBorrador-NOTA_APPS",
    )
    src = src[:idx_nota_val] + chunk2 + src[idx_rx_val:]

    # 7. handleEmitNota registra notaVolverCtx
    old_emit_nota = """          await saveAndEmitDoc("notas", rec);
          doc.save(rec.folio + ".pdf");
          $("modal-nota").classList.remove("open");
          activePxId = px.id;"""
    new_emit_nota = """          await saveAndEmitDoc("notas", rec);
          doc.save(rec.folio + ".pdf");
          $("modal-nota").classList.remove("open");
          if (notaImportCtx && notaImportCtx.app) {
            notaVolverCtx = { app: notaImportCtx.app };
            notaImportCtx = null;
          }
          activePxId = px.id;"""
    src = replace_once(src, old_emit_nota, new_emit_nota, "handleEmitNota")

    # 8. volverUrl usa NOTA_APPS
    old_volver = '      function volverUrl(id) { return typeof id === "string" && Object.prototype.hasOwnProperty.call(BORR_APPS, id) ? "../" + id + "/" : null; }'
    new_volver = '      function volverUrl(id) { return typeof id === "string" && Object.prototype.hasOwnProperty.call(NOTA_APPS, id) ? "../" + id + "/" : null; }'
    src = replace_once(src, old_volver, new_volver, "volverUrl")

    # 9. applyNotaBorrador, openNotaImportSheet e inboxSweep
    old_apply_block = r"""      function applyNotaBorrador(nb) {
        if (!nb || !vaultDek) return false;
        if (!statePacientes.length) { showToast("Crea primero al paciente en Pacientes para guardar su nota."); return false; }
        const nom = String((nb.paciente && nb.paciente.nombre) || "").trim().toLowerCase();
        const match = nom ? statePacientes.find((p) => (p.nombres + " " + p.apellidos).trim().toLowerCase() === nom) : null;
        const pxId = match ? match.id : (activePxId && statePacientes.some((p) => p.id === activePxId) ? activePxId : statePacientes[0].id);
        activePxId = pxId;
        clearNotaInbox();
        const n = nb.nota || {};
        openNota({
          paciente: { id: pxId },
          tipo: n.tipo || "Consulta externa",
          signos: n.signos || {},
          motivo: n.motivo || "",
          subjetivo: n.subjetivo || "",
          exploracion: n.exploracion || "",
          diagnostico: n.diagnostico || "",
          cie10: n.cie10 || "",
          plan: n.plan || "",
          pronostico: n.pronostico || ""
        }, pxId);
        renderInboxUi();
        showToast("Nota clínica importada desde " + (BORR_APPS[nb.origen.app] || "app origen") + ". Revisa y emite.");
        return true;
      }
      function clearInbox() { try { sessionStorage.removeItem(INBOX_KEY); } catch (_) {} }
      function readInbox() {
        let raw = null;
        try { raw = sessionStorage.getItem(INBOX_KEY); } catch (_) { return { ok: false, vacio: true }; }
        if (!raw) return { ok: false, vacio: true };
        const v = validateBorrador(raw, Date.now());
        if (!v.ok) { clearInbox(); return { ok: false, motivo: v.motivo, caducado: !!v.caducado }; }
        return { ok: true, b: v.b };
      }
      function inboxSweep() {
        let raw = null;
        try { raw = sessionStorage.getItem(INBOX_KEY); } catch (_) {}
        if (!raw) return;
        const rd = readInbox();
        if (!rd.ok) {
          impBorrador = null;
          $("modal-importar").classList.remove("open");
          showToast("El borrador de receta caducó y se borró.");
          renderInboxUi();
        }
      }"""

    new_apply_block = r"""      function renderNotaImportSheet(nb) {
        if (!nb) return;
        const appName = NOTA_APPS[nb.origen.app] || nb.origen.nombre || nb.origen.app;
        const n = nb.nota || {};
        const sg = n.signos || {};
        const vitals = [["TA", sg.ta], ["FC", sg.fc], ["FR", sg.fr], ["Temp", sg.temp], ["SpO₂", sg.sat], ["Glucosa", sg.glu], ["Peso", sg.peso], ["Talla", sg.talla]]
          .filter((x) => x[1]).map((x) => x[0] + " " + x[1]).join(" · ");
        $("imp-nota-aviso").textContent = "Revisa el paciente y los datos antes de abrir la Nota SOAP. Vence en " + minutosRestantes(nb) + " min.";
        const preview = (n.subjetivo || n.exploracion || n.plan || "").replace(/\s+/g, " ").trim().slice(0, 180);
        $("imp-nota-body").innerHTML =
          `<div><strong>${esc(appName)}</strong>${nb.origen.version ? " · v" + esc(nb.origen.version) : ""} · <span class="badge">${esc(n.tipo || "Consulta externa")}</span></div>` +
          (n.diagnostico ? `<div class="muted"><strong>Dx:</strong> ${esc(n.diagnostico)}${n.cie10 ? " (" + esc(n.cie10) + ")" : ""}</div>` : "") +
          (vitals ? `<div class="muted"><strong>Signos:</strong> ${esc(vitals)}</div>` : "") +
          (preview ? `<div class="muted">${esc(preview)}${preview.length >= 180 ? "…" : ""}</div>` : "");
        const bp = nb.paciente || {};
        const nom = String(bp.nombre || "").trim().toLowerCase();
        const matches = nom ? statePacientes.filter((p) => (p.nombres + " " + p.apellidos).trim().toLowerCase() === nom) : [];
        const sel = $("imp-nota-px");
        sel.innerHTML = "";
        const addOpt = (v, t) => { const o = document.createElement("option"); o.value = v; o.textContent = t; sel.appendChild(o); };
        if (statePacientes.length) {
          addOpt("", "Elegir paciente de tu cuenta…");
          statePacientes.forEach((p) => addOpt(p.id, (p.nombres + " " + p.apellidos).trim()));
        }
        addOpt("__nuevo__", "+ Crear paciente nuevo con estos datos");
        if (matches.length === 1) {
          sel.value = matches[0].id;
        } else if (!statePacientes.length || (nom && matches.length === 0)) {
          sel.value = "__nuevo__";
        } else if (activePxId && statePacientes.some((p) => p.id === activePxId)) {
          sel.value = activePxId;
        } else {
          sel.value = statePacientes[0].id;
        }
        const pre = precargaPaciente({ nombre: bp.nombre || "", edad: bp.edad || null, sexo: bp.sexo || "", alergias: { clases: [], texto: "" } });
        $("imp-nota-new-nom").value = pre.nombres || (bp.nombre || "");
        $("imp-nota-new-ape").value = pre.apellidos || "";
        $("imp-nota-new-edad").value = pre.edad || "";
        $("imp-nota-new-sexo").value = pre.sexo || "";
        $("imp-nota-new-wrap").classList.toggle("hidden", sel.value !== "__nuevo__");
        $("imp-nota-match").innerHTML = matches.length === 1
          ? `<div class="alert ok">Coincide por nombre con <strong>${esc((matches[0].nombres + " " + matches[0].apellidos).trim())}</strong>.</div>`
          : !statePacientes.length
            ? `<div class="alert warn">Aún no tienes pacientes guardados. Completa o confirma los datos para crear uno y abrir la Nota SOAP.</div>`
            : `<div class="alert warn">Selecciona el paciente del expediente o crea uno nuevo antes de abrir la Nota SOAP.</div>`;
      }
      function openNotaImportSheet(nb) {
        if (!vaultDek) { showToast("Inicia sesión para revisarla."); return false; }
        const b = nb || (readNotaInbox().ok ? readNotaInbox().b : null);
        if (!b) { showToast("No hay nota pendiente."); renderInboxUi(); return false; }
        impNotaBorrador = b;
        renderNotaImportSheet(b);
        $("modal-nota-import").classList.add("open");
        return true;
      }
      function applyNotaBorrador(nb, forcedPxId) {
        if (!nb || !vaultDek) return false;
        if (!statePacientes.length) { showToast("Crea primero al paciente en Pacientes para guardar su nota."); return false; }
        let pxId = "";
        if (forcedPxId && statePacientes.some((p) => p.id === forcedPxId)) {
          pxId = forcedPxId;
        } else {
          const nom = String((nb.paciente && nb.paciente.nombre) || "").trim().toLowerCase();
          const match = nom ? statePacientes.find((p) => (p.nombres + " " + p.apellidos).trim().toLowerCase() === nom) : null;
          pxId = match ? match.id : (activePxId && statePacientes.some((p) => p.id === activePxId) ? activePxId : statePacientes[0].id);
        }
        activePxId = pxId;
        const appName = NOTA_APPS[nb.origen.app] || nb.origen.nombre || "app origen";
        notaImportCtx = { app: nb.origen.app, appNombre: appName };
        impNotaBorrador = null;
        clearNotaInbox();
        $("modal-nota-import").classList.remove("open");
        const n = nb.nota || {};
        openNota({
          paciente: { id: pxId },
          tipo: n.tipo || "Consulta externa",
          signos: n.signos || {},
          motivo: n.motivo || "",
          subjetivo: n.subjetivo || "",
          exploracion: n.exploracion || "",
          diagnostico: n.diagnostico || "",
          cie10: n.cie10 || "",
          plan: n.plan || "",
          pronostico: n.pronostico || ""
        }, pxId);
        renderInboxUi();
        showToast("Nota clínica importada desde " + appName + ". Revisa y emite.");
        return true;
      }
      function clearInbox() { try { sessionStorage.removeItem(INBOX_KEY); } catch (_) {} }
      function readInbox() {
        let raw = null;
        try { raw = sessionStorage.getItem(INBOX_KEY); } catch (_) { return { ok: false, vacio: true }; }
        if (!raw) return { ok: false, vacio: true };
        const v = validateBorrador(raw, Date.now());
        if (!v.ok) { clearInbox(); return { ok: false, motivo: v.motivo, caducado: !!v.caducado }; }
        return { ok: true, b: v.b };
      }
      function inboxSweep() {
        let changed = false;
        let raw = null;
        try { raw = sessionStorage.getItem(INBOX_KEY); } catch (_) {}
        if (raw) {
          const rd = readInbox();
          if (!rd.ok) {
            impBorrador = null;
            $("modal-importar").classList.remove("open");
            showToast("El borrador de receta caducó y se borró.");
            changed = true;
          }
        }
        let rawN = null;
        try { rawN = sessionStorage.getItem(NOTA_INBOX_KEY); } catch (_) {}
        if (rawN) {
          const rdn = readNotaInbox();
          if (!rdn.ok) {
            impNotaBorrador = null;
            $("modal-nota-import").classList.remove("open");
            showToast("El borrador de nota caducó y se borró.");
            changed = true;
          }
        }
        if (changed) renderInboxUi();
      }"""
    src = replace_once(src, old_apply_block, new_apply_block, "applyNotaBorrador-y-modal")

    # 10. Listeners de #modal-nota-import + renderInboxUi actualizado
    old_imp_listeners = r"""      $("btn-imp-ok").addEventListener("click", () => {
        if (!impBorrador) return;
        const sel = $("imp-px").value;
        if (!sel) { showToast("Elige o crea al paciente para continuar."); return; }
        importBorrador(impBorrador, sel);
      });"""
    new_imp_listeners = old_imp_listeners + r"""

      $("imp-nota-px").addEventListener("change", () => {
        $("imp-nota-new-wrap").classList.toggle("hidden", $("imp-nota-px").value !== "__nuevo__");
      });
      $("btn-imp-nota-close").addEventListener("click", () => {
        $("modal-nota-import").classList.remove("open");
        impNotaBorrador = null;
        renderInboxUi();
      });
      $("btn-imp-nota-discard").addEventListener("click", () => {
        clearNotaInbox();
        impNotaBorrador = null;
        $("modal-nota-import").classList.remove("open");
        renderInboxUi();
        showToast("Borrador de nota descartado y borrado.");
      });
      $("btn-imp-nota-apply").addEventListener("click", async () => {
        if (!impNotaBorrador || !vaultDek) return;
        const sel = $("imp-nota-px").value;
        if (!sel) { showToast("Elige o crea al paciente para continuar."); return; }
        let pxId = sel;
        if (sel === "__nuevo__") {
          const nom = $("imp-nota-new-nom").value.trim();
          const ape = $("imp-nota-new-ape").value.trim();
          const edadRaw = $("imp-nota-new-edad").value.trim();
          const sexo = $("imp-nota-new-sexo").value;
          if (!nom) { showToast("Escribe el nombre del paciente nuevo."); return; }
          const pxNew = normalizePaciente({
            nombres: nom,
            apellidos: ape,
            edad: edadRaw !== "" ? Number(edadRaw) : "",
            sexo: sexo === "F" || sexo === "M" ? sexo : ""
          });
          try {
            const nextList = statePacientes.concat([pxNew]);
            await persistSection("pacientes", nextList);
            statePacientes = nextList;
            pxId = pxNew.id;
            renderPxList();
          } catch (e) {
            showToast(e && e.message ? e.message : "No se pudo guardar el paciente.");
            return;
          }
        }
        applyNotaBorrador(impNotaBorrador, pxId);
      });"""
    src = replace_once(src, old_imp_listeners, new_imp_listeners, "modal-nota-import-listeners")

    old_render_nota_inbox = r"""        if (unlocked && volverCtx && volverUrl(volverCtx.app)) parts.push(`<div class="alert ok">Receta emitida desde <strong>${esc(BORR_APPS[volverCtx.app])}</strong>.</div><button type="button" class="btn btn-primary btn-sm" id="btn-origen-volver"><svg class="ic"><use href="#i-back"/></svg> Volver a ${esc(BORR_APPS[volverCtx.app])}</button>`);
        card.className = parts.length ? "card" : "hidden";
        card.innerHTML = parts.join("");
        const g = (id) => $(id);
        if (g("btn-origen-revisar")) g("btn-origen-revisar").onclick = openImportSheet;
        if (g("btn-origen-quitar")) g("btn-origen-quitar").onclick = () => { rxImportCtx = null; renderRxItems(); renderInboxUi(); showToast("Se quitaron los datos del borrador de las alertas."); };
        if (g("btn-origen-volver")) g("btn-origen-volver").onclick = () => { const url = volverUrl(volverCtx && volverCtx.app); if (url) window.location.assign(url); };
        if (g("btn-origen-actualizar")) g("btn-origen-actualizar").onclick = () => {
          const px = statePacientes.find((p) => p.id === activePxId);
          if (!px || !rxImportCtx) return;
          const u = pxUnion(px, rxImportCtx.paciente);
          fillPxForm(Object.assign({}, px, { alergiasClases: u.clases, alergiasTexto: u.texto, embarazo: u.embarazo, lactancia: u.lactancia, hepatopatia: u.hepatopatia, tfg: u.tfg }));
          setTab("pacientes");
          showToast("Revisa los datos y toca Guardar para actualizar al paciente.");
        };
        const rdn = readNotaInbox();
        if (!rdn.ok && notaHashPending) {
          notaHashPending = false;
          showToast(rdn.vacio ? "No hay nota pendiente (pudo caducar a los 10 min)." : "La nota pendiente no es válida y se borró: " + rdn.motivo);
        }
        if (rdn.ok && !unlocked && !$("inbox-aviso-unlock").innerHTML) {
          $("inbox-aviso-unlock").innerHTML = `<div class="alert warn"><strong>Hay una nota clínica de ${esc(BORR_APPS[rdn.b.origen.app])} esperando.</strong> Inicia sesión para revisarla e integrarla.</div>`;
        }
        if (rdn.ok && unlocked && open.className === "hidden") {
          open.className = "card";
          open.innerHTML = `<div class="sec-head"><h3><svg class="ic gold"><use href="#i-file"/></svg> Nota clínica pendiente</h3><span class="badge warn">Vence en ${minutosRestantes(rdn.b)} min</span></div>` +
            `<p class="muted">${esc(BORR_APPS[rdn.b.origen.app])} mandó un borrador de nota para revisar y guardar en el expediente.</p>` +
            `<div class="btn-row"><button type="button" class="btn btn-primary" id="btn-nota-inbox-revisar">Revisar en Nota SOAP</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-inbox-descartar">Descartar</button></div>`;
          $("btn-nota-inbox-revisar").onclick = () => applyNotaBorrador(rdn.b);
          $("btn-nota-inbox-descartar").onclick = () => { clearNotaInbox(); renderInboxUi(); showToast("Borrador de nota descartado."); };
        }
        if (notaHashPending && rdn.ok && unlocked) { notaHashPending = false; applyNotaBorrador(rdn.b); }"""

    new_render_nota_inbox = r"""        if (unlocked && volverCtx && volverUrl(volverCtx.app)) parts.push(`<div class="alert ok">Receta emitida desde <strong>${esc(BORR_APPS[volverCtx.app])}</strong>.</div><button type="button" class="btn btn-primary btn-sm" id="btn-origen-volver"><svg class="ic"><use href="#i-back"/></svg> Volver a ${esc(BORR_APPS[volverCtx.app])}</button>`);
        if (unlocked && notaVolverCtx && volverUrl(notaVolverCtx.app)) parts.push(`<div class="alert ok">Nota clínica guardada desde <strong>${esc(NOTA_APPS[notaVolverCtx.app])}</strong>.</div><button type="button" class="btn btn-primary btn-sm" id="btn-nota-rx-volver"><svg class="ic"><use href="#i-back"/></svg> Volver a ${esc(NOTA_APPS[notaVolverCtx.app])}</button>`);
        card.className = parts.length ? "card" : "hidden";
        card.innerHTML = parts.join("");
        const g = (id) => $(id);
        if (g("btn-origen-revisar")) g("btn-origen-revisar").onclick = openImportSheet;
        if (g("btn-origen-quitar")) g("btn-origen-quitar").onclick = () => { rxImportCtx = null; renderRxItems(); renderInboxUi(); showToast("Se quitaron los datos del borrador de las alertas."); };
        if (g("btn-origen-volver")) g("btn-origen-volver").onclick = () => { const url = volverUrl(volverCtx && volverCtx.app); if (url) window.location.assign(url); };
        if (g("btn-nota-rx-volver")) g("btn-nota-rx-volver").onclick = () => { const url = volverUrl(notaVolverCtx && notaVolverCtx.app); if (url) window.location.assign(url); };
        if (g("btn-origen-actualizar")) g("btn-origen-actualizar").onclick = () => {
          const px = statePacientes.find((p) => p.id === activePxId);
          if (!px || !rxImportCtx) return;
          const u = pxUnion(px, rxImportCtx.paciente);
          fillPxForm(Object.assign({}, px, { alergiasClases: u.clases, alergiasTexto: u.texto, embarazo: u.embarazo, lactancia: u.lactancia, hepatopatia: u.hepatopatia, tfg: u.tfg }));
          setTab("pacientes");
          showToast("Revisa los datos y toca Guardar para actualizar al paciente.");
        };
        const rdn = readNotaInbox();
        if (!rdn.ok && notaHashPending) {
          notaHashPending = false;
          showToast(rdn.vacio ? "No hay nota pendiente (pudo caducar a los 10 min)." : "La nota pendiente no es válida y se borró: " + rdn.motivo);
        }
        if (rdn.ok && !unlocked && !$("inbox-aviso-unlock").innerHTML) {
          const nApp = NOTA_APPS[rdn.b.origen.app] || rdn.b.origen.nombre || rdn.b.origen.app;
          $("inbox-aviso-unlock").innerHTML = `<div class="alert warn"><strong>Hay una nota clínica de ${esc(nApp)} esperando.</strong> Inicia sesión para revisarla e integrarla.</div>`;
        }
        if (rdn.ok && unlocked && open.className === "hidden") {
          const nApp = NOTA_APPS[rdn.b.origen.app] || rdn.b.origen.nombre || rdn.b.origen.app;
          open.className = "card";
          open.innerHTML = `<div class="sec-head"><h3><svg class="ic gold"><use href="#i-file"/></svg> Nota clínica pendiente</h3><span class="badge warn">Vence en ${minutosRestantes(rdn.b)} min</span></div>` +
            `<p class="muted">${esc(nApp)} mandó un borrador de nota para revisar y guardar en el expediente.</p>` +
            `<div class="btn-row"><button type="button" class="btn btn-primary" id="btn-nota-inbox-revisar">Revisar en Nota SOAP</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-inbox-descartar">Descartar</button></div>`;
          $("btn-nota-inbox-revisar").onclick = () => openNotaImportSheet(rdn.b);
          $("btn-nota-inbox-descartar").onclick = () => { clearNotaInbox(); renderInboxUi(); showToast("Borrador de nota descartado."); };
        } else if (unlocked && open.className === "hidden" && notaVolverCtx && volverUrl(notaVolverCtx.app)) {
          const nApp = NOTA_APPS[notaVolverCtx.app];
          open.className = "card";
          open.innerHTML = `<div class="alert ok" style="margin:0">Nota clínica integrada desde <strong>${esc(nApp)}</strong>.</div>` +
            `<div class="btn-row"><button type="button" class="btn btn-primary btn-sm" id="btn-nota-volver"><svg class="ic"><use href="#i-back"/></svg> Volver a ${esc(nApp)}</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-volver-cerrar">Ocultar</button></div>`;
          $("btn-nota-volver").onclick = () => { const url = volverUrl(notaVolverCtx && notaVolverCtx.app); if (url) window.location.assign(url); };
          $("btn-nota-volver-cerrar").onclick = () => { notaVolverCtx = null; renderInboxUi(); };
        }
        if (notaHashPending && rdn.ok && unlocked) { notaHashPending = false; openNotaImportSheet(rdn.b); }"""
    src = replace_once(src, old_render_nota_inbox, new_render_nota_inbox, "renderInboxUi-nota")

    # 11. memSnapshot y memRestore
    old_snap = '          impCtx: rxImportCtx, volver: volverCtx, impB: impBorrador, editIdx: rxEditIdx, editPre: pendingRxPre,'
    new_snap = '          impCtx: rxImportCtx, volver: volverCtx, impB: impBorrador, impNota: impNotaBorrador, notaImpCtx: notaImportCtx, notaVolver: notaVolverCtx, editIdx: rxEditIdx, editPre: pendingRxPre,'
    src = replace_once(src, old_snap, new_snap, "memSnapshot")

    old_rest = '        rxImportCtx = s.impCtx; volverCtx = s.volver; impBorrador = s.impB; rxEditIdx = s.editIdx; pendingRxPre = s.editPre;'
    new_rest = '        rxImportCtx = s.impCtx; volverCtx = s.volver; impBorrador = s.impB; impNotaBorrador = s.impNota || null; notaImportCtx = s.notaImpCtx || null; notaVolverCtx = s.notaVolver || null; rxEditIdx = s.editIdx; pendingRxPre = s.editPre;'
    src = replace_once(src, old_rest, new_rest, "memRestore")

    # 12. 3 pruebas nuevas (125..127)
    old_end_tests = r"""        const passCount = res.filter((x) => x.pass).length;"""
    new_tests = r"""        /* v1.28 · Inbox de notas universal (15 especialidades), alta de paciente en modal y retorno */
        t("125. v1.28: validateNotaBorrador y volverUrl aceptan las 15 especialidades (incluye UCI y TyO)", () => {
          const now = Date.parse("2026-12-07T18:00:00Z");
          const mk = (app) => validateNotaBorrador({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_15App" + app,
            creado: "2026-12-07T18:00:00Z", expira: "2026-12-07T18:09:00Z",
            origen: { app, nombre: NOTA_APPS[app] || app, version: "1.0" },
            paciente: { nombre: "Paciente Prueba", edad: 40, sexo: "M" },
            nota: { tipo: "Evolución", diagnostico: "Control postoperatorio" }
          }, now);
          const keys = Object.keys(NOTA_APPS);
          return keys.length === 15 && keys.indexOf("uci") !== -1 && keys.indexOf("tyo") !== -1 &&
            keys.every((k) => mk(k).ok && volverUrl(k) === "../" + k + "/") &&
            !mk("otra").ok && volverUrl("otra") === null && volverUrl("receta") === null;
        });

        await ta("126. v1.28: #modal-nota-import crea paciente nuevo al confirmar y abre #modal-nota precargada", () => scratch("clave-nota-126-segura", async () => {
          await createVault("clave-nota-126-segura");
          statePacientes = [];
          await persistSection("pacientes", []);
          const nb = validateNotaBorrador({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Modal126",
            creado: new Date().toISOString(), expira: new Date(Date.now() + 300000).toISOString(),
            origen: { app: "uci", nombre: "UCI Assist", version: "1.6" },
            paciente: { nombre: "Jorge Ramírez", edad: 58, sexo: "M" },
            nota: { tipo: "Evolución", diagnostico: "Choque séptico resuelto", plan: "Destete paulatino", signos: { ta: "110/70", fc: "88" } }
          }, Date.now()).b;
          const opened = openNotaImportSheet(nb);
          const isNewSel = $("imp-nota-px").value === "__nuevo__" && $("imp-nota-new-nom").value === "Jorge" && $("imp-nota-new-ape").value === "Ramírez";
          $("btn-imp-nota-apply").click();
          for (let i = 0; i < 30 && !$("modal-nota").classList.contains("open"); i++) {
            await new Promise((r) => setTimeout(r, 25));
          }
          const appliedOk = $("modal-nota").classList.contains("open") && statePacientes.length === 1 &&
            statePacientes[0].nombres === "Jorge" && statePacientes[0].apellidos === "Ramírez" &&
            $("nota-diag").value === "Choque séptico resuelto" && $("nota-ta").value === "110/70" &&
            sessionStorage.getItem(NOTA_INBOX_KEY) === null && notaImportCtx && notaImportCtx.app === "uci";
          $("modal-nota").classList.remove("open");
          $("modal-nota-import").classList.remove("open");
          return opened && isNewSel && appliedOk;
        }));

        await ta("127. v1.28: emitir nota importada habilita Volver a <App> y lockVault limpia modal y estado", () => scratch("clave-nota-127-segura", async () => {
          await createVault("clave-nota-127-segura");
          const px = normalizePaciente({ id: "px_127", nombres: "María", apellidos: "Soto", edad: 45, sexo: "F" });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          activePxId = px.id;
          localStorage.setItem(MK("med_nombre"), "Dra. Elena Ruiz");
          localStorage.setItem(MK("med_cedula"), "1234567");
          const nb = validateNotaBorrador({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Vol127",
            creado: new Date().toISOString(), expira: new Date(Date.now() + 300000).toISOString(),
            origen: { app: "tyo", nombre: "TyO Assist", version: "72" },
            paciente: { nombre: "María Soto", edad: 45, sexo: "F" },
            nota: { tipo: "Consulta externa", subjetivo: "Dolor en hombro derecho", exploracion: "Arco doloroso positivo", diagnostico: "Tendinitis del manguito rotador", plan: "Rehabilitación" }
          }, Date.now()).b;
          applyNotaBorrador(nb, px.id);
          await handleEmitNota(false);
          const hasVolver = !!notaVolverCtx && notaVolverCtx.app === "tyo" && !!$("btn-nota-volver") && $("btn-nota-volver").textContent.indexOf("TyO Assist") !== -1;
          $("modal-nota-import").classList.add("open");
          lockVault("test");
          const cleared = !impNotaBorrador && !notaImportCtx && !notaVolverCtx && !$("modal-nota-import").classList.contains("open");
          return hasVolver && cleared;
        }));

"""
    src = replace_once(src, old_end_tests, new_tests + old_end_tests, "selftests-125-127")

    # 13. Service Worker
    sw = replace_once(sw, "Recetario v1.27", "Recetario v1.28", "sw-comment")
    sw = replace_once(sw, 'const CACHE_NAME = "receta-assist-v1.27";', 'const CACHE_NAME = "receta-assist-v1.28";', "sw-cache")
    sw = replace_once(
        sw,
        "        coreEntries.push([asset, resp]);",
        "        const buf = await resp.arrayBuffer();\n"
        "        coreEntries.push([asset, new Response(buf, { status: resp.status, statusText: resp.statusText, headers: resp.headers })]);",
        "sw-drain",
    )

    HTML.write_text(src, encoding="utf-8")
    SW.write_text(sw, encoding="utf-8")
    print("OK: Recetario actualizado a v1.28 (127 pruebas)")


if __name__ == "__main__":
    main()
