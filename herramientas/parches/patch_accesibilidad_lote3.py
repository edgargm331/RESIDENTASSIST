# -*- coding: utf-8 -*-
"""Lote de accesibilidad 3 (22 dic 2026): lo que aparece al tocar y no tenía nombre para lector de pantalla (VoiceOver).
Lo encontraron pruebas/accesibilidad_tocar.cjs (toca cada pantalla) y el barrido del código (pruebas/nombres-lector.test.cjs,
que ve también las pantallas que piden datos antes).
  · Anest v1.32: «Modalidad de estudio» en Vision IA (su etiqueta visible no estaba enlazada al campo), la cantidad a surtir
    de cada medicamento de la receta (VoiceOver leía solo el número) y las flechas «◀ ▶» del rol de guardias.
  · ENARM v1.22 y USMLE v1.11: las flechas «Anterior» y «Siguiente» del simulacro (botones de solo ícono), igual que ya las
    tiene MIR.
  · Ritmo v1.4: el interruptor «En cualquier momento» (su <label> no tenía texto).
MG v1.25 (la Historia clínica) va en su propio parche. El Recetario queda fuera: sus 12 pendientes van en su propia versión.
Solo para lector de pantalla: sin cambios visuales ni clínicos y sin claves nuevas. Cada app: versión visible, caché, contador
de pruebas, +1 prueba, tarjeta del Hub, e2e y CLAUDE.md; README y la tabla del plan donde estaban al día (ENARM y USMLE).
Guarda todo al final y solo si todos los reemplazos cuadran.

Uso:  python herramientas/parches/patch_accesibilidad_lote3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc, ROOT

DOCS = {}


def D(rel):
    """Un solo Doc por archivo durante toda la corrida (el Hub, el e2e y CLAUDE.md los tocan varias apps)."""
    if rel not in DOCS:
        DOCS[rel] = Doc(rel)
    return DOCS[rel]


def tarjeta_hub(app, old, new, n_old, n_new):
    h = D("index.html")
    i = h.txt.index('          id: "%s",' % app)
    j = h.txt.find("\n        {\n          id:", i)
    j = len(h.txt) if j < 0 else j
    blk = h.txt[i:j]
    assert blk.count('version: "v%s"' % old) == 1 and blk.count('"%d pruebas"' % n_old) == 1, (app, "tarjeta del Hub")
    h.txt = h.txt[:i] + blk.replace('version: "v%s"' % old, 'version: "v%s"' % new).replace('"%d pruebas"' % n_old, '"%d pruebas"' % n_new) + h.txt[j:]


# ---------- Anest v1.32 ----------
d = D("apps/anest/index.html")
for a, b, k in [("Anest Assist v1.31", "Anest Assist v1.32", 4),
                ('<span class="badge accent">v1.31</span>', '<span class="badge accent">v1.32</span>', 1),
                ("anest-assist-v1.31", "anest-assist-v1.32", 2),
                ('version: "1.31",', 'version: "1.32",', 1),
                ("Autodiagnóstico (100 pru", "Autodiagnóstico (101 pru", 1),
                ("Pruebas (100)</button>", "Pruebas (101)</button>", 1),
                ('<label>Modalidad de estudio</label><select id="vis-mode">', '<label for="vis-mode">Modalidad de estudio</label><select id="vis-mode">', 1),
                ('<input type="number" class="rx-m-qty" data-mid="${m.id}" value="${sel.qty}"', '<input type="number" class="rx-m-qty" data-mid="${m.id}" aria-label="Cantidad a surtir de ${esc(m.nombre)}" value="${sel.qty}"', 1),
                ('<button class="btn sm" id="rol-prev">◀</button><button class="btn sm" id="rol-next">▶</button>',
                 '<button class="btn sm" id="rol-prev" aria-label="Mes anterior">◀</button><button class="btn sm" id="rol-next" aria-label="Mes siguiente">▶</button>', 1)]:
    d.rep(a, b, k)
s = D("apps/anest/selftest.js")
s.rep("t(\"01. CACHE_NAME === 'anest-assist-v1.31'\", ANEST_CFG.cacheName === \"anest-assist-v1.31\");",
      "t(\"01. CACHE_NAME === 'anest-assist-v1.32'\", ANEST_CFG.cacheName === \"anest-assist-v1.32\");")
s.rep('ANEST_CFG.version === "1.31"', 'ANEST_CFG.version === "1.32"')
s.rep("    return res;\n  };\n  }\n};", '''    t("101. v1.32 Accesibilidad: «Modalidad de estudio» (Vision IA), las flechas del rol y la cantidad a surtir de cada medicamento de la receta tienen nombre para lector de pantalla", (function () {
      const prevF = lsGet("fichas_v1", null), prevA = lsGet("ficha_active_id", null), prevRx = activeRxView;
      const vistaPrevia = document.querySelector("#guardia-subnav .chip-btn.active");
      let vision = false, rol = false, cantidades = false;
      try {
        document.querySelector('#guardia-subnav [data-gview="vision"]').click();
        const l = document.querySelector('label[for="vis-mode"]');
        vision = !!l && !!$("vis-mode") && l.textContent.trim() === "Modalidad de estudio";
        document.querySelector('#guardia-subnav [data-gview="rol"]').click();
        rol = $("rol-prev").getAttribute("aria-label") === "Mes anterior" && $("rol-next").getAttribute("aria-label") === "Mes siguiente";
        lsSet("fichas_v1", JSON.stringify([{ id: "px_a11y", ini: "A.B.", sala: "Qx-1", edad: 45, sexo: "M", peso: 75, talla: 170, cr: 0.9, isDemo: false }]));
        lsSet("ficha_active_id", "px_a11y");
        renderRxTab("receta");
        const c = [...document.querySelectorAll("#rx-stage .rx-m-qty")].map((x) => x.getAttribute("aria-label") || "");
        cantidades = c.length === RX_CATALOG.length && c.every((x, i) => x === "Cantidad a surtir de " + RX_CATALOG[i].nombre) && new Set(c).size === c.length;
      } finally {
        if (prevF === null) localStorage.removeItem(ANEST_CFG.prefix + "fichas_v1"); else lsSet("fichas_v1", prevF);
        if (prevA === null) localStorage.removeItem(ANEST_CFG.prefix + "ficha_active_id"); else lsSet("ficha_active_id", prevA);
        renderRxTab(prevRx);
        if (vistaPrevia) vistaPrevia.click();
      }
      return vision && rol && cantidades;
    })());
''' + "    return res;\n  };\n  }\n};")
w = D("apps/anest/sw.js")
w.rep('const CACHE_NAME = "anest-assist-v1.31";', 'const CACHE_NAME = "anest-assist-v1.32";')
w.rep("Anest Assist v1.31", "Anest Assist v1.32")
tarjeta_hub("anest", "1.31", "1.32", 100, 101)
D("pruebas/e2e_ra.cjs").rep("'anest-assist-v1.31'", "'anest-assist-v1.32'", 3)
c = D("CLAUDE.md")
c.rep("| anest | Anest Assist | v1.31 | 100 |", "| anest | Anest Assist | v1.32 | 101 |")
c.rep(" + «Pruebas» desde Guardia sin trabarse: una sola corrida a la vez [v1.31]) |",
      " + «Pruebas» desde Guardia sin trabarse: una sola corrida a la vez [v1.31] + «Modalidad de estudio» de Vision IA, las flechas del rol y la cantidad a surtir de cada medicamento con nombre para lector de pantalla [v1.32]) |")

# ---------- Ritmo v1.4 ----------
d = D("apps/ritmo/index.html")
d.rep("<b>Ritmo v1.3</b>", "<b>Ritmo v1.4</b>")
d.rep("Autodiagnóstico (20 pruebas)", "Autodiagnóstico (21 pruebas)")
d.rep('<input id="fAnytime" type="checkbox">', '<input id="fAnytime" type="checkbox" aria-label="En cualquier momento">')
a = D("apps/ritmo/app.js")
a.rep("// Ritmo v1.3 — integrado", "// Ritmo v1.4 — integrado")
a.rep("const RITMO_CFG = { version: '1.3', cacheName: 'ritmo-v1.3' };", "const RITMO_CFG = { version: '1.4', cacheName: 'ritmo-v1.4' };")
a.rep("t('01. RITMO_CFG.cacheName === \"ritmo-v1.3\"', () => RITMO_CFG.cacheName === 'ritmo-v1.3' && RITMO_CFG.version === '1.3');",
      "t('01. RITMO_CFG.cacheName === \"ritmo-v1.4\"', () => RITMO_CFG.cacheName === 'ritmo-v1.4' && RITMO_CFG.version === '1.4');")
a.rep("// ---------- Autodiagnóstico determinístico (20 pruebas) ----------", "// ---------- Autodiagnóstico determinístico (21 pruebas) ----------")
a.rep("\n  const results = [];\n  for (const [name, fn] of tests) {", '''
  t("21. v1.4 Accesibilidad: el interruptor «En cualquier momento» de la actividad dice su nombre al lector de pantalla", () => {
    const el = document.getElementById('fAnytime');
    return !!el && el.type === 'checkbox' && el.getAttribute('aria-label') === 'En cualquier momento';
  });

  const results = [];
  for (const [name, fn] of tests) {''')
D("apps/ritmo/sw.js").rep("const CACHE = 'ritmo-v1.3';", "const CACHE = 'ritmo-v1.4';")
tarjeta_hub("ritmo", "1.3", "1.4", 20, 21)
D("CLAUDE.md").rep("| ritmo | Ritmo | v1.3 | 20 |", "| ritmo | Ritmo | v1.4 | 21 |")
D("CLAUDE.md").rep("; también los campos de nombre de esas hojas [`aria-label`, v1.3]) |", "; también los campos de nombre de esas hojas [`aria-label`, v1.3] y el interruptor «En cualquier momento» [v1.4]) |")
r = D("pruebas/e2e_ra.cjs")
r.rep("Ritmo v1.3 abre con caches ritmo-v1.3, lee MG/Rol y pasa 20/20 pruebas", "Ritmo v1.4 abre con caches ritmo-v1.4, lee MG/Rol y pasa 21/21 pruebas")
r.rep("'ritmo-v1.3'", "'ritmo-v1.4'", 2)
r.rep("r.self === '20/20'", "r.self === '21/21'")

# ---------- ENARM v1.22 y USMLE v1.11 ----------
FLECHA_V = '''data-sx="prev"' + (sim.i <= ini ? " disabled" : "") + '><svg class="ic"><use href="#i-left"/></svg></button>'''
FLECHA_N = '''data-sx="prev"' + (sim.i <= ini ? " disabled" : "") + ' aria-label="Anterior"><svg class="ic"><use href="#i-left"/></svg></button>'''
# «Siguiente» solo lleva aria-label mientras es flecha; en la última pregunta ya dice «Terminar» (o «Cerrar bloque») con texto.
SIG = {
    "enarm": ('''data-sx="next">' + (sim.i + 1 >= fin && (sim.bloques !== 2 || sim.bloque === 2) ? "Terminar" : '<svg class="ic"><use href="#i-right"/></svg>') + "</button></div>";''',
              '''data-sx="next"' + (sim.i + 1 >= fin && (sim.bloques !== 2 || sim.bloque === 2) ? ">Terminar" : ' aria-label="Siguiente"><svg class="ic"><use href="#i-right"/></svg>') + "</button></div>";'''),
    "usmle": ('''data-sx="next">' + (ultimo ? (sim.bloque < sim.bloques ? "Cerrar bloque" : "Terminar") : '<svg class="ic"><use href="#i-right"/></svg>') + "</button></div>";''',
              '''data-sx="next"' + (ultimo ? (sim.bloque < sim.bloques ? ">Cerrar bloque" : ">Terminar") : ' aria-label="Siguiente"><svg class="ic"><use href="#i-right"/></svg>') + "</button></div>";'''),
}
PRUEBA = '''        await t("81. Accesibilidad: en el simulacro todos los botones tienen nombre para lector de pantalla, también las flechas «Anterior» y «Siguiente»", () => {
          const box = $("run-body"), previo = box.innerHTML;
          try {
            S.sim = nuevoSim("%s", armarSimulacro(S.D, "%s", %d, mulberry32(4)), %d); S.sim.i = 1; drawSim();
            const nombre = (x) => (x.getAttribute("aria-label") || x.textContent).trim(), sx = (a) => box.querySelector('[data-sx="' + a + '"]');
            const b = Array.from(box.querySelectorAll("button")), flechas = nombre(sx("prev")) === "Anterior" && nombre(sx("next")) === "Siguiente";
            S.sim.i = %s; drawSim();
            return b.length > 7 && b.every(nombre) && flechas && nombre(sx("next")) === "%s" && !sx("next").hasAttribute("aria-label");
          } finally { S.sim = null; box.innerHTML = previo; }
        });
'''
for app, cfg, nombre, old, new, sim in [("enarm", "ENARM_CFG", "ENARM", "1.21", "1.22", ("mini", "mini", 50, 54, "S.sim.items.length - 1", "Terminar")),
                                        ("usmle", "USMLE_CFG", "USMLE", "1.10", "1.11", ("medio", "medio", 40, 30, "rangoBloque(S.sim)[1] - 1", "Cerrar bloque"))]:
    d = D("apps/%s/index.html" % app)
    d.rep('const %s = { id: "%s", version: "%s", cacheName: "%s-v%s",' % (cfg, app, old, app, old), 'const %s = { id: "%s", version: "%s", cacheName: "%s-v%s",' % (cfg, app, new, app, new))
    d.rep("tests: 81,", "tests: 82,")
    d.rep("Autodiagnóstico (81 pruebas)", "Autodiagnóstico (82 pruebas)")
    d.rep("Ejecutar pruebas (81)", "Ejecutar pruebas (82)")
    d.rep('<span id="about-ver">v%s</span>' % old, '<span id="about-ver">v%s</span>' % new)
    d.rep('<div class="app-foot">%s Assist v%s ·' % (nombre, old), '<div class="app-foot">%s Assist v%s ·' % (nombre, new))
    if app == "usmle":
        d.rep('id="ver-pill">v%s</span>' % old, 'id="ver-pill">v%s</span>' % new)
    d.rep(FLECHA_V, FLECHA_N)
    d.rep(SIG[app][0], SIG[app][1])
    d.rep('          get "armarSimulacro"() { return armarSimulacro; },\n', '          get "armarSimulacro"() { return armarSimulacro; },\n          get "drawSim"() { return drawSim; },\n')
    s = D("apps/%s/selftest.js" % app)
    if app == "enarm":  # su prueba del pie fija la versión
        s.rep("return /v1\\.21/.test(pie)", "return /v1\\.22/.test(pie)")
    s.rep('        await t("81. Sin diálogos nativos y contador', PRUEBA % sim + '        await t("82. Sin diálogos nativos y contador')
    D("apps/%s/sw.js" % app).rep('const CACHE_NAME = "%s-v%s";' % (app, old), 'const CACHE_NAME = "%s-v%s";' % (app, new))
    tarjeta_hub(app, old, new, 81, 82)
    D("CLAUDE.md").rep("| %s | %s Assist | v%s | 81 |" % (app, nombre, old), "| %s | %s Assist | v%s | 82 |" % (app, nombre, new))
    D("README.md").rep("%s Assist v%s (81 pruebas," % (nombre, old), "%s Assist v%s (82 pruebas," % (nombre, new))
c = D("CLAUDE.md")
c.rep("disponibles en Casos y opcionales desde Hoy para bloques rápidos y simulacros. |", "disponibles en Casos y opcionales desde Hoy para bloques rápidos y simulacros. En el simulacro, las flechas «Anterior» y «Siguiente» tienen nombre para lector de pantalla (v1.22). |")
c.rep("Los 471 casos, 876 preguntas y 50 perlas están en revisión clínica (fila 123). |", "Los 471 casos, 876 preguntas y 50 perlas están en revisión clínica (fila 123). En el examen, las flechas «Anterior» y «Siguiente» tienen nombre para lector de pantalla (v1.11). |")
# El plan mezcla finales de renglón (CRLF y LF): se edita por bytes para no tocar los demás renglones.
PLAN = os.path.join(ROOT, "docs/Resident-Assist-plan.md")
with open(PLAN, "rb") as fh:
    plan = fh.read()
for viejo, nuevo in [("| v1.21 (81 pruebas, caché `enarm-v1.21`).", "| v1.22 (82 pruebas, caché `enarm-v1.22`)."),
                     ("| v1.10 (81 pruebas más integridad, caché `usmle-v1.10`).", "| v1.11 (82 pruebas más integridad, caché `usmle-v1.11`).")]:
    assert plan.count(viejo.encode("utf-8")) == 1, viejo
    plan = plan.replace(viejo.encode("utf-8"), nuevo.encode("utf-8"))

e = D("pruebas/e2e_ra.cjs")
e.rep("// ENARM Assist v1.21,", "// ENARM Assist v1.22,")
e.rep("ok('ENARM v1.21: autodiagnóstico 81/81 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '82/82'", "ok('ENARM v1.22: autodiagnóstico 82/82 + integridad, chips #f-dif/#f-vol y buscador #f-q', enSelf === '83/83'")
e.rep("caches.open('enarm-v1.21')", "caches.open('enarm-v1.22')")
e.rep("ok('ENARM v1.21: caché enarm-v1.21 con", "ok('ENARM v1.22: caché enarm-v1.22 con")
e.rep("// USMLE Assist v1.10,", "// USMLE Assist v1.11,")
e.rep("ok('USMLE v1.10 · autodiagnóstico 81/81 + integridad', usSelf === '82/82'", "ok('USMLE v1.11 · autodiagnóstico 82/82 + integridad', usSelf === '83/83'")
e.rep("caches.open('usmle-v1.10')", "caches.open('usmle-v1.11')")
e.rep("ok('USMLE: caché usmle-v1.10 con", "ok('USMLE: caché usmle-v1.11 con")
i = D("pruebas/e2e_inicio_acceso_planes.cjs")
i.rep("// 5D. ENARM Assist v1.21,", "// 5D. ENARM Assist v1.22,")
i.rep('"ENARM v1.21 mantiene 547 casos', '"ENARM v1.22 mantiene 547 casos')

for x in DOCS.values():
    x.save()
with open(PLAN, "wb") as fh:
    fh.write(plan)
print("ok docs/Resident-Assist-plan.md")
print("anest 1.31 -> 1.32 · 100 -> 101 | ritmo 1.3 -> 1.4 · 20 -> 21 | enarm 1.21 -> 1.22 · 81 -> 82 | usmle 1.10 -> 1.11 · 81 -> 82")
