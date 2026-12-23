# -*- coding: utf-8 -*-
"""Marca 2.0 en las 21 apps (23 dic 2026, docs/MARCA.md).

Pedido del médico: rebrand de los logos y de todo en general. Este parche hace la parte repetida, app por app:
  · Ícono nuevo dentro del encabezado y de la barra lateral (símbolo i-brand), tomado de apps/<id>/icon.svg.
  · Ícono de la pantalla de inicio en PNG de 180 px: antes de Safari 26 el iPhone no acepta SVG y salía una captura o una letra.
  · manifest.json con PNG de 192 y 512 y versión «maskable» para Android. Ritmo deja el morado.
  · Versión, caché, contador y una prueba más por app. Study solo recibe el ícono: su versión la lleva otra sesión.
La versión de cada app se LEE del repo (no se asume) y se sube en uno. Sin cambios clínicos, de dosis, de datos ni de claves.
Los íconos los dibuja herramientas/marca/exportar.py; la capa de diseño compartida está al final de core/ra-ds-1.0.css.

Uso:  python herramientas/parches/patch_marca_2.0.py
"""
import hashlib, io, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

DOCS = {}
A = ["mg", "gyo", "mi", "pedi", "cx", "orl", "oftalmo", "radio", "derma", "uci"]
TODAS = A + ["psiq", "geri", "urg", "tyo", "anest", "receta", "ritmo", "study", "enarm", "usmle", "mir"]


def D(rel):
    if rel not in DOCS:
        DOCS[rel] = Doc(rel)
    return DOCS[rel]


def js(s):
    return json.dumps(s, ensure_ascii=False)


def sube(v):
    p = v.split("."); p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def cambia(d, viejo, nuevo, minimo=1):
    """Reemplaza todas las apariciones y exige al menos `minimo`."""
    n = d.txt.count(viejo)
    assert n >= minimo, (d.rel, "se esperaban al menos %d y hay %d" % (minimo, n), viejo[:110])
    d.txt = d.txt.replace(viejo, nuevo)


def uno(d, patron, nuevo, veces=1, banderas=re.S):
    d.txt, n = re.subn(patron, nuevo, d.txt, flags=banderas)
    assert n == veces, (d.rel, n, patron[:110])


# ---------------------------------------------------------------- imagen de marca
def ficha(app):
    s = io.open(os.path.join(ROOT, "apps", app, "icon.svg"), encoding="utf-8").read()
    stops = re.findall(r'stop-color="(#[0-9A-Fa-f]{6})"', s)
    trazos = re.findall(r'<path fill="(#[0-9A-Fa-f]{6})" d="([^"]+)"/>', s)
    assert len(stops) == 2 and len(trazos) == 2, (app, "icon.svg no es de la Marca 2.0")
    return stops, trazos, s


def interior(app, fondo):
    _, t, _ = ficha(app)
    return '<g stroke="none"><rect width="512" height="512" rx="112" fill="%s"/>%s</g>' % (fondo, "".join('<path fill="%s" d="%s"/>' % x for x in t))


