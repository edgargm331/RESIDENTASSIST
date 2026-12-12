# -*- coding: utf-8 -*-
"""MG Assist v1.14 · Inicio minimalista (mismo criterio «Guardia primero» del Hub v0.29).

Un solo cambio: en pantallas < 860 px el Inicio de MG se compacta.
  - Atajos, tarjetas resumen, banner de nota y accesos rápidos más bajos (sin texto de relleno).
  - Las escalas de consulta (8) quedan abiertas; los otros 6 grupos (Crónicos, Salud mental,
    Prevención, Materno-infantil, Documentos y Protocolos) se pliegan y se abren con un toque.
    Lo que abras se recuerda en la clave nueva `ra_v1_mg_home_fold`.
No se borra ni renombra ningún id, clave ni contenido clínico. En computadora no cambia nada.

Uso:  python herramientas/parches/patch_mg_v1.14.py
"""
import io
import os
import re
import sys

ROOT = os.environ.get("RA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ONLY = os.environ.get("RA_ONLY")  # opcional: aplicar solo a un archivo (para preparar commits)


def load(rel):
    with io.open(os.path.join(ROOT, rel), "r", encoding="utf-8", newline="") as f:
        return f.read()


def save(rel, txt):
    with io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="") as f:
        f.write(txt)


class Doc:
    def __init__(self, rel):
        self.rel = rel
        self.txt = load(rel)
        self.crlf = "\r\n" in self.txt
        if self.crlf:
            self.txt = self.txt.replace("\r\n", "\n")

    def rep(self, old, new, veces=1):
        n = self.txt.count(old)
        if n != veces:
            sys.exit("[%s] se esperaban %d coincidencias y hay %d:\n%s" % (self.rel, veces, n, old[:160]))
        self.txt = self.txt.replace(old, new)

    def save(self):
        out = self.txt.replace("\n", "\r\n") if self.crlf else self.txt
        save(self.rel, out)
        print("ok", self.rel)


def want(rel):
    return not ONLY or ONLY == rel


