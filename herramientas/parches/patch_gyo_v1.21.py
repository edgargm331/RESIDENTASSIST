from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "gyo" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para GyO Assist v1.20 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para GyO Assist v1.21 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "gyo-assist-v1.20";',
        'const CACHE_NAME = "gyo-assist-v1.21";',
        "sw cache name",
    )
    sw = replace_once(
        sw,
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"]; // el núcleo va en la instalación atómica',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-ui-1.0.css"]; // el núcleo va en la instalación atómica',
        "sw core assets",
    )
    sw_path.write_text(sw, encoding="utf-8")

    html_path = ROOT / "apps" / "gyo" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        'GyO Assist v1.20 · Tema "Base44" (Núcleo Resident Assist)',
        'GyO Assist v1.21 · Tema "Base44" (Núcleo Resident Assist)',
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>GyO Assist <span class="spec-pill">GyO · v1.20</span></h1>',
        '<h1>GyO Assist <span class="spec-pill">GyO · v1.21</span></h1>',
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
        "<strong>GyO Assist v1.20</strong>",
        "<strong>GyO Assist v1.21</strong>",
        "footer version",
    )
    html = replace_once(
        html,
        '<h3 id="cfg-title">Ajustes · GyO Assist v1.20</h3>',
        '<h3 id="cfg-title">Ajustes · GyO Assist v1.21</h3>',
        "settings title",
    )
    html = replace_once(
        html,
        '<h4>Autodiagnóstico determinístico (75 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (79)</button>',
        '<h4>Autodiagnóstico determinístico (82 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (82)</button>',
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
        'const APP_META = { id: "gyo-assist", name: "GyO Assist", specialty: "gine", version: "1.20", prefix: "ra_v1_" };',
        'const APP_META = { id: "gyo-assist", name: "GyO Assist", specialty: "gine", version: "1.21", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activas en Toco/Piso" : "Sin pacientes capturadas";\n      }',
        '        $("urg-entrega-sub").textContent = fichas.length ? fichas.length + " paciente(s) activas en Toco/Piso" : "Sin pacientes capturadas";\n        raHcRefresh();\n      }',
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
        "      let raScribe = null;",
        "      let raScribe = null;\n      let raHc = null;\n      function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }",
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
          ["v1.21 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.21 Historia Clínica NOM-004: perfil gyo valida documento, sincroniza ago y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "gyo", sexo: "F" }), "gyo", { fum: "2026-10-01", g: "2", p: "1", sdg_fpp: "32.4 SDG" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "gyo", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.ago.g === 2 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("32.4 SDG") !== -1;
          }],
          ["v1.21 Historia Clínica NOM-004: clave ra_v1_gyo_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "gyo" }), "gyo", { notas: "<script>alert(1)<\\/script>Control prenatal" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "gyo", window.RAHC);
            return k === "ra_v1_gyo_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        "append 3 HC selftests",
    )
    html_path.write_text(html, encoding="utf-8")
    print("GyO v1.21 patched successfully.")


if __name__ == "__main__":
    main()
