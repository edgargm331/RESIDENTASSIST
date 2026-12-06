#!/usr/bin/env python3
"""
Parche reproducible: ENARM Assist v1.2 -> v1.3 (57 pruebas).
- Agrega pestaña dedicada «Plan» (Plan de Estudio de 14 días según fecha objetivo, troncales débiles y Rol de Guardias).
- Integra ../../core/ra-ritmo-1.0.js para sincronizar con Ritmo en 1 toque, exportar .ics y activar notificaciones.
- Actualiza sw.js a enarm-v1.3 con ../../core/ra-ritmo-1.0.js en CORE_ASSETS.
"""
from pathlib import Path

ROOT = Path(r"C:\Users\52445\residentassist\apps\enarm")
SW_PATH = ROOT / "sw.js"
HTML_PATH = ROOT / "index.html"


def rep(src: str, old: str, new: str, label: str) -> str:
    n = src.count(old)
    assert n == 1, f"[{label}] se esperaba 1 coincidencia, hay {n}"
    return src.replace(old, new, 1)


PLAN_CSS = """    @media (max-width: 440px) {
      .nav-btn { font-size: 10px; }
      .nav-btn .ico { width: 38px; height: 28px; }
      .nav-btn .ico .ic { width: 19px; height: 19px; }
    }
    .plan-grid { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 8px; margin-top: 10px; }
    .plan-grid .field + .field { margin-top: 0; }
    .plan-grid input[type="time"] { width: 100%; min-height: 46px; padding: 0 13px; border-radius: 13px; border: 1px solid var(--line); background: var(--inset); color: var(--text); font-size: 15.5px; font-weight: 500; outline: none; }
    body.dark .plan-grid input[type="time"] { color-scheme: dark; }
    .plan-day { padding: 11px 13px; border-radius: 16px; border: 1px solid var(--line); background: var(--card); margin-top: 8px; display: flex; align-items: center; justify-content: space-between; gap: 10px; }
    .plan-day.guardia { border-color: var(--danger-line); background: var(--danger-bg); }
    .plan-day.posguardia { border-color: var(--gold-line); background: var(--gold-soft); }
    .plan-day-info { min-width: 0; flex: 1; }
    .plan-day-top { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; font-size: 12px; color: var(--muted); font-weight: 600; }
    .plan-day-title { font-size: 14px; font-weight: 700; color: var(--text); margin-top: 3px; }
    .plan-day-sub { font-size: 12px; color: var(--muted); margin-top: 2px; }
  </style>"""


PLAN_TAB_HTML = """    <!-- Plan de estudio (v1.3) -->
    <section class="tab-panel" id="tab-plan">
      <div class="pad">
        <h2 class="page-title">Plan de estudio ENARM</h2>
        <p class="page-sub">Ruta de 14 días según tu fecha de examen, área más débil y Rol de guardias. Sincroniza con Ritmo o descarga .ics.</p>
        <div id="plan-body"></div>
      </div>
    </section>

    <!-- Diagnóstico -->
    <section class="tab-panel" id="tab-diag">"""


