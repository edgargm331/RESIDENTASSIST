# Parche reproducible Recetario v1.31: Consultorio Lite (agenda pública sin PII + importación cifrada + citaRef).
# Decisión: docs/DECISIONES-MEDICO.md fila 116 (rama fase2-e2ee, 9 dic 2026).
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML_PATH = os.path.join(ROOT, "apps", "receta", "index.html")
SW_PATH = os.path.join(ROOT, "apps", "receta", "sw.js")


def rep(src, old, new, expected=1):
    n = src.count(old)
    assert n == expected, f"Se esperaba {expected} coincidencia(s) y hubo {n}: {old[:90]!r}"
    return src.replace(old, new)


def patch_file(path, fn):
    with io.open(path, encoding="utf-8", newline="") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    s = fn(s)
    out = s.replace("\n", nl)
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(out)


def patch_sw(s):
    s = rep(
        s,
        "// sw.js — Service Worker Offline-First para Recetario v1.30 (residentassist.app/apps/receta/)",
        "// sw.js — Service Worker Offline-First para Recetario v1.31 (residentassist.app/apps/receta/)",
        1,
    )
    s = rep(
        s,
        'const CACHE_NAME = "receta-assist-v1.30";',
        'const CACHE_NAME = "receta-assist-v1.31";',
        1,
    )
    s = rep(
        s,
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-cie10-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
        'const OPTIONAL_ASSETS = ["./manifest.json", "./icon.svg", "../../core/ra-ds-1.0.css", "../../core/ra-ritmo-1.0.js", "../../core/ra-cie10-1.0.js", "../../core/ra-cloud-1.0.js", "../../fonts/crimson-pro.woff2", "../../fonts/commissioner.woff2"];',
        1,
    )
    return s


AGENDA_MODAL_OLD = """      <div class="pill-wrap" id="ag-view" role="group" aria-label="Vista de la agenda">
        <button type="button" class="pill active" data-view="dia">Día</button>
        <button type="button" class="pill" data-view="semana">Semana</button>
      </div>
      <div style="display:flex;align-items:center;gap:8px">
        <button type="button" class="icon-round" id="btn-ag-prev" aria-label="Anterior"><svg class="ic"><use href="#i-back"/></svg></button>
        <button type="button" class="btn btn-secondary btn-sm" id="btn-ag-today" style="flex:1">Hoy</button>
        <button type="button" class="icon-round" id="btn-ag-next" aria-label="Siguiente"><svg class="ic" style="transform:rotate(180deg)"><use href="#i-back"/></svg></button>
      </div>
      <strong id="ag-label" style="text-align:center"></strong>
      <div id="ag-alert"></div>
      <div id="ag-list" style="display:flex;flex-direction:column;gap:8px"></div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ag-new2"><svg class="ic"><use href="#i-plus"/></svg> Nueva cita</button>
        <button type="button" class="btn btn-secondary" id="btn-ag-cerrar">Cerrar</button>
      </div>"""

