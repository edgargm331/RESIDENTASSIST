# Resident Study v0.8 -> v0.9 (59 pruebas): interacción más fluida y accesible (pedido del médico, 6 dic 2026).
# - «Estudiar ahora» en 1 toque, «Continuar donde me quedé» (clave nueva ra_v1_study_sesion), meta del día y racha (ra_v1_study_diario).
# - 5 pestañas: Inicio · Temario · Practicar (Tarjetas | Preguntas) · Plan · Más.
# - Pantalla enfocada al estudiar con «×» y barra de avance; botón principal fijo abajo; ✓/✗ y aviso hablado al responder.
# - Tarjetas: tocar voltea, deslizar califica; «No la sabía / La sabía» grandes y «Me costó / Muy fácil» chicos (SM-2 igual).
# - Teclado (1–4/A–D, Enter, espacio, flechas, Esc), 44 px, letra de 13 px y prefers-reduced-motion (RA_FLOW 1.0).
# Sin cambios de contenido clínico ni de claves existentes.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ra_flow import ROOT, rd, wr, rep, inject

P = os.path.join(ROOT, "apps", "study", "index.html")
SW = os.path.join(ROOT, "apps", "study", "sw.js")
s = rd(P)

# ---------- Versión, caché y contador ----------
s = rep(s, 'version: "0.8", cacheName: "study-v0.8"', 'version: "0.9", cacheName: "study-v0.9"')
s = rep(s, "tests: 53,", "tests: 59,")
s = rep(s, '<span class="spec-pill" id="ver-pill">v0.8</span>', '<span class="spec-pill" id="ver-pill">v0.9</span>')
s = rep(s, '<span id="about-ver">v0.8</span>', '<span id="about-ver">v0.9</span>')
s = rep(s, "Resident Study v0.8 · Offline", "Resident Study v0.9 · Offline")
s = rep(s, "Autodiagnóstico (53 pruebas)", "Autodiagnóstico (59 pruebas)")
s = rep(s, "Ejecutar pruebas (53)", "Ejecutar pruebas (59)")

# ---------- RA_FLOW ----------
s = inject(s, "const STUDY_CFG = ")
s = rep(s, "  </style>\n  <link rel=\"stylesheet\" href=\"../../core/ra-ds-1.0.css\" />",
        "    body.ra-foco .tab-panel.active .ra-hide-foco { display: none !important; }\n  </style>\n  <link rel=\"stylesheet\" href=\"../../core/ra-ds-1.0.css\" />")

# ---------- Encabezado ----------
s = rep(s, 'id="btn-modulo" type="button" title="Especialidad"', 'id="btn-modulo" type="button" title="Especialidad" aria-label="Cambiar especialidad"')

# ---------- Pestañas: 5 ----------
s = rep(s, '''      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="repaso"><span class="ico"><svg class="ic"><use href="#i-layers"/></svg><span class="nav-count hidden" id="nav-due"></span></span>Repaso</button>
      <button type="button" class="nav-btn" data-tab="practica"><span class="ico"><svg class="ic"><use href="#i-target"/></svg></span>Práctica</button>
      <button type="button" class="nav-btn" data-tab="ajustes"><span class="ico"><svg class="ic"><use href="#i-settings"/></svg></span>Ajustes</button>''',
'''      <button type="button" class="nav-btn" data-tab="repaso"><span class="ico"><svg class="ic"><use href="#i-layers"/></svg><span class="nav-count hidden" id="nav-due"></span></span>Practicar</button>
      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="ajustes"><span class="ico"><svg class="ic"><use href="#i-settings"/></svg></span>Más</button>''')
s = rep(s, '''        <h2 class="page-title">Repaso</h2>
        <p class="page-sub">Tarjetas con repaso espaciado: la app te las muestra justo antes de que se te olviden.</p>''',
'''        <h2 class="page-title ra-hide-foco">Practicar</h2>
        <div class="ra-seg2 ra-hide-foco" role="tablist" aria-label="Qué practicar"><button type="button" role="tab" aria-selected="true" class="on" data-pseg="repaso">Tarjetas</button><button type="button" role="tab" aria-selected="false" data-pseg="practica">Preguntas</button></div>
        <p class="page-sub ra-hide-foco">Tarjetas con repaso espaciado: la app te las muestra justo antes de que se te olviden.</p>''')
