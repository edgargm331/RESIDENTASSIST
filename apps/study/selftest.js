/* STUDY · autodiagnóstico determinístico de Resident Assist (apps/study/selftest.js).
   Se carga solo al pulsar «Ejecutar pruebas»: no pesa al abrir la app. Sin modo estricto a propósito:
   `with (__raAmbito)` deja las pruebas escritas igual que dentro de index.html; __raAmbito = raPruebasAmbito() de index.html.
   Para agregar una prueba, va dentro de la función, junto a las demás (mismo formato que siempre). */
window.RA_SELFTEST = window.RA_SELFTEST || {};
window.RA_SELFTEST["study"] = function (__raAmbito) {
  with (__raAmbito) {
    return async function () {
      if (runSelfTest.busy) return null;
      runSelfTest.busy = true; $("btn-run-selftest").disabled = true;
      const out = [], realStore = window.localStorage, realRun = S.run;
      const antes = JSON.stringify(bkCollect(window.localStorage));
      const t = async (name, fn) => { let pass = false, det = ""; try { pass = !!(await fn()); } catch (e) { det = e.message; } out.push({ name, pass, det }); };
      store = memStore({});
      try {
        const D = "2026-12-05";
        await t("01. Configuración: prefijo ra_v1_study_ y caché study-", () => STUDY_CFG.prefix === "ra_v1_study_" && /^study-v/.test(STUDY_CFG.cacheName));
        await t("02. KS() escribe solo claves con prefijo propio", () => { lsSet(KS("x"), 1); return store.length === 1 && store.key(0) === "ra_v1_study_x"; });
        await t("03. K() de tema compartido es ra_v1_theme", () => K("theme") === "ra_v1_theme");
        await t("04. addDays cruza mes y año", () => addDays("2026-12-30", 3) === "2027-01-02" && addDays("2026-02-28", 1) === "2026-03-01");
        await t("05. SM-2: primera respuesta «Bien» → 1 día", () => { const s = sm2(null, 4, D); return s.int === 1 && s.rep === 1 && s.due === "2026-12-06"; });
        await t("06. SM-2: segunda «Bien» → 6 días", () => sm2(sm2(null, 4, D), 4, D).int === 6);
        await t("07. SM-2: tercera «Bien» → int × facilidad", () => { const s2 = sm2(sm2(null, 4, D), 4, D); return sm2(s2, 4, D).int === Math.round(6 * s2.ef); });
        await t("08. SM-2: «Otra vez» reinicia y cuenta el olvido", () => { const s = sm2(sm2(sm2(null, 5, D), 5, D), 1, D); return s.rep === 0 && s.int === 0 && s.lap === 1 && s.due === D; });
        await t("09. SM-2: la facilidad nunca baja de 1.3", () => { let s = null; for (let i = 0; i < 12; i++) s = sm2(s, 1, D); return s.ef === 1.3; });
        await t("10. SM-2: «Fácil» sube la facilidad", () => sm2(null, 5, D).ef > 2.5 && sm2(null, 3, D).ef < 2.5);
        await t("11. esc() neutraliza HTML", () => esc('<img src=x onerror="a">') === "&lt;img src=x onerror=&quot;a&quot;&gt;");
        await t("12. rich() resalta POR PRECISAR y escapa lo demás", () => rich("<b>dosis POR PRECISAR") === '&lt;b&gt;dosis <mark class="pp">POR PRECISAR</mark>');
        await t("13. barajar conserva los elementos", () => { const a = [1, 2, 3, 4, 5, 6]; return barajar(a).sort().join() === a.join() && a.join() === "1,2,3,4,5,6"; });
        await t("14. Esquema: un tema válido pasa", () => validarTema(temaPrueba()).length === 0);
        await t("15. Esquema: detecta pregunta con dos correctas", () => { const x = temaPrueba(); x.preguntas[0].opciones[1].ok = true; return validarTema(x).some((e) => /una sola correcta/.test(e)); });
        await t("16. Esquema: detecta enlace roto del caso", () => { const x = temaPrueba(); x.caso.nodos.n1.opciones[0].ir = "nada"; return validarTema(x).some((e) => /ir roto/.test(e)); });
        await t("17. Esquema: exige guía con nombre y año", () => { const x = temaPrueba(); x.guias = [{ nombre: "X" }]; return validarTema(x).some((e) => /guías/.test(e)); });
        await t("18. Esquema: detecta ids repetidos", () => { const x = temaPrueba(); x.tarjetas[1].id = x.tarjetas[0].id; return validarTema(x).some((e) => /repetido/.test(e)); });
        await t("19. Temario publicado cargó y es válido", () => S.temario && validarTemario(S.temario).length === 0 && S.orden.length >= 10);
        await t("20. Todos los temas cargaron y cumplen el esquema", () => S.errores.length === 0 && temasCargados().length === S.orden.length);
        await t("21. Cada pregunta publicada tiene exactamente una correcta", () => temasCargados().every((s) => S.temas[s].preguntas.every((p) => p.opciones.filter((o) => o.ok === true).length === 1)));
        await t("22. Cada caso publicado tiene final y enlaces válidos", () => temasCargados().every((s) => { const c = S.temas[s].caso; return Object.values(c.nodos).some((n) => n.fin) && Object.values(c.nodos).every((n) => n.fin || n.opciones.every((o) => c.nodos[o.ir])); }));
        await t("23. Cada guía publicada tiene año de 4 dígitos o «POR PRECISAR»", () => temasCargados().every((s) => S.temas[s].guias.every((g) => g.nombre && anioGuiaOk(g.anio))) && !anioGuiaOk(null) && !anioGuiaOk("2021"));
        await t("24. Ningún tema se marca aprobado sin fecha", () => temasCargados().every((s) => S.temas[s].estado !== "aprobado" || /^\d{4}-\d{2}-\d{2}$/.test(S.temas[s].aprobado || "")));
        await t("25. Progreso: registrar aciertos por tema", () => { setProg(S.orden[0], (p) => { p.q = { ok: 2, n: 4 }; return p; }); return prog(S.orden[0]).q.n === 4 && pct(2, 4) === 50; });
        await t("26. Temas débiles: < 70 % con 3 o más respuestas", () => debiles().some((d) => d.slug === S.orden[0]));
        await t("27. Repaso: tema abierto aporta máximo " + STUDY_CFG.nuevasPorDia + " nuevas al día", () => { const c = colaRepaso(D); return c.length === Math.min(STUDY_CFG.nuevasPorDia, S.temas[S.orden[0]].tarjetas.length); });
        await t("28. Repaso: tarjeta calificada sale de la cola hasta su fecha", () => { const c0 = S.temas[S.orden[0]].tarjetas[0]; const all = {}; all[ck(S.orden[0], c0.id)] = sm2(null, 5, D); lsSet(KS("srs"), all); return !colaRepaso(D).some((x) => x.c.id === c0.id && x.slug === S.orden[0]); });
        await t("29. Repaso: tarjeta vencida vuelve a la cola", () => { const c0 = S.temas[S.orden[0]].tarjetas[0]; return colaRepaso(addDays(D, 400)).some((x) => x.c.id === c0.id); });
        await t("30. Perfil por defecto: residente R1", () => { store.removeItem(KS("perfil")); const p = perfil(); return p.modo === "residente" && p.anio === "R1"; });
        await t("31. Perfil: valores inválidos se corrigen", () => { lsSet(KS("perfil"), { modo: "x", anio: "R9" }); const p = perfil(); return p.modo === "residente" && p.anio === "R1"; });
        await t("32. Respaldo: solo junta claves ra_v1_study_*", () => { const m = memStore({ ra_v1_study_a: "1", ra_v1_apikey: "s", ra_v1_proxy_token: "t", ra_v1_mg_x: "2", tyo_x: "3" }); const c = bkCollect(m); return Object.keys(c).join() === "ra_v1_study_a"; });
        await t("33. Respaldo: cifrar y descifrar ida y vuelta", async () => { const env = await bkSeal({ ra_v1_study_a: "1" }, "clave-prueba-1", 1000); const r = await bkOpen(env, "clave-prueba-1"); return env.format === "ra-study-backup-v1" && !("ra_v1_study_a" in env) && r.ra_v1_study_a === "1"; });
        await t("34. Respaldo: contraseña incorrecta falla", async () => { const env = await bkSeal({ ra_v1_study_a: "1" }, "clave-prueba-1", 1000); try { await bkOpen(env, "otra-clave-22"); return false; } catch (_) { return true; } });
        await t("35. Respaldo: al importar descarta claves ajenas", async () => { const env = await bkSeal({ ra_v1_study_a: "1", ra_v1_apikey: "s", ra_v1_mg_x: "2" }, "clave-prueba-1", 1000); const r = await bkOpen(env, "clave-prueba-1"); return Object.keys(r).join() === "ra_v1_study_a"; });
        await t("36. Sin alert/confirm/prompt nativos en el código", () => { const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"); const re = new RegExp("\\b(?:window\\.)?(?:al" + "ert|con" + "firm|pro" + "mpt)\\s*\\("); return !re.test(src); });
        await t("37. Enlace #tema= con nombres internos (constructor, __proto__) no abre nada", () => slugDeHash("#tema=constructor") === null && slugDeHash("#tema=__proto__") === null && slugDeHash("#tema=" + S.orden[0]) === S.orden[0] && objeto("5").constructor === Object);
        await t("39. Casos: corregir después de un error no cuenta como acierto", () => { const x = temaPrueba(); x.caso.nodos.n1.opciones[1].ir = "e1"; x.caso.nodos.e1 = { texto: "e", opciones: [{ t: "corrige", ir: "fin", ok: true, fb: "f" }, { t: "sigue", ir: "fin", ok: false, fb: "f" }] }; return rescatesConAcierto(x.caso).join() === "e1" && temasCargados().every((s) => rescatesConAcierto(S.temas[s].caso).length === 0); });
        await t("40. Cada tema de todos los módulos live está en CORE_ASSETS de sw.js", async () => {
          const sw = await (await fetch("./sw.js", { cache: "no-cache" })).text();
          if (sw.indexOf('"' + STUDY_CFG.cacheName + '"') < 0 || sw.indexOf('"./contenido/modulos.json"') < 0) return false;
          const mods = await getJSON("./contenido/modulos.json");
          const vivos = (mods.modulos || []).filter((m) => m.estado === "live");
          if (!vivos.length) return false;
          for (const m of vivos) {
            if (sw.indexOf('"./contenido/' + m.id + '/temario.json"') < 0) return false;
            const tm = await getJSON("./contenido/" + m.id + "/temario.json");
            const slugs = (tm.unidades || []).reduce((a, u) => a.concat(u.temas || []), []);
            if (!slugs.length || !slugs.every((s) => sw.indexOf('"./contenido/' + m.id + '/' + s + '.json"') > 0)) return false;
          }
          return true;
        });
        await t("41. modulos.json lista 15 especialidades live (0 pronto) y los 15 temarios cargan válidos", async () => {
          const mods = await getJSON("./contenido/modulos.json");
          const list = mods && Array.isArray(mods.modulos) ? mods.modulos : [];
          const vivos = list.filter((m) => m.estado === "live");
          const pronto = list.filter((m) => m.estado !== "live");
          if (list.length !== 15 || vivos.length !== 15 || pronto.length !== 0) return false;
          for (const m of vivos) {
            const tm = await getJSON("./contenido/" + m.id + "/temario.json");
            if (validarTemario(tm).length) return false;
            const slugs = tm.unidades.reduce((a, u) => a.concat(u.temas || []), []);
            for (const s of slugs) {
              const tema = await getJSON("./contenido/" + m.id + "/" + s + ".json");
              if (validarTema(tema).length) return false;
            }
          }
          return true;
        });
        await t("42. validarTema() acepta campos v1.4 y rechaza enlaces_assist inseguros", () => {
          const ok11 = temaPrueba();
          ok11.resumen.tabla_rapida = { titulo: "Meta", columnas: ["Parámetro", "Valor"], filas: [["pH", "< 7.3"]] };
          ok11.resumen.banderas_rojas = ["Choque", "Deterioro neurológico"];
          ok11.enlaces_assist = [{ etiqueta: "Ir a TyO", href: "../tyo/" }];
          ok11.caso.nodos.n1.opciones[1].error_critico = true;
          const badJs = temaPrueba();
          badJs.enlaces_assist = [{ etiqueta: "XSS", href: "javascript:al" + "ert(1)" }];
          const badHttps = temaPrueba();
          badHttps.enlaces_assist = [{ etiqueta: "Ext", href: "https://ejemplo.com/" }];
          return validarTema(ok11).length === 0 &&
            validarTema(badJs).some((e) => /enlaces_assist/.test(e)) &&
            validarTema(badHttps).some((e) => /enlaces_assist/.test(e)) &&
            hrefSeguro("../mi/") && hrefSeguro("./tema") && !hrefSeguro("//evil.com");
        });
        await t("43. Integridad de enlaces_assist, rescatesConAcierto === 0 y catálogo completo (>= 104 temas)", async () => {
          const okCargados = temasCargados().every((s) => {
            const tema = S.temas[s];
            const ea = tema.enlaces_assist || [];
            return rescatesConAcierto(tema.caso).length === 0 && ea.every((el) => el && el.etiqueta && hrefSeguro(el.href));
          });
          if (!okCargados) return false;
          const mods = await getJSON("./contenido/modulos.json");
          let totalTemas = 0;
          for (const m of mods.modulos || []) {
            if (m.estado !== "live") return false;
            const tm = await getJSON("./contenido/" + m.id + "/temario.json");
            const slugs = tm.unidades.reduce((a, u) => a.concat(u.temas || []), []);
            for (const s of slugs) {
              const tema = await getJSON("./contenido/" + m.id + "/" + s + ".json");
              const ea = tema.enlaces_assist || [];
              if (rescatesConAcierto(tema.caso).length !== 0) return false;
              if (!ea.every((el) => el && el.etiqueta && hrefSeguro(el.href))) return false;
              totalTemas++;
            }
          }
          return totalTemas >= 104;
        });
        await t("44. Especialidades troncales (8) tienen >= 2 unidades y >= 8 temas, y catálogo >= 104 temas", async () => {
          const mods = await getJSON("./contenido/modulos.json");
          const troncales = (mods.modulos || []).filter((m) => m.nivel === 1);
          if (troncales.length !== 8) return false;
          let total = 0;
          for (const m of mods.modulos || []) {
            const tm = await getJSON("./contenido/" + m.id + "/temario.json");
            const slugs = (tm.unidades || []).reduce((a, u) => a.concat(u.temas || []), []);
            if (m.nivel === 1 && (tm.unidades.length < 2 || slugs.length < 8)) return false;
            total += slugs.length;
          }
          return total >= 104;
        });
        await t("45. Estado «en revisión» (v0.5): válido sin fecha, rechazado con fecha; aprobado exige fecha; etiquetas Borrador / En revisión / Aprobado", () => {
          const b = temaPrueba(), r = Object.assign(temaPrueba(), { estado: "en_revision" }), rf = Object.assign(temaPrueba(), { estado: "en_revision", aprobado: "2026-12-06" });
          const a = Object.assign(temaPrueba(), { estado: "aprobado", aprobado: "2026-12-06" }), an = Object.assign(temaPrueba(), { estado: "aprobado" }), x = Object.assign(temaPrueba(), { estado: "revisado" });
          return validarTema(b).length === 0 && validarTema(r).length === 0 && validarTema(rf).length > 0 && validarTema(a).length === 0 && validarTema(an).length > 0 && validarTema(x).length > 0 &&
            /tag-gold">Borrador</.test(etiquetaEstado(b)) && /tag-gold">En revisión</.test(etiquetaEstado(r)) && />Aprobado 2026-12-06</.test(etiquetaEstado(a));
        });
        await t("46. TyO Unidad 1: 20 temas aprobados y sin POR PRECISAR (filas 107–110)", async () => {
          const u1 = ["fractura-cadera", "fractura-radio-distal", "fracturas-expuestas", "sindrome-compartimental", "politrauma-control-danos", "luxacion-glenohumeral", "fracturas-pelvis", "fractura-diafisaria-femur", "fractura-meseta-tibial", "fractura-tobillo", "lesion-lca", "lumbalgia-hernia-discal", "trauma-raquimedular-cervical", "osteoartrosis-rodilla", "artritis-septica-osteomielitis", "displasia-cadera", "tumor-oseo", "fractura-supracondilea", "epifisiolisis-femoral", "pie-equino-varo"];
          const ts = await Promise.all(u1.map((sl) => fetch("./contenido/tyo/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));
          const otro = await fetch("./contenido/tyo/lesion-lca.json", { cache: "no-store" }).then((r) => r.json());
          return ts.every((t) => validarTema(t).length === 0 && t.estado === "aprobado" && t.aprobado === "2026-12-08" && !/POR PRECISAR/.test(JSON.stringify(t)));
        });
        await t("47. Cierre clínico Study (v1.7): búsqueda local citada y 120/120 temas aprobados", async () => {
          const troncales = ["mi", "cx", "gyo", "pedi"];
          const reg = await fetch("./contenido/modulos.json", { cache: "no-store" }).then((r) => r.json());
          let total = 0;
          for (const m of reg.modulos.filter((x) => x.estado === "live")) {
            const tm = await fetch("./contenido/" + m.id + "/temario.json", { cache: "no-store" }).then((r) => r.json());
            const slugs = (tm.unidades || []).flatMap((u) => u.temas || []);
            total += slugs.length;
            const todos = await Promise.all(slugs.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));
            const fechaEsp = m.id === "tyo" ? "2026-12-08" : "2026-12-09";
            if (todos.some((x) => x.estado !== "aprobado" || x.aprobado !== fechaEsp || /POR PRECISAR/.test(JSON.stringify(x)) || validarTema(x).length > 0)) return false;
            if (troncales.includes(m.id)) {
              if ((tm.unidades || []).length < 3 || slugs.length < 12) return false;
              const u3 = (tm.unidades || []).find((u) => u.id === "u3");
              if (!u3 || u3.anios !== "R2" || u3.temas.length !== 4) return false;
              const ts = await Promise.all(u3.temas.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));
              if (ts.some((x) => !x.resumen.tabla_rapida || !(x.resumen.banderas_rojas || []).length)) return false;
            }
          }
          if (total !== 120 || !window.RARagSearch || window.RARagSearch.VERSION !== "1.0.1") return false;
          const corpus = await cargarCorpusRag();
          const result = window.RARagSearch.search(corpus, "crisis asmatica pediatrica", { limit: 3 });
          return result.ok && !result.abstained && result.results[0].slug === "crisis-asmatica-pediatrica" && !!result.results[0].citation && !!result.results[0].sourcePointer;
        });
        await t("48. Pestaña y panel Plan montados en Study", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
        await t("49. generarPlanStudy crea 14 días según perfil y respeta Rol de guardia", () => {
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: D, nombre: "ABCD" }));
          const p = generarPlanStudy({ temasSemana: 4, minutos: 45, hora: "20:00", remindMin: 15, respetarRol: true }, D);
          return p.length === 14 && p[0].guardia === "guardia" && p[0].dur === 15 && p[1].guardia === "posguardia" && p.some((x) => x.kind === "tema" && x.dur === 45);
        });
        await t("50. syncStudyARitmo guarda bloques en ra_v1_ritmo_acts sin duplicar", () => {
          const r1 = syncStudyARitmo(generarPlanStudy(planCfg(), D));
          const r2 = syncStudyARitmo(generarPlanStudy(planCfg(), D));
          const acts = window.RARitmo ? window.RARitmo.getActs(store) : [];
          return !window.RARitmo || (r1.ok && r2.ok && acts.length === 14 && acts.every((a) => String(a.sourceKey || "").indexOf("plan:study:") === 0));
        });
        await t("51. Exportación .ics desde Plan genera eventos y VALARM válidos", () => {
          if (!window.RARitmo) return true;
          const p = generarPlanStudy(planCfg(), D);
          const ics = window.RARitmo.buildICS(p.slice(0, 3), "Study Plan");
          return /BEGIN:VCALENDAR/.test(ics) && /VALARM/.test(ics) && /END:VCALENDAR/.test(ics);
        });
        await t("52. renderPlan dibuja agenda y controles sin errores", () => { renderPlan(); return /Sincronizar con Ritmo/.test($("plan-body").textContent) && document.querySelectorAll("#plan-body .plan-day").length === 14; });
        await t("53. Arranque seguro si window.RARitmo no está definido (/core/** bloqueado)", () => {
          const prev = window.RARitmo; window.RARitmo = undefined;
          let ok = false;
          try { ok = typeof guardiaEn(D).status === "string" && generarPlanStudy(planCfg(), D).length === 14; } finally { window.RARitmo = prev; }
          return ok;
        });
        await t("54. Cinco pestañas; «Practicar» agrupa Tarjetas y Preguntas", () => {
          const n = document.querySelectorAll(".bottom-nav .nav-btn").length;
          const prev = S.tab; go("practica"); const act = document.querySelector(".nav-btn.active"); const ok = n === 5 && act && act.dataset.tab === "repaso" && document.querySelectorAll("#tab-practica [data-pseg], #tab-repaso [data-pseg]").length === 4;
          go(prev || "ajustes"); return ok;
        });
        await t("55. RA_FLOW 1.0: aviso para lector de pantalla y barra de avance accesible", () => {
          RAFlow.say("prueba"); const sr = document.getElementById("ra-sr"); const top = RAFlow.top({ i: 2, n: 4, left: "a", right: "b" });
          return RAFlow.version === "1.0" && sr && sr.getAttribute("aria-live") === "assertive" && /data-ra-run/.test(top) && /aria-valuenow="2"/.test(top) && /width:50%/.test(top) && /aria-label="Salir/.test(top);
        });
        await t("56. Sesión a medias: se guarda en ra_v1_study_sesion y se retoma con el mismo orden de opciones", () => {
          const slug = temasCargados()[0], tm = S.temas[slug], box = document.createElement("div");
          S.run = { ctx: "practica", kind: "quiz", items: tm.preguntas.slice(0, 3).map((p) => ({ slug, p, ops: barajar(p.opciones) })), i: 1, sel: 0, ok: 1, box, err: [] };
          guardarSesion(); const raw = lsGet(KS("sesion"), null), s = leerSesion();
          const ok = raw && store.getItem("ra_v1_study_sesion") && s && s.i === 2 && s.items.length === 3 && s.items[2].ops.every((o, k) => o === S.run.items[2].ops[k]) && s.items[0].p === tm.preguntas[0] && sesionTxt(s).s === "Pregunta 3 de 3";
          S.run.i = 2; S.run.sel = 1; guardarSesion(); const fin = leerSesion() === null;
          return ok && fin;
        });
        await t("57. Tarjeta: tocar voltea y deslizar a la derecha califica «La sabía» (SM-2 = 4)", () => {
          const slug = temasCargados()[0], tm = S.temas[slug], panel = document.querySelector(".tab-panel.active") || $("tab-ajustes"), box = document.createElement("div"); panel.appendChild(box);
          try {
            lsSet(KS("srs"), {});
            runCards(tm.tarjetas.slice(0, 2).map((c) => ({ slug, c })), box, "repaso", false);
            const g1 = RAFlow.gesto(0, 0), volteada = S.run.shown === true && !!box.querySelector(".flash-r");
            const g2 = RAFlow.gesto(120, 4), st = srs()[ck(slug, tm.tarjetas[0].id)];
            return g1 === "voltear" && volteada && g2 === "derecha" && st && st.rep === 1 && S.run.i === 1 && hechasHoy() >= 1;
          } finally { box.remove(); S.run = null; }
        });
        await t("58. Teclado: «1» responde la opción A y Enter pasa a la siguiente", () => {
          const slug = temasCargados()[0], tm = S.temas[slug], panel = document.querySelector(".tab-panel.active") || $("tab-ajustes"), box = document.createElement("div"); panel.appendChild(box);
          const ev = (key) => ({ key, target: document.body, defaultPrevented: false, preventDefault() {} });
          const sh = $("sheet"), shOpen = sh.classList.contains("open"); sh.classList.remove("open");
          try {
            startQuiz(tm.preguntas.slice(0, 2).map((p) => ({ slug, p })), box, "practica");
            const k1 = RAFlow.key(ev("1")), resp = S.run.sel === 0 && !!box.querySelector(".ra-fb") && /Correcto|Incorrecto/.test(RAFlow.last);
            const k2 = RAFlow.key(ev("Enter"));
            return k1 && resp && k2 && S.run.i === 1 && S.run.sel === null;
          } finally { if (shOpen) sh.classList.add("open"); box.remove(); S.run = null; }
        });
        await t("59. «Estudiar ahora» y meta del día: racha y conteo diario", () => {
          lsSet(KS("diario"), { [addDays(hoy(), -2)]: 3, [addDays(hoy(), -1)]: 5 });
          const r1 = rachaStudy(); sumarHoy(); sumarHoy();
          renderInicio(); const btn = $("btn-estudiar");
          return r1 === 2 && rachaStudy() === 3 && hechasHoy() === 2 && !!btn && /Estudiar ahora/.test(btn.textContent) && typeof estudiarAhora === "function";
        });
        await t("60. Audio offline: textoAudioResumen arma bloques ordenados con banderas rojas y perlas", () => {
          const slug = temasCargados()[0], tm = S.temas[slug];
          const bl = textoAudioResumen(tm);
          return Array.isArray(bl) && bl.length >= 3 && bl[0].texto.indexOf(tm.titulo) >= 0 && !/[<>]/.test(bl.map((b) => b.texto).join(" "));
        });
        await t("61. Audio offline: controles #study-audio-bar montados y setAudioRate(1.25) guarda sin error", () => {
          const prevTema = S.tema, prevModo = S.modo, prevTab = S.tab, prevRate = leerAudioRate();
          try {
            abrirTema(temasCargados()[0], "resumen");
            setAudioRate(1.25);
            const okUi = !!$("study-audio-bar") && !!$("btn-audio-play") && !!$("btn-audio-stop") && $("audio-rate").value === "1.25" && leerAudioRate() === 1.25;
            detenerAudio();
            return okUi && !AUDIO.activo;
          } finally {
            detenerAudio();
            setAudioRate(prevRate);
            S.tema = prevTema; S.modo = prevModo;
            if (prevTab) go(prevTab);
          }
        });
        await t("62. Deep-link parseDeepLinkHash acepta #mod=&tema= y rechaza __proto__ o constructor", () => {
          const a = parseDeepLinkHash("#mod=mi&tema=tromboembolia-pulmonar-aguda");
          const b = parseDeepLinkHash("#mod=constructor&tema=__proto__");
          const c = parseDeepLinkHash("#tema=javascript:al" + "ert(1)");
          return a.mod === "mi" && a.tema === "tromboembolia-pulmonar-aguda" && b.mod === null && b.tema === null && c.tema === null;
        });
        await t("63. Deep-link multi-especialidad: #mod=mi&tema=cetoacidosis-diabetica abre MI y su resumen", async () => {
          const prevModId = S.mod ? S.mod.id : "tyo", prevTab = S.tab, prevTema = S.tema, prevModo = S.modo, prevHash = location.hash;
          try {
            try { history.replaceState(null, "", "#mod=mi&tema=cetoacidosis-diabetica"); } catch (_) { location.hash = "#mod=mi&tema=cetoacidosis-diabetica"; }
            await deepLink();
            return S.mod && S.mod.id === "mi" && S.tema === "cetoacidosis-diabetica" && S.tab === "tema" && !!$("btn-audio-play");
          } finally {
            detenerAudio();
            try { history.replaceState(null, "", prevHash || "#"); } catch (_) {}
            lsSet(KS("modulo"), prevModId);
            if (!S.mod || S.mod.id !== prevModId) { await cargar(); $("mod-chip").textContent = S.mod.corto; renderInicio(); updateDue(); }
            S.tema = prevTema; S.modo = prevModo;
            if (prevTab) go(prevTab);
          }
        });
        await t("64. Catálogo: los 15 módulos live tienen enlace relativo seguro (../<id>/)", () => {
          const mods = (S.mods && S.mods.modulos) || [];
          return mods.length === 15 && mods.every((m) => m.estado === "live" && m.app === "../" + m.id + "/" && hrefSeguro(m.app));
        });
        await t("65. v1.8 Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["study"] === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('await t("01. Configuración: prefijo ra_v1_study_') >= 0));
        await t("66. v1.20 Chips rápidos en Biblioteca y persistencia de velocidad ra_v1_study_video_rate", () => {
          const prev = leerVideoRate();
          try {
            setVideoRate(1.5);
            const bar = $("chips-rapidos");
            return !!bar && bar.querySelectorAll("[data-chip-filtro]").length >= 4 && leerVideoRate() === 1.5 && Number(lsGet(KS("video_rate"), 0)) === 1.5;
          } finally { setVideoRate(prev); }
        });
        await t("67. v1.25 Medicina Interna R1: 35 lecciones educativas B1–B7 con voz neuronal en galeria/mi.json", async () => {
          const bloques = await fetch("./galeria/mi.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(0, 7).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R1" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("68. v1.26 Medicina Interna R2: 35 lecciones educativas B1–B7 con voz neuronal en galeria/mi.json", async () => {
          const bloques = await fetch("./galeria/mi.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(7, 14).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R2" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("69. v1.27 Medicina Interna R3: 35 lecciones educativas B1–B7 con voz neuronal en galeria/mi.json", async () => {
          const bloques = await fetch("./galeria/mi.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(14, 21).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R3" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("70. v1.28 Medicina Interna R4: 35 lecciones educativas B1–B7 con voz neuronal en galeria/mi.json", async () => {
          const bloques = await fetch("./galeria/mi.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(21, 28).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R4" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("71. v1.29 Cirugía General R1: 35 lecciones educativas B1–B7 con voz neuronal en galeria/cx.json", async () => {
          const bloques = await fetch("./galeria/cx.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(0, 7).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R1" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("72. v1.30 Cirugía General R2: 35 lecciones educativas B1–B7 con voz neuronal en galeria/cx.json", async () => {
          const bloques = await fetch("./galeria/cx.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(7, 14).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R2" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("73. v1.31 Cirugía General R3: 35 lecciones educativas B1–B7 con voz neuronal en galeria/cx.json", async () => {
          const bloques = await fetch("./galeria/cx.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(14, 21).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R3" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("74. v1.32 Cirugía General R4: 35 lecciones educativas B1–B7 con voz neuronal en galeria/cx.json", async () => {
          const bloques = await fetch("./galeria/cx.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(21, 28).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R4" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("75. v1.33 Ginecología y Obstetricia R1: 35 lecciones educativas B1–B7 con voz neuronal en galeria/gyo.json", async () => {
          const bloques = await fetch("./galeria/gyo.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(0, 7).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R1" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("76. v1.34 Ginecología y Obstetricia R2: 35 lecciones educativas B1–B7 con voz neuronal en galeria/gyo.json", async () => {
          const bloques = await fetch("./galeria/gyo.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(7, 14).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R2" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("77. v1.35 Ginecología y Obstetricia R3: 35 lecciones educativas B1–B7 con voz neuronal en galeria/gyo.json", async () => {
          const bloques = await fetch("./galeria/gyo.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(14, 21).map((b) => b.lote).filter(Boolean);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          return lotes.length === 7 && temas.length === 35 && new Set(temas.map((x) => x.slug)).size === 35 && temas.every((x) => x.anio === "R3" && x.estado === "educativo" && x.video && x.video.narracion === "neuronal");
        });
        await t("78. v1.36 Las lecciones se guardan por partes: cada una tiene su huella y la app dice cuánto lleva", async () => {
          const sw = await fetch("./sw.js", { cache: "no-store" }).then((r) => r.text());
          const rutas = (sw.match(/const CORE_ASSETS = \[([^\]]*)\]/) || ["", ""])[1].match(/"[^"]+"/g).map((x) => x.slice(1, -1));
          const texto = rutas.filter((x) => x.startsWith("./galeria/") && !/^\.\/galeria\/[a-z]+\.json$/.test(x) && !/\.(png|jpg)$/.test(x));
          const huellas = (sw.match(/const HUELLAS_TEXTO = "([0-9a-f]*)"/) || ["", ""])[1];
          const antes = document.documentElement.dataset.sinInternet, p = $("sin-internet"), previo = [p.hidden, p.textContent];
          pintarSinInternet({ guardadas: 3, total: 10, listo: false }); const a = p.textContent;
          pintarSinInternet({ guardadas: 10, total: 10, listo: true }); const b = p.textContent;
          p.hidden = previo[0]; p.textContent = previo[1];
          if (antes === undefined) delete document.documentElement.dataset.sinInternet; else document.documentElement.dataset.sinInternet = antes;
          return texto.length > 1000 && huellas.length === texto.length * 12 && /3 de 10/.test(a) && /sin internet/.test(b);
        });
        await t("79. v1.37 Videoclases de TyO R1 y R2 en edición nueva: 70 clases de 10 minutos o más, con capítulos y portada propia", async () => {
          const bloques = await fetch("./galeria/tyo.json", { cache: "no-store" }).then((r) => r.json());
          const lotes = bloques.slice(0, 14).map((b) => b.lote || "tyo-" + b.anio.toLowerCase() + "-b" + b.bloque);
          const temas = (await Promise.all(lotes.map((l) => fetch("./galeria/" + l + ".json", { cache: "no-store" }).then((r) => r.json())))).flat();
          const una = temas[0], portada = una.slug + "-portada.jpg";
          return temas.length === 70 && temas.every((x) => x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 6 && x.video.capitulos[0].inicio === 0) &&
            materialVisual(una).includes(portada) && !materialVisual({ ...una, video: { ...una.video, version: 3 } }).includes(portada);
        });
        await t("80. v1.38 Los videos se entregan por tramos: arrancan en iPhone y dejan saltar de capítulo mientras bajan", async () => {
          const sw = await fetch("./sw.js", { cache: "no-store" }).then((r) => r.text());
          return /async function videoPorPartes\(/.test(sw) && /return videoPorPartes\(descarga, /.test(sw) && sw.includes('"Content-Range": "bytes " + desde') &&
            !/waitUntil\(cachearVideoVerificado/.test(sw);
        });
        await t("81. v1.39 En la primera visita, tocar un capítulo antes de reproducir también salta", async () => {
          const caja = document.createElement("details"); caja.open = true;
          caja.innerHTML = '<summary></summary><video></video><button type="button" data-cap-t="90"></button>';
          const v = caja.querySelector("video"); let cargas = 0, listo = 0;
          Object.defineProperties(v, { readyState: { get: () => listo }, seekable: { get: () => ({ length: 1, end: () => 0 }) }, isConnected: { get: () => true } });
          v.load = () => { cargas++; }; v.play = async () => {}; v.scrollIntoView = () => {};
          activarClase({ slug: "prueba-capitulo", video: { version: 4 } }, v);
          caja.querySelector("button").click();
          listo = 1; v.dispatchEvent(new Event("loadedmetadata"));
          await new Promise((f) => setTimeout(f, 60));
          return cargas === (navigator.serviceWorker?.controller ? 1 : 0);
        });
        await t("82. v1.40 TyO R3 bloque 1, pelvis y acetábulo, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b1.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("83. v1.41 TyO R3 bloque 2, prótesis primaria de cadera y rodilla, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("84. v1.42 TyO R3 bloque 3, cirugía de columna, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b3.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("85. v1.43 TyO R3 bloque 4, oncología ortopédica, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("86. v1.44 TyO R3 bloque 5, mano, nervio y microcirugía, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b5.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("87. v1.45 TyO R3 bloque 6, artroscopia avanzada, pie y tobillo, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b6.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("88. v1.46 TyO R3 bloque 7, rehabilitación, ERAS, investigación, seguridad y bioética, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r3-b7.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("89. v1.47 TyO R4 bloque 1, revisión de prótesis de cadera y rodilla, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b1.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("90. v1.48 TyO R4 bloque 2, reconstrucción: deformidades, Ilizarov, Masquelet, secuelas congénitas y Charcot, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("91. v1.49 TyO R4 bloque 3, columna y pelvis complejas, y cuidados paliativos, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b3.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("92. v1.50 TyO R4 bloque 4, subespecialidades, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("93. v1.51 TyO R4 bloque 5, tecnología, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b5.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("94. v1.52 TyO R4 bloque 6, gestión, calidad y marco legal, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b6.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("95. v1.53 TyO R4 bloque 7, investigación, docencia, liderazgo y certificación, en edición nueva: 5 clases que se siguen una a otra", async () => {
          const temas = await fetch("./galeria/tyo-r4-b7.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("96. v1.54 TyO R1 bloque 1, las bases, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b1.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("97. v1.55 TyO R1 bloque 2, exploración, radiología, imagen y valoración preoperatoria, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("98. v1.56 TyO R1 bloque 3, principios AO, implantes, fijador, yesos y tracción, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b3.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("99. v1.57 TyO R1 bloque 4, politrauma, expuestas, compartimental, luxaciones y embolia, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("100. v1.58 TyO R1 bloque 5, clavícula, húmero, codo y antebrazo, radio distal, y mano y muñeca, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b5.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("101. v1.59 TyO R1 bloque 6, cadera del adulto mayor, fémur y rótula, tibia y peroné, tobillo, y pie, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b6.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("102. v1.60 TyO R1 bloque 7, artritis séptica, tejidos blandos y mano, procedimientos, asepsia y torniquete, y bioética, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r1-b7.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("103. v1.61 TyO R2 bloque 1, trauma complejo de miembro superior, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b1.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("104. v1.62 TyO R2 bloque 2, trauma complejo de miembro inferior, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b2.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("105. v1.63 TyO R2 bloque 3, ortopedia pediátrica I, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b3.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("106. v1.64 TyO R2 bloque 4, Ortopedia Pediátrica II, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b4.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("107. v1.65 TyO R2 bloque 5, Complicaciones del trauma, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b5.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("108. v1.66 TyO R2 bloque 6, deporte: artroscopía, menisco y cruzado, rótula, hombro, tendones y músculo, en segunda pasada: 5 clases completas", async () => {
          const temas = await fetch("./galeria/tyo-r2-b6.json", { cache: "no-store" }).then((r) => r.json());
          return temas.length === 5 && temas.every((x, i) => x.numero === i + 1 && x.video.version === 4 && x.video.segundos >= 600 && x.video.capitulos.length >= 7) &&
            (await Promise.all(temas.map((x) => fetch("./galeria/" + x.slug + "-portada.jpg", { method: "HEAD" })))).every((r) => r.ok);
        });
        await t("38. Contador de pruebas igual en botón, título y configuración", () => { const b = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1]; const h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/) || [])[1]; return Number(b) === STUDY_CFG.tests && Number(h) === STUDY_CFG.tests && out.length + 1 === STUDY_CFG.tests; });
      } finally {
        detenerAudio();
        store = realStore; S.run = realRun;
        runSelfTest.busy = false; $("btn-run-selftest").disabled = false;
      }
      const despues = JSON.stringify(bkCollect(window.localStorage));
      out.push({ name: "Integridad: el avance real no cambió", pass: antes === despues, det: "" });
      const okN = out.filter((x) => x.pass).length, total = out.length - 1, okReal = okN - (out[out.length - 1].pass ? 1 : 0);
      const integro = out[out.length - 1].pass;
      const sum = $("selftest-summary");
      sum.classList.remove("hidden", "ok", "danger");
      sum.classList.add(okReal === total && integro ? "ok" : "danger");
      sum.textContent = (okReal === total && integro ? "✅ " : "❌ ") + okReal + "/" + total + " pruebas" + (integro ? "" : " · el avance real cambió");
      $("selftest-output").innerHTML = out.map((x) => '<div class="test-row' + (x.pass ? "" : " fail") + '">' + (x.pass ? "✓ " : "✗ ") + esc(x.name) + (x.det ? " · " + esc(x.det) : "") + "</div>").join("");
      return out;
    };
  }
};
