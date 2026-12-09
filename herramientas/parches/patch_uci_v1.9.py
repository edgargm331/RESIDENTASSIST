# -*- coding: utf-8 -*-
"""Parche UCI Assist v1.9 — Historia Clínica NOM-004 extensible (RAHCUi 1.0, perfil uci)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "uci" / "sw.js"
    raw_sw = sw_path.read_text(encoding="utf-8")
    nl_sw = "\r\n" if "\r\n" in raw_sw else "\n"
    sw = raw_sw.replace("\r\n", "\n")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para UCI Assist v1.8 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para UCI Assist v1.9 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(sw, 'const CACHE_NAME = "uci-assist-v1.8";', 'const CACHE_NAME = "uci-assist-v1.9";', "sw cache name")
    sw = replace_once(
        sw,
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css"]; // el núcleo va en la instalación atómica',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-study-link-1.0.js", "../../core/ra-study-link-1.0.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-ui-1.0.css"]; // el núcleo va en la instalación atómica',
        "sw core assets",
    )
    sw_path.write_text(sw.replace("\n", nl_sw), encoding="utf-8")

    html_path = ROOT / "apps" / "uci" / "index.html"
    raw_html = html_path.read_text(encoding="utf-8")
    nl = "\r\n" if "\r\n" in raw_html else "\n"
    html = raw_html.replace("\r\n", "\n")

    html = replace_once(html, 'UCI Assist v1.8 · Tema "Base44" (Núcleo Resident Assist)', 'UCI Assist v1.9 · Tema "Base44" (Núcleo Resident Assist)', "css banner")
    html = replace_once(html, '<h1>UCI Assist <span class="spec-pill">UCI · v1.8</span></h1>', '<h1>UCI Assist <span class="spec-pill">UCI · v1.9</span></h1>', "header pill")
    html = replace_once(
        html,
        '          <div id="ra-study-host" class="no-print" style="margin-top:8px"></div>',
        '          <div id="ra-study-host" class="no-print" style="margin-top:8px"></div>\n          <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(html, "<strong>UCI Assist v1.8</strong>", "<strong>UCI Assist v1.9</strong>", "footer version")
    html = replace_once(html, '<h3 id="cfg-title">Ajustes · UCI Assist v1.8</h3>', '<h3 id="cfg-title">Ajustes · UCI Assist v1.9</h3>', "settings title")
    html = replace_once(
        html,
        '<h4>Autodiagnóstico determinístico (92 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (92)</button>',
        '<h4>Autodiagnóstico determinístico (95 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (95)</button>',
        "selftest header and button",
    )
    html = replace_once(
        html,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n  <link rel="stylesheet" href="../../core/ra-study-link-1.0.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css">\n  <link rel="stylesheet" href="../../core/ra-study-link-1.0.css">\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-study-link-1.0.js"></script>\n  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>',
        "core assets",
    )
    html = replace_once(
        html,
        'const APP_META = { id: "uci-assist", name: "UCI Assist", specialty: "medicina_critica", version: "1.8", prefix: "ra_v1_" };',
        'const APP_META = { id: "uci-assist", name: "UCI Assist", specialty: "medicina_critica", version: "1.9", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        '      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
        '''      $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
      let raHc = null;
      function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }
      try {
        if (window.RAHCUi && window.RAHC && $("ra-hc-host")) {
          raHc = window.RAHCUi.mount({
            host: $("ra-hc-host"),
            core: window.RAHC,
            app: APP_KEY,
            appName: APP_META.name,
            appVersion: APP_META.version,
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
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory();\n        showToast("Fin de guardia: datos locales purgados.");',
        '        try { localStorage.removeItem(KA("hc")); } catch {}\n        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory();\n        showToast("Fin de guardia: datos locales purgados.");',
        "purge hc on end shift",
    )
    html = replace_once(
        html,
        r'''              return isOpen && isClosed && /^\.\.\/study\/#mod=uci&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }]
        ];''',
        r'''              return isOpen && isClosed && /^\.\.\/study\/#mod=uci&tema=[a-z0-9-]+$/.test(href) && JSON.stringify(localStorage) === ls0;
            } finally { raStudyLink.close(); }
          }],
          ["v1.9 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados (#btn-ra-hc-open) y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.9 Historia Clínica NOM-004: perfil uci valida, sincroniza torax/neurologico y genera SECCIÓN CLÍNICA", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "uci" }), "uci", { via_aerea_vm: "AC/VC Vt 400 mL", neuro_sedacion: "RASS -2" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "uci", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && /VM \/ vía aérea: AC\/VC/.test(doc.exploracion.torax) && /Sedación \/ delirium: RASS -2/.test(doc.exploracion.neurologico) && /SECCIÓN CLÍNICA/.test(txt);
          }],
          ["v1.9 Historia Clínica NOM-004: clave ra_v1_uci_hc aislada con raIsOwn y buildPrintHtml escapa <script>", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "uci" }), "uci", { notas: "<script>alert(1)<\/script>Choque séptico" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "uci", window.RAHC);
            return k === "ra_v1_uci_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        "append 3 HC selftests",
    )
    html_path.write_text(html.replace("\n", nl), encoding="utf-8")
    print("✓ UCI Assist v1.9 patched successfully.")


if __name__ == "__main__":
    main()
