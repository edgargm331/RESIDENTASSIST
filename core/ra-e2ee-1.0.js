/* Resident Assist - nucleo compartido RAE2EE 1.0.0 (Hito 2.1: DEK/KEK + recuperacion 24 caracteres + sobres E2EE)
   Sintaxis ES5 estricta (var/function, sin flechas/let/const/class/template strings/async/await).
   Cero red, cero URLs externas, cero dialogos nativos, cero localStorage/DOM al cargar. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var ITER = 600000;
  var MIN_ITER = 100000;
  var REC_ALPHA = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";

  function getCrypto() {
    var c = root && root.crypto;
    if (!c && typeof crypto !== "undefined") c = crypto;
    if (!c || !c.subtle || typeof c.getRandomValues !== "function") {
      throw new Error("WebCrypto no disponible.");
    }
    return c;
  }

  function getEncoder() {
    if (typeof TextEncoder !== "undefined") return new TextEncoder();
    if (root && root.TextEncoder) return new root.TextEncoder();
    throw new Error("TextEncoder no disponible.");
  }

  function getDecoder() {
    if (typeof TextDecoder !== "undefined") return new TextDecoder();
    if (root && root.TextDecoder) return new root.TextDecoder();
    throw new Error("TextDecoder no disponible.");
  }

  function utf8(str) {
    return getEncoder().encode(String(str == null ? "" : str));
  }

  function unutf8(bytes) {
    return getDecoder().decode(bytes);
  }

  function b64(bytes) {
    var u = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
    var out = [];
    var i;
    for (i = 0; i < u.length; i += 0x8000) {
      out.push(String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)));
    }
    return btoa(out.join(""));
  }

  function unb64(str) {
    var bin = atob(String(str || ""));
    var out = new Uint8Array(bin.length);
    var i;
    for (i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  function hex(bytes) {
    var u = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
    var out = "";
    var i;
    for (i = 0; i < u.length; i++) {
      var h = u[i].toString(16);
      out += (h.length < 2 ? "0" + h : h);
    }
    return out;
  }

  function sha256Hex(strOrBytes) {
    var c = getCrypto();
    var buf = typeof strOrBytes === "string" ? utf8(strOrBytes) : strOrBytes;
    return c.subtle.digest("SHA-256", buf).then(function (ab) {
      return hex(new Uint8Array(ab));
    });
  }

  function randomId(len) {
    var c = getCrypto();
    var n = len || 16;
    var b = c.getRandomValues(new Uint8Array(n));
    var out = "";
    var i;
    for (i = 0; i < n; i++) out += REC_ALPHA.charAt(b[i] & 31);
    return out;
  }

  function formatRecoveryCode(raw) {
    var clean = String(raw || "").replace(/[^A-Za-z0-9]/g, "").toUpperCase();
    return clean.replace(/(.{4})(?=.)/g, "$1-");
  }

  function normalizeRecoveryCode(input) {
    return String(input || "").replace(/[^A-Za-z0-9]/g, "").toUpperCase();
  }

  function generateRecoveryCode() {
    var raw = randomId(24);
    return { raw: raw, formatted: formatRecoveryCode(raw) };
  }

  function zeroBytes(arr) {
    try {
      if (arr && typeof arr.fill === "function") arr.fill(0);
    } catch (_) {}
  }

  function validateIter(iter) {
    var n = Number(iter);
    if (!isFinite(n) || Math.floor(n) !== n || n < MIN_ITER) {
      throw new Error("Iteraciones PBKDF2 insuficientes (minimo " + MIN_ITER + ").");
    }
    return n;
  }

  function deriveKek(secret, saltBytes, iter) {
    var c = getCrypto();
    var it = validateIter(iter);
    return c.subtle.importKey("raw", utf8(secret), "PBKDF2", false, ["deriveKey"]).then(function (base) {
      return c.subtle.deriveKey(
        { name: "PBKDF2", salt: saltBytes, iterations: it, hash: "SHA-256" },
        base,
        { name: "AES-GCM", length: 256 },
        false,
        ["encrypt", "decrypt"]
      );
    });
  }

  function wrapAad(vaultId, section) {
    return utf8("ra-e2ee:" + vaultId + ":" + section);
  }

  function wrapRawDek(rawDek, kek, vaultId, section, saltBytes, ivBytes) {
    var c = getCrypto();
    return c.subtle.encrypt(
      { name: "AES-GCM", iv: ivBytes, additionalData: wrapAad(vaultId, section) },
      kek,
      rawDek
    ).then(function (ct) {
      return { salt: b64(saltBytes), iv: b64(ivBytes), ct: b64(new Uint8Array(ct)) };
    });
  }

  function wrapWithSecret(rawDek, secret, vaultId, iter, section) {
    var c = getCrypto();
    var salt = c.getRandomValues(new Uint8Array(16));
    var iv = c.getRandomValues(new Uint8Array(12));
    return deriveKek(secret, salt, iter).then(function (kek) {
      return wrapRawDek(rawDek, kek, vaultId, section, salt, iv);
    });
  }

  function unwrapWithSecret(wrapped, secret, vaultId, iter, section) {
    if (!wrapped || !wrapped.salt || !wrapped.iv || !wrapped.ct) {
      return Promise.reject(new Error("Envoltorio criptografico incompleto."));
    }
    var c = getCrypto();
    return deriveKek(secret, unb64(wrapped.salt), iter).then(function (kek) {
      return c.subtle.decrypt(
        { name: "AES-GCM", iv: unb64(wrapped.iv), additionalData: wrapAad(vaultId, section) },
        kek,
        unb64(wrapped.ct)
      );
    }).then(function (buf) {
      return new Uint8Array(buf);
    });
  }

  function importNonExtractableDek(rawBytes, vaultId) {
    var c = getCrypto();
    return c.subtle.importKey(
      "raw",
      rawBytes,
      { name: "AES-GCM", length: 256 },
      false,
      ["encrypt", "decrypt"]
    ).then(function (cryptoKey) {
      return { vaultId: vaultId, key: cryptoKey };
    });
  }

  function unwrapAndImport(wrapped, secret, vaultId, iter, section) {
    var rawRef = null;
    return unwrapWithSecret(wrapped, secret, vaultId, iter, section).then(function (rawDek) {
      rawRef = rawDek;
      return importNonExtractableDek(rawDek, vaultId);
    }).then(function (dekHandle) {
      zeroBytes(rawRef);
      return dekHandle;
    }, function (err) {
      zeroBytes(rawRef);
      throw err;
    });
  }

  function createKeyBundle(passphrase, opts) {
    opts = opts || {};
    var pass = String(passphrase == null ? "" : passphrase);
    if (pass.length < 8) {
      return Promise.reject(new Error("La frase maestra debe tener al menos 8 caracteres."));
    }
    var c = getCrypto();
    var iter = opts.iter ? validateIter(opts.iter) : ITER;
    var vaultId = opts.vaultId ? String(opts.vaultId) : "v_" + randomId(12);
    var rawDek = c.getRandomValues(new Uint8Array(32));
    var rec = generateRecoveryCode();
    var wPass = null;
    var wRec = null;

    return wrapWithSecret(rawDek, pass, vaultId, iter, "wrap-pass").then(function (wp) {
      wPass = wp;
      return wrapWithSecret(rawDek, rec.raw, vaultId, iter, "wrap-rec");
    }).then(function (wr) {
      wRec = wr;
      return importNonExtractableDek(rawDek, vaultId);
    }).then(function (dekHandle) {
      zeroBytes(rawDek);
      return {
        bundle: {
          v: 1,
          vaultId: vaultId,
          keyVersion: 1,
          iter: iter,
          wrapPass: wPass,
          wrapRec: wRec,
          wrapPrf: null
        },
        recoveryCode: rec.formatted,
        recoveryRaw: rec.raw,
        dek: dekHandle
      };
    }, function (err) {
      zeroBytes(rawDek);
      throw err;
    });
  }

  function unlockWithPassphrase(bundle, passphrase) {
    if (!bundle || bundle.v !== 1 || !bundle.vaultId || !bundle.wrapPass) {
      return Promise.reject(new Error("Bundle de boveda invalido."));
    }
    return unwrapAndImport(bundle.wrapPass, String(passphrase || ""), bundle.vaultId, bundle.iter, "wrap-pass");
  }

  function unlockWithRecoveryCode(bundle, recoveryCode) {
    if (!bundle || bundle.v !== 1 || !bundle.vaultId || !bundle.wrapRec) {
      return Promise.reject(new Error("Bundle de boveda invalido."));
    }
    var code = normalizeRecoveryCode(recoveryCode);
    if (code.length !== 24) {
      return Promise.reject(new Error("El codigo de recuperacion debe tener 24 caracteres."));
    }
    return unwrapAndImport(bundle.wrapRec, code, bundle.vaultId, bundle.iter, "wrap-rec");
  }

  function prfSecretB64(prfBytes) {
    var u = prfBytes instanceof Uint8Array ? prfBytes : new Uint8Array(prfBytes);
    if (u.length < 16) throw new Error("Salida PRF insuficiente.");
    return b64(u);
  }

  function unwrapRawByKind(bundle, kind, secret) {
    if (!bundle || bundle.v !== 1 || !bundle.vaultId) {
      return Promise.reject(new Error("Bundle invalido."));
    }
    if (kind === "pass") {
      return unwrapWithSecret(bundle.wrapPass, String(secret || ""), bundle.vaultId, bundle.iter, "wrap-pass");
    }
    if (kind === "rec") {
      var code = normalizeRecoveryCode(secret);
      if (code.length !== 24) return Promise.reject(new Error("Codigo de recuperacion invalido."));
      return unwrapWithSecret(bundle.wrapRec, code, bundle.vaultId, bundle.iter, "wrap-rec");
    }
    if (kind === "prf") {
      return unwrapWithSecret(bundle.wrapPrf, prfSecretB64(secret), bundle.vaultId, MIN_ITER, "wrap-prf");
    }
    return Promise.reject(new Error("Tipo de credencial no valido."));
  }

  function rotatePassphrase(bundle, kind, secret, newPassphrase, opts) {
    opts = opts || {};
    var nextPass = String(newPassphrase == null ? "" : newPassphrase);
    if (nextPass.length < 8) {
      return Promise.reject(new Error("La nueva frase maestra debe tener al menos 8 caracteres."));
    }
    var iter = opts.iter ? validateIter(opts.iter) : validateIter(bundle.iter || ITER);
    var rawRef = null;
    var nextWrapPass = null;
    return unwrapRawByKind(bundle, kind, secret).then(function (rawDek) {
      rawRef = rawDek;
      return wrapWithSecret(rawDek, nextPass, bundle.vaultId, iter, "wrap-pass");
    }).then(function (wp) {
      nextWrapPass = wp;
      return importNonExtractableDek(rawRef, bundle.vaultId);
    }).then(function (dekHandle) {
      zeroBytes(rawRef);
      return {
        bundle: {
          v: 1,
          vaultId: bundle.vaultId,
          keyVersion: (Number(bundle.keyVersion) || 1) + 1,
          iter: iter,
          wrapPass: nextWrapPass,
          wrapRec: bundle.wrapRec,
          wrapPrf: bundle.wrapPrf || null
        },
        dek: dekHandle
      };
    }, function (err) {
      zeroBytes(rawRef);
      throw err;
    });
  }

  function wrapWithPrf(bundle, kind, secret, prfBytes) {
    var rawRef = null;
    return unwrapRawByKind(bundle, kind, secret).then(function (rawDek) {
      rawRef = rawDek;
      return wrapWithSecret(rawDek, prfSecretB64(prfBytes), bundle.vaultId, MIN_ITER, "wrap-prf");
    }).then(function (wPrf) {
      zeroBytes(rawRef);
      return {
        v: 1,
        vaultId: bundle.vaultId,
        keyVersion: Number(bundle.keyVersion) || 1,
        iter: bundle.iter,
        wrapPass: bundle.wrapPass,
        wrapRec: bundle.wrapRec,
        wrapPrf: wPrf
      };
    }, function (err) {
      zeroBytes(rawRef);
      throw err;
    });
  }

  function unlockWithPrf(bundle, prfBytes) {
    if (!bundle || !bundle.wrapPrf) return Promise.reject(new Error("Passkey PRF no configurada en este bundle."));
    var sec;
    try { sec = prfSecretB64(prfBytes); } catch (e) { return Promise.reject(e); }
    return unwrapAndImport(bundle.wrapPrf, sec, bundle.vaultId, MIN_ITER, "wrap-prf");
  }

  function buildRecordAad(vaultId, collection, id, rev) {
    return "ra-e2ee:" + String(vaultId || "") + ":" + String(collection || "") + ":" + String(id || "") + ":v" + String(Number(rev) || 0);
  }

  function sealRecord(dekHandle, meta, payload, opts) {
    opts = opts || {};
    if (!dekHandle || !dekHandle.key || !dekHandle.vaultId) {
      return Promise.reject(new Error("DEK no desbloqueada."));
    }
    if (!meta || !meta.collection || !meta.id || !meta.rev) {
      return Promise.reject(new Error("Metadatos de registro incompletos."));
    }
    var c = getCrypto();
    var rev = Number(meta.rev);
    var updatedAtMs = Number(meta.updatedAtMs) || Date.now();
    var deletedAtMs = meta.deletedAtMs == null ? null : Number(meta.deletedAtMs);
    var deviceId = String(meta.deviceId || "web");
    var aadStr = buildRecordAad(dekHandle.vaultId, meta.collection, meta.id, rev);
    var iv = opts.iv || c.getRandomValues(new Uint8Array(12));
    var inner = JSON.stringify({
      payload: payload === undefined ? null : payload,
      meta: { updatedAtMs: updatedAtMs, deletedAtMs: deletedAtMs }
    });
    var ctB64 = "";

    return c.subtle.encrypt(
      { name: "AES-GCM", iv: iv, additionalData: utf8(aadStr) },
      dekHandle.key,
      utf8(inner)
    ).then(function (ctBuf) {
      ctB64 = b64(new Uint8Array(ctBuf));
      return sha256Hex(ctB64);
    }).then(function (hashCt) {
      return {
        v: 1,
        id: String(meta.id),
        collection: String(meta.collection),
        rev: rev,
        updatedAtMs: updatedAtMs,
        deletedAtMs: deletedAtMs,
        deviceId: deviceId,
        vaultId: dekHandle.vaultId,
        aad: aadStr,
        iv: b64(iv),
        ct: ctB64,
        hashCt: hashCt
      };
    });
  }

  function openRecord(dekHandle, envelope) {
    if (!dekHandle || !dekHandle.key || !dekHandle.vaultId) {
      return Promise.reject(new Error("DEK no desbloqueada."));
    }
    if (!envelope || envelope.v !== 1 || envelope.vaultId !== dekHandle.vaultId) {
      return Promise.reject(new Error("El sobre pertenece a otra boveda o es invalido."));
    }
    var expectedAad = buildRecordAad(dekHandle.vaultId, envelope.collection, envelope.id, envelope.rev);
    if (envelope.aad !== expectedAad) {
      return Promise.reject(new Error("AAD alterado o inconsistente con metadatos."));
    }
    var c = getCrypto();
    return c.subtle.decrypt(
      { name: "AES-GCM", iv: unb64(envelope.iv), additionalData: utf8(expectedAad) },
      dekHandle.key,
      unb64(envelope.ct)
    ).then(function (ptBuf) {
      var decoded = JSON.parse(unutf8(new Uint8Array(ptBuf)));
      return {
        id: envelope.id,
        collection: envelope.collection,
        rev: envelope.rev,
        updatedAtMs: envelope.updatedAtMs,
        deletedAtMs: envelope.deletedAtMs || null,
        deviceId: envelope.deviceId,
        payload: decoded ? decoded.payload : null
      };
    });
  }

  /* Politica estricta: tokens, apikeys, cache de audio y claves internas cloud nunca salen en sync/respaldo */
  function isForbiddenSyncKey(key) {
    var k = String(key || "");
    var low = k.toLowerCase();
    if (k.indexOf("ra_v1_") !== 0 && k.indexOf("tyo_") !== 0 && k.indexOf("anest_") !== 0) return true;
    if (low.indexOf("token") !== -1 || low.indexOf("apikey") !== -1) return true;
    if (low.indexOf("scribe_audio") !== -1) return true;
    if (low.indexOf("ra_v1_cloud_") === 0 || low.indexOf("ra_v1_metrics_") === 0) return true;
    if (low.indexOf("ra_v1_sync_") === 0 || low.indexOf("_unlock_") !== -1) return true;
    return false;
  }

  function filterSyncableStorage(storageOrPairs) {
    var out = {};
    var i, k, v;
    if (!storageOrPairs) return out;
    if (typeof storageOrPairs.getItem === "function" && typeof storageOrPairs.key === "function") {
      for (i = 0; i < storageOrPairs.length; i++) {
        k = storageOrPairs.key(i);
        if (k && !isForbiddenSyncKey(k)) {
          v = storageOrPairs.getItem(k);
          if (typeof v === "string") out[k] = v;
        }
      }
      return out;
    }
    if (Array.isArray(storageOrPairs)) {
      for (i = 0; i < storageOrPairs.length; i++) {
        k = storageOrPairs[i][0];
        v = storageOrPairs[i][1];
        if (k && !isForbiddenSyncKey(k) && typeof v === "string") out[k] = v;
      }
      return out;
    }
    for (k in storageOrPairs) {
      if (Object.prototype.hasOwnProperty.call(storageOrPairs, k)) {
        v = storageOrPairs[k];
        if (!isForbiddenSyncKey(k) && typeof v === "string") out[k] = v;
      }
    }
    return out;
  }

  function cloneJson(v) {
    return JSON.parse(JSON.stringify(v));
  }

  function mergeStorageEntries(winEntries, loseEntries, conflictList, loseTs) {
    var merged = cloneJson(winEntries);
    var diffs = {};
    var k;
    for (k in loseEntries) {
      if (!Object.prototype.hasOwnProperty.call(loseEntries, k)) continue;
      if (!Object.prototype.hasOwnProperty.call(merged, k)) {
        merged[k] = loseEntries[k];
      } else if (merged[k] !== loseEntries[k]) {
        diffs[k] = loseEntries[k];
      }
    }
    if (Object.keys(diffs).length > 0) {
      conflictList.unshift({ atMs: loseTs, entries: diffs });
    }
    return merged;
  }

  /* Fusion deterministica sin perdida: conserva entradas disjuntas y archiva conflictos hasta 5 versiones */
  function mergeRecord(localRec, remoteRec) {
    if (!localRec) return cloneJson(remoteRec);
    if (!remoteRec) return cloneJson(localRec);
    var lTs = Number(localRec.updatedAtMs) || 0;
    var rTs = Number(remoteRec.updatedAtMs) || 0;
    var lDel = localRec.deletedAtMs ? Number(localRec.deletedAtMs) : 0;
    var rDel = remoteRec.deletedAtMs ? Number(remoteRec.deletedAtMs) : 0;
    var localWins = lTs >= rTs;
    var win = cloneJson(localWins ? localRec : remoteRec);
    var lose = cloneJson(localWins ? remoteRec : localRec);
    var winTs = localWins ? lTs : rTs;
    var loseTs = localWins ? rTs : lTs;

    if ((win.deletedAtMs && !lose.deletedAtMs && winTs >= loseTs) || (lDel && rDel)) {
      win.updatedAtMs = Math.max(lTs, rTs);
      win.deletedAtMs = Math.max(lDel, rDel) || null;
      return win;
    }

    var conflicts = [];
    if (Array.isArray(win._conflicts)) conflicts = conflicts.concat(win._conflicts);
    if (Array.isArray(lose._conflicts)) conflicts = conflicts.concat(lose._conflicts);

    if (win.entries && typeof win.entries === "object" && lose.entries && typeof lose.entries === "object") {
      win.entries = mergeStorageEntries(win.entries, lose.entries, conflicts, loseTs);
    } else if (JSON.stringify(win.data) !== JSON.stringify(lose.data)) {
      if (win.deletedAtMs && !lose.deletedAtMs && loseTs > Number(win.deletedAtMs)) {
        win.deletedAtMs = null;
      }
      conflicts.unshift({ atMs: loseTs, data: lose.data === undefined ? lose : lose.data });
    }

    if (conflicts.length > 0) win._conflicts = conflicts.slice(0, 5);
    win.updatedAtMs = Math.max(lTs, rTs) || Date.now();
    if (lose.deletedAtMs && !win.deletedAtMs && rTs <= lTs) win.deletedAtMs = null;
    return win;
  }

  function selfTest() {
    var checks = [];
    function check(name, cond) {
      checks.push({ name: name, pass: !!cond });
    }
    check("01. version 1.0.0 y constantes", VERSION === "1.0.0" && ITER === 600000 && MIN_ITER === 100000);
    var rec = generateRecoveryCode();
    check("02. codigo de 24 caracteres con guiones", rec.raw.length === 24 && /^[A-Z0-9]{4}(-[A-Z0-9]{4}){5}$/.test(rec.formatted) && normalizeRecoveryCode(rec.formatted) === rec.raw);
    var aad = buildRecordAad("v_123", "fichas", "mg_1", 3);
    check("03. buildRecordAad formato canonico", aad === "ra-e2ee:v_123:fichas:mg_1:v3");
    check("04. isForbiddenSyncKey bloquea tokens, apikeys y scribe_audio", isForbiddenSyncKey("ra_v1_proxy_token") && isForbiddenSyncKey("ra_v1_apikey") && isForbiddenSyncKey("ra_v1_scribe_audio") && !isForbiddenSyncKey("ra_v1_mg_fichas"));
    var fil = filterSyncableStorage({ ra_v1_mg_fichas: "[1]", ra_v1_proxy_token: "sec", ra_v1_cloud_url: "cloud-demo" });
    check("05. filterSyncableStorage excluye secretos", fil.ra_v1_mg_fichas === "[1]" && fil.ra_v1_proxy_token === undefined && fil.ra_v1_cloud_url === undefined);
    var m = mergeRecord(
      { updatedAtMs: 200, entries: { ra_v1_a: "uno", ra_v1_comun: "nuevo" } },
      { updatedAtMs: 100, entries: { ra_v1_b: "dos", ra_v1_comun: "viejo" } }
    );
    check("06. mergeRecord conserva entradas disjuntas y registra conflicto", m.entries.ra_v1_a === "uno" && m.entries.ra_v1_b === "dos" && m.entries.ra_v1_comun === "nuevo" && Array.isArray(m._conflicts) && m._conflicts.length === 1);
    return checks;
  }

  function selfTestAsync() {
    var checks = [];
    var created = null;
    var env = null;
    return createKeyBundle("FrasePruebaSegura2026!", { iter: MIN_ITER }).then(function (res) {
      created = res;
      checks.push({ name: "A1. createKeyBundle con wrapPass y wrapRec", pass: !!(res.bundle && res.bundle.wrapPass && res.bundle.wrapRec && res.dek && res.dek.key) });
      return sealRecord(created.dek, { collection: "expediente_receta", id: "px_1", rev: 1, deviceId: "d1", updatedAtMs: 1000 }, { ok: true, nombre: "Prueba" });
    }).then(function (e) {
      env = e;
      return openRecord(created.dek, env);
    }).then(function (opened) {
      checks.push({ name: "A2. sealRecord/openRecord descifra con DEK", pass: !!(opened && opened.payload && opened.payload.nombre === "Prueba") });
      return unlockWithRecoveryCode(created.bundle, created.recoveryCode);
    }).then(function (recDek) {
      return openRecord(recDek, env);
    }).then(function (openedRec) {
      checks.push({ name: "A3. recuperacion de 24 caracteres abre los sobres previos", pass: !!(openedRec && openedRec.payload && openedRec.payload.ok === true) });
      return rotatePassphrase(created.bundle, "pass", "FrasePruebaSegura2026!", "NuevaFraseSegura99!", { iter: MIN_ITER });
    }).then(function (rot) {
      return openRecord(rot.dek, env).then(function (openedRot) {
        checks.push({ name: "A4. rotatePassphrase mantiene DEK sin recifrar registros", pass: !!(rot.bundle.keyVersion === 2 && openedRot.payload.nombre === "Prueba") });
        var tampered = JSON.parse(JSON.stringify(env));
        tampered.rev = 99;
        return openRecord(rot.dek, tampered).then(function () {
          checks.push({ name: "A5. fallo cerrado ante manipulacion de metadatos/AAD", pass: false });
          return checks;
        }, function () {
          checks.push({ name: "A5. fallo cerrado ante manipulacion de metadatos/AAD", pass: true });
          return checks;
        });
      });
    });
  }

  var api = {
    version: VERSION,
    ITER: ITER,
    MIN_ITER: MIN_ITER,
    generateRecoveryCode: generateRecoveryCode,
    formatRecoveryCode: formatRecoveryCode,
    normalizeRecoveryCode: normalizeRecoveryCode,
    zeroBytes: zeroBytes,
    createKeyBundle: createKeyBundle,
    unlockWithPassphrase: unlockWithPassphrase,
    unlockWithRecoveryCode: unlockWithRecoveryCode,
    rotatePassphrase: rotatePassphrase,
    wrapWithPrf: wrapWithPrf,
    unlockWithPrf: unlockWithPrf,
    buildRecordAad: buildRecordAad,
    sealRecord: sealRecord,
    openRecord: openRecord,
    isForbiddenSyncKey: isForbiddenSyncKey,
    filterSyncableStorage: filterSyncableStorage,
    mergeRecord: mergeRecord,
    selfTest: selfTest,
    selfTestAsync: selfTestAsync
  };

  if (root) root.RAE2EE = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
