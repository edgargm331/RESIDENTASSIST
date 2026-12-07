# -*- coding: utf-8 -*-
"""MIR Assist v1.0 — genera apps/mir/ a partir de ENARM Assist v1.4 publicada (commit 6b4b9a9).

La fuente se lee con `git show 6b4b9a9:apps/enarm/...` (no del árbol de trabajo), de modo que los cambios
sin commit en apps/enarm/ no afectan a MIR. NO modifica apps/enarm/, apps/usmle/, el Hub, apps/mir/mir-schema-1.0.js ni apps/mir/data/.

Cambios respecto a ENARM v1.4:
  - Examen MIR (Orden SND/854/2026): 210 preguntas (200 + 10 de reserva), 270 min, 4 opciones, acierto +3, error -1, en blanco 0.
  - Sin respuesta = en blanco (no error). Netas = aciertos - errores/3. Puntos sobre 3 x n. Reserva calificada aparte.
  - «Dejar en blanco», marca de «Duda» y análisis «¿Te convino arriesgar?».
  - Áreas (med, cx, pedi, gyo, psiq, prev) y asignaturas en lugar de troncales; diagnóstico «Por asignatura».
  - Esquema mir-schema-1.0.js (window.MIRSchema), claves ra_v1_mir_*, caché mir-v1.0, respaldo ra-mir-backup-v1 (.ramir).
  - Se enlaza core/ra-ds-1.0.css (la ENARM v1.4 publicada no lo trae).

Uso: python herramientas/parches/patch_mir_v1.0.py   (desde la raíz del repo)
Cada reemplazo verifica su conteo exacto y falla si no coincide.
"""
import io, os, re, subprocess, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DST = os.path.join(RAIZ, "apps", "mir")
FUENTE = "6b4b9a9"

