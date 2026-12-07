"""Parche TyO Assist v70 -> v71: Escriba clinico (Fase E3, contrato puente v31)."""
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

HTML_PATH = Path(ROOT) / "apps" / "tyo" / "index.html"
SW_PATH = Path(ROOT) / "apps" / "tyo" / "sw.js"

html_raw = rd(HTML_PATH)
html = html_raw.replace("\r\n", "\n")

# 1. CSS en <head>
html = rep(
    html,
    '  <link rel="apple-touch-icon" sizes="180x180" href="./icon-180.png" />\n',
    '  <link rel="apple-touch-icon" sizes="180x180" href="./icon-180.png" />\n  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css" />\n',
)

# 2. Bump versiones v70 -> v71 y 88 -> 92 pruebas
html = rep(html, '       TyO Assist v70 · Tema "Base44"', '       TyO Assist v71 · Tema "Base44"', 1)
html = rep(html, '<span id="foot-version">v70 Intuitiva</span>', '<span id="foot-version">v71 Intuitiva</span>', 1)
html = rep(html, '<h3 id="cfg-title">Ajustes <span class="ver-chip">v70</span></h3>', '<h3 id="cfg-title">Ajustes <span class="ver-chip">v71</span></h3>', 1)
html = rep(html, "<h4>Autodiagnóstico determinístico (88 pruebas)</h4>", "<h4>Autodiagnóstico determinístico (92 pruebas)</h4>", 1)
html = rep(html, ">Ejecutar pruebas (88)</button>", ">Ejecutar pruebas (92)</button>", 1)
html = rep(html, "       TyO Assist — CONFIGURACIÓN CENTRAL (v70 · Interfaz Base44)", "       TyO Assist — CONFIGURACIÓN CENTRAL (v71 · Interfaz Base44)", 1)
html = rep(html, '      version: "70",\n      versionLabel: "v70 Intuitiva",', '      version: "71",\n      versionLabel: "v71 Intuitiva",', 1)

# 3. Boton del Escriba en Notas junto a Pulir con IA (fila completa)
html = rep(
    html,
    '            <button type="button" class="btn btn-ghost-gold btn-xl" id="btn-format-ai" data-mod="ia-pulir"><svg class="ic"><use href="#i-sparkles"/></svg>Pulir con IA</button>\n          </div>\n',
    '            <button type="button" class="btn btn-ghost-gold btn-xl" id="btn-format-ai" data-mod="ia-pulir"><svg class="ic"><use href="#i-sparkles"/></svg>Pulir con IA</button>\n'
    '            <span id="nota-scribe-host" class="no-print" style="grid-column:1/-1;display:grid;"></span>\n          </div>\n',
)

# 4. Cargar ra-core-1.2.js y ra-scribe-1.0.js antes del script principal
html = rep(
    html,
    '  <div class="toast" id="toast" role="status" aria-live="polite"></div>\n  <script>\n',
    '  <div class="toast" id="toast" role="status" aria-live="polite"></div>\n'
    '  <script src="../../core/ra-core-1.2.js"></script>\n'
    '  <script src="../../core/ra-scribe-1.0.js"></script>\n'
    '  <script>\n',
)

