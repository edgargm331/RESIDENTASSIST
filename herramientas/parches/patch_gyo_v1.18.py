"""Parche GyO Assist v1.17 -> v1.18: ficha rapida de paciente (estilo MG v1.6.9)."""
from _rx_pv import wr, rep, eol
from _ficha_rapida import FICHA_CSS, bump_app_version

html_path, h_raw, h, sw_path, sw_raw, sw = bump_app_version("gyo", "GyO Assist", "gyo-assist", "1.17", "1.18", 72, 73)
h = rep(h, "// 72 Pruebas Determinísticas Obstétricas / Ginecológicas", "// 73 Pruebas Determinísticas Obstétricas / Ginecológicas")

EXTRA_CSS = "\n    .ficha-seg-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }"
h = rep(
    h,
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n",
    "    .ficha-row.active { border-color: var(--gold-line); background: var(--gold-soft); }\n" + FICHA_CSS + EXTRA_CSS + "\n",
)

OLD_MODAL = '''      <p class="cfg-help">Sincroniza SDG, FUM, FPP, GPCA, Rh y alergias con calculadoras, candados de receta y notas. Nunca sale del dispositivo.</p>
      <div class="modal-section">
        <h4>Pacientes en Toco / Piso <span class="badge" id="ficha-lista-count">0</span></h4>
        <div id="ficha-lista"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nueva paciente</button>
          <button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todas</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Identificación y antecedentes obstétricos</h4>
        <label class="field">Nombre (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" /></label>
        <div class="grid-2">
          <label class="field">Edad (años)<input type="number" id="ficha-edad" placeholder="26" /></label>
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" placeholder="Toco 3 / Exp." /></label>
          <label class="field">Estado<span class="select-wrap"><select id="ficha-estado"><option value="emb">Embarazada</option><option value="lact">Puerperio / Lactancia</option><option value="no">Ginecología (No emb.)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
          <label class="field">Grupo y Rh<span class="select-wrap"><select id="ficha-rh"><option value="O+">O Positivo</option><option value="A+">A Positivo</option><option value="B+">B Positivo</option><option value="AB+">AB Positivo</option><option value="O-">O Negativo (Anti-D)</option><option value="A-">A Negativo (Anti-D)</option><option value="B-">B Negativo (Anti-D)</option><option value="AB-">AB Negativo (Anti-D)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
        </div>
        <div class="grid-2" style="margin-top:10px">
          <label class="field">FUM (calcula SDG)<input type="date" id="ficha-fum" /></label>
          <label class="field">SDG (o manual)<input type="number" id="ficha-sdg" step="0.1" placeholder="38.2" /></label>
        </div>
        <div class="grid-4" style="margin-top:10px">
          <label class="field">G<input type="number" id="ficha-g" min="0" value="1" /></label>
          <label class="field">P<input type="number" id="ficha-p" min="0" value="0" /></label>
          <label class="field">C<input type="number" id="ficha-c" min="0" value="0" /></label>
          <label class="field">A<input type="number" id="ficha-a" min="0" value="0" /></label>
        </div>
        <div class="grid-3" style="margin-top:10px">
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" placeholder="68" /></label>
          <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="1" placeholder="160" /></label>
          <label class="field">Cr (mg/dL)<input type="number" id="ficha-cr" step="0.05" placeholder="0.65" /></label>
        </div>
        <label class="field" style="margin-top:10px">Diagnóstico actual<input type="text" id="ficha-dx" placeholder="Ej. Embarazo 38.2 SDG + Trabajo de parto fase activa" /></label>
        <label class="field" style="margin-top:10px">Alergias<input type="text" id="ficha-alergias" placeholder="Niega o especificar" /></label>
        <div class="checks">
          <label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia betalactámicos</label>
          <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
          <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Riesgo GI</label>
        </div>
        <div class="btn-row"><button type="button" class="btn btn-primary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Guardar y sincronizar</button></div>
      </div>'''

