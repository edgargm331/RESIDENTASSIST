/* Resident Assist - nucleo compartido RAVaultIDB 1.0.0
   Boveda local cifrada granular en IndexedDB (AES-GCM 256 + AAD) y soporte WebAuthn PRF (HKDF-SHA256).
   Sintaxis ES5 estricta (var/function, sin flechas/let/const/class/template strings/async/await).
   Cero red, cero URLs externas, cero dialogos nativos, cero escrituras en almacenamiento al cargar. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var DB_NAME = "ra_v1_vault_idb";
  var DB_VERSION = 1;
  var STORE_META = "meta";
  var STORE_RECORDS = "records";
  var HKDF_INFO = "ra-vault-idb-prf-kek-v1";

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

  function toU8(bytes) {
    if (bytes instanceof Uint8Array) return bytes;
    if (bytes instanceof ArrayBuffer) return new Uint8Array(bytes);
    if (ArrayBuffer.isView && ArrayBuffer.isView(bytes)) {
      return new Uint8Array(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    }
    return new Uint8Array(bytes || []);
  }

  function b64(bytes) {
    var u = toU8(bytes);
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

  function resolveKeyAndVault(dekOrHandle, explicitVaultId) {
    if (!dekOrHandle) throw new Error("Falta llave de boveda DEK.");
    var cryptoKey = dekOrHandle.key ? dekOrHandle.key : dekOrHandle;
    var vaultId = explicitVaultId ? String(explicitVaultId) : (dekOrHandle.vaultId ? String(dekOrHandle.vaultId) : "local");
    return { key: cryptoKey, vaultId: vaultId };
  }

  function buildAad(vaultId, collection, recordId, rev) {
    return "ra-idb-v1:" + String(vaultId || "local") + ":" + String(collection || "") + ":" + String(recordId || "") + ":rev-" + String(Number(rev) || 1);
  }

  function sealRecord(dekOrHandle, meta, payload) {
    var c = getCrypto();
    var m = meta || {};
    var resolved = resolveKeyAndVault(dekOrHandle, m.vaultId);
    var rev = Number(m.rev) || 1;
    var aad = buildAad(resolved.vaultId, m.collection, m.id, rev);
    var iv = c.getRandomValues(new Uint8Array(12));
    var pt = utf8(JSON.stringify(payload === undefined ? null : payload));
    return c.subtle.encrypt(
      { name: "AES-GCM", iv: iv, additionalData: utf8(aad) },
      resolved.key,
      pt
    ).then(function (ctBuf) {
      return {
        pk: String(m.collection || "") + "::" + String(m.id || ""),
        collection: String(m.collection || ""),
        id: String(m.id || ""),
        vaultId: resolved.vaultId,
        rev: rev,
        aad: aad,
        iv: b64(iv),
        ct: b64(new Uint8Array(ctBuf)),
        updatedAtMs: Number(m.updatedAtMs) || Date.now()
      };
    });
  }

  function openRecord(dekOrHandle, rec) {
    if (!rec || !rec.iv || !rec.ct) {
      return Promise.reject(new Error("Registro cifrado incompleto."));
    }
    var c = getCrypto();
    var resolved = resolveKeyAndVault(dekOrHandle, rec.vaultId);
    var expectedAad = buildAad(rec.vaultId || resolved.vaultId, rec.collection, rec.id, rec.rev);
    if (rec.aad && rec.aad !== expectedAad) {
      return Promise.reject(new Error("AAD inconsistente en registro cifrado."));
    }
    return c.subtle.decrypt(
      { name: "AES-GCM", iv: unb64(rec.iv), additionalData: utf8(expectedAad) },
      resolved.key,
      unb64(rec.ct)
    ).then(function (ptBuf) {
      return {
        collection: rec.collection,
        id: rec.id,
        rev: rec.rev,
        updatedAtMs: rec.updatedAtMs,
        payload: JSON.parse(unutf8(new Uint8Array(ptBuf)))
      };
    });
  }

  function importDekKey(rawBytes, vaultId) {
    var c = getCrypto();
    var u = toU8(rawBytes);
    if (u.length !== 32) return Promise.reject(new Error("La DEK debe medir exactamente 32 bytes."));
    return c.subtle.importKey(
      "raw",
      u,
      { name: "AES-GCM", length: 256 },
      false,
      ["encrypt", "decrypt"]
    ).then(function (cryptoKey) {
      return { vaultId: String(vaultId || "local"), key: cryptoKey };
    });
  }

  function isBiometricPrfSupported() {
    var w = root;
    if (!w && typeof window !== "undefined") w = window;
    var nav = w && w.navigator;
    if (!w || !nav || !w.PublicKeyCredential || !nav.credentials || typeof nav.credentials.get !== "function") {
      return false;
    }
    if (w.isSecureContext === false) return false;
    return true;
  }

  function deriveKekFromPrfSecret(prfSecretBytes, saltBytes) {
    var c = getCrypto();
    var sec = toU8(prfSecretBytes);
    var salt = toU8(saltBytes);
    if (sec.length < 16) return Promise.reject(new Error("Secreto PRF demasiado corto."));
    if (salt.length < 16) return Promise.reject(new Error("Salt demasiado corto para HKDF."));
    return c.subtle.importKey("raw", sec, "HKDF", false, ["deriveKey"]).then(function (baseKey) {
      return c.subtle.deriveKey(
        { name: "HKDF", hash: "SHA-256", salt: salt, info: utf8(HKDF_INFO) },
        baseKey,
        { name: "AES-GCM", length: 256 },
        false,
        ["encrypt", "decrypt"]
      );
    });
  }

  function wrapDekWithPrfSecret(dekRawBytes, prfSecretBytes, opts) {
    opts = opts || {};
    var c = getCrypto();
    var dekRaw = toU8(dekRawBytes);
    if (dekRaw.length !== 32) return Promise.reject(new Error("DEK invalida (se requieren 32 bytes)."));
    var salt = c.getRandomValues(new Uint8Array(32));
    var iv = c.getRandomValues(new Uint8Array(12));
    var credId = String(opts.credentialId || "");
    return deriveKekFromPrfSecret(prfSecretBytes, salt).then(function (kek) {
      return c.subtle.encrypt(
        { name: "AES-GCM", iv: iv, additionalData: utf8("ra-prf-wrap:v1:" + credId) },
        kek,
        dekRaw
      );
    }).then(function (ctBuf) {
      return {
        version: 1,
        alg: "HKDF-SHA256+AES-256-GCM",
        credentialId: credId,
        salt: b64(salt),
        iv: b64(iv),
        ct: b64(new Uint8Array(ctBuf))
      };
    });
  }

  function unwrapDekWithPrfSecret(wrapObj, prfSecretBytes) {
    if (!wrapObj || !wrapObj.salt || !wrapObj.iv || !wrapObj.ct) {
      return Promise.reject(new Error("Envoltorio biometrico PRF incompleto."));
    }
    var c = getCrypto();
    var salt = unb64(wrapObj.salt);
    var iv = unb64(wrapObj.iv);
    var ct = unb64(wrapObj.ct);
    var credId = String(wrapObj.credentialId || "");
    return deriveKekFromPrfSecret(prfSecretBytes, salt).then(function (kek) {
      return c.subtle.decrypt(
        { name: "AES-GCM", iv: iv, additionalData: utf8("ra-prf-wrap:v1:" + credId) },
        kek,
        ct
      );
    }).then(function (buf) {
      return new Uint8Array(buf);
    });
  }

  function createMemoryAdapter() {
    var records = {};
    var meta = {};
    return {
      putRecord: function (rec) {
        records[rec.pk] = JSON.parse(JSON.stringify(rec));
        return Promise.resolve();
      },
      getRecord: function (pk) {
        return Promise.resolve(Object.prototype.hasOwnProperty.call(records, pk) ? JSON.parse(JSON.stringify(records[pk])) : null);
      },
      listRecords: function (collection) {
        var out = [];
        var k;
        for (k in records) {
          if (Object.prototype.hasOwnProperty.call(records, k)) {
            if (!collection || records[k].collection === collection) {
              out.push(JSON.parse(JSON.stringify(records[k])));
            }
          }
        }
        return Promise.resolve(out);
      },
      deleteRecord: function (pk) {
        delete records[pk];
        return Promise.resolve();
      },
      putMeta: function (k, v) {
        meta[String(k)] = JSON.parse(JSON.stringify(v));
        return Promise.resolve();
      },
      getMeta: function (k) {
        return Promise.resolve(Object.prototype.hasOwnProperty.call(meta, k) ? JSON.parse(JSON.stringify(meta[k])) : null);
      },
      clearAll: function () {
        records = {};
        meta = {};
        return Promise.resolve();
      }
    };
  }

  function createIndexedDbAdapter(dbName) {
    var targetName = String(dbName || DB_NAME);
    var dbPromise = null;

    function openDb() {
      if (dbPromise) return dbPromise;
      var idb = (root && root.indexedDB) || (typeof indexedDB !== "undefined" ? indexedDB : null);
      if (!idb) return Promise.reject(new Error("IndexedDB no disponible en este navegador."));
      dbPromise = new Promise(function (resolve, reject) {
        var req = idb.open(targetName, DB_VERSION);
        req.onupgradeneeded = function () {
          var db = req.result;
          if (!db.objectStoreNames.contains(STORE_RECORDS)) {
            db.createObjectStore(STORE_RECORDS, { keyPath: "pk" });
          }
          if (!db.objectStoreNames.contains(STORE_META)) {
            db.createObjectStore(STORE_META, { keyPath: "k" });
          }
        };
        req.onsuccess = function () { resolve(req.result); };
        req.onerror = function () { dbPromise = null; reject(req.error || new Error("No se pudo abrir IndexedDB.")); };
      });
      return dbPromise;
    }

    function withStore(storeName, mode, fn) {
      return openDb().then(function (db) {
        return new Promise(function (resolve, reject) {
          var tx = db.transaction(storeName, mode);
          var st = tx.objectStore(storeName);
          var res;
          try {
            res = fn(st);
          } catch (e) {
            reject(e);
            return;
          }
          tx.oncomplete = function () { resolve(res && res.result !== undefined ? res.result : res); };
          tx.onerror = function () { reject(tx.error || new Error("Error en transaccion IndexedDB.")); };
        });
      });
    }

    return {
      putRecord: function (rec) {
        return withStore(STORE_RECORDS, "readwrite", function (st) { return st.put(rec); });
      },
      getRecord: function (pk) {
        return openDb().then(function (db) {
          return new Promise(function (resolve, reject) {
            var tx = db.transaction(STORE_RECORDS, "readonly");
            var req = tx.objectStore(STORE_RECORDS).get(pk);
            req.onsuccess = function () { resolve(req.result || null); };
            req.onerror = function () { reject(req.error || new Error("No se pudo leer registro.")); };
          });
        });
      },
      listRecords: function (collection) {
        return openDb().then(function (db) {
          return new Promise(function (resolve, reject) {
            var tx = db.transaction(STORE_RECORDS, "readonly");
            var req = tx.objectStore(STORE_RECORDS).getAll();
            req.onsuccess = function () {
              var all = req.result || [];
              if (!collection) { resolve(all); return; }
              var filtered = [];
              var i;
              for (i = 0; i < all.length; i++) {
                if (all[i] && all[i].collection === collection) filtered.push(all[i]);
              }
              resolve(filtered);
            };
            req.onerror = function () { reject(req.error || new Error("No se pudo listar registros.")); };
          });
        });
      },
      deleteRecord: function (pk) {
        return withStore(STORE_RECORDS, "readwrite", function (st) { return st.delete(pk); });
      },
      putMeta: function (k, v) {
        return withStore(STORE_META, "readwrite", function (st) { return st.put({ k: String(k), v: v }); });
      },
      getMeta: function (k) {
        return openDb().then(function (db) {
          return new Promise(function (resolve, reject) {
            var tx = db.transaction(STORE_META, "readonly");
            var req = tx.objectStore(STORE_META).get(String(k));
            req.onsuccess = function () { resolve(req.result ? req.result.v : null); };
            req.onerror = function () { reject(req.error || new Error("No se pudo leer metadato.")); };
          });
        });
      },
      clearAll: function () {
        return openDb().then(function (db) {
          return new Promise(function (resolve, reject) {
            var tx = db.transaction([STORE_RECORDS, STORE_META], "readwrite");
            tx.objectStore(STORE_RECORDS).clear();
            tx.objectStore(STORE_META).clear();
            tx.oncomplete = function () { resolve(); };
            tx.onerror = function () { reject(tx.error || new Error("No se pudo limpiar IndexedDB.")); };
          });
        });
      }
    };
  }

  function isForbiddenMigrationKey(key) {
    var low = String(key || "").toLowerCase();
    return /token|apikey|api_key|secret|pass|auth_hint|auth_meta|telemetry/.test(low);
  }

  function classifyMigrationKey(key) {
    var k = String(key || "");
    if (!k || isForbiddenMigrationKey(k)) return null;
    if (k.indexOf("ra_v1_enarm_") === 0 || k.indexOf("ra_v1_study_") === 0 || k.indexOf("ra_v1_usmle_") === 0 || k.indexOf("ra_v1_mir_") === 0) {
      return "study_sm2";
    }
    if (k.indexOf("ra_v1_med_") === 0 || k === "ra_v1_rol" || k.indexOf("ra_v1_ritmo_") === 0) {
      return "perfil_compartido";
    }
    if (k.indexOf("ra_v1_receta_") === 0 || k === "anest_hc" || /_fichas$|_hc$|_history$/.test(k)) {
      if (k.indexOf("ra_v1_") === 0 || k.indexOf("anest_") === 0 || k.indexOf("tyo_") === 0) {
        return "clinico_local";
      }
    }
    return null;
  }

  function createVault(opts) {
    opts = opts || {};
    var dbName = String(opts.dbName || DB_NAME);
    var storage = opts.storage || createIndexedDbAdapter(dbName);

    function putRecord(collection, id, payload, dek, metaOpts) {
      metaOpts = metaOpts || {};
      var m = {
        collection: String(collection || ""),
        id: String(id || ""),
        rev: Number(metaOpts.rev) || 1,
        vaultId: metaOpts.vaultId || (dek && dek.vaultId) || "local",
        updatedAtMs: metaOpts.updatedAtMs || Date.now()
      };
      return sealRecord(dek, m, payload).then(function (sealed) {
        return storage.putRecord(sealed).then(function () { return sealed; });
      });
    }

    function getRecord(collection, id, dek) {
      var pk = String(collection || "") + "::" + String(id || "");
      return storage.getRecord(pk).then(function (rec) {
        if (!rec) return null;
        return openRecord(dek, rec);
      });
    }

    function listRecords(collection, dek) {
      return storage.listRecords(collection || "").then(function (rows) {
        if (!dek) {
          var metaOnly = [];
          var i;
          for (i = 0; i < rows.length; i++) {
            metaOnly.push({
              collection: rows[i].collection,
              id: rows[i].id,
              rev: rows[i].rev,
              updatedAtMs: rows[i].updatedAtMs
            });
          }
          return metaOnly;
        }
        return Promise.all(rows.map(function (r) { return openRecord(dek, r); }));
      });
    }

    function deleteRecord(collection, id) {
      return storage.deleteRecord(String(collection || "") + "::" + String(id || ""));
    }

    function getStats() {
      return Promise.all([storage.listRecords(""), storage.getMeta("biometricWrap")]).then(function (pair) {
        var rows = pair[0] || [];
        var bioWrap = pair[1];
        var cols = {};
        var i;
        for (i = 0; i < rows.length; i++) {
          var c = rows[i].collection || "other";
          cols[c] = (cols[c] || 0) + 1;
        }
        return {
          totalRecords: rows.length,
          collections: cols,
          hasBiometricWrap: !!bioWrap,
          dbName: dbName
        };
      });
    }

    function migrateFromLocalStorage(ls, dek, vaultId) {
      if (!ls || typeof ls.length !== "number" || typeof ls.key !== "function") {
        return Promise.reject(new Error("Almacenamiento localStorage no disponible."));
      }
      var effVaultId = String(vaultId || (dek && dek.vaultId) || "local");
      var keys = [];
      var i;
      for (i = 0; i < ls.length; i++) {
        var k = ls.key(i);
        if (k) keys.push(k);
      }
      var tasks = [];
      var counts = {};
      for (i = 0; i < keys.length; i++) {
        var key = keys[i];
        var col = classifyMigrationKey(key);
        if (!col) continue;
        var rawVal = ls.getItem(key);
        if (typeof rawVal !== "string") continue;
        counts[col] = (counts[col] || 0) + 1;
        tasks.push(putRecord(col, key, { key: key, value: rawVal, migratedAtMs: Date.now() }, dek, { vaultId: effVaultId }));
      }
      return Promise.all(tasks).then(function () {
        return { migrated: tasks.length, collections: counts, vaultId: effVaultId };
      });
    }

    function enrollBiometricUnlock(dekRawBytes, credOpts) {
      credOpts = credOpts || {};
      var credIdB64 = String(credOpts.credentialId || "");
      var nav = (root && root.navigator) || (typeof navigator !== "undefined" ? navigator : null);
      if (!isBiometricPrfSupported() || !nav || !nav.credentials) {
        return Promise.reject(new Error("Este navegador o dispositivo no soporta WebAuthn PRF para desbloqueo biometrico."));
      }
      if (!credIdB64) {
        return Promise.reject(new Error("Registra o selecciona primero una Passkey en Resident ID para asociar PRF."));
      }
      var c = getCrypto();
      var challenge = c.getRandomValues(new Uint8Array(32));
      var prfInput = utf8("ra-vault-idb-prf-seed-v1");
      var credRaw = unb64(credIdB64);
      return nav.credentials.get({
        publicKey: {
          challenge: challenge,
          allowCredentials: [{ id: credRaw, type: "public-key" }],
          userVerification: "required",
          extensions: { prf: { eval: { first: prfInput } } }
        }
      }).then(function (assertion) {
        var ext = assertion && typeof assertion.getClientExtensionResults === "function" ? assertion.getClientExtensionResults() : {};
        var first = ext && ext.prf && ext.prf.results && ext.prf.results.first;
        if (!first) {
          throw new Error("El autenticador no devolvio salida WebAuthn PRF compatible.");
        }
        return wrapDekWithPrfSecret(dekRawBytes, new Uint8Array(first), { credentialId: credIdB64 });
      }).then(function (wrapObj) {
        return storage.putMeta("biometricWrap", wrapObj).then(function () { return wrapObj; });
      });
    }

    function unlockWithBiometric(credOpts) {
      credOpts = credOpts || {};
      var nav = (root && root.navigator) || (typeof navigator !== "undefined" ? navigator : null);
      if (!isBiometricPrfSupported() || !nav || !nav.credentials) {
        return Promise.reject(new Error("Este navegador o dispositivo no soporta WebAuthn PRF."));
      }
      return storage.getMeta("biometricWrap").then(function (wrapObj) {
        if (!wrapObj || !wrapObj.credentialId) {
          throw new Error("No hay envoltura biometrica PRF guardada en este dispositivo.");
        }
        var c = getCrypto();
        var challenge = c.getRandomValues(new Uint8Array(32));
        var prfInput = utf8("ra-vault-idb-prf-seed-v1");
        return nav.credentials.get({
          publicKey: {
            challenge: challenge,
            allowCredentials: [{ id: unb64(wrapObj.credentialId), type: "public-key" }],
            userVerification: "required",
            extensions: { prf: { eval: { first: prfInput } } }
          }
        }).then(function (assertion) {
          var ext = assertion && typeof assertion.getClientExtensionResults === "function" ? assertion.getClientExtensionResults() : {};
          var first = ext && ext.prf && ext.prf.results && ext.prf.results.first;
          if (!first) throw new Error("El autenticador no devolvio secreto PRF.");
          return unwrapDekWithPrfSecret(wrapObj, new Uint8Array(first));
        });
      });
    }

    function clearVault() {
      return storage.clearAll();
    }

    return {
      putRecord: putRecord,
      getRecord: getRecord,
      listRecords: listRecords,
      deleteRecord: deleteRecord,
      getStats: getStats,
      migrateFromLocalStorage: migrateFromLocalStorage,
      enrollBiometricUnlock: enrollBiometricUnlock,
      unlockWithBiometric: unlockWithBiometric,
      clearVault: clearVault
    };
  }

  function selfTestAsync() {
    var c = getCrypto();
    var rawDek = c.getRandomValues(new Uint8Array(32));
    var prfSec = c.getRandomValues(new Uint8Array(32));
    var vault = createVault({ storage: createMemoryAdapter() });
    return importDekKey(rawDek, "v_selftest").then(function (dekHandle) {
      return vault.putRecord("study_sm2", "item_1", { dx: "privado", ok: 5 }, dekHandle).then(function (sealed) {
        var tamper = JSON.parse(JSON.stringify(sealed));
        tamper.id = "otro_id";
        return Promise.all([
          vault.getRecord("study_sm2", "item_1", dekHandle),
          vault.getRecord("study_sm2", "item_1", dekHandle).then(function () {
            return openRecord(dekHandle, tamper).then(function () { return false; }, function () { return true; });
          }),
          wrapDekWithPrfSecret(rawDek, prfSec, { credentialId: "cred_1" }).then(function (w) {
            return unwrapDekWithPrfSecret(w, prfSec);
          })
        ]).then(function (res) {
          var opened = res[0];
          var aadBlocked = res[1];
          var unwrapped = res[2];
          var ok = !!(opened && opened.payload && opened.payload.ok === 5 && aadBlocked && unwrapped && unwrapped.length === 32 && unwrapped[0] === rawDek[0]);
          return { ok: ok, version: VERSION };
        });
      });
    });
  }

  var api = {
    version: VERSION,
    DB_NAME: DB_NAME,
    createMemoryAdapter: createMemoryAdapter,
    createVault: createVault,
    importDekKey: importDekKey,
    sealRecord: sealRecord,
    openRecord: openRecord,
    classifyMigrationKey: classifyMigrationKey,
    isBiometricPrfSupported: isBiometricPrfSupported,
    deriveKekFromPrfSecret: deriveKekFromPrfSecret,
    wrapDekWithPrfSecret: wrapDekWithPrfSecret,
    unwrapDekWithPrfSecret: unwrapDekWithPrfSecret,
    selfTestAsync: selfTestAsync
  };

  if (root) root.RAVaultIDB = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
