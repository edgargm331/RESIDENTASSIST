"""Parche Geri Assist v1.14 -> v1.15: Escriba clinico (Fase E3)."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

HTML_PATH = Path(ROOT) / "apps" / "geri" / "index.html"
SW_PATH = Path(ROOT) / "apps" / "geri" / "sw.js"

html_raw = rd(HTML_PATH)
html = html_raw.replace("\r\n", "\n")

# 1. CSS en <head>
html = rep(
    html,
    '  <link rel="apple-touch-icon" href="./icon.svg" />\n',
    '  <link rel="apple-touch-icon" href="./icon.svg" />\n  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />\n',
)

# 2. Bump visible versions v1.14 -> v1.15 y 61 -> 65
html = rep(html, "Geri Assist v1.14", "Geri Assist v1.15", 2)
html = rep(html, '<span class="pill-pre">GERI · </span>v1.14', '<span class="pill-pre">GERI · </span>v1.15', 1)
html = rep(html, "(61 pruebas)", "(65 pruebas)", 1)
html = rep(html, "Ejecutar 61 pruebas determinísticas", "Ejecutar 65 pruebas determinísticas", 1)

# 3. Boton del Escriba en Notas junto a Pulir con IA
html = rep(
    html,
    '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-ai"><svg class="ic"><use href="#i-spark"/></svg> Pulir con IA</button>\n',
    '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-ai"><svg class="ic"><use href="#i-spark"/></svg> Pulir con IA</button>\n'
    '            <button type="button" class="btn btn-ghost-gold" id="btn-nota-scribe"><svg class="ic"><use href="#i-spark"/></svg> Escriba clínico</button>\n',
)

# 4. Cargar ra-scribe-1.0.js despues de ra-core-1.2.js
html = rep(
    html,
    '  <script src="../../core/ra-core-1.2.js"></script>\n',
    '  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>\n',
)

# 5. Mostrar p.pendientes en Entrega de guardia
html = rep(
    html,
    '          lines.push("   Dx / Pendientes: " + (p.dx || "[NO REFERIDO]"));\n',
    '          lines.push("   Dx / Pendientes: " + (p.dx || "[NO REFERIDO]"));\n'
    '          if (Array.isArray(p.pendientes) && p.pendientes.length) lines.push("   Pendientes Escriba: " + p.pendientes.join(" · "));\n',
)

# 6. Bloque Escriba clinico
SCRIBE_BLOCK = '''    // =========================================================================
    // 14B. ESCRIBA CLINICO v1.0 (Fase E3)
    // =========================================================================
    let raScribeCtrl = null;
    const GERI_SCRIBE_ADAPTER = {
      specialty: "geriatria",
      label: "Geriatría",
      notas: [
        { id: "vgi", label: "Valoración Geriátrica Integral (VGI)" },
        { id: "evolucion", label: "Nota de evolución geriátrica" },
        { id: "interconsulta", label: "Interconsulta geriátrica" },
        { id: "alta", label: "Nota de egreso / plan de cuidados" }
      ],
      campos: [
        { key: "vgi_clinica", label: "1. Esfera Clínica y Comorbilidades" },
        { key: "vgi_funcional", label: "2. Esfera Funcional (Barthel/Lawton/TUG)" },
        { key: "vgi_mental", label: "3. Esfera Mental/Cognitiva y Delirium" },
        { key: "vgi_social", label: "4. Esfera Social y Cuidador Primario" }
      ],
      faltantes: [
        "Funcionalidad basal vs actual (ABVD/AIVD, marcha y caídas recientes)",
        "Tamizaje cognitivo / delirium (Mini-Cog, Pfeiffer, 4AT) y estado afectivo",
        "Conciliación farmacológica (Beers / STOPP-START, carga anticolinérgica) y alergias",
        "Red de apoyo, cuidador primario y deseos anticipados / plan de cuidados"
      ],
      reglas: [
        "NUNCA inventes dosis, TFG ni puntajes de escalas VGI (Barthel, Lawton, CFS, 4AT); conserva solo lo dictado.",
        "Respeta candados geriátricos: si se menciona Parkinson o demencia por cuerpos de Lewy, no sugieras haloperidol ni antipsicóticos típicos."
      ]
    };
    const GERI_SV_FIELDS = new Set(["n-ta", "n-fc", "n-fr", "n-temp", "n-spo2", "n-glu"]);
    function raScribeRead(id) {
      const el = $(id);
      return el ? String(el.value || "") : "";
    }
    function raScribeWrite(id, texto, modo) {
      const el = $(id);
      if (!el) return;
      const val = String(texto || "").trim();
      if (!val) return;
      const prev = String(el.value || "").trim();
      if (GERI_SV_FIELDS.has(id)) {
        if (prev && modo === "agregar") return;
        el.value = val;
        return;
      }
      if (modo === "reemplazar" || !prev) {
        el.value = val;
      } else {
        el.value = prev + "\\n" + val;
      }
      if (id === "nota-input") updateNotaInputMeta();
    }
    function raScribeAddPend(lines) {
      if (!Array.isArray(lines) || !lines.length) return;
      const p = getActivePx();
      if (!p) {
        showToast("Crea o activa una ficha para guardar pendientes.");
        return;
      }
      if (!Array.isArray(p.pendientes)) p.pendientes = [];
      for (const raw of lines) {
        if (p.pendientes.length >= 30) break;
        const item = String(raw || "").trim();
        if (!item) continue;
        if (!p.pendientes.includes(item)) p.pendientes.push(item);
      }
      lsSet(KEYS.PX_LIST, state.pxList);
      if (!$("modal-entrega").classList.contains("hidden")) renderEntregaGuardia();
    }
    function raScribePurge() {
      if (raScribeCtrl && typeof raScribeCtrl.purge === "function") {
        try { raScribeCtrl.purge(); } catch (_) {}
      } else {
        try { sessionStorage.removeItem("ra_v1_geri_scribe_pend"); } catch (_) {}
      }
    }
    function initRaScribe() {
      const btn = $("btn-nota-scribe");
      if (!btn || !window.RAScribe || typeof window.RAScribe.mount !== "function") return;
      try {
        raScribeCtrl = window.RAScribe.mount({
          appId: "geri",
          adapter: GERI_SCRIBE_ADAPTER,
          button: btn,
          known: aiKnown,
          toast: showToast,
          fieldMap: {
            "nom.resumen_clinico": "nota-input",
            "nom.subjetivo": "nota-input",
            "nom.objetivo": "n-ef",
            "nom.estudios_labs": "vgi-esf-clinica",
            "nom.analisis_diagnostico": "n-dx",
            "nom.plan_manejo": "n-plan",
            "nom.pronostico": "n-plan",
            "sv.ta": "n-ta",
            "sv.fc": "n-fc",
            "sv.fr": "n-fr",
            "sv.temp": "n-temp",
            "sv.spo2": "n-spo2",
            "sv.glu": "n-glu",
            "esp.vgi_clinica": "vgi-esf-clinica",
            "esp.vgi_funcional": "vgi-esf-funcional",
            "esp.vgi_mental": "vgi-esf-mental",
            "esp.vgi_social": "vgi-esf-social"
          },
          readField: raScribeRead,
          writeField: raScribeWrite,
          addPendientes: raScribeAddPend,
          send: (body) => callWorkerAI(body)
        });
      } catch (_) {}
    }

'''

html = rep(
    html,
    "    // =========================================================================\n    // 15. AJUSTES, EVENTOS E INICIALIZACIÓN\n    // =========================================================================",
    SCRIBE_BLOCK + "    // =========================================================================\n    // 15. AJUSTES, EVENTOS E INICIALIZACIÓN\n    // =========================================================================",
)

# 7. Hooks de purga y montaje
html = rep(
    html,
    '      $("btn-fin-guardia").addEventListener("click", () => {\n'
    '        askConfirm("Fin de guardia (Purga LFPDPPP)", "Se eliminarán todas las fichas de pacientes y el historial local de las últimas 24 horas. Tu perfil médico y tu rol se conservan.", () => {\n'
    '          state.pxList = [];',
    '      $("btn-fin-guardia").addEventListener("click", () => {\n'
    '        askConfirm("Fin de guardia (Purga LFPDPPP)", "Se eliminarán todas las fichas de pacientes y el historial local de las últimas 24 horas. Tu perfil médico y tu rol se conservan.", () => {\n'
    '          raScribePurge();\n'
    '          state.pxList = [];',
)

html = rep(
    html,
    '      $("px-list").addEventListener("click", (e) => {\n'
    '        const row = e.target.closest("[data-px-sel]");\n'
    '        if (!row) return;\n'
    '        state.pxActiveId = row.dataset.pxSel;',
    '      $("px-list").addEventListener("click", (e) => {\n'
    '        const row = e.target.closest("[data-px-sel]");\n'
    '        if (!row) return;\n'
    '        raScribePurge();\n'
    '        state.pxActiveId = row.dataset.pxSel;',
)

html = rep(
    html,
    '      $("btn-px-new").addEventListener("click", () => {\n        state.pxActiveId = null;',
    '      $("btn-px-new").addEventListener("click", () => {\n        raScribePurge();\n        state.pxActiveId = null;',
)

html = rep(
    html,
    '        askConfirm("Eliminar ficha", "¿Deseas eliminar la ficha del paciente activo?", () => {\n          state.pxList = state.pxList.filter((p) => p.id !== state.pxActiveId);',
    '        askConfirm("Eliminar ficha", "¿Deseas eliminar la ficha del paciente activo?", () => {\n          raScribePurge();\n          state.pxList = state.pxList.filter((p) => p.id !== state.pxActiveId);',
)

html = rep(
    html,
    '        loadSettingsForm();\n        loadRol();\n        renderRx();\n        showToast("Respaldo descifrado e importado correctamente.");',
    '        raScribePurge();\n        loadSettingsForm();\n        loadRol();\n        renderRx();\n        showToast("Respaldo descifrado e importado correctamente.");',
)

html = rep(
    html,
    "      bindEvents();\n\n      // Cálculos iniciales determinísticos",
    "      bindEvents();\n      initRaScribe();\n\n      // Cálculos iniciales determinísticos",
)

# 8. 4 pruebas deterministicas (#62-#65)
TESTS_BLOCK = '''        ["62. v1.15 Escriba clínico: RAScribe montado, botón visible en Notas y adaptador de Geriatría con 4 esferas VGI", () => {
          return !!window.RAScribe && !!raScribeCtrl && !!$("btn-nota-scribe") && GERI_SCRIBE_ADAPTER.specialty === "geriatria" && GERI_SCRIBE_ADAPTER.campos.length === 4;
        }],
        ["63. v1.15 Escriba writeField: vitales existentes en #n-ta no se pisan con agregar; nota y esfera funcional se agregan sin borrar lo previo", () => {
          const prevTa = $("n-ta").value, prevFc = $("n-fc").value, prevNota = $("nota-input").value, prevFunc = $("vgi-esf-funcional").value;
          try {
            $("n-ta").value = "135/80";
            $("n-fc").value = "";
            raScribeWrite("n-ta", "110/70", "agregar");
            raScribeWrite("n-fc", "78", "agregar");
            const okSv = $("n-ta").value === "135/80" && $("n-fc").value === "78";
            $("nota-input").value = "Motivo previo.";
            raScribeWrite("nota-input", "Evolución geriátrica estable.", "agregar");
            const okNota = $("nota-input").value.includes("Motivo previo.") && $("nota-input").value.includes("Evolución geriátrica estable.");
            $("vgi-esf-funcional").value = "Barthel 85";
            raScribeWrite("vgi-esf-funcional", "Usa bastón", "agregar");
            const okFunc = $("vgi-esf-funcional").value.includes("Barthel 85") && $("vgi-esf-funcional").value.includes("Usa bastón");
            return okSv && okNota && okFunc;
          } finally {
            $("n-ta").value = prevTa;
            $("n-fc").value = prevFc;
            $("nota-input").value = prevNota;
            $("vgi-esf-funcional").value = prevFunc;
            updateNotaInputMeta();
          }
        }],
        ["64. v1.15 Escriba pendientes y purga: addPendientes respeta tope 30 en la ficha activa y purge limpia sessionStorage", () => {
          const prevList = JSON.parse(JSON.stringify(state.pxList));
          const prevId = state.pxActiveId;
          const prevSess = (() => { try { return sessionStorage.getItem("ra_v1_geri_scribe_pend"); } catch (_) { return null; } })();
          try {
            if (!getActivePx()) {
              const tmp = { id: "px_test_scribe", ts: Date.now(), ini: "T.S.", cama: "1", edad: 80, sexo: "F", peso: 60, tfg: 55, cuidador: "", cfs: 4, alergias: "", dx: "", parkinson: false, pendientes: [] };
              state.pxList.push(tmp);
              state.pxActiveId = tmp.id;
            }
            const px = getActivePx();
            px.pendientes = [];
            const batch = Array.from({ length: 40 }, (_, i) => "Pendiente geri test " + (i + 1));
            raScribeAddPend(batch);
            const okTope = Array.isArray(px.pendientes) && px.pendientes.length === 30;
            sessionStorage.setItem("ra_v1_geri_scribe_pend", JSON.stringify(["x"]));
            raScribePurge();
            const okPurge = sessionStorage.getItem("ra_v1_geri_scribe_pend") === null;
            return okTope && okPurge;
          } finally {
            state.pxList = prevList;
            state.pxActiveId = prevId;
            lsSet(KEYS.PX_LIST, state.pxList);
            if (prevId) localStorage.setItem(KEYS.PX_ACTIVE, prevId);
            else localStorage.removeItem(KEYS.PX_ACTIVE);
            try {
              if (prevSess === null) sessionStorage.removeItem("ra_v1_geri_scribe_pend");
              else sessionStorage.setItem("ra_v1_geri_scribe_pend", prevSess);
            } catch (_) {}
          }
        }],
        ["65. v1.15 Escriba adaptador Geriatría: reglas anti-invención y candado Parkinson/haloperidol presentes", () => {
          const rTxt = GERI_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
          const fTxt = GERI_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
          return GERI_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("parkinson") && rTxt.includes("haloperidol") && fTxt.includes("beers");
        }]'''

html = rep(
    html,
    '            /EPUAP\\/NPIAP\\/PPPIA, guía internacional 4\\.ª ed\\. \\(2025\\)/.test(PROTOCOLS.upp.text) && !/NPIAP \\(año/.test(PROTOCOLS.upp.text);\n        }]\n      ];',
    '            /EPUAP\\/NPIAP\\/PPPIA, guía internacional 4\\.ª ed\\. \\(2025\\)/.test(PROTOCOLS.upp.text) && !/NPIAP \\(año/.test(PROTOCOLS.upp.text);\n        }],\n' + TESTS_BLOCK + "\n      ];",
)

wr(HTML_PATH, eol(html_raw, html))

# 9. sw.js
sw_raw = rd(SW_PATH)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, "Geri Assist v1.14", "Geri Assist v1.15")
sw = rep(sw, 'const CACHE_NAME = "geri-assist-v1.14";', 'const CACHE_NAME = "geri-assist-v1.15";')
sw = rep(
    sw,
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js"];',
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];',
)
wr(SW_PATH, eol(sw_raw, sw))
print("OK Geri v1.15 parcheada")
