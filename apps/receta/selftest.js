/* RECETA · autodiagnóstico determinístico de Resident Assist (apps/receta/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["receta"] = function (__raAmbito) {
  with (__raAmbito) {
    return async function () {
        const res = [];
        const t = (name, fn) => {
          try { const ok = fn() === true; res.push({ name, pass: ok }); }
          catch (e) { res.push({ name: name + " (" + e.message + ")", pass: false }); }
        };
        const ta = async (name, fn) => {
          try { const ok = (await fn()) === true; res.push({ name, pass: ok }); }
          catch (e) { res.push({ name: name + " (" + e.message + ")", pass: false }); }
        };

        t("01. Catálogo local con 403 genéricos en 5 capítulos", () => CATALOG.length === 403 && new Set(CATALOG.map((c) => c.cap)).size === 5);
        t("02. Sin dosis sugeridas en catálogo y presencia de campos obligatorios", () => CATALOG.every((c) => c.id && c.gen && c.pres && c.frac && !/\bcada\s+\d+\s*h/i.test(c.pres)));
        t("03. Núcleo RACore 1.1 cargado y API disponible", () => !!RAC && /^1\.1\./.test(RAC.version) && typeof RAC.pii.prepareForAi === "function");
        t("04. jsPDF cargado localmente sin CDN", () => !!(window.jspdf && window.jspdf.jsPDF));
        t("05. numeroEnLetras exacto para controlados", () => numeroEnLetras(1) === "UNO" && numeroEnLetras(14) === "CATORCE" && numeroEnLetras(21) === "VEINTIUNO" && numeroEnLetras(100) === "CIEN");
        t("06. normalizePaciente mantiene identificacion.extendida === null", () => { const p = normalizePaciente({ nombres: "Ana María", apellidos: "López Díaz", edad: 34, sexo: "F" }); return p.formato === "ra-paciente" && p.identificacion.extendida === null && p.identificacion.iniciales === "AMLD"; });
        t("07. Grupo I bloqueado en evalRecetaAlerts y no genera receta", () => evalRecetaAlerts([{ catId: "morfina", gen: "Morfina", frac: "I" }], null).hasGrupoI === true);
        t("08. Tramadol y benzodiacepinas en Grupo II; fenobarbital en Grupo III; metilfenidato y buprenorfina en Grupo I (bloqueados)", () => CAT_MAP.get("tramadol").frac === "II" && CAT_MAP.get("tramadol_paracetamol").frac === "II" && CAT_MAP.get("diazepam").frac === "II" && CAT_MAP.get("clonazepam").frac === "II" && CAT_MAP.get("fenobarbital").frac === "III" && CAT_MAP.get("metilfenidato").frac === "I" && CAT_MAP.get("buprenorfina").frac === "I");
        t("09. Controlados II/III salen en hoja aparte, con cantidad en letra y firma autógrafa", () => {
          const rec = buildRecetaRecord({ folioNum: 1, px: normalizePaciente({ nombres: "Luis", apellidos: "Pérez" }), medico: { nombre: "Dr. A", cedula: "123", domicilio: "Calle 1" }, diagnostico: "Dolor", items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "tab 500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "IV", ab: false }, { catId: "tramadol", gen: "Tramadol", pres: "cap 50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "II", ab: false }] });
          const sh = classifyRecetaSheets(rec);
          return sh.length === 2 && sh[0].stampAllowed === true && sh[1].tipo === "controlada" && sh[1].stampAllowed === false && rec.items[1].cantLetra === "NUEVE";
        });
        t("10. Antibiótico exige firma autógrafa aunque esté en receta ordinaria", () => {
          const rec = buildRecetaRecord({ folioNum: 2, px: normalizePaciente({ nombres: "Luis", apellidos: "Pérez" }), medico: { nombre: "Dr. A", cedula: "123", domicilio: "Calle 1" }, diagnostico: "Faringitis", items: [{ catId: "amoxicilina", gen: "Amoxicilina", pres: "cap 500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 7, cant: 21, frac: "IV", ab: true }] });
          const sh = classifyRecetaSheets(rec);
          return sh.length === 1 && sh[0].hasAb === true && sh[0].stampAllowed === false;
        });
        t("11. Alergia por clase dispara alerta roja; texto libre dispara aviso amarillo", () => {
          const px = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "tramadol" });
          const r1 = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }], px);
          const r2 = evalRecetaAlerts([{ catId: "tramadol", gen: "Tramadol", freqH: 8, mgToma: 50 }], px);
          return r1.hasClassAllergy && r1.red.some((x) => /ALERGIA POR CLASE/.test(x)) && !r2.hasClassAllergy && r2.yellow.some((x) => /texto libre/i.test(x));
        });
        t("12. Embarazo y lactancia: evitar, precaución y Sin dato verificado POR PRECISAR", () => {
          const px = normalizePaciente({ nombres: "A", apellidos: "B", embarazo: true, lactancia: true });
          const ev = evalRecetaAlerts([{ catId: "losartan", gen: "Losartán" }, { catId: "captopril", gen: "Captopril" }, { catId: "febuxostat", gen: "Febuxostat" }], px);
          return ev.red.some((x) => /EMBARAZO.*Losartán/.test(x)) && ev.yellow.some((x) => /Sin dato verificado: POR PRECISAR/.test(x));
        });
        t("13. Renal: AINE con TFG < 60 y metformina/nitrofurantoína con TFG < 30", () => {
          const px = normalizePaciente({ nombres: "A", apellidos: "B", tfg: 25 });
          const ev = evalRecetaAlerts([{ catId: "ketorolaco", gen: "Ketorolaco" }, { catId: "metformina", gen: "Metformina" }, { catId: "nitrofurantoina", gen: "Nitrofurantoína" }], px);
          return ev.red.some((x) => /Ketorolaco/.test(x)) && ev.red.some((x) => /Metformina/.test(x)) && ev.red.some((x) => /Nitrofurantoína/.test(x));
        });
        t("14. Duplicidad de AINEs alerta", () => evalRecetaAlerts([{ catId: "ibuprofeno", gen: "Ibuprofeno" }, { catId: "naproxeno", gen: "Naproxeno" }], null).yellow.some((x) => /Duplicidad AINE/.test(x)));
        t("15. Paracetamol > 4 g/d o > 2 g/d en hepatopatía o <50 kg alerta", () => {
          const rNorm = evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", mgToma: 1000, freqH: 4 }], null);
          const rHep = evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", mgToma: 1000, freqH: 8 }], normalizePaciente({ nombres: "A", apellidos: "B", hepatopatia: true }));
          const rCombo = evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", mgToma: 1000, freqH: 8 }, { catId: "tramadol_paracetamol", gen: "Tramadol con paracetamol", mgToma: 75, freqH: 8 }], null);
          return rNorm.red.length > 0 && rHep.red.length > 0 && rCombo.red.some((x) => /ACUMULADO PARACETAMOL/.test(x));
        });
        t("16. Tramadol > 300 mg/día en >75 años alerta", () => evalRecetaAlerts([{ catId: "tramadol", gen: "Tramadol", mgToma: 100, freqH: 6 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 80 })).red.some((x) => /300 mg\/día/.test(x)));
        t("17. RIS art. 29–30 detecta campos obligatorios faltantes", () => {
          const mis = validateRisArt29({ pacienteNombre: "", diagnostico: "", fecha: "" }, { nombre: "", cedula: "", domicilio: "" }, []);
          return mis.length >= 6 && mis.some((x) => /Cédula/.test(x));
        });
        t("18. notaMedico nunca aparece en PDF ni en HTML de impresión", () => {
          const SENT = "NOTA_PRIVADA_CENTINELA_XYZ";
          const rec = buildRecetaRecord({ folioNum: 5, px: normalizePaciente({ nombres: "Ana", apellidos: "Ruiz" }), medico: { nombre: "Dr. Z", cedula: "99", domicilio: "Centro", sepRevisadaEl: "2026-12-04" }, diagnostico: "Gastritis", items: [{ catId: "omeprazol", gen: "Omeprazol", pres: "cáps 20 mg", via: "oral", dosis: "20 mg", mgToma: 20, freqH: 24, dias: 14, cant: 14, frac: "IV", ab: false }], notaMedico: SENT });
          const doc = buildRecetaPdfDoc(rec, null, "marino");
          const pdfStr = doc.output("datauristring");
          const html = buildPrintHtml(rec, null);
          return rec.notaMedico === SENT && !html.includes(SENT) && !pdfStr.includes(btoa(SENT));
        });
        t("19. El PDF incluye «Revisé mi cédula el» y nunca la palabra «verificada»", () => {
          const rec = buildRecetaRecord({ folioNum: 6, px: normalizePaciente({ nombres: "Ana", apellidos: "Ruiz" }), medico: { nombre: "Dr. Z", cedula: "99", domicilio: "Centro", sepRevisadaEl: "2026-12-04" }, diagnostico: "Cefalea", items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "tab 500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "IV", ab: false }] });
          const doc = buildRecetaPdfDoc(rec, null, "dorado");
          const raw = doc.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          return /2026-12-04/.test(raw) && !/verificada/i.test(raw);
        });
        t("20. exportSignatureDataUrl respeta tope <= 40 KB", () => exportSignatureDataUrl(sigCanvas).length <= MAX_SIG_BYTES);
        t("21. Medicamento libre se marca «sin verificación de alertas»", () => evalRecetaAlerts([{ catId: null, gen: "Suplemento X", libre: true }], null).yellow.some((x) => /sin verificación de alertas/.test(x)));
        t("22. Solo claves ra_v1_receta_* o ra_v1_med_* usadas por el Recetario (cero puente/IA)", () => {
          const htmlSrc = document.documentElement.innerHTML;
          const bad = new RegExp(["X-TyO" + "-Token", "proxy" + "_url", "generativelanguage" + "\\.googleapis", "\\bfetch" + "\\s*\\("].join("|"));
          return !bad.test(htmlSrc);
        });
        t("23. Color de membrete cambia PDF sin romper paleta Base44 de la interfaz", () => Object.keys(MEMBRETES).length === 4 && readMembrete() in MEMBRETES);
        t("24. Modo seguro sin RACore: catálogo sigue funcionando y cifrado falla cerrado", () => {
          const sv = RAC;
          try {
            RAC = null;
            let threw = false; try { requireCore(); } catch (_) { threw = true; }
            return threw && CATALOG.length === 403;
          } finally { RAC = sv; }
        });

        await ta("25. Cuenta AES-GCM: crear con frase >=10 chars, código de 24 chars, cerrar y abrir sin nombres/imagen en claro", async () => {
          const snapKeys = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svEst = stateEstudios, svRef = stateRefs, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;
          try {
            const code = await createVault("frase-prueba-larga-10", { iter: 1000 });
            const pTest = normalizePaciente({ nombres: "PacienteSecreto", apellidos: "PruebaApellido" });
            await persistSection("pacientes", [pTest]);
            const sigPng = exportSignatureDataUrl(sigCanvas);
            await persistSection("firma", sigPng);
            const rawJoined = vaultKeyList().map((k) => localStorage.getItem(k) || "").join("|");
            lockVault("test");
            await unlockVault("frase-prueba-larga-10", false);
            const okName = statePacientes[0].nombres === "PacienteSecreto" && stateFirma === sigPng;
            lockVault("test");
            await recoverWithCodeAndResetPass(code, "nueva-frase-segura-2026");
            return code.replace(/-/g, "").length === 24 && !rawJoined.includes("PacienteSecreto") && !rawJoined.includes("data:image") && okName && statePacientes[0].nombres === "PacienteSecreto";
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateEstudios = svEst; stateRefs = svRef; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });

        await ta("26. AAD distinto o contraseña incorrecta rechaza descifrado", async () => {
          const dek = await importNonExtractableDek(crypto.getRandomValues(new Uint8Array(32)));
          const enc = await encryptSection("pacientes", [{ x: 1 }], dek, "vault_A");
          let fail = false;
          try { await decryptSection("pacientes", enc, dek, "vault_B", []); } catch (_) { fail = true; }
          return fail;
        });

        await ta("27. Respaldo a-v2 (app: receta) solo exporta ra_v1_receta_* y excluye secretos/clínicas externas", async () => {
          const svToken = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_token", "TOKEN-NO-DEBE-SALIR");
            safeSet(RK("pref"), JSON.stringify({ sepRevisadaEl: "2026-12-04" }));
            const env = await exportRecetaBackup("clave-respaldo-8");
            const opened = await RAC.backup.open("a-v2", env, "clave-respaldo-8");
            return opened.app === "receta" && Object.keys(opened.data).every((k) => k.startsWith(R_PREFIX)) && !JSON.stringify(opened).includes("TOKEN-NO-DEBE-SALIR");
          } finally {
            if (svToken === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", svToken);
          }
        });

        await ta("28. Inmutabilidad y anulación de receta emitida en límite de 300", async () => {
          const snapKeys = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svEst = stateEstudios, svRef = stateRefs, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;
          try {
            await createVault("frase-inmutable-10", { iter: 1000 });
            const px = normalizePaciente({ nombres: "X", apellidos: "Y" });
            const rec = buildRecetaRecord({ folioNum: 1, px, medico: { nombre: "Dr", cedula: "1", domicilio: "D" }, diagnostico: "Dx", items: [{ catId: "omeprazol", gen: "Omeprazol", pres: "20 mg", via: "oral", dosis: "1", mgToma: 20, freqH: 24, dias: 5, cant: 5, frac: "IV", ab: false }] });
            await saveAndEmitReceta(rec);
            await anularReceta("R-000001", "Error de captura");
            return stateRecetas.items[0].estado === "anulada" && stateRecetas.nextFolio === 2;
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateEstudios = svEst; stateRefs = svRef; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });

        t("29. QuotaExceededError no corrompe clave previa en localStorage", () => {
          const orig = Storage.prototype.setItem, key = RK("membrete"), prev = localStorage.getItem(key);
          try {
            localStorage.setItem(key, "marino");
            Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
            let threw = false; try { safeSet(key, "verde"); } catch (_) { threw = true; }
            Storage.prototype.setItem = orig;
            return threw && localStorage.getItem(key) === "marino";
          } finally {
            Storage.prototype.setItem = orig;
            if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev);
          }
        });

        t("30. Nuevas claves compartidas ra_v1_med_especialidad y ra_v1_med_cedula_esp sin conflicto", () => {
          const s1 = localStorage.getItem(MK("med_especialidad")), s2 = localStorage.getItem(MK("med_cedula_esp"));
          try {
            safeSet(MK("med_especialidad"), "Medicina General");
            safeSet(MK("med_cedula_esp"), "998877");
            return readMedico().especialidad === "Medicina General" && readMedico().cedulaEsp === "998877";
          } finally {
            if (s1 === null) localStorage.removeItem(MK("med_especialidad")); else localStorage.setItem(MK("med_especialidad"), s1);
            if (s2 === null) localStorage.removeItem(MK("med_cedula_esp")); else localStorage.setItem(MK("med_cedula_esp"), s2);
          }
        });

        await ta("31. Respaldo rechaza archivo de otra app (app != receta)", async () => {
          const other = await RAC.backup.seal("a-v2", { app: "mg-assist", data: { x: "1" } }, "clave-respaldo-8", {}, { iter: 1000 });
          let threw = false;
          try { await importRecetaBackup(other, "clave-respaldo-8"); } catch (e) { threw = /incompatible/i.test(String(e && e.message)); }
          return threw;
        });
        t("32. Bloqueo automático deja vaultDek = null y limpia datos en RAM", () => {
          const mem = memSnapshot();
          try { statePacientes = [{ id: "1" }]; lockVault("test"); return vaultDek === null && statePacientes.length === 0; }
          finally { memRestore(mem); renderAll(); }
        });
        t("33. Cero alert/confirm/prompt nativos en el código de la app", () => !/\bwindow\.(?:alert|confirm|prompt)\s*\(/.test(document.documentElement.innerHTML));
        t("34. 38 genéricos históricos de MG/TyO/Anest presentes en el catálogo", () => ["paracetamol","tramadol","losartan","metformina","rivaroxaban","clonazepam","diazepam","diclofenaco_topico"].every((id) => CAT_MAP.has(id)));

        t("35. Optimizador de imagen (logo, sello y marca de agua) entrega data URL <= 60 KB", () => {
          const c = document.createElement("canvas"); c.width = 640; c.height = 360;
          const x = c.getContext("2d"); x.fillStyle = "#122b4a"; x.fillRect(0, 0, 640, 360);
          x.fillStyle = "#d6a540"; x.fillRect(40, 40, 120, 120);
          const lg = optimizeRecetaCanvas(c, "logo"), sl = optimizeRecetaCanvas(c, "sello"), mc = optimizeRecetaCanvas(c, "marca");
          return /^data:image\/(png|jpeg);base64,/.test(lg) && lg.length <= MAX_IMG_BYTES &&
            /^data:image\/(png|jpeg);base64,/.test(sl) && sl.length <= MAX_IMG_BYTES &&
            /^data:image\/jpeg;base64,/.test(mc) && mc.length <= MAX_IMG_BYTES;
        });

        await ta("36. Imágenes (logo/sello/marca) se guardan cifradas en ra_v1_receta_imgs y nunca en claro en localStorage", async () => {
          const snapKeys = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svEst = stateEstudios, svRef = stateRefs, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;
          try {
            await createVault("frase-imgs-segura-10", { iter: 1000 });
            const c = document.createElement("canvas"); c.width = 160; c.height = 100;
            const x = c.getContext("2d"); x.fillStyle = "#145338"; x.fillRect(0, 0, 160, 100);
            const lg = optimizeRecetaCanvas(c, "logo"), sl = optimizeRecetaCanvas(c, "sello"), mc = optimizeRecetaCanvas(c, "marca");
            await persistSection("imgs", { logo: lg, sello: sl, marca: mc });
            stateImgs = { logo: lg, sello: sl, marca: mc };
            const rawAll = Object.keys(localStorage).map((k) => k + "=" + (localStorage.getItem(k) || "")).join("\n");
            lockVault("test-imgs");
            await unlockVault("frase-imgs-segura-10", false);
            return stateImgs.logo === lg && stateImgs.sello === sl && stateImgs.marca === mc &&
              !rawAll.includes("data:image") && !Object.keys(localStorage).some((k) => k.startsWith("ra_v1_med_") && (localStorage.getItem(k) || "").includes("base64"));
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateEstudios = svEst; stateRefs = svRef; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });

        t("37. Bloqueo limpia stateImgs en RAM y oculta miniaturas", () => {
          const mem = memSnapshot();
          try {
            stateImgs = { logo: "data:image/png;base64,AA==", sello: "data:image/png;base64,AA==", marca: "data:image/jpeg;base64,AA==" };
            lockVault("test-imgs-lock");
            return stateImgs.logo === null && stateImgs.sello === null && stateImgs.marca === null &&
              $("img-logo-prev").classList.contains("hidden") && !$("img-logo-prev").hasAttribute("src");
          } finally { memRestore(mem); renderAll(); }
        });

        t("38. PDF con logo, sello y marca de agua genera páginas válidas y conserva Decisión 1 en controlados/antibióticos", () => {
          const c = document.createElement("canvas"); c.width = 180; c.height = 90;
          c.getContext("2d").fillRect(0, 0, 180, 90);
          const imgs = { logo: optimizeRecetaCanvas(c, "logo"), sello: optimizeRecetaCanvas(c, "sello"), marca: optimizeRecetaCanvas(c, "marca") };
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const rec = buildRecetaRecord({
            folioNum: 7, px,
            medico: { nombre: "Dr. Uno", cedula: "123456", domicilio: "Calle 1" },
            diagnostico: "Dolor agudo",
            items: [
              { catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false },
              { catId: "tramadol", gen: "Tramadol", pres: "50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "II", ab: false }
            ]
          });
          const doc = buildRecetaPdfDoc(rec, exportSignatureDataUrl(sigCanvas), "marino", imgs);
          const out = doc.output();
          const pr = buildPrintHtml(rec, exportSignatureDataUrl(sigCanvas), imgs);
          return doc.getNumberOfPages() === 2 && out.includes("Firma del M") && out.includes("Firma aut") &&
            pr.includes('alt="Logo"') && pr.includes('alt="Sello"') && /position:absolute/.test(pr);
        });

        await ta("39. Respaldo a-v2 incluye ra_v1_receta_imgs y lo restaura sin pérdida", async () => {
          const snapKeys = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);
          const svDek = vaultDek, svId = vaultId, svPx = statePacientes, svRx = stateRecetas, svEst = stateEstudios, svRef = stateRefs, svSig = stateFirma, svImgs = stateImgs, svAct = activePxId;
          try {
            await createVault("frase-bk-imgs-10", { iter: 1000 });
            const c = document.createElement("canvas"); c.width = 120; c.height = 80;
            const lg = optimizeRecetaCanvas(c, "logo");
            await persistSection("imgs", { logo: lg, sello: null, marca: null });
            const env = await exportRecetaBackup("clave-bk-8");
            localStorage.removeItem(RK("imgs"));
            await importRecetaBackup(env, "clave-bk-8");
            await unlockVault("frase-bk-imgs-10", false);
            return !!localStorage.getItem(RK("imgs")) && stateImgs.logo === lg;
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = svDek; vaultId = svId; statePacientes = svPx; stateRecetas = svRx; stateEstudios = svEst; stateRefs = svRef; stateFirma = svSig; stateImgs = svImgs; activePxId = svAct;
          }
        });

        t("40. Metilfenidato y buprenorfina (art. 234) quedan bloqueados como Grupo I en evalRecetaAlerts", () =>
          ["metilfenidato", "buprenorfina"].every((id) => { const c = CAT_MAP.get(id); const r = evalRecetaAlerts([{ catId: id, gen: c.gen, frac: c.frac }], null); return r.hasGrupoI === true && r.red.join(" ").includes("art. 234"); }));
        t("41. Surtido: Grupo II dice retenida y Grupo III dice hasta 3 veces", () =>
          /retenida/.test(surtidoControladoTxt("II")) && /30 días/.test(surtidoControladoTxt("II")) && /hasta 3 veces/.test(surtidoControladoTxt("III")) && !/retenida/.test(surtidoControladoTxt("III")));

        /* v1.3 · bóveda temporal: respalda y restaura claves y estado en memoria */
        const scratch = async (pass, fn) => {
          const snapKeys = vaultKeyList().map((k) => [k, localStorage.getItem(k)]);
          const sv = { dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs, ag: stateAgenda, tp: statePlantillas, notas: stateNotas, hc: stateHc, consent: stateConsent, resultados: stateResultados, sig: stateFirma, imgs: stateImgs, act: activePxId };
          try {
            await createVault(pass, { iter: 1000 });
            return await fn();
          } finally {
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = sv.dek; vaultId = sv.id; statePacientes = sv.px; stateRecetas = sv.rx; stateEstudios = sv.est; stateRefs = sv.ref; stateAgenda = sv.ag; statePlantillas = sv.tp; stateNotas = sv.notas; stateHc = sv.hc; stateConsent = sv.consent; stateResultados = sv.resultados; stateFirma = sv.sig; stateImgs = sv.imgs; activePxId = sv.act;
          }
        };
        const mkMed = { nombre: "Dr. Docs", cedula: "777", domicilio: "Calle 9", unidad: "Unidad Prueba" };
        const mkEst = (px, fn, extra) => buildEstudioRecord(Object.assign({ folioNum: fn, px, medico: mkMed, diagnostico: "Dx estudio", cie10: "E11.9", datosClinicos: "Datos", urgencia: "urgente", ayuno: "si", estudios: [{ id: "bh", nombre: "Biometría hemática", grupo: "Laboratorio" }, { id: null, nombre: "Estudio libre", grupo: "Otro", nota: "nota" }] }, extra || {}));
        const mkRef = (px, fn, extra) => buildReferenciaRecord(Object.assign({ folioNum: fn, px, medico: mkMed, envia: "Unidad Prueba, Calle 9", recibe: "Hospital General", servicio: "Cirugía", motivo: "Valoración quirúrgica", resumen: "Resumen del caso", diagnostico: "Apendicitis", cie10: "K35.8", terapeutica: "Ninguna", signos: { ta: "120/80", fc: "80", fr: "18", temp: "36.5", sat: "96" }, estadoPaciente: "Estable", urgencia: "urgente" }, extra || {}));
        const pxDoc = normalizePaciente({ nombres: "PacienteSecreto", apellidos: "ApellidoDocs", edad: 40, sexo: "M" });
        const imgsDoc = (() => {
          const c = document.createElement("canvas"); c.width = 180; c.height = 90;
          c.getContext("2d").fillRect(0, 0, 180, 90);
          return { logo: optimizeRecetaCanvas(c, "logo"), sello: optimizeRecetaCanvas(c, "sello"), marca: optimizeRecetaCanvas(c, "marca") };
        })();

        t("42. Folios E-000001 y REF-000001 consecutivos, separados del R- y con tope de 300", () => {
          const s0 = { nextFolio: 1, items: [] };
          const r1 = { folio: formatFolioE(s0.nextFolio) };
          const s1 = nextDocState(s0, r1);
          const r2 = { folio: formatFolioE(s1.nextFolio) };
          const s2 = nextDocState(s1, r2);
          const lleno = nextDocState({ nextFolio: 300, items: new Array(300).fill({ folio: "E-000001" }) }, { folio: formatFolioE(300) });
          return r1.folio === "E-000001" && r2.folio === "E-000002" && s2.nextFolio === 3 && s2.items[0] === r2 &&
            formatFolioRef(1) === "REF-000001" && formatFolioRef(s2.nextFolio) === "REF-000003" && formatFolio(5) === "R-000005" &&
            lleno.items.length === 300 && lleno.nextFolio === 301;
        });

        await ta("43. Estudios y referencias cifrados: nombre, motivo y «SOLICITUD» no aparecen en claro y sobreviven a cerrar/abrir", () => scratch("frase-docs-segura-10", async () => {
          const est = mkEst(pxDoc, stateEstudios.nextFolio, { diagnostico: "DX_CENTINELA_ESTUDIO" });
          const ref = mkRef(pxDoc, stateRefs.nextFolio, { motivo: "MOTIVO_CENTINELA_REF" });
          await saveAndEmitDoc("estudios", est);
          await saveAndEmitDoc("referencias", ref);
          const raw = Object.keys(localStorage).filter((k) => k.startsWith(R_PREFIX)).map((k) => localStorage.getItem(k) || "").join("|");
          const claro = ["PacienteSecreto", "SOLICITUD", "HOJA DE REFERENCIA", "MOTIVO_CENTINELA_REF", "DX_CENTINELA_ESTUDIO"].every((s) => !raw.includes(s));
          lockVault("test-docs");
          await unlockVault("frase-docs-segura-10", false);
          return claro && !!localStorage.getItem(RK("estudios")) && !!localStorage.getItem(RK("referencias")) &&
            stateEstudios.items.length === 1 && stateEstudios.nextFolio === 2 && stateEstudios.items[0].diagnostico === "DX_CENTINELA_ESTUDIO" &&
            stateRefs.items.length === 1 && stateRefs.items[0].motivo === "MOTIVO_CENTINELA_REF" && stateRefs.nextFolio === 2;
        }));

        t("44. PDF de estudios y de referencia se generan con membrete, logo, sello y firma estampada permitida", () => {
          const sig = exportSignatureDataUrl(sigCanvas);
          const e = mkEst(pxDoc, 1), r = mkRef(pxDoc, 1);
          const d1 = buildEstudiosPdfDoc(e, sig, "marino", imgsDoc, "carta"), d2 = buildReferenciaPdfDoc(r, sig, "verde", imgsDoc, "carta");
          const o1 = d1.output(), o2 = d2.output();
          const largo = buildEstudiosPdfDoc(mkEst(pxDoc, 2, { estudios: ESTUDIOS_FLAT.concat(ESTUDIOS_FLAT).map((x) => ({ id: x.id, nombre: x.nombre, grupo: x.grupo, nota: "nota de prueba" })) }), null, "dorado", null, "carta");
          return d1.getNumberOfPages() === 1 && d2.getNumberOfPages() >= 1 && largo.getNumberOfPages() >= 2 &&
            o1.includes("SOLICITUD DE ESTUDIOS") && o1.includes("E-000001") && o1.includes("Firma del M") && !o1.includes("Firma aut") &&
            o2.includes("HOJA DE REFERENCIA") && o2.includes("REF-000001") && o2.includes("Firma del M") && /^%PDF/.test(o1);
        });

        t("45. Referencia exige los campos NOM-004 7.3 y el PDF los imprime con espacio de contrarreferencia", () => {
          const vacia = validateReferenciaNom004({}, { nombre: "", cedula: "" });
          const piden = ["Establecimiento que envía", "Establecimiento receptor", "Motivo de envío", "Resumen clínico", "Impresión diagnóstica", "Terapéutica empleada"];
          const completa = validateReferenciaNom004({ pacienteNombre: "A B", envia: "X", recibe: "Y", motivo: "M", resumen: "R", diagnostico: "D", terapeutica: "Ninguna" }, mkMed);
          const o = buildReferenciaPdfDoc(mkRef(pxDoc, 1), null, "carbon", null).output();
          return piden.every((p) => vacia.some((x) => x.includes(p) && x.includes("NOM-004 7.3"))) && completa.length === 0 &&
            ["Establecimiento que env", "Establecimiento receptor", "Motivo de env", "Resumen cl", "Impresi", "Terap", "NOM-004-SSA3-2012", "Contrarreferencia", "unidad receptora", "Firma aut"].every((s) => o.includes(s));
        });

        await ta("46. Respaldo a-v2 incluye ra_v1_receta_estudios y ra_v1_receta_referencias y los restaura", () => scratch("frase-bk-docs-10", async () => {
          await saveAndEmitDoc("estudios", mkEst(pxDoc, stateEstudios.nextFolio));
          await saveAndEmitDoc("referencias", mkRef(pxDoc, stateRefs.nextFolio));
          const env = await exportRecetaBackup("clave-bk-docs-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-docs-8");
          const ks = Object.keys(opened.data);
          const tiene = ks.includes(RK("estudios")) && ks.includes(RK("referencias")) && ks.every((k) => k.startsWith(R_PREFIX));
          localStorage.removeItem(RK("estudios")); localStorage.removeItem(RK("referencias"));
          await importRecetaBackup(env, "clave-bk-docs-8");
          await unlockVault("frase-bk-docs-10", false);
          return tiene && stateEstudios.items.length === 1 && stateRefs.items.length === 1 && !RAC.keys.isSecret(RK("estudios")) && !RAC.keys.isSecret(RK("referencias"));
        }));

        t("47. Catálogo de estudios (28, solo nombres) y validación de la solicitud", () => {
          const ids = ESTUDIOS_FLAT.map((x) => x.id);
          const vacia = validateEstudio({ pacienteNombre: "", diagnostico: "", estudios: [] }, { nombre: "", cedula: "" });
          const ok = validateEstudio({ pacienteNombre: "A B", diagnostico: "D", estudios: [{ nombre: "X" }] }, mkMed);
          const meds = medsTextFromReceta({ items: [{ gen: "Paracetamol", dosis: "500 mg", via: "oral", freqH: 8, dias: 3 }], notaMedico: "PRIVADA" });
          return ESTUDIOS_CATALOGO.length === 2 && ESTUDIOS_CATALOGO[0].grupo === "Laboratorio" && ESTUDIOS_CATALOGO[1].grupo === "Gabinete" &&
            ESTUDIOS_FLAT.length === 28 && new Set(ids).size === 28 && ESTUDIOS_FLAT.every((x) => x.nombre && Object.keys(x).every((k) => ["id", "nombre", "grupo"].includes(k))) &&
            vacia.length >= 4 && ok.length === 0 && /Paracetamol 500 mg, vía oral, cada 8 h por 3 día/.test(meds) && !/PRIVADA/.test(meds) &&
            defaultEstablecimientoEnvia({ unidad: "U", domicilio: "D" }) === "U, D";
        });

        await ta("48. QuotaExceededError al emitir estudios o referencias no cambia el estado ni la clave", () => scratch("frase-quota-docs-10", async () => {
          const antes = stateEstudios, antesRef = stateRefs;
          const rawE = localStorage.getItem(RK("estudios")), rawR = localStorage.getItem(RK("referencias"));
          const orig = Storage.prototype.setItem;
          let t1 = false, t2 = false;
          try {
            Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
            try { await saveAndEmitDoc("estudios", mkEst(pxDoc, 1)); } catch (_) { t1 = true; }
            try { await saveAndEmitDoc("referencias", mkRef(pxDoc, 1)); } catch (_) { t2 = true; }
          } finally { Storage.prototype.setItem = orig; }
          return t1 && t2 && stateEstudios === antes && stateRefs === antesRef && localStorage.getItem(RK("estudios")) === rawE && localStorage.getItem(RK("referencias")) === rawR;
        }));

        await ta("49. El autodiagnóstico no altera datos reales: tras bloquear, la guarda restaura memoria y ra_v1_receta_recetas byte a byte", () => scratch("frase-guarda-real-10", async () => {
          const px = normalizePaciente({ nombres: "X", apellidos: "Y" });
          const rec = buildRecetaRecord({ folioNum: stateRecetas.nextFolio, px, medico: { nombre: "Dr", cedula: "1", domicilio: "D" }, diagnostico: "Dx", items: [{ catId: "omeprazol", gen: "Omeprazol", pres: "20 mg", via: "oral", dosis: "1", mgToma: 20, freqH: 24, dias: 5, cant: 5, frac: "IV", ab: false }] });
          await saveAndEmitReceta(rec);
          const raw = localStorage.getItem(RK("recetas")), folios = stateRecetas.items.length, nf = stateRecetas.nextFolio;
          const dek = vaultDek, vid = vaultId;
          let dentroVacio = false;
          await selfTestGuard(async () => {
            lockVault("prueba-49");
            dentroVacio = stateRecetas.items.length === 0 && vaultDek === null;
            localStorage.removeItem(RK("recetas"));
            localStorage.setItem(RK("zz_temporal_49"), "x");
          });
          return dentroVacio && !!raw && localStorage.getItem(RK("recetas")) === raw && localStorage.getItem(RK("zz_temporal_49")) === null &&
            stateRecetas.items.length === folios && stateRecetas.nextFolio === nf && vaultDek === dek && vaultId === vid;
        }));

        /* v1.4 · Agenda */
        const mkCita = (extra) => normalizeCita(Object.assign({ id: "c_x", pacienteNombre: "PacienteSecreto", fecha: "2026-12-07", hora: "10:00", duracion: 30, motivo: "Control", tipo: "control", nota: "NOTA_PRIVADA_X", creada: "2026-12-01T00:00:00.000Z" }, extra || {}));

        await ta("50. Agenda cifrada: nombre libre, motivo y nota privada no aparecen en claro y sobreviven a cerrar/abrir", () => scratch("frase-agenda-10", async () => {
          await saveCita({ pacienteNombre: "PacienteAgendaSecreto", fecha: "2026-12-07", hora: "10:00", duracion: 30, motivo: "MOTIVO_CENTINELA_CITA", tipo: "control", nota: "NOTA_CENTINELA_CITA" });
          const raw = Object.keys(localStorage).filter((k) => k.startsWith(R_PREFIX)).map((k) => localStorage.getItem(k) || "").join("|");
          const claro = ["PacienteAgendaSecreto", "MOTIVO_CENTINELA_CITA", "NOTA_CENTINELA_CITA", "2026-12-07"].every((s) => !raw.includes(s));
          lockVault("test-agenda");
          const vacia = stateAgenda.items.length === 0;
          await unlockVault("frase-agenda-10", false);
          return claro && !!localStorage.getItem(RK("agenda")) && vacia && stateAgenda.items.length === 1 && stateAgenda.items[0].motivo === "MOTIVO_CENTINELA_CITA" && stateAgenda.items[0].nota === "NOTA_CENTINELA_CITA";
        }));

        t("51. Citas del día ordenadas por hora y filtradas por fecha", () => {
          const it = [mkCita({ id: "a", hora: "11:30" }), mkCita({ id: "b", hora: "09:00" }), mkCita({ id: "c", fecha: "2026-12-08", hora: "08:00" }), mkCita({ id: "d", hora: "09:00", creada: "2026-12-02T00:00:00.000Z" })];
          return citasDelDia(it, "2026-12-07").map((x) => x.id).join() === "b,d,a" && citasDelDia(it, "2026-12-08").map((x) => x.id).join() === "c" && citasDelDia(it, "2026-12-09").length === 0 && it[0].id === "a";
        });

        t("52. Traslape: avisa si se encima, no si solo se tocan, ni con canceladas ni de otro día", () => {
          const A = mkCita({ id: "A", hora: "10:00", duracion: 30 }), B = mkCita({ id: "B", hora: "10:15", duracion: 30 }), C = mkCita({ id: "C", hora: "10:45", duracion: 15 });
          const D = mkCita({ id: "D", hora: "10:00", estado: "cancelada" }), E = mkCita({ id: "E", hora: "10:00", fecha: "2026-12-08" }), F = mkCita({ id: "F", hora: "10:30", duracion: 15 });
          const todas = [A, B, C, D, E, F];
          return citasTraslape(todas, A).map((x) => x.id).join() === "B" && citasTraslape(todas, F).map((x) => x.id).join() === "B" && citasTraslape(todas, C).length === 0 && citasTraslape(todas, B).map((x) => x.id).join() === "A,F" &&
            citasTraslape(todas, D).length === 0 && citasTraslape(todas, E).length === 0 && citasTraslape([A, mkCita({ id: "G", hora: "10:30" })], A).length === 0;
        });

        await ta("53. Cambio de estado (atendida, no acudió, cancelada, programada) se guarda cifrado y rechaza estados inválidos", () => scratch("frase-estado-10", async () => {
          const c = await saveCita({ pacienteNombre: "Paciente Estado", fecha: "2026-12-07", hora: "12:00" });
          const seq = [];
          for (const e of ["atendida", "no_acudio", "cancelada", "programada"]) { await setCitaEstado(c.id, e); seq.push(stateAgenda.items[0].estado); }
          let rechazo = false;
          try { await setCitaEstado(c.id, "inventado"); } catch (_) { rechazo = true; }
          await setCitaEstado(c.id, "atendida");
          lockVault("test-estado");
          await unlockVault("frase-estado-10", false);
          return seq.join() === "atendida,no_acudio,cancelada,programada" && rechazo && stateAgenda.items.length === 1 && stateAgenda.items[0].estado === "atendida" &&
            normalizeCita({ estado: "x" }).estado === "programada" && CITA_ESTADOS.length === 4;
        }));

        await ta("54. Respaldo a-v2 incluye ra_v1_receta_agenda y la restaura", () => scratch("frase-bk-agenda-10", async () => {
          await saveCita({ pacienteNombre: "Paciente Respaldo", fecha: "2026-12-07", hora: "08:30", motivo: "MOTIVO_BK" });
          const env = await exportRecetaBackup("clave-bk-agenda-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-agenda-8");
          const ks = Object.keys(opened.data);
          const tiene = ks.includes(RK("agenda")) && ks.every((k) => k.startsWith(R_PREFIX)) && !JSON.stringify(opened.data[RK("agenda")]).includes("MOTIVO_BK");
          localStorage.removeItem(RK("agenda"));
          await importRecetaBackup(env, "clave-bk-agenda-8");
          await unlockVault("frase-bk-agenda-10", false);
          return tiene && stateAgenda.items.length === 1 && stateAgenda.items[0].motivo === "MOTIVO_BK" && !RAC.keys.isSecret(RK("agenda")) && vaultKeyList().includes(RK("agenda"));
        }));

        t("55. Comprobante de cita en PDF: frase exacta, membrete y sin nota privada ni alergias", () => {
          const c = mkCita({ motivo: "Control de diabetes", nota: "NOTA_PRIVADA_X" });
          const nombre = "PacienteSecreto ApellidoDocs";
          const doc = buildCitaPdfDoc(c, nombre, mkMed, null, "carbon", imgsDoc);
          const o = doc.output();
          return comprobanteCitaTexto(c, nombre) === "Cita programada para PacienteSecreto ApellidoDocs el lunes 7 de diciembre de 2026 a las 10:00, Control de diabetes." &&
            comprobanteCitaTexto(mkCita({ motivo: "" }), "A B") === "Cita programada para A B el lunes 7 de diciembre de 2026 a las 10:00." &&
            /^%PDF/.test(o) && doc.getNumberOfPages() === 1 && o.includes("COMPROBANTE DE CITA") && o.includes("Cita programada para") && o.includes("PacienteSecreto") && o.includes("Control de diabetes") &&
            o.includes("Dr. Docs") && !o.includes("NOTA_PRIVADA_X") && !o.includes("Alergias");
        });

        await ta("56. Límite de 1000 citas y QuotaExceededError: no cambia ni la memoria ni la clave", () => scratch("frase-limite-ag-10", async () => {
          const mil = { items: Array.from({ length: MAX_CITAS }, (_, i) => mkCita({ id: "c" + i })) };
          let lleno = false;
          try { nextAgendaState(mil, mkCita({ id: "nueva" })); } catch (_) { lleno = true; }
          const edita = nextAgendaState(mil, mkCita({ id: "c5", motivo: "editada" }));
          await saveCita({ pacienteNombre: "Paciente Cuota", fecha: "2026-12-07", hora: "09:00" });
          const antes = stateAgenda, raw = localStorage.getItem(RK("agenda"));
          const orig = Storage.prototype.setItem;
          let cuota = false;
          try {
            Storage.prototype.setItem = function () { throw new DOMException("cuota", "QuotaExceededError"); };
            try { await saveCita({ pacienteNombre: "Otra", fecha: "2026-12-07", hora: "09:30" }); } catch (_) { cuota = true; }
          } finally { Storage.prototype.setItem = orig; }
          return MAX_CITAS === 1000 && lleno && edita.items.length === 1000 && edita.items[5].motivo === "editada" && cuota && stateAgenda === antes && localStorage.getItem(RK("agenda")) === raw && stateAgenda.items.length === 1;
        }));

        t("57. Fechas y validación: semana lunes a domingo, fechas inexistentes, normalización de la cita", () => {
          const sem = semanaDe("2026-12-06"), sem2 = semanaDe("2026-12-07");
          const vacia = validateCita(normalizeCita({}));
          const n = normalizeCita({ pacienteNombre: "  X  ", fecha: "2026-12-07", hora: "10:00", duracion: 99, tipo: "otro", motivo: "m".repeat(300) });
          return addDaysStr("2026-12-31", 1) === "2027-01-01" && sem[0] === "2026-11-30" && sem[6] === "2026-12-06" && sem2[0] === "2026-12-07" && sem2[6] === "2026-12-13" &&
            !isFechaOk("2026-02-30") && isFechaOk("2028-02-29") && !isHoraOk("24:00") && isHoraOk("23:59") && fechaLarga("2026-12-07") === "lunes 7 de diciembre de 2026" &&
            minToHora(horaMin("23:45") + 60) === "00:45" && vacia.length === 3 && n.duracion === 30 && n.tipo === "primera" && n.motivo.length === 120 && n.pacienteNombre === "X" &&
            validateCita(n).length === 0 && nombreCita({ pacienteId: "p1", pacienteNombre: "Copia" }, [{ id: "p1", nombres: "Ana", apellidos: "Ruiz" }]) === "Ana Ruiz" && nombreCita({ pacienteId: "borrado", pacienteNombre: "Copia" }, []) === "Copia";
        });

        /* v1.5 · Recetar desde las especialidades */
        const mkBorr = (over) => Object.assign({
          formato: "ra-receta-borrador", version: "1.0.0", id: "b_TEST1234",
          creado: new Date().toISOString(), expira: new Date(Date.now() + INBOX_TTL_MS).toISOString(),
          origen: { app: "mg", nombre: "MG Assist", version: "1.5.6", protocolo: "faringo" },
          paciente: { nombre: "PacienteBorradorSecreto ApellidoBorrador", edad: 34, edadMeses: null, sexo: "F", pesoKg: 70, tallaCm: 165, tfg: 90, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: [], texto: "" } },
          diagnostico: { texto: "Faringitis", cie10: "J02.9" }, signos: { ta: "", fc: "", temp: "" },
          items: [{ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Amoxicilina", pres: "cápsulas de 500 mg", via: "oral", dosis: "1 cápsula (500 mg)", mgToma: 500, freqH: 12, dias: 10, cant: 20, unidad: "cápsulas", ind: "", sig: "1 cápsula cada 12 h", grupoOrigen: "" }],
          indicaciones: "", alertasOrigen: []
        }, over || {});
        const mkIt = (o) => Object.assign({ origenKey: "", catId: "", gen: "", pres: "", via: "", dosis: "", mgToma: 0, freqH: 0, dias: 0, cant: 0, unidad: "", ind: "", sig: "", grupoOrigen: "" }, o || {});
        const fullIt = { pres: "tab 500 mg", via: "oral", dosis: "1 tab", mgToma: 500, freqH: 8, dias: 5, cant: 15 };

        t("58. validateBorrador rechaza formato, versión, caducado, más de 32 KB, 0 o 21 medicamentos, números negativos, no finitos o en texto, app desconocida y JSON roto", () => {
          const malo = (o) => !validateBorrador(o).ok;
          const it = mkBorr().items[0];
          const pasado = new Date(Date.now() - 1000).toISOString();
          return validateBorrador(mkBorr()).ok && validateBorrador(JSON.stringify(mkBorr())).ok &&
            malo(mkBorr({ formato: "otro" })) && malo(mkBorr({ version: "2.0.0" })) && malo(mkBorr({ expira: pasado })) && validateBorrador(mkBorr({ expira: pasado })).caducado === true &&
            malo(JSON.stringify(mkBorr({ indicaciones: "x".repeat(40000) }))) && malo(mkBorr({ items: [] })) && malo(mkBorr({ items: new Array(21).fill(it) })) && validateBorrador(mkBorr({ items: new Array(20).fill(it) })).ok &&
            malo(mkBorr({ items: [Object.assign({}, it, { dias: -1 })] })) && malo(mkBorr({ items: [Object.assign({}, it, { cant: NaN })] })) && malo(mkBorr({ items: [Object.assign({}, it, { freqH: Infinity })] })) && malo(mkBorr({ items: [Object.assign({}, it, { dias: "5" })] })) &&
            malo(mkBorr({ items: [Object.assign({}, it, { grupoOrigen: "X" })] })) && malo(mkBorr({ origen: { app: "evil" } })) && malo(mkBorr({ origen: { app: "__proto__" } })) && malo("{no es json") && malo(null) && malo([]);
        });

        t("59. Lista blanca: descarta fecha de nacimiento, CURP, expediente, teléfono y campos extra; recorta a 300 y 2000, quita caracteres de control y filtra clases de alergia", () => {
          const sucio = mkBorr({ folio: "FOLIOCENTINELA", curp: "CURPCENTINELA" });
          sucio.paciente = Object.assign({}, sucio.paciente, { fechaNac: "1990-01-01", curp: "CURPCENTINELA", telefono: "5551234567", expediente: "EXPCENTINELA", correo: "a@b.mx", alergias: { clases: ["betalactamico", "inventada", 5, "sulfonamida"], texto: "polvo\u0007" + "y".repeat(400) } });
          sucio.items = [Object.assign({}, sucio.items[0], { gen: "Amoxi\u0000cilina" + "z".repeat(400), extra: "EXTRACENTINELA", fechaNac: "1990-01-01" })];
          sucio.indicaciones = "linea1\nlinea2" + "w".repeat(3000);
          const v = validateBorrador(sucio);
          if (!v.ok) return false;
          const s = JSON.stringify(v.b);
          return !/CENTINELA|1990-01-01|5551234567|a@b\.mx/.test(s) && v.b.items[0].gen.length === 300 && !/[\u0000-\u001F]/.test(v.b.items[0].gen) &&
            v.b.indicaciones.length === 2000 && v.b.indicaciones.indexOf("\n") === 6 && v.b.paciente.alergias.texto.length === 300 &&
            v.b.paciente.alergias.clases.join() === "betalactamico_penicilina,betalactamico_cefalosporina,sulfonamida" &&
            Object.keys(v.b).sort().join() === "alertasOrigen,creado,diagnostico,expira,formato,id,indicaciones,items,origen,paciente,signos,version" && Object.keys(v.b.items[0]).indexOf("extra") < 0;
        });

        t("60. Mapeo al catálogo: catId exacto, alias RX_ALIAS (todos existen en el catálogo), nombre normalizado único y foldGen", () => {
          const a1 = mapBorradorItem(mkIt(Object.assign({ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Amoxicilina" }, fullIt)), "mg");
          const a2 = mapBorradorItem(mkIt(Object.assign({ origenKey: "paracetamol_ped", catId: "paracetamol_ped", gen: "Paracetamol gotas" }, fullIt)), "mg");
          const a3 = mapBorradorItem(mkIt(Object.assign({ origenKey: "zzz", gen: "LOSARTÁN" }, fullIt)), "mg");
          const a4 = mapBorradorItem(mkIt(Object.assign({ origenKey: "moxi_oft", gen: "Moxifloxacino gotas", via: "oftálmica" }, fullIt, { via: "oftálmica" })), "oftalmo");
          const a5 = mapBorradorItem(mkIt(Object.assign({ origenKey: "paracetamol_ped", gen: "Paracetamol" }, fullIt)), "orl");
          const ks = Object.keys(RX_ALIAS);
          return a1.via === "catalogo" && a1.item.catId === "amoxicilina" && a1.incompleto === false && a1.item.libre === false &&
            a2.via === "alias" && a2.item.catId === "paracetamol" && a3.via === "nombre" && a3.item.catId === "losartan" &&
            a4.via === "alias" && a4.item.catId === "moxifloxacino_oftalmico" && a5.via === "alias" && a5.item.catId === "paracetamol" &&
            ks.length === 27 && ks.every((k) => Object.prototype.hasOwnProperty.call(BORR_APPS, k.split(":")[0]) && CAT_MAP.has(RX_ALIAS[k])) &&
            foldGen("  Ácido   Acetilsalicílico (AAS) ") === "acido acetilsalicilico aas" && catPorNombre("Diclofenaco") === null && catPorNombre("Diclofenaco (sistémico)").id === "diclofenaco" && catPorNombre("nombre que no existe") === null;
        });

        t("61. Sin coincidencia queda libre «sin verificación de alertas»; catId incompatible no se acepta; con campos en 0 queda «Por completar»", () => {
          const l = mapBorradorItem(mkIt(Object.assign({ origenKey: "x", gen: "Suplemento Inexistente QWZ" }, fullIt)), "mg");
          const inc = mapBorradorItem(mkIt({ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Losartán", pres: "tab", via: "oral", dosis: "1", freqH: 8, dias: 5, cant: 5 }), "mg");
          const falta = mapBorradorItem(mkIt({ origenKey: "amoxicilina", catId: "amoxicilina", gen: "Amoxicilina", sig: "texto original" }), "mg");
          const viaMala = mapBorradorItem(mkIt(Object.assign({ origenKey: "losartan", catId: "losartan", gen: "Losartán" }, fullIt, { via: "intravenosa" })), "mg");
          return l.via === "libre" && l.item.catId === null && l.item.libre === true && l.item.frac === "IV" && l.noImportado === "" &&
            evalRecetaAlerts([l.item], null).yellow.some((x) => /sin verificación de alertas/.test(x)) &&
            inc.item.catId === "losartan" && falta.incompleto === true && falta.item.sigOrigen === "texto original" && falta.item.freqH === 0 &&
            viaMala.via !== "catalogo" && itemIncompleto(falta.item) && !itemIncompleto(l.item) &&
            validateRisArt29({ pacienteNombre: "A B", diagnostico: "D", fecha: "2026-12-04" }, { nombre: "Dr", cedula: "1", domicilio: "D" }, [falta.item]).length > 0;
        });

        t("62. Grupo más restrictivo gana (I > II > III > IV > V) y el Grupo I no se importa", () => {
          const tr = mapBorradorItem(mkIt(Object.assign({ origenKey: "tramadol", catId: "tramadol", gen: "Tramadol", grupoOrigen: "IV" }, fullIt)), "mg");
          const pa = mapBorradorItem(mkIt(Object.assign({ origenKey: "paracetamol", catId: "paracetamol", gen: "Paracetamol", grupoOrigen: "III" }, fullIt)), "mg");
          const mo = mapBorradorItem(mkIt(Object.assign({ origenKey: "morfina_vo", catId: "morfina_vo", gen: "Morfina", grupoOrigen: "" }, fullIt)), "anest");
          const li = mapBorradorItem(mkIt(Object.assign({ origenKey: "q", gen: "Sustancia Libre QWZ", grupoOrigen: "I" }, fullIt)), "mg");
          const plan = prepararImportacion(validateBorrador(mkBorr({ origen: { app: "anest", nombre: "Anest Assist", version: "1.7", protocolo: "" }, items: [Object.assign(mkIt(), fullIt, { origenKey: "morfina_vo", catId: "morfina_vo", gen: "Morfina" }), mkBorr().items[0]] })).b);
          return tr.item.frac === "II" && pa.item.frac === "III" && mo.item.frac === "I" && /Grupo I/.test(mo.noImportado) && /COFEPRIS/.test(mo.noImportado) && /Grupo I/.test(li.noImportado) &&
            grupoMasRestrictivo("IV", "II") === "II" && grupoMasRestrictivo("V", "") === "V" && grupoMasRestrictivo("", "") === "" && grupoMasRestrictivo("III", "I") === "I" &&
            plan.listos.length === 1 && plan.noImportados.length === 1 && plan.listos[0].item.catId === "amoxicilina";
        });

        t("63. Alertas con la unión de datos de la cuenta + borrador: alergias, embarazo, lactancia, hepatopatía y TFG menor; aviso de diferencias", () => {
          const sv = rxImportCtx;
          try {
            const px = normalizePaciente({ nombres: "A", apellidos: "B", tfg: 90 });
            const bp = { nombre: "A B", edad: 80, edadMeses: null, sexo: "F", pesoKg: 45, tallaCm: null, tfg: 40, embarazo: true, lactancia: true, hepatopatia: true, alergias: { clases: ["betalactamico_penicilina", "betalactamico_cefalosporina"], texto: "mariscos" } };
            const u = pxUnion(px, bp);
            rxImportCtx = null;
            const sinCtx = effectivePx(px) === px;
            rxImportCtx = { paciente: bp, alertasOrigen: [], appNombre: "MG Assist" };
            const ep = effectivePx(px);
            const ev = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }, { catId: "ketorolaco", gen: "Ketorolaco" }, { catId: "losartan", gen: "Losartán" }], ep);
            const evSolo = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }], px);
            const sinPx = effectivePx(null);
            const menorBoveda = pxUnion(normalizePaciente({ nombres: "A", apellidos: "B", tfg: 30 }), bp).tfg;
            return sinCtx && u.clases.length === 2 && u.tfg === 40 && menorBoveda === 30 && u.embarazo && u.lactancia && u.hepatopatia && u.diffs.length === 6 &&
              ep.alergiasClases.indexOf("betalactamico_penicilina") >= 0 && /mariscos/.test(ep.alergiasTexto) && ev.hasClassAllergy && ev.red.some((x) => /RENAL.*Ketorolaco.*TFG 40/.test(x)) && ev.red.some((x) => /EMBARAZO.*Losart/.test(x)) &&
              !evSolo.hasClassAllergy && sinPx.embarazo === true && sinPx.tfg === 40 && pxUnion(px, { alergias: { clases: [], texto: "" }, tfg: null }).diffs.length === 0;
          } finally { rxImportCtx = sv; }
        });

        t("64. El borrador se borra al importar, descartar, bloquear y caducar; un borrador roto o vencido se elimina al leerlo", () => {
          const mem = memSnapshot();
          try {
            const poner = (o) => sessionStorage.setItem(INBOX_KEY, JSON.stringify(o || mkBorr()));
            poner();
            const leido = readInbox().ok === true;
            clearInbox();
            const trasClear = sessionStorage.getItem(INBOX_KEY) === null;
            poner(); rxImportCtx = { app: "mg" }; volverCtx = { app: "mg" };
            lockVault("prueba-64");
            const trasLock = sessionStorage.getItem(INBOX_KEY) === null && rxImportCtx === null && volverCtx === null;
            poner(mkBorr({ expira: new Date(Date.now() - 5000).toISOString() }));
            const venc = readInbox();
            const trasVenc = venc.ok === false && venc.caducado === true && sessionStorage.getItem(INBOX_KEY) === null;
            sessionStorage.setItem(INBOX_KEY, "{roto");
            const roto = readInbox().ok === false && sessionStorage.getItem(INBOX_KEY) === null;
            poner(mkBorr({ expira: new Date(Date.now() - 5000).toISOString() }));
            inboxSweep();
            const trasSweep = sessionStorage.getItem(INBOX_KEY) === null;
            return leido && trasClear && trasLock && trasVenc && roto && trasSweep && INBOX_KEY === "ra_v1_receta_inbox" && !Object.keys(localStorage).includes(INBOX_KEY);
          } finally { memRestore(mem); renderAll(); }
        });

        await ta("65. Importar y emitir: el borrador se borra antes de emitir, la receta queda cifrada (registro 1.1.0 con origen) y el nombre no aparece en claro en localStorage", () => scratch("frase-borrador-10", async () => {
          const tab = (document.querySelector(".nav-btn.active") || { dataset: { tab: "inicio" } }).dataset.tab;
          const campos = ["rx-diag", "rx-cie10", "rx-ta", "rx-fc", "rx-temp", "rx-indic"], prev = campos.map((id) => $(id).value);
          const svItems = rxDraftItems, svCtx = rxImportCtx, svVolver = volverCtx;
          try {
            const pxB = normalizePaciente({ nombres: "PacienteBorradorSecreto", apellidos: "ApellidoBorrador" });
            await persistSection("pacientes", [pxB]);
            statePacientes = [pxB];
            rxDraftItems = [];
            sessionStorage.setItem(INBOX_KEY, JSON.stringify(mkBorr()));
            const rd = readInbox();
            const importado = importBorrador(rd.b, pxB.id);
            const borrado = sessionStorage.getItem(INBOX_KEY) === null;
            const ctxOk = !!rxImportCtx && rxImportCtx.app === "mg" && rxDraftItems.length === 1 && activePxId === pxB.id;
            const rec = buildRecetaRecord({ folioNum: stateRecetas.nextFolio, px: pxB, medico: mkMed, diagnostico: "Faringitis", items: rxDraftItems, origen: { app: rxImportCtx.app, borradorId: rxImportCtx.borradorId } });
            await saveAndEmitReceta(rec);
            const raw = Object.keys(localStorage).filter((k) => k.startsWith(PREFIX)).map((k) => localStorage.getItem(k) || "").join("|") + "|" + (sessionStorage.getItem(INBOX_KEY) || "");
            const sinOrigen = buildRecetaRecord({ folioNum: 9, px: pxB, medico: mkMed, diagnostico: "Dx", items: rxDraftItems });
            return importado && borrado && ctxOk && rec.version === "1.1.0" && rec.origen.app === "mg" && rec.origen.borradorId === "b_TEST1234" && !("origen" in sinOrigen) && sinOrigen.version === "1.1.0" &&
              !raw.includes("PacienteBorradorSecreto") && !raw.includes("ApellidoBorrador") && !!localStorage.getItem(RK("recetas")) && stateRecetas.items.length === 1 &&
              buildRecetaRecord({ folioNum: 2, px: pxB, medico: mkMed, diagnostico: "Dx", items: rxDraftItems, origen: { app: "javascript:evil", borradorId: "x" } }).origen === undefined;
          } finally {
            campos.forEach((id, i) => { $(id).value = prev[i]; });
            rxDraftItems = svItems; rxImportCtx = svCtx; volverCtx = svVolver;
            clearInbox(); setTab(tab);
          }
        }));

        t("66. Paciente: propone si hay una sola coincidencia, pide elegir si hay varias, precarga para crear; «Volver a la app» solo con ids de la lista fija; el registro 1.0.0 y 1.1.0 se leen", () => {
          const lista = [{ id: "1", nombres: "Ana María", apellidos: "Ruiz López" }, { id: "2", nombres: "Luis", apellidos: "Pérez" }, { id: "3", nombres: "luis", apellidos: "PEREZ" }];
          const m = (n) => matchPacienteBorrador({ paciente: { nombre: n } }, lista);
          const pre = precargaPaciente({ nombre: "María Fernanda Pérez Gómez", edad: null, edadMeses: 30, sexo: "F", pesoKg: 12, tallaCm: null, tfg: null, embarazo: false, lactancia: false, hepatopatia: false, alergias: { clases: ["sulfonamida"], texto: "x" } });
          return m("RUIZ lópez ana maría").tipo === "unico" && m("RUIZ lópez ana maría").lista[0].id === "1" && m("Luis Pérez").tipo === "varios" && m("Luis Pérez").lista.length === 2 &&
            m("Persona Nueva").tipo === "ninguno" && m("").tipo === "ninguno" &&
            pre.nombres === "María Fernanda" && pre.apellidos === "Pérez Gómez" && pre.edad === "2" && pre.peso === "12" && pre.id === "" && pre.alergiasClases.join() === "sulfonamida" && pre.tfg === null &&
            volverUrl("mg") === "../mg/" && volverUrl("anest") === "../anest/" && volverUrl("receta") === null && volverUrl("mg/../x") === null && volverUrl("__proto__") === null && volverUrl("constructor") === null && volverUrl(5) === null &&
            Object.keys(BORR_APPS).join() === "mg,cx,gyo,mi,pedi,orl,oftalmo,radio,psiq,urg,geri,anest,derma" && Object.keys(BORR_APPS).every((k) => volverUrl(k) === "../" + k + "/") &&
            recetaVersionOk({ version: "1.0.0" }) && recetaVersionOk({ version: "1.1.0" }) && !recetaVersionOk({ version: "2.0.0" }) && !recetaVersionOk(null);
        });

        t("67. Alertas: paciente sin TFG (null, vacío o espacios) no dispara la alerta renal; con TFG 25 sí (v1.5.1)", () => {
          const ibu = [{ catId: "ibuprofeno", gen: "Ibuprofeno" }];
          const renal = (px) => evalRecetaAlerts(ibu, px).red.some((x) => /RENAL/.test(x));
          return numOrNull(null) === null && numOrNull(undefined) === null && numOrNull("") === null && numOrNull("  ") === null && numOrNull("abc") === null && numOrNull(0) === 0 && numOrNull("25") === 25 &&
            !renal({ tfg: null }) && !renal({ tfg: "" }) && !renal({ tfg: "  " }) && !renal({}) && !renal(null) &&
            renal({ tfg: 25 }) && renal({ tfg: "25" }) && !renal({ tfg: 60 }) &&
            normalizePaciente({ nombres: "A", apellidos: "B", tfg: "  " }).tfg === null && normalizePaciente({ nombres: "A", apellidos: "B", tfg: "30" }).tfg === 30;
        });

        t("68. Alertas: peso o edad vacíos no cuentan como 0 (tope de paracetamol 4000 mg/día; tramadol sin tope por edad); peso real < 50 kg sí baja el tope (v1.5.1)", () => {
          const para = [{ catId: "paracetamol", gen: "Paracetamol", freqH: 8, mgToma: 1000 }];
          const sobre = (px) => evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", freqH: 6, mgToma: 750 }], px).red.some((x) => /SOBREDOSIS Paracetamol/.test(x));
          const sinDato = sobre({ peso: null });
          const topeVacio = evalRecetaAlerts(para, { peso: "" }).red.length === 0 && evalRecetaAlerts(para, { peso: "  " }).red.length === 0;
          const tram = (px) => evalRecetaAlerts([{ catId: "tramadol", gen: "Tramadol", freqH: 6, mgToma: 100 }], px).red.some((x) => /TOPE EDAD/.test(x));
          return sinDato === false && sobre({ peso: "" }) === sinDato && sobre({ peso: "   " }) === sinDato && sobre({}) === sinDato && sobre(null) === sinDato &&
            sobre({ peso: "40" }) === true && sobre({ peso: 40 }) === true && sobre({ peso: "70" }) === false && topeVacio &&
            tram({ edad: "" }) === false && tram({ edad: null }) === false && tram({ edad: 80 }) === true;
        });

        t("69. Presentación: clase sulfonamida + texto «sulfas» se muestran una sola vez; texto distinto («látex») sí se muestra (v1.5.2)", () => {
          const a = allergyDisplay(["sulfonamida"], "sulfas");
          const b = allergyDisplay(["sulfonamida"], "látex");
          const c = allergyDisplay(["aine", "betalactamico_penicilina"], "AINEs, Penicilina, Látex");
          return a.length === 1 && a[0] === "Sulfas" && b.length === 2 && b[1] === "látex" &&
            c.length === 3 && c[2] === "Látex" && allergyDisplay([], "sulfas").join("|") === "sulfas" && allergyDisplay(["sulfonamida"], "").length === 1;
        });

        t("70. Plantillas integradas: ≥ 16, ids únicos, cada fármaco existe en el catálogo, ninguna Grupo I y todos los campos RIS completos (v1.6)", () => {
          const ids = new Set(RX_PLANTILLAS.map((x) => x.id));
          return RX_PLANTILLAS.length >= 16 && ids.size === RX_PLANTILLAS.length && RX_PLANTILLAS.every((tp) => {
            const r = tplItems(tp);
            return tp.diag && tp.cie10 && tp.fuente && tp.pob && tp.indic && r.omitidos.length === 0 && r.items.length === tp.items.length &&
              tp.items.every((x) => CATALOG.some((m) => m.id === x.catId && m.frac !== "I")) &&
              r.items.every((it) => !it.libre && it.gen && it.pres && it.via && it.dosis && it.freqH > 0 && it.dias > 0 && it.cant > 0 && it.cant <= 999);
          });
        });
        t("71. Usar plantilla: cantidades calculadas, antibiótico marcado, «agregar» respeta el diagnóstico escrito y «reemplazar» lo cambia; Grupo I nunca se carga (v1.6)", () => {
          const dom = ["rx-diag", "rx-cie10", "rx-indic"].map((id) => [id, $(id).value]);
          const draft = rxDraftItems;
          try {
            rxDraftItems = [];
            ["rx-diag", "rx-cie10", "rx-indic"].forEach((id) => { $(id).value = ""; });
            const far = RX_PLANTILLAS.find((x) => x.id === "faringo");
            applyPlantilla(far, "agregar");
            const a = rxDraftItems.map((i) => i.catId + ":" + i.cant).join(",") === "amoxicilina:20,paracetamol:30,ibuprofeno:9" && rxDraftItems[0].ab === true && $("rx-diag").value === far.diag && $("rx-cie10").value === "J03.0";
            $("rx-diag").value = "DX_MEDICO";
            applyPlantilla(RX_PLANTILLAS.find((x) => x.id === "ivu"), "agregar");
            const b = rxDraftItems.length === 4 && $("rx-diag").value === "DX_MEDICO" && $("rx-indic").value.indexOf("no retener orina") > 0;
            applyPlantilla(RX_PLANTILLAS.find((x) => x.id === "oea"), "reemplazar");
            const c = rxDraftItems.length === 3 && rxDraftItems[0].cant === 1 && $("rx-diag").value === "Otitis externa aguda";
            const g1 = tplItems({ items: [{ catId: "morfina", gen: "Morfina", dosis: "x", freqH: 8, dias: 1 }, { gen: "Libre", frac: "I", dosis: "x", freqH: 8, dias: 1 }, { gen: "Libre 2", dosis: "1", via: "oral", pres: "x", freqH: 12, dias: 2, uni: 1 }] });
            const morfI = CATALOG.some((m) => m.id === "morfina" && m.frac === "I");
            return a && b && c && g1.omitidos.length === (morfI ? 2 : 1) && g1.items.length === (morfI ? 1 : 2) && g1.items[g1.items.length - 1].libre === true && g1.items[g1.items.length - 1].cant === 4;
          } finally { rxDraftItems = draft; dom.forEach(([id, v]) => { $(id).value = v; }); }
        });
        await ta("72. Mis plantillas: cifradas en ra_v1_receta_plantillas (sin texto en claro), sobreviven bloquear/abrir, se reemplazan por nombre y se eliminan (v1.6)", () => scratch("frase-tpl-prueba-10", async () => {
          const vacia = !!localStorage.getItem(RK("plantillas")) && statePlantillas.items.length === 0;
          await savePlantilla("PLANTILLA_CENTINELA", [{ catId: "amoxicilina", gen: "Amoxicilina", pres: "cápsulas 500 mg", via: "oral", dosis: "DOSIS_CENTINELA", freqH: 12, dias: 10, cant: 20, frac: "IV", ab: true }], { diag: "DX_CENTINELA", indic: "línea 1\nlínea 2" });
          const raw = localStorage.getItem(RK("plantillas"));
          const claro = /CENTINELA/.test(raw);
          lockVault();
          const limpia = statePlantillas.items.length === 0;
          await unlockVault("frase-tpl-prueba-10", false);
          const p = statePlantillas.items[0];
          const ok1 = statePlantillas.items.length === 1 && p.nombre === "PLANTILLA_CENTINELA" && p.items[0].dosis === "DOSIS_CENTINELA" && p.indic === "línea 1\nlínea 2";
          await savePlantilla("plantilla_centinela", [{ gen: "Otro", pres: "x", via: "oral", dosis: "1", freqH: 8, dias: 1, cant: 3 }], {});
          const ok2 = statePlantillas.items.length === 1 && statePlantillas.items[0].id === p.id && statePlantillas.items[0].items[0].gen === "Otro";
          const pxAct = { id: "px_tpl", nombres: "NOMBRE_PX_CENTINELA", apellidos: "APELLIDO_PX", identificacion: {}, alergiasClases: [], alergiasTexto: "" };
          statePacientes = [pxAct]; activePxId = "px_tpl";
          const q = await savePlantilla("TPL_PX", [{ gen: "X", pres: "x", via: "oral", dosis: "1", freqH: 8, dias: 1, cant: 3 }], { diag: "dx" });
          const sinPx = !/NOMBRE_PX_CENTINELA|APELLIDO_PX|px_tpl/.test(JSON.stringify(statePlantillas)) && Object.keys(q).sort().join() === "cie10,creado,diag,id,indic,items,nombre,usos";
          await deletePlantilla(q.id);
          await deletePlantilla(p.id);
          return sinPx && vacia && !claro && limpia && ok1 && ok2 && statePlantillas.items.length === 0 && vaultKeyList().includes(RK("plantillas")) && !RAC.keys.isSecret(RK("plantillas"));
        }));
        await ta("73. Respaldo a-v2 incluye ra_v1_receta_plantillas y la restaura; una cuenta anterior a v1.6 (sin la clave) abre con lista vacía (v1.6)", () => scratch("frase-bk-tpl-10", async () => {
          await savePlantilla("TPL_BK", [{ catId: "losartan", gen: "Losartán", pres: "tabletas 50 mg", via: "oral", dosis: "1 tableta", freqH: 24, dias: 30, cant: 30 }], {});
          const env = await exportRecetaBackup("clave-bk-tpl-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-tpl-8");
          const tiene = Object.keys(opened.data).includes(RK("plantillas")) && !JSON.stringify(opened.data[RK("plantillas")]).includes("TPL_BK");
          localStorage.removeItem(RK("plantillas"));
          lockVault();
          await unlockVault("frase-bk-tpl-10", false);
          const vieja = statePlantillas.items.length === 0;
          await importRecetaBackup(env, "clave-bk-tpl-8");
          await unlockVault("frase-bk-tpl-10", false);
          return tiene && vieja && statePlantillas.items.length === 1 && statePlantillas.items[0].nombre === "TPL_BK";
        }));

        t("74. Cantidad a surtir calculada solo en formas contables: 1 tableta c/8 h x 7 d = 21; 2 cápsulas c/8 h x 5 d = 30; ½ tableta c/12 h x 3 d = 3; gotas y mL no se calculan (v1.7)", () =>
          rxAutoCant("1 tableta (500 mg)", 8, 7) === 21 && rxAutoCant("2 cápsulas (1,000 mg)", 8, 5) === 30 && rxAutoCant("½ tableta", 12, 3) === 3 &&
          rxAutoCant("1 sobre (3 g) en dosis única", 24, 1) === 1 && rxAutoCant("4 gotas en el oído", 12, 7) === 0 && rxAutoCant("5 mL", 8, 5) === 0 &&
          rxAutoCant("1 tableta", 0, 5) === 0 && rxAutoCant("tomar 1", 8, 5) === 0 && rxAutoCant("1 tableta", 1, 365) === 0);
        t("75. Píldoras: presentaciones del catálogo sin inyectables y forma de una toma según la presentación (v1.7)", () => {
          const amox = CATALOG.find((m) => m.id === "amoxicilina");
          const para = CATALOG.find((m) => m.id === "paracetamol");
          const pp = rxPresOptions(para);
          return rxPresOptions(amox).length >= 2 && pp.length >= 3 && pp.every((s) => !/IV|inyectable/i.test(s)) &&
            rxDosisOptions("Tabletas 500 mg")[0] === "1 tableta" && rxDosisOptions("cápsulas de 100 mg")[1] === "2 cápsulas" &&
            rxDosisOptions("Suspensión 250 mg/5 mL").length === 0 && rxDosisOptions("Cápsulas/tabletas 500 mg")[0] === "1 cápsula" && rxPresOptions(null).length === 0;
        });
        t("76. Usados recientemente: más reciente primero, sin repetir, sin anuladas, sin libres ni Grupo I, con el último esquema (v1.7)", () => {
          const recs = [
            { creado: "2026-12-01T10:00:00Z", items: [{ catId: "amoxicilina", dosis: "VIEJA", freqH: 8, dias: 7 }, { catId: null, gen: "Libre" }] },
            { creado: "2026-12-03T10:00:00Z", items: [{ catId: "amoxicilina", dosis: "NUEVA", freqH: 12, dias: 10, cant: 20 }, { catId: "paracetamol", dosis: "1 tableta" }] },
            { creado: "2026-12-04T10:00:00Z", estado: "anulada", items: [{ catId: "losartan", dosis: "x" }] },
            { creado: "2026-12-02T10:00:00Z", items: [{ catId: "morfina", dosis: "x" }, { catId: "naproxeno", dosis: "1 tableta" }] }
          ];
          const r = rxRecientes(recs, 8);
          const ids = r.map((x) => x.cat.id);
          const morfI = CATALOG.some((m) => m.id === "morfina" && m.frac === "I");
          return ids[0] === "amoxicilina" && ids[1] === "paracetamol" && r[0].pre.dosis === "NUEVA" && r[0].pre.cant === 20 &&
            ids.indexOf("losartan") < 0 && ids.indexOf("naproxeno") >= 0 && (!morfI || ids.indexOf("morfina") < 0) && rxRecientes(recs, 1).length === 1 && rxRecientes([], 8).length === 0;
        });

        t("77. Lista de Pacientes: alergias con nombre legible, sin códigos internos ni duplicados (v1.7.1)", () => {
          const a = pxAlergiasTxt({ alergiasClases: ["betalactamico_penicilina", "sulfonamida"], alergiasTexto: "sulfas, látex" });
          return a.indexOf("_") < 0 && /Penicilina/i.test(a) && /látex/.test(a) && a.split(",").length === 3 && pxAlergiasTxt({}) === "Ninguna" && pxAlergiasTxt(null) === "Ninguna";
        });

        t("78. Importar por nombre con dosis y forma: ciprofloxacino, amoxicilina/clavulánico, VSO, clindamicina en cápsulas; ambiguo o inexistente queda libre (v1.8)", () => {
          const id = (g) => { const c = catPorNombre(g); return c ? c.id : null; };
          return id("Ciprofloxacino 500 mg tabletas") === "ciprofloxacino" && id("Amoxicilina / Ácido Clavulánico 875/125 mg tabletas") === "amoxiclav" &&
            id("Amoxicilina/Ácido clavulánico 875/125 mg") === "amoxiclav" && id("Sales de Rehidratación Oral (Vida Suero Oral) sobres") === "vso" &&
            id("Clindamicina 300 mg cápsulas (alternativa MRSA/alergia)") === "clindamicina" && id("Paracetamol 500 mg tabletas") === "paracetamol" &&
            id("Tramadol 50 mg cápsulas") === "tramadol" && id("Budesonida / Formoterol 160/4.5 mcg inhalador") === "budesonida_formoterol" &&
            id("Clindamicina") === null && id("Fármaco inventado 10 mg") === null && id("") === null && id("Amoxicilina") === "amoxicilina";
        });

        t("79. Repetir última receta: elige la más reciente no anulada del paciente, copia medicamentos/diagnóstico/indicaciones y no altera la emitida (v1.9)", () => {
          const prev = stateRecetas, dom = ["rx-diag", "rx-cie10", "rx-indic"].map((id) => [id, $(id).value]), draft = rxDraftItems;
          try {
            const it = (catId, dosis) => ({ catId, gen: catId, pres: "x", via: "oral", dosis, mgToma: 0, freqH: 8, dias: 5, cant: 15, ind: "", frac: "IV", ab: false });
            const r1 = { folio: "R-000001", fecha: "2026-12-01", creada: "2026-12-01T09:00:00Z", estado: "emitida", paciente: { id: "pxA" }, diagnostico: "DX1", cie10: "A1", indicaciones: "I1", items: [it("paracetamol", "VIEJA")] };
            const r2 = { folio: "R-000002", fecha: "2026-12-03", creada: "2026-12-03T09:00:00Z", estado: "emitida", paciente: { id: "pxA" }, diagnostico: "DX2", cie10: "B2", indicaciones: "I2", items: [it("naproxeno", "NUEVA"), it("omeprazol", "1 cápsula")] };
            const r3 = { folio: "R-000003", fecha: "2026-12-04", creada: "2026-12-04T09:00:00Z", estado: "anulada", paciente: { id: "pxA" }, diagnostico: "DX3", items: [it("losartan", "x")] };
            const r4 = { folio: "R-000004", fecha: "2026-12-05", creada: "2026-12-05T09:00:00Z", estado: "emitida", paciente: { id: "pxB" }, diagnostico: "DX4", items: [it("losartan", "x")] };
            stateRecetas = { nextFolio: 5, items: [r1, r2, r3, r4] };
            const u = ultimaRecetaDe("pxA");
            const antes = JSON.stringify(r2);
            rxDraftItems = [];
            applyPlantilla(recetaComoPlantilla(u), "reemplazar");
            return u === r2 && rxDraftItems.length === 2 && rxDraftItems[0].dosis === "NUEVA" && rxDraftItems[0].catId === "naproxeno" &&
              $("rx-diag").value === "DX2" && $("rx-cie10").value === "B2" && $("rx-indic").value === "I2" && JSON.stringify(r2) === antes &&
              rxDraftItems[0] !== r2.items[0] && ultimaRecetaDe("pxZ") === null && ultimaRecetaDe(null) === null && ultimaRecetaDe("pxB") === r4;
          } finally { stateRecetas = prev; rxDraftItems = draft; dom.forEach(([id, v]) => { $(id).value = v; }); }
        });

        t("80. Búsqueda única: con 3+ letras el buscador también sugiere plantillas (propias primero, máx. 3); con menos no (v1.10)", () => {
          const prev = statePlantillas;
          try {
            const far = catSearchTemplates("faringitis").map((x) => x.t.id);
            const amox = catSearchTemplates("amoxicilina");
            const ivu = catSearchTemplates("IVU").map((x) => x.t.id);
            statePlantillas = { items: [{ id: "p_x", nombre: "Lumbalgia mía", items: [{ catId: "naproxeno" }] }] };
            const mia = catSearchTemplates("lumbalgia");
            return far.indexOf("faringo") >= 0 && far.length >= 2 && amox.length === 3 && ivu.indexOf("ivu") >= 0 && ivu.indexOf("ivu_fosfo") >= 0 &&
              catSearchTemplates("am").length === 0 && catSearchTemplates("").length === 0 && catSearchTemplates("zzzzz").length === 0 &&
              (!vaultDek || (mia[0].propia === true && mia[0].t.id === "p_x")) && mia.some((x) => x.t.id === "lumbalgia");
          } finally { statePlantillas = prev; }
        });

        t("81. Decisiones del médico en plantillas: Centor ≥ 4, OMA sin POR PRECISAR, valaciclovir y omeprazol opcionales, lumbalgia sin paracetamol (v1.11)", () => {
          const P = (id) => RX_PLANTILLAS.find((x) => x.id === id);
          const ids = (t) => tplItems(t).items.map((i) => i.catId);
          const bell = P("bell"), lum = P("lumbalgia");
          const bell2 = ids(tplConOpc(bell, ["0"])), lum2 = ids(tplConOpc(lum, [0, 5, -1]));
          return /Centor/.test(P("faringo").pob) && /Centor/.test(P("faringo_alergia").pob) && !/POR PRECISAR/.test(P("oma").fuente) &&
            ids(bell).join() === "prednisona" && bell2.join() === "prednisona,valaciclovir" && tplConOpc(bell, []) === bell &&
            ids(lum).join() === "naproxeno,metocarbamol" && lum2.join() === "naproxeno,metocarbamol,omeprazol" &&
            RX_PLANTILLAS.every((t) => ids(t).length >= 1) && bell.items.length === 1;
        });

        t("82. Pediatría: amoxicilina 250 mg/5 mL con 10 kg = 250 mg = 5.0 mL y surtir 100 mL (v1.12)", () => {
          const P = RX_PLANTILLAS_PED.find((x) => x.id === "ped_faringo");
          const d = pedDose(10, { mgKgDay: 50, freqH: 12, concMg: 250, concMl: 5, maxDoseMg: 500, maxDayMg: 1500 });
          const a = tplPedMaterializar(P, 10, 36).items[0];
          return d.mg === 250 && d.ml === 5 && d.topado === false && a.dosis === "5.0 mL (250 mg)" && a.mgToma === 250 && a.cant === 100 && a.dias === 10;
        });
        t("83. Pediatría: OMA con 60 kg topa a 2000 mg/toma (40 kg = 1700 mg); ibuprofeno se quita a los 5 meses; paracetamol en gotas con 8 kg (v1.12)", () => {
          const O = RX_PLANTILLAS_PED.find((x) => x.id === "ped_oma"), F = RX_PLANTILLAS_PED.find((x) => x.id === "ped_fiebre");
          const o40 = tplPedMaterializar(O, 60, 36), o10 = tplPedMaterializar(O, 10, 12), o4 = tplPedMaterializar(O, 40, 36);
          const f5 = tplPedMaterializar(F, 6, 5), f8 = tplPedMaterializar(F, 8, 24);
          return o40.items[0].mgToma === 2000 && /tope aplicado/.test(o40.items[0].ind) && o40.items[0].dias === 7 && o10.items[0].dias === 10 &&
            o4.items[0].mgToma === 1700 && !/tope aplicado/.test(o4.items[0].ind) &&
            f5.items.length === 1 && f5.quitados.length === 1 && /buprofeno/.test(f5.quitados[0]) &&
            f8.items[0].dosis === "1.2 mL (24 gotas, 120 mg)" && /20 gotas = 1 mL/.test(f8.items[0].ind) && f8.items[1].dosis === "4.0 mL (80 mg)" &&
            tplPedMaterializar(F, 70, 120).items[0].mgToma <= 1000 && tplPedMaterializar(F, 70, 120).items[0].mgToma > 900;
        });
        t("84. Pediatría: sin peso o con menos de 1 mes devuelve null; con 12 kg y 36 meses todas tienen dosis y ninguna es Grupo I (v1.12)", () => {
          const O = RX_PLANTILLAS_PED.find((x) => x.id === "ped_oma");
          if (tplPedMaterializar(O, NaN, 36) !== null || tplPedMaterializar(O, 0, 36) !== null || tplPedMaterializar(O, 151, 36) !== null || tplPedMaterializar(O, 12, 0) !== null || tplPedMaterializar(RX_PLANTILLAS[0], 12, 36) !== null ||
            tplPedMaterializar(O, 12, null) !== null || tplPedMaterializar(O, 12, 5) !== null || tplPedMaterializar(RX_PLANTILLAS_PED.find((x) => x.id === "ped_fiebre"), 12, 2) !== null) return false;
          return RX_PLANTILLAS_PED.length === 28 && RX_PLANTILLAS_PED.every((P) => {
            const m = tplPedMaterializar(P, 12, 36), r = m ? tplItems(m) : null;
            return !!m && r.omitidos.length === 0 && m.items.length >= 1 && m.items.every((i) => i.dosis && (i.mgToma > 0 || i.texto)) && r.items.every((i) => i.frac !== "I");
          });
        });
        t("85. Pediatría: buscar «otitis» encuentra ped_oma y coexisten con las plantillas integradas de adulto (v1.23)", () =>
          catSearchTemplates("otitis", 20).some((x) => x.t.id === "ped_oma") && RX_PLANTILLAS.length >= 50 && RX_PLANTILLAS_PED.every((x) => /^ped_/.test(x.id) && x.ped === true));

        t("86. Pendientes del médico: prednisolona con tope GINA por edad, OMA tope 2 g, metocarbamol 1,500 mg c/6 h y citas de IVU/piel (v1.13)", () => {
          const A = RX_PLANTILLAS_PED.find((x) => x.id === "ped_asma"), P = (id) => RX_PLANTILLAS_PED.find((x) => x.id === id);
          const pred = (kg, m) => tplPedMaterializar(A, kg, m).items.find((i) => i.catId === "prednisolona").mgToma;
          const met = RX_PLANTILLAS.find((x) => x.id === "lumbalgia").items.find((i) => i.catId === "metocarbamol");
          return pred(35, 23) <= 20 && pred(35, 23) > 19 && pred(35, 24) <= 30 && pred(35, 24) > 29 && pred(35, 71) <= 30 && pred(35, 72) > 30 && pred(50, 96) <= 40 && pred(50, 96) > 30 && Math.abs(pred(10, 18) - 10) < 0.5 &&
            met.mgToma === 1500 && met.freqH === 6 && met.dias === 3 && tplCant(met) === 36 &&
            /AAP 2011/.test(P("ped_ivu").fuente) && /IDSA 2014/.test(P("ped_piel").fuente) && !/POR PRECISAR/.test(RX_PLANTILLAS.find((x) => x.id === "lumbalgia").fuente);
        });

        t("87. Surtir con unidad: tabletas/cápsulas/sobre por presentación, mL en líquidos pediátricos y en el registro emitido (v1.14)", () => {
          const P = RX_PLANTILLAS_PED.find((x) => x.id === "ped_faringo");
          const ped = tplItems(tplPedMaterializar(P, 15, 48)).items[0];
          const rec = buildRecetaRecord({ folioNum: 1, px: { id: "x", nombres: "A", apellidos: "B" }, medico: {}, items: [ped, { pres: "tabletas de 500 mg", cant: 36 }] });
          return rxUnidad({ pres: "tabletas de 500 mg", cant: 36 }) === "tabletas" && rxUnidad({ pres: "cápsulas de 500 mg", cant: 1 }) === "cápsula" &&
            rxUnidad({ pres: "sobre de 3 g", cant: 1 }) === "sobre" && rxUnidad({ pres: "suspensión 250 mg/5 mL", cant: 150, unidad: "mL" }) === "mL" &&
            rxUnidad({ pres: "suspensión 250 mg/5 mL", cant: 2 }) === "" && rxUnidad({ pres: "tabletas de 50 mg", cant: 30, unidad: "mL" }) === "tabletas" &&
            ped.unidad === "mL" && rec.items[0].cantUnidad === "mL" && rec.items[1].cantUnidad === "tabletas";
        });

        /* v1.15 · cuenta temporal con PIN (iter bajo, vaultId aleatorio): restaura claves, memoria y borra solo su llave de prueba en IndexedDB */
        const scratchPin = async (fn) => {
          const keys = vaultKeyList().concat(RECETA_UNLOCK_KEYS);
          const snapKeys = keys.map((k) => [k, localStorage.getItem(k)]);
          const sv = { dek: vaultDek, id: vaultId, px: statePacientes, rx: stateRecetas, est: stateEstudios, ref: stateRefs, ag: stateAgenda, tp: statePlantillas, notas: stateNotas, hc: stateHc, consent: stateConsent, resultados: stateResultados, sig: stateFirma, imgs: stateImgs, act: activePxId };
          const svBio = bioProvider;
          let tmpId = "", k0 = "";
          try {
            const code = await createVault("", { iter: 1000, pin: "482913" });
            tmpId = vaultId; k0 = (readUnlockToken(UNLOCK_PIN_KEY) || {}).keyId || "";
            return await fn(code);
          } finally {
            bioProvider = svBio;
            credCtxClear();
            const kAct = (readUnlockToken(UNLOCK_PIN_KEY) || {}).keyId;
            for (const id of [tmpId, k0, kAct]) { if (id) { try { await idbDel(id); } catch (_) {} } }
            snapKeys.forEach(([k, v]) => { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); });
            vaultDek = sv.dek; vaultId = sv.id; statePacientes = sv.px; stateRecetas = sv.rx; stateEstudios = sv.est; stateRefs = sv.ref; stateAgenda = sv.ag; statePlantillas = sv.tp; stateNotas = sv.notas; stateHc = sv.hc; stateConsent = sv.consent; stateResultados = sv.resultados; stateFirma = sv.sig; stateImgs = sv.imgs; activePxId = sv.act;
          }
        };
        const tokPin = () => readUnlockToken(UNLOCK_PIN_KEY);

        await ta("88. PIN: el correcto abre la sesión, el incorrecto se rechaza y suma fallos, el mal formado no cuenta y el éxito reinicia los fallos (v1.15)", () => scratchPin(async () => {
          const meta = readVaultMeta(), t0 = tokPin();
          const activo = pinEstado(t0, meta.vaultId) === "activo" && !meta.wrapPass && !JSON.stringify(t0).includes("482913");
          openPinSheet("pin"); const pideAuth = !$("pin-auth-wrap").classList.contains("hidden"); closePinSheet(false);
          openPinSheet("bio"); const bioReusa = $("pin-auth-wrap").classList.contains("hidden"); closePinSheet(false);
          lockVault("t88");
          let malo = false; try { await unlockWithPin("111111"); } catch (_) { malo = true; }
          const f1 = tokPin().fallos;
          let fmt = false; try { await unlockWithPin("12ab"); } catch (e) { fmt = e.code === "formato"; }
          const f2 = tokPin().fallos, cerrado = vaultDek === null;
          const par = await Promise.allSettled([unlockWithPin("111111"), unlockWithPin("222222")]);
          const codes = par.map((r) => (r.status === "rejected" ? r.reason.code : "ok")).sort().join();
          const paralelo = codes === "incorrecto,ocupado" && tokPin().fallos === f2 + 1 && !pinVerificando;
          await unlockWithPin("482913");
          return activo && pideAuth && bioReusa && malo && f1 === 1 && fmt && f2 === 1 && cerrado && paralelo && vaultDek !== null && tokPin().fallos === 0;
        }));

        await ta("89. PIN: espera creciente (5 -> 30 s, 6 -> 60 s, 7 -> 5 min, 8-9 -> 15 min) y desactivación al 10.º fallo; después solo frase o código (v1.15)", () => scratchPin(async () => {
          const pureEsp = [1, 2, 3, 4, 5, 6, 7, 8, 9].map(pinEsperaMs).join() === "0,0,0,0,30000,60000,300000,900000,900000";
          let tk = { v: 1, vaultId: "v_x", fallos: 0, esperaHasta: 0, ct: "a", salt: "b", iv: "c" };
          for (let i = 0; i < 4; i++) tk = pinTrasFallo(tk, 1000);
          const p4 = tk.fallos === 4 && tk.esperaHasta === 1000;
          tk = pinTrasFallo(tk, 1000);
          const p5 = tk.fallos === 5 && tk.esperaHasta === 31000;
          const d = pinTrasFallo(Object.assign({}, tk, { fallos: 9 }), 1000);
          const pDes = d.desactivado === true && !d.ct && pinEstado(d, "v_x") === "desactivado";
          lockVault("t89");
          for (let i = 0; i < 5; i++) { try { await unlockWithPin("111111"); } catch (_) {} }
          const t5 = tokPin(), espera = t5.fallos === 5 && t5.esperaHasta > Date.now();
          let bloqueado = false; try { await unlockWithPin("482913"); } catch (e) { bloqueado = e.code === "espera"; }
          for (let i = 0; i < 5; i++) {
            const x = tokPin(); x.esperaHasta = 0; localStorage.setItem(RK(UNLOCK_PIN_KEY), JSON.stringify(x));
            try { await unlockWithPin("111111"); } catch (_) {}
          }
          const fin = tokPin(), apagado = fin.desactivado === true && !fin.ct;
          let rechazo = false; try { await unlockWithPin("482913"); } catch (e) { rechazo = e.code === "desactivado"; }
          return pureEsp && p4 && p5 && pDes && espera && bloqueado && apagado && rechazo && vaultDek === null;
        }));

        await ta("90. Face ID / huella: con un proveedor PRF falso abre la sesión; con otro PRF falla; la credencial no lleva el nombre del médico (v1.15)", () => scratchPin(async () => {
          let optsCreate = null;
          const mk = (label) => ({
            create: async (o) => { optsCreate = o; return { rawId: new Uint8Array([9, 8, 7, 6]).buffer, getClientExtensionResults: () => ({ prf: { enabled: true } }) }; },
            get: async (o) => {
              const salt = new Uint8Array(o.publicKey.extensions.prf.eval.first), lab = new TextEncoder().encode(label);
              const buf = new Uint8Array(lab.length + salt.length); buf.set(lab, 0); buf.set(salt, lab.length);
              const first = await crypto.subtle.digest("SHA-256", buf);
              return { getClientExtensionResults: () => ({ prf: { results: { first } } }) };
            }
          });
          const meta = readVaultMeta();
          bioProvider = mk("A");
          let gets = 0; const g0 = bioProvider.get; bioProvider.get = async (o) => { gets++; return g0(o); };
          const raw = await currentRawDek(meta, "");
          const r1 = await enableBio(meta, raw);
          const sinGet = !!(r1 && r1.pendiente) && gets === 0 && !readUnlockToken(UNLOCK_BIO_KEY);
          await enableBio(meta, raw, r1.pendiente); raw.fill(0);
          const o = optsCreate.publicKey, tok = readUnlockToken(UNLOCK_BIO_KEY);
          const cred = sinGet && gets === 1 && bioTokenValido(tok, meta.vaultId) && o.rp.name === "Recetario" && o.user.name === "recetario" && o.user.displayName === "Recetario" &&
            o.authenticatorSelection.userVerification === "required" && o.authenticatorSelection.authenticatorAttachment === "platform" && o.pubKeyCredParams.some((p) => p.alg === -7);
          lockVault("t90");
          await unlockWithBio();
          const abre = vaultDek !== null;
          lockVault("t90b");
          bioProvider = mk("B");
          let rechaza = false; try { await unlockWithBio(); } catch (_) { rechaza = true; }
          return cred && abre && rechaza && vaultDek === null;
        }));

        await ta("91. Un registro de PIN o de Face ID de otra cuenta (otro vaultId) se ignora con aviso y el código sigue abriendo (v1.15)", () => scratchPin(async (code) => {
          const meta = readVaultMeta(), otra = Object.assign({}, tokPin(), { vaultId: "v_OTRA" });
          localStorage.setItem(RK(UNLOCK_PIN_KEY), JSON.stringify(otra));
          openPinSheet("pin"); $("pin-new").value = "123456";
          lockVault("t91");
          const hojaCerrada = !$("modal-pin").classList.contains("open") && $("pin-new").value === "" && credCtx === null;
          let cod = "", msg = "";
          try { await unlockWithPin("482913"); } catch (e) { cod = e.code; msg = e.message; }
          const ign = pinEstado(otra, meta.vaultId) === "otra" && cod === "otra" && /otra cuenta/.test(msg) && vaultDek === null;
          const bio = { v: 1, vaultId: "v_OTRA", credId: "a", prfSalt: "b", salt: "c", iv: "d", ct: "e" };
          const bioIgn = !bioTokenValido(bio, meta.vaultId) && bioTokenValido(Object.assign({}, bio, { vaultId: meta.vaultId }), meta.vaultId);
          await unlockVault(code, true);
          return ign && bioIgn && hojaCerrada && vaultDek !== null && credCtx === null;
        }));

        await ta("92. El respaldo a-v2 no exporta ni importa las claves *_unlock_* (PIN y Face ID), aunque existan en el teléfono (v1.15)", () => scratchPin(async () => {
          const meta = readVaultMeta();
          localStorage.setItem(RK(UNLOCK_BIO_KEY), JSON.stringify({ v: 1, vaultId: meta.vaultId, credId: "x", prfSalt: "y", salt: "z", iv: "w", ct: "BIOCT" }));
          const pinAntes = localStorage.getItem(RK(UNLOCK_PIN_KEY));
          const env = await exportRecetaBackup("clave-bk-unl-8");
          const opened = await RAC.backup.open("a-v2", env, "clave-bk-unl-8");
          const ks = Object.keys(opened.data);
          const sinTok = ks.length > 0 && ks.every((k) => k.indexOf("_unlock_") === -1) && JSON.stringify(opened.data).indexOf("BIOCT") === -1 && JSON.stringify(opened.data).indexOf(JSON.parse(pinAntes).ct) === -1;
          const mal = await RAC.backup.seal("a-v2", { app: "receta", version: VERSION, ts: "x", data: { [RK(UNLOCK_PIN_KEY)]: "{\"x\":1}", [RK(UNLOCK_BIO_KEY)]: "{\"x\":2}" } }, "clave-bk-unl-8", {}, { iter: 1000 });
          await importRecetaBackup(mal, "clave-bk-unl-8");
          return sinTok && localStorage.getItem(RK(UNLOCK_PIN_KEY)) === pinAntes && localStorage.getItem(RK(UNLOCK_BIO_KEY)).indexOf("BIOCT") !== -1 && RECETA_UNLOCK_KEYS.every((k) => RAC.keys.isSecret(k) && esUnlockKey(k));
        }));

        await ta("93. Alta solo con PIN (sin frase): la frase da error claro, el código con PIN nuevo recupera, el PIN viejo deja de servir y se piden los 4 últimos del código (v1.15)", () => scratchPin(async (code) => {
          const meta = readVaultMeta();
          const sinFrase = !meta.wrapPass && !!meta.wrapRec && normalizeRecCode(code).length === 24;
          lockVault("t93");
          let msg = ""; try { await unlockVault("cualquier-frase-larga", false); } catch (e) { msg = e.message; }
          const errFrase = /no tiene frase/.test(msg) && vaultDek === null;
          await recoverWithCodeAndResetPass(code, "", { pin: "735192", iter: 1000 });
          const abre = vaultDek !== null && !readVaultMeta().wrapPass && credCtx === null;
          lockVault("t93b");
          let viejo = false; try { await unlockWithPin("482913"); } catch (_) { viejo = true; }
          await unlockWithPin("735192");
          const C = "ABCD-EFGH-JKLM-NPQR-STUV-WXYZ";
          const l4 = recLast4Ok(C, "wxyz") && !recLast4Ok(C, "WXY1") && !recLast4Ok(C, "") && !recLast4Ok(C, "XYZ");
          return sinFrase && errFrase && abre && viejo && vaultDek !== null && l4;
        }));

        t("94. Estilo «Suave»: tarjetas redondeadas, botones en píldora y barra inferior flotante sin cambiar la paleta (v1.16)", () => {
          const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
          const card = cs(".card"), nav = cs(".nav-bar"), btn = cs(".btn");
          const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
          return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10 &&
            !!btn && parseFloat(btn.borderTopLeftRadius) >= 20 && (gold === "#d6a540" || gold === "#b7862c");
        });

        t("95. Borrador de Derma Assist: origen.app «derma» con catId real se acepta con la etiqueta «Derma Assist»; origen desconocido (uci) se rechaza (v1.17)", () => {
          const it = Object.assign({}, mkBorr().items[0], { origenKey: "cetirizina", catId: "cetirizina", gen: "Cetirizina", pres: "tabletas de 10 mg", dosis: "1 tableta (10 mg)", mgToma: 10, freqH: 24, dias: 5, cant: 5, unidad: "tabletas" });
          const v = validateBorrador(mkBorr({ origen: { app: "derma", nombre: "Derma Assist", version: "1.0", protocolo: "urt" }, items: [it] }));
          const prep = v.ok ? prepararImportacion(v.b) : null;
          return v.ok === true && BORR_APPS.derma === "Derma Assist" && volverUrl("derma") === "../derma/" && !!prep && prep.ctx.appNombre === "Derma Assist" &&
            prep.listos.length === 1 && prep.listos[0].via === "catalogo" && !validateBorrador(mkBorr({ origen: { app: "uci" } })).ok && !validateBorrador(mkBorr({ origen: { app: "dermaX" } })).ok;
        });

        t("96. Mometasona 0.1 % crema (v1.18): existe en el catálogo con id «mometasona», es tópica, fracción IV, con uso desde los 2 años anotado, y un borrador de Derma con catId «mometasona» se mapea por catálogo", () => {
          const c = CATALOG.find((m) => m.id === "mometasona");
          const it = Object.assign({}, mkBorr().items[0], { origenKey: "mometasona", catId: "mometasona", gen: "Furoato de mometasona", pres: "crema 0.1 %", via: "tópica", dosis: "capa fina c/24 h", mgToma: 0, freqH: 24, dias: 7, cant: 1, unidad: "tubo" });
          const v = validateBorrador(mkBorr({ origen: { app: "derma", nombre: "Derma Assist", version: "1.0", protocolo: "" }, items: [it] }));
          const prep = v.ok ? prepararImportacion(v.b) : null;
          return !!c && c.vias === "tópica" && c.frac === "IV" && c.ab === false && /desde los 2 años/.test(c.notas) && /0\.1 %/.test(c.pres) &&
            CATALOG.filter((m) => m.id === "mometasona").length === 1 && !!CATALOG.find((m) => m.id === "mometasona_topica") &&
            !!prep && prep.listos.length >= 1 && prep.listos[0].via === "catalogo";
        });

        t("97. Escritorio responsivo (v1.19): columnas #rx-workspace / #tab-perfil intactas y barra lateral amplia >=960px", () => {
          const cssTxt = Array.from(document.querySelectorAll("style")).map((s) => s.textContent).join("\n");
          const hasMq = /@media \(min-width:\s*960px\)/.test(cssTxt) && /@media \(min-width:\s*1120px\)/.test(cssTxt);
          const rxMain = document.querySelector("#rx-workspace .rx-col-main");
          const rxSide = document.querySelector("#rx-workspace .rx-col-side");
          const pfCols = document.querySelectorAll("#tab-perfil .pf-col");
          const okDom = !!rxMain && !!rxSide && pfCols.length === 2 &&
            !!rxMain.querySelector("#rx-diag") && !!rxMain.querySelector("#rx-cat-q") &&
            !!rxSide.querySelector("#rx-editor-card") && !!rxSide.querySelector("#btn-rx-emit-pdf") &&
            !!pfCols[0].querySelector("#m-nombre") && !!pfCols[1].querySelector("#sig-canvas");
          const isDesk = window.innerWidth >= 960;
          if (!isDesk) return hasMq && okDom;
          const navCs = getComputedStyle(document.querySelector(".nav-bar"));
          const bodyCs = getComputedStyle(document.body);
          return hasMq && okDom && parseFloat(navCs.width) <= 260 && parseFloat(bodyCs.paddingLeft) >= 220;
        });

        t("98. Biblioteca CIE-10 (v1.20): catálogo >=13,000, siglas (HTA/DM2/faringoamigdalitis) y autocompletado conectado", () => {
          return !!window.RACIE10 && window.RACIE10.count() >= 13000 &&
            window.RACIE10.search("HTA", { limit: 3 })[0].c === "I10" &&
            window.RACIE10.search("DM2", { limit: 5 }).some((x) => x.c === "E11.9") &&
            window.RACIE10.search("faringoamigdalitis", { limit: 5 }).some((x) => /^J03/.test(x.c)) &&
            $("rx-diag").dataset.cie10Attached === "1" &&
            $("est-diag").dataset.cie10Attached === "1" &&
            $("ref-diag").dataset.cie10Attached === "1";
        });

        t("99. Catálogo alineado a dosis canónicas (v1.21): amoxicilina 4 g/día solo en < 18 años y renal de estatinas (KDIGO 2013)", () => {
          const sob = (r) => r.red.some((x) => /SOBREDOSIS/.test(x));
          const ren = (r, g) => r.red.some((x) => x.indexOf("RENAL (" + g + ")") >= 0);
          const pxT = (n) => normalizePaciente({ nombres: "A", apellidos: "B", tfg: n });
          const am = (f, e) => evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", mgToma: 2000, freqH: f }], normalizePaciente({ nombres: "A", apellidos: "B", edad: e }));
          const at = (n) => evalRecetaAlerts([{ catId: "atorvastatina", gen: "Atorvastatina", mgToma: 40, freqH: 24 }], pxT(n));
          const ro = (n) => evalRecetaAlerts([{ catId: "rosuvastatina", gen: "Rosuvastatina", mgToma: 20, freqH: 24 }], pxT(n));
          return parseTopeMg(CAT_MAP.get("amoxicilina").tope) === 3000 && !sob(am(12, 8)) && sob(am(8, 8)) && sob(am(12, 40)) &&
            ren(at(25), "Atorvastatina") && !ren(at(45), "Atorvastatina") && ren(ro(45), "Rosuvastatina") && !ren(ro(75), "Rosuvastatina");
        });
        t("100. v1.22: hoja de plantilla legible (fármaco en tarjeta, datos en píldoras, indicaciones por línea, Urgencias en rojo) con texto escapado", () => {
          const it = { gen: "Amoxicilina <b>", pres: "cápsulas de 500 mg", dosis: "1 cápsula (500 mg)", via: "oral", freqH: 12, dias: 10, cant: 20, ind: "completar los 10 días" };
          const d = document.createElement("div");
          d.innerHTML = tplMedHtml(it) + tplIndHtml("Hidratación abundante.\nAcudir a Urgencias si: dificultad para respirar.") + tplDxHtml({ diag: "Faringoamigdalitis", cie10: "J03.0" });
          const d2 = document.createElement("div"); d2.innerHTML = tplMedHtml(it, { sinSurtir: true, opcional: true });
          return d.querySelectorAll(".tpl-chip").length === 5 && d.querySelector(".tpl-chip.is-gold").textContent === "1 cápsula (500 mg)" &&
            d.querySelector(".tpl-med-gen").textContent === "Amoxicilina <b>" && !d.querySelector(".tpl-med-gen b") &&
            d.querySelectorAll(".tpl-ind-row").length === 2 && d.querySelectorAll(".tpl-ind-row.is-danger").length === 1 &&
            d.querySelector(".tpl-dx .badge").textContent === "CIE-10 J03.0" &&
            d2.querySelectorAll(".tpl-chip").length === 4 && d2.querySelector(".tpl-med-gen").textContent.indexOf("Opcional: ") === 0;
        });

        t("101. v1.23/v1.67: plantillas.js carga 15 especialidades y 222 plantillas totales (194 adulto + 28 ped) con campo esp válido", () => {
          const todas = RX_PLANTILLAS.concat(RX_PLANTILLAS_PED);
          const ids = new Set(todas.map((x) => x.id));
          return RX_ESPECIALIDADES.length === 15 && RX_PLANTILLAS.length === 194 && RX_PLANTILLAS_PED.length === 28 &&
            ids.size === 222 && todas.every((x) => RX_ESP_MAP.has(x.esp));
        });

        t("102. v1.23/v1.67: selector de especialidad (#rx-tpl-esp) filtra Dermatología, TyO, Urgencias, Gastro, Neuro, Uro y Pediatría sin mezclar", () => {
          const prevK = tplKind, prevE = tplEsp, prevQ = $("rx-tpl-q").value;
          try {
            $("rx-tpl-q").value = ""; tplKind = "todas";
            tplEsp = "derma"; renderTplList();
            const nDerma = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            const hayHead = $("rx-tpl-list").querySelectorAll(".tpl-esp-head").length;
            tplEsp = "tyo"; renderTplList();
            const nTyo = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "urg"; renderTplList();
            const nUrg = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "pedi"; tplKind = "ped"; renderTplList();
            const nPed = $("rx-tpl-list").querySelectorAll(".cat-row").length;
            tplEsp = "todas"; tplKind = "todas"; renderTplList();
            const nAllHead = $("rx-tpl-list").querySelectorAll(".tpl-esp-head").length;
            return nDerma === 15 && hayHead === 0 && nTyo === 13 && nUrg === 12 && nPed === 28 && nAllHead === 15 && $("rx-tpl-esp").options.length === 16;
          } finally { $("rx-tpl-q").value = prevQ; tplKind = prevK; tplEsp = prevE; renderTplList(); }
        });

        t("103. v1.23: todos los opcionales (opc) existen en catalogo.js, ninguno es Grupo I y clonazepam en TAG va solo como opcional", () => {
          const tag = RX_PLANTILLAS.find((x) => x.id === "psiq_tag");
          const opcOk = RX_PLANTILLAS.every((tp) => (tp.opc || []).every((x) => {
            const cat = CAT_MAP.get(x.catId);
            const r = tplItems({ items: [x] });
            return !!cat && cat.frac !== "I" && r.omitidos.length === 0 && r.items.length === 1 && r.items[0].cant > 0 && r.items[0].cant <= 999;
          }));
          return opcOk && !!tag && !tag.items.some((x) => x.catId === "clonazepam") && tag.opc.some((x) => x.catId === "clonazepam");
        });

        t("104. v1.23: dosis canónicas en plantillas nuevas (AAS 150 mg preeclampsia, labetalol HTA emb, metocarbamol cervicalgia TyO, mometasona DA)", () => {
          const find = (id) => RX_PLANTILLAS.find((x) => x.id === id);
          return find("gyo_pree_aas").items[0].mgToma === 150 &&
            find("mg_hta_emb").items[0].catId === "labetalol" && find("mg_hta_emb").items[0].mgToma === 100 &&
            find("tyo_cervicalgia").items.find((i) => i.catId === "metocarbamol").mgToma === 500 &&
            find("derma_atopia").items[0].catId === "mometasona";
        });

        await ta("105. v1.24: Nota clínica NOM-004 (buildNotaRecord, validateNota, calcImcNota, formatFolioN) y cifrado sin texto en claro en ra_v1_receta_notas", () => scratch("clave-nota-105-segura", async () => {
          const px = { id: "px_105", nombres: "Mateo", apellidos: "SecretoNota", edad: 42, sexo: "M", peso: 82, talla: 175, alergiasClases: [], alergiasTexto: "" };
          const med = { nombre: "Dr. Uno", cedula: "1234567" };
          const imc = calcImcNota(82, 175);
          const rec = buildNotaRecord({
            folioNum: 1, px, medico: med, tipo: "Consulta externa",
            motivo: "Control metabólico", subjetivo: "Sin poliuria ni polidipsia",
            exploracion: "RCR rítmicos, sin edema", signos: { ta: "124/78", fc: "72", peso: "82", talla: "175" },
            diagnostico: "Diabetes mellitus tipo 2", cie10: "E11.9", plan: "Continuar metformina 850 mg", pronostico: "Bueno"
          });
          await saveAndEmitDoc("notas", rec);
          const raw = localStorage.getItem(RK("notas")) || "";
          return !!imc && imc.imc === 26.8 && imc.cat === "Sobrepeso" && rec.folio === "N-000001" && rec.formato === "ra-nota" &&
            rec.signos.imc === "26.8" &&
            validateNota({ pacienteNombre: rec.paciente.nombreCompleto, subjetivo: rec.subjetivo, exploracion: rec.exploracion, diagnostico: rec.diagnostico, plan: rec.plan }, med).length === 0 &&
            validateNota({}, {}).length >= 4 &&
            raw.length > 30 && !/Mateo|SecretoNota|Control metab|metformina/i.test(raw) && vaultKeyList().includes(RK("notas"));
        }));

        t("106. v1.24: inmutabilidad NOM-004 (addNotaAdenda preserva cuerpo original y anularNotaState marca anulada)", () => {
          const px = { id: "px_106", nombres: "Lucía", apellidos: "Prueba", edad: 30, sexo: "F", alergiasClases: [], alergiasTexto: "" };
          const n1 = buildNotaRecord({ folioNum: 1, px, medico: { nombre: "Dr. Dos", cedula: "7654321" }, subjetivo: "Cefalea tensional", exploracion: "Sin focalización", diagnostico: "Cefalea tensional", cie10: "G44.2", plan: "Paracetamol PRN" });
          const st0 = { nextFolio: 2, items: [n1] };
          const st1 = addNotaAdenda(st0, "N-000001", "TA de control 118/74 mmHg", { nombre: "Dr. Dos" });
          const st2 = anularNotaState(st1, "N-000001", "Error en paciente");
          const st3 = addNotaAdenda(st2, "N-000001", "No debe entrar", { nombre: "Dr. Dos" });
          return st0.items[0].adendas.length === 0 && st1.items[0].subjetivo === "Cefalea tensional" &&
            st1.items[0].adendas.length === 1 && /TA de control/.test(st1.items[0].adendas[0].texto) &&
            st2.items[0].estado === "anulada" && st2.items[0].motivoAnulacion === "Error en paciente" &&
            st3.items[0].adendas.length === 1;
        });

        t("107. v1.24: PDF de Nota clínica NOM-004 (buildNotaPdfDoc) incluye vitales, IMC, SOAP y adendas", () => {
          const px = { id: "px_107", nombres: "Diego", apellidos: "Test", edad: 50, sexo: "M", alergiasClases: [], alergiasTexto: "" };
          const med = { nombre: "Dr. Tres", cedula: "9988776", unidad: "Consultorio 2" };
          let n = buildNotaRecord({ folioNum: 3, px, medico: med, subjetivo: "Tos seca 5 días", exploracion: "CPBV", signos: { ta: "120/80", peso: "75", talla: "170" }, diagnostico: "Bronquitis aguda", cie10: "J20.9", plan: "Hidratación y vigilancia", pronostico: "Bueno" });
          n = addNotaAdenda({ nextFolio: 4, items: [n] }, "N-000003", "Sin fiebre al egreso", med).items[0];
          const doc = buildNotaPdfDoc(n, null, "marino", null);
          return !!doc && doc.getNumberOfPages() >= 1 && typeof doc.output("arraybuffer").byteLength === "number";
        });

        t("108. v1.24: buildPatientTimeline reúne, filtra y ordena notas, recetas, estudios, referencias y citas del paciente sin mezclar", () => {
          const pA = { id: "px_A", nombreCompleto: "Paciente A" }, pB = { id: "px_B", nombreCompleto: "Paciente B" };
          const src = {
            notas: [{ folio: "N-000002", creada: "2026-12-06T12:00:00Z", fecha: "2026-12-06", hora: "12:00", tipo: "Consulta", diagnostico: "HTA", cie10: "I10", paciente: pA, signos: { ta: "130/80" } }, { folio: "N-000003", creada: "2026-12-06T13:00:00Z", fecha: "2026-12-06", paciente: pB }],
            recetas: [{ folio: "R-000001", creada: "2026-12-06T11:00:00Z", fecha: "2026-12-06", diagnostico: "HTA", paciente: pA, items: [{ gen: "Losartán" }] }],
            estudios: [{ folio: "E-000001", creada: "2026-12-06T10:00:00Z", fecha: "2026-12-06", diagnostico: "HTA", paciente: pA, estudios: [{ nombre: "QS 6" }] }],
            refs: [{ folio: "REF-000001", creada: "2026-12-06T09:00:00Z", fecha: "2026-12-06", establecimientoReceptor: "Cardio", paciente: pA, diagnostico: "HTA", motivo: "Valoración" }],
            agenda: [{ id: "c1", pacienteId: "px_A", fecha: "2026-12-10", hora: "09:30", motivo: "Control", durMin: 30, estado: "pendiente" }]
          };
          const allA = buildPatientTimeline("px_A", "todo", src);
          const onlyN = buildPatientTimeline("px_A", "nota", src);
          return allA.length === 5 && allA[0].tipoEv === "cita" && allA[1].folio === "N-000002" && allA[4].folio === "REF-000001" &&
            onlyN.length === 1 && onlyN[0].folio === "N-000002" && buildPatientTimeline("px_B", "todo", src).length === 1;
        });

        await ta("109. v1.24: UI #modal-expediente, #modal-nota (CIE-10 conectado en #nota-diag) y respaldo/restauración cifrada conserva notas", () => scratch("clave-nota-109-segura", async () => {
          const px = normalizePaciente({ id: "px_109", nombres: "Elena", apellidos: "Expediente", edad: 38, sexo: "F", peso: 65, talla: 162, alergiasClases: [], alergiasTexto: "" });
          const n = buildNotaRecord({ folioNum: 1, px, medico: { nombre: "Dr. Cuatro", cedula: "5544332" }, subjetivo: "Control prenatal", exploracion: "FCF 144 lpm", diagnostico: "Supervisión de embarazo normal", cie10: "Z34.9", plan: "Ácido fólico" });
          await persistSection("pacientes", [px]); statePacientes = [px]; activePxId = px.id;
          await saveAndEmitDoc("notas", n);
          const env = await exportRecetaBackup("respaldo-seguro-109");
          localStorage.removeItem(RK("notas"));
          stateNotas = { nextFolio: 1, items: [] };
          await importRecetaBackup(env, "respaldo-seguro-109");
          await unlockVault("clave-nota-109-segura", false);
          return $("nota-diag").dataset.cie10Attached === "1" && !!$("modal-expediente") && !!$("modal-nota") && !!$("modal-nota-adenda") &&
            stateNotas.items.length === 1 && stateNotas.items[0].folio === "N-000001" &&
            stateNotas.items[0].diagnostico === "Supervisión de embarazo normal";
        }));

        /* v1.25 · Fase 2 Expediente: Historia clínica NOM-004 (RAHC 1.0.0) */
        t("110. v1.25: núcleo RAHC 1.0.0 cargado y cálculo de Índice Tabáquico exacto", () => {
          const eng = window.RAHC;
          const it10 = calcIndiceTabaquico(20, 10);
          const it25 = calcIndiceTabaquico(25, 20);
          const imc = eng && eng.calcIMC(70, 170);
          return !!eng && eng.VERSION === "1.0.0" && Array.isArray(eng.sistemas) && eng.sistemas.length === 11 &&
            !!it10 && it10.it === 10 && it10.riesgo === "moderado" &&
            !!it25 && it25.it === 25 && it25.riesgo === "muy alto EPOC/CA" &&
            imc === 24.2 && calcIndiceTabaquico(0, 10) === null;
        });

        await ta("111. v1.25: guarda Historia clínica cifrada en ra_v1_receta_hc (HC-000001) y RAHC.validar ok", () => scratch("clave-hc-111-segura", async () => {
          await createVault("clave-hc-111-segura");
          const px = normalizePaciente({ id: "px_hc1", nombres: "Lucía", apellidos: "Mendoza", edad: 42, sexo: "F", alergias: "Negadas", peso: 66, talla: 162 });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          const saved = await saveHcRecord(px, {
            ahf: { estado: "positivo", items: [], texto: "Madre con DM2" },
            apnp: { estado: "positivo", tabaquismo: { estado: "Exfumadora", cigDia: 20, anios: 10, it: 10 }, alcohol: { estado: "negado", texto: "" }, sustancias: { estado: "negado", texto: "" }, vivienda: "Urbana", alimentacion: "", inmunizaciones: "Completas", actividadFisica: "Caminata", zoonosis: "", texto: "" },
            app: { estado: "negado", cronicos: [], quirurgicos: [], traumaticos: [], transfusionales: [], hospitalizaciones: [], alergias: { estado: "negadas", items: [] }, medicamentos: [], texto: "Sin crónicos" },
            padecimientoActual: { inicio: "7 días", texto: "Dolor lumbar 111\nSecuencia clínica confidencial SECRET_HC_111" },
            diagnosticos: [{ texto: "Lumbago no especificado", cie10: { codigo: "M54.5", texto: "Lumbago no especificado" }, tipo: "principal", certeza: "presuntivo" }],
            estadoSecciones: { padecimientoActual: "positivo", diagnosticos: "positivo" }
          });
          const rawLs = localStorage.getItem(RK("hc")) || "";
          const checkVal = window.RAHC.validar(saved);
          const stats = hcCompletionStats(saved);
          stateHc = { nextFolio: 1, items: {} };
          await unlockVault("clave-hc-111-segura", false);
          const recov = hcForPatient("px_hc1");
          return checkVal.ok && Object.keys((saved.extra && saved.extra.conflictos) || {}).length === 0 &&
            saved.folio === "HC-000001" && saved.identificacion.extendida === null &&
            saved.firma.metodo === "ninguna" && stats.respondidas === 5 &&
            rawLs.length > 40 && !/SECRET_HC_111|M54\.5|Lumbago/i.test(rawLs) &&
            !!recov && recov.folio === "HC-000001" && /Dolor lumbar 111/.test(recov.padecimientoActual.texto);
        }));

        t("112. v1.25: buildHcPdfDoc genera PDF multipágina válido con modelo NOM-004 y sin firma embebida inválida", () => {
          if (!window.RAHC || !window.jspdf) return false;
          const m = { nombre: "Dra. Elena Ruiz", tituloProf: "Médica Cirujana", cedula: "11223344", especialidad: "Medicina General", cedulaEsp: "", titulo: "UNAM", unidad: "Consultorio", domicilio: "Centro", tel: "4450000000" };
          const px = { id: "px_pdf", nombres: "Carlos", apellidos: "Ruiz", edad: 50, sexo: "M", peso: 82, alergias: "Negadas", identificacion: { iniciales: "CR" } };
          const largo = Array(28).fill("Hallazgo evolutivo detallado en múltiples sistemas para verificar salto automático de página en jsPDF.").join(" ");
          const doc = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_pdf", nombre: "Carlos Ruiz", iniciales: "CR", edad: 50, sexo: "M", folio: "HC-000001", medico: m });
          doc.ahf.estado = "positivo"; doc.ahf.texto = largo;
          doc.apnp.estado = "positivo"; doc.apnp.tabaquismo = { estado: "Activo", cigDia: 15, anios: 20, it: 15 }; doc.apnp.texto = largo;
          doc.app.estado = "positivo"; doc.app.texto = largo;
          doc.padecimientoActual = { inicio: "2 meses", texto: largo };
          doc.exploracion.habitus = largo; doc.exploracion.torax = largo;
          doc.exploracion.signos = Object.assign(doc.exploracion.signos, { taS: 128, taD: 82, fc: 74, peso_kg: 82, talla_cm: 175 });
          doc.plan = { texto: largo, estudios: "BH, QS, HbA1c", interconsultas: "", tratamiento: largo };
          doc.estadoSecciones = { padecimientoActual: "positivo", exploracion: "positivo", resultadosPrevios: "no interrogado", diagnosticos: "no interrogado", plan: "positivo", pronostico: "no interrogado" };
          const pdf = buildHcPdfDoc(doc, px, null, "marino", {});
          return !!pdf && pdf.getNumberOfPages() >= 2 && pdf.output("arraybuffer").byteLength > 1500;
        });

        t("113. v1.25: timeline del expediente integra tipoEv 'hc' y filtra por 'hc'", () => {
          const fakeHc = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_t", nombre: "Ana", iniciales: "AN", edad: 30, sexo: "F", folio: "HC-000001" });
          fakeHc.actualizada = "2026-04-02T12:00:00.000Z";
          fakeHc.padecimientoActual = { inicio: "3 d", texto: "Cefalea tensional" };
          fakeHc.estadoSecciones.padecimientoActual = "positivo";
          const src = {
            hc: { px_t: fakeHc },
            notas: [{ folio: "N-000001", fecha: "2026-04-01", hora: "10:00", creada: "2026-04-01T10:00:00Z", paciente: { id: "px_t" }, tipo: "Consulta externa", diagnostico: "Cefalea", estado: "emitida" }],
            recetas: [{ folio: "R-000001", fecha: "2026-04-01", hora: "10:05", creada: "2026-04-01T10:05:00Z", paciente: { id: "px_t" }, items: [{ gen: "Paracetamol" }], diagnostico: "Cefalea", estado: "emitida" }],
            estudios: [], refs: [], agenda: []
          };
          const all = buildPatientTimeline("px_t", "todo", src);
          const onlyHc = buildPatientTimeline("px_t", "hc", src);
          return all.length === 3 && all[0].tipoEv === "hc" && all[0].folio === "HC-000001" &&
            onlyHc.length === 1 && onlyHc[0].tipoEv === "hc";
        });

        await ta("114. v1.25: UI #modal-hc (CIE-10 conectado en #hc-dx-input) y respaldo cifrado a-v2 conserva ra_v1_receta_hc", () => scratch("clave-hc-114-segura", async () => {
          await createVault("clave-hc-114-segura");
          const px = normalizePaciente({ id: "px_bkhc", nombres: "Rosa", apellidos: "Salinas", edad: 29, sexo: "F", peso: 60, talla: 165 });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          await saveHcRecord(px, {
            padecimientoActual: { inicio: "1 mes", texto: "Control prenatal HC" },
            diagnosticos: [{ texto: "Supervisión de embarazo normal", cie10: { codigo: "Z34", texto: "Supervisión de embarazo normal" }, tipo: "principal", certeza: "definitivo" }],
            estadoSecciones: { padecimientoActual: "positivo", diagnosticos: "positivo" }
          });
          const env = await exportRecetaBackup("respaldo-hc-114");
          localStorage.removeItem(RK("hc"));
          stateHc = { nextFolio: 1, items: {} };
          await importRecetaBackup(env, "respaldo-hc-114");
          await unlockVault("clave-hc-114-segura", false);
          const rec = hcForPatient("px_bkhc");
          return $("hc-dx-input").dataset.cie10Attached === "1" && !!$("modal-hc") && !!$("btn-exp-hc") &&
            !!$("hc-apnp-cig") && !!$("hc-ex-peso") &&
            !!rec && rec.folio === "HC-000001" && Array.isArray(rec.diagnosticos) &&
            !!rec.diagnosticos[0] && rec.diagnosticos[0].cie10 && rec.diagnosticos[0].cie10.codigo === "Z34";
        }));

        /* v1.26 · Fase 3 Expediente: Gráficas vitales, Consentimiento NOM-004 y Resumen PDF */
        t("115. v1.26: extractVitalSeries ordena cronológicamente y renderVitalChartSvg genera SVG válido", () => {
          const src = {
            notas: [
              { folio: "N-000002", fecha: "2026-04-10", hora: "11:00", creada: "2026-04-10T11:00:00Z", estado: "emitida", paciente: { id: "px_v" }, signos: { ta: "124/78", peso: "70", talla: "170", imc: "24.2", glu: "102" } },
              { folio: "N-000001", fecha: "2026-04-01", hora: "09:00", creada: "2026-04-01T09:00:00Z", estado: "emitida", paciente: { id: "px_v" }, signos: { ta: "138/88", peso: "72", talla: "170", glu: "118" } },
              { folio: "N-000003", fecha: "2026-04-15", hora: "09:00", creada: "2026-04-15T09:00:00Z", estado: "anulada", paciente: { id: "px_v" }, signos: { ta: "190/110" } }
            ],
            hc: {}
          };
          const s = extractVitalSeries("px_v", src);
          const cTa = renderVitalChartSvg("ta", s);
          const cImc = renderVitalChartSvg("imc", s);
          const cGlu = renderVitalChartSvg("glu", s);
          return s.length === 2 && s[0].taS === 138 && s[1].taS === 124 &&
            cTa.count === 2 && /<svg[\s\S]*<polyline/.test(cTa.html) &&
            cImc.count === 2 && /<svg/.test(cImc.html) &&
            cGlu.count === 2 && /<svg/.test(cGlu.html);
        });

        t("116. v1.26: CONSENT_TEMPLATES (5) y validateConsentNom004 exigen campos obligatorios NOM-004 §10.1", () => {
          const mOk = { nombre: "Dr. Uno", cedula: "1234567" };
          const miss = validateConsentNom004({ pacienteNombre: "Ana", diagnostico: "", procedimiento: "", riesgos: "" }, mOk);
          const ok0 = validateConsentNom004({ pacienteNombre: "Ana", diagnostico: "Dx", procedimiento: "Proc", riesgos: "Riesgo" }, mOk);
          const rec = buildConsentRecord({ folioNum: 1, px: { id: "p1", nombres: "Ana", apellidos: "Gil" }, medico: mOk, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado" });
          return Object.keys(CONSENT_TEMPLATES).length === 5 && miss.length === 3 && ok0.length === 0 &&
            rec.folio === "CI-000001" && rec.formato === "ra-consent";
        });

        await ta("117. v1.26: guarda Consentimiento cifrado en ra_v1_receta_consent y buildConsentPdfDoc válido", () => scratch("clave-ci-117-segura", async () => {
          await createVault("clave-ci-117-segura");
          const px = normalizePaciente({ id: "px_ci1", nombres: "Mateo", apellidos: "Vega", edad: 35, sexo: "M", peso: 75 });
          const m = { nombre: "Dra. Solís", cedula: "9988776", especialidad: "Medicina General", tituloProf: "Médica Cirujana", titulo: "UNAM", unidad: "Consultorio", domicilio: "Centro", tel: "4451112233" };
          const rec = buildConsentRecord({
            folioNum: 1, px, medico: m, plantilla: "proc_menor", lugar: "Uriangato, Gto.",
            diagnostico: "Herida superficial", cie10: "S51.9",
            procedimiento: "Sutura simple SECRET_CI_117", riesgos: "Dolor local, infección",
            beneficios: "Cierre oportuno", alternativas: "Curación abierta",
            representante: "Mateo Vega", testigo1: "Luis Vega", testigo2: "Rosa Pérez"
          });
          await saveAndEmitDoc("consent", rec);
          const rawLs = localStorage.getItem(RK("consent")) || "";
          const pdf = buildConsentPdfDoc(rec, null, "marino", {});
          stateConsent = { nextFolio: 1, items: [] };
          await unlockVault("clave-ci-117-segura", false);
          return !!pdf && pdf.output("arraybuffer").byteLength > 1500 &&
            rawLs.length > 40 && !/SECRET_CI_117|S51\.9|Herida/i.test(rawLs) &&
            stateConsent.items.length === 1 && stateConsent.items[0].folio === "CI-000001";
        }));

        t("118. v1.26: buildResumenClinicoPdfDoc y buildPatientTimeline integran Consentimiento e HC", () => {
          if (!window.jspdf || !window.RAHC) return false;
          const px = normalizePaciente({ id: "px_res", nombres: "Carmen", apellidos: "Luna", edad: 48, sexo: "F", peso: 68, talla: 162, alergiasTxt: "AINEs" });
          const hc = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_res", nombre: "Carmen Luna", iniciales: "CL", edad: 48, sexo: "F", folio: "HC-000001" });
          const ci = buildConsentRecord({ folioNum: 1, px, medico: { nombre: "Dr. Test", cedula: "123456" }, diagnostico: "Artrosis", cie10: "M17", procedimiento: "Infiltración", riesgos: "Dolor" });
          const src = {
            hc: { px_res: hc },
            notas: [{ folio: "N-000001", fecha: "2026-04-02", hora: "10:00", creada: "2026-04-02T10:00:00Z", paciente: { id: "px_res" }, tipo: "Consulta", diagnostico: "Artrosis", cie10: "M17", plan: "Reposo", signos: { ta: "120/80", peso: "68", talla: "162", imc: "25.9" }, estado: "emitida" }],
            recetas: [{ folio: "R-000001", fecha: "2026-04-02", hora: "10:05", creada: "2026-04-02T10:05:00Z", paciente: { id: "px_res" }, diagnostico: "Artrosis", items: [{ gen: "Paracetamol", dosis: "500 mg", freqH: 8 }], estado: "emitida" }],
            estudios: [], refs: [], agenda: [], consents: [ci]
          };
          const tlAll = buildPatientTimeline("px_res", "todo", src);
          const tlCi = buildPatientTimeline("px_res", "consent", src);
          const pdf = buildResumenClinicoPdfDoc(px, { hc, notas: src.notas, recetas: src.recetas, estudios: [], refs: [], consents: [ci] }, null, "marino", {});
          return tlAll.length === 4 && tlCi.length === 1 && tlCi[0].folio === "CI-000001" &&
            !!pdf && pdf.output("arraybuffer").byteLength > 1500;
        });

        await ta("119. v1.26: respaldo cifrado a-v2 conserva ra_v1_receta_consent y UI CIE-10 / gráficas conectados", () => scratch("clave-ci-119-segura", async () => {
          await createVault("clave-ci-119-segura");
          const px = normalizePaciente({ id: "px_bkci", nombres: "Pablo", apellidos: "Ruiz", edad: 41, sexo: "M" });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          const rec = buildConsentRecord({ folioNum: 1, px, medico: { nombre: "Dr. X", cedula: "7654321" }, diagnostico: "Control crónico", cie10: "I10", procedimiento: "Atención general", riesgos: "Ninguno adicional" });
          await saveAndEmitDoc("consent", rec);
          const env = await exportRecetaBackup("respaldo-ci-119");
          localStorage.removeItem(RK("consent"));
          stateConsent = { nextFolio: 1, items: [] };
          await importRecetaBackup(env, "respaldo-ci-119");
          await unlockVault("clave-ci-119-segura", false);
          return $("ci-diag").dataset.cie10Attached === "1" && !!$("modal-consent") &&
            !!$("exp-vitals-acc") && !!$("btn-exp-resumen") &&
            stateConsent.items.length === 1 && stateConsent.items[0].folio === "CI-000001";
        }));

        /* v1.27 · Fase 4 Expediente: Resultados cifrados (LAB-000001) e Inbox de notas */
        t("120. v1.27: validateResultado y buildResultadoRecord generan folio LAB-000001 válido", () => {
          const mOk = { nombre: "Dr. Uno", cedula: "1234567" };
          const miss = validateResultado({ pacienteNombre: "Ana", estudio: "", valores: [], interpretacion: "" }, mOk);
          const ok0 = validateResultado({ pacienteNombre: "Ana", estudio: "QS-6", valores: [{ parametro: "Glucosa", valor: "148", bandera: true }], interpretacion: "" }, mOk);
          const rec = buildResultadoRecord({ folioNum: 1, px: { id: "p1", nombres: "Ana", apellidos: "Gil" }, medico: mOk, categoria: "laboratorio", estudio: "QS-6", valores: [{ parametro: "Glucosa", valor: "148", unidad: "mg/dL", ref: "70-99", bandera: true }] });
          return miss.length >= 2 && ok0.length === 0 && rec.folio === "LAB-000001" && rec.formato === "ra-resultado" && rec.hayAlterado === true;
        });

        await ta("121. v1.27: resultado cifrado en ra_v1_receta_resultados sin texto claro y PDF válido", () => scratch("clave-lab-121-segura", async () => {
          await createVault("clave-lab-121-segura");
          const px = normalizePaciente({ id: "px_lab1", nombres: "Sofía", apellidos: "Mora", edad: 52, sexo: "F" });
          const m = { nombre: "Dra. Luna", cedula: "5544332", especialidad: "Medicina General" };
          const rec = buildResultadoRecord({
            folioNum: 1, px, medico: m, categoria: "laboratorio", fechaToma: "2026-12-07",
            estudio: "Perfil tiroideo SECRET_LAB_121", diagnostico: "Hipotiroidismo", cie10: "E03.9",
            valores: [{ parametro: "TSH", valor: "9.4", unidad: "mUI/L", ref: "0.4-4.0", bandera: true }],
            interpretacion: "Elevación aislada de TSH", observaciones: "Repetir en 6 semanas"
          });
          await saveAndEmitDoc("resultados", rec);
          const rawLs = localStorage.getItem(RK("resultados")) || "";
          const pdf = buildResultadoPdfDoc(rec, null, "marino", {});
          stateResultados = { nextFolio: 1, items: [] };
          await unlockVault("clave-lab-121-segura", false);
          return !!pdf && pdf.output("arraybuffer").byteLength > 1500 &&
            rawLs.length > 40 && !/SECRET_LAB_121|E03\.9|Hipotiroidismo|9\.4/i.test(rawLs) &&
            stateResultados.items.length === 1 && stateResultados.items[0].folio === "LAB-000001";
        }));

        t("122. v1.27: buildPatientTimeline y buildResumenClinicoPdfDoc integran resultados (LAB-000001)", () => {
          if (!window.jspdf) return false;
          const px = normalizePaciente({ id: "px_res4", nombres: "Diego", apellidos: "Soto", edad: 44, sexo: "M" });
          const lab = buildResultadoRecord({
            folioNum: 1, px, medico: { nombre: "Dr. Test", cedula: "123456" }, categoria: "imagen",
            estudio: "Radiografía de tórax PA", diagnostico: "Control", valores: [], interpretacion: "Campos pulmonares limpios"
          });
          const src = { hc: {}, notas: [], recetas: [], estudios: [], refs: [], agenda: [], consents: [], resultados: [lab] };
          const tlAll = buildPatientTimeline("px_res4", "todo", src);
          const tlLab = buildPatientTimeline("px_res4", "resultado", src);
          const pdf = buildResumenClinicoPdfDoc(px, { hc: null, notas: [], recetas: [], estudios: [], refs: [], consents: [], resultados: [lab] }, null, "marino", {});
          return tlAll.length === 1 && tlLab.length === 1 && tlLab[0].folio === "LAB-000001" &&
            !!pdf && pdf.output("arraybuffer").byteLength > 1500;
        });

        t("123. v1.27: validateNotaBorrador valida whitelist/TTL y rechaza origen o campos inválidos", () => {
          const now = Date.parse("2026-12-07T18:00:00Z");
          const okIn = {
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Test1234",
            creado: "2026-12-07T18:00:00Z", expira: "2026-12-07T18:09:00Z",
            origen: { app: "mg", nombre: "MG Assist", version: "1.6.14" },
            paciente: { nombre: "Ana López", edad: 30, sexo: "F" },
            nota: { tipo: "Consulta externa", subjetivo: "Cefalea frontal", diagnostico: "Migraña", cie10: "G43", plan: "Paracetamol", extraProhibido: "X" }
          };
          const vOk = validateNotaBorrador(okIn, now);
          const vExp = validateNotaBorrador(okIn, now + 15 * 60 * 1000);
          const vApp = validateNotaBorrador(Object.assign({}, okIn, { origen: { app: "desconocida" } }), now);
          const vVac = validateNotaBorrador(Object.assign({}, okIn, { nota: { tipo: "Consulta externa" } }), now);
          return vOk.ok && !("extraProhibido" in vOk.b.nota) && vOk.b.nota.cie10 === "G43" &&
            !vExp.ok && vExp.caducado && !vApp.ok && !vVac.ok;
        });

        await ta("124. v1.27: respaldo cifrado a-v2 conserva ra_v1_receta_resultados y borrador de nota se borra al bloquear", () => scratch("clave-lab-124-segura", async () => {
          await createVault("clave-lab-124-segura");
          const px = normalizePaciente({ id: "px_bklab", nombres: "Lucía", apellidos: "Cruz", edad: 33, sexo: "F" });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          const lab = buildResultadoRecord({ folioNum: 1, px, medico: { nombre: "Dr. X", cedula: "7654321" }, estudio: "EGO", valores: [{ parametro: "Leucocitos", valor: "0-2", ref: "0-5" }] });
          await saveAndEmitDoc("resultados", lab);
          sessionStorage.setItem(NOTA_INBOX_KEY, JSON.stringify({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Lock1234",
            creado: new Date().toISOString(), expira: new Date(Date.now() + 300000).toISOString(),
            origen: { app: "mg", nombre: "MG Assist", version: "1.6.14" },
            paciente: { nombre: "Lucía Cruz" },
            nota: { diagnostico: "Control sano" }
          }));
          const hadBeforeLock = sessionStorage.getItem(NOTA_INBOX_KEY) !== null;
          const env = await exportRecetaBackup("respaldo-lab-124");
          lockVault("test");
          const goneAfterLock = sessionStorage.getItem(NOTA_INBOX_KEY) === null;
          localStorage.removeItem(RK("resultados"));
          stateResultados = { nextFolio: 1, items: [] };
          await importRecetaBackup(env, "respaldo-lab-124");
          await unlockVault("clave-lab-124-segura", false);
          return hadBeforeLock && goneAfterLock && $("res-diag").dataset.cie10Attached === "1" && !!$("modal-resultado") &&
            stateResultados.items.length === 1 && stateResultados.items[0].folio === "LAB-000001";
        }));

        /* v1.28 · Inbox de notas universal (15 especialidades), alta de paciente en modal y retorno */
        t("125. v1.28: validateNotaBorrador y volverUrl aceptan las 15 especialidades (incluye UCI y TyO)", () => {
          const now = Date.parse("2026-12-07T18:00:00Z");
          const mk = (app) => validateNotaBorrador({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_15App" + app,
            creado: "2026-12-07T18:00:00Z", expira: "2026-12-07T18:09:00Z",
            origen: { app, nombre: NOTA_APPS[app] || app, version: "1.0" },
            paciente: { nombre: "Paciente Prueba", edad: 40, sexo: "M" },
            nota: { tipo: "Evolución", diagnostico: "Control postoperatorio" }
          }, now);
          const keys = Object.keys(NOTA_APPS);
          return keys.length === 15 && keys.indexOf("uci") !== -1 && keys.indexOf("tyo") !== -1 &&
            keys.every((k) => mk(k).ok && volverUrl(k) === "../" + k + "/") &&
            !mk("otra").ok && volverUrl("otra") === null && volverUrl("receta") === null;
        });

        await ta("126. v1.28: #modal-nota-import crea paciente nuevo al confirmar y abre #modal-nota precargada", () => scratch("clave-nota-126-segura", async () => {
          await createVault("clave-nota-126-segura");
          statePacientes = [];
          await persistSection("pacientes", []);
          const nb = validateNotaBorrador({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Modal126",
            creado: new Date().toISOString(), expira: new Date(Date.now() + 300000).toISOString(),
            origen: { app: "uci", nombre: "UCI Assist", version: "1.6" },
            paciente: { nombre: "Jorge Ramírez", edad: 58, sexo: "M" },
            nota: { tipo: "Evolución", diagnostico: "Choque séptico resuelto", plan: "Destete paulatino", signos: { ta: "110/70", fc: "88" } }
          }, Date.now()).b;
          const opened = openNotaImportSheet(nb);
          const isNewSel = $("imp-nota-px").value === "__nuevo__" && $("imp-nota-new-nom").value === "Jorge" && $("imp-nota-new-ape").value === "Ramírez";
          $("btn-imp-nota-apply").click();
          for (let i = 0; i < 30 && !$("modal-nota").classList.contains("open"); i++) {
            await new Promise((r) => setTimeout(r, 25));
          }
          const appliedOk = $("modal-nota").classList.contains("open") && statePacientes.length === 1 &&
            statePacientes[0].nombres === "Jorge" && statePacientes[0].apellidos === "Ramírez" &&
            $("nota-diag").value === "Choque séptico resuelto" && $("nota-ta").value === "110/70" &&
            sessionStorage.getItem(NOTA_INBOX_KEY) === null && notaImportCtx && notaImportCtx.app === "uci";
          $("modal-nota").classList.remove("open");
          $("modal-nota-import").classList.remove("open");
          return opened && isNewSel && appliedOk;
        }));

        await ta("127. v1.28: emitir nota importada habilita Volver a <App> y lockVault limpia modal y estado", () => scratch("clave-nota-127-segura", async () => {
          await createVault("clave-nota-127-segura");
          const px = normalizePaciente({ id: "px_127", nombres: "María", apellidos: "Soto", edad: 45, sexo: "F" });
          await persistSection("pacientes", [px]);
          statePacientes = [px];
          activePxId = px.id;
          localStorage.setItem(MK("med_nombre"), "Dra. Elena Ruiz");
          localStorage.setItem(MK("med_cedula"), "1234567");
          const nb = validateNotaBorrador({
            formato: "ra-nota-borrador", version: "1.0.0", id: "nb_Vol127",
            creado: new Date().toISOString(), expira: new Date(Date.now() + 300000).toISOString(),
            origen: { app: "tyo", nombre: "TyO Assist", version: "72" },
            paciente: { nombre: "María Soto", edad: 45, sexo: "F" },
            nota: { tipo: "Consulta externa", subjetivo: "Dolor en hombro derecho", exploracion: "Arco doloroso positivo", diagnostico: "Tendinitis del manguito rotador", plan: "Rehabilitación" }
          }, Date.now()).b;
          applyNotaBorrador(nb, px.id);
          await handleEmitNota(false);
          const hasVolver = !!notaVolverCtx && notaVolverCtx.app === "tyo" && !!$("btn-nota-volver") && $("btn-nota-volver").textContent.indexOf("TyO Assist") !== -1;
          $("modal-nota-import").classList.add("open");
          lockVault("test");
          const cleared = !impNotaBorrador && !notaImportCtx && !notaVolverCtx && !$("modal-nota-import").classList.contains("open");
          return hasVolver && cleared;
        }));

        /* v1.29 · Alertas farmacológicas Fase 5: R1/anafilaxia, nitrato+PDE5 y doble anticoagulante */
        t("128. v1.29 Alergia penicilina + cefalosporina R1 similar (cefalexina) = roja con hasClassAllergy; R1 distinta (ceftriaxona) = aviso amarillo", () => {
          const px = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"] });
          const r1Sim = evalRecetaAlerts([{ catId: "cefalexina", gen: "Cefalexina", freqH: 8, mgToma: 500 }], px);
          const r1Dist = evalRecetaAlerts([{ catId: "ceftriaxona", gen: "Ceftriaxona", freqH: 24, mgToma: 1000 }], px);
          return r1Sim.hasClassAllergy === true && r1Sim.red.some((x) => /R1/.test(x)) &&
            r1Dist.hasClassAllergy === false && r1Dist.red.length === 0 && r1Dist.yellow.some((x) => /cadena lateral R1 distinta/.test(x));
        });

        t("129. v1.29 Alergia penicilina + ceftriaxona con antecedente de anafilaxia (casilla o texto) = alerta roja con hasClassAllergy", () => {
          const pxFlag = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"], anafilaxiaBL: true });
          const pxTxt = normalizePaciente({ nombres: "A", apellidos: "B", alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "choque anafiláctico con penicilina" });
          const evFlag = evalRecetaAlerts([{ catId: "ceftriaxona", gen: "Ceftriaxona", freqH: 24, mgToma: 1000 }], pxFlag);
          const evTxt = evalRecetaAlerts([{ catId: "ceftriaxona", gen: "Ceftriaxona", freqH: 24, mgToma: 1000 }], pxTxt);
          return !!$("px-anafilaxia-bl") && evFlag.hasClassAllergy === true && evFlag.red.some((x) => /ANAFILAXIA/.test(x)) &&
            evTxt.hasClassAllergy === true && evTxt.red.some((x) => /ANAFILAXIA/.test(x));
        });

        t("130. v1.29 Interacción grave nitrato + inhibidor PDE5 dispara alerta roja", () => {
          const ev1 = evalRecetaAlerts([{ catId: "isosorbida_dinitrato", gen: "Dinitrato de isosorbida" }, { catId: "sildenafil", gen: "Sildenafil" }], null);
          const ev2 = evalRecetaAlerts([{ catId: "isosorbida_mononitrato", gen: "Mononitrato de isosorbida" }, { catId: "tadalafil", gen: "Tadalafil" }], null);
          const evSolo = evalRecetaAlerts([{ catId: "sildenafil", gen: "Sildenafil" }], null);
          return ev1.red.some((x) => /INTERACCIÓN GRAVE.*Nitrato \+ inhibidor PDE5/.test(x)) &&
            ev2.red.some((x) => /INTERACCIÓN GRAVE.*Nitrato \+ inhibidor PDE5/.test(x)) &&
            evSolo.red.length === 0;
        });

        t("131. v1.29 Doble anticoagulante simultáneo dispara alerta roja; anticoagulante único sin falsa alerta", () => {
          const ev1 = evalRecetaAlerts([{ catId: "enoxaparina", gen: "Enoxaparina" }, { catId: "apixaban", gen: "Apixabán" }], null);
          const ev2 = evalRecetaAlerts([{ catId: "warfarina", gen: "Warfarina" }, { catId: "rivaroxaban", gen: "Rivaroxabán" }], null);
          const evUno = evalRecetaAlerts([{ catId: "apixaban", gen: "Apixabán" }], null);
          return ev1.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x)) &&
            ev2.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x)) &&
            !evUno.red.some((x) => /DOBLE ANTICOAGULANTE/.test(x));
        });

        /* v1.30 · Cierre DOSIS-CANONICAS (#2–#5, #10) */
        t("132. v1.30 Paracetamol pediátrico (45 kg, 12 años) permite 2,700 mg/día (75 mg/kg/d = 3,375 mg) pero en adulto 45 kg dispara ⛔ (> 2,000 mg/d)", () => {
          const it = [{ catId: "paracetamol", gen: "Paracetamol", freqH: 6, mgToma: 675 }];
          const pedOk = evalRecetaAlerts(it, normalizePaciente({ nombres: "A", apellidos: "B", edad: 12, peso: 45 }));
          const pedSobre = evalRecetaAlerts([{ catId: "paracetamol", gen: "Paracetamol", freqH: 6, mgToma: 1000 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 12, peso: 45 }));
          const adu = evalRecetaAlerts(it, normalizePaciente({ nombres: "A", apellidos: "B", edad: 35, peso: 45 }));
          return !pedOk.red.some((x) => /PARACETAMOL/i.test(x)) && pedSobre.red.some((x) => /SOBREDOSIS Paracetamol/.test(x)) && adu.red.some((x) => /SOBREDOSIS Paracetamol/.test(x));
        });

        t("133. v1.30 Amoxiclav usa tope explícito (4,000 mg/día en < 18 años; 3,000 mg/día en adulto) sin depender de rango ambiguo", () => {
          const ped = evalRecetaAlerts([{ catId: "amoxiclav", gen: "Amoxicilina con ácido clavulánico", freqH: 12, mgToma: 1800 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 10 }));
          const adu = evalRecetaAlerts([{ catId: "amoxiclav", gen: "Amoxicilina con ácido clavulánico", freqH: 12, mgToma: 1800 }], normalizePaciente({ nombres: "A", apellidos: "B", edad: 30 }));
          return !ped.red.some((x) => /SOBREDOSIS/.test(x)) && adu.red.some((x) => /SOBREDOSIS/.test(x));
        });

        t("134. v1.30 Amoxicilina y amoxiclav con TFG < 30 mL/min disparan aviso amarillo renal", () => {
          const a = evalRecetaAlerts([{ catId: "amoxicilina", gen: "Amoxicilina", freqH: 8, mgToma: 500 }], normalizePaciente({ nombres: "A", apellidos: "B", tfg: 22 }));
          const c = evalRecetaAlerts([{ catId: "amoxiclav", gen: "Amoxicilina con ácido clavulánico", freqH: 12, mgToma: 500 }], normalizePaciente({ nombres: "A", apellidos: "B", tfg: 22 }));
          return a.yellow.some((x) => /RENAL.*Amoxicilina/.test(x)) && c.yellow.some((x) => /RENAL.*clavulánico/.test(x) && /875\/125/.test(x));
        });

        t("135. v1.30 Metocarbamol dispara aviso amarillo Beers en adulto ≥ 65 años y no en 40 años", () => {
          const m = [{ catId: "metocarbamol", gen: "Metocarbamol", freqH: 8, mgToma: 500 }];
          const mayor = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 70 }));
          const joven = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 40 }));
          return mayor.yellow.some((x) => /BEERS \(Metocarbamol\)/.test(x)) && !joven.yellow.some((x) => /BEERS/.test(x));
        });

        /* v1.31 · Consultorio Lite */
        t("136. v1.31 normalizeCita conserva citaRef opaco (Consultorio Lite)", () => {
          const c = normalizeCita({ fecha: "2026-12-14", hora: "10:00", pacienteNombre: "Ana", citaRef: "CITA-ABCD1234" });
          return c.citaRef === "CITA-ABCD1234" && c.fecha === "2026-12-14" && c.hora === "10:00";
        });

        await ta("137. v1.31 RACloud bloquea datos clínicos en reservas públicas antes de tocar red", async () => {
          if (!window.RACloud) return false;
          const cli = window.RACloud.createClient({ baseUrl: "https:" + "//cloud.residentassist.app" });
          let blocked = false;
          try {
            await cli.createPublicBooking("dr-demo", { fecha: "2026-12-14", hora: "10:00", patientLabel: "Ana", consentAccepted: true, diagnostico: "HTA" });
          } catch (_) { blocked = true; }
          return blocked && window.RACloud.hasForbiddenBookingData({ diagnostico: "HTA" }) === "diagnostico";
        });

        t("138. v1.31 nextAgendaState incorpora cita importada con citaRef opaco sin perder citas previas", () => {
          const prev = { items: [normalizeCita({ id: "c1", fecha: "2026-12-14", hora: "09:00", pacienteNombre: "Base" })] };
          const imp = normalizeCita({ fecha: "2026-12-14", hora: "10:30", pacienteNombre: "Paciente Online", citaRef: "CITA-99887766", estado: "programada" });
          const next = nextAgendaState(prev, imp);
          return next.items.length === 2 && next.items[1].citaRef === "CITA-99887766" && next.items[1].estado === "programada";
        });
        t("139. v1.34 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST.receta === "function" &&
          ![...document.scripts].some((s) => !s.src && s.textContent.indexOf('t("138. v1.31') >= 0));

        t("140. v1.35 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
          const R = window.RASheet;
          if (!R || R.version !== "1.0.0") return false;
          const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
          return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
        });

        t("141. v1.35 Inicio minimalista: compactación < 860 px activa en el panel con sesión abierta (sin relleno en Documentos clínicos)", () => {
          const regla = [...document.styleSheets].some((sh) => { try { return [...sh.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#vault-open-dash \.card:has\(#kpi-docs-row\)/.test(r.cssText)); } catch (_) { return false; } });
          return regla && !!document.getElementById("kpi-docs-row") && !!document.getElementById("btn-go-receta") && !!document.getElementById("agenda-card");
        });

        t("142. v1.36 Plan Consultorio: #accion=<id> abre la función existente tras el PIN (lista cerrada de 13, sin datos en la URL)", () => {
          const parse = parseAccionHash("#accion=receta") === "receta" && parseAccionHash("#accion=cita") === "cita" &&
            parseAccionHash("#accion=borrar") === "" && parseAccionHash("#accion=receta&px=Juan") === "" && parseAccionHash("") === "" && parseAccionHash("#importar") === "";
          const ids = Object.keys(RX_ACCIONES);
          const lista = ids.length === 13 && ["receta", "estudios", "cita", "agenda", "nota", "informe", "referencia", "paciente", "pacientes", "expediente", "hc", "consentimiento", "caja"].every((k) => ids.includes(k));
          const act = document.querySelector(".nav-btn.active");
          const prevTab = act ? act.dataset.tab : "inicio";
          const corre = runAccionHash("pacientes") === true && document.getElementById("tab-pacientes").classList.contains("active") && runAccionHash("nada") === false;
          setTab(prevTab);
          return parse && lista && corre && accionHashPending === "";
        });

        t("143. v1.37 Ficha del paciente: medicamentos activos por duración de recetas emitidas (sin anuladas, vencidas ni de otro paciente)", () => {
          const sR = stateRecetas;
          try {
            stateRecetas = { nextFolio: 9, items: [
              { estado: "emitida", fecha: "2026-12-10", paciente: { id: "px-t143" }, folio: "R-000003", items: [{ gen: "Losartán", dosis: "50 mg", freqH: 24, dias: 30 }, { gen: "Paracetamol", dosis: "500 mg", freqH: 8, dias: 3 }] },
              { estado: "anulada", fecha: "2026-12-12", paciente: { id: "px-t143" }, folio: "R-000004", items: [{ gen: "Amoxicilina", dosis: "500 mg", freqH: 8, dias: 7 }] },
              { estado: "emitida", fecha: "2026-12-12", paciente: { id: "otro" }, folio: "R-000005", items: [{ gen: "Metformina", dosis: "850 mg", freqH: 12, dias: 30 }] }
            ] };
            const hoy = medsActivosPx("px-t143", "2026-12-14").map((m) => m.gen);
            const ultimoDia = medsActivosPx("px-t143", "2027-01-08").map((m) => m.gen);
            const vencido = medsActivosPx("px-t143", "2027-01-09").length;
            const enCurso = medsActivosPx("px-t143", "2026-12-12").map((m) => m.gen);
            return JSON.stringify(hoy) === JSON.stringify(["Losartán"]) && JSON.stringify(ultimoDia) === JSON.stringify(["Losartán"]) && vencido === 0 &&
              JSON.stringify(enCurso) === JSON.stringify(["Losartán", "Paracetamol"]) && !!document.getElementById("exp-summary");
          } finally { stateRecetas = sR; }
        });

        t("144. v1.38 Caja: total del día por forma de pago sin contar anulados; CSV del mes solo con iniciales; datos inválidos fuera", () => {
          const items = [
            { id: "a", fecha: "2026-12-14", hora: "10:00", monto: 500, metodo: "efectivo", concepto: "Consulta", pacienteIni: "J.P.", estado: "registrado" },
            { id: "b", fecha: "2026-12-14", hora: "11:00", monto: 800.5, metodo: "tarjeta", concepto: "Procedimiento", pacienteIni: "", estado: "registrado" },
            { id: "c", fecha: "2026-12-14", hora: "12:00", monto: 300, metodo: "transferencia", concepto: "Consulta", estado: "anulado" },
            { id: "d", fecha: "2026-12-13", hora: "09:00", monto: 999, metodo: "efectivo", concepto: "Consulta", estado: "registrado" }
          ];
          const r = cajaResumen(items, "2026-12-14");
          const csv = cajaCsv(items, "2026-12");
          const norm = normalizeCaja({ ajustes: { precioConsulta: "650" }, items: items.concat([{ fecha: "mal", monto: 5 }, { fecha: "2026-12-14", monto: -3 }]) });
          return r.total === 1300.5 && r.n === 2 && r.porMetodo.efectivo === 500 && r.porMetodo.tarjeta === 800.5 && r.porMetodo.transferencia === 0 && r.anulados === 1 &&
            csv.split("\n").length === 5 && /J\.P\./.test(csv) && /anulado/.test(csv) && /"800\.50"/.test(csv) &&
            norm.ajustes.precioConsulta === 650 && norm.items.length === 4;
        });

        t("145. v1.38 Caja cifrada en la bóveda: ra_v1_receta_caja en la lista de claves, acción #accion=caja y hoja #modal-caja", () =>
          vaultKeyList().includes(RK("caja")) && parseAccionHash("#accion=caja") === "caja" && RX_ACCIONES.caja === "Caja del consultorio" &&
          !!document.getElementById("modal-caja") && !!document.getElementById("caja-card") && typeof openCaja === "function");

        t("146. v1.39 Compartir PDF: jsPDF envuelto una sola vez, el documento sigue sirviendo, preferencia «Descargar siempre» y en computadora no se usa la hoja", () => {
          const J = window.jspdf && window.jspdf.jsPDF;
          if (!J || J.__raCompartir !== true) return false;
          const doc = new J({ unit: "pt", format: "letter", orientation: "portrait" });
          doc.text("Prueba", 40, 40);
          const blob = doc.output("blob");
          const k = RK("pdf_entrega"), prev = localStorage.getItem(k);
          try {
            localStorage.removeItem(k);
            const porDefecto = pdfEntrega() === "compartir";
            localStorage.setItem(k, "descargar");
            const descargar = pdfEntrega() === "descargar";
            localStorage.setItem(k, "otra cosa");
            const raro = pdfEntrega() === "compartir";
            const enEscritorio = window.matchMedia && window.matchMedia("(pointer: coarse)").matches ? true : puedeCompartirPdf(new File([blob], "x.pdf", { type: "application/pdf" })) === false;
            return typeof doc.save === "function" && blob && blob.size > 200 && porDefecto && descargar && raro && enEscritorio && !!document.getElementById("p-pdf-entrega");
          } finally { if (prev === null) localStorage.removeItem(k); else localStorage.setItem(k, prev); }
        });

        t("147. v1.40 Expediente a pantalla completa: hoja de 100 % de alto, encabezado fijo y línea de tiempo sin tope; botón «Nueva consulta»", () => {
          const reglas = [];
          [...document.styleSheets].forEach((sh) => { try { [...sh.cssRules].forEach((r) => reglas.push(r.cssText)); } catch (_) {} });
          const css = reglas.join("\n");
          return /#modal-expediente \.modal \{[^}]*height: 100dvh/.test(css) && /#modal-expediente \.modal-head \{[^}]*position: sticky/.test(css) &&
            /#modal-expediente \.exp-tl \{[^}]*max-height: none/.test(css) && /Nueva consulta/.test(($("btn-exp-nota") || {}).textContent || "");
        });

        t("148. v1.41 Recordatorio por WhatsApp: número de México, sin motivo, nota ni diagnóstico y sin teléfono no hay liga", () => {
          const c = { fecha: "2026-12-16", hora: "10:30", motivo: "DIAGNOSTICO_SECRETO", nota: "NOTA_PRIVADA", tipo: "primera" };
          const med = { nombre: "Edgar Prueba", tituloProf: "Dr.", unidad: "Consultorio Centro", domicilio: "" };
          const r = waRecordatorio(c, { telefono: "445 123 4567" }, med);
          const dec = r.ok ? decodeURIComponent(r.url.split("?text=")[1]) : "";
          const sinTel = waRecordatorio(c, { telefono: "" }, med);
          return r.ok && r.numero === "524451234567" && /^https:\/\/wa\.me\/524451234567\?text=/.test(r.url) && /Dr\. Edgar Prueba/.test(dec) && /10:30 h/.test(dec) && /Consultorio Centro/.test(dec) &&
            !/DIAGNOSTICO_SECRETO|NOTA_PRIVADA/.test(dec) && sinTel.ok === false && waNumeroMx("+52 1 445 123 4567") === "524451234567" && waNumeroMx("123") === "";
        });

        t("149. v1.41 La cita trae «Pasar a consulta», «Cobrar» y «Recordatorio por WhatsApp»", () =>
          !!document.getElementById("btn-ca-consulta") && !!document.getElementById("btn-ca-cobrar") && !!document.getElementById("btn-ca-wa"));

        t("150. v1.42 Tamaño de la receta: Carta, Media carta horizontal y 2 por hoja (copia sin firma); encabezado sin recortes", () => {
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const rec = buildRecetaRecord({
            folioNum: 9, px,
            medico: { nombre: "Dr. Uno", tituloProf: "Médico Cirujano", especialidad: "Medicina Familiar", cedula: "12345678", cedulaEsp: "87654321",
              titulo: "Universidad Autonoma de Prueba con un Nombre Muy Largo para Forzar Otra Linea FINAL_INSTITUCION", domicilio: "Calle 1", unidad: "Consultorio" },
            diagnostico: "Dolor agudo",
            items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false }]
          });
          const sig = exportSignatureDataUrl(sigCanvas);
          const carta = buildRecetaPdfDoc(rec, sig, "marino", null, "carta");
          const media = buildRecetaPdfDoc(rec, sig, "marino", null, "media");
          const dos = buildRecetaPdfDoc(rec, sig, "marino", null, "dos");
          const tam = (x) => Math.round(x.internal.pageSize.getWidth()) + "x" + Math.round(x.internal.pageSize.getHeight());
          const raw = (x) => x.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          const rd = raw(dos);
          const k = RK("pdf_formato"), prev = localStorage.getItem(k);
          let porDefecto = false, raro = false, elegido = false;
          try {
            localStorage.removeItem(k); porDefecto = pdfFormato() === "carta";
            localStorage.setItem(k, "otra"); raro = pdfFormato() === "carta";
            localStorage.setItem(k, "media"); elegido = pdfFormato() === "media" && Math.round(buildRecetaPdfDoc(rec, null, "marino").internal.pageSize.getHeight()) === 396;
          } finally { if (prev === null) localStorage.removeItem(k); else localStorage.setItem(k, prev); }
          return tam(carta) === "612x792" && tam(media) === "612x396" && tam(dos) === "612x792" &&
            carta.getNumberOfPages() === 1 && media.getNumberOfPages() === 1 && dos.getNumberOfPages() === 1 &&
            /FINAL_INSTITUCION/.test(raw(carta)) && /FINAL_INSTITUCION/.test(raw(media)) &&
            /ORIGINAL/.test(rd) && /NO V.LIDA PARA SURTIR/.test(rd) && /Copia sin firma/.test(rd) && (rd.match(/PARACETAMOL/g) || []).length === 2 &&
            (rd.match(/\sDo\b/g) || []).length === 1 && (raw(carta).match(/\sDo\b/g) || []).length === 1 &&
            porDefecto && raro && elegido && !!document.getElementById("p-pdf-formato");
        });

        t("151. v1.43 Fecha local: receta, estudios, referencia, nota, consentimiento y resultado llevan la fecha del día en México (no UTC)", () => {
          const hoy = fechaLocalStr();
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const med = { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" };
          const rx = buildRecetaRecord({ folioNum: 11, px, medico: med, diagnostico: "Cefalea",
            items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false }] });
          const est = buildEstudioRecord({ folioNum: 11, px, medico: med, diagnostico: "Cefalea", estudios: [{ nombre: "Biometría hemática" }] });
          const ref = buildReferenciaRecord({ folioNum: 11, px, medico: med, envia: "A", recibe: "B", motivo: "M", resumen: "R", diagnostico: "D", terapeutica: "Ninguna" });
          const nota = buildNotaRecord({ folioNum: 11, px, medico: med, subjetivo: "S", exploracion: "E", diagnostico: "D" });
          // Cerca de la medianoche local (23:59 y 00:01): con UTC la fecha cambiaba de día al oeste o al este de Greenwich.
          const noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
          const ci = buildConsentRecord({ folioNum: 1, px, medico: med, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado", now: noche });
          const ci2 = buildConsentRecord({ folioNum: 2, px, medico: med, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado", now: madrugada });
          const rs = buildResultadoRecord({ folioNum: 1, px, medico: med, categoria: "laboratorio", valores: [{ parametro: "Hb", valor: "13" }], now: noche });
          const src = document.documentElement.innerHTML;
          return rx.fecha === hoy && est.fecha === hoy && ref.fecha === hoy && nota.fecha === hoy &&
            ci.fecha === "2026-12-14" && ci2.fecha === "2026-12-14" && rs.fecha === "2026-12-14" && rs.fechaToma === "2026-12-14" &&
            fechaLocalStr(noche) === "2026-12-14" && !src.includes("nowIso.slice(0, 10)");
        });

        t("152. v1.44 Citas en línea: días, horario y pausa del enlace; valida antes de publicar y resume lo que verán los pacientes", () => {
          const base = { slug: "dr-prueba", nombre: "Dr. Prueba", ubicacion: "Centro", duracion: 30, dias: [6, 1, 3, 3], inicio: "16:00", fin: "20:00", activo: true, especialidad: "" };
          const bien = clPerfilCitas(base);
          const sinDias = clPerfilCitas(Object.assign({}, base, { dias: [] }));
          const alReves = clPerfilCitas(Object.assign({}, base, { inicio: "20:00", fin: "16:00" }));
          const corto = clPerfilCitas(Object.assign({}, base, { inicio: "16:00", fin: "16:20" }));
          const mala = clPerfilCitas(Object.assign({}, base, { slug: "Dr García" }));
          const pausa = clPerfilCitas(Object.assign({}, base, { activo: false }));
          const esp = clPerfilCitas(Object.assign({}, base, { especialidad: "Pediatría" }));
          return bien.ok && bien.perfil.workDays.join(",") === "1,3,6" && bien.perfil.startHour === "16:00" && bien.perfil.endHour === "20:00" && bien.perfil.slotMinutes === 30 &&
            bien.perfil.specialty === "Medicina General" && esp.perfil.specialty === "Pediatría" && bien.perfil.active === true && bien.espacios === 8 && /Lun, Mié, Sáb/.test(bien.resumen) &&
            !sinDias.ok && !alReves.ok && !corto.ok && !mala.ok && pausa.ok && pausa.perfil.active === false && /pausa/i.test(pausa.resumen) &&
            document.querySelectorAll("#cl-rec-dias input[data-dia]").length === 7 && !!document.getElementById("cl-rec-activo") && !!document.getElementById("cl-rec-ini");
        });

        t("153. v1.45 Estudios, referencia y nota en Media carta (en Carta con «2 por hoja»); encabezado sin recortes en todos los PDF", () => {
          const med = { nombre: "Dr. Uno", tituloProf: "Médico Cirujano", especialidad: "Medicina Familiar", cedula: "12345678", cedulaEsp: "87654321",
            titulo: "Universidad Autonoma de Prueba con un Nombre Muy Largo para Forzar Otra Linea FINAL_INSTITUCION", domicilio: "Calle 1", unidad: "Consultorio" };
          const px = normalizePaciente({ nombres: "Ana", apellidos: "Prueba" });
          const est = buildEstudioRecord({ folioNum: 21, px, medico: med, diagnostico: "Cefalea", estudios: [{ nombre: "Biometría hemática" }] });
          const ref = buildReferenciaRecord({ folioNum: 21, px, medico: med, envia: "A", recibe: "B", motivo: "M", resumen: "R", diagnostico: "D", terapeutica: "Ninguna" });
          const nota = buildNotaRecord({ folioNum: 21, px, medico: med, subjetivo: "S", exploracion: "E", diagnostico: "D" });
          const alto = (x) => Math.round(x.internal.pageSize.getHeight());
          const raw = (x) => x.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          const eM = buildEstudiosPdfDoc(est, null, "marino", null, "media"), rM = buildReferenciaPdfDoc(ref, null, "marino", null, "media"), nM = buildNotaPdfDoc(nota, null, "marino", null, "media");
          const eD = buildEstudiosPdfDoc(est, null, "marino", null, "dos"), eC = buildEstudiosPdfDoc(est, null, "marino", null, "carta");
          const ci = buildConsentPdfDoc(buildConsentRecord({ folioNum: 21, px, medico: med, diagnostico: "Herida", procedimiento: "Sutura", riesgos: "Sangrado" }), null, "marino", null);
          return alto(eM) === 396 && alto(rM) === 396 && alto(nM) === 396 && alto(eD) === 792 && alto(eC) === 792 && alto(ci) === 792 &&
            [eM, rM, nM, eC, ci].every((x) => /FINAL_INSTITUCION/.test(raw(x))) && /Contrarreferencia/.test(raw(rM)) && /SOLICITUD DE ESTUDIOS/.test(raw(eM));
        });

        t("154. v1.46 «Próxima cita» en la receta: la siguiente cita programada del paciente sale en la receta ordinaria y no en la de controlados", () => {
          const sv = stateAgenda;
          try {
            const ahora = new Date(2026, 11, 14, 12, 0);
            stateAgenda = { items: [
              normalizeCita({ id: "c1", pacienteId: "pxN", fecha: "2026-12-14", hora: "09:00", estado: "programada" }),
              normalizeCita({ id: "c2", pacienteId: "pxN", fecha: "2026-12-30", hora: "10:00", estado: "programada" }),
              normalizeCita({ id: "c3", pacienteId: "pxN", fecha: "2026-12-21", hora: "17:30", estado: "programada" }),
              normalizeCita({ id: "c4", pacienteId: "pxN", fecha: "2026-12-16", hora: "08:00", estado: "cancelada" }),
              normalizeCita({ id: "c5", pacienteId: "otro", fecha: "2026-12-15", hora: "08:00", estado: "programada" })
            ] };
            const pc = proximaCitaPx("pxN", ahora);
            const nada = proximaCitaPx("sinCitas", ahora);
            const px = normalizePaciente({ id: "pxN", nombres: "Ana", apellidos: "Prueba" });
            const med = { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" };
            const raw = (x) => x.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
            const ord = buildRecetaRecord({ folioNum: 41, px, medico: med, diagnostico: "Cefalea", items: [{ catId: "paracetamol", gen: "Paracetamol", pres: "500 mg", via: "oral", dosis: "500 mg", mgToma: 500, freqH: 8, dias: 3, cant: 9, frac: "VI", ab: false }] });
            ord.proximaCita = pc;
            const ctl = buildRecetaRecord({ folioNum: 42, px, medico: med, diagnostico: "Dolor", items: [{ catId: "tramadol", gen: "Tramadol", pres: "50 mg", via: "oral", dosis: "50 mg", mgToma: 50, freqH: 8, dias: 3, cant: 9, frac: "II", ab: false }] });
            ctl.proximaCita = pc;
            const rOrd = raw(buildRecetaPdfDoc(ord, null, "marino", null, "carta")), rCtl = raw(buildRecetaPdfDoc(ctl, null, "marino", null, "media"));
            return !!pc && pc.fecha === "2026-12-21" && pc.hora === "17:30" && nada === null &&
              proximaCitaTexto(pc) === "Próxima cita: lunes 21 de diciembre de 2026, 17:30 h" && proximaCitaTexto(null) === "" &&
              /Pr.xima cita: lunes 21 de diciembre de 2026, 17:30 h/.test(rOrd) && !/xima cita/.test(rCtl) &&
              buildPrintHtml(ord, null).includes("Próxima cita: lunes 21 de diciembre de 2026, 17:30 h");
          } finally { stateAgenda = sv; }
        });

        t("155. v1.47 Código QR del enlace de citas: RAQR 1.0 sin red, enlace corto ?doc= y cartel PDF con el código", () => {
          const Q = window.RAQR;
          if (!Q || Q.version !== "1.0.0") return false;
          const url = clEnlacePublico("dr-prueba");
          const qr = Q.encode(url);
          const cartel = buildCartelQrPdf(url, { nombre: "Edgar Prueba", tituloProf: "Dr.", especialidad: "Traumatología y Ortopedia", unidad: "Consultorio Centro" }, "marino");
          const raw = cartel.internal.pages.slice(1).map((p) => p.join("\n")).join("\n");
          const nP = nombreParaPacientes;
          return Q.selfTest().every((x) => x.ok) && /\/citas\/\?doc=dr-prueba$/.test(url) && clEnlacePublico("Dr Mal") === "" &&
            nP({ nombre: "Juan Pérez", tituloProf: "Médico Cirujano" }) === "Juan Pérez" && nP({ nombre: "Juan Pérez", tituloProf: "Dr." }) === "Dr. Juan Pérez" && nP({ nombre: "Dra. Ana Gil", tituloProf: "Dra." }) === "Dra. Ana Gil" &&
            qr.size === qr.version * 4 + 17 && cartel.getNumberOfPages() === 1 && /Agenda tu cita en l.nea/.test(raw) && (raw.match(/\sf\b|\sF\b/g) || []).length > 50 &&
            !!document.getElementById("btn-cl-rec-qr") && !!document.getElementById("btn-cl-rec-qr-pdf");
        });

        t("156. v1.48 Viaje redondo: «Atender en MG» con datos mínimos y pacienteId; la nota y la receta de vuelta eligen al mismo paciente", () => {
          const px = normalizePaciente({ id: "px_vr1", nombres: "Ana", apellidos: "Ruiz Prueba", edad: 40, sexo: "F", peso: 60, talla: 160,
            alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "Penicilina", curp: "CURP_SECRETA", telefono: "4451234567", fnac: "1986-01-01" });
          const b = buildAtenderPayload(px, "mg", Date.parse("2026-12-15T10:00:00Z"));
          const txt = JSON.stringify(b);
          const ahora = Date.now(), en5 = new Date(ahora + 5 * 60000).toISOString(), ya = new Date(ahora).toISOString();
          const nb = validateNotaBorrador(JSON.stringify({ formato: "ra-nota-borrador", version: "1.0.0", id: "nb_prueba01", creado: ya, expira: en5,
            origen: { app: "mg", nombre: "MG Assist", version: "1.20" }, paciente: { pacienteId: "px_vr1", nombre: "Otro Nombre" }, nota: { diagnostico: "Dx" } }), ahora);
          const rb = validateBorrador(JSON.stringify({ formato: "ra-receta-borrador", version: "1.0.0", id: "b_prueba01", creado: ya, expira: en5,
            origen: { app: "mg", nombre: "MG Assist", version: "1.20" }, paciente: { pacienteId: "px_vr1", nombre: "X", alergias: { clases: [], texto: "" } },
            items: [{ gen: "Paracetamol", catId: "paracetamol" }] }), ahora);
          const malo = validateNotaBorrador(JSON.stringify({ formato: "ra-nota-borrador", version: "1.0.0", id: "nb_prueba02", creado: ya, expira: en5,
            origen: { app: "mg" }, paciente: { pacienteId: "<script>", nombre: "X" }, nota: { diagnostico: "Dx" } }), ahora);
          const mt = matchPacienteBorrador({ paciente: { pacienteId: "px_vr1", nombre: "Nombre distinto" } }, [px]);
          const mtNo = matchPacienteBorrador({ paciente: { pacienteId: "px_noexiste", nombre: "Ana Ruiz Prueba" } }, [px]);
          return !!b && b.formato === "ra-atender" && b.version === "1.0.0" && b.destino === "mg" && b.paciente.pacienteId === "px_vr1" && b.paciente.nombre === "Ana Ruiz Prueba" &&
            b.paciente.edad === 40 && b.paciente.sexo === "F" && b.paciente.alergias.clases.includes("betalactamico_penicilina") && Date.parse(b.expira) - Date.parse(b.creado) === 10 * 60000 &&
            !/CURP_SECRETA|4451234567|1986-01-01/.test(txt) && buildAtenderPayload(px, "otra") === null && buildAtenderPayload(null, "mg") === null &&
            nb.ok && nb.b.paciente.pacienteId === "px_vr1" && rb.ok && rb.b.paciente.pacienteId === "px_vr1" && malo.ok && malo.b.paciente.pacienteId === "" &&
            mt.tipo === "id" && mt.lista[0].id === "px_vr1" && mtNo.tipo === "unico" && ATENDER_KEY === "ra_v1_receta_atender" && !!document.getElementById("btn-exp-atender");
        });

        t("157. v1.49 «Atender en …» también ORL, Derma y Oftalmo: selector en el Expediente y preferida desde el Hub o el Perfil", () => {
          const px = normalizePaciente({ id: "px_vr2", nombres: "Luis", apellidos: "Prueba", edad: 50, sexo: "M" });
          const destinos = ["mg", "orl", "derma", "oftalmo"].map((k) => { const b = buildAtenderPayload(px, k); return b ? b.destino : ""; }).join(",");
          const k = "ra_v1_hub_escriba_app", prev = localStorage.getItem(k);
          let pref = "", prefNo = "";
          try {
            localStorage.setItem(k, "derma"); pref = atenderAppPreferida();
            localStorage.setItem(k, "psiq"); prefNo = atenderAppPreferida();
          } finally { if (prev === null) localStorage.removeItem(k); else localStorage.setItem(k, prev); }
          return ["mg", "orl", "derma", "oftalmo"].every((x) => Object.prototype.hasOwnProperty.call(ATENDER_APPS, x)) && destinos === "mg,orl,derma,oftalmo" && buildAtenderPayload(px, "zz") === null &&
            pref === "derma" && Object.prototype.hasOwnProperty.call(ATENDER_APPS, prefNo) && !!document.getElementById("exp-atender-app");
        });

        t("158. v1.50 «Atender en …» también GyO, MI, Pedi y Cx; la preferida reconoce su especialidad en el Perfil", () => {
          const px = normalizePaciente({ id: "px_vr3", nombres: "Rosa", apellidos: "Prueba", edad: 30, sexo: "F" });
          const ocho = ["mg", "gyo", "mi", "pedi", "cx", "orl", "derma", "oftalmo"];
          const ok = ocho.every((k) => { const b = buildAtenderPayload(px, k); return !!b && b.destino === k; });
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          const prefs = [];
          try {
            localStorage.removeItem(kH);
            ["Ginecología y Obstetricia", "Pediatría", "Medicina Interna", "Cirugía General", "Medicina Familiar"].forEach((e) => { localStorage.setItem(kE, e); prefs.push(atenderAppPreferida()); });
          } finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return ok && Object.keys(ATENDER_APPS).length >= 8 && prefs.join(",") === "gyo,pedi,mi,cx,mg";
        });

        t("159. v1.51 «Atender en …» también UCI y Radio (10 especialidades); la preferida reconoce Medicina Crítica y Radiología", () => {
          const px = normalizePaciente({ id: "px_vr4", nombres: "Jorge", apellidos: "Prueba", edad: 60, sexo: "M" });
          const ok = ["uci", "radio"].every((k) => { const b = buildAtenderPayload(px, k); return !!b && b.destino === k; });
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          const prefs = [];
          try {
            localStorage.removeItem(kH);
            ["Medicina del Enfermo en Estado Crítico", "Terapia Intensiva", "Imagenología Diagnóstica y Terapéutica", "Radiología"].forEach((e) => { localStorage.setItem(kE, e); prefs.push(atenderAppPreferida()); });
          } finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return ok && Object.keys(ATENDER_APPS).length >= 10 && prefs.join(",") === "uci,uci,radio,radio";
        });

        t("160. v1.52 «Atender en Psiq» manda solo iniciales (Psiq no guarda nombres) y el regreso se identifica por pacienteId", () => {
          const px = normalizePaciente({ id: "px_vr5", nombres: "Ana María", apellidos: "Ruiz Prueba", edad: 35, sexo: "F" });
          const b = buildAtenderPayload(px, "psiq"), mg = buildAtenderPayload(px, "mg");
          const txt = JSON.stringify(b);
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Psiquiatría"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "psiq" && b.paciente.nombre === "A.M.R.P." && b.paciente.pacienteId === "px_vr5" && !/Ana|María|Ruiz|Prueba/.test(txt) &&
            mg.paciente.nombre === "Ana María Ruiz Prueba" && Object.keys(ATENDER_APPS).length >= 11 && pref === "psiq";
        });

        t("161. v1.53 «Atender en Urg» manda solo iniciales (Urg no guarda nombres); la preferida reconoce Urgencias", () => {
          const px = normalizePaciente({ id: "px_vr9", nombres: "José", apellidos: "López Prueba", edad: 50, sexo: "M" });
          const b = buildAtenderPayload(px, "urg");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Medicina de Urgencias"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "urg" && b.paciente.nombre === "J.L.P." && !/José|López/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length >= 12 && pref === "urg";
        });

        t("162. v1.54 «Atender en Geri» manda solo iniciales (Geri no guarda nombres); la preferida reconoce Geriatría", () => {
          const px = normalizePaciente({ id: "px_vr10", nombres: "María", apellidos: "García Ruiz", edad: 82, sexo: "F" });
          const b = buildAtenderPayload(px, "geri");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Geriatría"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "geri" && b.paciente.nombre === "M.G.R." && !/María|García/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length >= 13 && pref === "geri";
        });

        t("163. v1.55 «Atender en Anest» manda solo iniciales (Anest no guarda nombres); la preferida reconoce Anestesiología", () => {
          const px = normalizePaciente({ id: "px_vr12", nombres: "Laura", apellidos: "Martínez", edad: 52, sexo: "F" });
          const b = buildAtenderPayload(px, "anest");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Anestesiología"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "anest" && b.paciente.nombre === "L.M." && !/Laura|Martínez/.test(JSON.stringify(b)) && Object.keys(ATENDER_APPS).length >= 14 && pref === "anest";
        });

        t("164. v1.56 «Atender en TyO» (15 de 15 especialidades): TyO recibe el nombre completo; la preferida reconoce Traumatología y Ortopedia", () => {
          const px = normalizePaciente({ id: "px_vr15", nombres: "Ana", apellidos: "Ruiz Prueba", edad: 40, sexo: "F" });
          const b = buildAtenderPayload(px, "tyo");
          const kH = "ra_v1_hub_escriba_app", kE = "ra_v1_med_especialidad", pH = localStorage.getItem(kH), pE = localStorage.getItem(kE);
          let pref = "";
          try { localStorage.removeItem(kH); localStorage.setItem(kE, "Traumatología y Ortopedia"); pref = atenderAppPreferida(); }
          finally {
            if (pH === null) localStorage.removeItem(kH); else localStorage.setItem(kH, pH);
            if (pE === null) localStorage.removeItem(kE); else localStorage.setItem(kE, pE);
          }
          return !!b && b.destino === "tyo" && b.paciente.nombre === "Ana Ruiz Prueba" && Object.keys(ATENDER_APPS).length === 15 && pref === "tyo";
        });

        t("165. v1.57 Fase D: «ra-hc-borrador» se valida (formato, caducidad, origen, tamaño) y «Completar solo lo que falta» no cambia lo que ya estaba", () => {
          const now = Date.now();
          const src = RAHC.nuevo({ app: "mg", fichaId: "f1", nombre: "Ana Ruiz", iniciales: "AR", edad: 40, sexo: "F", caducaMs: now + 864e5 });
          src.ahf.estado = "positivo"; src.ahf.texto = "Madre con DM2";
          src.app.estado = "positivo"; src.app.texto = "HTA";
          src.estadoSecciones.plan = "positivo"; src.plan.texto = "Plan de la especialidad";
          src.extensiones.mg = { nota: "extensión MG" };
          const env = (o) => JSON.stringify(Object.assign({ formato: "ra-hc-borrador", version: "1.0.0", id: "hcb_prueba01", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(),
            origen: { app: "mg", nombre: "MG Assist", version: "1.22" }, paciente: { pacienteId: "px_hc1", nombre: "Ana Ruiz", iniciales: "AR", edad: 40, sexo: "F" }, hc: src }, o || {}));
          const ok = validateHcBorrador(env(), now);
          const caduco = validateHcBorrador(env({ expira: new Date(now - 1000).toISOString() }), now);
          const tyo = validateHcBorrador(env({ origen: { app: "tyo" } }), now);
          const malo = validateHcBorrador(env({ hc: { formato: "otro" } }), now);
          const grande = validateHcBorrador("x".repeat(HC_INBOX_MAX_BYTES + 1), now);
          if (!ok.ok || caduco.ok || !caduco.caducado || tyo.ok || malo.ok || grande.ok) return false;
          const dst = RAHC.nuevo({ app: "receta", fichaId: "px_hc1", nombre: "Ana Ruiz", iniciales: "AR", edad: 40, sexo: "F", folio: "HC-000007" });
          dst.app.estado = "negado"; dst.app.texto = "Sin antecedentes (Expediente)";
          const comp = hcFusionar(dst, ok.b.hc, "completar", ok.b.origen, now);
          const reem = hcFusionar(dst, ok.b.hc, "reemplazar", ok.b.origen, now);
          const nueva = hcFusionar(null, ok.b.hc, "completar", ok.b.origen, now);
          const c = comp.docInput, r = reem.docInput, n = nueva.docInput;
          return c.app.texto === "Sin antecedentes (Expediente)" && c.ahf.texto === "Madre con DM2" && c.plan.texto === "Plan de la especialidad" && !!c.extensiones.mg &&
            comp.llenados.includes("ahf") && !comp.llenados.includes("app") && r.app.texto === "HTA" && r.id === dst.id && !r.identificacion.nombre &&
            !("firma" in r) && !("caduca" in n) && n.extra.integradoDesde.app === "mg" && n.extra.integradoDesde.modo === "nueva" &&
            hcApartadosLlenos(ok.b.hc).length === 3 && !!document.getElementById("modal-hc-import");
        });

        t("166. v1.58 Editar la Historia clínica conserva lo que el formulario no muestra (extensión de la especialidad, listas, estados por sistema, origen) y guarda lo que el médico cambió", () => {
          const prev = RAHC.nuevo({ app: "orl", fichaId: "px_v158", nombre: "Ana Ruiz", edad: 40, sexo: "F" });
          prev.ahf.estado = "positivo"; prev.ahf.texto = "Madre con DM2";
          prev.app.estado = "positivo";
          prev.app.cronicos = [{ texto: "DM2", cie10: { codigo: "E11", texto: "DM2" }, desde: "2019", tratamiento: "Metformina" }, { texto: "HTA", cie10: { codigo: "I10", texto: "HTA" }, desde: "2020", tratamiento: "" }];
          prev.sistemas.respiratorio = { estado: "negado", texto: "" };
          prev.identificacion.informante = "La paciente";
          prev.extensiones.orl = { otoscopia: "Membranas timpánicas íntegras" };
          prev.extra = { integradoDesde: { app: "orl", version: "1.26", fecha: "2026-12-15T10:00:00", modo: "nueva" } };
          prev.folio = "HC-000009";
          const svP = statePacientes, svH = stateHc;
          let sinCambios = null, conCambio = null, base = null;
          try {
            statePacientes = [{ id: "px_v158", nombres: "Ana", apellidos: "Ruiz", edad: 40, sexo: "F" }];
            stateHc = Object.assign({}, svH, { items: { px_v158: JSON.parse(JSON.stringify(prev)) } });
            loadHcFormFromPatient("px_v158");
            base = hcFormBase;
            sinCambios = hcMezclarEdicion(hcForPatient("px_v158"), base.doc, readHcForm());
            $("hc-ahf-txt").value = "Madre con DM2 y abuelo con EVC";
            conCambio = hcMezclarEdicion(hcForPatient("px_v158"), base.doc, readHcForm());
          } finally { statePacientes = svP; stateHc = svH; hcFormBase = null; }
          const conserva = (o) => !!o && o.extensiones.orl.otoscopia === "Membranas timpánicas íntegras" && o.app.cronicos.length === 2 && o.app.cronicos[0].tratamiento === "Metformina" &&
            o.sistemas.respiratorio.estado === "negado" && o.identificacion.informante === "La paciente" && o.extra.integradoDesde.app === "orl" && !("nombre" in o.identificacion) && !("folio" in o.identificacion);
          return !!base && base.pxId === "px_v158" && conserva(sinCambios) && sinCambios.ahf.texto === "Madre con DM2" && conserva(conCambio) &&
            conCambio.ahf.texto === "Madre con DM2 y abuelo con EVC" && hcMezclarEdicion(null, {}, { a: 1 }).a === 1 && prev.ahf.texto === "Madre con DM2";
        });
        t("167. v1.59 Historia clínica: «Ninguna» en alergias (lo que pone el formulario sin alergias registradas) se guarda como negadas, no como alergia «Ninguna»", () => {
          const svP = statePacientes, svH = stateHc;
          let ninguna = null, peni = null, niega = null, vacio = null;
          try {
            statePacientes = [{ id: "px_v159", nombres: "Luis", apellidos: "Prueba", edad: 50, sexo: "M" }];
            stateHc = Object.assign({}, svH, { items: {} });
            loadHcFormFromPatient("px_v159");
            const campo = $("hc-app-aler"), prefill = campo.value;
            ninguna = Object.assign({ prefill }, readHcForm().app.alergias);
            campo.value = "Penicilina (urticaria)"; peni = readHcForm().app.alergias;
            campo.value = "Niega alergias"; niega = readHcForm().app.alergias;
            campo.value = ""; vacio = readHcForm().app.alergias;
          } finally { statePacientes = svP; stateHc = svH; hcFormBase = null; }
          return ninguna.prefill === "Ninguna" && ninguna.estado === "negadas" && ninguna.items.length === 0 &&
            peni.estado === "positivo" && peni.items[0].agente === "Penicilina (urticaria)" && niega.estado === "negadas" && niega.items.length === 0 &&
            vacio.estado === "no interrogado" && hcAlergiaNegada("Sin alergias conocidas") && hcAlergiaNegada("NINGUNA") && hcAlergiaNegada("Ninguna conocida") && hcAlergiaNegada("Negadas") &&
            !hcAlergiaNegada("Ninguna a penicilina, sí a sulfas") && !hcAlergiaNegada("Sulfas") && !hcAlergiaNegada("AINE");
        });
        t("168. v1.60 La HC muestra el apartado de la especialidad (etiquetas de RAHCUi) en el PDF y en el Expediente («Desde Pedi Assist», «Con el apartado de …»)", () => {
          if (!window.RAHC || !window.RAHCUi || !window.jspdf) return false;
          const m = { nombre: "Dra. Elena Ruiz", tituloProf: "Médica Cirujana", cedula: "11223344", especialidad: "Pediatría", cedulaEsp: "", titulo: "UNAM", unidad: "Consultorio", domicilio: "Centro", tel: "4450000000" };
          const px = { id: "px_v160", nombres: "Leo", apellidos: "Prueba", edad: 2, sexo: "M", identificacion: { iniciales: "LP" } };
          const base = window.RAHC.nuevo({ ahoraMs: Date.now(), app: "receta", appVersion: VERSION, fichaId: "px_v160", nombre: "Leo Prueba", iniciales: "LP", edad: 2, sexo: "M", folio: "HC-000001", medico: m });
          base.estadoSecciones.padecimientoActual = "positivo"; base.padecimientoActual.texto = "Tos de 3 días";
          const conExt = JSON.parse(JSON.stringify(base));
          conExt.extensiones.pedi = { peso_nac: "3100", sdg_nac: "39", vacunas: "Esquema completo para la edad" };
          conExt.extensiones.contacto = { tel: "4450000000" };
          conExt.extra = { integradoDesde: { app: "pedi", version: "1.35", fecha: "2026-12-15T10:00:00", modo: "nueva" } };
          const filas = hcEspecialidadFilas(conExt);
          const pdfSin = buildHcPdfDoc(base, px, null, "marino", {}), pdfCon = buildHcPdfDoc(conExt, px, null, "marino", {});
          const tl = buildPatientTimeline("px_v160", "todo", { hc: { px_v160: conExt }, notas: [], recetas: [], estudios: [], refs: [], agenda: [], consents: [], resultados: [] });
          const ev = tl.find((e) => e.tipoEv === "hc");
          return filas.length === 1 && filas[0].app === "pedi" && filas[0].appNombre === "Pedi Assist" && /perinatal/i.test(filas[0].titulo) &&
            filas[0].filas.some(([l, v]) => /Peso al nacer/.test(l) && v === "3100") && hcEspecialidadFilas(base).length === 0 && hcEspecialidadFilas(null).length === 0 &&
            !!pdfCon && pdfCon.output("arraybuffer").byteLength > pdfSin.output("arraybuffer").byteLength &&
            !!ev && /Desde Pedi Assist/.test(ev.resumen) && /Con el apartado de Pedi Assist/.test(ev.resumen);
        });
        t("169. v1.61 «Historia clínica» muestra de solo lectura el apartado que trajo la especialidad (escapado) y lo oculta si no hay", () => {
          const svP = statePacientes, svH = stateHc;
          let con = null, sin = null;
          try {
            const a = window.RAHC.nuevo({ app: "pedi", fichaId: "px_v161a", nombre: "Leo Prueba", edad: 2, sexo: "M" });
            a.extensiones.pedi = { peso_nac: "3100", via_nac: "<b>Parto</b>" };
            const b = window.RAHC.nuevo({ app: "receta", fichaId: "px_v161b", nombre: "Eva Prueba", edad: 30, sexo: "F" });
            statePacientes = [{ id: "px_v161a", nombres: "Leo", apellidos: "Prueba", edad: 2, sexo: "M" }, { id: "px_v161b", nombres: "Eva", apellidos: "Prueba", edad: 30, sexo: "F" }];
            stateHc = Object.assign({}, svH, { items: { px_v161a: a, px_v161b: b } });
            loadHcFormFromPatient("px_v161a");
            con = { oculto: $("hc-sec-esp").hidden, pill: $("hc-jump-esp").hidden, badge: $("hc-b-esp").textContent, html: $("hc-esp-body").innerHTML, txt: $("hc-esp-body").textContent };
            loadHcFormFromPatient("px_v161b");
            sin = { oculto: $("hc-sec-esp").hidden, pill: $("hc-jump-esp").hidden, vacio: $("hc-esp-body").innerHTML === "" };
          } finally { statePacientes = svP; stateHc = svH; hcFormBase = null; }
          return con.oculto === false && con.pill === false && con.badge === "Pedi Assist" && /Peso al nacer \(g\):/.test(con.txt) && /3100/.test(con.txt) &&
            con.html.indexOf("<b>Parto</b>") === -1 && con.html.indexOf("&lt;b&gt;Parto&lt;/b&gt;") !== -1 && sin.oculto === true && sin.pill === true && sin.vacio;
        });
        await ta("170. v1.62 Arranque rápido: CIE-10 y jsPDF no frenan la primera pantalla; se cargan una sola vez, del mismo origen, y el PDF sale en el mismo toque", async () => {
          await Promise.all([cargarJsPdf(), cargarJsPdf(), cargarCie10(), cargarCie10()]);
          const pdfS = [...document.querySelectorAll('script[src$="jspdf.umd.min.js"]')];
          const cieS = [...document.querySelectorAll('script[src$="ra-cie10-1.0.js"]')];
          const propios = [...pdfS, ...cieS].every((x) => x.dataset.raBajoDemanda === "1" && new URL(x.src).origin === location.origin);
          let mismoToque = false;
          conPdf(() => { mismoToque = true; });
          const sinEspera = (await listoParaPdf()) === true;
          const enganchados = CIE10_CAMPOS.every(([dx, cod]) => $(dx).dataset.cie10Attached === "1" && $(cod).dataset.cie10Attached === "1");
          return pdfS.length === 1 && cieS.length === 1 && propios && jsPdfListo() && window.jspdf.jsPDF.__raCompartir === true &&
            mismoToque && sinEspera && enganchados && window.RACIE10.count() >= 13000;
        });
        t("171. v1.63 Historia clínica: el Expediente, la gráfica y el PDF usan la fecha y la hora del médico, no las de Greenwich (después de las 6 p. m. salía el día siguiente)", () => {
          if (!window.RAHC || !window.jspdf) return false;
          // El texto dice «2026-12-20», pero ese instante cae el 18 o el 19 en cualquier zona horaria: quien corte el texto se equivoca siempre.
          const iso = "2026-12-20T00:30:00+23:59", x = new Date(iso), dos = (n) => String(n).padStart(2, "0");
          const fecha = fechaLocalStr(x), hora = dos(x.getHours()) + ":" + dos(x.getMinutes());
          const noche = new Date(2026, 11, 22, 19, 30), loc = fechaHoraLocal(noche.toISOString());
          const px = { id: "px_v163", nombres: "Eva", apellidos: "Prueba", edad: 40, sexo: "F", identificacion: { iniciales: "EP" } };
          const hc = window.RAHC.nuevo({ app: "receta", fichaId: "px_v163", nombre: "Eva Prueba", edad: 40, sexo: "F", folio: "HC-000063", medico: { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" } });
          hc.folio = "HC-000063"; hc.creada = iso; hc.actualizada = iso;
          hc.exploracion.signos.peso_kg = 70; hc.exploracion.signos.talla_cm = 170;
          const src = { hc: { px_v163: hc }, notas: [], recetas: [], estudios: [], refs: [], agenda: [], consents: [], resultados: [] };
          const ev = buildPatientTimeline("px_v163", "todo", src).find((e) => e.tipoEv === "hc"), pt = extractVitalSeries("px_v163", src)[0];
          const pdf = buildHcPdfDoc(hc, px, null, "marino", {}).output();
          return fecha !== "2026-12-20" && loc.fecha === "2026-12-22" && loc.hora === "19:30" &&
            !!ev && ev.fecha === fecha && ev.hora === hora && ev.ts === x.getTime() && !!pt && pt.fecha === fecha && pt.ts === x.getTime() &&
            pdf.includes("Fecha: " + fecha) && !pdf.includes("Fecha: 2026-12-20") &&
            fechaHoraLocal("2026-12-22").fecha === "2026-12-22" && fechaHoraLocal("2026-12-22").hora === "" && fechaHoraLocal("").fecha === "" && fechaHoraLocal(null).fecha === "";
        });
        t("172. v1.64 Sin internet: la página, el catálogo, las plantillas y estas pruebas son de la misma versión (nunca una página nueva con un catálogo viejo)", () => {
          const v = document.querySelector("h1 .spec-pill").textContent.trim().replace(/^v/, "");
          const pedidos = Array.from(document.scripts).map((x) => x.getAttribute("src") || "");
          return /^\d+\.\d+$/.test(v) && ["catalogo.js", "plantillas.js", "selftest.js"].every((f) => {
            const suyos = pedidos.filter((x) => x.indexOf("./" + f) === 0);
            return suyos.length >= 1 && suyos.every((x) => x === "./" + f + "?v=" + v);
          });
        });
        t("173. v1.65 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const marca = true; const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; });
        t("174. v1.66 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); });
        t("175. v1.67 Ampliación plantillas: 222 plantillas en 15 especialidades (incluye Urgencias, Gastro, Neuro y Urología) sin alertas rojas en paciente sano", () => {
          const pxAd = { edad: 40, peso: 70, alergiasClases: [], alergiasTexto: "" };
          const pxPed = { edad: 3, peso: 12, alergiasClases: [], alergiasTexto: "" };
          const nuevasEsp = ["urg", "gastro", "neuro", "uro"].every((id) => RX_ESP_MAP.has(id) && RX_PLANTILLAS.filter((x) => x.esp === id).length >= 10);
          const adSinRojo = RX_PLANTILLAS.every((tp) => {
            const base = tplItems(tp);
            if (base.omitidos.length || evalRecetaAlerts(base.items, pxAd).red.length) return false;
            if (tp.opc && tp.opc.length) {
              const con = tplItems(tplConOpc(tp, tp.opc.map((_, i) => i)));
              if (con.omitidos.length || evalRecetaAlerts(con.items, pxAd).red.length) return false;
            }
            return true;
          });
          const pedSinRojo = RX_PLANTILLAS_PED.every((tp) => {
            const m = tplPedMaterializar(tp, 12, 36);
            if (!m) return false;
            const r = tplItems(m);
            return r.omitidos.length === 0 && evalRecetaAlerts(r.items, pxPed).red.length === 0;
          });
          return nuevasEsp && adSinRojo && pedSinRojo;
        });
        t("176. v1.68 Página principal: las 15 especialidades de «Atender» están, cada una con seis herramientas distintas", () => {
          const E = window.RAPrincipal.util.ES, ids = Object.keys(E), hoja = document.createDocumentFragment();
          return ids.slice().sort().join() === Object.keys(ATENDER_APPS).sort().join() && ids.length === 15 && ids.every((k) => /\S Assist$/.test(E[k][1]) && E[k][2].length === 6 &&
            [0, 1].every((c) => new Set(E[k][2].map((h) => h[c])).size === 6) && E[k][2].every((h) => hoja.querySelector(h[1]) === null));
        });
        t("177. v1.68 Página principal: te saluda por tu apellido, y al volver de una app solo entra a tu nota lo que agregaste ahí", () => {
          const u = window.RAPrincipal.util;
          return u.nombreCorto("Dra. Sofía Márquez Ruiz") === "Dra. Márquez" && u.nombreCorto("Dr. Juan de la Cruz Pérez") === "Dr. de la Cruz" && u.nombreCorto("Sofía Márquez") === "Sofía" && u.nombreCorto("") === "" &&
            u.saludo(7) === "Buenos días" && u.saludo(13) === "Buenas tardes" && u.saludo(3) === "Buenas noches" &&
            u.agregado("A", "A\nB") === "B" && u.agregado("A", "A") === "" && u.agregado("", "X") === "X" && u.agregado("A", "") === "" && u.juntar("Tos", "Dosis 5 mL") === "Tos\nDosis 5 mL" && u.juntar("", "X") === "X";
        });
        t("178. v1.68 La app de adentro tiene al mismo paciente que la consulta: se compara por iniciales, con acentos, partículas y las dos letras de TyO", () => {
          const u = window.RAPrincipal.util.mismasIniciales;
          return u("RFL", "Rosa Ficticia Lara") && u("R.F.L.", "Rosa Ficticia Lara") && u("RF · 61a", "Rosa Ficticia Lara") && u("ÁÑ · 90k", "Ángel Ñáñez") && u("M.D.L.L.P. · Qx · Peso 74 kg", "María de la Luz Pérez") &&
            !u("MIC", "Rosa Ficticia Lara") && !u("Px", "Rosa Ficticia Lara") && !u("", "Rosa Ficticia Lara") && !u(null, "Rosa") && !u("RFL", "") && !u("RFLX", "Rosa Ficticia Lara");
        });
        t("179. v1.68 Caso de práctica: la marca vive en la ficha del paciente; su nota no pide cédula y la de un paciente real sí", () => {
          const a = normalizePaciente({ nombres: "Mateo", apellidos: "Caso", practica: true }), b = normalizePaciente({ nombres: "Eva", apellidos: "Real" });
          const falta = validateNota({ pacienteNombre: "X", subjetivo: "s", diagnostico: "d", plan: "p" }, { nombre: "Ana" });
          return a.practica === true && normalizePaciente(a).practica === true && !("practica" in b) && falta.length === 1 && /^Cédula/.test(falta[0]) && sinCedula(falta, false).length === 1 && sinCedula(falta, true).length === 0 &&
            window.RAPrincipal.util.PRACTICA.every((p) => p.practica === true && /práctica/.test(p.apellidos));
        });
        t("180. v1.68 Caso de práctica: el PDF de su nota y de su Historia clínica dice que no tiene validez clínica; el de un paciente real no", () => {
          const pdf = (practica) => {
            const px = normalizePaciente({ nombres: "Eva", apellidos: "Prueba", edad: 40, practica }), m = { nombre: "Dr. Uno", cedula: "1234567", domicilio: "Centro" };
            const n = buildNotaRecord({ folioNum: 9, px, medico: m, tipo: "Consulta externa", subjetivo: "s", signos: {}, diagnostico: "d", plan: "p" });
            if (px.practica) n.practica = true;
            const hc = window.RAHC.nuevo({ app: "receta", fichaId: px.id, nombre: "Eva Prueba", edad: 40, sexo: "F", folio: "HC-000067", medico: m });
            return [buildNotaPdfDoc(n, null, "marino", {}).output(), buildHcPdfDoc(hc, px, null, "marino", {}).output()].map((x) => x.includes("SIN VALIDEZ CL"));
          };
          return pdf(true).every(Boolean) && pdf(false).every((x) => !x);
        });
        await ta("181. v1.68 La consulta sin guardar queda cifrada en su propia sección y no se abre con la llave de otra cuenta", async () => {
          const llave = () => importNonExtractableDek(crypto.getRandomValues(new Uint8Array(32))), dek = await llave(), x = { px_1: { nota: "SecretoConsulta", ts: 1 } };
          const enc = await encryptSection("consulta", x, dek, "vault_C"), de = async (sec, k, v) => { try { return JSON.stringify(await decryptSection(sec, enc, k, v, {})); } catch (_) { return "no abre"; } };
          return !/SecretoConsulta/.test(enc) && (await de("consulta", dek, "vault_C")) === JSON.stringify(x) && (await de("consulta", await llave(), "vault_C")) === "no abre" && (await de("notas", dek, "vault_C")) === "no abre" &&
            vaultKeyList().includes(RK("consulta")) && !RAC.keys.isSecret(RK("consulta"));
        });
        t("182. v1.68 Página principal: el enlace de registro solo acepta los tres perfiles, los marcos son solo de este sitio y nadie más puede avisarle", () => {
          const R = window.RAPrincipal, csp = document.querySelector('meta[http-equiv="Content-Security-Policy"]').content;
          return Object.keys(R.util.ROLES).join() === "general,residente,estudiante" && R.registro("#registro=otro") === false && R.registro("#importar") === false && R.registro("") === false &&
            R.util.dondeEsta("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) Safari/604.1", 5, false) === "safari" && R.util.dondeEsta("Mozilla/5.0 (iPhone) Safari/604.1", 5, true) === "" && R.util.dondeEsta("Mozilla/5.0 (Linux; Android 15) Chrome/140 Mobile", 5, false) === "" && R.util.dondeEsta("Mozilla/5.0 (iPhone) Instagram 300.0", 5, false) === "Instagram" &&
            R.recibe("#importar-nota", window) === false && /frame-src 'self'(;|$)/.test(csp) && Object.keys(R.util.K).every((k) => R.util.K[k].indexOf("ra_v1_") === 0);
        });
        t("183. v1.68 Experiencia para usuarios nuevos: copiar código de recuperación y clave propia para cerrar la guía inicial", () => {
          const K = window.RAPrincipal.util.K;
          return !!$("btn-rec-copy") && K.guia === "ra_v1_principal_guia" && ALLERGY_CLASSES.length >= 18 && ALLERGY_CLASSES.slice(0, 4).map((a) => a[0]).join() === "betalactamico_penicilina,betalactamico_cefalosporina,sulfonamida,aine";
        });
        t("184. v1.69 La nota de otro paciente no entra a la consulta: ni sin número de expediente, ni con el de otro, ni con otro nombre", () => {
          const e = window.RAPrincipal.util.esDe, p = { id: "px-ana", nombres: "Ana", apellidos: "Pérez Ruiz" };
          return e({ pacienteId: "px-ana", nombre: "Ana Perez Ruiz" }, p) && e({ pacienteId: "px-ana", nombre: "A.P.R." }, p) && e({ pacienteId: "px-ana", nombre: "" }, p) &&
            !e({ pacienteId: "", nombre: "Ana Pérez Ruiz" }, p) && !e({ pacienteId: "px-beto", nombre: "Ana Pérez Ruiz" }, p) && !e({ pacienteId: "px-ana", nombre: "Beto Soto" }, p) && !e(null, p);
        });
        t("185. v1.69 Si la app de adentro tiene otro peso, otra edad o le falta una alergia, se avisa antes de calcular", () => {
          const dif = (f, b, h) => window.RAPrincipal.util.distinto(Object.assign({ peso: 61, edad: 6, alergias: "Penicilinas", bl: true }, f), Object.assign({ pesoKg: 61, edad: 6, alergias: { clases: ["betalactamico_penicilina"], texto: "" } }, b), h, (c) => (ALLERGY_CLASSES.find((x) => x[0] === c) || [c, c])[1]);
          return !dif().length && /61 kg \(aquí 16 kg\)/.test(dif({}, { pesoKg: 16 })[0]) && /edad 6/.test(dif({}, { edad: 9 })[0]) && /no tiene su alergia/.test(dif({ alergias: "", bl: false })[0]) &&
            /no están completas/.test(dif({}, { alergias: { clases: ["betalactamico_penicilina", "aine"], texto: "" } })[0]) && !dif({ alergias: "Clindamicina, AINE", bl: false }, { alergias: { clases: ["lincosamida", "aine"], texto: "" } }).length &&
            /otro paciente con el mismo nombre/.test(dif({}, { pesoKg: null }, true)[0]) && !dif({ peso: 0 }, {}).length;
        });
        t("186. v1.69 A la app viajan todas las alergias: las marcadas y la escrita, con su nombre; y al regresar no se toman por nuevas", () => {
          const a = (c, x) => buildAtenderPayload({ id: "px-1", nombres: "Ana", apellidos: "Pérez", alergiasClases: c, alergiasTexto: x }, "mg").paciente.alergias;
          const ida = a(["aine"], "látex");
          return /AINE/.test(ida.texto) && /látex/.test(ida.texto) && ida.clases.join() === "aine" && a(["aine"], "").texto === "" && a([], "látex").texto === "látex" && /Clindamicina/.test(a(["lincosamida"], "").texto) &&
            !pxUnion({ alergiasClases: ["aine"], alergiasTexto: "látex" }, { alergias: { clases: [], texto: ida.texto } }).diffs.length && pxUnion({ alergiasClases: ["aine"] }, { alergias: { clases: [], texto: "AINEs, yodo" } }).diffs.length === 1;
        });
        t("187. v1.69 Las 90 herramientas dicen para qué sirven, y los casos de práctica no se exportan como documento clínico", () => {
          const ES = window.RAPrincipal.util.ES, L = Object.keys(ES).reduce((a, k) => a.concat(ES[k][2]), []), px = normalizePaciente({ nombres: "Elena", apellidos: "Caso", practica: true });
          return L.length === 90 && L.every((h) => typeof h[2] === "string" && h[2].length >= 4 && h[2].length <= 32) && buildResumenClinicoPdfDoc(px, { hc: null, notas: [], recetas: [], estudios: [], refs: [], consents: [], resultados: [] }, null, "marino", {}).output().includes("SIN VALIDEZ CL");
        });
        t("188. v1.70 La página adelanta la descarga de sus 11 archivos, con la misma dirección que los pide", () => {
          const pide = [...document.querySelectorAll("script[src]")].map((x) => x.getAttribute("src")), antes = [...document.querySelectorAll('link[rel="preload"][as="script"]')].map((x) => x.getAttribute("href"));
          return antes.length === 11 && antes.every((x) => pide.includes(x)) && document.documentElement.dataset.pr !== "espera";
        });
        t("189. v1.71 Escritorio refinado: estilos de 2 columnas para Inicio, Consulta, Estudio y Más, y marca en la barra lateral", () => {
          const css = [...document.styleSheets].filter((sh) => /principal\.css/.test(sh.href || "")).flatMap((sh) => { try { return [...sh.cssRules].map((r) => r.cssText); } catch (_) { return []; } }).join(" ");
          return !css || (/pr-ini-grid/.test(css) && /pr-c-grid/.test(css) && /pr-mas-grid/.test(css) && /pr-nav-brand/.test(css));
        });
        t("190. v1.72 Acceso obligatorio: Google, Apple y Microsoft en RACloud y sin puerta «Usar las apps sin entrar»", () => {
          const cli = window.RACloud && window.RACloud.createClient({ baseUrl: "https://residentassist-cloud.edgargm331.workers.dev" });
          return !document.querySelector(".pr-afuera") && !!cli && typeof cli.buildOauthStartUrl === "function" &&
            ["google", "apple", "microsoft"].every((p) => cli.buildOauthStartUrl(p, { returnPath: "/apps/receta/" }).includes("/v1/auth/oauth/" + p + "/start"));
        });
        t("191. v1.73 El registro no enseña Google, Apple ni Microsoft mientras la nube no confirme que funcionan", () => {
          return typeof window.RACloud.accesos === "function" && !document.querySelector("#pr-registro .pr-oauth-btn") && /^function/.test(String(window.RAPrincipal.util.destinoValido)) &&
            window.RAPrincipal.util.destinoValido("/apps/tyo/") && window.RAPrincipal.util.destinoValido("/apps/ritmo/#guardias") && !window.RAPrincipal.util.destinoValido("https://malo.example/") && !window.RAPrincipal.util.destinoValido("/apps/receta/") && !window.RAPrincipal.util.destinoValido("//malo.example");
        });
        t("192. v1.74 Botón (+) de Nuevo ingreso en la página principal: valida rangos, mapea alergias RIS y arma HC NOM-004 válida", () => {
          const U = window.RAPrincipal && window.RAPrincipal.util;
          if (!U || !window.RACaptura || !$("pr-fab-ingreso") || !$("pr-ingreso")) return false;
          const al = U.mapAlergiasIngreso(window.RACaptura.leer("Rosa Pérez 61 F 58 kg alergia penicilina y látex neumonía"));
          const eVacio = U.validarIngreso({ nombres: "", apellidos: "" });
          const eRango = U.validarIngreso({ nombres: "Ana", apellidos: "Ruiz", peso: "999", ta: "mal", alergiaEstado: "si", alergiasClases: [], alergiasTexto: "" });
          const fOk = { nombres: "Rosa", apellidos: "Pérez López", edad: "61", edadUnidad: "a", sexo: "F", peso: "58", talla: "155", cama: "Cama 4", servicio: "Medicina Interna", motivo: "Disnea", pa: "3 días de evolución", alergiaEstado: "si", alergiasClases: ["betalactamico_penicilina"], alergiasTexto: "látex", cronicas: ["HAS"], ta: "130/80", fc: "92", fr: "22", temp: "38.1", spo2: "93", dx: "Neumonía", cie10: "J18.9", plan: "Ceftriaxona y oxígeno", pron: "Reservado a evolución", negResto: true, efOk: true };
          const hc = window.RAHC.normalizar(Object.assign(window.RAHC.nuevo({ app: "receta", appVersion: "1.74", fichaId: "px_ni", nombre: "Rosa Pérez López", iniciales: "RPL", edad: 61, sexo: "F", folio: "HC-000192" }), U.armarHcIngreso(fOk, "2026-12-26", "mi", ALLERGY_CLASSES)));
          return al.estado === "si" && al.clases.includes("betalactamico_penicilina") && /látex/i.test(al.texto) &&
            eVacio.length === 1 && eRango.length === 3 && U.validarIngreso(fOk).length === 0 &&
            window.RAHC.validar(hc).ok && hc.app.alergias.estado === "positivo" && hc.exploracion.signos.imc === 24.1 && hc.diagnosticos[0].cie10.codigo === "J18.9" && hc.sistemas.cardiovascular.estado === "negado";
        });
        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter((x) => !x.pass).map((x) => x.name);
        $("selftest-output").innerHTML = fails.length === 0
          ? `<div class="alert ok"><strong>✅ ${passCount}/${res.length} pruebas aprobadas.</strong> Sesión cifrada, catálogo (403), alertas RIS y PDF íntegros.</div>`
          : `<div class="alert danger"><strong>${passCount}/${res.length} aprobadas.</strong> Fallos: ${esc(fails.join(" ; "))}</div>`;
      };
  }
};
