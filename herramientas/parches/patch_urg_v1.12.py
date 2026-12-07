"""Parche Urg Assist v1.11 -> v1.12: Escriba clinico (Fase E3, ES5 puro)."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, bump, ROOT

HTML_PATH = Path(ROOT) / "apps" / "urg" / "index.html"
SW_PATH = Path(ROOT) / "apps" / "urg" / "sw.js"

# 1. CSS en <head>
html_raw = rd(HTML_PATH)
html = html_raw.replace("\r\n", "\n")
html = rep(
    html,
    '  <link rel="apple-touch-icon" href="./icon.svg" />\n',
    '  <link rel="apple-touch-icon" href="./icon.svg" />\n  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />\n',
)

# 2. Bump visible versions v1.11 -> v1.12 (y 63 -> 67 pruebas)
html = rep(html, "Urg Assist v1.11", "Urg Assist v1.12", 2)
html = rep(html, "Urg v1.11", "Urg v1.12", 1)
html = rep(html, "<!-- Suite de 63 pruebas", "<!-- Suite de 67 pruebas", 1)
html = rep(html, "(63 pruebas)", "(67 pruebas)", 1)

# 3. Boton del Escriba en Notas NOM-004 junto a Dictar
html = rep(
    html,
    '              <button type="button" class="btn btn-primary btn-sm" id="btn-dictate"><svg class="ic"><use href="#i-mic"/></svg> <span id="dictate-lbl">Dictar (es-MX)</span></button>\n',
    '              <button type="button" class="btn btn-primary btn-sm" id="btn-dictate"><svg class="ic"><use href="#i-mic"/></svg> <span id="dictate-lbl">Dictar (es-MX)</span></button>\n'
    '              <button type="button" class="btn btn-ghost-gold btn-sm" id="btn-nota-scribe"><svg class="ic"><use href="#i-sparkles"/></svg> Escriba clínico</button>\n',
)

# 4. Cargar ra-scribe-1.0.js despues de ra-core-1.2.js
html = rep(
    html,
    '  <script src="../../core/ra-core-1.2.js"></script>\n',
    '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>\n',
)

# 5. Bloque Escriba clinico (ES5 PURO) + hooks de purga + 4 pruebas (#64-#67)
SCRIBE_BLOCK = '''  /* =========================================================================
   * ESCRIBA CLINICO v1.0 (Fase E3, ES5 puro)
   * ========================================================================= */
  var raScribeCtrl = null;
  var URG_SCRIBE_ADAPTER = {
    specialty: "urgencias",
    label: "Urgencias",
    notas: [
      { id: "inicial", label: "Ingreso a Urgencias" },
      { id: "evolucion", label: "Evolución / Revaloración" },
      { id: "choque", label: "Choque / Estabilización" },
      { id: "egreso", label: "Nota de Egreso / Alta" }
    ],
    campos: [
      { key: "abcde_urg", label: "Exploración ABCDE / Física" },
      { key: "escala_urg", label: "Escalas / Estudios críticos" }
    ],
    faltantes: [
      "Signos vitales completos (TA, FC, FR, Temp, SpO2, Glucemia capilar)",
      "Escala de coma de Glasgow y estado neurovascular / perfusión",
      "Alergias conocidas, peso estimado y vía aérea si inestable",
      "Hora de inicio de síntomas, diagnóstico sindromático y destino"
    ],
    reglas: [
      "NUNCA inventes dosis de fármacos, mililitros de infusión ni tiempos puerta-aguja; conserva exactamente las cifras referidas.",
      "Documenta ABCDE y datos de alarma explicitos sin asumir hallazgos normales no explorados."
    ]
  };
  var URG_SV_LABELS = { ta: "TA", fc: "FC", fr: "FR", temp: "T", spo2: "SpO2", glu: "Gluc" };
  function urgSvRegex(svKey) {
    var lbl = URG_SV_LABELS[svKey] || svKey;
    return new RegExp("(?:^|[,;\\\\s])" + lbl + "\\\\s+([^,;\\\\n]+)", "i");
  }
  function raScribeRead(id) {
    if (!id) return "";
    if (id.indexOf("sv:") === 0) {
      var k = id.slice(3);
      var box = $("note-vitals");
      if (!box) return "";
      var m = String(box.value || "").match(urgSvRegex(k));
      return m ? String(m[1] || "").trim() : "";
    }
    var el = $(id);
    if (!el) return "";
    if (id === "note-prog") {
      return el.value === "Reservado a evolución" ? "" : String(el.value || "");
    }
    return String(el.value || "");
  }
  function raScribeWrite(id, texto, modo) {
    if (!id) return;
    var val = String(texto || "").trim();
    if (!val) return;
    if (id.indexOf("sv:") === 0) {
      var k = id.slice(3);
      var box = $("note-vitals");
      if (!box) return;
      var cur = String(box.value || "").trim();
      var re = urgSvRegex(k);
      var exists = re.test(cur);
      if (exists && modo === "agregar") return;
      var entry = (URG_SV_LABELS[k] || k) + " " + val;
      if (exists && modo === "reemplazar") {
        box.value = cur.replace(re, function (full) {
          var lead = full.charAt(0);
          return (lead === "," || lead === ";" || lead === " ") ? (lead + entry) : entry;
        });
      } else if (!exists) {
        box.value = cur ? (cur + ", " + entry) : entry;
      }
      saveDraft();
      return;
    }
    var el = $(id);
    if (!el) return;
    if (id === "note-prog") {
      if (modo === "agregar" && el.value && el.value !== "Reservado a evolución") return;
      var low = val.toLowerCase();
      if (low.indexOf("bueno") !== -1) el.value = "Bueno para la vida y la función";
      else if (low.indexOf("delicado") !== -1) el.value = "Delicado para la vida, reservado para la función";
      else if (low.indexOf("grave") !== -1) el.value = "Grave para la vida y la función";
      else el.value = "Reservado a evolución";
      saveDraft();
      return;
    }
    var prev = String(el.value || "").trim();
    if (modo === "reemplazar" || !prev) {
      el.value = val;
    } else {
      el.value = prev + "\\n" + val;
    }
    saveDraft();
  }
  function raScribeAddPend(lines) {
    if (!Array.isArray(lines) || !lines.length) return;
    var p = getActivePatient();
    var existing = String(p.pending || "").split(/\\r?\\n/).map(function (x) { return x.trim(); }).filter(function (x) { return !!x; });
    var i, item;
    for (i = 0; i < lines.length; i++) {
      if (existing.length >= 30) break;
      item = String(lines[i] || "").trim();
      if (!item) continue;
      if (existing.indexOf(item) === -1) existing.push(item);
    }
    p.pending = existing.join("\\n");
    p.updatedAt = nowIso();
    lsSet(KEYS.patients, state.patients);
    if ($("ficha-pending") && !$("modal-ficha").classList.contains("hidden")) {
      $("ficha-pending").value = p.pending;
    }
    renderSbarPanel();
  }
  function raScribeSend(body) {
    return callAiBridge(body).then(function (res) {
      return res && res.text ? res.text : "";
    });
  }
  function raScribePurge() {
    if (raScribeCtrl && typeof raScribeCtrl.purge === "function") {
      try { raScribeCtrl.purge(); } catch (e) {}
    } else {
      try { sessionStorage.removeItem("ra_v1_urg_scribe_pend"); } catch (e) {}
    }
  }
  function initRaScribe() {
    var btn = $("btn-nota-scribe");
    if (!btn || !window.RAScribe || typeof window.RAScribe.mount !== "function") return;
    try {
      raScribeCtrl = window.RAScribe.mount({
        appId: "urg",
        adapter: URG_SCRIBE_ADAPTER,
        button: btn,
        known: aiKnown,
        toast: showToast,
        fieldMap: {
          "nom.resumen_clinico": "note-chief",
          "nom.subjetivo": "note-hpi",
          "nom.objetivo": "note-exam",
          "nom.estudios_labs": "note-results",
          "nom.analisis_diagnostico": "note-dx",
          "nom.plan_manejo": "note-plan",
          "nom.pronostico": "note-prog",
          "sv.ta": "sv:ta",
          "sv.fc": "sv:fc",
          "sv.fr": "sv:fr",
          "sv.temp": "sv:temp",
          "sv.spo2": "sv:spo2",
          "sv.glu": "sv:glu",
          "esp.abcde_urg": "note-exam",
          "esp.escala_urg": "note-results"
        },
        readField: raScribeRead,
        writeField: raScribeWrite,
        addPendientes: raScribeAddPend,
        send: raScribeSend
      });
    } catch (e) {}
  }

'''

html = rep(
    html,
    '  /* Arranque inicial */\n  function init() {',
    SCRIBE_BLOCK + '  /* Arranque inicial */\n  function init() {',
)

# 6. Hooks de purga en cambio/borrado de paciente, activar ficha, Fin de guardia, restore backup, e initRaScribe en init()
html = rep(
    html,
    '    $("ficha-select").addEventListener("change", function () {\n'
    '      state.activePxId = $("ficha-select").value;\n'
    '      localStorage.setItem(KEYS.activePx, state.activePxId);\n'
    '      populateFichaModal();\n'
    '      syncPatientToUI();\n'
    '    });\n',
    '    $("ficha-select").addEventListener("change", function () {\n'
    '      raScribePurge();\n'
    '      state.activePxId = $("ficha-select").value;\n'
    '      localStorage.setItem(KEYS.activePx, state.activePxId);\n'
    '      populateFichaModal();\n'
    '      syncPatientToUI();\n'
    '    });\n',
)

html = rep(
    html,
    '    $("btn-ficha-add").addEventListener("click", function () {\n'
    '      var np = defaultPatient();',
    '    $("btn-ficha-add").addEventListener("click", function () {\n'
    '      raScribePurge();\n'
    '      var np = defaultPatient();',
)

html = rep(
    html,
    '      state.patients = state.patients.filter(function (p) { return p.id !== state.activePxId; });\n'
    '      state.activePxId = state.patients[0].id;',
    '      raScribePurge();\n'
    '      state.patients = state.patients.filter(function (p) { return p.id !== state.activePxId; });\n'
    '      state.activePxId = state.patients[0].id;',
)

html = rep(
    html,
    '      b.addEventListener("click", function () {\n'
    '        state.activePxId = b.getAttribute("data-px");\n'
    '        localStorage.setItem(KEYS.activePx, state.activePxId);',
    '      b.addEventListener("click", function () {\n'
    '        raScribePurge();\n'
    '        state.activePxId = b.getAttribute("data-px");\n'
    '        localStorage.setItem(KEYS.activePx, state.activePxId);',
    2,
)

html = rep(
    html,
    '      [KEYS.patients, KEYS.activePx, KEYS.history, KEYS.labs, KEYS.draft].forEach(function (k) { localStorage.removeItem(k); });\n',
    '      raScribePurge();\n'
    '      [KEYS.patients, KEYS.activePx, KEYS.history, KEYS.labs, KEYS.draft].forEach(function (k) { localStorage.removeItem(k); });\n',
)

html = rep(
    html,
    '        loadPatients();\n        loadHistory();\n        loadRol();',
    '        raScribePurge();\n        loadPatients();\n        loadHistory();\n        loadRol();',
)

html = rep(
    html,
    '    bindAllEvents();\n    syncPatientToUI();',
    '    bindAllEvents();\n    initRaScribe();\n    syncPatientToUI();',
)

# 7. 4 pruebas deterministicas (#64-#67, ES5 puro)
TESTS_BLOCK = '''    /* 64-67: v1.12 · Escriba clinico (ES5 puro) */
    check("64. v1.12 Escriba clínico: RAScribe montado y botón visible en Notas NOM-004", (function () {
      try {
        return !!window.RAScribe && !!raScribeCtrl && !!$("btn-nota-scribe") && URG_SCRIBE_ADAPTER.specialty === "urgencias";
      } catch (e) { return false; }
    })(), "");

    check("65. v1.12 Escriba writeField: vitales existentes en #note-vitals no se pisan con agregar; nota se agrega y pronóstico selecciona opción válida", (function () {
      var prevVit = $("note-vitals").value;
      var prevHpi = $("note-hpi").value;
      var prevProg = $("note-prog").value;
      var prevDraft = localStorage.getItem(KEYS.draft);
      try {
        $("note-vitals").value = "TA 130/80";
        raScribeWrite("sv:ta", "110/70", "agregar");
        raScribeWrite("sv:fc", "98", "agregar");
        var okVit = $("note-vitals").value.indexOf("TA 130/80") !== -1 && $("note-vitals").value.indexOf("FC 98") !== -1 && $("note-vitals").value.indexOf("110/70") === -1;
        $("note-hpi").value = "Evolución inicial.";
        raScribeWrite("note-hpi", "Revaloración sin deterioro.", "agregar");
        var okHpi = $("note-hpi").value.indexOf("Evolución inicial.") !== -1 && $("note-hpi").value.indexOf("Revaloración sin deterioro.") !== -1;
        $("note-prog").value = "Reservado a evolución";
        raScribeWrite("note-prog", "Grave para la vida y la función", "agregar");
        var okProg = $("note-prog").value === "Grave para la vida y la función";
        return okVit && okHpi && okProg;
      } catch (e) {
        return false;
      } finally {
        $("note-vitals").value = prevVit;
        $("note-hpi").value = prevHpi;
        $("note-prog").value = prevProg;
        if (prevDraft === null) localStorage.removeItem(KEYS.draft);
        else localStorage.setItem(KEYS.draft, prevDraft);
      }
    })(), "");

    check("66. v1.12 Escriba pendientes y purga: addPendientes respeta tope 30 y purge limpia sessionStorage", (function () {
      var p = getActivePatient();
      var prevPend = p.pending;
      var prevPxLs = localStorage.getItem(KEYS.patients);
      var prevSess = null;
      try { prevSess = sessionStorage.getItem("ra_v1_urg_scribe_pend"); } catch (e) {}
      try {
        p.pending = "";
        var arr = [], idx;
        for (idx = 1; idx <= 40; idx++) arr.push("Pendiente urg test " + idx);
        raScribeAddPend(arr);
        var savedLines = String(p.pending || "").split(/\\r?\\n/).filter(function (x) { return !!x; });
        var okTope = savedLines.length === 30;
        sessionStorage.setItem("ra_v1_urg_scribe_pend", JSON.stringify(["temporal"]));
        raScribePurge();
        var cleared = sessionStorage.getItem("ra_v1_urg_scribe_pend") === null;
        return okTope && cleared;
      } catch (e) {
        return false;
      } finally {
        p.pending = prevPend;
        if (prevPxLs === null) localStorage.removeItem(KEYS.patients);
        else localStorage.setItem(KEYS.patients, prevPxLs);
        renderSbarPanel();
        try {
          if (prevSess === null) sessionStorage.removeItem("ra_v1_urg_scribe_pend");
          else sessionStorage.setItem("ra_v1_urg_scribe_pend", prevSess);
        } catch (e2) {}
      }
    })(), "");

    check("67. v1.12 Escriba adaptador Urgencias: 4 tipos de nota, faltantes y reglas anti-invención de dosis", (function () {
      try {
        var rTxt = (URG_SCRIBE_ADAPTER.reglas || []).join(" ").toLowerCase();
        var fTxt = (URG_SCRIBE_ADAPTER.faltantes || []).join(" ").toLowerCase();
        return URG_SCRIBE_ADAPTER.notas.length === 4 && rTxt.indexOf("dosis") !== -1 && fTxt.indexOf("glasgow") !== -1;
      } catch (e) { return false; }
    })(), "");

'''

html = rep(
    html,
    '    var passed = results.filter(function (r) { return r.pass; }).length;\n',
    TESTS_BLOCK + '    var passed = results.filter(function (r) { return r.pass; }).length;\n',
)

wr(HTML_PATH, eol(html_raw, html))

# 8. Actualizar sw.js
sw_raw = rd(SW_PATH)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Urg Assist v1.11", "Urg Assist v1.12")
sw = rep(sw, 'const CACHE_NAME = "urg-assist-v1.11";', 'const CACHE_NAME = "urg-assist-v1.12";')
sw = rep(
    sw,
    'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js"];',
    'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];',
)
wr(SW_PATH, eol(sw_raw, sw))
print("OK Urg v1.12 parcheada")