NEW_MODAL = '''      <p class="cfg-help">Solo en este dispositivo. Sincroniza SDG, GPCA, Rh y alergias con calculadoras, recetas y notas.</p>
      <div class="ficha-chips" id="ficha-chips">
        <button type="button" class="ficha-chip-new" id="btn-ficha-nuevo"><svg class="ic"><use href="#i-plus"/></svg>Nueva</button>
        <div id="ficha-lista" style="display:contents"></div>
      </div>
      <div class="modal-section" id="ficha-form">
        <h4 id="ficha-form-title">Paciente nueva</h4>
        <label class="field">Nombre o iniciales (solo local)<input type="text" id="ficha-nombre" placeholder="Nombre y apellidos" autocomplete="off" enterkeyhint="next" /></label>
        <div class="field" style="margin-top:12px"><span>Estado obstétrico</span><div class="ficha-seg-3" role="group" aria-label="Estado"><button type="button" class="ficha-seg-btn" data-ficha-estado="emb" aria-pressed="true">Embarazo</button><button type="button" class="ficha-seg-btn" data-ficha-estado="lact" aria-pressed="false">Puerperio</button><button type="button" class="ficha-seg-btn" data-ficha-estado="no" aria-pressed="false">Gine</button></div><select id="ficha-estado" class="ficha-sexo-sel" tabindex="-1" aria-hidden="true"><option value="emb">Embarazada</option><option value="lact">Puerperio / Lactancia</option><option value="no">Ginecología (No emb.)</option></select></div>
        <div class="grid-2" style="margin-top:12px">
          <label class="field">Edad (años)<input type="number" id="ficha-edad" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="26" /></label>
          <label class="field" id="ficha-sdg-wrap">SDG (o manual)<input type="number" id="ficha-sdg" step="0.1" inputmode="decimal" enterkeyhint="next" placeholder="38.2" /></label>
          <label class="field">Peso (kg)<input type="number" id="ficha-peso" step="0.5" inputmode="decimal" enterkeyhint="next" placeholder="68" /></label>
          <label class="field">Cama / Exp.<input type="text" id="ficha-folio" enterkeyhint="next" placeholder="Toco 3 / Exp." /></label>
        </div>
        <label class="field" style="margin-top:12px">Diagnóstico actual<input type="text" id="ficha-dx" enterkeyhint="next" placeholder="Ej. Embarazo 38.2 SDG + Trabajo de parto fase activa" /></label>
        <label class="field" style="margin-top:12px">Alergias<span class="ficha-alg"><input type="text" id="ficha-alergias" enterkeyhint="done" placeholder="Penicilina, AINEs…" /><button type="button" class="btn btn-secondary btn-sm" id="btn-ficha-niega">Niega</button></span></label>
        <div class="checks"><label class="check-pill danger-pill"><input type="checkbox" id="ficha-alergia-bl" /> Alergia betalactámicos</label></div>
        <details class="ficha-mas" id="ficha-mas">
          <summary><span>Más datos</span><span class="ficha-mas-n" id="ficha-mas-n"></span><svg class="ic"><use href="#i-chevron"/></svg></summary>
          <div class="ficha-mas-body">
            <div class="grid-2">
              <label class="field">FUM (calcula SDG)<input type="date" id="ficha-fum" /></label>
              <label class="field">Grupo y Rh<span class="select-wrap"><select id="ficha-rh"><option value="O+">O Positivo</option><option value="A+">A Positivo</option><option value="B+">B Positivo</option><option value="AB+">AB Positivo</option><option value="O-">O Negativo (Anti-D)</option><option value="A-">A Negativo (Anti-D)</option><option value="B-">B Negativo (Anti-D)</option><option value="AB-">AB Negativo (Anti-D)</option></select><svg class="ic"><use href="#i-chevron"/></svg></span></label>
            </div>
            <div class="grid-4" style="margin-top:10px">
              <label class="field">G<input type="number" id="ficha-g" min="0" value="1" /></label>
              <label class="field">P<input type="number" id="ficha-p" min="0" value="0" /></label>
              <label class="field">C<input type="number" id="ficha-c" min="0" value="0" /></label>
              <label class="field">A<input type="number" id="ficha-a" min="0" value="0" /></label>
            </div>
            <div class="grid-2" style="margin-top:10px">
              <label class="field">Talla (cm)<input type="number" id="ficha-talla" step="1" inputmode="numeric" placeholder="160" /></label>
              <label class="field">Cr (mg/dL)<input type="number" id="ficha-cr" step="0.05" inputmode="decimal" placeholder="0.65" /></label>
            </div>
            <div class="checks">
              <label class="check-pill"><input type="checkbox" id="ficha-hepato" /> Hepatopatía</label>
              <label class="check-pill"><input type="checkbox" id="ficha-gastritis" /> Riesgo GI</label>
            </div>
          </div>
        </details>
        <div class="ficha-foot">
          <button type="button" class="btn btn-primary" id="btn-ficha-nota"><svg class="ic"><use href="#i-file"/></svg>Guardar e ir a la nota</button>
          <button type="button" class="btn btn-secondary" id="btn-ficha-guardar"><svg class="ic"><use href="#i-save"/></svg>Solo guardar</button>
        </div>
      </div>
      <div class="modal-section">
        <h4>Pacientes en Toco / Piso <span class="badge" id="ficha-lista-count">0</span></h4>
        <p class="cfg-help">Las fichas caducan a las 24 h. Toca una paciente arriba para activarla.</p>
        <div class="btn-row"><button type="button" class="btn btn-danger btn-sm" id="btn-ficha-borrar-todos">Borrar todas</button></div>
      </div>'''

