#!/usr/bin/env python3
"""
Parche reproducible: USMLE Assist v1.3 -> v1.4 (soporte completo Step 1 + Step 2 CK)
Actualiza apps/usmle/sw.js, apps/usmle/index.html, index.html (Hub) y pruebas/e2e_ra.cjs.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def rep(src: str, old: str, new: str, count: int, label: str) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"[{label}] esperaba {count} ocurrencias, encontre {n}:\n{old[:140]}")
    return src.replace(old, new)


def patch_sw():
    p = ROOT / "apps" / "usmle" / "sw.js"
    s = p.read_text(encoding="utf-8")
    s = rep(s, 'const CACHE_NAME = "usmle-v1.3";', 'const CACHE_NAME = "usmle-v1.4";', 1, "sw CACHE_NAME")
    s = rep(
        s,
        '  "./data/surg.json",\n  "./data/perlas-us.json"',
        '  "./data/surg.json",\n  "./data/step1.json",\n  "./data/perlas-us.json"',
        1,
        "sw CORE_ASSETS step1.json",
    )
    p.write_text(s, encoding="utf-8")
    print("OK apps/usmle/sw.js -> usmle-v1.4")


def patch_usmle_html():
    p = ROOT / "apps" / "usmle" / "index.html"
    s = p.read_text(encoding="utf-8")

    # 1. Versiones visibles y contadores de pruebas
    s = rep(s, '<h1>USMLE Assist <span class="spec-pill" id="ver-pill">v1.3</span></h1>', '<h1>USMLE Assist <span class="spec-pill" id="ver-pill">v1.4</span></h1>', 1, "ver-pill")
    s = rep(s, '<p class="page-sub">Viñetas en inglés, como en el examen, con explicación de cada opción y la guía de EE. UU. citada. Retroalimentación inmediata.</p>\n        <div class="mini-label">Disciplina</div>', '<p class="page-sub" id="casos-sub">Viñetas en inglés, como en el examen, con explicación de cada opción y fuente de EE. UU. citada. Retroalimentación inmediata.</p>\n        <div id="casos-step-seg"></div>\n        <div class="mini-label" id="f-prim-lbl">Disciplina</div>', 1, "casos header & seg")
    s = rep(s, '<h4>Autodiagnóstico (67 pruebas)</h4>', '<h4>Autodiagnóstico (73 pruebas)</h4>', 1, "selftest h4")
    s = rep(s, 'Ejecutar pruebas (67)</button>', 'Ejecutar pruebas (73)</button>', 1, "selftest btn")
    s = rep(s, '<span id="about-ver">v1.3</span>', '<span id="about-ver">v1.4</span>', 1, "about-ver")
    s = rep(s, '<div class="app-foot">USMLE Assist v1.3 · Offline · Contenido en borrador</div>', '<div class="app-foot">USMLE Assist v1.4 · Offline · Contenido en borrador</div>', 1, "app-foot")
    s = rep(
        s,
        'const USMLE_CFG = { id: "usmle", version: "1.3", cacheName: "usmle-v1.3", prefix: "ra_v1_usmle_", tests: 67, nuevasPorDia: 15, minPorBloque: 30, porBloque: 20 };',
        'const USMLE_CFG = { id: "usmle", version: "1.4", cacheName: "usmle-v1.4", prefix: "ra_v1_usmle_", tests: 73, nuevasPorDia: 15, minPorBloque: 30, porBloque: 20 };',
        1,
        "USMLE_CFG",
    )

    # 2. Estado y selector de Step
    s = rep(
        s,
        'const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fT: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };',
        'const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fT: "todas", fSis: "todos", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };',
        1,
        "state S",
    )
    s = rep(
        s,
        'function espNombre(id) { const e = STEPS_NOM.find((x) => x[0] === id); return e ? e[1] : id; }',
        '''function espNombre(id) { const e = STEPS_NOM.find((x) => x[0] === id); return e ? e[1] : id; }
    function stepActivo() { return perfil().esp === "1" ? "1" : "2ck"; }
    function setStepActivo(st) {
      const target = st === "1" ? "1" : "2ck";
      const prev = objeto(lsGet(KE("perfil"), {}));
      const p = perfil();
      lsSet(KE("perfil"), { fecha: p.fecha, esp: target, objMin: p.objMin, objMax: p.objMax, meta: p.meta, raw: undefined });
      if (prev && prev.esp !== target) { S.fT = "todas"; S.fSis = "todos"; }
      else { S.fT = "todas"; S.fSis = "todos"; }
      updateHeader();
      if (S.tab === "hoy") renderHoy();
      else if (S.tab === "sim") renderSim();
      else if (S.tab === "casos") renderCasos();
      else if (S.tab === "plan") renderPlan();
      else if (S.tab === "diag") renderDiag();
    }
    function stepSegHtml() {
      const st = stepActivo();
      return '<div class="ra-seg2" role="tablist" aria-label="Examen USMLE" style="margin:10px 0 6px">' +
        '<button type="button" role="tab" aria-selected="' + (st === "1") + '" class="' + (st === "1" ? "on" : "") + '" data-set-step="1">Step 1 · Pass/Fail</button>' +
        '<button type="button" role="tab" aria-selected="' + (st === "2ck") + '" class="' + (st === "2ck" ? "on" : "") + '" data-set-step="2ck">Step 2 CK</button>' +
      '</div>';
    }''',
        1,
        "step helpers",
    )

    # Limpieza de raw: undefined innecesaria -> dejar objeto limpio
    s = rep(
        s,
        'lsSet(KE("perfil"), { fecha: p.fecha, esp: target, objMin: p.objMin, objMax: p.objMax, meta: p.meta, raw: undefined });',
        'lsSet(KE("perfil"), { fecha: p.fecha, esp: target, objMin: p.objMin, objMax: p.objMax, meta: p.meta });',
        1,
        "clean perfil payload",
    )

    # 3. Analítica y filtros Step-aware
    s = rep(
        s,
        '''    function agregar(D, R) {
      const tr = {}; BUCKETS.forEach((b) => { tr[b] = { n: 0, ok: 0, u: 0 }; });
      const sub = {}, sis = {};
      Object.keys(R).forEach((rid) => {
        const e = D.rx[rid]; if (!e) return;
        const x = R[rid], b = bucketDe(e.c), key = b + "|" + e.c.subtema;
        tr[b].n += x.n || 0; tr[b].ok += x.ok || 0; tr[b].u++;
        if (!sub[key]) sub[key] = { key, bucket: b, subtema: e.c.subtema, n: 0, ok: 0, u: 0 };
        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;
        const si = e.c.sistema; if (!sis[si]) sis[si] = { sistema: si, n: 0, ok: 0, u: 0 }; sis[si].n += x.n || 0; sis[si].ok += x.ok || 0; sis[si].u++;
      });
      return { troncales: tr, subtemas: Object.values(sub).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n), sistemas: Object.values(sis).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n) };
    }
    function semaforo(ok, n) { if (!n) return null; const p = (ok / n) * 100; return p < 60 ? "rojo" : p < 75 ? "ambar" : "verde"; }
    function puntoDebil(agg) {
      const s = agg.subtemas.filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
      if (s) return { tipo: "subtema", bucket: s.bucket, subtema: s.subtema, p: pct(s.ok, s.n) };
      const t = BUCKETS.map((b) => Object.assign({ b }, agg.troncales[b])).filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
      return t ? { tipo: "troncal", bucket: t.b, subtema: null, p: pct(t.ok, t.n) } : null;
    }

    /* ================= Filtros y armado ================= */
    function esEtica(c) { return c.sistema === "social_sciences" || c.sistema === "biostat_epi" || (c.etiquetas || []).some((e) => e === "ethics" || e === "biostat"); }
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
    }''',
        '''    function agregar(D, R, stepFilter) {
      const tr = {}; BUCKETS.forEach((b) => { tr[b] = { n: 0, ok: 0, u: 0 }; });
      const sub = {}, sis = {};
      Object.keys(R).forEach((rid) => {
        const e = D.rx[rid]; if (!e) return;
        if (stepFilter && e.c.step !== stepFilter) return;
        const x = R[rid], b = bucketDe(e.c), key = (stepFilter === "1" ? e.c.sistema : b) + "|" + e.c.subtema;
        tr[b].n += x.n || 0; tr[b].ok += x.ok || 0; tr[b].u++;
        if (!sub[key]) sub[key] = { key, bucket: b, sistema: e.c.sistema, subtema: e.c.subtema, n: 0, ok: 0, u: 0 };
        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;
        const si = e.c.sistema; if (!sis[si]) sis[si] = { sistema: si, n: 0, ok: 0, u: 0 }; sis[si].n += x.n || 0; sis[si].ok += x.ok || 0; sis[si].u++;
      });
      return { troncales: tr, subtemas: Object.values(sub).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n), sistemas: Object.values(sis).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n) };
    }
    function semaforo(ok, n) { if (!n) return null; const p = (ok / n) * 100; return p < 60 ? "rojo" : p < 75 ? "ambar" : "verde"; }
    function puntoDebil(agg, porSistema) {
      const s = agg.subtemas.filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
      if (s) return { tipo: "subtema", bucket: s.bucket, sistema: s.sistema, subtema: s.subtema, p: pct(s.ok, s.n) };
      if (porSistema) {
        const si = agg.sistemas.filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
        if (si) return { tipo: "sistema", bucket: null, sistema: si.sistema, subtema: null, p: pct(si.ok, si.n) };
      }
      const t = BUCKETS.map((b) => Object.assign({ b }, agg.troncales[b])).filter((x) => x.n >= 3).sort((a, b) => a.ok / a.n - b.ok / b.n)[0];
      return t ? { tipo: "troncal", bucket: t.b, sistema: null, subtema: null, p: pct(t.ok, t.n) } : null;
    }

    /* ================= Filtros y armado ================= */
    function esEtica(c) { return c.sistema === "social_sciences" || c.sistema === "biostat_epi" || (c.etiquetas || []).some((e) => e === "ethics" || e === "biostat"); }
    function esMecanismo(c) { return c.reactivos.some((r) => r.enfoque === "mechanism" || r.enfoque === "pharmacotherapy"); }
    function casosStep(D, step) {
      const st = step || stepActivo();
      const xs = (D && D.casos || []).filter((c) => c.step === st);
      return xs.length ? xs : (D && D.casos || []);
    }
    function filtrarCasos(D, f, R) {
      return D.casos.filter((c) => {
        if (f.step && c.step !== f.step) return false;
        if (f.troncal && f.troncal !== "todas" && c.disciplina !== f.troncal) return false;
        if (f.sistema && f.sistema !== "todos" && c.sistema !== f.sistema) return false;
        if (f.alto && !c.alto_rendimiento) return false;
        if (f.mecanismo && !esMecanismo(c)) return false;
        if (f.urg && (c.etiquetas || []).indexOf("emergency") < 0) return false;
        if (f.etica && !esEtica(c)) return false;
        if (f.errores && !c.reactivos.some((r) => R[r.id] && R[r.id].uok === false)) return false;
        if (f.noResueltos && !c.reactivos.some((r) => !R[r.id])) return false;
        return true;
      });
    }''',
        1,
        "agregar/puntoDebil/filtrarCasos",
    )

    # 4. MODOS + DIST_S1 + armarSimulacro
    s = rep(
        s,
        '''    const DIST = { med: 0.50, peds: 0.19, obgyn: 0.13, psych: 0.10, surg: 0.08 };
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
    }''',
        '''    const DIST = { med: 0.50, peds: 0.19, obgyn: 0.13, psych: 0.10, surg: 0.08 };
    const DIST_S1 = { cardiovascular: 0.12, respiratory: 0.10, renal_urinary: 0.10, gastrointestinal: 0.10, endocrine: 0.08, blood_lymph: 0.08, immune: 0.10, nervous: 0.09, multisystem: 0.06, musculoskeletal: 0.04, skin: 0.03, human_development: 0.03, male_repro: 0.02, behavioral: 0.02, biostat_epi: 0.02, social_sciences: 0.01 };
    /* Formato USMLE 2026 (usmle.org):
       - Step 1 (desde 14 may 2026): 14 bloques de 30 min, hasta 20 preguntas/bloque, 280 preguntas, descanso mínimo 55 min, Pass/Fail.
       - Step 2 CK (desde 7 may 2026): 16 bloques de 30 min, hasta 20 preguntas/bloque, ~316 preguntas, descanso mínimo 55 min. */
    const MODOS = {
      bloque: { titulo: "Bloque Step 2 CK", step: "2ck", n: 20, bloques: 1, descanso: 0, dist: true, f: { step: "2ck" } },
      medio: { titulo: "Medio día Step 2 CK", step: "2ck", n: 160, bloques: 8, descanso: 25, dist: true, f: { step: "2ck" } },
      completo: { titulo: "Step 2 CK completo", step: "2ck", n: 316, bloques: 16, descanso: 55, dist: true, f: { step: "2ck" } },
      etica: { titulo: "Especial: ética y bioestadística", step: "2ck", n: 20, bloques: 1, descanso: 0, f: { step: "2ck", etica: true } },
      urg: { titulo: "Especial: urgencias", step: "2ck", n: 20, bloques: 1, descanso: 0, f: { step: "2ck", urg: true } },
      s1_bloque: { titulo: "Bloque Step 1", step: "1", n: 20, bloques: 1, descanso: 0, distSis: true, f: { step: "1" } },
      s1_medio: { titulo: "Medio día Step 1", step: "1", n: 140, bloques: 7, descanso: 25, distSis: true, f: { step: "1" } },
      s1_completo: { titulo: "Step 1 completo", step: "1", n: 280, bloques: 14, descanso: 55, distSis: true, f: { step: "1" } },
      s1_mecanismo: { titulo: "Especial Step 1: mecanismos y fármaco", step: "1", n: 20, bloques: 1, descanso: 0, f: { step: "1", mecanismo: true } },
      s1_etica: { titulo: "Especial Step 1: bioestadística y ética", step: "1", n: 20, bloques: 1, descanso: 0, f: { step: "1", etica: true } }
    };
    function armarSimulacro(D, modo, n, rnd) {
      const M = MODOS[modo]; rnd = rnd || Math.random; n = n || M.n;
      const pool = filtrarCasos(D, M.f, {});
      let grupos = [];
      const completarFalta = () => {
        const porCaso = {};
        grupos.forEach((g) => { porCaso[g[0].c] = g; });
        let falta = n - grupos.reduce((a, g) => a + g.length, 0);
        if (falta > 0) {
          grupos = grupos.concat(tomar(pool.filter((c) => !porCaso[c.id]), falta, rnd));
          falta = n - grupos.reduce((a, g) => a + g.length, 0);
        }
        if (falta > 0) {
          grupos.forEach((g) => {
            if (falta <= 0) return;
            const c = D.caso[g[0].c];
            while (c && falta > 0 && g.length < c.reactivos.length) {
              g.push({ c: c.id, rid: c.reactivos[g.length].id });
              falta--;
            }
          });
        }
      };
      if (M.dist) {
        const metas = cuotas(n, DIST);
        Object.keys(DIST).forEach((t) => { grupos = grupos.concat(tomar(pool.filter((c) => c.disciplina === t), metas[t], rnd)); });
        completarFalta();
      } else if (M.distSis) {
        const metas = cuotas(n, DIST_S1);
        Object.keys(DIST_S1).forEach((si) => { grupos = grupos.concat(tomar(pool.filter((c) => c.sistema === si), metas[si], rnd)); });
        completarFalta();
      } else {
        grupos = tomar(pool, n, rnd);
      }
      return barajar(grupos, rnd).reduce((a, g) => a.concat(g), []).slice(0, n);
    }''',
        1,
        "MODOS and DIST_S1",
    )

    # 5. calificar -> agregar porSis
    s = rep(
        s,
        '''    function calificar(sim, D) {
      const total = sim.items.length, por = {}; BUCKETS.forEach((b) => { por[b] = { n: 0, ok: 0 }; });
      const q = [{ n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }];
      let ok = 0, sinResp = 0, marcadas = 0, tSum = 0, tN = 0;
      sim.items.forEach((it, k) => {
        const e = D.rx[it.rid]; if (!e) return;
        const r = sim.resp[k], bien = r === e.r.correcta, b = bucketDe(e.c), qi = Math.min(3, Math.floor((k * 4) / total));
        if (r == null) sinResp++;
        if (bien) ok++;
        por[b].n++; if (bien) por[b].ok++;
        q[qi].n++; if (bien) q[qi].ok++;
        if (sim.flags[k]) marcadas++;
        if (sim.tpo[k]) { tSum += sim.tpo[k]; tN++; }
      });
      return {
        total, correctas: ok, score: total ? Math.round((ok / total) * 1000) / 10 : 0, por,
        fatiga: q.map((x) => (x.n ? pct(x.ok, x.n) : null)), tPromSeg: tN ? Math.round(tSum / tN / 1000) : 0, sinResp, marcadas
      };
    }''',
        '''    function calificar(sim, D) {
      const total = sim.items.length, por = {}, porSis = {}; BUCKETS.forEach((b) => { por[b] = { n: 0, ok: 0 }; });
      const q = [{ n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }];
      let ok = 0, sinResp = 0, marcadas = 0, tSum = 0, tN = 0;
      sim.items.forEach((it, k) => {
        const e = D.rx[it.rid]; if (!e) return;
        const r = sim.resp[k], bien = r === e.r.correcta, b = bucketDe(e.c), si = e.c.sistema, qi = Math.min(3, Math.floor((k * 4) / total));
        if (r == null) sinResp++;
        if (bien) ok++;
        por[b].n++; if (bien) por[b].ok++;
        if (!porSis[si]) porSis[si] = { n: 0, ok: 0 };
        porSis[si].n++; if (bien) porSis[si].ok++;
        q[qi].n++; if (bien) q[qi].ok++;
        if (sim.flags[k]) marcadas++;
        if (sim.tpo[k]) { tSum += sim.tpo[k]; tN++; }
      });
      return {
        total, correctas: ok, score: total ? Math.round((ok / total) * 1000) / 10 : 0, por, porSis,
        fatiga: q.map((x) => (x.n ? pct(x.ok, x.n) : null)), tPromSeg: tN ? Math.round(tSum / tN / 1000) : 0, sinResp, marcadas
      };
    }''',
        1,
        "calificar porSis",
    )

    # 6. generarPlanUsmle y renderPlan con soporte Step 1

    s = rep(
        s,
        '''    function generarPlanUsmle(D, cfg, inicioIso) {
      cfg = cfg || planCfg();
      const base = inicioIso || hoy();
      const pf = perfil();
      const deb = D ? puntoDebil(agregar(D, resp())) : null;
      const foco = (deb && deb.bucket) || "med";
      const faltan = pf.fecha ? diasEntre(base, pf.fecha) : null;
      const simModo = (faltan !== null && faltan <= 30) ? "completo" : "medio";
      const discs = [foco].concat(BUCKETS.filter((b) => b !== foco));
      const out = [];
      let rot = 0;

      for (let i = 0; i < 14; i++) {
        const ds = addDays(base, i);
        const gs = cfg.respetarRol ? guardiaEn(ds) : { status: "libre" };
        const parts = ds.split("-").map(Number);
        const dow = new Date(parts[0], parts[1] - 1, parts[2]).getDay();
        if (gs.status === "guardia" || gs.status === "posguardia") {
          out.push({
            date: ds, start: cfg.hora, dur: 15, remindMin: cfg.remindMin, anytime: false,
            emoji: gs.status === "guardia" ? "🏥" : "😴",
            color: gs.status === "guardia" ? "#EC6A8C" : "#F2A93B",
            guardia: gs.status, accion: "srs", bucket: foco,
            title: gs.status === "guardia" ? "Perlas SM-2 rápidas de guardia" : "Posguardia · repaso ligero de Perlas US",
            steps: ["15 perlas vencidas USAN", "Sin bloque largo cronometrado"]
          });
          continue;
        }
        if (dow === cfg.simDia) {
          out.push({
            date: ds, start: "09:00", dur: simModo === "completo" ? 180 : 90, remindMin: cfg.remindMin, anytime: false,
            emoji: "⏱️", color: "#F2A93B", guardia: "libre", accion: "sim", bucket: "todos",
            title: simModo === "completo" ? "Step 2 CK simulación larga (bloques 30 min)" : "Simulación media (2–4 bloques Step 2 CK)",
            steps: ["Bloques con candado y bolsa de descanso", "Revisión de errores"]
          });
          continue;
        }
        const b = discs[rot % discs.length];
        rot++;
        const minBloq = cfg.bloques * (USMLE_CFG.minPorBloque || 30);
        out.push({
          date: ds, start: cfg.hora, dur: minBloq, remindMin: cfg.remindMin, anytime: false,
          emoji: b === foco && deb ? "🎯" : "🩺", color: b === foco && deb ? "#EC6A8C" : "#7C6FF0",
          guardia: "libre", accion: b === foco && deb ? "debil" : "casos", bucket: b,
          title: (b === foco && deb ? "Refuerzo: " : "Bloque: ") + (BNOM[b] || b) + " (" + cfg.bloques + "x" + (USMLE_CFG.porBloque || 20) + " q)",
          steps: [cfg.bloques + " bloque(s) de 30 min", "Perlas SM-2 USAN"]
        });
      }
      return out;
    }''',
        '''    function generarPlanUsmle(D, cfg, inicioIso) {
      cfg = cfg || planCfg();
      const base = inicioIso || hoy();
      const pf = perfil();
      const isS1 = pf.esp === "1";
      const deb = D ? puntoDebil(agregar(D, resp(), isS1 ? "1" : null), isS1) : null;
      const faltan = pf.fecha ? diasEntre(base, pf.fecha) : null;
      const simModo = (faltan !== null && faltan <= 30) ? "completo" : "medio";
      const s1SisPool = D ? Array.from(new Set(D.casos.filter((c) => c.step === "1").map((c) => c.sistema))) : [];
      const s1Base = s1SisPool.length ? s1SisPool : ["cardiovascular", "respiratory", "renal_urinary", "gastrointestinal", "endocrine", "immune", "nervous"];
      const foco = isS1 ? ((deb && deb.sistema) || s1Base[0]) : ((deb && deb.bucket) || "med");
      const temas = isS1 ? [foco].concat(s1Base.filter((si) => si !== foco)) : [foco].concat(BUCKETS.filter((b) => b !== foco));
      const out = [];
      let rot = 0;

      for (let i = 0; i < 14; i++) {
        const ds = addDays(base, i);
        const gs = cfg.respetarRol ? guardiaEn(ds) : { status: "libre" };
        const parts = ds.split("-").map(Number);
        const dow = new Date(parts[0], parts[1] - 1, parts[2]).getDay();
        if (gs.status === "guardia" || gs.status === "posguardia") {
          out.push({
            date: ds, start: cfg.hora, dur: 15, remindMin: cfg.remindMin, anytime: false,
            emoji: gs.status === "guardia" ? "🏥" : "😴",
            color: gs.status === "guardia" ? "#EC6A8C" : "#F2A93B",
            guardia: gs.status, accion: "srs", bucket: foco, sistema: isS1 ? foco : null,
            title: gs.status === "guardia" ? "Perlas SM-2 rápidas de guardia" : "Posguardia · repaso ligero de Perlas US",
            steps: ["15 perlas vencidas USAN", "Sin bloque largo cronometrado"]
          });
          continue;
        }
        if (dow === cfg.simDia) {
          out.push({
            date: ds, start: "09:00", dur: simModo === "completo" ? 180 : 90, remindMin: cfg.remindMin, anytime: false,
            emoji: "⏱️", color: "#F2A93B", guardia: "libre", accion: "sim", bucket: "todos",
            title: isS1
              ? (simModo === "completo" ? "Step 1 simulación larga (bloques 30 min · Pass/Fail)" : "Simulación media Step 1 (bloques 30 min · Pass/Fail)")
              : (simModo === "completo" ? "Step 2 CK simulación larga (bloques 30 min)" : "Simulación media (2–4 bloques Step 2 CK)"),
            steps: ["Bloques con candado y bolsa de descanso", "Revisión de errores"]
          });
          continue;
        }
        const b = temas[rot % temas.length];
        rot++;
        const minBloq = cfg.bloques * (USMLE_CFG.minPorBloque || 30);
        const nomTema = isS1 ? (SISTEMA_NOM[b] || b) : (BNOM[b] || b);
        out.push({
          date: ds, start: cfg.hora, dur: minBloq, remindMin: cfg.remindMin, anytime: false,
          emoji: b === foco && deb ? "🎯" : (isS1 ? "🧬" : "🩺"), color: b === foco && deb ? "#EC6A8C" : "#7C6FF0",
          guardia: "libre", accion: b === foco && deb ? "debil" : "casos", bucket: isS1 ? "med" : b, sistema: isS1 ? b : null,
          title: (b === foco && deb ? "Refuerzo: " : "Bloque: ") + nomTema + " (" + cfg.bloques + "x" + (USMLE_CFG.porBloque || 20) + " q)",
          steps: [cfg.bloques + " bloque(s) de 30 min · " + (isS1 ? "Step 1" : "Step 2 CK"), "Perlas SM-2 USAN"]
        });
      }
      return out;
    }''',
        1,
        "generarPlanUsmle Step 1",
    )

    s = rep(
        s,
        '''      let h = '<div class="card">' +
        '<div class="card-head"><h3>' + esc(espNombre(pf.esp)) + ' · 14 días</h3><span class="badge gold">' + (faltan != null && faltan >= 0 ? "D-" + faltan : "Step 2 CK") + '</span></div>' +''',
        '''      let h = stepSegHtml() + '<div class="card">' +
        '<div class="card-head"><h3>' + esc(espNombre(stepActivo())) + ' · 14 días</h3><span class="badge gold">' + (faltan != null && faltan >= 0 ? "D-" + faltan : esc(espNombre(stepActivo()))) + '</span></div>' +''',
        1,
        "renderPlan header",
    )
    s = rep(
        s,
        '''<button type="button" class="btn btn-secondary btn-sm" data-us-go="' + esc(b.accion) + '">Iniciar</button>''',
        '''<button type="button" class="btn btn-secondary btn-sm" data-us-go="' + esc(b.accion) + '"' + (b.sistema ? ' data-us-sis="' + esc(b.sistema) + '"' : "") + '>Iniciar</button>''',
        1,
        "renderPlan data-us-sis",
    )

    # 7. renderHoy con Step activo
    s = rep(
        s,
        '''    function renderHoy() {
      const D = S.D; if (!D) return;
      const p = perfil(), dia = hoy(), d = diario(), hech = hechosHoy(dia), rch = racha(d, dia);
      const faltan = p.fecha ? diasEntre(dia, p.fecha) : null;
      $("hoy-hero").innerHTML = (faltan != null && faltan >= 0
        ? '<div class="countdown"><b>' + faltan + '</b><span>' + (faltan === 1 ? "día" : "días") + " para tu " + esc(espNombre(p.esp)) + "</span></div>"
        : '<h2 class="page-title">Tu USMLE, día por día</h2>') +
        '<p class="page-sub">Meta: <b>' + esc(espNombre(p.esp)) + '</b> · objetivo referencial ' + p.objMin + '–' + p.objMax + ' % de aciertos' + (p.fecha ? "" : ' · <button type="button" class="link-gold" data-go-ajustes="1" style="min-height:0;padding:0">configura tu fecha</button>') + '</p>';
      const agg = agregar(D, resp()), debil = puntoDebil(agg), venc = vencidas(D, dia), activo = simGuardado();''',
        '''    function renderHoy() {
      const D = S.D; if (!D) return;
      const p = perfil(), st = stepActivo(), isS1 = st === "1", dia = hoy(), d = diario(), hech = hechosHoy(dia), rch = racha(d, dia);
      const faltan = p.fecha ? diasEntre(dia, p.fecha) : null;
      $("hoy-hero").innerHTML = stepSegHtml() + (faltan != null && faltan >= 0
        ? '<div class="countdown"><b>' + faltan + '</b><span>' + (faltan === 1 ? "día" : "días") + " para tu " + esc(espNombre(st)) + "</span></div>"
        : '<h2 class="page-title">Tu USMLE, día por día</h2>') +
        '<p class="page-sub">Modo activo: <b>' + esc(espNombre(st)) + '</b> · ' + (isS1 ? 'Pass/Fail (meta referencial ≥ ' + p.objMin + ' %)' : 'objetivo referencial ' + p.objMin + '–' + p.objMax + ' % de aciertos') + (p.fecha ? "" : ' · <button type="button" class="link-gold" data-go-ajustes="1" style="min-height:0;padding:0">configura tu fecha</button>') + '</p>';
      const agg = agregar(D, resp(), st), debil = puntoDebil(agg, isS1), venc = vencidas(D, dia), activo = simGuardado();''',
        1,
        "renderHoy hero & debil",
    )
    s = rep(
        s,
        '''      h += '<button type="button" class="action" data-accion="debil"' + (debil ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-target"/></svg></span><span class="a-main"><span class="a-title">Atacar tu punto débil</span><span class="a-sub">' + (debil ? esc((debil.subtema || BNOM[debil.bucket]) + " · " + debil.p + " % de aciertos") : "Responde al menos 3 preguntas de un tema para detectarlo.") + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      const sims = lsGet(KE("sims"), []);
      if (Array.isArray(sims) && sims.length) {
        const u = sims[sims.length - 1];
        h += '<div class="card" style="margin-top:14px"><div class="card-head"><h3>Último simulacro</h3><span class="badge ' + (u.score >= p.objMin ? "ok" : "warn") + '">' + u.score + ' %</span></div><p class="cfg-help">' + esc(u.titulo) + " · " + u.fecha + " · " + plural(u.total, "pregunta", "preguntas") + '</p></div>';
      }
      h += '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: ' + D.casos.length + " casos, " + Object.keys(D.rx).length + " preguntas y " + D.perlas.length + " perlas pendientes de aprobación del autor.</div>";''',
        '''      const debilTxt = debil ? (debil.subtema || (debil.sistema ? (SISTEMA_NOM[debil.sistema] || debil.sistema) : BNOM[debil.bucket])) : "";
      h += '<button type="button" class="action" data-accion="debil"' + (debil ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-target"/></svg></span><span class="a-main"><span class="a-title">Atacar tu punto débil</span><span class="a-sub">' + (debil ? esc(debilTxt + " · " + debil.p + " % de aciertos") : "Responde al menos 3 preguntas de un tema para detectarlo.") + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      const sims = lsGet(KE("sims"), []);
      if (Array.isArray(sims) && sims.length) {
        const u = sims[sims.length - 1];
        h += '<div class="card" style="margin-top:14px"><div class="card-head"><h3>Último simulacro</h3><span class="badge ' + (u.score >= p.objMin ? "ok" : "warn") + '">' + u.score + ' %</span></div><p class="cfg-help">' + esc(u.titulo) + " · " + u.fecha + " · " + plural(u.total, "pregunta", "preguntas") + '</p></div>';
      }
      const c1 = D.casos.filter((c) => c.step === "1"), q1 = c1.reduce((a, c) => a + c.reactivos.length, 0);
      const c2 = D.casos.filter((c) => c.step === "2ck"), q2 = c2.reduce((a, c) => a + c.reactivos.length, 0);
      h += '<div class="alert info" style="margin-top:14px">Contenido en <b>borrador</b>: Step 1 (' + c1.length + ' casos / ' + q1 + ' preguntas) · Step 2 CK (' + c2.length + ' casos / ' + q2 + ' preguntas) · ' + D.perlas.length + ' perlas pendientes de aprobación del autor.</div>';''',
        1,
        "renderHoy debil & borrador",
    )

    # 8. vinetaHtml & estudiarAhora
    s = rep(
        s,
        '''    function vinetaHtml(c, extra) {
      return '<div class="vineta"><div class="tags"><span class="tag tag-gold">' + esc(BCORTO[bucketDe(c)]) + '</span><span class="tag">' + esc(SISTEMA_NOM[c.sistema] || c.sistema) + "</span>" + (extra || "") + '</div><p lang="en" style="margin:0">' + esc(c.vineta) + "</p></div>";
    }''',
        '''    function vinetaHtml(c, extra) {
      return '<div class="vineta"><div class="tags"><span class="tag tag-gold">' + (c.step === "1" ? "Step 1" : esc(BCORTO[bucketDe(c)])) + '</span><span class="tag">' + esc(SISTEMA_NOM[c.sistema] || c.sistema) + "</span>" + (extra || "") + '</div><p lang="en" style="margin:0">' + esc(c.vineta) + "</p></div>";
    }''',
        1,
        "vinetaHtml",
    )
    s = rep(
        s,
        '''    function estudiarAhora() {
      const D = S.D; if (!D) return;
      if (vencidas(D, hoy())) { S.mazo = "todos"; startTarjetas(); return; }
      startEstudio(itemsDeCasos(barajar(D.casos)).slice(0, 10), "Bloque rápido", "hoy");
    }''',
        '''    function estudiarAhora() {
      const D = S.D; if (!D) return;
      if (vencidas(D, hoy())) { S.mazo = "todos"; startTarjetas(); return; }
      startEstudio(itemsDeCasos(barajar(casosStep(D))).slice(0, 10), "Bloque rápido · " + espNombre(stepActivo()), "hoy");
    }''',
        1,
        "estudiarAhora",
    )

    # 9. renderSim y finalizarSim/mostrarResultado
    s = rep(
        s,
        '''    function renderSim() {
      const D = S.D; if (!D) return;
      const activo = simGuardado();
      let h = "";
      if (activo) h += '<button type="button" class="hero-card" data-reanudar="1" style="margin-top:0"><span class="tag tag-gold">En pausa</span><span class="hero-title">Reanudar: ' + esc(activo.titulo) + '</span><span class="hero-desc">' + Object.keys(activo.resp).length + " de " + activo.items.length + " respondidas · bloque " + activo.bloque + "/" + activo.bloques + " · quedan " + reloj(restante(activo)) + "</span></button>";
      const card = (modo, desc) => { const M = MODOS[modo], disp = disponibles(D, modo); return '<button type="button" class="action" data-modo="' + modo + '"' + (disp ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-' + (M.dist ? "clock" : "target") + '"/></svg></span><span class="a-main"><span class="a-title">' + esc(M.titulo) + '</span><span class="a-sub">' + esc(desc) + " · banco: " + Math.min(disp, M.n) + " de " + M.n + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>'; };
      h += '<div class="mini-label">Formato Step 2 CK (usmle.org, 2026)</div>' + card("bloque", "1 bloque · hasta 20 preguntas · 30 min") + card("medio", "8 bloques de 30 min · descanso 25 min") + card("completo", "16 bloques de 30 min · ~316 preguntas · descanso 55 min");
      h += '<div class="mini-label">Especiales</div>' + card("etica", "Ética, seguridad del paciente y bioestadística") + card("urg", "Casos de urgencias");
      h += '<p class="ref-text" style="margin-top:10px">Reparto por disciplina según el Step 2 CK: Medicina ~50 %, Pediatría ~19 %, GyO ~13 %, Psiquiatría ~10 %, Cirugía ~8 %. Step 1 y Step 3 llegarán en versiones siguientes.</p>';''',
        '''    function renderSim() {
      const D = S.D; if (!D) return;
      const activo = simGuardado(), st = stepActivo(), isS1 = st === "1";
      let h = stepSegHtml();
      if (activo) h += '<button type="button" class="hero-card" data-reanudar="1" style="margin-top:8px"><span class="tag tag-gold">En pausa</span><span class="hero-title">Reanudar: ' + esc(activo.titulo) + '</span><span class="hero-desc">' + Object.keys(activo.resp).length + " de " + activo.items.length + " respondidas · bloque " + activo.bloque + "/" + activo.bloques + " · quedan " + reloj(restante(activo)) + "</span></button>";
      const card = (modo, desc) => { const M = MODOS[modo], disp = disponibles(D, modo); return '<button type="button" class="action" data-modo="' + modo + '"' + (disp ? "" : " disabled") + '><span class="a-ico"><svg class="ic"><use href="#i-' + ((M.dist || M.distSis) ? "clock" : "target") + '"/></svg></span><span class="a-main"><span class="a-title">' + esc(M.titulo) + '</span><span class="a-sub">' + esc(desc) + " · banco: " + Math.min(disp, M.n) + " de " + M.n + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>'; };
      if (isS1) {
        h += '<div class="mini-label">Formato Step 1 (usmle.org, may 2026 · Pass/Fail)</div>' + card("s1_bloque", "1 bloque · hasta 20 preguntas · 30 min") + card("s1_medio", "7 bloques de 30 min · 140 preguntas · descanso 25 min") + card("s1_completo", "14 bloques de 30 min · 280 preguntas · descanso 55 min");
        h += '<div class="mini-label">Especiales Step 1</div>' + card("s1_mecanismo", "Mecanismos fisiopatológicos y farmacología USAN") + card("s1_etica", "Bioestadística, epidemiología y ética médica");
        h += '<p class="ref-text" style="margin-top:10px">Step 1 usa bloques cronometrados de 30 min (≤ 20 preguntas/bloque) y calificación oficial Pass/Fail. Step 3 llegará en una versión siguiente.</p>';
      } else {
        h += '<div class="mini-label">Formato Step 2 CK (usmle.org, 2026)</div>' + card("bloque", "1 bloque · hasta 20 preguntas · 30 min") + card("medio", "8 bloques de 30 min · descanso 25 min") + card("completo", "16 bloques de 30 min · ~316 preguntas · descanso 55 min");
        h += '<div class="mini-label">Especiales Step 2 CK</div>' + card("etica", "Ética, seguridad del paciente y bioestadística") + card("urg", "Casos de urgencias");
        h += '<p class="ref-text" style="margin-top:10px">Reparto por disciplina según el Step 2 CK: Medicina ~50 %, Pediatría ~19 %, GyO ~13 %, Psiquiatría ~10 %, Cirugía ~8 %. Cambia arriba a Step 1 si entrenas ciencias básicas.</p>';
      }''',
        1,
        "renderSim Step 1 y 2ck",
    )

    s = rep(
        s,
        '''      lista.push({ fecha: dia, modo: sim.modo, titulo: sim.titulo, total: res.total, score: res.score, por: porPct, fatiga: res.fatiga, tProm: res.tPromSeg });
      lsSet(KE("sims"), lista.slice(-30));
      lsSet(KE("sim_ultimo"), { titulo: sim.titulo, fecha: dia, items: sim.items, resp: sim.resp, flags: sim.flags, res });''',
        '''      const stepSim = (MODOS[sim.modo] && MODOS[sim.modo].step) || (/Step 1/.test(sim.titulo || "") ? "1" : "2ck");
      lista.push({ fecha: dia, step: stepSim, modo: sim.modo, titulo: sim.titulo, total: res.total, score: res.score, por: porPct, fatiga: res.fatiga, tProm: res.tPromSeg });
      lsSet(KE("sims"), lista.slice(-30));
      lsSet(KE("sim_ultimo"), { step: stepSim, modo: sim.modo, titulo: sim.titulo, fecha: dia, items: sim.items, resp: sim.resp, flags: sim.flags, res });''',
        1,
        "finalizarSim step",
    )

    s = rep(
        s,
        '''      const res = u.res, p = perfil();
      let h = '<button type="button" class="back" data-volver-sim="1"><svg class="ic"><use href="#i-left"/></svg>Simulacros</button>';
      h += '<div class="card" style="text-align:center;margin-top:6px"><span class="tag tag-gold">' + esc(u.titulo) + '</span><div class="score" style="margin-top:12px">' + res.score + '</div><p class="cfg-help">% de aciertos · ' + res.correctas + " de " + res.total + " correctas · objetivo " + p.objMin + "–" + p.objMax + ' %</p><div class="tags" style="justify-content:center">' +
        '<span class="badge ' + (res.score >= p.objMin ? "ok" : "warn") + '">' + (res.score >= p.objMax ? "Arriba de tu meta" : res.score >= p.objMin ? "Dentro de tu meta" : "Debajo de tu meta") + '</span><span class="badge">' + res.tPromSeg + ' s por pregunta</span><span class="badge">' + plural(res.marcadas, "marcada", "marcadas") + "</span>" + (res.sinResp ? '<span class="badge danger">' + res.sinResp + " sin responder</span>" : "") + "</div></div>";
      h += '<div class="card"><div class="card-head"><h3>Por disciplina</h3></div><div class="heat">' + BUCKETS.filter((b) => res.por[b].n).map((b) => { const s = semaforo(res.por[b].ok, res.por[b].n); return '<div class="heat-cell ' + s + '"><span class="h-name">' + BNOM[b] + "</span><b>" + pct(res.por[b].ok, res.por[b].n) + " %</b><span>" + res.por[b].ok + " de " + res.por[b].n + "</span></div>"; }).join("") + "</div></div>";''',
        '''      const res = u.res, p = perfil(), isS1 = u.step === "1" || /Step 1/.test(u.titulo || "");
      let h = '<button type="button" class="back" data-volver-sim="1"><svg class="ic"><use href="#i-left"/></svg>Simulacros</button>';
      h += '<div class="card" style="text-align:center;margin-top:6px"><span class="tag tag-gold">' + esc(u.titulo) + '</span><div class="score" style="margin-top:12px">' + res.score + '</div><p class="cfg-help">% de aciertos · ' + res.correctas + " de " + res.total + " correctas · " + (isS1 ? "Pass/Fail (ref. ≥ " + p.objMin + " %)" : "objetivo " + p.objMin + "–" + p.objMax + " %") + '</p><div class="tags" style="justify-content:center">' +
        '<span class="badge ' + (res.score >= p.objMin ? "ok" : "warn") + '">' + (isS1 ? (res.score >= p.objMin ? "Tendencia Pass (ref.)" : "Reforzar antes del examen") : (res.score >= p.objMax ? "Arriba de tu meta" : res.score >= p.objMin ? "Dentro de tu meta" : "Debajo de tu meta")) + '</span><span class="badge">' + res.tPromSeg + ' s por pregunta</span><span class="badge">' + plural(res.marcadas, "marcada", "marcadas") + "</span>" + (res.sinResp ? '<span class="badge danger">' + res.sinResp + " sin responder</span>" : "") + "</div></div>";
      const sisKeys = res.porSis ? Object.keys(res.porSis).filter((si) => res.porSis[si].n) : [];
      if (isS1 && sisKeys.length) {
        h += '<div class="card"><div class="card-head"><h3>Por sistema (Step 1)</h3></div><div class="heat">' + sisKeys.map((si) => { const x = res.porSis[si], s = semaforo(x.ok, x.n); return '<div class="heat-cell ' + s + '"><span class="h-name">' + esc(SISTEMA_NOM[si] || si) + "</span><b>" + pct(x.ok, x.n) + " %</b><span>" + x.ok + " de " + x.n + "</span></div>"; }).join("") + "</div></div>";
      } else {
        h += '<div class="card"><div class="card-head"><h3>Por disciplina</h3></div><div class="heat">' + BUCKETS.filter((b) => res.por[b].n).map((b) => { const s = semaforo(res.por[b].ok, res.por[b].n); return '<div class="heat-cell ' + s + '"><span class="h-name">' + BNOM[b] + "</span><b>" + pct(res.por[b].ok, res.por[b].n) + " %</b><span>" + res.por[b].ok + " de " + res.por[b].n + "</span></div>"; }).join("") + "</div></div>";
      }''',
        1,
        "mostrarResultado Step 1",
    )

    # 10. renderCasos
    s = rep(
        s,
        '''    const ETQ = [["alto", "Alto rendimiento"], ["urg", "Urgencias"], ["etica", "Ética y bioestadística"], ["errores", "Solo mis errores"], ["noResueltos", "No resueltos"]];
    function renderCasos() {
      const D = S.D; if (!D) return;
      const R = resp();
      $("f-troncal").innerHTML = [["todas", "Todas"]].concat(BUCKETS.map((b) => [b, BCORTO[b]])).map(([k, l]) => '<button type="button" class="chip' + (S.fT === k ? " on" : "") + '" data-ft="' + k + '">' + l + "</button>").join("");
      $("f-etq").innerHTML = ETQ.map(([k, l]) => '<button type="button" class="chip' + (S.fE[k] ? " on" : "") + '" data-fe="' + k + '" aria-pressed="' + !!S.fE[k] + '">' + l + "</button>").join("");
      const casos = filtrarCasos(D, Object.assign({ troncal: S.fT }, S.fE), R);
      const nR = casos.reduce((a, c) => a + c.reactivos.length, 0);
      let h = '<div class="btn-stack" style="margin-top:4px"><button type="button" class="btn btn-primary" data-practicar="1"' + (casos.length ? "" : " disabled") + ">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "pregunta", "preguntas") + "</button></div>";
      if (!casos.length) h += '<div class="alert">Ningún caso coincide con estos filtros.</div>';
      h += '<div style="margin-top:12px">' + casos.map((c) => {
        const hechos = c.reactivos.filter((r) => R[r.id]).length, malos = c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).length;
        const dot = !hechos ? "" : malos ? (malos === hechos ? " mal" : " parcial") : hechos === c.reactivos.length ? " ok" : " parcial";
        return '<button type="button" class="topic" data-caso="' + esc(c.id) + '"><span class="dot' + dot + '"></span><span class="topic-main"><span class="topic-title" lang="en">' + esc(c.subtema) + '</span><span class="topic-sub">' + esc(BCORTO[bucketDe(c)]) + " · " + plural(c.reactivos.length, "pregunta", "preguntas") + (hechos ? " · " + hechos + " resueltas" : "") + " · " + esc(SISTEMA_NOM[c.sistema] || c.sistema) + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      }).join("") + "</div>";
      $("casos-body").innerHTML = h;
    }''',
        '''    const ETQ = [["alto", "Alto rendimiento"], ["urg", "Urgencias"], ["etica", "Ética y bioestadística"], ["errores", "Solo mis errores"], ["noResueltos", "No resueltos"]];
    const ETQ_S1 = [["alto", "Alto rendimiento"], ["mecanismo", "Mecanismo y fármaco"], ["etica", "Bioestadística y ética"], ["urg", "Urgencias"], ["errores", "Solo mis errores"], ["noResueltos", "No resueltos"]];
    function renderCasos() {
      const D = S.D; if (!D) return;
      const R = resp(), st = stepActivo(), isS1 = st === "1";
      $("casos-step-seg").innerHTML = stepSegHtml();
      $("casos-sub").textContent = isS1
        ? "Viñetas de ciencias básicas integradas (Step 1) por sistema y mecanismo. Retroalimentación inmediata."
        : "Viñetas clínicas en inglés (Step 2 CK), con explicación de cada opción y guía de EE. UU. citada.";
      $("f-prim-lbl").textContent = isS1 ? "Sistema" : "Disciplina";
      if (isS1) {
        const sisList = Array.from(new Set(D.casos.filter((c) => c.step === "1").map((c) => c.sistema)));
        $("f-troncal").innerHTML = [["todos", "Todos"]].concat(sisList.map((k) => [k, SISTEMA_NOM[k] || k])).map(([k, l]) => '<button type="button" class="chip' + (S.fSis === k ? " on" : "") + '" data-fsis="' + esc(k) + '">' + esc(l) + "</button>").join("");
      } else {
        $("f-troncal").innerHTML = [["todas", "Todas"]].concat(BUCKETS.map((b) => [b, BCORTO[b]])).map(([k, l]) => '<button type="button" class="chip' + (S.fT === k ? " on" : "") + '" data-ft="' + k + '">' + l + "</button>").join("");
      }
      const etqList = isS1 ? ETQ_S1 : ETQ;
      $("f-etq").innerHTML = etqList.map(([k, l]) => '<button type="button" class="chip' + (S.fE[k] ? " on" : "") + '" data-fe="' + k + '" aria-pressed="' + !!S.fE[k] + '">' + l + "</button>").join("");
      const filtros = Object.assign({ step: st }, isS1 ? { sistema: S.fSis } : { troncal: S.fT }, S.fE);
      const casos = filtrarCasos(D, filtros, R);
      const nR = casos.reduce((a, c) => a + c.reactivos.length, 0);
      let h = '<div class="btn-stack" style="margin-top:4px"><button type="button" class="btn btn-primary" data-practicar="1"' + (casos.length ? "" : " disabled") + ">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "pregunta", "preguntas") + "</button></div>";
      if (!casos.length) h += '<div class="alert">Ningún caso coincide con estos filtros.</div>';
      h += '<div style="margin-top:12px">' + casos.map((c) => {
        const hechos = c.reactivos.filter((r) => R[r.id]).length, malos = c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).length;
        const dot = !hechos ? "" : malos ? (malos === hechos ? " mal" : " parcial") : hechos === c.reactivos.length ? " ok" : " parcial";
        const tagPri = c.step === "1" ? "Step 1" : BCORTO[bucketDe(c)];
        return '<button type="button" class="topic" data-caso="' + esc(c.id) + '"><span class="dot' + dot + '"></span><span class="topic-main"><span class="topic-title" lang="en">' + esc(c.subtema) + '</span><span class="topic-sub">' + esc(tagPri) + " · " + plural(c.reactivos.length, "pregunta", "preguntas") + (hechos ? " · " + hechos + " resueltas" : "") + " · " + esc(SISTEMA_NOM[c.sistema] || c.sistema) + '</span></span><svg class="ic"><use href="#i-right"/></svg></button>';
      }).join("") + "</div>";
      $("casos-body").innerHTML = h;
    }''',
        1,
        "renderCasos Step 1 y 2ck",
    )

    # 11. renderDiag con Step activo
    s = rep(
        s,
        '''    function renderDiag() {
      $("diag-seg").querySelectorAll("button").forEach((b) => b.classList.toggle("on", b.dataset.dseg === S.dseg));
      $("diag-brecha").classList.toggle("hidden", S.dseg !== "brecha");
      $("diag-ajustes").classList.toggle("hidden", S.dseg !== "ajustes");
      if (S.dseg === "ajustes") { renderAjustes(); return; }
      const D = S.D; if (!D) return;
      const agg = agregar(D, resp()), p = perfil();
      let h = '<div class="card"><div class="card-head"><h3>Mapa de calor por disciplina</h3></div><div class="heat">' + BUCKETS.map((b) => { const t = agg.troncales[b], s = semaforo(t.ok, t.n); return '<div class="heat-cell ' + (s || "") + '"><span class="h-name">' + BNOM[b] + "</span><b>" + (t.n ? pct(t.ok, t.n) + " %" : "—") + "</b><span>" + plural(t.u, "pregunta resuelta", "preguntas resueltas") + "</span></div>"; }).join("") + '</div><p class="ref-text">Semáforo: rojo &lt; 60 % · ámbar 60–74 % · verde ≥ 75 %. Se calcula con todos tus intentos (casos y simulacros).</p></div>';
      h += sistemasHtml(agg);
      h += '<div class="card"><div class="card-head"><h3>Por tema</h3></div>' + (agg.subtemas.length ? '<div class="tabla-wrap"><table class="tabla"><thead><tr><th></th><th>Tema</th><th class="num">Aciertos</th><th class="num">Intentos</th></tr></thead><tbody>' + agg.subtemas.map((s) => { const c = semaforo(s.ok, s.n); return '<tr><td><span class="dot ' + (c === "rojo" ? "mal" : c === "ambar" ? "parcial" : "ok") + '"></span></td><td><span lang="en">' + esc(s.subtema) + '</span><br><small style="color:var(--muted)">' + esc(BCORTO[s.bucket]) + '</small></td><td class="num"><b>' + pct(s.ok, s.n) + ' %</b></td><td class="num">' + s.n + "</td></tr>"; }).join("") + "</tbody></table></div>" : '<p class="cfg-help">Aún no hay respuestas. Empieza con una práctica rápida o un bloque.</p>') + "</div>";
      const sims = (lsGet(KE("sims"), []) || []).slice(-10);
      h += '<div class="card"><div class="card-head"><h3>Simulacros vs. tu meta</h3><span class="badge gold">' + esc(espNombre(p.esp)) + '</span></div>' + (sims.length ? svgEvolucion(sims, p) : '<p class="cfg-help">Haz tu primer simulacro para ver la evolución frente a tu objetivo (' + p.objMin + "–" + p.objMax + ").</p>") + "</div>";
      $("diag-brecha").innerHTML = h;
    }''',
        '''    function renderDiag() {
      $("diag-seg").querySelectorAll("button").forEach((b) => b.classList.toggle("on", b.dataset.dseg === S.dseg));
      $("diag-brecha").classList.toggle("hidden", S.dseg !== "brecha");
      $("diag-ajustes").classList.toggle("hidden", S.dseg !== "ajustes");
      if (S.dseg === "ajustes") { renderAjustes(); return; }
      const D = S.D; if (!D) return;
      const st = stepActivo(), isS1 = st === "1", agg = agregar(D, resp(), st), p = perfil();
      let h = stepSegHtml();
      if (isS1) {
        h += sistemasHtml(agg, "Mapa de calor por sistema (Step 1)") || '<div class="card"><div class="card-head"><h3>Mapa de calor por sistema (Step 1)</h3></div><p class="cfg-help">Aún no hay respuestas de Step 1. Inicia una práctica rápida o un bloque.</p></div>';
      } else {
        h += '<div class="card"><div class="card-head"><h3>Mapa de calor por disciplina</h3></div><div class="heat">' + BUCKETS.map((b) => { const t = agg.troncales[b], s = semaforo(t.ok, t.n); return '<div class="heat-cell ' + (s || "") + '"><span class="h-name">' + BNOM[b] + "</span><b>" + (t.n ? pct(t.ok, t.n) + " %" : "—") + "</b><span>" + plural(t.u, "pregunta resuelta", "preguntas resueltas") + "</span></div>"; }).join("") + '</div><p class="ref-text">Semáforo: rojo &lt; 60 % · ámbar 60–74 % · verde ≥ 75 %. Se calcula con todos tus intentos (casos y simulacros).</p></div>';
        h += sistemasHtml(agg);
      }
      h += '<div class="card"><div class="card-head"><h3>Por tema</h3></div>' + (agg.subtemas.length ? '<div class="tabla-wrap"><table class="tabla"><thead><tr><th></th><th>Tema</th><th class="num">Aciertos</th><th class="num">Intentos</th></tr></thead><tbody>' + agg.subtemas.map((s) => { const c = semaforo(s.ok, s.n); return '<tr><td><span class="dot ' + (c === "rojo" ? "mal" : c === "ambar" ? "parcial" : "ok") + '"></span></td><td><span lang="en">' + esc(s.subtema) + '</span><br><small style="color:var(--muted)">' + esc(isS1 ? (SISTEMA_NOM[s.sistema] || s.sistema) : BCORTO[s.bucket]) + '</small></td><td class="num"><b>' + pct(s.ok, s.n) + ' %</b></td><td class="num">' + s.n + "</td></tr>"; }).join("") + "</tbody></table></div>" : '<p class="cfg-help">Aún no hay respuestas. Empieza con una práctica rápida o un bloque.</p>') + "</div>";
      const allSims = lsGet(KE("sims"), []) || [];
      const stepSims = allSims.filter((m) => (m.step || (/Step 1/.test(m.titulo || "") ? "1" : "2ck")) === st).slice(-10);
      h += '<div class="card"><div class="card-head"><h3>Simulacros vs. tu meta</h3><span class="badge gold">' + esc(espNombre(st)) + '</span></div>' + (stepSims.length ? svgEvolucion(stepSims, p) : '<p class="cfg-help">Haz tu primer simulacro de ' + esc(espNombre(st)) + ' para ver la evolución frente a tu objetivo (' + p.objMin + "–" + p.objMax + " %).</p>") + "</div>";
      $("diag-brecha").innerHTML = h;
    }''',
        1,
        "renderDiag Step 1",
    )
    s = rep(
        s,
        '''    function sistemasHtml(agg) {
      const xs = agg.sistemas.filter((s) => s.n);
      if (!xs.length) return "";
      return '<div class="card"><div class="card-head"><h3>Por sistema</h3></div><div class="heat">' + xs.map((s) => { const c = semaforo(s.ok, s.n); return '<div class="heat-cell ' + (c || "") + '"><span class="h-name">' + esc(SISTEMA_NOM[s.sistema] || s.sistema) + "</span><b>" + pct(s.ok, s.n) + " %</b><span>" + plural(s.n, "intento", "intentos") + "</span></div>"; }).join("") + "</div></div>";
    }''',
        '''    function sistemasHtml(agg, titulo) {
      const xs = agg.sistemas.filter((s) => s.n);
      if (!xs.length) return "";
      return '<div class="card"><div class="card-head"><h3>' + esc(titulo || "Por sistema") + '</h3></div><div class="heat">' + xs.map((s) => { const c = semaforo(s.ok, s.n); return '<div class="heat-cell ' + (c || "") + '"><span class="h-name">' + esc(SISTEMA_NOM[s.sistema] || s.sistema) + "</span><b>" + pct(s.ok, s.n) + " %</b><span>" + plural(s.n, "intento", "intentos") + "</span></div>"; }).join("") + '</div><p class="ref-text">Semáforo: rojo &lt; 60 % · ámbar 60–74 % · verde ≥ 75 %.</p></div>';
    }''',
        1,
        "sistemasHtml titulo",
    )

    # 12. bind() eventos Step 1
    s = rep(
        s,
        '''        if ((el = t("[data-accion]"))) {
          const a = el.dataset.accion, D = S.D;
          if (a === "bloque") startEstudio(itemsDeCasos(barajar(D.casos)).slice(0, 10), "Bloque rápido", "hoy");
          else if (a === "srs") { S.mazo = "todos"; go("perlas"); }
          else if (a === "debil") {
            const d = puntoDebil(agregar(D, resp())); if (!d) return;
            const casos = D.casos.filter((c) => bucketDe(c) === d.bucket && (!d.subtema || c.subtema === d.subtema));
            startEstudio(itemsDeCasos(barajar(casos)), "Punto débil: " + (d.subtema || BNOM[d.bucket]), "hoy");
          }
          return;
        }''',
        '''        if ((el = t("[data-set-step]"))) { setStepActivo(el.dataset.setStep); return; }
        if ((el = t("[data-accion]"))) {
          const a = el.dataset.accion, D = S.D, st = stepActivo();
          if (a === "bloque") startEstudio(itemsDeCasos(barajar(casosStep(D, st))).slice(0, 10), "Bloque rápido · " + espNombre(st), "hoy");
          else if (a === "srs") { S.mazo = "todos"; go("perlas"); }
          else if (a === "debil") {
            const d = puntoDebil(agregar(D, resp(), st), st === "1"); if (!d) return;
            const pool = casosStep(D, st);
            const casos = d.subtema
              ? pool.filter((c) => c.subtema === d.subtema)
              : d.tipo === "sistema"
                ? pool.filter((c) => c.sistema === d.sistema)
                : pool.filter((c) => bucketDe(c) === d.bucket);
            const nom = d.subtema || (d.sistema ? (SISTEMA_NOM[d.sistema] || d.sistema) : BNOM[d.bucket]);
            startEstudio(itemsDeCasos(barajar(casos)), "Punto débil: " + nom, "hoy");
          }
          return;
        }''',
        1,
        "bind data-set-step & accion",
    )
    s = rep(
        s,
        '''        if ((el = t("[data-ft]"))) { S.fT = el.dataset.ft; renderCasos(); return; }
        if ((el = t("[data-fe]"))) { const k = el.dataset.fe; S.fE[k] = !S.fE[k]; renderCasos(); return; }
        if ((el = t("[data-practicar]"))) { startEstudio(itemsDeCasos(filtrarCasos(S.D, Object.assign({ troncal: S.fT }, S.fE), resp())), "Casos filtrados", "casos"); return; }''',
        '''        if ((el = t("[data-ft]"))) { S.fT = el.dataset.ft; renderCasos(); return; }
        if ((el = t("[data-fsis]"))) { S.fSis = el.dataset.fsis; renderCasos(); return; }
        if ((el = t("[data-fe]"))) { const k = el.dataset.fe; S.fE[k] = !S.fE[k]; renderCasos(); return; }
        if ((el = t("[data-practicar]"))) {
          const st = stepActivo(), filtros = Object.assign({ step: st }, st === "1" ? { sistema: S.fSis } : { troncal: S.fT }, S.fE);
          startEstudio(itemsDeCasos(filtrarCasos(S.D, filtros, resp())), "Casos " + espNombre(st), "casos");
          return;
        }''',
        1,
        "bind data-fsis & data-practicar",
    )
    s = rep(
        s,
        '''          else if (acc === "debil" && S.D) {
            const d = puntoDebil(agregar(S.D, resp()));
            if (d) { S.fT = d.bucket; go("casos"); } else go("casos");
          } else go("hoy");''',
        '''          else if (acc === "debil" && S.D) {
            const st = stepActivo(), d = puntoDebil(agregar(S.D, resp(), st), st === "1");
            if (st === "1") { S.fSis = (d && d.sistema) || el.dataset.usSis || "todos"; }
            else if (d) { S.fT = d.bucket; }
            go("casos");
          } else go("hoy");''',
        1,
        "bind data-us-go debil",
    )

    # 13. Self-tests 67..73 (+ integridad = 74)
    s = rep(
        s,
        '''        await t("67. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\\n"), nat = new RegExp("\\\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\\\s*\\\\(");
          const b = ($("btn-run-selftest").textContent.match(/\\((\\d+)\\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\\((\\d+) pruebas\\)/) || [])[1];
          return !nat.test(src) && Number(b) === USMLE_CFG.tests && Number(h) === USMLE_CFG.tests && out.length + 1 === USMLE_CFG.tests;
        });
      } finally {
        store = realStore; S.run = realRun; S.sim = realSim;''',
        '''        await t("67. Banco real Step 1: ≥ 35 casos, ≥ 40 preguntas (step 1), ≥ 50 perlas y sin sesgo", () => {
          const c1 = S.D ? S.D.casos.filter((c) => c.step === "1") : [], q1 = c1.reduce((a, c) => a + c.reactivos.length, 0);
          const sg = SCH.sesgoCorrectas(S.D ? S.D.bancos : []);
          return c1.length >= 35 && q1 >= 40 && S.D.perlas.length >= 50 && !sg.sesgo;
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
        await t("73. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {
          const src = Array.from(document.scripts).map((s) => s.textContent).join("\\n"), nat = new RegExp("\\\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\\\s*\\\\(");
          const b = ($("btn-run-selftest").textContent.match(/\\((\\d+)\\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\\((\\d+) pruebas\\)/) || [])[1];
          return !nat.test(src) && Number(b) === USMLE_CFG.tests && Number(h) === USMLE_CFG.tests && out.length + 1 === USMLE_CFG.tests;
        });
      } finally {
        store = realStore; S.run = realRun; S.sim = realSim; S.fT = "todas"; S.fSis = "todos";''',
        1,
        "selftests 67-73",
    )

    p.write_text(s, encoding="utf-8")
    print("OK apps/usmle/index.html -> v1.4 (73 pruebas)")


def patch_hub():
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    s = rep(
        s,
        '''        {
          id: "usmle",
          name: "Preparación USMLE (EE. UU.)",
          appName: "USMLE Assist",
          version: "v1.3",
          status: "live",
          group: "spec",
          href: "./apps/usmle/",
          icon: "./apps/usmle/icon.svg",
          desc: "Preparación offline para el USMLE Step 2 CK: plan de estudio de 14 días sincronizado con Ritmo, bloques de 30 minutos con candado, bolsa de descanso, perlas SM-2 y diagnóstico por disciplina y sistema. No afiliado a la FSMB ni al NBME · banco en borrador.",
          tags: ["Plan · Step 2 CK · 30 min", "Simulacros · SRS", "67 pruebas"],
          keywords: ["usmle", "step", "step 2", "ck", "nbme", "fsmb", "ecfmg", "eeuu", "estados unidos", "ingles", "simulacro", "bloques", "perlas", "srs", "match"]
        }''',
        '''        {
          id: "usmle",
          name: "Preparación USMLE (EE. UU.)",
          appName: "USMLE Assist",
          version: "v1.4",
          status: "live",
          group: "spec",
          href: "./apps/usmle/",
          icon: "./apps/usmle/icon.svg",
          desc: "Preparación offline para USMLE Step 1 (Pass/Fail, 14 bloques de 30 min) y Step 2 CK (16 bloques de 30 min): plan de estudio de 14 días sincronizado con Ritmo, bloques con candado, bolsa de descanso, perlas SM-2 y diagnóstico por sistema y disciplina. No afiliado a la FSMB ni al NBME · banco en borrador.",
          tags: ["Step 1 · Step 2 CK", "Bloques 30 min · SRS", "73 pruebas"],
          keywords: ["usmle", "step", "step 1", "step 2", "ck", "pass fail", "basicas", "nbme", "fsmb", "ecfmg", "eeuu", "estados unidos", "ingles", "simulacro", "bloques", "perlas", "srs", "match"]
        }''',
        1,
        "Hub usmle card",
    )
    p.write_text(s, encoding="utf-8")
    print("OK index.html (Hub) -> usmle v1.4")


def patch_e2e():
    p = ROOT / "pruebas" / "e2e_ra.cjs"
    s = p.read_text(encoding="utf-8")
    s = rep(
        s,
        '''    const usSelf = await usPage.evaluate(async () => { try { const r = await window.USMLE_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('USMLE: autodiagnóstico 67/67 + integridad', usSelf === '68/68', String(usSelf));''',
        '''    await usPage.addLocatorHandler(usPage.locator('#sheet.open #sheet-x'), async (b) => { await b.click(); await usPage.waitForTimeout(200); });
    const usSelf = await usPage.evaluate(async () => { try { const r = await window.USMLE_SELF_TEST_RUN(); return r && (r.filter((x) => x.pass).length + '/' + r.length); } catch (x) { return 'error: ' + x.message; } });
    ok('USMLE v1.4: autodiagnóstico 73/73 + integridad', usSelf === '74/74', String(usSelf));
    await usPage.evaluate(() => { const sx = document.getElementById('sheet-x'); const s = document.getElementById('sheet'); if (s && s.classList.contains('open') && sx) sx.click(); });
    await usPage.click('#tab-hoy [data-set-step="1"]');
    await usPage.waitForTimeout(200);
    await usPage.click('.nav-btn[data-tab="sim"]');
    await usPage.waitForSelector('#tab-sim.active [data-modo="s1_completo"]', { timeout: 4000 });
    const s1SimOk = await usPage.evaluate(() => !!document.querySelector('[data-modo="s1_bloque"]') && !!document.querySelector('[data-modo="s1_completo"]') && /Step 1/.test(document.getElementById('sim-body').textContent));
    ok('USMLE v1.4: selector Step 1 activa simulacros oficiales (14 bloques / 280 q Pass/Fail)', s1SimOk);
    await usPage.click('.nav-btn[data-tab="casos"]');
    await usPage.waitForSelector('#tab-casos.active [data-caso^="usmle_stepone_"]', { timeout: 4000 });
    const s1CasosCount = await usPage.evaluate(() => document.querySelectorAll('#casos-body .topic[data-caso^="usmle_stepone_"]').length);
    ok('USMLE v1.4: Casos Step 1 carga las 36 viñetas de ciencias básicas', s1CasosCount === 36, String(s1CasosCount));
    await usPage.click('#tab-casos [data-set-step="2ck"]');
    await usPage.click('.nav-btn[data-tab="hoy"]');''',
        1,
        "e2e usmle selftest + step 1",
    )
    s = rep(
        s,
        '''    const usCache = await usPage.evaluate(async () => { try { return (await (await caches.open('usmle-v1.3')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('USMLE: caché usmle-v1.3 con index, esquema, núcleo, ra-ritmo, ra-ds (escritorio) y bancos', ['/apps/usmle/', '/apps/usmle/usmle-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-ds-1.0.css', '/apps/usmle/data/manifest-index.json', '/apps/usmle/data/med.json', '/apps/usmle/data/perlas-us.json'].every((x) => usCache.includes(x) || usCache.includes(x + 'index.html')), usCache.join(', '));''',
        '''    const usCache = await usPage.evaluate(async () => { try { return (await (await caches.open('usmle-v1.4')).keys()).map((q) => new URL(q.url).pathname); } catch (_) { return []; } });
    ok('USMLE: caché usmle-v1.4 con index, esquema, núcleo, ra-ritmo, ra-ds (escritorio), step1.json y bancos', ['/apps/usmle/', '/apps/usmle/usmle-schema-1.0.js', '/core/ra-core-1.1.js', '/core/ra-ritmo-1.0.js', '/core/ra-ds-1.0.css', '/apps/usmle/data/manifest-index.json', '/apps/usmle/data/med.json', '/apps/usmle/data/step1.json', '/apps/usmle/data/perlas-us.json'].every((x) => usCache.includes(x) || usCache.includes(x + 'index.html')), usCache.join(', '));''',
        1,
        "e2e usmle cache v1.4",
    )
    p.write_text(s, encoding="utf-8")
    print("OK pruebas/e2e_ra.cjs -> usmle-v1.4 (74/74 + Step 1)")


if __name__ == "__main__":
    patch_sw()
    patch_usmle_html()
    patch_hub()
    patch_e2e()
    print("PATCH USMLE v1.4 COMPLETO")
