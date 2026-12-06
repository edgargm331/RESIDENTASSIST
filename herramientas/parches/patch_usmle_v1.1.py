#!/usr/bin/env python3
"""
Parche reproducible: USMLE Assist v1.0 -> v1.1 (60 pruebas).
- Agrega pestaña dedicada «Plan» (Plan de Estudio de 14 días por bloques Step 2 CK, sistema débil y Rol de Guardias).
- Integra ../../core/ra-ritmo-1.0.js para sincronizar con Ritmo en 1 toque, exportar .ics y activar notificaciones.
- Actualiza sw.js a usmle-v1.1 con ../../core/ra-ritmo-1.0.js en CORE_ASSETS.
"""
from pathlib import Path

ROOT = Path(r"C:\Users\52445\residentassist\apps\usmle")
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


PLAN_TAB_HTML = """    <!-- Plan de estudio (v1.1) -->
    <section class="tab-panel" id="tab-plan">
      <div class="pad">
        <h2 class="page-title">Plan de estudio USMLE</h2>
        <p class="page-sub">Calendario de 14 días con bloques cronometrados de 30 min, sistema más débil y Rol de guardias. Sincroniza con Ritmo o descarga .ics.</p>
        <div id="plan-body"></div>
      </div>
    </section>

    <!-- Diagnóstico -->
    <section class="tab-panel" id="tab-diag">"""


PLAN_JS = r"""
    /* ================= Plan de estudio USMLE + Ritmo (v1.1) ================= */
    function getRAR() { return (window.RARitmo && /^1\./.test(window.RARitmo.version)) ? window.RARitmo : null; }
    function planCfg() {
      const p = lsGet(KE("plan"), {});
      const bloq = Number(p.bloques), rm = Number(p.remindMin), simDia = Number(p.simDia);
      return {
        bloques: (bloq >= 1 && bloq <= 3) ? bloq : 1,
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
    function generarPlanUsmle(D, cfg, inicioIso) {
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
    }
    function syncUsmleARitmo(planItems) {
      const rar = getRAR();
      if (!rar) return { ok: false, count: 0 };
      const items = (planItems || generarPlanUsmle(S.D, planCfg(), hoy())).map((b) => ({
        date: b.date, start: b.start, dur: b.dur, emoji: b.emoji, color: b.color,
        anytime: !!b.anytime, remindMin: b.remindMin, title: b.title, steps: b.steps,
        sourceHref: "../usmle/"
      }));
      return rar.syncStudyPlanToRitmo("usmle", items, { label: "USMLE Assist", href: "../usmle/" }, store);
    }
    function renderPlan() {
      const box = $("plan-body");
      if (!box) return;
      const cfg = planCfg(), rar = getRAR(), pf = perfil(), gsHoy = guardiaEn(hoy());
      const faltan = pf.fecha ? diasEntre(hoy(), pf.fecha) : null;
      const plan = generarPlanUsmle(S.D, cfg, hoy());
      const sm = rar ? rar.getStudyMeta(store).usmle : null;
      const perm = rar ? rar.notifPermission() : "unsupported";

      let h = '<div class="card">' +
        '<div class="card-head"><h3>' + esc(espNombre(pf.esp)) + ' · 14 días</h3><span class="badge gold">' + (faltan != null && faltan >= 0 ? "D-" + faltan : "Step 2 CK") + '</span></div>' +
        '<div class="plan-grid">' +
          '<label class="field">Bloques / día<select id="us-plan-bloq"><option value="1">1 bloque (30m)</option><option value="2">2 bloques (60m)</option><option value="3">3 bloques (90m)</option></select></label>' +
          '<label class="field">Hora estudio<input type="time" id="us-plan-hora" value="' + esc(cfg.hora) + '"></label>' +
          '<label class="field">Día simulación<select id="us-plan-sim"><option value="6">Sábado</option><option value="0">Domingo</option><option value="3">Miércoles</option></select></label>' +
          '<label class="field">Recordatorio<select id="us-plan-rem"><option value="0">Al iniciar</option><option value="5">5 min antes</option><option value="15">15 min antes</option><option value="30">30 min antes</option><option value="60">60 min antes</option></select></label>' +
        '</div>' +
        '<div class="chips" style="margin-top:10px">' +
          '<button type="button" class="chip' + (cfg.respetarRol ? " on" : "") + '" id="us-plan-rol">' + (cfg.respetarRol ? "✓ Adapta días de guardia" : "Ignorar rol de guardia") + '</button>' +
          '<span class="tag">' + (gsHoy.rol ? "Rol activo · hoy " + esc(gsHoy.status) : "Sin rol configurado") + '</span>' +
        '</div>' +
        '<div class="btn-trio">' +
          '<button type="button" class="btn btn-primary btn-sm" id="btn-us-sync">Sincronizar con Ritmo</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="btn-us-ics">Exportar .ics</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="btn-us-notif">' + (perm === "granted" ? "Notif. activas" : "Notificaciones") + '</button>' +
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
        return '<div class="plan-day' + gCls + '"><div class="plan-day-info"><div class="plan-day-top"><span>' + esc(b.date) + '</span>' + tg + '<span>' + b.dur + ' min</span></div><div class="plan-day-title">' + esc(b.emoji + ' ' + b.title) + '</div><div class="plan-day-sub">' + esc(b.steps.join(" · ")) + '</div></div><button type="button" class="btn btn-secondary btn-sm" data-us-go="' + esc(b.accion) + '">Iniciar</button></div>';
      }).join("");
      box.innerHTML = h;

      $("us-plan-bloq").value = String(cfg.bloques);
      $("us-plan-sim").value = String(cfg.simDia);
      $("us-plan-rem").value = String(cfg.remindMin);
      $("us-plan-bloq").onchange = (e) => { setPlanCfg({ bloques: Number(e.target.value) }); renderPlan(); };
      $("us-plan-hora").onchange = (e) => { setPlanCfg({ hora: e.target.value || "20:00" }); renderPlan(); };
      $("us-plan-sim").onchange = (e) => { setPlanCfg({ simDia: Number(e.target.value) }); renderPlan(); };
      $("us-plan-rem").onchange = (e) => { setPlanCfg({ remindMin: Number(e.target.value) }); renderPlan(); };
      $("us-plan-rol").onclick = () => { setPlanCfg({ respetarRol: !cfg.respetarRol }); renderPlan(); };
      $("btn-us-sync").onclick = () => {
        const res = syncUsmleARitmo(plan);
        toast(res.ok ? "Plan USMLE sincronizado con Ritmo (" + res.count + " días)." : "Módulo Ritmo no disponible.");
        renderPlan();
      };
      $("btn-us-ics").onclick = () => {
        if (!rar) { toast("Exportación .ics requiere core/ra-ritmo-1.0.js."); return; }
        rar.downloadICS(plan, "usmle-study-plan.ics", "USMLE Assist · Plan");
        toast("Calendario .ics descargado (" + plan.length + " eventos).");
      };
      $("btn-us-notif").onclick = () => {
        if (!rar) return;
        rar.requestNotifPermission((p) => { toast(p === "granted" ? "Notificaciones activadas." : "Permiso: " + p); renderPlan(); });
      };
    }"""


