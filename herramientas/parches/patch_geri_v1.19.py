from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "geri" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para Geri Assist v1.18 (apps/geri/)",
        "// sw.js — Service Worker Offline-First para Geri Assist v1.19 (apps/geri/)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "geri-assist-v1.18";',
        'const CACHE_NAME = "geri-assist-v1.19";',
        "sw cache name",
    )
    sw = replace_once(
        sw,
        'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"];',
        'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-ui-1.0.css"];',
        "sw core assets",
    )
    with open(sw_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sw)

    html_path = ROOT / "apps" / "geri" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />',
        "hc ui stylesheet",
    )
    html = replace_once(
        html,
        "Geri Assist v1.18 · Arquitectura Base44 (Resident Assist)",
        "Geri Assist v1.19 · Arquitectura Base44 (Resident Assist)",
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.18</span></h1>',
        '<h1>Geri Assist <span class="ver-chip"><span class="pill-pre">GERI · </span>v1.19</span></h1>',
        "header pill",
    )
    html = replace_once(
        html,
        '          <div class="btn-row no-print" style="margin-top:8px">\n            <button type="button" class="btn btn-ghost-gold btn-block btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar al Expediente (Recetario)</button>\n          </div>',
        '          <div class="btn-row no-print" style="margin-top:8px">\n            <button type="button" class="btn btn-ghost-gold btn-block btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg> Enviar al Expediente (Recetario)</button>\n          </div>\n          <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(
        html,
        '<p class="foot-name">Geri Assist v1.18 · Resident Assist (residentassist.app)</p>',
        '<p class="foot-name">Geri Assist v1.19 · Resident Assist (residentassist.app)</p>',
        "footer version",
    )
    html = replace_once(
        html,
        '        <h4>Autodiagnóstico Clínico Determinístico (73 pruebas)</h4>\n        <p class="cfg-help">Verifica Barthel, Lawton, FRAIL, MNA-SF, SARC-F, GDS-15, Braden, ACB, 4AT, ortostatismo, hipernatremia, CKD-EPI, candados Beers/Parkinson/TFG y controlados en letra.</p>\n        <button type="button" class="btn btn-primary btn-block" id="btn-run-tests">Ejecutar 73 pruebas determinísticas</button>',
        '        <h4>Autodiagnóstico Clínico Determinístico (76 pruebas)</h4>\n        <p class="cfg-help">Verifica Barthel, Lawton, FRAIL, MNA-SF, SARC-F, GDS-15, Braden, ACB, 4AT, ortostatismo, hipernatremia, CKD-EPI, candados Beers/Parkinson/TFG y controlados en letra.</p>\n        <button type="button" class="btn btn-primary btn-block" id="btn-run-tests">Ejecutar 76 pruebas determinísticas</button>',
        "selftest counts",
    )
    html = replace_once(
        html,
        '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>',
        '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>',
        "core hc scripts",
    )
    html = replace_once(
        html,
        '''    const KEYS = {
      THEME: "ra_v1_theme",
      DOC: "ra_v1_geri_doc",
      AI: "ra_v1_geri_ai",
      PX_LIST: "ra_v1_geri_px_list",
      PX_ACTIVE: "ra_v1_geri_px_active",
      HIST: "ra_v1_geri_hist",
      ROL: "ra_v1_rol"
    };''',
        '''    const KEYS = {
      THEME: "ra_v1_theme",
      DOC: "ra_v1_geri_doc",
      AI: "ra_v1_geri_ai",
      PX_LIST: "ra_v1_geri_px_list",
      PX_ACTIVE: "ra_v1_geri_px_active",
      HIST: "ra_v1_geri_hist",
      HC: "ra_v1_geri_hc",
      ROL: "ra_v1_rol"
    };
    let raHc = null;
    function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }''',
        "KEYS.HC and raHc state",
    )
    html = replace_once(
        html,
        '''        $("urg-sum-pt").textContent = "Sin paciente activo";
        return;
      }''',
        '''        $("urg-sum-pt").textContent = "Sin paciente activo";
        raHcRefresh();
        return;
      }''',
        "refresh badge when no active px",
    )
    html = replace_once(
        html,
        '''      updateOrto();
      updateHiperna();
      updateLabs();
      renderRx();
    }''',
        '''      updateOrto();
      updateHiperna();
      updateLabs();
      renderRx();
      raHcRefresh();
    }''',
        "refresh badge after syncActivePxToUI",
    )
    html = replace_once(
        html,
        '''          raScribePurge();
          const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
          return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
        }]
      ];''',
        '''          raScribePurge();
          const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
          return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
        }],
        ["74. v1.19 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
          if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
          const res = window.RAHCUi.selfTest(window.RAHC);
          return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
        }],
        ["75. v1.19 Historia Clínica NOM-004: perfil geri VGI valida documento y resume cognición en exploración", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "geri" }), "geri", { cognitiva: "4AT 0", funcional: "Barthel 90/100" }, window.RAHC);
          const d = getDocProfile();
          const med = { nombre: d.nombre || "", cedula: d.cedula || "", titulo: d.uni || "", especialidad: d.esp || "", domicilio: d.dom || "" };
          const txt = window.RAHCUi.buildTexto(doc, med, "geri", window.RAHC);
          return window.RAHC.validar(doc).ok === true && doc.exploracion.neurologico.indexOf("4AT 0") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("Barthel 90/100") !== -1;
        }],
        ["76. v1.19 Historia Clínica NOM-004: clave ra_v1_geri_hc y buildPrintHtml escapa HTML", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "geri" }), "geri", { notas: "<script>alert(1)<\\/script>Valoración VGI" }, window.RAHC);
          const d = getDocProfile();
          const med = { nombre: d.nombre || "", cedula: d.cedula || "", titulo: d.uni || "", especialidad: d.esp || "", domicilio: d.dom || "" };
          const h = window.RAHCUi.buildPrintHtml(doc, med, "geri", window.RAHC);
          return KEYS.HC === "ra_v1_geri_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
        }]
      ];''',
        "append 3 HC selftests",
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
            app: "geri",
            appName: "Geri Assist",
            storageKey: KEYS.HC,
            getPatient: getActivePx,
            getMedico: () => {
              const d = getDocProfile();
              return { nombre: d.nombre || "", cedula: d.cedula || "", titulo: d.uni || "", especialidad: d.esp || "", domicilio: d.dom || "" };
            },
            onAppendToNota: (txt) => {
              const ta = $("nota-input");
              if (!ta) return;
              const cur = ta.value.trim();
              ta.value = cur ? cur + "\\n\\n" + txt : txt;
              updateNotaInputMeta();
              showToast("Historia clínica NOM-004 agregada a la nota.");
            },
            onToast: showToast
          });
        }
      } catch (_) { raHc = null; }''',
        "mount RAHCUi",
    )
    html = replace_once(
        html,
        '''          lsSet(KEYS.PX_LIST, []);
          lsSet(KEYS.HIST, []);
          localStorage.removeItem(KEYS.PX_ACTIVE);''',
        '''          try { localStorage.removeItem(KEYS.HC); } catch (_) {}
          lsSet(KEYS.PX_LIST, []);
          lsSet(KEYS.HIST, []);
          localStorage.removeItem(KEYS.PX_ACTIVE);''',
        "purge hc on fin-guardia",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Geri v1.19 patched successfully.")


if __name__ == "__main__":
    main()
