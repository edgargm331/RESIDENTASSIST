# -*- coding: utf-8 -*-
"""Inicio minimalista en teléfono (< 860 px) para apps de plantilla A con un solo grupo de escalas.

Mismo criterio que MG v1.14 / Hub v0.29: atajos, tarjetas resumen, banner de nota y
accesos rápidos más bajos y sin texto de relleno; escalas con subtítulo en una línea.
Solo CSS bajo @media + una prueba de autodiagnóstico. No borra ni renombra ids,
claves ni contenido clínico. En computadora no cambia nada.

Lo usan patch_mi_v1.23.py, patch_cx_v1.23.py, patch_gyo_v1.23.py, patch_pedi_v1.27.py,
patch_orl_v1.18.py, patch_oftalmo_v1.17.py, patch_radio_v1.14.py, patch_derma_v1.10.py y patch_uci_v1.11.py.
"""
import io
import os
import sys

ROOT = os.environ.get("RA_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ONLY = os.environ.get("RA_ONLY")


class Doc:
    def __init__(self, rel):
        self.rel = rel
        with io.open(os.path.join(ROOT, rel), "r", encoding="utf-8", newline="") as f:
            self.txt = f.read()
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
        with io.open(os.path.join(ROOT, self.rel), "w", encoding="utf-8", newline="") as f:
            f.write(out)
        print("ok", self.rel)


def want(rel):
    return not ONLY or ONLY == rel


CSS = '''    /* ---------- v%(new)s · Inicio minimalista en teléfono (< 860 px) ---------- */
    @media (max-width: 859.98px) {
      .quick-chip { height: 36px; padding: 0 12px; font-size: 12.5px; }
      #tab-calc > .pad { padding-top: 12px; padding-bottom: 14px; }
      #tab-calc .kpi-grid { gap: 8px; margin-top: 10px; }
      #tab-calc .kpi-card { min-height: 0; display: grid; grid-template-columns: auto minmax(0, 1fr); column-gap: 10px; align-items: center; padding: 10px 12px; }
      #tab-calc .kpi-ico { grid-row: span 2; width: 30px; height: 30px; border-radius: 9px; }
      #tab-calc .kpi-num { margin-top: 0; font-size: 18px; line-height: 1.15; }
      #tab-calc .kpi-lbl { margin-top: 1px; font-size: 11px; line-height: 1.25; max-width: 100%%; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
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
    }
'''

TEST = '''}],
          ["v%(new)s Inicio minimalista: compactación < 860 px activa (banner sin relleno) conservando nota, ficha y 3 accesos rápidos", () => {
            const rule = [...document.styleSheets].some((s) => { try { return [...s.cssRules].some((r) => r.media && /859\\.98/.test(r.media.mediaText) && /#tab-calc \\.hero-desc/.test(r.cssText)); } catch (_) { return false; } });
            return rule && !!$("%(hero)s") && !!$("kpi-card-px") && document.querySelectorAll("#tab-calc .quick-3 .q3").length === 3;
          }]
        ];
        let ok = 0; const fails = [];'''


def run(app_id, name, old, new, tests_old, pill_old, pill_new, hub_tags_old, hub_tags_new, extra=(), hero_id="hero-banner-nota", css=None, test=None):
    tests_new = tests_old + 1
    v = {"new": new, "hero": hero_id}
    rel = "apps/%s/index.html" % app_id
    if want(rel):
        d = Doc(rel)
        d.rep('%s Assist v%s · Tema "Base44"' % (name, old), '%s Assist v%s · Tema "Base44"' % (name, new))
        d.rep(pill_old, pill_new)
        d.rep("<strong>%s Assist v%s</strong>" % (name, old), "<strong>%s Assist v%s</strong>" % (name, new))
        d.rep("Ajustes · %s Assist v%s" % (name, old), "Ajustes · %s Assist v%s" % (name, new))
        d.rep("Autodiagnóstico determinístico (%d pruebas)" % tests_old, "Autodiagnóstico determinístico (%d pruebas)" % tests_new)
        d.rep("Ejecutar pruebas (%d)" % tests_old, "Ejecutar pruebas (%d)" % tests_new)
        d.rep('version: "%s", prefix: "ra_v1_" }' % old, 'version: "%s", prefix: "ra_v1_" }' % new)
        d.rep("  </style>\n", (css or CSS) % v + "  </style>\n")
        tst = (test or TEST) % v
        st_rel = "apps/%s/selftest.js" % app_id  # autodiagnóstico separado (herramientas/separar_pruebas.cjs)
        st_sep = os.path.exists(os.path.join(ROOT, st_rel))
        if not st_sep:
            d.rep("}]\n        ];\n        let ok = 0; const fails = [];", tst)
        for e_old, e_new, e_n in extra:  # textos de versión fijos propios de cada app (p. ej. una prueba de versión)
            d.rep(e_old, e_new, e_n)
        d.save()
        if st_sep:
            ds = Doc(st_rel)
            ds.rep("}]\n        ];\n        return tests;\n  }\n};", tst.replace("        let ok = 0; const fails = [];", "        return tests;\n  }\n};"))
            ds.save()
    rel = "apps/%s/sw.js" % app_id
    if want(rel):
        d = Doc(rel)
        d.rep("%s Assist v%s" % (name, old), "%s Assist v%s" % (name, new))
        d.rep('const CACHE_NAME = "%s-assist-v%s";' % (app_id, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app_id, new))
        d.save()
    if want("index.html"):
        d = Doc("index.html")
        d.rep('''          appName: "%s Assist",
          version: "v%s",''' % (name, old), '''          appName: "%s Assist",
          version: "v%s",''' % (name, new))
        d.rep(hub_tags_old, hub_tags_new)
        d.save()
    if want("pruebas/e2e_ra.cjs"):
        d = Doc("pruebas/e2e_ra.cjs")
        viejo = "'%s-assist-v%s'" % (app_id, old)
        d.rep(viejo, "'%s-assist-v%s'" % (app_id, new), max(1, d.txt.count(viejo)))
        d.save()


# ------------------------------------------------------------------ plantillas B, C y D (Psiq, Urg, Geri)
def css_panel(panel, new, extra=""):
    """Mismo bloque compacto, acotado al panel de Inicio de cada app (#tab-escalas, #tab-motor, #tab-vgi)."""
    P = panel
    return ('''    /* ---------- v%(new)s · Inicio minimalista en teléfono (< 860 px) ---------- */
    @media (max-width: 859.98px) {
      .quick-chip { height: 36px; padding: 0 12px; font-size: 12.5px; }
      P > .pad { padding-top: 12px; padding-bottom: 14px; }
      P .kpi-grid { gap: 8px; margin-top: 10px; }
      P .kpi-card { min-height: 0; display: grid; grid-template-columns: auto minmax(0, 1fr); column-gap: 10px; align-items: center; padding: 10px 12px; }
      P .kpi-ico { grid-row: span 2; width: 30px; height: 30px; border-radius: 9px; }
      P .kpi-watermark { display: none; }
      P .kpi-num { margin-top: 0; font-size: 18px; line-height: 1.15; }
      P .kpi-lbl { margin-top: 1px; font-size: 11px; line-height: 1.25; max-width: 100%%; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
      P .hero-card { margin-top: 10px; padding: 13px 16px; }
      P .hero-card .tag { height: 22px; padding: 0 9px; font-size: 10.5px; }
      P .hero-title { margin: 8px 0 0; font-size: 18px; }
      P .hero-desc { display: none; }
      P .hero-mic { width: 46px; height: 46px; border-radius: 14px; }
      P .hero-mic > .ic { width: 20px; height: 20px; }
      P .quick-3 { gap: 8px; margin-top: 10px; }
      P .q3 { flex-direction: row; justify-content: center; gap: 8px; padding: 9px 6px; font-size: 13px; }
      P .q3-ico { width: 28px; height: 28px; border-radius: 9px; }
      P .q3-ico .ic { width: 15px; height: 15px; }
      P .info-card { margin-top: 10px; padding: 10px 12px; gap: 10px; font-size: 12.5px; line-height: 1.4; }
      P .info-ico { width: 30px; height: 30px; }
''' % {"new": new}).replace("P ", P + " ").replace("P >", P + " >") + extra + "    }\n"


def bump(d, pairs):
    for old, new, n in pairs:
        d.rep(old, new, n)


def hub_and_e2e(app_id, name, old, new, hub_tags_old, hub_tags_new):
    if want("apps/%s/sw.js" % app_id):
        d = Doc("apps/%s/sw.js" % app_id)
        d.rep("%s Assist v%s" % (name, old), "%s Assist v%s" % (name, new))
        d.rep('const CACHE_NAME = "%s-assist-v%s";' % (app_id, old), 'const CACHE_NAME = "%s-assist-v%s";' % (app_id, new))
        d.save()
    if want("index.html"):
        d = Doc("index.html")
        d.rep('''          appName: "%s Assist",
          version: "v%s",''' % (name, old), '''          appName: "%s Assist",
          version: "v%s",''' % (name, new))
        d.rep(hub_tags_old, hub_tags_new)
        d.save()
    if want("pruebas/e2e_ra.cjs"):
        d = Doc("pruebas/e2e_ra.cjs")
        viejo = "'%s-assist-v%s'" % (app_id, old)
        d.rep(viejo, "'%s-assist-v%s'" % (app_id, new), max(1, d.txt.count(viejo)))
        d.save()


# ------------------------------------------------------------------ ficha del Inicio nunca recortada (plantilla A)
CSS_FICHA = '''    /* ---------- v%(new)s · La etiqueta de la ficha del Inicio nunca se recorta (edad, dx, G-P-C-A, Rh) ---------- */
    @media (max-width: 859.98px) {
      #tab-calc #kpi-px-sub { display: block; -webkit-line-clamp: unset; overflow: visible; }
    }
'''

TEST_FICHA = '''}],
          ["v%(new)s Ficha del Inicio: la etiqueta del paciente (edad, dx, G-P-C-A, Rh) nunca se recorta en teléfono", () => {
            const sub = $("kpi-px-sub"); if (!sub) return false;
            const prev = sub.textContent;
            sub.textContent = "34 a · G3P1C1A0 · Rh negativo · Preeclampsia con datos de severidad · Folio 000123";
            const entero = sub.scrollHeight <= sub.clientHeight + 1;
            sub.textContent = prev;
            return entero && sub.textContent === prev;
          }]
        ];
        let ok = 0; const fails = [];'''


def run_ficha(app_id, name, old, new, tests_old, pill_old, pill_new, hub_tags_old, hub_tags_new, extra=()):
    run(app_id, name, old, new, tests_old, pill_old, pill_new, hub_tags_old, hub_tags_new, extra=extra, css=CSS_FICHA, test=TEST_FICHA)
