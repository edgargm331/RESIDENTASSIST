# Parche reproducible Hub v0.22: núcleos Fase 2 (RAE2EE, RACloud, RASync), modal #modal-cloud y Recetario v1.31.
# Decisión: docs/DECISIONES-MEDICO.md fila 116 (aprobado por el médico el 9 dic 2026 en rama fase2-e2ee).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML_PATH = os.path.join(ROOT, "index.html")
SW_PATH = os.path.join(ROOT, "sw.js")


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
        'const CACHE_NAME = "resident-assist-hub-v0.21";',
        'const CACHE_NAME = "resident-assist-hub-v0.22";',
        1,
    )
    s = rep(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css", "./core/ra-cie10-1.0.js", "./core/ra-ritmo-1.0.js", "./core/ra-metrics-1.0.js"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "./img/tyo.svg", "./fonts/crimson-pro.woff2", "./fonts/commissioner.woff2", "./core/ra-ds-1.0.css", "./core/ra-cie10-1.0.js", "./core/ra-ritmo-1.0.js", "./core/ra-metrics-1.0.js", "./core/ra-e2ee-1.0.js", "./core/ra-cloud-1.0.js", "./core/ra-sync-1.0.js"];',
        1,
    )
    return s


CLOUD_CSS = """    .legal-quote { margin: 8px 0 0; padding: 12px 14px; border-left: 3px solid var(--gold-line); border-radius: 0 14px 14px 0; background: var(--tint-1); font-size: 13px; line-height: 1.55; color: var(--text); overflow-wrap: anywhere; word-break: break-word; }

    /* Modal Fase 2 · Cuenta, Nube E2EE y Planes */
    .cloud-tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
    .cloud-panel { display: none; margin-top: 12px; }
    .cloud-panel.active { display: block; }
    .cloud-box { padding: 12px 14px; border-radius: 14px; border: 1px solid var(--line); background: var(--tint-1); margin-top: 10px; overflow-wrap: anywhere; word-break: break-word; }
    .plan-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: 10px; margin-top: 10px; }
    @media (min-width: 520px) { .plan-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    .plan-card { padding: 12px 14px; border-radius: 16px; border: 1px solid var(--line); background: var(--tint-1); display: flex; flex-direction: column; gap: 6px; }
    .plan-card.active { border-color: var(--gold-line); background: var(--gold-soft); }
    .plan-price { font-family: var(--mono); font-size: 16px; font-weight: 700; color: var(--gold-text); }

    @media (prefers-reduced-motion: reduce) {"""


