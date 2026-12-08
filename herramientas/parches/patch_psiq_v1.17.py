from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "psiq" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para Psiq Assist v1.16 (residentassist.app/apps/psiq/)",
        "// sw.js — Service Worker Offline-First para Psiq Assist v1.17 (residentassist.app/apps/psiq/)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "psiq-assist-v1.16";',
        'const CACHE_NAME = "psiq-assist-v1.17";',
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

    html_path = ROOT / "apps" / "psiq" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />',
        "hc ui stylesheet",
    )
    html = replace_once(
        html,
        "Psiq Assist v1.16 · Extensiones mínimas compatibles Base44",
        "Psiq Assist v1.17 · Extensiones mínimas compatibles Base44",
        "css banner version",
    )
    html = replace_once(
        html,
        '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.16</span></h1>',
        '<h1>Psiq Assist <span class="ver-chip"><span class="pill-pre">PSIQ · </span>v1.17</span></h1>',
        "header pill",
    )
    html = replace_once(
        html,
        '          <div class="btn-row no-print" style="margin-top:8px">\n            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>\n          </div>',
        '          <div class="btn-row no-print" style="margin-top:8px">\n            <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-shield"/></svg>Enviar al Expediente (Recetario)</button>\n          </div>\n          <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(
        html,
        '<div class="foot-name">Psiq Assist v1.16 · Resident Assist Ecosystem</div>',
        '<div class="foot-name">Psiq Assist v1.17 · Resident Assist Ecosystem</div>',
        "footer version",
    )
    html = replace_once(
        html,
        '        <h4>4. Suite de 68 Pruebas Determinísticas</h4>\n        <p class="muted-copy">Verifica PHQ-9 ítem 9, GAD-7, YMRS, equivalencias BZD/AP, QTc Bazett/Fridericia, CIWA-Ar, COWS, Hunter, SNM, litio, embarazo/Valproato y controlados en letra.</p>\n        <div class="btn-row"><button type="button" class="btn btn-ghost-gold btn-block" id="btn-run-tests">Ejecutar 68 pruebas determinísticas</button></div>',
        '        <h4>4. Suite de 71 Pruebas Determinísticas</h4>\n        <p class="muted-copy">Verifica PHQ-9 ítem 9, GAD-7, YMRS, equivalencias BZD/AP, QTc Bazett/Fridericia, CIWA-Ar, COWS, Hunter, SNM, litio, embarazo/Valproato y controlados en letra.</p>\n        <div class="btn-row"><button type="button" class="btn btn-ghost-gold btn-block" id="btn-run-tests">Ejecutar 71 pruebas determinísticas</button></div>',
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
        '''    const STORAGE_KEYS = {
      theme: "ra_v1_theme",
      doctor: "ra_v1_doctor_profile",
      bridge: "ra_v1_ai_bridge",
      fichas: "ra_v1_psiq_fichas",
      activeFicha: "ra_v1_psiq_active_ficha",
      history: "ra_v1_psiq_history",
      ttl: "ra_v1_psiq_ttl",
      rol: "ra_v1_rol"
    };''',
        '''    const STORAGE_KEYS = {
      theme: "ra_v1_theme",
      doctor: "ra_v1_doctor_profile",
      bridge: "ra_v1_ai_bridge",
      fichas: "ra_v1_psiq_fichas",
      activeFicha: "ra_v1_psiq_active_ficha",
      history: "ra_v1_psiq_history",
      hc: "ra_v1_psiq_hc",
      ttl: "ra_v1_psiq_ttl",
      rol: "ra_v1_rol"
    };
    let raHc = null;
    function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }''',
        "STORAGE_KEYS.hc and raHc state",
    )
    html = replace_once(
        html,
        '''        listEl.querySelectorAll("[data-ficha-id]").forEach((btn) => {
          btn.addEventListener("click", () => {
            raScribePurge();
            LS.setRaw(STORAGE_KEYS.activeFicha, btn.dataset.fichaId);
            populateFichaForm();
            renderFichasUI();
          });
        });
      }
    }''',
        '''        listEl.querySelectorAll("[data-ficha-id]").forEach((btn) => {
          btn.addEventListener("click", () => {
            raScribePurge();
            LS.setRaw(STORAGE_KEYS.activeFicha, btn.dataset.fichaId);
            populateFichaForm();
            renderFichasUI();
          });
        });
      }
      raHcRefresh();
    }''',
        "refresh badge on renderFichasUI",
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
        ["69. v1.17 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", () => {
          if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
          const res = window.RAHCUi.selfTest(window.RAHC);
          return Array.isArray(res) && res.length === 10 && res.every((x) => x.pass);
        }],
        ["70. v1.17 Historia Clínica NOM-004: perfil psiq valida documento y no inventa riesgo suicida vacío", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "psiq" }), "psiq", { afecto: "Eutímico", cognicion: "Orientado en 3 esferas", riesgo_suicida: "" }, window.RAHC);
          const d = raDoctorGet();
          const med = { nombre: d.name || "", cedula: d.ced || "", titulo: d.inst || "", especialidad: d.esp || "", domicilio: d.dir || "", tel: d.tel || "" };
          const txt = window.RAHCUi.buildTexto(doc, med, "psiq", window.RAHC);
          return window.RAHC.validar(doc).ok === true && doc.extensiones.psiq.riesgo_suicida === undefined && doc.exploracion.neurologico.indexOf("Eutímico") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && !/riesgo suicida/i.test(txt);
        }],
        ["71. v1.17 Historia Clínica NOM-004: clave propia ra_v1_psiq_hc y buildPrintHtml escapa HTML", () => {
          if (!window.RAHC || !window.RAHCUi) return false;
          const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "psiq" }), "psiq", { notas: "<script>alert(1)<\\/script>Examen mental" }, window.RAHC);
          const d = raDoctorGet();
          const med = { nombre: d.name || "", cedula: d.ced || "", titulo: d.inst || "", especialidad: d.esp || "", domicilio: d.dir || "", tel: d.tel || "" };
          const h = window.RAHCUi.buildPrintHtml(doc, med, "psiq", window.RAHC);
          return STORAGE_KEYS.hc === "ra_v1_psiq_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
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
            app: "psiq",
            appName: "Psiq Assist",
            storageKey: STORAGE_KEYS.hc,
            getPatient: getActiveFicha,
            getMedico: () => {
              const d = raDoctorGet();
              return { nombre: d.name || "", cedula: d.ced || "", titulo: d.inst || "", especialidad: d.esp || "", domicilio: d.dir || "", tel: d.tel || "" };
            },
            onAppendToNota: (txt) => appendToNote(txt, "Historia clínica NOM-004"),
            onToast: showToast
          });
        }
      } catch (_) { raHc = null; }''',
        "mount RAHCUi",
    )
    html = replace_once(
        html,
        '''          LS.set(STORAGE_KEYS.history, []);
          LS.set(STORAGE_KEYS.fichas, []);
          LS.setRaw(STORAGE_KEYS.activeFicha, "");''',
        '''          try { localStorage.removeItem(STORAGE_KEYS.hc); } catch (_) {}
          LS.set(STORAGE_KEYS.history, []);
          LS.set(STORAGE_KEYS.fichas, []);
          LS.setRaw(STORAGE_KEYS.activeFicha, "");''',
        "purge hc on fin-guardia",
    )
    html = replace_once(
        html,
        '''          raScribePurge();
          const next = getFichas().filter((x) => x.id !== active.id);''',
        '''          if (raHc) raHc.purgeForPatient(active.id);
          raScribePurge();
          const next = getFichas().filter((x) => x.id !== active.id);''',
        "purge hc on single ficha delete",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Psiq v1.17 patched successfully.")


if __name__ == "__main__":
    main()