def git_show(ruta):
    r = subprocess.run(["git", "show", "%s:%s" % (FUENTE, ruta)], cwd=RAIZ, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode != 0:
        sys.exit("FALLA git show %s: %s" % (ruta, r.stderr.decode("utf-8", "replace")))
    return r.stdout.decode("utf-8").replace("\r\n", "\n")

def escribir(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)

def rep(s, viejo, nuevo, veces):
    n = s.count(viejo)
    if n != veces:
        sys.exit("FALLA rep: se esperaban %d y hay %d de:\n%s" % (veces, n, viejo[:200]))
    return s.replace(viejo, nuevo)

def entre(s, ini, fin, nuevo):
    """Reemplaza desde `ini` (incluido) hasta `fin` (excluido). Ambos deben aparecer una sola vez."""
    for m in (ini, fin):
        if s.count(m) != 1:
            sys.exit("FALLA entre: marcador %r aparece %d veces" % (m[:90], s.count(m)))
    a, b = s.index(ini), s.index(fin)
    if b <= a:
        sys.exit("FALLA entre: el fin va antes del inicio (%r)" % ini[:60])
    return s[:a] + nuevo + s[b:]

h = git_show("apps/enarm/index.html")

# =====================================================================================
# 1. Autodiagnóstico (primero, para que los conteos globales de abajo sean predecibles)
# =====================================================================================
TESTS = r'''
    function bancoPrueba(modulo, area, nCasos, asignatura) {
      const op = (i) => ["Opción uno " + i, "Opción dos " + i, "Opción tres " + i, "Opción cuatro " + i];
      return {
        schema_version: "1.0", modulo, titulo: "Prueba", autor_responsable: "Autor", estado: "borrador", aprobado: null,
        casos: Array.from({ length: nCasos }, (_, k) => {
          const id = "mir_" + modulo + "_c" + String(k + 1).padStart(3, "0");
          return { id, area, asignatura: asignatura || "cardiologia", subtema: "Subtema " + (k % 3), alto_rendimiento: k % 2 === 0, guia_ref: "Guía de prueba SEC 2024", etiquetas: k % 4 === 0 ? ["urgencias"] : [],
            vineta: "Paciente ficticio de prueba con un cuadro clínico descrito de forma suficientemente larga para el esquema de validación.",
            reactivos: [1, 2, 3].map((n) => ({ id: id + "_r" + n, enfoque: "diagnostico", pregunta: "¿Pregunta de prueba " + n + "?", opciones: op(n), correcta: n % 4, explicacion: "Explicación de prueba suficientemente larga.", descarte_distractores: ["Descarte uno", "Descarte dos", "Descarte tres"] })) };
        })
      };
    }
    async function runSelfTest() {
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
        await t("§ Configuración: prefijo ra_v1_mir_, caché mir- y examen del 23 ene 2027", () => MIR_CFG.prefix === "ra_v1_mir_" && /^mir-v/.test(MIR_CFG.cacheName) && FECHA_MIR === "2027-01-23" && MIR_CFG.nuevasPorDia === 15);
        await t("§ KE() escribe solo claves con prefijo propio", () => { lsSet(KE("x"), 1); return store.length === 1 && store.key(0) === "ra_v1_mir_x"; });
        await t("§ K() de tema compartido es ra_v1_theme", () => K("theme") === "ra_v1_theme");
        await t("§ addDays cruza mes y año", () => addDays("2026-12-30", 3) === "2027-01-02" && addDays("2026-02-28", 1) === "2026-03-01");
        await t("§ Cuenta regresiva: diasEntre exacto (año bisiesto y días para el MIR)", () => diasEntre("2027-01-01", "2027-09-01") === 243 && diasEntre("2028-02-28", "2028-03-01") === 2 && diasEntre(DIA, DIA) === 0 && diasEntre("2026-12-06", FECHA_MIR) === 48);
        await t("§ SM-2: primera «Bien» → 1 día", () => { const s = sm2(null, 4, DIA); return s.int === 1 && s.rep === 1 && s.due === "2026-12-06"; });
        await t("§ SM-2: segunda «Bien» → 6 días", () => { const s = sm2(sm2(null, 4, DIA), 4, DIA); return s.int === 6 && s.due === "2026-12-11"; });
        await t("§ SM-2: «Otra vez» reinicia y cuenta lapso", () => { const s = sm2(sm2(sm2(null, 4, DIA), 4, DIA), 1, DIA); return s.rep === 0 && s.int === 0 && s.lap === 1 && s.due === DIA; });
        await t("§ SM-2: facilidad nunca baja de 1.3", () => { let s = null; for (let i = 0; i < 12; i++) s = sm2(s, 1, DIA); return s.ef === 1.3; });
        await t("§ SM-2: «Fácil» sube la facilidad y «Difícil» la baja", () => { const b = sm2(sm2(null, 4, DIA), 4, DIA); return sm2(b, 5, DIA).ef > b.ef && sm2(b, 3, DIA).ef < b.ef && sm2(sm2(b, 5, DIA), 4, DIA).int > sm2(sm2(b, 3, DIA), 4, DIA).int && intervaloTxt(null, 1, DIA) === "hoy"; });
        await t("§ Azar con semilla determinista (mulberry32)", () => { const a = mulberry32(42), b = mulberry32(42); return [a(), a(), a()].join() === [b(), b(), b()].join(); });
        await t("§ barajar conserva todos los elementos", () => { const x = barajar([1, 2, 3, 4, 5, 6], mulberry32(7)); return x.length === 6 && x.slice().sort().join() === "1,2,3,4,5,6"; });
        await t("§ Esquema: banco de prueba válido", () => SCH.validarBanco(bMed).length === 0);
        await t("§ Esquema: exactamente 4 opciones (rechaza 3 y 5)", () => { const b = clonar(bMed); b.casos[0].reactivos[0].opciones.pop(); const c = clonar(bMed); c.casos[0].reactivos[0].opciones.push("Opción cinco"); c.casos[0].reactivos[0].descarte_distractores.push("Descarte cuatro"); return SCH.validarBanco(b).length > 0 && SCH.validarBanco(c).length > 0; });
        await t("§ Esquema: rechaza descarte de distractores incompleto", () => { const b = clonar(bMed); b.casos[0].reactivos[0].descarte_distractores.pop(); return SCH.validarBanco(b).length > 0; });
        await t("§ Esquema: rechaza área, asignatura y enfoque inválidos", () => { const b = clonar(bMed); b.casos[0].area = "orl"; const c = clonar(bMed); c.casos[0].reactivos[0].enfoque = "otro"; const d = clonar(bMed); d.casos[0].asignatura = "magia"; return SCH.validarBanco(b).length > 0 && SCH.validarBanco(c).length > 0 && SCH.validarBanco(d).length > 0; });
        await t("§ Esquema: detecta DNI y NIE en la viñeta", () => { const b = clonar(bMed); b.casos[0].vineta += " DNI 12345678Z"; const c = clonar(bMed); c.casos[0].vineta += " NIE X1234567L"; return SCH.validarBanco(b).some((e) => /identificable/.test(e)) && SCH.validarBanco(c).some((e) => /identificable/.test(e)); });
        await t("§ Esquema: rechaza imagen fuera de img/", () => { const b = clonar(bMed); b.casos[0].imagen = "https://ejemplo.com/x.png"; return SCH.validarBanco(b).length > 0; });
        await t("§ Esquema: perlas válidas y mazo no declarado", () => { const p = clonar(perlasP); p.perlas[0].mazo = "otro"; return SCH.validarPerlas(perlasP).length === 0 && SCH.validarPerlas(p).length > 0; });
        await t("§ Esquema: índice y ids repetidos entre bancos", () => SCH.validarIndice({ schema_version: "1.0", bancos: [{ archivo: "a.json", tipo: "casos" }] }).length === 0 && SCH.validarConjunto([bMed, clonar(bMed)]).length > 0);
        await t("§ Bancos cargados: sin errores, con casos y perlas", () => S.D && S.D.errores.length === 0 && S.D.casos.length >= 1 && S.D.perlas.length >= 1);
        await t("§ Bancos cargados: todas las preguntas tienen 4 opciones, 3 descartes y respuesta A–D", () => { const v = Object.values(S.D.rx); return v.length > 0 && v.every((x) => x.r.opciones.length === 4 && x.r.descarte_distractores.length === 3 && x.r.correcta >= 0 && x.r.correcta < 4); });
        await t("§ Todos los archivos del índice se descargan y cumplen el esquema", async () => {
          const ix = await getJSON("./data/manifest-index.json"); if (SCH.validarIndice(ix).length) return false;
          const bancos = [];
          for (const b of ix.bancos) { const j = await getJSON("./data/" + b.archivo); const e = b.tipo === "perlas" ? SCH.validarPerlas(j) : SCH.validarBanco(j); if (e.length) throw new Error(b.archivo + ": " + e[0]); if (b.tipo === "casos") bancos.push(j); }
          return SCH.validarConjunto(bancos).length === 0;
        });
        const simP = { modo: "mini", items: DT.casos.slice(0, 4).reduce((a, c) => a.concat(c.reactivos.map((r) => ({ c: c.id, rid: r.id }))), []), resp: {}, flags: { 0: true, 5: true }, tpo: {} };
        simP.items.forEach((it, k) => { if (k < 6) simP.resp[k] = DT.rx[it.rid].r.correcta; else if (k < 10) simP.resp[k] = (DT.rx[it.rid].r.correcta + 1) % 4; simP.tpo[k] = 30000; });
        const resP = calificar(simP, DT);
        await t("§ Puntuación MIR: acierto +3, error −1, en blanco 0; netas = aciertos − errores/3", () => resP.total === 12 && resP.correctas === 6 && resP.errores === 4 && resP.blanco === 2 && resP.puntos === 14 && resP.max === 36 && resP.netas === 4.67 && resP.score === 50 && SCH.puntuar(3, 3, 0).netas === 2 && SCH.puntuar(3, 3, 0).puntos === 6);
        await t("§ Sin respuesta cuenta como en blanco (0 puntos), no como error", () => { const v = calificar({ modo: "mini", items: simP.items.slice(0, 3), resp: {}, flags: {}, tpo: {} }, DT); return resP.sinResp === 2 && resP.errores === 4 && resP.marcadas === 2 && v.puntos === 0 && v.errores === 0 && v.blanco === 3 && v.netas === 0; });
        await t("§ Calificación: tiempo promedio por pregunta", () => resP.tPromSeg === 30);
        await t("§ Curva de fatiga: aciertos por cuartil", () => resP.fatiga.join() === "100,100,0,0");
        await t("§ Reserva: en el completo las preguntas 201–210 se califican aparte y no cuentan", () => {
          const rid = bMed.casos[0].reactivos[0].id, c = DT.rx[rid].r.correcta, items = Array.from({ length: 210 }, () => ({ c: bMed.casos[0].id, rid })), resp = {};
          for (let k = 0; k < 210; k++) resp[k] = k < 200 ? c : (c + 1) % 4;
          const r = calificar({ modo: "completo", items, resp, flags: {}, tpo: {} }, DT), m = calificar({ modo: "mini", items, resp, flags: {}, tpo: {} }, DT);
          return r.total === 200 && r.correctas === 200 && r.errores === 0 && r.puntos === 600 && r.max === 600 && r.netas === 200 && r.score === 100 && r.reserva.n === 10 && r.reserva.errores === 10 && r.reserva.puntos === -10 && m.total === 210 && m.reserva.n === 0 && RESERVA_DESDE === 200;
        });
        await t("§ Desglose por área y por asignatura", () => { const it = [{ c: bPrev.casos[0].id, rid: bPrev.casos[0].reactivos[0].id }, { c: bMed.casos[0].id, rid: bMed.casos[0].reactivos[0].id }]; const r = calificar({ modo: "mini", items: it, resp: { 0: DT.rx[it[0].rid].r.correcta, 1: (DT.rx[it[1].rid].r.correcta + 1) % 4 }, flags: {}, tpo: {} }, DT); return r.por.prev.n === 1 && r.por.prev.ok === 1 && r.por.med.n === 1 && r.por.med.err === 1 && r.asig.bioestadistica.ok === 1 && r.asig.cardiologia.err === 1 && BUCKETS.length === 6; });
        await t("§ Armado de simulacro determinista con semilla", () => JSON.stringify(armarSimulacro(DT, "mini", 50, mulberry32(9))) === JSON.stringify(armarSimulacro(DT, "mini", 50, mulberry32(9))));
        await t("§ Simulacro: respeta N y no repite preguntas", () => { const s = armarSimulacro(DT, "mini", 50, mulberry32(3)); return s.length === 50 && new Set(s.map((x) => x.rid)).size === 50; });
        await t("§ Simulacro: reparto por área (Med 45 %, Cx 15 %, Pedi 10 %, GyO 10 %, Psiq 5 %, Prev 15 %)", () => { const s = armarSimulacro(DT, "medio", 100, mulberry32(5)), n = (a) => s.filter((x) => DT.rx[x.rid].c.area === a).length; return s.length === 100 && n("med") === 45 && n("cx") === 15 && n("pedi") === 10 && n("gyo") === 10 && n("psiq") === 5 && n("prev") === 15 && Math.abs(Object.keys(DIST).reduce((a, k) => a + DIST[k], 0) - 1) < 1e-9; });
        await t("§ Simulacro: los casos con varias preguntas quedan juntos y en orden", () => { const s = armarSimulacro(DT, "mini", 30, mulberry32(11)); for (let k = 1; k < s.length; k++) { if (s[k].c === s[k - 1].c && DT.rx[s[k].rid].n !== DT.rx[s[k - 1].rid].n + 1) return false; } return true; });
        await t("§ Especial «Preventiva y bioestadística» solo usa el área prev", () => { const s = armarSimulacro(DT, "prev", 50, mulberry32(2)); return s.length === 36 && s.every((x) => DT.rx[x.rid].c.area === "prev") && disponibles(DT, "prev") === 36; });
        await t("§ Filtros: alto rendimiento, urgencias y área", () => filtrarCasos(DT, { urg: true }, {}).every((c) => c.etiquetas.indexOf("urgencias") >= 0) && filtrarCasos(DT, { urg: true }, {}).length === 19 && filtrarCasos(DT, { alto: true, area: "pedi" }, {}).length === 6 && filtrarCasos(DT, { area: "psiq" }, {}).length === 5);
        await t("§ Filtros: «Solo mis errores» y «No resueltos»", () => { const c0 = bMed.casos[0]; const R = { [c0.reactivos[0].id]: { n: 1, ok: 0, uok: false } }; c0.reactivos.forEach((r) => { if (!R[r.id]) R[r.id] = { n: 1, ok: 1, uok: true }; }); return filtrarCasos(DT, { errores: true }, R).length === 1 && filtrarCasos(DT, { noResueltos: true }, R).length === DT.casos.length - 1; });
        await t("§ Modo «Solo mis errores»: arma el simulacro solo con lo que fallaste", () => { const c0 = bMed.casos[1]; lsSet(KE("resp"), { [c0.reactivos[0].id]: { n: 1, ok: 0, uok: false }, [c0.reactivos[1].id]: { n: 1, ok: 1, uok: true }, [c0.reactivos[2].id]: { n: 2, ok: 0, uok: false } }); const s = armarSimulacro(DT, "errores", 50, mulberry32(1)); const r = disponibles(DT, "errores") === 2 && s.length === 2 && s.every((x) => x.c === c0.id) && s.map((x) => x.rid).sort().join() === [c0.reactivos[0].id, c0.reactivos[2].id].sort().join(); store.removeItem(KE("resp")); return r; });
        await t("§ Registrar respuesta actualiza intentos y meta diaria", () => { const rid = bMed.casos[0].reactivos[0].id; registrar(rid, true, DIA); registrar(rid, false, DIA); const x = resp()[rid]; return x.n === 2 && x.ok === 1 && x.uok === false && diario()[DIA].r === 2; });
        await t("§ Racha de días seguidos con corte", () => { const d = { "2026-12-05": { r: 3 }, "2026-12-04": { t: 2 }, "2026-12-03": { r: 1 }, "2026-12-01": { r: 9 } }; return racha(d, DIA) === 3 && racha({ "2026-12-04": { r: 1 } }, DIA) === 1 && racha({}, DIA) === 0; });
        await t("§ Semáforo: rojo < 60, ámbar 60–74, verde ≥ 75", () => semaforo(59, 100) === "rojo" && semaforo(60, 100) === "ambar" && semaforo(74, 100) === "ambar" && semaforo(75, 100) === "verde" && semaforo(0, 0) === null);
        await t("§ Punto débil: elige el subtema con menor acierto (≥ 3 intentos)", () => { const c = bPedi.casos; const R = {}; c[0].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; }); c[1].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 1 }; }); const d = puntoDebil(agregar(DT, R)); return d && d.bucket === "pedi" && d.subtema === c[0].subtema && d.p === 0 && agregar(DT, R).asignaturas[0].asignatura === "pediatria"; });
        await t("§ Cola SRS: vencidas primero y tope de nuevas por día", () => { const st = { mir_p_guias_es_002: { due: "2026-12-01", ini: "2026-11-01" }, mir_p_guias_es_004: { due: "2026-12-04", ini: "2026-11-01" }, mir_p_guias_es_006: { due: "2026-12-20", ini: "2026-11-01" } }; const q = colaSRS(DT.perlas, st, "guias_es", DIA, 5); return q.length === 7 && q[0].id === "mir_p_guias_es_002" && q[1].id === "mir_p_guias_es_004" && q.every((p) => p.mazo === "guias_es"); });
        await t("§ Cola SRS: descuenta las nuevas ya vistas hoy", () => { const st = { mir_p_guias_es_001: { due: "2026-12-06", ini: DIA }, mir_p_guias_es_003: { due: "2026-12-06", ini: DIA } }; return colaSRS(DT.perlas, st, "todos", DIA, 5).length === 3; });
        await t("§ Mis perlas: agregar desde una pregunta sin duplicar", () => { const rid = bMed.casos[1].reactivos[0].id; return agregarPerla(DT, rid) === true && agregarPerla(DT, rid) === false && misPerlas().length === 1 && misPerlas()[0].mazo === "mias" && misPerlas()[0].ref === "Guía de prueba SEC 2024"; });
        await t("§ Simulacro en pausa sobrevive a recarga (persistencia, con duda y en blanco)", () => { const s = nuevoSim("mini", armarSimulacro(DT, "mini", 50, mulberry32(4)), 64); s.resp[3] = 2; s.resp[4] = 1; dejarEnBlanco(s, 4); s.flags[7] = true; s.i = 9; S.sim = s; guardarSim(); const g = simGuardado(); S.sim = null; return g && g.i === 9 && g.resp[3] === 2 && g.resp[4] === undefined && g.flags[7] === true && g.durMs === 64 * 60000; });
        await t("§ Reloj: tope de 2 s por tick, tiempo por pregunta y fin automático", () => { const s = nuevoSim("mini", [{ c: "x", rid: "y" }], 0.05); const f1 = avanzarTiempo(s, 60000); const f2 = avanzarTiempo(s, 1000); return s.usadoMs === 3000 && s.tpo[0] === 3000 && f1 === false && f2 === true; });
        await t("§ Formato MIR: completo 210 preguntas y 270 min en un solo bloque; ritmo de ~77 s por pregunta", () => { const a = nuevoSim("completo", new Array(40).fill({ c: "x", rid: "y" }), 270); return MODOS.completo.n === 210 && MODOS.completo.min === 270 && MODOS.medio.n === 105 && MODOS.medio.min === 135 && MODOS.mini.n === 50 && MODOS.mini.min === 64 && a.durMs === 270 * 60000 && Math.abs(MIR_CFG.segPorReactivo - 77.142857) < 0.001 && LETRAS.length === 4; });
        await t("§ Perfil: normaliza valores inválidos y usa la fecha del MIR por defecto", () => { lsSet(KE("perfil"), { fecha: "mañana", esp: "zzz", objTipo: "x", objMin: 300, objMax: 50, meta: -3 }); const p = perfil(); lsSet(KE("perfil"), { objTipo: "pct", objMin: 90, objMax: 50 }); const q = perfil(); store.removeItem(KE("perfil")); return p.fecha === FECHA_MIR && p.esp === "im" && p.objTipo === "netas" && p.objMin === 50 && p.objMax === 100 && p.meta === 40 && q.objTipo === "pct" && q.objMin === 50 && q.objMax === 90 && ESPECIALIDADES.length === 24; });
        await t("§ Meta en netas: proyección a 200 y comparación con el objetivo", () => proyectarNetas(25, 50) === 100 && proyectarNetas(0, 0) === 0 && valorMeta({ netas: 25, total: 50, score: 70 }, { objTipo: "netas" }) === 100 && valorMeta({ netas: 25, total: 50, score: 70 }, { objTipo: "pct" }) === 70);
        await t("§ Respaldo: solo junta claves ra_v1_mir_* y 600,000 iteraciones por defecto", () => { const m = memStore({ ra_v1_mir_a: "1", ra_v1_enarm_b: "x", ra_v1_usmle_c: "y", ra_v1_apikey: "s", ra_v1_proxy_token: "t", ra_v1_study_x: "2", tyo_x: "3" }); return Object.keys(bkCollect(m)).join() === "ra_v1_mir_a" && BK_ITER === 600000 && (!RAC || RAC.crypto.ITER === 600000); });
        await t("§ Respaldo: cifrar y descifrar ida y vuelta (AES-GCM 256, formato ra-mir-backup-v1)", async () => { const env = await bkSeal({ ra_v1_mir_a: "1" }, "clave-prueba-1", 1000); const r = await bkOpen(env, "clave-prueba-1"); return env.format === "ra-mir-backup-v1" && env.format === BK_FORMAT && BK_AAD === "mir-assist-v1" && !JSON.stringify(env).includes("ra_v1_mir_a") && r.ra_v1_mir_a === "1"; });
        await t("§ Respaldo: contraseña incorrecta falla y se descartan claves ajenas", async () => { const env = await bkSeal({ ra_v1_mir_a: "1", ra_v1_apikey: "s", ra_v1_mg_x: "2" }, "clave-prueba-1", 1000); let fallo = false; try { await bkOpen(env, "otra-clave-22"); } catch (_) { fallo = true; } const r = await bkOpen(env, "clave-prueba-1"); return fallo && Object.keys(r).join() === "ra_v1_mir_a"; });
        await t("§ Análisis «¿Te convino arriesgar?»: netas y puntos de las dudas respondidas", () => conDT(() => {
          const c0 = bMed.casos[0], c1 = bMed.casos[1], items = c0.reactivos.concat(c1.reactivos).map((r) => ({ c: r.id.replace(/_r\d$/, ""), rid: r.id })), ok = (k) => DT.rx[items[k].rid].r.correcta;
          const sim = { modo: "mini", items, resp: { 0: ok(0), 1: ok(1), 2: (ok(2) + 1) % 4, 4: ok(4) }, flags: { 0: true, 1: true, 2: true, 3: true }, tpo: {} };
          const a = analisisRiesgo(sim, DT), neg = analisisRiesgo({ modo: "mini", items, resp: { 2: (ok(2) + 1) % 4 }, flags: { 2: true }, tpo: {} }, DT), vacio = analisisRiesgo({ modo: "mini", items, resp: {}, flags: { 0: true }, tpo: {} }, DT);
          return a.n === 3 && a.aciertos === 2 && a.errores === 1 && a.puntos === 5 && a.netas === 1.67 && calificar(sim, DT).riesgo.puntos === 5 && /^Arriesgar te convino/.test(riesgoTxt(a)) && neg.puntos === -1 && /^Arriesgar no te convino/.test(riesgoTxt(neg)) && vacio.n === 0 && /Sin dudas/.test(riesgoTxt(vacio));
        }));
        await t("§ «Dejar en blanco» borra la respuesta marcada y esa pregunta cuenta en blanco", () => conDT(() => {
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
        await t("§ ra-ds-1.0.css enlazado y sin dependencias externas", () => !!document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]') && Array.from(document.querySelectorAll("script[src], link[href]")).every((el) => !/^https?:/i.test(el.getAttribute("src") || el.getAttribute("href") || "")));
        await t("§ Ninguna clave fuera de ra_v1_mir_*: ni en la memoria de prueba ni en el código", () => {
          const claves = Array.from({ length: store.length }, (_, i) => store.key(i));
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), re = new RegExp("ls" + "Set\\(", "g"); let m, malas = 0;
          while ((m = re.exec(src))) { if (src.slice(m.index - 9, m.index) === "function ") continue; if (src.slice(m.index + 6, m.index + 9) !== "KE(") malas++; }
          return claves.length >= 4 && claves.every((k) => k.indexOf("ra_v1_mir_") === 0) && malas === 0;
        });
        await t("§ Pestaña y panel Plan montados en MIR Assist", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
        await t("§ generarPlanMir arma 14 días, prioriza punto débil y respeta guardia", () => {
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: DIA, nombre: "ABCD" }));
          const c = bPedi.casos; const R = {}; c[0].reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; }); lsSet(KE("resp"), R);
          const p = generarPlanMir(DT, { minutos: 60, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, DIA);
          return p.length === 14 && p[0].guardia === "guardia" && p[0].dur === 15 && p.some((x) => x.accion === "debil" && x.bucket === "pedi");
        });
        await t("§ syncMirARitmo escribe bloques en ra_v1_ritmo_acts sin duplicar", () => {
          const r1 = syncMirARitmo(generarPlanMir(DT, planCfg(), DIA));
          const r2 = syncMirARitmo(generarPlanMir(DT, planCfg(), DIA));
          const acts = window.RARitmo ? window.RARitmo.getActs(store) : [];
          return !window.RARitmo || (r1.ok && r2.ok && acts.length === 14 && acts.every((a) => String(a.sourceKey || "").indexOf("plan:mir:") === 0));
        });
        await t("§ Exportación .ics de MIR genera VCALENDAR y VALARM", () => {
          if (!window.RARitmo) return true;
          const ics = window.RARitmo.buildICS(generarPlanMir(DT, planCfg(), DIA).slice(0, 3), "MIR Plan");
          return /BEGIN:VCALENDAR/.test(ics) && /VALARM/.test(ics) && /END:VCALENDAR/.test(ics);
        });
        await t("§ renderPlan dibuja 14 días en #plan-body", () => { renderPlan(); return document.querySelectorAll("#plan-body .plan-day").length === 14; });
        await t("§ Resiste arranque sin window.RARitmo (/core/** bloqueado)", () => {
          const prev = window.RARitmo; window.RARitmo = undefined;
          let ok = false; try { ok = generarPlanMir(DT, planCfg(), DIA).length === 14; } finally { window.RARitmo = prev; }
          return ok;
        });
        await t("§ Cinco pestañas; «Practicar» agrupa Casos y Perlas; «Progreso» reemplaza a Diagnóstico", () => {
          const n = document.querySelectorAll(".bottom-nav .nav-btn").length, segs = document.querySelectorAll("#tab-casos [data-pseg], #tab-perlas [data-pseg]").length;
          return n === 5 && segs === 4 && navDe("perlas") === "casos" && navDe("sim") === "sim" && /Progreso/.test($("tab-diag").textContent) && !!document.querySelector('.nav-btn[data-tab="casos"] #nav-due');
        });
        await t("§ Diagnóstico: mapa de calor por área y «Por asignatura»", () => conDT(() => {
          const c = bCx.casos[0], R = {}; c.reactivos.forEach((r) => { R[r.id] = { n: 2, ok: 1 }; }); lsSet(KE("resp"), R);
          const prevDseg = S.dseg; S.dseg = "brecha"; renderDiag(); S.dseg = prevDseg;
          const tx = $("diag-brecha").textContent; store.removeItem(KE("resp"));
          return /Por asignatura/.test(tx) && /Por área/.test(tx) && /Cirugía general/.test(tx);
        }));
        await t("§ RA_FLOW 1.0: aviso hablado, barra de avance accesible y movimiento reducido", () => {
          RAFlow.say("prueba"); const sr = document.getElementById("ra-sr"), top = RAFlow.top({ i: 1, n: 4, left: "a", right: "b" });
          const rm = Array.from(document.styleSheets).some((ss) => { try { return Array.from(ss.cssRules).some((r) => /reduced-motion/.test(r.conditionText || r.cssText || "")); } catch (_) { return false; } });
          return RAFlow.version === "1.0" && sr && sr.getAttribute("aria-live") === "assertive" && /data-ra-run/.test(top) && /aria-valuenow="1"/.test(top) && /width:25%/.test(top) && rm;
        });
        await t("§ Sesión a medias: se guarda en ra_v1_mir_sesion y se retoma", () => conDT(() => {
          const items = itemsDeCasos(S.D.casos.slice(0, 6)).slice(0, 3);
          S.run = { kind: "estudio", items, i: 1, sel: 0, ok: 1, titulo: "Prueba", volver: "casos", err: [] };
          guardarSesion(); const s = leerSesion();
          const ok = !!store.getItem("ra_v1_mir_sesion") && s && s.i === 2 && s.items.length === 3 && s.items[2].rid === items[2].rid && s.volver === "casos" && / 3 de 3$/.test(sesionTxt(s).s);
          S.run.i = 2; S.run.sel = 1; guardarSesion(); return ok && leerSesion() === null;
        }));
        await t("§ Perla: tocar voltea y deslizar a la derecha califica «La sabía» (SM-2 = 4)", () => conDT(() => {
          const prevTab = S.tab, prevAct = (document.querySelector(".tab-panel.active") || {}).id, act = (id) => document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === id));
          try {
            lsSet(KE("srs"), {}); const cola = todasPerlas(S.D).slice(0, 2);
            S.sim = null; S.run = { kind: "cards", items: cola.slice(), i: 0, shown: false, hechas: 0, otra: new Set() }; S.tab = "run"; act("tab-run"); drawCard();
            const g1 = RAFlow.gesto(0, 0), volteada = S.run.shown === true && !!$("run-body").querySelector(".flash-r");
            const g2 = RAFlow.gesto(130, 5), st = srs()[cola[0].id];
            return g1 === "voltear" && volteada && g2 === "derecha" && st && st.rep === 1 && S.run.i === 1;
          } finally { act(prevAct); S.tab = prevTab; $("run-body").innerHTML = ""; S.run = null; }
        }));
        await t("§ Teclado: «1» responde la opción A y Enter pasa a la siguiente", () => conDT(() => {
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
        await t("§ «Estudiar ahora» en Hoy: un toque al bloque o a las perlas vencidas", () => conDT(() => {
          renderHoy(); const b = $("btn-estudiar");
          return !!b && /Estudiar ahora/.test(b.textContent) && /10 preguntas/.test(b.textContent) && typeof estudiarAhora === "function" && /días? para el MIR|día por día/.test($("hoy-hero").textContent);
        }));
        await t("§ Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), nat = new RegExp("\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\s*\\(");
          const b = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/) || [])[1];
          return !nat.test(src) && Number(b) === MIR_CFG.tests && Number(h) === MIR_CFG.tests && out.length + 1 === MIR_CFG.tests;
        });
'''
# Numeración automática de las pruebas y conteo
_n = [0]
def _num(m):
    _n[0] += 1
    return 'await t("%02d. ' % _n[0]
TESTS = re.sub(r'await t\("§ ', _num, TESTS)
N_PRUEBAS = _n[0]
assert N_PRUEBAS >= 6 + 40, N_PRUEBAS

h = entre(h, "    function bancoPrueba(modulo, troncal, nCasos, idioma) {", "      } finally {\n        store = realStore; S.run = realRun; S.sim = realSim;", TESTS.lstrip("\n"))
h = rep(h, "    window.ENARM_SELF_TEST_RUN = runSelfTest;", "    window.MIR_SELF_TEST_RUN = runSelfTest;", 1)

# =====================================================================================
# 2. Cabecera, marca y textos de HTML
# =====================================================================================
h = rep(h, '<html lang="es-MX">', '<html lang="es-ES">', 1)
h = rep(h, '<meta name="apple-mobile-web-app-title" content="ENARM Assist" />', '<meta name="apple-mobile-web-app-title" content="MIR Assist" />', 1)
h = rep(h, "<title>ENARM Assist — Preparación para el ENARM</title>", "<title>MIR Assist — Preparación para el MIR</title>", 1)
h = rep(h, 'ENARM Assist v1.2 · Tema "Base44" (Núcleo Resident Assist)', 'MIR Assist v1.0 · Tema "Base44" (Núcleo Resident Assist) · derivada de ENARM Assist v1.4', 1)
h = rep(h, '  </style>\n</head>\n<body class="dark">', '  </style>\n  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n</head>\n<body class="dark">', 1)

h = rep(h, '<linearGradient id="enBg"', '<linearGradient id="mirBg"', 1)
h = rep(h, '<linearGradient id="enAu"', '<linearGradient id="mirAu"', 1)
h = rep(h,
  '<symbol id="i-brand" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="url(#enBg)"/><g fill="none" stroke="#f6f1e6" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"><rect x="132" y="120" width="248" height="300" rx="36"/><path d="M200 112h112v40H200z"/><path d="M184 228h56M184 300h56"/></g><g fill="none" stroke="url(#enAu)" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"><path d="m270 232 22 22 44-44"/><path d="m270 304 22 22 44-44"/></g></symbol>',
  '<symbol id="i-brand" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="url(#mirBg)"/><g fill="none" stroke="#f6f1e6" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"><rect x="112" y="96" width="288" height="320" rx="40"/><rect x="152" y="144" width="40" height="40" rx="10" stroke-width="16"/><rect x="152" y="208" width="40" height="40" rx="10" stroke-width="16"/><rect x="152" y="336" width="40" height="40" rx="10" stroke-width="16"/><path d="M228 164h124M228 228h124M228 356h124" stroke-width="16"/></g><g fill="none" stroke="url(#mirAu)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"><rect x="152" y="272" width="40" height="40" rx="10" fill="url(#mirAu)"/><path d="M228 292h124"/></g></symbol>',
  1)
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.4</span></h1>', '<h1>MIR Assist <span class="spec-pill" id="ver-pill">v1.0</span></h1>', 1)
h = rep(h, 'title="Días para el ENARM">—</button>', 'title="Días para el MIR">—</button>', 1)

h = rep(h, '<p class="page-sub">Entrenamiento cronometrado con distribución ponderada por troncal. Tu avance y el reloj se guardan si cierras la app.</p>',
        '<p class="page-sub">Formato y puntuación del MIR: acierto +3, error −1, en blanco 0. Tu avance y el reloj se guardan si cierras la app.</p>', 1)
h = rep(h, '<h2 class="page-title">Casos seriados</h2>', '<h2 class="page-title">Casos clínicos</h2>', 1)
h = rep(h, '<p class="page-sub">Una viñeta, varias preguntas encadenadas: diagnóstico → estudio → tratamiento → complicación. Retroalimentación inmediata.</p>',
        '<p class="page-sub">Una viñeta y una o varias preguntas, con la explicación de cada opción y la guía española o europea citada. Retroalimentación inmediata.</p>', 1)
h = rep(h, '<div class="mini-label">Troncal</div>\n        <div class="chips" id="f-troncal"></div>', '<div class="mini-label">Área</div>\n        <div class="chips" id="f-area"></div>', 1)
h = rep(h, '<h2 class="page-title">Plan de estudio ENARM</h2>', '<h2 class="page-title">Plan de estudio MIR</h2>', 1)
h = rep(h, '<label class="field">Fecha del ENARM', '<label class="field">Fecha del MIR', 1)
h = rep(h, '<label class="field">Reactivos + tarjetas al día', '<label class="field">Preguntas + tarjetas al día', 1)
h = entre(h, '            <label class="field" style="margin-top:12px">Especialidad meta', '            <div class="btn-stack"><button type="button" class="btn btn-primary" id="btn-perfil">',
'''            <label class="field" style="margin-top:12px">Especialidad meta
              <select id="p-esp"></select>
            </label>
            <label class="field" style="margin-top:12px">El objetivo se mide en
              <select id="p-tipo"><option value="netas">Netas (sobre 200)</option><option value="pct">% de aciertos</option></select>
            </label>
            <div class="field-duo">
              <label class="field">Objetivo mínimo
                <input type="number" id="p-min" min="0" max="200" step="1" inputmode="decimal" />
              </label>
              <label class="field">Objetivo máximo
                <input type="number" id="p-max" min="0" max="200" step="1" inputmode="decimal" />
              </label>
            </div>
            <p class="cfg-help" style="margin-top:10px">Rango referencial que tú defines: no es un número de orden ni un corte oficial. Las netas son aciertos − errores/3 (el examen completo puntúa sobre 200 netas, 600 puntos). La nota de corte de cada especialidad cambia cada año y no se conoce de antemano.</p>
''')
h = rep(h, '<p class="cfg-help">Guarda solo tu avance de ENARM Assist (respuestas, simulacros, tarjetas, perlas y meta).', '<p class="cfg-help">Guarda solo tu avance de MIR Assist (respuestas, simulacros, tarjetas, perlas y meta).', 1)
h = rep(h, 'accept=".raenarm,.json,application/json"', 'accept=".ramir,.json,application/json"', 1)
h = rep(h, '<h4>Autodiagnóstico (63 pruebas)</h4>', '<h4>Autodiagnóstico (@@N@@ pruebas)</h4>', 1)
h = rep(h, '<p class="cfg-help">Revisa el repaso espaciado, la calificación y la curva de fatiga, el cifrado, los filtros, la persistencia y el esquema de todos los bancos. No toca tu avance real.</p>',
        '<p class="cfg-help">Revisa el repaso espaciado, la puntuación del MIR (+3, −1, 0), las netas, la reserva, el análisis de riesgo, el cifrado, los filtros, la persistencia y el esquema de todos los bancos. No toca tu avance real.</p>', 1)
h = rep(h, 'Ejecutar pruebas (63)</button>', 'Ejecutar pruebas (@@N@@)</button>', 1)
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.4</span> · Parte de Resident Assist.</b></p>', '<p class="cfg-help"><b>MIR Assist <span id="about-ver">v1.0</span> · Parte de Resident Assist.</b></p>', 1)
h = rep(h, '<p class="cfg-help">Contenido educativo original alineado a Guías de Práctica Clínica (CENETEC) y Normas Oficiales Mexicanas vigentes, citadas en cada caso. No sustituye el juicio clínico. No pertenece ni está avalado por la CIFRHS; los reactivos no son del examen real. Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.</p>',
        '<p class="cfg-help">Contenido educativo original basado en guías españolas y europeas (SEC/ESC, semFYC, SEMI, SEEN, SEGO, AEP, SEPAR, ERC, KDIGO y otras) y en fichas técnicas de la AEMPS (CIMA), citadas en cada pregunta. No sustituye el juicio clínico. No pertenece ni está avalado por el Ministerio de Sanidad. Las preguntas son originales «estilo MIR»: no son del examen real ni de academias. Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.</p>', 1)
h = rep(h, '<div class="app-foot">ENARM Assist v1.4 · Offline · Contenido en borrador</div>', '<div class="app-foot">MIR Assist v1.0 · Offline · Contenido en borrador</div>', 1)
h = rep(h, '<script src="./enarm-schema-1.0.js"></script>', '<script src="./mir-schema-1.0.js"></script>', 1)
h = rep(h, "/* RA_FLOW 1.0 · capa común de interacción de Study, ENARM y USMLE (sin red, sin diálogos nativos) */", "/* RA_FLOW 1.0 · capa común de interacción de las apps de estudio (sin red, sin diálogos nativos) */", 1)

# =====================================================================================
# 3. Configuración, constantes y datos
# =====================================================================================
h = rep(h, '    const ENARM_CFG = { id: "enarm", version: "1.4", cacheName: "enarm-v1.4", prefix: "ra_v1_enarm_", tests: 63, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };\n    window.ENARM_CFG = ENARM_CFG;',
        '    const MIR_CFG = { id: "mir", version: "1.0", cacheName: "mir-v1.0", prefix: "ra_v1_mir_", tests: @@N@@, nuevasPorDia: 15, segPorReactivo: 270 * 60 / 210 };\n    window.MIR_CFG = MIR_CFG;', 1)
h = rep(h, "    const SCH = window.ENARMSchema || null;", "    const SCH = window.MIRSchema || null;", 1)
h = rep(h, "    const KE = (k) => ENARM_CFG.prefix + k;      // propio de ENARM Assist", "    const KE = (k) => MIR_CFG.prefix + k;        // propio de MIR Assist", 1)
h = entre(h, '    const LETRAS = ["A", "B", "C", "D"];', "\n    /* ================= Repaso espaciado",
r'''    const LETRAS = ["A", "B", "C", "D"];
    /* Orden SND/854/2026: examen el 23 de enero de 2027 · 270 min · 200 preguntas + 10 de reserva · 4 opciones · acierto +3, error −1, en blanco 0 */
    const FECHA_MIR = "2027-01-23";
    const RESERVA_DESDE = 200;   // las preguntas 201–210 del simulacro completo son de reserva y no cuentan
    const BUCKETS = ["med", "cx", "pedi", "gyo", "psiq", "prev"];
    const BNOM = Object.assign({ med: "Medicina", cx: "Cirugía y especialidades quirúrgicas", pedi: "Pediatría", gyo: "Ginecología y Obstetricia", psiq: "Psiquiatría", prev: "Preventiva, bioestadística y gestión" }, SCH && SCH.AREA_NOMBRE);
    const BCORTO = { med: "Med", cx: "Cx", pedi: "Pedi", gyo: "GyO", psiq: "Psiq", prev: "Prev" };
    const ASIG_NOM = { cardiologia: "Cardiología", neumologia: "Neumología", digestivo: "Aparato digestivo", nefrologia: "Nefrología", endocrinologia: "Endocrinología y nutrición", infecciosas: "Enfermedades infecciosas", hematologia: "Hematología", reumatologia: "Reumatología", neurologia: "Neurología", oncologia: "Oncología", dermatologia: "Dermatología", geriatria: "Geriatría", urgencias: "Urgencias", farmacologia: "Farmacología", inmunologia: "Inmunología", genetica: "Genética", cirugia_general: "Cirugía general", traumatologia: "Traumatología", urologia: "Urología", vascular: "Cirugía vascular", oftalmologia: "Oftalmología", otorrinolaringologia: "Otorrinolaringología", pediatria: "Pediatría", obstetricia: "Obstetricia", ginecologia: "Ginecología", psiquiatria: "Psiquiatría", preventiva: "Medicina preventiva", bioestadistica: "Bioestadística", etica_legislacion: "Ética y legislación", gestion: "Gestión sanitaria" };
    const asigNom = (a) => ASIG_NOM[a] || a;
    const ESPECIALIDADES = [["im", "Medicina Interna"], ["card", "Cardiología"], ["mfyc", "Medicina Familiar y Comunitaria"], ["ped", "Pediatría"], ["anest", "Anestesiología y Reanimación"], ["cgd", "Cirugía General y del Aparato Digestivo"], ["ogin", "Obstetricia y Ginecología"], ["psiq", "Psiquiatría"], ["derma", "Dermatología Médico-Quirúrgica y Venereología"], ["oftalmo", "Oftalmología"], ["orl", "Otorrinolaringología"], ["radio", "Radiodiagnóstico"], ["cot", "Traumatología y Cirugía Ortopédica"], ["mic", "Medicina Intensiva"], ["neuro", "Neurología"], ["digest", "Aparato Digestivo"], ["endo", "Endocrinología y Nutrición"], ["neumo", "Neumología"], ["nefro", "Nefrología"], ["hemato", "Hematología y Hemoterapia"], ["onco", "Oncología Médica"], ["uro", "Urología"], ["mps", "Medicina Preventiva y Salud Pública"], ["otra", "Otra"]];
''')
h = rep(h, "      bancos.forEach((b) => (b.casos_seriados || []).forEach((c) => {", "      bancos.forEach((b) => (b.casos || []).forEach((c) => {", 1)
h = rep(h, 'if (!SCH) throw new Error("No cargó el esquema (enarm-schema-1.0.js).");', 'if (!SCH) throw new Error("No cargó el esquema (mir-schema-1.0.js).");', 1)

# Perfil
h = entre(h, "    function perfil() {", "    function espNombre(id) {",
r'''    function perfil() {
      const p = objeto(lsGet(KE("perfil"), {}));
      const tipo = p.objTipo === "pct" ? "pct" : "netas", tope = tipo === "netas" ? 200 : 100;
      const num = (v, d, lo, hi) => { const n = Number(v); return Number.isFinite(n) && n >= lo && n <= hi ? n : d; };
      let min = num(p.objMin, tipo === "netas" ? 100 : 65, 0, tope), max = num(p.objMax, tipo === "netas" ? 130 : 75, 0, tope);
      if (min > max) { const t = min; min = max; max = t; }
      return { fecha: /^\d{4}-\d{2}-\d{2}$/.test(p.fecha || "") ? p.fecha : FECHA_MIR, esp: ESPECIALIDADES.some((e) => e[0] === p.esp) ? p.esp : "im", objTipo: tipo, objMin: min, objMax: max, meta: Math.round(num(p.meta, 40, 5, 500)) };
    }
    function objTxt(p) { return p.objTipo === "netas" ? p.objMin + "–" + p.objMax + " netas (sobre 200)" : p.objMin + "–" + p.objMax + " % de aciertos"; }
    /* Las netas de un simulacro corto se proyectan a un examen de 200 preguntas para compararlas con el objetivo. */
    function proyectarNetas(netas, total) { return total ? Math.round((netas * 200 / total) * 10) / 10 : 0; }
    function valorMeta(r, p) { return p.objTipo === "netas" ? proyectarNetas(r.netas, r.total) : r.score; }
''')

# Analítica
h = entre(h, "    function bucketDe(c) {", "    /* ================= Filtros y armado",
r'''    function bucketDe(c) { return c.area; }
    function agregar(D, R) {
      const tr = {}; BUCKETS.forEach((b) => { tr[b] = { n: 0, ok: 0, u: 0 }; });
      const sub = {}, asg = {};
      Object.keys(R).forEach((rid) => {
        const e = D.rx[rid]; if (!e) return;
        const x = R[rid], b = bucketDe(e.c), key = b + "|" + e.c.subtema, ak = e.c.asignatura;
        tr[b].n += x.n || 0; tr[b].ok += x.ok || 0; tr[b].u++;
        if (!sub[key]) sub[key] = { key, bucket: b, subtema: e.c.subtema, n: 0, ok: 0, u: 0 };
        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;
        if (!asg[ak]) asg[ak] = { asignatura: ak, bucket: b, n: 0, ok: 0, u: 0 };
        asg[ak].n += x.n || 0; asg[ak].ok += x.ok || 0; asg[ak].u++;
      });
      const ord = (a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n;
      return { areas: tr, subtemas: Object.values(sub).sort(ord), asignaturas: Object.values(asg).sort(ord) };
    }
    function semaforo(ok, n) { if (!n) return null; const p = (ok / n) * 100; return p < 60 ? "rojo" : p < 75 ? "ambar" : "verde"; }
    function puntoDebil(agg) {
      const s = agg.subtemas.filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
      if (s) return { tipo: "subtema", bucket: s.bucket, subtema: s.subtema, p: pct(s.ok, s.n) };
      const t = BUCKETS.map((b) => Object.assign({ b }, agg.areas[b])).filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
      return t ? { tipo: "area", bucket: t.b, subtema: null, p: pct(t.ok, t.n) } : null;
    }

''')

# Filtros, modos y armado
h = entre(h, "    function esGpcNom(c) {", "    /* ================= Calificación de simulacro ================= */",
r'''    function filtrarCasos(D, f, R) {
      return D.casos.filter((c) => {
        if (f.area && f.area !== "todas" && c.area !== f.area) return false;
        if (f.alto && !c.alto_rendimiento) return false;
        if (f.urg && (c.etiquetas || []).indexOf("urgencias") < 0) return false;
        if (f.errores && !c.reactivos.some((r) => R[r.id] && R[r.id].uok === false)) return false;
        if (f.noResueltos && !c.reactivos.some((r) => !R[r.id])) return false;
        return true;
      });
    }
    function tomar(pool, t, rnd) {
      const out = []; let n = 0;
      for (const c of barajar(pool, rnd)) {
        if (n >= t) break;
        const k = Math.min(c.reactivos.length, t - n);
        out.push(c.reactivos.slice(0, k).map((r) => ({ c: c.id, rid: r.id })));
        n += k;
      }
      return out;   // lista de grupos (uno por caso)
    }
    /* Solo las preguntas que fallaste (última respuesta incorrecta), agrupadas por caso. */
    function tomarErrores(pool, t, rnd, R) {
      const out = []; let n = 0;
      for (const c of barajar(pool, rnd)) {
        if (n >= t) break;
        const rs = c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).slice(0, t - n);
        if (rs.length) { out.push(rs.map((r) => ({ c: c.id, rid: r.id }))); n += rs.length; }
      }
      return out;
    }
    /* POR PRECISAR: pesos tomados de forma aproximada; ajustar con el análisis de convocatorias. */
    const DIST = { med: 0.45, cx: 0.15, pedi: 0.10, gyo: 0.10, psiq: 0.05, prev: 0.15 };
    /* Examen MIR (Orden SND/854/2026): 210 preguntas (200 + 10 de reserva) en 270 min. Las que pasan de 200 son de reserva. */
    const MODOS = {
      completo: { titulo: "Simulacro completo MIR", n: 210, min: 270, bloques: 1 },
      medio: { titulo: "Medio simulacro MIR", n: 105, min: 135, bloques: 1 },
      mini: { titulo: "Mini-simulacro", n: 50, min: 64, bloques: 1 },
      errores: { titulo: "Especial: solo mis errores", n: 50, min: 64, bloques: 1, f: { errores: true } },
      prev: { titulo: "Especial: preventiva y bioestadística", n: 50, min: 64, bloques: 1, f: { area: "prev" } }
    };
    function armarSimulacro(D, modo, n, rnd) {
      const M = MODOS[modo]; rnd = rnd || Math.random; n = n || M.n;
      let grupos = [];
      if (modo === "errores") { const R = resp(); grupos = tomarErrores(filtrarCasos(D, M.f, R), n, rnd, R); }
      else if (M.f) grupos = tomar(filtrarCasos(D, M.f, {}), n, rnd);
      else {
        const metas = cuotas(n, DIST);
        Object.keys(DIST).forEach((a) => { grupos = grupos.concat(tomar(D.casos.filter((c) => c.area === a), metas[a], rnd)); });
        // Si alguna área no alcanzó su cuota (banco chico), se completa con casos no usados de cualquier área.
        const usados = new Set(grupos.map((g) => g[0].c)), falta = n - grupos.reduce((a, g) => a + g.length, 0);
        if (falta > 0) grupos = grupos.concat(tomar(D.casos.filter((c) => !usados.has(c.id)), falta, rnd));
      }
      return barajar(grupos, rnd).reduce((a, g) => a.concat(g), []).slice(0, n);
    }
    /* Reparto entero por residuo mayor: la suma siempre es exactamente n. */
    function cuotas(n, pesos) {
      const ks = Object.keys(pesos), base = {}, frac = [];
      let usado = 0;
      ks.forEach((k) => { const x = n * pesos[k]; base[k] = Math.floor(x); usado += base[k]; frac.push([k, x - base[k]]); });
      frac.sort((a, b) => b[1] - a[1]).slice(0, n - usado).forEach(([k]) => { base[k]++; });
      return base;
    }
    function disponibles(D, modo) {
      const M = MODOS[modo];
      if (modo === "errores") { const R = resp(); return D.casos.reduce((a, c) => a + c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).length, 0); }
      return (M.f ? filtrarCasos(D, M.f, {}) : D.casos).reduce((a, c) => a + c.reactivos.length, 0);
    }

''')

# Calificación
h = entre(h, "    function calificar(sim, D) {", "    /* ================= SRS: perlas ================= */",
r'''    /* Puntuación MIR: acierto +3, error −1, en blanco 0 (SCH.puntuar). Una pregunta sin respuesta es «en blanco», no un error. */
    function limiteContado(sim) { return sim.modo === "completo" ? Math.min(sim.items.length, RESERVA_DESDE) : sim.items.length; }
    function dejarEnBlanco(sim, i) { if (!sim || !sim.resp || sim.resp[i] == null) return false; delete sim.resp[i]; return true; }
    /* ¿Te convino arriesgar?: entre las preguntas marcadas como «Duda» y respondidas, lo que ganaste o perdiste. */
    function analisisRiesgo(sim, D) {
      const lim = limiteContado(sim); let ac = 0, er = 0;
      sim.items.forEach((it, k) => {
        if (k >= lim || !sim.flags[k] || sim.resp[k] == null) return;
        const e = D.rx[it.rid]; if (!e) return;
        if (sim.resp[k] === e.r.correcta) ac++; else er++;
      });
      const p = SCH.puntuar(ac, er, 0);
      return { n: ac + er, aciertos: ac, errores: er, puntos: p.puntos, netas: p.netas };
    }
    function riesgoTxt(a) {
      if (!a.n) return "Sin dudas respondidas: marca «Duda» durante el examen y responde para ver si te convino arriesgar.";
      const s = (v) => (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v);
      const base = " en las " + a.n + (a.n === 1 ? " pregunta con duda que respondiste" : " preguntas con duda que respondiste") + " (" + a.aciertos + " aciertos, " + a.errores + " errores): " + s(a.puntos) + " puntos (" + s(a.netas) + " netas).";
      return (a.puntos > 0 ? "Arriesgar te convino" : a.puntos < 0 ? "Arriesgar no te convino" : "Arriesgar quedó en tablas") + base;
    }
    function calificar(sim, D) {
      const total = limiteContado(sim), nRes = sim.items.length - total, por = {}, asg = {};
      BUCKETS.forEach((b) => { por[b] = { n: 0, ok: 0, err: 0, blanco: 0 }; });
      const q = [{ n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }];
      let ac = 0, er = 0, bl = 0, marcadas = 0, tSum = 0, tN = 0, rAc = 0, rEr = 0, rBl = 0;
      sim.items.forEach((it, k) => {
        const e = D.rx[it.rid], r = sim.resp[k];
        if (!e) { if (k < total) bl++; return; }
        const resp = r != null, bien = resp && r === e.r.correcta;
        if (k >= total) { if (!resp) rBl++; else if (bien) rAc++; else rEr++; return; }
        const b = bucketDe(e.c), qi = Math.min(3, Math.floor((k * 4) / total)), a = e.c.asignatura;
        if (!asg[a]) asg[a] = { n: 0, ok: 0, err: 0, blanco: 0 };
        if (!resp) { bl++; por[b].blanco++; asg[a].blanco++; } else if (bien) { ac++; por[b].ok++; asg[a].ok++; } else { er++; por[b].err++; asg[a].err++; }
        por[b].n++; asg[a].n++;
        q[qi].n++; if (bien) q[qi].ok++;
        if (sim.flags[k]) marcadas++;
        if (sim.tpo[k]) { tSum += sim.tpo[k]; tN++; }
      });
      const pu = SCH.puntuar(ac, er, bl), pr = SCH.puntuar(rAc, rEr, rBl);
      return {
        total, correctas: ac, errores: er, blanco: bl, sinResp: bl, score: total ? Math.round((ac / total) * 1000) / 10 : 0,
        netas: pu.netas, puntos: pu.puntos, max: pu.max, por, asig: asg,
        fatiga: q.map((x) => (x.n ? pct(x.ok, x.n) : null)), tPromSeg: tN ? Math.round(tSum / tN / 1000) : 0, marcadas,
        reserva: { n: nRes, aciertos: rAc, errores: rEr, blanco: rBl, netas: pr.netas, puntos: pr.puntos },
        riesgo: analisisRiesgo(sim, D)
      };
    }
    function avanzarTiempo(sim, d) { d = Math.min(Math.max(d, 0), 2000); sim.usadoMs += d; sim.tpo[sim.i] = (sim.tpo[sim.i] || 0) + d; return sim.usadoMs >= sim.durMs; }
    function nuevoSim(modo, items, minutos) {
      const M = MODOS[modo];
      return { v: 1, modo, titulo: M.titulo, items, resp: {}, flags: {}, tpo: {}, i: 0, durMs: Math.round(minutos * 60000), usadoMs: 0, pausa: false, inicio: new Date().toISOString() };
    }
    function guardarSim() { if (S.sim) lsSet(KE("sim_activo"), S.sim); }
    function simGuardado() { const s = lsGet(KE("sim_activo"), null); return s && Array.isArray(s.items) && s.items.length && typeof s.durMs === "number" ? s : null; }

''')
h = rep(h, "ref: e.c.gpc_ref });", "ref: e.c.guia_ref });", 1)

# =====================================================================================
# 4. Plan de estudio (RA_FLOW/Ritmo) adaptado a MIR
# =====================================================================================
h = rep(h, "/* ================= Plan de estudio ENARM + Ritmo (v1.3) ================= */", "/* ================= Plan de estudio MIR + Ritmo ================= */", 1)
h = rep(h, "generarPlanEnarm", "generarPlanMir", 3)
h = rep(h, "syncEnarmARitmo", "syncMirARitmo", 2)
h = rep(h, 'const focoBucket = (deb && deb.bucket) || "mi";', 'const focoBucket = (deb && deb.bucket) || "med";', 1)
h = rep(h, 'steps: ["15 perlas clave GPC/NOM", "Descanso prioritario"]', 'steps: ["15 perlas clave de guías y fármacos", "Descanso prioritario"]', 1)
h = rep(h, 'date: ds, start: "09:00", dur: simMode === "completo" ? 180 : 120,', 'date: ds, start: "09:00", dur: simMode === "completo" ? 270 : 135,', 1)
h = rep(h, 'title: simMode === "completo" ? "Simulacro ENARM completo (280)" : "Simulacro medio (140 reactivos)",', 'title: simMode === "completo" ? "Simulacro MIR completo (210 preguntas)" : "Simulacro medio (105 preguntas)",', 1)
h = rep(h, 'steps: ["10–15 reactivos cronometrados", "Perlas SM-2 vencidas"]', 'steps: ["10–15 preguntas cronometradas", "Perlas SM-2 vencidas"]', 1)
h = rep(h, '        sourceHref: "../enarm/"\n', '        sourceHref: "../mir/"\n', 1)
h = rep(h, 'return rar.syncStudyPlanToRitmo("enarm", items, { label: "ENARM Assist", href: "../enarm/" }, store);', 'return rar.syncStudyPlanToRitmo("mir", items, { label: "MIR Assist", href: "../mir/" }, store);', 1)
h = rep(h, 'faltan <= 30 ? "Cierre intensivo (sim. 280)"', 'faltan <= 30 ? "Cierre intensivo (sim. completo)"', 1)
h = rep(h, "rar.getStudyMeta(store).enarm", "rar.getStudyMeta(store).mir", 1)
h = rep(h, "en-plan-", "mir-plan-", 13)
h = rep(h, "btn-en-", "btn-mir-", 6)
h = rep(h, "data-en-go", "data-mir-go", 2)
h = rep(h, "dataset.enGo", "dataset.mirGo", 1)
h = rep(h, 'toast(res.ok ? "Plan ENARM sincronizado con Ritmo (" + res.count + " días)." : "Módulo Ritmo no disponible.");', 'toast(res.ok ? "Plan MIR sincronizado con Ritmo (" + res.count + " días)." : "Módulo Ritmo no disponible.");', 1)
h = rep(h, 'rar.downloadICS(plan, "enarm-plan-estudio.ics", "ENARM Assist · Plan");', 'rar.downloadICS(plan, "mir-plan-estudio.ics", "MIR Assist · Plan");', 1)

# Cabecera y avisos
h = rep(h, '{ const d = diasEntre(hoy(), p.fecha); el.textContent = d >= 0 ? "D-" + d : "ENARM"; el.title = d >= 0 ? d + " días para el ENARM" : "Fecha pasada"; }',
        '{ const d = diasEntre(hoy(), p.fecha); el.textContent = d >= 0 ? "D-" + d : "MIR"; el.title = d >= 0 ? d + (d === 1 ? " día" : " días") + " para el MIR" : "Fecha pasada"; }', 1)

# =====================================================================================
# 5. Hoy
# =====================================================================================
h = entre(h, "    function renderHoy() {", "    /* ================= Sesión de estudio",
r'''    function renderHoy() {
      const D = S.D; if (!D) return;
      const p = perfil(), dia = hoy(), d = diario(), hech = hechosHoy(dia), rch = racha(d, dia);
      const faltan = p.fecha ? diasEntre(dia, p.fecha) : null;
      $("hoy-hero").innerHTML = (faltan != null && faltan >= 0
        ? '<div class="countdown"><b>' + faltan + '</b><span>' + (faltan === 1 ? "día" : "días") + ' para el MIR</span></div>'
        : '<h2 class="page-title">Tu MIR, día por día</h2>') +
        '<p class="page-sub">Meta: <b>' + esc(espNombre(p.esp)) + '</b> · objetivo referencial ' + esc(objTxt(p)) + ' · <button type="button" class="link-gold" data-go-ajustes="1" style="min-height:0;padding:0">cambiar</button></p>';
      const agg = agregar(D, resp()), debil = puntoDebil(agg), venc = vencidas(D, dia), activo = simGuardado();
      let h = "";
      if (D.errores.length) h += '<div class="alert danger"><b>Algunos bancos no cargaron.</b><ul>' + D.errores.map((e) => "<li>" + esc(e) + "</li>").join("") + "</ul></div>";
      if (activo) h += '<button type="button" class="hero-card" data-reanudar="1"><span class="tag tag-gold">Simulacro en pausa</span><span class="hero-title">' + esc(activo.titulo) + '</span><span class="hero-desc">' + Object.keys(activo.resp).length + " de " + activo.items.length + " respondidas · quedan " + reloj(activo.durMs - activo.usadoMs) + '</span></button>';
      const ses = leerSesion();
      h += '<button type="button" class="ra-start" id="btn-estudiar"><b>Estudiar ahora</b><span>' + (venc ? plural(venc, "perla vencida", "perlas vencidas") + " por repasar" : "10 preguntas mezcladas con explicación") + "</span></button>";
      if (ses) { const sx = sesionTxt(ses); h += '<button type="button" class="ra-cont" data-continuar="1"><span class="ra-cont-main"><span class="ra-cont-k">Continuar donde me quedé</span><span class="ra-cont-t">' + esc(sx.t) + '</span><span class="ra-cont-s">' + esc(sx.s) + '</span></span><svg class="ic gold"><use href="#i-right"/></svg></button>'; }
      h += '<div class="kpi-grid"><div class="kpi-card"><span class="q-meta">RACHA</span><span class="kpi-num">' + rch + '</span><span class="kpi-lbl">' + (rch === 1 ? "día seguido" : "días seguidos") + '</span></div>' +
        '<div class="kpi-card" style="width:100%"><span class="q-meta">HOY</span><span class="kpi-num">' + hech + '<small style="font-size:14px;color:var(--muted)"> / ' + p.meta + '</small></span><span class="kpi-lbl">preguntas + tarjetas</span></div></div>' +
        '<div class="bar" aria-label="Avance de la meta diaria"><i style="width:' + Math.min(100, pct(hech, p.meta)) + '%"></i></div>';
      h += '<div class="mini-label">Acciones rápidas</div>';
      h += '<button type="button" class="action" data-accion="bloque"><span class="a-ico"><svg class="ic"><use href="#i-zap"/></svg></span><span class="a-main"><span class="a-title">Bloque rápido · 10 preguntas</span><span class="a-sub">Casos clínicos mezclados, con retroalimentación. Ideal en traslados.</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      h += '<button type="button" class="action" data-accion="srs"><span class="a-ico"><svg class="ic"><use href="#i-layers"/></svg></span><span class="a-main"><span class="a-title">Repaso pendiente hoy · ' + plural(venc, "tarjeta vencida", "tarjetas vencidas") + '</span><span class="a-sub">' + (venc ? "Repásalas antes de que se te olviden." : "Al día. Puedes aprender perlas nuevas.") + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      h += '<button type="button" class="action" data-accion="debil"' + (debil ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-target"/></svg></span><span class="a-main"><span class="a-title">Atacar tu punto débil</span><span class="a-sub">' + (debil ? esc((debil.subtema || BNOM[debil.bucket]) + " · " + debil.p + " % de aciertos") : "Responde al menos 3 preguntas de un tema para detectarlo.") + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      const sims = lsGet(KE("sims"), []);
      if (Array.isArray(sims) && sims.length) {
        const u = sims[sims.length - 1];
        h += '<div class="card" style="margin-top:14px"><div class="card-head"><h3>Último simulacro</h3><span class="badge ' + (valorMeta(u, p) >= p.objMin ? "ok" : "warn") + '">' + u.netas + ' netas</span></div><p class="cfg-help">' + esc(u.titulo) + " · " + u.fecha + " · " + plural(u.total, "pregunta", "preguntas") + " · " + u.score + " % de aciertos</p></div>";
      }
      h += '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " preguntas y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";
      $("hoy-body").innerHTML = h;
    }

''')

# =====================================================================================
# 6. Sesión de estudio (textos y referencia)
# =====================================================================================
h = rep(h, "No hay reactivos con esos filtros.", "No hay preguntas con esos filtros.", 1)
h = entre(h, "    function vinetaHtml(c, extra) {", "    function drawEstudio() {",
r'''    function vinetaHtml(c, extra) {
      return '<div class="vineta"><div class="tags"><span class="tag tag-gold">' + esc(BCORTO[bucketDe(c)]) + '</span><span class="tag">' + esc(asigNom(c.asignatura)) + '</span><span class="tag">' + esc(c.subtema) + "</span>" + (extra || "") + "</div>" + esc(c.vineta) + "</div>";
    }
''')
h = rep(h, 'left: "Reactivo " + (R.i + 1) + " de " + R.items.length,', 'left: "Pregunta " + (R.i + 1) + " de " + R.items.length,', 1)
h = rep(h, 'sel == null ? "Sin respuesta." : "Incorrecto."', 'sel == null ? "En blanco." : "Incorrecto."', 1)
h = rep(h, '"</ul><h4>Referencia</h4><p>" + rich(c.gpc_ref) + (c.nom_ref ? "<br>" + rich(c.nom_ref) : "") + "</p>";', '"</ul><h4>Referencia</h4><p>" + rich(c.guia_ref) + "</p>";', 1)
h = rep(h, '''      const m = /^\\/apps\\/([a-z]+)\\/$/.exec(c.enlace_assist || "");
      if (m) h += '<a class="assist-link" href="../' + m[1] + '/">Abrir ' + esc(ASSIST_NOM[m[1]] || m[1]) + ' <svg class="ic"><use href="#i-arrow"/></svg></a>';
''', "", 1)
h = rep(h, 'Seguir con 10 reactivos</button>', 'Seguir con 10 preguntas</button>', 1)

# =====================================================================================
# 7. Simulacro (modo examen MIR)
# =====================================================================================
h = entre(h, "    function renderSim() {", "    /* ================= Pestaña Casos ================= */",
r'''    function renderSim() {
      const D = S.D; if (!D) return;
      const activo = simGuardado();
      let h = "";
      if (activo) h += '<button type="button" class="hero-card" data-reanudar="1" style="margin-top:0"><span class="tag tag-gold">En pausa</span><span class="hero-title">Reanudar: ' + esc(activo.titulo) + '</span><span class="hero-desc">' + Object.keys(activo.resp).length + " de " + activo.items.length + " respondidas · quedan " + reloj(activo.durMs - activo.usadoMs) + "</span></button>";
      const card = (modo, desc) => { const M = MODOS[modo], disp = disponibles(D, modo); return '<button type="button" class="action" data-modo="' + modo + '"' + (disp ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-' + (M.f ? "target" : "clock") + '"/></svg></span><span class="a-main"><span class="a-title">' + esc(M.titulo) + '</span><span class="a-sub">' + esc(desc) + " · banco: " + Math.min(disp, M.n) + " de " + M.n + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>'; };
      h += '<div class="mini-label">Modos de examen</div>' + card("completo", "210 preguntas (200 + 10 de reserva) · 4 h 30 min · ~45 % Med, 15 % Cx, 15 % Prev, 10 % Pedi, 10 % GyO, 5 % Psiq") + card("medio", "105 preguntas · 2 h 15 min") + card("mini", "50 preguntas · 64 min");
      h += '<div class="mini-label">Especiales</div>' + card("errores", "Solo las preguntas que fallaste") + card("prev", "Solo el área de preventiva y bioestadística");
      h += '<div class="alert info">Puntuación del MIR: acierto +3, error −1, en blanco 0. Netas = aciertos − errores/3. Con 4 opciones, contestar al azar vale 0 en promedio; si logras descartar una opción, ya conviene arriesgar.</div>';
      const sims = lsGet(KE("sims"), []);
      if (Array.isArray(sims) && sims.length) {
        h += '<div class="mini-label">Historial</div><div class="card"><div class="tabla-wrap"><table class="tabla"><thead><tr><th>Fecha</th><th>Modo</th><th class="num">Preguntas</th><th class="num">Netas</th></tr></thead><tbody>' +
          sims.slice(-8).reverse().map((s) => "<tr><td>" + esc(s.fecha) + "</td><td>" + esc(s.titulo) + '</td><td class="num">' + s.total + '</td><td class="num"><b>' + s.netas + "</b></td></tr>").join("") + "</tbody></table></div>";
        if (lsGet(KE("sim_ultimo"), null)) h += '<div class="btn-stack"><button type="button" class="btn btn-secondary" data-revisar="1">Revisar el último simulacro</button></div>';
        h += "</div>";
      }
      $("sim-body").innerHTML = h;
    }
    function configurarSim(modo) {
      const D = S.D, M = MODOS[modo];
      if (simGuardado()) { openSheet("Ya tienes un simulacro en pausa", '<p class="cfg-help">Termínalo o descártalo antes de iniciar otro.</p>', [{ label: "Reanudar el simulacro", cls: "btn-primary", fn: reanudar }, { label: "Descartar el simulacro en pausa", cls: "btn-danger", fn: () => { store.removeItem(KE("sim_activo")); renderSim(); toast("Simulacro descartado."); } }, { label: "Cancelar", cls: "btn-secondary" }]); return; }
      const disp = Math.min(disponibles(D, modo), M.n), minDef = Math.max(5, Math.round((disp * MIR_CFG.segPorReactivo) / 60));
      openSheet(M.titulo, (disp < M.n ? '<div class="alert warn" style="margin-top:0">El banco actual tiene ' + disp + " preguntas para este modo (de " + M.n + "). El simulacro usará las " + disp + " disponibles con el mismo ritmo de ~77 s por pregunta.</div>" : "") +
        '<label class="field" style="margin-top:12px">Tiempo total (minutos)<input type="number" id="sim-min" min="5" max="600" step="5" value="' + minDef + '" inputmode="numeric" /></label>' +
        '<p class="cfg-help" style="margin-top:8px">Sin retroalimentación hasta terminar. Acierto +3, error −1, en blanco 0: puedes «Dejar en blanco» una pregunta y marcar «Duda» para ver al final si te convino arriesgar. Puedes pausar y volver después: el reloj solo corre con la app abierta.' + (modo === "completo" && disp > RESERVA_DESDE ? " Las preguntas 201–210 son de reserva y no cuentan." : "") + "</p>",
        [{ label: "Iniciar simulacro", cls: "btn-primary", fn: () => {
          const v = Number(($("sim-min") || {}).value); const minutos = Number.isFinite(v) && v >= 5 && v <= 600 ? v : minDef;
          const items = armarSimulacro(D, modo, disp);
          if (!items.length) { toast("No hay preguntas para este modo."); return; }
          S.sim = nuevoSim(modo, items, minutos); guardarSim(); abrirSim();
        } }, { label: "Cancelar", cls: "btn-secondary" }]);
    }
    function reanudar() { const s = simGuardado(); if (!s) { toast("No hay simulacro en pausa."); return; } s.pausa = false; S.sim = s; abrirSim(); }
    function abrirSim() {
      S.run = { kind: "sim" }; S.tab = "run";
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === "tab-run"));
      document.querySelectorAll(".nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === "sim"));
      drawSim(); iniciarReloj(); window.scrollTo(0, 0);
    }
    function iniciarReloj() { pararReloj(); S.last = Date.now(); S.timer = setInterval(tick, 1000); }
    function pararReloj() { if (S.timer) clearInterval(S.timer); S.timer = null; }
    function tick() {
      const sim = S.sim, now = Date.now();
      if (!sim || sim.pausa || document.hidden) { S.last = now; return; }
      const fin = avanzarTiempo(sim, now - S.last); S.last = now;
      if (fin) { finalizarSim(true); return; }
      const el = $("sim-clock"); if (el) { const rest = sim.durMs - sim.usadoMs; el.textContent = reloj(rest); el.classList.toggle("low", rest < 5 * 60000); }
      tick.n = (tick.n || 0) + 1; if (tick.n % 5 === 0) guardarSim();
    }
    function drawSim() {
      const sim = S.sim, box = $("run-body"); if (!sim) return;
      const rest = sim.durMs - sim.usadoMs, total = sim.items.length, enReserva = sim.modo === "completo" && sim.i >= RESERVA_DESDE;
      let h = '<div class="exam-run"><div class="exam-bar"><span>' + (sim.i + 1) + " / " + total + (enReserva ? " · Reserva" : "") + '</span><span class="clock' + (rest < 5 * 60000 ? " low" : "") + '" id="sim-clock">' + reloj(rest) + '</span><button type="button" class="hbtn hbtn-round" data-sx="pausa" aria-label="Pausar"><svg class="ic"><use href="#i-pause"/></svg></button></div>';
      if (sim.pausa) {
        box.innerHTML = h + '<div class="card" style="text-align:center"><h3 style="font-size:20px;font-weight:800">Simulacro en pausa</h3><p class="cfg-help">El reloj está detenido y el contenido oculto. Respondidas: ' + Object.keys(sim.resp).length + " de " + sim.items.length + '.</p><div class="btn-stack"><button type="button" class="btn btn-primary" data-sx="reanudar"><svg class="ic"><use href="#i-play"/></svg>Reanudar</button><button type="button" class="btn btn-secondary" data-sx="salir">Salir (se guarda)</button></div></div></div>';
        return;
      }
      const it = sim.items[sim.i], e = S.D.rx[it.rid];
      if (!e) { box.innerHTML = h + '<div class="alert danger">Esta pregunta ya no existe en el banco. Avanza a la siguiente.</div><div class="btn-duo"><button type="button" class="btn btn-secondary" data-sx="prev">Anterior</button><button type="button" class="btn btn-primary" data-sx="next">Siguiente</button></div></div>'; return; }
      const sel = sim.resp[sim.i], duda = !!sim.flags[sim.i];
      h += vinetaHtml(e.c) + '<div class="card" style="margin-top:12px"><div class="q-meta">PREGUNTA ' + (e.n + 1) + " DE " + e.c.reactivos.length + ' DEL CASO' + (enReserva ? " · RESERVA (NO CUENTA)" : "") + '</div><div class="q-ask">' + esc(e.r.pregunta) + "</div>";
      e.r.opciones.forEach((o, j) => { h += '<button type="button" class="opt' + (sel === j ? " sel" : "") + '" data-sop="' + j + '"><b>' + LETRAS[j] + "</b><span>" + esc(o) + "</span></button>"; });
      h += '</div><div class="btn-trio"><button type="button" class="btn btn-secondary" data-sx="prev"' + (sim.i <= 0 ? " disabled" : "") + ' aria-label="Anterior"><svg class="ic"><use href="#i-left"/></svg></button><button type="button" class="btn btn-secondary' + (duda ? " flag-on" : "") + '" data-sx="flag" aria-pressed="' + duda + '"><svg class="ic"><use href="#i-flag"/></svg>' + "Duda" + '</button><button type="button" class="btn btn-primary" data-sx="next"' + (sim.i + 1 >= total ? "" : ' aria-label="Siguiente"') + '>' + (sim.i + 1 >= total ? "Terminar" : '<svg class="ic"><use href="#i-right"/></svg>') + "</button></div>";
      h += '<div class="btn-duo"><button type="button" class="btn btn-secondary" data-sx="blanco"' + (sel == null ? " disabled" : "") + '>Dejar en blanco</button><button type="button" class="btn btn-secondary" data-sx="mapa"><svg class="ic"><use href="#i-grid"/></svg>Mapa</button></div>';
      h += '<div class="btn-stack" style="margin-top:10px"><button type="button" class="btn btn-danger" data-sx="terminar">Terminar</button></div>';
      h += '<div class="bar"><i style="width:' + pct(Object.keys(sim.resp).length, sim.items.length) + '%"></i></div></div>';
      box.innerHTML = h;
    }
    function simAccion(a) {
      const sim = S.sim; if (!sim) return;
      const fin = sim.items.length;
      if (a === "pausa") { sim.pausa = true; guardarSim(); drawSim(); return; }
      if (a === "reanudar") { sim.pausa = false; S.last = Date.now(); drawSim(); return; }
      if (a === "salir") { go("sim"); toast("Simulacro guardado en pausa."); return; }
      if (a === "flag") { if (sim.flags[sim.i]) delete sim.flags[sim.i]; else sim.flags[sim.i] = true; guardarSim(); drawSim(); return; }
      if (a === "blanco") { if (dejarEnBlanco(sim, sim.i)) { guardarSim(); drawSim(); toast("Pregunta en blanco: 0 puntos."); } return; }
      if (a === "prev") { if (sim.i > 0) sim.i--; guardarSim(); drawSim(); window.scrollTo(0, 0); return; }
      if (a === "next") {
        if (sim.i + 1 < fin) { sim.i++; guardarSim(); drawSim(); window.scrollTo(0, 0); return; }
        confirmarTerminar(); return;
      }
      if (a === "terminar") { confirmarTerminar(); return; }
      if (a === "mapa") {
        let g = '<div class="qmap">';
        for (let k = 0; k < fin; k++) g += '<button type="button" class="' + (sim.resp[k] != null ? "resp " : "") + (sim.flags[k] ? "flag " : "") + (k === sim.i ? "cur" : "") + '" data-ir="' + k + '">' + (k + 1) + "</button>";
        openSheet("Mapa del simulacro", '<p class="cfg-help" style="margin-top:0">Dorado: respondida · línea roja: con duda.' + (sim.modo === "completo" && fin > RESERVA_DESDE ? " Desde la 201 son de reserva." : "") + "</p>" + g + "</div>", [{ label: "Cerrar", cls: "btn-secondary" }]);
        $("sheet-body").querySelectorAll("[data-ir]").forEach((b) => b.addEventListener("click", () => { sim.i = Number(b.dataset.ir); guardarSim(); closeSheet(); drawSim(); window.scrollTo(0, 0); }));
      }
    }
    function confirmarTerminar() {
      const sim = S.sim, lim = limiteContado(sim), sinR = Array.from({ length: lim }, (_, k) => k).filter((k) => sim.resp[k] == null).length, fl = Object.keys(sim.flags).length;
      openSheet("¿Terminar el simulacro?", '<p class="cfg-help">' + (sinR ? "Te faltan " + plural(sinR, "pregunta", "preguntas") + " sin responder (cuentan en blanco: 0 puntos, no restan). " : "Respondiste todas las preguntas. ") + (fl ? "Tienes " + plural(fl, "pregunta marcada", "preguntas marcadas") + " con duda." : "") + "</p>", [
        { label: "Terminar y calificar", cls: "btn-primary", fn: () => finalizarSim(false) },
        { label: "Seguir respondiendo", cls: "btn-secondary" }
      ]);
    }
    function finalizarSim(porTiempo) {
      const sim = S.sim; if (!sim) return;
      pararReloj();
      const res = calificar(sim, S.D), dia = hoy();
      sim.items.forEach((it, k) => { const e = S.D.rx[it.rid]; if (e && sim.resp[k] != null) registrar(it.rid, sim.resp[k] === e.r.correcta, dia); });
      const sims = lsGet(KE("sims"), []); const lista = Array.isArray(sims) ? sims : [];
      const porPct = {}; BUCKETS.forEach((b) => { porPct[b] = res.por[b].n ? pct(res.por[b].ok, res.por[b].n) : null; });
      lista.push({ fecha: dia, modo: sim.modo, titulo: sim.titulo, total: res.total, score: res.score, netas: res.netas, puntos: res.puntos, max: res.max, por: porPct, fatiga: res.fatiga, tProm: res.tPromSeg });
      lsSet(KE("sims"), lista.slice(-30));
      lsSet(KE("sim_ultimo"), { titulo: sim.titulo, fecha: dia, items: sim.items, resp: sim.resp, flags: sim.flags, res });
      store.removeItem(KE("sim_activo"));
      S.sim = null; S.review = "incorrectas";
      if (porTiempo) toast("Se acabó el tiempo: simulacro calificado.");
      mostrarResultado();
    }
    function mostrarResultado() {
      const u = lsGet(KE("sim_ultimo"), null); if (!u || !u.res) { go("sim"); return; }
      S.run = { kind: "resultado" }; S.tab = "run";
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === "tab-run"));
      const res = u.res, p = perfil(), val = valorMeta({ netas: res.netas, total: res.total, score: res.score }, p);
      const celda = (n, v, s) => '<div class="heat-cell"><span class="h-name">' + n + "</span><b>" + v + "</b><span>" + s + "</span></div>";
      let h = '<button type="button" class="back" data-volver-sim="1"><svg class="ic"><use href="#i-left"/></svg>Simulacros</button>';
      h += '<div class="card" style="text-align:center;margin-top:6px"><span class="tag tag-gold">' + esc(u.titulo) + '</span><div class="score" style="margin-top:12px">' + res.netas + '</div><p class="cfg-help">netas (aciertos − errores/3) · objetivo ' + esc(objTxt(p)) + (p.objTipo === "netas" && res.total !== 200 ? " · proyectadas a 200: " + proyectarNetas(res.netas, res.total) : "") + '</p><div class="tags" style="justify-content:center">' +
        '<span class="badge ' + (val >= p.objMin ? "ok" : "warn") + '">' + (val >= p.objMax ? "Arriba de tu meta" : val >= p.objMin ? "Dentro de tu meta" : "Debajo de tu meta") + '</span><span class="badge">' + res.tPromSeg + ' s por pregunta</span><span class="badge">' + plural(res.marcadas, "duda", "dudas") + "</span></div></div>";
      h += '<div class="card"><div class="card-head"><h3>Resultado</h3></div><div class="heat">' + celda("Aciertos", res.correctas, "+3 cada uno") + celda("Errores", res.errores, "−1 cada uno") + celda("En blanco", res.blanco, "0 puntos") + celda("Puntos", res.puntos, "de " + res.max + " posibles") + celda("% de aciertos", res.score + " %", res.correctas + " de " + res.total) + "</div></div>";
      if (res.reserva && res.reserva.n) h += '<div class="card"><div class="card-head"><h3>Reserva (no cuentan)</h3><span class="badge">' + res.reserva.n + ' preguntas</span></div><p class="cfg-help">Las preguntas 201–210 solo sustituyen a las que se anulen y no suman a tu nota. Aquí: ' + res.reserva.aciertos + " aciertos, " + res.reserva.errores + " errores y " + res.reserva.blanco + " en blanco.</p></div>";
      h += '<div class="card"><div class="card-head"><h3>¿Te convino arriesgar?</h3></div><p class="cfg-help">' + esc(riesgoTxt(res.riesgo || { n: 0 })) + "</p></div>";
      h += '<div class="card"><div class="card-head"><h3>Por área</h3></div><div class="heat">' + BUCKETS.filter((b) => res.por[b].n).map((b) => { const s = semaforo(res.por[b].ok, res.por[b].n); return '<div class="heat-cell ' + s + '"><span class="h-name">' + esc(BNOM[b]) + "</span><b>" + pct(res.por[b].ok, res.por[b].n) + " %</b><span>" + res.por[b].ok + " aciertos · " + res.por[b].err + " errores · " + res.por[b].blanco + " en blanco</span></div>"; }).join("") + "</div></div>";
      const asigs = Object.keys(res.asig || {}).map((k) => Object.assign({ k }, res.asig[k])).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n);
      h += '<div class="card"><div class="card-head"><h3>Por asignatura</h3></div><div class="tabla-wrap"><table class="tabla"><thead><tr><th></th><th>Asignatura</th><th class="num">Aciertos</th><th class="num">Preguntas</th></tr></thead><tbody>' + asigs.map((a) => { const c = semaforo(a.ok, a.n); return '<tr><td><span class="dot ' + (c === "rojo" ? "mal" : c === "ambar" ? "parcial" : "ok") + '"></span></td><td>' + esc(asigNom(a.k)) + '</td><td class="num"><b>' + pct(a.ok, a.n) + ' %</b></td><td class="num">' + a.n + "</td></tr>"; }).join("") + "</tbody></table></div></div>";
      h += '<div class="card"><div class="card-head"><h3>Curva de fatiga</h3></div><p class="cfg-help">Aciertos por cuartil del examen (en orden de aparición). Si cae al final, entrena resistencia con simulacros más largos.</p>' + svgFatiga(res.fatiga) + "</div>";
      h += '<div class="card"><div class="card-head"><h3>Revisión</h3></div><div class="chips">' + [["incorrectas", "Errores y en blanco"], ["marcadas", "Con duda"], ["todas", "Todas"]].map(([k, l]) => '<button type="button" class="chip' + (S.review === k ? " on" : "") + '" data-review="' + k + '">' + l + "</button>").join("") + '</div><div id="review-list"></div></div>';
      $("run-body").innerHTML = h; drawReview(u); window.scrollTo(0, 0); updateHeader();
    }
    function drawReview(u) {
      const box = $("review-list"); if (!box) return;
      const lista = u.items.map((it, k) => ({ it, k, e: S.D.rx[it.rid] })).filter((x) => x.e).filter((x) => S.review === "todas" || (S.review === "marcadas" ? u.flags[x.k] : u.resp[x.k] !== x.e.r.correcta));
      if (!lista.length) { box.innerHTML = '<p class="cfg-help">Nada que mostrar con este filtro.</p>'; return; }
      box.innerHTML = lista.slice(0, 60).map((x) => {
        const r = x.e.r, s = u.resp[x.k], reserva = u.res && x.k >= u.res.total;
        return '<div class="card" style="background:var(--tint-1);margin-top:10px"><div class="q-meta">PREGUNTA ' + (x.k + 1) + (reserva ? " · RESERVA (NO CUENTA)" : "") + (u.flags[x.k] ? " · CON DUDA" : "") + (s == null ? " · EN BLANCO" : "") + '</div><details class="vin-det"><summary>Ver viñeta · ' + esc(x.e.c.subtema) + '</summary><p class="cfg-help">' + esc(x.e.c.vineta) + '</p></details><div class="q-ask">' + esc(r.pregunta) + "</div>" +
          r.opciones.map((o, j) => '<div class="opt' + (j === r.correcta ? " ok" : j === s ? " bad" : "") + '"><b>' + LETRAS[j] + "</b><span>" + esc(o) + "</span></div>").join("") + feedbackHtml(x.e.c, r, s) + "</div>";
      }).join("") + (lista.length > 60 ? '<p class="cfg-help">Se muestran las primeras 60.</p>' : "");
    }
    function svgFatiga(f) {
      const W = 320, H = 130, bw = 54, gap = (W - 30 - 4 * bw) / 3;
      let s = '<svg class="chart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Curva de fatiga por cuartil">';
      [0, 50, 100].forEach((y) => { const yy = 10 + (100 - y) * 0.9; s += '<line x1="28" x2="' + W + '" y1="' + yy + '" y2="' + yy + '" stroke="var(--line-2)" stroke-width="1"/><text x="0" y="' + (yy + 3) + '">' + y + "</text>"; });
      f.forEach((v, i) => { const x = 30 + i * (bw + gap), hgt = v == null ? 0 : v * 0.9; s += '<rect x="' + x + '" y="' + (100 - hgt + 10) + '" width="' + bw + '" height="' + hgt + '" rx="6" fill="var(--gold)" opacity="' + (v == null ? 0.2 : 0.85) + '"/><text x="' + (x + bw / 2 - 8) + '" y="' + (H - 6) + '">Q' + (i + 1) + "</text>" + (v != null ? '<text x="' + (x + bw / 2 - 10) + '" y="' + (100 - hgt + 6) + '">' + v + "%</text>" : ""); });
      return s + "</svg>";
    }

''')

# =====================================================================================
# 8. Casos y Diagnóstico
# =====================================================================================
h = entre(h, '    const ETQ = [["gpc", "Solo GPC/NOM"]', "    /* ================= Pestaña Perlas ================= */",
r'''    const ETQ = [["alto", "Alto rendimiento"], ["urg", "Urgencias"], ["errores", "Solo mis errores"], ["noResueltos", "No resueltos"]];
    function renderCasos() {
      const D = S.D; if (!D) return;
      const R = resp();
      $("f-area").innerHTML = [["todas", "Todas"]].concat(BUCKETS.map((b) => [b, BCORTO[b]])).map(([k, l]) => '<button type="button" class="chip' + (S.fT === k ? " on" : "") + '" data-ft="' + k + '">' + l + "</button>").join("");
      $("f-etq").innerHTML = ETQ.map(([k, l]) => '<button type="button" class="chip' + (S.fE[k] ? " on" : "") + '" data-fe="' + k + '" aria-pressed="' + !!S.fE[k] + '">' + l + "</button>").join("");
      const casos = filtrarCasos(D, Object.assign({ area: S.fT }, S.fE), R);
      const nR = casos.reduce((a, c) => a + c.reactivos.length, 0);
      let h = '<div class="btn-stack" style="margin-top:4px"><button type="button" class="btn btn-primary" data-practicar="1"' + (casos.length ? "" : " disabled") + ">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "pregunta", "preguntas") + "</button></div>";
      if (!casos.length) h += '<div class="alert">Ningún caso coincide con estos filtros.</div>';
      h += '<div style="margin-top:12px">' + casos.map((c) => {
        const hechos = c.reactivos.filter((r) => R[r.id]).length, malos = c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).length;
        const dot = !hechos ? "" : malos ? (malos === hechos ? " mal" : " parcial") : hechos === c.reactivos.length ? " ok" : " parcial";
        return '<button type="button" class="topic" data-caso="' + esc(c.id) + '"><span class="dot' + dot + '"></span><span class="topic-main"><span class="topic-title">' + esc(c.subtema) + '</span><span class="topic-sub">' + esc(BCORTO[bucketDe(c)]) + " · " + esc(asigNom(c.asignatura)) + " · " + plural(c.reactivos.length, "pregunta", "preguntas") + (hechos ? " · " + hechos + " resueltas" : "") + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      }).join("") + "</div>";
      $("casos-body").innerHTML = h;
    }

''')
h = rep(h, 'startEstudio(itemsDeCasos(filtrarCasos(S.D, Object.assign({ troncal: S.fT }, S.fE), resp())), "Casos filtrados", "casos");', 'startEstudio(itemsDeCasos(filtrarCasos(S.D, Object.assign({ area: S.fT }, S.fE), resp())), "Casos filtrados", "casos");', 1)

h = entre(h, "    function renderDiag() {", "    /* ---------- Respaldo cifrado",
r'''    function renderDiag() {
      $("diag-seg").querySelectorAll("button").forEach((b) => b.classList.toggle("on", b.dataset.dseg === S.dseg));
      $("diag-brecha").classList.toggle("hidden", S.dseg !== "brecha");
      $("diag-ajustes").classList.toggle("hidden", S.dseg !== "ajustes");
      if (S.dseg === "ajustes") { renderAjustes(); return; }
      const D = S.D; if (!D) return;
      const agg = agregar(D, resp()), p = perfil();
      const filaDot = (c) => '<span class="dot ' + (c === "rojo" ? "mal" : c === "ambar" ? "parcial" : "ok") + '"></span>';
      let h = '<div class="card"><div class="card-head"><h3>Por área</h3></div><div class="heat">' + BUCKETS.map((b) => { const t = agg.areas[b], s = semaforo(t.ok, t.n); return '<div class="heat-cell ' + (s || "") + '"><span class="h-name">' + esc(BNOM[b]) + "</span><b>" + (t.n ? pct(t.ok, t.n) + " %" : "—") + "</b><span>" + plural(t.u, "pregunta resuelta", "preguntas resueltas") + "</span></div>"; }).join("") + '</div><p class="ref-text">Semáforo: rojo &lt; 60 % · ámbar 60–74 % · verde ≥ 75 %. Se calcula con todos tus intentos (casos y simulacros).</p></div>';
      h += '<div class="card"><div class="card-head"><h3>Por asignatura</h3></div>' + (agg.asignaturas.length ? '<div class="tabla-wrap"><table class="tabla"><thead><tr><th></th><th>Asignatura</th><th class="num">Aciertos</th><th class="num">Intentos</th></tr></thead><tbody>' + agg.asignaturas.map((a) => '<tr><td>' + filaDot(semaforo(a.ok, a.n)) + '</td><td>' + esc(asigNom(a.asignatura)) + '<br><small style="color:var(--muted)">' + esc(BCORTO[a.bucket]) + '</small></td><td class="num"><b>' + pct(a.ok, a.n) + ' %</b></td><td class="num">' + a.n + "</td></tr>").join("") + "</tbody></table></div>" : '<p class="cfg-help">Aún no hay respuestas. Empieza con un bloque rápido o un mini-simulacro.</p>') + "</div>";
      h += '<div class="card"><div class="card-head"><h3>Por subtema</h3></div>' + (agg.subtemas.length ? '<div class="tabla-wrap"><table class="tabla"><thead><tr><th></th><th>Subtema</th><th class="num">Aciertos</th><th class="num">Intentos</th></tr></thead><tbody>' + agg.subtemas.map((s) => '<tr><td>' + filaDot(semaforo(s.ok, s.n)) + '</td><td>' + esc(s.subtema) + '<br><small style="color:var(--muted)">' + esc(BCORTO[s.bucket]) + '</small></td><td class="num"><b>' + pct(s.ok, s.n) + ' %</b></td><td class="num">' + s.n + "</td></tr>").join("") + "</tbody></table></div>" : '<p class="cfg-help">Aún no hay respuestas.</p>') + "</div>";
      const sims = (lsGet(KE("sims"), []) || []).slice(-10);
      h += '<div class="card"><div class="card-head"><h3>Simulacros vs. tu meta</h3><span class="badge gold">' + esc(espNombre(p.esp)) + '</span></div>' + (sims.length ? svgEvolucion(sims, p) : '<p class="cfg-help">Haz tu primer simulacro para ver la evolución frente a tu objetivo (' + esc(objTxt(p)) + ").</p>") + "</div>";
      $("diag-brecha").innerHTML = h;
    }
    function svgEvolucion(sims, p) {
      const TOP = p.objTipo === "netas" ? 200 : 100, val = (m) => Math.max(0, Math.min(TOP, valorMeta(m, p)));
      const W = 330, H = 170, x0 = 34, x1 = W - 10, y = (v) => 10 + (TOP - v) * (130 / TOP), n = sims.length;
      const xs = (i) => (n === 1 ? (x0 + x1) / 2 : x0 + (i * (x1 - x0)) / (n - 1));
      let s = '<svg class="chart" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Evolución de simulacros frente a la meta">';
      s += '<rect x="' + x0 + '" y="' + y(p.objMax) + '" width="' + (x1 - x0) + '" height="' + Math.max(1, y(p.objMin) - y(p.objMax)) + '" fill="var(--gold)" opacity="0.14"/>';
      [0, 0.25, 0.5, 0.75, 1].forEach((f) => { const v = TOP * f; s += '<line x1="' + x0 + '" x2="' + x1 + '" y1="' + y(v) + '" y2="' + y(v) + '" stroke="var(--line-2)" stroke-width="1"/><text x="0" y="' + (y(v) + 3) + '">' + v + "</text>"; });
      s += '<polyline fill="none" stroke="var(--gold)" stroke-width="2.5" stroke-linejoin="round" points="' + sims.map((m, i) => xs(i) + "," + y(val(m))).join(" ") + '"/>';
      sims.forEach((m, i) => { s += '<circle cx="' + xs(i) + '" cy="' + y(val(m)) + '" r="4" fill="var(--gold)"/>'; });
      const u = sims[n - 1];
      s += '<text x="' + Math.min(xs(n - 1) - 12, W - 40) + '" y="' + (y(val(u)) - 8) + '" style="font-weight:700">' + val(u) + "</text></svg>";
      return s + '<p class="ref-text">' + (p.objTipo === "netas" ? "Netas proyectadas a 200 preguntas. " : "% de aciertos. ") + "Banda dorada: tu rango objetivo " + esc(objTxt(p)) + " (referencial). Últimos " + n + " simulacros.</p>";
    }
    function ajustarTope() { const t = $("p-tipo").value === "pct" ? 100 : 200; $("p-min").max = t; $("p-max").max = t; }
    function renderAjustes() {
      const p = perfil();
      $("p-fecha").value = p.fecha; $("p-meta").value = p.meta; $("p-tipo").value = p.objTipo; $("p-min").value = p.objMin; $("p-max").value = p.objMax; ajustarTope();
      $("p-esp").innerHTML = ESPECIALIDADES.map(([k, l]) => '<option value="' + k + '"' + (k === p.esp ? " selected" : "") + ">" + esc(l) + "</option>").join("");
    }
    function guardarPerfil() {
      const tipo = $("p-tipo").value === "pct" ? "pct" : "netas", tope = tipo === "netas" ? 200 : 100, min = Number($("p-min").value), max = Number($("p-max").value);
      if (!(min >= 0 && min <= tope && max >= 0 && max <= tope)) { toast("El objetivo va de 0 a " + tope + "."); return; }
      lsSet(KE("perfil"), { fecha: $("p-fecha").value, esp: $("p-esp").value, objTipo: tipo, objMin: Math.min(min, max), objMax: Math.max(min, max), meta: Number($("p-meta").value) || 40 });
      updateHeader(); renderAjustes(); toast("Meta guardada.");
    }

''')
h = rep(h, '      $("btn-perfil").addEventListener("click", guardarPerfil);', '      $("btn-perfil").addEventListener("click", guardarPerfil);\n      $("p-tipo").addEventListener("change", ajustarTope);', 1)

# =====================================================================================
# 9. Respaldo, avisos y arranque
# =====================================================================================
h = rep(h, "/* ---------- Respaldo cifrado (solo ra_v1_enarm_*) ---------- */", "/* ---------- Respaldo cifrado (solo ra_v1_mir_*) ---------- */", 1)
h = rep(h, 'const BK_AAD = "enarm-assist-v1", BK_FORMAT = "ra-enarm-backup-v1", BK_ITER = 600000;', 'const BK_AAD = "mir-assist-v1", BK_FORMAT = "ra-mir-backup-v1", BK_ITER = 600000;', 1)
h = rep(h, 'app: "enarm", version:', 'app: "mir", version:', 1)
h = rep(h, "Este archivo no es un respaldo de ENARM Assist.", "Este archivo no es un respaldo de MIR Assist.", 1)
h = rep(h, 'a.download = "enarm-assist-respaldo-" + hoy() + ".json";', 'a.download = "mir-assist-respaldo-" + hoy() + ".ramir";', 1)
h = rep(h, '" de ENARM Assist. Reemplazará tu avance actual de ENARM Assist; las demás apps no se tocan.', '" de MIR Assist. Reemplazará tu avance actual de MIR Assist; las demás apps no se tocan.', 1)
h = rep(h, "perlas propias y meta de ENARM Assist en este teléfono.", "perlas propias y meta de MIR Assist en este móvil.", 1)
h = rep(h, '"Borrar avance de ENARM Assist"', '"Borrar avance de MIR Assist"', 1)
h = rep(h, "Hay contenido o mejoras nuevas de ENARM Assist.", "Hay contenido o mejoras nuevas de MIR Assist.", 1)
h = rep(h, "para guardarla en el teléfono.", "para guardarla en el móvil.", 1)
h = rep(h, "ENARM_CFG", "MIR_CFG", 6)

# Contador de pruebas
h = h.replace("@@N@@", str(N_PRUEBAS))

# =====================================================================================
# 10. Verificación final de restos de ENARM
# =====================================================================================
restos = []
for i, ln in enumerate(h.split("\n"), 1):
    if re.search(r"enarm", ln, re.I):
        if "derivada de ENARM Assist v1.4" in ln:   # comentario de procedencia
            continue
        if "ra_v1_enarm_b" in ln:                   # prueba: el respaldo de MIR descarta las claves de ENARM
            continue
        restos.append((i, ln.strip()[:160]))
if restos:
    sys.exit("FALLA: quedan menciones de ENARM sin justificar:\n" + "\n".join("%d: %s" % r for r in restos))
for pat in ("gpc_ref", "nom_ref", "troncal", "casos_seriados", "idioma", "enlace_assist", "ASSIST_NOM", "esGpcNom", "GPC/NOM", "CENETEC"):
    if pat in h:
        k = [i for i, ln in enumerate(h.split("\n"), 1) if pat in ln]
        sys.exit("FALLA: quedó el residuo %r en las líneas %s" % (pat, k[:6]))
if "@@" in h:
    sys.exit("FALLA: quedó un marcador @@ sin sustituir")
escribir(os.path.join(DST, "index.html"), h)

# =====================================================================================
# 11. sw.js, manifest.json e icon.svg
# =====================================================================================
sw = git_show("apps/enarm/sw.js")
sw = rep(sw, "/* ENARM Assist · Service Worker", "/* MIR Assist · Service Worker", 1)
sw = rep(sw, 'prefijo ("enarm-")', 'prefijo ("mir-")', 1)
sw = rep(sw, 'const CACHE_NAME = "enarm-v1.4";', 'const CACHE_NAME = "mir-v1.0";', 1)
sw = rep(sw, '"./enarm-schema-1.0.js"', '"./mir-schema-1.0.js"', 1)
sw = entre(sw, '  "../../core/ra-ritmo-1.0.js",', "];\n",
'''  "../../core/ra-ritmo-1.0.js",
  "../../core/ra-ds-1.0.css",
  "../../fonts/crimson-pro.woff2",
  "../../fonts/commissioner.woff2",
  "./data/manifest-index.json",
  "./data/med.json",
  "./data/cx.json",
  "./data/pedi.json",
  "./data/gyo.json",
  "./data/psiq.json",
  "./data/prev.json",
  "./data/perlas-es.json"
''')
sw = rep(sw, 'k.startsWith("enarm-")', 'k.startsWith("mir-")', 1)
sw = rep(sw, 'url.pathname.indexOf("/apps/enarm/")', 'url.pathname.indexOf("/apps/mir/")', 1)
if re.search("enarm", sw, re.I):
    sys.exit("FALLA: quedan menciones de enarm en sw.js")
escribir(os.path.join(DST, "sw.js"), sw)

mf = git_show("apps/enarm/manifest.json")
mf = rep(mf, '"name": "ENARM Assist"', '"name": "MIR Assist"', 1)
mf = rep(mf, '"short_name": "ENARM"', '"short_name": "MIR"', 1)
mf = rep(mf, '"description": "Preparación offline para el ENARM: simulacros cronometrados, casos clínicos seriados, perlas con repaso espaciado y diagnóstico de brecha por troncal."',
         '"description": "Preparación offline para el examen MIR: simulacros cronometrados con puntuación +3/−1/0 y netas, casos clínicos, perlas con repaso espaciado y diagnóstico por área y asignatura."', 1)
mf = rep(mf, '"lang": "es-MX"', '"lang": "es-ES"', 1)
if re.search("enarm", mf, re.I):
    sys.exit("FALLA: quedan menciones de enarm en manifest.json")
escribir(os.path.join(DST, "manifest.json"), mf)

ICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="mirBg" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0" stop-color="#27231c"/>
      <stop offset="0.55" stop-color="#141311"/>
      <stop offset="1" stop-color="#0b0b0c"/>
    </linearGradient>
    <radialGradient id="mirGl" cx="0.5" cy="0.4" r="0.62">
      <stop offset="0" stop-color="#d6a540" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#d6a540" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="mirAu" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#f0cf80"/>
      <stop offset="1" stop-color="#b98a2e"/>
    </linearGradient>
  </defs>
  <rect width="512" height="512" rx="112" fill="url(#mirBg)"/>
  <rect width="512" height="512" rx="112" fill="url(#mirGl)"/>
  <g fill="none" stroke="#f6f1e6" stroke-width="22" stroke-linecap="round" stroke-linejoin="round">
    <rect x="112" y="96" width="288" height="320" rx="40"/>
    <rect x="152" y="144" width="40" height="40" rx="10" stroke-width="16"/>
    <rect x="152" y="208" width="40" height="40" rx="10" stroke-width="16"/>
    <rect x="152" y="336" width="40" height="40" rx="10" stroke-width="16"/>
    <path d="M228 164h124M228 228h124M228 356h124" stroke-width="16"/>
  </g>
  <g fill="none" stroke="url(#mirAu)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round">
    <rect x="152" y="272" width="40" height="40" rx="10" fill="url(#mirAu)"/>
    <path d="M228 292h124"/>
  </g>
</svg>
'''
escribir(os.path.join(DST, "icon.svg"), ICON)

print("OK · MIR Assist v1.0 generada en apps/mir/ · %d pruebas" % N_PRUEBAS)