NEW_TESTS = """        await t("54. Pestaña y panel Plan montados en USMLE Assist", () => !!$("tab-plan") && !!document.querySelector('.nav-btn[data-tab="plan"]'));
        await t("55. generarPlanUsmle arma 14 días, prioriza disciplina débil y respeta guardia", () => {
          store.setItem(K("rol"), JSON.stringify({ cada: 4, inicio: DIA, nombre: "ABCD" }));
          const c = bPeds.casos; const R = {}; [c[0], c[3]].forEach((x) => x.reactivos.forEach((r) => { R[r.id] = { n: 1, ok: 0 }; })); lsSet(KE("resp"), R);
          const p = generarPlanUsmle(DT, { bloques: 2, hora: "20:00", remindMin: 15, simDia: 6, respetarRol: true }, DIA);
          return p.length === 14 && p[0].guardia === "guardia" && p[0].dur === 15 && p.some((x) => x.accion === "debil" && x.bucket === "peds");
        });
        await t("56. syncUsmleARitmo escribe bloques en ra_v1_ritmo_acts sin duplicar", () => {
          const r1 = syncUsmleARitmo(generarPlanUsmle(DT, planCfg(), DIA));
          const r2 = syncUsmleARitmo(generarPlanUsmle(DT, planCfg(), DIA));
          const acts = window.RARitmo ? window.RARitmo.getActs(store) : [];
          return !window.RARitmo || (r1.ok && r2.ok && acts.length === 14 && acts.every((a) => String(a.sourceKey || "").indexOf("plan:usmle:") === 0));
        });
        await t("57. Exportación .ics de USMLE genera VCALENDAR y VALARM", () => {
          if (!window.RARitmo) return true;
          const ics = window.RARitmo.buildICS(generarPlanUsmle(DT, planCfg(), DIA).slice(0, 3), "USMLE Plan");
          return /BEGIN:VCALENDAR/.test(ics) && /VALARM/.test(ics) && /END:VCALENDAR/.test(ics);
        });
        await t("58. renderPlan dibuja 14 días en #plan-body", () => { renderPlan(); return document.querySelectorAll("#plan-body .plan-day").length === 14; });
        await t("59. Resiste arranque sin window.RARitmo (/core/** bloqueado)", () => {
          const prev = window.RARitmo; window.RARitmo = undefined;
          let ok = false; try { ok = generarPlanUsmle(DT, planCfg(), DIA).length === 14; } finally { window.RARitmo = prev; }
          return ok;
        });"""


