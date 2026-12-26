/* MG · autodiagnóstico determinístico de Resident Assist (apps/mg/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["mg"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
          ["v1.6.15 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {
            if (!window.RAScribe) return false;
            const okPsiq = RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }) === false;
            const okPedi = /madre|padre|tutor/i.test(RAScribe.consentText("pedi").prompt);
            raScribe.open();
            const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));
            const noRecBefore = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
            if (bAudio) bAudio.click();
            const hasConsent = document.querySelector(".ras-consent-box") && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");
            const noRecInConsent = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
            raScribe.close();
            return okPsiq && okPedi && !!bAudio && noRecBefore && !!hasConsent && noRecInConsent;
          }],
          ["v1.6.15 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
            const okW = RAScribe.validateTranscribeResponse({ text: "paciente con tos", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "paciente con tos", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "paciente con tos", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "mg", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "mg";
          }],
          ["v1.6.15 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {
            const fc = $("nv-fc"), pFc = fc.value;
            try {
              fc.value = "88";
              const refused = raScribeWrite("nv-fc", "72", "insertar") === false && fc.value === "88";
              const accepted = raScribeWrite("nv-fc", "72", "reemplazar") === true && fc.value === "72";
              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;
              return refused && accepted && bad;
            } finally { fc.value = pFc; }
          }],
          ["v1.6.15 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "mg", core: RAC });
            const brJson = JSON.stringify(br);
            const ac = new AbortController();
            const realFetch = window.fetch, pu = localStorage.getItem(K("proxy_url")), cm = localStorage.getItem(K("conn_mode"));
            let gotSig = null;
            try {
              localStorage.setItem(K("conn_mode"), "proxy");
              localStorage.setItem(K("proxy_url"), "https://puente.invalid/ai");
              window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
              callAiBridge({ prompt: "FC 80", signal: ac.signal }).catch(() => {});
            } finally {
              window.fetch = realFetch;
              if (pu === null) localStorage.removeItem(K("proxy_url")); else localStorage.setItem(K("proxy_url"), pu);
              if (cm === null) localStorage.removeItem(K("conn_mode")); else localStorage.setItem(K("conn_mode"), cm);
            }
            raScribe.purge();
            const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
            return br.task === "scribe" && !/audio|inlineData/i.test(brJson) && gotSig === ac.signal && noAudioLs;
          }],
          ["v1.6.14 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), taEl = $("nv-ta"), fcEl = $("nv-fc");
            const pDx = dxEl.value, pIn = inEl.value, pTa = taEl.value, pFc = fcEl.value;
            try {
              dxEl.value = "Faringoamigdalitis aguda (J03.9)";
              inEl.value = "Odinofagia de 2 días, sin exudado";
              taEl.value = "120/80"; fcEl.value = "76";
              const b = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "mg" && b.nota.diagnostico === "Faringoamigdalitis aguda" &&
                b.nota.cie10 === "J03.9" && b.nota.signos.ta === "120/80" && b.nota.signos.fc === "76" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
            }
          }],
          ["v1.6.14 Expediente: raBuildNotaInboxPayload devuelve null sin texto clínico ni diagnóstico", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), outEl = $("nota-output"), sF = fichas, sA = activeFichaId, sItems = rxState.items;
            const pDx = dxEl.value, pIn = inEl.value, pOut = outEl.value;
            try {
              dxEl.value = ""; inEl.value = ""; outEl.value = ""; activeFichaId = null; rxState.items = [];
              return raBuildNotaInboxPayload() === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; outEl.value = pOut; fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
          ["v1.6.13 Escriba: «Agregar al final» no pisa valores (FC conserva 90; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
            const fc = $("nv-fc"), pr = $("nota-pron"), pFc = fc.value, pPr = pr.value;
            try {
              fc.value = "90"; raScribeWrite("nv-fc", "78", "insertar"); const a = fc.value;
              raScribeWrite("nv-fc", "78", "reemplazar"); const b = fc.value;
              pr.value = "Bueno"; raScribeWrite("nota-pron", "Reservado", "insertar"); const c = pr.value;
              raScribeWrite("nota-pron", "Malo", "reemplazar"); const d = pr.value;
              pr.value = ""; raScribeWrite("nota-pron", "Bueno", "insertar"); const e2 = pr.value;
              return a === "90" && b === "78" && c === "Bueno; Reservado" && d === "Malo" && e2 === "Bueno";
            } finally { fc.value = pFc; pr.value = pPr; }
          }],
          ["v1.6.15 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.6.13 Escriba: una sección agrega con etiqueta sin borrar la nota; readField de pseudo-id da vacío; signos vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Dolor abdominal de 2 días.";
              raScribeWrite("nota-input#Plan", "Control en 48 horas.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Subjetivo", "Sin fiebre.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Vigilancia.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "78 lpm", "insertar"); const okFc = fc.value === "78";
              raScribeWrite("nv-fc", "no referido", "insertar"); const okFc2 = fc.value === "78";
              raScribeWrite("nv-ta", "TA 120 / 80 mmHg", "insertar");
              return v1 === "Dolor abdominal de 2 días.\n\nPlan: Control en 48 horas." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nSubjetivo: Sin fiebre.".length) === "\n\nSubjetivo: Sin fiebre." &&
                v3 === "Plan: Vigilancia." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && ta.value === "120/80";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.6.13 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "40", sexo: "M", dx: "HTA" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] BH de control", "[ALTA] BH de control", "[MEDIA] Rx de tórax"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] BH de control", "[MEDIA] Rx de tórax"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] BH de control; [MEDIA] Rx de tórax") !== -1;
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
              $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
          }],
          ["v1.6.11 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => {
            if (!RAC || RAC.version !== "1.2.0") return false;
            const r = aiPrepare(["Paciente en cama 12, TA 120/80. Reposo en cama 24 horas. Identificación: Hombre 40 a | Cama 3-B"]);
            return !!r && r.ok && r.text[0] === "Paciente en cama [CAMA], TA 120/80. Reposo en cama 24 horas. Identificación: Hombre 40 a | Cama [CAMA]" &&
              r.redactions.some((z) => z.tipo === "cama" && z.count === 2);
          }],
          ["v1.6.10 Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-output")],
          ["Renal adulto CG 40a 70kg Cr 0.9 M", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2],
          ["Renal adulto mujer factor 0.85", () => Math.abs(computeRenal(78, 55, 160, 2.1, "F").crcl - 19.16) < 0.3],
          ["Renal CKD-EPI 2021 G1 sano", () => computeRenal(40, 70, 170, 0.9, "M").egfr > 95],
          ["Renal pediátrico Schwartz 100cm Cr 0.5", () => Math.abs(computeRenal(4, 16, 100, 0.5, "M").egfr - 82.6) < 0.2],
          ["Renal pediátrico exige talla", () => !computeRenal(5, 18, NaN, 0.5, "M").valid],
          ["Renal rechaza Cr fuera de rango", () => !computeRenal(40, 70, 170, 25, "M").valid],
          ["Holliday-Segar 8 kg = 800 mL", () => computeHollidaySegar(8) === 800],
          ["Holliday-Segar 15 kg = 1250 mL", () => computeHollidaySegar(15) === 1250],
          ["Holliday-Segar 30 kg = 1700 mL", () => computeHollidaySegar(30) === 1700],
          ["NEWS2 normal = 0 ok", () => computeNews2(16, 98, 120, 76, 36.6, 0, false, false).pts === 0],
          ["NEWS2 alerta roja por parámetro 3", () => computeNews2(26, 98, 120, 76, 36.6, 0, false, false).red === true],
          ["NEWS2 alto riesgo >= 7", () => computeNews2(28, 89, 85, 132, 39.2, 3, true, false).level === "danger"],
          ["NEWS2 EPOC escala 2 SpO2 90% sin O2 = 0", () => computeNews2(16, 90, 120, 76, 36.6, 0, false, true).pts === 0],
          ["PediDose tope máximo adulto respetado", () => pediDose(40, 50, 1000) === 1000],
          ["PediDose cálculo proporcional 10kg x 15", () => pediDose(10, 15, 500) === 150],
          ["Receta bloquea AINE con TFG < 60", () => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], { tfg: 45 }).some((w) => w.includes("TFG"))],
          ["Receta detecta alergia betalactámicos", () => validateReceta([{ key: "amoxicilina", cant: 1, freq: 8, dias: 7 }], { alergiaBL: true }).some((w) => w.includes("ALERGIA"))],
          ["Receta alerta embarazo con losartán", () => validateReceta([{ key: "losartan", cant: 1, freq: 24, dias: 30 }], { embarazo: true }).some((w) => w.includes("EMBARAZO"))],
          ["Receta bloquea nitrofurantoína TFG < 30", () => validateReceta([{ key: "nitrofurantoina", cant: 1, freq: 12, dias: 5 }], { tfg: 25 }).some((w) => w.includes("RENAL"))],
          ["Receta detecta exceso paracetamol hepático", () => validateReceta([{ key: "paracetamol", cant: 2, freq: 8, dias: 3 }], { hepato: true }).some((w) => w.includes("excede"))],
          ["Receta detecta duplicidad de AINEs", () => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }, { key: "naproxeno", cant: 1, freq: 12, dias: 3 }], { tfg: 90 }).some((w) => w.includes("Duplicidad"))],
          ["v1.6.8 Embarazo (ACOG PB 203): labetalol 100 mg c/12 h = 200 mg/día sin alerta; tope 2,400 mg/día; nifedipino LP tope 120 mg/día sin partir; guía con dosis", () => {
            const h = buildProtocolData("hta", { edad: 30, peso: 70, tfg: 100, redflags: 0, embarazo: true }), x = h.items[0];
            const ok = validateReceta([x], { embarazo: true, edad: 30 }), alto = validateReceta([{ key: "labetalol", cant: 5, freq: 8, dias: 30, mgTab: 200 }], { edad: 30 }), nif = validateReceta([{ key: "nifedipino_lp", cant: 1, freq: 8, dias: 30, mgTab: 60 }], { edad: 30 });
            return x.key === "labetalol" && x.cant === 1 && x.freq === 12 && formatRxItem(x).dailyMg === 200 && ok.length === 0 &&
              alto.some((w) => w.includes("Labetalol") && w.includes("2400")) && nif.some((w) => w.includes("120")) && !MG_DRUGS.nifedipino_lp.media &&
              /100–200 mg c\/12 h, máx\. 2,400 mg\/día/.test(h.guide) && /30–60 mg c\/24 h, máx\. 120 mg\/día/.test(h.guide);
          }],
          ["v1.6.7 HTA en embarazo: sin amlodipino ni IECA/ARA2 en «Hipertensión» y «Seguimiento»; guía con labetalol primero y nifedipino LP; sin embarazo sigue losartán", () => {
            const base = { edad: 30, peso: 70, tfg: 100, redflags: 0 }, h = buildProtocolData("hta", Object.assign({ embarazo: true }, base)), n = buildProtocolData("hta", base);
            const z = buildProtocolData("htaseg", Object.assign({ embarazo: true, htaEsq: "losa_amlo" }, base));
            return h.items.length === 1 && h.items[0].key === "labetalol" && /labetalol de primera línea; nifedipino de liberación prolongada/.test(h.guide) && !h.items.some((x) => x.key === "amlodipino") &&
              z.items.length === 1 && z.items[0].key === "labetalol" && /amlodipino no/.test(z.guide) && n.items.length === 1 && n.items[0].key === "losartan";
          }],
          ["v1.6.6 PA: 135/85 = «HTA Etapa 1 (AHA/ACC 2025)», 150/95 = «Etapa 2» y ninguna dice «Grado»", () => {
            const pas = $("hta-pas"), pad = $("hta-pad"), v0 = [pas.value, pad.value], leer = (a, b) => { pas.value = a; pad.value = b; calcHta(); return $("hta-badge").textContent; };
            const e1 = leer(135, 85), e2 = leer(150, 95); pas.value = v0[0]; pad.value = v0[1]; calcHta();
            return e1 === "HTA Etapa 1 (AHA/ACC 2025)" && e2 === "HTA Etapa 2 (AHA/ACC 2025)" && !/Grado/.test(e1 + e2);
          }],
          ["v1.6.5 Beers 2023: metocarbamol a ≥ 65 años avisa («⚠️ BEERS», sin «⛔») y a 40 años no", () => { const it = [{ key: "metocarbamol", cant: 3, freq: 6, dias: 3 }]; const a = validateReceta(it, { edad: 70 }), b = validateReceta(it, { edad: 40 }); return a.some((w) => w.includes("BEERS")) && !a.some((w) => w.startsWith("⛔")) && !b.some((w) => w.includes("BEERS")); }],
          ["Controlado (tramadol) usa cantidad en letra", () => formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).total.includes("(nueve)")],
          ["Tramadol es Grupo II (LGS art. 245-III/251)", () => MG_DRUGS.tramadol.controlado === "Grupo II" && formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).controlado === "Grupo II"],
          ["Lumbalgia con bandera roja bloquea alta", () => buildProtocolData("lumbalgia", { redflags: 1, tfg: 90 }).blocked === true],
          ["Faringo con alergia BL evita amoxicilina", () => buildProtocolData("faringo", { edad: 30, peso: 70, tfg: 90, alergiaBL: true }).items.every((i) => !MG_DRUGS[i.key].bl)],
          ["IVU con TFG < 30 evita nitrofurantoína", () => buildProtocolData("ivu", { edad: 60, peso: 70, tfg: 20 }).items.every((i) => i.key !== "nitrofurantoina")],
          ["Glosario expande DM2 y HAS", () => expandGlossary("Px con DM2 y HAS").includes("diabetes mellitus tipo 2")],
          ["PII detecta CURP", () => detectPii("CURP GAML010426HGTXYZ01").includes("CURP")],
          ["PII detecta teléfono 10 dígitos", () => detectPii("Tel 4431234567").some((x) => x.includes("10"))],
          ["Vision NO da falso positivo por gas intestinal", () => detectPatologicGas({ tejidos_blandos: "Burbuja gástrica y gas en asas intestinales" }) === false],
          ["Vision SÍ alerta enfisema subcutáneo", () => detectPatologicGas({ tejidos_blandos: "Enfisema subcutáneo en pierna", banderas: { gas_partes_blandas_patologico: true } }) === true],
          ["Número en letras 24 = veinticuatro", () => numeroEnLetras(24) === "veinticuatro"],
          ["Iniciales LFPDPPP seguras", () => initialsOf("Juan Pérez López") === "JPL"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_mg_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
          ["v1.1: puente v31/v32 (candidates) y rol compartido con Psiq", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).pattern === 3 && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"],
          ["v1.2: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          }],
          ["v1.3: al cargar las fichas, el chip de paciente muestra las iniciales de la ficha activa", () => {
            const kf = KA("fichas"), ka = KA("active_ficha");
            const oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId;
            const chip = $("btn-new-patient"), had = chip.classList.contains("has-ficha");
            const ids = ["px-chip-label", "kpi-px-status", "kpi-px-sub", "urg-entrega-sub"], prev = ids.map((i) => $(i).textContent);
            try {
              localStorage.setItem(kf, JSON.stringify([{ id: "ra-test-chip", nombre: "Juan Pérez López" }]));
              localStorage.setItem(ka, "ra-test-chip");
              loadFichas();
              return $("px-chip-label").textContent.indexOf("JPL") === 0 && $("kpi-px-status").textContent.indexOf("JPL") === 0 && chip.classList.contains("has-ficha");
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA;
              ids.forEach((i, n) => { $(i).textContent = prev[n]; });
              chip.classList.toggle("has-ficha", had);
            }
          }],
          ["v1.4: privacidad hacia la IA — stripForAi quita folio y «Elabora», detectPii marca «Exp.», la entrega no lleva folio", () => {
            const nota = "Identificación: 40a M | Exp. 001234 | Alergias: ninguna\nPLAN: reposo\n------\nElabora: Dr. X · Céd. Prof. 123";
            const s = stripForAi(nota, "Exp. 001234");
            const fOld = fichas, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            let entrega = "";
            try {
              fichas = [{ id: "ra-test-priv", nombre: "Juan Pérez", edad: "40", sexo: "M", folio: "EXP987654", dx: "HTA" }];
              $("btn-open-entrega").click();
              entrega = $("entrega-output").textContent;
            } finally {
              fichas = fOld; $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
            const s3 = stripForAi("Identificación: 40a M | 3 | Alergias: ninguna\nFC 83 lpm, TA 120/80", "3");
            const s4 = stripForAi("cama EXP9876 y EXP98765", "EXP9876");
            return s3.split("\n")[0] === "Identificación: 40a M | Alergias: ninguna" && s3.indexOf("FC 83 lpm") !== -1 && s4 === "cama y EXP98765" && s.indexOf("001234") === -1 && !/Elabora/i.test(s) && s.indexOf("| |") === -1 && /40a M \| Alergias: ninguna/.test(s) && /PLAN: reposo/.test(s) &&
              stripForAi("a | b", "") === "a | b" && detectPii("Exp. 001234").indexOf("número de expediente") !== -1 && detectPii("Dolor torácico").length === 0 &&
              entrega.indexOf("EXP987654") === -1 && entrega.indexOf("JP") !== -1;
          }],
          ["v1.5: la historia clínica nunca va a la IA (centinela ZZHC-CENTINELA en varias secciones)", () => {
            const S = "ZZHC-CENTINELA", rawHc = localStorage.getItem(HC_KEY), kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n));
            const oldK = kk.map((k) => localStorage.getItem(k)), realFetch = window.fetch, bodies = [];
            const d = RAHC.nuevo({ app: "mg", fichaId: "ra-test-hc-a", nombre: S, iniciales: "ZZ", edad: 40, sexo: "F", folio: S });
            d.ahf.texto = S; d.app.texto = S; d.app.alergias.items.push({ agente: S, reaccion: S, gravedad: "" }); d.padecimientoActual.texto = S;
            d.plan.texto = S; d.diagnosticos.push({ texto: S, cie10: { sistema: "CIE-10", codigo: "Z00", texto: S }, tipo: "principal", certeza: "presuntivo" });
            const fuente = String(buildNom004Note) + String(callAiBridge) + String(stripForAi) + String(raBridgeText);
            try {
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-hc-a": d }));
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const nota = buildNom004Note(), baseAi = stripForAi(nota, [S]);
              callAiBridge({ prompt: baseAi }).catch(() => {});
              callAiBridge({ prompt: nota, systemInstruction: "x" }).catch(() => {});
              return nota.indexOf(S) === -1 && baseAi.indexOf(S) === -1 && bodies.length === 2 && bodies.every((b) => b.indexOf(S) === -1) &&
                fuente.indexOf("HC_KEY") === -1 && fuente.indexOf("hcDoc") === -1 && fuente.indexOf("RAHC") === -1 && /ZZHC/.test(RAHC.aTexto(d, {}));
            } finally {
              window.fetch = realFetch;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5: núcleo ra-hc 1.0.0 — nuevo/normalizar/validar, campos desconocidos y extendida siempre null", () => {
            const d = RAHC.nuevo({ app: "mg", fichaId: "ra-test-hc-b", edad: 30, sexo: "M" });
            const n = RAHC.normalizar({ formato: "ra-hc", version: "1.0.0", id: "hc_t", creada: "2026-12-03T10:00:00-06:00", actualizada: "2026-12-03T10:00:00-06:00", origen: { app: "mg" },
              identificacion: { extendida: { domicilio: "x" } }, firma: { metodo: "imagen" }, campoFuturo: { a: 1 }, ahf: { estado: "negado", futuro: 2 } });
            const mal = RAHC.nuevo({ app: "mg" }); mal.ahf.estado = "quizá";
            return RAHC.VERSION === "1.0.0" && RAHC.validar(d).ok && d.ago.estado === "no aplica" && d.identificacion.extendida === null && d.firma.metodo === "ninguna" &&
              n.identificacion.extendida === null && n.firma.metodo === "ninguna" && n.campoFuturo.a === 1 && n.ahf.futuro === 2 && n.ahf.estado === "negado" && RAHC.validar(n).ok &&
              !RAHC.validar({}).ok && !RAHC.validar(mal).ok && RAHC.estados.length === 4 && RAHC.secciones.length === 13 && RAHC.secciones[0].id === "identificacion" &&
              RAHC.calcIMC(70, 170) === 24.2 && RAHC.calcIMC(0, 170) === null;
          }],
          ["v1.5: la historia caduca con la ficha — se purgan las vencidas y las sin ficha", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, ahora = Date.now();
            try {
              const mk = (id, cad) => RAHC.nuevo({ app: "mg", fichaId: id, caducaMs: cad });
              const puro = RAHC.purgarVencidas({ a: mk("a", ahora + 3600000), b: mk("b", ahora - 1000), c: mk("c", ahora + 3600000) }, ahora, ["a", "b"]);
              fichas = [{ id: "ra-test-v", expiresAt: ahora + 3600000 }];
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-v": mk("ra-test-v", ahora + 3600000), "ra-test-x": mk("ra-test-x", ahora + 3600000), "ra-test-old": mk("ra-test-old", ahora - 5) }));
              const n = hcPurgar(), quedan = Object.keys(hcLeerMapa());
              const f = { id: "ra-test-v", expiresAt: ahora + 7200000 };
              hcRenovar(f);
              return Object.keys(puro.mapa).join() === "a" && puro.purgadas.length === 2 && n === 2 && quedan.join() === "ra-test-v" && Date.parse(hcLeerMapa()["ra-test-v"].caduca) === Math.floor((ahora + 7200000) / 1000) * 1000;
            } finally {
              fichas = sF;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5: clave propia ra_v1_mg_hc con prefijo, entra en el respaldo y no pisa a otras apps", () =>
            HC_KEY === "ra_v1_mg_hc" && raIsOwn(HC_KEY) && !raIsShared(HC_KEY) && raBackupTarget(HC_KEY, APP_META.id) === HC_KEY && raBackupTarget(HC_KEY, "otra-assist") === HC_KEY &&
            raBackupTarget("ra_v1_gyo_hc", APP_META.id) === null && raBackupTarget("ra_v1_hc", APP_META.id) === null && !HC_KEY.includes("token") && !HC_KEY.includes("apikey") &&
            localStorage.key && KA("fichas") === "ra_v1_mg_fichas" && RA_BK_ITER === 600000],
          ["v1.5: la impresión escapa el HTML (script) y marca Negados / No interrogado, pie y firma autógrafa", () => {
            const d = RAHC.nuevo({ app: "mg", nombre: "<scr" + "ipt>alert(1)</scr" + "ipt>", sexo: "F" });
            d.ahf.estado = "negado"; d.plan.texto = "<img src=x onerror=alert(2)>";
            const html = RAHC.aHtmlImpresion(d, { nombre: "<b>Dr</b>", cedula: "123" }, escapeHtml), txt = RAHC.aTexto(d, { nombre: "Dr. X" });
            return html.indexOf("<scr" + "ipt") === -1 && html.indexOf("<img") === -1 && html.indexOf("<b>Dr") === -1 && html.indexOf("&lt;script&gt;") !== -1 &&
              /Negados/.test(html) && /No interrogado/.test(html) && html.indexOf("Borrador de apoyo (Resident Assist). El expediente oficial es el de la unidad.") !== -1 &&
              /Firma autógrafa/.test(html) && /\[Negados\]/.test(txt) && /\[No interrogado\]/.test(txt);
          }],
          ["v1.5: cuota — 50 historias completas caben con margen y la hoja se arma por secciones con IMC automático", () => {
            const d = RAHC.nuevo({ app: "mg", fichaId: "ra-test-hc-q", nombre: "Paciente Prueba", edad: 50, sexo: "F" });
            const rel = "texto de relleno ".repeat(40);
            ["ahf", "app", "apnp", "ago"].forEach((s) => { d[s].texto = rel; });
            d.padecimientoActual.texto = rel; d.plan.texto = rel; d.exploracion.torax = rel;
            for (let i = 0; i < 8; i++) { d.resultadosPrevios.push({ fecha: "2026-12-03", estudio: "E" + i, resultado: rel }); d.app.medicamentos.push({ nombre: "M" + i, dosis: "d", via: "v", frecuencia: "f" }); }
            const un = JSON.stringify(d).length, mapa = {};
            for (let i = 0; i < 50; i++) mapa["px_" + i] = d;
            const total = JSON.stringify(mapa).length;
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            const ahora = Date.now();
            try {
              fichas = [{ id: "ra-test-ui", nombre: "Ana López", edad: 30, sexo: "F", folio: "C1", peso: 70, talla: 170, expiresAt: ahora + 3600000 }];
              hcAbrir("ra-test-ui");
              const secs = document.querySelectorAll("#hc-form details.hc-sec").length, imc = $("hc-imc") ? $("hc-imc").textContent : "";
              const ok = secs === 13 && imc === "24.2" && hcDoc.identificacion.iniciales === "AL" && hcDoc.caduca !== null && localStorage.getItem(HC_KEY) === rawHc &&
                RAHC.sistemas.length === 11 && document.querySelectorAll('#hc-form [data-hc="sistemas.cardiovascular.estado"]').length === 1;
              return ok && un < 40000 && total < 2000000;
            } finally {
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.1: un guardado fallido (cuota) no cierra la historia ni la descarta; con espacio sí cierra", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            const orig = Storage.prototype.setItem;
            try {
              fichas = [{ id: "ra-test-q", nombre: "Ana López", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-q");
              hcSucio = true;
              Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
              hcCerrar();
              const sigue = $("modal-hc").classList.contains("open") && hcDoc !== null && hcFichaId === "ra-test-q" && hcSucio === true;
              Storage.prototype.setItem = orig;
              hcCerrar();
              const cerro = !$("modal-hc").classList.contains("open") && hcDoc === null && !!hcLeerMapa()["ra-test-q"];
              return sigue && cerro;
            } finally {
              Storage.prototype.setItem = orig;
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = ""; hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.1: «Borrar todos» purga las historias clínicas al momento", () => {
            const rawHc = localStorage.getItem(HC_KEY), rawF = localStorage.getItem(KA("fichas")), rawA = localStorage.getItem(KA("active_ficha"));
            const sF = fichas, sA = activeFichaId, sOk = fichasLecturaOk, ahora = Date.now();
            let raNs = [], raRx = null;
            try {
              fichas = [{ id: "ra-test-d1", nombre: "Prueba", expiresAt: ahora + 3600000 }]; activeFichaId = "ra-test-d1"; fichasLecturaOk = true;
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-d1": RAHC.nuevo({ app: "mg", fichaId: "ra-test-d1", caducaMs: ahora + 3600000 }) }));
              const antes = Object.keys(hcLeerMapa()).length;
              raNs = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)).map((i) => [i, $(i).value]); raRx = { ...rxState };
              borrarTodasFichasLocales();
              return antes === 1 && Object.keys(hcLeerMapa()).length === 0 && fichas.length === 0 && activeFichaId === null;
            } finally {
              fichas = sF; activeFichaId = sA; fichasLecturaOk = sOk;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              if (rawF === null) localStorage.removeItem(KA("fichas")); else localStorage.setItem(KA("fichas"), rawF);
              if (rawA === null) localStorage.removeItem(KA("active_ficha")); else localStorage.setItem(KA("active_ficha"), rawA);
              raNs.forEach(([i, v]) => { $(i).value = v; }); if (raRx) { Object.assign(rxState, raRx); renderReceta(); }
              renderFichaModal(); updatePxIndicators();
            }
          }],
          ["v1.5.1: con las fichas dañadas no se borran las historias huérfanas (solo las vencidas por fecha)", () => {
            const rawHc = localStorage.getItem(HC_KEY), rawF = localStorage.getItem(KA("fichas")), rawA = localStorage.getItem(KA("active_ficha"));
            const sF = fichas, sA = activeFichaId, sOk = fichasLecturaOk, ahora = Date.now();
            try {
              const mk = (id, cad) => RAHC.nuevo({ app: "mg", fichaId: id, caducaMs: cad });
              const poner = () => localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-h1": mk("ra-test-h1", ahora + 3600000), "ra-test-h2": mk("ra-test-h2", ahora - 5000) }));
              poner();
              localStorage.setItem(KA("fichas"), "{dañado");
              loadFichas();
              const a = fichasLecturaOk === false, n1 = hcPurgar(), q1 = Object.keys(hcLeerMapa()).join();
              poner();
              localStorage.setItem(KA("fichas"), JSON.stringify([null, { id: "x" }]));
              loadFichas();
              const b = fichasLecturaOk === false, n2 = hcPurgar(), q2 = Object.keys(hcLeerMapa()).join();
              poner();
              localStorage.setItem(KA("fichas"), "[]");
              loadFichas();
              const c = fichasLecturaOk === true, n3 = hcPurgar(), q3 = Object.keys(hcLeerMapa()).join();
              return a && n1 === 1 && q1 === "ra-test-h1" && b && n2 === 1 && q2 === "ra-test-h1" && c && n3 === 2 && q3 === "";
            } finally {
              fichas = sF; activeFichaId = sA; fichasLecturaOk = sOk;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              if (rawF === null) localStorage.removeItem(KA("fichas")); else localStorage.setItem(KA("fichas"), rawF);
              if (rawA === null) localStorage.removeItem(KA("active_ficha")); else localStorage.setItem(KA("active_ficha"), rawA);
              updatePxIndicators();
            }
          }],
          ["v1.5.1: el archivo .ra-hc solo acepta iter 600000 o 120000 y lo valida antes de derivar la clave", () => {
            const src = String(hcDescifrar);
            return hcIterValida(600000) && hcIterValida(120000) && !hcIterValida(1) && !hcIterValida(0) && !hcIterValida(undefined) &&
              !hcIterValida(null) && !hcIterValida("600000") && !hcIterValida(100000000) && !hcIterValida(NaN) &&
              src.indexOf("hcIterValida") > -1 && src.indexOf("hcIterValida") < src.indexOf("deriveAesKey") && src.indexOf("env.iter) ||") === -1;
          }],
          ["v1.5.2: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_mg_fichas", "ra_v1_mg_hc", "ra_v1_zz_history", "ra_v1_psiq_x", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Elabora: Dr. X\nIdentificación: 40a M | " + folio + " | cama 3\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "mg") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "mg", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "mg", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_mg_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              stripForAi(nota, [folio]) === RACore.pii.stripForAi(nota, [folio], { profile: "mg" }) && stripForAi(nota, [folio]).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 Tel 4431234567").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 Tel 4431234567", "mg").join() &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.5.2: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              const verificar = () => {
                const a = detectPii("Tel 4431234567"), b = detectPii("Dolor torácico");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_mg_hc") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 && computeRenal(40, 70, 170, 0.9, "M").valid && computeHollidaySegar(8) === 800;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              /* núcleo roto solo en la anonimización: detectPii y stripForAi fallan cerrado (rol y puente sí siguen disponibles) */
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Dolor torácico");
              let rl = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { rl = true; }
              const nucleoRoto = ra.noVerificado === true && rb.noVerificado === true && rb.length > 0 && rl;
              return sinNucleo && nucleoRoto;
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.3: historia importada conserva el médico autor original al abrir, guardar, copiar e imprimir", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            const sMed = [K("med_nombre"), K("med_cedula")].map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("med_nombre"), "Dr. Local Teléfono"); localStorage.setItem(K("med_cedula"), "111111");
              fichas = [{ id: "ra-test-imp", nombre: "Paciente Imp", sexo: "F", expiresAt: Date.now() + 3600000 }];
              const docImp = RAHC.nuevo({ app: "mg", fichaId: "ra-otra", nombre: "Paciente Imp", sexo: "F", medico: { nombre: "Dra. Autora Original", cedula: "7654321", tituloProf: "Médico Cirujano", titulo: "UNAM" } });
              docImp.origen.fichaId = "ra-test-imp";
              docImp.extra.importadoDe = { fichaId: "ra-otra", app: "mg", firmaOriginal: JSON.parse(JSON.stringify(docImp.firma)) };
              localStorage.setItem(HC_KEY, JSON.stringify({ "ra-test-imp": docImp }));
              hcAbrir("ra-test-imp");
              const okAbrir = hcDoc.firma.nombre === "Dra. Autora Original" && hcDoc.firma.cedula === "7654321";
              hcDoc.padecimientoActual.texto = "Control";
              hcGuardar(true);
              const guardada = hcLeerMapa()["ra-test-imp"];
              const txt = RAHC.aTexto(hcDoc, hcMedicoEfectivo(hcDoc));
              const html = RAHC.aHtmlImpresion(hcDoc, hcMedicoEfectivo(hcDoc), escapeHtml);
              return okAbrir && guardada.firma.nombre === "Dra. Autora Original" && guardada.firma.cedula === "7654321" &&
                /Dra\. Autora Original/.test(txt) && !/Dr\. Local Teléfono/.test(txt) &&
                /Dra\. Autora Original/.test(html) && !/Dr\. Local Teléfono/.test(html);
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = ""; hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
              [K("med_nombre"), K("med_cedula")].forEach((k, i) => { if (sMed[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, sMed[i]); });
            }
          }],
          ["v1.5.3: IMC valida talla en cm (40–250) y avisa si se captura en metros (1.70)", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-imc", nombre: "Ana", peso: 70, talla: 1.70, expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-imc");
              const m1 = $("hc-imc").textContent, a1 = $("hc-imc-aviso").textContent;
              const inp = document.querySelector('#hc-form [data-hc="exploracion.signos.talla_cm"]');
              inp.value = "170"; inp.dispatchEvent(new Event("input", { bubbles: true }));
              const m2 = $("hc-imc").textContent, a2 = $("hc-imc-aviso").textContent;
              return RAHC.calcIMC(70, 1.70) === null && RAHC.calcIMC(70, 170) === 24.2 &&
                m1 === "—" && /40–250/.test(a1) && m2 === "24.2" && a2 === "";
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = ""; hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.3: secciones clínicas muestran Pendiente / Sin hallazgos / Registrado y omiten Pendiente si ya hay datos", () => {
            const d = RAHC.nuevo({ app: "mg", nombre: "Px", sexo: "F" });
            d.ahf.estado = "negado";
            d.estadoSecciones.exploracion = "negado";
            d.estadoSecciones.plan = "positivo";
            d.padecimientoActual.texto = "Tos de 2 días";
            const txt = RAHC.aTexto(d, { nombre: "Dr. X" });
            const html = RAHC.aHtmlImpresion(d, { nombre: "Dr. X" }, escapeHtml);
            return hcBadge && RAHC.etiquetaEstado("no interrogado", true, "plan") === "Pendiente" &&
              RAHC.etiquetaEstado("negado", true, "exploracion") === "Sin hallazgos" &&
              RAHC.etiquetaEstado("positivo", true, "plan") === "Registrado" &&
              /ANTECEDENTES HEREDOFAMILIARES\s+\[Negados\]/.test(txt) &&
              /EXPLORACIÓN FÍSICA\s+\[Sin hallazgos\]/.test(txt) &&
              /PRONÓSTICO\s+\[Pendiente\]/.test(txt) &&
              !/PADECIMIENTO ACTUAL\s+\[(?:Pendiente|No interrogado)\]/.test(txt) &&
              /Sin hallazgos/.test(html) && !/Exploración física.*Negados/.test(html);
          }],
          ["v1.5.3: exportar .ra-hc y respaldo cifrado liberan URL temporal con revokeObjectURL", () => {
            const expSrc = String(hcCifrar) + String($("btn-hc-exportar").onclick || "") + document.documentElement.innerHTML;
            const b1 = expSrc.indexOf('a.download = "HC-" + todayISO() + ".ra-hc";');
            const b2 = expSrc.indexOf('a.download = "mg-assist-respaldo-" + todayISO() + ".json";');
            return b1 !== -1 && b2 !== -1 &&
              expSrc.slice(b1, b1 + 260).indexOf("URL.revokeObjectURL") !== -1 &&
              expSrc.slice(b2, b2 + 260).indexOf("URL.revokeObjectURL") !== -1;
          }],
          ["v1.5.4: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt, contents y systemInstruction)", () => {
            const sF = fichas, sA = activeFichaId, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              fichas = [{ id: "ra-test-sent", nombre: "Zzhc Centinela Prueba", folio: "EXP-99887", edad: "40", sexo: "M" }]; activeFichaId = "ra-test-sent";
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TA 120/80";
              callAiBridge({ prompt: t }).catch(() => {});
              callAiBridge({ contents: [{ role: "user", parts: [{ text: t }] }], systemInstruction: "Nota de " + t }).catch(() => {});
              const todo = bodies.join("|").toLowerCase();
              return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) && bodies[0].indexOf("TA 120/80") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
            } finally {
              fichas = sF; activeFichaId = sA; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.4: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {
            const realFetch = window.fetch, bodies = [], bloq = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              ["Familiar al 55 00 00 00 00, TA 120/80", "12345678901234"].forEach((t) => {
                const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
                callAiBridge({ prompt: t }).catch(() => {});
              });
              const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
              aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
              const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
              $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
              return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
            } finally {
              window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.4: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar» llega intacto y la vista previa escapa el HTML", () => {
            const realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar";
              const r = aiPrepare([t]);
              callAiBridge({ prompt: t }).catch(() => {});
              const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
              aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
              const html = $("ai-preview-body").innerHTML, esc = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
              $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
              return !!r && r.ok && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && esc;
            } finally {
              window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.4: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
            const sv = RAC, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              RAC = null;
              const a = aiPrepare(["TA 120/80"]); callAiBridge({ prompt: "TA 120/80" }).catch(() => {});
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect, stripForAi: sv.pii.stripForAi } };
              const b = aiPrepare(["TA 120/80"]); callAiBridge({ prompt: "TA 120/80" }).catch(() => {});
              const toastB = $("toast").textContent;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
              const c = aiPrepare(["TA 120/80"]); callAiBridge({ prompt: "TA 120/80" }).catch(() => {});
              return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
                Array.from(document.scripts).some((s) => /core\/ra-core-1\.2\.js$/.test(s.getAttribute("src") || ""));
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.5.6: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr ni nota) y alergia BL = penicilinas y cefalosporinas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1990-03-04", edad: 34, sexo: "F", folio: "EXP-88123", peso: 70, talla: 165, dx: "Faringitis", cr: 1.3, embarazo: "lactancia", alergias: "sulfas y AINEs", alergiaBL: true, hepato: false, curp: "XXXX900304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }], diag: "Faringitis", indic: "", ctx: { tfg: 90, edad: 34, peso: 70, alergiaBL: true, embarazo: true, hepato: false }, proto: "faringo", blocked: false });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1990-03-04|XXXX900304|texto de nota|"folio"|"fnac"|"curp"|"cr"|"nota"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "mg" && b.origen.version === APP_META.version && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.5.6: items del borrador iguales a lo impreso (sig, dosis, surtir, grupo) y botón deshabilitado si está bloqueada o vacía", () => {
            const its = [{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "con agua" }, { key: "tramadol", cant: 1, freq: 12, dias: 3, nota: "" }, { key: "paracetamol_ped", cant: 1, freq: 6, dias: 3, nota: "" }];
            const ctx = { tfg: NaN, edad: 30, peso: 70, alergiaBL: false, embarazo: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false });
            if (!b || b.items.length !== 3) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it), x = b.items[i], d = MG_DRUGS[it.key];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.freqH === it.freq && x.dias === it.dias &&
                x.cant === Math.ceil(it.cant * (24 / it.freq) * it.dias) && x.mgToma === (d.mg ? d.mg * it.cant : 0) && x.grupoOrigen === (d.controlado ? "II" : "");
            });
            return iguales && b.items[2].catId === "" && b.items[0].dosis === "2 tabletas (1000 mg)" && b.paciente.tfg === null && b.paciente.nombre === "" &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: its, blocked: true }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }],
          ["v1.5.7: captura fluida HC — barra de salto (13), progreso, píldora 1-toque sincronizada y botón Siguiente", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, sAb = hcAbiertos, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-ux", nombre: "María Ruiz", edad: 28, sexo: "F", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-ux");
              const pills = $("hc-nav") ? $("hc-nav").querySelectorAll("[data-hc-jump]").length : 0;
              const secs = document.querySelectorAll("#hc-form details.hc-sec").length;
              const paOpen = !!(document.querySelector('#hc-form details.hc-sec[data-sec="padecimientoActual"]')?.open);
              const prog0 = $("hc-prog-text") ? $("hc-prog-text").textContent : "";
              const segBtn = document.querySelector('#hc-form [data-hc-seg-path="ahf.estado"][data-hc-seg-val="negado"]');
              if (!segBtn) return false;
              segBtn.click();
              const sel = document.querySelector('#hc-form select[data-hc="ahf.estado"]');
              const nxtBtn = document.querySelector('#hc-form details.hc-sec[data-sec="padecimientoActual"] [data-hc-next="sistemas"]');
              if (!nxtBtn) return false;
              nxtBtn.click();
              const sisOpen = !!(document.querySelector('#hc-form details.hc-sec[data-sec="sistemas"]')?.open);
              const paClosed = !(document.querySelector('#hc-form details.hc-sec[data-sec="padecimientoActual"]')?.open);
              const prog1 = $("hc-prog-text") ? $("hc-prog-text").textContent : "";
              return pills === 13 && secs === 13 && paOpen && prog0 === "1/12" &&
                hcDoc.ahf.estado === "negado" && sel && sel.value === "negado" && segBtn.classList.contains("is-active") &&
                sisOpen && paClosed && prog1 === "2/12";
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcAbiertos = sAb; hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              if ($("hc-nav")) $("hc-nav").innerHTML = "";
              hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.7: «Marcar pendientes negados» en sistemas respeta positivos previos y mantiene esquema ra-hc válido", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, sAb = hcAbiertos, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-sis", nombre: "Luis Gómez", edad: 45, sexo: "M", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-sis");
              const posBtn = document.querySelector('#hc-form [data-hc-seg-path="sistemas.respiratorio.estado"][data-hc-seg-val="positivo"]');
              if (!posBtn) return false;
              posBtn.click();
              const allBtn = document.querySelector('#hc-form [data-hc-sis-all="negado"]');
              if (!allBtn) return false;
              allBtn.click();
              const okPos = hcDoc.sistemas.respiratorio.estado === "positivo";
              const restoNeg = RAHC.sistemas.every((s) => s[0] === "respiratorio" || hcDoc.sistemas[s[0]].estado === "negado");
              const val = RAHC.validar(hcDoc);
              return okPos && restoNeg && val.ok === true;
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcAbiertos = sAb; hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              if ($("hc-nav")) $("hc-nav").innerHTML = "";
              hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.5.8: cita de HTA corregida (ACC/AHA 2017 y ESC 2024 por separado; sin «ACC/AHA & ESC 2024»)", () => {
            const r = $("hta-ref");
            return !!r && /AHA\/ACC 2025/.test(r.textContent) && /ESC 2024/.test(r.textContent) && !/&\s*ESC/.test(r.textContent);
          }],
          ["v1.5.9: lumbalgia con metocarbamol 1,500 mg c/6 h x 3 días (36 tabletas) sin bloqueo de dosis máxima", () => {
            const ctx = { edad: 40, peso: 70, tfg: 90, redflags: 0 };
            const d = buildProtocolData("lumbalgia", ctx);
            const m = d.items.find((i) => i.key === "metocarbamol");
            const fx = formatRxItem(m);
            const w = validateReceta(d.items, ctx);
            const warns = Array.isArray(w) ? w : (w && w.warns) || [];
            return !!m && m.cant === 3 && m.freq === 6 && m.dias === 3 && fx.dailyMg === 6000 && MG_DRUGS.metocarbamol.max === 6000 &&
              !warns.some((x) => /Metocarbamol/.test(x) && /⛔/.test(x));
          }],
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora con el oro único de la Marca 2.0 (v1.5.10)", () => {
            const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
            const card = cs(".card"), nav = cs(".bottom-nav"), btn = cs(".btn");
            const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
            const wide = window.innerWidth >= 1080;
            return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 &&
              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&
              gold === "#d6a540";
          }],
          ["v1.6 DM2: metformina por TFG 45 habitual, 44 reducida (1 tableta), 30 reducida y 29 suspender", () => {
            const a = computeMetforminaTfg(45), b = computeMetforminaTfg(44), c = computeMetforminaTfg(30), d = computeMetforminaTfg(29), e = computeMetforminaTfg(NaN);
            return a.estado === "habitual" && a.maxMg === 2550 && b.estado === "reducida" && b.maxTabs === 1 && b.maxMg === 1000 &&
              c.estado === "reducida" && d.estado === "suspender" && d.maxTabs === 0 && e.estado === "sin_tfg" && /no iniciar/.test(b.txt);
          }],
          ["v1.6 DM2: tope 2,550 mg/día y regla tfgTope (TFG 40: ⛔ solo si rebasa 1,000 mg/día)", () => {
            const w = (cant, freq, tfg) => validateReceta([{ key: "metformina", cant, freq, dias: 30, nota: "" }], { tfg });
            const has = (arr, re) => arr.some((x) => re.test(x));
            return MG_DRUGS.metformina.tfgTope.tfg === 45 && MG_DRUGS.metformina.tfgTope.max === 1000 &&
              has(w(2, 24, 40), /⛔ Metformina con TFG < 45: máximo 1,000 mg\/día/) && !has(w(1, 24, 40), /máximo 1,000/) &&
              !has(w(2, 24, 50), /máximo 1,000/) && w(1, 8, 90).length === 0 && has(w(1, 6, 90), /excede el máximo \(2550/) &&
              has(w(1, 24, 29), /RENAL/) && validateReceta([{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "" }], { tfg: 40 }).length === 0;
          }],
          ["v1.6 DM2: insulina basal de inicio con 80 kg = 10 U o 8–16 U (0.1–0.2 U/kg) y sin peso no calcula", () => {
            const a = computeBasalInicio(80), b = computeBasalInicio(NaN);
            return a.fija === 10 && a.uKgMin === 8 && a.uKgMax === 16 && b.uKgMin === null && computeBasalInicio(75).uKgMin === 7 && computeBasalInicio(75).uKgMax === 15 && b.fija === 10 &&
              insulinaBasalIndicada(10.5, NaN, false).indicada && insulinaBasalIndicada(8, 300, false).indicada && insulinaBasalIndicada(8, 250, true).indicada &&
              !insulinaBasalIndicada(10, 299, false).indicada;
          }],
          ["v1.6 DM2: titulación de la basal (ayuno 160 → +2 U; 100 → 0; hipoglucemia → −10–20 %)", () => {
            const a = titularBasal(20, 160, false), b = titularBasal(20, 100, false), c = titularBasal(20, 100, true), d = titularBasal(20, 70, false);
            return a.delta === 2 && a.nuevaMin === 22 && b.delta === 0 && c.accion === "bajar" && c.nuevaMin === 16 && c.nuevaMax === 18 && /10–20 %/.test(c.txt) &&
              d.delta === 0 && titularBasal(0, 160, false) === null && titularBasal(20, NaN, false) === null;
          }],
          ["v1.6 DM2: sobrebasalización por 0.6 U/kg/día o diferencia acostarse–mañana ≥ 50 mg/dL", () => {
            const a = sobrebasal(48, 80, NaN, NaN), b = sobrebasal(20, 80, 200, 140), c = sobrebasal(20, 80, 190, 141), d = sobrebasal(40, 80, 150, 140);
            return a.alerta && a.razones.length === 1 && b.alerta && b.dif === 60 && !c.alerta && !d.alerta && sobrebasal(0, 0, NaN, NaN).alerta === false;
          }],
          ["v1.6 DM2: receta de insulina glargina/NPH en UI con frascos o plumas para 30 días y borrador al Recetario válido", () => {
            const g = formatRxItem({ key: "insulina_glargina", cant: 10, freq: 24, dias: 30, nota: "" });
            const g2 = formatRxItem({ key: "insulina_glargina", cant: 40, freq: 24, dias: 30, nota: "" });
            const n = formatRxItem({ key: "insulina_nph", cant: 40, freq: 24, dias: 30, nota: "al acostarse" });
            const b = raBuildBorrador({ ficha: null, items: [{ key: "insulina_nph", cant: 20, freq: 24, dias: 30, nota: "" }, { key: "insulina_glargina", cant: 10, freq: 24, dias: 30, nota: "" }], ctx: { tfg: 90, edad: 50, peso: 80, alergiaBL: false, embarazo: false, hepato: false }, proto: "dm2", blocked: false });
            return /^Aplicar 10 UI por vía subcutánea cada 24 horas/.test(g.line) && /U-100/.test(g.line) && /28 días de abierta/.test(g.line) && /Surtir: 2 plumas de 3 mL \(300 UI\) c\/u \(360 UI/.test(g.total) &&
              g.dailyMg === 0 && g2.envases === 5 && n.envases === 2 && /2 frascos/.test(n.total) && n.controlado === "" && !MG_DRUGS.insulina_nph.controlado &&
              !!b && b.items[0].catId === "insulina_nph" && b.items[1].catId === "insulina_glargina" && b.items.every((i) => i.cant >= 1 && i.cant <= 999 && i.mgToma === 0 && /UI/.test(i.dosis)) &&
              b.items[0].cant === 2 && b.items[0].unidad === "frascos" && b.items[1].unidad === "plumas" && validateReceta(b.items.map((i) => ({ key: i.origenKey, cant: 10, freq: 24, dias: 30, nota: "" })), { tfg: 90 }).length === 0;
          }],
          ["v1.6 DM2: metas por estratos del adulto mayor y segundo fármaco según ECV, IC y ERC", () => {
            const a = dm2Meta(50, ""), s = dm2Meta(70, "sano"), c = dm2Meta(70, "complejo"), m = dm2Meta(80, "muy_complejo"), p = dm2Meta(70, "");
            const t = dm2SegundoFarmaco({ ecv: true, ic: false, icFepObes: false, erc: false }, 90).join(" ");
            const t2 = dm2SegundoFarmaco({ ecv: false, ic: true, icFepObes: true, erc: false }, 50).join(" ");
            return a.a1cTxt === "&lt; 7 %" && a.ayuno === "80–130 mg/dL" && /&lt; 180/.test(a.pp) && s.a1cTxt === "&lt; 7.0–7.5 %" && c.a1cTxt === "&lt; 8.0 %" && c.a1cMax === 8 &&
              m.a1cMax === null && /sin meta de HbA1c/.test(m.a1cTxt) && p.pendiente === true && /arGLP-1 o iSGLT2/.test(t) && /IMSS-718-18/.test(t) && !/KDIGO/.test(t) &&
              /iSGLT2 \(ADA/.test(t2) && /GIP\/GLP-1/.test(t2) && /KDIGO 2022/.test(t2);
          }],
          ["v1.6 DM2: protocolo de Recetas «dm2» con metformina según TFG e insulina basal solo si el médico la marca", () => {
            const base = { edad: 55, peso: 80, tfg: 70, redflags: 0 };
            const a = buildProtocolData("dm2", base), b = buildProtocolData("dm2", Object.assign({}, base, { dm2Ins: true, dm2Ui: 10, dm2Tipo: "glargina" }));
            const c = buildProtocolData("dm2", Object.assign({}, base, { tfg: 40, dm2YaToma: true })), d = buildProtocolData("dm2", Object.assign({}, base, { tfg: 25, dm2Ins: true, dm2Ui: 12, dm2Tipo: "nph" }));
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return a.items.length === 1 && a.items[0].key === "metformina" && a.items[0].cant === 1 && b.items.length === 2 && b.items[1].key === "insulina_glargina" && b.items[1].cant === 10 &&
              c.items[0].key === "metformina" && /1 tableta al día/.test(c.guide) && d.items.length === 1 && d.items[0].key === "insulina_nph" && /suspender/.test(d.guide) &&
              e.length === 3 && e[0] === "dm2" && e[1] === "lipidos" && e[2] === "htaseg" && !!$("calc-dm2") && JUMP_ITEMS.some((x) => /DM2/.test(x.lbl));
          }],
          ["v1.6 DM2 (fix1): metformina TFG 30–44 solo con «Ya toma», sin TFG no hay metformina, ayuno < 70 baja, basal en pluma con cebado, 75 kg → 7–15 U y aviso de frecuencia de insulina", () => {
            const base = { edad: 55, peso: 75, tfg: 40, redflags: 0 };
            const sin = buildProtocolData("dm2", base), con = buildProtocolData("dm2", Object.assign({}, base, { dm2YaToma: true }));
            const nt = buildProtocolData("dm2", Object.assign({}, base, { tfg: NaN, dm2YaToma: true }));
            const t = titularBasal(20, 65, false), t2 = titularBasal(20, 75, false);
            const p = formatRxItem({ key: "insulina_glargina", cant: 10, freq: 24, dias: 30, nota: "" });
            const i = computeBasalInicio(75);
            const w = validateReceta([{ key: "insulina_glargina", cant: 10, freq: 12, dias: 30, nota: "" }], { tfg: 90 });
            return sin.items.every((x) => x.key !== "metformina") && con.items.length === 1 && con.items[0].key === "metformina" && /no iniciar/.test(con.items[0].nota) &&
              nt.items.every((x) => x.key !== "metformina") && /Capture la TFG para indicar metformina/.test(nt.guide) &&
              t.accion === "bajar" && t.nuevaMin === 16 && /hipoglucemia nivel 1/.test(t.txt) && t2.delta === 0 && /vigilar/.test(t2.txt) &&
              p.envases === 2 && p.totUI === 360 && i.uKgMin === 7 && i.uKgMax === 15 && w.length === 1 && w[0].startsWith("⚠️");
          }],
          ["v1.6.1 Lípidos: PREVENT-ASCVD 10 años (casos del documento ±0.1: 9.195 / 10.194 / 2.102 / 10.594 con estatina; extras 14.205 / 5.568 / 16.273), fuera de 30–79 años no calcula y la PCE ya no existe", () => {
            const P = computePrevent, near = (v, x) => v !== null && Math.abs(v - x) <= 0.1;
            return near(P("F", 50, 200, 45, 160, 90, true, true, false, false), 9.195) && near(P("M", 50, 200, 45, 160, 90, true, true, false, false), 10.194) &&
              near(P("F", 45, 200, 60, 120, 95, false, true, false, false), 2.102) && near(P("M", 75, 240, 90, 130, 105, true, false, false, true), 10.594) &&
              near(P("M", 66, 188, 52, 148, 67, false, true, true, true), 14.205) && near(P("M", 60, 210, 45, 140, 80, false, false, false, false), 5.568) &&
              near(P("F", 70, 220, 50, 150, 45, true, false, true, false), 16.273) &&
              P("F", 29, 200, 45, 120, 90, false, false, false, false) === null && P("F", 80, 200, 45, 120, 90, false, false, false, false) === null &&
              P("", 50, 200, 45, 120, 90, false, false, false, false) === null && P("F", 50, 200, 45, 120, NaN, false, false, false, false) === null &&
              typeof computePCE === "undefined" && !$("lip-raza") && !!$("lip-tfg") && !!$("btn-lip-tfg") && !!$("lip-est") && /población de EUA/.test(PREVENT_AVISO) && /POR PRECISAR/.test(PREVENT_AVISO);
          }],
          ["v1.6.1 Lípidos: cortes PREVENT 2026 (< 3 bajo, 3–< 5 limítrofe, 5–< 10 intermedio, ≥ 10 alto)", () => {
            const c = preventCategoria;
            return c(2.9) === "bajo" && c(3) === "limítrofe" && c(4.9) === "limítrofe" && c(5) === "intermedio" && c(9.9) === "intermedio" && c(10) === "alto" && c(25) === "alto";
          }],
          ["v1.6.1 Lípidos: indicación ACC/AHA 2026 (ECV alta y > 75 a individualizar; LDL 190 máxima tolerada; DM/ERC 40–75 ≥ moderada; PREVENT 10 % alta, 7 % moderada, 4 % limítrofe sin estatina por defecto, 2 % estilo; > 75 a 2.5 años)", () => {
            const n = (o) => lipIndicacion(o).nivel, t = (o) => lipIndicacion(o).txt;
            return n({ ecv: true, ldl: 100, edad: 60 }) === "alta" && n({ ecv: true, ldl: 100, edad: 80 }) === "individualizar" && /moderada o alta, individualizar/.test(t({ ecv: true, edad: 80 })) &&
              n({ ldl: 190, edad: 50 }) === "alta" && /máxima tolerada/.test(t({ ldl: 190, edad: 50 })) &&
              n({ dm: true, edad: 50, ldl: 120 }) === "moderada" && n({ dm: true, dmPot: true, edad: 50, ldl: 120 }) === "alta" && n({ edad: 60, ldl: 120, tfg: 50 }) === "moderada" &&
              n({ edad: 55, ldl: 130, riesgo: 12 }) === "alta" && n({ edad: 55, ldl: 130, riesgo: 7 }) === "moderada" && n({ edad: 55, ldl: 130, riesgo: 4 }) === "considerar" && /por defecto, sin estatina/.test(t({ edad: 55, ldl: 130, riesgo: 4 })) &&
              n({ edad: 55, ldl: 130, riesgo: 2 }) === "estilo" && n({ edad: 55, ldl: 130 }) === "falta" && n({ edad: 55, ldl: 60, riesgo: 10 }) === "individualizar" &&
              n({ edad: 80, ldl: 130 }) === "individualizar" && /esperanza de vida es ≥ 2\.5 años \(2b\)/.test(t({ edad: 80, ldl: 130 })) && n({ dm: true, edad: 35, ldl: 130, riesgo: 4 }) === "considerar";
          }],
          ["v1.6.1 Lípidos: metas ACC/AHA 2026 por categoría (limítrofe/intermedio/DM 40–75 < 100; alto/CAC 100–999/ECV < 70; muy alto/CAC ≥ 1000 < 55), no-HDL = LDL + 30 y ezetimiba si no llega", () => {
            const m = lipMeta2026;
            const a = m({ cat: "limítrofe", ldl: 120 }), b = m({ cat: "intermedio", ldl: 90 }), c = m({ cat: "alto", ldl: 100 }), d = m({ dm: true, edad: 60, ldl: 110 });
            return a.meta === 100 && a.noHdl === 130 && a.enMeta === false && a.redPct === 16.7 && a.ezetimiba === true && a.redMinPct === null && b.meta === 100 && b.enMeta === true && b.ezetimiba === false &&
              c.meta === 70 && c.noHdl === 100 && c.redMinPct === 50 && d.meta === 100 && m({ dm: true, dmPot: true, edad: 60 }).meta === 70 &&
              m({ ecv: true, ldl: 90 }).meta === 70 && m({ ecv: true, muyAlto: true, ldl: 90 }).meta === 55 && m({ ecv: true, muyAlto: true }).noHdl === 85 &&
              m({ cat: "intermedio", cac: "1000" }).meta === 55 && m({ cat: "intermedio", cac: "100-999" }).meta === 70 && m({ cat: "bajo" }) === null && m({}) === null;
          }],
          ["v1.6.1 Lípidos: referencia ESC/EAS 2019 (55 / 70 / 100 / 116) con % de reducción y texto de la nota solo con números", () => {
            const a = lipMetaEsc("muy_alto", 110), b = lipMetaEsc("alto", 140), c = lipMetaEsc("moderado", 130), d = lipMetaEsc("bajo", 100), e = lipMetaEsc("muy_alto", 50);
            const t = lipResumen({ edad: 55, ct: 213, hdl: 50, ldl: 130, tas: 120, riesgo: 5.3, meta: 70 });
            return a.meta === 55 && a.redPct === 50 && a.redMinPct === 50 && a.enMeta === false && b.meta === 70 && b.redPct === 50 && c.meta === 100 && c.redPct === 23.1 &&
              d.meta === 116 && d.enMeta === true && d.redPct === 0 && e.enMeta === true && lipMetaEsc("", 100) === null && lipMetaEsc("alto", NaN).redPct === null &&
              /edad 55 a, CT 213, HDL 50, LDL 130, TAS 120, riesgo ASCVD a 10 años 5.3 %, meta de LDL &lt; 70/.test(t) && !/paciente|nombre|CURP|NSS|expediente/i.test(t);
          }],
          ["v1.6.2 Lípidos: rosuvastatina 20 mg con TFG 50 da ⛔ (tope 10) y 10 mg no; con TFG 25 el tope es 10; atorvastatina 80 mg sin ⛔ y 120 mg con ⛔; ezetimiba máximo 10 mg", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r40 = w("rosuvastatina", 2, 50, 20), r20 = w("rosuvastatina", 1, 50, 20), s20 = w("rosuvastatina", 1, 25, 20), s10 = w("rosuvastatina", 1, 25, 10), a80 = w("atorvastatina", 2, 90, 40), a120 = w("atorvastatina", 3, 90, 40);
            const tt = MG_DRUGS.rosuvastatina.tfgTope;
            return Array.isArray(tt) && tt.length === 2 && tt[0].tfg === 30 && tt[0].max === 10 && tt[1].tfg === 60 && tt[1].max === 10 && MG_DRUGS.metformina.tfgTope.tfg === 45 &&
              MG_DRUGS.atorvastatina.max === 80 && MG_DRUGS.rosuvastatina.max === 40 && MG_DRUGS.ezetimiba.max === 10 &&
              r40.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && !w("rosuvastatina", 1, 50, 10).some((x) => x.startsWith("⛔")) &&
              s20.some((x) => x.startsWith("⛔") && /TFG < 30: máximo 10 mg\/día/.test(x)) && !s10.some((x) => x.startsWith("⛔")) && w("rosuvastatina", 2, 90, 20).length === 0 &&
              a80.length === 0 && a120.some((x) => x.startsWith("⛔") && /excede el máximo/.test(x)) && w("ezetimiba", 2, 90, 10).some((x) => x.startsWith("⛔")) && w("ezetimiba", 1, 90, 10).length === 0 &&
              validateReceta([{ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "" }], { tfg: 90, embarazo: true }).some((x) => /EMBARAZO/.test(x)) &&
              formatRxItem({ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 40 }).line.indexOf("(40 mg)") > 0 && /tabletas de 40 mg/.test(formatRxItem({ key: "atorvastatina", cant: 1, freq: 24, dias: 30, nota: "", mgTab: 40 }).title);
          }],
          ["v1.6.1 Lípidos: protocolo de Recetas «lipidos» (riesgo alto = atorvastatina 40 mg c/24 h por 30 días; rosuvastatina; ezetimiba solo si se marca; TFG < 30) y borrador al Recetario (catId = clave MG; en el Recetario entra como medicamento libre)", () => {
            const base = { edad: 55, peso: 80, tfg: 90, redflags: 0 };
            const a = buildProtocolData("lipidos", Object.assign({}, base, { lipInt: "alta", lipEst: "atorvastatina", lipEze: false }));
            const b = buildProtocolData("lipidos", Object.assign({}, base, { lipInt: "moderada", lipEst: "rosuvastatina", lipEze: true }));
            const r = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "alta", lipEst: "rosuvastatina" }));
            const m = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "moderada", lipEst: "rosuvastatina" }));
            const z = buildProtocolData("lipidos", base);
            const bor = raBuildBorrador({ ficha: null, items: b.items, ctx: { tfg: 90, edad: 55, peso: 80, alergiaBL: false, embarazo: false, hepato: false }, proto: "lipidos", blocked: false });
            return a.items.length === 1 && a.items[0].key === "atorvastatina" && a.items[0].mgTab === 40 && a.items[0].freq === 24 && a.items[0].dias === 30 && /40 mg c\/24 h/.test(a.guide) && validateReceta(a.items, { tfg: 90 }).length === 0 &&
              b.items.length === 2 && b.items[0].key === "rosuvastatina" && b.items[0].mgTab === 10 && b.items[1].key === "ezetimiba" && a.items.every((x) => x.key !== "ezetimiba") &&
              r.items.length === 1 && r.items[0].key === "atorvastatina" && m.items[0].key === "rosuvastatina" && m.items[0].mgTab === 5 && !/POR PRECISAR cotejo/.test(m.guide) && /rosuvastatina máximo 10 mg\/día \(KDIGO 2013\)/.test(m.guide) &&
              z.items.length === 0 && /embarazo\/lactancia y hepatopatía activa/.test(a.guide) && /4–12 semanas/.test(a.guide) &&
              !!bor && bor.items[0].catId === "rosuvastatina" && bor.items[1].catId === "ezetimiba" && bor.items[0].mgToma === 10 && bor.items[0].pres === "tabletas de 10 mg" && bor.items[0].cant === 30;
          }],
          ["v1.6.1 Lípidos: TFG 25 con intensidad alta cambia a atorvastatina 20 mg con el aviso de KDIGO 2013; TFG 45 con rosuvastatina baja a 10 mg sin ⛔; TFG 90 sigue en 40 mg; indicaciones con anticoncepción", () => {
            const base = { edad: 55, peso: 80, tfg: 90, redflags: 0 };
            const a = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "alta", lipEst: "atorvastatina" }));
            const b = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 25, lipInt: "alta", lipEst: "rosuvastatina" }));
            const c = buildProtocolData("lipidos", Object.assign({}, base, { tfg: 45, lipInt: "alta", lipEst: "rosuvastatina" }));
            const d = buildProtocolData("lipidos", Object.assign({}, base, { lipInt: "alta", lipEst: "atorvastatina" }));
            return a.items[0].key === "atorvastatina" && a.items[0].mgTab === 20 && b.items[0].key === "atorvastatina" && b.items[0].mgTab === 20 && /KDIGO 2013 sugiere atorvastatina 20 mg \(criterio del médico\)/.test(a.guide) &&
              validateReceta(a.items, { tfg: 25 }).length === 0 && c.items[0].key === "rosuvastatina" && c.items[0].mgTab === 10 && !validateReceta(c.items, { tfg: 45 }).some((x) => x.startsWith("⛔")) &&
              d.items[0].mgTab === 40 && !/KDIGO 2013 sugiere/.test(d.guide) && /Si puede embarazarse, usar método anticonceptivo\./.test(d.indic);
          }],
          ["v1.6.1 Lípidos: casilla «En diálisis» (calculadora y Recetas) con el aviso «No iniciar estatina en diálisis (KDIGO 2013); si ya la toma, continuar»", () => {
            const base = { edad: 60, peso: 80, tfg: 10, redflags: 0, lipInt: "moderada", lipEst: "atorvastatina" };
            const a = buildProtocolData("lipidos", Object.assign({}, base, { lipDial: true })), b = buildProtocolData("lipidos", base);
            return /No iniciar estatina en diálisis \(KDIGO 2013\); si ya la toma, continuar/.test(a.guide) && !/en diálisis/.test(b.guide) && LIP_DIALISIS.indexOf("No iniciar estatina en diálisis (KDIGO 2013)") === 0 &&
              !!$("lip-dial") && !!$("rx-lip-dial") && getRxCtx().lipDial === false;
          }],
          ["v1.6.1 Lípidos: avisos de rango sin recortar el valor (CT fuera de 130–320, HDL de 20–100, TAS de 90–180, TFG de 15–140)", () => {
            const r = lipAvisosRango;
            return r({ ct: 129, hdl: 50, tas: 120, tfg: 90 }).length === 1 && r({ ct: 321, hdl: 50, tas: 120, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 19, tas: 120, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 101, tas: 120, tfg: 90 }).length === 1 &&
              r({ ct: 200, hdl: 50, tas: 89, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 50, tas: 181, tfg: 90 }).length === 1 && r({ ct: 200, hdl: 50, tas: 120, tfg: 14 }).length === 1 && r({ ct: 200, hdl: 50, tas: 120, tfg: 141 }).length === 1 &&
              r({ ct: 130, hdl: 20, tas: 90, tfg: 15 }).length === 0 && r({ ct: 320, hdl: 100, tas: 180, tfg: 140 }).length === 0 && r({ ct: NaN, hdl: NaN, tas: NaN, tfg: NaN }).length === 0 &&
              /TAS 181 mmHg fuera de 90–180/.test(r({ tas: 181 })[0]) && computePrevent("M", 60, 340, 45, 120, 80, false, false, false, false) === null;
          }],
          ["v1.6.1 Lípidos: PREVENT no calcula con CT, HDL, TAS o TFG fuera de 130–320, 20–100, 90–180 y 15–140 (sí en los límites); nota POR PRECISAR de HFHe y de ECV > 75 años", () => {
            const f = (ct, hdl, tas, tfg) => computePrevent("M", 60, ct, hdl, tas, tfg, false, false, false, false);
            return f(129, 45, 120, 80) === null && f(321, 45, 120, 80) === null && f(200, 19, 120, 80) === null && f(200, 101, 120, 80) === null && f(200, 45, 89, 80) === null &&
              f(200, 45, 181, 80) === null && f(200, 45, 120, 14) === null && f(200, 45, 120, 141) === null && f(130, 45, 120, 80) !== null && f(320, 45, 180, 140) !== null && f(200, 100, 90, 15) !== null && f(200, 20, 120, 80) !== null &&
              preventFueraDeRango(340, 45, 120, 80) === "fuera del rango validado de PREVENT" && preventFueraDeRango(200, 45, 120, 80) === "" &&
              /HFHe/.test(LIP_HFHE) && /POR PRECISAR/.test(LIP_HFHE) && /individualizar \(POR PRECISAR en la guía 2026\)/.test(lipIndicacion({ ecv: true, edad: 80 }).txt);
          }],
          ["v1.6.1 Lípidos: metas con ECV y TFG < 60 (< 55), LDL ≥ 190 con DM, tabaquismo o CAC > 0 (< 70) y sin ellos (< 100), CAC 1–99 y < p75 (< 100) o ≥ p75 (< 70)", () => {
            const m = lipMeta2026, o = (v) => { const e = document.querySelector('#lip-cac option[value="' + v + '"]'); return e ? e.textContent : ""; };
            return m({ ecv: true, ldl: 100, tfg: 59 }).meta === 55 && m({ ecv: true, ldl: 100, tfg: 60 }).meta === 70 && m({ ecv: true, ldl: 100 }).meta === 70 && m({ ecv: true, ldl: 100, tfg: NaN }).meta === 70 &&
              m({ ldl: 190, dm: true, edad: 30 }).meta === 70 && m({ ldl: 200, fuma: true }).meta === 70 && m({ ldl: 200, cac: "1-99" }).meta === 70 && m({ ldl: 200, cac: "100-999" }).meta === 70 &&
              m({ ldl: 200 }).meta === 100 && m({ ldl: 200, cac: "0" }).meta === 100 && m({ ldl: 189 }) === null &&
              m({ cat: "intermedio", cac: "1-99" }).meta === 100 && m({ cat: "intermedio", cac: "1-99-p75" }).meta === 70 && m({ cat: "intermedio", cac: "1-99-p75" }).noHdl === 100 &&
              o("1-99") === "1–99 y < p75" && o("1-99-p75") === "1–99 y ≥ p75";
          }],
          ["v1.6.2 Lípidos: renal KDIGO 2013 (rosuvastatina > 10 mg y TFG < 60 ⛔; atorvastatina > 20 mg y TFG < 30 ⛔) y diálisis sin estatina automática", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r40 = w("rosuvastatina", 2, 50, 20), r20 = w("rosuvastatina", 1, 50, 20), r10 = w("rosuvastatina", 1, 50, 10), r20s = w("rosuvastatina", 1, 25, 20), a40 = w("atorvastatina", 1, 25, 40), a20 = w("atorvastatina", 1, 25, 20), a40n = w("atorvastatina", 1, 60, 40);
            const base = { edad: 60, peso: 80, tfg: 10, redflags: 0, lipInt: "moderada", lipEst: "atorvastatina" };
            const d = buildProtocolData("lipidos", Object.assign({}, base, { lipDial: true })), e = buildProtocolData("lipidos", Object.assign({}, base, { lipDial: true, lipEze: true }));
            const i1 = lipIndicacion({ edad: 60, ldl: 120, tfg: 20, dial: true }), i2 = lipIndicacion({ edad: 60, ldl: 120, tfg: 20 });
            return r40.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && !r40.some((x) => x.startsWith("⚠️")) &&
              r20.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && r10.length === 0 &&
              r20s.some((x) => x.startsWith("⛔")) &&
              a40.some((x) => x.startsWith("⛔") && /KDIGO 2013: 20 mg en ERC con TFG < 30 \(criterio del médico\)/.test(x)) && !a40.some((x) => x.startsWith("⚠️")) && a20.length === 0 && a40n.length === 0 &&
              d.items.length === 0 && /No iniciar estatina en diálisis \(KDIGO 2013\); si ya la toma, continuar y agregarla a mano/.test(d.guide) && !/Estatina de intensidad/.test(d.guide) &&
              e.items.length === 1 && e.items[0].key === "ezetimiba" && i2.nivel === "moderada" && i1.nivel !== "moderada" && i1.txt === LIP_DIALISIS;
          }],
          ["v1.6.2 Renal estatinas: rosuvastatina 20 mg con TFG 50 ⛔ y 10 mg sin ⛔; atorvastatina 40 mg con TFG 25 ⛔ y 20 mg sin ⛔; protocolo con rosuvastatina y TFG 45 nunca pasa de 10 mg", () => {
            const w = (key, cant, tfg, mgTab) => validateReceta([{ key, cant, freq: 24, dias: 30, nota: "", mgTab }], { tfg });
            const r20 = w("rosuvastatina", 1, 50, 20), r10 = w("rosuvastatina", 1, 50, 10), a40 = w("atorvastatina", 1, 25, 40), a20 = w("atorvastatina", 1, 25, 20);
            const p = buildProtocolData("lipidos", { edad: 55, peso: 80, tfg: 45, redflags: 0, lipInt: "alta", lipEst: "rosuvastatina" });
            return r20.some((x) => x.startsWith("⛔") && /KDIGO 2013: máximo 10 mg con TFG < 60/.test(x)) && !r10.some((x) => x.startsWith("⛔")) &&
              a40.some((x) => x.startsWith("⛔") && /KDIGO 2013: 20 mg en ERC con TFG < 30 \(criterio del médico\)/.test(x)) && !a20.some((x) => x.startsWith("⛔")) &&
              p.items[0].key === "rosuvastatina" && p.items[0].mgTab === 10 && validateReceta(p.items, { tfg: 45 }).length === 0;
          }],
          ["v1.6.2 DM2 adulto mayor: metas de ayuno ADA 2026 Tabla 13.1 (sano 80–130, complejo 90–150, muy complejo 100–180) sin POR PRECISAR en la glucosa de ayuno", () => {
            const s = dm2Meta(70, "sano"), c = dm2Meta(70, "complejo"), m = dm2Meta(80, "muy_complejo");
            return s.ayuno === "80–130 mg/dL" && c.ayuno === "90–150 mg/dL" && m.ayuno === "100–180 mg/dL" && [s, c, m].every((x) => !/ayuno/i.test(x.nota)) && dm2Meta(70, "").ayuno === null;
          }],
          ["v1.6.1 Lípidos: tile en Crónicos, panel #calc-lipidos, tile de Recetas y accesos «Lípidos» y «Estatinas» en el buscador", () => {
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return e.indexOf("lipidos") >= 0 && !!$("calc-lipidos") && !!document.querySelector('#rx-proto-grid .tile[data-proto="lipidos"]') && !!$("rx-extra-lipidos") &&
              JUMP_ITEMS.some((x) => /Lípidos/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Estatinas/.test(x.lbl));
          }],
          ["v1.6.3 Biblioteca CIE-10: catálogo >=13,000, siglas (HTA/DM2/apendicitis) y autocompletado conectado", () => {
            return !!window.RACIE10 && window.RACIE10.count() >= 13000 &&
              window.RACIE10.search("HTA", { limit: 3 })[0].c === "I10" &&
              window.RACIE10.search("DM2", { limit: 5 }).some((x) => x.c === "E11.9") &&
              window.RACIE10.search("apendicitis", { limit: 5 }).some((x) => x.c === "K35.8") &&
              $("ficha-dx").dataset.cie10Attached === "1" &&
              $("nota-dx").dataset.cie10Attached === "1" &&
              $("rx-receta-diag").dataset.cie10Attached === "1";
          }],
          ["v1.6.4 HTA seguimiento: etapas AHA/ACC 2025 y bordes (119/79 normal; 120–129/<80 elevada; 130/79 y 129/80 etapa 1; 140/89 y 139/90 etapa 2; ≥ 180/120 grave), Tabla 7 por fuente y NOM-030", () => {
            const c = (p, d, f) => htaClasificar(p, d, f).cat;
            return c(119, 79) === "normal" && c(120, 79) === "elevada" && c(129, 79) === "elevada" && c(130, 79) === "etapa1" && c(129, 80) === "etapa1" && c(139, 89) === "etapa1" &&
              c(140, 89) === "etapa2" && c(139, 90) === "etapa2" && c(179, 119) === "etapa2" && c(180, 100) === "grave" && c(130, 120) === "grave" &&
              c(136, 84, "ampa") === "etapa2" && c(134, 84, "ampa") === "etapa1" && c(125, 75, "h24") === "etapa1" && c(124, 74, "h24") === "elevada" && c(110, 65, "noche") === "etapa1" &&
              htaUmbral("ampa", "140/90").pas === 135 && htaUmbral("ampa", "140/90").pad === 85 && htaUmbral("noche", "130/80").pas === 110 && htaUmbral("noche", "130/80").pad === 65 && htaUmbral("h24", "130/80").pas === 125 &&
              htaClasificar(142, 92).nom === "HTA 1" && htaClasificar(150, 85).nom === "HTA sistólica aislada" && htaClasificar(125, 70).etiqueta === "PA elevada" && HTA_ETIQ.etapa2 === "Etapa 2";
          }],
          ["v1.6.4 HTA seguimiento: tomas en casa (ignora renglones inválidos), promedio 131.5/82.5, AMPA decide sobre consultorio y sin tomas decide el consultorio", () => {
            const t = htaParseTomas("135/85\nx\n128/80\n300/90\n120/130"), p = htaPromedio(t);
            const doce = htaPromedio(htaParseTomas(new Array(12).fill("130/80").join("\n")));
            const e1 = htaEfectiva({ pas: 150, pad: 95, tomas: t, fuente: "ampa" }), e2 = htaEfectiva({ pas: 150, pad: 95, tomas: [], fuente: "ampa" });
            return t.length === 2 && p.n === 2 && p.pas === 131.5 && p.pad === 82.5 && !p.suficiente && doce.suficiente && htaPromedio([]).n === 0 &&
              e1.fuente === "ampa" && e1.pas === 131.5 && e2.fuente === "ofic" && e2.pas === 150 && htaEfectiva({}) === null;
          }],
          ["v1.6.4 HTA seguimiento: meta < 130/80 alentando PAS < 120; con «frágil» o ≥ 85 años queda individualizada (tan baja como se tolere)", () => {
            const a = htaMeta({}), b = htaMeta({ fragil: true }), c = htaMeta({ edad: 85 }), d = htaMeta({ edad: 84 });
            return !a.individualizada && a.pas === 130 && a.pad === 80 && a.alentada === 120 && /< 130\/80/.test(a.txt) && /alentando PAS < 120/.test(a.txt) &&
              b.individualizada && b.pas === null && /tan baja como se tolere/.test(b.txt) && c.individualizada && !d.individualizada;
          }],
          ["v1.6.4 HTA seguimiento: etapa 1 sin ECV, DM ni ERC decide por PREVENT ECV total (7.4 % no, 7.5 % sí, vacío pendiente); con DM o etapa 2 sí sin PREVENT", () => {
            const b = { pas: 134, pad: 84 };
            return htaIndicaFarmaco(Object.assign({ prevent: 7.4 }, b)).si === false && /3–6 meses/.test(htaIndicaFarmaco(Object.assign({ prevent: 7.4 }, b)).motivo) &&
              htaIndicaFarmaco(Object.assign({ prevent: 7.5 }, b)).si === true && htaIndicaFarmaco(b).si === null && htaIndicaFarmaco(Object.assign({ dm: true }, b)).si === true &&
              htaIndicaFarmaco({ pas: 142, pad: 92 }).si === true && htaIndicaFarmaco({ pas: 126, pad: 76 }).si === false && htaEscalon(Object.assign({ prevent: 7.4 }, b)).accion === "estilo" &&
              htaEscalon(Object.assign({ prevent: 7.5 }, b)).accion === "iniciar_mono" && htaEscalon(b).accion === "pendiente_prevent";
          }],
          ["v1.6.4 HTA seguimiento: escalones (sin fármaco → combinación; retención → clortalidona; titular; agregar; 3 clases confirmadas → espironolactona 25 mg; TFG 44 o K 4.6 → referir)", () => {
            const tomas = htaParseTomas("150/95\n148/94"), tres = { losa: 100, amlo: 10, ctd: 25 };
            const a = htaEscalon({ pas: 152, pad: 96 }), b = htaEscalon({ pas: 152, pad: 96, retencion: true }), c = htaEscalon({ pas: 138, pad: 84, farm: { losa: 50 } }), d = htaEscalon({ pas: 150, pad: 92, farm: { losa: 100, amlo: 10 } });
            const r = (x) => htaEscalon(Object.assign({ pas: 150, pad: 95, tomas, adher: true, tfg: 60, k: 4.2, farm: tres }, x));
            return a.accion === "iniciar_combo" && a.items.length === 2 && a.items[0].key === "losartan" && a.items[0].mgDia === 50 && a.items[1].key === "amlodipino" &&
              b.items[1].key === "clortalidona" && b.items[1].mgDia === 12.5 && htaEscalon({ pas: 152, pad: 96, fragil: true }).accion === "iniciar_mono" &&
              c.accion === "titular" && c.items[0].key === "losartan" && c.items[0].mgDia === 100 && d.accion === "agregar" && d.items[0].key === "clortalidona" &&
              r({}).accion === "resistente" && r({}).items[0].key === "espironolactona" && r({}).items[0].mgDia === 25 && htaResistente({ pas: 150, pad: 95, tomas, adher: true, farm: tres }).confirmada &&
              r({ tfg: 44 }).accion === "referir" && r({ tfg: 45 }).accion === "resistente" && r({ k: 4.6 }).accion === "referir" && r({ k: 4.5 }).accion === "resistente" &&
              r({ adher: false }).accion === "resistente_aparente" && r({ tomas: [] }).accion === "resistente_aparente" &&
              r({ farm: Object.assign({ espi: 25 }, tres) }).accion === "titular" && r({ farm: Object.assign({ espi: 50 }, tres) }).accion === "referir" &&
              htaEscalon({ pas: 118, pad: 74, farm: { losa: 50 } }).accion === "mantener" && htaEscalon({ pas: 152, pad: 96, embarazo: true }).accion === "embarazo" &&
              htaEscalon({ pas: 150, pad: 92, farm: { enal: 20, losa: 50 } }).accion === "quitar_duplicado";
          }],
          ["v1.6.4 HTA seguimiento: alertas (K > 5.5 con ARA2, embarazo con IECA ⛔, caída de TFG > 30 % ⛔ y ≤ 30 % informativa, tos con IECA, IECA + ARA2, HTA resistente con aldosterona) y laboratorio a 2–4 semanas", () => {
            const al = (x) => htaAlertas(Object.assign({ pas: 150, pad: 92 }, x)), has = (x, n, re) => al(x).some((a) => a.nivel === n && re.test(a.txt));
            const lab = htaLabs({ pas: 152, pad: 96 }), labE = htaLabs({ pas: 150, pad: 95, tomas: htaParseTomas("150/95\n148/94"), adher: true, tfg: 60, k: 4.2, farm: { losa: 100, amlo: 10, ctd: 25 } });
            return has({ k: 5.7, farm: { losa: 50 } }, "danger", /K 5\.7/) && !has({ k: 5.7 }, "danger", /K 5\.7/) && has({ k: 5.3, farm: { losa: 50 } }, "warn", /vigilar/) &&
              has({ embarazo: true, farm: { enal: 10 } }, "danger", /Embarazo con IECA/) && has({ tfg0: 80, tfg: 52, farm: { enal: 10 } }, "danger", /35 %/) &&
              has({ tfg0: 80, tfg: 64, farm: { losa: 50 } }, "ok", /20 %/) && has({ tos: true, farm: { enal: 10 } }, "warn", /Tos con IECA/) && has({ farm: { enal: 10, losa: 50 } }, "danger", /IECA \+ ARA2/) &&
              has({ pas: 190, pad: 125 }, "warn", /Crisis/) && labE.some((l) => /aldosterona/i.test(l.estudio)) && htaAlertas({ pas: 150, pad: 95, tomas: htaParseTomas("150/95\n148/94"), adher: true, tfg: 60, k: 4.2, farm: { losa: 100, amlo: 10, ctd: 25 } }).some((a) => /aldosteronismo/.test(a.txt)) &&
              lab.some((l) => l.estudio === "K, Na y creatinina/TFG" && /2–4 semanas/.test(l.cuando)) && lab.some((l) => /UACR/.test(l.estudio)) && htaReferir({ pas: 150, pad: 92, edad: 35 }).si;
          }],
          ["v1.6.4 HTA seguimiento: recetas de enalapril, clortalidona, HCTZ y espironolactona (½ tableta, tope, TFG < 45 ⛔, IECA + ARA2 ⛔, embarazo ⛔) y borrador al Recetario con catId", () => {
            const mk = (key, cant, freq, extra) => Object.assign({ key, cant, freq: freq || 24, dias: 30, nota: "" }, extra || {});
            const f1 = formatRxItem(mk("clortalidona", 0.5)), f2 = formatRxItem(mk("enalapril", 0.5, 24, { mgTab: 5 })), e40 = htaRxItem("enalapril", 40), c125 = htaRxItem("clortalidona", 12.5), e25 = htaRxItem("espironolactona", 25);
            const w = (items, ctx) => validateReceta(items, ctx || { tfg: 90 });
            const bor = raBuildBorrador({ ficha: null, items: [c125, htaRxItem("enalapril", 10)], ctx: { tfg: 90, edad: 55, peso: 80, alergiaBL: false, embarazo: false, hepato: false }, proto: "htaseg", blocked: false });
            return /Tomar ½ tableta \(12\.5 mg\)/.test(f1.line) && /Surtir: 15 tabletas/.test(f1.total) && /½ tableta \(2\.5 mg\)/.test(f2.line) && e40.freq === 12 && e40.mgTab === 20 && htaMgDia(e40) === 40 && c125.cant === 0.5 &&
              w([e25]).length === 0 && w([e25], { tfg: 40 }).some((x) => /RENAL.*45/.test(x)) && w([mk("clortalidona", 2)]).some((x) => /excede el máximo/.test(x)) &&
              w([mk("enalapril", 1, 24, { mgTab: 5 }), mk("losartan", 1)]).some((x) => /IECA \+ ARA2/.test(x)) && w([mk("enalapril", 1, 24, { mgTab: 5 })], { embarazo: true, tfg: 90 }).some((x) => /EMBARAZO/.test(x)) &&
              w([mk("clortalidona", 1), mk("hidroclorotiazida", 1)]).some((x) => /tiazida/.test(x)) && w([mk("clortalidona", 1)], { tfg: 25 }).some((x) => /menor eficacia/.test(x)) &&
              !!bor && bor.items[0].catId === "clortalidona" && bor.items[1].catId === "enalapril" && /½ tableta \(12\.5 mg\)/.test(bor.items[0].dosis) && bor.items[0].cant === 15;
          }],
          ["v1.6.4 HTA seguimiento: tile y panel en Crónicos, #hta-ref con AHA/ACC 2025 (Hypertension 2025;82:e212), IMSS-076-21 y NOM-030, protocolo de Recetas «htaseg» (embarazo quita IECA/ARA2) sin regresión del protocolo «hta», y la nota sale solo con números", () => {
            const e = Array.from(document.querySelectorAll("#cron-subnav .tile[data-calc]")).map((x) => x.dataset.calc), r = $("hta-ref").textContent;
            const base = { edad: 55, peso: 80, tfg: 90, redflags: 0 }, a = buildProtocolData("htaseg", Object.assign({}, base, { htaEsq: "losa_amlo" })), z = buildProtocolData("htaseg", Object.assign({}, base, { htaEsq: "losa_amlo", embarazo: true })), h = buildProtocolData("hta", base);
            const ctx = { pas: 148, pad: 92, tomas: htaParseTomas("141/88\n140/88"), fuente: "ampa", tfg: 72, k: 4.6, farm: { losa: 50 } }, nota = htaNota(htaEvaluar(ctx), ctx);
            return e.length === 3 && e[2] === "htaseg" && !!$("calc-htaseg") && !!$("rx-extra-htaseg") && !!document.querySelector('#rx-proto-grid .tile[data-proto="htaseg"]') && /IMSS-076-21/.test($("htaseg-ref").textContent) &&
              /AHA\/ACC 2025 \(Jones DW, Hypertension 2025;82:e212\)/.test(r) && /ESC 2024/.test(r) && /GPC IMSS-076-21/.test(r) && /NOM-030-SSA2-2009/.test(r) && JUMP_ITEMS.some((x) => /Hipertensión \(seguimiento\)/.test(x.lbl)) &&
              a.items.length === 2 && a.items[0].key === "losartan" && a.items[1].key === "amlodipino" && /Nunca|K, Na y creatinina/.test(a.guide) && z.items.length === 1 && z.items[0].key === "labetalol" && /Embarazo/.test(z.guide) &&
              h.items.length === 1 && h.items[0].key === "losartan" && h.items[0].cant === 1 && h.items[0].freq === 24 && h.items[0].dias === 30 &&
              /Meta < 130\/80/.test(nota) && /AMPA 140\.5\/88/.test(nota) && /K 4\.6/.test(nota) && !/curp|nacimiento|nombre|paciente/i.test(nota);
          }],
          ["v1.6.9 Alta rápida: esenciales a la vista (nombre, edad, sexo M/F, peso, cama, dx, alergias), «Más datos» plegable con fnac/talla/Cr/hepatopatía/gastritis (embarazo visible con sexo F y alergia a betalactámicos siempre a la vista), teclado numérico, «Guardar e ir a la nota» y en la HC «Ir a la nota» con las acciones al final", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl", "ficha-embarazo"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-talla", "ficha-cr", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value, prevEmb = $("ficha-embarazo").value; $("ficha-embarazo").value = "no"; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const embM = $("ficha-emb-wrap").classList.contains("hidden"); fichaSexoSet("F"); const embF = !$("ficha-emb-wrap").classList.contains("hidden");
            const segOk = embM && embF && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; $("ficha-embarazo").value = prevEmb; fichaSexoSync();
            const hcForm = $("hc-form"), acc = document.querySelector("#modal-hc .hc-actions");
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && !!$("btn-hc-nota") && !!(hcForm.compareDocumentPosition(acc) & Node.DOCUMENT_POSITION_FOLLOWING) &&
              $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.6.12/v1.28 Plantillas: carga 222 plantillas en 15 especialidades (194 adulto + 28 pediatría), #mg-tpl-esp con 16 opciones (Derma 15, TyO 13) y entradas en JUMP_ITEMS", () => {
            const sel = $("mg-tpl-esp");
            if (!sel || sel.options.length !== 16 || MG_TPL_ESPS.length !== 15 || MG_TPL_ADULTO.length !== 194 || MG_TPL_PED.length !== 28) return false;
            sel.value = "derma"; mgRenderPlantillas();
            const dermaN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "tyo"; mgRenderPlantillas();
            const tyoN = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length;
            sel.value = "todas"; mgRenderPlantillas();
            return dermaN === 15 && tyoN === 13 && JUMP_ITEMS.some((x) => /Acné leve a moderado/i.test(x.lbl));
          }],
          ["v1.6.12 Plantillas: derma_acne y psiq_tag (clonazepam solo opcional -> Grupo II hoja aparte) y borrador al Recetario válido con catId", () => {
            const prevState = { items: rxState.items.slice(), diag: rxState.diag, indic: rxState.indic, edited: rxState.edited, blocked: rxState.blocked, proto: activeProto };
            const prevTitle = $("rx-active-title").textContent, prevOut = $("rx-output").textContent;
            const acne = MG_TPL_ADULTO.find((t) => t.id === "derma_acne");
            const tag = MG_TPL_ADULTO.find((t) => t.id === "psiq_tag");
            const ok1 = mgApplyTemplate(acne, {});
            const bor1 = raBuildBorrador();
            const ok2 = mgApplyTemplate(tag, {});
            const sinClona = rxState.items.length === 1 && rxState.items[0].catId === "escitalopram";
            const ok3 = mgApplyTemplate(tag, { opcIdx: [0] });
            const conClona = rxState.items.length === 2 && rxState.items[1].catId === "clonazepam";
            const txtClona = buildRecetaText();
            const bor3 = raBuildBorrador();
            rxState.items = prevState.items; rxState.diag = prevState.diag; rxState.indic = prevState.indic; rxState.edited = prevState.edited; rxState.blocked = prevState.blocked; activeProto = prevState.proto;
            $("rx-active-title").textContent = prevTitle; $("rx-output").textContent = prevOut; renderReceta();
            return ok1 && ok2 && ok3 && sinClona && conClona &&
              !!bor1 && bor1.items[0].catId === "peroxido_benzoilo" && bor1.items[0].cant >= 1 &&
              /RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO \(Grupo II\)/.test(txtClona) && /art\. 245-III\/251/.test(txtClona) &&
              !!bor3 && bor3.items[1].catId === "clonazepam" && bor3.items[1].grupoOrigen === "II";
          }],
          ["v1.6.12 Plantillas pediátricas: bloqueo <1 mes y edad mínima, ped_oma (10 kg 10 d vs 60 kg tope 2,000 mg), ped_fiebre (<10 kg gotas, <6 m sin ibuprofeno) y ped_asma tope GINA", () => {
            const O = MG_TPL_PED.find((t) => t.id === "ped_oma");
            const F = MG_TPL_PED.find((t) => t.id === "ped_fiebre");
            const A = MG_TPL_PED.find((t) => t.id === "ped_asma");
            if (mgPedMaterializar(O, 10, 0) !== null || mgPedMaterializar(O, 10, 5) !== null || mgPedMaterializar(F, 6, 2) !== null) return false;
            const o10 = mgPedMaterializar(O, 10, 12), o60 = mgPedMaterializar(O, 60, 36);
            const f5 = mgPedMaterializar(F, 8, 5), f12 = mgPedMaterializar(F, 12, 24);
            const a1 = mgPedMaterializar(A, 30, 18).items.find((i) => i.catId === "prednisolona").mgToma;
            const a2 = mgPedMaterializar(A, 50, 120).items.find((i) => i.catId === "prednisolona").mgToma;
            return o10.items[0].dias === 10 && o60.items[0].dias === 7 && o60.items[0].mgToma === 2000 &&
              /gotas/.test(f5.items[0].pres) && f5.items.length === 1 && /jarabe/.test(f12.items[0].pres) && f12.items.length === 2 &&
              a1 <= 20 && a1 > 19 && a2 <= 40 && a2 > 39;
          }],
          ["v1.6.12 Plantillas seguridad: alergia betalactámico (⛔), AINE + TFG < 60 (⚠️), doxiciclina en embarazo (⛔), exceso de tope (⛔) y tramadol Grupo II en hoja aparte", () => {
            const wBl = validateReceta([{ tplItem: true, catId: "amoxicilina", gen: "Amoxicilina", mgToma: 500, freq: 12, dias: 10, cant: 20 }], { alergiaBL: true, tfg: 90 });
            const wAine = validateReceta([{ tplItem: true, catId: "ibuprofeno", gen: "Ibuprofeno", mgToma: 400, freq: 8, dias: 3, cant: 9 }], { tfg: 45 });
            const wEmb = validateReceta([{ tplItem: true, catId: "doxiciclina", gen: "Doxiciclina", mgToma: 100, freq: 12, dias: 7, cant: 14 }], { embarazo: true, tfg: 90 });
            const wMax = validateReceta([{ tplItem: true, catId: "paracetamol", gen: "Paracetamol", mgToma: 1000, freq: 4, dias: 3, cant: 18 }], { tfg: 90 });
            const prevItems = rxState.items.slice();
            rxState.items = [{ tplItem: true, catId: "tramadol", gen: "Tramadol", pres: "cápsulas 50 mg", via: "oral", dosis: "1 cápsula (50 mg)", mgToma: 50, freq: 8, dias: 3, cant: 9, unidad: "cápsulas", nota: "" }];
            const txtTram = buildRecetaText();
            rxState.items = prevItems;
            return wBl.some((w) => w.startsWith("⛔ ALERGIA")) && wAine.some((w) => w.startsWith("⚠️") && /riesgo renal/.test(w)) &&
              wEmb.some((w) => w.startsWith("⛔ EMBARAZO")) && wMax.some((w) => w.startsWith("⛔") && /excede el máximo/.test(w)) &&
              /RECETA INDIVIDUAL — MEDICAMENTO CONTROLADO \(Grupo II\)/.test(txtTram);
          }],
          ["v1.7 Salud mental UI: #sm-subnav con 5 instrumentos, paneles activos y búsqueda rápida", () => {
            const tiles = Array.from(document.querySelectorAll("#sm-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            return tiles.join(",") === "phq9,gad7,cssrs,auditc,ftnd" &&
              tiles.every((k) => !!$("calc-" + k)) &&
              JUMP_ITEMS.some((x) => /PHQ-9/.test(x.lbl)) &&
              JUMP_ITEMS.some((x) => /C-SSRS/.test(x.lbl));
          }],
          ["v1.7 Salud mental PHQ-9: vacío, cortes 0/9/10/20/27 y candado ítem 9 > 0 aunque total sea 1", () => {
            const vacio = evalPhq9(["", "", "", "", "", "", "", "", ""]);
            const min = evalPhq9([0,0,0,0,0,0,0,0,0]);
            const mod = evalPhq9([2,2,2,2,2,0,0,0,0]);
            const grv = evalPhq9([3,3,3,3,3,3,3,3,3]);
            const soloItem9 = evalPhq9([0,0,0,0,0,0,0,0,1]);
            const incItem9 = evalPhq9(["","","","","","","","",1]);
            return !vacio.completo && min.total === 0 && min.severidad === "Mínimo" &&
              mod.total === 10 && mod.tamizajePositivo === true && mod.severidad === "Moderado" &&
              grv.total === 27 && grv.severidad === "Grave" &&
              soloItem9.total === 1 && soloItem9.alertaSuicida === true &&
              !incItem9.completo && incItem9.alertaSuicida === true;
          }],
          ["v1.7 Salud mental GAD-7: vacío, límites 0/4/5/10/15/21", () => {
            const v = evalGad7(["","","","","","",""]);
            const a = evalGad7([0,0,0,0,0,0,0]);
            const b = evalGad7([1,1,1,1,0,0,0]);
            const c = evalGad7([2,2,2,2,2,0,0]);
            const d = evalGad7([3,3,3,3,3,0,0]);
            const e = evalGad7([3,3,3,3,3,3,3]);
            return !v.completo && a.severidad === "Mínimo" && b.total === 4 && b.severidad === "Mínimo" &&
              c.total === 10 && c.severidad === "Moderado" && c.tamizajePositivo &&
              d.total === 15 && d.severidad === "Grave" && e.total === 21;
          }],
          ["v1.7 Salud mental C-SSRS: bajo, moderado, alto urgente y candado anti-minimización en incompleto", () => {
            const inc = evalCssrs(["no", "no", "", "", "", ""], "");
            const bajo = evalCssrs(["si", "no", "no", "no", "no", "no"], "");
            const mod = evalCssrs(["si", "si", "si", "no", "no", "no"], "");
            const altoPlan = evalCssrs(["si", "si", "no", "no", "si", "no"], "");
            const altoRec = evalCssrs(["no", "no", "no", "no", "no", "si"], "si");
            return !inc.completo && inc.riesgo === "Evaluación incompleta" && /NO descarta riesgo suicida/.test(inc.conducta) &&
              inc.itemsTxt.some((x) => /\[No evaluado\]/.test(x)) && !/sin riesgo suicida/i.test(JSON.stringify(inc)) &&
              bajo.riesgo === "Bajo" && mod.riesgo === "Moderado" &&
              /Alto/.test(altoPlan.riesgo) && /CANDADO ROJO/.test(altoPlan.conducta) && /Alto/.test(altoRec.riesgo);
          }],
          ["v1.7 Salud mental AUDIT-C: umbrales M ≥ 4 y F ≥ 3, vacío y candado rojo en embarazo", () => {
            const v = evalAuditC(["", "", ""], "F", false);
            const fPos = evalAuditC([1, 1, 1], "F", false);
            const mNeg = evalAuditC([1, 1, 1], "M", false);
            const mPos = evalAuditC([2, 1, 1], "M", false);
            const emb = evalAuditC([1, 0, 0], "F", true);
            return !v.completo && fPos.total === 3 && fPos.positivo === true &&
              mNeg.total === 3 && mNeg.positivo === false && mPos.total === 4 && mPos.positivo === true &&
              emb.alertaEmbarazo === true && emb.nivel === "danger" && /abstinencia total/i.test(emb.conducta);
          }],
          ["v1.7 Salud mental Fagerström + 5A: límites 0/2/3/5/6/8/10, 5A y fármacos POR PRECISAR", () => {
            const v = evalFagerstrom(["","","","","",""]);
            const mb = evalFagerstrom([0,0,0,0,0,0]);
            const b = evalFagerstrom([1,1,1,0,0,0]);
            const m = evalFagerstrom([2,1,1,1,0,0]);
            const a = evalFagerstrom([3,1,1,1,0,0]);
            const ma = evalFagerstrom([3,1,1,3,1,1]);
            return !v.completo && mb.total === 0 && mb.categoria === "Muy baja" &&
              b.total === 3 && b.categoria === "Baja" && m.total === 5 && m.categoria === "Media" &&
              a.total === 6 && a.categoria === "Alta" && ma.total === 10 && ma.categoria === "Muy alta" &&
              /Averiguar/.test(ma.consejeria5A) && /POR PRECISAR/.test(ma.farmacoNota);
          }],
          ["v1.8 Prevención UI: #prev-subnav con 3 módulos, #cron-subnav (3) y #sm-subnav (5) intactos, y búsqueda rápida", () => {
            const prev = Array.from(document.querySelectorAll("#prev-subnav .tile[data-calc]")).map((x) => x.dataset.calc);
            const cron = document.querySelectorAll("#cron-subnav .tile[data-calc]").length;
            const sm = document.querySelectorAll("#sm-subnav .tile[data-calc]").length;
            return prev.join(",") === "tamizaje,vacunas,planfam" &&
              prev.every((k) => !!$("calc-" + k)) && cron === 3 && sm === 5 &&
              JUMP_ITEMS.some((x) => /NOM-041/.test(x.lbl)) && JUMP_ITEMS.some((x) => /OMS MEC/.test(x.lbl));
          }],
          ["v1.8 Prevención Tamizajes: vacío, mujer 45a (NOM-041 + NOM-014 + colon), hombre 60a (próstata + colon) y LDCT ≥ 20 pq-año", () => {
            const v = evalTamizajeAdulto({ edad: "", sexo: "F" });
            const f45 = evalTamizajeAdulto({ edad: 45, sexo: "F", tabaquismoPq: 0 });
            const m60 = evalTamizajeAdulto({ edad: 60, sexo: "M", tabaquismoPq: 25 });
            const ft = f45.items.map((x) => x.tema + " " + x.detalle).join(" | ");
            const mt = m60.items.map((x) => x.tema + " " + x.detalle).join(" | ");
            return !v.completo && /NOM-041/.test(ft) && /NOM-014/.test(ft) && /colorrectal/i.test(ft) && !/próstata/i.test(ft) &&
              /próstata/i.test(mt) && /colorrectal/i.test(mt) && /TC de tórax dosis baja/.test(mt) && !/NOM-041/.test(mt);
          }],
          ["v1.8 Prevención Vacunación adulto: embarazo bloquea vacunas vivas + indica Tdpa; ≥ 60 años incluye neumococo, influenza y RZV POR PRECISAR", () => {
            const vacio = evalVacunasAdulto({ edad: "", embarazo: false });
            const emb = evalVacunasAdulto({ edad: 28, sexo: "F", embarazo: true });
            const am = evalVacunasAdulto({ edad: 65, sexo: "M", cronico: true });
            const inm = evalVacunasAdulto({ edad: 32, inmuno: true });
            return !vacio.completo && emb.contraindicadas.some((x) => /CONTRAINDICADAS.*vivas/.test(x)) &&
              emb.vacunas.some((x) => /Tdpa/.test(x)) &&
              am.vacunas.some((x) => /Neumococo/.test(x)) && am.vacunas.some((x) => /RZV.*POR PRECISAR/.test(x)) &&
              inm.contraindicadas.some((x) => /SRP/.test(x));
          }],
          ["v1.8 Prevención Planificación familiar OMS MEC: migraña con aura (comb Cat. 4 / DIU 1–2), Ca mama, EPI y embarazo Cat. 4", () => {
            const aura = evalPlanFam({ migranaAura: true });
            const ca = evalPlanFam({ caMama: true });
            const epi = evalPlanFam({ epi: true });
            const emb = evalPlanFam({ emb: true });
            return aura.combinados.cat === 4 && aura.diuCu.cat === 1 && aura.progestina.cat <= 2 &&
              ca.combinados.cat === 4 && ca.progestina.cat === 4 && ca.diuCu.cat === 1 &&
              epi.diuCu.cat === 4 && emb.globalBloqueo === true && emb.combinados.cat === 4;
          }],
          ["v1.8 Prevención Nota clínica: UI de tamizaje, vacunas y planfam genera resúmenes limpios y agrega a nota sin error", () => {
            const pEdad = $("tam-edad").value, pSexo = $("tam-sexo").value, pVacE = $("vac-edad").value, pAura = $("pf-migrana-aura").checked, pNota = $("nota-input").value;
            try {
              $("tam-edad").value = "45"; $("tam-sexo").value = "F"; calcTamizaje();
              $("vac-edad").value = "65"; calcVacunas();
              $("pf-migrana-aura").checked = true; calcPlanFam();
              $("nota-input").value = ""; $("btn-planfam-note").click();
              return /NOM-041/.test(calcSummaries.tamizaje) && /Neumococo/.test(calcSummaries.vacunas) &&
                /OMS MEC/.test(calcSummaries.planfam) && /OMS MEC/.test($("nota-input").value);
            } finally {
              $("tam-edad").value = pEdad; $("tam-sexo").value = pSexo; calcTamizaje();
              $("vac-edad").value = pVacE; calcVacunas();
              $("pf-migrana-aura").checked = pAura; calcPlanFam();
              $("nota-input").value = pNota;
            }
          }],
          ["v1.9 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.9 Study Link 1.0: catálogo MG (8 temas) y sugerencia contextual para hipertensión arterial", () => {
            const topics = window.RAStudyLink.getTopics("mg");
            const m = window.RAStudyLink.matchContext("mg", "Hipertensión arterial crónica");
            return topics.length === 8 && !!m && m.slug === "hipertension-arterial-primer-contacto" && window.RAStudyLink.buildHref("mg", m.slug) === "../study/#mod=mg&tema=hipertension-arterial-primer-contacto";
          }],
          ["v1.9 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=mg&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.10 Materno-infantil: subnav #matinf-subnav con 2 tarjetas (Control prenatal y Niño sano) y entradas en JUMP_ITEMS", () => {
            const b = [...document.querySelectorAll("#matinf-subnav button")].map((x) => x.dataset.calc);
            return b.length === 2 && b[0] === "prenatal" && b[1] === "ninosano" && !!$("calc-prenatal") && !!$("calc-ninosano") && JUMP_ITEMS.some((x) => /Control prenatal/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Niño sano/.test(x.lbl));
          }],
          ["v1.10 Control prenatal NOM-007: AAS 150 mg/noche 12–36 SDG, Rh negativo anti-D 28–32 SDG y ventana CTOG 24–28 SDG", () => {
            const r = evalPrenatal({ sdg: 25, tas: 115, tad: 72, rhNeg: true, coombsPos: false, aasRiesgo: true, tamizGlc: "pendiente" });
            const txt = r.conducta.concat(r.estudios).join(" ");
            return r.completo && r.trimestre === 2 && /150 mg/.test(txt) && /anti-D/.test(txt) && /CTOG 75 g/.test(txt);
          }],
          ["v1.10 Control prenatal candados: TA ≥ 160/110 activa urgencia obstétrica y Coombs positivo bloquea anti-D", () => {
            const r = evalPrenatal({ sdg: 32, tas: 164, tad: 112, rhNeg: true, coombsPos: true, alarmaHt: true });
            const txt = r.alarmas.join(" ");
            return r.urgent && r.nivel === "danger" && /160\/110/.test(txt) && /NO administrar inmunoglobulina anti-D/.test(txt);
          }],
          ["v1.10 Niño sano NOM-031 / CENSIA: lactante 2 meses recibe Hexavalente + Rotavirus (< 15 sem) + Neumococo y < 6 m exige LME", () => {
            const r = evalNinoSano({ meses: 2, alim: "lme", bcgOk: true });
            const v = r.vacunas.join(" ");
            return r.completo && r.nivel === "ok" && /Hexavalente/.test(v) && /Rotavirus/.test(v) && /15 semanas/.test(v) && /LME/.test(r.alimentacion);
          }],
          ["v1.10 Niño sano candado botulismo: miel en lactante < 12 meses activa alerta roja inmediata", () => {
            const r = evalNinoSano({ meses: 8, miel: true, alim: "complementaria" });
            return r.completo && r.nivel === "danger" && r.alarmas.some((a) => /botulismo infantil/.test(a));
          }],
          ["v1.11 Documentos clínicos: subnav #docs-subnav, panel #calc-docclin y entrada en JUMP_ITEMS", () => {
            const b = [...document.querySelectorAll("#docs-subnav button")].map((x) => x.dataset.calc);
            return b.length === 1 && b[0] === "docclin" && !!$("calc-docclin") && !!$("btn-doc-print") && JUMP_ITEMS.some((x) => /Documentos clínicos/.test(x.lbl));
          }],
          ["v1.11 Certificado médico candado legal: bloquea si falta exploración física confirmada y emite tras confirmar", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567", unidad: "CS Centro" };
            const bloq = buildDocClinico({ tipo: "certificado", paciente: "Juan Pérez", diag: "Sano" }, med);
            const ok = buildDocClinico({ tipo: "certificado", paciente: "Juan Pérez", diag: "Sano", exploracion: "TA 118/76 mmHg, FC 72 lpm", exploracionConfirmada: true }, med);
            return bloq.bloqueado && bloq.urgenteBlock && !ok.bloqueado && /CERTIFICADO MÉDICO/.test(ok.texto) && /1234567/.test(ok.texto);
          }],
          ["v1.11 Propuesta de incapacidad: incluye cláusula legal IMSS/ISSSTE explícita", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567" };
            const r = buildDocClinico({ tipo: "incapacidad", paciente: "Ana López", diag: "Lumbalgia aguda (M54.5)", dias: 3, inicio: "2026-12-08", justificacion: "Dolor mecánico agudo" }, med);
            return !r.bloqueado && /NO sustituye/.test(r.texto) && /IMSS, ISSSTE/.test(r.texto) && /3 días/.test(r.texto);
          }],
          ["v1.11 Hoja de referencia NOM-004 §9: incluye unidad envía, receptora, resumen clínico y contrarreferencia", () => {
            const med = { nombre: "Dra. Demo", cedula: "1234567", unidad: "CS 1" };
            const r = buildDocClinico({ tipo: "referencia", paciente: "Carlos Ruiz", diag: "Angina inestable", unidadEnvia: "CS 1", unidadRecibe: "Hospital General · Urgencias", motivo: "Dolor torácico típico", hallazgos: "TA 150/90 mmHg" }, med);
            return !r.bloqueado && /Establecimiento que envía: CS 1/.test(r.texto) && /Establecimiento receptor y servicio: Hospital General/.test(r.texto) && /CONTRARREFERENCIA/.test(r.texto);
          }],
          ["v1.12 Protocolos ambulatorios: subnav #amb-subnav con 3 tarjetas y entradas en JUMP_ITEMS", () => {
            const b = [...document.querySelectorAll("#amb-subnav button")].map((x) => x.dataset.calc);
            return b.length === 3 && b[0] === "obesidad" && b[1] === "amcaidas" && b[2] === "respamb" && !!$("calc-obesidad") && !!$("calc-amcaidas") && !!$("calc-respamb") && JUMP_ITEMS.some((x) => /Obesidad/.test(x.lbl)) && JUMP_ITEMS.some((x) => /STEADI/.test(x.lbl)) && JUMP_ITEMS.some((x) => /Respiratorio ambulatorio/.test(x.lbl));
          }],
          ["v1.12 Obesidad NOM-008: estatura baja (< 1.50 m M) clasifica IMC 26.5 como obesidad y detecta cintura ≥ 80 cm", () => {
            const r = evalObesidad({ pesoKg: 58, tallaCm: 148, sexo: "F", cinturaCm: 84, hta: true });
            return r.completo && r.estaturaBaja && r.cinturaRiesgo && /Obesidad/.test(r.clasificacion) && /POR PRECISAR/.test(r.metas.join(" "));
          }],
          ["v1.12 Adulto mayor STEADI + Beers 2023: ≥ 2 caídas y metocarbamol/BZD activan evaluación y alerta Beers", () => {
            const r = evalAdultoMayor({ edad: 74, caidas: 2, medsNum: 6, benzo: true });
            const txt = r.acciones.join(" ");
            return r.completo && /Alto/.test(r.riesgoCaidas) && r.polifarmacia && /Beers 2023/.test(txt) && /TUG/.test(txt);
          }],
          ["v1.12 Adulto mayor interacciones críticas: nitrato+PDE5, doble anticoagulación y Triple Whammy disparan ⛔", () => {
            const r = evalAdultoMayor({ edad: 70, medsNum: 5, triple: true, nitratoPde5: true, dobleAco: true });
            const txt = r.alertasRojas.join(" ");
            return r.completo && r.nivel === "danger" && r.alertasRojas.length === 3 && /PDE5/.test(txt) && /TRIPLE WHAMMY/.test(txt) && /DOBLE ANTICOAGULACIÓN/.test(txt);
          }],
          ["v1.12 Respiratorio ambulatorio: candado SpO2 < 92 % (EPOC < 88 %) y FR ≥ 30 vs control IRA sin antibiótico de rutina", () => {
            const hip = evalRespAmb({ cuadro: "ira", spo2: 89, fr: 24 });
            const epocOk = evalRespAmb({ cuadro: "epoc", epocConocido: true, spo2: 90, fr: 20 });
            const epocMal = evalRespAmb({ cuadro: "epoc", epocConocido: true, spo2: 86, fr: 31 });
            const iraOk = evalRespAmb({ cuadro: "ira", spo2: 96, fr: 18 });
            return hip.urgencia && !epocOk.urgencia && epocMal.urgencia && !iraOk.urgencia && /NO prescribir antibiótico/.test(iraOk.manejo.join(" "));
          }],
          ["v1.13 Rosuvastatina TFG < 30 (DOSIS-CANONICAS #2): cita FDA EE. UU. y contraindicación en ficha UE manteniendo tope 10 mg/día", () => {
            const w20 = validateReceta([{ key: "rosuvastatina", cant: 1, freq: 24, dias: 30, mgTab: 20 }], { tfg: 25 });
            const p = buildProtocolData("lipidos", { edad: 62, peso: 72, tfg: 25, redflags: 0, lipInt: "moderada", lipEst: "rosuvastatina" });
            return MG_DRUGS.rosuvastatina.tfgTope[0].max === 10 && /FDA EE\. UU\./.test(MG_DRUGS.rosuvastatina.tfgTope[0].src) && /UE/.test(MG_DRUGS.rosuvastatina.tfgTope[0].src) &&
              w20.some((x) => x.startsWith("⛔") && /FDA EE\. UU\./.test(x) && /UE/.test(x)) && /FDA EE\. UU\./.test(p.guide);
          }],
          ["v1.14 Inicio minimalista: 6 grupos plegables con clave propia ra_v1_mg_home_fold, escalas de consulta siempre abiertas", () => {
            const hdrs = MG_FOLD.groups.map((g) => $(g) && $(g).previousElementSibling).filter((h) => h && h.classList.contains("mg-fold-hdr") && h.querySelector(".mg-fold-chev"));
            return MG_FOLD.key === "ra_v1_mg_home_fold" && MG_FOLD.groups.length === 6 && hdrs.length === 6 &&
              !$("calc-subnav").classList.contains("mg-folded") && !$("calc-subnav").previousElementSibling.classList.contains("mg-fold-hdr") && typeof window.mgFoldReveal === "function";
          }],
          ["v1.15 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.16 Nota segura: sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev; const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              rxState.items = [{ key: Object.keys(MG_DRUGS)[0], cant: 1, freq: 8, dias: 5, nota: "" }]; rxState.edited = false;
              const sinRx = raNotaPlan("; ") === "";
              raNotaRx = true;
              const conRx = raNotaPlan("; ").length > 0;
              raNotaRx = false;
              raNotaReset();
              renderProtocol();
              const sinRelleno = rxState.items.length === 0;
              const limpio = $("nota-input").value === "" && $("nota-dx").value === "" && raNotaRx === false && !!raNotaPrev && chk.every((el) => !el.checked);
              raNotaPurgar();
              const purga = raNotaPrev === null;
              return sinDxFicha && sinRx && conRx && sinRelleno && limpio && purga && !!$("nota-origen");
            } finally {
              ids.forEach((i, k) => { $(i).value = prev[k]; });
              chk.forEach((el, k) => { el.checked = prevChk[k]; });
              fichas = sF; activeFichaId = sA; raNotaRx = sRx; raNotaPrev = sPrev; Object.assign(rxState, sRxS); renderProtocol();
              raNotaOrigenRender();
            }
          }],
          ["v1.17 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["mg"] === "function" && !enLinea;
          }],
          ["v1.18 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.19 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.20 Viaje redondo: «Atender en MG» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "mg",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "pedi" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }], diag: "Faringitis", indic: "", ctx: { tfg: 90, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false }, proto: "faringo", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Faringitis aguda (J02.9)"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 &&
              nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.21 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas/HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos) return false;
            const pill = $("btn-nota-hc");
            if (!pill || pill.dataset.ntipo || !/NOM-004/.test(pill.textContent)) return false;
            const svF = fichas, svA = activeFichaId;
            const panelActivo = document.querySelector(".tab-panel.active"), idActivo = panelActivo ? panelActivo.id : "tab-calc";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, nota = false, receta = false;
            try {
              fichas = []; activeFichaId = null; raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              fichas = [{ id: "px_pasos", nombre: "Juan Prueba", edad: 34 }]; activeFichaId = "px_pasos";
              switchTab("tab-calc");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "JP · 34 a" &&
                /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              switchTab("tab-notas");
              nota = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              receta = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && nota && receta;
          }],
          ["v1.22 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente («ra-hc-borrador» con su pacienteId, sin caducidad ni datos extendidos)", () => {
            const svF = fichas, svA = activeFichaId, mapa0 = localStorage.getItem(HC_KEY);
            let b = null, sinHc = "x";
            try {
              fichas = [{ id: "px_hcb", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", rxPacienteId: "px_vr22", expiresAt: Date.now() + 864e5 }]; activeFichaId = "px_hcb";
              const m0 = hcLeerMapa(); delete m0.px_hcb; localStorage.setItem(HC_KEY, JSON.stringify(m0));
              sinHc = raBuildHcBorrador();
              const doc = hcCrear(fichas[0]); doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = hcLeerMapa(); m1.px_hcb = doc; localStorage.setItem(HC_KEY, JSON.stringify(m1));
              b = raBuildHcBorrador();
            } finally {
              fichas = svF; activeFichaId = svA;
              if (mapa0 === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, mapa0);
            }
            return sinHc === null && !!b && b.formato === "ra-hc-borrador" && b.version === "1.0.0" && b.origen.app === "mg" && b.paciente.pacienteId === "px_vr22" &&
              b.paciente.nombre === "Ana Ruiz Prueba" && b.hc.formato === "ra-hc" && b.hc.identificacion.extendida === null && b.hc.caduca === null && b.hc.ahf.texto === "Madre con DM2" &&
              Date.parse(b.expira) - Date.parse(b.creado) === 600000 && JSON.stringify(b).length < 65536 && raHcApartados(b.hc) >= 1;
          }],
          ["v1.23 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, protocolo, dosis o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.24 Accesibilidad: la nota, la propuesta de la IA y el buscador de plantillas tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA", "mg-tpl-q": "Buscar plantilla por padecimiento, fármaco o CIE-10"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.25 Accesibilidad: en la Historia clínica cada estado dice de qué aparato o sección es y cuál está marcado, y ningún campo ni botón repite nombre", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, sAb = hcAbiertos, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-lector", nombre: "Ana López", edad: 50, sexo: "F", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-lector");
              const f = $("hc-form"), EST = "sistemas.respiratorio.estado";
              /* dos renglones en una lista y uno en cada una de las demás */
              ["app.cronicos"].concat([...f.querySelectorAll("[data-hc-add]")].map((b) => b.dataset.hcAdd)).forEach((l) => f.querySelector('[data-hc-add="' + l + '"]').click());
              const nombre = (el) => (el.getAttribute("aria-label") || (el.tagName === "BUTTON" ? el.textContent : el.closest("label").firstChild.textContent)).trim();
              const sinRepetir = (sel) => {
                const n = [...f.querySelectorAll(sel)].filter((el) => !el.closest('[aria-hidden="true"]')).map(nombre);
                return n.length > 0 && n.every(Boolean) && new Set(n).size === n.length;
              };
              const boton = (v) => f.querySelector('[data-hc-seg-path="' + EST + '"][data-hc-seg-val="' + v + '"]');
              const marcado = () => [...boton("negado").parentElement.children].filter((b) => b.getAttribute("aria-pressed") === "true").map((b) => b.getAttribute("aria-label")).join();
              const antes = marcado();
              boton("positivo").click();
              const despues = marcado();
              f.querySelector('[data-hc-sis-all="negado"]').click();
              const grupos = [...f.querySelectorAll('.hc-seg[role="group"]')].map((g) => g.getAttribute("aria-label"));
              return antes === "Pendiente, Respiratorio" && despues === "Positivo, Respiratorio" && marcado() === despues &&
                grupos.length === RAHC.sistemas.length + 11 && grupos.every(Boolean) && new Set(grupos).size === grupos.length &&
                grupos.includes("Respiratorio") && grupos.includes("Estado de esta sección: Antecedentes heredofamiliares") && grupos.includes("Estado de esta sección: Alergias") &&
                nombre(f.querySelector('[data-hc="sistemas.respiratorio.texto"]')) === "Detalle, Respiratorio" &&
                nombre(f.querySelector('[data-hc="app.cronicos.1.texto"]')) === "Padecimiento, Enfermedades crónicas 2" &&
                nombre(f.querySelector('[data-hc-del="app.cronicos"][data-i="1"]')) === "Quitar, Enfermedades crónicas 2" &&
                sinRepetir("input, select, textarea") && sinRepetir("button");
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcAbiertos = sAb; hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              if ($("hc-nav")) $("hc-nav").innerHTML = "";
              hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }],
          ["v1.26 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.27 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.28 Plantillas ampliadas: #mg-tpl-esp filtra las 4 especialidades nuevas (Urgencias, Gastro, Neuro y Urología) y carga borrador", () => {
            const sel = $("mg-tpl-esp");
            if (!sel) return false;
            const prev = sel.value;
            try {
              const cnts = {};
              ["urg", "gastro", "neuro", "uro"].forEach((e) => { sel.value = e; mgRenderPlantillas(); cnts[e] = document.querySelectorAll("#mg-tpl-list .mg-tpl-row").length; });
              return cnts.urg === 12 && cnts.gastro === 12 && cnts.neuro === 11 && cnts.uro === 10 &&
                JUMP_ITEMS.some((x) => /Cólico nefrítico/i.test(x.lbl)) && JUMP_ITEMS.some((x) => /Helicobacter pylori/i.test(x.lbl));
            } finally { sel.value = prev; mgRenderPlantillas(); }
          }],
          ["v1.29 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && !!document.getElementById("btn-ficha-guardar") && !!document.getElementById("btn-ficha-hc"); }]
        ];
        return tests;
  }
};
