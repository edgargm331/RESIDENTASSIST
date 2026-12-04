#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recetario v1.5: recibir recetas de las especialidades (formato ra-receta-borrador 1.0.0).
El borrador viaja en sessionStorage["ra_v1_receta_inbox"] (10 min), nunca en localStorage ni en respaldos.
Funciones nuevas: validateBorrador, foldGen, mapBorradorItem, matchPacienteBorrador, importBorrador, readInbox, clearInbox, rxImportCtx.
buildRecetaRecord agrega origen opcional y versión de registro 1.1.0. Pruebas: 57 -> 66.
Uso: patch_receta_v1.5.py <repo residentassist>
Todo se aplica en memoria; solo se escribe si todos los rep pasan.
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
docs = []


class Doc:
    def __init__(self, rel):
        self.p = root / rel
        with open(self.p, encoding="utf-8", newline="") as f:
            self.t = f.read()
        CR, LF = chr(13), chr(10)
        self.crlf = (CR + LF) in self.t
        self.t = self.t.replace(CR + LF, LF)
        self.rel = rel
        docs.append(self)

    def rep(self, old, new, count=1):
        c = self.t.count(old)
        assert c == count, f"{self.rel}: se esperaban {count} y hay {c}: {old[:110]!r}"
        self.t = self.t.replace(old, new)

    def save(self):
        with open(self.p, "w", encoding="utf-8", newline="") as f:
            f.write(self.t.replace(chr(10), chr(13) + chr(10)) if self.crlf else self.t)


a = Doc("apps/receta/index.html")
rep = a.rep
TOTAL = 66

# ---------------------------------------------------------------- versión y contadores
rep("/* Recetario v1.4 · Tema Base44", "/* Recetario v1.5 · Tema Base44")
rep('<h1>Recetario <span class="spec-pill">v1.4</span></h1>', '<h1>Recetario <span class="spec-pill">v1.5</span></h1>')
rep("<h3>Autodiagnóstico determinístico (57 pruebas)</h3>", f"<h3>Autodiagnóstico determinístico ({TOTAL} pruebas)</h3>")
rep("Ejecutar pruebas (57)</button>", f"Ejecutar pruebas ({TOTAL})</button>")
rep('const VERSION = "1.4.0";', 'const VERSION = "1.5.0";')
rep("/* --------------------------------------------------- 57 Pruebas determinísticas */", f"/* --------------------------------------------------- {TOTAL} Pruebas determinísticas */")

# ---------------------------------------------------------------- HTML
rep("""Se bloquea sola tras 5 min sin uso o 60 s en segundo plano.</p>""",
    """Se bloquea sola tras 5 min sin uso o 60 s en segundo plano.</p>
        <div id="inbox-aviso-unlock"></div>""")
rep("""      <div class="hidden" id="vault-open-dash" style="display:flex;flex-direction:column;gap:14px">""",
    """      <div class="hidden" id="vault-open-dash" style="display:flex;flex-direction:column;gap:14px">
        <div class="hidden" id="inbox-aviso-open"></div>""")
rep("""<div class="card" id="rx-locked-notice"><p class="muted">Abre tu bóveda en <strong>Inicio</strong> para elaborar recetas cifradas.</p></div>""",
    """<div class="card" id="rx-locked-notice"><p class="muted">Abre tu bóveda en <strong>Inicio</strong> para elaborar recetas cifradas.</p><div id="inbox-aviso-rx"></div></div>""")
rep("""      <div class="hidden" id="rx-workspace" style="display:flex;flex-direction:column;gap:14px">""",
    """      <div class="hidden" id="rx-workspace" style="display:flex;flex-direction:column;gap:14px">
        <div class="hidden" id="rx-origen-card"></div>""")

rep("""  <!-- MODAL CONFIRMACIÓN (cero alert/confirm nativo) -->""",
    """  <!-- MODAL IMPORTAR RECETA DE UNA ESPECIALIDAD (v1.5) -->
  <div class="modal-backdrop" id="modal-importar">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="imp-title">
      <div class="modal-head">
        <h3 id="imp-title">Receta desde una especialidad</h3>
        <button type="button" class="icon-round" id="btn-imp-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <div class="alert warn" id="imp-aviso"></div>
      <div class="card-2" id="imp-origen" style="display:flex;flex-direction:column;gap:4px"></div>
      <span class="mini-label">Paciente que manda la app</span>
      <div class="card-2" id="imp-px-resumen" style="display:flex;flex-direction:column;gap:4px"></div>
      <div id="imp-match"></div>
      <div><label class="mini-label" for="imp-px">Paciente de la bóveda *</label><select id="imp-px"></select></div>
      <span class="mini-label">Medicamentos</span>
      <div id="imp-items" style="display:flex;flex-direction:column;gap:8px"></div>
      <div id="imp-alertas" style="display:flex;flex-direction:column;gap:6px"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-imp-ok"><svg class="ic"><use href="#i-check"/></svg> Importar y revisar</button>
        <button type="button" class="btn btn-secondary" id="btn-imp-descartar">Descartar</button>
      </div>
    </div>
  </div>

  <!-- MODAL CONFIRMACIÓN (cero alert/confirm nativo) -->""")

# ---------------------------------------------------------------- constantes
rep("""      const BG_MS = 60 * 1000;
""", """      const BG_MS = 60 * 1000;

      /* v1.5 · Recetar desde las especialidades: el borrador vive solo en sessionStorage (nunca localStorage ni respaldos). */
      const INBOX_KEY = "ra_v1_receta_inbox";
      const INBOX_TTL_MS = 10 * 60 * 1000;
      const INBOX_MAX_BYTES = 32 * 1024;
      const BORR_APPS = { mg: "MG Assist", cx: "Cx Assist", gyo: "GyO Assist", mi: "MI Assist", pedi: "Pedi Assist", orl: "ORL Assist", oftalmo: "Oftalmo Assist", radio: "Radio Assist", psiq: "Psiq Assist", urg: "Urg Assist", geri: "Geri Assist", anest: "Anest Assist" };
      const GRUPOS_ORD = ["I", "II", "III", "IV", "V", "VI"];
      /* "<app>:<clave de la app>" -> id del catálogo (verificados contra catalogo.js). Lo que no está aquí se busca por nombre o queda libre. */
      const RX_ALIAS = {
        "mg:paracetamol_ped": "paracetamol",
        "gyo:hierro": "sulfato_ferroso", "gyo:aas": "acido_acetilsalicilico", "gyo:alfametildopa": "metildopa", "gyo:clotrimazol_ov": "clotrimazol_vaginal",
        "mi:aas": "acido_acetilsalicilico",
        "orl:paracetamol_ped": "paracetamol", "orl:amoxicilina_susp": "amoxicilina", "orl:amoxiclav_susp": "amoxiclav", "orl:penicilina_benz": "bencilpenicilina_benzatinica", "orl:mometasona": "mometasona_nasal",
        "oftalmo:moxi_oft": "moxifloxacino_oftalmico", "oftalmo:timolol": "timolol_oftalmico", "oftalmo:metilpred": "metilprednisolona", "oftalmo:moxi_sis": "moxifloxacino",
        "psiq:valproato": "acido_valproico",
        "anest:morfina_vo": "morfina",
        "geri:peg": "polietilenglicol",
        "pedi:paracetamol_gotas": "paracetamol", "pedi:paracetamol_jar": "paracetamol", "pedi:amoxi_250": "amoxicilina", "pedi:amoxi_500_oma": "amoxicilina",
        "pedi:amoxiclav_400": "amoxiclav", "pedi:amoxiclav_oma": "amoxiclav", "pedi:aspirina": "acido_acetilsalicilico", "pedi:dexametasona_crup": "dexametasona", "pedi:salbutamol_inh": "salbutamol"
      };
""")

rep("""      let rxDraftItems = [];
""", """      let rxDraftItems = [];
      let rxImportCtx = null; // v1.5 · datos del borrador importado (solo RAM) mientras se arma la receta
      let volverCtx = null; // v1.5 · app a la que se puede volver tras emitir
      let impBorrador = null; // v1.5 · borrador validado que se muestra en la hoja de importar
      let rxEditIdx = null; // v1.5 · posición del medicamento que se completa
      let pendingRxPre = null; // v1.5 · precarga del medicamento que se completa
      let importHashPending = false;
""")

# ---------------------------------------------------------------- lockVault e intervalo
rep("""        activePxId = null;
        rxDraftItems = [];
        if (reason) $("vault-lock-reason").textContent = reason;""",
    """        activePxId = null;
        rxDraftItems = [];
        clearInbox();
        rxImportCtx = null; volverCtx = null; impBorrador = null; rxEditIdx = null; pendingRxPre = null;
        ["modal-importar", "modal-free-med"].forEach((id) => { const m = $(id); if (m) m.classList.remove("open"); });
        if (reason) $("vault-lock-reason").textContent = reason;""")

rep("""      setInterval(() => {
        if (vaultDek && Date.now() - lastActivityTs >= IDLE_MS) {""",
    """      setInterval(() => {
        inboxSweep();
        if (vaultDek && Date.now() - lastActivityTs >= IDLE_MS) {""")

# ---------------------------------------------------------------- registro de receta 1.1.0 con origen
rep("""function buildRecetaRecord({ folioNum, px, medico, diagnostico, cie10, signos, items, indicaciones, notaMedico, motivoAlergia }) {""",
    """function buildRecetaRecord({ folioNum, px, medico, diagnostico, cie10, signos, items, indicaciones, notaMedico, motivoAlergia, origen }) {""")
rep("""        const nowIso = new Date().toISOString();
        return {
          formato: "ra-receta",
          version: "1.0.0",""",
    """        const nowIso = new Date().toISOString();
        const rec = {
          formato: "ra-receta",
          version: "1.1.0",""")
rep("""          notaMedico: String(notaMedico || "").trim() // NUNCA se imprime ni entra al PDF
        };
      }""",
    """          notaMedico: String(notaMedico || "").trim() // NUNCA se imprime ni entra al PDF
        };
        // v1.5 · origen opcional: solo id de app de la lista fija y el id del borrador (sin texto libre)
        if (origen && Object.prototype.hasOwnProperty.call(BORR_APPS, origen.app)) {
          rec.origen = { app: origen.app, borradorId: String(origen.borradorId || "").slice(0, 40) };
        }
        return rec;
      }""")

