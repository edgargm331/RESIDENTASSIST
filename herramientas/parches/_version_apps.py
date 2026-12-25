# -*- coding: utf-8 -*-
"""Sube UNA versión a cada app y al Hub, con su prueba nueva: lo repetido de cualquier cambio que toca a todas.

    from _version_apps import D, TODAS, sube_todas, guarda
    ... cambios propios con D("ruta").rep(viejo, nuevo, veces) ...
    r = sube_todas(titulo="Marca 2.1: …", condicion="<cuerpo de función en JS que devuelve true o false>", nota="Marca 2.1 [...]")
    guarda(r)

La versión de cada app se LEE del repo (CLAUDE.md contra sw.js), nunca se asume. Toca: textos con la versión, contador de pruebas, sw.js,
selftest.js, tarjeta del Hub, fila de CLAUDE.md, README, pruebas e2e y la tabla del plan. Study no: su versión la llevan las videoclases.
Nació en patch_marca_2.0.py (23 dic 2026).
"""
import hashlib, io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

DOCS = {}
A = ["mg", "gyo", "mi", "pedi", "cx", "orl", "oftalmo", "radio", "derma", "uci"]
TODAS = A + ["psiq", "geri", "urg", "tyo", "anest", "receta", "ritmo", "enarm", "usmle", "mir"]
CACHES = {"ritmo": "ritmo-v", "enarm": "enarm-v", "usmle": "usmle-v", "mir": "mir-v"}


def D(rel):
    if rel not in DOCS: DOCS[rel] = Doc(rel)
    return DOCS[rel]


def js(s): return json.dumps(s, ensure_ascii=False)


def sube(v):
    p = v.split("."); p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def cambia(d, viejo, nuevo, minimo=1):
    n = d.txt.count(viejo); assert n >= minimo, (d.rel, "se esperaban al menos %d y hay %d" % (minimo, n), viejo[:110])
    d.txt = d.txt.replace(viejo, nuevo)


def uno(d, patron, nuevo, veces=1, banderas=re.S):
    d.txt, n = re.subn(patron, nuevo, d.txt, flags=banderas); assert n == veces, (d.rel, n, patron[:110])


def estado(app):
    m = re.search(r"^\| %s \| ([^|]+) \| v([\d.]+) \| (\d+) \|" % app, D("CLAUDE.md").txt, re.M); assert m, app
    nombre, v, n = m.group(1), m.group(2), int(m.group(3)); cache = CACHES.get(app, app + "-assist-v")
    assert (cache + v) in D("apps/%s/sw.js" % app).txt, (app, cache + v)
    return nombre, v, n, cache


def _fila(app, nombre, old, new, n, nota):
    c = D("CLAUDE.md"); x = re.search(r"^\| %s \| %s \| v%s \| %d \|.*$" % (app, re.escape(nombre), re.escape(old), n), c.txt, re.M).group(0)
    y = x.replace("| v%s | %d |" % (old, n), "| v%s | %d |" % (new, n + 1), 1); nota = "%s (v%s)" % (nota, new)
    y = y[:-3] + " + " + nota + ") |" if y.endswith(") |") else y[:-2].rstrip().rstrip(".") + ". " + nota + ". |"
    c.txt = c.txt.replace(x, y, 1)


def _tarjeta(app, old, new, n):
    h = D("index.html"); i = h.txt.index('          id: "%s",\n' % app); j = h.txt.index("\n        }", i); b = h.txt[i:j]
    nb = b.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n, '"%d pruebas"' % (n + 1), 1)
    assert 'version: "v%s"' % new in nb and '"%d pruebas"' % (n + 1) in nb, (app, "tarjeta del Hub"); h.txt = h.txt[:i] + nb + h.txt[j:]


def _pruebas_cjs(): return ["pruebas/" + f for f in sorted(os.listdir(os.path.join(ROOT, "pruebas"))) if f.endswith(".cjs")]


def _contador(d, n):
    m = n + 1
    for a, b in (("(%d pruebas)" % n, "(%d pruebas)" % m), ("pruebas (%d)" % n, "pruebas (%d)" % m), ("Pruebas (%d)" % n, "Pruebas (%d)" % m),
                 ("%d pruebas determinísticas" % n, "%d pruebas determinísticas" % m), ("Suite de %d Pruebas" % n, "Suite de %d Pruebas" % m)):
        d.txt = d.txt.replace(a, b)
    assert re.search(r"\b%d\b(?=\)| pruebas| Pruebas)" % m, d.txt), (d.rel, "contador")


