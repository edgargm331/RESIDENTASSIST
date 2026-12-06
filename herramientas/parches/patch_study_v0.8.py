#!/usr/bin/env python3
"""
Parche reproducible: Resident Study v0.7 -> v0.8 (53 pruebas).
- Agrega pestaña dedicada «Plan» (Plan de Estudio de 14 días adaptado a tu año y Rol de Guardias).
- Integra ../../core/ra-ritmo-1.0.js para sincronizar con Ritmo en 1 toque, exportar .ics y activar recordatorios/notificaciones.
- Actualiza sw.js a study-v0.8 con ../../core/ra-ritmo-1.0.js en CORE_ASSETS (145 recursos).
- Añade pruebas 48-53 al autodiagnóstico (53 pruebas totales).
"""
from pathlib import Path

ROOT = Path(r"C:\Users\52445\residentassist\apps\study")
SW_PATH = ROOT / "sw.js"
HTML_PATH = ROOT / "index.html"


def rep(src: str, old: str, new: str, label: str) -> str:
    n = src.count(old)
    assert n == 1, f"[{label}] se esperaba 1 coincidencia, hay {n}"
    return src.replace(old, new, 1)


PLAN_CSS = """    @media (max-width: 440px) {
      .nav-btn { font-size: 10.2px; }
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
    .plan-day-title { font-size: 14px; font-weight: 700; color: var(--text); margin-top: 3px; overflow: hidden; text-overflow: ellipsis; }
    .plan-day-sub { font-size: 12px; color: var(--muted); margin-top: 2px; }
    .btn-trio { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 8px; margin-top: 10px; }
  </style>"""


PLAN_TAB_HTML = """    <!-- Plan de estudio (v0.8) -->
    <section class="tab-panel" id="tab-plan">
      <div class="pad">
        <h2 class="page-title">Plan de estudio</h2>
        <p class="page-sub">Agenda de 14 días según tu residencia, temas por reforzar y Rol de guardias. Sincroniza con Ritmo o descarga tu calendario .ics.</p>
        <div id="plan-body"></div>
      </div>
    </section>

    <!-- Ajustes -->
    <section class="tab-panel" id="tab-ajustes">"""