# ---------------------------------------------------------------- editor de medicamento con precarga
rep("""      function openCatEditor(cat) {""", """      function openCatEditor(cat, pre, idx) {""")
rep("""        $("rx-ed-ind").value = "";
        $("rx-editor-card").classList.remove("hidden");
      }
      $("btn-rx-ed-cancel").addEventListener("click", () => { pendingRxEdit = null; $("rx-editor-card").classList.add("hidden"); });""",
    """        $("rx-ed-ind").value = "";
        pendingRxPre = pre || null;
        rxEditIdx = Number.isInteger(idx) ? idx : null;
        if (pre) {
          if (pre.pres) $("rx-ed-pres").value = pre.pres;
          if (pre.via) $("rx-ed-via").value = pre.via;
          if (pre.dosis) $("rx-ed-dosis").value = pre.dosis;
          if (Number(pre.mgToma) > 0) $("rx-ed-mg").value = String(pre.mgToma);
          if (Number(pre.freqH) > 0) $("rx-ed-freq-h").value = String(pre.freqH);
          if (Number(pre.dias) > 0) $("rx-ed-dias").value = String(pre.dias);
          if (Number(pre.cant) > 0) $("rx-ed-cant").value = String(pre.cant);
          if (pre.ind) $("rx-ed-ind").value = pre.ind;
          if (pre.sigOrigen) $("rx-ed-info").textContent += " · Texto de la app de origen: «" + pre.sigOrigen + "»";
        }
        $("rx-editor-card").classList.remove("hidden");
        try { $("rx-editor-card").scrollIntoView({ block: "center" }); } catch (_) {}
      }
      $("btn-rx-ed-cancel").addEventListener("click", () => { pendingRxEdit = null; pendingRxPre = null; rxEditIdx = null; $("rx-editor-card").classList.add("hidden"); });""")

rep("""          frac: pendingRxEdit ? pendingRxEdit.frac : "IV",
          ab: !!(pendingRxEdit && pendingRxEdit.ab),
          libre: !pendingRxEdit
        };""",
    """          frac: pendingRxPre && pendingRxPre.frac ? pendingRxPre.frac : (pendingRxEdit ? pendingRxEdit.frac : "IV"),
          ab: !!(pendingRxEdit && pendingRxEdit.ab),
          libre: !pendingRxEdit
        };
        if (pendingRxPre && pendingRxPre.origenKey) item.origenKey = pendingRxPre.origenKey;
        if (pendingRxPre && pendingRxPre.sigOrigen) item.sigOrigen = pendingRxPre.sigOrigen;""")
rep("""        rxDraftItems.push(item);
        pendingRxEdit = null;
        $("rx-editor-card").classList.add("hidden");
        renderRxItems();""",
    """        if (rxEditIdx !== null && rxDraftItems[rxEditIdx]) rxDraftItems[rxEditIdx] = item; else rxDraftItems.push(item);
        pendingRxEdit = null; pendingRxPre = null; rxEditIdx = null;
        $("rx-editor-card").classList.add("hidden");
        renderRxItems();""")

# ---------------------------------------------------------------- medicamento libre con precarga
rep("""      $("btn-rx-free-med").addEventListener("click", () => $("modal-free-med").classList.add("open"));
      $("btn-free-close").addEventListener("click", () => $("modal-free-med").classList.remove("open"));""",
    """      function fmReset() {
        $("fm-gen").value = ""; $("fm-pres").value = ""; $("fm-dosis").value = ""; $("fm-via").value = "oral";
        $("fm-freq").value = "8"; $("fm-dias").value = "5"; $("fm-cant").value = "15"; $("fm-frac").value = "IV"; $("fm-ab").checked = false;
      }
      function openFreeMedEditor(it, idx) {
        rxEditIdx = idx; pendingRxPre = it;
        $("fm-gen").value = it.gen || ""; $("fm-pres").value = it.pres || ""; $("fm-via").value = it.via || "";
        $("fm-dosis").value = it.dosis || "";
        $("fm-freq").value = Number(it.freqH) > 0 ? String(it.freqH) : ""; $("fm-dias").value = Number(it.dias) > 0 ? String(it.dias) : ""; $("fm-cant").value = Number(it.cant) > 0 ? String(it.cant) : "";
        $("fm-frac").value = ["IV", "II", "III"].indexOf(it.frac) >= 0 ? it.frac : "IV";
        $("fm-ab").checked = !!it.ab;
        $("modal-free-med").classList.add("open");
      }
      $("btn-rx-free-med").addEventListener("click", () => { rxEditIdx = null; pendingRxPre = null; $("modal-free-med").classList.add("open"); });
      $("btn-free-close").addEventListener("click", () => {
        if (rxEditIdx !== null) { fmReset(); rxEditIdx = null; pendingRxPre = null; }
        $("modal-free-med").classList.remove("open");
      });""")
rep("""          frac: $("fm-frac").value,
          ab: $("fm-ab").checked,
          libre: true
        };""",
    """          frac: pendingRxPre && pendingRxPre.frac && ["IV", "II", "III"].indexOf(pendingRxPre.frac) < 0 ? pendingRxPre.frac : $("fm-frac").value,
          ab: $("fm-ab").checked,
          libre: true
        };
        if (pendingRxPre && pendingRxPre.origenKey) item.origenKey = pendingRxPre.origenKey;
        if (pendingRxPre && pendingRxPre.sigOrigen) item.sigOrigen = pendingRxPre.sigOrigen;""")
rep("""        rxDraftItems.push(item);
        $("modal-free-med").classList.remove("open");
        $("fm-gen").value = ""; $("fm-pres").value = ""; $("fm-dosis").value = "";
        renderRxItems();""",
    """        if (rxEditIdx !== null && rxDraftItems[rxEditIdx]) rxDraftItems[rxEditIdx] = item; else rxDraftItems.push(item);
        const eraEdicion = rxEditIdx !== null;
        rxEditIdx = null; pendingRxPre = null;
        $("modal-free-med").classList.remove("open");
        $("fm-gen").value = ""; $("fm-pres").value = ""; $("fm-dosis").value = "";
        if (eraEdicion) fmReset();
        renderRxItems();""")

# ---------------------------------------------------------------- lista de medicamentos, alertas con unión
rep("""          el.innerHTML = `<div class="sec-head"><strong>${idx + 1}. ${esc(it.gen)} — ${esc(it.pres)}</strong><button type="button" class="btn btn-danger btn-sm js-del"><svg class="ic"><use href="#i-trash"/></svg></button></div>
            <div class="muted">${esc(it.dosis)} · Vía ${esc(it.via)} · c/${esc(it.freqH)} h x ${esc(it.dias)} días · Surtir ${esc(it.cant)} (${esc(numeroEnLetras(it.cant))})${it.libre ? " · Sin verificación de alertas" : ""}</div>`;
          el.querySelector(".js-del").onclick = () => { rxDraftItems.splice(idx, 1); renderRxItems(); };""",
    """          const falta = itemIncompleto(it);
          const nz = (v) => (Number(v) > 0 ? v : "—");
          el.innerHTML = `<div class="sec-head"><strong>${idx + 1}. ${esc(it.gen || "Medicamento")} — ${esc(it.pres || "sin presentación")}</strong><button type="button" class="btn btn-danger btn-sm js-del"><svg class="ic"><use href="#i-trash"/></svg></button></div>
            <div class="muted">${esc(it.dosis || "—")} · Vía ${esc(it.via || "—")} · c/${esc(nz(it.freqH))} h x ${esc(nz(it.dias))} días · Surtir ${esc(nz(it.cant))}${Number(it.cant) > 0 ? " (" + esc(numeroEnLetras(it.cant)) + ")" : ""}${it.libre ? " · Sin verificación de alertas" : ""}</div>${falta ? '<div class="btn-row"><span class="badge warn">Por completar</span><button type="button" class="btn btn-secondary btn-sm js-comp">Completar</button></div>' : ""}${falta && it.sigOrigen ? `<div class="muted">Texto de la app de origen: «${esc(it.sigOrigen)}»</div>` : ""}`;
          el.querySelector(".js-del").onclick = () => { rxDraftItems.splice(idx, 1); renderRxItems(); };
          const bComp = el.querySelector(".js-comp");
          if (bComp) bComp.onclick = () => completarItem(idx);""")
rep("""        const px = statePacientes.find((p) => p.id === activePxId) || null;
        const ev = evalRecetaAlerts(rxDraftItems, px);
        const abox = $("rx-alerts-box");""",
    """        const px = statePacientes.find((p) => p.id === activePxId) || null;
        const ev = evalRecetaAlerts(rxDraftItems, effectivePx(px)); // v1.5: con borrador importado, unión de datos bóveda + borrador
        const abox = $("rx-alerts-box");""")
rep("""        ev.info.forEach((t) => { const d = document.createElement("div"); d.className = "alert ok"; d.textContent = t; abox.appendChild(d); });
""", """        ev.info.forEach((t) => { const d = document.createElement("div"); d.className = "alert ok"; d.textContent = t; abox.appendChild(d); });
        if (rxImportCtx && rxDraftItems.length) rxImportCtx.alertasOrigen.forEach((t) => { const d = document.createElement("div"); d.className = "alert warn"; d.textContent = "Desde " + rxImportCtx.appNombre + ": " + t; abox.appendChild(d); });
""")

# ---------------------------------------------------------------- emitir
rep("""        const ev = evalRecetaAlerts(rxDraftItems, px);
        if (ev.hasGrupoI) {""", """        const ev = evalRecetaAlerts(rxDraftItems, effectivePx(px));
        if (ev.hasGrupoI) {""")
rep("""          motivoAlergia: reason
        });""", """          motivoAlergia: reason,
          origen: rxImportCtx ? { app: rxImportCtx.app, borradorId: rxImportCtx.borradorId } : null
        });""")
