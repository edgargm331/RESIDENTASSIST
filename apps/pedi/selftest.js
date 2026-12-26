/* PEDI · autodiagnóstico determinístico de Resident Assist (apps/pedi/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["pedi"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
          ["v1.23 Escriba 1.1: consentimiento previo nombra madre/padre/tutor sin botón de grabar antes y Psiq audio apagado", () => {
            if (!window.RAScribe) return false;
            const okPsiq = RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }) === false;
            const okPedi = /madre|padre|tutor/i.test(RAScribe.consentText("pedi").prompt);
            raScribe.open();
            const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));
            const noRecBefore = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
            if (bAudio) bAudio.click();
            const modalTxt = (document.querySelector(".ras-bg.open") || {}).textContent || "";
            const hasConsent = !!document.querySelector(".ras-consent-box") && /Consentimiento previo/.test(modalTxt) && /madre|padre|tutor/i.test(modalTxt);
            const noRecInConsent = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
            raScribe.close();
            return okPsiq && okPedi && !!bAudio && noRecBefore && hasConsent && noRecInConsent;
          }],
          ["v1.23 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
            const okW = RAScribe.validateTranscribeResponse({ text: "fiebre 38.5 grados", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
            const badG = RAScribe.validateTranscribeResponse({ text: "fiebre 38.5 grados", model: "gemini-2.5-flash" }).ok === false;
            const badE = RAScribe.validateTranscribeResponse({ text: "fiebre 38.5 grados", model: "" }).ok === false;
            const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "pediatria", 0, 1);
            return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "pediatria";
          }],
          ["v1.23 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir (incluye Peso)", () => {
            const fc = $("nv-fc"), pFc = fc.value, pe = $("nv-peso"), pPe = pe.value;
            try {
              fc.value = "110";
              const refused = raScribeWrite("nv-fc", "98", "insertar") === false && fc.value === "110";
              const accepted = raScribeWrite("nv-fc", "98", "reemplazar") === true && fc.value === "98";
              const bad = raScribeWrite("nv-fc", "abc", "reemplazar") === false;
              pe.value = "14";
              const pesoRefused = raScribeWrite("nv-peso", "15", "insertar") === false && pe.value === "14";
              const pesoOk = raScribeWrite("nv-peso", "15", "reemplazar") === true && pe.value === "15";
              return refused && accepted && bad && pesoRefused && pesoOk;
            } finally { fc.value = pFc; pe.value = pPe; }
          }],
          ["v1.23 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
            const br = RAScribe.buildRequest("Consentimiento verbal de madre: sí. FC 110", { adapter: "pedi", core: RAC });
            const brJson = JSON.stringify(br);
            const ac = new AbortController();
            const realFetch = window.fetch, pu = localStorage.getItem(K("proxy_url")), cm = localStorage.getItem(K("conn_mode"));
            let gotSig = null;
            try {
              localStorage.setItem(K("conn_mode"), "proxy");
              localStorage.setItem(K("proxy_url"), "https://puente.invalid/ai");
              window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
              callAiBridge({ prompt: "FC 110", signal: ac.signal }).catch(() => {});
            } finally {
              window.fetch = realFetch;
              if (pu === null) localStorage.removeItem(K("proxy_url")); else localStorage.setItem(K("proxy_url"), pu);
              if (cm === null) localStorage.removeItem(K("conn_mode")); else localStorage.setItem(K("conn_mode"), cm);
            }
            raScribe.purge();
            const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
            return br.task === "scribe" && !/audio|inlineData/i.test(brJson) && gotSig === ac.signal && noAudioLs;
          }],
          ["v1.22 Escriba E3: adapter.specialty === APP_META.specialty ('pediatria') y selector sin [object Object]", () => {
            const opts = Array.from(document.querySelectorAll("#nota-scribe-host, .ras-select option"));
            return APP_META.specialty === "pediatria" && !!raScribe && !!document.querySelector("#nota-scribe-host .ras-launch") &&
              opts.every((o) => !String(o.textContent || "").includes("[object Object]"));
          }],
          ["v1.21 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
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
                /^nb_/.test(b.id) && b.origen.app === "pedi" && b.nota.diagnostico === "Padecimiento de prueba" &&
                b.nota.cie10 === "Z00.0" && b.nota.signos.ta === "118/76" && b.nota.signos.fc === "74" &&
                (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
            } finally {
              dxEl.value = pDx; inEl.value = pIn; taEl.value = pTa; fcEl.value = pFc;
              fichas = sF; activeFichaId = sA; rxState.items = sItems;
            }
          }],
          ["v1.21 Expediente: raSendNotaToExpediente abre #modal-receta-envio sin escribir sessionStorage hasta confirmar", () => {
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
          ["v1.20 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-euni", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = mas.contains($("ficha-talla"));
            const prev = $("ficha-sexo").value; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const mOn = $("ficha-sexo").value === "M" && document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F");
            const segOk = mOn && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
          ["v1.23 Escriba 1.1: RAScribe 1.1 cargado, botón montado y autodiagnóstico del núcleo 18/18 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 20 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.19 Escriba: una sección agrega con etiqueta sin borrar la nota; readField de pseudo-id da vacío; cifras (FC, peso, TA) solo si son válidas", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pe = $("nv-peso"), pBox = box.value, pFc = fc.value, pTa = ta.value, pPe = pe.value;
            try {
              fc.value = ""; ta.value = ""; pe.value = "";
              box.value = "Lactante con tos de 2 días.";
              raScribeWrite("nota-input#Signos de alarma", "Sin tiraje.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Vacunación", "Esquema completo para la edad.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Vigilancia.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "112 lpm", "insertar"); const okFc = fc.value === "112";
              raScribeWrite("nv-fc", "no referido", "insertar"); const okFc2 = fc.value === "112";
              raScribeWrite("nv-peso", "12,5 kg", "insertar"); const okPe = pe.value === "12.5";
              raScribeWrite("nv-ta", "TA 92 / 58 mmHg", "insertar");
              return v1 === "Lactante con tos de 2 días.\n\nSignos de alarma: Sin tiraje." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nVacunación: Esquema completo para la edad.".length) === "\n\nVacunación: Esquema completo para la edad." &&
                v3 === "Plan: Vigilancia." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && okPe && ta.value === "92/58";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa; pe.value = pPe;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.19 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: 2, euni: "a", sexo: "M", peso: 12, dx: "Bronquiolitis" }]; activeFichaId = "ra-test-pend";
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
          ["v1.19 Escriba: «Agregar al final» no pisa valores (FC y peso conservan; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
            const fc = $("nv-fc"), pe = $("nv-peso"), pr = $("nota-pron"), pFc = fc.value, pPe = pe.value, pPr = pr.value;
            try {
              fc.value = "90"; raScribeWrite("nv-fc", "78", "insertar"); const a = fc.value;
              raScribeWrite("nv-fc", "78", "reemplazar"); const b = fc.value;
              pe.value = "10"; raScribeWrite("nv-peso", "12", "insertar"); const p1 = pe.value;
              raScribeWrite("nv-peso", "12", "reemplazar"); const p2 = pe.value;
              pr.value = "Bueno"; raScribeWrite("nota-pron", "Reservado", "insertar"); const c = pr.value;
              raScribeWrite("nota-pron", "Malo", "reemplazar"); const d = pr.value;
              pr.value = ""; raScribeWrite("nota-pron", "Bueno", "insertar"); const e2 = pr.value;
              return a === "90" && b === "78" && p1 === "10" && p2 === "12" && c === "Bueno; Reservado" && d === "Malo" && e2 === "Bueno";
            } finally { fc.value = pFc; pe.value = pPe; pr.value = pPr; }
          }],
          ["v1.18 Fila 75: D10 en hipoglucemia segun edad (recién nacido 3 kg = 6 mL; 2 años 12 kg = 60 mL; sin edad muestra ambas líneas)", () => {
            const rn = hipoD10Texto(3, ageToMonths(10, "d")), n2 = hipoD10Texto(12, ageToMonths(2, "a")), sin = hipoD10Texto(12, NaN);
            return rn.indexOf("D10 2 mL/kg = 6 mL") >= 0 && rn.indexOf("POR PRECISAR") >= 0 && rn.indexOf("5 mL/kg") < 0 && n2.indexOf("D10 5 mL/kg = 60 mL") >= 0 && n2.indexOf("PALS 2020") >= 0 && n2.indexOf("2 mL/kg") < 0 && sin.indexOf("Capture la edad") >= 0 && sin.indexOf("2 mL/kg") >= 0 && sin.indexOf("5 mL/kg") >= 0 && hipoD10Texto(NaN, 6).indexOf(" mL)") < 0 && hipoD10Nota(12, 24) === " (calculado con 12 kg y 24 meses de Recetas; verifique)" && hipoD10Nota(NaN, NaN).indexOf("sin peso y sin edad") >= 0;
          }],
          ["v1.17 Dosis fila 67: prednisolona con tope diario por edad (GINA 2025: 18 m 20 mg, 4 a 30 mg, 9 a 40 mg, 14 a 50 mg en 50 kg); metronidazol giardiasis 15 mg/kg/día (tope 250 mg) y amibiasis 35 mg/kg/día (tope 750 mg); Personalizado pide intervalo y avisa «sin tope verificado»; PALS D10 20 kg = 100 mL (5 mL/kg)", () => {
            const pr = (m) => computePediDose(50, "prednisolona", m, {});
            const g = computePediDose(60, "metronidazol_giardia", 96, {}), g2 = computePediDose(20, "metronidazol_giardia", 60, {}), a = computePediDose(80, "metronidazol_ameba", 180, {}), a2 = computePediDose(40, "metronidazol_ameba", 120, {});
            const c0 = computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5 }), c1 = computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5, freq: 8 });
            return prednisolonaTopeGina(23) === 20 && prednisolonaTopeGina(24) === 30 && prednisolonaTopeGina(71) === 30 && prednisolonaTopeGina(72) === 40 && prednisolonaTopeGina(143) === 40 && prednisolonaTopeGina(144) === 50 &&
              pr(18).doseMg === 20 && pr(18).capped === true && pr(48).doseMg === 30 && pr(108).doseMg === 40 && pr(168).doseMg === 50 && !pr(168).capped && !PEDI_MEDS.metronidazol &&
              g.doseMg === 250 && g.capped === true && g2.doseMg === 100 && g2.freq === 8 && a.doseMg === 750 && a.capped === true && Math.round(a2.doseMg) === 467 && !a2.capped &&
              c0.needsFreq === true && c0.warns[0].indexOf("intervalo") >= 0 && c1.warns.some((w) => w.indexOf("Sin tope verificado") >= 0) && c1.freq === 8 &&
              computePals(20, 5).dext10 === 100 && computePals(10, 2).dext10 === 50;
          }],
          ["v1.17 Protocolos fila 67 y 72: IVU <3 meses sin receta oral y con «hospitalizar»; faringitis sin prueba positiva no lleva antibiótico y con prueba positiva y alergia BL usa azitromicina 12 mg/kg (tope 500 mg); cada protocolo cita guía y año o POR PRECISAR; ictericia <24 h pide bilirrubina urgente y fototerapia según umbral (AAP 2022)", () => {
            const ivu2 = buildProtocolData("ivu", { peso: 4, ageMonths: 2, alergiaBL: false }), ivu4 = buildProtocolData("ivu", { peso: 6, ageMonths: 4, alergiaBL: false });
            const f0 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: true, strepPos: false }), f1 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: true, strepPos: true });
            const f2 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: false, strepPos: true }), z = computePediDose(20, "azitromicina_faringo", 72, {}), z2 = computePediDose(50, "azitromicina_faringo", 144, {});
            const protos = ["faringo", "oma", "nac", "gepi", "crup", "asma", "ivu", "piel"];
            const citas = protos.every((p) => { const gd = buildProtocolData(p, { peso: 12, ageMonths: 36, alergiaBL: false, penRec: false, strepPos: true }).guide; return /\nGuía: /.test(gd) && /(\d{4}|POR PRECISAR)/.test(gd.split("\nGuía: ")[1]); });
            const hrsEl = $("ict-hrs"), antes = hrsEl.value; hrsEl.value = "12"; calcIcter(); const ict = $("ict-res").textContent; hrsEl.value = antes; calcIcter();
            return ivu2.items.length === 0 && /Hospitalizar/.test(ivu2.bloqueo) && /BLOQUEADA/.test(ivu2.guide) && ivu4.items.length === 2 && !ivu4.bloqueo && ivuOralBloqueada(2.9) === true && ivuOralBloqueada(3) === false &&
              raRecetarioEnabled({ items: [{ key: "paracetamol_jar", dias: 3 }], bloqueo: ivu2.bloqueo }, { peso: 4, ageMonths: 2 }) === false &&
              f0.items.every((i) => i.key !== "azitromicina_faringo" && i.key !== "amoxi_250") && /prueba rápida o cultivo positivo/.test(f0.aviso) && f1.items[0].key === "azitromicina_faringo" && f1.items[0].dias === 5 && f2.items[0].key === "amoxi_250" && !f1.aviso &&
              Math.round(z.doseMg) === 240 && z2.doseMg === 500 && z2.capped === true && citas && buildProtocolData("asma", { peso: 12, ageMonths: 36 }).guide.indexOf("GINA 2025") >= 0 &&
              ict.indexOf("bilirrubina sérica o transcutánea urgente") >= 0 && ict.indexOf("fototerapia según umbral (AAP 2022)") >= 0 && ict.indexOf("fototerapia intensiva") < 0;
          }],
          ["v1.17 fix1: IVU sin edad válida bloquea receta oral y pide capturar la edad; faringitis sin prueba no dice «completar antibiótico»; metilprednisolona cita NAEPP 2007; amibiasis menciona amebicida luminal POR PRECISAR", () => {
            const iN = buildProtocolData("ivu", { peso: 10, ageMonths: NaN, alergiaBL: false }), fa0 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: false, strepPos: false }), fa1 = buildProtocolData("faringo", { peso: 20, ageMonths: 72, alergiaBL: false, strepPos: true });
            return iN.items.length === 0 && /Capture la edad/.test(iN.bloqueo) && fa0.indic.indexOf("completar los días de antibiótico") < 0 && fa1.indic.indexOf("completar los días de antibiótico") >= 0 &&
              buildProtocolData("asma", { peso: 12, ageMonths: 36 }).guide.indexOf("NAEPP 2007") >= 0 && /POR PRECISAR/.test(PEDI_MEDS.metronidazol_ameba.note) && /amebicida luminal/.test(PEDI_MEDS.metronidazol_ameba.note);
          }],
          ["v1.16 Vision IA: aviso obligatorio de recorte/privacidad antes de enviar (como Anest): la hoja trae el aviso, la casilla dice «NO muestra datos personales» y solo se envía con foto recortada y casilla marcada", () => {
            const hoja = $("modal-vision-crop"), cas = $("vision-pii-confirm").parentNode.textContent;
            return !!hoja && hoja.textContent.indexOf("Antes de enviar") >= 0 && hoja.textContent.indexOf("código de barras o QR") >= 0 &&
              cas.indexOf("NO muestra datos personales del paciente") >= 0 &&
              visionEnvioPermitido({}, { x: 0, y: 0, w: 1, h: 1 }, true) === true && visionEnvioPermitido({}, { x: 0, y: 0, w: 1, h: 1 }, false) === false &&
              visionEnvioPermitido(null, { x: 0, y: 0, w: 1, h: 1 }, true) === false && visionEnvioPermitido({}, null, true) === false && visionEnvioPermitido({}, {}, undefined) === false;
          }],
          ["v1.15 fix1: azitroMl con 1 decimal (2.25 → 2.3, 4.444 → 4.4, 9 → 9.0) y la pauta de 5 días muestra el campo Días deshabilitado («pauta fija: 5 días»); un ítem normal sigue editable", () => {
            const a = buildProtocolData("oma", { peso: 12, ageMonths: 12, alergiaBL: true }).items[0];
            const h5 = rxDiasField(a), hn = rxDiasField({ key: "amoxicilina", dias: 7, nota: "" });
            return azitroMl(2.25) === "2.3" && azitroMl(4.444) === "4.4" && azitroMl(9) === "9.0" &&
              h5.indexOf("disabled") >= 0 && h5.indexOf("pauta fija: 5 días") >= 0 && hn.indexOf("disabled") < 0 && hn.indexOf('value="7"') >= 0;
          }],
          ["v1.15 Azitromicina con alergia BL en OMA y NAC en dos fases: 12 kg/1 año OMA → día 1 120 mg, días 2–5 60 mg, 5 días; 60 kg NAC → topes 500 y 250 mg; faringitis y sin alergia no cambian", () => {
            const o = buildProtocolData("oma", { peso: 12, ageMonths: 12, alergiaBL: true }), a = o.items[0];
            const fo = formatRxItem(a, { peso: 12, ageMonths: 12, alergiaBL: true });
            const n = buildProtocolData("nac", { peso: 60, ageMonths: 120, alergiaBL: true }), fn = formatRxItem(n.items[0], { peso: 60, ageMonths: 120, alergiaBL: true });
            const f1 = azitroFases(12), f2 = azitroFases(60);
            const fa = buildProtocolData("faringo", { peso: 15, ageMonths: 60, alergiaBL: true }).items[0];
            const sa = buildProtocolData("oma", { peso: 12, ageMonths: 12, alergiaBL: false }).items[0];
            return a.key === "azitromicina" && a.dias === 5 && a.pauta5 === true && f1.d1 === 120 && f1.d2 === 60 && f1.totalMl === 9 &&
              fo.line.indexOf("[120 mg]") >= 0 && fo.line.indexOf("[60 mg]") >= 0 && fo.line.indexOf("días 2 a 5") >= 0 &&
              f2.d1 === 500 && f2.d2 === 250 && n.items[0].dias === 5 && fn.line.indexOf("[500 mg]") >= 0 && fn.line.indexOf("[250 mg]") >= 0 &&
              o.guide.indexOf("AAP 2013 prefiere cefalosporina") >= 0 && !fa.pauta5 && !sa.pauta5 && sa.key !== "azitromicina";
          }],
          ["v1.14 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
          ["v1.13 En teléfono la etiqueta del título muestra solo la versión y no se corta", () => { const h = document.querySelector("h1"), pre = h && h.querySelector(".pill-pre"); if (!pre) return false; const chica = matchMedia("(max-width: 430px)").matches, oculto = getComputedStyle(pre).display === "none"; return chica ? oculto && h.scrollWidth <= h.clientWidth + 1 : !oculto; }],
          ["v1.12 Guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado, Máx./Pediátrico/Renal separados; el texto original para Copiar y Nota no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-output")],
          ["Paracetamol gotas 10 kg = 150 mg = 1.5 mL (30 gotas)", () => { const r = computePediDose(10, "paracetamol_gotas", 12, {}); return Math.round(r.doseMg) === 150 && round1(r.ml) === 1.5 && r.gotas === 30; }],
          ["Paracetamol jarabe 160/5 en 12 kg = 180 mg = 5.6 mL", () => { const r = computePediDose(12, "paracetamol_jar", 24, {}); return Math.round(r.doseMg) === 180 && round1(r.ml) === 5.6; }],
          ["Ibuprofeno 100/5 en 15 kg = 150 mg = 7.5 mL", () => { const r = computePediDose(15, "ibuprofeno", 36, {}); return Math.round(r.doseMg) === 150 && round1(r.ml) === 7.5; }],
          ["Ibuprofeno BLOQUEADO en lactante <6 meses", () => computePediDose(6, "ibuprofeno", 4, {}).warns.some((w) => w.includes("CONTRAINDICADO POR EDAD"))],
          ["Ibuprofeno respeta tope adulto 400 mg en 55 kg", () => { const r = computePediDose(55, "ibuprofeno", 168, {}); return r.doseMg === 400 && r.capped === true; }],
          ["Amoxicilina 250/5 (50 mg/kg/d c/12h) en 10 kg = 250 mg = 5.0 mL", () => { const r = computePediDose(10, "amoxi_250", 12, {}); return Math.round(r.doseMg) === 250 && round1(r.ml) === 5.0; }],
          ["Amoxicilina 500/5 dosis alta OMA (85 mg/kg/d) en 12 kg = 510 mg = 5.1 mL", () => { const r = computePediDose(12, "amoxi_500_oma", 24, {}); return Math.round(r.doseMg) === 510 && round1(r.ml) === 5.1; }],
          ["Amoxicilina dosis alta OMA: tope 2000 mg/toma (50 kg) y 1275 mg sin tope (30 kg), AAP 2013", () => { const a = computePediDose(50, "amoxi_500_oma", 120, {}); const b = computePediDose(30, "amoxi_500_oma", 84, {}); return a.doseMg === 2000 && a.capped === true && Math.round(b.doseMg) === 1275 && !b.capped; }],
          ["Amoxi/Clav 400/5 en 16 kg = 360 mg = 4.5 mL", () => { const r = computePediDose(16, "amoxiclav_400", 48, {}); return Math.round(r.doseMg) === 360 && round1(r.ml) === 4.5; }],
          ["Azitromicina 200/5 en 20 kg = 200 mg = 5.0 mL", () => { const r = computePediDose(20, "azitromicina", 60, {}); return Math.round(r.doseMg) === 200 && round1(r.ml) === 5.0; }],
          ["Cefalexina 250/5 en 15 kg = 250 mg = 5.0 mL c/8h", () => { const r = computePediDose(15, "cefalexina", 36, {}); return Math.round(r.doseMg) === 250 && round1(r.ml) === 5.0; }],
          ["Cefixima 100/5 en 12.5 kg = 100 mg = 5.0 mL", () => { const r = computePediDose(12.5, "cefixima", 24, {}); return Math.round(r.doseMg) === 100 && round1(r.ml) === 5.0; }],
          ["Prednisolona 15/5 (1 mg/kg) en 15 kg = 15 mg = 5.0 mL", () => { const r = computePediDose(15, "prednisolona", 36, {}); return Math.round(r.doseMg) === 15 && round1(r.ml) === 5.0; }],
          ["Dexametasona Crup tope 16 mg en 40 kg", () => computePediDose(40, "dexametasona_crup", 120, {}).doseMg === 16],
          ["Ondansetrón 4/5 (0.15 mg/kg) en 20 kg = 3 mg = 3.8 mL", () => { const r = computePediDose(20, "ondansetron", 60, {}); return Math.round(r.doseMg) === 3 && round1(r.ml) === 3.8; }],
          ["Aspirina BLOQUEADA en <18 años (Reye)", () => computePediDose(25, "aspirina", 96, {}).warns.some((w) => w.includes("Reye"))],
          ["Ceftriaxona BLOQUEADA en neonato (<28 días)", () => computePediDose(3.5, "ceftriaxona", 0.5, {}).warns.some((w) => w.includes("NEONATOS"))],
          ["Doxiciclina BLOQUEADA en <8 años", () => computePediDose(18, "doxiciclina", 60, {}).warns.some((w) => w.includes("CONTRAINDICADO"))],
          ["Tramadol es Grupo II (LGS art. 245-III/251)", () => PEDI_MEDS.tramadol.controlado === "Grupo II"],
          ["Tramadol BLOQUEADO en <12 años", () => computePediDose(28, "tramadol", 108, {}).warns.some((w) => w.includes("CONTRAINDICADO"))],
          ["Personalizado 10 mg/kg, 200 mg/5 mL, cada 8 h en 20 kg = 5.0 mL", () => round1(computePediDose(20, "custom", 60, { mgKg: 10, concMg: 200, concMl: 5, freq: 8 }).ml) === 5.0],
          ["Vitales RN hipotensión <60 mmHg", () => computeVitalesPedi(10, "d").hipo === "< 60 mmHg"],
          ["Vitales 4 años hipotensión <78 mmHg (70 + 2×4)", () => computeVitalesPedi(4, "a").hipo === "< 78 mmHg"],
          ["Vitales 14 años hipotensión <90 mmHg", () => computeVitalesPedi(14, "a").hipo === "< 90 mmHg"],
          ["Holliday-Segar 8 kg = 800 mL", () => computeHollidaySegar(8) === 800],
          ["Holliday-Segar 15 kg = 1250 mL", () => computeHollidaySegar(15) === 1250],
          ["Holliday-Segar 30 kg = 1700 mL", () => computeHollidaySegar(30) === 1700],
          ["Schwartz 100 cm Cr 0.5 = 82.6 mL/min/1.73m²", () => Math.abs(computeSchwartz(100, 16, 0.5).tfg - 82.6) < 0.1],
          ["Schwartz detecta KDIGO G4 (<30)", () => computeSchwartz(80, 11, 1.5).stage === "G4"],
          ["Superficie Corporal Mosteller 16 kg 100 cm = 0.67 m²", () => Math.abs(computeSchwartz(100, 16, 0.5).sc - 0.6667) < 0.01],
          ["Capurro somático 69 pts = 39.0 SDG", () => Math.abs(computeCapurro(69) - 39.0) < 0.05],
          ["Capurro somático 41 pts = 35.0 SDG (pretérmino)", () => Math.abs(computeCapurro(41) - 35.0) < 0.05],
          ["PALS Adrenalina 20 kg = 0.20 mg (2.0 mL 1:10,000)", () => { const r = computePals(20, 6); return Math.abs(r.epiMg - 0.2) < 0.01 && r.epiMl === 2.0; }],
          ["PALS Adrenalina respeta tope 1.0 mg en 120 kg", () => computePals(120, 16).epiMg === 1.0],
          ["v1.11 Anafilaxia adrenalina IM 1 mg/mL: 14 kg/3 a = 0.14 mg; 14.5 kg = 0.15 (redondeo de Urg); 40 kg/10 a = 0.3 (tope); 40 kg/14 a = 0.4; 60 kg/15 a = 0.5; 20 kg sin edad = 0.2 (WAO 2020, igual que Urg)", () => computeAnaIm(14, 3).mg === 0.14 && computeAnaIm(40, 10).mg === 0.3 && computeAnaIm(40, 10).topado && computeAnaIm(40, 14).mg === 0.4 && computeAnaIm(60, 15).mg === 0.5 && computeAnaIm(20, NaN).mg === 0.2 && computeAnaIm(35, NaN).mg === 0.35 && computeAnaIm(14.5, 3).mg === 0.15 && computeAnaIm(0, 5) === null],
          ["PALS TET con globo 4 años = 4.5 mm (fijación 13.5 cm)", () => { const r = computePals(16, 4); return r.tetGlobo === 4.5 && r.prof === 13.5; }],
          ["PALS Desfibrilación 15 kg = 30 J → 60 J", () => { const r = computePals(15, 3); return r.desf1 === 30 && r.desf2 === 60; }],
          ["PALS Bolo isotónico 12 kg = 240 mL", () => computePals(12, 2).boloIso === 240],
          ["Protocolo Faringo <6 m omite Ibuprofeno", () => buildProtocolData("faringo", { peso: 6, ageMonths: 4, alergiaBL: false }).items.every((i) => i.key !== "ibuprofeno")],
          ["Protocolo Faringo alergia BL evita Amoxicilina", () => buildProtocolData("faringo", { peso: 15, ageMonths: 36, alergiaBL: true }).items.every((i) => i.key !== "amoxi_250")],
          ["Protocolo OMA con amoxi reciente usa Amoxi/Clav", () => buildProtocolData("oma", { peso: 14, ageMonths: 24, alergiaBL: false, penRec: true }).items[0].key === "amoxiclav_oma"],
          ["Receta alerta alergia betalactámicos", () => validateReceta([{ key: "amoxi_250", dias: 7 }], { peso: 12, ageMonths: 24, alergiaBL: true }).some((w) => w.includes("ALERGIA"))],
          ["Conversión edad 2 años = 24 meses", () => ageToMonths(2, "a") === 24],
          ["Glosario expande TEP y OMA", () => expandGlossary("TEP estable con OMA").includes("triángulo de evaluación pediátrica") && expandGlossary("OMA").includes("otitis media aguda")],
          ["Iniciales LFPDPPP pediátricas", () => initialsOf("Mateo López Cruz") === "MLC"],
          ["v1.1: datos clínicos con prefijo propio y respaldo sin pisar otras apps", () => KA("fichas") === "ra_v1_pedi_fichas" && raIsShared("ra_v1_med_cedula") && raIsShared("ra_v1_rol") && raIsShared("ra_v1_proxy_url") && !raIsShared("ra_v1_fichas") && !raIsShared("ra_v1_zz_fichas") && raBackupTarget("ra_v1_fichas", APP_META.id) === KA("fichas") && raBackupTarget("ra_v1_fichas", "otra-assist") === null && raBackupTarget("ra_v1_zz_history", APP_META.id) === null && raBackupTarget("ra_v1_med_nombre", "otra-assist") === "ra_v1_med_nombre" && RA_BK_ITER === 600000],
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
            const claves = ["ra_v1_rol", "ra_v1_med_cedula", "ra_v1_proxy_token", "ra_v1_fichas", "ra_v1_pedi_fichas", "ra_v1_mg_fichas", "ra_v1_zz_history", "otra"];
            const dd = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dd.catch(() => {});
            const folio = "EXP-998877", nota = "Elabora: Dr. X\nIdentificación: 6a M | " + folio + " | cama 3\nFC 100 lpm";
            return entradas.every((x) => raBridgeText(x) === RACore.bridge.text(x)) &&
              claves.every((k) => raIsShared(k) === RACore.keys.isShared(k) && raIsOwn(k) === RACore.keys.isOwn(k, "pedi") &&
                raBackupTarget(k, APP_META.id) === RACore.keys.backupTarget(k, APP_META.id, { appKey: "pedi", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN }) &&
                raBackupTarget(k, "otra-assist") === RACore.keys.backupTarget(k, "otra-assist", { appKey: "pedi", appId: APP_META.id, legacyOwn: RA_LEGACY_OWN })) &&
              raBackupTarget("ra_v1_fichas", APP_META.id) === "ra_v1_pedi_fichas" &&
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
                const a = detectPii("Tel 4431234567"), b = detectPii("Fiebre pediátrica");
                let lanza = false; try { stripForAi("texto", ["EXP-998877"]); } catch (_) { lanza = true; }
                let lanzaRol = false; try { raRolMerge(null, { cada: 3, inicio: "2026-12-02" }); } catch (_) { lanzaRol = true; }
                callAiBridge({ prompt: "x" }).catch(() => {});
                deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
                return a.noVerificado === true && b.noVerificado === true && b.length > 0 && lanza && lanzaRol && llamadas.length === 0;
              };
              RAC = null;
              raMigrateLegacy();
              const sinNucleo = verificar() && raIsShared("ra_v1_rol") === false && raIsOwn("ra_v1_pedi_fichas") === false && raBackupTarget("ra_v1_rol", APP_META.id) === null &&
                raBridgeText({ text: "x" }) === "" && raRolRead({ cada: 5 }).cada === 4 &&
                Math.round(computePediDose(10, "paracetamol_gotas", 12, {}).doseMg) === 150 && computeHollidaySegar(8) === 800;
              RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect() { throw new Error("falla"); }, stripForAi() { throw new Error("falla"); } } };
              const ra = detectPii("Tel 4431234567"), rb = detectPii("Fiebre pediátrica");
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
          }]
          ,
          ["v1.8: borrador al Recetario solo con lista blanca (sin folio, fnac, CURP, tel, correo ni nota), edadMeses y pesoKg de la receta, alergia BL y aviso mg/kg", () => {
            const fi = { id: "px_t", nombre: "Niño Prueba", fnac: "2023-03-04", edad: 3, euni: "a", sexo: "M", folio: "EXP-88123", peso: 14, talla: 95, dx: "OMA", alergias: "penicilina y AINEs", alergiaBL: true, curp: "XXXX230304HGTRRR00", tel: "4451234567", correo: "a@b.mx", nota: "texto de nota", tutor: "Tutor Ficticio" };
            const ctx = { peso: 14, edadVal: 3, euni: "a", ageMonths: 36, alergiaBL: true, penRec: false };
            const b = raBuildBorrador({ ficha: fi, items: [{ key: "amoxiclav_oma", dias: 7, nota: "" }, { key: "paracetamol_jar", dias: 3, nota: "" }], diag: "Otitis media aguda", indic: "x", ctx: ctx, proto: "oma" });
            if (!b) return false;
            const s = JSON.stringify(b);
            const pk = Object.keys(b.paciente).sort().join(",");
            const c = b.paciente.alergias.clases;
            return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
              !/EXP-88123|2023-03-04|XXXX230304|4451234567|a@b\.mx|texto de nota|Tutor Ficticio|"folio"|"fnac"|"curp"|"tel"|"correo"|"nota"|"tutor"/.test(s) &&
              b.paciente.edadMeses === 36 && b.paciente.edad === 3 && b.paciente.pesoKg === 14 && b.paciente.tallaCm === 95 && b.paciente.sexo === "M" &&
              c.indexOf("betalactamico_penicilina") >= 0 && c.indexOf("betalactamico_cefalosporina") >= 0 && c.indexOf("aine") >= 0 &&
              b.alertasOrigen.indexOf("El Recetario no valida mg/kg: revisa las alertas de Pedi") >= 0 && b.alertasOrigen.some((w) => w.indexOf("ALERGIA") >= 0) &&
              b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "pedi" && b.origen.version === APP_META.version && b.origen.protocolo === "oma" &&
              Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
          }],
          ["v1.8: items del borrador iguales a lo impreso (sig, mg por toma ya calculados, mL totales, controlado), catId solo del catálogo y botón apagado si no hay receta", () => {
            const its = [{ key: "paracetamol_gotas", dias: 5, nota: "" }, { key: "ibuprofeno", dias: 3, nota: "con alimentos" }, { key: "vso", dias: 5, nota: "" }, { key: "tramadol", dias: 2, nota: "" }];
            const ctx = { peso: 14, edadVal: 3, euni: "a", ageMonths: 36, alergiaBL: false, penRec: false };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx });
            if (!b || b.items.length !== 4) return false;
            const iguales = its.every((it, i) => {
              const fx = formatRxItem(it, ctx), r = computePediDose(ctx.peso, it.key, ctx.ageMonths, {}), x = b.items[i];
              return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.ind === it.nota && x.dias === it.dias &&
                x.mgToma === (r.textOnly ? 0 : Math.round(r.doseMg)) && x.cant === (r.textOnly ? 0 : Math.ceil(r.ml * (24 / r.freq) * it.dias)) &&
                x.grupoOrigen === (r.m.controlado ? "II" : "");
            });
            return iguales && b.items[0].catId === "" && b.items[1].catId === "ibuprofeno" && b.items[2].catId === "" && b.items[3].catId === "tramadol" &&
              b.items[0].mgToma === 210 && b.items[1].mgToma === 140 && b.paciente.nombre === "" && b.paciente.pesoKg === 14 &&
              b.alertasOrigen.some((w) => w.startsWith("⛔")) && /^Administrar /.test(b.items[0].sig) &&
              raBuildBorrador({ ficha: null, items: [], ctx: ctx }) === null && raBuildBorrador({ ficha: null, items: [{ key: "custom", dias: 3, nota: "" }], ctx: ctx }) === null &&
              raRecetarioEnabled({ items: its }, ctx) === true && raRecetarioEnabled({ items: [] }, ctx) === false && raRecetarioEnabled({ items: [{ key: "no_existe", dias: 3 }] }, ctx) === false;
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
          ["v1.24 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.24 Historia Clínica NOM-004: perfil pedi valida documento, sincroniza vacunas y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "pedi" }), "pedi", { apgar: "8/9", peso_nac: "3100", vacunas: "BCG y Hepatitis B completas" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "pedi", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.apnp.inmunizaciones === "BCG y Hepatitis B completas" && doc.extensiones.pedi.apgar === "8/9" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("8/9") !== -1;
          }],
          ["v1.24 Historia Clínica NOM-004: clave ra_v1_pedi_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "pedi" }), "pedi", { notas: "<script>alert(1)<\/script>Niño sano" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "pedi", window.RAHC);
            return k === "ra_v1_pedi_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }],
          ["v1.25 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
          }],
          ["v1.25 Study Link 1.0: catálogo pedi (12 temas) y sugerencia contextual «Bronquiolitis aguda»", () => {
            const topics = window.RAStudyLink.getTopics("pedi");
            const m = window.RAStudyLink.matchContext("pedi", "Bronquiolitis aguda");
            return topics.length === 12 && !!m && m.slug === "bronquiolitis-aguda" && window.RAStudyLink.buildHref("pedi", m.slug) === "../study/#mod=pedi&tema=bronquiolitis-aguda";
          }],
          ["v1.25 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
            const ls0 = JSON.stringify(localStorage);
            try {
              raStudyLink.open();
              const bg = $("ra-study-modal");
              const lnk = $("ra-study-suggested-link");
              const href = lnk ? (lnk.getAttribute("href") || "") : "";
              const isOpen = !!(bg && bg.classList.contains("open"));
              raStudyLink.close();
              const isClosed = !(bg && bg.classList.contains("open"));
              return isOpen && isClosed && /^\.\.\/study\/#mod=pedi&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.26 Amoxi/Clav OMA 14:1 (DOSIS-CANONICAS #4): 90 mg/kg/día con tope 2,000 mg/toma y 4,000 mg/día (25 kg = 1,125 mg sin tope; 50 kg = 2,000 mg)", () => {
            const r25 = computePediDose(25, "amoxiclav_oma", 72, {});
            const r50 = computePediDose(50, "amoxiclav_oma", 120, {});
            return PEDI_MEDS.amoxiclav_oma.maxDoseMg === 2000 && PEDI_MEDS.amoxiclav_oma.maxDayMg === 4000 &&
              /14:1/.test(PEDI_MEDS.amoxiclav_oma.note) && Math.round(r25.doseMg) === 1125 && !r25.capped && r50.doseMg === 2000 && r50.capped === true;
          }],
          ["v1.27 Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-calc \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("hero-banner-nota") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }],
          ["v1.28 Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }],
          ["v1.29 Nota segura: sin «Agregar receta al plan» el plan no copia la receta, el diagnóstico no cae a la ficha, cambiar de paciente limpia sin que el protocolo anterior rellene la receta y Fin de guardia no deja copia", () => {
            const ids = RA_NOTA_CAMPOS.concat(RA_NOTA_FICHA).filter((i) => $(i)), prev = ids.map((i) => $(i).value);
            const chk = raNotaChecks(), prevChk = chk.map((el) => el.checked);
            const sF = fichas, sA = activeFichaId, sRx = raNotaRx, sPrev = raNotaPrev; const sRxS = { items: rxState.items, diag: rxState.diag, indic: rxState.indic, edited: rxState.edited };
            try {
              fichas = [{ id: "ra-test-ns", nombre: "Zz Prueba", edad: "50", sexo: "M", dx: "Dx de prueba ficha" }]; activeFichaId = "ra-test-ns";
              $("nota-dx").value = ""; $("nota-input").value = "Paciente refiere cefalea."; raNotaRx = false;
              const sinDxFicha = !/Dx de prueba ficha/.test(buildNom004Note());
              rxState.items = [{ key: Object.keys(PEDI_MEDS)[0], dias: 5, nota: "" }]; rxState.edited = false;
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
          ["v1.30 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["pedi"] === "function" && !enLinea;
          }],
          ["v1.31 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.32 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribe) return false;
            raScribe.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribe.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribe.refreshMic === "function";
          }],
          ["v1.33 Viaje redondo: «Atender en Pedi» desde el Expediente crea o elige la ficha con su pacienteId, y la nota y la receta regresan con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "pedi",
              paciente: { pacienteId: "px_vr9", nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pesoKg: 60, tallaCm: 160, alergias: { clases: ["betalactamico_penicilina"], texto: "" }, embarazo: false, lactancia: false, hepatopatia: true },
              contexto: { diagnosticos: ["Hipertensión arterial"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            const vieja = raLeerAtender(JSON.stringify(Object.assign({}, base, { expira: new Date(now - 1000).toISOString() })), now);
            const sinId = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { pacienteId: "" }) })), now);
            if (!ok.ok || otra.ok || vieja.ok || sinId.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", nombre: "ana  ruiz prueba", edad: 41, alergias: "Penicilina (urticaria)", embarazo: "no" }], now);
            const b = raBuildBorrador({ ficha: nueva, items: [{ key: "amoxiclav_oma", dias: 7, nota: "" }], diag: "Prueba", indic: "", ctx: { peso: 14, edadVal: 3, euni: "a", ageMonths: 36, alergiaBL: false, penRec: false }, proto: "oma", blocked: false });
            const svF = fichas, svA = activeFichaId, dxEl = $("nota-dx"), svDx = dxEl.value;
            let nota = null;
            try { fichas = [nueva]; activeFichaId = nueva.id; dxEl.value = "Diagnóstico de prueba"; nota = raBuildNotaInboxPayload(); }
            finally { fichas = svF; activeFichaId = svA; dxEl.value = svDx; }
            return nueva.rxPacienteId === "px_vr9" && nueva.nombre === "Ana Ruiz Prueba" && nueva.edad === 40 && nueva.euni === "a" && nueva.sexo === "F" && nueva.peso === 60 && nueva.talla === 160 && nueva.alergiaBL === true && nueva.alergias === "Penicilinas" && nueva.dx === "Hipertensión arterial" &&
              !misma.nueva && misma.ficha.id === "px_1" && misma.ficha.edad === 41 && misma.ficha.alergias === "Penicilina (urticaria)" && misma.ficha.rxPacienteId === "px_vr9" &&
              !!b && b.paciente.pacienteId === "px_vr9" && !!nota && nota.paciente.pacienteId === "px_vr9" && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.34 Bloque 4: barra guiada del paciente activo (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre)", () => {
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
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "JP · 34 años" &&
                /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              switchTab("tab-notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("tab-rx");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === 1;
          }],
          ["v1.35 Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con la consulta completa (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "pedi", nombre: "Pedi Assist", version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "pedi", fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "pedi" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.36 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar dosis, escala o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.37 Accesibilidad: la nota y la propuesta de la IA tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.38 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.39 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.40 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && RA_NOTA_FICHA.indexOf("cre-mes") >= 0 && C.leer("RN de Martínez 3 días 3200 g", { pedi: true }).peso === 3.2; }]
        ];
        return tests;
  }
};