def _sw(app, nombre, cache, old, new):
    w = D("apps/%s/sw.js" % app); cambia(w, cache + old, cache + new)
    w.txt = w.txt.replace("%s v%s" % (nombre, old), "%s v%s" % (nombre, new)).replace("%s (v%s)" % (nombre, old), "%s (v%s)" % (nombre, new))


def version(app, titulo, condicion, nota):
    nombre, old, n, cache = estado(app); new = sube(old); m = n + 1; tit = "v%s %s" % (new, titulo)
    d, s = D("apps/%s/index.html" % app), D("apps/%s/selftest.js" % app)
    if app in A or app in ("psiq", "geri"):
        cambia(d, "%s v%s" % (nombre, old), "%s v%s" % (nombre, new), 2)
        uno(d, r'(<span class="(?:spec-pill|ver-chip)">(?:<span class="pill-pre">[^<]*</span>)?(?:[A-Za-z]+ · )?)v%s</span>' % re.escape(old), r"\g<1>v%s</span>" % new)
        if app in A: d.rep('version: "%s", prefix:' % old, 'version: "%s", prefix:' % new, 1)
        _contador(d, n)
        if app == "oftalmo":  # su prueba de versión fija
            s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1); s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1); cambia(s, 'indexOf("v%s")' % old, 'indexOf("v%s")' % new)
        fin = list(re.finditer(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)); assert len(fin) == 1, (app, len(fin)); f = fin[0]
        s.txt = s.txt[:f.start()] + "}],\n          [" + js(tit) + ", () => { " + condicion + " }]\n" + f.group(1) + "];\n" + f.group(2) + "return tests;\n" + s.txt[f.end():]
    elif app == "urg":
        cambia(d, "%s v%s" % (nombre, old), "%s v%s" % (nombre, new), 2); d.rep('<span class="ver-chip">Urg v%s</span>' % old, '<span class="ver-chip">Urg v%s</span>' % new, 1); _contador(d, n)
        s.rep("    var passed = results.filter(", "    check(%s, (function () { %s })());\n    var passed = results.filter(" % (js("%d. %s" % (m, tit)), condicion.replace("const ", "var ")), 1)
    elif app == "tyo":
        for a, b in (('<span id="foot-version">v%s Intuitiva</span>', None), ('<span class="ver-chip">v%s</span></h3>', None)): d.rep(a % old, a % new, 1)
        d.rep('version: "%s",\n      versionLabel: "v%s Intuitiva",' % (old, old), 'version: "%s",\n      versionLabel: "v%s Intuitiva",' % (new, new), 1); _contador(d, n)
        s.rep("        const passed = tests.filter((t) => t.ok).length;", "        addTest(%s,\n          (() => { %s })(),\n          \"capa común core/ra-ds-1.0.css\");\n\n        const passed = tests.filter((t) => t.ok).length;" % (js("%d. %s" % (m, tit)), condicion), 1)
    elif app == "anest":
        cambia(d, "Anest Assist v%s" % old, "Anest Assist v%s" % new, 4); cambia(d, cache + old, cache + new, 2)
        d.rep('<span class="badge accent">v%s</span>' % old, '<span class="badge accent">v%s</span>' % new, 1); d.rep('version: "%s",' % old, 'version: "%s",' % new, 1); _contador(d, n)
        cambia(s, cache + old, cache + new, 2); s.rep('ANEST_CFG.version === "%s"' % old, 'ANEST_CFG.version === "%s"' % new, 1)
        s.rep("    return res;\n  };\n", "    t(%s, (function () { %s })());\n    return res;\n  };\n" % (js("%d. %s" % (m, tit)), condicion), 1)
    elif app == "receta":
        d.rep('<span class="spec-pill">v%s</span>' % old, '<span class="spec-pill">v%s</span>' % new, 1); _contador(d, n)
        s.rep("        const passCount = res.filter((x) => x.pass).length;", "        t(%s, () => { %s });\n        const passCount = res.filter((x) => x.pass).length;" % (js("%d. %s" % (m, tit)), condicion), 1)
        for x in (d, D("apps/receta/sw.js")): x.txt = x.txt.replace("?v=%s" % old, "?v=%s" % new)
    elif app == "ritmo":
        cambia(d, "?v=%s" % old, "?v=%s" % new, 4); d.rep("<b>Ritmo v%s</b>" % old, "<b>Ritmo v%s</b>" % new, 1); _contador(d, n)
        a = D("apps/ritmo/app.js"); a.rep("// Ritmo v%s —" % old, "// Ritmo v%s —" % new, 1); a.rep("version: '%s', cacheName: 'ritmo-v%s'" % (old, old), "version: '%s', cacheName: 'ritmo-v%s'" % (new, new), 1)
        cambia(s, "ritmo-v%s" % old, "ritmo-v%s" % new, 2); s.rep("RITMO_CFG.version === '%s'" % old, "RITMO_CFG.version === '%s'" % new, 1)
        u = "  t('%d. v2.0 Este autodiagnóstico: el número que se anuncia es el que corre'" % n
        s.rep(u, "  t('%d. %s', () => { %s });\n\n" % (n, tit, condicion) + u.replace("'%d." % n, "'%d." % m), 1)
        w = D("apps/ritmo/sw.js"); w.rep("const V = '?v=%s';" % old, "const V = '?v=%s';" % new, 1); w.rep("Service Worker de Ritmo v%s" % old, "Service Worker de Ritmo v%s" % new, 1)
        r = D("README.md"); r.rep("Ritmo v%s (%d pruebas" % (old, n), "Ritmo v%s (%d pruebas" % (new, m), 1)
    else:  # enarm, usmle, mir
        corto = nombre.split(" ")[0]
        d.rep('id: "%s", version: "%s", cacheName: "%s%s",' % (app, old, cache, old), 'id: "%s", version: "%s", cacheName: "%s%s",' % (app, new, cache, new), 1)
        d.rep("tests: %d," % n, "tests: %d," % m, 1); _contador(d, n)
        d.rep('<span id="about-ver">v%s</span>' % old, '<span id="about-ver">v%s</span>' % new, 1); d.rep('<div class="app-foot">%s Assist v%s ·' % (corto, old), '<div class="app-foot">%s Assist v%s ·' % (corto, new), 1)
        d.rep('id="ver-pill">v%s</span>' % old, 'id="ver-pill">v%s</span>' % new, 1)
        ult = '        await t("%d. Sin diálogos nativos y contador' % n
        s.rep(ult, "        await t(%s, () => { %s });\n" % (js("%d. %s" % (n, tit)), condicion) + ult.replace('"%d.' % n, '"%d.' % m), 1)
        s.txt = s.txt.replace("return /v%s/.test(pie)" % old.replace(".", "\\."), "return /v%s/.test(pie)" % new.replace(".", "\\."))
        r = D("README.md"); r.rep("%s v%s (%d pruebas," % (nombre, old, n), "%s v%s (%d pruebas," % (nombre, new, m), 1)
    _sw(app, nombre, cache, old, new); _tarjeta(app, old, new, n); _fila(app, nombre, old, new, n, nota)
    for f in _pruebas_cjs(): d = D(f); d.txt = re.sub(r"%s(?![\d.]*\d)" % re.escape(cache + old), cache + new, d.txt)
    print("   %-8s v%s -> v%s · %d -> %d pruebas" % (app, old, new, n, m))
    return old, new, n, m


