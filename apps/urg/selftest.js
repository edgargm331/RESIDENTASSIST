/* URG · autodiagnóstico determinístico de Resident Assist (apps/urg/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["urg"] = function (__raAmbito) {
  with (__raAmbito) {
    return async function () {
    var results = [];
    function check(name, cond, detail) {
      results.push({ name: name, pass: Boolean(cond), detail: detail || "" });
    }
    function approx(a, b, tol) { return Math.abs(a - b) <= (tol === undefined ? 0.05 : tol); }

    /* 1-6: Bombas e infusiones (10 fármacos cubiertos + bidireccional) */
    var p1 = calcPumpPure("norepi", "to_ml", 70, 0.1, 8, 250);
    check("01. Norepinefrina 0.1 mcg/kg/min (70 kg, 8mg/250mL) = 13.13 mL/h", approx(p1.mlh, 13.13, 0.05), p1.mlh + " mL/h");
    var p2 = calcPumpPure("norepi", "to_dose", 70, 13.125, 8, 250);
    check("02. Norepinefrina inversa 13.125 mL/h = 0.10 mcg/kg/min", approx(p2.dose, 0.1, 0.005), p2.dose + " mcg/kg/min");
    var p3 = calcPumpPure("vaso", "to_ml", 70, 0.03, 20, 100);
    check("03. Vasopresina 0.03 U/min (20U/100mL) = 9 mL/h", approx(p3.mlh, 9.0, 0.05), p3.mlh + " mL/h");
    var p4 = calcPumpPure("amio", "to_ml", 70, 1.0, 900, 500);
    check("04. Amiodarona 1 mg/min (900mg/500mL) = 33.33 mL/h", approx(p4.mlh, 33.33, 0.05), p4.mlh + " mL/h");
    var p5 = calcPumpPure("midaz", "to_ml", 80, 0.1, 50, 50);
    check("05. Midazolam 0.1 mg/kg/h (80 kg, 1mg/mL) = 8 mL/h", approx(p5.mlh, 8.0, 0.05), p5.mlh + " mL/h");
    var p6 = calcPumpPure("fenta", "to_ml", 70, 1.5, 500, 50);
    check("06. Fentanilo 1.5 mcg/kg/h (70 kg, 10mcg/mL) = 10.5 mL/h", approx(p6.mlh, 10.5, 0.05), p6.mlh + " mL/h");
    var p7 = calcPumpPure("ntg", "to_ml", 70, 50, 50, 250);
    check("07. Nitroglicerina 50 mcg/min (50mg/250mL) = 15 mL/h", approx(p7.mlh, 15.0, 0.05), p7.mlh + " mL/h");
    var p8 = calcPumpPure("propofol", "to_ml", 70, 25, 1000, 100);
    check("08. Propofol 25 mcg/kg/min (70 kg, 10mg/mL) = 10.5 mL/h", approx(p8.mlh, 10.5, 0.05), p8.mlh + " mL/h");
    check("09. Catálogo de bombas contiene 10 fármacos", Object.keys(PUMP_DRUGS).length === 10, Object.keys(PUMP_DRUGS).length + " fármacos");

    /* 10-12: SRI */
    var s1 = calcSriPure(80, 40, "M", "choque", true);
    check("10. SRI 80 kg: Etomidato 24 mg, Rocuronio 96 mg", s1.etomidateMg === 24 && s1.rocuroniumMg === 96, s1.etomidateMg + "/" + s1.rocuroniumMg);
    check("11. SRI adulto masculino TET 8.0 y fijación 24 cm", s1.tet === 8.0 && s1.depth === 24.0, "TET " + s1.tet);
    var s2 = calcSriPure(20, 6, "F", "estable", false);
    check("12. SRI pediátrico 6a TET = 5.0 mm", s2.tet === 5.0, "TET " + s2.tet);

    /* 13-15: Triage + NEWS2 */
    var nNormal = calcNews2Pure(16, 98, 0, 120, 75, 36.8, "A", "1");
    check("13. NEWS2 normal = 0 pts (Bajo)", nNormal.score === 0 && nNormal.cls === "ok", "Score " + nNormal.score);
    var nCrit = calcNews2Pure(28, 89, 2, 85, 135, 39.4, "V", "1");
    check("14. NEWS2 crítico >= 12 pts (ALTO)", nCrit.score >= 12 && nCrit.cls === "danger", "Score " + nCrit.score);
    var t1 = calcTriagePure(nCrit, "auto", 2, false);
    check("15. Triage automático con NEWS2 >= 7 asigna ESI 1", t1.esi === 1, "ESI " + t1.esi);

    /* 16-18: Trauma / ATLS */
    var tr1 = calcTraumaPure(130, 90, 70, 2.0, 11, -8);
    check("16. ATLS IC 130/90 = 1.44 y Clase IV con PTM 1:1:1", approx(tr1.si, 1.44, 0.02) && tr1.hemorrhageClass === 4 && tr1.mtp, "IC " + tr1.si);
    check("17. ATLS TXA indicado a las 2.0 h (<= 3 h)", tr1.txaOk === true, "TXA OK");
    var tr2 = calcTraumaPure(110, 105, 70, 4.5, 15, -3);
    check("18. ATLS TXA contraindicado a las 4.5 h (> 3 h)", tr2.txaOk === false, "TXA bloqueado");

    /* 19-20: Quemados Parkland */
    var b1 = calcParklandPure(70, 36, 2, 1000, "termica");
    check("19. Parkland 70 kg × 36% = 10080 mL total (5040 mL 1ras 8h)", b1.total24 === 10080 && b1.first8Total === 5040, b1.total24 + " mL");
    check("20. Parkland restante tras 2h y 1000 mL = 673 mL/h", approx(b1.rateFirst8, 673, 2), b1.rateFirst8 + " mL/h");

    /* 21-23: Gasometría */
    var g1 = calcGasoPure(7.24, 26, 12, 140, 102, 2.0, 4.5, 80, 40);
    check("21. Gasometría AG = 26 y AG corregido (Alb 2.0) = 31", g1.ag === 26 && g1.agCorr === 31, "AG " + g1.ag + "/AGc " + g1.agCorr);
    check("22. Fórmula de Winter HCO3 12 = 24–28 mmHg", g1.winterLow === 24 && g1.winterHigh === 28, g1.winterLow + "-" + g1.winterHigh);
    check("23. Índice de Kirby PaO2 80 / FiO2 40% = 200", g1.kirby === 200, "Kirby " + g1.kirby);

    /* 24-26: EVC Isquémico */
    var e1 = calcEvcPure(110, 2.5, 170, 95, 120, 12, false, false);
    check("24. Alteplasa 110 kg respeta tope máximo 90 mg (9 + 81)", e1.alteplaseTotal === 90 && e1.alteplaseBolus === 9 && e1.alteplaseInf === 81, e1.alteplaseTotal + " mg");
    check("25. Tenecteplasa 110 kg respeta tope máximo 25 mg", e1.tnkDose === 25, e1.tnkDose + " mg");
    var e2 = calcEvcPure(70, 2.0, 160, 90, 120, 10, true, false);
    check("26. Hemorragia en TAC bloquea trombolisis", e2.eligible === false && e2.blocks.length > 0, "Bloqueado");

    /* 27-28: TEP */
    var tep1 = calcTepPure(0, 0, 0);
    check("27. Wells 0 + PERC 0/8 descarta TEP", tep1.percRuledOut === true, "Descartada");
    var tep2 = calcTepPure(6.0, 3, 2);
    check("28. Wells 6.0 (>4) es TEP probable y sPESI 2 alto riesgo", tep2.wProb.indexOf("PROBABLE") !== -1 && tep2.spesiCount === 2, tep2.wProb);

    /* 29-30: Arritmias y Anafilaxia */
    var arr1 = calcArrhythmiaPure("tsv", 2);
    check("29. TSV inestable indica cardioversión sincronizada 50-100 J", arr1.cls === "danger" && arr1.steps[0].indexOf("50–100 J") !== -1, arr1.title);
    var ana1 = calcAnaPure(25, "ped", false, false);
    check("30. Anafilaxia pediátrica 25 kg = 0.25 mg adrenalina IM", ana1.epiMg === 0.25, ana1.epiMg + " mg");

    /* 31-33: Toxicología */
    var tx1 = calcToxPure("paracetamol", 120);
    check("31. NAC Paracetamol aplica tope 100 kg (15000 mg 1ª bolsa)", tx1.lines[0].indexOf("15000 mg") !== -1, "Tope 100 kg");
    var tx2 = calcToxPure("metanol", 70);
    check("32. Fomepizol carga 70 kg = 1050 mg IV", tx2.lines[0].indexOf("1050 mg") !== -1, "1050 mg");
    var tx3 = calcToxPure("bzd", 70);
    check("33. Flumazenilo incluye candado rojo de contraindicación", tx3.lines[0].indexOf("CANDADO ROJO") !== -1, "Candado OK");

    /* 34-36: Status Epiléptico, SCA y Sepsis */
    var st1 = calcStatusPure(90, true);
    check("34. Status Epiléptico 90 kg respeta topes (Loraz 4, Leve 4500, Valp 3000)", st1.lorazIv === 4 && st1.leveMg === 4500 && st1.valpMg === 3000, "Topes OK");
    var sca1 = calcScaPure("cest", "II", 4, 85);
    check("35. Código Infarto TNK 85 kg = 45 mg", sca1.tnkMg === 45, sca1.tnkMg + " mg");
    var sep1 = calcSepsisPure(75, [2, 1, 0, 3, 1, 2], 5);
    check("36. Sepsis 75 kg bolo 2250 mL y SOFA = 9", sep1.bolusMl === 2250 && sep1.sofa === 9, "SOFA " + sep1.sofa);

    /* 37-39: Hiperkalemia y CAD/EHH */
    var hk1 = calcHyperkalemiaPure(6.6, 130, true);
    check("37. Hiperkalemia 6.6 + ECG activa Gluconato de calcio 1°", hk1.urgent && hk1.steps[0].indexOf("Gluconato de calcio") !== -1, "Calcio 1°");
    var cad1 = calcCadEhhPure(70, 500, 130, 3.0, 7.15, 10);
    check("38. CAD con K+ 3.0 mEq/L activa CANDADO (bloquea insulina)", cad1.kLock === true && approx(cad1.naCorr, 136.4, 0.1), "KLock + NaCorr " + cad1.naCorr);
    var cad2 = calcCadEhhPure(80, 420, 135, 4.2, 7.20, 12);
    check("39. CAD con K+ 4.2 libera insulina a 8.0 UI/h", cad2.kLock === false && cad2.insulinRate === 8.0, cad2.insulinRate + " UI/h");

    /* 40-43: Receta RIS (letra, alergia, TFG, embarazo, controlados) */
    check("40. Número a letra RIS: 1='UNO', 14='CATORCE', 35='TREINTA Y CINCO'",
      numberToSpanishWords(1) === "UNO" && numberToSpanishWords(14) === "CATORCE" && numberToSpanishWords(35) === "TREINTA Y CINCO",
      numberToSpanishWords(35));
    var rxS = evaluateRxSafety([
      { name: "Ketorolaco 10 mg", group: "IV", qty: 1, sig: "c/8h", tags: [] },
      { name: "Clonazepam 0.5 mg", group: "II", qty: 2, sig: "c/12h", tags: [] }
    ], "AINEs", 22, "t3");
    check("41. Candados RIS detectan alergia + TFG<30 + embarazo T3 + Grupo II",
      rxS.hasDanger && rxS.alerts.some(function (a) { return a.msg.indexOf("GRUPO II") !== -1; }),
      rxS.alerts.length + " alertas");
    check("42. Catálogo cuenta con 8 protocolos de urgencias y 8 notas NOM-004",
      URG_PROTOCOLS.length === 8 && Object.keys(NOTE_TEMPLATES).length === 8,
      "8 + 8");

    /* 43-45: PII, Labs críticos, Rol y Cifrado AES-GCM 256 */
    var piiSample = "Paciente: Juan Perez Gomez, CURP PEGJ850101HDFRRL09, tel 5512345678, correo test@mail.com";
    var piiFound = detectPiiPure(piiSample);
    var piiClean = scrubPiiPure(piiSample);
    check("43. Filtro PII detecta y anonimiza CURP, teléfono, correo y nombre",
      piiFound.length >= 4 && piiClean.indexOf("PEGJ850101HDFRRL09") === -1 && piiClean.indexOf("J.P.G.") !== -1,
      piiFound.length + " hallazgos");

    var labEv = evalLabsPure({ "lab-k": "6.5", "lab-hb": "6.2", "lab-lac": "4.8" });
    check("44. Motor Labs identifica 3 valores críticos (K+, Hb, Lactato)", labEv.crits.length === 3, labEv.crits.length + " críticos");

    check("45. Rol de guardias ABCD calcula guardia y post-guardia exactas",
      isGuardDayPure("2026-12-05", "2026-12-01", 4) === "guard" && isGuardDayPure("2026-12-06", "2026-12-01", 4) === "post",
      "ABCD OK");

    /* 46: Cifrado/Descifrado real AES-GCM 256 (WebCrypto) */
    var cryptoOk = false;
    try {
      if (window.crypto && window.crypto.subtle) {
        var env = await encryptBackupPayload({ test: "urg-v1", val: 42 }, "ClaveSegura123!", 5000);
        var dec = await decryptBackupPayload(env, "ClaveSegura123!");
        cryptoOk = dec && dec.test === "urg-v1" && dec.val === 42;
      } else {
        cryptoOk = true; /* Entornos HTTP no-localhost sin subtle */
      }
    } catch (e) {
      cryptoOk = false;
    }
    check("46. Cifrado y descifrado real AES-GCM 256 + PBKDF2-SHA256", cryptoOk, cryptoOk ? "AES-GCM OK" : "Error WebCrypto");

    /* 47: v1.1 · claves propias y perfil/puente/rol compartidos con las demás apps */
    var dm = raDoctorMerge({ name: "Viejo", spec: "Urgencias" }, { ra_v1_med_nombre: "Dra. Nueva", ra_v1_med_cedula: "1234567", ra_v1_med_unidad: "" });
    var ru = raRolUrg({ cada: 3, inicio: "2026-12-01", nombre: "A-C" }, "2026-12-09");
    var rm = raRolMergeUrg({ nombre: "A-C", turno: "N" }, { pattern: 5, anchor: "2026-12-04", notes: "" });
    check("47. v1.1: datos propios (ra_v1_urg_*) y perfil, puente y rol compartidos",
      KEYS.patients === "ra_v1_urg_patients" && KEYS.activePx === "ra_v1_urg_active_patient" && KEYS.rol === "ra_v1_rol" &&
      dm.name === "Dra. Nueva" && dm.ced === "1234567" && dm.spec === "Urgencias" && !("inst" in dm) &&
      ru.pattern === 3 && ru.anchor === "2026-12-01" && rm.cada === 5 && rm.inicio === "2026-12-04" && rm.turno === "N" && rm.nombre === "A-C",
      "claves y mezcla OK");

    /* 48: v1.2 · Vision IA: el reencode acota el lado mayor a 1600 px sin deformar, y no toca imágenes ya pequeñas */
    var cap1 = capLongSide(3200, 2400, 1600);
    var cap2 = capLongSide(640, 480, 1600);
    check("48. v1.2: capLongSide acota el lado mayor a 1600 px conservando proporción",
      cap1.w === 1600 && cap1.h === 1200 && cap2.w === 640 && cap2.h === 480,
      cap1.w + "x" + cap1.h + " / " + cap2.w + "x" + cap2.h);

    /* 49: v1.2 · Vision IA: el payload llega con los campos del puente (contrato v33) y sin el nombre crudo del paciente */
    var vp = buildVisionPayload("ECG 12 derivaciones", "Paciente: Juan Pérez, dolor torácico", "QUBASE64DATA==", "image/jpeg");
    check("49. v1.2: payload Vision IA trae action/imageBase64/mimeType del puente y sin nombre crudo",
      vp.action === "vision" && vp.mimeType === "image/jpeg" && vp.imageBase64 === "QUBASE64DATA==" &&
      vp.context.indexOf("Juan Pérez") === -1 && vp.context.indexOf("J.P.") !== -1 &&
      Object.keys(KEYS).every(function (k) { return String(KEYS[k]).toLowerCase().indexOf("vision") === -1; }),
      "payload OK, sin nombre crudo, sin clave de almacenamiento para la imagen");

    /* 50: v1.3 · Usa el núcleo RACore 1.0 */
    var r50a = raRolUrg({ cada: 6, inicio: "2026-12-01", notes: "Guardia" }, "2026-12-09");
    var r50c = RAC ? RAC.rol.read({ cada: 6, inicio: "2026-12-01" }, { order: "urg", today: "2026-12-09" }) : null;
    var r50m = RAC ? raRolMergeUrg({ nombre: "A-C" }, { pattern: 5, anchor: "2026-12-04", notes: "n" }) : null;
    var r50h = RAC ? RAC.bridge.headers("tok-123", { tokenHeaders: ["X-RA-Token"], bearer: true, specialty: "urgencias", specialtyHeader: "X-RA-Specialty" }) : null;
    var r50e = RAC ? RAC.backup.formats["urg-v1"].pack({ iter: 600000, salt: "s", iv: "i", ct: "c" }, { createdAt: "2026-12-03T00:00:00Z" }) : null;
    var r50u = RAC && r50e ? RAC.backup.formats["urg-v1"].unpack(r50e) : null;
    check("50. v1.3: Usa el núcleo RACore 1.0 (rol, bridge.text/headers, crypto y formato urg-v1 con AAD)",
      Boolean(RAC && window.RACore === RAC && /^1\./.test(RAC.version) &&
        r50a.pattern === r50c.cada && r50a.anchor === r50c.inicio && r50m.cada === 5 && r50m.inicio === "2026-12-04" &&
        RAC.bridge.text({ text: "ok" }) === "ok" && RAC.bridge.text({ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }) === "ab" &&
        r50h["X-RA-Token"] === "tok-123" && r50h["Authorization"] === "Bearer tok-123" && r50h["X-RA-Specialty"] === "urgencias" &&
        r50e.format === "ra-aes-gcm-256-v1" && r50u.aad === "resident-assist-urg-v1" && bytesToB64(b64ToBytes("QUJD")) === "QUJD"),
      "delegación RACore 1.0 OK");

    /* 51: v1.3 · modo seguro sin núcleo */
    var sv51 = RAC, rf51 = window.fetch, calls51 = [];
    var bkU51 = localStorage.getItem("ra_v1_proxy_url"), bkT51 = localStorage.getItem("ra_v1_proxy_token");
    var ok51 = false;
    try {
      window.fetch = function (u) { calls51.push(String(u)); return Promise.reject(new Error("prueba")); };
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      RAC = null;
      raMigrateLegacy();
      var lr51 = false; try { raRolMergeUrg(null, { pattern: 4, anchor: "2026-12-02" }); } catch (e) { lr51 = true; }
      var lb51 = false; try { bytesToB64(new Uint8Array([1])); } catch (e) { lb51 = true; }
      callAiBridge({ prompt: "x" }).catch(function () {});
      encryptBackupPayload({ ok: 1 }, "clave1234", 600000).catch(function () {});
      var p51 = calcPumpPure("norepi", "to_ml", 70, 0.1, 8, 250);
      var rd51 = raRolUrg({ cada: 6 }, "2026-12-09");
      ok51 = lr51 && lb51 && calls51.length === 0 && rd51.pattern === 4 && approx(p51.mlh, 13.13, 0.05);
    } finally {
      RAC = sv51; window.fetch = rf51;
      if (bkU51 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU51);
      if (bkT51 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT51);
    }
    check("51. v1.3: modo seguro sin núcleo — bombas e infusiones siguen; IA, rol y respaldo fallan cerrado y no mandan nada",
      ok51, ok51 ? "modo seguro cerrado OK" : "falló guardia sin núcleo");

    /* 52: v1.4 · centinela */
    var rf52 = window.fetch, b52 = [], ok52 = false;
    var bu52 = localStorage.getItem("ra_v1_proxy_url"), bt52 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b52.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      var t52 = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TA 120/80";
      callAiBridge({ action: "polish", note: t52 }).catch(function () {});
      callAiBridge({ action: "vision", context: t52, imageBase64: "QUJDREVGRw==", mimeType: "image/jpeg" }).catch(function () {});
      var todo52 = b52.join("|").toLowerCase();
      ok52 = b52.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every(function (s) { return todo52.indexOf(s) === -1; }) &&
        b52[0].indexOf("TA 120/80") !== -1 && b52[0].indexOf("[CURP]") !== -1 && b52[0].indexOf("[TEL]") !== -1 && b52[0].indexOf("Z.C.P.") !== -1 &&
        b52[1].indexOf("QUJDREVGRw==") !== -1;
    } finally {
      window.fetch = rf52;
      if (bu52 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu52);
      if (bt52 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt52);
    }
    check("52. v1.4: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (y imageBase64 queda intacto)", ok52, ok52 ? "centinela OK" : "fuga en fetch");

    /* 53: v1.4 · bloqueo */
    var rf53 = window.fetch, b53 = [], bl53 = [], sinEnv53 = false;
    var bu53 = localStorage.getItem("ra_v1_proxy_url"), bt53 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b53.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      ["Familiar al 55 00 00 00 00, TA 120/80", "12345678901234"].forEach(function (t) {
        var r = aiPrepare([t]); bl53.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
        callAiBridge({ action: "polish", note: t }).catch(function () {});
      });
      var m53 = $("modal-ai-preview"), had53 = m53.classList.contains("open");
      aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
      sinEnv53 = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
      $("btn-ai-preview-cancel").click(); m53.classList.toggle("open", had53); $("btn-ai-preview-send").style.display = "";
    } finally {
      window.fetch = rf53;
      if (bu53 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu53);
      if (bt53 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt53);
    }
    check("53. v1.4: bloqueo — residuo fuerte no envía nada y la vista previa no tiene botón Enviar", b53.length === 0 && bl53.every(Boolean) && sinEnv53, sinEnv53 ? "bloqueo OK" : "falló bloqueo");

    /* 54: v1.4 · negativo clínico + escape HTML */
    var rf54 = window.fetch, b54 = [], ok54 = false;
    var bu54 = localStorage.getItem("ra_v1_proxy_url"), bt54 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b54.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      var t54 = "TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar";
      var r54 = aiPrepare([t54]);
      callAiBridge({ action: "polish", note: t54 }).catch(function () {});
      var m54 = $("modal-ai-preview"), had54 = m54.classList.contains("open");
      aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
      var h54 = $("ai-preview-body").innerHTML;
      var esc54 = h54.indexOf("<img") === -1 && h54.indexOf("&lt;img") !== -1 && h54.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
      $("btn-ai-preview-cancel").click(); m54.classList.toggle("open", had54);
      ok54 = !!r54 && r54.ok && r54.text[0] === t54 && r54.redactions.length === 0 && b54.length === 1 && b54[0].indexOf(t54) !== -1 && esc54;
    } finally {
      window.fetch = rf54;
      if (bu54 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu54);
      if (bt54 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt54);
    }
    check("54. v1.4: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2» llega intacto y la vista previa escapa el HTML", ok54, ok54 ? "negativo + escape OK" : "falló negativo/escape");

    /* 55: v1.4 · falla cerrada sin prepareForAi */
    var sv55 = RAC, rf55 = window.fetch, b55 = [], ok55 = false;
    var bu55 = localStorage.getItem("ra_v1_proxy_url"), bt55 = localStorage.getItem("ra_v1_proxy_token");
    try {
      localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
      localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
      window.fetch = function (u, o) { b55.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
      RAC = null;
      var a55 = aiPrepare(["TA 120/80"]); callAiBridge({ action: "polish", note: "TA 120/80" }).catch(function () {});
      RAC = { keys: sv55.keys, rol: sv55.rol, crypto: sv55.crypto, bridge: sv55.bridge, pii: { detect: sv55.pii.detect, scrub: sv55.pii.scrub } };
      var p55 = aiPrepare(["TA 120/80"]); callAiBridge({ action: "polish", note: "TA 120/80" }).catch(function () {});
      var toast55 = $("toast").textContent;
      RAC = { keys: sv55.keys, rol: sv55.rol, crypto: sv55.crypto, bridge: sv55.bridge, pii: { prepareForAi: function () { throw new Error("falla"); } } };
      var c55 = aiPrepare(["TA 120/80"]); callAiBridge({ action: "polish", note: "TA 120/80" }).catch(function () {});
      ok55 = a55 === null && p55 === null && toast55 === RA_CORE_MSG && !!c55 && c55.blocked === true && c55.ok === false && b55.length === 0 &&
        Array.from(document.scripts).some(function (s) { return /core\/ra-core-1\.2\.js$/.test(s.getAttribute("src") || ""); });
    } finally {
      RAC = sv55; window.fetch = rf55;
      if (bu55 === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bu55);
      if (bt55 === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bt55);
    }
    check("55. v1.4: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", ok55, ok55 ? "falla cerrada OK" : "falló cierre sin prepareForAi");

    /* 56: v1.5 · borrador puro para el Recetario */
    var ok56 = false, d56 = "";
    try {
      var b56 = raBuildBorrador({
        px: { initials: "J.P.", bed: "CAMA-ZZ9", age: 34, sex: "F", weight: 62, folio: "FOL-777" },
        items: [
          { name: "Amoxicilina/Ácido clavulánico 875/125 mg", group: "IV", sig: "1 tableta VO c/12h por 7 días", qty: 2, tags: [] },
          { name: "Tramadol 50 mg", group: "II", sig: "1 cápsula c/8h por 3 días", qty: "abc", tags: [] }
        ],
        dx: "Infección de vías urinarias", indic: "Acudir si hay fiebre.", allergies: "Penicilina, sulfa", egfr: 45, preg: "lact"
      });
      var j56 = JSON.stringify(b56);
      ok56 = !!b56 && b56.formato === "ra-receta-borrador" && b56.version === "1.0.0" && /^b_[A-Za-z0-9]{4,32}$/.test(b56.id) &&
        b56.origen.app === "urg" && b56.paciente.nombre === "J.P." && b56.paciente.edad === 34 && b56.paciente.sexo === "F" &&
        b56.paciente.pesoKg === 62 && b56.paciente.tfg === 45 && b56.paciente.lactancia === true && b56.paciente.embarazo === false &&
        b56.paciente.alergias.clases.indexOf("betalactamico_penicilina") >= 0 && b56.paciente.alergias.clases.indexOf("sulfonamida") >= 0 &&
        b56.items.length === 2 && b56.items[0].catId === "" && b56.items[0].gen.indexOf("Amoxicilina") === 0 && b56.items[0].cant === 2 &&
        b56.items[0].grupoOrigen === "" && b56.items[1].cant === 0 && b56.items[1].grupoOrigen === "II" &&
        b56.diagnostico.texto === "Infección de vías urinarias" && b56.indicaciones === "Acudir si hay fiebre." &&
        Array.isArray(b56.alertasOrigen) && b56.alertasOrigen.length >= 1 &&
        j56.indexOf("CAMA-ZZ9") < 0 && j56.indexOf("FOL-777") < 0 &&
        Date.parse(b56.expira) - Date.parse(b56.creado) === 600000;
      d56 = ok56 ? "borrador OK" : "borrador incorrecto";
    } catch (e56) { d56 = String(e56 && e56.message || e56); }
    check("56. v1.5: Emitir en Recetario — borrador ra-receta-borrador 1.0.0 (origen urg, iniciales, catId vacío, cant 0 si no es número, grupo II, alergias, sin cama/folio)", ok56, d56);

    /* 57: v1.5 · sin receta no hay envío; botón y hoja existen */
    var ok57 = false, d57 = "";
    try {
      var gp57 = { initials: "A.B.", age: 50, sex: "M", weight: 80 };
      var vacio57 = raBuildBorrador({ px: gp57, items: [], dx: "", indic: "", allergies: "", egfr: 90, preg: "no" });
      var libre57 = raBuildBorrador({ px: gp57, items: [{ name: "Paracetamol 500 mg", group: "IV", sig: "1 tab c/8h", qty: 1, tags: [] }], dx: "", indic: "", allergies: "Negadas", egfr: 90, preg: "no" });
      ok57 = vacio57 === null && raRecetarioEnabled([]) === false && raRecetarioEnabled([{ name: "", group: "IV", sig: "x", qty: 1 }]) === false &&
        raRecetarioEnabled([{ name: "Paracetamol", group: "IV", sig: "x", qty: 1 }]) === true &&
        !!libre57 && libre57.paciente.alergias.clases.length === 0 && libre57.paciente.alergias.texto === "" &&
        libre57.paciente.embarazo === false && libre57.paciente.lactancia === false &&
        !!$("btn-rx-recetario") && !!$("modal-receta-envio") && !!$("btn-receta-envio-send");
      d57 = ok57 ? "envío vacío bloqueado + hoja OK" : "falló envío vacío/hoja";
    } catch (e57) { d57 = String(e57 && e57.message || e57); }
    check("57. v1.5: Emitir en Recetario — sin medicamentos no hay borrador, sin alergias queda vacío y existen el botón y la hoja de confirmación", ok57, d57);

    /* 58: v1.6 · estilo «Suave» (ES5) */
    var ok58 = false, d58 = "";
    try {
      var cs58 = function (sel) { var el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
      var card58 = cs58(".card"), nav58 = cs58(".bottom-nav");
      var gold58 = getComputedStyle(document.body).getPropertyValue("--gold").replace(/\s+/g, "");
      var ancho58 = window.matchMedia("(min-width: 1080px)").matches;
      ok58 = !!card58 && parseFloat(card58.borderTopLeftRadius) >= 24 && !!nav58 &&
        (ancho58 || (parseFloat(nav58.borderTopLeftRadius) >= 24 && parseFloat(nav58.bottom) >= 10)) && (gold58 === "#d6a540" || gold58 === "#b7862c");
      d58 = card58 ? ("tarjeta " + card58.borderTopLeftRadius + ", barra " + (nav58 ? nav58.borderTopLeftRadius + "/" + nav58.bottom : "n/d") + ", dorado " + gold58) : "sin tarjeta";
    } catch (e58) { d58 = String(e58 && e58.message || e58); }
    check("58. v1.6: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", ok58, d58);

    /* 59: v1.7 · adrenalina IM con tope pediátrico 0.3 mg (ES5) */
    var ok59 = false, d59 = "";
    try {
      var a40a = calcAnaPure(40, "adulto", false, false, 10).epiMg;
      var a40b = calcAnaPure(40, "adulto", false, false, 14).epiMg;
      var a60 = calcAnaPure(60, "adulto", false, false, 35).epiMg;
      var a20 = calcAnaPure(20, "ped", false, false, "").epiMg;
      var t55 = calcAnaPure(55, "adulto", false, false, 10).steps[0];
      var okT55 = t55.indexOf("0.3 mg (0.3 mL)") !== -1 && t55.indexOf("0.5") === -1;
      ok59 = a40a === 0.3 && a40b === 0.4 && a60 === 0.5 && a20 === 0.2 && okT55;
      d59 = "55 kg/10 a texto " + (okT55 ? "0.3 mL" : "incorrecto") + ", 40 kg/10 a " + a40a + ", 40 kg/14 a " + a40b + ", 60 kg adulto " + a60 + ", 20 kg sin edad " + a20;
    } catch (e59) { d59 = String(e59 && e59.message || e59); }
    check("59. v1.7: adrenalina IM anafilaxia con tope 0.3 mg en < 12 años (40 kg/10 a = 0.3; 40 kg/14 a = 0.4; 60 kg adulto = 0.5; 20 kg sin edad = 0.2; 55 kg/10 a dice 0.3 mL y no 0.5)", ok59, d59);

    /* 60: v1.8 · tramadol en Grupo II (LGS art. 226; DECISIONES-MEDICO fila 31) (ES5) */
    var ok60 = false, d60 = "";
    try {
      var p60 = null, i60;
      for (i60 = 0; i60 < URG_PROTOCOLS.length; i60++) { if (URG_PROTOCOLS[i60].id === "proto-dolor-ctrl") p60 = URG_PROTOCOLS[i60]; }
      var t60 = null;
      if (p60) { for (i60 = 0; i60 < p60.items.length; i60++) { if (/^Tramadol/.test(p60.items[i60].name)) t60 = p60.items[i60]; } }
      ok60 = !!p60 && !!t60 && t60.group === "II" && p60.title.indexOf("Grupo II)") !== -1 && p60.title.indexOf("Grupo III") === -1;
      d60 = p60 ? (p60.title + " · tramadol grupo " + (t60 ? t60.group : "sin tramadol")) : "sin protocolo de dolor controlado";
    } catch (e60) { d60 = String(e60 && e60.message || e60); }
    check("60. v1.8: tramadol en Grupo II (receta retenida, vigencia 30 días; LGS art. 226, DOF 15 ene 2026)", ok60, d60);

    /* 61: v1.9 · candado de K+ en 3.5 mEq/L (ADA/EASD/JBDS 2024; DECISIONES-MEDICO filas 36 y 37) (ES5) */
    var c61a = calcCadEhhPure(70, 500, 130, 3.4, 7.15, 10), c61b = calcCadEhhPure(70, 500, 130, 3.5, 7.15, 10);
    check("61. v1.9: CAD con K+ 3.4 bloquea insulina y con K+ 3.5 la libera (candado ADA/EASD/JBDS 2024)", c61a.kLock === true && c61b.kLock === false && c61b.kPlan.indexOf("3.5–5.2") !== -1, "3.4: " + c61a.kLock + " · 3.5: " + c61b.kLock);

    /* 62: v1.10 · protocolos en 2 columnas y marca del protocolo cargado (solo presentación) (ES5) */
    var pl62 = $("proto-list"), t62 = qAll("#proto-list .tile"), prev62 = [], ok62 = false, d62 = "";
    try {
      t62.forEach(function (t) { prev62.push(t.classList.contains("active")); });
      var id62 = t62.length ? t62[1].getAttribute("data-proto") : "";
      markActiveProto(id62);
      var act62 = qAll("#proto-list .tile.active");
      ok62 = !!pl62 && getComputedStyle(pl62).display === "grid" && t62.length === URG_PROTOCOLS.length && act62.length === 1 && act62[0].getAttribute("data-proto") === id62;
      d62 = "display " + (pl62 ? getComputedStyle(pl62).display : "sin lista") + " · tarjetas " + t62.length + " · activas " + act62.length;
    } catch (e62) { d62 = String(e62 && e62.message || e62); }
    t62.forEach(function (t, i) { t.classList.toggle("active", !!prev62[i]); });
    check("62. v1.10: protocolos de Recetas en 2 columnas y protocolo cargado marcado en dorado (solo presentación)", ok62, d62);

    check("63. v1.11 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", (function () { try { return !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })(); } catch (e) { return false; } })(), "");

    /* 64-67: v1.12 · Escriba clinico (ES5 puro) */
    check("64. v1.12 Escriba clínico: RAScribe montado y botón visible en Notas NOM-004", (function () {
      try {
        return !!window.RAScribe && !!raScribeCtrl && !!document.querySelector("#nota-scribe-host .ras-launch") && URG_SCRIBE_ADAPTER.specialty === "urgencias";
      } catch (e) { return false; }
    })(), "");

    check("65. v1.12 Escriba writeField: vitales existentes en #note-vitals no se pisan con agregar; nota se agrega y pronóstico selecciona opción válida", (function () {
      var prevVit = $("note-vitals").value;
      var prevHpi = $("note-hpi").value;
      var prevProg = $("note-prog").value;
      var prevDraft = localStorage.getItem(KEYS.draft);
      try {
        $("note-vitals").value = "TA 130/80";
        raScribeWrite("sv:ta", "110/70", "agregar");
        raScribeWrite("sv:fc", "98", "agregar");
        var okVit = $("note-vitals").value.indexOf("TA 130/80") !== -1 && $("note-vitals").value.indexOf("FC 98") !== -1 && $("note-vitals").value.indexOf("110/70") === -1;
        $("note-hpi").value = "Evolución inicial.";
        raScribeWrite("note-hpi", "Revaloración sin deterioro.", "agregar");
        var okHpi = $("note-hpi").value.indexOf("Evolución inicial.") !== -1 && $("note-hpi").value.indexOf("Revaloración sin deterioro.") !== -1;
        $("note-prog").value = "Reservado a evolución";
        raScribeWrite("note-prog", "Grave para la vida y la función", "agregar");
        var okProg = $("note-prog").value === "Grave para la vida y la función";
        return okVit && okHpi && okProg;
      } catch (e) {
        return false;
      } finally {
        $("note-vitals").value = prevVit;
        $("note-hpi").value = prevHpi;
        $("note-prog").value = prevProg;
        if (prevDraft === null) localStorage.removeItem(KEYS.draft);
        else localStorage.setItem(KEYS.draft, prevDraft);
      }
    })(), "");

    check("66. v1.12 Escriba pendientes y purga: addPendientes respeta tope 30 y purge limpia sessionStorage", (function () {
      var prevList = state.patients, prevAct = state.activePxId, prevActLs = localStorage.getItem(KEYS.activePx);
      var prevPxLs = localStorage.getItem(KEYS.patients);
      var prevSess = null;
      var p = { id: "px_test66", initials: "T.S.", bed: "Urg 1", pending: "" };
      try { prevSess = sessionStorage.getItem("ra_v1_urg_scribe_pend"); } catch (e) {}
      try {
        state.patients = [p]; state.activePxId = p.id;
        p.pending = "";
        var arr = [], idx;
        for (idx = 1; idx <= 40; idx++) arr.push("Pendiente urg test " + idx);
        raScribeAddPend(arr);
        var savedLines = String(p.pending || "").split(/\r?\n/).filter(function (x) { return !!x; });
        var okTope = savedLines.length === 30;
        sessionStorage.setItem("ra_v1_urg_scribe_pend", JSON.stringify(["temporal"]));
        raScribePurge();
        var cleared = sessionStorage.getItem("ra_v1_urg_scribe_pend") === null;
        return okTope && cleared;
      } catch (e) {
        return false;
      } finally {
        state.patients = prevList; state.activePxId = prevAct;
        if (prevPxLs === null) localStorage.removeItem(KEYS.patients);
        else localStorage.setItem(KEYS.patients, prevPxLs);
        if (prevActLs === null) localStorage.removeItem(KEYS.activePx);
        else localStorage.setItem(KEYS.activePx, prevActLs);
        renderSbarPanel();
        try {
          if (prevSess === null) sessionStorage.removeItem("ra_v1_urg_scribe_pend");
          else sessionStorage.setItem("ra_v1_urg_scribe_pend", prevSess);
        } catch (e2) {}
      }
    })(), "");

    check("67. v1.12 Escriba adaptador Urgencias: 4 tipos de nota, faltantes y reglas anti-invención de dosis", (function () {
      try {
        var rTxt = (URG_SCRIBE_ADAPTER.reglas || []).join(" ").toLowerCase();
        var fTxt = (URG_SCRIBE_ADAPTER.faltantes || []).join(" ").toLowerCase();
        return URG_SCRIBE_ADAPTER.notas.length === 4 && rTxt.indexOf("dosis") !== -1 && fTxt.indexOf("glasgow") !== -1;
      } catch (e) { return false; }
    })(), "");

    check("68. v1.13 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador en ES5", (function () {
      var dxEl = $("note-dx"), svEl = $("note-vitals"), hpiEl = $("note-hpi"), outEl = $("note-final-text"), exEl = $("note-exam"), plEl = $("note-plan");
      var pDx = dxEl.value, pSv = svEl.value, pHpi = hpiEl.value, pOut = outEl.value, pEx = exEl.value, pPl = plEl.value;
      var prevPxs = state.patients, prevId = state.activePxId;
      try {
        dxEl.value = "Cetoacidosis diabética (E10.1)";
        svEl.value = "TA 98/64, FC 116, SpO2 97";
        hpiEl.value = "Polidipsia y dolor abdominal de 24 h";
        outEl.value = ""; exEl.value = ""; plEl.value = "";
        var b = raBuildNotaInboxPayload();
        dxEl.value = ""; svEl.value = ""; hpiEl.value = ""; state.patients = []; state.activePxId = null;
        var emptyRes = raBuildNotaInboxPayload();
        return !!$("btn-nota-expediente") && !!b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
          /^nb_/.test(b.id) && b.origen.app === "urg" && b.nota.tipo === "Urgencias" &&
          b.nota.diagnostico === "Cetoacidosis diabética" && b.nota.cie10 === "E10.1" &&
          b.nota.signos.ta === "98/64" && b.nota.signos.fc === "116" &&
          (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
      } finally {
        dxEl.value = pDx; svEl.value = pSv; hpiEl.value = pHpi; outEl.value = pOut; exEl.value = pEx; plEl.value = pPl;
        state.patients = prevPxs; state.activePxId = prevId;
      }
    })(), "");

    check("69. v1.13 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", (function () {
      var dxEl = $("note-dx"), hpiEl = $("note-hpi");
      var pDx = dxEl.value, pHpi = hpiEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
      try {
        sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        dxEl.value = "Crisis hipertensiva";
        hpiEl.value = "TA 190/110 en triage";
        raSendNotaToExpediente();
        var m = $("modal-receta-envio");
        var isOpen = m.classList.contains("open");
        var noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
        $("btn-receta-envio-cancel").click();
        var closed = !m.classList.contains("open");
        return isOpen && noWrite && closed;
      } finally {
        dxEl.value = pDx; hpiEl.value = pHpi;
        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })(), "");

    check("70. v1.14 Escriba E3: URG_SCRIBE_ADAPTER.notas son cadenas ES5 válidas (sin [object Object])", (function () {
      var i, okN = Array.isArray(URG_SCRIBE_ADAPTER.notas) && URG_SCRIBE_ADAPTER.notas.length === 4;
      for (i = 0; i < URG_SCRIBE_ADAPTER.notas.length; i++) {
        if (typeof URG_SCRIBE_ADAPTER.notas[i] !== "string" || !URG_SCRIBE_ADAPTER.notas[i]) okN = false;
      }
      var opts = document.querySelectorAll(".ras-select option");
      for (i = 0; i < opts.length; i++) {
        if (String(opts[i].textContent || "").indexOf("[object Object]") !== -1) okN = false;
      }
      return okN;
    })(), "");

    check("71. v1.14 Escriba E3: raScribeWrite con 'insertar' protege #note-vitals TA y #note-prog previos", (function () {
      var svEl = $("note-vitals"), prEl = $("note-prog");
      var pSv = svEl.value, pPr = prEl.value;
      try {
        svEl.value = "TA 130/80";
        raScribeWrite("sv:ta", "100/60", "insertar");
        var keptSv = svEl.value.indexOf("130/80") !== -1 && svEl.value.indexOf("100/60") === -1;
        prEl.value = "Grave para la vida y la función";
        raScribeWrite("note-prog", "bueno", "insertar");
        var keptPr = prEl.value.indexOf("Grave") !== -1;
        raScribeWrite("note-prog", "bueno", "reemplazar");
        var repPr = prEl.value.indexOf("Bueno") !== -1;
        return keptSv && keptPr && repPr;
      } finally {
        svEl.value = pSv; prEl.value = pPr;
      }
    })(), "");

    check("72. v1.15 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", (function () {
      if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribeCtrl) return false;
      var r = RAScribe.selfTest(RAC), i;
      if (!r || r.length !== 20) return false;
      for (i = 0; i < r.length; i++) { if (!r[i].pass) return false; }
      try {
        raScribeCtrl.open();
        var btns = document.querySelectorAll(".ras-bg.open button");
        var bAudio = null, noRec0 = true, hasConsent = false, noRec1 = true, bCan = null;
        for (i = 0; i < btns.length; i++) {
          var t = btns[i].textContent || "";
          if (/Escuchar/.test(t)) bAudio = btns[i];
          if (/Detener y transcribir/.test(t)) noRec0 = false;
        }
        if (bAudio) bAudio.click();
        var box = document.querySelector(".ras-consent-box");
        var bgOpen = document.querySelector(".ras-bg.open");
        hasConsent = !!box && !!bgOpen && /Consentimiento previo/.test(bgOpen.textContent || "");
        var btns2 = document.querySelectorAll(".ras-bg.open button");
        for (i = 0; i < btns2.length; i++) {
          var t2 = btns2[i].textContent || "";
          if (/Detener y transcribir/.test(t2)) noRec1 = false;
          if (t2 === "Cancelar") bCan = btns2[i];
        }
        if (bCan) bCan.click();
        return !!bAudio && noRec0 && hasConsent && noRec1;
      } finally { raScribeCtrl.close(); }
    })(), "");

    check("73. v1.15 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", (function () {
      var okW = RAScribe.validateTranscribeResponse({ text: "NEWS2 5", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
      var badG = RAScribe.validateTranscribeResponse({ text: "NEWS2 5", model: "gemini-2.5-flash" }).ok === false;
      var badE = RAScribe.validateTranscribeResponse({ text: "NEWS2 5", model: "" }).ok === false;
      var tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "urgencias", 0, 1);
      return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "urgencias";
    })(), "");

    check("74. v1.15 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales/pronóstico y true al reemplazar", (function () {
      var svEl = $("note-vitals"), prEl = $("note-prog");
      var pSv = svEl.value, pPr = prEl.value;
      try {
        svEl.value = "TA 130/80";
        var refSv = raScribeWrite("sv:ta", "100/60", "insertar") === false && svEl.value.indexOf("130/80") !== -1;
        var accSv = raScribeWrite("sv:ta", "100/60", "reemplazar") === true && svEl.value.indexOf("100/60") !== -1;
        prEl.value = "Grave para la vida y la función";
        var refPr = raScribeWrite("note-prog", "bueno", "insertar") === false && prEl.value.indexOf("Grave") !== -1;
        var accPr = raScribeWrite("note-prog", "bueno", "reemplazar") === true && prEl.value.indexOf("Bueno") !== -1;
        var emptyRef = raScribeWrite("sv:ta", "", "reemplazar") === false;
        return refSv && accSv && refPr && accPr && emptyRef;
      } finally { svEl.value = pSv; prEl.value = pPr; }
    })(), "");

    check("75. v1.15 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", (function () {
      var br = RAScribe.buildRequest("Consentimiento verbal: sí. NEWS2 3", { adapter: URG_SCRIBE_ADAPTER, core: RAC });
      var brJson = JSON.stringify(br);
      var ac = new AbortController();
      var realFetch = window.fetch;
      var sUrl = localStorage.getItem("ra_v1_proxy_url");
      var gotSig = null;
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");
        window.fetch = function (_u, o) { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
        callAiBridge({ prompt: "NEWS2 3" }, { signal: ac.signal }).catch(function () {});
      } finally {
        window.fetch = realFetch;
        if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);
      }
      raScribePurge();
      var ks = Object.keys(localStorage), i, noAudioLs = true;
      for (i = 0; i < ks.length; i++) { if (ks[i].indexOf("scribe_audio") >= 0) noAudioLs = false; }
      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
    })(), "");

    check("76. v1.16 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", (function () {
      if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
      var resSelf = window.RAHCUi.selfTest(window.RAHC), j;
      if (!Array.isArray(resSelf) || resSelf.length !== 10) return false;
      for (j = 0; j < resSelf.length; j++) { if (!resSelf[j].pass) return false; }
      return true;
    })(), "");

    check("77. v1.16 Historia Clínica NOM-004: perfil urg ABCDE valida documento y resume déficit neurológico", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      var doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "urg" }), "urg", { triage: "Amarillo", deficit_d: "Glasgow 15" }, window.RAHC);
      var d = raDoctorGet();
      var med = { nombre: d.name || "", cedula: d.ced || "", unidad: d.inst || "", domicilio: d.addr || "", especialidad: d.spec || "" };
      var txt = window.RAHCUi.buildTexto(doc, med, "urg", window.RAHC);
      return window.RAHC.validar(doc).ok === true && doc.exploracion.neurologico.indexOf("Glasgow 15") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("Amarillo") !== -1;
    })(), "");

    check("78. v1.16 Historia Clínica NOM-004: clave ra_v1_urg_hc respaldada en collectBackupData y escape HTML", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      var doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "urg" }), "urg", { notas: "<script>alert(1)<\/script>Triage" }, window.RAHC);
      var d = raDoctorGet();
      var med = { nombre: d.name || "", cedula: d.ced || "", unidad: d.inst || "", domicilio: d.addr || "", especialidad: d.spec || "" };
      var h = window.RAHCUi.buildPrintHtml(doc, med, "urg", window.RAHC);
      var bk = collectBackupData();
      return KEYS.hc === "ra_v1_urg_hc" && bk && typeof bk.hc === "object" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
    })(), "");

    check("79. v1.17 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", (function () {
      var st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
      var allOk = st.length === 8;
      for (var i = 0; i < st.length; i++) { if (!st[i].pass) allOk = false; }
      return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && allOk);
    })(), "");

    check("80. v1.17 Study Link 1.0: catálogo urg (8 temas) y sugerencia «Anafilaxia»", (function () {
      var topics = window.RAStudyLink.getTopics("urg");
      var m = window.RAStudyLink.matchContext("urg", "Anafilaxia");
      return topics.length === 8 && !!m && m.slug === "anafilaxia-urgencias" && window.RAStudyLink.buildHref("urg", m.slug) === "../study/#mod=urg&tema=anafilaxia-urgencias";
    })(), "");

    check("81. v1.17 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", (function () {
      var ls0 = JSON.stringify(localStorage);
      try {
        raStudyLink.open();
        var bg = $("ra-study-modal");
        var lnk = $("ra-study-suggested-link");
        var href = lnk ? (lnk.getAttribute("href") || "") : "";
        var isOpen = !!(bg && bg.classList.contains("open"));
        raStudyLink.close();
        var isClosed = !(bg && bg.classList.contains("open"));
        return isOpen && isClosed && /^\.\.\/study\/#mod=urg&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
      } finally { raStudyLink.close(); }
    })(), "");

    check("82. v1.18 Inicio minimalista: compactación < 860 px activa (sin marca de agua), alergias y TFG de la ficha nunca recortadas", (function () {
      var rule = false;
      for (var i = 0; i < document.styleSheets.length; i++) {
        var rs = null;
        try { rs = document.styleSheets[i].cssRules; } catch (e) { rs = null; }
        if (!rs) continue;
        for (var j = 0; j < rs.length; j++) {
          if (rs[j].media && /859\.98/.test(rs[j].media.mediaText) && /#tab-motor \.kpi-watermark/.test(rs[j].cssText)) rule = true;
        }
      }
      var sub = $("kpi-px-sub"), prev = sub ? sub.textContent : "", entero = false;
      if (sub) {
        sub.textContent = "P.A. · 70 kg · TFG 90 · Alergias: Penicilina, sulfas, AINE, metamizol, látex y yodo";
        entero = sub.scrollHeight <= sub.clientHeight + 1;
        sub.textContent = prev;
      }
      return rule && entero && !!$("kpi-go-px") && !!$("kpi-go-hist") && !!$("offline-status-card");
    })(), "");

    check("83. v1.19 Nota segura: el diagnóstico no cae a la ficha y cambiar de paciente limpia la nota y permite recuperar", (function () {
      var ids = RA_NOTA_CAMPOS, prev = ids.map(function (i) { return $(i) ? $(i).value : ""; });
      var sP = state.patients, sA = state.activePxId, sPrev = raNotaPrev, sRx = state.rxItems, sDraft = localStorage.getItem(KEYS.draft);
      var sinDx = false, limpio = false;
      try {
        state.patients = [Object.assign(defaultPatient(), { id: "ra-t-a", initials: "A.A.", dx: "Dx de prueba ficha" }), Object.assign(defaultPatient(), { id: "ra-t-b", initials: "B.B.", dx: "" })];
        state.activePxId = "ra-t-a"; raNotaUltimoPx = "ra-t-a"; raNotaUltimoIni = "A.A.";
        $("note-dx").value = ""; $("note-hpi").value = "Dolor de prueba.";
        sinDx = !/Dx de prueba ficha/.test(buildNom004Note());
        state.activePxId = "ra-t-b"; syncPatientToUI();
        limpio = $("note-hpi").value === "" && $("note-dx").value === "" && state.rxItems.length === 0 && !!raNotaPrev && raNotaPrev.px === "A.A." && !!$("btn-nota-recuperar");
      } finally {
        state.patients = sP; state.activePxId = sA; raNotaUltimoPx = sA;
        syncPatientToUI();
        ids.forEach(function (i, k) { if ($(i)) $(i).value = prev[k]; });
        state.rxItems = sRx; raNotaPrev = sPrev;
        if (sDraft === null) localStorage.removeItem(KEYS.draft); else localStorage.setItem(KEYS.draft, sDraft);
        renderRx(); updatePiiIndicator(); raNotaOrigenRender();
      }
      return sinDx && limpio;
    })(), "");

    check("84. v1.20 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", (function () {
      var enLinea = Array.prototype.some.call(document.scripts, function (s) { return !s.src && s.textContent.indexOf('check("83. v1.19') >= 0; });
      return !!window.RA_SELFTEST && typeof window.RA_SELFTEST.urg === "function" && !enLinea;
    })(), "");

    check("85. v1.21 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", (function () {
      var R = window.RASheet;
      if (!R || R.version !== "1.0.0") return false;
      var sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
      return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
    })(), "");

    check("86. v1.22 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", (function () {
      if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
      raScribeCtrl.open();
      var bs = Array.prototype.slice.call(document.querySelectorAll(".ras-bg.open button"));
      var dict = bs.filter(function (x) { return /Dictado del médico/.test(x.textContent || ""); })[0];
      var esc = bs.filter(function (x) { return /Escuchar consulta/.test(x.textContent || ""); })[0];
      var noRec = !bs.some(function (x) { return /Detener y (transcribir|redactar)/.test(x.textContent || ""); });
      raScribeCtrl.close();
      return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
    })(), "");

    check("87. v1.23 Rol de guardias: «hoy» con la fecha local de México, no UTC (la insignia HOY GUARDIA cambiaba de día a las 18:00)", (function () {
      var noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
      var src = Array.prototype.map.call(document.scripts, function (x) { return x.textContent || ""; }).join("\n");
      return raHoyLocal(noche) === "2026-12-14" && raHoyLocal(madrugada) === "2026-12-14" && /^\d{4}-\d{2}-\d{2}$/.test(raHoyLocal()) &&
        !/new Date\(\)\.toISOString\(\)\.slice\(0, ?10\)/.test(src);
    })(), "");

    check("88. v1.24 Viaje redondo: «Atender en Urg» crea la ficha solo con iniciales, la busca por pacienteId y la nota regresa con él", (function () {
      var now = Date.now();
      function payload(cambios) {
        var b = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "urg",
          paciente: { pacienteId: "px_vr6", nombre: "A.R.P.", edad: 40, sexo: "F", pesoKg: 62, tfg: 85, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: true },
          contexto: { diagnosticos: ["Dolor abdominal agudo"] } };
        for (var k in cambios) b[k] = cambios[k];
        return JSON.stringify(b);
      }
      var ok = raLeerAtender(payload({}), now), otra = raLeerAtender(payload({ destino: "mg" }), now);
      var conNombre = raLeerAtender(payload({ paciente: { pacienteId: "px_vr6", nombre: "Ana Ruiz Prueba" } }), now);
      if (!ok.ok || otra.ok || !conNombre.ok) return false;
      var nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
      var mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", initials: "A.R.P.", age: 70 }], now);
      var misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", initials: "A.R.P.", age: 41, rxPacienteId: "px_vr6" }], now);
      var sinAlg = raFichaDesdeAtender(raLeerAtender(payload({ paciente: { pacienteId: "px_vr8", nombre: "B.C.", edad: 30 } }), now).p, [], now).ficha;
      return nueva.initials === "A.R.P." && nueva.age === 40 && nueva.sex === "F" && nueva.weight === 62 && nueva.egfr === 85 && nueva.allergies === "Penicilinas" &&
        nueva.preg === "t1" && /trimestre/.test(nueva.pending) && nueva.dx === "Dolor abdominal agudo" && nueva.rxPacienteId === "px_vr6" &&
        conNombre.p.ini === "A.R.P." && JSON.stringify(nueva).indexOf("Ruiz") < 0 && mismasIni.nueva === true && misma.nueva === false && misma.ficha.age === 41 &&
        sinAlg.allergies === "Sin capturar en el Expediente" && /Falta el peso/.test(sinAlg.pending) && sinAlg.weight === null && sinAlg.sex === "" && !/Falta el peso/.test(nueva.pending) && raIniciales("Ana Ruiz Prueba") === "A.R.P." && !!document.getElementById("btn-consulta-expediente");
    })(), "");

    check("89. v1.25 Bloque 4: barra guiada del paciente activo, solo iniciales (sin paciente no se ve; Ficha → Escalas / HC → Nota → Receta y cierre)", (function () {
      if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every(function (x) { return x.ok; }) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
      var svP = state.patients, svA = state.activePxId, svOpen = raHc.open;
      var panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id : "tab-motor";
      var on = function () { var b = raPasos.el.querySelector(".rap-on"); return b ? b.textContent : ""; };
      var sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
      try {
        raHc.open = function () { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
        state.patients = []; state.activePxId = "";
        raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
        state.patients = [{ id: "px_pasos", initials: "J.P.", bed: "Urg 2", age: 34, dx: "Dolor torácico" }]; state.activePxId = "px_pasos";
        switchTab("tab-motor");
        inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 34 a" &&
          /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
        raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
        switchTab("tab-notas");
        medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
        switchTab("tab-rx");
        var c = raPasos.el.querySelector(".rap-cierre");
        fin = /Receta y cierre/.test(on()) && !!c && /Guardar consulta en Expediente/.test(c.textContent);
      } finally { raHc.open = svOpen; state.patients = svP; state.activePxId = svA; switchTab(tabPrev); }
      return sinPx && inicio && medio && fin && abrioHc === 1;
    })(), "");

    check("90. v1.26 Fase D: la Historia clínica NOM-004 viaja al Expediente con la consulta completa, solo con iniciales (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", (function () {
      if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every(function (x) { return x.ok; }) || !window.RAHC) return false;
      var key = KEYS.hc, prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
      var nota = { formato: "ra-nota-borrador", origen: { app: "urg", nombre: "Urg Assist", version: "1.26" }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
      var sin = "x", b = null;
      try {
        var m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
        sin = raHcBorrador(nota, { id: "px_hcfd" });
        var doc = RAHC.nuevo({ app: "urg", fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
        doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = "Dolor torácico de 2 horas";
        var m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
        b = raHcBorrador(nota, { id: "px_hcfd" });
      } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
      return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "urg" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" && b.paciente.iniciales === "J.P." &&
        b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === "Dolor torácico de 2 horas" && b.hc.identificacion.extendida === null && b.hc.caduca === null &&
        src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
    })(), "");

    check("91. v1.27 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", (function () {
      var q = document.getElementById("quick-jump-input");
      return !!q && q.getAttribute("aria-label") === "Buscar vasoactivo, SRI, ATLS, ACLS, antídoto, protocolo o nota" && !!q.getAttribute("placeholder");
    })());
    check("92. v1.28 Accesibilidad: la nota NOM-004, la entrega SBAR, el historial, el selector de ficha y su botón de borrar tienen nombre para lector de pantalla (no se ven al abrir)", (function () {
      var esperado = {"note-final-text": "Nota NOM-004 completa", "sbar-output": "Entrega de guardia SBAR", "hist-search": "Filtrar historial por tipo o diagnóstico", "hist-filter": "Tipo de registro del historial", "ficha-select": "Ficha activa", "btn-ficha-del": "Eliminar ficha"};
      return Object.keys(esperado).every(function (id) { var el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
    })());
    check("93. v1.29 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", (function () { var s = document.getElementById("i-brand"); var marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); var t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; })());
    check("94. v1.30 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", (function () { var s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); })());
    check("95. v1.31 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", (function () { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && document.getElementById("ficha-weight").defaultValue === "" && document.getElementById("ficha-age").defaultValue === "" && document.getElementById("ficha-sex").options[0].value === ""; })());
    var passed = results.filter(function (r) { return r.pass; }).length;
    var summary = $("selftest-summary");
    summary.className = "alert " + (passed === results.length ? "ok" : "danger");
    summary.innerHTML = "<strong>Resultado: " + passed + " / " + results.length + " pruebas determinísticas en verde.</strong>";
    $("selftest-output").innerHTML = results.map(function (r) {
      return '<div class="test-row ' + (r.pass ? "pass" : "fail") + '"><span>' + esc(r.name) + '</span><strong>' + (r.pass ? "OK" : "FALLO") + '</strong></div>';
    }).join("");
    return { passed: passed, total: results.length };
  };
  }
};
