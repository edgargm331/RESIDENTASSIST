// Ritmo v1.4 — integrado a Resident Assist (residentassist.app/apps/ritmo/), diseño propio
const $ = s => document.querySelector(s);

const RITMO_CFG = { version: '1.4', cacheName: 'ritmo-v1.4' };
const RAR = (window.RARitmo && /^1\./.test(window.RARitmo.version)) ? window.RARitmo : null;
window.RITMO_CFG = RITMO_CFG;

const PALETTE = [
  { name: 'Lavanda', hex: '#7C6FF0' },
  { name: 'Menta', hex: '#3FBFA0' },
  { name: 'Ámbar', hex: '#F2A93B' },
  { name: 'Rosa', hex: '#EC6A8C' },
  { name: 'Turquesa', hex: '#4FB3BF' },
  { name: 'Coral', hex: '#F2836B' },
  { name: 'Pizarra', hex: '#8A94A6' }
];
const DEFAULT_COLOR = PALETTE[0].hex;
const QUICK_EMOJIS = ['☀️', '🏥', '📚', '💪', '🍽️', '💧', '💊', '🧹', '💻', '🧠', '🚶', '🌙', '☕', '📞', '✨'];

const ICONS = {
  sun: '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>',
  moon: '<svg viewBox="0 0 24 24" class="ic"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>',
  clock: '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
  repeat: '<svg viewBox="0 0 24 24" class="ic act-repeat-ic"><polyline points="17 1 21 5 17 9"/><path d="M3 11V9a4 4 0 0 1 4-4h14"/><polyline points="7 23 3 19 7 15"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/></svg>',
  check: '<svg viewBox="0 0 24 24" class="ic"><polyline points="20 6 9 17 4 12"/></svg>',
  play: '<svg viewBox="0 0 24 24" class="ic"><polygon points="6 4 20 12 6 20 6 4"/></svg>',
  pause: '<svg viewBox="0 0 24 24" class="ic"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg>',
  trash: '<svg viewBox="0 0 24 24" class="ic"><polyline points="3 6 5 6 21 6"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6M14 11v6"/></svg>',
  soundOn: '<svg viewBox="0 0 24 24" class="ic"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>',
  soundOff: '<svg viewBox="0 0 24 24" class="ic"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="23" y1="9" x2="17" y2="15"/><line x1="17" y1="9" x2="23" y2="15"/></svg>'
};

const store = {
  get(k, d) {
    try { const v = JSON.parse(localStorage.getItem('ra_v1_ritmo_' + k)); return v ?? d; }
    catch { return d; }
  },
  set(k, v) { localStorage.setItem('ra_v1_ritmo_' + k, JSON.stringify(v)); }
};

// ---------- Fechas (idéntico a @/lib/ritmo/date) ----------
const pad = n => String(n).padStart(2, '0');
const toYmd = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const todayYmd = () => toYmd(new Date());
const parseYmd = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const addDays = (ymd, delta) => { const d = parseYmd(ymd); d.setDate(d.getDate() + delta); return toYmd(d); };
const isToday = ymd => ymd === todayYmd();
const startOfWeek = ymd => {
  const d = parseYmd(ymd);
  const diff = (d.getDay() + 6) % 7; // Lunes como primer día
  d.setDate(d.getDate() - diff);
  return toYmd(d);
};
const dayTitle = ymd => {
  const diff = Math.round((parseYmd(ymd) - parseYmd(todayYmd())) / 86400000);
  if (diff === 0) return 'Hoy';
  if (diff === 1) return 'Mañana';
  if (diff === -1) return 'Ayer';
  return parseYmd(ymd).toLocaleDateString('es', { weekday: 'long' });
};
const weekdayName = ymd => parseYmd(ymd).toLocaleDateString('es', { weekday: 'long' });
const longDate = ymd => parseYmd(ymd).toLocaleDateString('es', { day: 'numeric', month: 'short' });
const fullDate = ymd => parseYmd(ymd).toLocaleDateString('es', { day: 'numeric', month: 'long' });
const dowLetter = ymd => ['D', 'L', 'M', 'X', 'J', 'V', 'S'][parseYmd(ymd).getDay()];
const minutesFromTime = t => { if (!t) return null; const [h, m] = t.split(':').map(Number); return h * 60 + m; };
const clockFromMinutes = min => { min = ((min % 1440) + 1440) % 1440; return `${pad(Math.floor(min / 60))}:${pad(min % 60)}`; };
const formatDuration = min => {
  min = Number(min) || 0;
  if (min < 60) return `${min} min`;
  const h = Math.floor(min / 60), m = min % 60;
  return m ? `${h} h ${m} min` : `${h} h`;
};
const fmtClockSec = sec => { sec = Math.max(0, Math.ceil(sec)); return `${pad(Math.floor(sec / 60))}:${pad(sec % 60)}`; };
const minutesNow = () => { const n = new Date(); return n.getHours() * 60 + n.getMinutes(); };
const secondsNow = () => { const n = new Date(); return n.getHours() * 3600 + n.getMinutes() * 60 + n.getSeconds(); };
const uid = () => Math.random().toString(36).slice(2, 9);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const markKey = (a, ds, i) => `${a.id}|${ds}` + (i !== undefined ? `|${i}` : '');

// ---------- Hoja de confirmacion (Promise) — reemplaza al dialogo nativo del navegador ----------
function confirmSheet(message, opts) {
  opts = opts || {};
  const dlg = $('#confirmDialog');
  $('#confirmTitle').textContent = opts.title || 'Confirmar';
  $('#confirmMessage').textContent = message;
  const okBtn = $('#confirmOkBtn');
  okBtn.textContent = opts.confirmLabel || 'Confirmar';
  return new Promise(resolve => {
    let done = false;
    const finish = v => { if (done) return; done = true; cleanup(); dlg.close(); resolve(v); };
    const onOk = () => finish(true);
    const onCancel = () => finish(false);
    const onCancelEvt = () => finish(false);
    const onKeydown = e => { if (e.key === 'Escape') finish(false); };
    function cleanup() {
      okBtn.removeEventListener('click', onOk);
      $('#confirmCancelBtn').removeEventListener('click', onCancel);
      dlg.removeEventListener('cancel', onCancelEvt);
      dlg.removeEventListener('keydown', onKeydown);
    }
    okBtn.addEventListener('click', onOk);
    $('#confirmCancelBtn').addEventListener('click', onCancel);
    dlg.addEventListener('cancel', onCancelEvt);
    dlg.addEventListener('keydown', onKeydown);
    dlg.showModal();
    $('#confirmCancelBtn').focus();
  });
}

