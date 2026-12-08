# Parche reproducible Hub v0.20: métricas locales de piloto Modo A (core/ra-metrics-1.0.js) sin datos de pacientes ni envíos de red.
# Decisión: docs/PROPUESTA-METRICAS-PILOTO.md valores por defecto (aprobado por el médico el 8 dic 2026).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "index.html")


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:80]!r}"
    return src.replace(old, new)


with io.open(PATH, encoding="utf-8", newline="") as f:
    raw = f.read()

nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")

# 1. Subir versión visible del Hub v0.19 -> v0.20
s = rep(
    s,
    '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.19</span></h1>',
    '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.20</span></h1>',
    1,
)
s = rep(
    s,
    '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.19</span></div>',
    '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.20</span></div>',
    1,
)

# 2. Agregar #sec-piloto en #modal-settings después de #sec-backup
PILOTO_SECTION = """      <div class="modal-section" id="sec-backup">
        <h4>Respaldo cifrado global (AES-GCM 256)</h4>
        <p class="cfg-help">Respalda en un archivo cifrado tus ajustes compartidos, perfil médico, rol de guardias e historial local (sin tokens ni API keys).</p>
        <div class="grid-2">
          <label class="field">Contraseña (&ge;8)<input type="password" id="bk-pass" autocomplete="new-password" /></label>
          <label class="field">Repetir<input type="password" id="bk-pass2" autocomplete="new-password" /></label>
        </div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary btn-sm" id="btn-bk-export">Descargar respaldo</button>
          <label class="btn btn-secondary btn-sm" style="cursor:pointer">Restaurar respaldo<input type="file" id="bk-file" accept=".json" style="display:none" /></label>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-bk-undo" style="display:none">Deshacer última restauración</button>
        </div>
      </div>

      <div class="modal-section" id="sec-piloto">
        <h4>Piloto cerrado · Métricas locales (sin datos de pacientes)</h4>
        <p class="cfg-help">Modo A (100 % offline, cero envíos de red): cuenta solo uso semanal por módulo, Escriba y estudio en semanas ISO. Usuario activo semanal: &ge; 2 días distintos o &ge; 3 acciones.</p>
        <label class="field" style="display:flex;align-items:center;gap:10px;cursor:pointer;margin-bottom:10px">
          <input type="checkbox" id="piloto-optin" style="width:auto;margin:0" />
          <span>Activar contador local del piloto (solo en este dispositivo)</span>
        </label>
        <div id="piloto-stat" class="cfg-help"></div>
        <div class="grid-2" style="grid-template-columns:repeat(3,minmax(0,1fr));margin-top:8px">
          <label class="field">Tiempo ahorrado (min)<input type="number" id="piloto-fb-min" min="0" max="600" placeholder="0" /></label>
          <label class="field">Notas sin error<input type="number" id="piloto-fb-ok" min="0" max="999" placeholder="0" /></label>
          <label class="field">Incidentes<input type="number" id="piloto-fb-bugs" min="0" max="99" placeholder="0" /></label>
        </div>
        <div class="btn-row" style="margin-top:8px">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-fb-save">Guardar semana</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-piloto-preview">Ver vista previa del resumen</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-copy" disabled>Copiar resumen</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-dl" disabled>Descargar JSON</button>
          <button type="button" class="btn btn-danger btn-sm" id="btn-piloto-reset">Reiniciar mis contadores</button>
        </div>
        <pre id="piloto-preview-box" style="display:none;margin-top:10px;padding:10px;border-radius:10px;background:var(--surface-2);color:var(--text);font-family:var(--mono);font-size:12px;overflow:auto;max-height:220px;white-space:pre-wrap;border:1px solid var(--border)"></pre>
        <div id="piloto-reset-confirm" class="alert warn" style="display:none;margin-top:10px">
          <strong>¿Reiniciar tus contadores locales?</strong> Solo borra las métricas numéricas de piloto (`ra_v1_metrics_v1`); no toca pacientes ni notas.
          <div class="btn-row" style="margin-top:8px">
            <button type="button" class="btn btn-danger btn-sm" id="btn-piloto-reset-ok">Confirmar reinicio</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-piloto-reset-cancel">Cancelar</button>
          </div>
        </div>
      </div>"""