PLAN_JS = r"""
    /* ================= Plan de estudio ENARM + Ritmo (v1.3) ================= */
    function getRAR() { return (window.RARitmo && /^1\./.test(window.RARitmo.version)) ? window.RARitmo : null; }
    function planCfg() {
      const p = lsGet(KE("plan"), {});
      const min = Number(p.minutos), rm = Number(p.remindMin), simDia = Number(p.simDia);
      return {
        minutos: [30, 45, 60, 90].indexOf(min) >= 0 ? min : 60,
        hora: /^\d{2}:\d{2}$/.test(String(p.hora || "")) ? p.hora : "20:00",
        remindMin: [0, 5, 15, 30, 60].indexOf(rm) >= 0 ? rm : 15,
        simDia: (simDia >= 0 && simDia <= 6) ? simDia : 6,
        respetarRol: p.respetarRol !== false
      };
    }
    function setPlanCfg(patch) {
      const next = Object.assign(planCfg(), patch || {});
      lsSet(KE("plan"), next);
      return next;
    }
    function guardiaEn(ymd) {
      const rar = getRAR();
      if (rar) return rar.guardiaState(ymd, store);
      try {
        const raw = JSON.parse(store.getItem(K("rol")) || "null");
        if (!raw || !raw.inicio) return { status: "libre", rol: null };
        const cada = Number(raw.cada || raw.pattern) || 4;
        const delta = diasEntre(raw.inicio, ymd);
        if (delta < 0) return { status: "libre", rol: raw };
        const m = ((delta % cada) + cada) % cada;
        return { status: m === 0 ? "guardia" : (m === 1 && cada >= 2 ? "posguardia" : "libre"), rol: raw };
      } catch (_) { return { status: "libre", rol: null }; }
    }
    function generarPlanEnarm(D, cfg, inicioIso) {
      cfg = cfg || planCfg();
      const base = inicioIso || hoy();
      const pf = perfil();
      const deb = D ? puntoDebil(agregar(D, resp())) : null;
      const focoBucket = (deb && deb.bucket) || "mi";
      const faltan = pf.fecha ? diasEntre(base, pf.fecha) : null;
      const simMode = (faltan !== null && faltan <= 35) ? "completo" : "medio";
      const bucketsRot = [focoBucket].concat(BUCKETS.filter((b) => b !== focoBucket));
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
            guardia: gs.status, accion: "srs", bucket: focoBucket,
            title: gs.status === "guardia" ? "Perlas SM-2 rápidas de guardia" : "Posguardia · repaso ligero de Perlas",
            steps: ["15 perlas clave GPC/NOM", "Descanso prioritario"]
          });
          continue;
        }
        if (dow === cfg.simDia) {
          out.push({
            date: ds, start: "09:00", dur: simMode === "completo" ? 180 : 120, remindMin: cfg.remindMin, anytime: false,
            emoji: "⏱️", color: "#F2A93B", guardia: "libre", accion: "sim", bucket: "todos",
            title: simMode === "completo" ? "Simulacro ENARM completo (280)" : "Simulacro medio (140 reactivos)",
            steps: ["Condiciones de examen", "Revisar fallos al terminar"]
          });
          continue;
        }
        const b = bucketsRot[rot % bucketsRot.length];
        rot++;
        const esDebil = b === focoBucket && deb;
        out.push({
          date: ds, start: cfg.hora, dur: cfg.minutos, remindMin: cfg.remindMin, anytime: false,
          emoji: esDebil ? "🎯" : "📋", color: esDebil ? "#EC6A8C" : "#7C6FF0",
          guardia: "libre", accion: esDebil ? "debil" : "casos", bucket: b,
          title: (esDebil ? "Refuerzo: " : "Casos + Perlas: ") + (BNOM[b] || b),
          steps: ["10–15 reactivos cronometrados", "Perlas SM-2 vencidas"]
        });
      }
      return out;
    }
    function syncEnarmARitmo(planItems) {
      const rar = getRAR();
      if (!rar) return { ok: false, count: 0 };
      const items = (planItems || generarPlanEnarm(S.D, planCfg(), hoy())).map((b) => ({
        date: b.date, start: b.start, dur: b.dur, emoji: b.emoji, color: b.color,
        anytime: !!b.anytime, remindMin: b.remindMin, title: b.title, steps: b.steps,
        sourceHref: "../enarm/"
      }));
      return rar.syncStudyPlanToRitmo("enarm", items, { label: "ENARM Assist", href: "../enarm/" }, store);
    }
    function renderPlan() {
      const box = $("plan-body");
      if (!box) return;
      const cfg = planCfg(), rar = getRAR(), pf = perfil(), gsHoy = guardiaEn(hoy());
      const faltan = pf.fecha ? diasEntre(hoy(), pf.fecha) : null;
      const fase = faltan === null ? "Base flexible (sin fecha)" : (faltan <= 30 ? "Cierre intensivo (sim. 280)" : faltan <= 90 ? "Consolidación" : "Base estructurada");
      const plan = generarPlanEnarm(S.D, cfg, hoy());
      const sm = rar ? rar.getStudyMeta(store).enarm : null;
      const perm = rar ? rar.notifPermission() : "unsupported";

      let h = '<div class="card">' +
        '<div class="card-head"><h3>' + esc(fase) + '</h3><span class="badge gold">' + (faltan != null && faltan >= 0 ? "D-" + faltan : "14 días") + '</span></div>' +
        '<div class="plan-grid">' +
          '<label class="field">Bloque diario<select id="en-plan-min"><option value="30">30 min</option><option value="45">45 min</option><option value="60">60 min</option><option value="90">90 min</option></select></label>' +
          '<label class="field">Hora estudio<input type="time" id="en-plan-hora" value="' + esc(cfg.hora) + '"></label>' +
          '<label class="field">Día simulacro<select id="en-plan-sim"><option value="6">Sábado</option><option value="0">Domingo</option><option value="3">Miércoles</option></select></label>' +
          '<label class="field">Recordatorio<select id="en-plan-rem"><option value="0">Al iniciar</option><option value="5">5 min antes</option><option value="15">15 min antes</option><option value="30">30 min antes</option><option value="60">60 min antes</option></select></label>' +
        '</div>' +
        '<div class="chips" style="margin-top:10px">' +
          '<button type="button" class="chip' + (cfg.respetarRol ? " on" : "") + '" id="en-plan-rol">' + (cfg.respetarRol ? "✓ Adapta días de guardia" : "Ignorar rol de guardia") + '</button>' +
          '<span class="tag">' + (gsHoy.rol ? "Rol activo · hoy " + esc(gsHoy.status) : "Sin rol configurado") + '</span>' +
        '</div>' +
        '<div class="btn-trio">' +
          '<button type="button" class="btn btn-primary btn-sm" id="btn-en-sync">Sincronizar con Ritmo</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="btn-en-ics">Exportar .ics</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="btn-en-notif">' + (perm === "granted" ? "Notif. activas" : "Notificaciones") + '</button>' +
        '</div>' +
        '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:10px;flex-wrap:wrap">' +
          '<span class="cfg-help" style="margin:0">' + (sm ? 'Sincronizado el ' + esc(sm.syncedAt) + ' (' + sm.count + ' bloques).' : 'Sincroniza este plan con Ritmo para recibir avisos.') + '</span>' +
          '<a class="link-gold" href="../ritmo/" style="min-height:0;padding:0">Abrir en Ritmo <svg class="ic"><use href="#i-arrow"/></svg></a>' +
        '</div>' +
      '</div>';

      h += '<div class="mini-label">Agenda de 14 días</div>';
      h += plan.map((b) => {
        const gCls = b.guardia === "guardia" ? " guardia" : b.guardia === "posguardia" ? " posguardia" : "";
        const tg = b.guardia === "guardia" ? '<span class="badge danger">Guardia</span>' : b.guardia === "posguardia" ? '<span class="badge warn">Posguardia</span>' : '<span class="badge">' + esc(b.start) + '</span>';
        return '<div class="plan-day' + gCls + '"><div class="plan-day-info"><div class="plan-day-top"><span>' + esc(b.date) + '</span>' + tg + '<span>' + b.dur + ' min</span></div><div class="plan-day-title">' + esc(b.emoji + ' ' + b.title) + '</div><div class="plan-day-sub">' + esc(b.steps.join(" · ")) + '</div></div><button type="button" class="btn btn-secondary btn-sm" data-en-go="' + esc(b.accion) + '">Iniciar</button></div>';
      }).join("");
      box.innerHTML = h;

      $("en-plan-min").value = String(cfg.minutos);
      $("en-plan-sim").value = String(cfg.simDia);
      $("en-plan-rem").value = String(cfg.remindMin);
      $("en-plan-min").onchange = (e) => { setPlanCfg({ minutos: Number(e.target.value) }); renderPlan(); };
      $("en-plan-hora").onchange = (e) => { setPlanCfg({ hora: e.target.value || "20:00" }); renderPlan(); };
      $("en-plan-sim").onchange = (e) => { setPlanCfg({ simDia: Number(e.target.value) }); renderPlan(); };
      $("en-plan-rem").onchange = (e) => { setPlanCfg({ remindMin: Number(e.target.value) }); renderPlan(); };
      $("en-plan-rol").onclick = () => { setPlanCfg({ respetarRol: !cfg.respetarRol }); renderPlan(); };
      $("btn-en-sync").onclick = () => {
        const res = syncEnarmARitmo(plan);
        toast(res.ok ? "Plan ENARM sincronizado con Ritmo (" + res.count + " días)." : "Módulo Ritmo no disponible.");
        renderPlan();
      };
      $("btn-en-ics").onclick = () => {
        if (!rar) { toast("Exportación .ics requiere core/ra-ritmo-1.0.js."); return; }
        rar.downloadICS(plan, "enarm-plan-estudio.ics", "ENARM Assist · Plan");
        toast("Calendario .ics descargado (" + plan.length + " eventos).");
      };
      $("btn-en-notif").onclick = () => {
        if (!rar) return;
        rar.requestNotifPermission((p) => { toast(p === "granted" ? "Notificaciones activadas." : "Permiso: " + p); renderPlan(); });
      };
    }"""


