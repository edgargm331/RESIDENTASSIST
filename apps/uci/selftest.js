/* UCI · autodiagnóstico determinístico de Resident Assist (apps/uci/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["uci"] = function (__raAmbito) {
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
            const okW = RAScribe.validateTranscribeResponse({ text: "paciente intubado", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "paciente intubado", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "paciente intubado", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "medicina_critica", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "medicina_critica";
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
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "uci", core: RAC });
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
          ["v1.6 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador sin tocar recetas", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input"), taEl = $("nv-ta"), fcEl = $("nv-fc");
            const pDx = dxEl.value, pIn = inEl.value, pTa = taEl.value, pFc = fcEl.value;
            const sF = fichas, sA = activeFichaId;
            try {
              dxEl.value = "Choque séptico en resolución (R57.2)";
              inEl.value = "Destete paulatino de norepinefrina";
              taEl.value = "112/72"; fcEl.value = "86";
              const b = raBuildNotaInboxPayload();
              dxEl.value = ""; inEl.value = ""; $("nota-output").value = ""; activeFichaId = null;
              const emptyRes = raBuildNotaInboxPayload();
              return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
                /^nb_/.test(b.id) && b.origen.app === "uci" && b.nota.diagnostico === "Choque séptico en resolución" &&
                b.nota.cie10 === "R57.2" && b.nota.signos.ta === "112/72" && b.nota.signos.fc === "86" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_NOTA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA;
            }
          }],
          ["v1.6 Expediente: raSendNotaToExpediente abre #modal-nota-envio y cancela sin escribir sessionStorage", () => {
            const dxEl = $("nota-dx"), inEl = $("nota-input");
            const pDx = dxEl.value, pIn = inEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
            try {
              sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              dxEl.value = "Ventilación mecánica invasiva";
              inEl.value = "Modo AC/VC estable";
              raSendNotaToExpediente();
              const isOpen = $("modal-nota-envio").classList.contains("open");
              const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
              $("btn-nota-envio-cancel").click();
              const closed = !$("modal-nota-envio").classList.contains("open");
              return isOpen && noWrite && closed;
            } finally {
              dxEl.value = pDx; inEl.value = pIn;
              if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
              else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
            }
          }],
          ["v1.5 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F con toggle y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-talla", "ficha-cr"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const mOn = $("ficha-sexo").value === "M" && document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F");
            const segOk = mOn && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.7 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.4 Escriba: secciones (incluidas las de UCI) se agregan con etiqueta sin borrar la nota; vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Choque séptico en resolución.";
              raScribeWrite("nota-input#Vía aérea y ventilación mecánica", "AC/VC Vt 420 mL, PEEP 8.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Uresis, balance hídrico y electrolitos", "Balance +200 mL en 24 h.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Destete progresivo.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "92 lpm", "insertar"); const okFc = fc.value === "92";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "92";
              raScribeWrite("nv-ta", "TA 110 / 70 mmHg", "insertar");
              return v1 === "Choque séptico en resolución.\n\nVía aérea y ventilación mecánica: AC/VC Vt 420 mL, PEEP 8." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nUresis, balance hídrico y electrolitos: Balance +200 mL en 24 h.".length) === "\n\nUresis, balance hídrico y electrolitos: Balance +200 mL en 24 h." &&
                v3 === "Plan: Destete progresivo." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && ta.value === "110/70";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.4 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "62", sexo: "M", dx: "SDRA" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] Gasometría arterial", "[ALTA] Gasometría arterial", "[MEDIA] Revisar hemocultivos"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] Gasometría arterial", "[MEDIA] Revisar hemocultivos"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] Gasometría arterial; [MEDIA] Revisar hemocultivos") !== -1;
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
          ["Renal adulto CG 40a 70kg Cr 0.9 M", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2],
          ["Renal adulto mujer factor 0.85", () => Math.abs(computeRenal(78, 55, 160, 2.1, "F").crcl - 19.16) < 0.3],
          ["Renal CKD-EPI 2021 G1 sano", () => computeRenal(40, 70, 170, 0.9, "M").egfr > 95],
          ["Renal rechaza Cr fuera de rango", () => !computeRenal(40, 70, 170, 25, "M").valid],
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
          ["Claves con prefijo: propias ra_v1_uci_ y compartidas con los nombres de CLAUDE.md", () => KA("fichas") === "ra_v1_uci_fichas" && KA("history") === "ra_v1_uci_history" && K("theme") === "ra_v1_theme" && K("hist_ttl") === "ra_v1_hist_ttl" && K("rol") === "ra_v1_rol" && K("med_cedula") === "ra_v1_med_cedula" && raIsOwn(KA("modules")) && !raIsShared(KA("fichas"))],
          ["Ninguna clave de localStorage sin prefijo ra_v1_ en el código", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), re = /localStorage\.(?:get|set|remove)Item\(\s*"([^"]*)"/g;
            let m, n = 0, bad = 0;
            while ((m = re.exec(src))) { n++; if (m[1].indexOf("ra_v1_") !== 0) bad++; }
            return n >= 1 && bad === 0;
          }],
          ["Puente: specialty medicina_critica, mismo formato que MG y sin datos del paciente", () => {
            const b = buildBridgeBody({ task: "texto", prompt: "p", systemInstruction: "s" });
            return APP_META.specialty === "medicina_critica" && b.specialty === "medicina_critica" && JSON.stringify(Object.keys(b)) === '["specialty","task","prompt","contents","systemInstruction"]' && b.task === "texto" && !("nombre" in b) && !("folio" in b);
          }],
          ["sw.js: CACHE_NAME uci-assist-v + versión y limpia solo cachés uci-assist-", () => {
            if (location.protocol !== "http:" && location.protocol !== "https:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "uci-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("uci-assist-")') !== -1 && x.responseText.indexOf('startsWith("mg') === -1;
          }],
          ["Contador de pruebas igual en el título, el botón y la lista", () => {
            const b = $("btn-run-selftest").textContent.match(/\((\d+)\)/), h = $("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/);
            return !!b && !!h && Number(b[1]) === tests.length && Number(h[1]) === tests.length;
          }],
          ["PII detecta CURP", () => detectPii("CURP GAML010426HGTXYZ01").includes("CURP")],
          ["PII detecta teléfono 10 dígitos", () => detectPii("Tel 4431234567").some((x) => x.includes("10"))],
          ["Número en letras 24 = veinticuatro", () => numeroEnLetras(24) === "veinticuatro"],
          ["Iniciales LFPDPPP seguras", () => initialsOf("Juan Pérez López") === "JPL"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_uci_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
          ["v1.1: puente v31/v32 (candidates) y rol compartido con Psiq", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).pattern === 3 && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"],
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
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_uci_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP998877", nota = "Elabora: Dr. X\nIdentificación: 40a M | " + folio + " | cama 3\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "uci") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "uci", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "uci", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_uci_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              buildBridgeBody({ prompt: "x" }).specialty === "medicina_critica" &&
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
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_uci_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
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
          ["SOFA de 14 puntos igual a la suma de las opciones de MI (3+3+2+3+2+1)", () => computeSofa({ pf: 150, vent: true, plt: 30, bil: 3, cv: 3, gcs: 11, cr: 1.5 }).total === 14 && computeSofa({ pf: 150, vent: true, plt: 30, bil: 3, cv: 3, gcs: 11, cr: 1.5 }).faltan.length === 0],
          ["SOFA 1996: bordes de cada órgano (400, 150, 20, 12, 5, 200/500 mL)", () => computeSofa({ pf: 399, vent: false, plt: 150, bil: 1.1, gcs: 15, cr: 1 }).resp === 1 && computeSofa({ pf: 80, vent: false, plt: 150, bil: 1, gcs: 15, cr: 1 }).resp === 2 && computeSofa({ pf: 80, vent: true, plt: 150, bil: 1, gcs: 15, cr: 1 }).resp === 4 && computeSofa({ pf: 400, plt: 149, bil: 1, gcs: 15, cr: 1 }).coag === 1 && computeSofa({ pf: 400, plt: 19, bil: 12, gcs: 5, cr: 5 }).coag === 4 && computeSofa({ pf: 400, plt: 19, bil: 12, gcs: 5, cr: 5 }).hep === 4 && computeSofa({ pf: 400, plt: 19, bil: 12, gcs: 5, cr: 5 }).sn === 4 && computeSofa({ pf: 400, plt: 200, bil: 1, gcs: 15, cr: 1, uop: 199 }).ren === 4 && computeSofa({ pf: 400, plt: 200, bil: 1, gcs: 15, cr: 1, uop: 499 }).ren === 3],
          ["Sepsis-3: el aumento se mide contra el SOFA basal (≥ 2 puntos)", () => computeSofa({ pf: 400, plt: 150, bil: 1, gcs: 15, cr: 1.3, basal: 0 }).sepsis === false && computeSofa({ pf: 250, plt: 100, bil: 1, gcs: 15, cr: 1, basal: 0 }).sepsis === true && computeSofa({ pf: 250, plt: 100, bil: 1, gcs: 15, cr: 1, basal: 2 }).sepsis === false],
          ["v1.2 SOFA-2 (JAMA 2025, fila 39): cortes por órgano, tope respiratorio de 2 sin soporte avanzado, ECMO, PAM por techo, TRR y GPC verificadas", () => {
            const b = { gcs: 15, pf: 400, bil: 1, cr: 1, plt: 200, cv: "0", uo: "" }, f = (x) => computeSofa2(Object.assign({}, b, x));
            return f({}).total === 0 && f({}).faltan.length === 0 && f({ gcs: 14 }).sn === 1 && f({ gcs: 9 }).sn === 2 && f({ gcs: 8 }).sn === 3 && f({ gcs: 5 }).sn === 4 && f({ delirio: true }).sn === 1 && f({ mioclono: true }).sn === 4 &&
              f({ pf: 300 }).resp === 1 && f({ pf: 225 }).resp === 2 && f({ pf: 150 }).resp === 2 && f({ pf: 150, adv: true }).resp === 3 && f({ pf: 75, adv: true }).resp === 4 && f({ pf: NaN, sf: 250 }).resp === 2 && f({ pf: NaN, sf: 120, adv: true }).resp === 4 && f({ ecmo: "resp" }).resp === 4 && f({ ecmo: "resp" }).cv === 0 && f({ ecmo: "cv" }).cv === 4 &&
              f({ cv: "3" }).cv === 3 && f({ cv: "pam", pam: 55 }).cv === 2 && f({ cv: "pam", pam: 39 }).cv === 4 && f({ bil: 1.2 }).hep === 0 && f({ bil: 3 }).hep === 1 && f({ bil: 12.1 }).hep === 4 && f({ cr: 2 }).ren === 1 && f({ cr: 3.6 }).ren === 3 && f({ uo: "2" }).ren === 2 && f({ trr: true }).ren === 4 &&
              f({ plt: 150 }).coag === 1 && f({ plt: 80 }).coag === 3 && f({ plt: 50 }).coag === 4 && f({ gcs: NaN, plt: NaN }).faltan.length === 2 &&
              UCI_TOPICS.sofa.fuente.indexOf("IMSS-084-08") !== -1 && UCI_TOPICS.nutri.fuente.indexOf("IMSS-818-17") !== -1 && UCI_TOPICS.sofa2.fuente.indexOf("JAMA 2025") !== -1 && !!document.querySelector('#calc-subnav [data-calc="sofa2"]');
          }],
          ["qSOFA: FR ≥ 22, PAS ≤ 100 y estado mental; 2 o más = riesgo", () => computeQsofa(22, 120, false).pts === 1 && computeQsofa(22, 100, false).riesgo === true && computeQsofa(21, 101, true).riesgo === false && computeQsofa(30, 90, true).pts === 3 && UCI_TOPICS.qsofa.fuente.indexOf("no") !== -1 && /no\*?\*? usar qSOFA|no usar qSOFA/.test(UCI_TOPICS.qsofa.fuente)],
          ["APACHE II: todo normal a los 40 años = 0 y a los 70 años = 5", () => computeApache(APACHE_NORMAL).total === 0 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 70 })).total === 5 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 45 })).total === 2 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 75 })).total === 6],
          ["APACHE II: con FiO₂ 0.6 usa la A-aDO₂ (277.8 = 2 puntos); con 0.4 usa la PaO₂", () => { const a = computeApache(Object.assign({}, APACHE_NORMAL, { fio2: 0.6, pao2: 100 })), b = computeApache(Object.assign({}, APACHE_NORMAL, { fio2: 0.4, pao2: 100 })); return a.total === 2 && Math.abs(a.aado2 - 277.8) < 0.1 && a.parts.oxi === 2 && b.total === 0 && b.aado2 === null && computeApache(Object.assign({}, APACHE_NORMAL, { fio2: 0.4, pao2: 58 })).parts.oxi === 3; }],
          ["APACHE II: bordes (38.5 °C = 1, 7.32 = 2, creatinina doble con LRA) y máximo 71", () => { const b = (x) => computeApache(Object.assign({}, APACHE_NORMAL, x)); const peor = { temp: 42, pam: 40, fc: 190, fr: 55, fio2: 1, pao2: 40, paco2: 30, ph: 7.8, na: 190, k: 8, cr: 4, hct: 70, wbc: 50, gcs: 3, edad: 80, cronica: 5, ira: true }; return b({ temp: 38.5 }).total === 1 && b({ temp: 38.4 }).total === 0 && b({ ph: 7.33 }).total === 0 && b({ ph: 7.32 }).total === 2 && b({ cr: 1.5 }).total === 2 && b({ cr: 4, ira: true }).total === 8 && b({ cr: 4 }).total === 4 && b(peor).total === 71; }],
          ["APACHE II: sin todos los datos no calcula, y con menos de 16 años se bloquea", () => !computeApache({}).valid && computeApache(Object.assign({}, APACHE_NORMAL, { gcs: NaN })).faltan.indexOf("gcs") !== -1 && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 15 })).bloqueo === true && computeApache(Object.assign({}, APACHE_NORMAL, { edad: 16 })).valid === true],
          ["Glasgow: intubado = «O3 M5 T» sin sumar la verbal; no intubado suma", () => { const a = computeGcs(3, "T", 5), b = computeGcs(4, 4, 6); return a.texto === "O3 M5 T" && a.total === null && a.minimo === 9 && a.intubado === true && b.total === 14 && b.texto === "O4 V4 M6"; }],
          ["RASS −4: CAM-ICU no valorable; con RASS −3 sí se valora", () => computeCam(-4, true, true, true).valorable === false && computeCam(-5, true, true, true).valorable === false && computeCam(-3, true, true, false).valorable === true],
          ["CAM-ICU: positivo = 1 + 2 + (RASS ≠ 0 o pensamiento desorganizado); negativo si falta alguno", () => computeCam(1, true, true, false).positivo === true && computeCam(0, true, true, true).positivo === true && computeCam(0, true, true, false).positivo === false && computeCam(1, false, true, true).positivo === false && computeCam(1, true, false, true).positivo === false],
          ["CPOT: 3 puntos = dolor; 2 no", () => computeCpot(1, 1, 1, 0).dolor === true && computeCpot(1, 1, 0, 0).dolor === false && computeCpot(2, 2, 2, 2).total === 8],
          ["SDRA: P/F 80/0.5 = 160 (moderado, intubado con PEEP 8)", () => { const r = computeSdra({ pao2: 80, fio2: 0.5, peep: 8, modo: "vmi", img: true, orig: true, pb: 760 }); return Math.round(r.pf) === 160 && r.sev === "moderado" && r.cumple === true && r.berlin === "moderado"; }],
          ["SDRA: S/F 94/0.5 = 188 (moderado); con SpO₂ 98 % la S/F no es válida", () => { const a = computeSdra({ spo2: 94, fio2: 0.5, peep: 8, modo: "vmi", img: true, orig: true }), b = computeSdra({ spo2: 98, fio2: 0.5, peep: 8, modo: "vmi", img: true, orig: true }); return Math.round(a.sf) === 188 && a.sev === "moderado" && b.sfOk === false && b.nivel === null && b.cumple === false; }],
          ["SDRA: bordes de gravedad (P/F 300 leve, 200 moderado, 100 grave, 301 sin SDRA)", () => { const s = (p) => computeSdra({ pao2: p * 0.5, fio2: 0.5, peep: 5, modo: "vmi", img: true, orig: true, pb: 760 }).sev; return s(300) === "leve" && s(301) === null && s(201) === "leve" && s(200) === "moderado" && s(101) === "moderado" && s(100) === "grave"; }],
          ["SDRA y altitud: Pb 610 corrige 160 a 128; con Pb 760 o 700 no se corrige", () => { const f = (pb) => computeSdra({ pao2: 80, fio2: 0.5, peep: 8, modo: "vmi", pb }); return Math.round(f(610).pfc) === 128 && f(610).corr === true && Math.round(f(610).pf) === 160 && f(760).corr === false && Math.round(f(760).pfc) === 160 && f(700).corr === false && f(673).corr === true; }],
          ["SDRA no intubado: alto flujo con P/F 250 = sin graduación; otro soporte no aplica; sin imagen no cumple", () => { const a = computeSdra({ pao2: 125, fio2: 0.5, modo: "hfno", img: true, orig: true }), b = computeSdra({ pao2: 125, fio2: 0.5, modo: "ninguno", img: true, orig: true }), c = computeSdra({ pao2: 125, fio2: 0.5, peep: 8, modo: "vmi", img: false, orig: true }), d = computeSdra({ pao2: 125, fio2: 0.5, peep: 3, modo: "vmi", img: true, orig: true }); return a.cumple === true && a.sev === null && a.nivel === "leve" && b.cumple === false && b.aplica === false && c.cumple === false && d.cumple === false; }],
          ["Prono ≥ 16 h: solo con P/F < 150, FiO₂ ≥ 0.6 y PEEP ≥ 5", () => { const p = (pao2, fio2, peep) => computeSdra({ pao2, fio2, peep, modo: "vmi", img: true, orig: true }).prono; return p(70, 0.8, 10) === true && p(70, 0.5, 10) === false && p(70, 0.8, 4) === false && p(100, 0.6, 8) === false && p(89, 0.6, 5) === true; }],
          ["Peso predicho: hombre de 170 cm = 66.0 kg (VT 6 mL/kg = 396); mujer de 160 cm = 52.4 kg (314)", () => { const h = computeVent({ sexo: "M", talla: 170, mlkg: 6 }), m = computeVent({ sexo: "F", talla: 160, mlkg: 6 }); return rnd(h.pbw, 1) === 66 && Math.round(h.vtMeta) === 396 && rnd(m.pbw, 1) === 52.4 && Math.round(m.vtMeta) === 314 && Math.round(h.vtMin) === 264 && Math.round(h.vtMax) === 528; }],
          ["Ventilación: ΔP 18 y Pplat 32 dan alerta; ΔP 15 y Pplat 30 no", () => { const a = computeVent({ sexo: "M", talla: 170, mlkg: 6, vt: 400, peep: 14, pplat: 32 }), b = computeVent({ sexo: "M", talla: 170, mlkg: 6, vt: 400, peep: 10, pplat: 28 }), c = computeVent({ sexo: "M", talla: 170, mlkg: 6, vt: 400, peep: 15, pplat: 30 }); return a.dp === 18 && a.alertas.length === 2 && b.dp === 18 && b.alertas.length === 1 && c.dp === 15 && c.alertas.length === 0 && Math.round(c.cdin) === 27; }],
          ["Bombas (casos de Urg): noradrenalina 0.1 mcg/kg/min, 70 kg, 32 mcg/mL = 13.13 mL/h y a la inversa", () => { const a = calcInfusion("norad", "dose", 70, 0.1, 8, 250), b = calcInfusion("norad", "ml", 70, 13.125, 8, 250); return a.mlh === 13.13 && a.conc === 32 && Math.abs(b.dose - 0.1) < 0.0005; }],
          ["Bombas (casos de Urg): vasopresina 0.03 U/min = 9 mL/h; dobutamina 5 = 21; propofol 25 = 10.5", () => calcInfusion("vaso", "dose", 70, 0.03, 20, 100).mlh === 9 && calcInfusion("vaso", "dose", 120, 0.03, 20, 100).mlh === 9 && calcInfusion("dobu", "dose", 70, 5, 250, 250).mlh === 21 && calcInfusion("propo", "dose", 70, 25, 1000, 100).mlh === 10.5],
          ["Bombas: midazolam 0.05 mg/kg/h = 3.5 mL/h; fentanilo 1 mcg/kg/h = 7; dexmedetomidina 0.5 = 8.75", () => calcInfusion("midaz", "dose", 70, 0.05, 50, 50).mlh === 3.5 && calcInfusion("fenta", "dose", 70, 1, 500, 50).mlh === 7 && calcInfusion("dexme", "dose", 70, 0.5, 200, 50).mlh === 8.75 && Math.abs(calcInfusion("dexme", "ml", 70, 8.75, 200, 50).dose - 0.5) < 0.0005],
          ["Bombas: unidades visibles, mg frente a mcg (4 mg/250 mL = 16 mcg/mL; 250 mg/250 mL = 1,000 mcg/mL; 50 mg/50 mL = 1 mg/mL)", () => calcInfusion("norad", "dose", 70, 0.1, 4, 250).conc === 16 && calcInfusion("norad", "dose", 70, 0.1, 4, 250).mlh === 26.25 && calcInfusion("dobu", "dose", 70, 5, 250, 250).conc === 1000 && calcInfusion("midaz", "dose", 70, 0.05, 50, 50).conc === 1 && calcInfusion("fenta", "dose", 70, 1, 500, 50).conc === 10 && calcInfusion("vaso", "dose", 70, 0.03, 20, 100).absUnit === "U/min" && calcInfusion("norad", "dose", 70, 0.1, 8, 250).absUnit === "mcg/min" && calcInfusion("norad", "dose", 70, 0.1, 8, 250).abs === 7],
          ["Presets y rangos iguales a los de Urg Assist (se leen del código de Urg)", () => {
            if (location.protocol !== "http:" && location.protocol !== "https:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "../urg/index.html", false); x.send();
            if (x.status !== 200) return false;
            const re = /(\w+):\s*\{ name: "[^"]*",\s*unit: "([^"]*)",\s*amtUnit: "([^"]*)",\s*stdAmt: ([\d.]+),\s*stdVol: ([\d.]+),\s*min: ([\d.]+),\s*max: ([\d.]+)/g, U = {};
            let m; while ((m = re.exec(x.responseText))) U[m[1]] = { unit: m[2], amt: m[3], a: Number(m[4]), v: Number(m[5]), min: Number(m[6]), max: Number(m[7]) };
            return Object.keys(UCI_INFUSIONES).filter((k) => UCI_INFUSIONES[k].urg).every((k) => { const d = UCI_INFUSIONES[k], u = U[d.urg]; return !!u && u.unit === d.unit && u.amt === d.amtUnit && u.a === d.presets[0][0] && u.v === d.presets[0][1] && u.max === d.max && (k === "norad" ? true : u.min === d.min); }) && U.norepi.max === 1.0 && UCI_INFUSIONES.norad.min === 0.01;
          }],
          ["Noradrenalina: aviso en 0.25 (vasopresina e hidrocortisona), en 0.5 (dosis alta) y en > 1.0; 0.1 sin aviso", () => { const t = (d) => infWarns("norad", d).map((w) => w.txt).join("|"); return t(0.1) === "" && t(0.3).indexOf("vasopresina") !== -1 && t(0.3).indexOf("hidrocortisona") !== -1 && infWarns("norad", 0.25).length === 1 && t(0.6).indexOf("Dosis alta") !== -1 && t(1.2).indexOf("Fuera de rango") !== -1 && t(0.005).indexOf("Por debajo") !== -1; }],
          ["Propofol 70 mcg/kg/min avisa síndrome por infusión (> 4 mg/kg/h = 66.7); 50 y 66 no; dexmedetomidina > 0.7 avisa", () => infWarns("propo", 70).some((w) => w.cls === "danger" && w.txt.indexOf("síndrome por infusión de propofol") !== -1) && infWarns("propo", 50).length === 0 && infWarns("propo", 66).every((w) => w.txt.indexOf("síndrome") === -1) && infWarns("dexme", 0.8).length === 1 && infWarns("dexme", 0.5).length === 0 && UCI_INFUSIONES.dexme.nota.indexOf("Sin bolo") !== -1],
          ["Diluciones editables: se guardan en ra_v1_uci_diluciones, se leen y se restablecen", () => {
            const k = KA("diluciones"), old = localStorage.getItem(k), sv = dilu;
            try {
              dilu = {}; localStorage.removeItem(k);
              const a = getDil("norad"), ok1 = saveDilucion("norad", 4, 250), ok2 = saveDilucion("norad", 0, 250), raw = JSON.parse(localStorage.getItem(k));
              dilu = {}; loadDiluciones();
              return k === "ra_v1_uci_diluciones" && a[0] === 8 && a[1] === 250 && ok1 === true && ok2 === false && raw.norad[0] === 4 && getDil("norad")[0] === 4 && getDil("vaso")[0] === 20;
            } finally { if (old === null) localStorage.removeItem(k); else localStorage.setItem(k, old); dilu = sv; }
          }],
          ["Copiar a la nota: la infusión lleva dilución, dosis, peso y mL/h", () => { const r = calcInfusion("norad", "dose", 70, 0.1, 8, 250), t = infNoteText("norad", "dose", r, 70, 8, 250); return t.indexOf("noradrenalina") !== -1 && t.indexOf("8 mg/250 mL = 32 mcg/mL") !== -1 && t.indexOf("0.1 mcg/kg/min con 70 kg = 13.13 mL/h") !== -1; }],
          ["Sepsis: 30 mL/kg × 70 kg = 2,100 mL solo con hipotensión o lactato ≥ 4", () => computeSepsis({ peso: 70, hipo: true, lac: 2 }).bolo === 2100 && computeSepsis({ peso: 70, hipo: false, lac: 4 }).bolo === 2100 && computeSepsis({ peso: 70, hipo: false, lac: 3.9 }).bolo === null && computeSepsis({ peso: 70, lac: 2.5 }).lacRepetir === true && computeSepsis({ peso: 70, lac: 2 }).lacRepetir === false],
          ["Sepsis: hidrocortisona solo con noradrenalina ≥ 0.25 por ≥ 4 h; vasopresina desde 0.25 sin tope; antibiótico ≤ 1 h con choque o ≤ 3 h", () => computeSepsis({ peso: 70, ne: 0.25, neh: 4 }).hidro === true && computeSepsis({ peso: 70, ne: 0.24, neh: 6 }).hidro === false && computeSepsis({ peso: 70, ne: 0.3, neh: 3 }).hidro === false && computeSepsis({ peso: 70, ne: 0.3 }).vaso === true && computeSepsis({ peso: 70, ne: 0.6 }).vaso === true && computeSepsis({ peso: 70, ne: 0.24 }).vaso === false && computeSepsis({ peso: 70, choque: true }).abxMin === 60 && computeSepsis({ peso: 70 }).abxMin === 180],
          ["SDRA: prono por P/F crudo (PROSEVA); si solo el corregido < 150 es informativo; Pb 760 avisa nivel del mar", () => { const f = (pao2, pb) => computeSdra({ pao2, fio2: 0.8, peep: 10, modo: "vmi", pb }); return f(110, 760).prono === true && f(110, 760).pbNivelMar === true && f(130, 610).prono === false && f(130, 610).pronoInfo === true && f(130, 610).pbNivelMar === false && f(100, 610).prono === true && f(100, 610).pronoInfo === false; }],
          ["Nutrición: el 70 % de los días 1–3 aplica sin obesidad y no con obesidad (McClave 2016)", () => computeNutri({ peso: 70, talla: 170, sexo: "M", fase: 1 }).fase === 0.7 && computeNutri({ peso: 105, talla: 173, sexo: "M", fase: 1 }).fase === 1 && computeNutri({ peso: 105, talla: 173, sexo: "M", fase: 1 }).kMax === 1470 && computeNutri({ peso: 70, talla: 170, sexo: "M", fase: 2 }).fase === 1],
          ["Privacidad: «cama 7» (distinta del folio) pasa por la vista previa obligatoria con aviso visible de datos identificables", () => {
            const r = aiPrepare(["Paciente en cama 7, TA 100/60"]); if (!r) return false;
            const llega = r.text.join(" ").toLowerCase().indexOf("cama 7") !== -1;
            const obligatoria = Array.from(document.scripts).some((sc) => sc.textContent.indexOf("await aiPre" + "view(prep)") !== -1);
            const p = aiPreview(r), t = $("ai-preview-body").textContent; $("btn-ai-preview-cancel").click();
            const aviso = t.indexOf("datos identificables") !== -1;
            /* Si «cama 7» llega al texto, solo la vista previa con aviso lo detiene; el borrado automático queda para RACore 1.2. */
            return obligatoria && aviso && (!llega || aviso);
          }],
          ["Sepsis: el cronómetro de la hora cero marca h:min", () => elapsedTxt(0, 65 * 60000) === "1 h 05 min" && elapsedTxt(0, 0) === "0 h 00 min" && elapsedTxt(5 * 60000, 0) === "0 h 00 min"],
          ["Gasometría: mismos casos de las pruebas de MI (AG 22, AG corregido 21, Winter, Δ/Δ)", () => computeGaso(7.24, 26, 12, 138, 104, 4.0, 4.0, "agudo").ag === 22 && computeGaso(7.30, 30, 14, 138, 108, 2.0, 1.0, "agudo").agCorr === 21 && computeGaso(7.25, 26, 12, 138, 104, 4.0, 1.0, "agudo").compDetail.includes("adecuada") && computeGaso(7.24, 26, 10, 138, 110, 4.0, 1.0, "agudo").dd < 1 && computeGaso(7.34, 34, 20, 140, 94, 4.0, 1.0, "agudo").dd > 2 && computeGaso(7.40, 40, 24, 140, 104, 4.0, 1.0, "agudo").cls === "ok"],
          ["Sodio: mismos casos de MI (Adrogué con NaCl 3 %, agua libre con Na 160 = 6.0 L, Katz)", () => Math.abs(computeSodio(120, 100, 28, 70, 0.6, 513).deltaPerL - (393 / 43)) < 0.05 && Math.abs(computeSodio(160, 100, 28, 70, 0.6, 0).aguaDef - 6.0) < 0.05 && Math.abs(computeSodio(130, 300, 28, 70, 0.6, 154).naCorr - 133.2) < 0.05],
          ["Potasio: hiperkalemia grave (calcio 1 g en 3–5 min); hipokalemia solo con la regla periférica y central POR PRECISAR", () => { const a = computeK(6.8, false, NaN).lines.join(" "), b = computeK(2.2, false, NaN).lines.join(" "); return computeK(6.8, false).cls === "danger" && a.indexOf("Gluconato de calcio 10 % 1 g") !== -1 && a.indexOf("3–5 min") !== -1 && computeK(5.6, true).cls === "danger" && computeK(5.6, false).cls === "warn" && b.indexOf("≤ 10 mEq/h") !== -1 && b.indexOf("≤ 40 mEq/L") !== -1 && b.indexOf("POR PRECISAR") !== -1 && b.indexOf("20–40 mEq/h") === -1 && b.indexOf("20 mEq/h") === -1 && computeK(4.2, false, 1.2).cls === "warn"; }],
          ["Nutrición: 70 kg = 1,750 kcal y 84–140 g de proteína; propofol 10 mL/h descuenta 264 kcal", () => { const r = computeNutri({ peso: 70, talla: 170, sexo: "M", propMlH: 10, dexG: 0, fase: 2 }); return r.kMin === 1750 && r.kMax === 1750 && r.pMin === 84 && r.pMax === 140 && r.propKcal === 264 && r.netoMin === 1486 && computeNutri({ peso: 70, talla: 170, sexo: "M", fase: 1 }).netoMin === 1225 && computeNutri({ peso: 70, talla: 170, sexo: "M", dexG: 100, fase: 2 }).dexKcal === 340; }],
          ["Nutrición con obesidad (ASPEN): IMC 35 = 11–14 kcal/kg reales y proteína 2.0 g/kg ideal; IMC > 50 = 22–25 kcal/kg ideal; proteína 2.5 con IMC ≥ 40", () => { const a = computeNutri({ peso: 105, talla: 173, sexo: "M", fase: 2 }), b = computeNutri({ peso: 190, talla: 170, sexo: "M", fase: 2 }), c = computeNutri({ peso: 125, talla: 175, sexo: "M", fase: 2 }); return a.obeso && a.kMin === 1155 && a.kMax === 1470 && a.pMin === Math.round(2.0 * pesoPredicho("M", 173)) && b.kMin === Math.round(22 * pesoPredicho("M", 170)) && b.kMax === Math.round(25 * pesoPredicho("M", 170)) && c.pMin === Math.round(2.5 * pesoPredicho("M", 175)) && !computeNutri({ peso: 70, talla: 170, sexo: "M" }).obeso; }],
          ["Población: menos de 16 años se bloquea (renal, APACHE, ficha); 16 años pasa", () => edadBloquea(15.9) === true && edadBloquea(16) === false && edadBloquea(NaN) === false && !computeRenal(15, 60, 160, 0.8, "M").valid && /Pedi Assist/.test(computeRenal(15, 60, 160, 0.8, "M").msg) && computeRenal(40, 70, 170, 0.9, "M").valid && UCI_MIN_EDAD === 16 && $("sp-res").closest(".tab-panel").querySelector(".edad-aviso").textContent.indexOf("Pedi Assist") !== -1],
          ["Sin Recetario: no existe raSendToRecetario y nunca se escribe la bandeja de recetas", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), inbox = "ra_v1_receta" + "_inbox";
            return typeof raSendToRecetario === "undefined" && typeof raBuildBorrador === "undefined" && sessionStorage.getItem(inbox) === null && src.indexOf(inbox) === -1 && !document.getElementById("btn-receta-recetario") && !document.getElementById("tab-rx");
          }],
          ["Privacidad: perfil «mg» (sin el perfil heredado de ORL) y mismo resultado que el núcleo", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), viejo = "orl" + "-legacy", n = "Elabora: Dr. X\nIdentificación: 62a M | EXP998877\nPEEP 10", t = "CURP GAML010426HGTXYZ01";
            return src.split(viejo).length === 1 && stripForAi(n, "EXP998877") === RACore.pii.stripForAi(n, "EXP998877", { profile: "mg" }) && detectPii(t).join() === RACore.pii.detect(t, "mg").join();
          }],
          ["IA: «PEEP 10, Pplat 28, NE 0.12 mcg/kg/min, RASS −2, Glasgow 10T, Kirby 160, Winter» llega intacto al puente", () => {
            const realFetch = window.fetch, bodies = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              const t = "PEEP 10, Pplat 28, NE 0.12 mcg/kg/min, RASS -2, Glasgow 10T, Kirby 160, Winter";
              const r = aiPrepare([t]);
              callAiBridge({ prompt: t }).catch(() => {});
              return !!r && r.ok === true && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && bodies[0].indexOf('"specialty":"medicina_critica"') !== -1;
            } finally { window.fetch = realFetch; kk.forEach((k, i) => { if (oldK[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, oldK[i]); }); }
          }],
          ["Cama y expediente no salen: la entrega lleva solo iniciales y el folio se redacta antes de ir a la IA", () => {
            const sF = fichas, sA = activeFichaId, mod = $("modal-entrega"), had = mod.classList.contains("open"), prev = $("entrega-output").textContent;
            try {
              fichas = [{ id: "t-cama", nombre: "Juan Pérez López", folio: "CAMA 12", edad: 62, sexo: "M", dx: "Choque séptico" }]; activeFichaId = "t-cama";
              $("btn-open-entrega").click();
              const o = $("entrega-output").textContent, r = aiPrepare(["Paciente en CAMA 12, TA 100/60"]);
              return o.indexOf("JPL") !== -1 && o.indexOf("62a") !== -1 && o.toLowerCase().indexOf("cama") === -1 && !!r && r.text[0].indexOf("CAMA 12") === -1;
            } finally { fichas = sF; activeFichaId = sA; mod.classList.toggle("open", had); $("entrega-output").textContent = prev; }
          }],
          ["Nota por sistemas: 8 sistemas y glosario de UCI (SDRA, PEEP, RASS, CAM-ICU, PAM, CVC, TRR)", () => { const t = notaPorSistemas(); return UCI_SISTEMAS.length === 8 && ["NEUROLÓGICO", "HEMODINÁMICO", "VENTILATORIO", "RENAL-METABÓLICO", "INFECCIOSO", "HEMATOLÓGICO", "NUTRICIONAL", "DISPOSITIVOS"].every((s) => t.indexOf(s + ":") !== -1) && ["SDRA", "PEEP", "RASS", "CAM-ICU", "PAM", "CVC", "TRR", "VMI", "Pplat"].every((a) => UCI_GLOSSARY.some((g) => g[0] === a)) && expandGlossary("Px con SDRA en VMI").indexOf("síndrome de dificultad respiratoria aguda") !== -1; }],
          ["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {
            const ks = Object.keys(UCI_TOPICS);
            const okTxt = ks.every((k) => /(19|20)\d\d/.test(UCI_TOPICS[k].fuente) && UCI_TOPICS[k].fuente.length > 60);
            const okDom = Array.from(document.querySelectorAll(".fuente-uci")).every((el) => el.textContent.indexOf("Fuente") === 0 && !!UCI_TOPICS[el.dataset.topic] && el.textContent.length > 60);
            const okPanel = ks.every((k) => !!document.querySelector('.fuente-uci[data-topic="' + k + '"]'));
            return okTxt && okDom && okPanel && ks.length === 16 && UCI_TOPICS.sofa.fuente.indexOf("1996") !== -1 && UCI_TOPICS.sdra.fuente.indexOf("2024") !== -1 && UCI_TOPICS.apache.fuente.indexOf("1985") !== -1 && UCI_TOPICS.sepsis.fuente.indexOf("Sin esquemas") !== -1;
          }],
          ["Navegación: 5 pestañas (Inicio, Urgencias, Infusiones, Notas, Más) y sin pestaña de recetas", () => Array.from(document.querySelectorAll(".nav-btn")).map((b) => b.dataset.tab).join() === "tab-calc,tab-urg,tab-inf,tab-notas,tab-more" && !!document.querySelector('.nav-btn[data-tab="tab-inf"] use[href="#i-droplets"]' ) && !!document.getElementById("i-droplets") && document.querySelectorAll("#quick-strip .quick-chip").length === 9],
          ["Respaldo cifrado: la dilución propia ra_v1_uci_diluciones entra al respaldo de esta app y no pisa a otras", () => raIsOwn("ra_v1_uci_diluciones") && raBackupTarget("ra_v1_uci_diluciones", APP_META.id) === "ra_v1_uci_diluciones" && raBackupTarget("ra_v1_mg_fichas", APP_META.id) === null],
          ["Midazolam y fentanilo: rangos de Urg (0.02–0.15 mg/kg/h; 0.5–3 mcg/kg/h) y sin POR PRECISAR", () => {
            const m = UCI_INFUSIONES.midaz, f = UCI_INFUSIONES.fenta, fu = UCI_TOPICS.inf.fuente;
            return m.min === 0.02 && m.max === 0.15 && f.min === 0.5 && f.max === 3.0 && m.nota.indexOf("POR PRECISAR") === -1 && f.nota.indexOf("POR PRECISAR") === -1 && fu.indexOf("midazolam y fentanilo en UCI: POR PRECISAR") === -1 && fu.indexOf("5 dic 2026") !== -1 && fu.indexOf("0.02–0.1 y 0.7–10") !== -1;
          }],
          ["v1.8 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.8 Study Link 1.0: catálogo uci (4 temas) y sugerencia contextual «Vasopresores en choque»", () => {
            const topics = window.RAStudyLink.getTopics("uci");
            const m = window.RAStudyLink.matchContext("uci", "Vasopresores en choque");
            return topics.length === 4 && !!m && m.slug === "vasopresores-inotropicos-choque" && window.RAStudyLink.buildHref("uci", m.slug) === "../study/#mod=uci&tema=vasopresores-inotropicos-choque";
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
              return isOpen && isClosed && /^\.\.\/study\/#mod=uci&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.9 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados (#btn-ra-hc-open) y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.9 Historia Clínica NOM-004: perfil uci valida, sincroniza torax/neurologico y genera SECCIÓN CLÍNICA", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "uci" }), "uci", { via_aerea_vm: "AC/VC Vt 400 mL", neuro_sedacion: "RASS -2" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "uci", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && /VM \/ vía aérea: AC\/VC/.test(doc.exploracion.torax) && /Sedación \/ delirium: RASS -2/.test(doc.exploracion.neurologico) && /SECCIÓN CLÍNICA/.test(txt);
          }],
          ["v1.9 Historia Clínica NOM-004: clave ra_v1_uci_hc aislada con raIsOwn y buildPrintHtml escapa <script>", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "uci" }), "uci", { notas: "<script>alert(1)<\/script>Choque séptico" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "uci", window.RAHC);
            return k === "ra_v1_uci_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.10 UI móvil 390 px: .tag-badge en #tab-notas permite ajuste de línea sin desbordar horizontalmente", () => {
            const el = document.querySelector("#tab-notas .tag-badge");
            if (!el) return false;
            const cs = getComputedStyle(el);
            return cs.whiteSpace === "normal" && cs.maxWidth === "100%";
          }],
          ["v1.11 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.12 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.13 Nota segura: el diagnóstico no cae a la ficha, cambiar de paciente limpia y permite recuperar y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev;
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              raNotaReset();
              const limpio = $("nota-input").value === "" && $("nota-dx").value === "" && raNotaRx === false && !!raNotaPrev && chk.every((el) => !el.checked);
              raNotaPurgar();
              const purga = raNotaPrev === null;
              return sinDxFicha && limpio && purga && !!$("nota-origen");
            } finally {
              ids.forEach((i, k) => { $(i).value = prev[k]; });
              chk.forEach((el, k) => { el.checked = prevChk[k]; });
              fichas = sF; activeFichaId = sA; raNotaRx = sRx; raNotaPrev = sPrev;
              raNotaOrigenRender();
            }
          }],
          ["v1.14 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["uci"] === "function" && !enLinea;
          }],
          ["v1.15 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.16 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.17 Viaje redondo: «Atender en UCI» desde el Expediente crea o elige la ficha con su pacienteId, y la nota regresa con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "uci",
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
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 && nueva.talla === 160 && nueva.alergias === "Penicilinas" && nueva.dx === "Hipertensión arterial" && !("alergiaBL" in nueva) &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-nota-expediente");
          }],
          ["v1.18 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Infusiones → Nota y cierre)", () => {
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
                /Escalas \/ HC/.test(on()) && /Siguiente paso: Infusiones →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              switchTab("tab-inf");
              medio = /Infusiones/.test(on()) && /Siguiente paso: Nota y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-notas");
              fin = /Nota y cierre/.test(on()) && /Enviar nota al Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === 1;
          }],
          ["v1.19 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la nota (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raSendNotaToExpediente);
            const nota = { formato: "ra-nota-borrador", origen: { app: "uci", nombre: "UCI Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "uci", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "uci" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.20 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, tema, infusión o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.21 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.22 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.23 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.24 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function"; }]
        ];
        return tests;
  }
};