def main():
    sw = SW_PATH.read_text(encoding="utf-8")
    sw = rep(sw, 'const CACHE_NAME = "usmle-v1.0";', 'const CACHE_NAME = "usmle-v1.1";', "usmle sw cache")
    sw = rep(sw, '"../../core/ra-core-1.1.js",', '"../../core/ra-core-1.1.js",\n  "../../core/ra-ritmo-1.0.js",', "usmle sw core")
    SW_PATH.write_text(sw, encoding="utf-8")

    html = HTML_PATH.read_text(encoding="utf-8")
    html = rep(html, '<span class="spec-pill" id="ver-pill">v1.0</span>', '<span class="spec-pill" id="ver-pill">v1.1</span>', "header ver")
    html = rep(html, '<b>USMLE Assist <span id="about-ver">v1.0</span>', '<b>USMLE Assist <span id="about-ver">v1.1</span>', "about ver")
    html = rep(html, 'USMLE Assist v1.0 · Offline', 'USMLE Assist v1.1 · Offline', "foot ver")
    html = rep(html, '<h4>Autodiagnóstico (54 pruebas)</h4>', '<h4>Autodiagnóstico (60 pruebas)</h4>', "selftest heading")
    html = rep(html, 'Ejecutar pruebas (54)</button>', 'Ejecutar pruebas (60)</button>', "selftest btn")
    html = rep(html, '  </style>', PLAN_CSS, "plan css")
    html = rep(html, '<symbol id="i-play" viewBox="0 0 24 24"><path d="m6 3 14 9-14 9z"/></symbol>', '<symbol id="i-play" viewBox="0 0 24 24"><path d="m6 3 14 9-14 9z"/></symbol>\n    <symbol id="i-calendar" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/></symbol>', "i-calendar")
    html = rep(html, '    <!-- Diagnóstico -->\n    <section class="tab-panel" id="tab-diag">', PLAN_TAB_HTML, "tab-plan")
    html = rep(html, """      <button type="button" class="nav-btn active" data-tab="hoy"><span class="ico"><svg class="ic"><use href="#i-sunrise"/></svg></span>Hoy</button>
      <button type="button" class="nav-btn" data-tab="sim"><span class="ico"><svg class="ic"><use href="#i-clock"/></svg></span>Simulacros</button>""",
               """      <button type="button" class="nav-btn active" data-tab="hoy"><span class="ico"><svg class="ic"><use href="#i-sunrise"/></svg></span>Hoy</button>
      <button type="button" class="nav-btn" data-tab="plan"><span class="ico"><svg class="ic"><use href="#i-calendar"/></svg></span>Plan</button>
      <button type="button" class="nav-btn" data-tab="sim"><span class="ico"><svg class="ic"><use href="#i-clock"/></svg></span>Sim.</button>""", "nav-btn plan")

    html = rep(html, '<script src="../../core/ra-core-1.1.js"></script>', '<script src="../../core/ra-core-1.1.js"></script>\n  <script src="../../core/ra-ritmo-1.0.js"></script>', "load ra-ritmo")
    html = rep(html, 'const USMLE_CFG = { id: "usmle", version: "1.0", cacheName: "usmle-v1.0", prefix: "ra_v1_usmle_", tests: 54, nuevasPorDia: 15, minPorBloque: 30, porBloque: 20 };',
               'const USMLE_CFG = { id: "usmle", version: "1.1", cacheName: "usmle-v1.1", prefix: "ra_v1_usmle_", tests: 60, nuevasPorDia: 15, minPorBloque: 30, porBloque: 20 };', "USMLE_CFG")

    html = rep(html, '      if (tab === "hoy") renderHoy();\n      if (tab === "sim") renderSim();',
               '      if (tab === "hoy") renderHoy();\n      if (tab === "plan") renderPlan();\n      if (tab === "sim") renderSim();', "go(plan)")

    html = rep(html, '    /* ================= Aviso y hoja modal (sin diálogos nativos) ================= */', PLAN_JS + '\n\n    /* ================= Aviso y hoja modal (sin diálogos nativos) ================= */', "inject PLAN_JS")

    html = rep(html, '        if ((el = t("[data-tema]"))) { setTheme(el.dataset.tema === "dark"); return; }',
               """        if ((el = t("[data-us-go]"))) {
          const acc = el.dataset.usGo;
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

    html = rep(html, '        await t("54. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración",',
               NEW_TESTS + '\n        await t("60. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración",', "selftest 54-60")

    html = rep(html, '    bind();\n    boot(false);', '    bind();\n    boot(false);\n    if (getRAR()) getRAR().startReminderLoop({ baseHref: "../ritmo/" });', "startReminderLoop")

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: USMLE Assist actualizado a v1.1 (60 pruebas)")


if __name__ == "__main__":
    main()