def imagen(app):
    d = D("apps/%s/index.html" % app)
    stops, _, crudo = ficha(app)
    if app == "ritmo":
        d.rep('<link rel="apple-touch-icon" href="icon-192.png">', '<link rel="apple-touch-icon" sizes="180x180" href="icon-180.png">', 1)
    elif app in ("anest", "tyo"):
        assert d.txt.count('<link rel="apple-touch-icon" sizes="180x180" href="./icon-180.png" />') == 1, app
    else:
        d.rep('<link rel="apple-touch-icon" href="./icon.svg" />', '<link rel="apple-touch-icon" sizes="180x180" href="./icon-180.png" />', 1)
    if app == "tyo":  # su favicon va incrustado (lo revisa la prueba 73)
        uno(d, r'(<link rel="icon" type="image/svg\+xml" href=")data:image/svg\+xml,[^"]*(")',
            lambda m: m.group(1) + "data:image/svg+xml," + urllib.parse.quote(crudo.strip(), safe=" =:/;,()'") + m.group(2))
    grad = lambda gid: '<linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (gid, stops[0], stops[1])
    m = re.search(r'<symbol id="i-brand" viewBox="0 0 512 512">.*?</symbol>', d.txt, re.S)
    if m:
        viejo = m.group(0); usados = sorted(set(re.findall(r"url\(#([A-Za-z0-9-]+)\)", viejo)))
        fondo = [g for g in usados if g.endswith("Bg")]
        assert len(fondo) == 1, (app, usados)
        d.txt = d.txt.replace(viejo, '<symbol id="i-brand" viewBox="0 0 512 512">%s</symbol>' % interior(app, "url(#%s)" % fondo[0]))
        uno(d, r'<(?:linear|radial)Gradient id="%s"[^>]*>.*?</(?:linear|radial)Gradient>' % fondo[0], grad(fondo[0]))
        for g in usados:  # degradados que ya nadie usa
            if g != fondo[0] and "url(#%s)" % g not in d.txt:
                uno(d, r'\s*<(?:linear|radial)Gradient id="%s"[^>]*>.*?</(?:linear|radial)Gradient>' % g, "")
    elif app == "geri":
        uno(d, r'(<svg class="brand-mark" viewBox="0 0 512 512" aria-hidden="true">).*?(\n\s*</svg>)',
            lambda x: x.group(1) + "<defs>" + grad("bm-bg") + "</defs>" + interior(app, "url(#bm-bg)") + x.group(2))
        uno(d, r'(<svg class="nav-brand" viewBox="0 0 512 512" aria-hidden="true">).*?(\n\s*</svg>)', lambda x: x.group(1) + interior(app, "#141312") + x.group(2))
    else:
        assert app in ("anest", "psiq", "receta", "ritmo"), app
    # manifest
    f = D("apps/%s/manifest.json" % app)
    p = "" if app in ("ritmo", "study", "enarm", "usmle", "mir") else "./"
    ic = ['    { "src": "%sicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" }' % p]
    ic += ['    { "src": "%sicon-%s%d.png", "sizes": "%dx%d", "type": "image/png", "purpose": "%s" }' % (p, "maskable-" if q == "maskable" else "", n, n, n, q) for q in ("any", "maskable") for n in (192, 512)]
    m = re.search(r'"icons": \[.*?\](?=\s*[,}])', f.txt, re.S)  # el primero es el de la app; los de "shortcuts" se quedan
    assert m and '"shortcuts"' not in f.txt[:m.start()], (app, "icons del manifest")
    f.txt = f.txt[:m.start()] + '"icons": [\n' + ",\n".join(ic) + "\n  ]" + f.txt[m.end():]
    if app == "ritmo":
        f.rep('"background_color": "#F6F5FB"', '"background_color": "#0b0b0c"', 1); f.rep('"theme_color": "#7C6FF0"', '"theme_color": "#0b0b0c"', 1)
    datos = json.loads(f.txt)
    for i in datos["icons"]:
        assert os.path.exists(os.path.join(ROOT, "apps", app, i["src"].replace("./", ""))), (app, i["src"])


# ---------------------------------------------------------------- versión y prueba
def estado(app):
    """(nombre, versión, pruebas) según la tabla de CLAUDE.md, comprobado contra el sw.js."""
    m = re.search(r"^\| %s \| ([^|]+) \| v([\d.]+) \| (\d+) \|" % app, D("CLAUDE.md").txt, re.M)
    assert m, app
    nombre, v, n = m.group(1), m.group(2), int(m.group(3))
    cache = {"ritmo": "ritmo-v", "enarm": "enarm-v", "usmle": "usmle-v", "mir": "mir-v"}.get(app, app + "-assist-v")
    assert (cache + v) in D("apps/%s/sw.js" % app).txt, (app, cache + v)
    return nombre, v, n, cache


COND = {
    "simbolo": 'const s = document.getElementById("i-brand"); const marca = !!s && s.querySelectorAll("path").length === 2 && !!document.querySelector(\'svg.brand-mark use[href="#i-brand"]\');',
    "img": 'const s = document.querySelector("img.brand-mark"); const marca = !!s && s.getAttribute("src") === "./icon.svg";',
    "geri": 'const marca = ["brand-mark", "nav-brand"].every((c) => document.querySelectorAll("svg." + c + " path").length === 2);',
    "sin": "const marca = true;",
}
CUERPO = ('%s const t = document.querySelector(\'link[rel="apple-touch-icon"]\'); return marca && !!t && t.getAttribute("sizes") === "180x180" && /(^|\\/)icon-180\\.png$/.test(t.getAttribute("href")) && '
          'getComputedStyle(document.body).getPropertyValue("--gold").trim() === "#d6a540";')
TIT = "v%s Marca 2.0: ícono PNG para la pantalla de inicio del iPhone, dibujo nuevo en el encabezado y un solo oro"