rep("""          rxDraftItems = [];
          $("rx-nota-med").value = "";
          $("rx-allergy-reason").value = "";
          renderRxItems();""", """          rxDraftItems = [];
          if (rxImportCtx) { volverCtx = { app: rxImportCtx.app, nombre: rxImportCtx.appNombre }; rxImportCtx = null; }
          $("rx-nota-med").value = "";
          $("rx-allergy-reason").value = "";
          renderRxItems();
          renderInboxUi();""")

# ---------------------------------------------------------------- historial
rep("""<div class="muted">${esc(r.fecha)} · ${esc(r.diagnostico)} · ${r.items.length} med(s)</div>""",
    """<div class="muted">${esc(r.fecha)} · ${esc(r.diagnostico)} · ${r.items.length} med(s)${r.origen && Object.prototype.hasOwnProperty.call(BORR_APPS, r.origen.app) ? " · desde " + esc(BORR_APPS[r.origen.app]) : ""}${recetaVersionOk(r) ? "" : " · versión de registro no reconocida"}</div>""")

# ---------------------------------------------------------------- renderAll
rep("""        renderHistorial();
        renderAgenda();
      }""", """        renderHistorial();
        renderAgenda();
        renderInboxUi();
      }""")

# ---------------------------------------------------------------- guarda del autodiagnóstico
rep("""          rxDraft: rxDraftItems, pendingEdit: pendingRxEdit, lastAct: lastActivityTs, bgTs: bgHiddenTs,
""", """          rxDraft: rxDraftItems, pendingEdit: pendingRxEdit, lastAct: lastActivityTs, bgTs: bgHiddenTs,
          inbox: (() => { try { return sessionStorage.getItem(INBOX_KEY); } catch (_) { return null; } })(),
          impCtx: rxImportCtx, volver: volverCtx, impB: impBorrador, editIdx: rxEditIdx, editPre: pendingRxPre,
""")
rep("""        rxDraftItems = s.rxDraft; pendingRxEdit = s.pendingEdit; lastActivityTs = s.lastAct; bgHiddenTs = s.bgTs;
""", """        rxDraftItems = s.rxDraft; pendingRxEdit = s.pendingEdit; lastActivityTs = s.lastAct; bgHiddenTs = s.bgTs;
        try { if (s.inbox === null || s.inbox === undefined) sessionStorage.removeItem(INBOX_KEY); else sessionStorage.setItem(INBOX_KEY, s.inbox); } catch (_) {}
        rxImportCtx = s.impCtx; volverCtx = s.volver; impBorrador = s.impB; rxEditIdx = s.editIdx; pendingRxPre = s.editPre;
""")

