# patch_anest_v1.21.py — Anest Assist v1.21: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 90 pruebas)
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


def main():
    sw = ROOT / "apps/anest/sw.js"
    t, eol = _read(sw)
    t = rep(t, "Anest Assist v1.20", "Anest Assist v1.21", 1, "sw comment")
    t = rep(t, 'const CACHE_NAME = "anest-assist-v1.20";', 'const CACHE_NAME = "anest-assist-v1.21";', 1, "sw CACHE_NAME")
    t = rep(t, '"../../core/ra-scribe-1.1.css"', '"../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"', 1, "sw CORE_ASSETS")
    _write(sw, t, eol)

    hp = ROOT / "apps/anest/index.html"
    t, eol = _read(hp)
    t = rep(t, '<link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />', '<link rel="stylesheet" href="../../core/ra-study-link-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />', 1, "html css")
    t = rep(t, '<script src="../../core/ra-hc-ui-1.0.js"></script>', '<script src="../../core/ra-study-link-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>', 1, "html js")
    t = rep(t, "Anest Assist v1.20", "Anest Assist v1.21", 4, "html title/banner/foot/ics")
    t = rep(t, '<span class="badge accent">v1.20</span>', '<span class="badge accent">v1.21</span>', 1, "html header badge")
    t = rep(t, "anest-assist-v1.20", "anest-assist-v1.21", 4, "html cacheName refs")
    t = rep(t, '    version: "1.20",', '    version: "1.21",', 1, "html ANEST_CFG.version")
    t = rep(t, 'ANEST_CFG.version === "1.20"', 'ANEST_CFG.version === "1.21"', 1, "html test 46 version")
    t = rep(t, "Autodiagnóstico (87 pruebas).", "Autodiagnóstico (90 pruebas).", 1, "html hero selftest count")
    t = rep(t, "Pruebas (84)", "Pruebas (90)", 1, "html chip selftest count")
    t = rep(t, '<div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>', '<div id="ra-study-host" class="no-print" style="margin-top:8px"></div>\n        <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>', 1, "html ra-study-host")
    t = rep(t, "  let raHc = null;", "  let raHc = null;\n  let raStudyLink = null;", 1, "html state var")

    t = rep(
        t,
        "    } catch (_) { raHc = null; }",
        "    } catch (_) { raHc = null; }\n"
        '    try {\n'
        '      if (window.RAStudyLink && typeof window.RAStudyLink.mount === "function" && $("ra-study-host")) {\n'
        '        raStudyLink = window.RAStudyLink.mount({\n'
        '          host: $("ra-study-host"),\n'
        '          app: "anest",\n'
        '          appName: "Anest Assist",\n'
        '          getContext: () => {\n'
        '            const p = document.querySelector("#motor-stage h2, #motor-stage h3, .tab-panel.active h1");\n'
        '            const ed = $("nota-editor");\n'
        '            return [(p ? p.textContent : ""), (ed ? ed.value.slice(0, 120) : "")].join(" ");\n'
        '          }\n'
        '        });\n'
        '      }\n'
        '    } catch (_) { raStudyLink = null; }',
        1,
        "html mount RAStudyLink",
    )

    t = rep(
        t,
        '    return res;\n  }\n\n  let activeGView = "labs";',
        '    t("88. v1.21 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", (function () {\n'
        '      const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];\n'
        '      return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));\n'
        '    })());\n'
        '    t("89. v1.21 Study Link 1.0: catálogo anest (8 temas) y sugerencia «Hipertermia maligna»", (function () {\n'
        '      const topics = window.RAStudyLink.getTopics("anest");\n'
        '      const m = window.RAStudyLink.matchContext("anest", "Hipertermia maligna");\n'
        '      return topics.length === 8 && !!m && m.slug === "hipertermia-maligna-crisis-quirofano" && window.RAStudyLink.buildHref("anest", m.slug) === "../study/#mod=anest&tema=hipertermia-maligna-crisis-quirofano";\n'
        '    })());\n'
        '    t("90. v1.21 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", (function () {\n'
        '      const ls0 = JSON.stringify(localStorage);\n'
        '      try {\n'
        '        raStudyLink.open();\n'
        '        const bg = $("ra-study-modal");\n'
        '        const lnk = $("ra-study-suggested-link");\n'
        '        const href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '        const isOpen = !!(bg && bg.classList.contains("open"));\n'
        '        raStudyLink.close();\n'
        '        const isClosed = !(bg && bg.classList.contains("open"));\n'
        '        return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=anest&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n'
        '      } finally { raStudyLink.close(); }\n'
        '    })());\n'
        '    return res;\n  }\n\n  let activeGView = "labs";',
        1,
        "html tests 88-90",
    )

    _write(hp, t, eol)
    print("OK anest v1.20 -> v1.21 (87 -> 90 pruebas)")


if __name__ == "__main__":
    main()