s = rep(s, '''        <h2 class="page-title">Práctica</h2>
        <p class="page-sub">Preguntas mezcladas''',
'''        <h2 class="page-title ra-hide-foco">Practicar</h2>
        <div class="ra-seg2 ra-hide-foco" role="tablist" aria-label="Qué practicar"><button type="button" role="tab" aria-selected="false" data-pseg="repaso">Tarjetas</button><button type="button" role="tab" aria-selected="true" class="on" data-pseg="practica">Preguntas</button></div>
        <p class="page-sub ra-hide-foco">Preguntas mezcladas''')
s = rep(s, '<button type="button" class="back" id="tema-back">', '<button type="button" class="back ra-hide-foco" id="tema-back">')
s = rep(s, '<h2 class="page-title" id="tema-title">Tema</h2>\n        <div class="tags" id="tema-tags"></div>\n        <div class="seg" id="tema-seg" role="tablist">',
        '<h2 class="page-title ra-hide-foco" id="tema-title">Tema</h2>\n        <div class="tags ra-hide-foco" id="tema-tags"></div>\n        <div class="seg ra-hide-foco" id="tema-seg" role="tablist">')
s = rep(s, 'const navTab = tab === "tema" ? "temario" : tab;', 'const navTab = tab === "tema" ? "temario" : tab === "practica" ? "repaso" : tab;')

# ---------- Inicio: Estudiar ahora, continuar, meta del día ----------
s = rep(s, '''      body.push('<button type="button" class="hero-card" id="home-repaso"><span class="tag tag-gold"><svg class="ic" style="width:14px;height:14px"><use href="#i-layers"/></svg>Repaso de hoy</span><span class="hero-title">' + (st.pendientes ? plural(st.pendientes, "tarjeta pendiente", "tarjetas pendientes") : "Nada pendiente por hoy") + '</span><span class="hero-desc">' + (st.pendientes ? "Unos minutos al día bastan para no olvidar." : "Abre un tema para sumar tarjetas nuevas a tu repaso.") + "</span></button>");
      const ult = lsGet(KS("ultimo"), null);
      if (ult && ult.mod === S.mod.id && tieneTema(ult.slug)) body.push('<div class="mini-label">Continuar</div>' + topicRow(ult.slug));''',
'''      const hechas = hechasHoy(), rch = rachaStudy(), ses = leerSesion();
      body.push('<div class="ra-meta"><div class="ra-top-txt"><span>Hoy: ' + hechas + " de " + STUDY_CFG.metaDiaria + '</span><span>' + (rch ? "Racha: " + plural(rch, "día", "días") : "Empieza tu racha hoy") + '</span></div><div class="ra-bar" role="progressbar" aria-label="Meta del día" aria-valuemin="0" aria-valuemax="' + STUDY_CFG.metaDiaria + '" aria-valuenow="' + Math.min(hechas, STUDY_CFG.metaDiaria) + '"><i style="width:' + Math.min(100, pct(hechas, STUDY_CFG.metaDiaria)) + '%"></i></div></div>');
      body.push('<button type="button" class="ra-start" id="btn-estudiar"><b>Estudiar ahora</b><span>' + (st.pendientes ? plural(st.pendientes, "tarjeta pendiente", "tarjetas pendientes") + " de tu repaso" : "10 preguntas " + (pf.modo === "residente" && temasCargados().some((x) => S.temas[x].anio === pf.anio) ? "de tus temas de " + esc(pf.anio) : "de todo el temario")) + "</span></button>");
      if (ses) { const sx = sesionTxt(ses); body.push('<button type="button" class="ra-cont" data-reanudar="1"><span class="ra-cont-main"><span class="ra-cont-k">Continuar donde me quedé</span><span class="ra-cont-t">' + esc(sx.t) + '</span><span class="ra-cont-s">' + esc(sx.s) + '</span></span><svg class="ic gold"><use href="#i-right"/></svg></button>'); }
      const ult = lsGet(KS("ultimo"), null);
      if (ult && ult.mod === S.mod.id && tieneTema(ult.slug)) body.push('<div class="mini-label">Último tema abierto</div>' + topicRow(ult.slug));''')