PLAN_JS = r"""
    /* ================= Plan de estudio + Ritmo (v0.8) ================= */
    function getRAR() { return (window.RARitmo && /^1\./.test(window.RARitmo.version)) ? window.RARitmo : null; }
    function planCfg() {
      const p = lsGet(KS("plan"), {});
      const n = Number(p.temasSemana);
      const min = Number(p.minutos);
      const rm = Number(p.remindMin);
      return {
        temasSemana: (n >= 2 && n <= 7) ? n : 4,
        minutos: [25, 45, 60, 90].indexOf(min) >= 0 ? min : 45,
        hora: /^\d{2}:\d{2}$/.test(String(p.hora || "")) ? p.hora : "20:00",
        remindMin: [0, 5, 15, 30, 60].indexOf(rm) >= 0 ? rm : 15,
        respetarRol: p.respetarRol !== false
      };
    }
    function setPlanCfg(patch) {
      const next = Object.assign(planCfg(), patch || {});
      lsSet(KS("plan"), next);
      return next;
    }
    function guardiaEn(ymd) {
      const rar = getRAR();
      if (rar) return rar.guardiaState(ymd, store);
      try {
        const raw = JSON.parse(store.getItem(K("rol")) || "null");
        if (!raw || !raw.inicio) return { status: "libre", rol: null };
        const cada = Number(raw.cada || raw.pattern) || 4;
        const p1 = raw.inicio.split("-").map(Number), p2 = ymd.split("-").map(Number);
        const delta = Math.round((Date.UTC(p2[0], p2[1] - 1, p2[2]) - Date.UTC(p1[0], p1[1] - 1, p1[2])) / 86400000);
        if (delta < 0) return { status: "libre", rol: raw };
        const m = ((delta % cada) + cada) % cada;
        return { status: m === 0 ? "guardia" : (m === 1 && cada >= 2 ? "posguardia" : "libre"), rol: raw };
      } catch (_) { return { status: "libre", rol: null }; }
    }
    function generarPlanStudy(cfg, inicioIso) {
      cfg = cfg || planCfg();
      const baseDay = inicioIso || hoy();
      const pf = perfil();
      const todos = temasCargados();
      if (!todos.length) return [];
      const deb = debiles().map((x) => x.slug);
      const mios = pf.modo === "residente" ? todos.filter((s) => S.temas[s] && S.temas[s].anio === pf.anio) : [];
      const vistos = new Set();
      const pool = [];
      deb.concat(mios).concat(todos).forEach((slug) => {
        if (slug && S.temas[slug] && !vistos.has(slug)) {
          vistos.add(slug);
          const st = prog(slug).estado;
          if (st !== "dominado") pool.push(slug);
        }
      });
      if (!pool.length) todos.forEach((s) => pool.push(s));

      const out = [];
      let topicIdx = 0;
      for (let i = 0; i < 14; i++) {
        const ds = addDays(baseDay, i);
        const gs = cfg.respetarRol ? guardiaEn(ds) : { status: "libre" };
        if (gs.status === "guardia" || gs.status === "posguardia") {
          out.push({
            date: ds,
            start: cfg.hora,
            dur: 15,
            remindMin: cfg.remindMin,
            emoji: gs.status === "guardia" ? "🏥" : "😴",
            color: gs.status === "guardia" ? "#EC6A8C" : "#F2A93B",
            anytime: false,
            guardia: gs.status,
            kind: "repaso",
            slug: "",
            title: gs.status === "guardia" ? "Micro-repaso de guardia (10 tarjetas SM-2)" : "Posguardia ligera (tarjetas SM-2)",
            steps: ["10 tarjetas vencidas", "Sin carga nueva"]
          });
          continue;
        }
        // Días de descanso vs estudio según temasSemana (distribuidos uniformemente)
        const activeWeekDay = ((i % 7) < cfg.temasSemana);
        if (!activeWeekDay) {
          out.push({
            date: ds,
            start: cfg.hora,
            dur: 20,
            remindMin: 0,
            emoji: "🔄",
            color: "#3FBFA0",
            anytime: true,
            guardia: "libre",
            kind: "repaso",
            slug: "",
            title: "Repaso espaciado SM-2 del día",
            steps: ["Tarjetas vencidas del mazo"]
          });
          continue;
        }
        const slug = pool[topicIdx % pool.length];
        topicIdx++;
        const t = S.temas[slug];
        out.push({
          date: ds,
          start: cfg.hora,
          dur: cfg.minutos,
          remindMin: cfg.remindMin,
          emoji: "📚",
          color: "#7C6FF0",
          anytime: false,
          guardia: "libre",
          kind: "tema",
          slug: slug,
          title: (S.mod ? S.mod.corto + ": " : "") + (t ? t.titulo : slug),
          sourceHref: "../study/#tema=" + slug,
          steps: ["Leer resumen", "Tarjetas SM-2", "Preguntas y caso clínico"]
        });
      }
      return out;
    }
    function syncStudyARitmo(planItems) {
      const rar = getRAR();
      if (!rar) return { ok: false, count: 0 };
      const items = (planItems || generarPlanStudy(planCfg(), hoy())).map((b) => ({
        date: b.date,
        start: b.start,
        dur: b.dur,
        emoji: b.emoji,
        color: b.color,
        anytime: !!b.anytime,
        remindMin: b.remindMin,
        title: b.title,
        steps: b.steps,
        sourceHref: b.sourceHref || "../study/"
      }));
      return rar.syncStudyPlanToRitmo("study", items, { label: "Resident Study (" + (S.mod ? S.mod.corto : "TyO") + ")", href: "../study/" }, store);
    }
    function renderPlan() {
      const box = $("plan-body");
      if (!box) return;
      const cfg = planCfg();
      const rar = getRAR();
      const gsHoy = guardiaEn(hoy());
      const plan = generarPlanStudy(cfg, hoy());
      const sm = rar ? rar.getStudyMeta(store).study : null;
      const perm = rar ? rar.notifPermission() : "unsupported";
      let h = '<div class="card">' +
        '<div class="card-head"><h3>Tu ritmo de estudio</h3><span class="badge gold">' + esc(S.mod ? S.mod.corto : "TyO") + ' · 14 días</span></div>' +
        '<div class="plan-grid">' +
          '<label class="field">Sesiones / semana<select id="plan-temas"><option value="2">2 d/sem</option><option value="3">3 d/sem</option><option value="4">4 d/sem</option><option value="5">5 d/sem</option><option value="6">6 d/sem</option><option value="7">Diario</option></select></label>' +
          '<label class="field">Duración<select id="plan-min"><option value="25">25 min</option><option value="45">45 min</option><option value="60">60 min</option><option value="90">90 min</option></select></label>' +
          '<label class="field">Hora habitual<input type="time" id="plan-hora" value="' + esc(cfg.hora) + '"></label>' +
          '<label class="field">Recordatorio<select id="plan-rem"><option value="0">Al iniciar</option><option value="5">5 min antes</option><option value="15">15 min antes</option><option value="30">30 min antes</option><option value="60">60 min antes</option></select></label>' +
        '</div>' +
        '<div class="chips" style="margin-top:10px">' +
          '<button type="button" class="chip' + (cfg.respetarRol ? " on" : "") + '" id="plan-rol-toggle">' + (cfg.respetarRol ? "✓ Adapta días de guardia" : "Ignorar rol de guardia") + '</button>' +
          '<span class="tag">' + (gsHoy.rol ? "Rol activo · hoy " + esc(gsHoy.status) : "Sin rol configurado") + '</span>' +
        '</div>' +
        '<div class="btn-trio">' +
          '<button type="button" class="btn btn-primary btn-sm" id="btn-plan-sync">Sincronizar con Ritmo</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="btn-plan-ics">Exportar .ics</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="btn-plan-notif">' + (perm === "granted" ? "Notif. activas" : "Notificaciones") + '</button>' +
        '</div>' +
        '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:10px;flex-wrap:wrap">' +
          '<span class="cfg-help" style="margin:0">' + (sm ? 'Última sincronización: ' + esc(sm.syncedAt) + ' (' + sm.count + ' bloques).' : 'Aún no sincronizado con Ritmo.') + '</span>' +
          '<a class="link-gold" href="../ritmo/" style="min-height:0;padding:0">Abrir en Ritmo <svg class="ic"><use href="#i-arrow"/></svg></a>' +
        '</div>' +
      '</div>';

      h += '<div class="mini-label">Agenda recomendada (próximos 14 días)</div>';
      h += plan.map((b) => {
        const gCls = b.guardia === "guardia" ? " guardia" : b.guardia === "posguardia" ? " posguardia" : "";
        const badge = b.guardia === "guardia" ? '<span class="badge danger">Guardia</span>' : b.guardia === "posguardia" ? '<span class="badge warn">Posguardia</span>' : (b.anytime ? '<span class="badge">Libre</span>' : '<span class="badge">' + esc(b.start) + '</span>');
        const btn = b.kind === "tema" && b.slug
          ? '<button type="button" class="btn btn-secondary btn-sm" data-plan-slug="' + esc(b.slug) + '">Estudiar</button>'
          : '<button type="button" class="btn btn-secondary btn-sm" data-plan-repaso="1">Repasar</button>';
        return '<div class="plan-day' + gCls + '">' +
          '<div class="plan-day-info">' +
            '<div class="plan-day-top"><span>' + esc(b.date) + '</span>' + badge + '<span>' + b.dur + ' min</span></div>' +
            '<div class="plan-day-title">' + esc(b.emoji + ' ' + b.title) + '</div>' +
            '<div class="plan-day-sub">' + esc(b.steps.join(" · ")) + '</div>' +
          '</div>' + btn +
        '</div>';
      }).join("");
      box.innerHTML = h;

      $("plan-temas").value = String(cfg.temasSemana);
      $("plan-min").value = String(cfg.minutos);
      $("plan-rem").value = String(cfg.remindMin);
      $("plan-temas").onchange = (e) => { setPlanCfg({ temasSemana: Number(e.target.value) }); renderPlan(); };
      $("plan-min").onchange = (e) => { setPlanCfg({ minutos: Number(e.target.value) }); renderPlan(); };
      $("plan-hora").onchange = (e) => { setPlanCfg({ hora: e.target.value || "20:00" }); renderPlan(); };
      $("plan-rem").onchange = (e) => { setPlanCfg({ remindMin: Number(e.target.value) }); renderPlan(); };
      $("plan-rol-toggle").onclick = () => { setPlanCfg({ respetarRol: !cfg.respetarRol }); renderPlan(); };
      $("btn-plan-sync").onclick = () => {
        const res = syncStudyARitmo(plan);
        toast(res.ok ? "Plan sincronizado con Ritmo (" + res.count + " días)." : "Módulo Ritmo no disponible sin núcleo.");
        renderPlan();
      };
      $("btn-plan-ics").onclick = () => {
        if (!rar) { toast("Exportación .ics requiere core/ra-ritmo-1.0.js."); return; }
        rar.downloadICS(plan, "resident-study-plan.ics", "Resident Study · Plan");
        toast("Calendario .ics descargado (" + plan.length + " días).");
      };
      $("btn-plan-notif").onclick = () => {
        if (!rar) { toast("Notificaciones requieren core/ra-ritmo-1.0.js."); return; }
        rar.requestNotifPermission((p) => { toast(p === "granted" ? "Notificaciones activadas." : "Permiso: " + p); renderPlan(); });
      };
    }"""


