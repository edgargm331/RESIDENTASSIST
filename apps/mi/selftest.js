/* MI · autodiagnóstico determinístico de Resident Assist (apps/mi/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["mi"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
          ["v1.20 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {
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
          ["v1.20 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
            const okW = RAScribe.validateTranscribeResponse({ text: "disnea progresiva", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "disnea progresiva", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "disnea progresiva", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "mi", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "mi";
          }],
          ["v1.20 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {
            const fc = $("nv-fc"), pFc = fc.value;
            try {
              fc.value = "88";
              const refused = raScribeWrite("nv-fc", "72", "insertar") === false && fc.value === "88";
              const accepted = raScribeWrite("nv-fc", "72", "reemplazar") === true && fc.value === "72";
              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;
              return refused && accepted && bad;
            } finally { fc.value = pFc; }
          }],
          ["v1.20 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "mi", core: RAC });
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
          ["v1.19 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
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
                /^nb_/.test(b.id) && b.origen.app === "mi" && b.nota.diagnostico === "Padecimiento de prueba" &&
                b.nota.cie10 === "Z00.0" && b.nota.signos.ta === "118/76" && b.nota.signos.fc === "74" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
          ["v1.19 Expediente: raSendNotaToExpediente abre #modal-receta-envio sin escribir sessionStorage hasta confirmar", () => {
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
          ["v1.18 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-cr", "ficha-hiperk", "ficha-hepato"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const mOn = $("ficha-sexo").value === "M" && document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F");
            const segOk = mOn && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.20 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.17 Escriba: una sección agrega con etiqueta sin borrar la nota; readField de pseudo-id da vacío; signos vitales solo con cifra; campos de Medicina Interna como sección", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Disnea de 2 días.";
              raScribeWrite("nota-input#Plan", "Control en 48 horas.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Subjetivo", "Sin fiebre.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Metas metabólicas y de PA", "Meta de PA según lo dictado.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "78 lpm", "insertar"); const okFc = fc.value === "78";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "78";
              raScribeWrite("nv-ta", "TA 120 / 80 mmHg", "insertar");
              return v1 === "Disnea de 2 días.\n\nPlan: Control en 48 horas." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nSubjetivo: Sin fiebre.".length) === "\n\nSubjetivo: Sin fiebre." &&
                v3 === "Metas metabólicas y de PA: Meta de PA según lo dictado." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && ta.value === "120/80";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.17 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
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
          ["v1.17 Escriba: «Agregar al final» no pisa valores (FC conserva 90; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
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
          ["v1.16 Fila 74: gluconato de calcio 10 % 30 mL IV en 10 min solo con cambios en el ECG (con digoxina más lento, POR PRECISAR); K ≥ 6.5 sin cambios en el ECG no indica calcio y la guía del protocolo lo dice", () => { const a = hiperKCalcio(true), b = hiperKCalcio(false), g = buildProtocolData("hiperk", {}).guide; return a.indexOf("30 mL IV en 10 minutos") > -1 && a.indexOf("solo con cambios en el ECG") > -1 && a.indexOf("digoxina") > -1 && b.indexOf("Gluconato") === -1 && b.indexOf("no se indica calcio") > -1 && g.indexOf("en 10 minutos") > -1 && g.indexOf("sin cambios en el ECG no se indica calcio") > -1 && !!$("el-ecg"); }],
          ["v1.15 Fila 69: TEP en 4 clases ESC 2019 (VD aislado con sPESI 0 = intermedio-bajo; sPESI ≥1 con VD y troponina = intermedio-alto; choque = alto); CHA₂DS₂-VA sin sexo (2 indica, 1 considera, 0 no) y ya no existe la casilla de sexo; infarto transfunde con Hb <10 (MINT 2023)", () => tepClase(0, false, false, false) === "bajo" && tepClase(0, false, true, false) === "intermedio-bajo" && tepClase(1, false, false, true) === "intermedio-bajo" && tepClase(0, false, true, true) === "intermedio-alto" && tepNota(0, false, true, true).indexOf("manejo como intermedio-alto") > -1 && tepNota(1, false, true, true) === "" && tepClase(0, false, true, false) === "intermedio-bajo" && tepClase(1, false, true, true) === "intermedio-alto" && tepClase(3, true, false, false) === "alto" && faIndicacion(2) === "indicada" && faIndicacion(1) === "considerar" && faIndicacion(0) === "ninguna" && !$("fa-fem") && umbralTransfHb("sca") === 10 && umbralTransfHb("est") === 7],
          ["v1.15 Fila 69 y 72: NaCl 3 % solo con síntomas (grave 150 mL en 20 min repetible, moderado 150 mL una vez, sin síntomas no); hiperkalemia con gluconato de calcio 10 % 30 mL (UKKA 2023); los 8 protocolos citan guía y año", () => { const g = naCl3Rec(120, 2), m = naCl3Rec(120, 1), n0 = naCl3Rec(120, 0); const hk = buildProtocolData("hiperk", {}).guide; return g.indexOf("150 mL") > -1 && g.indexOf("20 min") > -1 && g.indexOf("repetible") > -1 && m.indexOf("150 mL") > -1 && m.indexOf("una sola vez") > -1 && n0.indexOf("no está indicada") > -1 && naCl3Rec(130, 0) === "" && naCl3Rec(140, 2) === "" && hk.indexOf("30 mL") > -1 && hk.indexOf("(10 mL)") === -1 && hk.indexOf("UK Kidney Association 2023") > -1 && ["cad", "hiperk", "nac", "ivu", "ic", "epoc", "cirrosis", "alta"].every((p) => /^PROTOCOLO: [^\n]*\((?:[^()\n]|\([^()\n]*\))*\d{4}(?:[^()\n]|\([^()\n]*\))*\)/.test(buildProtocolData(p, {}).guide)); }],
          ["v1.15 fix1: umbral transfusional en 3 opciones (estable <7, cardiopatía/cirugía cardiaca <8, SCA <10) y la lista trae la opción cardiopatía", () => umbralTransfHb("est") === 7 && umbralTransfHb("card") === 8 && umbralTransfHb("sca") === 10 && !!document.querySelector("#ane-ctx option[value=card]")],
          ["v1.14 Fila 65 (KDIGO 2013): atorvastatina con TFG <60 tope 20 mg (40 mg bloquea, 20 mg solo avisa, TFG 75 sin aviso); MgSO₄ IV con TFG <30 avisa «no repetir sin Mg sérico»", () => { const v = (c, f) => validateReceta([{ key: "atorvastatina", cant: c, freq: 24, dias: 30 }], { tfg: f }); return v(1, 45).some((w) => w.indexOf("⛔") === 0 && w.indexOf("20 mg") > -1) && v(0.5, 45).length === 1 && v(0.5, 45)[0].indexOf("⚠️") === 0 && v(1, 75).length === 0 && mgIvAviso(25).indexOf("⚠️") === 0 && mgIvAviso(25).indexOf("no repetir sin Mg sérico") > -1 && mgIvAviso(60).indexOf("⚠️") === -1; }],
          ["v1.12 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
          ["v1.11 Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-output")],
          ["Gaso normal (7.40 / 40 / 24)", () => computeGaso(7.40, 40, 24, 140, 104, 4.0, 1.0, "agudo").cls === "ok"],
          ["Gaso Acidosis Metabólica AG elevado (AG=22)", () => { const r = computeGaso(7.24, 26, 12, 138, 104, 4.0, 4.0, "agudo"); return r.ag === 22 && r.primary.includes("Anion Gap elevado"); }],
          ["Gaso AG corregido por hipoalbuminemia (Alb 2.0 suma +5)", () => computeGaso(7.30, 30, 14, 138, 108, 2.0, 1.0, "agudo").agCorr === 21],
          ["Gaso Winter compensada (HCO3 12 → 24-28)", () => computeGaso(7.25, 26, 12, 138, 104, 4.0, 1.0, "agudo").compDetail.includes("adecuada")],
          ["Gaso Winter detecta acidosis resp agregada", () => computeGaso(7.15, 38, 12, 138, 104, 4.0, 1.0, "agudo").compDetail.includes("Acidosis respiratoria agregada")],
          ["Gaso Delta/Delta <1 detecta hiperclorémica agregada", () => computeGaso(7.24, 26, 10, 138, 110, 4.0, 1.0, "agudo").dd < 1],
          ["Gaso Delta/Delta >2 detecta alcalosis met agregada", () => computeGaso(7.34, 34, 20, 140, 94, 4.0, 1.0, "agudo").dd > 2],
          ["Gaso Acidosis respiratoria aguda", () => computeGaso(7.22, 62, 26, 140, 102, 4.0, 1.0, "agudo").primary.includes("respiratoria")],
          ["Gaso Alcalosis metabólica", () => computeGaso(7.52, 47, 36, 140, 94, 4.0, 1.0, "agudo").primary.includes("Alcalosis metabólica")],
          ["Gaso pH normal con AG oculto alerta trastorno mixto", () => computeGaso(7.40, 40, 24, 142, 96, 4.0, 1.0, "agudo").primary.includes("oculto")],
          ["Sodio Katz corregido (+1.6 por cada 100 mg/dL Glu)", () => Math.abs(computeSodio(130, 300, 28, 70, 0.6, 154).naCorr - 133.2) < 0.05],
          ["Sodio Hillier >400 mg/dL usa +2.4", () => Math.abs(computeSodio(130, 600, 28, 70, 0.6, 154).naCorr - 142.0) < 0.05],
          ["Osmolaridad sérica normal (~290)", () => Math.abs(computeSodio(140, 90, 30, 70, 0.6, 154).osm - 290) < 0.5],
          ["Adrogué-Madias NaCl 3% en hiponatremia (70 kg 0.6)", () => Math.abs(computeSodio(120, 100, 28, 70, 0.6, 513).deltaPerL - (393 / 43)) < 0.05],
          ["Déficit de agua libre en hipernatremia Na 160 (70 kg 0.6)", () => Math.abs(computeSodio(160, 100, 28, 70, 0.6, 0).aguaDef - 6.0) < 0.05],
          ["Calcio corregido Alb 2.5 (+1.2)", () => Math.abs(computeCaCorr(7.8, 2.5) - 9.0) < 0.01],
          ["Calcio corregido Alb 4.0 sin cambio", () => computeCaCorr(9.2, 4.0) === 9.2],
          ["Insulina estándar 70 kg × 0.4 = 28 U (14 basal)", () => { const r = computeInsulina(70, 0.4, false); return r.dtd === 28 && r.basal === 14 && r.prandialCada === 5; }],
          ["Insulina en ayuno pone prandial en 0", () => computeInsulina(70, 0.4, true).prandialCada === 0],
          ["Insulina sensible ERC 60 kg × 0.25 = 15 U", () => computeInsulina(60, 0.25, false).dtd === 15],
          ["Renal CKD-EPI sano G1", () => computeRenalMi(40, "M", 75, 0.9, NaN, NaN, NaN, NaN).stage === "G1"],
          ["Renal LRA KDIGO 1 (+0.3 mg/dL)", () => computeRenalMi(60, "M", 70, 1.3, 0.9, NaN, NaN, NaN).lra === "LRA KDIGO 1"],
          ["Renal LRA KDIGO 2 (2× basal)", () => computeRenalMi(60, "M", 70, 2.0, 0.9, NaN, NaN, NaN).lra === "LRA KDIGO 2"],
          ["Renal LRA KDIGO 3 (≥3× basal)", () => computeRenalMi(60, "M", 70, 3.2, 0.9, NaN, NaN, NaN).lra === "LRA KDIGO 3"],
          ["FeNa prerrenal (<1%)", () => computeRenalMi(60, "M", 70, 2.0, 1.0, 140, 10, 100).fena < 1],
          ["Maddrey DF ≥32 detecta hepatitis alcohólica grave", () => computeHepatoMi(8.0, 2.0, 1.0, 134, 2.8, NaN, 2, 1, 19, 12, false).maddrey >= 32],
          ["GASA ≥1.1 detecta hipertensión portal", () => computeHepatoMi(2.0, 1.4, 1.0, 134, 3.0, 1.2, 3, 1, NaN, NaN, false).gasa >= 1.1],
          ["CAD grave pH <7.0", () => computeCad(420, 6.95, 8, 4.5, 132, 70, true, false).dx.includes("GRAVE")],
          ["CAD BLOQUEA insulina si K⁺ <3.5", () => computeCad(420, 7.15, 10, 3.0, 132, 70, true, false).blockIns === true],
          ["v1.10 Candado de K⁺ en 3.5 mEq/L (ADA/EASD/JBDS 2024; filas 36 y 37): K 3.4 bloquea, K 3.5 y 4.2 liberan; K vacío no bloquea", () => computeCad(420, 7.15, 10, 3.4, 132, 70, true, false).blockIns === true && computeCad(420, 7.15, 10, 3.5, 132, 70, true, false).blockIns === false && computeCad(420, 7.15, 10, 4.2, 132, 70, true, false).blockIns === false && computeCad(420, 7.15, 10, NaN, 132, 70, true, false).blockIns === false],
          ["v1.13 EHH (consenso 2024): Glu ≥600, Osm efectiva >300 (301 sí, 300 no), BHB <3.0, pH ≥7.30 y HCO₃ ≥15; con cetonas o pH 7.25 ya no es EHH", () => computeCad(720, 7.36, 20, 4.2, 150, 70, false, true).dx.includes("EHH") && computeCad(600, 7.36, 20, 4.2, 133.4, 70, false, false).dx.includes("EHH") && !computeCad(600, 7.36, 20, 4.2, 133.3, 70, false, false).dx.includes("EHH") && computeCad(720, 7.36, 20, 4.2, 150, 70, true, false).dx.includes("con cetosis") && !computeCad(720, 7.25, 20, 4.2, 150, 70, false, false).dx.includes("EHH")],
          ["v1.13 CAD por «y/o» (consenso 2024; fila 55): pH 7.25 con HCO₃ 20 y BHB ≥3.0 es CAD; HCO₃ 16 con pH 7.35 también; glucosa 210 cuenta (≥200)", () => computeCad(420, 7.25, 20, 4.2, 132, 70, true, false).dx.includes("CAD") && computeCad(420, 7.35, 16, 4.2, 132, 70, true, false).dx.includes("CAD") && computeCad(210, 7.20, 12, 4.2, 132, 70, true, false).dx.includes("CAD") && !computeCad(420, 7.35, 20, 4.2, 132, 70, true, false).dx.includes("CAD")],
          ["v1.13 Metformina con TFG 30–44 (fila 54; FDA 2016, KDIGO 2022): 1,700 mg/día excede el tope de 1,000, 850 mg/día solo avisa «no iniciar», TFG 50 sin aviso y TFG 25 sigue contraindicada", () => { const m = (c, f, t) => validateReceta([{ key: "metformina", cant: c, freq: f, dias: 30 }], { tfg: t }); return m(1, 12, 40).some((w) => w.includes("excede el máximo con TFG 30–44")) && !m(1, 24, 40).some((w) => w.includes("excede")) && m(1, 24, 40).some((w) => w.includes("no iniciar")) && !m(1, 12, 50).some((w) => w.includes("TFG 30–44")) && m(1, 12, 25).some((w) => w.includes("RENAL")); }],
          ["v1.13 Nitrofurantoína fuera de pielonefritis / IVU complicada (fila 53; IDSA 2025): el protocolo no la receta con ningún TFG y avisa que solo va en cistitis no complicada; Alta crónicos con TFG 40 no prellena metformina y trae la nota", () => [75, 40, 25].every((t) => buildProtocolData("ivu", { tfg: t }).items.length === 0) && buildProtocolData("ivu", { tfg: 75 }).guide.includes("cistitis no complicada") && (() => { const d = buildProtocolData("alta", { tfg: 40 }); return !d.items.some((i) => i.key === "metformina") && d.guide.includes("Metformina: si ya la tomaba, máximo 1,000 mg/día") && buildProtocolData("alta", { tfg: 50 }).items.some((i) => i.key === "metformina"); })()],
          ["v1.13 fix1 EHH clásico: con valores de fábrica (cetonas sin marcar) se reconoce; con cetonas positivas y sin acidosis es «EHH con cetosis» en rojo, nunca hiperglucemia amarilla", () => { const a = computeCad(720, 7.36, 20, 4.2, 150, 70, false, false); const b = computeCad(720, 7.36, 20, 4.2, 150, 70, true, false); return a.dx.includes("Hiperosmolar") && a.cls === "danger" && b.dx.includes("EHH con cetosis") && b.cls === "danger" && !document.getElementById("cad-cet").checked; }],
          ["v1.13 fix1 estado mixto: cetonas + acidosis + glucosa ≥600 + osm >300 es «CAD con hiperosmolaridad (estado mixto)» en rojo", () => { const r = computeCad(720, 7.10, 10, 4.2, 150, 70, true, false); return r.dx.includes("estado mixto") && r.cls === "danger"; }],
          ["v1.13 fix1 CAD euglucémica: glucosa 150 + cetonas + pH 7.10 con DM/iSGLT2 es CAD; sin la casilla es aviso rojo, nunca «Hiperglucemia simple»", () => { const a = computeCad(150, 7.10, 12, 4.2, 132, 70, true, false, true); const b = computeCad(150, 7.10, 12, 4.2, 132, 70, true, false, false); return a.dx.includes("CAD") && a.cls === "danger" && b.cls === "danger" && b.dx.includes("glucosa < 200") && !b.dx.includes("Hiperglucemia simple"); }],
          ["CAD dosis insulina IV 70 kg = 7.0 UI/h", () => computeCad(400, 7.20, 12, 4.5, 134, 70, true, false).insRate === "7.0"],
          ["Alteplasa 80 kg = 72 mg (7.2 bolo + 64.8 infusión)", () => { const r = computeRtpa(80); return Math.abs(r.total - 72) < 0.05 && Math.abs(r.bolo - 7.2) < 0.05; }],
          ["Alteplasa respeta tope máximo 90 mg en 120 kg", () => computeRtpa(120).total === 90 && computeRtpa(120).tnk === 25],
          ["IPR arregenerativa (<2)", () => computeIpr(1.0, 22) < 2],
          ["IPR regenerativa (≥2)", () => computeIpr(8.0, 30) >= 2],
          ["Receta BLOQUEA Metformina en TFG <30", () => validateReceta([{ key: "metformina", cant: 1, freq: 12, dias: 30 }], { tfg: 25 }).some((w) => w.includes("RENAL"))],
          ["Receta BLOQUEA Losartán en Hiperkalemia", () => validateReceta([{ key: "losartan", cant: 1, freq: 24, dias: 30 }], { hiperK: true }).some((w) => w.includes("HIPERKALEMIA"))],
          ["Receta BLOQUEA Espironolactona en TFG <30", () => validateReceta([{ key: "espironolactona", cant: 1, freq: 24, dias: 30 }], { tfg: 25 }).some((w) => w.includes("RENAL"))],
          ["Glosario expande CAD y ICFEr", () => expandGlossary("Px con CAD e ICFEr").includes("cetoacidosis diabética") && expandGlossary("ICFEr").includes("fracción de eyección")],
          ["Controlado (tramadol) usa cantidad en letra", () => formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).total.includes("(nueve)")],
          ["Tramadol es Grupo II (LGS art. 245-III/251)", () => MI_DRUGS.tramadol.controlado === "Grupo II" && formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).controlado === "Grupo II"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_mi_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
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
          ["v1.5: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_mi_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Elabora: Dr. X\nIdentificación: 55a M | " + folio + " | cama 3\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "mi") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "mi", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "mi", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_mi_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              stripForAi(nota, [folio]) === RACore.pii.stripForAi(nota, [folio], { profile: "mg" }) && stripForAi(nota, [folio]).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 Tel 4431234567").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 Tel 4431234567", "a4").join() &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.5: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              const verificar = () => {
                const a = detectPii("Tel 4431234567"), b = detectPii("Acidosis metabólica");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_mi_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                computeGaso(7.40, 40, 24, 140, 104, 4.0, 1.0, "agudo").cls === "ok" && computeGaso(7.30, 30, 14, 138, 108, 2.0, 1.0, "agudo").agCorr === 21;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Acidosis metabólica");
              let rl = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { rl = true; }
              return sinNucleo && ra.noVerificado === true && rb.noVerificado === true && rb.length > 0 && rl;
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.6: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt, contents y systemInstruction)", () => {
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
          ["v1.6: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {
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
          ["v1.6: negativo clínico — «TA 120/80, FC 83, J18.9, Madre: DM2, HAS, Rx col. lumbar» llega intacto y la vista previa escapa el HTML", () => {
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
          ["v1.6: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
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
          ["v1.8: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr ni nota) y alergia BL = penicilinas y cefalosporinas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1950-03-04", edad: 74, sexo: "F", folio: "EXP-88123", peso: 70, dx: "EPOC", cr: 1.3, alergias: "sulfas y AINEs", alergiaBL: true, hepato: false, curp: "XXXX500304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "azitromicina", cant: 1, freq: 24, dias: 5, nota: "" }], diag: "EPOC", indic: "", ctx: { tfg: 60, edad: 74, peso: 70, alergiaBL: true, embarazo: false, hepato: false }, proto: "epoc", blocked: false });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1950-03-04|XXXX500304|texto de nota|"folio"|"fnac"|"curp"|"cr"|"nota"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "mi" && b.origen.version === APP_META.version && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.8: items del borrador iguales a lo impreso (sig, dosis, surtir, grupo) y botón deshabilitado si está bloqueada o vacía", () => {
            const its = [{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "con agua" }, { key: "tramadol", cant: 1, freq: 12, dias: 3, nota: "" }, { key: "aas", cant: 1, freq: 24, dias: 30, nota: "" }];
            const ctx = { tfg: NaN, edad: 30, peso: 70, alergiaBL: false, embarazo: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false });
            if (!b || b.items.length !== 3) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it), x = b.items[i], d = MI_DRUGS[it.key];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.catId === it.key && x.ind === it.nota && x.freqH === it.freq && x.dias === it.dias &&
                x.cant === Math.ceil(it.cant * (24 / it.freq) * it.dias) && x.mgToma === (d.mg ? d.mg * it.cant : 0) && x.grupoOrigen === (d.controlado ? "II" : "");
            });
            return iguales && b.items[0].dosis === "2 tabletas (1000 mg)" && b.paciente.tfg === null && b.paciente.nombre === "" &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: its, blocked: true }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }],
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora con el oro único de la Marca 2.0 (v1.9)", () => {
            const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
            const card = cs(".card"), nav = cs(".bottom-nav"), btn = cs(".btn");
            const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
            const wide = window.innerWidth >= 1080;
            return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 &&
              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&
              gold === "#d6a540";
          }],
          ["v1.21 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.21 Study Link 1.0: catálogo MI (12 temas) y sugerencia contextual para cetoacidosis diabética", () => {
            const topics = window.RAStudyLink.getTopics("mi");
            const m = window.RAStudyLink.matchContext("mi", "Cetoacidosis diabética");
            return topics.length === 12 && !!m && m.slug === "cetoacidosis-diabetica" && window.RAStudyLink.buildHref("mi", m.slug) === "../study/#mod=mi&tema=cetoacidosis-diabetica";
          }],
          ["v1.21 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=mi&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.22 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados (#btn-ra-hc-open) y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.22 Historia Clínica NOM-004: perfil mi valida, sincroniza app/exploracion y genera SECCIÓN CLÍNICA", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "mi" }), "mi", { comorbilidades: "DM2 e HTA", cardiopulmonar: "Sin estertores" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "mi", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && /Comorbilidades MI: DM2/.test(doc.app.texto) && /Cardiopulmonar MI: Sin estertores/.test(doc.exploracion.torax) && /SECCIÓN CLÍNICA/.test(txt);
          }],
          ["v1.22 Historia Clínica NOM-004: clave ra_v1_mi_hc aislada con raIsOwn y buildPrintHtml escapa <script>", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "mi" }), "mi", { notas: "<script>alert(1)<\/script>Seguimiento MI" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "mi", window.RAHC);
            return k === "ra_v1_mi_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.23 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.24 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.25 Nota segura: sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev; const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              rxState.items = [{ key: Object.keys(MI_DRUGS)[0], cant: 1, freq: 8, dias: 5, nota: "" }]; rxState.edited = false;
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
          ["v1.26 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["mi"] === "function" && !enLinea;
          }],
          ["v1.27 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.28 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.29 Viaje redondo: «Atender en MI» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "mi",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "azitromicina", cant: 1, freq: 24, dias: 5, nota: "" }], diag: "Prueba", indic: "", ctx: { tfg: 60, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false }, proto: "epoc", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 && !("talla" in nueva) && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.30 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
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
          ["v1.31 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la consulta completa (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "mi", nombre: "MI Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "mi", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "mi" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.32 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar fórmula, protocolo o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.33 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.34 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.35 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.36 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function"; }]
        ];
        return tests;
  }
};
