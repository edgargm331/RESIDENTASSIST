from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    cnt = text.count(old)
    if cnt != 1:
        raise RuntimeError(f"Expected 1 occurrence for {label}, found {cnt}")
    return text.replace(old, new, 1)


def main() -> None:
    sw_path = ROOT / "apps" / "urg" / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = replace_once(
        sw,
        "/* Urg Assist v1.15 — Service Worker 100% Offline (residentassist.app/apps/urg/)",
        "/* Urg Assist v1.16 — Service Worker 100% Offline (residentassist.app/apps/urg/)",
        "sw header",
    )
    sw = replace_once(
        sw,
        'const CACHE_NAME = "urg-assist-v1.15";',
        'const CACHE_NAME = "urg-assist-v1.16";',
        "sw cache name",
    )
    sw = replace_once(
        sw,
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css"];',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.1.js", "../../core/ra-scribe-1.1.css", "../../core/ra-hc-1.0.js", "../../core/ra-hc-ui-1.0.js", "../../core/ra-hc-ui-1.0.css"];',
        "sw core assets",
    )
    with open(sw_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sw)

    html_path = ROOT / "apps" / "urg" / "index.html"
    html = html_path.read_text(encoding="utf-8")
    html = replace_once(
        html,
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.1.css" />\n  <link rel="stylesheet" href="../../core/ra-hc-ui-1.0.css" />',
        "hc ui stylesheet",
    )
    html = replace_once(
        html,
        "<div><strong>Urg Assist v1.15 · Motor determinístico offline</strong>",
        "<div><strong>Urg Assist v1.16 · Motor determinístico offline</strong>",
        "banner version",
    )
    html = replace_once(
        html,
        '            <div class="btn-row no-print">\n              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg> Enviar al Expediente (Recetario)</button>\n            </div>',
        '            <div class="btn-row no-print">\n              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-expediente"><svg class="ic gold"><use href="#i-file"/></svg> Enviar al Expediente (Recetario)</button>\n            </div>\n            <div id="ra-hc-host" class="no-print" style="margin-top:8px"></div>',
        "ra-hc-host mount point",
    )
    html = replace_once(
        html,
        "<div><strong>Urg Assist v1.15</strong> · Resident Assist · Urgencias Médico-Quirúrgicas (México)</div>",
        "<div><strong>Urg Assist v1.16</strong> · Resident Assist · Urgencias Médico-Quirúrgicas (México)</div>",
        "footer version",
    )
    html = replace_once(
        html,
        '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.15</span></h3>',
        '<h3 id="cfg-title">Ajustes <span class="ver-chip">Urg v1.16</span></h3>',
        "settings title",
    )
    html = replace_once(
        html,
        "<h4>Autodiagnóstico Clínico Determinístico (75 pruebas)</h4>",
        "<h4>Autodiagnóstico Clínico Determinístico (78 pruebas)</h4>",
        "selftest count",
    )
    html = replace_once(
        html,
        '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>',
        '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.1.js"></script>\n  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-hc-ui-1.0.js"></script>',
        "core hc scripts",
    )
    html = replace_once(
        html,
        '''    draft: "ra_v1_urg_draft",
    purgeHours: "ra_v1_urg_purge_hours"
  };''',
        '''    draft: "ra_v1_urg_draft",
    hc: "ra_v1_urg_hc",
    purgeHours: "ra_v1_urg_purge_hours"
  };
  var raHc = null;
  function raHcRefresh() { try { if (raHc) raHc.refreshBadge(); } catch (e) {} }''',
        "KEYS.hc and raHc state in ES5",
    )
    html = replace_once(
        html,
        '''    recalcAllClinical();
    renderRx();
    renderSbarPanel();
  }''',
        '''    recalcAllClinical();
    renderRx();
    renderSbarPanel();
    raHcRefresh();
  }''',
        "refresh badge on syncPatientToUI",
    )
    html = replace_once(
        html,
        '''      history: lsGet(KEYS.history, []),
      rol: lsGet(KEYS.rol, {}),''',
        '''      history: lsGet(KEYS.history, []),
      hc: lsGet(KEYS.hc, {}),
      rol: lsGet(KEYS.rol, {}),''',
        "include KEYS.hc in collectBackupData",
    )
    html = replace_once(
        html,
        '''      for (i = 0; i < ks.length; i++) { if (ks[i].indexOf("scribe_audio") >= 0) noAudioLs = false; }
      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
    })(), "");''',
        '''      for (i = 0; i < ks.length; i++) { if (ks[i].indexOf("scribe_audio") >= 0) noAudioLs = false; }
      return br.task === "scribe" && !/audioBase64|inlineData|data:audio/i.test(brJson) && gotSig === ac.signal && noAudioLs;
    })(), "");

    check("76. v1.16 Historia Clínica NOM-004: RAHC 1.0 y RAHCUi 1.0 montados y selfTest interno 10/10", (function () {
      if (!window.RAHC || !window.RAHCUi || !raHc || !$("btn-ra-hc-open")) return false;
      var resSelf = window.RAHCUi.selfTest(window.RAHC), j;
      if (!Array.isArray(resSelf) || resSelf.length !== 10) return false;
      for (j = 0; j < resSelf.length; j++) { if (!resSelf[j].pass) return false; }
      return true;
    })(), "");

    check("77. v1.16 Historia Clínica NOM-004: perfil urg ABCDE valida documento y resume déficit neurológico", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      var doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "urg" }), "urg", { triage: "Amarillo", deficit_d: "Glasgow 15" }, window.RAHC);
      var d = raDoctorGet();
      var med = { nombre: d.name || "", cedula: d.ced || "", unidad: d.inst || "", domicilio: d.addr || "", especialidad: d.spec || "" };
      var txt = window.RAHCUi.buildTexto(doc, med, "urg", window.RAHC);
      return window.RAHC.validar(doc).ok === true && doc.exploracion.neurologico.indexOf("Glasgow 15") !== -1 && doc.identificacion.extendida === null && doc.firma.metodo === "ninguna" && txt.indexOf("SECCIÓN CLÍNICA") !== -1 && txt.indexOf("Amarillo") !== -1;
    })(), "");

    check("78. v1.16 Historia Clínica NOM-004: clave ra_v1_urg_hc respaldada en collectBackupData y escape HTML", (function () {
      if (!window.RAHC || !window.RAHCUi) return false;
      var doc = window.RAHCUi.applySpecToDoc(window.RAHC.nuevo({ app: "urg" }), "urg", { notas: "<script>alert(1)<\\/script>Triage" }, window.RAHC);
      var d = raDoctorGet();
      var med = { nombre: d.name || "", cedula: d.ced || "", unidad: d.inst || "", domicilio: d.addr || "", especialidad: d.spec || "" };
      var h = window.RAHCUi.buildPrintHtml(doc, med, "urg", window.RAHC);
      var bk = collectBackupData();
      return KEYS.hc === "ra_v1_urg_hc" && bk && typeof bk.hc === "object" && h.indexOf("<script>") === -1 && h.indexOf("&lt;script&gt;") !== -1;
    })(), "");''',
        "append 3 HC selftests in ES5",
    )
    html = replace_once(
        html,
        '      [KEYS.patients, KEYS.activePx, KEYS.history, KEYS.labs, KEYS.draft].forEach(function (k) { localStorage.removeItem(k); });',
        '      [KEYS.patients, KEYS.activePx, KEYS.history, KEYS.labs, KEYS.draft, KEYS.hc].forEach(function (k) { localStorage.removeItem(k); });',
        "purge KEYS.hc on btn-end-shift",
    )
    html = replace_once(
        html,
        '        if (Array.isArray(data.history)) lsSet(KEYS.history, data.history);\n        if (data.rol) lsSet(KEYS.rol, raRolMergeUrg(lsGet(KEYS.rol, null), raRolUrg(data.rol)));',
        '        if (Array.isArray(data.history)) lsSet(KEYS.history, data.history);\n        if (data.hc && typeof data.hc === "object") lsSet(KEYS.hc, data.hc);\n        if (data.rol) lsSet(KEYS.rol, raRolMergeUrg(lsGet(KEYS.rol, null), raRolUrg(data.rol)));',
        "restore KEYS.hc from encrypted backup",
    )
    html = replace_once(
        html,
        '''    } catch (e) {}
  }

  /* Arranque inicial */''',
        '''    } catch (e) {}
  }

  function initRaHc() {
    var host = $("ra-hc-host");
    if (!host || !window.RAHC || !window.RAHCUi || typeof window.RAHCUi.mount !== "function") return;
    try {
      raHc = window.RAHCUi.mount({
        host: host,
        core: window.RAHC,
        app: "urg",
        appName: "Urg Assist",
        storageKey: KEYS.hc,
        getPatient: getActivePatient,
        getMedico: function () {
          var d = raDoctorGet();
          return { nombre: d.name || "", cedula: d.ced || "", unidad: d.inst || "", domicilio: d.addr || "", especialidad: d.spec || "" };
        },
        onAppendToNota: function (txt) { appendToNoteResults(txt); },
        onToast: showToast
      });
    } catch (e) { raHc = null; }
  }

  /* Arranque inicial */''',
        "define initRaHc in ES5",
    )
    html = replace_once(
        html,
        '    initRaScribe();\n    syncPatientToUI();',
        '    initRaScribe();\n    initRaHc();\n    syncPatientToUI();',
        "call initRaHc in init",
    )
    with open(html_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("Urg v1.16 patched successfully.")


if __name__ == "__main__":
    main()
