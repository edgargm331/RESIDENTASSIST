# Recetario v1.15 · correcciones de la revisión de seguridad (misma versión, mismas 93 pruebas).
# 1 credencial en RAM 60 s, sin «rec», se borra al ir a segundo plano y «Cambiar PIN» pide el PIN actual;
# 2 cerrar sesión cierra la hoja del PIN; 3 intentos en paralelo (bandera + fallo contado antes del PBKDF2);
# 4 llave del PIN con keyId; 5 Face ID sin PRF al crear pide un segundo toque; 6 almacenamiento persistente;
# 7 sin «Bóveda» en nombres de pruebas; 8 pruebas 88, 90, 91 y 93 extendidas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)

# ---------------------------------------------------------------- 1 · credCtx
H = rep(H, "(solo RAM, 2 min) para activar PIN o Face ID sin pedirlo otra vez", "(solo RAM, 60 s; nunca el código de recuperación) para crear el primer PIN o activar Face ID sin pedirlo otra vez", 1)
H = rep(H, "      let unlockFrase = false;\n", '''      let unlockFrase = false;
      let pinVerificando = false; // v1.15 fix1 · mientras se verifica un PIN se ignoran toques y envíos
      let bioPendiente = null, pinSheetUseCtx = false, pinSheetBusy = false;
      /* Almacenamiento persistente: pide al navegador que no borre IndexedDB/localStorage por falta de espacio. No bloquea ni falla. */
      function pedirPersistencia() { try { if (navigator.storage && navigator.storage.persist) { const p = navigator.storage.persist(); if (p && p.catch) p.catch(() => {}); } } catch (_) {} }
''', 1)
H = rep(H, "function credCtxSet(kind, secret) { credCtxClear(); credCtx = { kind, secret: String(secret) }; credCtxTimer = setTimeout(credCtxClear, 120000); }",
'''function credCtxSet(kind, secret) {
        credCtxClear();
        if (kind === "rec") return; // el código de recuperación no se reutiliza
        credCtx = { kind, secret: String(secret) };
        credCtxTimer = setTimeout(credCtxClear, 60000);
      }
      document.addEventListener("visibilitychange", () => { if (document.hidden) credCtxClear(); });''', 1)
H = rep(H, '''        $("pin-auth-wrap").classList.toggle("hidden", !!credCtx);''',
'''        // Con PIN activo, «Cambiar PIN» siempre pide el PIN actual; para el primer PIN o Face ID se puede reutilizar la credencial reciente.
        pinSheetUseCtx = !!credCtx && !(mode === "pin" && est === "activo");
        bioPendiente = null;
        $("btn-pin-ok").classList.remove("hidden"); $("btn-bio-confirm").classList.add("hidden");
        $("pin-auth-wrap").classList.toggle("hidden", pinSheetUseCtx);''', 1)

# ---------------------------------------------------------------- 2 · lockVault cierra la hoja del PIN
H = rep(H, "      function lockVault(reason) {\n        credCtxClear();\n        unlockFrase = false;\n",
           "      function lockVault(reason) {\n        credCtxClear();\n        closePinSheet(true);\n        unlockFrase = false;\n", 1)
H = rep(H, '''        $("modal-pin").classList.remove("open");
        ["pin-auth", "pin-new", "pin-new2"].forEach((id) => { $(id).value = ""; });
        if (limpiarCtx) credCtxClear();''', '''        $("modal-pin").classList.remove("open");
        ["pin-auth", "pin-new", "pin-new2"].forEach((id) => { $(id).value = ""; });
        bioPendiente = null;
        $("btn-pin-ok").classList.remove("hidden"); $("btn-bio-confirm").classList.add("hidden");
        if (limpiarCtx) credCtxClear();''', 1)

