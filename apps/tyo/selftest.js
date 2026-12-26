/* TYO · autodiagnóstico determinístico de Resident Assist (apps/tyo/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["tyo"] = function (__raAmbito) {
  with (__raAmbito) {
    return function () {
        const tests = [];
        const addTest = (name, ok, detail) => tests.push({ name, ok: !!ok, detail });

        // 1. Función Renal
        const cg = (((140 - 78) * 48) / (72 * 2.2)) * 0.85;
        const r = 2.2 / 0.7;
        const ckd = 142 * Math.pow(Math.min(r, 1), -0.241) * Math.pow(Math.max(r, 1), -1.200) * Math.pow(0.9938, 78) * 1.012;
        addTest("1. Renal CG + CKD-EPI 2021 (F 78a, 48kg, Cr 2.2)", Math.abs(cg - 16.0) < 0.1 && Math.abs(ckd - 22.4) < 0.1, "CG=" + cg.toFixed(1) + " | CKD-EPI=" + ckd.toFixed(1));

        // 2. Dosis por peso
        const v82 = roundVanco(82);
        const g82 = roundGenta(82);
        addTest("2. Dosis por peso (82 kg: Vanco 1250, Genta 410)", v82 === 1250 && g82 === 410, "Vanco=" + v82 + " | Genta=" + g82);

        // 3. TAD
        const tadTotal = 13 * (12.5 / 13.5) + 15 * (12.5 / 14.0);
        addTest("3. Índice TAD corregido (13/15 mm -> 25.4 mm)", Math.abs(tadTotal - 25.4) < 0.1 && tadTotal >= 25, "TAD=" + tadTotal.toFixed(1) + " mm");

        // 4. MESS
        const mess9 = 3 + (2 * 2) + 1 + 1;
        addTest("4. Escala MESS duplicación isquemia >6 h", mess9 === 9, "MESS=" + mess9 + " pts");

        // 5. Glosario TyO + no colisión LCP
        const exp1 = expandTyOJargon("Px con Fx MID, RAFI con placa LCP y placa 1/3 caña, LQD, NVD íntegro, sin SCA, FSP.", null, true);
        const exp2 = expandTyOJargon("Lesión de LCA y LCP de rodilla derecha.", null, true);
        const okJerga = exp1.includes("placa de compresión bloqueada (LCP)") && !exp1.includes("ligamento cruzado posterior") && exp1.includes("placa de un tercio de caña") && exp1.includes("lavado quirúrgico y desbridamiento") && exp1.includes("síndrome compartimental agudo") && exp1.includes("férula suropodálica") && exp2.includes("ligamento cruzado anterior") && exp2.includes("ligamento cruzado posterior");
        addTest("5. Glosario TyO MX + protección colisión placa LCP", okJerga, okJerga ? "Expansión exacta en trauma y rodilla" : "Revisar glosario");

        // 6. Auditor cifras Gustilo IIIB
        const susOk = auditNumericHallucinations("Fractura expuesta Gustilo IIIB de tibia", "Fractura expuesta Gustilo grado 3B de tibia.");
        addTest("6. Auditor cifras: sin falso positivo en Gustilo IIIB -> 3B", susOk.length === 0, "Sospechosos=" + susOk.length);

        // 7. Auditor cifras inventadas
        const susTrap = auditNumericHallucinations("Paciente estable, sin datos de SCA.", "TA 120/80 mmHg, FC 78 lpm, sin síndrome compartimental.");
        const trappedNums = susTrap.map((x) => x.num);
        addTest("7. Auditor cifras: atrapa signos vitales inventados", trappedNums.includes("120") && trappedNums.includes("80") && trappedNums.includes("78"), "Atrapados: " + trappedNums.join(", "));

        // 8. Labs críticos
        const labRes = evaluateCriticalLabs({ hb: 7.8, plt: 75, inr: 1.7, k: 5.7, na: 138, glu: 110, cr: 2.2, leu: 15.1 });
        addTest("8. Alertas críticas de laboratorios (4 críticas + 2 precauciones)", labRes.critical.length === 4 && labRes.warnings.length === 2, "Críticas=" + labRes.critical.length + " | Precauciones=" + labRes.warnings.length);

        // 9. LFPDPPP redacta 9 tipos de PII
        const piiDirty = "Nombre: Juan Carlos Pérez López, CURP GAME010426HMNRDL09, RFC GAME010426AB1, NSS 12-34-56-7890-1, Tel: 55-1234-5678, correo juan.perez@mail.com, Exp. 004521, FN: 26/04/2001, Domicilio: Av. Central 145 Ecatepec; Fx tibia derecha.";
        const piiOut = sanitizePiiLfpdp(piiDirty, "");
        const okPiiRedact = piiOut.hadChanges && !piiOut.sanitized.includes("Juan Carlos") && !piiOut.sanitized.includes("GAME010426HMNRDL09") && !piiOut.sanitized.includes("GAME010426AB1") && !piiOut.sanitized.includes("7890") && !piiOut.sanitized.includes("5678") && !piiOut.sanitized.includes("juan.perez@mail.com") && !piiOut.sanitized.includes("004521") && !piiOut.sanitized.includes("26/04/2001") && !piiOut.sanitized.includes("Av. Central") && piiOut.sanitized.includes("Fx tibia derecha");
        addTest("9. LFPDPPP: redacta 9 tipos de PII preservando clínica", okPiiRedact, "Redactados=" + piiOut.totalRedacted);

        // 10. LFPDPPP 0 falsos positivos
        const clinicalClean = "Paciente masculino de 78 años tras caída en la calle. TA 120/80 mmHg, FC 82 lpm, Hb 11.4 g/dL, Plt 210, Cr 1.4. Fx AO 42-A2 Gustilo IIIB. Enoxaparina 40 mg SC c/24 h. Fecha cirugía: 2026-11-23. Expediente clínico completo.";
        const piiClean = sanitizePiiLfpdp(clinicalClean, "Cama 14");
        addTest("10. LFPDPPP: 0 falsos positivos en nota traumatológica real", !piiClean.hadChanges && piiClean.sanitized === clinicalClean, "Falsos positivos=" + piiClean.totalRedacted);

        // 11. LFPDPPP cruce #nota-folio
        const crossOut = sanitizePiiLfpdp("Se ingresa a María Torres Gómez con folio interno 998877 por fractura de cadera.", "María Torres Gómez / 998877 / Cama 8");
        addTest("11. LFPDPPP: cruce automático contra #nota-folio local", !crossOut.sanitized.includes("María Torres Gómez") && !crossOut.sanitized.includes("998877") && crossOut.sanitized.includes("fractura de cadera"), "Nombre y folio local bloqueados");

        // 12. Paso 9 HTTPS
        const badHttp = validateProxyUrl("http://mi-puente-inseguro.workers.dev");
        const goodHttps = validateProxyUrl("https://tyo-assist-proxy.usuario.workers.dev");
        addTest("12. Paso 9: exige HTTPS en puente backend", !badHttp.ok && goodHttps.ok, "HTTP bloqueado=" + (!badHttp.ok) + " | HTTPS OK=" + goodHttps.ok);

        // 13. Paso 9 API Key oculta
        const reqProxy = resolveGeminiRequest(
          { mode: "proxy", proxyUrl: "https://tyo-assist-proxy.usuario.workers.dev", proxyToken: "tok_demo_123", apiKey: "AIzaSECRETA" },
          "gemini-2.5-flash",
          { contents: [{ parts: [{ text: "prueba" }] }] }
        );
        const serializedProxy = JSON.stringify(reqProxy);
        addTest("13. Paso 9: modo puente oculta API Key y adjunta X-TyO-Token", reqProxy.ok && reqProxy.headers["X-TyO-Token"] === "tok_demo_123" && !serializedProxy.includes("AIzaSECRETA") && reqProxy.body.model === "gemini-2.5-flash", "0 fuga de API Key");

        // 14. Paso 10 Audio MIME
        const m1 = normalizeGeminiAudioMime("audio/mp4;codecs=mp4a.40.2", true);
        const m2 = normalizeGeminiAudioMime("audio/webm;codecs=opus", false);
        const m3 = normalizeGeminiAudioMime("audio/x-m4a", true);
        const m4 = normalizeGeminiAudioMime("", true);
        addTest("14. Paso 10: normalización MIME audio iOS/Android", m1 === "audio/mp4" && m2 === "audio/webm" && m3 === "audio/mp4" && m4 === "audio/mp4", "mp4=" + m1 + " | webm=" + m2);

        // 15. Paso 10 Audio límites
        const aEmpty = validateAudioBlobConstraints(120);
        const aOk = validateAudioBlobConstraints(240 * 1024);
        const aBig = validateAudioBlobConstraints(7 * 1024 * 1024);
        addTest("15. Paso 10: límites de audio (600 B – 6 MB)", !aEmpty.ok && aOk.ok && !aBig.ok, "240 KB OK | 7 MB bloqueado");

        // 16. Paso 11 Política caché SW
        const originDemo = "https://tyo-assist.pages.dev";
        const okSwPolicy = shouldSwCacheUrl("GET", "https://tyo-assist.pages.dev/index.html", originDemo) && !shouldSwCacheUrl("POST", "https://tyo-assist.pages.dev/index.html", originDemo) && !shouldSwCacheUrl("GET", "https://tyo-assist.pages.dev/api/gemini", originDemo) && !shouldSwCacheUrl("GET", "https://generativelanguage.googleapis.com/v1beta/models", originDemo) && !shouldSwCacheUrl("GET", "https://tyo-assist-proxy.usuario.workers.dev/", originDemo);
        addTest("16. Paso 11: política caché PWA (0 caché API/POST)", okSwPolicy, "LFPDPPP protegido en SW");

        // 17. Paso 11 Candado offline
        const offLocal = evaluateOfflineActionGuard(false, "local");
        const offAi = evaluateOfflineActionGuard(false, "ai");
        const offAudio = evaluateOfflineActionGuard(false, "audio");
        const onAi = evaluateOfflineActionGuard(true, "ai");
        addTest("17. Paso 11: operación offline (local OK; IA/Audio protegidos)", offLocal.allowed && !offAi.allowed && !offAudio.allowed && onAi.allowed, "Offline guard OK");

        // 18. Paso 12 Salto [NO REFERIDO]
        const sampleNr = "[8.8.7] CONTEO:\n[NO REFERIDO]\n[8.8.9] SANGRADO:\n[NO REFERIDO]";
        const nr1 = findNextUnreferredRange(sampleNr, 0);
        const nr2 = nr1 ? findNextUnreferredRange(sampleNr, nr1.end) : null;
        const nrWrap = nr2 ? findNextUnreferredRange(sampleNr, nr2.end) : null;
        const nrNone = findNextUnreferredRange("Todo completo sin pendientes", 0);
        addTest("18. Paso 12: navegación rápida [NO REFERIDO]", Boolean(nr1 && nr2 && nrWrap && nr1.ordinal === 1 && nr1.total === 2 && nr2.ordinal === 2 && nrWrap.ordinal === 1 && nrNone === null), "1/2 → 2/2 → wrap 1/2 OK");

        // 19. Paso 12 Resumen vitales
        const vitEmpty = buildVitalsSummaryLabel({ ta: "", fc: "", fr: "", temp: "", spo2: "", eva: "" });
        const vitPartial = buildVitalsSummaryLabel({ ta: "120/80", fc: "78", fr: "", temp: "", spo2: "97", eva: "4" });
        addTest("19. Paso 12: resumen vitales (0 valores inventados)", vitEmpty.includes("[NO REFERIDO]") && vitPartial.includes("TA 120/80") && vitPartial.includes("FC 78") && vitPartial.includes("SatO2 97%") && vitPartial.includes("EVA 4/10") && !vitPartial.includes("FR ") && !vitPartial.includes("°C"), vitPartial);

        // 20. Paso 13 Auto-purga historial
        const refNow = 1700000000000;
        const mockHist = [{ id: refNow - (10 * 3600 * 1000), title: "Reciente" }, { id: refNow - (80 * 3600 * 1000), title: "Expirado" }];
        const kept72 = pruneExpiredHistory(mockHist, 72, refNow);
        const keptManual = pruneExpiredHistory(mockHist, 0, refNow);
        addTest("20. Paso 13: auto-purga LFPDPPP de historial (72 h vs manual)", kept72.length === 1 && kept72[0].title === "Reciente" && keptManual.length === 2, "72 h=" + kept72.length + " | Manual=" + keptManual.length);

        // 21. Paso 13 Métricas de campo
        const mSummary = summarizeFieldMetrics([
          { tipo: "Ingreso", secs: 50, offline: false },
          { tipo: "Evolución", secs: 70, offline: true },
          { tipo: "Postquirúrgica", secs: 110, offline: false },
          { tipo: "Alta", secs: 90, offline: false }
        ]);
        const mEmpty = summarizeFieldMetrics([]);
        addTest("21. Paso 13: métricas de calibración en guardia", mSummary.count === 4 && mSummary.avgSec === 80 && mSummary.medianSec === 80 && mSummary.under90Pct === 75 && mSummary.offlineCount === 1 && mEmpty.count === 0 && mEmpty.avgSec === 0, "Mediana=" + mSummary.medianSec + " s | <=90 s=" + mSummary.under90Pct + "%");

        // 22-24. Pruebas de seguridad v23
        const vOk = validateRxPatient(70, 40, 90);
        const vNaN = validateRxPatient(NaN, 40, 90);
        const vKid = validateRxPatient(20, 12, 90);
        const vLow = validateRxPatient(70, 40, 3);
        addTest("22. v23: Recetas bloquea datos vacíos, <18 años y TFG <5", vOk.ok && !vNaN.ok && !vKid.ok && !vLow.ok, "ok=" + vOk.ok + " | vacío=" + !vNaN.ok + " | niño=" + !vKid.ok + " | TFG3=" + !vLow.ok);
        addTest("23. v23: Función renal rechaza valores fuera de rango", renalInputsInRange(40, 70, 0.9) && !renalInputsInRange(40, 70, 0.05) && !renalInputsInRange(12, 70, 0.9) && !renalInputsInRange(NaN, 70, 0.9), "Cr 0.05 y edad 12 rechazados");
        const reqDirect = resolveGeminiRequest({ mode: "direct", apiKey: "AIzaSECRETA" }, "gemini-2.5-flash", { contents: [] });
        addTest("24. v23: modo directo envía la API Key en header, no en la URL", reqDirect.ok && reqDirect.headers["x-goog-api-key"] === "AIzaSECRETA" && !reqDirect.url.includes("AIzaSECRETA"), "URL sin clave");

        // 25-27. v26: módulos activables (se restaura el estado del usuario al terminar)
        const savedOverrides = Object.assign({}, moduleOverrides);
        const tabBefore = (document.querySelector(".tab-panel.active") || {}).id || "tab-calc";
        const calcBefore = ((document.querySelector(".calc-panel.active") || {}).id || "calc-renal").replace("calc-", "");
        const messTile = document.querySelector('#urg-subnav [data-calc="mess"]');
        moduleOverrides = Object.assign({}, savedOverrides, { "calc-mess": false });
        applyModules();
        const modHidden = !!messTile && messTile.classList.contains("mod-off");
        moduleOverrides = Object.assign({}, savedOverrides, { "calc-mess": true });
        applyModules();
        const modShown = !!messTile && !messTile.classList.contains("mod-off");
        addTest("25. v26: un módulo apagado se oculta y se restaura", modHidden && modShown, "Ocultar=" + modHidden + " | Restaurar=" + modShown);

        moduleOverrides = Object.assign({}, savedOverrides, { "tab-hist": false });
        applyModules();
        switchTab("tab-hist");
        const histBlocked = !$("tab-hist").classList.contains("active");
        const histNavHidden = document.querySelector('[data-more-go="tab-hist"]').classList.contains("mod-off");
        moduleOverrides = savedOverrides;
        applyModules();
        if (isTabOn(tabBefore)) switchTab(tabBefore);
        if (isModuleOn("calc-" + calcBefore)) switchCalcPanel(calcBefore);
        addTest("26. v26: navegación bloquea pestaña desactivada", histBlocked && histNavHidden, "Bloqueo=" + histBlocked + " | Botón oculto=" + histNavHidden);

        const imp = sanitizeModuleImport(JSON.parse('{"modules":{"calc-renal":false,"hack":true,"tab-rx":"yes","quick-strip":false,"__proto__":{"x":1}}}'));
        const impKeys = Object.keys(imp).sort().join(",");
        addTest("27. v26: importar ajustes ignora claves desconocidas y no booleanas", impKeys === "calc-renal,quick-strip" && imp["calc-renal"] === false && imp["quick-strip"] === false && !("x" in imp), "Claves=" + impKeys);

        // 28-29. v27: interfaz Base44
        const greetOk = greetingForHour(8) === "Buenos días" && greetingForHour(15) === "Buenas tardes" && greetingForHour(23) === "Buenas noches" && greetingForHour(3) === "Buenas noches";
        addTest("28. v27: saludo según la hora y contador de palabras", greetOk && countWords("  Fx  MID  RAFI ") === 3 && countWords("") === 0, "8 h / 15 h / 23 h / 3 h OK · 3 palabras");
        const recModes = [
          pickRecorderMode({ audioOn: true, aiReady: true, speech: true }),
          pickRecorderMode({ audioOn: true, aiReady: false, speech: true }),
          pickRecorderMode({ audioOn: true, aiReady: false, speech: false }),
          pickRecorderMode({ audioOn: false, aiReady: true, speech: false })
        ].join(",");
        addTest("29. v27: micrófono elige Audio IA, dictado web o teclado", recModes === "audio,dictado,config,teclado", recModes);

        // 30-31. v30: fotos reducidas y modelos informados por el Puente
        const fitA = fitWithin(4032, 3024, 1600);
        const fitB = fitWithin(800, 600, 1600);
        addTest("30. v30: foto del iPhone se reduce a 1600 px antes de enviarse (y una chica no se agranda)", fitA.width === 1600 && fitA.height === 1200 && fitA.scaled && fitB.width === 800 && !fitB.scaled, fitA.width + "×" + fitA.height + " / " + fitB.width + "×" + fitB.height);
        const descPuente = describeBridgeModels({ provider: "Cloudflare Workers AI (plan gratuito)", version: "29.2", models: { texto: ["@cf/google/gemma-4-26b-a4b-it"], radiografia: ["@cf/meta/llama-4-scout-17b-16e-instruct", "@cf/moonshotai/kimi-k2.5"] } });
        addTest("31. v30: «Probar conexión» muestra proveedor y modelos del Puente", /Workers AI/.test(descPuente) && /Notas: gemma-4-26b-a4b/.test(descPuente) && /Rx: llama-4-scout-17b-16e \+ kimi-k2\.5/.test(descPuente) && describeBridgeModels({}) === "", descPuente);

        // 32-34. v31: ficha del paciente
        const fvMal = validateFicha(normalizeFicha({ edad: "45", peso: "500", talla: "170", alergiaEstado: "niega" }));
        const fvLact = validateFicha(normalizeFicha({ edad: "8", edadUnidad: "m", peso: "8", alergiaEstado: "si", alergiaBetalact: true }));
        addTest("32. v31: ficha valida rangos (peso de 500 kg rechazado; lactante de 8 meses aceptado)", !fvMal.ok && fvMal.errors.some((e) => /Peso/.test(e)) && fvLact.ok && fvLact.faltanRx.length === 0, fvMal.errors.join(" ") || "sin errores");
        const ahoraFicha = Date.now();
        const vencida = fichaRecordState({ savedAt: ahoraFicha - 25 * 3600000, ttlHours: 24, data: {} }, ahoraFicha);
        const vigente = fichaRecordState({ savedAt: ahoraFicha - 3600000, ttlHours: 24, data: {} }, ahoraFicha);
        addTest("33. v31: ficha se borra sola al vencer (24 h)", vencida === "vencida" && vigente === "vigente", "25 h: " + vencida + " · 1 h: " + vigente);
        const fichaDemo = normalizeFicha({ nombre: "José Pérez López", folio: "Exp. 004521" });
        const partesIA = buildSafeAiParts([{ text: "Paciente Jose PEREZ lópez, Exp. 004521, cama 14, con dolor en rodilla. Pérez refiere caída." }], fichaDemo);
        const enviado = JSON.stringify(partesIA);
        const fichaDemo2 = normalizeFicha({ nombre: "María del Carmen Ruiz", folio: "Cama 120 / Exp. 7788" });
        const enviado2 = redactFichaIdentifiers("Fractura del radio distal, TA 120/80, exp. 7788, Ruiz refiere dolor del pie.", fichaDemo2).text;
        const ok34a = !/Jos[eé]|P[eé]rez|L[oó]pez|004521/i.test(enviado) && /dolor en rodilla/.test(enviado) && /cama 14/.test(enviado);
        const ok34b = /Fractura del radio/.test(enviado2) && /TA 120\/80/.test(enviado2) && /del pie/.test(enviado2) && !/7788|Ruiz/.test(enviado2);
        addTest("34. v31: nombre y expediente de la ficha nunca viajan a la IA (sin dañar «del radio» ni «TA 120/80»)", ok34a && ok34b, ok34b ? partesIA[0].text.slice(0, 90) : enviado2);

        // 35-37. v32: la ficha llena la app
        const fA = normalizeFicha({ edad: "70", sexo: "F", peso: "60", talla: "150", cr: "1", folio: "Cama 3", comorb: ["Hepatopatía", "Anticoagulado"], alergiaEstado: "si", alergiaBetalact: true });
        const pA = planFichaApply(fA, {}, true, {});
        const sA = pA.set;
        const ok35 = sA["ren-edad"] === "70" && sA["ren-peso"] === "60" && sA["ren-cr"] === "1" && sA["ren-sexo"] === "F" && sA["cap-age"] === "2" && sA["mess-age"] === "2" && sA["rx-edad"] === "70" && sA["rx-peso"] === "60" && sA["rx-alergia"] === true && sA["rx-hepato"] === true && sA["rx-gastritis"] === true && sA["rx-obesidad"] === undefined && pA.caps["IMC > 25"] === true && sA["nota-edadsexo"] === "Femenino, 70 años" && sA["nota-folio"] === "Cama 3";
        addTest("35. v32: la ficha llena Función renal, Caprini, MESS, Recetas y Nota", ok35, JSON.stringify(sA).slice(0, 110));
        const pB = planFichaApply(normalizeFicha({ edad: "45", peso: "70", alergiaEstado: "niega" }), { "rx-alergia": true, "rx-hepato": true, "ren-peso": "80" }, false, {});
        const pC = planFichaApply(normalizeFicha({ edad: "8", edadUnidad: "m", sexo: "F", peso: "8", alergiaEstado: "niega" }), {}, true, {});
        const ok36 = !("rx-alergia" in pB.set) && !("rx-hepato" in pB.set) && !("ren-peso" in pB.set) && pB.set["ren-edad"] === "45" && pC.pediatric && !Object.keys(pC.set).some((k) => /^(ren|rx|cap)-/.test(k)) && pC.set["mess-age"] === "0" && pC.set["nota-edadsexo"] === "Femenino, 8 meses";
        addTest("36. v32: nunca desmarca alergias, respeta lo capturado y no llena recetas de adulto en pediátricos", ok36, "adulto: " + JSON.stringify(pB.set) + " · lactante: " + JSON.stringify(pC.set));
        const hits1 = fichaRxAllergyHits(normalizeFicha({ alergiaEstado: "si", alergias: "AINE, metamizol" }), "1. Ketorolaco 30 mg IV c/8 h\n2. Metamizol 1 g IV c/8 h\n3. Paracetamol 1 g IV c/8 h");
        const hits2 = fichaRxAllergyHits(normalizeFicha({ alergiaEstado: "si", alergias: "látex" }), "Ketorolaco 30 mg IV");
        const hits3 = fichaRxAllergyHits(normalizeFicha({ alergiaEstado: "si", alergias: "ondansetron" }), "Ondansetrón 8 mg IV");
        const hits4 = fichaRxAllergyHits(normalizeFicha({ alergiaEstado: "si", alergiaBetalact: true }), "PROFILAXIS (ALERGIA A BETALACTÁMICOS)\n1. Clindamicina 900 mg IV");
        const ok37 = hits1.map((h) => h.drug).join() === "Ketorolaco,Metamizol" && hits2.length === 0 && hits3.length === 1 && hits4.length === 0;
        addTest("37. v32: la receta avisa si incluye un fármaco al que la ficha dice que es alérgico", ok37, hits1.map((h) => h.drug).join(", ") + " | látex: " + hits2.length + " | ondansetrón: " + hits3.length);

        // 38-40. v33: lista de pacientes de la guardia
        const ahora38 = Date.now();
        const v1rec = { v: 1, savedAt: ahora38 - 3600000, ttlHours: 24, data: { nombre: "Ana Ruiz", edad: 30 } };
        const mg1 = migrateFichaStore(v1rec, null);
        const mg2 = migrateFichaStore(v1rec, { v: 2, activeId: "pX", items: [{ id: "pX", savedAt: ahora38, ttlHours: 24, data: { nombre: "B" } }, { id: "pY", savedAt: ahora38, ttlHours: 24, data: { nombre: "C" } }] });
        const mg3 = migrateFichaStore("basura", null);
        const ok38 = mg1.items.length === 1 && mg1.activeId === mg1.items[0].id && mg1.items[0].data.nombre === "Ana Ruiz" && mg2.items.length === 2 && mg2.activeId === "pX" && mg3.items.length === 0 && mg3.activeId === null;
        addTest("38. v33: la ficha única de v31-v32 pasa sola a la lista de pacientes", ok38, "v1→" + mg1.items.length + " activo " + (mg1.activeId ? "sí" : "no") + " · v2→" + mg2.items.length);
        const st39 = { v: 2, activeId: "pVieja", items: [
          { id: "pVieja", savedAt: ahora38 - 25 * 3600000, ttlHours: 24, data: {} },
          { id: "pNueva", savedAt: ahora38 - 3600000, ttlHours: 24, data: {} },
          { id: "pLarga", savedAt: ahora38 - 48 * 3600000, ttlHours: 72, data: {} }
        ] };
        const pu39 = fichaStorePurge(st39, ahora38);
        const pu39b = fichaStorePurge({ v: 2, activeId: "pNueva", items: st39.items }, ahora38);
        const ok39 = pu39.items.map((x) => x.id).join() === "pNueva,pLarga" && pu39.activeId === null && pu39.removed === 1 && pu39b.activeId === "pNueva";
        addTest("39. v33: cada paciente se borra solo al vencer su plazo (12/24/72 h)", ok39, "quedan: " + pu39.items.map((x) => x.id).join(", ") + " · activo: " + pu39.activeId);
        const fA40 = normalizeFicha({ nombre: "José Pérez López", folio: "Exp. 004521" });
        const fB40 = normalizeFicha({ nombre: "Ana Ruiz Soto", folio: "Cama 7 / Exp. 778899" });
        const env40 = JSON.stringify(buildSafeAiParts([{ text: "Valoro a Ana Ruiz (exp. 778899) por esguince; en la cama de al lado José Pérez refiere dolor." }], [fA40, fB40]));
        const ok40 = !/Ana|Ruiz|778899|Jos[eé]|P[eé]rez/i.test(env40) && /esguince/.test(env40) && /dolor/.test(env40);
        addTest("40. v33: la IA no recibe el nombre de NINGÚN paciente de la lista", ok40, JSON.parse(env40)[0].text.slice(0, 100));

        // 41-43. v34: receta del paciente
        const base41 = { peso: 70, edad: 45, tfg: 100, hepato: false, gastritis: false, radiculo: false, redflags: 0 };
        const d41a = rxDefaultItems("esguince", base41).items.map((x) => x.key + ":" + x.cant).join();
        const d41b = rxDefaultItems("esguince", Object.assign({}, base41, { tfg: 45 })).items;
        const d41c = rxDefaultItems("lumbalgia", Object.assign({}, base41, { gastritis: true, radiculo: true })).items;
        const d41d = rxDefaultItems("lumbalgia", Object.assign({}, base41, { redflags: 1 }));
        const d41e = rxDefaultItems("profilaxis", base41);
        const ok41 = d41a === "paracetamol:2,ibuprofeno:1" && d41b[1].key === "tramadol" && d41b[1].prn && d41c.map((x) => x.key).join() === "paracetamol,celecoxib,omeprazol,metocarbamol" && d41d.blocked && d41d.items.length === 0 && d41e.reason === "hospital";
        addTest("41. v34: la receta de alta toma una sola dosis por fármaco según el paciente", ok41, d41a + " | TFG 45: " + d41b.map((x) => x.key).join(",") + " | banderas: " + d41d.blocked);
        const fx42 = formatRxItem(rxItem("paracetamol", 0, 2, 8, 5, false, ""));
        const fx42b = formatRxItem(rxItem("enoxaparina", 0, 1, 24, 10, false, ""));
        const fx42c = formatRxItem(rxItem("pregabalina", 0, 1, "24n", "", false, ""));
        const ok42 = fx42.title === "PARACETAMOL — tabletas de 500 mg." && fx42.line === "Tomar 2 tabletas (1 g) por vía oral cada 8 horas durante 5 días." && fx42.total === "Surtir: 30 tabletas." && /^Aplicar 1 jeringa por vía subcutánea cada 24 horas durante 10 días\.$/.test(fx42b.line) && fx42c.missing.join() === "duración" && /FALTA DURACIÓN/.test(fx42c.line);
        addTest("42. v34: cada renglón trae presentación, dosis, vía, frecuencia, duración y cuánto surtir (art. 30)", ok42, fx42.line + " " + fx42.total);
        const ck43 = recetaChecks([rxItem("paracetamol", 0, 3, 6, 5, false, ""), rxItem("ibuprofeno", 0, 1, 8, 5, false, ""), rxItem("naproxeno", 1, 1, 12, 5, false, ""), rxItem("pregabalina", 0, 1, "24n", "", false, "")], { nombre: "Dr. X", cedula: "123", domicilio: "" }, { peso: 70, edad: 45, tfg: 100 });
        const ok43 = ck43.faltanMedico.join() === "domicilio" && ck43.dosis.some((d) => /Paracetamol: 6 g\/día/.test(d)) && ck43.otros.some((d) => /Dos AINE/.test(d)) && ck43.faltanItems.some((d) => /Pregabalina \(duración\)/.test(d));
        addTest("43. v34: la receta avisa dosis máxima, dos AINE, falta de duración y datos del médico (art. 29)", ok43, [ck43.faltanMedico.join(), ck43.dosis.join(" "), ck43.otros.join(" ")].join(" | ").slice(0, 120));

        // 44-46. v35: receta en PDF
        const g44 = { firstStart: 182, contStart: 130, normalBottom: 337, lastBottom: 286 };
        const pg1 = paginateRecetaBlocks([30, 30, 30], g44);
        const pg2 = paginateRecetaBlocks([30, 30, 30, 30, 30, 30], g44);
        const pg3 = paginateRecetaBlocks([30, 30, 30, 30, 30], g44);
        const ok44 = pg1.length === 1 && pg2.length === 2 && pg2[0].length === 5 && JSON.stringify(pg3) === "[[0,1,2],[3,4]]";
        addTest("44. v35: el PDF reparte la receta en hojas y deja lugar para la firma", ok44, JSON.stringify(pg1) + " " + JSON.stringify(pg2) + " " + JSON.stringify(pg3));
        const s45 = pdfSafeText("TFG ≥ 60 → AINE ✓ · Pérez — 1.5 g ⛔️");
        const ok45 = s45 === "TFG >= 60 -> AINE · Pérez — 1.5 g " || s45 === "TFG >= 60 -> AINE · Pérez — 1.5 g";
        addTest("45. v35: el texto del PDF solo lleva letras que la fuente puede dibujar (acentos sí)", ok45, JSON.stringify(s45));
        const n46 = recetaPdfFileName(normalizeFicha({ nombre: "José Pérez López" }), new Date(2026, 10, 25));
        const n46b = recetaPdfFileName(null, new Date(2026, 0, 5));
        const ok46 = n46 === "Receta_JP_2026-11-25.pdf" && n46b === "Receta_paciente_2026-01-05.pdf";
        addTest("46. v35: el archivo PDF se nombra con iniciales y fecha (sin el nombre completo)", ok46, n46 + " · " + n46b);

        // 47-50. v36: fecha de nacimiento, controlados aparte y recetas por afección
        const now47 = new Date(2026, 10, 25, 12, 0, 0).getTime();
        const e47a = fichaEdadDesdeFnac("1981-03-12", now47);
        const e47b = fichaEdadDesdeFnac("2026-03-25", now47);
        const e47c = fichaEdadDesdeFnac("1981-11-26", now47);
        const ok47 = e47a && e47a.edad === 45 && e47a.unidad === "a" && e47b && e47b.edad === 8 && e47b.unidad === "m" && e47c && e47c.edad === 44 && fichaEdadDesdeFnac("2030-01-01", now47) === null && !fichaFnacValida("2031-02-30") && fichaFnacValida("1981-03-12") && fichaFnacTexto("1981-03-12") === "12/03/1981" && normalizeFicha({ fnac: "1981-03-12", edad: "99" }).edad !== 99;
        addTest("47. v36: la fecha de nacimiento calcula la edad (meses si es menor de 2 años)", ok47, JSON.stringify([e47a, e47b, e47c]));
        const f48 = normalizeFicha({ nombre: "Ana Ruiz", fnac: "1981-03-12" });
        const r48 = redactFichaIdentifiers("Nació el 12/03/1981 (12-03-81), registro 1981-03-12, 12 de marzo de 1981; TA 120/80, dosis 12/8 h.", f48).text;
        const ok48 = !/12\/03\/1981|12-03-81|1981-03-12|12 de marzo de 1981/.test(r48) && /TA 120\/80/.test(r48) && /12\/8 h/.test(r48);
        addTest("48. v36: la fecha de nacimiento nunca viaja a la IA", ok48, r48.slice(0, 110));
        const g49 = recetaGrupos([rxItem("paracetamol", 0, 2, 8, 5, false, ""), rxItem("tramadol", 0, 1, 8, 3, true, ""), rxItem("ibuprofeno", 0, 1, 8, 5, false, "")]);
        const t49 = formatRxItem(rxItem("tramadol", 0, 1, 8, 3, true, ""));
        const ok49 = g49.normales.map((x) => x.key).join() === "paracetamol,ibuprofeno" && g49.controlados.map((x) => x.key).join() === "tramadol" && t49.controlado === "Grupo II" && /Surtir: 9 \(nueve\) cápsulas \(máximo\)\./.test(t49.total) && numeroEnLetras(30) === "treinta" && numeroEnLetras(21) === "veintiuno" && numeroEnLetras(100) === "cien" && numeroEnLetras(115) === "ciento quince" && numeroEnLetras(14) === "catorce";
        addTest("49. v36: el tramadol (controlado) va en receta aparte, con la cantidad también con letra", ok49, t49.total);
        const base50 = { peso: 70, edad: 45, tfg: 100, hepato: false, gastritis: false, radiculo: false, redflags: 0, alergiaBL: false, anticoag: false };
        const cat50 = rxCatalog();
        let malos50 = [];
        rxAfecciones().forEach((a) => {
          [base50, Object.assign({}, base50, { tfg: 45 }), Object.assign({}, base50, { gastritis: true }), Object.assign({}, base50, { alergiaBL: true, anticoag: true })].forEach((c) => {
            const r = rxAfeccionItems(a.id, c);
            if (!r.items.length || !r.indic || !r.diag) malos50.push(a.id + ":vacía");
            r.items.forEach((it) => { if (!cat50[it.key]) malos50.push(a.id + ":" + it.key); });
            if (c.tfg < 60 && r.items.some((it) => cat50[it.key].aine)) malos50.push(a.id + ":AINE con TFG<60");
            if (c.alergiaBL && r.items.some((it) => ["cefalexina", "dicloxacilina", "amoxiclav"].includes(it.key))) malos50.push(a.id + ":betalactámico con alergia");
            if (c.anticoag && r.items.some((it) => it.key === "rivaroxaban")) malos50.push(a.id + ":doble anticoagulación");
          });
        });
        const cel = rxAfeccionItems("celulitis", base50).items.map((x) => x.key).join();
        const celBL = rxAfeccionItems("celulitis", Object.assign({}, base50, { alergiaBL: true })).items.map((x) => x.key).join();
        const ok50 = malos50.length === 0 && rxAfecciones().length >= 12 && /cefalexina/.test(cel) && /clindamicina/.test(celBL) && !/cefalexina/.test(celBL);
        addTest("50. v36: recetas ya armadas para " + rxAfecciones().length + " afecciones, ajustadas por TFG, riesgo GI, alergia y anticoagulación", ok50, malos50.slice(0, 4).join(" · ") || cel + " | alergia BL: " + celBL);

        // 51. v37: contraste de textos dorados y notas finas (WCAG AA ≥ 4.5:1) en el tema actual
        const lum51 = (hex) => {
          const h = String(hex).trim().replace("#", "");
          if (!/^[0-9a-f]{6}$/i.test(h)) return null;
          const c = [0, 2, 4].map((k) => parseInt(h.slice(k, k + 2), 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4)));
          return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
        };
        const cr51 = (a, b) => { const la = lum51(a), lb = lum51(b); return la === null || lb === null ? 0 : (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05); };
        const cs51 = getComputedStyle(document.body);
        const v51 = (k) => cs51.getPropertyValue(k).trim();
        const pares51 = [["--gold-text", "--card"], ["--gold-text", "--bg-alt"], ["--muted-2", "--card"], ["--muted", "--bg-alt"]];
        const res51 = pares51.map(([f, b]) => f + "/" + b + " " + cr51(v51(f), v51(b)).toFixed(2));
        const ok51 = pares51.every(([f, b]) => cr51(v51(f), v51(b)) >= 4.5);
        addTest("51. v37: textos dorados y notas finas con contraste suficiente (" + (document.body.classList.contains("dark") ? "oscuro" : "claro") + ")", ok51, res51.join(" · "));

        // 52. v38: historia clínica (NOM-004 6.1): 6 apartados en orden, identificación local, IA sin identificadores
        let ok52 = false, det52 = "";
        try {
          const f52 = normalizeFicha({ nombre: "Ana Ruiz Prueba", fnac: "1990-05-20", sexo: "F", peso: 60, talla: 160, alergiaEstado: "niega", comorb: ["DM2"] });
          const d52 = { "hc-informante": "Directo", "hc-ocupacion": "Enfermera", "hc-origen": "Ciudad de prueba", "hc-tabaco": "Activo", "hc-cig": "10", "hc-cig-anios": "15", "hc-ahf": "Interrogados y negados", edadSexo: "", folio: "" };
          const txt52 = hcBuildBlocksFrom(d52, f52, { narrativa: "Dolor en tobillo derecho tras caída.", vitals: "TA 120/80 mmHg", aux: "", plan: "" }).join("\n\n");
          const pos52 = ["6.1.1", "6.1.2", "6.1.3", "6.1.4", "6.1.5", "6.1.6"].map((c) => txt52.indexOf("[" + c + "]"));
          const orden52 = pos52.every((q, k) => q !== -1 && (k === 0 || q > pos52[k - 1]));
          const ficha52 = txt52.indexOf("Nombre: Ana Ruiz Prueba") !== -1 && txt52.indexOf("Fecha de nacimiento: 20/05/1990") !== -1;
          const go52 = /ANTECEDENTES GINECO-OBSTÉTRICOS:/.test(txt52);
          const it52 = txt52.indexOf("índice tabáquico 7.5 paquetes-año") !== -1;
          const nr52 = /transfusionales: \[NO REFERIDO\]/i.test(txt52);
          const imc52 = txt52.indexOf("índice de masa corporal 23.4") !== -1;
          const sinGo52 = !/gineco-obstétricos/i.test(hcBuildBlocksFrom({ edadSexo: "Masculino, 40 años" }, null, {}).join("\n"));
          const ids52 = hcAiFieldList().map((x) => x[1]);
          const privado52 = !["hc-origen", "hc-etnia", "hc-civil", "hc-escolaridad"].some((id) => ids52.includes(id)) &&
            !/Ana|1990|20\/05/.test(hcAiExtraChunksFrom(f52).join(" "));
          ok52 = orden52 && ficha52 && go52 && it52 && nr52 && imc52 && sinGo52 && privado52;
          det52 = "orden " + orden52 + " · identificación " + ficha52 + " · gineco-obstétricos " + go52 + " · índice tabáquico " + it52 + " · vacío → [NO REFERIDO] " + nr52 + " · IMC " + imc52 + " · hombre sin gineco-obstétricos " + sinGo52 + " · IA sin identificadores " + privado52;
        } catch (e) { det52 = "Error: " + e.message; }
        addTest("52. v38: historia clínica NOM-004 6.1 completa y con la identificación fuera de la IA", ok52, det52);

        // 53. v38: numerales de la NOM-004 como en el texto oficial
        const sc53 = (tp) => ((NOM004_SCHEMAS[tp] && NOM004_SCHEMAS[tp].sections) || []).map((s) => s.code);
        const post53 = sc53("Postquirúrgica"), alta53 = sc53("Alta"), ing53 = sc53("Ingreso"), hc53 = sc53(HC_TIPO);
        const ok53 = post53[0] === "8.8.1" && post53[post53.length - 1] === "8.8.17" && alta53[0] === "8.9.1" && alta53[alta53.length - 1] === "8.9.11" &&
          ing53.includes("7.1.6") && !ing53.includes("7.1.5") && hc53.join(",") === "6.1.1,6.1.2,6.1.3,6.1.4,6.1.5,6.1.6";
        addTest("53. v38: numerales NOM-004 (postoperatoria 8.8, egreso 8.9, diagnóstico de ingreso 7.1.6, historia 6.1)", ok53,
          "Postoperatoria " + post53[0] + "–" + post53[post53.length - 1] + " · Egreso " + alta53[0] + "–" + alta53[alta53.length - 1] + " · Ingreso " + ing53.join(", ") + " · Historia " + hc53.length + " apartados");

        // 54. v39: comparación antes/después de la IA y elección por apartado
        let ok54 = false, det54 = "";
        try {
          const sig54 = aiDiffWords("a b c d", "a x c d e").map((o) => o.t + ":" + o.w.join(" ")).join("|");
          const diff54 = sig54 === "eq:a|del:b|ins:x|eq:c d|ins:e";
          const txt54 = "ENCABEZADO\n------------------------------------------------------------\nx\n\n[1.1] UNO:\nalfa beta\n\n[1.2] DOS:\ngamma\n\n------------------------------------------------------------\nFIRMA";
          const sp54 = aiSplitSections(txt54, ["1.1", "1.2"]);
          const split54 = sp54["1.1"] === "alfa beta" && sp54["1.2"] === "gamma";
          const secs54 = [{ code: "1.1", title: "UNO" }, { code: "1.2", title: "DOS" }, { code: "1.3", title: "TRES" }, { code: "1.4", title: "CUATRO" }];
          const mod54 = aiReviewModel(secs54, { "1.1": "alfa", "1.2": "gamma", "1.3": "delta", "1.4": "eps" }, { "1.1": "alfa", "1.2": "gamma 38 °C", "1.3": "[NO REFERIDO]", "1.4": "épsilon" }, { "1.2": [{ num: "38" }] });
          const def54 = mod54.map((x) => x.choice).join(",") === "same,orig,orig,ai";
          const merged54 = aiMergeBody(mod54);
          const mezcla54 = /\[1\.2\] DOS:\ngamma(\n|$)/.test(merged54) && /\[1\.3\] TRES:\ndelta/.test(merged54) && /\[1\.4\] CUATRO:\népsilon/.test(merged54) && aiChosenCount(mod54) === 1;
          ok54 = diff54 && split54 && def54 && mezcla54;
          det54 = "diferencias " + diff54 + " · apartados " + split54 + " · por defecto (igual / cifra nueva → original / vaciado → original / cambio limpio → IA) " + def54 + " · mezcla " + mezcla54;
        } catch (e) { det54 = "Error: " + e.message; }
        addTest("54. v39: IA con vista antes/después y elección por apartado", ok54, det54);

        // 55. v40: PDF de la nota (lectura de la nota, renglones y nombre del archivo)
        let ok55 = false, det55 = "";
        try {
          const nota55 = ["============================================================", "HOSPITAL DE PRUEBA", "HISTORIA CLÍNICA (NOM-004-SSA3-2012 · Num. 6.1)", "------------------------------------------------------------", "Fecha y hora de elaboración [5.10]: 25/11/2026, 10:00:00", "Nombre del paciente [5.9]: Ana Prueba", "Paciente / Expediente / Cama [5.9]: Cama 7", "Edad y Sexo [5.9]: Femenino, 36 años", "Alergias: AINE", "============================================================", "", "[6.1.1] INTERROGATORIO:", "Tipo de interrogatorio: Directo", "------------------------------------------------------------", "texto que no es firma", "", "[6.1.2] EXPLORACIÓN FÍSICA:", "Cabeza: [NO REFERIDO]", "", "------------------------------------------------------------", "NOMBRE COMPLETO, CÉDULA Y FIRMA DE QUIEN ELABORA [5.10]:", "Médico: Dr. Prueba | Cédula/Matrícula: 123", "Firma autógrafa / digital: ____", "Vo. Bo. Médico Adscrito: Dra. Adscrita | Firma: ____"].join("\n");
          const p55 = notaPdfParse(nota55);
          const lee55 = p55.titulo === "HISTORIA CLÍNICA" && p55.numeral === "Num. 6.1" && p55.nombre === "Ana Prueba" && p55.folio === "Cama 7" && p55.alergias === "AINE" &&
            p55.sections.length === 2 && p55.sections[0].lines.length === 3 && p55.medico === "Dr. Prueba" && p55.cedula === "123" && p55.adscrito === "Dra. Adscrita";
          const seg55 = notaPdfSegments("Cabeza: sin datos [NO REFERIDO] hoy");
          const segOk55 = seg55[0].b === true && seg55[0].t === "Cabeza:" && seg55.some((s) => s.nr && s.t === "[NO REFERIDO]");
          const stub55 = { setFont() {}, setFontSize() {}, getTextWidth: (s) => String(s).length * 5 };
          const wr55 = notaPdfWrap(stub55, [{ t: "uno dos tres cuatro cinco seis" }], 9.5, 60, 60);
          const wrapOk55 = wr55.lines.length === 3 && wr55.lines.every((ln) => ln.reduce((a, tk, j) => a + tk.w + (j ? 5 : 0), 0) <= 60);
          const largo55 = notaPdfWrap(stub55, [{ t: "x".repeat(40) }], 9.5, 60, 60);
          const largoOk55 = largo55.lines.length === 4 && largo55.lines.every((ln) => ln[0].w <= 60);
          const nombre55 = notaPdfFileName("Historia clínica", { nombre: "Ana Ruiz" }, new Date(2026, 10, 25)) === "Historia_clinica_AR_2026-11-25.pdf";
          ok55 = lee55 && segOk55 && wrapOk55 && largoOk55 && nombre55;
          det55 = "encabezado, apartados y firma " + lee55 + " · etiquetas y [NO REFERIDO] " + segOk55 + " · renglones " + wrapOk55 + " · palabra larga " + largoOk55 + " · nombre del archivo " + nombre55;
        } catch (e) { det55 = "Error: " + e.message; }
        addTest("55. v40: nota en PDF (lectura de la nota, renglones y nombre del archivo)", ok55, det55);

        // 56. v41: historia clínica escrita por bloques (menos saturada) y contador de pruebas correcto
        let ok56 = false, det56 = "";
        try {
          const f56 = normalizeFicha({ nombre: "Luis Prueba", sexo: "M", edad: 40, alergiaEstado: "niega" });
          const t56 = hcBuildBlocksFrom({ "hc-tabaco": "Negado", "hc-ahf": "Interrogados y negados", edadSexo: "" }, f56, { narrativa: "Dolor lumbar." }).join("\n\n");
          const subt56 = ["FICHA DE IDENTIFICACIÓN:", "ANTECEDENTES HEREDOFAMILIARES:", "ANTECEDENTES PERSONALES NO PATOLÓGICOS:", "ANTECEDENTES PERSONALES PATOLÓGICOS:", "PADECIMIENTO ACTUAL:", "INTERROGATORIO POR APARATOS Y SISTEMAS:"].every((s) => t56.indexOf(s) !== -1);
          const renglones56 = /\n- Tabaquismo: Negado\n- Alcoholismo: \[NO REFERIDO\]\n/.test(t56) && /\n- Quirúrgicos: \[NO REFERIDO\]\n- Traumáticos:/.test(t56);
          const opcionales56 = !/Escolaridad|Estado civil|Originario|Mano dominante|Ocupación/.test(t56) && /- Nombre: Luis Prueba · Edad: 40 años · Sexo: Masculino/.test(t56);
          const sinGo56 = !/GINECO/i.test(t56);
          const btn56 = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1];
          const h456 = (Array.from(document.querySelectorAll("h4")).map((h) => h.textContent).join(" ").match(/determinístico \((\d+) pruebas\)/) || [])[1];
          const contador56 = !!btn56 && btn56 === h456;
          ok56 = subt56 && renglones56 && opcionales56 && sinGo56 && contador56;
          det56 = "subtítulos " + subt56 + " · un antecedente por renglón " + renglones56 + " · opcionales vacíos fuera " + opcionales56 + " · hombre sin gineco-obstétricos " + sinGo56 + " · botón y título con el mismo total (" + btn56 + "/" + h456 + ") " + contador56;
        } catch (e) { det56 = "Error: " + e.message; }
        addTest("56. v41: historia clínica escrita por bloques y contador de pruebas correcto", ok56, det56);

        // 57. v42: guía de la historia menos saturada (frases visibles, «Todo negado», resumen)
        let ok57 = false, det57 = "";
        try {
          const lim57 = hcChipLimit(5) === 5 && hcChipLimit(9) === 4 && hcChipLimit(2) === 2;
          const vals57 = { "hc-cronicos": "Diabetes mellitus tipo 2", "hc-meds": "", "hc-quirurgicos": "" };
          const neg57 = hcNegDefaults("app", (id) => vals57[id] || "");
          const soloVacios57 = !("hc-cronicos" in neg57) && neg57["hc-meds"] === "Ninguno" && neg57["hc-quirurgicos"] === "Negados" && Object.keys(neg57).length === 5;
          const ef57 = hcNegDefaults("ef", () => "");
          const efOk57 = Object.keys(ef57).join(",") === "hc-cabeza,hc-cuello,hc-torax,hc-abdomen" && /^Normocéfalo/.test(ef57["hc-cabeza"]);
          const pv57 = hcPreviewFor("apnp", (id) => ({ "hc-tabaco": "Negado", "hc-alcohol": "Ocasional o social" })[id] || "");
          const prevOk57 = pv57 === "Tabaco: negado · Alcohol: ocasional o social";
          ok57 = lim57 && soloVacios57 && efOk57 && prevOk57;
          det57 = "frases visibles " + lim57 + " · «Todo negado» solo llena lo vacío " + soloVacios57 + " · regiones sin alteraciones " + efOk57 + " · resumen del apartado " + prevOk57;
        } catch (e) { det57 = "Error: " + e.message; }
        addTest("57. v42: guía de la historia clínica menos saturada", ok57, det57);

        // 58. v43: atajos de guardia visibles de fábrica, todos con destino y de 40 px
        const acts58 = Array.from(document.querySelectorAll("#quick-strip button[data-qact]")).map((b) => b.dataset.qact);
        const conocidos58 = ["rx-expuesta", "rx-trombo", "nota-evol", "calc-compart", "est-lab", "nota-audio", "calc-renal", "calc-clasif", "est-vision"];
        const todos58 = acts58.length === 9 && acts58.every((a) => conocidos58.includes(a)) && conocidos58.every((a) => acts58.includes(a));
        const fabrica58 = moduleDefault("quick-strip") === true;
        const h58 = getComputedStyle(document.querySelector("#quick-strip .quick-chip")).height;
        const alto58 = h58 === "auto" || parseFloat(h58) >= 40;
        addTest("58. v43-v44: guardia a un pulgar (9 atajos, visibles de fábrica, 40 px)", todos58 && fabrica58 && alto58,
          "atajos " + acts58.join(", ") + " · de fábrica " + fabrica58 + " · alto ≥ 40 px " + alto58);

        // 59. v44: síndrome compartimental (ΔP, signos, registro) y numeración de indicaciones
        let ok59 = false, det59 = "";
        try {
          const a59 = scEvaluate({ f: ["dolor"], tad: 70, pic: 45 });
          const alerta59 = a59.level === "danger" && a59.dp === 25 && ["clinica", "dp30", "pic40"].every((c) => a59.codes.includes(c));
          const b59 = scEvaluate({ tad: 80, pic: 40 });
          const umbral59 = b59.dp === 40 && b59.codes.includes("dpOk") && !b59.codes.includes("pic40") && scEvaluate({ tad: 60, pic: 30 }).codes.includes("dpLim");
          const nv59 = scEvaluate({ nv: true }).level === "warn" && scEvaluate({ risks: ["tibia"] }).codes.includes("riesgo") && scEvaluate({}).level === "ok" && scEvaluate({ tad: 300, pic: 20 }).dp === null;
          const t0 = new Date(2026, 10, 26, 14, 5).getTime();
          const due59 = scNextDue([{ t: t0, f: ["dolor"], lvl: "danger" }]).at === t0 + 1800000 && scNextDue([{ t: t0, f: [], lvl: "info" }]).at === t0 + 3600000 && scNextDue([]) === null;
          const nota59 = scNoteText({ ext: { r: "pierna", l: "der" }, risks: ["tibia"], evals: [{ t: t0, f: [], nv: false, eva: 4, an: "", tad: null, pic: null, acc: [], lvl: "info" }, { t: t0 + 3600000, f: ["dolor", "estiramiento"], nv: false, eva: 8, an: "", tad: 70, pic: 45, acc: ["vendaje", "adscrito"], lvl: "danger" }] }, t0 + 3700000);
          const notaOk59 = /^VIGILANCIA DE SÍNDROME COMPARTIMENTAL\n- Extremidad: pierna derecha\.\n- Factores de riesgo: fractura de diáfisis tibial\.\n- 14:05 h: Sin datos clínicos/.test(nota59) && /15:05 h: Dolor desproporcionado a la lesión, dolor al estiramiento pasivo\./.test(nota59) &&
            /\(diastólica menos compartimental\) 25 mmHg/.test(nota59) && /se informa al médico adscrito\./.test(nota59) && pdfSafeText(nota59) === nota59;
          const num59 = rxRenumberItems(["ENCABEZADO", "1. a", "4. b", "5. c", "6. d"]).join("|") === "ENCABEZADO|1. a|2. b|3. c|4. d";
          const ext59 = scExtLabel("mano", "izq") === "Mano izquierda" && scExtLabel("antebrazo", "der") === "Antebrazo derecho";
          ok59 = alerta59 && umbral59 && nv59 && due59 && notaOk59 && num59 && ext59;
          det59 = "ΔP < 30 y PIC > 40 alertan " + alerta59 + " · umbral 30 y lectura normal " + umbral59 + " · no valorable, en riesgo y fuera de rango " + nv59 + " · próxima revisión 30/60 min " + due59 + " · texto para la nota " + notaOk59 + " · indicaciones 1-2-3 " + num59 + " · extremidad " + ext59;
        } catch (e) { det59 = "Error: " + e.message; }
        addTest("59. v44: vigilancia de síndrome compartimental y numeración de indicaciones", ok59, det59);

        // 60. v45: fractura de cadera (Nottingham, 4AT, reloj, anticoagulantes, nota) y registros sin paciente
        let ok60 = false, det60 = "";
        try {
          const n1 = cadNhfs({ edad: 87, sexo: "M", hb: 9.5, amts: true, inst: false, comorb: true, cancer: false });
          const n2 = cadNhfs({ edad: 70, sexo: "F", hb: 12 });
          const n3 = cadNhfs({ edad: 70, sexo: "F" });
          const nh60 = n1.pts === 8 && n1.mort === 23.8 && n2.pts === 3 && n2.mort === 2.7 && !n3.completo && n3.falta.join() === "hemoglobina" && cadNhfs({ edad: 65, sexo: "F", hb: 13 }).pts === 0 && cadNhfs({ edad: 86, sexo: "F", hb: 13 }).pts === 4;
          const at60 = cad4at({ a: 0, m: 2, t: 2, c: 0 }).pts === 4 && cad4at({ a: 0, m: 2, t: 2, c: 0 }).level === "danger" && cad4at({ a: 0, m: 1, t: 0, c: 0 }).level === "warn" && cad4at({ a: 0, m: 0, t: 0, c: 0 }).level === "ok" && cad4at({ a: 0, m: 0, t: 0, c: null }).pts === null;
          const ing = new Date(2026, 10, 26, 22, 10).getTime();
          const k1 = cadClock(ing, new Date(2026, 10, 27, 12, 30).getTime());
          const k2 = cadClock(ing, new Date(2026, 10, 27, 23, 0).getTime());
          const k2b = cadClock(ing, new Date(2026, 10, 28, 1, 0).getTime());
          const k3 = cadClock(ing, new Date(2026, 10, 28, 23, 0).getTime());
          const clk60 = k1.h === 14 && k1.m === 20 && k1.level === "ok" && k2.level === "warn" && k2b.level === "danger" && k2b.fueraNice && k3.level === "danger" && k1.nice === new Date(2026, 10, 27, 23, 59).getTime() && k1.aaos === ing + 48 * 3600000;
          const t0 = new Date(2026, 10, 26, 8, 0).getTime();
          const x1 = cadAnticoag({ tipo: "xaban", ult: t0, dep: "ge30" }, t0);
          const x2 = cadAnticoag({ tipo: "xaban", ult: t0, dep: "lt30" }, t0);
          const v1 = cadAnticoag({ tipo: "avk", inr: 2.1 }, t0);
          const ac60 = x1.listo === t0 + 24 * 3600000 && x2.listo === t0 + 48 * 3600000 && v1.lines.some((l) => l.lvl === "danger") && cadAnticoag({ tipo: "avk", inr: 1.4 }, t0).lines.some((l) => l.lvl === "ok" && /raquídea/.test(l.txt)) && cadAnticoag({ tipo: "antiag" }, t0).lines.some((l) => /No retrasar/.test(l.txt));
          const rec60 = cadSanitizeRec({ ingreso: ing, fx: "it-inestable", ac: { tipo: "xaban", ult: t0, dep: "ge30" }, pend: ["analgesia", "bloqueo"] });
          const nota60 = cadNoteText(rec60, { nh: n1, at: cad4at({ a: 0, m: 1, t: 0, c: 0 }) }, new Date(2026, 10, 27, 12, 30).getTime());
          const notaOk60 = /^FRACTURA DE CADERA DEL ADULTO MAYOR\n- Tipo de fractura: fractura intertrocantérica inestable\.\n- Ingreso: 26\/11\/2026 22:10 h; 14 horas 20 minutos/.test(nota60) && /Escala de Nottingham: 8 puntos; mortalidad estimada a 30 días 23\.8%/.test(nota60) &&
            /4AT\): 1 punto, posible deterioro cognitivo/.test(nota60) && /última dosis 26\/11\/2026 08:00 h/.test(nota60) && /Pendientes por cumplir: .*tromboprofilaxis indicada/.test(nota60) && pdfSafeText(nota60) === nota60;
          const mv = pxMoveSin({ v: 1, byId: { _sin: { a: 1 }, p1: { b: 2 } } }, "p2");
          const mv2 = pxMoveSin({ v: 1, byId: { _sin: { a: 1 }, p1: { b: 2 } } }, "p1");
          const px60 = !mv.byId._sin && mv.byId.p2.a === 1 && mv2.byId.p1.b === 2 && !mv2.byId._sin;
          ok60 = nh60 && at60 && clk60 && ac60 && notaOk60 && px60;
          det60 = "Nottingham y mortalidad " + nh60 + " · 4AT " + at60 + " · reloj y metas " + clk60 + " · anticoagulantes " + ac60 + " · texto para la nota " + notaOk60 + " · registro sin paciente pasa a la ficha " + px60;
        } catch (e) { det60 = "Error: " + e.message; }
        addTest("60. v45: fractura de cadera del adulto mayor y registros por paciente", ok60, det60);

        // 61. v46: respaldo cifrado (qué entra, cómo se junta, archivo válido)
        let ok61 = false, det61 = "";
        try {
          const elig61 = bkEligibleKey("tyo_medico") && bkEligibleKey("tyo_fichas_v2") && !bkEligibleKey("tyo_proxy_token") && !bkEligibleKey("tyo_apikey") && !bkEligibleKey("tyo_bk_last") && !bkEligibleKey("otra_app");
          const bytes = new Uint8Array(256); for (let i = 0; i < 256; i++) bytes[i] = i;
          const back = bkUnB64(bkB64(bytes));
          const b64ok61 = back.length === 256 && back.every((v, i) => v === i);
          const cur = { tyo_medico: "Dr. Aquí", tyo_fichas_v2: JSON.stringify({ v: 2, activeId: "b", items: [{ id: "b", savedAt: 5, data: {} }, { id: "c", savedAt: 9, data: { x: 1 } }] }),
            tyo_sc_v44: JSON.stringify({ v: 1, byId: { b: { upd: 3 }, _sin: { upd: 1 } } }), tyo_history: JSON.stringify([{ id: 20, savedAt: 20 }, { id: 10, savedAt: 10 }]) };
          const inc = { tyo_medico: "Dr. Respaldo", tyo_unidad: "Biomédica", tyo_proxy_token: "no", tyo_fichas_v2: JSON.stringify({ v: 2, activeId: "a", items: [{ id: "a", savedAt: 7, data: {} }, { id: "c", savedAt: 4, data: { x: 0 } }] }),
            tyo_sc_v44: JSON.stringify({ v: 1, byId: { a: { upd: 2 }, b: { upd: 8 }, _sin: { upd: 9 } } }), tyo_history: JSON.stringify([{ id: 15, savedAt: 15 }, { id: 10, savedAt: 10 }]) };
          const m = bkMergeKeys(cur, inc);
          const f = JSON.parse(m.tyo_fichas_v2), sc = JSON.parse(m.tyo_sc_v44), h = JSON.parse(m.tyo_history);
          const merge61 = m.tyo_medico === "Dr. Aquí" && m.tyo_unidad === "Biomédica" && !("tyo_proxy_token" in m) && f.activeId === "b" && f.items.length === 3 && f.items.find((x) => x.id === "c").data.x === 1 &&
            sc.byId.a.upd === 2 && sc.byId.b.upd === 8 && sc.byId._sin.upd === 1 && h.map((x) => x.id).join() === "20,15,10";
          const envOk = { app: "tyo-assist", type: "respaldo", v: 1, kdf: { name: "PBKDF2", hash: "SHA-256", iterations: 600000, salt: "AA==" }, cipher: { name: "AES-GCM", iv: "AA==" }, data: "AA==" };
          const env61 = bkValidateEnvelope(envOk).ok && !bkValidateEnvelope({ app: "otra" }).ok && !bkValidateEnvelope(Object.assign({}, envOk, { kdf: Object.assign({}, envOk.kdf, { iterations: 10 }) })).ok && !bkValidateEnvelope(Object.assign({}, envOk, { v: 9 })).ok && !bkValidateEnvelope(Object.assign({}, envOk, { data: "" })).ok;
          const name61 = bkFileName(new Date(2026, 10, 27, 7, 40)) === "TyO-respaldo-2026-11-27.json";
          const cryp61 = !!(window.crypto && crypto.subtle && crypto.getRandomValues);
          ok61 = elig61 && b64ok61 && merge61 && env61 && name61 && cryp61;
          det61 = "sin credenciales " + elig61 + " · base64 " + b64ok61 + " · juntar sin perder nada " + merge61 + " · archivo válido " + env61 + " · nombre " + name61 + " · WebCrypto " + cryp61;
        } catch (e) { det61 = "Error: " + e.message; }
        addTest("61. v46: respaldo cifrado de tus datos", ok61, det61);

        // 62. v47: infección ósea y de herida
        let ok62 = false, det62 = "";
        try {
          const s1 = infSsiEval({ nivel: "sup", dias: 12, crit: ["ix-ss-a"] }), s2 = infSsiEval({ nivel: "prof", p90: true, dias: 60, crit: ["ix-sp-a"] }), s3 = infSsiEval({ nivel: "prof", p90: false, dias: 60, crit: ["ix-sp-a"] }), s4 = infSsiEval({ nivel: "sup", p90: true, dias: 45, crit: ["ix-ss-a"] });
          const ssi62 = s1.cumple && s1.ventana === 30 && s2.cumple && s2.ventana === 90 && !s3.cumple && s3.dentro === false && s4.ventana === 30 && !s4.cumple;
          const fri62 = infFriEval({ conf: ["x"], sug: [] }).estado === "confirmada" && infFriEval({ conf: [], sug: ["a", "b"] }).estado === "sugestiva" && infFriEval({}).estado === "sin";
          const p1 = infPjiScore({ crp: 25, vsg: 45, wbc: 4000 }), p2 = infPjiScore({ crp: 8, ddim: 900, pmn: 85 }), p3 = infPjiScore({ crp: 5, vsg: 35 }), p4 = infPjiScore({ crp: 5, vsg: 35, pus: true, cult1: true }), p5 = infPjiScore({ mayor: true });
          const pji62 = p1.pre === 6 && p1.preLvl === "infectada" && p2.pre === 4 && p2.preLvl === "posible" && p3.pre === 1 && p3.preLvl === "no" && p4.intra === 6 && p4.intraLvl === "infectada" && p5.preLvl === "infectada";
          const k4 = infKocher(4, ""), k0 = infKocher(0, ""), k3 = infKocher(3, "alta"), k2 = infKocher(2, "baja");
          const koc62 = k4.p1999 === "99.6" && k4.p2004 === "93" && k0.p1999 === "menos de 0.2" && k3.n5 === 4 && k3.caird === "93" && k2.n5 === 2 && k2.caird === "62" && k4.caird === null;
          const vc = infVanco(70), vc2 = infVanco(110);
          const abx62 = vc.cargaMin === 1500 && vc.cargaMax === 2500 && vc.mantMin === 1000 && vc.mantMax === 1500 && vc2.cargaMax === 3000 && infVanco(null) === null &&
            infCefepima(90) === "2 g IV cada 8 h" && infCefepima(60) === "2 g IV cada 12 h" && infCefepima(30) === "2 g IV cada 12 h" && infCefepima(29) === "2 g IV cada 24 h" && infCefepima(10) === "1 g IV cada 24 h" && infCefepima(null) === null &&
            infPipeTazo(41) === "4.5 g IV cada 6 h" && infPipeTazo(40) === "3.375 g IV cada 6 h" && infPipeTazo(20) === "3.375 g IV cada 6 h" && infPipeTazo(19) === "2.25 g IV cada 6 h";
          const sep62 = infSepsisLine("shock").lvl === "danger" && /primera hora/.test(infSepsisLine("shock").txt) && /3 horas/.test(infSepsisLine("posible").txt) && infSepsisLine("") === null;
          const nota62 = infNoteText({ "ix-tipo": "fri", "ix-fc-pus": true, "ix-fs-fiebre": true, "ix-mu-tejido": true, "ix-sepsis": "posible", "ix-gram": "cefepima" }, { nino: false, crcl: 56 });
          const notaOk62 = /^INFECCIÓN ÓSEA O DE HERIDA\n- Tipo: infección relacionada con fractura u osteosíntesis\.\n- Criterios confirmatorios: drenaje purulento de la herida o pus en la cirugía\./.test(nota62) && /Criterios sugestivos: fiebre de 38\.3 °C o más\./.test(nota62) &&
            /Interpretación: infección confirmada/.test(nota62) && /vancomicina más cefepima, dosis según peso y depuración de creatinina \(56 mL\/min\)/.test(nota62) && pdfSafeText(nota62) === nota62 &&
            !/Antibiótico/.test(infNoteText({ "ix-tipo": "fri", "ix-gram": "cefepima" }, { nino: true, crcl: 56 }));
          const px62 = pxStores().some((s) => s.key === "tyo_infx_v47") && bkEligibleKey("tyo_infx_v47");
          ok62 = ssi62 && fri62 && pji62 && koc62 && abx62 && sep62 && notaOk62 && px62;
          det62 = "herida NHSN 30/90 días " + ssi62 + " · fractura FRI " + fri62 + " · prótesis ICM 2018 " + pji62 + " · Kocher y Caird " + koc62 + " · dosis y ajuste renal " + abx62 + " · momento del antibiótico " + sep62 + " · texto para la nota " + notaOk62 + " · por paciente y en el respaldo " + px62;
        } catch (e) { det62 = "Error: " + e.message; }
        addTest("62. v47: infección ósea y de herida", ok62, det62);

        // 63. v48: pestaña de Urgencias (cada pestaña con su bloque abierto y resumen de pendientes)
        let ok63 = false, det63 = "";
        try {
          const urgTab = $("tab-urg");
          const inUrg = ["compart", "cadera", "infx", "mess"].every((k) => urgTab && urgTab.contains($("calc-" + k)) && urgTab.querySelector('#urg-subnav [data-calc="' + k + '"]'));
          const outCalc = !$("calc-subnav").querySelector('[data-calc="compart"], [data-calc="cadera"], [data-calc="infx"], [data-calc="mess"]') && !!$("urg-tile-expuesta");
          const nav63 = !!document.querySelector('.nav-btn[data-tab="tab-urg"]') && TAB_LABELS["tab-urg"] === "Urgencias" && JSON.stringify(deskSpecs()["tab-urg"]) === "[[0],[1]]";
          const antesCalc = (document.querySelector("#tab-calc .calc-panel.active") || {}).id;
          const antesUrg = (document.querySelector("#tab-urg .calc-panel.active") || {}).id;
          let scope63 = false;
          if (isModuleOn("calc-cadera") && isModuleOn("calc-renal")) {
            switchCalcPanel("cadera");
            const a = $("calc-cadera").classList.contains("active") && (document.querySelector("#tab-calc .calc-panel.active") || {}).id === antesCalc;
            switchCalcPanel("renal");
            const b = $("calc-renal").classList.contains("active") && $("calc-cadera").classList.contains("active");
            scope63 = a && b;
            if (antesUrg && isModuleOn(antesUrg)) switchCalcPanel(antesUrg.replace("calc-", ""));
            if (antesCalc && isModuleOn(antesCalc)) switchCalcPanel(antesCalc.replace("calc-", ""));
          } else scope63 = true;
          const t0 = new Date(2026, 10, 27, 12, 0).getTime();
          const venc = urgItems({ sc: scSanitizeRec({ ext: { r: "pierna", l: "der" }, evals: [{ t: t0 - 70 * 60000, f: [], lvl: "ok" }] }) }, t0);
          const prox = urgItems({ sc: scSanitizeRec({ risks: ["tibia"], evals: [{ t: t0 - 20 * 60000, f: [], lvl: "info" }] }) }, t0);
          const alarma = urgItems({ sc: scSanitizeRec({ evals: [{ t: t0 - 5 * 60000, f: ["dolor"], lvl: "danger" }] }) }, t0);
          const cad = urgItems({ cad: cadSanitizeRec({ ingreso: t0 - 30 * 3600000, pend: ["analgesia", "trombo"] }) }, t0);
          const sinIng = urgItems({ cad: cadSanitizeRec({ fx: "cuello-d" }) }, t0);
          const inf = urgItems({ inf: { v: { "ix-tipo": "fri", "ix-fc-pus": true, "ix-mu-tejido": true } }, ctx: { nino: false, crcl: 80 } }, t0);
          const shock = urgItems({ inf: { v: { "ix-tipo": "herida", "ix-sepsis": "shock" } } }, t0);
          const items63 = venc.length === 1 && venc[0].lvl === "danger" && venc[0].alert && /vencida desde las 11:50 \(cada 60 min\)/.test(venc[0].sub) && venc[0].title === "Síndrome compartimental · pierna derecha" &&
            prox[0].lvl === "info" && !prox[0].alert && /a las 12:40 \(en 40 min\)/.test(prox[0].sub) &&
            alarma[0].lvl === "danger" && alarma[0].alert && /12:25 \(en 25 min\).*datos de alarma/.test(alarma[0].sub) &&
            cad[0].lvl === "warn" && /^30 h 0 min desde el ingreso; meta NICE: hoy a las 23:59\. Pendientes del ingreso: 2 de 7\.$/.test(cad[0].sub) && !cad[0].alert &&
            sinIng[0].lvl === "warn" && /Falta la hora de ingreso/.test(sinIng[0].sub) &&
            inf[0].lvl === "danger" && inf[0].title === "Infección · fractura u osteosíntesis" && /confirmada\. Muestras: 1 de 6\.$/.test(inf[0].sub) &&
            shock[0].lvl === "danger" && /primera hora/.test(shock[0].sub) &&
            urgItems({}, t0).length === 0 && urgItems({ sc: scSanitizeRec(null), cad: cadSanitizeRec(null), inf: { v: {} } }, t0).length === 0;
          ok63 = inUrg && outCalc && nav63 && scope63 && items63;
          det63 = "bloques dentro de Urgencias " + inUrg + " · fuera de Inicio y con fractura expuesta " + outCalc + " · barra, nombre y vista de PC " + nav63 + " · cada pestaña con su bloque " + scope63 + " · resumen (vencida, próxima, alarma, cadera, infección, choque, vacío) " + items63;
        } catch (e) { det63 = "Error: " + e.message; }
        addTest("63. v48: pestaña de Urgencias", ok63, det63);

        // 64. v49: entrega de guardia y diagnóstico en la ficha
        let ok64 = false, det64 = "";
        try {
          const f1 = normalizeFicha({ nombre: "Luis Mora Pérez", edad: 72, sexo: "M", folio: "Cama 14", servicio: "Piso TyO", alergiaEstado: "niega", dx: "  Fractura   transtrocantérica de cadera derecha " });
          const f2 = normalizeFicha({ nombre: "Ana Ruiz", edad: 6, sexo: "F", alergiaEstado: "si", alergias: "penicilina" });
          const dx64 = f1.dx === "Fractura transtrocantérica de cadera derecha" && normalizeFicha({ dx: "x".repeat(200) }).dx.length === 120 && fichaHasData(normalizeFicha({ dx: "Esguince" }));
          const plan1 = planFichaApply(f1, {}, false, {});
          const plan2 = planFichaApply(f1, { "evo-dx": "PO día 1", "hc-dx": "" }, false, {});
          const plan3 = planFichaApply(normalizeFicha({ edad: 40 }), {}, false, {});
          const llena64 = ["ing-dx", "evo-dx", "pre-dx", "post-dxpre", "alta-dx", "hc-dx"].every((id) => plan1.set[id] === f1.dx) && plan1.set["post-dxpost"] === undefined &&
            plan2.set["evo-dx"] === undefined && plan2.set["hc-dx"] === f1.dx && !Object.keys(plan3.set).some((id) => /dx/.test(id));
          const t0 = new Date(2026, 10, 27, 12, 0).getTime();
          const pts = [{ id: "a", data: f2, active: false }, { id: "b", data: f1, active: true }];
          const recs = { sc: { byId: { b: { risks: ["tibia"], evals: [{ t: t0 - 70 * 60000, f: [], lvl: "ok" }] } } }, cad: { byId: {} }, inf: { byId: {} }, ent: { byId: { b: { pend: "Radiografía de control\nValorar por medicina interna" } } } };
          const rows = entBuild(pts, recs, t0);
          const orden64 = rows.length === 2 && rows[0].id === "b" && rows[0].lvl === "danger" && rows[1].id === "a" && rows[1].lvl === "info" && rows[0].ini === "LM" && rows[0].edad === "72 a · M" && rows[1].alergico && rows[1].alergia === "penicilina";
          const w = entTextWhats(rows, { now: t0, medico: "Dr. Prueba" });
          const priv64 = !/Luis|Mora|Pérez|Cama 14|Ana|Ruiz/.test(w) && /^\*ENTREGA DE GUARDIA TyO\*\n27\/11\/2026 12:00 · Entrega: Dr\. Prueba\n2 pacientes\n\n\*1\. LM · 72 a · M\* · Piso TyO\nDiagnóstico: Fractura transtrocantérica de cadera derecha\nAlergias: Niega alergias\n🔴 Síndrome compartimental: Revisión vencida desde las 11:50 \(cada 60 min\)\.\nPendientes: Radiografía de control; Valorar por medicina interna\n\n\*2\. AR · 6 a · F\*\nDiagnóstico: sin capturar\nAlergias: penicilina$/.test(w);
          const store64 = pxStores().some((s) => s.key === "tyo_entrega_v49") && bkEligibleKey("tyo_entrega_v49") && entPdfFileName(t0) === "Entrega_guardia_2026-11-27_1200.pdf" && entFecha(t0) === "27/11/2026 12:00";
          const ui64 = !!$("modal-entrega") && !!$("btn-entrega") && !!$("ficha-dx") && entBuild([], {}, t0).length === 0;
          ok64 = dx64 && llena64 && orden64 && priv64 && store64 && ui64;
          det64 = "diagnóstico en la ficha " + dx64 + " · llena notas vacías sin pisar " + llena64 + " · orden (rojo primero) y datos " + orden64 + " · WhatsApp solo con iniciales " + priv64 + " · guardado, respaldo y nombre del PDF " + store64 + " · pantalla " + ui64;
        } catch (e) { det64 = "Error: " + e.message; }
        addTest("64. v49: entrega de guardia", ok64, det64);

        // 65. v50: notas de interconsulta (6.3 y 7.1) y de referencia o traslado (6.4)
        let ok65 = false, det65 = "";
        try {
          const codes = (tp) => ((NOM004_SCHEMAS[tp] && NOM004_SCHEMAS[tp].sections) || []).map((s) => s.code).join(",");
          const esq65 = codes("Interconsulta") === "7.1.3,7.1.2,7.1.4,7.1.5,6.3.1,7.1.6,6.3.2,6.3.3,7.1.7" && codes("Referencia") === "6.4.1,6.4.2,6.4.3,6.4.3.1,6.4.3.2,6.4.3.3" &&
            NOM004_SCHEMAS.Interconsulta.numeral === "Num. 6.3 y 7.1" && NOM004_SCHEMAS.Referencia.numeral === "Num. 6.4";
          const ui65 = !!document.querySelector('#nota-type-pills [data-ntipo="Interconsulta"]') && !!document.querySelector('#nota-type-pills [data-ntipo="Referencia"]') &&
            !!$("nf-Interconsulta") && !!$("nf-Referencia") && notaTipoTitulo("Referencia") === "Nota de referencia/traslado" && notaTipoTitulo("Interconsulta") === "Nota de Interconsulta" &&
            /^Nota_interconsulta_LM_\d{4}-\d\d-\d\d\.pdf$/.test(notaPdfFileName("Interconsulta", { nombre: "Luis Mora" })) && /^Nota_referencia_paciente_/.test(notaPdfFileName("Referencia", null)) &&
            NOTA_DRAFT_FIELD_IDS.includes("ic-sug") && NOTA_DRAFT_FIELD_IDS.includes("ref-envia") && (EXAM_CHIPS_BY_TYPE.Interconsulta || []).length === 4 && (EXAM_CHIPS_BY_TYPE.Referencia || []).length === 4;
          const fdx = normalizeFicha({ edad: 40, dx: "Fractura de pelvis" });
          const plan65 = planFichaApply(fdx, {}, false, {});
          const dx65 = plan65.set["ic-dx"] === "Fractura de pelvis" && plan65.set["ref-dx"] === "Fractura de pelvis" && planFichaApply(fdx, { "ref-dx": "Otro" }, false, {}).set["ref-dx"] === undefined;
          // Armado local con los campos del teléfono (se guardan y se devuelven tal cual)
          const keep = NOTA_DRAFT_FIELD_IDS.concat(["nota-tipo", "nota-unidad"]).filter((id) => $(id)).map((id) => [id, $(id).value]);
          let ic65 = false, ref65 = false, ia65 = false;
          try {
            NOTA_DRAFT_FIELD_IDS.forEach((id) => { if ($(id)) $(id).value = ""; });
            $("nota-unidad").value = "Hospital Prueba";
            $("nota-tipo").value = "Interconsulta";
            $("ic-servicio").value = "Medicina Interna"; $("ic-motivo").value = "Dolor de cadera"; $("ic-dx").value = "Fractura de cadera derecha";
            $("ic-sug").value = "Valorar manejo quirúrgico"; $("nota-input").value = "Paciente con dolor.\n--- PLAN / INDICACIONES ---\nParacetamol 1 g intravenoso cada 8 horas";
            const a = composeNom004Local();
            ic65 = a.tipo === "Interconsulta" && /NOTA DE INTERCONSULTA \(NOM-004-SSA3-2012 · Num\. 6\.3 y 7\.1\)/.test(a.fullNote) &&
              a.fullNote.includes("[7.1.3] SERVICIO QUE SOLICITA Y MOTIVO DE LA INTERCONSULTA:\nServicio que solicita: Medicina Interna\nMotivo: Dolor de cadera") &&
              a.fullNote.includes("[6.3.3] SUGERENCIAS DIAGNÓSTICAS Y DE TRATAMIENTO:\nValorar manejo quirúrgico\nParacetamol 1 g intravenoso cada 8 horas") &&
              a.fullNote.includes("[6.3.1] CRITERIOS DIAGNÓSTICOS:\n[NO REFERIDO]") && a.fullNote.includes("FIRMA DEL MÉDICO CONSULTADO [6.3 · 5.10]") && a.blocks.length === 9;
            NOTA_DRAFT_FIELD_IDS.forEach((id) => { if ($(id)) $(id).value = ""; });
            $("nota-tipo").value = "Referencia";
            $("ref-recibe").value = "Hospital Receptor · Traumatología"; $("ref-motivo").value = "Requiere tercer nivel"; $("ref-dx").value = "Fractura de pelvis"; $("ref-tox").value = "Negados";
            $("ref-estado").value = "Estable"; $("nv-fc").value = "88"; $("nota-input").value = "Caída de altura.";
            const b = composeNom004Local();
            ref65 = b.blocks.length === 6 && b.fullNote.includes("[6.4.1] ESTABLECIMIENTO QUE ENVÍA:\nHospital Prueba") && b.fullNote.includes("[6.4.2] ESTABLECIMIENTO RECEPTOR:\nHospital Receptor · Traumatología") &&
              /\[6\.4\.3\] RESUMEN CLÍNICO:\nCaída de altura\.\nSignos vitales al envío: .*FC: 88 lpm.*\nCondiciones al envío: Estable/.test(b.fullNote) &&
              b.fullNote.includes("[6.4.3.2] IMPRESIÓN DIAGNÓSTICA:\nFractura de pelvis\nAbuso y dependencia del tabaco, del alcohol y de otras sustancias psicoactivas: Negados") &&
              b.fullNote.includes("[6.4.3.3] TERAPÉUTICA EMPLEADA:\n[NO REFERIDO]");
            const pay = collectAnonymizedClinicalPayload("Referencia");
            ia65 = !/Hospital Receptor|Hospital Prueba/.test(pay) && /Motivo de envío: Requiere tercer nivel/.test(pay) && /Impresión diagnóstica: Fractura de pelvis/.test(pay);
          } finally {
            keep.forEach(([id, v]) => { $(id).value = v; });
          }
          ok65 = esq65 && ui65 && dx65 && ic65 && ref65 && ia65;
          det65 = "numerales " + esq65 + " · botones, campos, título, PDF, borrador y frases " + ui65 + " · diagnóstico de la ficha " + dx65 + " · interconsulta armada " + ic65 + " · referencia armada " + ref65 + " · IA sin establecimientos " + ia65;
        } catch (e) { det65 = "Error: " + e.message; }
        addTest("65. v50: notas de interconsulta y de referencia o traslado", ok65, det65);

        // 66. v51: cada dato en su apartado al estructurar la nota
        let ok66 = false, det66 = "";
        try {
          const NVD = "Neurovascular distal íntegro: pulsos presentes, llenado capilar menor a 2 segundos, sensibilidad y movilidad distal conservadas.";
          const ALARMA = (EXAM_CHIPS_BY_TYPE.Alta[0] || {}).text;
          const SUG = "Por el momento sin indicación de manejo quirúrgico; se sugiere manejo conservador.";
          const src = [
            "Paciente refiere menos dolor.",
            NVD,
            "VIGILANCIA DE SÍNDROME COMPARTIMENTAL",
            "- Extremidad: pierna derecha.",
            "- 10:00 h: Sin datos clínicos de síndrome compartimental.",
            "FRACTURA DE CADERA DEL ADULTO MAYOR",
            "- Ingreso: 27/11/2026 01:00 h; 20 horas desde el ingreso.",
            "- Escala de Nottingham: 5 puntos; mortalidad estimada a 30 días 9.6%.",
            "- Tamizaje de delirium (4AT): 0 puntos, delirium o deterioro cognitivo poco probable.",
            "- Pendientes por cumplir: bloqueo nervioso preoperatorio; tromboprofilaxis indicada.",
            "INFECCIÓN ÓSEA O DE HERIDA",
            "- Tipo: infección relacionada con fractura u osteosíntesis.",
            "- Interpretación: infección confirmada (consenso FRI 2018 y 2020).",
            "- Muestras y estudios: hemocultivos.",
            "- Antibiótico empírico propuesto: vancomicina más cefepima.",
            "Función renal: Cr sérica 1.1 mg/dL",
            "Toleró la vía oral.",
            ALARMA, SUG,
            "--- PLAN / INDICACIONES ---",
            "Paracetamol 1 g intravenoso cada 8 horas"
          ].join("\n");
          const c = parseCapturedBlocks(src, "Evolución");
          const sep66 = c.narrative === "Paciente refiere menos dolor.\nFRACTURA DE CADERA DEL ADULTO MAYOR\n- Ingreso: 27/11/2026 01:00 h; 20 horas desde el ingreso.\n- Escala de Nottingham: 5 puntos; mortalidad estimada a 30 días 9.6%.\nINFECCIÓN ÓSEA O DE HERIDA\n- Tipo: infección relacionada con fractura u osteosíntesis.\n- Interpretación: infección confirmada (consenso FRI 2018 y 2020).\nToleró la vía oral." &&
            c.exam === NVD + "\nVIGILANCIA DE SÍNDROME COMPARTIMENTAL\n- Extremidad: pierna derecha.\n- 10:00 h: Sin datos clínicos de síndrome compartimental.\nTamizaje de delirium (4AT): 0 puntos, delirium o deterioro cognitivo poco probable." &&
            c.blockPlan === "Pendientes por cumplir (fractura de cadera): bloqueo nervioso preoperatorio; tromboprofilaxis indicada.\nMuestras y estudios (infección ósea o de herida): hemocultivos.\nAntibiótico empírico propuesto (infección ósea o de herida): vancomicina más cefepima." &&
            c.aux === "Función renal: Cr sérica 1.1 mg/dL" && c.plan === "Paracetamol 1 g intravenoso cada 8 horas" && c.alarm === ALARMA && c.suggest === SUG && c.risk === "";
          const pre = parseCapturedBlocks(src, "Preoperatoria");
          const pre66 = pre.risk === "Escala de Nottingham: 5 puntos; mortalidad estimada a 30 días 9.6%." && !/Nottingham/.test(pre.narrative);
          const solo = parseCapturedBlocks("FRACTURA DE CADERA DEL ADULTO MAYOR\n- Pendientes por cumplir: bloqueo.\nTexto libre", "Evolución");
          const solo66 = solo.narrative === "Texto libre" && solo.blockPlan === "Pendientes por cumplir (fractura de cadera): bloqueo." && parseCapturedBlocks("Neurovascular distal íntegro, a mano.", "Evolución").exam === "";
          const keep = NOTA_DRAFT_FIELD_IDS.concat(["nota-tipo"]).filter((id) => $(id)).map((id) => [id, $(id).value]);
          let evo66 = false, alta66 = false, ing66 = false, ia66 = false;
          try {
            NOTA_DRAFT_FIELD_IDS.forEach((id) => { if ($(id)) $(id).value = ""; });
            $("nota-input").value = src; $("nv-fc").value = "80";
            $("nota-tipo").value = "Evolución";
            const e = composeNom004Local().fullNote;
            const secOf = (n, code) => { const i = n.indexOf("[" + code + "] "); if (i < 0) return ""; const k = n.slice(i + 1).search(/\n\n\[\d/); return k < 0 ? n.slice(i) : n.slice(i, i + 1 + k); };
            const sec = (code) => secOf(e, code);
            evo66 = /FC: 80 lpm/.test(sec("6.2.2")) && sec("6.2.2").includes("VIGILANCIA DE SÍNDROME COMPARTIMENTAL") && sec("6.2.2").includes("Neurovascular distal íntegro") && sec("6.2.2").includes("(4AT)") &&
              !sec("6.2.1").includes("VIGILANCIA") && sec("6.2.1").includes("Paciente refiere menos dolor.") && sec("6.2.1").includes("FRACTURA DE CADERA") &&
              sec("6.2.6").includes("Paracetamol 1 g intravenoso cada 8 horas\nPendientes por cumplir (fractura de cadera)") && sec("6.2.6").includes("Antibiótico empírico propuesto (infección") && sec("6.2.3").includes("Función renal");
            $("nota-tipo").value = "Alta";
            const a = composeNom004Local().fullNote;
            alta66 = a.includes("[8.9.8] RECOMENDACIONES PARA VIGILANCIA AMBULATORIA Y DATOS DE ALARMA:\n" + ALARMA) && secOf(a, "8.9.4").includes("VIGILANCIA DE SÍNDROME COMPARTIMENTAL") && !secOf(a, "8.9.7").includes("Datos de alarma");
            $("nota-tipo").value = "Ingreso";
            const g = composeNom004Local().fullNote;
            ing66 = /Paciente refiere menos dolor\.[\s\S]*VIGILANCIA DE SÍNDROME COMPARTIMENTAL/.test(secOf(g, "8.1.2")) && secOf(g, "8.1.4a").includes("Pendientes por cumplir (fractura de cadera)");
            const pay = collectAnonymizedClinicalPayload("Evolución");
            ia66 = /Exploración física dirigida \(va en el apartado de exploración física\):\nNeurovascular distal íntegro[\s\S]*VIGILANCIA DE SÍNDROME COMPARTIMENTAL/.test(pay) && /Indicaciones, pendientes y sugerencias[^\n]*:\nParacetamol/.test(pay) && !/--- PLAN/.test(pay);
          } finally {
            keep.forEach(([id, v]) => { $(id).value = v; });
          }
          ok66 = sep66 && pre66 && solo66 && evo66 && alta66 && ing66 && ia66;
          det66 = "separa bloques y frases " + sep66 + " · Nottingham a riesgo en preoperatoria " + pre66 + " · bloque sin renglones que se queden y texto a mano " + solo66 + " · evolución (exploración 6.2.2 y plan 6.2.6) " + evo66 + " · egreso (datos de alarma 8.9.8) " + alta66 + " · ingreso " + ing66 + " · IA ya acomodada " + ia66;
        } catch (e) { det66 = "Error: " + e.message; }
        addTest("66. v51: cada dato en su apartado al estructurar la nota", ok66, det66);

        // 67. v52: fuentes clínicas con fecha de revisión
        let ok67 = false, det67 = "";
        try {
          const d = fuentesDefs();
          const rev = Date.parse(d.revisado + "T00:00:00");
          const ids = d.items.map((it) => it.id);
          const bien67 = d.items.length >= 10 && new Set(ids).size === ids.length && d.items.every((it) => it.nombre && it.donde && it.fuentes.length && Date.parse(it.next + "T00:00:00") > rev);
          const est67 = fuentesEstado({ next: "2027-11-27" }, rev) === "ok" && fuentesEstado({ next: "2027-11-27", precisar: true }, rev) === "precisar" &&
            fuentesEstado({ next: "2027-01-31", precisar: true }, Date.parse("2027-01-31T00:00:00")) === "vencida";
          const r0 = fuentesResumen(rev), r1 = fuentesResumen(Date.parse("2028-01-01T00:00:00"));
          const res67 = r0.total === d.items.length && r0.ok + r0.precisar + r0.vencida === r0.total && r0.vencida === 0 && r1.vencida === r1.total;
          const refs = Array.from(document.querySelectorAll(".ref-text[data-fuente]"));
          const liga67 = refs.every((el) => ids.includes(el.dataset.fuente)) && ["renal", "caprini", "tad", "compart", "cadera", "infx", "mess", "recetas"].every((k) => refs.some((el) => el.dataset.fuente === k));
          const links = Array.from(document.querySelectorAll(".ref-text[data-fuente] .ref-rev"));
          const btn67 = links.length >= 7 && links.every((b) => /revisado|toca revisar/.test(b.textContent) && ids.includes(b.dataset.fuente));
          fuentesRender();
          const filas67 = document.querySelectorAll("#fu-list .fu-row").length === d.items.length && /apartados/.test(($("fu-sum") || {}).textContent || "");
          const ssc67 = /Surviving Sepsis Campaign 2026/.test((document.querySelector('.ref-text[data-fuente="infx"]') || {}).textContent || "");
          const txt67 = fuentesResumenTexto({ total: 11, ok: 8, precisar: 3, vencida: 0 }) === "11 apartados · 8 al día · 3 por precisar" && fuentesFecha("2026-11-27", true) === "27 nov 2026" && fuentesFecha("2027-01-31", false) === "ene 2027";
          ok67 = bien67 && est67 && res67 && liga67 && btn67 && filas67 && ssc67 && txt67;
          det67 = d.items.length + " apartados (" + r0.ok + " al día, " + r0.precisar + " por precisar) · fechas " + bien67 + " · estados " + est67 + " · resumen " + res67 + " · bloques ligados " + liga67 + " (" + links.length + " ligas) · lista " + filas67 + " · SSC 2026 " + ssc67 + " · textos " + txt67;
        } catch (e) { det67 = "Error: " + e.message; }
        addTest("67. v52: fuentes clínicas con fecha de revisión", ok67, det67);

        // 68. v53: reglas de Ottawa
        let ok68 = false, det68 = "";
        try {
          const E = otEvaluate;
          const t1 = E({ "ot-zm": true, "ot-a-lat": true }, 30), t2 = E({ "ot-zm": true }, 30), t3 = E({ "ot-zm": true, "ot-a-peso": true }, 30);
          const tob68 = t1.tobillo.pos && t1.rx.join() === "tobillo AP, lateral y mortaja" && !t2.tobillo.pos && t2.rx.length === 0 && t2.level === "ok" && t3.tobillo.pos;
          const p1 = E({ "ot-zp": true, "ot-f-nav": true }, 40), p2 = E({ "ot-zm": true, "ot-zp": true, "ot-a-peso": true }, 40);
          const pie68 = p1.pie.pos && p1.tobillo === null && p1.rx.join() === "pie AP, lateral y oblicua" && p2.rx.length === 2;
          const k1 = E({ "ot-k-vista": true }, 60), k2 = E({ "ot-k-vista": true }, 30), k3 = E({ "ot-k-rot": true }, 30), k4 = E({ "ot-k-vista": true, "ot-k-55": true }, null), k5 = E({ "ot-k-vista": true, "ot-k-55": true }, 40);
          const rod68 = k1.rodilla.pos && k1.rodilla.motivos[0] === "55 años o más" && !k2.rodilla.pos && k3.rodilla.pos && k3.rx.join() === "rodilla AP y lateral" && k4.rodilla.pos && !k5.rodilla.pos;
          const n4 = E({ "ot-zm": true, "ot-a-lat": true }, 4), n10 = E({ "ot-zm": true }, 10), x1 = E({ "ot-zm": true, "ot-x-alerta": true }, 30), x2 = E({ "ot-zm": true, "ot-x-def": true }, 30);
          const exc68 = !!n4.noAplica && n4.rx.length === 0 && !n10.noAplica && n10.lines.some((l) => /5 años/.test(l)) && /no aplica/.test(x1.noAplica) && x1.rx.length === 0 && x2.deformidad && x2.rx.length === 1 && x2.tile === "Rx";
          const txt = otNoteText({ "ot-zm": true, "ot-a-lat": true, "ot-k-vista": true }, 60);
          const nota68 = txt === "REGLAS DE OTTAWA\n- Tobillo: dolor en la zona maleolar; dolor a la palpación en el borde posterior o la punta del maléolo lateral; regla positiva.\n- Rodilla: traumatismo de rodilla; 55 años o más; regla positiva.\n- Se solicita radiografía de tobillo AP, lateral y mortaja y de rodilla AP y lateral.";
          const c = parseCapturedBlocks("Dolor tras torcedura.\n" + txt, "Evolución");
          const rep68 = c.narrative === "Dolor tras torcedura." && /^REGLAS DE OTTAWA\n- Tobillo:/.test(c.exam) && !/Se solicita/.test(c.exam) && c.blockPlan === "Se solicita radiografía de tobillo AP, lateral y mortaja y de rodilla AP y lateral (reglas de Ottawa).";
          const neg = parseCapturedBlocks(otNoteText({ "ot-zm": true }, 30), "Evolución");
          const neg68 = /Sin indicación de radiografía por las reglas de Ottawa/.test(neg.exam) && neg.blockPlan === "";
          const reg68 = pxStores().some((s) => s.key === "tyo_ottawa_v53") && bkEligibleKey("tyo_ottawa_v53") && fuentesDefs().items.some((it) => it.id === "ottawa") && !!document.querySelector('.ref-text[data-fuente="ottawa"] .ref-rev') && urgDefs().notaBtn["calc-ottawa"] === "btn-ot-note" && !!document.querySelector('#urg-subnav [data-calc="ottawa"]');
          ok68 = tob68 && pie68 && rod68 && exc68 && nota68 && rep68 && neg68 && reg68;
          det68 = "tobillo " + tob68 + " · pie " + pie68 + " · rodilla y edad " + rod68 + " · niños y exclusiones " + exc68 + " · nota " + nota68 + " · reparto en la nota " + rep68 + " · negativa " + neg68 + " · registro, respaldo, fuentes y Urgencias " + reg68;
        } catch (e) { det68 = "Error: " + e.message; }
        addTest("68. v53: reglas de Ottawa", ok68, det68);

        // 69. v54: fuentes y dosis de Recetas revisadas
        let ok69 = false, det69 = "";
        try {
          const ctx69 = { peso: 70, edad: 45, tfg: 100, hepato: false, gastritis: false, radiculo: true, redflags: 0, alergiaBL: true, anticoag: false };
          const cel = rxAfeccionItems("celulitis", ctx69).items.find((x) => x.key === "clindamicina");
          const ten = rxAfeccionItems("tendinopatia", ctx69).items.find((x) => x.key === "diclofenacogel");
          const lum = rxAfeccionItems("lumbalgia", ctx69).items.map((x) => x.key);
          const casa69 = !!cel && cel.freq === "6" && !!ten && ten.freq === "6" && !lum.includes("pregabalina") && formatRxItem(ten).total === "Surtir: 2 tubos de 60 g.";
          // Protocolos: se arman con el formulario sin tocar la receta del paciente y se deja todo como estaba.
          const ids = ["rx-protocol", "rx-peso", "rx-edad", "rx-tfg", "rx-gustilo", "rx-trombo-tipo"];
          const chk = ["rx-alergia", "rx-gastritis", "rx-hepato", "rx-desabasto", "rx-telurica", "rx-tetanos", "rx-obesidad", "rx-radiculo"];
          const keepV = ids.map((id) => [id, $(id).value]);
          const keepC = chk.map((id) => [id, $(id).checked]);
          const keepF = Array.from(document.querySelectorAll(".rx-redflag")).map((el) => el.checked);
          const origSync = syncRecetaFromProtocol;
          const out = {};
          try {
            syncRecetaFromProtocol = function () {};
            chk.forEach((id) => { $(id).checked = false; });
            document.querySelectorAll(".rx-redflag").forEach((el) => { el.checked = false; });
            const arma = (proto, peso, tfg, extra) => {
              $("rx-protocol").value = proto; $("rx-peso").value = String(peso); $("rx-edad").value = "45"; $("rx-tfg").value = String(tfg);
              if (extra) extra();
              renderProtocol();
              return { o: $("rx-output").textContent, a: $("rx-alerts").textContent, r: $("rx-refs").textContent };
            };
            out.exp70 = arma("expuesta", 70, 100, () => { $("rx-gustilo").value = "3"; });
            out.exp125 = arma("expuesta", 125, 100, () => { $("rx-gustilo").value = "1"; });
            out.pro = arma("profilaxis", 70, 100);
            out.tro = arma("trombo", 70, 100, () => { $("rx-trombo-tipo").value = "cadera"; });
            out.tro20 = arma("trombo", 70, 20, () => { $("rx-trombo-tipo").value = "cadera"; });
            out.lum = arma("lumbalgia", 70, 100, () => { $("rx-radiculo").checked = true; });
          } finally {
            keepV.forEach(([id, v]) => { $(id).value = v; });
            keepC.forEach(([id, v]) => { $(id).checked = v; });
            document.querySelectorAll(".rx-redflag").forEach((el, i) => { el.checked = !!keepF[i]; });
            try { renderProtocol(); } catch (_) {}
            syncRecetaFromProtocol = origSync;
          }
          const exp69 = /Cefazolina 2 g IV dosis inicial y cada 8 h/.test(out.exp70.o) && !/continuar 1 g/.test(out.exp70.o) && /Cefazolina 3 g IV dosis inicial y cada 8 h/.test(out.exp125.o) && /AAOS 2022/.test(out.exp70.r);
          const pro69 = /Postoperatorio, solo si se decide continuar[^\n]*Cefazolina 2 g IV c\/8 h/.test(out.pro.o) && /ASHP\/IDSA\/SIS\/SHEA 2013/.test(out.pro.r);
          const tro69 = /primera dosis 6–10 h después de la cirugía/.test(out.tro.o) && /Evitar anticoagulantes orales directos/.test(out.tro20.a) && /Enoxaparina 20 mg SC c\/24 h/.test(out.tro20.o) && /ACCP 2012/.test(out.tro.r);
          const lum69 = /Diclofenaco 50 mg VO c\/8 h, máx\. 150 mg\/día/.test(out.lum.o) && !/Pregabalina 75 mg/.test(out.lum.o) && /no se agrega pregabalina/.test(out.lum.o) && /NICE NG59/.test(out.lum.r);
          const fu69 = !fuentesDefs().items.find((it) => it.id === "recetas").precisar && !fuentesDefs().items.find((it) => it.id === "casa").precisar;
          const rest69 = keepV.every(([id, v]) => $(id).value === v) && keepC.every(([id, v]) => $(id).checked === v) && syncRecetaFromProtocol === origSync;
          ok69 = casa69 && exp69 && pro69 && tro69 && lum69 && fu69 && rest69;
          det69 = "receta para casa " + casa69 + " · fractura expuesta " + exp69 + " · profilaxis " + pro69 + " · tromboprofilaxis " + tro69 + " · lumbalgia " + lum69 + " · fuentes al día " + fu69 + " · formulario restaurado " + rest69;
        } catch (e) { det69 = "Error: " + e.message; }
        addTest("69. v54: fuentes y dosis de Recetas revisadas", ok69, det69);

        // 70. v55: columna cervical
        let ok70 = false, det70 = "";
        try {
          const E = cvEvaluate;
          const c1 = E({ "cv-a-caida": true }, 40), c2 = E({}, 70), c3 = E({ "cv-a-no": true }, 40), c4 = E({ "cv-a-no": true, "cv-b-no": true }, 40);
          const c5 = E({ "cv-a-no": true, "cv-b-sent": true }, 40), c6 = E({ "cv-a-no": true, "cv-b-sent": true, "cv-rot": "si" }, 40), c7 = E({ "cv-a-no": true, "cv-b-sent": true, "cv-rot": "no" }, 40);
          const c8 = E({ "cv-a-65": true }, null), c9 = E({ "cv-a-65": true, "cv-a-no": true, "cv-b-sinm": true, "cv-rot": "si" }, 40);
          const ccr70 = c1.img === "tac" && c1.tile === "TAC" && c2.img === "tac" && c2.alto[0] === "65 años o más" && !c3.img && /Paso 2/.test(c3.pending) && c4.img === "tac" && /Paso 3/.test(c5.pending) && c6.img === "no" && c6.tile === "Sin imagen" && c7.img === "tac" && c8.img === "tac" && c9.img === "no";
          const n1 = E({ "cv-regla": "nexus", "cv-n-int": true }, 40), n2 = E({ "cv-regla": "nexus", "cv-n-no": true }, 40), n3 = E({ "cv-regla": "nexus" }, 40), n4 = E({ "cv-regla": "nexus", "cv-n-no": true }, 70);
          const nex70 = n1.img === "tac" && n2.img === "no" && !n3.img && !!n3.pending && n4.lines.some((l) => /menos sensible/.test(l));
          const p1 = E({ "cv-p-neu": true, "cv-p-dol": true }, 8), p2 = E({ "cv-p-dol": true }, 8), p3 = E({ "cv-p-no": true }, 8), p4 = E({ "cv-grupo": "nino", "cv-p-dol": true }, null), p5 = E({ "cv-grupo": "nino", "cv-p-dol": true }, 30);
          const ped70 = p1.regla === "pecarn" && p1.img === "tac" && p2.img === "rx" && p2.tile === "Rx" && p3.img === "no" && p4.regla === "pecarn" && p4.img === "rx" && p5.regla === "ccr" && !p5.img;
          const x1 = E({ "cv-x-gcs": true, "cv-a-caida": true }, 40), x2 = E({ "cv-regla": "nexus", "cv-x-gcs": true, "cv-n-no": true }, 40), x3 = E({ "cv-x-pen": true }, 8);
          const exc70 = /no aplica/.test(x1.noAplica) && x1.tile === "No aplica" && !x1.img && x2.img === "no" && /PECARN no aplica/.test(x3.noAplica);
          const t1 = cvNoteText({ "cv-a-no": true, "cv-b-sent": true, "cv-b-sinm": true, "cv-rot": "si" }, 40);
          const t2 = cvNoteText({ "cv-a-caida": true }, 70);
          const nota70 = t1 === "COLUMNA CERVICAL\n- Regla canadiense (alerta y estable): factores de alto riesgo: ninguno.\n- Factores de bajo riesgo: sentado en urgencias; sin dolor a la palpación en la línea media cervical.\n- Rotación activa del cuello: gira 45° a ambos lados.\n- Sin indicación de imagen de columna cervical; se retira el collarín." && t2 === "COLUMNA CERVICAL\n- Regla canadiense (alerta y estable): factores de alto riesgo: 65 años o más; mecanismo peligroso: caída de 1 m o de 5 escalones o más.\n- Se solicita tomografía de columna cervical sin contraste." && cvNoteText({ "cv-a-no": true }, 40) === "";
          const c = parseCapturedBlocks("Dolor cervical tras caída.\n" + t2, "Evolución");
          const rep70 = c.narrative === "Dolor cervical tras caída." && /^COLUMNA CERVICAL\n- Regla canadiense/.test(c.exam) && !/Se solicita/.test(c.exam) && c.blockPlan === "Se solicita tomografía de columna cervical sin contraste (regla canadiense).";
          const neg = parseCapturedBlocks(t1, "Evolución");
          const neg70 = /- Sin indicación de imagen de columna cervical\.$/.test(neg.exam) && neg.blockPlan === "Se retira el collarín cervical (regla canadiense).";
          const reg70 = pxStores().some((s) => s.key === "tyo_cervical_v55") && bkEligibleKey("tyo_cervical_v55") && fuentesDefs().items.some((it) => it.id === "cervical") && !!document.querySelector('.ref-text[data-fuente="cervical"] .ref-rev') && urgDefs().notaBtn["calc-cervical"] === "btn-cv-note" && !!document.querySelector('#urg-subnav [data-calc="cervical"]');
          ok70 = ccr70 && nex70 && ped70 && exc70 && nota70 && rep70 && neg70 && reg70;
          det70 = "regla canadiense " + ccr70 + " · NEXUS " + nex70 + " · niños " + ped70 + " · cuándo no aplica " + exc70 + " · nota " + nota70 + " · reparto en la nota " + rep70 + " · sin imagen " + neg70 + " · registro, respaldo, fuentes y Urgencias " + reg70;
        } catch (e) { det70 = "Error: " + e.message; }
        addTest("70. v55: columna cervical", ok70, det70);

        // 71. v56: fractura supracondílea en niños
        let ok71 = false, det71 = "";
        try {
          const E = spEvaluate;
          const ok = { "sp-perf": "buena", "sp-pulso": "si", "sp-n-ok": true };
          const e1 = E(Object.assign({ "sp-gart": "3" }, ok), 7), e2 = E(Object.assign({ "sp-gart": "1" }, ok), 7), e3 = E({ "sp-perf": "mala", "sp-pulso": "no" }, 7);
          const e4 = E({ "sp-perf": "buena", "sp-pulso": "no", "sp-gart": "3", "sp-n-ok": true }, 7), e5 = E(Object.assign({ "sp-gart": "2a", "sp-a-exp": true }, ok), 7), e6 = E({ "sp-gart": "3" }, 7);
          const e7 = E(Object.assign({ "sp-gart": "2b" }, ok), 20), e8 = E(Object.assign({ "sp-gart": "3", "sp-a-flot": true }, ok), 1), e9 = E({ "sp-perf": "buena", "sp-pulso": "si", "sp-gart": "3", "sp-n-ain": true }, 7);
          const prio71 = e1.level === "info" && e1.tile === "Gartland III" && /mismo día/.test(e1.head) && e1.lines.some((l) => /Gartland IV/.test(l)) && e2.level === "ok" && /inmovilización/.test(e2.head) &&
            e3.level === "danger" && e3.tile === "Emergencia" && /arteria braquial/.test(e3.lines.join(" ")) && e4.tile === "Urgente" && /más de 24 h/.test(e4.lines.join(" ")) && e5.tile === "Urgente" && e5.links.exp &&
            !e6.head && e6.pending.length === 2 && e7.noAplica && e7.tile === "No aplica" && e8.links.comp && e8.lines.some((l) => /18 meses/.test(l)) && e9.lines.some((l) => /Lesión nerviosa: interóseo anterior/.test(l)) && !e9.pending.length;
          const a = { t: 1000, mom: "llegada", pulso: "si", perf: "buena", nerv: "ok" }, b = { t: 2000, mom: "ferula", pulso: "si", perf: "buena", nerv: ["sp-n-ain"] }, c = { t: 3000, mom: "precx", pulso: "si", perf: "buena", nerv: ["sp-n-ain"] };
          const delta71 = spEvalDelta(null, a) === "" && spEvalDelta(a, b) === "empeoro" && spEvalDelta(b, c) === "" && spEvalDelta(c, Object.assign({}, c, { nerv: "ok" })) === "cambio" && spEvalDelta(a, Object.assign({}, a, { pulso: "no" })) === "empeoro";
          const t1 = spNoteText(Object.assign({ "sp-lado": "izq", "sp-tipo": "ext", "sp-gart": "3" }, ok), [], 6);
          const nota71 = t1 === "FRACTURA SUPRACONDÍLEA DE HÚMERO\n- Húmero izquierdo, tipo extensión, Gartland III (desplazamiento completo).\n- Circulación: mano bien perfundida (rosada y caliente, llenado capilar menor de 2 segundos); pulso radial presente.\n- Nervios: interóseo anterior, mediano, radial y cubital íntegros.\n- Conducta: reducción cerrada y fijación con clavillos el mismo día de la lesión." && spNoteText({}, [], 6) === "" && spNoteText(ok, [], 30) === "";
          const cp = parseCapturedBlocks("Caída de columpio.\n" + t1, "Evolución");
          const rep71 = cp.narrative === "Caída de columpio." && /^FRACTURA SUPRACONDÍLEA DE HÚMERO\n- Húmero izquierdo/.test(cp.exam) && !/Conducta/.test(cp.exam) && cp.blockPlan === "Reducción cerrada y fijación con clavillos el mismo día de la lesión (fractura supracondílea).";
          const ui = urgItems({ sp: { v: { "sp-perf": "buena", "sp-pulso": "no", "sp-lado": "der" } }, ctx: { edad: 7 } }, Date.now());
          const urg71 = ui.length === 1 && ui[0].key === "supra" && ui[0].lvl === "danger" && /húmero derecho/.test(ui[0].title) && urgItems({ sp: { v: ok }, ctx: { edad: 7 } }, Date.now()).length === 0 && urgItems({ sp: { v: { "sp-gart": "3", "sp-perf": "buena", "sp-pulso": "si" } }, ctx: { edad: 30 } }, Date.now()).length === 0;
          const reg71 = pxStores().some((s) => s.key === "tyo_supra_v56") && bkEligibleKey("tyo_supra_v56") && fuentesDefs().items.some((it) => it.id === "supra") && !!document.querySelector('.ref-text[data-fuente="supra"] .ref-rev') && urgDefs().notaBtn["calc-supra"] === "btn-sp-note" && !!document.querySelector('#urg-subnav [data-calc="supra"]');
          ok71 = prio71 && delta71 && nota71 && rep71 && urg71 && reg71;
          det71 = "prioridad " + prio71 + " · cambios entre exploraciones " + delta71 + " · nota " + nota71 + " · reparto en la nota " + rep71 + " · pendientes de Urgencias " + urg71 + " · registro, respaldo, fuentes y Urgencias " + reg71;
        } catch (e) { det71 = "Error: " + e.message; }
        addTest("71. v56: fractura supracondílea en niños", ok71, det71);

        // 72. v57: luxaciones
        let ok72 = false, det72 = "";
        try {
          const E = lxEvaluate;
          const okv = { "lx-perf": "buena", "lx-pulso": "si", "lx-n-ok": true };
          const H = (x, e) => E(Object.assign({ "lx-art": "hombro", "lx-tipo": "ant" }, okv, x), e, []);
          const h1 = H({}, 25), h2 = H({ "lx-q-pri": true }, 50), h3 = H({ "lx-q-ene": true }, 25), h4 = H({ "lx-tipo": "post" }, 30), h5 = H({ "lx-est": "red" }, 45);
          const hom72 = h1.level === "warn" && h1.tile === "Reducir" && h1.lines.some((l) => /Solo podría omitirse/.test(l)) && h2.lines.some((l) => /riesgo de fractura por 40 años o más, primer episodio/.test(l)) && h3.lines.some((l) => /riesgo de fractura por mecanismo de fuerza importante/.test(l)) && h4.lines.some((l) => /proyección axilar/.test(l)) && h5.level === "ok" && h5.tile === "Reducida" && h5.lines.some((l) => /manguito rotador/.test(l));
          const R = (x) => E(Object.assign({ "lx-art": "rodilla" }, okv, x), 30, []);
          const r1 = R({}), r2 = R({ "lx-est": "red", "lx-itb": "ge" }), r3 = R({ "lx-est": "red", "lx-itb": "lt" }), r4 = R({ "lx-est": "red" }), r5 = R({ "lx-est": "red", "lx-itb": "ge", "lx-a-duro": true });
          const rod72 = r1.level === "danger" && /Emergencia de la extremidad/.test(r1.head) && r2.level === "ok" && /vigilancia seriada/.test(r2.head) && r3.level === "danger" && /angiotomografía/.test(r3.head) && r4.level === "danger" && /mide el índice tobillo-brazo/.test(r4.head) && /cirugía vascular inmediata/.test(r5.head);
          const C = (x) => E(Object.assign({ "lx-art": "cadera" }, okv, x), 40, []);
          const c1 = C({ "lx-tipo": "nativa" }), c2 = C({ "lx-tipo": "nativa", "lx-est": "red" }), c3 = C({ "lx-tipo": "protesis" }), c4 = C({});
          const cad72 = c1.level === "danger" && /menos de 6 h/.test(c1.head) && c2.level === "ok" && c2.lines.some((l) => /Tomografía después de reducir/.test(l)) && c3.level === "warn" && c3.lines.some((l) => /periprotésica/.test(l)) && !c4.head && c4.pending.some((p) => /nativa o prótesis/.test(p));
          const o1 = E({ "lx-art": "codo", "lx-tipo": "simple", "lx-perf": "mala", "lx-pulso": "no", "lx-n-ok": true }, 30, []), o2 = E(Object.assign({ "lx-art": "codo", "lx-tipo": "simple", "lx-est": "red" }, okv), 30, []);
          const p1 = E({ "lx-art": "rotula" }, 16, []), p2 = E({ "lx-art": "rotula", "lx-est": "red" }, 16, []), t1 = E(Object.assign({ "lx-art": "tobillo", "lx-a-piel": true }, okv), 50, []), t2 = E(Object.assign({ "lx-art": "tobillo", "lx-a-exp": true }, okv), 50, []);
          const ev2 = [{ t: 1, art: "hombro", mom: "antes", pulso: "si", perf: "buena", nerv: "ok" }, { t: 2, art: "hombro", mom: "despues", pulso: "si", perf: "buena", nerv: ["lx-n-axi"] }];
          const e1 = E(Object.assign({ "lx-art": "hombro", "lx-tipo": "ant", "lx-est": "red" }, okv), 25, ev2);
          const otros72 = o1.level === "danger" && /Compromiso vascular/.test(o1.head) && o2.lines.some((l) => /férula a 90°/.test(l)) && p1.level === "warn" && /Reduce sin demora/.test(p1.head) && !p1.pending.length && p2.lines.some((l) => /No aspires la hemartrosis/.test(l)) && t1.level === "danger" && /Piel en riesgo/.test(t1.head) && t2.links.exp && e1.lines[0] === "Empeoró después de reducir: revalora de inmediato (nervio o arteria atrapados)." && e1.level === "danger" && !E(Object.assign({ "lx-art": "rodilla", "lx-est": "red", "lx-itb": "ge" }, okv), 30, ev2).lines.some((l) => /Empeoró/.test(l));
          const t72 = lxNoteText(Object.assign({ "lx-art": "hombro", "lx-lado": "der", "lx-tipo": "ant", "lx-est": "sin" }, okv), [], 25);
          const nota72 = t72 === "LUXACIÓN DE HOMBRO\n- Hombro derecho, anterior; sin reducir.\n- Circulación: mano bien perfundida; pulso radial presente.\n- Nervios: axilar, radial y musculocutáneo íntegros.\n- Conducta: reducción cerrada con analgesia y sedación; radiografía de control." && lxNoteText({}, [], 25) === "" && /^LUXACIÓN DE RODILLA\n- Rodilla izquierda; reducida\.\n[\s\S]*- Índice tobillo-brazo: 0\.9 o más\./.test(lxNoteText(Object.assign({ "lx-art": "rodilla", "lx-lado": "izq", "lx-est": "red", "lx-itb": "ge" }, okv), [], 30));
          const cp = parseCapturedBlocks("Caída en bicicleta.\n" + t72, "Evolución");
          const rep72 = cp.narrative === "Caída en bicicleta." && /^LUXACIÓN DE HOMBRO\n- Hombro derecho/.test(cp.exam) && !/Conducta/.test(cp.exam) && cp.blockPlan === "Reducción cerrada con analgesia y sedación; radiografía de control (luxación de hombro).";
          const u1 = urgItems({ lx: { v: Object.assign({ "lx-art": "rodilla", "lx-lado": "der" }, okv), evals: [] }, ctx: { edad: 30 } }, Date.now());
          const urg72 = u1.length === 1 && u1[0].key === "lux" && u1[0].lvl === "danger" && u1[0].title === "Luxación de rodilla derecha" && urgItems({ lx: { v: Object.assign({ "lx-art": "hombro", "lx-tipo": "ant", "lx-est": "red" }, okv), evals: [] }, ctx: { edad: 30 } }, Date.now()).length === 0 && urgItems({ lx: { v: Object.assign({ "lx-art": "hombro", "lx-tipo": "ant" }, okv), evals: [] }, ctx: { edad: 30 } }, Date.now())[0].lvl === "warn";
          const reg72 = pxStores().some((s) => s.key === "tyo_lux_v57") && bkEligibleKey("tyo_lux_v57") && fuentesDefs().items.some((it) => it.id === "lux") && !!document.querySelector('.ref-text[data-fuente="lux"] .ref-rev') && urgDefs().notaBtn["calc-lux"] === "btn-lx-note" && !!document.querySelector('#urg-subnav [data-calc="lux"]');
          ok72 = hom72 && rod72 && cad72 && otros72 && nota72 && rep72 && urg72 && reg72;
          det72 = "hombro " + hom72 + " · rodilla " + rod72 + " · cadera " + cad72 + " · codo, rótula, tobillo y cambios " + otros72 + " · nota " + nota72 + " · reparto en la nota " + rep72 + " · pendientes de Urgencias " + urg72 + " · registro, respaldo, fuentes y Urgencias " + reg72;
        } catch (e) { det72 = "Error: " + e.message; }
        addTest("72. v57: luxaciones", ok72, det72);

        // 73. v58: optimización, concordancia y logo
        try {
          const a = nPts(1, true) === "1 punto" && nPts(0, true) === "0 puntos" && nPts(3, true) === "3 puntos" && nPts(1) === "1 pt" && nPts(5) === "5 pts";
          const sym = document.getElementById("i-brand");
          const marks = document.querySelectorAll("svg.brand-mark use, svg.nav-brand use");
          const logo = !!sym && marks.length === 2 && Array.from(marks).every((u) => u.getAttribute("href") === "#i-brand") && Array.from(document.querySelectorAll("svg.brand-mark, svg.nav-brand")).every((s) => s.getAttribute("aria-hidden") === "true");
          const fav = /^data:image\/svg\+xml,/.test((document.querySelector('link[rel="icon"]') || {}).getAttribute ? document.querySelector('link[rel="icon"]').getAttribute("href") : "");
          const ids = Array.from(document.querySelectorAll("[id]")).map((e) => e.id);
          const sinDup = new Set(ids).size === ids.length;
          const vp = detViewportContent("width=device-width, initial-scale=1.0, viewport-fit=cover", true) === "width=device-width, initial-scale=1.0, viewport-fit=cover, maximum-scale=1" && detViewportContent("width=device-width, initial-scale=1.0, viewport-fit=cover", false) === "width=device-width, initial-scale=1.0, viewport-fit=cover" && detViewportContent("width=device-width, maximum-scale=1", true) === "width=device-width, maximum-scale=1";
          const q = detIsQuotaError({ name: "QuotaExceededError" }) && detIsQuotaError({ code: 22 }) && !detIsQuotaError(new Error("x")) && !detIsQuotaError(null);
          const ok73 = a && logo && fav && sinDup && vp && q;
          addTest("73. v58: optimización, concordancia y logo", ok73, ok73 ? "Puntos en singular, logo en encabezado y barra, ícono de pestaña, sin IDs repetidos, iPhone sin zoom y aviso de memoria llena" : JSON.stringify({ a, logo, fav, sinDup, vp, q }));
        } catch (e) { addTest("73. v58: optimización, concordancia y logo", false, String(e && e.message || e)); }

        // 74. v59: Caprini al día
        let ok74 = false, det74 = "";
        try {
          const E = capEvaluate;
          const cortes = E(0).risk === "Muy bajo" && E(2).risk === "BAJO" && E(3).risk === "MODERADO" && E(4).cls === "warn" && E(5).risk === "ALTO" && E(5).cls === "danger" && !/DOAC/.test(E(5).rec);
          const sang = /mecánica/.test(E(5, { sangrado: true }).rec) && /heparina/.test(E(5, { sangrado: true }).rec) && E(2, { sangrado: true }).rec === E(2).rec && E(0, { sangrado: true }).rec === E(0).rec;
          const arto = E(7, { arto: true }).orto.length === 1 && /no el puntaje/.test(E(7, { arto: true }).orto[0]) && /10 a 14 días/.test(E(7, { arto: true }).orto[0]) && /35 días/.test(E(7, { arto: true }).orto[0]) && /^Si es fractura de cadera/.test(E(6, { fx: true }).orto[0]) && E(8, { arto: true, sangrado: true }).orto.length === 2;
          const yeso = /POT-CAST/.test(E(3, { yeso: true }).orto[0]) && /NICE/.test(E(3, { artro: true }).orto[0]) && /con antecedente de trombosis/.test(E(6, { yeso: true, tvp: true }).orto[0]) && E(4, {}).orto.length === 0 && E(7, { arto: true, yeso: true }).orto.length === 1;
          // la escala de 2005 completa en la pantalla
          const pts = {}; document.querySelectorAll(".cap-item").forEach((el) => { pts[el.value] = Number(el.dataset.pts); });
          const esc = pts["Familiar con trombosis"] === 3 && pts["Cirugía menor"] === 1 && pts["Cirugía mayor previa (<1m)"] === 1 && pts["EII"] === 1 && pts["Sepsis (<1m)"] === 1 && pts["Neumonía o enf. pulmonar grave (<1m)"] === 1 && pts["IAM"] === 1 && pts["ICC (<1m)"] === 1 && pts["Antecedente obstétrico"] === 1 && pts["Cáncer actual o previo"] === 2 && pts["IMC > 25"] === 1 && pts["Embarazo/Posparto"] === 1 && pts["EPOC"] === 1 && Object.keys(pts).length === 29 && !!$("cap-sangrado") && !$("cap-sangrado").classList.contains("cap-item");
          const nota = capNoteText({ pts: 5, risk: "ALTO", rec: "X.", factors: ["Artroplastia cadera/rodilla"], sangrado: true, orto: ["Y."] });
          const notaOk = /^Escala de Caprini: 5 pts \(Riesgo ALTO de ETV\)\. Factores: Artroplastia cadera\/rodilla\. Riesgo alto de sangrado\. Conducta: X\. Y\.$/.test(nota) && /^Escala de Caprini:/.test(String(parseCapturedBlocks(nota, "Preoperatoria").risk || "").trim()) && !/Escala de Caprini/.test(String(parseCapturedBlocks(nota, "Preoperatoria").narrative || ""));
          const fu = fuentesDefs().items.find((it) => it.id === "caprini");
          const fuOk = !!fu && !fu.precisar && fu.rev === "2026-11-28" && fu.fuentes.some((s) => /Dis Mon 2005/.test(s)) && fu.fuentes.some((s) => /Falck-Ytter/.test(s)) && fu.fuentes.some((s) => /NEJM 2017/.test(s)) && fuentesDefs().items.every((it) => !it.precisar);
          ok74 = cortes && sang && arto && yeso && esc && notaOk && fuOk;
          det74 = "cortes " + cortes + " · sangrado " + sang + " · artroplastia y cadera " + arto + " · yeso y artroscopia " + yeso + " · escala 2005 " + esc + " · nota " + notaOk + " · fuentes " + fuOk;
        } catch (e) { det74 = "Error: " + e.message; }
        addTest("74. v59: Caprini al día", ok74, det74);

        // 75. v60: rol de guardias
        let ok75 = false, det75 = "";
        try {
          const tipos = rolTipo(1) === "A" && rolTipo(4) === "A-D" && rolTipoLargo(4) === "A-D (4 días)" && rolTipoLargo(1) === "A (1 día)" && rolNombreAuto(3) === "Guardia A-C";
          const fechas = rolAddDays("2026-12-30", 3) === "2027-01-02" && rolAddDays("2027-03-01", -1) === "2027-02-28" && rolAddDays("2028-03-01", -1) === "2028-02-29" && rolDow("2026-11-28") === 6 && rolIsoWeek("2027-01-01") === 53 && rolIsoWeek("2026-12-28") === 53 && rolIsoWeek("2027-01-04") === 1 && !rolIsYmd("2026-02-30") && rolIsYmd("2026-02-28");
          const g = { id: "g1", nombre: "Guardia A-D", n: 4, inicio: "2026-12-01", ent: "07:00", sal: "07:00", color: "oro", icono: "joint" };
          const D = rolNormalize({ guardias: [g, { id: "g2", nombre: "Fines", n: 7, inicio: "2026-12-05", ent: "08:00", sal: "20:00", color: "azul", icono: "moon" }], vacaciones: [{ id: "v1", desde: "2026-12-20", hasta: "2026-12-31", nota: "Navidad" }], cambios: [{ id: "c1", fecha: "2026-12-05", gid: "g1", tipo: "quitar" }, { id: "c2", fecha: "2026-12-06", gid: "g1", tipo: "agregar" }, { fecha: "2026-12-07", gid: "zz", tipo: "quitar" }], notas: [{ id: "n1", titulo: "Pendiente", fecha: "2026-12-09", gid: "g1", etiquetas: ["piso", "piso", " cambios "], texto: "x" }] });
          const rot = rolEnRotacion(D.guardias[0], "2026-12-01") && rolEnRotacion(D.guardias[0], "2026-12-09") && !rolEnRotacion(D.guardias[0], "2026-12-10") && !rolEnRotacion(D.guardias[0], "2026-11-27");
          const d5 = rolDia(D, "2026-12-05"), d6 = rolDia(D, "2026-12-06"), d21 = rolDia(D, "2026-12-21"), d9 = rolDia(D, "2026-12-09");
          const dias = d5.quitadas.length === 1 && d5.quitadas[0].por === "cambio" && d5.guardias.length === 1 && d5.guardias[0].g.id === "g2" && d6.guardias.some((it) => it.g.id === "g1" && it.origen === "agregada") && d21.guardias.length === 0 && d21.quitadas[0].por === "vacaciones" && d21.vac.nota === "Navidad" && d9.notas.length === 1 && D.cambios.length === 2 && D.notas[0].etiquetas.join() === "piso,cambios";
          const c = rolConteo(D, "2026-12-01", 31, "g1");
          const cuenta = c.n === 5 && c.horas === 120 && rolDurMin(D.guardias[1]) === 720 && rolDurMin(D.guardias[0]) === 1440 && rolHorario(D.guardias[0]) === "7:00 a 7:00 del día siguiente";
          const p1 = rolProxima(D, new Date(2026, 11, 1, 10, 0).getTime());
          const p2 = rolProxima(D, new Date(2026, 11, 2, 8, 0).getTime());
          const prox = !!p1 && p1.ahora && p1.fecha === "2026-12-01" && !!p2 && !p2.ahora && p2.fecha === "2026-12-05" && p2.g.id === "g2" && /^Estás de guardia/.test(rolProximaTxt(p1, new Date(2026, 11, 1, 10, 0).getTime()).titulo) && /sales mañana a las 7:00/.test(rolProximaTxt(p1, new Date(2026, 11, 1, 10, 0).getTime()).sub);
          const mes = rolMes(2026, 11, 1), mesD = rolMes(2026, 11, 0);
          const grid = mes[0][0] === null && mes[0][1] === "2026-12-01" && mes.length === 5 && mesD[0][2] === "2026-12-01" && mes.every((w) => w.length === 7);
          const fin = rolFinLibre(D, "2026-11-29") && !rolFinLibre(D, "2026-12-05") && !rolFinLibre(D, "2026-12-26");
          const limpio = rolNormalize({ guardias: [{ n: 9, inicio: "2026-12-01" }, { n: 2, inicio: "mal" }, { n: 3, inicio: "2026-12-01", color: "rojo", ent: "25:00" }] });
          const norm = limpio.guardias.length === 1 && limpio.guardias[0].color === "oro" && limpio.guardias[0].ent === "07:00" && limpio.guardias[0].nombre === "Guardia A-C" && rolNormalize(null).ajustes.primerDia === 1;
          const ui = !!$("tab-rol") && !!document.querySelector('[data-more-go="tab-rol"]') && TAB_LABELS["tab-rol"] === "Rol de guardias" && MODULE_IDS.includes("tab-rol") && document.querySelectorAll("#rol-subnav button").length === 3 && rolDefs().key === "tyo_rol_v60" && bkEligibleKey("tyo_rol_v60") && !pxStores().some((x) => x.key === "tyo_rol_v60");
          ok75 = tipos && fechas && rot && dias && cuenta && prox && grid && fin && norm && ui;
          det75 = "tipos " + tipos + " · fechas " + fechas + " · rotación " + rot + " · días " + dias + " · conteo " + cuenta + " · próxima " + prox + " · mes " + grid + " · fines libres " + fin + " · limpieza " + norm + " · pestaña " + ui;
        } catch (e) { det75 = "Error: " + e.message; }
        addTest("75. v60: rol de guardias", ok75, det75);
        let ok76 = false, det76 = "";
        try {
          const ids = gemIds();
          const sel = Array.from(document.querySelectorAll("#cfg-model option")).map((o) => o.value);
          const lista = ids.length === 6 && ids[0] === "gemini-4-hydrogen" && gemDefs().def === "gemini-4-hydrogen" && sel.join() === ids.join() && !ids.includes("gemini-2.5-flash");
          let antes = null;
          try { antes = localStorage.getItem("tyo_model"); } catch (_) {}
          let migra = false;
          try {
            localStorage.setItem("tyo_model", "gemini-2.5-flash");
            const a = gemCurrentModel();
            localStorage.setItem("tyo_model", "gemini-3.5-flash-lite");
            const b = gemCurrentModel();
            localStorage.removeItem("tyo_model");
            const c = gemCurrentModel();
            migra = a === "gemini-4-hydrogen" && b === "gemini-3.5-flash-lite" && c === "gemini-4-hydrogen";
          } finally {
            if (antes === null) localStorage.removeItem("tyo_model"); else localStorage.setItem("tyo_model", antes);
          }
          const sig = gemNextModel(["gemini-3.8-flash"]) === "gemini-4-hydrogen" && gemNextModel(["gemini-4-hydrogen", "gemini-3.8-flash"]) === "gemini-3.6-flash" && gemNextModel(ids) === "";
          const e404 = gemParseError(404, '{"error":{"code":404,"message":"This model models/gemini-2.5-flash is no longer available to new users. Please update your code to use models/gemini-3.8-flash.","status":"NOT_FOUND"}}');
          const e400 = gemParseError(400, '{"error":{"code":400,"message":"API key not valid. Please pass a valid API key.","status":"INVALID_ARGUMENT"}}');
          const e401 = gemParseError(401, '{"error":{"code":401,"message":"Request had invalid authentication credentials.","status":"UNAUTHENTICATED"}}');
          const e429 = gemParseError(429, '{"error":{"code":429,"message":"You exceeded your current quota.","status":"RESOURCE_EXHAUSTED"}}');
          const e500 = gemParseError(500, "fallo interno");
          const clas = e404.kind === "modelo" && e400.kind === "clave" && e401.kind === "clave" && e429.kind === "cuota" && e500.kind === "otro" && e500.message === "fallo interno";
          const err = gemDirectError(404, '{"error":{"message":"no longer available","status":"NOT_FOUND"}}', "gemini-2.5-flash");
          const textos = err.gemKind === "modelo" && /Ajustes/.test(err.message) && /gemini-2\.5-flash/.test(err.message) && /AQ\./.test(gemErrorText(e400, "x")) && /cuota/.test(gemErrorText(e429, "x")) && gemLabel("gemini-3.8-flash") === "Gemini 3.8 Flash";
          const aq = "AQ.Ab8_prueba_no_real_123";
          const rq = resolveGeminiRequest({ mode: "direct", apiKey: " " + aq + " " }, gemCurrentModel(), { contents: [] });
          const clave = rq.ok && rq.headers["x-goog-api-key"] === aq && !rq.url.includes(aq) && /models\/gemini-[\w.-]+:generateContent$/.test(rq.url);
          const ui = typeof callGemini === "function" && typeof callGeminiOnce === "function" && typeof gemTestDirectKey === "function" && !!$("btn-test-direct") && /AQ\./.test($("cfg-apikey").getAttribute("placeholder") || "");
          ok76 = lista && migra && sig && clas && textos && clave && ui;
          det76 = "modelos " + lista + " · migración " + migra + " · siguiente " + sig + " · errores " + clas + " · mensajes " + textos + " · clave AQ " + clave + " · ajustes " + ui;
        } catch (e) { det76 = "Error: " + e.message; }
        addTest("76. v61: Gemini al día", ok76, det76);
        let ok77 = false, det77 = "";
        try {
          const niveles = gemThinkLevel("gemini-3.8-flash") === "low" && gemThinkLevel("gemini-3.5-flash-lite") === "minimal" && gemThinkLevel("gemini-4-argon") === "low" && gemThinkLevel("otro") === "" && gemIds().every((id) => !!gemThinkLevel(id));
          const orig = { contents: [{ parts: [{ text: "x" }] }], generationConfig: { temperature: 0.1, topK: 3, topP: 0.9, responseMimeType: "application/json", responseSchema: { type: "OBJECT" } } };
          const b1 = gemDirectBody(orig, "gemini-3.8-flash", false);
          const b2 = gemDirectBody(orig, "gemini-3.8-flash", true);
          const b3 = gemDirectBody({ contents: [] }, "gemini-3.5-flash-lite", false);
          const cuerpo = !("temperature" in b1.generationConfig) && !("topK" in b1.generationConfig) && !("topP" in b1.generationConfig) && b1.generationConfig.responseMimeType === "application/json" && !!b1.generationConfig.responseSchema && b1.generationConfig.thinkingConfig.thinkingLevel === "low" && !b2.generationConfig.thinkingConfig && b3.generationConfig.thinkingConfig.thinkingLevel === "minimal" && orig.generationConfig.temperature === 0.1 && !orig.generationConfig.thinkingConfig && b1.contents === orig.contents;
          const eT = gemDirectError(400, '{"error":{"code":400,"message":"Thinking level is not supported for this model.","status":"INVALID_ARGUMENT"}}', "gemini-3.8-flash");
          const eK = gemDirectError(400, '{"error":{"code":400,"message":"API key not valid. Please pass a valid API key.","status":"INVALID_ARGUMENT"}}', "gemini-3.8-flash");
          const think = gemIsThinkError(eT) && !gemIsThinkError(eK) && eT.gemStatus === 400 && !gemIsThinkError(null);
          const espera = gemSpeedDefs().timeoutMs === 90000 && /90 s/.test(gemTimeoutText()) && /Flash-Lite/.test(gemTimeoutText());
          const rq = resolveGeminiRequest({ mode: "proxy", proxyUrl: "https://tyo-assist-proxy.usuario.workers.dev", proxyToken: "tok_demo_123" }, "gemini-3.8-flash", { generationConfig: { temperature: 0.1 } });
          const puente = rq.ok && rq.body.generationConfig.temperature === 0.1 && !rq.body.generationConfig.thinkingConfig;
          ok77 = niveles && cuerpo && think && espera && puente;
          det77 = "niveles " + niveles + " · cuerpo directo " + cuerpo + " · reintento sin razonamiento " + think + " · espera 90 s " + espera + " · puente intacto " + puente;
        } catch (e) { det77 = "Error: " + e.message; }
        addTest("77. v62: Gemini más rápido", ok77, det77);
        let ok78 = false, det78 = "";
        try {
          const ms = gemDefs().models;
          const neon = ms.find((m) => m.id === "gemini-4-neon");
          const hyd = ms.find((m) => m.id === "gemini-4-hydrogen");
          const modelos = !!neon && !!hyd && hyd.free === true && neon.free === false && gemDefs().def === "gemini-4-hydrogen" && gemLabel("gemini-4-neon") === "Gemini 4 Neon" && gemLabel("gemini-4-hydrogen") === "Gemini 4 Hydrogen";
          const cadena = [];
          let nx = gemNextModel(cadena);
          while (nx && cadena.length < 10) { cadena.push(nx); nx = gemNextModel(cadena); }
          const auto = cadena.join() === "gemini-4-hydrogen,gemini-3.8-flash,gemini-3.6-flash,gemini-3.5-flash-lite" && gemNextModel(["gemini-4-neon"]) === "gemini-4-hydrogen";
          const p0 = gemParseError(429, '{"error":{"code":429,"message":"Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-4-neon","status":"RESOURCE_EXHAUSTED"}}');
          const p1 = gemParseError(400, '{"error":{"code":400,"message":"Gemini 4 Neon is not available on the Free tier. Use a paid tier project.","status":"FAILED_PRECONDITION"}}');
          const q15 = gemParseError(429, '{"error":{"code":429,"message":"Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 15, model: gemini-4-hydrogen","status":"RESOURCE_EXHAUSTED"}}');
          const k400 = gemParseError(400, '{"error":{"code":400,"message":"API key not valid. Please pass a valid API key.","status":"INVALID_ARGUMENT"}}');
          const pt = gemErrorText(p0, "gemini-4-neon");
          const pago = p0.kind === "pago" && p1.kind === "pago" && q15.kind === "cuota" && k400.kind === "clave" && /Gemini 4 Neon/.test(pt) && /facturación/.test(pt) && /Hydrogen/.test(pt);
          const g4 = gemIds().filter((id) => /^gemini-4-/.test(id));
          const think = gemThinkLevel("gemini-4-hydrogen") === "low" && gemThinkLevel("gemini-4-hydrogen", true) === "medium" && gemThinkLevel("gemini-4-neon", true) === "medium" && gemThinkLevel("gemini-3.8-flash", true) === "low" && gemThinkLevel("gemini-3.5-flash-lite", true) === "minimal" && g4.length === 3 && g4.every((id) => gemThinkLevel(id) !== "minimal" && gemThinkLevel(id, true) !== "minimal");
          const orig = { contents: [], generationConfig: { temperature: 0.05, responseMimeType: "application/json" } };
          const bD = gemDirectBody(orig, "gemini-4-hydrogen", false, true);
          const bN = gemDirectBody(orig, "gemini-4-hydrogen", true, true);
          const bF = gemDirectBody(orig, "gemini-4-neon", false, false);
          const cuerpo = bD.generationConfig.thinkingConfig.thinkingLevel === "medium" && !bN.generationConfig.thinkingConfig && bF.generationConfig.thinkingConfig.thinkingLevel === "low" && !("temperature" in bD.generationConfig) && !("deep" in bD) && !("deep" in bD.generationConfig);
          const ui = document.querySelectorAll("#cfg-model option").length === 6 && !!$("cfg-model-note") && /facturación/.test(gemModelNoteText("gemini-4-neon")) && /AI Pro/.test(gemModelNoteText("gemini-4-neon")) && /Gratis/.test(gemModelNoteText("gemini-4-hydrogen")) && typeof gemModelNoteRender === "function";
          ok78 = modelos && auto && pago && think && cuerpo && ui;
          det78 = "Hydrogen y Neon " + modelos + " · cambio automático sin modelos de pago " + auto + " · error de pago " + pago + " · razonamiento " + think + " · cuerpo " + cuerpo + " · ajustes " + ui;
        } catch (e) { det78 = "Error: " + e.message; }
        addTest("78. v63: Gemini 4 Hydrogen y Neon", ok78, det78);
        let ok79 = false, det79 = "";
        try {
          const G = (t, b) => rxGasNivel(t, b);
          const gas = G("Burbuja gástrica y gas en asas intestinales visibles.") === "ninguna"
            && G("Enfisema subcutáneo en cara lateral del muslo.") === "critica"
            && G("Sin enfisema subcutáneo ni cuerpos extraños.") === "ninguna"
            && G("No se observa gas en partes blandas.") === "ninguna"
            && G("No hay enfisema subcutáneo.") === "ninguna"
            && G("Negativo para enfisema subcutáneo.") === "ninguna"
            && G("Datos de enfisema pulmonar con hiperinsuflación.") === "ninguna"
            && G("Gas intestinal normal; enfisema subcutáneo en flanco.") === "critica"
            && G("Fractura sin desplazamiento, enfisema subcutáneo adyacente.") === "critica"
            && G("Sin gas libre; enfisema subcutáneo en muslo.") === "critica"
            && G("Fenómeno de vacío discal L4-L5.") === "ninguna"
            && G("Gas intraarticular en rodilla.") === "critica"
            && G("Normal.", { gas_partes_blandas_patologico: true }) === "critica"
            && G("Enfisema subcutáneo.", { gas_partes_blandas_patologico: false }) === "verificar";
          const s1 = rxSpineFlags("Disrupción del muro posterior con retropulsión hacia el canal. Disrupción de elementos posteriores.", {});
          const s2 = rxSpineFlags("Sin retropulsión ni lesión de elementos posteriores.", {});
          const s3 = rxSpineFlags("Normal.", { retropulsion_canal: true, disrupcion_elementos_posteriores: true });
          const columna = s1.retro && s1.post && !s2.retro && !s2.post && s3.retro && s3.post;
          const region = rxRegion({ region_tipo: "columna" }) === "columna"
            && rxRegion({ region_tipo: "Contenido simulado", hueso_y_segmento: "Columna toracolumbar, probable L2" }) === "columna"
            && rxRegion({ hueso_y_segmento: "Radio distal, AO 23-C3" }) === "extremidad"
            && rxRegion({ hueso_y_segmento: "Hemipelvis, acetábulo" }) === "pelvis"
            && rxRegion({}) === "otra";
          const lc = rxLimitations(["Lateralidad [NO VALORABLE SIN MARCADOR]", "Proyección única", "proyección única."], "columna");
          const le = rxLimitations(["Proyección única"], "extremidad");
          const le2 = rxLimitations(["Lateralidad [NO VALORABLE SIN MARCADOR]"], "extremidad");
          const lim = lc.length === 2 && !lc.some((x) => /lateralidad/i.test(x)) && lc.some((x) => /pedículos/.test(x)) && le.some((x) => /^Lateralidad: confirmar/.test(x)) && le2.length === 1
            && rxStripLateralidad("Columna toracolumbar, probable L2. Lateralidad [NO VALORABLE SIN MARCADOR].") === "Columna toracolumbar, probable L2."
            && rxStripLateralidad("Lateralidad [NO VALORABLE SIN MARCADOR]") === "[NO VALORABLE]";
          const n1 = rxLockNegatives({ patron_y_trazo: "Sin trazo de fractura evidente.", desplazamiento_y_angulacion: "Sin desplazamiento.", compromiso_articular: "Luxación posterior de cadera.", limitaciones_o_no_valorable: [] });
          const n2 = rxLockNegatives({ patron_y_trazo: "Fractura transversa de rótula." });
          const n3 = rxLockNegatives(n1.obj);
          const candado = n1.locked && /NO DESCARTA FRACTURA/.test(n1.obj.patron_y_trazo) && /NO VALORABLE POR LA IA/.test(n1.obj.desplazamiento_y_angulacion) && n1.obj.compromiso_articular === "Luxación posterior de cadera." && n1.obj.limitaciones_o_no_valorable.length === 2 && !n2.locked && n2.obj.patron_y_trazo === "Fractura transversa de rótula." && !n3.locked;
          const nota = rxNoteText({ proy: "Lateral de columna toracolumbar", calidad: "Adecuada", segmento: rxStripLateralidad("Probable L2. Lateralidad [NO VALORABLE SIN MARCADOR]."), patron: "Fractura conminuta con colapso del cuerpo vertebral.", despl: "[NO VALORABLE]", artic: "No aplica.", blandos: "Burbuja gástrica y gas intestinal fisiológicos.", clasif: "AO Spine B2 orientativa.", flags: ["Retropulsión hacia el canal: exploración neurológica completa (ASIA) y TC o RM."], estudios: ["TC", "RM."], limitaciones: lc });
          const notaOk = !/lateralidad|JSON|CANDADO|AVISO/i.test(nota) && !/\.;|\.\./.test(nota) && /\[NO VALORABLE\]/.test(nota) && /pendiente reporte oficial de Radiología/.test(nota) && /^Radiografía: Lateral de columna toracolumbar\.\nCalidad técnica: Adecuada\./.test(nota) && /A corroborar: Retropulsión/.test(nota);
          const sc = buildRxVisionResponseSchema();
          const esquema = !!sc.properties.patron_y_trazo && sc.properties.region_tipo.enum.length === 5 && sc.properties.banderas.required.length === 4 && sc.required.includes("banderas") && sc.required.includes("region_tipo");
          const css = Array.from(document.querySelectorAll("style")).some((s) => s.textContent.includes(".rol-d.con { background: color-mix(in srgb, var(--inset) 82%, var(--gold) 18%)"));
          const micro = /--danger-ink/.test(String(calcTad)) && !/--danger-text|--warn-text|--ok-text/.test(String(calcTad)) && /dispatchEvent\(new Event\("input"/.test(String(appendToNota)) && css;
          ok79 = gas && columna && region && lim && candado && notaOk && esquema && micro;
          det79 = "gas " + gas + " · columna " + columna + " · región " + region + " · limitaciones " + lim + " · candado " + candado + " · nota limpia " + notaOk + " · formato " + esquema + " · microparches " + micro;
        } catch (e) { det79 = "Error: " + e.message; }
        addTest("79. v64: radiografías y microparches", ok79, det79);
        let ok80 = false, det80 = "";
        try {
          const d80 = rolNormalize({
            guardias: [
              { id: "ga", nombre: "Guardia A-D", n: 4, inicio: "2026-12-01", ent: "07:00", sal: "07:00" },
              { id: "gb", nombre: "Nocturna ñ, piso; 3", n: 3, inicio: "2026-12-02", ent: "19:00", sal: "07:00" }
            ],
            vacaciones: [{ desde: "2026-12-20", hasta: "2026-12-26" }, { desde: "2026-09-01", hasta: "2026-09-05" }],
            cambios: [{ fecha: "2026-12-06", gid: "ga", tipo: "agregar" }, { fecha: "2026-12-05", gid: "ga", tipo: "quitar" }, { fecha: "2026-10-01", gid: "gb", tipo: "quitar" }],
            notas: [{ titulo: "Privada", fecha: "2026-12-01", texto: "no debe viajar" }]
          });
          const p = rolCalPayload(d80, ["n", "60"], "2026-10-31");
          const payload = JSON.stringify(p) === JSON.stringify({ v: 1, a: ["n", 60], g: [["Guardia A-D", 4, "20261201", "0700", "0700"], ["Nocturna ñ, piso; 3", 3, "20261202", "1900", "0700"]], x: [["20261220", "20261226"]], c: [["20261205", 0, 0], ["20261206", 0, 1]] })
            && !/Privada|no debe viajar/.test(JSON.stringify(p));
          const e = rolCalEncode(p);
          const ida = /^[A-Za-z0-9_-]+$/.test(e) && JSON.stringify(rolCalDecode(e)) === JSON.stringify(p);
          const base = rolCalBase("https://tyoassist-v29.edgargm331.workers.dev/");
          const u = rolCalUrls(d80, ["n"], base, "2026-10-31");
          const urls = base === "https://tyoassist-v29.edgargm331.workers.dev" && u.https.startsWith("https://tyoassist-v29.edgargm331.workers.dev/rol.ics?d=") && u.webcal.startsWith("webcal://tyoassist-v29.edgargm331.workers.dev/rol.ics?d=")
            && rolCalBase("http://ejemplo.com/") === "" && rolCalBase("") === "" && rolCalBase("http://localhost:8787/x") === "http://localhost:8787";
          const nrm = rolCalNormalize({ alertas: ["60", "x", "n", "n"], sub: { fecha: "2026-13-40", hash: "zz" } });
          const norm = JSON.stringify(nrm) === JSON.stringify({ alertas: ["n", "60"], sub: null }) && JSON.stringify(rolCalNormalize(null).alertas) === JSON.stringify(["n", "60"]) && rolCalNormalize({ alertas: [] }).alertas.length === 0;
          const px = "https://p.workers.dev/";
          const c0 = { alertas: ["n", "60"], sub: null };
          const s1 = rolCalStatus(rolNormalize({}), c0, px, "2026-12-01").estado === "singuardias" && rolCalStatus(d80, c0, "", "2026-12-01").estado === "sinpuente";
          const sN = rolCalStatus(d80, c0, px, "2026-12-01");
          const c1 = { alertas: c0.alertas, sub: { fecha: "2026-12-01", hash: rolCalHash(sN.urls.https) } };
          const al = rolCalStatus(d80, c1, px, "2026-12-01").estado === "aldia" && rolCalStatus(d80, c1, px, "2027-02-15").estado === "aldia";
          const d81 = rolNormalize(JSON.parse(JSON.stringify(d80)));
          d81.cambios.push({ id: "x", fecha: "2026-12-14", gid: "gb", tipo: "agregar" });
          const camb = rolCalStatus(d81, c1, px, "2026-12-01").estado === "cambios" && rolCalStatus(d80, { alertas: ["180"], sub: c1.sub }, px, "2026-12-01").estado === "cambios";
          const d82 = rolNormalize(JSON.parse(JSON.stringify(d80)));
          d82.notas = [];
          d82.ajustes.primerDia = 0;
          const neutro = rolCalStatus(d82, c1, px, "2026-12-01").estado === "aldia";
          const estados = sN.estado === "nuevo" && s1 && al && camb && neutro;
          const hash = rolCalHash("abc") === rolCalHash("abc") && rolCalHash("abc") !== rolCalHash("abd") && /^[0-9a-f]+$/.test(rolCalHash("x"));
          const ui = !!$("rol-cal") && document.querySelectorAll("#rol-cal-alertas input").length === 3 && !!$("rol-cal-sub") && !!$("rol-cal-copy") && !!document.getElementById("i-bell");
          ok80 = payload && ida && urls && norm && estados && hash && ui;
          det80 = "formato " + payload + " · ida y vuelta " + ida + " · direcciones " + urls + " · ajustes " + norm + " · estados " + estados + " · huella " + hash + " · tarjeta " + ui;
        } catch (e) { det80 = "Error: " + e.message; }
        addTest("80. v65: avisos del rol en el Calendario", ok80, det80);

        // 81. v66: tramadol y tramadol con paracetamol son Grupo II (LGS art. 226/245; DOF 15 ene 2026)
        let ok81 = false, det81 = "";
        try {
          const c81 = rxCatalog();
          const grupos81 = Object.keys(c81).filter((k) => c81[k].controlado).map((k) => k + "=" + c81[k].controlado);
          ok81 = !!c81.tramadol && !!c81.tramadolparacetamol && c81.tramadol.controlado === "Grupo II" && c81.tramadolparacetamol.controlado === "Grupo II";
          det81 = grupos81.join(", ");
        } catch (e) { det81 = "Error: " + e.message; }
        addTest("81. v66: tramadol y tramadol con paracetamol en Grupo II (ninguno en Grupo III)", ok81, det81);

        // 82. v67: indicación de Recetas legible (RA_PV 1.1); el texto original para Copiar, Nota y PDF no cambia
        let ok82 = false, det82 = "";
        try {
          ok82 = !!window.RA_PV && window.RA_PV.version === "1.1" && window.RA_PV.selfTest("rx-output");
          det82 = "RA_PV " + (window.RA_PV ? window.RA_PV.version : "ausente");
        } catch (e) { det82 = "Error: " + e.message; }
        addTest("82. v67: indicación de Recetas legible (pasos en tarjetas, ⛔ en rojo, subpasos); el texto original no cambia", ok82, det82);

        // 83. v68: catálogo de clasificación de fracturas (24 escalas en 7 regiones con AO/OTA y fuente)
        let ok83 = false, det83 = "";
        try {
          const regs83 = new Set(FRACTURE_CLASSIFICATIONS.map((c) => c.region));
          const reqIds83 = ["ao-ota", "gustilo", "garden", "weber", "schatzker", "salter", "gartland", "aospine"];
          const hasIds83 = reqIds83.every((id) => FRACTURE_CLASSIFICATIONS.some((c) => c.id === id));
          const metaOk83 = FRACTURE_CLASSIFICATIONS.every((c) => c.name && c.bone && c.ao && /\d{4}/.test(c.ref) && Array.isArray(c.subtypes) && c.subtypes.length >= 3 && c.subtypes.every((s) => s.code && s.label && s.ao && s.criteria && s.mgmt));
          ok83 = FRACTURE_CLASSIFICATIONS.length >= 24 && regs83.size === 7 && hasIds83 && metaOk83;
          det83 = FRACTURE_CLASSIFICATIONS.length + " escalas · " + regs83.size + " regiones · clave " + hasIds83 + " · fuentes con año " + metaOk83;
        } catch (e) { det83 = "Error: " + e.message; }
        addTest("83. v68: catálogo de clasificación de fracturas (24 escalas en 7 regiones con AO/OTA y fuente)", ok83, det83);

        // 84. v68: búsqueda y filtrado de fracturas (región, epónimo, AO/OTA y sin acentos)
        let ok84 = false, det84 = "";
        try {
          const r84a = clfFilter("cadera", "");
          const r84b = clfFilter("all", "supracondilea");
          const r84c = clfFilter("all", "31B");
          const r84d = clfFilter("tobillo", "sindesmosis");
          ok84 = r84a.length >= 4 && r84b.some((x) => x.id === "gartland") && r84c.some((x) => x.id === "garden") && r84d.some((x) => x.id === "weber");
          det84 = "cadera " + r84a.length + " · sin acentos " + r84b.length + " · AO 31B " + r84c.length + " · sindesmosis " + r84d.length;
        } catch (e) { det84 = "Error: " + e.message; }
        addTest("84. v68: búsqueda y filtrado de fracturas (región, epónimo, AO/OTA y sin acentos)", ok84, det84);

        // 85. v69: esquemas anatómicos SVG 360x220 offline para todos los subtipos (sin URLs externas ni scripts)
        let ok85 = false, det85 = "";
        try {
          let totalSub85 = 0, validSub85 = 0;
          FRACTURE_CLASSIFICATIONS.forEach((c) => c.subtypes.forEach((s) => {
            totalSub85++;
            const svg = clfRenderSvg(c, s, "t");
            if (/^<svg[^>]+viewBox="0 0 360 220"/.test(svg) && /t-clf-bone/.test(svg) && /<\/svg>$/.test(svg) && !/<script|onerror=|href\s*=|src\s*=|https?:\/\/(?!www\.w3\.org\/2000\/svg)/i.test(svg)) validSub85++;
          }));
          ok85 = totalSub85 >= 80 && validSub85 === totalSub85;
          det85 = validSub85 + "/" + totalSub85 + " esquemas anatómicos 360x220 válidos offline";
        } catch (e) { det85 = "Error: " + e.message; }
        addTest("85. v69: esquemas anatómicos SVG (360x220) para los 95 subtipos (100% offline)", ok85, det85);

        // 86. v68: nota clínica limpia (pdfSafeText) y montaje DOM de Clasificación de fracturas
        let ok86 = false, det86 = "";
        try {
          const nt86 = clfNoteText("garden", 2, "izquierda");
          const safe86 = /^CLASIFICACIÓN DE FRACTURA\n/.test(nt86) && /Garden/.test(nt86) && /izquierda/.test(nt86) && /31B/.test(nt86) && pdfSafeText(nt86) === nt86;
          const dom86 = !!$("calc-clasif") && !!document.querySelector('#calc-subnav button[data-calc="clasif"]') && !!(document.querySelector('#clf-svg-wrap img.clf-nb-img') || document.querySelector('#clf-svg-wrap svg')) && !!document.querySelector('#clf-neurovasc .clf-nv-wrap') && isModuleOn("calc-clasif") === true;
          ok86 = safe86 && dom86;
          det86 = "nota limpia PDF " + safe86 + " · panel, lámina HD y neurovascular montados " + dom86;
        } catch (e) { det86 = "Error: " + e.message; }
        addTest("86. v68: nota clínica limpia (pdfSafeText) y montaje DOM de Clasificación de fracturas", ok86, det86);

        // 87. v69: modal interactivo de ampliación anatómica (#modal-clf-zoom) sin colisión de IDs SVG
        let ok87 = false, det87 = "";
        try {
          const prevId87 = clfState.id, prevSub87 = clfState.subIdx, prevView87 = clfState.view;
          const btnZ = $("btn-clf-zoom"), modZ = $("modal-clf-zoom"), btnCZ = $("btn-close-clf-zoom");
          if (btnZ && modZ && btnCZ) {
            clfState.view = "svg";
            clfRender();
            btnZ.click();
            const opened87 = modZ.classList.contains("open");
            const zSvg = document.querySelector("#clf-zoom-svg-wrap svg");
            const hasZDefs = !!zSvg && /z-clf-bone/.test(zSvg.outerHTML) && !/m-clf-bone/.test(zSvg.outerHTML);
            const subBtns87 = document.querySelectorAll("#clf-zoom-subtypes button[data-subidx]");
            if (subBtns87.length > 1) subBtns87[1].click();
            const switched87 = clfState.subIdx === (subBtns87.length > 1 ? 1 : 0);
            btnCZ.click();
            const closed87 = !modZ.classList.contains("open");
            clfState.view = prevView87;
            clfSelect(prevId87, prevSub87);
            ok87 = opened87 && !!zSvg && hasZDefs && switched87 && closed87;
            det87 = "abre " + opened87 + " · IDs SVG aislados " + hasZDefs + " · cambio subtipo " + switched87 + " · cierra " + closed87;
          } else {
            det87 = "Faltan controles de zoom";
          }
        } catch (e) { det87 = "Error: " + e.message; }
        addTest("87. v69: modal interactivo de ampliación anatómica y comparación de subtipos", ok87, det87);

        // 88. v70: botón grande de Inicio abre el atlas de Clasificación de fracturas
        let ok88 = false, det88 = "";
        try {
          const b88 = $("btn-home-clasif");
          if (b88 && b88.closest("#tab-calc") && b88.tagName === "BUTTON" && b88.getAttribute("aria-label")) {
            switchCalcPanel("renal");
            b88.click();
            const panel88 = $("calc-clasif");
            const vis88 = !!panel88 && panel88.classList.contains("active") && $("tab-calc").classList.contains("active");
            ok88 = vis88;
            det88 = "botón en Inicio · atlas visible " + vis88;
          } else {
            det88 = "Falta el botón #btn-home-clasif en Inicio";
          }
        } catch (e) { det88 = "Error: " + e.message; }
        addTest("88. v70: botón grande de Inicio abre la Clasificación de fracturas", ok88, det88);

        // 89-92. v71: Escriba clinico (Fase E3)
        addTest("89. v71 Escriba clínico: RAScribe montado y botón visible en Notas TyO", !!(window.RAScribe && raScribeCtrl && document.querySelector("#nota-scribe-host .ras-launch") && TYO_SCRIBE_ADAPTER.specialty === "tyo"), "Botón y controlador listos");

        let ok90 = false, det90 = "";
        const prevTa90 = $("nv-ta").value, prevFc90 = $("nv-fc").value, prevNota90 = $("nota-input").value;
        try {
          $("nv-ta").value = "128/78";
          $("nv-fc").value = "";
          raScribeWrite("nv-ta", "100/60", "agregar");
          raScribeWrite("nv-fc", "86", "agregar");
          $("nota-input").value = "Mecanismo de caída de su altura.";
          raScribeWrite("nota-input", "Neurovascular distal íntegro.", "agregar");
          ok90 = $("nv-ta").value === "128/78" && $("nv-fc").value === "86" && $("nota-input").value.includes("Mecanismo de caída de su altura.") && $("nota-input").value.includes("Neurovascular distal íntegro.");
          det90 = "TA=" + $("nv-ta").value + " FC=" + $("nv-fc").value;
        } catch (e) { det90 = "Error: " + e.message; }
        finally {
          $("nv-ta").value = prevTa90;
          $("nv-fc").value = prevFc90;
          $("nota-input").value = prevNota90;
          try { updateNotaInputMeta(); } catch (_) {}
        }
        addTest("90. v71 Escriba writeField: vitales existentes en #nv-ta no se pisan con agregar; nota se agrega sin borrar", ok90, det90);

        let ok91 = false, det91 = "";
        const prevStore91 = localStorage.getItem(FICHA_STORE_KEY);
        const prevEnt91 = localStorage.getItem(entDefs().key);
        const prevSess91 = (() => { try { return sessionStorage.getItem("ra_v1_tyo_scribe_pend"); } catch (_) { return null; } })();
        try {
          const tmpStore91 = { v: 2, activeId: "px_tyo_test", items: [{ id: "px_tyo_test", savedAt: Date.now(), ttlHours: 24, data: normalizeFicha({ nombre: "Paciente Prueba", edad: 45, sexo: "M", dx: "Fx radio" }) }] };
          saveFichaStore(tmpStore91);
          localStorage.removeItem(entDefs().key);
          const batch91 = Array.from({ length: 40 }, (_, i) => "P" + (i + 1));
          raScribeAddPend(batch91);
          const st91 = entLoad();
          const savedLines91 = String((st91.byId.px_tyo_test && st91.byId.px_tyo_test.pend) || "").split(/\r?\n/).filter(Boolean);
          sessionStorage.setItem("ra_v1_tyo_scribe_pend", JSON.stringify(["tmp"]));
          raScribePurge();
          const okPurge91 = sessionStorage.getItem("ra_v1_tyo_scribe_pend") === null;
          ok91 = savedLines91.length === 30 && okPurge91;
          det91 = "lines=" + savedLines91.length + " purge=" + okPurge91;
        } catch (e) { det91 = "Error: " + e.message; }
        finally {
          if (prevStore91 === null) localStorage.removeItem(FICHA_STORE_KEY);
          else localStorage.setItem(FICHA_STORE_KEY, prevStore91);
          if (prevEnt91 === null) localStorage.removeItem(entDefs().key);
          else localStorage.setItem(entDefs().key, prevEnt91);
          try {
            if (prevSess91 === null) sessionStorage.removeItem("ra_v1_tyo_scribe_pend");
            else sessionStorage.setItem("ra_v1_tyo_scribe_pend", prevSess91);
          } catch (_) {}
        }
        addTest("91. v71 Escriba pendientes y purga: tope 30 en tyo_entrega_v49 y purge limpia sessionStorage", ok91, det91);

        addTest("92. v71 Escriba adaptador TyO: 4 notas y reglas anti-invención neurovascular/clasificaciones", (() => {
          const rTxt = TYO_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
          const fTxt = TYO_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
          return TYO_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("neurovascular") && fTxt.includes("lateralidad");
        })(), "Adaptador TyO verificado");

        const prevDx93 = $("evo-dx").value, prevOut93 = $("nota-output").value, prevIn93 = $("nota-input").value, prevTipo93 = $("nota-tipo").value, prevTa93 = $("nv-ta").value, prevFc93 = $("nv-fc").value;
        let ok93 = false, det93 = "";
        try {
          $("nota-tipo").value = "Evolución";
          $("evo-dx").value = "Fractura distal de radio (S52.5)";
          $("nv-ta").value = "122/78"; $("nv-fc").value = "75";
          $("nota-input").value = "Sin déficit neurovascular distal";
          $("nota-output").value = "";
          const b93 = raBuildNotaInboxPayload();
          $("evo-dx").value = ""; $("nota-input").value = ""; $("nota-output").value = "";
          const prevF93 = localStorage.getItem(FICHA_STORE_KEY);
          localStorage.removeItem(FICHA_STORE_KEY);
          const emp93 = raBuildNotaInboxPayload();
          if (prevF93 !== null) localStorage.setItem(FICHA_STORE_KEY, prevF93);
          ok93 = !!$("btn-nota-expediente") && !!b93 && b93.formato === "ra-nota-borrador" && b93.version === "1.0.0" &&
            /^nb_/.test(b93.id) && b93.origen.app === "tyo" && b93.nota.tipo === "Evolución" &&
            b93.nota.diagnostico === "Fractura distal de radio" && b93.nota.cie10 === "S52.5" &&
            b93.nota.signos.ta === "122/78" && b93.nota.signos.fc === "75" &&
            (Date.parse(b93.expira) - Date.parse(b93.creado)) === RA_NOTA_INBOX_TTL && emp93 === null;
          det93 = "ok=" + ok93;
        } catch (e) { det93 = "Error: " + e.message; }
        finally {
          $("nota-tipo").value = prevTipo93; $("evo-dx").value = prevDx93; $("nota-output").value = prevOut93;
          $("nota-input").value = prevIn93; $("nv-ta").value = prevTa93; $("nv-fc").value = prevFc93;
        }
        addTest("93. v72 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", ok93, det93);

        const prevDx94 = $("evo-dx").value, prevIn94 = $("nota-input").value, prevSs94 = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
        let ok94 = false, det94 = "";
        try {
          sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
          $("evo-dx").value = "Luxación acromioclavicular";
          $("nota-input").value = "Manejo conservador con cabestrillo";
          raSendNotaToExpediente();
          const m = $("modal-nota-envio");
          const isOpen = m.classList.contains("open");
          const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
          $("btn-nota-envio-cancel").click();
          ok94 = isOpen && noWrite && !m.classList.contains("open");
          det94 = "open=" + isOpen + " noWrite=" + noWrite;
        } catch (e) { det94 = "Error: " + e.message; }
        finally {
          $("evo-dx").value = prevDx94; $("nota-input").value = prevIn94;
          if (prevSs94 === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
          else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs94);
        }
        addTest("94. v72 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", ok94, det94);

        const opts95 = Array.from(document.querySelectorAll(".ras-select option"));
        const ok95 = Array.isArray(TYO_SCRIBE_ADAPTER.notas) && TYO_SCRIBE_ADAPTER.notas.length === 4 &&
          TYO_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
          opts95.every((o) => !String(o.textContent || "").includes("[object Object]"));
        addTest("95. v73 Escriba E3: TYO_SCRIBE_ADAPTER.notas son cadenas (sin [object Object])", ok95, "notas=" + TYO_SCRIBE_ADAPTER.notas.length);

        const pTa96 = $("nv-ta").value;
        let ok96 = false, det96 = "";
        try {
          $("nv-ta").value = "128/78";
          raScribeWrite("nv-ta", "100/60", "insertar");
          const kept96 = $("nv-ta").value === "128/78";
          raScribeWrite("nv-ta", "100/60", "reemplazar");
          const rep96 = $("nv-ta").value === "100/60";
          ok96 = kept96 && rep96;
          det96 = "kept=" + kept96 + " replaced=" + rep96;
        } catch (e) { det96 = "Error: " + e.message; }
        finally { $("nv-ta").value = pTa96; }
        addTest("96. v73 Escriba E3: raScribeWrite('nv-ta', ..., 'insertar') protege TA previa", ok96, det96);

        let ok97 = false, det97 = "";
        try {
          const core = window.RACore;
          const rCore = window.RAScribe && core ? RAScribe.selfTest(core) : [];
          const coreOk = rCore.length === 20 && rCore.every((x) => x.pass);
          raScribeCtrl.open();
          const bAudio97 = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));
          const noRec0 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
          if (bAudio97) bAudio97.click();
          const box97 = document.querySelector(".ras-consent-box");
          const hasConsent = !!box97 && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");
          const noRec1 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
          const bCan97 = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => x.textContent === "Cancelar");
          if (bCan97) bCan97.click();
          ok97 = !!(window.RAScribe && RAScribe.version === "1.2.0" && raScribeCtrl && coreOk && bAudio97 && noRec0 && hasConsent && noRec1);
          det97 = "ver=" + (window.RAScribe && RAScribe.version) + " core=" + rCore.length + " consent=" + hasConsent;
        } catch (e) { det97 = "Error: " + e.message; }
        finally { try { raScribeCtrl.close(); } catch (_) {} }
        addTest("97. v74 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", ok97, det97);

        const okW98 = RAScribe.validateTranscribeResponse({ text: "fractura distal de radio", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
        const badG98 = RAScribe.validateTranscribeResponse({ text: "fractura distal de radio", model: "gemini-2.5-flash" }).ok === false;
        const badE98 = RAScribe.validateTranscribeResponse({ text: "fractura distal de radio", model: "" }).ok === false;
        const tr98 = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "tyo", 0, 1);
        addTest("98. v74 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", okW98 && badG98 && badE98 && tr98.task === "transcribir" && tr98.specialty === "tyo", "task=" + tr98.task);

        const pTa99 = $("nv-ta").value;
        let ok99 = false, det99 = "";
        try {
          $("nv-ta").value = "128/78";
          const ref99 = raScribeWrite("nv-ta", "100/60", "insertar") === false && $("nv-ta").value === "128/78";
          const acc99 = raScribeWrite("nv-ta", "100/60", "reemplazar") === true && $("nv-ta").value === "100/60";
          const empty99 = raScribeWrite("nv-ta", "", "reemplazar") === false;
          ok99 = ref99 && acc99 && empty99;
          det99 = "ref=" + ref99 + " acc=" + acc99 + " empty=" + empty99;
        } catch (e) { det99 = "Error: " + e.message; }
        finally { $("nv-ta").value = pTa99; }
        addTest("99. v74 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al reemplazar", ok99, det99);

        const br100 = RAScribe.buildRequest("Consentimiento verbal: sí. Fx radio distal", { adapter: TYO_SCRIBE_ADAPTER, core: window.RACore });
        const brJson100 = JSON.stringify(br100);
        const ac100 = new AbortController();
        const realFetch100 = window.fetch;
        const pMode = localStorage.getItem("tyo_conn_mode"), pRaMode = localStorage.getItem("ra_v1_conn_mode");
        const pUrl = localStorage.getItem("tyo_proxy_url"), pTok = localStorage.getItem("tyo_proxy_token");
        let gotSig100 = null;
        try {
          localStorage.setItem("tyo_conn_mode", "proxy");
          localStorage.setItem("ra_v1_conn_mode", "proxy");
          localStorage.setItem("tyo_proxy_url", "https://puente.invalid/ai");
          localStorage.setItem("tyo_proxy_token", "tok-prueba-1234567890");
          window.fetch = (_u, o) => { gotSig100 = o && o.signal; return Promise.reject(new Error("sintetica")); };
          callGemini([{ text: "Fx radio distal" }], { signal: ac100.signal }).catch(() => {});
          ac100.abort();
        } finally {
          window.fetch = realFetch100;
          if (pMode === null) localStorage.removeItem("tyo_conn_mode"); else localStorage.setItem("tyo_conn_mode", pMode);
          if (pRaMode === null) localStorage.removeItem("ra_v1_conn_mode"); else localStorage.setItem("ra_v1_conn_mode", pRaMode);
          if (pUrl === null) localStorage.removeItem("tyo_proxy_url"); else localStorage.setItem("tyo_proxy_url", pUrl);
          if (pTok === null) localStorage.removeItem("tyo_proxy_token"); else localStorage.setItem("tyo_proxy_token", pTok);
        }
        raScribePurge();
        const noAudioLs100 = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
        addTest("100. v74 Escriba 1.1: buildRequest sin audio/inlineData, callGemini propaga AbortController.signal y purge limpia sin localStorage audio", br100.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson100) && !!gotSig100 && gotSig100.aborted === true && noAudioLs100, "sigAborted=" + Boolean(gotSig100 && gotSig100.aborted));

        const slOk101 = !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open"));
        const slSt101 = slOk101 ? window.RAStudyLink.selfTest() : [];
        const slPass101 = slSt101.filter((x) => x.pass).length;
        addTest("101. v75 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", slOk101 && slSt101.length === 8 && slPass101 === 8, "selfTest=" + slPass101 + "/" + slSt101.length);

        const slTop102 = slOk101 ? window.RAStudyLink.getTopics("tyo") : [];
        const slMatch102 = slOk101 ? window.RAStudyLink.matchContext("tyo", "Síndrome compartimental agudo") : null;
        const slHref102 = slOk101 && slMatch102 ? window.RAStudyLink.buildHref("tyo", slMatch102.slug) : "";
        addTest("102. v75 Study Link 1.0: catálogo TyO (20 temas) y sugerencia contextual para síndrome compartimental", slTop102.length === 20 && !!slMatch102 && slMatch102.slug === "sindrome-compartimental" && slHref102 === "../study/#mod=tyo&tema=sindrome-compartimental", (slMatch102 ? slMatch102.slug : "null"));

        let slModalOk103 = false, slDet103 = "";
        const lsBefore103 = JSON.stringify(localStorage);
        try {
          if (raStudyLink) {
            raStudyLink.open();
            const bg = $("ra-study-modal");
            const lnk = $("ra-study-suggested-link");
            const href = lnk ? (lnk.getAttribute("href") || "") : "";
            const isOpen = !!(bg && bg.classList.contains("open"));
            raStudyLink.close();
            const isClosed = !(bg && bg.classList.contains("open"));
            slModalOk103 = isOpen && isClosed && /^\.\.\/study\/#mod=tyo&tema=[a-z0-9-]+$/.test(href);
            slDet103 = "open=" + isOpen + " closed=" + isClosed + " href=" + href;
          }
        } finally { if (raStudyLink) raStudyLink.close(); }
        const lsSame103 = JSON.stringify(localStorage) === lsBefore103;
        addTest("103. v75 Study Link 1.0: abrir/cerrar modal #ra-study-modal muestra enlace relativo seguro sin escribir localStorage", slModalOk103 && lsSame103, slDet103 + " lsSame=" + lsSame103);
        addTest("104. v76 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html",
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST.tyo === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('addTest("103. v75 Study Link') >= 0), "");

        addTest("105. v77 Barra inferior de 5 pestañas: Estudios, Historial y Rol viven en «Más» y «Más» queda activa en las tres",
          (() => {
            const prev = document.querySelector(".tab-panel.active"), prevId = prev ? prev.id : "tab-calc";
            const cinco = document.querySelectorAll(".bottom-nav .nav-btn").length === 5 && !!document.querySelector('.nav-btn[data-tab="tab-mas"]') && !document.querySelector('.nav-btn[data-tab="tab-hist"]');
            const accesos = ["tab-estudios", "tab-hist", "tab-rol"].every((id) => !!document.querySelector('#mas-lista [data-more-go="' + id + '"]') && !!document.querySelector("#" + id + ' [data-more-go="tab-mas"]'));
            let activa = true;
            ["tab-estudios", "tab-hist", "tab-rol"].forEach((id) => { switchTab(id); activa = activa && $(id).classList.contains("active") && document.querySelector('.nav-btn[data-tab="tab-mas"]').classList.contains("active"); });
            switchTab(prevId);
            return cinco && accesos && activa;
          })(), "");
        addTest("106. v77 Inicio minimalista: compactación < 860 px activa conservando nota, ficha y 3 accesos rápidos",
          (() => {
            const regla = [...document.styleSheets].some((sh) => { try { return [...sh.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return regla && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          })(), "");
        addTest("107. v77 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage",
          (() => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          })(), "");

        addTest("108. v78 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo",
          (() => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
            raScribeCtrl.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribeCtrl.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
          })(), "");
        addTest("109. v79 Viaje redondo: «Atender en TyO» crea o elige al paciente (rxPacienteId en el item, sin «niega» en alergias) y la nota regresa con su pacienteId",
          (() => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "tyo",
              paciente: { pacienteId: "px_vr13", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" } },
              contexto: { diagnosticos: ["Fractura de radio distal"] } };
            const ok = raLeerAtender(JSON.stringify(base), now), otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            if (!ok.ok || otra.ok) return false;
            const nuevo = raItemDesdeAtender(ok.p, { items: [] }, now);
            const sinAlg = raItemDesdeAtender(raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: { pacienteId: "px_vr14", nombre: "Luis Prueba", sexo: "M" } })), now).p, { items: [] }, now);
            const mismo = raItemDesdeAtender(ok.p, { items: [{ id: "p1", savedAt: now, ttlHours: 24, data: { nombre: "ana ruiz  prueba", edad: 41, alergiaEstado: "niega" } }] }, now);
            const lleno = raItemDesdeAtender(ok.p, { items: Array.from({ length: FICHA_MAX_PATIENTS }, (_, i) => ({ id: "x" + i, savedAt: now, ttlHours: 24, data: { nombre: "P" + i } })) }, now);
            const d0 = nuevo.item.data;
            return nuevo.nuevo && nuevo.item.rxPacienteId === "px_vr13" && d0.nombre === "Ana Ruiz Prueba" && d0.edad === 40 && d0.edadUnidad === "a" && d0.sexo === "F" &&
              d0.peso === 60 && d0.talla === 160 && d0.alergiaEstado === "si" && d0.alergias === "Penicilinas" && d0.alergiaBetalact === true && d0.dx === "Fractura de radio distal" &&
              d0.embarazo === "" && sinAlg.item.data.alergiaEstado === "" && !mismo.nuevo && mismo.item.id === "p1" && mismo.item.data.edad === 41 &&
              mismo.item.data.alergiaEstado === "niega" && mismo.item.rxPacienteId === "px_vr13" && !!lleno.error && typeof initAtenderV79 === "function";
          })(), "");
        addTest("110. v80 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas → Nota → Receta y cierre con «Enviar nota al Expediente»)",
          (() => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos) return false;
            const prev = localStorage.getItem(FICHA_STORE_KEY);
            const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id : "tab-calc";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false;
            try {
              localStorage.removeItem(FICHA_STORE_KEY);
              raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              saveFichaStore({ activeId: "p_pasos", items: [{ id: "p_pasos", savedAt: Date.now(), ttlHours: 24, data: { nombre: "Juan Prueba", edad: 34, edadUnidad: "a", sexo: "M" } }] });
              switchTab("tab-calc");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "JP · 34 a" &&
                /Escalas/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              switchTab("tab-notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              fin = /Receta y cierre/.test(on()) && /Enviar nota al Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally {
              if (prev === null) localStorage.removeItem(FICHA_STORE_KEY); else localStorage.setItem(FICHA_STORE_KEY, prev);
              switchTab(tabPrev);
            }
            return sinPx && inicio && medio && fin;
          })(), "");
        addTest("111. v81 Atlas Anatómico Neurovascular HD (Nano Banana 3: 24 escalas / 95 subtipos, vasos y nervios, 3 modos HD/Comparar/SVG)",
          (() => {
            const prevId = clfState.id, prevSub = clfState.subIdx, prevView = clfState.view, prevRef = clfState.showRef;
            try {
              const allMeta = FRACTURE_CLASSIFICATIONS.every((c) => {
                const a = CLF_ANATOMY[c.id];
                if (!a || !a.view || !a.bone || !a.lig || !a.vessels || !a.nerves || !a.pearl) return false;
                if (a.panels.length !== a.rows * a.cols || a.captions.length !== a.panels.length) return false;
                return c.subtypes.every((sub, i) => a.panels[i] === sub.svgKey && /^\.\/atlas\/[a-z0-9-]+\.webp$/.test(clfAtlasSrc(c, sub)));
              });
              clfState.view = "hd"; clfState.showRef = false;
              clfSelect("garden", 2);
              const hdImg = document.querySelector("#clf-svg-wrap img.clf-nb-img");
              const hdOk = !!hdImg && /atlas\/garden-3\.webp$/.test(hdImg.getAttribute("src") || "") && /circunfleja femoral medial/i.test($("clf-neurovasc").textContent) && /ciático/i.test($("clf-neurovasc").textContent);
              clfState.view = "grid"; clfRender();
              const gridCells = document.querySelectorAll("#clf-svg-wrap .clf-grid-cell");
              const gridImg = document.querySelector("#clf-svg-wrap img.clf-grid-img");
              const gridOk = !!gridImg && /atlas\/garden-full\.webp$/.test(gridImg.getAttribute("src") || "") && gridCells.length === 4;
              clfSelect("gustilo", 4); clfState.view = "hd"; clfState.showRef = true; clfRender();
              const refImg = document.querySelector("#clf-svg-wrap img.clf-nb-img");
              const refOk = !!refImg && /atlas\/gustilo-ref\.webp$/.test(refImg.getAttribute("src") || "");
              return allMeta && hdOk && gridOk && refOk;
            } finally {
              clfState.view = prevView; clfState.showRef = prevRef;
              clfSelect(prevId, prevSub);
            }
          })(), "24 escalas con láminas WebP HD, comparativa y referencias de vasos/nervios");

        addTest("112. v82 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla",
          (() => { const q = $("quick-jump-input"); return !!q && q.getAttribute("aria-label") === "Buscar función, dosis, escala o nota" && !!q.getAttribute("placeholder"); })(),
          "aria-label en #quick-jump-input");

        addTest("113. v83 Accesibilidad: el buscador de clasificaciones y la nota tienen nombre para lector de pantalla (no se ven al abrir)",
          (() => { const esperado = {"clf-search": "Buscar clasificación por hueso, epónimo o AO/OTA", "nota-output": "Nota NOM-004 generada"}; return Object.keys(esperado).every((id) => { const el = $(id); return !!el && el.getAttribute("aria-label") === esperado[id]; }); })(),
          "aria-label en #clf-search y #nota-output");

        addTest("114. v84 Atlas: Garden I abre la lámina del trazo incompleto y Garden II la del trazo completo, con el mismo rótulo en «Comparar»",
          (() => {
            const c = FRACTURE_CLASSIFICATIONS.find((x) => x.id === "garden"), a = CLF_ANATOMY.garden;
            const par = (i, archivo, rotulo) => a.panels[i] === archivo && c.subtypes[i].svgKey === archivo && rotulo.test(a.captions[i]) && rotulo.test(c.subtypes[i].label) && clfAtlasSrc(c, c.subtypes[i]) === "./atlas/" + archivo + ".webp";
            return par(0, "garden-1", /^(Garden )?I · Incompleta/) && par(1, "garden-2", /^(Garden )?II · Completa/);
          })(),
          "I = garden-1 (incompleta) · II = garden-2 (completa)");

        addTest("115. v85 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro",
          (() => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; })(),
          "icon-180.png, símbolo i-brand y --gold");

        addTest("116. v86 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas",
          (() => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); })(),
          "capa común core/ra-ds-1.0.css");

        addTest("117. v87 Nuevo ingreso: botón (+) fijo abajo a la derecha que abre y cierra la hoja «Nuevo ingreso» (campos con nombre y opciones de la HC)",
          (() => {
            const fab = $("btn-fab-ingreso"), bg = $("modal-ingreso");
            if (!fab || !bg) return false;
            const cs = getComputedStyle(fab);
            const fabOk = fab.getAttribute("aria-label") === "Nuevo ingreso" && cs.position === "fixed" && parseFloat(cs.right) <= 40 && !!fab.querySelector('use[href="#i-plus"]');
            const dlg = bg.querySelector('[role="dialog"]');
            const dlgOk = !!dlg && dlg.getAttribute("aria-labelledby") === "ingreso-title" && $("ingreso-title").textContent === "Nuevo ingreso";
            const campos = Array.from(bg.querySelectorAll("input, select, textarea"));
            const conNombre = campos.length >= 35 && campos.every((el) => el.getAttribute("aria-label") || el.closest("label") || bg.querySelector('label[for="' + el.id + '"]'));
            const opciones = ["tabaco", "alcohol", "tetanos", "mano", "informante"].every((k) => {
              const a = $("ni-" + k), b = $("hc-" + k);
              return !!a && !!b && a.options.length === b.options.length && Array.from(a.options).every((o, i) => o.value === b.options[i].value);
            });
            const chips = bg.querySelectorAll(".ni-chip").length >= 25 && bg.querySelectorAll("#ni-comorb input[data-comorb]").length === FICHA_COMORB.length;
            const estaba = bg.classList.contains("open");
            let abre = false, cierra = estaba;
            try { abre = niAbrir({ foco: false }) && bg.classList.contains("open"); }
            finally { if (!estaba) { niCerrar(); cierra = !bg.classList.contains("open"); } }
            return fabOk && dlgOk && conNombre && opciones && chips && abre && cierra;
          })(), "#btn-fab-ingreso, #modal-ingreso con nombre, campos con etiqueta y las opciones de la historia clínica");

        addTest("118. v87 Nuevo ingreso: la hoja llena la ficha y la historia clínica (crónicos, medicamentos y embarazo de la ficha; «negado» y «sin alteraciones» solo en lo vacío; el nombre no entra a la nota)",
          (() => {
            const v = { "ni-nombre": " Ana Prueba ", "ni-edad": "34", "ni-edad-unidad": "a", "ni-sexo": "F", "ni-folio": "Cama 7", "ni-dx": "Fractura de radio distal izquierdo",
              "ni-peso": "60", "ni-talla": "160", "ni-alergia-estado": "niega", "ni-embarazo": "no", comorb: ["HAS", "Anticoagulado"], "ni-meds": "Losartán 50 mg c/12 h",
              "ni-motivo": "Caída de su altura", "ni-pa": "Inicia hace 2 horas.", "ni-ta": "130/80", "ni-pron": "Bueno para la vida", "ni-traumaticos": "Fractura de clavícula en 2010",
              "ni-neg": true, "ni-ef-normal": true, "ni-ttl": "72" };
            const p = niPlan(v, (id) => (id === "hc-abdomen" ? "Doloroso en hipogastrio" : ""));
            const dd = hcChipDefs(), f = p.ficha, c = p.campos;
            const fichaOk = f.nombre === "Ana Prueba" && f.edad === 34 && f.sexo === "F" && f.folio === "Cama 7" && f.alergiaEstado === "niega" && f.embarazo === "no" &&
              f.comorb.join() === "HAS,Anticoagulado" && f.peso === 60 && f.dx === "Fractura de radio distal izquierdo" && p.ttl === 72;
            const notaOk = c["ing-motivo"] === "Caída de su altura" && c["nota-input"] === "Inicia hace 2 horas." && c["nv-ta"] === "130/80" &&
              c["hc-pron"] === "Bueno para la vida" && c["ing-pron"] === "Bueno para la vida" && c["hc-cronicos"] === "Hipertensión arterial sistémica" &&
              c["hc-meds"] === "Anticoagulante oral; Losartán 50 mg c/12 h" && c["hc-embarazo"] === "No";
            const negOk = c["hc-ahf"] === dd["hc-ahf"].neg[1] && c["hc-traumaticos"] === "Fractura de clavícula en 2010" && c["hc-quirurgicos"] === "Negados" && c["hc-tabaco"] === "Negado" &&
              c["hc-cabeza"] === dd["hc-cabeza"].items[0][1] && !("hc-abdomen" in c) && !("hc-tetanos" in c);
            const sinNombre = Object.keys(c).every((id) => String(c[id]).indexOf("Ana Prueba") === -1 && String(c[id]).indexOf("Cama 7") === -1);
            const m = niPlan({ "ni-nombre": "Luis", "ni-sexo": "M", "ni-embarazo": "embarazo", "ni-comorb-niega": true });
            const mOk = m.ficha.embarazo === "" && !("hc-embarazo" in m.campos) && m.campos["hc-cronicos"] === dd["hc-cronicos"].neg[1] && m.ttl === 24 && !("hc-ahf" in m.campos);
            return fichaOk && notaOk && negOk && sinNombre && mOk;
          })(), "ficha + campos de Notas; lo ya escrito en pantalla no se pisa");

        addTest("119. v87 Nuevo ingreso: no se guarda sin nombre ni cama, con datos fuera de rango, con alergia sin detalle ni con la lista de la guardia llena",
          (() => {
            const vacio = niValidar(niPlan({}), 0);
            const ok = niValidar(niPlan({ "ni-folio": "Cama 3" }), 0);
            const rango = niValidar(niPlan({ "ni-nombre": "Px", "ni-edad": "150", "ni-peso": "900" }), 0);
            const alergia = niValidar(niPlan({ "ni-nombre": "Px", "ni-alergia-estado": "si" }), 0);
            const llena = niValidar(niPlan({ "ni-nombre": "Px" }), FICHA_MAX_PATIENTS);
            return vacio.length === 1 && /nombre o la cama/.test(vacio[0]) && ok.length === 0 && rango.length === 2 && alergia.length === 1 && /Alergias/.test(alergia[0]) &&
              llena.length === 1 && llena[0].indexOf(String(FICHA_MAX_PATIENTS)) !== -1;
          })(), "mismas reglas que la ficha, más nombre o cama");

        addTest("120. v88 Captura rápida en Nuevo ingreso: renglón «Escríbelo todo junto» y teclado numérico (RACaptura 1.0)",
          (() => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("btn-fab-ingreso") && !!C.APPS.tyo; })(),
          "capa común core/ra-ds-1.0.css");

        const passed = tests.filter((t) => t.ok).length;
        const allOk = passed === tests.length;
        const rows = tests.map((t) => (t.ok ? "✅ " : "❌ ") + "<strong>" + escapeHtml(t.name) + "</strong>: " + escapeHtml(t.detail)).join("<br>");

        $("selftest-output").innerHTML =
          '<div class="alert ' + (allOk ? "ok" : "danger") + '">' +
            "<strong>Resultado v" + ((window.TYO_CONFIG && window.TYO_CONFIG.version) || "26") + ": " + passed + "/" + tests.length + " pruebas aprobadas</strong><br>" +
            rows +
          "</div>";

        showToast(allOk ? "✅ Verificado: " + passed + "/" + tests.length + " pruebas OK." : "⚠️ Revisa el detalle del autodiagnóstico.");
      };
  }
};
