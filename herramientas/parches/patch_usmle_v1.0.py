# -*- coding: utf-8 -*-
"""USMLE Assist v1.0 — deriva apps/usmle/ de ENARM Assist v1.1 (apps/enarm/, que NO se modifica).

Cambios respecto a ENARM:
  - Formato USMLE 2026 (usmle.org): bloques de 30 min con candado, hasta 20 preguntas por bloque,
    bolsa de descanso (Step 2 CK: 55 min), 4–9 opciones (A–I), sin penalización.
  - Disciplinas del Step 2 CK (med, peds, obgyn, psych, surg) en lugar de troncales; sistema como etiqueta.
  - Esquema usmle-schema 1.0, claves ra_v1_usmle_*, caché usmle-v1.0, respaldo ra-usmle-backup-v1.
  - Viñetas y preguntas en inglés (lang="en"); interfaz en español de México.

Uso: python herramientas/parches/patch_usmle_v1.0.py   (desde la raíz del repo)
Cada reemplazo verifica su conteo exacto y falla si no coincide.
"""
import io, os, re, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(RAIZ, "apps", "enarm")
DST = os.path.join(RAIZ, "apps", "usmle")

def leer(p):
    with io.open(p, encoding="utf-8", newline="") as f:
        return f.read()

def escribir(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)

def rep(s, viejo, nuevo, veces):
    n = s.count(viejo)
    if n != veces:
        sys.exit("FALLA rep: se esperaban %d y hay %d de:\n%s" % (veces, n, viejo[:160]))
    return s.replace(viejo, nuevo)

def entre(s, ini, fin, nuevo):
    """Reemplaza desde `ini` (incluido) hasta `fin` (excluido). Ambos deben aparecer una sola vez."""
    for m in (ini, fin):
        if s.count(m) != 1:
            sys.exit("FALLA entre: marcador %r aparece %d veces" % (m[:80], s.count(m)))
    a, b = s.index(ini), s.index(fin)
    if b <= a:
        sys.exit("FALLA entre: el fin va antes del inicio (%r)" % ini[:60])
    return s[:a] + nuevo + s[b:]

h = leer(os.path.join(SRC, "index.html"))

# ---------------------------------------------------------------- Cabecera y marca
h = rep(h, '<meta name="apple-mobile-web-app-title" content="ENARM Assist" />', '<meta name="apple-mobile-web-app-title" content="USMLE Assist" />', 1)
h = rep(h, "<title>ENARM Assist — Preparación para el ENARM</title>", "<title>USMLE Assist — Preparación para el USMLE</title>", 1)
h = rep(h, 'ENARM Assist v1.1 · Tema "Base44" (Núcleo Resident Assist)', 'USMLE Assist v1.0 · Tema "Base44" (Núcleo Resident Assist) · derivada de ENARM Assist v1.1', 1)
h = rep(h, '<linearGradient id="enBg"', '<linearGradient id="usBg"', 1)
h = rep(h, '<linearGradient id="enAu"', '<linearGradient id="usAu"', 1)
h = rep(h,
  '<symbol id="i-brand" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="url(#enBg)"/><g fill="none" stroke="#f6f1e6" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"><rect x="132" y="120" width="248" height="300" rx="36"/><path d="M200 112h112v40H200z"/><path d="M184 228h56M184 300h56"/></g><g fill="none" stroke="url(#enAu)" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"><path d="m270 232 22 22 44-44"/><path d="m270 304 22 22 44-44"/></g></symbol>',
  '<symbol id="i-brand" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="url(#usBg)"/><g fill="none" stroke="#f6f1e6" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"><rect x="104" y="140" width="208" height="56" rx="18"/><rect x="104" y="228" width="208" height="56" rx="18"/><rect x="104" y="316" width="208" height="56" rx="18"/></g><g fill="none" stroke="url(#usAu)" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"><path d="m338 256 30 30 60-66"/></g></symbol>',
  1)
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.1</span></h1>', '<h1>USMLE Assist <span class="spec-pill" id="ver-pill">v1.0</span></h1>', 1)
h = rep(h, 'title="Días para el ENARM">—</button>', 'title="Días para tu examen">—</button>', 1)

# ---------------------------------------------------------------- Textos de las pestañas (HTML)
h = rep(h, '<p class="page-sub">Entrenamiento cronometrado con distribución ponderada por troncal. Tu avance y el reloj se guardan si cierras la app.</p>',
        '<p class="page-sub">Formato oficial 2026: bloques de 30 minutos; al cerrar un bloque ya no se regresa. Tu avance y el reloj se guardan si cierras la app.</p>', 1)
h = rep(h, '<h2 class="page-title">Casos seriados</h2>', '<h2 class="page-title">Casos clínicos</h2>', 1)
h = rep(h, '<p class="page-sub">Una viñeta, varias preguntas encadenadas: diagnóstico → estudio → tratamiento → complicación. Retroalimentación inmediata.</p>',
        '<p class="page-sub">Viñetas en inglés, como en el examen, con explicación de cada opción y la guía de EE. UU. citada. Retroalimentación inmediata.</p>', 1)
h = rep(h, '<div class="mini-label">Troncal</div>', '<div class="mini-label">Disciplina</div>', 1)
h = rep(h, '<label class="field">Fecha del ENARM', '<label class="field">Fecha de tu examen', 1)
h = rep(h, '<label class="field">Reactivos + tarjetas al día', '<label class="field">Preguntas + tarjetas al día', 1)
h = rep(h, '<label class="field" style="margin-top:12px">Especialidad meta', '<label class="field" style="margin-top:12px">Examen meta', 1)
h = rep(h, '<label class="field">Puntaje objetivo mínimo', '<label class="field">Objetivo mínimo (% de aciertos)', 1)
h = rep(h, '<label class="field">Puntaje objetivo máximo', '<label class="field">Objetivo máximo (% de aciertos)', 1)
h = rep(h, '<p class="cfg-help" style="margin-top:10px">Rango referencial que tú defines (escala 0–100 de aciertos). No es un puntaje de corte oficial: los puntajes de selección cambian cada año y por especialidad.</p>',
        '<p class="cfg-help" style="margin-top:10px">Rango referencial que tú defines (% de aciertos). No equivale a la calificación oficial de 3 dígitos: el USMLE no publica una conversión. Aprobatorio oficial (usmle.org): Step 2 CK 218 (desde jul 2025) y Step 3 200; Step 1 solo aprobado/no aprobado.</p>', 1)
h = rep(h, '<p class="cfg-help">Guarda solo tu avance de ENARM Assist (respuestas, simulacros, tarjetas, perlas y meta).',
        '<p class="cfg-help">Guarda solo tu avance de USMLE Assist (respuestas, simulacros, tarjetas, perlas y meta).', 1)