# ---------- Tarjetas ----------
s = rep(s, '''        box.innerHTML = '<div class="card" style="text-align:center"><div class="score">' + R.hechas + '</div><p class="cfg-help">' + (R.libre ? "tarjetas repasadas (práctica libre)" : "tarjetas repasadas. Tu calendario de repaso se actualizó.") + '</p><div class="btn-stack"><button type="button" class="btn btn-primary" data-fin="1">Listo</button></div></div>';
        updateDue(); return;''',
'''        borrarSesion();
        box.innerHTML = '<div class="card" style="text-align:center"><div class="score">' + R.hechas + '</div><p class="cfg-help">' + (R.libre ? "tarjetas repasadas (práctica libre)" : "tarjetas repasadas. Tu calendario de repaso se actualizó.") + '</p><div class="btn-stack"><button type="button" class="btn btn-primary ra-main" data-fin="1">Listo</button>' + (R.ctx === "repaso" ? '<button type="button" class="btn btn-secondary" data-estudiar="preguntas">Seguir con 10 preguntas</button>' : "") + "</div></div>";
        RAFlow.say(plural(R.hechas, "tarjeta repasada", "tarjetas repasadas") + ".");
        updateDue(); return;''')
s = rep(s, '''      let h = '<div class="flash-meta"><span>' + (R.i + 1) + " de " + R.items.length + "</span><span>" + esc(R.ctx === "tema" ? (st ? "Repaso" : "Nueva") : tema.titulo) + '</span></div><div class="flash"><div class="flash-f">' + rich(it.c.f) + "</div>" + (R.shown ? '<div class="flash-r">' + rich(it.c.r) + "</div>" : "") + "</div>";
      if (!R.shown) h += '<div class="btn-stack"><button type="button" class="btn btn-primary" data-card="ver">Mostrar respuesta</button></div>';
      else if (R.libre) h += '<div class="btn-stack"><button type="button" class="btn btn-primary" data-card="sig">Siguiente</button></div>';
      else h += '<div class="grades">' + [[1, "Otra vez"], [3, "Difícil"], [4, "Bien"], [5, "Fácil"]].map(([q, l]) => '<button type="button" class="btn ' + (q === 1 ? "btn-danger" : q === 4 ? "btn-primary" : "btn-secondary") + '" data-q="' + q + '">' + l + "<small>" + intervaloTxt(st, q, dia) + "</small></button>").join("") + "</div>";
      box.innerHTML = h;''',
'''      let h = RAFlow.top({ i: R.i, n: R.items.length, left: "Tarjeta " + (R.i + 1) + " de " + R.items.length, right: esc(R.ctx === "tema" ? (st ? "Repaso" : "Nueva") : tema.titulo), exitAttr: 'data-salir="1"' }) + '<div class="flash" aria-label="Tarjeta. Toca para voltear"><div class="flash-f">' + rich(it.c.f) + "</div>" + (R.shown ? '<div class="flash-r">' + rich(it.c.r) + "</div>" : "") + "</div>";
      if (!R.shown) h += '<p class="ra-hint">Toca la tarjeta para voltearla</p><div class="ra-dock"><button type="button" class="btn btn-primary ra-main" data-card="ver" data-ra-flip="1">Mostrar respuesta</button></div>';
      else if (R.libre) h += '<div class="ra-dock"><button type="button" class="btn btn-primary ra-main" data-card="sig" data-ra-right="1">Siguiente</button></div>';
      else h += '<p class="ra-hint">Desliza: ← No la sabía · La sabía →</p><div class="ra-dock"><div class="ra-g2"><button type="button" class="btn btn-danger" data-q="1" data-ra-left="1">No la sabía<small>' + intervaloTxt(st, 1, dia) + '</small></button><button type="button" class="btn btn-primary" data-q="4" data-ra-right="1">La sabía<small>' + intervaloTxt(st, 4, dia) + '</small></button></div><div class="ra-g-mini"><button type="button" class="btn btn-secondary" data-q="3">Me costó · ' + intervaloTxt(st, 3, dia) + '</button><button type="button" class="btn btn-secondary" data-q="5">Muy fácil · ' + intervaloTxt(st, 5, dia) + "</button></div></div>";
      box.innerHTML = h;
      if (R.shown && R.anunciar) { R.anunciar = false; const fr = box.querySelector(".flash-r"); RAFlow.say("Respuesta: " + (fr ? fr.textContent : "")); }
      guardarSesion();''')