# 5. Bloque Escriba clinico (contrato v31: callGemini([{ text: body.prompt }], { systemInstruction: body.systemInstruction }))
SCRIBE_BLOCK = '''      /* =======================================================
         ESCRIBA CLÍNICO v1.0 (Fase E3 · Contrato puente TyO v31)
      ======================================================= */
      let raScribeCtrl = null;
      const TYO_SCRIBE_ADAPTER = {
        specialty: "tyo",
        label: "Traumatología y Ortopedia",
        notas: [
          { id: "Ingreso", label: "Nota de Ingreso TyO (8.1 / 7.1)" },
          { id: "Evolución", label: "Nota de Evolución (8.3)" },
          { id: "Preoperatoria", label: "Preoperatoria / Postquirúrgica" },
          { id: "Alta", label: "Nota de Egreso / Alta TyO (8.9)" }
        ],
        campos: [
          { key: "neurovascular", label: "Exploración neurovascular distal" },
          { key: "clasificacion", label: "Clasificación AO / Gustilo / Garden / Neer" },
          { key: "inmovilizacion", label: "Inmovilización / Plan quirúrgico" }
        ],
        faltantes: [
          "Mecanismo de lesión, lateralidad exacta (derecho/izquierdo) y tiempo de evolución",
          "Exploración neurovascular distal completa (pulsos, llenado capilar, sensibilidad y motor distal)",
          "Clasificación anatómica de la fractura/lesión y hallazgos radiográficos clave",
          "Esquema de tromboprofilaxis, antibiótico si expuesta, analgesia e indicaciones de alarma"
        ],
        reglas: [
          "NUNCA inventes dosis de analgésicos/antibióticos/tromboprofilaxis, grados de clasificaciones (AO, Gustilo, Garden, Neer, Salter-Harris) ni integridad neurovascular no referida.",
          "Si el estado neurovascular distal, la lateralidad o los pulsos no se mencionaron en el dictado, marca [No referido — verificar] y repórtalo en faltantes."
        ]
      };
      const TYO_SV_FIELDS = new Set(["nv-ta", "nv-fc", "nv-fr", "nv-temp", "nv-spo2", "nv-eva"]);
      function raScribeKnown() {
        const nombres = [], apellidos = [], folios = [], fnacs = [];
        try {
          listFichas().forEach((it) => {
            const d = (it && it.data) || {};
            if (d.nombre) {
              nombres.push(String(d.nombre).trim());
              String(d.nombre).trim().split(/\\s+/).filter((w) => w.length >= 3).forEach((w) => apellidos.push(w));
            }
            if (d.folio) folios.push(String(d.folio).trim());
            if (d.fnac) fnacs.push(String(d.fnac).trim());
          });
        } catch (_) {}
        const locFolio = ($("nota-folio") && $("nota-folio").value || "").trim();
        if (locFolio) folios.push(locFolio);
        return { nombre: nombres, apellidos, folio: folios, fnac: fnacs, telefono: [], curp: [], extra: [] };
      }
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
        if (TYO_SV_FIELDS.has(id)) {
          if (prev && modo === "agregar") return;
          el.value = id === "nv-ta" ? val : (val.match(/-?\\d+(?:\\.\\d+)?/) ? val.match(/-?\\d+(?:\\.\\d+)?/)[0] : val);
          return;
        }
        if (modo === "reemplazar" || !prev) {
          el.value = val;
        } else if (!prev.includes(val)) {
          el.value = prev + "\\n" + val;
        }
        if (id === "nota-input") {
          try { updateNotaInputMeta(); } catch (_) {}
        }
      }
      function raScribeAddPend(lines) {
        if (!Array.isArray(lines) || !lines.length) return;
        const f = loadFicha();
        if (!f) {
          showToast("Crea o activa una ficha de paciente para guardar pendientes.");
          return;
        }
        const st = entLoad();
        const cur = st.byId && st.byId[f.id] && st.byId[f.id].pend ? st.byId[f.id].pend : "";
        const existing = String(cur).split(/\\r?\\n/).map((x) => x.trim()).filter(Boolean);
        for (const raw of lines) {
          if (existing.length >= 30) break;
          const item = String(raw || "").trim();
          if (!item) continue;
          if (!existing.includes(item)) existing.push(item);
        }
        entSetPend(f.id, existing.join("\\n"));
      }
      function raScribePurge() {
        if (raScribeCtrl && typeof raScribeCtrl.purge === "function") {
          try { raScribeCtrl.purge(); } catch (_) {}
        } else {
          try { sessionStorage.removeItem("ra_v1_tyo_scribe_pend"); } catch (_) {}
        }
      }
      function initRaScribeV71() {
        document.addEventListener("tyo-patient-change", raScribePurge);
        const btn = $("nota-scribe-host");
        if (!btn || !window.RAScribe || typeof window.RAScribe.mount !== "function") return;
        try {
          raScribeCtrl = window.RAScribe.mount({
            appId: "tyo",
            adapter: TYO_SCRIBE_ADAPTER,
            button: btn,
            known: raScribeKnown,
            toast: showToast,
            fieldMap: {
              "nom.resumen_clinico": "nota-input",
              "nom.subjetivo": "nota-input",
              "nom.objetivo": "nota-input",
              "nom.estudios_labs": "nota-input",
              "nom.analisis_diagnostico": "nota-input",
              "nom.plan_manejo": "nota-input",
              "nom.pronostico": "nota-input",
              "sv.ta": "nv-ta",
              "sv.fc": "nv-fc",
              "sv.fr": "nv-fr",
              "sv.temp": "nv-temp",
              "sv.spo2": "nv-spo2",
              "esp.neurovascular": "nota-input",
              "esp.clasificacion": "nota-input",
              "esp.inmovilizacion": "nota-input"
            },
            readField: raScribeRead,
            writeField: raScribeWrite,
            addPendientes: raScribeAddPend,
            send: (body) => callGemini([{ text: body.prompt }], { systemInstruction: body.systemInstruction })
          });
        } catch (_) {}
      }

'''

