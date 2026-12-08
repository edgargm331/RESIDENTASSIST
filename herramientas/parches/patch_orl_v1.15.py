from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "orl" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para ORL Assist v1.14 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para ORL Assist v1.15 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "orl-assist-v1.14";',
        'const CACHE_NAME = "orl-assist-v1.15";',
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

    html_path = ROOT / "apps" / "orl" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        'ORL Assist v1.14 · Tema "Base44" (Núcleo Resident Assist)',
        'ORL Assist v1.15 · Tema "Base44" (Núcleo Resident Assist)',
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>ORL Assist <span class="spec-pill">ORL · v1.14</span></h1>',
        '<h1>ORL Assist <span class="spec-pill">ORL · v1.15</span></h1>',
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
        "<strong>ORL Assist v1.14</strong>",
        "<strong>ORL Assist v1.15</strong>",
        "footer version",
    )
    html = replace_once(
        html,
        '<h3 id="cfg-title">Ajustes · ORL Assist v1.14</h3>',
        '<h3 id="cfg-title">Ajustes · ORL Assist v1.15</h3>',
        "settings title",
    )
    html = replace_once(
        html,
        '<h4>Autodiagnóstico determinístico (87 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (87)</button>',
        '<h4>Autodiagnóstico determinístico (90 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (90)</button>',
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
        'const APP_META = { id: "orl-assist", name: "ORL Assist", specialty: "otorrinolaringologia", version: "1.14", prefix: "ra_v1_" };',
        'const APP_META = { id: "orl-assist", name: "ORL Assist", specialty: "otorrinolaringologia", version: "1.15", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        '      const APP_KEY = "orl";',
        '      const APP_KEY = "orl";\n      let raHc = null;\n      function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }',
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
        '              ORL_DRUGS.paracetamol_ped.maxTxt.indexOf("máx. 1,000 mg") !== -1;\n          }]\n        ];',
        '''              ORL_DRUGS.paracetamol_ped.maxTxt.indexOf("máx. 1,000 mg") !== -1;
          }],
          ["v1.15 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.15 Historia Clínica NOM-004: perfil orl valida documento, llena exploración y genera texto clínico", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "orl" }), "orl", { otoscopia: "Membrana timpánica abombada OD", cuello: "Sin adenomegalias" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, readMedico(), "orl", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.exploracion.cabeza.indexOf("Otoscopia") !== -1 && doc.exploracion.cuello === "Sin adenomegalias" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("Otoscopia") !== -1;
          }],
          ["v1.15 Historia Clínica NOM-004: clave ra_v1_orl_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "orl" }), "orl", { notas: "<script>alert(1)<\\/script>Otalgia" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, readMedico(), "orl", window.RAHC);
            return k === "ra_v1_orl_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        "append 3 HC selftests",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("ORL v1.15 patched successfully.")


if __name__ == "__main__":
    main()
