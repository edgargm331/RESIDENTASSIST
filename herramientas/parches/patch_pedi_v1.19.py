# Pedi Assist v1.19 · Escriba clínico (fase E3). Autorización: DECISIONES-MEDICO.md filas 77-79 y «adelante» (7 dic 2026).
# Modelo: patch_mg_v1.6.13.py + fix1 (ya integrado). Sin cambios de dosis ni criterios. 69 -> 73 pruebas.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _rx_pv import rd, wr, rep, eol, bump, ROOT

H = os.path.join(ROOT, "apps", "pedi", "index.html"); W = os.path.join(ROOT, "apps", "pedi", "sw.js")
s = rd(H)
def E(t): return eol(s, t)

s = bump(s, [
  ('Pedi Assist v1.18 · Tema "Base44"', 'Pedi Assist v1.19 · Tema "Base44"'),
  ('<span class="pill-pre">PEDI · </span>v1.18</span>', '<span class="pill-pre">PEDI · </span>v1.19</span>'),
  ('<strong>Pedi Assist v1.18</strong>', '<strong>Pedi Assist v1.19</strong>'),
  ('Ajustes · Pedi Assist v1.18', 'Ajustes · Pedi Assist v1.19'),
  ('version: "1.18", prefix: "ra_v1_"', 'version: "1.19", prefix: "ra_v1_"'),
  ('Autodiagnóstico determinístico (69 pruebas)', 'Autodiagnóstico determinístico (73 pruebas)'),
  ('Ejecutar pruebas (69)', 'Ejecutar pruebas (73)'),
  ('RESPALDO AES-GCM & 69 PRUEBAS', 'RESPALDO AES-GCM & 73 PRUEBAS'),
  ('// 69 Pruebas Determinísticas Pediátricas', '// 73 Pruebas Determinísticas Pediátricas'),
])

s = rep(s, '  <script src="../../core/ra-core-1.2.js"></script>',
        '  <link rel="stylesheet" href="../../core/ra-scribe-1.0.css">\n  <script src="../../core/ra-core-1.2.js"></script>\n  <script src="../../core/ra-scribe-1.0.js"></script>')

s = rep(s, '            <button type="button" class="btn btn-secondary btn-sm no-print" id="btn-nota-clear">Limpiar</button>',
        '            <span style="display:flex;gap:6px;align-items:center"><span id="nota-scribe-host" class="no-print" style="display:contents"></span>'
        '<button type="button" class="btn btn-secondary btn-sm no-print" id="btn-nota-clear">Limpiar</button></span>')

# ---- ficha: conservar pendientes y purgar al cambiar de paciente ----
s = rep(s, '        activeFichaId = b.dataset.fid; saveFichas(); renderFichaModal(); syncFichaToApp(getActiveFicha());',
        '        if (activeFichaId !== b.dataset.fid) raScribePurge();\n        activeFichaId = b.dataset.fid; saveFichas(); renderFichaModal(); syncFichaToApp(getActiveFicha());')
s = rep(s, '$("btn-ficha-nuevo").addEventListener("click", () => { activeFichaId = null;',
        '$("btn-ficha-nuevo").addEventListener("click", () => { raScribePurge(); activeFichaId = null;')
s = rep(s, E('''        const idx = fichas.findIndex((x) => x.id === obj.id);
        if (idx >= 0) fichas[idx] = obj; else fichas.unshift(obj);
        activeFichaId = obj.id; saveFichas(); syncFichaToApp(obj);'''), E('''        const idx = fichas.findIndex((x) => x.id === obj.id);
        if (idx >= 0 && Array.isArray(fichas[idx].pendientes)) obj.pendientes = fichas[idx].pendientes; /* v1.19: pendientes del Escriba */
        if (idx >= 0) fichas[idx] = obj; else fichas.unshift(obj);
        if (activeFichaId !== obj.id) raScribePurge();
        activeFichaId = obj.id; saveFichas(); syncFichaToApp(obj);'''))
s = rep(s, '        fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");',
        '        raScribePurge(); fichas = []; activeFichaId = null; saveFichas(); renderFichaModal(); showToast("Fichas eliminadas.");')
s = rep(s, '        historyItems = []; fichas = []; activeFichaId = null;',
        '        raScribePurge(); historyItems = []; fichas = []; activeFichaId = null;')
s = rep(s, '          loadFichas(); loadHistory(); loadRol(); loadModules();',
        '          raScribePurge(); loadFichas(); loadHistory(); loadRol(); loadModules();')

# ---- Entrega: pendientes bajo cada ficha ----
s = rep(s, E('''        else fichas.forEach((f, i) => lines.push((i + 1) + ". " + initialsOf(f.nombre) + " (" + formatAgeLabel(f.edad, f.euni) + " · " + (f.peso || "--") + " kg) " + "— " + (f.dx || "Por definir")));'''),
        E('''        else fichas.forEach((f, i) => {
          lines.push((i + 1) + ". " + initialsOf(f.nombre) + " (" + formatAgeLabel(f.edad, f.euni) + " · " + (f.peso || "--") + " kg) " + "— " + (f.dx || "Por definir"));
          if (Array.isArray(f.pendientes) && f.pendientes.length) lines.push("   Pendientes: " + f.pendientes.join("; ")); /* v1.19 */
        });'''))

