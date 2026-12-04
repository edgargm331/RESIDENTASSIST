# Recetario v1.7: captura fluida (menos toques). «Usados recientemente» a 1 toque con el último esquema, píldoras de
# presentación / dosis / intervalo / días, cantidad a surtir calculada (solo formas contables), Enter abre el único
# resultado, la búsqueda queda lista para el siguiente fármaco, y barra fija «Emitir» mientras los botones no se ven.
# No cambia dosis, catálogo, datos guardados ni reglas de emisión. 73 -> 76 pruebas.
import io
base = r"C:\Users\52445\residentassist\apps\receta"
def load(p):
    with io.open(p, encoding="utf-8", newline="") as f: return f.read()
def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f: f.write(s)
H = load(base + r"\index.html"); S = load(base + r"\sw.js")
def rep(s, old, new, n):
    c = s.count(old); assert c == n, "conteo %d != %d para: %r" % (c, n, old[:70]); return s.replace(old, new)

H = rep(H, "/* Recetario v1.6 · Tema Base44", "/* Recetario v1.7 · Tema Base44", 1)
H = rep(H, '<span class="spec-pill">v1.6</span>', '<span class="spec-pill">v1.7</span>', 1)
H = rep(H, 'const VERSION = "1.6";', 'const VERSION = "1.7";', 1)
H = rep(H, "Autodiagnóstico determinístico (73 pruebas)", "Autodiagnóstico determinístico (76 pruebas)", 1)
H = rep(H, "Ejecutar pruebas (73)", "Ejecutar pruebas (76)", 1)
H = rep(H, "/* --------------------------------------------------- 73 Pruebas determinísticas */", "/* --------------------------------------------------- 76 Pruebas determinísticas */", 1)
S = rep(S, "Recetario v1.6", "Recetario v1.7", 1)
S = rep(S, 'const CACHE_NAME = "receta-assist-v1.6";', 'const CACHE_NAME = "receta-assist-v1.7";', 1)

# --- CSS
H = rep(H, "    .pill.active { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); font-weight: 700; }\n",
"""    .pill.active { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); font-weight: 700; }
    /* v1.7 · captura fluida */
    .quick-pills { display: flex; gap: 6px; overflow-x: auto; scrollbar-width: none; padding: 2px 0 4px; }
    .quick-pills::-webkit-scrollbar { display: none; }
    .quick-pills .pill { flex: none; min-height: 34px; padding: 0 12px; cursor: pointer; color: var(--text); }
    .quick-pills .pill:active { transform: scale(0.96); }
    .qp-lbl { font-size: 11px; color: var(--muted-2); margin: 2px 0 0; }
    .rx-dock {
      position: fixed; left: var(--gutter); right: var(--gutter); bottom: calc(74px + env(safe-area-inset-bottom)); z-index: 44;
      display: flex; align-items: center; gap: 10px; padding: 8px 8px 8px 14px; border-radius: 18px;
      background: var(--nav-bg); border: 1px solid var(--gold-line);
      -webkit-backdrop-filter: saturate(160%) blur(18px); backdrop-filter: saturate(160%) blur(18px);
    }
    .rx-dock .btn { margin-left: auto; min-height: 40px; padding: 0 16px; }
    .rx-dock-spacer { height: 64px; }
""", 1)

# --- HTML: recientes arriba de resultados; píldoras en el editor; dock
H = rep(H, '''          <div class="cat-list" id="rx-cat-results"></div>
''', '''          <p class="qp-lbl hidden" id="rx-recent-lbl">Usados recientemente (1 toque, con tu último esquema)</p>
          <div class="quick-pills hidden" id="rx-recent"></div>
          <div class="cat-list" id="rx-cat-results"></div>
''', 1)
H = rep(H, '''            <div><label class="mini-label" for="rx-ed-pres">Presentación *</label><input type="text" id="rx-ed-pres" placeholder="Ej. tabletas 500 mg" /></div>
          </div>
''', '''            <div><label class="mini-label" for="rx-ed-pres">Presentación *</label><input type="text" id="rx-ed-pres" placeholder="Ej. tabletas 500 mg" /></div>
          </div>
          <div class="quick-pills" id="rx-qp-pres" aria-label="Presentaciones del catálogo"></div>
''', 1)
H = rep(H, '''            <div><label class="mini-label" for="rx-ed-cant">Cantidad a surtir *</label><input type="number" id="rx-ed-cant" min="1" max="999" placeholder="21" /></div>
          </div>
''', '''            <div><label class="mini-label" for="rx-ed-cant">Cantidad a surtir *</label><input type="number" id="rx-ed-cant" min="1" max="999" placeholder="21" /></div>
          </div>
          <p class="qp-lbl">Dosis</p>
          <div class="quick-pills" id="rx-qp-dosis"></div>
          <p class="qp-lbl">Cada</p>
          <div class="quick-pills" id="rx-qp-freq"></div>
          <p class="qp-lbl">Días</p>
          <div class="quick-pills" id="rx-qp-dias"></div>
          <p class="muted hidden" id="rx-cant-hint" style="font-size:12px;margin:0"></p>
''', 1)
H = rep(H, '''            <button type="button" class="btn btn-secondary" id="btn-rx-print">Imprimir (respaldo)</button>
          </div>
        </div>
''', '''            <button type="button" class="btn btn-secondary" id="btn-rx-print">Imprimir (respaldo)</button>
          </div>
        </div>
        <div class="rx-dock-spacer hidden" id="rx-dock-spacer"></div>
        <div class="rx-dock hidden" id="rx-dock" role="region" aria-label="Emitir receta">
          <span><strong id="rx-dock-n">0</strong> <span class="muted" id="rx-dock-lbl">medicamentos</span></span>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-rx-dock-ver">Revisar</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-rx-dock-emit">Emitir PDF</button>
        </div>
''', 1)

