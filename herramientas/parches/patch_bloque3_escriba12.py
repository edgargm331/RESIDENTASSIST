# -*- coding: utf-8 -*-
"""Bloque 3 (fila 124) · Escriba 1.2 en las apps de plantilla: un solo micrófono en Notas.

Un solo cambio por app (sube su versión menor):
  - carga core/ra-scribe-1.2.js y .css en lugar de 1.1 (1.0 y 1.1 quedan intactos) y su sw.js los guarda sin conexión;
  - mount(): agrega dictadoListo (hay URL del puente en este teléfono) para ocultar el micrófono viejo #rec-card
    cuando el Escriba ya puede dictar. Sin claves nuevas de localStorage;
  - autodiagnóstico: las pruebas del Escriba esperan 1.2.0 y 20/20, y una prueba nueva revisa los dos modos
    (en Psiq solo «Dictado del médico»);
  - tarjeta del Hub, caché, e2e_ra.cjs y fila de CLAUDE.md.

Uso:  python herramientas/parches/patch_bloque3_escriba12.py            (las 13 apps)
      RA_ONLY_APP=psiq python herramientas/parches/patch_bloque3_escriba12.py   (una sola)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc  # noqa: E402

# id: (nombre en textos, versión actual, pruebas actuales, variable del Escriba, ¿Escucha habilitada?)
APPS = {
    "mg": ("MG", "1.18", 154, "raScribe", True),
    "mi": ("MI", "1.27", 91, "raScribe", True),
    "cx": ("Cx", "1.27", 84, "raScribe", True),
    "gyo": ("GyO", "1.27", 90, "raScribe", True),
    "pedi": ("Pedi", "1.31", 93, "raScribe", True),
    "orl": ("ORL", "1.22", 99, "raScribe", True),
    "oftalmo": ("Oftalmo", "1.21", 96, "raScribe", True),
    "derma": ("Derma", "1.14", 101, "raScribe", True),
    "uci": ("UCI", "1.15", 101, "raScribe", True),
    "psiq": ("Psiq", "1.22", 78, "raScribeCtrl", False),
    "urg": ("Urg", "1.21", 85, "raScribeCtrl", True),
    "geri": ("Geri", "1.24", 83, "raScribeCtrl", True),
    "radio": ("Radio", "1.17", 78, "raScribe", True),
}
SOLO = os.environ.get("RA_ONLY_APP")

DICTADO_LISTO = 'dictadoListo: function () { try { return !!localStorage.getItem("ra_v1_proxy_url"); } catch (e) { return false; } }'


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def prueba_arr(new, var, escucha):
    esc = "!!esc" if escucha else "!esc"
    return ''',
          ["v%s Escriba 1.2: «Dictado del médico»%s, paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", () => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !%s) return false;
            %s.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            %s.close();
            return !!dict && %s && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof %s.refreshMic === "function";
          }]''' % (new, " y «Escuchar consulta»" if escucha else " (la escucha de consulta sigue apagada)", var, var, var, esc, var)


def prueba_urg(new, n, var):
    return '''    check("%d. v%s Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", (function () {
      if (!window.RAScribe || RAScribe.version !== "1.2.0" || !%s) return false;
      %s.open();
      var bs = Array.prototype.slice.call(document.querySelectorAll(".ras-bg.open button"));
      var dict = bs.filter(function (x) { return /Dictado del médico/.test(x.textContent || ""); })[0];
      var esc = bs.filter(function (x) { return /Escuchar consulta/.test(x.textContent || ""); })[0];
      var noRec = !bs.some(function (x) { return /Detener y (transcribir|redactar)/.test(x.textContent || ""); });
      %s.close();
      return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof %s.refreshMic === "function";
    })(), "");

''' % (n, new, var, var, var, var)


def parchar_app(app):
    nombre, old, n_old, var, escucha = APPS[app]
    new = siguiente(old)
    n_new = n_old + 1

    d = Doc("apps/%s/index.html" % app)
    t = d.txt
    cuenta = {}

    def sub(patron, repl, clave, minimo=1):
        nonlocal t
        t, k = re.subn(patron, repl, t)
        cuenta[clave] = k
        if k < minimo:
            sys.exit("[%s] «%s»: se esperaban al menos %d y hay %d" % (app, clave, minimo, k))

    sub(r"%s Assist v%s\b" % (re.escape(nombre), re.escape(old)), "%s Assist v%s" % (nombre, new), "nombre+versión", 2)
    sub(r"(>| · )v%s<" % re.escape(old), r"\1v%s<" % new, "pastilla", 0)
    sub(r"\b%s v%s<" % (re.escape(nombre), re.escape(old)), "%s v%s<" % (nombre, new), "chip", 0)
    sub(r'version: "%s", prefix:' % re.escape(old), 'version: "%s", prefix:' % new, "APP_META", 0)
    sub(r"\b%d pruebas\b" % n_old, "%d pruebas" % n_new, "contador «N pruebas»", 0)
    sub(r"\b%d Pruebas\b" % n_old, "%d Pruebas" % n_new, "contador «N Pruebas»", 0)
    sub(r"pruebas \(%d\)" % n_old, "pruebas (%d)" % n_new, "contador «pruebas (N)»", 0)
    if cuenta["contador «N pruebas»"] + cuenta["contador «N Pruebas»"] + cuenta["contador «pruebas (N)»"] < 1:
        sys.exit("[%s] no encontré el contador de pruebas (%d)" % (app, n_old))
    sub(r'href="\.\./\.\./core/ra-scribe-1\.1\.css"', 'href="../../core/ra-scribe-1.2.css"', "css escriba", 1)
    sub(r'src="\.\./\.\./core/ra-scribe-1\.1\.js"', 'src="../../core/ra-scribe-1.2.js"', "js escriba", 1)
    t, k = re.subn(r"(audio: \{ enabled: true(?:, allowPsiq: false)? \}),", r"\1, " + DICTADO_LISTO.replace("\\", "\\\\") + ",", t, count=1)
    if k != 1:
        sys.exit("[%s] no encontré el audio del mount del Escriba" % app)
    cuenta["dictadoListo"] = k
    d.txt = t
    d.save()
    print("   ", app, cuenta)

    # ---------------- selftest.js
    s = Doc("apps/%s/selftest.js" % app)
    s.txt, k1 = re.subn(r'RAScribe\.version !== "1\.1\.0"', 'RAScribe.version !== "1.2.0"', s.txt)
    s.txt, k2 = re.subn(r"\br\.length (===|!==) 18\b", r"r.length \1 20", s.txt)
    if k1 < 1 or k2 < 1:
        sys.exit("[%s] pruebas del Escriba no encontradas (versión %d, 18/18 %d)" % (app, k1, k2))
    if app == "urg":
        s.rep("    var passed = results.filter(", prueba_urg(new, n_new, var) + "    var passed = results.filter(", 1)
    else:
        m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
        if not m:
            sys.exit("[%s] no encontré el final del arreglo de pruebas" % app)
        s.txt = s.txt[:m.start()] + "}]" + prueba_arr(new, var, escucha) + "\n" + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    s.save()

    # ---------------- sw.js
    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
    w.rep("ra-scribe-1.1.js", "ra-scribe-1.2.js", 1)
    w.rep("ra-scribe-1.1.css", "ra-scribe-1.2.css", 1)
    w.txt = re.sub(r"%s Assist v%s\b" % (re.escape(nombre), re.escape(old)), "%s Assist v%s" % (nombre, new), w.txt)
    w.save()

    # ---------------- Hub
    h = Doc("index.html")
    ini = h.txt.index('id: "%s",' % app)
    sig = h.txt.find('\n        {\n          id:', ini)
    bloque = h.txt[ini:sig if sig > 0 else len(h.txt)]
    nb = bloque.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1)
    nb = re.sub(r'"%d pruebas"' % n_old, '"%d pruebas"' % n_new, nb, count=1)
    if nb == bloque or ('version: "v%s"' % new) not in nb:
        sys.exit("[%s] la tarjeta del Hub no cambió" % app)
    h.txt = h.txt[:ini] + nb + h.txt[ini + len(bloque):]
    h.save()

    # ---------------- e2e: nombres de caché
    e = Doc("pruebas/e2e_ra.cjs")
    viejo = "'%s-assist-v%s'" % (app, old)
    if e.txt.count(viejo) < 1:
        sys.exit("[%s] e2e_ra.cjs no menciona %s" % (app, viejo))
    e.txt = e.txt.replace(viejo, "'%s-assist-v%s'" % (app, new))
    e.save()

    # ---------------- CLAUDE.md
    c = Doc("CLAUDE.md")
    patron = r"(\| %s \| [^|]+ \| )v%s( \| )%d( \|)" % (app, re.escape(old), n_old)
    c.txt, k = re.subn(patron, r"\1v%s\g<2>%d\3" % (new, n_new), c.txt)
    if k != 1:
        sys.exit("[%s] fila de CLAUDE.md: %d coincidencias" % (app, k))
    c.save()


for app in APPS:
    if SOLO and SOLO != app:
        continue
    print("==", app)
    parchar_app(app)
print("listo")