AGENDA_MODAL_NEW = """      <div class="pill-wrap" id="ag-view" role="group" aria-label="Vista de la agenda">
        <button type="button" class="pill active" data-view="dia">Día</button>
        <button type="button" class="pill" data-view="semana">Semana</button>
        <button type="button" class="pill" data-view="online">Citas en línea</button>
      </div>
      <div id="ag-local-pane" style="display:flex;flex-direction:column;gap:8px">
        <div style="display:flex;align-items:center;gap:8px">
          <button type="button" class="icon-round" id="btn-ag-prev" aria-label="Anterior"><svg class="ic"><use href="#i-back"/></svg></button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-ag-today" style="flex:1">Hoy</button>
          <button type="button" class="icon-round" id="btn-ag-next" aria-label="Siguiente"><svg class="ic" style="transform:rotate(180deg)"><use href="#i-back"/></svg></button>
        </div>
        <strong id="ag-label" style="text-align:center"></strong>
        <div id="ag-alert"></div>
        <div id="ag-list" style="display:flex;flex-direction:column;gap:8px"></div>
      </div>
      <div id="ag-cloud-panel" class="hidden" style="display:flex;flex-direction:column;gap:8px">
        <div class="alert warn"><strong>Consultorio Lite (Cero PII clínica en la nube):</strong> las reservas públicas solo guardan fecha, hora, alias y contacto; al importarlas pasan a tu agenda cifrada local.</div>
        <label class="mini-label" for="cl-rec-url">Servidor nube (URL HTTPS)</label>
        <input type="text" id="cl-rec-url" placeholder="https://residentassist-cloud.tudominio.workers.dev" />
        <div class="grid-2">
          <div><label class="mini-label" for="cl-rec-email">Correo Resident ID</label><input type="text" id="cl-rec-email" placeholder="medico@ejemplo.mx" /></div>
          <div><label class="mini-label" for="cl-rec-code">Código OTP</label><input type="text" id="cl-rec-code" maxlength="6" placeholder="123456" /></div>
        </div>
        <div class="btn-duo">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-otp">Enviar OTP</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-cl-rec-login">Conectar cuenta</button>
        </div>
        <div class="grid-2">
          <div><label class="mini-label" for="cl-rec-slug">Enlace público (?doc=)</label><input type="text" id="cl-rec-slug" maxlength="40" placeholder="dr-garcia-moroleon" /></div>
          <div><label class="mini-label" for="cl-rec-dur">Duración (min)</label><select id="cl-rec-dur"><option value="30">30 min</option><option value="20">20 min</option><option value="45">45 min</option><option value="60">60 min</option><option value="15">15 min</option></select></div>
        </div>
        <div class="grid-2">
          <div><label class="mini-label" for="cl-rec-nombre">Nombre visible</label><input type="text" id="cl-rec-nombre" maxlength="80" placeholder="Dr. ..." /></div>
          <div><label class="mini-label" for="cl-rec-ubic">Consultorio / ciudad</label><input type="text" id="cl-rec-ubic" maxlength="120" placeholder="Moroleón, Guanajuato" /></div>
        </div>
        <div class="btn-duo">
          <button type="button" class="btn btn-primary btn-sm" id="btn-cl-rec-save-prof">Publicar enlace</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-copy-link">Copiar enlace</button>
        </div>
        <div class="btn-duo">
          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-refresh">Actualizar solicitudes</button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-rec-purge">Purgar vencidas</button>
        </div>
        <div id="cl-rec-status"></div>
        <div id="cl-rec-bookings" style="display:flex;flex-direction:column;gap:8px"></div>
      </div>
      <div class="btn-duo">
        <button type="button" class="btn btn-primary" id="btn-ag-new2"><svg class="ic"><use href="#i-plus"/></svg> Nueva cita</button>
        <button type="button" class="btn btn-secondary" id="btn-ag-cerrar">Cerrar</button>
      </div>"""

ONLINE_JS = """      function renderAgendaModal() {
        if (!vaultDek) return;
        const hoy = fechaLocalStr();
        document.querySelectorAll("#ag-view .pill").forEach((b) => b.classList.toggle("active", b.dataset.view === agView));
        $("ag-count-badge").textContent = stateAgenda.items.length + " / " + MAX_CITAS;
        const isOnline = agView === "online";
        if ($("ag-local-pane")) $("ag-local-pane").classList.toggle("hidden", isOnline);
        if ($("ag-cloud-panel")) $("ag-cloud-panel").classList.toggle("hidden", !isOnline);
        if (isOnline) {
          if ($("cl-rec-url") && !$("cl-rec-url").value) {
            try { $("cl-rec-url").value = localStorage.getItem(MK("cloud_url")) || ""; } catch (_) {}
          }
          if ($("cl-rec-nombre") && !$("cl-rec-nombre").value) {
            const med = readMedico();
            if (med && med.nombre) $("cl-rec-nombre").value = med.nombre;
          }
          return;
        }
        const host = $("ag-list");"""

