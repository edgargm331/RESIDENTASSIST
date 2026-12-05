          ["SCORTEN: 0 puntos = 3.2 %; 2 = 12.1 %; 3 = 35.3 %; 7 = > 90 %", () => {
            const a = computeScorten({ edad: 30, cancer: false, fc: 80, desp: 5, nit: 10, unidad: "bun", glu: 100, hco3: 24 });
            const b = computeScorten({ edad: 45, cancer: true, fc: 100, desp: 5, nit: 10, unidad: "bun", glu: 100, hco3: 24 });
            const c = computeScorten({ edad: 70, cancer: true, fc: 130, desp: 40, nit: 40, unidad: "bun", glu: 300, hco3: 15 });
            return a.puntos === 0 && a.mortalidad === "3.2 %" && b.puntos === 2 && b.mortalidad === "12.1 %" && computeScorten({ edad: 45, cancer: true, fc: 130, desp: 5, nit: 10, glu: 100, hco3: 24 }).mortalidad === "35.3 %" && c.puntos === 7 && c.mortalidad === "> 90 %";
          }],
          ["SCORTEN: BUN 29 mg/dL suma 1 punto y urea 60 mg/dL suma 0 (urea = BUN × 2.14)", () =>
            computeScorten({ nit: 29, unidad: "bun" }).puntos === 1 && computeScorten({ nit: 28, unidad: "bun" }).puntos === 0 && computeScorten({ nit: 60, unidad: "urea" }).puntos === 0 && computeScorten({ nit: 61, unidad: "urea" }).puntos === 1 && Math.abs(ureaDeBun(28) - 59.92) < 0.01],
          ["SCORTEN: mortalidad por puntos 4 = 58.3 % y faltan datos se avisan", () => scortenMortalidad(4) === "58.3 %" && scortenMortalidad(5) === "> 90 %" && computeScorten({}).faltan.length === 6],
          ["SJS/NET: < 10 % SJS, 10–30 % superposición, > 30 % NET", () => clasificaSjsNet(9) === "SJS" && clasificaSjsNet(20) === "SJS/NET (superposición)" && clasificaSjsNet(35) === "NET" && clasificaSjsNet(NaN) === null],
          ["SJS/NET urgencia: > 10 % de SCT o SCORTEN ≥ 2 = UCI/quemados; sin dosis de inmunomoduladores", () =>
            computeSjsUrg({ pct: 15 }).nivel === "danger" && computeSjsUrg({ scorten: 2 }).nivel === "danger" && computeSjsUrg({ pct: 5, nikolsky: true }).nivel === "warn" && computeSjsUrg({}).nivel === "ok" && /POR PRECISAR/.test(computeSjsUrg({ pct: 15 }).msg)],
          ["RegiSCAR: mínimo −4, máximo 9 y cortes (< 2, 2–3, 4–5, > 5)", () => {
            const min = computeRegiscar({ fiebre: false, ganglios: false, eos: 0, atipicos: false, ext: false, rash: "no", bx: "no", organos: 0, res15: false, excl3: false });
            const max = computeRegiscar({ fiebre: true, ganglios: true, eos: 2000, atipicos: true, ext: true, rash: "si", bx: "si", organos: 3, res15: true, excl3: true });
            return min.puntos === -4 && min.categoria === "No es caso" && max.puntos === 9 && max.categoria === "Caso definitivo" &&
              computeRegiscar({ fiebre: true, ganglios: true, eos: 800, res15: true, rash: "desc", bx: "desc" }).puntos === 2 && computeRegiscar({ fiebre: true, ganglios: true, eos: 1600, res15: true, rash: "desc", bx: "desc" }).categoria === "Caso posible";
          }],
          ["% de SCT: palma ≈ 1 % y regla de los 9 (tronco anterior 18 %, dos brazos al 50 % = 9 %)", () => sctPalmas(5) === 5 && sctPalmas(NaN) === null && sctNueves({ tronco_ant: 100 }) === 18 && sctNueves({ brazo_der: 50, brazo_izq: 50 }) === 9 && sctNueves({ cabeza: 100, brazo_der: 100, brazo_izq: 100, tronco_ant: 100, tronco_post: 100, pierna_der: 100, pierna_izq: 100, genitales: 100 }) === 100],
          ["PASI: 0 sin lesiones, 72 el máximo, caso intermedio 3.0 y regla de los 10", () => {
            const z = { e: 0, i: 0, d: 0, a: 0 }, m = { e: 4, i: 4, d: 4, a: 6 };
            return computePasi({ h: z, a: z, t: z, l: z }).puntos === 0 && computePasi({ h: m, a: m, t: m, l: m }).puntos === 72 &&
              computePasi({ h: { e: 2, i: 2, d: 2, a: 2 }, a: { e: 1, i: 1, d: 1, a: 3 }, t: z, l: z }).puntos === 3 && computePasi({ h: m, a: z, t: z, l: z }).grado.indexOf("leve") === 0 && computePasi({ h: m, a: m, t: z, l: z }).grado.indexOf("moderada") === 0;
          }],
          ["SCORAD = A/5 + 7B/2 + C (máx. 103) y oSCORAD sin C", () => {
            const mx = computeScorad(100, [3, 3, 3, 3, 3, 3], 10, 10), md = computeScorad(50, [1, 1, 1, 1, 1, 1], 5, 5);
            return mx.score === 103 && mx.oscorad === 83 && md.score === 41 && md.grado === "moderada" && computeScorad(10, [1, 0, 0, 0, 0, 0], 0, 0).grado === "leve" && computeScorad(100, [3, 3, 3, 3, 3, 3], 0, 0).gradoO === "grave";
          }],
          ["EASI: máx. 72; el peso de la cabeza del niño (0.2) duplica al del adulto (0.1)", () => {
            const h = { h: { s: [3, 3, 3, 3], a: 6 } }, m = { s: [3, 3, 3, 3], a: 6 };
            return computeEasi({ h: m, u: m, t: m, l: m }, "adulto").puntos === 72 && computeEasi(h, "adulto").puntos === 7.2 && computeEasi(h, "nino").puntos === 14.4 && computeEasi(h, "adulto").banda === "moderada" && computeEasi(h, "nino").banda === "moderada";
          }],
          ["ABCDE: sin criterios no refiere; con E, patito feo o cualquier criterio refiere (no diagnostica)", () =>
            computeAbcde({}).refer === false && computeAbcde({ e: true }).refer === true && computeAbcde({ feo: true }).refer === true && computeAbcde({ a: true, b: true }).nivel === "danger" && computeAbcde({ a: true }).nivel === "warn"],
          ["FTU: 1 FTU = 0.5 g; adulto cuerpo completo ≈ 40 FTU = 20 g", () => {
            const t = ftuTotal(30, ["cabeza_cuello", "brazo", "brazo", "pierna", "pierna", "tronco_ant", "tronco_post"]);
            return Math.abs(t - 40.5) < 1e-9 && Math.round(ftuGramos(t)) === 20 && ftuGramos(2) === 1;
          }],
          ["FTU pediátrica: 3–5 años cuerpo completo = 18 FTU (9 g); menor de 3 meses no calcula", () => {
            const t = ftuTotal(4, ["cabeza_cuello", "brazo", "brazo", "pierna", "pierna", "tronco_ant", "tronco_post"]);
            return t === 18 && ftuGramos(t) === 9 && ftuTotal(0.1, ["tronco_ant"]) === null && ftuTotal(1, ["cabeza_cuello"]) === 1.5;
          }],
          ["Corticoide: cara y pliegues solo baja; muy potente en la cara bloquea (receta con ⛔)", () => {
            const w = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, nota: "", g: 2 }], { edad: 30, ctZona: "cara_pliegues" });
            const p = buildProtocolData("ctop", { edad: 30, peso: 70, ct: { zona: "cara_pliegues", sev: "grave", regs: ["cabeza_cuello"] } });
            return ctMaxPot("cara_pliegues", 30) === 1 && w.some((x) => x.indexOf("⛔ POTENCIA") === 0) && p.items.length === 1 && p.items[0].key === "hidrocortisona_topica";
          }],
          ["Corticoide: sin muy alta potencia en menores de 12 años", () => ctMaxPot("palmas_plantas", 11) === 3 && ctMaxPot("palmas_plantas", 12) === 4 && ctDecide("palmas_plantas", "grave", 8).pot === 3 && ctDecide("palmas_plantas", "grave", 30).pot === 4 && validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, g: 2 }], { edad: 8, ctZona: "tronco_ext" }).some((x) => x.indexOf("POTENCIA") !== -1)],
          ["Clobetasol: más de 50 g/semana o de 2 semanas avisa; dentro del tope no", () => {
            const mal = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, g: 20 }], { edad: 30, ctZona: "tronco_ext" });
            const dias = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 15, g: 3 }], { edad: 30, ctZona: "tronco_ext" });
            const bien = validateReceta([{ key: "clobetasol", cant: 1, freq: 24, dias: 7, g: 5 }], { edad: 30, ctZona: "tronco_ext" });
            return ctSemanaG(20, 1) === 140 && !ctClobetasolOk(20, 1, 7).ok && ctClobetasolOk(5, 1, 14).ok && !ctClobetasolOk(5, 1, 15).ok && mal.some((x) => x.indexOf("50 g/semana") !== -1) && dias.some((x) => x.indexOf("DURACIÓN") !== -1) && bien.filter((x) => x.indexOf("⛔") === 0).length === 0;
          }],
          ["Escabiosis: permetrina en menores de 2 meses bloquea; ivermectina < 15 kg, sin peso o embarazo bloquea", () => {
            const a = buildProtocolData("esc", { edad: 0.1, peso: 4, escMetodo: "permetrina" });
            const b = buildProtocolData("esc", { edad: 5, peso: 14, escMetodo: "ivermectina" });
            const c = buildProtocolData("esc", { edad: 30, peso: 60, embarazo: true, escMetodo: "ivermectina" });
            const d = buildProtocolData("esc", { edad: 30, escMetodo: "ivermectina" });
            return a.blocked === true && b.blocked === true && c.blocked === true && d.blocked === true && validateReceta([{ key: "permetrina", cant: 1, freq: 168, dias: 8 }], { edad: 0.1 }).some((x) => x.indexOf("EDAD") !== -1) && validateReceta([{ key: "ivermectina", cant: 1, freq: 168, dias: 8 }], { peso: 12 }).some((x) => x.indexOf("PESO") !== -1);
          }],
          ["Ivermectina 200 mcg/kg en tabletas de 6 mg: 15–24 kg = 3 mg, 25–35 = 6, 36–50 = 9, 51–65 = 12, 66–79 = 15, ≥ 80 por kg", () =>
            ivermectinaTabs(15).mg === 3 && ivermectinaTabs(24).mg === 3 && ivermectinaTabs(25).mg === 6 && ivermectinaTabs(35).mg === 6 && ivermectinaTabs(36).mg === 9 && ivermectinaTabs(50).mg === 9 && ivermectinaTabs(51).mg === 12 && ivermectinaTabs(65).mg === 12 && ivermectinaTabs(66).mg === 15 && ivermectinaTabs(79).mg === 15 && ivermectinaTabs(80).mg === 15 && ivermectinaTabs(100).mg === 21 && ivermectinaTabs(14) === null && ivermectinaTabs(70).tabs === 2.5],
          ["Escabiosis: permetrina se repite a los 7 días y la ivermectina se receta con la misma regla (2 tomas)", () => {
            const p = buildProtocolData("esc", { edad: 30, peso: 70, escMetodo: "permetrina" }), v = buildProtocolData("esc", { edad: 30, peso: 70, escMetodo: "ivermectina" });
            return p.items[0].key === "permetrina" && formatRxItem(p.items[0]).line.indexOf("a los 7 días") !== -1 && v.items[0].key === "ivermectina" && v.items[0].cant === 2.5 && formatRxItem(v.items[0]).total === "Surtir: 5 tabletas." && validateReceta(v.items, { peso: 70, edad: 30 }).filter((x) => x.indexOf("⛔") === 0).length === 0;
          }],
          ["Valaciclovir en zóster: 1 g c/8 h; TFG 40 → 1 g c/12 h; riesgo o niño sin receta automática", () => {
            const a = buildProtocolData("zos", { edad: 50, peso: 70, tfg: 90, zos72: true }), b = buildProtocolData("zos", { edad: 50, peso: 70, tfg: 40, zos72: true });
            return a.items[0].key === "valaciclovir" && a.items[0].cant === 2 && a.items[0].freq === 8 && a.items[0].dias === 7 && b.items[0].cant === 2 && b.items[0].freq === 12 &&
              valaciclovirZoster(20).freq === 24 && valaciclovirZoster(5).cant === 1 && buildProtocolData("zos", { edad: 50, zosRiesgo: true }).blocked === true && buildProtocolData("zos", { edad: 8, peso: 25 }).blocked === true;
          }],
          ["Doxiciclina: menor de 8 años o embarazo bloquea; más de 12 semanas avisa; isotretinoína solo referencia", () => {
            const m = buildProtocolData("acne", { edad: 25, peso: 60, acneSev: "moderado" }), n = buildProtocolData("acne", { edad: 25, peso: 60, acneSev: "moderado", embarazo: true });
            return m.items.some((i) => i.key === "doxiciclina" && i.cant === 1 && i.freq === 24 && i.dias === 84) && !n.items.some((i) => i.key === "doxiciclina" || i.key === "tretinoina_topica") &&
              validateReceta([{ key: "doxiciclina", cant: 1, freq: 24, dias: 7 }], { edad: 6 }).some((x) => x.indexOf("EDAD") !== -1) && validateReceta([{ key: "doxiciclina", cant: 1, freq: 24, dias: 7 }], { embarazo: true }).some((x) => x.indexOf("EMBARAZO") !== -1) &&
              validateReceta([{ key: "doxiciclina", cant: 1, freq: 24, dias: 90 }], {}).some((x) => x.indexOf("DURACIÓN") !== -1) && buildProtocolData("acne", { edad: 20, peso: 60, acneSev: "grave" }).blocked === true;
          }],
          ["Celulitis igual a MG: cefalexina 500 mg c/6 h × 5 días; purulenta TMP-SMX 160/800 c/12 h; alergia clindamicina", () => {
            const a = buildProtocolData("cel", { edad: 40, peso: 70, tfg: 90 }), b = buildProtocolData("cel", { edad: 40, peso: 70, tfg: 90, celPur: true }), c = buildProtocolData("cel", { edad: 40, peso: 70, alergiaBL: true });
            return a.items[0].key === "cefalexina" && a.items[0].freq === 6 && a.items[0].dias === 5 && b.items[0].key === "tmpsmx" && b.items[0].freq === 12 && c.items[0].key === "clindamicina" && c.items[0].freq === 8 && c.items.every((i) => !DERMA_DRUGS[i.key].bl);
          }],
          ["Celulitis pediátrica: cefalexina 50 mg/kg/día c/8 h × 5 días (20 kg = 6.5 mL; mL hacia abajo a 0.5; tope 500 mg por toma)", () => {
            const i = buildProtocolData("cel", { edad: 6, peso: 20, tfg: 90 }).items[0], t = cefalexinaPed(80), u = cefalexinaPed(10);
            return i.key === "cefalexina_ped" && i.cant === 6.5 && i.freq === 8 && i.dias === 5 && cefalexinaPed(20).ml === 6.5 && cefalexinaPed(20).mg === 325 && t.mg === 500 && t.ml === 10 && u.ml === 3 && buildProtocolData("cel", { edad: 6 }).blocked === true;
          }],
          ["Impétigo: mupirocina c/12 h × 5 días; extenso usa el esquema oral por 7 días", () => {
            const a = buildProtocolData("imp", { edad: 6, peso: 20 }), b = buildProtocolData("imp", { edad: 30, peso: 70, impExt: true });
            return a.items[0].key === "mupirocina" && a.items[0].freq === 12 && a.items[0].dias === 5 && b.items[0].key === "cefalexina" && b.items[0].dias === 7;
          }],
          ["Urticaria: cetirizina estándar 10 mg c/24 h sin esteroide; niño 0.25 mg/kg; anafilaxia o bradicinina bloquean", () => {
            const a = buildProtocolData("urt", { edad: 30, peso: 70 }), n = buildProtocolData("urt", { edad: 4, peso: 16 });
            return a.items.length === 1 && a.items[0].key === "cetirizina" && a.items[0].cant === 1 && a.items[0].freq === 24 && !a.items.some((i) => i.key === "prednisona") && n.items[0].key === "cetirizina_ped" && n.items[0].cant === 4 && cetirizinaPed(60).mg === 10 &&
              buildProtocolData("urt", { edad: 30, urtAna: true }).blocked === true && buildProtocolData("urt", { edad: 30, urtAngio: true }).blocked === true && buildProtocolData("urt", { edad: 0.3, peso: 7 }).blocked === true;
          }],
          ["Urticaria/anafilaxia: adrenalina 0.01 mg/kg (máx. 0.3 mg < 12 años, 0.5 mg ≥ 12 años; WAO 2020); bradicinina solo con angioedema sin ronchas", () =>
            epinefrinaDosis(20).mg === 0.2 && epinefrinaDosis(70).mg === 0.5 && epinefrinaDosis(49).mg === 0.49 && epinefrinaDosis(70).minMg === 0.3 &&
            epinefrinaDosis(40, 8).mg === 0.3 && epinefrinaDosis(70, 8).mg === 0.3 && epinefrinaDosis(40, 14).mg === 0.4 && epinefrinaDosis(70, 30).mg === 0.5 && epinefrinaDosis(29).tope === 0.3 && epinefrinaDosis(35).tope === 0.5 && /pendiente de confirmar por el médico; Urg usa 0\.5/.test(URT_ADR_NOTA) &&
            computeUrt({ ronchas: true, resp: true }).tipo === "anafilaxia" && computeUrt({ angio: true, hipot: true }).tipo === "anafilaxia" && computeUrt({ angio: true }).tipo === "bradicinina" && computeUrt({ angio: true, ieca: true }).tipo === "bradicinina" &&
            computeUrt({ ronchas: true, ieca: true }).tipo === "urticaria" && computeUrt({ ronchas: true, angio: true, ieca: true }).tipo === "urticaria" && computeUrt({ ieca: true }).tipo === "nada" && computeUrt({ ronchas: true }).tipo === "urticaria"],
          ["Glucagón en betabloqueo: adulto 1–5 mg IV; niño 20–30 mcg/kg IV, máx. 1 mg (WAO 2020)", () => {
            const n = glucagonDosis(20, 5), g = glucagonDosis(60, 10);
            return glucagonDosis(70, 30).ped === false && glucagonDosis(70, 30).txt.indexOf("1–5 mg IV") === 0 && n.ped === true && n.lo === 400 && n.hi === 600 && g.lo === 1000 && g.hi === 1000 && glucagonDosis(NaN, 5).txt.indexOf("captura el peso") !== -1;
          }],
          ["Cetirizina con TFG baja: 30–49 → 5 mg c/24 h; 10–29 → 5 mg c/48 h; < 10 sin receta (ficha técnica UE)", () => {
            const a = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 40 }), b = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 20 }), c = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 8 }), n = buildProtocolData("urt", { edad: 40, peso: 70, tfg: 90 });
            return a.items[0].cant === 0.5 && a.items[0].freq === 24 && b.items[0].cant === 0.5 && b.items[0].freq === 48 && c.blocked === true && n.items[0].cant === 1 && n.items[0].freq === 24 &&
              cetirizinaAdulto(30).freq === 24 && cetirizinaAdulto(29).freq === 48 && cetirizinaAdulto(9).bloquea === true && buildProtocolData("urt", { edad: 6, peso: 20, tfg: 40 }).blocked === true &&
              validateReceta([{ key: "cetirizina", cant: 1, freq: 24, dias: 7 }], { tfg: 8 }).some((x) => x.indexOf("RENAL") !== -1);
          }],
          ["Corticoide por gravedad (IMSS-706-14, NICE CG57): leve baja, moderada media (sin fármaco puro: se propone baja), grave alta; < 12 años moderada baja; < 1 año tope baja", () => {
            const l = ctDecide("tronco_ext", "leve", 30), m = ctDecide("tronco_ext", "moderada", 30), g = ctDecide("tronco_ext", "grave", 30), mp = ctDecide("tronco_ext", "moderada", 8), b = ctDecide("tronco_ext", "grave", 0.5);
            return l.pot === 1 && g.pot === 3 && m.want === 2 && m.pot === 1 && m.notas.some((x) => x.indexOf("potencia media: POR PRECISAR (decisión del médico)") !== -1) && mp.pot === 1 && mp.notas.length >= 1 &&
              b.pot === 1 && b.notas.some((x) => x.indexOf("NICE CG57") !== -1) && ctDecide("palmas_plantas", "grave", 30).pot === 4 && ctDecide("palmas_plantas", "grave", 8).pot === 3 && ctMaxPot("tronco_ext", 0.5) === 1 &&
              ftuTotal(0.5, ["cabeza_cuello"]) === 1 && ftuTotal(0.9, ["tronco_ant"]) === 1 && ftuNota(11.5) !== "" && ftuNota(8) === "" && ftuNota(30) === "";
          }],
          ["Corticoide a surtir: tubos = ceil(g totales / g del tubo); sin gramos en el catálogo, 1 tubo y POR PRECISAR", () => {
            const it = { key: "betametasona_topica", cant: 1, freq: 24, dias: 7, g: 6 }, d = DERMA_DRUGS.betametasona_topica;
            const sin = formatRxItem(it);
            let con;
            try { d.gTubo = 15; con = formatRxItem(it); } finally { delete d.gTubo; }
            return ctTubos(42, 15).n === 3 && ctTubos(30, 15).n === 2 && ctTubos(42, null).n === 1 && ctTubos(42, null).conocido === false && sin.n === 1 && /42 g en total; tubos según presentación: POR PRECISAR/.test(sin.total) && con.n === 3 && /Surtir: 3 tubos de 15 g/.test(con.total) && d.gTubo === undefined;
          }],
          ["Fuentes: marco nacional con clave de GPC mexicana, celulitis POR PRECISAR y sin enlaces cenetec", () => {
            const f = (k) => DERMA_TOPICS[k].fuente;
            return f("da").indexOf("IMSS-706-14") !== -1 && f("da").indexOf("IMSS-033-08") !== -1 && f("esc").indexOf("IMSS-543-12") !== -1 && f("tin").indexOf("IMSS-086-08") !== -1 && f("sjs").indexOf("IMSS-398-10") !== -1 && f("scorten").indexOf("IMSS-398-10") !== -1 &&
              f("abcde").indexOf("IMSS-099-08") !== -1 && f("pasi").indexOf("IMSS-696-13") !== -1 && f("acne").indexOf("SS-224-09") !== -1 && f("zos").indexOf("GPC-SS-217-21") !== -1 && f("zosrx").indexOf("GPC-SS-217-21") !== -1 &&
              f("urt").indexOf("ISSSTE-661-13") !== -1 && f("urt").indexOf("Rev Alerg Mex 2014") !== -1 && f("ctop").indexOf("IMSS-706-14") !== -1 && /celulitis: POR PRECISAR/.test(f("cel")) && f("abcde").indexOf("Abbasi, JAMA 2004") !== -1 && f("zosrx").indexOf("POR PRECISAR confirmar") === -1 &&
              Object.keys(DERMA_TOPICS).every((k) => f(k).toLowerCase().indexOf("cenetec") === -1);
          }],
          ["Fascitis necrosante: una bandera roja = cirugía urgente; zóster oftálmico, diseminado o inmunocomprometido; eritrodermia ≥ 90 %", () =>
            computeFasc({ dolor: true }).nivel === "danger" && computeFasc({}).nivel === "ok" && computeZos({ oftalmico: true }).nivel === "danger" && computeZos({ diseminado: true }).etiqueta === "Hospitalizar" && computeZos({}).nivel === "ok" && computeErit(95).nivel === "danger" && computeErit(60).nivel === "warn"],
          ["DRESS: exantema con eosinofilia y órgano afectado = hospitalaria; sin dosis de esteroide (POR PRECISAR)", () =>
            computeDress({ exantema: true, eos: true, higado: true }).nivel === "danger" && computeDress({ exantema: true, fiebre: true }).nivel === "warn" && computeDress({}).nivel === "ok" && /POR PRECISAR/.test(computeDress({ exantema: true, eos: true, higado: true }).msg)],
          ["Tiña de la cabeza sin receta automática; cuerpo: clotrimazol 1 % c/12 h", () => {
            const a = buildProtocolData("tin", { edad: 7, peso: 22, tinCabeza: true }), b = buildProtocolData("tin", { edad: 30, peso: 70, tinAg: "clotrimazol" });
            return a.blocked === true && a.items.length === 0 && b.items[0].key === "clotrimazol_topico" && b.items[0].freq === 12;
          }],
          ["Dermatitis atópica: tacrolimus 0.03 % de 2 a 15 años y 0.1 % desde 16; menor de 2 años sin receta", () =>
            buildProtocolData("da", { edad: 8, peso: 25, daCara: true }).items[0].key === "tacrolimus_topico" && buildProtocolData("da", { edad: 16, peso: 60, daCara: true }).items[0].key === "tacrolimus_topico_01" && buildProtocolData("da", { edad: 1, peso: 10, daCara: true }).blocked === true && validateReceta([{ key: "tacrolimus_topico_01", cant: 1, freq: 12, dias: 7 }], { edad: 10 }).some((x) => x.indexOf("EDAD") !== -1)],
          ["Protocolos: todo fármaco indicado existe en DERMA_DRUGS y la clave (o su «cat») es un id del catálogo del Recetario", () => {
            const base = { edad: 35, peso: 70, tfg: 90, ct: { zona: "tronco_ext", sev: "moderada", regs: ["tronco_ant"] }, tinAg: "clotrimazol", escMetodo: "permetrina", acneSev: "moderado", zos72: true };
            const ctxs = [base, { ...base, edad: 6, peso: 20 }, { ...base, alergiaBL: true, celPur: true, impExt: true, tinAg: "terbinafina", escMetodo: "ivermectina", daCara: true }];
            const itemsOk = ctxs.every((c) => RX_PROTOS.every((p) => buildProtocolData(p, c).items.every((i) => !!DERMA_DRUGS[i.key] && DERMA_CAT_IDS.indexOf(catIdDe(i.key)) !== -1)));
            return itemsOk && Object.keys(DERMA_DRUGS).every((k) => DERMA_CAT_IDS.indexOf(catIdDe(k)) !== -1 || DERMA_LIBRES.indexOf(k) !== -1);
          }],
          ["Catálogo: todo fármaco declara su máximo (mg/día o texto) y cada protocolo tiene fuente con año", () =>
            Object.values(DERMA_DRUGS).every((d) => d.max > 0 || (typeof d.maxTxt === "string" && d.maxTxt.length > 0) || !!d.ajusteTxt) && RX_PROTOS.every((p) => /(19|20)\d\d/.test(buildProtocolData(p, { edad: 35, peso: 70, tfg: 90 }).fuente))],
          ["Protocolos: ninguna receta automática de adulto (70 kg) con superficie razonable supera máximos ni topes", () => {
            const c = { edad: 35, peso: 70, tfg: 90, zos72: true, ct: { zona: "tronco_ext", sev: "moderada", regs: ["brazo", "pierna"] }, tinAg: "clotrimazol", escMetodo: "ivermectina", acneSev: "moderado" };
            return RX_PROTOS.every((p) => validateReceta(buildProtocolData(p, c).items, { ...c, ctZona: "tronco_ext" }).filter((w) => w.indexOf("⛔") === 0).length === 0);
          }],
          ["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {
            const okTxt = Object.keys(DERMA_TOPICS).every((k) => /(19|20)\d\d/.test(DERMA_TOPICS[k].fuente) && DERMA_TOPICS[k].fuente.length > 40 && DERMA_TOPICS[k].fuente.toLowerCase().indexOf("cenetec") === -1);
            const okDom = Array.from(document.querySelectorAll(".fuente-derma")).every((el) => el.textContent.indexOf("Fuente") === 0 && !!DERMA_TOPICS[el.dataset.topic] && el.textContent.length > 40);
            const okPanel = ["scorten", "regiscar", "sct", "pasi", "scorad", "easi", "abcde", "ctop", "sjs", "dress", "urt", "fasc", "zos"].every((k) => !!document.querySelector('.fuente-derma[data-topic="' + k + '"]'));
            return okTxt && okDom && okPanel && RX_PROTOS.every((p) => !!buildProtocolData(p, { edad: 35, peso: 70, tfg: 90 }).fuente);
          }],
          ["Recetario: el borrador usa origen.app «derma», ids del catálogo en catId y lista blanca de paciente", () => {
            const its = [{ key: "cetirizina", cant: 1, freq: 24, dias: 7, nota: "" }, { key: "cetirizina_ped", cant: 4, freq: 24, dias: 7, nota: "" }, { key: "clobetasol", cant: 1, freq: 24, dias: 7, nota: "", g: 5 }, { key: "ivermectina", cant: 2.5, freq: 168, dias: 8, nota: "" }];
            const ctx = { tfg: NaN, edad: 30, peso: 70, alergiaBL: false, embarazo: false, hepato: false, ctZona: "tronco_ext" };
            const b = raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: false, proto: "urt" });
            if (!b || b.items.length !== 4) return false;
            const igual = its.every((it, i) => { const fx = formatRxItem(it), x = b.items[i]; return x.sig === fx.line + " " + fx.total && x.origenKey === it.key && x.catId === catIdDe(it.key) && x.cant === fx.n && x.dosis === fx.dosis; });
            return b.origen.app === "derma" && b.origen.nombre === "Derma Assist" && b.origen.protocolo === "urt" && b.formato === "ra-receta-borrador" && b.version === "1.0.0" && igual && b.items[1].catId === "cetirizina" && b.items[2].dosis === "5 g (capa fina)" && b.items[2].cant === 1 && b.items[2].unidad === "tubo" && b.items[3].cant === 5 &&
              raBuildBorrador({ ficha: null, items: its, ctx: ctx, blocked: true }) === null && raRecetarioEnabled({ items: its, blocked: false }) === true && raRecetarioEnabled({ items: [], blocked: false }) === false;
          }],
          ["Privacidad: la nota usa el perfil «mg» (no el perfil viejo de ORL) y los epónimos «Nikolsky, Auspitz, Koebner, SCORTEN 3» llegan intactos a la IA", () => {
            const src = Array.from(document.scripts).map((s) => s.textContent).join("\n");
            const t = "Signo de Nikolsky positivo, Auspitz, SCORTEN 3, Koebner";
            const r = aiPrepare([t]);
            return src.indexOf("orl" + "-legacy") === -1 && !!r && r.ok === true && r.blocked === false && r.text[0] === t;
          }],
          ["Vision IA Derma: recorte obligatorio y casilla «sin rostro, genitales ni tatuajes» obligatoria; sin foto no hay fetch", () => {
            const sImg = visionCropImg, sRect = visionCropRect, s1 = $("vision-pii-confirm").checked, s2 = $("vision-zona-confirm").checked, realFetch = window.fetch, bodies = [];
            try {
              window.fetch = (u, o) => { bodies.push(String((o && o.body) || "")); return Promise.reject(new Error("prueba")); };
              visionCropImg = null; visionCropRect = null; $("vision-pii-confirm").checked = true; $("vision-zona-confirm").checked = true; updateVisionRunGate();
              const sinRecorte = $("btn-vision-run").disabled === true;
              visionCropImg = {}; visionCropRect = { x: 0, y: 0, w: 1, h: 1 };
              $("vision-pii-confirm").checked = true; $("vision-zona-confirm").checked = false; updateVisionRunGate(); const sinZona = $("btn-vision-run").disabled === true;
              $("vision-pii-confirm").checked = false; $("vision-zona-confirm").checked = true; updateVisionRunGate(); const sinPii = $("btn-vision-run").disabled === true;
              $("vision-pii-confirm").checked = true; updateVisionRunGate(); const abierto = $("btn-vision-run").disabled === false;
              return sinRecorte && sinZona && sinPii && abierto && bodies.length === 0 && $("vision-zona-confirm").closest("label").textContent.indexOf("sin rostro, genitales ni tatuajes") !== -1;
            } finally { visionCropImg = sImg; visionCropRect = sRect; $("vision-pii-confirm").checked = s1; $("vision-zona-confirm").checked = s2; window.fetch = realFetch; updateVisionRunGate(); }
          }],
          ["Glosario Derma expande SJS, NET, DRESS, SCT y FTU", () => { const x = expandGlossary("SJS, NET, DRESS, SCT y FTU"); return x.indexOf("síndrome de Stevens-Johnson") !== -1 && x.indexOf("necrólisis epidérmica tóxica") !== -1 && x.indexOf("superficie corporal total") !== -1 && x.indexOf("unidad de punta de dedo") !== -1; }],
