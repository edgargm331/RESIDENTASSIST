# -*- coding: utf-8 -*-
"""Hub v0.42 · La entrada a tu página principal (va junto con Recetario v1.68; docs/PLAN-PAGINA-PRINCIPAL.md).

- Si ya tienes tu página principal (ra_v1_principal = "1"), residentassist.app te lleva directo a ella.
- Si es la primera vez, el Inicio pregunta quién eres (médico general, residente o estudiante) en una tarjeta destacada y sigue en el registro. «Ahora no» la quita y no vuelve.
- Con ?apps se queda el catálogo de siempre: es lo que abre «Todas las apps» desde la página principal y «Usar las apps sin entrar».
- Dentro de la página principal, volver al Hub regresa a ella, y el encabezado del Hub no se repite.
La bienvenida en 30 s sigue igual para quien no quiere registrarse. Clave nueva: ra_v1_hub_casa_skip; en la pestaña, ra_v1_hub_apps (sessionStorage).

Uso:  python herramientas/parches/patch_hub_v0.42.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

V0, V1 = "0.41", "0.42"
h = Doc("index.html")
h.rep('<span class="ver-pill">v%s</span>' % V0, '<span class="ver-pill">v%s</span>' % V1, 1)
h.rep('<span class="foot-ver">v%s</span>' % V0, '<span class="foot-ver">v%s</span>' % V1, 1)

# 1) Antes de pintar: ¿a tu página principal o al catálogo?
h.rep('''  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
''', '''  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <script>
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
        if (localStorage.getItem("ra_v1_principal") === "1" && sessionStorage.getItem("ra_v1_hub_apps") !== "1" && !location.hash && /^(\\?de=[\\w-]*)?$/.test(q)) {
          d.style.visibility = "hidden";
          setTimeout(function () { d.style.visibility = ""; }, 4000);
          location.replace("./apps/receta/");
        }
      } catch (_) {}
    })();
  </script>
''', 1)

# 2) La tarjeta
h.rep('''    .hub-welcome-bar {
      display: flex;''', '''    /* v0.42 · Tu página principal */
    .hub-casa { display: grid; gap: 10px; margin: 0 0 14px; padding: 16px; border: 1px solid var(--gold-line); border-radius: 22px; background: var(--card); box-shadow: 0 2px 12px rgba(40, 30, 15, 0.05); }
    body.dark .hub-casa { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04); }
    .hub-casa.hidden, .hub-casa > div { display: none; }
    .hub-casa[data-modo="registro"] > .casa-registro, .hub-casa[data-modo="estrena"] > .casa-estrena, .hub-casa[data-modo="volver"] > .casa-volver { display: grid; gap: 10px; }
    .hub-casa h3 { font-family: var(--font-display); font-size: 24px; font-weight: 600; letter-spacing: -0.018em; line-height: 1.1; margin: 0; }
    .hub-casa p { margin: 0; font-size: 14px; line-height: 1.45; color: var(--text-2); }
    .casa-roles { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
    .casa-roles a {
      display: grid; place-items: center; min-height: 54px; padding: 6px 8px; text-align: center; text-decoration: none; color: var(--text);
      font-size: 14px; font-weight: 600; line-height: 1.2; border: 1px solid var(--line-2); border-radius: 15px; background: var(--tint-2);
      transition: border-color 0.16s ease, background-color 0.15s ease;
    }
    .casa-roles a:hover { border-color: var(--gold-line); background: var(--tint-1); }
    .casa-no { justify-self: start; min-height: 36px; padding: 0; border: 0; background: none; color: var(--muted); font-size: 13.5px; text-decoration: underline; text-underline-offset: 3px; }
    .casa-fila { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
    .casa-fila b { font-weight: 600; }
    @media (min-width: 860px) {
      .hub-casa { padding: 18px 22px; }
      .hub-casa[data-modo="registro"] > .casa-registro { grid-template-columns: minmax(0, 1fr) auto; align-items: center; gap: 6px 24px; }
      .hub-casa[data-modo="registro"] > .casa-registro h3, .hub-casa[data-modo="registro"] > .casa-registro p, .hub-casa[data-modo="registro"] > .casa-registro .casa-no { grid-column: 1; }
      .hub-casa[data-modo="registro"] > .casa-registro .casa-roles { grid-column: 2; grid-row: 1 / 4; min-width: 390px; }
    }
    html[data-ra-dentro] .app-header { display: none; } /* la página principal ya tiene el suyo */
    .hub-welcome-bar {
      display: flex;''', 1)
h.rep('''      <div class="hub-welcome-bar hidden" id="hub-welcome-bar">''', '''      <div class="hub-casa hidden" id="hub-casa">
        <div class="casa-registro">
          <h3>¿Quién eres?</h3>
          <p>Elige tu perfil para abrir la app de tu especialidad y tu expediente en una sola pantalla.</p>
          <div class="casa-roles">
            <a href="./apps/receta/#registro=general">Médico general</a>
            <a href="./apps/receta/#registro=residente">Residente</a>
            <a href="./apps/receta/#registro=estudiante">Estudiante</a>
          </div>
          <button type="button" class="casa-no" data-casa-no>Ahora no, solo quiero las apps</button>
        </div>
        <div class="casa-estrena">
          <h3>Estrena tu página principal</h3>
          <p>Tu expediente y la app de tu especialidad en una sola pantalla. Tus pacientes y tus recetas quedan igual.</p>
          <div class="casa-fila"><button type="button" class="casa-no" data-casa-no>Ahora no</button><a class="btn btn-secondary btn-sm" href="./apps/receta/#registro">Abrirla</a></div>
        </div>
        <div class="casa-volver"><div class="casa-fila"><b>Tu página principal</b><a class="btn btn-secondary btn-sm" id="btn-casa-volver" href="./apps/receta/">Volver</a></div></div>
      </div>
      <div class="hub-welcome-bar hidden" id="hub-welcome-bar">''', 1)
h.rep('''      function refreshWelcomeBar() {
        const bar = $("hub-welcome-bar");
        if (!bar) return;
''', '''      /* v0.42 · Tu página principal: a quien no tiene cuenta le pregunta quién es, a quien ya la tenía se la ofrece, y a quien salió al catálogo lo regresa */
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
        if (e.target.closest("[data-casa-no]")) { safeSetItem(K("hub_casa_skip"), "1"); refreshWelcomeBar(); }
        if (e.target.closest("#btn-casa-volver")) { try { sessionStorage.removeItem("ra_v1_hub_apps"); } catch {} }
      });
      function refreshWelcomeBar() {
        const casa = refreshCasa(), bar = $("hub-welcome-bar");
        if (!bar) return;
''', 1)
h.rep('''        bar.classList.toggle("hidden", !!nom || skip === "1");''', '''        bar.classList.toggle("hidden", !!nom || skip === "1" || !!casa || document.documentElement.dataset.raDentro === "1");''', 1)

# 3) Tarjeta del Recetario (v1.67 -> v1.68, conservando 222 plantillas en 15 esp.)
h.rep('''          version: "v1.67",
          status: "live",
          group: "spec",
          href: "./apps/receta/",''', '''          version: "v1.68",
          status: "live",
          group: "spec",
          href: "./apps/receta/",''', 1)
h.rep('desc: "Recetario médico offline con inicio de sesión', 'desc: "Tu página principal: expediente, recetas y la app de tu especialidad en una sola pantalla. Recetario médico offline con inicio de sesión', 1)
h.rep('"CIE-10 offline", "175 pruebas"]', '"CIE-10 offline", "183 pruebas"]', 1)
h.rep('keywords: ["recetario", "expediente",', 'keywords: ["recetario", "pagina principal", "registro", "expediente",', 1)
h.save()

w = Doc("sw.js")
w.rep('"resident-assist-hub-v%s"' % V0, '"resident-assist-hub-v%s"' % V1, 1)
w.save()

# 4) Documentación
c = Doc("CLAUDE.md")
c.rep("- **Hub v0.41 (raíz `main`):** `index.html` (interfaz «Guardia primero»:", "- **Hub v0.42 (raíz `main`):** `index.html` (entrada a tu **página principal** [v0.42, `docs/PLAN-PAGINA-PRINCIPAL.md`: con `ra_v1_principal = \"1\"` lleva a `apps/receta/`; si es la primera vez pregunta quién eres `#hub-casa`; `/?apps` deja el catálogo] + interfaz «Guardia primero»:", 1)
c.rep("| receta | Recetario | v1.67 | 175 | Propia offline-first (abre sin internet", "| receta | Recetario | v1.68 | 183 | Propia offline-first (**página principal simplificada** [v1.68, `principal.js` + `principal.css`, `docs/PLAN-PAGINA-PRINCIPAL.md`]: registro como médico general, residente o estudiante, acceso directo a tu especialidad «Abrir <App>» y guía «Primeros pasos», Expediente y la app de tu especialidad abiertas aquí mismo en marcos del mismo sitio, alta rápida sin muro de alergias, consulta compacta que se guarda sola, casos de práctica marcados en la ficha, y vista clásica con `ra_v1_principal = \"0\"` + abre sin internet", 1)
c.rep("  - `theme`, `hub_welcome_skip`", "  - `principal` (`1` página principal · `0` vista clásica · sin clave = todavía no elige), `perfil_rol` (`general` | `residente` | `estudiante`), `principal_esp` (id de la app elegida), `principal_guia` (`1` al cerrar «Primeros pasos») y `hub_casa_skip` (Recetario `v1.68` y Hub `v0.42`)\n  - `theme`, `hub_welcome_skip`", 1)
c.save()

r = Doc("README.md")
r.rep("# Resident Assist (`residentassist.app`) — v0.41", "# Resident Assist (`residentassist.app`) — v0.42", 1)
r.rep("├── index.html             Hub v0.41 («Guardia primero» móvil", "├── index.html             Hub v0.42 (entrada a tu página principal, `/?apps` para el catálogo, «Guardia primero» móvil", 1)
r.rep("    ├── receta/ Recetario v1.67     (175 pruebas · 222 plantillas en 15 esp., Consultorio Lite", "    ├── receta/ Recetario v1.68     (183 pruebas · 222 plantillas en 15 esp., página principal simplificada con registro por perfil y tu especialidad adentro [`docs/PLAN-PAGINA-PRINCIPAL.md`], Consultorio Lite", 1)
r.save()

a = Doc(".claude/rules/apps.md")
a.rep("- **receta:** al subir versión cambian también `V` y las huellas en `sw.js`, y los tres `?v=` de `index.html` (catálogo, plantillas y pruebas). Cualquier cambio en `catalogo.js`, `plantillas.js` o `selftest.js` obliga a subir versión: con la misma, el teléfono ya no los vuelve a pedir.",
      "- **receta:** al subir versión cambian también `V` y las huellas en `sw.js`, y los cinco `?v=` de `index.html` (catálogo, plantillas, pruebas, `principal.js` y `principal.css`). Cualquier cambio en esos archivos obliga a subir versión: con la misma, el teléfono ya no los vuelve a pedir.\n- **Página principal** (`docs/PLAN-PAGINA-PRINCIPAL.md`): el Recetario abre las 15 especialidades en marcos y toca sus botones (`[data-qact]`, `[data-calc]`…), sus pestañas (`.nav-btn[data-tab]`, `.tab-panel`) y su campo de nota. Si cambias uno de esos nombres, ajusta `ES` o `CAMPO_NOTA` en `apps/receta/principal.js`; lo vigila `pruebas/principal.test.cjs`. No pongas `frame-ancestors` ni código que impida abrir una app dentro de otra página del sitio.", 1)
a.save()

g = Doc(".claude/rules/hub.md")
g.rep("- `404.html` redirige a `/` (ruta absoluta; con `./` hace un ciclo).", "- El primer guion del `<head>` decide si te quedas en el Hub o vas a tu página principal (`ra_v1_principal`); `/?apps` siempre deja el catálogo y un `#enlace` se respeta. Lo vigila `pruebas/principal.test.cjs`.\n- `404.html` redirige a `/` (ruta absoluta; con `./` hace un ciclo).", 1)
g.save()

l = Doc("pruebas/LEEME.md")
l.rep("- `ritmo-motor.test.cjs`, `ritmo-sw.test.cjs` y", "- `principal.test.cjs` y `e2e_principal.cjs` (25 dic 2026): la página principal. El primero corre sin navegador y vigila que las 90 herramientas sigan teniendo su botón en cada app; el segundo recorre registro, consulta, guía para nuevos, cambio de especialidad, regresos, candado, «atrás», sin internet, respaldo y la entrada desde el Hub (cerca de 1 min; `TODAS=1` abre las 90, `FOTOS=<carpeta>` guarda capturas). Las demás pruebas ven la vista clásica: `_pw.cjs` la deja puesta, salvo con `launch({ principal: true })`.\n- `ritmo-motor.test.cjs`, `ritmo-sw.test.cjs` y", 1)
l.txt = l.txt.replace("Los 12 pendientes del Recetario", "Los 12 pendientes del Recetario (corregidos en la v1.68)", 1)
l.save()

t = Doc("docs/Resident-Assist-plan.md")
t.rep("- **Campaña 2027 · páginas `/las5/`, `/sin-senal/` y `/r1/`", """- **Tu página principal simplificada · Recetario v1.68 y Hub v0.42 (25 dic 2026, pedidos del médico: «va a tener una página principal, usando el Recetario… que te identifiques… dejando que cambie cuando quiera, de una manera fluida y sin trabas»; «AUN FALTA IMPLEMENTAR LA PAGINA PRINCIPAL QUE TE DERIVE A LA APLICACION DE TU ESPECIALIDAD… HAY QUE SIMPLIFICARLA, SIN DAÑAR LA FUNCIONALIDAD NI LA CALIDAD»):** registro en tres pasos como médico general, residente o estudiante (sin correo; cédula opcional; PIN en el teléfono y botón «Copiar código» en el código de recuperación), y una página principal con acceso directo a tu especialidad («Abrir <App>» justo debajo de la acción principal), guía breve «Primeros pasos» que se cierra en un toque o al registrar el primer paciente (y siempre disponible en «Más → Cómo funciona esta página»), alta rápida de paciente sin muro de alergias (4 frecuentes arriba y las otras 14 en un desplegable, con las mismas alertas RIS), consulta compacta con bloque unido de tu especialidad y botón claro «‹ Consulta» / «‹ Inicio» adentro de cada app. Cambiar de especialidad conserva al paciente y la nota; lo que mandas a «nota» en la app llega a la consulta; lo que escribes se guarda solo, cifrado, y se retoma si se bloquea. El estudiante trabaja con casos ficticios marcados en la ficha y no puede recetar. A las cuentas de antes se les ofrece una vez y la vista clásica sigue disponible. El Hub destaca la entrada «¿Quién eres?» la primera vez y después te lleva a tu página; las calculadoras se usan sin PIN desde «Usar las apps sin entrar». En iPhone avisa antes de registrarse que Safari y el ícono de inicio guardan por separado, y la cuenta se recupera con el respaldo. También se agregan `/r1/` (ya enlazado al registro de residente) y `/sin-senal/` a `sitemap.xml`, y los 12 controles del Recetario sin nombre para lector de pantalla ya lo tienen. Ninguna especialidad cambió, ni las 222 plantillas, dosis, alertas o documentos. Diseño y claves: `docs/PLAN-PAGINA-PRINCIPAL.md`. Sigue: quitar los precios de `/inicio/`, `/acceso/` y el Hub (la app será gratuita, con patrocinadores directos cuando el aviso de privacidad lo permita).
- **Campaña 2027 · páginas `/las5/`, `/sin-senal/` y `/r1/`""", 1)
t.save()

# 5) Las pruebas leen la versión del Hub y la del Recetario
for f in sorted(os.listdir(os.path.join(ROOT, "pruebas"))):
    if not f.endswith(".cjs"): continue
    t = Doc("pruebas/" + f); antes = t.txt
    t.txt = (t.txt
             .replace("v" + V0, "v" + V1)
             .replace("v0\\\\.41", "v0\\\\.42")
             .replace("v0\\.41", "v0\\.42")
             .replace("receta-assist-v1.67", "receta-assist-v1.68")
             .replace("Recetario v1.67:", "Recetario v1.68:")
             .replace("Recetario v1.67 sin red:", "Recetario v1.68 sin red:")
             .replace("175/175 pruebas", "183/183 pruebas")
             .replace("175\\/175 pruebas", "183\\/183 pruebas"))
    if t.txt != antes: t.save()
