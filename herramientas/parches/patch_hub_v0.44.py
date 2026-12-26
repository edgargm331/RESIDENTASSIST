# -*- coding: utf-8 -*-
"""Hub v0.44 · «¿Quién eres?» sale en cuanto abre la página (25 dic 2026).

Medido en el sitio publicado, con 1.6 Mbps y un teléfono modesto: la pregunta tardaba 12.5 s en salir. Esperaba a los 14 archivos del final, que
además bajaban de uno en uno (con la política de seguridad escrita en la página, Chrome no adelanta descargas), y mientras tanto quien entraba por
primera vez veía la portada completa, que todavía no respondía.
- La pregunta sale con el primer pintado y sus tres opciones son enlaces: funcionan sin esperar a nada.
- «Ahora no, solo quiero las apps» también es un enlace (?apps). Ya cargada la página, hace lo de siempre: lo recuerda y no recarga.
- Los 14 archivos bajan a la vez y sin quitarle prioridad a lo que se ve.
Sube también la tarjeta del Recetario a v1.70 y las versiones de pruebas y documentación. Sin claves nuevas.

Uso:  python herramientas/parches/patch_hub_v0.44.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

h = Doc("index.html")
h.rep('<span class="ver-pill">v0.43</span>', '<span class="ver-pill">v0.44</span>', 1)
h.rep('<span class="foot-ver">v0.43</span>', '<span class="foot-ver">v0.44</span>', 1)
ARCHIVOS = ["sheet", "plans", "ritmo", "metrics", "e2ee", "vault-idb", "cloud", "sync", "clinic", "dgis", "fhir-r4", "nom151", "rag-search", "rag-calc"]
for x in ARCHIVOS: assert h.txt.count('  <script src="./core/ra-%s-1.0.js"></script>\n' % x) == 1, x
tema = '  <meta name="theme-color" content="#0b0b0c" id="meta-theme-color" />\n'
h.rep(tema, "  <!-- v0.44 · Los archivos de abajo, a la vez: con la política de seguridad escrita en la página, Chrome no adelanta descargas y bajaban de uno en uno -->\n"
      + "".join('  <link rel="preload" as="script" fetchpriority="low" href="./core/ra-%s-1.0.js" />\n' % x for x in ARCHIVOS) + tema, 1)
h.rep('''          <button type="button" class="casa-no" data-casa-no>Ahora no, solo quiero las apps</button>''', '''          <a class="casa-no" href="./?apps" data-casa-no>Ahora no, solo quiero las apps</a>''', 1)
h.rep(''' href="./apps/receta/">Volver</a></div></div>
      </div>
''', ''' href="./apps/receta/">Volver</a></div></div>
      </div>
      <script>/* v0.44 · Alguien nuevo: la pregunta sale con el primer pintado, sin esperar a los archivos del final */
        if (document.documentElement.dataset.nuevo) (function (c) { c.dataset.modo = "registro"; c.classList.remove("hidden"); })(document.getElementById("hub-casa"));</script>
''', 1)
h.rep("    .casa-no { justify-self: start; min-height: 36px;", "    .casa-no { display: inline-flex; align-items: center; justify-self: start; min-height: 36px;", 1)
h.rep('''        if (e.target.closest("[data-casa-no]")) { delete''', '''        if (e.target.closest("[data-casa-no]")) { e.preventDefault(); delete''', 1)
i = h.txt.index('appName: "Recetario",'); j = h.txt.index('\n        {\n          id:', i); b = h.txt[i:j]
nb = b.replace('version: "v1.69"', 'version: "v1.70"', 1).replace('"187 pruebas"', '"188 pruebas"', 1)
assert nb.count("v1.70") == 1 and "188 pruebas" in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

w = Doc("sw.js"); w.rep('"resident-assist-hub-v0.43"', '"resident-assist-hub-v0.44"', 1); w.save()


def sube(rel, pares):
    d = Doc(rel)
    for a, b, n in pares: d.rep(a, b, n)
    d.save()


sube("pruebas/e2e_hub_v029.cjs", [("// Hub v0.43: primero", "// Hub v0.44: primero", 1), ("'Hub v0.43 en 390 px", "'Hub v0.44 en 390 px", 1), ("boot.ver === 'v0.43'", "boot.ver === 'v0.44'", 1), ("'Hub v0.43: primero pregunta", "'Hub v0.44: primero pregunta", 1)])
sube("pruebas/e2e_inicio_acceso_planes.cjs", [("Hub v0.43", "Hub v0.44", 3), ("y / v0.43 sin", "y / v0.44 sin", 1)])
sube("pruebas/e2e_ra.cjs", [("'Hub v0.43 con 21", "'Hub v0.44 con 21", 1), ("/v0\\.43/", "/v0\\.44/", 1), ("resident-assist-hub-v0.43", "resident-assist-hub-v0.44", 2), ("la caché v0.43", "la caché v0.44", 1), ("Recetario v1.69", "Recetario v1.70", 2),
     ("187/187 pruebas (Consultorio", "188/188 pruebas (Consultorio", 1), ("/187\\/187 pruebas aprobadas/", "/188\\/188 pruebas aprobadas/", 1)])
d = Doc("pruebas/e2e_ra.cjs"); n = d.txt.count("receta-assist-v1.69"); assert n >= 1; d.txt = d.txt.replace("receta-assist-v1.69", "receta-assist-v1.70"); d.save()
sube("pruebas/e2e_principal.cjs", [("(v1.69; docs/PLAN", "(v1.70; docs/PLAN", 1)])
sube("README.md", [("(`residentassist.app`) — v0.43", "(`residentassist.app`) — v0.44", 1), ("Hub v0.43 (la primera visita es una sola pregunta,", "Hub v0.44 (la primera visita es una sola pregunta y sale al instante,", 1), ("receta/ Recetario v1.69     (187 pruebas", "receta/ Recetario v1.70     (188 pruebas", 1)])
sube("CLAUDE.md", [("- **Hub v0.43 (raíz `main`):** `index.html` (primera visita = una sola pregunta «¿Quién eres?» [v0.43, `html[data-nuevo]`: solo si ninguna app ha guardado nada; el catálogo queda abajo]",
                    "- **Hub v0.44 (raíz `main`):** `index.html` (primera visita = una sola pregunta «¿Quién eres?» [v0.43, `html[data-nuevo]`: solo si ninguna app ha guardado nada; el catálogo queda abajo; v0.44: sale con el primer pintado, sin esperar a los archivos del final]", 1),
                   ("| receta | Recetario | v1.69 | 187 | Propia offline-first (", "| receta | Recetario | v1.70 | 188 | Propia offline-first (**abre sin rodeos con red lenta** [v1.70: sus 10 archivos bajan a la vez con `preload` y avisa «Abriendo tu página…» en vez de enseñar la vista anterior] + ", 1)])
sube("docs/PLAN-PAGINA-PRINCIPAL.md", [("# Página principal (Recetario v1.69 + Hub v0.43)", "# Página principal (Recetario v1.70 + Hub v0.44)", 1)])
