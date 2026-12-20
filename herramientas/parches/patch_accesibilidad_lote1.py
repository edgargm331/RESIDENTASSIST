# -*- coding: utf-8 -*-
"""Lote de accesibilidad 1 (20 dic 2026): los 24 hallazgos de pruebas/accesibilidad.cjs (línea base del 20 dic) en 17 páginas.
Un solo cambio por app, para lector de pantalla (VoiceOver), sin cambios visuales ni clínicos y sin claves nuevas:
  · 14 apps: el buscador rápido (#quick-jump-input) recibe aria-label con lo que busca (su placeholder, sin los ejemplos).
  · Anest: sus 91 etiquetas visibles «<div class="field"><label>…» (ficha, ajustes y todas las calculadoras) quedan
    enlazadas a su campo con label for; la auditoría solo veía las 4 de «Pesos e Inducción», abiertas al inicio.
  · Ritmo: sus 5 hojas <dialog> se nombran con aria-labelledby a su título (dos títulos reciben id).
  · Hub v0.37: el buscador #global-search recibe aria-label.
Cada app: versión visible, CACHE_NAME, contador de pruebas, +1 prueba, tarjeta del Hub, e2e y CLAUDE.md (mismo método que
patch_fase_d_hc_a.py y _b.py).

Uso:  python herramientas/parches/patch_accesibilidad_lote1.py              (las 17)
      RA_ONLY_APP=orl python herramientas/parches/patch_accesibilidad_lote1.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

SOLO = os.environ.get("RA_ONLY_APP")


def js(s):
    return json.dumps(s, ensure_ascii=False)


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


# app: (Nombre, versión, pruebas, etiqueta del buscador)
PLANTILLA_A = {
    "mg": ("MG", "1.22", 158, "Buscar escala, protocolo, dosis o nota"),
    "gyo": ("GyO", "1.31", 94, "Buscar escala, protocolo o nota"),
    "mi": ("MI", "1.31", 95, "Buscar fórmula, protocolo o nota"),
    "pedi": ("Pedi", "1.35", 97, "Buscar dosis, escala o nota"),
    "cx": ("Cx", "1.31", 88, "Buscar escala, protocolo o nota"),
    "orl": ("ORL", "1.26", 103, "Buscar escala, tema, dosis o nota"),
    "oftalmo": ("Oftalmo", "1.25", 100, "Buscar tema, escala, dosis o nota"),
    "radio": ("Radio", "1.21", 82, "Buscar RADS, contraste, Fleischner o Rx"),
    "derma": ("Derma", "1.18", 105, "Buscar escala, tema, dosis o nota"),
    "uci": ("UCI", "1.19", 105, "Buscar escala, tema, infusión o nota"),
}
OTRAS = {
    "psiq": ("Psiq", "1.27", 83, "Buscar escala, urgencia, fármaco o protocolo", [
        ("Psiq Assist v1.27", "Psiq Assist v1.28", 2),
        ('<span class="pill-pre">PSIQ · </span>v1.27</span>', '<span class="pill-pre">PSIQ · </span>v1.28</span>', 1),
        ("Ejecutar 83 pruebas determinísticas", "Ejecutar 84 pruebas determinísticas", 1)]),
    "geri": ("Geri", "1.28", 87, "Buscar escala, síndrome, fármaco Beers o nota", [
        ("Geri Assist v1.28", "Geri Assist v1.29", 2),
        ('<span class="pill-pre">GERI · </span>v1.28</span>', '<span class="pill-pre">GERI · </span>v1.29</span>', 1),
        ("Autodiagnóstico Clínico Determinístico (87 pruebas)", "Autodiagnóstico Clínico Determinístico (88 pruebas)", 1),
        ("Ejecutar 87 pruebas determinísticas", "Ejecutar 88 pruebas determinísticas", 1)]),
    "urg": ("Urg", "1.26", 90, "Buscar vasoactivo, SRI, ATLS, ACLS, antídoto, protocolo o nota", [
        ("Urg Assist v1.26", "Urg Assist v1.27", 2),
        ('<span class="ver-chip">Urg v1.26</span>', '<span class="ver-chip">Urg v1.27</span>', 1),
        ("Autodiagnóstico Clínico Determinístico (90 pruebas)", "Autodiagnóstico Clínico Determinístico (91 pruebas)", 1)]),
    "tyo": ("TyO", "81", 111, "Buscar función, dosis, escala o nota", [
        ('<span id="foot-version">v81 Intuitiva</span>', '<span id="foot-version">v82 Intuitiva</span>', 1),
        ('<h3 id="cfg-title">Ajustes <span class="ver-chip">v81</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v82</span></h3>', 1),
        ('      version: "81",\n      versionLabel: "v81 Intuitiva",', '      version: "82",\n      versionLabel: "v82 Intuitiva",', 1),
        ("Autodiagnóstico determinístico (111 pruebas)", "Autodiagnóstico determinístico (112 pruebas)", 1),
        ("Ejecutar pruebas (111)", "Ejecutar pruebas (112)", 1)]),
}
TITULO_QJ = "v%s Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla"
CLAUDE_QJ = " + buscador rápido con nombre para lector de pantalla [`aria-label` en `#quick-jump-input`, v%s]"


def buscador(d, etiqueta):
    d.rep('<input type="text" id="quick-jump-input" placeholder="',
          '<input type="text" id="quick-jump-input" aria-label=%s placeholder="' % js(etiqueta), 1)


def prueba_arreglo(titulo, etiqueta):
    return '''          [%s, () => {
            const q = document.getElementById("quick-jump-input");
            return !!q && q.getAttribute("aria-label") === %s && !!q.getAttribute("placeholder");
          }]
''' % (js(titulo), js(etiqueta))


def al_final_del_arreglo(s, app, bloque):
    ms = list(re.finditer(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt))
    assert len(ms) == 1, (app, "final del arreglo de pruebas", len(ms))
    m = ms[0]
    s.txt = s.txt[:m.start()] + "}],\n" + bloque + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]


def comunes(app, nombre, old, new, n_old, n_new, extra, cache=True):
    """sw.js, tarjeta del Hub, e2e y fila de CLAUDE.md (mismo método de la fase D)."""
    if cache:
        w = Doc("apps/%s/sw.js" % app)
        w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
        w.txt = w.txt.replace("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new))
        w.save()
        e = Doc("pruebas/e2e_ra.cjs")
        a, b = "'%s-assist-v%s'" % (app, old), "'%s-assist-v%s'" % (app, new)
        assert e.txt.count(a) >= 1, a
        e.txt = e.txt.replace(a, b)
        e.save()

    h = Doc("index.html")
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new, 1)
    assert nb != blk and ("v" + new) in nb and ("%d pruebas" % n_new) in nb, app
    h.txt = h.txt[:i] + nb + h.txt[j:]
    h.save()

    cl = Doc("CLAUDE.md")
    fila = re.search(r"^\| %s \| %s \| v%s \| %d \|.*\) \|$" % (re.escape(app), re.escape(nombre), re.escape(old), n_old), cl.txt, re.M)
    assert fila, app + ": fila de CLAUDE.md"
    linea = fila.group(0)
    nueva = linea.replace("| v%s | %d |" % (old, n_old), "| v%s | %d |" % (new, n_new), 1)
    nueva = nueva[:-len(") |")] + extra + ") |"
    cl.txt = cl.txt.replace(linea, nueva, 1)
    cl.save()
    print("   ", app, old, "->", new, "·", n_old, "->", n_new)


def parchar_a(app):
    nombre, old, n_old, etiqueta = PLANTILLA_A[app]
    new, n_new = siguiente(old), n_old + 1
    d = Doc("apps/%s/index.html" % app)
    d.rep("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new), 3)
    t, k = re.subn(r'(<span class="spec-pill">(?:<span class="pill-pre">[^<]*</span>)?(?:[A-Za-z]+ · )?)v%s</span>' % re.escape(old), r"\g<1>v%s</span>" % new, d.txt)
    assert k == 1, (app, "pastilla", k)
    d.txt = t
    d.rep('version: "%s", prefix:' % old, 'version: "%s", prefix:' % new, 1)
    d.rep("(%d pruebas)" % n_old, "(%d pruebas)" % n_new, 1)
    t, k = re.subn(r"pruebas \(%d\)" % n_old, "pruebas (%d)" % n_new, d.txt)
    assert k >= 1, (app, "botón de pruebas")
    d.txt = t
    buscador(d, etiqueta)
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if app == "oftalmo":  # su prueba de versión fija
        s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1)
        s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1)
        assert s.txt.count('indexOf("v%s")' % old) == 2
        s.txt = s.txt.replace('indexOf("v%s")' % old, 'indexOf("v%s")' % new)
    al_final_del_arreglo(s, app, prueba_arreglo(TITULO_QJ % new, etiqueta))
    s.save()
    comunes(app, nombre + " Assist", old, new, n_old, n_new, CLAUDE_QJ % new)


def parchar_otra(app):
    nombre, old, n_old, etiqueta, bump = OTRAS[app]
    new, n_new = siguiente(old), n_old + 1
    d = Doc("apps/%s/index.html" % app)
    for a, b, k in bump:
        d.rep(a, b, k)
    buscador(d, etiqueta)
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if app in ("psiq", "geri"):
        al_final_del_arreglo(s, app, prueba_arreglo(TITULO_QJ % new, etiqueta))
    elif app == "urg":  # ES5
        s.rep("    var passed = results.filter(", '''    check(%s, (function () {
      var q = document.getElementById("quick-jump-input");
      return !!q && q.getAttribute("aria-label") === %s && !!q.getAttribute("placeholder");
    })());
''' % (js("%d. " % n_new + TITULO_QJ % new), js(etiqueta)) + "    var passed = results.filter(", 1)
    else:  # tyo
        s.rep("        const passed = tests.filter((t) => t.ok).length;", '''        addTest(%s,
          (() => { const q = $("quick-jump-input"); return !!q && q.getAttribute("aria-label") === %s && !!q.getAttribute("placeholder"); })(),
          "aria-label en #quick-jump-input");

''' % (js("%d. v%s Accesibilidad: el buscador rápido (#quick-jump-input) tiene nombre para lector de pantalla" % (n_new, new)), js(etiqueta)) +
              "        const passed = tests.filter((t) => t.ok).length;", 1)
    s.save()
    comunes(app, nombre + " Assist", old, new, n_old, n_new, CLAUDE_QJ % new)


def parchar_anest():
    old, new, n_old, n_new = "1.29", "1.30", 98, 99
    d = Doc("apps/anest/index.html")
    for a, b, k in [("Anest Assist v1.29", "Anest Assist v1.30", 4),
                    ('<span class="badge accent">v1.29</span>', '<span class="badge accent">v1.30</span>', 1),
                    ("anest-assist-v1.29", "anest-assist-v1.30", 2),
                    ('version: "1.29",', 'version: "1.30",', 1),
                    ("Autodiagnóstico (98 pru", "Autodiagnóstico (99 pru", 1),
                    ("Pruebas (98)</button>", "Pruebas (99)</button>", 1)]:
        d.rep(a, b, k)
    # Las 91 etiquetas visibles «<div class="field"><label>Texto</label><campo … id="x"» (ficha, ajustes y todas las
    # calculadoras) quedan enlazadas a su campo; la auditoría solo veía las 4 de «Pesos e Inducción» abiertas al inicio.
    t, k = re.subn(r'<div class="field"><label>([^<]*)</label><(input|select|textarea)([^>]*?) id="([^"]+)"',
                   r'<div class="field"><label for="\4">\1</label><\2\3 id="\4"', d.txt)
    assert k == 91, ("anest", "etiquetas", k)
    d.txt = t
    d.save()

    s = Doc("apps/anest/selftest.js")
    s.rep("t(\"01. CACHE_NAME === 'anest-assist-v1.29'\", ANEST_CFG.cacheName === \"anest-assist-v1.29\");",
          "t(\"01. CACHE_NAME === 'anest-assist-v1.30'\", ANEST_CFG.cacheName === \"anest-assist-v1.30\");", 1)
    s.rep('ANEST_CFG.version === "1.29"', 'ANEST_CFG.version === "1.30"', 1)
    s.rep("    return res;\n  };\n  }\n};", '''    t("99. v1.30 Accesibilidad: en la ficha, los ajustes y todas las calculadoras cada etiqueta visible está enlazada a su campo para lector de pantalla", (function () {
      const sueltas = () => [...document.querySelectorAll(".field > label:not([for])")].filter((l) => l.nextElementSibling && /^(INPUT|SELECT|TEXTAREA)$/.test(l.nextElementSibling.tagName)).length;
      const chips = [...document.querySelectorAll("#motor-subnav .chip-btn")];
      const previo = document.querySelector("#motor-subnav .chip-btn.active");
      let malas = sueltas(), pesos = false;
      try {
        chips.forEach((c) => {
          c.click();
          malas += sueltas();
          if (c.dataset.calc === "c-pesos") pesos = ["cp-sexo", "cp-edad", "cp-peso", "cp-talla"].every((id) => {
            const l = document.querySelector('label[for="' + id + '"]');
            return !!l && !!$(id) && l.textContent.trim().length > 1;
          });
        });
      } finally { if (previo) previo.click(); }
      return chips.length > 5 && malas === 0 && pesos;
    })());
''' + "    return res;\n  };\n  }\n};", 1)
    s.save()
    comunes("anest", "Anest Assist", old, new, n_old, n_new,
            " + ficha, ajustes y calculadoras con sus 91 etiquetas enlazadas para lector de pantalla [`label for`, v1.30]")


DIALOGOS = [("actDialog", "actDialogTitle", None), ("routineDialog", "routineDialogTitle", "Guardar día como rutina"),
            ("sceneDialog", "sceneDialogTitle", None), ("confirmDialog", "confirmTitle", None),
            ("monthDialog", "monthDialogTitle", "Calendario mensual")]


def parchar_ritmo():
    d = Doc("apps/ritmo/index.html")
    d.rep("<b>Ritmo v1.1</b>", "<b>Ritmo v1.2</b>", 1)
    d.rep("Autodiagnóstico (18 pruebas)", "Autodiagnóstico (19 pruebas)", 1)
    for dlg, titulo, texto in DIALOGOS:
        d.rep('<dialog id="%s" class="modal">' % dlg, '<dialog id="%s" class="modal" aria-labelledby="%s">' % (dlg, titulo), 1)
        if texto:
            assert d.txt.count('id="%s"' % titulo) == 0, titulo
            d.rep("      <h3>%s</h3>" % texto, '      <h3 id="%s">%s</h3>' % (titulo, texto), 1)
        else:
            assert d.txt.count('id="%s"' % titulo) == 1, titulo
    d.save()

    a = Doc("apps/ritmo/app.js")
    a.rep("// Ritmo v1.1 — integrado", "// Ritmo v1.2 — integrado", 1)
    a.rep("const RITMO_CFG = { version: '1.1', cacheName: 'ritmo-v1.1' };", "const RITMO_CFG = { version: '1.2', cacheName: 'ritmo-v1.2' };", 1)
    a.rep("t('01. RITMO_CFG.cacheName === \"ritmo-v1.1\"', () => RITMO_CFG.cacheName === 'ritmo-v1.1' && RITMO_CFG.version === '1.1');",
          "t('01. RITMO_CFG.cacheName === \"ritmo-v1.2\"', () => RITMO_CFG.cacheName === 'ritmo-v1.2' && RITMO_CFG.version === '1.2');", 1)
    a.rep("// ---------- Autodiagnóstico determinístico (18 pruebas) ----------", "// ---------- Autodiagnóstico determinístico (19 pruebas) ----------", 1)
    a.rep("\n  const results = [];\n  for (const [name, fn] of tests) {", '''
  t('19. v1.2 Accesibilidad: las 5 hojas (dialog) tienen nombre para lector de pantalla (aria-labelledby a su título)', () =>
    ['actDialog', 'routineDialog', 'sceneDialog', 'confirmDialog', 'monthDialog'].every((id) => {
      const d = document.getElementById(id);
      const h = d && document.getElementById(d.getAttribute('aria-labelledby') || '');
      return !!h && d.contains(h) && h.textContent.trim().length > 0;
    }));

  const results = [];
  for (const [name, fn] of tests) {''', 1)
    a.save()

    w = Doc("apps/ritmo/sw.js")
    w.rep("const CACHE = 'ritmo-v1.1';", "const CACHE = 'ritmo-v1.2';", 1)
    w.save()

    e = Doc("pruebas/e2e_ra.cjs")
    e.rep("'ritmo-v1.1'", "'ritmo-v1.2'", 2)
    e.rep("Ritmo v1.1 abre con caches ritmo-v1.1, lee MG/Rol y pasa 18/18 pruebas", "Ritmo v1.2 abre con caches ritmo-v1.2, lee MG/Rol y pasa 19/19 pruebas", 1)
    e.rep("r.self === '18/18'", "r.self === '19/19'", 1)
    e.save()
    comunes("ritmo", "Ritmo", "1.1", "1.2", 18, 19, "; hojas `<dialog>` con nombre para lector de pantalla [`aria-labelledby`, v1.2]", cache=False)


HUB_ETIQUETA = "Buscar especialidad, escala o diagnóstico CIE-10"


def parchar_hub():
    d = Doc("index.html")
    d.rep('<span class="ver-pill">v0.36</span>', '<span class="ver-pill">v0.37</span>', 1)
    d.rep('font-size:13px;color:var(--gold-text)">v0.36</span>', 'font-size:13px;color:var(--gold-text)">v0.37</span>', 1)
    d.rep('<input type="text" id="global-search" placeholder="', '<input type="text" id="global-search" aria-label=%s placeholder="' % js(HUB_ETIQUETA), 1)
    d.save()
    w = Doc("sw.js")
    w.rep('const CACHE_NAME = "resident-assist-hub-v0.36";', 'const CACHE_NAME = "resident-assist-hub-v0.37";', 1)
    w.save()
    e = Doc("pruebas/e2e_ra.cjs")
    e.rep("resident-assist-hub-v0.36", "resident-assist-hub-v0.37", 2)
    e.rep("Hub v0.36", "Hub v0.37", 1)
    e.rep("v0\\.36", "v0\\.37", 1)
    e.rep("caché v0.36", "caché v0.37", 1)
    e.save()
    h = Doc("pruebas/e2e_hub_v029.cjs")
    h.rep("    ok('Hub v0.36 carga RASheet", "    ok('Hub v0.37: el buscador #global-search tiene nombre para lector de pantalla', await p.evaluate(() => { const g = document.getElementById('global-search'); "
          "return !!g && g.getAttribute('aria-label') === %s; }));\n    ok('Hub v0.36 carga RASheet" % ("'" + HUB_ETIQUETA + "'"), 1)
    h.rep("Hub v0.36 en 390 px", "Hub v0.37 en 390 px", 1)
    h.rep("Hub v0.36 carga RASheet", "Hub v0.37 carga RASheet", 1)
    h.rep("'v0.36'", "'v0.37'", 1)
    h.save()
    i = Doc("pruebas/e2e_inicio_acceso_planes.cjs")
    i.rep("Hub v0.36", "Hub v0.37", 3)
    i.rep("/ v0.36 sin", "/ v0.37 sin", 1)
    i.save()
    r = Doc("README.md")
    r.rep("— v0.36", "— v0.37", 1)
    r.rep("Hub v0.36 («Guardia primero»", "Hub v0.37 («Guardia primero»", 1)
    r.save()
    c = Doc("CLAUDE.md")
    c.rep("- **Hub v0.36 (raíz `main`):**", "- **Hub v0.37 (raíz `main`):**", 1)
    c.rep("Plan Consultorio paso 6, fase 1],", "Plan Consultorio paso 6, fase 1] + buscador `#global-search` con nombre para lector de pantalla [`aria-label`, v0.37],", 1)
    c.save()
    print("    hub 0.36 -> 0.37")


for app in PLANTILLA_A:
    if not SOLO or SOLO == app:
        parchar_a(app)
for app in OTRAS:
    if not SOLO or SOLO == app:
        parchar_otra(app)
if not SOLO or SOLO == "anest":
    parchar_anest()
if not SOLO or SOLO == "ritmo":
    parchar_ritmo()
if not SOLO or SOLO == "hub":
    parchar_hub()