h = rep(h, 'accept=".raenarm,.json,application/json"', 'accept=".rausmle,.json,application/json"', 1)
h = rep(h, '<h4>Autodiagnóstico (50 pruebas)</h4>', '<h4>Autodiagnóstico (54 pruebas)</h4>', 1)
h = rep(h, '<p class="cfg-help">Revisa el repaso espaciado, la calificación y la curva de fatiga, el cifrado, los filtros, la persistencia y el esquema de todos los bancos. No toca tu avance real.</p>',
        '<p class="cfg-help">Revisa el repaso espaciado, los bloques con candado, la bolsa de descanso, la calificación, el cifrado, los filtros, la persistencia y el esquema de todos los bancos. No toca tu avance real.</p>', 1)
h = rep(h, 'Ejecutar pruebas (50)</button>', 'Ejecutar pruebas (54)</button>', 1)
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.1</span> · Parte de Resident Assist.</b></p>',
        '<p class="cfg-help"><b>USMLE Assist <span id="about-ver">v1.0</span> · Parte de Resident Assist.</b></p>', 1)
h = rep(h, '<p class="cfg-help">Contenido educativo original alineado a Guías de Práctica Clínica (CENETEC) y Normas Oficiales Mexicanas vigentes, citadas en cada caso. No sustituye el juicio clínico. No pertenece ni está avalado por la CIFRHS; los reactivos no son del examen real. Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.</p>',
        '<p class="cfg-help">Contenido educativo original basado en guías vigentes de EE. UU. (ACC/AHA, ADA, USPSTF, CDC/ACIP, ACOG, AAP, IDSA y otras), citadas en cada pregunta, con nombres de medicamentos USAN. No sustituye el juicio clínico. No está afiliado ni avalado por la FSMB ni el NBME (USMLE® es marca registrada de ambos). Las preguntas son originales: no provienen del examen real ni de bancos comerciales. Los bancos marcados «Borrador» están pendientes de aprobación del autor; lo marcado «POR PRECISAR» falta verificar.</p>', 1)
h = rep(h, '<div class="app-foot">ENARM Assist v1.1 · Offline · Contenido en borrador</div>', '<div class="app-foot">USMLE Assist v1.0 · Offline · Contenido en borrador</div>', 1)
h = rep(h, '<script src="./enarm-schema-1.0.js"></script>', '<script src="./usmle-schema-1.0.js"></script>', 1)

# ---------------------------------------------------------------- Configuración y constantes
h = rep(h, '    const ENARM_CFG = { id: "enarm", version: "1.1", cacheName: "enarm-v1.1", prefix: "ra_v1_enarm_", tests: 50, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };\n    window.ENARM_CFG = ENARM_CFG;',
        '    const USMLE_CFG = { id: "usmle", version: "1.0", cacheName: "usmle-v1.0", prefix: "ra_v1_usmle_", tests: 54, nuevasPorDia: 15, minPorBloque: 30, porBloque: 20 };\n    window.USMLE_CFG = USMLE_CFG;', 1)
h = rep(h, "    const SCH = window.ENARMSchema || null;", "    const SCH = window.USMLESchema || null;", 1)
h = rep(h, "// propio de ENARM Assist", "// propio de USMLE Assist", 1)
h = entre(h, '    const LETRAS = ["A", "B", "C", "D"];', "\n    /* ================= Repaso espaciado",
'''    const LETRAS = ["A", "B", "C", "D", "E", "F", "G", "H", "I"];
    const BUCKETS = ["med", "peds", "obgyn", "psych", "surg"];
    const BNOM = { med: "Medicina", peds: "Pediatría", obgyn: "Ginecología y Obstetricia", psych: "Psiquiatría", surg: "Cirugía" };
    const BCORTO = { med: "Med", peds: "Pedi", obgyn: "GyO", psych: "Psiq", surg: "Cx" };
    const SISTEMA_NOM = { human_development: "Desarrollo humano", immune: "Inmunología", blood_lymph: "Hematología y linfático", behavioral: "Salud mental", nervous: "Nervioso y sentidos", skin: "Piel", musculoskeletal: "Musculoesquelético", cardiovascular: "Cardiovascular", respiratory: "Respiratorio", gastrointestinal: "Gastrointestinal", renal_urinary: "Renal y urinario", pregnancy: "Embarazo, parto y puerperio", female_repro: "Reproductor femenino y mama", male_repro: "Reproductor masculino", endocrine: "Endocrino", multisystem: "Multisistémico", biostat_epi: "Bioestadística y epidemiología", social_sciences: "Ética, legal y seguridad" };
    const STEPS_NOM = [["1", "Step 1"], ["2ck", "Step 2 CK"], ["3", "Step 3"]];
''')
h = rep(h, "      bancos.forEach((b) => (b.casos_seriados || []).forEach((c) => {", "      bancos.forEach((b) => (b.casos || []).forEach((c) => {", 1)
h = rep(h, 'if (!SCH) throw new Error("No cargó el esquema (enarm-schema-1.0.js).");', 'if (!SCH) throw new Error("No cargó el esquema (usmle-schema-1.0.js).");', 1)
h = rep(h, 'esp: ESPECIALIDADES.some((e) => e[0] === p.esp) ? p.esp : "mi"', 'esp: STEPS_NOM.some((e) => e[0] === p.esp) ? p.esp : "2ck"', 1)
h = rep(h, "ESPECIALIDADES", "STEPS_NOM", 2)

# ---------------------------------------------------------------- Analítica: disciplina y sistema
h = rep(h, '    function bucketDe(c) { return c.idioma === "en" ? "en" : c.troncal; }', "    function bucketDe(c) { return c.disciplina; }", 1)
h = rep(h, "      const sub = {};\n", "      const sub = {}, sis = {};\n", 1)
h = rep(h, "        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;\n",
        "        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;\n        const si = e.c.sistema; if (!sis[si]) sis[si] = { sistema: si, n: 0, ok: 0, u: 0 }; sis[si].n += x.n || 0; sis[si].ok += x.ok || 0; sis[si].u++;\n", 1)
h = rep(h, "      return { troncales: tr, subtemas: Object.values(sub).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n) };",
        "      return { troncales: tr, subtemas: Object.values(sub).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n), sistemas: Object.values(sis).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n) };", 1)

