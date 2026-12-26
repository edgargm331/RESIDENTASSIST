# -*- coding: utf-8 -*-
"""Hub v0.46: acceso obligatorio con Google, Apple, Microsoft, correo o cuenta local (sin bypass)."""
import io
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def patch_file(rel, edits):
    p = os.path.join(RAIZ, rel)
    t = io.open(p, encoding="utf-8").read()
    for a, b, n in edits:
        c = t.count(a)
        if c != n:
            raise AssertionError(f"{rel}: esperado {n}, encontrado {c} para {a[:80]!r}")
        t = t.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="").write(t)
    print("ok", rel)


HEAD_OLD = """  <script>
    /* v0.42 · Tu página principal (docs/PLAN-PAGINA-PRINCIPAL.md). Adentro de ella, volver al Hub solo le avisa; afuera, si la tienes encendida, el Hub te lleva.
       Con ?apps se queda el catálogo («Todas las apps», «Usar las apps sin entrar») mientras esta pestaña siga abierta. */
    (function () {
      try {
        var d = document.documentElement, q = location.search, apps = /[?&]apps\\b/.test(q);
        if (window.parent !== window) {
          if (!apps && window.parent.RAPrincipal && window.parent.RAPrincipal.recibe("", window)) { window.stop(); return; }
          d.dataset.raDentro = "1";
          return;
        }
        if (apps) { sessionStorage.setItem("ra_v1_hub_apps", "1"); return; }
        /* v0.43 · Alguien nuevo (ninguna app ha guardado nada en este teléfono): primero una sola pregunta y el catálogo más abajo */
        if (!location.hash && sessionStorage.getItem("ra_v1_hub_apps") !== "1" && /^(\\?de=[\\w-]*)?$/.test(q)) {
          var nuevo = true;
          for (var i = 0; nuevo && i < localStorage.length; i++) if (/^(ra_v1_(?!theme$)|anest_(?!theme$)|tyo_(?!theme_v2$|dark$))/.test(localStorage.key(i))) nuevo = false;
          if (nuevo) d.dataset.nuevo = "1";
        }
        if (localStorage.getItem("ra_v1_principal") === "1" && sessionStorage.getItem("ra_v1_hub_apps") !== "1" && !location.hash && /^(\\?de=[\\w-]*)?$/.test(q)) {
          d.style.visibility = "hidden";
          setTimeout(function () { d.style.visibility = ""; }, 4000);
          location.replace("./apps/receta/");
        }
      } catch (_) {}
    })();
  </script>"""

HEAD_NEW = """  <script>
    /* v0.46 · Acceso obligatorio y página principal (docs/PLAN-PAGINA-PRINCIPAL.md).
       Sin cuenta o sesión activa en este equipo, el Hub solo muestra la puerta de acceso (Google, Apple, Microsoft, correo o cuenta con PIN).
       Con cuenta activa, si tu página principal está encendida te lleva a ella; con ?apps abre el catálogo mientras siga esta pestaña. */
    (function () {
      try {
        var d = document.documentElement, q = location.search, apps = /[?&]apps\\b/.test(q);
        if (window.parent !== window) {
          if (!apps && window.parent.RAPrincipal && window.parent.RAPrincipal.recibe("", window)) { window.stop(); return; }
          d.dataset.raDentro = "1";
          return;
        }
        var tieneCuenta = !!(localStorage.getItem("ra_v1_receta_boveda") || localStorage.getItem("ra_v1_cuenta_activa"));
        if (!tieneCuenta) {
          d.dataset.sinCuenta = "1";
          d.dataset.nuevo = "1";
          return;
        }
        if (apps) { sessionStorage.setItem("ra_v1_hub_apps", "1"); return; }
        if (localStorage.getItem("ra_v1_principal") === "1" && sessionStorage.getItem("ra_v1_hub_apps") !== "1" && !location.hash && /^(\\?de=[\\w-]*)?$/.test(q)) {
          d.style.visibility = "hidden";
          setTimeout(function () { d.style.visibility = ""; }, 4000);
          location.replace("./apps/receta/");
        }
      } catch (_) {}
    })();
  </script>"""