# --- JS: helpers puros + UI, antes de openCatEditor
JS = r'''      /* --------------------------------------------------- v1.7 · Captura fluida */
      /* Cantidad a surtir: solo se calcula para formas que se cuentan (tableta, cápsula…); gotas, mL o aplicaciones se dejan al médico. */
      const RX_CONTABLES = ["tableta", "tabletas", "capsula", "capsulas", "comprimido", "comprimidos", "gragea", "grageas", "sobre", "sobres", "ovulo", "ovulos", "supositorio", "supositorios", "parche", "parches"];
      function rxAutoCant(dosis, freqH, dias) {
        const m = tplNorm(dosis).trim().match(/^(\d+(?:[.,]\d+)?|½)\s+([a-z]+)/);
        if (!m) return 0;
        const n = m[1] === "½" ? 0.5 : Number(m[1].replace(",", "."));
        const f = Number(freqH), d = Number(dias);
        if (!(n > 0) || !(f > 0) || !(d > 0) || RX_CONTABLES.indexOf(m[2]) < 0) return 0;
        const c = Math.ceil(n * (24 / f) * d - 1e-9);
        return c >= 1 && c <= 999 ? c : 0;
      }
      /* Presentaciones del catálogo como píldoras (sin las inyectables) y la forma de una toma («1 tableta»). */
      function rxPresOptions(cat) {
        return String((cat && cat.pres) || "").split(";").map((s) => s.trim()).filter((s) => s && !/inyectable|\bIV\b|\bIM\b/i.test(s)).slice(0, 6);
      }
      function rxDosisOptions(pres) {
        const p = tplNorm(pres);
        const formas = [["tableta", "tableta", "tabletas"], ["capsula", "cápsula", "cápsulas"], ["comprimido", "comprimido", "comprimidos"], ["gragea", "gragea", "grageas"], ["sobre", "sobre", "sobres"], ["ovulo", "óvulo", "óvulos"], ["supositorio", "supositorio", "supositorios"]];
        const f = formas.find((x) => p.indexOf(x[0]) >= 0);
        if (!f) return [];
        return ["1 " + f[1], "2 " + f[2], "½ " + f[1]];
      }
      /* Últimos fármacos del catálogo recetados (más reciente primero), con el esquema que usaste la última vez. Nunca Grupo I ni libres. */
      function rxRecientes(recetas, n) {
        const out = [], vistos = new Set();
        const lista = (recetas || []).slice().sort((a, b) => String(b.creada || b.creado || b.fecha || "").localeCompare(String(a.creada || a.creado || a.fecha || "")));
        for (const r of lista) {
          if (r.estado === "anulada") continue;
          for (const it of r.items || []) {
            if (!it || !it.catId || vistos.has(it.catId)) continue;
            const cat = CATALOG.find((m) => m.id === it.catId);
            if (!cat || cat.frac === "I") continue;
            vistos.add(it.catId);
            out.push({ cat, pre: { pres: it.pres, via: it.via, dosis: it.dosis, mgToma: it.mgToma, freqH: it.freqH, dias: it.dias, cant: it.cant, ind: it.ind } });
            if (out.length >= (n || 8)) return out;
          }
        }
        return out;
      }
      let rxCantManual = false;
      function qpRender(hostId, values, current, onPick, fmt) {
        const host = $(hostId);
        if (!host) return;
        host.innerHTML = "";
        values.forEach((v) => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "pill" + (String(v) === String(current) ? " active" : "");
          b.textContent = fmt ? fmt(v) : String(v);
          b.onclick = () => onPick(v);
          host.appendChild(b);
        });
        host.classList.toggle("hidden", !values.length);
      }
      function rxEdRefreshPills() {
        const cat = pendingRxEdit;
        qpRender("rx-qp-pres", rxPresOptions(cat), $("rx-ed-pres").value.trim(), (v) => { $("rx-ed-pres").value = v; rxEdRefreshPills(); });
        qpRender("rx-qp-dosis", rxDosisOptions($("rx-ed-pres").value), $("rx-ed-dosis").value.trim(), (v) => { $("rx-ed-dosis").value = v; rxEdAutoCant(); rxEdRefreshPills(); });
        qpRender("rx-qp-freq", [4, 6, 8, 12, 24], $("rx-ed-freq-h").value, (v) => { $("rx-ed-freq-h").value = String(v); rxEdAutoCant(); rxEdRefreshPills(); }, (v) => "c/" + v + " h");
        qpRender("rx-qp-dias", [1, 3, 5, 7, 10, 14, 30], $("rx-ed-dias").value, (v) => { $("rx-ed-dias").value = String(v); rxEdAutoCant(); rxEdRefreshPills(); }, (v) => v + (v === 1 ? " día" : " días"));
      }
      function rxEdAutoCant() {
        const c = rxAutoCant($("rx-ed-dosis").value, $("rx-ed-freq-h").value, $("rx-ed-dias").value);
        const hint = $("rx-cant-hint");
        if (c && !rxCantManual) {
          $("rx-ed-cant").value = String(c);
          hint.textContent = "Cantidad calculada: " + c + " (" + numeroEnLetras(c).toLowerCase() + "). Cámbiala si lo necesitas.";
          hint.classList.remove("hidden");
        } else hint.classList.add("hidden");
      }
      ["rx-ed-dosis", "rx-ed-freq-h", "rx-ed-dias"].forEach((id) => $(id).addEventListener("input", () => { rxEdAutoCant(); rxEdRefreshPills(); }));
      $("rx-ed-pres").addEventListener("input", rxEdRefreshPills);
      $("rx-ed-cant").addEventListener("input", () => { rxCantManual = $("rx-ed-cant").value.trim() !== ""; $("rx-cant-hint").classList.add("hidden"); });
      function renderRecientes() {
        const host = $("rx-recent");
        if (!host) return;
        const q = $("rx-cat-q").value.trim();
        const rec = vaultDek && !q ? rxRecientes(stateRecetas.items, 8) : [];
        host.innerHTML = "";
        rec.forEach(({ cat, pre }) => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "pill";
          b.textContent = cat.gen.replace(/\s*\(.*\)$/, "");
          b.title = [pre.dosis, pre.freqH ? "c/" + pre.freqH + " h" : "", pre.dias ? pre.dias + " días" : ""].filter(Boolean).join(" · ");
          b.onclick = () => openCatEditor(cat, pre);
          host.appendChild(b);
        });
        host.classList.toggle("hidden", !rec.length);
        $("rx-recent-lbl").classList.toggle("hidden", !rec.length);
      }
      $("rx-cat-q").addEventListener("input", renderRecientes);
      $("rx-cat-q").addEventListener("keydown", (e) => {
        if (e.key !== "Enter") return;
        const rows = document.querySelectorAll("#rx-cat-results .cat-row");
        if (rows.length >= 1) { e.preventDefault(); rows[0].click(); }
      });
      /* Barra fija: aparece cuando hay medicamentos y los botones de emitir no están a la vista. */
      let rxEmitVisible = false;
      function renderRxDock() {
        const n = rxDraftItems.length;
        $("rx-dock-n").textContent = String(n);
        $("rx-dock-lbl").textContent = n === 1 ? "medicamento" : "medicamentos";
        const show = !!vaultDek && n > 0 && !rxEmitVisible;
        $("rx-dock").classList.toggle("hidden", !show);
        $("rx-dock-spacer").classList.toggle("hidden", !(vaultDek && n > 0));
      }
      try {
        new IntersectionObserver((ents) => { ents.forEach((en) => { rxEmitVisible = en.isIntersecting; }); renderRxDock(); }).observe($("btn-rx-emit-pdf"));
      } catch (_) {}
      $("btn-rx-dock-emit").addEventListener("click", () => handleEmit(false));
      $("btn-rx-dock-ver").addEventListener("click", () => { try { $("rx-items-list").scrollIntoView({ block: "start", behavior: "smooth" }); } catch (_) {} });

      function openCatEditor(cat, pre, idx) {'''