# ---------------------------------------------------------------- Filtros, modos y armado del examen
h = entre(h, "    function esGpcNom(c) {", "    /* ================= Calificación de simulacro ================= */",
'''    function esEtica(c) { return c.sistema === "social_sciences" || c.sistema === "biostat_epi" || (c.etiquetas || []).some((e) => e === "ethics" || e === "biostat"); }
    function filtrarCasos(D, f, R) {
      return D.casos.filter((c) => {
        if (f.step && c.step !== f.step) return false;
        if (f.troncal && f.troncal !== "todas" && c.disciplina !== f.troncal) return false;
        if (f.alto && !c.alto_rendimiento) return false;
        if (f.urg && (c.etiquetas || []).indexOf("emergency") < 0) return false;
        if (f.etica && !esEtica(c)) return false;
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
    /* Reparto por disciplina: punto medio de los rangos oficiales del Step 2 CK (usmle.org: Medicine 55–65 %, Pediatrics 17–27 %,
       OB/GYN 10–20 %, Psychiatry 10–15 %, Surgery 5–15 %), normalizado a 100 %. */
    const DIST = { med: 0.50, peds: 0.19, obgyn: 0.13, psych: 0.10, surg: 0.08 };
    /* Formato Step 2 CK 2026 (usmle.org): 16 bloques de 30 min, hasta 20 preguntas por bloque, ~316 preguntas, descanso mínimo 55 min. */
    const MODOS = {
      bloque: { titulo: "Bloque Step 2 CK", n: 20, bloques: 1, descanso: 0, dist: true, f: { step: "2ck" } },
      medio: { titulo: "Medio día Step 2 CK", n: 160, bloques: 8, descanso: 25, dist: true, f: { step: "2ck" } },
      completo: { titulo: "Step 2 CK completo", n: 316, bloques: 16, descanso: 55, dist: true, f: { step: "2ck" } },
      etica: { titulo: "Especial: ética y bioestadística", n: 20, bloques: 1, descanso: 0, f: { step: "2ck", etica: true } },
      urg: { titulo: "Especial: urgencias", n: 20, bloques: 1, descanso: 0, f: { step: "2ck", urg: true } }
    };
    function armarSimulacro(D, modo, n, rnd) {
      const M = MODOS[modo]; rnd = rnd || Math.random; n = n || M.n;
      const pool = filtrarCasos(D, M.f, {});
      let grupos = [];
      if (!M.dist) grupos = tomar(pool, n, rnd);
      else {
        const metas = cuotas(n, DIST);
        Object.keys(DIST).forEach((t) => { grupos = grupos.concat(tomar(pool.filter((c) => c.disciplina === t), metas[t], rnd)); });
        // Si alguna disciplina no alcanzó su cuota (banco chico), se completa con casos no usados.
        const usados = new Set(grupos.map((g) => g[0].c)), falta = n - grupos.reduce((a, g) => a + g.length, 0);
        if (falta > 0) grupos = grupos.concat(tomar(pool.filter((c) => !usados.has(c.id)), falta, rnd));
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
    function disponibles(D, modo) { return filtrarCasos(D, MODOS[modo].f, {}).reduce((a, c) => a + c.reactivos.length, 0); }
    /* Límites de bloque [0, …, n]: reparto parejo con hasta porBloque preguntas por bloque, sin partir un caso de varias preguntas. */
    function limitesBloques(items, maxBloques, porBloque) {
      const n = items.length, nb = Math.max(1, Math.min(maxBloques, Math.ceil(n / porBloque)));
      const ideal = []; let acc = 0;
      for (let k = 0; k < nb; k++) { acc += Math.floor(n / nb) + (k < n % nb ? 1 : 0); ideal.push(acc); }
      const lim = [0];
      for (let k = 0; k < nb - 1; k++) {
        let b = Math.max(ideal[k], lim[lim.length - 1] + 1);
        while (b < n && items[b].c === items[b - 1].c) b++;
        if (b < n) lim.push(b);
      }
      lim.push(n);
      return lim;
    }

''')

# ---------------------------------------------------------------- Estado del examen por bloques
h = entre(h, "    function avanzarTiempo(sim, d) {", "    /* ================= SRS: perlas ================= */",
'''    function avanzarTiempo(sim, d) { d = Math.min(Math.max(d, 0), 2000); sim.usadoMs += d; sim.usadoBloqueMs += d; sim.tpo[sim.i] = (sim.tpo[sim.i] || 0) + d; return sim.usadoBloqueMs >= sim.durBloqueMs; }
    function contarDescanso(sim, d) { sim.descansoUsadoMs += Math.min(Math.max(d, 0), 2000); return sim.descansoMs - sim.descansoUsadoMs; }
    function nuevoSim(modo, items, minPorBloque) {
      const M = MODOS[modo], lim = limitesBloques(items, M.bloques, USMLE_CFG.porBloque);
      return { v: 1, modo, titulo: M.titulo, items, resp: {}, flags: {}, tpo: {}, i: 0, lim, bloques: lim.length - 1, bloque: 1,
        durBloqueMs: Math.round(minPorBloque * 60000), usadoBloqueMs: 0, usadoMs: 0, descansoMs: Math.round((M.descanso || 0) * 60000), descansoUsadoMs: 0,
        descanso: false, pausa: false, inicio: new Date().toISOString() };
    }
    function restante(sim) { return sim.durBloqueMs - sim.usadoBloqueMs; }
    function rangoBloque(sim) { return [sim.lim[sim.bloque - 1], sim.lim[sim.bloque]]; }
    /* Cierra el bloque actual (candado). Devuelve "descanso" si quedan bloques o "fin" si era el último. */
    function pasarBloque(sim) { if (sim.bloque >= sim.bloques) return "fin"; sim.descanso = true; return "descanso"; }
    function iniciarSiguiente(sim) { if (!sim.descanso || sim.bloque >= sim.bloques) return false; sim.descanso = false; sim.bloque++; sim.i = sim.lim[sim.bloque - 1]; sim.usadoBloqueMs = 0; return true; }
    function guardarSim() { if (S.sim) lsSet(KE("sim_activo"), S.sim); }
    function simGuardado() { const s = lsGet(KE("sim_activo"), null); return s && Array.isArray(s.items) && s.items.length && Array.isArray(s.lim) && typeof s.durBloqueMs === "number" ? s : null; }

''')
h = rep(h, '" respondidos · quedan " + reloj(activo.durMs - activo.usadoMs)', '" respondidas · bloque " + activo.bloque + "/" + activo.bloques + " · quedan " + reloj(restante(activo))', 2)
h = rep(h, '<div class="q-ask">', '<div class="q-ask" lang="en">', 3)

# ---------------------------------------------------------------- Pestaña Hoy
h = rep(h, """? '<div class="countdown"><b>' + faltan + '</b><span>' + (faltan === 1 ? "día" : "días") + ' para el ENARM</span></div>'""",
        """? '<div class="countdown"><b>' + faltan + '</b><span>' + (faltan === 1 ? "día" : "días") + " para tu " + esc(espNombre(p.esp)) + "</span></div>\"""", 1)