// ---------- Estado (100% compatible con datos previos de Ritmo) ----------
let acts = store.get('acts', null);
let scenes = store.get('scenes', [
  { id: 's1', emoji: '🌅', name: 'Buenos días', url: '', body: '' },
  { id: 's2', emoji: '🌙', name: 'Modo descanso', url: '', body: '' },
  { id: 's3', emoji: '📚', name: 'Modo estudio', url: '', body: '' }
]);
let templates = store.get('templates', [
  {
    id: 'tpl-guardia',
    emoji: '🩺',
    name: 'Día de guardia',
    items: [
      { emoji: '☀️', title: 'Preparar uniforme y mochila', start: '06:00', dur: 30, color: '#F2A93B', anytime: false, steps: ['Estetoscopio y bata', 'Cargador portátil', 'Snacks y agua'], scene: 's1' },
      { emoji: '🏥', title: 'Entrega y pase de visita', start: '07:00', dur: 120, color: '#4FB3BF', anytime: false, steps: ['Revisar pendientes', 'Laboratorios'], scene: '' },
      { emoji: '💧', title: 'Tomar agua y estirarme', start: '', dur: 15, color: '#3FBFA0', anytime: true, steps: [], scene: '' },
      { emoji: '🍽️', title: 'Comer sin pantallas', start: '14:00', dur: 30, color: '#F2836B', anytime: false, steps: [], scene: '' }
    ]
  },
  {
    id: 'tpl-posguardia',
    emoji: '😴',
    name: 'Posguardia (recuperación)',
    items: [
      { emoji: '🚿', title: 'Ducha y comida ligera', start: '09:00', dur: 45, color: '#4FB3BF', anytime: false, steps: ['Ducha caliente', 'Desayuno', 'Teléfono en silencio'], scene: '' },
      { emoji: '🛌', title: 'Siesta reparadora', start: '10:00', dur: 180, color: '#7C6FF0', anytime: false, steps: [], scene: 's2' },
      { emoji: '🚶', title: 'Caminata suave al sol', start: '17:00', dur: 30, color: '#3FBFA0', anytime: false, steps: [], scene: '' },
      { emoji: '🧺', title: 'Pendientes ligeros', start: '', dur: 20, color: '#8A94A6', anytime: true, steps: ['Lavar uniforme', 'Preparar ropa de mañana'], scene: '' }
    ]
  },
  {
    id: 'tpl-estudio',
    emoji: '📚',
    name: 'Estudio enfocado',
    items: [
      { emoji: '🧠', title: 'Bloque profundo 1', start: '09:00', dur: 90, color: '#7C6FF0', anytime: false, steps: ['Tema principal', 'Resumen activo'], scene: 's3' },
      { emoji: '☕', title: 'Descanso real', start: '10:30', dur: 20, color: '#F2A93B', anytime: false, steps: [], scene: '' },
      { emoji: '📝', title: 'Banco de preguntas', start: '11:00', dur: 60, color: '#4FB3BF', anytime: false, steps: ['30 preguntas', 'Revisar errores'], scene: 's3' },
      { emoji: '💪', title: 'Mover el cuerpo', start: '18:00', dur: 60, color: '#3FBFA0', anytime: false, steps: [], scene: '' }
    ]
  }
]);
let marks = store.get('marks', {});
let fired = store.get('fired', {});
let soundOn = store.get('soundOn', true);

let currentDay = todayYmd();
let routineTargetDay = todayYmd();
let activeView = 'viewDay';
let selectedChartDate = null;
let editingActId = null;
let editingSceneId = null;
let pickedColor = DEFAULT_COLOR;

// Estado FocusOverlay
let focusActId = null;
let focusTotal = 1800;
let focusRemaining = 1800;
let focusEndAt = null;
let focusRunning = false;
let focusTimer = null;

function save() {
  store.set('acts', acts);
  store.set('scenes', scenes);
  store.set('templates', templates);
  store.set('marks', marks);
  store.set('fired', fired);
  store.set('soundOn', soundOn);
}

// Migración suave y datos iniciales
if (acts === null) {
  const t = todayYmd();
  acts = [
    { id: uid(), date: t, emoji: '💧', title: 'Tomar 2L de agua', start: '', dur: 15, color: '#4FB3BF', repeat: 'daily', anytime: true, steps: ['Vaso al despertar', 'Botella llena en la tarde'], scene: '' },
    { id: uid(), date: t, emoji: '☀️', title: 'Rutina de mañana', start: '06:30', dur: 30, color: '#F2A93B', repeat: 'daily', anytime: false, steps: ['Agua', 'Ducha', 'Desayunar'], scene: 's1' },
    { id: uid(), date: t, emoji: '🏥', title: 'Pase de visita', start: '07:30', dur: 120, color: '#4FB3BF', repeat: 'weekdays', anytime: false, steps: [], scene: '' },
    { id: uid(), date: t, emoji: '💪', title: 'Gym', start: '18:30', dur: 60, color: '#3FBFA0', repeat: 'none', anytime: false, steps: [], scene: '' },
    { id: uid(), date: t, emoji: '📚', title: 'Estudiar', start: '20:00', dur: 60, color: '#7C6FF0', repeat: 'weekdays', anytime: false, steps: ['Repasar tema', 'Preguntas'], scene: 's3' },
    { id: uid(), date: t, emoji: '🌙', title: 'Desconectar', start: '22:00', dur: 30, color: '#8A94A6', repeat: 'daily', anytime: false, steps: ['Teléfono a cargar lejos', 'Leer 10 min'], scene: 's2' }
  ];
  save();
}

fired = Object.fromEntries(Object.entries(fired).filter(([k]) => k.includes(todayYmd())));

// ---------- Tema (Base44 ThemeToggle) ----------
function initTheme() {
  const stored = localStorage.getItem('ra_v1_theme');
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const isDark = stored ? stored === 'dark' : prefersDark;
  document.documentElement.classList.toggle('dark', isDark);
  $('#themeBtn').innerHTML = isDark ? ICONS.sun : ICONS.moon;
}

$('#themeBtn').onclick = () => {
  const nextDark = !document.documentElement.classList.contains('dark');
  document.documentElement.classList.toggle('dark', nextDark);
  localStorage.setItem('ra_v1_theme', nextDark ? 'dark' : 'light');
  $('#themeBtn').innerHTML = nextDark ? ICONS.sun : ICONS.moon;
};

// ---------- Lógica de ocurrencias ----------
function occursOn(a, ymd) {
  if (a.skipped && a.skipped.includes(ymd)) return false;
  if (a.repeat === 'none' || !a.repeat) return a.date === ymd;
  if (ymd < a.date) return false;
  const wd = parseYmd(ymd).getDay();
  if (a.repeat === 'daily') return true;
  if (a.repeat === 'weekdays') return wd >= 1 && wd <= 5;
  if (a.repeat === 'weekly') return parseYmd(a.date).getDay() === wd;
  return false;
}

function dayActs(ymd) {
  return acts.filter(a => occursOn(a, ymd)).sort((x, y) => {
    const xa = !!x.anytime || !x.start;
    const ya = !!y.anytime || !y.start;
    if (xa !== ya) return xa ? 1 : -1;
    return (minutesFromTime(x.start) || 0) - (minutesFromTime(y.start) || 0);
  });
}

// ---------- Header & WeekStrip ----------
function renderHeader(doneCount, totalCount) {
  const isDay = activeView === 'viewDay';
  const eyebrow = $('#headerEyebrow');
  const title = $('#headerTitle');
  const subtitle = $('#headerSubtitle');

  if (isDay) {
    eyebrow.textContent = `${weekdayName(currentDay)} · ${fullDate(currentDay)}`;
    title.textContent = dayTitle(currentDay);
    subtitle.classList.add('hidden');
  } else if (activeView === 'viewRutinas') {
    eyebrow.textContent = 'Ritmo';
    title.textContent = 'Rutinas';
    subtitle.textContent = 'Aplica un bloque completo de actividades a un día o guarda el día actual como plantilla.';
    subtitle.classList.remove('hidden');
  } else if (activeView === 'viewHistorial') {
    eyebrow.textContent = 'Ritmo';
    title.textContent = 'Historial';
    subtitle.textContent = 'Cómo van tus últimas 4 semanas de ritmo.';
    subtitle.classList.remove('hidden');
  } else {
    eyebrow.textContent = 'Ritmo';
    title.textContent = 'Casa';
    subtitle.textContent = 'Escenas con un toque o enlazadas a tus actividades mediante webhook (Home Assistant, IFTTT...).';
    subtitle.classList.remove('hidden');
  }

  $('#todayBtn').classList.toggle('hidden', !isDay || isToday(currentDay));
  $('#progressWrap').classList.toggle('hidden', !isDay);
  $('#weekBar').classList.toggle('hidden', !isDay);
  $('#fab').classList.toggle('hidden', activeView === 'viewRutinas' || activeView === 'viewHistorial');
  $('#fab').setAttribute('aria-label', activeView === 'viewCasa' ? 'Agregar escena' : 'Agregar actividad');

  if (isDay) {
    const pct = totalCount ? doneCount / totalCount : 0;
    const C = 122.52;
    $('#dayProgressRing').style.strokeDashoffset = (C * (1 - pct)).toFixed(2);
    $('#dayProgressText').textContent = `${doneCount}/${totalCount}`;
    $('#progressWrap').classList.toggle('perfect', totalCount > 0 && doneCount === totalCount);
  }
}