H = rep(H, "      function openCatEditor(cat, pre, idx) {", JS, 1)

# openCatEditor: al abrir, estado de cantidad y píldoras
H = rep(H, '''        $("rx-editor-card").classList.remove("hidden");
        try { $("rx-editor-card").scrollIntoView({ block: "center" }); } catch (_) {}
      }''', '''        rxCantManual = !!(pre && Number(pre.cant) > 0);
        $("rx-cant-hint").classList.add("hidden");
        rxEdRefreshPills();
        $("rx-editor-card").classList.remove("hidden");
        try { $("rx-editor-card").scrollIntoView({ block: "center" }); } catch (_) {}
      }''', 1)
# tras agregar: limpiar búsqueda y dejarla lista
H = rep(H, '''        pendingRxEdit = null; pendingRxPre = null; rxEditIdx = null;
        $("rx-editor-card").classList.add("hidden");
        renderRxItems();
      });''', '''        pendingRxEdit = null; pendingRxPre = null; rxEditIdx = null;
        $("rx-editor-card").classList.add("hidden");
        renderRxItems();
        if ($("rx-cat-q").value) { $("rx-cat-q").value = ""; renderCatalogSearch(); renderRecientes(); }
        showToast("Agregado: " + item.gen + ". Busca el siguiente o emite.");
      });''', 1)
