from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "radio" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para Radio Assist v1.11 (Núcleo Resident Assist)",
        "// sw.js — Service Worker Offline-First para Radio Assist v1.12 (Núcleo Resident Assist)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "radio-assist-v1.11";',
        'const CACHE_NAME = "radio-assist-v1.12";',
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

    html_path = ROOT / "apps" / "radio" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        'Radio Assist v1.11 · Tema "Base44" (Núcleo Resident Assist)',
        'Radio Assist v1.12 · Tema "Base44" (Núcleo Resident Assist)',
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>Radio Assist <span class="spec-pill"><span class="pill-pre">RAD · </span>v1.11</span></h1>',
        '<h1>Radio Assist <span class="spec-pill"><span class="pill-pre">RAD · </span>v1.12</span></h1>',
        "header pill",
    )
    html = replace_once(
        html,
        '            <div class="btn-row no-print" style="margin-top:8px">\n              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar informe al Expediente</button>\n            </div>',
        '            <div class="btn-row no-print" style="margin-top:8px">\n              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg>Enviar informe al Expediente</button>\n            </div>\n            <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(
        html,
        "<strong>Radio Assist v1.11</strong>",
        "<strong>Radio Assist v1.12</strong>",
        "footer version",
    )
    html = replace_once(
        html,
        '<h3 id="cfg-title">Ajustes · Radio Assist v1.11</h3>',
        '<h3 id="cfg-title">Ajustes · Radio Assist v1.12</h3>',
        "settings title",
    )
    html = replace_once(
        html,
        '<h4 id="cfg-selftest-title">Autodiagnóstico determinístico (68 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (68)</button>',
        '<h4 id="cfg-selftest-title">Autodiagnóstico determinístico (71 pruebas)</h4>\n        <button type="button" class="btn btn-secondary btn-sm" id="btn-run-selftest"><svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (71)</button>',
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
        'const APP_META = { id: "radio-assist", name: "Radio Assist", specialty: "radiologia", version: "1.11", prefix: "ra_v1_" };',
        'const APP_META = { id: "radio-assist", name: "Radio Assist", specialty: "radiologia", version: "1.12", prefix: "ra_v1_" };',
        "APP_META version",
    )
    html = replace_once(
        html,
        '      const APP_KEY = "radio";',
        '''      const APP_KEY = "radio";
      let raHc = null;
      function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }
      function raHcReadMedico() {
        const g = (k) => (localStorage.getItem(K(k)) || "").trim();
        return { nombre: g("med_nombre"), tituloProf: g("med_titulo_prof"), cedula: g("med_cedula"), titulo: g("med_titulo"), unidad: g("med_unidad"), domicilio: g("med_domicilio"), tel: g("med_tel") };
      }''',
        "raHc state and medico reader",
    )
    html = replace_once(
        html,
        '          $("kpi-px-status").textContent = "Sin Px"; $("kpi-px-sub").textContent = "Toca para capturar ficha";\n        }\n      }',
        '          $("kpi-px-status").textContent = "Sin Px"; $("kpi-px-sub").textContent = "Toca para capturar ficha";\n        }\n        raHcRefresh();\n      }',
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
        '      if ($("btn-nota-expediente")) $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);',
        '''      if ($("btn-nota-expediente")) $("btn-nota-expediente").addEventListener("click", raSendNotaToExpediente);
      try {
        if (window.RAHCUi && window.RAHC && $("ra-hc-host")) {
          raHc = window.RAHCUi.mount({
            host: $("ra-hc-host"),
            core: window.RAHC,
            app: APP_KEY,
            appName: APP_META.name,
            storageKey: KA("hc"),
            toNoteLabel: "Enviar a Informe",
            getPatient: getActiveFicha,
            getMedico: raHcReadMedico,
            onAppendToNota: (txt) => {
              const box = $("radio-informe-input");
              if (!box) return;
              const prefix = box.value.trim() ? "\\n" : "";
              box.value = box.value.trim() + prefix + txt;
              box.dispatchEvent(new Event("input", { bubbles: true }));
              showToast("Historia clínica agregada al informe.");
            },
            onToast: showToast
          });
        }
      } catch (_) { raHc = null; }''',
        "mount RAHCUi",
    )
    html = replace_once(
        html,
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory();',
        '        try { localStorage.removeItem(KA("hc")); } catch {}\n        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;\n        saveHistoryStore(); saveFichas(); renderHistory();',
        "purge hc on end shift",
    )
    html = replace_once(
        html,
        '              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");\n          }]\n        ];',
        '''              gold === (document.body.classList.contains("dark") ? "#d6a540" : "#b7862c");
          }],
          ["v1.12 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
            if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
            const res = window.RAHCUi.selfTest(window.RAHC);
            return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
          }],
          ["v1.12 Historia Clínica NOM-004: perfil radio valida documento y genera sección clínica en informe", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "radio" }), "radio", { modalidad: "TAC tórax", contraste: "Yodado IV", tfg: "82" }, window.RAHC);
            const txt = window.RAHCUi.buildTexto(doc, raHcReadMedico(), "radio", window.RAHC);
            return window.RAHC.validar(doc).ok === true && doc.extensiones.radio.modalidad === "TAC tórax" && doc.extensiones.radio.tfg === "82" && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("TAC tórax") !== -1;
          }],
          ["v1.12 Historia Clínica NOM-004: clave ra_v1_radio_hc aislada con raIsOwn y buildPrintHtml escapa HTML", () => {
            if (!window.RAHC || !window.RAHCUi) return false;
            const k = KA("hc");
            const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "radio" }), "radio", { indicacion: "<script>alert(1)<\\/script>Dolor" }, window.RAHC);
            const h = window.RAHCUi.buildPrintHtml(doc, raHcReadMedico(), "radio", window.RAHC);
            return k === "ra_v1_radio_hc" && raIsOwn(k) === true && !raIsShared(k) && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
          }]
        ];''',
        "append 3 HC selftests",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Radio v1.12 patched successfully.")


if __name__ == "__main__":
    main()
