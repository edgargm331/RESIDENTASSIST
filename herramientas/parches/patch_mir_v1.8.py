# -*- coding: utf-8 -*-
"""MIR Assist v1.8 · El autodiagnóstico ya no marca en rojo lo que Cloudflare agrega al publicar.

En residentassist.app la prueba 55 («sin dependencias externas») fallaba siempre, 78/79, con el mismo código que en local pasa completo:
Cloudflare inserta en cada página su medidor de visitas (`<script … data-cf-beacon>`), que la política de seguridad de la app bloquea.
No es una dependencia de MIR. Un solo cambio: la prueba deja fuera ese agregado y sigue fallando con cualquier otro archivo externo.
+1 prueba (80) que comprueba las dos cosas. Sin cambios en bancos, perlas, reglas ni pantallas.

Uso:  python herramientas/parches/patch_mir_v1.8.py
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

d = Doc("apps/mir/index.html")
d.rep('id: "mir", version: "1.7", cacheName: "mir-v1.7",', 'id: "mir", version: "1.8", cacheName: "mir-v1.8",', 1)
d.rep("tests: 79,", "tests: 80,", 1)
d.rep("Autodiagnóstico (79 pruebas)", "Autodiagnóstico (80 pruebas)", 1)
d.rep("Ejecutar pruebas (79)", "Ejecutar pruebas (80)", 1)
d.rep('<span id="about-ver">v1.7</span>', '<span id="about-ver">v1.8</span>', 1)
d.rep('<div class="app-foot">MIR Assist v1.7 ·', '<div class="app-foot">MIR Assist v1.8 ·', 1)
d.rep('id="ver-pill">v1.7</span>', 'id="ver-pill">v1.8</span>', 1)
d.save()

s = Doc("apps/mir/selftest.js")
s.rep('''        await t("55. ra-ds-1.0.css enlazado y sin dependencias externas", () => !!document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]') && Array.from(document.querySelectorAll("script[src], link[href]")).every((el) => !/^https?:/i.test(el.getAttribute("src") || el.getAttribute("href") || "")));
''', '''        /* v1.8 · Al publicar, Cloudflare agrega su medidor de visitas (data-cf-beacon), que la política de la app bloquea: no es una dependencia de la app */
        const externos = (doc) => Array.from(doc.querySelectorAll("script[src], link[href]")).filter((el) => {
          const url = (el.getAttribute("src") || el.getAttribute("href") || "").trim();
          if (!/^(?:https?:)?\\/\\//i.test(url)) return false;
          const medidor = el.matches("script[data-cf-beacon]") && /^https:\\/\\/static\\.cloudflareinsights\\.com\\/beacon\\.min\\.js(?:\\/[a-z0-9]+)?$/i.test(url);
          return !medidor;
        }).length;
        await t("55. ra-ds-1.0.css enlazado y sin dependencias externas", () => !!document.querySelector('link[rel="stylesheet"][href$="core/ra-ds-1.0.css"]') && externos(document) === 0);
''', 1)
ult = '        await t("79. Sin diálogos nativos y contador'
s.rep(ult, '''        await t("79. Lo que Cloudflare agrega al publicar no cuenta como dependencia de la app; cualquier otro archivo externo, sí", () => {
          const pagina = (x) => new DOMParser().parseFromString("<head>" + x + "</head>", "text/html"), guion = (a) => "<scr" + "ipt " + a + "></scr" + "ipt>";
          const deCloudflare = guion('src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="{}"');
          const otro = guion('src="https://ejemplo.com/x.js" data-cf-beacon="{}"');
          return externos(pagina(guion('src="./app.js"') + deCloudflare + deCloudflare.replace("min.js", "min.js/v123"))) === 0 &&
            externos(pagina(deCloudflare + otro + guion('src="//ejemplo.com/x.js"'))) === 2 &&
            externos(pagina('<link rel="stylesheet" href="https://ejemplo.com/x.css">')) === 1;
        });
''' + ult.replace('"79.', '"80.'), 1)
s.save()

w = Doc("apps/mir/sw.js")
w.rep('const CACHE_NAME = "mir-v1.7";', 'const CACHE_NAME = "mir-v1.8";', 1)
w.save()

h = Doc("index.html")
i = h.txt.index('          id: "mir",\n')
j = h.txt.index("\n        }", i)
b = h.txt[i:j]
nb = b.replace('version: "v1.7"', 'version: "v1.8"', 1).replace('"79 pruebas"', '"80 pruebas"', 1)
assert 'version: "v1.8"' in nb and '"80 pruebas"' in nb
h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

c = Doc("CLAUDE.md")
c.rep("| mir | MIR Assist | v1.7 | 79 |", "| mir | MIR Assist | v1.8 | 80 |", 1)
c.save()

r = Doc("README.md")
r.rep("MIR Assist v1.7 (79 pruebas,", "MIR Assist v1.8 (80 pruebas,", 1)
r.save()

e = Doc("pruebas/e2e_ra.cjs")
e.rep("// MIR Assist v1.7, tarjeta en Hub, autodiagnóstico y caché mir-v1.7", "// MIR Assist v1.8, tarjeta en Hub, autodiagnóstico y caché mir-v1.8", 1)
e.rep("ok('MIR v1.7 abre en apps/mir/'", "ok('MIR v1.8 abre en apps/mir/'", 1)
e.rep("ok('MIR v1.7 · autodiagnóstico 79/79 + integridad', mirSelf === '80/80'", "ok('MIR v1.8 · autodiagnóstico 80/80 + integridad', mirSelf === '81/81'", 1)
e.rep("caches.open('mir-v1.7')", "caches.open('mir-v1.8')", 1)
e.rep("caché mir-v1.7 con", "caché mir-v1.8 con", 1)
e.save()

# El plan tiene renglones con saltos distintos: se edita por bytes
f = os.path.join(ROOT, "docs/Resident-Assist-plan.md")
t = io.open(f, "rb").read()
v, x = "| v1.7 (79 pruebas más integridad, caché `mir-v1.7`).".encode("utf-8"), "| v1.8 (80 pruebas más integridad, caché `mir-v1.8`).".encode("utf-8")
assert t.count(v) == 1
io.open(f, "wb").write(t.replace(v, x))
print("ok docs/Resident-Assist-plan.md")
