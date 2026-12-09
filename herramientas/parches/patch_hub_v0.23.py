# Parche reproducible Hub v0.23: Fase 3 (Clínica multiusuario E2EE, ARCO LFPDPPP + NOM-024, CFDI 4.0 y Catálogos DGIS offline).
# Decisión: docs/DECISIONES-MEDICO.md fila 117 (9 dic 2026).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML_PATH = os.path.join(ROOT, "index.html")
SW_PATH = os.path.join(ROOT, "sw.js")
OFFICIAL_CLOUD_URL = "https://residentassist-cloud.edgargm331.workers.dev"


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:90]!r}"
    return src.replace(old, new)


def patch_file(path, fn):
    with io.open(path, encoding="utf-8", newline="") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    s = fn(s)
    out = s.replace("\n", nl)
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(out)


def patch_sw(s):
    s = rep(
        s,
        'const CACHE_NAME = "resident-assist-hub-v0.22";',
        'const CACHE_NAME = "resident-assist-hub-v0.23";',
        1,
    )
    s = rep(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css", "./core/ra-cie10-1.0.js", "./core/ra-ritmo-1.0.js", "./core/ra-metrics-1.0.js", "./core/ra-e2ee-1.0.js", "./core/ra-cloud-1.0.js", "./core/ra-sync-1.0.js"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css", "./core/ra-cie10-1.0.js", "./core/ra-ritmo-1.0.js", "./core/ra-metrics-1.0.js", "./core/ra-e2ee-1.0.js", "./core/ra-cloud-1.0.js", "./core/ra-sync-1.0.js", "./core/ra-clinic-1.0.js", "./core/ra-dgis-1.0.js"];',
        1,
    )
    return s


FASE3_TAB_HTML = """      <div class="cloud-tabs" role="tablist">
        <button type="button" class="pill active" data-cl-tab="auth">1. Resident ID</button>
        <button type="button" class="pill" data-cl-tab="vault">2. Bóveda E2EE y Sync</button>
        <button type="button" class="pill" data-cl-tab="plans">3. Planes y Consultorio</button>
        <button type="button" class="pill" data-cl-tab="fase3">4. Clínica, ARCO y CFDI</button>
      </div>"""


