/* ANEST · autodiagnóstico determinístico de Resident Assist (apps/anest/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["anest"] = function (__raAmbito) {
  with (__raAmbito) {
    return function () {
    const res = [];
    const t = (name, cond, detail = "") => res.push({ name, pass: Boolean(cond), detail });

    // A. Configuración, Aislamiento y Caché (5)
    t("01. CACHE_NAME === 'anest-assist-v1.35'", ANEST_CFG.cacheName === "anest-assist-v1.35");
    t("02. Worker specialty === 'anest'", ANEST_CFG.specialty === "anest");
    t("03. Prefijo localStorage === 'anest_' (sin colisión tyo_)", ANEST_CFG.prefix === "anest_");
    t("04. Ruta publicada === 'apps/anest/'", ANEST_CFG.route === "apps/anest/");
    t("05. Conversor numeroALetras(1, 2, 15, 24, 100)", numeroALetras(1)==="UN" && numeroALetras(2)==="DOS" && numeroALetras(15)==="QUINCE" && numeroALetras(24)==="VEINTICUATRO" && numeroALetras(100)==="CIEN");

    // B. Motor Anestésico — 8 Calculadoras (15)
    const p1 = calcPesosInduccion({ sexo: "M", peso: 110, talla: 175, edad: 40 });
    t("06. IBW Devine hombre 175 cm ≈ 70.6 kg", Math.abs(p1.ibw - 70.6) < 0.2, `IBW=${p1.ibw}`);
    t("07. ABW 40% en obesidad 110 kg ≈ 86.3 kg", Math.abs(p1.abw - 86.3) < 0.3, `ABW=${p1.abw}`);
    t("08. LBW Janmahasatian < TBW en obesidad", p1.lbw > 60 && p1.lbw < 80, `LBW=${p1.lbw}`);
    const pEld = calcPesosInduccion({ sexo: "F", peso: 60, talla: 160, edad: 72 });
    const propEld = pEld.drugs.find((d) => d.nombre.includes("Propofol"));
    t("09. Reducción dosis Propofol en anciano ≥65 años", propEld && propEld.rango[1] === 1.5);
    const succi = p1.drugs.find((d) => d.nombre.includes("Succinilcolina"));
    t("10. Succinilcolina TBW respeta tope máx. 150 mg", succi && succi.hi === 150);

    const tv1 = calcBombaTIVA({ drugKey: "propofol", mode: "dose_to_ml", peso: 70, concMcgMl: 10000, value: 100 });
    t("11. TIVA Propofol 100 mcg/kg/min 70kg @10mg/mL = 42 mL/h", Math.abs(tv1.mlh - 42) < 0.1, `mL/h=${tv1.mlh}`);
    const tv2 = calcBombaTIVA({ drugKey: "propofol", mode: "ml_to_dose", peso: 70, concMcgMl: 10000, value: 42 });
    t("12. TIVA inverso 42 mL/h → 100 mcg/kg/min", Math.abs(tv2.dose - 100) < 0.2, `dose=${tv2.dose}`);
    const tv3 = calcBombaTIVA({ drugKey: "dexmedetomidina", mode: "dose_to_ml", peso: 80, concMcgMl: 4, value: 0.5 });
    t("13. Dexmedetomidina 0.5 mcg/kg/h 80kg @4mcg/mL = 10 mL/h", Math.abs(tv3.mlh - 10) < 0.1, `mL/h=${tv3.mlh}`);
    const tv4 = calcBombaTIVA({ drugKey: "norepinefrina", mode: "dose_to_ml", peso: 70, concMcgMl: 80, value: 0.1 });
    t("14. Norepinefrina 0.1 mcg/kg/min 70kg @80mcg/mL = 5.25 mL/h", Math.abs(tv4.mlh - 5.25) < 0.05, `mL/h=${tv4.mlh}`);

    const al1 = calcAnestLocal({ peso: 70, drug1: "bupi_sin", conc1Pct: 0.5, mgUsed1: 100, drug2: "lido_sin", mgUsed2: 150 });
    t("15. Bupivacaína simple 70kg máx 140 mg (28 mL 0.5%)", al1.maxMg === 140 && al1.maxMl === 28);
    t("16. Toxicidad aditiva mezcla AL >100% dispara alerta", al1.pctTox > 100 && al1.alertaTox === true, `pct=${al1.pctTox}%`);
    const alLow = calcAnestLocal({ peso: 50, drug1: "ropi_sin", conc1Pct: 0.75 });
    t("17. Intralipid 20% <70kg (50kg) bolo 75 mL y ≥70kg bolo 100 mL", alLow.intralipid.boloMl === 75 && al1.intralipid.boloMl === 100);

    const vaHigh = calcViaAerea({ mallampati: 3, patil: 2, bellhouse: 1, apertura: 2, cormack: 3, stopBangItems: 5 });
    t("18. Predictores VAD (Mallampati III + Cormack III + STOP-BANG 5) = Alto", vaHigh.cls === "danger" && vaHigh.sbHigh === true);
    const rq = calcRiesgoQx({ asa: "III", leePts: 3, apfelPts: 4, capriniPts: 6 });
    t("19. Riesgo Qx: Apfel 4 = 79% NVPO, Caprini 6 = Alto", rq.apfelPct === 79 && rq.capCat.includes("Alto"));
    const vt = calcVentilacion({ sexo: "M", talla: 170, vtMlKg: 7, peep: 5, pplat: 22, fr: 12, fgf: 0.8 });
    t("20. Ventilación: ΔP = 17 cmH2O dispara alerta roja", vt.drivingP === 17 && vt.cls === "danger");

    const fl = calcLiquidosABL({ peso: 70, horasAyuno: 6, tipoCx: "moderada", perfilEBV: "hombre", hbIni: 14, hbMin: 7 });
    t("21. Reposición 4-2-1 (70kg=110 mL/h), EBV=4900 mL, ABL simple=2450 mL", fl.mantH === 110 && fl.ebv === 4900 && fl.ablSimple === 2450);
    const bnm16 = calcReversionBNM({ peso: 70, bnm: "rocuronio", estadoTOF: "rescate16" });
    const bnmCis = calcReversionBNM({ peso: 70, bnm: "cisatracurio", estadoTOF: "profundo" });
    t("22. Sugammadex rescate 16 mg/kg = 1120 mg; cisatracurio sin sugammadex", bnm16.sugMg === 1120 && bnmCis.sugMg === 0);
    t("23. Ventanas ASRA contienen ≥10 anticoagulantes incluyendo DOACs y warfarina", Object.keys(ASRA_DRUGS).length >= 10 && ASRA_DRUGS.rivaroxaban.pre.includes("72 h"));

    // C. Crisis en Quirófano y UCPA (7)
    const hm = calcDantrolenoHM(80);
    t("24. Dantroleno HM 80kg: 200 mg inicial = 10 frascos (600 mL agua)", hm.inicialMg === 200 && hm.frascosIni === 10 && hm.aguaIniMl === 600);
    const eq = calcEquianalgesia({ fromKey: "morfina_iv", dose24h: 10, toKey: "oxicodona_vo", reductionPct: 30 });
    t("25. Equianalgesia 10 mg Morfina IV = 30 MME → Oxicodona VO 20 mg −30% = 14 mg", eq.mmeOral === 30 && eq.rawTarget === 20 && eq.safeTarget === 14);
    const ucOk = calcUCPA({ act: 2, resp: 2, circ: 2, conc: 2, spo2: 1, bromage: 1 });
    const ucNo = calcUCPA({ act: 2, resp: 2, circ: 2, conc: 2, spo2: 2, bromage: 2 });
    t("26. UCPA: Aldrete 9 + Bromage 1 = Apto; Aldrete 10 + Bromage 2 = No apto", ucOk.apto === true && ucNo.apto === false);
    t("27. CKD-EPI 2021 mujer 65a Cr 1.8 → TFG < 35 mL/min", calcCKDEPI2021(1.8, 65, "F") < 35);

    // D. Protocolos y Receta Art. 29–30 RIS (8)
    t("28. 8 protocolos anestésicos NOM-006/ASA presentes", ANEST_PROTOCOLS.length === 8);
    const rxAl = validateRxSelection({ selectedItems: [{ id: "ketorolaco", qty: 1 }], alergias: "AINEs" });
    t("29. Candado alergia AINE bloquea Ketorolaco", rxAl.hasBlocks && rxAl.ordinarios[0].blocked === true);
    const rxRen = validateRxSelection({ selectedItems: [{ id: "ketorolaco", qty: 1 }], gfr: 38 });
    t("30. Candado renal TFG 38 bloquea Ketorolaco", rxRen.hasBlocks && rxRen.ordinarios[0].blocked === true);
    const rxEmb = validateRxSelection({ selectedItems: [{ id: "tramadol", qty: 1 }, { id: "paracetamol", qty: 1 }], emb: true });
    t("31. Candado embarazo bloquea Tramadol y permite Paracetamol", rxEmb.controlados[0].blocked === true && rxEmb.ordinarios[0].blocked === false);
    const rxAnt = validateRxSelection({ selectedItems: [{ id: "ketorolaco", qty: 1 }], anticoag: true });
    t("32. Candado anticoagulación neuroaxial alerta sobre Ketorolaco", rxAnt.alerts.some((a) => a.msg.includes("ANTICOAGULACIÓN")));
    const rxG2 = validateRxSelection({ selectedItems: [{ id: "paracetamol", qty: 1 }, { id: "tramadol", qty: 2 }, { id: "clonazepam", qty: 1 }] });
    t("33. Controlados Grupo II separados con cantidad en letra", rxG2.ordinarios.length === 1 && rxG2.controlados.length === 2 && rxG2.controlados[0].qtyLetra === "2 (DOS)");
    const rxG1 = validateRxSelection({ selectedItems: [{ id: "morfina_vo", qty: 1 }] });
    t("34. Estupefaciente Grupo I emite alerta COFEPRIS Recetario Especial", rxG1.alerts.some((a) => a.msg.includes("COFEPRIS")));
    const recTxt = buildRecetaText(rxG2, "J.G.M.", "Postop", { edad: 40, peso: 70, alergias: "" });
    t("35. Texto de receta incluye bloque separado de controlados con DOS", recTxt.includes("RECETA SEPARADA") && recTxt.includes("2 (DOS)"));

    // E. Notas NOM-004/006, Glosario y Detector PII (5)
    t("36. 8 formatos de notas NOM-004 / NOM-006 disponibles", $("nota-tipo").options.length === 8);
    t("37. Glosario normaliza jerga mexicana (raquia, sonda OT, suga)", normalizeAnestJargon("Se hizo raquia sin sonda OT ni suga").includes("bloqueo subaracnoideo") && normalizeAnestJargon("suga").includes("sugammadex"));
    const pii1 = detectAndRedactPII("Paciente: Juan Carlos Pérez, CURP GARM850101HGTLRL09, tel 4451234567");
    t("38. Detector PII oculta nombre, CURP y teléfono", pii1.hasPII && pii1.sanitized.includes("[CURP_OCULTA]") && pii1.sanitized.includes("[TEL_OCULTO]") && !pii1.sanitized.includes("Juan Carlos"));
    const pii2 = detectAndRedactPII("Mallampati II, Cormack Lehane I, Aldrete 10, Bromage 0, Sugammadex 140 mg");
    t("39. Lista blanca PII preserva epónimos clínicos anestesiológicos", pii2.hasPII === false && pii2.sanitized.includes("Mallampati") && pii2.sanitized.includes("Sugammadex"));
    t("40. Plantilla Valoración preanestésica incluye NOM-006 Numeral 9.1", buildNotaTemplate("preanest").includes("NOM-006-SSA3-2011"));

    // F. Guardia, Labs/Gasometría, SBAR y Rol (5)
    const lg1 = analyzeLabsGaso({ hb: 6.8, plaq: 60000, inr: 1.7, k: 6.0, na: 140, cl: 100, hco3: 14, alb: 4.0, ph: 7.26, pco2: 29, po2: 80, fio2: 0.5, lact: 4.5 });
    t("41. Labs críticos detectan Hb<7, Plaq<75k, INR>1.4, K+>5.5 y Lactato≥4", lg1.alerts.length >= 5);
    t("42. Gasometría detecta Acidosis Metabólica AG elevado compensada (Winter) y Kirby <200", lg1.dxAB.includes("Acidosis metabólica") && lg1.dxAB.includes("Anion Gap elevado") && lg1.dxAB.includes("Winter") && lg1.kirby === 160);
    const sbar = buildSBARText({ ini: "M.A.R.", sala: "UCPA 2", edad: 50, sexo: "F", asa: "II", cx: "Colecistectomía", tecnica: "AGB", va: "Cormack I", alergias: "Negadas", balance: "+300 mL", analgesico: "Paracetamol + Ketorolaco", pendientes: "Vigilar EVA" });
    t("43. Entrega SBAR incluye secciones S/B/A/R y solo iniciales", sbar.includes("S — SITUACIÓN") && sbar.includes("M.A.R.") && sbar.includes("SOLO INICIALES"));
    const ics = exportRolICS({ "2026-12-01": "G", "2026-12-02": "P" }, 2026, 11);
    t("44. Exportador Rol .ics genera VCALENDAR válido", ics.includes("BEGIN:VCALENDAR") && ics.includes("DTSTART;VALUE=DATE:20261201") && ics.includes("END:VCALENDAR"));
    t("46. v1.1: perfil, puente y tema compartidos con Resident Assist (ra_v1_*); lo clínico sigue en anest_",
      RA_SHARED_MAP.medico === "ra_v1_med_nombre" && RA_SHARED_MAP.cedula === "ra_v1_med_cedula" && RA_SHARED_MAP.proxy_url === "ra_v1_proxy_url" &&
      RA_SHARED_MAP.theme === "ra_v1_theme" && !RA_SHARED_MAP.fichas_v1 && !RA_SHARED_MAP.history && !RA_SHARED_MAP.rol_v1 && !RA_SHARED_MAP.cedula_esp &&
      raPick("Dra. Nueva", "Viejo", "") === "Dra. Nueva" && raPick("", "Viejo", "") === "Viejo" && raPick(null, null, "x") === "x" && ANEST_CFG.version === "1.35");
    t("45. Validador de respaldo rechaza app ajena (app !== 'anest-assist')", validateBackupEnvelope({ app: "tyo-assist", iv: "x", salt: "y", ct: "z" }) === false && validateBackupEnvelope({ app: "anest-assist", iv: "x", salt: "y", ct: "z" }) === true);
    t("47. v1.2: interfaz homologada — nav sin emoji con simbolos existentes, marca sin texto 'An' y SOS presente", (() => {
      const navOk = Array.from(document.querySelectorAll(".bottom-nav .nav-btn .ico")).every((ico) => {
        const use = ico.querySelector("svg.ic use");
        if (!use) return false;
        const href = (use.getAttribute("href") || "").replace("#", "");
        return !!href && !!document.getElementById(href);
      });
      const noEmoji = !Array.from(document.querySelectorAll(".bottom-nav .nav-btn .ico")).some((ico) => /[\u{1F300}-\u{1FAFF}\u2600-\u27BF]/u.test(ico.textContent));
      const brandMark = document.querySelector(".brand-mark");
      const brandOk = !!brandMark && !brandMark.textContent.includes("An");
      const sosOk = !!document.getElementById("btn-sos");
      return navOk && noEmoji && brandOk && sosOk;
    })());

    t("48. v1.3: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", (() => {
      const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
      const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
      return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
    })());

    t("49. v1.4: Usa el núcleo RACore 1.0 (bridge.text/headers, crypto y formato anest-v1 con AAD)", (() => {
      if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
      const d1 = { candidates: [{ content: { parts: [{ text: "p0" }, { text: "p1" }] } }], text: "fb" };
      const d2 = { text: "solo" };
      const h = RACore.bridge.headers("tok-123", { tokenHeaders: ["X-TyO-Token"] });
      const env = RACore.backup.formats["anest-v1"].pack({ salt: "s", iv: "i", ct: "c" }, { version: "1.4", ts: "2026-12-03T00:00:00Z" });
      const un = RACore.backup.formats["anest-v1"].unpack(env);
      const dk = deriveAesKey("prueba-ra", new Uint8Array(16)); dk.catch(() => {});
      return RACore.bridge.text(d1, { order: "candidates", parts: "first", textFallback: false }) === "p0" &&
        RACore.bridge.text(d2, { order: "candidates", parts: "first", textFallback: false }) === "" &&
        h["X-TyO-Token"] === "tok-123" && !("X-RA-Token" in h) &&
        env.app === "anest-assist" && un.iter === 600000 && un.aad === "anest-assist" &&
        toB64(fromB64("QUJD")) === "QUJD" && dk instanceof Promise;
    })());

    t("50. v1.4: modo seguro sin núcleo — calculadoras anestésicas (Devine/ABW/LBW) siguen; IA y respaldo fallan cerrado y no mandan nada", (() => {
      const sv = RAC, realFetch = window.fetch, llamadas = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        RAC = null;
        let lanzaB64 = false; try { toB64(new Uint8Array([1])); } catch (_) { lanzaB64 = true; }
        callBridgeAI({ systemText: "s", userParts: [{ text: "x" }] }).catch(() => {});
        deriveAesKey("p", new Uint8Array(16)).catch(() => {});
        const p = calcPesosInduccion({ sexo: "M", peso: 110, talla: 175, edad: 40 });
        return lanzaB64 && llamadas.length === 0 && validateBackupEnvelope({ app: "anest-assist", iv: "x", salt: "y", ct: "z" }) === false &&
          Math.abs(p.ibw - 70.6) < 0.2 && Math.abs(p.abw - 86.3) < 0.3 && p.lbw > 60;
      } finally {
        RAC = sv; window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("51. v1.5: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (y inlineData queda intacto)", (() => {
      const realFetch = window.fetch, bodies = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        const tTxt = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. ASA II, Mallampati II";
        callBridgeAI({ systemText: "Nota de " + tTxt, userParts: [{ text: tTxt }, { inlineData: { mimeType: "image/jpeg", data: "QUJDREVGRw==" } }] }).catch(() => {});
        const todo = bodies.join("|").toLowerCase();
        return bodies.length === 1 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) &&
          bodies[0].indexOf("ASA II, Mallampati II") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1 &&
          bodies[0].indexOf("QUJDREVGRw==") !== -1;
      } finally {
        window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("52. v1.5: bloqueo — residuo fuerte no envía nada y la vista previa no tiene botón Enviar", (() => {
      const realFetch = window.fetch, bodies = [], bloq = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        ["Familiar al 55 00 00 00 00, ASA II", "12345678901234"].forEach((tx) => {
          const r = aiPrepare([tx]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
          callBridgeAI({ systemText: "s", userParts: [{ text: tx }] }).catch(() => {});
        });
        const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
        aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
        const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
        $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
        return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
      } finally {
        window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("53. v1.5: negativo clínico — «Mallampati II, Sugammadex 140 mg, TOFR 0.9, Madre: DM2» llega intacto y la vista previa escapa el HTML", (() => {
      const realFetch = window.fetch, bodies = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        const tx = "Mallampati II, Sugammadex 140 mg, TOFR 0.9, Madre: DM2";
        const r = aiPrepare([tx]);
        callBridgeAI({ systemText: "Anestesia", userParts: [{ text: tx }] }).catch(() => {});
        const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
        aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
        const html = $("ai-preview-body").innerHTML, escOk = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
        $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
        return !!r && r.ok && r.text[0] === tx && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(tx) !== -1 && escOk;
      } finally {
        window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("54. v1.5: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", (() => {
      const sv = RAC, realFetch = window.fetch, bodies = [];
      const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
        localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
        window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
        RAC = null;
        const a = aiPrepare(["ASA II"]); callBridgeAI({ systemText: "s", userParts: [{ text: "ASA II" }] }).catch(() => {});
        RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect, scrub: sv.pii.scrub } };
        const b = aiPrepare(["ASA II"]); callBridgeAI({ systemText: "s", userParts: [{ text: "ASA II" }] }).catch(() => {});
        const toastB = $("toast").textContent;
        RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
        const c = aiPrepare(["ASA II"]); callBridgeAI({ systemText: "s", userParts: [{ text: "ASA II" }] }).catch(() => {});
        return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
          Array.from(document.scripts).some((s) => /core\/ra-core-1\.2\.js$/.test(s.getAttribute("src") || ""));
      } finally {
        RAC = sv; window.fetch = realFetch;
        if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
        if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
      }
    })());

    t("55. v1.6: clasificación LGS art. 226 — clonazepam y tramadol Grupo II; buprenorfina y morfina Grupo I (recetario especial COFEPRIS)", (() => {
      const g = (id) => RX_CATALOG.find((m) => m.id === id);
      const rxB = validateRxSelection({ selectedItems: [{ id: "buprenorfina", qty: 1 }] });
      return g("clonazepam").grupo === "II" && g("tramadol").grupo === "II" && g("diazepam").grupo === "II" &&
        g("buprenorfina").grupo === "I" && g("morfina_vo").grupo === "I" &&
        rxB.alerts.some((a) => a.msg.includes("COFEPRIS")) && rxB.controlados.length === 1;
    })());

    t("56. v1.7: borrador al Recetario solo con lista blanca (sin sala, cirugía, ASA, creatinina, CURP, folio ni nota), alergia a clases y origen anest", (() => {
      const px = { id: "px_t", ini: "J.G.M.", sala: "Qx 7", edad: 40, sexo: "F", peso: 70, talla: 165, cr: 1.1, asa: "III", cx: "Colecistectomía", alergias: "sulfas y penicilina", emb: false, anticoag: true, folio: "EXP-88123", fnac: "1990-03-04", curp: "XXXX900304MGTRRR00", telefono: "5512345678", correo: "a@b.mx", nota: "texto de nota" };
      const b = raBuildBorrador({ px, items: [{ id: "ketorolaco", qty: 1 }], dx: "Dolor agudo", nombre: "" });
      if (!b) return false;
      const s = JSON.stringify(b), c = b.paciente.alergias.clases;
      return Object.keys(b.paciente).sort().join(",") === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
        !/EXP-88123|1990-03-04|XXXX900304|5512345678|a@b\.mx|texto de nota|Qx 7|Colecistectom|"asa"|"cr"|"folio"|"fnac"|"curp"|"nota"|"sala"|"cx"/.test(s) &&
        c.indexOf("sulfonamida") >= 0 && c.indexOf("betalactamico_penicilina") >= 0 && b.paciente.nombre === "J.G.M." && b.paciente.tfg === calcCKDEPI2021(1.1, 40, "F") &&
        b.alertasOrigen.length === 1 && /ANTICOAGULACI/.test(b.alertasOrigen[0]) &&
        b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "anest" && b.origen.version === ANEST_CFG.version &&
        Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id) &&
        raBuildBorrador({ px: Object.assign({}, px, { isDemo: true }), items: [{ id: "paracetamol", qty: 1 }], nombre: "" }).paciente.nombre === "";
    })());

    t("57. v1.7: items del borrador iguales a lo impreso (dosis, surtir, grupo), catId solo si existe en el Recetario y botón deshabilitado si bloquea o está vacío", (() => {
      const px = { ini: "X.Y.Z.", edad: 50, sexo: "M", peso: 80, talla: 170, cr: 0.9, alergias: "", emb: false, anticoag: false };
      const sel = [{ id: "paracetamol", qty: 2 }, { id: "tramadol", qty: 2 }, { id: "morfina_vo", qty: 1 }];
      const b = raBuildBorrador({ px, items: sel, dx: "Postop", nombre: "Paciente Ficticio" });
      if (!b || b.items.length !== 3) return false;
      const v = validateRxSelection({ selectedItems: sel, alergias: "", gfr: calcCKDEPI2021(0.9, 50, "M"), emb: false, anticoag: false });
      const imp = buildRecetaText(v, "Paciente Ficticio", "Postop", px);
      const [p, t2, mo] = b.items;
      const igualesAlTexto = b.items.every((i) => imp.indexOf(i.sig) >= 0 && imp.indexOf(i.pres) >= 0);
      const bloq = validateRxSelection({ selectedItems: [{ id: "ketorolaco", qty: 1 }], alergias: "AINEs" });
      const vacio = validateRxSelection({ selectedItems: [] });
      return igualesAlTexto && p.catId === "paracetamol" && p.grupoOrigen === "" && p.cant === 2 && p.ind === "Surtir: 2 caja con 20 tabletas" && p.via === "oral" &&
        t2.catId === "tramadol" && t2.grupoOrigen === "II" && t2.ind === "Surtir: 2 (DOS) caja con 10 cápsulas" &&
        mo.origenKey === "morfina_vo" && mo.catId === "" && mo.grupoOrigen === "I" && mo.mgToma === 0 && mo.freqH === 0 && mo.dias === 0 &&
        b.items.every((i) => i.catId === "" || RX_EN_CATALOGO_RECETA.indexOf(i.catId) >= 0) && b.indicaciones === RX_ALARMA_TXT && imp.indexOf(RX_ALARMA_TXT) >= 0 &&
        b.paciente.nombre === "Paciente Ficticio" && b.diagnostico.texto === "Postop" &&
        raRecetarioEnabled(v) === true && raRecetarioEnabled(bloq) === false && raRecetarioEnabled(vacio) === false &&
        raBuildBorrador({ px: Object.assign({}, px, { alergias: "AINEs" }), items: [{ id: "ketorolaco", qty: 1 }] }) === null && raBuildBorrador({ px, items: [] }) === null;
    })());

    t("58. v1.8: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", (() => {
      const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
      const card = cs(".card"), nav = cs(".bottom-nav");
      const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
      return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10 &&
        (gold === "#d6a540" || gold === "#b7862c");
    })());

    t("59. v1.9: protocolos de Rx/Prot en acordeón (8, solo el primero abierto; Copiar dentro del encabezado) sin cambiar pasos", (() => {
      const prev = activeRxView, st = $("rx-stage");
      if (!st) return false;
      renderRxTab("prot");
      const acc = st.querySelectorAll("details.pv-acc"), open = st.querySelectorAll("details.pv-acc[open]");
      const ok = acc.length === ANEST_PROTOCOLS.length && open.length === 1 && open[0] === acc[0] &&
        st.querySelectorAll("details.pv-acc > summary [data-copy-prot]").length === ANEST_PROTOCOLS.length &&
        acc[0].querySelectorAll(".step-list li").length === ANEST_PROTOCOLS[0].resumen(70, 60, 50).length;
      renderRxTab(prev);
      return ok;
    })());

    t("60. v1.10 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", (function () { try { return !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })(); } catch (e) { return false; } })());

    t("61. v1.11 A11: con edad < 18 o talla < 152 cm no se usa Devine (20 kg, 110 cm, 6 años: rocuronio ISR 1.2 mg/kg = 24 mg, antes 12 mg) y se muestra el aviso; adulto sin cambio", (function () {
      const k = calcPesosInduccion({ sexo: "M", peso: 20, talla: 110, edad: 6 });
      const isr = k.drugs.find((d) => d.nombre === "Rocuronio (ISR)");
      const baja = calcPesosInduccion({ sexo: "F", peso: 50, talla: 150, edad: 30 });
      const ad = calcPesosInduccion({ sexo: "M", peso: 110, talla: 175, edad: 40 });
      return k.sinDevine === true && k.ibw === 20 && isr.lo === 24 && isr.hi === 24 && k.aviso.indexOf("Pediatría o talla < 152 cm: se usa peso real (Miller 9.ª ed.).") === 0 && k.aviso.indexOf("no validados en pediatría") > 0 && baja.sinDevine === true && baja.ibw === 50 && ad.sinDevine === false && Math.abs(ad.ibw - 70.6) < 0.2 && ad.aviso === "";
    })());
    t("62. v1.11 A12: ASRA 5.ª ed. (Kopp 2025): apixabán dosis baja ≥ 36 h, rivaroxabán dosis baja ≥ 24 h (30 h con DCr < 30), dosis alta ≥ 72 h con reinicio ≥ 24 h; dosis baja reinicio ≥ 6 h; las demás filas conservan 2018", (function () {
      const A = ASRA_DRUGS;
      return A.apixaban_baja.pre.indexOf("36 h") >= 0 && A.apixaban_baja.postCat.indexOf("6 h") >= 0 && A.rivaroxaban_baja.pre.indexOf("24 h") >= 0 && A.rivaroxaban_baja.pre.indexOf("30 h") >= 0 &&
        ["apixaban", "rivaroxaban", "edoxaban"].every((k) => A[k].pre.indexOf("72 h") >= 0 && A[k].postCat.indexOf("24 h") >= 0) &&
        ["apixaban", "apixaban_baja", "rivaroxaban", "rivaroxaban_baja", "edoxaban"].every((k) => A[k].cita.indexOf("5.ª ed.") >= 0) &&
        !A.enoxa_prof.cita && !A.dabigatran.cita && A.enoxa_prof.pre === "12 h desde última dosis";
    })());
    t("63. v1.11: niña de 3 años (12 kg, 90 cm) usa peso real también para el peso corregido; heparina profiláctica sin cambio", calcPesosInduccion({ sexo: "F", peso: 12, talla: 90, edad: 3 }).abw === 12 && ASRA_DRUGS.hnf_prof.postCat === "1 h tras punción/retiro");
    t("64. v1.11 fix1: adulto con edad y talla vacías no activa el peso real (sin aviso pediátrico; rocuronio por IBW de siempre) y muestra «Capture edad y talla»; con edad y talla capturadas no hay aviso", (function () {
      const v = calcPesosInduccion({ sexo: "M", peso: 80, talla: "", edad: "" });
      const v2 = calcPesosInduccion({ sexo: "M", peso: 80, talla: 175, edad: "" });
      const ok = calcPesosInduccion({ sexo: "M", peso: 80, talla: 175, edad: 40 });
      const roc = (r) => r.drugs.find((d) => d.nombre === "Rocuronio (estándar)");
      return v.sinDevine === false && v.aviso === "Capture edad y talla para confirmar el peso de cálculo" && v.aviso.indexOf("Pediatría") < 0 && v.ibw === 10 &&
        v2.sinDevine === false && Math.abs(v2.ibw - 70.6) < 0.2 && Math.abs(roc(v2).lo - 42.3) < 0.11 && v2.aviso.indexOf("Capture") === 0 && ok.aviso === "";
    })());
    t("65. v1.11 fix1: ventilación de niño de 20 kg y 110 cm calcula Vt con 20 kg (7 mL/kg = 140 mL) y avisa; adulto sin cambio (170 cm: 462 mL)", (function () {
      const n = calcVentilacion({ sexo: "M", talla: 110, edad: 6, peso: 20, vtMlKg: 7 });
      const a = calcVentilacion({ sexo: "M", talla: 170, edad: 45, peso: 75, vtMlKg: 7 });
      return n.sinDevine === true && n.pbw === 20 && n.vtMl === 140 && n.aviso.indexOf("no validados en pediatría") > 0 && a.sinDevine === false && a.vtMl === 462 && a.aviso === "";
    })());
    t("66. v1.11 fix1: apixabán 2.5 mg c/12 h rotulado PROFILÁCTICO y la nota de FA (dosis reducida = dosis alta ≥ 72 h) en filas alta y baja; etiquetas de rivaroxabán y edoxabán", (function () {
      const A = ASRA_DRUGS;
      return A.apixaban_baja.nombre.indexOf("PROFILÁCTICO (tromboprofilaxis)") >= 0 && A.apixaban.nota.indexOf("por FA") >= 0 && A.apixaban.nota.indexOf("≥ 72 h") >= 0 &&
        A.apixaban_baja.nota.indexOf("por FA") >= 0 && A.apixaban_baja.nota.indexOf("dosis alta") >= 0 && A.rivaroxaban.nombre.indexOf("15–20 mg/día") >= 0 &&
        A.rivaroxaban_baja.nombre.indexOf("DCr < 15: no aplica") >= 0 && A.edoxaban.nombre.indexOf("siempre dosis alta") >= 0;
    })());
    t("67. v1.12: Fin de guardia usa hoja propia (modal-fin-guardia) y no confirm() nativo", (function () {
      const src = Array.from(document.scripts).map((x) => x.textContent).join("\n");
      return !!$("modal-fin-guardia") && !!$("btn-fin-guardia-ok") && typeof openFinGuardiaSheet === "function" && !/[(=!&|]\s*(window\.)?confirm\s*\(/.test(src);
    })());
    t("68. v1.13: el nombre capturado en la receta se pasa como known.nombre al filtro de RACore y se oculta antes de la IA", (function () {
      const k = aiKnownFrom("María Fernanda Pérez");
      if (!(k.nombre.indexOf("Fernanda") >= 0 && aiKnownFrom("").nombre.length === 0 && Array.isArray(k.apellidos))) return false;
      const r = RAC.pii.prepareForAi("Paciente María Fernanda Pérez con dolor", { profile: "ra-estricto", known: k });
      return !!r && !/Fernanda/.test(String(r.text));
    })());
    t("69. v1.14: tramadol con pauta por edad/TFG (sin bloqueo), ketorolaco ≥ 65 años, aviso Beers en benzodiacepinas y receta desactivada sin ficha real", (function () {
      const v = (id, o) => validateRxSelection(Object.assign({ selectedItems: [{ id: id, qty: 1 }] }, o || {}));
      const trRen = v("tramadol", { gfr: 25, edad: 50 });
      const trAnc = v("tramadol", { gfr: 80, edad: 80 });
      const trJov = v("tramadol", { gfr: 80, edad: 40 });
      const ket = v("ketorolaco", { gfr: 80, edad: 70 });
      const ketJov = v("ketorolaco", { gfr: 80, edad: 40 });
      const dz = v("diazepam", { edad: 70 }), cl = v("clonazepam", { edad: 66 }), dzJov = v("diazepam", { edad: 40 });
      const tieneW = (r, re) => r.alerts.some((x) => x.sev === "warn" && re.test(x.msg));
      return trRen.controlados[0].blocked === false && /c\/12 h/.test(trRen.controlados[0].dosis) && tieneW(trRen, /máx\. 200 mg\/día/) &&
        tieneW(trAnc, /máx\. 300 mg\/día/) && !tieneW(trJov, /máx\. (200|300) mg/) &&
        tieneW(ket, /15 mg por dosis, máx\. 60 mg\/día, máx\. 5 días/) && !tieneW(ketJov, /15 mg por dosis/) &&
        tieneW(dz, /BEERS 2023/) && tieneW(cl, /BEERS 2023/) && !tieneW(dzJov, /BEERS/) &&
        rxDisponible({ id: "x", ini: "A.B." }) === true && rxDisponible({ isDemo: true }) === false && RX_SIN_FICHA_MSG === "Active o cree una ficha para recetar";
    })());
    t("70. v1.15: lidocaína IV ≤ 1.5 mg/kg/h con aviso, equianalgesia sin buprenorfina ni nalbufina, líquidos sin reposición de ayuno con claros ≤ 2 h y citas POR PRECISAR", (function () {
      const ok25 = calcBombaTIVA({ drugKey: "lidocaina", mode: "dose_to_ml", peso: 70, concMcgMl: 20000, value: 25 });
      const ok33 = calcBombaTIVA({ drugKey: "lidocaina", mode: "dose_to_ml", peso: 70, concMcgMl: 20000, value: 33 });
      const prop = calcBombaTIVA({ drugKey: "propofol", mode: "dose_to_ml", peso: 70, concMcgMl: 10000, value: 200 });
      const ayu = calcLiquidosABL({ peso: 70, horasAyuno: 6, clarosHasta2h: false });
      const claros = calcLiquidosABL({ peso: 70, horasAyuno: 6, clarosHasta2h: true });
      return ok25.avisoLido === false && ok33.avisoLido === true && prop.avisoLido === false &&
        /1\.5 mg\/kg\/h/.test(TIVA_DRUGS.lidocaina.rango) && /Foo, Anaesthesia 2021/.test(TIVA_DRUGS.lidocaina.nota) &&
        !OPIOID_TABLE.bupre_sl && !OPIOID_TABLE.nalbufina_iv && /CDC 2022/.test(EQ_NOTA_EXCLUIDOS) && /nalbufina precipita abstinencia/.test(EQ_NOTA_EXCLUIDOS) &&
        ayu.deficitTotal === 660 && claros.deficitTotal === 0 && claros.mantH === ayu.mantH &&
        /balance cercano a cero/.test(LIQ_OBJETIVO_MSG) && /tercer espacio/.test(LIQ_OBJETIVO_MSG) &&
        ANEST_PROTOCOLS.every((p) => /\d{4}/.test(p.guia)) && ANEST_PROTOCOLS.some((p) => /GPC CENETEC \(clave y año POR PRECISAR\)/.test(p.guia));
    })());
    t("71. v1.15: la 1.ª hora de líquidos no suma pérdida quirúrgica («tercer espacio») y el protocolo de analgesia lleva los ajustes de tramadol", (function () {
      const base = calcLiquidosABL({ peso: 70, horasAyuno: 6, tipoCx: "minima" }), mayor = calcLiquidosABL({ peso: 70, horasAyuno: 6, tipoCx: "mayor" });
      const pAn = ANEST_PROTOCOLS.find((p) => p.id === "p-analgesia");
      const txt = pAn.resumen(70, 66, 56).join(" ");
      return base.primeraHora === 110 + 330 && mayor.primeraHora === base.primeraHora && mayor.perdCxH > base.perdCxH &&
        /> 75 años máx\. 300 mg\/día/.test(txt) && /TFG < 30: c\/12 h, máx\. 200 mg\/día/.test(txt);
    })());
    t("72. v1.15 (ajuste): lidocaína IV evalúa 1.5 mg/kg/h por peso ideal, tramadol sin edad/TFG avisa y citas corregidas", (function () {
      const ibw = calcPesosInduccion({ sexo: "M", peso: 120, talla: 170, edad: 40 }).ibw;
      const real = calcBombaTIVA({ drugKey: "lidocaina", mode: "ml_to_dose", peso: 120, concMcgMl: 20000, value: 7.5 });
      const ideal = calcBombaTIVA({ drugKey: "lidocaina", mode: "ml_to_dose", peso: 120, concMcgMl: 20000, value: 7.5, pesoIdeal: ibw });
      const trSin = validateRxSelection({ selectedItems: [{ id: "tramadol", qty: 1 }], gfr: null, edad: null });
      const trCon = validateRxSelection({ selectedItems: [{ id: "tramadol", qty: 1 }], gfr: 80, edad: 40 });
      const falta = (r) => r.alerts.some((x) => x.sev === "warn" && /Capture edad y TFG: > 75 años máx\. 300 mg\/día; TFG < 30 c\/12 h máx\. 200 mg\/día/.test(x.msg));
      return ibw > 65 && ibw < 67 && real.mgPorHora === 150 && real.avisoLido === false && ideal.avisoLido === true &&
        falta(trSin) && !falta(trCon);
    })());
    t("73. v1.16 Escriba clínico: RAScribe montado, botón visible en Notas y adaptador Anestesiología con campos vía aérea/ASA/técnica", (function () {
      return !!window.RAScribe && !!raScribeCtrl && !!document.querySelector("#nota-scribe-host .ras-launch") && ANEST_SCRIBE_ADAPTER.specialty === "anest" && ANEST_SCRIBE_ADAPTER.campos.length === 3;
    })());
    t("74. v1.16 Escriba writeField: TA existente en #nota-editor no se pisa con agregar; secciones nuevas y FC se agregan", (function () {
      const prev = $("nota-editor").value;
      try {
        $("nota-editor").value = "SIGNOS VITALES: TA 122/76 mmHg\nValoración preanestésica inicial.";
        raScribeWrite("sv:ta", "90/60", "agregar");
        raScribeWrite("sv:fc", "72", "agregar");
        raScribeWrite("nota-editor", "Vía aérea Mallampati II.", "agregar");
        const val = $("nota-editor").value;
        return val.includes("TA 122/76") && !val.includes("90/60") && val.includes("FC 72") && val.includes("Vía aérea Mallampati II.");
      } finally {
        $("nota-editor").value = prev;
      }
    })());
    t("75. v1.16 Escriba pendientes y purga: addPendientes respeta tope 30 en ficha activa y purge limpia sessionStorage", (function () {
      const prevFichas = lsGet("fichas_v1", "[]"), prevAct = lsGet("ficha_active_id", "");
      const prevSess = (() => { try { return sessionStorage.getItem("ra_v1_anest_scribe_pend"); } catch (_) { return null; } })();
      try {
        const tmp = [{ id: "px_anest_test", ini: "T.A.", sala: "Qx 1", edad: 40, sexo: "F", peso: 65, talla: 162, cr: 0.8, asa: "II", cx: "Lap", alergias: "", emb: false, anticoag: false, pendientes: [] }];
        lsSet("fichas_v1", JSON.stringify(tmp));
        lsSet("ficha_active_id", "px_anest_test");
        const batch = Array.from({ length: 40 }, (_, i) => "Pendiente anest " + (i + 1));
        raScribeAddPend(batch);
        const saved = JSON.parse(lsGet("fichas_v1", "[]"))[0];
        const okTope = !!saved && Array.isArray(saved.pendientes) && saved.pendientes.length === 30;
        sessionStorage.setItem("ra_v1_anest_scribe_pend", JSON.stringify(["tmp"]));
        raScribePurge();
        const okPurge = sessionStorage.getItem("ra_v1_anest_scribe_pend") === null;
        return okTope && okPurge;
      } finally {
        lsSet("fichas_v1", prevFichas);
        if (prevAct) lsSet("ficha_active_id", prevAct);
        else lsDel("ficha_active_id");
        try {
          if (prevSess === null) sessionStorage.removeItem("ra_v1_anest_scribe_pend");
          else sessionStorage.setItem("ra_v1_anest_scribe_pend", prevSess);
        } catch (_) {}
      }
    })());
    t("76. v1.16 Escriba adaptador Anestesiología: 4 notas y reglas anti-invención de dosis/puntajes", (function () {
      const rTxt = ANEST_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
      const fTxt = ANEST_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
      return ANEST_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("dosis") && rTxt.includes("aldrete") && fTxt.includes("mallampati");
    })());
    t("77. v1.17 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y sin demo", (function () {
      const ed = $("nota-editor"), prev = ed.value;
      try {
        ed.value = "Registro transanestésico\nTA 115/72, FC 68, SpO2 99\nSin incidentes.";
        const b = raBuildNotaInboxPayload({ px: { isDemo: true, ini: "DEMO", edad: 45, sexo: "M", peso: 75, talla: 170 } });
        ed.value = "";
        const emptyRes = raBuildNotaInboxPayload({ px: { isDemo: true, ini: "DEMO", edad: 45, sexo: "M", peso: 75, talla: 170 }, texto: "", dx: "" });
        return !!$("btn-nota-expediente") && !!b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
          /^nb_/.test(b.id) && b.origen.app === "anest" && b.paciente.nombre === "" &&
          b.nota.signos.ta === "115/72" && b.nota.signos.fc === "68" &&
          (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
      } finally { ed.value = prev; }
    })());
    t("78. v1.17 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", (function () {
      const ed = $("nota-editor"), prev = ed.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
      try {
        sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        ed.value = "Nota preanestésica ASA II estable.";
        raSendNotaToExpediente();
        const m = $("modal-receta-envio");
        const isOpen = m.classList.contains("open");
        const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
        $("btn-receta-envio-cancel").click();
        const closed = !m.classList.contains("open");
        return isOpen && noWrite && closed;
      } finally {
        ed.value = prev;
        if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
        else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
      }
    })());
    t("79. v1.18 Escriba E3: ANEST_SCRIBE_ADAPTER.notas son cadenas y raScribeKnown incluye sala/ini de ficha no demo", (function () {
      const prevF = lsGet("fichas_v1", null), prevA = lsGet("ficha_active_id", null);
      try {
        lsSet("fichas_v1", JSON.stringify([{ id: "px_a18", ini: "M.A.R.", sala: "Qx-04", isDemo: false }]));
        lsSet("ficha_active_id", "px_a18");
        const k = raScribeKnown();
        const opts = Array.from(document.querySelectorAll(".ras-select option"));
        return Array.isArray(ANEST_SCRIBE_ADAPTER.notas) && ANEST_SCRIBE_ADAPTER.notas.length === 4 &&
          ANEST_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
          opts.every((o) => !String(o.textContent || "").includes("[object Object]")) &&
          k.folio.includes("Qx-04") && k.extra.includes("M.A.R.");
      } finally {
        if (prevF === null) localStorage.removeItem(ANEST_CFG.prefix + "fichas_v1");
        else lsSet("fichas_v1", prevF);
        if (prevA === null) localStorage.removeItem(ANEST_CFG.prefix + "ficha_active_id");
        else lsSet("ficha_active_id", prevA);
      }
    })());
    t("80. v1.18 Escriba E3: raScribeWrite('sv:ta', ..., 'insertar') protege TA previa y 'reemplazar' actualiza", (function () {
      const ed = $("nota-editor"), prev = ed.value;
      try {
        ed.value = "TA 118/74, FC 72";
        raScribeWrite("sv:ta", "100/60", "insertar");
        const kept = ed.value.includes("118/74") && !ed.value.includes("100/60");
        raScribeWrite("sv:ta", "100/60", "reemplazar");
        const repOk = ed.value.includes("100/60") && !ed.value.includes("118/74");
        return kept && repOk;
      } finally { ed.value = prev; }
    })());
    t("81. v1.19 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", (function () {
      if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribeCtrl) return false;
      const r = RAScribe.selfTest(RAC);
      if (r.length !== 20 || !r.every((x) => x.pass)) return false;
      try {
        raScribeCtrl.open();
        const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));
        const noRec0 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
        if (bAudio) bAudio.click();
        const box = document.querySelector(".ras-consent-box");
        const hasConsent = !!box && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");
        const noRec1 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
        const bCan = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => x.textContent === "Cancelar");
        if (bCan) bCan.click();
        return !!bAudio && noRec0 && hasConsent && noRec1;
      } finally { raScribeCtrl.close(); }
    })());
    t("82. v1.19 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", (function () {
      const okW = RAScribe.validateTranscribeResponse({ text: "vía aérea difícil", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
      const badG = RAScribe.validateTranscribeResponse({ text: "vía aérea difícil", model: "gemini-2.5-flash" }).ok === false;
      const badE = RAScribe.validateTranscribeResponse({ text: "vía aérea difícil", model: "" }).ok === false;
      const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "anest", 0, 1);
      return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "anest";
    })());
    t("83. v1.19 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir TA y true al reemplazar", (function () {
      const ed = $("nota-editor"), prev = ed.value;
      try {
        ed.value = "TA 124/78";
        const refused = raScribeWrite("sv:ta", "100/60", "insertar") === false && ed.value.includes("124/78");
        const accepted = raScribeWrite("sv:ta", "100/60", "reemplazar") === true && ed.value.includes("100/60");
        const emptyRef = raScribeWrite("sv:ta", "", "reemplazar") === false;
        return refused && accepted && emptyRef;
      } finally { ed.value = prev; }
    })());
    t("84. v1.19 Escriba 1.1: buildRequest sin audio/inlineData, callBridgeAI propaga AbortController.signal y purge limpia sin localStorage audio", (function () {
      const br = RAScribe.buildRequest("Consentimiento verbal: sí. ASA II", { adapter: ANEST_SCRIBE_ADAPTER, core: RAC });
      const brJson = JSON.stringify(br);
      const ac = new AbortController();
      const realFetch = window.fetch;
      const sUrl = localStorage.getItem("ra_v1_proxy_url"), sTok = localStorage.getItem("ra_v1_proxy_token"), sMode = localStorage.getItem("ra_v1_conn_mode");
      const oUrl = localStorage.getItem(ANEST_CFG.prefix + "proxy_url"), oTok = localStorage.getItem(ANEST_CFG.prefix + "proxy_token");
      let gotSig = null;
      try {
        localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");
        localStorage.setItem("ra_v1_proxy_token", "tok-prueba-1234567890");
        window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
        callBridgeAI({ systemText: "Anestesia", userParts: [{ text: "ASA II" }], signal: ac.signal }).catch(() => {});
        ac.abort();
      } finally {
        window.fetch = realFetch;
        if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);
        if (sTok === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", sTok);
        if (sMode === null) localStorage.removeItem("ra_v1_conn_mode"); else localStorage.setItem("ra_v1_conn_mode", sMode);
        if (oUrl === null) localStorage.removeItem(ANEST_CFG.prefix + "proxy_url"); else localStorage.setItem(ANEST_CFG.prefix + "proxy_url", oUrl);
        if (oTok === null) localStorage.removeItem(ANEST_CFG.prefix + "proxy_token"); else localStorage.setItem(ANEST_CFG.prefix + "proxy_token", oTok);
      }
      raScribePurge();
      const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && !!gotSig && gotSig.aborted === true && noAudioLs;
    })());
    t("85. v1.20 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", (function () {
      if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
      const resSelf = window.RAHCUi.selfTest(window.RAHC);
      return Array.isArray(resSelf) && resSelf.length === 10 && resSelf.every((x) => x.pass);
    })());
    t("86. v1.20 Historia Clínica NOM-004: perfil anest NOM-006 valida documento y resume vía aérea", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "anest" }), "anest", { asa: "ASA II", via_aerea: "Mallampati I", ayuno: "8 h sólidos" }, window.RAHC);
      const txt = window.RAHCUi.buildTexto(doc, raHcReadMedico(), "anest", window.RAHC);
      return window.RAHC.validar(doc).ok === true && doc.exploracion.cabeza.indexOf("Mallampati I") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("ASA II") !== -1;
    })());
    t("87. v1.20 Historia Clínica NOM-004: clave propia anest_hc bajo ANEST_CFG.prefix y escape HTML en impresión", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "anest" }), "anest", { notas: "<script>alert(1)<\/script>Valoración" }, window.RAHC);
      const h = window.RAHCUi.buildPrintHtml(doc, raHcReadMedico(), "anest", window.RAHC);
      return (ANEST_CFG.prefix + "hc") === "anest_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
    })());
    t("88. v1.21 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", (function () {
      const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
      return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
    })());
    t("89. v1.21 Study Link 1.0: catálogo anest (8 temas) y sugerencia «Hipertermia maligna»", (function () {
      const topics = window.RAStudyLink.getTopics("anest");
      const m = window.RAStudyLink.matchContext("anest", "Hipertermia maligna");
      return topics.length === 8 && !!m && m.slug === "hipertermia-maligna-crisis-quirofano" && window.RAStudyLink.buildHref("anest", m.slug) === "../study/#mod=anest&tema=hipertermia-maligna-crisis-quirofano";
    })());
    t("90. v1.21 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", (function () {
      const ls0 = JSON.stringify(localStorage);
      try {
        raStudyLink.open();
        const bg = $("ra-study-modal");
        const lnk = $("ra-study-suggested-link");
        const href = lnk ? (lnk.getAttribute("href") || "") : "";
        const isOpen = !!(bg && bg.classList.contains("open"));
        raStudyLink.close();
        const isClosed = !(bg && bg.classList.contains("open"));
        return isOpen && isClosed && /^\.\.\/study\/#mod=anest&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
      } finally { raStudyLink.close(); }
    })());
    t("91. v1.22 Rendimiento móvil: jsPDF diferido bajo demanda (ensureJsPdfLoaded) sin bloquear arranque", typeof ensureJsPdfLoaded === "function");
    t("92. v1.23 Autodiagnóstico en archivo aparte: selftest.js se carga solo al abrir «Pruebas» y las pruebas ya no viven en index.html",
      !!window.RA_SELFTEST && typeof window.RA_SELFTEST.anest === "function" &&
      ![...document.scripts].some((s) => !s.src && s.textContent.indexOf('t("91. v1.22') >= 0));
    t("93. v1.24 Nota segura: al cambiar de paciente la nota se limpia y se puede recuperar; Fin de guardia no deja copia; de «sin paciente» al primero no se borra nada",
      (() => {
        const sF = lsGet("fichas_v1", "[]"), sA = lsGet("ficha_active_id", ""), ed = $("nota-editor"), prevTxt = ed.value, sPrev = raNotaPrev;
        try {
          const base = { sala: "Qx", edad: 40, sexo: "M", peso: 70, talla: 170, cr: 0.9, asa: "II", cx: "Prueba", alergias: "" };
          lsSet("fichas_v1", JSON.stringify([Object.assign({ id: "ns_a", ini: "AA" }, base), Object.assign({ id: "ns_b", ini: "BB" }, base)]));
          lsSet("ficha_active_id", "ns_a"); updatePatientStrip();
          ed.value = "Nota del paciente A";
          lsSet("ficha_active_id", "ns_b"); updatePatientStrip();
          const limpio = ed.value === "" && !!raNotaPrev && raNotaPrev.px === "AA" && !!$("btn-nota-recuperar");
          $("btn-nota-recuperar").click();
          const recuperada = ed.value === "Nota del paciente A" && raNotaPrev === null && !$("btn-nota-recuperar");
          lsSet("ficha_active_id", "ns_a"); updatePatientStrip();
          raNotaPurgar();
          const purga = raNotaPrev === null && ed.value === "" && !!$("nota-origen");
          return limpio && recuperada && purga;
        } finally {
          ed.value = ""; lsSet("fichas_v1", sF); lsSet("ficha_active_id", sA); updatePatientStrip();
          ed.value = prevTxt; raNotaPrev = sPrev; updatePatientStrip();
        }
      })());
    t("94. v1.25 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", (function () {
      if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
      raScribeCtrl.open();
      const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
      const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
      const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
      const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
      raScribeCtrl.close();
      return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
    })());
    t("95. v1.26 Rol de guardias: «hoy» con la fecha local de México, no UTC (después de las 18:00 marcaba el día siguiente)", (function () {
      const noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
      const src = Array.from(document.scripts).map((x) => x.textContent || "").join("\n");
      return raHoyLocal(noche) === "2026-12-14" && raHoyLocal(madrugada) === "2026-12-14" && /^\d{4}-\d{2}-\d{2}$/.test(raHoyLocal()) &&
        !/new Date\(\)\.toISOString\(\)\.slice\(0, ?10\)/.test(src);
    })());
    t("96. v1.27 Viaje redondo: «Atender en Anest» crea la ficha solo con iniciales y pendientes por verificar, la busca por pacienteId y la nota regresa con él", (function () {
      const now = Date.now();
      const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "anest",
        paciente: { pacienteId: "px_vr11", nombre: "L.M.", edad: 52, sexo: "F", pesoKg: 68, alergias: { clases: ["opioide"], texto: "" }, embarazo: false } };
      const ok = raLeerAtender(JSON.stringify(base), now);
      const conNombre = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { nombre: "Laura Martínez" }) })), now);
      const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
      if (!ok.ok || !conNombre.ok || otra.ok) return false;
      const r = raFichaDesdeAtender(ok.p, [], now), nueva = r.ficha;
      const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", ini: "L.M.", edad: 53, peso: 70, rxPacienteId: "px_vr11" }], now);
      const mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", ini: "L.M.", edad: 30 }], now);
      const nota = raBuildNotaInboxPayload({ px: nueva, texto: "Valoración preanestésica sin incidencias.", dx: "Colecistectomía" });
      return nueva.ini === "L.M." && nueva.edad === 52 && nueva.sexo === "F" && nueva.peso === 68 && nueva.talla === null && nueva.cr === null && nueva.asa === "" && nueva.alergias === "Opioides" && nueva.rxPacienteId === "px_vr11" &&
        /talla/.test(nueva.pendientes[0]) && /creatinina/.test(nueva.pendientes[0]) && !/peso/.test(nueva.pendientes[0]) && conNombre.p.ini === "L.M." && JSON.stringify(nueva).indexOf("Laura") < 0 &&
        misma.nueva === false && misma.ficha.edad === 53 && mismasIni.nueva === true && !!nota && nota.paciente.pacienteId === "px_vr11";
    })());
    t("97. v1.28 Bloque 4: barra guiada del paciente activo, solo iniciales (oculta sin paciente o con la ficha DEMO; Ficha → Escalas / HC → Nota → Receta y cierre)", (function () {
      if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
      const prevF = lsGet("fichas_v1", null), prevA = lsGet("ficha_active_id", null), svOpen = raHc.open;
      const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id : "tab-motor";
      const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
      let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
      try {
        raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
        lsSet("fichas_v1", "[]"); lsSet("ficha_active_id", "");
        raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
        lsSet("fichas_v1", JSON.stringify([{ id: "px_pasos", ini: "J.P.", sala: "Qx 2", edad: 34, sexo: "M", peso: 70, talla: 170, cr: 0.9, asa: "II", cx: "Prueba", alergias: "", emb: false, anticoag: false }]));
        lsSet("ficha_active_id", "px_pasos");
        switchTab("tab-motor");
        inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 34 a" &&
          /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
        raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
        switchTab("tab-notas");
        medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
        switchTab("tab-rx");
        fin = /Receta y cierre/.test(on()) && /Enviar nota al Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
      } finally {
        raHc.open = svOpen;
        if (prevF === null) localStorage.removeItem(ANEST_CFG.prefix + "fichas_v1"); else lsSet("fichas_v1", prevF);
        if (prevA === null) localStorage.removeItem(ANEST_CFG.prefix + "ficha_active_id"); else lsSet("ficha_active_id", prevA);
        switchTab(tabPrev);
      }
      return sinPx && inicio && medio && fin && abrioHc === 1;
    })());
    t("98. v1.29 Fase D: la Historia clínica NOM-004 viaja al Expediente con la nota, solo con iniciales y nunca con la ficha DEMO (RAHCEnvio 1.0, «ra-hc-borrador»)", (function () {
      if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
      const key = ANEST_CFG.prefix + "hc", prev = localStorage.getItem(key), src = String(raSendNotaToExpediente);
      const nota = { formato: "ra-nota-borrador", origen: { app: "anest", nombre: "Anest Assist", version: ANEST_CFG.version }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
      let sin = "x", b = null, demo = "x";
      try {
        const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
        sin = raHcBorrador(nota, { id: "px_hcfd" });
        const doc = RAHC.nuevo({ app: "anest", fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
        doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = "Colecistectomía programada";
        const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
        b = raHcBorrador(nota, { id: "px_hcfd" });
        demo = raHcBorrador(nota, { id: "px_hcfd", isDemo: true });
      } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
      return sin === null && demo === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "anest" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" &&
        b.paciente.iniciales === "J.P." && b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === "Colecistectomía programada" && b.hc.identificacion.extendida === null &&
        b.hc.caduca === null && src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
    })());
    t("99. v1.30 Accesibilidad: en la ficha, los ajustes y todas las calculadoras cada etiqueta visible está enlazada a su campo para lector de pantalla", (function () {
      const sueltas = () => [...document.querySelectorAll(".field > label:not([for])")].filter((l) => l.nextElementSibling && /^(INPUT|SELECT|TEXTAREA)$/.test(l.nextElementSibling.tagName)).length;
      const chips = [...document.querySelectorAll("#motor-subnav .chip-btn")];
      const previo = document.querySelector("#motor-subnav .chip-btn.active");
      let malas = sueltas(), pesos = false;
      try {
        chips.forEach((c) => {
          c.click();
          malas += sueltas();
          if (c.dataset.calc === "c-pesos") pesos = ["cp-sexo", "cp-edad", "cp-peso", "cp-talla"].every((id) => {
            const l = document.querySelector('label[for="' + id + '"]');
            return !!l && !!$(id) && l.textContent.trim().length > 1;
          });
        });
      } finally { if (previo) previo.click(); }
      return chips.length > 5 && malas === 0 && pesos;
    })());
    t("100. v1.31 Una sola corrida a la vez: volver a Guardia con «Pruebas» abierta ya no relanza el autodiagnóstico sin fin (trababa la página)", (function () {
      /* Sin volver a llamarla aquí: si faltara el candado, eso mismo provocaría la cadena sin fin que se corrige. */
      const src = String(runDeterministicTests);
      return pruebasEnCurso !== null && typeof pruebasEnCurso.then === "function" && src.indexOf("if (pruebasEnCurso) return pruebasEnCurso;") !== -1;
    })());
    t("101. v1.32 Accesibilidad: «Modalidad de estudio» (Vision IA), las flechas del rol y la cantidad a surtir de cada medicamento de la receta tienen nombre para lector de pantalla", (function () {
      const prevF = lsGet("fichas_v1", null), prevA = lsGet("ficha_active_id", null), prevRx = activeRxView;
      const vistaPrevia = document.querySelector("#guardia-subnav .chip-btn.active");
      let vision = false, rol = false, cantidades = false;
      try {
        document.querySelector('#guardia-subnav [data-gview="vision"]').click();
        const l = document.querySelector('label[for="vis-mode"]');
        vision = !!l && !!$("vis-mode") && l.textContent.trim() === "Modalidad de estudio";
        document.querySelector('#guardia-subnav [data-gview="rol"]').click();
        rol = $("rol-prev").getAttribute("aria-label") === "Mes anterior" && $("rol-next").getAttribute("aria-label") === "Mes siguiente";
        lsSet("fichas_v1", JSON.stringify([{ id: "px_a11y", ini: "A.B.", sala: "Qx-1", edad: 45, sexo: "M", peso: 75, talla: 170, cr: 0.9, isDemo: false }]));
        lsSet("ficha_active_id", "px_a11y");
        renderRxTab("receta");
        const c = [...document.querySelectorAll("#rx-stage .rx-m-qty")].map((x) => x.getAttribute("aria-label") || "");
        cantidades = c.length === RX_CATALOG.length && c.every((x, i) => x === "Cantidad a surtir de " + RX_CATALOG[i].nombre) && new Set(c).size === c.length;
      } finally {
        if (prevF === null) localStorage.removeItem(ANEST_CFG.prefix + "fichas_v1"); else lsSet("fichas_v1", prevF);
        if (prevA === null) localStorage.removeItem(ANEST_CFG.prefix + "ficha_active_id"); else lsSet("ficha_active_id", prevA);
        renderRxTab(prevRx);
        if (vistaPrevia) vistaPrevia.click();
      }
      return vision && rol && cantidades;
    })());
    t("102. v1.33 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", (function () { const s = document.querySelector("img.brand-mark"); const marca = !!s && s.getAttribute("src") === "./icon.svg"; const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; })());
    t("103. v1.34 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", (function () { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); })());
    t("104. v1.35 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", (function () { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && document.getElementById("f-peso").defaultValue === "" && document.getElementById("f-edad").defaultValue === "" && document.getElementById("f-sexo").options[0].value === ""; })());
    return res;
  };
  }
};
