/* ENARM · autodiagnóstico determinístico de Resident Assist (apps/enarm/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["enarm"] = function (__raAmbito) {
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
        const bMi = bancoPrueba("mi", "mi", 20), bPedi = bancoPrueba("pedi", "pedi", 12), bGyo = bancoPrueba("gyo", "gyo", 12), bCx = bancoPrueba("cx", "cx", 12), bEn = bancoPrueba("ingles", "mi", 8, "en");
        const perlasP = { schema_version: "1.0", modulo: "srs", titulo: "P", autor_responsable: "A", estado: "borrador", mazos: [{ id: "noms", nombre: "NOMs" }, { id: "umbrales", nombre: "U" }], perlas: Array.from({ length: 30 }, (_, i) => ({ id: "enarm_p_noms_" + String(i + 1).padStart(3, "0"), mazo: i % 2 ? "noms" : "umbrales", f: "Frente de prueba", r: "Reverso", ref: "Ref." })) };
        const DT = indexar([bMi, bPedi, bGyo, bCx, bEn], perlasP);
        const clonar = (o) => JSON.parse(JSON.stringify(o));
        await t("01. Configuración: prefijo ra_v1_enarm_ y caché enarm-", () => ENARM_CFG.prefix === "ra_v1_enarm_" && /^enarm-v/.test(ENARM_CFG.cacheName));
        await t("02. KE() escribe solo claves con prefijo propio", () => { lsSet(KE("x"), 1); return store.length === 1 && store.key(0) === "ra_v1_enarm_x"; });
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
        await t("13. Esquema: banco de prueba válido", () => SCH.validarBanco(bMi).length === 0);
        await t("14. Esquema: rechaza reactivo con 3 opciones", () => { const b = clonar(bMi); b.casos_seriados[0].reactivos[0].opciones.pop(); return SCH.validarBanco(b).length > 0; });
        await t("15. Esquema: rechaza descarte de distractores incompleto", () => { const b = clonar(bMi); b.casos_seriados[0].reactivos[0].descarte_distractores.pop(); return SCH.validarBanco(b).length > 0; });
        await t("16. Esquema: rechaza troncal y enfoque inválidos", () => { const b = clonar(bMi); b.casos_seriados[0].troncal = "orl"; const c = clonar(bMi); c.casos_seriados[0].reactivos[0].enfoque = "otro"; return SCH.validarBanco(b).length > 0 && SCH.validarBanco(c).length > 0; });
        await t("17. Esquema: detecta dato identificable (CURP) en la viñeta", () => { const b = clonar(bMi); b.casos_seriados[0].vineta += " CURP GAMA800101HGTRRD09"; return SCH.validarBanco(b).some((e) => /identificable/.test(e)); });
        await t("18. Esquema: rechaza enlace_assist externo", () => { const b = clonar(bMi); b.casos_seriados[0].enlace_assist = "https://ejemplo.com/"; return SCH.validarBanco(b).length > 0; });
        await t("19. Esquema: perlas válidas y mazo no declarado", () => { const p = clonar(perlasP); p.perlas[0].mazo = "otro"; return SCH.validarPerlas(perlasP).length === 0 && SCH.validarPerlas(p).length > 0; });
        await t("20. Esquema: índice y ids repetidos entre bancos", () => SCH.validarIndice({ schema_version: "1.0", bancos: [{ archivo: "a.json", tipo: "casos" }] }).length === 0 && SCH.validarConjunto([bMi, clonar(bMi)]).length > 0);
        await t("21. Bancos cargados: sin errores, ≥ 20 casos y ≥ 50 perlas", () => S.D && S.D.errores.length === 0 && S.D.casos.length >= 20 && S.D.perlas.length >= 50);
        await t("22. Todos los archivos del índice se descargan y cumplen el esquema", async () => {
          const ix = await getJSON("./data/manifest-index.json"); if (SCH.validarIndice(ix).length) return false;
          const bancos = [];
          for (const b of ix.bancos) { const j = await getJSON("./data/" + b.archivo); const e = b.tipo === "perlas" ? SCH.validarPerlas(j) : SCH.validarBanco(j); if (e.length) throw new Error(b.archivo + ": " + e[0]); if (b.tipo === "casos") bancos.push(j); }
          return SCH.validarConjunto(bancos).length === 0;
        });
        const simP = { items: DT.casos.slice(0, 4).reduce((a, c) => a.concat(c.reactivos.map((r) => ({ c: c.id, rid: r.id }))), []), resp: {}, flags: { 0: true, 5: true }, tpo: {} };
        simP.items.forEach((it, k) => { if (k < 6) simP.resp[k] = DT.rx[it.rid].r.correcta; else if (k < 10) simP.resp[k] = (DT.rx[it.rid].r.correcta + 1) % 4; simP.tpo[k] = 30000; });
        const resP = calificar(simP, DT);
        await t("23. Calificación: escala 0–100 con un decimal", () => resP.total === 12 && resP.correctas === 6 && resP.score === 50);
        await t("24. Calificación: sin respuesta cuenta como incorrecta y se reporta", () => resP.sinResp === 2 && resP.marcadas === 2);
        await t("25. Calificación: tiempo promedio por reactivo", () => resP.tPromSeg === 30);
        await t("26. Curva de fatiga: aciertos por cuartil", () => resP.fatiga.join() === "100,100,0,0");
        await t("27. Desglose por troncal + Inglés Médico", () => { const it = [{ c: bEn.casos_seriados[0].id, rid: bEn.casos_seriados[0].reactivos[0].id }, { c: bMi.casos_seriados[0].id, rid: bMi.casos_seriados[0].reactivos[0].id }]; const r = calificar({ items: it, resp: { 0: DT.rx[it[0].rid].r.correcta }, flags: {}, tpo: {} }, DT); return r.por.en.n === 1 && r.por.en.ok === 1 && r.por.mi.n === 1 && r.por.mi.ok === 0; });
        await t("28. Armado de simulacro determinista con semilla", () => JSON.stringify(armarSimulacro(DT, "mini", 50, mulberry32(9))) === JSON.stringify(armarSimulacro(DT, "mini", 50, mulberry32(9))));
        await t("29. Simulacro: respeta N y no repite reactivos", () => { const s = armarSimulacro(DT, "mini", 50, mulberry32(3)); return s.length === 50 && new Set(s.map((x) => x.rid)).size === 50; });
        await t("30. Simulacro: distribución ponderada (MI ~37 %, inglés ~13 %)", () => { const s = armarSimulacro(DT, "medio", 100, mulberry32(5)); const en = s.filter((x) => DT.rx[x.rid].c.idioma === "en").length, mi = s.filter((x) => DT.rx[x.rid].c.idioma !== "en" && DT.rx[x.rid].c.troncal === "mi").length; return s.length === 100 && en === 13 && mi >= 30 && mi <= 34; });
        await t("31. Simulacro: casos seriados quedan juntos y en orden", () => { const s = armarSimulacro(DT, "mini", 30, mulberry32(11)); for (let k = 1; k < s.length; k++) { if (s[k].c === s[k - 1].c && DT.rx[s[k].rid].n !== DT.rx[s[k - 1].rid].n + 1) return false; } return true; });
        await t("32. Simulacro especial de inglés solo usa casos en inglés", () => { const s = armarSimulacro(DT, "ingles", 50, mulberry32(2)); return s.length === 24 && s.every((x) => DT.rx[x.rid].c.idioma === "en"); });
        await t("33. Filtros: GPC/NOM, inglés, alto rendimiento y troncal", () => filtrarCasos(DT, { gpc: true }, {}).every((c) => c.nom_ref) && filtrarCasos(DT, { ingles: true }, {}).length === 8 && filtrarCasos(DT, { alto: true, troncal: "pedi" }, {}).length === 6);
        await t("34. Filtros: «Solo mis errores» y «No resueltos»", () => { const c0 = bMi.casos_seriados[0]; const R = { [c0.reactivos[0].id]: { n: 1, ok: 0, uok: false } }; c0.reactivos.forEach((r) => { if (!R[r.id]) R[r.id] = { n: 1, ok: 1, uok: true }; }); return filtrarCasos(DT, { errores: true }, R).length === 1 && filtrarCasos(DT, { noResueltos: true }, R).length === DT.casos.length - 1; });
        await t("35. Registrar respuesta actualiza intentos y meta diaria", () => { const rid = bMi.casos_seriados[0].reactivos[0].id; registrar(rid, true, DIA); registrar(rid, false, DIA); const x = resp()[rid]; return x.n === 2 && x.ok === 1 && x.uok === false && diario()[DIA].r === 2; });
        await t("36. Racha de días seguidos con corte", () => { const d = { "2026-12-05": { r: 3 }, "2026-12-04": { t: 2 }, "2026-12-03": { r: 1 }, "2026-12-01": { r: 9 } }; return racha(d, DIA) === 3 && racha({ "2026-12-04": { r: 1 } }, DIA) === 1 && racha({}, DIA) === 0; });
        await t("37. Semáforo: rojo < 60, ámbar 60–74, verde ≥ 75", () => semaforo(59, 100) === "rojo" && semaforo(60, 100) === "ambar" && semaforo(74, 100) === "ambar" && semaforo(75, 100) === "verde" && semaforo(0, 0) === null);
        await t("38. Punto débil: elige el subtema con menor acierto (≥ 3 intentos)", () => { const c = bPedi.casos_seriados; const R = {}; c[0].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; }); c[1].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 1 }; }); const d = puntoDebil(agregar(DT, R)); return d && d.bucket === "pedi" && d.subtema === c[0].subtema && d.p === 0; });
        await t("39. Cola SRS: vencidas primero y tope de nuevas por día", () => { const st = { enarm_p_noms_002: { due: "2026-12-01", ini: "2026-11-01" }, enarm_p_noms_004: { due: "2026-12-04", ini: "2026-11-01" }, enarm_p_noms_006: { due: "2026-12-20", ini: "2026-11-01" } }; const q = colaSRS(DT.perlas, st, "noms", DIA, 5); return q.length === 7 && q[0].id === "enarm_p_noms_002" && q[1].id === "enarm_p_noms_004" && q.every((p) => p.mazo === "noms"); });
        await t("40. Cola SRS: descuenta las nuevas ya vistas hoy", () => { const st = { enarm_p_noms_001: { due: "2026-12-06", ini: DIA }, enarm_p_noms_003: { due: "2026-12-06", ini: DIA } }; return colaSRS(DT.perlas, st, "todos", DIA, 5).length === 3; });
        await t("41. Mis perlas: agregar desde un reactivo sin duplicar", () => { const rid = bMi.casos_seriados[1].reactivos[0].id; return agregarPerla(DT, rid) === true && agregarPerla(DT, rid) === false && misPerlas().length === 1 && misPerlas()[0].mazo === "mias"; });
        await t("42. Simulacro en pausa sobrevive a recarga (persistencia)", () => { const s = nuevoSim("mini", armarSimulacro(DT, "mini", 50, mulberry32(4)), 54); s.resp[3] = 2; s.flags[7] = true; s.i = 9; S.sim = s; guardarSim(); const g = simGuardado(); S.sim = null; return g && g.i === 9 && g.resp[3] === 2 && g.flags[7] === true && g.durMs === 54 * 60000; });
        await t("43. Reloj: tope de 2 s por tick, tiempo por reactivo y fin automático", () => { const s = nuevoSim("mini", [{ c: "x", rid: "y" }], 0.05); const f1 = avanzarTiempo(s, 60000); const f2 = avanzarTiempo(s, 1000); return s.usadoMs === 3000 && s.tpo[0] === 3000 && f1 === false && f2 === true; });
        await t("44. Bloques: el simulacro completo se divide en 2 y el mini en 1", () => { const a = nuevoSim("completo", new Array(40).fill({ c: "x", rid: "y" }), 60), b = nuevoSim("mini", new Array(40).fill({ c: "x", rid: "y" }), 60); return a.bloques === 2 && mitad(a) === 20 && b.bloques === 1 && nuevoSim("completo", new Array(10).fill({}), 10).bloques === 1; });
        await t("45. Perfil: normaliza valores inválidos", () => { lsSet(KE("perfil"), { fecha: "mañana", esp: "zzz", objMin: 90, objMax: 50, meta: -3 }); const p = perfil(); return p.fecha === "" && p.esp === "mi" && p.objMin === 50 && p.objMax === 90 && p.meta === 40; });
        await t("46. Respaldo: solo junta claves ra_v1_enarm_* y 600,000 iteraciones por defecto", () => { const m = memStore({ ra_v1_enarm_a: "1", ra_v1_apikey: "s", ra_v1_proxy_token: "t", ra_v1_study_x: "2", tyo_x: "3" }); return Object.keys(bkCollect(m)).join() === "ra_v1_enarm_a" && BK_ITER === 600000 && (!RAC || RAC.crypto.ITER === 600000); });
        await t("47. Respaldo: cifrar y descifrar ida y vuelta (AES-GCM 256)", async () => { const env = await bkSeal({ ra_v1_enarm_a: "1" }, "clave-prueba-1", 1000); const r = await bkOpen(env, "clave-prueba-1"); return env.format === BK_FORMAT && !JSON.stringify(env).includes("ra_v1_enarm_a") && r.ra_v1_enarm_a === "1"; });
        await t("48. Respaldo: contraseña incorrecta falla y se descartan claves ajenas", async () => { const env = await bkSeal({ ra_v1_enarm_a: "1", ra_v1_apikey: "s", ra_v1_mg_x: "2" }, "clave-prueba-1", 1000); let fallo = false; try { await bkOpen(env, "otra-clave-22"); } catch (_) { fallo = true; } const r = await bkOpen(env, "clave-prueba-1"); return fallo && Object.keys(r).join() === "ra_v1_enarm_a"; });
        await t("49. CAD (fila 36): el caso enseña K ≥ 3.5 mEq/L para iniciar insulina y ya no 3.3", () => {
          const r2 = S.D && S.D.rx.enarm_mi_c002_r2, r3 = S.D && S.D.rx.enarm_mi_c002_r3;
          return !!r2 && !!r3 && r3.r.opciones[r3.r.correcta] === "Potasio sérico ≥ 3.5 mEq/L" && /K es < 3\.5 mEq\/L/.test(r3.r.explicacion) && /≥ 3\.5 mEq\/L/.test(r2.r.explicacion) && !/≥ 3\.3/.test(r2.r.explicacion + r3.r.opciones.join(" "));
        });
        await t("50. Filas 44–46: Plan B 50–100 mL/kg (NOM-031), Kawasaki AAS 80–100 → 3–5 mg/kg/día (IMSS-395-10), preeclampsia AAS 150 mg semanas 12–36 (IMSS-028-22)", () => {
          const pb = S.D && S.D.rx.enarm_pedi_c001_r2, kw = S.D && S.D.rx.enarm_pedi_c003_r2, pe = S.D && S.D.rx.enarm_gyo_c001_r4;
          if (!pb || !kw || !pe) return false;
          const pbOk = /50–100 mL\/kg/.test(pb.r.opciones[pb.r.correcta]) && /7\.2\.6\.2\.1/.test(pb.r.explicacion) && !/a 100 mL\/kg/.test(pb.r.opciones.join(" ") + pb.r.explicacion) && pb.r.explicacion.indexOf("POR PRECISAR") === -1;
          const kwOk = /80–100 mg\/kg\/día en 4 dosis hasta 48 h/.test(kw.r.explicacion) && /6–8 semanas/.test(kw.r.explicacion) && /IMSS-395-10/.test(kw.c.gpc_ref) && !/máximo POR PRECISAR/.test(kw.r.explicacion);
          const peOk = pe.r.opciones[pe.r.correcta].indexOf("150 mg") !== -1 && /semana 12/.test(pe.r.opciones[pe.r.correcta]) && /IMSS-028-22/.test(pe.r.explicacion) && pe.r.explicacion.indexOf("POR PRECISAR") === -1;
          return pbOk && kwOk && peOk;
        });
        await t("51. Pestaña y panel Plan montados en ENARM Assist", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
        await t("52. generarPlanEnarm arma 14 días, prioriza punto débil y respeta guardia", () => {
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: DIA, nombre: "ABCD" }));
          const c = bPedi.casos_seriados; const R = {}; c[0].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; }); lsSet(KE("resp"), R);
          const p = generarPlanEnarm(DT, { minutos: 60, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, DIA);
          return p.length === 14 && p[0].guardia === "guardia" && p[0].dur === 15 && p.some((x) => x.accion === "debil" && x.bucket === "pedi");
        });
        await t("53. syncEnarmARitmo escribe bloques en ra_v1_ritmo_acts sin duplicar", () => {
          const r1 = syncEnarmARitmo(generarPlanEnarm(DT, planCfg(), DIA));
          const r2 = syncEnarmARitmo(generarPlanEnarm(DT, planCfg(), DIA));
          const acts = window.RARitmo ? window.RARitmo.getActs(store) : [];
          return !window.RARitmo || (r1.ok && r2.ok && acts.length === 14 && acts.every((a) => String(a.sourceKey || "").indexOf("plan:enarm:") === 0));
        });
        await t("54. Exportación .ics de ENARM genera VCALENDAR y VALARM", () => {
          if (!window.RARitmo) return true;
          const ics = window.RARitmo.buildICS(generarPlanEnarm(DT, planCfg(), DIA).slice(0, 3), "ENARM Plan");
          return /BEGIN:VCALENDAR/.test(ics) && /VALARM/.test(ics) && /END:VCALENDAR/.test(ics);
        });
        await t("55. renderPlan dibuja 14 días en #plan-body", () => { renderPlan(); return document.querySelectorAll("#plan-body .plan-day").length === 14; });
        await t("56. Resiste arranque sin window.RARitmo (/core/** bloqueado)", () => {
          const prev = window.RARitmo; window.RARitmo = undefined;
          let ok = false; try { ok = generarPlanEnarm(DT, planCfg(), DIA).length === 14; } finally { window.RARitmo = prev; }
          return ok;
        });
        const conDT = (fn) => { const D0 = S.D; S.D = DT; try { return fn(); } finally { if (S.D === DT) S.D = D0; } };
        await t("57. Cinco pestañas; «Practicar» agrupa Casos y Perlas; «Progreso» reemplaza a Diagnóstico", () => {
          const n = document.querySelectorAll(".bottom-nav .nav-btn").length, segs = document.querySelectorAll("#tab-casos [data-pseg], #tab-perlas [data-pseg]").length;
          return n === 5 && segs === 4 && navDe("perlas") === "casos" && navDe("sim") === "sim" && /Progreso/.test($("tab-diag").textContent) && !!document.querySelector('.nav-btn[data-tab="casos"] #nav-due');
        });
        await t("58. RA_FLOW 1.0: aviso hablado, barra de avance accesible y movimiento reducido", () => {
          RAFlow.say("prueba"); const sr = document.getElementById("ra-sr"), top = RAFlow.top({ i: 1, n: 4, left: "a", right: "b" });
          const rm = Array.from(document.styleSheets).some((ss) => { try { return Array.from(ss.cssRules).some((r) => /reduced-motion/.test(r.conditionText || r.cssText || "")); } catch (_) { return false; } });
          return RAFlow.version === "1.0" && sr && sr.getAttribute("aria-live") === "assertive" && /data-ra-run/.test(top) && /aria-valuenow="1"/.test(top) && /width:25%/.test(top) && rm;
        });
        await t("59. Sesión a medias: se guarda en ra_v1_enarm_sesion y se retoma", () => conDT(() => {
          const items = itemsDeCasos(S.D.casos.slice(0, 6)).slice(0, 3);
          S.run = { kind: "estudio", items, i: 1, sel: 0, ok: 1, titulo: "Prueba", volver: "casos", err: [] };
          guardarSesion(); const s = leerSesion();
          const ok = !!store.getItem("ra_v1_enarm_sesion") && s && s.i === 2 && s.items.length === 3 && s.items[2].rid === items[2].rid && s.volver === "casos" && / 3 de 3$/.test(sesionTxt(s).s);
          S.run.i = 2; S.run.sel = 1; guardarSesion(); return ok && leerSesion() === null;
        }));
        await t("60. Perla: tocar voltea y deslizar a la derecha califica «La sabía» (SM-2 = 4)", () => conDT(() => {
          const prevTab = S.tab, prevAct = (document.querySelector(".tab-panel.active") || {}).id, act = (id) => document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === id));
          try {
            lsSet(KE("srs"), {}); const cola = todasPerlas(S.D).slice(0, 2);
            S.sim = null; S.run = { kind: "cards", items: cola.slice(), i: 0, shown: false, hechas: 0, otra: new Set() }; S.tab = "run"; act("tab-run"); drawCard();
            const g1 = RAFlow.gesto(0, 0), volteada = S.run.shown === true && !!$("run-body").querySelector(".flash-r");
            const g2 = RAFlow.gesto(130, 5), st = srs()[cola[0].id];
            return g1 === "voltear" && volteada && g2 === "derecha" && st && st.rep === 1 && S.run.i === 1;
          } finally { act(prevAct); S.tab = prevTab; $("run-body").innerHTML = ""; S.run = null; }
        }));
        await t("61. Teclado: «1» responde la opción A y Enter pasa a la siguiente", () => conDT(() => {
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
        await t("62. «Estudiar ahora» en Hoy: un toque al bloque o a las perlas vencidas", () => conDT(() => {
          renderHoy(); const b = $("btn-estudiar");
          return !!b && /Estudiar ahora/.test(b.textContent) && /10 reactivos/.test(b.textContent) && typeof estudiarAhora === "function";
        }));
        await t("63. Escritorio: hoja compartida ra-ds-1.0.css y pantalla enfocada centrada sin barra lateral", () => {
          const link = document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]');
          const css = Array.from(document.querySelectorAll("style")).map((x) => x.textContent).join("\n");
          return !!link && /body\.ra-foco:has\(\.bottom-nav\) \{ padding-left: 0 !important; \}/.test(css);
        });
        await t("64. Esquema 1.1: valida dificultad (facil/media/dificil) en v1.1 y rechaza valores inválidos", () => {
          const b11 = clonar(bMi); b11.schema_version = "1.1";
          b11.casos_seriados.forEach((c) => c.reactivos.forEach((r, idx) => { r.dificultad = ["facil", "media", "dificil"][idx % 3]; }));
          const bSin = clonar(b11); delete bSin.casos_seriados[0].reactivos[0].dificultad;
          const bMal = clonar(b11); bMal.casos_seriados[0].reactivos[0].dificultad = "extrema";
          return SCH.VERSION === "1.1" && SCH.validarBanco(b11).length === 0 && SCH.validarBanco(bSin).length > 0 && SCH.validarBanco(bMal).length > 0;
        });
        await t("65. Los 2,364 reactivos tienen dificultad asignada (F/M/D 653/1334/377)", () => {
          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;
          const d = SCH.distribucionDificultad(S.D.bancos);
          return d.total === 2364 && d.sin_etiqueta === 0 && d.facil === 653 && d.media === 1334 && d.dificil === 377;
        });
        await t("66. Filtros y analítica v1.6: filtrarCasos por dificultad y calificar desglosa porDif", () => {
          if (!S.D) return false;
          const cf = filtrarCasos(S.D, { dificultad: "facil" }, {}), cd = filtrarCasos(S.D, { dificultad: "dificil" }, {});
          const eF = S.D.rx.enarm_mi_c001_r1, eD = S.D.rx.enarm_mi_c001_r3;
          const r = calificar({ items: [{ c: eF.c.id, rid: eF.r.id }, { c: eD.c.id, rid: eD.r.id }], resp: { 0: eF.r.correcta, 1: (eD.r.correcta + 1) % 4 }, flags: {}, tpo: {} }, S.D);
          return cf.length > 0 && cd.length > 0 && cf.every((c) => c.reactivos.some((rx) => rx.dificultad === "facil")) &&
            cd.every((c) => c.reactivos.some((rx) => rx.dificultad === "dificil")) &&
            r.porDif && r.porDif.facil.ok === 1 && r.porDif.dificil.n === 1 && r.porDif.dificil.ok === 0;
        });
        await t("67. Bancos v1.7: anclas clínicas de hiperkalemia, anafilaxia pediátrica y HPP OMS 2025", () => {
          if (!S.D) return false;
          const hk = S.D.rx.enarm_mi_c008_r2, ana = S.D.rx.enarm_pedi_c008_r2, hpp = S.D.rx.enarm_gyo_c006_r1;
          return S.D.casos.length >= 38 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&
            !!hk && /30 mL IV en 10 minutos/.test(hk.r.opciones[hk.r.correcta]) &&
            !!ana && /0\.3 mg/.test(ana.r.opciones[ana.r.correcta]) && /0\.5 mg/.test(ana.r.opciones[ana.r.correcta]) &&
            !!hpp && /300 mL/.test(hpp.r.opciones[hpp.r.correcta]);
        });
        await t("68. Bancos v1.8: anclas clínicas de hiponatremia ESE 2014, asma pediátrica y labetalol", () => {
          if (!S.D) return false;
          const na = S.D.rx.enarm_mi_c010_r2, asma = S.D.rx.enarm_pedi_c010_r2, lab = S.D.rx.enarm_gyo_c009_r2;
          return S.D.casos.length >= 52 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&
            !!na && /150 mL IV en 20 minutos/.test(na.r.opciones[na.r.correcta]) &&
            !!asma && /40 mg/.test(asma.r.opciones[asma.r.correcta]) &&
            !!lab && /300 mg/.test(lab.r.opciones[lab.r.correcta]);
        });
        await t("69. Bancos v1.9: anclas clínicas de EPOC, estenosis hipertrófica del píloro y fractura expuesta", () => {
          if (!S.D) return false;
          const epoc = S.D.rx.enarm_mi_c014_r2, piloro = S.D.rx.enarm_pedi_c014_r2, exp = S.D.rx.enarm_cx_c010_r2;
          return S.D.casos.length >= 66 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&
            !!epoc && /Prednisona 40 mg VO al día durante 5 días/.test(epoc.r.opciones[epoc.r.correcta]) &&
            !!piloro && /Ultrasonido abdominal/.test(piloro.r.opciones[piloro.r.correcta]) &&
            !!exp && /antibioticoterapia IV precoz/i.test(exp.r.opciones[exp.r.correcta]);
        });
        await t("70. Bancos v1.10: anclas clínicas de estatinas en ERC, K < 3.5 en CAD y placenta previa", () => {
          if (!S.D) return false;
          const erc = S.D.rx.enarm_mi_c018_r3, cadk = S.D.rx.enarm_pedi_c017_r2, pp = S.D.rx.enarm_gyo_c014_r1;
          return S.D.casos.length >= 80 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&
            !!erc && /atorvastatina a tope de 20 mg/i.test(erc.r.opciones[erc.r.correcta]) && /rosuvastatina.*10 mg/i.test(erc.r.opciones[erc.r.correcta]) &&
            !!cadk && /3\.5 mEq\/L/.test(cadk.r.opciones[cadk.r.correcta]) &&
            !!pp && /CONTRAINDICADO realizar tacto vaginal/.test(pp.r.opciones[pp.r.correcta]);
        });
        await t("71. La base, los volúmenes 1–5 y las perlas conservan la aprobación clínica y las respuestas de referencia", () => {
          if (!S.D) return false;
          const sg = SCH.sesgoCorrectas(S.D.bancos.filter((b) => b.estado === "aprobado"));
          const baseCasos = S.D.bancos.filter((b) => !VOL_MOD[b.modulo]);
          const volCasos = S.D.bancos.filter((b) => /^vol[1-5]$/.test(VOL_MOD[b.modulo]));
          const pBase = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length === 66);
          const pVol = (S.D.perlasBancos || []).find((p) => (p.perlas || []).length > 66);
          const baseOk = baseCasos.length === 5 && baseCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pBase && pBase.estado === "aprobado" && pBase.aprobado === "2026-12-09" && !/POR PRECISAR/.test(JSON.stringify(pBase));
          const volAprobados = volCasos.length === 5 && volCasos.every((b) => b.estado === "aprobado" && b.aprobado === "2026-12-14" && !/POR PRECISAR/.test(JSON.stringify(b))) &&
            !!pVol && pVol.estado === "aprobado" && pVol.aprobado === "2026-12-14" && !/POR PRECISAR/.test(JSON.stringify(pVol));
          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;
          return S.D.casos.length === 859 && sg.total === 1708 && S.D.perlas.length === 1146 && baseOk && volAprobados && sg.sesgo === false && sg.conteo.join("/") === "441/459/424/384" &&
            !!acg && /1 mg\/kg\/día.*60 mg\/día/.test(acg.r.opciones[acg.r.correcta]) &&
            !!pcm && /15 mg\/kg por toma.*1,000 mg por toma/.test(pcm.r.opciones[pcm.r.correcta]) &&
            !!sep && /1 a 2 L IV/.test(sep.r.opciones[sep.r.correcta]);
        });
        await t("72. Volúmenes 1–11 integrados, enlaces válidos, sin Markdown ** y armonización clínica", () => {
          if (!S.D) return false;
          const volsOk = S.D.bancos.length === 16 && Array.from({ length: 11 }, (_, i) => "vol" + (i + 1)).every((v) => S.D.casos.some((c) => S.D.volDe[c.id] === v)) &&
            S.D.casos.filter((c) => /^vol/.test(S.D.volDe[c.id])).length === 765;
          const sinMd = S.D.casos.every((c) => ![c.subtema, c.vineta, ...c.reactivos.flatMap((r) => [r.pregunta, r.explicacion, ...r.opciones, ...r.descarte_distractores])].some((x) => /\*\*/.test(x || ""))) &&
            S.D.perlas.every((p) => !/\*\*/.test((p.f || "") + (p.r || "")));
          const enlacesOk = S.D.casos.every((c) => c.enlace_assist === "" || SCH.ENLACE_RE.test(c.enlace_assist));
          const cad1 = S.D.rx.enarm_voluno_c012_r2, cad2 = S.D.rx.enarm_volcuatro_c087_r1;
          const pe1 = S.D.rx.enarm_voluno_c062_r4, pe2 = S.D.rx.enarm_volcinco_c050_r4;
          const pb = S.D.rx.enarm_voluno_c053_r1, hk1 = S.D.rx.enarm_voluno_c022_r1, hk2 = S.D.rx.enarm_volcuatro_c010_r1;
          const kw1 = S.D.caso.enarm_voluno_c055, kw2 = S.D.caso.enarm_volcuatro_c036;
          const clinOk = !!cad1 && /3\.5 mEq\/L/.test(cad1.r.opciones[cad1.r.correcta]) && !/3\.3/.test(cad1.r.opciones[cad1.r.correcta]) &&
            !!cad2 && /3\.5 mEq\/L/.test(cad2.r.opciones[cad2.r.correcta]) &&
            !!pe1 && /150 mg\/día por la noche desde la semana 12/.test(pe1.r.opciones[pe1.r.correcta]) &&
            !!pe2 && /150 mg\/día por la noche desde la semana 12/.test(pe2.r.opciones[pe2.r.correcta]) &&
            !!pb && /50–100 mL\/kg/.test(pb.r.opciones[pb.r.correcta]) &&
            !!hk1 && /30 mL IV en 10 minutos/.test(hk1.r.opciones[hk1.r.correcta]) &&
            !!hk2 && /30 mL IV en 10 minutos/.test(hk2.r.opciones[hk2.r.correcta]) &&
            !!kw1 && /IMSS-395-10/.test(kw1.gpc_ref) && !!kw2 && /IMSS-395-10/.test(kw2.gpc_ref);
          return volsOk && sinMd && enlacesOk && clinOk;
        });
        await t("73. Filtros v1.12 (volumen, búsqueda) y fusión de múltiples bancos de perlas", () => {
          if (!S.D) return false;
          const v1 = filtrarCasos(S.D, { vol: "vol1" }, {});
          const busq = filtrarCasos(S.D, { q: "Kawasaki" }, {});
          const pExtra = Object.assign({}, perlasP, { perlas: [Object.assign({}, perlasP.perlas[0], { id: "enarm_p_noms_999" })] });
          const dm = indexar([bMi], [perlasP, pExtra]);
          return v1.length === 91 && busq.length >= 2 && dm.perlas.length === 31 && dm.mazos.length === 2;
        });
        await t("74. Al abrir, los bloques rápidos usan los 547 casos aprobados (1,708 reactivos)", () => {
          if (!S.D) return false;
          const activos = casosActivosHoy(S.D);
          const rxN = activos.reduce((a, c) => a + c.reactivos.length, 0);
          const v1Case = S.D.casos.find((c) => S.D.volDe[c.id] === "vol1");
          const baseCase = S.D.casos.find((c) => S.D.volDe[c.id] === "base");
          return activos.length === 547 && rxN === 1708 && S.D.perlas.length === 1146 && !!v1Case && !esBorradorBeta(S.D, v1Case) && !!baseCase && !esBorradorBeta(S.D, baseCase);
        });
        await t("75. v1.16 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["enarm"] === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('await t("01. Configuración: prefijo ra_v1_enarm_') >= 0));
        await t("76. El pie muestra el total de casos y distingue los reactivos en revisión", () => {
          const pie = (document.querySelector(".app-foot") || {}).textContent || "";
          return /v1\.26/.test(pie) && /859 casos/.test(pie) && /2,364 reactivos \(656 en revisión\)/.test(pie) && /1,146 perlas aprobadas/.test(pie);
        });
        await t("77. Hoy separa el banco aprobado de los volúmenes 6–11 opcionales", () => {
          renderHoy();
          const txt = (document.getElementById("hoy-body") || {}).textContent || "";
          const toggle = document.getElementById("en-beta-toggle");
          return toggle && !toggle.checked && /547 casos, 1708 reactivos y 1146 perlas/.test(txt) && /312 casos y 656 reactivos/.test(txt);
        });
        await t("78. v1.19 Hojas modales en iPhone: RASheet 1.0 sigue al teclado (--ra-vvh, --ra-kb-inset) y cierra al deslizar, sin tocar localStorage", () => {
          const R = window.RASheet;
          if (!R || R.version !== "1.0.0") return false;
          const sin = R.computeViewport(800, 800, 0), con = R.computeViewport(800, 480, 0);
          return sin.kbOpen === false && con.kbOpen === true && con.kbInset === 320 && R.shouldDismiss(90, 500) === true && R.shouldDismiss(10, 500) === false && document.documentElement.style.getPropertyValue("--ra-vvh") !== "";
        });
        await t("79. Los 32 casos del volumen 6 se filtran y entran en simulacros solo al activarlos", () => {
          const casos = filtrarCasos(S.D, { vol: "vol6" }, {});
          const ingles = () => armarSimulacro(S.D, "ingles", 300, mulberry32(6));
          if (casos.length !== 32 || !casos.every((c) => esBorradorBeta(S.D, c) && c.reactivos.length === 3)) return false;
          if (ingles().length !== 118 || armarSimulacro(S.D, "completo", 280, mulberry32(6)).some((it) => S.D.volDe[it.c] === "vol6")) return false;
          lsSet(KE("incluir_beta_vol6_11"), true);
          try {
            return casosActivosHoy(S.D).length === 859 && ingles().filter((it) => S.D.volDe[it.c] === "vol6").length === 24;
          } finally { store.removeItem(KE("incluir_beta_vol6_11")); }
        });
        await t("80. Volúmenes 7–10 con 50 casos por troncal, 10 en inglés y participación opcional", () => {
          if (casosActivosHoy(S.D).length !== 547) return false;
          const troncales = ["mi", "pedi", "gyo", "cx"];
          const completos = troncales.every((troncal, i) => {
            const cs = filtrarCasos(S.D, { vol: "vol" + (7 + i) }, {});
            return cs.length === 50 && cs.filter((c) => c.idioma === "en").length === 10 &&
              cs.every((c) => c.troncal === troncal && esBorradorBeta(S.D, c) && c.reactivos.length === 2);
          });
          lsSet(KE("incluir_beta_vol6_11"), true);
          try {
            const items = armarSimulacro(S.D, "ingles", 300, mulberry32(10));
            return completos && items.length === 246 &&
              troncales.every((_, i) => items.filter((it) => S.D.volDe[it.c] === "vol" + (7 + i)).length === 20);
          } finally { store.removeItem(KE("incluir_beta_vol6_11")); }
        });
        await t("81. Accesibilidad: en el simulacro todos los botones tienen nombre para lector de pantalla, también las flechas «Anterior» y «Siguiente»", () => {
          const box = $("run-body"), previo = box.innerHTML;
          try {
            S.sim = nuevoSim("mini", armarSimulacro(S.D, "mini", 50, mulberry32(4)), 54); S.sim.i = 1; drawSim();
            const nombre = (x) => (x.getAttribute("aria-label") || x.textContent).trim(), sx = (a) => box.querySelector('[data-sx="' + a + '"]');
            const b = Array.from(box.querySelectorAll("button")), flechas = nombre(sx("prev")) === "Anterior" && nombre(sx("next")) === "Siguiente";
            S.sim.i = S.sim.items.length - 1; drawSim();
            return b.length > 7 && b.every(nombre) && flechas && nombre(sx("next")) === "Terminar" && !sx("next").hasAttribute("aria-label");
          } finally { S.sim = null; box.innerHTML = previo; }
        });
        await t("82. El plan de estudio lee tu rol completo: el de TyO, con vacaciones y cambios de un día (RARitmo 1.0.1)", () => {
          store.removeItem(K("rol"));
          store.setItem("tyo_rol_v60", JSON.stringify({ v: 1, guardias: [{ id: "g1", nombre: "Guardia A-D", n: 4, inicio: "2026-12-22", ent: "07:00", sal: "07:00" }], vacaciones: [{ id: "v1", desde: "2026-12-30", hasta: "2026-12-31", nota: "" }], cambios: [{ id: "c1", fecha: "2026-12-26", gid: "g1", tipo: "quitar" }] }));
          try {
            const p = generarPlanEnarm(DT, { minutos: 60, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, "2026-12-22");
            const dia = (d) => (p.find((x) => x.date === d) || {}).guardia;
            return p.length === 14 && dia("2026-12-22") === "guardia" && dia("2026-12-23") === "posguardia" && dia("2026-12-26") === "libre" && dia("2026-12-27") === "libre" && dia("2026-12-30") === "libre" && dia("2027-01-03") === "guardia";
          } finally { store.removeItem("tyo_rol_v60"); }
        });
        await t("83. v1.24 Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro", () => { const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector('svg.brand-mark use[href="#i-brand"]'); const t = document.querySelector('link[rel="apple-touch-icon"]'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\/)icon-180\.png$/.test(t.getAttribute("href")) && getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540"; });
        await t("84. v1.25 Marca 2.1: una sola voz, sin letra de máquina ni mayúsculas forzadas", () => { const s = getComputedStyle(document.body).getPropertyValue("--mono"), m = document.querySelector(".mini-label, .metric-label, .tag"); return /Commissioner/.test(s) && (!m || getComputedStyle(m).textTransform === "none"); });
        await t("85. Volumen 11 con 20 casos por troncal y 24 reactivos en inglés solo tras aceptar el nuevo conjunto", () => {
          const cs = filtrarCasos(S.D, { vol: "vol11" }, {});
          if (cs.length !== 80 || !cs.every((c) => esBorradorBeta(S.D, c) && c.reactivos.length === 2)) return false;
          if (!["mi", "pedi", "gyo", "cx"].every((t) => cs.filter((c) => c.troncal === t).length === 20)) return false;
          const en = () => armarSimulacro(S.D, "ingles", 300, mulberry32(11)).filter((it) => S.D.volDe[it.c] === "vol11");
          lsSet(KE("incluir_beta_vol6_10"), true);
          try {
            if (casosActivosHoy(S.D).length !== 547 || en().length !== 0) return false;
            lsSet(KE("incluir_beta_vol6_11"), true);
            return en().length === 24;
          } finally {
            store.removeItem(KE("incluir_beta_vol6_10"));
            store.removeItem(KE("incluir_beta_vol6_11"));
          }
        });
        await t("86. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), nat = new RegExp("\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\s*\\(");
          const b = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/) || [])[1];
          return !nat.test(src) && Number(b) === ENARM_CFG.tests && Number(h) === ENARM_CFG.tests && out.length + 1 === ENARM_CFG.tests;
        });
      } finally {
        store = realStore; S.run = realRun; S.sim = realSim;
        if (S.D) renderHoy();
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
