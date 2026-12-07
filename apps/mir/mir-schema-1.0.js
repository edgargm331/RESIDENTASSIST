/* MIR Assist · esquema mir-schema v1.0 (UMD)
   Lo usan la app (window.MIRSchema) y el validador CLI (scripts/validate-mir.mjs, vía require).
   Derivado de usmle-schema 1.0 / enarm-schema 1.0: mismos nombres de campo (para portar arreglos entre apps) con lo propio del MIR:
   area (bloque de la nota: med, cx, pedi, gyo, psiq, prev), asignatura (como se agrupan las preguntas del MIR),
   guia_ref española o europea con año, 1–4 preguntas por caso y exactamente 4 opciones (convocatoria 2026, Orden SND/854/2026).
   Un cambio incompatible es un archivo nuevo (mir-schema-1.1.js), no se edita este. */
(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.MIRSchema = api;
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var VERSION = "1.0";
  var AREAS = ["med", "cx", "pedi", "gyo", "psiq", "prev"];
  var AREA_NOMBRE = { med: "Medicina", cx: "Cirugía y especialidades quirúrgicas", pedi: "Pediatría", gyo: "Ginecología y Obstetricia", psiq: "Psiquiatría", prev: "Preventiva, bioestadística y gestión" };
  var ASIGNATURAS = ["cardiologia", "neumologia", "digestivo", "nefrologia", "endocrinologia", "infecciosas", "hematologia", "reumatologia", "neurologia", "oncologia", "dermatologia", "geriatria", "urgencias", "farmacologia", "inmunologia", "genetica", "cirugia_general", "traumatologia", "urologia", "vascular", "oftalmologia", "otorrinolaringologia", "pediatria", "obstetricia", "ginecologia", "psiquiatria", "preventiva", "bioestadistica", "etica_legislacion", "gestion"];
  var ESTADOS = ["borrador", "aprobado"];
  var ENFOQUES = ["diagnostico", "siguiente_paso", "prueba", "tratamiento", "manejo", "mecanismo", "pronostico", "prevencion", "etica_legal", "bioestadistica"];
  var ETIQUETAS = ["urgencias", "legislacion", "prevencion", "bioestadistica"];
  var MAZOS = ["guias_es", "farmacos_cima", "vacunas_cisns", "bioestadistica", "legislacion", "asociaciones"];
  var MIN_OPC = 4, MAX_OPC = 4;
  var CASO_ID_RE = /^mir_[a-z]+_c\d{3}$/;
  var PERLA_ID_RE = /^mir_p_[a-z_]+_\d{3}$/;
  var PII = [
    { name: "DNI", re: /\b\d{8}[- ]?[A-HJ-NP-TV-Z]\b/ },
    { name: "NIE", re: /\b[XYZ][- ]?\d{7}[- ]?[A-HJ-NP-TV-Z]\b/ },
    { name: "n.º de la Seguridad Social", re: /\b\d{2}[\/ ]\d{8}[\/ ]\d{2}\b|\b\d{12}\b/ },
    { name: "historia clínica", re: /\b(NHC|historia cl[ií]nica)[:#\s]*(n\.?º\s*)?\d{4,}\b/i },
    { name: "correo", re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/ },
    { name: "teléfono", re: /\b[6789]\d{2} \d{2} \d{2} \d{2}\b|\b[6789]\d{2} \d{3} \d{3}\b|\b[6789]\d{8}\b/ },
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
    if (nOp !== MIN_OPC || !r.opciones.every(function (o) { return txt(o); })) errs.push(ctx + ": deben ser exactamente " + MIN_OPC + " opciones con texto");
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
    if (!CASO_ID_RE.test(c.id || "")) errs.push(ctx + ": id con formato mir_<modulo>_c001");
    if (AREAS.indexOf(c.area) < 0) errs.push(ctx + ": área inválida (" + c.area + ")");
    if (ASIGNATURAS.indexOf(c.asignatura) < 0) errs.push(ctx + ": asignatura inválida (" + c.asignatura + ")");
    if (!txt(c.subtema, 3)) errs.push(ctx + ": falta subtema");
    if (typeof c.alto_rendimiento !== "boolean") errs.push(ctx + ": alto_rendimiento debe ser booleano");
    if (!txt(c.guia_ref, 6)) errs.push(ctx + ": falta guia_ref (guía citada con año)");
    if (c.imagen !== undefined && c.imagen !== null && !/^img\/[a-z0-9_-]+\.(svg|png|jpg|webp)$/.test(c.imagen)) errs.push(ctx + ": imagen debe ser img/<nombre>.svg|png|jpg|webp");
    if (c.etiquetas !== undefined && (!arr(c.etiquetas) || !c.etiquetas.every(function (e) { return ETIQUETAS.indexOf(e) >= 0; }))) errs.push(ctx + ": etiqueta desconocida");
    if (!txt(c.vineta, 80)) errs.push(ctx + ": viñeta clínica demasiado corta");
    else { var p = piiEn(c.vineta); if (p) errs.push(ctx + ": la viñeta parece contener un dato identificable (" + p + ")"); }
    if (!arr(c.reactivos) || c.reactivos.length < 1 || c.reactivos.length > 4) errs.push(ctx + ": deben ser 1 a 4 preguntas por caso");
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
        if (!x || !PERLA_ID_RE.test(x.id || "")) errs.push(ctx + ": id con formato mir_p_<mazo>_001");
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

  /* Puntuación MIR (Orden SND/854/2026): acierto +3, error −1, en blanco 0. Netas = aciertos − errores/3.
     Las preguntas que pasan de 200 son de reserva: no cuentan (solo sustituyen anuladas). */
  function puntuar(ac, err, blanco) {
    ac = ac || 0; err = err || 0; blanco = blanco || 0;
    var n = ac + err + blanco;
    return { aciertos: ac, errores: err, blanco: blanco, n: n, puntos: 3 * ac - err, max: 3 * n, netas: Math.round((ac - err / 3) * 100) / 100 };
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

  /* Distribución de la letra correcta (A–D). Aviso de sesgo si una letra pasa de 35 %. */
  function sesgoCorrectas(bancos) {
    var n = [0, 0, 0, 0], t = 0;
    (bancos || []).forEach(function (b) { ((b && b.casos) || []).forEach(function (c) { (c.reactivos || []).forEach(function (r) { if (r.correcta >= 0 && r.correcta < MAX_OPC) { n[r.correcta]++; t++; } }); }); });
    return { conteo: n, total: t, sesgo: t > 0 && n.some(function (x) { return x / t > 0.35; }) };
  }

  return {
    VERSION: VERSION, AREAS: AREAS, AREA_NOMBRE: AREA_NOMBRE, ASIGNATURAS: ASIGNATURAS, puntuar: puntuar,
    ENFOQUES: ENFOQUES, ETIQUETAS: ETIQUETAS, MAZOS: MAZOS, MIN_OPC: MIN_OPC, MAX_OPC: MAX_OPC,
    validarBanco: validarBanco, validarPerlas: validarPerlas, validarIndice: validarIndice,
    validarConjunto: validarConjunto, sesgoCorrectas: sesgoCorrectas, piiEn: piiEn
  };
});