NEW_TESTS = """        await t("48. Pestaña y panel Plan montados en Study", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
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
        });"""


def main():
    # 1. sw.js
    sw = SW_PATH.read_text(encoding="utf-8")
    sw = rep(sw, 'const CACHE_NAME = "study-v0.7";', 'const CACHE_NAME = "study-v0.8";', "study sw cache")
    sw = rep(sw, '"../../core/ra-core-1.1.js",', '"../../core/ra-core-1.1.js",\n  "../../core/ra-ritmo-1.0.js",', "study sw core")
    SW_PATH.write_text(sw, encoding="utf-8")

    # 2. index.html
    html = HTML_PATH.read_text(encoding="utf-8")
    html = rep(html, '<span class="spec-pill" id="ver-pill">v0.7</span>', '<span class="spec-pill" id="ver-pill">v0.8</span>', "header ver")
    html = rep(html, 'Resident Study <span id="about-ver">v0.7</span>', 'Resident Study <span id="about-ver">v0.8</span>', "about ver")
    html = rep(html, 'Resident Study v0.7 · Offline', 'Resident Study v0.8 · Offline', "foot ver")
    html = rep(html, '<h4>Autodiagnóstico (47 pruebas)</h4>', '<h4>Autodiagnóstico (53 pruebas)</h4>', "selftest heading")
    html = rep(html, 'Ejecutar pruebas (47)</button>', 'Ejecutar pruebas (53)</button>', "selftest btn")
    html = rep(html, '    .grades { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 8px; margin-top: 12px; }', '    .grades { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 8px; margin-top: 12px; }', "grades check")
    html = rep(html, '  </style>', PLAN_CSS, "plan css")
    html = rep(html, '<symbol id="i-grid" viewBox="0 0 24 24"><rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/></symbol>', '<symbol id="i-grid" viewBox="0 0 24 24"><rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/></symbol>\n    <symbol id="i-calendar" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/></symbol>', "i-calendar icon")

    html = rep(html, """    <!-- Ajustes -->
    <section class="tab-panel" id="tab-ajustes">""", PLAN_TAB_HTML, "tab-plan section")

    html = rep(html, """      <button type="button" class="nav-btn" data-tab="temario"><span class="ico"><svg class="ic"><use href="#i-book"/></svg></span>Temario</button>
      <button type="button" class="nav-btn" data-tab="repaso"><span class="ico"><svg class="ic"><use href="#i-layers"/></svg><span class="nav-count hidden" id="nav-due"></span></span>Repaso</button>""",
               """      <button type="button" class="nav-btn" data-tab="temario"><span class="ico"><svg class="ic"><use href="#i-book"/></svg></span>Temario</button>
      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="repaso"><span class="ico"><svg class="ic"><use href="#i-layers"/></svg><span class="nav-count hidden" id="nav-due"></span></span>Repaso</button>""", "nav-btn plan")

    html = rep(html, '<script src="../../core/ra-core-1.1.js"></script>', '<script src="../../core/ra-core-1.1.js"></script>\n  <script src="../../core/ra-ritmo-1.0.js"></script>', "load ra-ritmo")
    html = rep(html, 'const STUDY_CFG = { id: "study", version: "0.7", cacheName: "study-v0.7", prefix: "ra_v1_study_", tests: 47, esquema: 1, nuevasPorDia: 10 };', 'const STUDY_CFG = { id: "study", version: "0.8", cacheName: "study-v0.8", prefix: "ra_v1_study_", tests: 53, esquema: 1, nuevasPorDia: 10 };', "STUDY_CFG")

    html = rep(html, '      if (tab === "practica") renderPractica();\n      if (tab === "ajustes") renderAjustes();', '      if (tab === "practica") renderPractica();\n      if (tab === "plan") renderPlan();\n      if (tab === "ajustes") renderAjustes();', "go(plan)")

    html = rep(html, '    /* ================= Práctica ================= */', PLAN_JS + '\n\n    /* ================= Práctica ================= */', "inject PLAN_JS")

    html = rep(html, '        const nn = e.target.closest("[data-n]"); if (nn) { PR.n = Number(nn.dataset.n); renderPractica(); return; }',
               '        const nn = e.target.closest("[data-n]"); if (nn) { PR.n = Number(nn.dataset.n); renderPractica(); return; }\n        const ps = e.target.closest("[data-plan-slug]"); if (ps) { abrirTema(ps.dataset.planSlug); return; }\n        if (e.target.closest("[data-plan-repaso]")) { go("repaso"); return; }', "plan click handlers")

    html = rep(html, '        await t("38. Contador de pruebas igual en botón, título y configuración",', NEW_TESTS + '\n        await t("38. Contador de pruebas igual en botón, título y configuración",', "selftest 48-53")

    html = rep(html, '    bind();\n    boot(false);', '    bind();\n    boot(false);\n    if (getRAR()) getRAR().startReminderLoop({ baseHref: "../ritmo/" });', "startReminderLoop")

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: Resident Study actualizado a v0.8 (53 pruebas)")


if __name__ == "__main__":
    main()
