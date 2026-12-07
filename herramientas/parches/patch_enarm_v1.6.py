"""Parche ENARM Assist v1.5 -> v1.6: esquema 1.1 con dificultad en 80 reactivos, filtros y desglose."""
import json
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

APP = Path(ROOT) / "apps" / "enarm"
DATA = APP / "data"

# Clasificación clínica calibrada de los 80 reactivos:
# 24 facil (30%), 40 media (50%), 16 dificil (20%).
DIFICULTAD_MAP = {
    # Cx (17: 5 facil, 9 media, 3 dificil)
    "enarm_cx_c001_r1": "facil",
    "enarm_cx_c001_r2": "media",
    "enarm_cx_c001_r3": "facil",
    "enarm_cx_c001_r4": "dificil",
    "enarm_cx_c002_r1": "facil",
    "enarm_cx_c002_r2": "media",
    "enarm_cx_c002_r3": "media",
    "enarm_cx_c003_r1": "media",
    "enarm_cx_c003_r2": "dificil",
    "enarm_cx_c003_r3": "media",
    "enarm_cx_c003_r4": "dificil",
    "enarm_cx_c004_r1": "facil",
    "enarm_cx_c004_r2": "media",
    "enarm_cx_c004_r3": "media",
    "enarm_cx_c005_r1": "facil",
    "enarm_cx_c005_r2": "media",
    "enarm_cx_c005_r3": "media",
    # GyO (17: 5 facil, 8 media, 4 dificil)
    "enarm_gyo_c001_r1": "facil",
    "enarm_gyo_c001_r2": "media",
    "enarm_gyo_c001_r3": "dificil",
    "enarm_gyo_c001_r4": "media",
    "enarm_gyo_c002_r1": "facil",
    "enarm_gyo_c002_r2": "media",
    "enarm_gyo_c002_r3": "media",
    "enarm_gyo_c002_r4": "media",
    "enarm_gyo_c003_r1": "facil",
    "enarm_gyo_c003_r2": "media",
    "enarm_gyo_c003_r3": "facil",
    "enarm_gyo_c004_r1": "facil",
    "enarm_gyo_c004_r2": "media",
    "enarm_gyo_c004_r3": "dificil",
    "enarm_gyo_c005_r1": "media",
    "enarm_gyo_c005_r2": "dificil",
    "enarm_gyo_c005_r3": "dificil",
    # Ingles (12: 3 facil, 7 media, 2 dificil)
    "enarm_ingles_c001_r1": "facil",
    "enarm_ingles_c001_r2": "media",
    "enarm_ingles_c001_r3": "dificil",
    "enarm_ingles_c002_r1": "facil",
    "enarm_ingles_c002_r2": "media",
    "enarm_ingles_c002_r3": "media",
    "enarm_ingles_c003_r1": "media",
    "enarm_ingles_c003_r2": "dificil",
    "enarm_ingles_c003_r3": "media",
    "enarm_ingles_c004_r1": "facil",
    "enarm_ingles_c004_r2": "media",
    "enarm_ingles_c004_r3": "media",
    # MI (18: 7 facil, 7 media, 4 dificil)
    "enarm_mi_c001_r1": "facil",
    "enarm_mi_c001_r2": "media",
    "enarm_mi_c001_r3": "dificil",
    "enarm_mi_c002_r1": "facil",
    "enarm_mi_c002_r2": "media",
    "enarm_mi_c002_r3": "dificil",
    "enarm_mi_c002_r4": "dificil",
    "enarm_mi_c003_r1": "facil",
    "enarm_mi_c003_r2": "facil",
    "enarm_mi_c003_r3": "dificil",
    "enarm_mi_c003_r4": "media",
    "enarm_mi_c004_r1": "facil",
    "enarm_mi_c004_r2": "media",
    "enarm_mi_c004_r3": "media",
    "enarm_mi_c004_r4": "media",
    "enarm_mi_c005_r1": "facil",
    "enarm_mi_c005_r2": "facil",
    "enarm_mi_c005_r3": "media",
    # Pedi (16: 4 facil, 9 media, 3 dificil)
    "enarm_pedi_c001_r1": "media",
    "enarm_pedi_c001_r2": "media",
    "enarm_pedi_c001_r3": "dificil",
    "enarm_pedi_c002_r1": "facil",
    "enarm_pedi_c002_r2": "media",
    "enarm_pedi_c002_r3": "dificil",
    "enarm_pedi_c003_r1": "facil",
    "enarm_pedi_c003_r2": "media",
    "enarm_pedi_c003_r3": "media",
    "enarm_pedi_c004_r1": "facil",
    "enarm_pedi_c004_r2": "media",
    "enarm_pedi_c004_r3": "dificil",
    "enarm_pedi_c004_r4": "media",
    "enarm_pedi_c005_r1": "facil",
    "enarm_pedi_c005_r2": "media",
    "enarm_pedi_c005_r3": "media",
}