FASE3_PANEL_HTML = """      <div class="cloud-panel" id="cl-panel-plans">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Planes MXN (Stripe México)</h4>
          <p class="cfg-help">El uso 100 % offline en un dispositivo es gratuito. Las suscripciones habilitan sincronización multi-dispositivo E2EE y Consultorio Lite.</p>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-load-plans">Actualizar planes</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-portal">Administrar suscripción</button>
          </div>
          <div id="cl-plan-msg" class="alert" style="margin-top:10px"></div>
          <div id="cl-plans-grid" class="plan-grid"></div>
        </div>
      </div>

      <div class="cloud-panel" id="cl-panel-fase3">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Clínica multiusuario E2EE (Titular / Asociado / Recepción)</h4>
          <p class="cfg-help">Las llaves de clínica viajan cifradas punto a punto (ECDH P-256). <strong>Recepción</strong> únicamente gestiona agenda operativa y jamás recibe llaves ni expedientes clínicos.</p>
          <div class="grid-2">
            <label class="field">Nombre de clínica<input type="text" id="cl-clinic-name" maxlength="80" placeholder="Clínica Médica..." /></label>
            <label class="field">Clínica activa<select id="cl-clinic-select"><option value="">Sin clínicas cargadas</option></select></label>
          </div>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-clinic-create">Crear clínica E2EE</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-clinic-refresh">Actualizar clínicas</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-clinic-test">Probar clave E2EE clínica</button>
          </div>
          <div id="cl-clinic-members" class="cloud-box" style="font-size:12.5px"></div>
          <div class="grid-2" style="margin-top:8px">
            <label class="field">Correo del integrante<input type="text" id="cl-member-email" placeholder="colega@ejemplo.mx" /></label>
            <label class="field">Rol en la clínica
              <select id="cl-member-role">
                <option value="asociado">Asociado (con llave clínica E2EE)</option>
                <option value="recepcion">Recepción (solo agenda, SIN llave E2EE)</option>
              </select>
            </label>
          </div>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-member-add">Invitar integrante</button>
          </div>
          <div id="cl-clinic-status" class="alert"></div>
        </div>

        <div class="modal-section">
          <h4>Módulo ARCO (LFPDPPP) y Bitácora NOM-024</h4>
          <p class="cfg-help">La bitácora registra únicamente acciones y hashes criptográficos (cero texto clínico legible). El borrado ARCO destruye tus sobres y metadatos en D1/R2.</p>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-audit-load">Ver bitácora NOM-024</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-arco-export">Exportar metadatos ARCO (JSON)</button>
          </div>
          <div id="cl-audit-list" class="cloud-box hidden" style="max-height:170px;overflow:auto;font-family:var(--mono);font-size:11.5px"></div>
          <div class="grid-2" style="margin-top:10px">
            <label class="field">Derecho ARCO
              <select id="cl-arco-type">
                <option value="acceso">Acceso</option>
                <option value="rectificacion">Rectificación</option>
                <option value="cancelacion">Cancelación</option>
                <option value="oposicion">Oposición</option>
              </select>
            </label>
            <label class="field">Nota no clínica (opcional)<input type="text" id="cl-arco-notes" maxlength="240" placeholder="Sin datos de pacientes" /></label>
          </div>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-arco-req">Registrar folio ARCO</button>
          </div>
          <div class="cloud-box" style="margin-top:10px">
            <label class="field" style="margin-top:0">Borrado irreversible en la nube (escribe ELIMINAR-MI-CUENTA)<input type="text" id="cl-arco-cancel-in" placeholder="ELIMINAR-MI-CUENTA" /></label>
            <div class="btn-row" style="margin-top:8px">
              <button type="button" class="btn btn-danger btn-sm" id="btn-cl-arco-cancel">Ejecutar cancelación definitiva</button>
            </div>
          </div>
          <div id="cl-arco-status" class="alert"></div>
        </div>

        <div class="modal-section">
          <h4>CFDI 4.0 (Honorarios médicos exentos de IVA)</h4>
          <p class="cfg-help">Art. 15 frac. XIV LIVA (ObjetoImp=01). Nunca incluye diagnósticos ni CIE-10. Timbrado bloqueado hasta configurar PAC autorizado.</p>
          <div class="grid-2">
            <label class="field">RFC Emisor<input type="text" id="cl-cfdi-rfc" maxlength="13" placeholder="XAXX010101000" /></label>
            <label class="field">Nombre / Razón social<input type="text" id="cl-cfdi-razon" maxlength="120" placeholder="Dr(a). Nombre..." /></label>
            <label class="field">Régimen fiscal SAT
              <select id="cl-cfdi-regimen">
                <option value="612">612 · Personas Físicas Act. Emp. y Prof.</option>
                <option value="626">626 · RESICO</option>
                <option value="605">605 · Sueldos y Salarios</option>
                <option value="601">601 · General de Ley Personas Morales</option>
              </select>
            </label>
            <label class="field">Código postal<input type="text" id="cl-cfdi-cp" maxlength="5" placeholder="38800" /></label>
            <label class="field">Uso CFDI predeterminado
              <select id="cl-cfdi-uso">
                <option value="D01">D01 · Honorarios médicos</option>
                <option value="G03">G03 · Gastos en general</option>
                <option value="S01">S01 · Sin efectos fiscales</option>
              </select>
            </label>
            <label class="field">RFC Receptor (vista previa)<input type="text" id="cl-cfdi-receptor-rfc" maxlength="13" value="XAXX010101000" /></label>
          </div>
          <label class="field" style="margin-top:8px">Honorarios MXN (vista previa)<input type="number" id="cl-cfdi-monto" min="1" max="500000" value="800" /></label>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-cfdi-save">Guardar perfil fiscal</button>
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-cfdi-preview">Vista previa CFDI 4.0</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-cfdi-timbrar">Timbrar PAC</button>
          </div>
          <div id="cl-cfdi-out" class="alert"></div>
        </div>
      </div>
    </div>
  </div>

  <!-- MODAL FASE 3 · CATALOGOS DGIS 100 % OFFLINE (CIE-9-MC, CLUES, CNIS) -->
  <div class="modal-backdrop" id="modal-dgis">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="dgis-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <div style="display:flex;align-items:center;gap:8px;min-width:0;flex-wrap:wrap">
          <h3 id="dgis-title">Catálogos DGIS Offline</h3>
          <span class="ver-pill">CIE-9-MC · CLUES · CNIS</span>
        </div>
        <button type="button" class="hbtn hbtn-round" id="btn-close-dgis" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Consulta 100 % local (sin red ni guardado automático) de procedimientos CIE-9-MC, estructura de claves CLUES y claves orientativas CNIS.</p>
      <div class="cloud-tabs" role="tablist">
        <button type="button" class="pill active" data-dgis-tab="cie9">CIE-9-MC</button>
        <button type="button" class="pill" data-dgis-tab="clues">Validador CLUES</button>
        <button type="button" class="pill" data-dgis-tab="cnis">CNIS / Cuadro Básico</button>
      </div>

      <div class="cloud-panel active" id="dgis-panel-cie9">
        <div class="cie-toolbar">
          <input type="text" id="dgis-cie9-q" placeholder="Procedimiento o código (ej. 47.01, cesárea, intubación)..." autocomplete="off" />
          <select id="dgis-cie9-esp" aria-label="Filtrar especialidad CIE-9-MC">
            <option value="">Todas las especialidades</option>
            <option value="tyo">TyO</option>
            <option value="cx">Cirugía General</option>
            <option value="gyo">Ginecología y Obstetricia</option>
            <option value="mi">Medicina Interna</option>
            <option value="urg">Urgencias</option>
            <option value="uci">UCI</option>
            <option value="anest">Anestesiología</option>
            <option value="radio">Radiología</option>
            <option value="orl">ORL</option>
            <option value="oftalmo">Oftalmología</option>
            <option value="derma">Dermatología</option>
          </select>
        </div>
        <div class="cie-meta" id="dgis-cie9-meta"></div>
        <div class="cie-list" id="dgis-cie9-results"></div>
      </div>

      <div class="cloud-panel" id="dgis-panel-clues">
        <label class="field">Código CLUES (11 caracteres: Entidad + Institución + 6 dígitos)<input type="text" id="dgis-clues-in" maxlength="11" placeholder="Ej. GTSSA001234" autocomplete="off" /></label>
        <div id="dgis-clues-out" class="alert" style="margin-top:10px"></div>
      </div>

      <div class="cloud-panel" id="dgis-panel-cnis">
        <input type="text" id="dgis-cnis-q" placeholder="Principio activo o clave (ej. Paracetamol, 010.000.0104.00)..." autocomplete="off" />
        <div class="cie-meta" id="dgis-cnis-meta"></div>
        <div class="cie-list" id="dgis-cnis-results"></div>
      </div>
    </div>
  </div>"""