# ---------------------------------------------------------------- bloque de funciones nuevas
JS_BLOCK = r"""      /* --------------------------------------------------- v1.5 · Recetar desde las especialidades */
      /* El borrador (ra-receta-borrador 1.0.0) llega por sessionStorage; se valida con lista blanca estricta y todo se pinta con esc(). */
      function foldGen(s) {
        return String(s == null ? "" : s).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
      }
      let catNameIdx = null;
      function catNameIndex() {
        if (catNameIdx) return catNameIdx;
        const exact = new Map(), loose = new Map();
        const add = (m, k, id) => { if (!k) return; if (!m.has(k)) m.set(k, new Set()); m.get(k).add(id); };
        CATALOG.forEach((c) => {
          add(exact, foldGen(c.gen), c.id);
          add(loose, foldGen(String(c.gen).replace(/\([^)]*\)/g, " ")), c.id);
          const par = String(c.gen).match(/\(([^)]*)\)/);
          if (par) add(loose, foldGen(par[1]), c.id);
        });
        catNameIdx = { exact, loose };
        return catNameIdx;
      }
      function catPorNombre(gen) {
        const f = foldGen(gen);
        if (!f) return null;
        const ix = catNameIndex();
        const e = ix.exact.get(f);
        if (e) return e.size === 1 ? CAT_MAP.get(Array.from(e)[0]) || null : null;
        const l = ix.loose.get(f);
        return l && l.size === 1 ? CAT_MAP.get(Array.from(l)[0]) || null : null;
      }
      function viaKey(s) {
        const f = foldGen(s);
        if (/^(iv|intraven)/.test(f)) return "iv";
        if (/^(im|intramus)/.test(f)) return "im";
        if (/^(sc|subcut)/.test(f)) return "sc";
        if (/^(vo|oral|via oral)/.test(f)) return "oral";
        return f.slice(0, 5);
      }
      function catCompatible(cat, it) {
        const g = foldGen(it.gen), cg = foldGen(cat.gen);
        const genOk = !g || cg.indexOf(g) >= 0 || g.indexOf(cg) >= 0 || g.split(" ")[0] === cg.split(" ")[0];
        const v = viaKey(it.via);
        const viaOk = !v || String(cat.vias).split(",").some((x) => viaKey(x) === v);
        return genOk && viaOk;
      }
      function grupoMasRestrictivo(a, b) {
        const ia = GRUPOS_ORD.indexOf(a), ib = GRUPOS_ORD.indexOf(b);
        if (ia < 0 && ib < 0) return "";
        if (ia < 0) return b;
        if (ib < 0) return a;
        return ia <= ib ? a : b;
      }
      function itemIncompleto(it) {
        return !(it && it.gen && it.pres && it.via && it.dosis && Number(it.freqH) > 0 && Number(it.dias) > 0 && Number(it.cant) > 0);
      }
      function recetaVersionOk(r) { return !!r && (r.version === "1.0.0" || r.version === "1.1.0"); }
      function volverUrl(id) { return typeof id === "string" && Object.prototype.hasOwnProperty.call(BORR_APPS, id) ? "../" + id + "/" : null; }

      function validateBorrador(input, nowMs) {
        const now = Number.isFinite(nowMs) ? nowMs : Date.now();
        const fail = (motivo, extra) => Object.assign({ ok: false, motivo }, extra || {});
        try {
          let obj = input;
          if (typeof input === "string") {
            if (input.length > INBOX_MAX_BYTES) return fail("El borrador pesa más de 32 KB.");
            obj = JSON.parse(input);
          } else if (obj && typeof obj === "object" && JSON.stringify(obj).length > INBOX_MAX_BYTES) return fail("El borrador pesa más de 32 KB.");
          if (!obj || typeof obj !== "object" || Array.isArray(obj)) return fail("Formato no reconocido.");
          if (obj.formato !== "ra-receta-borrador") return fail("Formato no reconocido.");
          if (typeof obj.version !== "string" || !/^1\.\d{1,3}\.\d{1,3}$/.test(obj.version)) return fail("Versión del borrador no compatible.");
          if (typeof obj.id !== "string" || !/^b_[A-Za-z0-9]{4,32}$/.test(obj.id)) return fail("Identificador del borrador no válido.");
          const creado = Date.parse(obj.creado), expira = Date.parse(obj.expira);
          if (!Number.isFinite(creado) || !Number.isFinite(expira)) return fail("Fechas del borrador no válidas.");
          if (expira <= now) return fail("El borrador caducó (duran 10 minutos).", { caducado: true });
          if (expira - now > INBOX_TTL_MS + 60000) return fail("Vigencia del borrador no válida.");
          const txt = (s, max) => (typeof s === "string" ? s.replace(/[\u0000-\u001F\u007F-\u009F]/g, " ").trim().slice(0, max) : "");
          const txtML = (s, max) => (typeof s === "string" ? s.replace(/\r\n?/g, "\n").replace(/[\u0000-\u0009\u000B-\u001F\u007F-\u009F]/g, " ").trim().slice(0, max) : "");
          const num = (v, max, lbl) => {
            if (v === null || v === undefined) return 0;
            if (typeof v !== "number" || !Number.isFinite(v) || v < 0 || v > max) throw new Error("Número no válido en " + lbl + ".");
            return v;
          };
          const nul = (v, max, lbl) => { const n = num(v, max, lbl); return n > 0 ? n : null; };
          const og = obj.origen && typeof obj.origen === "object" ? obj.origen : {};
          if (typeof og.app !== "string" || !Object.prototype.hasOwnProperty.call(BORR_APPS, og.app)) return fail("App de origen no reconocida.");
          const P = obj.paciente && typeof obj.paciente === "object" ? obj.paciente : {};
          const clases = [];
          const addCl = (c) => { if (clases.indexOf(c) < 0) clases.push(c); };
          const rawCl = P.alergias && Array.isArray(P.alergias.clases) ? P.alergias.clases.slice(0, 40) : [];
          rawCl.forEach((c) => {
            if (typeof c !== "string") return;
            if (c === "betalactamico") { addCl("betalactamico_penicilina"); addCl("betalactamico_cefalosporina"); } // decisión 2: casilla única = ambas
            else if (ALLERGY_CLASSES.some((x) => x[0] === c)) addCl(c);
          });
          const paciente = {
            nombre: txt(P.nombre, 120),
            edad: nul(P.edad, 120, "edad"), edadMeses: nul(P.edadMeses, 1440, "edad en meses"),
            sexo: P.sexo === "F" || P.sexo === "M" ? P.sexo : "",
            pesoKg: nul(P.pesoKg, 500, "peso"), tallaCm: nul(P.tallaCm, 300, "talla"), tfg: nul(P.tfg, 250, "TFG"),
            embarazo: P.embarazo === true, lactancia: P.lactancia === true, hepatopatia: P.hepatopatia === true,
            alergias: { clases, texto: txt(P.alergias && P.alergias.texto, 300) }
          };
          if (!Array.isArray(obj.items) || obj.items.length < 1 || obj.items.length > 20) return fail("El borrador debe traer entre 1 y 20 medicamentos.");
          const items = obj.items.map((it) => {
            if (!it || typeof it !== "object" || Array.isArray(it)) throw new Error("Medicamento no válido.");
            const go = typeof it.grupoOrigen === "string" ? it.grupoOrigen : "";
            if (go && GRUPOS_ORD.indexOf(go) < 0) throw new Error("Grupo regulatorio no válido.");
            const o = {
              origenKey: txt(it.origenKey, 60), catId: txt(it.catId, 60), gen: txt(it.gen, 300), pres: txt(it.pres, 300), via: txt(it.via, 300),
              dosis: txt(it.dosis, 300), mgToma: num(it.mgToma, 100000, "mg por toma"), freqH: num(it.freqH, 168, "intervalo"), dias: num(it.dias, 365, "días"),
              cant: num(it.cant, 999, "cantidad"), unidad: txt(it.unidad, 300), ind: txt(it.ind, 300), sig: txt(it.sig, 300), grupoOrigen: go
            };
            if (!o.gen && !o.catId) throw new Error("Medicamento sin nombre.");
            return o;
          });
          const alertas = Array.isArray(obj.alertasOrigen) ? obj.alertasOrigen.slice(0, 20).map((x) => txt(x, 300)).filter(Boolean) : [];
          const D = obj.diagnostico && typeof obj.diagnostico === "object" ? obj.diagnostico : {};
          const S = obj.signos && typeof obj.signos === "object" ? obj.signos : {};
          return {
            ok: true,
            b: {
              formato: "ra-receta-borrador", version: obj.version, id: obj.id,
              creado: new Date(creado).toISOString(), expira: new Date(expira).toISOString(),
              origen: { app: og.app, nombre: txt(og.nombre, 80), version: txt(og.version, 20), protocolo: txt(og.protocolo, 80) },
              paciente, diagnostico: { texto: txt(D.texto, 300), cie10: txt(D.cie10, 20) },
              signos: { ta: txt(S.ta, 20), fc: txt(S.fc, 20), temp: txt(S.temp, 20) },
              items, indicaciones: txtML(obj.indicaciones, 2000), alertasOrigen: alertas
            }
          };
        } catch (e) {
          return fail(e && e.message ? e.message : "Borrador no válido.");
        }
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
      }

      function mapBorradorItem(it, app) {
        let cat = null, via = "libre";
        if (it.catId && CAT_MAP.has(it.catId) && catCompatible(CAT_MAP.get(it.catId), it)) { cat = CAT_MAP.get(it.catId); via = "catalogo"; }
        if (!cat) {
          const keys = [it.origenKey, it.catId].filter(Boolean);
          for (let i = 0; i < keys.length && !cat; i++) {
            const k = app + ":" + keys[i];
            if (Object.prototype.hasOwnProperty.call(RX_ALIAS, k) && CAT_MAP.has(RX_ALIAS[k])) { cat = CAT_MAP.get(RX_ALIAS[k]); via = "alias"; }
          }
        }
        if (!cat) { const c = catPorNombre(it.gen); if (c) { cat = c; via = "nombre"; } }
        const frac = grupoMasRestrictivo(cat ? cat.frac : "", it.grupoOrigen) || "IV";
        const item = {
          catId: cat ? cat.id : null, gen: cat ? cat.gen : it.gen, pres: it.pres, via: it.via, dosis: it.dosis,
          mgToma: it.mgToma, freqH: it.freqH, dias: it.dias, cant: it.cant, ind: it.ind,
          frac, ab: !!(cat && cat.ab), libre: !cat
        };
        if (it.origenKey) item.origenKey = it.origenKey;
        if (it.sig) item.sigOrigen = it.sig;
        return { item, via, noImportado: frac === "I" ? "Grupo I, recetario especial COFEPRIS" : "", incompleto: itemIncompleto(item) };
      }

      function prepararImportacion(b) {
        const listos = [], noImportados = [];
        b.items.forEach((it) => {
          const m = mapBorradorItem(it, b.origen.app);
          if (m.noImportado) noImportados.push({ gen: m.item.gen || it.gen, motivo: m.noImportado }); else listos.push(m);
        });
        return {
          listos, noImportados,
          ctx: {
            app: b.origen.app, appNombre: BORR_APPS[b.origen.app], protocolo: b.origen.protocolo, borradorId: b.id,
            paciente: b.paciente, alertasOrigen: b.alertasOrigen, noImportados
          }
        };
      }

      function matchPacienteBorrador(b, lista) {
        const key = (s) => foldGen(s).split(" ").filter(Boolean).sort().join(" ");
        const k = key(b && b.paciente ? b.paciente.nombre : "");
        if (!k) return { tipo: "ninguno", lista: [] };
        const hits = (lista || []).filter((p) => key((p.nombres || "") + " " + (p.apellidos || "")) === k);
        return { tipo: hits.length === 1 ? "unico" : hits.length > 1 ? "varios" : "ninguno", lista: hits };
      }

      function precargaPaciente(bp) {
        const toks = String(bp.nombre || "").split(/\s+/).filter(Boolean);
        let nombres = String(bp.nombre || ""), apellidos = "";
        if (toks.length >= 3) { nombres = toks.slice(0, toks.length - 2).join(" "); apellidos = toks.slice(-2).join(" "); }
        else if (toks.length === 2) { nombres = toks[0]; apellidos = toks[1]; }
        const edad = bp.edad > 0 ? String(bp.edad) : (bp.edadMeses > 0 ? String(Math.floor(bp.edadMeses / 12)) : "");
        return {
          id: "", nombres, apellidos, sexo: bp.sexo || "", edad, fechaNac: "", peso: bp.pesoKg ? String(bp.pesoKg) : "", talla: bp.tallaCm ? String(bp.tallaCm) : "",
          telefono: "", tfg: bp.tfg ? bp.tfg : null, hepatopatia: !!bp.hepatopatia, embarazo: !!bp.embarazo, lactancia: !!bp.lactancia,
          alergiasTexto: bp.alergias.texto, alergiasClases: bp.alergias.clases.slice(), avisoPrivacidadFecha: ""
        };
      }

      /* Unión de datos de la bóveda y del borrador: lo más conservador para las alertas. */
      function pxUnion(px, bp) {
        const p = px || {};
        const pCls = Array.isArray(p.alergiasClases) ? p.alergiasClases : [];
        const bCls = bp && bp.alergias ? bp.alergias.clases : [];
        const clases = pCls.slice();
        bCls.forEach((c) => { if (clases.indexOf(c) < 0) clases.push(c); });
        const t1 = String(p.alergiasTexto || "").trim(), t2 = bp && bp.alergias ? String(bp.alergias.texto || "").trim() : "";
        const texto = !t2 || t1.toLowerCase().indexOf(t2.toLowerCase()) >= 0 ? t1 : (t1 ? t1 + "; " + t2 : t2);
        const pT = p.tfg !== null && p.tfg !== undefined && p.tfg !== "" && Number.isFinite(Number(p.tfg)) ? Number(p.tfg) : null;
        const bT = bp && bp.tfg > 0 ? bp.tfg : null;
        const tfs = [pT, bT].filter((x) => x !== null);
        const tfg = tfs.length ? Math.min.apply(null, tfs) : null;
        const lbl = (c) => (ALLERGY_CLASSES.find((x) => x[0] === c) || [c, c])[1];
        const diffs = [];
        const nuevas = bCls.filter((c) => pCls.indexOf(c) < 0);
        if (nuevas.length) diffs.push("alergias: " + nuevas.map(lbl).join(", "));
        if (t2 && texto !== t1) diffs.push("alergia escrita: " + t2);
        if (bp && bp.embarazo && !p.embarazo) diffs.push("embarazo");
        if (bp && bp.lactancia && !p.lactancia) diffs.push("lactancia");
        if (bp && bp.hepatopatia && !p.hepatopatia) diffs.push("hepatopatía");
        if (bT !== null && (pT === null || bT < pT)) diffs.push("TFG " + bT);
        return { clases, texto, embarazo: !!(p.embarazo || (bp && bp.embarazo)), lactancia: !!(p.lactancia || (bp && bp.lactancia)), hepatopatia: !!(p.hepatopatia || (bp && bp.hepatopatia)), tfg, diffs };
      }
      function effectivePx(px) {
        if (!rxImportCtx || !rxImportCtx.paciente) return px;
        const bp = rxImportCtx.paciente, u = pxUnion(px, bp);
        const edadB = bp.edad > 0 ? bp.edad : (bp.edadMeses > 0 ? Math.floor(bp.edadMeses / 12) : undefined);
        return Object.assign({}, px || {}, {
          alergiasClases: u.clases, alergiasTexto: u.texto, embarazo: u.embarazo, lactancia: u.lactancia, hepatopatia: u.hepatopatia,
          tfg: u.tfg === null ? undefined : u.tfg,
          edad: px && px.edad !== "" && px.edad != null ? px.edad : edadB,
          peso: px && px.peso ? px.peso : (bp.pesoKg || undefined)
        });
      }

      function importBorrador(b, sel) {
        if (!vaultDek) { showToast("Abre tu bóveda para revisarla."); return false; }
        const nuevo = sel === "__nuevo__";
        if (!nuevo && !statePacientes.some((p) => p.id === sel)) { showToast("Elige o crea al paciente antes de importar."); return false; }
        const plan = prepararImportacion(b);
        if (!plan.listos.length) { showToast("No hay medicamentos que se puedan importar."); return false; }
        clearInbox(); // el borrador se borra al importar, antes de emitir
        rxDraftItems = rxDraftItems.concat(plan.listos.map((m) => m.item));
        rxImportCtx = plan.ctx; volverCtx = null; impBorrador = null;
        if (b.diagnostico.texto && !$("rx-diag").value.trim()) $("rx-diag").value = b.diagnostico.texto;
        if (b.diagnostico.cie10 && !$("rx-cie10").value.trim()) $("rx-cie10").value = b.diagnostico.cie10;
        if (b.signos.ta && !$("rx-ta").value.trim()) $("rx-ta").value = b.signos.ta;
        if (b.signos.fc && !$("rx-fc").value.trim()) $("rx-fc").value = b.signos.fc;
        if (b.signos.temp && !$("rx-temp").value.trim()) $("rx-temp").value = b.signos.temp;
        if (b.indicaciones && !$("rx-indic").value.trim()) $("rx-indic").value = b.indicaciones;
        activePxId = nuevo ? null : sel; // nunca se guarda un paciente solo: «nuevo» abre el formulario precargado
        $("modal-importar").classList.remove("open");
        renderAll();
        if (nuevo) { fillPxForm(precargaPaciente(b.paciente)); setTab("pacientes"); showToast("Revisa los datos del paciente y guárdalo; después emite la receta."); }
        else { setTab("receta"); showToast(plan.noImportados.length ? "Receta importada. Hay medicamentos que no se importaron." : "Receta importada. Revísala antes de emitir."); }
        return true;
      }

      function completarItem(idx) {
        const it = rxDraftItems[idx];
        if (!it) return;
        const cat = it.catId ? CAT_MAP.get(it.catId) : null;
        if (cat) openCatEditor(cat, it, idx); else openFreeMedEditor(it, idx);
      }

      function minutosRestantes(b) { return Math.max(1, Math.ceil((Date.parse(b.expira) - Date.now()) / 60000)); }

      function renderImportSheet() {
        const b = impBorrador;
        if (!b) return;
        const bp = b.paciente;
        const plan = prepararImportacion(b);
        $("imp-aviso").textContent = "Revisa antes de importar. Nada se emite solo y el borrador se borra al importar o descartar. Vence en " + minutosRestantes(b) + " min.";
        $("imp-origen").innerHTML = `<div><strong>${esc(BORR_APPS[b.origen.app])}</strong>${b.origen.version ? " · v" + esc(b.origen.version) : ""}</div>` +
          (b.origen.protocolo ? `<div class="muted">Protocolo: ${esc(b.origen.protocolo)}</div>` : "") +
          (b.diagnostico.texto ? `<div class="muted">Diagnóstico: ${esc(b.diagnostico.texto)}${b.diagnostico.cie10 ? " (" + esc(b.diagnostico.cie10) + ")" : ""}</div>` : "");
        const edadTxt = bp.edad ? bp.edad + " años" : (bp.edadMeses ? bp.edadMeses + " meses" : "edad sin dato");
        const lbl = (c) => (ALLERGY_CLASSES.find((x) => x[0] === c) || [c, c])[1];
        const flags = [];
        if (bp.embarazo) flags.push("Embarazo");
        if (bp.lactancia) flags.push("Lactancia");
        if (bp.hepatopatia) flags.push("Hepatopatía");
        if (bp.tfg) flags.push("TFG " + bp.tfg);
        const alg = bp.alergias.clases.map(lbl).concat(bp.alergias.texto ? [bp.alergias.texto] : []).join(", ");
        $("imp-px-resumen").innerHTML = `<div><strong>${esc(bp.nombre || "Sin nombre")}</strong> · ${esc(edadTxt)}${bp.sexo ? " · " + esc(bp.sexo) : ""}${bp.pesoKg ? " · " + esc(bp.pesoKg) + " kg" : ""}${bp.tallaCm ? " · " + esc(bp.tallaCm) + " cm" : ""}</div>` +
          `<div class="muted">Alergias: ${esc(alg || "ninguna indicada")}${flags.length ? " · " + esc(flags.join(", ")) : ""}</div>`;
        const mt = matchPacienteBorrador(b, statePacientes);
        const sel = $("imp-px");
        sel.innerHTML = "";
        const opt = (v, t) => { const o = document.createElement("option"); o.value = v; o.textContent = t; sel.appendChild(o); };
        opt("", "Elegir paciente de la bóveda…");
        statePacientes.forEach((p) => opt(p.id, (p.nombres + " " + p.apellidos).trim()));
        opt("__nuevo__", "Crear paciente nuevo con estos datos");
        sel.value = mt.tipo === "unico" ? mt.lista[0].id : (mt.tipo === "ninguno" ? "__nuevo__" : "");
        $("imp-match").innerHTML = mt.tipo === "unico"
          ? `<div class="alert ok">Coincide por nombre con <strong>${esc((mt.lista[0].nombres + " " + mt.lista[0].apellidos).trim())}</strong>. Confirma que es la misma persona o elige otro paciente.</div>`
          : mt.tipo === "varios"
            ? `<div class="alert warn">Hay ${mt.lista.length} pacientes con ese nombre en la bóveda: elige el correcto.</div>`
            : `<div class="alert warn">No hay un paciente con ese nombre. Puedes elegir uno o crear uno nuevo: se abre el formulario y tú lo guardas.</div>`;
        const host = $("imp-items");
        host.innerHTML = "";
        plan.listos.forEach((m) => {
          const it = m.item;
          const el = document.createElement("div");
          el.className = "list-item";
          const orig = m.via === "libre" ? '<span class="badge warn">Libre · sin verificación de alertas</span>' : '<span class="badge ok">Catálogo</span>';
          const gr = it.frac === "II" || it.frac === "III" ? `<span class="badge warn">Grupo ${esc(it.frac)}</span>` : "";
          el.innerHTML = `<div class="sec-head"><strong>${esc(it.gen)}</strong><div class="btn-row">${orig}${gr}${m.incompleto ? '<span class="badge warn">Por completar</span>' : ""}</div></div>` +
            `<div class="muted">${esc(it.pres || "sin presentación")} · ${esc(it.dosis || "sin dosis")} · Vía ${esc(it.via || "—")} · c/${esc(it.freqH > 0 ? it.freqH : "—")} h x ${esc(it.dias > 0 ? it.dias : "—")} días · Surtir ${esc(it.cant > 0 ? it.cant : "—")}</div>` +
            (it.sigOrigen ? `<div class="muted">Texto de la app: «${esc(it.sigOrigen)}»</div>` : "");
          host.appendChild(el);
        });
        plan.noImportados.forEach((n) => {
          const el = document.createElement("div");
          el.className = "alert danger";
          el.innerHTML = `<strong>No importado:</strong> ${esc(n.gen)}: ${esc(n.motivo)}.`;
          host.appendChild(el);
        });
        const ah = $("imp-alertas");
        ah.innerHTML = "";
        b.alertasOrigen.forEach((t) => { const d = document.createElement("div"); d.className = "alert warn"; d.textContent = "Desde " + BORR_APPS[b.origen.app] + ": " + t; ah.appendChild(d); });
        $("btn-imp-ok").disabled = plan.listos.length === 0;
      }

      function openImportSheet() {
        if (!vaultDek) { showToast("Abre tu bóveda para revisarla."); return; }
        const rd = readInbox();
        if (!rd.ok) { showToast(rd.vacio ? "No hay receta pendiente." : "El borrador no es válido y se borró: " + rd.motivo); renderInboxUi(); return; }
        impBorrador = rd.b;
        renderImportSheet();
        $("modal-importar").classList.add("open");
      }

      $("btn-imp-close").addEventListener("click", () => { $("modal-importar").classList.remove("open"); impBorrador = null; renderInboxUi(); });
      $("btn-imp-descartar").addEventListener("click", () => {
        clearInbox(); impBorrador = null;
        $("modal-importar").classList.remove("open");
        renderInboxUi();
        showToast("Borrador descartado y borrado.");
      });
      $("btn-imp-ok").addEventListener("click", () => {
        if (!impBorrador) return;
        const sel = $("imp-px").value;
        if (!sel) { showToast("Elige o crea al paciente para continuar."); return; }
        importBorrador(impBorrador, sel);
      });

      function renderInboxUi() {
        const unlocked = !!vaultDek;
        const rd = readInbox();
        if (!rd.ok) {
          if (importHashPending) {
            importHashPending = false;
            showToast(rd.vacio ? "No hay receta pendiente. Puede haber caducado (10 min): emítela de nuevo desde la app." : "El borrador no es válido y se borró: " + rd.motivo);
          } else if (!rd.vacio) showToast("El borrador de receta no es válido y se borró: " + rd.motivo);
        }
        const nombre = rd.ok ? BORR_APPS[rd.b.origen.app] : "";
        const aviso = rd.ok && !unlocked ? `<div class="alert warn"><strong>Hay una receta de ${esc(nombre)} esperando.</strong> Abre tu bóveda para revisarla.</div>` : "";
        $("inbox-aviso-unlock").innerHTML = aviso;
        $("inbox-aviso-rx").innerHTML = aviso;
        const open = $("inbox-aviso-open");
        if (rd.ok && unlocked) {
          open.className = "card";
          open.innerHTML = `<div class="sec-head"><h3><svg class="ic gold"><use href="#i-rx"/></svg> Receta pendiente</h3><span class="badge warn">Vence en ${minutosRestantes(rd.b)} min</span></div>` +
            `<p class="muted">${esc(nombre)} mandó una receta para revisar y emitir aquí.</p>` +
            `<button type="button" class="btn btn-primary" id="btn-inbox-revisar">Revisar y importar</button>`;
          $("btn-inbox-revisar").onclick = openImportSheet;
        } else { open.className = "hidden"; open.innerHTML = ""; }

        const card = $("rx-origen-card");
        const parts = [];
        if (unlocked && rd.ok) parts.push(`<div class="alert warn">Receta pendiente de <strong>${esc(nombre)}</strong>. Vence en ${minutosRestantes(rd.b)} min.</div><button type="button" class="btn btn-primary btn-sm" id="btn-origen-revisar">Revisar y importar</button>`);
        if (unlocked && rxImportCtx) {
          parts.push(`<div class="alert ok">Importada desde <strong>${esc(rxImportCtx.appNombre)}</strong>${rxImportCtx.protocolo ? " (" + esc(rxImportCtx.protocolo) + ")" : ""}. Las alertas usan también los datos que mandó (alergias, embarazo, lactancia, hepatopatía y TFG).</div>`);
          rxImportCtx.noImportados.forEach((n) => parts.push(`<div class="alert danger"><strong>No importado:</strong> ${esc(n.gen)}: ${esc(n.motivo)}.</div>`));
          const px = statePacientes.find((p) => p.id === activePxId) || null;
          const u = px ? pxUnion(px, rxImportCtx.paciente) : null;
          if (u && u.diffs.length) parts.push(`<div class="alert warn">El borrador trae datos que la ficha no tiene: ${esc(u.diffs.join("; "))}.</div><button type="button" class="btn btn-secondary btn-sm" id="btn-origen-actualizar">Actualizar paciente</button>`);
          parts.push(`<button type="button" class="btn btn-secondary btn-sm" id="btn-origen-quitar">Quitar datos del borrador</button>`);
        }
        if (unlocked && volverCtx && volverUrl(volverCtx.app)) parts.push(`<div class="alert ok">Receta emitida desde <strong>${esc(BORR_APPS[volverCtx.app])}</strong>.</div><button type="button" class="btn btn-primary btn-sm" id="btn-origen-volver"><svg class="ic"><use href="#i-back"/></svg> Volver a ${esc(BORR_APPS[volverCtx.app])}</button>`);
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
        if (importHashPending && rd.ok && unlocked) { importHashPending = false; openImportSheet(); }
      }

"""
rep("""      /* --------------------------------------------------- Guarda del autodiagnóstico (v1.3.1) */""",
    JS_BLOCK + """      /* --------------------------------------------------- Guarda del autodiagnóstico (v1.3.1) */""")

