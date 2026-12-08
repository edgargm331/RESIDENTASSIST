from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "oftalmo" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para Oftalmo Assist v1.14 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para Oftalmo Assist v1.15 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "oftalmo-assist-v1.14";',
        'const CACHE_NAME = "oftalmo-assist-v1.15";',
        "sw cache name",
    )
    sw = replace_once(
        sw,
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"]; // el núcleo va en la instalación atómica',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-ui-1.0.css"]; // el núcleo va en la instalación atómica',
        "sw core assets",
    )
    with open(sw_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sw)

    html_path = ROOT / "apps" / "oftalmo" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        'Oftalmo Assist v1.14 · Tema "Base44" (Núcleo Resident Assist)',
        'Oftalmo Assist v1.15 · Tema "Base44" (Núcleo Resident Assist)',
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>Oftalmo Assist <span class="spec-pill">v1.14</span></h1>',
        '<h1>Oftalmo Assist <span class="spec-pill">v1.15</span></h1>',
        "header pill",
    )
    html = replace_once(
        html,
        '          <div class="btn-row no-print" style="margin-top:8px">\n            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>\n          </div>',
        '          <div class="btn-row no-print" style="margin-top:8px">\n            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar al Expediente (Recetario)</button>\n          </div>\n          <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(
        html,
        "<strong>Oftalmo Assist v1.14</strong>",
        "<strong>Oftalmo Assist v1.15</strong>",
        "footer version",
    )
    html = replace_once(
        html,
        '<h3 id="cfg-title">Ajustes · Oftalmo Assist v1.14</h3>',
        '<h3 id="cfg-title">Ajustes · Oftalmo Assist v1.15</h3>',
        "settings title",
    )
    html = replace_once(
        html,
        '<h4 id="selftest-title">Autodiagnóstico determinístico (85 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (85)</button>',
        '<h4 id="selftest-title">Autodiagnóstico determinístico (88 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (88)</button>',
        "selftest header and button count",
    )
    html = replace_once(
        html,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>',
        "core hc assets",
    )
    html = replace_once(
        html,
        'const APP_META = { id: "oftalmo-assist", name: "Oftalmo Assist", specialty: "oftalmologia", version: "1.14", prefix: "ra_v1_" };',
        'const APP_META = { id: "oftalmo-assist", name: "Oftalmo Assist", specialty: "oftalmologia", version: "1.15", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        '      const APP_KEY = "oftalmo";',
        '      const APP_KEY = "oftalmo";\n      let raHc = null;\n      function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }',
        "raHc state",
    )
    html = replace_once(
        html,
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
        '''      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
      try {
        if (window.RAHCUi && window.RAHC && $("ra-hc-host")) {
          raHc = window.RAHCUi.mount({
            host: $("ra-hc-host"),
            core: window.RAHC,
            app: APP_KEY,
            appName: APP_META.name,
            storageKey: KA("hc"),
            getPatient: getActiveFicha,
            getMedico: readMedico,
            onAppendToNota: (txt) => appendToNota(txt),
            onToast: showToast
          });
        }
      } catch (_) { raHc = null; }''',
        "mount RAHCUi",
    )
    html = replace_once(
        html,
        '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en turno" : "Sin pacientes capturados";\n      }',
        '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en turno" : "Sin pacientes capturados";\n        raHcRefresh();\n      }',
        "refresh badge on patient change",
    )
    html = replace_once(
        html,
        '        raScribePurge(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");',
        '        try { localStorage.removeItem(KA("hc")); } catch {}\n        raScribePurge(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");',
        "purge hc on delete all fichas",
    )
    html = replace_once(
        html,
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory();',
        '        try { localStorage.removeItem(KA("hc")); } catch {}\n        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory();',
        "purge hc on end shift",
    )
    html = replace_once(
        html,
        '["Versión 1.14 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.14" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.14") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.14") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],',
        '["Versión 1.15 y contador de pruebas coherente en título, botón, encabezado y ajustes", () => { const n = String(tests.length); return APP_META.version === "1.15" && APP_META.id === "oftalmo-assist" && KA("x") === "ra_v1_oftalmo_x" && $("btn-run-selftest").textContent.indexOf("(" + n + ")") !== -1 && $("selftest-title").textContent.indexOf("(" + n + " pruebas)") !== -1 && $("cfg-title").textContent.indexOf("v1.15") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.15") !== -1 && document.title.indexOf("Oftalmo Assist") === 0; }],',
        "selftest version coherence assertion",
    )
    html = replace_once(
        html,
        '              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");\n          }]\n        ];',
        '''              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");
          }],
          ["v1.15 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.15 Historia Clínica NOM-004: perfil oftalmo valida documento, resume agudeza/PIO y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "oftalmo" }), "oftalmo", { av: "OD 20/40 OI 20/20", pio: "16/15 mmHg" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "oftalmo", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.exploracion.cabeza.indexOf("20/40") !== -1 && doc.extensiones.oftalmo.pio === "16/15 mmHg" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("16/15 mmHg") !== -1;
          }],
          ["v1.15 Historia Clínica NOM-004: clave ra_v1_oftalmo_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "oftalmo" }), "oftalmo", { notas: "<script>alert(1)<\\/script>Ojo rojo" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "oftalmo", window.RAHC);
            return k === "ra_v1_oftalmo_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        "append 3 HC selftests",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Oftalmo v1.15 patched successfully.")


if __name__ == "__main__":
    main()