CSS_OLD = """    /* v0.43 · Primera visita: la pregunta llena la pantalla; cada opción dice qué te da */
    .casa-que, .casa-roles a small { display: none; }
    html[data-nuevo] .hero-rail, html[data-nuevo] #ra-greet, html[data-nuevo] body.ra-tabs .ra-tabbar { display: none; }
    html[data-nuevo] .hub-casa[data-modo="registro"] { min-height: calc(100svh - 104px); align-content: center; margin: 0 0 18px; padding: 8px 2px 24px; border: 0; background: none; box-shadow: none; }
    html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro { display: grid; grid-template-columns: minmax(0, 1fr); gap: 14px; width: 100%; max-width: 460px; margin: 0 auto; }
    html[data-nuevo] .hub-casa .casa-que { display: block; font-size: 15px; color: var(--muted); }
    html[data-nuevo] .hub-casa h3 { font-size: 36px; }
    html[data-nuevo] .hub-casa p { font-size: 16px; }
    html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-roles { grid-column: 1; grid-row: auto; min-width: 0; grid-template-columns: minmax(0, 1fr); gap: 11px; margin-top: 4px; }
    html[data-nuevo] .casa-roles a { place-items: center start; align-content: center; gap: 3px; min-height: 80px; padding: 14px 18px; text-align: left; font-family: var(--font-display); font-size: 22px; border-radius: 20px; background: var(--card); }
    html[data-nuevo] .casa-roles a small { display: block; font-family: var(--font); font-size: 14.5px; font-weight: 450; line-height: 1.35; color: var(--muted); }
    html[data-nuevo] .casa-no { min-height: 44px; font-size: 14.5px; }
    .casa-fila { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
    .casa-fila b { font-weight: 600; }
    @media (min-width: 860px) {
      .hub-casa { padding: 18px 22px; }
      .hub-casa[data-modo="registro"] > .casa-registro { grid-template-columns: minmax(0, 1fr) auto; align-items: center; gap: 6px 24px; }
      .hub-casa[data-modo="registro"] > .casa-registro h3, .hub-casa[data-modo="registro"] > .casa-registro p, .hub-casa[data-modo="registro"] > .casa-registro .casa-no { grid-column: 1; }
      .hub-casa[data-modo="registro"] > .casa-registro .casa-roles { grid-column: 2; grid-row: 1 / 4; min-width: 390px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] { padding: 36px 24px 48px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro { max-width: 980px; grid-template-columns: minmax(0, 1fr) minmax(380px, 440px); gap: 12px 56px; align-items: center; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-que { grid-column: 1; font-size: 15.5px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro h3 { grid-column: 1; font-size: 54px; line-height: 1.02; letter-spacing: -0.028em; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro p:not(.casa-que) { grid-column: 1; font-size: 17px; line-height: 1.5; max-width: 34ch; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-no { grid-column: 1; margin-top: 8px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-roles { grid-column: 2; grid-row: 1 / 5; min-width: 0; gap: 12px; margin-top: 0; }
      html[data-nuevo] .casa-roles a { min-height: 88px; padding: 18px 22px; box-shadow: 0 2px 12px rgba(40, 30, 15, 0.05); transition: border-color 0.16s ease, transform 0.14s ease, background-color 0.15s ease; }
      body.dark html[data-nuevo] .casa-roles a, html[data-nuevo] body.dark .casa-roles a { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04); }
      html[data-nuevo] .casa-roles a:hover { transform: translateY(-1px); border-color: var(--gold-line); }
    }"""

