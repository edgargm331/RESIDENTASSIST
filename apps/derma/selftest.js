/* DERMA · autodiagnóstico determinístico de Resident Assist (apps/derma/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["derma"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
          ["v1.7 Escriba 1.1: consentimiento previo sin botón de grabar antes, Psiq audio apagado por defecto y Pedi tutor", () => {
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
          ["v1.7 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
            const okW = RAScribe.validateTranscribeResponse({ text: "dermatosis diseminada", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "dermatosis diseminada", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "dermatosis diseminada", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "dermatologia", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "dermatologia";
          }],
          ["v1.7 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {
            const fc = $("nv-fc"), pFc = fc.value;
            try {
              fc.value = "88";
              const refused = raScribeWrite("nv-fc", "72", "insertar") === false && fc.value === "88";
              const accepted = raScribeWrite("nv-fc", "72", "reemplazar") === true && fc.value === "72";
              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;
              return refused && accepted && bad;
            } finally { fc.value = pFc; }
          }],
          ["v1.7 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "derma", core: RAC });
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
          ["v1.6 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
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
                /^nb_/.test(b.id) && b.origen.app === "derma" && b.nota.diagnostico === "Padecimiento de prueba" &&
                b.nota.cie10 === "Z00.0" && b.nota.signos.ta === "118/76" && b.nota.signos.fc === "74" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
          ["v1.6 Expediente: raSendNotaToExpediente abre #modal-receta-envio sin escribir sessionStorage hasta confirmar", () => {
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
          ["v1.5 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F con embarazo condicional y «Guardar e ir a la nota»", () => {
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
          ["v1.7 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.4 Escriba: secciones (incluidas las de Derma) se agregan con etiqueta sin borrar la nota; vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Dermatosis pruriginosa.";
              raScribeWrite("nota-input#Topografía y distribución", "Pliegues antecubitales simétricos.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#SCQ / Nikolsky / mucosas", "Mucosas libres, Nikolsky negativo.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Emoliente diario.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "78 lpm", "insertar"); const okFc = fc.value === "78";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "78";
              raScribeWrite("nv-ta", "TA 120 / 80 mmHg", "insertar");
              return v1 === "Dermatosis pruriginosa.\n\nTopografía y distribución: Pliegues antecubitales simétricos." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nSCQ / Nikolsky / mucosas: Mucosas libres, Nikolsky negativo.".length) === "\n\nSCQ / Nikolsky / mucosas: Mucosas libres, Nikolsky negativo." &&
                v3 === "Plan: Emoliente diario." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && ta.value === "120/80";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.4 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "42", sexo: "F", dx: "Psoriasis" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] Biopsia en sacabocado", "[ALTA] Biopsia en sacabocado", "[MEDIA] Perfil hepático"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] Biopsia en sacabocado", "[MEDIA] Perfil hepático"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] Biopsia en sacabocado; [MEDIA] Perfil hepático") !== -1;
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
              $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
          }],
          ["v1.4 Escriba: «Agregar al final» no pisa valores (FC conserva 90; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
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
          ["v1.3 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
          ["v1.2 Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-output")],
          ["Renal adulto CG 40a 70kg Cr 0.9 M", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2],
          ["Renal adulto mujer factor 0.85", () => Math.abs(computeRenal(78, 55, 160, 2.1, "F").crcl - 19.16) < 0.3],
          ["Renal CKD-EPI 2021 G1 sano", () => computeRenal(40, 70, 170, 0.9, "M").egfr > 95],
          ["Renal pediátrico Schwartz 100cm Cr 0.5", () => Math.abs(computeRenal(4, 16, 100, 0.5, "M").egfr - 82.6) < 0.2],
          ["Renal pediátrico exige talla", () => !computeRenal(5, 18, NaN, 0.5, "M").valid],
          ["Renal rechaza Cr fuera de rango", () => !computeRenal(40, 70, 170, 25, "M").valid],
          ["PediDose tope máximo adulto respetado", () => pediDose(40, 50, 1000) === 1000],
          ["PediDose cálculo proporcional 10kg x 15", () => pediDose(10, 15, 500) === 150],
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
          ["Claves con prefijo: propias ra_v1_derma_ y compartidas con los nombres de CLAUDE.md", () => KA("fichas") === "ra_v1_derma_fichas" && KA("history") === "ra_v1_derma_history" && K("theme") === "ra_v1_theme" && K("hist_ttl") === "ra_v1_hist_ttl" && K("rol") === "ra_v1_rol" && K("med_cedula") === "ra_v1_med_cedula" && raIsOwn(KA("modules")) && !raIsShared(KA("fichas"))],
          ["Ninguna clave de localStorage sin prefijo ra_v1_ en el código", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), re = /localStorage\.(?:get|set|remove)Item\(\s*"([^"]*)"/g;
            let m, n = 0, bad = 0;
            while ((m = re.exec(src))) { n++; if (m[1].indexOf("ra_v1_") !== 0) bad++; }
            return n >= 1 && bad === 0;
          }],
          ["Vision IA: la foto nunca queda en localStorage y el aviso pide recortar", () => {
            const sinFoto = Object.keys(localStorage).every((k) => String(localStorage.getItem(k)).indexOf("data:image") === -1);
            return sinFoto && $("modal-vision-crop").textContent.indexOf("Recorta") !== -1 && document.querySelector('[data-mod="ia-vision"]').textContent.indexOf("recortarla") !== -1;
          }],
          ["sw.js: CACHE_NAME derma-assist-v + versión y limpia solo cachés derma-assist-", () => {
            if (location.protocol !== "http:" && location.protocol !== "https:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "derma-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("derma-assist-")') !== -1 && x.responseText.indexOf('startsWith("mg') === -1;
          }],
          ["Contador de pruebas igual en el título, el botón y la lista", () => {
            const b = $("btn-run-selftest").textContent.match(/\((\d+)\)/), h = $("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/);
            return !!b && !!h && Number(b[1]) === tests.length && Number(h[1]) === tests.length;
          }],
          ["PII detecta CURP", () => detectPii("CURP GAML010426HGTXYZ01").includes("CURP")],
          ["PII detecta teléfono 10 dígitos", () => detectPii("Tel 4431234567").some((x) => x.includes("10"))],
          ["Número en letras 24 = veinticuatro", () => numeroEnLetras(24) === "veinticuatro"],
          ["Iniciales LFPDPPP seguras", () => initialsOf("Juan Pérez López") === "JPL"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_derma_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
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
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_derma_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP998877", nota = "Elabora: Dr. X\nIdentificación: 40a M | " + folio + " | cama 3\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "derma") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "derma", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "derma", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_derma_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              buildBridgeBody({ prompt: "x" }).specialty === "dermatologia" &&
              stripForAi(nota, folio) === RACore.pii.stripForAi(nota, folio, { profile: "mg" }) && stripForAi(nota, folio).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 Tel 4431234567").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 Tel 4431234567", "mg").join() &&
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
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_derma_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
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
          ["Estilo «Suave»: tarjetas redondeadas, barra inferior flotante y botones en píldora con el oro único de la Marca 2.0 (v1.5)", () => {
            const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
            const card = cs(".card"), nav = cs(".bottom-nav"), btn = cs(".btn");
            const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
            const wide = window.innerWidth >= 1080;
            return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 &&
              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&
              gold === "#d6a540";
          }],
          ["Puente: specialty dermatologia, mismo formato que MG y sin datos del paciente", () => {
            const b = buildBridgeBody({ task: "texto", prompt: "p", systemInstruction: "s" });
            return APP_META.specialty === "dermatologia" && b.specialty === "dermatologia" && JSON.stringify(Object.keys(b)) === '["specialty","task","prompt","contents","systemInstruction"]' && b.task === "texto" && !("nombre" in b) && !("folio" in b);
          }],
          ["SCORTEN: 0 puntos = 3.2 %; 2 = 12.1 %; 3 = 35.3 %; 7 = > 90 %", () => {
            const a = computeScorten({ edad: 30, cancer: false, fc: 80, desp: 5, nit: 10, unidad: "bun", glu: 100, hco3: 24 });
            const b = computeScorten({ edad: 45, cancer: true, fc: 100, desp: 5, nit: 10, unidad: "bun", glu: 100, hco3: 24 });
            const c = computeScorten({ edad: 70, cancer: true, fc: 130, desp: 40, nit: 40, unidad: "bun", glu: 300, hco3: 15 });
            return a.puntos === 0 && a.mortalidad === "3.2 %" && b.puntos === 2 && b.mortalidad === "12.1 %" && computeScorten({ edad: 45, cancer: true, fc: 130, desp: 5, nit: 10, glu: 100, hco3: 24 }).mortalidad === "35.3 %" && c.puntos === 7 && c.mortalidad === "> 90 %";
          }],
          ["SCORTEN: BUN 29 mg/dL suma 1 punto y urea 60 mg/dL suma 0 (urea = BUN × 2.14)", () =>
            computeScorten({ nit: 29, unidad: "bun" }).puntos === 1 && computeScorten({ nit: 28, unidad: "bun" }).puntos === 0 && computeScorten({ nit: 60, unidad: "urea" }).puntos === 0 && computeScorten({ nit: 61, unidad: "urea" }).puntos === 1 && Math.abs(ureaDeBun(28) - 59.92) < 0.01],
          ["SCORTEN: mortalidad por puntos 4 = 58.3 % y faltan datos se avisan", () => scortenMortalidad(4) === "58.3 %" && scortenMortalidad(5) === "> 90 %" && computeScorten({}).faltan.length === 6],
          ["SJS/NET: < 10 % SJS, 10–30 % superposición, > 30 % NET", () => clasificaSjsNet(9) === "SJS" && clasificaSjsNet(20) === "SJS/NET (superposición)" && clasificaSjsNet(35) === "NET" && clasificaSjsNet(NaN) === null],
          ["SJS/NET urgencia: > 10 % de SCT o SCORTEN ≥ 2 = UCI/quemados; sin dosis de inmunomoduladores", () =>
            computeSjsUrg({ pct: 15 }).nivel === "danger" && computeSjsUrg({ scorten: 2 }).nivel === "danger" && computeSjsUrg({ pct: 5, nikolsky: true }).nivel === "warn" && computeSjsUrg({}).nivel === "ok" && /POR PRECISAR/.test(computeSjsUrg({ pct: 15 }).msg)],
          ["RegiSCAR: mínimo −4, máximo 9 y cortes (< 2, 2–3, 4–5, > 5)", () => {
            const min = computeRegiscar({ fiebre: false, ganglios: false, eos: 0, atipicos: false, ext: false, rash: "no", bx: "no", organos: 0, res15: false, excl3: false });
            const max = computeRegiscar({ fiebre: true, ganglios: true, eos: 2000, atipicos: true, ext: true, rash: "si", bx: "si", organos: 3, res15: true, excl3: true });
            return min.puntos === -4 && min.categoria === "No es caso" && max.puntos === 9 && max.categoria === "Caso definitivo" &&
              computeRegiscar({ fiebre: true, ganglios: true, eos: 800, res15: true, rash: "desc", bx: "desc" }).puntos === 2 && computeRegiscar({ fiebre: true, ganglios: true, eos: 1600, res15: true, rash: "desc", bx: "desc" }).categoria === "Caso posible";
          }],
          ["% de SCT: palma ≈ 1 % y regla de los 9 (tronco anterior 18 %, dos brazos al 50 % = 9 %)", () => sctPalmas(5) === 5 && sctPalmas(NaN) === null && sctNueves({ tronco_ant: 100 }) === 18 && sctNueves({ brazo_der: 50, brazo_izq: 50 }) === 9 && sctNueves({ cabeza: 100, brazo_der: 100, brazo_izq: 100, tronco_ant: 100, tronco_post: 100, pierna_der: 100, pierna_izq: 100, genitales: 100 }) === 100],
          ["PASI: 0 sin lesiones, 72 el máximo, caso intermedio 3.0 y regla de los 10", () => {
            const z = { e: 0, i: 0, d: 0, a: 0 }, m = { e: 4, i: 4, d: 4, a: 6 };
            return computePasi({ h: z, a: z, t: z, l: z }).puntos === 0 && computePasi({ h: m, a: m, t: m, l: m }).puntos === 72 &&
              computePasi({ h: { e: 2, i: 2, d: 2, a: 2 }, a: { e: 1, i: 1, d: 1, a: 3 }, t: z, l: z }).puntos === 3 && computePasi({ h: m, a: z, t: z, l: z }).grado.indexOf("leve") === 0 && computePasi({ h: m, a: m, t: z, l: z }).grado.indexOf("moderada") === 0;
          }],
          ["SCORAD = A/5 + 7B/2 + C (máx. 103) y oSCORAD sin C", () => {
            const mx = computeScorad(100, [3, 3, 3, 3, 3, 3], 10, 10), md = computeScorad(50, [1, 1, 1, 1, 1, 1], 5, 5);
            return mx.score === 103 && mx.oscorad === 83 && md.score === 41 && md.grado === "moderada" && computeScorad(10, [1, 0, 0, 0, 0, 0], 0, 0).grado === "leve" && computeScorad(100, [3, 3, 3, 3, 3, 3], 0, 0).gradoO === "grave";
          }],
          ["EASI: máx. 72; el peso de la cabeza del niño (0.2) duplica al del adulto (0.1)", () => {
            const h = { h: { s: [3, 3, 3, 3], a: 6 } }, m = { s: [3, 3, 3, 3], a: 6 };
            return computeEasi({ h: m, u: m, t: m, l: m }, "adulto").puntos === 72 && computeEasi(h, "adulto").puntos === 7.2 && computeEasi(h, "nino").puntos === 14.4 && computeEasi(h, "adulto").banda === "moderada" && computeEasi(h, "nino").banda === "moderada";
          }],
          ["ABCDE: sin criterios no refiere; con E, patito feo o cualquier criterio refiere (no diagnostica)", () =>
            computeAbcde({}).refer === false && computeAbcde({ e: true }).refer === true && computeAbcde({ feo: true }).refer === true && computeAbcde({ a: true, b: true }).nivel === "danger" && computeAbcde({ a: true }).nivel === "warn"],
          ["FTU: 1 FTU = 0.5 g; adulto cuerpo completo ≈ 40 FTU = 20 g", () => {
            const t = ftuTotal(30, ["cabeza_cuello", "brazo", "brazo", "pierna", "pierna", "tronco_ant", "tronco_post"]);
            return Math.abs(t - 40.5) < 1e-9 && Math.round(ftuGramos(t)) === 20 && ftuGramos(2) === 1;
          }],
          ["FTU pediátrica: 3–5 años cuerpo completo = 18 FTU (9 g); menor de 3 meses no calcula", () => {
            const t = ftuTotal(4, ["cabeza_cuello", "brazo", "brazo", "pierna", "pierna", "tronco_ant", "tronco_post"]);
            return t === 18 && ftuGramos(t) === 9 && ftuTotal(0.1, ["tronco_ant"]) === null && ftuTotal(1, ["cabeza_cuello"]) === 1.5;
          }],
          ["Corticoide: cara y pliegues solo baja; muy potente en la cara bloquea (receta con ⛔)", () => {
            const w = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, nota: "", g: 2 }], { edad: 30, ctZona: "cara_pliegues" });
            const p = buildProtocolData("ctop", { edad: 30, peso: 70, ct: { zona: "cara_pliegues", sev: "grave", regs: ["cabeza_cuello"] } });
            return ctMaxPot("cara_pliegues", 30) === 1 && w.some((x) => x.indexOf("⛔ POTENCIA") === 0) && p.items.length === 1 && p.items[0].key === "hidrocortisona_topica";
          }],
          ["Corticoide: sin muy alta potencia en menores de 12 años", () => ctMaxPot("palmas_plantas", 11) === 3 && ctMaxPot("palmas_plantas", 12) === 4 && ctDecide("palmas_plantas", "grave", 8).pot === 3 && ctDecide("palmas_plantas", "grave", 30).pot === 4 && validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, g: 2 }], { edad: 8, ctZona: "tronco_ext" }).some((x) => x.indexOf("POTENCIA") !== -1)],
          ["Clobetasol: más de 50 g/semana o de 2 semanas avisa; dentro del tope no", () => {
            const mal = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, g: 20 }], { edad: 30, ctZona: "tronco_ext" });
            const dias = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 15, g: 3 }], { edad: 30, ctZona: "tronco_ext" });
            const bien = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, g: 5 }], { edad: 30, ctZona: "tronco_ext" });
            return ctSemanaG(20, 1) === 140 && !ctClobetasolOk(20, 1, 7).ok && ctClobetasolOk(5, 1, 14).ok && !ctClobetasolOk(5, 1, 15).ok && mal.some((x) => x.indexOf("50 g/semana") !== -1) && dias.some((x) => x.indexOf("DURACIÓN") !== -1) && bien.filter((x) => x.indexOf("⛔") === 0).length === 0;
          }],
          ["Escabiosis: permetrina en menores de 2 meses bloquea; ivermectina < 15 kg, sin peso o embarazo bloquea", () => {
            const a = buildProtocolData("esc", { edad: 0.1, peso: 4, escMetodo: "permetrina" });
            const b = buildProtocolData("esc", { edad: 5, peso: 14, escMetodo: "ivermectina" });
            const c = buildProtocolData("esc", { edad: 30, peso: 60, embarazo: true, escMetodo: "ivermectina" });
            const d = buildProtocolData("esc", { edad: 30, escMetodo: "ivermectina" });
            return a.blocked === true && b.blocked === true && c.blocked === true && d.blocked === true && validateReceta([{ key: "permetrina", cant: 1, freq: 168, dias: 8 }], { edad: 0.1 }).some((x) => x.indexOf("EDAD") !== -1) && validateReceta([{ key: "ivermectina", cant: 1, freq: 168, dias: 8 }], { peso: 12 }).some((x) => x.indexOf("PESO") !== -1);
          }],
          ["Ivermectina 200 mcg/kg en tabletas de 6 mg: 15–24 kg = 3 mg, 25–35 = 6, 36–50 = 9, 51–65 = 12, 66–79 = 15, ≥ 80 por kg", () =>
            ivermectinaTabs(15).mg === 3 && ivermectinaTabs(24).mg === 3 && ivermectinaTabs(25).mg === 6 && ivermectinaTabs(35).mg === 6 && ivermectinaTabs(36).mg === 9 && ivermectinaTabs(50).mg === 9 && ivermectinaTabs(51).mg === 12 && ivermectinaTabs(65).mg === 12 && ivermectinaTabs(66).mg === 15 && ivermectinaTabs(79).mg === 15 && ivermectinaTabs(80).mg === 15 && ivermectinaTabs(100).mg === 21 && ivermectinaTabs(14) === null && ivermectinaTabs(70).tabs === 2.5],
          ["Escabiosis: permetrina se repite a los 7 días y la ivermectina se receta con la misma regla (2 tomas)", () => {
            const p = buildProtocolData("esc", { edad: 30, peso: 70, escMetodo: "permetrina" }), v = buildProtocolData("esc", { edad: 30, peso: 70, escMetodo: "ivermectina" });
            return p.items[0].key === "permetrina" && formatRxItem(p.items[0]).line.indexOf("a los 7 días") !== -1 && v.items[0].key === "ivermectina" && v.items[0].cant === 2.5 && formatRxItem(v.items[0]).total === "Surtir: 5 tabletas." && validateReceta(v.items, { peso: 70, edad: 30 }).filter((x) => x.indexOf("⛔") === 0).length === 0;
          }],
          ["Valaciclovir en zóster: 1 g c/8 h; TFG 40 → 1 g c/12 h; riesgo o niño sin receta automática", () => {
            const a = buildProtocolData("zos", { edad: 50, peso: 70, tfg: 90, zos72: true }), b = buildProtocolData("zos", { edad: 50, peso: 70, tfg: 40, zos72: true });
            return a.items[0].key === "valaciclovir" && a.items[0].cant === 2 && a.items[0].freq === 8 && a.items[0].dias === 7 && b.items[0].cant === 2 && b.items[0].freq === 12 &&
              valaciclovirZoster(20).freq === 24 && valaciclovirZoster(5).cant === 1 && buildProtocolData("zos", { edad: 50, zosRiesgo: true }).blocked === true && buildProtocolData("zos", { edad: 8, peso: 25 }).blocked === true;
          }],
          ["Doxiciclina: menor de 8 años o embarazo bloquea; más de 12 semanas avisa; isotretinoína solo referencia", () => {
            const m = buildProtocolData("acne", { edad: 25, peso: 60, acneSev: "moderado" }), n = buildProtocolData("acne", { edad: 25, peso: 60, acneSev: "moderado", embarazo: true });
            return m.items.some((i) => i.key === "doxiciclina" && i.cant === 1 && i.freq === 24 && i.dias === 84) && !n.items.some((i) => i.key === "doxiciclina" || i.key === "tretinoina_topica") &&
              validateReceta([{ key: "doxiciclina", cant: 1, freq: 24, dias: 7 }], { edad: 6 }).some((x) => x.indexOf("EDAD") !== -1) && validateReceta([{ key: "doxiciclina", cant: 1, freq: 24, dias: 7 }], { embarazo: true }).some((x) => x.indexOf("EMBARAZO") !== -1) &&
              validateReceta([{ key: "doxiciclina", cant: 1, freq: 24, dias: 90 }], {}).some((x) => x.indexOf("DURACIÓN") !== -1) && buildProtocolData("acne", { edad: 20, peso: 60, acneSev: "grave" }).blocked === true;
          }],
          ["Celulitis igual a MG: cefalexina 500 mg c/6 h × 5 días; purulenta TMP-SMX 160/800 c/12 h; alergia clindamicina", () => {
            const a = buildProtocolData("cel", { edad: 40, peso: 70, tfg: 90 }), b = buildProtocolData("cel", { edad: 40, peso: 70, tfg: 90, celPur: true }), c = buildProtocolData("cel", { edad: 40, peso: 70, alergiaBL: true });
            return a.items[0].key === "cefalexina" && a.items[0].freq === 6 && a.items[0].dias === 5 && b.items[0].key === "tmpsmx" && b.items[0].freq === 12 && c.items[0].key === "clindamicina" && c.items[0].freq === 8 && c.items.every((i) => !DERMA_DRUGS[i.key].bl);
          }],
          ["Celulitis pediátrica: cefalexina 50 mg/kg/día c/8 h × 5 días (20 kg = 6.5 mL; mL hacia abajo a 0.5; tope 500 mg por toma)", () => {
            const i = buildProtocolData("cel", { edad: 6, peso: 20, tfg: 90 }).items[0], t = cefalexinaPed(80), u = cefalexinaPed(10);
            return i.key === "cefalexina_ped" && i.cant === 6.5 && i.freq === 8 && i.dias === 5 && cefalexinaPed(20).ml === 6.5 && cefalexinaPed(20).mg === 325 && t.mg === 500 && t.ml === 10 && u.ml === 3 && buildProtocolData("cel", { edad: 6 }).blocked === true;
          }],
          ["Impétigo: mupirocina c/12 h × 5 días; extenso usa el esquema oral por 7 días", () => {
            const a = buildProtocolData("imp", { edad: 6, peso: 20 }), b = buildProtocolData("imp", { edad: 30, peso: 70, impExt: true });
            return a.items[0].key === "mupirocina" && a.items[0].freq === 12 && a.items[0].dias === 5 && b.items[0].key === "cefalexina" && b.items[0].dias === 7;
          }],
          ["Urticaria: cetirizina estándar 10 mg c/24 h sin esteroide; niño 0.25 mg/kg; anafilaxia o bradicinina bloquean", () => {
            const a = buildProtocolData("urt", { edad: 30, peso: 70 }), n = buildProtocolData("urt", { edad: 4, peso: 16 });
            return a.items.length === 1 && a.items[0].key === "cetirizina" && a.items[0].cant === 1 && a.items[0].freq === 24 && !a.items.some((i) => i.key === "prednisona") && n.items[0].key === "cetirizina_ped" && n.items[0].cant === 4 && cetirizinaPed(60).mg === 10 &&
              buildProtocolData("urt", { edad: 30, urtAna: true }).blocked === true && buildProtocolData("urt", { edad: 30, urtAngio: true }).blocked === true && buildProtocolData("urt", { edad: 0.3, peso: 7 }).blocked === true;
          }],
          ["Urticaria/anafilaxia: adrenalina 0.01 mg/kg (máx. 0.3 mg < 12 años, 0.5 mg ≥ 12 años; WAO 2020); bradicinina solo con angioedema sin ronchas", () =>
            epinefrinaDosis(20).mg === 0.2 && epinefrinaDosis(70).mg === 0.5 && epinefrinaDosis(49).mg === 0.49 && epinefrinaDosis(70).minMg === 0.3 &&
            epinefrinaDosis(40, 8).mg === 0.3 && epinefrinaDosis(70, 8).mg === 0.3 && epinefrinaDosis(40, 14).mg === 0.4 && epinefrinaDosis(70, 30).mg === 0.5 && epinefrinaDosis(29).tope === 0.3 && epinefrinaDosis(35).tope === 0.5 && /WAO 2020; criterio del médico, 5 dic 2026/.test(URT_ADR_NOTA) &&
            computeUrt({ ronchas: true, resp: true }).tipo === "anafilaxia" && computeUrt({ angio: true, hipot: true }).tipo === "anafilaxia" && computeUrt({ angio: true }).tipo === "bradicinina" && computeUrt({ angio: true, ieca: true }).tipo === "bradicinina" &&
            computeUrt({ ronchas: true, ieca: true }).tipo === "urticaria" && computeUrt({ ronchas: true, angio: true, ieca: true }).tipo === "urticaria" && computeUrt({ ieca: true }).tipo === "nada" && computeUrt({ ronchas: true }).tipo === "urticaria"],
          ["Glucagón en betabloqueo: adulto 1–5 mg IV; niño 20–30 mcg/kg IV, máx. 1 mg (WAO 2020)", () => {
            const n = glucagonDosis(20, 5), g = glucagonDosis(60, 10);
            return glucagonDosis(70, 30).ped === false && glucagonDosis(70, 30).txt.indexOf("1–5 mg IV") === 0 && n.ped === true && n.lo === 400 && n.hi === 600 && g.lo === 1000 && g.hi === 1000 && glucagonDosis(NaN, 5).txt.indexOf("captura el peso") !== -1;
          }],
          ["Cetirizina con TFG baja: 30–49 → 5 mg c/24 h; 10–29 → 5 mg c/48 h; < 10 sin receta (ficha técnica UE)", () => {
            const a = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 40 }), b = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 20 }), c = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 8 }), n = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 90 });
            return a.items[0].cant === 0.5 && a.items[0].freq === 24 && b.items[0].cant === 0.5 && b.items[0].freq === 48 && c.blocked === true && n.items[0].cant === 1 && n.items[0].freq === 24 &&
              cetirizinaAdulto(30).freq === 24 && cetirizinaAdulto(29).freq === 48 && cetirizinaAdulto(9).bloquea === true && buildProtocolData("urt", { edad: 6, peso: 20, tfg: 40 }).blocked === true &&
              validateReceta([{ key: "cetirizina", cant: 1, freq: 24, dias: 7 }], { tfg: 8 }).some((x) => x.indexOf("RENAL") !== -1);
          }],
          ["Corticoide por gravedad (IMSS-706-14, NICE CG57): leve baja, moderada media (mometasona), grave alta; < 2 años moderada baja; < 1 año tope baja", () => {
            const l = ctDecide("tronco_ext", "leve", 30), m = ctDecide("tronco_ext", "moderada", 30), g = ctDecide("tronco_ext", "grave", 30), mp = ctDecide("tronco_ext", "moderada", 8), b = ctDecide("tronco_ext", "grave", 0.5);
            return l.pot === 1 && g.pot === 3 && m.want === 2 && m.pot === 2 && m.notas.some((x) => x.indexOf("criterio del médico, 5 dic 2026") !== -1) && mp.pot === 2 && mp.notas.length >= 1 &&
              b.pot === 1 && b.notas.some((x) => x.indexOf("NICE CG57") !== -1) && ctDecide("palmas_plantas", "grave", 30).pot === 4 && ctDecide("palmas_plantas", "grave", 8).pot === 3 && ctMaxPot("tronco_ext", 0.5) === 1 &&
              ftuTotal(0.5, ["cabeza_cuello"]) === 1 && ftuTotal(0.9, ["tronco_ant"]) === 1 && ftuNota(11.5) !== "" && ftuNota(8) === "" && ftuNota(30) === "" &&
              ctDecide("tronco_ext", "moderada", NaN).pot === 1 && ctDecide("tronco_ext", "moderada", NaN).notas.some((x) => x.indexOf("capture la edad para considerar mometasona") !== -1) &&
              buildProtocolData("ctop", { edad: NaN, peso: 20, tfg: 90, ct: { zona: "tronco_ext", sev: "moderada", regs: ["tronco_ant"] } }).items[0].key === "hidrocortisona_topica";
          }],
          ["Dermatitis moderada: adulto mometasona c/24 h; 1 año baja; 5 años mometasona con aviso de cara y pliegues (GPC IMSS-706-14; criterio del médico)", () => {
            const cx = (edad) => ({ edad, peso: 20, tfg: 90, ct: { zona: "tronco_ext", sev: "moderada", regs: ["tronco_ant"] } });
            const a = buildProtocolData("ctop", cx(35)), n1 = buildProtocolData("ctop", cx(1)), n5 = buildProtocolData("ctop", cx(5));
            const dA = ctDecide("tronco_ext", "moderada", 35), d5 = ctDecide("tronco_ext", "moderada", 5);
            return dA.pot === 2 && CT_FARMACO[2] === "mometasona" && a.items[0].key === "mometasona" && a.items[0].freq === 24 && !dA.notas.some((x) => x.indexOf("5–7 días") !== -1) &&
              ctDecide("tronco_ext", "moderada", 1).pot === 1 && n1.items[0].key === "hidrocortisona_topica" && d5.pot === 2 && n5.items[0].key === "mometasona" && n5.items[0].freq === 24 &&
              d5.notas.some((x) => x.indexOf("cara y pliegues: máx. 5–7 días") !== -1) && ctDecide("tronco_ext", "moderada", 14).pot === 2 && ctDecide("cara_pliegues", "moderada", 35).pot === 1 &&
              DERMA_CAT_IDS.indexOf("mometasona") !== -1 && validateReceta([{ key: "mometasona", cant: 1, freq: 24, dias: 7 }], { edad: 1 }).some((x) => x.indexOf("EDAD") !== -1);
          }],
          ["Adrenalina IM: tope 0.3 mg en < 12 años confirmado, sin textos «pendiente» ni «Urg usa»", () =>
            !/pendiente|Urg usa/i.test(URT_ADR_NOTA) && /WAO 2020; criterio del médico, 5 dic 2026/.test(URT_ADR_NOTA) && !/pendiente|Urg usa/i.test(DERMA_TOPICS.urt.fuente) && /criterio del médico, 5 dic 2026/.test(DERMA_TOPICS.urt.fuente) && epinefrinaDosis(40, 8).tope === 0.3],
          ["Corticoide a surtir: tubos = ceil(g totales / g del tubo); sin gramos en el catálogo, 1 tubo y POR PRECISAR", () => {
            const it = { key: "betametasona_topica", cant: 1, freq: 24, dias: 7, g: 6 }, d = DERMA_DRUGS.betametasona_topica;
            const sin = formatRxItem(it);
            let con;
            try { d.gTubo = 15; con = formatRxItem(it); } finally { delete d.gTubo; }
            return ctTubos(42, 15).n === 3 && ctTubos(30, 15).n === 2 && ctTubos(42, null).n === 1 && ctTubos(42, null).conocido === false && sin.n === 1 && /42 g en total; tubos según presentación: POR PRECISAR/.test(sin.total) && con.n === 3 && /Surtir: 3 tubos de 15 g/.test(con.total) && d.gTubo === undefined;
          }],
          ["Fuentes: marco nacional con clave de GPC mexicana, celulitis POR PRECISAR y sin enlaces cenetec", () => {
            const f = (k) => DERMA_TOPICS[k].fuente;
            return f("da").indexOf("IMSS-706-14") !== -1 && f("da").indexOf("IMSS-033-08") !== -1 && f("esc").indexOf("IMSS-543-12") !== -1 && f("tin").indexOf("IMSS-086-08") !== -1 && f("sjs").indexOf("IMSS-398-10") !== -1 && f("scorten").indexOf("IMSS-398-10") !== -1 &&
              f("abcde").indexOf("IMSS-099-08") !== -1 && f("pasi").indexOf("IMSS-696-13") !== -1 && f("acne").indexOf("SS-224-09") !== -1 && f("zos").indexOf("GPC-SS-217-21") !== -1 && f("zosrx").indexOf("GPC-SS-217-21") !== -1 &&
              f("urt").indexOf("ISSSTE-661-13") !== -1 && f("urt").indexOf("Rev Alerg Mex 2014") !== -1 && f("ctop").indexOf("IMSS-706-14") !== -1 && /celulitis: POR PRECISAR/.test(f("cel")) && f("abcde").indexOf("Abbasi, JAMA 2004") !== -1 && f("zosrx").indexOf("POR PRECISAR confirmar") === -1 &&
              Object.keys(DERMA_TOPICS).every((k) => f(k).toLowerCase().indexOf("cenetec") === -1);
          }],
          ["Fascitis necrosante: una bandera roja = cirugía urgente; zóster oftálmico, diseminado o inmunocomprometido; eritrodermia ≥ 90 %", () =>
            computeFasc({ dolor: true }).nivel === "danger" && computeFasc({}).nivel === "ok" && computeZos({ oftalmico: true }).nivel === "danger" && computeZos({ diseminado: true }).etiqueta === "Hospitalizar" && computeZos({}).nivel === "ok" && computeErit(95).nivel === "danger" && computeErit(60).nivel === "warn"],
          ["DRESS: exantema con eosinofilia y órgano afectado = hospitalaria; sin dosis de esteroide (POR PRECISAR)", () =>
            computeDress({ exantema: true, eos: true, higado: true }).nivel === "danger" && computeDress({ exantema: true, fiebre: true }).nivel === "warn" && computeDress({}).nivel === "ok" && /POR PRECISAR/.test(computeDress({ exantema: true, eos: true, higado: true }).msg)],
          ["Tiña de la cabeza sin receta automática; cuerpo: clotrimazol 1 % c/12 h", () => {
            const a = buildProtocolData("tin", { edad: 7, peso: 22, tinCabeza: true }), b = buildProtocolData("tin", { edad: 30, peso: 70, tinAg: "clotrimazol" });
            return a.blocked === true && a.items.length === 0 && b.items[0].key === "clotrimazol_topico" && b.items[0].freq === 12;
          }],
          ["Dermatitis atópica: tacrolimus 0.03 % de 2 a 15 años y 0.1 % desde 16; menor de 2 años sin receta", () =>
            buildProtocolData("da", { edad: 8, peso: 25, daCara: true }).items[0].key === "tacrolimus_topico" && buildProtocolData("da", { edad: 16, peso: 60, daCara: true }).items[0].key === "tacrolimus_topico_01" && buildProtocolData("da", { edad: 1, peso: 10, daCara: true }).blocked === true && validateReceta([{ key: "tacrolimus_topico_01", cant: 1, freq: 12, dias: 7 }], { edad: 10 }).some((x) => x.indexOf("EDAD") !== -1)],
          ["Protocolos: todo fármaco indicado existe en DERMA_DRUGS y la clave (o su «cat») es un id del catálogo del Recetario", () => {
            const base = { edad: 35, peso: 70, tfg: 90, ct: { zona: "tronco_ext", sev: "moderada", regs: ["tronco_ant"] }, tinAg: "clotrimazol", escMetodo: "permetrina", acneSev: "moderado", zos72: true };
            const ctxs = [base, { ...base, edad: 6, peso: 20 }, { ...base, alergiaBL: true, celPur: true, impExt: true, tinAg: "terbinafina", escMetodo: "ivermectina", daCara: true }];
            const itemsOk = ctxs.every((c) => RX_PROTOS.every((p) => buildProtocolData(p, c).items.every((i) => !!DERMA_DRUGS[i.key] && DERMA_CAT_IDS.indexOf(catIdDe(i.key)) !== -1)));
            return itemsOk && Object.keys(DERMA_DRUGS).every((k) => DERMA_CAT_IDS.indexOf(catIdDe(k)) !== -1 || DERMA_LIBRES.indexOf(k) !== -1);
          }],
          ["Catálogo: todo fármaco declara su máximo (mg/día o texto) y cada protocolo tiene fuente con año", () =>
            Object.values(DERMA_DRUGS).every((d) => d.max > 0 || (typeof d.maxTxt === "string" && d.maxTxt.length > 0) || !!d.ajusteTxt) && RX_PROTOS.every((p) => /(19|20)\d\d/.test(buildProtocolData(p, { edad: 35, peso: 70, tfg: 90 }).fuente))],
          ["Protocolos: ninguna receta automática de adulto (70 kg) con superficie razonable supera máximos ni topes", () => {
            const c = { edad: 35, peso: 70, tfg: 90, zos72: true, ct: { zona: "tronco_ext", sev: "moderada", regs: ["brazo", "pierna"] }, tinAg: "clotrimazol", escMetodo: "ivermectina", acneSev: "moderado" };
            return RX_PROTOS.every((p) => validateReceta(buildProtocolData(p, c).items, { ...c, ctZona: "tronco_ext" }).filter((w) => w.indexOf("⛔") === 0).length === 0);
          }],
          ["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {
            const okTxt = Object.keys(DERMA_TOPICS).every((k) => /(19|20)\d\d/.test(DERMA_TOPICS[k].fuente) && DERMA_TOPICS[k].fuente.length > 40 && DERMA_TOPICS[k].fuente.toLowerCase().indexOf("cenetec") === -1);
            const okDom = Array.from(document.querySelectorAll(".fuente-derma")).every((el) => el.textContent.indexOf("Fuente") === 0 && !!DERMA_TOPICS[el.dataset.topic] && el.textContent.length > 40);
            const okPanel = ["scorten", "regiscar", "sct", "pasi", "scorad", "easi", "abcde", "ctop", "sjs", "dress", "urt", "fasc", "zos"].every((k) => !!document.querySelector('.fuente-derma[data-topic="' + k + '"]'));
            return okTxt && okDom && okPanel && RX_PROTOS.every((p) => !!buildProtocolData(p, { edad: 35, peso: 70, tfg: 90 }).fuente);
          }],
          ["Recetario: el borrador usa origen.app «derma», ids del catálogo en catId y lista blanca de paciente", () => {
            const its = [{ key: "cetirizina", cant: 1, freq: 24, dias: 7, nota: "" }, { key: "cetirizina_ped", cant: 4, freq: 24, dias: 7, nota: "" }, { key: "clobetasol", cant: 1, freq: 24, dias: 7, nota: "", g: 5 }, { key: "ivermectina", cant: 2.5, freq: 168, dias: 8, nota: "" }];
            const ctx = { tfg: NaN, edad: 30, peso: 70, alergiaBL: false, embarazo: false, hepato: false, ctZona: "tronco_ext" };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false, proto: "urt" });
            if (!b || b.items.length !== 4) return false;
            const igual = its.every((it, i) => { const fx = formatRxItem(it), x = b.items[i]; return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.catId === catIdDe(it.key) && x.cant === fx.n && x.dosis === fx.dosis; });
            return b.origen.app === "derma" && b.origen.nombre === "Derma Assist" && b.origen.protocolo === "urt" && b.formato === "ra-receta-borrador" && b.version === "1.0.0" && igual && b.items[1].catId === "cetirizina" && b.items[2].dosis === "5 g (capa fina)" && b.items[2].cant === 1 && b.items[2].unidad === "tubo" && b.items[3].cant === 5 &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }],
          ["Privacidad: la nota usa el perfil «mg» (no el perfil viejo de ORL) y los epónimos «Nikolsky, Auspitz, Koebner, SCORTEN 3» llegan intactos a la IA", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n");
            const t = "Signo de Nikolsky positivo, Auspitz, SCORTEN 3, Koebner";
            const r = aiPrepare([t]);
            return src.indexOf("orl" + "-legacy") === -1 && !!r && r.ok === true && r.blocked === false && r.text[0] === t;
          }],
          ["Vision IA Derma: recorte obligatorio y casilla «sin rostro, genitales ni tatuajes» obligatoria; sin foto no hay fetch", () => {
            const sImg = visionCropImg, sRect = visionCropRect, s1 = $("vision-pii-confirm").checked, s2 = $("vision-zona-confirm").checked, realFetch = window.fetch, bodies = [];
            try {
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              visionCropImg = null; visionCropRect = null; $("vision-pii-confirm").checked = true; $("vision-zona-confirm").checked = true; updateVisionRunGate();
              const sinRecorte = $("btn-vision-run").disabled === true;
              visionCropImg = {}; visionCropRect = { x: 0, y: 0, w: 1, h: 1 };
              $("vision-pii-confirm").checked = true; $("vision-zona-confirm").checked = false; updateVisionRunGate(); const sinZona = $("btn-vision-run").disabled === true;
              $("vision-pii-confirm").checked = false; $("vision-zona-confirm").checked = true; updateVisionRunGate(); const sinPii = $("btn-vision-run").disabled === true;
              $("vision-pii-confirm").checked = true; updateVisionRunGate(); const abierto = $("btn-vision-run").disabled === false;
              return sinRecorte && sinZona && sinPii && abierto && bodies.length === 0 && $("vision-zona-confirm").closest("label").textContent.indexOf("sin rostro, genitales ni tatuajes") !== -1;
            } finally { visionCropImg = sImg; visionCropRect = sRect; $("vision-pii-confirm").checked = s1; $("vision-zona-confirm").checked = s2; window.fetch = realFetch; updateVisionRunGate(); }
          }],
          ["Glosario Derma expande SJS, NET, DRESS, SCT y FTU", () => { const x = expandGlossary("SJS, NET, DRESS, SCT y FTU"); return x.indexOf("síndrome de Stevens-Johnson") !== -1 && x.indexOf("necrólisis epidérmica tóxica") !== -1 && x.indexOf("superficie corporal total") !== -1 && x.indexOf("unidad de punta de dedo") !== -1; }],
          ["v1.8 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.8 Study Link 1.0: catálogo derma (4 temas) y sugerencia contextual «Urticaria y angioedema»", () => {
            const topics = window.RAStudyLink.getTopics("derma");
            const m = window.RAStudyLink.matchContext("derma", "Urticaria y angioedema");
            return topics.length === 4 && !!m && m.slug === "urticaria-angioedema-dermatologia" && window.RAStudyLink.buildHref("derma", m.slug) === "../study/#mod=derma&tema=urticaria-angioedema-dermatologia";
          }],
          ["v1.8 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=derma&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.9 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados (#btn-ra-hc-open) y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.9 Historia Clínica NOM-004: perfil derma valida, sincroniza piel y genera SECCIÓN CLÍNICA", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "derma" }), "derma", { topografia: "Cara y tronco", morfologia: "Pápulas y pústulas" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "derma", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && /Topografía: Cara y tronco/.test(doc.exploracion.piel) && /SECCIÓN CLÍNICA/.test(txt);
          }],
          ["v1.9 Historia Clínica NOM-004: clave ra_v1_derma_hc aislada con raIsOwn y buildPrintHtml escapa <script>", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "derma" }), "derma", { notas: "<script>alert(1)<\/script>Seguimiento acné" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "derma", window.RAHC);
            return k === "ra_v1_derma_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.10 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.11 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.12 Nota segura: sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev; const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              rxState.items = [{ key: Object.keys(DERMA_DRUGS)[0], cant: 1, freq: 8, dias: 5, nota: "" }]; rxState.edited = false;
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
          ["v1.13 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["derma"] === "function" && !enLinea;
          }],
          ["v1.14 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.15 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.16 Viaje redondo: «Atender en Derma» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "derma",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "cetirizina", cant: 1, freq: 24, dias: 7, nota: "" }], diag: "Prueba", indic: "", ctx: { tfg: NaN, edad: 40, peso: 60, alergiaBL: false, embarazo: false, hepato: false, ctZona: "tronco_ext" }, proto: "urt", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 &&
              nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.17 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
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
          ["v1.18 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la consulta completa (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "derma", nombre: "Derma Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "derma", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "derma" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.19 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, tema, dosis o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.20 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.21 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.22 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.23 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function"; }]
        ];
        return tests;
  }
};
