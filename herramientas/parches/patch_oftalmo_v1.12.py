"""Parche Oftalmo Assist v1.11 -> v1.12: ficha rapida de paciente (estilo MG v1.6.9)."""
from _rx_pv import wr, rep, eol
from _ficha_rapida import FICHA_CSS, bump_app_version

html_path, h_raw, h, sw_path, sw_raw, sw = bump_app_version("oftalmo", "Oftalmo Assist", "oftalmo-assist", "1.11", "1.12", 78, 79)
h = rep(h, "// Autodiagnóstico determinístico (78 pruebas reales)", "// Autodiagnóstico determinístico (79 pruebas reales)")
h = rep(h, '<span class="spec-pill">v1.11</span>', '<span class="spec-pill">v1.12</span>')
h = rep(h, '"Versión 1.11 y contador de pruebas coherente en título, botón, encabezado y ajustes"', '"Versión 1.12 y contador de pruebas coherente en título, botón, encabezado y ajustes"')
h = rep(h, 'APP_META.version === "1.11"', 'APP_META.version === "1.12"')
h = rep(h, '$("cfg-title").textContent.indexOf("v1.11") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.11") !== -1', '$("cfg-title").textContent.indexOf("v1.12") !== -1 && document.querySelector(".spec-pill").textContent.indexOf("v1.12") !== -1')

h = rep(
    h,
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n",
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n" + FICHA_CSS + "\n",
)

OLD_MODAL = '''      <p class="cfg-help">Llena automáticamente Tratamiento, Laboratorios y Notas. Al pulir con IA se quitan el folio, el nombre del médico, su cédula y la unidad; no escribas nombres ni datos de contacto en el dictado.</p>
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
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-sulfa" /> Alergia a sulfonamidas</label>
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-asma" /> Asma o EPOC</label>
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-brady" /> Bradicardia o bloqueo AV</label>
          <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
          <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Gastritis / úlcera</label>
        </div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button>
        </div>
      </div>'''

