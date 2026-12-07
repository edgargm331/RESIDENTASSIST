# Radio Assist v1.8 · Escriba clínico en Informe radiológico (fase E3). Autorización: DECISIONES-MEDICO.md
# filas 77-79 y /goal docs/PROPUESTA-ESCRIBA.md (7 dic 2026). Sin cambios clínicos. 57 -> 61 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "radio", "index.html"); W = os.path.join(ROOT, "apps", "radio", "sw.js")
s = rd(H)
def E(t): return eol(s, t)

# ---- versión y contador ----
s = bump(s, [
  ('Radio Assist v1.7 · Tema "Base44"', 'Radio Assist v1.8 · Tema "Base44"'),
  ('<span class="pill-pre">RAD · </span>v1.7</span>', '<span class="pill-pre">RAD · </span>v1.8</span>'),
  ('<strong>Radio Assist v1.7</strong>', '<strong>Radio Assist v1.8</strong>'),
  ('Ajustes · Radio Assist v1.7', 'Ajustes · Radio Assist v1.8'),
  ('version: "1.7", prefix: "ra_v1_"', 'version: "1.8", prefix: "ra_v1_"'),
  ('Autodiagnóstico determinístico (57 pruebas)', 'Autodiagnóstico determinístico (61 pruebas)'),
  ('Ejecutar pruebas (57)', 'Ejecutar pruebas (61)'),
  ('// 57 Pruebas Determinísticas Reales', '// 61 Pruebas Determinísticas Reales'),
  ('<h2>Lectura sistemática (3)</h2>', '<h2>Lectura e informe (4)</h2>'),
])

