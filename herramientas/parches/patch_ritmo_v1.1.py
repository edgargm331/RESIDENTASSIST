#!/usr/bin/env python3
"""
Parche reproducible: Ritmo v1.0 -> v1.1 (18 pruebas).
Integra core/ra-ritmo-1.0.js en Ritmo:
- Calendario mensual interactivo (#monthDialog) desde la barra semanal (#monthCalBtn).
- Banner de Guardia / Posguardia desde ra_v1_rol (#guardiaBanner) + indicadores G/P en semana.
- Recordatorios anticipados (5/15/30/60 min) y enlace directo a app de Resident Assist (#fRemind, #fAppLink).
- Integración en Casa: sincronizar Rol de guardias (30 d), exportar .ics, probar notificación y estado de planes de estudio.
- Autodiagnóstico ampliado de 12 a 18 pruebas.
"""
from pathlib import Path

ROOT = Path(r"C:\Users\52445\residentassist\apps\ritmo")


def rep(src: str, old: str, new: str, label: str) -> str:
    n = src.count(old)
    assert n == 1, f"[{label}] se esperaba 1 coincidencia, hay {n}"
    return src.replace(old, new, 1)


EXTRA_CSS = """

/* ---------- v1.1 Integración Resident Assist (Guardia, Mes, Recordatorios) ---------- */
.month-cal-btn {
  flex: none;
  height: 34px;
  padding: 0 10px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--card);
  color: var(--fg);
  font-family: var(--font-display);
  font-size: 11.5px;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  cursor: pointer;
}
.month-cal-btn .ic { width: 14px; height: 14px; }
.wd-rol {
  display: inline-block;
  margin-top: 2px;
  font-size: 9px;
  font-weight: 800;
  letter-spacing: 0.04em;
  line-height: 1;
  padding: 2px 4px;
  border-radius: 5px;
}
.wd-rol.g { background: var(--destructive-soft); color: var(--destructive); }
.wd-rol.p { background: color-mix(in srgb, var(--primary) 16%, transparent); color: var(--primary); }
.guardia-banner {
  margin-bottom: 12px;
  padding: 12px 14px;
  border-radius: 18px;
  background: var(--card);
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  flex-wrap: wrap;
}
.guardia-banner.is-guardia {
  border-color: color-mix(in srgb, var(--destructive) 42%, transparent);
  background: color-mix(in srgb, var(--destructive-soft) 55%, var(--card));
}
.guardia-banner.is-posguardia {
  border-color: color-mix(in srgb, var(--primary) 42%, transparent);
  background: color-mix(in srgb, var(--primary) 8%, var(--card));
}
.guardia-banner-copy b { display: block; font-size: 13.5px; font-weight: 700; }
.guardia-banner-copy small { display: block; font-size: 11.5px; color: var(--muted-fg); margin-top: 2px; }
.act-app-link {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  margin-top: 6px;
  padding: 4px 10px;
  border-radius: 999px;
  background: color-mix(in srgb, var(--primary) 14%, transparent);
  color: var(--primary);
  font-size: 11.5px;
  font-weight: 700;
  text-decoration: none;
}
.act-rem-pill {
  font-size: 11px;
  font-weight: 700;
  color: var(--primary);
}
.month-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.month-title {
  font-family: var(--font-display);
  font-size: 16px;
  font-weight: 800;
  text-transform: capitalize;
}
.month-grid-head, .month-grid {
  display: grid;
  grid-template-columns: repeat(7, minmax(0, 1fr));
  gap: 4px;
}
.month-grid-head span {
  text-align: center;
  font-size: 11px;
  font-weight: 700;
  color: var(--muted-fg);
  padding: 4px 0;
}
.m-cell {
  min-height: 46px;
  border-radius: 12px;
  border: 1px solid var(--border);
  background: var(--muted);
  color: var(--fg);
  padding: 4px 3px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
}
.m-cell.blank { opacity: 0.35; cursor: default; background: transparent; border-color: transparent; }
.m-cell.is-today { border-color: var(--primary); box-shadow: inset 0 0 0 1px var(--primary); }
.m-cell.is-sel { background: color-mix(in srgb, var(--primary) 18%, var(--card)); }
.m-cell.is-guardia { border-color: var(--destructive); }
.m-tags { display: flex; gap: 2px; align-items: center; min-height: 10px; }
.m-dot { width: 5px; height: 5px; border-radius: 50%; background: var(--primary); display: inline-block; }
.m-g { font-size: 9px; font-weight: 800; color: var(--destructive); }
"""


