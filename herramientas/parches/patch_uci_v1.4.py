# UCI Assist v1.4 · Escriba clínico (fase E3, réplica de MG v1.6.13 + fix1). Autorización: DECISIONES-MEDICO.md
# filas 77-79 y /goal docs/PROPUESTA-ESCRIBA.md (7 dic 2026). Sin cambios de dosis ni criterios. 78 -> 82 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "uci", "index.html"); W = os.path.join(ROOT, "apps", "uci", "sw.js")
s = rd(H)
def E(t): return eol(s, t)

# ---- versión y contador ----
s = bump(s, [
  ('UCI Assist v1.3 · Tema "Base44"', 'UCI Assist v1.4 · Tema "Base44"'),
  ('UCI · v1.3</span>', 'UCI · v1.4</span>'),
  ('<strong>UCI Assist v1.3</strong>', '<strong>UCI Assist v1.4</strong>'),
  ('Ajustes · UCI Assist v1.3', 'Ajustes · UCI Assist v1.4'),
  ('version: "1.3", prefix: "ra_v1_"', 'version: "1.4", prefix: "ra_v1_"'),
  ('Autodiagnóstico determinístico (78 pruebas)', 'Autodiagnóstico determinístico (82 pruebas)'),
  ('Ejecutar pruebas (78)', 'Ejecutar pruebas (82)'),
  ('// 78 pruebas determinísticas reales', '// 82 pruebas determinísticas reales'),
])

