# -*- coding: utf-8 -*-
"""Bloque 3 (fila 124) · Escriba 1.2 en Anest Assist v1.25 y TyO Assist v78.

Mismo cambio que patch_bloque3_escriba12.py, adaptado a las dos apps con estructura propia:
carga core/ra-scribe-1.2.js y .css, dictadoListo en mount() (hay URL del puente en este teléfono; oculta el
micrófono viejo), pruebas del Escriba a 1.2.0 y 20/20, una prueba nueva, tarjeta del Hub, caché, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_anest_tyo_escriba12.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

# ============================================================ Anest v1.24 -> v1.25 (93 -> 94 pruebas)
d = Doc("apps/anest/index.html")
d.rep("Anest Assist v1.24", "Anest Assist v1.25", 4)
d.rep('<span class="badge accent">v1.24</span>', '<span class="badge accent">v1.25</span>', 1)
d.rep("anest-assist-v1.24", "anest-assist-v1.25", 2)
d.rep('version: "1.24",', 'version: "1.25",', 1)
d.rep("Autodiagnóstico (93 pru", "Autodiagnóstico (94 pru", 1)
d.rep("Pruebas (93)</button>", "Pruebas (94)</button>", 1)
d.rep('href="../../core/ra-scribe-1.1.css"', 'href="../../core/ra-scribe-1.2.css"', 1)
d.rep('src="../../core/ra-scribe-1.1.js"', 'src="../../core/ra-scribe-1.2.js"', 1)
d.rep("        audio: { enabled: true },\n        transcribe: raScribeTranscribe,",
      '        audio: { enabled: true },\n        dictadoListo: function () { try { return !!lsGet("proxy_url", ""); } catch (e) { return false; } },\n        transcribe: raScribeTranscribe,', 1)
d.save()

s = Doc("apps/anest/selftest.js")
s.rep('t("01. CACHE_NAME === \'anest-assist-v1.24\'", ANEST_CFG.cacheName === "anest-assist-v1.24");',
      't("01. CACHE_NAME === \'anest-assist-v1.25\'", ANEST_CFG.cacheName === "anest-assist-v1.25");', 1)
s.rep('ANEST_CFG.version === "1.24");', 'ANEST_CFG.version === "1.25");', 1)
s.rep('RAScribe.version !== "1.1.0" || !RAC || !raScribeCtrl', 'RAScribe.version !== "1.2.0" || !RAC || !raScribeCtrl', 1)
s.rep("if (r.length !== 18 || !r.every", "if (r.length !== 20 || !r.every", 1)
s.rep("    return res;\n  };\n  }\n};", '''    t("94. v1.25 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo", (function () {
      if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
      raScribeCtrl.open();
      const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
      const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
      const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
      const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
      raScribeCtrl.close();
      return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
    })());
    return res;
  };
  }
};''', 1)
s.save()

w = Doc("apps/anest/sw.js")
w.rep("Anest Assist v1.24", "Anest Assist v1.25", 1)
w.rep('const CACHE_NAME = "anest-assist-v1.24";', 'const CACHE_NAME = "anest-assist-v1.25";', 1)
w.rep("ra-scribe-1.1.js", "ra-scribe-1.2.js", 1)
w.rep("ra-scribe-1.1.css", "ra-scribe-1.2.css", 1)
w.save()

# ============================================================ TyO v77 -> v78 (107 -> 108 pruebas)
d = Doc("apps/tyo/index.html")
d.rep('<span id="foot-version">v77 Intuitiva</span>', '<span id="foot-version">v78 Intuitiva</span>', 1)
d.rep('<h3 id="cfg-title">Ajustes <span class="ver-chip">v77</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v78</span></h3>', 1)
d.rep('      version: "77",\n      versionLabel: "v77 Intuitiva",', '      version: "78",\n      versionLabel: "v78 Intuitiva",', 1)
d.rep("Autodiagnóstico determinístico (107 pruebas)", "Autodiagnóstico determinístico (108 pruebas)", 1)
d.rep("Ejecutar pruebas (107)", "Ejecutar pruebas (108)", 1)
d.rep('href="../../core/ra-scribe-1.1.css"', 'href="../../core/ra-scribe-1.2.css"', 1)
d.rep('src="../../core/ra-scribe-1.1.js"', 'src="../../core/ra-scribe-1.2.js"', 1)
d.rep("            audio: { enabled: true },\n            transcribe: raScribeTranscribe,",
      '            audio: { enabled: true },\n            dictadoListo: function () { try { return !!localStorage.getItem("tyo_proxy_url"); } catch (e) { return false; } },\n            transcribe: raScribeTranscribe,', 1)
d.save()

s = Doc("apps/tyo/selftest.js")
s.rep("const coreOk = rCore.length === 18 && rCore.every", "const coreOk = rCore.length === 20 && rCore.every", 1)
s.rep('RAScribe.version === "1.1.0" && raScribeCtrl && coreOk', 'RAScribe.version === "1.2.0" && raScribeCtrl && coreOk', 1)
T = r'''
        addTest("108. v78 Escriba 1.2: «Dictado del médico» y «Escuchar consulta», paso directo a redactar solo sin datos personales y micrófono viejo oculto cuando el puente está listo",
          (() => {
            if (!window.RAScribe || RAScribe.version !== "1.2.0" || !raScribeCtrl) return false;
            raScribeCtrl.open();
            const bs = Array.from(document.querySelectorAll(".ras-bg.open button"));
            const dict = bs.find((x) => /Dictado del médico/.test(x.textContent || ""));
            const esc = bs.find((x) => /Escuchar consulta/.test(x.textContent || ""));
            const noRec = !bs.some((x) => /Detener y (transcribir|redactar)/.test(x.textContent || ""));
            raScribeCtrl.close();
            return !!dict && !!esc && noRec && RAScribe.needsReview({ ok: true, redactions: [], warnings: [] }) === false && RAScribe.needsReview({ ok: true, redactions: [{ tipo: "tel" }], warnings: [] }) === true && typeof raScribeCtrl.refreshMic === "function";
          })(), "");
'''
i = s.txt.index('addTest("107. v77')
j = s.txt.index('"");', i) + len('"");')
s.txt = s.txt[:j] + "\n" + T.rstrip("\n") + s.txt[j:]
s.save()

w = Doc("apps/tyo/sw.js")
w.rep('const CACHE_NAME = "tyo-assist-v77";', 'const CACHE_NAME = "tyo-assist-v78";', 1)
w.rep("ra-scribe-1.1.js", "ra-scribe-1.2.js", 1)
w.rep("ra-scribe-1.1.css", "ra-scribe-1.2.css", 1)
w.save()

# ============================================================ Hub, e2e y CLAUDE.md
h = Doc("index.html")
for app_name, old, new, n_old, n_new in (("Anest Assist", "v1.24", "v1.25", "93 pruebas", "94 pruebas"), ("TyO Assist", "v77", "v78", "107 pruebas", "108 pruebas")):
    i = h.txt.index('appName: "%s",' % app_name)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "%s"' % old, 'version: "%s"' % new, 1).replace('"%s"' % n_old, '"%s"' % n_new, 1)
    assert nb != blk and new in nb and n_new in nb, app_name
    h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
for a, b in (("'anest-assist-v1.24'", "'anest-assist-v1.25'"), ("'tyo-assist-v77'", "'tyo-assist-v78'")):
    assert e.txt.count(a) >= 1, a
    e.txt = e.txt.replace(a, b)
e.save()

c = Doc("CLAUDE.md")
c.rep("| anest | Anest Assist | v1.24 | 93 |", "| anest | Anest Assist | v1.25 | 94 |", 1)
c.rep("| tyo | TyO Assist | v77 | 107 |", "| tyo | TyO Assist | v78 | 108 |", 1)
c.save()
