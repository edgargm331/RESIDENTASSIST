# -*- coding: utf-8 -*-
"""Hub v0.43 · La primera visita es una sola pregunta (25 dic 2026).

Pedido del médico: «aún falta implementar la página principal que te derive a la aplicación de tu especialidad… es difícil para nuevos
usuarios, hay que simplificarla, sin dañar la funcionalidad ni la calidad».
- Quien entra a residentassist.app sin haber usado ninguna app ve solo «¿Quién eres?», con sus tres opciones explicadas. De ahí sigue a su
  especialidad. El catálogo completo no se quitó: queda más abajo y en «Ahora no, solo quiero las apps».
- Quien ya usó cualquier app (hay algo suyo guardado), o llega con un enlace a una sección o con ?apps, ve el Hub de siempre.
No escribe nada en el teléfono al abrir. También sube la tarjeta del Recetario a v1.69 y las versiones de las pruebas y la documentación.

Uso:  python herramientas/parches/patch_hub_v0.43.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

h = Doc("index.html")
h.rep('<span class="ver-pill">v0.42</span>', '<span class="ver-pill">v0.43</span>', 1)
h.rep('<span class="foot-ver">v0.42</span>', '<span class="foot-ver">v0.43</span>', 1)
h.rep('''        if (localStorage.getItem("ra_v1_principal") === "1" && sessionStorage''', '''        /* v0.43 · Alguien nuevo (ninguna app ha guardado nada en este teléfono): primero una sola pregunta y el catálogo más abajo */
        if (!location.hash && sessionStorage.getItem("ra_v1_hub_apps") !== "1" && /^(\\?de=[\\w-]*)?$/.test(q)) {
          var nuevo = true;
          for (var i = 0; nuevo && i < localStorage.length; i++) if (/^(ra_v1_(?!theme$)|anest_(?!theme$)|tyo_(?!theme_v2$|dark$))/.test(localStorage.key(i))) nuevo = false;
          if (nuevo) d.dataset.nuevo = "1";
        }
        if (localStorage.getItem("ra_v1_principal") === "1" && sessionStorage''', 1)
h.rep('''    .casa-fila { display: flex; align-items: center;''', '''    /* v0.43 · Primera visita: la pregunta llena la pantalla; cada opción dice qué te da */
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
    .casa-fila { display: flex; align-items: center;''', 1)
h.rep('''        <div class="casa-registro">
          <h3>¿Quién eres?</h3>''', '''        <div class="casa-registro">
          <p class="casa-que">Escalas, notas y recetas para tu guardia y tu consultorio. Funciona sin internet.</p>
          <h3>¿Quién eres?</h3>''', 1)
h.rep('#registro=general">Médico general</a>', '#registro=general">Médico general<small>Consulta, expediente y recetas</small></a>', 1)
h.rep('#registro=residente">Residente</a>', '#registro=residente">Residente<small>Tu especialidad, tus pacientes y tus guardias</small></a>', 1)
h.rep('#registro=estudiante">Estudiante</a>', '#registro=estudiante">Estudiante<small>ENARM, clases y casos de práctica</small></a>', 1)
h.rep('''        if (e.target.closest("[data-casa-no]")) { safeSetItem''', '''        if (e.target.closest("[data-casa-no]")) { delete document.documentElement.dataset.nuevo; window.scrollTo(0, 0); safeSetItem''', 1)
i = h.txt.index('appName: "Recetario",'); j = h.txt.index('\n        {\n          id:', i); b = h.txt[i:j]
nb = b.replace('version: "v1.68"', 'version: "v1.69"', 1).replace('"183 pruebas"', '"187 pruebas"', 1)
assert nb.count("v1.69") == 1 and "187 pruebas" in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

w = Doc("sw.js"); w.rep('"resident-assist-hub-v0.42"', '"resident-assist-hub-v0.43"', 1); w.save()

def sube(rel, pares):
    d = Doc(rel)
    for a, b, n in pares: d.rep(a, b, n)
    d.save()

sube("pruebas/e2e_hub_v029.cjs", [("// Hub v0.42: primero", "// Hub v0.43: primero", 1), ("'Hub v0.42 en 390 px", "'Hub v0.43 en 390 px", 1), ("boot.ver === 'v0.42'", "boot.ver === 'v0.43'", 1), ("'Hub v0.42: primero pregunta", "'Hub v0.43: primero pregunta", 1)])
sube("pruebas/e2e_inicio_acceso_planes.cjs", [("Hub v0.42", "Hub v0.43", 3), ("y / v0.42 sin", "y / v0.43 sin", 1)])
sube("pruebas/e2e_ra.cjs", [("'Hub v0.42 con 21", "'Hub v0.43 con 21", 1), ("/v0\\.42/", "/v0\\.43/", 1), ("resident-assist-hub-v0.42", "resident-assist-hub-v0.43", 2), ("la caché v0.42", "la caché v0.43", 1), ("Recetario v1.68", "Recetario v1.69", 2), ("receta-assist-v1.68", "receta-assist-v1.69", 1)])
sube("pruebas/_pw.cjs", [("const CLASICA = () => { try { if (", "/* Y en la portada, el Hub completo: la primera visita (una sola pregunta) la recorre e2e_principal.cjs */\nconst CLASICA = () => { try { if (/^\\/(index\\.html)?$/.test(location.pathname)) sessionStorage.setItem('ra_v1_hub_apps', '1'); if (", 1)])