CSS_NEW = """    /* v0.46 · Acceso obligatorio: sin cuenta no se muestra el catálogo ni las apps; Google, Apple, Microsoft o cuenta con PIN */
    html[data-sin-cuenta] .header-nav,
    html[data-sin-cuenta] .header-actions #btn-settings,
    html[data-sin-cuenta] .header-actions #btn-cie10,
    html[data-sin-cuenta] #btn-cie10,
    html[data-sin-cuenta] .hero > :not(#hub-casa),
    html[data-sin-cuenta] main > :not(.hero),
    html[data-sin-cuenta] .ra-tabbar,
    html[data-sin-cuenta] .site-foot { display: none !important; }
    .casa-que, .casa-priv, .casa-roles a small { display: none; }
    .casa-copy { display: flex; flex-direction: column; gap: 10px; }
    .casa-panel { display: flex; flex-direction: column; gap: 12px; }
    .casa-oauth { display: flex; flex-direction: column; gap: 9px; }
    .casa-oauth-btn {
      display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; min-height: 48px;
      padding: 10px 16px; border: 1px solid var(--line-2); border-radius: 15px; background: var(--card);
      color: var(--text); font-size: 14.5px; font-weight: 650; text-decoration: none;
      box-shadow: 0 1px 4px rgba(40, 30, 15, 0.04);
      transition: border-color 0.16s ease, background-color 0.15s ease, transform 0.12s ease;
    }
    body.dark .casa-oauth-btn { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04); }
    .casa-oauth-btn:hover { border-color: var(--gold-line); background: var(--tint-2); }
    .casa-oauth-btn:active { transform: scale(0.99); }
    .casa-oauth-btn svg { width: 19px; height: 19px; flex: none; display: block; }
    .casa-sep { display: flex; align-items: center; gap: 12px; margin: 2px 0; color: var(--muted); font-size: 12.5px; font-weight: 550; }
    .casa-sep::before, .casa-sep::after { content: ""; flex: 1; height: 1px; background: var(--line); }
    .casa-links { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 18px; margin-top: 2px; }
    .casa-links a { display: inline-flex; align-items: center; min-height: 40px; color: var(--muted); font-size: 13.5px; text-decoration: underline; text-underline-offset: 3px; }
    .casa-links a:hover { color: var(--text); }
    html[data-nuevo] .hero-rail, html[data-nuevo] #ra-greet, html[data-nuevo] body.ra-tabs .ra-tabbar { display: none; }
    html[data-nuevo] .hub-casa[data-modo="registro"] { min-height: calc(100svh - 104px); align-content: center; margin: 0 0 18px; padding: 12px 2px 28px; border: 0; background: none; box-shadow: none; }
    html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro { display: grid; grid-template-columns: minmax(0, 1fr); gap: 18px; width: 100%; max-width: 470px; margin: 0 auto; }
    html[data-nuevo] .hub-casa .casa-que { display: block; font-size: 14.5px; color: var(--gold-text); font-weight: 600; }
    html[data-nuevo] .hub-casa h3 { font-size: 36px; line-height: 1.05; }
    html[data-nuevo] .hub-casa p:not(.casa-que):not(.casa-priv) { font-size: 15.5px; line-height: 1.5; }
    html[data-nuevo] .hub-casa .casa-priv { display: block; font-size: 13.5px; line-height: 1.45; color: var(--muted); }
    html[data-nuevo] .casa-panel { padding: 18px; border: 1px solid var(--line-2); border-radius: 24px; background: var(--card); box-shadow: 0 8px 28px rgba(40, 30, 15, 0.06); }
    html[data-nuevo] body.dark .casa-panel, body.dark html[data-nuevo] .casa-panel { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 14px 36px rgba(0, 0, 0, 0.34); }
    html[data-nuevo] .casa-oauth-btn { background: var(--card-2); }
    html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-roles { grid-template-columns: minmax(0, 1fr); gap: 9px; margin-top: 0; }
    html[data-nuevo] .casa-roles a { place-items: center start; align-content: center; gap: 2px; min-height: 66px; padding: 12px 16px; text-align: left; font-family: var(--font-display); font-size: 20px; border-radius: 16px; background: var(--bg); }
    html[data-nuevo] .casa-roles a small { display: block; font-family: var(--font); font-size: 13.5px; font-weight: 450; line-height: 1.32; color: var(--muted); }
    html[data-nuevo] .casa-no { min-height: 44px; font-size: 14.5px; }
    .casa-fila { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
    .casa-fila b { font-weight: 600; }
    @media (min-width: 860px) {
      .hub-casa { padding: 18px 22px; }
      .hub-casa[data-modo="registro"] > .casa-registro { grid-template-columns: minmax(0, 1fr) minmax(380px, 440px); align-items: center; gap: 16px 40px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] { padding: 36px 24px 48px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro { max-width: 1020px; grid-template-columns: minmax(0, 1.02fr) minmax(400px, 460px); gap: 16px 56px; align-items: center; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-que { font-size: 14.5px; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro h3 { font-size: 54px; line-height: 1.02; letter-spacing: -0.028em; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro p:not(.casa-que):not(.casa-priv) { font-size: 17px; line-height: 1.5; max-width: 36ch; }
      html[data-nuevo] .hub-casa[data-modo="registro"] > .casa-registro .casa-priv { max-width: 38ch; margin-top: 6px; }
      html[data-nuevo] .casa-panel { padding: 24px; border-radius: 26px; }
      html[data-nuevo] .casa-roles a { min-height: 70px; padding: 13px 18px; transition: border-color 0.16s ease, transform 0.14s ease, background-color 0.15s ease; }
      html[data-nuevo] .casa-roles a:hover { transform: translateY(-1px); border-color: var(--gold-line); }
    }"""

