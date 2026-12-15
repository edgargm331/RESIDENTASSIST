/* ra-scribe-1.2.js — Escriba clínico único para Notas: «Dictado del médico» y «Escucha de consulta» (núcleo compartido · offline · ES5 puro)
   1.2 (fila 124, Bloque 3): Dictado del médico sin consentimiento del paciente y con paso directo a redactar si la limpieza local no
   encontró datos personales; Escucha de consulta conserva el consentimiento verbal con sello de hora; botón «Insertar nota completa».
   Propuesta: docs/PROPUESTA-ESCRIBA-AUDIO.md. Decisiones del médico: DECISIONES-MEDICO.md fila 89 (reemplaza 77).
   - Audio con consentimiento explícito; transcripción previa solo con Whisper (nunca Gemini directo).
   - Todo texto transcrito o dictado pasa por RACore.pii.prepareForAi (perfil estricto) y revisión humana antes de ir al modelo redactor.
   - El payload de redacción (buildRequest, task:"scribe") NUNCA incluye audio ni inlineData.
   - Audio temporal en IndexedDB ("ra_v1_scribe_audio", TTL 24 h); NUNCA en localStorage ni respaldos.
   - writeField devuelve booleano (si devuelve false, el botón no se marca insertado).
   - AbortController de 45 s en envíos y transcripción; purge() aborta en curso y borra audio temporal.
   - Cero alert/confirm/prompt. Todo se pinta con textContent (nunca innerHTML con datos).
   Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez. */
