# Interacción nueva común de ENARM Assist v1.4 y USMLE Assist v1.2 (deriva de ENARM), 6 dic 2026.
# Pedido del médico: «más accesibles y funcionales, con interacción fluida para cualquier persona».
# - «Estudiar ahora» en 1 toque y «Continuar donde me quedé» (clave nueva ra_v1_<app>_sesion).
# - 5 pestañas: Hoy · Practicar (Casos | Perlas) · Simulacro · Plan · Progreso.
# - Pantalla enfocada con «×» y barra de avance; «Siguiente» fijo abajo; ✓/✗ y aviso hablado; «Repasar mis errores».
# - Perlas: tocar voltea, deslizar califica; «No la sabía / La sabía» grandes y «Me costó / Muy fácil» chicos (SM-2 igual).
# - Teclado, 44 px, letra de 13 px y prefers-reduced-motion (RA_FLOW 1.0). El simulacro no cambia.
# Sin cambios de contenido clínico ni de claves existentes.
import os
from _ra_flow import ROOT, rd, wr, rep, inject


def aplicar(app, cfg, vo, vn, po, pn, unidad, unidad_pl, lbl, extra):
    """app: enarm|usmle; cfg: ENARM_CFG|USMLE_CFG; unidad(_pl): reactivo(s)|pregunta(s); lbl: Reactivo|Pregunta.
    extra: reemplazos propios de cada app [(viejo, nuevo)]."""
    P = os.path.join(ROOT, "apps", app, "index.html")
    SW = os.path.join(ROOT, "apps", app, "sw.js")
    s = rd(P)
    N0 = po  # la prueba «po» (sin diálogos y contador) pasa a ser la «pn» y sigue al final
    nuevas = list(range(po, pn))
    assert len(nuevas) == 6

    # ---------- Versión, caché y contador ----------
    s = rep(s, 'version: "%s", cacheName: "%s-v%s"' % (vo, app, vo), 'version: "%s", cacheName: "%s-v%s"' % (vn, app, vn))
    s = rep(s, "tests: %d," % po, "tests: %d," % pn)
    s = rep(s, 'id="ver-pill">v%s</span>' % vo, 'id="ver-pill">v%s</span>' % vn)
    s = rep(s, '<span id="about-ver">v%s</span>' % vo, '<span id="about-ver">v%s</span>' % vn)
    s = rep(s, " Assist v%s · Offline" % vo, " Assist v%s · Offline" % vn)
    s = rep(s, "Autodiagnóstico (%d pruebas)" % po, "Autodiagnóstico (%d pruebas)" % pn)
    s = rep(s, "Ejecutar pruebas (%d)" % po, "Ejecutar pruebas (%d)" % pn)

    # ---------- RA_FLOW ----------
    s = inject(s, "const %s = " % cfg)

    # ---------- Pestañas: 5 ----------
    s = rep(s, '''      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="sim"><span class="ico"><svg class="ic"><use href="#i-clock"/></svg></span>Sim.</button>
      <button type="button" class="nav-btn" data-tab="casos"><span class="ico"><svg class="ic"><use href="#i-file"/></svg></span>Casos</button>
      <button type="button" class="nav-btn" data-tab="perlas"><span class="ico"><svg class="ic"><use href="#i-layers"/></svg><span class="nav-count hidden" id="nav-due"></span></span>Perlas</button>
      <button type="button" class="nav-btn" data-tab="diag"><span class="ico"><svg class="ic"><use href="#i-chart"/></svg></span>Diagnóstico</button>''',
'''      <button type="button" class="nav-btn" data-tab="casos"><span class="ico"><svg class="ic"><use href="#i-layers"/></svg><span class="nav-count hidden" id="nav-due"></span></span>Practicar</button>
      <button type="button" class="nav-btn" data-tab="sim"><span class="ico"><svg class="ic"><use href="#i-clock"/></svg></span>Simulacro</button>
      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="diag"><span class="ico"><svg class="ic"><use href="#i-chart"/></svg></span>Progreso</button>''')
    seg = lambda on: ('        <div class="ra-seg2" role="tablist" aria-label="Qué practicar"><button type="button" role="tab" aria-selected="%s"%s data-pseg="casos">Casos</button><button type="button" role="tab" aria-selected="%s"%s data-pseg="perlas">Perlas</button></div>\n'
                      % ("true" if on == "casos" else "false", ' class="on"' if on == "casos" else "", "true" if on == "perlas" else "false", ' class="on"' if on == "perlas" else ""))
    s = rep(s, '<section class="tab-panel" id="tab-casos">\n      <div class="pad">\n', '<section class="tab-panel" id="tab-casos">\n      <div class="pad">\n' + seg("casos"))
    s = rep(s, '<section class="tab-panel" id="tab-perlas">\n      <div class="pad">\n', '<section class="tab-panel" id="tab-perlas">\n      <div class="pad">\n' + seg("perlas"))
    s = rep(s, '<h2 class="page-title">Diagnóstico</h2>', '<h2 class="page-title">Progreso</h2>')
    s = rep(s, '<button type="button" data-dseg="brecha" class="on">Brecha</button>', '<button type="button" data-dseg="brecha" class="on">Mi avance</button>')
    s = rep(s, '      document.querySelectorAll(".nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === tab));',
               '      document.querySelectorAll(".nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === navDe(tab)));')
    s = rep(s, "    function salirRun() {", '    function navDe(tab) { return tab === "perlas" ? "casos" : tab; }\n    function salirRun() {')

    # ---------- Hoy: Estudiar ahora y Continuar ----------
    s = rep(s, '''      h += '<div class="kpi-grid"><div class="kpi-card"><span class="q-meta">RACHA</span>''',
'''      const ses = leerSesion();
      h += '<button type="button" class="ra-start" id="btn-estudiar"><b>Estudiar ahora</b><span>' + (venc ? plural(venc, "perla vencida", "perlas vencidas") + " por repasar" : "%s") + "</span></button>";
      if (ses) { const sx = sesionTxt(ses); h += '<button type="button" class="ra-cont" data-continuar="1"><span class="ra-cont-main"><span class="ra-cont-k">Continuar donde me quedé</span><span class="ra-cont-t">' + esc(sx.t) + '</span><span class="ra-cont-s">' + esc(sx.s) + '</span></span><svg class="ic gold"><use href="#i-right"/></svg></button>'; }
      h += '<div class="kpi-grid"><div class="kpi-card"><span class="q-meta">RACHA</span>''' % ("10 %s %s con explicación" % (unidad_pl, "mezclados" if unidad == "reactivo" else "mezcladas")))

    # ---------- Sesión de estudio ----------
    s = rep(s, '''      if (R.i >= R.items.length) {
        box.innerHTML = '<button type="button" class="back" data-fin="1"><svg class="ic"><use href="#i-left"/></svg>Salir</button>''',
'''      if (R.i >= R.items.length) {
        borrarSesion(); RAFlow.say(R.ok + " de " + R.items.length + " correctas.");
        const ne = (R.err || []).length;
        box.innerHTML = '<button type="button" class="back" data-fin="1"><svg class="ic"><use href="#i-left"/></svg>Salir</button>''')
    s = rep(s, '''<div class="btn-stack"><button type="button" class="btn btn-primary" data-fin="1">Listo</button></div></div>';''',
               '''<div class="btn-stack">' + (ne ? '<button type="button" class="btn btn-primary ra-main" data-errores="1">Repasar mis errores (' + ne + ")</button>" : "") + '<button type="button" class="btn ' + (ne ? "btn-secondary" : "btn-primary ra-main") + '" data-fin="1">Listo</button></div></div>';''')
    s = rep(s, '''      let h = '<button type="button" class="back" data-fin="1"><svg class="ic"><use href="#i-left"/></svg>Salir · ' + esc(R.titulo) + "</button>";''',
               '''      let h = RAFlow.top({ i: R.i + (resp ? 1 : 0), n: R.items.length, left: "%s " + (R.i + 1) + " de " + R.items.length, right: esc(R.titulo), exitAttr: 'data-salir="1"' });''' % lbl)
    s = rep(s, '''      if (resp) h += feedbackHtml(c, r, R.sel) + '<div class="btn-stack"><button type="button" class="btn btn-primary" data-esig="1">''',
               '''      if (resp) h += feedbackHtml(c, r, R.sel) + '<div class="ra-dock"><button type="button" class="btn btn-primary ra-main" data-esig="1">''')
    s = rep(s, "      box.innerHTML = h;\n    }\n    function feedbackHtml(c, r, sel) {", "      box.innerHTML = h;\n      guardarSesion();\n    }\n    function feedbackHtml(c, r, sel) {")
    s = rep(s, '''let h = '<div class="fb"><div class="alert ' + (bien ? "ok" : "danger") + '">''', '''let h = '<div class="fb"><div class="alert ' + (bien ? "ok" : "danger") + ' ra-fb">''')
    s = rep(s, '''      registrar(it.rid, j === e.r.correcta, hoy());
      drawEstudio();
    }''', '''      const bien = j === e.r.correcta; if (!bien) { R.err = R.err || []; R.err.push(R.i); }
      registrar(it.rid, bien, hoy());
      drawEstudio();
      RAFlow.feedback(bien, bien ? "Correcto." : "Incorrecto. La respuesta correcta es " + LETRAS[e.r.correcta] + ".", $("run-body"));
    }''')

    # ---------- Perlas ----------
    s = rep(s, '''        box.innerHTML = '<div class="card" style="text-align:center"><div class="score">' + R.hechas + '</div><p class="cfg-help">tarjetas repasadas. Tu calendario se actualizó.</p><div class="btn-stack"><button type="button" class="btn btn-primary" data-fin-cards="1">Listo</button></div></div>';''',
               '''        borrarSesion(); RAFlow.say(plural(R.hechas, "tarjeta repasada", "tarjetas repasadas") + ".");
        box.innerHTML = '<div class="card" style="text-align:center"><div class="score">' + R.hechas + '</div><p class="cfg-help">tarjetas repasadas. Tu calendario se actualizó.</p><div class="btn-stack"><button type="button" class="btn btn-primary ra-main" data-fin-cards="1">Listo</button><button type="button" class="btn btn-secondary" data-accion="bloque">Seguir con 10 %s</button></div></div>';''' % unidad_pl)
    s = rep(s, '''      let h = '<button type="button" class="back" data-fin-cards="1"><svg class="ic"><use href="#i-left"/></svg>Salir</button><div class="flash-meta"><span>' + (R.i + 1) + " de " + R.items.length + "</span><span>" + esc(mz) + (st ? "" : " · nueva") + '</span></div><div class="flash">''',
               '''      let h = RAFlow.top({ i: R.i, n: R.items.length, left: "Tarjeta " + (R.i + 1) + " de " + R.items.length, right: esc(mz) + (st ? "" : " · nueva"), exitAttr: 'data-salir="1"' }) + '<div class="flash" aria-label="Tarjeta. Toca para voltear">''')
    s = rep(s, '''      if (!R.shown) h += '<div class="btn-stack"><button type="button" class="btn btn-primary" data-ver="1">Mostrar respuesta</button></div>';''',
               '''      if (!R.shown) h += '<p class="ra-hint">Toca la tarjeta para voltearla</p><div class="ra-dock"><button type="button" class="btn btn-primary ra-main" data-ver="1" data-ra-flip="1">Mostrar respuesta</button></div>';''')
    s = rep(s, '''      else h += '<div class="grades">' + [[1, "Otra vez"], [3, "Difícil"], [4, "Bien"], [5, "Fácil"]].map(([q, l]) => '<button type="button" class="btn ' + (q === 1 ? "btn-danger" : q === 4 ? "btn-primary" : "btn-secondary") + '" data-q="' + q + '">' + l + "<small>" + intervaloTxt(st, q, dia) + "</small></button>").join("") + "</div>";
      box.innerHTML = h;
    }''', '''      else h += '<p class="ra-hint">Desliza: ← No la sabía · La sabía →</p><div class="ra-dock"><div class="ra-g2"><button type="button" class="btn btn-danger" data-q="1" data-ra-left="1">No la sabía<small>' + intervaloTxt(st, 1, dia) + '</small></button><button type="button" class="btn btn-primary" data-q="4" data-ra-right="1">La sabía<small>' + intervaloTxt(st, 4, dia) + '</small></button></div><div class="ra-g-mini"><button type="button" class="btn btn-secondary" data-q="3">Me costó · ' + intervaloTxt(st, 3, dia) + '</button><button type="button" class="btn btn-secondary" data-q="5">Muy fácil · ' + intervaloTxt(st, 5, dia) + "</button></div></div>";
      box.innerHTML = h;
      if (R.shown && R.anunciar) { R.anunciar = false; const fr = box.querySelector(".flash-r"); RAFlow.say("Respuesta: " + (fr ? fr.textContent : "")); }
      guardarSesion();
    }''')
    s = rep(s, '''if ((el = t("[data-ver]"))) { if (S.run && S.run.kind === "cards") { S.run.shown = true; drawCard(); } return; }''',
               '''if ((el = t("[data-ver]"))) { if (S.run && S.run.kind === "cards") { S.run.shown = true; S.run.anunciar = true; drawCard(); } return; }''')

    # ---------- Clics nuevos ----------
    s = rep(s, '''        const t = (sel) => e.target.closest(sel);
        let el;
        if ((el = t("[data-go-ajustes]")))''', '''        const t = (sel) => e.target.closest(sel);
        let el;
        if ((el = t("[data-salir]"))) { salirSesion(); return; }
        if ((el = t("#btn-estudiar"))) { estudiarAhora(); return; }
        if ((el = t("[data-continuar]"))) { reanudarSesion(); return; }
        if ((el = t("[data-pseg]"))) { go(el.dataset.pseg); return; }
        if ((el = t("[data-errores]"))) { const R0 = S.run; if (R0) startEstudio((R0.err || []).map((k) => R0.items[k]).filter(Boolean), "Mis errores", R0.volver || "hoy"); return; }
        if ((el = t("[data-go-ajustes]")))''')

    # ---------- Funciones de sesión ----------
    s = rep(s, "    /* ================= Simulacro (modo examen) ================= */", '''    /* ================= Sesión a medias y «Estudiar ahora» (RA_FLOW) ================= */
    function guardarSesion() {
      const R = S.run; if (!R || (R.kind !== "estudio" && R.kind !== "cards")) return;
      const i = R.i + (R.kind === "estudio" && R.sel != null ? 1 : 0);
      if (i >= R.items.length) { borrarSesion(); return; }
      lsSet(KE("sesion"), { v: 1, kind: R.kind, i, ok: R.ok || 0, hechas: R.hechas || 0, titulo: R.titulo || "", volver: R.volver || "hoy", t: Date.now(),
        items: R.kind === "cards" ? R.items.map((p) => p.id) : R.items.map((x) => [x.c, x.rid]), otra: R.otra ? Array.from(R.otra) : [], err: (R.err || []).filter((k) => k < i) });
    }
    function borrarSesion() { try { store.removeItem(KE("sesion")); } catch (_) {} }
    function leerSesion() {
      const s = lsGet(KE("sesion"), null), D = S.D;
      if (!D || !s || s.v !== 1 || !Array.isArray(s.items) || !(Date.now() - (s.t || 0) < 3 * 864e5)) return null;
      let items;
      if (s.kind === "cards") { const m = {}; todasPerlas(D).forEach((p) => { m[p.id] = p; }); items = s.items.map((id) => m[id]); }
      else if (s.kind === "estudio") items = s.items.map((x) => (Array.isArray(x) && D.rx[x[1]] ? { c: x[0], rid: x[1] } : null));
      else return null;
      if (!items.length || items.some((x) => !x) || !(s.i >= 0 && s.i < items.length)) return null;
      return Object.assign({}, s, { items });
    }
    function sesionTxt(s) { return s.kind === "cards" ? { t: "Repaso de perlas", s: "Tarjeta " + (s.i + 1) + " de " + s.items.length } : { t: s.titulo || "Práctica", s: "%s " + (s.i + 1) + " de " + s.items.length }; }
    function reanudarSesion() {
      const s = leerSesion();
      if (!s) { borrarSesion(); toast("Esa sesión ya no está disponible."); renderHoy(); return; }
      S.sim = null;
      S.run = s.kind === "cards" ? { kind: "cards", items: s.items, i: s.i, shown: false, hechas: s.hechas || 0, otra: new Set(s.otra || []) }
        : { kind: "estudio", items: s.items, i: s.i, sel: null, ok: s.ok || 0, titulo: s.titulo, volver: s.volver || "hoy", err: s.err || [] };
      S.tab = "run";
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === "tab-run"));
      if (s.kind === "cards") drawCard(); else drawEstudio();
      window.scrollTo(0, 0);
    }
    function salirSesion() {
      const R = S.run; if (!R) return;
      const guardada = !!leerSesion(), v = R.kind === "cards" ? "perlas" : (R.volver || "hoy");
      S.run = null; go(v);
      toast(guardada ? "Tu avance quedó guardado. Lo retomas desde Hoy." : "Listo.");
    }
    function estudiarAhora() {
      const D = S.D; if (!D) return;
      if (vencidas(D, hoy())) { S.mazo = "todos"; startTarjetas(); return; }
      startEstudio(itemsDeCasos(barajar(D.casos)).slice(0, 10), "Bloque rápido", "hoy");
    }

    /* ================= Simulacro (modo examen) ================= */''' % lbl)

    # ---------- Pruebas nuevas, antes de la última (sin diálogos y contador) ----------
    st = "ra_v1_%s_sesion" % app
    tests = '''        const conDT = (fn) => { const D0 = S.D; S.D = DT; try { return fn(); } finally { if (S.D === DT) S.D = D0; } };
        await t("%d. Cinco pestañas; «Practicar» agrupa Casos y Perlas; «Progreso» reemplaza a Diagnóstico", () => {
          const n = document.querySelectorAll(".bottom-nav .nav-btn").length, segs = document.querySelectorAll("#tab-casos [data-pseg], #tab-perlas [data-pseg]").length;
          return n === 5 && segs === 4 && navDe("perlas") === "casos" && navDe("sim") === "sim" && /Progreso/.test($("tab-diag").textContent) && !!document.querySelector('.nav-btn[data-tab="casos"] #nav-due');
        });
        await t("%d. RA_FLOW 1.0: aviso hablado, barra de avance accesible y movimiento reducido", () => {
          RAFlow.say("prueba"); const sr = document.getElementById("ra-sr"), top = RAFlow.top({ i: 1, n: 4, left: "a", right: "b" });
          const rm = Array.from(document.styleSheets).some((ss) => { try { return Array.from(ss.cssRules).some((r) => /reduced-motion/.test(r.conditionText || r.cssText || "")); } catch (_) { return false; } });
          return RAFlow.version === "1.0" && sr && sr.getAttribute("aria-live") === "assertive" && /data-ra-run/.test(top) && /aria-valuenow="1"/.test(top) && /width:25%%/.test(top) && rm;
        });
        await t("%d. Sesión a medias: se guarda en %s y se retoma", () => conDT(() => {
          const items = itemsDeCasos(S.D.casos.slice(0, 6)).slice(0, 3);
          S.run = { kind: "estudio", items, i: 1, sel: 0, ok: 1, titulo: "Prueba", volver: "casos", err: [] };
          guardarSesion(); const s = leerSesion();
          const ok = !!store.getItem("%s") && s && s.i === 2 && s.items.length === 3 && s.items[2].rid === items[2].rid && s.volver === "casos" && / 3 de 3$/.test(sesionTxt(s).s);
          S.run.i = 2; S.run.sel = 1; guardarSesion(); return ok && leerSesion() === null;
        }));
        await t("%d. Perla: tocar voltea y deslizar a la derecha califica «La sabía» (SM-2 = 4)", () => conDT(() => {
          const prevTab = S.tab, prevAct = (document.querySelector(".tab-panel.active") || {}).id, act = (id) => document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === id));
          try {
            lsSet(KE("srs"), {}); const cola = todasPerlas(S.D).slice(0, 2);
            S.sim = null; S.run = { kind: "cards", items: cola.slice(), i: 0, shown: false, hechas: 0, otra: new Set() }; S.tab = "run"; act("tab-run"); drawCard();
            const g1 = RAFlow.gesto(0, 0), volteada = S.run.shown === true && !!$("run-body").querySelector(".flash-r");
            const g2 = RAFlow.gesto(130, 5), st = srs()[cola[0].id];
            return g1 === "voltear" && volteada && g2 === "derecha" && st && st.rep === 1 && S.run.i === 1;
          } finally { act(prevAct); S.tab = prevTab; $("run-body").innerHTML = ""; S.run = null; }
        }));
        await t("%d. Teclado: «1» responde la opción A y Enter pasa a la siguiente", () => conDT(() => {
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
        await t("%d. «Estudiar ahora» en Hoy: un toque al bloque o a las perlas vencidas", () => conDT(() => {
          renderHoy(); const b = $("btn-estudiar");
          return !!b && /Estudiar ahora/.test(b.textContent) && /10 %s/.test(b.textContent) && typeof estudiarAhora === "function";
        }));
''' % (nuevas[0], nuevas[1], nuevas[2], st, st, nuevas[3], nuevas[4], nuevas[5], unidad_pl)
    s = rep(s, 'await t("%d. Sin diálogos nativos' % N0, 'await t("%d. Sin diálogos nativos' % pn)
    i = s.index('        await t("%d. Sin diálogos nativos' % pn)
    s = s[:i] + tests + s[i:]

    for a, b in extra:
        s = rep(s, a, b)
    wr(P, s)

    w = rd(SW)
    w = rep(w, 'const CACHE_NAME = "%s-v%s";' % (app, vo), 'const CACHE_NAME = "%s-v%s";' % (app, vn))
    wr(SW, w)
    print("ok", app, vn)