SVG_OLD = """    <symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></symbol>
  </svg>"""

SVG_NEW = """    <symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></symbol>
    <symbol id="i-google" viewBox="0 0 24 24"><path fill="#4285F4" d="M23.49 12.27c0-.79-.07-1.54-.19-2.27H12v4.51h6.47a5.53 5.53 0 0 1-2.4 3.63v3.02h3.88c2.27-2.09 3.54-5.17 3.54-8.89Z"/><path fill="#34A853" d="M12 24c3.24 0 5.95-1.07 7.94-2.91l-3.88-3.02c-1.08.72-2.45 1.15-4.06 1.15-3.12 0-5.77-2.11-6.72-4.95H1.27v3.12A12 12 0 0 0 12 24Z"/><path fill="#FBBC05" d="M5.28 14.27A7.2 7.2 0 0 1 4.9 12c0-.79.14-1.56.38-2.27V6.61H1.27A12 12 0 0 0 0 12c0 1.94.46 3.77 1.27 5.39l4.01-3.12Z"/><path fill="#EA4335" d="M12 4.78c1.76 0 3.34.61 4.58 1.79l3.44-3.44C17.95 1.19 15.24 0 12 0 7.31 0 3.25 2.69 1.27 6.61l4.01 3.12C6.23 6.89 8.88 4.78 12 4.78Z"/></symbol>
    <symbol id="i-apple" viewBox="0 0 24 24"><path fill="currentColor" d="M16.37 12.64c-.02-2.28 1.86-3.38 1.94-3.43-1.06-1.55-2.71-1.76-3.29-1.78-1.4-.14-2.74.83-3.45.83-.72 0-1.82-.81-3-.79-1.54.02-2.96.9-3.75 2.28-1.6 2.78-.41 6.9 1.15 9.15.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.59-.74 2.98-.74 1.39 0 1.79.74 3 .71 1.24-.02 2.02-1.12 2.77-2.22.88-1.28 1.24-2.52 1.26-2.58-.03-.01-2.44-.94-2.47-3.73ZM14.12 5.95c.63-.77 1.06-1.84.94-2.91-.91.04-2.02.61-2.67 1.37-.58.67-1.1 1.76-.96 2.81 1.02.08 2.06-.51 2.69-1.27Z"/></symbol>
    <symbol id="i-microsoft" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="9.8" height="9.8" fill="#F25022"/><rect x="12.7" y="1.5" width="9.8" height="9.8" fill="#7FBA00"/><rect x="1.5" y="12.7" width="9.8" height="9.8" fill="#00A4EF"/><rect x="12.7" y="12.7" width="9.8" height="9.8" fill="#FFB900"/></symbol>
  </svg>"""

CASA_OLD = """      <div class="hub-casa hidden" id="hub-casa">
        <div class="casa-registro">
          <p class="casa-que">Escalas, notas y recetas para tu guardia y tu consultorio. Funciona sin internet.</p>
          <h3>¿Quién eres?</h3>
          <p>Elige tu perfil para abrir la app de tu especialidad y tu expediente en una sola pantalla.</p>
          <div class="casa-roles">
            <a href="./apps/receta/#registro=general">Médico general<small>Consulta, expediente y recetas</small></a>
            <a href="./apps/receta/#registro=residente">Residente<small>Tu especialidad, tus pacientes y tus guardias</small></a>
            <a href="./apps/receta/#registro=estudiante">Estudiante<small>ENARM, clases y casos de práctica</small></a>
          </div>
          <a class="casa-no" href="./?apps" data-casa-no>Ahora no, solo quiero las apps</a>
        </div>
        <div class="casa-estrena">
          <h3>Estrena tu página principal</h3>
          <p>Tu expediente y la app de tu especialidad en una sola pantalla. Tus pacientes y tus recetas quedan igual.</p>
          <div class="casa-fila"><button type="button" class="casa-no" data-casa-no>Ahora no</button><a class="btn btn-secondary btn-sm" href="./apps/receta/#registro">Abrirla</a></div>
        </div>
        <div class="casa-volver"><div class="casa-fila"><b>Tu página principal</b><a class="btn btn-secondary btn-sm" id="btn-casa-volver" href="./apps/receta/">Volver</a></div></div>
      </div>"""