h = rep(h, """: '<h2 class="page-title">Tu ENARM, día por día</h2>') +""", """: '<h2 class="page-title">Tu USMLE, día por día</h2>') +""", 1)
h = rep(h, "'</b> · objetivo referencial ' + p.objMin + '–' + p.objMax + ' / 100'", "'</b> · objetivo referencial ' + p.objMin + '–' + p.objMax + ' % de aciertos'", 1)
h = rep(h, '<span class="kpi-lbl">reactivos + tarjetas</span>', '<span class="kpi-lbl">preguntas + tarjetas</span>', 1)
h = rep(h, '<span class="a-title">Bloque rápido · 10 reactivos</span><span class="a-sub">Casos seriados mezclados, con retroalimentación. Ideal en traslados.</span>',
        '<span class="a-title">Práctica rápida · 10 preguntas</span><span class="a-sub">Preguntas mezcladas con explicación inmediata. Ideal en traslados.</span>', 1)
h = rep(h, '"Responde al menos 3 reactivos de un tema para detectarlo."', '"Responde al menos 3 preguntas de un tema para detectarlo."', 1)
h = rep(h, """'">' + u.score + ' / 100</span></div><p class="cfg-help">' + esc(u.titulo) + " · " + u.fecha + " · " + plural(u.total, "reactivo", "reactivos")""",
        """'">' + u.score + ' %</span></div><p class="cfg-help">' + esc(u.titulo) + " · " + u.fecha + " · " + plural(u.total, "pregunta", "preguntas")""", 1)
h = rep(h, 'D.casos.length + " casos, " + Object.keys(D.rx).length + " reactivos y " + D.perlas.length', 'D.casos.length + " casos, " + Object.keys(D.rx).length + " preguntas y " + D.perlas.length', 1)
h = rep(h, """el.textContent = d >= 0 ? "D-" + d : "ENARM"; el.title = d >= 0 ? d + " días para el ENARM" : "Fecha pasada";""",
        """el.textContent = d >= 0 ? "D-" + d : "USMLE"; el.title = d >= 0 ? d + " días para tu " + espNombre(p.esp) : "Fecha pasada";""", 1)

# ---------------------------------------------------------------- Estudio, viñeta y retroalimentación
h = rep(h, """'<div class="q-meta" style="margin:6px 0 8px">REACTIVO ' + (R.i + 1) + " DE " + R.items.length + " · PREGUNTA " + (e.n + 1) + " DE " + c.reactivos.length + " DEL CASO</div>\"""",
        """'<div class="q-meta" style="margin:6px 0 8px">PREGUNTA ' + (R.i + 1) + " DE " + R.items.length + (c.reactivos.length > 1 ? " · PARTE " + (e.n + 1) + " DE " + c.reactivos.length + " DEL CASO" : "") + "</div>\"""", 1)
h = entre(h, "    function vinetaHtml(c, extra) {", "    function drawEstudio() {",
'''    function vinetaHtml(c, extra) {
      return '<div class="vineta"><div class="tags"><span class="tag tag-gold">' + esc(BCORTO[bucketDe(c)]) + '</span><span class="tag">' + esc(SISTEMA_NOM[c.sistema] || c.sistema) + "</span>" + (extra || "") + '</div><p lang="en" style="margin:0">' + esc(c.vineta) + "</p></div>";
    }
''')
h = entre(h, "    function feedbackHtml(c, r, sel) {", "    function estudioResponder(j) {",
'''    function feedbackHtml(c, r, sel) {
      const bien = sel === r.correcta;
      let h = '<div class="fb"><div class="alert ' + (bien ? "ok" : "danger") + '"><b>' + (bien ? "Correcto." : sel == null ? "Sin respuesta." : "Incorrecto.") + "</b> La respuesta es " + LETRAS[r.correcta] + ".</div>";
      h += '<h4>Por qué es correcta</h4><p lang="en">' + rich(r.explicacion) + "</p>";
      h += '<h4>Descarte de distractores</h4><ul lang="en">';
      let k = 0; r.opciones.forEach((o, j) => { if (j === r.correcta) return; h += "<li><b>" + LETRAS[j] + ")</b> " + rich(r.descarte_distractores[k++]) + "</li>"; });
      h += "</ul><h4>Referencia</h4><p>" + rich(c.guia_ref) + "</p>";
      h += '<div class="btn-stack"><button type="button" class="btn btn-ghost-gold" data-perla="' + esc(r.id) + '"><svg class="ic"><use href="#i-plus"/></svg>Agregar perla a mi mazo</button>';
      return h + "</div></div>";
    }
''')
h = rep(h, 'f: e.c.subtema + ": " + e.r.pregunta, r: LETRAS[e.r.correcta] + ") " + e.r.opciones[e.r.correcta] + " — " + e.r.explicacion, ref: e.c.gpc_ref });',
        'f: e.c.subtema + ": " + e.r.pregunta, r: LETRAS[e.r.correcta] + ") " + e.r.opciones[e.r.correcta] + " — " + e.r.explicacion, ref: e.c.guia_ref });', 1)