# ---------------------------------------------------------------- 4 · llave del PIN con keyId
H = rep(H, '''        const key = await crypto.subtle.generateKey({ name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
        const w = await wrapDekWithSecret(rawDek, await pinSecretWith(key, pin), vId, it, "wrap-pin");
        await idbPut(vId, key);
        return { v: 1, vaultId: vId, iter: it, salt: w.salt, iv: w.iv, ct: w.ct, fallos: 0, esperaHasta: 0 };
      }
      async function enablePin(meta, rawDek, pin, iter) {
        const tok = await pinBuild(meta.vaultId, rawDek, pin, iter);
        safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(tok));
      }''', '''        const key = await crypto.subtle.generateKey({ name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
        const w = await wrapDekWithSecret(rawDek, await pinSecretWith(key, pin), vId, it, "wrap-pin");
        const keyId = "k_" + randomId(16);
        await idbPut(keyId, key); // primero la llave nueva; el registro la apunta con keyId
        return { v: 1, vaultId: vId, keyId, iter: it, salt: w.salt, iv: w.iv, ct: w.ct, fallos: 0, esperaHasta: 0 };
      }
      /* Registros viejos de v1.15 sin keyId usan el vaultId como clave de la llave */
      function pinKeyIdOf(tok) { return tok ? (tok.keyId || tok.vaultId) : ""; }
      /* Escribe el registro y solo después borra la llave anterior de la misma cuenta */
      async function pinCommit(tok) {
        const prev = readUnlockToken(UNLOCK_PIN_KEY);
        safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(tok));
        if (prev && prev.vaultId === tok.vaultId && pinKeyIdOf(prev) && pinKeyIdOf(prev) !== tok.keyId) { try { await idbDel(pinKeyIdOf(prev)); } catch (_) {} }
      }
      async function enablePin(meta, rawDek, pin, iter) {
        const tok = await pinBuild(meta.vaultId, rawDek, pin, iter);
        await pinCommit(tok);
      }''', 1)
H = rep(H, "try { key = await idbGet(meta.vaultId); } catch (_) { key = null; }", "try { key = await idbGet(pinKeyIdOf(tok) || meta.vaultId); } catch (_) { key = null; }", 1)
H = rep(H, "          if (tok) safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(tok));\n", "          if (tok) await pinCommit(tok);\n", 1)

# ---------------------------------------------------------------- 3 · intentos en paralelo y fallo contado antes del PBKDF2
H = rep(H, "      /* PIN con control de intentos: 1-4 sin espera; 5 -> 30 s; 6 -> 60 s; 7 -> 5 min; 8-9 -> 15 min; al 10.º se desactiva */\n      async function rawDekWithPin(meta, pin) {\n        const tok = readUnlockToken(UNLOCK_PIN_KEY);\n",
'''      /* PIN con control de intentos: 1-4 sin espera; 5 -> 30 s; 6 -> 60 s; 7 -> 5 min; 8-9 -> 15 min; al 10.º se desactiva.
         El intento se cuenta ANTES de derivar la llave (cerrar la pestaña a medias no lo regala) y una sola verificación a la vez.
         Límites conocidos: el reloj del teléfono puede adelantarse para saltar una espera, y quien ejecute JavaScript en este origen
         puede reescribir el contador; el PIN protege contra quien tiene el teléfono, no contra código malicioso en la página. */
      async function rawDekWithPin(meta, pin) {
        if (pinVerificando) throw unlockErr("ocupado", "Verificando tu PIN; espera un momento.");
        const tok = readUnlockToken(UNLOCK_PIN_KEY);
''', 1)
H = rep(H, '''        let raw;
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
      }''', '''        const n = (Number(tok.fallos) || 0) + 1;
        pinVerificando = true;
        try {
          try { safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(Object.assign({}, tok, { fallos: n, esperaHasta: ahora + pinEsperaMs(n) }))); } catch (_) {}
          let raw;
          try {
            raw = await pinUnwrapRaw(meta, tok, pin);
          } catch (e) {
            if (e && e.code === "sinllave") { try { safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(tok)); } catch (_) {} throw e; }
            const nuevo = pinTrasFallo(tok, ahora);
            try { safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(nuevo)); } catch (_) {}
            if (nuevo.desactivado) {
              try { await idbDel(pinKeyIdOf(tok)); } catch (_) {}
              throw unlockErr("desactivado", "El PIN se desactivó tras 10 intentos fallidos. Entra con tu frase o tu código de recuperación.");
            }
            throw unlockErr("incorrecto", "PIN incorrecto. " + (nuevo.esperaHasta > ahora ? "Espera " + etiquetaEspera(Math.ceil((nuevo.esperaHasta - ahora) / 1000)) + " para intentar de nuevo." : "Te quedan " + (PIN_MAX_FALLOS - nuevo.fallos) + " intentos antes de desactivar el PIN."));
          }
          try { safeSet(RK(UNLOCK_PIN_KEY), JSON.stringify(Object.assign({}, tok, { fallos: 0, esperaHasta: 0 }))); } catch (_) {}
          return raw;
        } finally {
          pinVerificando = false;
        }
      }''', 1)
H = rep(H, '''      $("btn-unlock-pin").addEventListener("click", async () => {
        const pin = $("v-unlock-pin").value;
        try {
          await unlockWithPin(pin);''', '''      $("btn-unlock-pin").addEventListener("click", async () => {
        if (pinVerificando || $("btn-unlock-pin").disabled) return;
        const pin = $("v-unlock-pin").value;
        $("btn-unlock-pin").disabled = true;
        try {
          await unlockWithPin(pin);''', 1)
