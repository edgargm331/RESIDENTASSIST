# MG v1.6.8 -> v1.6.9: alta de paciente nuevo más ágil (pedido del médico: «clunky»; decisión 5 dic 2026: el botón principal lleva a la nota).
# Sin cambios clínicos ni de claves: mismos ids y mismo objeto de ficha en ra_v1_mg_fichas.
# - Ficha: esenciales primero (nombre, edad, sexo M/F, peso, cama/exp., diagnóstico, alergias + «Niega»); «Más datos» plegable;
#   teclado numérico (inputmode) y Enter que avanza; botón principal «Guardar e ir a la nota»; pacientes del turno en fichas
#   horizontales arriba; «Borrar todos» al fondo.
# - Historia clínica: abre desplazada a la sección que toca; Copiar/Imprimir/Respaldo al final; botón «Ir a la nota».
import io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
def wr(p, s): io.open(p, "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, (a[:70], c, n); return s.replace(a, b)
H = os.path.join(ROOT, "apps", "mg", "index.html"); W = os.path.join(ROOT, "apps", "mg", "sw.js")
s = rd(H)

# ---------- CSS ----------
s = rep(s, "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n",
 "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n"
 "    /* v1.6.9: alta rápida */\n"
 "    .ficha-chips { display: flex; gap: 8px; overflow-x: auto; padding: 2px 0 4px; scrollbar-width: none; }\n"
 "    .ficha-chips::-webkit-scrollbar { display: none; }\n"
 "    .ficha-chips .ficha-row { width: auto; flex: none; margin-top: 0; padding: 8px 12px; max-width: 220px; }\n"
 "    .ficha-chips .ficha-row strong { flex: none; max-width: 130px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }\n"
 "    .ficha-chips .ficha-row span { min-width: 0; max-width: 80px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }\n"
 "    .ficha-chip-new { flex: none; min-height: 40px; padding: 0 14px; border-radius: 13px; border: 1px dashed var(--gold-line); background: transparent; color: var(--gold-text); font-weight: 700; display: inline-flex; align-items: center; gap: 6px; }\n"
 "    .ficha-seg { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }\n"
 "    .ficha-seg-btn { min-height: 44px; border-radius: 12px; border: 1px solid var(--line); background: var(--inset); color: var(--text-2); font-weight: 700; font-size: 14px; }\n"
 "    .ficha-seg-btn.is-active { background: var(--gold-soft); border-color: var(--gold-line); color: var(--gold-text); }\n"
 "    .ficha-sexo-sel { position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }\n"
 "    .ficha-alg { display: flex; gap: 8px; align-items: stretch; }\n"
 "    .ficha-alg input { flex: 1; min-width: 0; }\n"
 "    .ficha-alg .btn { flex: none; }\n"
 "    .ficha-mas { margin-top: 12px; border: 1px solid var(--line); border-radius: 13px; background: var(--inset); }\n"
 "    .ficha-mas > summary { display: flex; align-items: center; justify-content: space-between; gap: 8px; min-height: 44px; padding: 10px 12px; font-size: 13.5px; font-weight: 700; color: var(--text-2); cursor: pointer; list-style: none; }\n"
 "    .ficha-mas > summary::-webkit-details-marker { display: none; }\n"
 "    .ficha-mas[open] > summary .ic { transform: rotate(180deg); }\n"
 "    .ficha-mas-body { padding: 0 12px 12px; }\n"
 "    .ficha-foot { position: sticky; bottom: calc(-24px - env(safe-area-inset-bottom)); z-index: 2; display: grid; grid-template-columns: minmax(0,1.3fr) minmax(0,1fr); gap: 8px; margin: 14px -18px 0; padding: 10px 18px calc(10px + env(safe-area-inset-bottom)); background: var(--modal-bg); border-top: 1px solid var(--line); }\n"
 "    .ficha-foot .btn { width: 100%; justify-content: center; padding-left: 8px; padding-right: 8px; white-space: nowrap; }\n"
 "    .ficha-mas-n { font-weight: 600; font-size: 12px; color: var(--muted); margin-left: auto; }\n"
 "    .ficha-mas-n.has { color: var(--gold-text); }\n")

# ---------- HTML de la ficha ----------
old_ficha = '''      <p class="cfg-help">Llena automáticamente Calculadoras, Recetas y Notas. Nombre y expediente nunca se envían a la IA.</p>
      <div class="modal-section">
        <h4>Pacientes activos <span class="badge" id="ficha-lista-count">0</span></h4>
        <div id="ficha-lista"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo paciente</button>
          <button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todos</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Identificación y somatometría</h4>
        <label class="field">Nombre (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" /></label>
        <div class="grid-2">
          <label class="field">Fecha nacimiento<input type="date" id="ficha-fnac" /></label>
          <label class="field">Edad (años)<input type="number" id="ficha-edad" step="0.5" placeholder="35" /></label>
          <label class="field">Sexo<span class="select-wrap"><select id="ficha-sexo"><option value="">--</option><option value="M">Masculino</option><option value="F">Femenino</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" placeholder="Consultorio 2 / Exp." /></label>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" placeholder="70" /></label>
          <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="1" placeholder="168" /></label>
        </div>
        <label class="field" style="margin-top:10px">Diagnóstico<input type="text" id="ficha-dx" placeholder="Diagnóstico actual" /></label>
        <div class="grid-2" style="margin-top:10px">
          <label class="field">Creatinina (mg/dL)<input type="number" id="ficha-cr" step="0.05" placeholder="0.9" /></label>
          <label class="field">Embarazo / Lactancia<span class="select-wrap"><select id="ficha-embarazo"><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        </div>
        <label class="field" style="margin-top:10px">Alergias<input type="text" id="ficha-alergias" placeholder="Niega o especificar (ej. penicilina, AINEs)" /></label>
        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia a betalactámicos</label>
          <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
          <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Gastritis / úlcera</label>
        </div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button>
          <button type="button" class="btn btn-secondary" id="btn-ficha-hc"><svg class="ic gold"><use href="#i-file"/></svg>Historia clínica completa</button>
        </div>
        <p class="cfg-help">La historia clínica se guarda solo en este teléfono, caduca con la ficha y nunca se envía a la IA.</p>
      </div>
'''
new_ficha = '''      <p class="cfg-help">Solo en este teléfono. Llena Calculadoras, Recetas y Notas; nombre y expediente nunca se envían a la IA.</p>
      <div class="ficha-chips" id="ficha-chips">
        <button type="button" class="ficha-chip-new" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo</button>
        <div id="ficha-lista" style="display:contents"></div>
      </div>
      <div class="modal-section" id="ficha-form">
        <h4 id="ficha-form-title">Paciente nuevo</h4>
        <label class="field">Nombre o iniciales (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" enterkeyhint="next" /></label>
        <div class="grid-2" style="margin-top:12px">
          <label class="field">Edad (años)<input type="number" id="ficha-edad" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="35" /></label>
          <div class="field"><span>Sexo</span><div class="ficha-seg" role="group" aria-label="Sexo"><button type="button" class="ficha-seg-btn" data-ficha-sexo="M" aria-pressed="false">M</button><button type="button" class="ficha-seg-btn" data-ficha-sexo="F" aria-pressed="false">F</button></div><select id="ficha-sexo" class="ficha-sexo-sel" tabindex="-1" aria-hidden="true"><option value="">--</option><option value="M">Masculino</option><option value="F">Femenino</option></select></div>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="70" /></label>
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" enterkeyhint="next" placeholder="Cama 4 / Exp." /></label>
        </div>
        <label class="field hidden" id="ficha-emb-wrap" style="margin-top:12px">Embarazo / Lactancia<span class="select-wrap"><select id="ficha-embarazo"><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        <label class="field" style="margin-top:12px">Diagnóstico<input type="text" id="ficha-dx" enterkeyhint="next" placeholder="Diagnóstico actual" /></label>
        <label class="field" style="margin-top:12px">Alergias<span class="ficha-alg"><input type="text" id="ficha-alergias" enterkeyhint="done" placeholder="Penicilina, AINEs…" /><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-niega">Niega</button></span></label>
        <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia a betalactámicos</label></div>
        <details class="ficha-mas" id="ficha-mas">
          <summary><span>Más datos</span><span class="ficha-mas-n" id="ficha-mas-n"></span><svg class="ic"><use href="#i-chevron"/></svg></summary>
          <div class="ficha-mas-body">
            <div class="grid-2">
              <label class="field">Fecha nacimiento<input type="date" id="ficha-fnac" /></label>
              <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="1" inputmode="numeric" placeholder="168" /></label>
              <label class="field">Creatinina (mg/dL)<input type="number" id="ficha-cr" step="0.05" inputmode="decimal" placeholder="0.9" /></label>
            </div>
            <div class="checks">
              <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
              <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Gastritis / úlcera</label>
            </div>
          </div>
        </details>
        <div class="ficha-foot">
          <button type="button" class="btn btn-primary" id="btn-ficha-nota"><svg class="ic"><use href="#i-file"/></svg>Guardar e ir a la nota</button>
          <button type="button" class="btn btn-secondary" id="btn-ficha-hc"><svg class="ic gold"><use href="#i-file"/></svg>Historia clínica</button>
        </div>
        <div class="btn-row" style="margin-top:4px"><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Solo guardar (sin salir)</button></div>
        <p class="cfg-help">La historia clínica se guarda solo en este teléfono, caduca con la ficha y nunca se envía a la IA.</p>
      </div>
      <div class="modal-section">
        <h4>Pacientes del turno <span class="badge" id="ficha-lista-count">0</span></h4>
        <p class="cfg-help">Las fichas caducan a las 24 h. Toca un paciente arriba para activarlo.</p>
        <div class="btn-row"><button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todos</button></div>
      </div>
'''
s = rep(s, old_ficha, new_ficha)

# ---------- HTML de la historia clínica: acciones al final + «Ir a la nota» ----------
old_hc = '''      <div class="hc-actions">
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-copiar"><svg class="ic"><use href="#i-copy"/></svg>Copiar texto</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-imprimir"><svg class="ic"><use href="#i-file"/></svg>Imprimir / PDF</button>
      </div>
      <details class="hc-more">'''
new_hc = '''      <div id="hc-status"></div>
      <div id="hc-form"></div>
      <div class="hc-actions" style="margin-top:14px">
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-nota"><svg class="ic gold"><use href="#i-file"/></svg>Ir a la nota</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-copiar"><svg class="ic"><use href="#i-copy"/></svg>Copiar texto</button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-hc-imprimir"><svg class="ic"><use href="#i-file"/></svg>Imprimir / PDF</button>
      </div>
      <details class="hc-more">'''
s = rep(s, old_hc, new_hc)
s = rep(s, '''      </details>
      <div id="hc-status"></div>
      <div id="hc-form"></div>
    </div>
  </div>
''', '''      </details>
    </div>
  </div>
''')

# ---------- JS de la ficha ----------
s = rep(s, '''        $("ficha-lista-count").textContent = String(fichas.length);
        $("ficha-lista").innerHTML = fichas.map((f) =>
          '<button type="button" class="ficha-row' + (f.id === activeFichaId ? " active" : "") + '" data-fid="' + f.id + '">' +
          '<strong>' + escapeHtml(f.nombre || "Sin nombre") + '</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">' + escapeHtml(f.dx || f.folio || "") + (hcExiste(f.id) ? " · HC" : "") + "</span></button>"
        ).join("") || '<p class="cfg-help">Sin pacientes guardados.</p>';''',
'''        $("ficha-lista-count").textContent = String(fichas.length);
        $("ficha-lista").innerHTML = fichas.map((f) =>
          '<button type="button" class="ficha-row' + (f.id === activeFichaId ? " active" : "") + '" data-fid="' + f.id + '">' +
          '<strong>' + escapeHtml(f.nombre || "Sin nombre") + '</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">' + escapeHtml(f.dx || f.folio || "") + (hcExiste(f.id) ? " · HC" : "") + "</span></button>"
        ).join("");''')
s = rep(s, '''        $("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;
      }
''', '''        $("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;
        /* v1.6.9: título, sexo en botones y «Más datos» abierto solo si ya trae algo */
        $("ficha-form-title").textContent = f ? "Editar: " + (f.nombre || "paciente sin nombre") : "Paciente nuevo";
        fichaSexoSync();
        const nMas = fichaMasLlenos();
        $("ficha-mas").open = nMas > 0;
        fichaMasResumen();
      }
      /* v1.6.9: alta rápida */
      const FICHA_ORDEN = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias"];
      function fichaSexoSync() {
        const v = $("ficha-sexo").value;
        document.querySelectorAll("[data-ficha-sexo]").forEach((b) => { const on = b.dataset.fichaSexo === v; b.classList.toggle("is-active", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
        /* embarazo/lactancia a la vista con sexo F (o si ya viene marcado): cambia lo que sugiere Recetas */
        $("ficha-emb-wrap").classList.toggle("hidden", !(v === "F" || $("ficha-embarazo").value !== "no"));
      }
      function fichaSexoSet(v) { $("ficha-sexo").value = $("ficha-sexo").value === v ? "" : v; fichaSexoSync(); }
      function fichaMasLlenos() {
        return [$("ficha-fnac").value, $("ficha-talla").value, $("ficha-cr").value, $("ficha-hepato").checked, $("ficha-gastritis").checked].filter(Boolean).length;
      }
      function fichaMasResumen() { const n = fichaMasLlenos(); $("ficha-mas-n").classList.toggle("has", n > 0); $("ficha-mas-n").textContent = n ? n + " capturado" + (n > 1 ? "s" : "") : "fecha nac., talla, Cr, hepatopatía…"; }
      function fichaVacia() { return !$("ficha-nombre").value.trim() && !$("ficha-edad").value && !$("ficha-folio").value.trim(); }
      function fichaExigir() {
        if (!fichaVacia()) return true;
        showToast("Escribe al menos nombre, edad o cama.");
        $("ficha-nombre").focus();
        return false;
      }
      document.querySelectorAll("[data-ficha-sexo]").forEach((b) => b.addEventListener("click", () => fichaSexoSet(b.dataset.fichaSexo)));
      $("ficha-sexo").addEventListener("change", fichaSexoSync);
      $("ficha-mas").addEventListener("change", fichaMasResumen);
      $("btn-ficha-niega").addEventListener("click", () => { $("ficha-alergias").value = "Niega"; $("ficha-alergia-bl").checked = false; fichaMasResumen(); });
      $("ficha-form").addEventListener("keydown", (e) => {
        if (e.key !== "Enter" || e.isComposing) return;
        const i = FICHA_ORDEN.indexOf(e.target.id);
        if (i < 0) return;
        e.preventDefault();
        const sig = FICHA_ORDEN[i + 1];
        if (sig) $(sig).focus(); else e.target.blur();
      });
''')
s = rep(s, '''      function openFichaModal() { renderFichaModal(); $("modal-ficha").classList.add("open"); }''',
'''      function openFichaModal() {
        renderFichaModal(); $("modal-ficha").classList.add("open");
        $("modal-ficha").querySelector(".modal").scrollTop = 0;
        if (!getActiveFicha()) $("ficha-nombre").focus(); /* v1.6.9: sin paciente activo, directo a escribir */
      }''')
s = rep(s, '''      $("btn-ficha-guardar").addEventListener("click", () => {
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha guardada y sincronizada.");
      });
      $("btn-ficha-hc").addEventListener("click", () => {
        const obj = guardarFichaDesdeForm();''', '''      $("btn-ficha-guardar").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha guardada y sincronizada.");
      });
      /* v1.6.9: botón principal (decisión del médico, 5 dic 2026): guardar y caer en la nota */
      $("btn-ficha-nota").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        switchTab("tab-notas");
        showToast("Paciente guardado. La nota ya trae sus datos.");
      });
      $("btn-ficha-hc").addEventListener("click", () => {
        if (!fichaExigir()) return;
        const obj = guardarFichaDesdeForm();''')

# ---------- JS de la historia clínica ----------
s = rep(s, '''        hcRender();
        $("modal-hc").classList.add("open");
      }''', '''        hcRender();
        $("modal-hc").classList.add("open");
        /* v1.6.9: abre en la sección que toca, no arriba de todo */
        const hcModal = $("modal-hc").querySelector(".modal"); hcModal.scrollTop = 0;
        const abierta = $("hc-form").querySelector("details.hc-sec[open]");
        if (abierta && abierta.dataset.sec !== "identificacion") requestAnimationFrame(() => abierta.scrollIntoView({ block: "start" }));
      }
      $("btn-hc-nota").addEventListener("click", () => {
        hcCerrar();
        if ($("modal-hc").classList.contains("open")) return; /* no se pudo guardar: la hoja sigue abierta con el aviso */
        switchTab("tab-notas");
      });''')

# ---------- Prueba nueva (104) ----------
ancla = '''          }]
        ];
        let ok = 0; const fails = [];'''
nueva = '''          ["v1.6.9 Alta rápida: esenciales a la vista (nombre, edad, sexo M/F, peso, cama, dx, alergias), «Más datos» plegable con fnac/talla/Cr/hepatopatía/gastritis (embarazo visible con sexo F y alergia a betalactámicos siempre a la vista), teclado numérico, «Guardar e ir a la nota» y en la HC «Ir a la nota» con las acciones al final", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl", "ficha-embarazo"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-talla", "ficha-cr", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value, prevEmb = $("ficha-embarazo").value; $("ficha-embarazo").value = "no"; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const embM = $("ficha-emb-wrap").classList.contains("hidden"); fichaSexoSet("F"); const embF = !$("ficha-emb-wrap").classList.contains("hidden");
            const segOk = embM && embF && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; $("ficha-embarazo").value = prevEmb; fichaSexoSync();
            const hcForm = $("hc-form"), acc = document.querySelector("#modal-hc .hc-actions");
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && !!$("btn-hc-nota") && !!(hcForm.compareDocumentPosition(acc) & Node.DOCUMENT_POSITION_FOLLOWING) &&
              $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }]
'''
s = rep(s, ancla, "          }],\n" + nueva + ancla.split("\n", 1)[1])

# ---------- Versión y contador ----------
s = rep(s, 'MG Assist v1.6.8 · Tema "Base44"', 'MG Assist v1.6.9 · Tema "Base44"')
s = rep(s, '<span class="spec-pill">MG · v1.6.8</span>', '<span class="spec-pill">MG · v1.6.9</span>')
s = rep(s, "<strong>MG Assist v1.6.8</strong> · Base Resident Assist", "<strong>MG Assist v1.6.9</strong> · Base Resident Assist")
s = rep(s, "Ajustes · MG Assist v1.6.8", "Ajustes · MG Assist v1.6.9")
s = rep(s, 'version: "1.6.8", prefix: "ra_v1_"', 'version: "1.6.9", prefix: "ra_v1_"')
s = rep(s, "Autodiagnóstico determinístico (103 pruebas)", "Autodiagnóstico determinístico (104 pruebas)")
s = rep(s, "Ejecutar pruebas (103)", "Ejecutar pruebas (104)")
s = rep(s, "// 103 Pruebas Determinísticas Reales", "// 104 Pruebas Determinísticas Reales")
wr(H, s)

w = rd(W)
w = rep(w, "MG Assist v1.6.8 (Núcleo Resident Assist)", "MG Assist v1.6.9 (Núcleo Resident Assist)")
w = rep(w, 'const CACHE_NAME = "mg-assist-v1.6.8";', 'const CACHE_NAME = "mg-assist-v1.6.9";')
wr(W, w)
print("ok mg v1.6.9")
