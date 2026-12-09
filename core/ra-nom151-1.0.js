/* Resident Assist - nucleo compartido RANom151 1.0.0 (Fase 4: Inmutabilidad criptografica SHA-256 + cadena append-only + firma ECDSA P-256)
   Sintaxis ES5 estricta (var/function, sin flechas ni sintaxis ES6).
   Cero red, cero URLs externas, cero dialogos nativos, cero almacenamiento al cargar.
   Honestidad regulatoria: provee integridad criptografica SHA-256 local preparada para PSC; no sustituye constancia oficial NOM-151-SCFI-2016 ni e.firma SAT mientras PSC_MODE este deshabilitado. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var GENESIS_HASH = "0000000000000000000000000000000000000000000000000000000000000000";
  var HEX64_RE = /^[a-f0-9]{64}$/;
  var VALID_DOC_TYPES = { hc: true, nota: true, receta: true, consentimiento: true, adenda: true };
  var LEGAL_NOTICE = "Integridad criptografica SHA-256 local y cadena append-only. Preparada para anclaje con PSC acreditado; no equivale por si sola a constancia NOM-151-SCFI-2016 ni e.firma SAT.";

  function getCrypto() {
    var c = root && root.crypto;
    if (!c && typeof crypto !== "undefined") c = crypto;
    if (!c || !c.subtle) throw new Error("WebCrypto no disponible.");
    return c;
  }

  function getEncoder() {
    if (typeof TextEncoder !== "undefined") return new TextEncoder();
    if (root && root.TextEncoder) return new root.TextEncoder();
    throw new Error("TextEncoder no disponible.");
  }

  function utf8(str) {
    return getEncoder().encode(String(str == null ? "" : str));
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

  function b64url(bytes) {
    var u = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
    var out = [];
    var i;
    for (i = 0; i < u.length; i += 0x8000) {
      out.push(String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)));
    }
    return btoa(out.join("")).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }

  function unb64url(str) {
    var norm = String(str || "").replace(/-/g, "+").replace(/_/g, "/");
    while (norm.length % 4) norm += "=";
    var bin = atob(norm);
    var out = new Uint8Array(bin.length);
    var i;
    for (i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }

  function canonicalize(value) {
    if (value === null || typeof value !== "object") {
      if (typeof value === "number" && !isFinite(value)) return null;
      return value;
    }
    if (value instanceof Date) return value.toISOString();
    if (Array.isArray(value)) {
      var arr = [];
      var i;
      for (i = 0; i < value.length; i++) {
        var v = canonicalize(value[i]);
        arr.push(v === undefined ? null : v);
      }
      return arr;
    }
    var keys = Object.keys(value).sort();
    var res = {};
    var k;
    for (k = 0; k < keys.length; k++) {
      var key = keys[k];
      var sub = canonicalize(value[key]);
      if (sub !== undefined && typeof sub !== "function" && typeof sub !== "symbol") {
        res[key] = sub;
      }
    }
    return res;
  }

  function canonicalJson(value) {
    return JSON.stringify(canonicalize(value));
  }

  function clonePlain(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function sha256Hex(strOrBytes) {
    var c = getCrypto();
    var bytes = typeof strOrBytes === "string" ? utf8(strOrBytes) : new Uint8Array(strOrBytes);
    return c.subtle.digest("SHA-256", bytes).then(function (buf) {
      return hex(buf);
    });
  }

  function hashDocument(doc) {
    if (doc === undefined || doc === null || (typeof doc !== "object" && typeof doc !== "string")) {
      return Promise.reject(new Error("Se requiere un documento JSON o cadena valida para calcular SHA-256."));
    }
    var canonical = typeof doc === "string" ? doc : canonicalJson(doc);
    var bytes = utf8(canonical).length;
    return sha256Hex(canonical).then(function (digest) {
      return { canonical: canonical, bytes: bytes, docHash: digest };
    });
  }

  function buildChainLinkInput(prevHash, docHash, issuedAt, seq) {
    return String(prevHash) + "|" + String(docHash) + "|" + String(issuedAt) + "|" + String(seq);
  }

  function createImmutableSeal(doc, opts) {
    opts = opts || {};
    var docId = String(opts.docId || (doc && typeof doc === "object" && (doc.id || doc.folio)) || "").trim();
    if (!docId || docId.length > 96) {
      return Promise.reject(new Error("Se requiere docId valido (1-96 caracteres)."));
    }
    var docType = String(opts.docType || "nota").trim().toLowerCase();
    if (!VALID_DOC_TYPES[docType]) {
      return Promise.reject(new Error("docType invalido (hc, nota, receta, consentimiento, adenda)."));
    }
    var prevHash = opts.prevHash ? String(opts.prevHash).trim().toLowerCase() : GENESIS_HASH;
    if (!HEX64_RE.test(prevHash)) {
      return Promise.reject(new Error("prevHash SHA-256 invalido."));
    }
    var issuedAt = String(opts.issuedAt || new Date().toISOString());

    return hashDocument(doc).then(function (hRes) {
      var linkInput = buildChainLinkInput(prevHash, hRes.docHash, issuedAt, 0);
      return sha256Hex(linkInput).then(function (chainHash) {
        return {
          schema: "ra-nom151-v1",
          version: VERSION,
          seq: 0,
          docId: docId,
          docType: docType,
          algorithm: "SHA-256",
          canonicalBytes: hRes.bytes,
          docHash: hRes.docHash,
          prevHash: prevHash,
          chainHash: chainHash,
          issuedAt: issuedAt,
          nom151Status: "pendiente_psc",
          efirmaStatus: "pendiente_sat_efirma",
          legalNotice: LEGAL_NOTICE
        };
      });
    });
  }

  function appendAddendum(originalDoc, chain, addendumText, meta) {
    if (!Array.isArray(chain) || !chain.length) {
      return Promise.reject(new Error("Se requiere una cadena NOM-151 con al menos el sello raiz."));
    }
    var text = String(addendumText || "").trim();
    if (!text) {
      return Promise.reject(new Error("El texto de la adenda no puede estar vacio."));
    }
    meta = meta || {};
    var rootSeal = chain[0];
    var prev = chain[chain.length - 1];
    var seq = chain.length;
    var issuedAt = String(meta.issuedAt || new Date().toISOString());

    return hashDocument(originalDoc).then(function (origHashRes) {
      if (!rootSeal || origHashRes.docHash !== rootSeal.docHash) {
        throw new Error("El documento original no coincide con el sello raiz; no se puede anexar adenda.");
      }
      var addendumPayload = {
        tipo: "adenda",
        docId: rootSeal.docId,
        parentChainHash: prev.chainHash,
        seq: seq,
        texto: text,
        autor: meta.autor ? String(meta.autor).trim() : "",
        issuedAt: issuedAt
      };
      return hashDocument(addendumPayload).then(function (addHashRes) {
        var linkInput = buildChainLinkInput(prev.chainHash, addHashRes.docHash, issuedAt, seq);
        return sha256Hex(linkInput).then(function (chainHash) {
          var entry = {
            schema: "ra-nom151-v1",
            version: VERSION,
            seq: seq,
            docId: rootSeal.docId,
            docType: "adenda",
            algorithm: "SHA-256",
            canonicalBytes: addHashRes.bytes,
            docHash: addHashRes.docHash,
            prevHash: prev.chainHash,
            chainHash: chainHash,
            issuedAt: issuedAt,
            nom151Status: "pendiente_psc",
            efirmaStatus: "pendiente_sat_efirma",
            legalNotice: LEGAL_NOTICE
          };
          var nextChain = chain.map(clonePlain);
          nextChain.push(entry);
          return {
            chain: nextChain,
            entry: entry,
            addendumPayload: addendumPayload
          };
        });
      });
    });
  }

  function sealSignablePayload(seal) {
    if (!seal || typeof seal !== "object") throw new Error("Sello invalido.");
    return canonicalJson({
      schema: seal.schema || "ra-nom151-v1",
      seq: Number(seal.seq) || 0,
      docId: String(seal.docId || ""),
      docType: String(seal.docType || ""),
      docHash: String(seal.docHash || ""),
      prevHash: String(seal.prevHash || ""),
      chainHash: String(seal.chainHash || ""),
      issuedAt: String(seal.issuedAt || "")
    });
  }

  function generateSigningKeyPair() {
    var c = getCrypto();
    return c.subtle.generateKey(
      { name: "ECDSA", namedCurve: "P-256" },
      true,
      ["sign", "verify"]
    ).then(function (pair) {
      return Promise.all([
        c.subtle.exportKey("jwk", pair.publicKey),
        c.subtle.exportKey("jwk", pair.privateKey)
      ]).then(function (jwks) {
        return { pubJwk: jwks[0], privJwk: jwks[1] };
      });
    });
  }

  function signSealEcdsa(seal, privJwk) {
    var c = getCrypto();
    var msgBytes = utf8(sealSignablePayload(seal));
    return c.subtle.importKey(
      "jwk",
      privJwk,
      { name: "ECDSA", namedCurve: "P-256" },
      false,
      ["sign"]
    ).then(function (privKey) {
      return c.subtle.sign({ name: "ECDSA", hash: { name: "SHA-256" } }, privKey, msgBytes);
    }).then(function (sig) {
      return b64url(sig);
    });
  }

  function verifySealEcdsa(seal, sigB64Url, pubJwk) {
    var c = getCrypto();
    var msgBytes;
    var sigBytes;
    try {
      msgBytes = utf8(sealSignablePayload(seal));
      sigBytes = unb64url(sigB64Url);
    } catch (_) {
      return Promise.resolve(false);
    }
    return c.subtle.importKey(
      "jwk",
      pubJwk,
      { name: "ECDSA", namedCurve: "P-256" },
      false,
      ["verify"]
    ).then(function (pubKey) {
      return c.subtle.verify({ name: "ECDSA", hash: { name: "SHA-256" } }, pubKey, sigBytes, msgBytes);
    }, function () {
      return false;
    });
  }

  function verifyChain(originalDoc, chain, addendumPayloads) {
    if (!Array.isArray(chain) || !chain.length) {
      return Promise.resolve({ ok: false, length: 0, headHash: "", errors: ["Cadena vacia."] });
    }
    var payloads = Array.isArray(addendumPayloads) ? addendumPayloads : [];
    var errors = [];

    return hashDocument(originalDoc).then(function (origRes) {
      if (chain[0].docHash !== origRes.docHash) {
        errors.push("El documento original fue modificado (hash raiz no coincide).");
      }
      var steps = chain.map(function (entry, idx) {
        if (!entry || typeof entry !== "object") {
          errors.push("Entrada " + idx + " invalida.");
          return Promise.resolve();
        }
        if (entry.seq !== idx) errors.push("Secuencia invalida en entrada " + idx + ".");
        if (!HEX64_RE.test(entry.docHash || "") || !HEX64_RE.test(entry.prevHash || "") || !HEX64_RE.test(entry.chainHash || "")) {
          errors.push("Hash SHA-256 invalido en entrada " + idx + ".");
          return Promise.resolve();
        }
        if (idx > 0 && entry.prevHash !== chain[idx - 1].chainHash) {
          errors.push("Enlace roto entre entrada " + (idx - 1) + " y " + idx + ".");
        }
        if (idx > 0 && entry.docType !== "adenda") {
          errors.push("Las entradas posteriores al sello raiz deben ser tipo adenda.");
        }
        var linkInput = buildChainLinkInput(entry.prevHash, entry.docHash, entry.issuedAt, idx);
        var pChain = sha256Hex(linkInput).then(function (expectedChainHash) {
          if (expectedChainHash !== entry.chainHash) {
            errors.push("chainHash alterado en entrada " + idx + ".");
          }
        });
        if (idx > 0 && payloads[idx - 1]) {
          return Promise.all([pChain, hashDocument(payloads[idx - 1])]).then(function (pair) {
            if (pair[1].docHash !== entry.docHash) {
              errors.push("Adenda " + idx + " fue alterada respecto a su sello.");
            }
          });
        }
        return pChain;
      });
      return Promise.all(steps).then(function () {
        var head = chain[chain.length - 1];
        return {
          ok: errors.length === 0,
          length: chain.length,
          headHash: head && head.chainHash ? head.chainHash : "",
          errors: errors
        };
      });
    }, function (err) {
      return { ok: false, length: chain.length, headHash: "", errors: [err && err.message ? err.message : "Documento invalido."] };
    });
  }

  function buildAnchorPayload(seal) {
    if (!seal || !HEX64_RE.test(seal.docHash || "") || !HEX64_RE.test(seal.prevHash || "") || !HEX64_RE.test(seal.chainHash || "")) {
      throw new Error("Sello NOM-151 invalido para anclaje.");
    }
    return {
      docId: String(seal.docId || ""),
      docType: String(seal.docType || "nota"),
      docHash: seal.docHash,
      prevHash: seal.prevHash,
      chainHash: seal.chainHash
    };
  }

  function selfTest() {
    var checks = [];
    checks.push({ name: "01. version 1.0.0", pass: VERSION === "1.0.0" && GENESIS_HASH.length === 64 });
    checks.push({ name: "02. JSON canonico determinista", pass: canonicalJson({ b: 1, a: { z: 2, y: 3 } }) === canonicalJson({ a: { y: 3, z: 2 }, b: 1 }) });
    checks.push({ name: "03. aviso regulatorio honesto NOM-151", pass: /pendiente/i.test(LEGAL_NOTICE) || /no equivale/i.test(LEGAL_NOTICE) });
    return checks;
  }

  function selfTestAsync() {
    var checks = [];
    var doc = { id: "nota_st_1", folio: "N-001", diagnostico: "IVU", estado: "emitida" };
    return createImmutableSeal(doc, { docId: "nota_st_1", docType: "nota", issuedAt: "2026-12-09T12:00:00.000Z" }).then(function (seal) {
      checks.push({ name: "04. sello raiz SHA-256 creado", pass: HEX64_RE.test(seal.docHash) && seal.nom151Status === "pendiente_psc" });
      return appendAddendum(doc, [seal], "Paciente tolera via oral sin fiebre.", { autor: "Dr. Prueba", issuedAt: "2026-12-09T12:05:00.000Z" }).then(function (resAdd) {
        return verifyChain(doc, resAdd.chain, [resAdd.addendumPayload]).then(function (vOk) {
          checks.push({ name: "05. cadena raiz + adenda valida", pass: vOk.ok && vOk.length === 2 });
          var tampered = { id: "nota_st_1", folio: "N-001", diagnostico: "Alterado", estado: "emitida" };
          return verifyChain(tampered, resAdd.chain, [resAdd.addendumPayload]).then(function (vBad) {
            checks.push({ name: "06. deteccion de alteracion en documento original", pass: !vBad.ok && vBad.errors.length >= 1 });
            return generateSigningKeyPair().then(function (kp) {
              return signSealEcdsa(seal, kp.privJwk).then(function (sig) {
                return verifySealEcdsa(seal, sig, kp.pubJwk).then(function (sigOk) {
                  var anchor = buildAnchorPayload(seal);
                  checks.push({ name: "07. firma ECDSA P-256 y payload sin PII", pass: sigOk && Object.keys(anchor).length === 5 && !anchor.diagnostico });
                  return checks;
                });
              });
            });
          });
        });
      });
    });
  }

  var api = {
    version: VERSION,
    GENESIS_HASH: GENESIS_HASH,
    LEGAL_NOTICE: LEGAL_NOTICE,
    canonicalJson: canonicalJson,
    sha256Hex: sha256Hex,
    hashDocument: hashDocument,
    createImmutableSeal: createImmutableSeal,
    appendAddendum: appendAddendum,
    verifyChain: verifyChain,
    generateSigningKeyPair: generateSigningKeyPair,
    signSealEcdsa: signSealEcdsa,
    verifySealEcdsa: verifySealEcdsa,
    buildAnchorPayload: buildAnchorPayload,
    selfTest: selfTest,
    selfTestAsync: selfTestAsync
  };

  if (root) root.RANom151 = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