CASA_NEW = """      <div class="hub-casa hidden" id="hub-casa">
        <div class="casa-registro">
          <div class="casa-copy">
            <p class="casa-que">Acceso obligatorio · Gratis y sin internet al entrar</p>
            <h3>Inicia sesión o crea tu cuenta</h3>
            <p>Entra con Google, Apple o Microsoft, o elige tu perfil para abrir la app de tu especialidad y tu expediente en una sola pantalla.</p>
            <p class="casa-priv">Tus pacientes se cifran solo en tu equipo; Google, Apple o Microsoft únicamente verifican tu acceso.</p>
          </div>
          <div class="casa-panel">
            <div class="casa-oauth">
              <a class="casa-oauth-btn" data-hub-oauth="google" href="https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/google/start?return=%2Fapps%2Freceta%2F"><svg aria-hidden="true"><use href="#i-google"/></svg><span>Continuar con Google</span></a>
              <a class="casa-oauth-btn" data-hub-oauth="apple" href="https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/apple/start?return=%2Fapps%2Freceta%2F"><svg aria-hidden="true"><use href="#i-apple"/></svg><span>Continuar con Apple</span></a>
              <a class="casa-oauth-btn" data-hub-oauth="microsoft" href="https://residentassist-cloud.edgargm331.workers.dev/v1/auth/oauth/microsoft/start?return=%2Fapps%2Freceta%2F"><svg aria-hidden="true"><use href="#i-microsoft"/></svg><span>Continuar con Microsoft</span></a>
            </div>
            <div class="casa-sep">o crea tu cuenta con tu perfil</div>
            <div class="casa-roles">
              <a href="./apps/receta/#registro=general">Médico general<small>Consulta, expediente y recetas</small></a>
              <a href="./apps/receta/#registro=residente">Residente<small>Tu especialidad, tus pacientes y tus guardias</small></a>
              <a href="./apps/receta/#registro=estudiante">Estudiante<small>ENARM, clases y casos de práctica</small></a>
            </div>
            <div class="casa-links">
              <a href="./acceso/?modo=login">Entrar con correo o Face ID</a>
              <a href="./apps/receta/#respaldo">Recuperar con mi respaldo</a>
            </div>
          </div>
        </div>
        <div class="casa-estrena">
          <h3>Estrena tu página principal</h3>
          <p>Tu expediente y la app de tu especialidad en una sola pantalla. Tus pacientes y tus recetas quedan igual.</p>
          <div class="casa-fila"><button type="button" class="casa-no" data-casa-no>Ahora no</button><a class="btn btn-secondary btn-sm" href="./apps/receta/#registro">Abrirla</a></div>
        </div>
        <div class="casa-volver"><div class="casa-fila"><b>Tu página principal</b><a class="btn btn-secondary btn-sm" id="btn-casa-volver" href="./apps/receta/">Volver</a></div></div>
      </div>"""

LOGOUT_OLD = """        clearSessionMeta();
        if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: Offline";
        setPlanUpgradeNotice("", "");
        setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");
        renderPlanWorkspace();
        if (typeof renderGrid === "function") renderGrid();
      }"""

LOGOUT_NEW = """        clearSessionMeta();
        try { localStorage.removeItem("ra_v1_cuenta_activa"); } catch {}
        if ($("cl-plan-badge")) $("cl-plan-badge").textContent = "Plan: Offline";
        setPlanUpgradeNotice("", "");
        setCloudStatus("cl-auth-status", "Sesión cerrada en este dispositivo.", "");
        renderPlanWorkspace();
        if (typeof renderGrid === "function") renderGrid();
        if (typeof refreshWelcomeBar === "function") refreshWelcomeBar();
      }"""

REFRESHCASA_OLD = """      /* v0.42 · Tu página principal: a quien no tiene cuenta le pregunta quién es, a quien ya la tenía se la ofrece, y a quien salió al catálogo lo regresa */
      function refreshCasa() {
        const c = $("hub-casa");
        if (!c) return "";
        let cuenta = null, on = null, skip = "";
        try { cuenta = localStorage.getItem(K("receta_boveda")); on = localStorage.getItem(K("principal")); skip = localStorage.getItem(K("hub_casa_skip")) || ""; } catch {}
        const modo = document.documentElement.dataset.raDentro === "1" ? "" : cuenta && on === "1" ? "volver" : skip === "1" || (cuenta && on === "0") ? "" : cuenta ? "estrena" : "registro";
        c.dataset.modo = modo;
        c.classList.toggle("hidden", !modo);
        return modo;
      }
      if ($("hub-casa")) $("hub-casa").addEventListener("click", (e) => {
        if (e.target.closest("[data-casa-no]")) { e.preventDefault(); delete document.documentElement.dataset.nuevo; window.scrollTo(0, 0); safeSetItem(K("hub_casa_skip"), "1"); refreshWelcomeBar(); }
        if (e.target.closest("#btn-casa-volver")) { try { sessionStorage.removeItem("ra_v1_hub_apps"); } catch {} }
      });"""