s = rep(s, "      R.hechas++;\n      if (q < 3 && !R.otra.has(key))", "      R.hechas++; sumarHoy();\n      if (q < 3 && !R.otra.has(key))")

# ---------- Preguntas ----------
s = rep(s, '''        box.innerHTML = '<div class="card" style="text-align:center"><div class="score">' + R.ok + "/" + n + '</div><p class="cfg-help">' + p + " % de aciertos. " + (p >= 85 ? "Excelente: considera marcar el tema como dominado." : p >= 60 ? "Vas bien; repasa las explicaciones de las que fallaste." : "Vuelve al resumen y a las tarjetas antes de reintentar.") + '</p><div class="btn-stack"><button type="button" class="btn btn-primary" data-quiz="otra">Intentar de nuevo</button>' + (R.ctx === "tema" ? '<button type="button" class="btn btn-secondary" data-ir="resumen">Volver al resumen</button>' : "") + "</div></div>";
        return;''',
'''        borrarSesion();
        const ne = (R.err || []).length;
        box.innerHTML = '<div class="card" style="text-align:center"><div class="score">' + R.ok + "/" + n + '</div><p class="cfg-help">' + p + " % de aciertos. " + (p >= 85 ? "Excelente: considera marcar el tema como dominado." : p >= 60 ? "Vas bien; repasa las explicaciones de las que fallaste." : "Vuelve al resumen y a las tarjetas antes de reintentar.") + '</p><div class="btn-stack">' + (ne ? '<button type="button" class="btn btn-primary ra-main" data-quiz="errores">Repasar mis errores (' + ne + ")</button>" : "") + '<button type="button" class="btn ' + (ne ? "btn-secondary" : "btn-primary ra-main") + '" data-quiz="otra">Otra ronda</button>' + (R.ctx === "tema" ? '<button type="button" class="btn btn-secondary" data-ir="resumen">Volver al resumen</button>' : "") + "</div></div>";
        RAFlow.say(R.ok + " de " + n + " correctas.");
        return;''')
s = rep(s, '''      let h = '<div class="flash-meta"><span>Pregunta ' + (R.i + 1) + " de " + R.items.length + "</span><span>" + (R.ctx === "tema" ? R.ok + " correctas" : esc(t.titulo)) + '</span></div><div class="card">' ''',
'''      let h = RAFlow.top({ i: R.i + (R.sel != null ? 1 : 0), n: R.items.length, left: "Pregunta " + (R.i + 1) + " de " + R.items.length, right: (R.ctx === "tema" ? R.ok + " correctas" : esc(t.titulo)), exitAttr: 'data-salir="1"' }) + '<div class="card">' ''')
s = rep(s, '''      if (R.sel != null) h += '<div class="btn-stack"><button type="button" class="btn btn-primary" data-quiz="sig">' + (R.i + 1 < R.items.length ? "Siguiente" : "Ver resultado") + "</button></div>";
      box.innerHTML = h;
    }''',
'''      if (R.sel != null) {
        const bien = !!it.ops[R.sel].ok, kOk = it.ops.findIndex((o) => o.ok);
        h += '<div class="alert ' + (bien ? "ok" : "danger") + ' ra-fb"><b>' + (bien ? "Correcto." : "Incorrecto.") + "</b> " + (bien ? "Bien hecho." : "La respuesta correcta es " + LETRAS[kOk] + ".") + "</div>";
        h += '<div class="ra-dock"><button type="button" class="btn btn-primary ra-main" data-quiz="sig">' + (R.i + 1 < R.items.length ? "Siguiente" : "Ver resultado") + "</button></div>";
      }
      box.innerHTML = h;
      guardarSesion();
    }''')
