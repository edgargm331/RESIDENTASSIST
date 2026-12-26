/* GYO · autodiagnóstico determinístico de Resident Assist (apps/gyo/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["gyo"] = function (__raAmbito) {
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
            const okW = RAScribe.validateTranscribeResponse({ text: "embarazo 36 sdg", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "embarazo 36 sdg", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "embarazo 36 sdg", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "gine", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "gine";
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
            const br = RAScribe.buildRequest("Consentimiento verbal: sí. FC 80", { adapter: "gyo", core: RAC });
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
                /^nb_/.test(b.id) && b.origen.app === "gyo" && b.nota.diagnostico === "Padecimiento de prueba" &&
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
          ["v1.18 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones de estado con SDG condicional y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-estado", "ficha-sdg", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fum", "ficha-rh", "ficha-g", "ficha-p", "ficha-c", "ficha-a", "ficha-talla", "ficha-cr", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
            const prevE = $("ficha-estado").value, prevS = $("ficha-sdg").value; $("ficha-sdg").value = "";
            fichaEstadoSet("no"); const sdgHidden = $("ficha-sdg-wrap").classList.contains("hidden");
            fichaEstadoSet("emb"); const sdgShown = !$("ficha-sdg-wrap").classList.contains("hidden") && $("ficha-estado").value === "emb";
            $("ficha-estado").value = prevE; $("ficha-sdg").value = prevS; fichaEstadoSync();
            return fueraDeMas && dentro && sdgHidden && sdgShown && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-sdg").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.20 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.17 Escriba: secciones (incluidas las de GyO) se agregan con etiqueta sin borrar la nota; vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Embarazo de 38 semanas con dolor.";
              raScribeWrite("nota-input#Plan", "Vigilancia materno-fetal.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#G-P-C-A", "G2P1C0A0", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Registro cardiotocográfico", "Reactivo.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "78 lpm", "insertar"); const okFc = fc.value === "78";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "78";
              raScribeWrite("nv-ta", "TA 120 / 80 mmHg", "insertar");
              return v1 === "Embarazo de 38 semanas con dolor.\n\nPlan: Vigilancia materno-fetal." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nG-P-C-A: G2P1C0A0".length) === "\n\nG-P-C-A: G2P1C0A0" &&
                v3 === "Registro cardiotocográfico: Reactivo." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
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
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "28", dx: "Preeclampsia" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] BH de control", "[ALTA] BH de control", "[MEDIA] USG obstétrico"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] BH de control", "[MEDIA] USG obstétrico"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] BH de control; [MEDIA] USG obstétrico") !== -1;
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
          ["v1.15 AINE: aviso desde la semana 20, bloqueo ⛔ desde la 30, sin aviso antes de la 20", () => { const w = (n) => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], { estado: "emb", sdg: n }); return w(24).some((x) => x.includes("desde la semana 20")) && !w(24).some((x) => x.startsWith("⛔")) && w(32).some((x) => x.startsWith("⛔") && x.includes("3ER TRIMESTRE") && x.includes("semana 30")) && !w(16).some((x) => x.includes("semana 20")); }],
          ["v1.15 Ectópico: masa < 3.5 cm candidata a MTX; ≥ 3.5 cm prefiere cirugía (ACOG PB 193, 2018)", () => { const h = $("ec-hcg"), m = $("ec-cm"), ph = h.value, pm = m.value; h.value = "2000"; m.value = "3.0"; calcEctop(); const a1 = $("ect-badge").textContent; m.value = "3.6"; calcEctop(); const a2 = $("ect-badge").textContent, t2 = $("ect-res").textContent; h.value = ph; m.value = pm; calcEctop(); return a1 === "Candidata MTX" && a2 === "Preferir Qx" && t2.includes("3.5 cm"); }],
          ["v1.15 HTA grave (ACOG CO 767, 2019): labetalol 20→40→80 c/10 min máx. 300 mg; hidralazina 5–10 mg c/20 min y cambiar tras 20 mg; SGB + siempre; sepsis 1–2 L sin 30 mL/kg fijo", () => { const g = buildProtocolData("pree", { estado: "emb", sdg: 34, tfg: 100 }).guide, r = buildProtocolData("rpm", { estado: "emb", sdg: 34 }).guide; const ids = document.querySelectorAll(".sep-in"); const prev = Array.from(ids).map((e) => e.checked); ids.forEach((e, i) => { e.checked = i < 2; }); calcSepsis(); const st = $("sep-res").textContent; ids.forEach((e, i) => { e.checked = prev[i]; }); calcSepsis(); return g.includes("máx. acumulado 300 mg") && g.includes("c/10 min") && g.includes("5–10 mg IV c/20 min") && g.includes("tras 20 mg") && r.includes("SIEMPRE con cultivo SGB +") && st.includes("1–2 L") && !/30 mL\/kg si/.test(st) && !g.includes("máx. 30 mg"); }],
          ["v1.15 Cada protocolo cita guía y año; claves GPC sin confirmar dicen POR PRECISAR", () => ["pree", "hpp", "app", "rpm", "ivu", "vv", "cesarea", "puerperio"].every((p) => { const g = buildProtocolData(p, { estado: "emb", sdg: 30, tfg: 100, peso: 70, rh: "pos", vvTipo: "candida" }).guide; const m = /\nFuente: (.*)$/.exec(g); return !!m && /\b(19|20)\d\d\b/.test(m[1]); }) && PROTO_FUENTES.pree.includes("POR PRECISAR") && PROTO_FUENTES.app.includes("POR PRECISAR")],
          ["v1.15 AINE con embarazo y SDG vacía: aviso fijo de captura; con SDG o sin embarazo no aparece", () => { const v = (c) => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], c).some((x) => x.includes("Capture SDG")); return v({ estado: "emb" }) && !v({ estado: "emb", sdg: 24 }) && !v({ estado: "no" }); }],
          ["v1.15 Tramadol: sin edad o TFG aviso fijo; TFG < 30 con frecuencia < 12 h bloquea ⛔; labetalol → hidralazina tras 80 mg", () => { const v = (it, c) => validateReceta([it], c); const fijo = (w) => w.some((x) => x.includes("Capture edad y TFG")); return fijo(v({ key: "tramadol", cant: 1, freq: 8, dias: 3 }, { estado: "no" })) && !fijo(v({ key: "tramadol", cant: 1, freq: 12, dias: 3 }, { estado: "no", edad: 40, tfg: 90 })) && v({ key: "tramadol", cant: 1, freq: 8, dias: 3 }, { estado: "no", edad: 40, tfg: 20 }).some((x) => x.startsWith("⛔") && x.includes("cada 12 h")) && buildProtocolData("pree", { estado: "emb", sdg: 34, tfg: 100 }).guide.includes("tras 80 mg, pasar a hidralazina"); }],
          ["v1.14 Tramadol: límite 400 mg/día; > 75 años 300; TFG < 30 200 (c/12 h)", () => tramadolLimite(40, 90).max === 400 && tramadolLimite(80, 90).max === 300 && tramadolLimite(40, 20).max === 200 && tramadolLimite(80, 20).max === 200 && tramadolLimite(40, 20).txt.includes("cada 12 h") && validateReceta([{ key: "tramadol", cant: 2, freq: 6, dias: 3 }], { estado: "no", edad: 80 }).some((w) => w.startsWith("⛔") && w.includes("300 mg/d"))],
          ["v1.14 Tramadol en lactancia avisa (FDA 2017); ketorolaco ≥ 65 años: 15 mg/dosis, máx. 60 mg/día, 5 días", () => validateReceta([{ key: "tramadol", cant: 1, freq: 8, dias: 3 }], { estado: "lact" }).some((w) => w.includes("FDA 2017: evitar tramadol en lactancia (metabolizadores ultrarrápidos)")) && validateReceta([{ key: "ketorolaco", cant: 1, freq: 8, dias: 3 }], { estado: "no", edad: 70 }).some((w) => w.includes("15 mg por dosis, máx. 60 mg/día, máx. 5 días")) && !validateReceta([{ key: "ketorolaco", cant: 1, freq: 8, dias: 3 }], { estado: "no", edad: 40 }).some((w) => w.includes("≥ 65"))],
          ["v1.14 Gentamicina: aviso de ajuste por TFG y niveles en RPM/Corioamnionitis y profilaxis", () => GENTA_AVISO.includes("ajustar intervalo por TFG y niveles") && GENTA_AVISO.includes("evitar si TFG < 30 salvo indicación vital") && buildProtocolData("rpm", { estado: "emb" }).guide.includes(GENTA_AVISO)],
          ["v1.13 Oxitocina en HPP: diluida en 1,000 mL de cristaloide, nunca en bolo (guía de Código Mater)", () => { const g = buildProtocolData("hpp", { estado: "no" }).guide; return g.includes("1,000 mL") && g.includes("bolo") && !g.includes("1000 mL cristaloide"); }],
          ["v1.13 MgSO4: aviso renal en rojo con Cr 1.5 o diuresis 20; fijo sin rojo con Cr 0.8 y diuresis 50", () => mgRenalAviso(1.5, NaN, false).cls === "danger" && mgRenalAviso(0.8, 20, false).cls === "danger" && mgRenalAviso(0.8, 50, false).cls === "warn" && mgRenalAviso(1.5, NaN, false).html.includes("no subir a 2 g/h (dejar 1 g/h)") && mgRenalAviso(1.5, NaN, false).html.includes("impregnación sin cambio") && mgRenalAviso(0.8, 50, false).html.includes("Impregnación sin cambio") && !mgRenalAviso(0.8, 50, false).html.includes("o suspender;")],
          ["v1.12 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
          ["v1.11 AAS en preeclampsia (fila 47): 150 mg por la noche de la semana 12 a la 36 (GPC-IMSS-028-22); ya no 100–150 mg", () => {
            const cb = document.querySelector(".aas-hi"); if (!cb) return false; const prev = cb.checked; cb.checked = true; calcAas();
            const t = $("aas-res").textContent, sm = calcSummaries.aas; cb.checked = prev; calcAas();
            return /AAS\) 150 mg VO por la noche/.test(t) && /semana 12 \(antes de la 16\) hasta la semana 36/.test(t) && /150 mg por la noche de la semana 12 a la 36/.test(sm) && !/100–150/.test(t + sm + document.querySelector("#calc-aas .ref-text").textContent);
          }],
          ["v1.10 Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-output")],
          ["SDG por FUM exacta (70 días = 10.0 SDG)", () => { const r = computeSdgFromFum("2026-01-01", new Date(2026, 2, 12)); return r && r.weeks === 10 && r.remDays === 0; }],
          ["FPP Naegele = FUM + 280 días", () => { const r = computeSdgFromFum("2026-01-01", new Date(2026, 2, 12)); return r && formatFechaMx(r.fpp) === "08/10/2026"; }],
          ["SDG por USG proyectada (+14 días = +2 sem)", () => { const r = computeSdgFromUsg("2026-03-01", 12, 2, new Date(2026, 2, 15)); return r && r.weeks === 14 && r.remDays === 2; }],
          ["SDG rechaza FUM futura", () => computeSdgFromFum("2027-01-01", new Date(2026, 5, 1)) === null],
          ["IOM peso normal meta 11.5–16 kg", () => { const r = computeIom(58, 160, 66, false); return r.cat === "Peso normal" && r.minT === 11.5 && r.maxT === 16; }],
          ["IOM obesidad meta 5–9 kg", () => { const r = computeIom(85, 160, 90, false); return r.cat === "Obesidad" && r.minT === 5 && r.maxT === 9; }],
          ["IOM gemelar aumenta rango", () => computeIom(58, 160, 66, true).maxT > computeIom(58, 160, 66, false).maxT],
          ["DMG normal (85 / 150 / 130)", () => computeDmg(85, 150, 130).status === "Normal"],
          ["DMG positiva por ayuno ≥92", () => computeDmg(94, 150, 130).status === "DMG Positiva"],
          ["DMG positiva por 1h ≥180", () => computeDmg(85, 185, 130).status === "DMG Positiva"],
          ["DMG positiva por 2h ≥153", () => computeDmg(85, 160, 155).status === "DMG Positiva"],
          ["DM manifiesta por ayuno ≥126", () => computeDmg(130, 190, 160).status === "DM manifiesta"],
          ["Renal embarazo Cr 0.65 normal", () => computeRenalObs(26, 65, 0.65, true).level === "ok"],
          ["Renal embarazo Cr 0.95 alerta", () => computeRenalObs(26, 65, 0.95, true).level === "warn"],
          ["Renal embarazo Cr 1.2 severidad preeclampsia", () => computeRenalObs(26, 65, 1.2, true).level === "danger"],
          ["RMI bajo riesgo (U=0 → 0)", () => computeRmi(25, 1, 0).rmi === 0],
          ["RMI alto riesgo (U>=2 → 3 × M=3 × CA=40 = 360)", () => computeRmi(40, 3, 2).rmi === 360],
          ["HPP estable IC < 0.9", () => computeHpp(82, 115, 300).cls === "ok"],
          ["HPP alerta IC >= 0.9", () => computeHpp(105, 110, 400).cls === "warn"],
          ["HPP Código Mater IC >= 1.1", () => computeHpp(120, 100, 800).cls === "danger"],
          ["HPP Código Mater por sangrado >= 1000 mL", () => computeHpp(90, 115, 1100).cls === "danger"],
          ["v1.16 HPP OMS/FIGO/ICM 2025: 400 mL con inestabilidad = HPP; 400 mL estable = no; 600 mL = HPP; la guía cita la definición", () => computeHpp(82, 115, 400, true).cls === "warn" && computeHpp(82, 115, 400, false).cls === "ok" && computeHpp(82, 115, 400).cls === "ok" && computeHpp(82, 115, 600, false).cls === "warn" && computeHpp(82, 115, 299, true).cls === "ok" && buildProtocolData("hpp", { estado: "no" }).guide.includes("≥300 mL con signos de inestabilidad")],
          ["APP 30 SDG indica esteroides + MgSO4 + permite indometacina", () => { const p = computeAppPlan(30, false); return p.esteroides.includes("INDICADOS") && p.neuro.includes("INDICADA") && p.toco.includes("Indometacina"); }],
          ["APP 33 SDG prohíbe indometacina", () => computeAppPlan(33, false).toco.includes("EVITAR Indometacina")],
          ["APP con contraindicación bloquea tocolisis", () => computeAppPlan(29, true).toco.includes("CONTRAINDICADA")],
          ["RCTG Categoría I normal", () => computeRctg(140, "mod", true, false, false, false, false).cat === "I"],
          ["RCTG Categoría II variabilidad mínima", () => computeRctg(140, "min", false, false, false, false, false).cat === "II"],
          ["RCTG Categoría III patrón sinusoidal", () => computeRctg(140, "mod", false, false, false, false, true).cat === "III"],
          ["RCTG Categoría III ausente + tardías recurrentes", () => computeRctg(135, "aus", false, false, false, true, false).cat === "III"],
          ["Receta BLOQUEA Losartán en embarazo", () => validateReceta([{ key: "losartan", cant: 1, freq: 24, dias: 30 }], { estado: "emb", sdg: 20 }).some((w) => w.includes("teratogénico"))],
          ["Receta BLOQUEA Doxiciclina en embarazo", () => validateReceta([{ key: "doxiciclina", cant: 1, freq: 12, dias: 7 }], { estado: "emb", sdg: 16 }).some((w) => w.includes("teratogénico"))],
          ["Receta BLOQUEA Ibuprofeno en 3er trimestre (≥30 SDG)", () => validateReceta([{ key: "ibuprofeno", cant: 1, freq: 8, dias: 3 }], { estado: "emb", sdg: 32 }).some((w) => w.includes("3ER TRIMESTRE"))],
          ["Receta BLOQUEA Nitrofurantoína >37 SDG", () => validateReceta([{ key: "nitrofurantoina", cant: 1, freq: 12, dias: 5 }], { estado: "emb", sdg: 38 }).some((w) => w.includes(">37 SDG"))],
          ["Receta BLOQUEA Fluconazol oral en embarazo", () => validateReceta([{ key: "fluconazol", cant: 1, freq: 24, dias: 1 }], { estado: "emb", sdg: 22 }).some((w) => w.includes("EVITAR EN EMBARAZO"))],
          ["Receta alerta alergia betalactámicos", () => validateReceta([{ key: "cefalexina", cant: 1, freq: 8, dias: 7 }], { estado: "emb", sdg: 24, alergiaBL: true }).some((w) => w.includes("ALERGIA"))],
          ["Protocolo IVU ≥37 SDG evita nitrofurantoína", () => buildProtocolData("ivu", { estado: "emb", sdg: 38, tfg: 110 }).items.every((i) => i.key !== "nitrofurantoina")],
          ["Protocolo Candidiasis en embarazo usa clotrimazol local", () => buildProtocolData("vv", { estado: "emb", sdg: 24, vvTipo: "candida" }).items[0].key === "clotrimazol_ov"],
          ["Glosario expande SDG y RCTG", () => expandGlossary("38 SDG con RCTG Cat I").includes("semanas de gestación") && expandGlossary("RCTG").includes("registro cardiotocográfico")],
          ["Controlado (tramadol) usa cantidad en letra", () => formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).total.includes("(nueve)")],
          ["Tramadol es Grupo II (LGS art. 245-III/251)", () => GYO_DRUGS.tramadol.controlado === "Grupo II" && formatRxItem({ key: "tramadol", cant: 1, freq: 8, dias: 3 }).controlado === "Grupo II"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_gyo_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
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
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_gyo_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Elabora: Dr. X\nIdentificación: 28a F | " + folio + " | cama 3\nFC 83 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "gyo") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "gyo", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "gyo", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_gyo_fichas" &&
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
                const a = detectPii("Tel 4431234567"), b = detectPii("Trabajo de parto");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_gyo_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                computeSdgFromFum("2026-01-01", new Date(2026, 2, 12)).weeks === 10 && computeIom(58, 160, 66, false).cat === "Peso normal";
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Trabajo de parto");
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
          ["v1.8: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, cr, fum ni nota), embarazo/lactancia desde la ficha y alergia BL = penicilinas y cefalosporinas", () => {
            const fi = { id: "px_t", nombre: "Paciente Prueba", fnac: "1995-03-04", edad: 28, folio: "EXP-88123", estado: "lact", sdg: 38, fum: "2026-01-01", peso: 70, talla: 160, dx: "Puerperio", cr: 1.3, alergias: "sulfas y AINEs", alergiaBL: true, hepato: false, curp: "XXXX950304MGTRRR00", nota: "texto de nota" };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }], diag: "Puerperio", indic: "", ctx: { estado: "emb", tfg: 90, peso: 70, alergiaBL: true, hepato: false }, proto: "puerperio", blocked: false });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            const bE = raBuildBorrador({ ficha: null, items: [{ key: "paracetamol", cant: 1, freq: 8, dias: 3, nota: "" }], ctx: { estado: "emb", tfg: NaN, peso: 60, alergiaBL: false, hepato: false }, blocked: false });
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|1995-03-04|XXXX950304|texto de nota|2026-01-01|"folio"|"fnac"|"curp"|"cr"|"nota"|"fum"|"sdg"/.test(s) &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 &&
              b.paciente.lactancia === true && b.paciente.embarazo === false && bE.paciente.embarazo === true && bE.paciente.nombre === "" &&
              b.formato === "ra-receta-borrador" && b.version === "1.0.0" &&
              b.origen.app === "gyo" && b.origen.version === APP_META.version && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.8: items del borrador iguales a lo impreso (sig, dosis, surtir, grupo), catId vacío en alias y botón deshabilitado si vacía o con clave desconocida", () => {
            const its = [{ key: "paracetamol", cant: 2, freq: 8, dias: 5, nota: "con agua" }, { key: "tramadol", cant: 1, freq: 12, dias: 3, nota: "" }, { key: "hierro", cant: 1, freq: 24, dias: 30, nota: "" }, { key: "clotrimazol_ov", cant: 1, freq: 24, dias: 7, nota: "" }];
            const ctx = { estado: "no", tfg: NaN, peso: 70, alergiaBL: false, hepato: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it), x = b.items[i], d = GYO_DRUGS[it.key];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.freqH === it.freq && x.dias === it.dias &&
                x.cant === Math.ceil(it.cant * (24 / it.freq) * it.dias) && x.mgToma === (d.mg ? d.mg * it.cant : 0) && x.grupoOrigen === (d.controlado ? "II" : "");
            });
            return iguales && b.items[0].catId === "paracetamol" && b.items[2].catId === "" && b.items[3].catId === "" && b.items[0].dosis === "2 tabletas (1000 mg)" &&
              b.paciente.tfg === null && b.paciente.embarazo === false && b.paciente.lactancia === false &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raBuildBorrador({ ficha: null, items: [], ctx: ctx, blocked: false }) === null &&
              raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: [{ key: "xx" }], blocked: false }) === false && raRecetarioEnabled({ items: [], blocked: false }) === false;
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
          ["v1.21 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.21 Historia Clínica NOM-004: perfil gyo valida documento, sincroniza ago y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "gyo", sexo: "F" }), "gyo", { fum: "2026-10-01", g: "2", p: "1", sdg_fpp: "32.4 SDG" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "gyo", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.ago.g === 2 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("32.4 SDG") !== -1;
          }],
          ["v1.21 Historia Clínica NOM-004: clave ra_v1_gyo_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "gyo" }), "gyo", { notas: "<script>alert(1)<\/script>Control prenatal" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "gyo", window.RAHC);
            return k === "ra_v1_gyo_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.22 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.22 Study Link 1.0: catálogo gyo (12 temas) y sugerencia contextual «Hemorragia obstétrica posparto»", () => {
            const topics = window.RAStudyLink.getTopics("gyo");
            const m = window.RAStudyLink.matchContext("gyo", "Hemorragia obstétrica posparto");
            return topics.length === 12 && !!m && m.slug === "hemorragia-obstetrica-posparto" && window.RAStudyLink.buildHref("gyo", m.slug) === "../study/#mod=gyo&tema=hemorragia-obstetrica-posparto";
          }],
          ["v1.22 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=gyo&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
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
              rxState.items = [{ key: Object.keys(GYO_DRUGS)[0], cant: 1, freq: 8, dias: 5, nota: "" }]; rxState.edited = false;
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
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["gyo"] === "function" && !enLinea;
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
          ["v1.29 Viaje redondo: «Atender en GyO» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "gyo",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "amoxicilina", cant: 1, freq: 12, dias: 10, nota: "" }], diag: "Prueba", indic: "", ctx: { estado: "emb", tfg: 90, peso: 60, alergiaBL: false, hepato: false }, proto: "puerperio", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.peso === 60 && nueva.talla === 160 && nueva.estado === "no" && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.hepato === true && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.30 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre)", () => {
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
                /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              switchTab("tab-notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === 1;
          }],
          ["v1.31 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la consulta completa (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "gyo", nombre: "GyO Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "gyo", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "gyo" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.32 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, protocolo o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.33 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.34 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.35 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.36 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && document.getElementById("ficha-rh").options[0].value === "" && document.getElementById("ficha-g").defaultValue === ""; }]
        ];
        return tests;
  }
};