s = rep(
    s,
    """      <div class="modal-section" id="sec-backup">
        <h4>Respaldo cifrado global (AES-GCM 256)</h4>
        <p class="cfg-help">Respalda en un archivo cifrado tus ajustes compartidos, perfil médico, rol de guardias e historial local (sin tokens ni API keys).</p>
        <div class="grid-2">
          <label class="field">Contraseña (&ge;8)<input type="password" id="bk-pass" autocomplete="new-password" /></label>
          <label class="field">Repetir<input type="password" id="bk-pass2" autocomplete="new-password" /></label>
        </div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary btn-sm" id="btn-bk-export">Descargar respaldo</button>
          <label class="btn btn-secondary btn-sm" style="cursor:pointer">Restaurar respaldo<input type="file" id="bk-file" accept=".json" style="display:none" /></label>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-bk-undo" style="display:none">Deshacer última restauración</button>
        </div>
      </div>""",
    PILOTO_SECTION,
    1,
)

# 3. Cargar core/ra-metrics-1.0.js
s = rep(
    s,
    '  <script src="./core/ra-ritmo-1.0.js"></script>',
    '  <script src="./core/ra-ritmo-1.0.js"></script>\n  <script src="./core/ra-metrics-1.0.js"></script>',
    1,
)

# 4. Registrar lanzamientos de apps en rememberLaunch si opt-in activo
s = rep(
    s,
    """      function rememberLaunch(id) {
        try { localStorage.setItem(K("last_app"), id); } catch {}
      }""",
    """      function rememberLaunch(id) {
        try { localStorage.setItem(K("last_app"), id); } catch {}
        try {
          if (window.RAMetrics && window.RAMetrics.isEnabled()) window.RAMetrics.recordApp(id);
        } catch {}
      }""",
    1,
)

# 5. Actualizar openSettings con refreshPilotoUi
s = rep(
    s,
    """        $("g-proxy-status").innerHTML = "";
        $("modal-settings").classList.add("open");
        if (scrollToBackup) setTimeout(() => $("sec-backup").scrollIntoView({ behavior: "smooth" }), 120);""",
    """        $("g-proxy-status").innerHTML = "";
        refreshPilotoUi(true);
        $("modal-settings").classList.add("open");
        if (scrollToBackup) setTimeout(() => $("sec-backup").scrollIntoView({ behavior: "smooth" }), 120);""",
    1,
)

# 6. Excluir scribe_audio en respaldos
s = rep(
    s,
    'function bkSensitive(k) { return k.indexOf("token") !== -1 || k.indexOf("apikey") !== -1; }',
    'function bkSensitive(k) { return k.indexOf("token") !== -1 || k.indexOf("apikey") !== -1 || k.indexOf("scribe_audio") !== -1; }',
    1,
)
s = rep(
    s,
    'if (k && (k.startsWith(PREFIX) || k.startsWith("tyo_")) && !k.includes("token") && !k.includes("apikey")) {',
    'if (k && (k.startsWith(PREFIX) || k.startsWith("tyo_")) && !k.includes("token") && !k.includes("apikey") && !k.includes("scribe_audio")) {',
    1,
)

