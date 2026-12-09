#!/usr/bin/env python3
"""Parche ENARM Assist v1.11 -> v1.12 (integra Volúmenes 1–5 y filtros por volumen/búsqueda)."""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW_PATH = os.path.join(ROOT, "apps", "enarm", "sw.js")
HTML_PATH = os.path.join(ROOT, "apps", "enarm", "index.html")


def rep(src, old, new, label, count=1):
    n = src.count(old)
    if n != count:
        raise AssertionError(f"[{label}] esperado {count} coincidencia(s), halladas {n}")
    return src.replace(old, new, count)


def patch_sw():
    with io.open(SW_PATH, "r", encoding="utf-8") as f:
        src = f.read()

    src = rep(src, 'const CACHE_NAME = "enarm-v1.11";', 'const CACHE_NAME = "enarm-v1.12";', "sw CACHE_NAME")
    src = rep(
        src,
        '  "./data/ingles-medico.json",\n  "./data/srs-perlas-mx.json"\n];',
        '  "./data/ingles-medico.json",\n  "./data/srs-perlas-mx.json",\n  "./data/vol1-enarm.json",\n  "./data/vol2-enarm.json",\n  "./data/vol3-enarm.json",\n  "./data/vol4-enarm.json",\n  "./data/vol5-enarm.json",\n  "./data/srs-perlas-vol1-5.json"\n];',
        "sw CORE_ASSETS",
    )

    with io.open(SW_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(src)
    print("OK sw.js -> enarm-v1.12")


def patch_html():
    with io.open(HTML_PATH, "r", encoding="utf-8") as f:
        src = f.read()

    # 1. Etiquetas de versión visibles y pie
    src = rep(src, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.11</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.12</span></h1>', "ver-pill")
    src = rep(src, '<h4>Autodiagnóstico (72 pruebas)</h4>', '<h4>Autodiagnóstico (74 pruebas)</h4>', "selftest h4")
    src = rep(src, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (72)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (74)</button>', "selftest btn")
    src = rep(src, '<b>ENARM Assist <span id="about-ver">v1.11</span> · Parte de Resident Assist.</b>', '<b>ENARM Assist <span id="about-ver">v1.12</span> · Parte de Resident Assist.</b>', "about-ver")
    src = rep(src, '<div class="app-foot">ENARM Assist v1.11 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.12 · Offline · Contenido en borrador</div>', "app-foot")

    # 2. Filtros HTML en #tab-casos
    src = rep(
        src,
        '        <div class="mini-label">Troncal</div>\n        <div class="chips" id="f-troncal"></div>',
        '        <div class="mini-label">Buscar</div>\n        <input type="search" id="f-q" placeholder="Buscar por subtema, patología o GPC/NOM…" aria-label="Buscar casos" />\n        <div class="mini-label" style="margin-top:10px">Banco / Volumen</div>\n        <div class="chips" id="f-vol"></div>\n        <div class="mini-label" style="margin-top:6px">Troncal</div>\n        <div class="chips" id="f-troncal"></div>',
        "casos filters html",
    )

    # 3. Configuración JS
    src = rep(
        src,
        '    const ENARM_CFG = { id: "enarm", version: "1.11", cacheName: "enarm-v1.11", prefix: "ra_v1_enarm_", tests: 72, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
        '    const ENARM_CFG = { id: "enarm", version: "1.12", cacheName: "enarm-v1.12", prefix: "ra_v1_enarm_", tests: 74, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
        "ENARM_CFG",
    )

    # 4. ASSIST_NOM ampliado
    src = rep(
        src,
        'const ASSIST_NOM = { mi: "MI Assist", gyo: "GyO Assist", pedi: "Pedi Assist", cx: "Cx Assist", tyo: "TyO Assist", urg: "Urg Assist", mg: "MG Assist", anest: "Anest Assist", psiq: "Psiq Assist", geri: "Geri Assist", uci: "UCI Assist" };',
        'const ASSIST_NOM = { mi: "MI Assist", gyo: "GyO Assist", pedi: "Pedi Assist", cx: "Cx Assist", tyo: "TyO Assist", urg: "Urg Assist", mg: "MG Assist", anest: "Anest Assist", psiq: "Psiq Assist", geri: "Geri Assist", uci: "UCI Assist", orl: "ORL Assist", oftalmo: "Oftalmo Assist", radio: "Radio Assist", derma: "Derma Assist" };',
        "ASSIST_NOM",
    )

    # 5. Estado S, indexar() y cargar()
    src = rep(
        src,
        '    const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };\n'
        '    function indexar(bancos, perlasFile) {\n'
        '      const D = { bancos: bancos, casos: [], caso: {}, rx: {}, perlas: [], mazos: [], errores: [] };\n'
        '      bancos.forEach((b) => (b.casos_seriados || []).forEach((c) => {\n'
        '        D.casos.push(c); D.caso[c.id] = c;\n'
        '        c.reactivos.forEach((r, i) => { D.rx[r.id] = { c: c, r: r, n: i }; });\n'
        '      }));\n'
        '      if (perlasFile) { D.perlas = perlasFile.perlas.slice(); D.mazos = perlasFile.mazos.slice(); }\n'
        '      return D;\n'
        '    }\n'
        '    async function getJSON(url) { const r = await fetch(url, { cache: "no-cache" }); if (!r.ok) throw new Error(url + " · " + r.status); return r.json(); }\n'
        '    async function cargar() {\n'
        '      if (!SCH) throw new Error("No cargó el esquema (enarm-schema-1.1.js).");\n'
        '      const ix = await getJSON("./data/manifest-index.json");\n'
        '      const eIx = SCH.validarIndice(ix); if (eIx.length) throw new Error("Índice inválido: " + eIx[0]);\n'
        '      const bancos = [], errores = []; let perlas = null;\n'
        '      for (const b of ix.bancos) {\n'
        '        try {\n'
        '          const j = await getJSON("./data/" + b.archivo);\n'
        '          const e = b.tipo === "perlas" ? SCH.validarPerlas(j) : SCH.validarBanco(j);\n'
        '          if (e.length) { errores.push(b.archivo + ": " + e[0] + (e.length > 1 ? " (+" + (e.length - 1) + ")" : "")); continue; }\n'
        '          if (b.tipo === "perlas") perlas = j; else bancos.push(j);\n'
        '        } catch (err) { errores.push(b.archivo + ": " + err.message); }\n'
        '      }\n'
        '      SCH.validarConjunto(bancos).forEach((e) => errores.push(e));\n'
        '      const D = indexar(bancos, perlas); D.errores = errores;\n'
        '      return D;\n'
        '    }',
        '    const VOL_MOD = { voluno: "vol1", voldos: "vol2", voltres: "vol3", volcuatro: "vol4", volcinco: "vol5" };\n'
        '    const S = { tab: "hoy", D: null, run: null, sim: null, timer: null, last: 0, fV: "todos", fQ: "", cLim: 60, fT: "todas", fD: "todas", fE: {}, mazo: "todos", dseg: "brecha", review: "incorrectas" };\n'
        '    function indexar(bancos, perlasInput) {\n'
        '      const D = { bancos: bancos, casos: [], caso: {}, rx: {}, volDe: {}, perlas: [], mazos: [], errores: [] };\n'
        '      bancos.forEach((b) => {\n'
        '        const vol = VOL_MOD[b.modulo] || "base";\n'
        '        (b.casos_seriados || []).forEach((c) => {\n'
        '          D.casos.push(c); D.caso[c.id] = c; D.volDe[c.id] = vol;\n'
        '          c.reactivos.forEach((r, i) => { D.rx[r.id] = { c: c, r: r, n: i }; });\n'
        '        });\n'
        '      });\n'
        '      const pArr = Array.isArray(perlasInput) ? perlasInput : (perlasInput ? [perlasInput] : []);\n'
        '      const mVistos = {};\n'
        '      pArr.forEach((pf) => {\n'
        '        if (!pf) return;\n'
        '        (pf.mazos || []).forEach((m) => { if (!mVistos[m.id]) { mVistos[m.id] = 1; D.mazos.push(m); } });\n'
        '        (pf.perlas || []).forEach((p) => { D.perlas.push(p); });\n'
        '      });\n'
        '      return D;\n'
        '    }\n'
        '    async function getJSON(url) { const r = await fetch(url, { cache: "no-cache" }); if (!r.ok) throw new Error(url + " · " + r.status); return r.json(); }\n'
        '    async function cargar() {\n'
        '      if (!SCH) throw new Error("No cargó el esquema (enarm-schema-1.1.js).");\n'
        '      const ix = await getJSON("./data/manifest-index.json");\n'
        '      const eIx = SCH.validarIndice(ix); if (eIx.length) throw new Error("Índice inválido: " + eIx[0]);\n'
        '      const bancos = [], perlasFiles = [], errores = [];\n'
        '      const cargados = await Promise.all(ix.bancos.map(async (b) => {\n'
        '        try { return { b, j: await getJSON("./data/" + b.archivo) }; }\n'
        '        catch (err) { return { b, err }; }\n'
        '      }));\n'
        '      for (const item of cargados) {\n'
        '        const b = item.b;\n'
        '        if (item.err) { errores.push(b.archivo + ": " + item.err.message); continue; }\n'
        '        const j = item.j;\n'
        '        const e = b.tipo === "perlas" ? SCH.validarPerlas(j) : SCH.validarBanco(j);\n'
        '        if (e.length) { errores.push(b.archivo + ": " + e[0] + (e.length > 1 ? " (+" + (e.length - 1) + ")" : "")); continue; }\n'
        '        if (b.tipo === "perlas") perlasFiles.push(j); else bancos.push(j);\n'
        '      }\n'
        '      SCH.validarConjunto(bancos).forEach((e) => errores.push(e));\n'
        '      if (SCH.validarConjuntoPerlas) SCH.validarConjuntoPerlas(perlasFiles).forEach((e) => errores.push(e));\n'
        '      const D = indexar(bancos, perlasFiles); D.errores = errores;\n'
        '      return D;\n'
        '    }',
        "S indexar cargar",
    )

    # 6. filtrarCasos con vol y q
    src = rep(
        src,
        '    function esGpcNom(c) { return (c.nom_ref || "").trim() !== "" || (c.etiquetas || []).indexOf("gpc_nom") >= 0; }\n'
        '    function filtrarCasos(D, f, R) {\n'
        '      return D.casos.filter((c) => {\n'
        '        if (f.troncal && f.troncal !== "todas" && c.troncal !== f.troncal) return false;\n'
        '        if (f.gpc && !esGpcNom(c)) return false;\n'
        '        if (f.ingles && c.idioma !== "en") return false;\n'
        '        if (f.alto && !c.enarm_alto_rendimiento) return false;\n'
        '        if (f.urg && (c.etiquetas || []).indexOf("urgencias") < 0) return false;\n'
        '        if (f.dificultad && f.dificultad !== "todas" && !c.reactivos.some((r) => r.dificultad === f.dificultad)) return false;\n'
        '        if (f.errores && !c.reactivos.some((r) => R[r.id] && R[r.id].uok === false)) return false;\n'
        '        if (f.noResueltos && !c.reactivos.some((r) => !R[r.id])) return false;\n'
        '        return true;\n'
        '      });\n'
        '    }',
        '    function normTxt(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, ""); }\n'
        '    function esGpcNom(c) { return (c.nom_ref || "").trim() !== "" || (c.etiquetas || []).indexOf("gpc_nom") >= 0; }\n'
        '    function filtrarCasos(D, f, R) {\n'
        '      const q = f.q ? normTxt(f.q.trim()) : "";\n'
        '      return D.casos.filter((c) => {\n'
        '        if (f.vol && f.vol !== "todos" && (!D.volDe || D.volDe[c.id] !== f.vol)) return false;\n'
        '        if (f.troncal && f.troncal !== "todas" && c.troncal !== f.troncal) return false;\n'
        '        if (f.gpc && !esGpcNom(c)) return false;\n'
        '        if (f.ingles && c.idioma !== "en") return false;\n'
        '        if (f.alto && !c.enarm_alto_rendimiento) return false;\n'
        '        if (f.urg && (c.etiquetas || []).indexOf("urgencias") < 0) return false;\n'
        '        if (f.dificultad && f.dificultad !== "todas" && !c.reactivos.some((r) => r.dificultad === f.dificultad)) return false;\n'
        '        if (f.errores && !c.reactivos.some((r) => R[r.id] && R[r.id].uok === false)) return false;\n'
        '        if (f.noResueltos && !c.reactivos.some((r) => !R[r.id])) return false;\n'
        '        if (q && normTxt((c.subtema || "") + " " + (c.gpc_ref || "") + " " + (c.nom_ref || "") + " " + (c.vineta || "")).indexOf(q) < 0) return false;\n'
        '        return true;\n'
        '      });\n'
        '    }',
        "filtrarCasos",
    )

    # 7. renderCasos con #f-vol, #f-q y paginación
    src = rep(
        src,
        '    function renderCasos() {\n'
        '      const D = S.D; if (!D) return;\n'
        '      const R = resp();\n'
        '      $("f-troncal").innerHTML = [["todas", "Todas"], ["mi", "MI"], ["pedi", "Pedi"], ["gyo", "GyO"], ["cx", "Cx"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fT === k ? " on" : "") + \'" data-ft="\' + k + \'">\' + l + "</button>").join("");\n'
        '      $("f-dif").innerHTML = [["todas", "Todas"], ["facil", "Fácil"], ["media", "Media"], ["dificil", "Difícil"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fD === k ? " on" : "") + \'" data-fd="\' + k + \'">\' + l + "</button>").join("");\n'
        '      $("f-etq").innerHTML = ETQ.map(([k, l]) => \'<button type="button" class="chip\' + (S.fE[k] ? " on" : "") + \'" data-fe="\' + k + \'" aria-pressed="\' + !!S.fE[k] + \'">\' + l + "</button>").join("");\n'
        '      const casos = filtrarCasos(D, Object.assign({ troncal: S.fT, dificultad: S.fD }, S.fE), R);\n'
        '      const nR = casos.reduce((a, c) => a + c.reactivos.filter((r) => S.fD === "todas" || r.dificultad === S.fD).length, 0);\n'
        '      let h = \'<div class="btn-stack" style="margin-top:4px"><button type="button" class="btn btn-primary" data-practicar="1"\' + (casos.length ? "" : " disabled") + ">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "reactivo", "reactivos") + "</button></div>";\n'
        '      if (!casos.length) h += \'<div class="alert">Ningún caso coincide con estos filtros.</div>\';\n'
        '      h += \'<div style="margin-top:12px">\' + casos.map((c) => {\n'
        '        const hechos = c.reactivos.filter((r) => R[r.id]).length, malos = c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).length;\n'
        '        const dot = !hechos ? "" : malos ? (malos === hechos ? " mal" : " parcial") : hechos === c.reactivos.length ? " ok" : " parcial";\n'
        '        return \'<button type="button" class="topic" data-caso="\' + esc(c.id) + \'"><span class="dot\' + dot + \'"></span><span class="topic-main"><span class="topic-title">\' + esc(c.subtema) + \'</span><span class="topic-sub">\' + esc(BCORTO[bucketDe(c)]) + " · " + plural(c.reactivos.length, "pregunta", "preguntas") + (hechos ? " · " + hechos + " resueltas" : "") + (esGpcNom(c) ? " · GPC/NOM" : "") + \'</span></span><svg class="ic"><use href="#i-right"/></svg></button>\';\n'
        '      }).join("") + "</div>";\n'
        '      $("casos-body").innerHTML = h;\n'
        '    }',
        '    const VOL_CHIPS = [["todos", "Todos"], ["base", "Base (94)"], ["vol1", "Vol. 1"], ["vol2", "Vol. 2"], ["vol3", "Vol. 3"], ["vol4", "Vol. 4"], ["vol5", "Vol. 5"]];\n'
        '    function renderCasos() {\n'
        '      const D = S.D; if (!D) return;\n'
        '      const R = resp();\n'
        '      if ($("f-q") && $("f-q").value !== S.fQ) $("f-q").value = S.fQ;\n'
        '      $("f-vol").innerHTML = VOL_CHIPS.map(([k, l]) => \'<button type="button" class="chip\' + (S.fV === k ? " on" : "") + \'" data-fv="\' + k + \'">\' + l + "</button>").join("");\n'
        '      $("f-troncal").innerHTML = [["todas", "Todas"], ["mi", "MI"], ["pedi", "Pedi"], ["gyo", "GyO"], ["cx", "Cx"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fT === k ? " on" : "") + \'" data-ft="\' + k + \'">\' + l + "</button>").join("");\n'
        '      $("f-dif").innerHTML = [["todas", "Todas"], ["facil", "Fácil"], ["media", "Media"], ["dificil", "Difícil"]].map(([k, l]) => \'<button type="button" class="chip\' + (S.fD === k ? " on" : "") + \'" data-fd="\' + k + \'">\' + l + "</button>").join("");\n'
        '      $("f-etq").innerHTML = ETQ.map(([k, l]) => \'<button type="button" class="chip\' + (S.fE[k] ? " on" : "") + \'" data-fe="\' + k + \'" aria-pressed="\' + !!S.fE[k] + \'">\' + l + "</button>").join("");\n'
        '      const casos = filtrarCasos(D, Object.assign({ vol: S.fV, q: S.fQ, troncal: S.fT, dificultad: S.fD }, S.fE), R);\n'
        '      const nR = casos.reduce((a, c) => a + c.reactivos.filter((r) => S.fD === "todas" || r.dificultad === S.fD).length, 0);\n'
        '      let h = \'<div class="btn-stack" style="margin-top:4px"><button type="button" class="btn btn-primary" data-practicar="1"\' + (casos.length ? "" : " disabled") + ">Practicar " + plural(casos.length, "caso", "casos") + " · " + plural(nR, "reactivo", "reactivos") + "</button></div>";\n'
        '      if (!casos.length) h += \'<div class="alert">Ningún caso coincide con estos filtros.</div>\';\n'
        '      const mostrados = casos.slice(0, S.cLim);\n'
        '      h += \'<div style="margin-top:12px">\' + mostrados.map((c) => {\n'
        '        const hechos = c.reactivos.filter((r) => R[r.id]).length, malos = c.reactivos.filter((r) => R[r.id] && R[r.id].uok === false).length;\n'
        '        const dot = !hechos ? "" : malos ? (malos === hechos ? " mal" : " parcial") : hechos === c.reactivos.length ? " ok" : " parcial";\n'
        '        return \'<button type="button" class="topic" data-caso="\' + esc(c.id) + \'"><span class="dot\' + dot + \'"></span><span class="topic-main"><span class="topic-title">\' + esc(c.subtema) + \'</span><span class="topic-sub">\' + esc(BCORTO[bucketDe(c)]) + " · " + plural(c.reactivos.length, "pregunta", "preguntas") + (hechos ? " · " + hechos + " resueltas" : "") + (esGpcNom(c) ? " · GPC/NOM" : "") + \'</span></span><svg class="ic"><use href="#i-right"/></svg></button>\';\n'
        '      }).join("") + "</div>";\n'
        '      if (casos.length > mostrados.length) h += \'<button type="button" class="btn btn-secondary btn-block" data-mas-casos="1" style="margin-top:10px">Mostrar más casos (\' + (casos.length - mostrados.length) + " restantes)</button>";\n'
        '      $("casos-body").innerHTML = h;\n'
        '    }',
        "renderCasos",
    )

    # 8. Eventos bind() para filtros v1.12 y búsqueda
    src = rep(
        src,
        '        if ((el = t("[data-ft]"))) { S.fT = el.dataset.ft; renderCasos(); return; }\n'
        '        if ((el = t("[data-fd]"))) { S.fD = el.dataset.fd; renderCasos(); return; }\n'
        '        if ((el = t("[data-fe]"))) { const k = el.dataset.fe; S.fE[k] = !S.fE[k]; renderCasos(); return; }\n'
        '        if ((el = t("[data-practicar]"))) { const cs = filtrarCasos(S.D, Object.assign({ troncal: S.fT, dificultad: S.fD }, S.fE), resp()); const its = itemsDeCasos(cs).filter((it) => S.fD === "todas" || (S.D.rx[it.rid] && S.D.rx[it.rid].r.dificultad === S.fD)); startEstudio(its, S.fD === "todas" ? "Casos filtrados" : "Casos (" + DIF_NOM[S.fD] + ")", "casos"); return; }',
        '        if ((el = t("[data-fv]"))) { S.fV = el.dataset.fv; S.cLim = 60; renderCasos(); return; }\n'
        '        if ((el = t("[data-mas-casos]"))) { S.cLim += 60; renderCasos(); return; }\n'
        '        if ((el = t("[data-ft]"))) { S.fT = el.dataset.ft; S.cLim = 60; renderCasos(); return; }\n'
        '        if ((el = t("[data-fd]"))) { S.fD = el.dataset.fd; S.cLim = 60; renderCasos(); return; }\n'
        '        if ((el = t("[data-fe]"))) { const k = el.dataset.fe; S.fE[k] = !S.fE[k]; S.cLim = 60; renderCasos(); return; }\n'
        '        if ((el = t("[data-practicar]"))) { const cs = filtrarCasos(S.D, Object.assign({ vol: S.fV, q: S.fQ, troncal: S.fT, dificultad: S.fD }, S.fE), resp()); const its = itemsDeCasos(cs).filter((it) => S.fD === "todas" || (S.D.rx[it.rid] && S.D.rx[it.rid].r.dificultad === S.fD)); startEstudio(its, S.fD === "todas" ? "Casos filtrados" : "Casos (" + DIF_NOM[S.fD] + ")", "casos"); return; }',
        "bind casos click",
    )
    src = rep(
        src,
        '      $("btn-perfil").addEventListener("click", guardarPerfil);',
        '      $("f-q").addEventListener("input", (e) => { S.fQ = e.target.value; S.cLim = 60; renderCasos(); });\n      $("btn-perfil").addEventListener("click", guardarPerfil);',
        "bind #f-q input",
    )

    # 9. Autodiagnóstico: pruebas 65, 71 y nuevas 72, 73, 74
    src = rep(
        src,
        '        await t("65. Bancos v1.11: los 280 reactivos tienen dificultad calibrada 30/50/20 (84/140/56)", () => {\n'
        '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
        '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
        '          return d.total === 280 && d.sin_etiqueta === 0 && d.facil === 84 && d.media === 140 && d.dificil === 56;\n'
        '        });',
        '        await t("65. Bancos v1.12: los 1,708 reactivos tienen dificultad calibrada (F/M/D: 506/903/299)", () => {\n'
        '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
        '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
        '          return d.total === 1708 && d.sin_etiqueta === 0 && d.facil === 506 && d.media === 903 && d.dificil === 299;\n'
        '        });',
        "selftest 65",
    )

    src = rep(
        src,
        '        await t("71. Bancos v1.11: 94 casos / 280 reactivos en borrador sin sesgo de letra (70/70/70/70) y anclas clínicas", () => {\n'
        '          if (!S.D) return false;\n'
        '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
        '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
        '          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;\n'
        '          return S.D.casos.length === 94 && sg.total === 280 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "70/70/70/70" &&\n'
        '            !!acg && /1 mg\\/kg\\/día.*60 mg\\/día/.test(acg.r.opciones[acg.r.correcta]) &&\n'
        '            !!pcm && /15 mg\\/kg por toma.*1,000 mg por toma/.test(pcm.r.opciones[pcm.r.correcta]) &&\n'
        '            !!sep && /1 a 2 L IV/.test(sep.r.opciones[sep.r.correcta]);\n'
        '        });\n'
        '        await t("72. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {\n'
        '          const src = Array.from(document.scripts).map((s) => s.textContent).join("\\n"), nat = new RegExp("\\\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\\\s*\\\\(");\n'
        '          const b = ($("btn-run-selftest").textContent.match(/\\((\\d+)\\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\\((\\d+) pruebas\\)/) || [])[1];\n'
        '          return !nat.test(src) && Number(b) === ENARM_CFG.tests && Number(h) === ENARM_CFG.tests && out.length + 1 === ENARM_CFG.tests;\n'
        '        });',
        '        await t("71. Bancos v1.12: 547 casos / 1,708 reactivos / 1,146 perlas en borrador sin sesgo A/B/C/D y anclas base", () => {\n'
        '          if (!S.D) return false;\n'
        '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
        '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
        '          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;\n'
        '          return S.D.casos.length === 547 && sg.total === 1708 && S.D.perlas.length === 1146 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "441/459/424/384" &&\n'
        '            !!acg && /1 mg\\/kg\\/día.*60 mg\\/día/.test(acg.r.opciones[acg.r.correcta]) &&\n'
        '            !!pcm && /15 mg\\/kg por toma.*1,000 mg por toma/.test(pcm.r.opciones[pcm.r.correcta]) &&\n'
        '            !!sep && /1 a 2 L IV/.test(sep.r.opciones[sep.r.correcta]);\n'
        '        });\n'
        '        await t("72. Volúmenes 1–5 integrados, enlaces válidos, sin Markdown ** y armonización clínica", () => {\n'
        '          if (!S.D) return false;\n'
        '          const volsOk = S.D.bancos.length === 10 && ["vol1", "vol2", "vol3", "vol4", "vol5"].every((v) => S.D.casos.some((c) => S.D.volDe[c.id] === v)) &&\n'
        '            S.D.casos.filter((c) => /^vol/.test(S.D.volDe[c.id])).length === 453;\n'
        '          const sinMd = S.D.casos.every((c) => ![c.subtema, c.vineta, ...c.reactivos.flatMap((r) => [r.pregunta, r.explicacion, ...r.opciones, ...r.descarte_distractores])].some((x) => /\\*\\*/.test(x || ""))) &&\n'
        '            S.D.perlas.every((p) => !/\\*\\*/.test((p.f || "") + (p.r || "")));\n'
        '          const enlacesOk = S.D.casos.every((c) => c.enlace_assist === "" || SCH.ENLACE_RE.test(c.enlace_assist));\n'
        '          const cad1 = S.D.rx.enarm_voluno_c012_r2, cad2 = S.D.rx.enarm_volcuatro_c087_r1;\n'
        '          const pe1 = S.D.rx.enarm_voluno_c062_r4, pe2 = S.D.rx.enarm_volcinco_c050_r4;\n'
        '          const pb = S.D.rx.enarm_voluno_c053_r1, hk1 = S.D.rx.enarm_voluno_c022_r1, hk2 = S.D.rx.enarm_volcuatro_c010_r1;\n'
        '          const kw1 = S.D.caso.enarm_voluno_c055, kw2 = S.D.caso.enarm_volcuatro_c036;\n'
        '          const clinOk = !!cad1 && /3\\.5 mEq\\/L/.test(cad1.r.opciones[cad1.r.correcta]) && !/3\\.3/.test(cad1.r.opciones[cad1.r.correcta]) &&\n'
        '            !!cad2 && /3\\.5 mEq\\/L/.test(cad2.r.opciones[cad2.r.correcta]) &&\n'
        '            !!pe1 && /150 mg\\/día por la noche desde la semana 12/.test(pe1.r.opciones[pe1.r.correcta]) &&\n'
        '            !!pe2 && /150 mg\\/día por la noche desde la semana 12/.test(pe2.r.opciones[pe2.r.correcta]) &&\n'
        '            !!pb && /50–100 mL\\/kg/.test(pb.r.opciones[pb.r.correcta]) &&\n'
        '            !!hk1 && /30 mL IV en 10 minutos/.test(hk1.r.opciones[hk1.r.correcta]) &&\n'
        '            !!hk2 && /30 mL IV en 10 minutos/.test(hk2.r.opciones[hk2.r.correcta]) &&\n'
        '            !!kw1 && /IMSS-395-10/.test(kw1.gpc_ref) && !!kw2 && /IMSS-395-10/.test(kw2.gpc_ref);\n'
        '          return volsOk && sinMd && enlacesOk && clinOk;\n'
        '        });\n'
        '        await t("73. Filtros v1.12 (volumen, búsqueda) y fusión de múltiples bancos de perlas", () => {\n'
        '          if (!S.D) return false;\n'
        '          const v1 = filtrarCasos(S.D, { vol: "vol1" }, {});\n'
        '          const busq = filtrarCasos(S.D, { q: "Kawasaki" }, {});\n'
        '          const pExtra = Object.assign({}, perlasP, { perlas: [Object.assign({}, perlasP.perlas[0], { id: "enarm_p_noms_999" })] });\n'
        '          const dm = indexar([bMi], [perlasP, pExtra]);\n'
        '          return v1.length === 91 && busq.length >= 2 && dm.perlas.length === 31 && dm.mazos.length === 2;\n'
        '        });\n'
        '        await t("74. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {\n'
        '          const src = Array.from(document.scripts).map((s) => s.textContent).join("\\n"), nat = new RegExp("\\\\b(?:al" + "ert|con" + "firm|pro" + "mpt)\\\\s*\\\\(");\n'
        '          const b = ($("btn-run-selftest").textContent.match(/\\((\\d+)\\)/) || [])[1], h = ($("btn-run-selftest").closest(".modal-section").querySelector("h4").textContent.match(/\\((\\d+) pruebas\\)/) || [])[1];\n'
        '          return !nat.test(src) && Number(b) === ENARM_CFG.tests && Number(h) === ENARM_CFG.tests && out.length + 1 === ENARM_CFG.tests;\n'
        '        });',
        "selftest 71-74",
    )

    with io.open(HTML_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(src)
    print("OK index.html -> ENARM Assist v1.12")


if __name__ == "__main__":
    patch_sw()
    patch_html()
