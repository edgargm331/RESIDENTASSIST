/* ORL · autodiagnóstico determinístico de Resident Assist (apps/orl/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["orl"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
          ["v1.14 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {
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
          ["v1.14 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
            const okW = RAScribe.validateTranscribeResponse({ text: "otalgia derecha", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "otalgia derecha", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "otalgia derecha", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "otorrinolaringologia", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "otorrinolaringologia";
          }],
          ["v1.14 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {
            const fc = $("nv-fc"), pFc = fc.value;
            try {
              fc.value = "88";
              const refused = raScribeWrite("nv-fc", "72", "insertar") === false && fc.value === "88";
              const accepted = raScribeWrite("nv-fc", "72", "reemplazar") === true && fc.value === "72";
              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;
              return refused && accepted && bad;
            } finally { fc.value = pFc; }
          }],
          ["v1.14 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "orl", core: RAC });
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
            return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
          }],
          ["v1.13 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), taEl = $("nv-ta"), fcEl = $("nv-fc");
            const pDx = dxEl.value, pIn = inEl.value, pTa = taEl.value, pFc = fcEl.value;
            const sF = fichas, sA = activeFichaId, sItems = rxState.items;
            try {
              dxEl.value = "Padecimiento de prueba (Z00.0)";
              inEl.value = "Evolución clínica estable sin datos de alarma";
              taEl.value = "118/76"; fcEl.value = "74";
              const b = raBuildNotaInboxPayload();
              dxEl.value = ""; inEl.value = ""; $("nota-output").value = ""; activeFichaId = null; rxState.items = [];
              const emptyRes = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "orl" && b.nota.diagnostico === "Padecimiento de prueba" &&
                b.nota.cie10 === "Z00.0" && b.nota.signos.ta === "118/76" && b.nota.signos.fc === "74" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
          ["v1.13 Expediente: raSendNotaToExpediente abre #modal-receta-envio sin escribir sessionStorage hasta confirmar", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input");
            const pDx = dxEl.value, pIn = inEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
            try {
              sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              dxEl.value = "Diagnóstico de control (Z01.9)";
              inEl.value = "Sin complicaciones";
              raSendNotaToExpediente();
              const isOpen = $("modal-receta-envio").classList.contains("open");
              const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
              $("btn-receta-envio-cancel").click();
              const closed = !$("modal-receta-envio").classList.contains("open");
              return isOpen && noWrite && closed;
            } finally {
              dxEl.value = pDx; inEl.value = pIn;
              if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
            }
          }],
          ["v1.12 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F con embarazo condicional y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl", "ficha-embarazo"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-talla", "ficha-cr", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value, prevEmb = $("ficha-embarazo").value; $("ficha-embarazo").value = "no"; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const embM = $("ficha-emb-wrap").classList.contains("hidden"); fichaSexoSet("F"); const embF = !$("ficha-emb-wrap").classList.contains("hidden");
            const segOk = embM && embF && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; $("ficha-embarazo").value = prevEmb; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.14 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.11 Escriba: secciones (incluidas las de ORL) se agregan con etiqueta sin borrar la nota; vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Odinofagia de 3 días.";
              raScribeWrite("nota-input#Otoscopia bilateral", "OD timpánica íntegra, OI normal.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Signos de alarma ORL", "Sin estridor ni trismus.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Analgesia y control.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "78 lpm", "insertar"); const okFc = fc.value === "78";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "78";
              raScribeWrite("nv-ta", "TA 120 / 80 mmHg", "insertar");
              return v1 === "Odinofagia de 3 días.\n\nOtoscopia bilateral: OD timpánica íntegra, OI normal." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nSignos de alarma ORL: Sin estridor ni trismus.".length) === "\n\nSignos de alarma ORL: Sin estridor ni trismus." &&
                v3 === "Plan: Analgesia y control." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && ta.value === "120/80";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.11 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "35", sexo: "M", dx: "OMA" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] TAC de oído", "[ALTA] TAC de oído", "[MEDIA] Audiometría"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] TAC de oído", "[MEDIA] Audiometría"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] TAC de oído; [MEDIA] Audiometría") !== -1;
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
              $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
          }],
          ["v1.11 Escriba: «Agregar al final» no pisa valores (FC conserva 90; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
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
          ["v1.10 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
          ["v1.7 Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-output")],
          ["Renal adulto CG 40a 70kg Cr 0.9 M", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2],
          ["Renal adulto mujer factor 0.85", () => Math.abs(computeRenal(78, 55, 160, 2.1, "F").crcl - 19.16) < 0.3],
          ["Renal CKD-EPI 2021 G1 sano", () => computeRenal(40, 70, 170, 0.9, "M").egfr > 95],
          ["Renal pediátrico Schwartz 100cm Cr 0.5", () => Math.abs(computeRenal(4, 16, 100, 0.5, "M").egfr - 82.6) < 0.2],
          ["Renal pediátrico exige talla", () => !computeRenal(5, 18, NaN, 0.5, "M").valid],
          ["Renal rechaza Cr fuera de rango", () => !computeRenal(40, 70, 170, 25, "M").valid],
          ["PediDose tope máximo adulto respetado", () => pediDose(40, 50, 1000) === 1000],
          ["PediDose cálculo proporcional 10kg x 15", () => pediDose(10, 15, 500) === 150],
          ["Centor/McIsaac: 4 criterios en adulto joven = 4 pts (alto)", () => computeCentor(0, 4).pts === 4 && computeCentor(0, 4).nivel === "alto"],
          ["McIsaac ajusta por edad: +1 a 3–14 años y −1 a ≥45", () => computeCentor(1, 3).pts === 4 && computeCentor(-1, 4).pts === 3 && computeCentor(-1, 4).nivel === "intermedio" && computeCentor(0, 1).nivel === "bajo"],
          ["House-Brackmann: normal = I y la peor región define el grado", () => computeHB(1, 1, 1, false).grade === 1 && computeHB(2, 2, 2, false).roman === "II" && computeHB(3, 4, 3, false).roman === "IV"],
          ["House-Brackmann: asimetría en reposo ≥ V y sin movimiento = VI", () => computeHB(1, 1, 1, true).grade === 5 && computeHB(4, 6, 6, false).roman === "VI" && computeHB(4, 6, 6, true).grade === 6],
          ["Bell: frente respetada con debilidad inferior sugiere causa central", () => bellCentral(1, 4) === true && bellCentral(3, 4) === false && bellCentral(1, 2) === false],
          ["HINTS: impulso anormal + nistagmo unidireccional + sin skew = periférico", () => { const r = computeHints("anormal", "uni", "no", false); return r.valid && r.aplica && r.central === false; }],
          ["HINTS: impulso normal, nistagmo cambiante o skew = central", () => computeHints("normal", "uni", "no", false).central === true && computeHints("anormal", "cambia", "no", false).central === true && computeHints("anormal", "uni", "si", false).central === true],
          ["HINTS: sin nistagmo no aplica; datos incompletos no son válidos; HINTS plus", () => computeHints("anormal", "ausente", "no", false).aplica === false && computeHints("", "uni", "no", false).valid === false && computeHints("anormal", "uni", "no", true).central === true],
          ["Epistaxis: inestabilidad o sangrado posterior = urgente; sin banderas = anterior", () => computeEpistaxis({ inestable: true }).nivel === "danger" && computeEpistaxis({ posterior: true }).nivel === "danger" && computeEpistaxis({ anticoag: true }).nivel === "warn" && computeEpistaxis({}).nivel === "ok"],
          ["Absceso periamigdalino: estridor, babeo o dolor cervical = alarma de vía aérea", () => computeApa({ estridor: true }).nivel === "danger" && computeApa({ cuello: true }).nivel === "danger" && computeApa({ trismus: true }).nivel === "warn" && computeApa({}).nivel === "ok"],
          ["Hipoacusia súbita: datos centrales = descartar EVC; sin tipo confirmado no se trata", () => computeHsn({ neuro: true, ns: true }).nivel === "danger" && computeHsn({}).nivel === "warn" && computeHsn({ ns: true }).nivel === "ok"],
          ["OMA (AAP 2013): <6 meses, gravedad u otorrea = tratar; unilateral leve ≥2 años = opción", () => omaAntibiotico(0.3, false, false, false) === "tratar" && omaAntibiotico(5, true, false, false) === "tratar" && omaAntibiotico(5, false, true, false) === "tratar" && omaAntibiotico(1, false, false, true) === "tratar" && omaAntibiotico(3, false, false, false) === "opcion"],
          ["OMA duración: 10 d si <2 años o grave; 7 d en 2–5 años", () => omaDias(1, false) === 10 && omaDias(8, true) === 10 && omaDias(3, false) === 7 && omaDias(8, false) === 7],
          ["RSA: bacteriana solo con persistencia, inicio grave o doble empeoramiento", () => rsaBacteriana(false, false, false) === false && rsaBacteriana(true, false, false) === true && rsaBacteriana(false, false, true) === true],
          ["Prednisona para hipoacusia súbita: 1 mg/kg, tope 60 mg, múltiplos de 5", () => hsnDosis(70) === 60 && hsnDosis(52) === 50 && hsnDosis(40) === 40 && hsnDosis(NaN) === null],
          ["Audiometría: PTA de 4 frecuencias y grados OMS 2021", () => computePta([20, 25, 30, 25]) === 25 && computePta([20, 25, 30]) === null && whoGrade(19.9) === "Normal" && whoGrade(34.9) === "Leve" && whoGrade(35) === "Moderada" && whoGrade(95) === "Completa o sordera"],
          ["Catálogo: todo fármaco declara su máximo (mg/día o texto)", () => Object.values(ORL_DRUGS).every((d) => d.max > 0 || (typeof d.maxTxt === "string" && d.maxTxt.length > 0))],
          ["Protocolos: todo fármaco indicado existe en el catálogo (adulto, niño y alergia)", () => {
            const ctxs = [
              { edad: 35, peso: 70, tfg: 90, omaGrave: true, farPos: true, rsa1: true, bell72: true, bellAntiv: true, hsnNs: true, oeaExt: true },
              { edad: 6, peso: 20, tfg: 90, omaGrave: true, farPos: true, rsa1: true, bell72: true, hsnNs: true },
              { edad: 35, peso: 70, tfg: 90, alergiaBL: true, omaGrave: true, farPos: true, rsa1: true, bell72: true, hsnNs: true }
            ];
            return ctxs.every((c) => RX_PROTOS.every((p) => buildProtocolData(p, c).items.every((i) => !!ORL_DRUGS[i.key])));
          }],
          ["Protocolos: ninguna receta automática de adulto (80 kg) supera el máximo diario", () => {
            const c = { edad: 35, peso: 80, tfg: 90, omaGrave: true, farPos: true, rsa1: true, bell72: true, bellAntiv: true, hsnNs: true };
            return RX_PROTOS.every((p) => validateReceta(buildProtocolData(p, c).items, c).filter((w) => w.indexOf("⛔") === 0).length === 0);
          }],
          ["Bell: prednisona 50 mg/día x10 d y valaciclovir 1 g c/8 h; TFG < 50 avisa ajuste renal", () => {
            const d = buildProtocolData("bell", { edad: 40, peso: 80, tfg: 40, bell72: true, bellAntiv: true });
            const pr = d.items.find((i) => i.key === "prednisona"), va = d.items.find((i) => i.key === "valaciclovir");
            const w = validateReceta(d.items, { tfg: 40, peso: 80 });
            return !!pr && !!va && pr.cant * 5 === 50 && pr.dias === 10 && va.cant * 500 === 1000 && va.freq === 8 && w.some((x) => x.indexOf("AJUSTE RENAL") !== -1) && !w.some((x) => x.indexOf("⛔") === 0);
          }],
          ["v1.9 Bell < 16 años (fila 41): sin casilla no se receta; con casilla y ≤ 72 h 1 mg/kg máx. 50 × 10 d; sin peso bloquea; fuera de 72 h no se receta", () => {
            const n = buildProtocolData("bell", { edad: 10, peso: 30, bell72: true }), t = buildProtocolData("bell", { edad: 10, peso: 32, bell72: true, bellPed: true }), g = buildProtocolData("bell", { edad: 15, peso: 70, bell72: true, bellPed: true });
            const sp = buildProtocolData("bell", { edad: 10, bell72: true, bellPed: true }), late = buildProtocolData("bell", { edad: 10, peso: 30, bellPed: true });
            return !n.items.some((x) => x.key === "prednisona") && t.items[0].key === "prednisona" && t.items[0].cant * 5 === 30 && t.items[0].dias === 10 && g.items[0].cant * 5 === 50 && sp.blocked === true && !late.items.some((x) => x.key === "prednisona") && bellPedDosis(8) === 10 && /BellPIC/.test(t.guide);
          }],
          ["Bell: datos de no ser Bell típica bloquean el esteroide", () => { const d = buildProtocolData("bell", { edad: 40, peso: 70, bell72: true, bellRoja: true }); return d.blocked === true && d.items.length === 0; }],
          ["Hipoacusia súbita: sin tipo confirmado o con datos centrales se bloquea; confirmada = prednisona ≤ 60 mg", () => {
            const a = buildProtocolData("hsn", { edad: 50, peso: 70, hsnNs: false }), b = buildProtocolData("hsn", { edad: 50, peso: 70, hsnNs: true, hsnRoja: true }), c = buildProtocolData("hsn", { edad: 50, peso: 70, hsnNs: true });
            return a.blocked === true && b.blocked === true && !c.blocked && c.items[0].key === "prednisona" && c.items[0].cant * 5 === 60;
          }],
          ["OMA pediátrica: amoxicilina 90 mg/kg/día en 2 tomas (14 kg = 12.5 mL c/12 h)", () => { const i = buildProtocolData("oma", { edad: 3, peso: 14, tfg: 90, omaGrave: true }).items.find((x) => x.key === "amoxicilina_susp"); return !!i && i.cant === 12.5 && i.freq === 12 && i.dias === 10; }],
          ["OMA con alergia a betalactámicos no prescribe un betalactámico automático", () => buildProtocolData("oma", { edad: 3, peso: 14, tfg: 90, alergiaBL: true, omaGrave: true }).items.every((i) => !ORL_DRUGS[i.key].bl)],
          ["Faringo: sin prueba positiva no hay antibiótico; con alergia usa clindamicina", () => {
            const a = buildProtocolData("faringo", { edad: 30, peso: 70, tfg: 90 }), b = buildProtocolData("faringo", { edad: 30, peso: 70, tfg: 90, farPos: true, alergiaBL: true });
            return a.items.every((i) => !ORL_DRUGS[i.key].bl) && b.items.some((i) => i.key === "clindamicina") && b.items.every((i) => !ORL_DRUGS[i.key].bl);
          }],
          ["Faringo pediátrico: amoxicilina 50 mg/kg c/24 h con tope 1,000 mg (30 kg = 20 mL)", () => { const i = buildProtocolData("faringo", { edad: 8, peso: 30, tfg: 90, farPos: true }).items.find((x) => x.key === "amoxicilina_susp"); return !!i && i.cant === 20 && i.freq === 24 && i.dias === 10; }],
          ["Otitis externa: ciprofloxacino/dexametasona 4 gotas c/12 h x7 d; avisa si pasa de 2 aplicaciones", () => {
            const i = buildProtocolData("oea", { edad: 30, peso: 70, tfg: 90 }).items.find((x) => x.key === "ciprodex");
            return !!i && i.cant === 4 && i.freq === 12 && i.dias === 7 && formatRxItem(i).line.indexOf("4 gotas") !== -1 && validateReceta([{ key: "ciprodex", cant: 4, freq: 6, dias: 7 }], {}).some((w) => w.indexOf("máximo 2") !== -1);
          }],
          ["RSA: sin criterios no hay antibiótico; con criterios amoxicilina-clavulanato 875/125 c/12 h", () => {
            const a = buildProtocolData("rsa", { edad: 30, peso: 70, tfg: 90 }), b = buildProtocolData("rsa", { edad: 30, peso: 70, tfg: 90, rsa1: true });
            return a.items.every((i) => i.key !== "amoxiclav") && b.items.some((i) => i.key === "amoxiclav" && i.freq === 12);
          }],
          ["Receta alerta alergia, embarazo, edad < 8 años y AINE con TFG < 60", () => {
            const w1 = validateReceta([{ key: "amoxicilina", cant: 1, freq: 8, dias: 7 }], { alergiaBL: true }), w2 = validateReceta([{ key: "doxiciclina", cant: 1, freq: 12, dias: 7 }], { embarazo: true, edad: 6 });
            const w3 = validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], { tfg: 45 });
            return w1.some((x) => x.indexOf("ALERGIA") !== -1) && w2.some((x) => x.indexOf("EMBARAZO") !== -1) && w2.some((x) => x.indexOf("EDAD") !== -1) && w3.some((x) => x.indexOf("TFG") !== -1);
          }],
          ["v1.3: cada protocolo con GPC mexicana la cita como Marco nacional con clave IMSS-xxx y año; ninguna fuente menciona el sitio de CENETEC", () => {
            const con = ["hints", "epistaxis", "oma", "oea", "faringo", "apa", "rsa", "bell", "hsn"];
            const okGpc = con.every((k) => /Marco nacional: GPC IMSS-\d{3}-\d{2}[^.]*\(\d{4}/.test(ORL_TOPICS[k].fuente));
            const okDom = Object.keys(ORL_TOPICS).every((k) => ORL_TOPICS[k].fuente.toLowerCase().indexOf("cenetec") === -1);
            const okDif = ["oea", "faringo", "rsa", "bell"].every((k) => /Dosis según [^;]+; la GPC IMSS-\d{3}-\d{2} usa otro esquema/.test(ORL_TOPICS[k].fuente)) && ORL_TOPICS.audio.fuente.indexOf("Grados según OMS 2021 (IMSS-416-10 usa otros cortes)") !== -1;
            return okGpc && okDom && okDif;
          }],
          ["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {
            const topics = Object.keys(ORL_TOPICS);
            const okTxt = topics.every((k) => /(19|20)\d\d/.test(ORL_TOPICS[k].fuente) && ORL_TOPICS[k].fuente.length > 40);
            const okDom = Array.from(document.querySelectorAll(".fuente-orl")).every((el) => el.textContent.indexOf("Fuente") === 0 && !!ORL_TOPICS[el.dataset.topic] && el.textContent.length > 40);
            const okPanel = ["hints", "epistaxis", "apa", "hsn", "faringo", "bell", "audio"].every((k) => !!document.querySelector('.fuente-orl[data-topic="' + k + '"]'));
            const okProto = RX_PROTOS.every((p) => buildProtocolData(p, { edad: 35, peso: 70, tfg: 90 }).fuente === ORL_TOPICS[p].fuente);
            return okTxt && okDom && okPanel && okProto && ["hints", "epistaxis", "oma", "oea", "faringo", "apa", "rsa", "bell", "hsn"].every((k) => !!ORL_TOPICS[k]);
          }],
          ["IA: stripForAi quita «Elabora» y el folio; un folio corto no altera «FC 83»", () => {
            const base = "Identificación: Femenino, 42 años | 001234 | Alergias: ninguna\nCama 001234 estable, FC 83\nElabora: Dr. Prueba · Céd. Prof. 1234567";
            const s = stripForAi(base, "001234"), c = stripForAi("FC 83 y SatO2 93\nIdentificación: M | 3", "3");
            return s.indexOf("Elabora") === -1 && s.indexOf("001234") === -1 && s.indexOf("Alergias: ninguna") !== -1 && s.indexOf("FC 83") !== -1 && c.indexOf("FC 83 y SatO2 93") === 0 && c.indexOf("| 3") === -1;
          }],
          ["PII detecta número de expediente y no confunde «FC 83»", () => detectPii("Exp. 123456").indexOf("número de expediente") !== -1 && detectPii("expediente: 889900").indexOf("número de expediente") !== -1 && detectPii("No. exp 4567").indexOf("número de expediente") !== -1 && detectPii("FC 83 y PA 120").indexOf("número de expediente") === -1],
          ["Entrega de guardia: solo iniciales, edad, sexo y Dx (sin folio ni alergias)", () => {
            const sF = fichas, sA = activeFichaId, mod = $("modal-entrega"), had = mod.classList.contains("open"), prev = $("entrega-output").textContent;
            try {
              fichas = [{ id: "t-ent", nombre: "Juan Pérez López", folio: "EXP-998877", edad: 30, sexo: "M", dx: "OMA", alergias: "penicilina" }];
              $("btn-open-entrega").click();
              const o = $("entrega-output").textContent;
              return o.indexOf("JPL") !== -1 && o.indexOf("30a") !== -1 && o.indexOf("OMA") !== -1 && o.indexOf("998877") === -1 && o.indexOf("penicilina") === -1 && o.indexOf("Juan") === -1;
            } finally { fichas = sF; activeFichaId = sA; mod.classList.toggle("open", had); $("entrega-output").textContent = prev; }
          }],
          ["Paracetamol pediátrico: suspensión 32 mg/mL y mL = mg ÷ 32 impreso en la receta", () => {
            const p = paraPedMl(16), it = buildProtocolData("oma", { edad: 5, peso: 16, tfg: 90 }).items.find((x) => x.key === "paracetamol_ped");
            const fx = it ? formatRxItem(it) : { line: "" };
            return p.mg === 240 && p.ml === 7.5 && ORL_DRUGS.paracetamol_ped.pres.indexOf("32 mg/mL") !== -1 && !!it && it.cant === 7.5 && fx.line.indexOf("7.5 mL") !== -1 && fx.line.indexOf("1 toma") === -1 && paraPedMl(40).ml === 18.8;
          }],
          ["House-Brackmann: el electrodiagnóstico es opción solo con grado VI", () => hbElectro(6) === true && hbElectro(5) === false && hbElectro(4) === false],
          ["Hipoacusia súbita: sin peso se bloquea la receta; con peso 1 mg/kg (máx. 60) 10 días y reducción de 10 mg cada 2 días", () => {
            const a = buildProtocolData("hsn", { edad: 50, hsnNs: true }), b = buildProtocolData("hsn", { edad: 50, peso: 50, hsnNs: true });
            return a.blocked === true && a.items.length === 0 && hsnDosis(NaN) === null && !b.blocked && b.items[0].cant * 5 === 50 && b.items[0].dias === 10 && b.guide.indexOf("bajar 10 mg cada 2 días") !== -1 && b.guide.indexOf("esquema exacto de reducción queda POR PRECISAR") === -1;
          }],
          ["v1.8 Reducción (fila 40): 60 mg → 50, 40, 30, 20, 10 (2 días c/u, 20 días); 45 mg → 35, 25, 15, 5; tope 60 con 90 kg", () => {
            const r = buildProtocolData("hsn", { edad: 50, peso: 90, hsnNs: true }), mg = r.items.map((x) => x.cant * 5), dias = r.items.map((x) => x.dias);
            return mg.join() === "60,50,40,30,20,10" && dias.join() === "10,2,2,2,2,2" && /20 días en total/.test(r.guide) && hsnReduccion(45).join() === "35,25,15,5" && hsnReduccion(10).length === 0 && r.items[5].nota.indexOf("días 19–20") !== -1;
          }],
          ["McIsaac: < 3 años sin prueba de rutina; en niños confirmar con cultivo si la rápida es negativa", () => computeCentor("u3", 4).nivel === "menor3" && computeCentor("1", 3).confirmarCultivo === true && computeCentor("0", 3).confirmarCultivo === false && computeCentor("1", 0).confirmarCultivo === false && $("cen-edad").innerHTML.indexOf("u3") !== -1 && buildProtocolData("faringo", { edad: 8, peso: 30, tfg: 90 }).guide.indexOf("cultivo") !== -1],
          ["Claves con prefijo: propias ra_v1_orl_ y compartidas con los nombres de CLAUDE.md", () => KA("fichas") === "ra_v1_orl_fichas" && KA("history") === "ra_v1_orl_history" && K("theme") === "ra_v1_theme" && K("hist_ttl") === "ra_v1_hist_ttl" && K("rol") === "ra_v1_rol" && K("med_cedula") === "ra_v1_med_cedula" && raIsOwn(KA("modules")) && !raIsShared(KA("fichas"))],
          ["Ninguna clave de localStorage sin prefijo ra_v1_ en el código", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), re = /localStorage\.(?:get|set|remove)Item\(\s*"([^"]*)"/g;
            let m, n = 0, bad = 0;
            while ((m = re.exec(src))) { n++; if (m[1].indexOf("ra_v1_") !== 0) bad++; }
            return n >= 1 && bad === 0;
          }],
          ["Puente: specialty otorrinolaringologia, mismo formato que MG y sin datos del paciente", () => {
            const b = buildBridgeBody({ task: "texto", prompt: "p", systemInstruction: "s" });
            return APP_META.specialty === "otorrinolaringologia" && b.specialty === "otorrinolaringologia" && JSON.stringify(Object.keys(b)) === '["specialty","task","prompt","contents","systemInstruction"]' && b.task === "texto" && !("nombre" in b) && !("folio" in b);
          }],
          ["Vision IA: el candado exige recorte y confirmar foto sin datos personales", () => {
            const sImg = visionCropImg, sRect = visionCropRect, sCb = $("vision-pii-confirm").checked;
            try {
              clearVisionImage();
              const cerrado = $("btn-run-selftest") && $("btn-vision-run").disabled === true && $("vision-pii-confirm").checked === false;
              visionCropImg = {}; visionCropRect = { x: 0, y: 0, w: 1, h: 1 };
              updateVisionRunGate(); const sinConf = $("btn-vision-run").disabled === true;
              $("vision-pii-confirm").checked = true; updateVisionRunGate(); const abierto = $("btn-vision-run").disabled === false;
              return cerrado && sinConf && abierto;
            } finally { visionCropImg = sImg; visionCropRect = sRect; $("vision-pii-confirm").checked = sCb; updateVisionRunGate(); }
          }],
          ["Vision IA: la foto nunca queda en localStorage y el aviso pide recortar", () => {
            const sinFoto = Object.keys(localStorage).every((k) => String(localStorage.getItem(k)).indexOf("data:image") === -1);
            return sinFoto && $("modal-vision-crop").textContent.indexOf("Recorta") !== -1 && document.querySelector('[data-mod="ia-vision"]').textContent.indexOf("recortarla") !== -1;
          }],
          ["sw.js: CACHE_NAME orl-assist-v + versión y limpia solo cachés orl-assist-", () => {
            if (location.protocol !== "http:" && location.protocol !== "https:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "orl-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("orl-assist-")') !== -1 && x.responseText.indexOf('startsWith("mg') === -1;
          }],
          ["Contador de pruebas igual en el título, el botón y la lista", () => {
            const b = $("btn-run-selftest").textContent.match(/\((\d+)\)/), h = $("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/);
            return !!b && !!h && Number(b[1]) === tests.length && Number(h[1]) === tests.length;
          }],
          ["Glosario expande OMA y HSN", () => expandGlossary("Px con OMA y HSN").indexOf("otitis media aguda") !== -1 && expandGlossary("Px con OMA y HSN").indexOf("hipoacusia súbita neurosensorial") !== -1],
          ["PII detecta CURP", () => detectPii("CURP GAML010426HGTXYZ01").includes("CURP")],
          ["PII detecta teléfono 10 dígitos", () => detectPii("Tel 4431234567").some((x) => x.includes("10"))],
          ["Número en letras 24 = veinticuatro", () => numeroEnLetras(24) === "veinticuatro"],
          ["Iniciales LFPDPPP seguras", () => initialsOf("Juan Pérez López") === "JPL"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_orl_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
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
          ["v1.1: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_orl_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP998877", nota = "Elabora: Dr. X\nIdentificación: 40a M | " + folio + " | cama 3\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "orl") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "orl", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "orl", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_orl_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              buildBridgeBody({ prompt: "x" }).specialty === "otorrinolaringologia" &&
              stripForAi(nota, folio) === RACore.pii.stripForAi(nota, folio, { profile: "orl-legacy" }) && stripForAi(nota, folio).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 Tel 4431234567").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 Tel 4431234567", "orl-legacy").join() &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.1: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              const verificar = () => {
                const a = detectPii("Tel 4431234567"), b = detectPii("Vértigo periférico");
                let lanza = false; try { stripForAi("texto", "EXP998877"); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_orl_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                computeRenal(40, 70, 170, 0.9, "M").valid && numeroEnLetras(24) === "veinticuatro";
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Vértigo periférico");
              let rl = false; try { stripForAi("texto", "EXP998877"); } catch (_) { rl = true; }
              return sinNucleo && ra.noVerificado === true && rb.noVerificado === true && rb.length > 0 && rl;
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.2: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt, contents y systemInstruction)", () => {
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
          ["v1.2: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {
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
          ["v1.2: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar» llega intacto y la vista previa escapa el HTML", () => {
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
          ["v1.2: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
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
          ["v1.4: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr ni nota) y alergia BL = penicilinas y cefalosporinas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1990-03-04", edad: 34, sexo: "F", folio: "EXP-88123", peso: 70, talla: 165, dx: "Faringoamigdalitis", cr: 1.3, embarazo: "lactancia", alergias: "sulfas y AINEs", alergiaBL: true, hepato: false, curp: "XXXX900304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "clindamicina", cant: 1, freq: 8, dias: 7, nota: "" }], diag: "Faringoamigdalitis", indic: "", ctx: { tfg: 90, edad: 34, peso: 70, alergiaBL: true, embarazo: true, hepato: false }, proto: "faringo", blocked: false });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1990-03-04|XXXX900304|texto de nota|"folio"|"fnac"|"curp"|"cr"|"nota"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "orl" && b.origen.version === APP_META.version && b.origen.protocolo === "faringo" && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.4: items del borrador iguales a lo impreso (sig, dosis, surtir), catId solo si la clave existe en el catálogo (alias y ciprodex vacío) y botón deshabilitado si está bloqueada o vacía", () => {
            const its = [{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "con agua" }, { key: "paracetamol_ped", cant: 7.5, freq: 6, dias: 3, nota: "" }, { key: "ciprodex", cant: 4, freq: 12, dias: 7, nota: "" }, { key: "penicilina_benz", cant: 1, freq: 24, dias: 1, nota: "" }];
            const ctx = { tfg: NaN, edad: 30, peso: 70, alergiaBL: false, embarazo: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it), x = b.items[i], d = ORL_DRUGS[it.key];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.freqH === it.freq && x.dias === it.dias &&
                x.cant === Math.ceil(it.cant * (24 / it.freq) * it.dias) && x.mgToma === (d.mg ? d.mg * it.cant : 0) && x.grupoOrigen === "";
            });
            return iguales && b.items[0].dosis === "2 tabletas (1000 mg)" && b.items[0].catId === "paracetamol" && b.items[1].catId === "" && b.items[1].dosis === "7.5 mL" && b.items[2].catId === "" && b.items[3].catId === "" &&
              b.paciente.tfg === null && b.paciente.nombre === "" &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: its, blocked: true }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }],
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora con el oro único de la Marca 2.0 (v1.5)", () => {
            const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
            const card = cs(".card"), nav = cs(".bottom-nav"), btn = cs(".btn");
            const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
            const wide = window.innerWidth >= 1080;
            return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 &&
              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&
              gold === "#d6a540";
          }],
          ["Dosis pediátricas canónicas: amoxicilina OMA tope 2,000 mg por toma y paracetamol tope 1,000 mg por toma (v1.6)", () => {
            return pediDose(30, 45, 2000) === 1350 && pediDose(50, 45, 2000) === 2000 &&
              paraPedMl(80).mg === 1000 && paraPedMl(16).mg === 240 &&
              ORL_DRUGS.amoxicilina_susp.maxTxt.indexOf("2,000 mg por toma y 4,000 mg/día") !== -1 &&
              ORL_DRUGS.paracetamol_ped.maxTxt.indexOf("máx. 1,000 mg") !== -1;
          }],
          ["v1.15 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.15 Historia Clínica NOM-004: perfil orl valida documento, llena exploración y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "orl" }), "orl", { otoscopia: "Membrana timpánica abombada OD", cuello: "Sin adenomegalias" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "orl", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.exploracion.cabeza.indexOf("Otoscopia") !== -1 && doc.exploracion.cuello === "Sin adenomegalias" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("Otoscopia") !== -1;
          }],
          ["v1.15 Historia Clínica NOM-004: clave ra_v1_orl_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "orl" }), "orl", { notas: "<script>alert(1)<\/script>Otalgia" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "orl", window.RAHC);
            return k === "ra_v1_orl_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.16 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.16 Study Link 1.0: catálogo orl (4 temas) y sugerencia contextual «Epistaxis posterior»", () => {
            const topics = window.RAStudyLink.getTopics("orl");
            const m = window.RAStudyLink.matchContext("orl", "Epistaxis posterior");
            return topics.length === 4 && !!m && m.slug === "epistaxis-anterior-posterior" && window.RAStudyLink.buildHref("orl", m.slug) === "../study/#mod=orl&tema=epistaxis-anterior-posterior";
          }],
          ["v1.16 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=orl&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.17 Amoxi/Clav OMA 14:1 (DOSIS-CANONICAS #4): amoxiclav_susp aclara relación 14:1 y tope 2,000 mg/toma y 4,000 mg/día", () => {
            const oma = buildProtocolData("oma", { peso: 15, edad: 3, omaGrave: true, alergiaBL: false });
            return /relación 14:1/.test(ORL_DRUGS.amoxiclav_susp.maxTxt) && /2,000 mg\/toma y 4,000 mg\/día/.test(ORL_DRUGS.amoxiclav_susp.maxTxt) &&
              /2,000 mg\/toma y 4,000 mg\/día/.test(oma.guide);
          }],
          ["v1.18 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.19 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.20 Nota segura: sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev; const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              rxState.items = [{ key: Object.keys(ORL_DRUGS)[0], cant: 1, freq: 8, dias: 5, nota: "" }]; rxState.edited = false;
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
          ["v1.21 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["orl"] === "function" && !enLinea;
          }],
          ["v1.22 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.23 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.24 Viaje redondo: «Atender en ORL» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "orl",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "clindamicina", cant: 1, freq: 8, dias: 7, nota: "" }], diag: "Prueba", indic: "", ctx: { tfg: 90, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false }, proto: "faringo", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 &&
              nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.25 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
            const pill = $("btn-nota-hc");
            if (!pill || pill.dataset.ntipo || !/NOM-004/.test(pill.textContent)) return false;
            const svF = fichas, svA = activeFichaId, svOpen = raHc.open;
            const panelActivo = document.querySelector(".tab-panel.active"), idActivo = panelActivo ? panelActivo.id : "tab-calc";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
            try {
              raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
              fichas = []; activeFichaId = null; raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              fichas = [{ id: "px_pasos", nombre: "Juan Prueba", edad: 34 }]; activeFichaId = "px_pasos";
              switchTab("tab-calc");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "JP · 34 a" &&
                /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              pill.click();
              switchTab("tab-notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === 2;
          }],
          ["v1.26 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la consulta completa (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "orl", nombre: "ORL Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "orl", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "orl" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.27 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, tema, dosis o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.28 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.29 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.30 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.31 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function"; }]
        ];
        return tests;
  }
};