s = rep(s, '''      setProg(it.slug, (x) => { x.q = x.q || { ok: 0, n: 0 }; x.q.n++; if (ok) x.q.ok++; return x; });
      drawQuiz();''',
'''      setProg(it.slug, (x) => { x.q = x.q || { ok: 0, n: 0 }; x.q.n++; if (ok) x.q.ok++; return x; });
      if (!ok) { R.err = R.err || []; R.err.push(R.i); }
      sumarHoy();
      drawQuiz();
      RAFlow.feedback(ok, ok ? "Correcto." : "Incorrecto. La respuesta correcta es " + LETRAS[it.ops.findIndex((o) => o.ok)] + ".", R.box);''')

# ---------- Caso ----------
s = rep(s, '''      let h = '<div class="card"><div class="card-head"><h3 style="font-size:17px">' + esc(c.titulo)''',
'''      let h = RAFlow.top({ i: n.fin ? 1 : 0, n: 1, left: "Caso interactivo", right: "Aciertos: " + R.aciertos + " de " + R.pasos, exitAttr: 'data-salir="1"' }) + '<div class="card"><div class="card-head"><h3 style="font-size:17px">' + esc(c.titulo)''')
s = rep(s, '''        h += '<div class="alert ' + (okFb ? "ok" : "danger") + '">' + (crit ? '<span class="badge danger" style="margin-right:6px">Error crítico</span>' : "") + "<b>" + (okFb ? "Bien." : "Cuidado.") + "</b> " + rich(R.fb.fb) + '</div><div class="btn-stack"><button type="button" class="btn btn-primary" data-caso="seguir">Continuar</button></div>';''',
'''        h += '<div class="alert ' + (okFb ? "ok" : "danger") + ' ra-fb">' + (crit ? '<span class="badge danger" style="margin-right:6px">Error crítico</span>' : "") + "<b>" + (okFb ? "Bien." : "Cuidado.") + "</b> " + rich(R.fb.fb) + '</div><div class="ra-dock"><button type="button" class="btn btn-primary ra-main" data-caso="seguir">Continuar</button></div>';''')
s = rep(s, "    function casoElegir(j) { const R = S.run, n = S.temas[R.slug].caso.nodos[R.nodo]; const o = n.opciones[j]; R.fb = o; R.pasos++; if (o.ok) R.aciertos++; drawCaso(); }",
        '''    function casoElegir(j) { const R = S.run, n = S.temas[R.slug].caso.nodos[R.nodo]; const o = n.opciones[j]; R.fb = o; R.pasos++; if (o.ok) R.aciertos++; drawCaso(); const fbEl = R.box.querySelector(".ra-fb"); RAFlow.feedback(!!o.ok && o.error_critico !== true, fbEl ? fbEl.textContent : "", R.box); }''')