CLOUD_MODAL = """      <div class="btn-row">
        <button type="button" class="btn btn-primary btn-sm" id="btn-close-legal-foot">Cerrar</button>
      </div>
    </div>
  </div>

  <!-- MODAL FASE 2 · CUENTA RESIDENT ID, BOVEDA E2EE Y PLANES MXN -->
  <div class="modal-backdrop" id="modal-cloud">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="cloud-title">
      <div class="modal-grab"></div>
      <div class="modal-head">
        <div style="display:flex;align-items:center;gap:8px;min-width:0;flex-wrap:wrap">
          <h3 id="cloud-title">Cuenta y Nube E2EE</h3>
          <span class="ver-pill" id="cl-plan-badge">Plan: Offline</span>
        </div>
        <button type="button" class="hbtn hbtn-round" id="btn-close-cloud" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button>
      </div>
      <p class="cfg-help">Sincronización cifrada de extremo a extremo (AES-GCM 256): el servidor solo custodia sobres opacos. Tus llaves y frase maestra nunca salen de este dispositivo.</p>

      <div class="cloud-tabs" role="tablist">
        <button type="button" class="pill active" data-cl-tab="auth">1. Resident ID</button>
        <button type="button" class="pill" data-cl-tab="vault">2. Bóveda E2EE y Sync</button>
        <button type="button" class="pill" data-cl-tab="plans">3. Planes y Consultorio</button>
      </div>

      <div class="cloud-panel active" id="cl-panel-auth">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Servidor nube (Cloudflare Workers)</h4>
          <label class="field">URL HTTPS del servicio<input type="text" id="cl-srv-url" placeholder="https://residentassist-cloud.tudominio.workers.dev" /></label>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-save-url">Guardar URL</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-test-url">Probar conexión</button>
          </div>
        </div>
        <div class="modal-section">
          <h4>Acceso médico (OTP / Passkey / TOTP)</h4>
          <label class="field">Correo profesional<input type="text" id="cl-auth-email" placeholder="medico@ejemplo.mx" /></label>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-reg-otp">Código registro</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-login-otp">Código entrada</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-passkey-in">Entrar con Passkey</button>
          </div>
          <div class="grid-2" style="margin-top:10px">
            <label class="field">Código OTP (6 dígitos)<input type="text" id="cl-auth-otp" maxlength="6" placeholder="123456" /></label>
            <label class="field">TOTP 2FA (si activo)<input type="text" id="cl-auth-totp" maxlength="6" placeholder="Opcional" /></label>
          </div>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-verify">Verificar y conectar</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-logout">Cerrar sesión</button>
          </div>
          <div id="cl-auth-status" class="alert" style="margin-top:10px"></div>
        </div>
        <div class="modal-section" id="cl-mfa-sec">
          <h4>Seguridad adicional (Passkey + 2FA TOTP)</h4>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-totp-setup">Generar secreto TOTP</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-passkey-reg">Registrar Passkey</button>
          </div>
          <div id="cl-totp-box" class="cloud-box hidden"></div>
          <div class="grid-2 hidden" id="cl-totp-confirm-wrap" style="margin-top:8px">
            <label class="field">Confirmar código app<input type="text" id="cl-totp-code" maxlength="6" placeholder="6 dígitos" /></label>
            <div style="display:flex;align-items:flex-end"><button type="button" class="btn btn-primary btn-sm" id="btn-cl-totp-enable">Activar 2FA</button></div>
          </div>
        </div>
      </div>

      <div class="cloud-panel" id="cl-panel-vault">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Bóveda zero-knowledge (DEK / KEK)</h4>
          <p class="cfg-help">Si pierdes tu frase maestra y tu código de 24 caracteres al mismo tiempo, nadie podrá recuperar tus expedientes cifrados.</p>
          <label class="field">Frase maestra (mín. 8 caracteres)<input type="password" id="cl-vault-pass" autocomplete="new-password" placeholder="Frase segura" /></label>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-vault-create">Crear y subir bóveda</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-vault-unlock">Desbloquear con frase</button>
          </div>
          <div id="cl-vault-rec-box" class="alert ok hidden"></div>
          <label class="field" style="margin-top:12px">Recuperar en dispositivo nuevo (24 caracteres)<input type="text" id="cl-vault-rec-in" placeholder="XXXX-XXXX-XXXX-XXXX-XXXX-XXXX" /></label>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-vault-rec-unlock">Desbloquear con código</button>
          </div>
        </div>
        <div class="modal-section">
          <h4>Sincronización cifrada multi-dispositivo</h4>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-sync-now">Sincronizar todo ahora</button>
          </div>
          <div id="cl-sync-status" class="alert" style="margin-top:10px"></div>
        </div>
      </div>

      <div class="cloud-panel" id="cl-panel-plans">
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
  </div>"""