FASE3_JS = """        if (e.key === "Escape" && $("modal-cloud") && $("modal-cloud").classList.contains("open")) {
          closeCloudModal();
        }
        if (e.key === "Escape" && $("modal-dgis") && $("modal-dgis").classList.contains("open")) {
          closeDgisModal();
        }
      });"""


FASE3_CTRL_JS = """            const stName = h.storage || (h.bindings.r2 ? "r2" : "d1");
            setCloudStatus("cl-auth-status", "Servidor activo: " + h.service + " v" + h.version + " · DB=" + h.bindings.db + " · Almacenamiento=" + stName, "ok");"""


FASE3_EXTRA_LISTENERS = """      if ($("btn-cl-use-official")) {
        $("btn-cl-use-official").addEventListener("click", () => {
          const official = "__OFFICIAL_URL__";
          if ($("cl-srv-url")) $("cl-srv-url").value = official;
          try { localStorage.setItem(K("cloud_url"), official); } catch {}
          if (cloudClient) cloudClient.setBaseUrl(official);
          setCloudStatus("cl-auth-status", "Servidor oficial configurado: " + official, "ok");
        });
      }

      /* ---------- Fase 3: Clínica E2EE, ARCO/NOM-024, CFDI 4.0 y Catálogos DGIS offline ---------- */
      let myIdentityKp = null;
      let clinicCatalog = [];

      async function ensureIdentityKeysReady() {
        if (!cloudClient || !cloudClient.getAccessToken()) throw new Error("Inicia sesión en Resident ID primero.");
        if (!cloudDek) throw new Error("Desbloquea tu Bóveda E2EE en la pestaña 2 primero.");
        if (!window.RAClinic) throw new Error("Módulo RAClinic no cargado.");
        if (myIdentityKp) return myIdentityKp;
        try {
          const cur = await cloudClient.fetchPublicKey();
          if (cur && cur.pubJwk && cur.wrappedPriv) {
            const priv = await window.RAClinic.unwrapPrivateKeyWithDek(cloudDek, cur.wrappedPriv);
            myIdentityKp = { pubJwk: cur.pubJwk, privJwk: priv };
            return myIdentityKp;
          }
        } catch {}
        const kp = await window.RAClinic.generateIdentityKeyPair();
        const wPriv = await window.RAClinic.wrapPrivateKeyWithDek(cloudDek, kp.privJwk);
        await cloudClient.publishPublicKey({ pubJwk: kp.pubJwk, wrappedPriv: wPriv });
        myIdentityKp = kp;
        return kp;
      }

      function renderClinicListUi() {
        const sel = $("cl-clinic-select");
        const box = $("cl-clinic-members");
        if (!sel || !box) return;
        const prev = sel.value;
        if (!clinicCatalog.length) {
          sel.innerHTML = '<option value="">Sin clínicas cargadas</option>';
          box.textContent = "Aún no perteneces a ninguna clínica compartida.";
          return;
        }
        sel.innerHTML = clinicCatalog.map((c) => '<option value="' + escapeHtml(c.id) + '">' + escapeHtml(c.name + " (" + c.myRole + " · v" + c.keyVersion + ")") + "</option>").join("");
        if (prev && clinicCatalog.some((c) => c.id === prev)) sel.value = prev;
        const active = clinicCatalog.find((c) => c.id === sel.value) || clinicCatalog[0];
        const rows = (active.members || []).map((m) => {
          const canRevoke = active.myRole === "titular" && m.status === "active" && m.role !== "titular";
          return '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;padding:4px 0;border-bottom:1px solid var(--line)">'
            + "<span><strong>" + escapeHtml(m.email) + "</strong> · " + escapeHtml(m.role) + " · " + escapeHtml(m.status) + "</span>"
            + (canRevoke ? '<button type="button" class="cie-mini-btn" data-cl-revoke="' + escapeHtml(active.id + "|" + m.userId) + '">Revocar</button>' : "")
            + "</div>";
        }).join("");
        box.innerHTML = "<div><strong>" + escapeHtml(active.name) + "</strong> · Rol: " + escapeHtml(active.myRole) + " · Clave v" + escapeHtml(String(active.keyVersion)) + "</div>" + rows;
      }

      async function refreshClinicsUi() {
        ensureCloudClientUrl();
        const r = await cloudClient.listClinics();
        clinicCatalog = r.clinics || [];
        renderClinicListUi();
      }

      if ($("cl-clinic-select")) $("cl-clinic-select").addEventListener("change", renderClinicListUi);
      if ($("btn-cl-clinic-refresh")) {
        $("btn-cl-clinic-refresh").addEventListener("click", async () => {
          try {
            await refreshClinicsUi();
            setCloudStatus("cl-clinic-status", "Clínicas actualizadas (" + clinicCatalog.length + ").", "ok");
          } catch (e) { setCloudStatus("cl-clinic-status", e.message, "danger"); }
        });
      }
      if ($("btn-cl-clinic-create")) {
        $("btn-cl-clinic-create").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const kp = await ensureIdentityKeysReady();
            const name = ($("cl-clinic-name") && $("cl-clinic-name").value.trim()) || "";
            const cr = await cloudClient.createClinic({ name });
            const clinicId = cr.clinic.id;
            const cKey = await window.RAClinic.createClinicKey(clinicId, 1);
            const ownerWrap = await cKey.wrapForMember(kp.privJwk, kp.pubJwk, kp.pubJwk, "titular");
            cKey.zero();
            const user = cloudClient.getUser();
            await cloudClient.addClinicMember(clinicId, { email: user.email, role: "titular", keyWrap: ownerWrap });
            await refreshClinicsUi();
            if ($("cl-clinic-select")) $("cl-clinic-select").value = clinicId;
            renderClinicListUi();
            setCloudStatus("cl-clinic-status", "Clínica E2EE creada: " + name + " (" + clinicId + ").", "ok");
          } catch (e) { setCloudStatus("cl-clinic-status", e.message, "danger"); }
        });
      }
      if ($("btn-cl-member-add")) {
        $("btn-cl-member-add").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const clinicId = $("cl-clinic-select") ? $("cl-clinic-select").value : "";
            if (!clinicId) throw new Error("Selecciona primero una clínica.");
            const email = ($("cl-member-email") && $("cl-member-email").value.trim()) || "";
            const role = ($("cl-member-role") && $("cl-member-role").value) || "recepcion";
            if (role === "recepcion") {
              await cloudClient.addClinicMember(clinicId, { email, role: "recepcion" });
            } else {
              const kp = await ensureIdentityKeysReady();
              const targetPub = await cloudClient.fetchPublicKey(email);
              const myWrap = await cloudClient.getClinicKeyWrap(clinicId);
              const wrap = await window.RAClinic.rewrapClinicKeyForMember(myWrap.wrap, kp.privJwk, kp.pubJwk, targetPub.pubJwk, clinicId, role);
              await cloudClient.addClinicMember(clinicId, { email, role, keyWrap: wrap });
            }
            await refreshClinicsUi();
            setCloudStatus("cl-clinic-status", "Integrante agregado: " + email + " (" + role + ").", "ok");
          } catch (e) { setCloudStatus("cl-clinic-status", e.message, "danger"); }
        });
      }
      if ($("cl-clinic-members")) {
        $("cl-clinic-members").addEventListener("click", async (e) => {
          const btn = e.target.closest("[data-cl-revoke]");
          if (!btn) return;
          try {
            ensureCloudClientUrl();
            const parts = btn.getAttribute("data-cl-revoke").split("|");
            await cloudClient.revokeClinicMember(parts[0], parts[1]);
            await refreshClinicsUi();
            setCloudStatus("cl-clinic-status", "Integrante revocado de la clínica.", "ok");
          } catch (err) { setCloudStatus("cl-clinic-status", err.message, "danger"); }
        });
      }
      if ($("btn-cl-clinic-test")) {
        $("btn-cl-clinic-test").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const clinicId = $("cl-clinic-select") ? $("cl-clinic-select").value : "";
            if (!clinicId) throw new Error("Selecciona primero una clínica.");
            const kp = await ensureIdentityKeysReady();
            const kw = await cloudClient.getClinicKeyWrap(clinicId);
            const cDek = await window.RAClinic.unwrapClinicDek(kw.wrap, kp.privJwk, clinicId);
            setCloudStatus("cl-clinic-status", "Llave clínica E2EE verificada (" + cDek.vaultId + ").", "ok");
          } catch (e) { setCloudStatus("cl-clinic-status", e.message, "danger"); }
        });
      }

      if ($("btn-cl-audit-load")) {
        $("btn-cl-audit-load").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const res = await cloudClient.getAuditLog(50);
            const list = $("cl-audit-list");
            const evs = res.events || [];
            list.innerHTML = evs.length
              ? evs.map((ev) => "<div>" + escapeHtml(new Date(ev.ts_ms).toISOString().slice(0, 19) + " · " + ev.action + (ev.collection ? " · " + ev.collection : "") + (ev.record_id ? " · " + ev.record_id : "")) + "</div>").join("")
              : "Sin eventos registrados aún.";
            list.classList.remove("hidden");
            setCloudStatus("cl-arco-status", "Bitácora NOM-024 cargada (" + evs.length + " eventos sin texto clínico).", "ok");
          } catch (e) { setCloudStatus("cl-arco-status", e.message, "danger"); }
        });
      }
      if ($("btn-cl-arco-export")) {
        $("btn-cl-arco-export").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const d = await cloudClient.getArcoExport();
            const jsonStr = JSON.stringify(d, null, 2);
            const a = document.createElement("a");
            a.href = URL.createObjectURL(new Blob([jsonStr], { type: "application/json" }));
            a.download = "resident-assist-arco-" + new Date().toISOString().slice(0, 10) + ".json";
            a.click();
            setCloudStatus("cl-arco-status", "Exportación ARCO descargada (zeroKnowledgeVerified=" + d.zeroKnowledgeVerified + ").", "ok");
          } catch (e) { setCloudStatus("cl-arco-status", e.message, "danger"); }
        });
      }
      if ($("btn-cl-arco-req")) {
        $("btn-cl-arco-req").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const r = await cloudClient.createArcoRequest({
              requestType: $("cl-arco-type") ? $("cl-arco-type").value : "acceso",
              notesNonClinical: $("cl-arco-notes") ? $("cl-arco-notes").value.trim() : ""
            });
            setCloudStatus("cl-arco-status", "Solicitud ARCO registrada · Folio: " + r.request.receiptFolio + " (plazo legal 20 días hábiles).", "ok");
          } catch (e) { setCloudStatus("cl-arco-status", e.message, "danger"); }
        });
      }
      if ($("btn-cl-arco-cancel")) {
        $("btn-cl-arco-cancel").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const conf = ($("cl-arco-cancel-in") && $("cl-arco-cancel-in").value.trim()) || "";
            const r = await cloudClient.cancelArcoAccount(conf);
            cloudDek = null;
            myIdentityKp = null;
            clinicCatalog = [];
            setCloudStatus("cl-arco-status", "Cuenta eliminada en la nube (folio " + r.folio + " · blobs borrados: " + r.erasedBlobs + ").", "ok");
          } catch (e) { setCloudStatus("cl-arco-status", e.message, "danger"); }
        });
      }

      if ($("btn-cl-cfdi-save")) {
        $("btn-cl-cfdi-save").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const r = await cloudClient.saveCfdiProfile({
              rfc: $("cl-cfdi-rfc").value.trim(),
              razonSocial: $("cl-cfdi-razon").value.trim(),
              regimenFiscal: $("cl-cfdi-regimen").value,
              codigoPostal: $("cl-cfdi-cp").value.trim(),
              usoCfdi: $("cl-cfdi-uso").value
            });
            setCloudStatus("cl-cfdi-out", "Perfil fiscal CFDI 4.0 guardado: " + r.profile.rfc + " (" + r.profile.regimenFiscal + ").", "ok");
          } catch (e) { setCloudStatus("cl-cfdi-out", e.message, "danger"); }
        });
      }
      if ($("btn-cl-cfdi-preview")) {
        $("btn-cl-cfdi-preview").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const r = await cloudClient.previewCfdi({
              subtotalMxn: Number($("cl-cfdi-monto").value),
              receptorRfc: $("cl-cfdi-receptor-rfc").value.trim()
            });
            const p = r.cfdiPreview;
            setCloudStatus("cl-cfdi-out", "CFDI 4.0 · Total $" + p.total + " MXN · " + p.concepto.exentoIvaNota + " · PAC activo=" + r.pacEnabled, "ok");
          } catch (e) { setCloudStatus("cl-cfdi-out", e.message, "danger"); }
        });
      }
      if ($("btn-cl-cfdi-timbrar")) {
        $("btn-cl-cfdi-timbrar").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            await cloudClient.timbrarCfdi({});
          } catch (e) { setCloudStatus("cl-cfdi-out", e.message, "danger"); }
        });
      }

      /* ---------- Catálogos DGIS Offline (#modal-dgis) ---------- */
      function setDgisTab(tab) {
        document.querySelectorAll("[data-dgis-tab]").forEach((b) => b.classList.toggle("active", b.dataset.dgisTab === tab));
        ["cie9", "clues", "cnis"].forEach((t) => {
          const p = $("dgis-panel-" + t);
          if (p) p.classList.toggle("active", t === tab);
        });
      }
      function renderDgisCie9() {
        const listEl = $("dgis-cie9-results");
        const metaEl = $("dgis-cie9-meta");
        if (!listEl || !metaEl || !window.RADGIS) return;
        const q = ($("dgis-cie9-q") && $("dgis-cie9-q").value) || "";
        const esp = ($("dgis-cie9-esp") && $("dgis-cie9-esp").value) || "";
        const hits = window.RADGIS.searchCie9(q, esp, 40);
        metaEl.textContent = hits.length + " procedimiento(s) de " + window.RADGIS.CIE9_COUNT + " · 100 % offline";
        listEl.innerHTML = hits.map((it) =>
          '<div class="cie-row"><div class="cie-row-main"><span class="cie-code">' + escapeHtml(it.codigo) + '</span><div class="cie-desc">' + escapeHtml(it.descripcion) + '</div><div class="cie-chap">' + escapeHtml("Esp: " + it.especialidad.toUpperCase()) + '</div></div><div class="cie-row-actions"><button type="button" class="cie-mini-btn" data-dgis-copy="' + escapeHtml(it.codigo + " — " + it.descripcion) + '">Copiar</button></div></div>'
        ).join("");
      }
      function renderDgisClues() {
        const out = $("dgis-clues-out");
        const raw = ($("dgis-clues-in") && $("dgis-clues-in").value.trim()) || "";
        if (!out || !window.RADGIS) return;
        if (!raw) {
          out.className = "alert";
          out.textContent = "Ingresa una clave CLUES de 11 caracteres para validar su estructura (ejemplo: GTSSA001234).";
          return;
        }
        const res = window.RADGIS.parseClues(raw);
        if (res.valid) {
          out.className = "alert ok";
          out.textContent = "CLUES válida: " + res.clues + " · Entidad: " + res.entidadNombre + " (" + res.entidadCodigo + ") · Institución: " + res.institucionNombre + " (" + res.institucionCodigo + ") · Consecutivo: " + res.consecutivo + "-" + res.digitoVerificador;
        } else {
          out.className = "alert danger";
          out.textContent = res.error;
        }
      }
      function renderDgisCnis() {
        const listEl = $("dgis-cnis-results");
        const metaEl = $("dgis-cnis-meta");
        if (!listEl || !metaEl || !window.RADGIS) return;
        const q = ($("dgis-cnis-q") && $("dgis-cnis-q").value) || "";
        const hits = window.RADGIS.searchCnis(q, 36);
        metaEl.textContent = hits.length + " clave(s) CNIS de " + window.RADGIS.CNIS_COUNT + " · Verificar abasto institucional";
        listEl.innerHTML = hits.map((it) =>
          '<div class="cie-row"><div class="cie-row-main"><span class="cie-code">' + escapeHtml(it.clave) + '</span><div class="cie-desc">' + escapeHtml(it.principioActivo + " · " + it.presentacion) + '</div><div class="cie-chap">' + escapeHtml(it.grupo + " · " + it.aviso) + '</div></div><div class="cie-row-actions"><button type="button" class="cie-mini-btn" data-dgis-copy="' + escapeHtml(it.clave + " " + it.principioActivo) + '">Copiar</button></div></div>'
        ).join("");
      }
      function openDgisModal(tab) {
        const m = $("modal-dgis");
        if (!m) return;
        if ($("modal-settings")) $("modal-settings").classList.remove("open");
        setDgisTab(tab || "cie9");
        renderDgisCie9();
        renderDgisClues();
        renderDgisCnis();
        m.classList.add("open");
      }
      function closeDgisModal() {
        if ($("modal-dgis")) $("modal-dgis").classList.remove("open");
      }
      if ($("btn-open-dgis")) $("btn-open-dgis").addEventListener("click", () => openDgisModal("cie9"));
      if ($("nav-open-dgis")) $("nav-open-dgis").addEventListener("click", () => openDgisModal("cie9"));
      if ($("foot-open-dgis")) $("foot-open-dgis").addEventListener("click", () => openDgisModal("cie9"));
      if ($("btn-open-dgis-cfg")) $("btn-open-dgis-cfg").addEventListener("click", () => openDgisModal("cie9"));
      if ($("btn-close-dgis")) $("btn-close-dgis").addEventListener("click", closeDgisModal);
      if ($("modal-dgis")) $("modal-dgis").addEventListener("click", (e) => { if (e.target === $("modal-dgis")) closeDgisModal(); });
      document.querySelectorAll("[data-dgis-tab]").forEach((b) => b.addEventListener("click", () => setDgisTab(b.dataset.dgisTab)));
      if ($("dgis-cie9-q")) $("dgis-cie9-q").addEventListener("input", renderDgisCie9);
      if ($("dgis-cie9-esp")) $("dgis-cie9-esp").addEventListener("change", renderDgisCie9);
      if ($("dgis-clues-in")) $("dgis-clues-in").addEventListener("input", renderDgisClues);
      if ($("dgis-cnis-q")) $("dgis-cnis-q").addEventListener("input", renderDgisCnis);
      if ($("modal-dgis")) $("modal-dgis").addEventListener("click", (e) => {
        const b = e.target.closest("[data-dgis-copy]");
        if (b) copyTextOffline(b.getAttribute("data-dgis-copy"), "Copiado: " + b.getAttribute("data-dgis-copy"));
      });""".replace("__OFFICIAL_URL__", OFFICIAL_CLOUD_URL)


