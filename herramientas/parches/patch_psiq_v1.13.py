"""Parche Psiq Assist v1.12 -> v1.13: Escriba clinico con candado de riesgo suicida (Fase E3)."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

HTML_PATH = Path(ROOT) / "apps" / "psiq" / "index.html"
SW_PATH = Path(ROOT) / "apps" / "psiq" / "sw.js"

html_raw = rd(HTML_PATH)
html = html_raw.replace("\r\n", "\n")

# 1. CSS en <head>
html = rep(
    html,
    '  <link rel="apple-touch-icon" href="./icon.svg" />\n',
    '  <link rel="apple-touch-icon" href="./icon.svg" />\n  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />\n',
)

# 2. Bump visible versions v1.12 -> v1.13 y 56 -> 60
html = rep(html, "Psiq Assist v1.12", "Psiq Assist v1.13", 2)
html = rep(html, '<span class="pill-pre">PSIQ · </span>v1.12', '<span class="pill-pre">PSIQ · </span>v1.13', 1)
html = rep(html, "4. Suite de 56 Pruebas Determinísticas", "4. Suite de 60 Pruebas Determinísticas", 1)
html = rep(html, "Ejecutar 56 pruebas determinísticas", "Ejecutar 60 pruebas determinísticas", 1)
html = rep(html, "// 14. SUITE DE 56 PRUEBAS DETERMINÍSTICAS OFFLINE", "// 14. SUITE DE 60 PRUEBAS DETERMINÍSTICAS OFFLINE", 1)

# 3. Boton del Escriba en Notas dentro de btn-duo (ancho completo debajo de Pulir/Armar)
html = rep(
    html,
    '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-ai"><svg class="ic"><use href="#i-spark"/></svg>Pulir con IA</button>\n          </div>\n',
    '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-ai"><svg class="ic"><use href="#i-spark"/></svg>Pulir con IA</button>\n'
    '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-scribe" style="grid-column:1/-1;"><svg class="ic"><use href="#i-spark"/></svg>Escriba clínico</button>\n          </div>\n',
)

# 4. Cargar ra-scribe-1.0.js despues de ra-core-1.2.js
html = rep(
    html,
    '  <script src="../../core/ra-core-1.2.js"></script>\n',
    '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>\n',
)

# 5. Bloque Escriba clinico (con candado de riesgo suicida obligatorio)
SCRIBE_BLOCK = '''    // =========================================================================
    // 14B. ESCRIBA CLINICO v1.0 CON CANDADO DE RIESGO SUICIDA (Fase E3)
    // =========================================================================
    let raScribeCtrl = null;
    const PSIQ_SCRIBE_ADAPTER = {
      specialty: "psiquiatria",
      label: "Psiquiatría",
      notas: [
        { id: "consulta", label: "Valoración psiquiátrica inicial" },
        { id: "urgencias", label: "Nota de urgencias psiquiátricas" },
        { id: "evolucion", label: "Nota de evolución / Examen mental" },
        { id: "alta", label: "Nota de egreso / Plan de seguridad" }
      ],
      campos: [
        { key: "em_porte", label: "EM 1. Porte y actitud" },
        { key: "em_conciencia", label: "EM 2. Conciencia y orientación" },
        { key: "em_atencion", label: "EM 3. Atención y memoria" },
        { key: "em_lenguaje", label: "EM 4. Lenguaje" },
        { key: "em_afecto", label: "EM 5. Afecto y ánimo" },
        { key: "em_pensamiento", label: "EM 6. Pensamiento (curso/contenido)" },
        { key: "em_senso", label: "EM 7. Sensopercepción" },
        { key: "em_juicio", label: "EM 8. Juicio e introspección" },
        { key: "em_riesgo", label: "EM 9. Riesgo suicida y heteroagresión" }
      ],
      faltantes: [
        "Riesgo suicida y heteroagresión explícito (ideación, plan, intención, letalidad, acceso a medios y factores protectores — NUNCA inferir ni escribir 'niega' si no fue dictado)",
        "Consumo de sustancias, abstinencia/intoxicación y apego psicofarmacológico previo",
        "Signos vitales basales, alergias e intervalo QTc/laboratorios si aplica psicofármaco de riesgo",
        "Red de apoyo familiar, plan de seguridad y signos de alarma"
      ],
      reglas: [
        "CANDADO DE RIESGO SUICIDA: NUNCA infieras, asumas ni escribas que el paciente 'niega ideación suicida', 'sin riesgo suicida' o 'sin heteroagresión' cuando el dictado no lo mencione explícitamente. Si no se refirió en el dictado, coloca [No referido — verificar] en EM 9 y agrégalo en faltantes/pendientes.",
        "NUNCA inventes dosis de psicofármacos, concentraciones séricas (litemia/valproato) ni mediciones de QTc; conserva estrictamente lo dictado."
      ]
    };
    const PSIQ_SV_LABELS = { ta: "TA", fc: "FC", fr: "FR", temp: "T", spo2: "SatO₂", glu: "Gluc" };
    function psiqSvRegex(svKey) {
      const lbl = PSIQ_SV_LABELS[svKey] || svKey;
      const escLbl = lbl.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&");
      return new RegExp("(?:^|[,;\\\\s])" + escLbl + "\\\\s+([^,;\\\\n]+)", "i");
    }
    function raScribeRead(id) {
      if (!id) return "";
      if (id.startsWith("sv:")) {
        const k = id.slice(3);
        const box = $("n04-sv");
        if (!box) return "";
        const m = String(box.value || "").match(psiqSvRegex(k));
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
        const box = $("n04-sv");
        if (!box) return;
        const cur = String(box.value || "").trim();
        const re = psiqSvRegex(k);
        const exists = re.test(cur);
        if (exists && modo === "agregar") return;
        const entry = (PSIQ_SV_LABELS[k] || k) + " " + val;
        if (exists && modo === "reemplazar") {
          box.value = cur.replace(re, (full) => {
            const lead = full.charAt(0);
            return (lead === "," || lead === ";" || lead === " ") ? (lead + entry) : entry;
          });
        } else if (!exists) {
          box.value = cur ? (cur + ", " + entry) : entry;
        }
        return;
      }
      const el = $(id);
      if (!el) return;
      const prev = String(el.value || "").trim();
      if (modo === "reemplazar" || !prev) {
        el.value = val;
      } else {
        el.value = prev + "\\n" + val;
      }
      if (id === "nota-raw") updateNoteStats();
    }
    function raScribeAddPend(lines) {
      if (!Array.isArray(lines) || !lines.length) return;
      const fichas = getFichas();
      const active = getActiveFicha();
      if (!active) {
        showToast("Crea o activa una ficha para guardar pendientes.");
        return;
      }
      const f = fichas.find((x) => x.id === active.id);
      if (!f) return;
      const existing = String(f.pend || "").split(/\\r?\\n/).map((x) => x.trim()).filter(Boolean);
      for (const raw of lines) {
        if (existing.length >= 30) break;
        const item = String(raw || "").trim();
        if (!item) continue;
        if (!existing.includes(item)) existing.push(item);
      }
      f.pend = existing.join("\\n");
      LS.set(STORAGE_KEYS.fichas, fichas);
      if ($("ficha-pend") && $("modal-ficha").classList.contains("open")) {
        $("ficha-pend").value = f.pend;
      }
      if ($("modal-entrega").classList.contains("open")) renderEntregaModal();
    }
    function raScribePurge() {
      if (raScribeCtrl && typeof raScribeCtrl.purge === "function") {
        try { raScribeCtrl.purge(); } catch (_) {}
      } else {
        try { sessionStorage.removeItem("ra_v1_psiq_scribe_pend"); } catch (_) {}
      }
    }
    function initRaScribe() {
      const btn = $("btn-nota-scribe");
      if (!btn || !window.RAScribe || typeof window.RAScribe.mount !== "function") return;
      try {
        raScribeCtrl = window.RAScribe.mount({
          appId: "psiq",
          adapter: PSIQ_SCRIBE_ADAPTER,
          button: btn,
          known: aiKnown,
          toast: showToast,
          fieldMap: {
            "nom.resumen_clinico": "n04-motivo",
            "nom.subjetivo": "nota-raw",
            "nom.objetivo": "em-porte",
            "nom.estudios_labs": "n04-app",
            "nom.analisis_diagnostico": "n04-dx",
            "nom.plan_manejo": "n04-plan",
            "nom.pronostico": "n04-pronostico",
            "sv.ta": "sv:ta",
            "sv.fc": "sv:fc",
            "sv.fr": "sv:fr",
            "sv.temp": "sv:temp",
            "sv.spo2": "sv:spo2",
            "sv.glu": "sv:glu",
            "esp.em_porte": "em-porte",
            "esp.em_conciencia": "em-conciencia",
            "esp.em_atencion": "em-atencion",
            "esp.em_lenguaje": "em-lenguaje",
            "esp.em_afecto": "em-afecto",
            "esp.em_pensamiento": "em-pensamiento",
            "esp.em_senso": "em-senso",
            "esp.em_juicio": "em-juicio",
            "esp.em_riesgo": "em-riesgo"
          },
          readField: raScribeRead,
          writeField: raScribeWrite,
          addPendientes: raScribeAddPend,
          send: (body) => callAiBridge(body)
        });
      } catch (_) {}
    }

'''

html = rep(
    html,
    "    // =========================================================================\n    // 15. INICIALIZACIÓN Y ENLACE DE EVENTOS\n    // =========================================================================",
    SCRIBE_BLOCK + "    // =========================================================================\n    // 15. INICIALIZACIÓN Y ENLACE DE EVENTOS\n    // =========================================================================",
)

# 6. Hooks de purga y montaje
html = rep(
    html,
    '          btn.addEventListener("click", () => {\n            LS.setRaw(STORAGE_KEYS.activeFicha, btn.dataset.fichaId);',
    '          btn.addEventListener("click", () => {\n            raScribePurge();\n            LS.setRaw(STORAGE_KEYS.activeFicha, btn.dataset.fichaId);',
)

html = rep(
    html,
    '        if (ok) {\n          LS.set(STORAGE_KEYS.history, []);',
    '        if (ok) {\n          raScribePurge();\n          LS.set(STORAGE_KEYS.history, []);',
)

html = rep(
    html,
    '      $("btn-ficha-new").addEventListener("click", () => {\n        LS.setRaw(STORAGE_KEYS.activeFicha, "");',
    '      $("btn-ficha-new").addEventListener("click", () => {\n        raScribePurge();\n        LS.setRaw(STORAGE_KEYS.activeFicha, "");',
)

html = rep(
    html,
    '        if (ok) {\n          const next = getFichas().filter((x) => x.id !== active.id);',
    '        if (ok) {\n          raScribePurge();\n          const next = getFichas().filter((x) => x.id !== active.id);',
)

html = rep(
    html,
    '        loadSettingsUI();\n        renderRolCalendar();\n        st.className = "alert ok";',
    '        raScribePurge();\n        loadSettingsUI();\n        renderRolCalendar();\n        st.className = "alert ok";',
)

html = rep(
    html,
    "      bindEvents();\n      loadSettingsUI();",
    "      bindEvents();\n      initRaScribe();\n      loadSettingsUI();",
)

# 7. 4 pruebas deterministicas (#57-#60, incluye candado riesgo suicida)
TESTS_BLOCK = '''        ["57. v1.13 Escriba clínico: RAScribe montado y botón visible en Notas Psiquiatría", () => {
          return !!window.RAScribe && !!raScribeCtrl && !!$("btn-nota-scribe") && PSIQ_SCRIBE_ADAPTER.specialty === "psiquiatria" && PSIQ_SCRIBE_ADAPTER.campos.length === 9;
        }],
        ["58. v1.13 Escriba writeField: vitales en #n04-sv no se pisan con agregar; nota y afecto se agregan sin borrar lo previo", () => {
          const prevSv = $("n04-sv").value, prevRaw = $("nota-raw").value, prevAf = $("em-afecto").value;
          try {
            $("n04-sv").value = "TA 125/80";
            raScribeWrite("sv:ta", "110/70", "agregar");
            raScribeWrite("sv:fc", "82", "agregar");
            const okSv = $("n04-sv").value.includes("TA 125/80") && $("n04-sv").value.includes("FC 82") && !$("n04-sv").value.includes("110/70");
            $("nota-raw").value = "Insomnio de conciliación.";
            raScribeWrite("nota-raw", "Niega alucinaciones.", "agregar");
            const okRaw = $("nota-raw").value.includes("Insomnio de conciliación.") && $("nota-raw").value.includes("Niega alucinaciones.");
            $("em-afecto").value = "Hipotímico";
            raScribeWrite("em-afecto", "Congruente", "agregar");
            const okAf = $("em-afecto").value.includes("Hipotímico") && $("em-afecto").value.includes("Congruente");
            return okSv && okRaw && okAf;
          } finally {
            $("n04-sv").value = prevSv;
            $("nota-raw").value = prevRaw;
            $("em-afecto").value = prevAf;
            updateNoteStats();
          }
        }],
        ["59. v1.13 Escriba pendientes y purga: addPendientes respeta tope 30 en ficha activa y purge limpia sessionStorage", () => {
          const prevFichas = LS.getRaw(STORAGE_KEYS.fichas, "");
          const prevAct = LS.getRaw(STORAGE_KEYS.activeFicha, "");
          const prevSess = (() => { try { return sessionStorage.getItem("ra_v1_psiq_scribe_pend"); } catch (_) { return null; } })();
          try {
            const tmp = { id: "px_psiq_test", ts: Date.now(), ini: "T.P.", edad: "30", sexo: "F", cama: "U-1", alergias: "", dx: "", pend: "" };
            LS.set(STORAGE_KEYS.fichas, [tmp]);
            LS.setRaw(STORAGE_KEYS.activeFicha, tmp.id);
            const batch = Array.from({ length: 40 }, (_, i) => "Pendiente psiq " + (i + 1));
            raScribeAddPend(batch);
            const saved = getActiveFicha();
            const lines = String((saved && saved.pend) || "").split(/\\r?\\n/).filter(Boolean);
            const okTope = lines.length === 30;
            sessionStorage.setItem("ra_v1_psiq_scribe_pend", JSON.stringify(["tmp"]));
            raScribePurge();
            const okPurge = sessionStorage.getItem("ra_v1_psiq_scribe_pend") === null;
            return okTope && okPurge;
          } finally {
            if (prevFichas) LS.setRaw(STORAGE_KEYS.fichas, prevFichas);
            else localStorage.removeItem(STORAGE_KEYS.fichas);
            LS.setRaw(STORAGE_KEYS.activeFicha, prevAct);
            try {
              if (prevSess === null) sessionStorage.removeItem("ra_v1_psiq_scribe_pend");
              else sessionStorage.setItem("ra_v1_psiq_scribe_pend", prevSess);
            } catch (_) {}
          }
        }],
        ["60. v1.13 Escriba candado clínico Psiquiatría: prohíbe inferir ausencia de riesgo suicida y marca [No referido — verificar] en faltantes/reglas", () => {
          const rTxt = PSIQ_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
          const fTxt = PSIQ_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
          return PSIQ_SCRIBE_ADAPTER.notas.length === 4 &&
            rTxt.includes("riesgo suicida") &&
            (rTxt.includes("nunca infieras") || rTxt.includes("no referid")) &&
            fTxt.includes("riesgo suicida") &&
            fTxt.includes("nunca inferir");
        }]'''

html = rep(
    html,
    '            (ancho || (parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) && (gold === "#d6a540" || gold === "#b7862c");\n        }]\n      ];',
    '            (ancho || (parseFloat(nav.borderTopLeftRadius) >= 24 && parseFloat(nav.bottom) >= 10)) && (gold === "#d6a540" || gold === "#b7862c");\n        }],\n' + TESTS_BLOCK + "\n      ];",
)

wr(HTML_PATH, eol(html_raw, html))

# 8. sw.js
sw_raw = rd(SW_PATH)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Psiq Assist v1.12", "Psiq Assist v1.13")
sw = rep(sw, 'const CACHE_NAME = "psiq-assist-v1.12";', 'const CACHE_NAME = "psiq-assist-v1.13";')
sw = rep(
    sw,
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js"];',
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];',
)
wr(SW_PATH, eol(sw_raw, sw))
print("OK Psiq v1.13 parcheada")
