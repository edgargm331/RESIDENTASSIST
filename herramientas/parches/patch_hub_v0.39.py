# -*- coding: utf-8 -*-
"""Hub v0.39 · Sin internet se ven los íconos de todas las apps.

El service worker del Hub deja fuera todo `/apps/` (cada app guarda lo suyo), así que sin señal la lista de apps salía con las
imágenes rotas. Ahora guarda solo esos 20 íconos (~1 KB cada uno). De paso, en la misma parte:
- Con el Hub guardado, `residentassist.app/index.html` no abría (Cloudflare lo redirige y el navegador rechaza una página redirigida
  que venga de la caché): ahora se sigue la redirección y, sin red, se cae en "./".
- Una página redirigida ya no se guarda.
Sin claves nuevas ni cambios de pantalla. Guardia: pruebas/sw-sin-internet.test.cjs y pruebas/e2e_sin_internet.cjs.

Uso:  python herramientas/parches/patch_hub_v0.39.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

w = Doc("sw.js")
w.rep('const CACHE_NAME = "resident-assist-hub-v0.38";\nconst CORE_ASSETS = ["./", "./index.html"];\nconst OPTIONAL_ASSETS = ["./manifest.json",',
      '''const CACHE_NAME = "resident-assist-hub-v0.39";
// La página obligatoria es "./": Cloudflare redirige "./index.html" y una página redirigida no abre desde la caché.
const CORE_ASSETS = ["./"];
// Los íconos que pinta el Hub (los de /apps/ no se guardaban y sin internet salían rotos)
const ICONOS = ["anest", "cx", "derma", "enarm", "geri", "gyo", "mg", "mi", "mir", "oftalmo", "orl", "pedi", "psiq", "radio", "receta", "ritmo", "study", "uci", "urg", "usmle"].map((id) => "./apps/" + id + "/icon.svg");
const OPTIONAL_ASSETS = [...ICONOS, "./index.html", "./manifest.json",''', 1)
w.rep('''  // Cada especialidad bajo /apps/<slug>/ gestiona su propio Service Worker y caché
  if (url.pathname.includes("/apps/")) return false;
''', '''  // Cada especialidad bajo /apps/<slug>/ gestiona su propio Service Worker y caché; el Hub solo guarda el ícono que pinta
  if (url.pathname.includes("/apps/")) return request.mode !== "navigate" && /\\/apps\\/[a-z]+\\/icon\\.svg$/.test(url.pathname);
''', 1)
w.rep('          if (r && r.ok && r.type === "basic") await cache.put(a, r);\n', '          if (r && r.ok && r.type === "basic" && !r.redirected) await cache.put(a, r);\n', 1)
w.rep('''          const net = await fetchWithTimeout(req, 2500);
''', '''          const net = await fetchWithTimeout(req, 2500);
          if (net && net.type === "opaqueredirect") return net; // …/index.html → el navegador sigue a la carpeta
''', 1)
w.rep('(await cache.match("./index.html")) || new Response("Resident Assist sin conexión."', '(await cache.match("./")) || new Response("Resident Assist sin conexión."', 1)
w.save()

h = Doc("index.html")
h.rep('<span class="ver-pill">v0.38</span>', '<span class="ver-pill">v0.39</span>', 1)
h.rep('color:var(--gold-text)">v0.38</span></div>', 'color:var(--gold-text)">v0.39</span></div>', 1)
h.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("ok('Hub v0.38 con 21 activas', info.live === '21' && /v0\\.38/.test(info.ver)", "ok('Hub v0.39 con 21 activas', info.live === '21' && /v0\\.39/.test(info.ver)", 1)
e.rep("resident-assist-hub-v0.38", "resident-assist-hub-v0.39", 2)
e.rep("ok('Hub: la caché v0.38 contiene ", "ok('Hub: la caché v0.39 contiene ", 1)
e.save()

g = Doc("pruebas/e2e_hub_v029.cjs")
g.rep("ok('Hub v0.38 en 390 px arranca", "ok('Hub v0.39 en 390 px arranca", 1)
g.rep("boot.ver === 'v0.38'", "boot.ver === 'v0.39'", 1)
g.save()

p = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
p.rep("v0.38", "v0.39", p.txt.count("v0.38"))
p.save()

r = Doc("README.md")
r.rep("# Resident Assist (`residentassist.app`) — v0.38", "# Resident Assist (`residentassist.app`) — v0.39", 1)
r.rep("Hub v0.38 («Guardia primero»", "Hub v0.39 («Guardia primero»", 1)
r.save()

c = Doc("CLAUDE.md")
c.rep("- **Hub v0.38 (raíz `main`):**", "- **Hub v0.39 (raíz `main`):**", 1)
c.rep("[`aria-label`: `#global-search` v0.37; CIE-10, CIE-9-MC, CNIS y evidencia v0.38]", "[`aria-label`: `#global-search` v0.37; CIE-10, CIE-9-MC, CNIS y evidencia v0.38] + los íconos de las apps se ven sin internet [`ICONOS` en `sw.js`, v0.39]", 1)
c.save()
