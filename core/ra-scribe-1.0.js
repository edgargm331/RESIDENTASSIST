/* ra-scribe-1.0.js — Escriba clínico de Resident Assist (núcleo compartido · offline · ES5 puro)
   Propuesta: docs/PROPUESTA-ESCRIBA.md. Decisiones del médico: DECISIONES-MEDICO.md filas 77–79.
   - Sin audio: solo texto dictado por el médico o pegado (fila 77).
   - Todo texto pasa por RACore.pii.prepareForAi (perfil estricto) y por la vista previa antes de enviarse.
   - No toca el puente: arma el cuerpo con RACore.bridge.body(specialty, {task:"scribe"}) y la app lo envía con su propio token.
   - Sin claves en localStorage. Solo sessionStorage["ra_v1_<app>_scribe_pend"] con texto ya limpio, cuando no hay red (fila 79).
   - Nada se inserta sin que el médico lo acepte campo por campo; si el campo ya tiene texto, pide confirmar en hoja propia.
   - Cero alert/confirm/prompt. Todo se pinta con textContent (nunca innerHTML con datos).
   Autor y responsable clínico: Dr. Edgar Leonardo Garduño Martínez. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var SCHEMA = "1.0";
  var NO_REF = "[No referido — verificar]";
  var MAX_CHARS = 12000;
  var MAX_FIELD = 4000;
  var MAX_PEND = 30;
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
    var a = {
      id: id, specialty: cfg.specialty, label: str(cfg.label) || id,
      campos: (cfg.campos || []).filter(function (c) { return c && typeof c.key === "string" && /^[a-z0-9_]{1,40}$/.test(c.key); })
        .map(function (c) { return { key: c.key, label: str(c.label) || c.key }; }),
      faltantes: (cfg.faltantes || []).map(str).filter(Boolean),
      notas: (cfg.notas || []).map(str).filter(Boolean),
      reglas: (cfg.reglas || []).map(str).filter(Boolean)
    };
    return a;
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
      "6. Responde SOLO con un objeto JSON válido, sin texto antes ni después, con esta forma:",
      JSON.stringify(plantilla)
    ];
    if (ad && ad.reglas.length) l.push("Reglas de la especialidad (" + ad.label + "):\n- " + ad.reglas.join("\n- "));
    if (ad && ad.faltantes.length) l.push("Si falta alguno de estos datos, agrégalo a campos_faltantes: " + ad.faltantes.join("; ") + ".");
    if (ad && ad.notas.length) l.push("Tipos de nota disponibles para tipo_nota_sugerido: " + ad.notas.join(", ") + ".");
    return l.join("\n");
  }

  /* --------------------------------------------- limpieza (antes de enviar) */
  /* known: { nombre, apellidos, folio, ... } igual que prepareForAi. */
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
  /* El texto solo se envía si ya está limpio: limpiarlo otra vez no debe cambiar nada. */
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
  /* fieldMap: { "nom.subjetivo": "id-del-campo", "sv.ta": "...", "esp.lateralidad": "..." }
     current: { "id-del-campo": "texto actual" }. Devuelve qué hacer con cada campo; no toca nada. */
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

  /* --------------------------------------------------------------- interfaz */
  /* mount(opts): opts = {
       appId, adapter (id o cfg), button (elemento donde va el botón) o container,
       known(): {nombre, apellidos, folio} del paciente activo (para limpiar),
       fieldMap, readField(id) -> texto, writeField(id, texto, modo "insertar"|"reemplazar"),
       addPendientes(lineas[]), send(body) -> Promise<texto de la IA>, isOnline() opcional, toast(msg) opcional }
     La app envía con su propio token y proxy (RACore.bridge.headers); el núcleo nunca toca el token. */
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
    /* known() es obligatorio: sin el nombre del paciente activo, un nombre dictado sin etiqueta solo daría aviso. */
    if (typeof opts.known !== "function") throw new Error("mount necesita known(): nombre, apellidos y folio del paciente activo.");
    var toast = typeof opts.toast === "function" ? opts.toast : function () {};
    var known = function () { try { return opts.known(); } catch (_) { return undefined; } };
    var seq = 0, conf = null;

    var bg = el(doc, "div", "ras-bg"); bg.setAttribute("role", "dialog"); bg.setAttribute("aria-modal", "true"); bg.setAttribute("aria-label", "Escriba clínico");
    var sheet = el(doc, "div", "ras-sheet"); bg.appendChild(sheet);
    var hd = el(doc, "div", "ras-hd"); var h = el(doc, "h2", "ras-title", "✍️ Escriba clínico"); var x = btn(doc, "Cerrar", "sm");
    hd.appendChild(h); hd.appendChild(x); sheet.appendChild(hd);
    var body = el(doc, "div", "ras-body"); sheet.appendChild(body);
    var aviso = el(doc, "p", "ras-note", "Apoyo documental: no sustituye el juicio clínico. Dicte o pegue su resumen; no grabe al paciente. Usted revisa y firma la nota (NOM-004).");
    doc.body.appendChild(bg);

    var state = { step: "texto", clean: null, data: null, modo: "pase", tipoNota: "", texto: "" };
    function dropConf() { if (conf && conf.parentNode) conf.parentNode.removeChild(conf); conf = null; }
    function close() { dropConf(); bg.classList.remove("open"); }
    function open() { bg.classList.add("open"); render(); }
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
      var lm = el(doc, "label", "ras-lbl", "Modo"); var sel = el(doc, "select", "ras-in");
      Object.keys(MODOS).forEach(function (k) { var o = el(doc, "option", "", MODOS[k]); o.value = k; if (k === state.modo) o.selected = true; sel.appendChild(o); });
      lm.appendChild(sel); body.appendChild(lm);
      if (ad.notas.length) {
        var ln = el(doc, "label", "ras-lbl", "Tipo de nota"); var tn = el(doc, "select", "ras-in");
        ["(que la IA sugiera)"].concat(ad.notas).forEach(function (t, i) { var o = el(doc, "option", "", t); o.value = i ? t : ""; if (o.value === state.tipoNota) o.selected = true; tn.appendChild(o); });
        tn.onchange = function () { state.tipoNota = tn.value; };
        ln.appendChild(tn); body.appendChild(ln);
      }
      var ta = el(doc, "textarea", "ras-in ras-ta"); ta.rows = 9; ta.value = state.texto;
      ta.setAttribute("aria-label", "Dictado"); ta.placeholder = "Dicte con el micrófono del teclado o pegue su resumen. Evite nombres y datos del paciente.";
      body.appendChild(ta);
      var row = el(doc, "div", "ras-row"), go = btn(doc, "Revisar antes de enviar", "primary");
      go.onclick = function () {
        state.modo = sel.value; state.texto = ta.value;
        var r;
        try { r = prepare(ta.value, { known: known() }); } catch (e) { r = { ok: false, blockReasons: ["limpieza"] }; }
        if (!r.ok) { toast("No se envía: " + (r.blockReasons || []).join(", ")); return; }
        state.clean = r; state.step = "revisar"; render();
      };
      row.appendChild(go); body.appendChild(row);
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
      /* Se fija todo lo de esta petición: si llega tarde (otro dictado, otro paciente o «Fin de guardia»), se descarta. */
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
      Promise.resolve().then(function () { return opts.send(req); }).then(function (txt) {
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
      plan(d, opts.fieldMap, cur).forEach(function (p) {
        var card = el(doc, "div", "ras-field");
        card.appendChild(el(doc, "div", "ras-lbl", p.etiqueta));
        card.appendChild(el(doc, "div", "ras-val" + (p.accion === "sin_dato" ? " muted" : ""), p.valor));
        if (p.accion !== "sin_dato" && typeof opts.writeField === "function") {
          var r = el(doc, "div", "ras-row");
          var ins = btn(doc, p.actual ? "Agregar al final" : "Insertar", "primary");
          ins.onclick = function () { opts.writeField(p.destino, p.valor, "insertar"); ins.disabled = true; ins.textContent = "✓ Insertado"; };
          r.appendChild(ins);
          if (p.actual) {
            var rep = btn(doc, "Reemplazar");
            rep.onclick = function () { confirmSheet("El campo «" + p.etiqueta + "» ya tiene texto. ¿Reemplazarlo?", "Reemplazar", function () { opts.writeField(p.destino, p.valor, "reemplazar"); rep.disabled = true; ins.disabled = true; rep.textContent = "✓ Reemplazado"; }); };
            r.appendChild(rep);
          }
          card.appendChild(r);
        }
        body.appendChild(card);
      });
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
      nuevo.onclick = function () { state = { step: "texto", clean: null, data: null, modo: state.modo, tipoNota: state.tipoNota, texto: "" }; render(); };
      row.appendChild(cp); row.appendChild(nuevo); body.appendChild(row);
    }

    var b = btn(doc, "✍️ Escriba", "ras-launch");
    b.setAttribute("aria-label", "Abrir el Escriba clínico");
    b.onclick = open;
    var host = opts.button || opts.container;
    if (host) host.appendChild(b);
    return {
      open: open, close: close, button: b, element: bg,
      /* «Fin de guardia»: borra el borrador en memoria y la cola de esta pestaña. */
      purge: function () { seq++; queue.clear(opts.appId); state ={ step: "texto", clean: null, data: null, modo: "pase", tipoNota: "", texto: "" }; close(); }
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
      ["S1. versión 1.0.0 y marca de no referido", function () { return VERSION === "1.0.0" && NO_REF === "[No referido — verificar]"; }],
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
      ["S12. instrucción con reglas duras y sin pedir dosis nuevas", function () { var s = systemInstruction("pase", normalize("prueba", ad)); return s.indexOf(NO_REF) >= 0 && s.indexOf("No propongas") >= 0 && s.indexOf("lateralidad") >= 0; }]
    ];
    return T.map(function (t) { var pass = false; try { pass = t[1]() === true; } catch (_) { pass = false; } return { name: t[0], pass: pass }; });
  }

  var RAScribe = {
    version: VERSION, schema: SCHEMA, NO_REF: NO_REF, MODOS: MODOS, CATEGORIAS: CATEGORIAS.slice(), PRIORIDADES: PRIORIDADES.slice(),
    register: register, adapter: adapter, systemInstruction: systemInstruction,
    prepare: prepare, isClean: isClean, buildRequest: buildRequest,
    parseResponse: parseResponse, guard: guard, plan: plan, handoffLines: handoffLines, noteText: noteText,
    queue: queue, pendKey: pendKey, mount: mount, selfTest: selfTest
  };
  if (root) root.RAScribe = RAScribe;
  if (typeof module !== "undefined" && module.exports) module.exports = RAScribe;
})(typeof window !== "undefined" ? window : (typeof globalThis !== "undefined" ? globalThis : this));
