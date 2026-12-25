/* MIR · autodiagnóstico determinístico de Resident Assist (apps/mir/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["mir"] = function (__raAmbito) {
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
        const bMed = bancoPrueba("med", "med", 20, "cardiologia"), bCx = bancoPrueba("cx", "cx", 12, "cirugia_general"), bPedi = bancoPrueba("pedi", "pedi", 12, "pediatria"), bGyo = bancoPrueba("gyo", "gyo", 12, "obstetricia"), bPsiq = bancoPrueba("psiq", "psiq", 5, "psiquiatria"), bPrev = bancoPrueba("prev", "prev", 12, "bioestadistica");
        const perlasP = { schema_version: "1.0", titulo: "P", autor_responsable: "A", estado: "borrador", mazos: [{ id: "guias_es", nombre: "Guías" }, { id: "farmacos_cima", nombre: "Fármacos" }], perlas: Array.from({ length: 30 }, (_, i) => ({ id: "mir_p_guias_es_" + String(i + 1).padStart(3, "0"), mazo: i % 2 ? "guias_es" : "farmacos_cima", f: "Frente de prueba", r: "Reverso", ref: "Ref." })) };
        const DT = indexar([bMed, bCx, bPedi, bGyo, bPsiq, bPrev], perlasP);
        const clonar = (o) => JSON.parse(JSON.stringify(o));
        const conDT = (fn) => { const D0 = S.D; S.D = DT; try { return fn(); } finally { if (S.D === DT) S.D = D0; } };
        await t("01. Configuración: prefijo ra_v1_mir_, caché mir- y examen del 23 ene 2027", () => MIR_CFG.prefix === "ra_v1_mir_" && /^mir-v/.test(MIR_CFG.cacheName) && FECHA_MIR === "2027-01-23" && MIR_CFG.nuevasPorDia === 15);
        await t("02. KE() escribe solo claves con prefijo propio", () => { lsSet(KE("x"), 1); return store.length === 1 && store.key(0) === "ra_v1_mir_x"; });
        await t("03. K() de tema compartido es ra_v1_theme", () => K("theme") === "ra_v1_theme");
        await t("04. addDays cruza mes y año", () => addDays("2026-12-30", 3) === "2027-01-02" && addDays("2026-02-28", 1) === "2026-03-01");
        await t("05. Cuenta regresiva: diasEntre exacto (año bisiesto y días para el MIR)", () => diasEntre("2027-01-01", "2027-09-01") === 243 && diasEntre("2028-02-28", "2028-03-01") === 2 && diasEntre(DIA, DIA) === 0 && diasEntre("2026-12-06", FECHA_MIR) === 48);
        await t("06. SM-2: primera «Bien» → 1 día", () => { const s = sm2(null, 4, DIA); return s.int === 1 && s.rep === 1 && s.due === "2026-12-06"; });
        await t("07. SM-2: segunda «Bien» → 6 días", () => { const s = sm2(sm2(null, 4, DIA), 4, DIA); return s.int === 6 && s.due === "2026-12-11"; });
        await t("08. SM-2: «Otra vez» reinicia y cuenta lapso", () => { const s = sm2(sm2(sm2(null, 4, DIA), 4, DIA), 1, DIA); return s.rep === 0 && s.int === 0 && s.lap === 1 && s.due === DIA; });
        await t("09. SM-2: facilidad nunca baja de 1.3", () => { let s = null; for (let i = 0; i < 12; i++) s = sm2(s, 1, DIA); return s.ef === 1.3; });
        await t("10. SM-2: «Fácil» sube la facilidad y «Difícil» la baja", () => { const b = sm2(sm2(null, 4, DIA), 4, DIA); return sm2(b, 5, DIA).ef > b.ef && sm2(b, 3, DIA).ef < b.ef && sm2(sm2(b, 5, DIA), 4, DIA).int > sm2(sm2(b, 3, DIA), 4, DIA).int && intervaloTxt(null, 1, DIA) === "hoy"; });
        await t("11. Azar con semilla determinista (mulberry32)", () => { const a = mulberry32(42), b = mulberry32(42); return [a(), a(), a()].join() === [b(), b(), b()].join(); });
        await t("12. barajar conserva todos los elementos", () => { const x = barajar([1, 2, 3, 4, 5, 6], mulberry32(7)); return x.length === 6 && x.slice().sort().join() === "1,2,3,4,5,6"; });
        await t("13. Esquema: banco de prueba válido", () => SCH.validarBanco(bMed).length === 0);
        await t("14. Esquema: exactamente 4 opciones (rechaza 3 y 5)", () => { const b = clonar(bMed); b.casos[0].reactivos[0].opciones.pop(); const c = clonar(bMed); c.casos[0].reactivos[0].opciones.push("Opción cinco"); c.casos[0].reactivos[0].descarte_distractores.push("Descarte cuatro"); return SCH.validarBanco(b).length > 0 && SCH.validarBanco(c).length > 0; });
        await t("15. Esquema: rechaza descarte de distractores incompleto", () => { const b = clonar(bMed); b.casos[0].reactivos[0].descarte_distractores.pop(); return SCH.validarBanco(b).length > 0; });
        await t("16. Esquema: rechaza área, asignatura y enfoque inválidos", () => { const b = clonar(bMed); b.casos[0].area = "orl"; const c = clonar(bMed); c.casos[0].reactivos[0].enfoque = "otro"; const d = clonar(bMed); d.casos[0].asignatura = "magia"; return SCH.validarBanco(b).length > 0 && SCH.validarBanco(c).length > 0 && SCH.validarBanco(d).length > 0; });
        await t("17. Esquema: detecta DNI y NIE en la viñeta", () => { const b = clonar(bMed); b.casos[0].vineta += " DNI 12345678Z"; const c = clonar(bMed); c.casos[0].vineta += " NIE X1234567L"; return SCH.validarBanco(b).some((e) => /identificable/.test(e)) && SCH.validarBanco(c).some((e) => /identificable/.test(e)); });
        await t("18. Esquema: rechaza imagen fuera de img/", () => { const b = clonar(bMed); b.casos[0].imagen = "https://ejemplo.com/x.png"; return SCH.validarBanco(b).length > 0; });
        await t("19. Esquema: perlas válidas y mazo no declarado", () => { const p = clonar(perlasP); p.perlas[0].mazo = "otro"; return SCH.validarPerlas(perlasP).length === 0 && SCH.validarPerlas(p).length > 0; });
        await t("20. Esquema: índice y ids repetidos entre bancos", () => SCH.validarIndice({ schema_version: "1.0", bancos: [{ archivo: "a.json", tipo: "casos" }] }).length === 0 && SCH.validarConjunto([bMed, clonar(bMed)]).length > 0);
        await t("21. Bancos cargados: sin errores, con casos y perlas", () => S.D && S.D.errores.length === 0 && S.D.casos.length >= 1 && S.D.perlas.length >= 1);
        await t("22. Bancos cargados: todas las preguntas tienen 4 opciones, 3 descartes y respuesta A–D", () => { const v = Object.values(S.D.rx); return v.length > 0 && v.every((x) => x.r.opciones.length === 4 && x.r.descarte_distractores.length === 3 && x.r.correcta >= 0 && x.r.correcta < 4); });
        await t("23. Todos los archivos del índice se descargan y cumplen el esquema", async () => {
          const ix = await getJSON("./data/manifest-index.json"); if (SCH.validarIndice(ix).length) return false;
          const bancos = [];
          for (const b of ix.bancos) { const j = await getJSON("./data/" + b.archivo); const e = b.tipo === "perlas" ? SCH.validarPerlas(j) : SCH.validarBanco(j); if (e.length) throw new Error(b.archivo + ": " + e[0]); if (b.tipo === "casos") bancos.push(j); }
          return SCH.validarConjunto(bancos).length === 0;
        });
        const simP = { modo: "mini", items: DT.casos.slice(0, 4).reduce((a, c) => a.concat(c.reactivos.map((r) => ({ c: c.id, rid: r.id }))), []), resp: {}, flags: { 0: true, 5: true }, tpo: {} };
        simP.items.forEach((it, k) => { if (k < 6) simP.resp[k] = DT.rx[it.rid].r.correcta; else if (k < 10) simP.resp[k] = (DT.rx[it.rid].r.correcta + 1) % 4; simP.tpo[k] = 30000; });
        const resP = calificar(simP, DT);
        await t("24. Puntuación MIR: acierto +3, error −1, en blanco 0; netas = aciertos − errores/3", () => resP.total === 12 && resP.correctas === 6 && resP.errores === 4 && resP.blanco === 2 && resP.puntos === 14 && resP.max === 36 && resP.netas === 4.67 && resP.score === 50 && SCH.puntuar(3, 3, 0).netas === 2 && SCH.puntuar(3, 3, 0).puntos === 6);
        await t("25. Sin respuesta cuenta como en blanco (0 puntos), no como error", () => { const v = calificar({ modo: "mini", items: simP.items.slice(0, 3), resp: {}, flags: {}, tpo: {} }, DT); return resP.sinResp === 2 && resP.errores === 4 && resP.marcadas === 2 && v.puntos === 0 && v.errores === 0 && v.blanco === 3 && v.netas === 0; });
        await t("26. Calificación: tiempo promedio por pregunta", () => resP.tPromSeg === 30);
        await t("27. Curva de fatiga: aciertos por cuartil", () => resP.fatiga.join() === "100,100,0,0");
        await t("28. Reserva: en el completo las preguntas 201–210 se califican aparte y no cuentan", () => {
          const rid = bMed.casos[0].reactivos[0].id, c = DT.rx[rid].r.correcta, items = Array.from({ length: 210 }, () => ({ c: bMed.casos[0].id, rid })), resp = {};
          for (let k = 0; k < 210; k++) resp[k] = k < 200 ? c : (c + 1) % 4;
          const r = calificar({ modo: "completo", items, resp, flags: {}, tpo: {} }, DT), m = calificar({ modo: "mini", items, resp, flags: {}, tpo: {} }, DT);
          return r.total === 200 && r.correctas === 200 && r.errores === 0 && r.puntos === 600 && r.max === 600 && r.netas === 200 && r.score === 100 && r.reserva.n === 10 && r.reserva.errores === 10 && r.reserva.puntos === -10 && m.total === 210 && m.reserva.n === 0 && RESERVA_DESDE === 200;
        });
        await t("29. Desglose por área y por asignatura", () => { const it = [{ c: bPrev.casos[0].id, rid: bPrev.casos[0].reactivos[0].id }, { c: bMed.casos[0].id, rid: bMed.casos[0].reactivos[0].id }]; const r = calificar({ modo: "mini", items: it, resp: { 0: DT.rx[it[0].rid].r.correcta, 1: (DT.rx[it[1].rid].r.correcta + 1) % 4 }, flags: {}, tpo: {} }, DT); return r.por.prev.n === 1 && r.por.prev.ok === 1 && r.por.med.n === 1 && r.por.med.err === 1 && r.asig.bioestadistica.ok === 1 && r.asig.cardiologia.err === 1 && BUCKETS.length === 6; });
        await t("30. Armado de simulacro determinista con semilla", () => JSON.stringify(armarSimulacro(DT, "mini", 50, mulberry32(9))) === JSON.stringify(armarSimulacro(DT, "mini", 50, mulberry32(9))));
        await t("31. Simulacro: respeta N y no repite preguntas", () => { const s = armarSimulacro(DT, "mini", 50, mulberry32(3)); return s.length === 50 && new Set(s.map((x) => x.rid)).size === 50; });
        await t("32. Simulacro: reparto por área (Med 45 %, Cx 15 %, Pedi 10 %, GyO 10 %, Psiq 5 %, Prev 15 %)", () => { const s = armarSimulacro(DT, "medio", 100, mulberry32(5)), n = (a) => s.filter((x) => DT.rx[x.rid].c.area === a).length; return s.length === 100 && n("med") === 45 && n("cx") === 15 && n("pedi") === 10 && n("gyo") === 10 && n("psiq") === 5 && n("prev") === 15 && Math.abs(Object.keys(DIST).reduce((a, k) => a + DIST[k], 0) - 1) < 1e-9; });
        await t("33. Simulacro: los casos con varias preguntas quedan juntos y en orden", () => { const s = armarSimulacro(DT, "mini", 30, mulberry32(11)); for (let k = 1; k < s.length; k++) { if (s[k].c === s[k - 1].c && DT.rx[s[k].rid].n !== DT.rx[s[k - 1].rid].n + 1) return false; } return true; });
        await t("34. Especial «Preventiva y bioestadística» solo usa el área prev", () => { const s = armarSimulacro(DT, "prev", 50, mulberry32(2)); return s.length === 36 && s.every((x) => DT.rx[x.rid].c.area === "prev") && disponibles(DT, "prev") === 36; });
        await t("35. Filtros: alto rendimiento, urgencias y área", () => filtrarCasos(DT, { urg: true }, {}).every((c) => c.etiquetas.indexOf("urgencias") >= 0) && filtrarCasos(DT, { urg: true }, {}).length === 19 && filtrarCasos(DT, { alto: true, area: "pedi" }, {}).length === 6 && filtrarCasos(DT, { area: "psiq" }, {}).length === 5);
        await t("36. Filtros: «Solo mis errores» y «No resueltos»", () => { const c0 = bMed.casos[0]; const R = { [c0.reactivos[0].id]: { n: 1, ok: 0, uok: false } }; c0.reactivos.forEach((r) => { if (!R[r.id]) R[r.id] = { n: 1, ok: 1, uok: true }; }); return filtrarCasos(DT, { errores: true }, R).length === 1 && filtrarCasos(DT, { noResueltos: true }, R).length === DT.casos.length - 1; });
        await t("37. Modo «Solo mis errores»: arma el simulacro solo con lo que fallaste", () => { const c0 = bMed.casos[1]; lsSet(KE("resp"), { [c0.reactivos[0].id]: { n: 1, ok: 0, uok: false }, [c0.reactivos[1].id]: { n: 1, ok: 1, uok: true }, [c0.reactivos[2].id]: { n: 2, ok: 0, uok: false } }); const s = armarSimulacro(DT, "errores", 50, mulberry32(1)); const r = disponibles(DT, "errores") === 2 && s.length === 2 && s.every((x) => x.c === c0.id) && s.map((x) => x.rid).sort().join() === [c0.reactivos[0].id, c0.reactivos[2].id].sort().join(); store.removeItem(KE("resp")); return r; });
        await t("38. Registrar respuesta actualiza intentos y meta diaria", () => { const rid = bMed.casos[0].reactivos[0].id; registrar(rid, true, DIA); registrar(rid, false, DIA); const x = resp()[rid]; return x.n === 2 && x.ok === 1 && x.uok === false && diario()[DIA].r === 2; });
        await t("39. Racha de días seguidos con corte", () => { const d = { "2026-12-05": { r: 3 }, "2026-12-04": { t: 2 }, "2026-12-03": { r: 1 }, "2026-12-01": { r: 9 } }; return racha(d, DIA) === 3 && racha({ "2026-12-04": { r: 1 } }, DIA) === 1 && racha({}, DIA) === 0; });
        await t("40. Semáforo: rojo < 60, ámbar 60–74, verde ≥ 75", () => semaforo(59, 100) === "rojo" && semaforo(60, 100) === "ambar" && semaforo(74, 100) === "ambar" && semaforo(75, 100) === "verde" && semaforo(0, 0) === null);
        await t("41. Punto débil: elige el subtema con menor acierto (≥ 3 intentos)", () => { const c = bPedi.casos; const R = {}; c[0].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; }); c[1].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 1 }; }); const d = puntoDebil(agregar(DT, R)); return d && d.bucket === "pedi" && d.subtema === c[0].subtema && d.p === 0 && agregar(DT, R).asignaturas[0].asignatura === "pediatria"; });
        await t("42. Cola SRS: vencidas primero y tope de nuevas por día", () => { const st = { mir_p_guias_es_002: { due: "2026-12-01", ini: "2026-11-01" }, mir_p_guias_es_004: { due: "2026-12-04", ini: "2026-11-01" }, mir_p_guias_es_006: { due: "2026-12-20", ini: "2026-11-01" } }; const q = colaSRS(DT.perlas, st, "guias_es", DIA, 5); return q.length === 7 && q[0].id === "mir_p_guias_es_002" && q[1].id === "mir_p_guias_es_004" && q.every((p) => p.mazo === "guias_es"); });
        await t("43. Cola SRS: descuenta las nuevas ya vistas hoy", () => { const st = { mir_p_guias_es_001: { due: "2026-12-06", ini: DIA }, mir_p_guias_es_003: { due: "2026-12-06", ini: DIA } }; return colaSRS(DT.perlas, st, "todos", DIA, 5).length === 3; });
        await t("44. Mis perlas: agregar desde una pregunta sin duplicar", () => { const rid = bMed.casos[1].reactivos[0].id; return agregarPerla(DT, rid) === true && agregarPerla(DT, rid) === false && misPerlas().length === 1 && misPerlas()[0].mazo === "mias" && misPerlas()[0].ref === "Guía de prueba SEC 2024"; });
        await t("45. Simulacro en pausa sobrevive a recarga (persistencia, con duda y en blanco)", () => { const s = nuevoSim("mini", armarSimulacro(DT, "mini", 50, mulberry32(4)), 64); s.resp[3] = 2; s.resp[4] = 1; dejarEnBlanco(s, 4); s.flags[7] = true; s.i = 9; S.sim = s; guardarSim(); const g = simGuardado(); S.sim = null; return g && g.i === 9 && g.resp[3] === 2 && g.resp[4] === undefined && g.flags[7] === true && g.durMs === 64 * 60000; });
        await t("46. Reloj: tope de 2 s por tick, tiempo por pregunta y fin automático", () => { const s = nuevoSim("mini", [{ c: "x", rid: "y" }], 0.05); const f1 = avanzarTiempo(s, 60000); const f2 = avanzarTiempo(s, 1000); return s.usadoMs === 3000 && s.tpo[0] === 3000 && f1 === false && f2 === true; });
        await t("47. Formato MIR: completo 210 preguntas y 270 min en un solo bloque; ritmo de ~77 s por pregunta", () => { const a = nuevoSim("completo", new Array(40).fill({ c: "x", rid: "y" }), 270); return MODOS.completo.n === 210 && MODOS.completo.min === 270 && MODOS.medio.n === 105 && MODOS.medio.min === 135 && MODOS.mini.n === 50 && MODOS.mini.min === 64 && a.durMs === 270 * 60000 && Math.abs(MIR_CFG.segPorReactivo - 77.142857) < 0.001 && LETRAS.length === 4; });
        await t("48. Perfil: normaliza valores inválidos y usa la fecha del MIR por defecto", () => { lsSet(KE("perfil"), { fecha: "mañana", esp: "zzz", objTipo: "x", objMin: 300, objMax: 50, meta: -3 }); const p = perfil(); lsSet(KE("perfil"), { objTipo: "pct", objMin: 90, objMax: 50 }); const q = perfil(); store.removeItem(KE("perfil")); return p.fecha === FECHA_MIR && p.esp === "im" && p.objTipo === "netas" && p.objMin === 50 && p.objMax === 100 && p.meta === 40 && q.objTipo === "pct" && q.objMin === 50 && q.objMax === 90 && ESPECIALIDADES.length === 24; });
        await t("49. Meta en netas: proyección a 200 y comparación con el objetivo", () => proyectarNetas(25, 50) === 100 && proyectarNetas(0, 0) === 0 && valorMeta({ netas: 25, total: 50, score: 70 }, { objTipo: "netas" }) === 100 && valorMeta({ netas: 25, total: 50, score: 70 }, { objTipo: "pct" }) === 70);
        await t("50. Respaldo: solo junta claves ra_v1_mir_* y 600,000 iteraciones por defecto", () => { const m = memStore({ ra_v1_mir_a: "1", ra_v1_enarm_b: "x", ra_v1_usmle_c: "y", ra_v1_apikey: "s", ra_v1_proxy_token: "t", ra_v1_study_x: "2", tyo_x: "3" }); return Object.keys(bkCollect(m)).join() === "ra_v1_mir_a" && BK_ITER === 600000 && (!RAC || RAC.crypto.ITER === 600000); });
        await t("51. Respaldo: cifrar y descifrar ida y vuelta (AES-GCM 256, formato ra-mir-backup-v1)", async () => { const env = await bkSeal({ ra_v1_mir_a: "1" }, "clave-prueba-1", 1000); const r = await bkOpen(env, "clave-prueba-1"); return env.format === "ra-mir-backup-v1" && env.format === BK_FORMAT && BK_AAD === "mir-assist-v1" && !JSON.stringify(env).includes("ra_v1_mir_a") && r.ra_v1_mir_a === "1"; });
        await t("52. Respaldo: contraseña incorrecta falla y se descartan claves ajenas", async () => { const env = await bkSeal({ ra_v1_mir_a: "1", ra_v1_apikey: "s", ra_v1_mg_x: "2" }, "clave-prueba-1", 1000); let fallo = false; try { await bkOpen(env, "otra-clave-22"); } catch (_) { fallo = true; } const r = await bkOpen(env, "clave-prueba-1"); return fallo && Object.keys(r).join() === "ra_v1_mir_a"; });
        await t("53. Análisis «¿Te convino arriesgar?»: netas y puntos de las dudas respondidas", () => conDT(() => {
          const c0 = bMed.casos[0], c1 = bMed.casos[1], items = c0.reactivos.concat(c1.reactivos).map((r) => ({ c: r.id.replace(/_r\d$/, ""), rid: r.id })), ok = (k) => DT.rx[items[k].rid].r.correcta;
          const sim = { modo: "mini", items, resp: { 0: ok(0), 1: ok(1), 2: (ok(2) + 1) % 4, 4: ok(4) }, flags: { 0: true, 1: true, 2: true, 3: true }, tpo: {} };
          const a = analisisRiesgo(sim, DT), neg = analisisRiesgo({ modo: "mini", items, resp: { 2: (ok(2) + 1) % 4 }, flags: { 2: true }, tpo: {} }, DT), vacio = analisisRiesgo({ modo: "mini", items, resp: {}, flags: { 0: true }, tpo: {} }, DT);
          return a.n === 3 && a.aciertos === 2 && a.errores === 1 && a.puntos === 5 && a.netas === 1.67 && calificar(sim, DT).riesgo.puntos === 5 && /^Arriesgar te convino/.test(riesgoTxt(a)) && neg.puntos === -1 && /^Arriesgar no te convino/.test(riesgoTxt(neg)) && vacio.n === 0 && /Sin dudas/.test(riesgoTxt(vacio));
        }));
        await t("54. «Dejar en blanco» borra la respuesta marcada y esa pregunta cuenta en blanco", () => conDT(() => {
          const c0 = bMed.casos[0], items = c0.reactivos.map((r) => ({ c: c0.id, rid: r.id })), sim = nuevoSim("mini", items, 10);
          sim.resp[0] = 1; sim.resp[1] = DT.rx[items[1].rid].r.correcta;
          const antes = dejarEnBlanco(sim, 0), otra = dejarEnBlanco(sim, 0), res = calificar(sim, DT);
          sim.resp[0] = 2; sim.i = 0; S.sim = sim; drawSim();
          const btn = $("run-body").querySelector('[data-sx="blanco"]'), habil = !!btn && !btn.disabled && !!$("run-body").querySelector('[data-sx="flag"]');
          simAccion("blanco");
          const b2 = $("run-body").querySelector('[data-sx="blanco"]'), ok2 = sim.resp[0] === undefined && !!b2 && b2.disabled;
          S.sim = null; $("run-body").innerHTML = "";
          return antes === true && otra === false && res.blanco === 2 && res.correctas === 1 && res.errores === 0 && habil && ok2;
        }));
        /* v1.8 · Al publicar, Cloudflare agrega su medidor de visitas (data-cf-beacon), que la política de la app bloquea: no es una dependencia de la app */
        const externos = (doc) => Array.from(doc.querySelectorAll("script[src], link[href]")).filter((el) => {
          const url = (el.getAttribute("src") || el.getAttribute("href") || "").trim();
          if (!/^(?:https?:)?\/\//i.test(url)) return false;
          const medidor = el.matches("script[data-cf-beacon]") && /^https:\/\/static\.cloudflareinsights\.com\/beacon\.min\.js(?:\/[a-z0-9]+)?$/i.test(url);
          return !medidor;
        }).length;
        await t("55. ra-ds-1.0.css enlazado y sin dependencias externas", () => !!document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]') && externos(document) === 0);
        await t("56. Ninguna clave fuera de ra_v1_mir_*: ni en la memoria de prueba ni en el código", () => {
          const claves = Array.from({ length: store.length }, (_, i) => store.key(i));
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), re = new RegExp("ls" + "Set\\(", "g"); let m, malas = 0;
          while ((m = re.exec(src))) { if (src.slice(m.index - 9, m.index) === "function ") continue; if (src.slice(m.index + 6, m.index + 9) !== "KE(") malas++; }
          return claves.length >= 4 && claves.every((k) => k.indexOf("ra_v1_mir_") === 0) && malas === 0;
        });
        await t("57. Pestaña y panel Plan montados en MIR Assist", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
        await t("58. generarPlanMir arma 14 días, prioriza punto débil y respeta guardia", () => {
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: DIA, nombre: "ABCD" }));
          const c = bPedi.casos; const R = {}; c[0].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; }); lsSet(KE("resp"), R);
          const p = generarPlanMir(DT, { minutos: 60, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, DIA);
          return p.length === 14 && p[0].guardia === "guardia" && p[0].dur === 15 && p.some((x) => x.accion === "debil" && x.bucket === "pedi");
        });
        await t("59. syncMirARitmo escribe bloques en ra_v1_ritmo_acts sin duplicar", () => {
          const r1 = syncMirARitmo(generarPlanMir(DT, planCfg(), DIA));
          const r2 = syncMirARitmo(generarPlanMir(DT, planCfg(), DIA));
          const acts = window.RARitmo ? window.RARitmo.getActs(store) : [];
          return !window.RARitmo || (r1.ok && r2.ok && acts.length === 14 && acts.every((a) => String(a.sourceKey || "").indexOf("plan:mir:") === 0));
        });
        await t("60. Exportación .ics de MIR genera VCALENDAR y VALARM", () => {
          if (!window.RARitmo) return true;
          const ics = window.RARitmo.buildICS(generarPlanMir(DT, planCfg(), DIA).slice(0, 3), "MIR Plan");
          return /BEGIN:VCALENDAR/.test(ics) && /VALARM/.test(ics) && /END:VCALENDAR/.test(ics);
        });
        await t("61. renderPlan dibuja 14 días en #plan-body", () => { renderPlan(); return document.querySelectorAll("#plan-body .plan-day").length === 14; });
        await t("62. Resiste arranque sin window.RARitmo (/core/** bloqueado)", () => {
          const prev = window.RARitmo; window.RARitmo = undefined;
          let ok = false; try { ok = generarPlanMir(DT, planCfg(), DIA).length === 14; } finally { window.RARitmo = prev; }
          return ok;
        });
        await t("63. Cinco pestañas; «Practicar» agrupa Casos y Perlas; «Progreso» reemplaza a Diagnóstico", () => {
          const n = document.querySelectorAll(".bottom-nav .nav-btn").length, segs = document.querySelectorAll("#tab-casos [data-pseg], #tab-perlas [data-pseg]").length;
          return n === 5 && segs === 4 && navDe("perlas") === "casos" && navDe("sim") === "sim" && /Progreso/.test($("tab-diag").textContent) && !!document.querySelector('.nav-btn[data-tab="casos"] #nav-due');
        });
        await t("64. Diagnóstico: mapa de calor por área y «Por asignatura»", () => conDT(() => {
          const c = bCx.casos[0], R = {}; c.reactivos.forEach((r) => { R[r.id] = { n: 2, ok: 1 }; }); lsSet(KE("resp"), R);
          const prevDseg = S.dseg; S.dseg = "brecha"; renderDiag(); S.dseg = prevDseg;
          const tx = $("diag-brecha").textContent; store.removeItem(KE("resp"));
          return /Por asignatura/.test(tx) && /Por área/.test(tx) && /Cirugía general/.test(tx);
        }));
        await t("65. RA_FLOW 1.0: aviso hablado, barra de avance accesible y movimiento reducido", () => {
          RAFlow.say("prueba"); const sr = document.getElementById("ra-sr"), top = RAFlow.top({ i: 1, n: 4, left: "a", right: "b" });
          const rm = Array.from(document.styleSheets).some((ss) => { try { return Array.from(ss.cssRules).some((r) => /reduced-motion/.test(r.conditionText || r.cssText || "")); } catch (_) { return false; } });
          return RAFlow.version === "1.0" && sr && sr.getAttribute("aria-live") === "assertive" && /data-ra-run/.test(top) && /aria-valuenow="1"/.test(top) && /width:25%/.test(top) && rm;
        });
        await t("66. Sesión a medias: se guarda en ra_v1_mir_sesion y se retoma", () => conDT(() => {
          const items = itemsDeCasos(S.D.casos.slice(0, 6)).slice(0, 3);
          S.run = { kind: "estudio", items, i: 1, sel: 0, ok: 1, titulo: "Prueba", volver: "casos", err: [] };
          guardarSesion(); const s = leerSesion();
          const ok = !!store.getItem("ra_v1_mir_sesion") && s && s.i === 2 && s.items.length === 3 && s.items[2].rid === items[2].rid && s.volver === "casos" && / 3 de 3$/.test(sesionTxt(s).s);
          S.run.i = 2; S.run.sel = 1; guardarSesion(); return ok && leerSesion() === null;
        }));
        await t("67. Perla: tocar voltea y deslizar a la derecha califica «La sabía» (SM-2 = 4)", () => conDT(() => {
          const prevTab = S.tab, prevAct = (document.querySelector(".tab-panel.active") || {}).id, act = (id) => document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === id));
          try {
            lsSet(KE("srs"), {}); const cola = todasPerlas(S.D).slice(0, 2);
            S.sim = null; S.run = { kind: "cards", items: cola.slice(), i: 0, shown: false, hechas: 0, otra: new Set() }; S.tab = "run"; act("tab-run"); drawCard();
            const g1 = RAFlow.gesto(0, 0), volteada = S.run.shown === true && !!$("run-body").querySelector(".flash-r");
            const g2 = RAFlow.gesto(130, 5), st = srs()[cola[0].id];
            return g1 === "voltear" && volteada && g2 === "derecha" && st && st.rep === 1 && S.run.i === 1;
          } finally { act(prevAct); S.tab = prevTab; $("run-body").innerHTML = ""; S.run = null; }
        }));
        await t("68. Teclado: «1» responde la opción A y Enter pasa a la siguiente", () => conDT(() => {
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
        await t("69. «Estudiar ahora» en Hoy: un toque al bloque o a las perlas vencidas", () => conDT(() => {
          renderHoy(); const b = $("btn-estudiar");
          return !!b && /Estudiar ahora/.test(b.textContent) && /10 preguntas/.test(b.textContent) && typeof estudiarAhora === "function" && /días? para el MIR|día por día/.test($("hoy-hero").textContent);
        }));
        await t("70. Escritorio: hoja compartida ra-ds-1.0.css y pantalla enfocada centrada sin barra lateral", () => {
          const link = document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]');
          const css = Array.from(document.querySelectorAll("style")).map((x) => x.textContent).join("\n");
          return !!link && /body\.ra-foco:has\(\.bottom-nav\) \{ padding-left: 0 !important; \}/.test(css);
        });
        await t("71. v1.3 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["mir"] === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('await t("01. Configuración: prefijo ra_v1_mir_') >= 0));
        await t("72. v1.4 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
          const R = window.RASheet;
          if (!R || R.version !== "1.0.0") return false;
          const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
          return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
        });
        await t("73. Banco real de 420 casos, 421 preguntas y 30 asignaturas con filtros combinables", () => {
          const med = filtrarCasos(S.D, { area: "med", asignatura: "cardiologia" }, {});
          return S.D.casos.length === 420 && Object.keys(S.D.rx).length === 421 &&
            new Set(S.D.casos.map((c) => c.asignatura)).size === 30 && med.length >= 10 &&
            med.every((c) => c.area === "med" && c.asignatura === "cardiologia");
        });
        await t("74. Simulacro real con 200 puntuables y 10 de reserva, sin repetir ni dividir viñetas", () => {
          const items = armarSimulacro(S.D, "completo", 210, mulberry32(37));
          const examen = new Set(items.slice(0, 200).map((x) => x.c));
          const resp = {};
          items.forEach((x, i) => { resp[i] = (S.D.rx[x.rid].r.correcta + (i < 200 ? 0 : 1)) % 4; });
          const nota = calificar({ modo: "completo", items, resp, flags: {}, tpo: {} }, S.D);
          return items.length === 210 && new Set(items.map((x) => x.rid)).size === 210 &&
            items.slice(200).every((x) => !examen.has(x.c)) && nota.netas === 200 && nota.reserva.n === 10;
        });
        await t("75. Preventiva cubre 50 preguntas distintas y los simulacros parciales alcanzan su objetivo", () => {
          const prev = armarSimulacro(S.D, "prev", 50, mulberry32(13));
          return prev.length === 50 && new Set(prev.map((x) => x.rid)).size === 50 &&
            prev.every((x) => S.D.rx[x.rid].c.area === "prev") &&
            armarSimulacro(S.D, "medio").length === 105 && armarSimulacro(S.D, "mini").length === 50;
        });
        await t("76. Los modelos A y B incluyen reservas y no comparten casos", () => {
          const a = armarSimulacro(S.D, "completo", 210, null, "A");
          const b = armarSimulacro(S.D, "completo", 210, null, "B");
          const usados = new Set(a.map((x) => x.c));
          return a.length === 210 && b.length === 210 && b.every((x) => !usados.has(x.c)) &&
            new Set(a.concat(b).map((x) => x.rid)).size === 420;
        });
        await t("77. Edición clínica completa con 29 bancos de casos y 24 perlas", () =>
          S.D.aprobado && S.D.bancos.length === 29 && S.D.perlas.length === 24);
        await t("78. El plan de estudio lee tu rol completo: el de TyO, con vacaciones y cambios de un día (RARitmo 1.0.1)", () => {
          store.removeItem(K("rol"));
          store.setItem("tyo_rol_v60", JSON.stringify({ v: 1, guardias: [{ id: "g1", nombre: "Guardia A-D", n: 4, inicio: "2026-12-22", ent: "07:00", sal: "07:00" }], vacaciones: [{ id: "v1", desde: "2026-12-30", hasta: "2026-12-31", nota: "" }], cambios: [{ id: "c1", fecha: "2026-12-26", gid: "g1", tipo: "quitar" }] }));
          try {
            const p = generarPlanMir(DT, { minutos: 60, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, "2026-12-22");
            const dia = (d) => (p.find((x) => x.date === d) || {}).guardia;
            return p.length === 14 && dia("2026-12-22") === "guardia" && dia("2026-12-23") === "posguardia" && dia("2026-12-26") === "libre" && dia("2026-12-27") === "libre" && dia("2026-12-30") === "libre" && dia("2027-01-03") === "guardia";
          } finally { store.removeItem("tyo_rol_v60"); }
        });
        await t("79. Lo que Cloudflare agrega al publicar no cuenta como dependencia de la app; cualquier otro archivo externo, sí", () => {
          const pagina = (x) => new DOMParser().parseFromString("<head>" + x + "</head>", "text/html"), guion = (a) => "<scr" + "ipt " + a + "></scr" + "ipt>";
          const deCloudflare = guion('src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="{}"');
          const otro = guion('src="https://ejemplo.com/x.js" data-cf-beacon="{}"');
          return externos(pagina(guion('src="./app.js"') + deCloudflare + deCloudflare.replace("min.js", "min.js/v123"))) === 0 &&
            externos(pagina(deCloudflare + otro + guion('src="//ejemplo.com/x.js"'))) === 2 &&
            externos(pagina('<link rel="stylesheet" href="https://ejemplo.com/x.css">')) === 1;
        });
        await t("80. v1.9 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; });
        await t("81. v1.10 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); });
        await t("82. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), nat = new RegExp("\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\s*\\(");
          const b = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/) || [])[1];
          return !nat.test(src) && Number(b) === MIR_CFG.tests && Number(h) === MIR_CFG.tests && out.length + 1 === MIR_CFG.tests;
        });
      } finally {
        store = realStore; S.run = realRun; S.sim = realSim;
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