H = rep(H, '''          showToast(msg);
        }
      });
      $("v-unlock-pin").addEventListener("keydown"''', '''          showToast(msg);
        } finally {
          $("btn-unlock-pin").disabled = false;
        }
      });
      $("v-unlock-pin").addEventListener("keydown"''', 1)

# ---------------------------------------------------------------- 5 · Face ID sin PRF al crear: segundo toque
OLD_BIO = '''      async function enableBio(meta, rawDek) {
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
          const a = await bioProvider.get({ publicKey: {'''
NEW_BIO = '''      /* Sin «pendiente»: crea la credencial. Si el dispositivo ya devuelve PRF, termina; si no, regresa {pendiente} y un SEGUNDO toque del
         usuario (botón «Confirmar Face ID / huella») llama otra vez con ese pendiente para hacer el get(). Nunca se llama get() solo. */
      async function enableBio(meta, rawDek, pendiente) {
        let credId, prfSalt, first = null;
        if (pendiente) {
          credId = RAC.crypto.unb64(pendiente.credId); prfSalt = RAC.crypto.unb64(pendiente.prfSalt);
        } else {
          prfSalt = crypto.getRandomValues(new Uint8Array(32));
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
          credId = new Uint8Array(cred.rawId);
          first = prfFirst(cred);
          if (!first) return { pendiente: { credId: RAC.crypto.b64(credId), prfSalt: RAC.crypto.b64(prfSalt) } };
        }
        if (!first) {
          const a = await bioProvider.get({ publicKey: {'''
H = rep(H, OLD_BIO, NEW_BIO, 1)
H = rep(H, '''ct: w.ct }));
      }
      async function unlockWithBio() {''', '''ct: w.ct }));
        return null;
      }
      async function unlockWithBio() {''', 1)
H = rep(H, '''      <button type="button" class="btn btn-primary" id="btn-pin-ok">Guardar PIN</button>
''', '''      <button type="button" class="btn btn-primary" id="btn-pin-ok">Guardar PIN</button>
      <button type="button" class="btn btn-primary hidden" id="btn-bio-confirm">Confirmar Face ID / huella</button>
''', 1)

OLD_OK = '''      $("btn-pin-ok").addEventListener("click", async () => {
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
NEW_OK = '''      $("btn-pin-ok").addEventListener("click", async () => {
        if (pinSheetBusy || pinVerificando) return;
        pinSheetBusy = true; $("btn-pin-ok").disabled = true;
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
          raw = await currentRawDek(meta, pinSheetUseCtx && credCtx ? "" : $("pin-auth").value);
          if (pinSheetMode === "pin") {
            const ctxPin = !!credCtx && credCtx.kind === "pin";
            await enablePin(meta, raw, p1);
            if (ctxPin) credCtxSet("pin", p1);
            pedirPersistencia();
            showToast("PIN guardado.");
          } else {
            const r = await enableBio(meta, raw);
            if (r && r.pendiente) {
              bioPendiente = r.pendiente;
              $("btn-pin-ok").classList.add("hidden"); $("btn-bio-confirm").classList.remove("hidden");
              $("pin-modal-txt").textContent = "Listo. Toca «Confirmar Face ID / huella» para terminar.";
              return;
            }
            showToast("Face ID / huella activado.");
          }
          closePinSheet(false);
          renderAll();
        } catch (e) {
          showToast(pinSheetMode === "bio" ? bioErrMsg(e) : ((e && e.message && !(typeof DOMException !== "undefined" && e instanceof DOMException)) ? e.message : "No se pudo guardar el PIN."));
        } finally {
          if (raw) raw.fill(0);
          pinSheetBusy = false; $("btn-pin-ok").disabled = false;
        }
      });
      $("btn-bio-confirm").addEventListener("click", async () => {
        if (pinSheetBusy || !bioPendiente) return;
        pinSheetBusy = true; $("btn-bio-confirm").disabled = true;
        let raw = null;
        try {
          const meta = readVaultMeta();
          raw = await currentRawDek(meta, pinSheetUseCtx && credCtx ? "" : $("pin-auth").value);
          await enableBio(meta, raw, bioPendiente);
          showToast("Face ID / huella activado.");
          closePinSheet(false);
          renderAll();
        } catch (e) {
          showToast(bioErrMsg(e));
        } finally {
          if (raw) raw.fill(0);
          pinSheetBusy = false; $("btn-bio-confirm").disabled = false;
        }
      });