# ---------------------------------------------------------------- Simulacro por bloques (vista y acciones)
h = entre(h, "    function renderSim() {", "    function finalizarSim(porTiempo) {",
'''    function renderSim() {
      const D = S.D; if (!D) return;
      const activo = simGuardado();
      let h = "";
      if (activo) h += '<button type="button" class="hero-card" data-reanudar="1" style="margin-top:0"><span class="tag tag-gold">En pausa</span><span class="hero-title">Reanudar: ' + esc(activo.titulo) + '</span><span class="hero-desc">' + Object.keys(activo.resp).length + " de " + activo.items.length + " respondidas · bloque " + activo.bloque + "/" + activo.bloques + " · quedan " + reloj(restante(activo)) + "</span></button>";
      const card = (modo, desc) => { const M = MODOS[modo], disp = disponibles(D, modo); return '<button type="button" class="action" data-modo="' + modo + '"' + (disp ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-' + (M.dist ? "clock" : "target") + '"/></svg></span><span class="a-main"><span class="a-title">' + esc(M.titulo) + '</span><span class="a-sub">' + esc(desc) + " · banco: " + Math.min(disp, M.n) + " de " + M.n + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>'; };
      h += '<div class="mini-label">Formato Step 2 CK (usmle.org, 2026)</div>' + card("bloque", "1 bloque · hasta 20 preguntas · 30 min") + card("medio", "8 bloques de 30 min · descanso 25 min") + card("completo", "16 bloques de 30 min · ~316 preguntas · descanso 55 min");
      h += '<div class="mini-label">Especiales</div>' + card("etica", "Ética, seguridad del paciente y bioestadística") + card("urg", "Casos de urgencias");
      h += '<p class="ref-text" style="margin-top:10px">Reparto por disciplina según el Step 2 CK: Medicina ~50 %, Pediatría ~19 %, GyO ~13 %, Psiquiatría ~10 %, Cirugía ~8 %. Step 1 y Step 3 llegarán en versiones siguientes.</p>';
      const sims = lsGet(KE("sims"), []);
      if (Array.isArray(sims) && sims.length) {
        h += '<div class="mini-label">Historial</div><div class="card"><div class="tabla-wrap"><table class="tabla"><thead><tr><th>Fecha</th><th>Modo</th><th class="num">Preguntas</th><th class="num">% aciertos</th></tr></thead><tbody>' +
          sims.slice(-8).reverse().map((s) => "<tr><td>" + esc(s.fecha) + "</td><td>" + esc(s.titulo) + '</td><td class="num">' + s.total + '</td><td class="num"><b>' + s.score + "</b></td></tr>").join("") + "</tbody></table></div>";
        if (lsGet(KE("sim_ultimo"), null)) h += '<div class="btn-stack"><button type="button" class="btn btn-secondary" data-revisar="1">Revisar el último simulacro</button></div>';
        h += "</div>";
      }
      $("sim-body").innerHTML = h;
    }
    function configurarSim(modo) {
      const D = S.D, M = MODOS[modo];
      if (simGuardado()) { openSheet("Ya tienes un simulacro en pausa", '<p class="cfg-help">Termínalo o descártalo antes de iniciar otro.</p>', [{ label: "Reanudar el simulacro", cls: "btn-primary", fn: reanudar }, { label: "Descartar el simulacro en pausa", cls: "btn-danger", fn: () => { store.removeItem(KE("sim_activo")); renderSim(); toast("Simulacro descartado."); } }, { label: "Cancelar", cls: "btn-secondary" }]); return; }
      const disp = Math.min(disponibles(D, modo), M.n), nb = limitesBloques(Array.from({ length: disp }, (_, k) => ({ c: k })), M.bloques, USMLE_CFG.porBloque).length - 1;
      openSheet(M.titulo, (disp < M.n ? '<div class="alert warn" style="margin-top:0">El banco actual tiene ' + disp + " preguntas para este modo (de " + M.n + "). Se usarán las " + disp + " disponibles en " + plural(nb, "bloque", "bloques") + ".</div>" : "") +
        '<label class="field" style="margin-top:12px">Minutos por bloque<input type="number" id="sim-min" min="5" max="60" step="5" value="' + USMLE_CFG.minPorBloque + '" inputmode="numeric" /></label>' +
        '<p class="cfg-help" style="margin-top:8px">El examen real da 30 minutos por bloque. Sin retroalimentación hasta terminar. Dentro de un bloque puedes ir y volver y marcar preguntas; <b>al cerrar un bloque ya no se regresa</b> y el tiempo que te sobre no pasa al siguiente. Puedes pausar: el reloj solo corre con la app abierta.' + (M.descanso && nb > 1 ? " Entre bloques se descuenta tu bolsa de descanso (" + M.descanso + " min)." : "") + "</p>",
        [{ label: "Iniciar", cls: "btn-primary", fn: () => {
          const v = Number(($("sim-min") || {}).value); const minutos = Number.isFinite(v) && v >= 5 && v <= 60 ? v : USMLE_CFG.minPorBloque;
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
    function relojDescanso(r) { return r >= 0 ? reloj(r) : "+" + reloj(-r); }
    function tick() {
      const sim = S.sim, now = Date.now(), d = now - S.last; S.last = now;
      if (!sim || sim.pausa || document.hidden) return;
      tick.n = (tick.n || 0) + 1;
      if (sim.descanso) {
        const r = contarDescanso(sim, d), el = $("break-clock");
        if (el) { el.textContent = relojDescanso(r); el.classList.toggle("low", r < 0); }
        if (tick.n % 5 === 0) guardarSim();
        return;
      }
      if (avanzarTiempo(sim, d)) { cerrarBloque(true); return; }
      const el = $("sim-clock"); if (el) { const rest = restante(sim); el.textContent = reloj(rest); el.classList.toggle("low", rest < 5 * 60000); }
      if (tick.n % 5 === 0) guardarSim();
    }
    function cerrarBloque(porTiempo) {
      const sim = S.sim; if (!sim) return;
      if (pasarBloque(sim) === "fin") { finalizarSim(porTiempo); return; }
      guardarSim(); drawSim(); window.scrollTo(0, 0);
      if (porTiempo) toast("Se acabó el tiempo del bloque " + sim.bloque + ".");
    }
    function drawSim() {
      const sim = S.sim, box = $("run-body"); if (!sim) return;
      const rest = restante(sim), [ini, fin] = rangoBloque(sim);
      let h = '<div class="exam-run"><div class="exam-bar"><span>' + (sim.descanso ? "Descanso" : (sim.i - ini + 1) + " / " + (fin - ini)) + " · Bloque " + sim.bloque + "/" + sim.bloques + '</span><span class="clock' + (rest < 5 * 60000 && !sim.descanso ? " low" : "") + '" id="sim-clock">' + (sim.descanso ? "" : reloj(rest)) + '</span><button type="button" class="hbtn hbtn-round" data-sx="pausa" aria-label="Pausar"><svg class="ic"><use href="#i-pause"/></svg></button></div>';
      if (sim.pausa) {
        box.innerHTML = h + '<div class="card" style="text-align:center"><h3 style="font-size:20px;font-weight:800">Simulacro en pausa</h3><p class="cfg-help">El reloj está detenido y el contenido oculto. Respondidas: ' + Object.keys(sim.resp).length + " de " + sim.items.length + '.</p><div class="btn-stack"><button type="button" class="btn btn-primary" data-sx="reanudar"><svg class="ic"><use href="#i-play"/></svg>Reanudar</button><button type="button" class="btn btn-secondary" data-sx="salir">Salir (se guarda)</button></div></div></div>';
        return;
      }
      if (sim.descanso) {
        const r = sim.descansoMs - sim.descansoUsadoMs;
        box.innerHTML = h + '<div class="card" style="text-align:center"><h3 style="font-size:20px;font-weight:800">Fin del bloque ' + sim.bloque + " de " + sim.bloques + '</h3><p class="cfg-help">Este bloque quedó cerrado. Bolsa de descanso restante:</p><div class="score' + (r < 0 ? " low" : "") + '" id="break-clock">' + relojDescanso(r) + '</div><p class="cfg-help">El descanso corre mientras estás en esta pantalla. Si te pasas, aquí solo se avisa con el signo «+».</p><div class="btn-stack"><button type="button" class="btn btn-primary" data-sx="siguiente">Iniciar bloque ' + (sim.bloque + 1) + '</button><button type="button" class="btn btn-secondary" data-sx="terminar">Terminar el examen aquí</button></div></div></div>';
        return;
      }
      const it = sim.items[sim.i], e = S.D.rx[it.rid];
      if (!e) { box.innerHTML = h + '<div class="alert danger">Esta pregunta ya no existe en el banco. Avanza a la siguiente.</div><div class="btn-duo"><button type="button" class="btn btn-secondary" data-sx="prev">Anterior</button><button type="button" class="btn btn-primary" data-sx="next">Siguiente</button></div></div>'; return; }
      const sel = sim.resp[sim.i], ultimo = sim.i + 1 >= fin;
      h += vinetaHtml(e.c) + '<div class="card" style="margin-top:12px">' + (e.c.reactivos.length > 1 ? '<div class="q-meta">PARTE ' + (e.n + 1) + " DE " + e.c.reactivos.length + " DEL CASO</div>" : "") + '<div class="q-ask" lang="en">' + esc(e.r.pregunta) + "</div>";
      e.r.opciones.forEach((o, j) => { h += '<button type="button" class="opt' + (sel === j ? " sel" : "") + '" data-sop="' + j + '"><b>' + LETRAS[j] + '</b><span lang="en">' + esc(o) + "</span></button>"; });
      h += '</div><div class="btn-trio"><button type="button" class="btn btn-secondary" data-sx="prev"' + (sim.i <= ini ? " disabled" : "") + '><svg class="ic"><use href="#i-left"/></svg></button><button type="button" class="btn btn-secondary' + (sim.flags[sim.i] ? " flag-on" : "") + '" data-sx="flag" aria-pressed="' + !!sim.flags[sim.i] + '"><svg class="ic"><use href="#i-flag"/></svg>' + (sim.flags[sim.i] ? "Marcada" : "Marcar") + '</button><button type="button" class="btn btn-primary" data-sx="next">' + (ultimo ? (sim.bloque < sim.bloques ? "Cerrar bloque" : "Terminar") : '<svg class="ic"><use href="#i-right"/></svg>') + "</button></div>";
      h += '<div class="btn-duo"><button type="button" class="btn btn-secondary" data-sx="mapa"><svg class="ic"><use href="#i-grid"/></svg>Mapa del bloque</button><button type="button" class="btn btn-danger" data-sx="terminar">Terminar examen</button></div>';
      let resB = 0; for (let k = ini; k < fin; k++) if (sim.resp[k] != null) resB++;
      h += '<div class="bar"><i style="width:' + pct(resB, fin - ini) + '%"></i></div></div>';
      box.innerHTML = h;
    }
    function simAccion(a) {
      const sim = S.sim; if (!sim) return;
      const [ini, fin] = rangoBloque(sim);
      if (a === "pausa") { sim.pausa = true; guardarSim(); drawSim(); return; }
      if (a === "reanudar") { sim.pausa = false; S.last = Date.now(); drawSim(); return; }
      if (a === "salir") { go("sim"); toast("Simulacro guardado en pausa."); return; }
      if (a === "terminar") { confirmarTerminar(); return; }
      if (a === "siguiente") { if (iniciarSiguiente(sim)) { S.last = Date.now(); guardarSim(); drawSim(); window.scrollTo(0, 0); } return; }
      if (sim.descanso) return;
      if (a === "flag") { if (sim.flags[sim.i]) delete sim.flags[sim.i]; else sim.flags[sim.i] = true; guardarSim(); drawSim(); return; }
      if (a === "prev") { if (sim.i > ini) sim.i--; guardarSim(); drawSim(); window.scrollTo(0, 0); return; }
      if (a === "next") {
        if (sim.i + 1 < fin) { sim.i++; guardarSim(); drawSim(); window.scrollTo(0, 0); return; }
        if (sim.bloque < sim.bloques) { confirmarCerrarBloque(); return; }
        confirmarTerminar(); return;
      }
      if (a === "mapa") {
        let g = '<div class="qmap">';
        for (let k = ini; k < fin; k++) g += '<button type="button" class="' + (sim.resp[k] != null ? "resp " : "") + (sim.flags[k] ? "flag " : "") + (k === sim.i ? "cur" : "") + '" data-ir="' + k + '">' + (k - ini + 1) + "</button>";
        openSheet("Mapa del bloque " + sim.bloque + " de " + sim.bloques, '<p class="cfg-help" style="margin-top:0">Dorado: respondida · línea roja: marcada.</p>' + g + "</div>", [{ label: "Cerrar", cls: "btn-secondary" }]);
        $("sheet-body").querySelectorAll("[data-ir]").forEach((b) => b.addEventListener("click", () => { const k = Number(b.dataset.ir); if (k >= ini && k < fin) sim.i = k; guardarSim(); closeSheet(); drawSim(); window.scrollTo(0, 0); }));
      }
    }
    function confirmarCerrarBloque() {
      const sim = S.sim, [ini, fin] = rangoBloque(sim); let sinR = 0, fl = 0;
      for (let k = ini; k < fin; k++) { if (sim.resp[k] == null) sinR++; if (sim.flags[k]) fl++; }
      openSheet("¿Cerrar el bloque " + sim.bloque + "?", '<p class="cfg-help">' + (sinR ? "Te faltan " + plural(sinR, "pregunta", "preguntas") + " sin responder en este bloque (cuentan como incorrectas). " : "Respondiste todo el bloque. ") + (fl ? "Tienes " + plural(fl, "pregunta marcada", "preguntas marcadas") + ". " : "") + "<b>Después ya no podrás regresar a este bloque.</b></p>", [
        { label: "Cerrar bloque", cls: "btn-primary", fn: () => cerrarBloque(false) },
        { label: "Seguir en el bloque", cls: "btn-secondary" }
      ]);
    }
    function confirmarTerminar() {
      const sim = S.sim, sinR = sim.items.length - Object.keys(sim.resp).length, fl = Object.keys(sim.flags).length;
      openSheet("¿Terminar el examen?", '<p class="cfg-help">' + (sinR ? "Te faltan " + plural(sinR, "pregunta", "preguntas") + " sin responder en todo el examen (cuentan como incorrectas). " : "Respondiste todas las preguntas. ") + (fl ? "Tienes " + plural(fl, "pregunta marcada", "preguntas marcadas") + "." : "") + "</p>", [
        { label: "Terminar y calificar", cls: "btn-primary", fn: () => finalizarSim(false) },
        { label: "Seguir", cls: "btn-secondary" }
      ]);
    }
''')
h = rep(h, """'</div><p class="cfg-help">escala 0–100 · ' + res.correctas + " de " + res.total + " correctas · objetivo " + p.objMin + "–" + p.objMax + '</p>""",
        """'</div><p class="cfg-help">% de aciertos · ' + res.correctas + " de " + res.total + " correctas · objetivo " + p.objMin + "–" + p.objMax + ' %</p>""", 1)