def fila(app, nombre, old, new, n):
    c = D("CLAUDE.md"); m = re.search(r"^\| %s \| %s \| v%s \| %d \|.*$" % (app, re.escape(nombre), re.escape(old), n), c.txt, re.M)
    x = m.group(0); y = x.replace("| v%s | %d |" % (old, n), "| v%s | %d |" % (new, n + 1), 1)
    nota = "Marca 2.0 [ícono y encabezado nuevos, PNG para iPhone] (v%s)" % new
    if y.endswith(") |"): y = y[:-3] + " + " + nota + ") |"
    else: y = y[:-2].rstrip().rstrip(".") + ". " + nota + ". |"
    c.txt = c.txt.replace(x, y, 1)


def tarjeta(app, old, new, n):
    h = D("index.html"); i = h.txt.index('          id: "%s",\n' % app); j = h.txt.index("\n        }", i); b = h.txt[i:j]
    nb = b.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n, '"%d pruebas"' % (n + 1), 1)
    assert 'version: "v%s"' % new in nb and '"%d pruebas"' % (n + 1) in nb, (app, "tarjeta del Hub")
    h.txt = h.txt[:i] + nb + h.txt[j:]


def cache_en_pruebas(cache, old, new):
    for f in sorted(os.listdir(os.path.join(ROOT, "pruebas"))):
        if f.endswith(".cjs"):
            d = D("pruebas/" + f)
            d.txt = re.sub(r"%s(?![\d.]*\d)" % re.escape(cache + old), cache + new, d.txt)


def contador(d, n):
    m = n + 1
    for a, b in (("(%d pruebas)" % n, "(%d pruebas)" % m), ("pruebas (%d)" % n, "pruebas (%d)" % m), ("Pruebas (%d)" % n, "Pruebas (%d)" % m),
                 ("%d pruebas determinísticas" % n, "%d pruebas determinísticas" % m), ("Suite de %d Pruebas" % n, "Suite de %d Pruebas" % m)):
        d.txt = d.txt.replace(a, b)
    assert ("(%d" % n) not in re.sub(r"\(%d pruebas?\b" % m, "", "") and re.search(r"\b%d\b(?=\)| pruebas| Pruebas)" % m, d.txt), (d.rel, "contador")


def sw(app, nombre, cache, old, new):
    w = D("apps/%s/sw.js" % app); cambia(w, cache + old, cache + new)
    w.txt = w.txt.replace("%s v%s" % (nombre, old), "%s v%s" % (nombre, new)).replace("%s (v%s)" % (nombre, old), "%s (v%s)" % (nombre, new))
    if app not in ("tyo", "anest"):  # ellas ya lo guardaban; todo lo que pide la página debe abrir sin internet
        q = "'icon.svg'," if app == "ritmo" else '"./icon.svg",'
        assert w.txt.count(q) == 1, (app, "icon.svg en sw.js", w.txt.count(q))
        salto = re.search(r"\n(\s*)" + re.escape(q) + r"\n", w.txt)
        w.txt = w.txt.replace(q, q + ("\n" + salto.group(1) if salto else " ") + q.replace("icon.svg", "icon-180.png"), 1)


