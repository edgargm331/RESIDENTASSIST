/* ra-hc-core.js · núcleo de la historia clínica NOM-004 de Resident Assist (formato ra-hc 1.0.0)
   ES5 puro (var y function): sin arrow, let, const, template literals ni clases.
   Autocontenido: sin fetch, sin red, sin almacenamiento. Solo funciones sobre objetos.
   Es captura y formato: no contiene dosis, criterios ni escalas clínicas.
   Lo desconocido se conserva siempre (en su lugar o en «extra»); nada se pierde al normalizar. */
var RAHC = (function () {
  var VERSION = "1.0.0";
  var ESTADOS = ["positivo", "negado", "no interrogado", "no aplica"];
  var ETIQUETA_ESTADO = { "positivo": "Positivo", "negado": "Negados", "no interrogado": "No interrogado", "no aplica": "No aplica" };
  var ETIQUETA_ESTADO_SG = { "positivo": "Positivo", "negado": "Negado", "no interrogado": "No interrogado", "no aplica": "No aplica" };
  var ETIQUETA_ESTADO_SEC = { "positivo": "Registrado", "negado": "Sin hallazgos", "no interrogado": "Pendiente", "no aplica": "No aplica" };
  var SECCIONES = [
    { id: "identificacion", etiqueta: "Ficha de identificación" },
    { id: "ahf", etiqueta: "Antecedentes heredofamiliares" },
    { id: "apnp", etiqueta: "Antecedentes personales no patológicos" },
    { id: "app", etiqueta: "Antecedentes personales patológicos" },
    { id: "ago", etiqueta: "Antecedentes gineco-obstétricos" },
    { id: "padecimientoActual", etiqueta: "Padecimiento actual" },
    { id: "sistemas", etiqueta: "Interrogatorio por aparatos y sistemas" },
    { id: "exploracion", etiqueta: "Exploración física" },
    { id: "resultadosPrevios", etiqueta: "Resultados previos y actuales de estudios" },
    { id: "diagnosticos", etiqueta: "Diagnósticos o problemas clínicos" },
    { id: "plan", etiqueta: "Plan de estudio y tratamiento" },
    { id: "pronostico", etiqueta: "Pronóstico" },
    { id: "firma", etiqueta: "Médico y firma" }
  ];
  var SISTEMAS = [
    ["cardiovascular", "Cardiovascular"], ["respiratorio", "Respiratorio"], ["digestivo", "Digestivo"],
    ["genitourinario", "Genitourinario"], ["endocrino", "Endocrino"], ["hematologico", "Hematológico"],
    ["musculoesqueletico", "Musculoesquelético"], ["nervioso", "Nervioso"], ["piel", "Piel y tegumentos"],
    ["psiquico", "Psíquico"], ["sentidos", "Órganos de los sentidos"]
  ];
  /* secciones sin «estado» propio en el esquema: su estado vive en estadoSecciones (campo opcional, aditivo) */
  var CON_ESTADO_APARTE = ["padecimientoActual", "exploracion", "resultadosPrevios", "diagnosticos", "plan", "pronostico"];

  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function isoLocal(ms) {
    var d = new Date(ms), off = -d.getTimezoneOffset(), sg = off >= 0 ? "+" : "-";
    off = Math.abs(off);
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()) + "T" + pad(d.getHours()) + ":" + pad(d.getMinutes()) + ":" + pad(d.getSeconds()) + sg + pad(Math.floor(off / 60)) + ":" + pad(off % 60);
  }
  function fechaLocal(ms) { var d = new Date(ms); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
  function esObj(x) { return x !== null && typeof x === "object" && !Array.isArray(x); }
  function clon(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  function tieneProp(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function s(x) { return x === null || x === undefined ? "" : String(x).replace(/^\s+|\s+$/g, ""); }
  function escapeBasico(x) {
    return String(x === null || x === undefined ? "" : x).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#039;");
  }
  function nuevoId(ms) {
    var r = "", i, abc = "0123456789abcdefghijklmnopqrstuvwxyz";
    for (i = 0; i < 6; i++) { r += abc.charAt(Math.floor(Math.random() * abc.length)); }
    return "hc_" + Number(ms).toString(36) + r;
  }

  function sistemasPlantilla() {
    var o = {}, i;
    for (i = 0; i < SISTEMAS.length; i++) { o[SISTEMAS[i][0]] = { estado: "no interrogado", texto: "" }; }
    return o;
  }
  function plantilla() {
    return {
      formato: "ra-hc", version: VERSION, id: "", creada: "", actualizada: "", caduca: null,
      origen: { app: "", appVersion: "", fichaId: "" },
      estado: "borrador",
      identificacion: {
        nombre: "", iniciales: "", fnac: "", edad: { valor: null, unidad: "a" }, sexo: "", folio: "", fecha: "",
        interrogatorio: "directo", informante: "", ocupacion: "", escolaridad: "", estadoCivil: "", grupoEtnico: "", lengua: "",
        extendida: null
      },
      ahf: { estado: "no interrogado", items: [], texto: "" },
      apnp: {
        estado: "no interrogado",
        tabaquismo: { estado: "", cigDia: null, anios: null, it: null },
        alcohol: { estado: "", texto: "" }, sustancias: { estado: "", texto: "" },
        vivienda: "", alimentacion: "", actividadFisica: "", inmunizaciones: "", zoonosis: "", texto: ""
      },
      app: {
        estado: "no interrogado", cronicos: [], quirurgicos: [], traumaticos: [], transfusionales: [], hospitalizaciones: [],
        alergias: { estado: "no interrogado", items: [] }, medicamentos: [], texto: ""
      },
      ago: {
        estado: "no interrogado", menarca: null, ritmo: "", fum: "", ivsa: null, g: null, p: null, c: null, a: null, e: null,
        mpf: "", citologia: "", mastografia: "", menopausia: null, texto: ""
      },
      padecimientoActual: { inicio: "", texto: "" },
      sistemas: sistemasPlantilla(),
      exploracion: {
        signos: { taS: null, taD: null, fc: null, fr: null, temp_c: null, spo2: null, glucosa_mgdl: null, peso_kg: null, talla_cm: null, imc: null },
        habitus: "", cabeza: "", cuello: "", torax: "", abdomen: "", genitales: "", extremidades: "", neurologico: "", piel: ""
      },
      resultadosPrevios: [],
      diagnosticos: [],
      plan: { texto: "", estudios: "", interconsultas: "", tratamiento: "" },
      pronostico: { vida: "", funcion: "", texto: "" },
      firma: { nombre: "", cedula: "", tituloProf: "", institucion: "", fecha: "", metodo: "ninguna" },
      estadoSecciones: {
        padecimientoActual: "no interrogado", exploracion: "no interrogado", resultadosPrevios: "no interrogado",
        diagnosticos: "no interrogado", plan: "no interrogado", pronostico: "no interrogado"
      },
      extensiones: {},
      extra: {}
    };
  }

  /* Rellena lo que falte sin tocar lo existente. Lo que no encaja con el tipo esperado se guarda en «conf». */
  function llenar(tpl, tgt, ruta, conf) {
    var k, t, v;
    for (k in tpl) {
      if (!tieneProp(tpl, k)) { continue; }
      t = tpl[k]; v = tgt[k];
      if (v === undefined) { tgt[k] = clon(t); continue; }
      if (esObj(t)) {
        if (esObj(v)) { llenar(t, v, ruta + k + ".", conf); }
        else if (v === null) { tgt[k] = clon(t); }
        else { conf[ruta + k] = v; tgt[k] = clon(t); }
      } else if (Array.isArray(t)) {
        if (!Array.isArray(v)) { if (v !== null && v !== "") { conf[ruta + k] = v; } tgt[k] = []; }
      }
    }
  }

  function firmaDesde(medico, ahoraMs) {
    var m = medico || {};
    return {
      nombre: s(m.nombre), cedula: s(m.cedula), tituloProf: s(m.tituloProf), institucion: s(m.titulo),
      fecha: fechaLocal(ahoraMs === undefined ? new Date().getTime() : ahoraMs), metodo: "ninguna"
    };
  }

  function normalizar(doc) {
    var d, conf = {}, k, hay = false, ahora = new Date().getTime();
    if (!esObj(doc)) { return nuevo({}); }
    d = clon(doc);
    llenar(plantilla(), d, "", conf);
    d.formato = "ra-hc";
    if (!s(d.version)) { d.version = VERSION; }
    if (!s(d.id)) { d.id = nuevoId(ahora); }
    if (!s(d.creada)) { d.creada = isoLocal(ahora); }
    if (!s(d.actualizada)) { d.actualizada = d.creada; }
    if (!esObj(d.extra)) { d.extra = {}; }
    if (!esObj(d.extensiones)) { d.extensiones = {}; }
    d.identificacion.extendida = null;
    if (!esObj(d.firma)) { d.firma = firmaDesde(null, ahora); }
    d.firma.metodo = "ninguna";
    for (k in conf) { if (tieneProp(conf, k)) { hay = true; } }
    if (hay) {
      if (!esObj(d.extra.conflictos)) { d.extra.conflictos = {}; }
      for (k in conf) { if (tieneProp(conf, k) && !tieneProp(d.extra.conflictos, k)) { d.extra.conflictos[k] = conf[k]; } }
    }
    return d;
  }

  function nuevo(opts) {
    var o = opts || {}, ahora = o.ahoraMs === undefined ? new Date().getTime() : o.ahoraMs, d = plantilla(), ed = o.edad;
    d.id = nuevoId(ahora);
    d.creada = isoLocal(ahora);
    d.actualizada = d.creada;
    d.caduca = o.caducaMs ? isoLocal(o.caducaMs) : null;
    d.origen = { app: s(o.app), appVersion: s(o.appVersion), fichaId: s(o.fichaId) };
    d.identificacion.nombre = s(o.nombre);
    d.identificacion.iniciales = s(o.iniciales);
    if (ed !== undefined && ed !== null && ed !== "") {
      if (esObj(ed)) { d.identificacion.edad = { valor: isFinite(Number(ed.valor)) && ed.valor !== null && ed.valor !== "" ? Number(ed.valor) : null, unidad: s(ed.unidad) || "a" }; }
      else if (isFinite(Number(ed))) { d.identificacion.edad = { valor: Number(ed), unidad: "a" }; }
    }
    d.identificacion.sexo = s(o.sexo);
    d.identificacion.folio = s(o.folio);
    d.identificacion.fecha = fechaLocal(ahora);
    d.ago.estado = d.identificacion.sexo === "M" ? "no aplica" : "no interrogado";
    if (o.medico) { d.firma = firmaDesde(o.medico, ahora); }
    return normalizar(d);
  }

  function esFechaTexto(x) { return typeof x === "string" && x !== "" && !isNaN(Date.parse(x)); }
  function validar(doc) {
    var e = [], i, k, d = doc, sec;
    function est(ruta, v, extra) {
      if (ESTADOS.indexOf(v) === -1 && !(extra && v === extra)) { e.push(ruta + ": estado inválido (" + String(v) + ")"); }
    }
    if (!esObj(d)) { return { ok: false, errores: ["El documento no es un objeto."] }; }
    if (d.formato !== "ra-hc") { e.push("formato debe ser «ra-hc»."); }
    if (typeof d.version !== "string" || !/^\d+\.\d+\.\d+$/.test(d.version)) { e.push("version debe ser SemVer (x.y.z)."); }
    if (typeof d.id !== "string" || !d.id) { e.push("id es obligatorio."); }
    if (!esFechaTexto(d.creada)) { e.push("creada debe ser fecha ISO 8601."); }
    if (!esFechaTexto(d.actualizada)) { e.push("actualizada debe ser fecha ISO 8601."); }
    if (d.caduca !== null && d.caduca !== undefined && !esFechaTexto(d.caduca)) { e.push("caduca debe ser fecha ISO 8601 o null."); }
    if (!esObj(d.origen) || typeof d.origen.app !== "string" || !d.origen.app) { e.push("origen.app es obligatorio."); }
    if (typeof d.estado !== "string" || !d.estado) { e.push("estado del documento es obligatorio."); }
    if (!esObj(d.identificacion)) { e.push("identificacion es obligatoria."); }
    else if (d.identificacion.extendida !== null && d.identificacion.extendida !== undefined) { e.push("identificacion.extendida debe ser null en Resident Assist."); }
    for (i = 0; i < SECCIONES.length; i++) {
      sec = SECCIONES[i].id;
      if (d[sec] === undefined || d[sec] === null || (typeof d[sec] !== "object")) { e.push("Falta la sección «" + sec + "»."); }
    }
    for (k = 0; k < 4; k++) {
      sec = ["ahf", "apnp", "app", "ago"][k];
      if (esObj(d[sec])) { est(sec + ".estado", d[sec].estado); }
    }
    if (esObj(d.app) && esObj(d.app.alergias)) { est("app.alergias.estado", d.app.alergias.estado, "negadas"); }
    if (esObj(d.ahf) && !Array.isArray(d.ahf.items)) { e.push("ahf.items debe ser lista."); }
    if (esObj(d.app)) {
      for (i = 0; i < 6; i++) {
        k = ["cronicos", "quirurgicos", "traumaticos", "transfusionales", "hospitalizaciones", "medicamentos"][i];
        if (!Array.isArray(d.app[k])) { e.push("app." + k + " debe ser lista."); }
      }
    }
    if (!Array.isArray(d.resultadosPrevios)) { e.push("resultadosPrevios debe ser lista."); }
    if (!Array.isArray(d.diagnosticos)) { e.push("diagnosticos debe ser lista."); }
    if (esObj(d.sistemas)) {
      for (i = 0; i < SISTEMAS.length; i++) {
        k = SISTEMAS[i][0];
        if (!esObj(d.sistemas[k])) { e.push("sistemas." + k + " debe ser objeto."); }
        else if (d.sistemas[k].estado !== undefined) { est("sistemas." + k + ".estado", d.sistemas[k].estado); }
      }
    }
    if (esObj(d.estadoSecciones)) {
      for (i = 0; i < CON_ESTADO_APARTE.length; i++) {
        k = CON_ESTADO_APARTE[i];
        if (d.estadoSecciones[k] !== undefined) { est("estadoSecciones." + k, d.estadoSecciones[k]); }
      }
    }
    if (esObj(d.exploracion) && !esObj(d.exploracion.signos)) { e.push("exploracion.signos debe ser objeto."); }
    if (!esObj(d.firma)) { e.push("firma es obligatoria."); }
    else if (d.firma.metodo !== "ninguna") { e.push("firma.metodo debe ser «ninguna» (nunca se guarda imagen de firma)."); }
    if (d.extra !== undefined && !esObj(d.extra)) { e.push("extra debe ser objeto."); }
    return { ok: e.length === 0, errores: e };
  }

  function calcIMC(peso_kg, talla_cm) {
    var p = Number(peso_kg), t = Number(talla_cm), m;
    if (peso_kg === null || peso_kg === undefined || peso_kg === "" || talla_cm === null || talla_cm === undefined || talla_cm === "") { return null; }
    if (!isFinite(p) || !isFinite(t) || p <= 0 || t < 40 || t > 250 || p > 500) { return null; }
    m = t / 100;
    return Math.round((p / (m * m)) * 10) / 10;
  }

  function purgarVencidas(mapa, ahoraMs, fichaIds) {
    var out = {}, purgadas = [], k, d, cad, vencida, huerfana;
    if (!esObj(mapa)) { return { mapa: {}, purgadas: [] }; }
    for (k in mapa) {
      if (!tieneProp(mapa, k)) { continue; }
      d = mapa[k];
      cad = d && typeof d.caduca === "string" ? Date.parse(d.caduca) : NaN;
      vencida = !isNaN(cad) && cad <= ahoraMs;
      huerfana = Array.isArray(fichaIds) && fichaIds.indexOf(k) === -1;
      if (!esObj(d) || vencida || huerfana) { purgadas.push(k); } else { out[k] = d; }
    }
    return { mapa: out, purgadas: purgadas };
  }

  /* ---------- Modelo común para texto y HTML ---------- */
  function esEstadoAparte(secId) { return !!secId && CON_ESTADO_APARTE.indexOf(secId) !== -1; }
  function etq(e, singular, secId) {
    if (!e) { return ""; }
    if (esEstadoAparte(secId)) { return ETIQUETA_ESTADO_SEC[e] || String(e); }
    return (singular ? ETIQUETA_ESTADO_SG[e] : ETIQUETA_ESTADO[e]) || String(e);
  }
  function unidadEdad(u) { return u === "m" ? "meses" : u === "d" ? "días" : u === "a" || !u ? "años" : String(u); }
  function cieTxt(c) { return esObj(c) ? [s(c.codigo), s(c.texto)].filter(function (x) { return x; }).join(" ") : ""; }
  function vivoTxt(v) { return v === true ? "vivo" : v === false ? "finado" : ""; }
  function unir(arr, sep) { return arr.filter(function (x) { return s(x) !== ""; }).join(sep); }
  function listaTexto(arr) {
    var r = [], i, it, t;
    for (i = 0; i < (arr || []).length; i++) {
      it = arr[i];
      if (esObj(it)) { t = unir([it.texto, it.fecha ? "(" + it.fecha + ")" : "", it.detalle], " "); }
      else { t = s(it); }
      if (t) { r.push(["", t]); }
    }
    return r;
  }
  function modelo(doc) {
    var d = normalizar(doc), r = [], id = d.identificacion, f, i, it, filas, sg, parts, x;
    function sec(idc, estado, filasIn) {
      var estEtq = etq(estado, false, idc), j;
      if (esEstadoAparte(idc) && estado === "no interrogado" && filasIn.length > 0) { estEtq = ""; }
      for (j = 0; j < SECCIONES.length; j++) { if (SECCIONES[j].id === idc) { r.push({ id: idc, etiqueta: SECCIONES[j].etiqueta, estado: estado || "", estadoEtiqueta: estEtq, filas: filasIn }); return; } }
    }
    function fila(arr, et, v) { if (s(v) !== "") { arr.push([et, s(v)]); } }
    function numFila(arr, et, v, suf) { if (v !== null && v !== undefined && v !== "") { arr.push([et, String(v) + (suf || "")]); } }

    f = [];
    fila(f, "Nombre", id.nombre); fila(f, "Iniciales", id.iniciales);
    if (id.edad && id.edad.valor !== null && id.edad.valor !== undefined && id.edad.valor !== "") { f.push(["Edad", id.edad.valor + " " + unidadEdad(id.edad.unidad)]); }
    fila(f, "Fecha de nacimiento", id.fnac);
    fila(f, "Sexo", id.sexo === "F" ? "Femenino" : id.sexo === "M" ? "Masculino" : id.sexo);
    fila(f, "Folio / expediente", id.folio); fila(f, "Fecha", id.fecha);
    fila(f, "Interrogatorio", id.interrogatorio); fila(f, "Informante", id.informante);
    fila(f, "Ocupación", id.ocupacion); fila(f, "Escolaridad", id.escolaridad); fila(f, "Estado civil", id.estadoCivil);
    fila(f, "Grupo étnico", id.grupoEtnico); fila(f, "Lengua", id.lengua);
    sec("identificacion", "", f);

    f = [];
    for (i = 0; i < d.ahf.items.length; i++) {
      it = d.ahf.items[i];
      if (esObj(it)) { x = unir([unir([it.parentesco, it.padecimiento], ": "), vivoTxt(it.vivo) ? "(" + vivoTxt(it.vivo) + ")" : ""], " "); if (x) { f.push(["", x]); } }
    }
    fila(f, "Notas", d.ahf.texto);
    sec("ahf", d.ahf.estado, f);

    f = []; x = d.apnp;
    parts = unir([x.tabaquismo.estado, x.tabaquismo.cigDia !== null && x.tabaquismo.cigDia !== "" ? x.tabaquismo.cigDia + " cig/día" : "", x.tabaquismo.anios !== null && x.tabaquismo.anios !== "" ? x.tabaquismo.anios + " años" : "", x.tabaquismo.it !== null && x.tabaquismo.it !== "" ? "IT " + x.tabaquismo.it : ""], " · ");
    fila(f, "Tabaquismo", parts);
    fila(f, "Alcoholismo", unir([x.alcohol.estado, x.alcohol.texto], " · "));
    fila(f, "Otras sustancias", unir([x.sustancias.estado, x.sustancias.texto], " · "));
    fila(f, "Vivienda", x.vivienda); fila(f, "Alimentación", x.alimentacion); fila(f, "Actividad física", x.actividadFisica);
    fila(f, "Inmunizaciones", x.inmunizaciones); fila(f, "Zoonosis", x.zoonosis); fila(f, "Notas", x.texto);
    sec("apnp", x.estado, f);

    f = []; x = d.app;
    for (i = 0; i < x.cronicos.length; i++) {
      it = x.cronicos[i];
      if (esObj(it)) { parts = unir([it.texto, cieTxt(it.cie10) ? "[" + cieTxt(it.cie10) + "]" : "", it.desde ? "desde " + it.desde : "", it.tratamiento ? "tx: " + it.tratamiento : ""], " · "); if (parts) { f.push(["Crónico", parts]); } }
    }
    filas = listaTexto(x.quirurgicos); for (i = 0; i < filas.length; i++) { f.push(["Quirúrgico", filas[i][1]]); }
    filas = listaTexto(x.traumaticos); for (i = 0; i < filas.length; i++) { f.push(["Traumático", filas[i][1]]); }
    filas = listaTexto(x.transfusionales); for (i = 0; i < filas.length; i++) { f.push(["Transfusional", filas[i][1]]); }
    filas = listaTexto(x.hospitalizaciones); for (i = 0; i < filas.length; i++) { f.push(["Hospitalización", filas[i][1]]); }
    sg = x.alergias;
    parts = [];
    for (i = 0; i < sg.items.length; i++) {
      it = sg.items[i];
      if (esObj(it)) { x = unir([it.agente, it.reaccion ? "reacción: " + it.reaccion : "", it.gravedad ? "gravedad: " + it.gravedad : ""], " · "); if (x) { parts.push(x); } }
    }
    f.push(["Alergias", unir([sg.estado === "negadas" ? "Negadas" : etq(sg.estado), parts.join("; ")], " · ")]);
    x = d.app;
    for (i = 0; i < x.medicamentos.length; i++) {
      it = x.medicamentos[i];
      if (esObj(it)) { parts = unir([it.nombre, it.dosis, it.via, it.frecuencia], " "); if (parts) { f.push(["Medicamento", parts]); } }
    }
    fila(f, "Notas", x.texto);
    sec("app", x.estado, f);

    f = []; x = d.ago;
    numFila(f, "Menarca", x.menarca, " años"); fila(f, "Ritmo menstrual", x.ritmo); fila(f, "FUM", x.fum); numFila(f, "IVSA", x.ivsa, " años");
    parts = unir([x.g !== null && x.g !== "" ? "G" + x.g : "", x.p !== null && x.p !== "" ? "P" + x.p : "", x.c !== null && x.c !== "" ? "C" + x.c : "", x.a !== null && x.a !== "" ? "A" + x.a : "", x.e !== null && x.e !== "" ? "E" + x.e : ""], " ");
    fila(f, "Gestas / paras / cesáreas / abortos / ectópicos", parts);
    fila(f, "Método de planificación", x.mpf); fila(f, "Citología cervical", x.citologia); fila(f, "Mastografía", x.mastografia);
    numFila(f, "Menopausia", x.menopausia, " años"); fila(f, "Notas", x.texto);
    sec("ago", x.estado, f);

    f = []; fila(f, "Inicio", d.padecimientoActual.inicio); fila(f, "Descripción", d.padecimientoActual.texto);
    sec("padecimientoActual", d.estadoSecciones.padecimientoActual, f);

    f = [];
    for (i = 0; i < SISTEMAS.length; i++) {
      it = d.sistemas[SISTEMAS[i][0]];
      f.push([SISTEMAS[i][1], unir([etq(it.estado, true), it.texto], ": ")]);
    }
    sec("sistemas", "", f);

    f = []; x = d.exploracion.signos;
    parts = [];
    if (x.taS !== null && x.taS !== "" || x.taD !== null && x.taD !== "") { parts.push("TA " + (x.taS === null ? "--" : x.taS) + "/" + (x.taD === null ? "--" : x.taD) + " mmHg"); }
    if (x.fc !== null && x.fc !== "") { parts.push("FC " + x.fc + " lpm"); }
    if (x.fr !== null && x.fr !== "") { parts.push("FR " + x.fr + " rpm"); }
    if (x.temp_c !== null && x.temp_c !== "") { parts.push("Temp " + x.temp_c + " °C"); }
    if (x.spo2 !== null && x.spo2 !== "") { parts.push("SpO₂ " + x.spo2 + " %"); }
    if (x.glucosa_mgdl !== null && x.glucosa_mgdl !== "") { parts.push("Glucosa " + x.glucosa_mgdl + " mg/dL"); }
    if (x.peso_kg !== null && x.peso_kg !== "") { parts.push("Peso " + x.peso_kg + " kg"); }
    if (x.talla_cm !== null && x.talla_cm !== "") { parts.push("Talla " + x.talla_cm + " cm"); }
    if (x.peso_kg !== null && x.peso_kg !== "" && x.talla_cm !== null && x.talla_cm !== "") { i = calcIMC(x.peso_kg, x.talla_cm); }
    else { i = x.imc !== null && x.imc !== "" && x.imc !== undefined && isFinite(Number(x.imc)) && Number(x.imc) > 0 && Number(x.imc) < 150 ? Number(x.imc) : null; }
    if (i !== null) { parts.push("IMC " + i); }
    fila(f, "Signos vitales", parts.join(" | "));
    x = d.exploracion;
    fila(f, "Habitus exterior", x.habitus); fila(f, "Cabeza", x.cabeza); fila(f, "Cuello", x.cuello); fila(f, "Tórax", x.torax);
    fila(f, "Abdomen", x.abdomen); fila(f, "Genitales", x.genitales); fila(f, "Extremidades", x.extremidades);
    fila(f, "Neurológico", x.neurologico); fila(f, "Piel y tegumentos", x.piel);
    sec("exploracion", d.estadoSecciones.exploracion, f);

    f = [];
    for (i = 0; i < d.resultadosPrevios.length; i++) {
      it = d.resultadosPrevios[i];
      if (esObj(it)) { parts = unir([it.fecha, it.estudio, it.resultado], " · "); if (parts) { f.push(["", parts]); } }
    }
    sec("resultadosPrevios", d.estadoSecciones.resultadosPrevios, f);

    f = [];
    for (i = 0; i < d.diagnosticos.length; i++) {
      it = d.diagnosticos[i];
      if (esObj(it)) {
        parts = unir([it.texto, cieTxt(it.cie10) ? "[CIE-10: " + cieTxt(it.cie10) + "]" : "", it.tipo, it.certeza], " · ");
        if (parts) { f.push([String(i + 1) + ".", parts]); }
      }
    }
    sec("diagnosticos", d.estadoSecciones.diagnosticos, f);

    f = []; x = d.plan;
    fila(f, "Plan", x.texto); fila(f, "Estudios", x.estudios); fila(f, "Interconsultas", x.interconsultas); fila(f, "Tratamiento", x.tratamiento);
    sec("plan", d.estadoSecciones.plan, f);

    f = []; x = d.pronostico;
    fila(f, "Para la vida", x.vida); fila(f, "Para la función", x.funcion); fila(f, "Notas", x.texto);
    sec("pronostico", d.estadoSecciones.pronostico, f);

    f = []; x = d.firma;
    fila(f, "Médico", x.nombre); fila(f, "Título", x.tituloProf); fila(f, "Cédula profesional", x.cedula);
    fila(f, "Institución del título", x.institucion); fila(f, "Fecha", x.fecha);
    sec("firma", "", f);
    return { doc: d, secciones: r };
  }

  var TITULO = "HISTORIA CLÍNICA (NOM-004-SSA3-2012)";
  var PIE = "Borrador de apoyo (Resident Assist). El expediente oficial es el de la unidad.";

  function medicoEfectivo(m, firma) {
    var med = esObj(m) ? m : {};
    if (s(med.nombre) || s(med.cedula)) { return med; }
    if (esObj(firma) && (s(firma.nombre) || s(firma.cedula))) {
      return { nombre: s(firma.nombre), tituloProf: s(firma.tituloProf), cedula: s(firma.cedula), titulo: s(firma.institucion), unidad: "", domicilio: "", tel: "" };
    }
    return med;
  }

  function lineasMedico(m) {
    var med = m || {};
    return {
      linea1: unir([med.nombre, med.tituloProf, med.cedula ? "Céd. Prof. " + med.cedula : "", med.titulo], " · "),
      linea2: unir([med.unidad, med.domicilio, med.tel ? "Tel. " + med.tel : ""], " · ")
    };
  }

  function aTexto(doc, medico) {
    var mo = modelo(doc), out = [], med = medicoEfectivo(medico, mo.doc.firma), lm = lineasMedico(med), i, j, sc, fl, n = 0;
    out.push(TITULO);
    if (lm.linea1) { out.push(lm.linea1); }
    if (lm.linea2) { out.push(lm.linea2); }
    for (i = 0; i < mo.secciones.length; i++) {
      sc = mo.secciones[i];
      if (sc.id === "firma") { continue; }
      n++;
      out.push("");
      out.push(n + ". " + sc.etiqueta.toUpperCase() + (sc.estadoEtiqueta ? "  [" + sc.estadoEtiqueta + "]" : ""));
      if (!sc.filas.length && sc.id !== "sistemas") { out.push("   (sin datos)"); }
      for (j = 0; j < sc.filas.length; j++) {
        fl = sc.filas[j];
        out.push("   " + (fl[0] ? fl[0] + ": " : "- ") + fl[1]);
      }
    }
    out.push("");
    out.push("Firma: ____________________________ (firma autógrafa del médico)");
    out.push(PIE);
    return out.join("\n");
  }

  function aHtmlImpresion(doc, medico, escapeFn) {
    var esc = typeof escapeFn === "function" ? escapeFn : escapeBasico;
    var mo = modelo(doc), med = medicoEfectivo(medico, mo.doc.firma), lm = lineasMedico(med), h = [], i, j, sc, fl, d = mo.doc, n = 0;
    h.push('<div class="ps-head"><h2>' + esc(med && med.nombre ? med.nombre : "Historia clínica") + "</h2>");
    h.push('<div class="ps-meta">' + esc(lm.linea1) + (lm.linea2 ? "<br>" + esc(lm.linea2) : "") + "</div></div>");
    h.push('<div class="hc-titulo">' + esc(TITULO) + "</div>");
    for (i = 0; i < mo.secciones.length; i++) {
      sc = mo.secciones[i];
      if (sc.id === "firma") { continue; }
      n++;
      h.push('<div class="hc-sec"><h3>' + esc(n + ". " + sc.etiqueta) + (sc.estadoEtiqueta ? ' <span class="hc-estado">' + esc(sc.estadoEtiqueta) + "</span>" : "") + "</h3>");
      if (!sc.filas.length && sc.id !== "sistemas") { h.push('<div class="hc-fila hc-vacio">Sin datos</div>'); }
      for (j = 0; j < sc.filas.length; j++) {
        fl = sc.filas[j];
        h.push('<div class="hc-fila">' + (fl[0] ? "<strong>" + esc(fl[0]) + ":</strong> " : "&bull; ") + esc(fl[1]) + "</div>");
      }
      h.push("</div>");
    }
    h.push('<div class="hc-pie">' + esc(PIE) + (d.firma.fecha ? " · " + esc(d.firma.fecha) : "") + "</div>");
    h.push('<div class="ps-sign"><span class="ps-sign-line">Firma autógrafa del Médico</span></div>');
    return h.join("");
  }

  return {
    VERSION: VERSION,
    estados: ESTADOS.slice(0),
    secciones: SECCIONES.slice(0),
    sistemas: SISTEMAS.slice(0),
    seccionesConEstadoAparte: CON_ESTADO_APARTE.slice(0),
    etiquetaEstado: etq,
    nuevo: nuevo,
    normalizar: normalizar,
    validar: validar,
    calcIMC: calcIMC,
    aTexto: aTexto,
    aHtmlImpresion: aHtmlImpresion,
    purgarVencidas: purgarVencidas,
    firmaDesde: firmaDesde,
    isoLocal: isoLocal,
    modelo: modelo
  };
})();
if (typeof module !== "undefined" && module.exports) { module.exports = RAHC; }