h = rep(h, OLD_MODAL, NEW_MODAL)

h = rep(
    h,
    '          \'<strong>\' + escapeHtml(f.nombre || "Sin nombre") + \'</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">\' + escapeHtml((f.sdg ? f.sdg + " SDG · " : "") + (f.dx || f.folio || "")) + "</span></button>"\n'
    '        ).join("") || \'<p class="cfg-help">Sin pacientes guardadas.</p>\';',
    '          \'<strong>\' + escapeHtml(f.nombre || "Sin nombre") + \'</strong><span style="margin-left:auto;color:var(--muted);font-size:12px">\' + escapeHtml((f.sdg ? f.sdg + " SDG · " : "") + (f.dx || f.folio || "")) + "</span></button>"\n'
    '        ).join("");',
)

h = rep(
    h,
    '        $("ficha-alergia-bl").checked = !!f?.alergiaBL; $("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;\n'
    '      }\n\n'
    '      function openFichaModal() { renderFichaModal(); $("modal-ficha").classList.add("open"); }',
    '''        $("ficha-alergia-bl").checked = !!f?.alergiaBL; $("ficha-hepato").checked = !!f?.hepato; $("ficha-gastritis").checked = !!f?.gastritis;
        $("ficha-form-title").textContent = f ? "Editar: " + (f.nombre || "paciente sin nombre") : "Paciente nueva";
        fichaEstadoSync();
        const nMas = fichaMasLlenos();
        $("ficha-mas").open = nMas > 0;
        fichaMasResumen();
      }
      const FICHA_ORDEN = ["ficha-nombre", "ficha-edad", "ficha-sdg", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias"];
      function fichaEstadoSync() {
        const v = $("ficha-estado").value;
        document.querySelectorAll("[data-ficha-estado]").forEach((b) => { const on = b.dataset.fichaEstado === v; b.classList.toggle("is-active", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
        $("ficha-sdg-wrap").classList.toggle("hidden", v === "no" && !$("ficha-sdg").value);
      }
      function fichaEstadoSet(v) { $("ficha-estado").value = v; fichaEstadoSync(); }
      function fichaMasLlenos() {
        return [$("ficha-fum").value, $("ficha-talla").value, $("ficha-cr").value, $("ficha-hepato").checked, $("ficha-gastritis").checked, Number($("ficha-g").value) > 1, Number($("ficha-p").value) > 0, Number($("ficha-c").value) > 0, Number($("ficha-a").value) > 0].filter(Boolean).length;
      }
      function fichaMasResumen() { const n = fichaMasLlenos(); $("ficha-mas-n").classList.toggle("has", n > 0); $("ficha-mas-n").textContent = n ? n + " capturado" + (n > 1 ? "s" : "") : "FUM, Rh, GPCA, talla, Cr…"; }
      function fichaVacia() { return !$("ficha-nombre").value.trim() && !$("ficha-edad").value && !$("ficha-folio").value.trim() && !$("ficha-sdg").value; }
      function fichaExigir() {
        if (!fichaVacia()) return true;
        showToast("Escribe al menos nombre, edad, SDG o cama.");
        $("ficha-nombre").focus();
        return false;
      }
      document.querySelectorAll("[data-ficha-estado]").forEach((b) => b.addEventListener("click", () => fichaEstadoSet(b.dataset.fichaEstado)));
      $("ficha-estado").addEventListener("change", fichaEstadoSync);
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
    '        $("modal-ficha").classList.remove("open"); showToast("Ficha obstétrica guardada.");\n'
    '      });',
    '''        activeFichaId = obj.id; saveFichas(); syncFichaToApp(obj);
        return obj;
      }
      $("btn-ficha-guardar").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        showToast("Ficha obstétrica guardada.");
      });
      $("btn-ficha-nota").addEventListener("click", () => {
        if (!fichaExigir()) return;
        guardarFichaDesdeForm();
        $("modal-ficha").classList.remove("open");
        switchTab("tab-notas");
        showToast("Paciente guardada. La nota ya trae sus datos.");
      });''',
)

TEST_NEW = '''          ["v1.18 Alta rápida: esenciales a la vista, «Más datos» plegable, teclado numérico, botones de estado con SDG condicional y «Guardar e ir a la nota»", () => {
            const mas = $("ficha-mas"), esc = ["ficha-nombre", "ficha-edad", "ficha-estado", "ficha-sdg", "ficha-peso", "ficha-folio", "ficha-dx", "ficha-alergias", "ficha-alergia-bl"];
            const fueraDeMas = esc.every((id) => !!$(id) && !mas.contains($(id))), dentro = ["ficha-fum", "ficha-rh", "ficha-g", "ficha-p", "ficha-c", "ficha-a", "ficha-talla", "ficha-cr", "ficha-hepato", "ficha-gastritis"].every((id) => mas.contains($(id)));
            const prevE = $("ficha-estado").value, prevS = $("ficha-sdg").value; $("ficha-sdg").value = "";
            fichaEstadoSet("no"); const sdgHidden = $("ficha-sdg-wrap").classList.contains("hidden");
            fichaEstadoSet("emb"); const sdgShown = !$("ficha-sdg-wrap").classList.contains("hidden") && $("ficha-estado").value === "emb";
            $("ficha-estado").value = prevE; $("ficha-sdg").value = prevS; fichaEstadoSync();
            return fueraDeMas && dentro && sdgHidden && sdgShown && mas.tagName === "DETAILS" && $("ficha-edad").inputMode === "decimal" && $("ficha-sdg").inputMode === "decimal" &&
              $("btn-ficha-nota").classList.contains("btn-primary") && /ir a la nota/i.test($("btn-ficha-nota").textContent) && !$("btn-ficha-guardar").classList.contains("btn-primary") &&
              FICHA_ORDEN[0] === "ficha-nombre" && $("btn-ficha-borrar-todos").closest(".modal-section") !== $("ficha-form");
          }],
'''

h = rep(h, '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n', '      $("btn-run-selftest").addEventListener("click", () => {\n        const tests = [\n' + TEST_NEW)

wr(html_path, eol(h_raw, h))
wr(sw_path, eol(sw_raw, sw))
print("OK GyO v1.18 parcheada")