def version(app):
    nombre, old, n, cache = estado(app); new = sube(old); m = n + 1
    d, s = D("apps/%s/index.html" % app), D("apps/%s/selftest.js" % app)
    titulo = TIT % new
    if app in A or app in ("psiq", "geri"):
        cambia(d, "%s v%s" % (nombre, old), "%s v%s" % (nombre, new), 2)
        uno(d, r'(<span class="(?:spec-pill|ver-chip)">(?:<span class="pill-pre">[^<]*</span>)?(?:[A-Za-z]+ · )?)v%s</span>' % re.escape(old), r"\g<1>v%s</span>" % new)
        if app in A:
            d.rep('version: "%s", prefix:' % old, 'version: "%s", prefix:' % new, 1)
        contador(d, n)
        if app == "oftalmo":  # su prueba de versión fija
            s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1); s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1)
            cambia(s, 'indexOf("v%s")' % old, 'indexOf("v%s")' % new)
        fin = list(re.finditer(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)); assert len(fin) == 1, (app, len(fin)); f = fin[0]
        cond = COND["img"] if app == "psiq" else COND["geri"] if app == "geri" else COND["simbolo"]
        s.txt = s.txt[:f.start()] + "}],\n          [" + js(titulo) + ", () => { " + CUERPO % cond + " }]\n" + f.group(1) + "];\n" + f.group(2) + "return tests;\n" + s.txt[f.end():]
    elif app == "urg":
        cambia(d, "%s v%s" % (nombre, old), "%s v%s" % (nombre, new), 2); d.rep('<span class="ver-chip">Urg v%s</span>' % old, '<span class="ver-chip">Urg v%s</span>' % new, 1); contador(d, n)
        s.rep("    var passed = results.filter(", "    check(%s, (function () { %s })());\n    var passed = results.filter(" % (js("%d. %s" % (m, titulo)), (CUERPO % COND["simbolo"]).replace("const ", "var ")), 1)
    elif app == "tyo":
        for a, b, k in (('<span id="foot-version">v%s Intuitiva</span>' % old, '<span id="foot-version">v%s Intuitiva</span>' % new, 1), ('<span class="ver-chip">v%s</span></h3>' % old, '<span class="ver-chip">v%s</span></h3>' % new, 1),
                        ('version: "%s",\n      versionLabel: "v%s Intuitiva",' % (old, old), 'version: "%s",\n      versionLabel: "v%s Intuitiva",' % (new, new), 1)):
            d.rep(a, b, k)
        contador(d, n)
        s.rep("        const passed = tests.filter((t) => t.ok).length;", "        addTest(%s,\n          (() => { %s })(),\n          \"icon-180.png, símbolo i-brand y --gold\");\n\n        const passed = tests.filter((t) => t.ok).length;" % (js("%d. %s" % (m, titulo)), CUERPO % COND["simbolo"]), 1)
    elif app == "anest":
        cambia(d, "Anest Assist v%s" % old, "Anest Assist v%s" % new, 4); cambia(d, cache + old, cache + new, 2)
        d.rep('<span class="badge accent">v%s</span>' % old, '<span class="badge accent">v%s</span>' % new, 1); d.rep('version: "%s",' % old, 'version: "%s",' % new, 1); contador(d, n)
        cambia(s, cache + old, cache + new, 2); s.rep('ANEST_CFG.version === "%s"' % old, 'ANEST_CFG.version === "%s"' % new, 1)
        s.rep("    return res;\n  };\n", "    t(%s, (function () { %s })());\n    return res;\n  };\n" % (js("%d. %s" % (m, titulo)), CUERPO % COND["img"]), 1)
    elif app == "receta":
        d.rep('<span class="spec-pill">v%s</span>' % old, '<span class="spec-pill">v%s</span>' % new, 1); contador(d, n)
        s.rep("        const passCount = res.filter((x) => x.pass).length;", "        t(%s, () => { %s });\n        const passCount = res.filter((x) => x.pass).length;" % (js("%d. %s" % (m, titulo)), CUERPO % COND["sin"]), 1)
        w = D("apps/receta/sw.js")
        for x in (d, w):
            x.txt = x.txt.replace("?v=%s" % old, "?v=%s" % new)
    elif app == "ritmo":
        cambia(d, "?v=%s" % old, "?v=%s" % new, 4); d.rep("<b>Ritmo v%s</b>" % old, "<b>Ritmo v%s</b>" % new, 1); contador(d, n)
        a = D("apps/ritmo/app.js"); a.rep("// Ritmo v%s —" % old, "// Ritmo v%s —" % new, 1); a.rep("version: '%s', cacheName: 'ritmo-v%s'" % (old, old), "version: '%s', cacheName: 'ritmo-v%s'" % (new, new), 1)
        cambia(s, "ritmo-v%s" % old, "ritmo-v%s" % new, 2); s.rep("RITMO_CFG.version === '%s'" % old, "RITMO_CFG.version === '%s'" % new, 1)
        u = "  t('%d. v2.0 Este autodiagnóstico: el número que se anuncia es el que corre'" % n
        s.rep(u, "  t('%d. %s', () => { %s });\n\n" % (n, titulo, (CUERPO % COND["sin"]).replace("'link[rel=\"apple-touch-icon\"]'", "'link[rel=\"apple-touch-icon\"]'")) + u.replace("'%d." % n, "'%d." % m), 1)
        w = D("apps/ritmo/sw.js"); w.rep("const V = '?v=%s';" % old, "const V = '?v=%s';" % new, 1); w.rep("Service Worker de Ritmo v%s" % old, "Service Worker de Ritmo v%s" % new, 1)
    else:  # enarm, usmle, mir
        corto = nombre.split(" ")[0]
        d.rep('id: "%s", version: "%s", cacheName: "%s%s",' % (app, old, cache, old), 'id: "%s", version: "%s", cacheName: "%s%s",' % (app, new, cache, new), 1)
        d.rep("tests: %d," % n, "tests: %d," % m, 1); contador(d, n)
        d.rep('<span id="about-ver">v%s</span>' % old, '<span id="about-ver">v%s</span>' % new, 1); d.rep('<div class="app-foot">%s Assist v%s ·' % (corto, old), '<div class="app-foot">%s Assist v%s ·' % (corto, new), 1)
        uno(d, r'id="ver-pill">v[\d.]+</span>', 'id="ver-pill">v%s</span>' % new)  # ENARM decía v1.14 desde hace nueve versiones
        ult = '        await t("%d. Sin diálogos nativos y contador' % n
        s.rep(ult, "        await t(%s, () => { %s });\n" % (js("%d. %s" % (n, titulo)), CUERPO % COND["simbolo"]) + ult.replace('"%d.' % n, '"%d.' % m), 1)
        s.txt = s.txt.replace("return /v%s/.test(pie)" % old.replace(".", "\\."), "return /v%s/.test(pie)" % new.replace(".", "\\."))
        r = D("README.md"); r.rep("%s v%s (%d pruebas," % (nombre, old, n), "%s v%s (%d pruebas," % (nombre, new, m), 1)
    if app == "ritmo":
        r = D("README.md"); r.rep("Ritmo v%s (%d pruebas" % (old, n), "Ritmo v%s (%d pruebas" % (new, m), 1)
    sw(app, nombre, cache, old, new); cache_en_pruebas(cache, old, new); tarjeta(app, old, new, n); fila(app, nombre, old, new, n)
    if app in A or app == "receta":  # la prueba «Estilo «Suave»» vigilaba la paleta anterior (#b7862c en claro)
        k = s.txt.count('gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c")')
        assert k == (1 if app in A else k), (app, "prueba de la paleta", k)
        s.txt = s.txt.replace('gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c")', 'gold === "#d6a540"')
        s.txt = re.sub(r"(botones en píldora) sin cambiar la paleta \((v[\d.]+)\)", r"\1 con el oro único de la Marca 2.0 (\2)", s.txt)
    print("   %-8s v%s -> v%s · %d -> %d pruebas" % (app, old, new, n, m))
    return old, new, n, m


