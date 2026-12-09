/* ENARM Assist · Esquema compartido enarm-schema v1.1
   Lo usan la app (window.ENARMSchema) y el validador CLI (scripts/validate-enarm.mjs, vía require).
   ARCHIVO VERSIONADO: compatible con bancos v1.0 y exige dificultad (facil|media|dificil) en bancos v1.1. Cero dependencias. */
(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.ENARMSchema = api;
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var VERSION = "1.1";
  var SCHEMAS_SOPORTADOS = ["1.0", "1.1"];
  var TRONCALES = ["mi", "pedi", "gyo", "cx"];
  var TRONCAL_NOMBRE = { mi: "Medicina Interna", pedi: "Pediatría", gyo: "Ginecología y Obstetricia", cx: "Cirugía General", en: "Inglés Médico" };
  var IDIOMAS = ["es", "en"];
  var ESTADOS = ["borrador", "aprobado"];
  var ENFOQUES = ["diagnostico", "estudio_inicial", "estandar_oro", "tratamiento", "complicacion", "pronostico", "prevencion", "fisiopatologia", "salud_publica"];
  var DIFICULTADES = ["facil", "media", "dificil"];
  var DIFICULTAD_NOMBRE = { facil: "Fácil", media: "Media", dificil: "Difícil" };
  var ETIQUETAS = ["urgencias", "gpc_nom", "salud_publica"];
  var MAZOS = ["noms", "vacunacion", "candados", "umbrales", "triadas", "ingles"];
  var ENLACE_RE = /^\/apps\/(mi|gyo|pedi|cx|tyo|urg|mg|anest|psiq|geri|uci|orl|oftalmo|radio|derma)\/$/;
  var CASO_ID_RE = /^enarm_[a-z]+_c\d{3}$/;
  var PERLA_ID_RE = /^enarm_p_[a-z]+_\d{3}$/;
  var PII = [
    { name: "CURP", re: /\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/ },
    { name: "NSS", re: /\b\d{2}-\d{2}-\d{2}-\d{4}-\d\b/ },
    { name: "correo", re: /\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/ },
    { name: "teléfono", re: /\b\d{3}[- ]?\d{3}[- ]?\d{4}\b/ }
  ];

  function txt(v, min) { return typeof v === "string" && v.trim().length >= (min || 1); }
  function arr(v) { return Array.isArray(v); }
  function piiEn(s) { for (var i = 0; i < PII.length; i++) if (PII[i].re.test(s)) return PII[i].name; return null; }

  function validarReactivo(r, casoId, n, errs, reqDif) {
    var ctx = casoId + " · reactivo " + n;
    if (!r || typeof r !== "object") { errs.push(ctx + ": no es objeto"); return; }
    if (r.id !== casoId + "_r" + n) errs.push(ctx + ": id debe ser " + casoId + "_r" + n);
    if (ENFOQUES.indexOf(r.enfoque) < 0) errs.push(ctx + ": enfoque inválido (" + r.enfoque + ")");
    if (reqDif && DIFICULTADES.indexOf(r.dificultad) < 0) errs.push(ctx + ": falta dificultad válida (facil|media|dificil)");
    else if (r.dificultad !== undefined && DIFICULTADES.indexOf(r.dificultad) < 0) errs.push(ctx + ": dificultad inválida (" + r.dificultad + ")");
    if (!txt(r.pregunta, 8)) errs.push(ctx + ": falta pregunta");
    if (!arr(r.opciones) || r.opciones.length !== 4 || !r.opciones.every(function (o) { return txt(o); })) errs.push(ctx + ": deben ser 4 opciones con texto");
    else {
      var vistos = {};
      r.opciones.forEach(function (o) { var k = o.trim().toLowerCase(); if (vistos[k]) errs.push(ctx + ": opción repetida"); vistos[k] = 1; });
    }
    if (!(Number.isInteger(r.correcta) && r.correcta >= 0 && r.correcta <= 3)) errs.push(ctx + ": correcta debe ser 0–3");
    if (!txt(r.explicacion, 20)) errs.push(ctx + ": explicación muy corta");
    if (!arr(r.descarte_distractores) || r.descarte_distractores.length !== 3 || !r.descarte_distractores.every(function (d) { return txt(d, 8); })) errs.push(ctx + ": descarte_distractores debe tener 3 textos (uno por distractor, en orden)");
  }

  function validarCaso(c, errs, reqDif) {
    var ctx = (c && c.id) || "caso sin id";
    if (!c || typeof c !== "object") { errs.push("caso: no es objeto"); return; }
    if (!CASO_ID_RE.test(c.id || "")) errs.push(ctx + ": id con formato enarm_<modulo>_c001");
    if (TRONCALES.indexOf(c.troncal) < 0) errs.push(ctx + ": troncal inválida (" + c.troncal + ")");
    if (!txt(c.subtema, 3)) errs.push(ctx + ": falta subtema");
    if (IDIOMAS.indexOf(c.idioma) < 0) errs.push(ctx + ": idioma debe ser es|en");
    if (typeof c.enarm_alto_rendimiento !== "boolean") errs.push(ctx + ": enarm_alto_rendimiento debe ser booleano");
    if (!txt(c.gpc_ref, 6)) errs.push(ctx + ": falta gpc_ref (guía citada)");
    if (typeof c.nom_ref !== "string") errs.push(ctx + ": nom_ref debe ser texto (vacío si no aplica)");
    if (typeof c.enlace_assist !== "string" || (c.enlace_assist !== "" && !ENLACE_RE.test(c.enlace_assist))) errs.push(ctx + ": enlace_assist debe ser /apps/<id>/ o vacío");
    if (c.etiquetas !== undefined && (!arr(c.etiquetas) || !c.etiquetas.every(function (e) { return ETIQUETAS.indexOf(e) >= 0; }))) errs.push(ctx + ": etiqueta desconocida");
    if (!txt(c.vineta, 80)) errs.push(ctx + ": viñeta clínica demasiado corta");
    else { var p = piiEn(c.vineta); if (p) errs.push(ctx + ": la viñeta parece contener un dato identificable (" + p + ")"); }
    if (!arr(c.reactivos) || c.reactivos.length < 2 || c.reactivos.length > 4) errs.push(ctx + ": deben ser 2 a 4 reactivos seriados");
    else c.reactivos.forEach(function (r, i) { validarReactivo(r, c.id, i + 1, errs, reqDif); });
  }

  /* Banco de casos: devuelve lista de errores (vacía = válido). */
  function validarBanco(b) {
    var errs = [];
    if (!b || typeof b !== "object") return ["banco: no es objeto"];
    if (SCHEMAS_SOPORTADOS.indexOf(b.schema_version) < 0) errs.push("schema_version debe ser 1.0 o 1.1");
    if (!/^[a-z]+$/.test(b.modulo || "")) errs.push("modulo inválido");
    if (!txt(b.titulo)) errs.push("falta titulo");
    if (!txt(b.autor_responsable)) errs.push("falta autor_responsable");
    if (ESTADOS.indexOf(b.estado) < 0) errs.push("estado debe ser borrador|aprobado");
    if (b.estado === "aprobado" && !/^\d{4}-\d{2}-\d{2}$/.test(b.aprobado || "")) errs.push("un banco aprobado requiere fecha en aprobado");
    var reqDif = b.schema_version === "1.1";
    if (!arr(b.casos_seriados) || !b.casos_seriados.length) errs.push("casos_seriados vacío");
    else {
      var ids = {};
      b.casos_seriados.forEach(function (c) {
        validarCaso(c, errs, reqDif);
        if (c && c.id) { if (ids[c.id]) errs.push(c.id + ": id repetido"); ids[c.id] = 1; }
      });
    }
    return errs;
  }

  function validarPerlas(p) {
    var errs = [];
    if (!p || typeof p !== "object") return ["perlas: no es objeto"];
    if (SCHEMAS_SOPORTADOS.indexOf(p.schema_version) < 0) errs.push("schema_version debe ser 1.0 o 1.1");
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
        if (!x || !PERLA_ID_RE.test(x.id || "")) errs.push(ctx + ": id con formato enarm_p_<mazo>_001");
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
    if (!ix || SCHEMAS_SOPORTADOS.indexOf(ix.schema_version) < 0) errs.push("índice: schema_version debe ser 1.0 o 1.1");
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
      ((b && b.casos_seriados) || []).forEach(function (c) {
        if (ids[c.id]) errs.push(c.id + ": id repetido entre bancos (" + ids[c.id] + " y " + b.modulo + ")");
        ids[c.id] = b.modulo;
      });
    });
    return errs;
  }

  function validarConjuntoPerlas(perlasFiles) {
    var errs = [], ids = {};
    (perlasFiles || []).forEach(function (p) {
      ((p && p.perlas) || []).forEach(function (x) {
        if (x && x.id) {
          if (ids[x.id]) errs.push(x.id + ": id de perla repetido entre bancos (" + ids[x.id] + " y " + (p.modulo || "perlas") + ")");
          ids[x.id] = p.modulo || "perlas";
        }
      });
    });
    return errs;
  }

  /* Distribución de la respuesta correcta (aviso de sesgo si una letra pasa de 45 %). */
  function sesgoCorrectas(bancos) {
    var n = [0, 0, 0, 0], t = 0;
    (bancos || []).forEach(function (b) { ((b && b.casos_seriados) || []).forEach(function (c) { (c.reactivos || []).forEach(function (r) { if (r.correcta >= 0 && r.correcta <= 3) { n[r.correcta]++; t++; } }); }); });
    return { conteo: n, total: t, sesgo: t > 0 && n.some(function (x) { return x / t > 0.45; }) };
  }

  function distribucionDificultad(bancos) {
    var res = { facil: 0, media: 0, dificil: 0, sin_etiqueta: 0, total: 0 };
    (bancos || []).forEach(function (b) {
      ((b && b.casos_seriados) || []).forEach(function (c) {
        (c.reactivos || []).forEach(function (r) {
          res.total++;
          if (DIFICULTADES.indexOf(r.dificultad) >= 0) res[r.dificultad]++;
          else res.sin_etiqueta++;
        });
      });
    });
    return res;
  }

  return {
    VERSION: VERSION, SCHEMAS_SOPORTADOS: SCHEMAS_SOPORTADOS, TRONCALES: TRONCALES, TRONCAL_NOMBRE: TRONCAL_NOMBRE,
    ENFOQUES: ENFOQUES, DIFICULTADES: DIFICULTADES, DIFICULTAD_NOMBRE: DIFICULTAD_NOMBRE,
    ETIQUETAS: ETIQUETAS, MAZOS: MAZOS, ENLACE_RE: ENLACE_RE,
    validarBanco: validarBanco, validarPerlas: validarPerlas, validarIndice: validarIndice,
    validarConjunto: validarConjunto, validarConjuntoPerlas: validarConjuntoPerlas, sesgoCorrectas: sesgoCorrectas, distribucionDificultad: distribucionDificultad, piiEn: piiEn
  };
});