# renderRxItems actualiza el dock; renderAll actualiza recientes
H = rep(H, '''        $("rx-allergy-reason-wrap").classList.toggle("hidden", !ev.hasClassAllergy);
      }''', '''        $("rx-allergy-reason-wrap").classList.toggle("hidden", !ev.hasClassAllergy);
        renderRxDock();
      }''', 1)
H = rep(H, '''          renderTplList();
''', '''          renderTplList();
          renderRecientes();
''', 1)

TESTS = r'''        t("74. Cantidad a surtir calculada solo en formas contables: 1 tableta c/8 h x 7 d = 21; 2 cápsulas c/8 h x 5 d = 30; ½ tableta c/12 h x 3 d = 3; gotas y mL no se calculan (v1.7)", () =>
          rxAutoCant("1 tableta (500 mg)", 8, 7) === 21 && rxAutoCant("2 cápsulas (1,000 mg)", 8, 5) === 30 && rxAutoCant("½ tableta", 12, 3) === 3 &&
          rxAutoCant("1 sobre (3 g) en dosis única", 24, 1) === 1 && rxAutoCant("4 gotas en el oído", 12, 7) === 0 && rxAutoCant("5 mL", 8, 5) === 0 &&
          rxAutoCant("1 tableta", 0, 5) === 0 && rxAutoCant("tomar 1", 8, 5) === 0 && rxAutoCant("1 tableta", 1, 365) === 0);
        t("75. Píldoras: presentaciones del catálogo sin inyectables y forma de una toma según la presentación (v1.7)", () => {
          const amox = CATALOG.find((m) => m.id === "amoxicilina");
          const para = CATALOG.find((m) => m.id === "paracetamol");
          const pp = rxPresOptions(para);
          return rxPresOptions(amox).length >= 2 && pp.length >= 3 && pp.every((s) => !/IV|inyectable/i.test(s)) &&
            rxDosisOptions("Tabletas 500 mg")[0] === "1 tableta" && rxDosisOptions("cápsulas de 100 mg")[1] === "2 cápsulas" &&
            rxDosisOptions("Suspensión 250 mg/5 mL").length === 0 && rxPresOptions(null).length === 0;
        });
        t("76. Usados recientemente: más reciente primero, sin repetir, sin anuladas, sin libres ni Grupo I, con el último esquema (v1.7)", () => {
          const recs = [
            { creado: "2026-12-01T10:00:00Z", items: [{ catId: "amoxicilina", dosis: "VIEJA", freqH: 8, dias: 7 }, { catId: null, gen: "Libre" }] },
            { creado: "2026-12-03T10:00:00Z", items: [{ catId: "amoxicilina", dosis: "NUEVA", freqH: 12, dias: 10, cant: 20 }, { catId: "paracetamol", dosis: "1 tableta" }] },
            { creado: "2026-12-04T10:00:00Z", estado: "anulada", items: [{ catId: "losartan", dosis: "x" }] },
            { creado: "2026-12-02T10:00:00Z", items: [{ catId: "morfina", dosis: "x" }, { catId: "naproxeno", dosis: "1 tableta" }] }
          ];
          const r = rxRecientes(recs, 8);
          const ids = r.map((x) => x.cat.id);
          const morfI = CATALOG.some((m) => m.id === "morfina" && m.frac === "I");
          return ids[0] === "amoxicilina" && ids[1] === "paracetamol" && r[0].pre.dosis === "NUEVA" && r[0].pre.cant === 20 &&
            ids.indexOf("losartan") < 0 && ids.indexOf("naproxeno") >= 0 && (!morfI || ids.indexOf("morfina") < 0) && rxRecientes(recs, 1).length === 1 && rxRecientes([], 8).length === 0;
        });

        const passCount = res.filter((x) => x.pass).length;'''
H = rep(H, "\n        const passCount = res.filter((x) => x.pass).length;", "\n" + TESTS, 1)

save(base + r"\index.html", H); save(base + r"\sw.js", S)
print("ok v1.7")