# ---------------------------------------------------------------- arranque: #importar
rep("""      renderAll();
    })();
  </script>""", """      importHashPending = window.location.hash === "#importar";
      if (window.location.hash) { try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {} } // el hash solo avisa: no lleva datos
      window.addEventListener("hashchange", () => {
        if (window.location.hash !== "#importar") return;
        importHashPending = true;
        try { history.replaceState(null, "", window.location.pathname + window.location.search); } catch (_) {}
        renderAll();
      });
      renderAll();
    })();
  </script>""")

# ---------------------------------------------------------------- pruebas 58-66
TESTS = r"""        /* v1.5 · Recetar desde las especialidades */
        const mkBorr = (over) => Object.assign({
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_TEST1234",
          creado: new Date().toISOString(), expira: new Date(Date.now() + INBOX_TTL_MS).toISOString(),
          origen: { app: "mg", nombre: "MG Assist", version: "1.5.6", protocolo: "faringo" },
          paciente: { nombre: "PacienteBorradorSecreto ApellidoBorrador", edad: 34, edadMeses: null, sexo: "F", pesoKg: 70, tallaCm: 165, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: "" } },
          diagnostico: { texto: "Faringitis", cie10: "J02.9" }, signos: { ta: "", fc: "", temp: "" },
          items: [{ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Amoxicilina", pres: "cápsulas de 500 mg", via: "oral", dosis: "1 cápsula (500 mg)", mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: "cápsulas", ind: "", sig: "1 cápsula cada 12 h", grupoOrigen: "" }],
          indicaciones: "", alertasOrigen: []
        }, over || {});
        const mkIt = (o) => Object.assign({ origenKey: "", catId: "", gen: "", pres: "", via: "", dosis: "", mgToma: 0, freqH: 0, dias: 0, cant: 0, unidad: "", ind: "", sig: "", grupoOrigen: "" }, o || {});
        const fullIt = { pres: "tab 500 mg", via: "oral", dosis: "1 tab", mgToma: 500, freqH: 8, dias: 5, cant: 15 };

        t("58. validateBorrador rechaza formato, versión, caducado, más de 32 KB, 0 o 21 medicamentos, números negativos, no finitos o en texto, app desconocida y JSON roto", () => {
          const malo = (o) => !validateBorrador(o).ok;
          const it = mkBorr().items[0];
          const pasado = new Date(Date.now() - 1000).toISOString();
          return validateBorrador(mkBorr()).ok && validateBorrador(JSON.stringify(mkBorr())).ok &&
            malo(mkBorr({ formato: "otro" })) && malo(mkBorr({ version: "2.0.0" })) && malo(mkBorr({ expira: pasado })) && validateBorrador(mkBorr({ expira: pasado })).caducado === true &&
            malo(JSON.stringify(mkBorr({ indicaciones: "x".repeat(40000) }))) && malo(mkBorr({ items: [] })) && malo(mkBorr({ items: new Array(21).fill(it) })) && validateBorrador(mkBorr({ items: new Array(20).fill(it) })).ok &&
            malo(mkBorr({ items: [Object.assign({}, it, { dias: -1 })] })) && malo(mkBorr({ items: [Object.assign({}, it, { cant: NaN })] })) && malo(mkBorr({ items: [Object.assign({}, it, { freqH: Infinity })] })) && malo(mkBorr({ items: [Object.assign({}, it, { dias: "5" })] })) &&
            malo(mkBorr({ items: [Object.assign({}, it, { grupoOrigen: "X" })] })) && malo(mkBorr({ origen: { app: "evil" } })) && malo(mkBorr({ origen: { app: "__proto__" } })) && malo("{no es json") && malo(null) && malo([]);
        });

        t("59. Lista blanca: descarta fecha de nacimiento, CURP, expediente, teléfono y campos extra; recorta a 300 y 2000, quita caracteres de control y filtra clases de alergia", () => {
          const sucio = mkBorr({ folio: "FOLIOCENTINELA", curp: "CURPCENTINELA" });
          sucio.paciente = Object.assign({}, sucio.paciente, { fechaNac: "1990-01-01", curp: "CURPCENTINELA", telefono: "5551234567", expediente: "EXPCENTINELA", correo: "a@b.mx", alergias: { clases: ["betalactamico", "inventada", 5, "sulfonamida"], texto: "polvo\u0007" + "y".repeat(400) } });
          sucio.items = [Object.assign({}, sucio.items[0], { gen: "Amoxi\u0000cilina" + "z".repeat(400), extra: "EXTRACENTINELA", fechaNac: "1990-01-01" })];
          sucio.indicaciones = "linea1\nlinea2" + "w".repeat(3000);
          const v = validateBorrador(sucio);
          if (!v.ok) return false;
          const s = JSON.stringify(v.b);
          return !/CENTINELA|1990-01-01|5551234567|a@b\.mx/.test(s) && v.b.items[0].gen.length === 300 && !/[\u0000-\u001F]/.test(v.b.items[0].gen) &&
            v.b.indicaciones.length === 2000 && v.b.indicaciones.indexOf("\n") === 6 && v.b.paciente.alergias.texto.length === 300 &&
            v.b.paciente.alergias.clases.join() === "betalactamico_penicilina,betalactamico_cefalosporina,sulfonamida" &&
            Object.keys(v.b).sort().join() === "alertasOrigen,creado,diagnostico,expira,formato,id,indicaciones,items,origen,paciente,signos,version" && Object.keys(v.b.items[0]).indexOf("extra") < 0;
        });

        t("60. Mapeo al catálogo: catId exacto, alias RX_ALIAS (todos existen en el catálogo), nombre normalizado único y foldGen", () => {
          const a1 = mapBorradorItem(mkIt(Object.assign({ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Amoxicilina" }, fullIt)), "mg");
          const a2 = mapBorradorItem(mkIt(Object.assign({ origenKey: "paracetamol_ped", catId: "paracetamol_ped", gen: "Paracetamol gotas" }, fullIt)), "mg");
          const a3 = mapBorradorItem(mkIt(Object.assign({ origenKey: "zzz", gen: "LOSARTÁN" }, fullIt)), "mg");
          const a4 = mapBorradorItem(mkIt(Object.assign({ origenKey: "moxi_oft", gen: "Moxifloxacino gotas", via: "oftálmica" }, fullIt, { via: "oftálmica" })), "oftalmo");
          const a5 = mapBorradorItem(mkIt(Object.assign({ origenKey: "paracetamol_ped", gen: "Paracetamol" }, fullIt)), "orl");
          const ks = Object.keys(RX_ALIAS);
          return a1.via === "catalogo" && a1.item.catId === "amoxicilina" && a1.incompleto === false && a1.item.libre === false &&
            a2.via === "alias" && a2.item.catId === "paracetamol" && a3.via === "nombre" && a3.item.catId === "losartan" &&
            a4.via === "alias" && a4.item.catId === "moxifloxacino_oftalmico" && a5.via === "alias" && a5.item.catId === "paracetamol" &&
            ks.length === 27 && ks.every((k) => Object.prototype.hasOwnProperty.call(BORR_APPS, k.split(":")[0]) && CAT_MAP.has(RX_ALIAS[k])) &&
            foldGen("  Ácido   Acetilsalicílico (AAS) ") === "acido acetilsalicilico aas" && catPorNombre("Diclofenaco") === null && catPorNombre("Diclofenaco (sistémico)").id === "diclofenaco" && catPorNombre("nombre que no existe") === null;
        });

        t("61. Sin coincidencia queda libre «sin verificación de alertas»; catId incompatible no se acepta; con campos en 0 queda «Por completar»", () => {
          const l = mapBorradorItem(mkIt(Object.assign({ origenKey: "x", gen: "Suplemento Inexistente QWZ" }, fullIt)), "mg");
          const inc = mapBorradorItem(mkIt({ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Losartán", pres: "tab", via: "oral", dosis: "1", freqH: 8, dias: 5, cant: 5 }), "mg");
          const falta = mapBorradorItem(mkIt({ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Amoxicilina", sig: "texto original" }), "mg");
          const viaMala = mapBorradorItem(mkIt(Object.assign({ origenKey: "losartan", catId: "losartan", gen: "Losartán" }, fullIt, { via: "intravenosa" })), "mg");
          return l.via === "libre" && l.item.catId === null && l.item.libre === true && l.item.frac === "IV" && l.noImportado === "" &&
            evalRecetaAlerts([l.item], null).yellow.some((x) => /sin verificación de alertas/.test(x)) &&
            inc.item.catId === "losartan" && falta.incompleto === true && falta.item.sigOrigen === "texto original" && falta.item.freqH === 0 &&
            viaMala.via !== "catalogo" && itemIncompleto(falta.item) && !itemIncompleto(l.item) &&
            validateRisArt29({ pacienteNombre: "A B", diagnostico: "D", fecha: "2026-12-04" }, { nombre: "Dr", cedula: "1", domicilio: "D" }, [falta.item]).length > 0;
        });

        t("62. Grupo más restrictivo gana (I > II > III > IV > V) y el Grupo I no se importa", () => {
          const tr = mapBorradorItem(mkIt(Object.assign({ origenKey: "tramadol", catId: "tramadol", gen: "Tramadol", grupoOrigen: "IV" }, fullIt)), "mg");
          const pa = mapBorradorItem(mkIt(Object.assign({ origenKey: "paracetamol", catId: "paracetamol", gen: "Paracetamol", grupoOrigen: "III" }, fullIt)), "mg");
          const mo = mapBorradorItem(mkIt(Object.assign({ origenKey: "morfina_vo", catId: "morfina_vo", gen: "Morfina", grupoOrigen: "" }, fullIt)), "anest");
          const li = mapBorradorItem(mkIt(Object.assign({ origenKey: "q", gen: "Sustancia Libre QWZ", grupoOrigen: "I" }, fullIt)), "mg");
          const plan = prepararImportacion(validateBorrador(mkBorr({ origen: { app: "anest", nombre: "Anest Assist", version: "1.7", protocolo: "" }, items: [Object.assign(mkIt(), fullIt, { origenKey: "morfina_vo", catId: "morfina_vo", gen: "Morfina" }), mkBorr().items[0]] })).b);
          return tr.item.frac === "II" && pa.item.frac === "III" && mo.item.frac === "I" && /Grupo I/.test(mo.noImportado) && /COFEPRIS/.test(mo.noImportado) && /Grupo I/.test(li.noImportado) &&
            grupoMasRestrictivo("IV", "II") === "II" && grupoMasRestrictivo("V", "") === "V" && grupoMasRestrictivo("", "") === "" && grupoMasRestrictivo("III", "I") === "I" &&
            plan.listos.length === 1 && plan.noImportados.length === 1 && plan.listos[0].item.catId === "amoxicilina";
        });

        t("63. Alertas con la unión de datos bóveda + borrador: alergias, embarazo, lactancia, hepatopatía y TFG menor; aviso de diferencias", () => {
          const sv = rxImportCtx;
          try {
            const px = normalizePaciente({ nombres: "A", apellidos: "B", tfg: 90 });
            const bp = { nombre: "A B", edad: 80, edadMeses: null, sexo: "F", pesoKg: 45, tallaCm: null, tfg: 40, embarazo: true, lactancia: true, hepatopatia: true, alergias: { clases: ["betalactamico_penicilina", "betalactamico_cefalosporina"], texto: "mariscos" } };
            const u = pxUnion(px, bp);
            rxImportCtx = null;
            const sinCtx = effectivePx(px) === px;
            rxImportCtx = { paciente: bp, alertasOrigen: [], appNombre: "MG Assist" };
            const ep = effectivePx(px);
            const ev = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }, { catId: "ketorolaco", gen: "Ketorolaco" }, { catId: "losartan", gen: "Losartán" }], ep);
            const evSolo = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }], px);
            const sinPx = effectivePx(null);
            const menorBoveda = pxUnion(normalizePaciente({ nombres: "A", apellidos: "B", tfg: 30 }), bp).tfg;
            return sinCtx && u.clases.length === 2 && u.tfg === 40 && menorBoveda === 30 && u.embarazo && u.lactancia && u.hepatopatia && u.diffs.length === 6 &&
              ep.alergiasClases.indexOf("betalactamico_penicilina") >= 0 && /mariscos/.test(ep.alergiasTexto) && ev.hasClassAllergy && ev.red.some((x) => /RENAL.*Ketorolaco.*TFG 40/.test(x)) && ev.red.some((x) => /EMBARAZO.*Losart/.test(x)) &&
              !evSolo.hasClassAllergy && sinPx.embarazo === true && sinPx.tfg === 40 && pxUnion(px, { alergias: { clases: [], texto: "" }, tfg: null }).diffs.length === 0;
          } finally { rxImportCtx = sv; }
        });

        t("64. El borrador se borra al importar, descartar, bloquear y caducar; un borrador roto o vencido se elimina al leerlo", () => {
          const mem = memSnapshot();
          try {
            const poner = (o) => sessionStorage.setItem(INBOX_KEY, JSON.stringify(o || mkBorr()));
            poner();
            const leido = readInbox().ok === true;
            clearInbox();
            const trasClear = sessionStorage.getItem(INBOX_KEY) === null;
            poner(); rxImportCtx = { app: "mg" }; volverCtx = { app: "mg" };
            lockVault("prueba-64");
            const trasLock = sessionStorage.getItem(INBOX_KEY) === null && rxImportCtx === null && volverCtx === null;
            poner(mkBorr({ expira: new Date(Date.now() - 5000).toISOString() }));
            const venc = readInbox();
            const trasVenc = venc.ok === false && venc.caducado === true && sessionStorage.getItem(INBOX_KEY) === null;
            sessionStorage.setItem(INBOX_KEY, "{roto");
            const roto = readInbox().ok === false && sessionStorage.getItem(INBOX_KEY) === null;
            poner(mkBorr({ expira: new Date(Date.now() - 5000).toISOString() }));
            inboxSweep();
            const trasSweep = sessionStorage.getItem(INBOX_KEY) === null;
            return leido && trasClear && trasLock && trasVenc && roto && trasSweep && INBOX_KEY === "ra_v1_receta_inbox" && !Object.keys(localStorage).includes(INBOX_KEY);
          } finally { memRestore(mem); renderAll(); }
        });

        await ta("65. Importar y emitir: el borrador se borra antes de emitir, la receta queda cifrada (registro 1.1.0 con origen) y el nombre no aparece en claro en localStorage", () => scratch("frase-borrador-10", async () => {
          const tab = (document.querySelector(".nav-btn.active") || { dataset: { tab: "inicio" } }).dataset.tab;
          const campos = ["rx-diag", "rx-cie10", "rx-ta", "rx-fc", "rx-temp", "rx-indic"], prev = campos.map((id) => $(id).value);
          const svItems = rxDraftItems, svCtx = rxImportCtx, svVolver = volverCtx;
          try {
            const pxB = normalizePaciente({ nombres: "PacienteBorradorSecreto", apellidos: "ApellidoBorrador" });
            await persistSection("pacientes", [pxB]);
            statePacientes = [pxB];
            rxDraftItems = [];
            sessionStorage.setItem(INBOX_KEY, JSON.stringify(mkBorr()));
            const rd = readInbox();
            const importado = importBorrador(rd.b, pxB.id);
            const borrado = sessionStorage.getItem(INBOX_KEY) === null;
            const ctxOk = !!rxImportCtx && rxImportCtx.app === "mg" && rxDraftItems.length === 1 && activePxId === pxB.id;
            const rec = buildRecetaRecord({ folioNum: stateRecetas.nextFolio, px: pxB, medico: mkMed, diagnostico: "Faringitis", items: rxDraftItems, origen: { app: rxImportCtx.app, borradorId: rxImportCtx.borradorId } });
            await saveAndEmitReceta(rec);
            const raw = Object.keys(localStorage).filter((k) => k.startsWith(PREFIX)).map((k) => localStorage.getItem(k) || "").join("|") + "|" + (sessionStorage.getItem(INBOX_KEY) || "");
            const sinOrigen = buildRecetaRecord({ folioNum: 9, px: pxB, medico: mkMed, diagnostico: "Dx", items: rxDraftItems });
            return importado && borrado && ctxOk && rec.version === "1.1.0" && rec.origen.app === "mg" && rec.origen.borradorId === "b_TEST1234" && !("origen" in sinOrigen) && sinOrigen.version === "1.1.0" &&
              !raw.includes("PacienteBorradorSecreto") && !raw.includes("ApellidoBorrador") && !!localStorage.getItem(RK("recetas")) && stateRecetas.items.length === 1 &&
              buildRecetaRecord({ folioNum: 2, px: pxB, medico: mkMed, diagnostico: "Dx", items: rxDraftItems, origen: { app: "javascript:evil", borradorId: "x" } }).origen === undefined;
          } finally {
            campos.forEach((id, i) => { $(id).value = prev[i]; });
            rxDraftItems = svItems; rxImportCtx = svCtx; volverCtx = svVolver;
            clearInbox(); setTab(tab);
          }
        }));

        t("66. Paciente: propone si hay una sola coincidencia, pide elegir si hay varias, precarga para crear; «Volver a la app» solo con ids de la lista fija; el registro 1.0.0 y 1.1.0 se leen", () => {
          const lista = [{ id: "1", nombres: "Ana María", apellidos: "Ruiz López" }, { id: "2", nombres: "Luis", apellidos: "Pérez" }, { id: "3", nombres: "luis", apellidos: "PEREZ" }];
          const m = (n) => matchPacienteBorrador({ paciente: { nombre: n } }, lista);
          const pre = precargaPaciente({ nombre: "María Fernanda Pérez Gómez", edad: null, edadMeses: 30, sexo: "F", pesoKg: 12, tallaCm: null, tfg: null, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: ["sulfonamida"], texto: "x" } });
          return m("RUIZ lópez ana maría").tipo === "unico" && m("RUIZ lópez ana maría").lista[0].id === "1" && m("Luis Pérez").tipo === "varios" && m("Luis Pérez").lista.length === 2 &&
            m("Persona Nueva").tipo === "ninguno" && m("").tipo === "ninguno" &&
            pre.nombres === "María Fernanda" && pre.apellidos === "Pérez Gómez" && pre.edad === "2" && pre.peso === "12" && pre.id === "" && pre.alergiasClases.join() === "sulfonamida" && pre.tfg === null &&
            volverUrl("mg") === "../mg/" && volverUrl("anest") === "../anest/" && volverUrl("receta") === null && volverUrl("mg/../x") === null && volverUrl("__proto__") === null && volverUrl("constructor") === null && volverUrl(5) === null &&
            Object.keys(BORR_APPS).join() === "mg,cx,gyo,mi,pedi,orl,oftalmo,radio,psiq,urg,geri,anest" && Object.keys(BORR_APPS).every((k) => volverUrl(k) === "../" + k + "/") &&
            recetaVersionOk({ version: "1.0.0" }) && recetaVersionOk({ version: "1.1.0" }) && !recetaVersionOk({ version: "2.0.0" }) && !recetaVersionOk(null);
        });

"""
rep("""        const passCount = res.filter((x) => x.pass).length;""", TESTS + """        const passCount = res.filter((x) => x.pass).length;""")