REFRESHCASA_NEW = """      /* v0.46 · Acceso obligatorio y tu página principal: sin cuenta activa no deja entrar al catálogo */
      function syncHubOauthLinks() {
        const isLocal = location.hostname === "localhost" || location.hostname === "127.0.0.1";
        const qApi = isLocal ? (new URLSearchParams(location.search).get("api") || "").trim() : "";
        const api = qApi || (isLocal ? getCloudUrlSaved() : "") || OFFICIAL_CLOUD_URL;
        if (!window.RACloud || typeof window.RACloud.createClient !== "function") return;
        let cli;
        try { cli = window.RACloud.createClient({ baseUrl: api }); } catch { return; }
        document.querySelectorAll("[data-hub-oauth]").forEach((a) => {
          const prov = a.getAttribute("data-hub-oauth");
          try { a.setAttribute("href", cli.buildOauthStartUrl(prov, { returnPath: "/apps/receta/" })); } catch {}
          if (isLocal && api !== OFFICIAL_CLOUD_URL && !a.dataset.oauthBound) {
            a.dataset.oauthBound = "1";
            a.addEventListener("click", () => { try { localStorage.setItem("ra_v1_cloud_url", api); } catch {} });
          }
        });
      }
      function refreshCasa() {
        const c = $("hub-casa");
        if (!c) return "";
        let boveda = null, cuentaNube = null, on = null, skip = "";
        try {
          boveda = localStorage.getItem(K("receta_boveda"));
          cuentaNube = localStorage.getItem("ra_v1_cuenta_activa");
          on = localStorage.getItem(K("principal"));
          skip = localStorage.getItem(K("hub_casa_skip")) || "";
        } catch {}
        const dentro = document.documentElement.dataset.raDentro === "1";
        const tieneCuenta = !!(boveda || cuentaNube);
        if (!dentro && !tieneCuenta) {
          document.documentElement.dataset.sinCuenta = "1";
          document.documentElement.dataset.nuevo = "1";
          c.dataset.modo = "registro";
          c.classList.remove("hidden");
          syncHubOauthLinks();
          return "registro";
        }
        delete document.documentElement.dataset.sinCuenta;
        delete document.documentElement.dataset.nuevo;
        const modo = dentro ? "" : boveda && on === "1" ? "volver" : skip === "1" || (boveda && on === "0") ? "" : boveda ? "estrena" : "";
        c.dataset.modo = modo;
        c.classList.toggle("hidden", !modo);
        return modo;
      }
      if ($("hub-casa")) $("hub-casa").addEventListener("click", (e) => {
        if (e.target.closest("[data-casa-no]")) {
          e.preventDefault();
          if (document.documentElement.dataset.sinCuenta === "1") return;
          delete document.documentElement.dataset.nuevo;
          window.scrollTo(0, 0);
          safeSetItem(K("hub_casa_skip"), "1");
          refreshWelcomeBar();
        }
        if (e.target.closest("#btn-casa-volver")) { try { sessionStorage.removeItem("ra_v1_hub_apps"); } catch {} }
      });"""

patch_file("index.html", [
    (HEAD_OLD, HEAD_NEW, 1),
    (CSS_OLD, CSS_NEW, 1),
    (SVG_OLD, SVG_NEW, 1),
    (CASA_OLD, CASA_NEW, 1),
    (LOGOUT_OLD, LOGOUT_NEW, 1),
    (REFRESHCASA_OLD, REFRESHCASA_NEW, 1),
    ('<span class="ver-pill">v0.45</span>', '<span class="ver-pill">v0.46</span>', 1),
    ('<span class="foot-ver">v0.45</span>', '<span class="foot-ver">v0.46</span>', 1),
])

patch_file("sw.js", [
    ('const CACHE_NAME = "resident-assist-hub-v0.45";', 'const CACHE_NAME = "resident-assist-hub-v0.46";', 1),
])