html = rep(
    html,
    "      /* =======================================================\n         INICIALIZACIÓN",
    SCRIBE_BLOCK + "      /* =======================================================\n         INICIALIZACIÓN",
)

# 6. Hooks adicionales de purga + initRaScribeV71 en runInit
html = rep(
    html,
    '      function clearFicha() {\n        const store = loadFichaStore();',
    '      function clearFicha() {\n        raScribePurge();\n        const store = loadFichaStore();',
)

html = rep(
    html,
    '      function clearAllFichas() {\n        localStorage.removeItem(FICHA_STORE_KEY);',
    '      function clearAllFichas() {\n        raScribePurge();\n        localStorage.removeItem(FICHA_STORE_KEY);',
)

html = rep(
    html,
    '        try {\n          bkWriteAll(modo === "reemplazar" ? keys : bkMergeKeys(cur, keys));',
    '        raScribePurge();\n        try {\n          bkWriteAll(modo === "reemplazar" ? keys : bkMergeKeys(cur, keys));',
)

html = rep(
    html,
    '        ["Pulido v37", initPulidoV37],\n        ["Clasificación de fracturas v68", initClasifV68],\n        ["Módulos v26", initModulesV26] /* siempre al final */',
    '        ["Pulido v37", initPulidoV37],\n        ["Clasificación de fracturas v68", initClasifV68],\n        ["Escriba clínico v71", initRaScribeV71],\n        ["Módulos v26", initModulesV26] /* siempre al final */',
)