def _e2e(r):
    e = D("pruebas/e2e_ra.cjs")
    for app, nom in (("enarm", "ENARM"), ("usmle", "USMLE"), ("mir", "MIR")):
        o, w, n, m = r[app]
        for a in ("%s v%s: autodiagnóstico %d/%d", "%s v%s · autodiagnóstico %d/%d"): e.txt = e.txt.replace(a % (nom, o, n, n), a % (nom, w, m, m))
        for a in ("ok('%s v%s: caché", "ok('%s v%s abre", "%s Assist v%s,"): e.txt = e.txt.replace(a % (nom, o), a % (nom, w))
        var = {"enarm": "enSelf", "usmle": "usSelf", "mir": "mirSelf"}[app]; e.rep("%s === '%d/%d'" % (var, n + 1, n + 1), "%s === '%d/%d'" % (var, m + 1, m + 1), 1)
    o, w, n, m = r["ritmo"]
    e.txt = e.txt.replace("Ritmo v%s" % o, "Ritmo v%s" % w).replace("%d/%d pruebas (lo demás" % (n, n), "%d/%d pruebas (lo demás" % (m, m)).replace("pasa %d/%d pruebas" % (n, n), "pasa %d/%d pruebas" % (m, m))
    e.rep("r.self === '%d/%d'" % (n, n), "r.self === '%d/%d'" % (m, m), 1); cambia(D("pruebas/ritmo-sw.test.cjs"), "?v=%s" % o, "?v=%s" % w)
    o, w, n, m = r["receta"]
    e.txt = e.txt.replace("%d/%d pruebas (Consultorio Lite" % (n, n), "%d/%d pruebas (Consultorio Lite" % (m, m)); cambia(e, "%d\\/%d pruebas aprobadas" % (n, n), "%d\\/%d pruebas aprobadas" % (m, m))
    e.txt = re.sub(r"ok\('Recetario v%s: (\d+) plantillas" % re.escape(o), r"ok('Recetario v%s: \1 plantillas" % w, e.txt)
    i = D("pruebas/e2e_inicio_acceso_planes.cjs"); o, w = r["enarm"][:2]
    i.txt = i.txt.replace("ENARM Assist v%s" % o, "ENARM Assist v%s" % w).replace("ENARM v%s mantiene" % o, "ENARM v%s mantiene" % w)