def pruebas_e2e(r):
    e = D("pruebas/e2e_ra.cjs")
    for app, nom in (("enarm", "ENARM"), ("usmle", "USMLE"), ("mir", "MIR")):
        o, w, n, m = r[app]
        for a, b in (("%s v%s: autodiagnóstico %d/%d" % (nom, o, n, n), "%s v%s: autodiagnóstico %d/%d" % (nom, w, m, m)), ("%s v%s · autodiagnóstico %d/%d" % (nom, o, n, n), "%s v%s · autodiagnóstico %d/%d" % (nom, w, m, m)),
                     ("ok('%s v%s: caché" % (nom, o), "ok('%s v%s: caché" % (nom, w)), ("ok('%s v%s abre" % (nom, o), "ok('%s v%s abre" % (nom, w)), ("%s Assist v%s," % (nom, o), "%s Assist v%s," % (nom, w))):
            e.txt = e.txt.replace(a, b)
        var = {"enarm": "enSelf", "usmle": "usSelf", "mir": "mirSelf"}[app]
        e.rep("%s === '%d/%d'" % (var, n + 1, n + 1), "%s === '%d/%d'" % (var, m + 1, m + 1), 1)
    o, w, n, m = r["ritmo"]
    e.txt = e.txt.replace("Ritmo v%s" % o, "Ritmo v%s" % w).replace("%d/%d pruebas (lo demás" % (n, n), "%d/%d pruebas (lo demás" % (m, m)).replace("pasa %d/%d pruebas" % (n, n), "pasa %d/%d pruebas" % (m, m))
    e.rep("r.self === '%d/%d'" % (n, n), "r.self === '%d/%d'" % (m, m), 1)
    for f in ("pruebas/ritmo-sw.test.cjs",):
        cambia(D(f), "?v=%s" % o, "?v=%s" % w)
    o, w, n, m = r["receta"]
    e.txt = e.txt.replace("%d/%d pruebas (Consultorio Lite" % (n, n), "%d/%d pruebas (Consultorio Lite" % (m, m)); cambia(e, "%d\\/%d pruebas aprobadas" % (n, n), "%d\\/%d pruebas aprobadas" % (m, m))
    e.txt = re.sub(r"ok\('Recetario v%s: (\d+) plantillas" % re.escape(o), r"ok('Recetario v%s: \1 plantillas" % w, e.txt)
    i = D("pruebas/e2e_inicio_acceso_planes.cjs")
    i.txt = i.txt.replace("ENARM Assist v%s" % r["enarm"][0], "ENARM Assist v%s" % r["enarm"][1]).replace("ENARM v%s mantiene" % r["enarm"][0], "ENARM v%s mantiene" % r["enarm"][1])