def patch_html(s):
    s = rep(
        s,
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.22</span></h1>',
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.23</span></h1>',
        1,
    )
    s = rep(
        s,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.22</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.23</span></div>',
        1,
    )
    s = rep(
        s,
        '        <button type="button" id="nav-open-cie10">CIE-10</button>',
        '        <button type="button" id="nav-open-cie10">CIE-10</button>\n        <button type="button" id="nav-open-dgis">DGIS</button>',
        1,
    )
    s = rep(
        s,
        '            <button type="button" class="btn btn-secondary" id="btn-open-cloud"><svg class="ic gold"><use href="#i-shield"/></svg>Cuenta y Nube E2EE</button>',
        '            <button type="button" class="btn btn-secondary" id="btn-open-cloud"><svg class="ic gold"><use href="#i-shield"/></svg>Cuenta y Nube E2EE</button>\n            <button type="button" class="btn btn-secondary" id="btn-open-dgis"><svg class="ic gold"><use href="#i-search"/></svg>Catálogos DGIS</button>',
        1,
    )
    s = rep(
        s,
        '        <button type="button" id="foot-open-cie10">Biblioteca de diagnósticos CIE-10</button>',
        '        <button type="button" id="foot-open-cie10">Biblioteca de diagnósticos CIE-10</button>\n        <button type="button" id="foot-open-dgis">Catálogos DGIS (CIE-9-MC · CLUES · CNIS)</button>',
        1,
    )
    s = rep(
        s,
        '          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-cloud-cfg">Abrir Cuenta y Nube E2EE</button>',
        '          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-cloud-cfg">Abrir Cuenta y Nube E2EE</button>\n          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-dgis-cfg">Catálogos DGIS offline</button>',
        1,
    )
    s = rep(
        s,
        '          <label class="field">URL HTTPS del servicio<input type="text" id="cl-srv-url" placeholder="https://residentassist-cloud.tudominio.workers.dev" /></label>\n          <div class="btn-row">\n            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-save-url">Guardar URL</button>\n            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-test-url">Probar conexión</button>\n          </div>',
        f'          <label class="field">URL HTTPS del servicio<input type="text" id="cl-srv-url" placeholder="{OFFICIAL_CLOUD_URL}" /></label>\n          <div class="btn-row">\n            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-use-official">Usar nube oficial</button>\n            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-save-url">Guardar URL</button>\n            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-test-url">Probar conexión</button>\n          </div>',
        1,
    )
    s = rep(
        s,
        """      <div class="cloud-tabs" role="tablist">
        <button type="button" class="pill active" data-cl-tab="auth">1. Resident ID</button>
        <button type="button" class="pill" data-cl-tab="vault">2. Bóveda E2EE y Sync</button>
        <button type="button" class="pill" data-cl-tab="plans">3. Planes y Consultorio</button>
      </div>""",
        FASE3_TAB_HTML,
        1,
    )
    s = rep(
        s,
        """      <div class="cloud-panel" id="cl-panel-plans">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Planes MXN (Stripe México)</h4>
          <p class="cfg-help">El uso 100 % offline en un dispositivo es gratuito. Las suscripciones habilitan sincronización multi-dispositivo E2EE y Consultorio Lite.</p>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-load-plans">Actualizar planes</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-portal">Administrar suscripción</button>
          </div>
          <div id="cl-plan-msg" class="alert" style="margin-top:10px"></div>
          <div id="cl-plans-grid" class="plan-grid"></div>
        </div>
      </div>
    </div>
  </div>""",
        FASE3_PANEL_HTML,
        1,
    )
    s = rep(
        s,
        '  <script src="./core/ra-sync-1.0.js"></script>',
        '  <script src="./core/ra-sync-1.0.js"></script>\n  <script src="./core/ra-clinic-1.0.js"></script>\n  <script src="./core/ra-dgis-1.0.js"></script>',
        1,
    )
    s = rep(
        s,
        """        if (e.key === "Escape" && $("modal-cloud") && $("modal-cloud").classList.contains("open")) {
          closeCloudModal();
        }
      });""",
        FASE3_JS,
        1,
    )
    s = rep(
        s,
        '        ["auth", "vault", "plans"].forEach((t) => {',
        '        ["auth", "vault", "plans", "fase3"].forEach((t) => {',
        1,
    )
    s = rep(
        s,
        '            setCloudStatus("cl-auth-status", "Servidor activo: " + h.service + " v" + h.version + " · DB=" + h.bindings.db + " · R2=" + h.bindings.r2, "ok");',
        FASE3_CTRL_JS,
        1,
    )
    s = rep(
        s,
        '          cloudDek = null;\n          setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");',
        '          cloudDek = null;\n          myIdentityKp = null;\n          clinicCatalog = [];\n          setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");',
        1,
    )
    s = rep(
        s,
        """      if ($("btn-cl-save-url")) {""",
        FASE3_EXTRA_LISTENERS + "\n\n      if ($(\"btn-cl-save-url\")) {",
        1,
    )
    return s


if __name__ == "__main__":
    patch_file(SW_PATH, patch_sw)
    patch_file(HTML_PATH, patch_html)
    print("Hub v0.23 aplicado en index.html y sw.js")