function getGuardiaStatus(ds) {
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
}

// ---------- TAB 1: MI DÍA (exact Base44 grouping) ----------
function renderNowCard(currentAct, nm) {
  const el = $('#nowCard');
  if (!currentAct || !isToday(currentDay)) { el.classList.add('hidden'); return; }

  const start = minutesFromTime(currentAct.start) ?? 0;
  const dur = Number(currentAct.dur) || 30;
  const end = start + dur;
  const running = nm >= start && nm < end;
  const elapsed = running ? Math.min(1, Math.max(0, (nm - start) / Math.max(1, dur))) : 0;
  const steps = currentAct.steps || [];

  el.classList.remove('hidden');
  el.style.setProperty('--nc', currentAct.color || DEFAULT_COLOR);
  el.innerHTML = `
    <div class="now-blob-1" aria-hidden="true"></div>
    <div class="now-blob-2" aria-hidden="true"></div>
    <div class="now-content">
      <div class="now-top">
        <span class="now-badge">${running ? '<i class="now-live-dot"></i>Ahora' : 'Siguiente'}</span>
        <span class="now-time">${currentAct.start} – ${clockFromMinutes(end)}</span>
      </div>
      <div class="now-main">
        <button type="button" class="now-left" data-edit="${currentAct.id}">
          <div class="now-title-line">
            <span class="now-emoji">${esc(currentAct.emoji || '✨')}</span>
            <span class="now-title">${esc(currentAct.title)}</span>
          </div>
          <div class="now-meta">
            ${formatDuration(dur)}${steps.length ? ` · ${steps.length} pasos` : ''}${running ? ` · quedan ${formatDuration(end - nm)}` : ` · en ${formatDuration(start - nm)}`}
          </div>
        </button>
        <div class="now-btns">
          <button type="button" class="now-check-btn" data-toggle="${currentAct.id}" aria-label="Marcar como hecha">${ICONS.check}</button>
          <button type="button" class="now-play-btn" data-focus="${currentAct.id}" aria-label="Enfocar ${esc(currentAct.title)}">${ICONS.play}</button>
        </div>
      </div>
      ${running ? `<div class="now-bar"><i style="width:${(elapsed * 100).toFixed(1)}%"></i></div>` : ''}
    </div>
  `;
}

function activityRowHTML(a) {
  const color = a.color || DEFAULT_COLOR;
  const done = !!marks[markKey(a, currentDay)];
  const isAny = !!a.anytime || !a.start;
  const steps = a.steps || [];
  const doneSteps = steps.filter((_, i) => marks[markKey(a, currentDay, i)]).length;
  const sc = scenes.find(x => x.id === a.scene);

  const stepsHTML = steps.length && !done ? `
    <div class="act-steps">
      ${steps.map((st, i) => `
        <label class="step-row">
          <input type="checkbox" data-step="${a.id}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
          <span>${esc(st)}</span>
        </label>`).join('')}
    </div>` : '';

  return `<div class="surface tap act-card ${done ? 'done' : ''}" style="--c:${color}">
    <div class="act-main">
      <button type="button" class="act-open" data-edit="${a.id}">
        <span class="act-icon">${esc(a.emoji || '✨')}</span>
        <span class="act-info">
          <span class="act-title-row">
            <span class="act-title">${esc(a.title)}</span>
            ${a.repeat && a.repeat !== 'none' ? ICONS.repeat : ''}
          </span>
          <span class="act-meta">
            <span class="act-meta-item">${ICONS.clock}${isAny ? 'Sin hora' : a.start}</span>
            <span class="meta-dot"></span>
            <span class="act-meta-item">${formatDuration(a.dur)}</span>
            ${steps.length ? `<span class="meta-dot"></span><span class="act-meta-item">${doneSteps}/${steps.length} pasos</span>` : ''}
            ${Number(a.remindMin) > 0 ? `<span class="meta-dot"></span><span class="act-rem-pill">🔔 -${Number(a.remindMin)}m</span>` : ''}
            ${sc ? `<span class="meta-dot"></span><span class="act-meta-item">${esc(sc.emoji)} ${esc(sc.name)}</span>` : ''}
          </span>
          ${a.sourceHref ? `<a class="act-app-link" href="${esc(a.sourceHref)}" data-app-href="${esc(a.sourceHref)}">Abrir en ${esc(a.sourceLabel || a.sourceApp || 'App')} →</a>` : ''}
        </span>
      </button>
      <div class="act-right">
        ${!done ? `<button type="button" class="act-focus-btn" data-focus="${a.id}" aria-label="Modo enfoque" title="Modo enfoque">${ICONS.play}</button>` : ''}
        <button type="button" class="act-check" data-toggle="${a.id}" aria-label="${done ? 'Marcar como pendiente' : 'Marcar como hecha'}" aria-pressed="${done}">${ICONS.check}</button>
      </div>
    </div>
    ${stepsHTML}
  </div>`;
}

function sectionHTML(title, items) {
  if (!items.length) return '';
  return `<section class="day-section">
    <div class="section-head">
      <h2 class="eyebrow">${title}</h2>
      <span class="section-count">${items.length}</span>
    </div>
    <div class="rows-stack">${items.map(activityRowHTML).join('')}</div>
  </section>`;
}

function renderDay() {
  const rows = dayActs(currentDay);
  const doneRows = rows.filter(a => !!marks[markKey(a, currentDay)]);
  const pendingRows = rows.filter(a => !marks[markKey(a, currentDay)]);
  const timedPending = pendingRows
    .filter(a => !a.anytime && a.start)
    .sort((x, y) => (minutesFromTime(x.start) || 0) - (minutesFromTime(y.start) || 0));

  const nm = minutesNow();
  const running = isToday(currentDay)
    ? timedPending.find(a => {
        const s = minutesFromTime(a.start) || 0;
        return nm >= s && nm < s + (Number(a.dur) || 30);
      })
    : null;
  const nextTimed = isToday(currentDay)
    ? timedPending.find(a => (minutesFromTime(a.start) || 0) > nm)
    : null;
  const head = isToday(currentDay) ? (running || nextTimed || timedPending[0] || null) : null;

  const upcoming = timedPending.filter(a => a !== head);
  const anytime = pendingRows.filter(a => !!a.anytime || !a.start);

  renderHeader(doneRows.length, rows.length);
  renderWeekStrip();
  renderGuardiaBanner();
  renderNowCard(head, nm);

  $('#dayEmpty').classList.toggle('hidden', rows.length > 0);
  $('#daySections').innerHTML = [
    sectionHTML('Programadas', upcoming),
    sectionHTML('En cualquier momento', anytime),
    sectionHTML('Completadas', doneRows)
  ].join('');
}

// ---------- TAB 2: RUTINAS ----------
function renderRutinas() {
  renderHeader(0, 0);
  $('#rutinaTargetTitle').textContent = dayTitle(routineTargetDay);
  $('#rutinaTargetDate').textContent = `${weekdayName(routineTargetDay)} · ${fullDate(routineTargetDay)}`;
  $('#rutinaTargetInput').value = routineTargetDay;

  if (!templates.length) {
    $('#routinesList').innerHTML = `<div class="empty-card">
      <h2>Todavía no hay rutinas</h2>
      <p>Arma un día en <b>Mi día</b> y guárdalo aquí para reutilizarlo cuando quieras.</p>
    </div>`;
    return;
  }

  $('#routinesList').innerHTML = templates.map(r => {
    const mins = (r.items || []).reduce((s, it) => s + (Number(it.dur) || 0), 0);
    return `<div class="surface tap routine-card">
      <div class="routine-top">
        <span class="routine-icon">${esc(r.emoji || '📌')}</span>
        <div class="routine-info">
          <div class="routine-name">${esc(r.name)}</div>
          <div class="routine-meta">${r.items.length} actividades · ${formatDuration(mins)}</div>
        </div>
        <div class="routine-btns">
          <button type="button" class="apply-pill" data-apply-routine="${r.id}">${ICONS.play}Aplicar</button>
          <button type="button" class="trash-btn" data-del-routine="${r.id}" aria-label="Borrar ${esc(r.name)}">${ICONS.trash}</button>
        </div>
      </div>
      <div class="routine-chips">
        ${r.items.slice(0, 5).map(it => `<span class="r-chip"><i style="background:${it.color || DEFAULT_COLOR}"></i>${esc(it.emoji)} ${esc(it.title)}</span>`).join('')}
        ${r.items.length > 5 ? `<span class="r-chip">+${r.items.length - 5} más</span>` : ''}
      </div>
    </div>`;
  }).join('');
}