# ---------- Sesión a medias, meta del día y Estudiar ahora ----------
s = rep(s, '''    /* ================= Repaso ================= */
    function renderRepaso() {''',
'''    /* ================= Sesión a medias, meta del día y «Estudiar ahora» (v0.9) ================= */
    function guardarSesion() {
      const R = S.run; if (!R || !S.mod || (R.kind !== "cards" && R.kind !== "quiz") || R.libre) return;
      const i = R.i + (R.kind === "quiz" && R.sel != null ? 1 : 0);
      if (i >= R.items.length) { borrarSesion(); return; }
      lsSet(KS("sesion"), { v: 1, mod: S.mod.id, ctx: R.ctx, kind: R.kind, tema: R.ctx === "tema" ? S.tema : null, i, ok: R.ok || 0, hechas: R.hechas || 0, t: Date.now(),
        items: R.kind === "cards" ? R.items.map((x) => [x.slug, x.c.id]) : R.items.map((x) => [x.slug, x.p.id, x.ops.map((o) => x.p.opciones.indexOf(o))]),
        otra: R.otra ? Array.from(R.otra) : [], err: (R.err || []).filter((k) => k < i) });
    }
    function borrarSesion() { try { store.removeItem(KS("sesion")); } catch (_) {} }
    function leerSesion() {
      const s = lsGet(KS("sesion"), null);
      if (!s || s.v !== 1 || !S.mod || s.mod !== S.mod.id || !Array.isArray(s.items) || !(Date.now() - (s.t || 0) < 3 * 864e5)) return null;
      const items = [];
      for (const it of s.items) {
        const t = S.temas[it[0]]; if (!t) return null;
        if (s.kind === "cards") { const c = t.tarjetas.find((x) => x.id === it[1]); if (!c) return null; items.push({ slug: it[0], c }); }
        else {
          const p = t.preguntas.find((x) => x.id === it[1]); if (!p) return null;
          const ops = (it[2] || []).map((k) => p.opciones[k]);
          if (ops.length !== p.opciones.length || ops.some((o) => !o)) return null;
          items.push({ slug: it[0], p, ops });
        }
      }
      if (!(s.i >= 0 && s.i < items.length)) return null;
      if (s.ctx === "tema" && !tieneTema(s.tema)) return null;
      return Object.assign({}, s, { items });
    }
    function sesionTxt(s) {
      const t = s.ctx === "tema" && S.temas[s.tema] ? S.temas[s.tema].titulo : s.ctx === "practica" ? "Práctica de preguntas" : "Repaso de tarjetas";
      return { t, s: (s.kind === "cards" ? "Tarjeta " : "Pregunta ") + (s.i + 1) + " de " + s.items.length };
    }
    function reanudarSesion() {
      const s = leerSesion();
      if (!s) { borrarSesion(); toast("Esa sesión ya no está disponible."); renderInicio(); return; }
      let box;
      if (s.ctx === "tema") { abrirTema(s.tema, s.kind === "cards" ? "tarjetas" : "preguntas"); box = $("tema-body"); }
      else if (s.ctx === "practica") { go("practica"); box = $("practica-body"); }
      else { go("repaso"); box = $("repaso-body"); }
      S.run = s.kind === "cards"
        ? { ctx: s.ctx, kind: "cards", items: s.items, i: s.i, shown: false, libre: false, box, hechas: s.hechas || 0, otra: new Set(s.otra || []) }
        : { ctx: s.ctx, kind: "quiz", items: s.items, i: s.i, sel: null, ok: s.ok || 0, box, err: s.err || [] };
      if (s.kind === "cards") drawCard(); else drawQuiz();
      window.scrollTo(0, 0);
    }
    function salirSesion() {
      const R = S.run; if (!R) return;
      const ctx = R.ctx, guardada = (R.kind === "cards" || R.kind === "quiz") && !R.libre && !!leerSesion();
      S.run = null;
      if (ctx === "tema") { S.modo = "resumen"; renderModo(); window.scrollTo(0, 0); }
      else go(ctx === "practica" ? "practica" : "repaso");
      toast(guardada ? "Tu avance quedó guardado. Lo retomas desde Inicio." : "Listo.");
    }
    function sumarHoy() {
      const d = lsGet(KS("diario"), {}) || {}, k = hoy(); d[k] = (d[k] || 0) + 1;
      const ks = Object.keys(d).sort(); while (ks.length > 60) delete d[ks.shift()];
      lsSet(KS("diario"), d);
    }
    function hechasHoy() { const d = lsGet(KS("diario"), {}) || {}; return d[hoy()] || 0; }
    function rachaStudy() {
      const d = lsGet(KS("diario"), {}) || {};
      let dia = d[hoy()] ? hoy() : addDays(hoy(), -1), n = 0;
      while (d[dia] && n < 400) { n++; dia = addDays(dia, -1); }
      return n;
    }
    function estudiarPreguntas() {
      const pf = perfil();
      PR.fuente = pf.modo === "residente" && temasCargados().some((x) => S.temas[x].anio === pf.anio) ? "anio" : "todo"; PR.n = 10;
      const pool = poolPractica();
      if (!pool.length) { go("temario"); toast("Elige un tema para empezar."); return; }
      go("practica"); startQuiz(barajar(pool).slice(0, 10), $("practica-body"), "practica"); window.scrollTo(0, 0);
    }
    function estudiarAhora() {
      const cola = colaRepaso(hoy());
      if (cola.length) { go("repaso"); runCards(barajar(cola), $("repaso-body"), "repaso", false); window.scrollTo(0, 0); return; }
      estudiarPreguntas();
    }

    /* ================= Repaso ================= */
    function renderRepaso() {''')