assert len(DIFICULTAD_MAP) == 80
counts = {"facil": 0, "media": 0, "dificil": 0}
for v in DIFICULTAD_MAP.values():
    counts[v] += 1
assert counts == {"facil": 24, "media": 40, "dificil": 16}, counts

# 1) Actualizar bancos JSON e indice a schema_version 1.1
seen = set()
for name in [
    "mi-alto-rendimiento.json",
    "pedi-alto-rendimiento.json",
    "gyo-alto-rendimiento.json",
    "cx-alto-rendimiento.json",
    "ingles-medico.json",
]:
    p = DATA / name
    d = json.loads(p.read_text(encoding="utf-8"))
    d["schema_version"] = "1.1"
    for c in d["casos_seriados"]:
        for r in c["reactivos"]:
            rid = r["id"]
            if rid not in DIFICULTAD_MAP:
                raise RuntimeError(f"Falta dificultad para {rid}")
            r["dificultad"] = DIFICULTAD_MAP[rid]
            seen.add(rid)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

assert len(seen) == 80, len(seen)

for meta in ["manifest-index.json", "srs-perlas-mx.json"]:
    p = DATA / meta
    d = json.loads(p.read_text(encoding="utf-8"))
    d["schema_version"] = "1.1"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# 2) Actualizar apps/enarm/sw.js
sw_path = APP / "sw.js"
sw_raw = rd(sw_path)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, 'const CACHE_NAME = "enarm-v1.5";', 'const CACHE_NAME = "enarm-v1.6";')
sw = rep(sw, '"./enarm-schema-1.0.js",', '"./enarm-schema-1.1.js",')
wr(sw_path, eol(sw_raw, sw))

# 3) Actualizar apps/enarm/index.html
html_path = APP / "index.html"
h_raw = rd(html_path)
h = h_raw.replace("\r\n", "\n")

