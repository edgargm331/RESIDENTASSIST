/* USMLE · autodiagnóstico determinístico de Resident Assist (apps/usmle/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["usmle"] = function (__raAmbito) {
  with (__raAmbito) {
    return async function () {
      if (runSelfTest.busy) return null;
      runSelfTest.busy = true; $("btn-run-selftest").disabled = true;
      const out = [], realStore = window.localStorage, realRun = S.run, realSim = S.sim;
      const antes = JSON.stringify(bkCollect(window.localStorage));
      const t = async (name, fn) => { let pass = false, det = ""; try { pass = !!(await fn()); } catch (e) { det = e.message; } out.push({ name, pass, det }); };
      store = memStore({});
      try {
        const DIA = "2026-12-05";
        const bMed = bancoPrueba("med", "med", 30), bPeds = bancoPrueba("peds", "peds", 10), bOb = bancoPrueba("obgyn", "obgyn", 8), bPs = bancoPrueba("psych", "psych", 6), bSx = bancoPrueba("surg", "surg", 6), bS1 = bancoPrueba("stepone", "med", 3, "1");
        const perlasP = { schema_version: "1.0", modulo: "srs", titulo: "P", autor_responsable: "A", estado: "borrador", mazos: [{ id: "pharm", nombre: "Pharm" }, { id: "micro", nombre: "Micro" }], perlas: Array.from({ length: 30 }, (_, i) => ({ id: "usmle_p_pharm_" + String(i + 1).padStart(3, "0"), mazo: i % 2 ? "pharm" : "micro", f: "Test front", r: "Back", ref: "Ref." })) };
        const DT = indexar([bMed, bPeds, bOb, bPs, bSx, bS1], perlasP);
        const clonar = (o) => JSON.parse(JSON.stringify(o));
        const fila = (n, f) => Array.from({ length: n }, (_, k) => ({ c: f ? f(k) : "x" + k, rid: "y" + k }));
        await t("01. Configuración: prefijo ra_v1_usmle_ y caché usmle-", () => USMLE_CFG.prefix === "ra_v1_usmle_" && /^usmle-v/.test(USMLE_CFG.cacheName));
        await t("02. KE() escribe solo claves con prefijo propio", () => { lsSet(KE("x"), 1); return store.length === 1 && store.key(0) === "ra_v1_usmle_x"; });
        await t("03. K() de tema compartido es ra_v1_theme", () => K("theme") === "ra_v1_theme");
        await t("04. addDays cruza mes y año", () => addDays("2026-12-30", 3) === "2027-01-02" && addDays("2026-02-28", 1) === "2026-03-01");
        await t("05. Cuenta regresiva: diasEntre exacto (incluye año bisiesto)", () => diasEntre("2027-01-01", "2027-09-01") === 243 && diasEntre("2028-02-28", "2028-03-01") === 2 && diasEntre(DIA, DIA) === 0);
        await t("06. SM-2: primera «Bien» → 1 día", () => { const s = sm2(null, 4, DIA); return s.int === 1 && s.rep === 1 && s.due === "2026-12-06"; });
        await t("07. SM-2: segunda «Bien» → 6 días", () => { const s = sm2(sm2(null, 4, DIA), 4, DIA); return s.int === 6 && s.due === "2026-12-11"; });
        await t("08. SM-2: «Otra vez» reinicia y cuenta lapso", () => { const s = sm2(sm2(sm2(null, 4, DIA), 4, DIA), 1, DIA); return s.rep === 0 && s.int === 0 && s.lap === 1 && s.due === DIA; });
        await t("09. SM-2: facilidad nunca baja de 1.3", () => { let s = null; for (let i = 0; i < 12; i++) s = sm2(s, 1, DIA); return s.ef === 1.3; });
        await t("10. SM-2: «Fácil» sube la facilidad y «Difícil» la baja", () => { const b = sm2(sm2(null, 4, DIA), 4, DIA); return sm2(b, 5, DIA).ef > b.ef && sm2(b, 3, DIA).ef < b.ef && sm2(sm2(b, 5, DIA), 4, DIA).int > sm2(sm2(b, 3, DIA), 4, DIA).int && intervaloTxt(null, 1, DIA) === "hoy"; });
        await t("11. Azar con semilla determinista (mulberry32)", () => { const a = mulberry32(42), b = mulberry32(42); return [a(), a(), a()].join() === [b(), b(), b()].join(); });
        await t("12. barajar conserva todos los elementos", () => { const x = barajar([1, 2, 3, 4, 5, 6], mulberry32(7)); return x.length === 6 && x.slice().sort().join() === "1,2,3,4,5,6"; });
        await t("13. Esquema: banco de prueba válido", () => SCH.validarBanco(bMed).length === 0 && SCH.validarBanco(bS1).length === 0);
        await t("14. Esquema: acepta de 4 a 9 opciones y rechaza 3 o 10", () => {
          const conN = (n) => { const b = clonar(bMed), r = b.casos[0].reactivos[0]; r.opciones = Array.from({ length: n }, (_, i) => "Choice " + i); r.correcta = 0; r.descarte_distractores = Array.from({ length: Math.max(n - 1, 0) }, (_, i) => "Discarded " + i); return SCH.validarBanco(b).length; };
          return conN(4) === 0 && conN(9) === 0 && conN(3) > 0 && conN(10) > 0 && LETRAS.length === 9;
        });
        await t("15. Esquema: descarte de distractores debe ser uno por opción incorrecta", () => { const b = clonar(bMed); b.casos[0].reactivos[0].descarte_distractores.pop(); return SCH.validarBanco(b).length > 0; });
        await t("16. Esquema: rechaza step, disciplina, sistema y enfoque inválidos", () => [["step", "2"], ["disciplina", "mi"], ["sistema", "otro"]].every(([k, v]) => { const b = clonar(bMed); b.casos[0][k] = v; return SCH.validarBanco(b).length > 0; }) && (() => { const c = clonar(bMed); c.casos[0].reactivos[0].enfoque = "otro"; return SCH.validarBanco(c).length > 0; })());
        await t("17. Esquema: detecta dato identificable (SSN, expediente) en la viñeta", () => { const b = clonar(bMed); b.casos[0].vineta += " SSN 123-45-6789"; const c = clonar(bMed); c.casos[0].vineta += " MRN 00123456"; return SCH.validarBanco(b).some((e) => /identificable/.test(e)) && SCH.validarBanco(c).some((e) => /identificable/.test(e)); });
        await t("18. Esquema: 1 a 3 preguntas por caso", () => { const a = clonar(bMed); a.casos[0].reactivos = a.casos[0].reactivos.slice(0, 1); const b = clonar(bMed); const r = b.casos[0].reactivos; r.push(Object.assign({}, r[0], { id: b.casos[0].id + "_r3" }), Object.assign({}, r[0], { id: b.casos[0].id + "_r4" })); return SCH.validarBanco(a).length === 0 && SCH.validarBanco(b).length > 0; });
        await t("19. Esquema: perlas válidas y mazo no declarado", () => { const p = clonar(perlasP); p.perlas[0].mazo = "otro"; return SCH.validarPerlas(perlasP).length === 0 && SCH.validarPerlas(p).length > 0; });
        await t("20. Esquema: índice y ids repetidos entre bancos", () => SCH.validarIndice({ schema_version: "1.0", bancos: [{ archivo: "a.json", tipo: "casos" }] }).length === 0 && SCH.validarConjunto([bMed, clonar(bMed)]).length > 0);
        await t("21. Bancos cargados: sin errores, ≥ 35 casos, ≥ 40 preguntas y ≥ 30 perlas", () => S.D && S.D.errores.length === 0 && S.D.casos.length >= 35 && Object.keys(S.D.rx).length >= 40 && S.D.perlas.length >= 30);
        await t("22. Todos los archivos del índice se descargan y cumplen el esquema", async () => {
          const ix = await getJSON("./data/manifest-index.json"); if (SCH.validarIndice(ix).length) return false;
          const bancos = [];
          for (const b of ix.bancos) { const j = await getJSON("./data/" + b.archivo); const e = b.tipo === "perlas" ? SCH.validarPerlas(j) : SCH.validarBanco(j); if (e.length) throw new Error(b.archivo + ": " + e[0]); if (b.tipo === "casos") bancos.push(j); }
          return SCH.validarConjunto(bancos).length === 0;
        });
        const simP = { items: DT.casos.slice(0, 6).reduce((a, c) => a.concat(c.reactivos.map((r) => ({ c: c.id, rid: r.id }))), []), resp: {}, flags: { 0: true, 5: true }, tpo: {} };
        simP.items.forEach((it, k) => { if (k < 6) simP.resp[k] = DT.rx[it.rid].r.correcta; else if (k < 10) simP.resp[k] = (DT.rx[it.rid].r.correcta + 1) % 5; simP.tpo[k] = 30000; });
        const resP = calificar(simP, DT);
        await t("23. Calificación: % de aciertos con un decimal", () => resP.total === 12 && resP.correctas === 6 && resP.score === 50);
        await t("24. Calificación: sin respuesta cuenta como incorrecta y se reporta", () => resP.sinResp === 2 && resP.marcadas === 2);
        await t("25. Calificación: tiempo promedio por pregunta", () => resP.tPromSeg === 30);
        await t("26. Curva de fatiga: aciertos por cuartil", () => resP.fatiga.join() === "100,100,0,0");
        await t("27. Desglose por disciplina", () => { const it = [{ c: bPeds.casos[0].id, rid: bPeds.casos[0].reactivos[0].id }, { c: bMed.casos[0].id, rid: bMed.casos[0].reactivos[0].id }]; const r = calificar({ items: it, resp: { 0: DT.rx[it[0].rid].r.correcta }, flags: {}, tpo: {} }, DT); return r.por.peds.n === 1 && r.por.peds.ok === 1 && r.por.med.n === 1 && r.por.med.ok === 0; });
        await t("28. Armado de simulacro determinista con semilla", () => JSON.stringify(armarSimulacro(DT, "medio", 50, mulberry32(9))) === JSON.stringify(armarSimulacro(DT, "medio", 50, mulberry32(9))));
        await t("29. Bloque: respeta N y no repite preguntas", () => { const s = armarSimulacro(DT, "bloque", 20, mulberry32(3)); return s.length === 20 && new Set(s.map((x) => x.rid)).size === 20; });
        await t("30. Reparto por disciplina del Step 2 CK (Med 50, Pedi 19, GyO 13, Psiq 10, Cx 8 de 100)", () => { const s = armarSimulacro(DT, "medio", 100, mulberry32(5)), n = (d) => s.filter((x) => DT.rx[x.rid].c.disciplina === d).length; return s.length === 100 && n("med") === 50 && n("peds") === 19 && n("obgyn") === 13 && n("psych") === 10 && n("surg") === 8; });
        await t("31. Casos de varias preguntas quedan juntos y en orden", () => { const s = armarSimulacro(DT, "medio", 40, mulberry32(11)); for (let k = 1; k < s.length; k++) { if (s[k].c === s[k - 1].c && DT.rx[s[k].rid].n !== DT.rx[s[k - 1].rid].n + 1) return false; } return true; });
        await t("32. Modos Step 2 CK excluyen preguntas de otros Steps; especial de ética solo usa ética", () => { const s = armarSimulacro(DT, "etica", 20, mulberry32(2)); return disponibles(DT, "completo") === Object.keys(DT.rx).length - 6 && armarSimulacro(DT, "completo", 316, mulberry32(1)).every((x) => DT.rx[x.rid].c.step === "2ck") && s.length === 20 && s.every((x) => esEtica(DT.rx[x.rid].c)); });
        await t("33. Filtros: disciplina, alto rendimiento y urgencias", () => filtrarCasos(DT, { troncal: "peds" }, {}).length === 10 && filtrarCasos(DT, { alto: true, troncal: "peds" }, {}).length === 5 && filtrarCasos(DT, { urg: true }, {}).every((c) => c.etiquetas.indexOf("emergency") >= 0));
        await t("34. Filtros: «Solo mis errores» y «No resueltos»", () => { const c0 = bMed.casos[0]; const R = { [c0.reactivos[0].id]: { n: 1, ok: 0, uok: false } }; c0.reactivos.forEach((r) => { if (!R[r.id]) R[r.id] = { n: 1, ok: 1, uok: true }; }); return filtrarCasos(DT, { errores: true }, R).length === 1 && filtrarCasos(DT, { noResueltos: true }, R).length === DT.casos.length - 1; });
        await t("35. Registrar respuesta actualiza intentos y meta diaria", () => { const rid = bMed.casos[0].reactivos[0].id; registrar(rid, true, DIA); registrar(rid, false, DIA); const x = resp()[rid]; return x.n === 2 && x.ok === 1 && x.uok === false && diario()[DIA].r === 2; });
        await t("36. Racha de días seguidos con corte", () => { const d = { "2026-12-05": { r: 3 }, "2026-12-04": { t: 2 }, "2026-12-03": { r: 1 }, "2026-12-01": { r: 9 } }; return racha(d, DIA) === 3 && racha({ "2026-12-04": { r: 1 } }, DIA) === 1 && racha({}, DIA) === 0; });
        await t("37. Semáforo: rojo < 60, ámbar 60–74, verde ≥ 75", () => semaforo(59, 100) === "rojo" && semaforo(60, 100) === "ambar" && semaforo(74, 100) === "ambar" && semaforo(75, 100) === "verde" && semaforo(0, 0) === null);
        await t("38. Punto débil: tema con menor acierto (≥ 3 intentos) y análisis por sistema", () => { const c = bPeds.casos; const R = {}; [c[0], c[3]].forEach((x) => x.reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; })); c[1].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 1 }; }); const agg = agregar(DT, R), d = puntoDebil(agg); return d && d.bucket === "peds" && d.subtema === "Subtema 0" && d.p === 0 && agg.sistemas.length === 2 && agg.sistemas[0].sistema === "social_sciences"; });
        await t("39. Cola SRS: vencidas primero y tope de nuevas por día", () => { const st = { usmle_p_pharm_002: { due: "2026-12-01", ini: "2026-11-01" }, usmle_p_pharm_004: { due: "2026-12-04", ini: "2026-11-01" }, usmle_p_pharm_006: { due: "2026-12-20", ini: "2026-11-01" } }; const q = colaSRS(DT.perlas, st, "pharm", DIA, 5); return q.length === 7 && q[0].id === "usmle_p_pharm_002" && q[1].id === "usmle_p_pharm_004" && q.every((p) => p.mazo === "pharm"); });
        await t("40. Cola SRS: descuenta las nuevas ya vistas hoy", () => { const st = { usmle_p_pharm_001: { due: "2026-12-06", ini: DIA }, usmle_p_pharm_003: { due: "2026-12-06", ini: DIA } }; return colaSRS(DT.perlas, st, "todos", DIA, 5).length === 3; });
        await t("41. Mis perlas: agregar desde una pregunta sin duplicar", () => { const rid = bMed.casos[1].reactivos[0].id; return agregarPerla(DT, rid) === true && agregarPerla(DT, rid) === false && misPerlas().length === 1 && misPerlas()[0].mazo === "mias" && misPerlas()[0].ref === "Test guideline 2024"; });
        await t("42. Simulacro en pausa sobrevive a recarga (persistencia)", () => { const s = nuevoSim("medio", armarSimulacro(DT, "medio", 40, mulberry32(4)), 30); s.resp[3] = 2; s.flags[7] = true; s.i = 9; S.sim = s; guardarSim(); const g = simGuardado(); S.sim = null; return g && g.i === 9 && g.resp[3] === 2 && g.flags[7] === true && g.durBloqueMs === 30 * 60000 && g.lim.join() === s.lim.join() && g.bloques === s.bloques; });
        await t("43. Reloj: tope de 2 s por tick, tiempo por pregunta y fin de bloque", () => { const s = nuevoSim("bloque", fila(1), 0.05); const f1 = avanzarTiempo(s, 60000); const f2 = avanzarTiempo(s, 1000); return s.usadoBloqueMs === 3000 && s.tpo[0] === 3000 && f1 === false && f2 === true; });
        await t("44. Bloques: Step 2 CK completo = 16 bloques de 19–20 preguntas (316)", () => { const l = limitesBloques(fila(316), 16, 20), tam = l.slice(1).map((v, k) => v - l[k]); return l.length === 17 && l[16] === 316 && Math.max.apply(null, tam) === 20 && Math.min.apply(null, tam) === 19; });
        await t("45. Bloques: nunca parten un caso de varias preguntas", () => { const it = fila(40, (k) => (k === 0 ? "solo" : "p" + Math.floor((k - 1) / 2))); const l = limitesBloques(it, 2, 20); return l.join() === "0,21,40" && limitesBloques(fila(20), 8, 20).join() === "0,20" && limitesBloques(fila(0), 1, 20).join() === "0,0"; });
        await t("46. Candado: al cerrar un bloque ya no se regresa y el reloj del bloque reinicia", () => { const s = nuevoSim("medio", fila(40), 30); s.i = 19; s.usadoBloqueMs = 1000; const a = pasarBloque(s), r1 = rangoBloque(s).join(); const ok2 = iniciarSiguiente(s); return a === "descanso" && r1 === "0,20" && ok2 && s.bloque === 2 && s.i === 20 && rangoBloque(s).join() === "20,40" && s.usadoBloqueMs === 0 && pasarBloque(s) === "fin" && iniciarSiguiente(s) === false; });
        await t("47. Bolsa de descanso: se descuenta con tope de 2 s y avisa al excederse", () => { const s = nuevoSim("completo", fila(40), 30); s.descansoMs = 3000; const r1 = contarDescanso(s, 60000), r2 = contarDescanso(s, 2000); return nuevoSim("completo", fila(40), 30).descansoMs === 55 * 60000 && r1 === 1000 && r2 === -1000 && relojDescanso(r2) === "+0:01"; });
        await t("48. Perfil: normaliza valores inválidos (Step 2 CK por defecto)", () => { lsSet(KE("perfil"), { fecha: "mañana", esp: "zzz", objMin: 90, objMax: 50, meta: -3 }); const p = perfil(); return p.fecha === "" && p.esp === "2ck" && p.objMin === 50 && p.objMax === 90 && p.meta === 40 && espNombre("2ck") === "Step 2 CK"; });
        await t("49. Respaldo: solo junta claves ra_v1_usmle_* y 600,000 iteraciones por defecto", () => { const m = memStore({ ra_v1_usmle_a: "1", ra_v1_enarm_b: "x", ra_v1_apikey: "s", ra_v1_proxy_token: "t", ra_v1_study_x: "2", tyo_x: "3" }); return Object.keys(bkCollect(m)).join() === "ra_v1_usmle_a" && BK_ITER === 600000 && (!RAC || RAC.crypto.ITER === 600000); });
        await t("50. Respaldo: cifrar y descifrar ida y vuelta (AES-GCM 256)", async () => { const env = await bkSeal({ ra_v1_usmle_a: "1" }, "clave-prueba-1", 1000); const r = await bkOpen(env, "clave-prueba-1"); return env.format === BK_FORMAT && env.app === "usmle" && !JSON.stringify(env).includes("ra_v1_usmle_a") && r.ra_v1_usmle_a === "1"; });
        await t("51. Respaldo: contraseña incorrecta falla y se descartan claves ajenas", async () => { const env = await bkSeal({ ra_v1_usmle_a: "1", ra_v1_apikey: "s", ra_v1_enarm_x: "2" }, "clave-prueba-1", 1000); let fallo = false; try { await bkOpen(env, "otra-clave-22"); } catch (_) { fallo = true; } const r = await bkOpen(env, "clave-prueba-1"); return fallo && Object.keys(r).join() === "ra_v1_usmle_a"; });
        await t("52. Banco real: sin sesgo de letra correcta y CAD con K < 3.5 → potasio antes de insulina", () => {
          const r = S.D && S.D.rx.usmle_med_c004_r1, sg = SCH.sesgoCorrectas(S.D ? S.D.bancos : []);
          return !!r && /potassium chloride before starting insulin/i.test(r.r.opciones[r.r.correcta]) && /below 3\.5 mEq\/L/.test(r.r.explicacion) && sg.total >= 40 && !sg.sesgo;
        });
        await t("53. Viñetas y preguntas marcadas en inglés (lang=\"en\")", () => { const c = DT.casos[0]; return /<p lang="en"/.test(vinetaHtml(c)) && /<p lang="en">/.test(feedbackHtml(c, c.reactivos[0], 0)) && /Test guideline 2024/.test(feedbackHtml(c, c.reactivos[0], 0)); });
        await t("54. Pestaña y panel Plan montados en USMLE Assist", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
        await t("55. generarPlanUsmle arma 14 días, prioriza disciplina débil y respeta guardia", () => {
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: DIA, nombre: "ABCD" }));
          const c = bPeds.casos; const R = {}; [c[0], c[3]].forEach((x) => x.reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; })); lsSet(KE("resp"), R);
          const p = generarPlanUsmle(DT, { bloques: 2, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, DIA);
          return p.length === 14 && p[0].guardia === "guardia" && p[0].dur === 15 && p.some((x) => x.accion === "debil" && x.bucket === "peds");
        });
        await t("56. syncUsmleARitmo escribe bloques en ra_v1_ritmo_acts sin duplicar", () => {
          const r1 = syncUsmleARitmo(generarPlanUsmle(DT, planCfg(), DIA));
          const r2 = syncUsmleARitmo(generarPlanUsmle(DT, planCfg(), DIA));
          const acts = window.RARitmo ? window.RARitmo.getActs(store) : [];
          return !window.RARitmo || (r1.ok && r2.ok && acts.length === 14 && acts.every((a) => String(a.sourceKey || "").indexOf("plan:usmle:") === 0));
        });
        await t("57. Exportación .ics de USMLE genera VCALENDAR y VALARM", () => {
          if (!window.RARitmo) return true;
          const ics = window.RARitmo.buildICS(generarPlanUsmle(DT, planCfg(), DIA).slice(0, 3), "USMLE Plan");
          return /BEGIN:VCALENDAR/.test(ics) && /VALARM/.test(ics) && /END:VCALENDAR/.test(ics);
        });
        await t("58. renderPlan dibuja 14 días en #plan-body", () => { renderPlan(); return document.querySelectorAll("#plan-body .plan-day").length === 14; });
        await t("59. Resiste arranque sin window.RARitmo (/core/** bloqueado)", () => {
          const prev = window.RARitmo; window.RARitmo = undefined;
          let ok = false; try { ok = generarPlanUsmle(DT, planCfg(), DIA).length === 14; } finally { window.RARitmo = prev; }
          return ok;
        });
        const conDT = (fn) => { const D0 = S.D; S.D = DT; try { return fn(); } finally { if (S.D === DT) S.D = D0; } };
        await t("60. Cinco pestañas; «Practicar» agrupa Casos y Perlas; «Progreso» reemplaza a Diagnóstico", () => {
          const n = document.querySelectorAll(".bottom-nav .nav-btn").length, segs = document.querySelectorAll("#tab-casos [data-pseg], #tab-perlas [data-pseg]").length;
          return n === 5 && segs === 4 && navDe("perlas") === "casos" && navDe("sim") === "sim" && /Progreso/.test($("tab-diag").textContent) && !!document.querySelector('.nav-btn[data-tab="casos"] #nav-due');
        });
        await t("61. RA_FLOW 1.0: aviso hablado, barra de avance accesible y movimiento reducido", () => {
          RAFlow.say("prueba"); const sr = document.getElementById("ra-sr"), top = RAFlow.top({ i: 1, n: 4, left: "a", right: "b" });
          const rm = Array.from(document.styleSheets).some((ss) => { try { return Array.from(ss.cssRules).some((r) => /reduced-motion/.test(r.conditionText || r.cssText || "")); } catch (_) { return false; } });
          return RAFlow.version === "1.0" && sr && sr.getAttribute("aria-live") === "assertive" && /data-ra-run/.test(top) && /aria-valuenow="1"/.test(top) && /width:25%/.test(top) && rm;
        });
        await t("62. Sesión a medias: se guarda en ra_v1_usmle_sesion y se retoma", () => conDT(() => {
          const items = itemsDeCasos(S.D.casos.slice(0, 6)).slice(0, 3);
          S.run = { kind: "estudio", items, i: 1, sel: 0, ok: 1, titulo: "Prueba", volver: "casos", err: [] };
          guardarSesion(); const s = leerSesion();
          const ok = !!store.getItem("ra_v1_usmle_sesion") && s && s.i === 2 && s.items.length === 3 && s.items[2].rid === items[2].rid && s.volver === "casos" && / 3 de 3$/.test(sesionTxt(s).s);
          S.run.i = 2; S.run.sel = 1; guardarSesion(); return ok && leerSesion() === null;
        }));
        await t("63. Perla: tocar voltea y deslizar a la derecha califica «La sabía» (SM-2 = 4)", () => conDT(() => {
          const prevTab = S.tab, prevAct = (document.querySelector(".tab-panel.active") || {}).id, act = (id) => document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === id));
          try {
            lsSet(KE("srs"), {}); const cola = todasPerlas(S.D).slice(0, 2);
            S.sim = null; S.run = { kind: "cards", items: cola.slice(), i: 0, shown: false, hechas: 0, otra: new Set() }; S.tab = "run"; act("tab-run"); drawCard();
            const g1 = RAFlow.gesto(0, 0), volteada = S.run.shown === true && !!$("run-body").querySelector(".flash-r");
            const g2 = RAFlow.gesto(130, 5), st = srs()[cola[0].id];
            return g1 === "voltear" && volteada && g2 === "derecha" && st && st.rep === 1 && S.run.i === 1;
          } finally { act(prevAct); S.tab = prevTab; $("run-body").innerHTML = ""; S.run = null; }
        }));
        await t("64. Teclado: «1» responde la opción A y Enter pasa a la siguiente", () => conDT(() => {
          const prevTab = S.tab, prevAct = (document.querySelector(".tab-panel.active") || {}).id, act = (id) => document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === id));
          const ev = (key) => ({ key, target: document.body, defaultPrevented: false, preventDefault() {} });
          const sh = $("sheet"), shOpen = sh.classList.contains("open"); sh.classList.remove("open");
          try {
            startEstudio(itemsDeCasos(S.D.casos.slice(0, 4)).slice(0, 2), "Prueba", "hoy");
            const k1 = RAFlow.key(ev("1")), resp1 = S.run.sel === 0 && !!$("run-body").querySelector(".ra-fb") && /Correcto|Incorrecto/.test(RAFlow.last);
            const k2 = RAFlow.key(ev("Enter"));
            return k1 && resp1 && k2 && S.run.i === 1 && S.run.sel === null;
          } finally { if (shOpen) sh.classList.add("open"); act(prevAct); S.tab = prevTab; $("run-body").innerHTML = ""; S.run = null; }
        }));
        await t("65. «Estudiar ahora» en Hoy: un toque al bloque o a las perlas vencidas", () => conDT(() => {
          renderHoy(); const b = $("btn-estudiar");
          return !!b && /Estudiar ahora/.test(b.textContent) && /10 preguntas/.test(b.textContent) && typeof estudiarAhora === "function";
        }));
        await t("66. Escritorio: hoja compartida ra-ds-1.0.css y pantalla enfocada centrada sin barra lateral", () => {
          const link = document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]');
          const css = Array.from(document.querySelectorAll("style")).map((x) => x.textContent).join("\n");
          return !!link && /body\.ra-foco:has\(\.bottom-nav\) \{ padding-left: 0 !important; \}/.test(css);
        });
        await t("67. Banco real Step 1: 296 casos, 560 preguntas (step 1), ≥ 50 perlas y sin sesgo", () => {
          const c1 = S.D ? S.D.casos.filter((c) => c.step === "1") : [], q1 = c1.reduce((a, c) => a + c.reactivos.length, 0);
          const sg = SCH.sesgoCorrectas(S.D ? S.D.bancos : []);
          return c1.length === 296 && q1 === 560 && S.D.perlas.length >= 50 && !sg.sesgo;
        });
        await t("68. Modos Step 1: 14 bloques × 30 min (280 q), descanso 55 min y solo preguntas step 1", () => {
          const l = limitesBloques(fila(280), 14, 20), tam = l.slice(1).map((v, k) => v - l[k]);
          const simS1 = armarSimulacro(DT, "s1_completo", 6, mulberry32(8));
          const obj = nuevoSim("s1_completo", fila(280), 30);
          return MODOS.s1_completo.bloques === 14 && obj.descansoMs === 55 * 60000 && l.length === 15 && Math.max.apply(null, tam) === 20 && Math.min.apply(null, tam) === 20 && simS1.length === 6 && simS1.every((x) => DT.rx[x.rid].c.step === "1");
        });
        await t("69. Filtros Step 1: por sistema y enfoque mecanismo/fármaco", () => {
          const b1 = bancoPrueba("stepone", "med", 4, "1");
          b1.casos[0].sistema = "endocrine"; b1.casos[0].reactivos[0].enfoque = "mechanism";
          b1.casos[1].sistema = "cardiovascular"; b1.casos[1].reactivos[0].enfoque = "pharmacotherapy";
          const d1 = indexar([b1], null);
          return filtrarCasos(d1, { step: "1", sistema: "endocrine" }, {}).length === 1 && filtrarCasos(d1, { step: "1", mecanismo: true }, {}).length === 2;
        });
        await t("70. Calificación y agregación: desglose por sistema (porSis) y filtro por Step", () => {
          const b2 = bancoPrueba("med", "med", 2, "2ck"), b1 = bancoPrueba("stepone", "med", 2, "1");
          b1.casos[0].sistema = "renal_urinary"; b1.casos[1].sistema = "endocrine";
          const dMix = indexar([b2, b1], null);
          const items = [{ c: b1.casos[0].id, rid: b1.casos[0].reactivos[0].id }, { c: b1.casos[1].id, rid: b1.casos[1].reactivos[0].id }];
          const resS1 = calificar({ items, resp: { 0: dMix.rx[items[0].rid].r.correcta }, flags: {}, tpo: {} }, dMix);
          const Rmix = { [items[0].rid]: { n: 3, ok: 3 }, [b2.casos[0].reactivos[0].id]: { n: 3, ok: 0 } };
          const agg1 = agregar(dMix, Rmix, "1"), agg2 = agregar(dMix, Rmix, "2ck");
          return resS1.porSis.renal_urinary.ok === 1 && resS1.porSis.endocrine.ok === 0 && agg1.sistemas.length === 1 && agg2.subtemas.length === 1;
        });
        await t("71. generarPlanUsmle en modo Step 1 rota sistemas y genera simulación Step 1", () => {
          lsSet(KE("perfil"), { esp: "1", meta: 40, objMin: 65, objMax: 75 });
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: DIA, nombre: "ABCD" }));
          const p1 = generarPlanUsmle(DT, { bloques: 2, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, DIA);
          return p1.length === 14 && p1.some((x) => x.accion === "sim" && /Step 1/.test(x.title)) && p1.some((x) => x.sistema && x.accion === "casos");
        });
        await t("72. Selector de Step cambia entre Step 1 y Step 2 CK y persiste en ra_v1_usmle_perfil", () => {
          return conDT(() => {
            setStepActivo("1");
            const es1 = stepActivo() === "1" && perfil().esp === "1";
            setStepActivo("2ck");
            return es1 && stepActivo() === "2ck" && perfil().esp === "2ck";
          });
        });
        await t("73. v1.6 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["usmle"] === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('await t("01. Configuración: prefijo ra_v1_usmle_') >= 0));
        await t("74. v1.7 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
          const R = window.RASheet;
          if (!R || R.version !== "1.0.0") return false;
          const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
          return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
        });
        await t("75. Step 1 real cubre los 18 sistemas y mantiene los 316 reactivos de Step 2 CK aparte", () => {
          const cs = S.D.casos.filter((c) => c.step === "1");
          return new Set(cs.map((c) => c.sistema)).size === 18 &&
            cs.every((c) => c.reactivos.length <= 2) &&
            S.D.casos.filter((c) => c.step === "2ck").reduce((n, c) => n + c.reactivos.length, 0) === 316 &&
            disponibles(S.D, "s1_etica") >= 20 && disponibles(S.D, "s1_mecanismo") >= 20;
        });
        await t("76. Step 1 real arma bloques de 20 sin duplicar preguntas ni separar viñetas", () => {
          return ["s1_bloque", "s1_medio", "s1_a", "s1_b", "s1_completo", "s1_etica", "s1_mecanismo"].every((modo) => {
            const m = MODOS[modo], items = armarSimulacro(S.D, modo, m.n, mulberry32(18));
            const lim = limitesBloques(items, m.bloques, 20);
            return items.length === m.n && new Set(items.map((it) => it.rid)).size === m.n &&
              lim.length === m.bloques + 1 && lim.every((fin, i) => fin === 20 * i) &&
              items.every((it, i) => {
                const c = S.D.rx[it.rid].c;
                return c.step === "1" && (c.reactivos.length === 1 ||
                  (i % 2 === 0 ? items[i + 1].c === it.c : items[i - 1].c === it.c));
              });
          });
        });
        await t("77. Los exámenes A y B cubren Step 1 sin compartir preguntas", () => {
          const a = armarSimulacro(S.D, "s1_a", 280, mulberry32(12));
          const b = armarSimulacro(S.D, "s1_b", 280, mulberry32(13));
          const ids = new Set(a.concat(b).map((it) => it.rid));
          return a.length === 280 && b.length === 280 && ids.size === 560 &&
            a.every((it) => S.D.rx[it.rid].c.formulario == null) &&
            b.every((it) => S.D.rx[it.rid].c.formulario === "B") &&
            S.D.casos.filter((c) => c.step === "1").every((c) => c.reactivos.every((r) => ids.has(r.id)));
        });
        await t("78. El examen mixto usa las dos fuentes y mantiene los 18 sistemas disponibles", () => {
          const items = armarSimulacro(S.D, "s1_completo", 280, mulberry32(19));
          return disponibles(S.D, "s1_completo") === 560 && disponibles(S.D, "s1_a") === 280 &&
            disponibles(S.D, "s1_b") === 280 && new Set(items.map((it) => S.D.rx[it.rid].c.formulario || "A")).size === 2 &&
            new Set(S.D.casos.filter((c) => c.formulario === "B").map((c) => c.sistema)).size === 18;
        });
        await t("79. Step 2 CK incluye 175 casos y 316 preguntas en 16 bloques de 19 o 20", () => {
          const items = armarSimulacro(S.D, "completo", 316, mulberry32(33));
          const lim = limitesBloques(items, 16, 20);
          return items.length === 316 && new Set(items.map((x) => x.rid)).size === 316 &&
            new Set(items.map((x) => x.c)).size === 175 && lim.length === 17 &&
            lim.slice(1).every((b, i) => [19, 20].includes(b - lim[i])) &&
            items.every((x) => S.D.rx[x.rid].c.step === "2ck");
        });
        await t("80. Step 2 CK completa el medio día, el bloque y los especiales sin repetir ni cortar casos", () => {
          return ["medio", "bloque", "etica", "urg"].every((modo) => {
            const items = armarSimulacro(S.D, modo, MODOS[modo].n, mulberry32(7));
            return items.length === MODOS[modo].n && new Set(items.map((x) => x.rid)).size === items.length &&
              items.every((x, i) => S.D.caso[x.c].reactivos.length === 1 ||
                (items[i - 1] && items[i - 1].c === x.c) || (items[i + 1] && items[i + 1].c === x.c));
          });
        });
        await t("81. Accesibilidad: en el simulacro todos los botones tienen nombre para lector de pantalla, también las flechas «Anterior» y «Siguiente»", () => {
          const box = $("run-body"), previo = box.innerHTML;
          try {
            S.sim = nuevoSim("medio", armarSimulacro(S.D, "medio", 40, mulberry32(4)), 30); S.sim.i = 1; drawSim();
            const nombre = (x) => (x.getAttribute("aria-label") || x.textContent).trim(), sx = (a) => box.querySelector('[data-sx="' + a + '"]');
            const b = Array.from(box.querySelectorAll("button")), flechas = nombre(sx("prev")) === "Anterior" && nombre(sx("next")) === "Siguiente";
            S.sim.i = rangoBloque(S.sim)[1] - 1; drawSim();
            return b.length > 7 && b.every(nombre) && flechas && nombre(sx("next")) === "Cerrar bloque" && !sx("next").hasAttribute("aria-label");
          } finally { S.sim = null; box.innerHTML = previo; }
        });
        await t("82. El plan de estudio lee tu rol completo: el de TyO, con vacaciones y cambios de un día (RARitmo 1.0.1)", () => {
          store.removeItem(K("rol"));
          store.setItem("tyo_rol_v60", JSON.stringify({ v: 1, guardias: [{ id: "g1", nombre: "Guardia A-D", n: 4, inicio: "2026-12-22", ent: "07:00", sal: "07:00" }], vacaciones: [{ id: "v1", desde: "2026-12-30", hasta: "2026-12-31", nota: "" }], cambios: [{ id: "c1", fecha: "2026-12-26", gid: "g1", tipo: "quitar" }] }));
          try {
            const p = generarPlanUsmle(DT, { bloques: 2, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, "2026-12-22");
            const dia = (d) => (p.find((x) => x.date === d) || {}).guardia;
            return p.length === 14 && dia("2026-12-22") === "guardia" && dia("2026-12-23") === "posguardia" && dia("2026-12-26") === "libre" && dia("2026-12-27") === "libre" && dia("2026-12-30") === "libre" && dia("2027-01-03") === "guardia";
          } finally { store.removeItem("tyo_rol_v60"); }
        });
        await t("83. v1.13 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; });
        await t("84. v1.14 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); });
        await t("85. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), nat = new RegExp("\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\s*\\(");
          const b = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/) || [])[1];
          return !nat.test(src) && Number(b) === USMLE_CFG.tests && Number(h) === USMLE_CFG.tests && out.length + 1 === USMLE_CFG.tests;
        });
      } finally {
        store = realStore; S.run = realRun; S.sim = realSim; S.fT = "todas"; S.fSis = "todos";
        runSelfTest.busy = false; $("btn-run-selftest").disabled = false;
      }
      const despues = JSON.stringify(bkCollect(window.localStorage));
      out.push({ name: "Integridad: el avance real no cambió", pass: antes === despues, det: "" });
      const total = out.length - 1, integro = out[out.length - 1].pass, okReal = out.slice(0, total).filter((x) => x.pass).length;
      const sum = $("selftest-summary");
      sum.classList.remove("hidden", "ok", "danger");
      sum.classList.add(okReal === total && integro ? "ok" : "danger");
      sum.textContent = (okReal === total && integro ? "✅ " : "❌ ") + okReal + "/" + total + " pruebas" + (integro ? "" : " · el avance real cambió");
      $("selftest-output").innerHTML = out.map((x) => '<div class="test-row' + (x.pass ? "" : " fail") + '">' + (x.pass ? "✓ " : "✗ ") + esc(x.name) + (x.det ? " · " + esc(x.det) : "") + "</div>").join("");
      return out;
    };
  }
};