def hub():
    h = D("index.html"); old = re.search(r'<span class="ver-pill">v([\d.]+)</span>', h.txt).group(1); new = sube(old)
    h.txt = h.txt.replace('<span class="ver-pill">v%s</span>' % old, '<span class="ver-pill">v%s</span>' % new); uno(h, r'<span class="foot-ver">v%s</span>' % re.escape(old), '<span class="foot-ver">v%s</span>' % new)
    w = D("sw.js"); cambia(w, "resident-assist-hub-v" + old, "resident-assist-hub-v" + new)
    w.rep('"./icon.svg", "./img/tyo.svg",', '"./icon.svg", "./icon-180.png", "./favicon.ico", "./img/tyo.svg", "./img/pantallas/hub-oscuro.webp", "./img/pantallas/hub-claro.webp", "./img/pantallas/mg-oscuro.webp", "./img/pantallas/mg-claro.webp",', 1)
    for f in sorted(os.listdir(os.path.join(ROOT, "pruebas"))):
        if f.endswith(".cjs"):
            d = D("pruebas/" + f)
            d.txt = d.txt.replace("resident-assist-hub-v" + old, "resident-assist-hub-v" + new).replace("Hub v" + old, "Hub v" + new).replace("Hub: la caché v" + old, "Hub: la caché v" + new).replace("/v%s/" % old.replace(".", "\\."), "/v%s/" % new.replace(".", "\\.")).replace("'v%s'" % old, "'v%s'" % new).replace("/ v%s sin" % old, "/ v%s sin" % new)
    r = D("README.md"); r.rep("— v" + old, "— v" + new, 1); r.rep("Hub v%s («Guardia primero»" % old, "Hub v%s («Guardia primero»" % new, 1)
    c = D("CLAUDE.md"); c.rep("- **Hub v%s (raíz `main`):**" % old, "- **Hub v%s (raíz `main`):**" % new, 1)
    print("   hub      v%s -> v%s" % (old, new))


def huellas_receta():
    """El sw.js del Recetario puede llevar la huella de sus archivos (v1.64 en adelante): se vuelve a calcular."""
    w = D("apps/receta/sw.js")
    for f in ("catalogo.js", "plantillas.js", "selftest.js"):
        txt = DOCS["apps/receta/" + f].txt if "apps/receta/" + f in DOCS else io.open(os.path.join(ROOT, "apps/receta", f), encoding="utf-8", newline="").read().replace("\r\n", "\n")
        w.txt = re.sub(r"(%s )[0-9a-f]{12}\b" % re.escape(f), lambda m: m.group(1) + hashlib.sha256(txt.encode("utf-8")).hexdigest()[:12], w.txt)


if __name__ == "__main__":
    for app in TODAS:
        imagen(app)
    res = {app: version(app) for app in TODAS if app != "study"}
    pruebas_e2e(res); hub(); huellas_receta()
    # El plan tiene renglones con saltos distintos: se edita por bytes
    f = os.path.join(ROOT, "docs/Resident-Assist-plan.md"); b = io.open(f, "rb").read()
    for app, c in (("ritmo", "ritmo-v"), ("enarm", "enarm-v"), ("usmle", "usmle-v"), ("mir", "mir-v")):
        o, w, n, m = res[app]; x = re.compile(("\\| v%s \\(%d pruebas(,| más integridad,) caché `%s%s`\\)" % (re.escape(o), n, c, re.escape(o))).encode("utf-8"))
        assert len(x.findall(b)) == 1, (app, "tabla del plan"); b = x.sub(lambda q: ("| v%s (%d pruebas" % (w, m)).encode("utf-8") + q.group(1) + (" caché `%s%s`)" % (c, w)).encode("utf-8"), b)
    guardar = [d for d in DOCS.values() if d.txt != (io.open(os.path.join(ROOT, d.rel), encoding="utf-8", newline="").read().replace("\r\n", "\n"))]
    for d in guardar:
        d.save()
    io.open(f, "wb").write(b)
    print("Listo: %d archivos." % (len(guardar) + 1))