NEW_TESTS = """        await t("51. Pestaña y panel Plan montados en ENARM Assist", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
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
        });"""


def main():
    sw = SW_PATH.read_text(encoding="utf-8")
    sw = rep(sw, 'const CACHE_NAME = "enarm-v1.2";', 'const CACHE_NAME = "enarm-v1.3";', "enarm sw cache")
    sw = rep(sw, '"../../core/ra-core-1.1.js",', '"../../core/ra-core-1.1.js",\n  "../../core/ra-ritmo-1.0.js",', "enarm sw core")
    SW_PATH.write_text(sw, encoding="utf-8")

    html = HTML_PATH.read_text(encoding="utf-8")
    html = rep(html, '<span class="spec-pill" id="ver-pill">v1.2</span>', '<span class="spec-pill" id="ver-pill">v1.3</span>', "header ver")
    html = rep(html, '<b>ENARM Assist <span id="about-ver">v1.2</span>', '<b>ENARM Assist <span id="about-ver">v1.3</span>', "about ver")
    html = rep(html, 'ENARM Assist v1.2 · Offline', 'ENARM Assist v1.3 · Offline', "foot ver")
    html = rep(html, '<h4>Autodiagnóstico (51 pruebas)</h4>', '<h4>Autodiagnóstico (57 pruebas)</h4>', "selftest heading")
    html = rep(html, 'Ejecutar pruebas (51)</button>', 'Ejecutar pruebas (57)</button>', "selftest btn")
    html = rep(html, '  </style>', PLAN_CSS, "plan css")
    html = rep(html, '<symbol id="i-play" viewBox="0 0 24 24"><path d="m6 3 14 9-14 9z"/></symbol>', '<symbol id="i-play" viewBox="0 0 24 24"><path d="m6 3 14 9-14 9z"/></symbol>\n    <symbol id="i-calendar" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/></symbol>', "i-calendar")
    html = rep(html, '    <!-- Diagnóstico -->\n    <section class="tab-panel" id="tab-diag">', PLAN_TAB_HTML, "tab-plan")
    html = rep(html, """      <button type="button" class="nav-btn active" data-tab="hoy"><span class="ico"><svg class="ic"><use href="#i-sunrise"/></svg></span>Hoy</button>
      <button type="button" class="nav-btn" data-tab="sim"><span class="ico"><svg class="ic"><use href="#i-clock"/></svg></span>Simulacros</button>""",
               """      <button type="button" class="nav-btn active" data-tab="hoy"><span class="ico"><svg class="ic"><use href="#i-sunrise"/></svg></span>Hoy</button>
      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="sim"><span class="ico"><svg class="ic"><use href="#i-clock"/></svg></span>Sim.</button>""", "nav-btn plan")

    html = rep(html, '<script src="../../core/ra-core-1.1.js"></script>', '<script src="../../core/ra-core-1.1.js"></script>\n  <script src="../../core/ra-ritmo-1.0.js"></script>', "load ra-ritmo")
    html = rep(html, 'const ENARM_CFG = { id: "enarm", version: "1.2", cacheName: "enarm-v1.2", prefix: "ra_v1_enarm_", tests: 51, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };',
               'const ENARM_CFG = { id: "enarm", version: "1.3", cacheName: "enarm-v1.3", prefix: "ra_v1_enarm_", tests: 57, nuevasPorDia: 15, segPorReactivo: 300 * 60 / 280 };', "ENARM_CFG")

    html = rep(html, '      if (tab === "hoy") renderHoy();\n      if (tab === "sim") renderSim();',
               '      if (tab === "hoy") renderHoy();\n      if (tab === "plan") renderPlan();\n      if (tab === "sim") renderSim();', "go(plan)")

    html = rep(html, '    /* ================= Aviso y hoja modal (sin diálogos nativos) ================= */', PLAN_JS + '\n\n    /* ================= Aviso y hoja modal (sin diálogos nativos) ================= */', "inject PLAN_JS")

    html = rep(html, '        if ((el = t("[data-tema]"))) { setTheme(el.dataset.tema === "dark"); return; }',
               """        if ((el = t("[data-en-go]"))) {
          const acc = el.dataset.enGo;
          if (acc === "sim") { go("sim"); }
          else if (acc === "srs") { S.mazo = "todos"; go("perlas"); }
          else if (acc === "casos") { go("casos"); }
          else if (acc === "debil" && S.D) {
            const d = puntoDebil(agregar(S.D, resp()));
            if (d) { S.fT = d.bucket; go("casos"); } else go("casos");
          } else go("hoy");
          return;
        }
        if ((el = t("[data-tema]"))) { setTheme(el.dataset.tema === "dark"); return; }""", "plan go handler")

    html = rep(html, '        await t("51. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración",',
               NEW_TESTS + '\n        await t("57. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración",', "selftest 51-57")

    html = rep(html, '    bind();\n    boot(false);', '    bind();\n    boot(false);\n    if (getRAR()) getRAR().startReminderLoop({ baseHref: "../ritmo/" });', "startReminderLoop")

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: ENARM Assist actualizado a v1.3 (57 pruebas)")


if __name__ == "__main__":
    main()
