# patch_geri_v1.20.py — Geri Assist v1.20: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 79 pruebas)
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
    sw = ROOT / "apps/geri/sw.js"
    t, eol = _read(sw)
    t = rep(t, "Geri Assist v1.19", "Geri Assist v1.20", 1, "sw comment")
    t = rep(t, 'const CACHE_NAME = "geri-assist-v1.19";', 'const CACHE_NAME = "geri-assist-v1.20";', 1, "sw CACHE_NAME")
    t = rep(t, '"../../core/ra-scribe-1.1.css"', '"../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"', 1, "sw CORE_ASSETS")
    _write(sw, t, eol)

    hp = ROOT / "apps/geri/index.html"
    t, eol = _read(hp)
    t = rep(t, '<link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />', '<link rel="stylesheet" href="../../core/ra-study-link-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />', 1, "html css")
    t = rep(t, '<script src="../../core/ra-hc-ui-1.0.js"></script>', '<script src="../../core/ra-study-link-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>', 1, "html js")
    t = rep(t, "Geri Assist v1.19", "Geri Assist v1.20", 2, "html version labels")
    t = rep(t, '<span class="pill-pre">GERI · </span>v1.19</span>', '<span class="pill-pre">GERI · </span>v1.20</span>', 1, "html header pill")
    t = rep(t, "<h4>Autodiagnóstico Clínico Determinístico (76 pruebas)</h4>", "<h4>Autodiagnóstico Clínico Determinístico (79 pruebas)</h4>", 1, "html h4 selftest")
    t = rep(t, '<div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>', '<div id="ra-study-host" class="no-print" style="margin-top:8px"></div>\n          <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>', 1, "html ra-study-host")
    t = rep(t, "    let raHc = null;", "    let raHc = null;\n    let raStudyLink = null;", 1, "html state var")

    t = rep(
        t,
        "      } catch (_) { raHc = null; }",
        "      } catch (_) { raHc = null; }\n"
        '      try {\n'
        '        if (window.RAStudyLink && typeof window.RAStudyLink.mount === "function" && $("ra-study-host")) {\n'
        '          raStudyLink = window.RAStudyLink.mount({\n'
        '            host: $("ra-study-host"),\n'
        '            app: "geri",\n'
        '            appName: "Geri Assist",\n'
        '            getContext: () => {\n'
        '              const p = document.querySelector(".calc-panel.active h2, .calc-panel.active h3, .tab-panel.active h2");\n'
        '              const ni = $("nota-input");\n'
        '              return [(p ? p.textContent : ""), (ni ? ni.value.slice(0, 120) : "")].join(" ");\n'
        '            }\n'
        '          });\n'
        '        }\n'
        '      } catch (_) { raStudyLink = null; }',
        1,
        "html mount RAStudyLink",
    )

    t = rep(
        t,
        '          return KEYS.HC === "ra_v1_geri_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;\n        }]\n      ];',
        '          return KEYS.HC === "ra_v1_geri_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;\n        }],\n'
        '        ["77. v1.20 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {\n'
        '          const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];\n'
        '          return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));\n'
        '        }],\n'
        '        ["78. v1.20 Study Link 1.0: catálogo geri (4 temas) y sugerencia «Polifarmacia Beers STOPP»", () => {\n'
        '          const topics = window.RAStudyLink.getTopics("geri");\n'
        '          const m = window.RAStudyLink.matchContext("geri", "Polifarmacia Beers STOPP");\n'
        '          return topics.length === 4 && !!m && m.slug === "polifarmacia-criterios-beers-stopp" && window.RAStudyLink.buildHref("geri", m.slug) === "../study/#mod=geri&tema=polifarmacia-criterios-beers-stopp";\n'
        '        }],\n'
        '        ["79. v1.20 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {\n'
        '          const ls0 = JSON.stringify(localStorage);\n'
        '          try {\n'
        '            raStudyLink.open();\n'
        '            const bg = $("ra-study-modal");\n'
        '            const lnk = $("ra-study-suggested-link");\n'
        '            const href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '            const isOpen = !!(bg && bg.classList.contains("open"));\n'
        '            raStudyLink.close();\n'
        '            const isClosed = !(bg && bg.classList.contains("open"));\n'
        '            return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=geri&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n'
        '          } finally { raStudyLink.close(); }\n'
        '        }]\n      ];',
        1,
        "html tests 77-79",
    )

    _write(hp, t, eol)
    print("OK geri v1.19 -> v1.20 (76 -> 79 pruebas)")


if __name__ == "__main__":
    main()
