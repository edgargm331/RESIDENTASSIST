# -*- coding: utf-8 -*-
"""Autodiagnóstico en archivo aparte (apps/<id>/selftest.js), común a todas las apps.

  1. Corre herramientas/separar_pruebas.cjs: saca el arreglo de pruebas de index.html a selftest.js
     (se carga solo al pulsar «Ejecutar pruebas») y deja en index.html el puente raPruebasAmbito().
  2. Agrega ./selftest.js a OPTIONAL_ASSETS del sw.js para que el autodiagnóstico funcione sin conexión.

Las pruebas no se reescriben. Después de esto, _inicio_minimal.run() agrega las pruebas nuevas en selftest.js.
"""
import os
import subprocess
import sys

from _inicio_minimal import Doc, ROOT, want

TEST_SEP = '''}],
          ["v%(new)s Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y el arreglo de pruebas ya no vive en index.html", () => {
            const enLinea = [...document.scripts].some((s) => !s.src && s.textContent.indexOf("const tests = [") >= 0);
            return !!window.RA_SELFTEST && typeof window.RA_SELFTEST["@ID@"] === "function" && !enLinea;
          }]
        ];
        let ok = 0; const fails = [];'''


def test_sep(app_id):
    return TEST_SEP.replace("@ID@", app_id)


def separar(app_id, funcion=None, sw_core=False):
    rel = "apps/%s/index.html" % app_id
    if want(rel):
        env = dict(os.environ)
        env.setdefault("NODE_PATH", os.path.join(os.path.expanduser("~"), ".ra-tools", "node_modules"))
        env["RA_ROOT"] = ROOT
        args = ["node", os.path.join(ROOT, "herramientas", "separar_pruebas.cjs"), app_id] + (["--funcion", funcion] if funcion else [])
        r = subprocess.run(args, env=env)
        if r.returncode:
            sys.exit("separar_pruebas.cjs falló para " + app_id)
    rel = "apps/%s/sw.js" % app_id
    if want(rel):
        d = Doc(rel)
        if sw_core:  # ENARM/USMLE/MIR/Study: precaché atómico (CORE_ASSETS)
            d.rep('  "./index.html",\n', '  "./index.html",\n  "./selftest.js",\n')
        else:
            d.rep("const OPTIONAL_ASSETS = [", 'const OPTIONAL_ASSETS = ["./selftest.js", ')
        d.save()


# ------------------------------------------------------------------ apps de examen (ENARM, USMLE, MIR, Study)
TEST_EXAMEN = '''        await t("%(num)s. v%(new)s Autodiagnóstico en archivo aparte: selftest.js se carga solo al pulsar «Ejecutar pruebas» y las pruebas ya no viven en index.html", () =>
          !!window.RA_SELFTEST && typeof window.RA_SELFTEST["%(id)s"] === "function" &&
          !Array.from(document.scripts).some((s) => !s.src && s.textContent.indexOf('await t("01. Configuración: prefijo ra_v1_%(id)s_') >= 0));
'''


def examen(app_id, app_name, old, new, n, ancla, num, renum, pills, hub_tags, e2e_pairs):
    """Versión «autodiagnóstico aparte» de una app de examen (n pruebas → n+1).
    La prueba nueva (número `num`) va antes de `ancla` (la prueba final del contador); `renum` = (viejo, nuevo) de su etiqueta."""
    rel = "apps/%s/index.html" % app_id
    if want(rel):
        d = Doc(rel)
        for a, b, k in pills:
            d.rep(a, b, k)
        d.rep('version: "%s", cacheName: "%s-v%s"' % (old, app_id, old), 'version: "%s", cacheName: "%s-v%s"' % (new, app_id, new))
        d.rep('tests: %d,' % n, 'tests: %d,' % (n + 1))
        d.rep("Autodiagnóstico (%d pruebas)" % n, "Autodiagnóstico (%d pruebas)" % (n + 1))
        d.rep("Ejecutar pruebas (%d)</button>" % n, "Ejecutar pruebas (%d)</button>" % (n + 1))
        nuevo = TEST_EXAMEN % {"num": num, "new": new, "id": app_id}
        d.rep(ancla, nuevo + (ancla.replace(renum[0], renum[1]) if renum else ancla))
        d.save()
    rel = "apps/%s/sw.js" % app_id
    if want(rel):
        d = Doc(rel)
        d.rep('const CACHE_NAME = "%s-v%s";' % (app_id, old), 'const CACHE_NAME = "%s-v%s";' % (app_id, new))
        d.save()
    if want("index.html"):
        d = Doc("index.html")
        d.rep('''          appName: "%s",
          version: "v%s",''' % (app_name, old), '''          appName: "%s",
          version: "v%s",''' % (app_name, new))
        d.rep('"%d pruebas"]' % n if hub_tags is None else hub_tags[0], '"%d pruebas"]' % (n + 1) if hub_tags is None else hub_tags[1])
        d.save()
    if want("pruebas/e2e_ra.cjs"):
        d = Doc("pruebas/e2e_ra.cjs")
        for a, b, k in e2e_pairs:
            d.rep(a, b, k)
        d.save()
    separar(app_id, "runSelfTest", sw_core=True)
