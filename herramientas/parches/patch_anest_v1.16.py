"""Parche Anest Assist v1.15 -> v1.16: Escriba clinico (Fase E3)."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

HTML_PATH = Path(ROOT) / "apps" / "anest" / "index.html"
SW_PATH = Path(ROOT) / "apps" / "anest" / "sw.js"

html_raw = rd(HTML_PATH)
html = html_raw.replace("\r\n", "\n")

# 1. CSS en <head>
html = rep(
    html,
    '  <link rel="apple-touch-icon" sizes="180x180" href="./icon-180.png" />\n',
    '  <link rel="apple-touch-icon" sizes="180x180" href="./icon-180.png" />\n  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />\n',
)

# 2. Bump todas las versiones y conteo de pruebas (v1.15 -> v1.16, 72 -> 76)
html = rep(html, "Anest Assist v1.15", "Anest Assist v1.16", 4)
html = rep(html, '<span class="badge accent">v1.15</span>', '<span class="badge accent">v1.16</span>', 1)
html = rep(html, 'version: "1.15",', 'version: "1.16",', 1)
html = rep(html, 'ANEST_CFG.version === "1.15"', 'ANEST_CFG.version === "1.16"', 1)
html = rep(html, "anest-assist-v1.15", "anest-assist-v1.16", 4)
html = rep(html, "(72 pruebas)", "(76 pruebas)", 1)
html = rep(html, "Pruebas (72)", "Pruebas (76)", 1)
html = rep(html, "72 PRUEBAS", "76 PRUEBAS", 2)

# 3. Boton del Escriba en Notas junto a Pulir con IA
html = rep(
    html,
    '          <button class="btn sm gold" id="btn-nota-ai" type="button">✨ Pulir con IA</button>\n',
    '          <button class="btn sm gold" id="btn-nota-ai" type="button">✨ Pulir con IA</button>\n'
    '          <span id="nota-scribe-host" class="no-print" style="display:contents"></span>\n',
)

# 4. Cargar ra-scribe-1.0.js despues de ra-core-1.2.js
html = rep(
    html,
    '  <script src="../../core/ra-core-1.2.js"></script>\n',
    '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>\n',
)

# 5. Mostrar pendientes del Escriba en Entrega SBAR si existen en la ficha activa
html = rep(
    html,
    '        <div class="field"><label>Pendientes / Alertas UCPA</label><input id="sb-pen" value="Vigilar EVA, NVPO y sangrado de herida; alta con Aldrete ≥9"/></div>\n',
    '        <div class="field"><label>Pendientes / Alertas UCPA</label><input id="sb-pen" value="${esc(Array.isArray(px.pendientes) && px.pendientes.length ? px.pendientes.join(\' · \') : \'Vigilar EVA, NVPO y sangrado de herida; alta con Aldrete ≥9\')}"/></div>\n',
)

# 6. Bloque Escriba clinico
SCRIBE_BLOCK = '''  /* =====================================================================
     ESCRIBA CLÍNICO v1.0 (Fase E3)
  ===================================================================== */
  let raScribeCtrl = null;
  const ANEST_SCRIBE_ADAPTER = {
    specialty: "anest",
    label: "Anestesiología",
    notas: [
      { id: "preanest", label: "Valoración preanestésica (NOM-006)" },
      { id: "trans", label: "Nota transanestésica" },
      { id: "postanest", label: "Nota postanestésica / UCPA (Aldrete)" },
      { id: "ic_dolor", label: "Interconsulta anestesiología / dolor" }
    ],
    campos: [
      { key: "via_aerea", label: "Vía aérea (Mallampati, TMD, Cormack)" },
      { key: "asa_ayuno", label: "Clasificación ASA, ayuno y riesgo" },
      { key: "tecnica_anest", label: "Técnica anestésica e incidentes" }
    ],
    faltantes: [
      "Estado físico ASA, horas de ayuno sólidos/líquidos y alergias conocidas",
      "Valoración de vía aérea (Mallampati, apertura bucal, distancia tiromentoniana)",
      "Signos vitales basales o transanestésicos y analgesia / profilaxis NVPO",
      "Puntaje de Aldrete y criterios de egreso UCPA cuando aplique"
    ],
    reglas: [
      "NUNCA inventes dosis de anestésicos, mililitros de infusión, balance hídrico ni puntajes ASA/Mallampati/Aldrete; conserva solo las cifras dictadas.",
      "Si falta valoración de vía aérea, ayuno o alergias en el dictado, márcalo como [No referido — verificar] y repórtalo en faltantes."
    ]
  };
  const ANEST_SV_LABELS = { ta: "TA", fc: "FC", fr: "FR", temp: "T", spo2: "SpO2", glu: "Gluc" };
  function anestSvRegex(svKey) {
    const lbl = ANEST_SV_LABELS[svKey] || svKey;
    return new RegExp("(?:^|[,;\\\\n\\\\s])" + lbl + "\\\\s*:?\\\\s*([^,;\\\\n]+)", "i");
  }
  function raScribeRead(id) {
    if (!id) return "";
    if (id.startsWith("sv:")) {
      const k = id.slice(3);
      const ed = $("nota-editor");
      if (!ed) return "";
      const m = String(ed.value || "").match(anestSvRegex(k));
      return m ? String(m[1] || "").trim() : "";
    }
    const el = $(id);
    return el ? String(el.value || "") : "";
  }
  function raScribeWrite(id, texto, modo) {
    if (!id) return;
    const val = String(texto || "").trim();
    if (!val) return;
    if (id.startsWith("sv:")) {
      const k = id.slice(3);
      const ed = $("nota-editor");
      if (!ed) return;
      const cur = String(ed.value || "").trim();
      const re = anestSvRegex(k);
      if (re.test(cur) && modo === "agregar") return;
      const entry = (ANEST_SV_LABELS[k] || k) + " " + val;
      if (re.test(cur) && modo === "reemplazar") {
        ed.value = cur.replace(re, (full) => {
          const lead = full.charAt(0);
          return (lead === "," || lead === ";" || lead === " " || lead === "\\n") ? (lead + entry) : entry;
        });
      } else if (!re.test(cur)) {
        ed.value = cur ? (cur + "\\nSIGNOS VITALES: " + entry) : ("SIGNOS VITALES: " + entry);
      }
      return;
    }
    const el = $(id);
    if (!el) return;
    const prev = String(el.value || "").trim();
    if (modo === "reemplazar" || !prev) {
      el.value = val;
    } else if (!prev.includes(val)) {
      el.value = prev + "\\n" + val;
    }
  }
  function raScribeAddPend(lines) {
    if (!Array.isArray(lines) || !lines.length) return;
    let list = [];
    try { list = JSON.parse(lsGet("fichas_v1", "[]")); } catch (_) { list = []; }
    const activeId = lsGet("ficha_active_id", "");
    const f = list.find((p) => p.id === activeId) || list[0];
    if (!f) {
      showToast("Crea o activa una ficha para guardar pendientes.");
      return;
    }
    if (!Array.isArray(f.pendientes)) f.pendientes = [];
    for (const raw of lines) {
      if (f.pendientes.length >= 30) break;
      const item = String(raw || "").trim();
      if (!item) continue;
      if (!f.pendientes.includes(item)) f.pendientes.push(item);
    }
    lsSet("fichas_v1", JSON.stringify(list.slice(0, 30)));
    if (activeGView === "sbar") renderGuardia("sbar");
  }
  function raScribePurge() {
    if (raScribeCtrl && typeof raScribeCtrl.purge === "function") {
      try { raScribeCtrl.purge(); } catch (_) {}
    } else {
      try { sessionStorage.removeItem("ra_v1_anest_scribe_pend"); } catch (_) {}
    }
  }
  function initRaScribe() {
    const btn = $("nota-scribe-host");
    if (!btn || !window.RAScribe || typeof window.RAScribe.mount !== "function") return;
    try {
      raScribeCtrl = window.RAScribe.mount({
        appId: "anest",
        adapter: ANEST_SCRIBE_ADAPTER,
        button: btn,
        known: aiKnown,
        toast: showToast,
        fieldMap: {
          "nom.resumen_clinico": "nota-editor",
          "nom.subjetivo": "nota-editor",
          "nom.objetivo": "nota-editor",
          "nom.estudios_labs": "nota-editor",
          "nom.analisis_diagnostico": "nota-editor",
          "nom.plan_manejo": "nota-editor",
          "nom.pronostico": "nota-editor",
          "sv.ta": "sv:ta",
          "sv.fc": "sv:fc",
          "sv.fr": "sv:fr",
          "sv.temp": "sv:temp",
          "sv.spo2": "sv:spo2",
          "sv.glu": "sv:glu",
          "esp.via_aerea": "nota-editor",
          "esp.asa_ayuno": "nota-editor",
          "esp.tecnica_anest": "nota-editor"
        },
        readField: raScribeRead,
        writeField: raScribeWrite,
        addPendientes: raScribeAddPend,
        send: (body) => callBridgeAI({ systemText: body.systemInstruction, userParts: [{ text: body.prompt }], maxTokens: 2048 })
      });
    } catch (_) {}
  }

'''

html = rep(
    html,
    "  /* =====================================================================\n     INICIALIZACIÓN Y EVENTOS GLOBALES\n  ===================================================================== */",
    SCRIBE_BLOCK + "  /* =====================================================================\n     INICIALIZACIÓN Y EVENTOS GLOBALES\n  ===================================================================== */",
)

# 7. Hooks de purga y montaje
html = rep(
    html,
    '  function finDeGuardiaPurge() {\n    lsSet("fichas_v1", "[]");',
    '  function finDeGuardiaPurge() {\n    raScribePurge();\n    lsSet("fichas_v1", "[]");',
)

html = rep(
    html,
    '    $("ficha-list-box").querySelectorAll("[data-sel-px]").forEach((b) => b.addEventListener("click", () => {\n'
    '      lsSet("ficha_active_id", b.dataset.selPx);',
    '    $("ficha-list-box").querySelectorAll("[data-sel-px]").forEach((b) => b.addEventListener("click", () => {\n'
    '      raScribePurge();\n'
    '      lsSet("ficha_active_id", b.dataset.selPx);',
)

html = rep(
    html,
    '    $("btn-ficha-new").addEventListener("click", () => { lsDel("ficha_active_id");',
    '    $("btn-ficha-new").addEventListener("click", () => { raScribePurge(); lsDel("ficha_active_id");',
)

html = rep(
    html,
    '    $("btn-ficha-del").addEventListener("click", () => {\n      let list = [];',
    '    $("btn-ficha-del").addEventListener("click", () => {\n      raScribePurge();\n      let list = [];',
)

html = rep(
    html,
    '      updatePatientStrip(); renderMotor(); renderCrisis(); renderRxTab();\n      showToast("Respaldo restaurado correctamente");',
    '      raScribePurge();\n      updatePatientStrip(); renderMotor(); renderCrisis(); renderRxTab();\n      showToast("Respaldo restaurado correctamente");',
)

html = rep(
    html,
    "    updatePatientStrip();\n    renderMotor(\"c-pesos\");",
    "    initRaScribe();\n    updatePatientStrip();\n    renderMotor(\"c-pesos\");",
)

# 8. 4 pruebas deterministicas (#73-#76)
TESTS_BLOCK = '''    t("73. v1.16 Escriba clínico: RAScribe montado, botón visible en Notas y adaptador Anestesiología con campos vía aérea/ASA/técnica", (function () {
      return !!window.RAScribe && !!raScribeCtrl && !!document.querySelector("#nota-scribe-host .ras-launch") && ANEST_SCRIBE_ADAPTER.specialty === "anest" && ANEST_SCRIBE_ADAPTER.campos.length === 3;
    })());
    t("74. v1.16 Escriba writeField: TA existente en #nota-editor no se pisa con agregar; secciones nuevas y FC se agregan", (function () {
      const prev = $("nota-editor").value;
      try {
        $("nota-editor").value = "SIGNOS VITALES: TA 122/76 mmHg\\nValoración preanestésica inicial.";
        raScribeWrite("sv:ta", "90/60", "agregar");
        raScribeWrite("sv:fc", "72", "agregar");
        raScribeWrite("nota-editor", "Vía aérea Mallampati II.", "agregar");
        const val = $("nota-editor").value;
        return val.includes("TA 122/76") && !val.includes("90/60") && val.includes("FC 72") && val.includes("Vía aérea Mallampati II.");
      } finally {
        $("nota-editor").value = prev;
      }
    })());
    t("75. v1.16 Escriba pendientes y purga: addPendientes respeta tope 30 en ficha activa y purge limpia sessionStorage", (function () {
      const prevFichas = lsGet("fichas_v1", "[]"), prevAct = lsGet("ficha_active_id", "");
      const prevSess = (() => { try { return sessionStorage.getItem("ra_v1_anest_scribe_pend"); } catch (_) { return null; } })();
      try {
        const tmp = [{ id: "px_anest_test", ini: "T.A.", sala: "Qx 1", edad: 40, sexo: "F", peso: 65, talla: 162, cr: 0.8, asa: "II", cx: "Lap", alergias: "", emb: false, anticoag: false, pendientes: [] }];
        lsSet("fichas_v1", JSON.stringify(tmp));
        lsSet("ficha_active_id", "px_anest_test");
        const batch = Array.from({ length: 40 }, (_, i) => "Pendiente anest " + (i + 1));
        raScribeAddPend(batch);
        const saved = JSON.parse(lsGet("fichas_v1", "[]"))[0];
        const okTope = !!saved && Array.isArray(saved.pendientes) && saved.pendientes.length === 30;
        sessionStorage.setItem("ra_v1_anest_scribe_pend", JSON.stringify(["tmp"]));
        raScribePurge();
        const okPurge = sessionStorage.getItem("ra_v1_anest_scribe_pend") === null;
        return okTope && okPurge;
      } finally {
        lsSet("fichas_v1", prevFichas);
        if (prevAct) lsSet("ficha_active_id", prevAct);
        else lsDel("ficha_active_id");
        try {
          if (prevSess === null) sessionStorage.removeItem("ra_v1_anest_scribe_pend");
          else sessionStorage.setItem("ra_v1_anest_scribe_pend", prevSess);
        } catch (_) {}
      }
    })());
    t("76. v1.16 Escriba adaptador Anestesiología: 4 notas y reglas anti-invención de dosis/puntajes", (function () {
      const rTxt = ANEST_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
      const fTxt = ANEST_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
      return ANEST_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("dosis") && rTxt.includes("aldrete") && fTxt.includes("mallampati");
    })());
'''

html = rep(
    html,
    '      return ibw > 65 && ibw < 67 && real.mgPorHora === 150 && real.avisoLido === false && ideal.avisoLido === true &&\n'
    '        falta(trSin) && !falta(trCon);\n'
    '    })());\n'
    '    return res;',
    '      return ibw > 65 && ibw < 67 && real.mgPorHora === 150 && real.avisoLido === false && ideal.avisoLido === true &&\n'
    '        falta(trSin) && !falta(trCon);\n'
    '    })());\n' + TESTS_BLOCK + '    return res;',
)

wr(HTML_PATH, eol(html_raw, html))

# 9. sw.js
sw_raw = rd(SW_PATH)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Anest Assist v1.15", "Anest Assist v1.16")
sw = rep(sw, 'const CACHE_NAME = "anest-assist-v1.15";', 'const CACHE_NAME = "anest-assist-v1.16";')
sw = rep(
    sw,
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js"];',
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];',
)
wr(SW_PATH, eol(sw_raw, sw))
print("OK Anest v1.16 parcheada")
