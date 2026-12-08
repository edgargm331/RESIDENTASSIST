# _study_link_a.py — Ayudante común: conecta RAStudyLink 1.0 («Estudiar este tema») en una app de Plantilla A.
# Cada app tiene su propio patch_<id>_vX.Y.py que llama a apply(...) con sus datos.
# Todos los reemplazos verifican conteos exactos y respetan LF/CRLF del archivo.
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _read(p):
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    return raw.replace("\r\n", "\n"), eol


def _write(p, txt, eol):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(txt.replace("\n", eol))


def rep(text, old, new, expected, label):
    n = text.count(old)
    assert n == expected, f"{label}: esperaba {expected}, encontré {n}"
    return text.replace(old, new)


def rep_re(text, pattern, repl, expected, label, flags=0):
    new, n = re.subn(pattern, repl, text, flags=flags)
    assert n == expected, f"{label}: esperaba {expected}, encontré {n}"
    return new


def apply(app, name, old, new, tests_old, tests_new, n_topics, hint, slug):
    # ---------- sw.js ----------
    sw = ROOT / f"apps/{app}/sw.js"
    t, eol = _read(sw)
    t = t.replace(f"{name} v{old}", f"{name} v{new}")
    t = rep(t, f'const CACHE_NAME = "{app}-assist-v{old}";', f'const CACHE_NAME = "{app}-assist-v{new}";', 1, "sw CACHE_NAME")
    t = rep(t, '"../../core/ra-scribe-1.1.css"', '"../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"', 1, "sw CORE_ASSETS")
    _write(sw, t, eol)

    # ---------- index.html ----------
    hp = ROOT / f"apps/{app}/index.html"
    t, eol = _read(hp)

    n_name = t.count(f"{name} v{old}")
    assert n_name >= 3, f"html '{name} v{old}': esperaba >= 3, encontré {n_name}"
    t = t.replace(f"{name} v{old}", f"{name} v{new}")
    t = rep_re(t, r'(<span class="spec-pill">[^\n]*?)v' + re.escape(old) + r'(</span></h1>)', r'\g<1>v' + new + r'\g<2>', 1, "html spec-pill")
    t = rep(t, f'version: "{old}", prefix: "ra_v1_"', f'version: "{new}", prefix: "ra_v1_"', 1, "html APP_META.version")

    t = rep_re(t, r'(Autodiagnóstico determinístico \()' + str(tests_old) + r'( pruebas\)</h4>)', r'\g<1>' + str(tests_new) + r'\g<2>', 1, "html h4 selftest")
    t = rep(t, f"Ejecutar pruebas ({tests_old})", f"Ejecutar pruebas ({tests_new})", 1, "html btn selftest")

    t = rep_re(
        t,
        r'(\n([ \t]*)<div class="btn-row no-print" style="margin-top:8px">\n[ \t]*<button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente">[^\n]*\n\2</div>)',
        r'\g<1>\n\g<2><div id="ra-study-host" class="no-print" style="margin-top:8px"></div>',
        1,
        "html ra-study-host",
    )
    t = rep(t, '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css">', '<link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n  <link rel="stylesheet" href="../../core/ra-study-link-1.0.css">', 1, "html css")
    t = rep(t, '<script src="../../core/ra-scribe-1.1.js"></script>', '<script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>', 1, "html js")

    t = rep(
        t,
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);\n\n'
        '      let raStudyLink = null;\n'
        '      if (window.RAStudyLink && typeof window.RAStudyLink.mount === "function" && $("ra-study-host")) {\n'
        '        try {\n'
        '          raStudyLink = window.RAStudyLink.mount({\n'
        '            host: $("ra-study-host"),\n'
        f'            app: "{app}",\n'
        f'            appName: "{name}",\n'
        '            getContext: () => {\n'
        '              const p = document.querySelector(".calc-panel.active h3, .calc-panel.active h2");\n'
        '              const parts = [p ? p.textContent : ""];\n'
        '              ["nota-dx", "nota-input", "radio-informe-input"].forEach((id) => { const el = $(id); if (el && el.value) parts.push(el.value.slice(0, 120)); });\n'
        '              return parts.join(" ");\n'
        '            }\n'
        '          });\n'
        '        } catch (_) {}\n'
        '      }',
        1,
        "html mount RAStudyLink",
    )

    anchor = "\n        ];\n        let ok = 0; const fails = [];"
    assert t.count(anchor) == 1, f"html tests anchor: esperaba 1, encontré {t.count(anchor)}"
    idx = t.index(anchor)
    head = t[:idx].rstrip()
    sep = "" if head.endswith(",") else ","
    v = f"v{new}"
    tests = (
        f'{sep}\n'
        f'          ["{v} Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {{\n'
        '            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];\n'
        '            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));\n'
        '          }],\n'
        f'          ["{v} Study Link 1.0: catálogo {app} ({n_topics} temas) y sugerencia contextual «{hint}»", () => {{\n'
        f'            const topics = window.RAStudyLink.getTopics("{app}");\n'
        f'            const m = window.RAStudyLink.matchContext("{app}", "{hint}");\n'
        f'            return topics.length === {n_topics} && !!m && m.slug === "{slug}" && window.RAStudyLink.buildHref("{app}", m.slug) === "../study/#mod={app}&tema={slug}";\n'
        '          }],\n'
        f'          ["{v} Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {{\n'
        '            const ls0 = JSON.stringify(localStorage);\n'
        '            try {\n'
        '              raStudyLink.open();\n'
        '              const bg = $("ra-study-modal");\n'
        '              const lnk = $("ra-study-suggested-link");\n'
        '              const href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '              const isOpen = !!(bg && bg.classList.contains("open"));\n'
        '              raStudyLink.close();\n'
        '              const isClosed = !(bg && bg.classList.contains("open"));\n'
        f'              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod={app}&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n'
        '            } finally { raStudyLink.close(); }\n'
        '          }]'
    )
    t = head + tests + t[idx:]
    _write(hp, t, eol)
    print(f"OK {app} v{old} -> v{new} ({tests_old} -> {tests_new} pruebas)")