NEW_MODAL = '''      <p class="cfg-help">Solo en este dispositivo. Llena Tratamiento, Laboratorios y Notas; nombre y expediente nunca se envían a la IA.</p>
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
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" enterkeyhint="next" placeholder="Consultorio 2 / Exp." /></label>
        </div>
        <label class="field hidden" id="ficha-emb-wrap" style="margin-top:12px">Embarazo / Lactancia<span class="select-wrap"><select id="ficha-embarazo"><option value="no">No</option><option value="embarazo">Embarazo</option><option value="lactancia">Lactancia</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        <label class="field" style="margin-top:12px">Diagnóstico<input type="text" id="ficha-dx" enterkeyhint="next" placeholder="Diagnóstico actual" /></label>
        <label class="field" style="margin-top:12px">Alergias<span class="ficha-alg"><input type="text" id="ficha-alergias" enterkeyhint="done" placeholder="Penicilina, sulfas, AINEs…" /><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-niega">Niega</button></span></label>
        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia a betalactámicos</label>
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-sulfa" /> Alergia a sulfonamidas</label>
        </div>
        <details class="ficha-mas" id="ficha-mas">
          <summary><span>Más datos</span><span class="ficha-mas-n" id="ficha-mas-n"></span><svg class="ic"><use href="#i-chevron"/></svg></summary>
          <div class="ficha-mas-body">
            <div class="grid-2">
              <label class="field">Fecha nacimiento<input type="date" id="ficha-fnac" /></label>
              <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="1" inputmode="numeric" placeholder="168" /></label>
              <label class="field">Creatinina (mg/dL)<input type="number" id="ficha-cr" step="0.05" inputmode="decimal" placeholder="0.9" /></label>
            </div>
            <div class="checks">
              <label class="check-pill danger-pill"><input type="checkbox" id="ficha-asma" /> Asma o EPOC</label>
              <label class="check-pill danger-pill"><input type="checkbox" id="ficha-brady" /> Bradicardia o bloqueo AV</label>
              <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
              <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Gastritis / úlcera</label>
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
    '        $("ficha-alergia-sulfa").checked = !!f?.alergiaSulfa; $("ficha-asma").checked = !!f?.asma; $("ficha-brady").checked = !!f?.brady;\n'
    '      }\n\n'
    '      function openFichaModal() { renderFichaModal(); $("modal-ficha").classList.add("open"); }',
    '''        $("ficha-alergia-sulfa").checked = !!f?.alergiaSulfa; $("ficha-asma").checked = !!f?.asma; $("ficha-brady").checked = !!f?.brady;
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
        $("ficha-emb-wrap").classList.toggle("hidden", !(v === "F" || $("ficha-embarazo").value !== "no"));
      }
      function fichaSexoSet(v) { $("ficha-sexo").value = $("ficha-sexo").value === v ? "" : v; fichaSexoSync(); }
      function fichaMasLlenos() {
        return [$("ficha-fnac").value, $("ficha-talla").value, $("ficha-cr").value, $("ficha-asma").checked, $("ficha-brady").checked, $("ficha-hepato").checked, $("ficha-gastritis").checked].filter(Boolean).length;
      }
      function fichaMasResumen() { const n = fichaMasLlenos(); $("ficha-mas-n").classList.toggle("has", n > 0); $("ficha-mas-n").textContent = n ? n + " capturado" + (n > 1 ? "s" : "") : "fecha nac., talla, Cr, antecedentes…"; }
      function fichaVacia() { return !$("ficha-nombre").value.trim() && !$("ficha-edad").value && !$("ficha-folio").value.trim(); }
      function fichaExigir() {
        if (!fichaVacia()) return true;
        showToast("Escribe al menos nombre, edad o expediente.");
        $("ficha-nombre").focus();
        return false;
      }
      document.querySelectorAll("[data-ficha-sexo]").forEach((b) => b.addEventListener("click", () => fichaSexoSet(b.dataset.fichaSexo)));
      $("ficha-sexo").addEventListener("change", fichaSexoSync);
      $("ficha-mas").addEventListener("change", fichaMasResumen);
      $("btn-ficha-niega").addEventListener("click", () => { $("ficha-alergias").value = "Niega"; $("ficha-alergia-bl").checked = false; $("ficha-alergia-sulfa").checked = false; fichaMasResumen(); });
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
    '        activeFichaId = obj.id;\n'
    '        saveFichas(); syncFichaToApp(obj);\n'
    '        $("modal-ficha").classList.remove("open");\n'
    '        showToast("Ficha guardada y sincronizada.");\n'
    '      });',
    '''        activeFichaId = obj.id;
        saveFichas(); syncFichaToApp(obj);
        return obj;
      }
      $("btn-ficha-guardar").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha guardada y sincronizada.");
      });
      $("btn-ficha-nota").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        switchTab("tab-notas");
        showToast("Paciente guardado. La nota ya trae sus datos.");
      });''',
)

TEST_NEW = '''          ["v1.12 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F con embarazo condicional y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl", "ficha-alergia-sulfa", "ficha-embarazo"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fnac", "ficha-talla", "ficha-cr", "ficha-asma", "ficha-brady", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
            const prev = $("ficha-sexo").value, prevEmb = $("ficha-embarazo").value; $("ficha-embarazo").value = "no"; $("ficha-sexo").value = ""; fichaSexoSet("M");
            const embM = $("ficha-emb-wrap").classList.contains("hidden"); fichaSexoSet("F"); const embF = !$("ficha-emb-wrap").classList.contains("hidden");
            const segOk = embM && embF && $("ficha-sexo").value === "F" && document.querySelector('[data-ficha-sexo="F"]').classList.contains("is-active") && !document.querySelector('[data-ficha-sexo="M"]').classList.contains("is-active");
            fichaSexoSet("F"); const toggleOk = $("ficha-sexo").value === ""; $("ficha-sexo").value = prev; $("ficha-embarazo").value = prevEmb; fichaSexoSync();
            return fueraDeMas && dentro && segOk && toggleOk && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-peso").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
'''

h = rep(h, '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n', '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n' + TEST_NEW)

wr(html_path, eol(h_raw, h))
wr(sw_path, eol(sw_raw, sw))
print("OK Oftalmo v1.12 parcheada")
