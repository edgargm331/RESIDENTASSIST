# -*- coding: utf-8 -*-
"""Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6), tanda 1: la Historia clínica NOM-004 de la especialidad viaja
al Expediente del Recetario en las 9 apps de plantilla A con RAHCUi (ORL, Derma, Oftalmo, GyO, MI, Pedi, Cx, UCI y Radio).
Mismo cambio que MG v1.22 (patch_mg_v1.22.py), ahora con el núcleo compartido core/ra-hc-envio-1.0.js (RAHCEnvio 1.0):

  · Consulta completa (ORL, Derma, Oftalmo, GyO, MI, Pedi, Cx): en «Guardar consulta completa en Expediente», si el paciente
    activo tiene Historia clínica guardada aparece «Incluir la Historia clínica NOM-004 (n de 11 apartados)» (marcada).
  · UCI y Radio (sin consulta completa): la misma casilla va en «Enviar nota / informe al Expediente».
  · Viaja como «ra-hc-borrador 1.0.0» en sessionStorage["ra_v1_receta_hc_inbox"] (10 min, ≤ 64 KB) con el mismo paciente y
    pacienteId de la nota. El Recetario v1.57 la abre después de la nota (o de la receta) y el médico decide: nueva, completar
    o reemplazar. Sin ficha activa o con la HC caducada no se manda nada.
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba por app, caché, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_fase_d_hc_a.py            (las nueve)
      RA_ONLY_APP=orl python herramientas/parches/patch_fase_d_hc_a.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

CC, NOTA = "consulta", "nota"
APPS = {
    "orl": ("ORL", "1.25", 102, CC),
    "derma": ("Derma", "1.17", 104, CC),
    "oftalmo": ("Oftalmo", "1.24", 99, CC),
    "gyo": ("GyO", "1.30", 93, CC),
    "mi": ("MI", "1.30", 94, CC),
    "pedi": ("Pedi", "1.34", 96, CC),
    "cx": ("Cx", "1.30", 87, CC),
    "uci": ("UCI", "1.18", 104, NOTA),
    "radio": ("Radio", "1.20", 81, NOTA),
}
SOLO = os.environ.get("RA_ONLY_APP")
CFG_CC = "Primero revisas la nota; al guardarla se abre la receta para el mismo paciente.</p>';"
CFG_NOTA = """        let html = '<p class="cfg-help">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';"""
GUARDAR = 'if (window.RAHCEnvio) window.RAHCEnvio.guardar(hcb, !!(hcb && $("cc-incluir-hc") && $("cc-incluir-hc").checked));'


def siguiente(v):
    p = v.split(".")
    p[-1] = str(int(p[-1]) + 1)
    return ".".join(p)


def js(s):
    return json.dumps(s, ensure_ascii=False)


def wrapper(new, modo):
    donde = "la consulta completa" if modo == CC else "la nota"
    return '''      /* v%s · Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 del paciente activo viaja al
         Expediente con %s (RAHCEnvio 1.0, «ra-hc-borrador», sessionStorage, 10 min). El Recetario pregunta qué hacer. */
      function raHcBorrador(nota, ficha) {
        const f = ficha || getActiveFicha();
        return window.RAHCEnvio && nota && f && f.id ? window.RAHCEnvio.borrador(nota, { hcKey: KA("hc"), fichaId: f.id }) : null;
      }
''' % (new, donde)


def antes_de_funcion(txt, firma, nuevo):
    """Inserta antes de la función y de su comentario de encabezado (si lo tiene), para no separarlos."""
    assert txt.count(firma) == 1, firma
    i = txt.index(firma)
    previo = txt[:i]
    if previo.endswith("*/\n"):
        k = previo.rfind("\n      /*")
        if k != -1 and "*/" not in previo[k:-3]:
            i = k + 1
    return txt[:i] + nuevo + txt[i:]


def insertar_antes(txt, desde, ancla, nuevo, app, que):
    i = txt.index(desde)
    j = txt.index(ancla, i)
    assert j - i < 4000, (app, que, "ancla demasiado lejos")
    return txt[:j] + nuevo + txt[j:]


def prueba(app, nombre, new, modo):
    fn = "raGuardarConsultaCompleta" if modo == CC else "raSendNotaToExpediente"
    donde = "la consulta completa" if modo == CC else ("el informe" if app == "radio" else "la nota")
    titulo = "v%s Fase D: la Historia clínica NOM-004 del paciente viaja al Expediente con %s (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)" % (new, donde)
    return '''}],
          [%(titulo)s, () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = KA("hc"), prev = localStorage.getItem(key), src = String(%(fn)s);
            const nota = { formato: "ra-nota-borrador", origen: { app: %(app)s, nombre: %(nombre)s, version: APP_META.version }, paciente: { nombre: "Ana Ruiz Prueba", edad: 40, sexo: "F", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: %(app)s, fichaId: "px_hcfd", nombre: "Ana Ruiz Prueba", sexo: "F", edad: 40, caducaMs: Date.now() + 36e5 });
              doc.ahf.estado = "positivo"; doc.ahf.texto = "Madre con DM2";
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === %(app)s && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "Ana Ruiz Prueba" &&
              b.hc.ahf.texto === "Madre con DM2" && b.hc.identificacion.extendida === null && b.hc.caduca === null && RAHCEnvio.apartados(b.hc) === 1 &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }]
''' % {"titulo": js(titulo), "fn": fn, "app": js(app), "nombre": js(nombre + " Assist")}


def parchar(app):
    nombre, old, n_old, modo = APPS[app]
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

    d.rep('  <script src="../../core/ra-hc-ui-1.0.js"></script>\n', '  <script src="../../core/ra-hc-ui-1.0.js"></script>\n  <script src="../../core/ra-hc-envio-1.0.js"></script>\n', 1)

    if modo == CC:
        d.txt = antes_de_funcion(d.txt, "      function raGuardarConsultaCompleta() {", wrapper(new, modo))
        viejo = "        let h = '<p class=\"cfg-help\">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. " + CFG_CC
        nuevo = ("        const hcb = raHcBorrador(nota); /* v%s · fase D */\n" % new +
                 "        let h = '<p class=\"cfg-help\">Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. "
                 "Primero revisas la nota; al guardarla se abre la receta' + (hcb ? \" y después la Historia clínica\" : \"\") + ' para el mismo paciente.</p>';")
        d.rep(viejo, nuevo, 1)
        d.txt = insertar_antes(d.txt, "        const hcb = raHcBorrador(nota); /* v%s · fase D */" % new, '        $("receta-envio-body").innerHTML = h;',
                               "        if (hcb) h += window.RAHCEnvio.casilla(hcb); /* v%s · fase D */\n" % new, app, "casilla")
        rx = '            if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));\n'
        d.rep(rx, rx + "            " + GUARDAR + " /* v%s · fase D */\n" % new, 1)
        puente = '          get "raGuardarConsultaCompleta"() { return raGuardarConsultaCompleta; },\n'
    else:
        d.txt = antes_de_funcion(d.txt, "      function raSendNotaToExpediente() {", wrapper(new, modo))
        d.rep(CFG_NOTA, "        const hcb = raHcBorrador(b); /* v%s · fase D */\n" % new + CFG_NOTA, 1)
        d.txt = insertar_antes(d.txt, "        const hcb = raHcBorrador(b); /* v%s · fase D */" % new, '        $("nota-envio-body").innerHTML = html;',
                               "        if (hcb) html += window.RAHCEnvio.casilla(hcb); /* v%s · fase D */\n" % new, app, "casilla")
        d.rep("          try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); }\n",
              "          try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); %s } /* v%s · fase D */\n" % (GUARDAR, new), 1)
        puente = ""
    d.rep('          get "raPasos"() { return raPasos; },', '          get "raPasos"() { return raPasos; },\n          get "raHcBorrador"() { return raHcBorrador; },\n' + puente.rstrip("\n"), 1)
    d.txt = d.txt.replace('          get "raHcBorrador"() { return raHcBorrador; },\n\n', '          get "raHcBorrador"() { return raHcBorrador; },\n')
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    if app == "oftalmo":
        s.rep('["Versión %s y contador' % old, '["Versión %s y contador' % new, 1)
        s.rep('APP_META.version === "%s"' % old, 'APP_META.version === "%s"' % new, 1)
        s.txt = s.txt.replace('indexOf("v%s")' % old, 'indexOf("v%s")' % new)
    m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
    assert m, app + ": no encontré el final del arreglo de pruebas"
    s.txt = s.txt[:m.start()] + prueba(app, nombre, new, modo) + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    s.save()

    w = Doc("apps/%s/sw.js" % app)
    w.rep('const CACHE_NAME = "%s-assist-v%s";' % (app, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app, new), 1)
    w.txt = w.txt.replace("%s Assist v%s" % (nombre, old), "%s Assist v%s" % (nombre, new))
    w.rep('"../../core/ra-hc-ui-1.0.js", ', '"../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-envio-1.0.js", ', 1)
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
    extra = " + la HC NOM-004 viaja al Expediente con %s [`RAHCEnvio 1.0`, `ra-hc-borrador`, fase D]" % (
        "la consulta completa" if modo == CC else ("el informe" if app == "radio" else "la nota"))
    nueva = nueva[:-len(") |")] + extra + ") |"
    cl.txt = cl.txt.replace(linea, nueva, 1)
    cl.save()
    print("   ", app, old, "->", new, "·", n_old, "->", n_new)


for app in APPS:
    if not SOLO or SOLO == app:
        parchar(app)