BLOQUE = r'''      /* =======================================================
         v1.19 · ESCRIBA CLÍNICO (fase E3) · core/ra-scribe-1.0
         Sin audio. El texto se limpia con RACore.pii.prepareForAi; se muestra lo que sale; el médico revisa y firma.
         Las secciones de texto se AGREGAN al final de la nota con su etiqueta; nunca reemplazan.
      ======================================================= */
      let raScribe = null;
      function raScribePurge() { try { if (raScribe) raScribe.purge(); } catch (_) {} }
      function raScribeRead(id) {
        if (String(id).indexOf("nota-input#") === 0) return ""; /* así el núcleo ofrece «Insertar» (agrega), no «Reemplazar» */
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
        const NOM = { "nv-ta": "TA", "nv-fc": "FC", "nv-fr": "FR", "nv-temp": "Temp", "nv-spo2": "SpO₂", "nv-peso": "Peso" }, nom = NOM[id] || id;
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
        if (agregar) { /* «Agregar al final» nunca pisa un valor: texto se concatena; cifras no se escriben */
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
            appId: "pedi",
            adapter: { specialty: "pedi", label: "Pediatría",
              notas: ["Consulta Pediátrica", "Niño Sano", "Urgencias Pediátricas", "Ingreso Pediatría", "Evolución SOAP", "Atención Recién Nacido", "Alta", "Referencia"],
              campos: [{ key: "edad_peso", label: "Edad exacta y peso" }, { key: "vacunacion", label: "Vacunación" }, { key: "hidratacion", label: "Hidratación / Plan OMS" },
                { key: "triangulo", label: "Triángulo de evaluación pediátrica" }, { key: "signos_alarma", label: "Signos de alarma" }],
              faltantes: ["edad exacta", "peso en kg", "signos de alarma"],
              reglas: ["Nunca calcules dosis mg/kg: copia solo las dosis que se dictaron y márcalas en alertas_verificacion.",
                "Edad y peso solo si se dictaron; si faltan, a campos_faltantes.", "Plan de hidratación (A/B/C) solo si se dictó."] },
            button: $("nota-scribe-host"),
            known: () => aiKnown(),
            toast: showToast,
            fieldMap: {
              "nom.resumen_clinico": "nota-input#Resumen clínico", "nom.subjetivo": "nota-input#Subjetivo", "nom.objetivo": "nota-input#Objetivo",
              "nom.estudios_labs": "nota-input#Estudios", "nom.analisis_diagnostico": "nota-input#Análisis y diagnóstico", "nom.plan_manejo": "nota-input#Plan",
              "nom.pronostico": "nota-pron", "sv.ta": "nv-ta", "sv.fc": "nv-fc", "sv.fr": "nv-fr", "sv.temp": "nv-temp", "sv.spo2": "nv-spo2", "sv.peso_kg": "nv-peso",
              "esp.edad_peso": "nota-input#Edad exacta y peso", "esp.vacunacion": "nota-input#Vacunación", "esp.hidratacion": "nota-input#Hidratación / Plan OMS",
              "esp.triangulo": "nota-input#Triángulo de evaluación pediátrica", "esp.signos_alarma": "nota-input#Signos de alarma"
            },
            readField: raScribeRead, writeField: raScribeWrite, addPendientes: raScribeAddPend, send: raScribeSend
          });
        }
      } catch (_) { raScribe = null; } /* si falla, las calculadoras siguen */

'''
a = '      $("btn-open-entrega").addEventListener("click", () => {\n'
s = rep(s, E(a), E(BLOQUE + a))

