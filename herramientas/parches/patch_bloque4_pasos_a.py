# -*- coding: utf-8 -*-
"""Bloque 4 del Pulido Final (fila 124): flujo guiado del paciente activo en las 9 apps de plantilla A
(ORL, Derma, Oftalmo, GyO, MI, Pedi, Cx, UCI y Radio). Mismo cambio que MG v1.21 (patch_mg_v1.21.py):

  · Con un paciente activo, arriba del contenido: «1 Ficha → 2 Escalas / HC → 3 Nota → 4 Receta y cierre» con
    «Siguiente paso: … →»; en el último paso, el cierre al Expediente. Sin paciente no se ve nada (5 pestañas libres).
    Núcleo compartido core/ra-pasos-1.0.js + .css (RAPasos 1.0). Paso 2 abre la Historia Clínica NOM-004 (RAHCUi).
    UCI (sin receta): Ficha → Escalas / HC → Infusiones → Nota y cierre («Enviar nota al Expediente»).
    Radio: Ficha → Solicitud / HC → RADS → Informe y cierre («Enviar informe al Expediente»).
    Oftalmo: el paso 4 se llama «Tratamiento y cierre» (así se llama su pestaña).
  · Donde Notas tiene la píldora «Historia Clínica» (ORL, Derma, Oftalmo, MI y Cx), ahora es «Historia Clínica NOM-004»
    y abre la HC del paciente (sin nota libre duplicada); sin paciente abre la ficha primero.
Sin claves nuevas; no guarda nada; sin cambios clínicos. +1 prueba por app, caché, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_bloque4_pasos_a.py            (las nueve)
      RA_ONLY_APP=orl python herramientas/parches/patch_bloque4_pasos_a.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

FICHA = ("ficha", "Ficha", "openFichaModal()")
HC = ("hc", "Escalas / HC", "raPasosHc()")
NOTA = ("nota", "Nota", 'switchTab("tab-notas")')
RECETA = ("receta", "Receta y cierre", 'switchTab("tab-rx")')
STD = {
    "pasos": [FICHA, HC, NOTA, RECETA],
    "mapa": {"tab-calc": "hc", "tab-urg": "hc", "tab-notas": "nota", "tab-rx": "receta"},
    "cierre": ("Guardar consulta en Expediente", "raGuardarConsultaCompleta()"),
    "prueba": ("tab-notas", "tab-rx"),
}
EDAD = 'initialsOf(f.nombre) + (f.edad ? " · " + f.edad + " a" : "")'
EDAD_PEDI = 'initialsOf(f.nombre) + (f.edad !== "" && f.edad != null ? " · " + formatAgeLabel(f.edad, f.euni) : "")'


def cfg(nombre, v, n, pill, **extra):
    c = dict(STD)
    c.update({"nombre": nombre, "v": v, "n": n, "pill": pill, "label": EDAD, "label_test": "JP · 34 a"})
    c.update(extra)
    return c


APPS = {
    "orl": cfg("ORL", "1.24", 101, "A"),
    "derma": cfg("Derma", "1.16", 103, "A"),
    "oftalmo": cfg("Oftalmo", "1.23", 98, "A", pasos=[FICHA, HC, NOTA, ("receta", "Tratamiento y cierre", 'switchTab("tab-rx")')]),
    "gyo": cfg("GyO", "1.29", 92, None),
    "mi": cfg("MI", "1.29", 93, "B"),
    "pedi": cfg("Pedi", "1.33", 95, None, label=EDAD_PEDI, label_test="JP · 34 años"),
    "cx": cfg("Cx", "1.29", 86, "B"),
    "uci": cfg("UCI", "1.17", 103, None,
               pasos=[FICHA, HC, ("inf", "Infusiones", 'switchTab("tab-inf")'), ("nota", "Nota y cierre", 'switchTab("tab-notas")')],
               mapa={"tab-calc": "hc", "tab-urg": "hc", "tab-inf": "inf", "tab-notas": "nota"},
               cierre=("Enviar nota al Expediente", "raSendNotaToExpediente()"), prueba=("tab-inf", "tab-notas")),
    "radio": cfg("Radio", "1.19", 80, None,
                 pasos=[FICHA, ("hc", "Solicitud / HC", "raPasosHc()"), ("rads", "RADS", 'switchTab("tab-rads")'), ("informe", "Informe y cierre", 'switchTab("tab-lect")')],
                 mapa={"tab-calc": "hc", "tab-rads": "rads", "tab-lect": "informe"},
                 cierre=("Enviar informe al Expediente", "raSendNotaToExpediente()"), prueba=("tab-rads", "tab-lect")),
}
SOLO = os.environ.get("RA_ONLY_APP")


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def js(s):
    return json.dumps(s, ensure_ascii=False)


def montaje(c, new):
    pasos = ",\n".join('            { id: %s, etiqueta: %s, ir: () => %s }' % (js(i), js(e), ir) for i, e, ir in c["pasos"])
    return '''      /* v%(new)s · Bloque 4: barra guiada del paciente activo (RAPasos 1.0). var: switchTab y updatePxIndicators corren antes de montarla. */
      var raPasos = null;
      function raPasosHc() { if (raHc && typeof raHc.open === "function") raHc.open(); else switchTab("tab-notas"); } /* RAHCUi.mount devuelve la instancia */
      function raPasosMontar() {
        if (!window.RAPasos || raPasos) return;
        const host = document.querySelector("main .tab-panel");
        if (!host) return;
        const mapa = %(mapa)s;
        raPasos = window.RAPasos.mount({
          host,
          pasos: [
%(pasos)s
          ],
          paciente: () => { const f = getActiveFicha(); return f ? %(label)s : ""; },
          actual: () => { const a = document.querySelector(".tab-panel.active"); return (a && mapa[a.id]) || ""; },
          cierre: { etiqueta: %(cierre_e)s, ir: () => %(cierre_f)s }
        });
      }
''' % {"new": new, "mapa": js(c["mapa"]), "pasos": pasos, "label": c["label"], "cierre_e": js(c["cierre"][0]), "cierre_f": c["cierre"][1]}


PILL_HANDLER = '''      /* v%s · Bloque 4: la píldora «Historia Clínica» abre la HC NOM-004 del paciente activo (sin nota libre duplicada). */
      $("btn-nota-hc").addEventListener("click", () => {
        if (getActiveFicha()) { raPasosHc(); return; }
        openFichaModal();
        showToast("Primero la ficha del paciente; después se abre su Historia Clínica NOM-004.");
      });
'''


def prueba(c, new):
    p = c["pasos"]
    t3, t4 = c["prueba"]
    rx = lambda s: re.escape(s).replace("\\ ", " ").replace("/", "\\/")
    pill, pill_click = "", ""
    if c["pill"]:
        pill = '''            const pill = $("btn-nota-hc");
            if (!pill || pill.dataset.ntipo || !/NOM-004/.test(pill.textContent)) return false;
'''
        pill_click = '''              pill.click();
'''
    titulo = "v%s Bloque 4: barra guiada del paciente activo (oculta sin paciente; %s)%s" % (
        new, " → ".join(e for _, e, _ in p), " y «Historia Clínica» abre la HC NOM-004" if c["pill"] else "")
    return '''}],
          [%(titulo)s, () => {
            if (!window.RAPasos || RAPasos.version !== "1.0.0" || !RAPasos.selfTest().every((x) => x.ok) || !raPasos || !raHc || typeof raHc.open !== "function") return false;
%(pill)s            const svF = fichas, svA = activeFichaId, svOpen = raHc.open;
            const panelActivo = document.querySelector(".tab-panel.active"), idActivo = panelActivo ? panelActivo.id : "tab-calc";
            const on = () => (raPasos.el.querySelector(".rap-on") || {}).textContent || "";
            let sinPx = false, inicio = false, medio = false, fin = false, abrioHc = 0;
            try {
              raHc.open = () => { abrioHc++; }; /* sin abrir la ventana: confirma que el paso 2 llega a la HC NOM-004 */
              fichas = []; activeFichaId = null; raPasos.refresh(); sinPx = /hidden/.test(raPasos.el.className);
              fichas = [{ id: "px_pasos", nombre: "Juan Prueba", edad: 34 }]; activeFichaId = "px_pasos";
              switchTab("tab-calc");
              inicio = !/hidden/.test(raPasos.el.className) && raPasos.el.querySelectorAll(".rap-paso").length === 4 && raPasos.el.querySelector(".rap-px").textContent === %(label)s &&
                /%(p2)s/.test(on()) && /Siguiente paso: %(p3)s →/.test(raPasos.el.textContent);
              raPasos.el.querySelector('.rap-paso[data-rap="1"]').click();
%(pill_click)s              switchTab(%(t3)s);
              medio = /%(p3)s/.test(on()) && /Siguiente paso: %(p4)s →/.test(raPasos.el.textContent);
              switchTab(%(t4)s);
              fin = /%(p4)s/.test(on()) && /%(cierre)s/.test((raPasos.el.querySelector(".rap-cierre") || {}).textContent || "");
            } finally { raHc.open = svOpen; fichas = svF; activeFichaId = svA; switchTab(idActivo); }
            return sinPx && inicio && medio && fin && abrioHc === %(hc)d;
          }]
''' % {"titulo": js(titulo), "pill": pill, "pill_click": pill_click, "label": js(c["label_test"]), "p2": rx(p[1][1]), "p3": rx(p[2][1]), "p4": rx(p[3][1]),
       "t3": js(t3), "t4": js(t4), "cierre": rx(c["cierre"][0]), "hc": 2 if c["pill"] else 1}


def parchar(app):
    c = APPS[app]
    nombre, old, n_old = c["nombre"], c["v"], c["n"]
    new, n_new = siguiente(old), n_old + 1

    d = Doc("apps/%s/index.html" % app)
    d.rep("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new), 3)
    t, k = re.subn(r'(<span class="spec-pill">(?:<span class="pill-pre">[^<]*</span>)?(?:[A-Za-z]+ · )?)v%s</span>' % re.escape(old), r"\g<1>v%s</span>" % new, d.txt)
    assert k == 1, (app, "pastilla", k)
    d.txt = t
    d.rep('version: "%s", prefix:' % old, 'version: "%s", prefix:' % new, 1)
    d.rep("(%d pruebas)" % n_old, "(%d pruebas)" % n_new, 1)
    t, k = re.subn(r"pruebas \(%d\)" % n_old, "pruebas (%d)" % n_new, d.txt)
    if k == 0:
        t, k = re.subn(r"Ejecutar %d pruebas" % n_old, "Ejecutar %d pruebas" % n_new, d.txt)
    assert k >= 1, (app, "botón de pruebas")
    d.txt = t

    d.rep('  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n', '  <link rel="stylesheet" href="../../core/ra-ds-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-pasos-1.0.css" />\n', 1)
    d.rep('  <script src="../../core/ra-sheet-1.0.js"></script>\n', '  <script src="../../core/ra-sheet-1.0.js"></script>\n  <script src="../../core/ra-pasos-1.0.js"></script>\n', 1)

    if c["pill"]:
        d.rep('          <button type="button" class="pill" data-ntipo="Historia Clínica">Historia Clínica</button>\n',
              '          <button type="button" class="pill" id="btn-nota-hc" title="Abre la Historia Clínica NOM-004 del paciente activo">Historia Clínica NOM-004</button>\n', 1)
        if c["pill"] == "A":
            d.rep('      document.querySelectorAll("#nota-type-pills .pill").forEach((p) => p.addEventListener("click", () => {',
                  '      document.querySelectorAll("#nota-type-pills .pill[data-ntipo]").forEach((p) => p.addEventListener("click", () => {', 1)
            ancla = '''        $("nota-ref-extra").style.display = activeNotaTipo === "Referencia" ? "grid" : "none";
      }));
'''
        else:
            d.rep('      document.querySelectorAll("#nota-type-pills .pill").forEach((p) => p.addEventListener("click", () => selectNotaTipo(p.dataset.ntipo)));\n',
                  '      document.querySelectorAll("#nota-type-pills .pill[data-ntipo]").forEach((p) => p.addEventListener("click", () => selectNotaTipo(p.dataset.ntipo)));\n', 1)
            ancla = '      document.querySelectorAll("#nota-type-pills .pill[data-ntipo]").forEach((p) => p.addEventListener("click", () => selectNotaTipo(p.dataset.ntipo)));\n'
        d.rep(ancla, ancla + PILL_HANDLER % new, 1)

    d.rep('''        if (btn) btn.classList.add("active");
        window.scrollTo({ top: 0, behavior: "smooth" });
      }''', '''        if (btn) btn.classList.add("active");
        window.scrollTo({ top: 0, behavior: "smooth" });
        if (raPasos) raPasos.refresh(); /* v%s · barra guiada */
      }''' % new, 1)
    i0 = d.txt.index("      function updatePxIndicators() {")
    fin = "\n        raHcRefresh();\n      }\n"
    i1 = d.txt.index(fin, i0)
    d.txt = d.txt[:i1] + "\n        raHcRefresh();\n        if (raPasos) raPasos.refresh(); /* v%s · barra guiada */\n      }\n" % new + d.txt[i1 + len(fin):]
    d.rep("      function switchTab(tabId) {", montaje(c, new) + "      function switchTab(tabId) {", 1)
    t, k = re.subn(r"\n(      raAtenderHash\(\); /\* v[0-9.]+ · «Atender en [^»]+» desde el Expediente del Recetario \*/)",
                   lambda mm: "\n      raPasosMontar(); /* v%s · barra guiada del paciente activo */\n" % new + mm.group(1), d.txt)
    assert k == 1, (app, "arranque", k)
    d.txt = t
    d.rep('          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },', '''          get "raFichaDesdeAtender"() { return raFichaDesdeAtender; },
          get "raPasos"() { return raPasos; },
          get "switchTab"() { return switchTab; },''', 1)
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if app == "oftalmo":
        s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1)
        s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1)
        s.txt = s.txt.replace('indexOf("v%s")' % old, 'indexOf("v%s")' % new)
    m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
    assert m, app + ": no encontré el final del arreglo de pruebas"
    s.txt = s.txt[:m.start()] + prueba(c, new) + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    s.save()

    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
    w.txt = w.txt.replace("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new))
    w.rep('"../../core/ra-sheet-1.0.js", ', '"../../core/ra-sheet-1.0.js", "../../core/ra-pasos-1.0.js", "../../core/ra-pasos-1.0.css", ', 1)
    w.save()

    h = Doc("index.html")
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "v%s"' % old, 'version: "v%s"' % new, 1).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new, 1)
    assert nb != blk and ("v" + new) in nb and ("%d pruebas" % n_new) in nb, app
    h.txt = h.txt[:i] + nb + h.txt[j:]
    h.save()

    e = Doc("pruebas/e2e_ra.cjs")
    a, b = "'%s-assist-v%s'" % (app, old), "'%s-assist-v%s'" % (app, new)
    assert e.txt.count(a) >= 1, a
    e.txt = e.txt.replace(a, b)
    e.save()

    cl = Doc("CLAUDE.md")
    fila = re.search(r"^\| %s \| %s Assist \| v%s \| %d \|.*\) \|$" % (re.escape(app), re.escape(nombre), re.escape(old), n_old), cl.txt, re.M)
    assert fila, app + ": fila de CLAUDE.md"
    linea = fila.group(0)
    nueva = linea.replace("| v%s | %d |" % (old, n_old), "| v%s | %d |" % (new, n_new), 1)
    extra = " + flujo guiado del paciente activo [`RAPasos 1.0`: %s con «Siguiente paso»%s]" % (
        " → ".join(e for _, e, _ in c["pasos"]), "; la píldora «Historia Clínica» abre la HC NOM-004" if c["pill"] else "")
    nueva = nueva[:-len(") |")] + extra + ") |"
    cl.txt = cl.txt.replace(linea, nueva, 1)
    cl.save()
    print("   ", app, old, "->", new, "·", n_old, "->", n_new)


for app in APPS:
    if not SOLO or SOLO == app:
        parchar(app)