# 7. 4 pruebas deterministicas (#89-#92)
TESTS_BLOCK = '''        // 89-92. v71: Escriba clinico (Fase E3)
        addTest("89. v71 Escriba clínico: RAScribe montado y botón visible en Notas TyO", !!(window.RAScribe && raScribeCtrl && document.querySelector("#nota-scribe-host .ras-launch") && TYO_SCRIBE_ADAPTER.specialty === "tyo"), "Botón y controlador listos");

        let ok90 = false, det90 = "";
        const prevTa90 = $("nv-ta").value, prevFc90 = $("nv-fc").value, prevNota90 = $("nota-input").value;
        try {
          $("nv-ta").value = "128/78";
          $("nv-fc").value = "";
          raScribeWrite("nv-ta", "100/60", "agregar");
          raScribeWrite("nv-fc", "86", "agregar");
          $("nota-input").value = "Mecanismo de caída de su altura.";
          raScribeWrite("nota-input", "Neurovascular distal íntegro.", "agregar");
          ok90 = $("nv-ta").value === "128/78" && $("nv-fc").value === "86" && $("nota-input").value.includes("Mecanismo de caída de su altura.") && $("nota-input").value.includes("Neurovascular distal íntegro.");
          det90 = "TA=" + $("nv-ta").value + " FC=" + $("nv-fc").value;
        } catch (e) { det90 = "Error: " + e.message; }
        finally {
          $("nv-ta").value = prevTa90;
          $("nv-fc").value = prevFc90;
          $("nota-input").value = prevNota90;
          try { updateNotaInputMeta(); } catch (_) {}
        }
        addTest("90. v71 Escriba writeField: vitales existentes en #nv-ta no se pisan con agregar; nota se agrega sin borrar", ok90, det90);

        let ok91 = false, det91 = "";
        const prevStore91 = localStorage.getItem(FICHA_STORE_KEY);
        const prevEnt91 = localStorage.getItem(entDefs().key);
        const prevSess91 = (() => { try { return sessionStorage.getItem("ra_v1_tyo_scribe_pend"); } catch (_) { return null; } })();
        try {
          const tmpStore91 = { v: 2, activeId: "px_tyo_test", items: [{ id: "px_tyo_test", savedAt: Date.now(), ttlHours: 24, data: normalizeFicha({ nombre: "Paciente Prueba", edad: 45, sexo: "M", dx: "Fx radio" }) }] };
          saveFichaStore(tmpStore91);
          localStorage.removeItem(entDefs().key);
          const batch91 = Array.from({ length: 40 }, (_, i) => "P" + (i + 1));
          raScribeAddPend(batch91);
          const st91 = entLoad();
          const savedLines91 = String((st91.byId.px_tyo_test && st91.byId.px_tyo_test.pend) || "").split(/\\r?\\n/).filter(Boolean);
          sessionStorage.setItem("ra_v1_tyo_scribe_pend", JSON.stringify(["tmp"]));
          raScribePurge();
          const okPurge91 = sessionStorage.getItem("ra_v1_tyo_scribe_pend") === null;
          ok91 = savedLines91.length === 30 && okPurge91;
          det91 = "lines=" + savedLines91.length + " purge=" + okPurge91;
        } catch (e) { det91 = "Error: " + e.message; }
        finally {
          if (prevStore91 === null) localStorage.removeItem(FICHA_STORE_KEY);
          else localStorage.setItem(FICHA_STORE_KEY, prevStore91);
          if (prevEnt91 === null) localStorage.removeItem(entDefs().key);
          else localStorage.setItem(entDefs().key, prevEnt91);
          try {
            if (prevSess91 === null) sessionStorage.removeItem("ra_v1_tyo_scribe_pend");
            else sessionStorage.setItem("ra_v1_tyo_scribe_pend", prevSess91);
          } catch (_) {}
        }
        addTest("91. v71 Escriba pendientes y purga: tope 30 en tyo_entrega_v49 y purge limpia sessionStorage", ok91, det91);

        addTest("92. v71 Escriba adaptador TyO: 4 notas y reglas anti-invención neurovascular/clasificaciones", (() => {
          const rTxt = TYO_SCRIBE_ADAPTER.reglas.join(" ").toLowerCase();
          const fTxt = TYO_SCRIBE_ADAPTER.faltantes.join(" ").toLowerCase();
          return TYO_SCRIBE_ADAPTER.notas.length === 4 && rTxt.includes("neurovascular") && fTxt.includes("lateralidad");
        })(), "Adaptador TyO verificado");

'''

html = rep(
    html,
    '        addTest("88. v70: botón grande de Inicio abre la Clasificación de fracturas", ok88, det88);\n\n        const passed = tests.filter((t) => t.ok).length;',
    '        addTest("88. v70: botón grande de Inicio abre la Clasificación de fracturas", ok88, det88);\n\n' + TESTS_BLOCK + '        const passed = tests.filter((t) => t.ok).length;',
)

wr(HTML_PATH, eol(html_raw, html))

# 8. sw.js: bump tyo-assist-v70 -> tyo-assist-v71 y agregar core assets
sw_raw = rd(SW_PATH)
sw = sw_raw.replace("\r\n", "\n")
sw = rep(sw, 'const CACHE_NAME = "tyo-assist-v70";', 'const CACHE_NAME = "tyo-assist-v71";')
sw = rep(
    sw,
    'const CORE_ASSETS = ["./"];',
    'const CORE_ASSETS = ["./", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];',
)
sw = rep(
    sw,
    '        if (!isCacheable(asset, resp, true)) throw new Error("La página principal no es la app: se conserva la versión guardada.");',
    '        const isHtml = asset === "./" || asset.endsWith("/") || asset.endsWith(".html");\n        if (!isCacheable(asset, resp, isHtml)) throw new Error("Recurso crítico inválido: " + asset);',
)
wr(SW_PATH, eol(sw_raw, sw))
print("OK TyO v71 parcheada")