# ---- núcleo del Escriba (CSS y JS), junto a RACore ----
s = rep(s, '  <script src="../../core/ra-core-1.2.js"></script>',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>')

# ---- botón junto a «Por sistemas» / «Limpiar» ----
s = rep(s, '            <span class="no-print" style="display:flex;gap:6px"><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-sistemas">Por sistemas</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-clear">Limpiar</button></span>',
        '            <span class="no-print" style="display:flex;gap:6px;flex-wrap:wrap;align-items:center"><span id="nota-scribe-host" style="display:contents"></span><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-sistemas">Por sistemas</button><button type="button" class="btn btn-secondary btn-sm" id="btn-nota-clear">Limpiar</button></span>')

# ---- ficha: conservar `pendientes` al re-guardar y purgar el Escriba al cambiar de paciente ----
s = rep(s, E('''        const idx = fichas.findIndex((x) => x.id === obj.id);
        if (idx >= 0) fichas[idx] = obj; else fichas.unshift(obj);
        activeFichaId = obj.id;
        saveFichas(); syncFichaToApp(obj);'''), E('''        const idx = fichas.findIndex((x) => x.id === obj.id);
        if (idx >= 0 && Array.isArray(fichas[idx].pendientes)) obj.pendientes = fichas[idx].pendientes; /* v1.4: pendientes del Escriba */
        if (idx >= 0) fichas[idx] = obj; else fichas.unshift(obj);
        if (activeFichaId !== obj.id) raScribePurge();
        activeFichaId = obj.id;
        saveFichas(); syncFichaToApp(obj);'''))
s = rep(s, '        activeFichaId = b.dataset.fid; saveFichas(); renderFichaModal(); syncFichaToApp(getActiveFicha());',
        '        if (activeFichaId !== b.dataset.fid) raScribePurge();\n        activeFichaId = b.dataset.fid; saveFichas(); renderFichaModal(); syncFichaToApp(getActiveFicha());')
s = rep(s, '$("btn-ficha-nuevo").addEventListener("click", () => { activeFichaId = null;',
        '$("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); activeFichaId = null;')
s = rep(s, '        fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");',
        '        raScribePurge(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");')
s = rep(s, '        historyItems = []; fichas = []; activeFichaId = null;',
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;')
s = rep(s, '          loadFichas(); loadHistory(); loadRol(); loadModules(); loadDiluciones(); loadDilInputs(); calcAll();',
        '          raScribePurge(); loadFichas(); loadHistory(); loadRol(); loadModules(); loadDiluciones(); loadDilInputs(); calcAll();')

# ---- Entrega de guardia: pendientes del Escriba bajo cada ficha ----
OLD = '''        else fichas.forEach((f, i) => {
          lines.push((i + 1) + ". " + initialsOf(f.nombre) + " (" + (f.edad || "--") + "a, " + (f.sexo || "--") + ") " + "— Dx: " + (f.dx || "Por definir"));
        });
'''
NEW = '''        else fichas.forEach((f, i) => {
          lines.push((i + 1) + ". " + initialsOf(f.nombre) + " (" + (f.edad || "--") + "a, " + (f.sexo || "--") + ") " + "— Dx: " + (f.dx || "Por definir"));
          if (Array.isArray(f.pendientes) && f.pendientes.length) lines.push("   Pendientes: " + f.pendientes.join("; ")); /* v1.4 */
        });
'''
s = rep(s, E(OLD), E(NEW))

# ---- bloque del Escriba: antes del historial ----
BLOQUE = r'''      /* =======================================================
         v1.4 · ESCRIBA CLÍNICO (fase E3) · core/ra-scribe-1.0
         Sin audio. El texto se limpia con RACore.pii.prepareForAi; se muestra lo que sale; el médico revisa y firma.
         Las secciones de texto se AGREGAN al final de la nota con su etiqueta; nunca reemplazan.
      ======================================================= */
      let raScribe = null;
      function raScribePurge() { try { if (raScribe) raScribe.purge(); } catch (_) {} }
      function raScribeRead(id) {
        if (String(id).indexOf("nota-input#") === 0) return "";
        const e = $(id); return e ? String(e.value || "") : "";
      }
      function raScribeWrite(id, texto, modo) {
        const t = String(texto == null ? "" : texto).trim();
        if (!t) return;
        const m = /^nota-input#(.+)$/.exec(String(id));
        if (m) {
          const box = $("nota-input"), prev = box.value.replace(/\s+$/, "");
          box.value = (prev ? prev + "\n\n" : "") + m[1] + ": " + t;
          box.dispatchEvent(new Event("input", { bubbles: true }));
          return;
        }
        const e = $(id);
        if (!e) { showToast("No se encontró el campo."); return; }
        const NOM = { "nv-ta": "TA", "nv-fc": "FC", "nv-fr": "FR", "nv-temp": "Temp", "nv-spo2": "SpO₂" }, nom = NOM[id] || id;
        const previo = String(e.value || "").trim(), agregar = modo !== "reemplazar" && !!previo;
        let v = t;
        if (id === "nv-ta") {
          const mt = /(\d{2,3})\s*\/\s*(\d{2,3})/.exec(t);
          if (!mt) { showToast("TA no válida; no se escribió."); return; }
          v = mt[1] + "/" + mt[2];
        } else if (e.type === "number") {
          const n = parseFloat(t.replace(",", "."));
          if (!isFinite(n)) { showToast("Cifra no válida en " + nom + "; no se escribió."); return; }
          v = String(n);
        }
        if (agregar) {
          if (id === "nota-pron") v = previo + "; " + t;
          else { showToast(nom + " ya tiene valor; usa «Reemplazar» para cambiarlo."); return; }
        }
        e.value = v;
        e.dispatchEvent(new Event("input", { bubbles: true }));
        e.dispatchEvent(new Event("change", { bubbles: true }));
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
          showToast("Pendientes agregados a la Entrega de guardia.");
        } else {
          appendToNota("Pendientes de guardia:\n- " + nuevas.join("\n- "));
        }
      }
      function raScribeSend(body) {
        const call = callAiBridge({ task: body.task, prompt: body.prompt, systemInstruction: body.systemInstruction });
        let tm;
        const lim = new Promise((_, rej) => { tm = setTimeout(() => rej(new Error("la IA tardó más de 45 s")), 45000); });
        return Promise.race([call, lim]).finally(() => clearTimeout(tm));
      }
      try {
        if (window.RAScribe && RAC && RAC.pii && typeof RAC.pii.prepareForAi === "function" && $("nota-scribe-host")) {
          raScribe = window.RAScribe.mount({
            appId: "uci",
            adapter: { specialty: "medicina_critica", label: "Medicina Crítica / UCI",
              notas: ["Evolución por sistemas UCI", "Ingreso Terapia Intensiva", "Nota de guardia", "Procedimiento invasivo", "Egreso de UCI"],
              campos: [
                { key: "via_aerea_vm", label: "Vía aérea y ventilación mecánica" },
                { key: "hemodinamia_vasopresores", label: "Hemodinamia y vasopresores" },
                { key: "sedoanalgesia_neuro", label: "Sedoanalgesia, RASS y Glasgow" },
                { key: "renal_balance", label: "Uresis, balance hídrico y electrolitos" },
                { key: "infeccioso_cultivos", label: "Cultivos y antimicrobianos (día)" },
                { key: "escalas_uci", label: "Escalas dictadas (SOFA, PaO2/FiO2, APACHE)" }
              ],
              faltantes: ["soporte ventilatorio/hemodinámico", "balance hídrico", "plan por sistemas"],
              reglas: ["Nunca calcules dosis de vasopresores, sedantes ni SOFA: copia solo lo dictado.", "Si el dictado menciona dosis o perfusiones, cópialas tal cual en alertas_verificacion.", "Sin recetas: documenta solo manejo en unidad crítica."] },
            button: $("nota-scribe-host"),
            known: () => aiKnown(),
            toast: showToast,
            fieldMap: {
              "nom.resumen_clinico": "nota-input#Resumen clínico", "nom.subjetivo": "nota-input#Subjetivo", "nom.objetivo": "nota-input#Objetivo",
              "nom.estudios_labs": "nota-input#Estudios", "nom.analisis_diagnostico": "nota-input#Análisis y diagnóstico", "nom.plan_manejo": "nota-input#Plan",
              "nom.pronostico": "nota-pron", "sv.ta": "nv-ta", "sv.fc": "nv-fc", "sv.fr": "nv-fr", "sv.temp": "nv-temp", "sv.spo2": "nv-spo2",
              "esp.via_aerea_vm": "nota-input#Vía aérea y ventilación mecánica", "esp.hemodinamia_vasopresores": "nota-input#Hemodinamia y vasopresores",
              "esp.sedoanalgesia_neuro": "nota-input#Sedoanalgesia, RASS y Glasgow", "esp.renal_balance": "nota-input#Uresis, balance hídrico y electrolitos",
              "esp.infeccioso_cultivos": "nota-input#Cultivos y antimicrobianos (día)", "esp.escalas_uci": "nota-input#Escalas dictadas (SOFA, PaO2/FiO2, APACHE)"
            },
            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend
          });
        }
      } catch (_) { raScribe = null; }

      let historyItems = [];
'''
s = rep(s, E("      let historyItems = [];\n"), E(BLOQUE))

# ---- pruebas nuevas ----
T = r'''          ["v1.4 Escriba: RAScribe 1.0 cargado, botón montado en la Nota y autodiagnóstico del núcleo 12/12 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.0.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 12 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.4 Escriba: secciones (incluidas las de UCI) se agregan con etiqueta sin borrar la nota; vitales solo con cifra", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pBox = box.value, pFc = fc.value, pTa = ta.value;
            try {
              fc.value = ""; ta.value = "";
              box.value = "Choque séptico en resolución.";
              raScribeWrite("nota-input#Vía aérea y ventilación mecánica", "AC/VC Vt 420 mL, PEEP 8.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Uresis, balance hídrico y electrolitos", "Balance +200 mL en 24 h.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Destete progresivo.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "92 lpm", "insertar"); const okFc = fc.value === "92";
              raScribeWrite("nv-fc", "no referido", "reemplazar"); const okFc2 = fc.value === "92";
              raScribeWrite("nv-ta", "TA 110 / 70 mmHg", "insertar");
              return v1 === "Choque séptico en resolución.\n\nVía aérea y ventilación mecánica: AC/VC Vt 420 mL, PEEP 8." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nUresis, balance hídrico y electrolitos: Balance +200 mL en 24 h.".length) === "\n\nUresis, balance hídrico y electrolitos: Balance +200 mL en 24 h." &&
                v3 === "Plan: Destete progresivo." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && ta.value === "110/70";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.4 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: "62", sexo: "M", dx: "SDRA" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] Gasometría arterial", "[ALTA] Gasometría arterial", "[MEDIA] Revisar hemocultivos"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] Gasometría arterial", "[MEDIA] Revisar hemocultivos"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] Gasometría arterial; [MEDIA] Revisar hemocultivos") !== -1;
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
              $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
          }],
          ["v1.4 Escriba: «Agregar al final» no pisa valores (FC conserva 90; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
            const fc = $("nv-fc"), pr = $("nota-pron"), pFc = fc.value, pPr = pr.value;
            try {
              fc.value = "90"; raScribeWrite("nv-fc", "78", "insertar"); const a = fc.value;
              raScribeWrite("nv-fc", "78", "reemplazar"); const b = fc.value;
              pr.value = "Bueno"; raScribeWrite("nota-pron", "Reservado", "insertar"); const c = pr.value;
              raScribeWrite("nota-pron", "Malo", "reemplazar"); const d = pr.value;
              pr.value = ""; raScribeWrite("nota-pron", "Bueno", "insertar"); const e2 = pr.value;
              return a === "90" && b === "78" && c === "Bueno; Reservado" && d === "Malo" && e2 === "Bueno";
            } finally { fc.value = pFc; pr.value = pPr; }
          }],
'''
a = E("        const tests = [\n")
s = rep(s, a, a + E(T))
wr(H, s)

# ---- sw.js ----
w = rd(W)
w = rep(w, 'UCI Assist v1.3', 'UCI Assist v1.4')
w = rep(w, 'const CACHE_NAME = "uci-assist-v1.3";', 'const CACHE_NAME = "uci-assist-v1.4";')
w = rep(w, 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js"];',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];')
wr(W, w)
print("ok uci v1.4 (82 pruebas)")
