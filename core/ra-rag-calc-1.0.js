/* Resident Assist - nucleo compartido RARagCalc 1.0.0 (Fase 4: calculadoras deterministicas auditadas + bundle trazable sobre corpus aprobado)
   Regla clinica central: la IA cita fragmentos aprobados; el codigo deterministico calcula todas las cifras.
   Sintaxis ES5 estricta (var/function, sin flechas ni sintaxis ES6).
   Cero red, cero URLs externas, cero dialogos nativos, cero almacenamiento al cargar. */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";

  function num(val) {
    if (val === null || val === undefined || val === "") return NaN;
    var n = Number(String(val).replace(",", "."));
    return isFinite(n) ? n : NaN;
  }

  function roundTo(val, dec) {
    var factor = Math.pow(10, dec || 0);
    return Math.round(val * factor) / factor;
  }

  function redactPii(text) {
    var s = String(text == null ? "" : text);
    s = s.replace(/\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b/gi, "[CURP]");
    s = s.replace(/\b[A-Z&Ñ]{3,4}\d{6}[A-Z0-9]{3}\b/gi, "[RFC]");
    s = s.replace(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/gi, "[CORREO]");
    s = s.replace(/\b\d{11}\b/g, "[NSS]");
    s = s.replace(/(?:\+?52[\s-]?)?(?:\(?\d{2,3}\)?[\s.-]?\d{3,4}[\s.-]?\d{4})\b/g, "[TELEFONO]");
    return s;
  }

  var CALCULATORS = [
    {
      id: "imc",
      nombre: "Indice de masa corporal (IMC)",
      fuente: "OMS / NOM-008-SSA3-2017",
      campos: [
        { key: "pesoKg", label: "Peso (kg)", min: 1, max: 350, def: "72" },
        { key: "tallaCm", label: "Talla (cm)", min: 40, max: 250, def: "170" }
      ],
      run: function (p) {
        var peso = num(p.pesoKg);
        var tallaCm = num(p.tallaCm);
        var tallaM = tallaCm > 0 ? tallaCm / 100 : num(p.tallaM);
        if (!(peso > 0 && peso <= 350 && tallaM > 0.3 && tallaM <= 2.6)) {
          return { ok: false, error: "Peso (1-350 kg) y talla (40-250 cm) requeridos." };
        }
        var val = roundTo(peso / (tallaM * tallaM), 1);
        var cat = val < 18.5 ? "Bajo peso" : val < 25 ? "Normopeso" : val < 30 ? "Sobrepeso" : val < 35 ? "Obesidad grado I" : val < 40 ? "Obesidad grado II" : "Obesidad grado III";
        return {
          ok: true,
          id: "imc",
          titulo: "IMC",
          valor: val,
          unidad: "kg/m2",
          resumen: "IMC " + val + " kg/m2 (" + cat + ")",
          clasificacion: cat,
          alertas: [],
          fuente: "OMS / NOM-008-SSA3-2017"
        };
      }
    },
    {
      id: "pam",
      nombre: "Presion arterial media (PAM)",
      fuente: "Surviving Sepsis Campaign 2021 / ATLS",
      campos: [
        { key: "tas", label: "TAS (mmHg)", min: 30, max: 320, def: "110" },
        { key: "tad", label: "TAD (mmHg)", min: 15, max: 220, def: "70" }
      ],
      run: function (p) {
        var tas = num(p.tas);
        var tad = num(p.tad);
        if (!(tas > 0 && tad > 0 && tas >= tad && tas <= 320)) {
          return { ok: false, error: "TAS y TAD validas requeridas (TAS >= TAD)." };
        }
        var pam = Math.round((tas + 2 * tad) / 3);
        var alertas = pam < 65 ? ["PAM < 65 mmHg: hipoperfusion critica; valorar reanimacion y vasopresor."] : [];
        return {
          ok: true,
          id: "pam",
          titulo: "PAM",
          valor: pam,
          unidad: "mmHg",
          critica: pam < 65,
          resumen: "PAM " + pam + " mmHg",
          alertas: alertas,
          fuente: "Surviving Sepsis Campaign 2021 / ATLS"
        };
      }
    },
    {
      id: "anion_gap",
      nombre: "Brecha anionica (Anion Gap)",
      fuente: "Fisiologia acido-base / Figge-Jabor (correccion albumina)",
      campos: [
        { key: "na", label: "Sodio Na+ (mEq/L)", min: 90, max: 200, def: "138" },
        { key: "cl", label: "Cloro Cl- (mEq/L)", min: 50, max: 160, def: "102" },
        { key: "hco3", label: "Bicarbonato HCO3- (mEq/L)", min: 1, max: 60, def: "16" },
        { key: "albumina", label: "Albumina g/dL (opcional)", min: 0.5, max: 7, def: "4.0" }
      ],
      run: function (p) {
        var na = num(p.na), cl = num(p.cl), hco3 = num(p.hco3);
        var alb = p.albumina === "" || p.albumina === undefined ? 4.0 : num(p.albumina);
        if (!(na > 0 && cl > 0 && hco3 > 0 && isFinite(alb))) {
          return { ok: false, error: "Na+, Cl- y HCO3- requeridos." };
        }
        var ag = roundTo(na - (cl + hco3), 1);
        var agCorr = roundTo(ag + 2.5 * (4.0 - alb), 1);
        var alertas = agCorr > 12 ? ["Brecha anionica elevada (> 12 mEq/L): descartar CAD, lactato, uremia o toxicos."] : [];
        return {
          ok: true,
          id: "anion_gap",
          titulo: "Anion Gap",
          valor: ag,
          corregido: agCorr,
          unidad: "mEq/L",
          resumen: "AG " + ag + " mEq/L (corregido por albumina: " + agCorr + " mEq/L)",
          alertas: alertas,
          fuente: "Figge-Jabor / Principios acido-base"
        };
      }
    },
    {
      id: "osmolaridad",
      nombre: "Osmolaridad serica efectiva y calculada",
      fuente: "ADA Hyperglycemic Crises",
      campos: [
        { key: "na", label: "Sodio Na+ (mEq/L)", min: 90, max: 200, def: "135" },
        { key: "glucosaMgDl", label: "Glucosa (mg/dL)", min: 10, max: 2000, def: "540" },
        { key: "bunMgDl", label: "BUN (mg/dL, opcional)", min: 1, max: 250, def: "28" }
      ],
      run: function (p) {
        var na = num(p.na), glu = num(p.glucosaMgDl);
        var bun = p.bunMgDl === "" || p.bunMgDl === undefined ? 0 : num(p.bunMgDl);
        if (!(na > 0 && glu > 0 && isFinite(bun) && bun >= 0)) {
          return { ok: false, error: "Na+ y glucosa requeridos." };
        }
        var efectiva = roundTo(2 * na + glu / 18, 1);
        var total = roundTo(efectiva + bun / 2.8, 1);
        var alertas = efectiva >= 320 ? ["Osmolaridad efectiva >= 320 mOsm/kg: criterio compatible con EHH."] : [];
        return {
          ok: true,
          id: "osmolaridad",
          titulo: "Osmolaridad serica",
          valor: total,
          efectiva: efectiva,
          unidad: "mOsm/kg",
          resumen: "Efectiva " + efectiva + " mOsm/kg · Total " + total + " mOsm/kg",
          alertas: alertas,
          fuente: "ADA Hyperglycemic Crises"
        };
      }
    },
    {
      id: "ckd_epi_2021",
      nombre: "TFG estimada CKD-EPI 2021 (sin factor racial)",
      fuente: "Inker et al., NEJM 2021; KDIGO 2024",
      campos: [
        { key: "crMgDl", label: "Creatinina serica (mg/dL)", min: 0.2, max: 25, def: "1.1" },
        { key: "edad", label: "Edad (anios, >= 18)", min: 18, max: 115, def: "55" },
        { key: "sexo", label: "Sexo (M/F)", def: "M" }
      ],
      run: function (p) {
        var cr = num(p.crMgDl), edad = num(p.edad);
        var sx = String(p.sexo || "").trim().toUpperCase();
        if (!(cr > 0 && edad >= 18 && edad <= 120 && (sx === "M" || sx === "F"))) {
          return { ok: false, error: "Creatinina (>0), edad (>=18) y sexo (M/F) requeridos." };
        }
        var kappa = sx === "F" ? 0.7 : 0.9;
        var alpha = sx === "F" ? -0.241 : -0.302;
        var sexMult = sx === "F" ? 1.012 : 1.0;
        var ratio = cr / kappa;
        var tfg = Math.round(142 * Math.pow(Math.min(ratio, 1), alpha) * Math.pow(Math.max(ratio, 1), -1.200) * Math.pow(0.9938, edad) * sexMult);
        var estadio = tfg >= 90 ? "G1" : tfg >= 60 ? "G2" : tfg >= 45 ? "G3a" : tfg >= 30 ? "G3b" : tfg >= 15 ? "G4" : "G5";
        var alertas = [];
        if (tfg < 30) alertas.push("TFG < 30 mL/min/1.73m2: ajustar antibacterianos, evitar amoxiclav 875/125 y tope atorvastatina 20 mg/d.");
        else if (tfg < 60) alertas.push("TFG < 60 mL/min/1.73m2: tope rosuvastatina 10 mg/d (KDIGO 2013) y vigilar nefrotoxicos.");
        return {
          ok: true,
          id: "ckd_epi_2021",
          titulo: "CKD-EPI 2021",
          valor: tfg,
          estadioKdigo: estadio,
          unidad: "mL/min/1.73m2",
          resumen: "TFG " + tfg + " mL/min/1.73m2 (Estadio " + estadio + ")",
          alertas: alertas,
          fuente: "Inker et al., NEJM 2021; KDIGO 2024"
        };
      }
    },
    {
      id: "paracetamol_ped",
      nombre: "Paracetamol dosis y tope canonico",
      fuente: "AAP 2011; Recetario v1.30 / Pedi / ORL (Filas 9, 26, 114)",
      campos: [
        { key: "pesoKg", label: "Peso (kg)", min: 2, max: 180, def: "20" },
        { key: "edadAnios", label: "Edad (anios)", min: 0, max: 110, def: "6" }
      ],
      run: function (p) {
        var peso = num(p.pesoKg);
        var edad = p.edadAnios === "" || p.edadAnios === undefined ? 10 : num(p.edadAnios);
        var hep = !!p.hepatopatia;
        if (!(peso > 0 && peso <= 250 && edad >= 0)) {
          return { ok: false, error: "Peso (>0 kg) y edad validos requeridos." };
        }
        var porToma = Math.min(1000, Math.round(peso * 15));
        var topeDia;
        if (hep) {
          topeDia = 2000;
        } else if (edad < 18) {
          topeDia = Math.min(4000, Math.round(peso * 75));
        } else {
          topeDia = peso < 50 ? 2000 : 4000;
        }
        var alertas = [];
        if (hep || (edad >= 18 && peso < 50)) alertas.push("Tope reducido a 2,000 mg/dia por hepatopatia o adulto < 50 kg.");
        return {
          ok: true,
          id: "paracetamol_ped",
          titulo: "Paracetamol",
          porTomaMg: porToma,
          topeDiaMg: topeDia,
          unidad: "mg",
          resumen: "15 mg/kg/toma = " + porToma + " mg (max. 1,000 mg/toma) c/6-8 h; tope diario " + topeDia + " mg/dia",
          alertas: alertas,
          fuente: "docs/DOSIS-CANONICAS.md · Filas 9, 26 y 114"
        };
      }
    },
    {
      id: "amoxi_oma_ped",
      nombre: "Amoxicilina / Amoxiclav 14:1 en OMA pediatrica",
      fuente: "AAP 2013; Pedi v1.26 / ORL v1.17 / Recetario v1.30 (Filas 9b, 25, 114)",
      campos: [
        { key: "pesoKg", label: "Peso (kg)", min: 2, max: 180, def: "18" },
        { key: "edadAnios", label: "Edad (anios)", min: 0, max: 110, def: "5" }
      ],
      run: function (p) {
        var peso = num(p.pesoKg);
        var edad = p.edadAnios === "" || p.edadAnios === undefined ? 6 : num(p.edadAnios);
        if (!(peso > 0 && peso <= 250 && edad >= 0)) {
          return { ok: false, error: "Peso valido requerido." };
        }
        var topeDia = edad < 18 ? 4000 : 3000;
        var calcDia = Math.min(topeDia, Math.round(peso * 90));
        var porToma = Math.min(2000, Math.round(calcDia / 2));
        return {
          ok: true,
          id: "amoxi_oma_ped",
          titulo: "Amoxicilina / Amoxiclav 14:1 (OMA)",
          dosisDiaMg: calcDia,
          porTomaMg: porToma,
          topeTomaMg: 2000,
          topeDiaMg: topeDia,
          unidad: "mg",
          resumen: calcDia + " mg/dia (" + porToma + " mg c/12 h de amoxicilina; tope 2,000 mg/toma y " + topeDia + " mg/dia)",
          alertas: ["En TFG < 30 mL/min espaciar intervalo y evitar proporcion 875/125 mg."],
          fuente: "docs/DOSIS-CANONICAS.md · Filas 9b, 25 y 114"
        };
      }
    },
    {
      id: "adrenalina_anafilaxia",
      nombre: "Adrenalina IM en anafilaxia",
      fuente: "WAO 2020 (Fila 14)",
      campos: [
        { key: "pesoKg", label: "Peso (kg)", min: 2, max: 200, def: "22" },
        { key: "edadAnios", label: "Edad (anios)", min: 0, max: 110, def: "7" }
      ],
      run: function (p) {
        var peso = num(p.pesoKg);
        var edad = p.edadAnios === "" || p.edadAnios === undefined ? 25 : num(p.edadAnios);
        if (!(peso > 0 && peso <= 250 && edad >= 0)) {
          return { ok: false, error: "Peso y edad validos requeridos." };
        }
        var tope = edad < 12 ? 0.3 : 0.5;
        var dosis = roundTo(Math.min(tope, peso * 0.01), 2);
        return {
          ok: true,
          id: "adrenalina_anafilaxia",
          titulo: "Adrenalina IM (1 mg/mL · 1:1,000)",
          valorMg: dosis,
          volumenMl: dosis,
          topeMg: tope,
          unidad: "mg / mL",
          resumen: dosis + " mg (" + dosis + " mL de 1:1,000) IM muslo anterolateral (tope " + tope + " mg)",
          alertas: ["Via intramuscular inmediata; dosis repetible c/5-15 min segun respuesta."],
          fuente: "WAO 2020 · docs/DOSIS-CANONICAS.md Fila 14"
        };
      }
    },
    {
      id: "cad_potasio_gate",
      nombre: "Candado de potasio para insulina en CAD",
      fuente: "ADA Hyperglycemic Crises; ENARM/MI/Urg (Filas 36 y 37)",
      campos: [
        { key: "kMeqL", label: "Potasio serico K+ (mEq/L)", min: 0.5, max: 10, def: "3.1" }
      ],
      run: function (p) {
        var k = num(p.kMeqL);
        if (!(k >= 0.5 && k <= 10)) {
          return { ok: false, error: "Potasio serico (0.5-10 mEq/L) requerido." };
        }
        if (k < 3.5) {
          return {
            ok: true,
            id: "cad_potasio_gate",
            titulo: "Candado CAD K+",
            valor: k,
            allowed: false,
            allowInsulin: false,
            bloqueo: true,
            resumen: "BLOQUEO DE INSULINA (K+ " + k + " < 3.5 mEq/L): reponer KCl IV antes de iniciar insulina.",
            alertas: ["Candado critico: riesgo de arritmia mortal por hipokalemia grave."],
            fuente: "Filas 36 y 37 · docs/DOSIS-CANONICAS.md"
          };
        }
        if (k <= 5.2) {
          return {
            ok: true,
            id: "cad_potasio_gate",
            titulo: "Candado CAD K+",
            valor: k,
            allowed: true,
            allowInsulin: true,
            bloqueo: false,
            resumen: "K+ " + k + " mEq/L (3.5-5.2): iniciar insulina IV con reposicion paralela de potasio.",
            alertas: [],
            fuente: "Filas 36 y 37 · docs/DOSIS-CANONICAS.md"
          };
        }
        return {
          ok: true,
          id: "cad_potasio_gate",
          titulo: "Candado CAD K+",
          valor: k,
          allowed: true,
          allowInsulin: true,
          bloqueo: false,
          resumen: "K+ " + k + " mEq/L (> 5.2): iniciar insulina IV sin agregar K+ inicial; vigilar cada 2 h.",
          alertas: [],
          fuente: "Filas 36 y 37 · docs/DOSIS-CANONICAS.md"
        };
      }
    }
  ];

  function findCalculator(id) {
    var i;
    for (i = 0; i < CALCULATORS.length; i++) {
      if (CALCULATORS[i].id === id) return CALCULATORS[i];
    }
    return null;
  }

  function listCalculators() {
    return CALCULATORS.map(function (c) {
      return { id: c.id, nombre: c.nombre, fuente: c.fuente, campos: c.campos.slice() };
    });
  }

  function compute(id, params) {
    var calc = findCalculator(id);
    if (!calc) return { ok: false, error: "Calculadora desconocida: " + String(id || "") };
    return calc.run(params || {});
  }

  function buildGroundedPrompt(query, searchResult, calcResult) {
    var cleanQuery = redactPii(query);
    var hits = (searchResult && Array.isArray(searchResult.results)) ? searchResult.results : [];
    var abstained = !searchResult || !!searchResult.abstained || !hits.length;
    var citations = hits.map(function (h, idx) {
      return {
        index: idx + 1,
        documentId: h.documentId,
        title: h.title,
        section: h.section,
        citation: h.citation,
        approvedOn: h.approvedOn,
        sourcePath: h.sourcePath,
        sourcePointer: h.sourcePointer
      };
    });

    var lines = [];
    lines.push("SISTEMA DE APOYO CLINICO TRAZABLE (LA IA CITA; EL CODIGO DETERMINISTICO CALCULA):");
    lines.push("- Prohibido inventar fuentes o cifras fuera de las evidencias aprobadas listadas abajo.");
    if (calcResult && calcResult.ok) {
      lines.push("- Prohibido recalcular o modificar la cifra deterministica calculada por codigo.");
    }
    if (abstained) {
      lines.push("- ESTADO DE ABSTENCION: sin evidencia suficiente aprobada para esta consulta; responder explicitamente que no se encontro respaldo en el corpus aprobado.");
    }
    lines.push("");
    lines.push("CONSULTA ANONIMIZADA: " + cleanQuery);
    if (calcResult && calcResult.ok) {
      lines.push("");
      lines.push("CALCULO DETERMINISTICO VERIFICADO [" + calcResult.titulo + "]:");
      lines.push("Resultado: " + calcResult.resumen);
      lines.push("Fuente normativa: " + calcResult.fuente);
      if (calcResult.alertas && calcResult.alertas.length) {
        lines.push("Alertas clinicas: " + calcResult.alertas.join(" | "));
      }
    }
    lines.push("");
    lines.push("FRAGMENTOS DEL CORPUS APROBADO (" + hits.length + "):");
    hits.forEach(function (h, idx) {
      lines.push("[" + (idx + 1) + "] " + h.title + " (" + h.section + ") · " + h.citation + " · Aprobado " + h.approvedOn + " [" + h.sourcePointer + "]");
      lines.push("    " + String(h.snippet || "").slice(0, 320));
    });

    return {
      ok: true,
      abstained: abstained,
      cleanQuery: cleanQuery,
      calcResult: calcResult && calcResult.ok ? calcResult : null,
      citations: citations,
      prompt: lines.join("\n")
    };
  }

  function searchAndCompute(corpus, query, calcId, calcParams, options) {
    var searchRes = null;
    if (corpus && query && root && root.RARagSearch && typeof root.RARagSearch.search === "function") {
      searchRes = root.RARagSearch.search(corpus, redactPii(query), options || {});
    } else {
      searchRes = { ok: false, abstained: true, reason: "no-corpus", results: [] };
    }
    var calcRes = calcId ? compute(calcId, calcParams || {}) : null;
    var bundle = buildGroundedPrompt(query || "", searchRes, calcRes);
    bundle.search = searchRes;
    return bundle;
  }

  function selfTest() {
    var checks = [];
    var rPar = compute("paracetamol_ped", { pesoKg: 45, edadAnios: 14 });
    checks.push({ name: "01. paracetamol 45kg <18a topea en 3375 mg/dia", pass: rPar.ok && rPar.topeDiaMg === 3375 });
    var rAmox = compute("amoxi_oma_ped", { pesoKg: 50, edadAnios: 15 });
    checks.push({ name: "02. amoxi OMA 50kg topea 2000 mg/toma y 4000 mg/dia", pass: rAmox.ok && rAmox.porTomaMg === 2000 && rAmox.topeDiaMg === 4000 });
    var rAna = compute("adrenalina_anafilaxia", { pesoKg: 40, edadAnios: 10 });
    checks.push({ name: "03. adrenalina <12a topea en 0.3 mg", pass: rAna.ok && rAna.valorMg === 0.3 });
    var rCad = compute("cad_potasio_gate", { kMeqL: 3.1 });
    checks.push({ name: "04. candado CAD K<3.5 bloquea insulina", pass: rCad.ok && rCad.bloqueo === true && rCad.allowInsulin === false });
    var rCkd = compute("ckd_epi_2021", { crMgDl: 1.0, edad: 50, sexo: "F" });
    checks.push({ name: "05. CKD-EPI 2021 calcula TFG valida", pass: rCkd.ok && rCkd.valor >= 60 && rCkd.valor <= 90 });
    checks.push({ name: "06. redaccion basica PII en query", pass: /\[CURP\]/.test(redactPii("CURP ABCD010203HDFXYZ01")) });
    return checks;
  }

  var api = {
    version: VERSION,
    listCalculators: listCalculators,
    compute: compute,
    redactPii: redactPii,
    buildGroundedPrompt: buildGroundedPrompt,
    searchAndCompute: searchAndCompute,
    selfTest: selfTest
  };

  if (root) root.RARagCalc = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