h = rep(h, """<span class="badge">' + res.tPromSeg + ' s por reactivo</span><span class="badge">' + plural(res.marcadas, "marcado", "marcados")""",
        """<span class="badge">' + res.tPromSeg + ' s por pregunta</span><span class="badge">' + plural(res.marcadas, "marcada", "marcadas")""", 1)
h = rep(h, """<div class="card"><div class="card-head"><h3>Por troncal</h3></div><div class="heat">""", """<div class="card"><div class="card-head"><h3>Por disciplina</h3></div><div class="heat">""", 1)
h = rep(h, """'<div class="card" style="background:var(--tint-1);margin-top:10px"><div class="q-meta">REACTIVO ' + (x.k + 1) + (u.flags[x.k] ? " · MARCADO" : "") + '</div><details class="vin-det"><summary>Ver viñeta · ' + esc(x.e.c.subtema) + '</summary><p class="cfg-help">' + esc(x.e.c.vineta) + '</p></details>""",
        """'<div class="card" style="background:var(--tint-1);margin-top:10px"><div class="q-meta">PREGUNTA ' + (x.k + 1) + (u.flags[x.k] ? " · MARCADA" : "") + '</div><details class="vin-det"><summary>Ver viñeta · <span lang="en">' + esc(x.e.c.subtema) + '</span></summary><p class="cfg-help" lang="en">' + esc(x.e.c.vineta) + '</p></details>""", 1)