(function (root) {
  "use strict";

  var VERSION = "1.2.0";
  var SCHEMA = "1.0";
  var NO_REF = "[No referido — verificar]";
  var MAX_CHARS = 12000;
  var MAX_FIELD = 4000;
  var MAX_PEND = 30;
  var AUDIO_DB = "ra_v1_scribe_audio";
  var AUDIO_STORE = "chunks";
  var AUDIO_MAX_BYTES = 6 * 1024 * 1024;
  var AUDIO_TTL_MS = 24 * 3600 * 1000;
  var AUDIO_TIMESLICE_MS = 10000;
  var REQUEST_TIMEOUT_MS = 45000;
  var MODOS = {
    consulta: "Consulta (primera vez o urgencias)",
    pase: "Pase de visita (evolución SOAP)",
    procedimiento: "Procedimiento (pre/posquirúrgica, anestésica o parto)",
    resumen: "Resumen (egreso, referencia o entrega)",
    dictado_texto: "Texto pegado o dictado libre"
  };
  var NOM_KEYS = ["resumen_clinico", "subjetivo", "objetivo", "estudios_labs", "analisis_diagnostico", "plan_manejo", "pronostico"];
  var NOM_LABELS = {
    resumen_clinico: "Resumen clínico", subjetivo: "Subjetivo", objetivo: "Objetivo / exploración",
    estudios_labs: "Estudios y laboratorios", analisis_diagnostico: "Análisis y diagnóstico",
    plan_manejo: "Plan de manejo", pronostico: "Pronóstico"
  };
  var SV_KEYS = ["ta", "fc", "fr", "temp", "spo2", "peso_kg"];
  var SV_LABELS = { ta: "TA", fc: "FC", fr: "FR", temp: "Temp", spo2: "SpO₂", peso_kg: "Peso (kg)" };
  var PRIORIDADES = ["alta", "media", "baja"];
  var CATEGORIAS = ["estudio", "laboratorio", "interconsulta", "medicamento", "procedimiento", "tramite"];

  /* ------------------------------------------------------------ utilidades */
  function hasOwn(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function str(v) { return typeof v === "string" ? v : (v === null || v === undefined ? "" : String(v)); }
  function clip(s, n) { s = str(s); return s.length > n ? s.slice(0, n) : s; }
  function pad2(n) { return n < 10 ? "0" + n : String(n); }
  function isNoRef(v) { return /^\s*\[?\s*no\s+referido/i.test(str(v)); }
  function cleanVal(v) {
    var s = clip(str(v).replace(/\u0000/g, "").trim(), MAX_FIELD);
    return s && !isNoRef(s) ? s : NO_REF;
  }
  function getCore(core) {
    var c = core || (root && root.RACore);
    if (!c || !c.pii || typeof c.pii.prepareForAi !== "function" || !c.bridge || typeof c.bridge.body !== "function") {
      throw new Error("RAScribe necesita RACore 1.2 (pii.prepareForAi y bridge.body).");
    }
    return c;
  }

  /* ------------------------------------------------------------ adaptadores */
  var ADAPTERS = {};
  /* cfg: { specialty, label, campos:[{key,label}], faltantes:[texto], notas:[texto], reglas:[texto] } */
  function normalize(id, cfg) {
    if (!id || typeof id !== "string") throw new Error("Adaptador sin id.");
    if (!cfg || typeof cfg.specialty !== "string" || !cfg.specialty) throw new Error("El adaptador " + id + " necesita specialty.");
    return {
      id: id, specialty: cfg.specialty, label: str(cfg.label) || id,
      campos: (cfg.campos || []).filter(function (c) { return c && typeof c.key === "string" && /^[a-z0-9_]{1,40}$/.test(c.key); })
        .map(function (c) { return { key: c.key, label: str(c.label) || c.key }; }),
      faltantes: (cfg.faltantes || []).map(str).filter(Boolean),
      notas: (cfg.notas || []).map(str).filter(Boolean),
      reglas: (cfg.reglas || []).map(str).filter(Boolean)
    };
  }
  function register(id, cfg) { var a = normalize(id, cfg); ADAPTERS[id] = a; return a; }
  function adapter(id) { return hasOwn(ADAPTERS, id) ? ADAPTERS[id] : null; }

  /* ----------------------------------------------------- instrucción a la IA */
  function systemInstruction(modo, ad, tipoNota) {
    if (!hasOwn(MODOS, modo)) throw new Error("Modo desconocido: " + modo);
    var campos = {};
    (ad && ad.campos || []).forEach(function (c) { campos[c.key] = ""; });
    var plantilla = {
      schema_version: SCHEMA, especialidad: ad ? ad.id : "", modo: modo, tipo_nota_sugerido: "",
      campos_nom004: { resumen_clinico: "", subjetivo: "", objetivo: "", signos_vitales: { ta: "", fc: "", fr: "", temp: "", spo2: "", peso_kg: "" },
        estudios_labs: "", analisis_diagnostico: "", plan_manejo: "", pronostico: "" },
      campos_especialidad: campos,
      pendientes_guardia: [{ texto: "", prioridad: "alta | media | baja", categoria: CATEGORIAS.join(" | ") }],
      alertas_verificacion: [], campos_faltantes: []
    };
    var l = [
      "Eres el Escriba clínico de Resident Assist (México, NOM-004-SSA3-2012). Ordenas en una nota lo que el médico dictó; no eres quien decide.",
      "Modo: " + MODOS[modo] + "." + (tipoNota ? " Tipo de nota pedido: " + clip(tipoNota, 80) + "." : ""),
      "REGLAS DURAS:",
      "1. Usa solo lo que está en el dictado. Nunca inventes signos vitales, peso, alergias, dosis, resultados ni exploración «normal» que no se dijo.",
      "2. Todo campo sin dato va exactamente como \"" + NO_REF + "\" y su nombre se agrega a campos_faltantes.",
      "3. No propongas fármacos, dosis ni criterios nuevos. Si el dictado menciona una dosis, cópiala tal cual y agrega una alerta en alertas_verificacion.",
      "4. No escribas nombres, CURP, NSS, RFC, teléfonos, correos, domicilios ni fechas de nacimiento. Respeta las marcas como [NOMBRE], [CURP] o [TEL] tal cual.",
      "5. Pendientes de guardia: solo los que el médico dijo, cada uno con prioridad (" + PRIORIDADES.join(", ") + ") y categoría (" + CATEGORIAS.join(", ") + ").",
      "6. Redacta en español médico de México, natural y conciso, como lo escribiría el médico en su nota (frases cortas, sin muletillas ni relleno). Si un dato no se dictó, no lo rellenes con frases genéricas.",
      "7. Responde SOLO con un objeto JSON válido, sin texto antes ni después, con esta forma:",
      JSON.stringify(plantilla)
    ];
    if (ad && ad.reglas.length) l.push("Reglas de la especialidad (" + ad.label + "):\n- " + ad.reglas.join("\n- "));
    if (ad && ad.faltantes.length) l.push("Si falta alguno de estos datos, agrégalo a campos_faltantes: " + ad.faltantes.join("; ") + ".");
    if (ad && ad.notas.length) l.push("Tipos de nota disponibles para tipo_nota_sugerido: " + ad.notas.join(", ") + ".");
    return l.join("\n");
  }

  /* --------------------------------------------- limpieza (antes de enviar) */
  function prepare(text, opts) {
    opts = opts || {};
    var c = getCore(opts.core);
    var s = str(text).trim();
    if (!s) return { ok: false, text: "", redactions: [], blocked: true, blockReasons: ["vacío"], warnings: [] };
    if (s.length > MAX_CHARS) return { ok: false, text: "", redactions: [], blocked: true, blockReasons: ["largo (máx. " + MAX_CHARS + " caracteres)"], warnings: [] };
    var r = c.pii.prepareForAi(s, { known: opts.known });
    if (!r || r.ok !== true || r.blocked || typeof r.text !== "string") {
      return { ok: false, text: "", redactions: (r && r.redactions) || [], blocked: true, blockReasons: (r && r.blockReasons && r.blockReasons.length) ? r.blockReasons : ["limpieza"], warnings: (r && r.warnings) || [] };
    }
    return { ok: true, text: r.text, redactions: r.redactions || [], blocked: false, blockReasons: [], warnings: r.warnings || [] };
  }
  function isClean(text, opts) {
    var r = prepare(text, opts);
    return r.ok === true && r.text === str(text).trim();
  }

  /* --------------------------------------------------------- cuerpo al puente */
  function buildRequest(cleanText, o) {
    o = o || {};
    var c = getCore(o.core);
    var ad = typeof o.adapter === "string" ? adapter(o.adapter) : o.adapter;
    if (!ad) throw new Error("Falta el adaptador de la especialidad.");
    if (!isClean(cleanText, { core: c, known: o.known })) throw new Error("El texto no pasó la limpieza de datos del paciente; no se envía.");
    var modo = o.modo || "pase";
    return c.bridge.body(ad.specialty, {
      task: "scribe",
      prompt: "Dictado del médico (ya sin datos identificables):\n" + str(cleanText).trim(),
      systemInstruction: systemInstruction(modo, ad, o.tipoNota)
    });
  }

  /* ------------------------------------------ audio, consentimiento y Whisper */
  function audioAllowedFor(appId, opts) {
    if (opts && opts.audio === false) return false;
    var a = opts && opts.audio;
    if (!a) return false;
    if (str(appId) === "psiq") {
      return a === true || Boolean(a && a.enabled === true && a.allowPsiq === true);
    }
    return a === true || Boolean(a && a.enabled === true);
  }
  /* 1.2: «Dictado del médico» (solo la voz del médico, sin paciente hablando). Se habilita con audio activo, también en Psiq. */
  function dictadoAllowedFor(appId, opts) {
    var a = opts && opts.audio;
    if (!a) return false;
    if (a === true) return true;
    return a.enabled === true && a.dictado !== false;
  }
  /* 1.2: «Escucha de consulta» (graba al paciente: pide consentimiento verbal). Psiq solo con allowPsiq explícito. */
  function escuchaAllowedFor(appId, opts) {
    var a = opts && opts.audio;
    if (!a) return false;
    if (str(appId) === "psiq") return a === true || Boolean(a.enabled === true && a.allowPsiq === true);
    if (a === true) return true;
    return a.enabled === true && a.escucha !== false;
  }
  /* 1.2: el dictado del médico pasa directo a redactar solo si la limpieza no ocultó ni avisó ningún dato personal. */
  function needsReview(r) {
    if (!r || r.ok !== true) return true;
    return Boolean((r.redactions && r.redactions.length) || (r.warnings && r.warnings.length));
  }
  function pickAudioMime(MR) {
    var cand = ["audio/mp4", "audio/webm;codecs=opus", "audio/webm", "audio/ogg;codecs=opus"];
    var i;
    if (!MR || typeof MR.isTypeSupported !== "function") return "";
    for (i = 0; i < cand.length; i++) {
      try { if (MR.isTypeSupported(cand[i])) return cand[i]; } catch (_) {}
    }
    return "";
  }
  function consentText(appId) {
    var isPedi = str(appId) === "pedi";
    return {
      title: "Consentimiento previo para grabación",
      prompt: isPedi
        ? "¿La madre, el padre o el tutor del paciente acepta que se grabe el encuentro para redactar la nota clínica?"
        : "¿El paciente acepta que se grabe la consulta o pase de visita para redactar la nota clínica?",
      privacy: "La grabación solo se convierte a texto por un transcriptor temporal sin retención, se anonimiza en este teléfono y no se guarda en respaldos ni se envía al modelo redactor.",
      legalNote: "(POR PRECISAR con abogado: alcance de consentimiento verbal vs escrito)"
    };
  }
  function consentStamp(ts) {
    var d = ts ? new Date(ts) : new Date();
    if (isNaN(d.getTime())) d = new Date();
    var stamp = d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate()) + " " + pad2(d.getHours()) + ":" + pad2(d.getMinutes());
    return "Consentimiento verbal para grabación con fines de documentación: sí (" + stamp + ")";
  }
  function buildTranscribeRequest(audioBase64, mimeType, specialty, chunkIndex, chunkTotal) {
    var b64 = str(audioBase64).trim();
    var sp = str(specialty).trim();
    if (!sp) throw new Error("Falta especialidad para transcribir.");
    if (!b64) throw new Error("Falta audio para transcribir.");
    return {
      specialty: sp,
      task: "transcribir",
      audioBase64: b64,
      mimeType: str(mimeType || "audio/webm") || "audio/webm",
      chunkIndex: typeof chunkIndex === "number" ? chunkIndex : 0,
      chunkTotal: typeof chunkTotal === "number" ? chunkTotal : 1
    };
  }
  function validateTranscribeResponse(res) {
    if (!res || typeof res !== "object") {
      return { ok: false, text: "", model: "", error: "Respuesta inválida al transcribir." };
    }
    var model = str(res.model || res.provider).trim();
    var text = str(res.text).trim();
    if (!model || !/whisper/i.test(model) || /gemini/i.test(model)) {
      return {
        ok: false, text: "", model: model,
        error: "Respuesta descartada: la transcripción debe ejecutarse solo en Whisper (sin Gemini)."
      };
    }
    if (!text) return { ok: false, text: "", model: model, error: "Transcripción vacía." };
    return { ok: true, text: text, model: model, error: "" };
  }

  /* ------------------------------------ almacén temporal de audio (IndexedDB) */
  function openAudioDb() {
    var idb = root && root.indexedDB;
    if (!idb) return Promise.resolve(null);
    return new Promise(function (resolve, reject) {
      var req;
      try { req = idb.open(AUDIO_DB, 1); } catch (e) { return reject(e); }
      req.onupgradeneeded = function (ev) {
        var db = ev.target.result;
        if (!db.objectStoreNames.contains(AUDIO_STORE)) {
          var os = db.createObjectStore(AUDIO_STORE, { keyPath: "id" });
          os.createIndex("appId", "appId", { unique: false });
        }
      };
      req.onsuccess = function () { resolve(req.result); };
      req.onerror = function () { reject(req.error || new Error("Error IndexedDB audio.")); };
    });
  }
  function idbRun(mode, fn) {
    return openAudioDb().then(function (db) {
      if (!db) return null;
      return new Promise(function (resolve, reject) {
        var tx = db.transaction(AUDIO_STORE, mode);
        var store = tx.objectStore(AUDIO_STORE);
        var out;
        try { out = fn(store); } catch (e) { try { db.close(); } catch (_) {} return reject(e); }
        tx.oncomplete = function () { try { db.close(); } catch (_) {} resolve(out && out.result !== undefined ? out.result : out); };
        tx.onerror = function () { try { db.close(); } catch (_) {} reject(tx.error || new Error("Error transacción audio.")); };
      });
    });
  }
  var audioStore = {
    saveChunk: function (appId, chunkObj, o) {
      pendKey(appId);
      var rec = {
        id: str(chunkObj && chunkObj.id) || (str(appId) + "_" + Date.now() + "_" + Math.floor(Math.random() * 10000)),
        appId: str(appId),
        ts: (chunkObj && typeof chunkObj.ts === "number") ? chunkObj.ts : Date.now(),
        mimeType: str(chunkObj && chunkObj.mimeType) || "audio/webm",
        consentTs: (chunkObj && typeof chunkObj.consentTs === "number") ? chunkObj.consentTs : 0,
        size: (chunkObj && typeof chunkObj.size === "number") ? chunkObj.size : 0,
        blob: chunkObj ? chunkObj.blob : null,
        audioBase64: str(chunkObj && chunkObj.audioBase64)
      };
      if (o && o.store) {
        o.store[rec.id] = rec;
        return Promise.resolve(rec);
      }
      return idbRun("readwrite", function (st) { st.put(rec); return rec; });
    },
    listApp: function (appId, o) {
      pendKey(appId);
      if (o && o.store) {
        var rows = Object.keys(o.store).map(function (k) { return o.store[k]; })
          .filter(function (r) { return r && r.appId === appId; })
          .sort(function (a, b) { return (a.ts || 0) - (b.ts || 0); });
        return Promise.resolve(rows);
      }
      return openAudioDb().then(function (db) {
        if (!db) return [];
        return new Promise(function (resolve, reject) {
          var tx = db.transaction(AUDIO_STORE, "readonly");
          var idx = tx.objectStore(AUDIO_STORE).index("appId");
          var req = idx.getAll(appId);
          req.onsuccess = function () {
            var res = Array.isArray(req.result) ? req.result.slice() : [];
            res.sort(function (a, b) { return (a.ts || 0) - (b.ts || 0); });
            try { db.close(); } catch (_) {}
            resolve(res);
          };
          req.onerror = function () { try { db.close(); } catch (_) {} reject(req.error); };
        });
      });
    },
    clearApp: function (appId, o) {
      pendKey(appId);
      if (o && o.store) {
        Object.keys(o.store).forEach(function (k) {
          if (o.store[k] && o.store[k].appId === appId) delete o.store[k];
        });
        return Promise.resolve();
      }
      return audioStore.listApp(appId).then(function (rows) {
        if (!rows.length) return;
        return idbRun("readwrite", function (st) {
          rows.forEach(function (r) { st.delete(r.id); });
          return true;
        });
      });
    },
    purgeExpired: function (nowMs, o) {
      var now = typeof nowMs === "number" ? nowMs : Date.now();
      if (o && o.store) {
        var n = 0;
        Object.keys(o.store).forEach(function (k) {
          var r = o.store[k];
          if (r && (now - (r.ts || 0)) > AUDIO_TTL_MS) { delete o.store[k]; n++; }
        });
        return Promise.resolve(n);
      }
      return openAudioDb().then(function (db) {
        if (!db) return 0;
        return new Promise(function (resolve) {
          var tx = db.transaction(AUDIO_STORE, "readwrite");
          var st = tx.objectStore(AUDIO_STORE);
          var req = st.getAll();
          var del = 0;
          req.onsuccess = function () {
            (req.result || []).forEach(function (r) {
              if (r && (now - (r.ts || 0)) > AUDIO_TTL_MS) { st.delete(r.id); del++; }
            });
          };
          tx.oncomplete = function () { try { db.close(); } catch (_) {} resolve(del); };
          tx.onerror = function () { try { db.close(); } catch (_) {} resolve(0); };
        });
      });
    }
  };

  /* ------------------------------------------- AbortController + timeout 45s */
  function runWithAbort(fn, timeoutMs, onCtrl) {
    var ms = typeof timeoutMs === "number" && timeoutMs > 0 ? timeoutMs : REQUEST_TIMEOUT_MS;
    var Ctrl = root && root.AbortController;
    var ctrl = typeof Ctrl === "function" ? new Ctrl() : null;
    if (typeof onCtrl === "function") onCtrl(ctrl);
    return new Promise(function (resolve, reject) {
      var done = false;
      var tm = setTimeout(function () {
        if (done) return;
        done = true;
        if (ctrl && typeof ctrl.abort === "function") { try { ctrl.abort(); } catch (_) {} }
        reject(new Error("Tiempo de espera agotado (45 s)."));
      }, ms);
      Promise.resolve().then(function () {
        return fn(ctrl ? ctrl.signal : undefined);
      }).then(function (val) {
        if (done) return;
        done = true;
        clearTimeout(tm);
        resolve(val);
      }, function (err) {
        if (done) return;
        done = true;
        clearTimeout(tm);
        reject(err);
      });
    });
  }

  /* ----------------------------------------------------- lectura de respuesta */
  function extractJson(text) {
    var s = str(text).trim();
    var f = s.match(/\x60{3}(?:json)?\s*([\s\S]*?)\x60{3}/i);
    if (f) s = f[1].trim();
    var a = s.indexOf("{"), b = s.lastIndexOf("}");
    if (a < 0 || b <= a) return null;
    try { return JSON.parse(s.slice(a, b + 1)); } catch (_) { return null; }
  }
  function parseResponse(text, o) {
    o = o || {};
    var j = extractJson(text), errors = [];
    if (!j || typeof j !== "object" || Array.isArray(j)) return { ok: false, data: null, errors: ["La respuesta no es JSON válido; no se llena ningún campo."], raw: clip(text, MAX_CHARS) };
    if (str(j.schema_version) && str(j.schema_version) !== SCHEMA) errors.push("schema_version " + str(j.schema_version) + " (se esperaba " + SCHEMA + ").");
    var n = j.campos_nom004 && typeof j.campos_nom004 === "object" ? j.campos_nom004 : {};
    var sv = n.signos_vitales && typeof n.signos_vitales === "object" ? n.signos_vitales : {};
    var d = {
      schema_version: SCHEMA,
      especialidad: clip(j.especialidad, 40),
      modo: hasOwn(MODOS, str(j.modo)) ? str(j.modo) : (o.modo || ""),
      tipo_nota_sugerido: clip(j.tipo_nota_sugerido, 80),
      campos_nom004: { signos_vitales: {} },
      campos_especialidad: {},
      pendientes_guardia: [],
      alertas_verificacion: [],
      campos_faltantes: []
    };
    NOM_KEYS.forEach(function (k) { d.campos_nom004[k] = cleanVal(n[k]); });
    SV_KEYS.forEach(function (k) { d.campos_nom004.signos_vitales[k] = clip(cleanVal(sv[k]), 40); });
    var ce = j.campos_especialidad && typeof j.campos_especialidad === "object" ? j.campos_especialidad : {};
    var ad = typeof o.adapter === "string" ? adapter(o.adapter) : o.adapter;
    var keys = ad ? ad.campos.map(function (c) { return c.key; }) : Object.keys(ce).filter(function (k) { return /^[a-z0-9_]{1,40}$/.test(k); }).slice(0, 40);
    keys.forEach(function (k) { d.campos_especialidad[k] = cleanVal(ce[k]); });
    (Array.isArray(j.pendientes_guardia) ? j.pendientes_guardia : []).slice(0, MAX_PEND).forEach(function (p) {
      var t = p && typeof p === "object" ? clip(str(p.texto).trim(), 400) : clip(str(p).trim(), 400);
      if (!t || isNoRef(t)) return;
      var pr = p && PRIORIDADES.indexOf(str(p.prioridad).toLowerCase()) >= 0 ? str(p.prioridad).toLowerCase() : "media";
      var ca = p && CATEGORIAS.indexOf(str(p.categoria).toLowerCase()) >= 0 ? str(p.categoria).toLowerCase() : "";
      d.pendientes_guardia.push({ texto: t, prioridad: pr, categoria: ca });
    });
    (Array.isArray(j.alertas_verificacion) ? j.alertas_verificacion : []).slice(0, 30).forEach(function (a) { a = clip(str(a).trim(), 400); if (a) d.alertas_verificacion.push(a); });
    (Array.isArray(j.campos_faltantes) ? j.campos_faltantes : []).slice(0, 40).forEach(function (a) { a = clip(str(a).trim(), 120); if (a) d.campos_faltantes.push(a); });
    if (typeof o.source === "string") guard(d, o.source);
    return { ok: true, data: d, errors: errors };
  }

  /* --------------------------------- candado: cifras que no estaban en el dictado */
  function numsOf(s) {
    var m = str(s).replace(/(\d),(\d)/g, "$1.$2").match(/\d+(?:\.\d+)?/g);
    return m ? m.map(function (x) { return String(parseFloat(x)); }) : [];
  }
  function guard(d, source) {
    var src = {}, sv = d.campos_nom004.signos_vitales;
    numsOf(source).forEach(function (x) { src[x] = 1; });
    SV_KEYS.forEach(function (k) {
      var v = sv[k];
      if (v === NO_REF) return;
      var ns = numsOf(v);
      var falta = !ns.length || ns.some(function (x) { return !hasOwn(src, x); });
      if (falta) {
        d.alertas_verificacion.push("Se quitó " + SV_LABELS[k] + " «" + v + "»: esa cifra no está en el dictado.");
        sv[k] = NO_REF;
        if (d.campos_faltantes.indexOf(SV_LABELS[k]) < 0) d.campos_faltantes.push(SV_LABELS[k]);
      }
    });
    var dosis = /(\d+(?:[.,]\d+)?)\s*(mg|mcg|µg|g|ui|u|ml|meq|mmol)\b/gi;
    var revisar = NOM_KEYS.map(function (k) { return d.campos_nom004[k]; });
    Object.keys(d.campos_especialidad).forEach(function (k) { revisar.push(d.campos_especialidad[k]); });
    d.pendientes_guardia.forEach(function (p) { revisar.push(p.texto); });
    var vistos = {};
    revisar.forEach(function (t) {
      var m; dosis.lastIndex = 0;
      while ((m = dosis.exec(str(t)))) {
        var n = String(parseFloat(m[1].replace(",", ".")));
        if (!hasOwn(src, n) && !hasOwn(vistos, m[0])) {
          vistos[m[0]] = 1;
          d.alertas_verificacion.push("Verifique «" + m[0] + "»: esa cifra no está en el dictado.");
        }
      }
    });
    return d;
  }

  /* --------------------------------------------- plan de inserción (puro) */
  function plan(d, fieldMap, current) {
    fieldMap = fieldMap || {}; current = current || {};
    var out = [];
    function add(src, label, val) {
      if (!hasOwn(fieldMap, src)) return;
      var dest = fieldMap[src], cur = str(current[dest]).trim();
      var accion = val === NO_REF ? "sin_dato" : (cur ? "confirmar" : "insertar");
      out.push({ origen: src, destino: dest, etiqueta: label, valor: val, actual: cur, accion: accion });
    }
    NOM_KEYS.forEach(function (k) { add("nom." + k, NOM_LABELS[k], d.campos_nom004[k]); });
    SV_KEYS.forEach(function (k) { add("sv." + k, SV_LABELS[k], d.campos_nom004.signos_vitales[k]); });
    Object.keys(d.campos_especialidad).forEach(function (k) { add("esp." + k, k, d.campos_especialidad[k]); });
    return out;
  }
  function handoffLines(d) {
    return (d && d.pendientes_guardia || []).map(function (p) {
      return "[" + p.prioridad.toUpperCase() + "]" + (p.categoria ? " " + p.categoria + ":" : "") + " " + p.texto;
    });
  }
  function noteText(d) {
    var l = [];
    if (d.tipo_nota_sugerido) l.push("Tipo de nota sugerido: " + d.tipo_nota_sugerido);
    NOM_KEYS.forEach(function (k) { l.push(NOM_LABELS[k] + ": " + d.campos_nom004[k]); });
    l.push("Signos vitales: " + SV_KEYS.map(function (k) { return SV_LABELS[k] + " " + d.campos_nom004.signos_vitales[k]; }).join(" · "));
    Object.keys(d.campos_especialidad).forEach(function (k) { l.push(k + ": " + d.campos_especialidad[k]); });
    return l.join("\n");
  }

  /* ---------------------------------------- cola sin red (sessionStorage) */
  function pendKey(appId) {
    if (!/^[a-z0-9]{2,12}$/.test(str(appId))) throw new Error("appId inválido.");
    return "ra_v1_" + appId + "_scribe_pend";
  }
  function ss(o) {
    if (o && o.storage) return o.storage;
    try { return root.sessionStorage || null; } catch (_) { return null; }
  }
  var queue = {
    save: function (appId, item, o) {
      o = o || {};
      var st = ss(o);
      if (!st) return false;
      if (!item || !isClean(item.text, { core: o.core, known: o.known })) return false;
      try { st.setItem(pendKey(appId), JSON.stringify({ text: str(item.text).trim(), modo: str(item.modo), tipoNota: str(item.tipoNota), ts: Date.now() })); } catch (_) { return false; }
      return true;
    },
    load: function (appId, o) {
      var st = ss(o);
      if (!st) return null;
      try { var v = JSON.parse(st.getItem(pendKey(appId)) || "null"); return v && typeof v.text === "string" ? v : null; } catch (_) { return null; }
    },
    clear: function (appId, o) { var st = ss(o); if (st) st.removeItem(pendKey(appId)); }
  };

  /* ---------------------------------------------- helpers blob / base64 audio */
  function blobToBase64(blob) {
    if (typeof blob === "string") return Promise.resolve(blob);
    if (blob && typeof blob.arrayBuffer === "function") {
      return blob.arrayBuffer().then(function (buf) {
        var bytes = new Uint8Array(buf), out = "", i, ch = 8192;
        for (i = 0; i < bytes.length; i += ch) {
          out += String.fromCharCode.apply(null, Array.prototype.slice.call(bytes, i, i + ch));
        }
        return root.btoa(out);
      });
    }
    return new Promise(function (resolve, reject) {
      if (typeof root.FileReader !== "function") return reject(new Error("FileReader no disponible."));
      var fr = new root.FileReader();
      fr.onload = function () {
        var r = str(fr.result), idx = r.indexOf(",");
        resolve(idx >= 0 ? r.slice(idx + 1) : r);
      };
      fr.onerror = function () { reject(fr.error || new Error("No se pudo leer el audio.")); };
      fr.readAsDataURL(blob);
    });
  }
  function groupChunksByMaxBytes(rows, maxBytes) {
    var cap = maxBytes || AUDIO_MAX_BYTES;
    var groups = [], cur = [], curSize = 0, i, r, sz;
    for (i = 0; i < rows.length; i++) {
      r = rows[i];
      if (!r) continue;
      sz = (r.size || (r.blob && r.blob.size) || (r.audioBase64 && r.audioBase64.length) || 1);
      if (cur.length && curSize + sz > cap) {
        groups.push(cur);
        cur = [];
        curSize = 0;
      }
      cur.push(r);
      curSize += sz;
    }
    if (cur.length) groups.push(cur);
    return groups;
  }

  /* --------------------------------------------------------------- interfaz */
  function el(doc, tag, cls, txt) {
    var e = doc.createElement(tag);
    if (cls) e.className = cls;
    if (txt !== undefined) e.textContent = txt;
    return e;
  }
  function btn(doc, txt, cls) { var b = el(doc, "button", "ras-btn" + (cls ? " " + cls : ""), txt); b.type = "button"; return b; }
  function mount(opts) {
    opts = opts || {};
    var doc = opts.document || root.document;
    if (!doc) throw new Error("mount necesita document.");
    var ad = typeof opts.adapter === "string" ? adapter(opts.adapter) : (opts.adapter && opts.adapter.specialty ? register(opts.appId || "app", opts.adapter) : null);
    if (!ad) throw new Error("Falta el adaptador.");
    pendKey(opts.appId);
    if (typeof opts.known !== "function") throw new Error("mount necesita known(): nombre, apellidos y folio del paciente activo.");
    var toast = typeof opts.toast === "function" ? opts.toast : function () {};
    var known = function () { try { return opts.known(); } catch (_) { return undefined; } };
    var memAudio = opts.audioStore || null;
    var audioOpt = memAudio ? { store: memAudio } : undefined;
    var allowDictado = dictadoAllowedFor(opts.appId, opts);
    var allowEscucha = escuchaAllowedFor(opts.appId, opts);
    var allowAudio = allowDictado || allowEscucha;
    var seq = 0, conf = null, activeCtrl = null;
    var rec = { mr: null, stream: null, wakeLock: null, timerInt: null, startedAt: 0, elapsedMs: 0, paused: false, mime: "", seq: 0, ctx: null, raf: 0 };

    audioStore.purgeExpired(Date.now(), audioOpt).catch(function () {});

    var bg = el(doc, "div", "ras-bg"); bg.setAttribute("role", "dialog"); bg.setAttribute("aria-modal", "true"); bg.setAttribute("aria-label", "Escriba clínico");
    var sheet = el(doc, "div", "ras-sheet"); bg.appendChild(sheet);
    var hd = el(doc, "div", "ras-hd"); var h = el(doc, "h2", "ras-title", "✍️ Escriba clínico"); var x = btn(doc, "Cerrar", "sm");
    hd.appendChild(h); hd.appendChild(x); sheet.appendChild(hd);
    var body = el(doc, "div", "ras-body"); sheet.appendChild(body);
    var aviso = el(doc, "p", "ras-note", "Apoyo documental: no sustituye el juicio clínico. Usted revisa y firma la nota (NOM-004).");
    doc.body.appendChild(bg);

    var state = { step: "texto", clean: null, data: null, modo: "pase", tipoNota: "", texto: "", consentTs: 0, dictado: false };
    function dropConf() { if (conf && conf.parentNode) conf.parentNode.removeChild(conf); conf = null; }
    function releaseAudioHw() {
      if (rec.timerInt) { clearInterval(rec.timerInt); rec.timerInt = null; }
      if (rec.raf && root.cancelAnimationFrame) { try { root.cancelAnimationFrame(rec.raf); } catch (_) {} rec.raf = 0; }
      if (rec.ctx && typeof rec.ctx.close === "function") { try { rec.ctx.close(); } catch (_) {} rec.ctx = null; }
      if (rec.mr && rec.mr.state !== "inactive") { try { rec.mr.stop(); } catch (_) {} }
      rec.mr = null;
      if (rec.stream && typeof rec.stream.getTracks === "function") {
        rec.stream.getTracks().forEach(function (t) { try { t.stop(); } catch (_) {} });
      }
      rec.stream = null;
      if (rec.wakeLock && typeof rec.wakeLock.release === "function") { try { rec.wakeLock.release(); } catch (_) {} }
      rec.wakeLock = null;
      rec.paused = false;
    }
    function refreshMic() {
      var listo = false;
      try { listo = allowDictado && typeof opts.transcribe === "function" && (typeof opts.dictadoListo !== "function" || opts.dictadoListo() === true); } catch (_) { listo = false; }
      if (doc.documentElement && doc.documentElement.classList) doc.documentElement.classList[listo ? "add" : "remove"]("ras-un-mic");
      return listo;
    }
    function close() { dropConf(); releaseAudioHw(); bg.classList.remove("open"); }
    function open() {
      audioStore.purgeExpired(Date.now(), audioOpt).catch(function () {});
      refreshMic();
      bg.classList.add("open");
      render();
    }
    x.onclick = close;

    function confirmSheet(msg, okTxt, cb) {
      dropConf();
      var c = el(doc, "div", "ras-confirm");
      c.appendChild(el(doc, "p", "", msg));
      var row = el(doc, "div", "ras-row"), no = btn(doc, "Cancelar"), si = btn(doc, okTxt, "primary");
      no.onclick = dropConf;
      si.onclick = function () { dropConf(); cb(); };
      row.appendChild(no); row.appendChild(si); c.appendChild(row); sheet.appendChild(c);
      conf = c;
    }

    function render() {
      dropConf();
      body.textContent = "";
      body.appendChild(aviso);
      if (state.step === "enviando") { body.appendChild(el(doc, "p", "ras-note", "Pidiendo el borrador…")); return; }
      if (state.step === "transcribiendo") { body.appendChild(el(doc, "p", "ras-note", "Transcribiendo audio con Whisper y limpiando datos en el teléfono…")); return; }
      if (state.step === "consentimiento") return renderConsentimiento();
      if (state.step === "grabando") return renderGrabando();
      if (state.step === "texto") return renderTexto();
      if (state.step === "revisar") return renderRevisar();
      if (state.step === "resultado") return renderResultado();
    }
    function renderTexto() {
      var pend = queue.load(opts.appId);
      if (pend) {
        var pb = el(doc, "div", "ras-box warn", "Hay un dictado ya limpio esperando red.");
        var r1 = el(doc, "div", "ras-row"), env = btn(doc, "Enviar ahora", "primary"), des = btn(doc, "Descartar");
        env.onclick = function () { state.clean = { ok: true, text: pend.text, redactions: [], warnings: [] }; state.modo = pend.modo || "pase"; state.tipoNota = pend.tipoNota || ""; enviar(); };
        des.onclick = function () { queue.clear(opts.appId); render(); };
        r1.appendChild(env); r1.appendChild(des); pb.appendChild(r1); body.appendChild(pb);
      }
      var audioSlot = el(doc, "div");
      body.appendChild(audioSlot);
      if (allowAudio) {
        audioStore.listApp(opts.appId, audioOpt).then(function (chunks) {
          if (!chunks || !chunks.length || state.step !== "texto") return;
          audioSlot.textContent = "";
          var ab = el(doc, "div", "ras-box warn", "Hay un audio temporal esperando red para transcribirse.");
          var rA = el(doc, "div", "ras-row"), tNow = btn(doc, "Transcribir ahora", "primary"), tDel = btn(doc, "Descartar audio");
          tNow.onclick = function () { state.consentTs = chunks[0].consentTs || 0; state.dictado = !chunks[0].consentTs; transcribeStoredChunks(chunks); };
          tDel.onclick = function () { audioStore.clearApp(opts.appId, audioOpt).then(function () { state.consentTs = 0; render(); }); };
          rA.appendChild(tNow); rA.appendChild(tDel); ab.appendChild(rA); audioSlot.appendChild(ab);
        }).catch(function () {});
      }
      var lm = el(doc, "label", "ras-lbl", "Modo"); var sel = el(doc, "select", "ras-in");
      Object.keys(MODOS).forEach(function (k) { var o = el(doc, "option", "", MODOS[k]); o.value = k; if (k === state.modo) o.selected = true; sel.appendChild(o); });
      lm.appendChild(sel); body.appendChild(lm);
      if (ad.notas.length) {
        var ln = el(doc, "label", "ras-lbl", "Tipo de nota"); var tn = el(doc, "select", "ras-in");
        ["(que la IA sugiera)"].concat(ad.notas).forEach(function (t, i) { var o = el(doc, "option", "", t); o.value = i ? t : ""; if (o.value === state.tipoNota) o.selected = true; tn.appendChild(o); });
        tn.onchange = function () { state.tipoNota = tn.value; };
        ln.appendChild(tn); body.appendChild(ln);
      }
      if (allowAudio) {
        var ar = el(doc, "div", "ras-row ras-mic-row");
        if (allowDictado) {
          var dbtn = btn(doc, "🎙️ Dictado del médico", "ras-audio-btn primary");
          dbtn.setAttribute("aria-label", "Dictado del médico: grabar solo tu voz");
          dbtn.onclick = function () { state.modo = sel.value; state.dictado = true; state.consentTs = 0; startRecording(); };
          ar.appendChild(dbtn);
        }
        if (allowEscucha) {
          var abtn = btn(doc, "🎙️ Escuchar consulta", "ras-audio-btn");
          abtn.setAttribute("aria-label", "Escucha de consulta: graba al paciente con su consentimiento");
          abtn.onclick = function () { state.modo = sel.value; state.dictado = false; state.step = "consentimiento"; render(); };
          ar.appendChild(abtn);
        }
        body.appendChild(ar);
        body.appendChild(el(doc, "p", "ras-note", allowEscucha
          ? "Dictado del médico: dictas tú solo, sin paciente hablando. Escucha de consulta: graba la consulta y pide consentimiento verbal."
          : "Dictado del médico: dictas tú solo, sin paciente hablando. En esta especialidad la escucha de consulta está apagada."));
      }
      var ta = el(doc, "textarea", "ras-in ras-ta"); ta.rows = 9; ta.value = state.texto;
      ta.setAttribute("aria-label", "Dictado"); ta.placeholder = "Dicte o pegue su resumen clínico. Evite nombres y datos del paciente.";
      body.appendChild(ta);
      var row = el(doc, "div", "ras-row"), go = btn(doc, "Revisar antes de enviar", "primary");
      go.onclick = function () {
        state.modo = sel.value; state.texto = ta.value;
        var r;
        try { r = prepare(ta.value, { known: known() }); } catch (_) { r = { ok: false, blockReasons: ["limpieza"] }; }
        if (!r.ok) { toast("No se envía: " + (r.blockReasons || []).join(", ")); return; }
        state.clean = r; state.step = "revisar"; render();
      };
      row.appendChild(go); body.appendChild(row);
    }
    function renderConsentimiento() {
      var ct = consentText(opts.appId);
      var box = el(doc, "div", "ras-consent-box");
      box.appendChild(el(doc, "div", "ras-lbl", ct.title));
      box.appendChild(el(doc, "p", "ras-val", ct.prompt));
      box.appendChild(el(doc, "p", "ras-note", ct.privacy));
      box.appendChild(el(doc, "p", "ras-note", ct.legalNote));
      body.appendChild(box);
      var row = el(doc, "div", "ras-row");
      var back = btn(doc, "Cancelar");
      var ok = btn(doc, "Sí, acepta — iniciar grabación", "primary");
      back.onclick = function () { state.consentTs = 0; state.step = "texto"; render(); };
      ok.onclick = function () { state.consentTs = Date.now(); startRecording(); };
      row.appendChild(back); row.appendChild(ok);
      body.appendChild(row);
    }
    function formatElapsed(ms) {
      var sec = Math.max(0, Math.floor(ms / 1000));
      return pad2(Math.floor(sec / 60)) + ":" + pad2(sec % 60);
    }
    function startRecording() {
      var nav = root.navigator;
      if (!nav || !nav.mediaDevices || typeof nav.mediaDevices.getUserMedia !== "function" || typeof root.MediaRecorder !== "function") {
        toast("Este navegador no permite grabación de audio en PWA; puedes usar texto o dictado del teclado.");
        state.step = "texto"; render();
        return;
      }
      var rSeq = ++rec.seq;
      audioStore.clearApp(opts.appId, audioOpt).catch(function () {});
      nav.mediaDevices.getUserMedia({ audio: true }).then(function (stream) {
        if (rSeq !== rec.seq) { stream.getTracks().forEach(function (t) { try { t.stop(); } catch (_) {} }); return; }
        rec.stream = stream;
        rec.mime = pickAudioMime(root.MediaRecorder);
        var mrOpts = { audioBitsPerSecond: 28000 };
        if (rec.mime) mrOpts.mimeType = rec.mime;
        try { rec.mr = new root.MediaRecorder(stream, mrOpts); }
        catch (_) { rec.mr = new root.MediaRecorder(stream); rec.mime = rec.mr.mimeType || "audio/webm"; }
        rec.startedAt = Date.now(); rec.elapsedMs = 0; rec.paused = false;
        rec.mr.ondataavailable = function (ev) {
          if (!ev || !ev.data || !ev.data.size) return;
          audioStore.saveChunk(opts.appId, {
            mimeType: rec.mime || ev.data.type || "audio/webm",
            consentTs: state.consentTs,
            size: ev.data.size,
            blob: ev.data
          }, audioOpt).catch(function () {});
        };
        if (nav.wakeLock && typeof nav.wakeLock.request === "function") {
          nav.wakeLock.request("screen").then(function (wl) { rec.wakeLock = wl; }).catch(function () {});
        }
        rec.mr.start(AUDIO_TIMESLICE_MS);
        state.step = "grabando";
        render();
      }, function () {
        toast("Permiso de micrófono denegado.");
        state.consentTs = 0;
        state.step = "texto"; render();
      });
    }
    function renderGrabando() {
      var card = el(doc, "div", "ras-rec-card");
      var head = el(doc, "div", "ras-rec-head");
      var dot = el(doc, "span", "ras-dot" + (rec.paused ? " paused" : ""));
      var lbl = el(doc, "span", "ras-lbl", rec.paused ? "Pausado" : (state.dictado ? "Dictando…" : "Escuchando encuentro…"));
      head.appendChild(dot); head.appendChild(lbl); card.appendChild(head);
      var timerEl = el(doc, "div", "ras-rec-timer", formatElapsed(rec.elapsedMs));
      card.appendChild(timerEl);
      var meter = el(doc, "div", "ras-meter");
      var meterBar = el(doc, "div", "ras-meter-bar");
      meter.appendChild(meterBar); card.appendChild(meter);
      card.appendChild(el(doc, "p", "ras-note", state.dictado ? "Dicta con voz clara, sin nombres del paciente. Mantén la pantalla encendida." : "Consentimiento registrado. Mantén la pantalla encendida durante la grabación."));
      body.appendChild(card);

      if (rec.timerInt) clearInterval(rec.timerInt);
      rec.timerInt = setInterval(function () {
        if (!rec.paused && rec.startedAt) {
          timerEl.textContent = formatElapsed(rec.elapsedMs + (Date.now() - rec.startedAt));
        }
      }, 500);
      if (root.AudioContext && rec.stream && !rec.ctx) {
        try {
          rec.ctx = new root.AudioContext();
          var srcNode = rec.ctx.createMediaStreamSource(rec.stream);
          var an = rec.ctx.createAnalyser(); an.fftSize = 64;
          srcNode.connect(an);
          var buf = new Uint8Array(an.frequencyBinCount);
          var tick = function () {
            if (state.step !== "grabando") return;
            an.getByteTimeDomainData(buf);
            var sum = 0, i;
            for (i = 0; i < buf.length; i++) { var d = (buf[i] - 128) / 128; sum += d * d; }
            var pct = Math.min(100, Math.round(Math.sqrt(sum / buf.length) * 260));
            meterBar.style.width = pct + "%";
            if (root.requestAnimationFrame) rec.raf = root.requestAnimationFrame(tick);
          };
          tick();
        } catch (_) {}
      }

      var row = el(doc, "div", "ras-row");
      var pauseBtn = btn(doc, rec.paused ? "Reanudar" : "Pausar");
      var discBtn = btn(doc, "Descartar");
      var stopBtn = btn(doc, state.dictado ? "Detener y redactar" : "Detener y transcribir", "primary");
      pauseBtn.onclick = function () {
        if (!rec.mr) return;
        try {
          if (!rec.paused && typeof rec.mr.pause === "function") {
            rec.mr.pause(); rec.elapsedMs += Date.now() - rec.startedAt; rec.paused = true;
          } else if (rec.paused && typeof rec.mr.resume === "function") {
            rec.mr.resume(); rec.startedAt = Date.now(); rec.paused = false;
          }
          render();
        } catch (_) {}
      };
      discBtn.onclick = function () {
        rec.seq++;
        releaseAudioHw();
        audioStore.clearApp(opts.appId, audioOpt).then(function () {
          state.consentTs = 0; state.step = "texto"; render();
          toast("Grabación descartada y borrada.");
        });
      };
      stopBtn.onclick = function () {
        var mr = rec.mr;
        var finish = function () {
          releaseAudioHw();
          audioStore.listApp(opts.appId, audioOpt).then(function (chunks) {
            if (!chunks.length) {
              toast("No se capturó audio.");
              state.step = "texto"; render();
              return;
            }
            transcribeStoredChunks(chunks);
          });
        };
        if (mr && mr.state !== "inactive") {
          mr.onstop = function () { setTimeout(finish, 50); };
          try { mr.stop(); } catch (_) { finish(); }
        } else {
          finish();
        }
      };
      row.appendChild(pauseBtn); row.appendChild(discBtn); row.appendChild(stopBtn);
      body.appendChild(row);
    }
    function transcribeStoredChunks(chunks) {
      var online = typeof opts.isOnline === "function" ? opts.isOnline() : (root.navigator ? root.navigator.onLine !== false : true);
      if (!online) {
        toast("Sin red: el audio temporal quedó en IndexedDB y se transcribirá al volver la red.");
        state.step = "texto"; render();
        return;
      }
      if (typeof opts.transcribe !== "function") {
        toast("La app no tiene puente de transcripción configurado.");
        state.step = "texto"; render();
        return;
      }
      var groups = groupChunksByMaxBytes(chunks, AUDIO_MAX_BYTES);
      var g = ++seq;
      state.step = "transcribiendo"; render();
      var parts = [], idx = 0;
      function nextGroup() {
        if (g !== seq) return Promise.resolve();
        if (idx >= groups.length) return Promise.resolve(parts);
        var grp = groups[idx], curIdx = idx++;
        var mime = (grp[0] && grp[0].mimeType) || "audio/webm";
        var blobPromise;
        if (grp.length === 1 && grp[0].audioBase64) {
          blobPromise = Promise.resolve(grp[0].audioBase64);
        } else {
          var blobs = grp.map(function (c) { return c.blob; }).filter(Boolean);
          var joined = (typeof root.Blob === "function" && blobs.length > 1) ? new root.Blob(blobs, { type: mime }) : (blobs[0] || "");
          blobPromise = grp[0] && grp[0].audioBase64 ? Promise.resolve(grp[0].audioBase64) : blobToBase64(joined);
        }
        return blobPromise.then(function (b64) {
          var tReq = buildTranscribeRequest(b64, mime, ad.specialty, curIdx, groups.length);
          return runWithAbort(function (signal) {
            return opts.transcribe(tReq, { signal: signal });
          }, REQUEST_TIMEOUT_MS, function (ctrl) { activeCtrl = ctrl; });
        }).then(function (rawRes) {
          if (g !== seq) return;
          var vr = validateTranscribeResponse(rawRes);
          if (!vr.ok) throw new Error(vr.error);
          parts.push(vr.text);
          return nextGroup();
        });
      }
      nextGroup().then(function () {
        activeCtrl = null;
        if (g !== seq) return;
        return audioStore.clearApp(opts.appId, audioOpt).then(function () {
          var line = state.dictado ? "" : consentStamp(state.consentTs);
          var bodyTxt = parts.join("\n").trim();
          var combined = ((line ? line + "\n" : "") + (state.texto ? state.texto.trim() + "\n" : "") + bodyTxt).trim();
          state.texto = combined;
          var r;
          try { r = prepare(combined, { known: known() }); } catch (_) { r = { ok: false, blockReasons: ["limpieza"] }; }
          if (!r.ok) {
            toast("Transcripción bloqueada por datos personales: " + (r.blockReasons || []).join(", "));
            state.step = "texto"; render();
            return;
          }
          state.clean = r;
          if (state.dictado && !needsReview(r)) { toast("Dictado limpio: redactando la nota…"); enviar(); return; }
          state.step = "revisar"; render();
        });
      }, function (err) {
        activeCtrl = null;
        if (g !== seq) return;
        toast(str(err && err.message) || "No se pudo transcribir el audio.");
        state.step = "texto"; render();
      });
    }

    function renderRevisar() {
      body.appendChild(el(doc, "p", "ras-lbl", "Esto es exactamente lo que se enviará a la IA:"));
      body.appendChild(el(doc, "pre", "ras-pre", state.clean.text));
      if (state.clean.redactions && state.clean.redactions.length) body.appendChild(el(doc, "p", "ras-note", "Se ocultaron " + state.clean.redactions.length + " dato(s) del paciente."));
      (state.clean.warnings || []).forEach(function (w) { body.appendChild(el(doc, "p", "ras-box warn", "Revise: " + str(w.tipo) + (w.muestra ? " «" + str(w.muestra) + "»" : ""))); });
      var row = el(doc, "div", "ras-row"), back = btn(doc, "Editar"), go = btn(doc, "Enviar a la IA", "primary");
      back.onclick = function () { state.step = "texto"; render(); };
      go.onclick = enviar;
      row.appendChild(back); row.appendChild(go); body.appendChild(row);
    }
    function enviar() {
      var req;
      try { req = buildRequest(state.clean.text, { adapter: ad, modo: state.modo, tipoNota: state.tipoNota, known: known() }); }
      catch (e) { toast(str(e && e.message)); return; }
      var src = state.clean.text, m = state.modo, tn = state.tipoNota, item = { text: src, modo: m, tipoNota: tn };
      var online = typeof opts.isOnline === "function" ? opts.isOnline() : (root.navigator ? root.navigator.onLine !== false : true);
      if (!online) {
        if (queue.save(opts.appId, item, { known: known() })) { toast("Sin red: el dictado limpio queda en espera en esta pestaña."); close(); }
        else { state.texto = state.texto || src; state.step = "texto"; render(); toast("Sin red y no se pudo guardar en espera; el texto sigue en el cuadro."); }
        return;
      }
      if (typeof opts.send !== "function") { toast("La app no tiene envío configurado."); return; }
      var g = ++seq;
      state.step = "enviando"; render();
      runWithAbort(function (signal) {
        return opts.send(req, { signal: signal });
      }, REQUEST_TIMEOUT_MS, function (ctrl) { activeCtrl = ctrl; }).then(function (txt) {
        activeCtrl = null;
        if (g !== seq) return;
        var p = parseResponse(txt, { adapter: ad, modo: m, source: src });
        if (!p.ok) {
          state.texto = state.texto || src; state.step = "revisar"; render();
          body.appendChild(el(doc, "p", "ras-box warn", p.errors[0]));
          if (p.raw) body.appendChild(el(doc, "pre", "ras-pre", p.raw));
          return;
        }
        queue.clear(opts.appId);
        state.data = p.data; state.step = "resultado"; render();
      }, function (e) {
        activeCtrl = null;
        if (g !== seq) return;
        var ok = queue.save(opts.appId, item, { known: known() });
        state.texto = state.texto || src; state.step = "revisar"; render();
        toast("No se pudo enviar" + (e && e.message ? ": " + str(e.message) : "") + (ok ? ". El dictado limpio queda en espera." : ". El texto sigue en el cuadro."));
      });
    }
    function renderResultado() {
      var d = state.data;
      d.alertas_verificacion.forEach(function (a) { body.appendChild(el(doc, "p", "ras-box warn", "⚠️ " + a)); });
      if (d.campos_faltantes.length) body.appendChild(el(doc, "p", "ras-box", "Faltan: " + d.campos_faltantes.join(", ")));
      var cur = {};
      Object.keys(opts.fieldMap || {}).forEach(function (k) { var id = opts.fieldMap[k]; try { cur[id] = typeof opts.readField === "function" ? opts.readField(id) : ""; } catch (_) { cur[id] = ""; } });
      var items = plan(d, opts.fieldMap, cur), insertBtns = [], sinDato = [];
      if (typeof opts.writeField === "function" && items.some(function (q) { return q.accion !== "sin_dato"; })) {
        var all = btn(doc, "✅ Insertar nota completa", "primary ras-all");
        all.onclick = function () {
          var n = 0;
          insertBtns.forEach(function (ib) {
            if (ib.btn.disabled) return;
            var wrote = opts.writeField(ib.p.destino, ib.p.valor, "insertar");
            if (wrote !== false) { ib.btn.disabled = true; ib.btn.textContent = "✓ Insertado"; n++; }
          });
          all.disabled = true; all.textContent = "✓ Nota insertada (" + n + " campo" + (n === 1 ? "" : "s") + ")";
          toast("Nota insertada en " + n + " campo(s). Revísala y fírmala.");
        };
        body.appendChild(all);
      }
      items.forEach(function (p) {
        if (p.accion === "sin_dato") { sinDato.push(p.etiqueta); return; }
        var card = el(doc, "div", "ras-field");
        card.appendChild(el(doc, "div", "ras-lbl", p.etiqueta));
        card.appendChild(el(doc, "div", "ras-val" + (p.accion === "sin_dato" ? " muted" : ""), p.valor));
        if (p.accion !== "sin_dato" && typeof opts.writeField === "function") {
          var r = el(doc, "div", "ras-row");
          var ins = btn(doc, p.actual ? "Agregar al final" : "Insertar", "primary");
          ins.onclick = function () {
            var wrote = opts.writeField(p.destino, p.valor, "insertar");
            if (wrote !== false) { ins.disabled = true; ins.textContent = "✓ Insertado"; }
          };
          insertBtns.push({ p: p, btn: ins });
          r.appendChild(ins);
          if (p.actual) {
            var rep = btn(doc, "Reemplazar");
            rep.onclick = function () {
              confirmSheet("El campo «" + p.etiqueta + "» ya tiene texto. ¿Reemplazarlo?", "Reemplazar", function () {
                var wrote = opts.writeField(p.destino, p.valor, "reemplazar");
                if (wrote !== false) { rep.disabled = true; ins.disabled = true; rep.textContent = "✓ Reemplazado"; }
              });
            };
            r.appendChild(rep);
          }
          card.appendChild(r);
        }
        body.appendChild(card);
      });
      if (sinDato.length) body.appendChild(el(doc, "p", "ras-note", "Sin dato en el dictado: " + sinDato.join(", ") + "."));
      var lines = handoffLines(d);
      if (lines.length) {
        body.appendChild(el(doc, "div", "ras-lbl", "Pendientes de guardia"));
        body.appendChild(el(doc, "pre", "ras-pre", lines.join("\n")));
        if (typeof opts.addPendientes === "function") {
          var ap = btn(doc, "Agregar a Entrega de guardia", "primary");
          ap.onclick = function () { opts.addPendientes(lines); ap.disabled = true; ap.textContent = "✓ Agregados"; };
          body.appendChild(ap);
        }
      }
      var row = el(doc, "div", "ras-row"), cp = btn(doc, "Copiar borrador"), nuevo = btn(doc, "Nuevo dictado");
      cp.onclick = function () {
        var fail = function () { toast("No se pudo copiar."); };
        try { Promise.resolve(root.navigator.clipboard.writeText(noteText(d))).then(function () { toast("Borrador copiado."); }, fail); } catch (_) { fail(); }
      };
      nuevo.onclick = function () { state = { step: "texto", clean: null, data: null, modo: state.modo, tipoNota: state.tipoNota, texto: "", consentTs: 0, dictado: false }; render(); };
      row.appendChild(cp); row.appendChild(nuevo); body.appendChild(row);
    }

    var b = btn(doc, allowDictado ? "🎙️ Dictar nota" : "✍️ Escriba", "ras-launch");
    b.setAttribute("aria-label", allowDictado ? "Dictar la nota con el Escriba clínico" : "Abrir el Escriba clínico");
    refreshMic();
    b.onclick = open;
    var host = opts.button || opts.container;
    if (host) host.appendChild(b);
    if (allowAudio && root.location && str(root.location.hash) === "#dictar") {
      try { if (root.history && typeof root.history.replaceState === "function") root.history.replaceState(null, "", str(root.location.pathname) + str(root.location.search)); } catch (_) {}
      setTimeout(function () {
        try {
          var panel = host && typeof host.closest === "function" ? host.closest(".tab-panel") : null;
          var nb = panel && panel.id && typeof doc.querySelector === "function" ? doc.querySelector('.nav-btn[data-tab="' + panel.id + '"]') : null;
          if (nb && typeof nb.click === "function") nb.click();
        } catch (_) {}
        open();
      }, 300);
    }
    return {
      open: open, close: close, button: b, element: bg, refreshMic: refreshMic,
      purge: function () {
        seq++;
        rec.seq++;
        if (activeCtrl && typeof activeCtrl.abort === "function") { try { activeCtrl.abort(); } catch (_) {} }
        activeCtrl = null;
        releaseAudioHw();
        queue.clear(opts.appId);
        audioStore.clearApp(opts.appId, audioOpt).catch(function () {});
        state = { step: "texto", clean: null, data: null, modo: "pase", tipoNota: "", texto: "", consentTs: 0, dictado: false };
        close();
      }
    };
  }

  /* -------------------------------------------------------- autodiagnóstico */
  function memStore() {
    var d = {};
    return { getItem: function (k) { return hasOwn(d, k) ? d[k] : null; }, setItem: function (k, v) { d[k] = String(v); }, removeItem: function (k) { delete d[k]; }, _d: d };
  }
  function selfTest(core) {
    var c;
    try { c = getCore(core); } catch (_) { return [{ name: "S0. RACore 1.2 disponible", pass: false }]; }
    var ad = { id: "prueba", specialty: "mg", label: "Prueba", campos: [{ key: "lateralidad", label: "Lateralidad" }], faltantes: ["peso"], notas: ["evolucion"], reglas: [] };
    var T = [
      ["S1. versión 1.2.0 y marca de no referido", function () { return VERSION === "1.2.0" && NO_REF === "[No referido — verificar]"; }],
      ["S2. texto con CURP y teléfono se limpia antes de enviar", function () { var r = prepare("Paciente con CURP XEXX010101HNEXXXA4 tel 4490000000, TA 120/80", { core: c }); return r.ok && r.text.indexOf("XEXX") < 0 && r.text.indexOf("4490000000") < 0 && r.text.indexOf("120/80") >= 0; }],
      ["S3. buildRequest rechaza texto sin limpiar", function () { try { buildRequest("CURP XEXX010101HNEXXXA4", { core: c, adapter: ad }); return false; } catch (_) { return true; } }],
      ["S4. buildRequest: specialty, task scribe y sin audio", function () { var b = buildRequest("FC 80, refiere dolor", { core: c, adapter: ad, modo: "pase" }); var s = JSON.stringify(b); return b.specialty === "mg" && b.task === "scribe" && s.indexOf("inlineData") < 0 && s.indexOf("audio") < 0; }],
      ["S5. JSON inválido no llena nada", function () { var p = parseResponse("no es json"); return p.ok === false && p.data === null; }],
      ["S6. campos vacíos salen como no referido", function () { var p = parseResponse("{\"campos_nom004\":{\"subjetivo\":\"dolor\"}}"); return p.ok && p.data.campos_nom004.subjetivo === "dolor" && p.data.campos_nom004.plan_manejo === NO_REF && p.data.campos_nom004.signos_vitales.ta === NO_REF; }],
      ["S7. signo vital inventado se quita y se avisa", function () { var p = parseResponse("{\"campos_nom004\":{\"signos_vitales\":{\"fc\":\"80\",\"ta\":\"120/80\"}}}", { source: "FC 80" }); var sv = p.data.campos_nom004.signos_vitales; return sv.fc === "80" && sv.ta === NO_REF && p.data.alertas_verificacion.length === 1; }],
      ["S8. dosis que no estaba en el dictado genera alerta", function () { var p = parseResponse("{\"campos_nom004\":{\"plan_manejo\":\"paracetamol 500 mg\"}}", { source: "dar paracetamol" }); return p.data.alertas_verificacion.some(function (a) { return a.indexOf("500 mg") >= 0; }); }],
      ["S9. campo con texto previo pide confirmar", function () { var p = parseResponse("{\"campos_nom004\":{\"subjetivo\":\"dolor\",\"objetivo\":\"abdomen blando\"}}"); var pl = plan(p.data, { "nom.subjetivo": "a", "nom.objetivo": "b", "nom.pronostico": "c" }, { a: "ya escrito", b: "" }); return pl[0].accion === "confirmar" && pl[1].accion === "insertar" && pl[2].accion === "sin_dato"; }],
      ["S10. pendientes: prioridad y categoría válidas", function () { var p = parseResponse("{\"pendientes_guardia\":[{\"texto\":\"BH control\",\"prioridad\":\"ALTA\",\"categoria\":\"laboratorio\"},{\"texto\":\"x\",\"prioridad\":\"urgente\",\"categoria\":\"otra\"},{\"texto\":\"\"}]}"); return p.data.pendientes_guardia.length === 2 && handoffLines(p.data)[0] === "[ALTA] laboratorio: BH control" && p.data.pendientes_guardia[1].prioridad === "media"; }],
      ["S11. cola sin red: solo texto limpio y clave ra_v1_<app>_scribe_pend", function () { var st = memStore(); var a = queue.save("mg", { text: "CURP XEXX010101HNEXXXA4" }, { storage: st, core: c }); var b = queue.save("mg", { text: "FC 80", modo: "pase" }, { storage: st, core: c }); var k = Object.keys(st._d); return a === false && b === true && k.length === 1 && k[0] === "ra_v1_mg_scribe_pend"; }],
      ["S12. instrucción con reglas duras y sin pedir dosis nuevas", function () { var s = systemInstruction("pase", normalize("prueba", ad)); return s.indexOf(NO_REF) >= 0 && s.indexOf("No propongas") >= 0 && s.indexOf("lateralidad") >= 0; }],
      ["S13. Psiq audio apagado por defecto; MG permitido si opt-in", function () { return audioAllowedFor("psiq", { audio: { enabled: true } }) === false && audioAllowedFor("psiq", { audio: { enabled: true, allowPsiq: true } }) === true && audioAllowedFor("mg", { audio: { enabled: true } }) === true && audioAllowedFor("mg", {}) === false; }],
      ["S14. consentimiento Pedi nombra madre/padre/tutor y timestamp válido", function () { var p = consentText("pedi"); var st = consentStamp(Date.UTC(2026, 11, 7, 15, 30)); return /madre|padre|tutor/i.test(p.prompt) && /^Consentimiento verbal para grabación con fines de documentación: sí \(\d{4}-\d{2}-\d{2} \d{2}:\d{2}\)$/.test(st); }],
      ["S15. pickAudioMime elige audio/mp4 (Safari) o audio/webm;codecs=opus (Chrome)", function () { var s = pickAudioMime({ isTypeSupported: function (m) { return m === "audio/mp4"; } }); var c2 = pickAudioMime({ isTypeSupported: function (m) { return m === "audio/webm;codecs=opus"; } }); return s === "audio/mp4" && c2 === "audio/webm;codecs=opus"; }],
      ["S16. candado Whisper: acepta whisper-large-v3-turbo y descarta Gemini o vacío", function () { var ok = validateTranscribeResponse({ text: "dolor torácico", model: "@cf/openai/whisper-large-v3-turbo" }); var badG = validateTranscribeResponse({ text: "hola", model: "gemini-2.5-flash" }); var badE = validateTranscribeResponse({ text: "hola", model: "" }); return ok.ok === true && badG.ok === false && badE.ok === false; }],
      ["S17. buildTranscribeRequest usa task transcribir y no contamina buildRequest", function () { var tr = buildTranscribeRequest("QUJDRA==", "audio/mp4", "mg", 0, 1); var br = buildRequest("FC 80", { core: c, adapter: ad }); return tr.task === "transcribir" && tr.audioBase64 === "QUJDRA==" && JSON.stringify(br).indexOf("audio") < 0 && JSON.stringify(br).indexOf("inlineData") < 0; }],
      ["S19. Dictado del médico y Escucha de consulta: permisos por especialidad (Psiq solo dicta; Escucha apagada salvo allowPsiq)", function () { var o = { audio: { enabled: true } }; return dictadoAllowedFor("mg", o) && escuchaAllowedFor("mg", o) && dictadoAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }) && !escuchaAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }) && escuchaAllowedFor("psiq", { audio: { enabled: true, allowPsiq: true } }) && !dictadoAllowedFor("mg", { audio: false }) && !escuchaAllowedFor("mg", { audio: { enabled: true, escucha: false } }); }],
      ["S20. paso directo solo si la limpieza no ocultó ni avisó nada", function () { return needsReview({ ok: true, redactions: [], warnings: [] }) === false && needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && needsReview({ ok: true, redactions: [], warnings: [{ tipo: "nombre" }] }) === true && needsReview({ ok: false }) === true && needsReview(null) === true; }],
      ["S18. almacen temporal en memoria guarda, lista y purga (>24 h / clearApp)", function () { var st = {}, now = Date.now(), ok = true; audioStore.saveChunk("mg", { id: "old", ts: now - AUDIO_TTL_MS - 5000, size: 10 }, { store: st }); audioStore.saveChunk("mg", { id: "new", ts: now, size: 10 }, { store: st }); if (!st.old || !st.new) ok = false; audioStore.purgeExpired(now, { store: st }); if (st.old || !st.new) ok = false; audioStore.clearApp("mg", { store: st }); return ok && !st.new; }]
    ];
    return T.map(function (t) { var pass = false; try { pass = t[1]() === true; } catch (_) { pass = false; } return { name: t[0], pass: pass }; });
  }

  var RAScribe = {
    version: VERSION, schema: SCHEMA, NO_REF: NO_REF, MODOS: MODOS, CATEGORIAS: CATEGORIAS.slice(), PRIORIDADES: PRIORIDADES.slice(),
    AUDIO_DB: AUDIO_DB, AUDIO_STORE: AUDIO_STORE, AUDIO_MAX_BYTES: AUDIO_MAX_BYTES, AUDIO_TTL_MS: AUDIO_TTL_MS,
    register: register, adapter: adapter, systemInstruction: systemInstruction,
    prepare: prepare, isClean: isClean, buildRequest: buildRequest,
    audioAllowedFor: audioAllowedFor, dictadoAllowedFor: dictadoAllowedFor, escuchaAllowedFor: escuchaAllowedFor, needsReview: needsReview, pickAudioMime: pickAudioMime, consentText: consentText, consentStamp: consentStamp,
    buildTranscribeRequest: buildTranscribeRequest, validateTranscribeResponse: validateTranscribeResponse, audioStore: audioStore,
    parseResponse: parseResponse, guard: guard, plan: plan, handoffLines: handoffLines, noteText: noteText,
    queue: queue, pendKey: pendKey, mount: mount, selfTest: selfTest
  };
  if (root) root.RAScribe = RAScribe;
  if (typeof module !== "undefined" && module.exports) module.exports = RAScribe;
})(typeof window !== "undefined" ? window : (typeof globalThis !== "undefined" ? globalThis : this));
