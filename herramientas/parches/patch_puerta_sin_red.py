# -*- coding: utf-8 -*-
"""Puerta de cuenta en las 20 apps: sin internet, nadie se queda fuera de sus pacientes (26 dic 2026, Hub v0.48).

La puerta (patch_puerta_cuenta.py) manda a /acceso/ a quien no tiene cuenta. Sin internet esa página no abre y tampoco se puede crear la cuenta:
un médico con pacientes guardados en TyO o MG veía la pantalla de error del navegador en plena guardia. Se reprodujo en las dos apps.
Ahora, sin cuenta: si no hay internet, o la página de acceso no contesta en 4 segundos, la app abre; con internet, sigue mandando a crear la cuenta.

Sin cambio de versión: es el guion de la puerta, que se puso igual en las 20 apps sin subirles la versión. Lo vigila pruebas/principal.test.cjs.

Uso:  python herramientas/parches/patch_puerta_sin_red.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA = '''    /* Puerta de cuenta (Hub v0.46 / Recetario v1.72): exige cuenta o sesión activa en este equipo */
    (function () {
      try {
        if (window.parent !== window && window.parent.RAPrincipal && window.parent.RAPrincipal.activa && window.parent.RAPrincipal.activa()) return;
        if (localStorage.getItem("ra_v1_receta_boveda") || localStorage.getItem("ra_v1_cuenta_activa")) return;
        document.documentElement.style.visibility = "hidden";
        location.replace("../../acceso/?next=" + encodeURIComponent(location.pathname + location.search + location.hash));
      } catch (_) {}
    })();
'''
NUEVA = '''    /* Puerta de cuenta (Hub v0.46 / Recetario v1.72): exige cuenta o sesión activa en este equipo.
       Hub v0.48 · Sin internet no se puede crear la cuenta: quien ya tenía la app en su equipo no se queda fuera de sus pacientes */
    (function () {
      try {
        if (window.parent !== window && window.parent.RAPrincipal && window.parent.RAPrincipal.activa && window.parent.RAPrincipal.activa()) return;
        if (localStorage.getItem("ra_v1_receta_boveda") || localStorage.getItem("ra_v1_cuenta_activa")) return;
        if (navigator.onLine === false) return;
        var d = document.documentElement, ya = false, t, abre = function () { if (ya) return; ya = true; clearTimeout(t); d.style.visibility = ""; };
        d.style.visibility = "hidden";
        t = setTimeout(abre, 4000);
        fetch("../../acceso/", { method: "HEAD", cache: "no-store" }).then(function (r) {
          if (ya) return;
          if (!r.ok) { abre(); return; }
          ya = true; clearTimeout(t);
          location.replace("../../acceso/?next=" + encodeURIComponent(location.pathname + location.search + location.hash));
        }, abre);
      } catch (_) { document.documentElement.style.visibility = ""; }
    })();
'''
apps = sorted(x for x in os.listdir(os.path.join(ROOT, "apps")) if x != "receta" and os.path.isfile(os.path.join(ROOT, "apps", x, "index.html")))
assert len(apps) == 20, apps
for app in apps:
    d = Doc("apps/%s/index.html" % app); d.rep(VIEJA, NUEVA, 1); d.save()
