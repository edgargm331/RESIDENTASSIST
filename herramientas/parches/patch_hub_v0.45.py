# -*- coding: utf-8 -*-
"""Hub v0.45 · Portada refinada en computadora (va junto con Recetario v1.71; docs/PLAN-PAGINA-PRINCIPAL.md).

- Primera visita en computadora (html[data-nuevo], ≥ 960 px): composición editorial a 2 columnas centrada (título y resumen a la izquierda; las 3 tarjetas de perfil con profundidad y hover suave a la derecha), manteniendo el menú y el catálogo de siempre debajo.
- Sube la tarjeta del Recetario a v1.71 (189 pruebas) y sincroniza pruebas y documentación. Sin claves nuevas.

Uso:  python herramientas/parches/patch_hub_v0.45.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

h = Doc("index.html")
h.rep('<span class="ver-pill">v0.44</span>', '<span class="ver-pill">v0.45</span>', 1)
h.rep('<span class="foot-ver">v0.44</span>', '<span class="foot-ver">v0.45</span>', 1)
h.rep('''    @media (min-width: 860px) {
      .hub-casa { padding: 18px 22px; }
      .hub-casa[data-modo="registro"] > .casa-registro { grid-template-columns: minmax(0, 1fr) auto; align-items: center; gap: 6px 24px; }
      .hub-casa[data-modo="registro"] > .casa-registro h3, .hub-casa[data-modo="registro"] > .casa-registro p, .hub-casa[data-modo="registro"] > .casa-registro .casa-no { grid-column: 1; }
      .hub-casa[data-modo="registro"] > .casa-registro .casa-roles { grid-column: 2; grid-row: 1 / 4; min-width: 390px; }
    }''', '''    @media (min-width: 860px) {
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
    }''', 1)
i = h.txt.index('appName: "Recetario",'); j = h.txt.index('\n        {\n          id:', i); b = h.txt[i:j]
nb = b.replace('version: "v1.70"', 'version: "v1.71"', 1).replace('"188 pruebas"', '"189 pruebas"', 1)
assert nb.count("v1.71") == 1 and "189 pruebas" in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

w = Doc("sw.js"); w.rep('"resident-assist-hub-v0.44"', '"resident-assist-hub-v0.45"', 1); w.save()


def sube(rel, pares):
    d = Doc(rel)
    for a, b, n in pares: d.rep(a, b, n)
    d.save()


sube("pruebas/e2e_hub_v029.cjs", [("// Hub v0.44: primero", "// Hub v0.45: primero", 1), ("'Hub v0.44 en 390 px", "'Hub v0.45 en 390 px", 1), ("boot.ver === 'v0.44'", "boot.ver === 'v0.45'", 1), ("'Hub v0.44: primero pregunta", "'Hub v0.45: primero pregunta", 1)])
sube("pruebas/e2e_inicio_acceso_planes.cjs", [("Hub v0.44", "Hub v0.45", 3), ("y / v0.44 sin", "y / v0.45 sin", 1)])
sube("pruebas/e2e_ra.cjs", [("'Hub v0.44 con 21", "'Hub v0.45 con 21", 1), ("/v0\\.44/", "/v0\\.45/", 1), ("resident-assist-hub-v0.44", "resident-assist-hub-v0.45", 2), ("la caché v0.44", "la caché v0.45", 1), ("Recetario v1.70", "Recetario v1.71", 2),
     ("188/188 pruebas (Consultorio", "189/189 pruebas (Consultorio", 1), ("/188\\/188 pruebas aprobadas/", "/189\\/189 pruebas aprobadas/", 1)])
d = Doc("pruebas/e2e_ra.cjs"); n = d.txt.count("receta-assist-v1.70"); assert n >= 1; d.txt = d.txt.replace("receta-assist-v1.70", "receta-assist-v1.71"); d.save()
sube("pruebas/e2e_principal.cjs", [("(v1.70; docs/PLAN", "(v1.71; docs/PLAN", 1)])
sube("README.md", [("(`residentassist.app`) — v0.44", "(`residentassist.app`) — v0.45", 1), ("Hub v0.44 (la primera visita es una sola pregunta y sale al instante,", "Hub v0.45 (la primera visita es una sola pregunta a 2 columnas en computadora y sale al instante,", 1), ("receta/ Recetario v1.70     (188 pruebas", "receta/ Recetario v1.71     (189 pruebas", 1)])
sube("CLAUDE.md", [("- **Hub v0.44 (raíz `main`):** `index.html` (primera visita = una sola pregunta «¿Quién eres?» [v0.43, `html[data-nuevo]`: solo si ninguna app ha guardado nada; el catálogo queda abajo; v0.44: sale con el primer pintado, sin esperar a los archivos del final]",
                    "- **Hub v0.45 (raíz `main`):** `index.html` (primera visita = una sola pregunta «¿Quién eres?» [v0.43, `html[data-nuevo]`: solo si ninguna app ha guardado nada; el catálogo queda abajo; v0.44: sale con el primer pintado, sin esperar a los archivos del final; v0.45: composición editorial a 2 columnas en computadora]", 1),
                   ("| receta | Recetario | v1.70 | 188 | Propia offline-first (", "| receta | Recetario | v1.71 | 189 | Propia offline-first (**escritorio refinado** [v1.71: barra lateral con R de Esculapio real, Inicio/Consulta/Estudio/Más a 2 columnas en computadora y registro en tarjeta centrada] + ", 1)])
sube("docs/PLAN-PAGINA-PRINCIPAL.md", [("# Página principal (Recetario v1.70 + Hub v0.44)", "# Página principal (Recetario v1.71 + Hub v0.45)", 1)])
sube("docs/Resident-Assist-plan.md", [("- **Más rápida con red lenta · Hub v0.44 y Recetario v1.70",
      "- **Recetario v1.71 y Hub v0.45 · versión de escritorio refinada (25 dic 2026, pedido del médico: «refina también la versión de escritorio»):** sin tocar el diseño móvil de 390 px, la experiencia en computadora (`≥ 960 px` y `≥ 1120 px`) pasa de columna estrecha a un espacio de trabajo real a dos columnas en oscuro y claro: barra lateral con símbolo R de Esculapio y pie discreto, Inicio con saludo + buscador arriba y tus pacientes a la izquierda junto al panel unido de las 6 herramientas a la derecha, Consulta dividida (nota amplia, CIE-10 y plan a la izquierda; tarjeta de tu especialidad fija a la derecha), Estudio y Más a dos columnas equilibradas, registro en tarjeta centrada, y primera visita del Hub (`html[data-nuevo]`) a dos columnas editoriales. Sin cambios clínicos, de datos ni de claves. Parches `patch_receta_v1.71.py` y `patch_hub_v0.45.py`; +1 prueba (189) y recorrido de escritorio en `e2e_principal.cjs`.\n- **Más rápida con red lenta · Hub v0.44 y Recetario v1.70", 1)])