'''
H = rep(H, OLD_OK, NEW_OK, 1)

# ---------------------------------------------------------------- 6 · almacenamiento persistente al crear la cuenta o recuperar
H = rep(H, "          const code = await createVault(p1, { pin });\n", "          const code = await createVault(p1, { pin });\n          pedirPersistencia();\n", 1)
H = rep(H, "await recoverWithCodeAndResetPass($(\"rec-code-input\").value, $(\"rec-new-pass\").value, { pin });\n",
           "await recoverWithCodeAndResetPass($(\"rec-code-input\").value, $(\"rec-new-pass\").value, { pin });\n          pedirPersistencia();\n", 1)

# ---------------------------------------------------------------- 7 · «bóveda» en nombres de pruebas
H = rep(H, '"25. Bóveda AES-GCM:', '"25. Cuenta AES-GCM:', 1)
H = rep(H, '"63. Alertas con la unión de datos bóveda + borrador', '"63. Alertas con la unión de datos de la cuenta + borrador', 1)
H = rep(H, "una bóveda anterior a v1.6", "una cuenta anterior a v1.6", 1)

# ---------------------------------------------------------------- 8 · pruebas (siguen siendo 93)
H = rep(H, '          let tmpId = "";\n', '          let tmpId = "", k0 = "";\n', 1)
H = rep(H, '            tmpId = vaultId;\n            return await fn(code);', '            tmpId = vaultId; k0 = (readUnlockToken(UNLOCK_PIN_KEY) || {}).keyId || "";\n            return await fn(code);', 1)
H = rep(H, '            if (tmpId) { try { await idbDel(tmpId); } catch (_) {} }\n',
           '            const kAct = (readUnlockToken(UNLOCK_PIN_KEY) || {}).keyId;\n            for (const id of [tmpId, k0, kAct]) { if (id) { try { await idbDel(id); } catch (_) {} } }\n', 1)
# 88: hoja con PIN activo pide el PIN actual; dos intentos simultáneos
H = rep(H, '          lockVault("t88");\n', '''          openPinSheet("pin"); const pideAuth = !$("pin-auth-wrap").classList.contains("hidden"); closePinSheet(false);
          openPinSheet("bio"); const bioReusa = $("pin-auth-wrap").classList.contains("hidden"); closePinSheet(false);
          lockVault("t88");
''', 1)
H = rep(H, '''          const f2 = tokPin().fallos, cerrado = vaultDek === null;
          await unlockWithPin("482913");
          return activo && malo && f1 === 1 && fmt && f2 === 1 && cerrado && vaultDek !== null && tokPin().fallos === 0;''',
'''          const f2 = tokPin().fallos, cerrado = vaultDek === null;
          const par = await Promise.allSettled([unlockWithPin("111111"), unlockWithPin("222222")]);
          const codes = par.map((r) => (r.status === "rejected" ? r.reason.code : "ok")).sort().join();
          const paralelo = codes === "incorrecto,ocupado" && tokPin().fallos === f2 + 1 && !pinVerificando;
          await unlockWithPin("482913");
          return activo && pideAuth && bioReusa && malo && f1 === 1 && fmt && f2 === 1 && cerrado && paralelo && vaultDek !== null && tokPin().fallos === 0;''', 1)
# 90: sin PRF al crear -> pendiente y get() solo con el segundo toque
H = rep(H, '''          const raw = await currentRawDek(meta, "");
          await enableBio(meta, raw); raw.fill(0);''', '''          let gets = 0; const g0 = bioProvider.get; bioProvider.get = async (o) => { gets++; return g0(o); };
          const raw = await currentRawDek(meta, "");
          const r1 = await enableBio(meta, raw);
          const sinGet = !!(r1 && r1.pendiente) && gets === 0 && !readUnlockToken(UNLOCK_BIO_KEY);
          await enableBio(meta, raw, r1.pendiente); raw.fill(0);''', 1)
H = rep(H, "const cred = bioTokenValido(tok, meta.vaultId) &&", "const cred = sinGet && gets === 1 && bioTokenValido(tok, meta.vaultId) &&", 1)
# 91: lockVault cierra la hoja del PIN; el código no deja credencial en RAM
H = rep(H, '          lockVault("t91");\n', '''          openPinSheet("pin"); $("pin-new").value = "123456";
          lockVault("t91");
          const hojaCerrada = !$("modal-pin").classList.contains("open") && $("pin-new").value === "" && credCtx === null;
''', 1)
H = rep(H, '''          await unlockVault(code, true);
          return ign && bioIgn && vaultDek !== null;''', '''          await unlockVault(code, true);
          return ign && bioIgn && hojaCerrada && vaultDek !== null && credCtx === null;''', 1)
# 93: recuperar con código tampoco guarda credencial
H = rep(H, 'const abre = vaultDek !== null && !readVaultMeta().wrapPass;', 'const abre = vaultDek !== null && !readVaultMeta().wrapPass && credCtx === null;', 1)

save(base + r"\index.html", H)
print("ok fix1")
