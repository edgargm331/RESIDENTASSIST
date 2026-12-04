# Recetario v1.9: «Repetir su última receta». Con un paciente activo que ya tiene recetas emitidas (no anuladas), un
# toque carga su última receta como borrador editable (medicamentos, diagnóstico, CIE-10 e indicaciones). Reusa la
# conversión de plantillas: el grupo lo manda el catálogo y el Grupo I nunca se carga. No toca la receta emitida. 78 -> 79.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)
H = rep(H, "/* Recetario v1.8 · Tema Base44", "/* Recetario v1.9 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.8</span>', '<span class="spec-pill">v1.9</span>', 1)
H = rep(H, 'const VERSION = "1.8";', 'const VERSION = "1.9";', 1)
H = rep(H, "Autodiagnóstico determinístico (78 pruebas)", "Autodiagnóstico determinístico (79 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (78)", "Ejecutar pruebas (79)", 1)
H = rep(H, "/* --------------------------------------------------- 78 Pruebas determinísticas */", "/* --------------------------------------------------- 79 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.8", "Recetario v1.9", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.8";', 'const CACHE_NAME = "receta-assist-v1.9";', 1)

H = rep(H, '''          <div id="rx-px-banner" class="alert warn">Selecciona un paciente en Pacientes o escribe los datos mínimos.</div>
''', '''          <div id="rx-px-banner" class="alert warn">Selecciona un paciente en Pacientes o escribe los datos mínimos.</div>
          <button type="button" class="btn btn-secondary btn-sm hidden" id="btn-rx-repeat">Repetir su última receta</button>
''', 1)
H = rep(H, '''        const b = $("rx-px-banner");
        if (!px) {''', '''        const b = $("rx-px-banner");
        const ult = px ? ultimaRecetaDe(px.id) : null;
        $("btn-rx-repeat").classList.toggle("hidden", !ult);
        if (ult) $("btn-rx-repeat").textContent = "Repetir su última receta (" + ult.folio + " · " + ult.fecha + ")";
        if (!px) {''', 1)
H = rep(H, "      /* Receta UI + Catálogo */\n", '''      /* v1.9 · última receta emitida (no anulada) del paciente; nunca se modifica, solo se copia al borrador. */
      function ultimaRecetaDe(pxId) {
        if (!pxId) return null;
        let best = null;
        (stateRecetas.items || []).forEach((r) => {
          if (!r || r.estado === "anulada" || !r.paciente || r.paciente.id !== pxId || !Array.isArray(r.items) || !r.items.length) return;
          if (!best || String(r.creada || r.fecha || "") > String(best.creada || best.fecha || "")) best = r;
        });
        return best;
      }
      function recetaComoPlantilla(r) {
        return { diag: r.diagnostico || "", cie10: r.cie10 || "", indic: r.indicaciones || "", items: (r.items || []).map((it) => Object.assign({}, it)) };
      }
      /* Receta UI + Catálogo */
''', 1)
JS = '''      $("rx-tpl-q").addEventListener("input", renderTplList);
      $("btn-rx-repeat").addEventListener("click", async () => {
        const ult = ultimaRecetaDe(activePxId);
        if (!ult) return;
        if (rxDraftItems.length) {
          const ok = await appConfirm("Repetir receta", "Se reemplazan los " + rxDraftItems.length + " medicamentos del borrador por los de " + ult.folio + ". ¿Continuar?");
          if (!ok) return;
        }
        const r = applyPlantilla(recetaComoPlantilla(ult), "reemplazar");
        renderRxItems();
        showToast("Cargada " + ult.folio + ": " + r.items.length + " medicamento" + (r.items.length === 1 ? "" : "s") + ". Revisa y emite." + (r.omitidos.length ? " No se cargó (Grupo I): " + r.omitidos.join(", ") + "." : ""));
        try { $("rx-items-list").scrollIntoView({ block: "start", behavior: "smooth" }); } catch (_) {}
      });
'''
H = rep(H, '''      $("rx-tpl-q").addEventListener("input", renderTplList);
''', JS, 1)
T = r'''        t("79. Repetir última receta: elige la más reciente no anulada del paciente, copia medicamentos/diagnóstico/indicaciones y no altera la emitida (v1.9)", () => {
          const prev = stateRecetas, dom = ["rx-diag", "rx-cie10", "rx-indic"].map((id) => [id, $(id).value]), draft = rxDraftItems;
          try {
            const it = (catId, dosis) => ({ catId, gen: catId, pres: "x", via: "oral", dosis, mgToma: 0, freqH: 8, dias: 5, cant: 15, ind: "", frac: "IV", ab: false });
            const r1 = { folio: "R-000001", fecha: "2026-12-01", creada: "2026-12-01T09:00:00Z", estado: "emitida", paciente: { id: "pxA" }, diagnostico: "DX1", cie10: "A1", indicaciones: "I1", items: [it("paracetamol", "VIEJA")] };
            const r2 = { folio: "R-000002", fecha: "2026-12-03", creada: "2026-12-03T09:00:00Z", estado: "emitida", paciente: { id: "pxA" }, diagnostico: "DX2", cie10: "B2", indicaciones: "I2", items: [it("naproxeno", "NUEVA"), it("omeprazol", "1 cápsula")] };
            const r3 = { folio: "R-000003", fecha: "2026-12-04", creada: "2026-12-04T09:00:00Z", estado: "anulada", paciente: { id: "pxA" }, diagnostico: "DX3", items: [it("losartan", "x")] };
            const r4 = { folio: "R-000004", fecha: "2026-12-05", creada: "2026-12-05T09:00:00Z", estado: "emitida", paciente: { id: "pxB" }, diagnostico: "DX4", items: [it("losartan", "x")] };
            stateRecetas = { nextFolio: 5, items: [r1, r2, r3, r4] };
            const u = ultimaRecetaDe("pxA");
            const antes = JSON.stringify(r2);
            rxDraftItems = [];
            applyPlantilla(recetaComoPlantilla(u), "reemplazar");
            return u === r2 && rxDraftItems.length === 2 && rxDraftItems[0].dosis === "NUEVA" && rxDraftItems[0].catId === "naproxeno" &&
              $("rx-diag").value === "DX2" && $("rx-cie10").value === "B2" && $("rx-indic").value === "I2" && JSON.stringify(r2) === antes &&
              rxDraftItems[0] !== r2.items[0] && ultimaRecetaDe("pxZ") === null && ultimaRecetaDe(null) === null && ultimaRecetaDe("pxB") === r4;
          } finally { stateRecetas = prev; rxDraftItems = draft; dom.forEach(([id, v]) => { $(id).value = v; }); }
        });

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "\n        const passCount = res.filter((x) => x.pass).length;", "\n" + T, 1)
save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.9")
