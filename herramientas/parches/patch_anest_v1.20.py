from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "anest" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "// sw.js — Service Worker Offline-First para Anest Assist v1.19",
        "// sw.js — Service Worker Offline-First para Anest Assist v1.20",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "anest-assist-v1.19";',
        'const CACHE_NAME = "anest-assist-v1.20";',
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

    html_path = ROOT / "apps" / "anest" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />',
        "hc ui stylesheet",
    )
    html = replace_once(
        html,
        "<title>Anest Assist v1.19 — Guardia de Anestesiología (México)</title>",
        "<title>Anest Assist v1.20 — Guardia de Anestesiología (México)</title>",
        "title version",
    )
    html = replace_once(
        html,
        '/* Anest Assist v1.19 · Tema "Base44" (Núcleo Resident Assist), igual que MG, Cx, GyO, MI, Pedi, Psiq, Urg y Geri */',
        '/* Anest Assist v1.20 · Tema "Base44" (Núcleo Resident Assist), igual que MG, Cx, GyO, MI, Pedi, Psiq, Urg y Geri */',
        "css banner version",
    )
    html = replace_once(
        html,
        '<div class="brand-title">Anest Assist <span class="badge accent">v1.19</span></div>',
        '<div class="brand-title">Anest Assist <span class="badge accent">v1.20</span></div>',
        "brand badge version",
    )
    html = replace_once(
        html,
        '          <button class="btn sm gold" id="btn-nota-expediente" type="button">Enviar al Expediente</button>\n          <button class="btn sm" id="btn-open-glossary" type="button">📖 Glosario</button>\n        </div>',
        '          <button class="btn sm gold" id="btn-nota-expediente" type="button">Enviar al Expediente</button>\n          <button class="btn sm" id="btn-open-glossary" type="button">📖 Glosario</button>\n        </div>\n        <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(
        html,
        "<p>Labs preoperatorios / Gasometría crítica, Vision IA, Historial (+ Fin de guardia), Entrega SBAR con iniciales, Rol de guardias y Autodiagnóstico (84 pruebas).</p>",
        "<p>Labs preoperatorios / Gasometría crítica, Vision IA, Historial (+ Fin de guardia), Entrega SBAR con iniciales, Rol de guardias y Autodiagnóstico (87 pruebas).</p>",
        "guardia hero selftest count",
    )
    html = replace_once(
        html,
        "Anest Assist v1.19 · Anestesiología (México) · Caché <code>anest-assist-v1.19</code>",
        "Anest Assist v1.20 · Anestesiología (México) · Caché <code>anest-assist-v1.20</code>",
        "footer version",
    )
    html = replace_once(
        html,
        '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>',
        '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>',
        "core hc scripts",
    )
    html = replace_once(
        html,
        '''    version: "1.19",
    specialty: "anest",
    specialtyName: "Anestesiología (México)",
    cacheName: "anest-assist-v1.19",''',
        '''    version: "1.20",
    specialty: "anest",
    specialtyName: "Anestesiología (México)",
    cacheName: "anest-assist-v1.20",''',
        "ANEST_CFG version",
    )
    html = replace_once(
        html,
        "  let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;",
        '''  let RAC = window.RACore && /^1\\./.test(RACore.version) ? RACore : null;
  let raHc = null;
  function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (_) {} }
  function raHcReadMedico() {
    return {
      nombre: lsGet("medico", ""),
      cedula: lsGet("cedula", ""),
      titulo: lsGet("titulo_inst", ""),
      unidad: lsGet("unidad", ""),
      domicilio: lsGet("domicilio", "")
    };
  }''',
        "raHc state and medico reader",
    )
    html = replace_once(
        html,
        '''    lsSet("fichas_v1", "[]");
    lsDel("ficha_active_id");
    lsSet("history", "[]");''',
        '''    lsDel("hc");
    lsSet("fichas_v1", "[]");
    lsDel("ficha_active_id");
    lsSet("history", "[]");''',
        "purge anest_hc on finDeGuardiaPurge",
    )
    html = replace_once(
        html,
        'PRODID:-//Anest Assist v1.19//ES-MX//EN',
        'PRODID:-//Anest Assist v1.20//ES-MX//EN',
        "ICS prodid",
    )
    html = replace_once(
        html,
        't("01. CACHE_NAME === \'anest-assist-v1.19\'", ANEST_CFG.cacheName === "anest-assist-v1.19");',
        't("01. CACHE_NAME === \'anest-assist-v1.20\'", ANEST_CFG.cacheName === "anest-assist-v1.20");',
        "selftest 01 cacheName",
    )
    html = replace_once(
        html,
        'raPick("Dra. Nueva", "Viejo", "") === "Dra. Nueva" && raPick("", "Viejo", "") === "Viejo" && raPick(null, null, "x") === "x" && ANEST_CFG.version === "1.19");',
        'raPick("Dra. Nueva", "Viejo", "") === "Dra. Nueva" && raPick("", "Viejo", "") === "Viejo" && raPick(null, null, "x") === "x" && ANEST_CFG.version === "1.20");',
        "selftest 46 version",
    )
    html = replace_once(
        html,
        '''      raScribePurge();
      const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && !!gotSig && gotSig.aborted === true && noAudioLs;
    })());
    return res;''',
        '''      raScribePurge();
      const noAudioLs = Object.keys(localStorage).every((k) => k.indexOf("scribe_audio") < 0);
      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && !!gotSig && gotSig.aborted === true && noAudioLs;
    })());
    t("85. v1.20 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", (function () {
      if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
      const resSelf = window.RAHCUi.selfTest(window.RAHC);
      return Array.isArray(resSelf) && resSelf.length === 10 && resSelf.every((x) => x.pass);
    })());
    t("86. v1.20 Historia Clínica NOM-004: perfil anest NOM-006 valida documento y resume vía aérea", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "anest" }), "anest", { asa: "ASA II", via_aerea: "Mallampati I", ayuno: "8 h sólidos" }, window.RAHC);
      const txt = window.RAHCUi.buildTexto(doc, raHcReadMedico(), "anest", window.RAHC);
      return window.RAHC.validar(doc).ok === true && doc.exploracion.cabeza.indexOf("Mallampati I") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("ASA II") !== -1;
    })());
    t("87. v1.20 Historia Clínica NOM-004: clave propia anest_hc bajo ANEST_CFG.prefix y escape HTML en impresión", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      const doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "anest" }), "anest", { notas: "<script>alert(1)<\\/script>Valoración" }, window.RAHC);
      const h = window.RAHCUi.buildPrintHtml(doc, raHcReadMedico(), "anest", window.RAHC);
      return (ANEST_CFG.prefix + "hc") === "anest_hc" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
    })());
    return res;''',
        "append 3 HC selftests",
    )
    html = replace_once(
        html,
        '    $("px-pill-count").textContent = `${list.length} ficha${list.length===1?"":"s"}`;\n  }',
        '    $("px-pill-count").textContent = `${list.length} ficha${list.length===1?"":"s"}`;\n    raHcRefresh();\n  }',
        "refresh badge on updatePatientStrip",
    )
    html = replace_once(
        html,
        '''    // Render inicial
    initRaScribe();
    updatePatientStrip();''',
        '''    // Render inicial
    initRaScribe();
    try {
      if (window.RAHCUi && window.RAHC && $("ra-hc-host")) {
        raHc = window.RAHCUi.mount({
          host: $("ra-hc-host"),
          core: window.RAHC,
          app: "anest",
          appName: "Anest Assist",
          storageKey: ANEST_CFG.prefix + "hc",
          getPatient: () => {
            const p = getActivePatient();
            return p && !p.isDemo ? p : null;
          },
          getMedico: raHcReadMedico,
          onAppendToNota: (txt) => {
            const ed = $("nota-editor");
            if (!ed) return;
            const cur = ed.value.trim();
            ed.value = cur ? cur + "\\n\\n" + txt : txt;
            showToast("Historia clínica NOM-004 agregada a la nota.");
          },
          onToast: showToast
        });
      }
    } catch (_) { raHc = null; }
    updatePatientStrip();''',
        "mount RAHCUi",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Anest v1.20 patched successfully.")


if __name__ == "__main__":
    main()