h = rep(h, """[["incorrectas", "Solo incorrectas"], ["marcadas", "Solo marcadas"], ["todas", "Todas"]]""", """[["incorrectas", "Solo incorrectas"], ["marcadas", "Solo marcadas"], ["todas", "Todas"]]""", 1)

# ---------------------------------------------------------------- Pestaña Casos
h = rep(h, '    const ETQ = [["gpc", "Solo GPC/NOM"], ["ingles", "Solo Inglés Médico"], ["alto", "Alto rendimiento"], ["errores", "Solo mis errores"], ["noResueltos", "No resueltos"]];',
        '    const ETQ = [["alto", "Alto rendimiento"], ["urg", "Urgencias"], ["etica", "Ética y bioestadística"], ["errores", "Solo mis errores"], ["noResueltos", "No resueltos"]];', 1)
h = rep(h, """$("f-troncal").innerHTML = [["todas", "Todas"], ["mi", "MI"], ["pedi", "Pedi"], ["gyo", "GyO"], ["cx", "Cx"]].map(""",
        """$("f-troncal").innerHTML = [["todas", "Todas"]].concat(BUCKETS.map((b) => [b, BCORTO[b]])).map(""", 1)
h = rep(h, """">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "reactivo", "reactivos") + "</button></div>";""",
        """">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "pregunta", "preguntas") + "</button></div>";""", 1)
h = rep(h, """<span class="topic-title">' + esc(c.subtema) + '</span>""", """<span class="topic-title" lang="en">' + esc(c.subtema) + '</span>""", 1)
h = rep(h, """(hechos ? " · " + hechos + " resueltas" : "") + (esGpcNom(c) ? " · GPC/NOM" : "")""", """(hechos ? " · " + hechos + " resueltas" : "") + " · " + esc(SISTEMA_NOM[c.sistema] || c.sistema)""", 1)

# ---------------------------------------------------------------- Pestaña Diagnóstico
h = rep(h, """<div class="card"><div class="card-head"><h3>Mapa de calor por troncal</h3></div>""", """<div class="card"><div class="card-head"><h3>Mapa de calor por disciplina</h3></div>""", 1)
h = rep(h, """plural(t.u, "reactivo resuelto", "reactivos resueltos")""", """plural(t.u, "pregunta resuelta", "preguntas resueltas")""", 1)
h = rep(h, """      h += '<div class="card"><div class="card-head"><h3>Por subtema</h3></div>'""",
        """      h += sistemasHtml(agg);\n      h += '<div class="card"><div class="card-head"><h3>Por tema</h3></div>'""", 1)
h = rep(h, """<thead><tr><th></th><th>Subtema</th><th class="num">Aciertos</th>""", """<thead><tr><th></th><th>Tema</th><th class="num">Aciertos</th>""", 1)
h = rep(h, """<td>' + esc(s.subtema) + '<br><small""", """<td><span lang="en">' + esc(s.subtema) + '</span><br><small""", 1)
h = rep(h, """'<p class="cfg-help">Aún no hay respuestas. Empieza con un bloque rápido o un mini-simulacro.</p>'""",
        """'<p class="cfg-help">Aún no hay respuestas. Empieza con una práctica rápida o un bloque.</p>'""", 1)
h = rep(h, "    function svgEvolucion(sims, p) {",
'''    function sistemasHtml(agg) {
      const xs = agg.sistemas.filter((s) => s.n);
      if (!xs.length) return "";
      return '<div class="card"><div class="card-head"><h3>Por sistema</h3></div><div class="heat">' + xs.map((s) => { const c = semaforo(s.ok, s.n); return '<div class="heat-cell ' + (c || "") + '"><span class="h-name">' + esc(SISTEMA_NOM[s.sistema] || s.sistema) + "</span><b>" + pct(s.ok, s.n) + " %</b><span>" + plural(s.n, "intento", "intentos") + "</span></div>"; }).join("") + "</div></div>";
    }
    function svgEvolucion(sims, p) {''', 1)
h = rep(h, """if (!(min >= 0 && min <= 100 && max >= 0 && max <= 100)) { toast("El puntaje objetivo va de 0 a 100."); return; }""",
        """if (!(min >= 0 && min <= 100 && max >= 0 && max <= 100)) { toast("El objetivo va de 0 a 100 %."); return; }""", 1)

# ---------------------------------------------------------------- Respaldo cifrado
h = rep(h, "    /* ---------- Respaldo cifrado (solo ra_v1_enarm_*) ---------- */", "    /* ---------- Respaldo cifrado (solo ra_v1_usmle_*) ---------- */", 1)
h = rep(h, 'const BK_AAD = "enarm-assist-v1", BK_FORMAT = "ra-enarm-backup-v1", BK_ITER = 600000;', 'const BK_AAD = "usmle-assist-v1", BK_FORMAT = "ra-usmle-backup-v1", BK_ITER = 600000;', 1)
h = rep(h, 'return { format: BK_FORMAT, app: "enarm",', 'return { format: BK_FORMAT, app: "usmle",', 1)
h = rep(h, 'throw new Error("Este archivo no es un respaldo de ENARM Assist.");', 'throw new Error("Este archivo no es un respaldo de USMLE Assist.");', 1)
h = rep(h, 'a.download = "enarm-assist-respaldo-" + hoy() + ".json";', 'a.download = "usmle-assist-respaldo-" + hoy() + ".json";', 1)
h = rep(h, """" de ENARM Assist. Reemplazará tu avance actual de ENARM Assist; las demás apps no se tocan.</p>\"""", """" de USMLE Assist. Reemplazará tu avance actual de USMLE Assist; las demás apps no se tocan.</p>\"""", 1)
h = rep(h, "perlas propias y meta de ENARM Assist en este teléfono.", "perlas propias y meta de USMLE Assist en este teléfono.", 1)
h = rep(h, '{ label: "Borrar avance de ENARM Assist", cls: "btn-danger"', '{ label: "Borrar avance de USMLE Assist", cls: "btn-danger"', 1)
h = rep(h, "Hay contenido o mejoras nuevas de ENARM Assist. Tu avance se conserva.", "Hay contenido o mejoras nuevas de USMLE Assist. Tu avance se conserva.", 1)

