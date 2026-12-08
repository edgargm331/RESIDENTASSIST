# patch_tyo_v75.py — Conecta RAStudyLink 1.0 («Estudiar este tema») en TyO Assist v75 (103 pruebas)
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_exact(text, old, new, expected=1, label="reemplazo"):
    n = text.count(old)
    assert n == expected, f"{label}: esperaba {expected}, encontré {n}"
    return text.replace(old, new)


def patch_sw():
    p = ROOT / "apps/tyo/sw.js"
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")

    txt = replace_exact(
        txt,
        'const CACHE_NAME = "tyo-assist-v74";',
        'const CACHE_NAME = "tyo-assist-v75";',
        1,
        "sw CACHE_NAME",
    )
    txt = replace_exact(
        txt,
        'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"];',
        'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"];',
        1,
        "sw CORE_ASSETS",
    )

    out = txt.replace("\n", eol)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)


def patch_html():
    p = ROOT / "apps/tyo/index.html"
    raw = open(p, "r", encoding="utf-8", newline="").read()
    eol = "\r\n" if "\r\n" in raw else "\n"
    txt = raw.replace("\r\n", "\n")

    txt = replace_exact(
        txt,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />\n  <link rel="stylesheet" href="../../core/ra-study-link-1.0.css" />',
        1,
        "html css link",
    )

    txt = replace_exact(
        txt,
        '          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>',
        '          <div class="btn-row no-print" style="margin-top:8px">\n'
        '            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>\n'
        '          </div>\n'
        '          <div id="ra-study-host" class="no-print" style="margin-top:8px"></div>',
        1,
        "html ra-study-host",
    )

    txt = replace_exact(txt, "v74 Intuitiva", "v75 Intuitiva", 2, "html versionLabel")
    txt = replace_exact(
        txt,
        '<h3 id="cfg-title">Ajustes <span class="ver-chip">v74</span></h3>',
        '<h3 id="cfg-title">Ajustes <span class="ver-chip">v75</span></h3>',
        1,
        "html cfg-title",
    )
    txt = replace_exact(
        txt,
        "<h4>Autodiagnóstico determinístico (100 pruebas)</h4>",
        "<h4>Autodiagnóstico determinístico (103 pruebas)</h4>",
        1,
        "html h4 selftest",
    )
    txt = replace_exact(txt, "Ejecutar pruebas (100)", "Ejecutar pruebas (103)", 1, "html btn selftest")
    txt = replace_exact(
        txt,
        '  <script src="../../core/ra-scribe-1.1.js"></script>',
        '  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>',
        1,
        "html js script",
    )
    txt = replace_exact(txt, '      version: "74",', '      version: "75",', 1, "html TYO_CONFIG.version")

    txt = replace_exact(
        txt,
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);\n\n'
        '      let raStudyLink = null;\n'
        '      if (window.RAStudyLink && typeof window.RAStudyLink.mount === "function" && $("ra-study-host")) {\n'
        '        try {\n'
        '          raStudyLink = window.RAStudyLink.mount({\n'
        '            host: $("ra-study-host"),\n'
        '            app: "tyo",\n'
        '            appName: "TyO Assist",\n'
        '            getContext: () => {\n'
        '              const p = document.querySelector(".calc-panel.active h2, .calc-panel.active h3, .tab-panel.active h2");\n'
        '              const ni = $("nota-input");\n'
        '              return [(p ? p.textContent : ""), (ni ? ni.value.slice(0, 140) : "")].join(" ");\n'
        '            }\n'
        '          });\n'
        '        } catch (_) {}\n'
        '      }',
        1,
        "html mount RAStudyLink",
    )

    txt = replace_exact(
        txt,
        '        addTest("100. v74 Escriba 1.1: buildRequest sin audio/inlineData, callGemini propaga AbortController.signal y purge limpia sin localStorage audio", br100.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson100) && !!gotSig100 && gotSig100.aborted === true && noAudioLs100, "sigAborted=" + Boolean(gotSig100 && gotSig100.aborted));',
        '        addTest("100. v74 Escriba 1.1: buildRequest sin audio/inlineData, callGemini propaga AbortController.signal y purge limpia sin localStorage audio", br100.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson100) && !!gotSig100 && gotSig100.aborted === true && noAudioLs100, "sigAborted=" + Boolean(gotSig100 && gotSig100.aborted));\n\n'
        '        const slOk101 = !!(window.RAStudyLink && window.RAStudyLink.version === "1.0.0" && raStudyLink && $("btn-ra-study-open"));\n'
        '        const slSt101 = slOk101 ? window.RAStudyLink.selfTest() : [];\n'
        '        const slPass101 = slSt101.filter((x) => x.pass).length;\n'
        '        addTest("101. v75 Study Link 1.0: RAStudyLink montado (#btn-ra-study-open) y selfTest 8/8", slOk101 && slSt101.length === 8 && slPass101 === 8, "selfTest=" + slPass101 + "/" + slSt101.length);\n\n'
        '        const slTop102 = slOk101 ? window.RAStudyLink.getTopics("tyo") : [];\n'
        '        const slMatch102 = slOk101 ? window.RAStudyLink.matchContext("tyo", "Síndrome compartimental agudo") : null;\n'
        '        const slHref102 = slOk101 && slMatch102 ? window.RAStudyLink.buildHref("tyo", slMatch102.slug) : "";\n'
        '        addTest("102. v75 Study Link 1.0: catálogo TyO (20 temas) y sugerencia contextual para síndrome compartimental", slTop102.length === 20 && !!slMatch102 && slMatch102.slug === "sindrome-compartimental" && slHref102 === "../study/#mod=tyo&tema=sindrome-compartimental", (slMatch102 ? slMatch102.slug : "null"));\n\n'
        '        let slModalOk103 = false, slDet103 = "";\n'
        '        const lsBefore103 = JSON.stringify(localStorage);\n'
        '        try {\n'
        '          if (raStudyLink) {\n'
        '            raStudyLink.open();\n'
        '            const bg = $("ra-study-modal");\n'
        '            const lnk = $("ra-study-suggested-link");\n'
        '            const href = lnk ? (lnk.getAttribute("href") || "") : "";\n'
        '            const isOpen = !!(bg && bg.classList.contains("open"));\n'
        '            raStudyLink.close();\n'
        '            const isClosed = !(bg && bg.classList.contains("open"));\n'
        '            slModalOk103 = isOpen && isClosed && /^\\.\\.\\/study\\/#mod=tyo&tema=[a-z0-9-]+$/.test(href);\n'
        '            slDet103 = "open=" + isOpen + " closed=" + isClosed + " href=" + href;\n'
        '          }\n'
        '        } finally { if (raStudyLink) raStudyLink.close(); }\n'
        '        const lsSame103 = JSON.stringify(localStorage) === lsBefore103;\n'
        '        addTest("103. v75 Study Link 1.0: abrir/cerrar modal #ra-study-modal muestra enlace relativo seguro sin escribir localStorage", slModalOk103 && lsSame103, slDet103 + " lsSame=" + lsSame103);',
        1,
        "html tests 101-103",
    )

    out = txt.replace("\n", eol)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(out)


if __name__ == "__main__":
    patch_sw()
    patch_html()
    print("OK patch_tyo_v75")
