"""Parche idempotente para actualizar Hub index.html de v0.26 a v0.27:
- Enlace al embudo /diagnostico/ desde #wedge-focus-bar y pie de pagina
- Boton secundario de Pase Temporada ENARM ($899 MXN pago unico) en #cl-plans-grid y rehidratacion
- Telemetria agregada de piloto estrictamente opt-in con Resident ID (sin PII ni escritura en frio)
- Tarjeta Anest Assist v1.22 (91 pruebas) y nota LFPDPPP de telemetria opt-in en #modal-legal
Uso: python herramientas/parches/patch_hub_v0.27.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HTML_PATH = ROOT / "index.html"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} para fragmento {old[:70]!r}, encontrado={n}")
    return src.replace(old, new, count)


def main() -> int:
    html = HTML_PATH.read_text(encoding="utf-8")

    if "piloto-cloud-optin" in html and "sendOptInTelemetry" in html and "v0.27" in html:
        print("Hub ya esta en v0.27")
        return 0

    # 1. Version v0.26 -> v0.27
    html = rep(
        html,
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.26</span></h1>',
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.27</span></h1>',
        1
    )
    html = rep(
        html,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.26</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.27</span></div>',
        1
    )

    # 2. Enlace /diagnostico/ en #wedge-focus-bar y footer
    html = rep(
        html,
        '        <button type="button" class="pill active" data-wedge-pick="all">Ver las 21 apps</button>\n      </div>',
        '        <button type="button" class="pill active" data-wedge-pick="all">Ver las 21 apps</button>\n        <a class="pill" href="./diagnostico/" id="btn-wedge-diag">Mini-diagnóstico 5 preg.</a>\n      </div>',
        1
    )
    html = rep(
        html,
        '        <a href="./inicio/">Página de inicio y planes</a>\n        <a href="./acceso/">Iniciar sesión / Crear cuenta</a>',
        '        <a href="./inicio/">Página de inicio y planes</a>\n        <a href="./diagnostico/">Mini-diagnóstico ENARM (5 preg.)</a>\n        <a href="./acceso/">Iniciar sesión / Crear cuenta</a>',
        1
    )

    # 3. Subseccion de telemetria agregada opt-in en #sec-piloto
    old_piloto_end = """          <div class="btn-row" style="margin-top:8px">
            <button type="button" class="btn btn-danger btn-sm" id="btn-piloto-reset-ok">Confirmar reinicio</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-reset-cancel">Cancelar</button>
          </div>
        </div>
      </div>"""
    new_piloto_end = old_piloto_end[:-6] + """        <div style="margin-top:12px;padding-top:10px;border-top:1px solid var(--line)">
          <label class="field" style="display:flex;align-items:center;gap:10px;cursor:pointer;margin-bottom:8px">
            <input type="checkbox" id="piloto-cloud-optin" style="width:auto;margin:0" />
            <span>Enviar métricas agregadas de piloto a la nube (opt-in con Resident ID, sin PII ni texto libre)</span>
          </label>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-cloud-summary">Consultar resumen nube / piloto</button>
          </div>
          <pre id="piloto-cloud-box" style="display:none;margin-top:8px;padding:10px;border-radius:10px;background:var(--surface-2);color:var(--text);font-family:var(--mono);font-size:12px;overflow:auto;max-height:220px;white-space:pre-wrap;border:1px solid var(--border)"></pre>
        </div>
      </div>"""
    html = rep(html, old_piloto_end, new_piloto_end, 1)

    # 4. Nota de telemetria opt-in en #legal-privacidad
    old_legal_li = '          <li><strong>De sus pacientes:</strong>'
    new_legal_li = '          <li><strong>Telemetría opcional de piloto:</strong> el modo offline nunca envía telemetría. Quien conecte Resident ID y active voluntariamente las métricas de piloto transmite únicamente eventos técnicos agregados (módulo abierto, enfoque inicial, puntaje numérico) sin datos de pacientes ni texto libre, eliminables con ARCO.</li>\n          <li><strong>De sus pacientes:</strong>'
    html = rep(html, old_legal_li, new_legal_li, 1)

    # 5. Tarjeta Anest Assist v1.22 en SPECIALTIES
    html = rep(
        html,
        """          appName: "Anest Assist",
          version: "v1.21",""",
        """          appName: "Anest Assist",
          version: "v1.22",""",
        1
    )
    html = rep(
        html,
        '          tags: ["NOM-006", "3 Pesos", "Anestésicos locales", "90 pruebas"],',
        '          tags: ["NOM-006", "3 Pesos", "Anestésicos locales", "91 pruebas"],',
        1
    )

    # 6. Helper sendOptInTelemetry y llamada segura ante quota_error
    old_safe = """        } catch (_) {
          showToast("Almacenamiento lleno: libera espacio o descarga un respaldo cifrado.");
          return false;
        }"""
    new_safe = """        } catch (_) {
          showToast("Almacenamiento lleno: libera espacio o descarga un respaldo cifrado.");
          try { if (typeof sendOptInTelemetry === "function") sendOptInTelemetry("quota_error", "hub", { source: "hub" }); } catch (__) {}
          return false;
        }"""
    html = rep(html, old_safe, new_safe, 1)

    # 7. Eventos opt-in al abrir app y al elegir enfoque en #wedge-focus-bar
    html = rep(
        html,
        """      function rememberLaunch(id) {
        safeSetItem(K("last_app"), id);
        try {
          if (window.RAMetrics && window.RAMetrics.isEnabled()) window.RAMetrics.recordApp(id);
        } catch {}
      }""",
        """      function rememberLaunch(id) {
        safeSetItem(K("last_app"), id);
        try {
          if (window.RAMetrics && window.RAMetrics.isEnabled()) window.RAMetrics.recordApp(id);
        } catch {}
        try { sendOptInTelemetry("app_open", id, { source: "hub" }); } catch {}
      }""",
        1
    )
    html = rep(
        html,
        """      if ($("wedge-focus-bar")) {
        $("wedge-focus-bar").addEventListener("click", (e) => {
          const b = e.target.closest("[data-wedge-pick]"); if (!b) return;
          activeFilter = b.dataset.wedgePick;
          syncFilterUi();
          renderGrid();
        });
      }""",
        """      if ($("wedge-focus-bar")) {
        $("wedge-focus-bar").addEventListener("click", (e) => {
          const b = e.target.closest("[data-wedge-pick]"); if (!b) return;
          activeFilter = b.dataset.wedgePick;
          syncFilterUi();
          renderGrid();
          try { sendOptInTelemetry("onboarding_pick", "hub", { wedge: activeFilter }); } catch {}
        });
      }""",
        1
    )

    # 8. Rehidratacion desiredInterval season y sendOptInTelemetry + Pase Temporada en #cl-plans-grid
    old_rehyd = """          if (hubPlanState.desiredPlan && window.RAPlans.getPlan(hubPlanState.desiredPlan).tier > window.RAPlans.getPlan(eff).tier) {
            const want = window.RAPlans.getPlan(hubPlanState.desiredPlan);
            setPlanUpgradeNotice(
              'Tu cuenta (' + escapeHtml((ref && ref.user && ref.user.email) || hubPlanState.email) + ') está activa en <strong>' + escapeHtml(window.RAPlans.getPlan(eff).name) + '</strong>. Elegiste <strong>' + escapeHtml(want.name) + '</strong> ($' + want.monthlyMxn + ' MXN/mes): ' +
              '<button type="button" class="btn btn-primary btn-sm" id="btn-pw-open-plans" style="margin-left:8px">Activar suscripción</button>',
              "ok"
            );
          }"""
    new_rehyd = """          if (hubPlanState.desiredPlan && window.RAPlans.getPlan(hubPlanState.desiredPlan).tier > window.RAPlans.getPlan(eff).tier) {
            const want = window.RAPlans.getPlan(hubPlanState.desiredPlan);
            const priceLabel = (meta.desiredInterval === "season" && want.seasonMxn)
              ? window.RAPlans.formatPrice(want.id, "season")
              : ("$" + want.monthlyMxn + " MXN/mes");
            setPlanUpgradeNotice(
              'Tu cuenta (' + escapeHtml((ref && ref.user && ref.user.email) || hubPlanState.email) + ') está activa en <strong>' + escapeHtml(window.RAPlans.getPlan(eff).name) + '</strong>. Elegiste <strong>' + escapeHtml(want.name) + '</strong> (' + escapeHtml(priceLabel) + '): ' +
              '<button type="button" class="btn btn-primary btn-sm" id="btn-pw-open-plans" style="margin-left:8px">Activar suscripción</button>',
              "ok"
            );
          }"""
    html = rep(html, old_rehyd, new_rehyd, 1)

    old_render_plans = """      function renderPlansFallback(plans, activeId, checkoutEnabled) {
        const list = plans || [
          { id: "free", name: "Gratis Offline", monthlyMxn: 0, features: ["21 módulos offline", "Respaldo AES-GCM manual"] },
          { id: "enarm", name: "ENARM Pro", monthlyMxn: 199, features: ["Resident ID + Sync estudio SM-2"] },
          { id: "residente", name: "Plan Residente", monthlyMxn: 299, features: ["Sync E2EE 15 apps + HC NOM-004"] },
          { id: "consultorio", name: "Consultorio Lite", monthlyMxn: 499, features: ["Agenda pública sin PII + .ics + Recetario"] }
        ];
        if (!$("cl-plans-grid")) return;
        $("cl-plans-grid").innerHTML = list.map((p) =>
          '<div class="plan-card' + (p.id === activeId ? " active" : "") + '">'
          + '<strong>' + escapeHtml(p.name) + '</strong>'
          + '<div class="plan-price">' + (p.monthlyMxn ? "$" + p.monthlyMxn + " MXN/mes" : "$0 MXN") + '</div>'
          + '<div class="cfg-help" style="margin:0">' + escapeHtml((p.features || []).join(" · ")) + '</div>'
          + (p.id !== "free" ? '<button type="button" class="btn btn-primary btn-sm" data-cl-buy="' + escapeHtml(p.id) + '">' + (checkoutEnabled ? "Suscribirme" : "Suscribirme (pendiente Stripe)") + "</button>" : "")
          + "</div>"
        ).join("");
      }"""
    new_render_plans = """      const CLOUD_TEL_OPTIN_KEY = "ra_v1_telemetry_cloud_optin";
      function isCloudTelemetryEnabled() {
        try { return localStorage.getItem(CLOUD_TEL_OPTIN_KEY) === "1"; } catch { return false; }
      }
      function sendOptInTelemetry(eventType, moduleId, meta) {
        try {
          if (!isCloudTelemetryEnabled()) return;
          if (typeof cloudClient === "undefined" || !cloudClient || !cloudClient.getAccessToken()) return;
          ensureCloudClientUrl();
          cloudClient.sendTelemetryEvent(eventType, moduleId, meta || {}).catch(() => {});
        } catch {}
      }
      function renderPlansFallback(plans, activeId, checkoutEnabled) {
        const list = plans || (window.RAPlans ? window.RAPlans.listPlans() : [
          { id: "free", name: "Gratis Offline", monthlyMxn: 0, features: ["21 módulos offline", "Respaldo AES-GCM manual"] },
          { id: "enarm", name: "ENARM Pro", monthlyMxn: 199, seasonMxn: 899, features: ["Resident ID + Sync estudio SM-2"] },
          { id: "residente", name: "Plan Residente", monthlyMxn: 299, features: ["Sync E2EE 15 apps + HC NOM-004"] },
          { id: "consultorio", name: "Consultorio Lite", monthlyMxn: 499, features: ["Agenda pública sin PII + .ics + Recetario"] }
        ]);
        if (!$("cl-plans-grid")) return;
        $("cl-plans-grid").innerHTML = list.map((p) => {
          const buyBtn = p.id !== "free"
            ? '<button type="button" class="btn btn-primary btn-sm" data-cl-buy="' + escapeHtml(p.id) + '" data-cl-interval="month">' + (checkoutEnabled ? "Suscribirme" : "Suscribirme (pendiente Stripe)") + "</button>"
            : "";
          const seasonBtn = (p.id === "enarm" && p.seasonMxn)
            ? '<button type="button" class="btn btn-secondary btn-sm" data-cl-buy="enarm" data-cl-interval="season">Pase Temporada ($' + escapeHtml(String(p.seasonMxn)) + ' único)</button>'
            : "";
          return '<div class="plan-card' + (p.id === activeId ? " active" : "") + '">'
            + '<strong>' + escapeHtml(p.name) + '</strong>'
            + '<div class="plan-price">' + (p.monthlyMxn ? "$" + p.monthlyMxn + " MXN/mes" : "$0 MXN") + '</div>'
            + '<div class="cfg-help" style="margin:0">' + escapeHtml((p.features || []).join(" · ")) + '</div>'
            + buyBtn + seasonBtn
            + "</div>";
        }).join("");
      }"""
    html = rep(html, old_render_plans, new_render_plans, 1)

    old_buy_handler = """            ensureCloudClientUrl();
            const r = await cloudClient.createCheckout(btn.getAttribute("data-cl-buy"), "month");
            if (r && r.url) location.href = r.url;"""
    new_buy_handler = """            ensureCloudClientUrl();
            const buyPlan = btn.getAttribute("data-cl-buy");
            const buyInt = btn.getAttribute("data-cl-interval") || "month";
            sendOptInTelemetry("checkout_intent", "cloud", { planId: buyPlan, interval: buyInt });
            const r = await cloudClient.createCheckout(buyPlan, buyInt);
            if (r && r.url) location.href = r.url;"""
    html = rep(html, old_buy_handler, new_buy_handler, 1)

    # 9. Sincronizar UI opt-in de telemetria en refreshPilotoUi y handlers
    old_piloto_ref = """        const on = M.isEnabled();
        if ($("piloto-optin")) $("piloto-optin").checked = on;"""
    new_piloto_ref = """        const on = M.isEnabled();
        if ($("piloto-optin")) $("piloto-optin").checked = on;
        if ($("piloto-cloud-optin")) $("piloto-cloud-optin").checked = isCloudTelemetryEnabled();"""
    html = rep(html, old_piloto_ref, new_piloto_ref, 1)

    old_piloto_reset_end = """      if ($("btn-piloto-reset-ok")) {
        $("btn-piloto-reset-ok").addEventListener("click", () => {
          if (!window.RAMetrics) return;
          window.RAMetrics.reset();
          refreshPilotoUi(true);
          showToast("Contadores locales del piloto reiniciados.");
        });
      }"""
    new_piloto_reset_end = old_piloto_reset_end + """
      if ($("piloto-cloud-optin")) {
        $("piloto-cloud-optin").addEventListener("change", () => {
          const on = !!$("piloto-cloud-optin").checked;
          safeSetItem(CLOUD_TEL_OPTIN_KEY, on ? "1" : "0");
          showToast(on ? "Telemetría opt-in en nube activada (solo con Resident ID)." : "Telemetría opt-in en nube desactivada.");
        });
      }
      if ($("btn-piloto-cloud-summary")) {
        $("btn-piloto-cloud-summary").addEventListener("click", async () => {
          const box = $("piloto-cloud-box");
          if (!box) return;
          try {
            ensureCloudClientUrl();
            if (!cloudClient.getAccessToken()) {
              box.textContent = "Conecta primero tu cuenta Resident ID en Cuenta y Nube E2EE para consultar el resumen.";
              box.style.display = "block";
              return;
            }
            const sum = await cloudClient.getTelemetrySummary();
            box.textContent = JSON.stringify(sum, null, 2);
            box.style.display = "block";
          } catch (err) {
            box.textContent = (err && err.message) || "No se pudo consultar el resumen en la nube.";
            box.style.display = "block";
          }
        });
      }"""
    html = rep(html, old_piloto_reset_end, new_piloto_reset_end, 1)

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: Hub actualizado a v0.27 en", HTML_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
