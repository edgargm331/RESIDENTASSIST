# -*- coding: utf-8 -*-
"""Hub v0.47: quitar precios y pantallas de cobro; la plataforma es 100 % gratuita."""
import io
import os

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def patch_file(rel, edits):
    p = os.path.join(RAIZ, rel)
    t = io.open(p, encoding="utf-8").read()
    for a, b, n in edits:
        c = t.count(a)
        if c != n:
            raise AssertionError(f"{rel}: esperado {n}, encontrado {c} para {a[:90]!r}")
        t = t.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="").write(t)
    print("ok", rel)


EDITS_INDEX = [
    ('<span class="ver-pill">v0.46</span>', '<span class="ver-pill">v0.47</span>', 1),
    ('<span class="foot-ver">v0.46</span>', '<span class="foot-ver">v0.47</span>', 1),
    ('<a href="#sec-plan-workspace">Mi Plan</a>', '<a href="#sec-plan-workspace">Mi cuenta</a>', 1),
    (
        """      <div class="plan-session-bar" id="plan-session-bar">
        <div class="psb-info">
          <span class="plan-pill" id="hub-plan-pill">Gratis Offline</span>
          <span class="psb-lbl" id="hub-session-lbl">Sin cuenta · las 21 apps funcionan gratis en este equipo</span>
        </div>
        <div class="psb-actions" id="hub-session-actions">
          <a class="btn btn-primary btn-sm" href="./acceso/?modo=registro" id="btn-hub-signup">Crear cuenta</a>
          <a class="btn btn-secondary btn-sm" href="./acceso/?modo=login" id="btn-hub-login">Iniciar sesión</a>
          <a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Ver planes</a>
        </div>
      </div>""",
        """      <div class="plan-session-bar" id="plan-session-bar">
        <div class="psb-info">
          <span class="plan-pill" id="hub-plan-pill">Cuenta gratuita</span>
          <span class="psb-lbl" id="hub-session-lbl">Cuenta activa · las 21 apps funcionan gratis en este equipo</span>
        </div>
        <div class="psb-actions" id="hub-session-actions">
          <a class="btn btn-primary btn-sm" href="./acceso/?modo=login" id="btn-hub-login">Conectar nube</a>
          <a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Acerca de</a>
        </div>
      </div>""",
        1,
    ),
    (
        '<button type="button" class="ra-plan-mini" id="ra-plan-mini" data-ra-tab="mas"><span class="ra-plan-dot" aria-hidden="true"></span><span class="ra-plan-txt">Plan: <b id="ra-plan-mini-name">Gratis Offline</b></span><span class="ra-plan-go">Ver planes</span></button>',
        '<button type="button" class="ra-plan-mini" id="ra-plan-mini" data-ra-tab="mas"><span class="ra-plan-dot" aria-hidden="true"></span><span class="ra-plan-txt">Cuenta: <b id="ra-plan-mini-name">Cuenta gratuita</b></span><span class="ra-plan-go">Mi cuenta</span></button>',
        1,
    ),
    (
        """    <section class="sec" id="sec-plan-workspace">
      <div class="sec-head">
        <div>
          <span class="sec-kicker" id="pw-kicker">Espacio según tu plan</span>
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
    </section>""",
        """    <section class="sec" id="sec-plan-workspace">
      <div class="sec-head">
        <div>
          <span class="sec-kicker" id="pw-kicker">100 % gratis con tu cuenta</span>
          <h3 id="pw-title">Todo incluido en tu equipo</h3>
          <p class="hero-sub" id="pw-sub" style="margin-top:6px">Las 21 apps clínicas, de estudio y consultorio son gratuitas y funcionan sin internet una vez que entras.</p>
        </div>
        <div class="pills hidden" id="plan-preview-pills" role="group" aria-label="Comparar funciones">
          <button type="button" class="pill active" data-plan-preview="free">Gratis</button>
          <button type="button" class="pill" data-plan-preview="enarm">Estudio</button>
          <button type="button" class="pill" data-plan-preview="residente">Residencia</button>
          <button type="button" class="pill" data-plan-preview="consultorio">Consultorio</button>
        </div>
      </div>
      <div id="plan-upgrade-msg" class="alert" role="status" style="margin-top:0"></div>
      <div class="cap-grid" id="plan-capabilities-grid"></div>
      <div class="plan-rec-box" id="plan-rec-box">
        <div class="quick-lbl" id="plan-rec-lbl">Módulos recomendados para empezar</div>
        <div class="plan-rec-strip" id="plan-recommended-apps"></div>
      </div>
    </section>""",
        1,
    ),
    (
        '<button type="button" class="pill" data-cl-tab="plans">3. Planes y Consultorio</button>',
        '<button type="button" class="pill" data-cl-tab="plans">3. Cuenta y Consultorio</button>',
        1,
    ),
    (
        '<button type="button" class="pill" data-filter="myplan" id="pill-myplan">Para mi plan</button>',
        '<button type="button" class="pill" data-filter="myplan" id="pill-myplan">Recomendadas</button>',
        1,
    ),
    (
        """      <div class="cloud-panel" id="cl-panel-plans">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Planes MXN (Stripe México)</h4>
          <p class="cfg-help">El uso 100 % offline en un dispositivo es gratuito. Las suscripciones habilitan sincronización E2EE y Consultorio Lite. <strong>Próximamente:</strong> timbrado CFDI PAC, WhatsApp Cloud y constancia PSC NOM-151.</p>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-load-plans">Actualizar planes</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-portal">Administrar suscripción</button>
          </div>
          <div id="cl-plan-msg" class="alert" style="margin-top:10px"></div>
          <div id="cl-plans-grid" class="plan-grid"></div>
        </div>
      </div>""",
        """      <div class="cloud-panel" id="cl-panel-plans">
        <div class="modal-section" style="margin-top:8px;padding-top:10px">
          <h4>Estado de tu cuenta (100 % gratis)</h4>
          <p class="cfg-help">Resident Assist es gratis para médicos, residentes y estudiantes. Las 21 apps funcionan en tu equipo sin cobros ni suscripciones. <strong>Próximamente:</strong> timbrado CFDI PAC, WhatsApp Cloud y constancia PSC NOM-151.</p>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-load-plans">Actualizar estado</button>
          </div>
          <div id="cl-plan-msg" class="alert" style="margin-top:10px"></div>
          <div id="cl-plans-grid" class="plan-grid"></div>
        </div>
      </div>""",
        1,
    ),
    (
        """        if ($("hub-plan-pill")) {
          $("hub-plan-pill").textContent = effPlan.name + (hubPlanState.planStatus && !/^(active|trialing)$/i.test(hubPlanState.planStatus) ? " (" + hubPlanState.planStatus + ")" : "");
        }
        if ($("hub-session-lbl")) {
          $("hub-session-lbl").textContent = hubPlanState.authenticated
            ? hubPlanState.email + " · Sesión Resident ID activa"
            : "Sin cuenta · las 21 apps funcionan gratis en este equipo";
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
            ? "Vista previa: " + dispPlan.name + " · Plan activo real: " + effPlan.name
            : "Espacio según tu plan";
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
          $("plan-rec-lbl").textContent = "Módulos recomendados para " + dispPlan.name;""",
        """        if ($("hub-plan-pill")) {
          const pillNombre = effId === "free" ? "Cuenta gratuita" : effPlan.name;
          $("hub-plan-pill").textContent = pillNombre + (hubPlanState.planStatus && !/^(active|trialing)$/i.test(hubPlanState.planStatus) ? " (" + hubPlanState.planStatus + ")" : "");
        }
        if ($("hub-session-lbl")) {
          $("hub-session-lbl").textContent = hubPlanState.authenticated
            ? hubPlanState.email + " · Sesión en la nube activa"
            : "Cuenta activa · las 21 apps funcionan gratis en este equipo";
        }
        if ($("hub-session-actions")) {
          if (hubPlanState.authenticated) {
            $("hub-session-actions").innerHTML =
              '<button type="button" class="btn btn-primary btn-sm" id="btn-hub-plans">Mi cuenta</button>' +
              '<a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Acerca de</a>' +
              '<button type="button" class="btn btn-danger btn-sm" id="btn-hub-logout">Cerrar sesión</button>';
          } else {
            $("hub-session-actions").innerHTML =
              '<a class="btn btn-primary btn-sm" href="./acceso/?modo=login" id="btn-hub-login">Conectar nube</a>' +
              '<a class="btn btn-secondary btn-sm" href="./inicio/" id="btn-hub-landing">Acerca de</a>';
          }
        }
        if ($("pw-kicker")) {
          $("pw-kicker").textContent = "100 % gratis con tu cuenta";
        }
        if ($("pw-title")) {
          $("pw-title").textContent = "Todo incluido en tu equipo";
        }
        if ($("pw-sub")) {
          $("pw-sub").textContent = "Las 21 apps clínicas, de estudio y consultorio son gratuitas y funcionan sin internet una vez que entras.";
        }
        if ($("plan-preview-pills")) {
          $("plan-preview-pills").querySelectorAll("[data-plan-preview]").forEach((b) => {
            b.classList.toggle("active", b.dataset.planPreview === dispId);
          });
        }
        if ($("plan-capabilities-grid")) {
          const realCaps = P.getCapabilities(effId);
          $("plan-capabilities-grid").innerHTML = realCaps.map((c) => {
            const badgeTxt = c.unlocked ? "Disponible gratis" : "Nube opcional · Gratis";
            const actTxt = c.unlocked ? "Abrir herramienta →" : "Ver cómo activar →";
            return '<button type="button" class="cap-card" data-cap-id="' + escapeHtml(c.id) + '" data-cap-state="' + (c.unlocked ? "unlocked" : "locked") + '">' +
              '<div class="cap-top"><span class="cap-badge">' + escapeHtml(badgeTxt) + '</span></div>' +
              '<div class="cap-title">' + escapeHtml(c.title) + '</div>' +
              '<div class="cap-desc">' + escapeHtml(c.desc) + '</div>' +
              '<div class="cap-act">' + escapeHtml(actTxt) + '</div>' +
            '</button>';
          }).join("");
        }
        if ($("plan-recommended-apps") && $("plan-rec-lbl")) {
          $("plan-rec-lbl").textContent = "Módulos recomendados para empezar";""",
        1,
    ),
    (
        """        if (!cap.unlocked) {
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
        }""",
        """        if (!cap.unlocked) {
          if (hubPlanState.authenticated) {
            setPlanUpgradeNotice(
              '<strong>' + escapeHtml(cap.title) + '</strong> es una función opcional en la nube (sin costo). ' +
              '<button type="button" class="btn btn-primary btn-sm" id="btn-pw-open-plans" style="margin-left:8px">Ver estado de cuenta</button>',
              "warn"
            );
          } else {
            setPlanUpgradeNotice(
              '<strong>' + escapeHtml(cap.title) + '</strong> usa tu sesión en la nube (gratis, sin suscripción). ' +
              '<a class="btn btn-primary btn-sm" href="./acceso/?modo=login" style="margin-left:8px">Conectar sesión nube</a>',
              "warn"
            );
          }
          return;
        }""",
        1,
    ),
    (
        """      function renderPlansFallback(plans, activeId, checkoutEnabled) {
        const list = plans || (window.RAPlans ? window.RAPlans.listPlans() : [
          { id: "free", name: "Gratis Offline", monthlyMxn: 0, features: ["21 módulos offline", "Respaldo AES-GCM manual"] },
          { id: "enarm", name: "ENARM Pro", monthlyMxn: 199, features: ["Resident ID + Sync estudio SM-2"] },
          { id: "residente", name: "Plan Residente", monthlyMxn: 299, features: ["Sync E2EE 15 apps + HC NOM-004"] },
          { id: "consultorio", name: "Consultorio Lite", monthlyMxn: 499, features: ["Agenda pública sin PII + .ics + Recetario"] }
        ]);
        if (!$("cl-plans-grid")) return;
        $("cl-plans-grid").innerHTML = list.map((p) => {
          const buyBtn = p.id !== "free"
            ? '<button type="button" class="btn btn-primary btn-sm" data-cl-buy="' + escapeHtml(p.id) + '" data-cl-interval="month">' + (checkoutEnabled ? "Suscribirme" : "Suscribirme (pendiente Stripe)") + "</button>"
            : "";
          // Temporada ENARM oculta hasta revisión legal (TRASPASO.md fila 123, paso 2).
          const seasonBtn = "";
          return '<div class="plan-card' + (p.id === activeId ? " active" : "") + '">'
            + '<strong>' + escapeHtml(p.name) + '</strong>'
            + '<div class="plan-price">' + (p.monthlyMxn ? "$" + p.monthlyMxn + " MXN/mes" : "$0 MXN") + '</div>'
            + '<div class="cfg-help" style="margin:0">' + escapeHtml((p.features || []).join(" · ")) + '</div>'
            + buyBtn + seasonBtn
            + "</div>";
        }).join("");
      }""",
        """      function renderPlansFallback(plans, activeId) {
        if (!$("cl-plans-grid")) return;
        $("cl-plans-grid").innerHTML =
          '<div class="plan-card active">'
          + '<strong>Cuenta gratuita Resident Assist</strong>'
          + '<div class="plan-price">100 % gratis</div>'
          + '<div class="cfg-help" style="margin:0">Las 21 apps clínicas, de estudio y consultorio, expediente cifrado en tu equipo y respaldos sin cobros ni suscripciones.</div>'
          + '</div>';
      }""",
        1,
    ),
    (
        """          const eff = getEffectivePlanId();
          if (hubPlanState.desiredPlan && window.RAPlans.getPlan(hubPlanState.desiredPlan).tier > window.RAPlans.getPlan(eff).tier) {
            const want = window.RAPlans.getPlan(hubPlanState.desiredPlan);
            const priceLabel = (meta.desiredInterval === "season" && want.seasonMxn)
              ? window.RAPlans.formatPrice(want.id, "season")
              : ("$" + want.monthlyMxn + " MXN/mes");
            setPlanUpgradeNotice(
              'Tu cuenta (' + escapeHtml((ref && ref.user && ref.user.email) || hubPlanState.email) + ') está activa en <strong>' + escapeHtml(window.RAPlans.getPlan(eff).name) + '</strong>. Elegiste <strong>' + escapeHtml(want.name) + '</strong> (' + escapeHtml(priceLabel) + '): ' +
              '<button type="button" class="btn btn-primary btn-sm" id="btn-pw-open-plans" style="margin-left:8px">Activar suscripción</button>',
              "ok"
            );
          }""",
        """          const eff = getEffectivePlanId();
          if (ref && ref.user && ref.user.email && !eff) {
            setPlanUpgradeNotice("", "");
          }""",
        1,
    ),
    (
        'if (pill && out) out.textContent = (pill.textContent || "").trim() || "Gratis Offline";',
        'if (pill && out) out.textContent = (pill.textContent || "").trim() || "Cuenta gratuita";',
        1,
    ),
    (
        '          name: "Recetario",\n          appName: "Recetario",\n          version: "v1.71",',
        '          name: "Recetario",\n          appName: "Recetario",\n          version: "v1.72",',
        1,
    ),
]

patch_file("index.html", EDITS_INDEX)
patch_file("sw.js", [
    ('const CACHE_NAME = "resident-assist-hub-v0.46";', 'const CACHE_NAME = "resident-assist-hub-v0.47";', 1),
])