# ---------------------------------------------------------------- apps/mg/index.html
if want("apps/mg/index.html"):
    d = Doc("apps/mg/index.html")
    d.rep('MG Assist v1.13 · Tema "Base44"', 'MG Assist v1.14 · Tema "Base44"')
    d.rep('<span class="spec-pill">MG · v1.13</span>', '<span class="spec-pill">MG · v1.14</span>')
    d.rep('<strong>MG Assist v1.13</strong>', '<strong>MG Assist v1.14</strong>')
    d.rep('Ajustes · MG Assist v1.13', 'Ajustes · MG Assist v1.14')
    d.rep('Autodiagnóstico determinístico (149 pruebas)', 'Autodiagnóstico determinístico (150 pruebas)')
    d.rep('Ejecutar pruebas (149)', 'Ejecutar pruebas (150)')
    d.rep('version: "1.13", prefix: "ra_v1_" }', 'version: "1.14", prefix: "ra_v1_" }')

    css = '''
    /* ---------- v1.14 · Inicio minimalista en teléfono (< 860 px) ---------- */
    .mg-fold-chev { display: none; }
    @media (max-width: 859.98px) {
      .quick-chip { height: 36px; padding: 0 12px; font-size: 12.5px; }
      #tab-calc > .pad { padding-top: 12px; padding-bottom: 14px; }
      #tab-calc .kpi-grid { gap: 8px; margin-top: 10px; }
      #tab-calc .kpi-card { min-height: 0; display: grid; grid-template-columns: auto minmax(0, 1fr); column-gap: 10px; align-items: center; padding: 10px 12px; }
      #tab-calc .kpi-ico { grid-row: span 2; width: 30px; height: 30px; border-radius: 9px; }
      #tab-calc .kpi-num { margin-top: 0; font-size: 18px; line-height: 1.15; }
      #tab-calc .kpi-lbl { margin-top: 1px; font-size: 11px; line-height: 1.25; max-width: 100%; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
      #tab-calc .hero-card { margin-top: 10px; padding: 13px 16px; }
      #tab-calc .hero-card .tag { height: 22px; padding: 0 9px; font-size: 10.5px; }
      #tab-calc .hero-title { margin: 8px 0 0; font-size: 18px; }
      #tab-calc .hero-desc { display: none; }
      #tab-calc .quick-3 { gap: 8px; margin-top: 10px; }
      #tab-calc .q3 { flex-direction: row; justify-content: center; gap: 8px; padding: 9px 6px; font-size: 13px; }
      #tab-calc .q3-ico { width: 28px; height: 28px; border-radius: 9px; }
      #tab-calc .q3-ico .ic { width: 15px; height: 15px; }
      #tab-calc .tile { gap: 4px; padding: 11px; }
      #tab-calc .tile-sub { display: -webkit-box; -webkit-line-clamp: 1; -webkit-box-orient: vertical; overflow: hidden; }
      #tab-calc .section-hdr.mg-fold-hdr { margin-top: 8px !important; margin-bottom: 0; padding: 12px 2px; border-top: 1px solid var(--line); cursor: pointer; -webkit-tap-highlight-color: transparent; }
      #tab-calc .section-hdr.mg-fold-hdr h2 { font-size: 15.5px; font-weight: 700; }
      #tab-calc .section-hdr.mg-fold-hdr[aria-expanded="true"] { margin-bottom: 10px; }
      .mg-fold-chev { display: inline-flex; align-items: center; justify-content: center; width: 28px; height: 28px; border-radius: 50%; background: var(--tint-2); color: var(--muted); transition: transform 0.18s; }
      .mg-fold-chev .ic { width: 15px; height: 15px; transform: rotate(90deg); }
      .mg-fold-hdr[aria-expanded="true"] .mg-fold-chev { transform: rotate(180deg); color: var(--gold-text); }
      #tab-calc .tile-grid.mg-folded { display: none; }
    }
  </style>'''
    d.rep('''    .mg-tpl-opc-row input { margin-top: 3px; flex-shrink: 0; }
  </style>''', '''    .mg-tpl-opc-row input { margin-top: 3px; flex-shrink: 0; }''' + css)

    js = '''        else if (a === "more-labs") { switchTab("tab-more"); switchMorePanel("estudios"); }
      }));

      /* v1.14 · Inicio minimalista: en teléfono los 6 grupos secundarios se pliegan; lo abierto se recuerda. */
      const MG_FOLD = (() => {
        const key = KA("home_fold");
        const groups = ["cron-subnav", "sm-subnav", "prev-subnav", "matinf-subnav", "docs-subnav", "amb-subnav"];
        const mq = window.matchMedia("(max-width: 859.98px)");
        let open = [];
        try { const v = JSON.parse(localStorage.getItem(key) || "[]"); if (Array.isArray(v)) open = v.filter((g) => groups.includes(g)); } catch {}
        const save = () => { try { localStorage.setItem(key, JSON.stringify(open)); } catch {} };
        const set = (grid, isOpen, persist) => {
          grid.classList.toggle("mg-folded", !isOpen);
          const hdr = grid.previousElementSibling; if (hdr && mq.matches) hdr.setAttribute("aria-expanded", isOpen ? "true" : "false");
          if (persist) { open = open.filter((g) => g !== grid.id); if (isOpen) open.push(grid.id); save(); }
        };
        // Solo en teléfono el encabezado se anuncia como botón; en computadora vuelve a ser un título normal.
        const syncA11y = () => groups.forEach((id) => {
          const grid = $(id); const hdr = grid && grid.previousElementSibling;
          if (!grid || !hdr || !hdr.classList.contains("mg-fold-hdr")) return;
          if (mq.matches) {
            hdr.setAttribute("role", "button"); hdr.setAttribute("tabindex", "0"); hdr.setAttribute("aria-controls", id);
            hdr.setAttribute("aria-expanded", grid.classList.contains("mg-folded") ? "false" : "true");
          } else ["role", "tabindex", "aria-controls", "aria-expanded"].forEach((a) => hdr.removeAttribute(a));
        });
        groups.forEach((id) => {
          const grid = $(id); const hdr = grid && grid.previousElementSibling;
          if (!grid || !hdr || !hdr.classList.contains("section-hdr")) return;
          hdr.classList.add("mg-fold-hdr");
          hdr.insertAdjacentHTML("beforeend", '<span class="mg-fold-chev" aria-hidden="true"><svg class="ic"><use href="#i-arrow"/></svg></span>');
          const toggle = () => { if (mq.matches) set(grid, grid.classList.contains("mg-folded"), true); };
          hdr.addEventListener("click", toggle);
          hdr.addEventListener("keydown", (e) => { if (mq.matches && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); toggle(); } });
          set(grid, open.includes(id), false);
        });
        syncA11y();
        if (mq.addEventListener) mq.addEventListener("change", syncA11y); else if (mq.addListener) mq.addListener(syncA11y);
        // switchCalcPanel (buscador, atajos, notas) llama aquí: si la escala está en un grupo plegado, el grupo se muestra sin guardarlo.
        window.mgFoldReveal = (calcKey) => {
          const b = document.querySelector('#tab-calc .tile-grid.mg-folded button[data-calc="' + calcKey + '"]');
          if (b) set(b.closest(".tile-grid"), true, false);
        };
        return { key, groups, isOpen: (id) => open.includes(id) };
      })();'''
    d.rep('''        root.querySelectorAll(".calc-panel").forEach((p) => p.classList.toggle("active", p.id === "calc-" + calcKey));
      }''', '''        root.querySelectorAll(".calc-panel").forEach((p) => p.classList.toggle("active", p.id === "calc-" + calcKey));
        if (typeof window.mgFoldReveal === "function") window.mgFoldReveal(calcKey);
      }''')
    d.rep('''        else if (a === "more-labs") { switchTab("tab-more"); switchMorePanel("estudios"); }
      }));''', js)

    test = '''              w20.some((x) => x.startsWith("⛔") && /FDA EE\\. UU\\./.test(x) && /UE/.test(x)) && /FDA EE\\. UU\\./.test(p.guide);
          }],
          ["v1.14 Inicio minimalista: 6 grupos plegables con clave propia ra_v1_mg_home_fold, escalas de consulta siempre abiertas", () => {
            const hdrs = MG_FOLD.groups.map((g) => $(g) && $(g).previousElementSibling).filter((h) => h && h.classList.contains("mg-fold-hdr") && h.querySelector(".mg-fold-chev"));
            return MG_FOLD.key === "ra_v1_mg_home_fold" && MG_FOLD.groups.length === 6 && hdrs.length === 6 &&
              !$("calc-subnav").classList.contains("mg-folded") && !$("calc-subnav").previousElementSibling.classList.contains("mg-fold-hdr") && typeof window.mgFoldReveal === "function";
          }]
        ];
        let ok = 0; const fails = [];'''
    d.rep('''              w20.some((x) => x.startsWith("⛔") && /FDA EE\\. UU\\./.test(x) && /UE/.test(x)) && /FDA EE\\. UU\\./.test(p.guide);
          }]
        ];
        let ok = 0; const fails = [];''', test)
    d.save()

