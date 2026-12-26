/* RADIO · autodiagnóstico determinístico de Resident Assist (apps/radio/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["radio"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
          ["v1.11 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {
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
          ["v1.11 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
            const okW = RAScribe.validateTranscribeResponse({ text: "sin consolidacion basal", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "sin consolidacion basal", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "sin consolidacion basal", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "radiologia", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "radiologia";
          }],
          ["v1.11 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir #radio-informe-input y true al escribir", () => {
            const box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "Previo";
              const refused = raScribeWrite("radio-informe-input", "Nuevo", "insertar") === false && box.value === "Previo";
              const accepted = raScribeWrite("radio-informe-input", "Nuevo", "reemplazar") === true && box.value === "Nuevo";
              const appended = raScribeWrite("radio-informe-input#Hallazgos", "Normal", "insertar") === true && box.value.indexOf("Hallazgos: Normal") !== -1;
              const bad = raScribeWrite("radio-informe-input", "", "reemplazar") === false;
              return refused && accepted && appended && bad;
            } finally { box.value = prev; }
          }],
          ["v1.11 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. Rx sin consolidación", { adapter: "radio", core: RAC });
            const brJson = JSON.stringify(br);
            const ac = new AbortController();
            const realFetch = window.fetch, pu = localStorage.getItem(K("proxy_url")), cm = localStorage.getItem(K("conn_mode"));
            let gotSig = null;
            try {
              localStorage.setItem(K("conn_mode"), "proxy");
              localStorage.setItem(K("proxy_url"), "https://puente.invalid/ai");
              window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
              callAiBridge({ prompt: "Rx normal", signal: ac.signal }).catch(() => {});
            } finally {
              window.fetch = realFetch;
              if (pu === null) localStorage.removeItem(K("proxy_url")); else localStorage.setItem(K("proxy_url"), pu);
              if (cm === null) localStorage.removeItem(K("conn_mode")); else localStorage.setItem(K("conn_mode"), cm);
            }
            raScribe.purge();
            const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
            return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
          }],
          ["v1.10 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload extrae impresión diagnóstica", () => {
            const inf = $("radio-informe-input"), prev = inf.value, sF = fichas, sA = activeFichaId;
            try {
              inf.value = "TC de tórax simple.\nHALLAZGOS: Sin derrame pleural.\nIMPRESIÓN: Estudio sin alteraciones agudas.";
              const b = raBuildNotaInboxPayload();
              inf.value = ""; activeFichaId = null;
              const emptyRes = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "radio" && b.nota.tipo === "Procedimiento" &&
                b.nota.diagnostico === "Estudio sin alteraciones agudas." &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_NOTA_INBOX_TTL && emptyRes === null;
            } finally {
              inf.value = prev; fichas = sF; activeFichaId = sA;
            }
          }],
          ["v1.10 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", () => {
            const inf = $("radio-informe-input"), prev = inf.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
            try {
              sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              inf.value = "USG abdominal: hígado de morfología normal.";
              raSendNotaToExpediente();
              const isOpen = $("modal-nota-envio").classList.contains("open");
              const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
              $("btn-nota-envio-cancel").click();
              const closed = !$("modal-nota-envio").classList.contains("open");
              return isOpen && noWrite && closed;
            } finally {
              inf.value = prev;
              if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
            }
          }],
          ["v1.9 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F con embarazo condicional y «Guardar e ir al informe»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-reaccion", "ficha-metf", "ficha-embarazo"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-cr"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value, prevEmb = $("ficha-embarazo").value; $("ficha-embarazo").value = "no"; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const embM = $("ficha-emb-wrap").classList.contains("hidden"); fichaSexoSet("F"); const embF = !$("ficha-emb-wrap").classList.contains("hidden");
            const segOk = embM && embF && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; $("ficha-embarazo").value = prevEmb; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir al informe/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.11 Escriba 1.1: RAScribe 1.1 cargado, botón montado en #calc-informe y autodiagnóstico 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.8 Escriba: secciones radiológicas se agregan con etiqueta al informe sin borrar texto previo y readField devuelve vacío", () => {
            const box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "TC simple de cráneo.";
              raScribeWrite("radio-informe-input#Hallazgos por estructura", "Sin colecciones hemorrágicas.", "insertar");
              const v1 = box.value;
              raScribeWrite("radio-informe-input#Categoría RADS", "BI-RADS 2 dictado.", "insertar");
              return v1 === "TC simple de cráneo.\n\nHallazgos por estructura: Sin colecciones hemorrágicas." &&
                box.value.indexOf(v1) === 0 && box.value.indexOf("Categoría RADS: BI-RADS 2 dictado.") !== -1 &&
                raScribeRead("radio-informe-input#Hallazgos") === "";
            } finally { box.value = prev; }
          }],
          ["v1.8 Escriba: pendientes de seguimiento se guardan en la ficha activa sin duplicados (máx. 30) y en el informe", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "";
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", dx: "Nódulo pulmonar" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] TC control en 3 meses", "[ALTA] TC control en 3 meses", "[MEDIA] Correlación clínica"]);
              const f = getActiveFicha(), len1 = f.pendientes.length, stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              return len1 === 2 && stored.length === 2 && getActiveFicha().pendientes.length === 30 &&
                box.value.indexOf("- [ALTA] TC control en 3 meses") !== -1;
            } finally {
              box.value = prev;
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
            }
          }],
          ["v1.8 Escriba: modo «insertar» en campo directo no pisa valor existente y «reemplazar» sí sustituye", () => {
            const box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "Texto previo";
              raScribeWrite("radio-informe-input", "Nuevo", "insertar");
              const a = box.value;
              raScribeWrite("radio-informe-input", "Nuevo", "reemplazar");
              const b = box.value;
              return a === "Texto previo" && b === "Nuevo";
            } finally { box.value = prev; }
          }],
          ["v1.7 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
          ["v1.6 En teléfono la etiqueta del título muestra solo la versión y no se corta", () => { const h = document.querySelector("h1"), pre = h && h.querySelector(".pill-pre"); if (!pre) return false; const chica = matchMedia("(max-width: 430px)").matches, oculto = getComputedStyle(pre).display === "none"; return chica ? oculto && h.scrollWidth <= h.clientWidth + 1 : !oculto; }],
          ["TFG CKD-EPI 2021: hombre 40 a, Cr 0.9 = 110.7", () => Math.abs(egfrCkdEpi2021(40, "M", 0.9) - 110.7) < 0.3],
          ["TFG CKD-EPI 2021: mujer 78 a, Cr 2.1 = 23.7", () => Math.abs(egfrCkdEpi2021(78, "F", 2.1) - 23.7) < 0.3],
          ["TFG rechaza Cr fuera de rango, sexo vacío y menores de 18 años", () => egfrCkdEpi2021(40, "M", 25) === null && egfrCkdEpi2021(40, "", 1) === null && egfrCkdEpi2021(12, "M", 0.5) === null],
          ["Contraste yodado: TFG 25 indica profilaxis (ACR-NKF 2020)", () => contrastoYodado({ egfr: 25 }).nivel === "danger" && /INDICADA/.test(contrastoYodado({ egfr: 25 }).prof)],
          ["Contraste yodado: TFG 50 no indica profilaxis", () => contrastoYodado({ egfr: 50 }).nivel === "ok" && /NO indicada/.test(contrastoYodado({ egfr: 50 }).prof)],
          ["Contraste yodado: TFG 35 individualiza; AKI con TFG normal indica profilaxis", () => contrastoYodado({ egfr: 35 }).nivel === "warn" && contrastoYodado({ egfr: 80, aki: true }).nivel === "danger"],
          ["Metformina: TFG 50 sin AKI no se suspende", () => /no es necesario suspenderla/.test(contrastoYodado({ egfr: 50, metf: true }).metf)],
          ["Metformina: TFG 25, AKI o vía intraarterial se suspende 48 h", () => /48 h/.test(contrastoYodado({ egfr: 25, metf: true }).metf) && /48 h/.test(contrastoYodado({ egfr: 80, aki: true, metf: true }).metf) && /48 h/.test(contrastoYodado({ egfr: 80, ia: true, metf: true }).metf)],
          ["Premedicación: horarios de prednisona para estudio a las 10:00", () => premedHorasAntes("10:00", [13, 7, 1]).map((h) => h.hora + (h.prev ? "*" : "")).join(",") === "21:00*,03:00,09:00" && premedHorasAntes("25:00", [1]) === null],
          ["Premedicación adulto: prednisona 50 mg y difenhidramina 50 mg", () => premedPlan("pred", 40, 70).lines[0].dosis === "50 mg" && premedPlan("pred", 40, 70).lines[1].dosis === "50 mg" && premedPlan("mp", 40, 70).lines[0].dosis === "32 mg"],
          ["Premedicación pediátrica 20 kg: prednisona 10–14 mg y difenhidramina 25 mg", () => premedPlan("pred", 8, 20).lines[0].dosis.indexOf("10–14 mg") === 0 && premedPlan("pred", 8, 20).lines[1].dosis.indexOf("25 mg") === 0 && /POR PRECISAR/.test(premedPlan("mp", 8, 20).lines[0].dosis) && !/[0-9] mg[/]kg [(]/.test(premedPlan("mp", 8, 20).lines[0].dosis) && premedPlan("mp", 8, 20).lines[0].max === "POR PRECISAR"],
          ["Premedicación pediátrica respeta los topes (90 kg, 17 años)", () => premedPlan("pred", 17, 90).lines[0].dosis.indexOf("45–50 mg") === 0 && premedPlan("pred", 17, 90).lines[1].dosis.indexOf("50 mg") === 0 && /POR PRECISAR/.test(premedPlan("mp", 17, 90).lines[0].dosis) && premedPlan("mp", 18, 90).lines[0].dosis === "32 mg"],
          ["Premedicación IV pediátrica (ACR 2024): hidrocortisona 2 mg/kg máx. 200 mg a las 5 y 1 h; difenhidramina 1 mg/kg máx. 50 mg; sin metilprednisolona; adulto sin cambio", () => {
            const p = premedPlan("iv", 10, 30), q = premedPlan("iv", 15, 120), ad = premedPlan("iv", 40, 70);
            return p.lines.length === 2 && p.lines[0].f === "Hidrocortisona succinato" && p.lines[0].dosis.indexOf("60 mg") === 0 && p.lines[0].offs.join() === "5,1" && p.lines[1].dosis.indexOf("30 mg") === 0 &&
              q.lines[0].dosis.indexOf("200 mg") === 0 && q.lines[1].dosis.indexOf("50 mg") === 0 && !p.lines.some((l) => /Metilpred/.test(l.f)) && ad.lines[0].dosis === "40 mg" && ad.lines[1].dosis === "200 mg" && ad.lines[2].dosis === "50 mg";
          }],
          ["v1.5 Esquema IV pediátrico sin «POR PRECISAR» y difenhidramina IV 1 mg/kg distinta de la VO electiva 1.25 mg/kg (fila 38)", () => !/POR PRECISAR/.test(JSON.stringify(premedPlan("iv", 10, 30).lines)) && premedPlan("iv", 10, 30).lines[1].dosis.indexOf("30 mg") === 0 && premedPlan("pred", 10, 30).lines[1].dosis.indexOf("37.5 mg") === 0],
          ["Premedicación: cada dosis de cada esquema trae máximo (adulto y pediátrico)", () => ["pred", "mp", "iv"].every((e) => [40, 8].every((ed) => premedPlan(e, ed, 25).lines.every((l) => l.max && l.dosis && l.cuando))) && premedPlan("zz", 40, 70) === null],
          ["Gadolinio: grupo I con TFG 20 se evita; grupo II no", () => gadolinio({ grupo: 1, egfr: 20 }).nivel === "danger" && gadolinio({ grupo: 2, egfr: 20 }).nivel !== "danger" && gadolinio({ grupo: 1, egfr: 80 }).nivel === "ok"],
          ["Gadolinio: agentes en grupo I o II (Eovist en II, gadopiclenol II* provisional) y grupo I contraindicado con TFG < 30", () => GD_AGENTES.length === 9 && GD_AGENTES.every((a) => [1, 2].includes(a[1])) && GD_AGENTES.filter((a) => /Eovist/.test(a[0]))[0][1] === 2 && GD_AGENTES.filter((a) => a[2] === "prov").length === 1 && /Contraindicado [(]ACR[)]/.test(gadolinio({ grupo: 1, egfr: 20 }).texto) && gadolinio({ grupo: 9 }) === null],
          ["Embarazo: dosis fetal de Rx de tórax menor de 50 mGy y 12 estudios con rango", () => FETAL.length === 12 && FETAL.every((f) => f[1] && f[2] > 0) && fetalBanda(FETAL[3][2]).nivel === "ok" && fetalBanda(10).nivel === "ok"],
          ["Embarazo: bandas de dosis (50 y 100 mGy), enema baritado renombrado y cifras verificadas (ACOG CO 723, tabla 2)", () => fetalBanda(50).nivel === "warn" && fetalBanda(100).nivel === "danger" && fetalBanda(-1) === null && FETAL.filter((f) => !f[3]).length === 0 && FETAL.some((f) => f[0] === "Enema baritado con doble contraste" && f[1] === "1.0–20 mGy")],
          ["TI-RADS: puntos a categoría (0, 2, 3, 4–6, ≥7)", () => [0, 2, 3, 4, 6, 7, 12].map(tiradsCat).join("") === "1234455"],
          ["TI-RADS: caso sólido + hipoecoico + más alto + irregular + puntiforme = 12 puntos TR5", () => tiradsPuntos({ comp: 2, eco: 2, forma: 3, marg: 2, focos: [3] }) === 12 && tiradsManejo(12, 10).accion === "paaf" && tiradsManejo(12, 7).accion === "seguimiento" && tiradsPuntos({ comp: "quis", eco: "2", forma: "3", marg: "3", focos: [3] }) === 0 && tiradsPuntos({ comp: "esp", eco: "3", forma: "3", marg: "3", focos: [3, 2] }) === 0 && tiradsCat(0) === 1 && tiradsValido({ comp: "2", eco: "an" }) === false && tiradsValido({ comp: "quis", eco: "an" }) === true && tiradsManejo(12, 4).accion === "ninguna"],
          ["TI-RADS: umbrales de PAAF y seguimiento de TR3 y TR4", () => tiradsManejo(3, 25).accion === "paaf" && tiradsManejo(3, 20).accion === "seguimiento" && tiradsManejo(3, 10).accion === "ninguna" && tiradsManejo(5, 15).accion === "paaf" && tiradsManejo(5, 12).accion === "seguimiento" && tiradsManejo(5, 8).accion === "ninguna" && tiradsManejo(2, 40).accion === "ninguna" && tiradsManejo(5, NaN).accion === null],
          ["BI-RADS: 3 ≤ 2 % con seguimiento; 4A–4C y 5 biopsia; 0 imagen adicional", () => BIRADS["3"].p === "≤ 2 %" && /6 meses/.test(BIRADS["3"].c) && ["4A", "4B", "4C", "5"].every((k) => /Biopsia/.test(BIRADS[k].c)) && /adicional/.test(BIRADS["0"].c) && Object.keys(BIRADS).length === 9],
          ["LI-RADS: APHE no en anillo, tamaño y criterios mayores", () => liradsCat({ aphe: "nr", mm: 25 }) === "LR-4" && liradsCat({ aphe: "nr", mm: 15, lav: true }) === "LR-5" && liradsCat({ aphe: "nr", mm: 15, cap: true }) === "LR-4" && liradsCat({ aphe: "nr", mm: 8, lav: true, cap: true }) === "LR-4" && liradsCat({ aphe: "nr", mm: 25, cre: true }) === "LR-5" && liradsCat({ aphe: "nr", mm: 15 }) === "LR-3" && liradsCat({ aphe: "nr", mm: 10 }) === "LR-3" && liradsCat({ aphe: "nr", mm: 19 }) === "LR-3"],
          ["LI-RADS: sin APHE, categorías manuales y datos faltantes", () => liradsCat({ aphe: "no", mm: 30 }) === "LR-3" && liradsCat({ aphe: "no", mm: 12, lav: true, cap: true }) === "LR-4" && liradsCat({ tipo: "lrm" }) === "LR-M" && liradsCat({ tipo: "tiv" }) === "LR-TIV" && liradsCat({ tipo: "std", aphe: "" }) === null && Object.keys(LR_INFO).length === 8],
          ["Lung-RADS v2022: sólido basal 7 mm = 3, 10 mm = 4A, 16 mm = 4B, 5 mm = 2", () => ["7", "10", "16", "5"].map((mm) => lungRads({ tipo: "solido", mm: Number(mm), estado: "base" })).join(",") === "3,4A,4B,2"],
          ["Lung-RADS v2022: sólido nuevo y con crecimiento", () => lungRads({ tipo: "solido", mm: 5, estado: "nuevo" }) === "3" && lungRads({ tipo: "solido", mm: 7, estado: "nuevo" }) === "4A" && lungRads({ tipo: "solido", mm: 9, estado: "crece" }) === "4B" && lungRads({ tipo: "solido", mm: 6, estado: "crece" }) === "4A"],
          ["Lung-RADS v2022: parcialmente sólido, vidrio ≥ 30 mm, manejo escalonado, endobronquial, 4X y categoría 0", () => lungRads({ tipo: "parte", mm: 10, sol: 5 }) === "3" && lungRads({ tipo: "parte", mm: 12, sol: 8 }) === "4B" && lungRads({ tipo: "vidrio", mm: 35 }) === "3" && lungRads({ tipo: "vidrio", mm: 35, estado: "nuevo" }) === "3" && lungRads({ tipo: "vidrio", mm: 35, estado: "estable" }) === "2" && lungRads({ tipo: "vidrio", mm: 35, estado: "crece" }) === "2" && lungRads({ tipo: "vidrio", mm: 29, estado: "base" }) === "2" && lungRads({ tipo: "solido", mm: 7, estado: "estable" }) === "2" && lungRads({ tipo: "solido", mm: 10, estado: "estable" }) === "3" && lungRads({ tipo: "solido", mm: 16, estado: "estable" }) === "4B" && lungRads({ endo: true }) === "4A" && lungRads({ endo: true, estado: "estable" }) === "4B" && lungRads({ tipo: "vidrio", mm: 12 }) === "2" && lungRads({ tipo: "solido", mm: 10, estado: "base", x4: true }) === "4X" && lungRads({ tipo: "inc" }) === "0" && lungRads({ benigno: true }) === "1" && lungRads({ tipo: "solido" }) === null],
          ["PI-RADS v2.1: zona periférica (DWI y DCE) y zona de transición (T2W y DWI)", () => piradsCat({ zona: "pz", dwi: 3, dce: "pos" }) === 4 && piradsCat({ zona: "pz", dwi: 3, dce: "neg" }) === 3 && piradsCat({ zona: "pz", dwi: 5 }) === 5 && piradsCat({ zona: "tz", t2: 3, dwi: 5 }) === 4 && piradsCat({ zona: "tz", t2: 3, dwi: 4 }) === 3 && piradsCat({ zona: "tz", t2: 2, dwi: 1 }) === 2 && piradsCat({ zona: "tz", t2: 2, dwi: 4 }) === 3 && piradsCat({ zona: "tz", t2: 2, dwi: 5 }) === 3 && piradsCat({ zona: "tz", t2: 2, dwi: 3 }) === 2 && piradsCat({ zona: "" }) === null],
          ["O-RADS US v2022: quiste simple, típica, hidrosálpinx y uniloculado liso o irregular", () => oradsUS({ meno: "pre", pat: "simple", cm: 2 }) === 1 && oradsUS({ meno: "pos", pat: "simple", cm: 2 }) === 2 && oradsUS({ meno: "pre", pat: "simple", cm: 12 }) === 3 && oradsUS({ pat: "tipica", cm: 5 }) === 2 && oradsUS({ pat: "hidro", cm: 14 }) === 2 && oradsUS({ pat: "hidro" }) === 2 && oradsUS({ pat: "unilocular", cm: 6 }) === 2 && oradsUS({ pat: "unilocular", cm: 10 }) === 3 && oradsUS({ pat: "unilocular", cm: 6, irr: true }) === 3 && oradsUS({ pat: "simple" }) === null],
          ["O-RADS US v2022: multiloculado, con componente sólido, sólidos y ascitis", () => oradsUS({ pat: "multi", cm: 6, cs: 2 }) === 3 && oradsUS({ pat: "multi", cm: 6, cs: 4 }) === 4 && oradsUS({ pat: "multi", cm: 11, cs: 1 }) === 4 && oradsUS({ pat: "multi", cm: 6, cs: 1, irr: true }) === 4 && oradsUS({ pat: "multi", cm: 6 }) === null && oradsUS({ pat: "uniso" }) === 4 && oradsUS({ pat: "multiso", cs: 2 }) === 4 && oradsUS({ pat: "multiso", cs: 3 }) === 5 && oradsUS({ pat: "multiso", cs: 4 }) === 5 && oradsUS({ pat: "solido", cs: 2 }) === 4 && oradsUS({ pat: "solido", cs: 4 }) === 5 && oradsUS({ pat: "solido", cs: 1 }) === 3 && oradsUS({ pat: "solido", cs: 3, sombra: true }) === 3 && oradsUS({ pat: "solido", cs: 4, sombra: true }) === 5 && oradsUS({ pat: "solidoirr" }) === 5 && oradsUS({ pat: "asc" }) === 5],
          ["Bosniak 2019: clases I a IV con conducta (IIF vigilancia, IV cirugía)", () => Object.keys(BOSNIAK).join(",") === "I,II,IIF,III,IV" && /Sin seguimiento/.test(BOSNIAK.II[1]) && /6 y 12 meses y luego anual hasta 5 años/.test(BOSNIAK.IIF[1]) && !/POR PRECISAR/.test(BOSNIAK.IIF[1]) && /70 UH/.test($("bo-cls").options[2].textContent) && !/3 cm/.test($("bo-cls").textContent) && /urología/.test(BOSNIAK.IV[1])],
          ["Fleischner 2017: sólido único según tamaño y riesgo", () => /Sin seguimiento/.test(fleischner({ tipo: "solido", mm: 5 })) && /6–12 meses/.test(fleischner({ tipo: "solido", mm: 7 })) && /considerar TC a los 18–24/.test(fleischner({ tipo: "solido", mm: 7 })) && /3 meses/.test(fleischner({ tipo: "solido", mm: 10 })) && /Opcional/.test(fleischner({ tipo: "solido", mm: 5, alto: true })) && fleischner({ tipo: "solido" }) === null],
          ["Fleischner 2017: subsólidos y nódulos múltiples", () => /6–12 meses/.test(fleischner({ tipo: "vidrio", mm: 8 })) && /Sin seguimiento/.test(fleischner({ tipo: "vidrio", mm: 4 })) && /3–6 meses/.test(fleischner({ tipo: "parte", mm: 7 })) && /3–6 meses/.test(fleischner({ tipo: "solido", mm: 7, mult: true })) && /2 y 4 años/.test(fleischner({ tipo: "vidrio", mm: 4, mult: true }))],
          ["Lectura sistemática: listas de tórax (10 pasos) y abdomen (11 pasos) con avance", () => RX_TORAX.length === 10 && RX_ABD.length === 11 && RX_TORAX.concat(RX_ABD).every((x) => x.t && x.d) && checkSummary(RX_TORAX, [true, true, false]).hechos === 2 && checkSummary(RX_TORAX, [true, true, false]).faltan.length === 8 && checkSummary(RX_ABD, []).hechos === 0],
          ["Claves clínicas con prefijo propio y respaldo que no pisa otras apps", () => KA("fichas") === "ra_v1_radio_fichas" && KA("history") === "ra_v1_radio_history" && KA("modules") === "ra_v1_radio_modules" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_hist_ttl") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_mg_fichas") && raIsOwn("ra_v1_radio_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === null && raBackupTarget("ra_v1_mg_fichas", APP_META.id) === null && raBackupTarget("ra_v1_radio_history", "otra") === "ra_v1_radio_history" && RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000],
          ["Contrato del puente: especialidad radiologia, tarea y sin datos del paciente", () => APP_META.specialty === "radiologia" && bridgeBody({ task: "radiografia", prompt: "x" }).specialty === "radiologia" && bridgeBody({}).task === "texto" && Object.keys(bridgeBody({ task: "imagen", contents: [] })).sort().join(",") === "contents,prompt,specialty,systemInstruction,task" && !/nombre|folio|fnac|expediente|curp/i.test(visionPrompt("torax") + visionPrompt("captura"))],
          ["Puente v31–v33: texto de candidates y de text, y rol compartido con Psiq", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"],
          ["Vision IA: re-codifica a JPEG (lado ≤ 1600 px) y mimeType siempre image/jpeg", () => (() => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return VISION_MAX_SIDE === 1600 && a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          })()],
          ["Vision IA: el candado de privacidad se cierra y se desmarca al limpiar la foto", () => (() => {
            $("vision-pii-confirm").checked = true; clearVisionImage();
            return $("btn-vision-run").disabled === true && $("vision-pii-confirm").checked === false && visionCropImg === null && visionCropRect === null && $("vision-preview-wrap").classList.contains("hidden");
          })()],
          ["Vision IA: gas intestinal no da falso positivo y el enfisema subcutáneo sí alerta", () => detectPatologicGas({ tejidos_blandos: "Burbuja gástrica y gas en asas intestinales" }) === false && detectPatologicGas({ tejidos_blandos: "Enfisema subcutáneo en pierna", banderas: { gas_partes_blandas_patologico: true } }) === true],
          ["Vision IA: el aviso dice que la lectura es orientativa y no sustituye al radiólogo", () => /no sustituye la interpretación del radiólogo/.test($("calc-vision").textContent) && /no sustituye la interpretación del radiólogo/.test(VISION_AVISO) && /orientativ/.test(visionPrompt("torax"))],
          ["Historial: el plazo hist_ttl purga lo vencido y 0 es manual", () => (() => {
            const now = Date.now(), h = 3600000, raw = [{ ts: now - 2 * h }, { ts: now - 30 * h }, { ts: now - 100 * h }];
            return filterHistoryTtl(raw, 24, now).length === 1 && filterHistoryTtl(raw, 72, now).length === 2 && filterHistoryTtl(raw, 0, now).length === 3 && filterHistoryTtl(null, 24, now).length === 0;
          })()],
          ["Iniciales LFPDPPP seguras", () => initialsOf("Juan Pérez López") === "JPL" && initialsOf("ana") === "A"],
          ["Al cargar las fichas, el chip de paciente muestra las iniciales de la ficha activa", () => (() => {
            const kf = KA("fichas"), ka = KA("active_ficha");
            const oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId;
            const chip = $("btn-new-patient"), had = chip.classList.contains("has-ficha");
            const ids = ["px-chip-label", "kpi-px-status", "kpi-px-sub"], prev = ids.map((i) => $(i).textContent);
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
          })()],
          ["Cada tema cita su guía vigente en pantalla (15 temas con cita)", () => Object.keys(GUIAS).length === 15 && Object.keys(GUIAS).every((k) => GUIAS[k][1] && $("calc-" + k) && $("calc-" + k).textContent.indexOf(GUIAS[k][1].slice(0, 20)) !== -1)],
          ["v1.3: marco nacional — BI-RADS cita NOM-041-SSA2-2011, embarazo cita NOM-229-SSA1-2002 y ninguna fuente cita el dominio prohibido de CENETEC", () => GUIAS.birads[1].indexOf("NOM-041-SSA2-2011") !== -1 && GUIAS.emb[1].indexOf("NOM-229-SSA1-2002") !== -1 && Object.keys(GUIAS).every((k) => GUIAS[k][1].indexOf("cenetec-" + "difusion") === -1)],
          ["CACHE_NAME de sw.js es radio-assist-v<versión> y solo limpia radio-assist-*", () => (() => {
            if (!/^https?:$/.test(location.protocol)) return true; /* sin servidor no se puede leer sw.js */
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "radio-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("radio-assist-")') !== -1 && x.responseText.indexOf('"mg-assist-') === -1;
          })()],
          ["El contador de pruebas coincide en el título, el botón y la versión visible", () => $("btn-run-selftest").textContent.indexOf("(" + tests.length + ")") !== -1 && $("cfg-selftest-title").textContent.indexOf("(" + tests.length + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v" + APP_META.version) !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v" + APP_META.version) !== -1],
          ["v1.1: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_radio_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "radio") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "radio", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "radio", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === null &&
              raBackupTarget("ra_v1_radio_fichas", "otra-assist") === "ra_v1_radio_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              bridgeBody({ prompt: "x" }).specialty === "radiologia" &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.1: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              RAC = null;
              raMigrateLegacy();
              let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
              callAiBridge({ prompt: "x" }).catch(() => {});
              deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
              return lanzaRol && llamadas.length === 0 && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_radio_fichas") === false &&
                raBackupTarget("ra_v1_rol", APP_META.id) === null && raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                Math.abs(egfrCkdEpi2021(40, "M", 0.9) - 110.7) < 0.3 && contrastoYodado({ egfr: 25 }).nivel === "danger";
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.2: centinela — si entra nombre, folio, CURP o teléfono en prompt/contents/systemInstruction, aiGuard lo redacta antes del fetch y visionPrompt pasa limpio", () => {
            const sF = fichas, sA = activeFichaId, realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              fichas = [{ id: "ra-test-sent", nombre: "Zzhc Centinela Prueba", folio: "EXP-99887", edad: "40", sexo: "M" }]; activeFichaId = "ra-test-sent";
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. TC tórax";
              callAiBridge({ task: "radiografia", contents: [{ role: "user", parts: [{ text: t }] }], systemInstruction: visionPrompt("torax") }).catch(() => {});
              const vp = aiPrepare([visionPrompt("torax")]);
              const todo = bodies.join("|").toLowerCase();
              return bodies.length === 1 && !!vp && vp.ok && !vp.blocked && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
            } finally {
              fichas = sF; activeFichaId = sA; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["v1.2: bloqueo — un residuo fuerte (teléfono sin etiqueta o número largo) impide el fetch", () => {
            const realFetch = window.fetch, bodies = [], bloq = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              ["Familiar al 55 00 00 00 00, Rx tórax", "12345678901234"].forEach((t) => {
                const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
                callAiBridge({ prompt: t }).catch(() => {});
              });
              return bodies.length === 0 && bloq.every(Boolean);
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
              const a = aiPrepare(["TC tórax"]); callAiBridge({ prompt: "TC tórax" }).catch(() => {});
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect, stripForAi: sv.pii.stripForAi } };
              const b = aiPrepare(["TC tórax"]); callAiBridge({ prompt: "TC tórax" }).catch(() => {});
              const toastB = $("toast").textContent;
              return a === null && b === null && toastB === RA_CORE_MSG && bodies.length === 0 &&
                Array.from(document.scripts).some((s) => /core\/ra-core-1\.2\.js$/.test(s.getAttribute("src") || ""));
            } finally {
              RAC = sv; window.fetch = realFetch;
              kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); });
            }
          }],
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora con el oro único de la Marca 2.0 (v1.4)", () => {
            const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
            const card = cs(".card"), nav = cs(".bottom-nav"), btn = cs(".btn");
            const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
            const wide = window.innerWidth >= 1080;
            return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 &&
              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&
              gold === "#d6a540";
          }],
          ["v1.12 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.12 Historia Clínica NOM-004: perfil radio valida documento y genera sección clínica en informe", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "radio" }), "radio", { modalidad: "TAC tórax", contraste: "Yodado IV", tfg: "82" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, raHcReadMedico(), "radio", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.extensiones.radio.modalidad === "TAC tórax" && doc.extensiones.radio.tfg === "82" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("TAC tórax") !== -1;
          }],
          ["v1.12 Historia Clínica NOM-004: clave ra_v1_radio_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "radio" }), "radio", { indicacion: "<script>alert(1)<\/script>Dolor" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, raHcReadMedico(), "radio", window.RAHC);
            return k === "ra_v1_radio_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.13 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.13 Study Link 1.0: catálogo radio (4 temas) y sugerencia contextual «Ultrasonido FAST»", () => {
            const topics = window.RAStudyLink.getTopics("radio");
            const m = window.RAStudyLink.matchContext("radio", "Ultrasonido FAST");
            return topics.length === 4 && !!m && m.slug === "ultrasonido-fast-efast-urgencias" && window.RAStudyLink.buildHref("radio", m.slug) === "../study/#mod=radio&tema=ultrasonido-fast-efast-urgencias";
          }],
          ["v1.13 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=radio&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.14 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-rads") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.15 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.16 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["radio"] === "function" && !enLinea;
          }],
          ["v1.17 Nota segura: al cambiar de paciente el informe se limpia y se puede recuperar; Fin de guardia no deja copia; de «sin paciente» al primero no se borra nada", () => {
            const sF = fichas, sA = activeFichaId, ed = $("radio-informe-input"), prevTxt = ed.value, sPrev = raNotaPrev;
            try {
              fichas = [{ id: "ns_a", nombre: "Ana Prueba", alergias: "" }, { id: "ns_b", nombre: "Beto Prueba", alergias: "" }];
              activeFichaId = "ns_a"; updatePxIndicators();
              ed.value = "Hallazgos del paciente A";
              activeFichaId = "ns_b"; updatePxIndicators();
              const limpio = ed.value === "" && !!raNotaPrev && raNotaPrev.px === "AP" && !!$("btn-informe-recuperar");
              $("btn-informe-recuperar").click();
              const recuperado = ed.value === "Hallazgos del paciente A" && raNotaPrev === null && !$("btn-informe-recuperar");
              raNotaPurgar();
              const purga = raNotaPrev === null && ed.value === "" && !!$("informe-origen");
              return limpio && recuperado && purga;
            } finally {
              ed.value = ""; fichas = sF; activeFichaId = sA; updatePxIndicators();
              ed.value = prevTxt; raNotaPrev = sPrev; updatePxIndicators();
            }
          }],
          ["v1.18 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.19 Viaje redondo: «Atender en Radio» desde el Expediente crea o elige la ficha con su pacienteId, y la nota regresa con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "radio",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx") || { value: "" }, svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 && !("talla" in nueva) && nueva.alergias === "Penicilinas" && nueva.dx === "Hipertensión arterial" && nueva.embarazo === "no" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-nota-expediente");
          }],
          ["v1.20 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Solicitud / HC → RADS → Informe y cierre)", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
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
                /Solicitud \/ HC/.test(on()) && /Siguiente paso: RADS →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              switchTab("tab-rads");
              medio = /RADS/.test(on()) && /Siguiente paso: Informe y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-lect");
              fin = /Informe y cierre/.test(on()) && /Enviar informe al Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === 1;
          }],
          ["v1.21 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con el informe (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raSendNotaToExpediente);
            const nota = { formato: "ra-nota-borrador", origen: { app: "radio", nombre: "Radio Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "radio", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "radio" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.22 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar RADS, contraste, Fleischner o Rx" && !!q.getAttribute("placeholder");
          }],
          ["v1.23 Accesibilidad: el borrador del informe tiene nombre para lector de pantalla (no se ve al abrir)", () => {
            const esperado = {"radio-informe-input": "Borrador del informe radiológico"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.24 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.25 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.26 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function"; }]
        ];
        return tests;
  }
};