# ---------------------------------------------------------------- sw.js y manifest no cambian de nombre
sw = Doc("apps/receta/sw.js")
sw.rep("// sw.js — Service Worker Offline-First para Recetario v1.4", "// sw.js — Service Worker Offline-First para Recetario v1.5")
sw.rep('const CACHE_NAME = "receta-assist-v1.4";', 'const CACHE_NAME = "receta-assist-v1.5";')

# ---------------------------------------------------------------- Hub
hub = Doc("index.html")
hub.rep("""          name: "Recetario",
          appName: "Recetario",
          version: "v1.4",""", """          name: "Recetario",
          appName: "Recetario",
          version: "v1.5",""")
hub.rep('"Agenda de citas", "Logo · Sello · PDF", "57 pruebas"]', f'"Agenda de citas", "Recibe recetas de las apps", "{TOTAL} pruebas"]')

# ---------------------------------------------------------------- e2e
e = Doc("pruebas/e2e_ra.cjs")
e.rep("receta-assist-v1.4", "receta-assist-v1.5", 3)
e.rep("Recetario v1.4", "Recetario v1.5", 3)
E2E = r"""  ok('Recetario no llama al puente IA', callsAfterReceta === callsBeforeReceta);
  // Recetario v1.5: borrador ficticio de una especialidad -> #importar -> bóveda -> importar -> emitir (todo cifrado, nada en claro, sin errores)
  {
    const errsAntes = errs.length;
    const NOMBRE_F = 'Margarita FicticiaE2E';
    await recPage.evaluate((n) => {
      const ahora = Date.now();
      sessionStorage.setItem('ra_v1_receta_inbox', JSON.stringify({ formato: 'ra-receta-borrador', version: '1.0.0', id: 'b_E2ETEST01', creado: new Date(ahora).toISOString(), expira: new Date(ahora + 600000).toISOString(), origen: { app: 'mg', nombre: 'MG Assist', version: '1.5.6', protocolo: 'faringo' }, paciente: { nombre: n + ' Prueba', edad: 34, edadMeses: null, sexo: 'F', pesoKg: 70, tallaCm: 165, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: '' } }, diagnostico: { texto: 'Faringitis ficticia', cie10: 'J02.9' }, signos: { ta: '', fc: '', temp: '' }, items: [{ origenKey: 'amoxicilina', catId: 'amoxicilina', gen: 'Amoxicilina', pres: 'cápsulas de 500 mg', via: 'oral', dosis: '1 cápsula (500 mg)', mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: 'cápsulas', ind: '', sig: '1 cápsula cada 12 h por 10 días', grupoOrigen: '' }], indicaciones: 'Reposo ficticio', alertasOrigen: ['Aviso ficticio de la app'] }));
      localStorage.setItem('ra_v1_med_domicilio', 'Calle E2E 1, Centro');
    }, NOMBRE_F);
    await recPage.goto(BASE + '/apps/receta/index.html#importar');
    await recPage.waitForTimeout(900);
    const bloq = await recPage.evaluate(() => ({ inbox: !!sessionStorage.getItem('ra_v1_receta_inbox'), aviso: /Abre tu bóveda para revisarla/.test(document.getElementById('inbox-aviso-unlock').textContent), hash: location.hash }));
    ok('Recetario v1.5: con la bóveda bloqueada avisa «Abre tu bóveda para revisarla», conserva el borrador y limpia el hash', bloq.inbox && bloq.aviso && bloq.hash === '', JSON.stringify(bloq));
    await recPage.fill('#v-unlock-pass', 'frase-e2e-segura-10');
    await recPage.click('#btn-vault-unlock');
    await recPage.waitForSelector('#modal-importar.open', { timeout: 8000 });
    const hoja = await recPage.evaluate(() => ({ txt: document.getElementById('modal-importar').innerText, sel: document.getElementById('imp-px').value }));
    ok('Recetario v1.5: al abrir la bóveda aparece la hoja de importar con el paciente, el medicamento y el aviso ámbar', /Margarita FicticiaE2E/.test(hoja.txt) && /Amoxicilina/.test(hoja.txt) && /Aviso ficticio de la app/.test(hoja.txt) && hoja.sel === '__nuevo__', hoja.sel);
    await recPage.click('#btn-imp-ok');
    await recPage.waitForTimeout(500);
    const trasImp = await recPage.evaluate(() => ({ inbox: sessionStorage.getItem('ra_v1_receta_inbox'), nom: document.getElementById('px-nombres').value, ape: document.getElementById('px-apellidos').value, tab: (document.querySelector('.tab-pane.active') || {}).id }));
    ok('Recetario v1.5: importar borra el borrador y abre el formulario del paciente precargado (no lo guarda solo)', trasImp.inbox === null && trasImp.nom === 'Margarita' && /FicticiaE2E/.test(trasImp.ape) && trasImp.tab === 'tab-pacientes', JSON.stringify(trasImp));
    await recPage.click('#btn-px-save');
    await recPage.waitForTimeout(500);
    await recPage.click('[data-tab="receta"]');
    await recPage.waitForTimeout(300);
    const antesEmitir = await recPage.evaluate(() => ({ items: document.getElementById('rx-items-count').textContent, diag: document.getElementById('rx-diag').value, banner: document.getElementById('rx-px-banner').textContent }));
    const [dlRx] = await Promise.all([recPage.waitForEvent('download', { timeout: 15000 }).catch(() => null), recPage.click('#btn-rx-emit-pdf')]);
    await recPage.waitForTimeout(900);
    const emitido = await recPage.evaluate(() => ({ kpi: document.getElementById('kpi-rx').textContent, volver: (document.getElementById('btn-origen-volver') || {}).textContent || '', inbox: sessionStorage.getItem('ra_v1_receta_inbox') }));
    const lsRx = await ls(recPage);
    const ssRx = await recPage.evaluate(() => Object.fromEntries(Object.keys(sessionStorage).map((k) => [k, sessionStorage.getItem(k)])));
    const enClaro = Object.entries(lsRx).concat(Object.entries(ssRx)).some(([k, v]) => typeof v === 'string' && /FicticiaE2E|Margarita/i.test(v));
    ok('Recetario v1.5: tras importar quedan 1 medicamento y el diagnóstico del borrador', antesEmitir.items === '1' && /Faringitis ficticia/.test(antesEmitir.diag) && /Margarita/.test(antesEmitir.banner), JSON.stringify(antesEmitir));
    ok('Recetario v1.5: emite la receta cifrada, el borrador sigue borrado y aparece «Volver a MG Assist»', !!dlRx && emitido.kpi === '1' && /Volver a MG Assist/.test(emitido.volver) && emitido.inbox === null && !!lsRx['ra_v1_receta_recetas'], JSON.stringify(emitido) + ' descarga=' + !!dlRx);
    ok('Recetario v1.5: ninguna clave ra_v1_* ni sessionStorage contiene el nombre ficticio en claro y no hay clave del borrador en localStorage', !enClaro && !('ra_v1_receta_inbox' in lsRx));
    await recPage.evaluate(() => { localStorage.removeItem('ra_v1_med_domicilio'); sessionStorage.removeItem('ra_v1_receta_inbox'); });
    ok('Recetario v1.5: sin errores de JavaScript durante el flujo de importar', errs.length === errsAntes, errs.slice(errsAntes).join(' ; '));
  }
"""
e.rep("  ok('Recetario no llama al puente IA', callsAfterReceta === callsBeforeReceta);\n", E2E)

