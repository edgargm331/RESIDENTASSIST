# patch_mi_v1.21.py — Conecta RAStudyLink 1.0 («Estudiar este tema») en MI Assist v1.21 (83 pruebas)
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_exact(text, old, new, expected=1, label="reemplazo"):
    n = text.count(old)
    assert n == expected, f"{label}: esperaba {expected}, encontré {n}"
    return text.replace(old, new)


def patch_sw():
    p = ROOT / "apps/mi/sw.js"
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")

    txt = replace_exact(txt, "MI Assist v1.20", "MI Assist v1.21", 1, "sw comment")
    txt = replace_exact(
        txt,
        'const CACHE_NAME = "mi-assist-v1.20";',
        'const CACHE_NAME = "mi-assist-v1.21";',
        1,
        "sw CACHE_NAME",
    )
    txt = replace_exact(
        txt,
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"]; // el núcleo va en la instalación atómica',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"]; // el núcleo va en la instalación atómica',
        1,
        "sw CORE_ASSETS",
    )

    out = txt.replace("\n", eol)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)


def patch_html():
    p = ROOT / "apps/mi/index.html"
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")

    txt = replace_exact(
        txt,
        'MI Assist v1.20 · Tema "Base44"',
        'MI Assist v1.21 · Tema "Base44"',
        1,
        "html header comment",
    )
    txt = replace_exact(
        txt,
        '<h1>MI Assist <span class="spec-pill">MI · v1.20</span></h1>',
        '<h1>MI Assist <span class="spec-pill">MI · v1.21</span></h1>',
        1,
        "html h1",
    )
    txt = replace_exact(
        txt,
        '          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>',
        '          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>\n'
        '          <div id="ra-study-host" class="no-print" style="margin-top:8px"></div>',
        1,
        "html ra-study-host",
    )
    txt = replace_exact(
        txt,
        "<strong>MI Assist v1.20</strong>",
        "<strong>MI Assist v1.21</strong>",
        1,
        "html foot",
    )
    txt = replace_exact(
        txt,
        '<h3 id="cfg-title">Ajustes · MI Assist v1.20</h3>',
        '<h3 id="cfg-title">Ajustes · MI Assist v1.21</h3>',
        1,
        "html cfg-title",
    )
    txt = replace_exact(
        txt,
        "<h4>Autodiagnóstico determinístico (76 pruebas)</h4>",
        "<h4>Autodiagnóstico determinístico (83 pruebas)</h4>",
        1,
        "html h4 selftest",
    )
    txt = replace_exact(txt, "Ejecutar pruebas (80)", "Ejecutar pruebas (83)", 1, "html btn selftest")
    txt = replace_exact(
        txt,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n'
        '  <script src="../../core/ra-core-1.2.js"></script>\n'
        '  <script src="../../core/ra-scribe-1.1.js"></script>',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n'
        '  <link rel="stylesheet" href="../../core/ra-study-link-1.0.css">\n'
        '  <script src="../../core/ra-core-1.2.js"></script>\n'
        '  <script src="../../core/ra-scribe-1.1.js"></script>\n'
        '  <script src="../../core/ra-study-link-1.0.js"></script>',
        1,
        "html core assets",
    )
    txt = replace_exact(
        txt,
        'const APP_META = { id: "mi-assist", name: "MI Assist", specialty: "mi", version: "1.20", prefix: "ra_v1_" };',
        'const APP_META = { id: "mi-assist", name: "MI Assist", specialty: "mi", version: "1.21", prefix: "ra_v1_" };',
        1,
        "html APP_META",
    )
    txt = replace_exact(
        txt,
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);\n\n'
        '      let raStudyLink = null;\n'
        '      if (window.RAStudyLink && typeof window.RAStudyLink.mount === "function" && $("ra-study-host")) {\n'
        '        try {\n'
        '          raStudyLink = window.RAStudyLink.mount({\n'
        '            host: $("ra-study-host"),\n'
        '            app: "mi",\n'
        '            appName: "MI Assist",\n'
        '            getContext: () => {\n'
        '              const p = document.querySelector(".calc-panel.active h3, .calc-panel.active h2");\n'
        '              const dx = $("nota-dx");\n'
        '              const ni = $("nota-input");\n'
        '              return [(p ? p.textContent : ""), (dx ? dx.value : ""), (ni ? ni.value.slice(0, 120) : "")].join(" ");\n'
        '            }\n'
        '          });\n'
        '        } catch (_) {}\n'
        '      }',
        1,
        "html mount RAStudyLink",
    )

    anchor_test = (
        '              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&\n'
        '              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");\n'
        '          }]\n'
        '        ];'
    )
    add_tests = (
        '              (wide || (!!nav && parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) &&\n'
        '              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");\n'
        '          }],\n'
        '          ["v1.21 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {\n'
        '            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];\n'
        '            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));\n'
        '          }],\n'
        '          ["v1.21 Study Link 1.0: catálogo MI (12 temas) y sugerencia contextual para cetoacidosis diabética", () => {\n'
        '            const topics = window.RAStudyLink.getTopics("mi");\n'
        '            const m = window.RAStudyLink.matchContext("mi", "Cetoacidosis diabética");\n'
        '            return topics.length === 12 && !!m && m.slug === "cetoacidosis-diabetica" && window.RAStudyLink.buildHref("mi", m.slug) === "../study/#mod=mi&tema=cetoacidosis-diabetica";\n'
        '          }],\n'
        '          ["v1.21 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {\n'
        '            const ls0 = JSON.stringify(localStorage);\n'
        '            try {\n'
        '              raStudyLink.open();\n'
        '              const bg = $("ra-study-modal");\n'
        '              const lnk = $("ra-study-suggested-link");\n'
        '              const href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '              const isOpen = !!(bg && bg.classList.contains("open"));\n'
        '              raStudyLink.close();\n'
        '              const isClosed = !(bg && bg.classList.contains("open"));\n'
        '              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=mi&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n'
        '            } finally { raStudyLink.close(); }\n'
        '          }]\n'
        '        ];'
    )
    txt = replace_exact(txt, anchor_test, add_tests, 1, "html tests 81-83")

    out = txt.replace("\n", eol)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)


if __name__ == "__main__":
    patch_sw()
    patch_html()
    print("OK patch_mi_v1.21")
