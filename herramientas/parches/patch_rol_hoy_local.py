# -*- coding: utf-8 -*-
"""Rol de guardias con «hoy» local (México) en Psiq v1.24, Urg v1.23 y Anest v1.26.

Un solo cambio por app: el «hoy» del rol de guardias salía de new Date().toISOString() (hora UTC). En el centro de
México (UTC-6), después de las 18:00 el calendario marcaba como «hoy» el día siguiente; en Urg la insignia
«HOY GUARDIA» / «HOY POST-GUARDIA» cambiaba de día a esa hora y en Psiq la lista de próximas guardias se corría un día.
Ahora usan raHoyLocal() (fecha local del teléfono, como Agenda y Caja del Recetario). También el inicio por defecto
del rol y el nombre del archivo de respaldo. Sin claves nuevas; sin cambios clínicos.
+1 prueba por app, tarjeta del Hub, caché, e2e y CLAUDE.md.

Uso:  python herramientas/parches/patch_rol_hoy_local.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

UTC = "new Date().toISOString().slice(0, 10)"

# ============================================================ Psiq v1.23 -> v1.24 (79 -> 80 pruebas)
d = Doc("apps/psiq/index.html")
d.rep("Psiq Assist v1.23", "Psiq Assist v1.24", 2)
d.rep('<span class="pill-pre">PSIQ · </span>v1.23</span>', '<span class="pill-pre">PSIQ · </span>v1.24</span>', 1)
d.rep("Ejecutar 79 pruebas determinísticas", "Ejecutar 80 pruebas determinísticas", 1)
d.rep("    // Puras: rol compartido (Psiq usa pattern/anchor; las demás apps, cada/inicio).\n", '''    // v1.24: «hoy» con la fecha local (México), no UTC: después de las 18:00 el rol marcaba el día siguiente.
    function raHoyLocal(d) {
      const x = d instanceof Date ? d : new Date();
      return x.getFullYear() + "-" + String(x.getMonth() + 1).padStart(2, "0") + "-" + String(x.getDate()).padStart(2, "0");
    }
    // Puras: rol compartido (Psiq usa pattern/anchor; las demás apps, cada/inicio).
''', 1)
d.rep(UTC, "raHoyLocal()", 5)
d.rep('          get "raRolPsiq"() { return raRolPsiq; },', '''          get "raRolPsiq"() { return raRolPsiq; },
          get "raHoyLocal"() { return raHoyLocal; },''', 1)
d.save()

s = Doc("apps/psiq/selftest.js")
m = re.search(r"\}\]\n(\s*)\];\n(\s*)return tests;\n", s.txt)
assert m, "psiq: no encontré el final del arreglo de pruebas"
s.txt = s.txt[:m.start()] + '''}],
          ["v1.24 Rol de guardias: «hoy» con la fecha local de México, no UTC (después de las 18:00 marcaba el día siguiente)", () => {
            const noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
            const src = Array.from(document.scripts).map((x) => x.textContent || "").join("\\n");
            return raHoyLocal(noche) === "2026-12-14" && raHoyLocal(madrugada) === "2026-12-14" && /^\\d{4}-\\d{2}-\\d{2}$/.test(raHoyLocal()) &&
              !/new Date\\(\\)\\.toISOString\\(\\)\\.slice\\(0, ?10\\)/.test(src);
          }]
''' + m.group(1) + "];\n" + m.group(2) + "return tests;\n" + s.txt[m.end():]
s.save()

w = Doc("apps/psiq/sw.js")
w.rep("Psiq Assist v1.23", "Psiq Assist v1.24", 1)
w.rep('const CACHE_NAME = "psiq-assist-v1.23";', 'const CACHE_NAME = "psiq-assist-v1.24";', 1)
w.save()

# ============================================================ Urg v1.22 -> v1.23 (86 -> 87 pruebas), ES5
d = Doc("apps/urg/index.html")
d.rep("Urg Assist v1.22", "Urg Assist v1.23", 2)
d.rep('<span class="ver-chip">Urg v1.22</span>', '<span class="ver-chip">Urg v1.23</span>', 1)
d.rep("Autodiagnóstico Clínico Determinístico (86 pruebas)", "Autodiagnóstico Clínico Determinístico (87 pruebas)", 1)
d.rep("  /* Rol de Guardias (ra_v1_rol, compartido con las demás apps) */\n", '''  /* v1.23: «hoy» con la fecha local (México), no UTC: después de las 18:00 la insignia HOY GUARDIA cambiaba de día. */
  function raHoyLocal(d) {
    var x = d instanceof Date ? d : new Date();
    return x.getFullYear() + "-" + ("0" + (x.getMonth() + 1)).slice(-2) + "-" + ("0" + x.getDate()).slice(-2);
  }

  /* Rol de Guardias (ra_v1_rol, compartido con las demás apps) */
''', 1)
d.rep(UTC, "raHoyLocal()", 4)
d.rep('          get "raRolUrg"() { return raRolUrg; },', '''          get "raRolUrg"() { return raRolUrg; },
          get "raHoyLocal"() { return raHoyLocal; },''', 1)
d.save()

s = Doc("apps/urg/selftest.js")
s.rep("    var passed = results.filter(", '''    check("87. v1.23 Rol de guardias: «hoy» con la fecha local de México, no UTC (la insignia HOY GUARDIA cambiaba de día a las 18:00)", (function () {
      var noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
      var src = Array.prototype.map.call(document.scripts, function (x) { return x.textContent || ""; }).join("\\n");
      return raHoyLocal(noche) === "2026-12-14" && raHoyLocal(madrugada) === "2026-12-14" && /^\\d{4}-\\d{2}-\\d{2}$/.test(raHoyLocal()) &&
        !/new Date\\(\\)\\.toISOString\\(\\)\\.slice\\(0, ?10\\)/.test(src);
    })(), "");

    var passed = results.filter(''', 1)
s.save()

w = Doc("apps/urg/sw.js")
w.rep("Urg Assist v1.22", "Urg Assist v1.23", 1)
w.rep('const CACHE_NAME = "urg-assist-v1.22";', 'const CACHE_NAME = "urg-assist-v1.23";', 1)
w.save()

# ============================================================ Anest v1.25 -> v1.26 (94 -> 95 pruebas)
d = Doc("apps/anest/index.html")
d.rep("Anest Assist v1.25", "Anest Assist v1.26", 4)
d.rep('<span class="badge accent">v1.25</span>', '<span class="badge accent">v1.26</span>', 1)
d.rep("anest-assist-v1.25", "anest-assist-v1.26", 2)
d.rep('version: "1.25",', 'version: "1.26",', 1)
d.rep("Autodiagnóstico (94 pru", "Autodiagnóstico (95 pru", 1)
d.rep("Pruebas (94)</button>", "Pruebas (95)</button>", 1)
d.rep("  let rolCursor = new Date();\n\n  function renderGuardia(view) {", '''  let rolCursor = new Date();

  /* v1.26: «hoy» con la fecha local (México), no UTC: después de las 18:00 el rol marcaba el día siguiente. */
  function raHoyLocal(d) {
    const x = d instanceof Date ? d : new Date();
    return x.getFullYear() + "-" + String(x.getMonth() + 1).padStart(2, "0") + "-" + String(x.getDate()).padStart(2, "0");
  }

  function renderGuardia(view) {''', 1)
d.rep("const todayKey = new Date().toISOString().slice(0, 10);", "const todayKey = raHoyLocal();", 1)
d.rep("respaldo-anest-assist-${new Date().toISOString().slice(0,10)}.json", "respaldo-anest-assist-${raHoyLocal()}.json", 1)
d.rep('          get "ANEST_PROTOCOLS"() { return ANEST_PROTOCOLS; },', '''          get "ANEST_PROTOCOLS"() { return ANEST_PROTOCOLS; },
          get "raHoyLocal"() { return raHoyLocal; },''', 1)
assert "toISOString().slice(0, 10)" not in d.txt and "toISOString().slice(0,10)" not in d.txt
d.save()

s = Doc("apps/anest/selftest.js")
s.rep('t("01. CACHE_NAME === \'anest-assist-v1.25\'", ANEST_CFG.cacheName === "anest-assist-v1.25");',
      't("01. CACHE_NAME === \'anest-assist-v1.26\'", ANEST_CFG.cacheName === "anest-assist-v1.26");', 1)
s.rep('ANEST_CFG.version === "1.25");', 'ANEST_CFG.version === "1.26");', 1)
s.rep("    return res;\n  };\n  }\n};", '''    t("95. v1.26 Rol de guardias: «hoy» con la fecha local de México, no UTC (después de las 18:00 marcaba el día siguiente)", (function () {
      const noche = new Date(2026, 11, 14, 23, 59), madrugada = new Date(2026, 11, 14, 0, 1);
      const src = Array.from(document.scripts).map((x) => x.textContent || "").join("\\n");
      return raHoyLocal(noche) === "2026-12-14" && raHoyLocal(madrugada) === "2026-12-14" && /^\\d{4}-\\d{2}-\\d{2}$/.test(raHoyLocal()) &&
        !/new Date\\(\\)\\.toISOString\\(\\)\\.slice\\(0, ?10\\)/.test(src);
    })());
    return res;
  };
  }
};''', 1)
s.save()

w = Doc("apps/anest/sw.js")
w.rep("Anest Assist v1.25", "Anest Assist v1.26", 1)
w.rep('const CACHE_NAME = "anest-assist-v1.25";', 'const CACHE_NAME = "anest-assist-v1.26";', 1)
w.save()

# ============================================================ Hub, e2e y CLAUDE.md
h = Doc("index.html")
for app, old, new, n_old, n_new in (("psiq", "v1.23", "v1.24", "79 pruebas", "80 pruebas"),
                                    ("urg", "v1.22", "v1.23", "86 pruebas", "87 pruebas"),
                                    ("anest", "v1.25", "v1.26", "94 pruebas", "95 pruebas")):
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.index('\n        {\n          id:', i)
    blk = h.txt[i:j]
    nb = blk.replace('version: "%s"' % old, 'version: "%s"' % new, 1).replace('"%s"' % n_old, '"%s"' % n_new, 1)
    assert nb != blk and new in nb and n_new in nb, app
    h.txt = h.txt[:i] + nb + h.txt[j:]
h.save()

e = Doc("pruebas/e2e_ra.cjs")
for a, b in (("'psiq-assist-v1.23'", "'psiq-assist-v1.24'"), ("'urg-assist-v1.22'", "'urg-assist-v1.23'"), ("'anest-assist-v1.25'", "'anest-assist-v1.26'")):
    assert e.txt.count(a) >= 1, a
    e.txt = e.txt.replace(a, b)
e.save()

c = Doc("CLAUDE.md")
c.rep("| psiq | Psiq Assist | v1.23 | 79 |", "| psiq | Psiq Assist | v1.24 | 80 |", 1)
c.rep("| urg | Urg Assist | v1.22 | 86 |", "| urg | Urg Assist | v1.23 | 87 |", 1)
c.rep("| anest | Anest Assist | v1.25 | 94 |", "| anest | Anest Assist | v1.26 | 95 |", 1)
c.save()
