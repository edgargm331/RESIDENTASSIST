# -*- coding: utf-8 -*-
"""MG v1.25 · Accesibilidad de la Historia clínica NOM-004 (22 dic 2026).
Salió de la medición del lote 3: todo tenía nombre, pero con lector de pantalla (VoiceOver) no se distinguía de qué era.
  · Los 11 aparatos y sistemas y las 11 secciones con estado: el grupo dice su nombre y cada botón también
    («Positivo, Respiratorio»), y se anuncia cuál está marcado (`aria-pressed`, como los botones M/F de la ficha). Antes el
    estado elegido solo se notaba por el color.
  · Los 11 «Detalle» dicen su aparato y las 5 «Notas» su sección.
  · En las 10 listas, cada renglón dice de qué lista y qué número es («Padecimiento, Enfermedades crónicas 1»), y también
    «Agregar» y «Quitar».
Solo para lector de pantalla: sin cambios visuales, clínicos ni de datos, y sin claves nuevas. Las otras 13 apps con Historia
clínica (`RAHCUi`) no lo necesitan: ahí ningún campo repite nombre.
App: versión visible, CACHE_NAME, contador de pruebas (161) y +1 prueba. Fuera: tarjeta del Hub, e2e y CLAUDE.md.
Guarda todo al final y solo si todos los reemplazos cuadran.

Uso:  python herramientas/parches/patch_mg_v1.25.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

OLD, NEW, N_OLD, N_NEW = "1.24", "1.25", 160, 161

# ---------- apps/mg/index.html ----------
d = Doc("apps/mg/index.html")
d.rep("MG Assist v%s" % OLD, "MG Assist v%s" % NEW, 3)
d.rep('<span class="spec-pill">MG · v%s</span>' % OLD, '<span class="spec-pill">MG · v%s</span>' % NEW, 1)
d.rep('version: "%s", prefix:' % OLD, 'version: "%s", prefix:' % NEW, 1)
d.rep("(%d pruebas)" % N_OLD, "(%d pruebas)" % N_NEW, 1)
d.rep("Ejecutar pruebas (%d)" % N_OLD, "Ejecutar pruebas (%d)" % N_NEW, 1)

# Un campo puede llevar un nombre propio para lector de pantalla, distinto de su etiqueta visible.
d.rep('''        const a = 'data-hc="' + p + '" data-t="' + tipo + '"';
''', '''        const a = 'data-hc="' + p + '" data-t="' + tipo + '"' + (opt.aria ? ' aria-label="' + escapeHtml(opt.aria) + '"' : "");
''')

# Botones de estado: de quién son (aparato o sección) y cuál está marcado.
d.rep('''      function hcEstSegHtml(p, secId, label) {
''', '''      /* v1.25 · Lector de pantalla: `de` es el aparato o la sección. El grupo y cada botón lo dicen, y aria-pressed anuncia cuál está marcado. */
      function hcEstSegHtml(p, secId, label, de) {
''')
d.rep('''          '<div class="hc-seg" role="group"' + (label ? ' aria-label="' + escapeHtml(label) + '"' : "") + ">" +
''', '''          '<div class="hc-seg" role="group" aria-label="' + escapeHtml(label ? label + ": " + de : de) + '">' +
''')
d.rep('''(o[0] === cur ? " is-active" : "") + '" data-hc-seg-path="' + p + '" data-hc-seg-val="' + o[0] + '" title="' ''',
      '''(o[0] === cur ? " is-active" : "") + '" aria-pressed="' + (o[0] === cur ? "true" : "false") + '" aria-label="' + escapeHtml((HC_SEG_SHORT[o[0]] || o[1]) + ", " + de) + '" data-hc-seg-path="' + p + '" data-hc-seg-val="' + o[0] + '" title="' ''')
d.rep('''      const hcEstSel = (p, secId) => hcEstSegHtml(p, secId, "Estado de esta sección");
''', '''      const hcSecNombre = (id) => (RAHC.secciones.find((s) => s.id === id) || { etiqueta: "" }).etiqueta;
      const hcEstSel = (p, secId, de) => hcEstSegHtml(p, secId, "Estado de esta sección", de || hcSecNombre(Object.keys(HC_EST_PATH).find((k) => HC_EST_PATH[k] === p)));
''')
d.rep('''hcEstSel("app.alergias.estado")''', '''hcEstSel("app.alergias.estado", "", "Alergias")''')
d.rep('''hcEstSegHtml("sistemas." + s[0] + ".estado", "sistemas", "") +''', '''hcEstSegHtml("sistemas." + s[0] + ".estado", "sistemas", "", s[1]) +''')
d.rep('''"Detalle", "txt", { ph: "Hallazgos o síntomas..." })''', '''"Detalle", "txt", { ph: "Hallazgos o síntomas...", aria: "Detalle, " + s[1] })''')
for sec in ("ahf", "apnp", "app", "ago"):
    d.rep('hcCampo("%s.texto", "Notas", "area")' % sec, 'hcCampo("%s.texto", "Notas", "area", { aria: "Notas, " + hcSecNombre("%s") })' % (sec, sec))
d.rep('hcCampo("pronostico.texto", "Notas", "area", { rows: 2 })', 'hcCampo("pronostico.texto", "Notas", "area", { rows: 2, aria: "Notas, " + hcSecNombre("pronostico") })')

# Listas: cada renglón dice de qué lista y qué número es; «Agregar» y «Quitar» también.
d.rep('''          h += '<div class="hc-item">' + campos.map((c) => hcCampo(p + "." + i + "." + c.k, c.l, c.t || "txt", c)).join("") +
            '<button type="button" class="btn btn-ghost-gold btn-sm" data-hc-del="' + p + '" data-i="' + i + '">Quitar</button></div>';
''', '''          const de = titulo + " " + (i + 1); /* v1.25: para lector de pantalla, «Padecimiento, Enfermedades crónicas 1» */
          h += '<div class="hc-item">' + campos.map((c) => hcCampo(p + "." + i + "." + c.k, c.l, c.t || "txt", Object.assign({}, c, { aria: c.l + ", " + de }))).join("") +
            '<button type="button" class="btn btn-ghost-gold btn-sm" data-hc-del="' + p + '" data-i="' + i + '" aria-label="' + escapeHtml("Quitar, " + de) + '">Quitar</button></div>';
''')
d.rep('''data-hc-add="' + p + '"><svg class="ic"><use href="#i-plus"/></svg>Agregar</button>';''',
      '''data-hc-add="' + p + '" aria-label="' + escapeHtml("Agregar, " + titulo) + '"><svg class="ic"><use href="#i-plus"/></svg>Agregar</button>';''')

# Al tocar un estado, el anuncio cambia junto con el color.
d.rep('''        wrap.querySelectorAll(".hc-seg-btn").forEach((b) => b.classList.toggle("is-active", b.dataset.hcSegVal === val));
''', '''        wrap.querySelectorAll(".hc-seg-btn").forEach((b) => { const on = b.dataset.hcSegVal === val; b.classList.toggle("is-active", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
''')

# ---------- apps/mg/selftest.js ----------
s = Doc("apps/mg/selftest.js")
s.rep('''            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA", "mg-tpl-q": "Buscar plantilla por padecimiento, fármaco o CIE-10"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }]
        ];
''', '''            const esperado = {"nota-output": "Nota clínica generada", "ai-diff-proposed": "Propuesta de la IA", "mg-tpl-q": "Buscar plantilla por padecimiento, fármaco o CIE-10"};
            return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute("aria-label") === esperado[id]; });
          }],
          ["v1.25 Accesibilidad: en la Historia clínica cada estado dice de qué aparato o sección es y cuál está marcado, y ningún campo ni botón repite nombre", () => {
            const rawHc = localStorage.getItem(HC_KEY), sF = fichas, sA = activeFichaId, sAb = hcAbiertos, hadOpen = $("modal-hc").classList.contains("open");
            try {
              fichas = [{ id: "ra-test-lector", nombre: "Ana López", edad: 50, sexo: "F", expiresAt: Date.now() + 3600000 }];
              hcAbrir("ra-test-lector");
              const f = $("hc-form"), EST = "sistemas.respiratorio.estado";
              /* dos renglones en una lista y uno en cada una de las demás */
              ["app.cronicos"].concat([...f.querySelectorAll("[data-hc-add]")].map((b) => b.dataset.hcAdd)).forEach((l) => f.querySelector('[data-hc-add="' + l + '"]').click());
              const nombre = (el) => (el.getAttribute("aria-label") || (el.tagName === "BUTTON" ? el.textContent : el.closest("label").firstChild.textContent)).trim();
              const sinRepetir = (sel) => {
                const n = [...f.querySelectorAll(sel)].filter((el) => !el.closest('[aria-hidden="true"]')).map(nombre);
                return n.length > 0 && n.every(Boolean) && new Set(n).size === n.length;
              };
              const boton = (v) => f.querySelector('[data-hc-seg-path="' + EST + '"][data-hc-seg-val="' + v + '"]');
              const marcado = () => [...boton("negado").parentElement.children].filter((b) => b.getAttribute("aria-pressed") === "true").map((b) => b.getAttribute("aria-label")).join();
              const antes = marcado();
              boton("positivo").click();
              const despues = marcado();
              f.querySelector('[data-hc-sis-all="negado"]').click();
              const grupos = [...f.querySelectorAll('.hc-seg[role="group"]')].map((g) => g.getAttribute("aria-label"));
              return antes === "Pendiente, Respiratorio" && despues === "Positivo, Respiratorio" && marcado() === despues &&
                grupos.length === RAHC.sistemas.length + 11 && grupos.every(Boolean) && new Set(grupos).size === grupos.length &&
                grupos.includes("Respiratorio") && grupos.includes("Estado de esta sección: Antecedentes heredofamiliares") && grupos.includes("Estado de esta sección: Alergias") &&
                nombre(f.querySelector('[data-hc="sistemas.respiratorio.texto"]')) === "Detalle, Respiratorio" &&
                nombre(f.querySelector('[data-hc="app.cronicos.1.texto"]')) === "Padecimiento, Enfermedades crónicas 2" &&
                nombre(f.querySelector('[data-hc-del="app.cronicos"][data-i="1"]')) === "Quitar, Enfermedades crónicas 2" &&
                sinRepetir("input, select, textarea") && sinRepetir("button");
            } finally {
              clearTimeout(hcTimer);
              $("modal-hc").classList.toggle("open", hadOpen);
              hcAbiertos = sAb; hcDoc = null; hcFichaId = null; hcSucio = false; $("hc-form").innerHTML = "";
              if ($("hc-nav")) $("hc-nav").innerHTML = "";
              hcMensaje("", "");
              fichas = sF; activeFichaId = sA;
              if (rawHc === null) localStorage.removeItem(HC_KEY); else localStorage.setItem(HC_KEY, rawHc);
            }
          }]
        ];
''')

# ---------- apps/mg/sw.js ----------
w = Doc("apps/mg/sw.js")
w.rep('const CACHE_NAME = "mg-assist-v%s";' % OLD, 'const CACHE_NAME = "mg-assist-v%s";' % NEW)
w.rep("MG Assist v%s" % OLD, "MG Assist v%s" % NEW)

# ---------- pruebas/e2e_ra.cjs ----------
e = Doc("pruebas/e2e_ra.cjs")
e.rep("'mg-assist-v%s'" % OLD, "'mg-assist-v%s'" % NEW, 2)

# ---------- index.html (tarjeta del Hub) ----------
h = Doc("index.html")
i = h.txt.index('          id: "mg",')
j = h.txt.index("\n        {\n          id:", i)
blk = h.txt[i:j]
assert blk.count('version: "v%s"' % OLD) == 1 and blk.count('"%d pruebas"' % N_OLD) == 1, "tarjeta del Hub"
h.txt = h.txt[:i] + blk.replace('version: "v%s"' % OLD, 'version: "v%s"' % NEW).replace('"%d pruebas"' % N_OLD, '"%d pruebas"' % N_NEW) + h.txt[j:]

# ---------- CLAUDE.md ----------
c = Doc("CLAUDE.md")
c.rep("| mg | MG Assist | v%s | %d |" % (OLD, N_OLD), "| mg | MG Assist | v%s | %d |" % (NEW, N_NEW))
c.rep(" + nombre para lector de pantalla [`aria-label`] en el buscador rápido (v1.23) y en la nota, la propuesta de la IA y el buscador de plantillas (v1.24)) |",
      " + nombre para lector de pantalla [`aria-label`] en el buscador rápido (v1.23), en la nota, la propuesta de la IA y el buscador de plantillas (v1.24) y en la HC NOM-004, donde cada estado dice además de qué aparato o sección es y cuál está marcado [`aria-pressed`] (v1.25)) |")

for x in (d, s, w, e, h, c):
    x.save()
print("MG", OLD, "->", NEW, "·", N_OLD, "->", N_NEW, "pruebas")