def main():
    # 1. sw.js
    sw_path = ROOT / "sw.js"
    sw = sw_path.read_text(encoding="utf-8")
    sw = rep(sw, "const CACHE = 'ritmo-v1.0';", "const CACHE = 'ritmo-v1.1';", "sw cache")
    sw = rep(
        sw,
        "'../../fonts/commissioner.woff2'",
        "'../../fonts/commissioner.woff2', '../../core/ra-ritmo-1.0.js'",
        "sw assets"
    )
    sw = rep(
        sw,
        "  e.waitUntil(clients.matchAll({ type: 'window' }).then(cs => cs[0] ? cs[0].focus() : clients.openWindow('./')));",
        "  var target = (e.notification && e.notification.data && e.notification.data.url) || './';\n  e.waitUntil(clients.matchAll({ type: 'window' }).then(cs => (cs[0] && cs[0].navigate ? cs[0].navigate(target).then(c => c.focus()) : clients.openWindow(target))));",
        "sw notificationclick"
    )
    sw_path.write_text(sw, encoding="utf-8")

    # 2. styles.css
    css_path = ROOT / "styles.css"
    css = css_path.read_text(encoding="utf-8")
    if "/* ---------- v1.1 Integración Resident Assist" not in css:
        css = css + EXTRA_CSS
        css_path.write_text(css, encoding="utf-8")

    # 3. index.html
    html_path = ROOT / "index.html"
    html = html_path.read_text(encoding="utf-8")

    html = rep(
        html,
        """        <button id="nextWeek" class="week-chevron" type="button" aria-label="Semana siguiente">
          <svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>
        </button>
      </div>""",
        """        <button id="nextWeek" class="week-chevron" type="button" aria-label="Semana siguiente">
          <svg viewBox="0 0 24 24" class="ic"><path d="M9 18l6-6-6-6"/></svg>
        </button>
        <button id="monthCalBtn" class="month-cal-btn" type="button" aria-label="Calendario mensual">
          <svg viewBox="0 0 24 24" class="ic"><rect x="3" y="4" width="18" height="18" rx="3"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
          <span>Mes</span>
        </button>
      </div>""",
        "monthCalBtn in weekBar"
    )

    html = rep(
        html,
        """    <section id="viewDay" class="view active">
      <div id="nowCard" class="now-card hidden"></div>""",
        """    <section id="viewDay" class="view active">
      <div id="guardiaBanner" class="guardia-banner hidden"></div>
      <div id="nowCard" class="now-card hidden"></div>""",
        "guardiaBanner in viewDay"
    )

    html = rep(
        html,
        """            <div class="settings-copy">
              <b>Ritmo v1.0</b>
              <small id="selftestCount">Autodiagnóstico (12 pruebas)</small>
            </div>""",
        """            <div class="settings-copy">
              <b>Ritmo v1.1</b>
              <small id="selftestCount">Autodiagnóstico (18 pruebas)</small>
            </div>""",
        "Casa Ritmo v1.1 selftest count"
    )

    html = rep(
        html,
        """          <div class="settings-row">
            <div class="settings-copy">
              <b>Notificaciones del navegador</b>
              <small id="notifStatusText">Te avisa cuando comienza un bloque</small>
            </div>
            <button id="notifBtn" class="btn-soft sm" type="button">Activar</button>
          </div>""",
        """          <div class="settings-row">
            <div class="settings-copy">
              <b>Notificaciones del navegador</b>
              <small id="notifStatusText">Te avisa antes y al iniciar cada bloque</small>
            </div>
            <div class="backup-btns">
              <button id="notifBtn" class="btn-soft sm" type="button">Activar</button>
              <button id="notifTestBtn" class="btn-soft sm" type="button">Probar aviso</button>
            </div>
          </div>
          <div class="settings-row">
            <div class="settings-copy">
              <b>Calendario Resident Assist y Guardias</b>
              <small id="raBridgeMeta">Sincroniza tu Rol de guardias, planes de estudio o exporta a Apple/Google Calendar (.ics).</small>
            </div>
            <div class="backup-btns">
              <button id="syncRolBtn" class="btn-soft sm" type="button">Sincronizar Rol (30 d)</button>
              <button id="exportIcsBtn" class="btn-soft sm" type="button">Exportar .ics</button>
            </div>
          </div>""",
        "Casa integration row"
    )

    html = rep(
        html,
        """    <div class="field-row">
      <label class="field">
        <span>Repetir</span>
        <select id="fRepeat" class="input-field">
          <option value="none">Solo este día</option>
          <option value="daily">Todos los días</option>
          <option value="weekdays">Lunes a viernes</option>
          <option value="weekly">Cada semana</option>
        </select>
      </label>
      <label class="field">
        <span>Escena al empezar</span>
        <select id="fScene" class="input-field"><option value="">Ninguna</option></select>
      </label>
    </div>""",
        """    <div class="field-row">
      <label class="field">
        <span>Repetir</span>
        <select id="fRepeat" class="input-field">
          <option value="none">Solo este día</option>
          <option value="daily">Todos los días</option>
          <option value="weekdays">Lunes a viernes</option>
          <option value="weekly">Cada semana</option>
        </select>
      </label>
      <label class="field">
        <span>Recordatorio</span>
        <select id="fRemind" class="input-field">
          <option value="0">Al iniciar</option>
          <option value="5">5 min antes</option>
          <option value="15" selected>15 min antes</option>
          <option value="30">30 min antes</option>
          <option value="60">1 hora antes</option>
        </select>
      </label>
    </div>
    <div class="field-row">
      <label class="field">
        <span>Escena al empezar</span>
        <select id="fScene" class="input-field"><option value="">Ninguna</option></select>
      </label>
      <label class="field">
        <span>Abrir app al tocar</span>
        <select id="fAppLink" class="input-field">
          <option value="">Ninguna</option>
          <option value="study">Resident Study</option>
          <option value="enarm">ENARM Assist</option>
          <option value="usmle">USMLE Assist</option>
          <option value="tyo">TyO Assist</option>
          <option value="mg">MG Assist</option>
          <option value="urg">Urg Assist</option>
          <option value="receta">Recetario</option>
          <option value="hub">Resident Assist (Hub)</option>
        </select>
      </label>
    </div>""",
        "actDialog remind + appLink"
    )

    html = rep(
        html,
        '<script src="app.js"></script>',
        """<!-- Dialog: Calendario mensual (v1.1) -->
<dialog id="monthDialog" class="modal">
  <div class="modal-form">
    <div class="modal-handle" aria-hidden="true"></div>
    <div class="modal-head">
      <h3>Calendario mensual</h3>
      <button type="button" id="closeMonth" class="icon-circle sm" aria-label="Cerrar">
        <svg viewBox="0 0 24 24" class="ic"><path d="M18 6L6 18M6 6l12 12"/></svg>
      </button>
    </div>
    <div class="month-nav">
      <button type="button" id="prevMonthBtn" class="btn-soft sm">&larr; Ant.</button>
      <div id="monthTitle" class="month-title">--</div>
      <button type="button" id="nextMonthBtn" class="btn-soft sm">Sig. &rarr;</button>
    </div>
    <div class="month-grid-head"><span>L</span><span>M</span><span>X</span><span>J</span><span>V</span><span>S</span><span>D</span></div>
    <div id="monthGrid" class="month-grid"></div>
    <p id="monthLegend" class="switch-sub">G = Guardia (rol compartido) · punto morado = bloques del día.</p>
    <div class="modal-foot">
      <button type="button" id="monthSyncRolBtn" class="btn-soft sm">Sincronizar Rol</button>
      <button type="button" id="monthIcsBtn" class="btn-primary sm">Exportar mes (.ics)</button>
    </div>
  </div>
</dialog>

<script src="../../core/ra-ritmo-1.0.js"></script>
<script src="app.js"></script>""",
        "monthDialog + ra-ritmo-1.0.js script"
    )
    html_path.write_text(html, encoding="utf-8")

    # 4. app.js
    js_path = ROOT / "app.js"
    js = js_path.read_text(encoding="utf-8")

    js = rep(
        js,
        "// Ritmo v1.0 — integrado a Resident Assist (residentassist.app/apps/ritmo/), diseño propio\nconst $ = s => document.querySelector(s);\n\nconst RITMO_CFG = { version: '1.0', cacheName: 'ritmo-v1.0' };",
        "// Ritmo v1.1 — integrado a Resident Assist (residentassist.app/apps/ritmo/), diseño propio\nconst $ = s => document.querySelector(s);\n\nconst RITMO_CFG = { version: '1.1', cacheName: 'ritmo-v1.1' };\nconst RAR = (window.RARitmo && /^1\\./.test(window.RARitmo.version)) ? window.RARitmo : null;",
        "RITMO_CFG v1.1 + RAR"
    )

    js = rep(
        js,
        """function renderWeekStrip() {
  const start = startOfWeek(currentDay);
  let html = '';
  for (let i = 0; i < 7; i++) {
    const ds = addDays(start, i);
    const active = ds === currentDay;
    const today = isToday(ds);
    const items = dayActs(ds);
    const dots = items.slice(0, 3).map(a => `<i style="background:${a.color || DEFAULT_COLOR}"></i>`).join('');
    html += `<button type="button" class="wday ${active ? 'active' : ''} ${today ? 'today' : ''}" data-day="${ds}" aria-current="${active ? 'date' : 'false'}">
      <span class="wd-dow">${dowLetter(ds)}</span>
      <span class="wd-num">${parseYmd(ds).getDate()}</span>
      <span class="wd-dots">${dots}</span>
    </button>`;
  }
  $('#weekStrip').innerHTML = html;
}""",
        """function getGuardiaStatus(ds) {
  return RAR ? RAR.guardiaState(ds) : { status: 'libre', rol: null, nextDate: '', daysUntil: null };
}

function renderGuardiaBanner() {
  const el = $('#guardiaBanner');
  if (!el) return;
  const gs = getGuardiaStatus(currentDay);
  if (!gs.rol) { el.classList.add('hidden'); return; }
  el.classList.remove('hidden', 'is-guardia', 'is-posguardia');
  if (gs.status === 'guardia') {
    el.classList.add('is-guardia');
    el.innerHTML = `<div class="guardia-banner-copy"><b>🏥 Hoy guardia · ${esc(gs.rol.nombre)} (${esc(gs.rol.horario)})</b><small>Rol compartido cada ${gs.rol.cada} días · aplica tu plantilla rápida si aún no cargas bloques.</small></div><button type="button" class="btn-soft sm" data-apply-guardia="tpl-guardia">Aplicar rutina</button>`;
  } else if (gs.status === 'posguardia') {
    el.classList.add('is-posguardia');
    el.innerHTML = `<div class="guardia-banner-copy"><b>😴 Día de posguardia · recuperación</b><small>Próxima guardia: ${esc(longDate(gs.nextDate))} (en ${gs.daysUntil} d).</small></div><button type="button" class="btn-soft sm" data-apply-guardia="tpl-posguardia">Rutina posguardia</button>`;
  } else {
    el.innerHTML = `<div class="guardia-banner-copy"><b>Rol: ${esc(gs.rol.nombre)}</b><small>Próxima guardia el ${esc(longDate(gs.nextDate))} (${gs.daysUntil === 1 ? 'mañana' : 'en ' + gs.daysUntil + ' d'}).</small></div><button type="button" class="btn-soft sm" id="quickSyncRolBtn">Sincronizar 30 d</button>`;
  }
}

function renderWeekStrip() {
  const start = startOfWeek(currentDay);
  let html = '';
  for (let i = 0; i < 7; i++) {
    const ds = addDays(start, i);
    const active = ds === currentDay;
    const today = isToday(ds);
    const items = dayActs(ds);
    const gs = getGuardiaStatus(ds);
    const rolTag = gs.status === 'guardia' ? '<span class="wd-rol g">G</span>' : gs.status === 'posguardia' ? '<span class="wd-rol p">P</span>' : '';
    const dots = items.slice(0, 3).map(a => `<i style="background:${a.color || DEFAULT_COLOR}"></i>`).join('');
    html += `<button type="button" class="wday ${active ? 'active' : ''} ${today ? 'today' : ''}" data-day="${ds}" aria-current="${active ? 'date' : 'false'}">
      <span class="wd-dow">${dowLetter(ds)}</span>
      <span class="wd-num">${parseYmd(ds).getDate()}</span>
      ${rolTag}
      <span class="wd-dots">${dots}</span>
    </button>`;
  }
  $('#weekStrip').innerHTML = html;
}""",
        "guardiaBanner + weekStrip G/P"
    )

    js = rep(
        js,
        """            ${sc ? `<span class="meta-dot"></span><span class="act-meta-item">${esc(sc.emoji)} ${esc(sc.name)}</span>` : ''}
          </span>
        </span>
      </button>""",
        """            ${Number(a.remindMin) > 0 ? `<span class="meta-dot"></span><span class="act-rem-pill">🔔 -${Number(a.remindMin)}m</span>` : ''}
            ${sc ? `<span class="meta-dot"></span><span class="act-meta-item">${esc(sc.emoji)} ${esc(sc.name)}</span>` : ''}
          </span>
          ${a.sourceHref ? `<a class="act-app-link" href="${esc(a.sourceHref)}" data-app-href="${esc(a.sourceHref)}">Abrir en ${esc(a.sourceLabel || a.sourceApp || 'App')} →</a>` : ''}
        </span>
      </button>""",
        "activityRowHTML remindMin + app link"
    )

    js = rep(
        js,
        """  renderHeader(doneRows.length, rows.length);
  renderWeekStrip();
  renderNowCard(head, nm);""",
        """  renderHeader(doneRows.length, rows.length);
  renderWeekStrip();
  renderGuardiaBanner();
  renderNowCard(head, nm);""",
        "renderDay calls renderGuardiaBanner"
    )

    js = rep(
        js,
        """  updateNotifUI();
}""",
        """  updateNotifUI();
  const metaEl = $('#raBridgeMeta');
  if (metaEl && RAR) {
    const gs = getGuardiaStatus(todayYmd());
    const sm = RAR.getStudyMeta();
    const apps = Object.keys(sm).map(k => sm[k].label + ' (' + sm[k].count + ')');
    metaEl.textContent = (gs.rol ? 'Rol activo: ' + gs.rol.nombre + ' c/' + gs.rol.cada + 'd' : 'Sin rol guardado') +
      (apps.length ? ' · Planes: ' + apps.join(', ') : ' · Sin planes sincronizados aún');
  }
}""",
        "renderCasa bridge meta"
    )

    js = rep(
        js,
        """async function notify(title, body) {
  if (!('Notification' in window) || Notification.permission !== 'granted') { toast(title); return; }
  const reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration();
  if (reg) reg.showNotification(title, { body, icon: 'icon-192.png', badge: 'icon-192.png' });
  else new Notification(title, { body });
}""",
        """async function notify(title, body, url) {
  if (!('Notification' in window) || Notification.permission !== 'granted') { toast(title); return; }
  const reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration();
  const opts = { body, icon: 'icon-192.png', badge: 'icon-192.png', data: { url: url || './' } };
  if (reg) reg.showNotification(title, opts);
  else new Notification(title, { body });
}""",
        "notify with url"
    )

    js = rep(
        js,
        """  $('#fRepeat').value = a ? (a.repeat || 'none') : 'none';
  $('#fSteps').value = a ? (a.steps || []).join('\\n') : '';""",
        """  $('#fRepeat').value = a ? (a.repeat || 'none') : 'none';
  if ($('#fRemind')) $('#fRemind').value = String(a && a.remindMin != null ? a.remindMin : 15);
  if ($('#fAppLink')) $('#fAppLink').value = (a && a.sourceApp) ? a.sourceApp : '';
  $('#fSteps').value = a ? (a.steps || []).join('\\n') : '';""",
        "openActDialog fRemind + fAppLink"
    )

    js = rep(
        js,
        """    repeat: $('#fRepeat').value,
    steps: $('#fSteps').value.split('\\n').map(s => s.trim()).filter(Boolean),
    scene: $('#fScene').value
  };
  if (editingActId) {""",
        """    repeat: $('#fRepeat').value,
    remindMin: $('#fRemind') ? Number($('#fRemind').value) || 0 : 0,
    steps: $('#fSteps').value.split('\\n').map(s => s.trim()).filter(Boolean),
    scene: $('#fScene').value
  };
  const appId = $('#fAppLink') ? $('#fAppLink').value : '';
  const appInfo = (RAR && RAR.APP_CATALOG.find(x => x.id === appId)) || null;
  if (appInfo) {
    data.sourceApp = appInfo.id;
    data.sourceLabel = appInfo.label;
    data.sourceHref = appInfo.href;
  } else {
    data.sourceApp = '';
    data.sourceLabel = '';
    data.sourceHref = '';
  }
  if (editingActId) {""",
        "actForm submit fRemind + fAppLink"
    )

    js = rep(
        js,
        """$('#daySections').addEventListener('click', e => {
  const f = e.target.closest('[data-focus]');""",
        """$('#daySections').addEventListener('click', e => {
  if (e.target.closest('.act-app-link')) return;
  const f = e.target.closest('[data-focus]');""",
        "daySections preserve app link navigation"
    )

    js = rep(
        js,
        """// ---------- Reloj: notificaciones + escenas automáticas ----------
function tick() {
  const t = todayYmd();
  const nm = minutesNow();
  dayActs(t).forEach(a => {
    if (a.anytime || !a.start) return;
    const s = minutesFromTime(a.start);
    const k = markKey(a, t);
    if (s !== null && nm >= s && nm - s <= 2 && !fired[k]) {
      fired[k] = 1;
      save();
      notify(`${a.emoji} ${a.title}`, `Comienza ahora · ${formatDuration(a.dur)}`);
      const sc = scenes.find(x => x.id === a.scene);
      if (sc && sc.url) triggerScene(sc);
    }
  });
  if (activeView === 'viewDay' && isToday(currentDay) && !document.querySelector('dialog[open]') && !focusActId) {
    renderDay();
  }
}""",
        """// ---------- Calendario mensual interactivo + Guardia actions (v1.1) ----------
let monthCursor = todayYmd().slice(0, 7); // YYYY-MM

function renderMonthCalendar(ym) {
  ym = ym || monthCursor;
  monthCursor = ym;
  const [yr, mo] = ym.split('-').map(Number);
  const first = new Date(yr, mo - 1, 1);
  const lastDay = new Date(yr, mo, 0).getDate();
  const lead = (first.getDay() + 6) % 7;
  if ($('#monthTitle')) $('#monthTitle').textContent = first.toLocaleDateString('es', { month: 'long', year: 'numeric' });
  const t = todayYmd();
  let cells = '';
  for (let b = 0; b < lead; b++) cells += '<div class="m-cell blank"></div>';
  for (let d = 1; d <= lastDay; d++) {
    const ds = `${yr}-${pad(mo)}-${pad(d)}`;
    const list = dayActs(ds);
    const gs = getGuardiaStatus(ds);
    const gMark = gs.status === 'guardia' ? '<span class="m-g">G</span>' : gs.status === 'posguardia' ? '<span class="m-g">P</span>' : '';
    const dot = list.length ? `<span class="m-dot" title="${list.length} bloques"></span>` : '';
    cells += `<button type="button" class="m-cell ${ds === t ? 'is-today' : ''} ${ds === currentDay ? 'is-sel' : ''} ${gs.status === 'guardia' ? 'is-guardia' : ''}" data-pick-day="${ds}"><span>${d}</span><span class="m-tags">${gMark}${dot}</span></button>`;
  }
  if ($('#monthGrid')) $('#monthGrid').innerHTML = cells;
}

if ($('#monthCalBtn')) {
  $('#monthCalBtn').onclick = () => {
    monthCursor = currentDay.slice(0, 7);
    renderMonthCalendar(monthCursor);
    $('#monthDialog').showModal();
  };
}
if ($('#closeMonth')) $('#closeMonth').onclick = () => $('#monthDialog').close();
if ($('#prevMonthBtn')) $('#prevMonthBtn').onclick = () => {
  const [yr, mo] = monthCursor.split('-').map(Number);
  const d = new Date(yr, mo - 2, 1);
  renderMonthCalendar(`${d.getFullYear()}-${pad(d.getMonth() + 1)}`);
};
if ($('#nextMonthBtn')) $('#nextMonthBtn').onclick = () => {
  const [yr, mo] = monthCursor.split('-').map(Number);
  const d = new Date(yr, mo, 1);
  renderMonthCalendar(`${d.getFullYear()}-${pad(d.getMonth() + 1)}`);
};
if ($('#monthGrid')) $('#monthGrid').addEventListener('click', e => {
  const btn = e.target.closest('[data-pick-day]');
  if (!btn) return;
  currentDay = btn.dataset.pickDay;
  $('#monthDialog').close();
  renderDay();
});
if ($('#monthSyncRolBtn')) $('#monthSyncRolBtn').onclick = () => {
  if (!RAR) return;
  const r = RAR.syncRolToRitmo(30);
  if (!r.ok) { toast('Configura tu Rol de guardias en un Assist primero'); return; }
  acts = store.get('acts', acts);
  renderMonthCalendar(monthCursor);
  renderDay();
  toast(`Rol sincronizado (${r.count} bloques en 30 d)`);
};
if ($('#monthIcsBtn')) $('#monthIcsBtn').onclick = () => {
  if (!RAR) return;
  const monthPrefix = monthCursor + '-';
  const [yr, mo] = monthCursor.split('-').map(Number);
  const lastDay = new Date(yr, mo, 0).getDate();
  const evs = [];
  for (let d = 1; d <= lastDay; d++) {
    const ds = `${monthPrefix}${pad(d)}`;
    dayActs(ds).forEach(a => evs.push({ ...a, date: ds }));
  }
  if (!evs.length) { toast('No hay actividades en este mes'); return; }
  RAR.downloadICS(evs, `ritmo-${monthCursor}.ics`, `Ritmo ${monthCursor}`);
  toast(`Calendario ${monthCursor}.ics descargado`);
};

if ($('#guardiaBanner')) $('#guardiaBanner').addEventListener('click', e => {
  const tplBtn = e.target.closest('[data-apply-guardia]');
  if (tplBtn) {
    const tpl = templates.find(x => x.id === tplBtn.dataset.applyGuardia);
    if (!tpl) return;
    tpl.items.forEach(it => acts.push({ id: uid(), date: currentDay, repeat: 'none', remindMin: 15, ...it, steps: [...(it.steps || [])] }));
    save();
    renderDay();
    toast(`Rutina "${tpl.name}" aplicada a ${longDate(currentDay)}`);
    return;
  }
  if (e.target.closest('#quickSyncRolBtn') && RAR) {
    const r = RAR.syncRolToRitmo(30);
    if (r.ok) { acts = store.get('acts', acts); renderDay(); toast(`Rol sincronizado (${r.count} bloques)`); }
  }
});

if ($('#syncRolBtn')) $('#syncRolBtn').onclick = () => {
  if (!RAR) return;
  const r = RAR.syncRolToRitmo(30);
  if (!r.ok) { toast('Guarda tu Rol de guardias en un Assist primero'); return; }
  acts = store.get('acts', acts);
  renderCasa();
  toast(`Rol sincronizado a Ritmo (${r.count} bloques)`);
};
if ($('#exportIcsBtn')) $('#exportIcsBtn').onclick = () => {
  if (!RAR) return;
  const t = todayYmd();
  const evs = acts.filter(a => a && (a.date >= t || (a.repeat && a.repeat !== 'none')));
  if (!evs.length) { toast('No hay bloques para exportar'); return; }
  RAR.downloadICS(evs, `ritmo-${t}.ics`, 'Ritmo · Resident Assist');
  toast(`Exportado .ics (${evs.length} bloques)`);
};
if ($('#notifTestBtn')) $('#notifTestBtn').onclick = () => {
  notify('🔔 Prueba de aviso · Ritmo', 'Así se verán tus recordatorios anticipados.', './');
};

// ---------- Reloj: recordatorios anticipados, notificaciones y escenas (v1.1) ----------
function checkRemindersFor(nowDate) {
  const now = nowDate instanceof Date ? nowDate : new Date();
  const t = toYmd(now);
  const nm = now.getHours() * 60 + now.getMinutes();
  const out = [];
  dayActs(t).forEach(a => {
    if (a.anytime || !a.start || marks[markKey(a, t)]) return;
    const s = minutesFromTime(a.start);
    if (s === null) return;
    const rm = Number(a.remindMin) || 0;
    const preK = `pre|${a.id}|${t}`;
    if (rm > 0 && nm >= s - rm && nm < s && !fired[preK]) {
      fired[preK] = 1;
      out.push({ kind: 'pre', title: `${a.emoji} ${a.title}`, body: `En ${Math.max(1, s - nm)} min (${a.start})`, act: a });
    }
    const k = markKey(a, t);
    if (nm >= s && nm - s <= 2 && !fired[k]) {
      fired[k] = 1;
      out.push({ kind: 'start', title: `${a.emoji} ${a.title}`, body: `Comienza ahora · ${formatDuration(a.dur)}`, act: a });
    }
  });
  if (out.length) save();
  return out;
}

function tick() {
  checkRemindersFor(new Date()).forEach(ev => {
    notify(ev.title, ev.body, ev.act.sourceHref || './');
    if (ev.kind === 'start') {
      const sc = scenes.find(x => x.id === ev.act.scene);
      if (sc && sc.url) triggerScene(sc);
    }
  });
  if (activeView === 'viewDay' && isToday(currentDay) && !document.querySelector('dialog[open]') && !focusActId) {
    renderDay();
  }
}""",
        "v1.1 month calendar + checkRemindersFor + tick"
    )

    js = rep(
        js,
        "// ---------- Autodiagnóstico determinístico (12 pruebas) ----------",
        "// ---------- Autodiagnóstico determinístico (18 pruebas) ----------",
        "selftest header"
    )

    js = rep(
        js,
        "  t('01. RITMO_CFG.cacheName === \"ritmo-v1.0\"', () => RITMO_CFG.cacheName === 'ritmo-v1.0' && RITMO_CFG.version === '1.0');",
        "  t('01. RITMO_CFG.cacheName === \"ritmo-v1.1\"', () => RITMO_CFG.cacheName === 'ritmo-v1.1' && RITMO_CFG.version === '1.1');",
        "selftest 01"
    )

    old_t12 = """  t('12. Progreso de checklist (pasos hechos / totales)', () => {
    const a = { id: 'a3', steps: ['uno', 'dos', 'tres'] };
    const ds = '2026-12-01';
    const localMarks = {};
    localMarks[markKey(a, ds, 0)] = 1;
    localMarks[markKey(a, ds, 2)] = 1;
    const doneSteps = a.steps.filter((_, i) => localMarks[markKey(a, ds, i)]).length;
    return doneSteps === 2 && a.steps.length === 3;
  });"""

    new_t12_to_18 = old_t12 + """

  t('13. Núcleo compartido RARitmo disponible (v1.x)', () => !!RAR && /^1\\./.test(RAR.version));

  t('14. Detecta guardia y posguardia desde ra_v1_rol', () => {
    const prev = localStorage.getItem('ra_v1_rol');
    localStorage.setItem('ra_v1_rol', JSON.stringify({ cada: 4, inicio: '2026-12-02', nombre: 'Test' }));
    const g = getGuardiaStatus('2026-12-06').status;
    const p = getGuardiaStatus('2026-12-07').status;
    const l = getGuardiaStatus('2026-12-08').status;
    if (prev === null) localStorage.removeItem('ra_v1_rol'); else localStorage.setItem('ra_v1_rol', prev);
    return g === 'guardia' && p === 'posguardia' && l === 'libre';
  });

  t('15. Recordatorio anticipado (remindMin) dispara una sola vez sin duplicar', () => {
    const snapshot = { acts, fired };
    acts = [{ id: '__pre_test', date: '2026-12-06', emoji: '📚', title: 'Prueba', start: '20:00', dur: 30, repeat: 'none', remindMin: 15 }];
    fired = {};
    const r1 = checkRemindersFor(new Date(2026, 11, 6, 19, 46, 0));
    const r2 = checkRemindersFor(new Date(2026, 11, 6, 19, 50, 0));
    acts = snapshot.acts; fired = snapshot.fired; save();
    return r1.length === 1 && r1[0].kind === 'pre' && r2.length === 0;
  });

  t('16. Calendario mensual renderiza celdas en #monthGrid y marca guardia', () => {
    const prev = localStorage.getItem('ra_v1_rol');
    localStorage.setItem('ra_v1_rol', JSON.stringify({ cada: 4, inicio: '2026-12-06', nombre: 'Mes' }));
    renderMonthCalendar('2026-12');
    const html = $('#monthGrid') ? $('#monthGrid').innerHTML : '';
    if (prev === null) localStorage.removeItem('ra_v1_rol'); else localStorage.setItem('ra_v1_rol', prev);
    return /data-pick-day="2026-12-06"/.test(html) && /is-guardia/.test(html);
  });

  t('17. Exportación .ics válida con VALARM para recordatorios', () => {
    const ics = RAR ? RAR.buildICS([{ date: '2026-12-06', start: '20:00', dur: 45, title: 'Repaso', remindMin: 15 }], 'Test') : '';
    return /BEGIN:VCALENDAR/.test(ics) && /TRIGGER:-PT15M/.test(ics) && /END:VCALENDAR/.test(ics);
  });

  t('18. Enlace cruzado sourceHref se renderiza seguro y sin claves legacy', () => {
    const cardHtml = activityRowHTML({ id: '__lnk', date: currentDay, emoji: '📚', title: 'Tema', start: '20:00', dur: 30, repeat: 'none', remindMin: 15, sourceLabel: 'Resident Study', sourceHref: '../study/' });
    const badKeys = Object.keys(localStorage).filter(k => k.startsWith('ritmo.') || k === 'ritmo-theme');
    return /href="\\.\\.\\/study\\/"/.test(cardHtml) && /🔔 -15m/.test(cardHtml) && badKeys.length === 0;
  });"""

    js = rep(js, old_t12, new_t12_to_18, "selftest 13-18")
    js_path.write_text(js, encoding="utf-8")

    print("OK: Ritmo actualizado a v1.1 (18 pruebas)")


if __name__ == "__main__":
    main()