def _hub():
    h = D("index.html"); old = re.search(r'<span class="ver-pill">v([\d.]+)</span>', h.txt).group(1); new = sube(old)
    h.rep('<span class="ver-pill">v%s</span>' % old, '<span class="ver-pill">v%s</span>' % new, 1); h.rep('<span class="foot-ver">v%s</span>' % old, '<span class="foot-ver">v%s</span>' % new, 1)
    cambia(D("sw.js"), "resident-assist-hub-v" + old, "resident-assist-hub-v" + new)
    for f in _pruebas_cjs():
        d = D(f)
        for a in ("resident-assist-hub-v%s", "Hub v%s", "Hub: la caché v%s", "'v%s'", "/ v%s sin"): d.txt = re.sub(re.escape(a % old) + r"(?!\.?\d)", lambda _: a % new, d.txt)
        d.txt = d.txt.replace("/v%s/" % old.replace(".", "\\."), "/v%s/" % new.replace(".", "\\."))
    r = D("README.md"); r.rep("— v" + old, "— v" + new, 1); r.rep("Hub v%s («Guardia primero»" % old, "Hub v%s («Guardia primero»" % new, 1)
    c = D("CLAUDE.md"); c.rep("- **Hub v%s (raíz `main`):**" % old, "- **Hub v%s (raíz `main`):**" % new, 1)
    print("   hub      v%s -> v%s" % (old, new)); return old, new


def sube_todas(titulo, condicion, nota, hub=True, por_app=None):
    """condicion: JS común; por_app = {"ritmo": "…"} para las que no cargan lo mismo."""
    r = {a: version(a, titulo, (por_app or {}).get(a, condicion), nota) for a in TODAS}; _e2e(r)
    if hub: r["hub"] = _hub()
    w = D("apps/receta/sw.js")  # lleva la huella de sus archivos (v1.64 en adelante)
    for f in ("catalogo.js", "plantillas.js", "selftest.js"):
        x = "apps/receta/" + f; t = DOCS[x].txt if x in DOCS else io.open(os.path.join(ROOT, x), encoding="utf-8", newline="").read().replace("\r\n", "\n")
        w.txt = re.sub(r"(%s )[0-9a-f]{12}\b" % re.escape(f), lambda k: k.group(1) + hashlib.sha256(t.encode("utf-8")).hexdigest()[:12], w.txt)
    return r


def guarda(r, entrada_plan=""):
    """Escribe todo. El plan tiene renglones con saltos distintos: se edita por bytes."""
    f = os.path.join(ROOT, "docs/Resident-Assist-plan.md"); b = io.open(f, "rb").read()
    for app in ("ritmo", "enarm", "usmle", "mir"):
        o, w, n, m = r[app]; c = CACHES[app]; x = re.compile(("\\| v%s \\(%d pruebas(,| más integridad,) caché `%s%s`\\)" % (re.escape(o), n, c, re.escape(o))).encode("utf-8"))
        assert len(x.findall(b)) == 1, (app, "tabla del plan"); b = x.sub(lambda q: ("| v%s (%d pruebas" % (w, m)).encode("utf-8") + q.group(1) + (" caché `%s%s`)" % (c, w)).encode("utf-8"), b)
    if entrada_plan:
        ancla = b"## Pendientes\r\n\r\n"; assert b.count(ancla) == 1 and entrada_plan.startswith("- **"); b = b.replace(ancla, ancla + entrada_plan.strip().encode("utf-8") + b"\r\n", 1)
    k = 0
    for d in DOCS.values():
        if d.txt != io.open(os.path.join(ROOT, d.rel), encoding="utf-8", newline="").read().replace("\r\n", "\n"): d.save(); k += 1
    io.open(f, "wb").write(b); print("Listo: %d archivos." % (k + 1))
