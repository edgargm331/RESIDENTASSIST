"""Parche Pedi Assist v1.19 -> v1.20: ficha rapida de paciente (estilo MG v1.6.9)."""
from _rx_pv import wr, rep, eol
from _ficha_rapida import FICHA_CSS, bump_app_version

html_path, h_raw, h, sw_path, sw_raw, sw = bump_app_version("pedi", "Pedi Assist", "pedi-assist", "1.19", "1.20", 73, 74)
h = rep(h, "// 73 Pruebas Determinísticas Pediátricas", "// 74 Pruebas Determinísticas Pediátricas")

h = rep(
    h,
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n",
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n" + FICHA_CSS + "\n",
)

OLD_MODAL = '''      <p class="cfg-help">Sincroniza edad (días/meses/años), peso, talla y alergias con el conversor mL, PALS, líquidos, candados de receta y notas.</p>
      <div class="modal-section">
        <h4>Pacientes pediátricos en turno <span class="badge" id="ficha-lista-count">0</span></h4>
        <div id="ficha-lista"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo paciente</button>
          <button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todos</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Identificación y somatometría</h4>
        <label class="field">Nombre (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" /></label>
        <div class="grid-3">
          <label class="field">Edad<input type="number" id="ficha-edad" placeholder="24" /></label>
          <label class="field">Unidad<span class="select-wrap"><select id="ficha-euni"><option value="d">Días</option><option value="m" selected>Meses</option><option value="a">Años</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
          <label class="field">Sexo<span class="select-wrap"><select id="ficha-sexo"><option value="M">Masc.</option><option value="F">Fem.</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        </div>
        <div class="grid-3" style="margin-top:10px">
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.1" placeholder="12.0" /></label>
          <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="0.5" placeholder="86" /></label>
          <label class="field">Cuna / Exp.<input type="text" id="ficha-folio" placeholder="Cuna 4" /></label>
        </div>
        <label class="field" style="margin-top:10px">Diagnóstico<input type="text" id="ficha-dx" placeholder="Ej. Crup leve (Westley 2) · OMA derecha" /></label>
        <label class="field" style="margin-top:10px">Alergias<input type="text" id="ficha-alergias" placeholder="Niega o especificar" /></label>
        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia betalactámicos</label>
        </div>
        <div class="btn-row"><button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button></div>
      </div>'''

NEW_MODAL = '''      <p class="cfg-help">Solo en este dispositivo. Sincroniza edad (días/meses/años), peso y alergias con dosis mL, PALS, recetas y notas.</p>
      <div class="ficha-chips" id="ficha-chips">
        <button type="button" class="ficha-chip-new" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nuevo</button>
        <div id="ficha-lista" style="display:contents"></div>
      </div>
      <div class="modal-section" id="ficha-form">
        <h4 id="ficha-form-title">Paciente nuevo</h4>
        <label class="field">Nombre o iniciales (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" enterkeyhint="next" /></label>
        <div class="grid-2" style="margin-top:12px">
          <label class="field">Edad<input type="number" id="ficha-edad" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="24" /></label>
          <label class="field">Unidad<span class="select-wrap"><select id="ficha-euni"><option value="d">Días</option><option value="m" selected>Meses</option><option value="a">Años</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
          <div class="field"><span>Sexo</span><div class="ficha-seg" role="group" aria-label="Sexo"><button type="button" class="ficha-seg-btn" data-ficha-sexo="M" aria-pressed="false">M</button><button type="button" class="ficha-seg-btn" data-ficha-sexo="F" aria-pressed="false">F</button></div><select id="ficha-sexo" class="ficha-sexo-sel" tabindex="-1" aria-hidden="true"><option value="">--</option><option value="M">Masc.</option><option value="F">Fem.</option></select></div>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.1" inputmode="decimal" enterkeyhint="next" placeholder="12.0" /></label>
        </div>
        <label class="field" style="margin-top:12px">Cuna / Exp.<input type="text" id="ficha-folio" enterkeyhint="next" placeholder="Cuna 4" /></label>
        <label class="field" style="margin-top:12px">Diagnóstico<input type="text" id="ficha-dx" enterkeyhint="next" placeholder="Ej. Crup leve (Westley 2) · OMA derecha" /></label>
        <label class="field" style="margin-top:12px">Alergias<span class="ficha-alg"><input type="text" id="ficha-alergias" enterkeyhint="done" placeholder="Penicilina, AINEs…" /><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-niega">Niega</button></span></label>
        <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia betalactámicos</label></div>
        <details class="ficha-mas" id="ficha-mas">
          <summary><span>Más datos</span><span class="ficha-mas-n" id="ficha-mas-n"></span><svg class="ic"><use href="#i-chevron"/></svg></summary>
          <div class="ficha-mas-body">
            <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="0.5" inputmode="decimal" placeholder="86" /></label>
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
    '          \'<strong>\' + escapeHtml(f.nombre || "Sin nombre") + \'</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">\' + escapeHtml((f.peso ? f.peso + " kg · " : "") + (f.dx || f.folio || "")) + "</span></button>"\n'
    '        ).join("") || \'<p class="cfg-help">Sin pacientes guardados.</p>\';',
    '          \'<strong>\' + escapeHtml(f.nombre || "Sin nombre") + \'</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">\' + escapeHtml((f.peso ? f.peso + " kg · " : "") + (f.dx || f.folio || "")) + "</span></button>"\n'
    '        ).join("");',
)

h = rep(
    h,
    '        $("ficha-euni").value = f?.euni || "m"; $("ficha-sexo").value = f?.sexo || "M";',
    '        $("ficha-euni").value = f?.euni || "m"; $("ficha-sexo").value = f?.sexo || "";',
)

h = rep(
    h,
    '        $("ficha-alergias").value = f?.alergias || ""; $("ficha-alergia-bl").checked = !!f?.alergiaBL;\n'
    '      }\n\n'
    '      function openFichaModal() { renderFichaModal(); $("modal-ficha").classList.add("open"); }',
    '''        $("ficha-alergias").value = f?.alergias || ""; $("ficha-alergia-bl").checked = !!f?.alergiaBL;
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
      function fichaMasLlenos() { return [$("ficha-talla").value].filter(Boolean).length; }
      function fichaMasResumen() { const n = fichaMasLlenos(); $("ficha-mas-n").classList.toggle("has", n > 0); $("ficha-mas-n").textContent = n ? n + " capturado" : "talla (cm)…"; }
      function fichaVacia() { return !$("ficha-nombre").value.trim() && $("ficha-edad").value === "" && !$("ficha-peso").value && !$("ficha-folio").value.trim(); }
      function fichaExigir() {
        if (!fichaVacia()) return true;
        showToast("Escribe al menos nombre, edad, peso o cuna.");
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
    '        $("modal-ficha").classList.remove("open"); showToast("Ficha pediátrica guardada.");\n'
    '      });',
    '''        activeFichaId = obj.id; saveFichas(); syncFichaToApp(obj);
        return obj;
      }
      $("btn-ficha-guardar").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha pediátrica guardada.");
      });
      $("btn-ficha-nota").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        switchTab("tab-notas");
        showToast("Paciente guardado. La nota ya trae sus datos.");
      });''',
)

TEST_NEW = '''          ["v1.20 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones M/F y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-euni", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = mas.contains($("ficha-talla"));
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
print("OK Pedi v1.20 parcheada")
