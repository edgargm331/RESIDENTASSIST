# -*- coding: utf-8 -*-
"""Puerta de cuenta obligatoria en las 20 apps (/apps/<id>/ excepto receta, que es la pantalla de cuenta)."""
import io
import os
import re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
APPS = sorted(
    d for d in os.listdir(os.path.join(RAIZ, "apps"))
    if d != "receta" and os.path.isfile(os.path.join(RAIZ, "apps", d, "index.html"))
)
assert len(APPS) == 20, f"Esperadas 20 apps, encontradas {len(APPS)}: {APPS}"

MARKER = "/* Puerta de cuenta (Hub v0.46 / Recetario v1.72)"
GUARD = """  <script>
    /* Puerta de cuenta (Hub v0.46 / Recetario v1.72): exige cuenta o sesión activa en este equipo */
    (function () {
      try {
        if (window.parent !== window && window.parent.RAPrincipal && window.parent.RAPrincipal.activa && window.parent.RAPrincipal.activa()) return;
        if (localStorage.getItem("ra_v1_receta_boveda") || localStorage.getItem("ra_v1_cuenta_activa")) return;
        document.documentElement.style.visibility = "hidden";
        location.replace("../../acceso/?next=" + encodeURIComponent(location.pathname + location.search + location.hash));
      } catch (_) {}
    })();
  </script>"""

VP_RE = re.compile(r'(<meta\s+name="viewport"[^>]*>\r?\n)')

patched = 0
for app in APPS:
    p = os.path.join(RAIZ, "apps", app, "index.html")
    t = io.open(p, encoding="utf-8").read()
    if MARKER in t:
        print("skip (ya aplicada)", app)
        continue
    m = VP_RE.search(t)
    assert m, f"No se encontró meta viewport en apps/{app}/index.html"
    nl = "\r\n" if "\r\n" in m.group(1) else "\n"
    block = GUARD.replace("\n", nl) + nl
    t2 = t[:m.end()] + block + t[m.end():]
    io.open(p, "w", encoding="utf-8", newline="").write(t2)
    patched += 1
    print("ok apps/" + app + "/index.html")

print(f"Total aplicadas: {patched}/20")