# ---------------------------------------------------------------- documentación
readme = Doc("README.md")
readme.rep("receta/ Recetario v1.4     (57 pruebas, bóveda cifrada, agenda de citas,", f"receta/ Recetario v1.5     ({TOTAL} pruebas, bóveda cifrada, recibe recetas de las especialidades, agenda de citas,")

cl = Doc("CLAUDE.md")
cl.rep("| receta | Recetario | v1.4 | 57 |", f"| receta | Recetario | v1.5 | {TOTAL} |")
cl.rep("estudios, referencia y agenda de citas, RACore 1.1", "estudios, referencia, agenda de citas y recepción de recetas de las especialidades por `sessionStorage[\"ra_v1_receta_inbox\"]` (10 min), RACore 1.1")

pr = Doc("docs/PLAN-RECETARIO.md")
pr.rep("- **Siguiente:** recetar desde las especialidades.",
       "- **v1.5:** ~~hecha~~ (4 dic 2026: recibe recetas de las especialidades. El borrador `ra-receta-borrador` 1.0.0 llega por `sessionStorage[\"ra_v1_receta_inbox\"]` (10 min; nada en `localStorage` ni en respaldos) y el hash `#importar` solo avisa. Hoja «Importar» con paciente propuesto o creado con precarga (nunca se guarda solo), medicamentos mapeados al catálogo (`catId`, tabla `RX_ALIAS`, nombre único o libre «sin verificación de alertas»), grupo más restrictivo (el Grupo I no se importa), ítems «Por completar», alertas con la unión de datos bóveda + borrador, `alertasOrigen` en ámbar, registro de receta 1.1.0 con `origen` y botón «Volver a <app>»; `receta-assist-v1.5`, " + str(TOTAL) + " pruebas).\n"
       "- **Siguiente:** emisores en las especialidades (MG v1.5.6 primero; ver `docs/PLAN-RECETAR-DESDE-APPS.md`).")

pl = Doc("docs/Resident-Assist-plan.md")
pl.rep("| Recetario | `apps/receta/` | v1.4 (57 pruebas, agenda de citas cifrada", f"| Recetario | `apps/receta/` | v1.5 ({TOTAL} pruebas, recibe recetas de las especialidades (borrador en sessionStorage 10 min: importar, revisar y emitir), agenda de citas cifrada")
pl.rep("Siguiente: recetar desde las especialidades. Pendiente afinar",
       "~~**v1.5**~~ hecha (4 dic 2026: importar recetas de las especialidades por `sessionStorage[\"ra_v1_receta_inbox\"]` con TTL de 10 min, validación con lista blanca, mapeo al catálogo (`RX_ALIAS`), grupo más restrictivo, unión de datos del paciente en las alertas, registro de receta 1.1.0 con `origen` y «Volver a <app>»; " + str(TOTAL) + " pruebas). Siguiente: emisores en las especialidades (MG v1.5.6 primero). Pendiente afinar")
pl.rep("Recetario 57/57 (v1.4),", f"Recetario {TOTAL}/{TOTAL} (v1.5),")

for d in docs:
    d.save()
print("OK:", ", ".join(d.rel for d in docs))