# ---- núcleo del Escriba (CSS y JS), junto a RACore ----
s = rep(s, '  <script src="../../core/ra-core-1.2.js"></script>',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>')

# ---- tile + panel de Informe / Escriba en #tab-lect ----
s = rep(s, E('''          <button type="button" class="tile" data-calc="vision">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-camera"/></svg></span><span class="tile-val" id="tile-vision-val">--</span></div>
            <span class="tile-title">Vision IA</span><span class="tile-sub">Lectura orientativa</span>
          </button>
        </div>'''), E('''          <button type="button" class="tile" data-calc="vision">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-camera"/></svg></span><span class="tile-val" id="tile-vision-val">--</span></div>
            <span class="tile-title">Vision IA</span><span class="tile-sub">Lectura orientativa</span>
          </button>
          <button type="button" class="tile" data-calc="informe">
            <div class="tile-top"><span class="tile-ico"><svg class="ic"><use href="#i-book"/></svg></span><span class="tile-val" id="tile-informe-val">NOM</span></div>
            <span class="tile-title">Informe / Escriba</span><span class="tile-sub">Dictado estructurado</span>
          </button>
        </div>'''))

INFORME_PANEL = r'''        <div id="calc-informe" class="calc-panel">
          <div class="card">
            <div class="card-head">
              <h3><svg class="ic gold"><use href="#i-book"/></svg>Informe radiológico</h3>
              <span style="display:flex;gap:6px;align-items:center"><span id="nota-scribe-host" class="no-print" style="display:contents"></span><button type="button" class="btn btn-secondary btn-sm no-print" id="btn-radio-inf-clear">Limpiar</button></span>
            </div>
            <p class="cfg-help">Estructura el reporte con el Escriba sin enviar datos personales a la IA o edita el borrador localmente.</p>
            <textarea id="radio-informe-input" rows="8" placeholder="Técnica, indicación, hallazgos por estructura, mediciones, categoría RADS e impresión diagnóstica..."></textarea>
            <div class="btn-duo" style="margin-top:10px">
              <button type="button" class="btn btn-primary btn-lg" id="btn-radio-inf-copy"><svg class="ic"><use href="#i-clip"/></svg>Copiar informe</button>
              <button type="button" class="btn btn-secondary btn-lg" id="btn-radio-inf-save"><svg class="ic"><use href="#i-save"/></svg>Guardar en historial</button>
            </div>
            <div class="ref-text"><strong>Marco NOM-004:</strong> Apoyo documental; no sustituye la interpretación del radiólogo.</div>
          </div>
        </div>
      </div>
    </section>'''

s = rep(s, E('      </div>\n    </section>\n\n    <section id="tab-more"'), E(INFORME_PANEL + '\n\n    <section id="tab-more"'))

# ---- purge al cambiar de ficha, borrar fichas, fin de guardia y restaurar respaldo ----
s = rep(s, E('''        const idx = fichas.findIndex((x) => x.id === obj.id);
        if (idx >= 0) fichas[idx] = obj; else fichas.unshift(obj);
        activeFichaId = obj.id;'''), E('''        const idx = fichas.findIndex((x) => x.id === obj.id);
        if (idx >= 0 && Array.isArray(fichas[idx].pendientes)) obj.pendientes = fichas[idx].pendientes; /* v1.8 */
        if (idx >= 0) fichas[idx] = obj; else fichas.unshift(obj);
        if (activeFichaId !== obj.id) raScribePurge();
        activeFichaId = obj.id;'''))
s = rep(s, '        activeFichaId = b.dataset.fid; saveFichas(); renderFichaModal(); syncFichaToApp(getActiveFicha());',
        '        if (activeFichaId !== b.dataset.fid) raScribePurge();\n        activeFichaId = b.dataset.fid; saveFichas(); renderFichaModal(); syncFichaToApp(getActiveFicha());')
s = rep(s, '$("btn-ficha-nuevo").addEventListener("click", () => { activeFichaId = null;',
        '$("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); activeFichaId = null;')
s = rep(s, '        fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");',
        '        raScribePurge(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");')
s = rep(s, '        historyItems = []; fichas = []; activeFichaId = null;',
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;')
s = rep(s, '          loadFichas(); loadHistory(); loadRol(); loadModules();',
        '          raScribePurge(); loadFichas(); loadHistory(); loadRol(); loadModules();')

# ---- bloque del Escriba: antes de historyItems ----
BLOQUE = r'''      /* =======================================================
         v1.8 · ESCRIBA CLÍNICO EN RADIO ASSIST (fase E3) · core/ra-scribe-1.0
         Sin audio. Limpia PII con RACore.pii.prepareForAi; agrega secciones al borrador #radio-informe-input sin pisar.
      ======================================================= */
      let raScribe = null;
      function raScribePurge() { try { if (raScribe) raScribe.purge(); } catch (_) {} }
      function raScribeRead(id) {
        if (String(id).indexOf("radio-informe-input#") === 0) return "";
        const e = $(id); return e ? String(e.value || "") : "";
      }
      function raScribeWrite(id, texto, modo) {
        const t = String(texto == null ? "" : texto).trim();
        if (!t) return;
        const m = /^radio-informe-input#(.+)$/.exec(String(id));
        const box = $(m ? "radio-informe-input" : id);
        if (!box) { showToast("No se encontró el campo."); return; }
        if (m) {
          const prev = box.value.replace(/\s+$/, "");
          box.value = (prev ? prev + "\n\n" : "") + m[1] + ": " + t;
          box.dispatchEvent(new Event("input", { bubbles: true }));
          return;
        }
        const prev = String(box.value || "").trim();
        if (modo !== "reemplazar" && prev) { showToast("Ya tiene valor; usa «Reemplazar» para cambiarlo."); return; }
        box.value = t;
        box.dispatchEvent(new Event("input", { bubbles: true }));
      }
      function raScribeAddPend(lineas) {
        const nuevas = (Array.isArray(lineas) ? lineas : []).map((x) => String(x == null ? "" : x).trim()).filter(Boolean);
        if (!nuevas.length) return;
        const f = getActiveFicha();
        if (f) {
          const cur = Array.isArray(f.pendientes) ? f.pendientes.slice() : [];
          nuevas.forEach((t) => { if (cur.indexOf(t) === -1) cur.push(t); });
          f.pendientes = cur.slice(-30);
          saveFichas();
        }
        const box = $("radio-informe-input");
        if (box) {
          const prev = box.value.replace(/\s+$/, "");
          box.value = (prev ? prev + "\n\n" : "") + "Seguimiento / pendientes:\n- " + nuevas.slice(0, 30).join("\n- ");
          box.dispatchEvent(new Event("input", { bubbles: true }));
        }
        showToast("Pendientes agregados al informe / ficha.");
      }
      function raScribeSend(body) {
        const call = callAiBridge({ task: body.task, prompt: body.prompt, systemInstruction: body.systemInstruction });
        let tm;
        const lim = new Promise((_, rej) => { tm = setTimeout(() => rej(new Error("la IA tardó más de 45 s")), 45000); });
        return Promise.race([call, lim]).finally(() => clearTimeout(tm));
      }
      if ($("btn-radio-inf-clear")) $("btn-radio-inf-clear").addEventListener("click", () => { $("radio-informe-input").value = ""; });
      if ($("btn-radio-inf-copy")) $("btn-radio-inf-copy").addEventListener("click", async () => {
        const t = $("radio-informe-input").value.trim();
        if (!t) { showToast("Escribe o genera el informe primero."); return; }
        try { await navigator.clipboard.writeText(t); showToast("Informe copiado."); } catch { showToast("No se pudo copiar."); }
      });
      if ($("btn-radio-inf-save")) $("btn-radio-inf-save").addEventListener("click", () => {
        const t = $("radio-informe-input").value.trim();
        if (!t) { showToast("Escribe o genera el informe primero."); return; }
        saveToHistory("Informe · " + new Date().toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit" }), t);
      });
      try {
        if (window.RAScribe && RAC && RAC.pii && typeof RAC.pii.prepareForAi === "function" && $("nota-scribe-host")) {
          raScribe = window.RAScribe.mount({
            appId: "radio",
            adapter: { specialty: "radiologia", label: "Radiología e Imagen",
              notas: ["Informe Rx", "Informe TC", "Informe RM", "Informe Ultrasonido", "Interconsulta / Revisión"],
              campos: [
                { key: "tecnica_estudio", label: "Técnica y contraste" },
                { key: "indicacion", label: "Indicación clínica" },
                { key: "hallazgos", label: "Hallazgos por estructura" },
                { key: "mediciones", label: "Mediciones en mm/cm" },
                { key: "clasificacion_rads", label: "Categoría RADS / Fleischner" },
                { key: "impresion", label: "Impresión diagnóstica" },
                { key: "recomendaciones", label: "Recomendaciones de seguimiento" }
              ],
              faltantes: ["técnica del estudio", "indicación clínica", "impresión diagnóstica"],
              reglas: ["No inventes mediciones en mm/cm ni categorías BI-RADS/TI-RADS/LI-RADS/Lung-RADS que no se dictaron.", "Solo reporta contraste o premedicación si se dictaron.", "Señala hallazgos incidentales relevantes en pendientes_guardia solo si fueron dictados."] },
            button: $("nota-scribe-host"),
            known: () => aiKnown(),
            toast: showToast,
            fieldMap: {
              "nom.resumen_clinico": "radio-informe-input#Resumen clínico", "nom.subjetivo": "radio-informe-input#Indicación",
              "nom.objetivo": "radio-informe-input#Hallazgos", "nom.estudios_labs": "radio-informe-input#Estudios previos",
              "nom.analisis_diagnostico": "radio-informe-input#Impresión diagnóstica", "nom.plan_manejo": "radio-informe-input#Recomendaciones",
              "nom.pronostico": "radio-informe-input#Conclusión",
              "esp.tecnica_estudio": "radio-informe-input#Técnica y contraste", "esp.indicacion": "radio-informe-input#Indicación clínica",
              "esp.hallazgos": "radio-informe-input#Hallazgos por estructura", "esp.mediciones": "radio-informe-input#Mediciones",
              "esp.clasificacion_rads": "radio-informe-input#Categoría RADS", "esp.impresion": "radio-informe-input#Impresión diagnóstica",
              "esp.recomendaciones": "radio-informe-input#Recomendaciones de seguimiento"
            },
            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend
          });
        }
      } catch (_) { raScribe = null; }

      let historyItems = [];
'''
s = rep(s, E("      let historyItems = [];\n"), E(BLOQUE))

# ---- 4 pruebas nuevas ----
T = r'''          ["v1.8 Escriba: RAScribe 1.0 cargado, botón montado en #calc-informe y autodiagnóstico 12/12 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.0.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 12 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.8 Escriba: secciones radiológicas se agregan con etiqueta al informe sin borrar texto previo y readField devuelve vacío", () => {
            const box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "TC simple de cráneo.";
              raScribeWrite("radio-informe-input#Hallazgos por estructura", "Sin colecciones hemorrágicas.", "insertar");
              const v1 = box.value;
              raScribeWrite("radio-informe-input#Categoría RADS", "BI-RADS 2 dictado.", "insertar");
              return v1 === "TC simple de cráneo.\n\nHallazgos por estructura: Sin colecciones hemorrágicas." &&
                box.value.indexOf(v1) === 0 && box.value.indexOf("Categoría RADS: BI-RADS 2 dictado.") !== -1 &&
                raScribeRead("radio-informe-input#Hallazgos") === "";
            } finally { box.value = prev; }
          }],
          ["v1.8 Escriba: pendientes de seguimiento se guardan en la ficha activa sin duplicados (máx. 30) y en el informe", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "";
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", dx: "Nódulo pulmonar" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] TC control en 3 meses", "[ALTA] TC control en 3 meses", "[MEDIA] Correlación clínica"]);
              const f = getActiveFicha(), len1 = f.pendientes.length, stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              return len1 === 2 && stored.length === 2 && getActiveFicha().pendientes.length === 30 &&
                box.value.indexOf("- [ALTA] TC control en 3 meses") !== -1;
            } finally {
              box.value = prev;
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
            }
          }],
          ["v1.8 Escriba: modo «insertar» en campo directo no pisa valor existente y «reemplazar» sí sustituye", () => {
            const box = $("radio-informe-input"), prev = box.value;
            try {
              box.value = "Texto previo";
              raScribeWrite("radio-informe-input", "Nuevo", "insertar");
              const a = box.value;
              raScribeWrite("radio-informe-input", "Nuevo", "reemplazar");
              const b = box.value;
              return a === "Texto previo" && b === "Nuevo";
            } finally { box.value = prev; }
          }],
'''
a = E("        const tests = [\n")
s = rep(s, a, a + E(T))
wr(H, s)

# ---- sw.js ----
w = rd(W)
w = rep(w, 'Radio Assist v1.7', 'Radio Assist v1.8')
w = rep(w, 'const CACHE_NAME = "radio-assist-v1.7";', 'const CACHE_NAME = "radio-assist-v1.8";')
w = rep(w, 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js"];',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];')
wr(W, w)
print("ok radio v1.8 (61 pruebas)")
