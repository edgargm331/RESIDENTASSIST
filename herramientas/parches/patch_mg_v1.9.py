# patch_mg_v1.9.py — Conecta RAStudyLink 1.0 («Estudiar este tema») en MG Assist v1.9 (134 pruebas)
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_exact(text, old, new, expected=1, label="reemplazo"):
    n = text.count(old)
    assert n == expected, f"{label}: esperaba {expected}, encontré {n}"
    return text.replace(old, new)


def patch_sw():
    p = ROOT / "apps/mg/sw.js"
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")

    txt = replace_exact(txt, "MG Assist v1.8", "MG Assist v1.9", 1, "sw comment")
    txt = replace_exact(
        txt,
        'const CACHE_NAME = "mg-assist-v1.8";',
        'const CACHE_NAME = "mg-assist-v1.9";',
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
    p = ROOT / "apps/mg/index.html"
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")

    txt = replace_exact(
        txt,
        'MG Assist v1.8 · Tema "Base44"',
        'MG Assist v1.9 · Tema "Base44"',
        1,
        "html header comment",
    )
    txt = replace_exact(
        txt,
        '<h1>MG Assist <span class="spec-pill">MG · v1.8</span></h1>',
        '<h1>MG Assist <span class="spec-pill">MG · v1.9</span></h1>',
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
        "<strong>MG Assist v1.8</strong>",
        "<strong>MG Assist v1.9</strong>",
        1,
        "html foot",
    )
    txt = replace_exact(
        txt,
        '<h3 id="cfg-title">Ajustes · MG Assist v1.6.15</h3>',
        '<h3 id="cfg-title">Ajustes · MG Assist v1.9</h3>',
        1,
        "html cfg-title",
    )
    txt = replace_exact(
        txt,
        "<h4>Autodiagnóstico determinístico (116 pruebas)</h4>",
        "<h4>Autodiagnóstico determinístico (134 pruebas)</h4>",
        1,
        "html h4 selftest",
    )
    txt = replace_exact(txt, "Ejecutar pruebas (120)", "Ejecutar pruebas (134)", 1, "html btn selftest")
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
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.8", prefix: "ra_v1_" };',
        'const APP_META = { id: "mg-assist", name: "MG Assist", specialty: "mg", version: "1.9", prefix: "ra_v1_" };',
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
        '            app: "mg",\n'
        '            appName: "MG Assist",\n'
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
        '              $("vac-edad").value = pVacE; calcVacunas();\n'
        '              $("pf-migrana-aura").checked = pAura; calcPlanFam();\n'
        '              $("nota-input").value = pNota;\n'
        '            }\n'
        '          }]\n'
        '        ];'
    )
    add_tests = (
        '              $("vac-edad").value = pVacE; calcVacunas();\n'
        '              $("pf-migrana-aura").checked = pAura; calcPlanFam();\n'
        '              $("nota-input").value = pNota;\n'
        '            }\n'
        '          }],\n'
        '          ["v1.9 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", () => {\n'
        '            const st = window.RAStudyLink && window.RAStudyLink.selfTest ? window.RAStudyLink.selfTest() : [];\n'
        '            return !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open") && st.length === 8 && st.every((x) => x.pass));\n'
        '          }],\n'
        '          ["v1.9 Study Link 1.0: catálogo MG (8 temas) y sugerencia contextual para hipertensión arterial", () => {\n'
        '            const topics = window.RAStudyLink.getTopics("mg");\n'
        '            const m = window.RAStudyLink.matchContext("mg", "Hipertensión arterial crónica");\n'
        '            return topics.length === 8 && !!m && m.slug === "hipertension-arterial-primer-contacto" && window.RAStudyLink.buildHref("mg", m.slug) === "../study/#mod=mg&tema=hipertension-arterial-primer-contacto";\n'
        '          }],\n'
        '          ["v1.9 Study Link 1.0: modal #ra-study-modal abre/cierra con enlace seguro sin escribir localStorage", () => {\n'
        '            const ls0 = JSON.stringify(localStorage);\n'
        '            try {\n'
        '              raStudyLink.open();\n'
        '              const bg = $("ra-study-modal");\n'
        '              const lnk = $("ra-study-suggested-link");\n'
        '              const href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '              const isOpen = !!(bg && bg.classList.contains("open"));\n'
        '              raStudyLink.close();\n'
        '              const isClosed = !(bg && bg.classList.contains("open"));\n'
        '              return isOpen && isClosed && /^\\.\\.\\/study\\/#mod=mg&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;\n'
        '            } finally { raStudyLink.close(); }\n'
        '          }]\n'
        '        ];'
    )
    txt = replace_exact(txt, anchor_test, add_tests, 1, "html tests 132-134")

    out = txt.replace("\n", eol)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)


if __name__ == "__main__":
    patch_sw()
    patch_html()
    print("OK patch_mg_v1.9")