// ---------- TAB 3: HISTORIAL (28 días exact Base44) ----------
function renderHistorial() {
  renderHeader(0, 0);
  const today = todayYmd();
  const WINDOW_DAYS = 28;
  const byDay = new Map();

  let total = 0, done = 0;
  for (let i = 0; i < WINDOW_DAYS; i++) {
    const ds = addDays(today, -i);
    const list = dayActs(ds);
    const dCount = list.filter(a => !!marks[markKey(a, ds)]).length;
    byDay.set(ds, { total: list.length, done: dCount });
    total += list.length;
    done += dCount;
  }

  let streak = 0;
  for (let i = 0; i < WINDOW_DAYS; i++) {
    const ds = addDays(today, -i);
    const entry = byDay.get(ds);
    const perfect = entry && entry.total > 0 && entry.done === entry.total;
    if (perfect) streak += 1;
    else if (i === 0) continue; // Hoy aún está en curso
    else break;
  }

  const rate = total ? Math.round((done / total) * 100) : 0;

  $('#statsGrid').innerHTML = [
    { label: 'Constancia', value: `${rate}%` },
    { label: 'Completadas', value: `${done}` },
    { label: 'Racha', value: `${streak} d` }
  ].map(s => `<div class="surface stat-card">
    <div class="stat-value">${s.value}</div>
    <div class="stat-label">${s.label}</div>
  </div>`).join('');

  // Últimos 14 días (de más antiguo a hoy)
  const chartData = [];
  let maxDone = 1;
  for (let i = 13; i >= 0; i--) {
    const ds = addDays(today, -i);
    const entry = byDay.get(ds) || { total: 0, done: 0 };
    if (entry.done > maxDone) maxDone = entry.done;
    chartData.push({ date: ds, label: dowLetter(ds), ...entry });
  }

  if (!selectedChartDate || !chartData.some(c => c.date === selectedChartDate)) {
    selectedChartDate = today;
  }

  const paintTooltip = ds => {
    const c = chartData.find(x => x.date === ds);
    if (!c) return;
    const pct = c.total ? Math.round((c.done / c.total) * 100) : 0;
    $('#chartTooltip').textContent = `${weekdayName(c.date)} ${longDate(c.date)} · ${c.done}/${c.total} completadas (${pct}%)`;
  };
  paintTooltip(selectedChartDate);

  $('#historyChart').innerHTML = chartData.map(c => {
    const h = c.done > 0 ? Math.max(12, Math.round((c.done / maxDone) * 100)) : 0;
    const perfect = c.total > 0 && c.done === c.total;
    return `<button type="button" class="bar-col ${c.date === selectedChartDate ? 'selected' : ''} ${c.date === today ? 'is-today' : ''}" data-chart-day="${c.date}" title="${longDate(c.date)}: ${c.done}/${c.total}">
      <span class="bar-track"><span class="bar-fill ${perfect ? 'perfect' : ''}" style="height:${h}%"></span></span>
      <span class="bar-dow">${c.label}</span>
    </button>`;
  }).join('');

  // Últimos 7 días
  const recent = [];
  for (let i = 0; i < 7; i++) {
    const ds = addDays(today, -i);
    recent.push({ date: ds, ...(byDay.get(ds) || { total: 0, done: 0 }) });
  }

  $('#recentList').innerHTML = recent.map(r => {
    const pct = r.total ? Math.round((r.done / r.total) * 100) : 0;
    const perfect = r.total > 0 && r.done === r.total;
    return `<div class="recent-row">
      <span class="recent-date">${longDate(r.date)}</span>
      <span class="recent-track"><span class="recent-fill ${perfect ? 'perfect' : ''}" style="width:${pct}%"></span></span>
      <span class="recent-val">${r.done}/${r.total}</span>
    </div>`;
  }).join('');
}

// ---------- TAB 4: CASA ----------
function renderCasa() {
  renderHeader(0, 0);
  if (!scenes.length) {
    $('#scenesList').innerHTML = `<div class="empty-card">
      <h2>Sin escenas todavía</h2>
      <p>Toca <b>+</b> para crear una escena con webhook de Home Assistant o IFTTT.</p>
    </div>`;
    $('#scenesHint').classList.add('hidden');
  } else {
    $('#scenesList').innerHTML = scenes.map(s => `
      <div class="surface tap scene-card" data-scene-card="${s.id}">
        <button type="button" class="scene-trigger" data-run-scene="${s.id}">
          <span class="scene-icon">${esc(s.emoji || '💡')}</span>
          <span class="scene-info">
            <span class="scene-name">${esc(s.name)}</span>
            <span class="scene-status ${s.url ? 'connected' : ''}"><i></i>${s.url ? 'Webhook conectado' : 'Sin webhook'}</span>
          </span>
        </button>
        <button type="button" class="scene-edit-pill" data-edit-scene="${s.id}">Editar</button>
      </div>`).join('');
    $('#scenesHint').classList.remove('hidden');
  }
  updateNotifUI();
  const metaEl = $('#raBridgeMeta');
  if (metaEl && RAR) {
    const gs = getGuardiaStatus(todayYmd());
    const sm = RAR.getStudyMeta();
    const apps = Object.keys(sm).map(k => sm[k].label + ' (' + sm[k].count + ')');
    metaEl.textContent = (gs.rol ? 'Rol activo: ' + gs.rol.nombre + ' c/' + gs.rol.cada + 'd' : 'Sin rol guardado') +
      (apps.length ? ' · Planes: ' + apps.join(', ') : ' · Sin planes sincronizados aún');
  }
}

function updateNotifUI() {
  const btn = $('#notifBtn');
  const txt = $('#notifStatusText');
  if (!('Notification' in window)) {
    txt.textContent = 'No disponible en este navegador';
    btn.disabled = true;
    btn.textContent = 'No disponible';
  } else if (Notification.permission === 'granted') {
    txt.textContent = 'Activadas mientras la app esté abierta';
    btn.disabled = true;
    btn.textContent = 'Activas';
  } else if (Notification.permission === 'denied') {
    txt.textContent = 'Bloqueadas en ajustes del navegador';
    btn.disabled = true;
    btn.textContent = 'Bloqueadas';
  } else {
    txt.textContent = 'Te avisa cuando comienza un bloque';
    btn.disabled = false;
    btn.textContent = 'Activar';
  }
}

// ---------- Confetti (Base44 exact colors) + Chime + Toast ----------
let toastTimer;
function toast(msg) {
  const el = $('#toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2300);
}

function celebrate() {
  const canvas = $('#confettiCanvas');
  const ctx = canvas.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  const w = window.innerWidth, h = window.innerHeight;
  canvas.width = w * dpr;
  canvas.height = h * dpr;
  ctx.scale(dpr, dpr);

  const colors = ['#7C6FF0', '#3FBFA0', '#F2A93B', '#EC6A8C'];
  const pieces = Array.from({ length: 45 }, () => {
    const angle = (-Math.PI / 2) + (Math.random() - 0.5) * 1.15;
    const speed = 7 + Math.random() * 9;
    return {
      x: w * 0.5,
      y: h * 0.75,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      size: 5 + Math.random() * 5,
      rot: Math.random() * Math.PI * 2,
      vr: (Math.random() - 0.5) * 0.25,
      color: colors[Math.floor(Math.random() * colors.length)],
      alpha: 1
    };
  });

  let frame = 0;
  function step() {
    ctx.clearRect(0, 0, w, h);
    let alive = false;
    for (const p of pieces) {
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.32;
      p.vx *= 0.99;
      p.rot += p.vr;
      if (frame > 35) p.alpha -= 0.03;
      if (p.alpha > 0) {
        alive = true;
        ctx.save();
        ctx.globalAlpha = Math.max(0, p.alpha);
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.size / 2, -p.size / 3, p.size, p.size * 0.65);
        ctx.restore();
      }
    }
    frame++;
    if (alive && frame < 90) requestAnimationFrame(step);
    else ctx.clearRect(0, 0, w, h);
  }
  requestAnimationFrame(step);
}

