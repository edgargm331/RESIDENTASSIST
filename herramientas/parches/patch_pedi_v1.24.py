from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "pedi" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para Pedi Assist v1.23 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para Pedi Assist v1.24 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "pedi-assist-v1.23";',
        'const CACHE_NAME = "pedi-assist-v1.24";',
        "sw cache name",
    )
    sw = replace_once(
        sw,
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"]; // el núcleo va en la instalación atómica',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-ui-1.0.css"]; // el núcleo va en la instalación atómica',
        "sw core assets",
    )
    sw_path.write_text(sw, encoding="utf-8")

    html_path = ROOT / "apps" / "pedi" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        'Pedi Assist v1.23 · Tema "Base44" (Núcleo Resident Assist)',
        'Pedi Assist v1.24 · Tema "Base44" (Núcleo Resident Assist)',
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>Pedi Assist <span class="spec-pill"><span class="pill-pre">PEDI · </span>v1.23</span></h1>',
        '<h1>Pedi Assist <span class="spec-pill"><span class="pill-pre">PEDI · </span>v1.24</span></h1>',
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
        "<strong>Pedi Assist v1.23</strong>",
        "<strong>Pedi Assist v1.24</strong>",
        "footer version",
    )
    html = replace_once(
        html,
        '<h3 id="cfg-title">Ajustes · Pedi Assist v1.23</h3>',
        '<h3 id="cfg-title">Ajustes · Pedi Assist v1.24</h3>',
        "settings title",
    )
    html = replace_once(
        html,
        '<h4>Autodiagnóstico determinístico (76 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (81)</button>',
        '<h4>Autodiagnóstico determinístico (84 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (84)</button>',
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
        'const APP_META = { id: "pedi-assist", name: "Pedi Assist", specialty: "pediatria", version: "1.23", prefix: "ra_v1_" };',
        'const APP_META = { id: "pedi-assist", name: "Pedi Assist", specialty: "pediatria", version: "1.24", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en Pediatría" : "Sin pacientes capturados";\n      }',
        '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activos en Pediatría" : "Sin pacientes capturados";\n        raHcRefresh();\n      }',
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
        '      const APP_KEY = "pedi";',
        '      const APP_KEY = "pedi";\n      let raHc = null;\n      function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }',
        "raHc state",
    )
    html = replace_once(
        html,
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory(); showToast("Fin de guardia: datos locales purgados.");',
        '        try { localStorage.removeItem(KA("hc")); } catch {}\n        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory(); showToast("Fin de guardia: datos locales purgados.");',
        "purge hc on end shift",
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
        '              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");\n          }]\n        ];',
        '''              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");
          }],
          ["v1.24 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.24 Historia Clínica NOM-004: perfil pedi valida documento, sincroniza vacunas y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "pedi" }), "pedi", { apgar: "8/9", peso_nac: "3100", vacunas: "BCG y Hepatitis B completas" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "pedi", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.apnp.inmunizaciones === "BCG y Hepatitis B completas" && doc.extensiones.pedi.apgar === "8/9" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("8/9") !== -1;
          }],
          ["v1.24 Historia Clínica NOM-004: clave ra_v1_pedi_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "pedi" }), "pedi", { notas: "<script>alert(1)<\\/script>Niño sano" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "pedi", window.RAHC);
            return k === "ra_v1_pedi_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        "append 3 HC selftests",
    )
    html_path.write_text(html, encoding="utf-8")
    print("Pedi v1.24 patched successfully.")


if __name__ == "__main__":
    main()