# 7. Lógica de Piloto Modo A dentro del Hub antes de PWA Install & SW
PILOTO_JS = """      /* ---------- Piloto cerrado Modo A (core/ra-metrics-1.0.js) ---------- */
      let pilotoPreviewJson = "";
      function refreshPilotoUi(hidePreview) {
        const M = window.RAMetrics;
        if (!M) return;
        const on = M.isEnabled();
        if ($("piloto-optin")) $("piloto-optin").checked = on;
        const sum = M.buildSummary();
        const totalAcc = Object.keys(sum.semanas).reduce((acc, wk) => acc + (sum.semanas[wk].acciones || 0), 0);
        if ($("piloto-stat")) {
          $("piloto-stat").textContent = on
            ? "Estado: activo · " + sum.semanas_activas + " semana(s) activa(s) de " + sum.semanas_totales + " · " + totalAcc + " acciones registradas."
            : "Estado: apagado por defecto (no registra nada hasta activar la casilla).";
        }
        const curWeek = M.isoWeek();
        const fbCur = (sum.feedback || []).find((x) => x.semana === curWeek);
        if (hidePreview) {
          pilotoPreviewJson = "";
          if ($("piloto-preview-box")) {
            $("piloto-preview-box").style.display = "none";
            $("piloto-preview-box").textContent = "";
          }
          if ($("btn-piloto-copy")) $("btn-piloto-copy").disabled = true;
          if ($("btn-piloto-dl")) $("btn-piloto-dl").disabled = true;
          if ($("piloto-reset-confirm")) $("piloto-reset-confirm").style.display = "none";
          if (fbCur) {
            if ($("piloto-fb-min")) $("piloto-fb-min").value = String(fbCur.tiempo_min);
            if ($("piloto-fb-ok")) $("piloto-fb-ok").value = String(fbCur.notas_sin_error);
            if ($("piloto-fb-bugs")) $("piloto-fb-bugs").value = String(fbCur.bugs);
          }
        }
      }
      if ($("piloto-optin")) {
        $("piloto-optin").addEventListener("change", () => {
          if (!window.RAMetrics) return;
          const on = window.RAMetrics.setEnabled($("piloto-optin").checked);
          refreshPilotoUi(false);
          showToast(on ? "Contador local del piloto activado." : "Contador local del piloto desactivado.");
        });
      }
      if ($("btn-piloto-fb-save")) {
        $("btn-piloto-fb-save").addEventListener("click", () => {
          if (!window.RAMetrics) return;
          if (!window.RAMetrics.isEnabled()) {
            showToast("Activa primero el contador local del piloto.");
            return;
          }
          const ok = window.RAMetrics.recordFeedback({
            semana: window.RAMetrics.isoWeek(),
            tiempo_min: Number(($("piloto-fb-min") && $("piloto-fb-min").value) || 0),
            notas_sin_error: Number(($("piloto-fb-ok") && $("piloto-fb-ok").value) || 0),
            bugs: Number(($("piloto-fb-bugs") && $("piloto-fb-bugs").value) || 0)
          });
          refreshPilotoUi(false);
          showToast(ok ? "Resumen numérico semanal guardado en este dispositivo." : "No se pudo guardar el resumen.");
        });
      }
      if ($("btn-piloto-preview")) {
        $("btn-piloto-preview").addEventListener("click", () => {
          if (!window.RAMetrics) return;
          pilotoPreviewJson = JSON.stringify(window.RAMetrics.buildSummary(), null, 2);
          $("piloto-preview-box").textContent = pilotoPreviewJson;
          $("piloto-preview-box").style.display = "block";
          $("btn-piloto-copy").disabled = false;
          $("btn-piloto-dl").disabled = false;
        });
      }
      if ($("btn-piloto-copy")) {
        $("btn-piloto-copy").addEventListener("click", () => {
          if (!pilotoPreviewJson) { showToast("Abre primero la vista previa."); return; }
          copyTextOffline(pilotoPreviewJson, "Resumen del piloto copiado (sin datos de pacientes).");
        });
      }
      if ($("btn-piloto-dl")) {
        $("btn-piloto-dl").addEventListener("click", () => {
          if (!pilotoPreviewJson || !window.RAMetrics) { showToast("Abre primero la vista previa."); return; }
          const a = document.createElement("a");
          a.href = URL.createObjectURL(new Blob([pilotoPreviewJson], { type: "application/json" }));
          a.download = "resident-assist-piloto-" + window.RAMetrics.ymd() + ".json";
          a.click();
          showToast("Resumen del piloto descargado.");
        });
      }
      if ($("btn-piloto-reset")) {
        $("btn-piloto-reset").addEventListener("click", () => {
          $("piloto-reset-confirm").style.display = "block";
        });
      }
      if ($("btn-piloto-reset-cancel")) {
        $("btn-piloto-reset-cancel").addEventListener("click", () => {
          $("piloto-reset-confirm").style.display = "none";
        });
      }
      if ($("btn-piloto-reset-ok")) {
        $("btn-piloto-reset-ok").addEventListener("click", () => {
          if (!window.RAMetrics) return;
          window.RAMetrics.reset();
          refreshPilotoUi(true);
          showToast("Contadores locales del piloto reiniciados.");
        });
      }

      /* ---------- PWA Install & SW ---------- */"""

s = rep(s, "      /* ---------- PWA Install & SW ---------- */", PILOTO_JS, 1)

out = s.replace("\n", nl)
with io.open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(out)
print("OK Hub v0.20 parcheado.")
