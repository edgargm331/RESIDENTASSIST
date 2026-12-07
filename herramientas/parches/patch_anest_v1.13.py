# Anest Assist v1.12 -> v1.13: el nombre capturado en la receta (rx-px-name) se pasa como known.nombre al filtro de RACore antes de la IA.
# Fila 63 de DECISIONES-MEDICO (6 dic 2026). Sin cambios clínicos. 67 -> 68 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import ROOT, rd, wr, rep, eol, bump

H = os.path.join(ROOT, "apps", "anest", "index.html"); W = os.path.join(ROOT, "apps", "anest", "sw.js")
s = rd(H)

s = rep(s, '''  function aiKnown() {
    return { nombre: [], apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
  }''', '''  function aiKnownFrom(nombreCapturado) {
    const full = String(nombreCapturado || "").replace(/\s+/g, " ").trim();
    const nombre = [];
    if (full) { nombre.push(full); full.split(" ").forEach((w) => { if (w.length >= 2 && nombre.indexOf(w) < 0) nombre.push(w); }); }
    return { nombre: nombre, apellidos: [], folio: [], fnac: [], telefono: [], curp: [], extra: [] };
  }
  function aiKnown() {
    const el = document.getElementById("rx-px-name");
    return aiKnownFrom(el ? el.value : "");
  }''')

a = eol(s, "    })());\n    return res;\n")
s = rep(s, a, eol(s, '''    })());
    t("68. v1.13: el nombre capturado en la receta se pasa como known.nombre al filtro de RACore y se oculta antes de la IA", (function () {
      const k = aiKnownFrom("María Fernanda Pérez");
      if (!(k.nombre.indexOf("Fernanda") >= 0 && aiKnownFrom("").nombre.length === 0 && Array.isArray(k.apellidos))) return false;
      const r = RAC.pii.prepareForAi("Paciente María Fernanda Pérez con dolor", { profile: "ra-estricto", known: k });
      return !!r && !/Fernanda/.test(String(r.text));
    })());
    return res;
'''))

s = bump(s, [
    ("<title>Anest Assist v1.12 —", "<title>Anest Assist v1.13 —"), ('/* Anest Assist v1.12 · Tema "Base44"', '/* Anest Assist v1.13 · Tema "Base44"'),
    ('<span class="badge accent">v1.12</span>', '<span class="badge accent">v1.13</span>'),
    ("Autodiagnóstico (67 pruebas).</p>", "Autodiagnóstico (68 pruebas).</p>"), ('data-gview="tests">Pruebas (67)</button>', 'data-gview="tests">Pruebas (68)</button>'),
    ("Anest Assist v1.12 · Anestesiología (México) · Caché <code>anest-assist-v1.12</code>", "Anest Assist v1.13 · Anestesiología (México) · Caché <code>anest-assist-v1.13</code>"),
    ('    version: "1.12",', '    version: "1.13",'), ('cacheName: "anest-assist-v1.12",', 'cacheName: "anest-assist-v1.13",'),
    ("· ROL · 67 PRUEBAS", "· ROL · 68 PRUEBAS"), ("PRODID:-//Anest Assist v1.12//ES-MX//EN", "PRODID:-//Anest Assist v1.13//ES-MX//EN"),
    ("DETERMINÍSTICO (67 PRUEBAS)", "DETERMINÍSTICO (68 PRUEBAS)"),
    ("t(\"01. CACHE_NAME === 'anest-assist-v1.12'\", ANEST_CFG.cacheName === \"anest-assist-v1.12\");", "t(\"01. CACHE_NAME === 'anest-assist-v1.13'\", ANEST_CFG.cacheName === \"anest-assist-v1.13\");"),
    ('ANEST_CFG.version === "1.12");', 'ANEST_CFG.version === "1.13");'),
])
wr(H, s)
w = rd(W)
w = bump(w, [("Anest Assist v1.12", "Anest Assist v1.13"), ('const CACHE_NAME = "anest-assist-v1.12";', 'const CACHE_NAME = "anest-assist-v1.13";')])
wr(W, w)
print("ok anest v1.13")
