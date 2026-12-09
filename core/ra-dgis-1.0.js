/* Resident Assist - nucleo compartido RADGIS 1.0.0 (Fase 3: catalogos DGIS 100 % offline CIE-9-MC, CLUES y CNIS)
   Sintaxis ES5 estricta (var/function). Cero red, cero URLs fijas, cero escrituras en disco, cero HTML directo.
   Nota clinica: CNIS orientativo; verificar abasto institucional local y guias vigentes antes de prescribir. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";

  var STATES = {
    AS: "Aguascalientes",
    BC: "Baja California",
    BS: "Baja California Sur",
    CC: "Campeche",
    CL: "Coahuila",
    CM: "Colima",
    CS: "Chiapas",
    CH: "Chihuahua",
    DF: "Ciudad de Mexico",
    DG: "Durango",
    GT: "Guanajuato",
    GR: "Guerrero",
    HG: "Hidalgo",
    JC: "Jalisco",
    MC: "Estado de Mexico",
    MN: "Michoacan",
    MS: "Morelos",
    NT: "Nayarit",
    NL: "Nuevo Leon",
    OC: "Oaxaca",
    PL: "Puebla",
    QT: "Queretaro",
    QR: "Quintana Roo",
    SP: "San Luis Potosi",
    SL: "Sinaloa",
    SR: "Sonora",
    TC: "Tabasco",
    TS: "Tamaulipas",
    TL: "Tlaxcala",
    VZ: "Veracruz",
    YN: "Yucatan",
    ZS: "Zacatecas"
  };

  var INSTITUTIONS = {
    SSA: "Secretaria de Salud / Servicios Estatales",
    IMS: "IMSS Ordinario",
    IMB: "IMSS-Bienestar",
    ISS: "ISSSTE",
    PEM: "PEMEX",
    SED: "SEDENA",
    SEM: "SEMAR",
    DIF: "Sistema DIF",
    SMP: "Servicios Medicos Privados",
    CRO: "Cruz Roja Mexicana",
    UNI: "Universitarios / Enseñanza"
  };

  /* Subconjunto quirurgico y procedimental CIE-9-MC de alta frecuencia en las 15 especialidades */
  var CIE9_CATALOG = [
    ["01.31", "Incision de meninges cerebrales / drenaje subdural", "cx"],
    ["02.02", "Elevacion de fragmentos de fractura craneal", "tyo"],
    ["03.31", "Puncion lumbar diagnostica", "mi"],
    ["04.43", "Liberacion del tunel carpiano", "tyo"],
    ["13.41", "Facoemulsificacion y aspiracion de catarata", "oftalmo"],
    ["14.74", "Vitrectomia mecanica pars plana", "oftalmo"],
    ["18.4", "Sutura de laceracion del oido externo", "orl"],
    ["20.01", "Miringotomia con insercion de tubo de ventilacion", "orl"],
    ["21.88", "Septoplastia nasal", "orl"],
    ["28.2", "Amigdalectomia sin adenoidectomia", "orl"],
    ["28.3", "Amigdalectomia con adenoidectomia", "orl"],
    ["31.1", "Traqueostomia temporal", "uci"],
    ["33.24", "Broncoscopia cerrada con biopsia bronquial", "mi"],
    ["34.04", "Insercion de sonda toracica intercostal para drenaje", "urg"],
    ["34.91", "Toracocentesis", "mi"],
    ["37.22", "Cateterismo cardiaco izquierdo", "mi"],
    ["38.93", "Cateterismo venoso central", "uci"],
    ["38.97", "Colocacion de cateter venoso central guiado por ultrasonido", "uci"],
    ["39.95", "Hemodialisis", "mi"],
    ["43.11", "Gastrostomia percutanea endoscopica (PEG)", "cx"],
    ["44.13", "Endoscopia digestiva alta diagnostica", "mi"],
    ["45.23", "Colonoscopia", "cx"],
    ["47.01", "Apendicectomia laparoscopica", "cx"],
    ["47.09", "Otra apendicectomia abierta", "cx"],
    ["51.23", "Colecistectomia laparoscopica", "cx"],
    ["53.00", "Reparacion unilateral de hernia inguinal", "cx"],
    ["53.49", "Otra reparacion de hernia umbilical", "cx"],
    ["54.11", "Laparotomia exploradora", "cx"],
    ["54.91", "Drenaje abdominal percutaneo / paracentesis", "mi"],
    ["57.32", "Cistoscopia transuretral", "cx"],
    ["68.49", "Histerectomia abdominal total", "gyo"],
    ["69.09", "Legrado uterino instrumental / aspiracion manual endouterina", "gyo"],
    ["73.59", "Parto vaginal asistido manualmente", "gyo"],
    ["73.6", "Episiotomia y episiorrafia", "gyo"],
    ["74.1", "Cesarea segmentaria transperitoneal baja (Kerr)", "gyo"],
    ["75.69", "Reparacion de desgarro obstetrico perineal", "gyo"],
    ["77.49", "Biopsia osea", "tyo"],
    ["78.55", "Fijacion interna de femur sin reduccion de fractura", "tyo"],
    ["78.67", "Retiro de material de osteosintesis de tibia y perone", "tyo"],
    ["79.02", "Reduccion cerrada de fractura de radio y cubito sin fijacion", "tyo"],
    ["79.05", "Reduccion cerrada de fractura de femur sin fijacion", "tyo"],
    ["79.12", "Reduccion cerrada de fractura de radio y cubito con fijacion interna", "tyo"],
    ["79.15", "Reduccion cerrada de fractura de femur con fijacion interna", "tyo"],
    ["79.16", "Reduccion cerrada de fractura de tibia y perone con fijacion interna", "tyo"],
    ["79.31", "Reduccion abierta de fractura de humero con fijacion interna", "tyo"],
    ["79.32", "Reduccion abierta de fractura de radio y cubito con fijacion interna", "tyo"],
    ["79.35", "Reduccion abierta de fractura de femur con fijacion interna", "tyo"],
    ["79.36", "Reduccion abierta de fractura de tibia y perone con fijacion interna", "tyo"],
    ["79.66", "Desbridamiento de sitio de fractura expuesta de tibia y perone", "tyo"],
    ["79.85", "Reduccion abierta de luxacion de cadera", "tyo"],
    ["80.26", "Artroscopia diagnostica de rodilla", "tyo"],
    ["80.6", "Meniscectomia artroscopica de rodilla", "tyo"],
    ["81.45", "Reparacion de ligamento cruzado anterior", "tyo"],
    ["81.51", "Reemplazo total de cadera", "tyo"],
    ["81.54", "Reemplazo total de rodilla", "tyo"],
    ["81.80", "Reemplazo total de hombro", "tyo"],
    ["81.91", "Artrocentesis diagnostica o terapeutica", "tyo"],
    ["83.14", "Fasciotomia descompresiva", "tyo"],
    ["84.15", "Amputacion por debajo de la rodilla (transtibial)", "tyo"],
    ["86.04", "Incision y drenaje de absceso cutaneo y tejido subcutaneo", "derma"],
    ["86.11", "Biopsia de piel y tejido celular subcutaneo", "derma"],
    ["86.22", "Desbridamiento excisional de herida, infeccion o quemadura", "cx"],
    ["86.3", "Escision local o destruccion de lesion cutanea", "derma"],
    ["86.59", "Sutura de piel y tejido subcutaneo de otros sitios", "urg"],
    ["87.03", "Tomografia axial computarizada de cabeza (TAC craneal)", "radio"],
    ["87.41", "Tomografia computarizada de torax", "radio"],
    ["87.44", "Radiografia de torax de rutina", "radio"],
    ["88.01", "Tomografia computarizada de abdomen", "radio"],
    ["88.71", "Ultrasonido diagnostico de cabeza y cuello", "radio"],
    ["88.72", "Ecocardiograma transtoracico diagnostico", "mi"],
    ["88.76", "Ultrasonido diagnostico de abdomen y retroperitoneo", "radio"],
    ["88.78", "Ultrasonido diagnostico de utero gravido (obstetrico)", "gyo"],
    ["88.91", "Resonancia magnetica de cerebro y tallo encefalico", "radio"],
    ["88.94", "Resonancia magnetica musculoesqueletica", "tyo"],
    ["89.52", "Electrocardiograma (ECG de 12 derivaciones)", "urg"],
    ["93.53", "Aplicacion de aparato de yeso / ferula inmovilizadora", "tyo"],
    ["93.90", "Ventilacion mecanica no invasiva (CPAP/BiPAP)", "uci"],
    ["94.01", "Administracion de prueba de inteligencia / evaluacion psiquiatrica", "psiq"],
    ["94.12", "Evaluacion geriatrica integral y estado mental", "geri"],
    ["96.04", "Intubacion endotraqueal", "anest"],
    ["96.71", "Ventilacion mecanica invasiva continua menor de 96 horas", "uci"],
    ["96.72", "Ventilacion mecanica invasiva continua 96 horas o mas", "uci"],
    ["99.04", "Transfusion de concentrado eritrocitario", "mi"],
    ["99.15", "Administracion parenteral de nutricion", "uci"],
    ["99.21", "Inyeccion de antibiotico", "mg"],
    ["99.60", "Reanimacion cardiopulmonar basica / avanzada", "urg"],
    ["99.62", "Otra cardioversion electrica / desfibrilacion", "urg"]
  ];

  /* Subconjunto orientativo del Compendio Nacional de Insumos para la Salud (CNIS) */
  var CNIS_CATALOG = [
    ["010.000.0104.00", "Paracetamol", "Tableta 500 mg", "Analgesico / antipiretico"],
    ["010.000.0106.00", "Paracetamol", "Solucion oral 100 mg/mL", "Pediatria"],
    ["010.000.3407.00", "Naproxeno", "Tableta 250 mg", "AINE"],
    ["010.000.3417.00", "Diclofenaco", "Solucion inyectable 75 mg/3 mL", "Analgesia aguda"],
    ["010.000.3422.00", "Ketorolaco trometamina", "Solucion inyectable 30 mg/mL", "Max. 5 dias"],
    ["010.000.4026.00", "Tramadol", "Solucion inyectable 100 mg/2 mL", "Grupo II / control"],
    ["010.000.2128.00", "Amoxicilina", "Capsula 500 mg", "Betalactamico"],
    ["010.000.2230.00", "Amoxicilina / Acido clavulanico", "Tableta 500/125 mg", "Infecciones respiratorias / OMA"],
    ["010.000.1937.00", "Ceftriaxona", "Solucion inyectable 1 g", "Cefalosporina 3a gen"],
    ["010.000.1972.00", "Ciprofloxacino", "Tableta 250 mg / 500 mg", "Fluoroquinolona"],
    ["010.000.1969.00", "Azitromicina", "Tableta 500 mg", "Macrolido"],
    ["010.000.1911.00", "Trimetoprima / Sulfametoxazol", "Tableta 80/400 mg", "Antimicrobiano"],
    ["010.000.1308.00", "Metronidazol", "Tableta 500 mg", "Anaerobios / protozoos"],
    ["010.000.0574.00", "Captopril", "Tableta 25 mg", "IECA"],
    ["010.000.2501.00", "Enalapril", "Tableta 10 mg", "IECA"],
    ["010.000.2520.00", "Losartan", "Tableta 50 mg", "ARA-II"],
    ["010.000.2111.00", "Amlodipino", "Tableta 5 mg", "Calcioantagonista"],
    ["010.000.0569.00", "Nifedipino", "Comprimido liberacion prolongada 30 mg", "HTA / embarazo alternativa"],
    ["010.000.2301.00", "Hidroclorotiazida", "Tableta 25 mg", "Tiazida"],
    ["010.000.2307.00", "Furosemida", "Tableta 40 mg / Amp. 20 mg", "Diuretico de asa"],
    ["010.000.5105.00", "Atorvastatina", "Tableta 20 mg", "Estatina"],
    ["010.000.4024.00", "Acido acetilsalicilico", "Tableta 100 mg", "Antiagregante / preeclampsia"],
    ["010.000.4242.00", "Enoxaparina sodica", "Solucion inyectable 40 mg/0.4 mL", "HBPM tromboprofilaxis"],
    ["010.000.5165.00", "Metformina", "Tableta 850 mg", "Antidiabetico"],
    ["010.000.4158.00", "Insulina glargina", "Solucion inyectable 100 UI/mL", "Insulina basal"],
    ["010.000.4150.00", "Insulina humana accion rapida", "Solucion inyectable 100 UI/mL", "Urgencias / CAD"],
    ["010.000.5186.00", "Omeprazol", "Capsula 20 mg / Amp. 40 mg", "IBP"],
    ["010.000.0429.00", "Salbutamol", "Aerosol 100 mcg/dosis", "Broncodilatador SABA"],
    ["010.000.0432.00", "Budesonida / Formoterol", "Polvo inhalacion 160/4.5 mcg", "Asma / EPOC"],
    ["010.000.0472.00", "Prednisona", "Tableta 5 mg / 50 mg", "Corticoide sistemico"],
    ["010.000.4241.00", "Dexametasona", "Solucion inyectable 8 mg/2 mL", "Corticoide IV/IM"],
    ["010.000.0611.00", "Epinefrina (Adrenalina)", "Solucion inyectable 1 mg/mL", "Anafilaxia / RCP"],
    ["010.000.3623.00", "Solucion NaCl 0.9 %", "Solucion inyectable 1,000 mL", "Cristaloide"],
    ["010.000.3614.00", "Solucion Hartmann (Ringer lactato)", "Solucion inyectable 1,000 mL", "Cristaloide balanceado"],
    ["010.000.4376.00", "Oxitocina", "Solucion inyectable 5 UI/mL", "Atonia / HPP"],
    ["010.000.1591.00", "Acido folico", "Tableta 4 mg / 0.4 mg", "Control prenatal"]
  ];

  function fold(s) {
    return String(s || "").toLowerCase()
      .replace(/[áàä]/g, "a")
      .replace(/[éèë]/g, "e")
      .replace(/[íìï]/g, "i")
      .replace(/[óòö]/g, "o")
      .replace(/[úùü]/g, "u")
      .replace(/ñ/g, "n");
  }

  function searchCie9(query, specialty, limit) {
    var q = fold(query || "").trim();
    var sp = fold(specialty || "").trim();
    var maxN = Number(limit) || 25;
    var out = [];
    var i, row, hay;
    for (i = 0; i < CIE9_CATALOG.length; i++) {
      row = CIE9_CATALOG[i];
      if (sp && row[2] !== sp) continue;
      if (q) {
        hay = fold(row[0] + " " + row[1] + " " + row[2]);
        if (hay.indexOf(q) === -1) continue;
      }
      out.push({ codigo: row[0], descripcion: row[1], especialidad: row[2] });
      if (out.length >= maxN) break;
    }
    return out;
  }

  function getCie9ByCode(code) {
    var target = String(code || "").trim();
    var i;
    for (i = 0; i < CIE9_CATALOG.length; i++) {
      if (CIE9_CATALOG[i][0] === target) {
        return { codigo: CIE9_CATALOG[i][0], descripcion: CIE9_CATALOG[i][1], especialidad: CIE9_CATALOG[i][2] };
      }
    }
    return null;
  }

  function parseClues(rawCode) {
    var s = String(rawCode || "").trim().toUpperCase();
    var m = s.match(/^([A-Z]{2})([A-Z]{3})(\d{5})(\d)$/);
    if (!m) {
      return { valid: false, clues: s, error: "Formato CLUES invalido: requiere 2 letras entidad + 3 letras institucion + 6 digitos (ej. GTSSA000011)." };
    }
    var entCode = m[1];
    var instCode = m[2];
    var entName = STATES[entCode] || "";
    var instName = INSTITUTIONS[instCode] || "";
    if (!entName) {
      return { valid: false, clues: s, error: "Codigo de entidad federativa desconocido en CLUES: " + entCode };
    }
    if (!instName) {
      return { valid: false, clues: s, error: "Codigo de institucion desconocido en CLUES: " + instCode };
    }
    return {
      valid: true,
      clues: s,
      entidadCodigo: entCode,
      entidadNombre: entName,
      institucionCodigo: instCode,
      institucionNombre: instName,
      consecutivo: m[3],
      digitoVerificador: m[4]
    };
  }

  function isValidClues(rawCode) {
    return parseClues(rawCode).valid === true;
  }

  function isValidCnisCode(code) {
    return /^\d{3}\.\d{3}\.\d{4}\.\d{2}$/.test(String(code || "").trim());
  }

  function searchCnis(query, limit) {
    var q = fold(query || "").trim();
    var maxN = Number(limit) || 25;
    var out = [];
    var i, row, hay;
    for (i = 0; i < CNIS_CATALOG.length; i++) {
      row = CNIS_CATALOG[i];
      if (q) {
        hay = fold(row[0] + " " + row[1] + " " + row[2] + " " + row[3]);
        if (hay.indexOf(q) === -1) continue;
      }
      out.push({
        clave: row[0],
        principioActivo: row[1],
        presentacion: row[2],
        grupo: row[3],
        aviso: "Verificar vigencia CSG y abasto institucional"
      });
      if (out.length >= maxN) break;
    }
    return out;
  }

  function selfTest() {
    var checks = [];
    function check(n, c) { checks.push({ name: n, pass: !!c }); }
    check("01. version 1.0.0 y catalogos cargados", VERSION === "1.0.0" && CIE9_CATALOG.length >= 80 && CNIS_CATALOG.length >= 30);
    var c9 = searchCie9("apendicectomia", "", 10);
    check("02. CIE-9-MC encuentra apendicectomia laparoscopica (47.01)", c9.some(function (x) { return x.codigo === "47.01"; }));
    var clOk = parseClues("GTSSA001234");
    var clBad = parseClues("XXZZZ999999");
    check("03. CLUES valida entidad GT (Guanajuato) + institucion SSA y rechaza invalidos", clOk.valid && clOk.entidadNombre === "Guanajuato" && !clBad.valid);
    var cn = searchCnis("paracetamol", 10);
    check("04. CNIS busca Paracetamol 010.000.0104.00 y valida formato", isValidCnisCode("010.000.0104.00") && cn.some(function (x) { return x.clave === "010.000.0104.00"; }));
    return checks;
  }

  var api = {
    version: VERSION,
    STATES: STATES,
    INSTITUTIONS: INSTITUTIONS,
    CIE9_COUNT: CIE9_CATALOG.length,
    CNIS_COUNT: CNIS_CATALOG.length,
    searchCie9: searchCie9,
    getCie9ByCode: getCie9ByCode,
    parseClues: parseClues,
    isValidClues: isValidClues,
    isValidCnisCode: isValidCnisCode,
    searchCnis: searchCnis,
    selfTest: selfTest
  };

  if (root) root.RADGIS = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