# ---------------------------------------------------------------- Autodiagnóstico (54 pruebas)
h = entre(h, "    function bancoPrueba(", "      } finally {",
r'''    function bancoPrueba(modulo, disciplina, nCasos, step) {
      const op = (i) => ["Option one " + i, "Option two " + i, "Option three " + i, "Option four " + i, "Option five " + i];
      return {
        schema_version: "1.0", modulo, titulo: "Prueba", autor_responsable: "Autor", estado: "borrador", aprobado: null,
        casos: Array.from({ length: nCasos }, (_, k) => {
          const id = "usmle_" + modulo + "_c" + String(k + 1).padStart(3, "0");
          return { id, step: step || "2ck", disciplina, sistema: k % 3 === 0 ? "social_sciences" : "cardiovascular", subtema: "Subtema " + (k % 3), alto_rendimiento: k % 2 === 0, guia_ref: "Test guideline 2024", etiquetas: k % 4 === 0 ? ["emergency"] : [],
            vineta: "A fictitious test patient with a clinical picture described at sufficient length to satisfy the schema validation rules.",
            reactivos: [1, 2].map((n) => ({ id: id + "_r" + n, enfoque: "diagnosis", pregunta: "Test question " + n + "?", opciones: op(n), correcta: n % 5, explicacion: "Test explanation that is long enough.", descarte_distractores: ["Distractor one", "Distractor two", "Distractor three", "Distractor four"] })) };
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
        await t("54. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\n"), nat = new RegExp("\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\s*\\(");
          const b = ($("btn-run-selftest").textContent.match(/\((\d+)\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\((\d+) pruebas\)/) || [])[1];
          return !nat.test(src) && Number(b) === USMLE_CFG.tests && Number(h) === USMLE_CFG.tests && out.length + 1 === USMLE_CFG.tests;
        });
''')
h = rep(h, "    window.ENARM_SELF_TEST_RUN = runSelfTest;", "    window.USMLE_SELF_TEST_RUN = runSelfTest;", 1)

# ---------------------------------------------------------------- Restos: ENARM_CFG → USMLE_CFG
h = rep(h, "ENARM_CFG", "USMLE_CFG", 7)

# Verificación final: no deben quedar referencias a ENARM ni campos del esquema de ENARM.
for patron in [r"ENARM", r"enarm", r"casos_seriados", r"gpc_ref", r"nom_ref", r"troncal ===", r"\.idioma", r"mitad\(", r"durMs", r"esGpcNom", r"ASSIST_NOM"]:
    resto = [l.strip()[:120] for l in h.splitlines() if re.search(patron, l) and "derivada de ENARM" not in l and "ra_v1_enarm_" not in l]
    if resto:
        sys.exit("FALLA: quedan referencias a %s:\n  %s" % (patron, "\n  ".join(resto[:8])))
escribir(os.path.join(DST, "index.html"), h)

# ---------------------------------------------------------------- sw.js, manifest.json, icon.svg
sw = leer(os.path.join(SRC, "sw.js"))
sw = rep(sw, "/* ENARM Assist · Service Worker", "/* USMLE Assist · Service Worker", 1)
sw = rep(sw, '("enarm-")', '("usmle-")', 2)
sw = rep(sw, 'const CACHE_NAME = "enarm-v1.1";', 'const CACHE_NAME = "usmle-v1.0";', 1)
sw = rep(sw, '  "./enarm-schema-1.0.js",', '  "./usmle-schema-1.0.js",', 1)
sw = rep(sw, '''  "./data/mi-alto-rendimiento.json",
  "./data/pedi-alto-rendimiento.json",
  "./data/gyo-alto-rendimiento.json",
  "./data/cx-alto-rendimiento.json",
  "./data/ingles-medico.json",
  "./data/srs-perlas-mx.json"''', '''  "./data/med.json",
  "./data/peds.json",
  "./data/obgyn.json",
  "./data/psych.json",
  "./data/surg.json",
  "./data/perlas-us.json"''', 1)
sw = rep(sw, 'url.pathname.indexOf("/apps/enarm/")', 'url.pathname.indexOf("/apps/usmle/")', 1)
if re.search("enarm", sw, re.I):
    sys.exit("FALLA: sw.js aún menciona enarm")
escribir(os.path.join(DST, "sw.js"), sw)

mf = leer(os.path.join(SRC, "manifest.json"))
mf = rep(mf, '"name": "ENARM Assist"', '"name": "USMLE Assist"', 1)
mf = rep(mf, '"short_name": "ENARM"', '"short_name": "USMLE"', 1)
mf = rep(mf, '"description": "Preparación offline para el ENARM: simulacros cronometrados, casos clínicos seriados, perlas con repaso espaciado y diagnóstico de brecha por troncal."',
         '"description": "Preparación offline para el USMLE Step 2 CK: bloques de 30 minutos con candado, preguntas en inglés con guías de EE. UU., perlas con repaso espaciado y diagnóstico por disciplina y sistema."', 1)
escribir(os.path.join(DST, "manifest.json"), mf)

ic = leer(os.path.join(SRC, "icon.svg"))
ic = rep(ic, '''    <rect x="132" y="120" width="248" height="300" rx="36"/>
    <path d="M200 112h112v40H200z"/>
    <path d="M184 228h56M184 300h56"/>''', '''    <rect x="104" y="140" width="208" height="56" rx="18"/>
    <rect x="104" y="228" width="208" height="56" rx="18"/>
    <rect x="104" y="316" width="208" height="56" rx="18"/>''', 1)
ic = rep(ic, '''    <path d="m270 232 22 22 44-44"/>
    <path d="m270 304 22 22 44-44"/>''', '''    <path d="m338 256 30 30 60-66"/>''', 1)
escribir(os.path.join(DST, "icon.svg"), ic)

print("OK · apps/usmle/ generada desde apps/enarm/ (index.html, sw.js, manifest.json, icon.svg)")
