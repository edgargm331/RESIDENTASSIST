/* PSIQ · autodiagnóstico determinístico de Resident Assist (apps/psiq/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va antes del cierre `]` del arreglo (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["psiq"] = function (__raAmbito) {
  with (__raAmbito) {
        const tests = [
        ["56. v1.12 RACore 1.2: el número de cama no viaja a la IA («cama 12» → [CAMA]); «reposo en cama 24 horas» no cambia", () => !!RAC && RAC.version === "1.2.0" && (function () { var r = aiPrepare(["Paciente en cama 12. Reposo en cama 24 horas."]); return !!r && r.ok === true && r.text[0] === "Paciente en cama [CAMA]. Reposo en cama 24 horas." && r.redactions.some(function (z) { return z.tipo === "cama" && z.count === 1; }); })()],
        ["55. v1.11: en teléfono la etiqueta del título muestra solo la versión y no se corta", () => { const h = document.querySelector("h1"), pre = h && h.querySelector(".pill-pre"); if (!pre) return false; const chica = matchMedia("(max-width: 430px)").matches, oculto = getComputedStyle(pre).display === "none"; return chica ? oculto && h.scrollWidth <= h.clientWidth + 1 : !oculto; }],
        ["54. v1.10: guía de protocolo legible (RA_PV 1.0): pasos en tarjetas, ⛔ en rojo, POR PRECISAR resaltado; el texto original para Copiar no cambia", () => !!window.RA_PV && window.RA_PV.selfTest("rx-proto-out")],
        // PHQ-9 (1–5)
        ["01. PHQ-9 mínimo (0/27)", () => { const r = calcPHQ9([0,0,0,0,0,0,0,0,0]); return r.total === 0 && r.level === "ok" && !r.suicideRedAlert; }],
        ["02. PHQ-9 leve (7/27)", () => { const r = calcPHQ9([1,1,1,1,1,1,1,0,0]); return r.total === 7 && r.badge === "Leve"; }],
        ["03. PHQ-9 moderada (12/27)", () => { const r = calcPHQ9([2,2,2,2,2,1,1,0,0]); return r.total === 12 && r.badge === "Moderada"; }],
        ["04. PHQ-9 grave (22/27)", () => { const r = calcPHQ9([3,3,3,3,3,3,2,2,0]); return r.total === 22 && r.badge === "Grave" && r.level === "danger"; }],
        ["05. PHQ-9 ítem 9 >= 1 activa alerta ROJA inmediata", () => { const r = calcPHQ9([0,0,0,0,0,0,0,0,1]); return r.suicideRedAlert === true && r.level === "danger"; }],
        // GAD-7 (6–8)
        ["06. GAD-7 mínimo (3/21)", () => { const r = calcGAD7([1,1,1,0,0,0,0]); return r.total === 3 && !r.screenPositive; }],
        ["07. GAD-7 moderado (10/21 tamizaje positivo)", () => { const r = calcGAD7([2,2,2,1,1,1,1]); return r.total === 10 && r.screenPositive && r.badge === "Moderada"; }],
        ["08. GAD-7 grave (18/21)", () => { const r = calcGAD7([3,3,3,3,2,2,2]); return r.total === 18 && r.level === "danger"; }],
        // YMRS (9–11)
        ["09. YMRS remisión (10/60)", () => { const r = calcYMRS([1,1,1,1,2,2,0,0,0,1,1]); return r.total === 10 && r.badge === "Remisión"; }],
        ["10. YMRS hipomanía (16/60)", () => { const r = calcYMRS([2,2,1,2,2,2,1,2,0,1,1]); return r.total === 16 && r.badge === "Hipomanía"; }],
        ["11. YMRS manía grave (42/60)", () => { const r = calcYMRS([4,4,2,4,6,6,3,6,4,1,2]); return r.total === 42 && r.level === "danger"; }],
        // Riesgo suicida (12–13)
        ["12. C-SSRS nivel 4 dispara riesgo ALTO", () => { const r = calcSuicida({ c4: true, sadScore: 2 }); return r.cssrs === 4 && r.level === "danger" && r.risk === "ALTO"; }],
        ["13. C-SSRS conducta <3 meses dispara riesgo ALTO", () => { const r = calcSuicida({ c1: true, beh3m: true, sadScore: 1 }); return r.level === "danger"; }],
        // Cognitivo (14–15)
        ["14. Mini-Cog 2/5 positivo", () => { const r = calcCognitivo(2, 0, { ori: 10, reg: 3, atn: 5, rec: 3, len: 9 }, "alta"); return r.mcTotal === 2 && r.mcPositive; }],
        ["15. MMSE 20/30 ajustado escolaridad baja (corte 18) vs alta (corte 24)", () => {
          const baja = calcCognitivo(3, 2, { ori: 7, reg: 3, atn: 2, rec: 2, len: 6 }, "baja");
          const alta = calcCognitivo(3, 2, { ori: 7, reg: 3, atn: 2, rec: 2, len: 6 }, "alta");
          return baja.mmseTotal === 20 && !baja.mmsePositive && alta.mmsePositive;
        }],
        // Equivalencias BZD y AP (16–20)
        ["16. Clonazepam 0.5 mg = 10 mg Diazepam", () => calcBzdEquiv("clonazepam", 0.5) === 10],
        ["17. Lorazepam 2 mg = 20 mg Diazepam", () => calcBzdEquiv("lorazepam", 2) === 20],
        ["18. Alprazolam 1 mg = 20 mg Diazepam", () => calcBzdEquiv("alprazolam", 1) === 20],
        ["19. Haloperidol 4 mg = 200 mg Clorpromazina", () => calcApEquiv("haloperidol", 4) === 200],
        ["20. Olanzapina 10 mg = 200 mg Clorpromazina", () => calcApEquiv("olanzapina", 10) === 200],
        // QTc (21–24)
        ["21. QTc Bazett exacto (QT 400 ms, FC 60 → 400 ms)", () => { const r = calcQTc(400, 60, "M"); return r.bazett === 400 && r.fridericia === 400 && r.level === "ok"; }],
        ["22. QTc Fridericia en taquicardia (QT 360 ms, FC 120)", () => { const r = calcQTc(360, 120, "M"); return r.bazett === 509 && r.fridericia === 454 && r.primary === 454; }],
        ["23. QTc sexo diferencial (455 ms warn en Hombre, ok en Mujer)", () => {
          const h = calcQTc(455, 60, "M");
          const m = calcQTc(455, 60, "F");
          return h.level === "warn" && m.level === "ok";
        }],
        ["24. QTc >= 500 ms activa alerta crítica suspender", () => { const r = calcQTc(510, 60, "F"); return r.level === "danger" && r.badge.includes("500"); }],
        // EPS (25)
        ["25. EPS distonía aguda indica Biperideno IM", () => { const r = calcEPS({ distonia: true, barnes: 0 }); return r.level === "danger" && r.tx.includes("Biperideno"); }],
        // Agitación (26)
        ["26. Candado ROJO Olanzapina IM + BZD parenteral", () => { const r = calcAgitacion({ rass: 3, coop: "no", olanzIm: true, bzdPar: true }); return r.olanzBzdLock && r.level === "danger"; }],
        // CIWA-Ar (27–28)
        ["27. CIWA-Ar moderada (14 pts) indica BZD", () => { const r = calcCIWA([2,2,2,2,2,1,1,1,1,0]); return r.total === 14 && r.level === "warn"; }],
        ["28. CIWA-Ar grave (24 pts) alerta DT/convulsiones", () => { const r = calcCIWA([3,3,3,3,3,2,2,2,2,1]); return r.total === 24 && r.level === "danger"; }],
        // COWS (29–30)
        ["29. COWS moderado (16 pts) apto Buprenorfina", () => { const r = calcCOWS([2,2,3,2,2,1,1,1,1,1,0]); return r.total === 16 && r.level === "warn"; }],
        ["30. COWS grave (38 pts)", () => { const r = calcCOWS([4,4,5,5,4,4,3,4,2,2,1]); return r.total === 38 && r.level === "danger"; }],
        // Hunter & SNM (31–33)
        ["31. Hunter positivo por clonus espontáneo", () => calcHunter({ sero: true, spont: true }).positive === true],
        ["32. Hunter negativo sin exposición serotoninérgica", () => calcHunter({ sero: false, spont: true }).positive === false],
        ["33. SNM alta sospecha por tríada + CPK", () => { const r = calcSNM({ d2: true, rig: true, fev: true, cpk: true }); return r.level === "danger" && r.triad; }],
        // Litio y ATC (34–35)
        ["34. Litio 2.8 mEq/L + neurotoxicidad indica hemodiálisis", () => { const r = calcLitioATC({ li: 2.8, liType: "cronica", liNeuro: true }); return r.dialisis && r.level === "danger"; }],
        ["35. ATC QRS 116 ms (70 kg) indica NaHCO3 70–140 mEq IV", () => { const r = calcLitioATC({ qrs: 116, kg: 70 }); return r.needBicarb && r.bicarbMin === 70 && r.bicarbMax === 140; }],
        // Catatonía & NOM-025 (36)
        ["36. Catatonía maligna (3 signos + fiebre) indica TEC urgente", () => { const r = calcCatatonia(3, true, false); return r.malignant && r.level === "danger"; }],
        // Candados Receta RIS (37–39)
        ["37. Embarazo + Valproato dispara BLOQUEO ROJO", () => {
          const valp = RX_CATALOG.find((x) => x.id === "valproato");
          const r = evaluateRxLocks([{ ...valp, dose: "400 mg" }], { preg: true });
          return r.blockedCount === 1 && r.alerts.some((a) => a.level === "danger");
        }],
        ["38. Duplicidad ISRS dispara alerta serotoninérgica", () => {
          const s1 = RX_CATALOG.find((x) => x.id === "sertralina");
          const s2 = RX_CATALOG.find((x) => x.id === "fluoxetina");
          const r = evaluateRxLocks([{ ...s1, dose: "50 mg" }, { ...s2, dose: "20 mg" }], {});
          return r.alerts.some((a) => a.text.includes("SEROTONINÉRGICO"));
        }],
        ["39. Controlado Grupo I/II formatea cantidad en número y letra", () => formatControlledQuantity(30, "tabletas") === "Surtir: 30 (treinta) tabletas" && formatControlledQuantity(14, "tabletas") === "Surtir: 14 (catorce) tabletas"],
        // Labs & PII (40)
        ["40. Labs Clozapina ANC 850 + CPK 1500 + detector PII CURP", () => {
          const lr = evaluateLabs({ anc: 850, cpk: 1500 });
          const pii = detectPII("Paciente CURP GAMA010426HMNRDN01");
          return lr.maxLevel === "danger" && lr.alerts.length === 2 && pii.includes("CURP");
        }],
        ["41. v1.1: médico, puente y rol compartidos con las demás apps; respaldo 600,000", () => {
          const d = raDoctorMerge({ name: "Viejo", esp: "Psiquiatría" }, { med_nombre: "Dra. Nueva", med_cedula: "1234567", med_titulo: "" });
          const r1 = raRolPsiq({ cada: 4, inicio: "2026-12-01", nombre: "A-D" });
          const r2 = raRolMergePsiq({ nombre: "A-D", horario: "07-07" }, { pattern: 3, anchor: "2026-12-05", turno: "N" });
          return d.name === "Dra. Nueva" && d.ced === "1234567" && d.esp === "Psiquiatría" && !("inst" in d) &&
            r1.pattern === 4 && r1.anchor === "2026-12-01" && r2.cada === 3 && r2.inicio === "2026-12-05" && r2.nombre === "A-D" && r2.horario === "07-07" &&
            RA_BK_ITER === 600000 && RA_BK_ITER_LEGACY === 120000;
        }],
        ["42. v1.3: Vision IA re-codifica a JPEG (lado <= 1600 px) y mimeType siempre image/jpeg", () => {
          const a = capLongSide(3200, 2400, 1600), b = capLongSide(640, 480, 1600), c = document.createElement("canvas"); c.width = 40; c.height = 30;
          const url = reencodeCropToJpeg(c, { x: 0, y: 0, w: 40, h: 30 }), inl = buildVisionInline("data:image/png;base64,QUJD").inlineData;
          return a.w === 1600 && a.h === 1200 && b.w === 640 && b.h === 480 && /^data:image\/jpeg;base64,/.test(url) && inl.mimeType === "image/jpeg" && inl.data === "QUJD" && buildVisionInline("QUJD").inlineData.data === "QUJD";
        }],
        ["43. v1.4: Usa el núcleo RACore 1.0 (rol, bridge.text/headers, crypto y formato psiq-v1)", () => {
          if (!RAC || window.RACore !== RAC || !/^1\./.test(RACore.version)) return false;
          const r1 = raRolPsiq({ cada: 5, inicio: "2026-12-01", turno: "N" });
          const r2 = raRolMergePsiq({ nombre: "A-D" }, { pattern: 3, anchor: "2026-12-05", turno: "G" });
          const c = RACore.rol.read({ cada: 5, inicio: "2026-12-01" }, { order: "psiq", def: 3 });
          const d = { candidates: [{ content: { parts: [{ text: "p0" }, { text: "p1" }] } }], text: "fb" };
          const h = RACore.bridge.headers("tok-1234567890abcdef", { tokenHeaders: ["X-RA-Token", "X-TyO-Token"], specialty: "psiquiatria", specialtyHeader: "X-RA-Specialty" });
          const env = RACore.backup.formats["psiq-v1"].pack({ iter: 600000, salt: "s", iv: "i", ct: "c" });
          const un = RACore.backup.formats["psiq-v1"].unpack(env);
          const dk = deriveBackupKey("prueba-ra", new Uint8Array(16), 1000); dk.catch(() => {});
          return r1.pattern === c.cada && r1.anchor === c.inicio && r2.cada === 3 && r2.inicio === "2026-12-05" &&
            RACore.bridge.text(d, { order: "candidates", parts: "first" }) === "p0" &&
            h["X-RA-Token"] === "tok-1234567890abcdef" && h["X-TyO-Token"] === "tok-1234567890abcdef" && h["X-RA-Specialty"] === "psiquiatria" &&
            env.format === "resident-assist-backup-v1" && un.iter === 600000 && un.ct === "c" &&
            bufToB64(b64ToBuf("QUJD")) === "QUJD" && dk instanceof Promise;
        }],
        ["44. v1.4: modo seguro sin núcleo — escalas clínicas (PHQ-9) siguen; IA, rol y respaldo fallan cerrado y no mandan nada", () => {
          const sv = RAC, realFetch = window.fetch, llamadas = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            window.fetch = (u) => { llamadas.push(String(u)); return Promise.reject(new Error("prueba")); };
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            RAC = null;
            let lanzaRol = false; try { raRolMergePsiq(null, { pattern: 3, anchor: "2026-12-02" }); } catch (_) { lanzaRol = true; }
            let lanzaB64 = false; try { bufToB64(new Uint8Array([1])); } catch (_) { lanzaB64 = true; }
            callAiBridge({ prompt: "x" }).catch(() => {});
            deriveBackupKey("p", new Uint8Array(16), 1000).catch(() => {});
            const phq = calcPHQ9([3, 3, 2, 2, 1, 1, 0, 0, 0]);
            const rr = raRolPsiq({ cada: 5, inicio: "2026-12-01" });
            return lanzaRol && lanzaB64 && llamadas.length === 0 && rr.pattern === 3 && phq.total === 12 && phq.badge === "Moderada";
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["45. v1.5: centinela — nombre, folio, CURP y teléfono no salen en el cuerpo real del fetch (prompt y contents)", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "Paciente Zzhc Centinela Prueba, Exp. EXP-99887, CURP XEXX010101HNEXXXA4, tel 449 000 00 00. PHQ-9 12/27";
            callAiBridge({ task: "polish_note", prompt: t }).catch(() => {});
            callAiBridge({ task: "polish_note", contents: [{ role: "user", parts: [{ text: t }] }], systemInstruction: { parts: [{ text: "Nota de " + t }] } }).catch(() => {});
            const todo = bodies.join("|").toLowerCase();
            return bodies.length === 2 && ["zzhc", "centinela", "99887", "xexx010101", "449 000", "4490000000"].every((s) => todo.indexOf(s) === -1) &&
              bodies[0].indexOf("PHQ-9 12/27") !== -1 && bodies[0].indexOf("[CURP]") !== -1 && bodies[0].indexOf("[TEL]") !== -1 && bodies[0].indexOf("Z.C.P.") !== -1;
          } finally {
            window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["46. v1.5: bloqueo — residuo fuerte (teléfono sin etiqueta o número largo) no envía nada y la vista previa no tiene botón Enviar", () => {
          const realFetch = window.fetch, bodies = [], bloq = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            ["Familiar al 55 00 00 00 00, QTc 440 ms", "12345678901234"].forEach((t) => {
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
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["47. v1.5: negativo clínico — «PHQ-9 12/27, QTc 430 ms, Litio 0.8 mEq/L, Madre: DM2» llega intacto y la vista previa escapa el HTML", () => {
          const realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            const t = "PHQ-9 12/27, QTc 430 ms, Litio 0.8 mEq/L, Madre: DM2";
            const r = aiPrepare([t]);
            callAiBridge({ prompt: t }).catch(() => {});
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
        ["48. v1.5: falla cerrada — sin núcleo, o núcleo sin prepareForAi, no hay fetch y avisa «Recarga con internet»", () => {
          const sv = RAC, realFetch = window.fetch, bodies = [];
          const bkU = localStorage.getItem("ra_v1_proxy_url"), bkT = localStorage.getItem("ra_v1_proxy_token");
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/x");
            localStorage.setItem("ra_v1_proxy_token", "token-prueba-12345678");
            window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
            RAC = null;
            const a = aiPrepare(["PHQ-9 10/27"]); callAiBridge({ prompt: "PHQ-9 10/27" }).catch(() => {});
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { detect: sv.pii.detect } };
            const b = aiPrepare(["PHQ-9 10/27"]); callAiBridge({ prompt: "PHQ-9 10/27" }).catch(() => {});
            const toastB = $("toast").textContent;
            RAC = { keys: sv.keys, rol: sv.rol, crypto: sv.crypto, bridge: sv.bridge, pii: { prepareForAi() { throw new Error("falla"); } } };
            const c = aiPrepare(["PHQ-9 10/27"]); callAiBridge({ prompt: "PHQ-9 10/27" }).catch(() => {});
            return a === null && b === null && toastB === RA_CORE_MSG && !!c && c.blocked === true && c.ok === false && bodies.length === 0 &&
              Array.from(document.scripts).some((s) => /core\/ra-core-1\.2\.js$/.test(s.getAttribute("src") || ""));
          } finally {
            RAC = sv; window.fetch = realFetch;
            if (bkU === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", bkU);
            if (bkT === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", bkT);
          }
        }],
        ["49. v1.6: clasificación LGS art. 226 — benzodiacepinas y zolpidem Grupo II (zolpidem POR PRECISAR), metilfenidato Grupo I con recetario especial", () => {
          const g = (id) => RX_CATALOG.find((x) => x.id === id);
          return ["clonazepam", "lorazepam", "alprazolam", "zolpidem"].every((id) => g(id).group === "II") &&
            g("metilfenidato").group === "I" && /POR PRECISAR/.test(g("zolpidem").legalNote) &&
            /Recetario Especial COFEPRIS/.test(rxLegalLine("I")) && /máx\. 2 presentaciones/.test(rxLegalLine("II")) &&
            rxCtrlLabel("I") === "RECETARIO ESPECIAL COFEPRIS" && rxCtrlLabel("II") === "RECETA INDIVIDUAL";
        }],
        ["50. v1.7: chip del paciente activo muestra solo iniciales y vuelve a «Px» al quitar la ficha", () => {
          const fk = STORAGE_KEYS.fichas, ak = STORAGE_KEYS.activeFicha;
          const prevF = LS.get(fk, []), prevA = LS.getRaw(ak, "");
          try {
            if (pxChipText(null) !== "Px" || pxChipText({ ini: "AB" }) !== "AB") return false;
            LS.set(fk, [{ id: "t-chip", ini: "ZQ", edad: "30", sexo: "M", cama: "9", alergias: "", dx: "", pend: "", ts: Date.now() }]);
            LS.setRaw(ak, "t-chip");
            renderFichasUI();
            const conFicha = $("px-chip-lbl").textContent === "ZQ" && $("btn-px").classList.contains("has-ficha");
            LS.set(fk, []);
            LS.setRaw(ak, "");
            renderFichasUI();
            return conFicha && $("px-chip-lbl").textContent === "Px" && !$("btn-px").classList.contains("has-ficha");
          } finally {
            LS.set(fk, prevF);
            LS.setRaw(ak, prevA);
            renderFichasUI();
          }
        }],
        ["51. v1.8: borrador al Recetario solo con lista blanca (sin cama, pendientes, CURP, teléfono ni nota), valproato sin catId y metilfenidato Grupo I", () => {
          const it = (id, extra) => { const c = RX_CATALOG.find((x) => x.id === id); return Object.assign({}, c, { dose: c.defDose, freq: c.defFreq, days: c.defDays, qty: c.defQty, notes: "" }, extra || {}); };
          const fi = { id: "t-b", ini: "ZQ", edad: "34", sexo: "F", cama: "CAMA-77", alergias: "", dx: "Depresión", pend: "PEND-SECRETO", curp: "XXXX900304MGTRRR00", tel: "4491112233", nota: "NOTA-SECRETA", ts: 1 };
          const fo = { nombre: "", edad: "", dx: "Episodio depresivo (F32.1)", alergias: "sulfas y penicilina" };
          const b = raBuildBorrador({ items: [it("sertralina", { notes: "con alimento" }), it("valproato"), it("metilfenidato")], flags: { preg: false, qtc: false, hepatic: true, renal: false }, form: fo, ficha: fi });
          if (!b) return false;
          const s = JSON.stringify(b), c = b.paciente.alergias.clases;
          const pk = Object.keys(b.paciente).sort().join(",");
          const vp = b.items.find((x) => x.origenKey === "valproato"), mf = b.items.find((x) => x.origenKey === "metilfenidato"), se = b.items.find((x) => x.origenKey === "sertralina");
          return pk === "alergias,edad,edadMeses,embarazo,hepatopatia,lactancia,nombre,pesoKg,sexo,tallaCm,tfg" &&
            !/CAMA-77|PEND-SECRETO|XXXX900304|4491112233|NOTA-SECRETA|"curp"|"cama"|"pend"|"nota"|"tel"/.test(s) &&
            b.paciente.nombre === "ZQ" && b.paciente.edad === 34 && b.paciente.sexo === "F" && b.paciente.hepatopatia === true && b.paciente.embarazo === false &&
            c.indexOf("sulfonamida") >= 0 && c.indexOf("betalactamico_penicilina") >= 0 && b.diagnostico.texto === "Episodio depresivo (F32.1)" &&
            vp.catId === "" && vp.origenKey === "valproato" && mf.grupoOrigen === "I" && se.grupoOrigen === "" && se.catId === "sertralina" && se.ind === "con alimento" &&
            b.formato === "ra-receta-borrador" && b.version === "1.0.0" && b.origen.app === "psiq" && b.origen.version === RA_PSIQ_VERSION &&
            Date.parse(b.expira) - Date.parse(b.creado) === 600000 && /^b_[a-z0-9]{8}$/.test(b.id);
        }],
        ["52. v1.8: items del borrador iguales a lo impreso (sig, mg, intervalo, surtir); rangos y texto libre van en 0; bloqueo por embarazo o receta vacía = sin borrador", () => {
          const it = (id) => { const c = RX_CATALOG.find((x) => x.id === id); return Object.assign({}, c, { dose: c.defDose, freq: c.defFreq, days: c.defDays, qty: c.defQty, notes: "" }); };
          const fl = { preg: false, qtc: false, hepatic: false, renal: false };
          const fo = { nombre: "", edad: "", dx: "", alergias: "" };
          const ids = ["sertralina", "litio", "haloperidol", "zolpidem", "clonazepam"];
          const its = ids.map(it);
          const b = raBuildBorrador({ items: its, flags: fl, form: fo, ficha: null });
          if (!b || b.items.length !== 5) return false;
          const iguales = its.every((x, i) => {
            const y = b.items[i];
            return y.sig === "Dosis: " + x.dose + " | " + x.freq + " | Por " + x.days + " días" && y.dosis === x.dose && y.dias === x.days && y.cant === x.qty && y.unidad === x.unit && y.gen === x.name && y.pres === x.pres && y.catId === x.id;
          });
          const bp = { preg: true, qtc: false, hepatic: false, renal: false };
          return iguales && b.items[0].mgToma === 50 && b.items[0].freqH === 24 && b.items[1].freqH === 12 && b.items[1].mgToma === 300 &&
            b.items[2].freqH === 0 && b.items[3].mgToma === 0 && b.items[3].freqH === 0 && b.items[3].grupoOrigen === "II" && b.items[4].grupoOrigen === "II" &&
            b.paciente.nombre === "" && b.paciente.edad === null && b.paciente.tfg === null &&
            raParseFreqH("VO cada 12–24 h") === 0 && raParseFreqH("VO cada 8 h") === 8 && raParseMg("5–10 mg") === 0 && raParseMg("0.25 mg") === 0.25 &&
            raBuildBorrador({ items: [it("valproato")], flags: bp, form: fo, ficha: null }) === null &&
            raBuildBorrador({ items: [it("valproato")], flags: fl, form: fo, ficha: null }) !== null &&
            raBuildBorrador({ items: [], flags: fl, form: fo, ficha: null }) === null &&
            raRecetarioEnabled(its, { blockedCount: 0 }) === true && raRecetarioEnabled(its, { blockedCount: 1 }) === false && raRecetarioEnabled([], { blockedCount: 0 }) === false;
        }],
        ["53. v1.9: estilo «Suave» — tarjeta con radio >= 24 px, barra inferior flotante (radio >= 24 px, a >= 10 px del borde) y dorado sin cambios", () => {
          const cs = (sel) => { const el = document.querySelector(sel); return el ? getComputedStyle(el) : null; };
          const card = cs(".card"), nav = cs(".bottom-nav");
          const gold = getComputedStyle(document.body).getPropertyValue("--gold").trim();
          const ancho = window.matchMedia("(min-width: 1100px)").matches;
          return !!card && parseFloat(card.borderTopLeftRadius) >= 24 && !!nav &&
            (ancho || (parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) && (gold === "#d6a540" || gold === "#b7862c");
        }],
        ["57. v1.13 Escriba clínico: RAScribe montado y botón visible en Notas Psiquiatría", () => {
          return !!window.RAScribe && !!raScribeCtrl && !!document.querySelector("#nota-scribe-host .ras-launch") && PSIQ_SCRIBE_ADAPTER.specialty === "psiquiatria" && PSIQ_SCRIBE_ADAPTER.campos.length === 9;
        }],
        ["58. v1.13 Escriba writeField: vitales en #n04-sv no se pisan con agregar; nota y afecto se agregan sin borrar lo previo", () => {
          const prevSv = $("n04-sv").value, prevRaw = $("nota-raw").value, prevAf = $("em-afecto").value;
          try {
            $("n04-sv").value = "TA 125/80";
            raScribeWrite("sv:ta", "110/70", "agregar");
            raScribeWrite("sv:fc", "82", "agregar");
            const okSv = $("n04-sv").value.includes("TA 125/80") && $("n04-sv").value.includes("FC 82") && !$("n04-sv").value.includes("110/70");
            $("nota-raw").value = "Insomnio de conciliación.";
            raScribeWrite("nota-raw", "Niega alucinaciones.", "agregar");
            const okRaw = $("nota-raw").value.includes("Insomnio de conciliación.") && $("nota-raw").value.includes("Niega alucinaciones.");
            $("em-afecto").value = "Hipotímico";
            raScribeWrite("em-afecto", "Congruente", "agregar");
            const okAf = $("em-afecto").value.includes("Hipotímico") && $("em-afecto").value.includes("Congruente");
            return okSv && okRaw && okAf;
          } finally {
            $("n04-sv").value = prevSv;
            $("nota-raw").value = prevRaw;
            $("em-afecto").value = prevAf;
            updateNoteStats();
          }
        }],
        ["59. v1.13 Escriba pendientes y purga: addPendientes respeta tope 30 en ficha activa y purge limpia sessionStorage", () => {
          const prevFichas = LS.getRaw(STORAGE_KEYS.fichas, "");
          const prevAct = LS.getRaw(STORAGE_KEYS.activeFicha, "");
          const prevSess = (() => { try { return sessionStorage.getItem("ra_v1_psiq_scribe_pend"); } catch (_) { return null; } })();
          try {
            const tmp = { id: "px_psiq_test", ts: Date.now(), ini: "T.P.", edad: "30", sexo: "F", cama: "U-1", alergias: "", dx: "", pend: "" };
            LS.set(STORAGE_KEYS.fichas, [tmp]);
            LS.setRaw(STORAGE_KEYS.activeFicha, tmp.id);
            const batch = Array.from({ length: 40 }, (_, i) => "Pendiente psiq " + (i + 1));
            raScribeAddPend(batch);
            const saved = getActiveFicha();
            const lines = String((saved && saved.pend) || "").split(/\r?\n/).filter(Boolean);
            const okTope = lines.length === 30;
            sessionStorage.setItem("ra_v1_psiq_scribe_pend", JSON.stringify(["tmp"]));
            raScribePurge();
            const okPurge = sessionStorage.getItem("ra_v1_psiq_scribe_pend") === null;
            return okTope && okPurge;
          } finally {
            if (prevFichas) LS.setRaw(STORAGE_KEYS.fichas, prevFichas);
            else localStorage.removeItem(STORAGE_KEYS.fichas);
            LS.setRaw(STORAGE_KEYS.activeFicha, prevAct);
            try {
              if (prevSess === null) sessionStorage.removeItem("ra_v1_psiq_scribe_pend");
              else sessionStorage.setItem("ra_v1_psiq_scribe_pend", prevSess);
            } catch (_) {}
          }
        }],
        ["60. v1.13 Escriba candado clínico Psiquiatría: prohíbe inferir ausencia de riesgo suicida y marca [No referido — verificar] en faltantes/reglas", () => {
          const rTxt = PSIQ_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
          const fTxt = PSIQ_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
          return PSIQ_SCRIBE_ADAPTER.notas.length === 4 &&
            rTxt.includes("riesgo suicida") &&
            (rTxt.includes("nunca infieras") || rTxt.includes("no referid")) &&
            fTxt.includes("riesgo suicida") &&
            fTxt.includes("nunca inferir");
        }]        ,
        ["61. v1.14 Expediente: #btn-nota-expediente montado y raBuildNotaInboxPayload arma ra-nota-borrador con signos y CIE-10", () => {
          const dxEl = $("n04-dx"), svEl = $("n04-sv"), plEl = $("n04-plan"), rawEl = $("nota-raw"), outEl = $("nota-output");
          const pDx = dxEl.value, pSv = svEl.value, pPl = plEl.value, pRaw = rawEl.value, pOut = outEl.value;
          const prevF = state.fichas, prevId = state.activeFichaId;
          try {
            dxEl.value = "Trastorno de pánico (F41.0)";
            svEl.value = "TA 120/76, FC 82, Temp 36.6";
            plEl.value = "ISRS + psicoterapia";
            rawEl.value = "Crisis de angustia autolimitada";
            outEl.value = "";
            const b = raBuildNotaInboxPayload();
            dxEl.value = ""; plEl.value = ""; rawEl.value = ""; outEl.value = ""; state.fichas = []; state.activeFichaId = null;
            const emptyRes = raBuildNotaInboxPayload();
            return !!$("btn-nota-expediente") && b && b.formato === "ra-nota-borrador" && b.version === "1.0.0" &&
              /^nb_/.test(b.id) && b.origen.app === "psiq" && b.nota.diagnostico === "Trastorno de pánico" &&
              b.nota.cie10 === "F41.0" && b.nota.signos.ta === "120/76" && b.nota.signos.fc === "82" &&
              (Date.parse(b.expira) - Date.parse(b.creado)) === RA_INBOX_TTL && emptyRes === null;
          } finally {
            dxEl.value = pDx; svEl.value = pSv; plEl.value = pPl; rawEl.value = pRaw; outEl.value = pOut;
            state.fichas = prevF; state.activeFichaId = prevId;
          }
        }],
        ["62. v1.14 Expediente: raSendNotaToExpediente abre #modal-receta-envio y cancela sin escribir sessionStorage", () => {
          const dxEl = $("n04-dx"), rawEl = $("nota-raw");
          const pDx = dxEl.value, pRaw = rawEl.value, prevSs = sessionStorage.getItem(RA_NOTA_INBOX_KEY);
          try {
            sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            dxEl.value = "Episodio depresivo moderado";
            rawEl.value = "Sin ideación autolítica referida";
            raSendNotaToExpediente();
            const m = $("modal-receta-envio");
            const isOpen = m.classList.contains("open");
            const noWrite = sessionStorage.getItem(RA_NOTA_INBOX_KEY) === null;
            $("btn-receta-envio-cancel").click();
            const closed = !m.classList.contains("open");
            return isOpen && noWrite && closed;
          } finally {
            dxEl.value = pDx; rawEl.value = pRaw;
            if (prevSs === null) sessionStorage.removeItem(RA_NOTA_INBOX_KEY);
            else sessionStorage.setItem(RA_NOTA_INBOX_KEY, prevSs);
          }
        }],
        ["63. v1.15 Escriba E3: PSIQ_SCRIBE_ADAPTER.notas son cadenas (sin [object Object] en DOM)", () => {
          const sel = document.querySelector("#nota-scribe-host, .ras-select");
          const opts = Array.from(document.querySelectorAll(".ras-select option"));
          return Array.isArray(PSIQ_SCRIBE_ADAPTER.notas) && PSIQ_SCRIBE_ADAPTER.notas.length === 4 &&
            PSIQ_SCRIBE_ADAPTER.notas.every((n) => typeof n === "string" && n.trim().length > 0) &&
            (!sel || !String(sel.textContent || "").includes("[object Object]")) &&
            opts.every((o) => !String(o.textContent || "").includes("[object Object]"));
        }],
        ["64. v1.15 Escriba E3: raScribeWrite('sv:ta', ..., 'insertar') protege vitales previos; 'reemplazar' actualiza", () => {
          const box = $("n04-sv"), prev = box.value;
          try {
            box.value = "TA 125/80";
            raScribeWrite("sv:ta", "110/70", "insertar");
            const kept = box.value.includes("125/80") && !box.value.includes("110/70");
            raScribeWrite("sv:ta", "110/70", "reemplazar");
            const replaced = box.value.includes("110/70") && !box.value.includes("125/80");
            return kept && replaced;
          } finally {
            box.value = prev;
          }
        }],
        ["65. v1.16 Escriba 1.1: RAScribe 1.1.0, núcleo 18/18 y candado Psiq con audio APAGADO por defecto (fila 89)", () => {
          if (!window.RAScribe || RAScribe.version !== "1.2.0" || !RAC || !raScribeCtrl) return false;
          const r = RAScribe.selfTest(RAC);
          if (r.length !== 20 || !r.every((x) => x.pass)) return false;
          if (RAScribe.audioAllowedFor("psiq", { audio: { enabled: true, allowPsiq: false } }) !== false) return false;
          if (RAScribe.audioAllowedFor("psiq", { audio: { enabled: true } }) !== false) return false;
          try {
            raScribeCtrl.open();
            const btns = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const noEscuchar = !btns.some((x) => /Escuchar/.test(x.textContent || ""));
            const noGrabar = !btns.some((x) => /Detener y transcribir/.test(x.textContent || ""));
            return noEscuchar && noGrabar;
          } finally { raScribeCtrl.close(); }
        }],
        ["66. v1.16 Escriba 1.1: candado Whisper descarta Gemini o modelo vacío y buildTranscribeRequest usa task transcribir", () => {
          const okW = RAScribe.validateTranscribeResponse({ text: "afecto eutímico", model: "@cf/openai/whisper-large-v3-turbo" }).ok === true;
          const badG = RAScribe.validateTranscribeResponse({ text: "afecto eutímico", model: "gemini-2.5-flash" }).ok === false;
          const badE = RAScribe.validateTranscribeResponse({ text: "afecto eutímico", model: "" }).ok === false;
          const tr = RAScribe.buildTranscribeRequest("QUJDRA==", "audio/webm", "psiquiatria", 0, 1);
          return okW && badG && badE && tr.task === "transcribir" && tr.specialty === "psiquiatria";
        }],
        ["67. v1.16 Escriba 1.1: raScribeWrite devuelve false cuando rechaza sobrescribir vitales y true al escribir", () => {
          const box = $("n04-sv"), prev = box.value;
          try {
            box.value = "TA 125/80";
            const refused = raScribeWrite("sv:ta", "110/70", "insertar") === false && box.value.includes("125/80");
            const accepted = raScribeWrite("sv:ta", "110/70", "reemplazar") === true && box.value.includes("110/70");
            const emptyRef = raScribeWrite("sv:ta", "", "reemplazar") === false;
            return refused && accepted && emptyRef;
          } finally { box.value = prev; }
        }],
        ["68. v1.16 Escriba 1.1: buildRequest sin audio/inlineData, callAiBridge pasa AbortController.signal y purge limpia sin localStorage audio", () => {
          const br = RAScribe.buildRequest("Consentimiento verbal: sí. Orientado en 3 esferas", { adapter: PSIQ_SCRIBE_ADAPTER, core: RAC });
          const brJson = JSON.stringify(br);
          const ac = new AbortController();
          const realFetch = window.fetch;
          const sUrl = localStorage.getItem("ra_v1_proxy_url"), sTok = localStorage.getItem("ra_v1_proxy_token");
          let gotSig = null;
          try {
            localStorage.setItem("ra_v1_proxy_url", "https://puente.invalid/ai");
            localStorage.setItem("ra_v1_proxy_token", "tok-prueba-1234567890");
            window.fetch = (_u, o) => { gotSig = o && o.signal; return Promise.reject(new Error("sintetica")); };
            callAiBridge({ prompt: "EM tranquilo" }, { signal: ac.signal }).catch(() => {});
          } finally {
            window.fetch = realFetch;
            if (sUrl === null) localStorage.removeItem("ra_v1_proxy_url"); else localStorage.setItem("ra_v1_proxy_url", sUrl);
            if (sTok === null) localStorage.removeItem("ra_v1_proxy_token"); else localStorage.setItem("ra_v1_proxy_token", sTok);
          }
          raScribePurge();
          const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
          return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
        }],
        ["69. v1.17 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
          if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
          const res = window.RAHCUi.selfTest(window.RAHC);
          return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
        }],
        ["70. v1.17 Historia Clínica NOM-004: perfil psiq valida documento y no inventa riesgo suicida vacío", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "psiq" }), "psiq", { afecto: "Eutímico", cognicion: "Orientado en 3 esferas", riesgo_suicida: "" }, window.RAHC);
          const d = raDoctorGet();
          const med = { nombre: d.name || "", cedula: d.ced || "", titulo: d.inst || "", especialidad: d.esp || "", domicilio: d.dir || "", tel: d.tel || "" };
          const txt = window.RAHCUi.buildTexto(doc, med, "psiq", window.RAHC);
          return window.RAHC.validar(doc).ok === true && doc.extensiones.psiq.riesgo_suicida === undefined && doc.exploracion.neurologico.indexOf("Eutímico") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && !/riesgo suicida/i.test(txt);
        }],
        ["71. v1.17 Historia Clínica NOM-004: clave propia ra_v1_psiq_hc y buildPrintHtml escapa HTML", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "psiq" }), "psiq", { notas: "<script>alert(1)<\/script>Examen mental" }, window.RAHC);
          const d = raDoctorGet();
          const med = { nombre: d.name || "", cedula: d.ced || "", titulo: d.inst || "", especialidad: d.esp || "", domicilio: d.dir || "", tel: d.tel || "" };
          const h = window.RAHCUi.buildPrintHtml(doc, med, "psiq", window.RAHC);
          return STORAGE_KEYS.hc === "ra_v1_psiq_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
        }],
        ["72. v1.18 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {
          const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];
          return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));
        }],
        ["73. v1.18 Study Link 1.0: catálogo psiq (4 temas) y sugerencia «Síndrome de abstinencia alcohol»", () => {
          const topics = window.RAStudyLink.getTopics("psiq");
          const m = window.RAStudyLink.matchContext("psiq", "Síndrome de abstinencia alcohol");
          return topics.length === 4 && !!m && m.slug === "sindrome-abstinencia-alcohol" && window.RAStudyLink.buildHref("psiq", m.slug) === "../study/#mod=psiq&tema=sindrome-abstinencia-alcohol";
        }],
        ["74. v1.18 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {
          const ls0 = JSON.stringify(localStorage);
          try {
            raStudyLink.open();
            const bg = $("ra-study-modal");
            const lnk = $("ra-study-suggested-link");
            const href = lnk ? (lnk.getAttribute("href") || "") : "";
            const isOpen = !!(bg && bg.classList.contains("open"));
            raStudyLink.close();
            const isClosed = !(bg && bg.classList.contains("open"));
            return isOpen && isClosed && /^\.\.\/study\/#mod=psiq&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
          } finally { raStudyLink.close(); }
        }],
        ["75. v1.19 Inicio minimalista: compactación < 860 px activa conservando nota rápida, fichas y 3 accesos", () => {
          const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\.98/.test(r.media.mediaText) && /#tab-escalas \.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
          return rule && !!$("btn-hero-nota") && document.querySelectorAll("#tab-escalas .quick-3 .q3").length === 3;
        }],
        ["76. v1.20 Nota segura: cambiar de ficha limpia diagnóstico, plan, riesgo suicida y C-SSRS (recuperable), Fin de guardia no deja copia y el Expediente no toma el dx de la ficha", () => {
          const ctl = Array.from(document.querySelectorAll("input, select, textarea")), ctlPrev = ctl.map((el) => [el.value, el.checked]);
          const sRx = state.rxItems;
          const sF = localStorage.getItem(STORAGE_KEYS.fichas), sA = localStorage.getItem(STORAGE_KEYS.activeFicha);
          const sU = raNotaUltimoPx, sI = raNotaUltimoIni, sPrev = raNotaPrev;
          raNotaEnPruebas = false;
          try {
            const now = Date.now();
            LS.set(STORAGE_KEYS.fichas, [{ id: "ra-t-a", ini: "A.A.", edad: "40", sexo: "M", dx: "Dx de prueba ficha", ts: now }, { id: "ra-t-b", ini: "B.B.", edad: "30", sexo: "F", dx: "", ts: now }]);
            LS.setRaw(STORAGE_KEYS.activeFicha, "ra-t-a"); raNotaUltimoPx = "ra-t-a"; raNotaUltimoIni = "A.A.";
            $("n04-dx").value = ""; $("nota-raw").value = "Ánimo bajo de prueba."; $("em-riesgo").value = "Riesgo de prueba"; $("cssrs-1").checked = true;
            const b = raBuildNotaInboxPayload();
            const sinDx = !!b && b.nota.diagnostico === "";
            LS.setRaw(STORAGE_KEYS.activeFicha, "ra-t-b"); renderFichasUI();
            const limpio = $("nota-raw").value === "" && $("em-riesgo").value === "" && $("n04-dx").value === "" && !$("cssrs-1").checked && !!raNotaPrev && raNotaPrev.px === "A.A." && !!$("btn-nota-recuperar");
            raNotaPurgar();
            return sinDx && limpio && raNotaPrev === null;
          } finally {
            if (sF === null) localStorage.removeItem(STORAGE_KEYS.fichas); else localStorage.setItem(STORAGE_KEYS.fichas, sF);
            if (sA === null) localStorage.removeItem(STORAGE_KEYS.activeFicha); else localStorage.setItem(STORAGE_KEYS.activeFicha, sA);
            raNotaUltimoPx = null; renderFichasUI();
            state.rxItems = sRx; renderRx();
            ctl.forEach((el, k) => { const [v, c] = ctlPrev[k]; if (el.value !== v || el.checked !== c) { el.value = v; el.checked = c; el.dispatchEvent(new Event("change", { bubbles: true })); el.dispatchEvent(new Event("input", { bubbles: true })); } });
            raNotaUltimoPx = sU; raNotaUltimoIni = sI; raNotaPrev = sPrev; raNotaOrigenRender();
            raNotaEnPruebas = true;
          }
        }],
          ["v1.21 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["psiq"] === "function" && !enLinea;
          }],
          ["v1.22 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
            const R = window.RASheet;
            if (!R || R.version !== "1.0.0") return false;
            const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
            return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
          }],
          ["v1.23 Escriba 1.2: «Dictado del médico» (la escucha de consulta sigue apagada), paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
            raScribeCtrl.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribeCtrl.close();
            return !!dict && !esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
          }],
          ["v1.24 Rol de guardias: «hoy» con la fecha local de México, no UTC (después de las 18:00 marcaba el día siguiente)", () => {
            const noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
            const src = Array.from(document.scripts).map((x) => x.textContent || "").join("\n");
            return raHoyLocal(noche) === "2026-12-14" && raHoyLocal(madrugada) === "2026-12-14" && /^\d{4}-\d{2}-\d{2}$/.test(raHoyLocal()) &&
              !/new Date\(\)\.toISOString\(\)\.slice\(0, ?10\)/.test(src);
          }],
          ["v1.25 Viaje redondo: «Atender en Psiq» crea la ficha solo con iniciales y la busca por pacienteId; la nota regresa con él", () => {
            const now = Date.now();
            const base = { formato: "ra-atender", version: "1.0.0", id: "at_prueba0001", creado: new Date(now).toISOString(), expira: new Date(now + 5 * 60000).toISOString(), destino: "psiq",
              paciente: { pacienteId: "px_vr7", nombre: "A.R.P.", edad: 40, sexo: "F", alergias: { clases: ["betalactamico_penicilina"], texto: "" } }, contexto: { diagnosticos: ["Trastorno depresivo mayor"] } };
            const ok = raLeerAtender(JSON.stringify(base), now);
            const conNombre = raLeerAtender(JSON.stringify(Object.assign({}, base, { paciente: Object.assign({}, base.paciente, { nombre: "Ana Ruiz Prueba" }) })), now);
            const otra = raLeerAtender(JSON.stringify(Object.assign({}, base, { destino: "mg" })), now);
            if (!ok.ok || !conNombre.ok || otra.ok) return false;
            const nueva = raFichaDesdeAtender(ok.p, [], now).ficha;
            const mismasIni = raFichaDesdeAtender(ok.p, [{ id: "px_otro", ini: "A.R.P.", edad: "70" }], now);
            const misma = raFichaDesdeAtender(ok.p, [{ id: "px_1", ini: "A.R.P.", edad: "41", rxPacienteId: "px_vr7" }], now);
            const txt = JSON.stringify(nueva) + JSON.stringify(conNombre.p);
            return nueva.ini === "A.R.P." && nueva.edad === "40" && nueva.sexo === "F" && nueva.alergias === "Penicilinas" && nueva.dx === "Trastorno depresivo mayor" && nueva.rxPacienteId === "px_vr7" &&
              conNombre.p.ini === "A.R.P." && !/Ruiz|Prueba/.test(txt) && mismasIni.nueva === true && misma.nueva === false && misma.ficha.id === "px_1" && misma.ficha.edad === "41" &&
              raIniciales("Ana Ruiz Prueba") === "A.R.P." && raIniciales("a.r.p.") === "A.R.P." && !!document.getElementById("btn-consulta-expediente");
          }],
          ["v1.26 Bloque 4: barra guiada del paciente activo, solo iniciales (oculta sin paciente; Ficha → Escalas / HC → Nota → Receta y cierre) y «Historia Clínica» abre la HC NOM-004", () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
            const pill = $("btn-nota-hc");
            if (!pill || pill.dataset.ntype || !/NOM-004/.test(pill.textContent)) return false;
            const prevFichas = LS.getRaw(STORAGE_KEYS.fichas, ""), prevAct = LS.getRaw(STORAGE_KEYS.activeFicha, ""), svOpen = raHc.open;
            const panelActivo = document.querySelector(".tab-panel.active"), tabPrev = panelActivo ? panelActivo.id.replace(/^tab-/, "") : "escalas";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
            try {
              raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 y la píldora llegan a la HC NOM-004 */
              localStorage.removeItem(STORAGE_KEYS.fichas); LS.setRaw(STORAGE_KEYS.activeFicha, "");
              raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              LS.set(STORAGE_KEYS.fichas, [{ id: "px_pasos", ts: Date.now(), ini: "J.P.", edad: "34", sexo: "M", cama: "", alergias: "", dx: "", pend: "" }]);
              LS.setRaw(STORAGE_KEYS.activeFicha, "px_pasos");
              switchTab("escalas");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === "J.P. · 34 a" &&
                /Escalas \/ HC/.test(on()) && /Siguiente paso: Nota →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
              pill.click();
              switchTab("notas");
              medio = /Nota/.test(on()) && /Siguiente paso: Receta y cierre →/.test(raPasos.el.textContent);
              switchTab("rx");
              fin = /Receta y cierre/.test(on()) && /Guardar consulta en Expediente/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally {
              raHc.open = svOpen;
              if (prevFichas) LS.setRaw(STORAGE_KEYS.fichas, prevFichas); else localStorage.removeItem(STORAGE_KEYS.fichas);
              LS.setRaw(STORAGE_KEYS.activeFicha, prevAct);
              switchTab(tabPrev);
            }
            return sinPx && inicio && medio && fin && abrioHc === 2;
          }],
          ["v1.27 Fase D: la Historia clínica NOM-004 viaja al Expediente con la consulta completa, solo con iniciales (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = STORAGE_KEYS.hc, prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
            const nota = { formato: "ra-nota-borrador", origen: { app: "psiq", nombre: "Psiq Assist", version: "1.27" }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: "psiq", fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
              doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = "Insomnio de 3 semanas";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "psiq" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" && b.paciente.iniciales === "J.P." &&
              b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === "Insomnio de 3 semanas" && b.hc.identificacion.extendida === null && b.hc.caduca === null &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }],
          ["v1.28 Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla", () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === "Buscar escala, urgencia, fármaco o protocolo" && !!q.getAttribute("placeholder");
          }],
          ["v1.29 Accesibilidad: los 21 reactivos de CIWA-Ar y COWS (el nombre del reactivo, no solo el puntaje) y la nota tienen nombre para lector de pantalla (no se ven al abrir)", () => {
            const nombrado = (sel) => { const fila = sel.closest(".scale-row"); const q = fila && fila.querySelector(".scale-q"); return !!q && q.textContent.trim().length > 2 && sel.getAttribute("aria-label") === q.textContent; };
            const ciwa = [...document.querySelectorAll("#ciwa-items select")], cows = [...document.querySelectorAll("#cows-items select")];
            const nota = document.getElementById("nota-output");
            return ciwa.length === 10 && cows.length === 11 && ciwa.every(nombrado) && cows.every(nombrado) && !!nota && nota.getAttribute("aria-label") === "Nota clínica generada";
          }],
          ["v1.30 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.querySelector("img.brand-mark"); const marca = !!s && s.getAttribute("src") === "./icon.svg"; const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; }],
          ["v1.31 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); }],
          ["v1.32 Captura rápida y sin datos inventados: botón (+), «Escríbelo todo junto», escalas por paciente y campos sin relleno (RACaptura 1.0)", () => { var C = window.RACaptura; if (!C || C.version !== "1.0.0" || !document.getElementById("ra-cap-t")) return false; var r = C.leer("Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía"); var n = C.leer("Ana 40 F no es alérgica a medicamentos"); if (r.nombre !== "Rosa Pérez" || r.edad !== 61 || r.sexo !== "F" || r.peso !== 58 || !r.betalactamico || n.alergias !== "Negadas" || n.betalactamico) return false; return !!document.getElementById("ra-mas") && document.getElementById("ficha-sexo").options[0].value === "" && isNaN(calcLitioATC({ qrs: 116, kg: "" }).bicarbMin); }]
      ];
        return tests;
  }
};