# ---------------------------------------------------------------- apps/mg/sw.js
if want("apps/mg/sw.js"):
    d = Doc("apps/mg/sw.js")
    d.rep("MG Assist v1.13", "MG Assist v1.14")
    d.rep('const CACHE_NAME = "mg-assist-v1.13";', 'const CACHE_NAME = "mg-assist-v1.14";')
    d.save()

# ---------------------------------------------------------------- index.html (Hub · tarjeta SPECIALTIES)
if want("index.html"):
    d = Doc("index.html")
    d.rep('''          appName: "MG Assist",
          version: "v1.13",''', '''          appName: "MG Assist",
          version: "v1.14",''')
    d.rep('"CIE-10 offline", "149 pruebas"]', '"CIE-10 offline", "150 pruebas"]')
    d.save()

# ---------------------------------------------------------------- pruebas/e2e_ra.cjs
if want("pruebas/e2e_ra.cjs"):
    d = Doc("pruebas/e2e_ra.cjs")
    d.rep("'mg-assist-v1.13'", "'mg-assist-v1.14'", 2)
    # Antes de tocar una escala de un grupo plegado (390 px), abre su grupo como lo haría el médico.
    pat = re.compile(r"await mg\.click\('#(cron|sm|prev|matinf|docs|amb)-subnav ")
    n = len(pat.findall(d.txt))
    if n != 10:
        sys.exit("[e2e_ra] se esperaban 10 clics en grupos plegables y hay %d" % n)
    d.txt = pat.sub(lambda m: "await abreGrupoMg(mg, '%s-subnav'); await mg.click('#%s-subnav " % (m.group(1), m.group(1)), d.txt)
    d.rep('''  const mg = await page('/apps/mg/');''', '''  const mg = await page('/apps/mg/');
  const abreGrupoMg = (pg, id) => pg.evaluate((g) => { const el = document.getElementById(g); if (el && el.classList.contains('mg-folded')) el.previousElementSibling.click(); }, id);''')
    d.save()