h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.5</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.6</span></h1>')
h = rep(h, '<h4>Autodiagnóstico (64 pruebas)</h4>', '<h4>Autodiagnóstico (67 pruebas)</h4>')
h = rep(h, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (64)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (67)</button>')
h = rep(h, '<b>ENARM Assist <span id="about-ver">v1.5</span> · Parte de Resident Assist.</b>', '<b>ENARM Assist <span id="about-ver">v1.6</span> · Parte de Resident Assist.</b>')
h = rep(h, '<div class="app-foot">ENARM Assist v1.5 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.6 · Offline · Contenido en borrador</div>')
h = rep(h, '<script src="./enarm-schema-1.0.js"></script>', '<script src="./enarm-schema-1.1.js"></script>')
h = rep(
    h,
    'const ENARM_CFG = { id: "enarm", version: "1.5", cacheName: "enarm-v1.5", prefix: "ra_v1_enarm_", tests: 64, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
    'const ENARM_CFG = { id: "enarm", version: "1.6", cacheName: "enarm-v1.6", prefix: "ra_v1_enarm_", tests: 67, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
)
h = rep(h, 'No cargó el esquema (enarm-schema-1.0.js).', 'No cargó el esquema (enarm-schema-1.1.js).')

# Chips de dificultad en #tab-casos
h = rep(
    h,
    '        <div class="mini-label" style="margin-top:6px">Filtros</div>\n'
    '        <div class="chips" id="f-etq"></div>\n'
    '        <div id="casos-body"></div>',
    '        <div class="mini-label" style="margin-top:6px">Dificultad</div>\n'
    '        <div class="chips" id="f-dif"></div>\n'
    '        <div class="mini-label" style="margin-top:6px">Filtros</div>\n'
    '        <div class="chips" id="f-etq"></div>\n'
    '        <div id="casos-body"></div>',
)

# Constantes de dificultad + estado fD
h = rep(
    h,
    '    const BCORTO = { mi: "MI", pedi: "Pedi", gyo: "GyO", cx: "Cx", en: "Inglés" };\n',
    '    const BCORTO = { mi: "MI", pedi: "Pedi", gyo: "GyO", cx: "Cx", en: "Inglés" };\n'
    '    const DIF_NOM = { facil: "Fácil", media: "Media", dificil: "Difícil" };\n'
    '    const DIF_CLS = { facil: "ok", media: "warn", dificil: "danger" };\n'
    '    function difBadge(d) { return d && DIF_NOM[d] ? \'<span class="badge \' + DIF_CLS[d] + \'">\' + DIF_NOM[d] + "</span>" : ""; }\n',
)
h = rep(
    h,
    'const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fT: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };',
    'const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };',
)

# filtrarCasos con dificultad + itemsFiltrados
h = rep(
    h,
    '        if (f.urg && (c.etiquetas || []).indexOf("urgencias") < 0) return false;\n',
    '        if (f.urg && (c.etiquetas || []).indexOf("urgencias") < 0) return false;\n'
    '        if (f.dificultad && f.dificultad !== "todas" && !c.reactivos.some((r) => r.dificultad === f.dificultad)) return false;\n',
)

# Analítica agregar() con porDif + puntoDebil
h = rep(
    h,
    '      const tr = {}; BUCKETS.forEach((b) => { tr[b] = { n: 0, ok: 0, u: 0 }; });\n'
    '      const sub = {};\n'
    '      Object.keys(R).forEach((rid) => {\n'
    '        const e = D.rx[rid]; if (!e) return;\n'
    '        const x = R[rid], b = bucketDe(e.c), key = b + "|" + e.c.subtema;\n'
    '        tr[b].n += x.n || 0; tr[b].ok += x.ok || 0; tr[b].u++;\n'
    '        if (!sub[key]) sub[key] = { key, bucket: b, subtema: e.c.subtema, n: 0, ok: 0, u: 0 };\n'
    '        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;\n'
    '      });\n'
    '      return { troncales: tr, subtemas: Object.values(sub).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n) };',
    '      const tr = {}; BUCKETS.forEach((b) => { tr[b] = { n: 0, ok: 0, u: 0 }; });\n'
    '      const pd = { facil: { n: 0, ok: 0, u: 0 }, media: { n: 0, ok: 0, u: 0 }, dificil: { n: 0, ok: 0, u: 0 } };\n'
    '      const sub = {};\n'
    '      Object.keys(R).forEach((rid) => {\n'
    '        const e = D.rx[rid]; if (!e) return;\n'
    '        const x = R[rid], b = bucketDe(e.c), key = b + "|" + e.c.subtema;\n'
    '        tr[b].n += x.n || 0; tr[b].ok += x.ok || 0; tr[b].u++;\n'
    '        if (e.r.dificultad && pd[e.r.dificultad]) { pd[e.r.dificultad].n += x.n || 0; pd[e.r.dificultad].ok += x.ok || 0; pd[e.r.dificultad].u++; }\n'
    '        if (!sub[key]) sub[key] = { key, bucket: b, subtema: e.c.subtema, n: 0, ok: 0, u: 0 };\n'
    '        sub[key].n += x.n || 0; sub[key].ok += x.ok || 0; sub[key].u++;\n'
    '      });\n'
    '      return { troncales: tr, dif: pd, subtemas: Object.values(sub).sort((a, b) => pct(a.ok, a.n) - pct(b.ok, b.n) || b.n - a.n) };',
)

# calificar() con porDif
h = rep(
    h,
    '      const total = sim.items.length, por = {}; BUCKETS.forEach((b) => { por[b] = { n: 0, ok: 0 }; });\n'
    '      const q = [{ n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }];\n'
    '      let ok = 0, sinResp = 0, marcadas = 0, tSum = 0, tN = 0;\n'
    '      sim.items.forEach((it, k) => {\n'
    '        const e = D.rx[it.rid]; if (!e) return;\n'
    '        const r = sim.resp[k], bien = r === e.r.correcta, b = bucketDe(e.c), qi = Math.min(3, Math.floor((k * 4) / total));\n'
    '        if (r == null) sinResp++;\n'
    '        if (bien) ok++;\n'
    '        por[b].n++; if (bien) por[b].ok++;\n'
    '        q[qi].n++; if (bien) q[qi].ok++;\n'
    '        if (sim.flags[k]) marcadas++;\n'
    '        if (sim.tpo[k]) { tSum += sim.tpo[k]; tN++; }\n'
    '      });\n'
    '      return {\n'
    '        total, correctas: ok, score: total ? Math.round((ok / total) * 1000) / 10 : 0, por,\n'
    '        fatiga: q.map((x) => (x.n ? pct(x.ok, x.n) : null)), tPromSeg: tN ? Math.round(tSum / tN / 1000) : 0, sinResp, marcadas\n'
    '      };',
    '      const total = sim.items.length, por = {}; BUCKETS.forEach((b) => { por[b] = { n: 0, ok: 0 }; });\n'
    '      const porDif = { facil: { n: 0, ok: 0 }, media: { n: 0, ok: 0 }, dificil: { n: 0, ok: 0 } };\n'
    '      const q = [{ n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }, { n: 0, ok: 0 }];\n'
    '      let ok = 0, sinResp = 0, marcadas = 0, tSum = 0, tN = 0;\n'
    '      sim.items.forEach((it, k) => {\n'
    '        const e = D.rx[it.rid]; if (!e) return;\n'
    '        const r = sim.resp[k], bien = r === e.r.correcta, b = bucketDe(e.c), qi = Math.min(3, Math.floor((k * 4) / total));\n'
    '        if (r == null) sinResp++;\n'
    '        if (bien) ok++;\n'
    '        por[b].n++; if (bien) por[b].ok++;\n'
    '        if (e.r.dificultad && porDif[e.r.dificultad]) { porDif[e.r.dificultad].n++; if (bien) porDif[e.r.dificultad].ok++; }\n'
    '        q[qi].n++; if (bien) q[qi].ok++;\n'
    '        if (sim.flags[k]) marcadas++;\n'
    '        if (sim.tpo[k]) { tSum += sim.tpo[k]; tN++; }\n'
    '      });\n'
    '      return {\n'
    '        total, correctas: ok, score: total ? Math.round((ok / total) * 1000) / 10 : 0, por, porDif,\n'
    '        fatiga: q.map((x) => (x.n ? pct(x.ok, x.n) : null)), tPromSeg: tN ? Math.round(tSum / tN / 1000) : 0, sinResp, marcadas\n'
    '      };',
)

# drawEstudio: muestra badge de dificultad junto al encabezado de pregunta
h = rep(
    h,
    '      h += \'<div class="q-meta" style="margin:6px 0 8px">PREGUNTA \' + (e.n + 1) + " DE " + c.reactivos.length + " DEL CASO</div>";',
    '      h += \'<div class="q-meta" style="margin:6px 0 8px;display:flex;align-items:center;justify-content:space-between;gap:8px"><span>PREGUNTA \' + (e.n + 1) + " DE " + c.reactivos.length + " DEL CASO</span>" + difBadge(r.dificultad) + "</div>";',
)

# mostrarResultado: tarjeta Por dificultad + badge en drawReview
h = rep(
    h,
    '      h += \'<div class="card"><div class="card-head"><h3>Por troncal</h3></div><div class="heat">\' + BUCKETS.filter((b) => res.por[b].n).map((b) => { const s = semaforo(res.por[b].ok, res.por[b].n); return \'<div class="heat-cell \' + s + \'"><span class="h-name">\' + BNOM[b] + "</span><b>" + pct(res.por[b].ok, res.por[b].n) + " %</b><span>" + res.por[b].ok + " de " + res.por[b].n + "</span></div>"; }).join("") + "</div></div>";\n',
    '      h += \'<div class="card"><div class="card-head"><h3>Por troncal</h3></div><div class="heat">\' + BUCKETS.filter((b) => res.por[b].n).map((b) => { const s = semaforo(res.por[b].ok, res.por[b].n); return \'<div class="heat-cell \' + s + \'"><span class="h-name">\' + BNOM[b] + "</span><b>" + pct(res.por[b].ok, res.por[b].n) + " %</b><span>" + res.por[b].ok + " de " + res.por[b].n + "</span></div>"; }).join("") + "</div></div>";\n'
    '      if (res.porDif && ["facil", "media", "dificil"].some((d) => res.porDif[d] && res.porDif[d].n)) h += \'<div class="card"><div class="card-head"><h3>Por dificultad</h3></div><div class="heat">\' + ["facil", "media", "dificil"].filter((d) => res.porDif[d] && res.porDif[d].n).map((d) => { const x = res.porDif[d], s = semaforo(x.ok, x.n); return \'<div class="heat-cell \' + s + \'"><span class="h-name">\' + DIF_NOM[d] + "</span><b>" + pct(x.ok, x.n) + " %</b><span>" + x.ok + " de " + x.n + "</span></div>"; }).join("") + "</div></div>";\n',
)
h = rep(
    h,
    '        return \'<div class="card" style="background:var(--tint-1);margin-top:10px"><div class="q-meta">REACTIVO \' + (x.k + 1) + (u.flags[x.k] ? " · MARCADO" : "") + \'</div><details class="vin-det">',
    '        return \'<div class="card" style="background:var(--tint-1);margin-top:10px"><div class="q-meta" style="display:flex;justify-content:space-between;align-items:center"><span>REACTIVO \' + (x.k + 1) + (u.flags[x.k] ? " · MARCADO" : "") + "</span>" + difBadge(r.dificultad) + \'</div><details class="vin-det">',
)

# renderCasos y click [data-fd] / [data-practicar]
h = rep(
    h,
    '      $("f-troncal").innerHTML = [["todas", "Todas"], ["mi", "MI"], ["pedi", "Pedi"], ["gyo", "GyO"], ["cx", "Cx"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fT === k ? " on" : "") + \'" data-ft="\' + k + \'">\' + l + "</button>").join("");\n'
    '      $("f-etq").innerHTML = ETQ.map(([k, l]) => \'<button type="button" class="chip\' + (S.fE[k] ? " on" : "") + \'" data-fe="\' + k + \'" aria-pressed="\' + !!S.fE[k] + \'">\' + l + "</button>").join("");\n'
    '      const casos = filtrarCasos(D, Object.assign({ troncal: S.fT }, S.fE), R);\n'
    '      const nR = casos.reduce((a, c) => a + c.reactivos.length, 0);',
    '      $("f-troncal").innerHTML = [["todas", "Todas"], ["mi", "MI"], ["pedi", "Pedi"], ["gyo", "GyO"], ["cx", "Cx"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fT === k ? " on" : "") + \'" data-ft="\' + k + \'">\' + l + "</button>").join("");\n'
    '      $("f-dif").innerHTML = [["todas", "Todas"], ["facil", "Fácil"], ["media", "Media"], ["dificil", "Difícil"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fD === k ? " on" : "") + \'" data-fd="\' + k + \'">\' + l + "</button>").join("");\n'
    '      $("f-etq").innerHTML = ETQ.map(([k, l]) => \'<button type="button" class="chip\' + (S.fE[k] ? " on" : "") + \'" data-fe="\' + k + \'" aria-pressed="\' + !!S.fE[k] + \'">\' + l + "</button>").join("");\n'
    '      const casos = filtrarCasos(D, Object.assign({ troncal: S.fT, dificultad: S.fD }, S.fE), R);\n'
    '      const nR = casos.reduce((a, c) => a + c.reactivos.filter((r) => S.fD === "todas" || r.dificultad === S.fD).length, 0);',
)

h = rep(
    h,
    '        if ((el = t("[data-ft]"))) { S.fT = el.dataset.ft; renderCasos(); return; }\n'
    '        if ((el = t("[data-fe]"))) { const k = el.dataset.fe; S.fE[k] = !S.fE[k]; renderCasos(); return; }\n'
    '        if ((el = t("[data-practicar]"))) { startEstudio(itemsDeCasos(filtrarCasos(S.D, Object.assign({ troncal: S.fT }, S.fE), resp())), "Casos filtrados", "casos"); return; }',
    '        if ((el = t("[data-ft]"))) { S.fT = el.dataset.ft; renderCasos(); return; }\n'
    '        if ((el = t("[data-fd]"))) { S.fD = el.dataset.fd; renderCasos(); return; }\n'
    '        if ((el = t("[data-fe]"))) { const k = el.dataset.fe; S.fE[k] = !S.fE[k]; renderCasos(); return; }\n'
    '        if ((el = t("[data-practicar]"))) { const cs = filtrarCasos(S.D, Object.assign({ troncal: S.fT, dificultad: S.fD }, S.fE), resp()); const its = itemsDeCasos(cs).filter((it) => S.fD === "todas" || (S.D.rx[it.rid] && S.D.rx[it.rid].r.dificultad === S.fD)); startEstudio(its, S.fD === "todas" ? "Casos filtrados" : "Casos (" + DIF_NOM[S.fD] + ")", "casos"); return; }',
)

# renderDiag: desglose de aciertos por dificultad
h = rep(
    h,
    '      h += \'<div class="card"><div class="card-head"><h3>Por subtema</h3></div>\'',
    '      if (agg.dif && ["facil", "media", "dificil"].some((d) => agg.dif[d] && agg.dif[d].n)) h += \'<div class="card"><div class="card-head"><h3>Acierto por dificultad</h3></div><div class="heat">\' + ["facil", "media", "dificil"].map((d) => { const x = agg.dif[d], s = semaforo(x.ok, x.n); return \'<div class="heat-cell \' + (s || "") + \'"><span class="h-name">\' + DIF_NOM[d] + "</span><b>" + (x.n ? pct(x.ok, x.n) + " %" : "—") + "</b><span>" + plural(x.u, "reactivo resuelto", "reactivos resueltos") + "</span></div>"; }).join("") + "</div></div>";\n'
    '      h += \'<div class="card"><div class="card-head"><h3>Por subtema</h3></div>\'',
)

# Autodiagnóstico: 64 -> 67 pruebas (manteniendo 64 como 67 al final para out.length + 1 === ENARM_CFG.tests)
NEW_TESTS_64_66 = '''        await t("64. Esquema 1.1: valida dificultad (facil/media/dificil) en v1.1 y rechaza valores inválidos", () => {
          const b11 = clonar(bMi); b11.schema_version = "1.1";
          b11.casos_seriados.forEach((c) => c.reactivos.forEach((r, idx) => { r.dificultad = ["facil", "media", "dificil"][idx % 3]; }));
          const bSin = clonar(b11); delete bSin.casos_seriados[0].reactivos[0].dificultad;
          const bMal = clonar(b11); bMal.casos_seriados[0].reactivos[0].dificultad = "extrema";
          return SCH.VERSION === "1.1" && SCH.validarBanco(b11).length === 0 && SCH.validarBanco(bSin).length > 0 && SCH.validarBanco(bMal).length > 0;
        });
        await t("65. Bancos v1.6: los 80 reactivos tienen dificultad y distribucionDificultad es balanceada", () => {
          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;
          const d = SCH.distribucionDificultad(S.D.bancos);
          return d.total === 80 && d.sin_etiqueta === 0 && d.facil >= 20 && d.media >= 30 && d.dificil >= 12 && d.facil + d.media + d.dificil === 80;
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
'''

h = rep(
    h,
    '        await t("64. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
    NEW_TESTS_64_66 + '        await t("67. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
)

wr(html_path, eol(h_raw, h))
print("OK ENARM v1.6 parcheada (80 reactivos F/M/D:", counts, ")")
