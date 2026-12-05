# Recetario v1.15: «Iniciar sesión con PIN y Face ID/huella» en lugar de la bóveda con frase.
# Datos igual de cifrados (DEK AES-GCM, aadFor y formato de ra_v1_receta_boveda intactos). 87 -> 93 pruebas.
# PIN: llave HMAC no extraíble del dispositivo (IndexedDB) + PBKDF2; Face ID/huella: WebAuthn PRF. Claves nuevas:
# ra_v1_receta_unlock_pin_token y ra_v1_receta_unlock_bio_token (llevan «token»: nunca viajan en respaldos).
import io
root = r"C:\Users\52445\residentassist"
base = root + r"\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js"); M = load(base + r"\manifest.json")
HUB = load(root + r"\index.html"); E2E = load(root + r"\pruebas\e2e_ra.cjs")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)

# ---------------------------------------------------------------- versión
H = rep(H, "/* Recetario v1.14 · Tema Base44", "/* Recetario v1.15 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.14</span>', '<span class="spec-pill">v1.15</span>', 1)
H = rep(H, 'const VERSION = "1.14";', 'const VERSION = "1.15";', 1)
H = rep(H, "Autodiagnóstico determinístico (87 pruebas)", "Autodiagnóstico determinístico (93 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (87)", "Ejecutar pruebas (93)", 1)
H = rep(H, "/* --------------------------------------------------- 87 Pruebas determinísticas */", "/* --------------------------------------------------- 93 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.14", "Recetario v1.15", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.14";', 'const CACHE_NAME = "receta-assist-v1.15";', 1)
M = rep(M, "Recetario médico offline con bóveda cifrada por frase, firma dibujada cifrada,", "Recetario médico offline con inicio de sesión por PIN o Face ID/huella, datos cifrados, firma dibujada cifrada,", 1)

# ---------------------------------------------------------------- Hub (tarjeta del Recetario)
HUB = rep(HUB, "Recetario médico offline con bóveda cifrada por frase, firma, logo,", "Recetario médico offline con inicio de sesión por PIN o Face ID/huella (todo cifrado en el teléfono), firma, logo,", 1)
HUB = rep(HUB, '"Bóveda cifrada"', '"Inicio de sesión con PIN/Face ID"', 1)

# ---------------------------------------------------------------- HTML: textos visibles (bóveda -> sesión/cuenta)
H = rep(H, "Offline · Bóveda cifrada · Sin IA", "Offline · Sesión cifrada · Sin IA", 2)
H = rep(H, 'aria-label="Bloquear bóveda" title="Bloquear bóveda"', 'aria-label="Cerrar sesión" title="Cerrar sesión"', 1)
H = rep(H, 'aria-label="Inicio y Bóveda"', 'aria-label="Inicio y sesión"', 1)
H = rep(H, "Bóveda abierta</h2>", "Sesión iniciada</h2>", 1)
H = rep(H, "Abre tu bóveda en <strong>Inicio</strong> para", "Inicia sesión en <strong>Inicio</strong> para", 3)
H = rep(H, "cifrada en bóveda ·", "cifrada en tu cuenta ·", 2)
H = rep(H, "(no está en la bóveda) *", "(no está en tu cuenta) *", 1)
H = rep(H, "Paciente de la bóveda *", "Paciente de tu cuenta *", 1)
H = rep(H, "Se guarda cifrada en tu bóveda (solo", "Se guarda cifrada en tu cuenta (solo", 1)
H = rep(H, "Sin pacientes registrados en la bóveda.", "Sin pacientes registrados en tu cuenta.", 1)
H = rep(H, "de la bóveda? (Las recetas", "de tu cuenta? (Las recetas", 1)
H = rep(H, "Plantilla propia cifrada en tu bóveda.", "Plantilla propia cifrada en tu cuenta.", 1)
H = rep(H, "Imagen retirada de la bóveda.", "Imagen retirada de tu cuenta.", 1)
H = rep(H, "paciente (de la bóveda o nombre libre)", "paciente (de tu cuenta o nombre libre)", 1)
H = rep(H, "Paciente fuera de la bóveda (nombre libre).", "Paciente fuera de tu cuenta (nombre libre).", 1)
H = rep(H, "paciente de la bóveda. Regístralo", "paciente de tu cuenta. Regístralo", 1)
H = rep(H, "Elegir paciente de la bóveda…", "Elegir paciente de tu cuenta…", 1)
H = rep(H, "con ese nombre en la bóveda: elige", "con ese nombre en tu cuenta: elige", 1)
H = rep(H, "Abre tu bóveda primero.", "Inicia sesión primero.", 11)
H = rep(H, "Abre tu bóveda para revisarla", "Inicia sesión para revisarla", 3)
H = rep(H, "Bóveda, catálogo (402)", "Sesión cifrada, catálogo (402)", 1)
H = rep(H, 'throw new Error("Bóveda bloqueada.");', 'throw new Error("Sesión cerrada.");', 1)
H = rep(H, 'lockVault("Bloqueada tras 60 s en segundo plano");\n          showToast("Bóveda bloqueada por inactividad en segundo plano.");',
           'lockVault("Sesión cerrada tras 60 s en segundo plano");\n          showToast("Sesión cerrada por inactividad en segundo plano.");', 1)
H = rep(H, 'lockVault("Bloqueada tras 5 min sin uso");\n          showToast("Bóveda bloqueada tras 5 min sin uso.");',
           'lockVault("Sesión cerrada tras 5 min sin uso");\n          showToast("Sesión cerrada tras 5 min sin uso.");', 1)
H = rep(H, '(unlocked ? "Sin paciente" : "Bloqueado")', '(unlocked ? "Sin paciente" : "Sin sesión")', 1)
H = rep(H, 'lockVault("Respaldo restaurado: abre con tu frase");\n          showToast("Respaldo restaurado. Abre tu bóveda con tu frase.");',
           'lockVault("Respaldo restaurado: inicia sesión");\n          showToast("Respaldo restaurado. Inicia sesión con tu PIN, frase o código.");', 1)
H = rep(H, "Nunca incluye llaves externas ni IA.</p>", "Nunca incluye llaves externas, IA, tu PIN ni Face ID.</p>", 1)

# ---------------------------------------------------------------- HTML: tarjeta de alta
H = rep(H, '''      <div class="card hidden" id="vault-create-card">
        <div class="sec-head">
          <h2><svg class="ic gold"><use href="#i-shield"/></svg> Crear bóveda del Recetario</h2>
          <span class="badge gold">AES-GCM 256 · Offline</span>
        </div>
        <p class="muted">Tus pacientes, recetas y firma dibujada se cifran solo en este teléfono. La frase nunca se guarda ni sale a internet.</p>
        <div>
          <label class="mini-label" for="v-create-pass">Frase de acceso (mínimo 10 caracteres)</label>
          <input type="password" id="v-create-pass" autocomplete="new-password" placeholder="Ej. Uriangato consulta segura 2026" />
        </div>
        <div>
          <label class="mini-label" for="v-create-pass2">Repetir frase</label>
          <input type="password" id="v-create-pass2" autocomplete="new-password" placeholder="Repite tu frase" />
        </div>
        <button type="button" class="btn btn-primary" id="btn-vault-create">Crear bóveda y generar código de 24 caracteres</button>
      </div>
''', '''      <div class="card hidden" id="vault-create-card">
        <div class="sec-head">
          <h2><svg class="ic gold"><use href="#i-shield"/></svg> Crear tu cuenta del Recetario</h2>
          <span class="badge gold">AES-GCM 256 · Offline</span>
        </div>
        <p class="muted">Tus pacientes, recetas y firma dibujada se cifran solo en este teléfono. Entrarás con un PIN de 6 dígitos que nunca sale a internet. Al terminar recibirás un código de recuperación de 24 caracteres: anótalo.</p>
        <div>
          <label class="mini-label" for="v-create-pin">PIN de 6 dígitos</label>
          <input type="password" id="v-create-pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="off" placeholder="6 dígitos" />
        </div>
        <div>
          <label class="mini-label" for="v-create-pin2">Repetir PIN</label>
          <input type="password" id="v-create-pin2" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="off" placeholder="Repite tu PIN" />
        </div>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-create-frase-toggle">Agregar frase de respaldo (opcional)</button>
        <div class="hidden" id="create-frase-wrap" style="display:flex;flex-direction:column;gap:11px">
          <div>
            <label class="mini-label" for="v-create-pass">Frase de respaldo (mínimo 10 caracteres)</label>
            <input type="password" id="v-create-pass" autocomplete="new-password" placeholder="Ej. Uriangato consulta segura 2026" />
          </div>
          <div>
            <label class="mini-label" for="v-create-pass2">Repetir frase</label>
            <input type="password" id="v-create-pass2" autocomplete="new-password" placeholder="Repite tu frase" />
          </div>
        </div>
        <button type="button" class="btn btn-primary" id="btn-vault-create">Crear mi cuenta y generar código de recuperación</button>
      </div>
''', 1)

# ---------------------------------------------------------------- HTML: tarjeta «Iniciar sesión»
H = rep(H, '''      <div class="card hidden" id="vault-unlock-card">
        <div class="sec-head">
          <h2><svg class="ic gold"><use href="#i-lock"/></svg> Bóveda bloqueada</h2>
          <span class="badge warn" id="vault-lock-reason">Protegida</span>
        </div>
        <p class="muted">Ingresa tu frase para abrir pacientes, firma y folios. Se bloquea sola tras 5 min sin uso o 60 s en segundo plano.</p>
        <div id="inbox-aviso-unlock"></div>
        <div>
          <label class="mini-label" for="v-unlock-pass">Frase de acceso</label>
          <input type="password" id="v-unlock-pass" autocomplete="current-password" placeholder="Escribe tu frase" />
        </div>
        <div class="btn-duo">
          <button type="button" class="btn btn-primary" id="btn-vault-unlock">Abrir bóveda</button>
          <button type="button" class="btn btn-secondary" id="btn-vault-open-rec">Usar código 24 chars</button>
        </div>
      </div>
''', '''      <div class="card hidden" id="vault-unlock-card">
        <div class="sec-head">
          <h2><svg class="ic gold"><use href="#i-lock"/></svg> Iniciar sesión</h2>
          <span class="badge warn" id="vault-lock-reason">Protegida</span>
        </div>
        <p class="muted" id="unlock-intro">Escribe tu PIN para abrir pacientes, firma y folios. La sesión se cierra sola tras 5 min sin uso o 60 s en segundo plano.</p>
        <div id="inbox-aviso-unlock"></div>
        <div class="alert warn hidden" id="unlock-msg" role="status"></div>
        <div id="unlock-pin-wrap" style="display:flex;flex-direction:column;gap:11px">
          <div>
            <label class="mini-label" for="v-unlock-pin">PIN de 6 dígitos</label>
            <input type="password" id="v-unlock-pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="off" placeholder="••••••" />
          </div>
          <button type="button" class="btn btn-primary" id="btn-unlock-pin">Entrar</button>
        </div>
        <button type="button" class="btn btn-secondary hidden" id="btn-unlock-bio">Entrar con Face ID / huella</button>
        <button type="button" class="btn btn-secondary btn-sm hidden" id="btn-unlock-usar-frase">Usar frase o código de recuperación</button>
        <div class="hidden" id="unlock-frase-wrap" style="display:flex;flex-direction:column;gap:11px">
          <div id="unlock-pass-row">
            <label class="mini-label" for="v-unlock-pass">Frase de acceso</label>
            <input type="password" id="v-unlock-pass" autocomplete="current-password" placeholder="Escribe tu frase" />
          </div>
          <div class="btn-duo">
            <button type="button" class="btn btn-primary" id="btn-vault-unlock">Iniciar sesión</button>
            <button type="button" class="btn btn-secondary" id="btn-vault-open-rec">Usar código 24 chars</button>
          </div>
          <button type="button" class="btn btn-secondary btn-sm hidden" id="btn-unlock-usar-pin">Volver al PIN</button>
        </div>
      </div>
''', 1)

# ---------------------------------------------------------------- HTML: tarjeta «Activa tu PIN» y ajustes de seguridad
H = rep(H, '''        <div class="hidden" id="inbox-aviso-open"></div>
''', '''        <div class="hidden" id="inbox-aviso-open"></div>
        <div class="card hidden" id="pin-promo-card">
          <div class="sec-head">
            <h3><svg class="ic gold"><use href="#i-shield"/></svg> Activa tu PIN</h3>
            <span class="badge warn">Más rápido</span>
          </div>
          <p class="muted">Entra con un PIN de 6 dígitos en lugar de escribir tu frase. Tus datos siguen cifrados solo en este teléfono.</p>
          <div style="display:flex;flex-direction:column;gap:10px">
            <button type="button" class="btn btn-primary" id="btn-promo-pin">Crear mi PIN</button>
            <button type="button" class="btn btn-secondary hidden" id="btn-promo-bio">Activar Face ID / huella</button>
          </div>
        </div>
''', 1)
H = rep(H, '''          <button type="button" class="btn btn-secondary btn-sm" id="btn-vault-lock-dash">Bloquear bóveda ahora</button>''',
'''          <div style="display:flex;flex-direction:column;gap:8px">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-pin-change">Cambiar PIN</button>
            <button type="button" class="btn btn-secondary btn-sm hidden" id="btn-bio-toggle">Activar Face ID / huella</button>
          </div>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-vault-lock-dash">Cerrar sesión ahora</button>''', 1)

# ---------------------------------------------------------------- HTML: hoja del PIN y código de recuperación
H = rep(H, "  <!-- MODAL CÓDIGO DE RECUPERACIÓN 24 CHARS -->\n", '''  <!-- MODAL PIN / FACE ID (v1.15) -->
  <div class="modal-backdrop" id="modal-pin">
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="pin-modal-title">
      <div class="modal-head"><h3 id="pin-modal-title">Activa tu PIN</h3><button type="button" class="icon-round" id="btn-pin-close" aria-label="Cerrar"><svg class="ic"><use href="#i-x"/></svg></button></div>
      <p class="muted" id="pin-modal-txt"></p>
      <div class="hidden" id="pin-auth-wrap"><label class="mini-label" for="pin-auth">Confirma con tu PIN actual, tu frase o tu código de recuperación</label><input type="password" id="pin-auth" autocomplete="off" /></div>
      <div id="pin-new-wrap" style="display:flex;flex-direction:column;gap:10px">
        <div><label class="mini-label" for="pin-new">PIN nuevo (6 dígitos)</label><input type="password" id="pin-new" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="off" /></div>
        <div><label class="mini-label" for="pin-new2">Repetir PIN</label><input type="password" id="pin-new2" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="off" /></div>
      </div>
      <button type="button" class="btn btn-primary" id="btn-pin-ok">Guardar PIN</button>
    </div>
  </div>

  <!-- MODAL CÓDIGO DE RECUPERACIÓN 24 CHARS -->
''', 1)
H = rep(H, "Es la única forma de recuperar tus datos si olvidas tu frase.</p>", "Es la única forma de recuperar tus datos si olvidas tu PIN y no tienes frase.</p>", 1)
H = rep(H, '''        <div class="code-box" id="rec-code-display"></div>
''', '''        <div class="code-box" id="rec-code-display"></div>
        <div><label class="mini-label" for="rec-confirm-4">Para confirmar que lo anotaste, escribe los últimos 4 caracteres</label><input type="text" id="rec-confirm-4" maxlength="4" autocomplete="off" autocapitalize="characters" placeholder="XXXX" /></div>
''', 1)
H = rep(H, '''        <div><label class="mini-label" for="rec-new-pass">Nueva frase (>= 10 caracteres)</label><input type="password" id="rec-new-pass" /></div>
        <button type="button" class="btn btn-primary" id="btn-rec-recover">Restablecer acceso a bóveda</button>''',
'''        <div><label class="mini-label" for="rec-new-pin">PIN nuevo (6 dígitos)</label><input type="password" id="rec-new-pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" autocomplete="off" /></div>
        <div><label class="mini-label" for="rec-new-pass">Nueva frase de respaldo (opcional, mínimo 10 caracteres)</label><input type="password" id="rec-new-pass" autocomplete="new-password" /></div>
        <button type="button" class="btn btn-primary" id="btn-rec-recover">Restablecer acceso a mi cuenta</button>''', 1)

# ---------------------------------------------------------------- JS: wrap/unwrap con sección opcional (compatible)
H = rep(H, "async function wrapDekWithSecret(rawDek, secret, vId, iter) {", "async function wrapDekWithSecret(rawDek, secret, vId, iter, section) {", 1)
H = rep(H, 'additionalData: aadFor("wrap", vId) }, kek, rawDek);', 'additionalData: aadFor(section || "wrap", vId) }, kek, rawDek);', 1)
H = rep(H, "async function unwrapDekWithSecret(wrapped, secret, vId, iter) {", "async function unwrapDekWithSecret(wrapped, secret, vId, iter, section) {", 1)
H = rep(H, 'iv: RAC.crypto.unb64(wrapped.iv), additionalData: aadFor("wrap", vId) },', 'iv: RAC.crypto.unb64(wrapped.iv), additionalData: aadFor(section || "wrap", vId) },', 1)

# ---------------------------------------------------------------- JS: bloque nuevo + createVault
NUEVO_JS = r'''      /* --------------------------------------------------- v1.15 · Inicio de sesión con PIN y Face ID / huella */
      /* La DEK sigue cifrando todo igual. El PIN y la biometría solo envuelven una copia de la DEK (AAD "wrap-pin" / "wrap-bio"). */
      const UNLOCK_PIN_KEY = "unlock_pin_token", UNLOCK_BIO_KEY = "unlock_bio_token";
      const RECETA_UNLOCK_KEYS = [RK(UNLOCK_PIN_KEY), RK(UNLOCK_BIO_KEY)];
      const esUnlockKey = (k) => RECETA_UNLOCK_KEYS.indexOf(k) !== -1 || String(k).indexOf("_unlock_") !== -1;
      const DEV_DB = "ra_v1_receta_dispositivo", DEV_STORE = "llaves";
      const PIN_MAX_FALLOS = 10;
      let credCtx = null, credCtxTimer = null; // secreto que el médico acaba de usar (solo RAM, 2 min) para activar PIN o Face ID sin pedirlo otra vez
      let unlockFrase = false;
      function credCtxClear() { credCtx = null; if (credCtxTimer) { clearTimeout(credCtxTimer); credCtxTimer = null; } }
      function credCtxSet(kind, secret) { credCtxClear(); credCtx = { kind, secret: String(secret) }; credCtxTimer = setTimeout(credCtxClear, 120000); }

      function readVaultMeta() {
        const raw = localStorage.getItem(RK("boveda"));
        if (!raw) throw new Error("No existe una cuenta creada.");
        return JSON.parse(raw);
      }
      function readUnlockToken(name) {
        try { const r = localStorage.getItem(RK(name)); return r ? JSON.parse(r) : null; } catch (_) { return null; }
      }
      function unlockErr(code, msg) { const e = new Error(msg); e.code = code; return e; }

      /* Funciones puras */
      function pinFormatoError(pin) { return /^\d{6}$/.test(String(pin == null ? "" : pin)) ? "" : "El PIN debe tener exactamente 6 dígitos."; }
      function pinEsperaMs(fallos) {
        const n = Number(fallos) || 0;
        if (n < 5) return 0;
        if (n === 5) return 30000;
        if (n === 6) return 60000;
        if (n === 7) return 300000;
        return 900000;
      }
      function pinTrasFallo(tok, ahora) {
        const fallos = (Number(tok && tok.fallos) || 0) + 1;
        if (fallos >= PIN_MAX_FALLOS) return { v: 1, vaultId: tok.vaultId, desactivado: true };
        return Object.assign({}, tok, { fallos, esperaHasta: ahora + pinEsperaMs(fallos) });
      }
      function pinEstado(tok, vId) {
        if (!tok || typeof tok !== "object" || !tok.vaultId) return "ninguno";
        if (tok.vaultId !== vId) return "otra";
        if (tok.desactivado === true) return "desactivado";
        return tok.ct && tok.salt && tok.iv ? "activo" : "ninguno";
      }
      function bioTokenValido(tok, vId) { return !!(tok && tok.vaultId === vId && tok.credId && tok.prfSalt && tok.salt && tok.iv && tok.ct); }
      function recLast4Ok(code, typed) {
        const c = normalizeRecCode(code), t = normalizeRecCode(typed);
        return c.length >= 4 && t.length === 4 && c.slice(-4) === t;
      }
      function etiquetaEspera(seg) { return seg < 60 ? seg + " s" : Math.ceil(seg / 60) + " min"; }

      /* Llave del dispositivo (HMAC no extraíble) en IndexedDB, una por cuenta */
      function idbOpen() {
        return new Promise((res, rej) => {
          if (typeof indexedDB === "undefined") { rej(new Error("Este navegador no puede guardar la llave del PIN.")); return; }
          const rq = indexedDB.open(DEV_DB, 1);
          rq.onupgradeneeded = () => { if (!rq.result.objectStoreNames.contains(DEV_STORE)) rq.result.createObjectStore(DEV_STORE); };
          rq.onsuccess = () => res(rq.result);
          rq.onerror = () => rej(rq.error || new Error("IndexedDB no disponible"));
        });
      }
      async function idbOp(mode, fn) {
        const db = await idbOpen();
        try {
          return await new Promise((res, rej) => {
            const tx = db.transaction(DEV_STORE, mode);
            const rq = fn(tx.objectStore(DEV_STORE));
            tx.oncomplete = () => res(rq ? rq.result : undefined);
            tx.onerror = () => rej(tx.error || new Error("IndexedDB"));
            tx.onabort = () => rej(tx.error || new Error("IndexedDB"));
          });
        } finally { db.close(); }
      }
      const idbGet = (k) => idbOp("readonly", (s) => s.get(k));
      const idbPut = (k, v) => idbOp("readwrite", (s) => s.put(v, k));
      const idbDel = (k) => idbOp("readwrite", (s) => s.delete(k));

      async function pinSecretWith(key, pin) {
        const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode("pin:" + pin));
        return RAC.crypto.b64(sig);
      }
      /* Crea la llave del dispositivo y envuelve una copia de la DEK con el PIN; devuelve el registro (aún sin guardar) */
      async function pinBuild(vId, rawDek, pin, iter) {
        const bad = pinFormatoError(pin);
        if (bad) throw new Error(bad);
        const it = iter || RAC.crypto.ITER;
        const key = await crypto.subtle.generateKey({ name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
        const w = await wrapDekWithSecret(rawDek, await pinSecretWith(key, pin), vId, it, "wrap-pin");
        await idbPut(vId, key);
        return { v: 1, vaultId: vId, iter: it, salt: w.salt, iv: w.iv, ct: w.ct, fallos: 0, esperaHasta: 0 };
      }
      async function enablePin(meta, rawDek, pin, iter) {
        const tok = await pinBuild(meta.vaultId, rawDek, pin, iter);
        safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(tok));
      }
      async function pinUnwrapRaw(meta, tok, pin) {
        let key = null;
        try { key = await idbGet(meta.vaultId); } catch (_) { key = null; }
        if (!key) throw unlockErr("sinllave", "Este dispositivo ya no reconoce tu PIN. Entra con tu frase o tu código de recuperación.");
        return unwrapDekWithSecret(tok, await pinSecretWith(key, pin), meta.vaultId, tok.iter, "wrap-pin");
      }
      /* PIN con control de intentos: 1-4 sin espera; 5 -> 30 s; 6 -> 60 s; 7 -> 5 min; 8-9 -> 15 min; al 10.º se desactiva */
      async function rawDekWithPin(meta, pin) {
        const tok = readUnlockToken(UNLOCK_PIN_KEY);
        const est = pinEstado(tok, meta.vaultId);
        if (est === "otra") throw unlockErr("otra", "Tu PIN era de otra cuenta; entra con tu frase o código.");
        if (est === "desactivado") throw unlockErr("desactivado", "El PIN se desactivó tras 10 intentos fallidos. Entra con tu frase o tu código de recuperación.");
        if (est !== "activo") throw unlockErr("ninguno", "Esta cuenta aún no tiene PIN. Entra con tu frase o tu código.");
        const ahora = Date.now();
        if (Number(tok.esperaHasta) > ahora) throw unlockErr("espera", "Espera " + etiquetaEspera(Math.ceil((tok.esperaHasta - ahora) / 1000)) + " antes de volver a intentar.");
        const bad = pinFormatoError(pin);
        if (bad) throw unlockErr("formato", bad);
        let raw;
        try {
          raw = await pinUnwrapRaw(meta, tok, pin);
        } catch (e) {
          if (e && e.code === "sinllave") throw e;
          const nuevo = pinTrasFallo(tok, ahora);
          try { safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(nuevo)); } catch (_) {}
          if (nuevo.desactivado) throw unlockErr("desactivado", "El PIN se desactivó tras 10 intentos fallidos. Entra con tu frase o tu código de recuperación.");
          throw unlockErr("incorrecto", "PIN incorrecto. " + (nuevo.esperaHasta > ahora ? "Espera " + etiquetaEspera(Math.ceil((nuevo.esperaHasta - ahora) / 1000)) + " para intentar de nuevo." : "Te quedan " + (PIN_MAX_FALLOS - nuevo.fallos) + " intentos antes de desactivar el PIN."));
        }
        if (tok.fallos || tok.esperaHasta) { try { safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(Object.assign({}, tok, { fallos: 0, esperaHasta: 0 }))); } catch (_) {} }
        return raw;
      }
      async function unlockWithPin(pin) {
        requireCore();
        const meta = readVaultMeta();
        const raw = await rawDekWithPin(meta, pin);
        await openWithRawDek(meta, raw);
        credCtxSet("pin", pin);
      }

      /* DEK cruda a partir del secreto que el médico acaba de usar o de lo que escribe para confirmar (siempre se pone en ceros al terminar) */
      async function rawDekFromSecret(meta, kind, secret) {
        if (kind === "pass") return unwrapDekWithSecret(meta.wrapPass, secret, meta.vaultId, meta.iter);
        if (kind === "rec") return unwrapDekWithSecret(meta.wrapRec, secret, meta.vaultId, meta.iter);
        if (kind === "pin") return pinUnwrapRaw(meta, readUnlockToken(UNLOCK_PIN_KEY) || {}, secret);
        if (kind === "bio") return unwrapDekWithSecret(readUnlockToken(UNLOCK_BIO_KEY) || {}, secret, meta.vaultId, 1, "wrap-bio");
        throw new Error("Confirma tu identidad con tu PIN, tu frase o tu código.");
      }
      async function currentRawDek(meta, cred) {
        const c = String(cred == null ? "" : cred).trim();
        if (!c) {
          if (!credCtx) throw new Error("Confirma tu identidad con tu PIN, tu frase o tu código.");
          try { return await rawDekFromSecret(meta, credCtx.kind, credCtx.secret); }
          catch (_) { credCtxClear(); throw new Error("Confirma tu identidad con tu PIN, tu frase o tu código."); }
        }
        if (/^\d{6}$/.test(c) && pinEstado(readUnlockToken(UNLOCK_PIN_KEY), meta.vaultId) === "activo") return rawDekWithPin(meta, c);
        const code = normalizeRecCode(c);
        if (/^[A-Z0-9]{24}$/.test(code)) { try { return await rawDekFromSecret(meta, "rec", code); } catch (_) {} }
        if (meta.wrapPass) { try { return await rawDekFromSecret(meta, "pass", c); } catch (_) {} }
        throw new Error("No coincide con tu PIN, tu frase ni tu código de recuperación.");
      }

      /* Face ID / huella con WebAuthn + extensión PRF. El proveedor es inyectable para las pruebas. */
      let bioProvider = { create: (o) => navigator.credentials.create(o), get: (o) => navigator.credentials.get(o) };
      let bioSoporteCache = null;
      async function bioSupport() {
        try {
          if (!window.PublicKeyCredential || !window.isSecureContext || !navigator.credentials || !navigator.credentials.create) return false;
          if (typeof PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable !== "function") return false;
          if (!(await PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable())) return false;
          if (typeof PublicKeyCredential.getClientCapabilities === "function") {
            const caps = await PublicKeyCredential.getClientCapabilities();
            if (caps && Object.prototype.hasOwnProperty.call(caps, "extension:prf") && !caps["extension:prf"]) return false;
          }
          return true;
        } catch (_) { return false; }
      }
      function bioSupportCached() { if (bioSoporteCache === null) bioSoporteCache = bioSupport(); return bioSoporteCache; }
      function prfFirst(cred) {
        try {
          const r = cred && cred.getClientExtensionResults ? cred.getClientExtensionResults() : null;
          const f = r && r.prf && r.prf.results && r.prf.results.first;
          return f ? new Uint8Array(f) : null;
        } catch (_) { return null; }
      }
      async function enableBio(meta, rawDek) {
        const prfSalt = crypto.getRandomValues(new Uint8Array(32));
        const cred = await bioProvider.create({ publicKey: {
          challenge: crypto.getRandomValues(new Uint8Array(32)),
          rp: { name: "Recetario", id: location.hostname },
          user: { id: crypto.getRandomValues(new Uint8Array(16)), name: "recetario", displayName: "Recetario" },
          pubKeyCredParams: [{ type: "public-key", alg: -7 }, { type: "public-key", alg: -257 }],
          authenticatorSelection: { authenticatorAttachment: "platform", userVerification: "required", residentKey: "preferred" },
          timeout: 60000,
          extensions: { prf: { eval: { first: prfSalt } } }
        } });
        if (!cred || !cred.rawId) throw new Error("No se pudo crear la credencial de Face ID / huella.");
        const credId = new Uint8Array(cred.rawId);
        let first = prfFirst(cred);
        if (!first) {
          const a = await bioProvider.get({ publicKey: {
            challenge: crypto.getRandomValues(new Uint8Array(32)),
            allowCredentials: [{ type: "public-key", id: credId }],
            userVerification: "required", timeout: 60000,
            extensions: { prf: { eval: { first: prfSalt } } }
          } });
          first = prfFirst(a);
        }
        if (!first) throw new Error("Este dispositivo no permite usar Face ID / huella para iniciar sesión. Sigue con tu PIN.");
        const w = await wrapDekWithSecret(rawDek, RAC.crypto.b64(first), meta.vaultId, 1, "wrap-bio");
        safeSet(RK(UNLOCK_BIO_KEY), JSON.stringify({ v: 1, vaultId: meta.vaultId, credId: RAC.crypto.b64(credId), prfSalt: RAC.crypto.b64(prfSalt), salt: w.salt, iv: w.iv, ct: w.ct }));
      }
      async function unlockWithBio() {
        requireCore();
        const meta = readVaultMeta();
        const tok = readUnlockToken(UNLOCK_BIO_KEY);
        if (!bioTokenValido(tok, meta.vaultId)) throw unlockErr("otra", tok ? "Tu Face ID / huella era de otra cuenta; entra con tu PIN, frase o código." : "Face ID / huella no está activado.");
        const a = await bioProvider.get({ publicKey: {
          challenge: crypto.getRandomValues(new Uint8Array(32)),
          allowCredentials: [{ type: "public-key", id: RAC.crypto.unb64(tok.credId) }],
          userVerification: "required", timeout: 60000,
          extensions: { prf: { eval: { first: RAC.crypto.unb64(tok.prfSalt) } } }
        } });
        const first = prfFirst(a);
        if (!first) throw new Error("Este dispositivo no devolvió la llave de Face ID / huella. Entra con tu PIN.");
        const secret = RAC.crypto.b64(first);
        const raw = await unwrapDekWithSecret(tok, secret, meta.vaultId, 1, "wrap-bio");
        await openWithRawDek(meta, raw);
        credCtxSet("bio", secret);
      }
      function bioErrMsg(e) {
        if (e && e.name === "NotAllowedError") return "Se canceló Face ID / huella. Sigue con tu PIN.";
        if (e && e.message && !(typeof DOMException !== "undefined" && e instanceof DOMException)) return e.message;
        return "No se pudo usar Face ID / huella. Sigue con tu PIN.";
      }

      async function createVault(pass, opts) {
        requireCore();
        const hasPass = String(pass || "").length > 0;
        if (hasPass && String(pass).length < 10) throw new Error("La frase debe tener al menos 10 caracteres.");
        if (!hasPass && !(opts && opts.pin)) throw new Error("La frase debe tener al menos 10 caracteres.");
        if (opts && opts.pin) { const bad = pinFormatoError(opts.pin); if (bad) throw new Error(bad); }
        const iter = (opts && opts.iter) || RAC.crypto.ITER;'''
H = rep(H, '''      async function createVault(pass, opts) {
        requireCore();
        if (String(pass || "").length < 10) throw new Error("La frase debe tener al menos 10 caracteres.");
        const iter = (opts && opts.iter) || RAC.crypto.ITER;''', NUEVO_JS, 1)
H = rep(H, "let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl;", "let wrapPass, wrapRec, dek, encPx, encRx, encSig, encImgs, encEst, encRef, encAg, encTpl, pinTok = null;", 1)
H = rep(H, '''          wrapPass = await wrapDekWithSecret(rawDek, pass, vId, iter);
          wrapRec = await wrapDekWithSecret(rawDek, recRaw, vId, iter);''', '''          wrapPass = hasPass ? await wrapDekWithSecret(rawDek, pass, vId, iter) : undefined;
          wrapRec = await wrapDekWithSecret(rawDek, recRaw, vId, iter);
          if (opts && opts.pin) pinTok = await pinBuild(vId, rawDek, opts.pin, iter);''', 1)
H = rep(H, '''          safeSet(RK("plantillas"), encTpl);
''', '''          safeSet(RK("plantillas"), encTpl);
          if (pinTok) safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(pinTok));
''', 1)
H = rep(H, '''        activePxId = null;
        touchActivity();
        renderAll();
        return formatRecCode(recRaw);''', '''        activePxId = null;
        if (opts && opts.pin) credCtxSet("pin", opts.pin); else credCtxSet("pass", pass);
        touchActivity();
        renderAll();
        return formatRecCode(recRaw);''', 1)

# ---------------------------------------------------------------- JS: unlockVault / openWithRawDek / recuperación
H = rep(H, '''        requireCore();
        const rawMeta = localStorage.getItem(RK("boveda"));
        if (!rawMeta) throw new Error("No existe bóveda creada.");
        const meta = JSON.parse(rawMeta);
        const secret = useRecovery ? normalizeRecCode(pass) : String(pass || "");
        const wrapped = useRecovery ? meta.wrapRec : meta.wrapPass;
        const rawDek = await unwrapDekWithSecret(wrapped, secret, meta.vaultId, meta.iter);
        let dek;
        try {
          dek = await importNonExtractableDek(rawDek);
        } finally {
          rawDek.fill(0);
        }
        const px = await decryptSection("pacientes",''', '''        requireCore();
        const meta = readVaultMeta();
        const secret = useRecovery ? normalizeRecCode(pass) : String(pass || "");
        if (!useRecovery && !meta.wrapPass) throw new Error("Esta cuenta no tiene frase; entra con tu PIN o tu código.");
        const rawDek = await unwrapDekWithSecret(useRecovery ? meta.wrapRec : meta.wrapPass, secret, meta.vaultId, meta.iter);
        await openWithRawDek(meta, rawDek);
        credCtxSet(useRecovery ? "rec" : "pass", secret);
      }

      /* v1.15 · abre la sesión con la DEK cruda (la importa no extraíble y la deja en ceros) */
      async function openWithRawDek(meta, rawDek) {
        let dek;
        try {
          dek = await importNonExtractableDek(rawDek);
        } finally {
          rawDek.fill(0);
        }
        const px = await decryptSection("pacientes",''', 1)
H = rep(H, '''      async function recoverWithCodeAndResetPass(code, newPass) {
        requireCore();
        if (String(newPass || "").length < 10) throw new Error("La nueva frase debe tener al menos 10 caracteres.");
        const rawMeta = localStorage.getItem(RK("boveda"));
        if (!rawMeta) throw new Error("No existe bóveda.");
        const meta = JSON.parse(rawMeta);
        const rawDek = await unwrapDekWithSecret(meta.wrapRec, normalizeRecCode(code), meta.vaultId, meta.iter);
        let wrapPass, dek;
        try {
          wrapPass = await wrapDekWithSecret(rawDek, newPass, meta.vaultId, meta.iter);
          dek = await importNonExtractableDek(rawDek);
        } finally {
          rawDek.fill(0);
        }
        meta.wrapPass = wrapPass;
        safeSet(RK("boveda"), JSON.stringify(meta));
        vaultDek = dek;
        vaultId = meta.vaultId;
        await unlockVault(newPass, false);
      }
''', '''      /* v1.15 · con opts.pin pide PIN nuevo y la frase es opcional; sin opts.pin se conserva la regla anterior (frase de 10+). */
      async function recoverWithCodeAndResetPass(code, newPass, opts) {
        requireCore();
        const pin = opts && opts.pin ? String(opts.pin) : "";
        const np = String(newPass || "");
        if (pin) { const bad = pinFormatoError(pin); if (bad) throw new Error(bad); }
        if ((np && np.length < 10) || (!np && !pin)) throw new Error("La nueva frase debe tener al menos 10 caracteres.");
        const meta = readVaultMeta();
        const rawDek = await unwrapDekWithSecret(meta.wrapRec, normalizeRecCode(code), meta.vaultId, meta.iter);
        try {
          if (np) meta.wrapPass = await wrapDekWithSecret(rawDek, np, meta.vaultId, meta.iter);
          const tok = pin ? await pinBuild(meta.vaultId, rawDek, pin, opts.iter) : null;
          safeSet(RK("boveda"), JSON.stringify(meta));
          if (tok) safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(tok));
          await openWithRawDek(meta, rawDek);
        } finally {
          rawDek.fill(0);
        }
        credCtxSet("rec", normalizeRecCode(code));
      }
''', 1)
H = rep(H, '''      function lockVault(reason) {
        vaultDek = null;''', '''      function lockVault(reason) {
        credCtxClear();
        unlockFrase = false;
        vaultDek = null;''', 1)

# ---------------------------------------------------------------- Respaldo: las claves de inicio de sesión se excluyen explícitamente
H = rep(H, "if (k && k.startsWith(R_PREFIX) && !RAC.keys.isSecret(k)) kv[k] = localStorage.getItem(k);",
           "if (k && k.startsWith(R_PREFIX) && !RAC.keys.isSecret(k) && !esUnlockKey(k)) kv[k] = localStorage.getItem(k);", 1)
H = rep(H, "Object.entries(dec.data).filter(([k]) => k.startsWith(R_PREFIX) && !RAC.keys.isSecret(k));",
           "Object.entries(dec.data).filter(([k]) => k.startsWith(R_PREFIX) && !RAC.keys.isSecret(k) && !esUnlockKey(k));", 1)

# ---------------------------------------------------------------- UI: renderAll y manejadores
H = rep(H, '''        $("hdr-lock-use").setAttribute("href", unlocked ? "#i-unlock" : "#i-lock");
''', '''        $("hdr-lock-use").setAttribute("href", unlocked ? "#i-unlock" : "#i-lock");
        renderUnlockMode();
        renderPinUi();
''', 1)

UI_JS = r'''      /* v1.15 · Tarjeta «Iniciar sesión»: PIN primero; frase o código solo si se pide o si no hay PIN */
      function renderUnlockMode() {
        if (!$("unlock-pin-wrap")) return;
        let meta = null;
        try { const r = localStorage.getItem(RK("boveda")); meta = r ? JSON.parse(r) : null; } catch (_) { meta = null; }
        if (!meta) return;
        const tok = readUnlockToken(UNLOCK_PIN_KEY), est = pinEstado(tok, meta.vaultId), tienePass = !!meta.wrapPass;
        const usarPin = est === "activo" && !unlockFrase;
        $("unlock-pin-wrap").classList.toggle("hidden", !usarPin);
        $("btn-unlock-usar-frase").classList.toggle("hidden", !usarPin);
        $("unlock-frase-wrap").classList.toggle("hidden", usarPin);
        $("btn-unlock-usar-pin").classList.toggle("hidden", est !== "activo");
        $("unlock-pass-row").classList.toggle("hidden", !tienePass);
        $("btn-vault-unlock").classList.toggle("hidden", !tienePass);
        let msg = "";
        if (est === "otra") msg = "Tu PIN era de otra cuenta; entra con tu frase o código.";
        else if (est === "desactivado") msg = "Por seguridad, el PIN se desactivó tras 10 intentos fallidos. Entra con tu frase o tu código de recuperación.";
        else if (est === "ninguno") msg = tienePass ? "Todavía no tienes PIN. Entra con tu frase y actívalo en un momento." : "Esta cuenta no tiene frase: entra con tu código de recuperación.";
        else if (Number(tok.esperaHasta) > Date.now()) msg = "Espera " + etiquetaEspera(Math.ceil((tok.esperaHasta - Date.now()) / 1000)) + " antes de volver a intentar.";
        const el = $("unlock-msg");
        el.textContent = msg;
        el.classList.toggle("hidden", !msg);
        $("unlock-intro").textContent = usarPin
          ? "Escribe tu PIN para abrir pacientes, firma y folios. La sesión se cierra sola tras 5 min sin uso o 60 s en segundo plano."
          : "Entra con tu frase o tu código de recuperación. La sesión se cierra sola tras 5 min sin uso o 60 s en segundo plano.";
        refreshBioUnlock(meta);
      }
      async function refreshBioUnlock(meta) {
        const btn = $("btn-unlock-bio");
        if (!btn) return;
        const valido = bioTokenValido(readUnlockToken(UNLOCK_BIO_KEY), meta.vaultId);
        const ok = valido && (await bioSupportCached());
        btn.classList.toggle("hidden", !(ok && !vaultDek));
      }
      function renderPinUi() {
        if (!$("pin-promo-card")) return;
        let meta = null;
        try { const r = localStorage.getItem(RK("boveda")); meta = r ? JSON.parse(r) : null; } catch (_) { meta = null; }
        const unlocked = !!vaultDek && !!meta;
        const est = meta ? pinEstado(readUnlockToken(UNLOCK_PIN_KEY), meta.vaultId) : "ninguno";
        $("pin-promo-card").classList.toggle("hidden", !(unlocked && est !== "activo"));
        $("btn-pin-change").textContent = est === "activo" ? "Cambiar PIN" : "Crear PIN";
        if (unlocked) refreshBioSettings(meta);
      }
      async function refreshBioSettings(meta) {
        const valido = bioTokenValido(readUnlockToken(UNLOCK_BIO_KEY), meta.vaultId);
        const soporte = await bioSupportCached();
        $("btn-bio-toggle").classList.toggle("hidden", !(soporte || valido));
        $("btn-bio-toggle").textContent = valido ? "Desactivar Face ID / huella" : "Activar Face ID / huella";
        $("btn-promo-bio").classList.toggle("hidden", !(soporte && !valido));
      }
      ["v-unlock-pin", "v-create-pin", "v-create-pin2", "pin-new", "pin-new2", "rec-new-pin"].forEach((id) => {
        $(id).addEventListener("input", () => { const v = $(id).value.replace(/\D/g, "").slice(0, 6); if (v !== $(id).value) $(id).value = v; });
      });

      $("btn-hdr-px").addEventListener("click", () => setTab(vaultDek ? "pacientes" : "inicio"));
      $("btn-go-receta").addEventListener("click", () => setTab("receta"));
      $("btn-go-pacientes").addEventListener("click", () => setTab("pacientes"));
      $("btn-lock-now").addEventListener("click", () => { if (vaultDek) { lockVault("Sesión cerrada manualmente"); showToast("Sesión cerrada."); } else setTab("inicio"); });
      $("btn-vault-lock-dash").addEventListener("click", () => { lockVault("Sesión cerrada manualmente"); showToast("Sesión cerrada."); });

      $("btn-create-frase-toggle").addEventListener("click", () => $("create-frase-wrap").classList.toggle("hidden"));
      $("btn-vault-create").addEventListener("click", async () => {
        const pin = $("v-create-pin").value, pin2 = $("v-create-pin2").value;
        const p1 = $("v-create-pass").value, p2 = $("v-create-pass2").value;
        const bad = pinFormatoError(pin);
        if (bad) { showToast(bad); return; }
        if (pin !== pin2) { showToast("Los PIN no coinciden."); return; }
        if (p1 !== p2) { showToast("Las frases no coinciden."); return; }
        try {
          const code = await createVault(p1, { pin });
          ["v-create-pin", "v-create-pin2", "v-create-pass", "v-create-pass2"].forEach((id) => { $(id).value = ""; });
          $("rec-code-display").textContent = code;
          $("rec-confirm-4").value = "";
          $("rec-show-mode").classList.remove("hidden");
          $("rec-use-mode").classList.add("hidden");
          $("modal-recovery").classList.add("open");
        } catch (e) { showToast(e.message || "Error al crear la cuenta"); }
      });

      $("btn-unlock-pin").addEventListener("click", async () => {
        const pin = $("v-unlock-pin").value;
        try {
          await unlockWithPin(pin);
          $("v-unlock-pin").value = "";
          unlockFrase = false;
          showToast("Sesión iniciada.");
        } catch (e) {
          $("v-unlock-pin").value = "";
          renderUnlockMode();
          const msg = (e && e.message && !(typeof DOMException !== "undefined" && e instanceof DOMException)) ? e.message : "No se pudo iniciar sesión con el PIN.";
          const el = $("unlock-msg"); el.textContent = msg; el.classList.remove("hidden");
          showToast(msg);
        }
      });
      $("v-unlock-pin").addEventListener("keydown", (ev) => { if (ev.key === "Enter") $("btn-unlock-pin").click(); });
      $("btn-unlock-bio").addEventListener("click", async () => {
        try {
          await unlockWithBio();
          unlockFrase = false;
          showToast("Sesión iniciada.");
        } catch (e) { showToast(bioErrMsg(e)); }
      });
      $("btn-unlock-usar-frase").addEventListener("click", () => { unlockFrase = true; renderUnlockMode(); });
      $("btn-unlock-usar-pin").addEventListener("click", () => { unlockFrase = false; renderUnlockMode(); });

      $("btn-vault-unlock").addEventListener("click", async () => {
        const p = $("v-unlock-pass").value;
        try {
          await unlockVault(p, false);
          $("v-unlock-pass").value = "";
          unlockFrase = false;
          showToast("Sesión iniciada.");
        } catch (e) { showToast(e && /no tiene frase/.test(e.message || "") ? e.message : "Frase incorrecta o error al iniciar sesión."); }
      });

      $("btn-vault-open-rec").addEventListener("click", () => {
        $("rec-show-mode").classList.add("hidden");
        $("rec-use-mode").classList.remove("hidden");
        $("modal-recovery").classList.add("open");
      });
      function recTryClose() {
        const showing = !$("rec-show-mode").classList.contains("hidden");
        if (showing) {
          if (!recLast4Ok($("rec-code-display").textContent, $("rec-confirm-4").value)) { showToast("Escribe los últimos 4 caracteres del código para confirmar que lo anotaste."); return; }
          $("rec-code-display").textContent = "";
          $("rec-confirm-4").value = "";
        }
        $("modal-recovery").classList.remove("open");
      }
      $("btn-rec-close").addEventListener("click", recTryClose);
      $("btn-rec-ack").addEventListener("click", recTryClose);
      $("btn-rec-recover").addEventListener("click", async () => {
        const pin = $("rec-new-pin").value;
        const bad = pinFormatoError(pin);
        if (bad) { showToast(bad); return; }
        try {
          await recoverWithCodeAndResetPass($("rec-code-input").value, $("rec-new-pass").value, { pin });
          $("rec-code-input").value = ""; $("rec-new-pass").value = ""; $("rec-new-pin").value = "";
          $("modal-recovery").classList.remove("open");
          unlockFrase = false;
          showToast("Cuenta recuperada y PIN nuevo guardado.");
        } catch (e) { showToast(e && /frase/.test(e.message || "") ? e.message : "Código de recuperación inválido."); }
      });

      /* v1.15 · Hoja de PIN / Face ID: crear o cambiar PIN y activar o quitar Face ID / huella */
      let pinSheetMode = "pin";
      function openPinSheet(mode) {
        pinSheetMode = mode;
        let est = "ninguno";
        try { est = pinEstado(readUnlockToken(UNLOCK_PIN_KEY), readVaultMeta().vaultId); } catch (_) {}
        $("pin-modal-title").textContent = mode === "bio" ? "Activar Face ID / huella" : (est === "activo" ? "Cambiar PIN" : "Activa tu PIN");
        $("pin-modal-txt").textContent = mode === "bio"
          ? "Se usa el Face ID o la huella de este teléfono para iniciar sesión. Tu PIN seguirá funcionando."
          : "Elige un PIN de 6 dígitos. Solo funciona en este teléfono; con tu código de recuperación siempre podrás volver a entrar.";
        $("btn-pin-ok").textContent = mode === "bio" ? "Activar" : "Guardar PIN";
        $("pin-auth-wrap").classList.toggle("hidden", !!credCtx);
        $("pin-new-wrap").classList.toggle("hidden", mode === "bio");
        ["pin-auth", "pin-new", "pin-new2"].forEach((id) => { $(id).value = ""; });
        $("modal-pin").classList.add("open");
      }
      function closePinSheet(limpiarCtx) {
        $("modal-pin").classList.remove("open");
        ["pin-auth", "pin-new", "pin-new2"].forEach((id) => { $(id).value = ""; });
        if (limpiarCtx) credCtxClear();
      }
      $("btn-promo-pin").addEventListener("click", () => openPinSheet("pin"));
      $("btn-pin-change").addEventListener("click", () => openPinSheet("pin"));
      $("btn-promo-bio").addEventListener("click", () => openPinSheet("bio"));
      $("btn-bio-toggle").addEventListener("click", () => {
        let valido = false;
        try { valido = bioTokenValido(readUnlockToken(UNLOCK_BIO_KEY), readVaultMeta().vaultId); } catch (_) {}
        if (valido) { localStorage.removeItem(RK(UNLOCK_BIO_KEY)); showToast("Face ID / huella desactivado."); renderAll(); }
        else openPinSheet("bio");
      });
      $("btn-pin-close").addEventListener("click", () => closePinSheet(true));
      $("btn-pin-ok").addEventListener("click", async () => {
        let raw = null;
        try {
          const meta = readVaultMeta();
          let p1 = "";
          if (pinSheetMode === "pin") {
            p1 = $("pin-new").value;
            const bad = pinFormatoError(p1);
            if (bad) { showToast(bad); return; }
            if (p1 !== $("pin-new2").value) { showToast("Los PIN no coinciden."); return; }
          }
          raw = await currentRawDek(meta, credCtx ? "" : $("pin-auth").value);
          if (pinSheetMode === "pin") {
            const ctxPin = !!credCtx && credCtx.kind === "pin";
            await enablePin(meta, raw, p1);
            if (ctxPin) credCtxSet("pin", p1);
            showToast("PIN guardado.");
          } else {
            await enableBio(meta, raw);
            showToast("Face ID / huella activado.");
          }
          closePinSheet(false);
          renderAll();
        } catch (e) {
          showToast(pinSheetMode === "bio" ? bioErrMsg(e) : ((e && e.message && !(typeof DOMException !== "undefined" && e instanceof DOMException)) ? e.message : "No se pudo guardar el PIN."));
        } finally {
          if (raw) raw.fill(0);
        }
      });
'''
ANTES_UI = '''      $("btn-hdr-px").addEventListener("click", () => setTab(vaultDek ? "pacientes" : "inicio"));
      $("btn-go-receta").addEventListener("click", () => setTab("receta"));
      $("btn-go-pacientes").addEventListener("click", () => setTab("pacientes"));
      $("btn-lock-now").addEventListener("click", () => { if (vaultDek) { lockVault("Bloqueada manualmente"); showToast("Bóveda bloqueada."); } else setTab("inicio"); });
      $("btn-vault-lock-dash").addEventListener("click", () => { lockVault("Bloqueada manualmente"); showToast("Bóveda bloqueada."); });

      $("btn-vault-create").addEventListener("click", async () => {
        const p1 = $("v-create-pass").value, p2 = $("v-create-pass2").value;
        if (p1 !== p2) { showToast("Las frases no coinciden."); return; }
        try {
          const code = await createVault(p1);
          $("v-create-pass").value = ""; $("v-create-pass2").value = "";
          $("rec-code-display").textContent = code;
          $("rec-show-mode").classList.remove("hidden");
          $("rec-use-mode").classList.add("hidden");
          $("modal-recovery").classList.add("open");
        } catch (e) { showToast(e.message || "Error al crear bóveda"); }
      });

      $("btn-vault-unlock").addEventListener("click", async () => {
        const p = $("v-unlock-pass").value;
        try {
          await unlockVault(p, false);
          $("v-unlock-pass").value = "";
          showToast("Bóveda abierta.");
        } catch (_) { showToast("Frase incorrecta o error al abrir bóveda."); }
      });

      $("btn-vault-open-rec").addEventListener("click", () => {
        $("rec-show-mode").classList.add("hidden");
        $("rec-use-mode").classList.remove("hidden");
        $("modal-recovery").classList.add("open");
      });
      $("btn-rec-close").addEventListener("click", () => $("modal-recovery").classList.remove("open"));
      $("btn-rec-ack").addEventListener("click", () => $("modal-recovery").classList.remove("open"));
      $("btn-rec-recover").addEventListener("click", async () => {
        try {
          await recoverWithCodeAndResetPass($("rec-code-input").value, $("rec-new-pass").value);
          $("rec-code-input").value = ""; $("rec-new-pass").value = "";
          $("modal-recovery").classList.remove("open");
          showToast("Bóveda recuperada y nueva frase guardada.");
        } catch (_) { showToast("Código inválido o frase muy corta (mín. 10 chars)."); }
      });
'''
H = rep(H, ANTES_UI, UI_JS, 1)

# ---------------------------------------------------------------- Pruebas 88-93
TESTS = r'''
        /* v1.15 · cuenta temporal con PIN (iter bajo, vaultId aleatorio): restaura claves, memoria y borra solo su llave de prueba en IndexedDB */
        const scratchPin = async (fn) => {
          const keys = vaultKeyList().concat(RECETA_UNLOCK_KEYS);
          const snapKeys = keys.map((k) => [k, localStorage.getItem(k)]);
          const sv = { dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs, ag: stateAgenda, tp: statePlantillas, sig: stateFirma, imgs: stateImgs, act: activePxId };
          const svBio = bioProvider;
          let tmpId = "";
          try {
            const code = await createVault("", { iter: 1000, pin: "482913" });
            tmpId = vaultId;
            return await fn(code);
          } finally {
            bioProvider = svBio;
            credCtxClear();
            if (tmpId) { try { await idbDel(tmpId); } catch (_) {} }
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = sv.dek; vaultId = sv.id; statePacientes = sv.px; stateRecetas = sv.rx; stateEstudios = sv.est; stateRefs = sv.ref; stateAgenda = sv.ag; statePlantillas = sv.tp; stateFirma = sv.sig; stateImgs = sv.imgs; activePxId = sv.act;
          }
        };
        const tokPin = () => readUnlockToken(UNLOCK_PIN_KEY);

        await ta("88. PIN: el correcto abre la sesión, el incorrecto se rechaza y suma fallos, el mal formado no cuenta y el éxito reinicia los fallos (v1.15)", () => scratchPin(async () => {
          const meta = readVaultMeta(), t0 = tokPin();
          const activo = pinEstado(t0, meta.vaultId) === "activo" && !meta.wrapPass && !JSON.stringify(t0).includes("482913");
          lockVault("t88");
          let malo = false; try { await unlockWithPin("111111"); } catch (_) { malo = true; }
          const f1 = tokPin().fallos;
          let fmt = false; try { await unlockWithPin("12ab"); } catch (e) { fmt = e.code === "formato"; }
          const f2 = tokPin().fallos, cerrado = vaultDek === null;
          await unlockWithPin("482913");
          return activo && malo && f1 === 1 && fmt && f2 === 1 && cerrado && vaultDek !== null && tokPin().fallos === 0;
        }));

        await ta("89. PIN: espera creciente (5 -> 30 s, 6 -> 60 s, 7 -> 5 min, 8-9 -> 15 min) y desactivación al 10.º fallo; después solo frase o código (v1.15)", () => scratchPin(async () => {
          const pureEsp = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(pinEsperaMs).join() === "0,0,0,0,30000,60000,300000,900000,900000";
          let tk = { v: 1, vaultId: "v_x", fallos: 0, esperaHasta: 0, ct: "a", salt: "b", iv: "c" };
          for (let i = 0; i < 4; i++) tk = pinTrasFallo(tk, 1000);
          const p4 = tk.fallos === 4 && tk.esperaHasta === 1000;
          tk = pinTrasFallo(tk, 1000);
          const p5 = tk.fallos === 5 && tk.esperaHasta === 31000;
          const d = pinTrasFallo(Object.assign({}, tk, { fallos: 9 }), 1000);
          const pDes = d.desactivado === true && !d.ct && pinEstado(d, "v_x") === "desactivado";
          lockVault("t89");
          for (let i = 0; i < 5; i++) { try { await unlockWithPin("111111"); } catch (_) {} }
          const t5 = tokPin(), espera = t5.fallos === 5 && t5.esperaHasta > Date.now();
          let bloqueado = false; try { await unlockWithPin("482913"); } catch (e) { bloqueado = e.code === "espera"; }
          for (let i = 0; i < 5; i++) {
            const x = tokPin(); x.esperaHasta = 0; localStorage.setItem(RK(UNLOCK_PIN_KEY), JSON.stringify(x));
            try { await unlockWithPin("111111"); } catch (_) {}
          }
          const fin = tokPin(), apagado = fin.desactivado === true && !fin.ct;
          let rechazo = false; try { await unlockWithPin("482913"); } catch (e) { rechazo = e.code === "desactivado"; }
          return pureEsp && p4 && p5 && pDes && espera && bloqueado && apagado && rechazo && vaultDek === null;
        }));

        await ta("90. Face ID / huella: con un proveedor PRF falso abre la sesión; con otro PRF falla; la credencial no lleva el nombre del médico (v1.15)", () => scratchPin(async () => {
          let optsCreate = null;
          const mk = (label) => ({
            create: async (o) => { optsCreate = o; return { rawId: new Uint8Array([9, 8, 7, 6]).buffer, getClientExtensionResults: () => ({ prf: { enabled: true } }) }; },
            get: async (o) => {
              const salt = new Uint8Array(o.publicKey.extensions.prf.eval.first), lab = new TextEncoder().encode(label);
              const buf = new Uint8Array(lab.length + salt.length); buf.set(lab, 0); buf.set(salt, lab.length);
              const first = await crypto.subtle.digest("SHA-256", buf);
              return { getClientExtensionResults: () => ({ prf: { results: { first } } }) };
            }
          });
          const meta = readVaultMeta();
          bioProvider = mk("A");
          const raw = await currentRawDek(meta, "");
          await enableBio(meta, raw); raw.fill(0);
          const o = optsCreate.publicKey, tok = readUnlockToken(UNLOCK_BIO_KEY);
          const cred = bioTokenValido(tok, meta.vaultId) && o.rp.name === "Recetario" && o.user.name === "recetario" && o.user.displayName === "Recetario" &&
            o.authenticatorSelection.userVerification === "required" && o.authenticatorSelection.authenticatorAttachment === "platform" && o.pubKeyCredParams.some((p) => p.alg === -7);
          lockVault("t90");
          await unlockWithBio();
          const abre = vaultDek !== null;
          lockVault("t90b");
          bioProvider = mk("B");
          let rechaza = false; try { await unlockWithBio(); } catch (_) { rechaza = true; }
          return cred && abre && rechaza && vaultDek === null;
        }));

        await ta("91. Un registro de PIN o de Face ID de otra cuenta (otro vaultId) se ignora con aviso y el código sigue abriendo (v1.15)", () => scratchPin(async (code) => {
          const meta = readVaultMeta(), otra = Object.assign({}, tokPin(), { vaultId: "v_OTRA" });
          localStorage.setItem(RK(UNLOCK_PIN_KEY), JSON.stringify(otra));
          lockVault("t91");
          let cod = "", msg = "";
          try { await unlockWithPin("482913"); } catch (e) { cod = e.code; msg = e.message; }
          const ign = pinEstado(otra, meta.vaultId) === "otra" && cod === "otra" && /otra cuenta/.test(msg) && vaultDek === null;
          const bio = { v: 1, vaultId: "v_OTRA", credId: "a", prfSalt: "b", salt: "c", iv: "d", ct: "e" };
          const bioIgn = !bioTokenValido(bio, meta.vaultId) && bioTokenValido(Object.assign({}, bio, { vaultId: meta.vaultId }), meta.vaultId);
          await unlockVault(code, true);
          return ign && bioIgn && vaultDek !== null;
        }));

        await ta("92. El respaldo a-v2 no exporta ni importa las claves *_unlock_* (PIN y Face ID), aunque existan en el teléfono (v1.15)", () => scratchPin(async () => {
          const meta = readVaultMeta();
          localStorage.setItem(RK(UNLOCK_BIO_KEY), JSON.stringify({ v: 1, vaultId: meta.vaultId, credId: "x", prfSalt: "y", salt: "z", iv: "w", ct: "BIOCT" }));
          const pinAntes = localStorage.getItem(RK(UNLOCK_PIN_KEY));
          const env = await exportRecetaBackup("clave-bk-unl-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-unl-8");
          const ks = Object.keys(opened.data);
          const sinTok = ks.length > 0 && ks.every((k) => k.indexOf("_unlock_") === -1) && JSON.stringify(opened.data).indexOf("BIOCT") === -1 && JSON.stringify(opened.data).indexOf(JSON.parse(pinAntes).ct) === -1;
          const mal = await RAC.backup.seal("a-v2", { app: "receta", version: VERSION, ts: "x", data: { [RK(UNLOCK_PIN_KEY)]: "{\"x\":1}", [RK(UNLOCK_BIO_KEY)]: "{\"x\":2}" } }, "clave-bk-unl-8", {}, { iter: 1000 });
          await importRecetaBackup(mal, "clave-bk-unl-8");
          return sinTok && localStorage.getItem(RK(UNLOCK_PIN_KEY)) === pinAntes && localStorage.getItem(RK(UNLOCK_BIO_KEY)).indexOf("BIOCT") !== -1 && RECETA_UNLOCK_KEYS.every((k) => RAC.keys.isSecret(k) && esUnlockKey(k));
        }));

        await ta("93. Alta solo con PIN (sin frase): la frase da error claro, el código con PIN nuevo recupera, el PIN viejo deja de servir y se piden los 4 últimos del código (v1.15)", () => scratchPin(async (code) => {
          const meta = readVaultMeta();
          const sinFrase = !meta.wrapPass && !!meta.wrapRec && normalizeRecCode(code).length === 24;
          lockVault("t93");
          let msg = ""; try { await unlockVault("cualquier-frase-larga", false); } catch (e) { msg = e.message; }
          const errFrase = /no tiene frase/.test(msg) && vaultDek === null;
          await recoverWithCodeAndResetPass(code, "", { pin: "735192", iter: 1000 });
          const abre = vaultDek !== null && !readVaultMeta().wrapPass;
          lockVault("t93b");
          let viejo = false; try { await unlockWithPin("482913"); } catch (_) { viejo = true; }
          await unlockWithPin("735192");
          const C = "ABCD-EFGH-JKLM-NPQR-STUV-WXYZ";
          const l4 = recLast4Ok(C, "wxyz") && !recLast4Ok(C, "WXY1") && !recLast4Ok(C, "") && !recLast4Ok(C, "XYZ");
          return sinFrase && errFrase && abre && viejo && vaultDek !== null && l4;
        }));
'''
H = rep(H, '''
        const passCount = res.filter((x) => x.pass).length;''', TESTS + '''
        const passCount = res.filter((x) => x.pass).length;''', 1)

# ---------------------------------------------------------------- e2e
E2E = rep(E2E, """  await recPage.fill('#v-create-pass', 'frase-e2e-segura-10');
  await recPage.fill('#v-create-pass2', 'frase-e2e-segura-10');
  await recPage.click('#btn-vault-create');
  await recPage.waitForSelector('#modal-recovery.open', { timeout: 8000 });
  const recCode = await recPage.textContent('#rec-code-display');
  await recPage.click('#btn-rec-ack');
  ok('Recetario crea bóveda cifrada y muestra código de recuperación de 24 chars', (recCode || '').replace(/-/g, '').trim().length === 24, recCode);
""", """  await recPage.fill('#v-create-pin', '482913');
  await recPage.fill('#v-create-pin2', '482913');
  await recPage.click('#btn-vault-create');
  await recPage.waitForSelector('#modal-recovery.open', { timeout: 8000 });
  const recCode = await recPage.textContent('#rec-code-display');
  await recPage.click('#btn-rec-ack');
  const sigueAbierto = await recPage.evaluate(() => document.getElementById('modal-recovery').classList.contains('open'));
  await recPage.fill('#rec-confirm-4', (recCode || '').replace(/[^A-Z0-9]/gi, '').slice(-4));
  await recPage.click('#btn-rec-ack');
  ok('Recetario v1.15 crea la cuenta con PIN, muestra el código de 24 chars y solo se cierra al teclear sus 4 últimos', (recCode || '').replace(/-/g, '').trim().length === 24 && sigueAbierto, recCode);
""", 1)
E2E = rep(E2E, """  const recNoClear = """, """  const unlTok = await recPage.evaluate(() => localStorage.getItem('ra_v1_receta_unlock_pin_token') || '');
  ok('Recetario v1.15: el registro del PIN existe, es cifrado y no contiene el PIN', unlTok.length > 50 && !unlTok.includes('482913'));
  const recNoClear = """, 1)
E2E = rep(E2E, "Abre tu bóveda para revisarla", "Inicia sesión para revisarla", 2)
E2E = rep(E2E, """    await recPage.fill('#v-unlock-pass', 'frase-e2e-segura-10');
    await recPage.click('#btn-vault-unlock');""", """    await recPage.fill('#v-unlock-pin', '482913');
    await recPage.click('#btn-unlock-pin');""", 1)

save(base + r"\index.html", H); save(base + r"\sw.js", S); save(base + r"\manifest.json", M)
save(root + r"\index.html", HUB); save(root + r"\pruebas\e2e_ra.cjs", E2E)
print("ok v1.15")