CLOUD_PANEL_JS = """      $("btn-ag-today").addEventListener("click", () => { agDate = fechaLocalStr(); renderAgendaModal(); });

      /* v1.31 · Consultorio Lite: recepción de citas en línea hacia agenda cifrada */
      let cloudRecClient = (window.RACloud && typeof window.RACloud.createClient === "function")
        ? window.RACloud.createClient({})
        : null;
      let cloudRecBookings = [];
      function ensureRecCloudUrl() {
        if (!cloudRecClient) throw new Error("Módulo RACloud no cargado.");
        const u = ($("cl-rec-url") && $("cl-rec-url").value.trim()) || "";
        if (!u) throw new Error("Ingresa la URL del servidor nube.");
        cloudRecClient.setBaseUrl(u);
        return u;
      }
      function setRecCloudMsg(msg, kind) {
        if (!$("cl-rec-status")) return;
        $("cl-rec-status").innerHTML = msg ? '<div class="alert ' + (kind || "") + '">' + esc(msg) + "</div>" : "";
      }
      function renderCloudBookingsList() {
        const host = $("cl-rec-bookings");
        if (!host) return;
        if (!cloudRecBookings.length) {
          host.innerHTML = '<p class="muted">Sin solicitudes públicas pendientes.</p>';
          return;
        }
        host.innerHTML = "";
        cloudRecBookings.forEach((b) => {
          const item = document.createElement("div");
          item.className = "list-item";
          const already = b.status === "importada";
          item.innerHTML = `<div class="sec-head"><strong class="tabular">${esc(b.fecha)} · ${esc(b.hora)}</strong><span class="badge ${already ? "ok" : "gold"}">${esc(b.status)}</span></div>
            <div>${esc(b.patientLabel)} · <span class="tabular">${esc(b.citaRef)}</span></div>
            <div class="muted">${esc(b.contactChannel)}${b.contactValue ? " · " + esc(b.contactValue) : ""}</div>`;
          if (!already && b.status !== "cancelada") {
            const btn = document.createElement("button");
            btn.type = "button";
            btn.className = "btn btn-primary btn-sm";
            btn.setAttribute("data-cl-import", b.id);
            btn.textContent = "Importar a mi agenda cifrada";
            item.appendChild(btn);
          }
          host.appendChild(item);
        });
      }
      async function refreshCloudBookings() {
        ensureRecCloudUrl();
        const r = await cloudRecClient.listBookings();
        cloudRecBookings = (r && r.bookings) || [];
        renderCloudBookingsList();
      }
      if ($("btn-cl-rec-otp")) {
        $("btn-cl-rec-otp").addEventListener("click", async () => {
          try {
            ensureRecCloudUrl();
            await cloudRecClient.loginStart($("cl-rec-email").value.trim());
            setRecCloudMsg("OTP enviado a " + $("cl-rec-email").value.trim() + ".", "ok");
          } catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }
      if ($("btn-cl-rec-login")) {
        $("btn-cl-rec-login").addEventListener("click", async () => {
          try {
            ensureRecCloudUrl();
            await cloudRecClient.loginVerify($("cl-rec-email").value.trim(), $("cl-rec-code").value.trim(), "");
            const pRes = await cloudRecClient.getConsultorioProfile();
            if (pRes && pRes.profile) {
              $("cl-rec-slug").value = pRes.profile.slug || "";
              $("cl-rec-nombre").value = pRes.profile.displayName || "";
              $("cl-rec-ubic").value = pRes.profile.locationText || "";
              $("cl-rec-dur").value = String(pRes.profile.slotMinutes || 30);
            }
            await refreshCloudBookings();
            setRecCloudMsg("Conectado a Consultorio Lite.", "ok");
          } catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }
      if ($("btn-cl-rec-save-prof")) {
        $("btn-cl-rec-save-prof").addEventListener("click", async () => {
          try {
            ensureRecCloudUrl();
            const r = await cloudRecClient.saveConsultorioProfile({
              slug: $("cl-rec-slug").value.trim().toLowerCase(),
              displayName: $("cl-rec-nombre").value.trim(),
              specialty: "Medicina General",
              locationText: $("cl-rec-ubic").value.trim(),
              slotMinutes: Number($("cl-rec-dur").value) || 30,
              workDays: [1, 2, 3, 4, 5],
              startHour: "09:00",
              endHour: "18:00",
              active: true
            });
            setRecCloudMsg("Enlace público activo: ?doc=" + r.profile.slug, "ok");
          } catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }
      if ($("btn-cl-rec-copy-link")) {
        $("btn-cl-rec-copy-link").addEventListener("click", () => {
          const slug = ($("cl-rec-slug") && $("cl-rec-slug").value.trim().toLowerCase()) || "";
          if (!slug) { setRecCloudMsg("Captura primero el slug público.", "danger"); return; }
          const apiU = ($("cl-rec-url") && $("cl-rec-url").value.trim()) || "";
          const base = new URL("../../citas/?doc=" + encodeURIComponent(slug) + (apiU ? "&api=" + encodeURIComponent(apiU) : ""), window.location.href).href;
          if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(base).catch(() => {});
          setRecCloudMsg("Enlace: " + base, "ok");
        });
      }
      if ($("btn-cl-rec-refresh")) {
        $("btn-cl-rec-refresh").addEventListener("click", async () => {
          try { await refreshCloudBookings(); setRecCloudMsg("Solicitudes actualizadas.", "ok"); }
          catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }
      if ($("btn-cl-rec-purge")) {
        $("btn-cl-rec-purge").addEventListener("click", async () => {
          try {
            ensureRecCloudUrl();
            const r = await cloudRecClient.purgeBookings();
            await refreshCloudBookings();
            setRecCloudMsg("Reservas vencidas purgadas: " + r.deleted + ".", "ok");
          } catch (e) { setRecCloudMsg(e.message, "danger"); }
        });
      }
      if ($("cl-rec-bookings")) {
        $("cl-rec-bookings").addEventListener("click", async (e) => {
          const btn = e.target.closest("[data-cl-import]");
          if (!btn) return;
          const id = btn.getAttribute("data-cl-import");
          const b = cloudRecBookings.find((x) => x.id === id);
          if (!b) return;
          try {
            await saveCita({
              fecha: b.fecha,
              hora: b.hora,
              duracion: b.duracion || 30,
              pacienteNombre: b.patientLabel,
              citaRef: b.citaRef,
              tipo: "primera",
              estado: "programada",
              motivo: "Cita en línea (" + b.citaRef + ")"
            });
            await cloudRecClient.updateBookingStatus(b.id, "importada");
            renderAgenda();
            await refreshCloudBookings();
            setRecCloudMsg("Cita " + b.citaRef + " guardada en tu agenda cifrada.", "ok");
          } catch (err) { setRecCloudMsg(err.message, "danger"); }
        });
      }"""

