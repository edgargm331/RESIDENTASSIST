# -*- coding: utf-8 -*-
"""Lote de accesibilidad 2 (20 dic 2026): los campos sin nombre que NO se ven al abrir (otras pestañas, hojas y modales).
Los mide la métrica nueva `camposOcultosSinEtiqueta` de pruebas/accesibilidad.cjs: 57 campos y 1 botón en 15 páginas.
Solo para lector de pantalla (VoiceOver): sin cambios visuales ni clínicos y sin claves nuevas.
  · 9 apps de plantilla A: la nota (#nota-output) y la propuesta de la IA (#ai-diff-proposed); MG además su buscador de
    plantillas (#mg-tpl-q). Radio: el borrador del informe (#radio-informe-input).
  · Psiq: los 21 reactivos de CIWA-Ar (10) y COWS (11), que VoiceOver leía solo como el puntaje («0»), reciben el nombre
    de su reactivo (el mismo texto que ya se ve a su lado); y la nota.
  · Geri: la nota. Urg: nota NOM-004, SBAR, buscador y filtro del historial, selector de ficha y el botón de basura de la
    ficha (solo ícono). TyO: buscador de clasificaciones y nota.
  · Ritmo: los campos de nombre de sus hojas (actividad, rutina y escena).
  · Hub v0.38: buscadores de CIE-10, CIE-9-MC, CNIS y evidencia.
No se tocan los campos ocultos a propósito para el lector (aria-hidden: el selector de sexo detrás de los botones M/F, los
selectores de TyO detrás de sus chips) ni los «Importar respaldo» de tipo archivo, que se abren con su botón visible; la
auditoría tampoco los cuenta. Study queda fuera (lo trabaja Astra) y el Recetario también: sus 9 campos van en su propia
versión, porque otra sesión está ampliando sus plantillas (plantillas.js v1.24). Anest no tenía ninguno.
Cada app: versión visible, CACHE_NAME, contador de pruebas, +1 prueba, tarjeta del Hub, e2e y CLAUDE.md.
Guarda todo al final y solo si todos los reemplazos cuadran.

Uso:  python herramientas/parches/patch_accesibilidad_lote2.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

DOCS = {}


def D(rel):
    """Un solo Doc por archivo durante toda la corrida (el Hub, el e2e y CLAUDE.md los tocan varias apps)."""
    if rel not in DOCS:
        DOCS[rel] = Doc(rel)
    return DOCS[rel]


def js(s):
    return json.dumps(s, ensure_ascii=False)


def attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def etiquetar(d, campos):
    """Agrega aria-label justo después del id, en la apertura exacta de cada campo (una coincidencia)."""
    for apertura, cid, etiqueta in campos:
        ancla = 'id="%s"' % cid
        assert apertura.count(ancla) == 1 and "aria-label" not in apertura, (d.rel, cid)
        d.rep(apertura, apertura.replace(ancla, '%s aria-label="%s"' % (ancla, attr(etiqueta)), 1), 1)


def mapa(campos):
    return {cid: etiqueta for _, cid, etiqueta in campos}


TITULO = "v%s Accesibilidad: %s nombre para lector de pantalla (%s al abrir)"


def titulo(v, que_verbo):
    return TITULO % (v, que_verbo, "no se ve" if que_verbo.endswith(" tiene") else "no se ven")
QJ_VIEJO = " + buscador rápido con nombre para lector de pantalla [`aria-label` en `#quick-jump-input`, v%s]"
QJ_NUEVO = " + nombre para lector de pantalla [`aria-label`] en el buscador rápido (v%s) y en %s (v%s)"

NOTA = "Nota clínica generada"
C_NOTA = ('<textarea id="nota-output" class="nota-output" placeholder="', "nota-output", NOTA)
C_PROP = ('<textarea id="ai-diff-proposed" class="nota-output" style="min-height:220px">', "ai-diff-proposed", "Propuesta de la IA")
NOTA_PROP = ("la nota y la propuesta de la IA", "tienen")

# app: (Nombre, versión, pruebas, campos, (qué, verbo))
PLANTILLA_A = {
    "mg": ("MG", "1.23", 159, [C_NOTA, C_PROP, ('<input type="search" id="mg-tpl-q" placeholder="', "mg-tpl-q", "Buscar plantilla por padecimiento, fármaco o CIE-10")],
           ("la nota, la propuesta de la IA y el buscador de plantillas", "tienen")),
    "gyo": ("GyO", "1.32", 95, [C_NOTA, C_PROP], NOTA_PROP),
    "mi": ("MI", "1.32", 96, [C_NOTA, C_PROP], NOTA_PROP),
    "pedi": ("Pedi", "1.36", 98, [C_NOTA, C_PROP], NOTA_PROP),
    "cx": ("Cx", "1.32", 89, [C_NOTA, C_PROP], NOTA_PROP),
    "orl": ("ORL", "1.27", 104, [C_NOTA, C_PROP], NOTA_PROP),
    "oftalmo": ("Oftalmo", "1.26", 101, [C_NOTA, C_PROP], NOTA_PROP),
    "radio": ("Radio", "1.22", 83, [('<textarea id="radio-informe-input" rows="8" placeholder="', "radio-informe-input", "Borrador del informe radiológico")],
              ("el borrador del informe", "tiene")),
    "derma": ("Derma", "1.19", 106, [C_NOTA, C_PROP], NOTA_PROP),
    "uci": ("UCI", "1.20", 106, [C_NOTA, C_PROP], NOTA_PROP),
}


def prueba_arreglo(titulo, campos):
    return '''          [%s, () => {
            const esperado = %s;
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }]
''' % (js(titulo), js(mapa(campos)))


def al_final_del_arreglo(s, app, bloque):
    ms = list(re.finditer(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt))
    assert len(ms) == 1, (app, "final del arreglo de pruebas", len(ms))
    m = ms[0]
    s.txt = s.txt[:m.start()] + "}],\n" + bloque + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]


def tarjeta_hub(app, old, new, n_old, n_new):
    h = D("index.html")
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new, 1)
    assert nb != blk and ('version: "v%s"' % new) in nb and ('"%d pruebas"' % n_new) in nb, (app, "tarjeta del Hub")
    h.txt = h.txt[:i] + nb + h.txt[j:]


def fila_claude(app, nombre, old, new, n_old, n_new, que, qj=True, ancla=None, extra=None):
    cl = D("CLAUDE.md")
    fila = re.search(r"^\| %s \| %s \| v%s \| %d \|.*\) \|$" % (re.escape(app), re.escape(nombre), re.escape(old), n_old), cl.txt, re.M)
    assert fila, app + ": fila de CLAUDE.md"
    linea = fila.group(0)
    nueva = linea.replace("| v%s | %d |" % (old, n_old), "| v%s | %d |" % (new, n_new), 1)
    if qj:  # junta la nota del lote 1 (buscador rápido) con la de este lote
        assert nueva.count(QJ_VIEJO % old) == 1, (app, "nota del lote 1 en CLAUDE.md")
        nueva = nueva.replace(QJ_VIEJO % old, QJ_NUEVO % (old, que, new), 1)
    elif ancla:
        assert nueva.count(ancla) == 1, (app, "ancla en CLAUDE.md")
        nueva = nueva.replace(ancla, ancla + extra, 1)
    else:
        nueva = nueva[:-len(") |")] + extra + ") |"
    cl.txt = cl.txt.replace(linea, nueva, 1)


def e2e_cache(app, old, new):
    e = D("pruebas/e2e_ra.cjs")
    a, b = "'%s-assist-v%s'" % (app, old), "'%s-assist-v%s'" % (app, new)
    assert e.txt.count(a) >= 1, a
    e.txt = e.txt.replace(a, b)


def sw(app, reps):
    w = D("apps/%s/sw.js" % app)
    for a, b, k in reps:
        w.rep(a, b, k)


def parchar_a(app):
    nombre, old, n_old, campos, (que, verbo) = PLANTILLA_A[app]
    new, n_new = siguiente(old), n_old + 1
    d = D("apps/%s/index.html" % app)
    d.rep("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new), 3)
    t, k = re.subn(r'(<span class="spec-pill">(?:<span class="pill-pre">[^<]*</span>)?(?:[A-Za-z]+ · )?)v%s</span>' % re.escape(old), r"\g<1>v%s</span>" % new, d.txt)
    assert k == 1, (app, "pastilla", k)
    d.txt = t
    d.rep('version: "%s", prefix:' % old, 'version: "%s", prefix:' % new, 1)
    d.rep("(%d pruebas)" % n_old, "(%d pruebas)" % n_new, 1)
    t, k = re.subn(r"pruebas \(%d\)" % n_old, "pruebas (%d)" % n_new, d.txt)
    assert k >= 1, (app, "botón de pruebas")
    d.txt = t
    etiquetar(d, campos)

    s = D("apps/%s/selftest.js" % app)
    if app == "oftalmo":  # su prueba de versión fija
        s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1)
        s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1)
        assert s.txt.count('indexOf("v%s")' % old) == 2
        s.txt = s.txt.replace('indexOf("v%s")' % old, 'indexOf("v%s")' % new)
    al_final_del_arreglo(s, app, prueba_arreglo(titulo(new, que + " " + verbo), campos))

    sw(app, [('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1),
             ("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new), 1)])
    e2e_cache(app, old, new)
    tarjeta_hub(app, old, new, n_old, n_new)
    fila_claude(app, nombre + " Assist", old, new, n_old, n_new, que)
    print("   ", app, old, "->", new, "·", n_old, "->", n_new, "·", len(campos), "campo(s)")


# ---------- Psiq (plantilla B) ----------
def parchar_psiq():
    old, new, n_old, n_new = "1.28", "1.29", 84, 85
    d = D("apps/psiq/index.html")
    for a, b, k in [("Psiq Assist v1.28", "Psiq Assist v1.29", 2),
                    ('<span class="pill-pre">PSIQ · </span>v1.28</span>', '<span class="pill-pre">PSIQ · </span>v1.29</span>', 1),
                    ("Ejecutar 84 pruebas determinísticas", "Ejecutar 85 pruebas determinísticas", 1),
                    ("<h4>4. Suite de 84 Pruebas Determinísticas</h4>", "<h4>4. Suite de 85 Pruebas Determinísticas</h4>", 1)]:
        d.rep(a, b, k)
    etiquetar(d, [('<textarea class="nota-output" id="nota-output" style="margin-top:12px;"', "nota-output", NOTA)])
    # Cada reactivo de CIWA-Ar y COWS: el select lleva el mismo texto del reactivo que ya se ve a su lado.
    d.rep('''<span class="select-wrap" style="width:92px;"><select data-ciwa-idx="' + idx + '">' + opts.join("") + '</select>''',
          '''<span class="select-wrap" style="width:92px;"><select data-ciwa-idx="' + idx + '" aria-label="' + escapeHtml(it.label) + '">' + opts.join("") + '</select>''', 1)
    d.rep('''<span class="select-wrap"><select data-cows-idx="' + idx + '">' + opts + '</select>''',
          '''<span class="select-wrap"><select data-cows-idx="' + idx + '" aria-label="' + escapeHtml(it.label) + '">' + opts + '</select>''', 1)

    s = D("apps/psiq/selftest.js")
    al_final_del_arreglo(s, "psiq", '''          [%s, () => {
            const nombrado = (sel) => { const fila = sel.closest(".scale-row"); const q = fila && fila.querySelector(".scale-q"); return !!q && q.textContent.trim().length > 2 && sel.getAttribute("aria-label") === q.textContent; };
            const ciwa = [...document.querySelectorAll("#ciwa-items select")], cows = [...document.querySelectorAll("#cows-items select")];
            const nota = document.getElementById("nota-output");
            return ciwa.length === 10 && cows.length === 11 && ciwa.every(nombrado) && cows.every(nombrado) && !!nota && nota.getAttribute("aria-label") === %s;
          }]
''' % (js(titulo(new, "los 21 reactivos de CIWA-Ar y COWS (el nombre del reactivo, no solo el puntaje) y la nota tienen")), js(NOTA)))
    sw("psiq", [('const CACHE_NAME = "psiq-assist-v1.28";', 'const CACHE_NAME = "psiq-assist-v1.29";', 1), ("Psiq Assist v1.28", "Psiq Assist v1.29", 1)])
    e2e_cache("psiq", old, new)
    tarjeta_hub("psiq", old, new, n_old, n_new)
    fila_claude("psiq", "Psiq Assist", old, new, n_old, n_new, "los 21 reactivos de CIWA-Ar y COWS y la nota")
    print("    psiq 1.28 -> 1.29 · 84 -> 85 · 22 campos")


# ---------- Geri (plantilla D) ----------
def parchar_geri():
    old, new, n_old, n_new = "1.29", "1.30", 88, 89
    d = D("apps/geri/index.html")
    for a, b, k in [("Geri Assist v1.29", "Geri Assist v1.30", 2),
                    ('<span class="pill-pre">GERI · </span>v1.29</span>', '<span class="pill-pre">GERI · </span>v1.30</span>', 1),
                    ("Autodiagnóstico Clínico Determinístico (88 pruebas)", "Autodiagnóstico Clínico Determinístico (89 pruebas)", 1),
                    ("Ejecutar 88 pruebas determinísticas", "Ejecutar 89 pruebas determinísticas", 1)]:
        d.rep(a, b, k)
    campos = [('<textarea id="nota-output" class="nota-output" placeholder="', "nota-output", NOTA)]
    etiquetar(d, campos)
    al_final_del_arreglo(D("apps/geri/selftest.js"), "geri", prueba_arreglo(titulo(new, "la nota tiene"), campos))
    sw("geri", [('const CACHE_NAME = "geri-assist-v1.29";', 'const CACHE_NAME = "geri-assist-v1.30";', 1), ("Geri Assist v1.29", "Geri Assist v1.30", 1)])
    e2e_cache("geri", old, new)
    tarjeta_hub("geri", old, new, n_old, n_new)
    fila_claude("geri", "Geri Assist", old, new, n_old, n_new, "la nota")
    print("    geri 1.29 -> 1.30 · 88 -> 89 · 1 campo")


# ---------- Urg (plantilla C, ES5) ----------
URG = [('<textarea id="note-final-text" rows="16"', "note-final-text", "Nota NOM-004 completa"),
       ('<textarea id="sbar-output" rows="10"', "sbar-output", "Entrega de guardia SBAR"),
       ('<input type="text" id="hist-search" placeholder="Filtrar historial', "hist-search", "Filtrar historial por tipo o diagnóstico"),
       ('<select id="hist-filter">', "hist-filter", "Tipo de registro del historial"),
       ('<select id="ficha-select"></select>', "ficha-select", "Ficha activa"),
       ('<button type="button" class="btn btn-danger btn-sm" id="btn-ficha-del">', "btn-ficha-del", "Eliminar ficha")]


def parchar_urg():
    old, new, n_old, n_new = "1.27", "1.28", 91, 92
    d = D("apps/urg/index.html")
    for a, b, k in [("Urg Assist v1.27", "Urg Assist v1.28", 2),
                    ('<span class="ver-chip">Urg v1.27</span>', '<span class="ver-chip">Urg v1.28</span>', 1),
                    ("Autodiagnóstico Clínico Determinístico (91 pruebas)", "Autodiagnóstico Clínico Determinístico (92 pruebas)", 1)]:
        d.rep(a, b, k)
    etiquetar(d, URG)
    s = D("apps/urg/selftest.js")
    s.rep("    var passed = results.filter(", '''    check(%s, (function () {
      var esperado = %s;
      return Object.keys(esperado).every(function (id) { var el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
    })());
''' % (js("92. " + titulo(new, "la nota NOM-004, la entrega SBAR, el historial, el selector de ficha y su botón de borrar tienen")), js(mapa(URG))) +
          "    var passed = results.filter(", 1)
    sw("urg", [('const CACHE_NAME = "urg-assist-v1.27";', 'const CACHE_NAME = "urg-assist-v1.28";', 1), ("Urg Assist v1.27", "Urg Assist v1.28", 1)])
    e2e_cache("urg", old, new)
    tarjeta_hub("urg", old, new, n_old, n_new)
    fila_claude("urg", "Urg Assist", old, new, n_old, n_new, "la nota NOM-004, la entrega SBAR, el historial y la ficha (con su botón de borrar)")
    print("    urg 1.27 -> 1.28 · 91 -> 92 · 5 campos + 1 botón")


# ---------- TyO ----------
TYO = [('<input type="text" id="clf-search" placeholder="', "clf-search", "Buscar clasificación por hueso, epónimo o AO/OTA"),
       ('<textarea id="nota-output" class="nota-output hidden" placeholder="', "nota-output", "Nota NOM-004 generada")]


def parchar_tyo():
    old, new, n_old, n_new = "82", "83", 112, 113
    d = D("apps/tyo/index.html")
    for a, b, k in [('<span id="foot-version">v82 Intuitiva</span>', '<span id="foot-version">v83 Intuitiva</span>', 1),
                    ('<h3 id="cfg-title">Ajustes <span class="ver-chip">v82</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v83</span></h3>', 1),
                    ('      version: "82",\n      versionLabel: "v82 Intuitiva",', '      version: "83",\n      versionLabel: "v83 Intuitiva",', 1),
                    ("Autodiagnóstico determinístico (112 pruebas)", "Autodiagnóstico determinístico (113 pruebas)", 1),
                    ("Ejecutar pruebas (112)", "Ejecutar pruebas (113)", 1)]:
        d.rep(a, b, k)
    etiquetar(d, TYO)
    s = D("apps/tyo/selftest.js")
    s.rep("        const passed = tests.filter((t) => t.ok).length;", '''        addTest(%s,
          (() => { const esperado = %s; return Object.keys(esperado).every((id) => { const el = $(id); return !!el && el.getAttribute("aria-label") === esperado[id]; }); })(),
          "aria-label en #clf-search y #nota-output");

''' % (js("113. " + titulo("83", "el buscador de clasificaciones y la nota tienen")), js(mapa(TYO))) +
          "        const passed = tests.filter((t) => t.ok).length;", 1)
    sw("tyo", [('const CACHE_NAME = "tyo-assist-v82";', 'const CACHE_NAME = "tyo-assist-v83";', 1), ("para TyO Assist (v82)", "para TyO Assist (v83)", 1)])
    e2e_cache("tyo", old, new)
    tarjeta_hub("tyo", old, new, n_old, n_new)
    fila_claude("tyo", "TyO Assist", old, new, n_old, n_new, "el buscador de clasificaciones y la nota")
    print("    tyo 82 -> 83 · 112 -> 113 · 2 campos")


# ---------- Ritmo ----------
RITMO = [('<input id="fTitle" class="input-field"', "fTitle", "Nombre de la actividad"),
         ('<input id="rName" class="input-field"', "rName", "Nombre de la rutina"),
         ('<input id="sName" class="input-field"', "sName", "Nombre de la escena")]


def parchar_ritmo():
    d = D("apps/ritmo/index.html")
    d.rep("<b>Ritmo v1.2</b>", "<b>Ritmo v1.3</b>", 1)
    d.rep("Autodiagnóstico (19 pruebas)", "Autodiagnóstico (20 pruebas)", 1)
    etiquetar(d, RITMO)
    a = D("apps/ritmo/app.js")
    a.rep("// Ritmo v1.2 — integrado", "// Ritmo v1.3 — integrado", 1)
    a.rep("const RITMO_CFG = { version: '1.2', cacheName: 'ritmo-v1.2' };", "const RITMO_CFG = { version: '1.3', cacheName: 'ritmo-v1.3' };", 1)
    a.rep("t('01. RITMO_CFG.cacheName === \"ritmo-v1.2\"', () => RITMO_CFG.cacheName === 'ritmo-v1.2' && RITMO_CFG.version === '1.2');",
          "t('01. RITMO_CFG.cacheName === \"ritmo-v1.3\"', () => RITMO_CFG.cacheName === 'ritmo-v1.3' && RITMO_CFG.version === '1.3');", 1)
    a.rep("// ---------- Autodiagnóstico determinístico (19 pruebas) ----------", "// ---------- Autodiagnóstico determinístico (20 pruebas) ----------", 1)
    a.rep("\n  const results = [];\n  for (const [name, fn] of tests) {", '''
  t(%s, () => {
    const esperado = %s;
    return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute('aria-label') === esperado[id]; });
  });

  const results = [];
  for (const [name, fn] of tests) {''' % (js("20. " + titulo("1.3", "los campos de nombre de sus hojas (actividad, rutina y escena) tienen")), js(mapa(RITMO))), 1)
    sw("ritmo", [("const CACHE = 'ritmo-v1.2';", "const CACHE = 'ritmo-v1.3';", 1)])
    e = D("pruebas/e2e_ra.cjs")
    e.rep("Ritmo v1.2 abre con caches ritmo-v1.2, lee MG/Rol y pasa 19/19 pruebas", "Ritmo v1.3 abre con caches ritmo-v1.3, lee MG/Rol y pasa 20/20 pruebas", 1)
    e.rep("'ritmo-v1.2'", "'ritmo-v1.3'", 2)
    e.rep("r.self === '19/19'", "r.self === '20/20'", 1)
    tarjeta_hub("ritmo", "1.2", "1.3", 19, 20)
    fila_claude("ritmo", "Ritmo", "1.2", "1.3", 19, 20, None, qj=False,
                extra="; también los campos de nombre de esas hojas [`aria-label`, v1.3]")
    print("    ritmo 1.2 -> 1.3 · 19 -> 20 · 3 campos")


# ---------- Hub ----------
HUB = [('<input type="text" id="cie10-search" placeholder="', "cie10-search", "Buscar diagnóstico CIE-10 por nombre, código o sigla"),
       ('<input type="text" id="dgis-cie9-q" placeholder="', "dgis-cie9-q", "Buscar procedimiento CIE-9-MC por nombre o código"),
       ('<input type="text" id="dgis-cnis-q" placeholder="', "dgis-cnis-q", "Buscar medicamento del CNIS por principio activo o clave"),
       ('<input type="text" id="f4-rag-q" placeholder="', "f4-rag-q", "Buscar evidencia en los temas aprobados de Study")]


def parchar_hub():
    d = D("index.html")
    d.rep('<span class="ver-pill">v0.37</span>', '<span class="ver-pill">v0.38</span>', 1)
    d.rep('font-size:13px;color:var(--gold-text)">v0.37</span>', 'font-size:13px;color:var(--gold-text)">v0.38</span>', 1)
    etiquetar(d, HUB)
    sw_hub = D("sw.js")
    sw_hub.rep('const CACHE_NAME = "resident-assist-hub-v0.37";', 'const CACHE_NAME = "resident-assist-hub-v0.38";', 1)
    e = D("pruebas/e2e_ra.cjs")
    e.rep("resident-assist-hub-v0.37", "resident-assist-hub-v0.38", 2)
    e.rep("Hub v0.37", "Hub v0.38", 1)
    e.rep("v0\\.37", "v0\\.38", 1)
    e.rep("caché v0.37", "caché v0.38", 1)
    h = D("pruebas/e2e_hub_v029.cjs")
    h.rep("    ok('Hub v0.37 carga RASheet",
          "    ok('Hub v0.38: los buscadores de CIE-10, CIE-9-MC, CNIS y evidencia tienen nombre para lector de pantalla', await p.evaluate((esperado) => "
          "Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute('aria-label') === esperado[id]; }), %s));\n"
          "    ok('Hub v0.37 carga RASheet" % js(mapa(HUB)), 1)
    h.rep("Hub v0.37 en 390 px", "Hub v0.38 en 390 px", 1)
    h.rep("Hub v0.37 carga RASheet", "Hub v0.38 carga RASheet", 1)
    h.rep("'v0.37'", "'v0.38'", 1)
    i = D("pruebas/e2e_inicio_acceso_planes.cjs")
    i.rep("Hub v0.37", "Hub v0.38", 3)
    i.rep("/ v0.37 sin", "/ v0.38 sin", 1)
    r = D("README.md")
    r.rep("— v0.37", "— v0.38", 1)
    r.rep("Hub v0.37 («Guardia primero»", "Hub v0.38 («Guardia primero»", 1)
    c = D("CLAUDE.md")
    c.rep("- **Hub v0.37 (raíz `main`):**", "- **Hub v0.38 (raíz `main`):**", 1)
    c.rep("+ buscador `#global-search` con nombre para lector de pantalla [`aria-label`, v0.37]",
          "+ buscadores con nombre para lector de pantalla [`aria-label`: `#global-search` v0.37; CIE-10, CIE-9-MC, CNIS y evidencia v0.38]", 1)
    print("    hub 0.37 -> 0.38 · 4 campos")


for app in PLANTILLA_A:
    parchar_a(app)
parchar_psiq()
parchar_geri()
parchar_urg()
parchar_tyo()
parchar_ritmo()
parchar_hub()
for doc in DOCS.values():
    doc.save()
print("Listo: %d archivos." % len(DOCS))