s = rep(s, '''<div class="btn-stack"><button type="button" class="btn btn-primary" id="btn-repaso-start">Empezar repaso</button></div></div><p class="ref-text">Califica con honestidad: «Otra vez» la repite hoy; «Fácil» la aleja más días. Algoritmo SM-2, calculado en tu teléfono.</p>';''',
        '''<div class="btn-stack"><button type="button" class="btn btn-primary" id="btn-repaso-start">Empezar repaso</button></div></div><p class="ref-text">Toca la tarjeta para voltearla y desliza: a la derecha «La sabía», a la izquierda «No la sabía» (la repite hoy). «Muy fácil» la aleja más días. Algoritmo SM-2, calculado en tu teléfono.</p>';''')

# ---------- Clics ----------
s = rep(s, '''        const tp = e.target.closest(".topic[data-slug]"); if (tp) { abrirTema(tp.dataset.slug); return; }
        if (e.target.closest("#home-repaso")) { go("repaso"); return; }''',
'''        const tp = e.target.closest(".topic[data-slug]"); if (tp) { abrirTema(tp.dataset.slug); return; }
        if (e.target.closest("[data-salir]")) { salirSesion(); return; }
        if (e.target.closest("#btn-estudiar")) { estudiarAhora(); return; }
        if (e.target.closest("[data-reanudar]")) { reanudarSesion(); return; }
        const est = e.target.closest("[data-estudiar]"); if (est) { S.run = null; estudiarPreguntas(); return; }
        const pg = e.target.closest("[data-pseg]"); if (pg) { S.run = null; go(pg.dataset.pseg); return; }''')
s = rep(s, '''if (cd.dataset.card === "ver") { S.run.shown = true; drawCard(); }''', '''if (cd.dataset.card === "ver") { S.run.shown = true; S.run.anunciar = true; drawCard(); }''')
s = rep(s, '''if (qz.dataset.quiz === "sig") { S.run.i++; S.run.sel = null; drawQuiz(); window.scrollTo(0, 0); } else {''',
        '''if (qz.dataset.quiz === "sig") { S.run.i++; S.run.sel = null; drawQuiz(); window.scrollTo(0, 0); } else if (qz.dataset.quiz === "errores") { const R0 = S.run, ex = (R0.err || []).map((k) => R0.items[k]).filter(Boolean); startQuiz(ex.map((x) => ({ slug: x.slug, p: x.p })), R0.box, R0.ctx); window.scrollTo(0, 0); } else {''')

# ---------- Configuración: meta diaria ----------
s = rep(s, 'tests: 59, esquema: 1, nuevasPorDia: 10 };', 'tests: 59, esquema: 1, nuevasPorDia: 10, metaDiaria: 20 };')

# ---------- Pruebas nuevas (54–59), antes de la 38 que va al final ----------
s = rep(s, '''        await t("38. Contador de pruebas igual en botón, título y configuración"''',
'''        await t("54. Cinco pestañas; «Practicar» agrupa Tarjetas y Preguntas", () => {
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
        await t("38. Contador de pruebas igual en botón, título y configuración"''')

wr(P, s)

w = rd(SW)
w = rep(w, 'const CACHE_NAME = "study-v0.8";', 'const CACHE_NAME = "study-v0.9";')
wr(SW, w)
print("ok study v0.9")
