/* GERI · autodiagnóstico determinístico de Resident Assist (apps/geri/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["geri"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
        ["55. v1.10 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
        ["54. v1.9: en teléfono la etiqueta del título muestra solo la versión y no se corta", () => { const h = document.querySelector("h1"), pre = h && h.querySelector(".pill-pre"); if (!pre) return false; const chica = matchMedia("(max-width: 430px)").matches, oculto = getComputedStyle(pre).display === "none"; return chica ? oculto && h.scrollWidth <= h.clientWidth + 1 : !oculto; }],
        ["53. v1.8: guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, BLOQUEADO en rojo, POR PRECISAR resaltado; el texto original no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-proto-box")],
        ["01. Barthel 100 = Independiente", () => GERI.calcBarthel([10,5,10,5,10,10,10,15,15,10]).cat === "Independiente"],
        ["02. Barthel 75 = Dependencia leve", () => GERI.calcBarthel([10,5,5,5,10,10,5,10,10,5]).cat === "Dependencia leve"],
        ["03. Barthel 50 = Dependencia moderada", () => GERI.calcBarthel([5,0,5,5,10,10,5,5,5,0]).cat === "Dependencia moderada"],
        ["04. Barthel 30 = Dependencia severa", () => GERI.calcBarthel([5,0,5,0,5,5,5,5,0,0]).cat === "Dependencia severa"],
        ["05. Barthel 15 = Dependencia total", () => GERI.calcBarthel([5,0,0,0,5,5,0,0,0,0]).cat === "Dependencia total"],
        ["06. Lawton 8/8 = Independiente AIVD", () => GERI.calcLawton(8).cat === "Independiente AIVD"],
        ["07. Lawton 2/8 = Dependencia severa AIVD", () => GERI.calcLawton(2).lvl === "danger"],
        ["08. Katz 6/6 = Grado A", () => GERI.calcKatz(6).grade === "A"],
        ["09. Katz 0/6 = Grado G", () => GERI.calcKatz(0).grade === "G"],
        ["10. FRAIL 0 = Robusto", () => GERI.calcFRAIL(0).cat === "Robusto"],
        ["11. FRAIL 2 = Prefrágil", () => GERI.calcFRAIL(2).cat === "Prefrágil"],
        ["12. FRAIL 3 = Frágil", () => GERI.calcFRAIL(3).cat === "Frágil"],
        ["13. CFS 6 flexibiliza HbA1c y PA", () => GERI.calcCFS(6).lvl === "danger" && GERI.calcCFS(6).targets.includes("sin depender de la HbA1c")],
        ["14. MNA-SF 13 = Normal", () => GERI.calcMNASF(13).lvl === "ok"],
        ["15. MNA-SF 9 = Riesgo desnutrición", () => GERI.calcMNASF(9).lvl === "warn"],
        ["16. MNA-SF 6 = Desnutrición", () => GERI.calcMNASF(6).lvl === "danger"],
        ["17. SARC-F 4 = Alta sospecha sarcopenia", () => GERI.calcSARCF(4).lvl === "danger"],
        ["18. SARC-F 2 = Bajo riesgo sarcopenia", () => GERI.calcSARCF(2).lvl === "ok"],
        ["19. Mini-Cog 2/5 = Tamizaje positivo", () => GERI.calcMiniCog(2, 0).positive === true],
        ["20. Mini-Cog 4/5 = Negativo", () => GERI.calcMiniCog(2, 2).positive === false],
        ["21. Pfeiffer ajusta escolaridad baja (-1 error)", () => GERI.calcPfeiffer(3, "low").adj === 2 && GERI.calcPfeiffer(3, "low").cat === "Intacto"],
        ["22. GDS-15 3 = Normal; 7 = Leve", () => GERI.calcGDS15(3).lvl === "ok" && GERI.calcGDS15(7).lvl === "warn"],
        ["23. GDS-15 10 = Moderada; 13 = Grave", () => GERI.calcGDS15(10).cat.includes("moderada") && GERI.calcGDS15(13).cat.includes("grave")],
        ["24. TUG 14s = Alto riesgo caídas", () => GERI.calcTUG(14).lvl === "danger"],
        ["25. Morse 50 = Alto riesgo caídas", () => GERI.calcMorse(50).lvl === "danger"],
        ["26. Braden 12 = Alto riesgo UPP", () => GERI.calcBraden(12).lvl === "danger"],
        ["27. ACB Difenhidramina (3) + Quetiapina (1) = 4 peligro", () => GERI.calcACB([{ acb: 3, name: "Difenhidramina", beers: "Beers" }, { acb: 1, name: "Quetiapina", beers: "" }]).total === 4 && GERI.calcACB([{ acb: 3, name: "Dif", beers: "x" }]).lvl === "danger"],
        ["28. CKD-EPI 2021 mujer 80a Cr 1.0 en rango 50–62", () => { const v = GERI.calcCKDEPI2021(80, "F", 1.0).egfr; return v >= 50 && v <= 62; }],
        ["29. Cockcroft-Gault hombre 80a Cr 1.0 70kg = 58.3", () => Math.abs(GERI.calcCockcroftGault(80, "M", 1.0, 70) - 58.3) < 0.2],
        ["30. 4AT >=4 = Posible delirium", () => GERI.calc4AT(4, 0, 0, 4).lvl === "danger" && GERI.calc4AT(0, 0, 0, 0).lvl === "ok"],
        ["31. CAM positivo requiere 1+2 y (3 o 4)", () => GERI.calcCAM(true, true, true, false) === true && GERI.calcCAM(true, false, true, true) === false],
        ["32. Ortogeriatría TFG 22 ajusta Enoxaparina a 20 mg", () => GERI.calcOrtoCadera(20, 22, "Intertrocantérica", "Ninguna", true, false).tvp.includes("20 mg")],
        ["33. Ortostatismo caída PAS 22 mmHg = Positivo", () => GERI.calcOrtostatismo(142, 80, 120, 76, 3).positive === true && GERI.calcOrtostatismo(130, 80, 122, 76, 3).positive === false],
        ["34. Hipernatremia mujer ACT 0.45 y hombre ACT 0.50", () => GERI.calcHipernatremia(154, 60, "F", 100, 20, 8).act === 27 && GERI.calcHipernatremia(154, 60, "M", 100, 20, 8).act === 30],
        ["35. Hipernatremia tope corrección nunca excede 8 mEq/L/24h", () => GERI.calcHipernatremia(160, 60, "F", 100, 20, 14).safeCap === 8],
        ["36. Loeb EGO alterado sin síntomas ni sepsis = Alerta NO ABx", () => GERI.calcLoeb({ sonda: false, ego: true, disuria: false, fiebre: false, urg: false, supra: false, hema: false, delir: false, qFr: false, qPas: false, qMent: false }).noAbxAlert === true],
        ["37. Candado Receta Parkinson BLOQUEA Haloperidol", () => GERI.evalRxSafety([{ key: "haloperidol" }], { tfg: 65, peso: 65, parkinson: true, fragil: false }).blockedCount === 1],
        ["38. Candado Renal bloquea Metformina <30 e Ibuprofeno <60", () => GERI.evalRxSafety([{ key: "metformina" }, { key: "ibuprofeno" }], { tfg: 25, peso: 65, parkinson: false, fragil: false }).blockedCount === 2],
        ["39. Candado Paracetamol frágil avisa tope 2,000 mg/d + Labs HbA1c <7.0 frágil", () => {
          const rx = GERI.evalRxSafety([{ key: "paracetamol" }], { tfg: 65, peso: 46, parkinson: false, fragil: true });
          const lb = GERI.evalLabsGeri({ fragil: true, a1c: 6.4 });
          return rx.alerts.some((a) => a.msg.includes("2,000")) && lb.alerts.some((a) => a.lvl === "danger" && a.msg.includes("SOBRETRATAMIENTO"));
        }],
        ["40. Controlados cantidad en letra + Detector PII", () => GERI.numALetras(1) === "UNA" && GERI.numALetras(14) === "CATORCE" && GERI.numALetras(30) === "TREINTA" && GERI.detectPII("CURP ABCD800101HDFRRL01").includes("CURP")],
        ["41. v1.1: datos propios (ra_v1_geri_*), perfil, puente y rol compartidos; respaldo 600,000", () => {
          const d = raDoctorMerge({ nombre: "Viejo", esp: "Geriatría" }, { ra_v1_med_nombre: "Dra. Nueva", ra_v1_med_cedula: "1234567", ra_v1_med_titulo: "" });
          const r1 = raRolGeri({ cada: 3, inicio: "2026-12-01", nombre: "A-C" });
          const r2 = raRolMergeGeri({ nombre: "A-C", turno: "N" }, { start: "2026-12-05", freq: 5, sede: "Piso", hora: "08:00" });
          return KEYS.PX_LIST === "ra_v1_geri_px_list" && KEYS.HIST === "ra_v1_geri_hist" && KEYS.ROL === "ra_v1_rol" &&
            d.nombre === "Dra. Nueva" && d.cedula === "1234567" && d.esp === "Geriatría" && !("uni" in d) &&
            r1.freq === 3 && r1.start === "2026-12-01" && raRolGeri({}) === null &&
            r2.cada === 5 && r2.inicio === "2026-12-05" && r2.pattern === 5 && r2.turno === "N" && r2.nombre === "A-C" &&
            RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;
        }],
        ["42. v1.2: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
          const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
          const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }],
        ["43. v1.3: Usa el núcleo RACore 1.0 (rol, bridge.text/headers, crypto y formato geri-v1)", () => {
          if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
          const r1 = raRolGeri({ cada: 5, inicio: "2026-12-01", sede: "Piso 3", hora: "07:00" });
          const r2 = raRolMergeGeri({ nombre: "A-C" }, { start: "2026-12-05", freq: 6, sede: "U", hora: "08:00" });
          const d = { text: "t", candidates: [{ content: { parts: [{ text: "c0" }] } }] };
          const d2 = { candidates: [{ content: { parts: [{ text: "c0" }, { text: "c1" }] } }] };
          const h = RACore.bridge.headers("tok-1234567890abcdef", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "geriatria", specialtyHeader: "X-RA-Specialty" });
          const env = RACore.backup.formats["geri-v1"].pack({ iter: 600000, salt: "s", iv: "i", ct: "c" });
          const un = RACore.backup.formats["geri-v1"].unpack(env);
          const dk = deriveAesKey("prueba-ra", new Uint8Array(16), 1000); dk.catch(() => {});
          return r1.freq === 5 && r1.start === "2026-12-01" && raRolGeri({}) === null &&
            r2.cada === 6 && r2.inicio === "2026-12-05" && r2.pattern === 6 && r2.anchor === "2026-12-05" &&
            RACore.bridge.text(d, { order: "text", parts: "first" }) === "t" &&
            RACore.bridge.text(d2, { order: "text", parts: "first" }) === "c0" &&
            h["X-RA-Token"] === "tok-1234567890abcdef" && h["X-RA-Specialty"] === "geriatria" &&
            env.format === "ra_v1_aes_gcm_256" && un.iter === 600000 && un.ct === "c" &&
            bytesToB64(b64ToBytes("QUJD")) === "QUJD" && dk instanceof Promise;
        }],
        ["44. v1.3: modo seguro sin núcleo — escalas VGI (Barthel, Cockcroft-Gault) siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
          const sv = RAC, realFetch = window.fetch, llamadas = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            RAC = null;
            raMigrateLegacy();
            let lanzaRol = false; try { raRolMergeGeri(null, { start: "2026-12-02", freq: 4 }); } catch (_) { lanzaRol = true; }
            let lanzaB64 = false; try { bytesToB64(new Uint8Array([1])); } catch (_) { lanzaB64 = true; }
            callWorkerAI({ prompt: "x" }).catch(() => {});
            deriveAesKey("p", new Uint8Array(16), 1000).catch(() => {});
            const bart = GERI.calcBarthel([10, 5, 10, 5, 10, 10, 10, 15, 15, 10]);
            const cg = GERI.calcCockcroftGault(80, "M", 1.0, 70);
            return lanzaRol && lanzaB64 && llamadas.length === 0 && raRolGeri({ cada: 3, inicio: "2026-12-01" }) === null &&
              bart.cat === "Independiente" && Math.abs(cg - 58.3) < 0.2;
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["45. v1.4: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (y imageBase64 queda intacto)", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. Barthel 60/100";
            callWorkerAI({ task: "polish_note", prompt: t }).catch(() => {});
            callWorkerAI({ task: "vision", prompt: t, imageBase64: "QUJDREVGRw==", imageMimeType: "image/jpeg" }).catch(() => {});
            const todo = bodies.join("|").toLowerCase();
            return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) &&
              bodies[0].indexOf("Barthel 60/100") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1 &&
              bodies[1].indexOf("QUJDREVGRw==") !== -1;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["46. v1.4: bloqueo — residuo fuerte no envía nada y la vista previa no tiene botón Enviar", () => {
          const realFetch = window.fetch, bodies = [], bloq = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            ["Familiar al 55 00 00 00 00, Barthel 60/100", "12345678901234"].forEach((t) => {
              const r = aiPrepare([t]); bloq.push(!!r && r.blocked === true && r.ok === false && r.text[0] === "");
              callWorkerAI({ task: "polish_note", prompt: t }).catch(() => {});
            });
            const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
            aiPreview(aiPrepare(["Familiar al 55 00 00 00 00"]));
            const sinEnviar = $("btn-ai-preview-send").style.display === "none" && /Quedó un dato que identifica al paciente/.test($("ai-preview-body").textContent);
            $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen); $("btn-ai-preview-send").style.display = "";
            return bodies.length === 0 && bloq.every(Boolean) && sinEnviar;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["47. v1.4: negativo clínico — «Barthel 60/100, TFG 42 mL/min, CAM negativo, Madre: DM2» llega intacto y la vista previa escapa el HTML", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "Barthel 60/100, TFG 42 mL/min, CAM negativo, Madre: DM2";
            const r = aiPrepare([t]);
            callWorkerAI({ task: "polish_note", prompt: t }).catch(() => {});
            const modal = $("modal-ai-preview"), hadOpen = modal.classList.contains("open");
            aiPreview(aiPrepare(["<img src=x onerror=1> CURP XEXX010101HNEXXXA4"]));
            const html = $("ai-preview-body").innerHTML, escOk = html.indexOf("<img") === -1 && html.indexOf("&lt;img") !== -1 && html.indexOf('<mark class="ai-mark">[CURP]</mark>') !== -1;
            $("btn-ai-preview-cancel").click(); modal.classList.toggle("open", hadOpen);
            return !!r && r.ok && r.text[0] === t && r.redactions.length === 0 && bodies.length === 1 && bodies[0].indexOf(t) !== -1 && escOk;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["48. v1.4: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
          const sv = RAC, realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            RAC = null;
            const a = aiPrepare(["Barthel 60/100"]); callWorkerAI({ prompt: "Barthel 60/100" }).catch(() => {});
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect } };
            const b = aiPrepare(["Barthel 60/100"]); callWorkerAI({ prompt: "Barthel 60/100" }).catch(() => {});
            const toastB = $("toast").textContent;
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
            const c = aiPrepare(["Barthel 60/100"]); callWorkerAI({ prompt: "Barthel 60/100" }).catch(() => {});
            return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
              Array.from(document.scripts).some((s) => /core\/ra-core-1\.2\.js$/.test(s.getAttribute("src") || ""));
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["49. v1.5: clasificación LGS art. 226 — tramadol y clonazepam Grupo II (ya no II/III ni III)", () => {
          const tr = DRUG_CATALOG.tramadol, cl = DRUG_CATALOG.clonazepam;
          return tr.ctrl === "Grupo II" && cl.ctrl === "Grupo II" && !/II\/III/.test(cl.pres) && !/II\/III/.test(cl.ctrl) &&
            Object.keys(DRUG_CATALOG).every((k) => !DRUG_CATALOG[k].ctrl || DRUG_CATALOG[k].ctrl === "Grupo II");
        }],
        ["50. v1.6: borrador al Recetario solo con lista blanca (sin cuidador, cama, folio, CURP ni nota) y ficha solo si coincide con el paciente impreso", () => {
          const fi = { id: "px_t", ini: "M.G.R.", cama: "Cama 12", edad: 80, sexo: "F", peso: 58, tfg: 45, cuidador: "Ana Cuidadora", alergias: "Sulfas y AINEs", dx: "Osteoporosis", curp: "XXXX450304MGTRRR00", folio: "EXP-88123", nota: "texto de nota" };
          const px = { nombre: "M.G.R.", edad: 80, peso: 58, tfg: 45, dx: "Osteoporosis", parkinson: false, fragil: true };
          const b = raBuildBorrador({ px: px, ficha: fi, items: [{ key: "alendronato", dosis: DRUG_CATALOG.alendronato.dosis, dias: 28, cant: 1 }], indic: "" });
          if (!b) return false;
          const s = JSON.stringify(b), pk = Object.keys(b.paciente).sort().join(","), c = b.paciente.alergias.clases;
          const otra = raBuildBorrador({ px: Object.assign({}, px, { nombre: "OTRO" }), ficha: fi, items: [{ key: "alendronato", dosis: "x", dias: 1, cant: 1 }], indic: "" });
          return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
            !/Ana Cuidadora|Cama 12|XXXX450304|EXP-88123|texto de nota|"cuidador"|"cama"|"curp"|"folio"|"nota"/.test(s) &&
            b.paciente.nombre === "M.G.R." && b.paciente.sexo === "F" && b.paciente.tfg === 45 && b.paciente.pesoKg === 58 && b.paciente.edad === 80 &&
            c.indexOf("sulfonamida") >= 0 && c.indexOf("aine") >= 0 && otra.paciente.sexo === "" && otra.paciente.alergias.texto === "" &&
            b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "geri" && b.origen.version === RA_APP_VERSION &&
            b.indicaciones === RX_IND_DEFAULT && Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
        }],
        ["51. v1.6: items del borrador iguales a lo impreso (posología, duración, surtir, grupo), catId solo si existe, Beers/ACB en alertasOrigen y sin envío con candado o vacía", () => {
          const its = [{ key: "peg", dosis: DRUG_CATALOG.peg.dosis, dias: 30, cant: 2 }, { key: "tramadol", dosis: DRUG_CATALOG.tramadol.dosis, dias: 7, cant: 1 }, { key: "difenhidramina", dosis: "EVITAR", dias: 3, cant: 1 }, { key: "quetiapina", dosis: "12.5 mg", dias: 14, cant: 1 }];
          const px = { nombre: "[NO REFERIDO]", edad: 80, peso: 60, tfg: 65, dx: "[NO REFERIDO]", parkinson: false, fragil: false };
          const b = raBuildBorrador({ px: px, ficha: null, items: its, indic: "" });
          if (!b || b.items.length !== 4) return false;
          const iguales = its.every((it, i) => {
            const x = b.items[i], d = DRUG_CATALOG[it.key];
            return x.origenKey === it.key && x.gen === d.name && x.pres === d.pres && x.dosis === it.dosis && x.dias === it.dias && x.cant === it.cant &&
              x.sig === it.dosis + " · Duración: " + it.dias + " días · Surtir: " + it.cant + " (" + GERI.numALetras(it.cant) + ") envase(s)" &&
              x.grupoOrigen === (d.ctrl ? "II" : "") && x.mgToma === 0 && x.freqH === 0;
          });
          return iguales && b.items[0].catId === "" && b.items[1].catId === "tramadol" && b.items[0].unidad === "envases" && b.paciente.nombre === "" && b.diagnostico.texto === "" &&
            b.alertasOrigen.some((a) => /CARGA ANTICOLIN/.test(a) && a.indexOf("⛔") === 0) && b.alertasOrigen.some((a) => /Beers 2023/.test(a)) &&
            raBuildBorrador({ px: Object.assign({}, px, { parkinson: true }), ficha: null, items: [{ key: "haloperidol", dosis: "x", dias: 3, cant: 1 }] }) === null &&
            raBuildBorrador({ px: Object.assign({}, px, { tfg: 25 }), ficha: null, items: [{ key: "ibuprofeno", dosis: "x", dias: 3, cant: 1 }] }) === null &&
            raBuildBorrador({ px: px, ficha: null, items: [] }) === null &&
            raRecetarioEnabled([{ key: "peg" }]) === true && raRecetarioEnabled([{ key: "peg", _blocked: true }]) === false && raRecetarioEnabled([]) === false;
        }],
        ["52. v1.7: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", () => {
          const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
          const card = cs(".card"), nav = cs(".bottom-nav");
          const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
          const ancho = window.matchMedia("(min-width: 1080px)").matches;
          return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav &&
            (ancho || (parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) && (gold === "#d6a540" || gold === "#b7862c");
        }],
        ["56. v1.11: sin TFG capturada no hay candado renal verde («candado renal no evaluado»), la receta no imprime «TFG:» y ortogeriatría no propone 40 mg; con TFG 25 sigue 20 mg", () => {
          const px0 = { tfg: null, peso: 65, parkinson: false, fragil: false };
          const its = ["metformina", "gabapentina", "ibuprofeno", "alendronato", "memantina"].map((k) => ({ key: k }));
          const r0 = GERI.evalRxSafety(its, px0);
          const ren = r0.alerts.filter((a) => a.msg.includes("candado renal no evaluado: capture la TFG"));
          const r1 = GERI.evalRxSafety([{ key: "metformina" }, { key: "ibuprofeno" }], { tfg: 25, peso: 65, parkinson: false, fragil: false });
          const r2 = GERI.evalRxSafety([{ key: "metformina" }], { tfg: "", peso: 65, parkinson: false, fragil: false });
          const o0 = GERI.calcOrtoCadera(20, null, "Intertrocantérica", "Ninguna", true, false);
          const o1 = GERI.calcOrtoCadera(20, "", "Intertrocantérica", "Ninguna", true, false);
          const o2 = GERI.calcOrtoCadera(20, 25, "Intertrocantérica", "Ninguna", true, false);
          const o3 = GERI.calcOrtoCadera(20, 60, "Intertrocantérica", "Ninguna", true, false);
          return ren.length === 5 && ren.every((a) => a.lvl === "warn") && r0.blockedCount === 0 &&
            r1.blockedCount === 2 && r2.alerts.some((a) => a.msg.includes("no evaluado")) &&
            raTfgLinea(null) === "" && raTfgLinea("") === "" && raTfgLinea(0) === "" && raTfgLinea(45) === " | TFG: 45 mL/min" &&
            !/40 mg/.test(o0.tvp + o0.tvpSub + o0.notes.join(" ")) && o0.tvp.includes("Capture la TFG") && !/40 mg/.test(o1.tvp) &&
            o2.tvp.includes("20 mg") && o3.tvp.includes("40 mg");
        }],
        ["57. v1.11 fix1: la nota «Verifique la TFG» aparece solo con TFG de ficha guardada y válida (no con vacío, 0 ni captura manual) y existe junto a los campos de ficha y receta", () => {
          const a = $("rx-px-tfg-nota"), b = $("px-in-tfg-nota");
          return raTfgNotaVisible(true, 60) === true && raTfgNotaVisible(true, "") === false && raTfgNotaVisible(true, 0) === false && raTfgNotaVisible(false, 60) === false &&
            !!a && !!b && a.textContent.indexOf("Verifique la TFG") === 0 && b.textContent.indexOf("valor de relleno") > 0;
        }],
        ["58. v1.12 (fila 63): el nombre capturado se pasa como dato conocido al filtro de la IA (sale como iniciales) y la foto exige el aviso de recorte/privacidad antes de enviarse", () => {
          const k = raAiKnownFrom("Juan Pérez García"), k0 = raAiKnownFrom("[NO REFERIDO]"), k1 = raAiKnownFrom("  ");
          const r = RAC.pii.prepareForAi(["Paciente Juan Pérez García con caídas recurrentes."], { profile: "ra-estricto", known: k });
          const m = $("modal-vision-crop"), w = m && m.querySelector(".vision-warn");
          return k.nombre.length === 1 && k.nombre[0] === "Juan Pérez García" && k0.nombre.length === 0 && k1.nombre.length === 0 &&
            r.ok === true && r.text[0].indexOf("Pérez") === -1 && r.text[0].indexOf("Juan") === -1 && r.text[0].indexOf("caídas recurrentes") > 0 &&
            !!w && /Antes de enviar/.test(w.textContent) && /nombre, expediente, CURP/.test(w.textContent) &&
            !!$("vis-no-pii") && $("btn-vis-run").hasAttribute("disabled");
        }],
        ["59. v1.13 (fila 64): tramadol máx. 400 mg/día; > 75 años 300 mg/día; TFG < 30: c/12 h y máx. 200 mg/día; sin TFG sigue «candado renal no evaluado»", () => {
          const L = (e, t) => GERI.tramadolLimite(e, t);
          const msg = (px) => GERI.evalRxSafety([{ key: "tramadol" }], px).alerts.map((a) => a.msg).join(" | ");
          const a60 = msg({ edad: 70, tfg: 60, peso: 65 }), a80 = msg({ edad: 80, tfg: 60, peso: 65 }), a25 = msg({ edad: 80, tfg: 25, peso: 65 }), an = msg({ edad: 80, tfg: null, peso: 65 });
          return L(70, 60).maxDia === 400 && L(75, 60).maxDia === 400 && L(76, 60).maxDia === 300 && L(70, 29).maxDia === 200 && L(70, 29).cada12h === true &&
            L(80, 25).maxDia === 200 && L(80, null).maxDia === 300 && L(70, null).maxDia === 400 && L(80, 30).maxDia === 300 &&
            /En este paciente: máx\. 400 mg\/día/.test(a60) && /En este paciente: > 75 años: máx\. 300 mg\/día/.test(a80) &&
            /En este paciente: TFG < 30 mL\/min: c\/12 h, máx\. 200 mg\/día/.test(a25) && /candado renal no evaluado/.test(an) &&
            /Máx\. 400 mg\/día; > 75 años: máx\. 300 mg\/día; TFG < 30 mL\/min: c\/12 h, máx\. 200 mg\/día/.test(DRUG_CATALOG.tramadol.dosis);
        }],
        ["60. v1.14 (filas 71 y 72): quetiapina ACB 3; tramadol ACB 2 con POR PRECISAR y sin «Fracción III» (Grupo II); metas HbA1c/PA por CFS (ADA 2026, AHA/ACC 2025); protocolos con guía y año", () => {
          const q = DRUG_CATALOG.quetiapina, tr = DRUG_CATALOG.tramadol, cl = DRUG_CATALOG.clonazepam;
          const aq = GERI.evalRxSafety([{ key: "quetiapina" }], { tfg: 65, peso: 65 }).alerts.map((a) => a.msg).join(" | ");
          const chipQ = document.querySelector('.vgi-acb-chk[data-name="Quetiapina"]'), chipT = document.querySelector('.vgi-acb-chk[data-name="Tramadol"]');
          const c2 = GERI.calcCFS(2).targets, c4 = GERI.calcCFS(4).targets, c7 = GERI.calcCFS(7).targets;
          const lb = GERI.evalLabsGeri({ fragil: true, a1c: 6.4 }).alerts.map((a) => a.msg).join(" | ");
          const cen = Array.from(document.querySelectorAll(".ref-text")).filter((e) => e.textContent.indexOf("CENETEC") >= 0);
          return q.acb === 3 && /CARGA ANTICOLINÉRGICA ALTA \(ACB = 3\)/.test(aq) && !!chipQ && chipQ.dataset.acb === "3" && /ACB 3/.test(chipQ.parentNode.textContent) &&
            tr.acb === 2 && /ACB 2\): POR PRECISAR/.test(tr.beers) && !!chipT && chipT.dataset.acb === "2" && /POR PRECISAR/.test(chipT.dataset.beers) &&
            !/Fracción/.test(tr.pres + cl.pres) && tr.ctrl === "Grupo II" && cl.ctrl === "Grupo II" &&
            /7\.0–7\.5 %/.test(c2) && /130\/80/.test(c2) && /ADA 2026 sec\. 13/.test(c2) && /AHA\/ACC 2025/.test(c2) &&
            /HbA1c < 8\.0 %/.test(c4) && /individualizar/.test(c4) &&
            /sin depender de la HbA1c/.test(c7) && /evitar hipoglucemia/.test(c7) && !/8\.0–8\.5|150\/90/.test(c7) && /SOBRETRATAMIENTO/.test(lb) && !/7\.5–8\.5/.test(lb) &&
            Object.keys(PROTOCOLS).length === 8 && Object.keys(PROTOCOLS).every((k) => /\nGuía: AGS Beers 2023 · STOPP\/START v3 2023 · GPC CENETEC del tema \(clave y año: POR PRECISAR\)/.test(PROTOCOLS[k].text)) &&
            /HELP \(Inouye, 1999\)/.test(PROTOCOLS.delirium.text) && cen.length >= 1 && cen.every((e) => /POR PRECISAR/.test(e.textContent));
        }],
        ["61. v1.14 fix1: tramadolLimite con edad o TFG vacías pide capturar (no dice «máx. 400 mg/día» en este paciente); protocolo UPP cita EPUAP/NPIAP/PPPIA 2025", () => {
          const L = (e, t) => GERI.tramadolLimite(e, t).msg;
          const vac = [L("", 60), L(null, 60), L(70, ""), L(70, null), L("", ""), L(undefined, undefined)];
          const msg = (px) => GERI.evalRxSafety([{ key: "tramadol" }], px).alerts.map((a) => a.msg).join(" | ");
          return vac.every((m) => /^Capture edad y TFG: > 75 años máx\. 300 mg\/día; TFG < 30 c\/12 h máx\. 200 mg\/día\.$/.test(m)) &&
            L(70, 60) === "máx. 400 mg/día." && L(80, 60) === "> 75 años: máx. 300 mg/día." && /^TFG < 30/.test(L(70, 25)) &&
            /En este paciente: Capture edad y TFG/.test(msg({ edad: "", tfg: 60, peso: 65 })) && !/En este paciente: máx\. 400/.test(msg({ edad: "", tfg: 60, peso: 65 })) &&
            /EPUAP\/NPIAP\/PPPIA, guía internacional 4\.ª ed\. \(2025\)/.test(PROTOCOLS.upp.text) && !/NPIAP \(año/.test(PROTOCOLS.upp.text);
        }],
        ["62. v1.15 Escriba clínico: RAScribe montado, botón visible en Notas y adaptador de Geriatría con 4 esferas VGI", () => {
          return !!window.RAScribe && !!raScribeCtrl && !!document.querySelector("#nota-scribe-host .ras-launch") && GERI_SCRIBE_ADAPTER.specialty === "geriatria" && GERI_SCRIBE_ADAPTER.campos.length === 4;
        }],
        ["63. v1.15 Escriba writeField: vitales existentes en #n-ta no se pisan con agregar; nota y esfera funcional se agregan sin borrar lo previo", () => {
          const prevTa = $("n-ta").value, prevFc = $("n-fc").value, prevNota = $("nota-input").value, prevFunc = $("vgi-esf-funcional").value;
          try {
            $("n-ta").value = "135/80";
            $("n-fc").value = "";
            raScribeWrite("n-ta", "110/70", "agregar");
            raScribeWrite("n-fc", "78", "agregar");
            const okSv = $("n-ta").value === "135/80" && $("n-fc").value === "78";
            $("nota-input").value = "Motivo previo.";
            raScribeWrite("nota-input", "Evolución geriátrica estable.", "agregar");
            const okNota = $("nota-input").value.includes("Motivo previo.") && $("nota-input").value.includes("Evolución geriátrica estable.");
            $("vgi-esf-funcional").value = "Barthel 85";
            raScribeWrite("vgi-esf-funcional", "Usa bastón", "agregar");
            const okFunc = $("vgi-esf-funcional").value.includes("Barthel 85") && $("vgi-esf-funcional").value.includes("Usa bastón");
            return okSv && okNota && okFunc;
          } finally {
            $("n-ta").value = prevTa;
            $("n-fc").value = prevFc;
            $("nota-input").value = prevNota;
            $("vgi-esf-funcional").value = prevFunc;
            updateNotaInputMeta();
          }
        }],
        ["64. v1.15 Escriba pendientes y purga: addPendientes respeta tope 30 en la ficha activa y purge limpia sessionStorage", () => {
          const prevList = JSON.parse(JSON.stringify(state.pxList));
          const prevId = state.pxActiveId;
          const prevSess = (() => { try { return sessionStorage.getItem("ra_v1_geri_scribe_pend"); } catch (_) { return null; } })();
          try {
            if (!getActivePx()) {
              const tmp = { id: "px_test_scribe", ts: Date.now(), ini: "T.S.", cama: "1", edad: 80, sexo: "F", peso: 60, tfg: 55, cuidador: "", cfs: 4, alergias: "", dx: "", parkinson: false, pendientes: [] };
              state.pxList.push(tmp);
              state.pxActiveId = tmp.id;
            }
            const px = getActivePx();
            px.pendientes = [];
            const batch = Array.from({ length: 40 }, (_, i) => "Pendiente geri test " + (i + 1));
            raScribeAddPend(batch);
            const okTope = Array.isArray(px.pendientes) && px.pendientes.length === 30;
            sessionStorage.setItem("ra_v1_geri_scribe_pend", JSON.stringify(["x"]));
            raScribePurge();
            const okPurge = sessionStorage.getItem("ra_v1_geri_scribe_pend") === null;
            return okTope && okPurge;
          } finally {
            state.pxList = prevList;
            state.pxActiveId = prevId;
            lsSet(KEYS.PX_LIST, state.pxList);
            if (prevId) localStorage.setItem(KEYS.PX_ACTIVE, prevId);
            else localStorage.removeItem(KEYS.PX_ACTIVE);
            try {
              if (prevSess === null) sessionStorage.removeItem("ra_v1_geri_scribe_pend");
              else sessionStorage.setItem("ra_v1_geri_scribe_pend", prevSess);
            } catch (_) {}
          }
        }],
        ["65. v1.15 Escriba adaptador Geriatría: reglas anti-invención y candado Parkinson/haloperidol presentes", () => {
          const rTxt = GERI_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
          const fTxt = GERI_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
          return GERI_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("parkinson") && rTxt.includes("haloperidol") && fTxt.includes("beers");
        }]        ,
        ["66. v1.16 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
          const dxEl = $("n-dx"), taEl = $("n-ta"), fcEl = $("n-fc"), plEl = $("n-plan"), inEl = $("nota-input"), outEl = $("nota-output"), efEl = $("n-ef");
          const pDx = dxEl.value, pTa = taEl.value, pFc = fcEl.value, pPl = plEl.value, pIn = inEl.value, pOut = outEl.value, pEf = efEl.value;
          const prevL = state.pxList, prevId = state.pxActiveId;
          try {
            dxEl.value = "Delirium hipoactivo (F05.9)";
            taEl.value = "128/74"; fcEl.value = "78";
            inEl.value = "Somnolencia vespertina"; outEl.value = ""; efEl.value = "";
            plEl.value = "Medidas no farmacológicas HELP";
            const b = raBuildNotaInboxPayload();
            dxEl.value = ""; inEl.value = ""; plEl.value = ""; state.pxList = []; state.pxActiveId = null;
            const emptyRes = raBuildNotaInboxPayload();
            return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
              /^nb_/.test(b.id) && b.origen.app === "geri" && b.nota.diagnostico === "Delirium hipoactivo" &&
              b.nota.cie10 === "F05.9" && b.nota.signos.ta === "128/74" && b.nota.signos.fc === "78" &&
              (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
          } finally {
            dxEl.value = pDx; taEl.value = pTa; fcEl.value = pFc; plEl.value = pPl; inEl.value = pIn; outEl.value = pOut; efEl.value = pEf;
            state.pxList = prevL; state.pxActiveId = prevId;
          }
        }],
        ["67. v1.16 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", () => {
          const dxEl = $("n-dx"), inEl = $("nota-input");
          const pDx = dxEl.value, pIn = inEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
          try {
            sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            dxEl.value = "Fragilidad clínica";
            inEl.value = "Valoración geriátrica integral";
            raSendNotaToExpediente();
            const m = $("modal-receta-envio");
            const isOpen = m.classList.contains("open");
            const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
            $("btn-receta-envio-cancel").click();
            const closed = !m.classList.contains("open");
            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; inEl.value = pIn;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }],
        ["68. v1.17 Escriba E3: GERI_SCRIBE_ADAPTER.notas son cadenas y raScribeKnown incluye cama/cuidador de ficha activa", () => {
          const prevL = state.pxList, prevId = state.pxActiveId;
          try {
            const tmp = { id: "px_k17", ini: "M.G.R.", cama: "Cama 304", cuidador: "Rosa Pérez", edad: 82, sexo: "F", peso: 58, tfg: 50, cfs: 4, alergias: "" };
            state.pxList = [tmp]; state.pxActiveId = "px_k17";
            const k = raScribeKnown();
            const opts = Array.from(document.querySelectorAll(".ras-select option"));
            return Array.isArray(GERI_SCRIBE_ADAPTER.notas) && GERI_SCRIBE_ADAPTER.notas.length === 4 &&
              GERI_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
              opts.every((o) => !String(o.textContent || "").includes("[object Object]")) &&
              k.folio.includes("Cama 304") && k.extra.includes("Rosa Pérez");
          } finally {
            state.pxList = prevL; state.pxActiveId = prevId;
          }
        }],
        ["69. v1.17 Escriba E3: raScribeWrite('n-ta', ..., 'insertar') protege TA previa y 'reemplazar' la actualiza", () => {
          const el = $("n-ta"), prev = el.value;
          try {
            el.value = "132/78";
            raScribeWrite("n-ta", "110/70", "insertar");
            const kept = el.value === "132/78";
            raScribeWrite("n-ta", "110/70", "reemplazar");
            const repOk = el.value === "110/70";
            return kept && repOk;
          } finally {
            el.value = prev;
          }
        }],
        ["70. v1.18 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18, botón Escuchar y consentimiento previo sin grabación activa", () => {
          if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribeCtrl) return false;
          const r = RAScribe.selfTest(RAC);
          if (r.length !== 20 || !r.every((x) => x.pass)) return false;
          try {
            raScribeCtrl.open();
            const bAudio = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => /Escuchar/.test(x.textContent || ""));
            const noRec0 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
            if (bAudio) bAudio.click();
            const box = document.querySelector(".ras-consent-box");
            const hasConsent = !!box && /Consentimiento previo/.test(document.querySelector(".ras-bg.open").textContent || "");
            const noRec1 = !Array.from(document.querySelectorAll(".ras-bg.open button")).some((x) => /Detener y transcribir/.test(x.textContent || ""));
            const bCan = Array.from(document.querySelectorAll(".ras-bg.open button")).find((x) => x.textContent === "Cancelar");
            if (bCan) bCan.click();
            return !!bAudio && noRec0 && hasConsent && noRec1;
          } finally { raScribeCtrl.close(); }
        }],
        ["71. v1.18 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
          const okW = RAScribe.validateTranscribeResponse({ text: "Barthel 80/100", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
          const badG = RAScribe.validateTranscribeResponse({ text: "Barthel 80/100", model: "gemini-2.5-flash" }).ok === false;
          const badE = RAScribe.validateTranscribeResponse({ text: "Barthel 80/100", model: "" }).ok === false;
          const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "geriatria", 0, 1);
          return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "geriatria";
        }],
        ["72. v1.18 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al reemplazar", () => {
          const el = $("n-ta"), prev = el.value;
          try {
            el.value = "132/78";
            const refused = raScribeWrite("n-ta", "110/70", "insertar") === false && el.value === "132/78";
            const accepted = raScribeWrite("n-ta", "110/70", "reemplazar") === true && el.value === "110/70";
            const emptyRef = raScribeWrite("n-ta", "", "reemplazar") === false;
            return refused && accepted && emptyRef;
          } finally { el.value = prev; }
        }],
        ["73. v1.18 Escriba 1.1: buildRequest sin audio/inlineData, callWorkerAI pasa AbortController.signal y purge limpia sin localStorage audio", () => {
          const br = RAScribe.buildRequest("Consentimiento verbal: sí. Barthel 80", { adapter: GERI_SCRIBE_ADAPTER, core: RAC });
          const brJson = JSON.stringify(br);
          const ac = new AbortController();
          const realFetch = window.fetch;
          const sUrl = localStorage.getItem("ra_v1_proxy_url"), sTok = localStorage.getItem("ra_v1_proxy_token");
          let gotSig = null;
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");
            localStorage.setItem("ra_v1_proxy_token", "tok-prueba-1234567890");
            window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
            callWorkerAI({ prompt: "Barthel 80" }, { signal: ac.signal }).catch(() => {});
          } finally {
            window.fetch = realFetch;
            if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);
            if (sTok === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", sTok);
          }
          raScribePurge();
          const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
          return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
        }],
        ["74. v1.19 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
          if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
          const res = window.RAHCUi.selfTest(window.RAHC);
          return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
        }],
        ["75. v1.19 Historia Clínica NOM-004: perfil geri VGI valida documento y resume cognición en exploración", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "geri" }), "geri", { cognitiva: "4AT 0", funcional: "Barthel 90/100" }, window.RAHC);
          const d = getDocProfile();
          const med = { nombre: d.nombre || "", cedula: d.cedula || "", titulo: d.uni || "", especialidad: d.esp || "", domicilio: d.dom || "" };
          const txt = window.RAHCUi.buildTexto(doc, med, "geri", window.RAHC);
          return window.RAHC.validar(doc).ok === true && doc.exploracion.neurologico.indexOf("4AT 0") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("Barthel 90/100") !== -1;
        }],
        ["76. v1.19 Historia Clínica NOM-004: clave ra_v1_geri_hc y buildPrintHtml escapa HTML", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "geri" }), "geri", { notas: "<script>alert(1)<\/script>Valoración VGI" }, window.RAHC);
          const d = getDocProfile();
          const med = { nombre: d.nombre || "", cedula: d.cedula || "", titulo: d.uni || "", especialidad: d.esp || "", domicilio: d.dom || "" };
          const h = window.RAHCUi.buildPrintHtml(doc, med, "geri", window.RAHC);
          return KEYS.HC === "ra_v1_geri_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
        }],
        ["77. v1.20 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
          const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
          return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
        }],
        ["78. v1.20 Study Link 1.0: catálogo geri (4 temas) y sugerencia «Polifarmacia Beers STOPP»", () => {
          const topics = window.RAStudyLink.getTopics("geri");
          const m = window.RAStudyLink.matchContext("geri", "Polifarmacia Beers STOPP");
          return topics.length === 4 && !!m && m.slug === "polifarmacia-criterios-beers-stopp" && window.RAStudyLink.buildHref("geri", m.slug) === "../study/#mod=geri&tema=polifarmacia-criterios-beers-stopp";
        }],
        ["79. v1.20 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
          const ls0 = JSON.stringify(localStorage);
          try {
            raStudyLink.open();
            const bg = $("ra-study-modal");
            const lnk = $("ra-study-suggested-link");
            const href = lnk ? (lnk.getAttribute("href") || "") : "";
            const isOpen = !!(bg && bg.classList.contains("open"));
            raStudyLink.close();
            const isClosed = !(bg && bg.classList.contains("open"));
            return isOpen && isClosed && /^\.\.\/study\/#mod=geri&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
          } finally { raStudyLink.close(); }
        }],
        ["80. v1.21 Inicio minimalista: compactación < 860 px activa, bandera PARKINSON/LEWY y TFG de la ficha nunca recortadas", () => {
          const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-vgi \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
          const lbl = $("kpi-px-lbl"), prev = lbl ? lbl.textContent : "";
          let entero = false;
          if (lbl) { lbl.textContent = "TFG sin capturar · CFS sin capturar · PARKINSON/LEWY"; entero = lbl.scrollHeight <= lbl.clientHeight + 1; lbl.textContent = prev; }
          return rule && entero && !!$("btn-hero-nota") && document.querySelectorAll("#tab-vgi .quick-3 .q3").length === 3;
        }],
        ["81. v1.22 Nota segura: cambiar de paciente limpia diagnóstico, plan, receta y escalas ACB/Barthel (recuperable), Fin de guardia no deja copia y el Expediente no toma el dx de la ficha", () => {
          const ctl = Array.from(document.querySelectorAll("input, select, textarea")), ctlPrev = ctl.map((el) => [el.value, el.checked]);
          const sScores = state.lastScores;
          const sL = state.pxList, sA = state.pxActiveId, sRx = state.rxItems, sU = raNotaUltimoPx, sI = raNotaUltimoIni, sPrev = raNotaPrev;
          try {
            const base = { edad: 80, sexo: "F", peso: 60, cfs: 4, tfg: 60, cama: "" };
            state.pxList = [Object.assign({}, base, { id: "ra-t-a", ini: "A.A.", dx: "Dx de prueba ficha" }), Object.assign({}, base, { id: "ra-t-b", ini: "B.B.", dx: "" })];
            state.pxActiveId = "ra-t-a"; raNotaUltimoPx = "ra-t-a"; raNotaUltimoIni = "A.A.";
            $("n-dx").value = ""; $("nota-input").value = "Caída de prueba.";
            state.rxItems = [{ key: Object.keys(DRUG_CATALOG)[0] }];
            const b = raBuildNotaInboxPayload();
            const sinDx = !!b && b.nota.diagnostico === "";
            state.pxActiveId = "ra-t-b"; syncActivePxToUI();
            const limpio = $("nota-input").value === "" && $("n-dx").value === "" && state.rxItems.length === 0 && !state.lastScores.acb && !!raNotaPrev && raNotaPrev.px === "A.A." && raNotaPrev.rx.length === 1 && !!$("btn-nota-recuperar");
            raNotaPurgar();
            return sinDx && limpio && raNotaPrev === null;
          } finally {
            state.pxList = sL; state.pxActiveId = sA; state.rxItems = sRx; raNotaUltimoPx = null;
            syncActivePxToUI();
            ctl.forEach((el, k) => { const [v, c] = ctlPrev[k]; if (el.value !== v || el.checked !== c) { el.value = v; el.checked = c; el.dispatchEvent(new Event("change", { bubbles: true })); el.dispatchEvent(new Event("input", { bubbles: true })); } });
            state.lastScores = sScores;
            renderRx();
            raNotaUltimoPx = sU; raNotaUltimoIni = sI; raNotaPrev = sPrev; raNotaOrigenRender();
          }
        }],
          ["v1.23 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["geri"] === "function" && !enLinea;
          }],
          ["v1.24 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.25 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
            raScribeCtrl.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribeCtrl.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
          }],
          ["v1.26 Viaje redondo: «Atender en Geri» crea la ficha solo con iniciales, la busca por pacienteId y la nota regresa con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "geri",
              paciente: { pacienteId: "px_vr3", nombre: "M.G.R.", edad: 82, sexo: "F", pesoKg: 58, tfg: 45, alergias: { clases: ["aine"], texto: "" } }, contexto: { diagnosticos: ["Síndrome de caídas"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const conNombre = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { nombre: "María García Ruiz" }) })), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            if (!ok.ok || !conNombre.ok || otra.ok) return false;
            const r = raFichaDesdeAtender(ok.p, [], now), nueva = r.ficha;
            const mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", ini: "M.G.R.", edad: 70 }], now);
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", ini: "M.G.R.", edad: 83, rxPacienteId: "px_vr3" }], now);
            const sinPeso = raFichaDesdeAtender(raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: { pacienteId: "px_vr4", nombre: "J.P." } })), now).p, [], now);
            const svL = state.pxList, svA = state.pxActiveId;
            let nota = null;
            try { state.pxList = [nueva]; state.pxActiveId = nueva.id; const dx = $("n-dx"), pdx = dx ? dx.value : ""; if (dx) dx.value = "Síndrome de caídas"; nota = raBuildNotaInboxPayload(); if (dx) dx.value = pdx; }
            finally { state.pxList = svL; state.pxActiveId = svA; }
            return nueva.ini === "M.G.R." && nueva.edad === 82 && nueva.sexo === "F" && nueva.peso === 58 && nueva.tfg === 45 && nueva.alergias === "AINE" && nueva.dx === "Síndrome de caídas" &&
              nueva.rxPacienteId === "px_vr3" && !r.faltan && conNombre.p.ini === "M.G.R." && JSON.stringify(nueva).indexOf("García") < 0 && mismasIni.nueva === true &&
              misma.nueva === false && misma.ficha.edad === 83 && sinPeso.faltan === true && sinPeso.ficha.peso === null && sinPeso.ficha.edad === null && sinPeso.ficha.sexo === "" && sinPeso.ficha.cfs === null && !!nota && nota.paciente.pacienteId === "px_vr3" &&
              !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.27 Bloque 4: barra guiada del paciente activo, solo iniciales (oculta sin paciente; Ficha → VGI / HC → Nota → Receta y cierre)", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
            const svL = state.pxList, svA = state.pxActiveId, svOpen = raHc.open;
            const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id.replace(/^tab-/, "") : "vgi";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
            try {
              raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
              state.pxList = []; state.pxActiveId = ""; raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              state.pxList = [{ id: "px_pasos", ini: "J.P.", edad: 78 }]; state.pxActiveId = "px_pasos";
              switchTab("vgi");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 78 a" &&
                /VGI \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              switchTab("notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("recetas");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; state.pxList = svL; state.pxActiveId = svA; switchTab(tabPrev); }
            return sinPx && inicio && medio && fin && abrioHc === 1;
          }],
          ["v1.28 Fase D: la Historia clínica NOM-004 viaja al Expediente con la consulta completa, solo con iniciales (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KEYS.HC, prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "geri", nombre: "Geri Assist", version: "1.28" }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "geri", fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
              doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = "Caídas de repetición en 6 meses";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "geri" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" && b.paciente.iniciales === "J.P." &&
              b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === "Caídas de repetición en 6 meses" && b.hc.identificacion.extendida === null && b.hc.caduca === null &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.29 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, síndrome, fármaco Beers o nota" && !!q.getAttribute("placeholder");
          }],
          ["v1.30 Accesibilidad: la nota tiene nombre para lector de pantalla (no se ve al abrir)", () => {
            const esperado = {"nota-output": "Nota clínica generada"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.31 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const marca = ["brand-mark", "nav-brand"].every((c) => document.querySelectorAll("svg." + c + " path").length === 2); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.32 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.33 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && document.getElementById("px-in-peso").defaultValue === "" && document.getElementById("px-in-edad").defaultValue === "" && document.getElementById("px-in-cfs").defaultValue === "" && document.getElementById("px-in-sexo").options[0].value === ""; }]
      ];
        return tests;
  }
};