CLOUD_JS = """      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && $("modal-legal") && $("modal-legal").classList.contains("open")) {
          closeLegalModal();
        }
        if (e.key === "Escape" && $("modal-cloud") && $("modal-cloud").classList.contains("open")) {
          closeCloudModal();
        }
      });

      /* ---------- Fase 2: Resident ID, Nube E2EE y Stripe MX ---------- */
      let cloudAuthMode = "register";
      let cloudChallengeId = "";
      let cloudDek = null;
      let cloudSyncEngine = null;
      const cloudClient = (window.RACloud && typeof window.RACloud.createClient === "function")
        ? window.RACloud.createClient({
            onAuthChange: (st) => {
              if ($("cl-plan-badge")) {
                const p = st && st.user && st.user.planId ? st.user.planId : (st && st.authenticated ? "free" : "Offline");
                $("cl-plan-badge").textContent = "Plan: " + p;
              }
            }
          })
        : null;
      window.RA_CLOUD = { client: cloudClient };

      function getCloudUrlSaved() {
        try { return String(localStorage.getItem(K("cloud_url")) || "").trim(); } catch { return ""; }
      }
      function ensureCloudClientUrl() {
        if (!cloudClient) throw new Error("Módulo RACloud no cargado.");
        const u = ($("cl-srv-url") && $("cl-srv-url").value.trim()) || getCloudUrlSaved();
        if (u) cloudClient.setBaseUrl(u);
        return cloudClient.getBaseUrl();
      }
      function setCloudStatus(id, msg, kind) {
        const el = $(id);
        if (!el) return;
        el.className = "alert" + (kind ? " " + kind : "");
        el.textContent = msg || "";
      }
      function setCloudTab(tab) {
        document.querySelectorAll("[data-cl-tab]").forEach((b) => b.classList.toggle("active", b.dataset.clTab === tab));
        ["auth", "vault", "plans"].forEach((t) => {
          const p = $("cl-panel-" + t);
          if (p) p.classList.toggle("active", t === tab);
        });
      }
      function renderPlansFallback(plans, activeId, checkoutEnabled) {
        const list = plans || [
          { id: "free", name: "Gratis Offline", monthlyMxn: 0, features: ["21 módulos offline", "Respaldo AES-GCM manual"] },
          { id: "enarm", name: "ENARM Pro", monthlyMxn: 199, features: ["Resident ID + Sync estudio SM-2"] },
          { id: "residente", name: "Plan Residente", monthlyMxn: 299, features: ["Sync E2EE 15 apps + HC NOM-004"] },
          { id: "consultorio", name: "Consultorio Lite", monthlyMxn: 499, features: ["Agenda pública sin PII + .ics + Recetario"] }
        ];
        if (!$("cl-plans-grid")) return;
        $("cl-plans-grid").innerHTML = list.map((p) =>
          '<div class="plan-card' + (p.id === activeId ? " active" : "") + '">'
          + '<strong>' + escapeHtml(p.name) + '</strong>'
          + '<div class="plan-price">' + (p.monthlyMxn ? "$" + p.monthlyMxn + " MXN/mes" : "$0 MXN") + '</div>'
          + '<div class="cfg-help" style="margin:0">' + escapeHtml((p.features || []).join(" · ")) + '</div>'
          + (p.id !== "free" ? '<button type="button" class="btn btn-primary btn-sm" data-cl-buy="' + escapeHtml(p.id) + '">' + (checkoutEnabled ? "Suscribirme" : "Suscribirme (pendiente Stripe)") + "</button>" : "")
          + "</div>"
        ).join("");
      }
      function openCloudModal(initialTab) {
        const m = $("modal-cloud");
        if (!m) return;
        if ($("modal-settings")) $("modal-settings").classList.remove("open");
        if ($("cl-srv-url")) $("cl-srv-url").value = getCloudUrlSaved();
        renderPlansFallback(null, (cloudClient && cloudClient.getUser() && cloudClient.getUser().planId) || "free", false);
        setCloudTab(initialTab || "auth");
        m.classList.add("open");
      }
      function closeCloudModal() {
        if ($("modal-cloud")) $("modal-cloud").classList.remove("open");
      }

      if ($("btn-open-cloud")) $("btn-open-cloud").addEventListener("click", () => openCloudModal("auth"));
      if ($("btn-open-cloud-cfg")) $("btn-open-cloud-cfg").addEventListener("click", () => openCloudModal("auth"));
      if ($("foot-open-cloud")) $("foot-open-cloud").addEventListener("click", () => openCloudModal("auth"));
      if ($("btn-close-cloud")) $("btn-close-cloud").addEventListener("click", closeCloudModal);
      if ($("modal-cloud")) $("modal-cloud").addEventListener("click", (e) => { if (e.target === $("modal-cloud")) closeCloudModal(); });
      document.querySelectorAll("[data-cl-tab]").forEach((b) => b.addEventListener("click", () => setCloudTab(b.dataset.clTab)));

      if ($("btn-cl-save-url")) {
        $("btn-cl-save-url").addEventListener("click", () => {
          try {
            const raw = $("cl-srv-url").value.trim();
            const norm = raw ? window.RACloud.normalizeBaseUrl(raw) : "";
            try { localStorage.setItem(K("cloud_url"), norm); } catch {}
            if (cloudClient) cloudClient.setBaseUrl(norm);
            setCloudStatus("cl-auth-status", norm ? "URL guardada: " + norm : "URL limpiada.", "ok");
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-test-url")) {
        $("btn-cl-test-url").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const h = await cloudClient.health();
            setCloudStatus("cl-auth-status", "Servidor activo: " + h.service + " v" + h.version + " · DB=" + h.bindings.db + " · R2=" + h.bindings.r2, "ok");
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }
      async function startOtp(mode) {
        try {
          ensureCloudClientUrl();
          cloudAuthMode = mode;
          const email = $("cl-auth-email").value.trim();
          if (mode === "register") await cloudClient.registerStart(email);
          else await cloudClient.loginStart(email);
          setCloudStatus("cl-auth-status", "Código OTP enviado a " + email + " (" + (mode === "register" ? "registro" : "acceso") + ").", "ok");
        } catch (e) {
          setCloudStatus("cl-auth-status", e.message, "danger");
        }
      }
      if ($("btn-cl-reg-otp")) $("btn-cl-reg-otp").addEventListener("click", () => startOtp("register"));
      if ($("btn-cl-login-otp")) $("btn-cl-login-otp").addEventListener("click", () => startOtp("login"));
      if ($("btn-cl-verify")) {
        $("btn-cl-verify").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const email = $("cl-auth-email").value.trim();
            const code = $("cl-auth-otp").value.trim();
            const totp = $("cl-auth-totp").value.trim();
            const res = cloudAuthMode === "register"
              ? await cloudClient.registerVerify(email, code)
              : await cloudClient.loginVerify(email, code, totp);
            setCloudStatus("cl-auth-status", "Sesión conectada: " + res.user.email + " (plan " + res.user.planId + ").", "ok");
            if (window.RA_CLOUD) window.RA_CLOUD.dek = cloudDek;
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-logout")) {
        $("btn-cl-logout").addEventListener("click", async () => {
          try { ensureCloudClientUrl(); await cloudClient.logout(); } catch {}
          cloudDek = null;
          setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");
        });
      }
      if ($("btn-cl-totp-setup")) {
        $("btn-cl-totp-setup").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const r = await cloudClient.totpSetup();
            $("cl-totp-box").textContent = "Secreto Base32: " + r.secret + " · URI: " + r.otpauthUri;
            $("cl-totp-box").classList.remove("hidden");
            $("cl-totp-confirm-wrap").classList.remove("hidden");
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-totp-enable")) {
        $("btn-cl-totp-enable").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            await cloudClient.totpEnable($("cl-totp-code").value.trim());
            setCloudStatus("cl-auth-status", "Autenticación 2FA TOTP activada.", "ok");
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }

      const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/g, "");
      const unb64u = (s) => {
        let p = String(s || "").replace(/-/g, "+").replace(/_/g, "/");
        while (p.length % 4) p += "=";
        return Uint8Array.from(atob(p), (c) => c.charCodeAt(0));
      };
      if ($("btn-cl-passkey-reg")) {
        $("btn-cl-passkey-reg").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            if (!window.PublicKeyCredential) throw new Error("Passkeys WebAuthn no soportadas en este navegador.");
            const optRes = await cloudClient.passkeyRegisterOptions();
            const o = optRes.options;
            const cred = await navigator.credentials.create({
              publicKey: {
                challenge: unb64u(o.challenge),
                rp: o.rp,
                user: { id: unb64u(o.user.id), name: o.user.name, displayName: o.user.displayName },
                pubKeyCredParams: o.pubKeyCredParams,
                timeout: o.timeout,
                authenticatorSelection: o.authenticatorSelection
              }
            });
            const spki = cred.response.getPublicKey ? cred.response.getPublicKey() : null;
            const authData = cred.response.getAuthenticatorData ? cred.response.getAuthenticatorData() : null;
            if (!spki || !authData) throw new Error("El navegador no expuso getPublicKey()/getAuthenticatorData().");
            await cloudClient.passkeyRegisterVerify({
              challengeId: optRes.challengeId,
              id: cred.id,
              clientDataJSON: b64u(cred.response.clientDataJSON),
              authenticatorData: b64u(authData),
              publicKeySpki: b64u(spki),
              alg: cred.response.getPublicKeyAlgorithm ? cred.response.getPublicKeyAlgorithm() : -7
            });
            setCloudStatus("cl-auth-status", "Passkey registrada en Resident ID.", "ok");
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-passkey-in")) {
        $("btn-cl-passkey-in").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            if (!window.PublicKeyCredential) throw new Error("Passkeys WebAuthn no soportadas.");
            const optRes = await cloudClient.passkeyLoginOptions($("cl-auth-email").value.trim());
            const o = optRes.options;
            const cred = await navigator.credentials.get({
              publicKey: {
                challenge: unb64u(o.challenge),
                rpId: o.rpId,
                timeout: o.timeout,
                allowCredentials: (o.allowCredentials || []).map((c) => ({ id: unb64u(c.id), type: "public-key" }))
              }
            });
            const res = await cloudClient.passkeyLoginVerify({
              challengeId: optRes.challengeId,
              id: cred.id,
              clientDataJSON: b64u(cred.response.clientDataJSON),
              authenticatorData: b64u(cred.response.authenticatorData),
              signature: b64u(cred.response.signature)
            });
            setCloudStatus("cl-auth-status", "Acceso Passkey correcto: " + res.user.email, "ok");
          } catch (e) {
            setCloudStatus("cl-auth-status", e.message, "danger");
          }
        });
      }

      if ($("btn-cl-vault-create")) {
        $("btn-cl-vault-create").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const pass = $("cl-vault-pass").value;
            const created = await window.RAE2EE.createKeyBundle(pass);
            await cloudClient.uploadKeyBundle(created.bundle);
            cloudDek = created.dek;
            $("cl-vault-rec-box").textContent = "Bóveda E2EE creada. GUARDA ESTE CÓDIGO DE 24 CARACTERES: " + created.recoveryCode;
            $("cl-vault-rec-box").classList.remove("hidden");
            setCloudStatus("cl-sync-status", "Bóveda desbloqueada y lista para sincronizar (" + created.bundle.vaultId + ").", "ok");
          } catch (e) {
            setCloudStatus("cl-sync-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-vault-unlock")) {
        $("btn-cl-vault-unlock").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const res = await cloudClient.fetchKeyBundle();
            if (!res || !res.bundle) throw new Error("Aún no existe bóveda en la nube para esta cuenta.");
            cloudDek = await window.RAE2EE.unlockWithPassphrase(res.bundle, $("cl-vault-pass").value);
            setCloudStatus("cl-sync-status", "Bóveda desbloqueada con frase maestra (" + res.bundle.vaultId + ").", "ok");
          } catch (e) {
            setCloudStatus("cl-sync-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-vault-rec-unlock")) {
        $("btn-cl-vault-rec-unlock").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const res = await cloudClient.fetchKeyBundle();
            if (!res || !res.bundle) throw new Error("No existe bóveda en la nube.");
            cloudDek = await window.RAE2EE.unlockWithRecoveryCode(res.bundle, $("cl-vault-rec-in").value.trim());
            setCloudStatus("cl-sync-status", "Bóveda recuperada con código de 24 caracteres (" + res.bundle.vaultId + ").", "ok");
          } catch (e) {
            setCloudStatus("cl-sync-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-sync-now")) {
        $("btn-cl-sync-now").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            if (!cloudDek) throw new Error("Desbloquea o crea primero tu bóveda E2EE.");
            if (!cloudSyncEngine) cloudSyncEngine = window.RASync.createEngine({ e2ee: window.RAE2EE });
            const snaps = window.RASync.collectLocalSnapshots(localStorage, window.RAE2EE);
            const cols = Object.keys(snaps);
            for (const c of cols) {
              await cloudSyncEngine.enqueue(c, snaps[c].id, snaps[c].payload, cloudDek, { deviceId: cloudClient.getDeviceId() });
            }
            const r = await cloudSyncEngine.syncNow(cloudClient, cloudDek, {
              onRemoteRecord: (opened) => {
                if (opened && opened.payload && opened.payload.entries) {
                  window.RASync.applySnapshotsToStorage(localStorage, opened.payload.entries, window.RAE2EE);
                }
              }
            });
            bkRefreshUi();
            setCloudStatus("cl-sync-status", "Sincronización E2EE lista: subidos " + r.pushed + " · descargados " + r.pulled + " · conflictos resueltos " + r.conflictsResolved + ".", "ok");
          } catch (e) {
            setCloudStatus("cl-sync-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-load-plans")) {
        $("btn-cl-load-plans").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const pRes = await cloudClient.getPlans();
            let activePlan = "free";
            if (cloudClient.getAccessToken()) {
              const ent = await cloudClient.getEntitlements();
              activePlan = ent.planId || "free";
              if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: " + activePlan;
            }
            renderPlansFallback(pRes.plans, activePlan, pRes.checkoutEnabled);
            setCloudStatus("cl-plan-msg", "Planes actualizados · plan activo: " + activePlan + ".", "ok");
          } catch (e) {
            setCloudStatus("cl-plan-msg", e.message, "danger");
          }
        });
      }
      if ($("cl-plans-grid")) {
        $("cl-plans-grid").addEventListener("click", async (e) => {
          const btn = e.target.closest("[data-cl-buy]");
          if (!btn) return;
          try {
            ensureCloudClientUrl();
            const r = await cloudClient.createCheckout(btn.getAttribute("data-cl-buy"), "month");
            if (r && r.url) location.href = r.url;
          } catch (err) {
            setCloudStatus("cl-plan-msg", err.message, "danger");
          }
        });
      }
      if ($("btn-cl-portal")) {
        $("btn-cl-portal").addEventListener("click", async () => {
          try {
            ensureCloudClientUrl();
            const r = await cloudClient.createPortal();
            if (r && r.url) location.href = r.url;
          } catch (err) {
            setCloudStatus("cl-plan-msg", err.message, "danger");
          }
        });
      }"""


