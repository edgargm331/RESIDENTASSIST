# -*- coding: utf-8 -*-
"""Recetario v1.70 · Abre sin rodeos aunque la red sea lenta (25 dic 2026).

Medido en el sitio publicado, con 1.6 Mbps y un teléfono modesto: quien tocaba «Residente» en la portada esperaba casi 10 s, y más de 4 de esos
segundos veía la vista anterior, en blanco, en tema claro y sin responder.
- Los 10 archivos de la página bajan a la vez. Bajaban de uno en uno: con la política de seguridad escrita en la página (meta CSP), Chrome no
  adelanta descargas. La lista de arriba (preload) solo adelanta; el orden en que corren no cambia.
- Mientras abre se avisa «Abriendo tu página…» (principal.css). La vista anterior ya no se asoma a los 4 s: solo sale si algo falló, al terminar de cargar.
- El tema oscuro se pone desde el inicio, sin destello blanco.
principal.css se edita directo; aquí van index.html, selftest.js y sw.js. Sin cambios clínicos, de datos ni de claves.

Uso:  python herramientas/parches/patch_receta_v1.70.py   (al final recalcula las huellas; con la versión ya puesta, solo las huellas)
"""
import hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA, NUEVA, N0, N1 = "1.69", "1.70", 187, 188
ADELANTA = ["../../core/ra-sheet-1.0.js", "../../core/ra-core-1.1.js", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-cloud-1.0.js", "../../core/ra-fhir-r4-1.0.js",
            "../../core/ra-qr-1.0.js", "./catalogo.js?v=" + NUEVA, "./plantillas.js?v=" + NUEVA, "./principal.js?v=" + NUEVA]
d = Doc("apps/receta/index.html")
if ("v%s</span></h1>" % VIEJA) in d.txt:
    d.rep("v%s</span></h1>" % VIEJA, "v%s</span></h1>" % NUEVA, 1)
    d.rep("Autodiagnóstico determinístico (%d pruebas)" % N0, "Autodiagnóstico determinístico (%d pruebas)" % N1, 1)
    d.rep("Ejecutar pruebas (%d)</button>" % N0, "Ejecutar pruebas (%d)</button>" % N1, 1)
    d.rep("?v=" + VIEJA, "?v=" + NUEVA, 5)
    tema = '  <meta name="theme-color" content="#0b0b0c" id="meta-theme-color" />\n'
    d.rep(tema, "  <!-- v1.70 · Los archivos de abajo, a la vez: con la política de seguridad escrita en la página, Chrome no adelanta descargas y bajaban de uno en uno -->\n"
          + "".join('  <link rel="preload" as="script" href="%s" />\n' % x for x in ADELANTA) + tema, 1)
    d.rep("""        if (a === "1" || (a !== "0" && !localStorage.getItem("ra_v1_receta_boveda"))) document.documentElement.dataset.pr = "espera";
""", """        var cuenta = localStorage.getItem("ra_v1_receta_boveda"), h = document.documentElement;
        if (a === "1" || (a !== "0" && !cuenta)) {
          h.dataset.pr = "espera";
          if (!cuenta) h.dataset.prNueva = "1";
          /* v1.70 · si terminó de cargar y la página principal no salió, algo falló: aparece la vista clásica */
          window.addEventListener("load", function () { setTimeout(function () { if (h.dataset.pr === "espera") h.dataset.pr = "falla"; }, 1500); });
        }
""", 1)
    d.rep("""<body>
  <svg xmlns""", """<body>
  <script>/* v1.70 · el tema, desde el primer pintado */ document.body.classList.toggle("dark", document.documentElement.dataset.initTheme !== "light");</script>
  <svg xmlns""", 1)
    d.save()

    s = Doc("apps/receta/selftest.js")
    s.rep("""        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", """        t("188. v1.70 La página adelanta la descarga de sus 10 archivos, con la misma dirección que los pide", () => {
          const pide = [...document.querySelectorAll("script[src]")].map((x) => x.getAttribute("src")), antes = [...document.querySelectorAll('link[rel="preload"][as="script"]')].map((x) => x.getAttribute("href"));
          return antes.length === 10 && antes.every((x) => pide.includes(x)) && document.documentElement.dataset.pr !== "espera";
        });
        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", 1)
    s.save()

    w = Doc("apps/receta/sw.js")
    w.rep("para Recetario v" + VIEJA, "para Recetario v" + NUEVA, 1)
    w.rep('const CACHE_NAME = "receta-assist-v%s";' % VIEJA, 'const CACHE_NAME = "receta-assist-v%s";' % NUEVA, 1)
    w.rep('const V = "?v=%s";' % VIEJA, 'const V = "?v=%s";' % NUEVA, 1)
    w.save()


def huella(f):
    with io.open(os.path.join(ROOT, "apps/receta", f), encoding="utf-8") as a: return hashlib.sha256(a.read().encode("utf-8")).hexdigest()[:12]


w = Doc("apps/receta/sw.js")
vieja = [x for x in w.txt.split("\n") if x.startswith("// catalogo.js ")][0]
nueva = "// " + " · ".join("%s %s" % (f, huella(f)) for f in ("catalogo.js", "plantillas.js", "selftest.js", "principal.js", "principal.css"))
if vieja != nueva:
    w.rep(vieja, nueva, 1)
    w.save()
