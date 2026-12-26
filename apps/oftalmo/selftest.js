/* OFTALMO · autodiagnóstico determinístico de Resident Assist (apps/oftalmo/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["oftalmo"] = function (__raAmbito) {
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
            const okW = RAScribe.validateTranscribeResponse({ text: "ojo rojo agudo", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "ojo rojo agudo", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "ojo rojo agudo", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "oftalmologia", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "oftalmologia";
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
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "oftalmo", core: RAC });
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
                /^nb_/.test(b.id) && b.origen.app === "oftalmo" && b.nota.diagnostico === "Padecimiento de prueba" &&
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
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl", "ficha-alergia-sulfa", "ficha-embarazo"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-talla", "ficha-cr", "ficha-asma", "ficha-brady", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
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
          ["v1.11 Escriba: secciones (incluidas las de Oftalmo) se agregan con etiqueta sin borrar la nota; vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Ojo rojo OD de 1 día.";
              raScribeWrite("nota-input#Agudeza visual OD/OI", "OD 20/40, OI 20/20.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Datos de alarma oftalmológica", "Sin baja súbita de visión.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Lubricante ocular.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "78 lpm", "insertar"); const okFc = fc.value === "78";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "78";
              raScribeWrite("nv-ta", "TA 120 / 80 mmHg", "insertar");
              return v1 === "Ojo rojo OD de 1 día.\n\nAgudeza visual OD/OI: OD 20/40, OI 20/20." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nDatos de alarma oftalmológica: Sin baja súbita de visión.".length) === "\n\nDatos de alarma oftalmológica: Sin baja súbita de visión." &&
                v3 === "Plan: Lubricante ocular." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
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
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "58", sexo: "F", dx: "Glaucoma" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] Tonometría OD/OI", "[ALTA] Tonometría OD/OI", "[MEDIA] Campimetría"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] Tonometría OD/OI", "[MEDIA] Campimetría"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] Tonometría OD/OI; [MEDIA] Campimetría") !== -1;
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
          ["OTS: sin percepción de luz + rotura de globo + DR = 26 puntos, categoría 1", () => { const r = otsScore({ va: "npl", rotura: true, dr: true }); return r.raw === 26 && r.cat === 1 && r.prob[0] === 73; }],
          ["OTS: AV ≥ 20/40 sin lesiones = 100 puntos, categoría 5, 92 % termina ≥ 20/40", () => { const r = otsScore({ va: "good" }); return r.raw === 100 && r.cat === 5 && r.prob[4] === 92; }],
          ["OTS: PL o MM + defecto pupilar aferente = 60, categoría 2", () => { const r = otsScore({ va: "lpmm", dpaa: true }); return r.raw === 60 && r.cat === 2; }],
          ["OTS: 20/200–20/50 + lesión perforante = 76, categoría 3", () => { const r = otsScore({ va: "mid", perf: true }); return r.raw === 76 && r.cat === 3 && r.prob[4] === 44; }],
          ["OTS: 1/200–19/200 + endoftalmitis + DR = 52, categoría 2", () => { const r = otsScore({ va: "cd", endof: true, dr: true }); return r.raw === 52 && r.cat === 2; }],
          ["OTS: límites de categoría 44/45, 65/66, 80/81 y 91/92", () => [44, 45, 65, 66, 80, 81, 91, 92].map(otsCategory).join("") === "12233445"],
          ["OTS: cada categoría suma 100 % y sin AV inicial no calcula", () => [1, 2, 3, 4, 5].every((c) => OTS_PROB[c].reduce((a, b) => a + b, 0) === 100) && otsScore({ va: "" }).valid === false],
          ["Agudeza: 20/200 = decimal 0.1 y logMAR 1.00; 20/20 = logMAR 0", () => { const r = avAnalyze("snellen", 20, 200); return Math.abs(r.decimal - 0.1) < 1e-12 && Math.abs(r.logmar - 1) < 1e-9 && Math.abs(snellenToLogMAR(20, 20)) < 1e-12; }],
          ["Agudeza: 20/40 = 6/12 métrico y logMAR 0.30; 20/25 = 6/7.5", () => avAnalyze("snellen", 20, 40).metrico === "6/12" && Math.abs(snellenToLogMAR(20, 40) - 0.301) < 0.001 && avAnalyze("snellen", 20, 25).metrico === "6/7.5"],
          ["Agudeza: denominador 0 o fuera de rango no calcula", () => !avAnalyze("snellen", 20, 0).valid && !avAnalyze("snellen", 0, 40).valid && !avAnalyze("snellen", 20, 5000).valid && !avAnalyze("zzz").valid],
          ["Agudeza baja: CD 1.85, MM 2.3, PL 2.7 y NPL 2.9 logMAR", () => [avAnalyze("cd").logmar, avAnalyze("mm").logmar, avAnalyze("pl").logmar, avAnalyze("npl").logmar].join() === "1.85,2.3,2.7,2.9"],
          ["Agudeza → categoría OTS (20/40, 20/50, 20/400, CD, MM, NPL)", () => [avAnalyze("snellen", 20, 40).ots, avAnalyze("snellen", 20, 50).ots, avAnalyze("snellen", 20, 400).ots, avAnalyze("cd").ots, avAnalyze("mm").ots, avAnalyze("npl").ots].join() === "good,mid,cd,cd,lpmm,npl"],
          ["Roper-Hall: córnea 2 + isquemia > 1/2 = grado IV; 1 y 1 = I; 3 y 2 = III", () => roperHall(2, 4).grado === "IV" && roperHall(1, 1).grado === "I" && roperHall(3, 2).grado === "III" && !roperHall("", "").valid],
          ["Dua: 0 h/0 % = I; 3 h/30 % = II; 4 h/60 % = IV; 12 h/100 % = VI", () => duaGrade(0, 0).grado === "I" && duaGrade(3, 30).grado === "II" && duaGrade(4, 60).grado === "IV" && duaGrade(12, 100).grado === "VI" && !duaGrade("", "").valid],
          ["Dua: 7 h de limbo con 40 % de conjuntiva = IV (se toma el más grave)", () => duaGrade(7, 40).grado === "IV" && duaGrade(7, 40).pron === "Bueno a reservado"],
          ["pH: 6.5 y 8.5 siguen irrigando, 7.2 llegó a la meta, vacío = sin dato", () => phStatus(6.5).ok === false && phStatus(8.5).ok === false && phStatus(7.2).ok === true && phStatus(7.0).ok === true && phStatus("") === null],
          ["Ojo rojo: sin banderas = manejo en primer contacto", () => redEyeTriage({}).nivel === "ok"],
          ["Ojo rojo: baja visual, pupila anormal o trauma = amenaza visual", () => redEyeTriage({ bv: true }).nivel === "danger" && redEyeTriage({ pu: true }).nivel === "danger" && redEyeTriage({ tr: true }).nivel === "danger"],
          ["Ojo rojo: dolor, fotofobia o lente de contacto = referir en ≤ 24 h", () => redEyeTriage({ dp: true }).nivel === "warn" && redEyeTriage({ lc: true }).nivel === "warn" && redEyeTriage({ dp: true, bv: true }).nivel === "danger"],
          ["Conjuntivitis: acuosa + adenopatía = viral; mucopurulenta + párpados pegados = bacteriana; prurito + filante = alérgica", () => conjOrientacion({ ac: true, ad: true }).tipo === "viral" && conjOrientacion({ mp: true, pp: true }).tipo === "bacteriana" && conjOrientacion({ pr: true, fi: true }).tipo === "alergica"],
          ["Conjuntivitis: sin datos o empate = indeterminada", () => conjOrientacion({}).tipo === "indeterminada" && conjOrientacion({ ac: true, mp: true }).tipo === "indeterminada"],
          ["Conjuntivitis: baja visual o lentes de contacto obligan a referir; sin banderas no", () => conjDerivar({ bv: true }).length === 1 && conjDerivar({ lc: true }).length === 1 && conjDerivar({}).length === 0],
          ["Glaucoma agudo: dolor + ojo rojo + pupila media = alta; síntomas sin signos = baja", () => acgSospecha({ dp: true, ro: true, pm: true }) === "alta" && acgSospecha({}) === "baja" && acgSospecha({ nv: true }) === "baja"],
          ["Glaucoma agudo: halos + ojo rojo o PIO ≥ 30 = posible", () => acgSospecha({ hv: true, ro: true }) === "posible" && acgSospecha({ pio: 35 }) === "posible" && acgSospecha({ pio: 18 }) === "baja"],
          ["Pérdida visual: indolora con rojo cereza = OACR; cortina o fotopsias = desprendimiento", () => pvsSospechas(40, { pv: true, rc: true }).some((x) => x.dx.indexOf("OACR") !== -1) && pvsSospechas(40, { pv: true, ct: true }).some((x) => x.dx.indexOf("Desprendimiento") !== -1) && !pvsSospechas(40, { pv: true, dp: true, rc: true }).some((x) => x.dx.indexOf("central") !== -1)],
          ["Arteritis: ≥ 50 años + pérdida visual + claudicación mandibular = pedir VSG/PCR y esteroide ya", () => { const g = gcaWorkup(72, { pv: true, cm: true }); return g.pedirLab === true && g.esteroideYa === true; }],
          ["Arteritis: < 50 años no activa; ≥ 50 con pérdida visual aislada pide VSG/PCR sin esteroide automático", () => { const a = gcaWorkup(45, { pv: true, cm: true }), b = gcaWorkup(60, { pv: true }); return a.pedirLab === false && a.esteroideYa === false && b.pedirLab === true && b.esteroideYa === false; }],
          ["VSG: límite superior por edad (hombre 60 a = 30 mm/h; mujer 60 a = 35 mm/h)", () => vsgLimite(60, "M") === 30 && vsgLimite(60, "F") === 35 && isNaN(vsgLimite("", "M"))],
          ["Dosis: acetazolamida se bloquea con alergia a sulfas o TFG < 10", () => validateDoses(["acetazolamida"], { sulfa: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["acetazolamida"], { tfg: 8 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["acetazolamida"], { tfg: 30 }).every((w) => w.indexOf("⛔") !== 0) && validateDoses(["acetazolamida"], { tfg: 90 }).length === 0],
          ["Dosis: timolol con asma y brimonidina en menores de 2 años se bloquean", () => validateDoses(["timolol"], { asma: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["brimonidina"], { edad: 1 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["brimonidina"], { edad: 30 }).length === 0],
          ["Dosis: paracetamol con hepatopatía avisa 2 g/día; PediDose respeta el tope", () => validateDoses(["paracetamol"], { hepato: true }).some((w) => w.indexOf("2000") !== -1) && pediDose(40, 50, 1000) === 1000 && pediDose(10, 15, 500) === 150 && pediDose(20, 15, 500) === 300],
          ["Dosis: moxifloxacino sistémico se bloquea en menores de 18 años", () => validateDoses(["moxi_sis"], { edad: 12 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["moxi_sis"], { edad: 40 }).length === 0],
          ["Catálogo: cada fármaco trae dosis, máximo, ajuste pediátrico y renal", () => Object.keys(OFT_DRUGS).every((k) => { const d = OFT_DRUGS[k]; return ["gen", "pres", "dosis", "max", "ped", "renal"].every((c) => typeof d[c] === "string" && d[c].length > 3) && typeof d.rx === "boolean"; })],
          ["Catálogo: máximos numéricos (prednisona 60, metilprednisolona 1000, acetazolamida 1000, moxifloxacino 400, paracetamol 4000)", () => OFT_DRUGS.prednisona.maxMg === 60 && OFT_DRUGS.metilpred.maxMg === 1000 && OFT_DRUGS.acetazolamida.maxMg === 1000 && OFT_DRUGS.moxi_sis.maxMg === 400 && OFT_DRUGS.paracetamol.maxMg === 4000 && OFT_DRUGS.prednisona.max.indexOf("60") !== -1],
          ["v1.3: Marco nacional — citas GPC IMSS presentes; sin «AAO-HNSF», sin «cenetec-difusion» y sin «GPC CENETEC: POR PRECISAR»", () => { const f = (k) => OFT_PROTOS[k].fuente; const todas = Object.keys(OFT_PROTOS).map(f).join(" | "); return ["conj_viral", "conj_bact", "conj_alerg"].every((k) => f(k).indexOf("IMSS-035-08") !== -1) && f("glaucoma").indexOf("IMSS-163-09") !== -1 && f("oacr_dr").indexOf("IMSS-427-10") !== -1 && f("oacr_dr").indexOf("AHA/ASA 2021") !== -1 && f("globo").indexOf("IMSS-424-10") !== -1 && f("globo").indexOf("IMSS-520-11") !== -1 && f("quimica").indexOf("Sin GPC mexicana") !== -1 && f("arteritis").indexOf("Sin GPC mexicana") !== -1 && todas.indexOf("AAO-HNSF") === -1 && todas.indexOf("cenetec-difusion") === -1 && todas.indexOf("GPC CENETEC") === -1 && buildProtocolData("oacr_dr", {}).guide.indexOf("AAO-HNSF") === -1 && buildProtocolData("oacr_dr", {}).guide.indexOf("(AHA/ASA 2021)") !== -1; }],
          ["Protocolos: cada uno cita guía con año y la fuente se imprime en la guía", () => Object.keys(OFT_PROTOS).every((k) => /(19|20)\d\d/.test(OFT_PROTOS[k].fuente) && buildProtocolData(k, {}).guide.indexOf("Fuente: " + OFT_PROTOS[k].fuente) !== -1)],
          ["Protocolos: solo usan fármacos del catálogo, todos los tiles existen y la guía lista máximo y ajuste renal", () => Object.keys(OFT_PROTOS).every((k) => OFT_PROTOS[k].items.every((i) => OFT_DRUGS[i]) && OFT_PROTOS[k].items.every((i) => buildProtocolData(k, {}).guide.indexOf(OFT_DRUGS[i].max) !== -1 && buildProtocolData(k, {}).guide.indexOf(OFT_DRUGS[i].renal) !== -1)) && Array.from(document.querySelectorAll("#rx-proto-grid .tile")).every((t) => OFT_PROTOS[t.dataset.proto]) && Array.from(document.querySelectorAll(".tile-grid button[data-calc]")).every((b) => $("calc-" + b.dataset.calc))],
          ["Glosario expande PIO, OD y DPAA", () => { const t = expandGlossary("PIO elevada en OD con DPAA"); return t.indexOf("presión intraocular") !== -1 && t.indexOf("ojo derecho") !== -1 && t.indexOf("defecto pupilar aferente relativo") !== -1; }],
          ["Privacidad: detecta CURP, teléfono de 10 dígitos y correo", () => detectPii("CURP GAML010426HGTXYZ01").indexOf("CURP") !== -1 && detectPii("Tel 4431234567").some((x) => x.indexOf("10") !== -1) && detectPii("a@b.mx").length === 1 && detectPii("AV OD 20/40, PIO 14").length === 0],
          ["Privacidad: iniciales seguras para la entrega de guardia", () => initialsOf("Juan Pérez López") === "JPL"],
          ["Claves clínicas con prefijo propio ra_v1_oftalmo_ (ninguna sin prefijo)", () => ["fichas", "active_ficha", "history", "modules"].every((n) => KA(n).indexOf("ra_v1_oftalmo_") === 0 && raIsOwn(KA(n)) && !raIsShared(KA(n))) && KA("fichas") === "ra_v1_oftalmo_fichas" && K("theme") === "ra_v1_theme"],
          ["Respaldo: lo compartido usa los nombres de CLAUDE.md y no pisa a otras apps", () => raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && raIsShared("ra_v1_hist_ttl") && !raIsShared("ra_v1_fichas") && raBackupTarget("ra_v1_oftalmo_fichas", APP_META.id) === "ra_v1_oftalmo_fichas" && raBackupTarget("ra_v1_mg_fichas", "mg-assist") === null && raBackupTarget("ra_v1_fichas", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000],
          ["Puente: texto de «text» y de «candidates»; rol compartido con Psiq (cada/inicio y pattern/anchor)", () => raBridgeText({ candidates: [{ content: { parts: [{ text: "ok" }] } }] }) === "ok" && raBridgeText({ ok: true, text: "t" }) === "t" && raBridgeText({}) === "" && raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === 5 && raRolRead({ pattern: 5, anchor: "2026-12-01" }).inicio === "2026-12-01" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).anchor === "2026-12-02" && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).pattern === 3 && raRolMerge({ turno: "N" }, { cada: 3, inicio: "2026-12-02" }).turno === "N"],
          ["Contrato del puente: specialty «oftalmologia», token en X-TyO-Token y sin campos del paciente", () => { const b = buildBridgeBody({ task: "texto", prompt: "x" }), h = bridgeHeaders("tk"); return b.specialty === "oftalmologia" && APP_META.specialty === "oftalmologia" && b.task === "texto" && Object.keys(b).every((k) => ["specialty", "task", "prompt", "contents", "systemInstruction"].indexOf(k) !== -1) && h["X-TyO-Token"] === "tk" && h["Content-Type"] === "application/json" && !("X-TyO-Token" in bridgeHeaders("")); }],
          ["Vision IA: re-codifica a JPEG (lado ≤ 1600 px) y mimeType siempre image/jpeg", () => {
            const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
            const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
            return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
          }],
          ["Vision IA: sin recorte ni candado de privacidad el botón de análisis queda bloqueado", () => { clearVisionImage(); const sinFoto = $("btn-vision-run").disabled === true; $("vision-pii-confirm").checked = true; updateVisionRunGate(); const sinRecorte = $("btn-vision-run").disabled === true; $("vision-pii-confirm").checked = false; updateVisionRunGate(); return sinFoto && sinRecorte && visionCropImg === null; }],
          ["Service worker: CACHE_NAME oftalmo-assist-v1.3 y limpieza solo de su prefijo", () => {
            if (location.protocol === "file:") return true;
            const x = new XMLHttpRequest(); x.open("GET", "./sw.js", false); x.send();
            return x.status === 200 && x.responseText.indexOf('const CACHE_NAME = "oftalmo-assist-v' + APP_META.version + '";') !== -1 && x.responseText.indexOf('k.startsWith("oftalmo-assist-")') !== -1 && x.responseText.indexOf('startsWith("mg-assist-")') === -1;
          }],
          ["Versión 1.30 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.30" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.30") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.30") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],
          ["Ficha: al cargar, el chip de paciente muestra las iniciales de la ficha activa", () => {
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
          ["Privacidad IA: stripForAi quita Elabora, Unidad y Céd., el folio en Identificación (conserva alergias) y no altera «FC 83» con folio «3»", () => {
            const nota = "Unidad / Servicio: Hospital X\nIdentificación: 40a M | Exp. 001234 | Alergias: sulfas\nFC 83 lpm, PIO 14\nElabora: Dr. X · Céd. Prof. 123\nCéd. 99";
            const s = stripForAi(nota, "Exp. 001234");
            const s3 = stripForAi("Identificación: 40a M | 3 | Alergias: ninguna\nFC 83 lpm", "3");
            const s4 = stripForAi("cama EXP9876 y EXP98765", "EXP9876");
            return !/Elabora|Unidad|Céd/.test(s) && s.indexOf("001234") === -1 && /40a M \| Alergias: sulfas/.test(s) && s.indexOf("FC 83 lpm") !== -1 &&
              s3.split("\n")[0] === "Identificación: 40a M | Alergias: ninguna" && s3.indexOf("FC 83 lpm") !== -1 && s4 === "cama y EXP98765" && stripForAi("a | b", "") === "a | b";
          }],
          ["Privacidad: detectPii marca expediente y fecha de nacimiento (Nac./FN) sin falsos positivos clínicos", () => detectPii("Exp. 001234").indexOf("número de expediente") !== -1 && detectPii("No. exp 5567").indexOf("número de expediente") !== -1 && detectPii("FN 12/03/1980").indexOf("fecha de nacimiento") !== -1 && detectPii("Nac. 01/02/1990").indexOf("fecha de nacimiento") !== -1 && detectPii("Fecha: 03/12/2026").length === 0 && detectPii("AV OD 20/40, PIO 14, FC 83 lpm").length === 0],
          ["Privacidad: la entrega de guardia lleva solo iniciales, edad, sexo y Dx (sin folio, nombre ni alergias)", () => {
            const fOld = fichas, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            let entrega = "";
            try {
              fichas = [{ id: "ra-test-priv", nombre: "Juan Pérez", edad: "40", sexo: "M", folio: "EXP987654", dx: "Glaucoma agudo", alergias: "penicilina" }];
              $("btn-open-entrega").click();
              entrega = $("entrega-output").textContent;
            } finally {
              fichas = fOld; $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
            return entrega.indexOf("EXP987654") === -1 && entrega.indexOf("Juan") === -1 && entrega.indexOf("penicilina") === -1 && entrega.indexOf("JP") !== -1 && entrega.indexOf("40a, M") !== -1 && entrega.indexOf("Glaucoma agudo") !== -1;
          }],
          ["Vision IA: el aviso biométrico del segmento anterior se ve solo en ese modo", () => { const m = $("vision-mode"), w = $("vision-bio-warn"), v0 = m.value; m.value = "ant"; m.dispatchEvent(new Event("change")); const a = !w.classList.contains("hidden"); m.value = "fo"; m.dispatchEvent(new Event("change")); const b = w.classList.contains("hidden"); m.value = v0; m.dispatchEvent(new Event("change")); return a && b && w.textContent.indexOf("biométricos") !== -1; }],
          ["Manitol 20 %: 5 mL por g con el peso (70 kg: 1.5 g/kg = 105 g = 525 mL; 2 g/kg = 140 g = 700 mL), ⛔ con IC, deshidratación o TFG < 30", () => manitolMl(70, 1).ml === 350 && manitolMl(70, 2).g === 140 && manitolMl(70, 2).ml === 700 && manitolMl(0, 1) === null && buildProtocolData("glaucoma", { peso: 70 }).guide.indexOf("525 mL") !== -1 && validateDoses(["manitol"], { ic: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { deshid: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { tfg: 20 }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["manitol"], { tfg: 90 }).length === 0],
          ["v1.9 Manitol (fila 43): adulto 1.5 g/kg en ≥ 30 min sin «POR PRECISAR»; niños 1–2 g/kg en 30–60 min; ⛔ con sangrado intracraneal activo", () => { const d = OFT_DRUGS.manitol, ad = buildProtocolData("glaucoma", { peso: 70, edad: 40 }).guide, pd = buildProtocolData("glaucoma", { peso: 20, edad: 8 }).guide;
            return d.dosis.indexOf("POR PRECISAR") === -1 && d.ped.indexOf("POR PRECISAR") === -1 && /1\.5 g\/kg/.test(d.dosis) && /1–2 g\/kg/.test(d.ped) && manitolMl(70, 1.5).g === 105 && manitolMl(70, 1.5).ml === 525 && ad.indexOf("105 g (525 mL)") !== -1 && ad.indexOf("dosis inicial POR PRECISAR") === -1 && pd.indexOf("20 g (100 mL) a 2 g/kg = 40 g (200 mL), en 30–60 min") !== -1 && validateDoses(["manitol"], { hic: true }).some((w) => w.indexOf("⛔ NEURO") === 0) && !!$("rx-hic"); }],
          ["Acetazolamida: día 1 hasta 1,250 mg y tope 1,000 mg/24 h; ⛔ con hepatopatía grave, hipopotasemia o acidosis; pediatría máx. 750 mg/día", () => OFT_DRUGS.acetazolamida.dosis.indexOf("1,250 mg") !== -1 && OFT_DRUGS.acetazolamida.dosis.indexOf("1,000 mg/24 h") !== -1 && OFT_DRUGS.acetazolamida.ped.indexOf("máx. 750 mg/día") !== -1 && ["hepato", "hipok", "acidosis"].every((k) => { const c = {}; c[k] = true; return validateDoses(["acetazolamida"], c).some((w) => w.indexOf("⛔") === 0); })],
          ["v1.8 Acetazolamida (fila 42): adulto y renal sin «POR PRECISAR» con cita; niños 2.5 → 5–7 mg/kg 2–3 veces al día (máx. 750; ya no 20–40 mg/kg); embarazo: evitar en el 1.er trimestre", () => { const d = OFT_DRUGS.acetazolamida, r = validateDoses(["acetazolamida"], { tfg: 30 }).join(" "), e = validateDoses(["acetazolamida"], { embarazo: true }).join(" ");
            return d.dosis.indexOf("POR PRECISAR") === -1 && d.max.indexOf("POR PRECISAR") === -1 && /ficha FDA 2026/.test(d.dosis) && d.renal.indexOf("POR PRECISAR") === -1 && /Aronoff/.test(d.renal) && d.ped.indexOf("20–40") === -1 && d.ped.indexOf("2.5 mg/kg") !== -1 && d.ped.indexOf("5–7 mg/kg") !== -1 && d.maxMg === 1000 && /Aronoff/.test(r) && r.indexOf("POR PRECISAR") === -1 && /1\.er trimestre/.test(e) && e.indexOf("POR PRECISAR") === -1 && /vía principal/.test(d.pres); }],
          ["Timolol en crisis: PIO a los 30–60 min, una repetición en 1 h, mantenimiento c/12 h; ⛔ con bradicardia o bloqueo AV", () => OFT_DRUGS.timolol.dosis.indexOf("30–60 min") !== -1 && OFT_DRUGS.timolol.dosis.indexOf("una vez en 1 h") !== -1 && OFT_DRUGS.timolol.dosis.indexOf("c/12 h") !== -1 && validateDoses(["timolol"], { brady: true }).some((w) => w.indexOf("⛔") === 0) && validateDoses(["timolol"], {}).length === 0],
          ["v1.6 Arteritis (EULAR 2018, fila 35): prednisona 1 mg/kg/día con tope 60 mg (45 kg = 45; 60 kg = 60; 90 kg = 60); sin «POR PRECISAR» en el tope; duración y reducción siguen POR PRECISAR", () => prednisonaMg(45) === 45 && prednisonaMg(60) === 60 && prednisonaMg(90) === 60 && Number.isNaN(prednisonaMg(0)) && OFT_DRUGS.prednisona.maxMg === 60 && OFT_DRUGS.prednisona.max.indexOf("POR PRECISAR") === -1 && OFT_DRUGS.prednisona.dosis.indexOf("EULAR 2018") !== -1 && OFT_DRUGS.prednisona.dosis.indexOf("duración inicial POR PRECISAR") !== -1],
          ["Pilocarpina 1 gota c/15 min × 2 con PIO < 40 mmHg y máx. 4 %; ACG: prednisona 1 mg/kg (tope 60, EULAR 2018) y metilprednisolona × 3 días", () => OFT_DRUGS.pilocarpina.dosis.indexOf("c/15 min × 2") !== -1 && OFT_DRUGS.pilocarpina.dosis.indexOf("40 mmHg") !== -1 && OFT_DRUGS.pilocarpina.max.indexOf("4 %") !== -1 && prednisonaMg(70) === 60 && prednisonaMg(50) === 50 && OFT_DRUGS.prednisona.max.indexOf("EULAR 2018") !== -1 && OFT_DRUGS.prednisona.dosis.indexOf("reducción gradual según reumatología") !== -1 && OFT_DRUGS.metilpred.dosis.indexOf("× 3 días") !== -1],
          ["OACR: sin acetazolamida ni masaje (no recomendados) y referencia a centro de EVC (trombólisis ≤ 4.5 h)", () => { const g = buildProtocolData("oacr_dr", {}).guide; return OFT_PROTOS.oacr_dr.items.length === 0 && g.indexOf("no recomendados") !== -1 && g.indexOf("4.5 h") !== -1 && g.indexOf("Sin fármaco recomendado") !== -1; }],
          ["Conjuntivitis: cita «AAO Conjunctivitis PPP 2023»; la bacteriana no receta fluoroquinolona por defecto y moxifloxacino exige ≥ 4 meses", () => ["conj_viral", "conj_bact", "conj_alerg"].every((k) => OFT_PROTOS[k].fuente.indexOf("AAO Conjunctivitis PPP 2023") !== -1) && buildProtocolData("conj_bact", {}).rxItems.indexOf("moxi_oft") === -1 && buildProtocolData("conj_bact", {}).rxItems.indexOf("abx_topico") !== -1 && OFT_DRUGS.moxi_oft.dosis.indexOf("lentes de contacto") !== -1 && validateDoses(["moxi_oft"], { edad: 0.2 }).length === 1 && validateDoses(["moxi_oft"], { edad: 1 }).length === 0],
          ["Ficha → Tratamiento: Cockcroft-Gault (40 a, 70 kg, Cr 0.9) ≈ 108 mL/min para la dosis renal", () => Math.abs(computeRenal(40, 70, 170, 0.9, "M").crcl - 108.02) < 0.2 && !computeRenal(5, 18, NaN, 0.5, "M").valid],
          ["v1.1: Usa el núcleo RACore 1.0 (las envolturas delegan y dan lo mismo que el núcleo)", () => {
            if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
            const entradas = [{ candidates: [{ content: { parts: [{ text: "a" }, { text: "b" }] } }] }, { ok: true, text: "t" }, {}, null];
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_oftalmo_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Unidad / Servicio: H\nElabora: Dr. X\nCéd. 123\nIdentificación: 40a M | " + folio + " | cama 3\nPIO 14";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "oftalmo") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "oftalmo", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "oftalmo", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === null &&
              raBackupTarget("ra_v1_oftalmo_fichas", "otra-assist") === "ra_v1_oftalmo_fichas" &&
              raRolRead({ pattern: 5, anchor: "2026-12-01" }).cada === RACore.rol.read({ pattern: 5, anchor: "2026-12-01" }).cada &&
              buildBridgeBody({ prompt: "x" }).specialty === "oftalmologia" && bridgeHeaders("tk")["X-TyO-Token"] === "tk" &&
              stripForAi(nota, [folio]) === RACore.pii.stripForAi(nota, [folio], { profile: "oftalmo" }) && stripForAi(nota, [folio]).indexOf(folio) === -1 &&
              detectPii("CURP GAML010426HGTXYZ01 FN 12/03/1980").join() === RACore.pii.detect("CURP GAML010426HGTXYZ01 FN 12/03/1980", "oftalmo").join() &&
              dd instanceof Promise && String(deriveAesKey).indexOf("RAC.crypto.deriveKey") !== -1 && String(raBridgeText).indexOf("RAC.bridge.text") !== -1;
          }],
          ["v1.1: modo seguro sin núcleo — calculadoras siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
            const sv = RAC, realFetch = window.fetch, llamadas = [];
            const kk = ["conn_mode", "proxy_url", "proxy_token"].map((n) => K(n)), oldK = kk.map((k) => localStorage.getItem(k));
            try {
              window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
              localStorage.setItem(K("conn_mode"), "proxy"); localStorage.setItem(K("proxy_url"), "https://puente.invalid/x"); localStorage.removeItem(K("proxy_token"));
              const verificar = () => {
                const a = detectPii("Tel 4431234567"), b = detectPii("Ojo rojo agudo");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_oftalmo_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                otsScore({ va: "good" }).raw === 100 && computeRenal(40, 70, 170, 0.9, "M").valid;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Ojo rojo agudo");
              let rl = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { rl = true; }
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
          ["v1.4: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr ni nota) y alergias BL y sulfa mapeadas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1990-03-04", edad: 34, sexo: "F", folio: "EXP-88123", peso: 70, talla: 165, dx: "Conjuntivitis", cr: 1.3, embarazo: "lactancia", alergias: "sulfas y AINEs", alergiaBL: true, alergiaSulfa: true, hepato: false, curp: "XXXX900304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "moxi_oft", nota: "" }], diag: "Conjuntivitis", indic: "", ctx: { tfg: 90, edad: 34, peso: 70, embarazo: true, hepato: false }, proto: "conj_bact" });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1990-03-04|XXXX900304|texto de nota|"folio"|"fnac"|"curp"|"cr"|"nota"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "oftalmo" && b.origen.version === APP_META.version && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.4: items del borrador iguales a lo impreso (sig = dosis + máximo), dosis numéricas en 0, catId solo si existe en el Recetario y botón deshabilitado si está vacía", () => {
            const its = [{ key: "lagrimas", nota: "en ambos ojos" }, { key: "olopatadina", nota: "" }, { key: "paracetamol", nota: "" }, { key: "moxi_oft", nota: "" }];
            const ctx = { tfg: NaN, edad: NaN, peso: NaN, embarazo: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const d = OFT_DRUGS[it.key], x = b.items[i];
              return x.sig === d.dosis + ". Máximo: " + d.max + "." && x.dosis === d.dosis && x.gen === d.gen && x.pres === d.pres && x.origenKey === it.key && x.ind === it.nota &&
                x.mgToma === 0 && x.freqH === 0 && x.dias === 0 && x.cant === 0 && x.grupoOrigen === "";
            });
            return iguales && b.items[0].catId === "" && b.items[1].catId === "olopatadina" && b.items[2].catId === "paracetamol" && b.items[3].catId === "" &&
              b.paciente.tfg === null && b.paciente.nombre === "" && b.origen.app === "oftalmo" &&
              raBuildBorrador({ ficha: null, items: [], ctx: ctx }) === null &&
              raRecetarioEnabled({ items: its }) === true && raRecetarioEnabled({ items: [] }) === false && raRecetarioEnabled({ items: [{ key: "no_existe" }] }) === false;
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
          ["v1.15 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.15 Historia Clínica NOM-004: perfil oftalmo valida documento, resume agudeza/PIO y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "oftalmo" }), "oftalmo", { av: "OD 20/40 OI 20/20", pio: "16/15 mmHg" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "oftalmo", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.exploracion.cabeza.indexOf("20/40") !== -1 && doc.extensiones.oftalmo.pio === "16/15 mmHg" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("16/15 mmHg") !== -1;
          }],
          ["v1.15 Historia Clínica NOM-004: clave ra_v1_oftalmo_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "oftalmo" }), "oftalmo", { notas: "<script>alert(1)<\/script>Ojo rojo" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "oftalmo", window.RAHC);
            return k === "ra_v1_oftalmo_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.16 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.16 Study Link 1.0: catálogo oftalmo (4 temas) y sugerencia contextual «Glaucoma agudo de ángulo cerrado»", () => {
            const topics = window.RAStudyLink.getTopics("oftalmo");
            const m = window.RAStudyLink.matchContext("oftalmo", "Glaucoma agudo de ángulo cerrado");
            return topics.length === 4 && !!m && m.slug === "glaucoma-agudo-angulo-cerrado" && window.RAStudyLink.buildHref("oftalmo", m.slug) === "../study/#mod=oftalmo&tema=glaucoma-agudo-angulo-cerrado";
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
              return isOpen && isClosed && /^\.\.\/study\/#mod=oftalmo&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.17 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.18 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.19 Nota segura: sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev; const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              rxState.items = [{ key: Object.keys(OFT_DRUGS)[0], cant: 1, freq: 8, dias: 5, nota: "" }]; rxState.edited = false;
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
          ["v1.20 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["oftalmo"] === "function" && !enLinea;
          }],
          ["v1.21 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.22 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.23 Viaje redondo: «Atender en Oftalmo» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "oftalmo",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "moxi_oft", nota: "" }], diag: "Prueba", indic: "", ctx: { tfg: 90, edad: 40, peso: 60, embarazo: false, hepato: false }, proto: "conj_bact", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.sexo === "F" && nueva.peso === 60 &&
              nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.24 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Nota → Tratamiento y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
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
              medio = /Nota/.test(on()) && /Siguiente paso: Tratamiento y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              fin = /Tratamiento y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === 2;
          }],
          ["v1.25 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la consulta completa (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "oftalmo", nombre: "Oftalmo Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "oftalmo", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "oftalmo" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.26 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar tema, escala, dosis o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.27 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.28 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.29 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.30 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && typeof C.limpiaEscalas === "function"; }]
        ];
        return tests;
  }
};