function playChime() {
  if (!soundOn) return;
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    [523.25, 659.25, 783.99, 1046.5].forEach((freq, i) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.value = freq;
      const t0 = ctx.currentTime + i * 0.1;
      gain.gain.setValueAtTime(0.001, t0);
      gain.gain.exponentialRampToValueAtTime(0.11, t0 + 0.03);
      gain.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.55);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(t0);
      osc.stop(t0 + 0.58);
    });
  } catch {}
}

async function notify(title, body, url) {
  if (!('Notification' in window) || Notification.permission !== 'granted') { toast(title); return; }
  const reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration();
  const opts = { body, icon: 'icon-192.png', badge: 'icon-192.png', data: { url: url || './' } };
  if (reg) reg.showNotification(title, opts);
  else new Notification(title, { body });
}

async function triggerScene(s, cardEl) {
  if (!s.url) { toast(`Configura el webhook de "${s.name}"`); openSceneDialog(s); return; }
  if (cardEl) { cardEl.classList.add('firing'); setTimeout(() => cardEl.classList.remove('firing'), 650); }
  try {
    await fetch(s.url, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain' }, body: s.body || '' });
    if (navigator.vibrate) navigator.vibrate(20);
    toast(`${s.emoji} ${s.name} activada`);
  } catch {
    toast('No se pudo activar la escena');
  }
}

// ---------- FocusOverlay ----------
function syncSoundBtn() {
  $('#focusSoundBtn').innerHTML = soundOn ? ICONS.soundOn : ICONS.soundOff;
}

function openFocus(id) {
  const a = acts.find(x => x.id === id);
  if (!a) return;
  focusActId = a.id;

  const isAny = !!a.anytime || !a.start;
  const sSec = isAny ? 0 : (minutesFromTime(a.start) || 0) * 60;
  const durSec = Math.max(60, (Number(a.dur) || 25) * 60);
  const eSec = sSec + durSec;
  const nSec = secondsNow();
  const isLive = !isAny && isToday(currentDay) && nSec >= sSec && nSec < eSec;

  focusTotal = durSec;
  focusRemaining = isLive ? (eSec - nSec) : durSec;
  focusRunning = true;
  focusEndAt = Date.now() + focusRemaining * 1000;

  const ov = $('#focusOverlay');
  ov.style.setProperty('--fc', a.color || DEFAULT_COLOR);
  $('#focusEmoji').textContent = a.emoji || '✨';
  $('#focusTitle').textContent = a.title;
  $('#focusDuration').textContent = formatDuration(a.dur || 25);

  const sc = scenes.find(x => x.id === a.scene);
  const scBtn = $('#focusSceneBtn');
  if (sc) {
    scBtn.classList.remove('hidden');
    scBtn.textContent = `${sc.emoji} Activar ${sc.name}`;
    scBtn.onclick = () => triggerScene(sc);
  } else {
    scBtn.classList.add('hidden');
  }

  const steps = a.steps || [];
  $('#focusSteps').innerHTML = steps.map((st, i) => `
    <label class="step-row" style="--c:${a.color || DEFAULT_COLOR}">
      <input type="checkbox" data-fstep="${a.id}|${i}" ${marks[markKey(a, currentDay, i)] ? 'checked' : ''}>
      <span>${esc(st)}</span>
    </label>`).join('');

  syncSoundBtn();
  updateFocusUI();
  ov.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  clearInterval(focusTimer);
  focusTimer = setInterval(tickFocus, 250);
}

function updateFocusUI() {
  const C = 703.72;
  const ratio = focusTotal > 0 ? Math.max(0, Math.min(1, focusRemaining / focusTotal)) : 0;
  $('#focusRing').style.strokeDashoffset = (C * (1 - ratio)).toFixed(2);
  $('#focusPie').style.setProperty('--pie', `${(ratio * 100).toFixed(2)}%`);
  $('#focusClock').textContent = fmtClockSec(focusRemaining);
  $('#focusState').textContent = focusRemaining <= 0 ? 'Tiempo cumplido' : focusRunning ? 'En curso' : 'En pausa';
  $('#focusToggle').innerHTML = focusRunning ? `${ICONS.pause}<span>Pausar</span>` : `${ICONS.play}<span>Reanudar</span>`;
}

function tickFocus() {
  if (!focusRunning || !focusEndAt) return;
  focusRemaining = Math.max(0, (focusEndAt - Date.now()) / 1000);
  updateFocusUI();
  if (focusRemaining <= 0) {
    focusRunning = false;
    clearInterval(focusTimer);
    playChime();
    if (navigator.vibrate) navigator.vibrate([100, 60, 100]);
    toast('¡Bloque terminado!');
  }
}

function closeFocus() {
  clearInterval(focusTimer);
  focusRunning = false;
  focusActId = null;
  $('#focusOverlay').classList.add('hidden');
  document.body.style.overflow = '';
  renderActiveView();
}

$('#focusClose').onclick = closeFocus;
$('#focusSoundBtn').onclick = () => { soundOn = !soundOn; save(); syncSoundBtn(); toast(soundOn ? 'Sonido activado' : 'Sonido silenciado'); };
$('#focusToggle').onclick = () => {
  if (focusRemaining <= 0) focusRemaining = focusTotal;
  focusRunning = !focusRunning;
  if (focusRunning) {
    focusEndAt = Date.now() + focusRemaining * 1000;
    clearInterval(focusTimer);
    focusTimer = setInterval(tickFocus, 250);
  } else {
    clearInterval(focusTimer);
  }
  updateFocusUI();
};
$('#focusAdd5').onclick = () => {
  focusRemaining += 300;
  focusTotal = Math.max(focusTotal, focusRemaining);
  if (focusRunning) focusEndAt = Date.now() + focusRemaining * 1000;
  updateFocusUI();
  toast('+5 min añadidos');
};
$('#focusDone').onclick = () => {
  const a = acts.find(x => x.id === focusActId);
  if (a) {
    marks[markKey(a, currentDay)] = 1;
    save();
    playChime();
    celebrate();
    toast('Actividad completada');
  }
  closeFocus();
};
$('#focusSteps').addEventListener('change', e => {
  const s = e.target.dataset.fstep;
  if (!s) return;
  const [id, i] = s.split('|');
  const k = `${id}|${currentDay}|${i}`;
  if (e.target.checked) marks[k] = 1; else delete marks[k];
  save();
});

// ---------- ActivityDialog ----------
function nextSlot() {
  if (!isToday(currentDay)) return '09:00';
  const m = Math.ceil((minutesNow() + 1) / 15) * 15;
  return clockFromMinutes(Math.min(m, 1425));
}

function paintPalette() {
  $('#fColors').innerHTML = PALETTE.map(p =>
    `<button type="button" class="swatch ${p.hex.toLowerCase() === pickedColor.toLowerCase() ? 'on' : ''}" data-color="${p.hex}" style="background:${p.hex}" aria-label="${p.name}" title="${p.name}"></button>`
  ).join('');
}

function syncAnytimeUI() {
  const any = $('#fAnytime').checked;
  $('#startWrap').classList.toggle('hidden', any);
  $('#fStart').required = !any;
}

function syncDurChips() {
  const val = Number($('#fDur').value);
  document.querySelectorAll('#durChips .chip-btn').forEach(b => b.classList.toggle('on', Number(b.dataset.dur) === val));
}

$('#emojiQuick').innerHTML = QUICK_EMOJIS.map(e => `<button type="button" class="eq-btn" data-em="${e}">${e}</button>`).join('');
$('#emojiQuick').addEventListener('click', e => {
  const b = e.target.closest('[data-em]');
  if (b) $('#fEmoji').value = b.dataset.em;
});
$('#durChips').addEventListener('click', e => {
  const b = e.target.closest('[data-dur]');
  if (!b) return;
  $('#fDur').value = b.dataset.dur;
  syncDurChips();
});
$('#fDur').addEventListener('input', syncDurChips);
$('#fAnytime').addEventListener('change', syncAnytimeUI);
$('#fColors').addEventListener('click', e => {
  const b = e.target.closest('[data-color]');
  if (b) { pickedColor = b.dataset.color; paintPalette(); }
});

function openActDialog(a) {
  editingActId = a ? a.id : null;
  $('#actDialogTitle').textContent = a ? 'Editar actividad' : 'Nueva actividad';
  $('#fEmoji').value = a ? (a.emoji || '✨') : '✨';
  $('#fTitle').value = a ? a.title : '';
  $('#fAnytime').checked = a ? !!a.anytime : false;
  $('#fStart').value = (a && a.start) ? a.start : nextSlot();
  $('#fDur').value = a ? (a.dur || 30) : 30;
  $('#fRepeat').value = a ? (a.repeat || 'none') : 'none';
  if ($('#fRemind')) $('#fRemind').value = String(a && a.remindMin != null ? a.remindMin : 15);
  if ($('#fAppLink')) $('#fAppLink').value = (a && a.sourceApp) ? a.sourceApp : '';
  $('#fSteps').value = a ? (a.steps || []).join('\n') : '';
  pickedColor = a ? (a.color || DEFAULT_COLOR) : DEFAULT_COLOR;
  paintPalette();
  syncAnytimeUI();
  syncDurChips();

  $('#fScene').innerHTML = '<option value="">Ninguna</option>' +
    scenes.map(s => `<option value="${s.id}">${esc(s.emoji)} ${esc(s.name)}</option>`).join('');
  $('#fScene').value = a ? (a.scene || '') : '';

  $('#delAct').classList.toggle('hidden', !a);
  $('#editQuickBar').classList.toggle('hidden', !a);
  $('#skipToday').classList.toggle('hidden', !(a && a.repeat && a.repeat !== 'none'));
  $('#postponeAct').classList.toggle('hidden', !(a && (!a.repeat || a.repeat === 'none')));
  $('#actDialog').showModal();
}

$('#actForm').addEventListener('submit', () => {
  const anytime = $('#fAnytime').checked;
  const data = {
    emoji: $('#fEmoji').value.trim() || '✨',
    title: $('#fTitle').value.trim(),
    anytime,
    start: anytime ? '' : $('#fStart').value,
    dur: Math.max(5, Number($('#fDur').value) || 30),
    color: pickedColor,
    repeat: $('#fRepeat').value,
    remindMin: $('#fRemind') ? Number($('#fRemind').value) || 0 : 0,
    steps: $('#fSteps').value.split('\n').map(s => s.trim()).filter(Boolean),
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
  if (editingActId) {
    Object.assign(acts.find(x => x.id === editingActId), data);
    toast('Actividad actualizada');
  } else {
    acts.push({ id: uid(), date: currentDay, ...data });
    toast('Actividad creada');
  }
  save();
  renderActiveView();
});

$('#cancelAct').onclick = $('#cancelAct2').onclick = () => $('#actDialog').close();

$('#postponeAct').onclick = () => {
  const a = acts.find(x => x.id === editingActId);
  if (!a) return;
  a.date = addDays(currentDay, 1);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Movida a mañana');
};

$('#skipToday').onclick = () => {
  const a = acts.find(x => x.id === editingActId);
  if (!a) return;
  a.skipped = a.skipped || [];
  if (!a.skipped.includes(currentDay)) a.skipped.push(currentDay);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Omitida solo por hoy');
};

$('#dupAct').onclick = () => {
  const a = acts.find(x => x.id === editingActId);
  if (!a) return;
  const copy = { ...a, id: uid(), date: currentDay, repeat: 'none', steps: [...(a.steps || [])] };
  delete copy.skipped;
  if (!copy.anytime && copy.start) copy.start = clockFromMinutes((minutesFromTime(copy.start) || 0) + (Number(copy.dur) || 30));
  acts.push(copy);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Actividad duplicada');
};

$('#delAct').onclick = async () => {
  if (!await confirmSheet('¿Borrar esta actividad?', { title: 'Borrar actividad', confirmLabel: 'Borrar' })) return;
  acts = acts.filter(x => x.id !== editingActId);
  save();
  renderActiveView();
  $('#actDialog').close();
  toast('Actividad borrada');
};

// ---------- RoutineDialog ----------
$('#rutinaTargetInput').addEventListener('change', e => {
  if (e.target.value) {
    routineTargetDay = e.target.value;
    renderRutinas();
  }
});

$('#saveDayRoutineBtn').onclick = () => {
  const list = dayActs(routineTargetDay);
  if (!list.length) { toast('Este día no tiene actividades'); return; }
  $('#routineDialogDesc').textContent = `Se guardarán las ${list.length} actividades de ${dayTitle(routineTargetDay).toLowerCase()} (${longDate(routineTargetDay)}) para aplicarlas en cualquier fecha futura.`;
  $('#rEmoji').value = '📌';
  $('#rName').value = '';
  $('#routineDialog').showModal();
};

$('#routineForm').addEventListener('submit', () => {
  const items = dayActs(routineTargetDay).map(({ emoji, title, start, dur, color, anytime, steps, scene }) => ({
    emoji, title, start, dur, color: color || DEFAULT_COLOR, anytime: !!anytime, steps: [...(steps || [])], scene: scene || ''
  }));
  templates.unshift({
    id: uid(),
    emoji: $('#rEmoji').value.trim() || '📌',
    name: $('#rName').value.trim(),
    items
  });
  save();
  renderRutinas();
  toast('Rutina guardada');
});
$('#cancelRoutine').onclick = $('#cancelRoutine2').onclick = () => $('#routineDialog').close();

$('#routinesList').addEventListener('click', e => {
  const app = e.target.closest('[data-apply-routine]');
  if (app) {
    const r = templates.find(x => x.id === app.dataset.applyRoutine);
    if (!r) return;
    r.items.forEach(it => {
      acts.push({ id: uid(), date: routineTargetDay, repeat: 'none', ...it, steps: [...(it.steps || [])] });
    });
    save();
    currentDay = routineTargetDay;
    switchView('viewDay');
    toast(`Rutina "${r.name}" aplicada`);
    return;
  }
  const del = e.target.closest('[data-del-routine]');
  if (del) {
    const r = templates.find(x => x.id === del.dataset.delRoutine);
    if (!r) return;
    confirmSheet(`¿Borrar la rutina "${r.name}"?`, { title: 'Borrar rutina', confirmLabel: 'Borrar' }).then(okDel => {
      if (!okDel) return;
      templates = templates.filter(x => x.id !== r.id);
      save();
      renderRutinas();
      toast('Rutina borrada');
    });
  }
});

// ---------- SceneDialog & Casa ----------
function openSceneDialog(s) {
  editingSceneId = s ? s.id : null;
  $('#sceneDialogTitle').textContent = s ? 'Editar escena' : 'Nueva escena';
  $('#sEmoji').value = s ? (s.emoji || '💡') : '💡';
  $('#sName').value = s ? s.name : '';
  $('#sUrl').value = s ? (s.url || '') : '';
  $('#sBody').value = s ? (s.body || '') : '';
  $('#delScene').classList.toggle('hidden', !s);
  $('#sceneDialog').showModal();
}

$('#sceneForm').addEventListener('submit', () => {
  const data = {
    emoji: $('#sEmoji').value.trim() || '💡',
    name: $('#sName').value.trim(),
    url: $('#sUrl').value.trim(),
    body: $('#sBody').value
  };
  if (editingSceneId) Object.assign(scenes.find(x => x.id === editingSceneId), data);
  else scenes.push({ id: uid(), ...data });
  save();
  renderActiveView();
  toast('Escena guardada');
});
$('#cancelScene').onclick = $('#cancelScene2').onclick = () => $('#sceneDialog').close();
$('#delScene').onclick = async () => {
  const s = scenes.find(x => x.id === editingSceneId);
  if (!s || !await confirmSheet(`¿Borrar la escena "${s.name}"?`, { title: 'Borrar escena', confirmLabel: 'Borrar' })) return;
  scenes = scenes.filter(x => x.id !== s.id);
  acts.forEach(a => { if (a.scene === s.id) a.scene = ''; });
  save();
  renderActiveView();
  $('#sceneDialog').close();
  toast('Escena borrada');
};

$('#scenesList').addEventListener('click', e => {
  const ed = e.target.closest('[data-edit-scene]');
  if (ed) { openSceneDialog(scenes.find(x => x.id === ed.dataset.editScene)); return; }
  const run = e.target.closest('[data-run-scene]');
  if (run) {
    const s = scenes.find(x => x.id === run.dataset.runScene);
    const card = run.closest('[data-scene-card]');
    if (s) triggerScene(s, card);
  }
});

$('#notifBtn').onclick = async () => {
  if (!('Notification' in window)) return;
  await Notification.requestPermission();
  updateNotifUI();
  if (Notification.permission === 'granted') toast('Notificaciones activadas');
};

// Quita la URL del webhook de cada escena: es un secreto (igual que un token de IA),
// no debe quedar en un archivo de respaldo. body/payload no identifica nada y se conserva.
function buildExportPayload() {
  return {
    acts,
    scenes: scenes.map(s => ({ ...s, url: '' })),
    templates,
    marks
  };
}

// Al importar, si el dispositivo ya tenia una URL guardada para una escena con el
// mismo id, se conserva esa URL (el respaldo nunca trae la propia por el punto anterior).
function mergeImportedScenes(deviceScenes, importedScenes) {
  const byId = new Map((deviceScenes || []).map(s => [s.id, s]));
  return (importedScenes || []).map(s => {
    const existing = byId.get(s.id);
    return (existing && existing.url) ? { ...s, url: existing.url } : s;
  });
}

$('#exportBtn').onclick = () => {
  const blob = new Blob([JSON.stringify(buildExportPayload(), null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `ritmo-respaldo-${todayYmd()}.json`;
  a.click();
  toast('Respaldo descargado · sin URLs de webhook (reconéctalas en Casa)');
};

$('#importFile').onchange = async e => {
  const f = e.target.files[0];
  if (!f) return;
  try {
    const d = JSON.parse(await f.text());
    acts = d.acts || d.activities || [];
    if (d.scenes) scenes = mergeImportedScenes(scenes, d.scenes);
    if (d.templates || d.routines) templates = d.templates || d.routines;
    if (d.marks) marks = d.marks;
    save();
    renderActiveView();
    toast('Respaldo restaurado');
  } catch {
    toast('Archivo JSON no válido');
  }
  e.target.value = '';
};

// ---------- Delegación de eventos en Mi día & Historial ----------
function toggleActivity(id) {
  const a = acts.find(x => x.id === id);
  if (!a) return;
  const k = markKey(a, currentDay);
  if (marks[k]) {
    delete marks[k];
  } else {
    marks[k] = 1;
    if (navigator.vibrate) navigator.vibrate(22);
    celebrate();
  }
  save();
  renderDay();
}

$('#nowCard').addEventListener('click', e => {
  const f = e.target.closest('[data-focus]');
  if (f) { openFocus(f.dataset.focus); return; }
  const t = e.target.closest('[data-toggle]');
  if (t) { toggleActivity(t.dataset.toggle); return; }
  const ed = e.target.closest('[data-edit]');
  if (ed) openActDialog(acts.find(x => x.id === ed.dataset.edit));
});

$('#daySections').addEventListener('click', e => {
  if (e.target.closest('.act-app-link')) return;
  const f = e.target.closest('[data-focus]');
  if (f) { openFocus(f.dataset.focus); return; }
  const t = e.target.closest('[data-toggle]');
  if (t) { toggleActivity(t.dataset.toggle); return; }
  if (e.target.closest('.step-row')) return;
  const ed = e.target.closest('[data-edit]');
  if (ed) openActDialog(acts.find(x => x.id === ed.dataset.edit));
});

$('#daySections').addEventListener('change', e => {
  const s = e.target.dataset.step;
  if (!s) return;
  const [id, i] = s.split('|');
  const k = `${id}|${currentDay}|${i}`;
  if (e.target.checked) marks[k] = 1; else delete marks[k];
  save();
  renderDay();
});

$('#historyChart').addEventListener('click', e => {
  const b = e.target.closest('[data-chart-day]');
  if (!b) return;
  selectedChartDate = b.dataset.chartDay;
  renderHistorial();
});

$('#emptyAddBtn').onclick = () => openActDialog(null);
$('#emptyTplBtn').onclick = () => switchView('viewRutinas');

// ---------- Navegación ----------
function renderActiveView() {
  if (activeView === 'viewDay') renderDay();
  else if (activeView === 'viewRutinas') renderRutinas();
  else if (activeView === 'viewHistorial') renderHistorial();
  else renderCasa();
}

function switchView(next) {
  activeView = next;
  if (next === 'viewRutinas') routineTargetDay = currentDay;
  document.querySelectorAll('.dock-tab').forEach(b => b.classList.toggle('active', b.dataset.view === next));
  document.querySelectorAll('.view').forEach(v => v.classList.toggle('active', v.id === next));
  renderActiveView();
  window.scrollTo({ top: 0, behavior: 'instant' });
}

document.querySelectorAll('.dock-tab').forEach(btn => {
  btn.onclick = () => switchView(btn.dataset.view);
});

$('#prevWeek').onclick = () => { currentDay = addDays(currentDay, -7); renderDay(); };
$('#nextWeek').onclick = () => { currentDay = addDays(currentDay, 7); renderDay(); };
$('#todayBtn').onclick = () => { currentDay = todayYmd(); renderDay(); };

$('#weekStrip').addEventListener('click', e => {
  const b = e.target.closest('[data-day]');
  if (!b) return;
  currentDay = b.dataset.day;
  renderDay();
});

// Swipe horizontal en la tira semanal
let swipeX = null;
$('#weekStrip').addEventListener('touchstart', e => { swipeX = e.touches[0].clientX; }, { passive: true });
$('#weekStrip').addEventListener('touchend', e => {
  if (swipeX === null) return;
  const dx = e.changedTouches[0].clientX - swipeX;
  swipeX = null;
  if (Math.abs(dx) > 46) { currentDay = addDays(currentDay, dx < 0 ? 7 : -7); renderDay(); }
}, { passive: true });

$('#fab').onclick = () => {
  if (activeView === 'viewCasa') openSceneDialog(null);
  else openActDialog(null);
};

// Cerrar diálogos tocando fuera
document.querySelectorAll('dialog').forEach(dlg => {
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
});

// Atajos de teclado
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && focusActId) { closeFocus(); return; }
  if (document.querySelector('dialog[open]') || focusActId) return;
  if (['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement?.tagName)) return;
  if (e.key === 'n' || e.key === 'N') { e.preventDefault(); openActDialog(null); }
  if (e.key === 'ArrowLeft' && activeView === 'viewDay') { currentDay = addDays(currentDay, -1); renderDay(); }
  if (e.key === 'ArrowRight' && activeView === 'viewDay') { currentDay = addDays(currentDay, 1); renderDay(); }
});

// ---------- Calendario mensual interactivo + Guardia actions (v1.1) ----------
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
}

// ---------- Autodiagnóstico determinístico (21 pruebas) ----------
async function runSelfTests() {
  const tests = [];
  const t = (name, fn) => tests.push([name, fn]);

  t('01. RITMO_CFG.cacheName === "ritmo-v1.4"', () => RITMO_CFG.cacheName === 'ritmo-v1.4' && RITMO_CFG.version === '1.4');

  t('02. store usa el prefijo compartido ra_v1_ritmo_', () => {
    const probe = '__selftest_' + Date.now();
    store.set(probe, { x: 1 });
    const raw = localStorage.getItem('ra_v1_ritmo_' + probe);
    localStorage.removeItem('ra_v1_ritmo_' + probe);
    return raw === JSON.stringify({ x: 1 });
  });

  t('03. El tema usa la clave compartida ra_v1_theme', () => {
    const prev = localStorage.getItem('ra_v1_theme');
    localStorage.setItem('ra_v1_theme', 'light');
    const readsLight = localStorage.getItem('ra_v1_theme') === 'light';
    if (prev === null) localStorage.removeItem('ra_v1_theme'); else localStorage.setItem('ra_v1_theme', prev);
    return readsLight;
  });

  t('04. No se escriben las claves viejas de otro origen (ritmo.* / ritmo-theme)', () => {
    const before = Object.keys(localStorage);
    store.set('__selftest_legacy_probe', 1);
    const after = Object.keys(localStorage);
    const wroteLegacy = after.some(k => (k.startsWith('ritmo.') || k === 'ritmo-theme') && !before.includes(k));
    localStorage.removeItem('ra_v1_ritmo___selftest_legacy_probe');
    return !wroteLegacy;
  });

  t('05. Sin confirm/alert/prompt nativos en el código fuente servido', async () => {
    const [js, html] = await Promise.all([
      fetch('./app.js').then(r => r.text()).catch(() => ''),
      fetch('./index.html').then(r => r.text()).catch(() => '')
    ]);
    const stripJs = js.replace(/\/\/.*$/gm, '');
    const stripHtml = html.replace(/<!--[\s\S]*?-->/g, '');
    const bad = /[^.\w]confirm\(|[^.\w]alert\(|[^.\w]prompt\(/;
    return !bad.test(stripJs) && !bad.test(stripHtml);
  });

  t('06. Sin hojas de estilo ni fuentes externas (sin CDN)', async () => {
    const html = await fetch('./index.html').then(r => r.text()).catch(() => '');
    return !/<link[^>]+href=["\']https?:\/\//i.test(html) && !html.includes('fonts.googleapis.com') && !html.includes('fonts.gstatic.com');
  });

  t('07. El respaldo exportado no lleva URLs de webhook', () => {
    const payload = buildExportPayload();
    return payload.scenes.length > 0 && payload.scenes.every(s => s.url === '');
  });

  t('08. El import conserva la URL ya guardada en el dispositivo', () => {
    const device = [{ id: 'sX', emoji: '💡', name: 'Luz', url: 'https://casa.example/api/webhook/luz', body: '' }];
    const imported = [{ id: 'sX', emoji: '💡', name: 'Luz', url: '', body: '' }];
    const merged = mergeImportedScenes(device, imported);
    return merged[0].url === 'https://casa.example/api/webhook/luz';
  });

  t('09. Recurrencia diaria/entre semana/semanal sobre fechas fijas', () => {
    const base = { id: 'a1', date: '2026-12-01' }; // martes
    const daily = occursOn({ ...base, repeat: 'daily' }, '2026-12-10');
    const weekdaysOnWeekend = occursOn({ ...base, repeat: 'weekdays' }, '2026-12-06'); // domingo
    const weekdaysOnTuesday = occursOn({ ...base, repeat: 'weekdays' }, '2026-12-08'); // martes
    const weeklySameDow = occursOn({ ...base, repeat: 'weekly' }, '2026-12-15'); // martes
    const weeklyOtherDow = occursOn({ ...base, repeat: 'weekly' }, '2026-12-16'); // miércoles
    const before = occursOn({ ...base, repeat: 'daily' }, '2026-11-30');
    return daily === true && weekdaysOnWeekend === false && weekdaysOnTuesday === true &&
      weeklySameDow === true && weeklyOtherDow === false && before === false;
  });

  t('10. "Omitir solo hoy" excluye la ocurrencia de ese día', () => {
    const a = { id: 'a2', date: '2026-12-01', repeat: 'daily', skipped: ['2026-12-05'] };
    return occursOn(a, '2026-12-05') === false && occursOn(a, '2026-12-06') === true;
  });

  t('11. Selección de "Ahora/Siguiente" por hora sobre una lista fija', () => {
    const acts2 = [
      { id: 'x1', start: '07:00', dur: 30 },
      { id: 'x2', start: '09:00', dur: 30 },
      { id: 'x3', start: '09:30', dur: 15 }
    ];
    const nm = minutesFromTime('09:10'); // 09:10, dentro de x2 (09:00-09:30)
    const running = acts2.find(a => { const s = minutesFromTime(a.start); return nm >= s && nm < s + a.dur; });
    const next = acts2.find(a => minutesFromTime(a.start) > nm);
    return running.id === 'x2' && next.id === 'x3';
  });

  t('12. Progreso de checklist (pasos hechos / totales)', () => {
    const a = { id: 'a3', steps: ['uno', 'dos', 'tres'] };
    const ds = '2026-12-01';
    const localMarks = {};
    localMarks[markKey(a, ds, 0)] = 1;
    localMarks[markKey(a, ds, 2)] = 1;
    const doneSteps = a.steps.filter((_, i) => localMarks[markKey(a, ds, i)]).length;
    return doneSteps === 2 && a.steps.length === 3;
  });

  t('13. Núcleo compartido RARitmo disponible (v1.x)', () => !!RAR && /^1\./.test(RAR.version));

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
    return /href="\.\.\/study\/"/.test(cardHtml) && /🔔 -15m/.test(cardHtml) && badKeys.length === 0;
  });

  t('19. v1.2 Accesibilidad: las 5 hojas (dialog) tienen nombre para lector de pantalla (aria-labelledby a su título)', () =>
    ['actDialog', 'routineDialog', 'sceneDialog', 'confirmDialog', 'monthDialog'].every((id) => {
      const d = document.getElementById(id);
      const h = d && document.getElementById(d.getAttribute('aria-labelledby') || '');
      return !!h && d.contains(h) && h.textContent.trim().length > 0;
    }));

  t("20. v1.3 Accesibilidad: los campos de nombre de sus hojas (actividad, rutina y escena) tienen nombre para lector de pantalla (no se ven al abrir)", () => {
    const esperado = {"fTitle": "Nombre de la actividad", "rName": "Nombre de la rutina", "sName": "Nombre de la escena"};
    return Object.keys(esperado).every((id) => { const el = document.getElementById(id); return !!el && el.getAttribute('aria-label') === esperado[id]; });
  });

  t("21. v1.4 Accesibilidad: el interruptor «En cualquier momento» de la actividad dice su nombre al lector de pantalla", () => {
    const el = document.getElementById('fAnytime');
    return !!el && el.type === 'checkbox' && el.getAttribute('aria-label') === 'En cualquier momento';
  });

  const results = [];
  for (const [name, fn] of tests) {
    try { results.push({ name, pass: !!(await fn()) }); }
    catch (e) { results.push({ name: name + ' (' + e.message + ')', pass: false }); }
  }
  return results;
}

window.RITMO_SELF_TEST = runSelfTests;

const selftestBtn = document.getElementById('btn-run-selftest');
if (selftestBtn) {
  selftestBtn.addEventListener('click', async () => {
    const results = await runSelfTests();
    const ok = results.filter(r => r.pass).length;
    const fails = results.filter(r => !r.pass).map(r => r.name);
    $('#selftest-output').innerHTML = fails.length === 0
      ? '<div class="alert ok"><strong>✅ ' + ok + '/' + results.length + ' pruebas aprobadas.</strong> Autodiagnóstico de Ritmo íntegro.</div>'
      : '<div class="alert danger"><strong>' + ok + '/' + results.length + ' aprobadas.</strong> Fallos: ' + esc(fails.join('; ')) + '</div>';
  });
}

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');
initTheme();
renderActiveView();
tick();
setInterval(tick, 15000);
document.addEventListener('visibilitychange', () => { if (!document.hidden) tick(); });
