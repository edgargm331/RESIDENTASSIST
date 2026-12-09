/* Resident Assist - nucleo compartido RAClinic 1.0.0 (Fase 3: llaves compartidas E2EE ECDH P-256 por clinica)
   Sintaxis ES5 estricta (var/function). Recepcion NUNCA recibe ni envuelve llaves clinicas E2EE.
   Cero red, cero URLs fijas, cero dialogos nativos, cero localStorage al cargar. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var ALLOWED_KEY_ROLES = ["titular", "asociado"];

  function getCrypto() {
    var c = root && root.crypto;
    if (!c && typeof crypto !== "undefined") c = crypto;
    if (!c || !c.subtle || typeof c.getRandomValues !== "function") {
      throw new Error("WebCrypto no disponible.");
    }
    return c;
  }

  function getE2EE() {
    var e = root && root.RAE2EE;
    if (!e) throw new Error("Se requiere RAE2EE 1.0.");
    return e;
  }

  function utf8(str) {
    if (typeof TextEncoder !== "undefined") return new TextEncoder().encode(String(str == null ? "" : str));
    if (root && root.TextEncoder) return new root.TextEncoder().encode(String(str == null ? "" : str));
    throw new Error("TextEncoder no disponible.");
  }

  function unutf8(bytes) {
    if (typeof TextDecoder !== "undefined") return new TextDecoder().decode(bytes);
    if (root && root.TextDecoder) return new root.TextDecoder().decode(bytes);
    throw new Error("TextDecoder no disponible.");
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

  function stripJwkPublic(jwk) {
    return {
      kty: jwk.kty,
      crv: jwk.crv,
      x: jwk.x,
      y: jwk.y,
      ext: true
    };
  }

  function assertCanReceiveClinicKey(role) {
    var r = String(role || "").trim().toLowerCase();
    if (r === "recepcion") {
      throw new Error("Por politica E2EE, el rol de recepcion nunca recibe llaves clinicas.");
    }
    if (ALLOWED_KEY_ROLES.indexOf(r) === -1) {
      throw new Error("Rol invalido para llave clinica: " + r);
    }
    return r;
  }

  function generateIdentityKeyPair() {
    var c = getCrypto();
    var pairRef = null;
    var pubJwk = null;
    return c.subtle.generateKey(
      { name: "ECDH", namedCurve: "P-256" },
      true,
      ["deriveBits"]
    ).then(function (kp) {
      pairRef = kp;
      return c.subtle.exportKey("jwk", pairRef.publicKey);
    }).then(function (pub) {
      pubJwk = stripJwkPublic(pub);
      return c.subtle.exportKey("jwk", pairRef.privateKey);
    }).then(function (priv) {
      return { pubJwk: pubJwk, privJwk: priv };
    });
  }

  function wrapPrivateKeyWithDek(dekHandle, privJwk) {
    if (!dekHandle || !dekHandle.key || !dekHandle.vaultId) {
      return Promise.reject(new Error("DEK personal no desbloqueada."));
    }
    if (!privJwk || !privJwk.d) {
      return Promise.reject(new Error("Llave privada ECDH incompleta."));
    }
    var c = getCrypto();
    var iv = c.getRandomValues(new Uint8Array(12));
    var aad = utf8("ra-clinic:priv:" + dekHandle.vaultId);
    return c.subtle.encrypt(
      { name: "AES-GCM", iv: iv, additionalData: aad },
      dekHandle.key,
      utf8(JSON.stringify(privJwk))
    ).then(function (ctBuf) {
      return { iv: b64(iv), ct: b64(new Uint8Array(ctBuf)) };
    });
  }

  function unwrapPrivateKeyWithDek(dekHandle, wrappedPriv) {
    if (!dekHandle || !dekHandle.key || !dekHandle.vaultId) {
      return Promise.reject(new Error("DEK personal no desbloqueada."));
    }
    if (!wrappedPriv || !wrappedPriv.iv || !wrappedPriv.ct) {
      return Promise.reject(new Error("Envoltorio de llave privada incompleto."));
    }
    var c = getCrypto();
    var aad = utf8("ra-clinic:priv:" + dekHandle.vaultId);
    return c.subtle.decrypt(
      { name: "AES-GCM", iv: unb64(wrappedPriv.iv), additionalData: aad },
      dekHandle.key,
      unb64(wrappedPriv.ct)
    ).then(function (ptBuf) {
      return JSON.parse(unutf8(new Uint8Array(ptBuf)));
    });
  }

  function importClinicAesKey(rawBytes, clinicId, keyVersion) {
    var c = getCrypto();
    var kv = Number(keyVersion) || 1;
    return c.subtle.importKey(
      "raw",
      rawBytes,
      { name: "AES-GCM", length: 256 },
      false,
      ["encrypt", "decrypt"]
    ).then(function (cryptoKey) {
      return {
        clinicId: String(clinicId),
        keyVersion: kv,
        vaultId: "clinic_" + String(clinicId) + "_v" + String(kv),
        key: cryptoKey
      };
    });
  }

  function derivePairWrapKey(privJwk, peerPubJwk, saltBytes, clinicId, keyVersion) {
    var c = getCrypto();
    var privKeyRef = null;
    var pubKeyRef = null;
    if (!privJwk || !privJwk.d) return Promise.reject(new Error("Llave privada ECDH invalida."));
    if (!peerPubJwk || !peerPubJwk.x || !peerPubJwk.y || peerPubJwk.d !== undefined) {
      return Promise.reject(new Error("Llave publica ECDH del destinatario o remitente invalida."));
    }
    return c.subtle.importKey(
      "jwk",
      privJwk,
      { name: "ECDH", namedCurve: "P-256" },
      false,
      ["deriveBits"]
    ).then(function (pk) {
      privKeyRef = pk;
      return c.subtle.importKey(
        "jwk",
        stripJwkPublic(peerPubJwk),
        { name: "ECDH", namedCurve: "P-256" },
        false,
        []
      );
    }).then(function (pubK) {
      pubKeyRef = pubK;
      return c.subtle.deriveBits({ name: "ECDH", public: pubKeyRef }, privKeyRef, 256);
    }).then(function (sharedBits) {
      return c.subtle.importKey("raw", sharedBits, "HKDF", false, ["deriveKey"]);
    }).then(function (hkdfKey) {
      var info = utf8("ra-clinic-wrap:" + String(clinicId) + ":v" + String(Number(keyVersion) || 1));
      return c.subtle.deriveKey(
        { name: "HKDF", hash: "SHA-256", salt: saltBytes, info: info },
        hkdfKey,
        { name: "AES-GCM", length: 256 },
        false,
        ["encrypt", "decrypt"]
      );
    });
  }

  function wrapRawClinicDek(rawClinicDek, senderPrivJwk, senderPubJwk, recipientPubJwk, clinicId, keyVersion, recipientRole) {
    try {
      assertCanReceiveClinicKey(recipientRole);
    } catch (e) {
      return Promise.reject(e);
    }
    var c = getCrypto();
    var kv = Number(keyVersion) || 1;
    var salt = c.getRandomValues(new Uint8Array(16));
    var iv = c.getRandomValues(new Uint8Array(12));
    var aad = utf8("ra-clinic-wrap:" + String(clinicId) + ":v" + String(kv));
    return derivePairWrapKey(senderPrivJwk, recipientPubJwk, salt, clinicId, kv).then(function (wrapKey) {
      return c.subtle.encrypt(
        { name: "AES-GCM", iv: iv, additionalData: aad },
        wrapKey,
        rawClinicDek
      );
    }).then(function (ctBuf) {
      return {
        v: 1,
        alg: "ECDH-P256-HKDF-AES256GCM",
        clinicId: String(clinicId),
        keyVersion: kv,
        senderPubJwk: stripJwkPublic(senderPubJwk),
        salt: b64(salt),
        iv: b64(iv),
        ct: b64(new Uint8Array(ctBuf))
      };
    });
  }

  function unwrapRawClinicDek(wrapObj, recipientPrivJwk, clinicId) {
    if (!wrapObj || wrapObj.v !== 1 || !wrapObj.senderPubJwk || !wrapObj.salt || !wrapObj.iv || !wrapObj.ct) {
      return Promise.reject(new Error("Envoltorio de llave de clinica incompleto."));
    }
    var targetClinic = String(clinicId || wrapObj.clinicId || "");
    var kv = Number(wrapObj.keyVersion) || 1;
    var c = getCrypto();
    var aad = utf8("ra-clinic-wrap:" + targetClinic + ":v" + String(kv));
    return derivePairWrapKey(recipientPrivJwk, wrapObj.senderPubJwk, unb64(wrapObj.salt), targetClinic, kv).then(function (wrapKey) {
      return c.subtle.decrypt(
        { name: "AES-GCM", iv: unb64(wrapObj.iv), additionalData: aad },
        wrapKey,
        unb64(wrapObj.ct)
      );
    }).then(function (ptBuf) {
      return new Uint8Array(ptBuf);
    });
  }

  function createClinicKey(clinicId, keyVersion) {
    var c = getCrypto();
    var e2ee = getE2EE();
    var kv = Number(keyVersion) || 1;
    var raw = c.getRandomValues(new Uint8Array(32));
    return importClinicAesKey(raw, clinicId, kv).then(function (handle) {
      return {
        dek: handle,
        wrapForMember: function (senderPrivJwk, senderPubJwk, recipientPubJwk, recipientRole) {
          return wrapRawClinicDek(raw, senderPrivJwk, senderPubJwk, recipientPubJwk, clinicId, kv, recipientRole);
        },
        zero: function () {
          e2ee.zeroBytes(raw);
        }
      };
    });
  }

  function unwrapClinicDek(wrapObj, recipientPrivJwk, clinicId) {
    var e2ee = getE2EE();
    var rawRef = null;
    var targetClinic = String(clinicId || (wrapObj && wrapObj.clinicId) || "");
    var kv = Number((wrapObj && wrapObj.keyVersion) || 1);
    return unwrapRawClinicDek(wrapObj, recipientPrivJwk, targetClinic).then(function (raw) {
      rawRef = raw;
      return importClinicAesKey(raw, targetClinic, kv);
    }).then(function (handle) {
      e2ee.zeroBytes(rawRef);
      return handle;
    }, function (err) {
      e2ee.zeroBytes(rawRef);
      throw err;
    });
  }

  function rewrapClinicKeyForMember(existingWrap, holderPrivJwk, holderPubJwk, recipientPubJwk, clinicId, recipientRole) {
    try {
      assertCanReceiveClinicKey(recipientRole);
    } catch (e) {
      return Promise.reject(e);
    }
    var e2ee = getE2EE();
    var rawRef = null;
    var kv = Number((existingWrap && existingWrap.keyVersion) || 1);
    return unwrapRawClinicDek(existingWrap, holderPrivJwk, clinicId).then(function (raw) {
      rawRef = raw;
      return wrapRawClinicDek(raw, holderPrivJwk, holderPubJwk, recipientPubJwk, clinicId, kv, recipientRole);
    }).then(function (wrapped) {
      e2ee.zeroBytes(rawRef);
      return wrapped;
    }, function (err) {
      e2ee.zeroBytes(rawRef);
      throw err;
    });
  }

  function sealClinicRecord(clinicDekHandle, meta, payload, opts) {
    var e2ee = getE2EE();
    if (!clinicDekHandle || !clinicDekHandle.key || !clinicDekHandle.vaultId) {
      return Promise.reject(new Error("Llave E2EE de clinica no desbloqueada."));
    }
    return e2ee.sealRecord(clinicDekHandle, meta, payload, opts).then(function (env) {
      env.keyVersion = clinicDekHandle.keyVersion || 1;
      return env;
    });
  }

  function openClinicRecord(clinicDekHandle, envelope) {
    return getE2EE().openRecord(clinicDekHandle, envelope);
  }

  function selfTest() {
    var checks = [];
    function check(n, c) { checks.push({ name: n, pass: !!c }); }
    var recBlocked = false;
    try { assertCanReceiveClinicKey("recepcion"); } catch (_) { recBlocked = true; }
    check("01. version 1.0.0", VERSION === "1.0.0");
    check("02. bloqueo estricto de rol recepcion", recBlocked && assertCanReceiveClinicKey("asociado") === "asociado");
    return checks;
  }

  function selfTestAsync() {
    var checks = [];
    var kTitular = null;
    var kAsociado = null;
    var kRec = null;
    var clinicCreated = null;
    var envSealed = null;

    return Promise.all([generateIdentityKeyPair(), generateIdentityKeyPair(), generateIdentityKeyPair()]).then(function (kps) {
      kTitular = kps[0];
      kAsociado = kps[1];
      kRec = kps[2];
      return createClinicKey("cln_demo", 1);
    }).then(function (cr) {
      clinicCreated = cr;
      return cr.wrapForMember(kTitular.privJwk, kTitular.pubJwk, kAsociado.pubJwk, "asociado");
    }).then(function (wrapAsoc) {
      checks.push({ name: "A1. wrap ECDH P-256 para asociado", pass: !!(wrapAsoc && wrapAsoc.v === 1 && !wrapAsoc.senderPubJwk.d) });
      return clinicCreated.wrapForMember(kTitular.privJwk, kTitular.pubJwk, kRec.pubJwk, "recepcion").then(function () {
        checks.push({ name: "A2. recepcion bloqueada antes de envolver llave", pass: false });
      }, function () {
        checks.push({ name: "A2. recepcion bloqueada antes de envolver llave", pass: true });
      }).then(function () {
        return unwrapClinicDek(wrapAsoc, kAsociado.privJwk, "cln_demo");
      });
    }).then(function (asocDek) {
      return sealClinicRecord(clinicCreated.dek, { collection: "expediente_receta", id: "cexp_1", rev: 1, deviceId: "titular_dev" }, { dx: "S82.6" }).then(function (e) {
        envSealed = e;
        return openClinicRecord(asocDek, envSealed);
      });
    }).then(function (opened) {
      clinicCreated.zero();
      checks.push({ name: "A3. asociado descifra registro de clinica sellado por titular", pass: !!(opened && opened.payload && opened.payload.dx === "S82.6") });
      return checks;
    });
  }

  var api = {
    version: VERSION,
    assertCanReceiveClinicKey: assertCanReceiveClinicKey,
    generateIdentityKeyPair: generateIdentityKeyPair,
    wrapPrivateKeyWithDek: wrapPrivateKeyWithDek,
    unwrapPrivateKeyWithDek: unwrapPrivateKeyWithDek,
    createClinicKey: createClinicKey,
    unwrapClinicDek: unwrapClinicDek,
    rewrapClinicKeyForMember: rewrapClinicKeyForMember,
    sealClinicRecord: sealClinicRecord,
    openClinicRecord: openClinicRecord,
    selfTest: selfTest,
    selfTestAsync: selfTestAsync
  };

  if (root) root.RAClinic = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