def patch_html(s):
    s = rep(
        s,
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.21</span></h1>',
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.22</span></h1>',
        1,
    )
    s = rep(
        s,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.21</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.22</span></div>',
        1,
    )
    s = rep(
        s,
        '    .legal-quote { margin: 8px 0 0; padding: 12px 14px; border-left: 3px solid var(--gold-line); border-radius: 0 14px 14px 0; background: var(--tint-1); font-size: 13px; line-height: 1.55; color: var(--text); overflow-wrap: anywhere; word-break: break-word; }\n\n    @media (prefers-reduced-motion: reduce) {',
        CLOUD_CSS,
        1,
    )
    s = rep(
        s,
        """          <div class="btn-row" style="margin-top:0">
            <button type="button" class="btn btn-primary" id="btn-open-profile"><svg class="ic"><use href="#i-settings"/></svg>Perfil y Puente IA</button>
            <button type="button" class="btn btn-secondary" id="btn-open-backup"><svg class="ic gold"><use href="#i-shield"/></svg>Respaldo AES-GCM</button>
          </div>""",
        """          <div class="btn-row" style="margin-top:0">
            <button type="button" class="btn btn-primary" id="btn-open-profile"><svg class="ic"><use href="#i-settings"/></svg>Perfil y Puente IA</button>
            <button type="button" class="btn btn-secondary" id="btn-open-backup"><svg class="ic gold"><use href="#i-shield"/></svg>Respaldo AES-GCM</button>
            <button type="button" class="btn btn-secondary" id="btn-open-cloud"><svg class="ic gold"><use href="#i-shield"/></svg>Cuenta y Nube E2EE</button>
          </div>""",
        1,
    )
    s = rep(
        s,
        '        <button type="button" id="foot-open-legal">Aviso de Privacidad y Términos</button>\n      </div>',
        '        <button type="button" id="foot-open-cloud">Cuenta y Nube E2EE</button>\n        <button type="button" id="foot-open-legal">Aviso de Privacidad y Términos</button>\n      </div>',
        1,
    )
    s = rep(
        s,
        """      <div class="modal-section" id="sec-legal-link">
        <h4>Aviso de Privacidad, Términos y Escriba</h4>
        <p class="cfg-help">Consulta los avisos legales vigentes de Resident Assist (LFPDPPP, términos de uso y aviso para pacientes del Escriba) 100 % offline.</p>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-legal">Consultar aviso legal completo</button>
        </div>
      </div>""",
        """      <div class="modal-section" id="sec-cloud-link">
        <h4>Cuenta Resident ID y Sincronización E2EE (Fase 2)</h4>
        <p class="cfg-help">Opcional: conecta tu cuenta para sincronizar dispositivos con cifrado de extremo a extremo y activar Consultorio Lite.</p>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-cloud-cfg">Abrir Cuenta y Nube E2EE</button>
        </div>
      </div>

      <div class="modal-section" id="sec-legal-link">
        <h4>Aviso de Privacidad, Términos y Escriba</h4>
        <p class="cfg-help">Consulta los avisos legales vigentes de Resident Assist (LFPDPPP, términos de uso y aviso para pacientes del Escriba) 100 % offline.</p>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-open-legal">Consultar aviso legal completo</button>
        </div>
      </div>""",
        1,
    )
    s = rep(
        s,
        """      <div class="btn-row">
        <button type="button" class="btn btn-primary btn-sm" id="btn-close-legal-foot">Cerrar</button>
      </div>
    </div>
  </div>""",
        CLOUD_MODAL,
        1,
    )
    s = rep(
        s,
        '  <script src="./core/ra-metrics-1.0.js"></script>',
        '  <script src="./core/ra-metrics-1.0.js"></script>\n  <script src="./core/ra-e2ee-1.0.js"></script>\n  <script src="./core/ra-cloud-1.0.js"></script>\n  <script src="./core/ra-sync-1.0.js"></script>',
        1,
    )
    s = rep(
        s,
        """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.30",""",
        """          id: "receta",
          name: "Recetario",
          appName: "Recetario",
          version: "v1.31",""",
        1,
    )
    s = rep(
        s,
        'tags: ["Expediente Fase 1–4", "Alertas R1 · PDE5 · Anticoag.", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "135 pruebas"],',
        'tags: ["Expediente Fase 1–4", "Consultorio Lite", "Alertas R1 · PDE5 · Anticoag.", "403 genéricos", "65 plantillas · 11 esp.", "CIE-10 offline", "PIN / Face ID", "138 pruebas"],',
        1,
    )
    s = rep(
        s,
        """      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && $("modal-legal") && $("modal-legal").classList.contains("open")) {
          closeLegalModal();
        }
      });""",
        CLOUD_JS,
        1,
    )
    return s


if __name__ == "__main__":
    patch_file(SW_PATH, patch_sw)
    patch_file(HTML_PATH, patch_html)
    print("Hub v0.22 aplicado en index.html y sw.js")
