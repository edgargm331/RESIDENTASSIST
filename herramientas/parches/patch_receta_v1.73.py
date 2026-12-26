# -*- coding: utf-8 -*-
"""Recetario v1.73 · El registro solo ofrece lo que funciona y te lleva a la app que pediste (26 dic 2026).

Revisión de lo publicado (v1.72):
- Google, Apple y Microsoft llevaban a una pantalla en blanco: la nube publicada todavía no los conoce. Ahora salen, debajo de «¿Quién eres?»,
  solo si la nube confirma que funcionan (RACloud.accesos). Igual «Entrar con mi correo».
- /acceso/ promete «Al entrar irás directo a TyO Assist» y dejaba anotado el destino, pero nadie lo leía: el médico terminaba en otra página.
  Ahora, al anotar su código, llega a la app que pidió; y si es una especialidad, no se le vuelve a preguntar cuál.
principal.js se edita directo; aquí van index.html, selftest.js y sw.js. Sin cambios clínicos, de datos ni de claves.

Uso:  python herramientas/parches/patch_receta_v1.73.py   (al final recalcula las huellas; con la versión ya puesta, solo las huellas)
"""
import hashlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

VIEJA, NUEVA = "1.72", "1.73"
d = Doc("apps/receta/index.html")
if ("v%s</span></h1>" % VIEJA) in d.txt:
    d.rep("v%s</span></h1>" % VIEJA, "v%s</span></h1>" % NUEVA, 1)
    d.rep("Autodiagnóstico determinístico (189 pruebas)", "Autodiagnóstico determinístico (191 pruebas)", 1)  # la v1.72 anunciaba 189 y corría 190
    d.rep("Ejecutar pruebas (189)</button>", "Ejecutar pruebas (191)</button>", 1)
    n = d.txt.count("?v=" + VIEJA); assert n == 8, n
    d.rep("?v=" + VIEJA, "?v=" + NUEVA, n)
    d.rep('''        if (accionHashPending) renderInboxUi(); /* v1.38''', '''        if (trasCodigo) { const f = trasCodigo; trasCodigo = null; f(); return; } /* v1.73 · a la app que pidió antes de tener cuenta */
        if (accionHashPending) renderInboxUi(); /* v1.38''', 1)
    d.rep('''      function recTryClose() {
''', '''      let trasCodigo = null;
      function recTryClose() {
''', 1)
    d.rep('''        cuentaNube: prCuentaNube,
''', '''        cuentaNube: prCuentaNube,
        alCerrarCodigo: (fn) => { trasCodigo = fn; },
        /* v1.73 · qué formas de entrar funcionan de verdad; en localhost, solo si la prueba dice qué nube usar (?api=) */
        accesos: () => {
          const local = location.hostname === "localhost" || location.hostname === "127.0.0.1";
          if (!window.RACloud || typeof window.RACloud.accesos !== "function" || (local && !new URLSearchParams(location.search).get("api"))) return Promise.resolve({});
          return window.RACloud.accesos(prCloudUrl());
        },
''', 1)
    d.save()

    s = Doc("apps/receta/selftest.js")
    s.rep("""        const passCount = res.filter((x) => x.pass).length;
        const fails = res.filter""", """        t("191. v1.73 El registro no enseña Google, Apple ni Microsoft mientras la nube no confirme que funcionan", () => {
          return typeof window.RACloud.accesos === "function" && !document.querySelector("#pr-registro .pr-oauth-btn") && /^function/.test(String(window.RAPrincipal.util.destinoValido)) &&
            window.RAPrincipal.util.destinoValido("/apps/tyo/") && window.RAPrincipal.util.destinoValido("/apps/ritmo/#guardias") && !window.RAPrincipal.util.destinoValido("https://malo.example/") && !window.RAPrincipal.util.destinoValido("/apps/receta/") && !window.RAPrincipal.util.destinoValido("//malo.example");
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
