# -*- coding: utf-8 -*-
"""Hub v0.48 · La entrada solo ofrece lo que funciona, y sin internet nadie se queda fuera de sus pacientes (26 dic 2026).

Revisión de lo publicado (v0.47), comprobada en el sitio real:
- «Continuar con Google», «Apple» y «Microsoft» eran lo primero de la portada y llevaban a una pantalla en blanco con
  {"ok":false,"error":"Ruta auth no encontrada."}: la nube publicada es la 1.3.0 y todavía no los conoce. El correo está en pausa.
  Ahora la página pregunta a la nube qué está activo (RACloud.accesos) y solo eso sale. El día que se carguen las llaves, los botones aparecen solos.
- Primero va lo que siempre funciona: elegir quién eres y crear la cuenta con PIN.
- Sin internet no se puede crear una cuenta: a quien ya tenía sus apps en el teléfono se le abre el catálogo en vez de la puerta.
- Si el equipo ya guarda pacientes, notas o avance, la puerta lo dice: siguen ahí.
Sin claves nuevas. Tarjeta del Recetario a v1.73.

Uso:  python herramientas/parches/patch_hub_v0.48.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

h = Doc("index.html")
h.rep('<span class="ver-pill">v0.47</span>', '<span class="ver-pill">v0.48</span>', 1)
h.rep('<span class="foot-ver">v0.47</span>', '<span class="foot-ver">v0.48</span>', 1)
h.rep('''        if (!tieneCuenta) {
          d.dataset.sinCuenta = "1";
''', '''        if (!tieneCuenta) {
          /* v0.48 · Sin internet no se puede crear la cuenta: quien ya tenía sus apps en este equipo entra a ellas */
          if (typeof navigator !== "undefined" && navigator.onLine === false) { d.dataset.sinRed = "1"; return; }
          d.dataset.sinCuenta = "1";
''', 1)
# Lo que ve alguien nuevo
h.rep('''            <p class="casa-que">Acceso obligatorio · Gratis y sin internet al entrar</p>
            <h3>Inicia sesión o crea tu cuenta</h3>
            <p>Entra con Google, Apple o Microsoft, o elige tu perfil para abrir la app de tu especialidad y tu expediente en una sola pantalla.</p>
            <p class="casa-priv">Tus pacientes se cifran solo en tu equipo; Google, Apple o Microsoft únicamente verifican tu acceso.</p>
''', '''            <p class="casa-que">Gratis · Funciona sin internet</p>
            <h3>Crea tu cuenta</h3>
            <p>Elige quién eres para abrir la app de tu especialidad y tu expediente en una sola pantalla. Tarda un minuto.</p>
            <p class="casa-datos">Lo que ya tenías en este equipo (pacientes, notas y avance) sigue aquí. Crea tu cuenta y lo abres igual que antes.</p>
            <p class="casa-priv">Tus pacientes se quedan solo en tu equipo.</p>
''', 1)
i = h.txt.index('            <div class="casa-oauth">\n'); j = h.txt.index('            <div class="casa-sep">o crea tu cuenta con tu perfil</div>\n', i); botones = h.txt[i:j]
assert botones.count("data-hub-oauth=") == 3
h.txt = h.txt[:i] + h.txt[j + len('            <div class="casa-sep">o crea tu cuenta con tu perfil</div>\n'):]
for p in ("google", "apple", "microsoft"): botones = botones.replace('<a class="casa-oauth-btn" data-hub-oauth="%s"' % p, '<a class="casa-oauth-btn hidden" data-hub-oauth="%s"' % p)
assert botones.count("casa-oauth-btn hidden") == 3
h.rep('''            <div class="casa-links">
              <a href="./acceso/?modo=login">Entrar con correo o Face ID</a>
              <a href="./apps/receta/#respaldo">Recuperar con mi respaldo</a>
''', '''            <!-- Ocultos hasta que la nube confirme que funcionan (RACloud.accesos) -->
            <div class="casa-otras hidden" id="casa-otras">
              <div class="casa-sep">o entra con</div>
''' + "".join("  " + x + "\n" for x in botones.rstrip("\n").split("\n")) + '''            </div>
            <div class="casa-links">
              <a class="hidden" id="casa-correo" href="./acceso/?modo=login">Entrar con mi correo</a>
              <a href="./apps/receta/#respaldo">Ya tengo cuenta: recuperarla con mi respaldo</a>
''', 1)
h.rep('''        if (document.documentElement.dataset.nuevo) (function (c) { c.dataset.modo = "registro"; c.classList.remove("hidden"); })(document.getElementById("hub-casa"));</script>
''', '''        if (document.documentElement.dataset.nuevo) (function (c) {
          c.dataset.modo = "registro"; c.classList.remove("hidden");
          try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (/^(ra_v1_|tyo_|anest_)/.test(k) && !/theme|principal|perfil_rol|cloud_url|_hub_|tyo_dark/.test(k) && (localStorage.getItem(k) || "").length > 60) { c.dataset.datos = "1"; break; } } } catch (_) {}
        })(document.getElementById("hub-casa"));</script>
''', 1)
h.rep("    .casa-que, .casa-priv, .casa-roles a small { display: none; }\n", '''    .casa-que, .casa-priv, .casa-datos, .casa-roles a small { display: none; }
    .casa-otras { display: flex; flex-direction: column; gap: 12px; }
''', 1)
h.rep("    html[data-nuevo] .hub-casa p:not(.casa-que):not(.casa-priv) { font-size: 15.5px; line-height: 1.5; }\n", '''    html[data-nuevo] .hub-casa p:not(.casa-que):not(.casa-priv) { font-size: 15.5px; line-height: 1.5; }
    html[data-nuevo] .hub-casa[data-datos] .casa-datos { display: block; padding: 11px 14px; border: 1px solid var(--gold-line); border-radius: 14px; background: var(--gold-soft); color: var(--text); font-size: 14.5px; }
''', 1)
# La puerta, ya cargada la página
h.rep('''      function syncHubOauthLinks() {
''', '''      let accesosVistos = "";
      /* v0.48 · Sale solo lo que la nube confirma. En localhost, solo si la prueba dice qué nube usar (?api=) */
      function mostrarAccesos(api, isLocal, qApi) {
        if (typeof window.RACloud.accesos !== "function" || accesosVistos === api || (isLocal && !qApi)) return;
        accesosVistos = api;
        window.RACloud.accesos(api).then((a) => {
          let alguno = false;
          document.querySelectorAll("[data-hub-oauth]").forEach((b) => { const si = !!a[b.getAttribute("data-hub-oauth")]; b.classList.toggle("hidden", !si); alguno = alguno || si; });
          if ($("casa-otras")) $("casa-otras").classList.toggle("hidden", !alguno);
          if ($("casa-correo")) $("casa-correo").classList.toggle("hidden", !a.correo);
        });
      }
      function syncHubOauthLinks() {
''', 1)
h.rep('''        if (!window.RACloud || typeof window.RACloud.createClient !== "function") return;
        let cli;
        try { cli = window.RACloud.createClient({ baseUrl: api }); } catch { return; }
''', '''        if (!window.RACloud || typeof window.RACloud.createClient !== "function") return;
        mostrarAccesos(api, isLocal, qApi);
        let cli;
        try { cli = window.RACloud.createClient({ baseUrl: api }); } catch { return; }
''', 1)
h.rep("        if (!dentro && !tieneCuenta) {\n", '''        if (!dentro && !tieneCuenta && document.documentElement.dataset.sinRed !== "1") {
          try { sessionStorage.removeItem("ra_v1_post_auth_next"); } catch {} /* empezó de nuevo desde la portada: ya no va a la app que había pedido */
''', 1)
i = h.txt.index('appName: "Recetario",'); j = h.txt.index('\n        {\n          id:', i); b = h.txt[i:j]
nb = b.replace('version: "v1.72"', 'version: "v1.73"', 1); assert nb.count("v1.73") == 1
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

w = Doc("sw.js"); w.rep('"resident-assist-hub-v0.47"', '"resident-assist-hub-v0.48"', 1); w.save()

# ------------------------------------------------------------------ /acceso/: primero la acción, en una sola pantalla
a = Doc("acceso/index.html")
ini = a.txt.index('    <section class="card" id="auth-context-card">'); med = a.txt.index('    <section class="card">\n      <div class="tab-row" role="tablist">'); fin = a.txt.index("  </main>")
oauth = a.txt[a.txt.index('      <div class="oauth-stack" id="oauth-providers">'):a.txt.index('      <div class="oauth-sep">o con tu correo profesional</div>')].rstrip("\n")
assert oauth.count('class="oauth-btn"') == 3
oauth = oauth.replace('class="oauth-btn"', 'class="oauth-btn hidden"')
tabs = a.txt[a.txt.index('      <div class="tab-row" role="tablist">'):a.txt.index('      <div class="oauth-stack" id="oauth-providers">')].rstrip("\n")
paneles = a.txt[a.txt.index('      <div id="panel-login">'):a.txt.index('      <div id="auth-status" class="alert"')].rstrip("\n")
srv = a.txt[a.txt.index('      <details class="srv-box hidden" id="auth-srv-details">'):a.txt.index("    </section>\n  </main>")].rstrip("\n")
incluido = a.txt[a.txt.index('      <div class="preview-box" id="auth-included-box">'):a.txt.index('      <div class="trust-box">')].rstrip("\n")
mete = lambda s: "\n".join(("  " + x if x.strip() else x) for x in s.split("\n"))
a.txt = a.txt[:ini] + '''    <section class="card accion" id="auth-action-card">
      <h1 id="auth-titulo">Crea tu cuenta</h1>
      <p class="muted" id="auth-sub">Es gratis y tarda un minuto. Después, todo funciona sin internet.</p>
      <div class="dest-pill hidden" id="auth-dest-pill"></div>
      <div class="alert ok hidden" id="auth-datos">Lo que ya tenías en este equipo (pacientes, notas y avance) sigue aquí. Crea tu cuenta y lo abres igual que antes.</div>

      <a class="btn btn-primary btn-ancho" id="btn-auth-pin-account" href="../apps/receta/#registro">Crear mi cuenta</a>
      <a class="btn btn-ancho" id="btn-auth-respaldo" href="../apps/receta/#respaldo">Ya tengo cuenta: recuperarla con mi respaldo</a>

      <!-- Ocultos hasta que la nube confirme que funcionan (RACloud.accesos) -->
      <div class="hidden" id="auth-otras">
        <div class="oauth-sep">o entra con</div>
''' + mete(oauth) + '''
      </div>
      <div class="hidden" id="auth-correo">
        <div class="oauth-sep">o con tu correo</div>
''' + mete(tabs) + "\n" + mete(paneles) + '''
      </div>

      <div id="auth-status" class="alert" role="status" aria-live="polite"></div>
''' + srv + '''
    </section>

    <section class="card" id="auth-context-card">
''' + incluido + '''

      <div class="trust-box">
        <strong>Tus pacientes, solo contigo</strong>
        <span>Los expedientes, las notas y las recetas se quedan en tu equipo. Tu cuenta solo abre la puerta.</span>
      </div>
    </section>
''' + a.txt[fin:]
a.rep('    .btn-sm { min-height: 38px;', '''    .btn-ancho { width: 100%; min-height: 52px; margin-top: 10px; font-size: 15.5px; text-align: center; }
    .btn-primary.btn-ancho { margin-top: 20px; }
    .accion h1 { margin-top: 0; }
    .accion .oauth-stack { margin-bottom: 0; }
    #auth-included-box { margin-top: 0; }
    @media (min-width: 900px) { .accion { order: 2; } }
    .btn-sm { min-height: 38px;''', 1)
a.rep("background: var(--inset); color: var(--text); font-size: 14.5px; outline: none;", "background: var(--inset); color: var(--text); font-size: 16px; outline: none; /* con menos de 16 px el iPhone agranda la pantalla al tocar el campo */", 1)
a.rep("    main {\n      position: relative; z-index: 1; padding: 24px var(--gutter)", "    main {\n      position: relative; z-index: 1; padding: 18px var(--gutter)", 1)
a.rep('content="Iniciar sesión o crear tu cuenta gratuita en Resident Assist con Google, Apple, Microsoft, correo o PIN personal."', 'content="Crea tu cuenta gratuita de Resident Assist o entra a la que ya tienes."', 1)
a.rep('''        $("auth-dest-pill").textContent = "Al entrar irás directo a " + destNombre;
        $("auth-dest-pill").classList.remove("hidden");
      }
''', '''        $("auth-dest-pill").textContent = "Al entrar irás directo a " + destNombre;
        $("auth-dest-pill").classList.remove("hidden");
        if (destNombre !== "tu app") { $("auth-titulo").textContent = "Crea tu cuenta para abrir " + destNombre; $("auth-dest-pill").classList.add("hidden"); }
      }
      /* 26 dic 2026 · Este equipo ya tiene cuenta: se entra con su PIN. O tiene pacientes de antes de la cuenta: siguen ahí */
      var yaTieneCuenta = false;
      try {
        yaTieneCuenta = !!localStorage.getItem("ra_v1_receta_boveda");
        for (var i = 0, k; !yaTieneCuenta && i < localStorage.length; i++) {
          k = localStorage.key(i);
          if (/^(ra_v1_|tyo_|anest_)/.test(k) && !/theme|principal|perfil_rol|cloud_url|_hub_|tyo_dark/.test(k) && (localStorage.getItem(k) || "").length > 60) { $("auth-datos").classList.remove("hidden"); break; }
        }
      } catch (_) {}
      if (yaTieneCuenta) {
        $("auth-titulo").textContent = "Ya tienes tu cuenta en este equipo";
        $("auth-sub").textContent = "Ábrela con tu PIN, tu huella o Face ID.";
        $("btn-auth-pin-account").textContent = "Entrar a mi cuenta";
        $("btn-auth-pin-account").setAttribute("href", "../apps/receta/");
        $("btn-auth-respaldo").classList.add("hidden");
      }
''', 1)
a.rep('''            msg: "El envío de códigos por correo está en pausa temporal. Puedes entrar con Google, Apple o Microsoft, o crear tu cuenta con PIN aquí abajo."''', '''            msg: "El envío de códigos por correo está en pausa temporal. Usa «Crear mi cuenta», aquí arriba: no necesita correo."''', 1)
a.rep('''setStatus("Face ID / huella no disponible en este navegador. Usa Google, Apple, Microsoft o tu correo.", "warn");''', '''setStatus("Este navegador no tiene Face ID ni huella. Usa el código que llega a tu correo.", "warn");''', 1)
a.rep('''setStatus("El acceso con " + provLabel + " estará activo en cuanto se configuren sus llaves en Cloudflare. Mientras tanto, puedes crear tu cuenta con PIN aquí abajo o entrar con tu correo.", "warn");''', '''setStatus("El acceso con " + provLabel + " todavía no está activo. Usa «Crear mi cuenta», aquí arriba: tarda un minuto.", "warn");''', 1)
a.rep('''no tiene el correo verificado. Verifícalo o crea tu cuenta con PIN aquí abajo.", "danger");''', '''no tiene el correo verificado. Verifícalo o usa «Crear mi cuenta», aquí arriba.", "danger");''', 1)
a.rep('''      applyTheme(document.documentElement.dataset.initTheme !== "light", false);
      setAuthTab(currentMode);
''', '''      /* Sale solo lo que la nube confirma. En localhost, solo si la prueba dice qué nube usar (?api=) */
      if (client && typeof window.RACloud.accesos === "function" && (!isLocal || qApi)) {
        window.RACloud.accesos(activeSrvUrl).then(function (acc) {
          var alguno = false, botones = document.querySelectorAll("[data-oauth]"), n;
          for (n = 0; n < botones.length; n++) { var si = !!acc[botones[n].getAttribute("data-oauth")]; botones[n].classList.toggle("hidden", !si); alguno = alguno || si; }
          $("auth-otras").classList.toggle("hidden", !alguno);
          $("auth-correo").classList.toggle("hidden", !(acc.correo || qApi));
        });
      }

      applyTheme(document.documentElement.dataset.initTheme !== "light", false);
      setAuthTab(currentMode);
''', 1)
a.save()


# ------------------------------------------------------------------ versiones en pruebas y documentos
def sube(rel, pares):
    d = Doc(rel)
    for a, b, n in pares: d.rep(a, b, n)
    d.save()


sube("pruebas/e2e_hub_v029.cjs", [("'Hub v0.47 en 390 px", "'Hub v0.48 en 390 px", 1), ("boot.ver === 'v0.47'", "boot.ver === 'v0.48'", 1)])
sube("pruebas/e2e_inicio_acceso_planes.cjs", [("Hub v0.47 autenticado", "Hub v0.48 autenticado", 2)])
sube("pruebas/e2e_ra.cjs", [("'Hub v0.47 con 21", "'Hub v0.48 con 21", 1), ("/v0\\.47/", "/v0\\.48/", 1), ("resident-assist-hub-v0.47", "resident-assist-hub-v0.48", 2), ("la caché v0.47", "la caché v0.48", 1), ("Recetario v1.72", "Recetario v1.73", 2),
     ("190/190 pruebas (Consultorio", "191/191 pruebas (Consultorio", 1), ("/190\\/190 pruebas aprobadas/", "/191\\/191 pruebas aprobadas/", 1)])
d = Doc("pruebas/e2e_ra.cjs"); n = d.txt.count("receta-assist-v1.72"); assert n >= 1; d.txt = d.txt.replace("receta-assist-v1.72", "receta-assist-v1.73"); d.save()
import io, re
from _inicio_minimal import ROOT
def linea(rel, pares):  # por renglón: sirve aunque el archivo mezcle saltos de línea
    f = os.path.join(ROOT, rel); b = io.open(f, "rb").read()
    for v, n in pares:
        v, n = v.encode("utf-8"), n.encode("utf-8"); c = b.count(v); assert c == 1, (rel, c, v[:90].decode("utf-8", "replace")); b = b.replace(v, n)
    io.open(f, "wb").write(b); print("ok", rel)


linea("README.md", [("(`residentassist.app`) — v0.47", "(`residentassist.app`) — v0.48"), ("Hub v0.47 (100 % gratis sin precios ni cobros + acceso obligatorio con Google, Apple, Microsoft, correo/Face ID o cuenta con PIN;", "Hub v0.48 (100 % gratis sin precios ni cobros + acceso obligatorio: cuenta con PIN y, cuando la nube confirma que funcionan, Google, Apple, Microsoft o correo;"),
                    ("receta/ Recetario v1.72     (190 pruebas", "receta/ Recetario v1.73     (191 pruebas")])
linea("CLAUDE.md", [("- **Hub v0.47 (raíz `main`):** `index.html` (", "- **Hub v0.48 (raíz `main`):** `index.html` (la entrada solo ofrece lo que funciona [v0.48: Google, Apple, Microsoft y correo salen si la nube los confirma con `RACloud.accesos`; sin internet la puerta no deja a nadie fuera de sus pacientes, ni aquí ni en las 20 apps] + "),
                    ("| receta | Recetario | v1.72 | 190 | Propia offline-first (", "| receta | Recetario | v1.73 | 191 | Propia offline-first (**el registro te lleva a la app que pediste** [v1.73: `ra_v1_post_auth_next` de `/acceso/`] y solo ofrece lo que funciona + ")])
linea("docs/PLAN-PAGINA-PRINCIPAL.md", [("(Recetario v1.72 + Hub v0.47)", "(Recetario v1.73 + Hub v0.48)"),
      ("Solo permanecen públicas `/inicio/`,", "**Solo sale lo que funciona (v1.73 / Hub v0.48):** los botones de Google, Apple y Microsoft y el correo nacen ocultos y aparecen cuando la nube los confirma (`RACloud.accesos` lee `/v1/health`); la cuenta con PIN va primero y no depende de la nube. **Sin internet nadie se queda fuera de sus pacientes:** no se puede crear una cuenta, así que la puerta deja pasar. Quien pidió una app sin tener cuenta llega a ella al terminar su registro. Solo permanecen públicas `/inicio/`,")])
