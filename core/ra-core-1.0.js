/* Resident Assist - nucleo compartido RACore 1.0.0
   ARCHIVO INMUTABLE: una version nueva es un archivo nuevo (core/ra-core-X.Y.js); este nunca se edita.
   Sintaxis ES5 (var/function) con Promise y crypto.subtle. No toca el DOM ni localStorage al cargar:
   toda funcion que necesita almacenamiento lo recibe como parametro (storage).
   Equivalente bit a bit al codigo que ya existe en las apps (mg 1.5.1, psiq, urg, geri, anest). */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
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
      ["01. Version 1.0.0 y RA_CORE_VERSION", function () { return VERSION === "1.0.0" && (!root || root.RA_CORE_VERSION === undefined || root.RA_CORE_VERSION === "1.0.0"); }],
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
      ["23. pii.detect mg: CURP, NSS, RFC, telefono, correo, expediente", function () { return same(detect("CURP GAXM800101HDFRRL09 11111111111 ABCD800101AB1 4491234567 a@b.mx exp 12345", "mg"), ["CURP", "NSS / n\u00FAmero de 11 d\u00EDgitos", "RFC", "tel\u00E9fono 10 d\u00EDgitos", "correo electr\u00F3nico", "n\u00FAmero de expediente"]); }],
      ["24. pii.detect oftalmo: fecha de nacimiento", function () { return same(detect("Nac 01/02/1990", "oftalmo"), ["fecha de nacimiento"]) && same(detect("Nac 01/02/1990", "mg"), []); }],
      ["25. pii.stripForAi: quita Elabora y el folio", function () { var t = "Elabora: Dr X\nFolio 98765 FC 83\nIdentificaci\u00F3n: Hombre | 98765 | 40 a"; return stripForAi(t, "98765") === "Folio FC 83\nIdentificaci\u00F3n: Hombre | 40 a"; }],
      ["26. pii.stripForAi: folio corto solo en Identificacion", function () { return stripForAi("FC 83 y 83\nIdentificaci\u00F3n: A | 83", "83") === "FC 83 y 83\nIdentificaci\u00F3n: A"; }],
      ["27. pii.stripForAi oftalmo: tambien Unidad y Ced.", function () { return stripForAi("Unidad X: H\nC\u00E9d. 123\nOD 20/20", "", { profile: "oftalmo" }) === "OD 20/20"; }],
      ["28. pii urg: detect y scrub", function () { var d = detect("Paciente: Juan Perez Lopez", "urg"); return d.length === 1 && d[0].label === "Nombre expl\u00EDcito" && scrub("Paciente: Juan Perez Lopez", "urg") === "Paciente: J.P.L."; }],
      ["29. pii anest: redacta CURP y correo", function () { return scrub("Correo a@b.mx", "anest") === "Correo [CORREO_OCULTO]" && detect("x", "anest").length === 0; }],
      ["30. pii psiq y geri: etiquetas", function () { return same(detect("a@b.mx", "psiq"), ["Correo electr\u00F3nico"]) && same(detect("a@b.mx", "geri"), ["Correo"]); }],
      ["31. backup.formats: pack/unpack a-v2 y iter por defecto", function () { var f = formats["a-v2"], e = f.pack({ iter: 600000, salt: "s", iv: "i", ct: "c" }); return e.app === "resident-assist-backup" && e.v === 2 && f.unpack(e).iter === 600000 && f.unpack({ salt: "s", iv: "i", ct: "c" }).iter === 120000; }],
      ["32. backup.formats: iteraciones por defecto y AAD", function () { return formats["urg-v1"].unpack({ format: "ra-aes-gcm-256-v1", ciphertext: "c", salt: "s", iv: "i" }).iter === 600000 && formats["urg-v1"].aad === "resident-assist-urg-v1" && formats["geri-v1"].unpack({ format: "ra_v1_aes_gcm_256", data: "c", salt: "s", iv: "i" }).iter === 120000 && formats["anest-v1"].unpack({ app: "anest-assist", salt: "s", iv: "i", ct: "c", iter: 5 }).iter === 600000 && formats["anest-v1"].aad === "anest-assist" && formats["psiq-v1"].unpack({ format: "resident-assist-backup-v1", data: "c", salt: "s", iv: "i" }).iter === 120000; }]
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
    pii: { stripForAi: stripForAi, detect: detect, scrub: scrub, redact: redactAnest, profiles: PROFILES.slice() },
    selfTest: selfTest,
    selfTestAsync: selfTestAsync
  };

  if (root) {
    root.RACore = RACore;
    root.RA_CORE_VERSION = VERSION;
  }
  if (typeof module !== "undefined" && module.exports) module.exports = RACore;
})(typeof window !== "undefined" ? window : (typeof self !== "undefined" ? self : (typeof globalThis !== "undefined" ? globalThis : null)));