T = r'''          ["v1.19 Escriba: RAScribe 1.0 cargado, botón montado en la Nota y autodiagnóstico del núcleo 12/12 con RACore", () => {
            if (!window.RAScribe || RAScribe.version !== "1.0.0" || !RAC || !raScribe) return false;
            const r = RAScribe.selfTest(RAC);
            return r.length === 12 && r.every((x) => x.pass) && !!document.querySelector("#nota-scribe-host .ras-launch") && typeof raScribe.purge === "function";
          }],
          ["v1.19 Escriba: una sección agrega con etiqueta sin borrar la nota; readField de pseudo-id da vacío; cifras (FC, peso, TA) solo si son válidas", () => {
            const box = $("nota-input"), fc = $("nv-fc"), ta = $("nv-ta"), pe = $("nv-peso"), pBox = box.value, pFc = fc.value, pTa = ta.value, pPe = pe.value;
            try {
              fc.value = ""; ta.value = ""; pe.value = "";
              box.value = "Lactante con tos de 2 días.";
              raScribeWrite("nota-input#Signos de alarma", "Sin tiraje.", "insertar");
              const v1 = box.value;
              raScribeWrite("nota-input#Vacunación", "Esquema completo para la edad.", "insertar");
              const v2 = box.value;
              box.value = "";
              raScribeWrite("nota-input#Plan", "Vigilancia.", "insertar");
              const v3 = box.value;
              raScribeWrite("nv-fc", "112 lpm", "insertar"); const okFc = fc.value === "112";
              raScribeWrite("nv-fc", "no referido", "insertar"); const okFc2 = fc.value === "112";
              raScribeWrite("nv-peso", "12,5 kg", "insertar"); const okPe = pe.value === "12.5";
              raScribeWrite("nv-ta", "TA 92 / 58 mmHg", "insertar");
              return v1 === "Lactante con tos de 2 días.\n\nSignos de alarma: Sin tiraje." && v2.indexOf(v1) === 0 && v2.slice(-"\n\nVacunación: Esquema completo para la edad.".length) === "\n\nVacunación: Esquema completo para la edad." &&
                v3 === "Plan: Vigilancia." && raScribeRead("nota-input#Plan") === "" && raScribeRead("nota-pron") === $("nota-pron").value &&
                okFc && okFc2 && okPe && ta.value === "92/58";
            } finally {
              box.value = pBox; fc.value = pFc; ta.value = pTa; pe.value = pPe;
              box.dispatchEvent(new Event("input", { bubbles: true }));
            }
          }],
          ["v1.19 Escriba: pendientes de guardia se guardan en la ficha activa (sin duplicados, máx. 30) y la Entrega los muestra", () => {
            const kf = KA("fichas"), ka = KA("active_ficha"), oldF = localStorage.getItem(kf), oldA = localStorage.getItem(ka);
            const sF = fichas, sA = activeFichaId, hadModal = $("modal-entrega").classList.contains("open"), prevOut = $("entrega-output").textContent;
            try {
              fichas = [{ id: "ra-test-pend", nombre: "Prueba Pend", edad: 2, euni: "a", sexo: "M", peso: 12, dx: "Bronquiolitis" }]; activeFichaId = "ra-test-pend";
              raScribeAddPend(["[ALTA] BH de control", "[ALTA] BH de control", "[MEDIA] Rx de tórax"]);
              const f = getActiveFicha(), stored = JSON.parse(localStorage.getItem(kf))[0].pendientes;
              const muchos = []; for (let i = 0; i < 40; i++) muchos.push("P" + i);
              raScribeAddPend(muchos);
              const tope = getActiveFicha().pendientes.length;
              fichas[0].pendientes = ["[ALTA] BH de control", "[MEDIA] Rx de tórax"];
              $("btn-open-entrega").click();
              const ent = $("entrega-output").textContent;
              return f.pendientes.length === 2 && stored.length === 2 && tope === 30 && ent.indexOf("   Pendientes: [ALTA] BH de control; [MEDIA] Rx de tórax") !== -1;
            } finally {
              if (oldF === null) localStorage.removeItem(kf); else localStorage.setItem(kf, oldF);
              if (oldA === null) localStorage.removeItem(ka); else localStorage.setItem(ka, oldA);
              fichas = sF; activeFichaId = sA; updatePxIndicators();
              $("entrega-output").textContent = prevOut; $("modal-entrega").classList.toggle("open", hadModal);
            }
          }],
          ["v1.19 Escriba: «Agregar al final» no pisa valores (FC y peso conservan; Pronóstico concatena) y «Reemplazar» sí sustituye", () => {
            const fc = $("nv-fc"), pe = $("nv-peso"), pr = $("nota-pron"), pFc = fc.value, pPe = pe.value, pPr = pr.value;
            try {
              fc.value = "90"; raScribeWrite("nv-fc", "78", "insertar"); const a = fc.value;
              raScribeWrite("nv-fc", "78", "reemplazar"); const b = fc.value;
              pe.value = "10"; raScribeWrite("nv-peso", "12", "insertar"); const p1 = pe.value;
              raScribeWrite("nv-peso", "12", "reemplazar"); const p2 = pe.value;
              pr.value = "Bueno"; raScribeWrite("nota-pron", "Reservado", "insertar"); const c = pr.value;
              raScribeWrite("nota-pron", "Malo", "reemplazar"); const d = pr.value;
              pr.value = ""; raScribeWrite("nota-pron", "Bueno", "insertar"); const e2 = pr.value;
              return a === "90" && b === "78" && p1 === "10" && p2 === "12" && c === "Bueno; Reservado" && d === "Malo" && e2 === "Bueno";
            } finally { fc.value = pFc; pe.value = pPe; pr.value = pPr; }
          }],
'''
a = E("        const tests = [\n")
s = rep(s, a, a + E(T))
wr(H, s)

w = rd(W)
w = rep(w, 'Pedi Assist v1.18', 'Pedi Assist v1.19')
w = rep(w, 'const CACHE_NAME = "pedi-assist-v1.18";', 'const CACHE_NAME = "pedi-assist-v1.19";')
w = rep(w, 'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js"];',
        'const CORE_ASSETS = ["./", "./index.html", "../../core/ra-core-1.2.js", "../../core/ra-scribe-1.0.js", "../../core/ra-scribe-1.0.css"];')
wr(W, w)
print("ok pedi v1.19 (73 pruebas)")