TESTS_138 = """        t("135. v1.30 Metocarbamol dispara aviso amarillo Beers en adulto ≥ 65 años y no en 40 años", () => {
          const m = [{ catId: "metocarbamol", gen: "Metocarbamol", freqH: 8, mgToma: 500 }];
          const mayor = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 70 }));
          const joven = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 40 }));
          return mayor.yellow.some((x) => /BEERS \\(Metocarbamol\\)/.test(x)) && !joven.yellow.some((x) => /BEERS/.test(x));
        });

        /* v1.31 · Consultorio Lite */
        t("136. v1.31 normalizeCita conserva citaRef opaco (Consultorio Lite)", () => {
          const c = normalizeCita({ fecha: "2026-12-14", hora: "10:00", pacienteNombre: "Ana", citaRef: "CITA-ABCD1234" });
          return c.citaRef === "CITA-ABCD1234" && c.fecha === "2026-12-14" && c.hora === "10:00";
        });

        await ta("137. v1.31 RACloud bloquea datos clínicos en reservas públicas antes de tocar red", async () => {
          if (!window.RACloud) return false;
          const cli = window.RACloud.createClient({ baseUrl: "https:" + "//cloud.residentassist.app" });
          let blocked = false;
          try {
            await cli.createPublicBooking("dr-demo", { fecha: "2026-12-14", hora: "10:00", patientLabel: "Ana", consentAccepted: true, diagnostico: "HTA" });
          } catch (_) { blocked = true; }
          return blocked && window.RACloud.hasForbiddenBookingData({ diagnostico: "HTA" }) === "diagnostico";
        });

        t("138. v1.31 nextAgendaState incorpora cita importada con citaRef opaco sin perder citas previas", () => {
          const prev = { items: [normalizeCita({ id: "c1", fecha: "2026-12-14", hora: "09:00", pacienteNombre: "Base" })] };
          const imp = normalizeCita({ fecha: "2026-12-14", hora: "10:30", pacienteNombre: "Paciente Online", citaRef: "CITA-99887766", estado: "programada" });
          const next = nextAgendaState(prev, imp);
          return next.items.length === 2 && next.items[1].citaRef === "CITA-99887766" && next.items[1].estado === "programada";
        });"""


