"""Parche MI Assist v1.17 -> v1.18: ficha rapida de paciente (estilo MG v1.6.9)."""
from _rx_pv import wr, rep, eol
from _ficha_rapida import FICHA_CSS, bump_app_version

html_path, h_raw, h, sw_path, sw_raw, sw = bump_app_version("mi", "MI Assist", "mi-assist", "1.17", "1.18", 73, 74)
h = rep(h, "// 73 Pruebas Determinísticas de Medicina Interna", "// 74 Pruebas Determinísticas de Medicina Interna")

h = rep(
    h,
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n",
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n" + FICHA_CSS + "\n",
)

OLD_MODAL = '''      <p class="cfg-help">Sincroniza edad, peso, sexo, creatinina, alergias y diagnósticos con todo el motor metabólico, recetas y notas.</p>
      <div class="modal-section">
        <h4>Pacientes en piso / guardia <span class="badge" id="ficha-lista-count">0</span></h4>
        <div id="ficha-lista"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo paciente</button>
          <button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todos</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Identificación y clínica</h4>
        <label class="field">Nombre (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" /></label>
        <div class="grid-3">
          <label class="field">Edad (a)<input type="number" id="ficha-edad" placeholder="64" /></label>
          <label class="field">Sexo<span class="select-wrap"><select id="ficha-sexo"><option value="M">Masc.</option><option value="F">Fem.</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" placeholder="72" /></label>
        </div>
        <div class="grid-2" style="margin-top:10px">
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" placeholder="Cama 214 / Exp." /></label>
          <label class="field">Cr actual (mg/dL)<input type="number" id="ficha-cr" step="0.05" placeholder="1.4" /></label>
        </div>
        <label class="field" style="margin-top:10px">Diagnósticos / Problemas<input type="text" id="ficha-dx" placeholder="Ej. 1) CAD moderada · 2) IVU complicada · 3) DM2" /></label>
        <label class="field" style="margin-top:10px">Alergias<input type="text" id="ficha-alergias" placeholder="Niega o especificar" /></label>
        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia betalactámicos</label>
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-hiperk" /> Hiperkalemia</label>
          <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Cirrosis / Hepatopatía</label>
        </div>
        <div class="btn-row"><button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button></div>
      </div>'''

NEW_MODAL = '''      <p class="cfg-help">Solo en este dispositivo. Sincroniza datos con el motor metabólico, recetas y notas.</p>
      <div class="ficha-chips" id="ficha-chips">
        <button type="button" class="ficha-chip-new" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo</button>
        <div id="ficha-lista" style="display:contents"></div>
      </div>
      <div class="modal-section" id="ficha-form">
        <h4 id="ficha-form-title">Paciente nuevo</h4>
        <label class="field">Nombre o iniciales (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" enterkeyhint="next" /></label>
        <div class="grid-2" style="margin-top:12px">
          <label class="field">Edad (a)<input type="number" id="ficha-edad" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="64" /></label>
          <div class="field"><span>Sexo</span><div class="ficha-seg" role="group" aria-label="Sexo"><button type="button" class="ficha-seg-btn" data-ficha-sexo="M" aria-pressed="false">M</button><button type="button" class="ficha-seg-btn" data-ficha-sexo="F" aria-pressed="false">F</button></div><select id="ficha-sexo" class="ficha-sexo-sel" tabindex="-1" aria-hidden="true"><option value="">--</option><option value="M">Masc.</option><option value="F">Fem.</option></select></div>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="72" /></label>
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" enterkeyhint="next" placeholder="Cama 214 / Exp." /></label>
        </div>
        <label class="field" style="margin-top:12px">Diagnósticos / Problemas<input type="text" id="ficha-dx" enterkeyhint="next" placeholder="Ej. 1) CAD moderada · 2) IVU complicada · 3) DM2" /></label>
        <label class="field" style="margin-top:12px">Alergias<span class="ficha-alg"><input type="text" id="ficha-alergias" enterkeyhint="done" placeholder="Penicilina, AINEs…" /><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-niega">Niega</button></span></label>
        <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia betalactámicos</label></div>
        <details class="ficha-mas" id="ficha-mas">
          <summary><span>Más datos</span><span class="ficha-mas-n" id="ficha-mas-n"></span><svg class="ic"><use href="#i-chevron"/></svg></summary>
          <div class="ficha-mas-body">
            <label class="field">Cr actual (mg/dL)<input type="number" id="ficha-cr" step="0.05" inputmode="decimal" placeholder="1.4" /></label>
            <div class="checks">
              <label class="check-pill danger-pill"><input type="checkbox" id="ficha-hiperk" /> Hiperkalemia</label>
              <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Cirrosis / Hepatopatía</label>
            </div>
          </div>
        </details>
        <div class="ficha-foot">
          <button type="button" class="btn btn-primary" id="btn-ficha-nota"><svg class="ic"><use href="#i-file"/></svg>Guardar e ir a la nota</button>
          <button type="button" class="btn btn-secondary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Solo guardar</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Pacientes del turno <span class="badge" id="ficha-lista-count">0</span></h4>
        <p class="cfg-help">Las fichas caducan a las 24 h. Toca un paciente arriba para activarlo.</p>
        <div class="btn-row"><button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todos</button></div>
      </div>'''

