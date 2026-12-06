/* Resident Assist - nucleo compartido RACore 1.2.0 (= 1.1.0 + numero de cama oculto en pii.prepareForAi)
   ARCHIVO INMUTABLE: una version nueva es un archivo nuevo (core/ra-core-X.Y.js); este nunca se edita.
   Sintaxis ES5 (var/function) con Promise y crypto.subtle. No toca el DOM ni localStorage al cargar:
   toda funcion que necesita almacenamiento lo recibe como parametro (storage).
   Todo lo de la 1.0 se conserva identico (equivalente bit a bit al codigo que ya existe en las apps).
   Lo nuevo es aditivo: RACore.pii.prepareForAi (anonimizado estricto aprobado por el medico el 3 dic 2026).
   1.2.0 (6 dic 2026, PLAN-MAESTRO Fase 4): en prepareForAi, "cama 12", "Cama: 5", "cama No. 12-B" -> "cama [CAMA]".
   No toca "reposo en cama 24 horas", "cabecera de cama 30 grados", "cama 24h" ni "cama exp" (eso ya es [EXP]).
   Todo lo demas es identico a la 1.1.0. */
(function (root) {
  "use strict";

  var VERSION = "1.2.0";
  var PREFIX = "ra_v1_";
  var SHARED = ["theme", "conn_mode", "proxy_url", "proxy_token", "apikey", "model", "rol", "hist_ttl"];
  var ITER = 600000;
  var ITER_LEGACY = 120000;

  function assign(target) {
    var i, k, src;
    for (i = 1; i < arguments.length; i++) {
      src = arguments[i];
      if (src === null || src === undefined) continue;
      for (k in src) { if (Object.prototype.hasOwnProperty.call(src, k)) target[k] = src[k]; }
    }
    return target;
  }

  /* ---------------------------------------------------------------- keys */
  function isShared(k) {
    if (typeof k !== "string" || k.indexOf(PREFIX) !== 0) return false;
    var n = k.slice(PREFIX.length);
    return SHARED.indexOf(n) !== -1 || n.indexOf("med_") === 0;
  }
  function isOwn(k, appKey) {
    return typeof k === "string" && k.indexOf(PREFIX + appKey + "_") === 0;
  }
  function isSecret(k) {
    return typeof k === "string" && (k.indexOf("token") !== -1 || k.indexOf("apikey") !== -1);
  }
  /* Pura: a que clave va cada dato de un respaldo. null = no se toca (es de otra app). */
  function backupTarget(k, srcApp, o) {
    o = o || {};
    if (isShared(k) || isOwn(k, o.appKey)) return k;
    var n = typeof k === "string" && k.indexOf(PREFIX) === 0 ? k.slice(PREFIX.length) : "";
    var legacy = o.legacyOwn || [];
    if (legacy.indexOf(n) !== -1 && srcApp === o.appId) return PREFIX + o.appKey + "_" + n;
    return null;
  }
  /* Solo fuera de /apps/. pairs = [[claveVieja, claveNueva], ...]. Copia, verifica y retira la vieja.
     opts.transform(claveVieja, claveNueva, valor) puede cambiar el valor antes de copiar (Urg: rol). */
  function migrateLegacy(pairs, pathname, storage, opts) {
    try {
      if (String(pathname === null || pathname === undefined ? "" : pathname).indexOf("/apps/") !== -1) return;
      var transform = opts && typeof opts.transform === "function" ? opts.transform : null;
      (pairs || []).forEach(function (p) {
        var oldK = p[0], newK = p[1], v = storage.getItem(oldK);
        if (v === null || storage.getItem(newK) !== null) return;
        if (transform) v = transform(oldK, newK, v);
        storage.setItem(newK, v);
        if (storage.getItem(newK) === v) storage.removeItem(oldK);
      });
    } catch (_) {}
  }

  /* -------------------------------------------------------------- crypto */
  function getCrypto() {
    var c = root && root.crypto;
    if (!c && typeof crypto !== "undefined") c = crypto;
    if (!c || !c.subtle) throw new Error("WebCrypto no disponible");
    return c;
  }
  /* Igual que btoa(String.fromCharCode(...new Uint8Array(arr))) pero por bloques: no revienta con datos grandes. */
  function b64(bytes) {
    var u = new Uint8Array(bytes), out = [], i;
    for (i = 0; i < u.length; i += 0x8000) out.push(String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)));
    return btoa(out.join(""));
  }
  function unb64(s) {
    var bin = atob(s), out = new Uint8Array(bin.length), i;
    for (i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }
  function deriveKey(pass, salt, iter) {
    var c = getCrypto();
    return c.subtle.importKey("raw", new TextEncoder().encode(pass), "PBKDF2", false, ["deriveKey"]).then(function (base) {
      return c.subtle.deriveKey({ name: "PBKDF2", salt: salt, iterations: iter || ITER_LEGACY, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
    });
  }
  function aadBytes(aad) {
    if (aad === null || aad === undefined || aad === "") return null;
    return typeof aad === "string" ? new TextEncoder().encode(aad) : aad;
  }
  /* encryptJson(obj, pass, {iter, aad, salt, iv}) -> {salt, iv, ct, iter} (base64). salt/iv solo se pasan en pruebas. */
  function encryptJson(obj, pass, o) {
    o = o || {};
    var c = getCrypto();
    var iter = o.iter || ITER;
    var salt = o.salt || c.getRandomValues(new Uint8Array(16));
    var iv = o.iv || c.getRandomValues(new Uint8Array(12));
    var aad = aadBytes(o.aad);
    return deriveKey(pass, salt, iter).then(function (key) {
      var params = { name: "AES-GCM", iv: iv };
      if (aad) params.additionalData = aad;
      return c.subtle.encrypt(params, key, new TextEncoder().encode(JSON.stringify(obj)));
    }).then(function (ct) {
      return { salt: b64(salt), iv: b64(iv), ct: b64(ct), iter: iter };
    });
  }
  /* decryptJson({salt, iv, ct}, pass, {iter, aad}) -> objeto. Si falta iter usa 120,000 (respaldos viejos). */
  function decryptJson(env, pass, o) {
    o = o || {};
    var c = getCrypto();
    var iter = Number(o.iter) || ITER_LEGACY;
    var aad = aadBytes(o.aad);
    var salt = typeof env.salt === "string" ? unb64(env.salt) : env.salt;
    var iv = typeof env.iv === "string" ? unb64(env.iv) : env.iv;
    var ct = typeof env.ct === "string" ? unb64(env.ct) : env.ct;
    return deriveKey(pass, salt, iter).then(function (key) {
      var params = { name: "AES-GCM", iv: iv };
      if (aad) params.additionalData = aad;
      return c.subtle.decrypt(params, key, ct);
    }).then(function (pt) {
      return JSON.parse(new TextDecoder().decode(pt));
    });
  }

  /* ------------------------------------------------------ backup.formats */
  function need(env, names) {
    var i;
    if (!env || typeof env !== "object") throw new Error("Respaldo invalido");
    for (i = 0; i < names.length; i++) { if (!env[names[i]]) throw new Error("Respaldo invalido: falta " + names[i]); }
  }
  function nowIso() { return new Date().toISOString(); }
  var AAD_URG = "resident-assist-urg-v1";
  var AAD_ANEST = "anest-assist";
  var formats = {
    /* Plantilla A (mg, cx, gyo, mi, pedi, orl, oftalmo, radio): {app, v:2, iter, salt, iv, ct}; sin iter = 120k */
    "a-v2": {
      id: "a-v2", defaultIter: ITER_LEGACY, aad: null,
      pack: function (parts) {
        return { app: "resident-assist-backup", v: 2, iter: parts.iter, salt: parts.salt, iv: parts.iv, ct: parts.ct };
      },
      unpack: function (env) {
        need(env, ["salt", "iv", "ct"]);
        return { salt: env.salt, iv: env.iv, ct: env.ct, iter: Number(env.iter) || ITER_LEGACY, aad: null };
      }
    },
    /* Psiq: {format, kdf, iterations, cipher, salt, iv, data}; sin iterations = 120k */
    "psiq-v1": {
      id: "psiq-v1", defaultIter: ITER_LEGACY, aad: null,
      pack: function (parts) {
        return { format: "resident-assist-backup-v1", kdf: "PBKDF2-SHA256", iterations: parts.iter, cipher: "AES-GCM-256", salt: parts.salt, iv: parts.iv, data: parts.ct };
      },
      unpack: function (env) {
        if (!env || env.format !== "resident-assist-backup-v1") throw new Error("Archivo de respaldo invalido.");
        need(env, ["salt", "iv", "data"]);
        return { salt: env.salt, iv: env.iv, ct: env.data, iter: Number(env.iterations) || ITER_LEGACY, aad: null };
      }
    },
    /* Urg: {format, app, createdAt, iterations, salt, iv, ciphertext}; AAD "resident-assist-urg-v1"; sin iterations = 600k */
    "urg-v1": {
      id: "urg-v1", defaultIter: ITER, aad: AAD_URG,
      pack: function (parts, meta) {
        return { format: "ra-aes-gcm-256-v1", app: "urg-assist", createdAt: (meta && meta.createdAt) || nowIso(), iterations: parts.iter, salt: parts.salt, iv: parts.iv, ciphertext: parts.ct };
      },
      unpack: function (env) {
        if (!env || env.format !== "ra-aes-gcm-256-v1" || !env.ciphertext) throw new Error("Formato de respaldo no reconocido.");
        return { salt: env.salt, iv: env.iv, ct: env.ciphertext, iter: Number(env.iterations) || ITER, aad: AAD_URG };
      }
    },
    /* Geri: {format, iterations, salt, iv, data}; sin AAD; sin iterations = 120k */
    "geri-v1": {
      id: "geri-v1", defaultIter: ITER_LEGACY, aad: null,
      pack: function (parts) {
        return { format: "ra_v1_aes_gcm_256", iterations: parts.iter, salt: parts.salt, iv: parts.iv, data: parts.ct };
      },
      unpack: function (env) {
        if (!env || env.format !== "ra_v1_aes_gcm_256") throw new Error("Formato de respaldo no reconocido.");
        return { salt: env.salt, iv: env.iv, ct: env.data, iter: Number(env.iterations) || ITER_LEGACY, aad: null };
      }
    },
    /* Anest: {app, version, ts, salt, iv, ct}; AAD "anest-assist"; 600k fijo (ignora cualquier iter del archivo) */
    "anest-v1": {
      id: "anest-v1", defaultIter: ITER, aad: AAD_ANEST, fixedIter: true,
      pack: function (parts, meta) {
        return { app: AAD_ANEST, version: meta && meta.version, ts: (meta && meta.ts) || nowIso(), salt: parts.salt, iv: parts.iv, ct: parts.ct };
      },
      unpack: function (env) {
        if (!(env && env.app === AAD_ANEST && typeof env.iv === "string" && typeof env.salt === "string" && typeof env.ct === "string")) {
          throw new Error("Archivo incompatible: no pertenece a anest-assist.");
        }
        return { salt: env.salt, iv: env.iv, ct: env.ct, iter: ITER, aad: AAD_ANEST };
      }
    }
  };
  function getFormat(id) {
    var f = formats[id];
    if (!f) throw new Error("Formato de respaldo desconocido: " + id);
    return f;
  }
  /* seal(formato, objeto, clave, meta, {iter}) -> sobre listo para JSON.stringify */
  function seal(fmtId, obj, pass, meta, o) {
    var f = getFormat(fmtId);
    var iter = f.fixedIter ? ITER : ((o && o.iter) || ITER);
    var eo = { iter: iter, aad: f.aad };
    if (o && o.salt) eo.salt = o.salt;
    if (o && o.iv) eo.iv = o.iv;
    return encryptJson(obj, pass, eo).then(function (r) { return f.pack(r, meta || {}); });
  }
  /* open(formato, sobre, clave) -> objeto descifrado */
  function open(fmtId, env, pass) {
    var u;
    try { u = getFormat(fmtId).unpack(env); } catch (e) { return Promise.reject(e); }
    return decryptJson({ salt: u.salt, iv: u.iv, ct: u.ct }, pass, { iter: u.iter, aad: u.aad });
  }

  /* -------------------------------------------------------------- bridge */
  /* Pura: texto de la respuesta del puente. Por defecto = raBridgeText de la plantilla A
     (text del multipack, o todas las partes de candidates[0]).
     order: "text" (text primero) | "candidates" (candidates primero, Psiq/Anest)
     parts: "all" (une todas las partes) | "first" (solo parts[0].text, Psiq/Geri/Anest)
     textFallback:false -> con order "candidates" no cae a data.text (Anest) */
  function bridgeText(data, o) {
    o = o || {};
    var order = o.order || "text", parts = o.parts || "all";
    var c, ps, first;
    if (parts === "all") {
      if (order === "candidates") {
        c = data && Array.isArray(data.candidates) ? data.candidates[0] : null;
        ps = c && c.content && Array.isArray(c.content.parts) ? c.content.parts : [];
        var joined = ps.map(function (p) { return p && typeof p.text === "string" ? p.text : ""; }).join("");
        if (joined) return joined;
        if (o.textFallback !== false && data && typeof data.text === "string" && data.text) return data.text;
        return "";
      }
      if (data && typeof data.text === "string" && data.text) return data.text;
      c = data && Array.isArray(data.candidates) ? data.candidates[0] : null;
      ps = c && c.content && Array.isArray(c.content.parts) ? c.content.parts : [];
      return ps.map(function (p) { return p && typeof p.text === "string" ? p.text : ""; }).join("");
    }
    first = data && data.candidates && data.candidates[0] && data.candidates[0].content && data.candidates[0].content.parts &&
      data.candidates[0].content.parts[0] && data.candidates[0].content.parts[0].text;
    if (order === "candidates") {
      return first || (o.textFallback !== false ? (data && data.text) : "") || "";
    }
    return (data && data.text) || first || "";
  }
  function bridgeHeaders(token, o) {
    o = o || {};
    var h = { "Content-Type": "application/json" };
    if (token) {
      (o.tokenHeaders || ["X-TyO-Token"]).forEach(function (n) { h[n] = token; });
      if (o.bearer) h.Authorization = "Bearer " + token;
    }
    if (o.specialtyHeader && o.specialty) h[o.specialtyHeader] = o.specialty;
    return h;
  }
  function normalizeUrl(u) { return String(u || "").trim().replace(/\/+$/, ""); }
  /* Cuerpo para el puente. Sin specialty lanza error: nunca imita a TyO. Sin datos del paciente. */
  function bridgeBody(specialty, fields) {
    if (!specialty || typeof specialty !== "string") throw new Error("Falta specialty: el puente la exige para apps de Resident Assist.");
    fields = fields || {};
    return { specialty: specialty, task: fields.task || "texto", prompt: fields.prompt, contents: fields.contents, systemInstruction: fields.systemInstruction };
  }

  /* ----------------------------------------------------------------- rol */
  var ROL_ORDER = {
    a: { cada: ["cada", "pattern"], inicio: ["inicio", "anchor"] },
    psiq: { cada: ["pattern", "cada"], inicio: ["anchor", "inicio"] },
    urg: { cada: ["cada", "pattern", "freq"], inicio: ["inicio", "anchor", "start"] },
    geri: { cada: ["cada", "pattern", "freq"], inicio: ["inicio", "anchor", "start"] }
  };
  function firstTruthy(r, names) {
    var i, v;
    for (i = 0; i < names.length; i++) { v = r[names[i]]; if (v) return v; }
    return v;
  }
  /* read(r, {def, today, requireInicio, order}) -> {cada, inicio} o null (requireInicio y sin inicio).
     order: "a" (por defecto) | "psiq" | "urg" | "geri" | {cada:[...], inicio:[...]} */
  function rolRead(r, o) {
    o = o || {};
    var ord = typeof o.order === "object" && o.order ? o.order : ROL_ORDER[o.order || "a"];
    var def = o.def === undefined ? 4 : o.def;
    if (o.requireInicio && (!r || typeof r !== "object")) return null;
    r = r && typeof r === "object" ? r : {};
    var cada = Number(firstTruthy(r, ord.cada)) || def;
    var inicio = firstTruthy(r, ord.inicio) || o.today || "";
    if (o.requireInicio && !inicio) return null;
    return { cada: cada, inicio: inicio };
  }
  /* merge(prev, cur, {aliases, extra}): Object.assign({}, prev, cur, alias..., extra).
     aliases = [[nombreAlias, campoDeCur], ...]; por defecto pattern/anchor desde cada/inicio. */
  function rolMerge(prev, cur, o) {
    o = o || {};
    var base = prev && typeof prev === "object" ? prev : {};
    var aliases = o.aliases || [["pattern", "cada"], ["anchor", "inicio"]];
    var al = {};
    aliases.forEach(function (a) { al[a[0]] = cur[a[1]]; });
    return assign({}, base, cur, al, o.extra || {});
  }

  /* ----------------------------------------------------------------- pii */
  var DROP_MG = /^\s*Elabora:/i;
  var DROP_OFTALMO = /^\s*(Elabora:|Unidad\b[^:\n]*:|C\u00E9d\.)/i;
  function escRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  /* Pura: texto que SI puede ir al puente. Quita Elabora: (y en oftalmo Unidad/Ced.) y el folio.
     opts.profile: "mg" (por defecto) | "oftalmo" | "orl-legacy"; opts.dropLines (RegExp) reemplaza el filtro de lineas. */
  function stripForAi(text, folio, o) {
    o = o || {};
    var profile = o.profile || "mg";
    if (profile === "orl-legacy") return stripOrlLegacy(text, folio);
    var drop = o.dropLines || (profile === "oftalmo" ? DROP_OFTALMO : DROP_MG);
    var folios = (Array.isArray(folio) ? folio : [folio]).map(function (x) { return String(x == null ? "" : x).trim(); }).filter(Boolean);
    var AN = "A-Za-z0-9\u00C1\u00C9\u00CD\u00D3\u00DA\u00DC\u00D1\u00E1\u00E9\u00ED\u00F3\u00FA\u00FC\u00F1";
    return String(text == null ? "" : text).split("\n").filter(function (l) { drop.lastIndex = 0; return !drop.test(l); }).map(function (l) {
      if (!folios.length) return l;
      if (/^\s*Identificaci\u00F3n:/i.test(l)) {
        /* linea Identificacion: se quita solo el segmento " | <folio> " (no se toca el resto de la linea) */
        var partes = l.split(" | ");
        return partes.filter(function (seg, i) { return i === 0 || folios.indexOf(seg.trim()) === -1; }).join(" | ");
      }
      var had = false;
      folios.forEach(function (fo) {
        if (fo.length < 4) return; /* folios cortos no se borran fuera de Identificacion: corromperian cifras (FC 83) */
        var re = new RegExp("(^|[^" + AN + "])" + escRe(fo) + "(?![" + AN + "])", "g");
        if (re.test(l)) { had = true; l = l.replace(re, "$1"); }
      });
      if (!had) return l;
      l = l.replace(/\s*\|(?:\s*\|)+/g, " |");
      l = l.replace(/\s+\|\s*$/, "").replace(/^(\s*[^|\n]*:)\s*\|\s*/, "$1 ");
      return l.replace(/(\S)[ \t]{2,}/g, "$1 ").replace(/[ \t]+$/, "");
    }).join("\n");
  }
  /* Version vieja y mas debil de ORL v1.0 (perfil orl-legacy): un solo folio, sin acentos en el limite. */
  function stripOrlLegacy(text, folio) {
    var f = String(folio || "").trim();
    var lines = String(text || "").split("\n").filter(function (l) { return l.indexOf("Elabora:") !== 0; });
    var re = f.length >= 4 ? new RegExp("\\b" + f.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", "g") : null;
    return lines.map(function (l) {
      if (l.indexOf("Identificaci\u00F3n:") === 0) return f ? l.split(" | " + f).join("") : l;
      return re ? l.replace(re, "") : l;
    }).join("\n");
  }

  /* Plantilla A: aviso que devuelve etiquetas. mg/orl: NSS largo y correo electronico; a4 (cx/gyo/mi/pedi): NSS y correo;
     oftalmo: como mg mas fecha de nacimiento. */
  function detectA(text, nss, mail, birth) {
    var hits = [];
    if (/\b[A-Z]{4}\d{6}[HM][A-Z]{5}[0-9A-Z]\d\b/i.test(text)) hits.push("CURP");
    if (/\b\d{11}\b/.test(text)) hits.push(nss);
    if (/\b[A-Z&\u00D1]{3,4}\d{6}[A-Z0-9]{3}\b/i.test(text)) hits.push("RFC");
    if (/\b\d{10}\b/.test(text)) hits.push("tel\u00E9fono 10 d\u00EDgitos");
    if (/\S+@\S+\.\S+/.test(text)) hits.push(mail);
    if (/\b(exp(ediente)?\.?|no\.?\s*exp\.?)\s*[:#]?\s*\d{3,}/i.test(text)) hits.push("n\u00FAmero de expediente");
    if (birth && /\b(nac(imiento)?|f\.?\s*n\.?)\b[^\n\d]{0,15}\d{1,2}\s*[\/.-]\s*\d{1,2}\s*[\/.-]\s*\d{2,4}/i.test(text)) hits.push("fecha de nacimiento");
    return hits;
  }
  /* Psiq: bloquea el envio (devuelve etiquetas) */
  function detectPsiq(text) {
    var s = String(text || "");
    var hits = [];
    if (/\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/i.test(s)) hits.push("CURP");
    if (/\b\d{11}\b/.test(s)) hits.push("NSS (11 d\u00EDgitos)");
    if (/\b(?:\+?52[\s-]?)?(?:\d{2,3}[\s-]?\d{3,4}[\s-]?\d{4})\b/.test(s)) hits.push("Tel\u00E9fono");
    if (/[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/i.test(s)) hits.push("Correo electr\u00F3nico");
    if (/\b(?:calle|av\.|avenida|col\.|colonia|c\.p\.|domicilio)\s+[a-z0-9]/i.test(s)) hits.push("Domicilio");
    return hits;
  }
  /* Geri: bloquea el envio (devuelve etiquetas) */
  function detectGeri(text) {
    var s = String(text || "");
    var found = [];
    if (/\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/i.test(s)) found.push("CURP");
    if (/\b[A-Z\u00D1&]{3,4}\d{6}[A-Z0-9]{3}\b/i.test(s)) found.push("RFC");
    if (/\b\d{11}\b/.test(s)) found.push("NSS");
    if (/\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b/i.test(s)) found.push("Correo");
    if (/(?:\+?52[\s.-]?)?(?:\(?\d{2,3}\)?[\s.-]?\d{3,4}[\s.-]?\d{4})\b/.test(s)) found.push("Tel\u00E9fono");
    return found;
  }
  /* Urg: detectPiiPure -> [{label, count, sample}] */
  function detectUrg(text) {
    var s = String(text || "");
    var findings = [];
    var rules = [
      { label: "CURP", re: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/gi },
      { label: "RFC", re: /\b[A-Z\u00D1&]{3,4}\d{6}[A-Z0-9]{3}\b/gi },
      { label: "NSS (11 d\u00EDgitos)", re: /\b\d{11}\b/g },
      { label: "Tel\u00E9fono (10 d\u00EDgitos)", re: /\b(?:\+?52[\s-]?)?(?:\d{2,3}[\s-]?\d{3,4}[\s-]?\d{4})\b/g },
      { label: "Correo electr\u00F3nico", re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g },
      { label: "Nombre expl\u00EDcito", re: /(?:[Pp]aciente|PACIENTE|[Nn]ombre(?:\s+completo)?|NOMBRE(?:\s+COMPLETO)?)\s*:\s*([A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]+(?:\s+[A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]+){1,3})/g },
      { label: "Expediente num\u00E9rico", re: /(?:expediente|exp\.?|folio)\s*[:#]?\s*\d{4,}/gi }
    ];
    rules.forEach(function (r) {
      var m = s.match(r.re);
      if (m && m.length) findings.push({ label: r.label, count: m.length, sample: m[0] });
    });
    return findings;
  }
  /* Urg: scrubPiiPure -> texto con marcas */
  function scrubUrg(text) {
    var s = String(text || "");
    s = s.replace(/\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/gi, "[CURP-OMITIDA]");
    s = s.replace(/\b[A-Z\u00D1&]{3,4}\d{6}[A-Z0-9]{3}\b/gi, "[RFC-OMITIDO]");
    s = s.replace(/\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g, "[CORREO-OMITIDO]");
    s = s.replace(/\b\d{11}\b/g, "[NSS-OMITIDO]");
    s = s.replace(/\b(?:\+?52[\s-]?)?(?:\d{2,3}[\s-]?\d{3,4}[\s-]?\d{4})\b/g, "[TEL-OMITIDO]");
    s = s.replace(/(?:expediente|exp\.?|folio)\s*[:#]?\s*\d{4,}/gi, "Expediente: [OMITIDO]");
    s = s.replace(/((?:[Pp]aciente|PACIENTE|[Nn]ombre(?:\s+completo)?|NOMBRE(?:\s+COMPLETO)?)\s*:\s*)([A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]+(?:\s+[A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]+){1,3})/g, function (_, prefix, fullName) {
      var ini = fullName.trim().split(/\s+/).map(function (w) { return w.charAt(0).toUpperCase() + "."; }).join("");
      return prefix + ini;
    });
    return s;
  }
  /* Anest: detectAndRedactPII -> {hasPII, findings:[{tipo, valor}], sanitized} */
  var CLINICAL_WHITELIST = [
    "Aldrete", "Bromage", "Mallampati", "Patil", "Aldreti", "Bellhouse", "Dore", "Cormack", "Lehane",
    "Apfel", "Caprini", "Devine", "Janmahasatian", "Hartmann", "Ringer", "Intralipid", "Sugammadex",
    "Rocuronio", "Cisatracurio", "Succinilcolina", "Propofol", "Remifentanilo", "Fentanilo", "Sevoflurano",
    "Desflurano", "Bupivacaina", "Bupivaca\u00EDna", "Ropivacaina", "Ropivaca\u00EDna", "Lidocaina", "Lidoca\u00EDna",
    "Dantroleno", "Etomidato", "Ketamina", "Midazolam", "Dexmedetomidina", "Norepinefrina", "Fenilefrina",
    "Efedrina", "Atropina", "Neostigmina", "Ondansetron", "Ondansetr\u00F3n", "Dexametasona", "Paracetamol",
    "Ketorolaco", "Tramadol", "Morfina", "Whitacre", "Tuohy", "Larson", "Kirby", "Winter", "Gross", "Lee",
    "Lunes", "Martes", "Mi\u00E9rcoles", "Jueves", "Viernes", "S\u00E1bado", "Domingo", "M\u00E9xico", "Quir\u00F3fano", "Anestesia"
  ];
  function redactAnest(text) {
    var raw = String(text || "");
    var findings = [];
    var sanitized = raw;
    var rules = [
      { tipo: "CURP", re: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/g, rep: "[CURP_OCULTA]" },
      { tipo: "NSS/IMSS", re: /\b\d{2}[- ]?\d{2}[- ]?\d{2}[- ]?\d{4}[- ]?\d\b/g, rep: "[NSS_OCULTO]" },
      { tipo: "Tel\u00E9fono", re: /(?:\+?52[\s-]?)?\b\d{2,3}[\s-]?\d{3,4}[\s-]?\d{4}\b/g, rep: "[TEL_OCULTO]" },
      { tipo: "Correo", re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/g, rep: "[CORREO_OCULTO]" },
      { tipo: "Expediente", re: /\b(?:exp(?:ediente)?|reg(?:istro)?|folio|cama\s*exp)[:#\s]*[A-Z0-9-]{5,}\b/gi, rep: "[EXP_OCULTO]" },
      { tipo: "Fecha nacimiento", re: /\b(?:f\.?\s*nac(?:imiento)?|nacido(?:\s+el)?)[:\s]*\d{1,2}[\/-]\d{1,2}[\/-]\d{2,4}\b/gi, rep: "[FNAC_OCULTA]" },
      { tipo: "Nombre etiquetado", re: /\b(?:paciente|nombre|sr\.?|sra\.?|c\.)\s*[:]\s*([A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]+(?:\s+[A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]+){1,3})/g, rep: "Paciente: [NOMBRE_OCULTO]" }
    ];
    rules.forEach(function (r) {
      sanitized = sanitized.replace(r.re, function (m) {
        findings.push({ tipo: r.tipo, valor: m });
        return r.rep;
      });
    });
    /* Nombres propios de 2-3 palabras capitalizadas que no esten en la lista blanca */
    sanitized = sanitized.replace(/\b([A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]{2,})\s+([A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]{2,})(?:\s+([A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00D1][a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00F1]{2,}))?\b/g, function (m, w1, w2, w3) {
      var words = [w1, w2, w3].filter(Boolean);
      var isClinical = words.some(function (w) { return CLINICAL_WHITELIST.indexOf(w) !== -1; }) ||
        /^(Valoraci\u00F3n|Nota|Registro|Evoluci\u00F3n|Procedimiento|Alta|Interconsulta|Anestesia|Bloqueo|Unidad|Hospital|Servicio|Plan|V\u00EDa|Riesgo|Signos|Estado|Escala|\u00CDndice|Tiempo|Monitorizaci\u00F3n|Inducci\u00F3n|Mantenimiento|Emersi\u00F3n|Balance|Diagn\u00F3stico|Cirug\u00EDa|Alergias|Ayuno|T\u00E9cnica|Dosis|Dolor|Cuidados|F\u00E1rmacos|Laboratorio|Gasometr\u00EDa|Electrocardiograma|Paciente)$/i.test(w1);
      if (isClinical) return m;
      findings.push({ tipo: "Posible nombre propio", valor: m });
      return "[NOMBRE_OCULTO]";
    });
    return { hasPII: findings.length > 0, findings: findings, sanitized: sanitized };
  }

  var PROFILES = ["mg", "a4", "oftalmo", "orl-legacy", "psiq", "urg", "geri", "anest"];
  function detect(text, profile) {
    switch (profile) {
      case "mg": case "orl-legacy": return detectA(text, "NSS / n\u00FAmero de 11 d\u00EDgitos", "correo electr\u00F3nico", false);
      case "a4": return detectA(text, "NSS", "correo", false);
      case "oftalmo": return detectA(text, "NSS / n\u00FAmero de 11 d\u00EDgitos", "correo electr\u00F3nico", true);
      case "psiq": return detectPsiq(text);
      case "geri": return detectGeri(text);
      case "urg": return detectUrg(text);
      case "anest": return redactAnest(text).findings;
    }
    throw new Error("Perfil de PII desconocido: " + profile);
  }
  /* scrub existe solo donde la app ya anonimiza hoy (urg, anest). En los demas perfiles el aviso solo detecta. */
  function scrub(text, profile) {
    if (profile === "urg") return scrubUrg(text);
    if (profile === "anest") return redactAnest(text).sanitized;
    if (PROFILES.indexOf(profile) !== -1) throw new Error("El perfil " + profile + " solo detecta; no anonimiza en la v1.0.");
    throw new Error("Perfil de PII desconocido: " + profile);
  }

  /* ------------------------------------------------ pii.prepareForAi (ra-estricto) */
  /* Anonimizado estricto comun, aprobado por el medico el 3 dic 2026 (docs/PLAN-NUCLEO.md).
     prepareForAi(input, opts): input = cadena o arreglo de cadenas (todo el texto que ira al puente).
     opts = { known: {nombre, apellidos[], folio[], fnac, telefono[], curp, extra[]}, profile: "ra-estricto" }.
     Devuelve { ok, text, redactions:[{tipo, marca, count}], blocked, blockReasons:[], warnings:[{tipo, muestra}] }.
     FALLA CERRADO: cualquier excepcion -> { ok:false, blocked:true, blockReasons:["error"], text vacio }.
     Si queda un identificador fuerte tras redactar -> blocked:true y text vacio (misma forma que el input).
     Pasos por parte de texto: 1) quita lineas Elabora / Ced. / Cedula / Unidad; 2) valores conocidos (sin
     distinguir mayusculas ni acentos); 3) identificadores fuertes -> marca; 4) nombre etiquetado -> iniciales;
     5) segunda pasada de los detectores: si algo cambia, se bloquea; 6) avisos (no bloquean).
     Regla de domicilio: desde la palabra clave (Domicilio, Calle, Av., Blvd., Calz., Priv., Cda., Col., Fracc.,
     C.P. + 5 digitos) hasta el fin del segmento: salto de linea, punto y coma, coma doble ",," o un punto seguido
     de espacio y mayuscula (no cuenta el punto de una abreviatura como Col., No., Int. ni de una inicial).
     Lista blanca de eponimos/escalas para el aviso de nombre propio: ver EPONIMOS (abajo). */
  var PROFILE_STRICT = "ra-estricto";
  var UP = "A-Z\u00C1\u00C9\u00CD\u00D3\u00DA\u00DC\u00D1";
  var LO = "a-z\u00E1\u00E9\u00ED\u00F3\u00FA\u00FC\u00F1";
  var LET = UP + LO;
  var APOS = "'\u2019";
  var SP = "[ \\t.\\-]?";
  var SPX = "[ \\t.\\-]*";
  var PRE_A = "(^|[^" + LET + "0-9])";
  var POST_A = "(?![" + LET + "0-9])";
  var PRE_N = "(^|[^0-9])";
  var T10 = "(?:\\(\\d{2,3}\\)[ \\t.\\-]?\\d{3,4}" + SP + "\\d{4}|\\d{3}" + SP + "\\d{3}" + SP + "\\d{4}|\\d{2}" + SP + "\\d{4}" + SP + "\\d{4})";
  var MES_LIST = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
  var MESES = MES_LIST.join("|") + "|setiembre";
  var MESES3 = "ene|feb|mar|mzo|abr|may|jun|jul|ago|sep|set|oct|nov|dic|jan|apr|aug|dec";
  var D_TEXT = "\\d{1,2}[ \\t]+de[ \\t]+(?:" + MESES + ")(?:[ \\t]+(?:de|del)[ \\t]+\\d{2,4})?";
  var D_ABBR = "\\d{1,2}[ \\t.\\-/]*(?:de[ \\t]+)?(?:" + MESES3 + ")[a-z]*\\.?[ \\t.\\-/]*(?:(?:de|del)[ \\t]+)?\\d{2,4}";
  var D_ISO = "\\d{4}[ \\t]*[/.\\-][ \\t]*\\d{1,2}[ \\t]*[/.\\-][ \\t]*\\d{1,2}";
  var D_DMY = "\\d{1,2}[ \\t]*[/.\\-][ \\t]*\\d{1,2}[ \\t]*[/.\\-][ \\t]*\\d{2,4}";
  var FN_LABEL = "(?:fecha[ \\t]+de[ \\t]+nacimiento|f\\.?[ \\t]*de[ \\t]*nac|f\\.?[ \\t]*nac(?:imiento)?|fnac|f\\.[ \\t]?n|fn|fdn|dob|nacimiento|nac|nacid[oa](?:[ \\t]+el)?)";
  var EXP_LABEL = "(?:no\\.?[ \\t]*exp(?:ediente)?|cama[ \\t\\-]*exp(?:ediente)?|expediente|exp|folio|registro|reg|afiliaci(?:\\u00F3|o)n|p(?:\\u00F3|o)liza)";
  var EXP_MID = "([ \\t]*[.:#\\-]?[ \\t]*(?:(?:no|n(?:\\u00FA|u)m(?:ero)?)\\.?[ \\t]*[.:#\\-]?[ \\t]*|#[ \\t]*)?)";
  /* Lineas que nunca viajan: Elabora/Elaboro, Ced./Ced:/Cedula y "Unidad ...:" (solo con dos puntos). La palabra-limite de JS no sirve tras una letra con acento: se usa (?![letras]). */
  var DROP_STRICT = /^[ \t]*(?:elabora(?![A-Za-z0-9\u00C0-\u00FF])|elabor[o\u00F3](?![A-Za-z0-9\u00C0-\u00FF])|c[e\u00E9]d(?:ula)?(?![A-Za-z0-9\u00C0-\u00FF])|unidad(?![A-Za-z0-9\u00C0-\u00FF])[^:\n]*:)/i;
  var PARTICLES = { "de": 1, "del": 1, "la": 1, "las": 1, "los": 1, "y": 1, "e": 1 };
  var TITLES = { "dr": 1, "dra": 1, "lic": 1, "ing": 1, "mtro": 1, "mtra": 1, "prof": 1, "sr": 1, "sra": 1, "srita": 1, "c": 1 };
  /* Palabras con mayuscula que NO son el inicio de un nombre tras una etiqueta (Paciente Masculino de 40 anos). */
  var NOT_NAME = ("masculino femenino masculina femenina hombre mujer con sin que refiere presenta cursa acude ingresa estable grave delicado " +
    "adulto adulta nino nina lactante escolar preescolar adolescente anciano anciana finado finada fallecido fallecida hipertenso hipertensa " +
    "diabetico diabetica diabetes hipertension cardiopata sano sana vivo viva tiene padece cuenta nacio nacido nacida menor mayor " +
    "se es en el un una al por para como sobre bajo durante ya no si ni " +
    "fn fnac fdn dob tel cel exp folio reg curp rfc nss ine edad sexo dx cama cuarto fecha ingreso alta domicilio telefono correo " +
    "sr sra srita dr dra lic ing paciente pte nombre familiar madre padre tutor responsable esposo esposa hijo hija " +
    /* siglas clinicas que nunca son nombre */
    "dm has hta iam evc vih epoc erc irc rh ca cancer vdrl tb les ar icc fa tep tvp saos vo iv im sc " +
    /* palabras clinicas frecuentes (tambien en MAYUSCULAS) y signos vitales que nunca son nombre */
    "hemodinamicamente postoperado postoperada tolera consciente orientado orientada afebril febril alerta cooperador cooperadora " +
    "neurologicamente integro integra ventilando respirando dieta ayuno oral evolucion historia nota signos exploracion antecedentes motivo diagnostico plan " +
    /* Px = pronostico en notas mexicanas; padecimientos tras etiqueta familiar */
    "reservado bueno malo favorable desfavorable ligado regular insuficiencia renal cronica artritis reumatoide cardiopatia isquemica enfermedad lupus cirrosis obesidad asma epilepsia hipotiroidismo hipertiroidismo neoplasia tumor leucemia linfoma infarto alcoholismo tabaquismo demencia depresion niega primigesta finado finada vivo viva sano sana " +
    "ta fc fr tc tam pam gcs ekg ecg rx tac rm usg uci temp peso talla imc direccion dir contacto celular movil whatsapp nss").split(" ");
  /* Eponimos, escalas, signos, enfermedades y palabras de encabezado que NO avisan como nombre propio. */
  var EPONIMOS = ("glasgow murphy mallampati apgar wells centor blumberg mcburney rovsing babinski kernig brudzinski romberg lasegue phalen tinel " +
    "homans cushing addison graves hashimoto parkinson alzheimer crohn guillain barre child pugh ranson apache killip forrester nyha tanner " +
    "silverman downes capurro ballard aldrete bromage cormack lehane patil apfel caprini charcot horner raynaud cheyne stokes kussmaul chvostek " +
    "trousseau argyll robertson wernicke korsakoff down turner klinefelter marfan ehlers danlos behcet sjogren reiter wilson meniere bell " +
    "parinaud snellen schirmer goldmann ishihara amsler weber rinne dix hallpike epley valsalva trendelenburg apley lachman thompson adson " +
    "allen finkelstein spurling lhermitte hoffmann chaddock oppenheim gordon courvoisier cullen grey psoas mcmurray ortolani barlow galeazzi " +
    "thomas kehr hamman duke mannheim sofa qsofa curb bishop ferriman gallway whitacre tuohy lee winter sengstaken blakemore " +
    "hospital general mexico unidad servicio nota medica clinica historia evolucion plan diagnostico tratamiento signos vitales exploracion " +
    "fisica laboratorio gabinete interconsulta ingreso egreso alta pronostico antecedentes padecimiento actual resumen indicaciones " +
    "paciente secretaria salud instituto mexicano seguro social estados unidos america norte sur este oeste " +
    "ciudad guanajuato uriangato leon celaya irapuato queretaro jalisco morelia michoacan " +
    "lunes martes miercoles jueves viernes sabado domingo enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre " +
    "sistema nervioso central cardiovascular respiratorio digestivo urinario endocrino musculo esqueletico piel faneras cabeza cuello torax abdomen " +
    "cuidados intensivos terapia intensiva urgencias pediatria ginecologia medicina interna cirugia traumatologia ortopedia oftalmologia " +
    "extremidades neurologico sindrome enfermedad escala indice prueba test criterios clasificacion estadio grado fase tipo clase").split(" ");
  var ABBR_DOT = { "no": 1, "num": 1, "int": 1, "ext": 1, "mz": 1, "lt": 1, "esq": 1, "depto": 1, "dpto": 1, "edif": 1, "piso": 1, "av": 1, "blvd": 1,
    "calz": 1, "priv": 1, "cda": 1, "col": 1, "fracc": 1, "cp": 1, "sn": 1, "apdo": 1, "km": 1, "dr": 1, "dra": 1, "sr": 1, "sra": 1, "lic": 1, "ing": 1 };
  var FOLD_SETS = ["a\u00E1\u00E0\u00E4\u00E2\u00E3\u00E5", "e\u00E9\u00E8\u00EB\u00EA", "i\u00ED\u00EC\u00EF\u00EE", "o\u00F3\u00F2\u00F6\u00F4\u00F5", "u\u00FA\u00F9\u00FC\u00FB", "n\u00F1", "c\u00E7"];
  var FOLD_MAP = (function () {
    var m = {}, i, j;
    for (i = 0; i < FOLD_SETS.length; i++) { for (j = 1; j < FOLD_SETS[i].length; j++) m[FOLD_SETS[i].charAt(j)] = FOLD_SETS[i].charAt(0); }
    return m;
  })();
  function hasOwn(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function setOf(arr) { var o = {}, i; for (i = 0; i < arr.length; i++) o[arr[i]] = 1; return o; }
  var NOT_NAME_SET = setOf(NOT_NAME);
  /* Palabras comunes que tambien pueden ser nombre o apellido de la ficha: una palabra sola de la ficha que sea comun solo
     se cambia si va con mayuscula inicial Y justo tras una etiqueta; si no, solo avisa. "leon" NO esta (es apellido real). */
  var COMMON_SET = setOf(("enero febrero marzo abril mayo junio julio agosto septiembre setiembre octubre noviembre diciembre " +
    "lunes martes miercoles jueves viernes sabado domingo " +
    "cabeza cara cuello torax pecho espalda abdomen cadera mano pie brazo pierna ojo oido nariz boca lengua piel hueso musculo pulmon corazon higado rinon cuerpo mama " +
    "eva ana ada asa rojo blanco negro verde azul amarillo rosa clara claro moreno gris naranja morado cafe " +
    "campos cortes dolores luz delgado bueno franco iris").split(" "));
  var DOM_CLIN_SET = setOf("cervical lumbar dorsal toracica toracico vertebral total ldl hdl".split(" "));
  /* Palabras que se admiten entre "Exp./Folio/Registro/Afiliacion" y el numero (ademas de siglas de 2-4 mayusculas no clinicas). */
  var EXP_WORD_SET = setOf("clinico hospitalario de del ingreso atencion registro imss issste sinba hgz hgr umf".split(" "));
  var CLIN_SIGLAS = setOf("ta fc fr tc tam pam gcs dm has hta iam evc vih epoc erc irc rh ca vdrl tb les ar icc fa tep tvp saos vo iv im sc ekg ecg rx tac rm usg uci spo cr hb leu plt na imc eva nyha asa ada ana".split(" "));
  var EPONIMOS_SET = setOf(EPONIMOS);
  /* Misma longitud que el original: cada caracter se pliega a uno solo (minuscula y sin acento). */
  function foldChar(c) {
    var l = c.toLowerCase();
    if (l.length !== 1) l = c;
    return hasOwn(FOLD_MAP, l) ? FOLD_MAP[l] : l;
  }
  function foldStr(s) {
    var o = [], i;
    for (i = 0; i < s.length; i++) o.push(foldChar(s.charAt(i)));
    return o.join("");
  }
  function nfc(s) {
    if (typeof s.normalize === "function") { return s.normalize("NFC"); }
    return s.replace(/[\u0300-\u036F]/g, ""); /* sin normalize: se quitan las marcas combinadas */
  }
  function rx(src, flags) { return new RegExp(src, flags); }
  function newState() { return { list: [], idx: {}, warn: [] }; }
  function bump(st, tipo, marca, n) {
    var k = tipo + "|" + marca;
    if (!hasOwn(st.idx, k)) { st.idx[k] = st.list.length; st.list.push({ tipo: tipo, marca: marca, count: 0 }); }
    st.list[st.idx[k]].count += (n === undefined ? 1 : n);
  }
  function total(st) { var i, t = 0; for (i = 0; i < st.list.length; i++) t += st.list[i].count; return t; }
  function toArr(x) {
    var out = [], i, v;
    if (x === null || x === undefined) return out;
    if (!Array.isArray(x)) x = [x];
    for (i = 0; i < x.length; i++) { v = x[i]; if (v === null || v === undefined) continue; v = String(v).replace(/^\s+|\s+$/g, ""); if (v) out.push(v); }
    return out;
  }
  function wordsOf(s) { return String(s).split(/[\s,;]+/).map(function (w) { return w.replace(/^[^A-Za-z0-9\u00C0-\u00FF]+|[^A-Za-z0-9\u00C0-\u00FF]+$/g, ""); }).filter(function (w) { return !!w; }); }
  function isParticle(w) { return hasOwn(PARTICLES, foldStr(w)); }
  function initialsOf(words) {
    var out = [], i, j, parts;
    for (i = 0; i < words.length; i++) {
      if (isParticle(words[i])) continue;
      parts = words[i].split("-");
      for (j = 0; j < parts.length; j++) { if (parts[j]) out.push(parts[j].charAt(0).toUpperCase() + "."); }
    }
    return out.join("");
  }
  function escRx(s) { return s.replace(/[.*+?^${}()|[\]\\\/]/g, "\\$&"); }

  /* ---- valores conocidos ---- */
  /* Nombre completo y pares nombre + apellido (contiguos) SIEMPRE pasan a iniciales. Una palabra sola (un nombre o un
     apellido de la ficha) solo pasa a iniciales si en el original empieza con mayuscula Y no es una palabra comun
     (COMMON_WORDS: meses, dias, anatomia, escalas, colores, campos, cortes, dolores, luz, rosa, clara, blanco, delgado...);
     si es comun solo se cambia cuando va justo despues de una etiqueta (Sr., Sra., Dr., Paciente:, Nombre:...).
     Lo que no se cambia genera el aviso "posible nombre conocido" (no bloquea). */
  function buildKnown(k) {
    k = k || {};
    var K = { nameTokens: [], initials: "", folios: [], shortFolios: [], phones: [], curps: [], fnacs: [], extras: [] };
    var nombre = toArr(k.nombre), apellidos = toArr(k.apellidos), all = [], seen = {}, i, j, w, nw = [], ap = [], a;
    var raw = nombre.concat(apellidos);
    for (i = 0; i < raw.length; i++) all = all.concat(wordsOf(raw[i]));
    K.initials = initialsOf(all);
    for (i = 0; i < nombre.length; i++) nw = nw.concat(wordsOf(nombre[i]));
    for (i = 0; i < apellidos.length; i++) { a = wordsOf(apellidos[i]).join(" "); if (a) ap.push(a); }
    function addTok(tok) {
      var f = foldStr(tok.replace(/\s+/g, " ").replace(/^\s+|\s+$/g, ""));
      if (f.replace(/[^a-z]/g, "").length < 3 || hasOwn(seen, f) || hasOwn(PARTICLES, f)) return;
      seen[f] = 1; K.nameTokens.push(f);
    }
    if (K.initials) {
      if (all.length > 1) addTok(all.join(" "));
      for (i = 0; i < raw.length; i++) { if (wordsOf(raw[i]).length > 1) addTok(wordsOf(raw[i]).join(" ")); }
      if (apellidos.length > 1) addTok(wordsOf(apellidos.join(" ")).join(" "));
      for (i = 0; i < nw.length; i++) {
        if (isParticle(nw[i])) continue;
        for (j = 0; j < ap.length; j++) { addTok(nw[i] + " " + ap[j]); addTok(ap[j] + " " + nw[i]); }
      }
      for (i = 0; i + 1 < ap.length; i++) addTok(ap[i] + " " + ap[i + 1]);
      for (i = 0; i + 1 < nw.length; i++) { if (!isParticle(nw[i]) && !isParticle(nw[i + 1])) addTok(nw[i] + " " + nw[i + 1]); }
      for (i = 0; i < all.length; i++) { w = all[i]; if (!isParticle(w)) addTok(w); }
      K.nameTokens.sort(function (x, y) { return y.length - x.length; });
    }
    /* folio de 5 o mas caracteres y no solo numerico: se busca en todo el texto; si no, solo tras etiqueta o en "Identificacion:" */
    toArr(k.folio).forEach(function (f) { if (f.length >= 5 && !/^\d+$/.test(f)) K.folios.push(f); else K.shortFolios.push(f); });
    toArr(k.telefono).forEach(function (p) { var d = p.replace(/\D/g, ""); if (d.length >= 7) K.phones.push(d); });
    toArr(k.curp).forEach(function (c) { var d = c.replace(/[\s.\-]+/g, ""); if (d.length >= 10) K.curps.push(d); });
    toArr(k.fnac).forEach(function (f) { K.fnacs.push(f); });
    toArr(k.extra).forEach(function (x) { if (x.length >= 3) K.extras.push(x); });
    return K;
  }
  /* Busca tok (ya plegado) en el texto plegado y reemplaza en el original (misma longitud => mismos indices). */
  function replaceFolded(text, tok, repl, st, tipo, marca, collapse) {
    var f = foldStr(text);
    var re = rx("(^|[^a-z0-9])(" + escRx(tok).replace(/ /g, "\\s+") + ")(?![a-z0-9])", "g");
    var m, ranges = [], out = "", pos = 0, i;
    while ((m = re.exec(f)) !== null) { ranges.push([m.index + m[1].length, m.index + m[1].length + m[2].length]); }
    if (!ranges.length) return text;
    for (i = 0; i < ranges.length; i++) { out += text.slice(pos, ranges[i][0]) + repl; pos = ranges[i][1]; }
    out += text.slice(pos);
    bump(st, tipo, marca, ranges.length);
    if (collapse) out = out.replace(rx("(" + escRx(repl) + ")(?:[ \\t,]+" + escRx(repl) + ")+", "g"), "$1");
    return out;
  }
  var NAME_CTX_RE = /(?:^|[^a-z])(?:sr|sra|srita|dr|dra|lic|ing|c|paciente|pte|nombre|familiar|madre|padre|tutor|responsable|esposo|esposa|hijo|hija)\.?[ \t]*:?[ \t]*$/;
  /* Como replaceFolded para un nombre conocido: ver la regla en buildKnown. */
  function replaceKnownName(text, tok, repl, st) {
    var f = foldStr(text), multi = tok.indexOf(" ") !== -1;
    var re = rx("(^|[^a-z0-9])(" + escRx(tok).replace(/ /g, "\\s+") + ")(?![a-z0-9])", "g");
    var m, ranges = [], out = "", pos = 0, i, a, b, orig;
    while ((m = re.exec(f)) !== null) {
      a = m.index + m[1].length; b = a + m[2].length; orig = text.slice(a, b);
      if (multi || (isUpperStart(orig) && (!hasOwn(COMMON_SET, tok) || NAME_CTX_RE.test(f.slice(Math.max(0, a - 24), a))))) ranges.push([a, b]);
      else st.warn.push({ tipo: "posible nombre conocido", muestra: orig });
    }
    if (!ranges.length) return text;
    for (i = 0; i < ranges.length; i++) { out += text.slice(pos, ranges[i][0]) + repl; pos = ranges[i][1]; }
    out += text.slice(pos);
    bump(st, "nombre", "iniciales", ranges.length);
    return out.replace(rx("(" + escRx(repl) + ")(?:[ \\t,]+" + escRx(repl) + ")+", "g"), "$1");
  }
  function flexDigits(d) { var o = [], i; for (i = 0; i < d.length; i++) o.push(d.charAt(i)); return o.join("[ \\t.\\-()]*"); }
  function dateVariants(f) {
    var m, v = [];
    function add(d1, m1, y1) {
      var ys = String(y1), y2 = ys.length === 4 ? "(?:" + ys + "|" + ys.slice(2) + ")" : ys;
      var D = "0?" + String(Number(d1)), M = "0?" + String(Number(m1)), mm = MES_LIST[Number(m1) - 1];
      v.push(D + "[ \\t]*[/.\\-][ \\t]*" + M + "[ \\t]*[/.\\-][ \\t]*" + y2);
      if (ys.length === 4) v.push(ys + "[ \\t]*[/.\\-][ \\t]*" + M + "[ \\t]*[/.\\-][ \\t]*" + D);
      if (mm && ys.length === 4) {
        v.push(D + "[ \\t]+de[ \\t]+" + mm + "[ \\t]+(?:de|del)[ \\t]+" + ys);
        v.push(D + "[ \\t.\\-/]*(?:de[ \\t]+)?(?:" + mm.slice(0, 3) + (mm === "marzo" ? "|mzo" : "") + ")[a-z]*\\.?[ \\t.\\-/]*(?:(?:de|del)[ \\t]+)?" + y2);
      }
    }
    if ((m = /(\d{4})\s*[\/.\-]\s*(\d{1,2})\s*[\/.\-]\s*(\d{1,2})/.exec(f))) { add(m[3], m[2], m[1]); }
    else if ((m = /(\d{1,2})\s*[\/.\-]\s*(\d{1,2})\s*[\/.\-]\s*(\d{2,4})/.exec(f))) {
      add(m[1], m[2], m[3]);
      if (Number(m[1]) <= 12 && Number(m[2]) <= 12) add(m[2], m[1], m[3]);
    }
    return v;
  }
  function redactKnown(s, K, st) {
    var i, re;
    for (i = 0; i < K.nameTokens.length; i++) s = replaceKnownName(s, K.nameTokens[i], K.initials, st);
    for (i = 0; i < K.folios.length; i++) s = replaceFolded(s, foldStr(K.folios[i]), "[EXP]", st, "expediente", "[EXP]", false);
    K.shortFolios.forEach(function (sf) {
      var toks = findExpTokens(s), ranges = [], q, lsf = foldStr(sf);
      for (q = 0; q < toks.length; q++) { if (foldStr(toks[q].tok) === lsf) ranges.push({ a: toks[q].a, b: toks[q].a + toks[q].tok.length }); }
      if (ranges.length) { s = replaceRanges(s, ranges, "[EXP]"); bump(st, "expediente", "[EXP]", ranges.length); }
      s = s.split("\n").map(function (l) {
        if (!/^\s*Identificaci(?:\u00F3|o)n:/i.test(l)) return l;
        return l.split(" | ").map(function (seg, n) {
          if (n > 0 && seg.replace(/^\s+|\s+$/g, "").toLowerCase() === sf.toLowerCase()) { bump(st, "expediente", "[EXP]", 1); return "[EXP]"; }
          return seg;
        }).join(" | ");
      }).join("\n");
    });
    for (i = 0; i < K.phones.length; i++) {
      re = rx(PRE_N + "(" + flexDigits(K.phones[i]) + ")(?!\\d)", "g");
      s = s.replace(re, function (m, pre) { bump(st, "telefono", "[TEL]", 1); return pre + "[TEL]"; });
    }
    for (i = 0; i < K.curps.length; i++) {
      re = rx(PRE_A + "(" + K.curps[i].split("").map(escRx).join(SPX) + ")" + POST_A, "gi");
      s = s.replace(re, function (m, pre) { bump(st, "curp", "[CURP]", 1); return pre + "[CURP]"; });
    }
    for (i = 0; i < K.fnacs.length; i++) {
      dateVariants(K.fnacs[i]).forEach(function (v) {
        s = s.replace(rx(PRE_N + "(" + v + ")(?![0-9])", "gi"), function (m, pre) { bump(st, "fnac", "[FNAC]", 1); return pre + "[FNAC]"; });
      });
    }
    for (i = 0; i < K.extras.length; i++) s = replaceFolded(s, foldStr(K.extras[i]), "[DATO]", st, "dato", "[DATO]", false);
    return s;
  }


  /* ---- domicilio ---- */
  function domicilioEnd(s, from) {
    var i, ch, j, w, mm;
    for (i = from; i < s.length; i++) {
      ch = s.charAt(i);
      if (ch === "\n" || ch === ";") return i;
      if (ch === "," && s.charAt(i + 1) === ",") return i;
      if (ch === ".") {
        j = i + 1;
        while (s.charAt(j) === " " || s.charAt(j) === "\t") j++;
        if (j === s.length) return i;
        if (j > i + 1 && rx("[" + UP + "]").test(s.charAt(j))) {
          mm = /([A-Za-z\u00C0-\u00FF]+)$/.exec(s.slice(from, i));
          if (!mm) return i;
          w = foldStr(mm[1]);
          if (w.length > 1 && !hasOwn(ABBR_DOT, w)) return i;
        }
      }
    }
    return s.length;
  }
  var DOM_RE_SRC = PRE_A + "(domicilio|direcci(?:\\u00F3|o)n|dir\\.|calle|avenida|boulevard|calzada|privada|cerrada|colonia|fraccionamiento|av\\.|blvd\\.?|calz\\.|priv\\.|cda\\.|col\\.|fracc\\.|c\\.[ \\t]?p\\.[ \\t]?\\d{5}|cp\\.?[ \\t]*\\d{5})";
  /* Lo que sigue es una palabra con mayuscula inicial que no es de la lista clinica (Col. total, Col. LDL). */
  function capNonClin(after) {
    var m = rx("^[ \\t]*([" + UP + "][" + LET + "]*)").exec(after);
    return !!m && !hasOwn(DOM_CLIN_SET, foldStr(m[1]));
  }
  /* Contexto de domicilio ya presente en la misma linea (Domicilio, Direccion, Calle con numero). */
  function hasDomCtx(s, start) {
    var line = s.slice(Math.max(s.lastIndexOf("\n", start - 1) + 1, start - 200), start);
    return /(domicilio|direcci(?:\u00F3|o)n|dir\.|calle[ \t]+[^,;\n]*\d)/i.test(line);
  }
  function redactDomicilio(s, st) {
    var re = rx(DOM_RE_SRC, "gi"), out = "", pos = 0, m, kw, start, kwEnd, after, ok, end;
    while ((m = re.exec(s)) !== null) {
      kw = m[2]; start = m.index + m[1].length; kwEnd = start + kw.length; after = s.slice(kwEnd);
      kw = kw.toLowerCase();
      if (/^(calle|avenida|boulevard|calzada|privada|cerrada|fraccionamiento)$/.test(kw)) ok = rx("^[ \\t]+[" + UP + "0-9]").test(after);
      else if (kw === "colonia") ok = /^[ \t]+/.test(after) && (capNonClin(after) || (hasDomCtx(s, start) && rx("^[ \\t]+[" + LET + "]").test(after))); /* colonia + digito: nunca */
      else if (kw === "domicilio") ok = !rx("^[" + LET + "]").test(after) && !(s.charAt(start - 1) === "[" && s.charAt(kwEnd) === "]"); /* no confundir con la marca [DOMICILIO] */
      else if (kw.indexOf("direcci") === 0) ok = /^[ \t]*:/.test(after);
      else if (kw === "dir.") ok = /^[ \t]*:/.test(after) || rx("^[ \\t]*[" + UP + "0-9]").test(after);
      else if (/^(av\.|blvd\.?|calz\.|priv\.|cda\.)$/.test(kw)) ok = capNonClin(after) || (hasDomCtx(s, start) && rx("^[ \\t]*[" + LET + "0-9]").test(after)) || rx("^[ \\t]*\\d+[ \\t]+de[ \\t]+[" + UP + "]").test(after);
      else if (/^(col\.|fracc\.)$/.test(kw)) ok = capNonClin(after) || (hasDomCtx(s, start) && rx("^[ \\t]*[" + LET + "]").test(after));
      else ok = true;
      if (!ok) { re.lastIndex = kwEnd; continue; }
      end = domicilioEnd(s, kwEnd);
      out += s.slice(pos, start) + "[DOMICILIO]"; pos = end; re.lastIndex = end;
      bump(st, "domicilio", "[DOMICILIO]", 1);
    }
    return out + s.slice(pos);
  }

  /* ---- nombre etiquetado -> iniciales ---- */
  /* Etiquetas: paciente, pte., pcte., pac., px, derechohabiente, usuario/a, nombre(s), nombre completo, nombre y apellidos,
     RN hijo/a de, Sr./Sra./Srita./C., familiares (familiar, madre, padre, tutor, responsable, esposo/a, hijo/a) y las
     abreviaturas Ma. Fco. Fca. Gpe. (que ya son parte del nombre). */
  var NAME_LABEL_SRC = PRE_A + "(rn[ \\t]+hij[oa][ \\t]+de|paciente|pte\\.?|pcte\\.?|pac\\.|derechohabiente|usuari[oa]|nombre(?:\\(s\\))?(?:[ \\t]+completo|[ \\t]+y[ \\t]+apellidos)?|srita\\.?|sra\\.?|sr\\.?|c\\.|familiar|madre|padre|tutor|responsable|esposo|esposa|hijo|hija|ma\\.|fco\\.|fca\\.|gpe\\.)([ \\t]*:[ \\t]*(?:\\r?\\n[ \\t]*)?|[ \\t]+|)";
  var FAMILY_LAB = setOf(["familiar", "madre", "padre", "tutor", "responsable", "esposo", "esposa", "hijo", "hija", "rn hijo de", "rn hija de"]);
  var TITLE_LAB = setOf(["sr", "sr.", "sra", "sra.", "srita", "srita.", "c."]);
  var GLUE_LAB = setOf(["pte.", "pcte.", "pac.", "sr.", "sra.", "srita."]);
  var ABBR_LAB = setOf(["ma.", "fco.", "fca.", "gpe."]);
  var ABBR4 = setOf(["alej", "guad", "fran", "rafa", "migu", "enri"]);
  function isUpperStart(w) { return rx("^[" + UP + "]").test(w); }
  function isAllCaps(w) { return w.length >= 2 && w === w.toUpperCase() && w !== w.toLowerCase(); }
  /* Lee un nombre desde pos: palabras con mayuscula (o TODO MAYUSCULAS solo si allowCaps), con particulas, guion, u dieresis,
     iniciales ("J. Perez") y abreviaturas "Ma." "Fco." "Gpe." (mayuscula + hasta 3 minusculas + punto + espacio).
     Una palabra seguida de un digito (DM2) nunca es nombre. */
  function parseName(s, pos, allowCaps) {
    var words = [], lastEnd = pos, p = pos, guard = 0, m, w, fw, rest, titleStart = pos, sp, nx;
    var wordRe = rx("^[" + LET + "][" + LET + APOS + "\\-]*");
    var abbrRe = rx("^[" + UP + "][" + LO + "]{0,3}$");
    while (guard++ < 12) { /* titulos: Dr. Dra. Lic. ... se respetan y no se tocan */
      rest = s.slice(p); m = wordRe.exec(rest);
      if (!m || !hasOwn(TITLES, foldStr(m[0])) || rest.charAt(m[0].length) !== ".") break;
      p += m[0].length + 1; sp = /^[ \t]+/.exec(s.slice(p)); if (sp) p += sp[0].length;
      titleStart = p; lastEnd = p;
    }
    guard = 0;
    while (guard++ < 10) {
      rest = s.slice(p); m = wordRe.exec(rest);
      if (!m) break;
      w = m[0]; fw = foldStr(w); nx = rest.charAt(w.length);
      if (words.length > 0 && hasOwn(PARTICLES, fw)) { p += w.length; }
      else if (/[0-9]/.test(nx)) break;
      else if (w.length === 1 && isUpperStart(w) && nx === "." && /^[ \t]/.test(rest.charAt(2))) { words.push(w); p += 2; lastEnd = p; }
      else if (w.length >= 2 && w.length <= 4 && nx === "." && /^[ \t]/.test(rest.charAt(w.length + 1)) && abbrRe.test(w) && !hasOwn(NOT_NAME_SET, fw) && (w.length < 4 || hasOwn(ABBR4, fw))) { words.push(w); p += w.length + 1; lastEnd = p; }
      else if (w.length >= 2 && isUpperStart(w) && !hasOwn(NOT_NAME_SET, fw) && (allowCaps || !isAllCaps(w))) { words.push(w); p += w.length; lastEnd = p; }
      else break;
      sp = /^[ \t]+/.exec(s.slice(p));
      if (!sp) break;
      p += sp[0].length;
    }
    return { words: words, start: titleStart, end: lastEnd };
  }
  function redactNombres(s, st) {
    var re = rx(NAME_LABEL_SRC, "gi"), out = "", pos = 0, m, lab, sep, start, afterLab, ll, abbr, colon, glued, allowCaps, r, minW;
    while ((m = re.exec(s)) !== null) {
      lab = m[2]; sep = m[3]; start = m.index + m[1].length; afterLab = start + lab.length + sep.length;
      ll = foldStr(lab).replace(/\s+/g, " ");
      abbr = hasOwn(ABBR_LAB, ll);
      if (ll === "c." && (lab !== "C." || s.charAt(start - 1) === "." || sep.indexOf(":") !== -1)) { re.lastIndex = afterLab; continue; } /* R.F.C.: J.C.M. no son la etiqueta C. */
      glued = sep === "";
      /* etiqueta pegada al nombre (Pte.Juan): solo Pte. Pcte. Pac. Sr. Sra. Srita. y si sigue Mayuscula+minuscula (no iniciales J.P.L.) */
      if (glued && !abbr && (!hasOwn(GLUE_LAB, ll) || !rx("^[" + UP + "][" + LO + "]").test(s.slice(afterLab, afterLab + 2)))) { re.lastIndex = afterLab; continue; }
      colon = sep.indexOf(":") !== -1;
      allowCaps = colon || glued || hasOwn(TITLE_LAB, ll);
      r = parseName(s, abbr ? start : afterLab, allowCaps);
      /* 1 palabra basta con ":" (o etiqueta pegada); con solo espacio, salto de linea o etiqueta familiar se exigen 2 */
      minW = abbr || hasOwn(FAMILY_LAB, ll) || sep.indexOf("\n") !== -1 ? 2 : ((colon || glued) ? 1 : 2);
      if (r.words.length < minW) { re.lastIndex = abbr ? start + lab.length : afterLab; continue; }
      out += s.slice(pos, r.start) + initialsOf(r.words); pos = r.end; re.lastIndex = r.end;
      bump(st, "nombre", "iniciales", 1);
    }
    return out + s.slice(pos);
  }

  /* ---- expediente, folio, afiliacion: etiqueta + palabras permitidas + identificador ---- */
  var EXP_LAB_RE = PRE_A + "(" + EXP_LABEL + ")(?![" + LET + "])";
  var EXP_MID_A = rx("^" + EXP_MID, "i");
  function replaceRanges(s, ranges, repl) {
    var out = "", pos = 0, i;
    for (i = 0; i < ranges.length; i++) { out += s.slice(pos, ranges[i].a) + repl; pos = ranges[i].b; }
    return out + s.slice(pos);
  }
  /* Devuelve [{a, b, tok, words}]: a..b es el identificador (con sus grupos de digitos separados por espacio). Entre la
     etiqueta y el identificador solo se admiten hasta 5 palabras de EXP_WORDS o siglas de 2-4 mayusculas (no clinicas). */
  function findExpTokens(s) {
    var re = rx(EXP_LAB_RE, "gi"), out = [], m, p, guard, mid, rest, tm, tok, wm, w, fw, words, isAfil, b, g, minG;
    while ((m = re.exec(s)) !== null) {
      p = m.index + m[1].length + m[2].length; words = false; guard = 0;
      fw = foldStr(m[2]);
      isAfil = fw.indexOf("afiliaci") === 0 || fw.indexOf("poliza") === 0;
      while (guard++ < 5) {
        mid = EXP_MID_A.exec(s.slice(p)); p += mid[0].length; rest = s.slice(p);
        tm = /^[A-Za-z0-9][A-Za-z0-9_\-]*/.exec(rest);
        if (tm && /\d/.test(tm[0]) && !rx("^[" + LET + "0-9]").test(rest.charAt(tm[0].length))) {
          tok = tm[0]; b = p + tok.length;
          if (/^\d+$/.test(tok)) {
            minG = isAfil ? 3 : 4;
            while ((g = rx("^[ \\t]\\d{" + minG + ",}(?![0-9])").exec(s.slice(b)))) b += g[0].length;
          }
          out.push({ a: p, b: b, tok: tok, words: words });
          re.lastIndex = b;
          break;
        }
        wm = rx("^[" + LET + "]+").exec(rest);
        if (!wm) break;
        w = wm[0]; fw = foldStr(w);
        if (hasOwn(EXP_WORD_SET, fw) || (/^[A-Z]{2,4}$/.test(w) && !hasOwn(CLIN_SIGLAS, fw))) { p += w.length; words = true; } else break;
      }
    }
    return out;
  }
  /* Indice justo despues del n-esimo digito de blob; -1 si hay menos de n o si el siguiente caracter es otro digito. */
  function cutDigits(blob, n) {
    var i, c = 0;
    for (i = 0; i < blob.length; i++) {
      if (/[0-9]/.test(blob.charAt(i))) { c++; if (c === n) return /[0-9]/.test(blob.charAt(i + 1)) ? -1 : i + 1; }
    }
    return -1;
  }

  /* ---- identificadores fuertes ---- */
  var NSS_LAB = "(?:nss|n\\.[ \\t]?s\\.[ \\t]?s\\.?|seguro[ \\t]+social|seguridad[ \\t]+social)";
  var PH_LAB = "(?:tel(?:\\u00E9|e)fono|tel|celular|cel|whats(?:app)?|m(?:\\u00F3|o)vil|contacto|avisar[ \\t]+a)";
  var RFC_BODY = "(?:[A-Za-z&\\u00D1\\u00F1]{4}" + SPX + "\\d{6}(?:" + SPX + "[A-Za-z0-9]{3})?|[A-Za-z&\\u00D1\\u00F1]{3}" + SPX + "\\d{6}" + SPX + "[A-Za-z0-9]{3})";
  function redactStrong(s, st) {
    var toks, ranges, i, t;
    s = redactNombres(s, st);
    s = redactDomicilio(s, st);
    s = s.replace(rx("(^|[^A-Za-z0-9._%+\\-])([A-Za-z0-9._%+\\-]+)(?:@|[ \\t]+arroba[ \\t]+)([A-Za-z0-9\\-]+(?:\\.[A-Za-z0-9\\-]+)*\\.[A-Za-z]{2,})", "gi"), function (x, pre) { bump(st, "correo", "[CORREO]", 1); return pre + "[CORREO]"; }); /* ancla a la izquierda: sin ella es cuadratico */
    s = s.replace(rx(PRE_A + "([A-Za-z]{6}\\d{8}[HMhm]\\d{3})" + POST_A, "g"), function (x, pre) { bump(st, "ine", "[INE]", 1); return pre + "[INE]"; });
    s = s.replace(rx(PRE_A + "([A-Za-z]{4}" + SPX + "\\d{6}" + SPX + "[HMhm]" + SPX + "[A-Za-z]{5}" + SPX + "[A-Za-z0-9]" + SPX + "\\d)" + POST_A, "g"), function (x, pre) { bump(st, "curp", "[CURP]", 1); return pre + "[CURP]"; });
    /* RFC con etiqueta: admite guiones, puntos y espacios entre bloques (13, 12 y 10 caracteres) */
    s = s.replace(rx(PRE_A + "(r\\.?[ \\t]?f\\.?[ \\t]?c\\.?)(?![" + LET + "0-9])([ \\t.:#\\-]*)(" + RFC_BODY + ")" + POST_A, "gi"), function (x, pre, lab, sep) { bump(st, "rfc", "[RFC]", 1); return pre + lab + sep + "[RFC]"; });
    s = s.replace(rx("(^|[^" + LET + "0-9&])([A-Za-z&\\u00D1\\u00F1]{4}\\d{6}(?:[A-Za-z0-9]{3})?|[A-Za-z&\\u00D1\\u00F1]{3}\\d{6}[A-Za-z0-9]{3})" + POST_A, "g"), function (x, pre) { bump(st, "rfc", "[RFC]", 1); return pre + "[RFC]"; });
    s = s.replace(rx(PRE_N + "(\\+?[ \\t]?52[ \\t.\\-]?(?:1[ \\t.\\-]?)?|04[45][ \\t.\\-]?)(" + T10 + ")(?!\\d)", "g"), function (x, pre) { bump(st, "telefono", "[TEL]", 1); return pre + "[TEL]"; });
    /* telefono con etiqueta: hasta 3 palabras entre la etiqueta y el numero; 7 a 13 digitos en cualquier agrupacion */
    s = s.replace(rx(PRE_A + "(" + PH_LAB + ")(?![" + LET + "0-9])((?:[ \\t.:,#\\-]+[" + LET + "]+){0,3}[ \\t.:#\\-]*)(\\+?\\(?\\d[\\d \\t.\\-()]{4,}\\d)", "gi"), function (x, pre, lab, mid, blob) {
      var n = blob.replace(/\D/g, "").length;
      if (n < 7 || n > 13) return x;
      bump(st, "telefono", "[TEL]", 1); return pre + lab + mid + "[TEL]";
    });
    /* "al" solo tras avisar/llamar/marcar/comunicarse, sin palabras entre "al" y el numero, 10 digitos, lada valida, sin decimales */
    s = s.replace(rx(PRE_A + "((?:avisar|llamar|marcar|comunicarse)(?:[ \\t]+[" + LET + "]+){0,5}[ \\t]+al)(?![" + LET + "0-9])([ \\t.:#\\-]*)(\\+?\\(?\\d[\\d \\t.\\-()]{4,}\\d)", "gi"), function (x, pre, lab, mid, blob) {
      var d = blob.replace(/\D/g, "");
      if (d.length !== 10 || /(^|[^0-9])\d+\.\d{1,2}(?![0-9])/.test(blob) || !/^([2-9]|33|55|56|81)/.test(d)) return x;
      bump(st, "telefono", "[TEL]", 1); return pre + lab + mid + "[TEL]";
    });
    /* NSS con etiqueta: 11 digitos en cualquier separacion */
    s = s.replace(rx(PRE_A + "(" + NSS_LAB + ")(?![" + LET + "0-9])([ \\t.:#\\-]*(?:(?:no|n(?:\\u00FA|u)m(?:ero)?)\\.?[ \\t:#\\-]*)?)(\\d[\\d \\t.\\-]{8,}\\d)", "gi"), function (x, pre, lab, mid, blob) {
      var cut = cutDigits(blob, 11);
      if (cut < 0) return x;
      bump(st, "nss", "[NSS]", 1); return pre + lab + mid + "[NSS]" + blob.slice(cut);
    });
    toks = findExpTokens(s); ranges = [];
    for (i = 0; i < toks.length; i++) {
      t = toks[i];
      if (!/\d/.test(t.tok) || t.tok.length < 3) continue;
      if (t.words && s.charAt(t.b) === "/" && /\d/.test(s.charAt(t.b + 1))) continue; /* Registro TA 120/80 */
      ranges.push(t);
    }
    if (ranges.length) { s = replaceRanges(s, ranges, "[EXP]"); bump(st, "expediente", "[EXP]", ranges.length); }
    /* 1.2.0: numero de cama tras la palabra "cama" (no "cama exp", que ya es [EXP]). No se toca si el numero es tiempo, angulo o porcentaje. */
    s = s.replace(rx(PRE_A + "(cama)(?![" + LET + "0-9])" + EXP_MID + "(\\d{1,4}(?:-?[A-Za-z])?)(?![" + LET + "0-9])(?![.,]\\d)(?![ \\t]*(?:\u00B0|\u00BA|%|grados?|h(?:rs?|oras?)?|min(?:utos)?|d(?:\u00ED|i)as?|semanas?|meses|a(?:\u00F1|n)os?)(?![" + LET + "]))", "gi"), function (x, pre, lab, mid, num) {
      if (/^\d+[hdm]$/i.test(num)) return x; /* cama 24h, 2d, 30m: tiempo, no cama */
      bump(st, "cama", "[CAMA]", 1); return pre + lab + mid + "[CAMA]";
    });
    s = s.replace(rx(PRE_A + "(" + FN_LABEL + ")(?![" + LET + "])([^\\n\\d]{0,15})(?:" + D_TEXT + "|" + D_ABBR + "|" + D_ISO + "|" + D_DMY + ")", "gi"), function (x, pre, lab, gap) {
      if (pre === "[" && gap.charAt(0) === "]") return x; /* es la marca [FNAC], no una etiqueta */
      bump(st, "fnac", "[FNAC]", 1); return pre + lab + gap + "[FNAC]";
    });
    s = s.replace(rx(PRE_N + "(\\d{2}" + SP + "\\d{2}" + SP + "\\d{2}" + SP + "\\d{4}" + SP + "\\d)(?!\\d)", "g"), function (x, pre) { bump(st, "nss", "[NSS]", 1); return pre + "[NSS]"; });
    s = s.replace(rx(PRE_N + "(" + T10 + ")(?!\\d)", "g"), function (x, pre) { bump(st, "telefono", "[TEL]", 1); return pre + "[TEL]"; });
    return s;
  }

  /* ---- avisos ---- */
  function warnNames(s, warnings) {
    var W = "[" + UP + "][" + LO + "]{2,}";
    var re = rx(W + "(?:[ \\t]+(?:(?:de[ \\t]+la|de[ \\t]+los|de[ \\t]+las|del|de|y)[ \\t]+)?" + W + ")+", "g");
    var m, ws, run = [], i, f;
    function flush() { if (run.length >= 2) warnings.push({ tipo: "nombre propio sin etiqueta", muestra: run.join(" ") }); run = []; }
    while ((m = re.exec(s)) !== null) {
      ws = m[0].split(/[ \t]+/); run = [];
      for (i = 0; i < ws.length; i++) {
        f = foldStr(ws[i]);
        if (ws[i] === ws[i].toLowerCase()) continue; /* particulas */
        if (hasOwn(EPONIMOS_SET, f) || hasOwn(NOT_NAME_SET, f)) flush(); else run.push(ws[i]);
      }
      flush();
    }
    re = rx("(^|[^0-9.,])((?:9\\d|1[01]\\d)[ \\t]*(?:a\\u00F1os|anos|a\\u00F1o|ano|a\\.))(?![A-Za-z])", "gi");
    while ((m = re.exec(s)) !== null) warnings.push({ tipo: "edad >= 90", muestra: m[2], sugerencia: "\u226590 a\u00F1os" });
    re = rx("(^|[^0-9.,])(edad[ \\t:]*(?:9\\d|1[01]\\d))(?![0-9])", "gi");
    while ((m = re.exec(s)) !== null) warnings.push({ tipo: "edad >= 90", muestra: m[2], sugerencia: "\u226590 a\u00F1os" });
  }

  /* ---- normalizacion previa (sin NFKC): espacios raros, guiones raros y digitos de ancho completo ---- */
  function normalizeInput(s) {
    s = s.replace(/[\u00A0\u2000-\u200B\u202F\u205F\u3000]/g, " ");
    s = s.replace(/[\u2010-\u2015\u2212]/g, "-");
    return s.replace(/[\uFF10-\uFF19]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0xFF10 + 48); });
  }
  /* "Ced:", "Ced. Prof. 1234567" a mitad de linea: se quita desde la palabra hasta el numero */
  function stripCedula(s) {
    return s.replace(rx(PRE_A + "(c[e\\u00E9]d(?:ula)?(?![" + LET + "0-9])[ \\t.:#\\-]*(?:prof(?:esional)?\\.?[ \\t.:#\\-]*)?(?:n(?:\\u00FA|u)m(?:ero)?\\.?[ \\t.:#\\-]*)?\\d{4,10}(?![0-9])[ \t]*)", "gi"), "$1");
  }
  /* Residual: 11 o mas digitos seguidos, o grupos unidos por UN mismo separador (espacio, guion o punto) que sumen 11 o mas.
     Con espacio, una lista de valores (todos los grupos de 3 digitos o menos: glucosas, signos) no cuenta. */
  function hasLongDigits(t) {
    var seps = [" ", "-", "."], i, re, m, groups, n, j, longG;
    if (/(^|[^0-9])\d{11,}/.test(t)) return true;
    for (i = 0; i < seps.length; i++) {
      re = rx("(^|[^0-9])(\\d+(?:" + escRx(seps[i]) + "\\d+)+)(?![0-9])", "g");
      while ((m = re.exec(t)) !== null) {
        groups = m[2].split(seps[i]); n = 0; longG = false;
        for (j = 0; j < groups.length; j++) { n += groups[j].length; if (groups[j].length > 3) longG = true; }
        if (n >= 11 && (seps[i] !== " " || longG)) return true;
      }
    }
    return false;
  }
  /* Telefono sin etiqueta 3-3-2-2 o 2-2-2-2-2: no se redacta, se BLOQUEA. Solo si la clave lada es valida
     (3 digitos que empiezan en 2-9; 2 digitos 33, 55, 56 u 81): "Glucometrias 110 120 90 85" no es telefono. */
  function hasBarePhone(t) {
    var re = rx("(^|[^0-9])(\\d{3}[ \\t.\\-]\\d{3}[ \\t.\\-]\\d{2}[ \\t.\\-]\\d{2}|\\d{2}[ \\t.\\-]\\d{2}[ \\t.\\-]\\d{2}[ \\t.\\-]\\d{2}[ \\t.\\-]\\d{2})(?![0-9])", "g"), m, g, d;
    while ((m = re.exec(t)) !== null) {
      g = m[2].search(/[ \t.\-]/); d = m[2].replace(/\D/g, "");
      if (g === 3 ? /^[2-9]/.test(d) : /^(33|55|56|81)/.test(d)) return true;
    }
    return false;
  }

  function processPart(raw, K, st, warnings, reasons) {
    var s = normalizeInput(nfc(raw)), st2, cleaned, left, w0, i;
    s = s.split("\n").filter(function (l) { return !DROP_STRICT.test(l); }).join("\n");
    s = stripCedula(s);
    w0 = st.warn.length;
    s = redactKnown(s, K, st);
    for (i = w0; i < st.warn.length; i++) warnings.push(st.warn[i]);
    s = redactStrong(s, st);
    /* segunda pasada: si algo cambia o queda algo fuerte, se bloquea */
    st2 = newState();
    cleaned = redactStrong(redactKnown(s, K, st2), st2);
    if (cleaned !== s || total(st2) > 0) {
      st2.list.forEach(function (r) { if (r.count && reasons.indexOf(r.tipo) === -1) reasons.push(r.tipo); });
      if (!reasons.length) reasons.push("residuo");
    }
    left = s.replace(/\[[A-Z]+\]/g, " ");
    if (hasLongDigits(left) && reasons.indexOf("numero largo") === -1) reasons.push("numero largo");
    if (hasBarePhone(left) && reasons.indexOf("telefono") === -1) reasons.push("telefono");
    if (/[A-Za-z0-9._%+\-]@[A-Za-z0-9]/.test(left) && reasons.indexOf("correo") === -1) reasons.push("correo");
    warnNames(s, warnings);
    return s;
  }
  function failed(wasArray, reason) {
    return { ok: false, text: wasArray ? [] : "", redactions: [], blocked: true, blockReasons: [reason], warnings: [] };
  }
  function prepareForAi(input, opts) {
    var wasArray = Array.isArray(input);
    try {
      var o = opts || {};
      var profile = o.profile === undefined || o.profile === null ? PROFILE_STRICT : o.profile;
      if (profile !== PROFILE_STRICT) return failed(wasArray, "perfil");
      var K = buildKnown(o.known);
      var parts = wasArray ? input : [input], outs = [], reasons = [], warnings = [], st = newState(), i, p, seen = {}, uniq = [], k;
      for (i = 0; i < parts.length; i++) {
        p = parts[i];
        if (p === null || p === undefined) p = "";
        else if (typeof p === "number") p = String(p);
        else if (typeof p !== "string") return failed(wasArray, "entrada");
        outs.push(processPart(p, K, st, warnings, reasons));
      }
      for (i = 0; i < warnings.length; i++) {
        k = warnings[i].tipo + "|" + warnings[i].muestra;
        if (!hasOwn(seen, k) && uniq.length < 12) { seen[k] = 1; uniq.push(warnings[i]); }
      }
      if (reasons.length) {
        return { ok: false, text: wasArray ? outs.map(function () { return ""; }) : "", redactions: st.list, blocked: true, blockReasons: reasons, warnings: uniq };
      }
      return { ok: true, text: wasArray ? outs : outs[0], redactions: st.list, blocked: false, blockReasons: [], warnings: uniq };
    } catch (e) {
      return failed(wasArray, "error");
    }
  }

  /* --------------------------------------------------------- autodiagnostico */
  function fakeStorage(init) {
    var d = {}, k;
    for (k in init) { if (Object.prototype.hasOwnProperty.call(init, k)) d[k] = init[k]; }
    return {
      d: d,
      getItem: function (x) { return Object.prototype.hasOwnProperty.call(d, x) ? d[x] : null; },
      setItem: function (x, v) { d[x] = String(v); },
      removeItem: function (x) { delete d[x]; }
    };
  }
  function same(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
  function run(list) {
    return list.map(function (t) {
      var pass = false;
      try { pass = t[1]() === true; } catch (_) { pass = false; }
      return { name: t[0], pass: pass };
    });
  }
  function selfTest() {
    var LEG = ["fichas", "active_ficha", "history", "modules"];
    var bo = { appKey: "mg", appId: "mg-assist", legacyOwn: LEG };
    return run([
      ["01. Version 1.2.0 y RA_CORE_VERSION", function () { return VERSION === "1.2.0" && (!root || root.RA_CORE_VERSION === undefined || root.RA_CORE_VERSION === "1.2.0"); }],
      ["02. keys.isShared: compartidas y med_*", function () { return isShared("ra_v1_theme") && isShared("ra_v1_med_cedula") && isShared("ra_v1_rol") && !isShared("ra_v1_mg_fichas") && !isShared("theme") && !isShared(5); }],
      ["03. keys.isOwn: solo el prefijo de la app", function () { return isOwn("ra_v1_mg_fichas", "mg") && !isOwn("ra_v1_cx_fichas", "mg") && !isOwn(null, "mg"); }],
      ["04. keys.isSecret: token y apikey", function () { return isSecret("ra_v1_proxy_token") && isSecret("ra_v1_apikey") && !isSecret("ra_v1_proxy_url"); }],
      ["05. keys.backupTarget: clave v1.0 pasa a la propia solo si es de la misma app", function () { return backupTarget("ra_v1_fichas", "mg-assist", bo) === "ra_v1_mg_fichas" && backupTarget("ra_v1_fichas", "otra-assist", bo) === null; }],
      ["06. keys.backupTarget: compartida pasa y ajena se descarta", function () { return backupTarget("ra_v1_med_nombre", "otra-assist", bo) === "ra_v1_med_nombre" && backupTarget("ra_v1_zz_history", "mg-assist", bo) === null; }],
      ["07. keys.migrateLegacy: no hace nada bajo /apps/", function () { var s = fakeStorage({ ra_v1_fichas: "x" }); migrateLegacy([["ra_v1_fichas", "ra_v1_mg_fichas"]], "/apps/mg/", s); return s.getItem("ra_v1_fichas") === "x" && s.getItem("ra_v1_mg_fichas") === null; }],
      ["08. keys.migrateLegacy: copia, verifica y retira fuera de /apps/", function () { var s = fakeStorage({ ra_v1_fichas: "x" }); migrateLegacy([["ra_v1_fichas", "ra_v1_mg_fichas"]], "/", s); return s.getItem("ra_v1_mg_fichas") === "x" && s.getItem("ra_v1_fichas") === null; }],
      ["09. keys.migrateLegacy: no pisa una clave nueva existente", function () { var s = fakeStorage({ ra_v1_fichas: "x", ra_v1_mg_fichas: "y" }); migrateLegacy([["ra_v1_fichas", "ra_v1_mg_fichas"]], "/", s); return s.getItem("ra_v1_mg_fichas") === "y" && s.getItem("ra_v1_fichas") === "x"; }],
      ["10. crypto: constantes 600,000 y 120,000", function () { return ITER === 600000 && ITER_LEGACY === 120000; }],
      ["11. crypto.b64 conocido y ida y vuelta", function () { return b64(new Uint8Array([72, 111, 108, 97])) === "SG9sYQ==" && unb64("SG9sYQ==").join(",") === "72,111,108,97"; }],
      ["12. crypto.b64 por bloques con 100 KB", function () { var u = new Uint8Array(100000), i; for (i = 0; i < u.length; i++) u[i] = (i * 7) & 255; var back = unb64(b64(u)); if (back.length !== u.length) return false; for (i = 0; i < u.length; i++) { if (back[i] !== u[i]) return false; } return true; }],
      ["13. bridge.text: campo text", function () { return bridgeText({ text: "hola" }) === "hola"; }],
      ["14. bridge.text: candidates con varias partes", function () { return bridgeText({ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }) === "ab"; }],
      ["15. bridge.text: vacio y null", function () { return bridgeText({}) === "" && bridgeText(null) === "" && bridgeText({ candidates: [] }) === ""; }],
      ["16. bridge.text: orden candidates y primera parte (Psiq/Anest)", function () { var d = { text: "t", candidates: [{ content: { parts: [{ text: "c1" }, { text: "c2" }] } }] }; return bridgeText(d, { order: "candidates", parts: "first" }) === "c1" && bridgeText({ text: "t" }, { order: "candidates", parts: "first", textFallback: false }) === ""; }],
      ["17. bridge.headers: token y especialidad", function () { var h = bridgeHeaders("tk", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" }); return h["X-RA-Token"] === "tk" && h["X-TyO-Token"] === "tk" && h["X-RA-Specialty"] === "psiquiatria" && !("X-TyO-Token" in bridgeHeaders("")) && bridgeHeaders("t", { bearer: true }).Authorization === "Bearer t"; }],
      ["18. bridge.normalizeUrl quita diagonales finales", function () { return normalizeUrl(" https://x.dev/// ") === "https://x.dev" && normalizeUrl(null) === ""; }],
      ["19. bridge.body: lleva specialty y sin ella lanza error", function () { var b = bridgeBody("mg", { prompt: "p" }), threw = false; try { bridgeBody("", {}); } catch (_) { threw = true; } return b.specialty === "mg" && b.task === "texto" && b.prompt === "p" && threw; }],
      ["20. rol.read: cada/inicio y alias pattern/anchor", function () { return same(rolRead({ cada: 5, inicio: "2026-01-02" }), { cada: 5, inicio: "2026-01-02" }) && same(rolRead({ pattern: 3, anchor: "2026-02-03" }), { cada: 3, inicio: "2026-02-03" }) && same(rolRead(null), { cada: 4, inicio: "" }); }],
      ["21. rol.read: orden psiq, urg y geri (null sin inicio)", function () { return rolRead({ cada: 2, pattern: 6 }, { order: "psiq", def: 3, today: "H" }).cada === 6 && rolRead({ start: "S", freq: 7 }, { order: "urg" }).cada === 7 && rolRead({ freq: 2 }, { order: "geri", requireInicio: true }) === null; }],
      ["22. rol.merge: escribe los alias", function () { var m = rolMerge({ x: 1 }, { cada: 4, inicio: "d" }); return m.x === 1 && m.pattern === 4 && m.anchor === "d" && rolMerge(null, { freq: 3, start: "s" }, { aliases: [["cada", "freq"], ["inicio", "start"]] }).cada === 3; }],
      ["23. pii.detect mg: CURP, NSS, RFC, telefono, correo, expediente", function () { return same(detect("CURP XEXX010101HNEXXXA4 11111111111 XEXX010101XX1 4490000000 a@ejemplo.invalid exp 12345", "mg"), ["CURP", "NSS / n\u00FAmero de 11 d\u00EDgitos", "RFC", "tel\u00E9fono 10 d\u00EDgitos", "correo electr\u00F3nico", "n\u00FAmero de expediente"]); }],
      ["24. pii.detect oftalmo: fecha de nacimiento", function () { return same(detect("Nac 01/02/1990", "oftalmo"), ["fecha de nacimiento"]) && same(detect("Nac 01/02/1990", "mg"), []); }],
      ["25. pii.stripForAi: quita Elabora y el folio", function () { var t = "Elabora: Dr. Prueba\nFolio 98765 FC 83\nIdentificaci\u00F3n: Hombre | 98765 | 40 a"; return stripForAi(t, "98765") === "Folio FC 83\nIdentificaci\u00F3n: Hombre | 40 a"; }],
      ["26. pii.stripForAi: folio corto solo en Identificacion", function () { return stripForAi("FC 83 y 83\nIdentificaci\u00F3n: A | 83", "83") === "FC 83 y 83\nIdentificaci\u00F3n: A"; }],
      ["27. pii.stripForAi oftalmo: tambien Unidad y Ced.", function () { return stripForAi("Unidad X: H\nC\u00E9d. 123\nOD 20/20", "", { profile: "oftalmo" }) === "OD 20/20"; }],
      ["28. pii urg: detect y scrub", function () { var d = detect("Paciente: Juan Perez Lopez", "urg"); return d.length === 1 && d[0].label === "Nombre expl\u00EDcito" && scrub("Paciente: Juan Perez Lopez", "urg") === "Paciente: J.P.L."; }],
      ["29. pii anest: redacta CURP y correo", function () { return scrub("Correo a@ejemplo.invalid", "anest") === "Correo [CORREO_OCULTO]" && detect("x", "anest").length === 0; }],
      ["30. pii psiq y geri: etiquetas", function () { return same(detect("a@ejemplo.invalid", "psiq"), ["Correo electr\u00F3nico"]) && same(detect("a@ejemplo.invalid", "geri"), ["Correo"]); }],
      ["31. backup.formats: pack/unpack a-v2 y iter por defecto", function () { var f = formats["a-v2"], e = f.pack({ iter: 600000, salt: "s", iv: "i", ct: "c" }); return e.app === "resident-assist-backup" && e.v === 2 && f.unpack(e).iter === 600000 && f.unpack({ salt: "s", iv: "i", ct: "c" }).iter === 120000; }],
      ["32. backup.formats: iteraciones por defecto y AAD", function () { return formats["urg-v1"].unpack({ format: "ra-aes-gcm-256-v1", ciphertext: "c", salt: "s", iv: "i" }).iter === 600000 && formats["urg-v1"].aad === "resident-assist-urg-v1" && formats["geri-v1"].unpack({ format: "ra_v1_aes_gcm_256", data: "c", salt: "s", iv: "i" }).iter === 120000 && formats["anest-v1"].unpack({ app: "anest-assist", salt: "s", iv: "i", ct: "c", iter: 5 }).iter === 600000 && formats["anest-v1"].aad === "anest-assist" && formats["psiq-v1"].unpack({ format: "resident-assist-backup-v1", data: "c", salt: "s", iv: "i" }).iter === 120000; }],
      ["33. prepareForAi: forma del resultado y texto limpio intacto", function () { var r = prepareForAi("TA 120/80 FC 83"); return r.ok === true && r.blocked === false && r.text === "TA 120/80 FC 83" && Array.isArray(r.redactions) && Array.isArray(r.blockReasons) && Array.isArray(r.warnings) && typeof PROFILE_STRICT === "string" && typeof RACore.pii.prepareForAi === "function"; }],
      ["34. prepareForAi: CURP en minusculas y con espacios", function () { return prepareForAi("curp xexx010101hnexxxa4 y XEXX 010101 H NEXXX A4").text === "curp [CURP] y [CURP]"; }],
      ["35. prepareForAi: RFC de 13 y de 10 y NSS con guiones", function () { return prepareForAi("RFC XEXX010101XX1 y XEXX010101 NSS 00-00-00-0000-0 y 00000000000").text === "RFC [RFC] y [RFC] NSS [NSS] y [NSS]"; }],
      ["36. prepareForAi: telefonos MX con separadores y prefijos", function () { var t = prepareForAi("449.000.0000; +52 1 449 000 0000; 044 55 0000 0000; (449) 000-0000; 4490000000").text; return t === "[TEL]; [TEL]; [TEL]; [TEL]; [TEL]"; }],
      ["37. prepareForAi: telefono con etiqueta de 7 u 8 digitos o agrupado raro", function () { return prepareForAi("tel 449 00 000 00 y cel 000 0000").text === "tel [TEL] y cel [TEL]"; }],
      ["38. prepareForAi: correo y 'arroba'", function () { return prepareForAi("a@ejemplo.invalid y juan arroba ejemplo.invalid").text === "[CORREO] y [CORREO]"; }],
      ["39. prepareForAi: expediente, folio y afiliacion", function () { return prepareForAi("Exp. A-12345 | Expediente No. 12345 | folio 98765 | afiliaci\u00F3n n\u00FAm. 3456789").text === "Exp. [EXP] | Expediente No. [EXP] | folio [EXP] | afiliaci\u00F3n n\u00FAm. [EXP]"; }],
      ["40. prepareForAi: fecha de nacimiento en todos los formatos", function () { var t = prepareForAi("FN 12-MAR-80; Fecha de nacimiento: 12 de marzo de 1980; nac 01/02/1990; DOB 1980-03-12; f.nac: 5-6-80; nacido el 1.2.1990").text; return t === "FN [FNAC]; Fecha de nacimiento: [FNAC]; nac [FNAC]; DOB [FNAC]; f.nac: [FNAC]; nacido el [FNAC]"; }],
      ["41. prepareForAi: la fecha de atencion sin etiqueta no se toca", function () { var t = "Ingreso 03/12/2026 y alta 2026-12-05"; return prepareForAi(t).text === t; }],
      ["42. prepareForAi: domicilio hasta el fin del segmento", function () { return prepareForAi("Domicilio: Calle Reforma 12, Col. Centro, C.P. 38980. Dx: HTA; ok").text === "[DOMICILIO]. Dx: HTA; ok"; }],
      ["43. prepareForAi: nombre etiquetado a iniciales (particulas, u dieresis, guion, mayusculas)", function () { return prepareForAi("Paciente: Jos\u00E9 de la Cruz-M\u00FCller y Sr. JUAN P\u00C9REZ L\u00D3PEZ").text === "Paciente: J.C.M. y Sr. J.P.L."; }],
      ["44. prepareForAi: Paciente Masculino de 40 anos no es nombre", function () { var t = "Paciente Masculino de 40 a\u00F1os"; return prepareForAi(t).text === t; }],
      ["45. prepareForAi: elimina lineas Elabora, Ced. y Unidad", function () { return prepareForAi("Elabora: Dr X\n  C\u00E9d. 123\nunidad / Servicio: Urg\nC\u00E9dula 5\nTA 120/80").text === "TA 120/80"; }],
      ["46. prepareForAi: valores conocidos sin acentos ni mayusculas (palabra sola solo si va con mayuscula)", function () { var r = prepareForAi("PEREZ Lopez, Juan; jose luis", { known: { nombre: "Juan", apellidos: ["P\u00E9rez", "L\u00F3pez"] } }); return r.text === "J.P.L.; jose luis"; }],
      ["47. prepareForAi: folio corto no rompe FC 83", function () { var r = prepareForAi("FC 83 folio 83\nIdentificaci\u00F3n: H | 83 | 40 a", { known: { folio: ["83"] } }); return r.text === "FC 83 folio [EXP]\nIdentificaci\u00F3n: H | [EXP] | 40 a"; }],
      ["48. prepareForAi: corpus negativo intacto", function () { var t = "TA 120/80 FC 83 FR 18 Glasgow 15 Murphy + Leu 12.5 Hb 13.2 J18.9 500 mg c/8 h 03/12/2026 Mallampati II SpO2 94% Cr 1.2 mg/dL K 4.5 Plt 250 000"; var r = prepareForAi(t); return r.text === t && r.redactions.length === 0 && r.warnings.length === 0; }],
      ["49. prepareForAi: falla cerrado ante una excepcion y ante perfil o entrada invalidos", function () { var k = {}, r; Object.defineProperty(k, "nombre", { get: function () { throw new Error("x"); } }); r = prepareForAi("x", { known: k }); return r.ok === false && r.blocked === true && r.blockReasons[0] === "error" && r.text === "" && prepareForAi("x", { profile: "otro" }).blocked === true && prepareForAi([{}]).blocked === true; }],
      ["50. prepareForAi: numero largo sin identificar bloquea y vacia el texto", function () { var r = prepareForAi(["ok", "12345678901234"]); return r.blocked === true && r.ok === false && r.text.length === 2 && r.text[0] === "" && r.blockReasons.length === 1; }],
      ["51. prepareForAi: arreglo conserva la forma y reune conteos", function () { var r = prepareForAi(["tel 4490000000", "x@ejemplo.invalid"]); return r.ok && r.text.length === 2 && r.text[0] === "tel [TEL]" && r.text[1] === "[CORREO]" && r.redactions.length === 2; }],
      ["52. prepareForAi: avisos de nombre sin etiqueta (con lista blanca) y edad >= 90", function () { var r = prepareForAi("Juan P\u00E9rez, Child Pugh B, Guillain Barr\u00E9, 95 a\u00F1os"); var tipos = r.warnings.map(function (w) { return w.tipo; }).join("|"); return r.ok && r.text.indexOf("Juan P\u00E9rez") === 0 && tipos === "nombre propio sin etiqueta|edad >= 90" && r.warnings[0].muestra === "Juan P\u00E9rez"; }],
      ["53. prepareForAi: INE y segunda pasada idempotente", function () { var a = prepareForAi("INE XEXXXX00000000H000 Paciente: Ana L\u00F3pez nac 01/02/1990"); var b = prepareForAi(a.text); return a.text === "INE [INE] Paciente: A.L. nac [FNAC]" && b.ok && b.text === a.text && b.redactions.length === 0; }],
      ["54. prepareForAi: siglas clinicas y notas en MAYUSCULAS no son nombre; con ':' si", function () { var t = "Madre: DM2, HAS. Madre: Ca de mama. Padre: IAM. PACIENTE HEMODINAMICAMENTE ESTABLE. PACIENTE TOLERA VO"; return prepareForAi(t).text === t && prepareForAi("PACIENTE: JUAN PEREZ LOPEZ").text === "PACIENTE: J.P.L." && prepareForAi("Madre: Ana L\u00F3pez Ruiz").text === "Madre: A.L.R."; }],
      ["55. prepareForAi: valor conocido comun solo avisa; nombre + apellido siempre", function () { var k = { nombre: ["Eva", "Julio"], apellidos: ["Campos", "P\u00E9rez"] }, t = "campos pulmonares, EVA 8/10, FUM 10 de julio", r = prepareForAi(t, { known: k }), s = prepareForAi("Julio P\u00E9rez y la Sra. Campos", { known: k }).text; return r.text === t && r.warnings.length >= 1 && r.warnings[0].tipo === "posible nombre conocido" && s.indexOf("Julio") === -1 && s.indexOf("P\u00E9rez") === -1 && s.indexOf("Campos") === -1; }],
      ["56. prepareForAi: folio conocido numerico solo tras etiqueta", function () { return prepareForAi("Exp. 1000; Hartmann 1000 mL", { known: { folio: ["1000"] } }).text === "Exp. [EXP]; Hartmann 1000 mL"; }],
      ["57. prepareForAi: col. y colonia clinicos no son domicilio; apellido Calle", function () { var t = "Rx col. lumbar: listesis L4-L5. Col. total 240 mg/dL. colonia 100 000 UFC/mL E. coli"; return prepareForAi(t).text === t && prepareForAi("Paciente: Juan Calle P\u00E9rez, TA 120/80").text === "Paciente: J.C.P., TA 120/80" && prepareForAi("Col. Centro").text === "[DOMICILIO]"; }],
      ["58. prepareForAi: CURP y RFC con guiones o espacios", function () { return prepareForAi("CURP XEXX-010101-HNEXXX-A4, RFC XEXX-010101-XX1 y RFC XEXX 010101 XX1").text === "CURP [CURP], RFC [RFC] y RFC [RFC]"; }],
      ["59. prepareForAi: telefono con etiqueta y palabras; sin etiqueta 3-3-2-2 bloquea", function () { return prepareForAi("Avisar a su hija al 449 000 00 00. Tel. casa 456 00 00").text === "Avisar a su hija al [TEL]. Tel. casa [TEL]" && prepareForAi("55 00 00 00 00").blocked === true && prepareForAi("Glucometr\u00EDas 110 120 90 85").ok === true; }],
      ["60. prepareForAi: espacios, guiones y digitos de ancho completo se normalizan", function () { return prepareForAi("Tel 449\u00A0000\u00A00000 y CURP XEXX010101\u00A0HNEXXXA4").text === "Tel [TEL] y CURP [CURP]" && prepareForAi("tel \uFF14\uFF14\uFF19 000 0000").text === "tel [TEL]" && prepareForAi("RFC XEXX\u2010010101\u2010XX1").text === "RFC [RFC]"; }],
      ["61. prepareForAi: Elaboro con acento, Ced a mitad de linea y Unidad solo con ':'", function () { var u = "Unidad 2 de CE transfundida sin reacciones"; return prepareForAi("Elabor\u00F3: Dr. Prueba\nELABOR\u00D3: x\nTA 120/80 C\u00E9d: 1234567").text === "TA 120/80 " && prepareForAi(u).text === u && prepareForAi("Dr. Prueba C\u00E9d. Prof. 1234567 FC 83").text === "Dr. Prueba FC 83"; }],
      ["62. prepareForAi: abreviaturas Ma. Fco. Gpe. dentro del nombre", function () { return prepareForAi("Paciente: Ma. Guadalupe L\u00F3pez Ruiz").text === "Paciente: M.G.L.R." && prepareForAi("Sra. Ma. del Carmen Ruiz").text === "Sra. M.C.R." && prepareForAi("Paciente: Gpe. Torres").text === "Paciente: G.T."; }],
      ["63. prepareForAi: expediente, folio, afiliacion y NSS con palabras o grupos; Registro de signos intacto", function () { var t = "Registro de signos TA 120/80"; return prepareForAi("Expediente cl\u00EDnico: 12345 | Folio de ingreso: 123456 | NSS 12345 678901 | No. de afiliaci\u00F3n: 1234 5678 901 | Exp. HGZ 12345").text === "Expediente cl\u00EDnico: [EXP] | Folio de ingreso: [EXP] | NSS [NSS] | No. de afiliaci\u00F3n: [EXP] | Exp. HGZ [EXP]" && prepareForAi(t).text === t; }],
      ["64. prepareForAi: fechas con mzo y abreviaturas con punto", function () { return prepareForAi("FN: 12/MZO/1980; F. nac.: 12 de dic. de 1980; Fecha de nacimiento 12 de sept. 1980").text === "FN: [FNAC]; F. nac.: [FNAC]; Fecha de nacimiento [FNAC]"; }],
      ["65. prepareForAi: Direccion: abre domicilio", function () { return prepareForAi("Direcci\u00F3n: Hidalgo 12, Centro, Uriangato").text === "[DOMICILIO]"; }],
      ["66. prepareForAi: etiquetas Pcte, Pac., RN hija de, Nombre(s), salto de linea y Pte.Juan", function () { return prepareForAi("Pcte Juan P\u00E9rez\nPac. Ana Ruiz\nRN hija de Mar\u00EDa L\u00F3pez\nNombre(s): Juan\nPaciente:\nLuis Soto\nPte.Juan P\u00E9rez").text === "Pcte J.P.\nPac. A.R.\nRN hija de M.L.\nNombre(s): J.\nPaciente:\nL.S.\nPte.J.P."; }],
      ["67. prepareForAi 1.2: cama N, Cama: N, cama No. N-B y cama #N se ocultan", function () { var r = prepareForAi("Cama 12, cama: 5, cama No. 12-B, cama #3, CAMA 7A"); return r.ok && r.text === "Cama [CAMA], cama: [CAMA], cama No. [CAMA], cama #[CAMA], CAMA [CAMA]" && r.redactions.some(function (x) { return x.tipo === "cama" && x.marca === "[CAMA]" && x.count === 5; }); }],
      ["68. prepareForAi 1.2: reposo en cama 24 horas, cabecera de cama 30 grados, cama 24h y cama 2 dias no cambian", function () { var t = "Reposo en cama 24 horas. Cabecera de cama 30\u00B0. Cama 24h. Cama 2 d\u00EDas. Cabecera de cama a 45 grados. Cama 1.5 m"; var r = prepareForAi(t); return r.ok && r.text === t && r.redactions.length === 0; }],
      ["69. prepareForAi 1.2: cama exp sigue como [EXP]; segunda pasada idempotente con [CAMA]", function () { var a = prepareForAi("Cama 12 | cama exp 123456 | Exp. 12345"); var b = prepareForAi(a.text); return a.ok && a.text === "Cama [CAMA] | cama exp [EXP] | Exp. [EXP]" && b.ok && b.text === a.text && b.redactions.length === 0; }]
    ]);
  }
  function selfTestAsync() {
    var data = { a: 1, t: "\u00E1\u00F1" };
    var out = [];
    function t(name, p) {
      return p.then(function (ok) { out.push({ name: name, pass: ok === true }); }, function () { out.push({ name: name, pass: false }); });
    }
    function expectFail(p) { return p.then(function () { return false; }, function () { return true; }); }
    var e1;
    return t("A1. crypto: cifrar y descifrar con AAD", encryptJson(data, "clave-12345", { iter: 1000, aad: "x" }).then(function (e) { e1 = e; return decryptJson(e, "clave-12345", { iter: 1000, aad: "x" }); }).then(function (r) { return same(r, data); }))
      .then(function () { return t("A2. crypto: AAD distinto falla", expectFail(decryptJson(e1, "clave-12345", { iter: 1000, aad: "y" }))); })
      .then(function () { return t("A3. crypto: contrasena mala falla", expectFail(decryptJson(e1, "otra-clave-9", { iter: 1000, aad: "x" }))); })
      .then(function () { return t("A4. crypto: sin iter descifra con 120,000", encryptJson(data, "clave-12345", { iter: 120000 }).then(function (e) { return decryptJson(e, "clave-12345"); }).then(function (r) { return same(r, data); })); })
      .then(function () { return t("A5. backup a-v2: seal/open", seal("a-v2", data, "clave-12345", {}, { iter: 1000 }).then(function (e) { return open("a-v2", e, "clave-12345").then(function (r) { return e.v === 2 && e.iter === 1000 && same(r, data); }); })); })
      .then(function () { return t("A6. backup psiq-v1: seal/open", seal("psiq-v1", data, "clave-12345", {}, { iter: 1000 }).then(function (e) { return open("psiq-v1", e, "clave-12345").then(function (r) { return e.format === "resident-assist-backup-v1" && same(r, data); }); })); })
      .then(function () { return t("A7. backup urg-v1: seal/open con AAD", seal("urg-v1", data, "clave-12345", {}, { iter: 1000 }).then(function (e) { return open("urg-v1", e, "clave-12345").then(function (r) { return e.app === "urg-assist" && same(r, data); }); })); })
      .then(function () { return t("A8. backup geri-v1: seal/open", seal("geri-v1", data, "clave-12345", {}, { iter: 1000 }).then(function (e) { return open("geri-v1", e, "clave-12345").then(function (r) { return e.format === "ra_v1_aes_gcm_256" && same(r, data); }); })); })
      .then(function () { return t("A9. backup anest-v1: seal/open a 600,000", seal("anest-v1", data, "clave-12345", { version: "1.3" }).then(function (e) { return open("anest-v1", e, "clave-12345").then(function (r) { return e.app === "anest-assist" && e.version === "1.3" && same(r, data); }); })); })
      .then(function () { return out; });
  }

  var RACore = {
    version: VERSION,
    keys: { PREFIX: PREFIX, SHARED: SHARED.slice(), isShared: isShared, isOwn: isOwn, isSecret: isSecret, backupTarget: backupTarget, migrateLegacy: migrateLegacy },
    crypto: { ITER: ITER, ITER_LEGACY: ITER_LEGACY, b64: b64, unb64: unb64, deriveKey: deriveKey, encryptJson: encryptJson, decryptJson: decryptJson },
    backup: { formats: formats, seal: seal, open: open },
    bridge: { text: bridgeText, headers: bridgeHeaders, normalizeUrl: normalizeUrl, body: bridgeBody },
    rol: { read: rolRead, merge: rolMerge },
    pii: { stripForAi: stripForAi, detect: detect, scrub: scrub, redact: redactAnest, profiles: PROFILES.slice(), prepareForAi: prepareForAi },
    selfTest: selfTest,
    selfTestAsync: selfTestAsync
  };

  if (root) {
    root.RACore = RACore;
    root.RA_CORE_VERSION = VERSION;
  }
  if (typeof module !== "undefined" && module.exports) module.exports = RACore;
})(typeof window !== "undefined" ? window : (typeof self !== "undefined" ? self : (typeof globalThis !== "undefined" ? globalThis : null)));
