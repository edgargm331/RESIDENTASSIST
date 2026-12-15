# -*- coding: utf-8 -*-
"""Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6), tanda 2: la Historia clínica NOM-004 de la especialidad viaja
al Expediente del Recetario en Psiq (B), Geri (D), Urg (C, ES5) y Anest (E), SOLO con iniciales. Mismo cambio que
patch_fase_d_hc_a.py, con el núcleo compartido core/ra-hc-envio-1.0.js (RAHCEnvio 1.0, opción soloIniciales):

  · Psiq v1.27, Geri v1.28 y Urg v1.26: en «Guardar consulta completa en Expediente», si el paciente activo tiene Historia
    clínica guardada aparece «Incluir la Historia clínica NOM-004 (n de 11 apartados)» (marcada).
  · Anest v1.29 (sin consulta completa): la casilla va en «Enviar nota al Expediente»; con la ficha DEMO no se manda.
  · Viaja como «ra-hc-borrador 1.0.0» en sessionStorage["ra_v1_receta_hc_inbox"] (10 min, ≤ 64 KB) con el pacienteId de la
    nota y sin nombre (ni en el paciente ni en la identificación de la HC): solo iniciales. El Recetario v1.57 la abre
    después de la nota (o de la receta) y el médico decide: nueva, completar o reemplazar.
Sin claves nuevas en localStorage; sin cambios clínicos. +1 prueba por app, caché, tarjeta del Hub, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_fase_d_hc_b.py            (las cuatro)
      RA_ONLY_APP=urg python herramientas/parches/patch_fase_d_hc_b.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

SOLO = os.environ.get("RA_ONLY_APP")
CFG_TXT = "Se envía solo a tu Recetario, en este mismo teléfono, y caduca en 10 minutos. Sin IA. Primero revisas la nota; al guardarla se abre la receta"
CFG_FIN = " para el mismo paciente.</p>';"
GUARDAR = 'if (window.RAHCEnvio) window.RAHCEnvio.guardar(hcb, !!(hcb && $("cc-incluir-hc") && $("cc-incluir-hc").checked));'
RX_SET = 'if (receta && $("cc-incluir-rx") && $("cc-incluir-rx").checked) sessionStorage.setItem(RA_INBOX_KEY, JSON.stringify(receta));'


def js(s):
    return json.dumps(s, ensure_ascii=False)


def wrapper(new, ind, decl, getter, hckey, demo=False):
    i2 = ind + "  "
    p = "p" if demo else "f"
    cond = "%s && %s.id && !%s.isDemo" % (p, p, p) if demo else "f && f.id"
    donde = "la nota" if demo else "la consulta completa"
    return ('%s/* v%s · Fase D del viaje redondo (docs/PLAN-VIAJE-REDONDO.md §6): la Historia clínica NOM-004 del paciente activo viaja al\n'
            '%s   Expediente con %s, SOLO con iniciales (RAHCEnvio 1.0, «ra-hc-borrador», sessionStorage, 10 min). El Recetario pregunta qué hacer. */\n'
            '%sfunction raHcBorrador(nota, %s) {\n'
            '%s%s %s = %s || %s();\n'
            '%sreturn window.RAHCEnvio && nota && %s ? window.RAHCEnvio.borrador(nota, { hcKey: %s, fichaId: %s.id, soloIniciales: true }) : null;\n'
            '%s}\n') % (ind, new, ind, donde, ind, "px" if demo else "ficha", i2, decl, p, "px" if demo else "ficha", getter, i2, cond, hckey, p, ind)


def prueba_arreglo(app, nombre, new, hckey, fn, texto):
    titulo = "v%s Fase D: la Historia clínica NOM-004 viaja al Expediente con la consulta completa, solo con iniciales (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)" % new
    return '''          [%(titulo)s, () => {
            if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
            const key = %(hckey)s, prev = localStorage.getItem(key), src = String(%(fn)s);
            const nota = { formato: "ra-nota-borrador", origen: { app: %(app)s, nombre: %(nombre)s, version: %(new)s }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
            let sin = "x", b = null;
            try {
              const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
              sin = raHcBorrador(nota, { id: "px_hcfd" });
              const doc = RAHC.nuevo({ app: %(app)s, fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
              doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = %(texto)s;
              const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
              b = raHcBorrador(nota, { id: "px_hcfd" });
            } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
            return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === %(app)s && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" && b.paciente.iniciales === "J.P." &&
              b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === %(texto)s && b.hc.identificacion.extendida === null && b.hc.caduca === null &&
              src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
          }]
''' % {"titulo": js(titulo), "hckey": hckey, "fn": fn, "app": js(app), "nombre": js(nombre + " Assist"), "new": js(new), "texto": js(texto)}


PRUEBA_URG = '''    check("90. v1.26 Fase D: la Historia clínica NOM-004 viaja al Expediente con la consulta completa, solo con iniciales (RAHCEnvio 1.0, «ra-hc-borrador» con su pacienteId)", (function () {
      if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every(function (x) { return x.ok; }) || !window.RAHC) return false;
      var key = KEYS.hc, prev = localStorage.getItem(key), src = String(raGuardarConsultaCompleta);
      var nota = { formato: "ra-nota-borrador", origen: { app: "urg", nombre: "Urg Assist", version: "1.26" }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
      var sin = "x", b = null;
      try {
        var m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
        sin = raHcBorrador(nota, { id: "px_hcfd" });
        var doc = RAHC.nuevo({ app: "urg", fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
        doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = "Dolor torácico de 2 horas";
        var m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
        b = raHcBorrador(nota, { id: "px_hcfd" });
      } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
      return sin === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "urg" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" && b.paciente.iniciales === "J.P." &&
        b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === "Dolor torácico de 2 horas" && b.hc.identificacion.extendida === null && b.hc.caduca === null &&
        src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
    })(), "");

'''

PRUEBA_ANEST = '''    t("98. v1.29 Fase D: la Historia clínica NOM-004 viaja al Expediente con la nota, solo con iniciales y nunca con la ficha DEMO (RAHCEnvio 1.0, «ra-hc-borrador»)", (function () {
      if (!window.RAHCEnvio || RAHCEnvio.version !== "1.0.0" || !RAHCEnvio.selfTest().every((x) => x.ok) || !window.RAHC) return false;
      const key = ANEST_CFG.prefix + "hc", prev = localStorage.getItem(key), src = String(raSendNotaToExpediente);
      const nota = { formato: "ra-nota-borrador", origen: { app: "anest", nombre: "Anest Assist", version: ANEST_CFG.version }, paciente: { nombre: "J.P.", edad: 34, sexo: "M", pacienteId: "px_vrfd" } };
      let sin = "x", b = null, demo = "x";
      try {
        const m0 = JSON.parse(prev || "{}"); delete m0.px_hcfd; localStorage.setItem(key, JSON.stringify(m0));
        sin = raHcBorrador(nota, { id: "px_hcfd" });
        const doc = RAHC.nuevo({ app: "anest", fichaId: "px_hcfd", nombre: "J.P.", sexo: "M", edad: 34, caducaMs: Date.now() + 36e5 });
        doc.estadoSecciones.padecimientoActual = "positivo"; doc.padecimientoActual.texto = "Colecistectomía programada";
        const m1 = JSON.parse(localStorage.getItem(key) || "{}"); m1.px_hcfd = doc; localStorage.setItem(key, JSON.stringify(m1));
        b = raHcBorrador(nota, { id: "px_hcfd" });
        demo = raHcBorrador(nota, { id: "px_hcfd", isDemo: true });
      } finally { if (prev === null) localStorage.removeItem(key); else localStorage.setItem(key, prev); }
      return sin === null && demo === null && !!b && b.formato === "ra-hc-borrador" && b.origen.app === "anest" && b.paciente.pacienteId === "px_vrfd" && b.paciente.nombre === "" &&
        b.paciente.iniciales === "J.P." && b.hc.identificacion.nombre === "" && b.hc.padecimientoActual.texto === "Colecistectomía programada" && b.hc.identificacion.extendida === null &&
        b.hc.caduca === null && src.indexOf("RAHCEnvio.casilla(hcb)") > 0 && src.indexOf("RAHCEnvio.guardar(hcb") > 0 && raHcBorrador(null, { id: "px_hcfd" }) === null;
    })());
'''

APPS = {
    "psiq": {
        "nombre": "Psiq", "old": "1.26", "new": "1.27", "n_old": 82, "n_new": 83,
        "bump": [("Psiq Assist v1.26", "Psiq Assist v1.27", 2),
                 ('<span class="pill-pre">PSIQ · </span>v1.26</span>', '<span class="pill-pre">PSIQ · </span>v1.27</span>', 1),
                 ("Ejecutar 82 pruebas determinísticas", "Ejecutar 83 pruebas determinísticas", 1)],
        "ind": "    ", "decl": "const", "getter": "getActiveFicha", "hckey": "STORAGE_KEYS.hc", "modo": "cc",
        "h": "let h", "prueba": ("arreglo", "STORAGE_KEYS.hc", "raGuardarConsultaCompleta", "Insomnio de 3 semanas"),
    },
    "geri": {
        "nombre": "Geri", "old": "1.27", "new": "1.28", "n_old": 86, "n_new": 87,
        "bump": [("Geri Assist v1.27", "Geri Assist v1.28", 2),
                 ('<span class="pill-pre">GERI · </span>v1.27</span>', '<span class="pill-pre">GERI · </span>v1.28</span>', 1),
                 ("Autodiagnóstico Clínico Determinístico (86 pruebas)", "Autodiagnóstico Clínico Determinístico (87 pruebas)", 1),
                 ("Ejecutar 86 pruebas determinísticas", "Ejecutar 87 pruebas determinísticas", 1)],
        "ind": "    ", "decl": "const", "getter": "getActivePx", "hckey": "KEYS.HC", "modo": "cc",
        "h": "let h", "prueba": ("arreglo", "KEYS.HC", "raGuardarConsultaCompleta", "Caídas de repetición en 6 meses"),
    },
    "urg": {
        "nombre": "Urg", "old": "1.25", "new": "1.26", "n_old": 89, "n_new": 90,
        "bump": [("Urg Assist v1.25", "Urg Assist v1.26", 2),
                 ('<span class="ver-chip">Urg v1.25</span>', '<span class="ver-chip">Urg v1.26</span>', 1),
                 ("Autodiagnóstico Clínico Determinístico (89 pruebas)", "Autodiagnóstico Clínico Determinístico (90 pruebas)", 1)],
        "ind": "  ", "decl": "var", "getter": "getActivePatient", "hckey": "KEYS.hc", "modo": "cc",
        "h": "var h", "prueba": ("check",),
    },
    "anest": {
        "nombre": "Anest", "old": "1.28", "new": "1.29", "n_old": 97, "n_new": 98,
        "bump": [("Anest Assist v1.28", "Anest Assist v1.29", 4),
                 ('<span class="badge accent">v1.28</span>', '<span class="badge accent">v1.29</span>', 1),
                 ("anest-assist-v1.28", "anest-assist-v1.29", 2),
                 ('version: "1.28",', 'version: "1.29",', 1),
                 ("Autodiagnóstico (97 pru", "Autodiagnóstico (98 pru", 1),
                 ("Pruebas (97)</button>", "Pruebas (98)</button>", 1)],
        "ind": "  ", "decl": "const", "getter": "getActivePatient", "hckey": 'ANEST_CFG.prefix + "hc"', "modo": "nota",
        "prueba": ("t",),
    },
}


def antes_de_funcion(txt, firma, nuevo, ind):
    """Inserta antes de la función y de su comentario de encabezado (si lo tiene), para no separarlos."""
    assert txt.count(firma) == 1, firma
    i = txt.index(firma)
    previo = txt[:i]
    if previo.endswith("*/\n"):
        k = previo.rfind("\n" + ind + "/*")
        if k != -1 and "*/" not in previo[k:-3]:
            i = k + 1
    return txt[:i] + nuevo + txt[i:]


def insertar_antes(txt, desde, ancla, nuevo, app, que):
    i = txt.index(desde)
    j = txt.index(ancla, i)
    assert j - i < 4000, (app, que, "ancla demasiado lejos")
    return txt[:j] + nuevo + txt[j:]


def parchar(app):
    c = APPS[app]
    old, new, n_old, n_new, nombre, ind = c["old"], c["new"], c["n_old"], c["n_new"], c["nombre"], c["ind"]
    i1, i2, i4 = ind + "  ", ind + "    ", ind + "      "

    d = Doc("apps/%s/index.html" % app)
    for a, b, k in c["bump"]:
        d.rep(a, b, k)
    d.rep('  <script src="../../core/ra-hc-ui-1.0.js"></script>\n', '  <script src="../../core/ra-hc-ui-1.0.js"></script>\n  <script src="../../core/ra-hc-envio-1.0.js"></script>\n', 1)

    if c["modo"] == "cc":
        d.txt = antes_de_funcion(d.txt, ind + "function raGuardarConsultaCompleta() {", wrapper(new, ind, c["decl"], c["getter"], c["hckey"]), ind)
        viejo = "%s%s = '<p class=\"cfg-help\">%s%s" % (i1, c["h"], CFG_TXT, CFG_FIN)
        hcb = "%s%s hcb = raHcBorrador(nota); /* v%s · fase D */" % (i1, "var" if c["decl"] == "var" else "const", new)
        nuevo = "%s\n%s%s = '<p class=\"cfg-help\">%s' + (hcb ? \" y después la Historia clínica\" : \"\") + '%s" % (hcb, i1, c["h"], CFG_TXT, CFG_FIN)
        d.rep(viejo, nuevo, 1)
        d.txt = insertar_antes(d.txt, hcb, i1 + '$("receta-envio-body").innerHTML = h;', "%sif (hcb) h += window.RAHCEnvio.casilla(hcb); /* v%s · fase D */\n" % (i1, new), app, "casilla")
        d.rep(i4 + RX_SET + "\n", i4 + RX_SET + "\n" + i4 + GUARDAR + " /* v%s · fase D */\n" % new, 1)
        puente_fn = "raGuardarConsultaCompleta"
    else:
        d.txt = antes_de_funcion(d.txt, ind + "function raSendNotaToExpediente(src) {", wrapper(new, ind, c["decl"], c["getter"], c["hckey"], demo=True), ind)
        cfg = i1 + "let html = '<p style=\"font-size:13px;color:var(--muted);margin:0 0 8px\">Se envía solo al Expediente de tu Recetario en este dispositivo y caduca en 10 minutos. Sin IA.</p>';"
        hcb = "%sconst hcb = raHcBorrador(b, (src && src.px) || null); /* v%s · fase D */" % (i1, new)
        d.rep(cfg, hcb + "\n" + cfg, 1)
        d.txt = insertar_antes(d.txt, hcb, i1 + '$("receta-envio-body").innerHTML = html;', "%sif (hcb) html += window.RAHCEnvio.casilla(hcb); /* v%s · fase D */\n" % (i1, new), app, "casilla")
        d.rep(i2 + "try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); }\n",
              i2 + "try { sessionStorage.setItem(RA_NOTA_INBOX_KEY, JSON.stringify(b)); %s } /* v%s · fase D */\n" % (GUARDAR, new), 1)
        puente_fn = None
    t, k = re.subn(r'\n(\s*)get "raPasos"\(\) \{ return raPasos; \},',
                   lambda mm: mm.group(0) + "\n" + mm.group(1) + 'get "raHcBorrador"() { return raHcBorrador; },' +
                   (("\n" + mm.group(1) + 'get "%s"() { return %s; },' % (puente_fn, puente_fn)) if puente_fn else ""), d.txt)
    assert k == 1, (app, "puente", k)
    d.txt = t
    d.save()

    s = Doc("apps/%s/selftest.js" % app)
    tipo = c["prueba"][0]
    if tipo == "arreglo":
        _, hk, fn, texto = c["prueba"]
        m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
        assert m, app + ": no encontré el final del arreglo de pruebas"
        s.txt = s.txt[:m.start()] + "}],\n" + prueba_arreglo(app, nombre, new, hk, fn, texto) + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
    elif tipo == "check":
        s.rep("    var passed = results.filter(", PRUEBA_URG + "    var passed = results.filter(", 1)
    else:
        s.rep('t("01. CACHE_NAME === \'anest-assist-v1.28\'", ANEST_CFG.cacheName === "anest-assist-v1.28");',
              't("01. CACHE_NAME === \'anest-assist-v1.29\'", ANEST_CFG.cacheName === "anest-assist-v1.29");', 1)
        s.rep('ANEST_CFG.version === "1.28"', 'ANEST_CFG.version === "1.29"', 1)
        s.rep("    return res;\n  };\n  }\n};", PRUEBA_ANEST + "    return res;\n  };\n  }\n};", 1)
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
    extra = " + la HC NOM-004 viaja al Expediente con %s, solo con iniciales [`RAHCEnvio 1.0`, `ra-hc-borrador`, fase D%s]" % (
        "la consulta completa" if c["modo"] == "cc" else "la nota", "; nunca con la ficha DEMO" if app == "anest" else "")
    nueva = nueva[:-len(") |")] + extra + ") |"
    cl.txt = cl.txt.replace(linea, nueva, 1)
    cl.save()
    print("   ", app, old, "->", new, "·", n_old, "->", n_new)


for app in APPS:
    if not SOLO or SOLO == app:
        parchar(app)