h = rep(h, OLD_MODAL, NEW_MODAL)

h = rep(
    h,
    '          \'<strong>\' + escapeHtml(f.nombre || "Sin nombre") + \'</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">\' + escapeHtml(f.dx || f.folio || "") + "</span></button>"\n'
    '        ).join("") || \'<p class="cfg-help">Sin pacientes guardados.</p>\';',
    '          \'<strong>\' + escapeHtml(f.nombre || "Sin nombre") + \'</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">\' + escapeHtml(f.dx || f.folio || "") + "</span></button>"\n'
    '        ).join("");',
)

h = rep(
    h,
    '        $("ficha-sexo").value = f?.sexo || "M"; $("ficha-peso").value = f?.peso || "";',
    '        $("ficha-sexo").value = f?.sexo || ""; $("ficha-peso").value = f?.peso || "";',
)

h = rep(
    h,
    '        $("ficha-alergia-bl").checked = !!f?.alergiaBL; $("ficha-hiperk").checked = !!f?.hiperK; $("ficha-hepato").checked = !!f?.hepato;\n'
    '      }\n\n'
    '      function openFichaModal() { renderFichaModal(); $("modal-ficha").classList.add("open"); }',
    '''        $("ficha-alergia-bl").checked = !!f?.alergiaBL; $("ficha-hiperk").checked = !!f?.hiperK; $("ficha-hepato").checked = !!f?.hepato;
        $("ficha-form-title").textContent = f ? "Editar: " + (f.nombre || "paciente sin nombre") : "Paciente nuevo";
        fichaSexoSync();
        const nMas = fichaMasLlenos();
        $("ficha-mas").open = nMas > 0;
        fichaMasResumen();
      }
      const FICHA_ORDEN = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias"];
      function fichaSexoSync() {
        const v = $("ficha-sexo").value;
        document.querySelectorAll("[data-ficha-sexo]").forEach((b) => { const on = b.dataset.fichaSexo === v; b.classList.toggle("is-active", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
      }
      function fichaSexoSet(v) { $("ficha-sexo").value = $("ficha-sexo").value === v ? "" : v; fichaSexoSync(); }
      function fichaMasLlenos() {
        return [$("ficha-cr").value, $("ficha-hiperk").checked, $("ficha-hepato").checked].filter(Boolean).length;
      }
      function fichaMasResumen() { const n = fichaMasLlenos(); $("ficha-mas-n").classList.toggle("has", n > 0); $("ficha-mas-n").textContent = n ? n + " capturado" + (n > 1 ? "s" : "") : "Cr, hiperkalemia, hepatopatía…"; }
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

      function openFichaModal() {
        renderFichaModal(); $("modal-ficha").classList.add("open");
        const m = $("modal-ficha").querySelector(".modal"); if (m) m.scrollTop = 0;
        if (!getActiveFicha()) $("ficha-nombre").focus();
      }''',
)

h = rep(
    h,
    '      $("btn-ficha-guardar").addEventListener("click", () => {\n        const obj = {',
    '      function guardarFichaDesdeForm() {\n        const obj = {',
)
h = rep(
    h,
    '        activeFichaId = obj.id; saveFichas(); syncFichaToApp(obj);\n'
    '        $("modal-ficha").classList.remove("open"); showToast("Ficha de piso guardada.");\n'
    '      });',
    '''        activeFichaId = obj.id; saveFichas(); syncFichaToApp(obj);
        return obj;
      }
      $("btn-ficha-guardar").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha de piso guardada.");
      });
      $("btn-ficha-nota").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        switchTab("tab-notas");
        showToast("Paciente guardado. La nota ya trae sus datos.");
      });''',
)

TEST_NEW = '''          ["v1.18 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-cr", "ficha-hiperk", "ficha-hepato"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const mOn = $("ficha-sexo").value === "M" && document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F");
            const segOk = mOn && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
'''

h = rep(h, '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n', '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n' + TEST_NEW)

wr(html_path, eol(h_raw, h))
wr(sw_path, eol(sw_raw, sw))
print("OK MI v1.18 parcheada")
