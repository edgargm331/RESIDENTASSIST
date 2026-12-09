# patch_urg_v1.17.py — Urg Assist v1.17 (ES5 estricto): botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 81 pruebas)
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
    sw = ROOT / "apps/urg/sw.js"
    t, eol = _read(sw)
    t = rep(t, "Urg Assist v1.16", "Urg Assist v1.17", 1, "sw comment")
    t = rep(t, 'const CACHE_NAME = "urg-assist-v1.16";', 'const CACHE_NAME = "urg-assist-v1.17";', 1, "sw CACHE_NAME")
    t = rep(t, '"../../core/ra-scribe-1.1.css"', '"../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"', 1, "sw CORE_ASSETS")
    _write(sw, t, eol)

    hp = ROOT / "apps/urg/index.html"
    t, eol = _read(hp)
    t = rep(t, '<link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />', '<link rel="stylesheet" href="../../core/ra-study-link-1.0.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />', 1, "html css")
    t = rep(t, '<script src="../../core/ra-hc-ui-1.0.js"></script>', '<script src="../../core/ra-study-link-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>', 1, "html js")
    t = rep(t, "Urg Assist v1.16", "Urg Assist v1.17", 2, "html version labels")
    t = rep(t, "Urg v1.16", "Urg v1.17", 1, "html cfg badge")
    t = rep(t, "<h4>Autodiagnóstico Clínico Determinístico (78 pruebas)</h4>", "<h4>Autodiagnóstico Clínico Determinístico (81 pruebas)</h4>", 1, "html h4 selftest")
    t = rep(t, '<div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>', '<div id="ra-study-host" class="no-print" style="margin-top:8px"></div>\n            <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>', 1, "html ra-study-host")
    t = rep(t, "  var raHc = null;", "  var raHc = null;\n  var raStudyLink = null;", 1, "html ES5 state var")

    t = rep(
        t,
        "      });\n    } catch (e) { raHc = null; }\n  }",
        "      });\n"
        "    } catch (e) { raHc = null; }\n"
        "  }\n\n"
        "  function initRaStudyLink() {\n"
        '    var host = $("ra-study-host");\n'
        '    if (!host || !window.RAStudyLink || typeof window.RAStudyLink.mount !== "function") return;\n'
        "    try {\n"
        "      raStudyLink = window.RAStudyLink.mount({\n"
        "        host: host,\n"
        '        app: "urg",\n'
        '        appName: "Urg Assist",\n'
        "        getContext: function () {\n"
        '          var p = document.querySelector(".calc-panel.active h2, .calc-panel.active h3, .tab-panel.active h2");\n'
        "          var parts = [p ? p.textContent : \"\"];\n"
        '          var ids = ["note-dx", "note-chief", "note-hpi"];\n'
        "          for (var i = 0; i < ids.length; i++) {\n"
        "            var el = $(ids[i]);\n"
        "            if (el && el.value) parts.push(el.value.slice(0, 120));\n"
        "          }\n"
        '          return parts.join(" ");\n'
        "        }\n"
        "      });\n"
        "    } catch (e) { raStudyLink = null; }\n"
        "  }",
        1,
        "html ES5 initRaStudyLink",
    )

    t = rep(t, "    initRaHc();\n    syncPatientToUI();", "    initRaHc();\n    initRaStudyLink();\n    syncPatientToUI();", 1, "html call initRaStudyLink")

    t = rep(
        t,
        '    var passed = results.filter(function (r) { return r.pass; }).length;',
        '    check("79. v1.17 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", (function () {\n'
        '      var st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];\n'
        '      var allOk = st.length === 8;\n'
        '      for (var i = 0; i < st.length; i++) { if (!st[i].pass) allOk = false; }\n'
        '      return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && allOk);\n'
        '    })(), "");\n\n'
        '    check("80. v1.17 Study Link 1.0: catálogo urg (8 temas) y sugerencia «Anafilaxia»", (function () {\n'
        '      var topics = window.RAStudyLink.getTopics("urg");\n'
        '      var m = window.RAStudyLink.matchContext("urg", "Anafilaxia");\n'
        '      return topics.length === 8 && !!m && m.slug === "anafilaxia-urgencias" && window.RAStudyLink.buildHref("urg", m.slug) === "../study/#mod=urg&tema=anafilaxia-urgencias";\n'
        '    })(), "");\n\n'
        '    check("81. v1.17 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", (function () {\n'
        '      var ls0 = JSON.stringify(localStorage);\n'
        '      try {\n'
        '        raStudyLink.open();\n'
        '        var bg = $("ra-study-modal");\n'
        '        var lnk = $("ra-study-suggested-link");\n'
        '        var href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '        var isOpen = !!(bg && bg.classList.contains("open"));\n'
        '        raStudyLink.close();\n'
        '        var isClosed = !(bg && bg.classList.contains("open"));\n'
        '        return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=urg&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n'
        '      } finally { raStudyLink.close(); }\n'
        '    })(), "");\n\n'
        '    var passed = results.filter(function (r) { return r.pass; }).length;',
        1,
        "html ES5 tests 79-81",
    )

    _write(hp, t, eol)
    print("OK urg v1.16 -> v1.17 (78 -> 81 pruebas)")


if __name__ == "__main__":
    main()
