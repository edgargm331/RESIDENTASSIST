"""Parche idempotente para actualizar Hub index.html de v0.24 a v0.25:
- Carga core/ra-plans-1.0.js
- Enlaces desktop a Inicio (./inicio/), Mi Plan (#sec-plan-workspace) y Cuenta (./acceso/)
- Barra de sesion y plan (#plan-session-bar) en Hero
- Seccion 01B Espacio segun tu Plan (#sec-plan-workspace) con matriz de 6 capacidades y recomendaciones
- Filtro "Para mi plan" en #sec-especialidades y rehidratacion opcional por cookie HttpOnly (0 llamadas red en arranque frio offline).
Uso: python herramientas/parches/patch_hub_v0.25.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HTML_PATH = ROOT / "index.html"

CSS_ADDON = r"""
    /* ---------- Hub v0.25 · Barra de sesion, Espacio por Plan y Capacidades ---------- */
    .plan-session-bar {
      display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
      margin-top: 14px; padding: 12px 16px; border-radius: 18px;
      background: var(--card); border: 1px solid var(--line-2); box-shadow: var(--soft-hi), var(--soft-in);
      min-width: 0;
    }
    .psb-info { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; min-width: 0; flex: 1 1 220px; }
    .plan-pill {
      font-family: var(--mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase;
      padding: 3px 10px; border-radius: 999px; background: var(--gold-soft); border: 1px solid var(--gold-line);
      color: var(--gold-text); white-space: nowrap;
    }
    .psb-lbl { font-size: 13px; color: var(--text-2); overflow-wrap: anywhere; }
    .psb-actions { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; min-width: 0; }

    .cap-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: 10px; margin-top: 12px; }
    @media (min-width: 640px) { .cap-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (min-width: 1040px) { .cap-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
    .cap-card {
      width: 100%; text-align: left; padding: 15px 16px; border-radius: 20px;
      background: var(--card); border: 1px solid var(--line-2);
      display: flex; flex-direction: column; gap: 7px; min-width: 0;
      box-shadow: var(--soft-hi), var(--soft-in);
      transition: border-color 0.18s var(--ease), transform 0.16s var(--ease);
    }
    .cap-card:hover { border-color: var(--gold-line); transform: translateY(-1px); }
    .cap-card[data-cap-state="unlocked"] { border-color: var(--ok-line); }
    .cap-card[data-cap-state="locked"] { opacity: 0.86; background: var(--bg-alt); border-style: dashed; }
    .cap-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
    .cap-badge {
      font-family: var(--mono); font-size: 10px; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase;
      padding: 2px 8px; border-radius: 999px; border: 1px solid var(--line); white-space: nowrap;
    }
    .cap-card[data-cap-state="unlocked"] .cap-badge { background: var(--ok-bg); border-color: var(--ok-line); color: var(--ok-ink); }
    .cap-card[data-cap-state="locked"] .cap-badge { background: var(--warn-bg); border-color: var(--warn-line); color: var(--warn-ink); }
    .cap-title { font-size: 14px; font-weight: 700; color: var(--text); line-height: 1.3; }
    .cap-desc { font-size: 12.5px; color: var(--muted); line-height: 1.45; }
    .cap-act { margin-top: auto; padding-top: 4px; font-size: 12px; font-weight: 700; color: var(--gold-text); }

    .plan-rec-box {
      margin-top: 14px; padding: 14px 16px; border-radius: 20px;
      background: var(--card); border: 1px solid var(--line); box-shadow: var(--soft-hi), var(--soft-in);
    }
    .plan-rec-strip { display: flex; flex-wrap: wrap; gap: 8px; }
    .plan-rec-chip {
      display: inline-flex; align-items: center; gap: 7px; min-height: 38px; padding: 4px 13px 4px 7px;
      border-radius: 999px; background: var(--tint-1); border: 1px solid var(--line-2); font-size: 12.5px; font-weight: 600;
      transition: border-color 0.16s var(--ease);
    }
    .plan-rec-chip:hover { border-color: var(--gold-line); }
    .plan-rec-chip img { width: 24px; height: 24px; border-radius: 50%; object-fit: cover; border: 1px solid var(--line); }
"""

SESSION_BAR_HTML = r"""
      <div class="plan-session-bar" id="plan-session-bar">
        <div class="psb-info">
          <span class="plan-pill" id="hub-plan-pill">Gratis Offline</span>
          <span class="psb-lbl" id="hub-session-lbl">Modo offline local · 21 módulos gratuitos</span>
        </div>
        <div class="psb-actions" id="hub-session-actions">
          <a class="btn btn-primary btn-sm" href="./acceso/?modo=registro" id="btn-hub-signup">Crear cuenta</a>
          <a class="btn btn-secondary btn-sm" href="./acceso/?modo=login" id="btn-hub-login">Iniciar sesión</a>
          <a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Ver planes</a>
        </div>
      </div>"""

WORKSPACE_HTML = r"""
    <section class="sec" id="sec-plan-workspace">
      <div class="sec-head">
        <div>
          <span class="sec-kicker" id="pw-kicker">01B · Espacio según tu Plan</span>
          <h3 id="pw-title">Capacidades activas · Gratis Offline</h3>
          <p class="hero-sub" id="pw-sub" style="margin-top:6px">Trabaja 100 % sin conexión gratis o inicia sesión para habilitar sincronización en la nube y Consultorio Lite.</p>
        </div>
        <div class="pills" id="plan-preview-pills" role="group" aria-label="Comparar funciones por plan">
          <button type="button" class="pill active" data-plan-preview="free">Gratis Offline</button>
          <button type="button" class="pill" data-plan-preview="enarm">ENARM Pro</button>
          <button type="button" class="pill" data-plan-preview="residente">Residente</button>
          <button type="button" class="pill" data-plan-preview="consultorio">Consultorio Lite</button>
        </div>
      </div>
      <div id="plan-upgrade-msg" class="alert" role="status" style="margin-top:0"></div>
      <div class="cap-grid" id="plan-capabilities-grid"></div>
      <div class="plan-rec-box" id="plan-rec-box">
        <div class="quick-lbl" id="plan-rec-lbl">Módulos recomendados para este plan</div>
        <div class="plan-rec-strip" id="plan-recommended-apps"></div>
      </div>
    </section>
"""

PLAN_LOGIC_JS = r"""
      const OFFICIAL_CLOUD_URL = "https://residentassist-cloud.edgargm331.workers.dev";
      let hubPlanState = {
        authenticated: false,
        email: "",
        planId: "free",
        planStatus: "active",
        entitlements: window.RAPlans ? window.RAPlans.getEntitlements("free") : { syncStudy: false, syncClinical: false, consultorioLite: false },
        previewPlanId: "",
        desiredPlan: ""
      };
      function getEffectivePlanId() {
        return window.RAPlans ? window.RAPlans.resolveEffectivePlan(hubPlanState.planId, hubPlanState.planStatus) : "free";
      }
      function getDisplayPlanId() {
        return hubPlanState.previewPlanId || getEffectivePlanId();
      }
      function persistSessionMeta(extra) {
        try {
          let prev = {};
          try { prev = JSON.parse(sessionStorage.getItem("ra_v1_auth_meta") || "{}") || {}; } catch {}
          const apiUrl = (cloudClient && cloudClient.getBaseUrl()) || prev.apiUrl || getCloudUrlSaved() || OFFICIAL_CLOUD_URL;
          sessionStorage.setItem("ra_v1_auth_hint", "1");
          sessionStorage.setItem("ra_v1_auth_meta", JSON.stringify(Object.assign({}, prev, extra || {}, {
            email: hubPlanState.email,
            planId: hubPlanState.planId,
            planStatus: hubPlanState.planStatus,
            apiUrl
          })));
        } catch {}
      }
      function clearSessionMeta() {
        try {
          sessionStorage.removeItem("ra_v1_auth_hint");
          sessionStorage.removeItem("ra_v1_auth_meta");
        } catch {}
      }
      function setPlanUpgradeNotice(htmlText, kind) {
        const box = $("plan-upgrade-msg");
        if (!box) return;
        box.className = "alert" + (kind ? " " + kind : "");
        box.style.marginTop = "0";
        box.innerHTML = htmlText || "";
      }
      function renderPlanWorkspace() {
        const P = window.RAPlans;
        if (!P) return;
        const effId = getEffectivePlanId();
        const dispId = getDisplayPlanId();
        const effPlan = P.getPlan(effId);
        const dispPlan = P.getPlan(dispId);
        const isPreview = dispId !== effId;

        if ($("hub-plan-pill")) {
          $("hub-plan-pill").textContent = effPlan.name + (hubPlanState.planStatus && !/^(active|trialing)$/i.test(hubPlanState.planStatus) ? " (" + hubPlanState.planStatus + ")" : "");
        }
        if ($("hub-session-lbl")) {
          $("hub-session-lbl").textContent = hubPlanState.authenticated
            ? hubPlanState.email + " · Sesión Resident ID activa"
            : "Modo offline local · 21 módulos gratuitos";
        }
        if ($("hub-session-actions")) {
          if (hubPlanState.authenticated) {
            $("hub-session-actions").innerHTML =
              '<button type="button" class="btn btn-primary btn-sm" id="btn-hub-plans">Cambiar plan</button>' +
              '<a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Inicio</a>' +
              '<button type="button" class="btn btn-danger btn-sm" id="btn-hub-logout">Cerrar sesión</button>';
          } else {
            $("hub-session-actions").innerHTML =
              '<a class="btn btn-primary btn-sm" href="./acceso/?modo=registro" id="btn-hub-signup">Crear cuenta</a>' +
              '<a class="btn btn-secondary btn-sm" href="./acceso/?modo=login" id="btn-hub-login">Iniciar sesión</a>' +
              '<a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Ver planes</a>';
          }
        }
        if ($("pw-kicker")) {
          $("pw-kicker").textContent = isPreview
            ? "01B · Vista previa: " + dispPlan.name + " · Plan activo real: " + effPlan.name
            : "01B · Espacio según tu Plan";
        }
        if ($("pw-title")) {
          $("pw-title").textContent = isPreview
            ? "Comparando " + dispPlan.name + " (tu plan activo es " + effPlan.name + ")"
            : "Capacidades activas · " + effPlan.name;
        }
        if ($("pw-sub")) {
          $("pw-sub").textContent = dispPlan.tagline;
        }
        if ($("plan-preview-pills")) {
          $("plan-preview-pills").querySelectorAll("[data-plan-preview]").forEach((b) => {
            b.classList.toggle("active", b.dataset.planPreview === dispId);
          });
        }
        if ($("plan-capabilities-grid")) {
          const realCaps = P.getCapabilities(effId);
          $("plan-capabilities-grid").innerHTML = realCaps.map((c) => {
            const previewIncluded = P.canUse(dispId, c.id);
            const badgeTxt = c.unlocked
              ? "Activo en tu plan"
              : (isPreview && previewIncluded ? "Vista previa · " + c.requiredPlanName : "Requiere " + c.requiredPlanName);
            const actTxt = c.unlocked
              ? "Abrir herramienta →"
              : "Desbloquear ($" + c.requiredPlanMonthlyMxn + " MXN/mes) →";
            return '<button type="button" class="cap-card" data-cap-id="' + escapeHtml(c.id) + '" data-cap-state="' + (c.unlocked ? "unlocked" : "locked") + '">' +
              '<div class="cap-top"><span class="cap-badge">' + escapeHtml(badgeTxt) + '</span></div>' +
              '<div class="cap-title">' + escapeHtml(c.title) + '</div>' +
              '<div class="cap-desc">' + escapeHtml(c.desc) + '</div>' +
              '<div class="cap-act">' + escapeHtml(actTxt) + '</div>' +
            '</button>';
          }).join("");
        }
        if ($("plan-recommended-apps") && $("plan-rec-lbl")) {
          $("plan-rec-lbl").textContent = "Módulos recomendados para " + dispPlan.name;
          const recIds = P.getRecommendedAppIds(dispId);
          $("plan-recommended-apps").innerHTML = recIds.map((id) => {
            const sp = SPECIALTIES.find((x) => x.id === id);
            if (!sp) return "";
            return '<a class="plan-rec-chip" href="' + sp.href + '" data-plan-launch="' + sp.id + '">' +
              (sp.icon ? '<img src="' + sp.icon + '" alt="" />' : '') +
              '<span>' + escapeHtml(sp.appName) + '</span>' +
            '</a>';
          }).join("");
        }
      }
      function applyServerEntitlements(ent) {
        if (!ent) return;
        hubPlanState.planId = ent.planId || "free";
        hubPlanState.planStatus = ent.planStatus || "active";
        hubPlanState.entitlements = ent.entitlements || (window.RAPlans ? window.RAPlans.getEntitlements(hubPlanState.planId, hubPlanState.planStatus) : null);
        hubPlanState.previewPlanId = "";
        if ($("cl-plan-badge")) {
          $("cl-plan-badge").textContent = "Plan: " + (hubPlanState.authenticated ? hubPlanState.planId : "Offline");
        }
        if (hubPlanState.authenticated) persistSessionMeta();
        renderPlanWorkspace();
        if (typeof renderGrid === "function") renderGrid();
      }
      function handleCapAction(capId) {
        const P = window.RAPlans;
        if (!P) return;
        const effId = getEffectivePlanId();
        const cap = P.getCapabilities(effId).find((x) => x.id === capId);
        if (!cap) return;
        if (!cap.unlocked) {
          const targetPlan = cap.requiredPlanId;
          if (hubPlanState.authenticated) {
            setPlanUpgradeNotice(
              '<strong>' + escapeHtml(cap.title) + '</strong> requiere <strong>' + escapeHtml(cap.requiredPlanName) + '</strong> ($' + cap.requiredPlanMonthlyMxn + ' MXN/mes). ' +
              '<button type="button" class="btn btn-primary btn-sm" id="btn-pw-open-plans" style="margin-left:8px">Ver planes y activar</button>',
              "warn"
            );
          } else {
            setPlanUpgradeNotice(
              '<strong>' + escapeHtml(cap.title) + '</strong> requiere cuenta Resident ID y plan <strong>' + escapeHtml(cap.requiredPlanName) + '</strong> ($' + cap.requiredPlanMonthlyMxn + ' MXN/mes). ' +
              '<a class="btn btn-primary btn-sm" href="./acceso/?modo=registro&plan=' + encodeURIComponent(targetPlan) + '" style="margin-left:8px">Crear cuenta con este plan</a> ' +
              '<a class="btn btn-secondary btn-sm" href="./acceso/?modo=login" style="margin-left:4px">Iniciar sesión</a>',
              "warn"
            );
          }
          return;
        }
        setPlanUpgradeNotice("", "");
        if (cap.actionKind === "scroll_apps") {
          const el = $("sec-especialidades");
          if (el) el.scrollIntoView({ behavior: "smooth" });
        } else if (cap.actionKind === "open_fase4") {
          openFase4Modal("rag");
        } else if (cap.actionKind === "open_vault") {
          openCloudModal("vault");
        } else if (cap.actionKind === "open_citas") {
          location.href = "./citas/";
        } else if (cap.actionKind === "open_fase3") {
          openCloudModal("fase3");
        }
      }
      async function handleHubLogout() {
        try { ensureCloudClientUrl(); await cloudClient.logout(); } catch {}
        cloudDek = null;
        myIdentityKp = null;
        clinicCatalog = [];
        hubPlanState = {
          authenticated: false,
          email: "",
          planId: "free",
          planStatus: "active",
          entitlements: window.RAPlans ? window.RAPlans.getEntitlements("free") : null,
          previewPlanId: "",
          desiredPlan: ""
        };
        clearSessionMeta();
        if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: Offline";
        setPlanUpgradeNotice("", "");
        setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");
        renderPlanWorkspace();
        if (typeof renderGrid === "function") renderGrid();
      }
      async function rehydratePlanSession() {
        if (!cloudClient || !window.RAPlans) return;
        let meta = {};
        try { meta = JSON.parse(sessionStorage.getItem("ra_v1_auth_meta") || "{}") || {}; } catch {}
        const apiUrl = meta.apiUrl || getCloudUrlSaved() || OFFICIAL_CLOUD_URL;
        try {
          cloudClient.setBaseUrl(apiUrl);
          const ref = await cloudClient.refreshSession();
          const ent = await cloudClient.getEntitlements();
          hubPlanState.desiredPlan = meta.desiredPlan || "";
          applyServerEntitlements(ent);
          const eff = getEffectivePlanId();
          if (hubPlanState.desiredPlan && window.RAPlans.getPlan(hubPlanState.desiredPlan).tier > window.RAPlans.getPlan(eff).tier) {
            const want = window.RAPlans.getPlan(hubPlanState.desiredPlan);
            setPlanUpgradeNotice(
              'Tu cuenta (' + escapeHtml((ref && ref.user && ref.user.email) || hubPlanState.email) + ') está activa en <strong>' + escapeHtml(window.RAPlans.getPlan(eff).name) + '</strong>. Elegiste <strong>' + escapeHtml(want.name) + '</strong> ($' + want.monthlyMxn + ' MXN/mes): ' +
              '<button type="button" class="btn btn-primary btn-sm" id="btn-pw-open-plans" style="margin-left:8px">Activar suscripción</button>',
              "ok"
            );
          }
        } catch {
          clearSessionMeta();
        }
      }
"""


def main() -> int:
    html = HTML_PATH.read_text(encoding="utf-8")

    if 'id="sec-plan-workspace"' in html and "v0.25" in html:
        print("index.html ya esta en v0.25")
        return 0

    # 1. CSS header-nav responsiveness + plan styles
    old_nav_css = ".header-nav { display: none; align-items: center; gap: 26px; font-size: 13px; font-weight: 600; color: var(--muted); }"
    new_nav_css = ".header-nav { display: none; align-items: center; gap: clamp(12px, 1.4vw, 22px); font-size: 13px; font-weight: 600; color: var(--muted); flex-wrap: wrap; }"
    assert old_nav_css in html, "falta .header-nav css"
    html = html.replace(old_nav_css, new_nav_css, 1)

    css_anchor = "    .toast { border-radius: 999px; padding: 12px 20px; }"
    assert css_anchor in html, "falta css_anchor"
    html = html.replace(css_anchor, css_anchor + CSS_ADDON, 1)

    # 2. Version pills & desktop nav
    assert '<span class="ver-pill">v0.24</span>' in html, "falta ver-pill v0.24"
    html = html.replace('<span class="ver-pill">v0.24</span>', '<span class="ver-pill">v0.25</span>', 1)

    old_header_nav = """      <nav class="header-nav" aria-label="Secciones principales">
        <a href="#sec-especialidades">Especialidades</a>
        <button type="button" id="nav-open-cie10">CIE-10</button>
        <button type="button" id="nav-open-dgis">DGIS</button>
        <a href="#sec-nucleo">Núcleo Core</a>
        <button type="button" id="nav-open-settings">Ajustes</button>
      </nav>"""
    new_header_nav = """      <nav class="header-nav" aria-label="Secciones principales">
        <a href="./inicio/">Inicio</a>
        <a href="#sec-plan-workspace">Mi Plan</a>
        <a href="#sec-especialidades">Especialidades</a>
        <button type="button" id="nav-open-cie10">CIE-10</button>
        <button type="button" id="nav-open-dgis">DGIS</button>
        <a href="#sec-nucleo">Núcleo Core</a>
        <button type="button" id="nav-open-settings">Ajustes</button>
        <a href="./acceso/">Cuenta</a>
      </nav>"""
    assert old_header_nav in html, "falta old_header_nav"
    html = html.replace(old_header_nav, new_header_nav, 1)

    # 3. Hero rail, orbit & session bar
    html = html.replace('<span class="hero-index">MÉXICO · 18 MÓDULOS EN VIVO</span>', '<span class="hero-index">MÉXICO · 21 MÓDULOS EN VIVO</span>', 1)
    html = html.replace('<span class="orbit-num">18</span>', '<span class="orbit-num">21</span>', 1)

    hero_rail_end = """      <div class="hero-rail">
        <span class="hero-kicker">01 · Plataforma Clínica Offline · LFPDPPP · NOM-004</span>
        <span class="hero-index">MÉXICO · 21 MÓDULOS EN VIVO</span>
      </div>"""
    assert hero_rail_end in html, "falta hero_rail_end"
    html = html.replace(hero_rail_end, hero_rail_end + SESSION_BAR_HTML, 1)

    # 4. Seccion 01B Workspace por plan + filtro "Para mi plan"
    spec_sec_anchor = '    <section class="sec" id="sec-especialidades">'
    assert spec_sec_anchor in html, "falta spec_sec_anchor"
    html = html.replace(spec_sec_anchor, WORKSPACE_HTML + "\n" + spec_sec_anchor, 1)

    old_pills = """        <div class="pills" id="filter-pills" role="tablist">
          <button type="button" class="pill active" data-filter="all">Todas</button>"""
    new_pills = """        <div class="pills" id="filter-pills" role="tablist">
          <button type="button" class="pill active" data-filter="all">Todas</button>
          <button type="button" class="pill" data-filter="myplan" id="pill-myplan">Para mi plan</button>"""
    assert old_pills in html, "falta old_pills"
    html = html.replace(old_pills, new_pills, 1)

    # 5. Footer version & links
    html = html.replace(
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.24</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.25</span></div>',
        1
    )
    html = html.replace(
        '<a href="#sec-especialidades">Directorio de especialidades (18)</a>',
        '<a href="./inicio/">Página de inicio y planes</a>\n        <a href="./acceso/">Iniciar sesión / Crear cuenta</a>\n        <a href="#sec-especialidades">Directorio de especialidades (21)</a>',
        1
    )

    # 6. Script tag for core/ra-plans-1.0.js
    script_anchor = '  <script src="./core/ra-cie10-1.0.js"></script>'
    assert script_anchor in html, "falta script_anchor"
    html = html.replace(script_anchor, '  <script src="./core/ra-plans-1.0.js"></script>\n' + script_anchor, 1)

    # 7. Filter myplan & sync badge in renderGrid()
    old_filter_block = """        const list = SPECIALTIES.filter((s) => {
          if (activeFilter === "live") return s.status === "live";
          if (activeFilter === "pinned") return favs.has(s.id);
          if (activeFilter === "troncal") return s.group === "troncal";
          if (activeFilter === "spec") return s.group === "spec";
          return true;
        })"""
    new_filter_block = """        const dispPlanForGrid = typeof getDisplayPlanId === "function" ? getDisplayPlanId() : "free";
        const effPlanForGrid = typeof getEffectivePlanId === "function" ? getEffectivePlanId() : "free";
        const list = SPECIALTIES.filter((s) => {
          if (activeFilter === "live") return s.status === "live";
          if (activeFilter === "myplan") return !window.RAPlans || window.RAPlans.isAppRecommended(dispPlanForGrid, s.id);
          if (activeFilter === "pinned") return favs.has(s.id);
          if (activeFilter === "troncal") return s.group === "troncal";
          if (activeFilter === "spec") return s.group === "spec";
          return true;
        })"""
    assert old_filter_block in html, "falta old_filter_block"
    html = html.replace(old_filter_block, new_filter_block, 1)

    old_tags_line = """            '<div class="sc-tags">' + s.tags.slice(0, 2).map((t) => '<span class="mini-tag">' + escapeHtml(t) + '</span>').join("") + '</div>' +"""
    new_tags_line = """            '<div class="sc-tags">' + s.tags.slice(0, 2).map((t) => '<span class="mini-tag">' + escapeHtml(t) + '</span>').join("") + (function () { if (!window.RAPlans) return ""; const tierId = window.RAPlans.getAppSyncTier(s.id); const reqCap = tierId === "enarm" ? "sync_study" : (s.id === "receta" ? "consultorio_lite" : "sync_clinical"); const unlocked = window.RAPlans.canUse(effPlanForGrid, reqCap); const reqPlan = window.RAPlans.getPlan(tierId); return '<span class="mini-tag">' + escapeHtml(unlocked ? "Nube activa" : ("Nube: " + reqPlan.name)) + '</span>'; })() + '</div>' +"""
    assert old_tags_line in html, "falta old_tags_line"
    html = html.replace(old_tags_line, new_tags_line, 1)

    # 8. Hook hubPlanState & cloudClient reactive handlers
    old_cloud_init = """      const cloudClient = (window.RACloud && typeof window.RACloud.createClient === "function")
        ? window.RACloud.createClient({
            onAuthChange: (st) => {
              if ($("cl-plan-badge")) {
                const p = st && st.user && st.user.planId ? st.user.planId : (st && st.authenticated ? "free" : "Offline");
                $("cl-plan-badge").textContent = "Plan: " + p;
              }
            }
          })
        : null;
      window.RA_CLOUD = { client: cloudClient };"""
    new_cloud_init = PLAN_LOGIC_JS + r"""
      const cloudClient = (window.RACloud && typeof window.RACloud.createClient === "function")
        ? window.RACloud.createClient({
            onAuthChange: (st) => {
              const auth = !!(st && st.authenticated);
              const u = (st && st.user) || null;
              const p = u && u.planId ? u.planId : (auth ? "free" : "Offline");
              if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: " + p;
              hubPlanState.authenticated = auth;
              hubPlanState.email = (u && u.email) || "";
              hubPlanState.planId = auth ? p : "free";
              hubPlanState.planStatus = (u && u.planStatus) || "active";
              hubPlanState.entitlements = window.RAPlans ? window.RAPlans.getEntitlements(hubPlanState.planId, hubPlanState.planStatus) : null;
              if (auth) {
                hubPlanState.previewPlanId = "";
                persistSessionMeta();
              }
              renderPlanWorkspace();
              if (typeof renderGrid === "function") renderGrid();
            }
          })
        : null;
      window.RA_CLOUD = { client: cloudClient };
      if ($("plan-session-bar")) {
        $("plan-session-bar").addEventListener("click", (e) => {
          if (e.target.closest("#btn-hub-plans")) { openCloudModal("plans"); return; }
          if (e.target.closest("#btn-hub-logout")) { handleHubLogout(); return; }
        });
      }
      if ($("plan-preview-pills")) {
        $("plan-preview-pills").addEventListener("click", (e) => {
          const b = e.target.closest("[data-plan-preview]");
          if (!b || !window.RAPlans) return;
          const chosen = b.dataset.planPreview;
          hubPlanState.previewPlanId = chosen === getEffectivePlanId() ? "" : chosen;
          renderPlanWorkspace();
          renderGrid();
        });
      }
      if ($("plan-capabilities-grid")) {
        $("plan-capabilities-grid").addEventListener("click", (e) => {
          const c = e.target.closest("[data-cap-id]");
          if (c) handleCapAction(c.dataset.capId);
        });
      }
      if ($("plan-upgrade-msg")) {
        $("plan-upgrade-msg").addEventListener("click", (e) => {
          if (e.target.closest("#btn-pw-open-plans")) openCloudModal("plans");
        });
      }
      if ($("plan-recommended-apps")) {
        $("plan-recommended-apps").addEventListener("click", (e) => {
          const a = e.target.closest("[data-plan-launch]");
          if (a) rememberLaunch(a.dataset.planLaunch);
        });
      }"""
    assert old_cloud_init in html, "falta old_cloud_init"
    html = html.replace(old_cloud_init, new_cloud_init, 1)

    # 9. Sync entitlements after login/passkey/load-plans and logout cleanup
    old_verify = """            setCloudStatus("cl-auth-status", "Sesión conectada: " + res.user.email + " (plan " + res.user.planId + ").", "ok");
            if (window.RA_CLOUD) window.RA_CLOUD.dek = cloudDek;"""
    new_verify = """            setCloudStatus("cl-auth-status", "Sesión conectada: " + res.user.email + " (plan " + res.user.planId + ").", "ok");
            if (window.RA_CLOUD) window.RA_CLOUD.dek = cloudDek;
            cloudClient.getEntitlements().then(applyServerEntitlements).catch(() => {});"""
    assert old_verify in html, "falta old_verify"
    html = html.replace(old_verify, new_verify, 1)

    old_logout = """      if ($("btn-cl-logout")) {
        $("btn-cl-logout").addEventListener("click", async () => {
          try { ensureCloudClientUrl(); await cloudClient.logout(); } catch {}
          cloudDek = null;
          myIdentityKp = null;
          clinicCatalog = [];
          setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");
        });
      }"""
    new_logout = """      if ($("btn-cl-logout")) {
        $("btn-cl-logout").addEventListener("click", handleHubLogout);
      }"""
    assert old_logout in html, "falta old_logout"
    html = html.replace(old_logout, new_logout, 1)

    old_passkey_ok = """            setCloudStatus("cl-auth-status", "Acceso Passkey correcto: " + res.user.email, "ok");"""
    new_passkey_ok = """            setCloudStatus("cl-auth-status", "Acceso Passkey correcto: " + res.user.email, "ok");
            cloudClient.getEntitlements().then(applyServerEntitlements).catch(() => {});"""
    assert old_passkey_ok in html, "falta old_passkey_ok"
    html = html.replace(old_passkey_ok, new_passkey_ok, 1)

    old_load_plans = """            if (cloudClient.getAccessToken()) {
              const ent = await cloudClient.getEntitlements();
              activePlan = ent.planId || "free";
              if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: " + activePlan;
            }"""
    new_load_plans = """            if (cloudClient.getAccessToken()) {
              const ent = await cloudClient.getEntitlements();
              activePlan = ent.planId || "free";
              if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: " + activePlan;
              applyServerEntitlements(ent);
            }"""
    assert old_load_plans in html, "falta old_load_plans"
    html = html.replace(old_load_plans, new_load_plans, 1)

    # 10. Init: renderPlanWorkspace() + conditional rehydratePlanSession() ONLY if session hint / checkout return
    old_init = """      applyTheme(document.documentElement.dataset.initTheme !== "light");
      renderGrid();
      renderResume();
      renderHubRitmo();
      updateProfileStat();
      if (window.RARitmo) window.RARitmo.startReminderLoop({ baseHref: "./apps/ritmo/" });"""
    new_init = """      applyTheme(document.documentElement.dataset.initTheme !== "light");
      renderPlanWorkspace();
      renderGrid();
      renderResume();
      renderHubRitmo();
      updateProfileStat();
      if (window.RARitmo) window.RARitmo.startReminderLoop({ baseHref: "./apps/ritmo/" });
      (function () {
        let shouldRehydrate = false;
        try {
          shouldRehydrate = sessionStorage.getItem("ra_v1_auth_hint") === "1" || new URLSearchParams(location.search).get("checkout") === "ok";
        } catch {}
        if (shouldRehydrate) rehydratePlanSession();
      })();"""
    assert old_init in html, "falta old_init"
    html = html.replace(old_init, new_init, 1)

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: Hub actualizado a v0.25 en", HTML_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
