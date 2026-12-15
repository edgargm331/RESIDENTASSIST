/* core/ra-hc-ui-1.0.js — UI e integración clínica NOM-004 sobre core/ra-hc-1.0.js.
 * ES5 puro (var y function), sin red, sin diálogos nativos, sin HTML directo inseguro.
 * Al cargarse NO lee ni escribe en localStorage.
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var TTL_KEY = "ra_v1_hist_ttl";

  var PROFILES = {
    gyo: {
      id: "gyo",
      titulo: "Antecedentes gineco-obstétricos",
      campos: [
        { k: "menarca", lbl: "Menarca (años)", tipo: "num" },
        { k: "ritmo", lbl: "Ritmo menstrual", tipo: "txt" },
        { k: "fum", lbl: "FUM (YYYY-MM-DD)", tipo: "txt" },
        { k: "ivsa", lbl: "IVSA (años)", tipo: "num" },
        { k: "g", lbl: "Gestas (G)", tipo: "num" },
        { k: "p", lbl: "Paras (P)", tipo: "num" },
        { k: "c", lbl: "Cesáreas (C)", tipo: "num" },
        { k: "a", lbl: "Abortos (A)", tipo: "num" },
        { k: "e", lbl: "Ectópicos (E)", tipo: "num" },
        { k: "sdg_fpp", lbl: "SDG / FPP", tipo: "txt" },
        { k: "mpf", lbl: "Método de planificación", tipo: "txt" },
        { k: "citologia", lbl: "Citología cervical (NOM-014)", tipo: "txt" },
        { k: "mastografia", lbl: "Mastografía (NOM-041)", tipo: "txt" },
        { k: "menopausia", lbl: "Menopausia (años)", tipo: "num" },
        { k: "notas", lbl: "Notas gineco-obstétricas", tipo: "area", full: true }
      ]
    },
    pedi: {
      id: "pedi",
      titulo: "Antecedentes perinatales, desarrollo y vacunas",
      campos: [
        { k: "sdg_nac", lbl: "SDG al nacimiento", tipo: "txt" },
        { k: "via_nac", lbl: "Vía de nacimiento (parto / cesárea)", tipo: "txt" },
        { k: "peso_nac", lbl: "Peso al nacer (g)", tipo: "txt" },
        { k: "talla_nac", lbl: "Talla al nacer (cm)", tipo: "txt" },
        { k: "apgar", lbl: "APGAR (1' / 5')", tipo: "txt" },
        { k: "tamiz", lbl: "Tamiz metabólico / auditivo / cardiaco", tipo: "txt" },
        { k: "alimentacion", lbl: "Seno materno / fórmula / ablactación", tipo: "txt" },
        { k: "desarrollo", lbl: "Hitos del neurodesarrollo", tipo: "txt" },
        { k: "vacunas", lbl: "Esquema de vacunación CENSIA", tipo: "area", full: true },
        { k: "notas", lbl: "Notas perinatales / pediátricas", tipo: "area", full: true }
      ]
    },
    orl: {
      id: "orl",
      titulo: "Exploración dirigida de ORL",
      campos: [
        { k: "otoscopia", lbl: "Otoscopia OD / OI", tipo: "txt" },
        { k: "rinoscopia", lbl: "Rinoscopia anterior / tabique / cornetes", tipo: "txt" },
        { k: "orofaringe", lbl: "Orofaringe y amígdalas (Brodsky)", tipo: "txt" },
        { k: "laringe", lbl: "Voz / laringe", tipo: "txt" },
        { k: "cuello", lbl: "Cuello y cadenas ganglionares", tipo: "txt" },
        { k: "pares", lbl: "Pares craneales (VII House-Brackmann / VIII / HINTS)", tipo: "txt" },
        { k: "audiometria", lbl: "Diapasones (Rinne-Weber) / audiometría", tipo: "txt" },
        { k: "notas", lbl: "Notas de exploración ORL", tipo: "area", full: true }
      ]
    },
    oftalmo: {
      id: "oftalmo",
      titulo: "Exploración oftalmológica dirigida",
      campos: [
        { k: "av", lbl: "Agudeza visual OD / OI", tipo: "txt" },
        { k: "pupilas", lbl: "Pupilas y defecto pupilar aferente (DPA)", tipo: "txt" },
        { k: "pio", lbl: "Presión intraocular OD / OI (mmHg)", tipo: "txt" },
        { k: "anexos", lbl: "Párpados y anexos", tipo: "txt" },
        { k: "biomicro", lbl: "Conjuntiva / córnea / cámara anterior", tipo: "txt" },
        { k: "cristalino", lbl: "Cristalino y reflejo rojo", tipo: "txt" },
        { k: "fondo", lbl: "Fondo de ojo (papila, mácula, vasos)", tipo: "txt" },
        { k: "movimientos", lbl: "Movimientos oculares y campos visuales", tipo: "txt" },
        { k: "notas", lbl: "Notas oftalmológicas", tipo: "area", full: true }
      ]
    },
    radio: {
      id: "radio",
      titulo: "Solicitud e indicación del estudio",
      campos: [
        { k: "modalidad", lbl: "Modalidad y región anatómica", tipo: "txt" },
        { k: "indicacion", lbl: "Indicación clínica / sospecha diagnóstica", tipo: "txt" },
        { k: "previos", lbl: "Estudios previos para comparación", tipo: "txt" },
        { k: "contraste", lbl: "Medio de contraste (yodado / gadolinio / sin contraste)", tipo: "txt" },
        { k: "alergia_contraste", lbl: "Alergia a contraste / premedicación", tipo: "txt" },
        { k: "tfg", lbl: "Función renal / TFG (mL/min/1.73 m²)", tipo: "txt" },
        { k: "embarazo", lbl: "Embarazo / lactancia / protección radiológica", tipo: "txt" },
        { k: "consentimiento", lbl: "Consentimiento informado del estudio", tipo: "txt" },
        { k: "notas", lbl: "Observaciones radiológicas", tipo: "area", full: true }
      ]
    },
    psiq: {
      id: "psiq",
      titulo: "Evaluación psiquiátrica y examen mental",
      campos: [
        { k: "motivo_ref", lbl: "Motivo de referencia / ingreso", tipo: "txt" },
        { k: "apariencia", lbl: "Apariencia, actitud y psicomotricidad", tipo: "txt" },
        { k: "lenguaje_pensamiento", lbl: "Lenguaje y curso/contenido del pensamiento", tipo: "txt" },
        { k: "afecto", lbl: "Estado de ánimo y afecto", tipo: "txt" },
        { k: "sensopercepcion", lbl: "Sensopercepción", tipo: "txt" },
        { k: "cognicion", lbl: "Cognición, orientación y juicio", tipo: "txt" },
        { k: "riesgo_suicida", lbl: "Tamizaje de riesgo suicida / heteroagresión (NOM-025)", tipo: "txt" },
        { k: "sustancias", lbl: "Consumo de sustancias", tipo: "txt" },
        { k: "red_apoyo", lbl: "Red de apoyo familiar / social", tipo: "txt" },
        { k: "notas", lbl: "Notas clínicas de psiquiatría", tipo: "area", full: true }
      ]
    },
    geri: {
      id: "geri",
      titulo: "Valoración geriátrica integral (VGI)",
      campos: [
        { k: "funcional", lbl: "Esfera funcional (ABVD / AIVD · Barthel / Lawton)", tipo: "txt" },
        { k: "cognitiva", lbl: "Esfera cognitiva y delirium (Mini-Cog / MMSE / 4AT)", tipo: "txt" },
        { k: "afectiva", lbl: "Esfera afectiva (GDS-15)", tipo: "txt" },
        { k: "nutricion", lbl: "Tamizaje nutricional y marcha (MNA-SF / Timed Up & Go)", tipo: "txt" },
        { k: "fragilidad", lbl: "Fragilidad / sarcopenia (CFS / FRAIL / SARC-F)", tipo: "txt" },
        { k: "polifarmacia", lbl: "Polifarmacia, conciliación y criterios Beers / STOPP", tipo: "area", full: true },
        { k: "social", lbl: "Red de apoyo y cuidador primario", tipo: "txt" },
        { k: "notas", lbl: "Notas geriátricas", tipo: "area", full: true }
      ]
    },
    anest: {
      id: "anest",
      titulo: "Valoración preanestésica (NOM-006)",
      campos: [
        { k: "asa", lbl: "Estado físico ASA y clasificación de cirugía", tipo: "txt" },
        { k: "via_aerea", lbl: "Vía aérea (Mallampati, distancia tiromentoniana, apertura)", tipo: "txt" },
        { k: "ayuno", lbl: "Ayuno preoperatorio (sólidos / líquidos claros)", tipo: "txt" },
        { k: "capacidad_func", lbl: "Capacidad funcional (METs) y riesgo cardiovascular", tipo: "txt" },
        { k: "apfel_stop", lbl: "Riesgo PONV (Apfel) / SAOS (STOP-BANG)", tipo: "txt" },
        { k: "alergias_anest", lbl: "Alergias anestésicas / hipertermia maligna familiar", tipo: "txt" },
        { k: "anticoagulantes", lbl: "Anticoagulantes / antiagregantes y último horario", tipo: "txt" },
        { k: "plan_anestesico", lbl: "Técnica anestésica propuesta y monitoreo", tipo: "txt" },
        { k: "notas", lbl: "Notas preanestésicas", tipo: "area", full: true }
      ]
    },
    urg: {
      id: "urg",
      titulo: "Valoración inicial de urgencias (ABCDE y triage)",
      campos: [
        { k: "triage", lbl: "Triage / nivel de prioridad y hora de ingreso", tipo: "txt" },
        { k: "via_aerea_a", lbl: "A — Vía aérea e inmovilización cervical", tipo: "txt" },
        { k: "ventilacion_b", lbl: "B — Ventilación y mecánica respiratoria", tipo: "txt" },
        { k: "circulacion_c", lbl: "C — Circulación, perfusión y accesos vasculares", tipo: "txt" },
        { k: "deficit_d", lbl: "D — Déficit neurológico (Glasgow / pupilas / glucosa)", tipo: "txt" },
        { k: "exposicion_e", lbl: "E — Exposición y control térmico", tipo: "txt" },
        { k: "mecanismo", lbl: "Mecanismo de lesión / evento agudo", tipo: "txt" },
        { k: "ultima_comida", lbl: "Última ingesta y hora de inicio de síntomas", tipo: "txt" },
        { k: "notas", lbl: "Notas de urgencias / reanimación", tipo: "area", full: true }
      ]
    },
    mi: {
      id: "mi",
      titulo: "Valoración de Medicina Interna y comorbilidades",
      campos: [
        { k: "comorbilidades", lbl: "Comorbilidades principales y tiempo de evolución", tipo: "area", full: true },
        { k: "tratamiento_habitual", lbl: "Tratamiento habitual y conciliación medicamentosa", tipo: "area", full: true },
        { k: "funcionalidad", lbl: "Clase funcional (NYHA / ECOG) y red de apoyo", tipo: "txt" },
        { k: "cardiopulmonar", lbl: "Exploración cardiopulmonar dirigida", tipo: "txt" },
        { k: "renal_metabolico", lbl: "Función renal / estado metabólico / electrolitos", tipo: "txt" },
        { k: "hospitalizaciones", lbl: "Hospitalizaciones o infecciones recientes", tipo: "txt" },
        { k: "profilaxis", lbl: "Profilaxis TVP / úlcera / vacunación", tipo: "txt" },
        { k: "notas", lbl: "Notas clínicas de Medicina Interna", tipo: "area", full: true }
      ]
    },
    cx: {
      id: "cx",
      titulo: "Valoración quirúrgica (Cirugía General)",
      campos: [
        { k: "cirugias_previas", lbl: "Cirugías previas y complicaciones", tipo: "area", full: true },
        { k: "abdomen_agudo", lbl: "Exploración abdominal dirigida y signos peritoneales", tipo: "area", full: true },
        { k: "asa_riesgo", lbl: "Clasificación ASA y riesgo quirúrgico", tipo: "txt" },
        { k: "ayuno", lbl: "Ayuno y última ingesta", tipo: "txt" },
        { k: "hemoderivados", lbl: "Grupo y Rh / reserva de hemoderivados", tipo: "txt" },
        { k: "anticoagulacion", lbl: "Anticoagulantes / antiagregantes", tipo: "txt" },
        { k: "herida_drenajes", lbl: "Herida quirúrgica / estomas / drenajes", tipo: "txt" },
        { k: "consentimiento_qx", lbl: "Consentimiento informado quirúrgico", tipo: "txt" },
        { k: "notas", lbl: "Notas quirúrgicas", tipo: "area", full: true }
      ]
    },
    derma: {
      id: "derma",
      titulo: "Exploración dermatológica dirigida",
      campos: [
        { k: "topografia", lbl: "Topografía (localización, simetría, segmentos)", tipo: "txt" },
        { k: "morfologia", lbl: "Morfología (lesiones elementales primarias y secundarias)", tipo: "area", full: true },
        { k: "evolucion_sintomas", lbl: "Evolución, prurito, dolor y tratamientos tópicos previos", tipo: "area", full: true },
        { k: "fototipo", lbl: "Fototipo (Fitzpatrick) y fotoexposición", tipo: "txt" },
        { k: "anexos_mucosas", lbl: "Anexos (pelo/uñas) y mucosas (Nikolsky si aplica)", tipo: "txt" },
        { k: "dermatoscopia", lbl: "Dermatoscopia / luz de Wood / KOH", tipo: "txt" },
        { k: "biopsia", lbl: "Sitio de biopsia o cultivo propuesto", tipo: "txt" },
        { k: "notas", lbl: "Notas dermatológicas", tipo: "area", full: true }
      ]
    },
    uci: {
      id: "uci",
      titulo: "Valoración de Medicina Crítica / UCI",
      campos: [
        { k: "motivo_uci", lbl: "Motivo de ingreso a UCI y procedencia", tipo: "txt" },
        { k: "via_aerea_vm", lbl: "Vía aérea y ventilación mecánica (modo, Vt, PEEP, FiO₂)", tipo: "area", full: true },
        { k: "hemodinamia", lbl: "Estado hemodinámico, perfusión y vasopresores", tipo: "area", full: true },
        { k: "neuro_sedacion", lbl: "Estado neurológico y sedación (RASS / CAM-ICU / CPOT)", tipo: "txt" },
        { k: "renal_balance", lbl: "Balance hídrico, diuresis y función renal", tipo: "txt" },
        { k: "accesos_dispositivos", lbl: "Accesos vasculares, sondas y dispositivos invasivos", tipo: "txt" },
        { k: "gravedad", lbl: "Escalas de gravedad (SOFA / APACHE II)", tipo: "txt" },
        { k: "fasthug", lbl: "Profilaxis UCI (FAST-HUG-BID)", tipo: "txt" },
        { k: "notas", lbl: "Notas de Medicina Crítica / UCI", tipo: "area", full: true }
      ]
    }
  };

  function str(v) {
    return v === null || v === undefined ? "" : String(v).replace(/^\s+|\s+$/g, "");
  }

  function numOrNull(v) {
    var s = str(v);
    var n;
    if (!s) return null;
    n = Number(s);
    return isFinite(n) ? n : null;
  }

  function escapeHtml(x) {
    return String(x === null || x === undefined ? "" : x)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/\x22/g, "&quot;")
      .replace(/\x27/g, "&#039;");
  }

  function getStorage() {
    try {
      return typeof localStorage !== "undefined" ? localStorage : null;
    } catch (e) {
      return null;
    }
  }

  function getProfile(appId) {
    return PROFILES[appId] || null;
  }

  function cleanSpecObject(prof, specData) {
    var out = {};
    var i, f, val;
    if (!prof || !specData || typeof specData !== "object") return out;
    for (i = 0; i < prof.campos.length; i++) {
      f = prof.campos[i];
      val = str(specData[f.k]);
      if (val !== "") out[f.k] = val;
    }
    return out;
  }

  function applySpecToDoc(doc, appId, specData, core) {
    var d = core.normalizar(doc || {});
    var prof = getProfile(appId);
    var cleaned = cleanSpecObject(prof, specData);
    var hasData = Object.keys(cleaned).length > 0;
    var parts = [];
    if (!d.extensiones || typeof d.extensiones !== "object") d.extensiones = {};
    d.extensiones[appId] = cleaned;

    if (appId === "gyo" && prof) {
      if (cleaned.menarca !== undefined) d.ago.menarca = numOrNull(cleaned.menarca);
      if (cleaned.ritmo !== undefined) d.ago.ritmo = cleaned.ritmo;
      if (cleaned.fum !== undefined) d.ago.fum = cleaned.fum;
      if (cleaned.ivsa !== undefined) d.ago.ivsa = numOrNull(cleaned.ivsa);
      if (cleaned.g !== undefined) d.ago.g = numOrNull(cleaned.g);
      if (cleaned.p !== undefined) d.ago.p = numOrNull(cleaned.p);
      if (cleaned.c !== undefined) d.ago.c = numOrNull(cleaned.c);
      if (cleaned.a !== undefined) d.ago.a = numOrNull(cleaned.a);
      if (cleaned.e !== undefined) d.ago.e = numOrNull(cleaned.e);
      if (cleaned.mpf !== undefined) d.ago.mpf = cleaned.mpf;
      if (cleaned.citologia !== undefined) d.ago.citologia = cleaned.citologia;
      if (cleaned.mastografia !== undefined) d.ago.mastografia = cleaned.mastografia;
      if (cleaned.menopausia !== undefined) d.ago.menopausia = numOrNull(cleaned.menopausia);
      if (cleaned.sdg_fpp || cleaned.notas) {
        if (cleaned.sdg_fpp) parts.push("SDG/FPP: " + cleaned.sdg_fpp);
        if (cleaned.notas) parts.push(cleaned.notas);
        d.ago.texto = parts.join(" · ");
      }
      if (hasData && (d.ago.estado === "no interrogado" || d.ago.estado === "no aplica")) {
        d.ago.estado = "positivo";
      }
    } else if (appId === "pedi" && hasData) {
      if (cleaned.vacunas) {
        d.apnp.inmunizaciones = cleaned.vacunas;
        if (d.apnp.estado === "no interrogado") d.apnp.estado = "positivo";
      }
    } else if (appId === "orl" && hasData) {
      if (!str(d.exploracion.cabeza)) {
        if (cleaned.otoscopia) parts.push("Otoscopia: " + cleaned.otoscopia);
        if (cleaned.rinoscopia) parts.push("Rinoscopia: " + cleaned.rinoscopia);
        if (cleaned.orofaringe) parts.push("Orofaringe: " + cleaned.orofaringe);
        if (parts.length) d.exploracion.cabeza = parts.join(" | ");
      }
      if (!str(d.exploracion.cuello) && cleaned.cuello) {
        d.exploracion.cuello = cleaned.cuello;
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && (parts.length || cleaned.cuello)) {
        d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "oftalmo" && hasData) {
      if (!str(d.exploracion.cabeza)) {
        if (cleaned.av) parts.push("AV: " + cleaned.av);
        if (cleaned.pupilas) parts.push("Pupilas: " + cleaned.pupilas);
        if (cleaned.pio) parts.push("PIO: " + cleaned.pio);
        if (cleaned.fondo) parts.push("Fondo: " + cleaned.fondo);
        if (parts.length) d.exploracion.cabeza = parts.join(" | ");
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && parts.length) {
        d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "psiq" && hasData) {
      /* Candado anti-invención: nunca prellena riesgo_suicida si vino vacío */
      if (!str(d.exploracion.neurologico)) {
        if (cleaned.afecto) parts.push("Afecto: " + cleaned.afecto);
        if (cleaned.cognicion) parts.push("Cognición: " + cleaned.cognicion);
        if (parts.length) d.exploracion.neurologico = parts.join(" | ");
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && parts.length) {
        d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "geri" && hasData) {
      if (!str(d.exploracion.neurologico) && cleaned.cognitiva) {
        d.exploracion.neurologico = "Cognición VGI: " + cleaned.cognitiva;
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && cleaned.cognitiva) {
        d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "anest" && hasData) {
      if (!str(d.exploracion.cabeza) && cleaned.via_aerea) {
        d.exploracion.cabeza = "Vía aérea: " + cleaned.via_aerea;
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && cleaned.via_aerea) {
        d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "urg" && hasData) {
      if (!str(d.exploracion.neurologico) && cleaned.deficit_d) {
        d.exploracion.neurologico = "Déficit (D): " + cleaned.deficit_d;
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && cleaned.deficit_d) {
        d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "mi" && hasData) {
      if (!str(d.app.texto) && cleaned.comorbilidades) {
        d.app.texto = "Comorbilidades MI: " + cleaned.comorbilidades;
        if (d.app.estado === "no interrogado") d.app.estado = "positivo";
      }
      if (!str(d.exploracion.torax) && cleaned.cardiopulmonar) {
        d.exploracion.torax = "Cardiopulmonar MI: " + cleaned.cardiopulmonar;
        if (d.estadoSecciones.exploracion === "no interrogado") d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "cx" && hasData) {
      if (!str(d.exploracion.abdomen) && cleaned.abdomen_agudo) {
        d.exploracion.abdomen = "Abdomen Cx: " + cleaned.abdomen_agudo;
        if (d.estadoSecciones.exploracion === "no interrogado") d.estadoSecciones.exploracion = "positivo";
      }
    } else if (appId === "derma" && hasData) {
      if (!str(d.exploracion.piel)) {
        if (cleaned.topografia) parts.push("Topografía: " + cleaned.topografia);
        if (cleaned.morfologia) parts.push("Morfología: " + cleaned.morfologia);
        if (parts.length) {
          d.exploracion.piel = parts.join(" | ");
          if (d.estadoSecciones.exploracion === "no interrogado") d.estadoSecciones.exploracion = "positivo";
        }
      }
    } else if (appId === "uci" && hasData) {
      if (!str(d.exploracion.torax) && cleaned.via_aerea_vm) {
        d.exploracion.torax = "VM / vía aérea: " + cleaned.via_aerea_vm;
      }
      if (!str(d.exploracion.neurologico) && cleaned.neuro_sedacion) {
        d.exploracion.neurologico = "Sedación / delirium: " + cleaned.neuro_sedacion;
      }
      if (d.estadoSecciones.exploracion === "no interrogado" && (cleaned.via_aerea_vm || cleaned.neuro_sedacion)) {
        d.estadoSecciones.exploracion = "positivo";
      }
    }

    d.identificacion.extendida = null;
    d.firma.metodo = "ninguna";
    return core.normalizar(d);
  }

  function specRows(doc, appId) {
    var prof = getProfile(appId);
    var src = doc && doc.extensiones && doc.extensiones[appId];
    var rows = [];
    var i, f, val;
    if (!prof || !src || typeof src !== "object") return rows;
    for (i = 0; i < prof.campos.length; i++) {
      f = prof.campos[i];
      val = str(src[f.k]);
      if (val !== "") rows.push([f.lbl, val]);
    }
    return rows;
  }

  function buildTexto(doc, medico, appId, core) {
    var d = core.normalizar(doc || {});
    var base = core.aTexto(d, medico);
    var prof = getProfile(appId);
    var rows = specRows(d, appId);
    var block = [];
    var i, idx;
    if (!prof || !rows.length) return base;
    block.push("");
    block.push("SECCIÓN CLÍNICA (" + prof.titulo.toUpperCase() + ")");
    for (i = 0; i < rows.length; i++) {
      block.push("   " + rows[i][0] + ": " + rows[i][1]);
    }
    idx = base.indexOf("\nFirma:");
    if (idx !== -1) {
      return base.slice(0, idx) + "\n" + block.join("\n") + base.slice(idx);
    }
    return base + "\n" + block.join("\n");
  }

  function buildPrintHtml(doc, medico, appId, core) {
    var d = core.normalizar(doc || {});
    var base = core.aHtmlImpresion(d, medico, escapeHtml);
    var prof = getProfile(appId);
    var rows = specRows(d, appId);
    var out = [];
    var i, idx;
    if (!prof || !rows.length) return base;
    out.push('<div class="hc-sec rahc-print-spec"><h3>' + escapeHtml(prof.titulo) + "</h3>");
    for (i = 0; i < rows.length; i++) {
      out.push('<div class="hc-fila"><strong>' + escapeHtml(rows[i][0]) + ":</strong> " + escapeHtml(rows[i][1]) + "</div>");
    }
    out.push("</div>");
    idx = base.indexOf('<div class="hc-pie">');
    if (idx !== -1) {
      return base.slice(0, idx) + out.join("") + base.slice(idx);
    }
    return base + out.join("");
  }

  function readTtlHours() {
    var st = getStorage();
    var v = st ? Number(st.getItem(TTL_KEY)) : 0;
    return isFinite(v) && v > 0 ? v : 24;
  }

  function readStore(storageKey, core) {
    var st = getStorage();
    var normMap = {};
    var parsed, keys, i, k, res;
    if (!st || !storageKey) return normMap;
    try {
      parsed = JSON.parse(st.getItem(storageKey) || "{}");
    } catch (e) {
      parsed = {};
    }
    if (!parsed || typeof parsed !== "object") return normMap;
    keys = Object.keys(parsed);
    for (i = 0; i < keys.length; i++) {
      k = keys[i];
      if (parsed[k] && typeof parsed[k] === "object") {
        normMap[k] = core.normalizar(parsed[k]);
      }
    }
    res = core.purgarVencidas(normMap, new Date().getTime());
    return res && res.mapa ? res.mapa : {};
  }

  function writeStore(storageKey, map) {
    var st = getStorage();
    if (!st || !storageKey) return false;
    try {
      st.setItem(storageKey, JSON.stringify(map || {}));
      return true;
    } catch (e) {
      return false;
    }
  }

  function saveRecord(storageKey, bucketKey, doc, core) {
    var store = readStore(storageKey, core);
    var norm = core.normalizar(doc || {});
    norm.actualizada = core.isoLocal(new Date().getTime());
    norm.identificacion.extendida = null;
    norm.firma.metodo = "ninguna";
    store[bucketKey || "__default__"] = norm;
    writeStore(storageKey, store);
    return norm;
  }

  function deleteRecord(storageKey, bucketKey, core) {
    var store = readStore(storageKey, core);
    delete store[bucketKey || "__default__"];
    return writeStore(storageKey, store);
  }

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function mkField(label, type, opts) {
    var wrap = el("label", "rahc-field" + (opts && opts.full ? " rahc-full" : ""), label);
    var ctrl, i, op;
    if (type === "select") {
      ctrl = document.createElement("select");
      for (i = 0; i < opts.options.length; i++) {
        op = document.createElement("option");
        op.value = opts.options[i][0];
        op.textContent = opts.options[i][1];
        ctrl.appendChild(op);
      }
    } else if (type === "area") {
      ctrl = document.createElement("textarea");
      ctrl.rows = (opts && opts.rows) || 2;
      if (opts && opts.placeholder) ctrl.placeholder = opts.placeholder;
    } else {
      ctrl = document.createElement("input");
      ctrl.type = type || "text";
      if (opts && opts.placeholder) ctrl.placeholder = opts.placeholder;
    }
    if (opts && opts.id) ctrl.id = opts.id;
    wrap.appendChild(ctrl);
    return { wrap: wrap, ctrl: ctrl };
  }

  function estadoSelect(id) {
    return mkField("Estado", "select", {
      id: id,
      options: [
        ["no interrogado", "Pendiente / no interrogado"],
        ["positivo", "Positivo / registrado"],
        ["negado", "Negado / sin hallazgos"],
        ["no aplica", "No aplica"]
      ]
    });
  }

  function mount(opts) {
    var cfg = opts || {};
    var core = cfg.core || root.RAHC;
    var appId = cfg.app || "";
    var prof = getProfile(appId);
    var host = cfg.host;
    var storageKey = cfg.storageKey || ("ra_v1_" + appId + "_hc");
    var modalBg, badge, inputs = {}, specInputs = {}, currentDoc = null, currentBucket = "__default__";
    var launchWrap, btnOpen, modal, hd, hdCopy, hdTitle, hdSub, btnClose, body;
    var delConfirm, btnDelOk, btnDelCancel, ft, btnSave, btnToNota, btnPrint, btnDel;
    var imcLabel;

    if (!host || !core || !prof) return null;

    function getPx() {
      try {
        return typeof cfg.getPatient === "function" ? cfg.getPatient() : null;
      } catch (e) {
        return null;
      }
    }

    function getMed() {
      try {
        return typeof cfg.getMedico === "function" ? cfg.getMedico() : {};
      } catch (e) {
        return {};
      }
    }

    function bucketOfPx(px) {
      return px && px.id ? String(px.id) : "__default__";
    }

    function refreshBadge() {
      var px = getPx();
      var bk = bucketOfPx(px);
      var store = readStore(storageKey, core);
      var doc = store[bk];
      if (!badge) return;
      if (doc) {
        badge.textContent = "Guardada";
        badge.className = "rahc-badge ok";
      } else {
        badge.textContent = "Sin HC";
        badge.className = "rahc-badge";
      }
    }

    function buildSection(title, extraClass) {
      var sec = el("div", "rahc-sec" + (extraClass ? " " + extraClass : ""));
      var shd = el("div", "rahc-sec-hd");
      var h4 = el("h4", "", title);
      var grid = el("div", "rahc-grid");
      shd.appendChild(h4);
      sec.appendChild(shd);
      sec.appendChild(grid);
      return { sec: sec, hd: shd, grid: grid };
    }

    function buildUi() {
      var i, f, secId, secSpec, secAnt, secPad, secExp, secPlan;
      var ctrlObj;

      host.textContent = "";
      launchWrap = el("div", "rahc-launch-wrap");
      btnOpen = el("button", "rahc-launch", "Historia clínica NOM-004");
      btnOpen.type = "button";
      btnOpen.id = "btn-ra-hc-open";
      badge = el("span", "rahc-badge", "Sin HC");
      badge.id = "ra-hc-badge";
      launchWrap.appendChild(btnOpen);
      launchWrap.appendChild(badge);
      host.appendChild(launchWrap);

      modalBg = document.getElementById("ra-hc-modal");
      if (modalBg && modalBg.parentNode) modalBg.parentNode.removeChild(modalBg);

      modalBg = el("div", "rahc-bg no-print");
      modalBg.id = "ra-hc-modal";
      modal = el("div", "rahc-modal");
      modal.setAttribute("role", "dialog");
      modal.setAttribute("aria-modal", "true");
      modal.setAttribute("aria-labelledby", "ra-hc-title");

      hd = el("div", "rahc-hd");
      hdCopy = el("div", "");
      hdTitle = el("h3", "", "Historia clínica NOM-004 · " + (cfg.appName || appId.toUpperCase()));
      hdTitle.id = "ra-hc-title";
      hdSub = el("div", "rahc-sub", "Local cifrable / offline · sin firma electrónica · sin IA");
      hdCopy.appendChild(hdTitle);
      hdCopy.appendChild(hdSub);
      btnClose = el("button", "rahc-close", "×");
      btnClose.type = "button";
      btnClose.id = "btn-ra-hc-close";
      btnClose.setAttribute("aria-label", "Cerrar historia clínica");
      hd.appendChild(hdCopy);
      hd.appendChild(btnClose);

      body = el("div", "rahc-body");

      /* 1. Ficha de identificación */
      secId = buildSection("1. Ficha de identificación");
      var idFields = [
        ["id_nombre", "Nombre / iniciales", "text"],
        ["id_edad", "Edad (años)", "number"],
        ["id_sexo", "Sexo", "select", [["", "Elegir..."], ["F", "Femenino"], ["M", "Masculino"]]],
        ["id_folio", "Folio / expediente", "text"],
        ["id_interrogatorio", "Interrogatorio", "select", [["directo", "Directo"], ["indirecto", "Indirecto"], ["mixto", "Mixto"]]],
        ["id_informante", "Informante (si es indirecto/pediátrico)", "text"]
      ];
      for (i = 0; i < idFields.length; i++) {
        ctrlObj = mkField(idFields[i][1], idFields[i][2], {
          id: "rahc-" + idFields[i][0],
          options: idFields[i][3]
        });
        inputs[idFields[i][0]] = ctrlObj.ctrl;
        secId.grid.appendChild(ctrlObj.wrap);
      }
      body.appendChild(secId.sec);

      /* 2. Sección propia de especialidad */
      secSpec = buildSection("2. Sección clínica · " + prof.titulo, "rahc-spec-box");
      for (i = 0; i < prof.campos.length; i++) {
        f = prof.campos[i];
        ctrlObj = mkField(f.lbl, f.tipo === "num" ? "number" : f.tipo === "area" ? "area" : "text", {
          id: "rahc-spec-" + f.k,
          full: !!f.full
        });
        specInputs[f.k] = ctrlObj.ctrl;
        secSpec.grid.appendChild(ctrlObj.wrap);
      }
      body.appendChild(secSpec.sec);

      /* 3. Antecedentes AHF, APNP, APP, Alergias */
      secAnt = buildSection("3. Antecedentes (AHF · APNP · APP · Alergias)");
      var antDefs = [
        ["ahf_estado", "AHF · estado", "select", [["no interrogado", "Pendiente"], ["positivo", "Positivo"], ["negado", "Negados"], ["no aplica", "No aplica"]]],
        ["ahf_texto", "AHF · detalle", "area"],
        ["apnp_estado", "APNP · estado", "select", [["no interrogado", "Pendiente"], ["positivo", "Positivo"], ["negado", "Negados"], ["no aplica", "No aplica"]]],
        ["apnp_texto", "APNP · vivienda / hábitos / inmunizaciones", "area"],
        ["app_estado", "APP · estado", "select", [["no interrogado", "Pendiente"], ["positivo", "Positivo"], ["negado", "Negados"], ["no aplica", "No aplica"]]],
        ["app_texto", "APP · crónicos, cirugías, hospitalizaciones y fármacos", "area"],
        ["aler_estado", "Alergias · estado", "select", [["no interrogado", "Pendiente"], ["negado", "Negadas"], ["positivo", "Positivas"], ["no aplica", "No aplica"]]],
        ["aler_agente", "Alergias · fármaco/agente y reacción", "text"]
      ];
      for (i = 0; i < antDefs.length; i++) {
        ctrlObj = mkField(antDefs[i][1], antDefs[i][2], {
          id: "rahc-" + antDefs[i][0],
          options: antDefs[i][3]
        });
        inputs[antDefs[i][0]] = ctrlObj.ctrl;
        secAnt.grid.appendChild(ctrlObj.wrap);
      }
      body.appendChild(secAnt.sec);

      /* 4. Padecimiento actual */
      secPad = buildSection("4. Padecimiento actual y sistemas");
      ctrlObj = estadoSelect("rahc-pad_estado");
      inputs.pad_estado = ctrlObj.ctrl;
      secPad.grid.appendChild(ctrlObj.wrap);
      ctrlObj = mkField("Inicio / evolución", "text", { id: "rahc-pad_inicio" });
      inputs.pad_inicio = ctrlObj.ctrl;
      secPad.grid.appendChild(ctrlObj.wrap);
      ctrlObj = mkField("Descripción clínica y sistemas relevantes", "area", { id: "rahc-pad_texto", full: true, rows: 3 });
      inputs.pad_texto = ctrlObj.ctrl;
      secPad.grid.appendChild(ctrlObj.wrap);
      body.appendChild(secPad.sec);

      /* 5. Exploración física y signos vitales */
      secExp = buildSection("5. Exploración física y signos vitales");
      var expDefs = [
        ["exp_estado", "Exploración · estado", "select", [["no interrogado", "Pendiente"], ["positivo", "Registrado"], ["negado", "Sin hallazgos"], ["no aplica", "No aplica"]]],
        ["sv_tas", "TA sistólica (mmHg)", "number"],
        ["sv_tad", "TA diastólica (mmHg)", "number"],
        ["sv_fc", "FC (lpm)", "number"],
        ["sv_fr", "FR (rpm)", "number"],
        ["sv_temp", "Temp (°C)", "number"],
        ["sv_spo2", "SpO₂ (%)", "number"],
        ["sv_peso", "Peso (kg)", "number"],
        ["sv_talla", "Talla (cm)", "number"],
        ["exp_habitus", "Habitus y exploración física general", "area", true]
      ];
      for (i = 0; i < expDefs.length; i++) {
        ctrlObj = mkField(expDefs[i][1], expDefs[i][2], {
          id: "rahc-" + expDefs[i][0],
          options: typeof expDefs[i][3] === "object" ? expDefs[i][3] : null,
          full: expDefs[i][3] === true
        });
        inputs[expDefs[i][0]] = ctrlObj.ctrl;
        secExp.grid.appendChild(ctrlObj.wrap);
      }
      imcLabel = el("div", "rahc-imc", "IMC calculado: --");
      imcLabel.id = "rahc-imc-val";
      secExp.sec.appendChild(imcLabel);
      body.appendChild(secExp.sec);

      /* 6. Diagnósticos, Plan y Pronóstico */
      secPlan = buildSection("6. Diagnósticos, estudios, plan y pronóstico");
      var planDefs = [
        ["dx_estado", "Diagnósticos · estado", "select", [["no interrogado", "Pendiente"], ["positivo", "Registrado"], ["negado", "Sin hallazgos"], ["no aplica", "No aplica"]]],
        ["dx_texto", "Diagnóstico clínico", "text"],
        ["dx_cie10", "Código CIE-10 (opcional)", "text"],
        ["res_previos", "Resultados previos de estudios", "text"],
        ["plan_estado", "Plan · estado", "select", [["no interrogado", "Pendiente"], ["positivo", "Registrado"], ["negado", "Sin hallazgos"], ["no aplica", "No aplica"]]],
        ["plan_tx", "Plan terapéutico y estudios", "area", true],
        ["pron_vida", "Pronóstico para la vida y función", "text"]
      ];
      for (i = 0; i < planDefs.length; i++) {
        ctrlObj = mkField(planDefs[i][1], planDefs[i][2], {
          id: "rahc-" + planDefs[i][0],
          options: typeof planDefs[i][3] === "object" ? planDefs[i][3] : null,
          full: planDefs[i][3] === true
        });
        inputs[planDefs[i][0]] = ctrlObj.ctrl;
        secPlan.grid.appendChild(ctrlObj.wrap);
      }
      body.appendChild(secPlan.sec);

      delConfirm = el("div", "rahc-confirm");
      delConfirm.id = "ra-hc-del-confirm";
      delConfirm.appendChild(el("div", "", "¿Borrar la historia clínica guardada de este paciente en el dispositivo?"));
      var delActs = el("div", "rahc-confirm-acts");
      btnDelOk = el("button", "rahc-btn danger", "Confirmar borrado");
      btnDelOk.type = "button";
      btnDelOk.id = "btn-ra-hc-del-ok";
      btnDelCancel = el("button", "rahc-btn", "Cancelar");
      btnDelCancel.type = "button";
      btnDelCancel.id = "btn-ra-hc-del-cancel";
      delActs.appendChild(btnDelOk);
      delActs.appendChild(btnDelCancel);
      delConfirm.appendChild(delActs);

      ft = el("div", "rahc-ft");
      btnSave = el("button", "rahc-btn prim", "Guardar local");
      btnSave.type = "button";
      btnSave.id = "btn-ra-hc-save";
      btnToNota = el("button", "rahc-btn", cfg.toNoteLabel || "Enviar a Nota");
      btnToNota.type = "button";
      btnToNota.id = "btn-ra-hc-to-nota";
      btnPrint = el("button", "rahc-btn", "Imprimir / PDF");
      btnPrint.type = "button";
      btnPrint.id = "btn-ra-hc-print";
      btnDel = el("button", "rahc-btn danger", "Borrar");
      btnDel.type = "button";
      btnDel.id = "btn-ra-hc-del";
      ft.appendChild(btnSave);
      ft.appendChild(btnToNota);
      ft.appendChild(btnPrint);
      ft.appendChild(btnDel);

      var grab = el("div", "modal-grab rahc-grab");
      grab.setAttribute("aria-hidden", "true");
      modal.appendChild(grab);
      modal.appendChild(hd);
      modal.appendChild(body);
      modal.appendChild(delConfirm);
      modal.appendChild(ft);
      modalBg.appendChild(modal);
      document.body.appendChild(modalBg);

      function updateImcUi() {
        var imc = core.calcIMC(inputs.sv_peso.value, inputs.sv_talla.value);
        imcLabel.textContent = imc !== null ? "IMC calculado: " + imc + " kg/m²" : "IMC calculado: --";
      }
      inputs.sv_peso.addEventListener("input", updateImcUi);
      inputs.sv_talla.addEventListener("input", updateImcUi);

      function fillForm(doc) {
        var d = core.normalizar(doc || {});
        var ext = (d.extensiones && d.extensiones[appId]) || {};
        var i, f, dx0, al0;
        inputs.id_nombre.value = d.identificacion.nombre || d.identificacion.iniciales || "";
        inputs.id_edad.value = d.identificacion.edad && d.identificacion.edad.valor !== null ? String(d.identificacion.edad.valor) : "";
        inputs.id_sexo.value = d.identificacion.sexo || "";
        inputs.id_folio.value = d.identificacion.folio || "";
        inputs.id_interrogatorio.value = d.identificacion.interrogatorio || "directo";
        inputs.id_informante.value = d.identificacion.informante || "";

        for (i = 0; i < prof.campos.length; i++) {
          f = prof.campos[i];
          specInputs[f.k].value = str(ext[f.k]);
        }

        inputs.ahf_estado.value = d.ahf.estado || "no interrogado";
        inputs.ahf_texto.value = d.ahf.texto || "";
        inputs.apnp_estado.value = d.apnp.estado || "no interrogado";
        inputs.apnp_texto.value = d.apnp.texto || "";
        inputs.app_estado.value = d.app.estado || "no interrogado";
        inputs.app_texto.value = d.app.texto || "";
        inputs.aler_estado.value = d.app.alergias.estado || "no interrogado";
        al0 = d.app.alergias.items && d.app.alergias.items[0];
        inputs.aler_agente.value = al0 ? (al0.agente || "") : "";

        inputs.pad_estado.value = d.estadoSecciones.padecimientoActual || "no interrogado";
        inputs.pad_inicio.value = d.padecimientoActual.inicio || "";
        inputs.pad_texto.value = d.padecimientoActual.texto || "";

        inputs.exp_estado.value = d.estadoSecciones.exploracion || "no interrogado";
        inputs.sv_tas.value = d.exploracion.signos.taS !== null ? String(d.exploracion.signos.taS) : "";
        inputs.sv_tad.value = d.exploracion.signos.taD !== null ? String(d.exploracion.signos.taD) : "";
        inputs.sv_fc.value = d.exploracion.signos.fc !== null ? String(d.exploracion.signos.fc) : "";
        inputs.sv_fr.value = d.exploracion.signos.fr !== null ? String(d.exploracion.signos.fr) : "";
        inputs.sv_temp.value = d.exploracion.signos.temp_c !== null ? String(d.exploracion.signos.temp_c) : "";
        inputs.sv_spo2.value = d.exploracion.signos.spo2 !== null ? String(d.exploracion.signos.spo2) : "";
        inputs.sv_peso.value = d.exploracion.signos.peso_kg !== null ? String(d.exploracion.signos.peso_kg) : "";
        inputs.sv_talla.value = d.exploracion.signos.talla_cm !== null ? String(d.exploracion.signos.talla_cm) : "";
        inputs.exp_habitus.value = d.exploracion.habitus || "";

        inputs.dx_estado.value = d.estadoSecciones.diagnosticos || "no interrogado";
        dx0 = d.diagnosticos && d.diagnosticos[0];
        inputs.dx_texto.value = dx0 ? (dx0.texto || "") : "";
        inputs.dx_cie10.value = dx0 ? (dx0.cie10 || "") : "";
        inputs.res_previos.value = d.resultadosPrevios && d.resultadosPrevios[0] ? (d.resultadosPrevios[0].resultado || "") : "";
        inputs.plan_estado.value = d.estadoSecciones.plan || "no interrogado";
        inputs.plan_tx.value = d.plan.tratamiento || d.plan.texto || "";
        inputs.pron_vida.value = d.pronostico.vida || "";
        updateImcUi();
      }

      function readFormDoc() {
        var d = core.normalizar(currentDoc || core.nuevo({ app: appId, appVersion: cfg.appVersion || "", fichaId: currentBucket === "__default__" ? "" : currentBucket }));
        var specData = {}, i, f;
        d.origen = { app: appId, appVersion: cfg.appVersion || "", fichaId: currentBucket === "__default__" ? "" : currentBucket };
        d.identificacion.nombre = str(inputs.id_nombre.value);
        d.identificacion.edad = { valor: numOrNull(inputs.id_edad.value), unidad: "a" };
        d.identificacion.sexo = inputs.id_sexo.value;
        d.identificacion.folio = str(inputs.id_folio.value);
        d.identificacion.fecha = core.isoLocal(new Date().getTime()).slice(0, 10);
        d.identificacion.interrogatorio = inputs.id_interrogatorio.value || "directo";
        d.identificacion.informante = str(inputs.id_informante.value);

        d.ahf.estado = inputs.ahf_estado.value;
        d.ahf.texto = str(inputs.ahf_texto.value);
        d.apnp.estado = inputs.apnp_estado.value;
        d.apnp.texto = str(inputs.apnp_texto.value);
        d.app.estado = inputs.app_estado.value;
        d.app.texto = str(inputs.app_texto.value);
        d.app.alergias = {
          estado: inputs.aler_estado.value,
          items: str(inputs.aler_agente.value) ? [{ agente: str(inputs.aler_agente.value), reaccion: "", gravedad: "" }] : []
        };

        d.estadoSecciones.padecimientoActual = inputs.pad_estado.value;
        d.padecimientoActual.inicio = str(inputs.pad_inicio.value);
        d.padecimientoActual.texto = str(inputs.pad_texto.value);

        d.estadoSecciones.exploracion = inputs.exp_estado.value;
        d.exploracion.signos.taS = numOrNull(inputs.sv_tas.value);
        d.exploracion.signos.taD = numOrNull(inputs.sv_tad.value);
        d.exploracion.signos.fc = numOrNull(inputs.sv_fc.value);
        d.exploracion.signos.fr = numOrNull(inputs.sv_fr.value);
        d.exploracion.signos.temp_c = numOrNull(inputs.sv_temp.value);
        d.exploracion.signos.spo2 = numOrNull(inputs.sv_spo2.value);
        d.exploracion.signos.peso_kg = numOrNull(inputs.sv_peso.value);
        d.exploracion.signos.talla_cm = numOrNull(inputs.sv_talla.value);
        d.exploracion.signos.imc = core.calcIMC(inputs.sv_peso.value, inputs.sv_talla.value);
        d.exploracion.habitus = str(inputs.exp_habitus.value);

        d.estadoSecciones.diagnosticos = inputs.dx_estado.value;
        d.diagnosticos = str(inputs.dx_texto.value)
          ? [{ texto: str(inputs.dx_texto.value), cie10: str(inputs.dx_cie10.value), tipo: "principal", certeza: "" }]
          : [];
        d.resultadosPrevios = str(inputs.res_previos.value)
          ? [{ fecha: "", estudio: "Previos", resultado: str(inputs.res_previos.value) }]
          : [];
        d.estadoSecciones.resultadosPrevios = d.resultadosPrevios.length ? "positivo" : "no interrogado";
        d.estadoSecciones.plan = inputs.plan_estado.value;
        d.plan.tratamiento = str(inputs.plan_tx.value);
        d.pronostico.vida = str(inputs.pron_vida.value);
        d.estadoSecciones.pronostico = d.pronostico.vida ? "positivo" : "no interrogado";
        d.firma = core.firmaDesde(getMed());

        for (i = 0; i < prof.campos.length; i++) {
          f = prof.campos[i];
          specData[f.k] = specInputs[f.k].value;
        }
        return applySpecToDoc(d, appId, specData, core);
      }

      function open() {
        var px = getPx();
        var store = readStore(storageKey, core);
        var existing;
        currentBucket = bucketOfPx(px);
        existing = store[currentBucket];
        if (existing) {
          currentDoc = existing;
        } else {
          var pxNombre = px ? (px.nombre || px.ini || px.initials || "") : "";
          var pxEdad = px && px.edad !== undefined && px.edad !== "" && px.edad !== null
            ? numOrNull(px.edad)
            : (px && px.age !== undefined ? numOrNull(px.age) : null);
          var pxSexo = px ? (px.sexo || px.sex || (appId === "gyo" ? "F" : "")) : (appId === "gyo" ? "F" : "");
          var pxAlergias = px ? (px.alergias || px.allergies || "") : "";
          currentDoc = core.nuevo({
            app: appId,
            appVersion: cfg.appVersion || "",
            fichaId: currentBucket === "__default__" ? "" : currentBucket,
            nombre: pxNombre,
            edad: pxEdad,
            sexo: pxSexo,
            alergias: pxAlergias,
            diagnostico: px && px.dx ? px.dx : "",
            medico: getMed(),
            caducaMs: new Date().getTime() + readTtlHours() * 3600000
          });
        }
        fillForm(currentDoc);
        delConfirm.classList.remove("open");
        modalBg.classList.add("open");
      }

      function close() {
        delConfirm.classList.remove("open");
        modalBg.classList.remove("open");
      }

      function saveCurrent() {
        currentDoc = saveRecord(storageKey, currentBucket, readFormDoc(), core);
        refreshBadge();
        if (typeof cfg.onToast === "function") cfg.onToast("Historia clínica NOM-004 guardada localmente.");
        return currentDoc;
      }

      btnOpen.addEventListener("click", open);
      btnClose.addEventListener("click", close);
      modalBg.addEventListener("click", function (e) {
        if (e.target === modalBg) close();
      });
      btnSave.addEventListener("click", saveCurrent);
      btnToNota.addEventListener("click", function () {
        var doc = saveCurrent();
        var txt = buildTexto(doc, getMed(), appId, core);
        if (typeof cfg.onAppendToNota === "function") cfg.onAppendToNota(txt, doc);
        close();
      });
      btnPrint.addEventListener("click", function () {
        var doc = saveCurrent();
        var html = buildPrintHtml(doc, getMed(), appId, core);
        var sheet = document.getElementById("ra-hc-print-sheet");
        if (!sheet && document.body) {
          sheet = document.createElement("div");
          sheet.id = "ra-hc-print-sheet";
          sheet.setAttribute("aria-hidden", "true");
          document.body.appendChild(sheet);
        }
        if (sheet && document.body) {
          var cleaned = false;
          function cleanupPrint() {
            if (cleaned) return;
            cleaned = true;
            document.body.classList.remove("rahc-printing");
            if (typeof window.removeEventListener === "function") {
              window.removeEventListener("afterprint", cleanupPrint);
            }
          }
          sheet.innerHTML = html;
          document.body.classList.add("rahc-printing");
          if (typeof window.addEventListener === "function") {
            window.addEventListener("afterprint", cleanupPrint);
          }
          setTimeout(cleanupPrint, 600);
          try { window.print(); } catch (e) {}
          return;
        }
        if (typeof cfg.onToast === "function") cfg.onToast("Historia clínica lista en dispositivo.");
      });
      btnDel.addEventListener("click", function () {
        delConfirm.classList.add("open");
      });
      btnDelCancel.addEventListener("click", function () {
        delConfirm.classList.remove("open");
      });
      btnDelOk.addEventListener("click", function () {
        deleteRecord(storageKey, currentBucket, core);
        currentDoc = null;
        delConfirm.classList.remove("open");
        refreshBadge();
        close();
        if (typeof cfg.onToast === "function") cfg.onToast("Historia clínica local eliminada.");
      });

      refreshBadge();
      return {
        open: open,
        close: close,
        refreshBadge: refreshBadge,
        getCurrentDoc: function () { return currentDoc; },
        saveDoc: saveCurrent,
        purgeForPatient: function (fid) {
          deleteRecord(storageKey, fid || currentBucket, core);
          refreshBadge();
        }
      };
    }

    return {
      host: host,
      instance: buildUi()
    };
  }

  function mountApi(opts) {
    var built = mount(opts);
    return built ? built.instance : null;
  }

  function selfTest(core) {
    var c = core || root.RAHC;
    var st = getStorage();
    var testKey = "ra_v1_selftest_hc";
    var prev = st ? st.getItem(testKey) : null;
    var results = [];
    function check(name, fn) {
      var ok = false;
      try {
        ok = !!fn();
      } catch (e) {
        ok = false;
      }
      results.push({ name: name, pass: ok });
    }
    try {
      check("01. existen los 13 perfiles clínicos (Plantilla A, Tanda 2 y Tanda 3)", function () {
        return ["gyo", "pedi", "orl", "oftalmo", "radio", "psiq", "geri", "anest", "urg", "mi", "cx", "derma", "uci"].every(function (k) { return !!getProfile(k); });
      });
      check("02. gyo sincroniza doc.ago y extensiones.gyo con firma.metodo ninguna", function () {
        var d = applySpecToDoc(c.nuevo({ app: "gyo", sexo: "F" }), "gyo", { fum: "2026-10-01", g: "2", p: "1", sdg_fpp: "32.4 SDG" }, c);
        return c.validar(d).ok === true && d.ago.g === 2 && d.ago.fum === "2026-10-01" && d.extensiones.gyo.sdg_fpp === "32.4 SDG" && d.identificacion.extendida === null && d.firma.metodo === "ninguna";
      });
      check("03. pedi sincroniza apnp.inmunizaciones y extensiones.pedi", function () {
        var d = applySpecToDoc(c.nuevo({ app: "pedi" }), "pedi", { apgar: "8/9", peso_nac: "3100", vacunas: "BCG y Hepatitis B completas" }, c);
        return c.validar(d).ok === true && d.apnp.inmunizaciones === "BCG y Hepatitis B completas" && d.extensiones.pedi.apgar === "8/9";
      });
      check("04. orl llena cabeza/cuello si estaban vacios y conserva extensiones.orl", function () {
        var d = applySpecToDoc(c.nuevo({ app: "orl" }), "orl", { otoscopia: "Membrana timpanica abombada OD", cuello: "Sin adenomegalias" }, c);
        return c.validar(d).ok === true && d.exploracion.cabeza.indexOf("Otoscopia") !== -1 && d.exploracion.cuello === "Sin adenomegalias";
      });
      check("05. oftalmo resume agudeza/PIO en exploracion y guarda extensiones.oftalmo", function () {
        var d = applySpecToDoc(c.nuevo({ app: "oftalmo" }), "oftalmo", { av: "OD 20/40 OI 20/20", pio: "16/15 mmHg" }, c);
        return c.validar(d).ok === true && d.exploracion.cabeza.indexOf("20/40") !== -1 && d.extensiones.oftalmo.pio === "16/15 mmHg";
      });
      check("06. radio conserva modalidad e indicacion en extensiones.radio", function () {
        var d = applySpecToDoc(c.nuevo({ app: "radio" }), "radio", { modalidad: "TAC torax", contraste: "Yodado IV", tfg: "82" }, c);
        return c.validar(d).ok === true && d.extensiones.radio.modalidad === "TAC torax" && d.extensiones.radio.tfg === "82";
      });
      check("07. buildTexto inserta seccion clinica de especialidad antes de Firma", function () {
        var d = applySpecToDoc(c.nuevo({ app: "gyo", sexo: "F" }), "gyo", { fum: "2026-11-01", mpf: "DIU" }, c);
        var txt = buildTexto(d, { nombre: "Dra. Prueba" }, "gyo", c);
        return txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("DIU") !== -1 && txt.indexOf("Firma:") > txt.indexOf("SECCIÓN CLÍNICA");
      });
      check("08. buildPrintHtml escapa HTML peligroso (<script>) en especialidad", function () {
        var d = applySpecToDoc(c.nuevo({ app: "radio" }), "radio", { indicacion: "<script>alert(1)</script>Dolor" }, c);
        var html = buildPrintHtml(d, { nombre: "Dr. Radiologia" }, "radio", c);
        return html.indexOf("<script>") === -1 && html.indexOf("&lt;script&gt;") !== -1;
      });
      check("09. saveRecord, readStore y deleteRecord persisten bajo la clave indicada", function () {
        var d = applySpecToDoc(c.nuevo({ app: "orl" }), "orl", { otoscopia: "Normal" }, c);
        saveRecord(testKey, "px_test", d, c);
        var s1 = readStore(testKey, c);
        var ok1 = !!(s1.px_test && s1.px_test.extensiones && s1.px_test.extensiones.orl.otoscopia === "Normal");
        deleteRecord(testKey, "px_test", c);
        var s2 = readStore(testKey, c);
        return ok1 && !s2.px_test;
      });
      check("10. cleanSpecObject omite campos vacios", function () {
        var d = applySpecToDoc(c.nuevo({ app: "pedi" }), "pedi", { apgar: "9/9", notas: "   " }, c);
        return d.extensiones.pedi.apgar === "9/9" && d.extensiones.pedi.notas === undefined;
      });
    } finally {
      if (st) {
        if (prev === null) st.removeItem(testKey);
        else st.setItem(testKey, prev);
      }
    }
    return results;
  }

  var api = {
    version: VERSION,
    PROFILES: PROFILES,
    getProfile: getProfile,
    applySpecToDoc: applySpecToDoc,
    buildTexto: buildTexto,
    buildPrintHtml: buildPrintHtml,
    readStore: readStore,
    saveRecord: saveRecord,
    deleteRecord: deleteRecord,
    mount: mountApi,
    selfTest: selfTest
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    root.RAHCUi = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
