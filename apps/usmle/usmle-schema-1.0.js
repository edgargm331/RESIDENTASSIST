/* USMLE Assist · esquema usmle-schema v1.0 (UMD)
   Lo usan la app (window.USMLESchema) y el validador CLI (scripts/validate-usmle.mjs, vía require).
   Derivado de enarm-schema 1.0: mismos nombres de campo (para portar arreglos entre apps) con lo propio del USMLE:
   step, disciplina (las 5 del Content Outline de Step 2 CK), sistema, guia_ref de EE. UU., 1–3 preguntas por caso y 4–9 opciones.
   Un cambio incompatible es un archivo nuevo (usmle-schema-1.1.js), no se edita este. */
(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.USMLESchema = api;
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var VERSION = "1.0";
  var STEPS = ["1", "2ck", "3"];
  var DISCIPLINAS = ["med", "peds", "obgyn", "psych", "surg"];
  var DISCIPLINA_NOMBRE = { med: "Medicina", peds: "Pediatría", obgyn: "Ginecología y Obstetricia", psych: "Psiquiatría", surg: "Cirugía" };
  var SISTEMAS = ["human_development", "immune", "blood_lymph", "behavioral", "nervous", "skin", "musculoskeletal", "cardiovascular", "respiratory", "gastrointestinal", "renal_urinary", "pregnancy", "female_repro", "male_repro", "endocrine", "multisystem", "biostat_epi", "social_sciences"];
  var ESTADOS = ["borrador", "aprobado"];
  var ENFOQUES = ["diagnosis", "next_step", "lab_imaging", "pharmacotherapy", "management", "mechanism", "prognosis", "prevention", "ethics_communication", "biostatistics"];
  var ETIQUETAS = ["emergency", "ethics", "biostat", "prevention"];
  var MAZOS = ["pharm", "micro", "biostat_ethics", "immunization", "guidelines_us", "associations"];
  var MIN_OPC = 4, MAX_OPC = 9;
  var CASO_ID_RE = /^usmle_[a-z]+_c\d{3}$/;
  var PERLA_ID_RE = /^usmle_p_[a-z_]+_\d{3}$/;
  var PII = [
    { name: "SSN", re: /\b\d{3}-\d{2}-\d{4}\b/ },
    { name: "expediente (MRN)", re: /\bMRN[:#\s]*\d{4,}\b/i },
    { name: "correo", re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/ },
    { name: "teléfono", re: /(\(\d{3}\)\s?\d{3}-\d{4})|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b/ },
    { name: "CURP", re: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/ }
  ];

  function txt(v, min) { return typeof v === "string" && v.trim().length >= (min || 1); }
  function arr(v) { return Array.isArray(v); }
  function piiEn(s) { for (var i = 0; i < PII.length; i++) if (PII[i].re.test(s)) return PII[i].name; return null; }

  function validarReactivo(r, casoId, n, errs) {
    var ctx = casoId + " · pregunta " + n;
    if (!r || typeof r !== "object") { errs.push(ctx + ": no es objeto"); return; }
    if (r.id !== casoId + "_r" + n) errs.push(ctx + ": id debe ser " + casoId + "_r" + n);
    if (ENFOQUES.indexOf(r.enfoque) < 0) errs.push(ctx + ": enfoque inválido (" + r.enfoque + ")");
    if (!txt(r.pregunta, 8)) errs.push(ctx + ": falta pregunta");
    var nOp = arr(r.opciones) ? r.opciones.length : 0;
    if (nOp < MIN_OPC || nOp > MAX_OPC || !r.opciones.every(function (o) { return txt(o); })) errs.push(ctx + ": deben ser de " + MIN_OPC + " a " + MAX_OPC + " opciones con texto");
    else {
      var vistos = {};
      r.opciones.forEach(function (o) { var k = o.trim().toLowerCase(); if (vistos[k]) errs.push(ctx + ": opción repetida"); vistos[k] = 1; });
    }
    if (!(Number.isInteger(r.correcta) && r.correcta >= 0 && r.correcta < Math.max(nOp, 1))) errs.push(ctx + ": correcta fuera de rango");
    if (!txt(r.explicacion, 20)) errs.push(ctx + ": explicación muy corta");
    if (!arr(r.descarte_distractores) || r.descarte_distractores.length !== nOp - 1 || !r.descarte_distractores.every(function (d) { return txt(d, 8); })) errs.push(ctx + ": descarte_distractores debe tener " + Math.max(nOp - 1, 0) + " textos (uno por distractor, en orden)");
  }

  function validarCaso(c, errs) {
    var ctx = (c && c.id) || "caso sin id";
    if (!c || typeof c !== "object") { errs.push("caso: no es objeto"); return; }
    if (!CASO_ID_RE.test(c.id || "")) errs.push(ctx + ": id con formato usmle_<modulo>_c001");
    if (STEPS.indexOf(c.step) < 0) errs.push(ctx + ": step inválido (" + c.step + ")");
    if (DISCIPLINAS.indexOf(c.disciplina) < 0) errs.push(ctx + ": disciplina inválida (" + c.disciplina + ")");
    if (SISTEMAS.indexOf(c.sistema) < 0) errs.push(ctx + ": sistema inválido (" + c.sistema + ")");
    if (!txt(c.subtema, 3)) errs.push(ctx + ": falta subtema");
    if (typeof c.alto_rendimiento !== "boolean") errs.push(ctx + ": alto_rendimiento debe ser booleano");
    if (!txt(c.guia_ref, 6)) errs.push(ctx + ": falta guia_ref (guía citada con año)");
    if (c.etiquetas !== undefined && (!arr(c.etiquetas) || !c.etiquetas.every(function (e) { return ETIQUETAS.indexOf(e) >= 0; }))) errs.push(ctx + ": etiqueta desconocida");
    if (!txt(c.vineta, 80)) errs.push(ctx + ": viñeta clínica demasiado corta");
    else { var p = piiEn(c.vineta); if (p) errs.push(ctx + ": la viñeta parece contener un dato identificable (" + p + ")"); }
    if (!arr(c.reactivos) || c.reactivos.length < 1 || c.reactivos.length > 3) errs.push(ctx + ": deben ser 1 a 3 preguntas por caso");
    else c.reactivos.forEach(function (r, i) { validarReactivo(r, c.id, i + 1, errs); });
  }

  /* Banco de casos: devuelve lista de errores (vacía = válido). */
  function validarBanco(b) {
    var errs = [];
    if (!b || typeof b !== "object") return ["banco: no es objeto"];
    if (b.schema_version !== VERSION) errs.push("schema_version debe ser " + VERSION);
    if (!/^[a-z]+$/.test(b.modulo || "")) errs.push("modulo inválido");
    if (!txt(b.titulo)) errs.push("falta titulo");
    if (!txt(b.autor_responsable)) errs.push("falta autor_responsable");
    if (ESTADOS.indexOf(b.estado) < 0) errs.push("estado debe ser borrador|aprobado");
    if (b.estado === "aprobado" && !/^\d{4}-\d{2}-\d{2}$/.test(b.aprobado || "")) errs.push("un banco aprobado requiere fecha en aprobado");
    if (!arr(b.casos) || !b.casos.length) errs.push("casos vacío");
    else {
      var ids = {};
      b.casos.forEach(function (c) {
        validarCaso(c, errs);
        if (c && c.id) { if (ids[c.id]) errs.push(c.id + ": id repetido"); ids[c.id] = 1; }
      });
    }
    return errs;
  }

  function validarPerlas(p) {
    var errs = [];
    if (!p || typeof p !== "object") return ["perlas: no es objeto"];
    if (p.schema_version !== VERSION) errs.push("schema_version debe ser " + VERSION);
    if (!txt(p.titulo)) errs.push("falta titulo");
    if (!txt(p.autor_responsable)) errs.push("falta autor_responsable");
    if (ESTADOS.indexOf(p.estado) < 0) errs.push("estado debe ser borrador|aprobado");
    if (!arr(p.mazos) || !p.mazos.length) errs.push("mazos vacío");
    var mz = {};
    (p.mazos || []).forEach(function (m) {
      if (!m || MAZOS.indexOf(m.id) < 0) errs.push("mazo desconocido: " + (m && m.id));
      else { mz[m.id] = 1; if (!txt(m.nombre)) errs.push(m.id + ": falta nombre"); }
    });
    if (!arr(p.perlas) || !p.perlas.length) errs.push("perlas vacío");
    else {
      var ids = {};
      p.perlas.forEach(function (x, i) {
        var ctx = (x && x.id) || ("perla " + (i + 1));
        if (!x || !PERLA_ID_RE.test(x.id || "")) errs.push(ctx + ": id con formato usmle_p_<mazo>_001");
        if (x && ids[x.id]) errs.push(ctx + ": id repetido");
        if (x) ids[x.id] = 1;
        if (!x || !mz[x.mazo]) errs.push(ctx + ": mazo no declarado");
        if (!x || !txt(x.f, 6) || !txt(x.r, 2)) errs.push(ctx + ": frente o reverso vacío");
        if (!x || !txt(x.ref, 4)) errs.push(ctx + ": falta referencia");
      });
    }
    return errs;
  }

  function validarIndice(ix) {
    var errs = [];
    if (!ix || ix.schema_version !== VERSION) errs.push("índice: schema_version debe ser " + VERSION);
    if (!ix || !arr(ix.bancos) || !ix.bancos.length) { errs.push("índice: bancos vacío"); return errs; }
    var vistos = {};
    ix.bancos.forEach(function (b) {
      if (!b || !/^[a-z0-9-]+\.json$/.test(b.archivo || "")) errs.push("índice: archivo inválido " + (b && b.archivo));
      if (!b || (b.tipo !== "casos" && b.tipo !== "perlas")) errs.push("índice: tipo debe ser casos|perlas");
      if (b && vistos[b.archivo]) errs.push("índice: archivo repetido " + b.archivo);
      if (b) vistos[b.archivo] = 1;
    });
    return errs;
  }

  /* Conjunto completo: ids únicos entre bancos. */
  function validarConjunto(bancos) {
    var errs = [], ids = {};
    (bancos || []).forEach(function (b) {
      ((b && b.casos) || []).forEach(function (c) {
        if (ids[c.id]) errs.push(c.id + ": id repetido entre bancos (" + ids[c.id] + " y " + b.modulo + ")");
        ids[c.id] = b.modulo;
      });
    });
    return errs;
  }

  /* Distribución de la letra correcta (A–I). Aviso de sesgo si una letra pasa de 35 %. */
  function sesgoCorrectas(bancos) {
    var n = [0, 0, 0, 0, 0, 0, 0, 0, 0], t = 0;
    (bancos || []).forEach(function (b) { ((b && b.casos) || []).forEach(function (c) { (c.reactivos || []).forEach(function (r) { if (r.correcta >= 0 && r.correcta < MAX_OPC) { n[r.correcta]++; t++; } }); }); });
    return { conteo: n, total: t, sesgo: t > 0 && n.some(function (x) { return x / t > 0.35; }) };
  }

  return {
    VERSION: VERSION, STEPS: STEPS, DISCIPLINAS: DISCIPLINAS, DISCIPLINA_NOMBRE: DISCIPLINA_NOMBRE, SISTEMAS: SISTEMAS,
    ENFOQUES: ENFOQUES, ETIQUETAS: ETIQUETAS, MAZOS: MAZOS, MIN_OPC: MIN_OPC, MAX_OPC: MAX_OPC,
    validarBanco: validarBanco, validarPerlas: validarPerlas, validarIndice: validarIndice,
    validarConjunto: validarConjunto, sesgoCorrectas: sesgoCorrectas, piiEn: piiEn
  };
});