def patch_html(s):
    s = rep(
        s,
        "connect-src 'self'; worker-src 'self';",
        "connect-src 'self' https: http://localhost:* http://127.0.0.1:*; worker-src 'self';",
        1,
    )
    s = rep(
        s,
        "    /* Recetario v1.30 · Expediente clínico completo, Gráficas vitales, Consentimiento NOM-004 y Recetario · Tema Base44 (Resident Assist, 100 % offline, sin IA) */",
        "    /* Recetario v1.31 · Consultorio Lite, Expediente clínico completo, Gráficas vitales, Consentimiento NOM-004 y Recetario · Tema Base44 (Resident Assist, offline-first, sin IA) */",
        1,
    )
    s = rep(s, '<h1>Recetario <span class="spec-pill">v1.30</span></h1>', '<h1>Recetario <span class="spec-pill">v1.31</span></h1>', 1)
    s = rep(s, "<h3>Autodiagnóstico determinístico (135 pruebas)</h3>", "<h3>Autodiagnóstico determinístico (138 pruebas)</h3>", 1)
    s = rep(s, AGENDA_MODAL_OLD, AGENDA_MODAL_NEW, 1)
    s = rep(
        s,
        '  <script src="../../core/ra-hc-1.0.js"></script>',
        '  <script src="../../core/ra-hc-1.0.js"></script>\n  <script src="../../core/ra-cloud-1.0.js"></script>',
        1,
    )
    s = rep(s, '      const VERSION = "1.30";', '      const VERSION = "1.31";', 1)
    s = rep(
        s,
        '          creada: typeof r.creada === "string" && r.creada ? r.creada : new Date().toISOString()',
        '          citaRef: typeof r.citaRef === "string" ? r.citaRef.trim().slice(0, 64) : "",\n          creada: typeof r.creada === "string" && r.creada ? r.creada : new Date().toISOString()',
        1,
    )
    s = rep(
        s,
        '<div class="muted">${esc(tipoLabel(c.tipo))}${c.motivo ? " · " + esc(c.motivo) : ""}</div>',
        '<div class="muted">${esc(tipoLabel(c.tipo))}${c.citaRef ? " · " + esc(c.citaRef) : ""}${c.motivo ? " · " + esc(c.motivo) : ""}</div>',
        1,
    )
    s = rep(
        s,
        """      function renderAgendaModal() {
        if (!vaultDek) return;
        const hoy = fechaLocalStr();
        document.querySelectorAll("#ag-view .pill").forEach((b) => b.classList.toggle("active", b.dataset.view === agView));
        $("ag-count-badge").textContent = stateAgenda.items.length + " / " + MAX_CITAS;
        const host = $("ag-list");""",
        ONLINE_JS,
        1,
    )
    s = rep(
        s,
        '      $("btn-ag-today").addEventListener("click", () => { agDate = fechaLocalStr(); renderAgendaModal(); });',
        CLOUD_PANEL_JS,
        1,
    )
    s = rep(
        s,
        """        t("135. v1.30 Metocarbamol dispara aviso amarillo Beers en adulto ≥ 65 años y no en 40 años", () => {
          const m = [{ catId: "metocarbamol", gen: "Metocarbamol", freqH: 8, mgToma: 500 }];
          const mayor = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 70 }));
          const joven = evalRecetaAlerts(m, normalizePaciente({ nombres: "A", apellidos: "B", edad: 40 }));
          return mayor.yellow.some((x) => /BEERS \\(Metocarbamol\\)/.test(x)) && !joven.yellow.some((x) => /BEERS/.test(x));
        });""",
        TESTS_138,
        1,
    )
    return s


if __name__ == "__main__":
    patch_file(SW_PATH, patch_sw)
    patch_file(HTML_PATH, patch_html)
    print("Recetario v1.31 aplicado en apps/receta/index.html y apps/receta/sw.js")
